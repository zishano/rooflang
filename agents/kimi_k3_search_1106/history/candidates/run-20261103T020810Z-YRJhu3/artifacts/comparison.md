# Kimi-K3 hybrid dual-track result

本轮新增了两类实际变化：A 类在固定逻辑布局下实现 MLA query/value view 与共享专家局部融合；全部通过 contract，但最大 overlapped 增量仅约 0.114%，均为 `NO_INCREMENT`。B 类先验证初始源码的 ATP/ADP/DCP 策略选择，再实现 embedding hidden-column 与 logits vocabulary-column 的真实分片；后者保持完整权重、FLOPs 和完整 logits Sampling 输入，并计入 Broadcast/Gather。

主验收为 `overlapped-v1`，这是现有评价器的理想重叠仿真投影，不是真实 GPU 加速，也不是已执行的重叠调度。

## 正式结果

- `STRATEGY_SELECTION_GAIN`：初始源码 PP1/ADP1/ATP8/DCP8 相对登记参考 PP1/ADP8/ATP1/DCP1，在 8k/16k 的 B8 分别提升 51.44%/51.34%，B128 分别提升 10.45%/10.37%。B512 8k 仅 3.11%，低于显著阈值；16k B512 是参考 OOM、候选可行，仅为容量扩展。
- `NEW_ARCHITECTURE_GAIN`：B2 相对初始源码同一外部 ATP8 策略，8k/16k 的 B1 提升 12.11%–12.13%，B2 提升 10.40%–10.51%，B4 提升 7.92%–8.05%。两个 overlapped 坐标同步提高，双方均 ok、contract PASS、显存可行。
- 边界反例：B8 只有 4.84%–4.97%，B16 约 1.96%，B64 约 0.76%，B512 约 0.26%。因此新布局只在已验证的低 batch 域标显著收益。
- 容量：B2 将 8k B1024 的 ATP8/DCP8 从 OOM 移到可行；16k B1024 仍 OOM，不计算相对 OOM 的百分比。

完整未舍入配对、Original/state-ready、HBM、状态、contract、源码路径/行号在 `matched_case_comparison.csv`。三类同配置表见 `baseline_comparison.md/csv`；分片索引与 layout signature 见 `sharding_manifests.json`。

## 正确性与成本

B2 将原 embedding 的 `[V, D]` 按 hidden column 切为 ATP 个不重叠全覆盖切片，将 logits `[D, V]` 按 vocabulary column 同样切分；token index 和最终 hidden 分别广播，hidden/logits 分片 Gather 恢复原张量，Sampling 仍读取完整 vocabulary logits。原始 weight identity 加入全局 slice，所有物理副本、读取与 collective payload 由原图/Simulator 计费。KDA head/state、MLA KV/DCP fp32 softmax merge、MoE routing、93 层和 PP 边界未删改。

## 失败与限制

A3 routed-expert 全量逐 pair 融合在 900 秒内 0/3 完成，保存为 `NEEDS_DEVELOPMENT_SUPPORT`；一次 logits 节点索引错误产生 4/4 ERROR，修复后同 case 全部通过。未测行保持 UNTESTED，不能据此声称任意域全局最优。
