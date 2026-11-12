# 旧 run 的结构优化与性能收益分析

分析对象：`agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM`。

本文依据该 run 的初始源码、最终补丁、各阶段原始结果及审计文件整理。重点回答：改了什么计算/数据分布结构，减少了什么成本，增加了什么代价，以及不同配置下实际获得了多少收益。本文不是 Optimization Skeleton，也不将搜索记录中的预测当作实测结论。

## 1. 主要结论

旧 run 的主要变化是一条连续的优化链：

```text
初始：非专家投影主要按 batch 切分，多个 GPU 重复持有/读取权重
  ↓ H1 / H1b：改为权重列切分，扩展到 StridedGemm 与 Embedding
权重重复读取显著减少，但出现更多激活重分布通信
  ↓ H2：多个消费者共享相同输入的 AllGather
重复通信减少，但 KDA 投影与循环计算的分片仍不一致
  ↓ H3：KDA 计算、状态读取和状态写回一起按 head 分片
减少 head ↔ batch 布局转换，保持状态读/算/写在同一 GPU
  ↓ H8：扩大同卡局部融合与共同输入复用，并配合局部切分选择
减少中间激活落 HBM 和重复输入读取
```

收益并非来自减少模型层数、降低精度或提高硬件峰值。最重要的初始收益来自**改变权重与工作量在 GPU 之间的切分方式**，后续收益来自通信复用、布局对齐及局部融合。

有三个必须同时保留的结论：

- **小 batch 确实有明显 Original 加速。** Decode 8k、B8、GB300×8、CP1/DP8/EP8/PP1 下，Original 延迟由 11.402815 ms 降至 5.773401 ms，降低 49.3686%；Original 吞吐提高 97.5060%。
- **大 batch 的 overlapped 改善不保证 Original 改善。** 同配置轴下 B512 的 overlapped 吞吐提高 23.7698%，但 Original 延迟增加 5.6421%，Original 吞吐下降 5.3407%。
- **原来放不下的配置只能先称为容量改善。** 原始 CP1/DP8/EP8/PP1 的倍增扫描在 B1024 已 OOM，后续 B2048 可行，不能据此计算“原始 B2048 → 优化 B2048”的吞吐提升率。

数据来源见第 11 节。

## 2. 先明确配置与指标

### 2.1 本文主要表格的固定配置

除特别注明外，所有阶段表格均为：

| 项目 | 固定值 |
|---|---|
| 模型 | Kimi-K3，旧 run 的 legacy 图与优化路径 |
| 硬件 | GB300，8 GPUs |
| 工作负载 | Decode，Context Length = 8192，即 decode-8k |
| CP / DP / EP | CP1 / DP8 / EP8 |
| PP | PP1，精确层分区 `[93]` |
| Batch | 每张表分别固定为 B8、B512 或 B2048 |

这是旧配置系统的 CP/DP/EP/PP，不能直接把其中 DP8 等同于当前 hybrid 的 ATP8 或 ADP8。旧 Agent 保持了这些外部字段，却改变了内部算子的 batch/column/head 切分，**逻辑数据分布确实发生了变化**。

### 2.2 Original 与 overlapped 的含义

Original 延迟为旧评价器的输出路径终点减去测量起点，不应擅自解释为全部持久状态都已写回。旧 run 的 ledger 明确记录了输出路径与 KDA state-store 终点的差别；因此本文不把 Original 当作独立验证过的 state-ready 指标。

Decode 的 Original 吞吐公式：

```text
tokens/s/user = 1000 / latency_ms
tokens/s/GPU  = batch_size × 1000 / (n_gpus × latency_ms)
```

旧任务正式验收使用：

```text
x = tokens_per_s_user_overlapped
y = tokens_per_s_gpu_overlapped
筛选：memory_feasible_overlapped == true
```

overlapped 来自现有 trace 的解析投影，未真实执行多批次重叠调度。旧 `_gpu_timing_totals_us` 的核心是：

```text
每 GPU 的投影时长 = 该 GPU 的活动跨度 − min(本地路径时间, 暴露网络时间)
```

然后按慢 PP stage、GPU 数量及 PP 度数归一化为两个吞吐坐标。投影中仍可能存在 stage 不平衡、rank 时间差和依赖气泡；不能理解为“通信全部免费”。

这里的本地路径同时包含计算与访存，旧字段 `compute_ratio` 也使用本地路径时间。**不能把 compute_ratio=99% 解读为算术计算占 99%，或者 GPU 算力利用率达到 99%。**

