# 阶段04集成接口与验证边界

## 实现入口

`programs/models/kimi_k3/hybrid.py::HybridConfig`与`optimize_model_hybrid_decode`是独立入口，旧CP/DP/EP入口与参数含义不变。初版显式支持B1/B8、A1/T8、C1/C8、EP8、PP1，拒绝其他组合。没有假装旧Pareto脚本支持新参数。

独立驱动`programs/experiments/kimi_k3_hybrid.py`实际提供`--mode hybrid|dpa --batch 1|8 --context N --dcp 1|8 --run-id ID`。默认93层；`--layers 4|13`仅用于明确标记的fixture。DPA模式只接受B8/C1，复用旧CP1/DP8/EP8优化器。

## 图替换和保留

原始`model.declare_model`仍声明全部93层、embedding、AttnRes、Dense/shared FFN、latent adapters、router、896专家/层、final norm/logits/sampling。只替换attention区域：

- KDA：在原attn_norm与wo边界接入阶段03的单步TP8图；所有Q/K/V/g/beta/gate投影、全局RMSNorm、状态写回与wo Reduce保留。
- MLA：保留原wq_a/q_norm及wkv/kv_norm/current-KV sink；wq_b与output_gate按12heads列分片；接入阶段02core；输出按head施加gate，wo行分片并Reduce回leader。Q与输出形状转换用显式本地copy计费，未假定免费融合。
- 残差和AttnRes始终得到leader完整hidden。13层fixture覆盖Dense KDA、MoE KDA、MLA、层11→12的AttnRes block边界。
- Dense/shared FFN、router、latent adapters、输出头在leader，专家EP8分布，每个MoE层仅一个dispatch/combine，不因TP复制路由。

每层替换前后分别检查权重与scale字节精确相等；完整图再按(memory,weight_id)检查物理驻留。96个head按8卡切分，专家每rank112个，无offload或改变dtype。embedding与logits保持原来的两个独立权重身份。

## B8适配

冻结阶段02/03原语文件不修改。每次新建B1成本图后，`expand_batch`显式扩展激活/状态的batch、M/B、FLOPs与通信字节，权重及scale不变。MLA packed `[destination,6156]`变为`[destination,B*6156]`；接收首维仍是source。每destination内部按batch、head排列partial与LSE。B1的算子含义不变，B8只是同一batch计算的工作量扩展，不能据此宣称实现了真实batched kernel。

专用BatchedOutputReduce对输出部分和计B×7×7168次加法，沿用冻结Reduce的通信近似。所有设备使用默认stream，无新增重叠策略或查询复制优化。

## EP放置修复及作废fixture

初次4层fixture发现Placement再次设置kernel device不会自动迁移已设置的权重内存。初始全部leader放置会使专家计算在owner GPU而权重仍在leader，错误扩大远端读取与leader容量。已在第一次placement前设置每个专家的owner，测试同时断言device、权重HBM、dispatch输出及combine输入均对应owner。

`fixture-b1-c8`保留为诊断记录，**不得用于性能比较**。修复后的`fixture-b8-c8-fixed`为13层B8验证。所有full-*完整模型记录均在修复后产生。

## 状态、缓存和计时

preload将历史MLA KV、KDA state/conv从preset SSD物化到owner HBM，与旧decode入口同类处理，发生在read_input测量起点之前；不是每token实际从SSD读取的服务策略。KDA旧、新buffer保守共存到整步Sampling完成；新state、conv与MLA KV由global completion barrier持有。旧/新状态的显式共存会使新路径容量更保守，不能与旧DPA的释放策略等同。

当前token的MLA wkv/kv_norm工作保留，但没有真实append/量化写入历史cache，输入context明确为snapshot历史KV。这是完整93层单步成本图，不是完整多步推理引擎。

- token-ready：最后Sampling结束减measurement_start。
- state-ready：全部持久化及本步输出完成；新路径取full_state_ready，旧DPA保守取完整图尾。
- original latency：复用旧评价器Sampling+无输出Nop集合；另列state-ready避免遗漏有输出的持久化barrier。
- elapsed：复用旧GPU stage span计算，按PP1/8卡折回用户时间。
- ideal overlapped：旧评价器扣除理想重叠后的上界，不是新执行调度，不能用于声称实现重叠优化。
- preload和宿主wall分别报告。吞吐为B/token-ready秒，同batch吞吐提升与延迟下降分别计算。

## 已知仿真约束

保持FP8/BF16/FP32/FP4原成本参数，不验证checkpoint精度。多卡CommKernel依照现有runtime计网络瓶颈，不独立计DMA端点HBM访问。标量激活/softmax使用原型的FLOP近似，未标定kernel launch/占用率。

MoE沿用approximate_balanced_routing和分数token；完整驻留所有专家权重，但按期望激活比例计权重读取。固定route小参考检查dispatch/combine索引与加权重建；偏斜反例说明B1的16个route可全落同一rank，与平均2个/rank不同。因此结果不是实际低batch路由tail latency，也不能声称已覆盖偏斜负载。

完整case源代码hash、依赖版本和参数逐run保存。宿主运行时间不用于推理收益。输入实验仅选定两种batch和上下文，不证明全局Pareto最优或SLO吞吐最优。
