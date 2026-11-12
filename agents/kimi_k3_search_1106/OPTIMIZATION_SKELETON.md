# Optimization Skeleton：可复用、可验证的历史优化经验

## 使用协议：history-transfer-v1

本节优先于下文旧模板的固定策略/Original验收描述。主指标为overlapped两个吞吐字段，Original/state-ready为诊断；A类固定完整策略，B类仅在本轮任务授权时允许改变逻辑分片/并行策略并完整披露。经验库不扩大源码权限，不保证历史收益复现。

1. **先独立探索**：先从本轮计算图和性能证据提出、验证自己的方案，保存自主阶段最佳版本与失败记录。经验库不是开局必须照搬的菜单。
2. **再验证历史经验**：自主探索形成阶段结果（包括暂未找到收益）后，在最终验收前逐项盘点下面的方法卡。适用且可合法表达的方案必须做最小迁移验证，首轮约2–4个有区分力的代表点；已有精确匹配证据可复用。不可只读文档就标为验证，独立探索也不能无限推迟此阶段。
3. **分别比较**：初始→自主最佳、自主最佳→加入历史方法、初始→组合版本。固定workload与batch，披露前后策略；不叠加历史百分比。优先复用已有基线，仅补缺失或不兼容的代表点。测试可信组合，不能假定每项收益可累加。
4. **逐项留证**：写入`artifacts/history_transfer_results.jsonl`，含经验ID/版本、run、源码hash、当前对应节点、适用条件、最小改动、完整case key/前后布局、原始结果路径、父版本与初始收益、Original/HBM诊断、contract和状态。状态为GAIN、NO_INCREMENT、REGRESSION、ALREADY_PRESENT、INAPPLICABLE、NEEDS_DEVELOPMENT_SUPPORT或PENDING；排除必须给具体图/API/约束证据。
5. **结束时积累**：运行结束或恢复检查点，将新增可复用方法和有效/无效边界追加到本文件；已有方法追加本轮验证记录，不制造同义新卡、不删除历史证据。不完整项保留PENDING，不能伪装最终验收完成。报告链接本轮新增经验ID与迁移记录。
6. **共享文件更新**：使用文件锁，在锁内重新读取最新版、合并并原位写回，防止多个run相互覆盖；不可原子替换bind挂载文件。仅允许更新此经验文件，不将模型代码写回主仓库。

## 已验证方法卡

以下数值均为RoofLang仿真预测。路径相对仓库根；详细过程留在run，经验卡只保存方法、边界和可追溯证据。组合收益不冒充单项消融。

### EXP-001：分散共享专家与 routed-down 的重复热点（A类）

- **场景**：每层固定计算、权重反复集中到stage leader，其他卡仍有余量。
- **方法**：固定逻辑分片和并行配置，将共享专家融合算子放到stage最后一张卡、routed_down放到倒数第二张卡；联动消费者与真实数据传输。
- **证据与效果**：`agents/kimi_k3_search/runs/run-20261030T090845Z-avVYhr/artifacts/hypothesis_ledger.jsonl`的H7/H10，以及该run `rooflang/programs/models/kimi_k3/hybrid.py`。与局部融合组合后，8k B1 PP1/EP8/ATP8/ADP1/DCP1初始→H10 +19.93765%；B8 PP1/EP8/ATP1/ADP8/DCP1 +8.71008%。B128 PP1/EP8/ATP4/ADP2/DCP1，H6累计约+0.2728%、H7约+3.6424%、H10 +3.9620%；这些累计数值不能全归给单个放置动作。
- **边界**：不能机械照搬卡号；H8粗粒度搬移、H11/H12相邻分支移动曾回退。H13/H22整rank轮转的API失败不意味着本方法无效。

### EXP-002：Attention、专家和FFN局部融合（A类）

- **方法**：融合MLA query/absorb、value/gate/wo，KDA gate/wo，routed expert和dense/shared FFN up/down；保留混合dtype工作、权重ID/read fraction及外部依赖，说明tile可行性。
- **效果**：avVYhr H2–H6最初代表点累计不足约0.273%，与EXP-001组合有效。`run-20261103T020810Z-YRJhu3`的A4代表点累计+0.0230%～+0.1139%，不称显著优化。
- **边界与证据**：两run `artifacts/hypothesis_ledger.jsonl`及实际模型。YRJhu3逐pair图收缩900秒未完成，应参考旧run构图实现、检查变换复杂度，不能把构图超时当性能无收益。

### EXP-003：MLA DCP打包、合并、cast与输出融合（A类）

- **方法**：DCP>1时融合local_attention→pack、merge_stats→merge_sum；将latent_cast和合并输出纳入value/gate/wo，保留AllToAll边界、payload和KV生命周期。
- **效果**：avVYhr H15/H16/H18相对H10，8k PP1/EP8/ATP8/ADP1/DCP8，B512 +2.1964%、B1024 +2.9248%；16k同配置+2.1545%/+2.8509%。减少中间激活HBM往返，不是减少网络payload。
- **边界**：DCP1仅适用cast/output部分；H20继续融合output_gate只有+0.00048%～+0.00878%，已恢复。
- **证据**：avVYhr `artifacts/implementation_trial_comparison.csv`、H15～H20 ledger及`mla_parallel.py`/`hybrid.py`。

### EXP-004：MoE norm、up与两级求和融合（A类）

- **方法**：逐步融合同卡routed_norm→routed_up→moe_add→ffn_add，保留shared/residual外部输入、gamma和全部数学工作。
- **效果**：avVYhr H25相对H18，8k B1 PP1/EP8/ATP8/ADP1/DCP1 +0.021609%；B128 PP1/EP8/ATP4/ADP2/DCP1 +0.790536%；B512 PP2[47,46]/EP4/ATP4/ADP1/DCP4 +1.466912%。峰值HBM未变。相对初始对应+19.9659%、+4.8152%、+5.3905%。
- **边界**：融合扩大等待集合，shared/residual晚到可能使并行性下降；按阶段实测，不按节点数预测收益。
- **证据**：avVYhr `artifacts/evaluations/H25-screen/raw_results.jsonl`及H23～H25 ledger。

### EXP-005：Embedding与logits真实列分片（B类架构）

- **场景/方法**：边缘大权重集中在leader；Embedding `[V,D]`沿hidden列、logits `[D,V]`沿vocabulary列切为ATP份。广播token index/hidden、Gather恢复完整hidden/logits，Sampling读取完整词表。计入全部新增通信和权重切片。
- **效果**：YRJhu3 B2对初始，8k PP1[93]/EP8/ATP8/ADP1/DCP8：B1 +12.1348%、B2 +10.5059%、B4 +8.0526%、B8 +4.9690%、B128 +0.7299%、B512 +0.2600%。峰值HBM约降4.11GB；16k低batch接近。8k B1024 OOM→可行仅为容量收益，16k B1024仍OOM。
- **边界**：外部ATP相同不代表内部逻辑策略不变；与EXP-001～004尚未验证组合。曾选错logits节点为RMSNorm而构图失败，应从Sampling输入确认节点。
- **证据**：`agents/kimi_k3_search/runs/run-20261103T020810Z-YRJhu3/artifacts/candidates/B2/`、`sharding_manifests.json`、`matched_case_comparison.csv`。

### EXP-006：固定负载选择ATP/ADP/DCP（B类策略选择）

- **方法/效果**：YRJhu3初始代码从PP1/EP8/ATP1/ADP8/DCP1到PP1/EP8/ATP8/ADP1/DCP8，同8k/16k B8提升+51.44%/+51.34%，B128 +10.45%/+10.37%。
- **边界**：只是相对指定参考策略，不证明优于所有初始策略；不等于新代码收益，不能与EXP-005百分比直接相加。固定策略任务不能计为实现收益。
- **证据**：YRJhu3 `artifacts/matched_case_comparison.csv`及`comparison.md`。

### EXP-007：同数据AllGather去重（A类，legacy图证据）

- **方法**：证明同源版本/索引/rank顺序/依赖后保留一次通信，显式fan-out提供消费者。
- **效果**：`agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM` H1b→H2，8k B2048 CP1/DP8/EP8/PP1[93] overlapped约+29.05%；B8/B512 overlapped未增加但Original改善。
- **边界/证据**：该run `artifacts/h1b_full/`与`h2_cse_full/`。B2048无可行初始基线，收益仅对H1b。当前hybrid可能已无重复通信，相同shape不等于同数据。

### EXP-008：投影、Attention与状态逻辑分片对齐（B类，legacy图证据）

- **方法**：消除投影head输出与Attention/state batch输入不一致的转换，联动生产者、消费者和state读算写，保留全局归一化。
- **效果**：同legacy run H2→H3，8k B2048 CP1/DP8/EP8/PP1[93] overlapped约+11.50%；B8/B512增量很小。
- **边界/证据**：该run `artifacts/h2_cse_full/`与`h3_full/`。当前hybrid已有head/state对齐，不能重复认领；须找到真实剩余转换。

### EXP-009：batch切分改为column/head切分（B类，legacy图证据）

- **方法**：普通投影、StridedGemm、Embedding分摊权重，显式重分布衔接下游，核算新增激活通信。
- **效果**：同legacy run初始→H1b，8k B8 CP1/DP8/EP8/PP1[93] Original 11.402815→6.747319ms，overlapped +159.8915%；B512 Original 37.865352→49.056945ms，但overlapped +20.1747%。
- **边界/证据**：该run初始`rooflang/results/kimi_k3_gb300_8gpu_decode/raw_results.jsonl`与`artifacts/h1b_full/`。CP/DP数字相同仍发生内部策略变化；大batch通信可能抵消权重收益，已有ATP不应重复声称同等节省。

### EXP-010：较大局部子图融合与共同输入（A/B组合，legacy图证据）

- **方法**：按tile融合专家、KDA投影/递归/写回、MLA投影及残差norm，保留持久写回与完整混合精度成本。
- **效果**：同legacy run H3→H8，8k B512上述CP1/DP8/EP8/PP1配置overlapped +2.9809%；B2048 +9.6548%。
- **边界/证据**：该run `artifacts/h3_full/`、`final_raw_results.jsonl`、`final_optimization.diff`。H8也包含高batch shared-down row切分，不能将组合收益全部称为纯融合收益。

## 后续追加经验卡格式

- ID/修订、来源run、父版本：
- 场景与图证据、A/B分类、最小方法：
- 节省/新增的计算、HBM流量、通信和容量：
- 完整配置、初始→父/父→新/初始→新收益：
- 正确性/成本检查、原始记录路径：
- 适用域、回退/无增量/接口限制、组合及未测项：

以下保留原通用模板，涉及执行范围或评价口径时以上述协议及本轮任务为准。

将经验组织为“出现什么情况 → 采用什么方法 → 减少什么成本 → 如何验证”，用于后续agent提出可迁移的实现假设。本文件不记录搜索过程，不承诺复现历史收益。

比较前固定模型、精度、硬件、workload/context、batch、PP及层分区、EP、ATP、ADP、DCP和逻辑分片。收益来自计算图、物理放置、通信组织或依赖实现的改进；original与state-ready分别配对验证。

## 1. 多个消费者共享一次通信

**情况**：多个投影消费同一输入，但不同别名端口分别触发相同AllGather或Broadcast。

