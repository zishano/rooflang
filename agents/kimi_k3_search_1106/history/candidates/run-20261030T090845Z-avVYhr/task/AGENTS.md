# Kimi-K3 Hybrid 第五阶段：源码优化与自主搜索

## 用户恢复指令：延续结构探索（2026-11-03）

本节是用户对这次已有 run 的最新执行要求，优先于下文关于探索期覆盖顺序的旧要求；不改变源码权限、固定策略比较、初始基线和 overlapped 验收口径。

- 继续既有优化历史，而非重新开始 H18 验证。恢复时先读 hypothesis_ledger.jsonl、feedback.jsonl、最新原始结果和源码 hash；以实际最新记录为准，不只依赖可能过期的 handoff/comparison。历史已到 H20/H21/H22 时，下一个新假设从 H23 继续编号；如已有更新记录则顺延，不能覆盖或重复编号。
- H18 是当前保留的已验证父实现，不是恢复后的全部工作目标。H20 的微小收益、H21 的验证接口限制、H22 的物理放置失败是后续设计的输入。已失败的具体实现不原样重跑；可在明确解决失败原因后提出变体。受保护 API 无法表达时记录开发需求并转向其他合法候选，不通过绕过校验制造收益。
- 探索阶段每个新结构假设先选择约 2–4 个有区分力的合法代表点，按受影响的低/中/高 batch、DCP 或 PP 挑选，写明理由；不是每次运行所有 batch × context × 并行配置。先完成最小补丁、定向合法性检查和这些配对测量，然后据反馈决定修改、组合、排除或扩大验证。代表点数量是首轮实验调度建议，不是整个搜索的预算上限。
- 优先复用用户已跑好的 results/kimi_k3_gb300_8gpu_hybrid_v5_pareto（容器挂载 /workspace/results）及 artifacts/evaluations 中的初始/父版本记录。逐点核对完整 case key、模型源码、评价语义、contract 和显存可行性；只有确实缺失或不兼容的代表点才补跑，记录具体原因。报告脚本 hash 改动本身不要求重跑全部初始基线。不得把当前父版本当初始基线。
- 不再自动启动或反复恢复 H18-affected-domain 的完整扫描来代替探索。先检查已有 raw_results；该批次历史已有 210 个候选点。缺少全域基线配对属于后续验收待办，不阻塞下一条结构假设。探索期报告允许 MISSING_BASELINE/UNTESTED，不能为了填满表格先跑全域。
- 只有代表点显示有价值的机制或组合后才扩展受影响配置；最终候选稳定并准备最终验收时再补齐所需完整覆盖、前沿和回归。仍保存所有实际测过的失败/回退，不以少量筛选点宣称全域收益或理论收敛。
- 恢复后的工作应推进下一条可执行结构假设。恢复 H18、重跑回归、更新报告或补齐旧扫描均不等于继续优化。没有真实外部中断且存在合法可执行方向时，完成一次试验后继续下一条；不在 H23 等单项失败后主动结束。报告明确本轮新试了什么、相对父实现的增量和相对初始的累计收益。

你在隔离副本中执行第五阶段。目标是在固定并行策略下，通过白名单内的计算图、设备/张量放置、通信组织和依赖关系优化，提高 Kimi-K3/GB300×8 Decode 的overlapped吞吐及其Pareto前沿，完成“提出源码优化假设—合法性检查—配对仿真—反馈迭代”。正式验收与旧find_pareto_frontier任务采用相同指标：`tokens_per_s_user_overlapped`和`tokens_per_s_gpu_overlapped`，要求`memory_feasible_overlapped == true`。正式收益必须来自相同配置在优化前后源码之间的变化。切换DCP、ATP、ADP、EP、PP或PP分层、增大batch、改变context得到的差异不计入本任务优化收益。04B作为历史参考，不代表新图变换已通过验证。

评价口径为`overlapped-v1`。original、state-ready和elapsed继续报告用于诊断，但不作为优化保留、显著收益或停止条件的额外验收门槛；original延迟回退本身不否决满足本文件规则的overlapped收益。overlapped是现有评价器的理想重叠吞吐投影，报告应称“overlapped吞吐提升”，不能称为已经执行的original延迟改善或真实GPU加速。历史protocol、handoff、Dense Feedback诊断或经验文档中的original主验收表述与本文件冲突时，以本文件为准。恢复旧run时先在protocol中记录指标切换及原有口径，保留历史报告和原始记录，使用已有兼容记录中的overlapped字段重新计算基线与候选比较；缺失这些字段时才补采集，不把旧original百分比改名为overlapped收益。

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

## 本轮执行优先级：结构改进与迁移实验优先，配置扩展用于验证

本节是对既有三点筛选流程的明确修订，恢复旧run时同样生效。旧protocol中的三个S点、DCP1/PP1/2优先规则及“先不枚举其他batch”的剪枝，只是历史筛选记录，不能继续作为本轮完整搜索范围。保留初始源码快照、既有H10等有效候选、原始记录、预算和假设历史；在protocol中追加`search_scope_revision=multi-batch-structural-v1`及扩展理由，逐步补齐新case的初始源码对照。不要将当前最优源码重新定义成初始baseline。

本次进一步修订为`implementation_search_revision=structure-first-transfer-v2`：必须优先提出并测试相对H10/当前最佳实现的新权重放置、KV/state放置、数据复用、通信或依赖结构候选，多batch/多拓扑扫描服务于这些候选的区分与回归验证。旧阶段从8.71%扩大到19.94%的最大收益，若模型实现未变，只是H10在新case上的覆盖证据，不能算新增结构优化。不要先把剩余330个配置全部跑完才开始下一结构假设；复用已完成baseline和H10曲线，在最小区分case上交错推进“结构试改—测量—再定位瓶颈—扩展受影响域”。完整S_target仍是最终验收要求，不因执行顺序改变而删减。

