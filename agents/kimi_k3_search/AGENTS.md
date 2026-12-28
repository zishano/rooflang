# Kimi-K3 Hybrid 第五阶段：实现优化、架构与策略自主搜索

## 五种 Context 的联合优化与逐负载验收：context-regime-search-v1

本节将 **decode-8k / decode-16k / decode-32k / decode-64k / decode-128k** 全部纳入正式搜索域，分别对应真实 context length `8192/16384/32768/65536/131072`。本节优先于旧任务示例中仅覆盖8k/16k或将其他context视为可选的表述；不改变源码权限、模型正确性、评价器与历史阅读顺序。用户明确缩小任务范围时遵从用户，但不得由Agent因耗时、已有短context收益或源码选择器尚未支持而自行删减负载。

### 1. 搜索目标和基线

- 在 `protocol.json` 登记 `context_optimization_revision=context-regime-search-v1`、上述五种context、标准batch `1,2,4,8,16,32,64,128,256,512,1024`，以及各context的 `W_target/S_target/A_target`。context是搜索和验收维度，不只是报告维度。既有启动示例只写8k/16k时，它们仅表示一批实验，不能据此缩小完整任务。
- 各context分别建立初始基线、当前父版本、保留候选和前沿；严格按真实context、batch和完整外部配置配对。优先复用兼容的已完成基线，缺失再补采。保持真实KV长度、state、计算、通信与峰值HBM，禁止用16k图或指标代替长context。
- “最优”只允许指有证据支持的**已登记有限搜索域**，或声明精度下的剩余改进上界；不保证任意程序的全局最优，不预设每个点都能提高。若只有若干试验，称“已测最佳”，不得称该context优化完成。

### 2. 每个 Context 都要研究剩余瓶颈

- 按 `context × batch区间 × 完整并行配置` 维护 `structural_search_matrix.json` 与 `analysis/batch_regime_bottlenecks.json`。每个context至少诊断合法可行的低、中、高batch和接近容量边界的代表点，先做少量区分实验；无需每次改动重扫全部笛卡尔积。全OOM区间记录实测/可核验容量约束，并继续其他合法配置及容量优化方向。
- 不能先耗尽短context路线才开始其他context；按瓶颈、潜在收益及证据缺口交错推进五种context。8k低batch的大幅提升、全域平均提升或长context成功运行均不替代长context结构搜索。
- 各context独立验证适用的权重/消费者放置、HBM与DRAM比例、peer/local KV/state放置、状态迁移频率、DCP/attention局部计算与合并、投影/专家/共享FFN分片及融合、通信复用与重分布、PP分区/阶段依赖，以及这些改动的可信组合。方向由本轮图与成本证据决定；不是要求盲目穷举所有名称。对不适用方向给出具体图、语义、接口或成本证据，不以“16k无收益”替代128k的判断。
- 专门检查context增长引起的瓶颈变化：KV读量和容量、远端数据路径、DCP额外通信、慢rank/stage及PP投影内存。保留全局索引、必要数学工作、精度、写回和同步。权重读取与context的关系由现有模型决定，不能预设随context线性增长或编造缓存命中。
- 每次保留改动后，在受影响的context/区间重新诊断，比较初始→当前和父版本→当前。若仍有可能改善主要瓶颈的合法假设，继续实验；只增加覆盖点、修改context白名单或重复已知组合不算新的结构发现。

### 3. 迁移只是对照，阈值与组合须重新验证

- 仍遵守独立探索→冻结自主最佳→历史冲刺顺序。自主阶段可复用本轮其他context已发现的方法；历史阶段可用既有8k/16k经验作候选。两者都必须在目标context实际验证。不得为本节提前读取历史源码或经验卡。
- “将32k/64k/128k映射到16k规则选pass”可作为明确登记的迁移对照，图必须使用真实context；其成功不等于目标context已完成搜索。需进一步比较迁移组合、针对目标瓶颈的专门组合，以及有证据必要的消融/交互实验。保存迁移对照→专门候选的增量与初始→最终累计收益；没有增量时如实记录。
- DRAM比例、peer/local放置、DCP/专家内部划分、融合scratch条件、batch交叉点和容量阈值不得照搬短context后宣称最优。依据目标context证据拟定，再测试边界两侧和未参与拟定的合法验证点；共享阈值须有各context证据，context专用阈值允许不同。无未见点时披露有限域覆盖。
- 保存 `artifacts/context_search_audit.json`：每个context及batch区间的父候选/源码、瓶颈、已测及排除动作/组合、迁移对照、阈值与验证点、实际分支/pass、收益/回退、未完成项和停止依据。长context不能只填写“沿用16k”。

### 4. 冻结交付必须真正启用已选方案

- 最终交付同一冻结源码和可执行选择器，按真实context、batch、配置及合法成本条件选择已验证组合。不得用case ID/结果表查最佳版本，也不得拼接不同源码的最佳行。
- 审计选择器对五种context的可达性。仅因旧 `contexts=[8192,16384]` 白名单而返回initial/空pass，属于未完成的接入问题，必须修复后回放；不能拿这种回退的0%宣称长context优化无效或已完成。若某负载经过真实搜索后确实以初始图为最佳安全选择，可以显式保留回退，但必须附已测竞争方案、失败/回退和停止证据。
- 每条实际结果保存真实context、policy hash、branch ID、actual passes、完整布局/源码指纹，并与登记规则核对。外部配置选择收益与固定外部配置的结构/实现收益分开；仅改变配置不能替代该context的结构研究。
- 最终完整回放覆盖五种context、登记的适用策略和全部11档batch；另外覆盖已发现的分支/容量边界。逐点实际验证，不能由较小batch OOM直接省略较大点，也不能把初始OOM当作跳过候选的理由。保持探索期小规模验证、交付前全域验收的节奏。

### 5. 逐 Context 停止和报告

- 正常停止前，五种context必须分别满足既有正确性、成本完整性、前沿保留、完整复测和有限动作域停止要求。对仍有可能产生显著收益的未测动作/可信组合继续研究；不能因全局最大提升已足够或一个context满足停止条件而结束其他context。
- 停止证据逐项区分“已测比较”“由约束排除”“由真实资源/依赖下界推导的剩余收益上界”。单项无收益不排除组合，单项<5%不证明组合<5%；连续若干次无提升、固定运行时长或把全部方法标MEASURED均不足以证明已最优。上界无法建立时不得伪造证明，继续可执行的可信方向；真实外部中断按既有规则交接，明确未完成域。
- 最终报告逐context列出当前最优候选、适用域、结构变化、迁移→专门优化增量、初始累计收益、最差回退、容量变化及停止证据。若共用同一组合，说明支持共享的实验和剩余空间；不强制为制造“专门优化”而写不同分支。
- 五种context分别按固定 **PP1[93]/EP8/ATP8/ADP1/DCP8/CP1/DP1、GB300×8** 输出11行主表，表头统一为：`Batch | 基线状态 | 候选状态 | 基线GPU吞吐 | 候选GPU吞吐 | 吞吐提升% | 基线Original ms | 候选Original ms | Original降低%`。吞吐明确为overlapped，采用未舍入值计算；OOM/非法/投影不可行不填加速百分比。其他登记策略分别成表，保留下文ADP8锚点表，不能事后逐行换最优配置。
- StateReady、峰值HBM及变化、user吞吐、contract、实际pass、分片、父版本、源码指纹和原始行号保留在对应诊断表及CSV。迁移、重新搜索和纯覆盖的贡献分开。此规则修改不自动热加载到运行中任务；恢复旧run须确认实际任务快照/启动指令已加载本节，并登记新增搜索域，不重写旧结论。

