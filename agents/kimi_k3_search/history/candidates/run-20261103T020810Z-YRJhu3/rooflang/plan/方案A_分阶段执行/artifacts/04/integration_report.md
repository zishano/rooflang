# 阶段04：完整模型集成与验证结果

日期：2026-10-29。**状态PASS，限定耗时仿真范围。** 已接入完整93层单步图（69 KDA、24 MLA），通过B1/B8构图、权重容量、EP8放置、全局归一化和状态持久化检查。59项测试通过；8/8次完整仿真成功，无OOM、超时或错误。没有修改冻结model/config、硬件、runtime、阶段02/03原语或旧CP含义。

## 1. 直接结论

- B1/8K：DCP8比TP8/DCP1慢约0.92%，不应默认打开DCP。
- B1/128K：DCP8相对TP8/DCP1延迟下降约2.67%，同batch吞吐增加约2.74%。
- B8/128K：DCP8相对TP8/DCP1延迟下降约14.62%，同batch吞吐增加约17.12%。
- B8/128K：完整TP8/DCP8相对本次重新运行的旧DPA8，延迟下降约26.89%，同batch吞吐增加约36.78%。

最后一个结果**不能写成“DCP单独提升36.78%”或“延迟下降36.78%”**。本轮验证了固定负载上的软件布局候选收益，没有验证Agent自主提出候选的有效性，也没有证明全局Pareto或SLO最优。

## 2. 实际结果

单位：时间ms，吞吐为全8卡合计token/s，显存为最大单GPU十进制GB。以下全部是93层结果，排除小图fixture与重复点。

| batch | context | 布局 | token-ready | state-ready | tokens/s | peak HBM GB |
|---:|---:|---|---:|---:|---:|---:|
| 1 | 8192 | TP8/DCP1 | 5.019546 | 5.019546 | 199.221 | 214.112 |
| 1 | 8192 | TP8/DCP8 | 5.065584 | 5.065584 | 197.411 | 214.013 |
| 1 | 131072 | TP8/DCP1 | 5.231883 | 5.231883 | 191.136 | 215.811 |
| 1 | 131072 | TP8/DCP8 | 5.092126 | 5.092126 | 196.382 | 214.225 |
| 8 | 131072 | TP8/DCP1 | 9.945604 | 9.945604 | 804.375 | 228.912 |
| 8 | 131072 | TP8/DCP8 | 8.491551 | 8.491551 | 942.113 | 216.230 |
| 8 | 131072 | 旧DPA8 | 11.615151 | 11.616152 | 688.756 | 247.341 |

B8/128K/DCP8独立复跑一次，token-ready均为8.491551317590289 ms，最大HBM均为216.230135972 GB，时间差0。复跑使用相同源码、配置、评价器，宿主耗时可以不同。预算8次已用满，未追加扫描。

B1是新布局新增可行配置；旧DPA8要求batch可被8整除，不能伪造B1/DPA8作比较。B1只比较两个同batch的新布局。B8的三类记录都由当前统一驱动及同一Simulator/评价函数产生，未引用历史统计充当新基线。

## 3. 收益归因及上限

B8/128K从旧DPA8的11.615151 ms到TP8/DCP1的9.945604 ms，首先减少约1.669548 ms；再从DCP1到DCP8的8.491551 ms，减少约1.454052 ms。两者共同产生相对DPA8约36.78%的同batch吞吐改善，百分比不能直接相加。

MLA仅24层，阶段02单core的收益不会等比例转成93层收益。B1/128K这里全模型节省约0.139757 ms，与24层局部KV读取节省被其余工作稀释的预期一致；B1/8K额外Q通信、A2A和merge超过KV节省。B8放大KV访存收益，但leader上的FFN/adapter/router/logits、KDA、EP路由等成本仍保留。

TP基线与DCP候选仅改变MLA的位置分片、Q获取、partial/LSE、A2A及merge。KDA、FFN、专家、输出头及权重容量相同。因此这组C1/C8对照可归因于DCP路径；与旧DPA比较则还包含TP布局、leader边界、路由组织及状态保留方式变化。

HBM容量：B8/128K新路径C1最大228.912 GB，C8为216.230 GB；旧DPA8为247.341 GB。不能将新路径相对DPA的所有显存节省都称为KV分片收益，因为DP复制权重也不同。C8相对C1没有改变任何物理权重。

## 4. 实现与结构检查