本文所有吞吐提升均用 `candidate / baseline − 1`；延迟降低率为 `1 − candidate / baseline`。两种百分比不能混用，也不能将逐阶段百分比直接相加。

## 3. H1 / H1b：从重复读完整权重，改为分摊权重

### 3.1 初始结构有什么问题

对矩阵乘法 `Y = XW`，设 X 为 B×K，W 为 K×N，共 p 个 GPU。

原始 batch 切分可简化为：

```text
GPU0：X 的第 0 份请求 × 完整 W → 第 0 份输出
GPU1：X 的第 1 份请求 × 完整 W → 第 1 份输出
...
GPU7：X 的第 7 份请求 × 完整 W → 第 7 份输出
```

每张卡只算 B/p 个请求，却需要读取完整的相关投影权重。忽略 scale、分配差异及缓存时，p 张卡的权重读总量接近 p×|W|。小 batch 下，权重流量相对激活流量很大，重复读取容易成为主要成本。

### 3.2 改成什么结构

H1 通过既有 `column_split` 对非专家普通 GEMM 的输出列切分：

```text
GPU0：完整 X × W 的第 0 份输出列 → 第 0 份特征
GPU1：完整 X × W 的第 1 份输出列 → 第 1 份特征
...
GPU7：完整 X × W 的第 7 份输出列 → 第 7 份特征
              ↓ 显式 Gather / AllToAll / 后续通信化简
        恢复消费者所需的输出布局
```

理想情况下，每张卡读取约 |W|/p 的权重，全系统读总量由 p×|W| 降为 |W|。数学 GEMM 总工作量保持同一数量级和相同结果范围，但每张卡处理的 batch 范围与输出列范围改变了。

H1b 进一步覆盖：

- 非专家门控投影等 `StridedGemm`，复用既有列切分机制。
- Embedding，按特征列切分权重，保留完整词表，Broadcast 输入索引并 Gather 输出特征。
- 适合相同策略的输出投影；无法整除的维度保留原切分。

最终实现入口为 `_decode_projection_split`、`_embedding_column_split`。主要改动在 CP=1 路径，不能假设 CP>1 获得同样收益。

### 3.3 成本为什么明显下降

旧 ledger 对一部分 KDA 大投影估算了约 30.388 GB 的 FP8 权重，不含额外 scale。DP8 下，对这些投影按列分摊可在理想条件下省去每 GPU 约 7/8 的原重复权重读取，按 8 TB/s 估算约 3.32 ms。这只是局部乐观预测，不是完整模型的实测节省，也不是关键路径证明。

更直接的 trace 证据来自 untouched B8 与后续 H2 B8 摘要：

| 算子类型 | 初始累计 memory service | H2 累计 memory service | 差值 |
|---|---:|---:|---:|
| Gemm | 61.864790 ms | 15.406450 ms | −46.458339 ms |
| StridedGemm | 25.830203 ms | 18.324720 ms | −7.505484 ms |

同一摘要中，这两类的算子数量与累计算术服务时间没有变化。这支持“大量节省来自访存结构”的判断。上述数值跨 GPU、跨算子累计，**不能相加后当作端到端延迟节省**；而 H2 是在 H1b 上继续优化后的版本，也不能将此表视作 H1 单独的消融实验。

### 3.4 新增了什么代价

列切分让多个 GPU 消费更大范围的输入，并需要把列分片结果变回下游的 batch 或其他布局。因此增加了激活 Gather、AllGather、AllToAll 等成本。

权重读取节省主要由权重尺寸决定；激活访问与通信随 batch 增长。小 batch 容易受益，大 batch 可能因为新增通信而回退。

直接结果：

- **B8，初始 → H1b：** Original 延迟 11.402815 → 6.747319 ms；Original 吞吐提高 68.9977%；overlapped 吞吐提高约 159.8915%。
- **B512，初始 → H1b：** Original 延迟 37.865352 → 49.056945 ms；Original 吞吐下降 22.8135%，但 overlapped 吞吐提高 20.1747%。

因此不能用“HBM 下降”直接推导所有 batch 都加速。

## 4. H2：重复 AllGather 变成一次通信、多路消费

这里的 H2 指实际保留的 collective reuse 阶段，不是 ledger 最早草案中同名的 PP balance 设想。

### 4.1 初始结构与改动

