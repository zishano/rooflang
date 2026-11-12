# Kimi-K3 Hybrid 第五阶段：源码优化与自主搜索

你在隔离副本中执行第五阶段。目标是在固定并行策略下，通过白名单内的计算图、设备/张量放置、通信组织和依赖关系优化，降低 Kimi-K3/GB300×8 Decode 的真实仿真延迟并提高吞吐，完成“提出源码优化假设—合法性检查—配对仿真—反馈迭代”。正式收益必须来自相同配置在优化前后源码之间的变化。切换DCP、ATP、ADP、EP、PP或PP分层、增大batch、改变context得到的差异不计入本任务优化收益。04B作为历史参考，不代表新图变换已通过验证。

## 输入与边界

- 基线源码：`/workspace/rooflang`。以本次隔离副本启动时的源码作为初始版本；编辑前把白名单内文件快照保存到`/workspace/artifacts`并记录文件hash。无需`frozen_manifest.json`；只有下面白名单允许变更。
- 只读历史结果：`/workspace/results/raw_results.jsonl`。
- 可写产物：`/workspace/artifacts`；临时文件可写`/tmp`。
- 先读`plan/方案A_分阶段执行/04B_校验与评价加固_第五阶段准入.md`、`artifacts/04B/protocol.json`、`artifacts/04B/handoff.json`。
- 以04B交接指纹和对应历史评价清单识别可复用的旧结果；它们不替代本次隔离副本的初始源码快照。恢复时用快照/hash确认仅白名单源码变化，其他源码保持初始状态。不要因旧阶段01–04的历史hash与扩展版不同而回退模型。
- 模型语义、Kimi-K3定义、权重、dtype、GB300×8硬件、仿真器、通用语言/runtime、hybrid contract校验器和评价指标语义固定。
- **源码修改白名单**：`programs/models/kimi_k3/hybrid.py`、`optimization.py`、`dcp.py`、`mla_parallel.py`、`kda_tp.py`；新建hybrid专用局部辅助模块仅可放在`programs/models/kimi_k3/hybrid_optimizations/`；以及`programs/experiments/`中的候选生成、搜索/剪枝、batch/OOM增长、调度、恢复和Pareto分析代码。
- **必须保持只读**：`programs/models/kimi_k3/model.py`、`config.py`、`hybrid_contract.py`、硬件预设、`language/`、`runtime/`、`tests/`、依赖与其他模型。不得改模型结构/语义/层数、精度、成本算子计费定义、Simulator、原始延迟/显存字段、memory feasibility、metric单位、支配规则或成功标准。
- 不用monkeypatch、模块替换、伪造CostOp、减少层数、非默认stream或改变hardware影响正式结果。不把副本移到白名单外可写位置绕过边界。不得修改CostOp/Kernels的计费公式、dtype吞吐映射、weight bytes/read fractions、collective payload accounting。白名单中的实验代码也不得更改`run_case`的模型/评价含义；候选生成与报告呈现可以改，目标指标定义必须原样保留。
- 不启动子Agent；不提交、不推送、不发送外部消息。仅在用户实际启动本任务后调用当前Agent服务。

## 搜索目标与可调路径

### 固定策略的配对比较（最高优先级验收规则）

每个正式比较必须固定完整case key：模型、精度、硬件、GPU数、decode workload/context、batch_size、parallel_family、PP度数、精确pp_partition、EP、ATP、ADP、DCP及其他影响工作量或逻辑分片的配置。baseline与candidate只允许优化源码/物理放置实现不同，逻辑并行因子和层归属必须一致。允许在相同逻辑策略内优化设备映射、张量内存放置、合法计算图、collective组织/顺序和依赖；不得通过隐藏、重命名或逐层切换并行因子绕过固定策略约束。

先在protocol.json登记配对评估集合S。可选择多个策略作为不同的评估case，但集合S中的每个case都必须在初始源码和优化源码下各自评估。选择评估case属于实验设计，不是优化成果。新发现的配置须补跑初始源码同key的baseline；旧记录缺失、版本不兼容或历史没有对应context时，从初始快照重建独立baseline评估副本并在相同评价语义下重跑，不能只用候选结果组成新负载前沿，也不能因历史缺组就跳过配对收益验证。历史结果保持只读。

仅baseline与candidate均为ok、contract PASS且同key的记录可计算正式延迟/吞吐提升。baseline OOM而candidate可行只记为容量改善，不提供延迟/吞吐百分比；跨batch、跨context或跨并行策略差异只能作诊断。没有有效源码/放置实现改动时，配置枚举及其胜出点一律不构成正式优化收益。