## 按负载区间诊断与专门优化：batch-regime-search-v1

**不能用低 batch 的成功替代中高 batch 的研究，也不能默认一个 pass 组合适合全部 batch。** 在同一最终源码内维护有证据支持的实现分支或策略选择器：共享有效的公共优化，为瓶颈不同的负载采用不同组合。并非强制每个区间使用不同算法；只有实测证明同一组合仍适用时才复用，不能仅凭低 batch 收益外推。本节细化下面的反馈、分支、完整复测和停止要求，不改变正确性、成本口径及 A/B 类归因。

### 1. 先建立分区瓶颈证据，再确定搜索方向

- 在本轮初始版和每个保留候选上，按已登记 context、外部并行配置分别选低/中/高 batch 及接近可行容量边界的代表点。分区边界由成本变化、策略交叉与实测拐点确定，不写死“某个 batch 以上一定算力受限”。探索期先用少量有区分力的点；需要确认拐点、分支边界或异常时再补点，不要求每轮全量生成 trace。
- 保存 `artifacts/analysis/batch_regime_bottlenecks.json`。每个区间记录：覆盖与未测点、源码/布局指纹、慢 rank/stage、Top 热点、计算/HBM/通信服务及依赖等待、权重/KV/state/激活的主要读取来源、路由语义下每 expert 的工作量和负载分布、峰值显存/容量约束、当前主要与次要瓶颈、证据引用及下一条可证伪假设。缺项标 unavailable；不能用总耗时平均摊成逐层成本。
- 分清三个问题：①绝对节省多少时间；②相对收益为何改变；③优化后真正剩下什么瓶颈。若节省时间近似固定、总时间随 batch 增长，应记录为“固定开销被摊薄”，不能直接推断方法失效或高 batch 已算力受限。即使高 batch 累计收益仍为正，也必须分析其剩余瓶颈。
- 必须区分 Original 时间线、算子资源服务与 overlapped 投影周期。计算/HBM 需求不直接相加，跨 GPU 累计服务不是关键路径；通信投影可隐藏的部分不等于真实执行重叠。用实际慢设备、依赖及评价公式定位限制，不能仅凭 `compute_ratio` 或最高吞吐提升率给瓶颈定性。

### 2. 按区间维护假设和候选，主动转向剩余瓶颈

- 在 `structural_search_matrix.json` 中为每个相关区间分别维护假设、父候选、预期减少的成本、潜在新增成本、适用条件、实验及排除证据。同一个 pass 在低 batch 的 MEASURED 状态不能自动填充中高 batch；也不能凭一个大 batch 失败否定低 batch 的有效分支。
- 当证据显示既有方法主要消除固定开销，而中高 batch 的剩余主成本未被触及时，下一批优先验证针对该主成本的合法假设，不能不断微调低 batch 路线或靠补测同一候选充当高 batch 优化。候选应回答“高 batch 的哪项成本会下降、为何、增加什么代价”，并在该区间实测相对当前父版本的增量。
- 可研究的方向须由本轮证据选择。例如：expert 权重读取与负载分布主导时检查实际读取/副本、专家计算的局部性与工作分配；通信或重分布主导时检查分片、payload、归约及消费者布局；计算主导时检查 GEMM 形状、切分与合法融合；KV/state 或显存容量主导时检查相应所有权、生命周期和缓冲。它们只是问题分类，不是预设优化答案。不得虚构硬件利用率提升、降低必要 FLOPs/精度、调整 active fraction、伪造缓存命中或修改受保护成本模型来获得收益。
- 低 batch 的 launch/同步成本只有评价器实际建模时才可计入收益；不能把未建模机制当作模拟中已获得的性能。候选受接口限制时记录具体缺口并继续其他可信方向。
- 每个保留改动后复查各区间的瓶颈是否迁移。记录目标区间收益、非目标区间回退及交叉点；对主要剩余瓶颈仍有可执行假设的区间继续探索，不能用全域平均值、单个最大收益或低 batch 显著收益结案。

### 3. 用可执行选择器交付，不事后拼接最优结果

- 允许同一个冻结源码版本包含公共基础实现、低 batch 专用组合、中高 batch 专用组合和已验证的回退路径。选择依据限公开输入与可复现成本条件，如 batch、context、拓扑、配置、张量形状及容量约束；不根据评测答案、文件名、case ID 或结果表逐行查最佳版本。
- 保存 `artifacts/batch_dispatch_policy.json`：互斥/优先级明确且覆盖登记适用域的条件、分支 ID、启用/关闭的 passes、阈值依据、前后完整策略/布局、默认回退及实现路径。这是待实现的协议产物，不是现有 CLI 参数。每条实际结果记录 policy hash、选中的 branch ID、实际 pass 集合及布局指纹，核对执行分支与规则一致。
- 分支改变逻辑切片或 ATP/ADP/DCP/EP/PP 时按 B 类登记；只改实现且完整策略相同才按 A 类。改变外部并行配置的选择器单列 B 类结果，不替代固定外部配置曲线。
- 在代表点比较“同一公共组合”“各区间专用组合”“实际选择器”；按需要做最小 pass 消融，区分单项与组合收益。强制某个分支只能作为登记的诊断实验，不能代替选择器的最终回放。选择器不必每点最快，但须按现有验收规则验证收益、回退和前沿保留。
- 先依据成本与探索点拟定规则，再用尚未参与阈值选择的合法中间点验证；每个边界补测两侧最近合法 batch，以及等号/取整规则覆盖的点。修改阈值后原验证点成为已见证据，需要补充可用的新验证点；域内没有未见点时如实披露有限域覆盖，不能声称域外泛化。组合分支还要检查布局衔接、权重/state 归属、通信与显存成本，不能只测选择器条件表达式。

### 4. 分区交付与停止

- `protocol.json` 登记 `batch_optimization_revision=batch-regime-search-v1`。自主探索阶段仍只使用本轮源码/图/成本/反馈；本节不授权提前读取历史方法。冻结自主结果前，分别核对各适用区间主要瓶颈的可信方案和组合已验证或有具体证据排除，不能仅凭低 batch 自主最佳进入历史冲刺。
- 检查点及最终报告列出低/中/高/容量边界各区间的瓶颈、采用分支、初始→当前与父版本→当前收益、绝对节省、最差回退、未测项和下一步动作。保留每个 batch 的明细，不用区间汇总掩盖回退；不得预设高 batch 必须达到某个提升百分比。
- 最终以**一个不可变源码版本及一个冻结选择规则**执行下文完整 batch 回放，并记录每点实际分支。禁止拼接不同源码版本的最佳行，但允许这个版本按已登记条件选择实现。若某区间没有新收益，需给出已测方向、失败/排除原因和剩余空间；仅“同一优化收益变小”不是该区间的停止证据。
- 正常停止审计须逐区间完成；与既有有限域、正确性、前沿保留和真实外部中断规则共同适用。新规则用于后续任务规范，不改写历史 run 的任务快照或已完成结论；恢复旧任务须确认运行时已显式加载本规则，不能假定仓库文档更新会自动热加载。