H1b 之后，兄弟投影消费同一输入的不同 Spawn 别名端口，分别生成等价 AllGather：

```text
同一输入分片 ─→ AllGather A ─→ 投影 A
同一输入分片 ─→ AllGather B ─→ 投影 B
同一输入分片 ─→ AllGather C ─→ 投影 C
```

H2 改为：

```text
同一输入分片 ─→ 一次 AllGather ─→ 显式 Spawn fan-out ─→ 投影 A / B / C
```

判断依据不只是字节数相同，还比较输入来源/别名、dtype/shape、world、输出布局及完整前驱集合，并保留输出控制依赖。

最初直接重连违反了图的端口/消费者约束。修正后使用逐 rank 的显式 Spawn，清理没有消费者的别名端口，并将 fan-out 放到消费者设备上。对应 `_deduplicate_alias_allgathers`。

### 4.2 性能效果与瓶颈转移

| 同配置阶段比较：H1b → H2 | Original 吞吐提升 | Overlapped 吞吐提升 |
|---|---:|---:|
| B8 | 10.5034% | 0.0000% |
| B512 | 10.5823% | 0.0000% |
| B2048 | 16.4390% | 29.0547% |

小 batch 中减少的通信在 overlapped 投影里已被隐藏，因此 Original 改善而 overlapped 不变；B2048 中通信压力更大，共享通信也降低了投影慢阶段成本。

“删了通信所以所有指标都应该提高”是不成立的。H2 的效果必须结合 batch 与当时的本地/网络成本判断。

## 5. H3：KDA 的投影、循环计算和持久状态按 head 对齐

### 5.1 原来的多余布局转换

H1b 将 KDA 投影输出按特征/head 分开，但后续循环 Attention 仍主要按 batch 组织：

```text
按 head/特征列分片的 Q/K/V/G
    ↓ Gather / Scatter / 重分布
按 batch 分片的 KDA 计算与 state
```

分片边界不一致，使每层的多个大激活需要跨卡重排。

### 5.2 新结构

KDA 的独立 heads 可分别计算。H3 将相关节点协同改为 head 分片：

```text
GPU r 的 Q/K/V/G head 分片
    ↓ 本地消费
GPU r 的 KDA head 计算
    ↕ 同一 GPU 上对应 head 的旧 state 读取与新 state 写回
保留必要的全局归一化与后续边界
```

覆盖 Attention、state/conv-state 的读取与 fan-out、state-store、persistence boundary；全局归一化仍保留其所需布局。对应 `_decode_head_split` 和 `_decode_head_persistence_split`。

这样，原来的部分 Gather→Scatter 组合可被合法化简。ledger 描述为每个 KDA 层大约四路大激活转换的消除；这不是对全图实际通信字节的精确统计。

最终启用条件包括 CP1、DP>1、H 能被 DP 整除。heads 的独立性并不允许删除必需的全局归一化或状态持久化。

### 5.3 性能效果

| 同配置阶段比较：H2 → H3 | Original 吞吐提升 | Overlapped 吞吐提升 |
|---|---:|---:|
| B8 | 5.5111% | 0.0721% |
| B512 | 6.8002% | 0.0104% |
| B2048 | 11.2197% | 11.5009% |

这阶段主要改善数据布局与通信，不是通过减少 head 总数或减少 KDA 数学工作获得收益。B8/B512 的 overlapped 增幅仍很小，再次表明部分通信改善只反映在 Original 上。

## 6. H8：更大范围的同卡融合与输入复用

H8 是在 H3 上累积实施的最终组合；H5/H6/H7 是融合方向的探索与筛选，不能把每个名字都当作最终独立保留的一层优化。

### 6.1 改了哪些局部子图

最终 `_fuse_local_decode` 主要覆盖：

| 区域 | 结构变化 | 目标成本 |
|---|---|---|
| Routed experts | 同卡 expert up/down 融合；仅在 Gather/Scatter 确实位于同一拥有者 GPU 时纳入局部组 | 专家中间激活落 HBM、本地搬运 |
| KDA | 联合本地 Q/K/V、f_b、beta、output gate、循环计算、fan-out、state-store 等成员 | 共同输入重复读取及内部中间结果 |
| MLA 前端投影 | 同卡 wq_a、wkv、output_gate 组合 | 同源输入重复读取 |
| Shared expert / 同卡专家组 | 在权重读取比例兼容时组合 shared 与 expert 计算 | 共同输入与内部激活流量 |
| Router 附近 | gate 与 routed_down 等局部组合 | 局部中间读写 |
| 残差与归一化 | pre_attn_res→attn_norm、mlp_res→ffn_norm、attn_out_norm→attn_gate | 短链中间张量读写 |