**方法**：沿别名追溯真实数据来源，确认输入版本、逻辑索引、dtype/shape、rank集合与顺序、payload及依赖一致；保留一次通信，用显式逐rank fan-out连接所有消费者。

**效果**：消除重复传输和collective调用，减少网络占用及关键路径上的通信时间。通信已被隐藏时，端到端收益可能有限。

**经验边界**：相同字节数不代表相同数据。直接重连可能违反单端口消费者约束，应使用显式fan-out并保留外部控制边；不能因共享引入更晚的共同等待点。当前图已经共享通信时，转向其他模板。

## 2. 同卡短链融合，减少中间结果落HBM

**情况**：相邻算子在同一GPU上，内部结果反复写回、读出HBM，或多个局部算子重复读取同一个输入。

**方法**：选择外部边界少、收缩后仍无环的短子图，实施合法局部融合或tile内复用。保留完整外部输入输出，让可容纳的内部中间值在片上消费；先做小范围，再按实测扩大。

**效果**：减少中间激活的HBM往返与重复输入读取，主要改善内存流量受限的区域。计算受限或片上资源不足时未必受益。

**经验边界**：保留原始操作、混合精度FLOPs、权重身份/读取比例、持久状态写回和依赖。不能仅把多个节点改名为一个节点，就假定内部流量全部消失；必须说明片上容量和tile可行性。全局归一化、跨rank归约及外部控制路径可能阻止融合。缩小图合法不代表完整图无环。

## 3. 让生产者与消费者的固定分片就地衔接

**情况**：生产者和消费者使用同一逻辑分片，却因物理设备或内存位置不匹配发生跨卡往返或中转。

**方法**：建立“逻辑分片→生产设备/内存→传输路径→消费设备/内存”的映射，在固定rank职责与层归属下调整设备、张量内存及通信端点，使高频局部链就地消费。

**效果**：减少不必要搬运和远程访问。新增设备负载或内存压力必须小于节省，否则局部通信下降也可能造成整体回退。

**经验边界**：先证明索引覆盖、rank顺序、权重身份和所有消费者不变。必要的逻辑重分布不能删除。把batch切分改成head/column切分属于策略改变，不能冒充物理放置优化；已有TP/head布局的图也未必存在相同机会。

## 4. 固定分片内复用共同输入与权重访问

**情况**：同rank的多个投影或局部计算重复读取同一输入，权重驻留/访问也可能重复，但逻辑并行策略不允许改变。

**方法**：识别同一版本的数据和真实物理权重身份，通过同卡联合计算、共享输入或可验证的局部复用消除冗余；保持原有分片、完整数学工作和真实权重读取要求。

**效果**：降低重复HBM读取。小batch可重点检查权重与共同输入流量；大batch须同时核算激活通信和中间张量成本。

**经验边界**：历史上改用列分片能节省权重，却可能增加大batch激活通信，导致原始延迟回退。当前不能靠切换行/列/head分片获得正式收益，也不能修改weight_read_fraction或计费公式模拟缓存效果。不能证明可复用的访问应继续计费。

## 5. 用精确依赖减少合法等待

**情况**：collective前rank到达时间差较大，或大范围控制屏障让本可提前开始的工作串行化。

**方法**：从trace追踪等待来源，区分真实数据依赖、状态完成依赖、负载不均衡和冗余控制边。只在证明语义等价后，用更精确的依赖表达或合法通信顺序替代过宽的同步。

**效果**：减少不必要等待及rank就绪偏差，扩大合法重叠窗口。必需通信和真实串行依赖决定的等待不能通过重排消除。

**经验边界**：先计算等待时间的收益上界，再实施最小变换。保持默认stream、全部数据/状态依赖及collective参与者。不得通过提前宣告输出、延后必需状态写回或删除依赖制造加速；理想overlap不等于已执行的调度。

## 6. 计算与持久状态采用一致的物理所有权

**情况**：循环计算与state、conv state或KV分片的位置不一致，每步发生额外搬运；临时buffer生命周期过长也可能抬高峰值内存。

**方法**：沿“旧状态读取→计算→新状态写回→完成屏障”检查分片、版本、设备和消费者，在固定逻辑分片下协同放置读、算、写；仅在全部消费者完成后释放可释放的临时buffer。

**效果**：减少状态往返和不必要的临时驻留，可能改善延迟或容量。

**经验边界**：old/new state可能确实需要同时存在。必须保留状态字节、dtype、索引覆盖、真实驻留、写回和full_state_ready依赖。容量改善单独记录；baseline OOM时没有可计算的同配置延迟/吞吐提升率。

## 7. 用端到端成本决定是否保留局部优化

**情况**：HBM占用下降、某个算子变快或overlapped提高，但original延迟没有改善；不同batch效果相反。

**方法**：固定同一case，列出节省与新增的计算、权重/激活流量、通信、同步和内存代价。先用最小补丁隔离机制，每轮测量后重新定位当前关键路径。

**效果**：避免把局部节省误判为整体加速，也避免在瓶颈已经转移后继续优化不主导的部分。

**经验边界**：核对每rank与全系统字节、带宽单位和实际关键路径。“节省字节/带宽”仅是局部乐观估算。小、中、大batch分别做同key配对，保留回退证据；降低容量占用或提高理想重叠吞吐不能替代原始执行收益。

## 将模板用于一次改动

每轮先填写下面的优化卡，再实施补丁：

| 项目 | 要回答的问题 |
|---|---|
| 场景与证据 | 哪段图或trace显示了重复成本、搬运或等待？ |
| 固定条件 | baseline与candidate的完整case key是否一致？ |
| 最小方法 | 使用哪个模板，修改哪些节点、边或物理放置？ |
| 成本预测 | 省什么成本，新增什么成本，预计影响哪段关键路径？ |
| 语义约束 | 哪些索引、权重、状态、外部边界和依赖必须保持？ |
| 实测效果 | original/state-ready延迟、吞吐、HBM如何变化，有何回退？ |
| 可复用经验 | 哪些前提下有效，失败反例是什么，下次如何提前识别？ |

缺失同配置baseline时补跑初始源码。固定batch下吞吐由延迟推导，不算两份独立收益证据。没有观测支持的机制归因标为推断，历史经验不能代替当前图的验证或停止证明。

这些模板提炼自本项目既有通信复用、局部融合、放置优化及失败反例。具体实验数字和搜索过程保留在历史run中；本文件只保留可复用的方法。执行权限与完整搜索、理论停止要求以AGENTS.md为准。


### Run evidence: stage5-dual-track-2026-11-03-current

- **EXP-001 additional evidence**: on the current hybrid graph, moving the unchanged shared-expert up/down chain to each PP stage's last rank and routed-down to the penultimate rank improved the fixed PP1/EP8/ADP1/ATP8/DCP8 parent by +22.513%/+12.831%/+4.825%/+3.456% overlapped throughput at 8k B1/B8/B128/B512. All 16 screened B128 PP1/PP2 strategies improved (+2.547% to +4.825%); no strategy regression was observed. The physical move preserves logical shards and leaves remote tensor traffic to placement accounting. Evidence: `/workspace/artifacts/parent_increment_comparison.csv` and `evaluations/exp001-placement-b128-strategies/raw_results.jsonl`.
- **EXP-005 additional evidence and combination boundary**: explicit Embedding hidden-column and logits vocabulary-column slices with Gather restoration reproduced +12.126%/+10.490%/+8.026% at 8k B1/B2/B4, but only +4.931% at B8 and +0.212% at B512. It reduced peak overlapped HBM by about 4.11GB; 8k B1024 changed OOM→feasible, while 16k B1024 remained OOM. Some B128 ATP2/PP2 configurations regressed up to 0.506%, so unconditional cross-strategy enablement is unsafe. Combined with EXP-001, same-strategy initial→final gains were +37.369% at 8k B1, +18.395% at B8, +5.449% at B128 and +3.675% at B512. Evidence: `/workspace/artifacts/matched_case_comparison.csv`.
- **EXP-006 replication**: independent initial-source enumeration reproduced ADP8/ATP1/DCP1→ADP1/ATP8/DCP8 gains of +51.439% at 8k B8 and +10.447% at B128; B512 was only +3.107% and Original latency regressed 8.159%. This remains strategy selection and is not added to implementation percentages.
- **Validation boundary**: Dense Feedback failed on tensorless `KeepAlive` device inference, so layer/device/operator critical-path detail is unavailable. EXP-002/003/004/010 remain pending or need development support; this run does not establish a global stopping bound. Full migration states are in `/workspace/artifacts/history_transfer_results.jsonl`.


### Run evidence: stage5-fusion-transfer-2026-11-03

- Fresh Dense Feedback on ATP8/DCP8 now succeeds (99.9707% layer assignment), superseding this run's historical KeepAlive collector failure.
- EXP-003 DCP pack/merge fusion: +0.2233%/+0.7597%/+1.9607% at 8k B8/B128/B512 versus the retained parent; contract PASS, AllToAll payload unchanged.
- EXP-004 MoE norm/up/two-join fusion on EXP-003: +0.2472%/+0.8459%/+2.4022%; no representative regression, but below 5%.
- EXP-002 routed expert up/down fusion on the combination: +1.3472%/+0.1221%/+0.3207%. Full combination versus the pre-fusion retained candidate is +1.8246%/+1.7362%/+4.7448% at 8k and +1.8205%/+1.7234%/+4.6543% at 16k. Classify as positive NO_INCREMENT, not a new significant implementation gain.
- EXP-010 source is available in the mounted legacy run. Its final diff mixes broad fusion with high-batch row sharding, so a current A/B-separated port remains pending; source unavailability is no longer a valid exclusion.
- Evidence: `/workspace/artifacts/fusion_matched_case_comparison.csv`, `analysis_index.json`, and `history_transfer_results.jsonl`.

- **Retention correction**: EXP-002/003/004 trial code was reverted after positive but sub-5% results. The PP projection frozen-test failure reproduces on the byte-exact restored parent, so it is an inherited retained-parent validation gap rather than a fusion-caused regression. Do not treat these trials as retained implementation gain.


### Run evidence: final-batch-replay-v1 / 2026-11-03T12:07Z (checkpoint)

- Initial input fingerprint `59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f` exactly matches YRJhu3 initial snapshot; 119 compatible initial records indexed without redefining baseline. Independent-stage inheritance is recorded in `/workspace/artifacts/independent_stage_best.json`.
- EXP-001: unchanged-shard shared/routed physical placement passes 4/4 8k/16k ATP8/DCP8 B8/B128 screens; cumulative overlapped gains +13.68–13.71% / +4.74–4.78%.
- EXP-005 on EXP-001: edge column sharding passes 4/4 screens; cumulative +18.35–18.39% / +5.41–5.45%; parent increment is separate in screen evidence.
- EXP-003: fresh low/mid/high DCP8 profiles now include operator_diagnosis.md and all tables. Pack/merge fusion passes 6/6 8k/16k B8/B128/B512; cumulative +18.62–18.66% / +6.20–6.25% / +5.60–5.71%. Positive sub-5% parent increments remain candidates for full-batch validation.
- EXP-007: conservative alias/version/layout/participant/control audit finds zero exact duplicate collectives in initial ATP8/DCP8 B8 (24 AllGather). This excludes only exact CSE in that graph, not all possible redistribution optimizations.
- EXP-004 and EXP-002 screens, full final replay, complete target audit and stopping proof remain PENDING. No final acceptance or retained fusion gain is claimed at this checkpoint. Evidence: `/workspace/artifacts/history_transfer_results.jsonl`, `screen_comparison.csv`, `initial_profile_audit.json`.


