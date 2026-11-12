# 逐算子优化诊断

所有成本读取现有trace；不修改仿真或吞吐。累计服务时间、跨卡elapsed、活动区间并集不可相加为端到端延迟。

算子总数：99634；测量窗口内：97594。
无张量控制节点保留在operators/dependencies中，不误标为通信。

## Top-5 测量窗口算子

| ID | Layer | Device | Label | elapsed ms | compute服务ms | memory服务ms | network服务ms |
|---|---|---|---|---:|---:|---:|---:|
| 2224 | 0 | n0-nvidia-gb300-0 | StridedGemm | 0.06064087999999174 | 0.0015502147584 | 0.060640879999999994 | 0.0 |
| 98848 | unavailable | n0-nvidia-gb300-0 | Gemm | 0.03675545600001351 | 0.000939524096 | 0.03675545599999999 | 0.0 |
| 98849 | unavailable | n0-nvidia-gb300-1 | Gemm | 0.03675545600001351 | 0.000939524096 | 0.03675545599999999 | 0.0 |
| 98850 | unavailable | n0-nvidia-gb300-2 | Gemm | 0.03675545600001351 | 0.000939524096 | 0.03675545599999999 | 0.0 |
| 98851 | unavailable | n0-nvidia-gb300-3 | Gemm | 0.03675545600001351 | 0.000939524096 | 0.03675545599999999 | 0.0 |

## 如何据此选择改进

- 查看devices.csv、hbm.csv和weight_consumers.csv，寻找单卡权重驻留/读取与工作集中；热点累计量不自动等于吞吐瓶颈。
- 查看operators.csv的memory_service_ms及输入/输出字节，结合dependencies.csv识别可融合的同卡短链；权重读取不能随意省略。
- 查看communication.csv的参与卡、逻辑payload、算法传输量和网络耗时。普通算子的远程内存访问也可能有network成本，不能仅统计collective。
- post_dependency_gap_ms是实际开始到最晚前驱结束的非负差，可能包含stream排队/资源约束；不是已证明可消除的等待，也不是精确关键路径。
- 分片与控制依赖在profile.json的layouts/graph中；不同版本按layer/device/type/label汇总差异，不能把数字ID视为跨版本算子身份。
- 层和设备成本包含测量窗口内算子；服务成本来自整算子。若算子跨越窗口起点，服务成本不能精确拆成窗口内部分。
- 显存分类仅提供真实峰值、去重静态权重和已有state标签，Activation/Workspace生命周期仍unavailable。
- 效果用原始同case吞吐/延迟配对验证；需要的精确关键路径、因果归因、数值等价检查不由本诊断自动证明。

## 基线比较

operator_group_comparison.csv按层/设备/类型/标签聚合，新增/消失组不假造配对；layers/devices/hbm_comparison.csv提供对应层级差异。
配对是否满足固定策略/工作负载条件见profile.json中的comparison；策略不同的差异只能描述，不能作为固定策略改图收益。