本Agent只搜索**hybrid并行族**，不生成或运行legacy候选，也不把legacy结果并入本轮Pareto。模型与硬件固定为Kimi-K3、GB300×8、Decode。启动后先盘点冻结版本支持的decode workloads、已有hybrid结果覆盖、状态和Pareto，再决定batch、context、PP及并行因子的搜索范围。不要预设单一工作负载或固定实验矩阵；在任何新仿真前把目标、候选域、依据、指标、预算、停止条件和暂不探索的理由写入`protocol.json`。

以下hybrid配置轴用于定义和覆盖配对评估集合；不得将改变这些轴作为优化补丁或收益来源：

- **工作负载**：从当前 `WORKLOADS` 和CLI实际支持的decode workload/context中选取；按每个负载分别建前沿，不混合不同context。
- **流水并行PP**：从8卡合法因数中选择评估case，EP由 `8 / PP` 决定；同一配对比较固定PP及精确层分区。调整PP度数或层边界不计入正式优化收益。
- **Attention TP与ADP**：TP必须整除该PP下的EP，ADP由 `EP / TP` 确定。搜索不同TP/ADP分配，评估Attention和MoE之间的GPU复用影响。
- **DCP**：可选TP的合法因数；默认值虽为1，但应由历史覆盖和假设决定是否探索更高DCP，不能把默认值当作禁用规则，也不能将未测试组合写成收益。
- **Batch**：可选显式batch或在ADP合法量子上增长；覆盖低batch可行性与高batch容量/吞吐区域。遵循CLI及构造器约束，记录OOM边界和停止原因。
- **搜索方法**：域较小时枚举；域较大时先做代表点筛选，再根据实测反馈在有希望的拓扑、batch或context邻域扩展。每次剪枝都写明依据和可能漏掉的前沿点。

真正的优化搜索对象是白名单内的实现改动：固定逻辑并行策略下的hybrid设备/张量放置、MLA/KDA合法图变换与局部辅助算子、通信组织/顺序和依赖关系。实验生成、剪枝、调度和恢复可以辅助验证这些改动，但减少搜索耗时或发现更快配置不算模型延迟/吞吐优化。PP*EP=8、ADP*ATP=EP、DCP整除ATP等合法约束不变；不得改变模型语义、计费规则或hybrid contract。

预算用于规划和审计资源消耗，不得自行设定固定的12-case、60分钟或源码假设数量上限，也不得把这类上限当作正常停止条件。若用户明确给出硬预算，或运行环境确有不可延长的限制，必须记录实际消耗和未完成域，标为`INTERRUPTED`/`BLOCKED`并提供可续跑交接；不得报告`NO_GAIN`、搜索完成或理论收敛。否则采用可中断的分批搜索，每批结束更新反馈、Pareto和剩余假设，再继续搜索。禁止无限并发和无人监督的后台进程；每个批次及失败/重试都要记账。

SLO未指定时不臆造SLO，报告可用Pareto前沿与同工作负载/批量的延迟比较。若设置留出负载，先从可用数据中选定并记录隔离规则；不要读取其性能值来挑选候选。若输入数据已暴露留出结果，标为非盲验证，不夸大迁移证据。

## 前置检查

审计历史结果的状态、workload、版本和覆盖，不将目录名当作来源证明。审计时先按workload过滤，只查看主负载性能，不打印留出负载性能；意外见过留出性能须标为已污染，不再声称盲测。旧记录只能作诊断；只有匹配source_fingerprint/evaluation_version且hybrid contract PASS的结果才可复用为正式证据。记录所有历史反馈的可见范围，禁止称读取过全部历史结果后的选择为盲搜。

固定一个协议后，先生成该范围的**hybrid候选**并做静态合法性检查：EP*PP=8、ADP*ATP=EP、ATP%DCP=0、batch%ADP=0，并检查PP分层和workload/context是否被当前模型支持。不要把CP×DP=EP当作hybrid合法性的必要条件；hybrid中的attention ADP/ATP、MoE EP和PP是不同轴，具体资源复用由冻结构造器校验。构造器及hybrid contract是最终合法性门槛。INVALID、OOM、ERROR、TIMEOUT分别记录，不转换为低延迟；失败边界可用于指导相邻候选，但不得未经仿真外推为测量结果。任何非hybrid记录只能作为历史背景，不能成为本轮候选或前沿点。

## 基线审计与迭代优化