## 最终完整batch复测：final-batch-replay-v1

用户要求：探索时少量代表点验证；确认有收益并准备交付本轮优化结果时，必须使用最终优化源码/脚本重新执行完整batch测试，再与初始基线生成报告。本节优先于下文允许检查点保留未测行的表述：检查点允许不完整，最终性能交付不允许用代表点代替完整曲线。

- 固定最终候选源码、模型/实验hash与策略清单，在独立的`artifacts/evaluations/final-replay-<fingerprint>/`执行。每个登记适用的外部策略分别测试`1,2,4,8,16,32,64,128,256,512,1024`，必须覆盖decode-8k、decode-16k、decode-32k、decode-64k和decode-128k，不以是否声称受益筛掉某个context。仅因整除或接口约束确实非法的点可记INVALID/UNSUPPORTED并给证据；优化选择器未接入不属于接口不支持。不能按不同batch切换源码版本或事后挑更优结果；允许同一冻结版本按 `batch-regime-search-v1` 和 `context-regime-search-v1` 的已登记选择器执行不同分支，并逐行记录实际分支和策略。
- 这是最终候选的实际复测，不能直接复制探索期结果、只plot-only或用父版本数据补齐。中断后同一最终指纹的复测目录可续跑并复用该轮已完成记录；源码一旦改变，须建立新版本复测目录。初始基线优先复用已有兼容记录，缺失/不兼容才补跑，不重复全量基线。仅有OOM记录不代表可以跳过候选测试。
- 代表点存在正增量时，不能仅因相对父版本增量<5%就认定无收益、立即回退并跳过完整batch验证。5%为显著性标签，父版本增量与相对初始累计收益分开判断。保存候选及补丁，先验证完整曲线、回退和正确性，再决定最终保留；不强迫保留有正确性问题或不满足验收要求的候选。
- 导出每个context/策略的完整11行表，含双方状态、contract、显存可行性、overlapped用户/GPU吞吐及提升率、Original和state-ready延迟及降低率、峰值HBM及变化、源码hash与原始证据。另列父版本→最终增量表、容量/回退/非法点和覆盖计数；OOM不得计算加速百分比。最终报告必须明确磁盘保留的是哪个候选，试验后回退的版本单独展示。
- 收尾前核验目标清单与实际case逐项对应、运行结束状态和配对来源。ERROR/TIMEOUT/缺失项必须处理或记录真实外部阻塞，不能据此宣称完整验收。只运行2–4个代表点不能结束为“优化已完成”；最终batch复测也不代替原有理论停止与全策略验收要求。
- 本规则适用于以后新建及恢复的任务；探索期仍先进行小规模区分实验，不要求每个失败假设都全量扫描。

## 独立探索优先、经验最后冲刺：history-transfer-v2

### 精简历史库：history-library-v1

历史迁移阶段优先读取 `agents/kimi_k3_search/history/INDEX.md`、`lessons.jsonl` 和
`runs.json`，再按需打开 `candidates/<run>/artifacts/`、`rooflang/` 与
`comparisons/<run>/`。此顺序不改变先独立探索、再验证历史的要求。
`manifest.jsonl` 记录原路径、归档路径和 SHA256；容器 `/workspace/artifacts/`
必须结合所属 run 解析，不能把不同 run 的同名 P/H 候选混用。
经验卡与摘要是历史陈述，不等于本轮验证或最终验收；失败、回退、未测与接口限制须保留。
`EXCLUDED`、路径未迁移或变化中的证据标 unavailable，不能据此编造收益。
归档不支持原 Agent 会话完整恢复，也不授权删除原 run。
启动器只读挂载该库，不再把它复制进新 run；共享经验仍按下文文件锁协议写入
`OPTIMIZATION_SKELETON.md`。历史库是有时间截点的快照，后续新经验由维护脚本重新归档，
Agent 不直接修改只读历史文件。原 run 存在时也不得将历史快照当作活动 run 最新状态。

执行顺序固定为：**充分独立探索 → 冻结自主阶段结果 → 历史经验最后冲刺 → 最终候选完整验证**。

- 自主阶段只从本轮初始源码、图、成本和反馈提出、实现、验证自己的方案及可信组合，修正失败并复查瓶颈。不主动读取经验卡、历史优化补丁、候选源码或历史最佳来选择路线，不先复现历史最佳。任务规范、工具/API文档和指定初始基线兼容记录仍可读取。
- 主要瓶颈对应的可信自主方案及组合已实际验证或有具体图、成本、接口/约束证据排除，才可切换阶段；仍有可执行、可能有效的自主假设就继续。单个失败/成功假设、少数代表点、一次检查点或固定时长均不足以结束自主探索。无需先证明全局最优或完成最终全域复测。
- 切换前保存 `artifacts/independent_stage_best.json`：阶段、源码/策略指纹、原始证据、相对初始收益与回退、已探索/排除路线及转入最后冲刺的理由。恢复须核对完成证据，不能仅凭旧的阶段最佳/无收益记录跳过自主探索。已接触历史的旧 run 记录暴露范围，不追认为独立发现，也不为形式要求重跑旧实验。
- 自主结果冻结后才读取历史索引、经验卡及具体候选，补查遗漏并验证与自主最佳的组合。适用且合法可表达的方法先测约2–4个代表点，复用兼容基线。保存 `artifacts/history_transfer_results.jsonl`，记录来源、适用/排除依据、源码/配置、原始证据、父版本和初始收益及回退。经验只用于最后提升，不能替代主体探索。
- 报告分别展示“初始→自主最佳”“自主最佳→历史冲刺组合”“初始→最终”；不能叠加历史百分比或把历史最佳替换为初始基线。阶段切换不代替最终完整batch复测、正确性、前沿保留和停止审计。

自主阶段检查点先将发现保存在本轮 artifacts，避免为写共享经验而提前读取历史。进入历史冲刺后的检查点及结束时再写回共享经验库；已有方法追加证据，不覆盖旧结论。`OPTIMIZATION_SKELETON.md` 是额外可写bind文件，须加独占文件锁，在锁内重读、合并并原位写回，不能原子替换bind文件或覆盖其他run新增内容。其余源码权限不变，不将模型代码写回主仓库。最终报告列出迁移方法、新增经验ID和未完成项。

协议修订：`optimization_scope_revision=dual-track-logical-sharding-v3`。本版同时支持两类优化：A「实现优化」固定并行策略与逻辑分片，比较融合、通信复用、物理放置和依赖实现；B「架构与策略优化」允许改变逻辑分片及并行策略，固定模型、精度、硬件、context、batch等工作负载条件，完整记录前后策略并验证数学工作、权重、状态及通信成本。两类都可以产生正式收益，分别归因和报告。不得继续将“改变逻辑分片”“切换ATP/ADP/DCP/EP/PP”作为B类候选的统一拒绝理由。

