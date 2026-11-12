# 优化结果的逐层耗时、真实计算图与时间线分析工具包

本工具包保存 `analysis/h38_decode8k_b1_b8_b16` 的生成流程和脚本副本，便于给 Agent 一个新优化 run 后继续分析。原目录不改动。这里没有复制大型实验结果、源码快照、凭据或日志。

**可直接通用运行的是 `inspect_run.py`；`reference_h38/` 是历史脚本原样备份，不是任意 run 的一键报告生成器。** 原脚本的路径、版本名、负载、层编号、融合节点识别及部分叙述需要按新 run 适配。副本哈希见 `COPY_MANIFEST.json`。

## 1. 新目录怎样使用

在 rooflang 仓库根目录运行，只读取文件，不启动模拟器：

```bash
python3 tools/optimization_analysis/inspect_run.py \
  --run-dir /mnt/nvme1n1/data/lmk/PROJECT/TEST2/results/runs_kimi_k3_search_1111/run-20261110T061244Z-y0JEIi \
  --output-dir analysis/new_run_analysis_preflight
```

之后换 `--run-dir` 和一个尚不存在的 `--output-dir` 即可。输出：

- `inventory.json`：证据存在性、冻结声明、比较表字段与状态计数。
- `sample_pairs.csv`：decode-8k、B1/B8/B16 的原表行摘录，保留不同策略；不是已经审核的配对。
- `PREFLIGHT.md`：缺失文件及下一步检查项。

交给 Agent 的任务模板：

```text
请按 tools/optimization_analysis/AGENTS.md 和 README.md 分析以下 run。
RUN_DIR=<新 run 绝对路径>
OUTPUT_DIR=<新分析输出目录，不能覆盖已有结果>
比较对象：初始版本与已冻结交付版本；若没有冻结版，先报告版本候选及证据。
负载：decode-8k；batch：1、8、16；ADP1/ATP8/DCP8/EP8/PP1。
先完成证据检查、源码恢复计划和采集器适配，不运行模拟器。
列出需要重放的用例和成本，等待我确认后，再生成 report.html、
actual_graph/index.html、operator_views/index.html 以及原始证据、校验文件。
不修改或停止原自主优化 run，不沿用 H38 的固定性能结论。
```

如已明确授权重放，把最后的执行范围改为“允许在独立快照中重放所列用例”，Agent 才执行采集。仅检查已有结果不需要模拟器依赖；重放需要对应版本 rooflang 的 Python 环境；图形生成需要 matplotlib，布局需要 Graphviz 的 `dot`。不要临时升级原 run 环境。

## 2. report.html 是如何生成的

历史流程是：确定 initial/H38 源码 → 各重放 B1/B8/B16 → 收集逐层和逐 GPU 数据 → 与既有配对结果核验 → 构建 HTML。

| 脚本 | 输入和工作 | 输出 |
|---|---|---|
| `reference_h38/collect.py` | 指定源码，声明原始模型，应用 hybrid 优化与放置，运行 Simulator，读取 trace 和层边界 | 每个版本/batch 的 summary.json、layer_timeline.csv、operator_aggregates.csv、layer_1_events.csv、layer_3_events.csv |
| `reference_h38/build_report.py` | 读取六组采集结果、历史 matched_case_comparison.json，核对指标，拼接表格/SVG/说明 | report.html、comparison.csv、validation.json、timeline SVG、流程 drawio |
| `reference_h38/quantitative_costs.py` | 从事件与固定硬件/形状公式核对成本，供报告调用 | 公式说明、formula_validation.json |

历史采集器命令形状如下，**只能在确认适配完成后使用**：

```bash
python /分析工作区/collect.py \
  --source /独立快照/initial/rooflang --version initial --batch 1 \
  --out /分析工作区/data/initial_B1
```

优化版、B8、B16 各运行对应命令。`--source` 是名为 `rooflang` 的包目录，其父目录进入 `sys.path`；需记录实际导入模块 `__file__`，防止环境导入了另一份仓库。源码恢复不能只复制 candidates 的几个修改文件：必须按 manifest 在完整匹配源码上叠加补丁并验证哈希。

历史 collect 固定 context8192、GB300×8、ADP1/ATP8/DCP8/EP8/PP1、93层；L1/L3 是零基层编号，分别代表 KDA+MoE、MLA+MoE。改 batch 参数不会自动改变这些条件。

## 3. actual_graph/index.html 如何生成