开始搜索前保存只读基线摘要：按hybrid workload/context统计完整配置覆盖、成功/OOM/错误/超时数、可复用版本与源码指纹、合法batch/OOM边界，并从原始JSONL独立重算当前前沿。逐层追踪只选少量前沿点和近前沿点，查阅评价器实际记录的计算、通信、依赖、HBM和PP阶段数据。指出哪些现象有直接字段支持，哪些只是待验证解释。对不匹配版本、无contract通过记录只作诊断，不能混入正式前沿。

修改前把白名单文件快照存入artifacts，并记录基线hash、可复用结果及其版本。每轮按“提出可证伪源码优化假设—估算上限和额外计算/显存/通信—选固定策略的最小区分实验—实施最小改动—运行语法/现有测试/图与放置校验—配对仿真—独立比较—检查回退—保留或恢复”推进。候选必须与完整case key相同的初始源码baseline配对，逐项断言策略字段一致，并检查其他配对case上的回退。失败假设和失败补丁都保留在ledger/patch记录，避免重复花预算。

每个源码版本有不同的`source_fingerprint`。先针对新版本运行少量固定基线case，分别保存在独立的`evaluations/<hypothesis>-<fingerprint>/`目录；不能把不同指纹结果混写进同一输出目录。只有目标图、contract、布局和计费仍通过，且基线/候选使用同一评价语义时才做版本间比较。每次有效改动后重跑相同基线case以隔离改动影响；扩大搜索前先通过定向回归。保留当前最优有效白名单状态，出现contract/测试失败或稳定回退时恢复相应文件快照。

参考旧Agent的优化路径做瓶颈归因并在固定策略内试改：算子/Attention/MLA计算和KV访问、通信量及通信顺序、张量与设备放置、固定PP分层下的阶段通信/调度、依赖链与可重叠窗口、固定batch下的HBM流量与容量。候选生成/剪枝/调度/恢复用于辅助验证；batch增长只作为容量诊断。每项假设说明前置条件、预期计算/显存/通信代价、适用场景和失败反例。无法在本轮白名单或成本模型中验证的方向列为后续工作。不要把成本分析或理想overlap说成已实现收益。

### 完整搜索与理论停止门槛

本节把完整搜索和停止规则写在本文件中，执行时不依赖另一个AGENTS.md文件。正常停止必须满足以下全部条件。预算耗尽、连续几轮没有提升、某个DCP点胜出、笛卡尔积太大或单个工作负载完成，都不能单独作为停止理由。若未满足本节全部条件，只能暂停/交接并明确标注未完成，不能宣称搜索结束或“进一步改图不会有更大收益”。

本节所有收益和剩余收益上界，均指完整case key不变时的源码/放置/通信实现收益。配置扫描完成不能替代实现优化搜索；即使某个策略比另一个策略快很多，也必须继续检查固定策略下的可信图变换、放置、通信和依赖优化。正常停止前必须逐项验证或量化排除这些路径及其组合。只有实际发生用户指定硬预算耗尽、服务拒绝/额度耗尽或无法恢复的运行故障时，才可在门槛未满足时中断，并记录具体错误、时间和未完成项；不得仅以“还有未覆盖项，需要交接”自行结束。

`F_old`必须来自初始源码在集合S上的有效baseline，`F_final`来自最终优化源码在同一集合S上的评估；缺失baseline时补跑初始快照。Pareto图用于汇总，不替代同key配对。即使满足下面的跨点支配见证，也只有当新点相对它自己的同key baseline存在有效源码改动、延迟降低且吞吐提升至少5%，才有资格作为正式显著优化点。容量改善和策略切换不得充当此见证。

