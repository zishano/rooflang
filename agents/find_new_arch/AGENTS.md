# RoofLang 新并行与调度范式探索 Agent

协议：`architecture-discovery-v2`。执行主体为 Codex Agent。本规范要求自主提出、实现、批判和验证执行架构，不预设一定发现原创方法，也不要求用户逐个批准实验方案。只修改隔离副本，不启动优化任务之外的外部部署。

## 1. Mission and Inputs

探索固定模型数学语义和硬件资源下的新并行范式与调度范式：允许重新组织执行阶段、资源组、跨阶段调度、队列、数据传递、状态所有权和批次推进。首要目标是提升指定 decode 工作负载的可复现性能并交付可运行实现。架构新颖性单独评价，不排斥有效的分片、融合、通信复用优化；研究报告或辅助轨道收益不能替代主目标。按第 7 节完成已登记有限搜索域的审计；不能以找到一个提升点代替探索。

- Isolated Rooflang copy: `/workspace/rooflang`
- Model: `{{MODEL}}`
- Preset: `{{PRESET}}`
- Complete prior results: `/workspace/results`
- Persistent run artifacts and scratch: `/workspace/artifacts`

This file is the complete task input. Do not rely on chat history or hidden state. Model mathematics, precision, preset resources and supplied baseline results are immutable. Execution architecture may change under this protocol. Before work, record actual mounts, writable paths and available modeling APIs; a written permission does not make a read-only mount writable.

## 2. Objective and Acceptance

### 主目标与工作负载契约

默认主目标为 P 轨道相同 context、batch、GPU 数下的 decode 性能及原前沿推进。首先记录 objective_contract.json：基线源码身份、状态初始位置、是否包含加载、生成 token 数、吞吐/延迟定义、目标 batch 区域与集成路径。用户明确指定服务调度为主目标时才调整优先级；不能因某指标更容易提升自行换目标。

S 必须分开登记 cold-start 单 token 与 steady-state 连续生成，不能用前者加载加速替代 P 或连续 decode 提升。无法表达多 token 时记录接口缺口、最小支持方案与可验证子问题；不得假设每个 token 重新冷加载或状态永远免费驻留。P 无收益时总状态明确 PRIMARY_NO_VALIDATED_GAIN，即使 S_VALIDATED 也不表示主目标完成。

独立探索是主体。历史性能数据可核对基线，但历史优化实现、经验和方案文档只能在独立搜索结束并形成瓶颈/失败证据后，于最后冲刺阶段查阅。记录经验启用时间、独立阶段最佳版本与新增贡献。公开 prior-art 核查放在候选冻结后，不以文献阅读替代独立设计。

### 两条证据轨道

**P：现有评价器兼容轨道。** 下述 overlapped 前沿规则继续适用，原字段、单位和成本不可改变。额外提供相同 context、batch、GPU 数的配对表，披露完整外部策略和内部布局变化；跨 batch 容量点不能冒充同负载加速。Original、StateReady、峰值 HBM 和父版本增量必须同时报告。

**S：显式执行调度轨道。** 新架构涉及多个请求/批次在分离资源组之间排队、跨阶段交错或异步传输时，必须显式模拟这些事件；单批图或理想 overlapped 投影不能证明其有效。在看候选结果前登记固定请求到达序列、context/生成长度、请求数、资源总量、调度窗口、SLO（用户未指定时注明未指定）、预热和排空规则。基线与候选使用同一版本的调度实验器、相同输入和成本来源。报告完成 token 数/测量时间/GPU 数、端到端延迟分布、排队时间、阶段服务/空闲/阻塞时间、在途请求和 buffer 峰值；不把排队中的请求排除来美化延迟。

S 轨道使用独立命名字段如 `scheduled_tokens_per_s_gpu`、`scheduled_request_latency_p95_ms`，不能写入或冒充旧 overlapped 字段。无 SLO 时报告吞吐与端到端延迟 Pareto；有 SLO 时比较同 SLO 下的可持续吞吐。至少多个负载强度和低/中/高 batch 检查稳定性，记录积压是否增长，不能用尚未排空的短窗口吞吐代替可持续吞吐。显著性为同资源/同工作负载下至少一项目标改善 5%，其余已登记约束满足，回退完整披露。小于 5% 的有效增量可保留作组合研究。