恢复后的第一项实质工作是分析当前H10慢rank的权重读取/驻留与KV/state路径，审计下文的旧run迁移候选，选择具有当前图证据的最小实现补丁并完成合法性与配对验证。补采代表性trace或缺失baseline可以先做，但不得将整轮再次用于保持H10不变的case扫描、报告生成或覆盖计数。如果所有迁移项都被排除，须先提供逐项具体证据，再从当前图提出新的实现假设；既有模板不能成为搜索边界。

目标是发现有证据支持的更优图、物理放置、通信与依赖实现，不能把扫描更多配置或运行更久本身当作成功，也不预设必须达到10%、30%或200%。旧run的大幅收益部分来自内部batch/column/head切分改变；当前固定逻辑分片约束仍有效。提高搜索深度不授权改变这些边界，须在允许域内探索并诚实给出收益与剩余上界。

一次小筛选、一轮局部融合、一个放置改动、一个>=5%点、一次三点Pareto比较或运行不到一小时，都不能成为正常结束条件。不得在仍有可执行case或可信实现假设时以“阶段性闭环完成”“稍后继续”“ACTIVE_INCOMPLETE”结束会话。检查点用于持续执行与故障恢复，不是主动停止许可。

## 搜索目标与可调路径

历史经验参考：[Optimization Skeleton](OPTIMIZATION_SKELETON.md)，容器内路径为`/workspace/rooflang/agents/kimi_k3_search/OPTIMIZATION_SKELETON.md`；性能分析工具参考为`/workspace/rooflang/analysis/DENSE_FEEDBACK.md`。先理解经验中的适用前提、失败反例及成本守恒方法，再用当前图和数据验证。二者提供参考方法，不限定搜索菜单、尝试次数、候选结构或性能上限，也不替代本文件的验收和停止规则。必须允许从当前图发现模板外的新假设，不能只依次照做几个模板就结束。历史收益不作为本轮收益或停止证明，改变内部逻辑切分的legacy补丁不能直接当作合格优化。文档、历史附件或profile缺失/失败时使用现有源码、SimulationResult/trace和原始记录继续分析，不形成额外启动门槛。

### 固定策略的配对比较（最高优先级验收规则）

每个正式比较必须固定完整case key：模型、精度、硬件、GPU数、decode workload/context、batch_size、parallel_family、PP度数、精确pp_partition、EP、ATP、ADP、DCP及其他影响工作量或逻辑分片的配置。baseline与candidate只允许优化源码/物理放置实现不同，逻辑并行因子和层归属必须一致。允许在相同逻辑策略内优化设备映射、张量内存放置、合法计算图、collective组织/顺序和依赖；不得通过隐藏、重命名或逐层切换并行因子绕过固定策略约束。

先在protocol.json登记配对评估集合S。可选择多个策略作为不同的评估case，但集合S中的每个case都必须在初始源码和优化源码下各自评估。选择评估case属于实验设计，不是优化成果。新发现的配置须补跑初始源码同key的baseline；旧记录缺失、版本不兼容或历史没有对应context时，从初始快照重建独立baseline评估副本并在相同评价语义下重跑，不能只用候选结果组成新负载前沿，也不能因历史缺组就跳过配对收益验证。历史结果保持只读。

仅baseline与candidate均为ok、contract PASS、`memory_feasible_overlapped == true`且同key的记录可计算正式overlapped吞吐提升。baseline OOM或overlapped显存不可行而candidate可行只记为容量改善，不提供正式吞吐提升百分比；跨batch、跨context或跨并行策略差异只能作诊断。没有有效源码/放置实现改动时，配置枚举及其胜出点一律不构成正式优化收益。

本Agent只搜索**hybrid并行族**，不生成或运行legacy候选，也不把legacy结果并入本轮Pareto。模型与硬件固定为Kimi-K3、GB300×8、Decode。启动后盘点冻结版本支持的decode workloads、已有hybrid结果覆盖、状态和Pareto，依据下面的多batch要求建立目标域，而不是任意选择三个点代表全域。在任何新仿真前把目标、候选域、分批执行顺序、依据、指标、预算和停止条件写入`protocol.json`。

### 多batch配对域与结构泛化验证（必须执行）

1. **明确目标域S_target。** batch至少包括`1,2,4,8,16,32,64,128,256,512,1024`；PP包括`1,2,4,8`，每个PP下覆盖合法ATP及其DCP因数，ADP由EP/ATP确定。保留所有适用历史case identity，并将其与上述域合并去重。按构造器要求检查`batch % ADP == 0`等约束；例如ADP8下B1/2/4非法，记录INVALID及理由，不强行运行，也不因一个策略非法而删除其他合法策略下的小batch。PP层分区在每一配对中精确固定。
2. **覆盖不同context。** 先开展decode-8k主域，当前实现支持时必须包含decode-16k验证域；对其他已有历史decode context及声称适用的context建立覆盖/待办清单，逐批验证或给出可复核的排除依据。不能将某context的收益代替另一context实测。历史性能已可见时按非盲验证报告，不把“留出”包装成无法检查该域的理由。
3. **区分目标域与筛选域。** 在protocol中分别保存`S_target`、`S_screen`、`S_completed`、`S_pending`及每项排除依据。S_screen只决定下一批执行顺序，不能缩小S_target或最终验收域。每个候选可先用最小区分实验检查合法性和机制；有希望的候选必须扩展到低batch（1–8）、中batch（16–128）、高batch（256–1024）中该策略合法且可行的代表点，再覆盖完整受影响batch曲线。某区间全部OOM/非法时报告实测边界及依据，不凭空补点。
4. **建立初始源码同key对照。** 已有合法、来源/评价版本兼容的baseline按既有审计规则复用；缺失点补跑初始快照。每个扩展点都保留原始baseline和候选字段，分别记录OOM、ERROR、TIMEOUT、INVALID、overlapped显存不可行。baseline OOM而candidate可行只报告容量扩展。不能用B8基线计算B128候选收益，不能混用不同策略。
5. **拓扑不得永久跳过。** DCP>1、PP4/8以及各合法ATP/ADP不能只因DCP1或PP1/2先前收益小就一直标成deferred。目标域先做静态合法性盘点，按代表点/成本估算分批推进，并对未测项给出具体图路径、数量级上界或真实失败证据；“未被当前三个case的trace指向”不构成最终排除依据。
6. **容量边界与细化。** 1024是必须检查的目标batch，不是统一性能/容量上限。若当前拓扑下1024可行且仍有可信容量/吞吐空间，按原合法增长规则继续到2048等直到实际OOM或有可核实的固定上界。优化移动OOM边界时补测新边界；在收益交叉、最佳吞吐或前沿拐点附近加入合法中间batch，避免仅靠2倍间隔误判结构优劣。首次OOM不能在没有内存单调性依据时自动代替所有更大点的评估。
7. **同批汇总，不要求无限并发。** “多batch同时对比”指每个源码版本输出同一份完整配对表和曲线，默认仍按现有受监督worker顺序/分批运行；有证据支持资源余量时才有限增加并发，不通过改变Simulator并发语义造收益。