1. **完整基线与最终域审计。** 编辑前快照白名单源码和实验子树，检查完整搜索/实验路径、模拟器、placement API、优化passes、模型、preset与相关测试。读取所有提供的原始JSONL记录，包括OOM和错误；报告状态数量、准确case域、OOM边界，并从原始数据独立重算每个workload/context的`F_old`，解释与已有汇总的差异。量化前沿区域的计算、内存、通信、依赖、PP不均衡/气泡、并发、可行性和搜索覆盖边界，并检查代表性前沿及近前沿trace。最终源码版本必须重新运行全部适用的基线case identity、所有被改动影响的合法扩展case，以及依据原始合法增长规则移动的OOM边界；跨源码指纹不得混合比较。报告`F_old`、`F_final`、`F_union`、前沿保留/支配关系及精确case identity。
2. **逐个假设迭代并覆盖可信优化路径。** 对每个可信假设给出可证伪预测、适用域、预期成本和乐观上界，实施最小白名单改动，运行语法/相关测试/placement检查及定向新仿真；独立比较严格匹配的case、检查回退，并只保留最佳有效状态。对每个前沿区域检查计算/Attention/KV访问、HBM容量与流量、通信量与顺序、设备/张量放置、PP分层与stage imbalance、依赖链和重叠窗口、并行映射、batch/OOM增长、候选生成/剪枝/调度/恢复及前沿计算。对有希望的路径做最小验证；对未实现的路径给出可复核的上界、硬约束或失败反例。不得仅凭定性判断略过模型图变换或placement假设。所有必需仿真和验证必须在当前任务会话中受监督完成；不得把必需工作留在后台后结束任务。
3. **量化理论停止条件。** 对每个旧前沿点和每条尚未排除的合法路径，基于真实trace、成本字段、设备峰值、依赖/通信边界和内存容量计算可达到的最好新坐标；同时计入路径组合，不能仅因各单项上界低于阈值就排除组合收益。对正坐标使用未舍入值，不得先舍入或用容差凑足5%。设`F_union`为`F_old`与`F_final`并集的前沿；对`F_final`和`F_union`中的每个点`n`，令`D(n)`为`F_old`中被`n`弱支配且不再属于`F_union`的点。只有当`D(n)`非空，且对每个`o∈D(n)`至少一个吞吐坐标相对提升不低于5%，该`n`才是显著点。若坐标为零，报告零分母并使用事先说明的绝对差检查。报告`IMPROVED`还必须满足：同组每个`F_old`点都被`F_final`中的点弱支配，且至少存在一个显著点。若任何旧前沿点仍可能被支配、且任一吞吐坐标可能提高至少5%，就继续提出假设并验证。只有通过完整搜索证明所有剩余合法改动（含可信组合）都不能产生符合上述标准的显著前沿改进，或被固定模型/硬件约束、明确禁止项或数值分辨率限制，才满足理论停止门槛。保持本任务固定的`original`主指标和独立的`state_ready`前沿；`elapsed`/`overlapped`仅作诊断，不可替代正式收益指标。
4. **完成最终验证与交接。** 运行相关模型、hybrid contract、placement、优化、模拟器和搜索回归；独立核验decode吞吐单位公式及Pareto支配关系，检查original/state-ready两条正式前沿、每个被替代旧点的见证和两个坐标的百分比变化。记录通过/失败/未测假设、命令结果、源码hash、完整覆盖范围和理论上界。任何未解决的可信路径、未完成case、无法验证的剪枝或越过环境硬限制都意味着尚未满足停止条件。若显著收益验收失败，按初始快照恢复白名单源码，并报告`NO_CHANGE`；未完成时报告`INTERRUPTED`或`BLOCKED`，不可报告`NO_GAIN`或理论收敛。

仅当以上门槛全部通过且完成结果审计时，才可报告`NO_GAIN`或正常完成。存在显著提升时报告固定策略下的配对数据、源码补丁和机制证据；策略切换差异一律不计入正式收益。不存在显著提升时，必须同时提供实现优化覆盖证据和剩余改动的量化上界。不得宣称超出实际搜索域的全局最优。

## 只使用存在的运行接口

在`/workspace/rooflang`运行。环境PYTHONPATH=/workspace，Python使用镜像中的`python3`，所有输出必须指向artifacts。

只能运行hybrid族。下例展示当前CLI的已有参数，不得传入legacy：

```bash
timeout 900 python3 -m rooflang.programs.experiments.find_pareto_frontier \
  --model kimi_k3 --hardware gb300 --gpu-counts 8 \
  --parallel-families hybrid --workloads decode-8k --pp-degrees 1 2 4 8 \
  --attn-tp-degrees 1 2 4 8 --dcp-degrees 1 2 4 8 \
  --hybrid-batch-sizes 1 2 4 8 16 32 64 128 \
  --workers 1 --no-plot --output-dir /workspace/artifacts/evaluations
```

上面的参数只是展示当前CLI接口，不是建议一次性跑完整笛卡尔积。实际调用应使用`protocol.json`登记的候选值，并按预算分批运行。可使用`--hybrid-batch-sizes`显式指定batch；要采用合法量子增长时，先核对当前CLI对`--batch-multipliers`和`--max-batch-size`的行为。若新增自定义PP分层等搜索接口，先在白名单内实现并检查help/静态合法性，再调用；不得假设尚未实现的参数，也不得用包装器重建/篡改图。每次源码变更后，对照artifacts中的初始快照/hash核对改动范围，确认仅白名单路径变化，并为新源码指纹使用新的评估目录；此检查不依赖`frozen_manifest.json`或额外的preflight文件。

## 自主决策与公平对照

