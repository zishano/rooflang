# RoofLang Dense Feedback V0.1

独立、只读的仿真后分析模块。为agent输出观察证据、可能瓶颈和下一轮待验证方向，不自动修改计算图，不把推断当因果证明。不会改变Simulator、算子成本、placement、性能指标或OOM判断。

## 自动分析每个新实验

在原有Pareto实验命令上增加以下参数即可；worker在计算完全部原始指标后，直接读取已存在的SimulationResult、计算图、placement和硬件对象，不重新仿真：

```bash
PYTHONPATH=.. python3 -m rooflang.programs.experiments.find_pareto_frontier \
  --model kimi_k3 --hardware gb300 --gpu-counts 8 \
  --parallel-families hybrid --workloads decode-8k \
  --pp-degrees 1 --attn-tp-degrees 8 --dcp-degrees 1 \
  --hybrid-batch-sizes 8 --workers 1 --no-plot \
  --output-dir results/my_candidate \
  --dense-feedback-dir results/my_candidate/feedback \
  --dense-feedback-baseline results/my_baseline/feedback
```

首次运行baseline时省略`--dense-feedback-baseline`。baseline和candidate应使用各自源码版本与独立结果目录。工具按完全相同case_id读取baseline，也可指定单个profile.json；缺失baseline时仍生成单次报告并明确标记。单文件baseline若case_id不匹配会报报告错误，不能拿另一配置冒充固定配置基线。

每个已执行case生成：

```text
<dense-feedback-dir>/<case_id>/profile.json
<dense-feedback-dir>/<case_id>/dense_feedback.md
```

也可通过`ROOFLANG_DENSE_FEEDBACK_DIR`和`ROOFLANG_DENSE_FEEDBACK_BASELINE`环境变量启用，供agent直接调用`run_case`。报告异常只打印`[dense-feedback]`错误，不改变原始record的状态或指标。报告有CPU/IO和存储开销，原始`wall_time_s`在报告前已写定，不包含分析开销。profile记录逐算子与依赖，大模型文件可能较大。

已完成、被resume跳过的case不会重新产生trace；仅有历史摘要时用下面离线模式，详细信息保持unavailable。`--plot-only`不产生新的trace。

## Agent 工作流：分析完成后清理

详细诊断是临时数据。每次仿真后由 Agent 完成“读取 profile → 本轮分析/基线对比 → 保存精简结论 → 删除详细文件”，不能在 Agent 读取前自动删除，也不要累积到整个搜索结束。

保留原始性能 JSONL、配置与源码指纹、Top-5 和层/设备/类型聚合、支持结论的少量差异、诊断/下一步假设及复现命令/脚本。确认摘要落盘且所有生产者/消费者已结束后，删除本轮已消费的 `profile.json`、全量算子/张量/依赖/通信/显存明细、trace 和详细报告，包括离线目录中的完整副本。只清理当前 run 生成的诊断文件，不删除原始性能结果、源码快照或历史证据。

在分析索引记录被删文件路径、大小、SHA256、时间、摘要位置和重采集方式，标记 `details_deleted_after_analysis`。当前基线配对尚未完成时暂留所需文件，配对后清理。后续需要完整 profile 时按原源码/配置定向重采集；已删除路径不能作为可读取的证据或 `--dense-feedback-baseline` 输入。该流程由 Agent 执行，本工具本身不会自动删除输出。

## 离线分析与对比

候选可以是本工具的profile.json、单条JSON record、JSONL。JSONL中存在多条记录时必须明确`--case-id`；跨架构对比用`--baseline-case-id`选择另一个配置。省略baseline即可分析单个候选。

```bash
bash analysis/run_dense_feedback.sh \
  --candidate results/my_candidate/feedback/CASE_ID/profile.json \
  --baseline results/my_baseline/feedback/CASE_ID/profile.json \
  --output-dir results/dense_comparison
```

legacy自主优化run的固定B512比较示例：

```bash
task_run=agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM
bash analysis/run_dense_feedback.sh \
  --candidate "$task_run/artifacts/final_raw_results.jsonl" \
  --baseline "$task_run/rooflang/results/kimi_k3_gb300_8gpu_decode/raw_results.jsonl" \
  --case-id decode-8k:gb300:g8:b512:cp1:dp8:ep8:pp93 \
  --output-dir results/legacy_b512_dense_feedback
```

该摘要中能观察到original延迟回退而overlapped吞吐改善，但没有逐算子trace，工具不会为它编造layer/operator热点。旧记录也可能缺model、precision或评价版本，报告会拒绝把描述性对比直接判为正式优化收益。

