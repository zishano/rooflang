# 阶段01 Agent任务：冻结事实、布局和成本契约


> **2026-10-29 用户范围更新：以耗时仿真为目标。** 本说明优先于下文旧的数值精度验收条款。不要求checkpoint质量、FP8舍入一致性、数值误差容限或真实递推数值对照；这些不再是PASS或进入下一阶段的门槛，也不要求为此实现数值引擎。必须保留模型结构、张量形状、token/head/专家归属、状态读写依赖、必要操作、FLOPs/访存/通信/显存守恒检查。dtype仍是计算吞吐与字节计费参数，基线和候选使用同一约定；不以改变dtype或省略LSE/merge、投影、归一化、状态成本制造收益。数值参考为可选辅助，结果仅称仿真预测，不声称真实精度或实测性能已验证。各阶段原有功能范围、仿真预算、修改白名单及人工交接保持有效。本次范围更新不自动启动后续开发。


这是可独立交给Codex的任务提示词。执行本任务不授权执行后续阶段。

## 目标

为Kimi K3、GB300×8、decode、PP1的新TP/DPA/DCP路径建立可实施契约，支持未来batch1，不开发功能、不运行优化Agent。不能直接删除旧CP×DP=EP检查来声称支持DCP。

## 工作目录、输入与权限

- 工作目录：`/mnt/nvme1n1/data/lmk/PROJECT/TEST2/rooflang`。
- 先读取适用仓库指令并记录已有dirty状态；不得覆盖用户修改，不提交、不推送、不启动其他Agent。
- 输入：`plan/方案A_分阶段执行/00_总设计与事实审计.md`、两份原方案文档。
- 读取：`programs/models/kimi_k3/{model,optimization,config}.py`、`programs/presets/gb300.py`、`language/optimization/split.py`、`language/kernels/{forward,comm,kernel}.py`、`language/placement.py`、`runtime/simulator.py`、`programs/experiments/find_pareto_frontier.py`、`agents/find_pareto_frontier/{AGENTS.md,run-agent.sh,entrypoint.sh}`、启动Kimi脚本及相关测试。
- 原始数据：`results/kimi_k3_gb300_8gpu_decode`，只读，不续写。
- 只允许创建/更新本阶段输出目录 `plan/方案A_分阶段执行/artifacts/01/` 内的审计、设计和只读解析脚本；既有输出先检查并版本化，不覆盖来源不明文件。
- 禁止功能代码、硬件、计时、精度、测试标准修改；禁止仿真、Docker启动、安装依赖和GPU执行。

## 具体任务

1. 读取全部JSONL和CSV，统计重复、解析错误、每context/layout的成功与OOM边界；独立重算三种计时及合并前沿，核对导出目录。记录文件hash及缺失启动配置，不把旧文档数字当当前事实。
2. 对重要判断列文件、函数、行号。确认head_split的实际类型分支、KDA全向量norm、状态写回、MoE分数路由、projection scale、AllToAll计费、weight_id去重和launcher挂载限制。
3. 冻结A=attention DPA、T=attention TP、C=DCP：A*T=8、C|T、H%T=0、B%A=0、EP8；首版仅A1/T8/C1或C8。画出rank、head集合、请求集合、KV位置和专家owner映射，给出非法反例。DCP不消耗额外GPU乘数。
4. 定义一层MLA在吸收前/后哪个数学空间产生partial，选择一种保守明确的实现。说明为什么模型中kv_transform_tokens不能未经证明随C直接缩减。无法确定时标BLOCKED并给出可解问题，不自行假定。
5. 定义partial/LSE dtype、head顺序、packed offset、通信字节、buffer生命周期、权重scale归属。数学参考可用FP64，但不能以此替代冻结的实际传输精度契约。
6. 冻结数值容限：按累加和传输dtype给出预先阈值及依据；禁止测试失败后放宽。至少覆盖大logit差、不同局部最大值、空分片和不均匀位置。说明参考验证范围并不等于checkpoint精度验收。
7. 定义原始latency、token-ready、state-ready、elapsed、ideal-overlap、preload、post-output、wall time及KV统计。保留旧字段，新的评价契约单独版本化。
8. 给出KDA和层间保守布局：leader完整hidden/norm/AttnRes，attention并行，wo归约；MoE每请求唯一dispatch owner，EP8共享同物理GPU。

## 正确性与成本检查（不执行模型）

- 手算B1/H96/T8/C1,C8的head归属、KV重复倍数、partial/A2A缓冲字节。
- KDA norm不能每片独立执行；state/conv不同轴不得混切。
- 量化block/scale、SiTU两半配对、权重ID语义必须列为显式检查项。
- 在代价账本中区分一次性preload、每token投影、扫描、merge、pack和状态写回。
- 所有无法确认的内容保留unknown，不编造性能收益。

## 输出与交接

输出到上述artifacts/01目录：

- `audit.json`：覆盖、status、hash、前沿核对、数据缺失。
- `contract.md`：函数证据、分组/布局、数值和计时契约，明确C1/C8最小范围。
- `cost_ledger.json`：公式、输入参数、单位、rank与group统计约定、尚未校准项。
- `handoff.json`：status、source_hashes、data_hashes、modified_files、commands、checks、known_limits、blocked_items、next_stage_allowed、budget_used。
- 如需复现统计，提供仅解析数据的脚本，不导入执行实验入口。

## 验收、预算和停止

- 预算2–4小时，0次仿真。达到产物和审计要求即停止，不追求理论全局最优。
- PASS要求C1/C8契约明确、成本空间不矛盾、现有数据核对可复现。严重数学/布局问题未决则PARTIAL或BLOCKED，next_stage_allowed=false。
- 数据不可访问时列路径及错误，继续源码契约分析，不能将数据审计标通过。
- 不以收益为验收条件；完成后仅报告这四项产物和阻塞，不进入阶段02。
