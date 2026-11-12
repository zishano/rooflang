# 阶段01审计与候选契约

日期2026-10-29。状态PASS（用户调整后的耗时仿真范围）；数据审计通过。数值精度验证不再是前置门槛，没有新增仿真或功能修改。

## 事实与代码依据

audit.json保存全部原始记录的分组边界、三种计时及合并前沿、文件hash和源码函数行号。438条唯一记录，388成功、50 HBM OOM、无error。全部GB3008 decode。8K/16K/32K/64K/128K均有10种旧布局，PP1的batch最小8；batch1仅PP8。根前沿35点全CP1。当前源码新增按CP绘图、launcher续跑逻辑，不能沿用昨日的源码版本归因。

历史精确CLI、源码hash、依赖锁、逐case trace、真实checkpoint数值参考缺失。当前启动脚本只说明当前默认配置，不能证明历史配置。CSV字段核对与前沿复算不等于历史代码可复现。

关键证据（行号及完整hash另见audit.json）：

- optimization.py:281 `_validate_args`：旧cp*dp==ep、ep*PP==n_gpus及batch整除约束。741 `optimize_model_cluster_decode`仍按batch切KDA，不能删除断言即支持batch1。
- split.py:362 `head_split`缺Kimi分支；101 `_context_split_attn_decode`使用Broadcast/Reduce且141把kv_transform_tokens除以n。
- forward.py:374 `KimiK3MlaAttn`只给FLOPs/字节；kv_transform_flops将Q吸收与V输出投影合并计费，未给出数值执行。
- model.py:219 `_build_mla`输出BF16、KV FP8、KV-B FP8及scale；305 `_build_kda`的state与卷积轴；497输出norm跨H*K；610专家使用分数token。
- optimization.py:315 `_set_expert_weight_read_fraction`是均衡期望，不是真实低batch路由；454专家映射使用远端HBM，不能再重复计费同一流量。
- forward.py:656 `KimiK3DeltaAttnStateStore`仅依赖/写回成本，不执行递推；model.py:796持久barrier有done输出，未必被输出集合视为terminal无输出Nop。
- simulator.py `run`按(memory,weight_id)去重；`_base_times`以具体端口计本地/远端字节，集合通信通过transferred_bytes计网络，因此单改input_bytes属性未必改变实际访存。
- comm.py `AllToAll`的total_bytes需使用每rank payload，网络是P*(C-1)/C；本地pack必须另有普通kernel计费。
- utils.py `gemm_scale_bytes`：FP8为128×128块，FP4沿K每32元素；split必须保留原scale索引，不得重新量化。门控StridedGemm须保持gate/up成对索引。
- run-agent.sh:285整仓只读，286/287只放开optimization和experiments。当前续跑不等于阶段调度。entrypoint仍codex update，不满足冻结工具链需求。

## 分组契约

A*T=8，C整除T，H整除T，B整除A，EP8。首版只允许A1/T8/C1或C8；不要求B整除C或T。

rank=a*T+t；g=floor(t/C)，c=t%C。request集合为a的B/A请求；DCP组g负责连续H*C/T heads；rank最终负责t的连续H/T heads。KV位置p归c=p%C；不同g复制完整逻辑KV。

对于B1/H96：

| rank | 最终head | C1 KV | C8 KV | 专家owner集合 |
|---|---|---|---|---|
| 0 | 0–11 | 全部p | p%8=0 | 0–111 |
| 1 | 12–23 | 全部p | p%8=1 | 112–223 |
| 2 | 24–35 | 全部p | p%8=2 | 224–335 |
| 3 | 36–47 | 全部p | p%8=3 | 336–447 |
| 4 | 48–59 | 全部p | p%8=4 | 448–559 |
| 5 | 60–71 | 全部p | p%8=5 | 560–671 |
| 6 | 72–83 | 全部p | p%8=6 | 672–783 |
| 7 | 84–95 | 全部p | p%8=7 | 784–895 |

C8每rank扫描96 heads、1/8 context，merge后只留12 heads；C1每rank12 heads、完整context。EP复用这些GPU，不能再乘8。A2/T8、C3/T8、B1/A2都必须拒绝。

## 候选数学空间：latent合并，禁止混用128维计费

选择512维latent partial。对每head先将非位置Query通过K-B吸收为512维，加64维位置Query；本地score与softmax、加权latent得到z_r[512]和lse_r。跨rank按LSE加权合并z，再通过V-B投影到128维。线性投影与加权求和在实数域可交换；这不保证量化舍入后等价。

初版Q吸收按最终12 heads在本rank计算一次，再显式AllGather组所需absorbed Q；不采用复制Q投影优化。C8以BF16 absorbed Q候选时，每rank拥有12*576*2=13824字节，完整110592字节；通信需独立计费。其转换位置是否与真实FP8路径一致是阻塞项，不能当已确认事实。