### EXP-011：精确 PP 边界与 AttnRes 活动跨度（B类配置选择）

- 来源：PP boundary / final-batch-replay checkpoint 2026-11-03T12:07Z。同一 P7 源码 `2e585d5a07e3fe0e6a258a20c362f578c4c390411df725a5215407a6861874b6`，PP2/EP4/ADP1/ATP4/DCP4、B128，`[47,46]→[49,44]` 在8k/16k overlapped 两坐标约 +17.78%/+17.84%。Original 约56.27ms几乎不变，不能称真实GPU加速。
- 图/trace证据：`/workspace/artifacts/dense_feedback/PP-partition-P7/`。93层完整，PP Send数量均为2；精确边界改变残差支路进入stage活动窗口的时点，不能把逐层累计work当关键路径。
- 已实际执行三个分区 `[44,49]`、`[48,45]`、`[49,44]` × 8k/16k × 全11 batch，共66条独立最终复测；60 overlapped显存可行、3实际OOM、3投影显存不可行。完整曲线保留回退；不能将B128结论推广至任意分区/所有batch。
- 边界/待办：初始源码同分区对照、初始策略前沿与停止证明仍待完成。证据 `/workspace/artifacts/pp_final_replay_root.json`、`pp_partition_hypothesis.json`。

### EXP-001 additional evidence: cyclic nonleader placement (checkpoint)

- P8 在8k/16k ATP8/ADP1/DCP8 B8/B128四点的overlapped和Original与P7完全相同，峰值HBM下降5.082GB；这是容量机会，不是新增吞吐收益。
- P9把轮换限制在单attention组且EP>=4，使shared/routed分支保持不同非leader端点；其余配置保留父放置。正在测16k B1024等容量点，尚未保留或宣称最终验收。


### Run evidence: resumed P9 screening / 2026-11-04

- EXP-001: P9 restricts layer-cyclic shared/routed physical placement to ADP1 and EP>=4, preserving distinct nonleader endpoints. Of 16 screens, 9 eligible pairs have identical overlapped throughput, 2 eligible 8k B1024 pairs improve +0.22047% (ATP8/DCP4) and +0.22387% (ATP8/DCP8); 16k B1024 ATP8/DCP8 changes actual OOM to feasible at 283.08984GB peak projected HBM. OOM has no speedup percentage. Native full-batch replay at fingerprint `6ce6079c853e432c96bd529f246195ddb03b0c8c19e6a2f5f6d5295c07ee4cdc` is pending; P9 is archived trial, not accepted retained final.
- EXP-002 combination boundary: P5 broad-local-fusion trial gained at B8 but regressed at four B128/B512 screens; routed-expert-only P6/P7 avoids these broad-fusion regressions in measured screens. No positive sub-5% increment is treated as zero or grounds for skipping replay.
- Source and traces remain available; EXP-009/010 shared-down contracting-row split is planned as a separate B trial with full Scatter/Reduce costs, not yet applied. Evidence: `/workspace/artifacts/trial_reconciliation.json`, `P9_freeze.json`, `P10-hypothesis.json`. These are incomplete checkpoint findings, not a finite-domain stopping proof.


### Run evidence: remaining FFN projection ports / 2026-11-04

- EXP-010 shared-down row-only port P10: real K slices plus Scatter/full Reduce, static full reduction arithmetic explicitly charged; 8k B8 ATP8/DCP8 +6.11614% versus P9, B32 +1.98825% (16k +1.98139%); B64 -0.01158%, B128 -0.36332%, PP2 B128 -0.53198%. Preserve the source trial and regressions. No unconditional retention or full final acceptance claimed; a shape/topology service-cost guard is registered before inspecting boundary gains. Evidence `/workspace/artifacts/P10-matched-screen-evidence.json`, `P10-legality-cost-audit.json`.
- EXP-009 routed-down full EP column port P13: complete bf16 weight/index ledger and full output Gather pass contract/cost checks, but all four screens regress (-1.8554% to -3.6836%). Original also regresses. This excludes unconditional full-EP column placement at those points, not all subgroup/combined reuse layouts. Evidence `/workspace/artifacts/P13-matched-screen-evidence.json`.
- HBM/DRAM: all expert weights can legally reside on the four original DRAM banks while preserving identities/read fractions and charging real C2C/DRAM traffic. P11 paired feasible throughput regresses 92.99–96.88%; B2048 is feasible at 8k/16k, B4096 actual OOM. No feasible same-batch parent records yet exist for those extension points, so capacity is diagnostic, with no speedup percentage. Evidence `/workspace/artifacts/P11-matched-screen-evidence.json`.
- EXP-009/010 next actual trial P15 uses paired gate/up columns with original scale block identities and matching shared-down K rows; removes only index/version-identical intermediate Gather+Scatter, retains local intermediate HBM read/write and charges full Reduce arithmetic. Static graph/placement/weight/FLOP and toy index algebra pass; screen underway. No checkpoint/GPU numerical engine used.
- Space handling: archived diagnostic JSON compressed losslessly with verified SHA256 roundtrip, catalog `/workspace/artifacts/profile_compression_catalog.json`. Raw performance JSONL and all source snapshots remain unchanged.


### Evidence update — P15 boundary evidence 2026-11-04T02:49

Paired shared-FFN TP (existing EXP-009/010 evidence, not a duplicate method): exact same P15 source `82e88da2777302671f6188db9ec4447c0ab71ee4e356aa98bfbd880e42278eec` completed eight screens against P9. 8k ATP8/DCP8 PP1 gains at B8/B32/B64 are 10.080595%, 2.486085%, 0.262705%; B128 regresses 0.145544%. 8k ADP8/ATP1 B8 gains 4.943049%. PP2 ATP4/DCP4 B32 gains 0.508507%, B128 regresses 0.673316%. 16k B1024 gains 0.592328%, with Original latency regression. These are ideal overlapped simulation projections, not GPU execution. All raw pairs: `/workspace/artifacts/P15-matched-screen-evidence.json`. Unconditional candidate remains archived and undecided, not final retained. Positive sub-5% increments are preserved. A public per-layer slow-rank read-service guard P16 is registered but untested; full replay, initial domain supplement, new-layout communication-sharing combination and stopping proof remain pending.


### Evidence update — P16 public service guard evidence 2026-11-04

Existing EXP-009/010 paired-FFN methods: P16 computes per-layer exact desired-owner loaded-weight maxima before/after sharding and requires predicted HBM service saving >1.5×new Broadcast/Reduce plus conservative activation service. Shapes and real preset bandwidth/latency only; observed-case lookup is absent. Eight screens against P9: +10.080595% at8k B8 ATP8, +1.825700% atB32 ATP8 (68/92 MoE layers enabled), +4.943049% atB8 ADP8/ATP1; five other screens exactly fall back to P9. No throughput regression in these eight points. Policy can discard small P15 gains (e.g.16k B1024 +0.592328% becomes0), so this is a tradeoff, not proof of dominance of every P15 trial point. Actual decisions persist as raw `sharding_decisions`; reporting-only metadata extension verified at same B8 graph with all metric fields identical to P15. Fingerprint `a5cce670e348c063d1b809bc7bc899c83cc3e7e880e5b88658abd25a13c7e3bc`; evidence `/workspace/artifacts/P16-matched-screen-evidence.json`. Full final replay, capacity and finite-domain proof pending; not final acceptance. Initial native410/custom66 and15 growth records now supplemented at immutable initial source.


### Evidence update — P17/P18 same-layout attribution evidence 2026-11-04

Existing EXP-007/009/010: P17 combines paired shared-FFN TP and routed-down column TP, sharing exactly the same ffn_fan normalized-input Broadcast with local per-rank Spawn. Full routed Gather/shared Reduce remain; static contract, dtype work, unique weights/read totals and state audits PASS. All8 screens improve versus P15; compared with retained P9, B8 ATP8/DCP8 improves17.673479%, B128 ATP8 improves0.981353%, 16k B1024 improves2.380765%, PP2 B128 regresses0.223395%. The P18 ablation preserves the same logical layout but has separate Broadcasts: P17 overlapped increment is0 at3/4 points and +0.100045% atPP2 B128, while Original latency improves0.488%-1.816%. Thus the observed main overlapped gain is from the combined new layout; attributing it to communication CSE is unsupported. Standalone routed-down P13 regressed, yet its combination is positive: standalone rejection does not rule out combinations. Sources and exact comparisons are `/workspace/artifacts/P17-matched-screen-evidence.json`, `P17-vs-P18-fixed-layout-ablation.json`, `P17-legality-cost-audit.json`, `P18-legality-cost-audit.json`. All are exploratory, not final replay acceptance; no actual GPU execution.


### Evidence update — P17 actual complete-curve checkpoint 2026-11-04

EXP-007/009/010 combination P17 source `e6f5406e2fd93ff0d2679282266bb17d945389366cab4151819bca13fca7b899` actually reran native410 and custom-PP66 targets, both contexts and all11 batches. Independent source/contract/status/units/coverage/copy checks PASS;112 protected regressions PASS. Initial408 eligible pairs:0 regressions,298 significant. Retained-parent P9 418 eligible pairs:62 regressions,142 significant; two P9 B256 frontier points atPP2[49,44] (8k/16k) lack P17 weak-dominance witnesses. Initial fixed-workload frontier retention passes. This is NOT final acceptance; P9 remains fallback, P17 is a completed replay trial. Additional15 actual growth points include2 feasible8k B1152 strategies against measured initial OOM; P9 growth comparison pending. Full table/evidence `/workspace/artifacts/baseline_comparison.csv` and independent verification. Broad whole-MoE fusion P20 was NOT APPLIED: its request-tile plan did not prove unchanged physical weight reads without unpriced cache/global synchronization. Conservative P21 retains every local dispatch/partial-output HBM transfer and duplicated routing work; P19/P21 remain planned. Positive small increments and all regressions are preserved, not thresholded to zero.

### EXP-008/009 additional evidence: P19 routed-up rows and EXP-005 PP edge boundary
- Current retained run,2026-11-04: P19 keeps original full routed norm, row-splits routed-up3584x7168 and fully reduces7168 outputs before joins. Relative to P17 four fixed-workload screens gain10.62694%,1.45432%,0.43019%,0.74747%; graph contract PASS. Restored intermediate writes/reads and all BF16 reduction work are charged. Evidence `/workspace/artifacts/P19-legality-cost-audit.json` and `P19-matched-screen-evidence.json`. Full replay and retention pending.
- P22 applies existing edge column TP to PP first/last stages: PP2 B8+2.56694%,PP2 B128−0.28994%,16k B512−0.41074%,PP4 B128 equal. Per-operator edge service hotspots alone do not establish throughput improvements. Evidence `/workspace/artifacts/P22-matched-screen-evidence.json`; archived trial, not retained; credible combinations pending.
- Actual parent P9 growth15 cases has4 projected-feasible versus P17 two; INITIAL OOM-to-feasible is not new parent capacity gain. This checkpoint is incomplete, not final acceptance.

