# 逐算子优化诊断

所有成本读取现有trace；不修改仿真或吞吐。累计服务时间、跨卡elapsed、活动区间并集不可相加为端到端延迟。

算子总数：687152；测量窗口内：685272。
无张量控制节点保留在operators/dependencies中，不误标为通信。

## Top-5 测量窗口算子

| ID | Layer | Device | Label | elapsed ms | compute服务ms | memory服务ms | network服务ms |
|---|---|---|---|---:|---:|---:|---:|
| 686366 | unavailable | n0-nvidia-gb300-0 | Gemm | 0.03675545600001351 | 0.000939524096 | 0.03675545599999999 | 0.0 |
| 686367 | unavailable | n0-nvidia-gb300-1 | Gemm | 0.03675545600001351 | 0.000939524096 | 0.03675545599999999 | 0.0 |
| 686368 | unavailable | n0-nvidia-gb300-2 | Gemm | 0.03675545600001351 | 0.000939524096 | 0.03675545599999999 | 0.0 |
| 686369 | unavailable | n0-nvidia-gb300-3 | Gemm | 0.03675545600001351 | 0.000939524096 | 0.03675545599999999 | 0.0 |
| 686370 | unavailable | n0-nvidia-gb300-4 | Gemm | 0.03675545600001351 | 0.000939524096 | 0.03675545599999999 | 0.0 |

## 如何据此选择改进

- 查看devices.csv、hbm.csv和weight_consumers.csv，寻找单卡权重驻留/读取与工作集中；热点累计量不自动等于吞吐瓶颈。
- 查看operators.csv的memory_service_ms及输入/输出字节，结合dependencies.csv识别可融合的同卡短链；权重读取不能随意省略。
- 查看communication.csv的参与卡、逻辑payload、算法传输量和网络耗时。普通算子的远程内存访问也可能有network成本，不能仅统计collective。
- post_dependency_gap_ms是实际开始到最晚前驱结束的非负差，可能包含stream排队/资源约束；不是已证明可消除的等待，也不是精确关键路径。
- 分片与控制依赖在profile.json的layouts/graph中；不同版本按layer/device/type/label汇总差异，不能把数字ID视为跨版本算子身份。
- 层和设备成本包含测量窗口内算子；服务成本来自整算子。若算子跨越窗口起点，服务成本不能精确拆成窗口内部分。
- 显存分类仅提供真实峰值、去重静态权重和已有state标签，Activation/Workspace生命周期仍unavailable。
- 效果用原始同case吞吐/延迟配对验证；需要的精确关键路径、因果归因、数值等价检查不由本诊断自动证明。