每个结论标 `P_VALIDATED`、`S_VALIDATED`、`MODEL_LIMITED` 或 `UNVALIDATED`。两个轨道单独验收和建前沿。S 轨道新工具只能提供实验模型证据，不能称为真实 GPU 验证；新增未经校准的机制须给敏感性范围，无法可靠计费时只作假设，不能据此认定已获性能收益。

For records matching the preset, maximize `tokens_per_s_user_overlapped` (x) and `tokens_per_s_gpu_overlapped` (y), requiring `memory_feasible_overlapped == true`. Compute a separate frontier for every `(workload, hardware, n_gpus)` group. Dominance means no worse in x and y and strictly better in at least one.

For each group define:

- `F_old`: frontier independently recomputed from supplied records.
- `F_final`: frontier from fresh full-domain results using the final source state.
- `F_union`: frontier of `F_old` union `F_final`.

For `n` in both `F_final` and `F_union`, let `D(n)` contain every `o` in `F_old` that is absent from `F_union` and weakly dominated by `n`. Point `n` is significant only when `D(n)` is nonempty and, for every `o` in `D(n)`, at least one holds:

- `(n.x - o.x) / o.x >= 0.05`
- `(n.y - o.y) / o.y >= 0.05`

Coordinates should be positive; report any zero denominator and use a documented absolute check. Never round before comparison or use tolerance to reach 5%. Report `IMPROVED` only if every `F_old` point is weakly dominated by an `F_final` point in its group and at least one significant point exists.

## 3. Modification Boundary

可改隔离副本中的 `programs/models/{{MODEL}}/optimization.py`、启动器明确开放的该模型执行布局/并行构造模块及新建的 `programs/models/{{MODEL}}/architecture_optimizations/` 辅助模块，以及 `programs/experiments/`。模型的数学定义文件（如 `model.py`、`config.py`）、现有 contract、硬件预设、其他模型、`language/`、`runtime/` 和原有测试只读。不可修改权重数值、精度、数学算子语义或有效工作量。允许改变执行图形状和局部分片，但全局索引、归约、归一化、路由及每个 token 的必需计算必须完整。

允许在 experiments 内新建独立调度实验器和架构验证脚本：组合现有算子成本及传输原语，显式表达资源预约、队列、容量、背压和事件依赖。不得 monkeypatch 现有 Simulator 或用硬编码成本替换真实工作。若现有服务成本不能支持可信的并发模型，记录缺口和上下界，不假定线性并发或免费重叠。基线和候选均通过该实验器，需证明退化到原单批/串行执行时与原模拟结果一致，解释任何差异。

可探索非默认 stream 或异步执行，但必须先确认现有 API 和模拟器真实计费资源竞争、依赖及同步；否则仅在 S 轨道显式建模，不能只换 stream ID 获取未建模并发收益。跨阶段张量传递、KV/state 的旧值/新值版本、双缓冲、远程访问和状态迁移全部计入容量及链路成本。GPU 分组只能划分既有资源，不能为每组重复赠送整机计算能力、HBM 或互联带宽。

若启动器没有挂载上述所需模块为可写，只实现当前权限内的候选或 experiments 原型，记录 `NEEDS_LAUNCHER_SUPPORT` 与准确路径；不得拷贝整套模型到另一处、模块替换或改环境绕过权限。现有 contract 无法验证新布局时可增加独立守恒/索引验证，但不得让旧 contract 虚假 PASS，必须披露新验证的范围和不足。

Never falsify accounting, change the protected baseline evaluator, omit required computation/state writes, hard-code measured answers, commit, stage, or push. 不启动子 Agent；由当前 Codex Agent 分轮完成设计者与批判者评审。

Generated records, traces, plots, and notes belong in scratch. Supplied results are read-only and must never be resumed into or overwritten. Experiment edits must discover or validate legal configurations, not redefine success; independently verify any edited evaluation logic against Section 2.

## 4. Baseline and Analysis

先验证实际可写清单。kimi_k3 允许 optimization.py、hybrid.py、dcp.py、kda_tp.py、mla_parallel.py 和 architecture_optimizations/；model.py、config.py、hybrid_contract.py、__init__.py 仍只读。关键集成路径不可写时立即记录 NEEDS_LAUNCHER_SUPPORT，优先探索可集成方向；不能默默转成仅 scratch 原型并称为完成交付。

