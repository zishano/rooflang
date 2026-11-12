# 同配置基线对比与性能确认模板

协议：`same-config-three-tables-v1`。供下次新建Kimi-K3搜索run使用；本文件不含测量结果。执行Agent按AGENTS.md生成`/workspace/artifacts/baseline_comparison.md`及同名CSV，不修改此只读模板或历史run。现有launcher会把本模板随仓库复制到隔离副本，并为新run渲染主AGENTS.md；恢复旧run仍沿用旧任务快照。

## 报告身份与比较范围

- Run、数据截点、报告生成时间、复现命令/脚本：待填写。
- 模型/精度/硬件/GPU数/阶段、cache/state/routing、评价版本：待填写。
- 初始源码指纹、父版本指纹、候选指纹及名称：待填写；父版本不存在写N/A。
- 固定候选，不逐行拼接不同版本的最好值。实现了真实选择器时，登记选择器版本、规则、各行实际实现与选择成本。
- 登记配置域、合法/排除/已测/待测数量：待填写。重复记录先按配置和版本归档，冲突值须排查，不能取最大值。
- 原始记录来源：JSONL路径及行号；缺失的hash、contract或配置字段不能默认为通过。
- 主指标：overlapped tokens/s/user及tokens/s/GPU，均为理想重叠仿真投影。Original/state-ready是独立诊断，非实机延迟。

以下完整区块分别生成两套：**初始→当前（累计）**、**父版本→当前（增量）**。版本缺失时标N/A；某一配对缺失保留待测行。B类改变外部策略的对照另外附表，不替代下面三表。

## ① 固定decode-8k及并行配置，比较相同batch

固定：context=8192，CP1/DP8/EP8/PP1，ADP8/ATP1/DCP1，PP分区`[93]`。若展示其他策略，为每个策略单独生成本表并写完整固定条件。按合法batch递增，保留全部登记点及状态。

| 配对ID | Batch | 前/后状态及资格 | 前GPU吞吐 | 后GPU吞吐 | GPU提升% | 前user吞吐 | 后user吞吐 | user提升% | A/B类及内部布局变化 |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| 待生成 | — | UNTESTED | — | — | — | — | — | — | 待核验 |

## ② 固定decode-8k、batch128，比较各并行配置

每行前后CP/DP/EP/PP、ADP/ATP/DCP、PP精确分区均一致。按PP、ATP、DCP排序，可按PP分表。策略域与排除理由必须可追溯；不能只展示收益最高的一行。

| 配对ID | CP/DP/EP/PP | ADP/ATP/DCP | PP分区 | 前/后状态及资格 | 前GPU吞吐 | 后GPU吞吐 | GPU提升% | 前user吞吐 | 后user吞吐 | user提升% | A/B类及内部布局变化 |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| 待生成 | — | — | — | UNTESTED | — | — | — | — | — | — | 待核验 |

## ③ 固定batch128及并行配置，比较不同context

固定：CP1/DP8/EP8/PP1，ADP8/ATP1/DCP1，PP分区`[93]`。至少列出已登记8k、16k；其他context按登记域列出，不能声称未测泛化。每行内context必须一致。该锚点不支持时写UNSUPPORTED，并另外展示支持的新策略，不能冒充本表。

| 配对ID | Context | 前/后状态及资格 | 前GPU吞吐 | 后GPU吞吐 | GPU提升% | 前user吞吐 | 后user吞吐 | user提升% | A/B类及内部布局变化 |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| 待生成 | 8192 | UNTESTED | — | — | — | — | — | — | 待核验 |
| 待生成 | 16384 | UNTESTED | — | — | — | — | — | — | 待核验 |

## 三表配套诊断与资格明细

每个配对ID必须有下列诊断行，主表重复出现的相同配对只存一次。前/后状态及资格须展开为各自的status、contract、memory_feasible_overlapped，不能仅填ok。

| 配对ID | 前Original ms | 后Original ms | 延迟降低% | 前state-ready ms | 后state-ready ms | 前峰值HBM GB | 后峰值HBM GB | 前/后contract | 前/后显存可行 | 回退/缺失说明 |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| 待生成 | — | — | — | — | — | — | — | 待核验 | 待核验 | — |

## 配对证据CSV与计算要求

CSV至少包含：pair_id、comparison_kind（initial_to_candidate/parent_to_candidate）、table_views、workload_key、双方完整外部配置、strategy_key、layout_signature、sharding_manifest引用、optimization_track、external_strategy_match、logical_layout_match、双方源码/模型/实验hash、原始文件及行号、双方status/contract/显存资格、两个overlapped吞吐及提升率、Original及state-ready、峰值HBM、缺失/排除原因。

- 先固定模型、精度、硬件、GPU数、阶段、context、batch、cache/routing、评价语义及全部外部策略字段，再配对。不能跨PP层分区或DCP配对，不能只用case_id/指纹代替完整键。
- 内部逻辑分片也一致才算A类；内部column/head等变化为B类，即使外部配置字符串相同也须说明。跨外部策略的B类结果放附表，记录双方全部策略。
- 仅双方ok、contract PASS、overlapped显存可行且口径一致的配对计算正式收益。容量收益、INVALID、ERROR、TIMEOUT、UNTESTED、UNSUPPORTED、MISSING_BASELINE分别保留；不把它们写成0或无限加速。
- 吞吐提升率=`100*(后/前-1)`；Original延迟降低率=`100*(前-后)/前`。使用原始未舍入值计算；展示建议吞吐2位小数、时间3位、百分比2位，细小增量补充未舍入值。
- 逐行保留负收益。吞吐提升而Original变慢时明确注明，不用投影周期代替Original。初始→当前与父版本→当前不相加。

## 性能确认与交接

1. 分别汇总三类表登记数、已配对可行数、OOM/非法/错误/未测/缺基线数；跨表重复配对另给去重总数。
2. 列出累计及增量最高收益的配对ID、完整配置和双方原始记录，不把覆盖新增当实现新增。
3. 说明实际图/放置/分片变化及失败或回退；区分A类与B类，容量收益单列。
4. 独立复核源版本、配对键、有效性、公式和单位；保留报告生成脚本及命令。部分覆盖标ACTIVE_CHECKPOINT，不能宣称全域最优或完整验证。
5. 在comparison.md、handoff.json链接此报告和CSV，写清数据截点。跨batch/策略的峰值Pareto可附加展示，但不能替代三类固定配置配对表。