融合前后可概括为：

```text
之前：读外部输入 → 算子 A → 中间张量写 HBM → 读中间张量 → 算子 B → 外部输出
之后：读外部输入 → 同卡局部组合，在模型中保留内部中间值 → 外部输出
```

`_LocalDecodeFusion` 保留成员、按 dtype 累加 FLOPs、保留物理权重与真实读取比例，并重接全部外部边界。对确实相同的 Spawn 输入别名去重；不允许把跨 rank collective 伪装成本地内部操作。

最终组合还对高 batch 下满足 `batch×TOPK >= N_EXPERTS` 的 shared down 使用 row_split，并配合 full expert read fraction 的融合条件。**因此 H3→H8 是融合与相关局部切分的组合增益，不是对单一融合算子的严格消融。**

### 6.2 性能效果

| 同配置阶段比较：H3 → H8 | Original 延迟变化 | Original 吞吐提升 | Overlapped 吞吐提升 |
|---|---:|---:|---:|
| B8 | 5.787053 → 5.773401 ms | 0.2365% | 0.3129% |
| B512 | 41.537735 → 40.001739 ms | 3.8398% | 2.9809% |
| B2048 | 93.238854 → 86.262316 ms | 8.0876% | 9.6548% |

大 batch 的中间激活更大，融合节省更明显；小 batch 下，权重读取等剩余成本依然存在，融合只能减少很小一部分时长。**旧 run 也不是任何融合都能带来几十个百分点收益。**

这些是 RoofLang 当前成本模型对局部融合的仿真结果。审计没有证明真实 GPU 上的 SRAM/寄存器容量、tile 大小和实际 kernel 实现一定可达到相同收益；不能据此直接承诺硬件加速比例。

## 7. 完整阶段数据：结构改变如何累积生效

所有表均固定第 2.1 节配置，吞吐单位为 tokens/s/GPU，HBM 为单 GPU 最大峰值，单位 GB（1 GB = 10^9 bytes）。

### 7.1 B8：主要收益来自权重切分

| 阶段 | 新增结构变化 | Original 延迟 ms | Original 吞吐/GPU | Overlapped 吞吐/GPU | 峰值 HBM GB |
|---|---|---:|---:|---:|---:|
| 初始 | batch 切分基线 | 11.402815 | 87.697644 | 87.859301 | 245.642584 |
| H1 | 普通 GEMM 列切分 | 7.837924 | 127.584800 | 179.386941 | 199.087267 |
| H1b | 再覆盖 Embedding / StridedGemm | 6.747319 | 148.207016 | 228.338902 | 189.517242 |
| H2 | 重复 AllGather 复用 | 6.105982 | 163.773817 | 228.338902 | 189.517242 |
| H3 | KDA head/state 对齐 | 5.787053 | 172.799531 | 228.503566 | 189.491994 |
| H8 最终 | 扩大局部融合及相关组合 | 5.773401 | 173.208137 | 229.218617 | 189.495286 |

初始到最终：Original 延迟降低 **49.3686%**，Original 吞吐提高 **97.5060%**，overlapped 吞吐提高 **160.8928%**，峰值 HBM 降低 **56.147298 GB**。

B8 恰好与 GPU 数同为 8，因此本表 user 吞吐与 GPU 吞吐数值相同；这不是所有 batch 下都成立。

### 7.2 B512：省权重与增通信的明显权衡

| 阶段 | Original 延迟 ms | Original 吞吐/GPU | Overlapped 吞吐/GPU | 峰值 HBM GB |
|---|---:|---:|---:|---:|
| 初始 | 37.865352 | 1690.199537 | 1749.322553 | 267.755104 |
| H1b | 49.056945 | 1304.606305 | 2102.243185 | 211.629762 |
| H2 | 44.362391 | 1442.663444 | 2102.243185 | 211.629762 |
| H3 | 41.537735 | 1540.767688 | 2102.461135 | 211.604515 |
| H8 最终 | 40.001739 | 1599.930454 | 2165.133899 | 211.815164 |

初始到最终：overlapped 吞吐提高 **23.7698%**；Original 延迟增加 **5.6421%**，Original 吞吐下降 **5.3407%**；峰值 HBM 降低 **55.939941 GB**。