每rank Q吸收FLOPs=2*B*12*128*512=1572864；merge后V投影同值。两项不随C除；扫描才按L/C减少（同时query heads随C增大）。因此不能套用旧kv_transform_tokens/C。FP8权重不改变，KV-B驻留按最终12 heads切片：512*12*(128+128)=1572864字节，96个ue8m0 scale。采用Q吸收后Gather不必复制该权重。

## packed布局和生命周期

候选partial FP32、LSE FP32、最终输出BF16，内部FP32不能被解释为checkpoint精度已验证。每目的rank块先按[b,12,512]排列z，再[b,12]排列LSE；C8块大小24624字节，块d偏移d*24624，LSE位于块内24576。每rank P=196992字节。接收顺序[source,b,12,512]及[source,b,12]，仅沿source归并。

每rank发/收远端172368字节，组总发送1378944字节，组总收等量但不得把send+recv作为单向瓶颈再乘2。C1无DCP A2A。

保守峰值：partial+LSE P、独立send P、独立recv P、merge latent24576、最终输出3072、merge权重384，共619008字节；不含Q、KV、权重及其他层激活。不假定alias或原地覆盖。pack本地读P写P，recv由merge直接读取；若额外unpack复制应另计，不能同时声明view与copy。

KV preload在测量前，C1每rank576L字节、全组8份；C8每rank576*n_owned字节、全组1份。L非8倍数使用真实owned长度，空片lse=-inf、z=0。全空输入拒绝，不能NaN掩盖。

## 数值验收候选（结果产生前固定）

将输入和权重先按同一冻结dtype解释，完整与分片参考必须使用同一份量化后数据。FP64 oracle只验证数学变换；相对L2误差分母max(norm(reference),1)，并检查max绝对误差。

- FP64全量对FP64分片：rtol=1e-10、atol=1e-12，稳定softmax、有限有界fixture。
- FP32 partial/LSE合并对FP64：相对L2<=5e-5，max绝对误差<=5e-5*max(1,max|reference|)。这是数值单元工程阈值，非模型质量承诺。
- BF16最终输出对同一FP32完整结果cast BF16：相对L2<=1e-2，max误差<=2e-2*max(1,max|reference|)，依据BF16约0.39%单位舍入及累积留量；不采用逐位相等要求。
- 覆盖固定seed 0/1/7，局部最大值相差80、正负抵消、L<C、非整除L、显式mask、head顺序重排。任何失败停止定位，不修改容差。checkpoint质量、FP8真实kernel误差独立验收，以上不能代替。

## KDA及层间保守约定

leader拥有完整hidden、norm、AttnRes bank、Dense/shared FFN、router及输出头；attention投影head切分，wo行切后Reduce回leader。KDA norm Gather完整H*K再执行全向量RMSNorm，不能local norm。state/conv_state轴1，conv_w/conv_b的head轴1，其余参数按真实轴；每请求每head只写回一次。

每request仅leader发一次dispatch，EP8专家全驻留；低batch先保留旧均衡期望标签，不拿分数token模型证明真实tail latency。SiTU权重两半成对切，scale按原量化块引用；weight_id包含layer、port、slice、布局版本。

## 计时契约v1

保留旧latency：output_end-measurement_start，output集合来自Sampling和无输出Nop；preload是read_input开始前；post-output是图尾减output_end。elapsed按输出祖先的stage最早开始/最晚结束；overlapped扣min(local,exposed network)为理想上界；wall是主机时间。

新记录同时输出token-ready、state-ready，后者等待全部必需state/conv和当前KV生成依赖；不把有输出的持久barrier漏掉。单步下一次可启动时间用state-ready。未实现append就标snapshot single-step，不声称连续decode。kv_cache_hbm_gb是最大单HBM的标记总量（含KDA），不能当纯MLA或全机总和。

## 交接决定

用户于2026-10-29明确本次模拟不考虑精度，主要关注模型耗时。此前因数值边界不明而PARTIAL的记录保留为历史判断；按新范围，数据审计、结构和候选成本契约满足阶段01验收，状态更新为PASS，next_stage_allowed=true。这不是补做了数值验证或证明原精度一致。

上文数值容限和数值参考改为可选辅助，不作阶段验收要求。冻结计费约定：FP8权重/KV、BF16 absorbed Query和最终输出、FP32 latent partial/LSE及merge；相同基线与候选遵守同一约定。量化scale继续计入存储，转换有成本则显式记录。归一化统计依赖、状态写回、LSE合并和投影工作量不可省略。当前契约允许耗时原型，不等于真实kernel精度或耗时得到验证。本次不运行阶段02。
