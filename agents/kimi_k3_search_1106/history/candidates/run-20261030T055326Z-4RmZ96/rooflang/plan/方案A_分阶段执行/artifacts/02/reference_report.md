# 阶段02：MLA DCP attention core 耗时原型

日期：2026-10-29。结论：**PASS（限定 attention core 性能仿真边界）**。按用户要求不以数值精度作为验收项；没有实现或验证真实数值引擎。本阶段没有运行优化 Agent、全模型扫描、提交或推送，也没有进入阶段03。

## 实现边界

`build_mla_core` 固定 GB300Cluster(nvl_scope=8, n_nodes=1)、B1、TP8、C1/C8。输入是 wq_b 后每卡12个head的Q和驻留的latent KV；输出为每卡12个head、每head128维的attention结果。包含Q吸收投影、Q AllGather、局部attention、partial/LSE打包和AllToAll、merge、FP32→BF16转换、V投影。未覆盖的上游投影/归一化和下游gate/wo等在两组都位于边界之外，不能把这段计时当成完整MLA模块、完整Transformer层或模型延迟。

现有CP/DP/EP约束没有修改。本原型直接表达8卡TP/DCP图，不建立EP或DPA，因此B1不受旧CP×DP=EP约束；这不意味着已经完成B1的全模型MoE布局衔接。

## 分片与成本依据

C1每卡12heads、全量context，KV在8卡重复。C8每卡扫描全部96heads、位置r::8；同一个head的8个partial经目标head块划分的A2A，回到拥有该head的rank。位置集合完整且无交集，非整除context与空分片通过结构检查。

latent partial为512维FP32，LSE为FP32。逻辑merge要求对每head的source LSE计算稳定归一化权重，再对partial加权求和；本实现仅表达这些步骤的运算/访问和依赖。空分片约定partial=0、LSE=-inf，不声称已执行数值验证。

每rank的发送缓冲为8×(12×512+12)×4=196992字节，远端发送/接收各172368字节；group远端发送合计1378944字节，接收是相同数据的另一端，不能再当额外单向载荷。接收source维度保留，merge直接按布局读取，视图解包无需独立复制；pack显式读写各196992字节。merge_stats保守地重读整个接收缓冲，不只读取LSE。

Q absorption按每rank12×128×512权重计费，输出576维（512 latent+64 rope）；Q AllGather输入13824、输出110592、远端发送96768字节/rank。merge之后保留每rank12heads，先转换BF16，再做512→128的V投影。两组全局scan FLOPs均为2×96×context×(576+512)，两个投影各12582912 FP8 FLOPs。C8并没有凭空减少全局scan工作，主要减少TP基线重复KV读取与驻留，同时增加通信/缓冲/merge。

权重与scale每rank1572960字节，32个slice/scale身份唯一。dtype用于成本：FP8权重与KV、BF16 Q和输出、FP32 partial/LSE和merge。exp/log/div/compare使用1次FP32 FLOP代理，不能视为校准的算子时间。

缓冲生命周期通过显式Spawn共享和KeepAlive保持，KV到输出完成前驻留；KeepAlive不重复读取KV。全部暂存同时存活的保守界为631296字节/rank（含新增BF16 latent转换12288字节，不含Q/KV/权重）；模拟器按实际依赖计算峰值。详见cost_checks.json，不用手算上界替代模拟峰值。

## 实际仿真

以下单位为微秒；peak是单GPU最大HBM字节数。

| context | DCP | 输出耗时 | preload | peak HBM bytes |
|---:|---:|---:|---:|---:|
| 8192 | 1 | 0.800082 | 1.180800 | 11014752 |
| 8192 | 8 | 2.718332 | 0.148608 | 2757216 |
| 131072 | 1 | 9.647442 | 18.875520 | 152572512 |
| 131072 | 8 | 3.824252 | 2.360448 | 20451936 |
| 3 | 1 | 0.210474 | 0.001584 | 1613136 |
| 3 | 8 | 2.644676 | 0.001296 | 1980768 |

计时从所有KV/Q输入物化结束的measurement_start到最晚value_project输出结束。completion包含图的终点；六次post_output均为0。preload是本小图HBM内物化拷贝，不是SSD读取，独立报告。峰值覆盖整个仿真，包含preload源/目标双缓冲，不能解释为稳态KV或完整模型容量。wall_time_s是Python构图/仿真的宿主耗时，不是GPU decode耗时。本实验没有套用旧结果的original/overlapped指标。

8K：C8比C1慢约3.40倍。128K：C1/C8约2.52倍，core延迟下降约60.36%。context=3用于检查空分片路径，不能用作性能优势证据。上述结论仅是既有roofline/通信模型下的预测：长上下文节省重复KV读取能够超过新增通信，短上下文则相反。没有与当前最佳DPA同口径比较，没有端到端30%收益结论。

## 验证、复现及交接

13项新增结构/成本测试通过；加上既有Kimi配置和图类型回归共16通过、10 deselected。首次测试发现一输出多消费者需要显式Spawn，已修复并回归。阶段01记录的既有源码hash全部匹配。运行预算使用6/8次小图仿真，每次120秒超时，0次全模型。没有随机数，seed不适用。

在本仓库根目录执行，复现单个结果（重新执行会消耗新的运行预算）：

```bash
env PYTHONPATH=.. timeout 120 /mnt/nvme1n1/data/lmk/PROJECT/rooflang/.venv/bin/python -m rooflang.programs.experiments.kimi_k3_dcp_core --context 131072 --dcp 8
```

驱动仅向stdout输出JSON；本次原始结果已保存small_graph_results.jsonl，含逐kernel时间、FLOPs、本地/网络访问、源文件hash。测试命令：

```bash
env PYTHONPATH=.. /mnt/nvme1n1/data/lmk/PROJECT/rooflang/.venv/bin/python -m pytest tests/unit_tests/programs/test_kimi_k3_dcp.py tests/unit_tests/programs/test_kimi_k3.py -k 'cost_conservation or position_ownership or packed_layout or invalid or config_matches or text_graph_layer_types' -q -p no:cacheprovider
```

新增文件：programs/models/kimi_k3/dcp.py、programs/experiments/kimi_k3_dcp_core.py、tests/unit_tests/programs/test_kimi_k3_dcp.py。没有修改runtime、preset、现有model/optimization或通用head_split。

## 未覆盖与下一阶段

- 仅 B1、TP8、DCP1/8 的单 MLA attention core；不是完整 Transformer 层或 93 层模型。
- 输入为 wq_b 后的 head-sharded Q 与已驻留 KV；不含 wq_a/q_norm/wq_b、新 KV 生成/写入、输出 gate/wo、AttnRes、MoE、输出头。
- 按用户更新不运行数值精度验证；CostOp 仅表达工作量/依赖，未执行真实 pack 或 softmax 数值运算。
- exp/log/div/compare 按每次 1 FP32 FLOP 计费，未校准真实 kernel、launch、占用率或低 batch 效率。
- preload 为 HBM 内物化拷贝，不是 SSD 加载；peak_hbm 含 preload 双缓冲，不能当稳态 KV。
- 采用现有集体通信及模拟调度模型；预测不代表真实 GB300 实测或后端已实现。
- 尚无完整模型 TP8 基线，未与当前最佳 DPA 作同口径比较；无端到端 30% 收益结论。
- 空分片仅验证位置/形状/依赖及初始化计费，未执行 -inf LSE 的数值参考。

可交给阶段03进行独立KDA head/TP成本原型。全模型集成前仍必须补齐当前边界外的所有工作、状态写入及布局衔接，建立同口径TP8和DPA基线；本阶段PASS不豁免这些要求。