H2/H3/H8 修复了 H1b 的部分回退，但最终 Original 仍未超过初始值。因此对该配置，准确表述是“容量占用和 overlapped 投影改善，Original 执行回退”。

### 7.3 B2048：只比较已经可行的优化阶段

| 阶段 | Original 延迟 ms | Original 吞吐/GPU | Overlapped 吞吐/GPU | 峰值 HBM GB |
|---|---:|---:|---:|---:|
| H1b | 120.747227 | 2120.131513 | 3380.874635 | 279.020300 |
| H2 | 103.700010 | 2468.659351 | 4363.177623 | 279.020300 |
| H3 | 93.238854 | 2745.636501 | 4864.980268 | 278.995052 |
| H8 最终 | 86.262316 | 2967.692176 | 5334.683450 | 279.837649 |

H1b→H8 同配置：Original 吞吐提高 **39.9768%**，overlapped 吞吐提高 **57.7900%**。这里的分母是已经优化过、且 B2048 可行的 H1b，绝不是原始版本。

原始倍增扫描从 B512 到 B1024 就出现 OOM，没有有效原始 B2048 延迟。文档因此不为其填造百分比。

## 8. HBM、容量扩展与前沿改善分别来自哪里

### 8.1 峰值 HBM 下降的主要结构原因

H1/H1b 不再让每张卡持有全部相关非专家权重，减少物理重复。测量上，B8 的最大峰值从 245.642584 GB 降到 H1b 的 189.517242 GB；B512 也减少约 56.125342 GB。这与权重分摊机制相符。

这些数字是**总峰值**，并非完整生命周期分析得到的 Weights/KV/Activation 精确峰值分解。不能把其全部差值标成某一瞬间的“权重峰值减少”；H3/H8 还会改变中间张量及生命周期重叠。

更低的驻留成本为更大 batch 留出了空间，但更大 batch 也带来更多 KV/state、激活及网络负担。因此最大容量与最佳吞吐点不一定相同。

### 8.2 搜索补全不是同配置加速

实验子树最终补丁仅新增 `refine_batches.py`：在原倍增扫描之间，以不超过约 4% 的相对步长和合法 batch 量子细化采样。它不修改 Simulator、成本公式、可行性或前沿支配规则。

记录中的域变化为：

- 原始 438 个 case：388 ok、50 OOM，覆盖 8k/16k/32k/64k/128k 和 10 组并行配置种子。
- 最终保留原 case、移动 OOM 边界后的扩展及额外细化，共 852 个唯一 case：745 ok、107 OOM。
- 旧 overlapped 前沿 35 点，最终前沿 384 点；最终报告给出 377 个显著新点，并覆盖全部 35 个旧前沿点。

这些计数是该 run 的审计结果，不代表 377 个独立源码优化，也不代表每个新点都与同 batch、同内部切分的原始记录配对。旧任务允许前沿点之间跨 batch/策略做支配比较；本文第 7 节才是固定外部配置的结构阶段比较。

尤其不能因为新增细化点让前沿更密，就声称同一配置执行速度提高。

## 9. 如何评价这些归因的证据强度

| 结论 | 主要证据 | 能支持到什么程度 |
|---|---|---|
| 权重列切分减少重复访存 | 源码切分逻辑、权重 identity、B8 trace 摘要、峰值 HBM | 支持机制与成本下降；不提供精确关键路径分摊 |
| AllGather 共享减少重复通信 | 来源/布局/前驱匹配逻辑、显式 fan-out、阶段配对 | 支持该阶段的结构与指标变化；收益依赖瓶颈区域 |
| KDA head/state 对齐消除转换 | head split 实现、状态布局审计、阶段配对 | 支持布局变化与状态字节守恒；不是自动数值等价证明 |
| H8 减少局部中间流量 | `_LocalDecodeFusion`、成员/权重/读取比例/边界审计、阶段配对 | 支持仿真模型中的组合收益；不证明真实 kernel 可实现性 |
| 扩大容量与搜索覆盖 | 原始 OOM、扩展记录、refinement manifest | 支持可行域变化；不产生原始 OOM 配置的延迟提升率 |

H8 的安装版本审计覆盖缩小的合法图，包含 PP1/PP2、B8/B128，检查：

- 每个原算子恰好被保留一次；
- 融合前后按 dtype 的 FLOPs 一致；
- 每 GPU 的权重 identity、shape、dtype、字节和真实读取字节一致；
- persistent footprints、外部 data/control 边及默认 stream 保持；
- 图与 placement 可验证。

