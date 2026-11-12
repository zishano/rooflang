# 阶段04 Agent任务：93层PP1集成及基线


> **2026-10-29 用户范围更新：以耗时仿真为目标。** 本说明优先于下文旧的数值精度验收条款。不要求checkpoint质量、FP8舍入一致性、数值误差容限或真实递推数值对照；这些不再是PASS或进入下一阶段的门槛，也不要求为此实现数值引擎。必须保留模型结构、张量形状、token/head/专家归属、状态读写依赖、必要操作、FLOPs/访存/通信/显存守恒检查。dtype仍是计算吞吐与字节计费参数，基线和候选使用同一约定；不以改变dtype或省略LSE/merge、投影、归一化、状态成本制造收益。数值参考为可选辅助，结果仅称仿真预测，不声称真实精度或实测性能已验证。各阶段原有功能范围、仿真预算、修改白名单及人工交接保持有效。本次范围更新不自动启动后续开发。


本任务实现完整单步仿真路径，不执行自动优化搜索。

## 目标和输入

仓库：`/mnt/nvme1n1/data/lmk/PROJECT/TEST2/rooflang`。

输入00总设计、01契约、02/03产物与handoff、现有DPA结果、Kimi模型/优化器/测试、Pareto评价源码。先读适用指令和dirty状态，校验02/03均PASS且接口和hash兼容。

目标：固定Kimi K3、GB3008、decode、PP1，保留旧DPA，实现可信TP8/DCP1及TP8/DCP8；支持B1。完整指93层单步成本图，不等于真实GPU推理引擎或完整多步缓存实现。

## 权限

- 允许Kimi专用新优化模块、`programs/models/kimi_k3/optimization.py`的显式新入口和必要导出、专用实验驱动、相关测试。
- 模型原定义/config、硬件、runtime计费、旧CP默认行为冻结；本阶段不得修改02/03冻结原语语义，发现问题退回相应阶段。
- 新实验入口/参数只有实际实现和测试后才能使用；不能假定旧CLI有--dcp/--attn-tp等参数。
- 产物：`plan/方案A_分阶段执行/artifacts/04/`；仿真记录使用其中独立目录。旧results只读。
- 禁止优化Agent、方案B重叠/融合/Query复制、广域搜索、提交推送、覆盖用户变更。

## 工作范围

1. 增加独立配置类型和验证，A*T=8、C|T、H%T=0、B%A=0、EP8、PP1；首版A1/T8/C1,C8及旧DPA对照。非法配置明确报错，不能向下整除变成零batch。
2. 按01/03保守leader边界串接MLA、KDA、norm、gate、wo、残差和AttnRes。保留93层与69/24类型计数，覆盖AttnRes block边界。
3. Dense/shared FFN、latent adapters、router可先leader计算；只要精度/语义/权重容量保持且成本完整。禁止多TP副本重复发同一token的MoE路由。
4. EP8专家权重共享8GPU，不能因DP复制整套专家。复用远端HBM路由计费时不要再对同一数据额外算A2A。
5. final norm/logits/sampling可leader执行；每请求一次采样，输出B个token。大embedding/logits和所有专家权重均计入HBM。
6. 完整记录KV输入、KDA新状态和完成屏障。当前token是否包含在输入context按01协议；无真实append时保留单步范围标签。
7. 同时报告token-ready和state-ready。统一同一评价器生成三类新记录，保留original/elapsed/overlapped但分别展示；理想overlap不用于证明实际调度。
8. 低batch保留原期望MoE计费须标approximate_balanced_routing；用固定route小参考验证dispatch/combine语义及偏斜反例，不能把分数模型当真实token路由。
9. 图通过与内存可行分开：合法候选可以OOM；不能移除权重、offload或降低精度使其通过。

## 验证顺序与预算

- 先微型层数fixture覆盖Dense KDA、MoE KDA、MLA以及AttnRes边界；fixture不作为93层性能结果。
- 再构造完整93层的B1/C1,C8及B8/C1,C8；比较相同B和context。
- 最多8个完整仿真，包括旧DPA代表基线；每case主机超时15分钟，同时worker最多1。开跑前根据资源检查给出具体case清单，不扩大到旧438条。
- 工程预算5–10人日。OOM/超时/错误均保留记录，不能作为0耗时参与前沿。

## 验收与交接

输出 `integration_report.md`、`baseline_manifest.json`、`raw_results.jsonl`、代表trace、`cost_summary.json`、`handoff.json` 到artifacts/04。

manifest保存源码/模型/硬件/评价器hash、命令、Python依赖版本、seed、计时与缓存约定、routing近似。handoff保存status、scope、modified_files、checks、known_limits、blocked_items、next_stage_allowed、budget_used。

PASS必须满足：全部93层接入，B1无虚假batch切分，MLA/KDA状态与布局通过，旧DPA有针对性回归，TP基线与DCP成本可比，完整峰值/状态尾部可追踪。没有速度收益不构成正确性失败。

若只能构图而不能通过资源/成本核验，标PARTIAL；若合法但OOM，明确可行域，不声称B1推理成功。若发现模型语义疑点，停止并形成问题，不修改checkpoint语义。阶段结束不自动启动05。