每次提交候选前写入hypothesis_ledger.jsonl：源码优化假设ID、完整固定case key、基线和候选源码版本、计划补丁、预测瓶颈、预期方向、失败反例、已经读过的反馈ID、选择原因。随后执行、写feedback、更新best-so-far，最后才选择下一实现假设。不得先读取全部评估结果，再补造“自主决策”的记录。反馈至少分析Attention计算/通信、MoE通信、PP开销、并发与显存可行性在现有计费数据中能支持到什么程度；不能由综合latency反推未观测到的细节。

评估case空间较小时完整枚举初始源码与候选源码的相同case集合；空间较大时分批配对验证，说明如何利用反馈选择下一实现假设及其评估case、如何控制覆盖偏差，并报告未探索区域。根据OOM或耗时反馈新增邻近batch/context/topology时，必须同时建立该case的初始源码baseline，不能把迁移配置产生的差异归入优化收益。Agent应提出并修订计算图、放置、通信和依赖实现假设。若比较Agent、固定顺序或随机策略的搜索效率，须使用同一实现优化域、评估集合、查询预算和指标，并与模型性能收益分别报告。

不要把调用LLM、跑完四种配置或发现一个快点当作Agent有效性证明。样本太少则报告INSUFFICIENT_EVIDENCE。主负载已公开性能只能支持有历史信息的决策，不能宣称独立泛化。

## 固定评价与验收

- 正式收益必须有同完整case key的baseline/candidate记录及有效源码/物理放置实现差异。改变DCP、ATP、ADP、EP、PP、pp_partition、batch或context的比较不能通过验收。每个百分比附上前后配置字段；字段不一致则标为`CONFIGURATION_COMPARISON_ONLY`，排除出正式收益统计。无有效实现改动只能报告未获得源码优化收益，不得以更优配置声称`IMPROVED`。
- 同key配对计算：延迟降低率=`(baseline_latency-candidate_latency)/baseline_latency`；吞吐提升率=`candidate_throughput/baseline_throughput-1`。original和state-ready分别计算并披露回退。用trace/成本字段和补丁说明收益来自计算、HBM访问、通信、放置或依赖的哪一项；未经观测的归因必须注明推断。
- 原始记录不可编辑。按(workload/context, hardware, GPU数)分组，以memory-feasible=true的original tokens/s/user与tokens/s/GPU构建主Pareto前沿；state-ready用同样方式单独构建另一条前沿，不能混合。每个候选须说明它新增/支配/丢失了哪些hybrid前沿点。elapsed/overlapped仅诊断，禁止据此宣称执行加速。
- Decode单位检查：tokens/s/user=1000/latency_ms；tokens/s/GPU=batch*1000/(8*latency_ms)。state-ready同理。
- 相同batch/context比较延迟；吞吐提升与延迟降低分别计算。固定batch时两个吞吐坐标相关，不作为独立收益证据。跨batch结果分别说明容量、吞吐和延迟变化，不能把大batch吞吐提升描述成单请求延迟改善。
- 独立重算Pareto支配关系，排除非ok、不匹配版本、parallel_family非hybrid或hybrid contract未PASS的记录。state-ready结果单独成前沿；本任务不运行legacy对照。
- OOM用作容量观察，不擅自外推未测配置。监控进程到完成，timeout后确保子进程退出，不留下无人监督的仿真。按 workload/context/batch/并行族分组评价；只有硬件、精度、评价版本和成本口径相同的点才直接比较。做跨批或跨context迁移时单独报告。
- 不要求达到30%，不要求全局最优证明。无收益报告NO_GAIN，预算耗尽报告BUDGET_EXHAUSTED，校验失败报告BLOCKED并交回开发层，不修改评价器自救。

## 输出与交接

artifacts下至少保存：protocol.json、candidate_schema.json、候选清单/已探索覆盖、hypothesis_ledger.jsonl、feedback.jsonl、evaluations/<source_fingerprint>/raw_results.jsonl（每个指纹独立目录），另存源码补丁、matched_case_comparison.csv（完整case key、基线/候选版本、策略一致性、前后延迟/吞吐/HBM及百分比）、可审计聚合结果、按工作负载分组的pareto_original.csv和pareto_state_ready.csv、comparison.md、budget.json、handoff.json。

handoff包含scope、源码/数据hash、每种状态数量、实际case及尝试预算、单位与Pareto独立检查、可回放命令、未覆盖项；分别标明闭环是否跑通、是否有架构收益、Agent效率证据是否足够。没有真实序贯反馈就不能宣称自主闭环完成。

恢复时先核对budget与原始结果，复用合法已完成记录，TIMEOUT不补造结果，不清空计数。完成最终审计后停止，不自动进入新的开发阶段。
