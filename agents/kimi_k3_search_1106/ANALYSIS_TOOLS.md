# Kimi-K3自主优化：逐层耗时与瓶颈分析工具

本文件是Agent的分析工作规范，工具说明以仓库`analysis/DENSE_FEEDBACK.md`为准。入口是`analysis/dense_feedback.py`、`analysis/run_dense_feedback.sh`以及`programs/experiments/find_pareto_frontier.py`的可选采集参数。优先复用这些工具，不复制一套评价器。本文件没有运行实验，也不保证当前全部hybrid节点均能被采集器处理。

## 文件位置与生效方式

- 本目录保存工具使用规范，随仓库复制进入新run的只读源码副本。
- Agent生成的分析脚本写`/workspace/artifacts/analysis_tools/`，输出写`/workspace/artifacts/analysis/`；这些文件持久保存在该run的artifacts中。
- 需要直接接触SimulationResult/图/placement的采集辅助入口，可在已授权的`programs/experiments/`内创建；复用现有构图和Simulator调用，不修改其计费或返回指标。
- `agents/`和`analysis/`在运行容器中只读，不能指示Agent在本目录新建运行时脚本。不得monkeypatch受保护分析器、Simulator或评价器来绕过异常。
- 新run的AGENTS.md要求读取本文件。恢复旧run不会自动更新任务快照或复制本文件；不能仅因主目录新增文档就宣称旧Agent已采用新流程。

## 先使用现有工具

### 1. 为代表配置采集完整profile

在`/workspace/rooflang`，先固定源码版本、配置和输出目录。下面是已有CLI的示例，不要求无条件执行；首次基线不要传baseline参数。

```bash
PYTHONPATH=/workspace python3 -m rooflang.programs.experiments.find_pareto_frontier \
  --model kimi_k3 --hardware gb300 --gpu-counts 8 \
  --parallel-families hybrid --workloads decode-8k \
  --pp-degrees 1 --attn-tp-degrees 8 --dcp-degrees 1 \
  --hybrid-batch-sizes 1 128 512 --workers "${WORKERS:-8}" --no-plot \
  --output-dir /workspace/artifacts/evaluations/PROFILE_VERSION \
  --dense-feedback-dir /workspace/artifacts/dense_feedback/PROFILE_VERSION
```

PROFILE_VERSION替换为实际候选及指纹。候选使用自己的源码版本与目录；同配置基线profile存在时追加：

```text
--dense-feedback-baseline /workspace/artifacts/dense_feedback/INITIAL_VERSION
```

工具按真实`case_id`寻找基线，不按display_id猜测。每case输出`<feedback_root>/<case_id>/profile.json`与`dense_feedback.md`。环境变量`ROOFLANG_DENSE_FEEDBACK_DIR`和`ROOFLANG_DENSE_FEEDBACK_BASELINE`也可用于现有run_case入口。

自动报告在原始指标计算后执行，复用当次SimulationResult，不额外运行一次仿真。报告错误通常仅打印`[dense-feedback]`，不能把record为ok当作报告成功，必须核对文件及内容。原始wall_time_s不含随后分析开销，分析成本另记。

已有record被resume跳过时不会产生trace，`--plot-only`也不能补trace。先复用已有profile；确需重采集时用独立目录并登记源码和原因，不能覆盖基线。禁止为采集而静默换成当前源码重跑旧基线。

### 2. 离线读取或配对

```bash
bash analysis/run_dense_feedback.sh \
  --candidate /workspace/artifacts/dense_feedback/CANDIDATE/CASE_ID/profile.json \
  --baseline /workspace/artifacts/dense_feedback/BASELINE/CASE_ID/profile.json \
  --output-dir /workspace/artifacts/analysis/PAIR_ID
```

路径中的VERSION/CASE_ID/PAIR_ID必须替换为实际记录，不是新增CLI参数。JSONL输入可用已有`--case-id`选择记录；不同策略可另用`--baseline-case-id`，但必须保持workload_key一致并标为B类。仅有JSONL总指标时，逐层、逐算子时间保持unavailable，不能从模型层数平均分摊“还原”trace。