| 顺序 | 脚本 | 工作 |
|---|---|---|
| 1 | `export_actual_graph.py --batch N --source PATH` | 调用 collect **再次仿真**；提取优化后真实 DAG 的 L1/L3 和边界，导出 actual_graph/B{N}_L{L}.json |
| 2 | `build_actual_drawio.py` | 读取六个 JSON，用 dot 布局，输出完整 SVG、drawio、coverage_validation.json |
| 3 | `build_compact_graph.py` | 生成紧凑预览及 actual_graph/index.html，保留完整版本，输出 display_manifest.json |

JSON 含节点ID、算子、设备/stream、张量shape/dtype/字节、权重/FLOPs、trace和依赖边。它来自优化后的 DAG，不是凭文字画示意图。融合 CostOp 仍是一个实际节点，不应人为展开成已执行的 kernel。

历史完整 drawio 有55页：导航1页、6个主图、48个专家细节页。紧凑版7页展示导航和6图，隐藏部分 GPU 和重复专家以便阅读；全图的覆盖校验 PASS 不表示紧凑预览画出了所有节点和边。原始 JSON 和完整图必须保留。

导出器目前固定输出版本为 h38，会覆盖相应采集目录；适配时改为明确的 candidate 标识，并使输出路径一致。紧凑构建器读取完整构建器中的辅助代码，两个文件必须成对保存。实际执行前检查所有 BASE/ROOT/RUN 常量，不直接在 reference_h38 中输出。

## 4. operator_views 及辅助脚本

`build_operator_views.py` 读取两版本×三个batch×两层的事件CSV，筛选GPU0，生成可筛选、缩放和点击的 `operator_views/index.html`，并调用上一级 `plot_two_lane_timeline.py` 生成静态图。

其辅助依赖为同目录的 `kernel_timeline_detail.py`、`timing_metrics.py`、`communication_metric_plots.py`，已全部复制。适配工作目录需保持这个相对结构，或显式修改 PLOT 路径。HTML 展示来自仿真 trace；不能描述成真实 GPU profiler 测量。

## 5. 新 run 必须改/核对的地方

1. **身份和输入**：原脚本固定历史 run `run-20261109T083536Z-JpVQiX`、initial/h38。build_report 的 ROOT 依赖旧目录深度，移到 tools 后不能照用。新 run 可能提供 CSV 而非 JSON 配对表；要按字段重建对齐逻辑。
2. **负载和策略**：context、batch、CP/DP、ADP/ATP/DCP、EP、PP/partition及内部KDA/专家策略都必须记录。新方案可能随 batch 选择不同分支，还要记录 branch_id、policy_hash、actual_passes。
3. **层边界**：新融合可能删除旧 timing landmark；不能用0填补。检查新图中真实依赖，必要时明确调整边界定义并验证总和。
4. **计费**：Original、StateReady、overlapped、preload、物理与投影HBM不可混用。PP>1需要适配 stage 分组，不能沿用 PP1 的8卡单stage指标调用。
5. **量化解释**：quantitative_costs 固定D7168、V163840、P8及带宽/算力；改模型、硬件、布局后必须重推。build_report 内的 H38 文字解释、收益和标签应由新证据替换。
6. **显示与覆盖**：时间窗口中的通信可能来自相邻层；保留 kernel_layer/clipped_by_window。GPU0图不是全8卡关键路径。

## 6. 正确解读与验收

- 每个成功采集的分段和应与 Original 对齐；缺 landmark 或负区间直接报错。
- 与原 raw 配对行逐项核验吞吐、Original、StateReady、HBM，并写误差；失败不能发布为已复现。
- 事件成本近似 `local=max(compute,memory)`，exposed network 为超出 local 的部分。彩色片段是成本归因，不代表GPU先计算后访存。
- overlapped 是评价器的重叠投影，不是已实现调度；吞吐改善可能伴随 Original 变差。两个指标都展示。
- 单点 DAG 不能证明收益归因；没有相邻版本/消融配对时标为“组合变化”，不虚构单项贡献。
- OOM、投影显存不可行、错误、缺测单列，不计算为加速百分比。
- 输出源码/脚本哈希、配置、实际命令、日志、raw引用/副本、验证结果，确保后续能追溯。

## 7. 本次给定的新 run

`run-20261110T061244Z-y0JEIi` 已有 `artifacts/delivery_freeze.json`、配对CSV及 `performance_report_20261111_full/`。冻结声明指向 `candidates/FINAL-H73-regime-delivery`，不是H38。

现有报告说明覆盖8k/16k；不能把未测32k等补成已知。新报告中有 Original 回退，应保留，不沿用历史H38“全部耗时降低”的叙述。优先核对现有证据后再决定需要哪些重放。示例检查结果见 examples 下的 inventory/PREFLIGHT；它只是文件清点，不代替原始数据审计。
