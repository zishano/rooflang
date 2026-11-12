# 逐算子优化诊断

所有成本读取现有trace；不修改仿真或吞吐。累计服务时间、跨卡elapsed、活动区间并集不可相加为端到端延迟。

算子总数：91972；测量窗口内：90952。
无张量控制节点保留在operators/dependencies中，不误标为通信。

## Top-5 测量窗口算子

| ID | Layer | Device | Label | elapsed ms | compute服务ms | memory服务ms | network服务ms |
|---|---|---|---|---:|---:|---:|---:|
| 91573 | unavailable | n0-nvidia-gb300-4 | Gemm | 0.2990735360002145 | 0.120259084288 | 0.299073536 | 0.0 |
| 1021 | unavailable | n0-nvidia-gb300-0 | Embedding | 0.293830719999969 | 0.0 | 0.29383072 | 0.0 |
| 1113 | 0 | n0-nvidia-gb300-0 | StridedGemm | 0.061869680000003424 | 0.0248034361344 | 0.06186968 | 0.0 |
| 1114 | 0 | n0-nvidia-gb300-0 | Gemm | 0.031590199999976906 | 0.0124017180672 | 0.0315902 | 0.0 |
| 3118 | 3 | n0-nvidia-gb300-0 | fused_local_attention_pack | 0.02379571200022474 | 0.011052849561600001 | 0.023795712 | 0.0 |

## 如何据此选择改进

- 查看devices.csv、hbm.csv和weight_consumers.csv，寻找单卡权重驻留/读取与工作集中；热点累计量不自动等于吞吐瓶颈。
- 查看operators.csv的memory_service_ms及输入/输出字节，结合dependencies.csv识别可融合的同卡短链；权重读取不能随意省略。
- 查看communication.csv的参与卡、逻辑payload、算法传输量和网络耗时。普通算子的远程内存访问也可能有network成本，不能仅统计collective。
- post_dependency_gap_ms是实际开始到最晚前驱结束的非负差，可能包含stream排队/资源约束；不是已证明可消除的等待，也不是精确关键路径。
- 分片与控制依赖在profile.json的layouts/graph中；不同版本按layer/device/type/label汇总差异，不能把数字ID视为跨版本算子身份。
- 层和设备成本包含测量窗口内算子；服务成本来自整算子。若算子跨越窗口起点，服务成本不能精确拆成窗口内部分。
- 显存分类仅提供真实峰值、去重静态权重和已有state标签，Activation/Workspace生命周期仍unavailable。
- 效果用原始同case吞吐/延迟配对验证；需要的精确关键路径、因果归因、数值等价检查不由本诊断自动证明。