详细布局见[integration_design.md](integration_design.md)。新功能集中于：
- `programs/models/kimi_k3/hybrid.py`：独立配置、B1原型到B8成本适配、attention子图替换、EP放置与整步state-ready。
- `programs/experiments/kimi_k3_hybrid.py`：单case驱动、三类记录共用评价器、manifest、OOM/error记录及压缩trace。
- `tests/unit_tests/programs/test_kimi_k3_hybrid.py`：14项集成测试；另执行45项阶段02/03及既有Kimi回归。

93层每个attention替换区域的weight+scale字节与原定义严格相等。完整新图物理权重总计1510940649464字节（1.510941 TB），等于未并行声明；所有六个候选及复跑均相同。旧DPA8物理驻留总计1962332733376字节（1.962333 TB），包含其DP副本。物理驻留按(memory,weight_id)而不是仅逻辑FLOPs统计。

完整trace逐项核对：每候选69×8个KDA recurrent和StateStore、69个完整global norm、24×8个MLA q_absorb/value_project、92个TokenDispatch/TokenCombine、一个Sampling，layer覆盖0–92。全部默认stream，所有状态写回不晚于state-ready。

13层fixture覆盖层11→12的AttnRes边界。索引与shape测试验证B1/B8未错误按TP切batch为零；B8激活、状态、通信和FLOPs按8扩展，权重不扩展。固定route小参考验证dispatch/combine重建，并给出16个route集中单rank的偏斜反例。

## 5. 发现并修复的问题

初次4层fixture发现专家执行设备改为owner后，已设置的权重HBM仍停在leader。原因是Placement重复设置设备不会自动迁移原tensor内存。修复为在第一次placement前指定专家owner，并增加weight HBM、dispatch输出与combine输入的owner一致性断言。这个错误fixture记录保留在`runs/fixture-b1-c8`，不纳入任何收益结论。所有full-*运行都在修复后。

状态生命周期不沿用单元原型的局部释放边界：KDA新state/conv与MLA KV保留到完整Sampling完成；全局barrier与当前KV sink依赖均在trace中检查。旧DPA存在约1μs post-output，本次用独立state-ready列保留它，未把token-ready等同于状态完成。

## 6. 计时、可复现性和局限

original、elapsed、ideal overlapped都保留在raw_results.jsonl；报告的收益使用token-ready，不使用理想overlapped。preload是测量前SSD→HBM物化历史快照，不是持续decode的每步成本；wall是宿主构图/仿真时间。所有记录的源码hash一致，依赖、命令和Python版本见baseline_manifest.json。

完整结果与成本可以只读重新审计：

```bash
python3 plan/方案A_分阶段执行/artifacts/04/audit_results.py
```

完整仿真预算已经用完。保存的run_bounded_cases.sh用于审阅具体命令，并会拒绝覆盖已有run目录；不要为复查文档再跑一轮。未来新增实验应使用新run-id和明确的新预算。

- 完整93层单步成本图；无实际GPU kernel、checkpoint数值精度验证或多步KV append。
- 支持B1/B8、A1/T8/C1或C8、EP8/PP1；没有扩大到任意batch、TP、DPA或上下文的全域可行性。
- MoE保持approximate_balanced_routing；固定route仅验证小参考，不能预测实际低batch偏斜tail latency。
- 公共runtime的集合通信DMA HBM、launch/占用率及标量FLOP近似尚未标定；所有比较使用相同源码评价器。
- 新路径保守保留旧/新KDA状态到整步完成；旧DPA状态释放策略不同，不把容量差异全归因于DCP。
- 旧DPA8只是当前源码在B8/128K的代表基线，不是对历史438点逐项复现或证明全局最佳DPA。
- 36.78%为同batch吞吐预测提升，延迟下降为26.89%；DCP单独相对TP8/DCP1的吞吐提升是17.12%。
- 未验证同一SLO下最大吞吐、跨负载泛化、Agent候选选择效率或自主优化闭环；未启动阶段05。
- 初次4层fixture有错误专家权重放置，已修复；原记录只作诊断，不纳入完整模型收益。
- 两次同候选token/state时间及HBM峰值一致；不保证所有Python对象遍历、CPU/SSD端点选择或宿主wall逐位可复现。

## 7. 交接

本阶段完成的是完整模型的受限单步仿真路径及可比基线，**不是完整方案A和自主优化课题完成**。阶段05仍需冻结合法候选/评价器、枚举小空间，定义Agent相对枚举/固定策略的有效性证据，并覆盖低batch路由近似和跨负载选择。当前空间很小，不应仅调用大模型就声称实现自主优化。

已生成：baseline_manifest.json、raw_results.jsonl、cost_summary.json、每run的manifest/record/costs/trace.jsonl.gz、tests.log、handoff.json。旧results只读，未提交或推送，未启动阶段05。