## 分析完成即清理详细数据

每次采集必须闭环：读取完整 profile → 完成本轮诊断/配对 → 保存精简摘要 → 删除已消费的详细数据。遵循 AGENTS.md 的 `dense-feedback-cleanup-v1`，不要等整个搜索结束才清理。

- 保留 Top-5、层/设备/算子类型聚合、支持结论的少量差异、配置/源码指纹、原始指标引用、假设和可复现命令/脚本。
- 删除当前 run 的 `artifacts/dense_feedback/` 下已分析的 `profile.json`、完整 trace、全量明细及详细报告；离线输出目录中的同类副本也删除。不要复制或压缩一份大文件来规避清理。
- 原始性能 JSONL、精简对比 CSV/Markdown、源码快照和复现脚本继续保存。清理索引记录路径、大小、SHA256、时间、摘要及重采集方式，状态为 `details_deleted_after_analysis`。
- 正在写入/读取或当前配对尚需使用的文件暂缓清理，消费完立即删除。先落盘并检查摘要，再逐文件清理，不能直接递归删除整个 artifacts 或含原始结果的目录。
- 后续 `--dense-feedback-baseline` 不得引用已删除 profile。优先分析保留摘要；必须完整配对时按原版本定向重采集，并明确它是重采集证据。

## 必须读哪些数据，如何判断

| 视角 | 需要分析的内容 | 禁止的误读 |
|---|---|---|
| 整体 | 原始overlapped两个吞吐、Original、state-ready、post-output、preload、显存可行性 | 不以分析器重算终点；不把投影收益当真实多stream执行 |
| 每层 | 累计算子work、活动区间并集、首尾span、层归属覆盖率；区分MLA/KDA/MoE/dense | 跨GPU累计work不可相加为端到端延迟；首尾span包含空隙，不等于净计算 |
| 每设备/PP stage | 工作量、活动区间、通信与内存服务、权重/状态及原始HBM峰值 | 工作量最多的rank未必决定输出或吞吐；要核对依赖及原评价器慢stage |
| 算子 | 个体Top耗时、按类型汇总、输入输出布局、实际权重和状态归属 | Top-5算子elapsed不是关键路径；节点减少不等于执行时间同比减少 |
| 通信 | collective类型、参与rank、payload、算法transferred_bytes、服务/争用后耗时 | 远程内存访问也可能消耗网络；不能仅凭CommKernel统计完整网络流量 |
| 显存 | 原始每HBM峰值、静态权重账本、KV/state footprint | 静态分项不一定同时处于峰值；禁止相减编造activation/workspace |
| 跨版本 | 同case的以上差异及实际图/放置/分片变动 | 内部布局变更必须标B类，即使case_id相同；缺hash/布局证据不可默认为一致 |

先核对当前profile实际字段/schema，再编写提取代码，不假定某个字段名存在。单位显式转换并写入列名（ms、bytes、GB），全程保留未舍入数值。以layer_id及可靠的模型kernel/copy/member引用归层；不能用不稳定节点名猜出层号。无法归属的节点单列unavailable并给覆盖率，不丢弃。

预加载与测量窗口分开；不要把加载权重的preload热点误当每token decode热点。DCP比较同时看MLA局部attention、pack/A2A/merge、KDA、MoE及投影/norm之间的衔接。跨GPU依赖、stream排队和链路竞争会影响时间，不把独立服务时间简单相加。

V0.1不提供精确关键路径或自动因果证明。需要这类分析时由辅助脚本结合依赖和trace给出明确假设与局限，不能把普通DAG最长路径冒充包含资源排队/争用的准确关键路径。

## 现有工具失败时，允许Agent生成什么

历史hybrid run曾出现KeepAlive等无tensor节点在读取`transferred_bytes`或通信判别时触发异常。先记录本次异常栈、节点类型和源码版本，确认是否复现；不能仅因历史失败就永远跳过分析。不要对可能抛异常的property盲用hasattr。

