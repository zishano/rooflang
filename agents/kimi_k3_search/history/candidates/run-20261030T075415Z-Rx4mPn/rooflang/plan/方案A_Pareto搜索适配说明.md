# Kimi-K3 TP/DCP Pareto搜索适配

> **更新：已扩展为hybrid-v2。以下初版B1/B8、仅TP8/DCP1/8的说明保留为历史记录。当前默认枚举TP∈{1,2,4,8}及DCP|TP，Attention DP=8/TP；B1有4组、B8有10组，每个context共14个case。默认目录为`results/kimi_k3_gb300_8gpu_hybrid_v2_pareto`。当前用法与验证见[TP/DCP枚举扩展说明](方案A_TP_DCP枚举扩展说明.md)。**

日期：2026-10-29。入口仍为仓库根目录`run_kimik3_pareto.sh`。

## 搜索范围

默认同时启用两类策略：

| family | 配置 | batch规则 |
|---|---|---|
| legacy | 原CP/DP/EP/PP配置，均匀PP分层 | 保持原有合法batch起点及翻倍直到OOM |
| hybrid | GB300×8、Decode、A1/TP8/EP8/PP1、DCP1或8 | 只枚举已验证的B1/B8，不自动翻倍 |

当前没有实现TP2/TP4、DCP2/DCP4或hybrid B2/B4/B16及以上，CLI会拒绝这些hybrid参数。`--batch-multipliers`只控制legacy；hybrid使用`--hybrid-batch-sizes`。`--max-batch-size`对两类都起上限过滤作用。若指定`--pp-degrees`，启用hybrid时必须包含1。

默认workload仍是decode-32k/64k/128k，worker默认降为1，可用WORKERS覆盖。默认输出目录改为：

`results/kimi_k3_gb300_8gpu_hybrid_pareto`

这样避免与旧历史结果混跑。默认组合dry-run有30个legacy batch扫描起点及12个hybrid显式case；legacy之后还会继续增长，**42不是完整仿真总次数**。

## 使用示例

先检查范围，不执行仿真：

```bash
./run_kimik3_pareto.sh --dry-run
```

仅搜索新的四种hybrid组合（每个context各4个点）：

```bash
./run_kimik3_pareto.sh --parallel-families hybrid
```

在128K、PP1、batch不超过8的范围内，对照旧策略和新策略：

```bash
./run_kimik3_pareto.sh \
  --workloads decode-128k --pp-degrees 1 --max-batch-size 8
```

只跑B8、DCP1/DCP8并单独保存：

```bash
./run_kimik3_pareto.sh \
  --parallel-families hybrid --hybrid-batch-sizes 8 \
  --dcp-degrees 1 8 --workloads decode-128k \
  --output-dir results/kimi_k3_hybrid_b8_128k
```

从已有结果重绘，包括固定batch：

```bash
./run_kimik3_pareto.sh --plot-only --plot-batch-sizes 1 8
```

上述重绘要求结果中确实存在对应batch。只使用旧策略：追加`--parallel-families legacy`。

## 输出和指标

- `raw_results.jsonl`、`all_points.csv`：全部实际记录，包括OOM/error。
- `pareto_frontier.csv`、原有`pareto_*.png`：延续原工具对original/elapsed/ideal-overlapped候选合并的绘图行为；不能把理想重叠曲线当作实际调度性能。
- **`pareto_frontier_original.csv`**：仅original计时、两类策略合并后的前沿。
- **`pareto_strategies_original.csv`和`pareto_strategies_original_*.png`**：仅original计时，分别展示legacy、TP8/DCP1、TP8/DCP8前沿，适合评估策略差异。
- 固定batch子目录也生成original策略图。

横轴tokens/s/user表示单请求token速率，纵轴tokens/s/GPU表示总吞吐除以GPU数量。固定batch和GPU数时，两者成比例，前沿可能仅剩最快点；只有两个已验证hybrid batch时，hybrid曲线比较稀疏，这是当前能力范围，不是漏跑。

新记录带`parallel_family`、`attn_tp`、`dcp`、`token_ready_ms`、`state_ready_ms`；hybrid另带路由近似和snapshot缓存标签。hybrid中的cp=1/dp=1为旧字段占位，实际布局必须读family/attn_tp/dcp，不能套CP×DP=EP旧断言。点标签显示TP/DCP；旧CP分组图明确排除hybrid，避免DCP8混入CP1。

## 续跑和失败隔离

旧case_id保持兼容。hybrid追加`hybrid-v1:tp8:dcp1`或`dcp8`，sweep key也包含family/TP/DCP；续跑和OOM cutoff不会跨策略污染。hybrid执行完B1/B8即停止，不会自动提交B16。所有失败点不参与前沿。

本轮更新了Pareto评价器源文件，因此阶段04历史manifest中的该文件hash与当前版本不同是预期变化；没有回写阶段04的历史数据或冻结指纹。当前适配以第四阶段模型构图为基础，复用原评价指标，并新增状态完成指标。

## 本轮验证

- 85项测试通过，包含旧搜索器回归，以及hybrid枚举、非法配置、独立key、OOM隔离、B8续跑保留、两次4层真实run_case和绘图测试。
- 旧测试中两个已有过期断言同步到当前行为：32K/128K工作负载已存在；点标签已包含完整并行配置。
- 默认dry-run：30个legacy扫描起点+12个hybrid有限case。
- 通过真实脚本、多进程worker执行一个完整93层B1/8K/DCP8冒烟case：status=ok，token-ready=5.065583892825063ms、peak HBM=214.013019044GB，与阶段04对应值一致。
- 再次运行同命令：0 ready，未重复计算。plot-only及固定B1绘图成功。
- 实际冒烟结果：`results/kimi_k3_hybrid_pareto_adapter_smoke/`。

只执行上述适配验证，没有启动默认大范围扫描，没有启动优化Agent。均衡MoE路由、无真实KV append及未校准硬件kernel等阶段04限制继续有效。