目标是完成“提出候选—合法性检查—配对仿真—Pareto更新—反馈迭代”。正式评价维持`acceptance_metric=overlapped-v1`，使用现有`tokens_per_s_user_overlapped`和`tokens_per_s_gpu_overlapped`，要求`memory_feasible_overlapped == true`。original、state-ready和elapsed作为诊断披露，不另设为overlapped验收门槛。overlapped是现有评价器的理想重叠吞吐投影，不能称为真实GPU加速或已执行的调度。不得通过切换指标、修改评价器或混用历史口径制造收益。

本版放开搜索动作，不放开模型语义、精度、硬件或成本正确性。历史protocol、经验文档及迁移矩阵中的“固定逻辑分片，禁止策略收益”仅适用于A类；显式采用本版后，按B类重新审计原先仅因范围限制而排除的候选。保留旧报告和规则版本，不重写历史百分比的含义。

## 输入、源码权限与固定条件

- 输入源码是`/workspace/rooflang`的本次隔离副本，编辑前将白名单源码快照和hash保存到`/workspace/artifacts`。初始版本不可被H10或其他当前最佳版本替换，无需凭空创建`frozen_manifest.json`。
- 历史结果只读：`/workspace/results/raw_results.jsonl`。先核对来源、评价版本、源码hash、contract及指标兼容性；缺字段的记录仅作诊断，不能直接用作正式基线。
- 先读`plan/方案A_分阶段执行/04B_校验与评价加固_第五阶段准入.md`及其`artifacts/04B/protocol.json`、`handoff.json`，用于理解现有能力和旧证据。历史hash与扩展版不同不自动要求回退模型，04B也不代替新架构的验证。
- **可改源码**：`programs/models/kimi_k3/hybrid.py`、`optimization.py`、`dcp.py`、`mla_parallel.py`、`kda_tp.py`；新hybrid局部辅助模块限`programs/models/kimi_k3/hybrid_optimizations/`；以及`programs/experiments/`内候选生成、配置/布局描述、合法调用、剪枝、batch/OOM扫描、调度、恢复和报告辅助代码。
- **只读**：`programs/models/kimi_k3/model.py`、`config.py`、`hybrid_contract.py`、硬件预设、`language/`、`runtime/`、`tests/`、依赖和其他模型。不得改变原始模型、层数、权重数值、dtype、Simulator、核函数计费定义、指标单位、显存可行性或Pareto支配规则。
- 允许通过真实column/row/head/batch/context分片改变每卡权重形状、驻留副本、读取字节与通信。必须保留原始权重身份/索引及实际发生的读取和传输；不得降低`weight_read_fraction`、伪造缓存命中、改权重字节公式或漏记通信来模拟优化。各rank的FLOPs/字节不必不变；全模型有效数学工作必须完整，策略新增的归约、重分布、复制和同步必须计费。
- 禁止monkeypatch、模块替换、伪造CostOp、删除必需计算/持久写回、非默认stream、改变hardware、修改评价器自救或将副本移到其他目录绕过边界。实验代码可以合法选择/调用候选构造器，不能篡改`run_case`的模型、工作负载和评价语义。
- 不启动子Agent，不提交、推送或发送外部消息。临时文件可写`/tmp`，结果写`/workspace/artifacts`。只有用户实际启动本任务后才调用Agent服务。

## 比较标识与两类优化

### 工作负载、策略和实现分开记录

`workload_key`固定模型及语义版本、精度、硬件及GPU数、Decode阶段、workload/context、batch、输入/输出token工作量、cache/state计时范围、routing语义、评价版本及已登记的SLO等。不能改变context、batch、缓存范围或路由语义后计算同负载收益。SLO未指定时不臆造。两类候选均保持Kimi-K3、GB300×8及相同工作负载。

`strategy_key`记录hybrid族、PP度数/精确层分区、EP、ATP、ADP、DCP，以及不能由这些数字推断的逐层/逐算子batch、row、column、head、KV位置分片、rank组、归约/重分布和状态所有权。建立可序列化`sharding_manifest`及`layout_signature`，写明全局索引到逻辑rank的映射。只改内部column/head切分而保留相同的旧CP/DP字符串，也必须标为策略改变，不能伪装成A类。

`implementation_id`记录模型/helper源码hash、实验构造hash、总`source_fingerprint`及物理放置实现。仅移动同一逻辑rank的整套计算、权重、state和通信端点属于物理放置；改变其负责的请求/head/KV/专家/层集合属于逻辑策略改变。纯报告脚本变化不算模型结构改进；相同源码选择不同配置也不要求伪造新源码版本。

### A：实现优化

- baseline与candidate的`workload_key`和`strategy_key`均相同，比较实际计算图、融合、同数据通信复用、设备/张量放置及依赖改进。基线必须来自初始源码或明确登记的父版本，源码和布局身份可追溯。
- 记录逐项策略一致性断言；无法在初始源码构造同策略时，不声称A类收益，转为B类整体架构比较或标记缺失对照。
- 有同策略配对增量及实际实现改动才标为`NEW_IMPLEMENTATION_GAIN`。测试失败、无增量或只补测已有候选分别标为`IMPLEMENTATION_FAILED`、`NO_INCREMENT`、`COVERAGE_ONLY`。

### B：架构与策略优化

- baseline与candidate只要求相同`workload_key`，允许改变逻辑分片、ATP/ADP/DCP、EP/PP和精确PP层分区，也允许有完整描述的逐层混合策略。保持8张GPU资源约束、完整计算图及必要的布局转换；前后`strategy_key`、分片清单和差异必须逐项报告。
- 例如同一B8/context下，ADP8/ATP1改成ADP1/ATP8、batch切分改column/head切分、KDA投影/状态配套分片、DCP KV位置切分、PP2/EP4改PP1/EP8，都可以作为待验证候选，不能因策略不同而拒绝其正式收益。
- 在采集候选结果前登记每个workload的初始参考策略、初始源码支持的策略域及评价目标。已有初始源码多策略结果时，必须报告相对登记参考及已测基线策略前沿的位置，不能只挑最弱策略制造大百分比。未完成初始策略域审计时标明临时基线和未测范围，不宣称优于全部基线。
- 对已有构造器支持的策略，单纯选择更优配置可作为`STRATEGY_SELECTION_GAIN`；新逻辑布局/重分布/PP架构的代码改造标为`NEW_ARCHITECTURE_GAIN`；两者都允许作为B类成果，分别披露，不把配置选择包装成新算子实现。
- 尽可能提供三组同workload对照：初始源码+原策略、初始源码+新策略、候选源码+新策略，分别隔离策略选择、固定新策略的实现增量及整体收益。初始源码无法表达新布局时，记录`NEW_LAYOUT_UNSUPPORTED_BY_INITIAL`；可以报告经过验证的B类整体收益，但不能编造独立的A类增量。
- 纯配置空间较小时优先枚举。调用大模型或找到一个更快配置不自动证明Agent有效性；如比较Agent、固定顺序和随机搜索，须使用相同动作域、工作负载、查询预算和评价指标。