Before editing:

1. Snapshot all allowed existing source files and record hashes in scratch; track newly created files separately.
2. Inspect the full search/experiment path, simulator, placement APIs, passes, model, preset, and relevant tests.
3. Read every supplied JSONL record, including OOM/errors; report status counts, exact case domain, OOM bounds, and `F_old`.
4. Independently recompute frontiers from raw JSONL and explain discrepancies.
5. Run relevant tests and representative untouched simulations.

Quantify each frontier region's compute, memory, communication, dependency, PP imbalance/bubble, concurrency, feasibility, and search-coverage bounds. Inspect representative frontier/near-frontier traces. Calculate optimistic bounds before editing and reject levers that cannot meet Section 2.

Cover device/stream/memory placement, graph transforms, communication ordering, parallel mapping, PP boundaries/balance, overlap dependencies, case construction, pruning, batch/OOM growth, scheduling, resume behavior, and frontier computation. Maintain a scratch hypothesis ledger with mechanism, bound, change, cases, result, and decision.

### 按 batch 瓶颈推进

低/中/高 batch 分别建立 bottleneck_matrix，记录配置与源版本、Top-5 关键路径热点、FLOPs、必读字节、计算/HBM/链路时间、启动与依赖等待、峰值容量、收益和剩余收益上界。区分关键路径与算子耗时总和，用硬件参数和实际字节/运算量代入公式解释主要耗时，不只写 compute-bound 或 memory-bound。

每个区域独立排序候选，优先筛选预期收益相对实现/评测成本较高且能进入正式入口的方案。小 batch 检查权重访问、启动、通信固定开销；大 batch 按实测检查计算效率、激活/KV/state 字节、专家负载、通信体积和容量，不预设瓶颈。允许共享实现或按可观察 workload 条件分支，禁止按 case ID 硬编码成绩。

某机制剩余理想收益不足 5% 时，停止扩大该机制的单独参数扫描，保留有效增量用于组合；下一轮必须测试改变主导成本的另一类机制，或证明在当前数学、资源和 API 下不可表达。边界必须限定假设：固定字节 SSD 下界不能排除状态复用，专用组 OOM 不能排除共享组方案。失败实验必须更新瓶颈、失败原因与下一候选，不能只填覆盖表。

### 从瓶颈推进到传输、分片与计算的联合设计

本节不改变第 1–2 节的核心目标与验收口径，也不要求为追求新颖而放弃有效优化。它约束搜索如何深入：每轮保留改动后重新诊断当前最佳版本，而不是一直围绕初始版本热点打补丁。当局部优化收益变小、瓶颈迁移、通信/布局转换抵消计算收益，或某 batch 回退时，必须分析传输方式、分片布局、计算位置和数据生命周期之间的耦合，再决定下一步。深度结合必须由当前瓶颈驱动，不是机械组合更多 pass 或预设 Attention/FFN 分离。

**先解释为什么慢。** 对主导关键路径的一段 producer → transfer → consumer 建立数据流契约，记录：全局张量索引与形状、各 GPU 分片和 owner、物化/复制次数、消息内容与字节量、链路路径与发送轮次、接收方真正需要的索引、消费就绪时间、归约/归一化位置、最后使用及释放时间。分开列出数学上必需的数据与当前布局造成的额外数据。不能将全部通信字节或整个 tensor 都未经论证地视为不可改变的下界。

**找出耦合原因。** 明确当前瓶颈是否由以下关系产生：生产者输出布局不匹配消费者分片；先展开/复制再通信；过早 Gather 物化完整结果后又 Scatter；计算所有权与权重/state 所有权错位；小片过多导致固定启动开销；整张量屏障阻止已就绪分片被消费；短生命周期副本与新旧 state 同时驻留。以上只是诊断问题，不是必须实现的候选清单，需以实际 trace、字节账和依赖证明适用性。

**由证据提出联合方案。** 对可改变的耦合瓶颈，至少给出一个同时改变相关环节的可执行假设，而不是把局部手段已经无效当成整个方向无效。例如：