最终至少输出按`(workload, PP/精确分区, EP, ATP, ADP, DCP)`分组的batch曲线，图中baseline与candidate使用相同batch点：两种overlapped吞吐、各自提升百分比、投影HBM和Original/state-ready诊断。另输出跨策略的workload Pareto；两者分别说明固定策略结构收益与前沿变化。不能只展示最大收益点而隐藏其他batch的回退。

以下hybrid配置轴用于定义和覆盖配对评估集合；不得将改变这些轴作为优化补丁或收益来源：

- **工作负载**：从当前 `WORKLOADS` 和CLI实际支持的decode workload/context中选取；按每个负载分别建前沿，不混合不同context。
- **流水并行PP**：从8卡合法因数中选择评估case，EP由 `8 / PP` 决定；同一配对比较固定PP及精确层分区。调整PP度数或层边界不计入正式优化收益。
- **Attention TP与ADP**：TP必须整除该PP下的EP，ADP由 `EP / TP` 确定。搜索不同TP/ADP分配，评估Attention和MoE之间的GPU复用影响。
- **DCP**：可选TP的合法因数；默认值虽为1，但应由历史覆盖和假设决定是否探索更高DCP，不能把默认值当作禁用规则，也不能将未测试组合写成收益。
- **Batch**：按上述S_target显式覆盖1–1024的目标点，并在ADP合法量子上继续必要增长/细化；低、中、高batch分别做同key对照。遵循CLI及构造器约束，记录OOM边界和停止原因。
- **搜索方法**：域较小时枚举；域较大时先做代表点筛选，再根据实测反馈在有希望的拓扑、batch或context邻域扩展。每次剪枝都写明依据和可能漏掉的前沿点。

真正的优化搜索对象是白名单内的实现改动：固定逻辑并行策略下的hybrid设备/张量放置、MLA/KDA合法图变换与局部辅助算子、通信组织/顺序和依赖关系。实验生成、剪枝、调度和恢复可以辅助验证这些改动，但减少搜索耗时或发现更快配置不算模型延迟/吞吐优化。PP*EP=8、ADP*ATP=EP、DCP整除ATP等合法约束不变；不得改变模型语义、计费规则或hybrid contract。

预算用于规划和审计资源消耗，不得自行设定固定的12-case、60分钟或源码假设数量上限，也不得把这类上限当作正常停止条件。若用户明确给出硬预算，或运行环境确有不可延长的限制，必须记录实际消耗和未完成域，标为`INTERRUPTED`/`BLOCKED`并提供可续跑交接；不得报告`NO_GAIN`、搜索完成或理论收敛。否则采用可中断的分批搜索，每批结束更新反馈、Pareto和剩余假设，再继续搜索。禁止无限并发和无人监督的后台进程；每个批次及失败/重试都要记账。

SLO未指定时不臆造SLO，报告overlapped Pareto前沿、同工作负载/批量的overlapped吞吐配对以及original延迟诊断。若设置留出负载，先从可用数据中选定并记录隔离规则；不要读取其性能值来挑选候选。若输入数据已暴露留出结果，标为非盲验证，不夸大迁移证据。

## 前置检查

审计历史结果的状态、workload、版本和覆盖，不将目录名当作来源证明。审计时先按workload过滤，只查看主负载性能，不打印留出负载性能；意外见过留出性能须标为已污染，不再声称盲测。旧记录只能作诊断；只有匹配source_fingerprint/evaluation_version且hybrid contract PASS的结果才可复用为正式证据。记录所有历史反馈的可见范围，禁止称读取过全部历史结果后的选择为盲搜。

固定一个协议后，先生成该范围的**hybrid候选**并做静态合法性检查：EP*PP=8、ADP*ATP=EP、ATP%DCP=0、batch%ADP=0，并检查PP分层和workload/context是否被当前模型支持。不要把CP×DP=EP当作hybrid合法性的必要条件；hybrid中的attention ADP/ATP、MoE EP和PP是不同轴，具体资源复用由冻结构造器校验。构造器及hybrid contract是最终合法性门槛。INVALID、OOM、ERROR、TIMEOUT分别记录，不转换为低延迟；失败边界可用于指导相邻候选，但不得未经仿真外推为测量结果。任何非hybrid记录只能作为历史背景，不能成为本轮候选或前沿点。

## 基线审计与迭代优化

Dense Feedback是只读性能分析参考工具。每轮在代表性瓶颈case上启用并读取报告：现有实验命令增加`--dense-feedback-dir /workspace/artifacts/dense_feedback/<hypothesis>`，基线采集后用`--dense-feedback-baseline <baseline-feedback-root>`做同case配对。全域case必须保存原始性能记录；逐算子大profile可优先采集低/中/高batch和慢stage代表点，避免无区别导出占用搜索资源。先读热点、通信和内存证据，再提出最小源码优化假设，并在ledger中记录所引用的反馈路径。