两类配对均要求双方ok、contract PASS、同一评价语义、overlapped显存可行。初始参考OOM而候选可行只记容量扩展，不计算相对OOM的加速百分比；若同workload存在其他可行初始策略，可以建立有来源的B类对照。增大batch产生的总吞吐变化单列为容量/跨batch前沿变化，不能混入固定batch的A/B类收益。新增context同理。

## 逻辑分片改变的正确性与成本检查

每个B类候选在正式仿真前提交`sharding_manifest`和以下证据；A类改动也须保持这些模型不变量。现有数值参考可复用，但图contract通过不等于完成了真实GPU数值验证。

1. **数学工作和索引覆盖**：逐层列出batch/head/context/hidden/intermediate/expert索引范围，证明分片覆盖完整、无遗漏和错误重复；row/column结果通过正确的Gather/Reduce/AllToAll等恢复。层数、AttnRes、归一化范围、MoE routing/top-k语义、输出头和采样输入保持一致，不能删除必要归约或用局部结果替代全局结果。
2. **权重账本**：将新分片映射回原始`weight_id`及全局切片，保留真实dtype/scale和权重数值；区分全局唯一权重、物理副本及每步实际读取。分片可以减少复制与重复读取，但不得靠改名合并不同权重或漏计仍发生的读操作。报告每rank和全系统resident/read bytes，不要求物理副本数与基线相同。
3. **MLA/KDA状态与跨层布局**：MLA的KV位置、query/head、partial output、LSE及精确softmax merge须匹配；DCP重分片保留必要交换和缓冲。KDA head、conv/recurrent old/new state、读算写、state_ready与生命周期采用一致所有权。PP移动层或改变投影切分时，重新检查投影、norm、AttnRes、MoE和输出头间的布局衔接与所有消费者。
4. **通信和缓冲**：根据实际张量形状、dtype、索引、rank组与端点计算collective和点对点payload，记录前后新增/消除的重分布、同步、远程访问及临时buffer。共享通信必须证明同数据版本、同索引、同rank顺序和依赖，不能把同尺寸的不同数据当重复。旧策略不需要的通信可能在新策略下必需，必须计入。
5. **图、放置与计费**：检查端口完整、图无环、完整数学工作与混合dtype成本、所有tensor内存/设备、collective参与者/顺序、PP传输、输出及持久状态完成依赖、默认stream、各卡HBM与PP并发投影内存。真实额外计算与通信可以增加，不能强求跨策略FLOP总和完全相同而隐藏归约或重复工作。
6. **验证器可表达性**：可以在白名单构造器/helper和候选描述内实现新布局，仍须通过受保护的hybrid contract及placement检查。现有验证器若无法表达所需合法布局，记录具体节点、API/错误及`NEEDS_DEVELOPMENT_SUPPORT`，不输出正式收益；不得重命名通信、伪装策略、弱化校验或篡改评价器绕过。继续其他可表达候选，单个方向的接口缺口不代表全部架构优化不可行。

## 执行优先级与旧run迁移

首次采用本版时，在protocol追加`optimization_scope_revision=dual-track-logical-sharding-v3`、两类动作域、基线策略和对照规则。保留初始源码快照、H10等候选、原始结果、预算及历史结论；已有同策略数据仍可用于A类，旧架构结果须按B类重新登记来源和固定workload，不能只修改标签追认收益。

交错推进结构与策略发现、最小区分实验、泛化和覆盖。不要先跑完所有旧H10曲线才开始新候选，也不要以纯配置扫描代替全部实现搜索；B类的合法配置选择本身是成果，另行标注即可。每轮根据新瓶颈选择A、B或组合，记录理由与父候选，不强制按模板顺序尝试，不预设一定达到30%或200%。维护真正的待办数，不能把历史“330个配置”写成永久常量。

仅在最后历史冲刺阶段读取的只读经验目录：`/workspace/rooflang/agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM`；参考其`artifacts/final_optimization.diff`、`hypothesis_ledger.md`、初始/最终optimization、H1b/H2/H3/H8及原始结果。`OPTIMIZATION_SKELETON.md`提供方法参考，其中固定分片限制不能覆盖本版B类授权。历史缺项记录unavailable，不作为额外启动门槛。

建立`legacy_transfer_matrix.json`，至少研究：

| 旧方向 | 本版需要验证的迁移机会 |
|---|---|
| H1/H1b：batch到column、Embedding/StridedGemm切分 | B类允许重新切分。对照当前真实ATP/ADP及每层权重副本，优先检查尚未分片的投影/embedding、row/column选择与重复读取；用切片账本和新增collective核算收益，不重复声称当前已具备的TP收益 |
| H2：等价AllGather共享 | A类在既有图共享同数据通信；B类重分片后重新审计别名和消费者，新布局可能产生新的复用机会；不同head/KV数据不可合并 |
| H3：KDA head与state一致切分 | 当前已具备的head布局记录为已覆盖；B类可重新组织head/batch职责及投影接口，A类可迁移固定rank的读算写bundle，均保留状态所有权和完成关系 |
| H8：局部融合及共享输入 | 记录H10已有MLA/KDA/专家/FFN融合，探索未覆盖链及新布局下的融合；保留混合dtype数学工作、权重、外部控制和tile可行性 |
| HBM/DRAM容量与offload | 只在真实preset/链路和合法接口支持时测试，计全部传输和同步。旧run曾容量扩展但被前沿支配，不能称为普遍加速 |

在最后历史冲刺阶段，将旧迁移矩阵中仅因`LOGICAL_SHARD_CHANGE`排除的条目重新列入B类待办；保留旧排除发生的规则版本。已有真实失败、无增量、布局已覆盖和接口缺口分别保存，不因为放开范围就假定成功。历史约200%收益可能混合内部切分、batch扩展和PP改变，必须拆开口径；本版B类百分比仍固定context/batch。

每项记录旧结构证据、当前对应节点、前置条件、最小补丁、适用batch/context/拓扑、节省/新增成本、实测和失败反例。对当前图存在且可合法表达的候选做实际最小验证；“hybrid已经优化”或“旧结果不适用”不能代替具体证据。

## 搜索域与多batch验证

只运行hybrid族，不能把legacy图改个标签混入结果；允许在hybrid构造器中合法实现旧机制。工作负载固定Kimi-K3、GB300×8、Decode。在新仿真前登记`W_target`（固定workload集合）、`S_target`（A类完整策略case）、`A_target`（B类策略/布局候选）、筛选集合、已完成/待办及排除证据，区分实现版本与策略选择。