### EXP-009 additional evidence: conservative all-expert column TP P21
- 2026-11-04 retained-run trial P21 changes effective expert ownership toEP1/TP=stage size while external EP remains stage-group scalar; actual logical layout explicitly recorded. All896 experts have paired gate/up intermediate slices and matching down rows/K32 scales. Real full TokenDispatch/TokenCombine are duplicated per rank, retaining local HBM writes/reads and charging repeated math; full3584 partial Reduce precedes original norm. No giant accumulator/input cache fusion.
- B8 static protected contract PASS:677883 kernels,2654014 slices; total resident and read bytes exactly equalP17; adds623185920 BF16 work. Four representative parent gains:8kB8+2.35878%,8kB128+7.16508%,PP2B128+1.94282%,16kB1024+30.32357%. The last INITIAL record is ineligible/OOM, so no initial speedup is calculated. Evidence `/workspace/artifacts/P21-legality-cost-audit.json` and `P21-matched-screen-evidence.json`.
- This is a B architecture trial, not retained/final acceptance; full curves, combination and numeric execution limits remain explicit.

### EXP-008/009 combination evidence: P24 expert and routed-up TP
- P24 combines conservative P21 expert columns with P19 routed-up rows after full unchanged norm. Full expert3584 Reduce and routed-up7168 Reduce both charged, all restored intermediate HBM traffic retained. Protected static contract PASS; resident/read totals and state preload matchP21 exactly. Four representative increments versusP21:+10.90495%,+1.56015%,+0.49427%,+0.97634%. Initial8kB8 cumulative+61.04224%; INITIAL16kB1024 ineligible/OOM, no percentage.
- Evidence `/workspace/artifacts/P24-matched-screen-evidence.json`, `P24-legality-cost-audit.json`, archived449b4c62450cd53a90dcf8c049bbece6091c606d7e8e30cc66f6228f17370cb9 source. P24 remains experimental; historical context applicability, PP-edge combinations, complete frozen replay and frontier retention/stopping audit pending. No real GPU speedup or numerical execution established.

### EXP-005 combination boundary: P25 PP edges after expert/routed-up TP
- 2026-11-04: P22 PP-edge-only trial had regressions, but after P24 conservative expert-column/routed-up-row TP, P25 same edge transformation yields+3.88341% atPP2B8,+0.67036% atPP2B128,+0.79579% at16kPP2B512,PP4B128equal versusP24. All4actual parent controls and candidate records are ok/contractPASS/overlapped-feasible. Do not infer combination failure from isolated regressions, or dismiss positive sub5% increments.
- P23 routed-up+PP-edge versusP22:3positive/1regression, archived. P25 selected as trial for complete validation, fingerprint4a3390f3b7aa535a2dc7c6bb1b4c5aedc9c36ddb41171d83f3f4f32be94e4949; P9 remains retained fallback. P24 actualB8/B128 at32k/64k/128k all feasible, so final scope expands to23strategies/fivecontexts/11batches. Full replay/profile/regression/frontier/stopping pending; no final acceptance.
- Evidence `/workspace/artifacts/P25-matched-screen-evidence.json`, `P23-matched-screen-evidence.json`, `P24-historical-applicability.json`, `P25-full-sharding-manifests.json`.

### EXP-009/005 API validation boundary: explicit compound layouts P27
- P25 implicit default expertTP caused4protected default-EP fixture failures plus1toyPP projection behavior failure (107pass/5fail). P26 expertflag alone fixed4 but left1projectiondefault failure. These are archived API/default-layout regressions, not evidence against the legal explicitly selected architecture. Protectedtests/contract/Simulator/metrics were not edited.
- P27 adds explicit Case/HybridConfig expert_tp andprojection_tp flags, defaultFalse preserving prior default graph; selectedcandidate bothTrue reproduces P25 expert-column+routed-up-row+PP-edge layout. Both flags enter caseIDs/sweepkeys/rawmetadata, preventing same-source cache collision.112protectedtests pass;4actual representative pairs have exactly equal metrics versusP25; static math/weights/read/state/comm invariance PASS. Independent FP64 routed-expert/paired-column/K32-index andglobalnorm/routed-up algebra passes TP1/2/4/8, not FP4/BF16 GPU numeric validation.
- Source e3cefeab6b10c247c2ef008292476c80222a1f4e418865435c04de6b01255cfa, archive `/workspace/artifacts/candidates/P27`, evidence P27-vs-P25-API-metric-invariance.json, P27-static-layout-invariance-audit.json, P27-expert-tp-algebra-reference.json. APIchange gain0%, no new operator improvement claimed. Frozen23strategy/fivecontext/11batch replay1190legal cases pending; P9 retained fallback.

### P27 frozen replay execution started (incomplete checkpoint)
- New actual final replay is running at `/workspace/artifacts/evaluations/final-replay-e3cefeab6b10c247c2ef008292476c80222a1f4e418865435c04de6b01255cfa/`,1190legal/75invalid targets,23strategies,8k/16k/32k/64k/128k,11batches. Selected expert_tpTrue/projection_tpTrue immutable throughout. No exploration candidate record seeding.
- P27 freshPP2 profile complete and metric-invariant versus its actual4case verification; P25graph-compatiblelow/mid/high profiles remain validdiagnostics via exactP27 metric+staticproof. Source/default API regressions corrected without changing protectedtests/evaluatorcost/metrics.
- Still pending: entire candidate replay, missing compatible INITIAL/P9 historical-context controls, capacity/growth, Pareto and finite-action stopping. P9 retained fallback; no final acceptance. Live checkpoint follows `/workspace/artifacts/handoff.json`.


### P27 replay continuation audit — first two complete batches
- Frozen P27 selected explicit expert/projection layout actually completed B1/B2 across five registered contexts and applicable strategies:160 unique records, all ok/contract PASS/overlapped-memory feasible. Independent target/source/flags/unit audit has no errors;1190 legal targets remain the full required scope. Source and simulation drivers unchanged. This is a partial checkpoint, not acceptance.
- Compatible INITIAL and retained P9 historical-context controls are still pending; missing baseline rows retain blank percentages. The P27 API fix reproduces P25 metrics and carries zero operator increment. P9 remains retained fallback. P28 independent-expert grouped launch remains a planned A trial after the frozen replay, with every distinct expert input/output and weight read retained; no operator-count or invented launch-cost benefit claimed.
- Evidence: /workspace/artifacts/evaluations/final-replay-e3cefeab6b10c247c2ef008292476c80222a1f4e418865435c04de6b01255cfa/registered_independent_verification.json, /workspace/artifacts/P28-hypothesis.json, /workspace/artifacts/baseline_comparison.csv.


### EXP-011 evidence-index completion for current retained run
- Initial same-partition66 controls are now actually complete and merged, preserving immutable INITIAL identity and original raw-line references (pp_initial_replay_root.json). Retained P9 custom66 controls are complete (pp_final_replay_root_P9.json). P27 frozen replay includes these3 custom partitions atall5contexts/11batches and is still running. Historical-context initial/parent controls and full frontier/stopping remain pending.
- P17 failed P9 retention at8k/16k B256 PP2[49,44]; this explicit counterexample prevents promoting isolated B128 boundary improvement to whole-curve retention. History-transfer log now indexes EXP-011 by its ownID; historical percentages are not this round new gains.


### P27 resume evidence — frozen identity and partial replay 2026-11-04T08
- Resumed only within original e3cefeab frozen replay after verifying model/experiment manifest, scope and both evaluation-driver hashes. B1/B2/B4/B8 now complete:385 actual candidate records, no exploratory/parent seeding. WORKERS=8, one pool; source unchanged. Full1190 legal/75invalid domain and INITIAL historical controls remain pending; P9 fallback retained, P27 trial on disk. No final acceptance.
- Terminology correction for this run: positive sub5% measured parent increments are positive, nonsignificant gains; earlier wording “positive NO_INCREMENT” must not be interpreted as zero or justification for skipping full replay. API-only P25→P27 exact metric invariance is a genuine zero operator increment.
- Existing EXP-002/003/004 actual minimal trials and fresh profiles are present; their prior KeepAlive failures are superseded. P28 grouped-independent expert trial remains pending until the whole frozen replay exits, with all distinct ports/materialized buffers, weight identities and reads retained; operator count alone predicts no speedup.
- Evidence: /workspace/artifacts/P27-checkpoint-report-independent-audit.json, baseline_comparison_generation.json, P27-profile-final-invariance-diagnostics.json, history_transfer_results.jsonl.


### P27 actual full registered replay completed — 2026-11-04
- EXP-005/008/009 architecture combination, explicit expert/projection TP: original frozen e3cefeab source actually completed1190 legal targets,23strategies/fivecontexts/all11batches,1031ok159actualOOM,948overlapped-memory-feasible.75batch/ADP-invalid targets have concrete divisibility evidence. Independent source/flags/contract/units/coverage auditPASS.
- In the existing compatible INITIAL/P9 8k/16k control domain, all old fixed-workload frontiers now have P27weak-dominance witnesses; P17 previously missing two B256 PP2[49,44] points are covered. Report826eligible INITIAL+P9pairs,642significant,0overlapped regressions. Missing historical-context controls714INITIAL and parent controls remain pending; no superiority over unmeasured initial strategies there.
- EXP-002 grouped-independent expert launch P28 retains2654658 physical weight slices and896distinct ports perrank;736groups audited. Full identity/read/buffer multiset matchesP27; same dtype work/state/communication, no launch or cache credit. Four actual screens:one+4.32345e-8%,three−2.14854e-8% to−3.63845e-7% overlapped,all fourpeakHBM increase0.000153–0.019530GB. These raw signs are preserved, not thresholded to zero. Two-strategy/five-context/all11batch110case actual replay now running before retention decision.
- Evidence:/workspace/artifacts/P28-legality-cost-audit.json,P28-matched-screen-evidence.json,P28-fullcurve-scope.json,baseline_comparison.csv. P9 remains fallback; P27best complete replay trial; P28notretained. Capacity/growth, missing controls and finite-action stopping remain pending; no final acceptance or realGPU claim.

### P28 complete trial and P27 necessary capacity floor — 2026-11-04
- EXP-002 same-layout independent-expert grouping: actual110case replay (two strategies/five contexts/eleven batches),102ok8OOM.97eligible parent pairs:62positive35negative; −6.9970013e−7% to+2.4475229e−7%, preserved without thresholding to zero. HBM never decreases (0 to+0.05505024GB).24/51 old frontier points lack weak-dominance witnesses in declared trial domain. P28 archived and reverted to exact P27 for frontier-retention failure and absence of local service/HBM savings, not merely increment<5%. See P28-fullcurve-independent-verification.json and P28-retention-decision.json.
- P27 capacity floor:23actual selected graphs,115strategy/context necessary bounds,checked against1031actualok records with zero contradictions. Resident weights+old preload state only; excludes newstate/activation/workspace. This is a necessary batch upper bound, not exact OOM boundary or proof of monotonic feasible memory. See P27-capacity-floor-audit.json.
- Remaining graph-driven opportunities registered: stage-wide EP edge columns when ATP<EP (P29), and dense layer paired gate/up columns+down rows (P30). No result or acceptance claimed; fresh parent profile running.