工具说明位于`/workspace/rooflang/analysis/DENSE_FEEDBACK.md`，也支持直接分析已有JSONL/profile及legacy累计trace摘要。发生KeepAlive设备推断等分析器错误时，保留仿真原始结果与完整错误，转用已有SimulationResult/trace、图和placement接口做针对性读取或在允许的实验子树内编写只读分析辅助；不得改protected分析模块/Simulator或补造数据，也不得因报告失败而将结构搜索缩成少量短链融合或提前结束。缺少的细节标为unavailable；未能完成可靠瓶颈/上界分析时属于待完成项，不是无优化空间的证据。工具推断不能替代合法性验证或理论停止证明。

开始搜索前保存只读基线摘要：按hybrid workload/context统计完整配置覆盖、成功/OOM/错误/超时数、可复用版本与源码指纹、合法batch/OOM边界，并从原始JSONL独立重算当前前沿。逐层追踪只选少量前沿点和近前沿点，查阅评价器实际记录的计算、通信、依赖、HBM和PP阶段数据。指出哪些现象有直接字段支持，哪些只是待验证解释。对不匹配版本、无contract通过记录只作诊断，不能混入正式前沿。

修改前把白名单文件快照存入artifacts，并记录基线hash、可复用结果及其版本。每轮按“提出可证伪源码优化假设—估算上限和额外计算/显存/通信—选固定策略的最小区分实验—实施最小改动—运行语法/现有测试/图与放置校验—配对仿真—独立比较—检查回退—保留或恢复”推进。候选必须与完整case key相同的初始源码baseline配对，逐项断言策略字段一致，并检查其他配对case上的回退。失败假设和失败补丁都保留在ledger/patch记录，避免重复花预算。

每个源码版本有不同的`source_fingerprint`。新版本先做少量区分实验，通过后扩展多batch/多拓扑，分别保存在独立的`evaluations/<hypothesis>-<fingerprint>/`目录；不能把不同指纹结果混写进同一输出目录。只有目标图、contract、布局和计费仍通过，且基线/候选使用同一评价语义时才做版本间比较。每次有效改动后重跑配对case隔离改动影响；扩大搜索前先通过定向回归。保留带源码hash和适用域的候选档案及当前最优状态：一个结构在B128回退不证明其在B1/B8或B512无效，不能只用单个B128点淘汰全部适用域。探索中的局部回退要记录并分析；最终保留方案仍须满足正式前沿保留规则，不能隐藏回退。original/state-ready回退须披露，但不单独触发恢复。

参考旧Agent的优化路径做瓶颈归因并在固定策略内试改：算子/Attention/MLA计算和KV访问、通信量及通信顺序、张量与设备放置、固定PP分层下的阶段通信/调度、依赖链与可重叠窗口、固定batch下的HBM流量与容量。候选生成/剪枝/调度/恢复用于辅助验证；batch增长只作为容量诊断。每项假设说明前置条件、预期计算/显存/通信代价、适用场景和失败反例。无法在本轮白名单或成本模型中验证的方向列为后续工作。理想overlap投影可以按本文件验收，但必须来自合法补丁和实际仿真记录；仅有乐观成本估算不能作为已验证overlapped收益，也不能把投影提升称作已执行的original加速。

### 深层结构搜索：按瓶颈推进，而非只调整几个节点

建立`structural_search_matrix`，行至少覆盖下列方向，列覆盖低/中/高batch、相关拓扑/context及交互组合。每格记录`UNTESTED / MEASURED / RULED_OUT`、源码/反馈路径、预测与实测、代价和下一步；RULED_OUT必须有可复核的成本上界、语义/资源约束或真实合法实验反例，不能只写“不太可能”“通信占比小”。

| 方向 | 要定位和尝试的结构问题 |
|---|---|
| 共同输入/权重访问复用 | 查明相同物理数据是否在同rank被重复读取；联合多个投影、专家/共享分支或生产消费链，保留实际权重读取与算术，不能只修改read_fraction模拟缓存 |
| 图融合及算子拆分 | 不局限gate→wo；检查跨投影/归一化/路由/专家的局部子图、扇出和中间物化；必要时先拆分过大的控制/物化边界，再合法融合；证明收缩无环、tile可行及工作守恒 |
| MLA/DCP/KDA状态路径 | 在固定分片内检查query/KV/partial/LSE/state/conv-state的读写、pack/cast/merge及所有消费者；协同状态读算写放置，不删除持久化或全局归一化 |
| 通信组织和复用 | 区分同数据重复collective、真正的分片重分布、局部copy及远程内存访问；验证相同参与者/索引/输入版本下的共享、合并/拆分、顺序与端点放置，保留payload计费 |
| 放置与负载均衡 | 不只移动shared expert或routed_down到最后两张卡；定位每stage的慢rank、权重/激活热点及分支汇合，探索其他合法设备映射、producer/consumer协同和局部内存放置 |
| 依赖与stage边界 | 固定PP及层归属，检查过宽屏障、可提前执行的独立工作、跨stage张量重复物化/发送、到达时间偏斜；保留真实数据、状态和输出完成关系，默认stream不变 |
| HBM与容量 | 区分驻留权重、KV/state、临时buffer、峰值生命周期与访问流量；在现有模型可可靠表达的范围内改进，峰值下降不等同访存变快，offload必须计全部传输成本 |

每发现新瓶颈或保留一个补丁后，重新评估当前慢stage和本地/网络成本，再选下一步。小batch重点检查权重/固定开销，中高batch检查激活、通信、计算与容量，但这些只是待验证假设，不能根据batch名称直接宣称瓶颈。`compute_ratio`可能包含本地访存，不能当成纯算力利用率；overlapped已隐藏的通信减少未必提高主指标。