不能把这项融合守恒审计扩大解释成“初始→最终所有计数逐项完全相同”。例如 H1 切分审计记录 FP4/FP8/BF16 主算术量保持，而 FP32 辅助工作有变化，ledger 对基线调用粒度差异有专门说明。

历史测试证据包括：最终定向测试日志 215 passed；较广的 H8 测试为 775 passed、2 failed，失败涉及 workload 列表与绘图标签，ledger 记录它们为原基线已有失败。不能把该 run 描述为所有测试无条件全绿。本文未重新执行这些历史测试或仿真。

## 10. 对当前 kimi_k3_search 的可迁移意义

旧 run 的方法可用于提出假设，但需要区分两类结构变更：

| 旧方法 | 当前固定逻辑策略下的适用性 |
|---|---|
| batch→column 权重切分 | 改变内部逻辑分片，按当前任务约束不能直接计为同策略优化 |
| batch→head 的 KDA/state 切分 | 同样需要改变逻辑分片，不能直接照搬 |
| 同数据通信共享 | 可迁移，先确认当前图仍有真正的重复通信 |
| 同卡局部融合、共同输入复用 | 可迁移，需检查外部依赖、读取比例、片上实现可行性 |
| 固定分片下的状态/张量物理放置 | 可迁移，保持状态语义与逻辑所有权 |
| batch/OOM 搜索与细化 | 可用于覆盖和容量分析，不等于同配置源码加速 |

当前改为 overlapped 验收，只统一了目标指标，并没有自动开放旧 run 的逻辑切分变更。另一方面，当前只完成少量局部融合，也不能据此认定其他固定策略优化已无收益。

最有价值的经验是：每轮改动后重新判断成本结构。旧 run 从权重流量受限转为通信压力增加，再优化布局和局部激活；沿用已经不主导的瓶颈继续融合，收益自然会越来越小。

## 11. 原始证据与复核入口

以下路径相对本文所在的 `analysis/` 目录：

1. [原始 JSONL](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/rooflang/results/kimi_k3_gb300_8gpu_decode/raw_results.jsonl)：初始配置、状态、Original/overlapped 性能和峰值显存。
2. [最终 JSONL](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/final_raw_results.jsonl)：最终 H8 及扩展域结果。
3. [H1 B8](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/h1_b8.json)、[H1b 全域](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/h1b_full/raw_results.jsonl)、[H2 全域](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/h2_cse_full/raw_results.jsonl)、[H3 全域](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/h3_full/raw_results.jsonl)：本文阶段表的数据来源。
4. [最终模型补丁](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/final_optimization.diff)、[最终 optimization.py](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/rooflang/programs/models/kimi_k3/optimization.py)：结构改动与启用条件。
5. [假设与决策记录](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/hypothesis_ledger.md)：含预测、实测、估算修正及拒绝方向。草案中的 H2/H3 名称与后续实际阶段名称并非一一对应，本文以实际保留阶段为准。
6. [初始 B8 trace 摘要](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/untouched_b8.trace_summary.json)、[H2 B8 trace 摘要](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/h2_cse_v2_b8.trace_summary.json)：累计服务时间为微秒，本文转换为毫秒。
7. [H8 守恒审计程序](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/audit_installed_fusion.py)、[H8 审计结果](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/h8_fusion_audit.json)、[H3 head 审计](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/h3_head_audit.json)。
8. [旧吞吐评价实现](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/rooflang/programs/experiments/find_pareto_frontier.py)：查看 `_gpu_timing_totals_us` 与 `_gpu_timing_metrics`，理解投影指标。
9. [最终前沿摘要](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/final_summary.json)、[独立比较报告](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/final_comparison/report.json)、[初始域分析](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/baseline_analysis.txt)。
10. [最终实验补丁](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/final_experiments.diff)、[batch 细化工具](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/rooflang/programs/experiments/refine_batches.py)。
11. [最终定向测试](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/final_targeted_tests.log)、[H8 较广测试](../agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/h8_full_tests.log)。

复核表格时，先按完整 `case_id` 选记录，再分别取 Original 与 overlapped 字段。本文 B512 的 case_id 为 `decode-8k:gb300:g8:b512:cp1:dp8:ep8:pp93`；B8/B2048 只替换 batch 部分。H1 单条文件是格式化 JSON，其他阶段全域文件是 JSONL，读取方式不同。