### EXP-005/009 stage-wide edges and first dense TP — P29/P30 — 2026-11-04
- Fresh P27 selected ADP8/ATP1/DCP1 PP1 B8 profile collected successfully with current mounted diagnostics;687076operators. Rank0 logits/embedding memory services0.293943296/0.29361562ms; denseup/down0.06064088/0.0303614ms. These are service observations, not additive critical-path savings. Evidence:P29-P30-parent-profile-evidence.json.
- EXP-005 P29:explicit projection branch expands embedding/logit columns from attention ATP to stage EP; full Broadcast/Gather, full original outputs before consumers. Exact math/edge index/resident/read/state ledger PASS;78protected regressionsPASS. Four actualscreens vsP27:8kB8ADP8 +5.990737%,8kB128ADP8 +1.700327%,16kB512ADP8 +1.712844%,8kB128ATP4 +0.267356%; alloverlapped-memory-feasible, no regression. Initial cumulative gains separate,16kB512 initial pairing ineligible. P29archived,notretained.
- EXP-008/009 P30:first dense layer paired gate/up output columns with matching down rows acrossEP, original FP8 weights and UE8 scales preserved; full inputBroadcast and outputReduce, B*(EP−1)*7168 additions explicitly charged. Exact weight/scale cover,unchanged non-dense resident/read andstate ledger PASS;78protected regressionsPASS. Four actualscreens allpositive vsP27, max<5%; nottreatedaszero. Evidence:P30-matched-screen-evidence.json,P30-legality-cost-audit.json. P30archived,notretained.
- P31 combination registered; actualfullgraph union andregression checks running. Before delivery any selectedsource must have itsown actualcompletebatch/context/strategy replay. No acceptance or GPU execution claim. This extends existing cards; no duplicate method ID.

### EXP-005/009 P31 combination and EXP-008 KDA mixed ownership preflight — 2026-11-04
- P31 actual eight representative cases with fresh profiles: four PP1 cases allpositive vsP27 (+0.562669% to+6.983097%); PP2nativeB128,PP4B128,PP8B128 exactlyzero;PP2[49,44]16kB256+0.240297%. Actualcostunion ofP29+P30 PASS,112protectedtestsPASS. P31 archived stagebest86f4ad1c, notfinalaccepted; own complete1190case replay pending. Profiles losslesslycompressed with originalhashcatalog, CSV/diagnosis retained.
- EXP-008/009 P32b mixedKDA: MLA remains declaredATP/DCP; eligibleKDA changes toADP=EP/ATP1 and completeheads perrequestgroup, fullhidden restored eachlayer. Exactglobalweight/index/state ledgerPASS: KDA physicalweight/read30.686944632GB→245.495557056GB inEP8, oldstate1899233280bytes unchanged; allstateindices/holds preserved;BF16 reduction27697152FLOPs no longerrequired duefullhead ownership. Additional requestScatter/Gather charged.112protectedtestsPASS, toyFP64 head/requestnorm/output algebraPASS; no lowprecisionGPU execution. Four actualprofile screensrunning, B1024crossovercases registered before any negative-mechanism rejection. P32 preflightarchived;P32b corrects KDA DCP diagnosticto1, no performancecredit for metadata.
- Evidence:P31-matched-screen-evidence.json,P31-PP-matched-screen-evidence.json,P32b-legality-cost-audit.json,P32b-KDA-weight-index-ledger.json,history_transfer_results.jsonl. INITIAL never replaced.


### EXP-008/009 mixed KDA completed rejection and analytic-policy successor — 2026-11-04
- P32b actual4 freshprofile screens allregressed against actualP31: −42.021687%,−10.571567%,−6.692880%,−4.530363%. Additional8kB896 eligible−4.028113%;8k/16kB1024 actualOOM whileP31actualparents bothok. ExactP31 restored before successor. No positive trialpoint, no retainedgain; not a <5% rejection. Evidence:P32b-matched-screen-evidence.json,P32b-boundary-matched-screen-evidence.json.
- P33 registered independent MLA/KDA batch/head strategy. Minimum isolated unchanged-kernel maxrank local/network service chooses among legalEPdivisors frompublicshapes; proxy is notthroughput or schedule. CanonicalADP8/ATP1 B8 actuallyselectsKDAATP8: physicalKDAweight/read245.495557056GB→30.686944632GB, extraBF16reduction27697152FLOPs; allrequirednorm/wo communicationcharged. Exactweight/scale/index,stateB×Hcoverage,nonKDAcost,preload/holds auditPASS;112protectedtestsPASS. Fouractualprofiles running, no performanceclaimed. Evidence:P33-legality-cost-audit.json,P33-sharding-manifests.json,P33-hypothesis.json. P31 remainsstagebestarchive, ownfullreplay pending.


### EXP-008/009 P33 actual screen and proxy failure boundary — 2026-11-04
- Four fresh actual P33 profiles complete; relative actualP31:8kB8ADP8/ATP1 +64.654896%,16kB512ADP8/ATP1 +7.217133%,8kB128ATP4/DCP4 +2.441121%,8kB1024ATP8/DCP8 −1.505372%. Lastpoint Original latency −3.139558% whileoverlappedregresses; idealoverlapacceptance mustnotbeswitched to Original. AllfourcontractPASS andoverlappedmemoryfeasible. No realGPU claim.
- Isolated KDA servicepolicy selectsTP4atB1024; this removes fullgraph overlap opportunity despite Original improvement, falsifying proxy-as-throughput assumption. Preserve allraw signs. FrozenP33 actual145case trial started across3strategies×5contexts×11batches,20divisibilityinvalid; noexplorationseeds andnoOOMpruning. Notfinal1190domain acceptance, notretainedyet. P31 remainsstagebestarchive; INITIAL neverreplaced.
- Evidence:P33-matched-screen-evidence.json,P33-fullcurve-scope.json,P33-profile-feedback.json,P33-checkpoint-report-independent-audit.json.


### EXP-002/003/004 resume evidence re-audit — 2026-11-05
- Existing actual minimal transfer records were re-read against native JSONL lines: EXP-002 fourteen, EXP-003 six, EXP-004 six. Candidate source identities, available exact-workload/external parent pairs and stored increments checked PASS. This is evidence verification, not new model improvement. Existing P33 low/mid/high fresh operator/layer/device/communication/HBM diagnostics and operator_diagnosis.md are present; historical KeepAlive failures are superseded. See /workspace/artifacts/history-EXP002-003-004-resume-reaudit.json.
- P33 frozen145case/3strategy/5context/11batch trial previously stopped on ENOSPC. Recovery preserved108 valid complete records, backed up original truncated JSONL and removed only2907byte invalid final fragment; same source/model/experiment fingerprint resumed with workers8, one supervised pool. See P33-disk-recovery.json and P33-fullcurve-resume.log. Current57GB free allowed recovery; no permanent mount blocker. Complete curve/retention and full1190-domain selected-source validation remain pending; P33 is not retained or final accepted. No new experience ID.


### EXP-008/009 P33 completed trial and proxy counterexample — 2026-11-05
- Same frozen e9250468 source actually completed145legal cases,3strategies×5contexts×11batches;132ok/overlapped-feasible,13OOM,20divisibility-invalid. Actual replay independent source/contract/layout/units/coverage auditPASS. Against available actualP31 parent controls:9eligible,3significant,2regressions; baseline coverage remains sparse. Against completeP27 ancestor trial-domain controls:129eligible,56significant,2regressions,3OOM-to-feasible capacity points. Missing INITIAL historical controls remain missing; no OOM percentage.
- At8k/16k B1024 declaredATP8/DCP8, proxy selectsKDATP4: overlapped−1.50537193%/−1.45264719% versusP31 althoughOriginal improves3.13955809%/3.06281472%. Two measuredP31 frontier points lack candidate weak-dominance witnesses in the complete three-strategy trial domain. P33archived,NOT retained; positive sub5% increments were preserved and full trial curves measured before decision. RegisteredP34 stage-wide KDATP=EP will be tested next; no source/result claim yet.
- Evidence:/workspace/artifacts/P33-fullcurve-comparison.csv,P33-fullcurve-comparison-audit.json,P33-complete-trial-frontier.json,P33-retention-decision.json. Overall1190-domain selected-source replay, baseline supplements,growth andfinite-actionstop remain pending.


### EXP-008/009 P34 stage-wide KDA heads representative evidence — 2026-11-05
- P34 replaces isolated service-proxy KDA degree choice with explicit KDA_TP=stageEP,KDA_ADP1,KDA_DCP1 for every originalKDA layer; MLA retains declaredATP/ADP/DCP. No measured-case lookup. Exact physical weight-ID/slice/consumer/read multiset, full dtype work including required headreduce, state B×H coverage, old/new writeback/completion and all communication auditPASS.125protectedtestsPASS (previous112 plus13generic Kimi graph checks). Four new fresh operator/layer/device/communication/HBM profiles collected and read.
- Relative actualP31 sameworkload controls:8kB8ADP8/ATP1 +64.6548956499%,16kB512ADP8/ATP1 +7.2171334931%,8kB128PP2[47,46]ADP4/ATP1 +4.7288205775%,8kB1024ADP1/ATP8/DCP8 exactly0%. Lastcase preservesP31graph and is Acoverage-only, not newimplementationgain. First three are Bnewarchitecture changes. Initial8kB8 cumulative+121.315776219%;PP2B128+10.9861326512%; INITIALineligible/OOM cases have no percentage. Positive sub5% retained for fullvalidation.
- New frozen source677dd13f7110c59fcd9780fe6228c228f3b249bd4fdb1c8b732753a822722eba actually replaying1190legal targets across23strategies/fivecontexts/all11batches,75divisibilityinvalid,workers8 onepool. Fresh directory and no exploratory seeding. This is not finalacceptance orGPUexecution; parent/INITIAL missing controls,growth/frontier/finitebounds pending. P33 completed trial is archived/notretained;P31stagebest archive andP9fallback preserved.
- Evidence:/workspace/artifacts/P34-matched-screen-evidence.json,P34-profile-feedback.json,P34-source-boundary-and-preflight.json,P34-replay-freeze.json,P34-full-sharding-manifests.json. No new experienceID; existing cards extended.


### EXP-008/009 P34 resumed actual replay and source-specific capacity audit — 2026-11-05T0749
- Same frozen 677dd13f source resumed with one workers8 pool after verifying current launcher PASS and original source/scope/driver identity. Existing876actual records preserved; completeB1–128,870ok6OOM,856overlapped-feasible at resume audit. No exploratory seeding, no new model changes or baseline replacement. This is partial coverage, not acceptance.
- Independent three-view report audit PASS_CHECKPOINT:2530rows/230eleven-row state curves,384eligiblepairs at report cutpoint,0pairedregressions; missing INITIAL714 historical controls and sparseP31 parent controls remain explicit. Reporting attribution corrected to fixed stage-wide KDATP=EP, not the rejected P33 isolated service proxy.
- P34 necessary global resident+PP-projected oldstate floor:115strategy/context bounds, maximum legal batch2261; checked895actualok P31/P34 records without contradiction. Only26pairs can exceed1024 under this necessary bound;63growth targets registered with no firstOOM pruning. This does not prove feasibility monotonicity or exact capacity. Evidence:/workspace/artifacts/P34-global-capacity-floor.json,P34-global-capacity-floor-actual-check.json,P34-growth-registration.json. Full replay, controls, growth, frontier and finite-action/combination stopping remain pending. No new experienceID or GPU execution claim.


