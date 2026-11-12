# 阶段02 Agent任务：单层MLA DCP参考和成本原型


> **2026-10-29 用户范围更新：以耗时仿真为目标。** 本说明优先于下文旧的数值精度验收条款。不要求checkpoint质量、FP8舍入一致性、数值误差容限或真实递推数值对照；这些不再是PASS或进入下一阶段的门槛，也不要求为此实现数值引擎。必须保留模型结构、张量形状、token/head/专家归属、状态读写依赖、必要操作、FLOPs/访存/通信/显存守恒检查。dtype仍是计算吞吐与字节计费参数，基线和候选使用同一约定；不以改变dtype或省略LSE/merge、投影、归一化、状态成本制造收益。数值参考为可选辅助，结果仅称仿真预测，不声称真实精度或实测性能已验证。各阶段原有功能范围、仿真预算、修改白名单及人工交接保持有效。本次范围更新不自动启动后续开发。


这是后续开发任务提示词；仅执行本阶段，不自动集成完整模型。

## 目标与前置条件

仓库：`/mnt/nvme1n1/data/lmk/PROJECT/TEST2/rooflang`。

先读取适用指令、dirty状态、`plan/方案A_分阶段执行/00_总设计与事实审计.md`及`artifacts/01/{contract.md,cost_ledger.json,handoff.json}`。只有01为PASS、next_stage_allowed=true且当前相关源码与交接hash兼容时实施。源码变化先解释影响，不复用过期契约。

目标是一个真实8卡拓扑上的单层MLA模型，B1、T8、C1/C8，包含正确分片/merge参考和完整成本账本。不是93层实现，不宣称端到端加速。

## 允许与禁止修改

- 优先新增Kimi专用模块，例如`programs/models/kimi_k3/dcp.py`、专用成本原语模块和`tests/unit_tests/programs/test_kimi_k3_dcp.py`；名称为建议，可在首次实现时固定并记录。
- 可最小扩展`language/kernels/`中新原语及必要导出，不改其他模型的已有代价语义。
- 可新增独立小图驱动于`programs/experiments/`，必须明确其只测单层。
- 输出写`plan/方案A_分阶段执行/artifacts/02/`；新仿真输出不得写旧results目录。
- 禁止修改模型config、模型数学语义、dtype、GB300预设、runtime计费、旧通用head_split行为来凑结果；若框架必须改动才能正确表达，先给出局部补丁设计并报告BLOCKED，不偷偷越界。
- 禁止改旧CP参数含义、删除其校验、启动优化Agent、全模型大扫、提交推送、升级工具链或覆盖用户修改。

## 任务

1. 按01契约实现小张量高精度完整attention参考和DCP partial/LSE/merge参考。覆盖mask、非均匀logits、空分片、循环位置和所有head的重建。
2. 建立独立于代码实现公式的手算oracle，核对C1/C8的KV、Query、projection、partial、LSE、A2A、输出与缓冲生命周期。
3. 实现Kimi专用MLA head/位置分片；不得调用不支持Kimi的通用head_split。保留模型精度与scale；每个权重slice身份唯一，复制权重按不同HBM驻留计费。
4. 使用保守Q获取策略：head-sharded Q通过显式通信获得DCP组Query；若01选leader方案则精确计费并标注。Query投影复制属于后续增强，本阶段不同时改变策略。
5. packed A2A按目标head块发送，接收保留source维度；本地LSE merge后每rank H/8 heads。显式pack/unpack成本，不能用两个不同dtype通信却只算一次且忽略打包。
6. C1禁用无意义DCP通信；C8不能把新KV所有权误建成每步重新全量Scatter。preload单独记录。
7. 若当前absorbed MLA无法给出可信投影分摊，保留独立reference和成本问题，停止集成。不要直接把kv_transform_tokens除以8。

## 必须检查

- B1、H可被8整除，C1/C8输出及LSE符合01预定容限，测试失败不得放宽标准。
- C1/C8都计算相同全局heads/positions；KV大小按预期缩放，但投影不得遗漏。
- 传输dtype、FP32 LSE、输出转换和舍入位置可追踪；参考精度通过不代表真实FP8 checkpoint已验证。
- 手算每rank通信与group总通信，确认AllToAll.total_bytes采用正确约定，无乘8或除8错误。
- peak包括partial、pack send/recv、merge scratch、权重/scale；不复用缓冲可作为明确保守策略。
- graph/placement验证通过，通信依赖完整，双向流量和本地打包不漏算。
- 运行相关局部测试及与所改公共导出直接相关回归，不重复跑无关全套。

## 输出和验收

`artifacts/02/`：`reference_report.md`、`cost_checks.json`、`small_graph_results.jsonl`（仅实际运行才生成）、`handoff.json`。记录文件变更、命令、seed、dtype、误差、hash、图范围、计费假设、缺陷和预算。

handoff通用字段：status、scope、source_hashes、modified_files、commands、checks、known_limits、blocked_items、next_stage_allowed、budget_used。

PASS要求数值、归属、手算成本、小图结构和B1全部通过；速度没有提升仍可PASS。只完成参考则PARTIAL，明确未实现仿真原语或缓冲，不把它写成完整DCP。

## 预算和失败处理

8–12小时；最多8个单层小图仿真，每个超时120秒；0个93层仿真。时间或运行上限先到即停止，保留已完成产物和失败日志。

缺依赖先检查现有虚拟环境，不擅自安装。数据缺失不阻止独立数值验证，但不报告历史对比。正确性失败先定位，剩余预算不足则BLOCKED；不得减少context/head掩盖原配置错误。不得继续阶段03。
