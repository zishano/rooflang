# 阶段03 Agent任务：KDA head/TP与状态一致性


> **2026-10-29 用户范围更新：以耗时仿真为目标。** 本说明优先于下文旧的数值精度验收条款。不要求checkpoint质量、FP8舍入一致性、数值误差容限或真实递推数值对照；这些不再是PASS或进入下一阶段的门槛，也不要求为此实现数值引擎。必须保留模型结构、张量形状、token/head/专家归属、状态读写依赖、必要操作、FLOPs/访存/通信/显存守恒检查。dtype仍是计算吞吐与字节计费参数，基线和候选使用同一约定；不以改变dtype或省略LSE/merge、投影、归一化、状态成本制造收益。数值参考为可选辅助，结果仅称仿真预测，不声称真实精度或实测性能已验证。各阶段原有功能范围、仿真预算、修改白名单及人工交接保持有效。本次范围更新不自动启动后续开发。


本任务仅负责KDA单元，不自动执行全模型集成。

## 目标、输入与门槛

仓库：`/mnt/nvme1n1/data/lmk/PROJECT/TEST2/rooflang`。先读取适用指令、dirty状态、00总设计、01契约和02handoff。前置PASS且hash兼容后，实现B1/T8的KDA head切分、正确全局归一化和状态写回。

重点代码：`model.py::_build_kda/_build_layers/_build_decode_cache_read/_build_cache_persistence_barrier`、`forward.py::KimiK3DeltaAttn/KimiK3DeltaAttnStateStore`、现有column/row split、模型测试。

## 权限

- 允许新增Kimi专用head/TP模块、必要的专用成本原语和局部测试。
- 可扩展02专用模块的公共布局接口，必须回归02契约。
- 产物写`plan/方案A_分阶段执行/artifacts/03/`。
- 禁止改Kimi config/dtype/数学语义、硬件、runtime成本、旧结果、旧CP校验和非默认stream；禁止全模型扫描、优化Agent、提交推送。
- 保留用户修改。若需要突破白名单，记录所需变更及原因后停止依赖工作。

## 具体任务

1. 逐张量定义head轴：Q/K/V/g扁平输出、beta、state、conv_state、conv_w/conv_b、A_log/dt_bias；用重建索引证明无遗漏无重复，不能按一个固定dim统一切。
2. 投影列分片与输出wo行分片；f_a可leader计算并广播，f_b按head切。为每个slice保留正确dtype、量化scale和weight_id。
3. KDA state/conv读、更新、写回在同rank同head。StateStore只是成本表达，不是数值递推；提供可信、标明来源的独立参考。若本地缺数学定义，不凭记忆编造KDA递推，可完成索引/成本测试但不能宣称数值通过。
4. attn_out_norm在现有模型是跨H*K的RMSNorm。初版Gather到leader使用完整norm再Scatter，显式计费；禁止各rank独立norm。分布式统计优化后置。
5. gate对应head切片与attention一一配对，wo部分和Reduce回leader，残差和AttnRes保持完整hidden布局。
6. 持久化barrier保留所有head的新state/conv，区分输入旧状态、写回新状态及是否双缓冲，禁止隐式漏掉占用。

## 正确性和成本检查

- head分片重拼与完整参考一致；至少两次连续递推验证新state供下一步使用；独立计算参考与仿真代价验证分开报告。
- 构造各head数值尺度不同的输入，确保独立局部RMSNorm反例被拒绝。
- 所有state元素恰有一个owner/一次更新；conv滚动状态正确，无跨request污染。
- 投影FLOPs总和、scale字节、权重驻留、state读写、Gather/Scatter/Reduce守恒。
- 若generic row/column split对量化块或SiTU配对不适用，采用专用索引或保守完整计算，不修改标准降低精度。
- 图和placement通过；02回归通过；不以吞吐数值作为正确性证明。

## 产物与验收

`artifacts/03/`：`layout.md`、`state_reference_report.md`、`cost_checks.json`、`handoff.json`及实际测试日志。

handoff包含status、scope、source_hashes、modified_files、commands、checks、known_limits、blocked_items、next_stage_allowed、budget_used。

PASS要求状态/归一化/投影单元通过，且明确参考来源与支持范围。仅形状和FLOPs检查通过则PARTIAL，不允许下一阶段声称语义已验证。全模型尚未完成。

## 预算与停止

估计3–6人日，最多12个小图仿真，每个120秒上限，0次全模型仿真。预算到期记录已完成/未完成，不追求全局最优。失败保留日志，不能通过删除状态依赖解决。完成后交接停止。
