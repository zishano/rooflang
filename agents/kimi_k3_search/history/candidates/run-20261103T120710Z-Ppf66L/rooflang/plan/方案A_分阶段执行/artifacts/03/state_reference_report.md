# 阶段03：状态依赖、仿真结果与交接

结论：**PASS，限用户指定的耗时仿真范围**。新增21项测试，第二阶段13项回归、既有模型3项配置/结构回归，共37项通过。两次两token小图仿真成功（预算2/12），无全模型仿真，无优化Agent，无提交推送。第二阶段交接源码hash全部兼容，阶段02实现未改动。

## 参考来源和没有验证的内容

本地依据：
- model.py::_build_kda：投影形状、beta FP32、state/conv形状、conv_w/conv_b/A_log/dt_bias。
- model.py::_build_layers：完整H*KDA_HD RMSNorm、输出gate和wo。
- model.py::_build_decode_cache_read / _build_cache_persistence_barrier：旧状态读取和新状态持久化边界。
- forward.py::KimiK3DeltaAttn：recurrent计算7*H*K*V+2*H*V，及卷积、Q/K归一化、gate预处理。
- forward.py::KimiK3DeltaAttnStateStore：只物化state/conv，输入是依赖、input_read_fraction=0。
- utils.py::gemm_scale_bytes：FP8 128×128 scale块。

上述源码是成本/结构定义，不是完整数值递推引擎。本轮按照用户“模拟不考虑精度，主要关注耗时”的范围更新，没有自创KDA数学递推或实现checkpoint验证。独立检查是索引重建、手算FLOPs/字节、状态数据边追踪和RMSNorm代数反例；**不能写成两次数值递推验证通过**。卷积buffer的head轴及完整读写已验证，内部历史槽位轮转沿用融合算子的opaque约定，未验证真实数值。

## 实际结果

计时起点是初始state/conv及两步外部hidden在HBM物化后的measurement_start。每步另有step_start；单元output-ready是wo/Reduce结束；state-ready等待所有rank的状态持久化和输出。下表为同一小图两个token分别测得的持续时间。

| 配置 | token 0输出 μs | token 1输出 μs | 每步state-ready μs | 最大单HBM峰值bytes |
|---|---:|---:|---:|---:|
| TP1 | 56.517891 | 56.517891 | 56.517891 | 451707672 |
| TP8 | 12.267255 | 12.267255 | 12.267255 | 57321876 |

TP8相对这个TP1单元对照约4.61倍；不等于完整模型TP8/DPA/DCP收益。KDA recurrent状态大小不随历史context增加，因此本阶段没有扫描8K/128K，也不能用该单元结果解释MLA长上下文收益。

两个配置均state-ready等于output-ready，原因是这些样本中状态写回先于输出结束，不是省略了状态等待。trace检查逐rank确认StateStore完成，再检查第二步开始不早于第一步state-ready。preload、wall与GPU模拟耗时分列在原始JSONL中；preload是HBM物化而非SSD加载，wall是宿主执行耗时。峰值含预加载源/目标及旧/新状态，不能当作稳态状态大小或整模型显存。

两个hidden输入是外部提供的不同token输入，预先物化以排除输入I/O；没有把本单元wo结果错误当作下一token该层hidden。下一token仍正确复用第一步的新state/conv。此设计验证跨token状态图接口，不构成整模型自回归执行。

## 复现

在仓库根目录使用现有虚拟环境（PYTHONPATH=..使其导入本TEST2仓库），无需安装或升级：

```bash
env PYTHONPATH=.. /mnt/nvme1n1/data/lmk/PROJECT/rooflang/.venv/bin/python -m pytest tests/unit_tests/programs/test_kimi_k3_kda_tp.py tests/unit_tests/programs/test_kimi_k3_dcp.py -q -p no:cacheprovider
env PYTHONPATH=.. /mnt/nvme1n1/data/lmk/PROJECT/rooflang/.venv/bin/python -m pytest tests/unit_tests/programs/test_kimi_k3.py -k 'config_matches or text_graph_layer_types' -q -p no:cacheprovider
env PYTHONPATH=.. timeout 120 /mnt/nvme1n1/data/lmk/PROJECT/rooflang/.venv/bin/python -m rooflang.programs.experiments.kimi_k3_kda_tp --tp 1 --steps 2
env PYTHONPATH=.. timeout 120 /mnt/nvme1n1/data/lmk/PROJECT/rooflang/.venv/bin/python -m rooflang.programs.experiments.kimi_k3_kda_tp --tp 8 --steps 2
```

small_graph_results.jsonl保留原始逐算子trace、源码hash、preload、HBM峰值、两步计时；tests.log保留实际测试输出。仿真前两次沙箱启动失败发生在Python执行前，不计入Simulator.run预算，之后受限小图成功。

## 范围限制与后续交接

- 仅B1、TP1/8、1或2个token的KDA单元；normalized hidden到wo输出，不含输入norm、AttnRes、残差、MLA、MoE、输出头。
- 连续token使用独立外部hidden输入；只验证状态跨步依赖，不是整模型自回归生成。
- 无数值KDA引擎；state_store继承仓库融合成本约定，未验证真实递推、卷积槽位数值轮转或checkpoint精度。
- HBM峰值含preload物化与显式旧/新状态双缓冲；无跨步权重重复驻留。
- runtime现有多卡CommKernel按网络流量计费，不单独计DMA端点HBM读写；逻辑端点字节另列账本。网络数值为既有模型预测，不是NCCL实测。
- Reduce采用专用子类计完整50176次加法，但时间仍沿用collective瓶颈近似；trace会在8个参与设备重复展示同一collective，不能将它们相加作全局FLOPs。
- 无真实kernel launch/占用率、FP8缩放计算额外校准；沿用forward.py的融合KDA与激活FLOPs。
- 仅KDA单元相对TP1对照；没有完整模型TP8或最佳DPA的端到端比较，不能宣称方案A性能目标达成。

阶段04必须接入完整输入归一化、残差/AttnRes、MLA与MoE布局；保持state-ready与output-ready双指标。阶段02是attention core而非完整MLA，同样需要补齐边界外操作。下一阶段允许开展性能仿真集成，不表示获得真实数值或实测性能认证。本次停止于阶段03。
