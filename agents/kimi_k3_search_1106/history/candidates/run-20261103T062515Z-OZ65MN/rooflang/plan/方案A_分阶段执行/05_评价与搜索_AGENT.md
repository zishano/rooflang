# 阶段05 Agent任务：冻结评价、先枚举、再闭环

> 当前扩展版本准入以[04B校验与评价加固标准](04B_校验与评价加固_第五阶段准入.md)及`artifacts/04B/handoff.json`为准。阶段04原PASS不自动覆盖扩展版本。仅允许冻结配置搜索；旧结果不可作为新版评价缓存。先读取04B交接和源码指纹，再执行本阶段开发；不要直接使用旧overlapped优化Agent。


> **2026-10-29 用户范围更新：以耗时仿真为目标。** 本说明优先于下文旧的数值精度验收条款。不要求checkpoint质量、FP8舍入一致性、数值误差容限或真实递推数值对照；这些不再是PASS或进入下一阶段的门槛，也不要求为此实现数值引擎。必须保留模型结构、张量形状、token/head/专家归属、状态读写依赖、必要操作、FLOPs/访存/通信/显存守恒检查。dtype仍是计算吞吐与字节计费参数，基线和候选使用同一约定；不以改变dtype或省略LSE/merge、投影、归一化、状态成本制造收益。数值参考为可选辅助，结果仅称仿真预测，不声称真实精度或实测性能已验证。各阶段原有功能范围、仿真预算、修改白名单及人工交接保持有效。本次范围更新不自动启动后续开发。


本提示词分为开发评价基础和受约束搜索两个门槛；未冻结评价器前不得自动搜索。

## 目标与输入

仓库：`/mnt/nvme1n1/data/lmk/PROJECT/TEST2/rooflang`。读取适用指令、dirty状态、00设计、01–04handoff与04baseline_manifest/原始结果。04必须PASS，版本兼容。

实现可复现的“提出候选—合法性检查—仿真—Pareto更新—反馈迭代”。架构收益与搜索策略有效性分开验证。不要求30%，不要求支配所有旧前沿，不要求证明全局最优。

## 修改与执行边界

- 开发子阶段：只允许新增专用实验/评价/候选接口、测试和新Agent任务/launcher；只写新结果，不改旧数据。
- 模型、硬件、runtime、新旧成本原语、数值标准冻结。发现其错误退回开发阶段并升版本，不在搜索中修补评价规则。
- 搜索子阶段：仅允许候选JSON、假设账本、反馈和运行产物；所有源码只读。
- 产物根：`plan/方案A_分阶段执行/artifacts/05/`。
- 不启动其他Agent/外部模型进程，除非当前调用者明确授予真实Agent运行权限。没有该权限时完成可回放接口和规则/枚举，报告真实LLM策略未运行。
- 不提交、不推送、不暴露凭证，不升级工具链，不覆盖用户变更。

## 先实现确定性评价

1. 定义候选schema，字段只包含04已经实现并验收的配置。若只支持C1/C8，就只枚举这两个值，不能虚构C2/C4 CLI。
2. 校验器返回LEGAL/INVALID并提供理由；仿真状态独立为OK/OOM/ERROR/TIMEOUT，缺失结果不能算胜出。
3. 缓存key包含模型、硬件、源码、评价器、dtype、负载、seed和布局版本，拒绝跨版本混用。幂等恢复不覆盖旧case。
4. 固定一步original/state-ready主指标，elapsed和overlapped只作单独诊断，不混合求“实际前沿”。SLO在看结果前写入protocol；无用户SLO时输出整条曲线，不事后选最有利阈值。
5. 复用Pareto算法但独立校验dominance、OOM过滤、单位、token数和物理8卡分母。保留每个点的来源与状态。
6. 同B同L做TP vs DCP；B>=8时增加DPA基线。B1无旧PP1 DPA点就标N/A，不借用PP8或不同batch宣称同比。

## 搜索策略与Agent角色

- 小候选空间先完整枚举，作为参考最优集合。仅两种候选无需大模型决定顺序。
- Agent可提交：假设、下一合法候选、预期瓶颈、失败反例、读过的反馈ID及停止理由。
- 固定候选/预算，分别比较规则、随机和Agent。记录评估次数、无效比例、best-so-far、统一参考点的Pareto覆盖或hypervolume。
- 留出负载在策略选择时不可见，测试跨context/batch迁移；共享缓存可减少成本，但每种策略按逻辑查询次数公平计预算，不泄露未查询结果。
- 单次运行或遍历全部候选只能证明闭环可执行，不足以宣称LLM优于随机搜索。无收益或统计不足明确报告。

## launcher实现要求

现有`agents/find_pareto_frontier/run-agent.sh`固定模板、整仓只读、仅两个可写挂载；没有阶段参数；entrypoint只执行一个任务文件。不要只换AGENTS.md就假定开发权限或阶段调度成立。

首选手工阶段交接。若确需新launcher，在独立目录实现并测试明确task输入、源码hash核验、只读搜索源码、候选和结果可写路径、超时退出、日志保留。参数以实际实现为准，不调用尚不存在的选项。

默认不做全自动多阶段开发；handoff PASS仅为人工继续依据。真实LLM调用为本阶段可选验收项，未授权时不执行。

## 必须检查及产物

- 人工构造小结果集验证Pareto/错误过滤/恢复，无需模型仿真。
- 检查固定B下tokens_per_s_gpu=B/(8*T)与tokens_per_s_user=1/T的关系，避免把两个相关指标误作独立性能证据。
- 缺失case、baseline、SLO不得补造；OOM不转成无限加速。
- 成本model_version变化使旧缓存失效；语义失败不能作为普通性能退化略过。
- 输出：`protocol.json`、`candidate_schema.json`、`enumeration.jsonl`、`hypothesis_ledger.jsonl`、`feedback.jsonl`、`pareto.csv`、`comparison.md`、`handoff.json`以及可回放命令。
- handoff至少含status、scope、source/data hashes、modified_files、commands、checks、known_limits、blocked_items、next_stage_allowed、budget_used。

## 验收、预算与停止

工程预算3–6人日；首轮最多12个唯一全模型case（所有策略和基线共用此上限），每case15分钟，worker最多1。单纯结果解析和单元测试不占仿真case预算。预算不足则交付有限验证，不扩跑旧438条。

闭环PASS要求至少一次合法候选→真实仿真记录→前沿更新→结构化反馈→下一选择的链路可回放；若没有真实LLM选择，只能宣布确定性闭环完成，不能宣布Agent自主优化有效性已验证。

收益报告分别写：功能覆盖、相对TP的KV变化、相对DPA的同负载性能、同SLO吞吐、搜索效率及限制。无收益可报告NO_GAIN；达到预算报告BUDGET_EXHAUSTED。不得删除正确功能或更改代价系数以满足30%。阶段结束报告可复现证据，不继续无界搜索。