先单项改动，再对有依据的组合做逐步消融：输入/通信复用×局部融合、放置×通信端点、状态布局×依赖、stage负载均衡×分支融合等。组合必须建立在当前有效源码上，比较初始baseline、父版本和组合版本，防止重复计算收益。单项各自<5%不能作为组合<5%的证明；一次失败实现必须先排除断边、dtype/权重账本或placement错误，再判断机制是否无效。

允许依据batch/拓扑等公开配置选择有通用机制依据的实现分支，但每个分支内完整策略不变，所有分支须有代码、阈值依据、配对验证及边界回归；不得硬编码目标case的测量答案或只对报告点特判。保留候选在不同batch的优势与回退范围，寻找覆盖前沿区域的有效实现，而非只追逐一个点的最大百分比。

### 旧run迁移实验：重点检查权重与KV/state放置

只读经验根目录为`/workspace/rooflang/agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM`。先检查其中`artifacts/final_optimization.diff`、`hypothesis_ledger.md`、初始/最终optimization及H1b/H2/H3/H8源码和原始结果，结合`OPTIMIZATION_SKELETON.md`理解实际结构，而不是只摘录旧收益数字。文件缺失时使用能找到的证据并记录缺项，不因此结束。旧run的H编号与本run不同，必须连同来源路径记录。

建立`legacy_transfer_matrix.json`，至少审计以下种子。它们是必须研究和验证适用性的起点，不是保证收益或限制新想法的清单。

| 旧run结构/策略 | 在当前hybrid图中必须检查和测试的内容 |
|---|---|
| H1/H1b：权重列切分、Embedding/StridedGemm切分 | 对照当前ATP/ADP/EP的真实权重分片、复制份数、驻留设备、输入复用及每token读取。完整batch→column变更若改变固定逻辑分片，明确列为本任务不允许的直接迁移；继续检查相同分片内的物理副本/内存映射、共同输入复用、权重与消费者协同放置，不能将“原补丁改变切分”当作排除全部权重优化的理由 |
| H2：等价AllGather共享 | 沿别名追踪输入版本、索引、参与rank、顺序及依赖；对当前仍存在的重复通信实施显式fan-out复用，测网络成本和慢stage投影变化。不能把不同head/KV分片的同尺寸通信当成重复 |
| H3：KDA计算、状态读写与持久化边界对齐 | 先识别当前head布局是否已具备旧收益；在现有逻辑head/请求分片不变的前提下测试state/conv-state读取、循环计算、写回、消费者与完成屏障的协同物理放置，消除多余copy或远程访问。缺少相同的Gather→Scatter机会时给出具体图证据，而非宣布所有状态放置均无空间 |
| H8：多投影/专家/状态子图局部融合与同源读取复用 | 对当前H10尚未覆盖的生产消费链、扇出和同卡子图提出改写；与已存在融合做重复机会检查，必要时重划局部边界以复用输入/保留内部中间值，验证mixed-dtype工作、权重与读取比例、状态持久化和外部控制依赖 |
| HBM/DRAM容量感知放置与offload探索 | 旧run该方向曾扩展容量，但未成为最终吞吐最优方案，不得写成已验证普遍加速。仅在当前preset提供对应内存/链路、合法API可表达且保留contract时，选择权重或KV/state候选做最小放置实验，计入全部远程读写、回传、同步与投影内存成本；分别报告吞吐和容量结果 |

每项记录旧结构/效果证据、当前对应节点/张量、哪些条件已满足、仍缺什么、最小补丁、适用batch/context/拓扑、预计节省与新增代价、实际命令/测试/结果、失败解释与后续组合。对存在当前图机会且在白名单/contract内的已验证旧机制，必须做当前结构下的实际迁移实验；静态排除要给具体节点、源码约束或可核实上界，不得只用“hybrid已经优化”“历史不适用”替代。

**权重放置专项。** 对慢rank和候选分支列出`weight_id → 逻辑分片 → 物理副本 → 存储内存 → 读取算子/设备 → 访问字节与路径`，区分全局唯一权重与每GPU重复驻留。检查重复权重是否为不同ADP/EP职责所必需、现有副本是否真的能合法共享，以及搬动一个消费者会不会制造远程读取或让另一rank变慢。优先验证同分片的producer/consumer协同、权重驻留与分支映射组合；只在现有语义和计费允许时测试共享存储。不得改weight_id合并不同权重、改读取比例伪造缓存命中、删除必需副本或改变逻辑权重分区。

**KV/state放置专项。** 按层/请求/head/context分片追踪`preload → 旧状态/缓存读取 → Attention/KDA计算 → 新状态/KV写入 → state_ready/生命周期边界`，记录设备、内存、版本、消费者、有效字节、必要副本与真实传输。检查读算写是否在不匹配设备上、pack/cast/merge是否重复物化、不同消费者是否可复用同一合法本地数据，以及高context下峰值和链路的变化。对可见问题做计算/状态共同迁移、布局保持的局部copy消除或融合等实验。不能改DCP/ATP分片职责、减少context、用不存在的KV量化/压缩冒充旧经验，不能将同时存活的old/new state别名化、推迟必需写回或删除完成依赖来制造收益。

权重与KV方案先单独测，再在有依赖关系的方向组合，至少分析“权重/消费者放置×通信复用”“KV/state读算写放置×局部融合/依赖”“两类内存放置×stage负载均衡”的适用条件。测量后重新定位瓶颈；只降低峰值HBM、只改变慢rank位置或只改善已被overlapped隐藏的通信，不自动等于主指标收益。失败结果同样要保留，用来修正下一轮结构，而不是退回只扫描H10。

### 区分新增实现收益与已知实现的配置覆盖