该legacy run还保存了`run_one.py`的累计trace摘要。可通过`--candidate-trace-summary <candidate.trace_summary.json>`和`--baseline-trace-summary <baseline.trace_summary.json>`复用其中的算子类型计数及微秒成本（工具转为ms）。例如`untouched_b8.json`/`untouched_b8.trace_summary.json`与`h2_cse_v2_b8.json`/`h2_cse_v2_b8.trace_summary.json`可用于分析类型开销变化。摘要与record的对应由调用者确认；这种输入仍不具备单个算子Top-5、Layer、通信payload和placement，不能补造这些数据，也不能把争用后network elapsed误当理想network service。

使用自定义Python解释器时设置`PYTHON_BIN=/path/to/python`。分析模块离线入口只依赖标准库；实时采集复用运行环境中的RoofLang依赖。

## Agent的使用流程

1. 固定case key，为初始源码生成baseline profile。
2. 在同key下实施一个最小实现改动，运行现有实验并自动生成candidate报告。
3. 读取Markdown的热点、资源成本及baseline差异，用JSON检索具体operator、layer、设备、tensor layout与通信字节。
4. 把观察与推断分别写入下一轮假设。若通信累计成本增加，只能提出检查关键路径/重复通信的方向，不能据此断言增加的所有通信都造成了延迟。
5. 配对验证假设，记录收益和回退；完整搜索/理论停止仍以任务AGENTS.md为准。

## 数据语义

| 内容 | V0.1定义 |
|---|---|
| 整体延迟、吞吐 | 原始实验record字段，直接保留，不用分析器重定义终点 |
| 分析窗口 | measurement_start到仿真结束，包含必要post-output工作；preload算子另保留但不进入测量热点 |
| Operator耗时 | 测量窗口内的算子实际elapsed；另存原始compute/memory/network服务时间与争用后local/network elapsed |
| Top-5 | 单个算子的elapsed排序，不是算子类型总耗时排序，不等于关键路径排序 |
| Layer耗时 | 该层算子累计work、活动区间并集、首尾span分别记录；跨GPU可重叠，不是可相加的端到端延迟 |
| Layer归属 | 显式layer_id或模型层的现有kernel/copy/member引用；无法可靠归属的算子记unavailable并报告覆盖率 |
| 通信 | 现有算子的逻辑payload、算法transferred_bytes和trace耗时；不是逐链路精确实测字节 |
| HBM峰值 | simulator原有每memory peak，按GPU的本地HBM展示 |
| Weights | 按simulator的(memory, weight_id)规则去重的静态驻留权重；无weight_id时保留原计数方式 |
| KV/State | 现有memory_footprints的role与字节，保留原始标签，不假设它是峰值时刻的分类占用 |
| Activation/Workspace | unavailable；不能用总峰值减去权重/KV标签推导 |
| 数据分片 | tensor shape/dtype、物理weight_id、memory、operator设备和collective参与者；未提供逻辑索引映射时明确缺失 |
| 图变化 | 节点type/layer/device/layout签名直方图及边数差异；完整依赖边保存在JSON，不保证跨版本节点语义一一对应 |

compute、memory与network可能重叠；服务时间和跨GPU算子累计时间均不能简单相加为延迟。所有诊断是数据支持的观察或待验证假设；V0.1不实现精确关键路径、真实GPU profiling、自动因果验证或Optimization Skeleton经验库。

## 接入其他实验入口

```python
from rooflang.analysis.dense_feedback import profile_simulation, write_report

# result由现有Simulator产生；record由原有评价器完成。
profile = profile_simulation(record, result, graph, placement, hardware, layers)
write_report(profile, output_dir, baseline=baseline_profile_or_none)
```

此API可被其他模型或独立实验调用，无需重写Simulator。提供准确的record.model、precision及策略字段，缺失项不会被猜测补齐。baseline输出文件禁止被报告覆盖。

## 已完成的验证

- 使用当前Kimi K3、GB300 × 8、decode-8k、B8，执行CP1/DP8/EP8/PP1和CP2/DP4/EP8/PP1两种架构，生成完整报告。前者延迟11.40281485932411 ms，后者11.607997178760503 ms；报告明确标记策略不同，不作为固定策略源码优化收益。
- CP1同配置分别关闭和开启采集，原始record除`pid`、`wall_time_s`外全部字段一致，证明这次验证中性能结果未被分析工具改变。证据：`results/dense_feedback_v01_validation/validation.json`；完整架构对比：`results/dense_feedback_v01_validation/architecture_comparison/dense_feedback.md`。
- 历史run的B8 H2对比：`results/dense_feedback_legacy_b8_h2/dense_feedback.md`；B512最终结果对比：`results/dense_feedback_legacy_b512/dense_feedback.md`。历史摘要缺失的详细数据与元信息按unavailable处理。
- Dense Feedback、Kimi hybrid Pareto及trace导出相关测试合计32项通过。这些是仿真器结果与报告的验证，不是真实GPU性能测量。