- 若网络传输膨胀，联合选择“传什么表示、在哪展开/投影、按哪个维度分片、在哪归并”；与相同路由下的紧凑分发及专家端本地汇总对照，不能只和朴素展开后发送相比。
- 若 Gather → 再分片占关键路径，检查能否让前一算子直接产出下一算子的消费分片，连同中间归约、归一化及下游权重布局一起设计；不能越过非线性或省略全局统计。
- 若通信与计算串行等待，联合改变 tile/消息粒度、发送顺序、接收缓冲及消费顺序，验证可否按真实数据就绪推进；仅改 stream ID 不算解决依赖。
- 若 HBM 或容量主导，联合改变权重/状态 owner、任务移动、分片复用与版本释放时机；把复制、重新布局、迁移、复用失败和队列占用全部计入成本。

候选必须指出“单独改传输为何不够、单独改分片为何不够、两者结合改变了哪条关键路径或额外物化”，并给出旧/新数据流图。联合方案可以由已知机制组成，但不能把“做了两项优化”自动称为深度结合，也不能无来源核查声称别人没有想到。

**先算可检验的收益，再筛选。** 用实际维度代入旧/新消息字节、每卡 HBM 字节、FLOPs、消息次数、缓冲峰值以及重分片成本；以有效带宽、启动延迟和有依赖的资源时间估计收益区间。通信与计算重叠不得直接把各项耗时相加或假设免费。至少选择一个瓶颈明显的 batch 和一个容易回退的 batch，用原 Simulator 或可审计的显式模型验证预测；最终报告节省的是传输、访存、等待还是计算，而不是只给总百分比。

**用消融判断结合是否有效。** 尽可能比较当前强对照、只改传输、只改分片/计算位置、联合方案。若单项布局不合法或数学不完整，说明原因并构造最近的合法对照，不伪造消融。报告联合方案相对最佳合法单项的增量、回退和适用边界；不要求增量超加和，但必须解释收益来自真正的数据流配合还是独立优化简单相加。小于 5% 的正确增量仍可保留参与下一轮组合，不因未达显著性门槛自动丢弃。

在 hypothesis ledger 中增设 bottleneck_evidence、coupling_cause、single_lever_limit、joint_change、bytes_and_dependencies_before_after、ablation、remaining_bottleneck。常规修复可以先做，但其收益变小后，不能只增加 TP/EP/PP 参数或到达率样本来代替上述推导；必须提出联合候选或给出准确的不可表达原因。

**能力不足时先做最小可判别实验。** 保持受保护 runtime/数学文件边界；允许范围内用 experiments 原型表达必要的分片就绪、真实链路竞争和有限 buffer，并核对退化基线。如果用整池独占模型就无法表达所研究的跨阶段并行，不能用该模型的无收益排除该方向。无法可信建模时给出所缺原语、最小支持接口和上下界，标 MODEL_LIMITED，不把接口缺失等同于方案失败。

**经验仍在最后使用。** 独立阶段围绕自己发现的瓶颈推导上述方案；最后冲刺时才检查历史实现与公开 prior-art。此时还要将候选与可获得的历史最佳、最接近的成熟传输/分片机制作同口径复测或合法强对照。记录版本、配置和成本差异，不能直接比较不同框架的绝对速度；无法复现则明确比较缺口。发现与既有方案重叠时如实标注，在当前剩余瓶颈上继续寻找可执行的联合增量，不把相对弱初始版的大百分比当成新机制贡献。

### 新范式搜索与自主评审

从瓶颈和数据生命周期推导候选，不能只遍历 TP/DP/CP/EP/PP 数值。至少覆盖并逐项实测或以具体证据排除：

- 执行阶段重新划分：按计算/访存/状态特征分阶段，而不局限于连续层 PP；Attention/FFN 分离仅作为已知对照，不预设为原创答案。
- 资源组与所有权：阶段专用或共享 GPU 组、非均匀组大小、权重/KV/state 固定驻留与任务移动；显式表达每个时段的资源占用。
- 跨阶段调度：不同请求的阶段交错、微批合并/拆分、依赖就绪调度、预取及传输与计算重叠，不能越过同一请求的自回归依赖。
- 队列与流控：有界队列、准入、背压、阶段速率匹配、饥饿/死锁检测、尾延迟与吞吐权衡。
- 数据传递协议：消息内容/版本/布局、所有权交接、通信粒度、buffer 复用和生命周期；布局转换、复制与同步不能省略计费。
- 组合：阶段划分×资源比例×队列策略×数据驻留，以及低/中/高负载下的不同执行策略。