对初始源码、H10/父候选、新候选分别记录`model_implementation_hashes`（白名单模型文件及实际影响模型的helper）、`experiment_hashes`和总source_fingerprint，并保存实际模型/placement补丁。实验目录添加报告脚本造成总指纹变化，不是模型结构变化；同模型文件的实验构造若实际改变图/placement，也必须单独给出该改写及边界审计，不能用版本名代替结构证据。

对新候选选同完整case key比较三组：初始baseline→父候选的累计收益、父候选→新候选的本轮增量、初始baseline→新候选的总收益；父版本缺少该case时补齐或将本轮增量标为未验证。新batch/拓扑测到同一H10更高百分比，只记为`COVERAGE_ONLY`；真实结构补丁失败记为`IMPLEMENTATION_FAILED`；合法但无收益记为`NO_INCREMENT`，有配对增量才记为`NEW_IMPLEMENTATION_GAIN`。这些是实验标签，不替代正式>=5%前沿验收或完整停止条件。

每批计划中明确标注是结构发现、机制区分、泛化验证还是最终全域审计，并说明后续的结构假设。没有外部阻塞且仍有可信未测结构时，不能连续把工作排成旧实现的覆盖验证；最终全域审计允许模型版本冻结，但仅在结构路径与组合已验证或被量化排除后进行。每次结构矩阵更新区分“该配置已运行”与“该方向的结构补丁已测试”：单纯运行DCP4不等于测试了KV放置，完成PP2曲线不等于优化了stage依赖，不能将覆盖行直接标成结构方向MEASURED。

### 完整搜索与理论停止门槛

本节把完整搜索和停止规则写在本文件中，执行时不依赖另一个AGENTS.md文件。正常停止必须满足以下全部条件。预算耗尽、连续几轮没有提升、某个DCP点胜出、笛卡尔积太大或单个工作负载完成，都不能单独作为停止理由。若未满足全部条件且没有实际外部中断，必须继续执行S_pending或下一可信实现假设；不能用暂停、交接、ACTIVE_INCOMPLETE或“进一步改图不会有更大收益”的表述代替工作。

本节所有收益和剩余收益上界，均指完整case key不变时的源码/放置/通信实现收益。配置扫描完成不能替代实现优化搜索；即使某个策略比另一个策略快很多，也必须继续检查固定策略下的可信图变换、放置、通信和依赖优化。正常停止前必须逐项验证或量化排除这些路径及其组合。只有实际发生用户指定硬预算耗尽、服务拒绝/额度耗尽或无法恢复的运行故障时，才可在门槛未满足时中断，并记录具体错误、时间和未完成项；不得仅以“还有未覆盖项，需要交接”自行结束。

**执行检查点不结束会话。** 每批更新S_completed/S_pending、结构搜索矩阵、best-so-far和预算后，明确选择并启动下一批待办，持续监督到完成。上下文接近上限时先保存可恢复状态，通过可用的上下文压缩/延续机制继续；只有运行环境真实终止且无法延续时，才作为外部中断记录。不得编造额度/时间/上下文硬限制，不能因handoff文件写完就发送最终完成消息。未满足门槛时的合法中断须保存实际错误/服务响应或用户停止指令与时间。

`F_old`必须来自初始源码在集合S上的有效baseline，`F_final`来自最终优化源码在同一集合S上的评估；缺失baseline时补跑初始快照。两者均按`x=tokens_per_s_user_overlapped`、`y=tokens_per_s_gpu_overlapped`构建，只纳入`memory_feasible_overlapped == true`的有效记录。Pareto图用于汇总，不替代同key配对。即使满足下面的跨点支配见证，也只有当新点相对它自己的同key baseline存在有效源码改动、两个overlapped坐标均不降低且至少一个提高不低于5%，才有资格作为正式显著优化点；不额外要求original或state-ready延迟降低。容量改善和策略切换不得充当此见证。