### EXP-011 current P34 trace-driven PP follow-up registration — 2026-11-05
- A read-only operator-CSV reconstruction reproduces all4 P34 fresh-profile overlapped user metrics within reltol1e-8, using first/end/local/exposed-network windows; see /workspace/artifacts/P34-stage-projection-diagnostic.json. PP2[47,46]/EP4/ADP4/ATP1/DCP1,8kB128 has stage overlap spans26.0070697892/32.5108893163ms, despite near-equal accumulated local/memory work. Service balancing is therefore not a strict partition throughput bound; start skew and residual-bank arrivals matter.
- P35 registers same-source PP2[49,44]/EP4/ADP4/ATP1/DCP1 four-case strategy-selection trial (8kB8/128/512 and16kB128), not a model implementation change. Existing custom partition coverage onlyATP4/DCP4 does not cover this distinct mixed-MLA/KDA config. Static fullcover/weight/read/state/communication checks must pass before simulation; no P35 result yet. P34 frozen1190case pool must finish first; currently actual1075,B1–512complete,1014ok61OOM,946overlapped-feasible.
- Evidence:/workspace/artifacts/P35-hypothesis.json,P35-sharding-manifest.json,P35-screen-cases.json. Selected-source final replay, missing INITIAL/P31 controls,growth and finite-action/combination stopping remain pending; no final acceptance. This extends EXP-011, no new experienceID.


### EXP-011 追加证据：P35-final-curve-677dd13f (2026-11-05T09:35:56.774278+00:00)
P34 源码不变，仅 PP2 [47,46]→[49,44]，EP4/ADP4/ATP1/DCP1，保留 stage-wide KDA head 布局与 expert/projection TP。独立静态审计核对93层、原始权重读取/数学工作/状态及实际PP通信；四个新profile的stage投影与原始评价值一致。五context×11batch最终策略复测完成：45合法实测，10整除非法，39ok/6OOM，36 overlapped显存可行。36个可行父版本配对均为策略选择收益，两个overlapped坐标提升范围 19.44618015608286%–21.579200605073325%；Original轻微回退，HBM增加，禁止按累计service宣称关键路径上界。证据 /workspace/artifacts/P35-fullcurve-comparison.csv、P35-matched-fullcurve-evidence.json。初始新分区对照、增长点和有限动作停止审计仍待完成；尚非最终验收，不把本条当全域最优或真实GPU加速。


### EXP-011 相邻分区反例：P36-P37-neighbor-screen-677dd13f (2026-11-05T10:21:59.581998+00:00)
同P34源码，P35 PP2[49,44]/EP4/ADP4/ATP1/DCP1 的8k B8/B128/B512及16k B128四代表点。P36[48,45]与P37[50,43]均通过原始权重/全局数学工作/状态hold/93层/端点静态审计，但实际全部回退：P36双坐标增量 [-17.808804531357524, -16.58103490612278]%，P37 [-2.048712061000635, -1.9242626438708332]%。新profile与原始结果保存于 /workspace/artifacts/evaluations/P36-P37-677dd13f-screen 和 dense_feedback/P36-P37-screen-fresh，比较证据 P36/P37-matched-screen-evidence.json。两试验均未保留；不能用局部service均衡代替端到端图依赖仿真，也不据四点断言所有未测负载无益。P35完整45合法/10非法曲线已实跑，INITIAL/P31补充对照与有限域停止证明仍待完成。


### EXP-002 组合验证登记：P38-grouping-times-mixed-KDA-f14e886c (2026-11-05T10:36:53.080274+00:00)
旧P28分组独立专家未通过旧父版本前沿保留，并不能直接排除其与P34新KDA head所有权/PP到达时序的组合。P38仅在原位hybrid.py迁移该分组，源指纹 f14e886ce08bd3f660a2bb30f780e9d25a7538bda9934023e76771a1b0ce0224；保留P34 677dd13f及P35配置。静态全模型父/候选账本精确核对dtype数学工作、权重ID/shape/dtype/read fraction及rank/HBM放置、预载/hold和通信；EP8全图736分组659456原始专家单元的896独立端口映射完整，89受保护测试PASS。四个低/中/高及16k代表点现正实跑，配置与证据见 /workspace/artifacts/P38-screen-cases.json、P38-sharding-manifests.json；尚无性能结论。成本不计launch节省，不减少输入/权重读取或隐藏buffer，不称真实GPU加速；正增量仍须完整曲线/回退后决定保留。


EXP-011 端点补充（PP-first-Send-endpoint-677dd13f，2026-11-05T10:38:31.116176+00:00）：8kB128，[49,44] stage1首个GPU操作为实际PP Send(layer49)，start3233.974422398ms/end3260.858223410ms；[48,45] 首Send提前至3226.910555507ms，最终GPU完成3260.856184512ms几乎相同，stage投影区间反而增大。收益/回退是现有overlapped公式按真实图端点和local/network算出的投影，不能解释为实机加速，也不能仅用权重service均衡归因。证据 /workspace/artifacts/PP-boundary-endpoint-diagnostic.json。


### EXP-002 组合实测结果：P38-no-positive-grouped-mixed-KDA-f14e886c (2026-11-05T10:43:37.772750+00:00)
P38将旧分组独立专家迁移到P34 mixed-KDA新逻辑分片，四个固定策略代表点（8kB8 ADP8/ATP1 PP1；8kB128 PP2[47,46]ATP4/DCP4；8kB512 PP1ATP8/DCP8；16kB128 PP2[49,44]ADP4/ATP1）均ok、contractPASS且overlapped显存可行。父版本双坐标变化范围 [-8.105653925838396e-08, -1.9497503611631828e-08]%，均为极小负值；HBM变化 [0.0004401307278190103, 0.006716604768630674]%。没有正增量，不作性能保留；P34源码/P35配置仍保留。精确dtype数学工作、原权重ID/read/放置/状态/通信账本一致，736组659456原始专家CTA及896独立端口完整，89受保护测试PASS。没有launch开销计费，不能把减少CPU图节点数当GPU投影收益。证据 /workspace/artifacts/P38-matched-screen-evidence.json、P38-group-ports-audit.json；P38源码归档candidates/P38，实际性能来自本轮，不复用旧P28百分比。仅失败假设筛选，未声称所有未测负载无益；INITIAL/P31对照及最终停止审计仍待完成。


EXP-002 supplementary boundary (P38-restricted-local-service-homogeneity-20261105): Four P38 fresh operator CSVs contain only default-stream local memory-dominated grouped expert operations; max compute/memory service ratio0.0173223. Exact896 equal-shape, equal-read-fraction independent units preserve every materialized input/output and original weight. Homogeneity max(896C,896M)=896max(C,M) proves zero intrinsic local-service saving for this no-reuse grouping; no launch term exists. This is not a global scheduling/overlapped bound: queue ordering, stage endpoints and output allocation/HBM can change. P38 remains reverted/no positive actual increment. Evidence /workspace/artifacts/P38-local-service-diagnostic.json; no new experience ID or performance claim.


EXP-002 common-input trial registration (P39-shared-hidden-five-projections-9d4fee00): Current KDA q/k/v/beta/gate GEMMs read one identical rank-local hidden version through Spawn aliases. P39 shares that hidden tile once while retaining every original weight/scale/read fraction, all five materialized outputs, mixed FP8/BF16 work, global norm, state stores/holds and communication. No launch or weight cache credit.24 core TP1/2/4/8×steps1/2×B1/8/128 exact ledger/port/static-service checks PASS; fullgraph original weight/read/placement, dtype work, state and communication equality and protected contract PASS;125 unchanged protected tests PASS. Four original P34 low/mid/high/context/PP fresh screens now running, no result yet. Evidence /workspace/artifacts/P39-hypothesis.json,P39-core-static-audit.json,P39-static-ledger-comparison.json. P34 retained archive; INITIAL controls1304unique completed. Positive sub5% requires full frozen replay before retention.


### EXP-002/011 supplementary evidence: P39-four-screen-positive-full-replay-regressions (2026-11-05T12:20:22.195747+00:00)
P39 9d4fee00 same-logical-layout common-hidden q/k/v/beta/gate bundle: four fresh same-strategy P34 pairs are positive +0.0766872704%/+0.1037691810%/+0.2521304752%/+0.3476457376%, all below 5%; not rejected for small increment. Operator CSVs confirm exact repeated hidden-read reduction with original weights/output/compute/network preserved; stage timing reconstruction matches evaluator 4/4. Actual frozen final replay is running, and low-B PP2/PP4 configurations already show overlapped regressions despite better Original latency and unchanged HBM. This invalidates universal-gain inference from shared-read cost reduction; gate waiting/queue effect remains a hypothesis, needs fresh negative profile after pool exit. P39 is trial, P34 retained fallback archive; no final acceptance or GPU acceleration claim. Evidence /workspace/artifacts/P39-feedback-checkpoint.json, P39-profile-feedback.json, P39-screen-selection.json and new final-replay-9d4fee00 full fingerprint directory. No new experience ID.


### EXP-002/011 actual full registered replay: P39-registered-1190-complete-9d4fee00 (2026-11-05T17:01:53.406179+00:00)
P39 same-layout shared-hidden bundle actually completed all1190legal cases across23strategies/fivecontexts/all11batches;75divisibilityinvalid.1043ok147OOM;957contractPASS/overlapped-feasible. All957 parent P34 feasible pairs preserve same logical layout: overlapped parent increment range −0.2410288240%..+0.4244604017%,147regressions including8k/16kB512 PP2[44,49]ATP4/DCP4 (−0.0722493583%/−0.0703181747%). Not rejected merely for sub5%; full curve was actually run. Using unchanged Pareto rule: INITIAL_B103/103 old frontier points retained with significant fixedworkload witnesses; P34_B67/67 retained but no significant new parent increment; fixed-strategy P34_A147/957 retention gaps. Thus universal A improvement is invalid even though B registered-domain frontier remains. These are registered-domain results, not final acceptance: P39 P35exact45/growth69 and finite-action bounds/combination checks pending; four new negative/control profiles running, gate-causality unproven. Evidence /workspace/artifacts/P39-registered-frontier-audit.json, baseline_comparison.csv, evaluations/final-replay-9d4fee00fe8d236979a088dd99d205c8dccbf3f4d6848bffae67db964040ac1f/registered_independent_verification.json. P39 remains trial, P34 archive intact; no new experience ID or realGPU claim.


### EXP-002/011 supplemental boundary: P39-complete1304-endpoint-falsification-20261105
P39 frozen9d4fee00 actual complete replay1304=1190 registered+45 precisePP+69 growth:1098ok206OOM1003overlapped-feasible. Same-source actual results only; no parent/exploration fill. Fixed-workload complete-domain INITIAL_B104/104 old frontier points retained with significant witnesses; P34_B72/72 retained without significant parent increment; P34_A147 fixed-strategy retention gaps. This is finite measured-domain evidence, not final acceptance or a new architecture gain. P39 remains trial and P34 fallback archive remains intact.
Fresh exact P34/P39 negative/control traces preserve original metrics, all diagnostics present. In1242 measured parent KDA groups gate already precedes recurrent: the proposed newly introduced gate-wait premise is FALSIFIED on these cases. Negative PP projected spans are arithmetically explained by first-stage endpoints advancing more than adjusted finish: stage1 deltas(span ms) +0.005326928 (B1PP4), +0.000728896 (B1PP2), +0.0297921405 (B512PP2). This reconstructs the existing ideal-overlap projection; it is not unique causal critical-path proof or real GPU execution. Gate-independent/queue variants remain untested, not globally excluded. Evidence:/workspace/artifacts/P39-negative-endpoint-comparison.json,P39-complete-frontier-audit.json,P39-negative-profile-audit.json,P34-negative-parent-profile-audit.json.
Eight missing legal INITIAL default-reference controls were actually supplemented, allOOM; compatible index now1312 unique, raw provenance retained. No OOM speedup percentages. P31 native KDA competitor domain coverage1304 is now running (17 compatible originals reused,1287 new required), not new optimization. Finite-action combinations/upper bounds and retention decision remain pending. No new experience ID.


