# 阶段03：KDA TP布局与成本接口

日期：2026-10-29。实现入口：`programs/models/kimi_k3/kda_tp.py::build_kda_tp`。固定GB300Cluster(nvl_scope=8,n_nodes=1)，B1，TP8；TP1仅作为同单元未切分对照，硬件对象仍为8卡，只有rank0工作。支持1/2个token，不接受其他batch/TP或prefill。

## 边界与流程

输入：leader上的已归一化hidden[1,1,7168]和每rank旧state/conv。输出：leader完整wo[1,1,7168]，以及各rank新state/conv。没有实现输入attn_norm、残差、AttnRes、FFN或完整层。

hidden Broadcast→各rank Q/K/V、beta、gate列分片；leader f_a→Broadcast→各rank f_b列分片；本rank recurrent KDA→state_store，attention输出Gather到leader→完整RMSNorm→Scatter→同head sigmoid_mul→wo行分片→Reduce到leader。后续残差/AttnRes可接收完整hidden，但本阶段不执行它们。

## 逐张量索引

rank r拥有head[12r,12(r+1))，扁平head维对应[1536r,1536(r+1))。`layout_slice`返回原张量轴与索引：

| 张量 | 完整形状 | head所在轴 | 每rank形状 |
|---|---|---:|---|
| Q/K/V/g/gate | [1,1,12288] | 2（展开128维） | [1,1,1536] |
| beta | [1,1,96] | 2 | [1,1,12] |
| state | [1,96,128,128] | 1 | [1,12,128,128] |
| conv_state | [1,96,3,128,4] | 1 | [1,12,3,128,4] |
| conv_w | [3,96,128,4] | 1 | [3,12,128,4] |
| conv_b | [3,96,128] | 1 | [3,12,128] |
| A_log | [96] | 0 | [12] |
| dt_bias | [96,128] | 0 | [12,128] |

12种张量用唯一整数索引填充，按上述轴拆开、重拼后与完整索引逐元素一致。没有把flattened投影、state和conv权重当成统一dim。当前仅B1，拒绝多request输入；不声称验证了batch>1隔离。

## 投影、scale、权重身份

原权重按[K,N]组织。Q/K/V/gate分N列，f_b分N列，beta分head列；wo分K行，最后对完整D维部分和归约。f_a只在leader完整计算。所有FP8切边为128的倍数，因此`projection_slice`给出原始scale块区间，不重新量化或重新分配数值scale。beta用BF16，无量化scale。本路径没有SiTU门控up投影，不能把其他FFN的SiTU切法套进来。

weight_id包含KDA0、算子、TP布局、rank和port；相邻token使用同一ID以复用驻留。同布局不同rank的权重ID不重叠。单元全组权重与scale合计444738328字节，其中FP8 scale 27032字节；TP1/TP8守恒。TP1单元权重可装入一GPU不代表完整模型也可以。

## 归一化与输出

`model.py::_build_layers`使用_make_norm(B,S,H*KDA_HD)，本原型保持leader上的12288维RMSNorm，不允许local RMSNorm替代。测试使用各head组幅值1至8的反例，验证局部norm与全局norm不同；还检查每个rank的attention都是global_norm的祖先。

gate与norm结果使用相同head切片，wo输出完整7168维部分和。专用KdaOutputReduce仅修正本原型的加法计数为7×7168=50176，不改公共Reduce或runtime。Reduce网络仍用现有瓶颈近似，不代表具体NCCL算法。

## 状态和HBM

state每rank393216字节，conv每rank36864字节，合计430080；每token全组读旧状态3440640字节、写新状态3440640字节。recurrent承担计算和旧状态读，StateStore只承担新状态写，不再重复读attention输出。旧、新是不同buffer，保守保留到本token输出，单rank双份860160字节；初始HBM物化也可能同时持有源/目标。

每rank state_lifetime的控制依赖与leader输出共同构成state_ready。下一token必须等待state_ready，并通过数据边读取同rank上一token StateStore的state/conv输出。测试沿数据边追溯来源，防止仅有barrier控制边而仍读取初始状态。

## 通信计费与边界

每token：hidden Broadcast 14336字节；f_a Broadcast 256字节；norm Gather/Scatter各24576字节完整向量（远端21504）；wo Reduce每rank14336字节部分和。详细全组流量及network transferred_bytes分开保存在cost_checks.json。collective trace对每个参与GPU有记录，不能按这些重复记录累加全局FLOPs/载荷。

现有runtime::_base_times对多卡CommKernel不单独计DMA端点HBM访问；本实现没有改runtime，逻辑流量和缓冲仍显式存在，但该耗时项属于共有模型误差。后续评价需披露或在允许范围内统一完善所有基线，不能只为候选删除或增加计费。无真实kernel launch、占用率或通信标定。