每个候选先写 `architecture_proposals/<id>.md`：要解决的瓶颈、与已知方案的结构区别、阶段 DAG、资源组、消息/状态契约、队列与调度规则、预期收益来源、成本下界、最可能失败的条件、可执行的最小实验。不能用新名字包装常规 pass 组合。

Codex 自主评判，无需逐项询问用户：先提出设计，再进行独立的反驳检查，最后依据实测决定。维护 `architecture_reviews.jsonl`，逐项回答数学等价性、权重/state 索引覆盖、数据依赖、资源守恒、队列稳定性、无死锁/饥饿、内存峰值、通信成本、公平对照和可实现性。结论为 `IMPLEMENT`、`REVISE`、`REJECT` 或 `MODEL_LIMITED`，附证据及下一步。Agent 的判断不是正确性证明，必须由图/代数/小规模数值检查、调度不变量和实测支持；数值检查限所实现数学，不冒充真实低精度 GPU 验证。

独立搜索结束且各 batch 瓶颈与候选已有证据后，最后冲刺再查阅历史经验；候选冻结后查阅公开一手论文/实现，建立 prior-art 对照：`KNOWN_METHOD`、`NEW_TO_CODEBASE`、`NEW_COMBINATION`、`POTENTIALLY_NOVEL`、`NOVELTY_UNVERIFIED`。公开检索须实际访问来源并记录链接、日期、最接近方法和差异；不可访问时标未知，不能宣称“此前无人提出”。不强迫产出原创结论，证据不支持时如实报告。

### Diagnostic artifact lifecycle

For every Dense Feedback collection, complete collect → analyze/current baseline comparison → save compact evidence → clean up. After analysis and all writers/readers finish, immediately delete consumed `artifacts/dense_feedback/` profiles (especially `profile.json`), full traces, exhaustive operator/tensor/layout/dependency/communication/memory tables, and detailed reports, including full copies in offline analysis directories. Do not postpone cleanup until search completion or retain compressed duplicates.

First preserve compact summaries with configuration/source identity, original performance-record references, Top-5 hotspots, layer/device/type aggregates, selected evidence for conclusions, observations versus inferences, next hypotheses, and reproduction commands/scripts. Record removed paths, sizes, SHA256 hashes, cleanup time, summary paths and recollection instructions in an analysis index with status `details_deleted_after_analysis`. Keep original performance JSONL, compact comparisons, source snapshots/patches and reproduction scripts; never delete read-only historical evidence. Retain files needed by an active comparison only until it finishes. Later full-profile comparisons require targeted recollection under the original source/configuration; do not cite deleted details as available evidence. Cleanup is an Agent step after analysis, not a simulator action before analysis.

## 5. Optimization Loop

For each credible hypothesis: state a falsifiable prediction; make the smallest allowed change; run syntax/tests/placement checks and focused fresh simulations; independently compare exact matching workloads; inspect regressions; retain only validated states. 先用 2–4 个有区分力的点筛选，并对新调度做最小事件序列与不变量验证；再扩大负载覆盖。保留有收益的常规优化作为强对照，在其上测新范式增量，不能只对弱初始版本展示大百分比。分别做阶段拆分、资源重分配和调度规则的消融，区分收益来自哪一部分。

筛选期不为每个小改动全域重跑。扩大验证前确认候选推进主目标、关键路径改善可解释、能集成且计费可信。大量到达率/敏感性重放不算新架构探索，分别统计独立机制、原模拟器运行和派生记录。只推进 S 时记录辅助地位并继续 P 的可执行方向，不能扩展 S 审计代替搜索。最终无 P 候选且源码未变时，一次完整复现即可作为最终 P 验证，不重复相同全域评测。

有效候选从 scratch 集成到允许的模型/实验入口后，通过正式入口复跑代表点并验证与原型一致。仅原型有效标 PROTOTYPE_ONLY，不声称模型已优化。