按顺序回退：

1. 复用已有有效profile/trace，或离线JSONL报告；标明具体缺失信息。
2. 在artifacts/analysis_tools创建只读聚合脚本，提取已有profile的层、设备、算子差异，不能更改原始记录。
3. 缺少采集数据且确有必要时，在programs/experiments创建独立诊断入口，复用同版构图/放置/仿真逻辑。以显式类型/安全字段访问处理控制节点；无法采集的字段写null及原因，不能填0掩盖漏记。保留所有有耗时/状态依赖的节点；不要从被删节点的图重新仿真。
4. 接口不足时记录NEEDS_DEVELOPMENT_SUPPORT及最小开发需求，继续可验证方向。当前权限不允许直接修复受保护分析器；提供补丁建议而非越权修改。

生成工具前，先说明缺口、输入schema、输出和验证方案。工具不改模型/精度/硬件/指标/成本，不作为“优化收益”。需要新增测试时可将小型自检放在artifacts/analysis_tools，不能写入冻结tests目录。

最小自检应验证：两个重叠区间的并集不等于耗时求和；未知层仍保留；无通信属性的控制节点不会崩溃或伪造0耗时；单位转换正确；跨配置错误配对被拒绝或明确标B类；报告前后原始指标不变。根据脚本功能选择相关检查，保存结果。不能因自检通过就宣称数学语义/真实GPU性能已验证。

## 将数据变成优化假设

每轮先选合法低batch、中batch128、高batch代表点；涉及PP/DCP或层布局变化时补相应代表策略。先定向分析，再决定是否扩展覆盖，不全域盲采巨大profile。批量仿真使用WORKERS默认8，资源/IO不足时记录原因后降低，不同时启动多个进程池叠加预算。

在bottleneck_analysis.md为每个假设填写：

| 字段 | 内容 |
|---|---|
| Evidence | profile/原始记录路径、源码hash、case、layer/rank/operator及字段值 |
| Observation | 实际观察，如某层出现两次相同数据版本的AllGather；不得仅凭同尺寸判重复 |
| Hypothesis | 待验证原因：重复权重读取、重分布、局部物化、慢stage或状态依赖等 |
| Action | 图/放置/分片的最小改动；A/B分类及前置条件 |
| Cost | 保留/减少/新增的计算、权重、状态、通信和buffer成本 |
| Bound | 可节省成本及受影响范围；只作为乐观筛选上界，不直接换算为保证收益 |
| Counterexample | 例如节省工作不在决定吞吐的rank、引入新通信、等待分支导致重叠下降 |
| Test | 初始/父版本/候选同workload配对、版本冻结与合法性验证 |
| Feedback | 实测增量、回退及下一步；收益小则解释并选择另一机制，不机械反复融合同类小节点 |

布局/策略改变仍遵守主AGENTS.md的B类授权和冻结验证器边界。不要因为本工具文档强调配对就恢复禁止逻辑分片的旧限制。

## 必须保留的分析产物

- `analysis_index.json`：每case/版本、raw及profile路径、工具hash/命令、分析状态、错误、数据覆盖率、时间/磁盘开销。
- `bottleneck_analysis.md`：观测与推断、上述假设表、配对结论、未覆盖项。
- `analysis/<pair_id>/`：原工具报告及可生成的`layer_comparison.csv`、`device_comparison.csv`、`operator_comparison.csv`；只有摘要时标缺失，不能造表。
- `analysis_tools/`：新生成的辅助脚本、使用说明与自检证据；若现有工具已足够，不必创建空工具。
- `baseline_comparison.md/.csv`：继续按三类同配置表报告正式收益，并用pair_id链接诊断；工具输出不能替代原评价器。

检查点及handoff链接上述产物，说明这轮哪个候选由什么数据支持。分析成功、热点减少或HBM下降都不等于性能优化成功；必须回到同口径配对结果验证。