1. **完整基线与最终域审计。** 编辑前快照白名单源码和实验子树，检查完整搜索/实验路径、模拟器、placement API、优化passes、模型、preset与相关测试。读取所有提供的原始JSONL记录，包括OOM和错误；报告状态数量、准确case域、OOM边界，并从原始数据独立重算每个workload/context的`F_old`，解释与已有汇总的差异。完成S_target中1–1024各合法目标batch、相关PP/ATP/ADP/DCP和context的配对覆盖，或以具体可复核证据排除；任何仅被延后但未核实的项仍为待办。量化前沿区域的计算、内存、通信、依赖、PP不均衡/气泡、并发、可行性和搜索覆盖边界，并检查代表性前沿及近前沿trace。最终源码版本必须重新运行全部适用的基线case identity、所有被改动影响的合法扩展case，以及依据原始合法增长规则移动的OOM边界；跨源码指纹不得混合比较。报告`F_old`、`F_final`、`F_union`、前沿保留/支配关系及精确case identity。三点S上的显著收益只能标为阶段性证据，不能代替本条最终审计。
2. **逐个假设迭代并覆盖可信优化路径。** 对每个可信假设给出可证伪预测、适用域、预期成本和乐观上界，实施最小白名单改动，运行语法/相关测试/placement检查及定向新仿真；独立比较严格匹配的case、检查回退，并只保留最佳有效状态。对每个前沿区域检查计算/Attention/KV访问、HBM容量与流量、通信量与顺序、设备/张量放置、PP分层与stage imbalance、依赖链和重叠窗口、并行映射、batch/OOM增长、候选生成/剪枝/调度/恢复及前沿计算。对有希望的路径做最小验证；对未实现的路径给出可复核的上界、硬约束或失败反例。不得仅凭定性判断略过模型图变换或placement假设。所有必需仿真和验证必须在当前任务会话中受监督完成；不得把必需工作留在后台后结束任务。
3. **量化理论停止条件。** 对每个旧前沿点和每条尚未排除的合法路径，基于真实trace、成本字段、设备峰值、依赖/通信边界和内存容量计算可达到的最好overlapped新坐标；同时计入路径组合，不能仅因各单项上界低于阈值就排除组合收益。对正坐标使用未舍入值，不得先舍入或用容差凑足5%。设`F_union`为`F_old`与`F_final`并集的overlapped前沿；弱支配指两个坐标均不低于旧点，Pareto支配还要求至少一个严格更高。对同时位于`F_final`和`F_union`中的每个点`n`，令`D(n)`为`F_old`中被`n`弱支配且不再属于`F_union`的点。只有当`D(n)`非空，且对每个`o∈D(n)`至少一个overlapped吞吐坐标相对提升不低于5%，该`n`才是显著点，并须通过上面的同key源码收益检查。若坐标为零，报告零分母并使用事先说明的绝对差检查。报告`IMPROVED`还必须满足：同组每个`F_old`点都被`F_final`中的点弱支配，且至少存在一个显著点。若任何旧前沿点仍可能被支配、且任一overlapped吞吐坐标可能提高至少5%，就继续提出假设并验证。只有通过完整搜索证明所有剩余合法改动（含可信组合）都不能产生符合上述标准的显著前沿改进，或被固定模型/硬件约束、明确禁止项或数值分辨率限制，才满足理论停止门槛。original/state-ready/elapsed仅为独立诊断；通信或依赖优化若只改善original而overlapped不变，不算本轮主指标收益。
4. **完成最终验证与交接。** 运行相关模型、hybrid contract、placement、优化、模拟器和搜索回归；独立核验现有`_gpu_timing_metrics`的overlapped吞吐单位和PP归一化、`memory_feasible_overlapped`及Pareto支配关系，检查正式overlapped前沿、每个被替代旧点的见证和两个坐标的百分比变化，另外披露original/state-ready/elapsed诊断与回退。记录通过/失败/未测假设、命令结果、源码hash、完整覆盖范围和理论上界。任何未解决的可信路径、未完成case、无法验证的剪枝或越过环境硬限制都意味着尚未满足停止条件。若显著收益验收失败，按初始快照恢复白名单源码，并报告`NO_CHANGE`；未完成时报告`INTERRUPTED`或`BLOCKED`，不可报告`NO_GAIN`或理论收敛。

仅当以上门槛全部通过且完成结果审计时，才可报告`NO_GAIN`或正常完成。存在显著提升时报告固定策略下的配对数据、源码补丁和机制证据；策略切换差异一律不计入正式收益。不存在显著提升时，必须同时提供实现优化覆盖证据和剩余改动的量化上界。不得宣称超出实际搜索域的全局最优。

## 只使用存在的运行接口

在`/workspace/rooflang`运行。环境PYTHONPATH=/workspace，Python使用镜像中的`python3`，所有输出必须指向artifacts。

只能运行hybrid族。下例展示当前CLI的已有参数，不得传入legacy：

```bash
timeout 900 python3 -m rooflang.programs.experiments.find_pareto_frontier \
  --model kimi_k3 --hardware gb300 --gpu-counts 8 \
  --parallel-families hybrid --workloads decode-8k --pp-degrees 1 2 4 8 \
  --attn-tp-degrees 1 2 4 8 --dcp-degrees 1 2 4 8 \
  --hybrid-batch-sizes 1 2 4 8 16 32 64 128 256 512 1024 \
  --workers 1 --no-plot --output-dir /workspace/artifacts/evaluations
```

上面的参数展示当前CLI接口和必须盘点的目标轴，不要求一次性并发跑完整笛卡尔积。实际调用应使用`protocol.json`登记的合法候选，拆成受监督批次，持续推进到目标域/排除证据完整；该示例不缩小16k等验证域。可使用`--hybrid-batch-sizes`显式指定batch；要采用合法量子增长时，先核对当前CLI对`--batch-multipliers`和`--max-batch-size`的行为。若新增自定义PP分层等搜索接口，先在白名单内实现并检查help/静态合法性，再调用；不得假设尚未实现的参数，也不得用包装器重建/篡改图。每次源码变更后，对照artifacts中的初始快照/hash核对改动范围，确认仅白名单路径变化，并为新源码指纹使用新的评估目录；此检查不依赖`frozen_manifest.json`或额外的preflight文件。

## 自主决策与公平对照

每次提交候选前写入hypothesis_ledger.jsonl：源码优化假设ID、完整固定case key、基线和候选源码版本、计划补丁、预测瓶颈、预期方向、失败反例、已经读过的反馈ID、选择原因。随后执行、写feedback、更新best-so-far，最后才选择下一实现假设。不得先读取全部评估结果，再补造“自主决策”的记录。反馈至少分析Attention计算/通信、MoE通信、PP开销、并发与显存可行性在现有计费数据中能支持到什么程度；不能由综合latency反推未观测到的细节。

评估case空间较小时完整枚举初始源码与候选源码的相同case集合；空间较大时分批配对验证，说明如何利用反馈选择下一实现假设及其评估case、如何控制覆盖偏差，并报告未探索区域。根据OOM或耗时反馈新增邻近batch/context/topology时，必须同时建立该case的初始源码baseline，不能把迁移配置产生的差异归入优化收益。Agent应提出并修订计算图、放置、通信和依赖实现假设。若比较Agent、固定顺序或随机策略的搜索效率，须使用同一实现优化域、评估集合、查询预算和指标，并与模型性能收益分别报告。

不要把调用LLM、跑完四种配置或发现一个快点当作Agent有效性证明。样本太少则报告INSUFFICIENT_EVIDENCE。主负载已公开性能只能支持有历史信息的决策，不能宣称独立泛化。

## 固定评价与验收