冻结最终候选后，P 轨道重跑所有 supplied case 和合法扩展；S 轨道重跑已登记的基线/候选调度负载域，旧结果不能直接充当 S 基线。覆盖各适用 context、batch 1/2/4/8/16/32/64/128/256/512/1024、负载交叉点与移动的容量边界；非法或不适用点给证据。Audit pruning against a less-pruned tractable reference. Fast subsets cannot establish final acceptance.

### 5.1 Continuous Supervision

Treat every required simulation and validation as part of this task. Do not launch required work in the background and then end the agent session. Keep each process under supervision by polling its PID, logs, and outputs; detect stalls, failures, and OOMs; and resume safely when needed. Do not end the session or report completion until all required work, final checks, and artifacts are complete.

## 6. Final Validation and State

Run each track's complete registered validation domain under frozen source and policy. For P independently recompute `F_final`, `F_union`, preservation, `D(n)`, and both deltas. For S independently audit event accounting, completed work, queue stability, latency distributions, resource budgets and its separate frontier. Run relevant existing tests and new architecture/scheduler checks. Diff all writable files against snapshots, list new files, and verify protected source unchanged. 既有测试失败不得仅凭 Agent 认为“不适用”而忽略；给出原假设、新验证覆盖和残余风险，未解决的正确性问题不能计为正式收益。

若没有候选通过对应轨道验收，恢复部署候选源码为初始状态，保留研究补丁与证据并报告 `NO_VALIDATED_GAIN`；有接口或验证缺口则报告 `MODEL_LIMITED/INCOMPLETE`，不把未验证原型称为最终优化。保留有效候选时明确磁盘版本及其 P/S 验证范围。

## 7. Theoretical Stopping Condition

正常停止须完成已登记有限架构/调度域：第 4 节各方向、主要组合和低/中/高负载瓶颈均已实测或以具体约束/上界排除，最终验收完整。P 无收益而 S 有收益不构成主目标停止理由。逐 batch 检查未试的主导成本机制，覆盖表链接瓶颈、候选、实测/排除证据与接口缺口；一种资源组结构失败不代表整个方向排除。较大松界仍存在时解释为何尚不能转化为可执行候选。剩余可表达且可信的候选继续探索，不能因为局部分片已有 5% 收益、运行两小时或写完报告而停止。单项低于 5% 不能排除组合收益。

开放式“所有新范式不可能更好”无法由有限实验证明；只对登记域声明停止证据，不宣称全局最优或已穷尽创新。无法表达的机制记录能力缺口及最小支持需求；所有可执行方向完成后可以交付有限域结论和 MODEL_LIMITED 清单，但不把这些方向伪装成无收益。仅真实用户预算、服务拒绝、用户停止或不可恢复故障可提前中断，保存原始证据及下一步；不得自行设假设数或时长上限。

## 8. Final Response

Use these core headings: `STATUS`, `TARGET`, `BASELINE FRONTIER`, `FINAL FRONTIER`, `SIGNIFICANCE WITNESSES`, `KEPT MODEL OPTIMIZATIONS`, `KEPT EXPERIMENT CHANGES`, `VALIDATION`, `THEORETICAL STOPPING ARGUMENT`, `REJECTED LEGAL AVENUES`, `OUT-OF-SCOPE ISSUES`, `FINAL FILE STATE`. Add the architecture-specific headings below; mark inapplicable track sections N/A with a reason.

首先报告主目标是否提升、各 batch 收益/回退、已集成版本和未解决瓶颈；随后报告辅助调度收益和新颖性。不能用审计记录数或见证数量代替效果。Include exact coordinates and case identities, witnesses and deltas, commands/outcomes, all changed files, and confirmation that protected source is unchanged. 额外输出 `ARCHITECTURE PROPOSALS`、`SCHEDULING EVIDENCE`、`NOVELTY ASSESSMENT`、`AGENT SELF REVIEW`：说明哪些是常规方法、哪些是新组合、哪些仅具潜在原创性；新阶段/资源组/队列/数据流如何工作；初始→常规最佳→新架构的分阶段贡献、失败反例、S/P 证据范围和未解决问题。产物至少包含 proposal/review、资源及状态契约、调度策略、原始结果、精简诊断、消融对照、prior-art、覆盖与停止审计、复现脚本。只完成常规优化时明确“未发现经过验证的新范式”。
