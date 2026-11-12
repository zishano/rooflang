# 8卡Attention TP/DCP枚举扩展（hybrid-v2）

> **已升级hybrid-v3：PP/EP不再固定。默认枚举PP1/EP8、PP2/EP4、PP4/EP2、PP8/EP1，再枚举stage内ADP/TP/DCP。当前每context为B1的10个+B8的20个case。本文保留v2开发记录，最新说明见[PP/EP联合枚举](方案A_PP_EP联合枚举说明.md)。**

## 当前规则与数量

固定GB300×8、Kimi-K3 Decode、PP1、EP8。Attention DP记作A，TP记作T，DCP记作C：

- A×T=8；T必须整除96个head；C必须整除T。
- B必须能被A整除，每组处理连续B/A个请求。
- DCP复用TP组内GPU，不额外占卡；EP同样复用这8卡，不再乘以8。
- 当前batch支持范围仍为B1/B8，本轮扩展的是并行拓扑，不擅自扩展batch能力。

| Attention DP | Attention TP | DCP选项 | 拓扑数量 | B1 | B8 |
|---:|---:|---|---:|---|---|
| 8 | 1 | 1 | 1 | 不满足B%A=0 | 全部可枚举 |
| 4 | 2 | 1、2 | 2 | 不满足B%A=0 | 全部可枚举 |
| 2 | 4 | 1、2、4 | 3 | 不满足B%A=0 | 全部可枚举 |
| 1 | 8 | 1、2、4、8 | 4 | 全部可枚举 | 全部可枚举 |

共10种拓扑。B1有4个case，B8有10个case；默认32K/64K/128K共42个hybrid case。若同时搜索legacy，另有30个legacy扫描起点，其batch按旧规则继续增长；不能将起点数误当最终总实验次数。合法拓扑不等于任意context都不OOM。

例如B8/A2/T4/C2：GPU0–3处理请求0–3，GPU4–7处理请求4–7；每个T4组中形成两个C2子组。每rank最终负责24heads，每个C2子组扫描48heads的全部位置，其中每卡持有偶数或奇数位置。两个C2子组为不同head组复制KV。MLA merge后恢复各rank的24heads，再在T4组归约wo，最后把两个请求组输出Gather回全模型leader。

## 使用方法

枚举并打印所有hybrid case，不仿真：

```bash
./run_kimik3_pareto.sh --parallel-families hybrid --dry-run
```

在128K、B8上枚举全部10种拓扑并执行：

```bash
./run_kimik3_pareto.sh --parallel-families hybrid \
  --hybrid-batch-sizes 8 --workloads decode-128k
```

筛选TP2/TP4，分别枚举合法DCP：

```bash
./run_kimik3_pareto.sh --parallel-families hybrid \
  --hybrid-batch-sizes 8 --attn-tp-degrees 2 4 \
  --workloads decode-128k --dry-run
```

上例生成5个case。额外指定`--dcp-degrees 2`则生成TP2/C2和TP4/C2两个case。两类参数都是筛选条件，默认按GPU数的约数、TP的约数生成，而非写死候选清单。无效的TP/DCP组合和batch不能整除A的组合不会提交。

仅看TP8的全部DCP：

```bash
./run_kimik3_pareto.sh --parallel-families hybrid --attn-tp-degrees 8
```

输出目录：`results/kimi_k3_gb300_8gpu_hybrid_v2_pareto`。使用`--plot-only`重绘，original策略图标签为ADP/TP/DCP。case_id版本升级到hybrid-v2，避免把v1结果或OOM截止误用于新布局。历史结果/manifest没有回写。

## 实现和成本

- 新增`programs/models/kimi_k3/mla_parallel.py`：按真实T与C构图，每个C子组独立Q AllGather和packed AllToAll；C1无这两项通信。子组head/position索引不跨请求组。保留512维latent、FP32 partial/LSE、merge、转换及V投影成本。
- `kda_tp.py`增加TP2/TP4合法值，既有按H/TP切片的实现复用，组内全head RMSNorm保持不变。
- `hybrid.py`增加请求Scatter/Gather，各请求组映射到不同GPU子集。注意：只有attention采用A个请求组；FFN、router、AttnRes、输出头仍在完整hidden的leader边界，EP8仍仅一套专家。新A8/T1布局不能等同于旧全模型DPA8。
- 每个Attention DP组都驻留一套attention区域权重。物理权重总量应为原声明权重加上每层被替换attention区域权重×(A−1)，不能错误断言TP1和TP8总驻留相等。全局投影计算仍按原B个请求计，不因权重复制凭空乘A。
- 全组MLA KV字节为B×L×576×T/C；KDA state/conv总字节不随A/T改变。不同A组请求不重叠，KV和state归属一致。
- 缓冲按B/A扩展，packed布局保留destination/source轴，batch位于每个块内部。merge scratch同样保持source轴。
- 旧TP8/C1和C8的MLA算子计数、FLOPs、访存、权重、通信字节与阶段02原型逐项一致。

## 验证和限制

23项新增枚举测试通过：10种拓扑的head/scale/position归属与守恒、空位置片与非整除context、通信参与GPU子集、旧TP8成本兼容、默认case计数；每种拓扑都做4层B8真实Simulator验证，并检查Attention DP权重复制和状态归属。

120项相关回归通过（既有KDA、全模型集成fixture、Pareto执行与绘图、旧搜索器）。完整模型通过Pareto脚本另做受限冒烟验证，结果位于`results/kimi_k3_hybrid_v2_smoke/`。不运行默认全部42个新case或旧策略大扫，不启动Agent。

完整93层B8/8K冒烟结果：ADP2/TP4/DCP2为8.972594ms、最高HBM219.122GB；ADP8/TP1/DCP1为11.818865ms、最高HBM245.883GB，均为status=ok。两者不用于宣称最优，仅验证新增执行路径。重复提交已完成TP4/DCP2显示0 ready，无重复仿真；plot-only及固定B8策略绘图成功。

历史阶段03/04冻结hash与扩展后源码不同是预期变更。独立hybrid实验驱动现在接受`--attn-tp 1|2|4|8`和`--dcp 1|2|4|8`，会记录KDA扩展迁移，并按复制后的物理权重账本检查，不修改历史交接文件。

仍是耗时模型：不验证数值精度，MoE维持approximate_balanced_routing，当前KV为snapshot无实际append，通信DMA/launch等未标定。不声称所有拓扑都比TP8快，也不把小图结果称作完整模型性能。