- batch至少盘点`1,2,4,8,16,32,64,128,256,512,1024`，context必须覆盖decode-8k、decode-16k、decode-32k、decode-64k和decode-128k。按 `context-regime-search-v1` 逐context搜索、配对、验收和停止审计，不能用一个context的收益或排除理由代替另一个结果；其他历史/声称适用context另行登记。
- 当前均匀hybrid策略保持资源约束：`PP*EP=8`、`ADP*ATP=EP`、`ATP%DCP=0`、`batch%ADP=0`，并检查维度整除、完整PP层覆盖及构造器要求。PP可取1/2/4/8，ATP/DCP取合法因数；B类可改变其数值、精确层分区和内部切分，A类保持不变。不要强加legacy的`CP*DP=EP`。逐层混合策略须记录每层组和层间转换，证明无超用GPU并满足现有contract；不能仅改标量字段冒充支持。
- 某策略B1非法不代表整个B1负载非法；继续尝试其他合法策略。INVALID/OOM/ERROR/TIMEOUT分别记录，不能作为低延迟。现有构造器不支持的新候选描述为接口缺口，不能使用不存在的CLI参数。
- S_screen/A_screen只决定顺序，不缩小最终域。有希望的候选先覆盖低batch1–8、中batch16–128、高batch256–1024中的合法可行代表点，再扩展受影响曲线。某区间全OOM/非法须有测量或合法性证据。
- 1024不是容量上限。若仍可行且有可信吞吐/容量空间，按合法增长继续到实际OOM或可核实上界；移动OOM边界须补测。前沿拐点、策略交叉和最佳吞吐附近加入合法中间batch。没有内存单调性依据时，首次OOM不能证明所有更大点都OOM。
- A类每个扩展策略case补齐初始源码同策略对照；B类为每个workload补齐登记参考及适用的基线策略对照，不强迫初始源码支持候选新增布局。只测更多batch上的同一候选属于覆盖；同workload选择新策略并通过比较可记B类策略收益，两者不要混淆。
- 批量仿真默认`WORKERS=128`，显式传入`--workers "$WORKERS"`；以launcher传入的WORKERS为准。允许自建受监督的 `ProcessPoolExecutor(max_workers=128)`；实现时从环境读取 `int(os.environ.get("WORKERS", "128"))` 以遵守显式覆盖，并使用spawn上下文隔离worker。独立case批量提交，不把可并发验证人为逐条串行化。保持受监督执行，独立扫描不足时实际并发可以小于128；单case验证可用1。资源限制/错误时允许降低并记录原因，不同时启动多个进程池叠加并发。整批结束前固定源码/配置版本，不得改变Simulator并发语义。所有正式case保留原始记录，逐算子大profile优先采集低/中/高batch和慢stage代表点。

每个保留策略/实现输出多batch曲线；每条百分比均保持相同batch，注明A/B类及前后策略。另作每个workload_key下的跨策略Pareto，跨batch总前沿单独呈现，不把容量扩展描述成同batch加速。

## 性能反馈、瓶颈与组合搜索

### 诊断数据生命周期：dense-feedback-cleanup-v1

每次诊断执行“采集→分析及本轮基线配对→保存精简证据→清理”，不要等搜索结束才清理。`artifacts/dense_feedback/` 中的 `profile.json`、完整 trace、全量逐算子/张量/依赖/放置表及详细报告是临时诊断数据；确认生成进程和读取进程已结束、本轮分析完成后，立即删除本轮已消费的详细文件。离线分析目录中复制或导出的同类全量明细也按此规则清理，不通过备份或压缩副本继续无限累积。

删除前在 `artifacts/analysis/` 保存精简摘要：完整配置和源码/布局指纹、原始性能记录引用、Top-5 热点、层/设备/算子类型聚合、支持判断的少量算子/通信/HBM差异、观测与推断、下一步假设、采集及分析命令和脚本。在 `analysis_index.json` 登记已清理文件的路径、大小、SHA256、清理时间、摘要路径及重采集方式，标记 `details_deleted_after_analysis`；哈希不是完整证据的替代，后续报告不得把已删除路径当作仍可读取的证据。

只清理当前 run 自己生成且已完成分析的诊断文件，不删除 `raw_results.jsonl`、性能对比 CSV、精简结论、源码快照/补丁、复现脚本和只读历史证据。尚在写入、读取或本轮配对中的文件暂缓，完成后立即清理；不得以“以后可能需要”为由长期保留。基线 profile 只保留到已登记的当前配对完成，后续默认使用精简证据；确需重新逐算子比较时按原源码和配置定向重采集，不把摘要冒充完整 profile。清理由 Agent 在分析完成后执行，不在仿真器刚生成报告时自动删除。

必须先读本任务的`agents/kimi_k3_search/ANALYSIS_TOOLS.md`及`analysis/DENSE_FEEDBACK.md`，执行“采集代表点→逐层/逐设备诊断→提出可证伪假设→同配置配对→复查瓶颈”的流程。现有工具优先；缺少必要分析时允许在`/workspace/artifacts/analysis_tools/`生成只读分析脚本，或在可写`programs/experiments/`内增加独立采集入口。不要尝试写入只读的`agents/`、`analysis/`或修改Simulator/成本/评价语义。分析工具自身也须小样本验证并记录源码hash、命令、输入来源、单位和局限。

每个新结构假设必须引用实际profile/trace或图/成本证据；只有总record时明确逐层耗时不可用，不以compute_ratio、算子数量或累计耗时冒充关键路径。保留`analysis_index.json`、`bottleneck_analysis.md`及可用的layer/device/operator CSV，把观测、推断、预测上界和验证结果分开。工具失败保存错误并尝试合法替代分析，不无限重复采集失败；不能因此直接宣称无收益或任务完成。低/中/高batch及改变PP/DCP或层布局的代表点优先采集，源码固定，遵守WORKERS并发预算，不盲目全域生成巨大trace。检查点与handoff链接分析产物，性能结论仍以原始评价记录和三类基线表为准。

参考`analysis/DENSE_FEEDBACK.md`。代表性实验可加`--dense-feedback-dir /workspace/artifacts/dense_feedback/<hypothesis>`；A类同策略可用`--dense-feedback-baseline <baseline-feedback-root>`。B类策略不同须按workload_key显式配对，先确认工具支持，不把“工具找不到同case”作为无收益证据。全域保留原始性能记录。

KeepAlive设备推断等分析器错误发生时保存完整错误，转用现有SimulationResult/trace、图和placement，或白名单实验子树内的只读分析辅助；不修改protected分析模块/Simulator。缺失细节标unavailable，不能编造瓶颈或据此退出。

每轮先记可证伪假设、A/B分类、父版本、固定workload、前后策略和分片、预期成本及失败反例，再实施最小改动/选择，做静态合法性、现有定向检查、配对仿真、独立比较和反馈。校验失败先排查实现错误，不把断边/布局实现缺陷等同机制无效；保留合法候选的适用域与回退，不能仅凭B128失败否定全部batch。

维护`structural_search_matrix.json`：方向至少包括投影/embedding及权重分片、共同输入和权重读取、MLA KV/DCP与softmax合并、KDA head/state、MoE专家与共享分支、图融合/拆分、通信共享/重分布、物理放置、PP层划分与stage边界、依赖和HBM生命周期。每格分别记录“配置运行”和“结构/策略实验”，状态为UNTESTED/MEASURED/RULED_OUT/NEEDS_DEVELOPMENT_SUPPORT，附路径、成本、结果及后续动作。