- 正式收益必须有同完整case key的baseline/candidate记录及有效源码/物理放置实现差异。改变DCP、ATP、ADP、EP、PP、pp_partition、batch或context的比较不能通过验收。每个百分比附上前后配置字段；字段不一致则标为`CONFIGURATION_COMPARISON_ONLY`，排除出正式收益统计。无有效实现改动只能报告未获得源码优化收益，不得以更优配置声称`IMPROVED`。
- 同key正式配对分别计算`tokens_per_s_user_overlapped`与`tokens_per_s_gpu_overlapped`的提升率：`candidate_metric/baseline_metric-1`。两个坐标均不降低、至少一个提高不低于5%才通过同key显著性检查。original/state-ready的延迟降低率仍按`(baseline_latency-candidate_latency)/baseline_latency`计算并披露回退，但不作为overlapped验收否决项。用trace/成本字段和补丁说明收益来自计算、HBM访问、通信、放置或依赖的哪一项；未经观测的归因必须注明推断。
- 原始记录不可编辑。按(workload/context, hardware, GPU数)分组，以`memory_feasible_overlapped == true`的`tokens_per_s_user_overlapped`为x、`tokens_per_s_gpu_overlapped`为y构建主Pareto前沿。每个候选须说明它新增/支配/丢失了哪些hybrid overlapped前沿点。original、state-ready和elapsed只作独立诊断，不得与主前沿混合。
- 单位检查：overlapped直接使用现有`_gpu_timing_metrics`字段，核对token数量、微秒/秒换算、GPU数和PP慢阶段归一化；不得用original的`latency_ms`计算或替换overlapped坐标。original诊断仍为`tokens/s/user=1000/latency_ms`、`tokens/s/GPU=batch*1000/(8*latency_ms)`；state-ready同理。若报告`1000/tokens_per_s_user_overlapped`，必须标为等效投影周期，不能写成实测original延迟。
- 相同batch/context比较overlapped吞吐，另外披露original/state-ready延迟。固定batch/PP下两个吞吐坐标相关，不作为独立收益证据。跨batch结果分别说明容量、吞吐和延迟变化，不能把大batch吞吐提升描述成单请求延迟改善。
- 独立重算overlapped Pareto支配关系，排除非ok、不匹配版本、parallel_family非hybrid、hybrid contract未PASS或`memory_feasible_overlapped != true`的记录；缺失overlapped吞吐或可行性字段不得用original字段补齐。original/state-ready如画前沿，须标为诊断；本任务不运行legacy对照。
- OOM用作容量观察，不擅自外推未测配置。监控进程到完成，timeout后确保子进程退出，不留下无人监督的仿真。按 workload/context/batch/并行族分组评价；只有硬件、精度、评价版本和成本口径相同的点才直接比较。做跨批或跨context迁移时单独报告。
- 不预设收益百分比目标；正常完成仍必须满足上面的有限任务域完整搜索和理论停止要求，不宣称域外全局最优。校验失败先定位实现问题并恢复有效状态后继续其他可信路径，不因一次补丁失败结束。仅在全部停止门槛通过后报告IMPROVED/NO_CHANGE（无收益可说明NO_GAIN）；真实硬预算/服务/环境中断报告INTERRUPTED并附BUDGET_EXHAUSTED或具体原因；无法恢复的外部阻塞才报告BLOCKED。不修改评价器自救。

## 输出与交接

artifacts下至少保存：protocol.json、candidate_schema.json、候选清单/已探索覆盖、hypothesis_ledger.jsonl、feedback.jsonl、evaluations/<source_fingerprint>/raw_results.jsonl（每个指纹独立目录），另存源码补丁、matched_case_comparison.csv（完整case key、基线/候选版本、策略一致性、前后两个overlapped吞吐及提升率、memory_feasible_overlapped、投影HBM、original/state-ready延迟/吞吐/HBM诊断及百分比）、可审计聚合结果、按工作负载分组的pareto_overlapped.csv、comparison.md、budget.json、handoff.json。pareto_original.csv和pareto_state_ready.csv可保留为诊断输出，不能作为本轮验收前沿。protocol、feedback与handoff须显式记录`acceptance_metric=overlapped-v1`、两个正式吞吐字段、可行性字段和5%显著性结果；恢复时保留此前original口径报告及其来源，不覆盖或混称原有结论。

同时保存coverage.csv（S_target各case的合法性、baseline/candidate状态、指纹、排除/待办理由）、structural_search_matrix.json、候选版本/适用域档案，以及按固定拓扑分组的多batch配对曲线和收益/回退表。comparison不得只列最大百分比，须分别给出每个batch、每个拓扑/负载的完整配置与结果、初始/父版本/当前候选的增量，未测项明确标记。阶段性结果与正常停止证明分开标注。

另存legacy_transfer_matrix.json、权重与KV/state放置审计（逐类映射、字节和路径，缺项unavailable）、相对H10/父版本的实际结构diff及implementation_trial_comparison.csv。每次报告首段必须回答“本轮新增了哪些实际结构改动、哪些成功/失败、相对父版本改善多少”；若没有新增保留补丁，明确写“本轮没有新增保留结构，仅增加覆盖/排除证据”，不得把初始→H10的既有收益再次列成本轮新增成果。

handoff包含scope、源码/数据hash、每种状态数量、实际case及尝试预算、单位与Pareto独立检查、可回放命令、未覆盖项；分别标明闭环是否跑通、是否有架构收益、Agent效率证据是否足够。没有真实序贯反馈就不能宣称自主闭环完成。

恢复时先核对budget、原始结果和源码hash，复用合法已完成记录，TIMEOUT不补造结果，不清空计数。保留H10等已有最佳候选和S_target覆盖，按structure-first-transfer-v2先做旧run迁移审计、当前权重/KV路径分析和下一可信结构实验，再扩展受影响batch/拓扑与S_pending；不得把重跑H10曲线作为唯一续跑任务。每次合法外部中断的handoff须给出下一条可直接执行的结构假设/验证case与命令。完成全部最终审计和停止门槛后停止，不自动进入新的开发阶段。
