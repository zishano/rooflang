# Hybrid batch自动扫描与并行关系

## 本次行为

每种hybrid拓扑从全局batch=Attention DP（ADP）起步，成功后翻倍，直到仿真返回OOM。执行错误也停止该策略，避免无界重试；错误不能解释为容量上限。其他策略继续。

仅枚举Kimi-K3、GB300八卡、Decode。PP=1/2/4/8，对应EP=8/4/2/1；每个workload有20条拓扑扫描序列，而不是20个最终测试点。各策略独立记录和续跑，已有B1/B8记录时会先补B2/B4，再从B16继续；已有OOM记录是该策略的batch截止点。保留hybrid-v3标识，因为已有B1/B8的模型表达未改变。

```bash
# 用户自行运行：所有hybrid拓扑，每条从合法起点翻倍到OOM
./run_kimik3_pareto.sh --parallel-families hybrid --workloads decode-128k

# 有限范围检查
./run_kimik3_pareto.sh --parallel-families hybrid --workloads decode-128k --max-batch-size 256

# 指定有限batch列表，按ADP整除规则筛选，不自动扩展
./run_kimik3_pareto.sh --parallel-families hybrid --workloads decode-128k --hybrid-batch-sizes 1 2 4 8 16
```

`--batch-multipliers`指定相对合法起点的有限倍数，对legacy和hybrid均生效；`--hybrid-batch-sizes`优先覆盖hybrid的倍数列表。`--max-batch-size`对所有列表施加上限；单独指定上限时采用现有legacy的有限枚举规则：2的幂倍数加上不超过上限的最大合法batch（因此最后一点可能不是前一点的两倍）。所有模式遇到OOM都会截断该策略。

## 约束不是五个参数相乘

当前实现满足：

```text
GPU总数 = PP × EP = PP × ADP × AttentionTP = 8
DCP整除AttentionTP
batch整除条件：batch % ADP == 0，batch >= ADP
本地attention batch = batch / ADP
```

EP覆盖一个流水段的全部GPU。该段做attention时按ADP分成多个TP组：ADP组处理不同请求，每个组内TP GPU协同处理同一批请求。DCP是在TP组内进一步划分MLA历史KV位置，复用这些GPU，不额外乘卡数。当前TP组中的DCP子组数为TP/DCP；这是该实现的布局限制，不是所有推理系统必须遵守的普遍定律。

PP切分模型层；每段持有自己的层和专家权重。跨段传hidden与AttnRes residual-bank。没有在本次改动中加入流水线microbatch调度。

MLA在DCP>1时使用组内Q AllGather、局部attention、携带partial output/LSE的packed All-to-All和softmax merge。DCP=1没有KV位置分片；MLA的压缩KV在TP ranks之间存在重复。KDA使用head/TP分片和状态更新，不使用MLA的KV位置DCP。不同请求的KV/state按ADP归属分开。

## ADP8/TP1/DCP1/EP8/PP1

- PP1：93层属于一个流水段，该段占用GPU0–7。
- ADP8：attention有8个请求组。B8时每卡一个请求，B16时每卡两个；B1不合法。
- TP1：每个attention组只有一张卡，该卡处理自己请求的全部attention heads，无组内TP切分。
- DCP1：每个请求的MLA历史KV不按位置跨卡分片，没有DCP merge通信。
- EP8：同一批GPU切换到MoE工作时分布专家权重，每层896个路由专家按每卡112个放置。每个token仍由路由选择专家，不是全部专家一起计算；模型采用均衡路由成本近似。

当前集成图在段leader上执行公共部分，通过request_scatter送入ADP组，attention完成后request_gather回leader，再衔接残差、FFN和MoE路由/dispatch/combine。因此ADP8不是8份完整模型独立部署，DCP1也不代表全模型没有通信。MLA的部分前置投影仍在公共路径；不能声称整个attention相关计算都已经按ADP均匀分布。

同一段的8卡同时承担attention布局和专家布局，不需要8×8张卡。

| PP | EP | ADP | TP | 可选DCP | 默认batch序列 |
|---:|---:|---:|---:|---|---|
| 1 | 8 | 8 | 1 | 1 | 8,16,32,… |
| 1 | 8 | 4 | 2 | 1,2 | 4,8,16,… |
| 1 | 8 | 2 | 4 | 1,2,4 | 2,4,8,… |
| 1 | 8 | 1 | 8 | 1,2,4,8 | 1,2,4,… |
| 2 | 4 | 4/2/1 | 1/2/4 | 分别整除TP | 分别从4/2/1开始 |
| 4 | 2 | 2/1 | 1/2 | 分别整除TP | 分别从2/1开始 |
| 8 | 1 | 1 | 1 | 1 | 1,2,4,… |

因此B1可以测试PP1/EP8/ADP1/TP8下的DCP1/2/4/8，而不能测试ADP8。legacy中的CP×DP=EP没有被简单改名：hybrid使用ADP×TP=EP，DCP嵌套在TP内。

## 实现入口和验证边界

- `programs/experiments/find_pareto_frontier.py::enumerate_cases`：按ADP生成合法batch起点或有限列表。
- 同文件`_pending_sweeps`、`_run_parallel`：按策略分组、续跑补缺、逐次翻倍和OOM/错误终止；允许legacy增长而hybrid使用有限列表。
- `programs/models/kimi_k3/hybrid.py::HybridConfig.validate`：允许任意正整数batch，保留布局与整除校验；`expand_batch`沿用既有batch成本扩展逻辑。
- `optimize_model_hybrid_decode`：按流水段与ADP/TP分组放置计算，建立请求scatter/gather、专家路由及PP Send。
- `programs/experiments/kimi_k3_hybrid.py`：单case入口同步解除仅B1/B8的CLI限制。

本轮仅检查枚举、调度、续跑、参数与脚本语法；未运行新的模型仿真或Pareto搜索。调度单元测试使用模拟OOM和模拟worker错误，不是实测显存容量或性能证据。真实OOM点、延迟和最优策略由用户运行后的结果确定。
