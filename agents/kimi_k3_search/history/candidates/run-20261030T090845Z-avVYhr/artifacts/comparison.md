# Stage-05 overlapped-v1 checkpoint

This is an active partial-domain checkpoint: 84 aligned rows, 69 formally feasible pairs, 36 same-key >=5% pairs, and 3 capacity-only expansions. Best unrounded overlapped gain is 19.937647850547%.

The complete per-batch data, including regressions, OOM and projected HBM, is in matched_case_comparison.csv and batch_curves.csv. Original/state-ready fields are diagnostics only. These are ideal overlapped throughput projections, not measured GPU acceleration.

Remaining legal target pairs: 330. Normal stop and theoretical convergence are not claimed.
# structure-first-transfer-v2 active checkpoint (2026-11-02)

本轮恢复后新增并保留的实际结构改动是 H23/H24/H25：在保持 H10/H18 物理放置不变的前提下，把每个 MoE 层的 routed_norm→routed_up→moe_add→ffn_add 收缩为一个三输入 tile composite；RMSNorm gamma、归一化/GEMM/两次 add 工作、shared 分支、residual 输入、权重、通信和逻辑并行轴均保留。相对父版本 H18，decode-8k 的三条严格同 key 代表点累计 overlapped 吞吐提升分别为 B1/PP1/ATP8/DCP1 +0.0216094%、B128/PP1/ATP4/DCP1 +0.7905361%、B512/PP2/ATP4/DCP4 +1.4669120%；均为 ok、contract PASS、overlapped 显存可行且峰值 HBM 不变。H21 受冻结审计接口限制，H22 的跨 HBM 放置因缺少合法同 stage 传输表达失败。这里报告的是评价器的 overlapped 吞吐投影，不是已执行的 original 延迟或真实 GPU 加速；H25 仍低于 5% 正式显著性门槛。

当前保留源码指纹为 `81b75d0c086c48287ca5787948460c2c6eb7339b3d013e092643ac0eb9ea63b4`，相关回归 89/89 通过。`H18-affected-domain` 已保存 96/210 条候选记录；完整 S_target、其余同 key H10/初始源码对照、最终 F_old/F_final/F_union 与理论停止证明仍在进行，因此本段是 active checkpoint，不是正常完成或 NO_GAIN 结论。