权重审计沿`weight_id → 全局切片 → 逻辑rank → 物理副本/内存 → 消费者 → 读取字节`进行；KV/state沿`preload → 旧值读取 → 计算 → 新值写回 → state_ready/释放`进行。A类固定切片查物理错配，B类允许重划切片但须同时改所有生产者、消费者、通信、状态与归约。不能用不存在的KV量化/压缩、别名化同时存活的old/new state或推迟必需写回制造收益。

先单项再组合，至少分析“分片×通信复用”“分片×融合”“权重/消费者放置×通信端点”“KV/state所有权×读算写/依赖”“PP分区×stage负载均衡”。每个保留改动后重新定位慢rank与本地/网络成本。小batch权重/固定开销、中高batch激活/通信只是待验证假设；`compute_ratio`不能直接当纯算力利用率。峰值HBM下降或通信变少不自动等于overlapped提升。

必须按 `batch-regime-search-v1` 检查各负载区间的适用性；可以依据公开的batch/context/拓扑选择有通用依据的策略或实现分支，必须保存选择策略、阈值、代码/配置、完整分片描述及边界回归。不得硬编码目标case测量答案；未测context不声称泛化，已看过历史性能的验证不称盲测。

## 固定指标、公平对照与收益归因

1. 直接读取现有overlapped两个吞吐字段，分别计算`candidate/baseline - 1`；双方显存可行、两个坐标均不降低且至少一个提高不低于5%才算显著。A类断言workload_key+strategy_key一致；B类只断言workload_key一致，并完整披露策略差异。B类不要求一定修改源码，纯选择与新架构代码分别标注。
2. 优先复用来源/源码/评价版本兼容且contract PASS的记录。缺失基线按初始快照补采；不把当前最佳版本重新定义成初始版本，不混写不同源码目录，不更改原始JSONL。新布局尚未被保护校验器验证时，不计正式收益。
3. 每个新候选记录初始→父版本、父版本→新候选、初始→新候选；B类同时说明前后策略。策略变化时按三组对照拆分选择收益与实现增量，缺项标明不可分离。百分比按实际比值计算，不能相加后冒充组合收益；同一已有H10在新batch测到更高值属于COVERAGE_ONLY。
4. original/state-ready延迟降低率为`(baseline-candidate)/baseline`，照实披露回退，但不替代主指标。original诊断公式保持`tokens/s/user=1000/latency_ms`、`tokens/s/GPU=batch*1000/(8*latency_ms)`；overlapped依现有`_gpu_timing_metrics`核对token数、PP并发、慢stage和单位。跨PP比较额外披露这些归一化与并发字段。`1000/tokens_per_s_user_overlapped`只能叫等效投影周期。
5. 为两类分别建立初始与最终前沿。A类按workload_key+strategy_key归组，B类按workload_key归组并允许前后不同策略。跨batch/workload的总体图可另存，但任何正式A/B百分比必须有相同workload的可行配对，不能用不同batch/context的点充当见证。SLO指定时按同SLO另报吞吐，不混称为延迟降低。
6. 为避免挑弱基线，B类同时展示登记参考和已测初始策略前沿，披露所有配对回退及未测策略；对“优于最佳初始策略”的结论须有相应覆盖证据。只优于一个初始策略可如实报告该配对，不能升级为全域IMPROVED。

不预设一定达到30%或200%；5%仍是显著性标准而非提前结束条件。Agent效率与模型性能收益分别评价，证据不足报告INSUFFICIENT_EVIDENCE。不得为达阈值修改计费、放宽正确性或只展示最大百分比。

## 执行检查点与正常停止

### 必须交付的同配置基线对比表

采用`baseline_comparison_revision=same-config-three-tables-v1`。下次新建run时将此规则登记到protocol；不要改写既有run的任务快照。读取`agents/kimi_k3_search/BASELINE_COMPARISON_TEMPLATE.md`，在每次对外检查点及最终交接时生成/更新`/workspace/artifacts/baseline_comparison.md`和`baseline_comparison.csv`。模板为格式规范，不是历史测量结果；基线缺失时补采或保留缺失状态，不能填入示例数字。三类表必须存在，允许未测行，不要求为生成报告立即跑完大规模仿真。

1. **分别固定8k/16k/32k/64k/128k及一个完整外部并行配置，逐batch同配置配对**：主表采用 `context-regime-search-v1` 的ATP8/DCP8锚点及九列表头，另保留CP1/DP8/EP8/PP1、ADP8/ATP1/DCP1、PP分区`[93]`的合法batch对照；其他登记策略分别成表，不能在同一曲线事后挑选不同策略或不同源码版本。允许同一冻结版本在固定外部配置下按已登记规则选择内部实现/布局分支，逐行披露 branch ID 和 A/B 类别；改变外部配置的选择器另表展示。枚举登记域内batch，包含回退、OOM、非法及未测项。
2. **分别固定上述五种context和batch128，按并行配置逐行配对**：展示登记策略域的CP/DP/EP/PP、ADP/ATP/DCP和精确PP分区。每一行优化前后外部参数相同；不是基线PP2对候选PP1。不同PP分区不能因PP度数相同而配对。配置较多时按PP分页/分表，不只保留最佳行。
3. **固定batch128及CP1/DP8/EP8/PP1，逐context同配置配对**：hybrid默认明确为ADP8/ATP1/DCP1、PP分区`[93]`。必须列8k、16k、32k、64k、128k，其他context依实际支持/登记域另列。新布局不能保持这组参数时保留本表的UNSUPPORTED状态，并额外生成明确标注的新配置context表，不能静默替换锚点。CP/DP仅为现有记录字段，不能取代ADP/ATP/DCP，也不新增`CP*DP=EP`约束。

每张表绑定一个不可变初始源码版本和一个明确候选版本。表内同时披露原始记录的CP/DP及ADP/ATP/DCP；缺字段只能凭源码/配置证据补全，不能凭字符串猜测。按模型/精度/硬件/GPU数/阶段/context/batch/cache/routing/评价语义及全部外部并行字段严格配对，之后另行比较`strategy_key`和`layout_signature`：相同为A类；外部参数相同但内部逻辑分片变化为B类并注明差异，不能声称“完整策略不变”。改变外部并行参数的B类收益另表报告，不得替代这三类同配置表，也不得因此禁止B类搜索。

每行至少给出双方状态/contract/显存可行性、overlapped user及GPU吞吐和各自提升率、Original延迟及降低率、state-ready延迟、峰值overlapped HBM、A/B分类及布局是否变化、配对证据ID。Markdown可按模板拆主表和诊断表，CSV保留全部字段与完整策略、源码hash、原始JSONL路径/行号。双方ok、contract PASS、同口径且显存可行才填正式收益；OOM只报容量变化，INVALID/ERROR/TIMEOUT/UNTESTED/UNSUPPORTED/MISSING_BASELINE分别保留，空白/零不可代替状态。展示回退，特别是吞吐提升但Original延迟变差的行。