### EXP-008/009 supplemental boundary: P31-native-KDA-counterpart-partial-20261105T2140
Historical native-KDA P31 competitor is being actually supplemented at fixed source86f4ad1c, one8workerpool;17compatible original rows reused with exact provenance, no parent metric fill. Current independently covered837/1304 cases only. P34 same-external feasiblepairs824,regressions0; P39regressions115. Both retain current measured P31 frontier, not yet all-domain proof. Remaining cases including growth/OOM boundaries remain pending. This is coverage/control evidence, not a new optimization or renewed credit for previous P34 gains.
Native P31 archived builder calls build_kda_tp(tp=T,steps=1),T=declaredATP; KDA ADP=declaredADP andDCP1, while MLA retains declaredATP/DCP. Old layer metadata lacking attention_tp/DCP may be augmented in reports only from this exact source/config evidence; do not infer solely fromCP/DP strings or modifyrawJSONL. KDA ownership changes in P34 iffdeclaredATP<EP; ATP=EP preserves logical layout (P39 additionally adds its common-hidden implementation). Keep this distinction in A/B attribution. Evidence:/workspace/artifacts/P31-complete-domain-sharding-manifest.json,P31-competitor-frontier-audit.json,evaluations/parent-supplement-86f4ad1ccdb690b8efce1a537178c83b44d0431fc4c76ad7f466ce85076c3867/independent_verification.json. No newexperienceID or finalacceptance.


### EXP-008/009 complete control evidence: P31-native-KDA-complete1304-20261105 (2026-11-05T23:35:07.172851+00:00)
Actual native-KDA P31 source86f4ad1c complete1304 domain:1287 new plus17 compatible originals,1081ok223OOM, no missing/errors; independent source/raw/unit/contract coverage PASS. P34 source677dd13f has989 feasible same-external pairs with no regressions, two-coordinate range0..64.6548956499%; P39 source9d4fee00 has989 pairs with117 regressions, range−0.2410288240..64.7811649949%. Both retain72 P31 fixed-workload old frontier points in this measured domain. These are completed control/coverage results, not new optimization credit, global-optimality proof or real GPU acceleration. KDA ownership changes only when declaredATP<EP; ATP=EP has equal logical layout, independently checked238 legal manifest entries (95 changed143 unchanged). Evidence:/workspace/artifacts/P31-competitor-frontier-audit.json, /workspace/artifacts/evaluations/parent-supplement-86f4ad1ccdb690b8efce1a537178c83b44d0431fc4c76ad7f466ce85076c3867/independent_verification.json, P34-P31-layout-attribution-independent-check.json. P40 partial q/k/v/beta bundle retaining standalone gate is now applied for static/regression/four-case verification; no P40 performance result yet. Finite-action/combinations/upper-bound audit and final retention remain pending. No new experience ID.


### EXP-002/011 partial-input bundle evidence: P40-partial-hidden-four-screen-12a96e29 (2026-11-05T23:47:32.484576+00:00)
P40 source12a96e29 keeps original standalone gate GEMM while q/k/v/beta share one identical hidden tile. ExactP39 parent same-layout four representative pairs (8kB1PP4ATP2DCP1;8kB128PP2[47,46]ATP1DCP1;8kB512PP2[44,49]ATP4DCP4;16kB512PP1ATP1DCP1) allok/contractPASS/overlappedfeasible, both-coordinate parent increments respectively+0.2479666569%,−0.0168953567%,+0.1616182155%,−0.0442710164%, HBMunchanged. Original reductions respectively−0.0017708066%,−0.0288567169%,0%,−0.0360427540%. Allbelow5% but positive is nonzero; no premature reversion.24core exact original weight/work/state/communication/port ledgers,fullgraph static/protectedcontract,and125protectedtests PASS. Actual CSVs/profile raw invariance and protected stage projection reconstruction4/4PASS; compared withP39 adds one hiddenread perKDA rank/layer, preserving weights/math/materializedoutputs/network. Aggregated read service is not a throughput/critical-path bound. New full actual1304 replay at samefingerprint is running in final-replay-12a96e29efbfbc5a2927c668e2bb2e29dc6231481c43fb9045032764045b6ab6;no exploration/parentfill. P40 notretained, P34fallbackarchiveintact. Evidence:/workspace/artifacts/P40-matched-screen-evidence.json,P40-profile-feedback.json,P40-stage-projection-diagnostic.json,P40-screen-selection.json. INITIAL cumulative comparisons remain separate inP40-screen-comparison.csv; no historicalpercentage recounted. Finite-action/combination stopping and final disposition pending; no newexperienceID or realGPU claim.


EXP-002/011 boundary (P40-low-batch-parent-frontier-gap-20261106, 2026-11-06T00:51:44.499167+00:00): ProtectedPareto applied only to ten fully completed P40 workloadgroups (B1/B2,fivecontexts) at actual168. All30INITIALoldfrontierpoints retained withsignificant fixedworkload witnesses; P34/P31each20retained withoutsignificantnewincrement; P39parent20/20strictweak-dominancegaps. Thus two positive partial-bundle representative increments do not imply parentfrontierretention. This partial-domain counterexample is recorded, not extrapolated to unmeasuredworkloads or used to stop/revert before required full1304 actualreplay. Evidence:/workspace/artifacts/P40-complete-workload-frontier-audit.json, analysis_tools/P40_complete_workload_frontiers.py. Current P40 fullreplay continues source12a96e29, nofinalretention. Sharedcardsareextended,nonewID.


EXP-002/003/004/008/009/011 provenance boundary (component-screen-raw-reaudit-20261106, 2026-11-06T01:27:16.171141+00:00): Read-only re-audit checked19 structural-candidate screen archives,92 actual cases, embedded records against exact raw paths/lines, protected workload identity, immutable INITIAL source and two-coordinate gain formulas; allPASS. Separate EXP002/003/004 historical minimal-trial audit checked14/6/6records. These checks validate provenance/arithmetic only; they do not exclude unmeasured configurations or combinations or replace final-source actual full replay. Evidence /workspace/artifacts/positive-component-screen-reaudit.json and history-EXP002-003-004-resume-reaudit.json. P40 12a96e29 actual replay remains ongoing, not retained; P31 full1304 competitor control is complete. No new performance or experienceID attributed; finite-action bounds/final retention pending.


EXP-008/009 credible combination pending (P41-native-expert-times-stagewideKDA-registration, 2026-11-06T02:01:15.035737+00:00): Earlier expert column-TP P21 positive screens used native KDA and earlier edge/dense layouts. They do not exclude original expert-index EP combined with later stage-wide KDA and current projection layout. Existing independent expert_tp=False/projection_tp=True constructor flags legally express this B strategy; P41 registers4 discriminating low/mid/high/context cases, with full slice/communication/cost audit REQUIRED before simulation. NoP41result/gain yet; waiting entire P40 frozen replay, no concurrentpool or sourcechange. Evidence /workspace/artifacts/P41-hypothesis.json andP41-screen-cases.json. This is pending verification, not a counterclaim to historicalP21results, no newexperienceID.


EXP-002/011 completed partial-input-bundle trial (P40-actual1304-complete-parent-regressions-20261106, 2026-11-06T05:33:03.645109+00:00): P40 frozen12a96e29 actually completed1304=1190registered+45exactPP+69growth;1098ok206OOM1003overlapped-feasible;85divisibilityinvalid separate, no errors/missing. Complete2608-row initial/parent raw pair CSV independently verified sources/layouts/workloads/model+precision+preset identity, units and formulas. Relative exact P39 same-layout parent1003eligible:653regressions329positive21equal; both-coordinate range−0.1060026157%..+0.2479666569%, no>=5%newincrement. Not rejected merely forsub5: full curves were actually run. INITIAL954eligible allpositive, cumulative0.0307530817%..183.3242469356%,861significant;40INITIAL-OOM to candidate-overlap-feasible capacitypoints have NOspeeduppercentage. Protected fixed-workload frontiers: INITIAL104/104retained with significant witnesses;P34/P31each72/72retained without new significance;P39parent63/72missing weak-dominance witnesses; Aparent653/1003same-strategy retention gaps. Thus cannot claim universal A gain or parent-frontier retention. P40 remains on-disk TRIAL, not finallyretained;P34fallback andP39parent archived.120-page fullcurves preserve regressions/OOM/infeasiblepoints. Evidence /workspace/artifacts/P40-complete-frontier-audit.json,P40-complete-pair-independent-verification.json,P40-complete-increment-summary.json. P41 native expert EP×stagewideKDA combination is in static cost/slice audit, no simulation result yet; finite-action stop proof/final disposition remain pending. No newexperienceID orrealGPU acceleration.

### EXP-008/009 combination counterexample: P41-nativeEP-stagewideKDA-four-pair-regressions-20261106 (2026-11-06T05:50:39.584035+00:00)
Existing expert_tp=False/projection_tp=True selects original contiguous expert-index EP with current stage-wide KDA, edge/dense/routed projections and qkvbeta input bundle. Four full graph audits PASS original weight-root/slice coverage, total reads and dtype work; unaffected placements/state/PP preserved; remote dispatch writes/combine reads charged. Five actual records (four candidates + one missing parent trace), workers8 sole pool, allok/PASS/overlappedfeasible. Four parent increments: 8kB8 -2.3202151572%, PP2[47,46]B128 -2.8447826129%, PP2[44,49]ATP4/DCP4 B512 -8.7406456491%,16kPP1B512 -17.6040407864%. Raw/profile invariance and allfour projected-stage reconstructionsPASS. Native EP routing network service rises at mid/high batch despite less replicated routing memory; system sums are not causal critical paths. Not selected; no new code gain, no all-domain bound. Evidence /workspace/artifacts/P41-screen-decision.json, P41-screen-comparison.csv, P41-profile-feedback.json. Initial cumulative pairings separately preserved; no historical percentage reused. Exporter emits one collective row per device: ExpertPartialReduce count=92*EP, corrected diagnostic assertion only; error archived. No new experience ID.

### EXP-001 whole-rank placement interface follow-up: P42-whole-rank-physical-rotation-legal-interface-pending-20261106 (2026-11-06T06:04:38.684479+00:00)
P42 registers layer-dependent whole logical-rank physical bijections inside each original PP stage; all global slices/weights/state ownership remain logical, actual physical-edge memory changes receive fullpayload Send copies. Existing Send lacks world metadata for the non-PP contract branch; a genuine local Send subclass supplies truthful world2 and singleinput/output port constraints with NO cost override and NO pp_send label disguise. Full unmodified hybrid contract/placement still apply. Initial Broadcast2 local unused output was rejected by graph.validate, not treated as mechanism failure. Initial unguarded defaultlayout regression106pass/19fail corrected by enabling only public projection_tp=True layout;125protectedtests nowPASS. Original allnode math/ports/weights/read fractions hashed before/after equality. Four inversephysical index/cost audits running (first PASS), actualperformance still PENDING. Evidence /workspace/artifacts/P42-hypothesis.json, P42-first-build-failure.json, P42-default-regression-fix.json, P42-protected-tests-v3.log and P42-cost-audit.log; fingerprinte1f9348f6334f745000f5d5c293e06c8c61061ad84aadefd19f187c4ab3d19b1. No gain or completed claim, no newexperienceID; historical API failures not global exclusion.

