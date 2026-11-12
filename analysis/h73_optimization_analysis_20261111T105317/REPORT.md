# H73 优化结果证据分析与后续采集计划

来源：`/mnt/nvme1n1/data/lmk/PROJECT/TEST2/results/runs_kimi_k3_search_1111/run-20261110T061244Z-y0JEIi`
输出：`/mnt/nvme1n1/data/lmk/PROJECT/TEST2/results/runs_kimi_k3_search_1111/run-20261110T061244Z-y0JEIi/optimization_analysis_20261111T105317`

冻结版本：`candidates/FINAL-H73-regime-delivery`；指纹：`a41bb6940008abb19f2bb58ec5afeb762f511bbb77370b92612fb2db5c262215`。
本次只读既有数据，没有运行仿真。没有生成新的真实 DAG 或逐层 trace。

## 1. 固定配置原始结果复核

decode-8k，CP1/DP1/ADP1/ATP8/DCP8/EP8/PP1，partition=[93]。吞吐单位 tokens/s/GPU，延迟 ms，HBM 十进制 GB。

|Batch|初始→最终吞吐|吞吐提升|Original 初始→最终|Original 变化|StateReady 初始→最终|投影峰值HBM 初始→最终|
|---:|---:|---:|---:|---:|---:|---:|
|1|27.3699 → 86.9691|+217.7548%|5.0656 → 2.8174|-44.3821%|5.0656 → 2.8174|214.0130 → 188.9487|
|8|132.5192 → 252.9382|+90.8691%|8.2792 → 7.6914|-7.1001%|8.2792 → 7.6914|214.5314 → 183.0849|
|16|182.4643 → 262.2035|+43.7013%|11.9519 → 14.6244|+22.3602%|11.9519 → 14.6244|215.1239 → 186.9044|

Original变化正数表示变慢。overlapped吞吐是评价器的理想重叠投影，不能等同于单次执行加速。B16应明确保留延迟回退。
所选6条原始记录复核：6/6通过（四项指标、配置和源码指纹）；不代表全量2424行已审计。

## 2. 实际策略与结构差异

### B1: `history.tiny_owner_hbm.state_peer_4.expertpeer_8_112.rotate8`

实际passes：`projection_columns, expert_bundle, share_broadcasts, mla_output_bundle, kda_projection_bundle, moe_local_combine, mla_query_bundle, kda_output_bundle, uneven_mla_columns, mla_subset_broadcast, mla_input_bundle, expert_owner_bundle, distributed_KDA_norm, peer_kda_state, peer_expert_8_112, layer_rotation_block8, history_dcp_bundle, history_kda_stagewide, history_moe_adds`。

### B8: `history.low_owner_dram4.state_peer_4.expertpeer_16_112`

实际passes：`projection_columns, expert_bundle, share_broadcasts, mla_output_bundle, kda_projection_bundle, moe_local_combine, mla_query_bundle, kda_output_bundle, uneven_mla_columns, mla_subset_broadcast, mla_input_bundle, expert_owner_bundle, expert_dram_1_28, distributed_KDA_norm, peer_kda_state, peer_expert_16_112, history_dcp_bundle, history_kda_stagewide, history_moe_adds`。

### B16: `history.bulk_eep_ep_etp1.state_peer_4`

实际passes：`projection_columns, expert_bundle, share_broadcasts, mla_output_bundle, kda_projection_bundle, moe_local_combine, mla_query_bundle, kda_output_bundle, uneven_mla_columns, mla_subset_broadcast, mla_input_bundle, expert_dram_1_56, distributed_KDA_norm, peer_kda_state, history_dcp_bundle, history_kda_stagewide, history_moe_adds, history_expert_tp_1, history_merge_output`。

策略代码依据：evidence/policy.py 的 select_independent 与 select。B≤7选择tiny owner HBM；8–13选择部分专家DRAM放置；B≥14在PP1/2/4加入history_expert_tp_1与history_merge_output。B1还启用跨层block8轮换，B1/B8有不同份额的peer专家权重；本组B1/8/16均沿用小batch的peer KDA状态规则。

共同方向包括投影分片、专家/投影局部组合、共享广播、DCP组合和KDA布局。这里只核对实际passes及选择代码，尚未重建DAG验证每个pass的具体节点和字节变化；不能把累计提升拆成各pass的独立贡献。

## 3. 源码完整性与恢复

清单核验 112 项，失败/缺失 0 项，详见validation.json。
initial_source仅保存部分文件，candidate也是覆盖文件。后续恢复候选时用本run的rooflang作为基础，仅在freeze source_hashes逐项匹配后叠加候选；初始版还需核对protected_hashes及初始兼容性报告，不能假定未列出的辅助代码天然等价。此次未恢复或导入任何源码，也未认证未登记文件。

## 4. 覆盖、限制与现有profile

比较表共2424行，按比较类型/context/状态/显存可行性分组在coverage.json；不能把初始→最终和父版本→最终混算。
交付声明覆盖decode-8k/16k；父版本为独立I54。历史经验贡献需用parent_to_candidate原始配对验证，不以初始累计收益代替。本次聚焦三个固定配置，不重新声称全域最优或完整搜索。

冻结声明中的profile列表见evidence/delivery_freeze.json。目标8k B8 ATP8/DCP8在profile列表内，B1/B16不在该列表内；不因此断言整个run绝无其他trace。已有profile要核对源码hash、配置、生成脚本后才可复用，不能拿B128或ADP8的profile解释本组B1。

## 5. 后续可执行采集计划

1. 在独立analysis目录重建initial/final两个rooflang包，保存完整manifest和实际导入路径。先解决validation中的失败项及初始源码兼容性。
2. 复制工具包collect.py并适配固定配置、版本标签、输出路径及H73层边界。检查policy调用入口，确认actual_passes与本次六条raw一致。
3. 首先重放两版本B1作冒烟；通过后补B8/B16。默认六次全模型重放；若图导出仍调用collect会多三次，应改为复用当次graph/trace。运行成本以B1实测wall time估计，不预先保证耗时。
4. 每次同时保存层分段、各GPU事件与L1/L3实际优化图。验证Original分段和、StateReady、四项raw指标、完整图覆盖。失败时停止对应报告，不填零或沿用H38数据。
5. 基于新数据生成report.html、actual_graph/index.html、operator_views/index.html。移除H38固定文字、带宽公式及旧路径；紧凑图隐藏项单列。

本轮停止于既有数据分析。按工具包README的默认流程，重放仿真另行授权；因此尚无新的逐层归因、完整图或算子时间线。
