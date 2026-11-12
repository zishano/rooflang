# PP/EP/Attention DP/TP/DCP联合枚举（hybrid-v3）

固定的是Kimi-K3、GB300共8卡、Decode，PP与EP已不再固定为1与8。

## 枚举规则

- PP取8的约数：1、2、4、8；每stage GPU数为G=8/PP。
- 当前EP覆盖整个stage，EP=G。因此得到PP1/EP8、PP2/EP4、PP4/EP2、PP8/EP1。
- 每个stage内部满足Attention DP×TP=G；TP取G的约数，DCP取TP的约数。
- Batch必须能被Attention DP整除。默认从B=ADP开始，独立翻倍直到OOM；可用`--hybrid-batch-sizes`指定有限列表。
- 各stage采用相同attention布局；93层按层数均分，未枚举非均匀层分区或各stage不同TP/DCP。EP不是stage之外另乘一层GPU。

| PP | EP/stage GPU | 层数分区 | B8拓扑数 | B1拓扑数 |
|---:|---:|---|---:|---:|
| 1 | 8 | 93 | 10 | 4 |
| 2 | 4 | 47,46 | 6 | 3 |
| 4 | 2 | 24,23,23,23 | 3 | 2 |
| 8 | 1 | 12,12,12,12,12,11,11,11 | 1 | 1 |
| 合计 | 共8卡 | 93层 | 20 | 10 |

每个context默认共20条hybrid batch扫描序列，最终case数取决于各策略OOM的位置。显式指定B1/B8时为30个case。workload以脚本参数为准。启用legacy时保留其旧扫描策略和batch增长规则。合法配置仍可能OOM；不能把枚举成功当作资源可行。最新batch规则详见[Hybrid batch自动扫描说明](方案A_Hybrid_batch自动扫描说明.md)。

PP2/EP4例子：GPU0–3负责层0–46，GPU4–7负责层47–92。stage内可以A1/T4/C1、C2、C4，也可A2/T2/C1、C2，或A4/T1/C1。B1只允许A1的三种配置。

PP4/EP2例子：每stage两卡，B8允许A1/T2/C1、A1/T2/C2、A2/T1/C1。PP8/EP1每stage一卡，仅A1/T1/C1；没有跨stage DCP通信。

## 命令

查看全部合法case与每个case的层数分区，不运行仿真：

```bash
./run_kimik3_pareto.sh --parallel-families hybrid --dry-run
```

仅搜索128K/B8的PP2、PP4策略（6+3=9个case）：

```bash
./run_kimik3_pareto.sh --parallel-families hybrid \
  --workloads decode-128k --hybrid-batch-sizes 8 --pp-degrees 2 4
```

仅搜索PP2/EP4、TP4内所有DCP（B1/B8共6个case）：

```bash
./run_kimik3_pareto.sh --parallel-families hybrid \
  --workloads decode-128k --pp-degrees 2 --attn-tp-degrees 4 --hybrid-batch-sizes 1 8
```

默认目录为`results/kimi_k3_gb300_8gpu_hybrid_v3_pareto`。通过case_id版本hybrid-v3隔离旧的续跑与OOM记录。策略曲线标签包含PP、EP、ADP、TP、DCP。

## 布局和成本实现

`HybridConfig`增加PP分区校验。`optimize_model_hybrid_decode`为每层计算stage与stage内GPU组，attention collective仅在stage内参与，KDA state、MLA KV按所属stage驻留。

专家层权重只驻留在该层所属stage的EP GPU：每卡持有896/EP个专家，而不是全模型8卡平均分配每层。router/dispatch/combine、Dense/shared FFN及归一化均在所属stage的leader。embedding/token reader在stage0，输出AttnRes/final norm/logits/Sampling在最后stage。

跨stage的hidden和AttnRes residual-bank数据边插入显式Send，源/目标HBM分别位于两个stage，传输字节由原张量形状计算。不依赖零成本Spawn把数据“自动移动”到下一stage。状态持久化屏障通过控制依赖等待最终Sampling，状态tensor留在各自stage，不为完成通知搬运整份cache。

权重账本包含Attention DP副本，但不会在不同PP stage重复放置同一层。专家read_fraction使用stage内EP度数；仍沿用均衡路由近似。PP越大不代表一定更快：单步串行经过更多stage，每层能用的TP/EP卡更少，且存在显式边界通信；容量分布也取决于Dense层、输出头和分区位置。

## 计时解释

original/token-ready仍为单个完整decode图的端到端时间，state-ready包含状态完成。当前没有新增microbatch流水线执行引擎；elapsed/ideal-overlapped仍是旧评价器的stage瓶颈与理想重叠投影。record明确标记`pipeline_scope=single_wave; stage throughput/overlap are analytic projections`。

PP并发cache容量继续按旧评价器约定投影，不能据此宣称真实流水线调度已执行。比较实际单步耗时优先看`pareto_frontier_original.csv`与`pareto_strategies_original_*.png`；同一SLO下的稳定流水线吞吐需要另行验证。

现有stage span统计还可能包含完成屏障/持久化依赖造成的等待，因此不能把elapsed列直接当作纯算子服务时间，更不能仅凭该列推断充分填充流水线后的吞吐。本轮保留共同评价器口径，没有引入新的流水线调度优化。

## 验证

- 新增12项测试通过：10种PP2/4/8拓扑各执行八层仿真，检查stage内collective、专家owner及权重HBM、输出头位置、状态完成依赖；另验证第12层AttnRes block跨stage边界和完整枚举数量。
- 122项既有并行布局、集成和Pareto回归通过。
- 完整模型受限冒烟记录放在`results/kimi_k3_hybrid_v3_smoke/`，不运行默认90个hybrid case大扫。
- 三个完整93层/8K冒烟用例均成功：B8/PP2/EP4/TP4/C2为12.101859ms、200.778GB；B8/PP4/EP2/TP2/C2为19.800107ms、194.948GB；B1/PP8/EP1/TP1/C1为11.399112ms、196.418GB。时间为token-ready，显存为最高单卡HBM。这些用例负载/布局不同，仅用于链路验证，不据此排名。
- 完整图分别产生2、6、14次PP Send，与两个跨stage张量路径×(PP−1)一致。PP8用例再次提交显示0 ready，没有重复仿真；plot-only策略绘图成功。
- 冻结模型定义、dtype、硬件与runtime不改；无数值精度验证。已有snapshot缓存、均衡MoE路由、未校准DMA/launch成本限制继续有效。