报告分别给出“初始→当前”的累计表和“父版本→当前”的增量表，两套均采用上述三个视角，可复用同一份证据CSV。没有父版本时明确N/A，缺对照标缺失，不把累计收益写成新增收益。吞吐提升为`(candidate/baseline-1)*100%`；延迟降低为`(baseline-candidate)/baseline*100%`；使用未舍入值计算。初始OOM的新可行点不能计算吞吐百分比。三类表是配对结果展示，不表示相同SLO比较，也不能用跨batch峰值替代。报告注明overlapped为仿真投影。

验收报告前独立核对配对键、原始行、源码/布局身份、公式、单位、状态及覆盖数量。保存报告生成命令/脚本和数据截点；检查点可不完整但不得伪装最终全覆盖。`comparison.md`和`handoff.json`链接本报告及CSV，说明已配对/缺失/失败数和最高收益的配对ID。模板缺失时按本节自包含要求生成三类表，记录缺失，不跳过报告。

一次局部融合、一个新策略、一个显著点、完成三个case或一两个小时运行，都不是正常停止条件。未覆盖可信动作且无真实外部中断时，更新覆盖、候选档案、best-so-far和预算后选择并执行下一批，不能用ACTIVE_INCOMPLETE、handoff写完或“后续再做”主动结束。上下文不足先保存可恢复状态并通过可用机制延续，不能编造额度/时间限制。

预算用于实际资源审计；仅用户明确硬预算、真实服务拒绝/额度耗尽、用户停止或无法恢复的环境故障可提前中断，记录原始错误、时间和未完成项。不得自行设12-case、60分钟或假设数量上限。禁止无限并发和无人监督后台仿真。

正常停止须对8k/16k/32k/64k/128k分别完成登记有限动作域的审计，并记录到 `context_search_audit.json`：A类实现、B类策略/布局及可信组合均已验证或以具体约束/上界排除；W_target、S_target、A_target的适用case、OOM移动边界与代表性trace完整，最终候选/策略选择在相同工作负载域经过回归。不能将B类策略扫描等同A类结构研究，也不能因A类无收益跳过B类；单个新布局需要开发接口不自动停止其余搜索。共享候选的迁移验证或完整补测不自动证明目标context已完成结构搜索。

分开计算`F_old/F_final/F_union`及见证：相应类别的每个旧前沿点均须被最终有效候选/已声明且实际支持的选择策略弱支配；至少一个新点应有双方可行的A类同策略或B类同workload配对，两个overlapped坐标不降且至少一个提高5%。跨点见证同样不得跨workload_key。不能仅靠跨batch容量点或未实现的oracle选择满足前沿保留。具体策略选择规则、代码/配置及成本必须披露。

对每个未排除的可信动作及组合，从真实图/trace、设备峰值、依赖、通信和内存边界推导最好可达坐标，分别按A/B规则检查是否可能产生显著改进；单项<5%不能证明组合<5%。只能声明已登记有限域内的停止证据，不能声称任意程序或域外全局最优。

完成最终相关图、contract、placement、成本和搜索回归，独立核对单位、显存及前沿。全部门槛通过后可报告IMPROVED并明确`IMPLEMENTATION / ARCHITECTURE / BOTH`；无显著收益且覆盖/上界完整时恢复相应初始实现/配置并报告NO_CHANGE。未完成只在有真实外部中断时报告INTERRUPTED/BLOCKED并附证据。合法但有局部回退的实验保留档案；最终保留方案须满足所报告类别的前沿保留规则。

## 只调用真实存在的接口

在`/workspace/rooflang`运行，使用镜像python3、`PYTHONPATH=/workspace`，输出写artifacts。以下是已有CLI轴，A/B分类、分片清单和对照元数据是待实现/维护的实验协议字段，不是可直接传入的CLI参数：

```bash
timeout 900 python3 -m rooflang.programs.experiments.find_pareto_frontier \
  --model kimi_k3 --hardware gb300 --gpu-counts 8 \
  --parallel-families hybrid \
  --workloads decode-8k decode-16k decode-32k decode-64k decode-128k \
  --pp-degrees 1 2 4 8 \
  --attn-tp-degrees 1 2 4 8 --dcp-degrees 1 2 4 8 \
  --hybrid-batch-sizes 1 2 4 8 16 32 64 128 256 512 1024 \
  --workers "${WORKERS:-128}" --no-plot --output-dir /workspace/artifacts/evaluations
```

示例不要求一次跑完整笛卡尔积。按protocol分批监督；timeout后确保子进程结束。自定义PP分区、逐层策略或新布局接口须先在白名单内实现，核对help/调用路径、静态检查和真实构图后使用；不能传不存在的参数，也不能在外围包装器中篡改模型/评价器。当前验证器无法表达的布局保留具体开发需求，不自动扩展源码权限。

## 产物、归因与交接

至少保存protocol.json、candidate_schema.json、候选/覆盖清单、hypothesis_ledger.jsonl、feedback.jsonl、源码/配置补丁、初始和候选hash、`evaluations/<hypothesis>-<source_fingerprint>/raw_results.jsonl`、matched_case_comparison.csv、两类独立的Pareto与原始/状态诊断、comparison.md、budget.json、handoff.json。同一源码的多策略结果可共享源码指纹，但记录各自strategy_key/layout_signature，禁止用指纹代替配置身份。

候选/比较表至少含`optimization_track`、workload_key、baseline/candidate的完整策略字段、sharding_manifest/layout_signature、策略是否改变、源码/模型/实验hash、参考策略及选择依据、双方状态与contract、overlapped两个吞吐/显存/提升率、original/state-ready诊断、父版本增量和原始记录路径。旧单一strategy_match字段不能继续充当B类统一否决项；报告工具不支持时先在白名单实验代码扩展，再引用正式结果。

另存coverage.csv、structural_search_matrix.json、legacy_transfer_matrix.json、weight_kv_state_placement_audit.json、`analysis/batch_regime_bottlenecks.json`、`batch_dispatch_policy.json`、候选版本/适用域和按固定workload配对的多batch曲线。handoff 链接各区间瓶颈、分支验证/边界回归及剩余动作；结果行记录 policy hash、branch ID 和实际 pass 集合。sharding_manifest须覆盖每个实际策略；实现优化标NEW_IMPLEMENTATION_GAIN，架构代码标NEW_ARCHITECTURE_GAIN，配置选择标STRATEGY_SELECTION_GAIN，无增量/失败/覆盖分别标注。只有有来源的配对增量能算本轮新增收益，不能反复引用初始→H10的已有百分比。

报告首段说明本轮新增哪些图/分片/策略/物理放置、成功失败情况、相对父版本及初始版本的收益。没有新结构但选到更优策略时直接说明是B类配置选择；只有补测时说明仅增加覆盖。报告每个batch、context和策略的收益/回退、容量与未测项，不能只列最大值。

handoff记录本版规则、生效时点、两类范围、不可变基线与策略档案、实际尝试/状态数量、单位及Pareto检查、回放命令、W/S/A待办、接口缺口、下一条可执行假设和真实中断证据，分别标明闭环、两类性能收益及Agent效率证据。恢复时核对原始记录和hash，复用合法已完成实验，不重置预算、不重跑已有曲线充当新优化。