### EXP-001 physical-plan validation boundary: P42-Spawn-explicit-plan-overwrite-found-and-fixed-pending-20261106 (2026-11-06T06:22:13.840157+00:00)
P42e1f9348f fouractualscreens allparentregress(-5.1156%,-1.6878%,-4.1467%,-9.9077%), original125tests andinverseweight/math auditsPASS, but independentprofile countassert caughtactualSendcounts differingfromstatic: physical activation plan was order-dependent, so trial NOT DELIVERABLE and not a mechanism bound. Public Placement.set_kernel_device specialSpawn path overwrites its explicitports from currently assignedpredecessor; interleavedassignmentovergraph.kernels set is unsafe. Correct pattern: assign ALLdevices, reapply ALLexplicit tensor endpoints, assertactual==planned, then materializechangededges. TinypublicAPItest demonstratesoldordersHBM0vs1, correctedbothHBM1 plus genuineSendport/devicevalidationPASS. Evidence /workspace/artifacts/P42-physical-endpoint-instability.json, P42-endpoint-order-selfcheck.json, originaltrialarchive candidates/P42/revision3_e1f9348f. Newcorrectedfingerprint24741d6a713b2bf1c4f6e3e0877bd4df091ff18598ca582be86f1bdc69c0149e fourstatic audits/tests andfreshscreens PENDING; priorrawnotcurrentdata. No protectedAPI change, no weakenedassertion, no newexperienceID.


### EXP-001 physical placement actual evidence: P42-revision4-stable-endpoints-four-screen-full-replay-20261106 (2026-11-06T06:52:20.312480+00:00)
Corrected P42 source24741d6a713b2bf1c4f6e3e0877bd4df091ff18598ca582be86f1bdc69c0149e passes125 protected tests and four full inverse-physical weight/index/read/dtype-math/state audits. Fresh actual profiles match every planned Send ID, two endpoints and payload:184/56426496 bytes,182/893648896,182/3574595584,184/3611295744. All four protected projected-stage timing reconstructions PASS. Exact P40 parent overlapped increments:8kB128 PP2[47,46]ADP4 +0.4738318469%;8kB512 PP2[44,49]ATP4DCP4 -1.6580858425%;8kB8 PP1ADP8 -3.0315591232%;16kB512 PP1ADP8 -7.0986222504%. Positive sub5 is nonzero: independently frozen actual1304-case full replay is running, not retained, no final acceptance. The rejected e1f9348f unstable-endpoint trial is separately archived and cannot fill current results. INITIAL cumulative gains separately include inherited architectures;16kB512 INITIAL OOM has capacity evidence only. Evidence:/workspace/artifacts/P42-independent-pair-verification.json,P42-profile-feedback.json,P42-screen-selection.json, evaluations/final-replay-24741d6a713b2bf1c4f6e3e0877bd4df091ff18598ca582be86f1bdc69c0149e/. Logical identity preserved with authoritative serialized physical_override; whole-rank rotation adds real cross-layer transport and is not universally beneficial. No new experience ID, real GPU execution claim or stopping bound.


EXP-002/008/009 conditional-bound follow-up (P43-conditional-mandatory-expert-read-bound-remains-open-20261106, 2026-11-06T07:18:34.478803+00:00): Four actual P40 parent traces pass default-stream nonoverlap, exact expert loaded-read sums and E=L+N+idle>=L+N checks. Hence projected rank span E-min(L,N)>=L>=mandatory expert local HBM reads/8000GBps, and stage span is at least each rank projected span. For proposed homogeneous grouped-expert P43 with fixed PP and unchanged per-rank original expert reads (must be audited on its future graph), discarding every other cost gives only loose optimistic throughput headroom43.7231%,71.0027%,59.8342%,62.4684%; none excludes5% improvement. These are conditional upper bounds, not expected/achievable gains or a global stopping proof. P43 remains NOT IMPLEMENTED pending complete frozen P42 replay and retention decision; J=EP identity/control, global routing before filtering and full weight/state/communication audit still required. Evidence /workspace/artifacts/P43-mandatory-expert-read-bound.json and analysis_tools/P43_mandatory_expert_read_bound.py; no new experience ID.


EXP-001 actual partial replay boundary (P42-204case-partial-lowbatch-frontier-gap-20261106, 2026-11-06T07:48:07.798004+00:00): Corrected P42 whole-rank rotation source24741d6a has204 actual ok/PASS/overlapped-feasible cases independently paired to exact INITIAL/P40 (408rows). INITIAL204allpositive192significant are cumulative inherited gains. P40 fixedlogical parent:31positive161regressions12equal, no>=5%newincrement; positive sub5 remains nonzero and full1304 actualreplay continues. Only10 complete workloadgroups(B1/B2,5contexts) are frontier-eligible: INITIAL30/30 oldpoints retainedsignificant; P40/P34/P31each20oldpoints lackweak-dominancewitness. B4 mainstrategies8k/16kcomplete does NOT complete thoseworkloads because preciseP35PP partition runsinlaterphase. No earlyreversion or all-domain exclusion. Exact EP1 no-rotation controls11earlycases matchP40metrics; all239serialized physicalbijections/logicalsignatures and12archivefilehashes PASS. Evidence /workspace/artifacts/P42-current-replay-checkpoint.md,P42-partial-pair-independent-verification.json,P42-complete-workload-frontier-audit.json. P42notretained; P43actuallegaltrial/finiteboundsstillpending; no newexperienceID orrealGPUclaim.


EXP-001 partial replay update (P42-439case-partial-paired-update-20261106, 2026-11-06T09:14:57.031664+00:00): P42 revision4 source24741d6a has439 independently raw-paired actual cases, all ok/contract PASS/overlapped feasible. Parent P40:112 positive,305 regressions,22 equal,none>=5%; INITIAL439 positive,417 significant cumulative inherited gains. Only10 complete workload groups are eligible for frontier conclusions: INITIAL30/30 retained; P40/P34/P31 each20 missing weak-dominance witnesses. Later precise PP cases remain pending, so main-strategy completion does not establish workload completion.22 EP1 controls exactly match parent metrics;1/4 screened points reproduced in independent final replay. Full1304 replay continues with frozen source, no early retention/reversion or stopping proof. Evidence /workspace/artifacts/P42-partial-pair-independent-verification.json and P42-current-replay-checkpoint.md. No new experience ID.


EXP-001 partial paired checkpoint (P42-500case-partial-paired-checkpoint-20261106, 2026-11-06T09:33:20.072041+00:00): P42 revision4 source24741d6a has 500 independently raw-paired actual cases. P40 parent: 145 positive, 330 regressions, 25 equal, 0 significant. INITIAL: 500 positive, 475 significant cumulative inherited gains. Complete-workload frontier coverage is separately audited; main registered strategy completion does not complete later precise PP/growth cases. Full1304 actual replay continues frozen; P42 is not retained and no early stopping bound is claimed. Evidence /workspace/artifacts/P42-current-replay-checkpoint.md and P42-partial-pair-independent-verification.json. No new experience ID.


### EXP-005 supplemental evidence: stage5-20261109-independent-boundary-screen
Independent current graph profile found rank0 embedding/logits 0.293603/0.293644ms at8kB1 before library review. EP-wide column slicing (not historical ATP-wide for all layouts) actual B1/B128 ATP8DCP1PP1 gives [{'batch': 1, 'status': 'ok', 'initial_user': 218.52165279640755, 'candidate_user': 244.9596159690041, 'gain_pct': 12.098555376216336}, {'batch': 128, 'status': 'ok', 'initial_user': 30.35067353963095, 'candidate_user': 30.525015925629248, 'gain_pct': 0.5744267446672779}, {'batch': 512, 'status': 'oom', 'initial_user': None, 'candidate_user': None, 'gain_pct': None}]. ContractPASS on feasible points;B512 actualOOM, noOOMpercentage. Initial-source frozen small8layer PP timing assertion passes initial but fails unconditional newarchitecture; preserving opt-in initial default and adding explicit candidate flags is in progress. This is screen/checkpoint evidence, not final retention or stopping proof. EXP002/003/004 and combinations remain pending. Evidence: /workspace/artifacts/independent_stage_best.json, evaluations/IND-002-fix-screen/raw_results.jsonl; initial snapshot preserved. No new experience ID.


### EXP-001/002 supplemental evidence: stage5-20261109-IND001-placement-and-EXP002-screen
Current isolated initial graph ATP8/DCP1/PP1 8k: moving entire embedding to rank1 and output head to rank2, with explicit charged Broadcast2 boundary materialization, gave -0.4783727139% at B1 and -1.0204629911% at B128; B512 actual OOM both sides. Archived/reverted IND-001d, not retained. Concat cross-HBM alias and Send.world interface failures are implementation boundaries, not global placement exclusions. Separate historical local-fusion migration (explicit opt-in fusion constructor) has +0.0179100948%/+0.3012520429% on B1/B128, B512 OOM; positive sub5 increments remain trials requiring full replay. Exact full B1 weight/read/dtype-math/communication/state/default-stream ledger PASS and 47 default-path protected tests PASS. EXP003/004 and all-domain stopping remain pending. Evidence: /workspace/artifacts/independent_stage_best.json, analysis/fusion-B1-static-audit.json, evaluations/exp002-local-fusion/raw_results.jsonl. No new experience ID or real GPU claim. Initial-source restoration was delayed by an OOM placeholder CSV parsing error; corrected before history simulations; incomplete persisted IND001 weight audit is disclosed.


### EXP-002/003/004/005 supplemental evidence: stage5-20261109-fusion-and-EP-boundary-pairs
Current new isolated run: original source snapshot retained; independent physical boundary move regressed and was reverted. EXP003 DCP local fusion over branch/local-fusion parent: six8k/16k B8/B128/B512 pairs +0.2320..2.1153%; EXP004 norm/up/branch/residual tile fusion adds +0.0996..2.3661%. EP-wide boundary columns (not ATP-wide) add +4.2906807885/+0.6554495599/+0.2623120612% at8k B8/B128/B512. Original weights/root-slice coverage, complete mixed dtype math, state/streams, all old collectives plus exactly two Broadcast/two Gather checked at full B128; PP2 no-edge full ledger also PASS. Positive sub5 increments are nonzero, full frozen replay/retention pending. 35 genuinely missing initial controls actually supplemented (27ok8OOM);382 compatible historical records reused after exact metric-prefix/helpers AST and all model/runtime/preset hash audit. Active initial restoration has byte-exact five model files; candidate archived separately. Evidence:/workspace/artifacts/initial_supplement_identity.json, analysis/edge-B128-static-audit.json, analysis/EXP003-paired-feedback.json, analysis/EXP004-paired-feedback.json, analysis/EXP005-paired-feedback.json andbaseline_comparison.csv. Fresh KeepAlive-safe profiles worked and consumed details were cleaned with hashes/index. ExactPP, further layout screens, finite-action bounds and final acceptance pending. No new experienceID or realGPU claim.
