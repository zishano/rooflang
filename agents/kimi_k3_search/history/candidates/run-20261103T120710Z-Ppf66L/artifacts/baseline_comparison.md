# 同配置基线对比

数据截点：2026-11-04T15:08:36.667019+00:00。候选 final-replay-e92504685dccfd62298bed404f5610d2e8ead1b204805452e6c191a1400801a1；初始固定为快照 fingerprint 59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f。父版本 P31-86f4ad1c-screen。

overlapped 为理想重叠仿真投影；不是实机加速或已执行调度。当前是检查点，未测/缺失不得当作完整验收。CSV 保留原始未舍入值、配置、contract、显存、hash和原始行。

## initial_to_candidate / table1_anchor

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 55dae5eca10078c0 | 8192 | 1 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 51182ca61582c1f5 | 8192 | 2 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 53226c4d2f88dc1e | 8192 | 4 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a70df9f723abbc2b | 8192 | 8 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→ok | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→{"physical_weight_slices": 2654686, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"} | True→True | 87.5066→193.666 | 121.316 | 87.5066→193.666 | 121.316 | 11.8189→6.43565 | 45.5476 | 11.8189→6.43565 | 45.5476 | 245.883→195.433 | -20.5178 |
| 44cfd28ec804bbb1 | 8192 | 16 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 67.5437→— | — | 135.087→— | — | 15.3672→— | — | 15.3672→— | — | 246.474→— | — |
| fe4e001fe94e424e | 8192 | 32 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 45.7552→— | — | 183.021→— | — | 22.4637→— | — | 22.4637→— | — | 247.656→— | — |
| d40a314836537a34 | 8192 | 64 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 30.5557→— | — | 244.446→— | — | 33.4282→— | — | 33.4282→— | — | 250.02→— | — |
| 25b250a8d61fe94f | 8192 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 28.4914→— | — | 455.862→— | — | 35.985→— | — | 35.985→— | — | 254.748→— | — |
| 2a4f94f69691f57b | 8192 | 256 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.1→— | — | 803.198→— | — | 41.0985→— | — | 41.0985→— | — | 264.204→— | — |
| 9757afca1c7fdcb9 | 8192 | 512 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 19.7918→— | — | 1266.67→— | — | 52.6961→— | — | 52.6961→— | — | 283.117→— | — |
| 25db81063b940e18 | 8192 | 1024 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / table2_strategies

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 25b250a8d61fe94f | 8192 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 28.4914→— | — | 455.862→— | — | 35.985→— | — | 35.985→— | — | 254.748→— | — |
| b447f1b464025e58 | 8192 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 29.7497→— | — | 475.995→— | — | 34.5248→— | — | 34.5248→— | — | 238.644→— | — |
| 3902918ba005de00 | 8192 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 29.8621→— | — | 477.794→— | — | 34.5775→— | — | 34.5775→— | — | 236.832→— | — |
| b4fdb75cc5cb3313 | 8192 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 30.3933→— | — | 486.292→— | — | 34.0316→— | — | 34.0316→— | — | 233.31→— | — |
| 704a384f795b265f | 8192 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 30.7229→— | — | 491.567→— | — | 33.8578→— | — | 33.8578→— | — | 229.686→— | — |
| 4d703009e0597286 | 8192 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→ok | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→{"physical_weight_slices": 2654686, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"} | True→True | 30.8378→37.0779 | 20.2351 | 493.405→593.246 | 20.2351 | 33.999→30.3456 | 10.7458 | 33.999→30.3456 | 10.7458 | 227.874→200.38 | -12.0655 |
| cb98423dcd8ac4b7 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 30.3507→— | — | 485.611→— | — | 34.5149→— | — | 34.5149→— | — | 236.079→— | — |
| 1b95b7100fab2274 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 31.1118→— | — | 497.789→— | — | 33.8881→— | — | 33.8881→— | — | 228.831→— | — |
| 713e8445f214f217 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 31.4521→— | — | 503.233→— | — | 33.8028→— | — | 33.8028→— | — | 225.207→— | — |
| bd6223ecb69b9941 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 31.4679→— | — | 503.486→— | — | 34.3118→— | — | 34.3118→— | — | 223.419→— | — |
| 6feee2f568165be3 | 8192 | 128 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 13.8571→— | — | 443.427→— | — | 59.5579→— | — | 59.5579→— | — | 229.078→— | — |
| b178f36b155f6f0f | 8192 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.1489→— | — | 452.765→— | — | 58.46→— | — | 58.46→— | — | 223.218→— | — |
| d7915d34830ade37 | 8192 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.2021→— | — | 454.467→— | — | 58.5174→— | — | 58.5174→— | — | 219.896→— | — |
| 90ba1eacaf191f43 | 8192 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.2461→— | — | 455.876→— | — | 58.3834→— | — | 58.3834→— | — | 225.8→— | — |
| ebf388f62524449d | 8192 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.4168→— | — | 461.337→— | — | 57.9878→— | — | 57.9878→— | — | 218.627→— | — |
| 97f17ceb00f22716 | 8192 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.4617→— | — | 462.775→— | — | 58.2702→— | — | 58.2702→— | — | 215.305→— | — |
| 4ecf307d01078158 | 8192 | 128 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.24013→— | — | 399.368→— | — | 106.704→— | — | 106.704→— | — | 226.075→— | — |
| 54ea741c91d1b09a | 8192 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.30467→— | — | 403.499→— | — | 106.121→— | — | 106.121→— | — | 228.677→— | — |
| 7a4898c0aee85a1d | 8192 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.32015→— | — | 404.49→— | — | 106.187→— | — | 106.187→— | — | 221.46→— | — |
| abbb1db4afdb3775 | 8192 | 128 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 2.40105→— | — | 307.335→— | — | 201.149→— | — | 201.149→— | — | 246.554→— | — |
| 78804e6a52ad01b7 | 8192 | 128 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.4778→— | — | 463.289→— | — | 58.2702→— | — | 58.2702→— | — | 227.901→— | — |
| c2335bc247f5e67c | 8192 | 128 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.4453→— | — | 462.251→— | — | 58.2702→— | — | 58.2702→— | — | 219.899→— | — |
| 3044176ff513660d | 8192 | 128 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 17.0427→— | — | 545.366→— | — | 58.2723→— | — | 58.2723→— | — | 224.477→— | — |

## initial_to_candidate / table3_contexts

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 25b250a8d61fe94f | 8192 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 28.4914→— | — | 455.862→— | — | 35.985→— | — | 35.985→— | — | 254.748→— | — |
| fd56b809cf4aa40f | 16384 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 28.3087→— | — | 452.94→— | — | 36.2115→— | — | 36.2115→— | — | 256.56→— | — |
| 0b75501b23f62f8d | 32768 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 504ff16eb235ad7f | 65536 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 80c9da3d011a27cc | 131072 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 8, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 8, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 55dae5eca10078c0 | 8192 | 1 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 51182ca61582c1f5 | 8192 | 2 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 53226c4d2f88dc1e | 8192 | 4 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a70df9f723abbc2b | 8192 | 8 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→ok | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→{"physical_weight_slices": 2654686, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"} | True→True | 87.5066→193.666 | 121.316 | 87.5066→193.666 | 121.316 | 11.8189→6.43565 | 45.5476 | 11.8189→6.43565 | 45.5476 | 245.883→195.433 | -20.5178 |
| 44cfd28ec804bbb1 | 8192 | 16 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 67.5437→— | — | 135.087→— | — | 15.3672→— | — | 15.3672→— | — | 246.474→— | — |
| fe4e001fe94e424e | 8192 | 32 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 45.7552→— | — | 183.021→— | — | 22.4637→— | — | 22.4637→— | — | 247.656→— | — |
| d40a314836537a34 | 8192 | 64 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 30.5557→— | — | 244.446→— | — | 33.4282→— | — | 33.4282→— | — | 250.02→— | — |
| 25b250a8d61fe94f | 8192 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 28.4914→— | — | 455.862→— | — | 35.985→— | — | 35.985→— | — | 254.748→— | — |
| 2a4f94f69691f57b | 8192 | 256 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.1→— | — | 803.198→— | — | 41.0985→— | — | 41.0985→— | — | 264.204→— | — |
| 9757afca1c7fdcb9 | 8192 | 512 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 19.7918→— | — | 1266.67→— | — | 52.6961→— | — | 52.6961→— | — | 283.117→— | — |
| 25db81063b940e18 | 8192 | 1024 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 8, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 8, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 32737f4fcd17e9c2 | 16384 | 1 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 811ea4a8c6c20c18 | 16384 | 2 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 63bda7dad0f6a52c | 16384 | 4 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f81e0225c0686757 | 16384 | 8 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 87.3984→— | — | 87.3984→— | — | 11.833→— | — | 11.833→— | — | 245.996→— | — |
| da9abb501d6eea89 | 16384 | 16 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 67.4148→— | — | 134.83→— | — | 15.3955→— | — | 15.3955→— | — | 246.7→— | — |
| 507bc75129977ef7 | 16384 | 32 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 45.637→— | — | 182.548→— | — | 22.5204→— | — | 22.5204→— | — | 248.109→— | — |
| 7e7baab4c86e4f12 | 16384 | 64 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 30.4503→— | — | 243.603→— | — | 33.5415→— | — | 33.5415→— | — | 250.926→— | — |
| fd56b809cf4aa40f | 16384 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 28.3087→— | — | 452.94→— | — | 36.2115→— | — | 36.2115→— | — | 256.56→— | — |
| 41ec874dc277c6a6 | 16384 | 256 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 344133, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 24.8178→— | — | 794.169→— | — | 41.5515→— | — | 41.5515→— | — | 267.828→— | — |
| f7541d0d5aab804c | 16384 | 512 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | oom→ok | None→{"physical_weight_slices": 2654686, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"} | None→True | —→27.1513 | — | —→1737.68 | — | —→45.2296 | — | —→45.2296 | — | —→239.87 | — |
| 6174753b3d1e3fae | 16384 | 1024 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 8, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 8, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 4280967adbe4e0dd | 32768 | 1 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 01d517d7c547d987 | 32768 | 2 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 306c98fd25e55ff0 | 32768 | 4 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| db0328977426b985 | 32768 | 8 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2ba7466a07c6d3c7 | 32768 | 16 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f6ba4fb2bba76d26 | 32768 | 32 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f645b0b8bf43921d | 32768 | 64 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0b75501b23f62f8d | 32768 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8e0f3cc97dedbc59 | 32768 | 256 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d017a42d96ed5f16 | 32768 | 512 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bcb9244d8276397c | 32768 | 1024 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 8, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 8, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 1a0e13e4c311fba8 | 65536 | 1 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dbd74c5ccb822cef | 65536 | 2 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e988565ba17e66dd | 65536 | 4 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b64efd3900ec6d8a | 65536 | 8 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a5542588dbc4fb2e | 65536 | 16 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d73a7f8383283ecc | 65536 | 32 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a092bacb5fb58c85 | 65536 | 64 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 504ff16eb235ad7f | 65536 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e1dfa155780ea5b8 | 65536 | 256 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 86a976b5a615a715 | 65536 | 512 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e6eb509c97488f13 | 65536 | 1024 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 8, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 8, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| fa87c97122799917 | 131072 | 1 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9498018fcd9d8480 | 131072 | 2 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d9679d7a839573b3 | 131072 | 4 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 64b6e62237510497 | 131072 | 8 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9c739d33465de318 | 131072 | 16 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 542de99b2bd028b2 | 131072 | 32 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ecada650e4cad66a | 131072 | 64 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 80c9da3d011a27cc | 131072 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a1a60f7508d09752 | 131072 | 256 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c69b01a26238c89c | 131072 | 512 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d13afa1223f590bb | 131072 | 1024 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| c674c8b15b37d5ac | 8192 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d9f89b95c5336bfe | 8192 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b51f50ff0f37229c | 8192 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 133.11→— | — | 66.5552→— | — | 8.23357→— | — | 8.23357→— | — | 227.728→— | — |
| 61bbf2e72f4c8ff5 | 8192 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 107.704→— | — | 107.704→— | — | 10.019→— | — | 10.019→— | — | 228.08→— | — |
| ecd40658fe082934 | 8192 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 77.8581→— | — | 155.716→— | — | 13.59→— | — | 13.59→— | — | 228.784→— | — |
| a34eeffdda29fe19 | 8192 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 50.0947→— | — | 200.379→— | — | 20.7318→— | — | 20.7318→— | — | 230.193→— | — |
| 8489f38ead33e80e | 8192 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 32.2892→— | — | 258.313→— | — | 31.7869→— | — | 31.7869→— | — | 233.01→— | — |
| b447f1b464025e58 | 8192 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 29.7497→— | — | 475.995→— | — | 34.5248→— | — | 34.5248→— | — | 238.644→— | — |
| 93ff5a33a6cb32b0 | 8192 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.7062→— | — | 822.597→— | — | 40.0006→— | — | 40.0006→— | — | 249.912→— | — |
| 9678d18180748430 | 8192 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 19.733→— | — | 1262.91→— | — | 52.3229→— | — | 52.3229→— | — | 272.449→— | — |
| 8c114596689ee390 | 8192 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 073563be895892c4 | 16384 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 16ceb6427af6845c | 16384 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dcfd17152cefd90a | 16384 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 132.86→— | — | 66.43→— | — | 8.24772→— | — | 8.24772→— | — | 227.841→— | — |
| 009caeaf32b2887d | 16384 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 107.376→— | — | 107.376→— | — | 10.0473→— | — | 10.0473→— | — | 228.307→— | — |
| b02e3d7402a6e981 | 16384 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 77.5164→— | — | 155.033→— | — | 13.6466→— | — | 13.6466→— | — | 229.237→— | — |
| 766b0b2a637bb322 | 16384 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 49.8121→— | — | 199.248→— | — | 20.8451→— | — | 20.8451→— | — | 231.099→— | — |
| ee785f8e743d237b | 16384 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 32.0548→— | — | 256.438→— | — | 32.0134→— | — | 32.0134→— | — | 234.822→— | — |
| 0dac8f903155b66c | 16384 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 29.3541→— | — | 469.666→— | — | 34.9778→— | — | 34.9778→— | — | 242.268→— | — |
| e194cba143270f38 | 16384 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.1211→— | — | 803.876→— | — | 40.9066→— | — | 40.9066→— | — | 257.16→— | — |
| 129238706bc70055 | 16384 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 19.0518→— | — | 1219.32→— | — | 54.1348→— | — | 54.1348→— | — | 286.944→— | — |
| 4e0f7de5f8c50ab5 | 16384 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 693c1aa8dac9862f | 32768 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 09d0a8349bd48127 | 32768 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5688c7ffbe975f38 | 32768 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2fa1f15368d35f49 | 32768 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3d85e809081630ec | 32768 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ae2385dd197a5a60 | 32768 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2dcbe934048e7ee3 | 32768 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 43e87adbe99c535c | 32768 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6fc7c90a309ec818 | 32768 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 297f71db75d2d4ff | 32768 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| df3a0a4fbad531b0 | 32768 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 158fc8caff8959c3 | 65536 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| efdbf08b1ea63966 | 65536 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 80c2d5f3e4aedfd9 | 65536 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 81302d99cebe097a | 65536 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 74d084078b84b104 | 65536 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dde9c5591aec4e11 | 65536 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ee1b653d6bb6a76d | 65536 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 813ff27978f773ec | 65536 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6f54ece45548acb0 | 65536 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6f1df9fe3c957682 | 65536 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5e426d2fbac72914 | 65536 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| c97d5c9d53f196f8 | 131072 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c4e930ed0333b0f3 | 131072 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e7f539c9f01ee810 | 131072 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6db1a688ee5fdf2f | 131072 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cf432ccd7da2d6ad | 131072 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ac9bf32b2ada5563 | 131072 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 30bed10ebf3d5262 | 131072 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 22f7d4168b092048 | 131072 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 18770dc6561b0d11 | 131072 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 72c11ca083c7a926 | 131072 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8a9ee4fa79bb76d6 | 131072 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 436fb7d09bf1d720 | 8192 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ab71cb4a6771d329 | 8192 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 597e10d078444dfc | 8192 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 133.18→— | — | 66.5902→— | — | 8.28171→— | — | 8.28171→— | — | 227.671→— | — |
| d585a8c085ea44f1 | 8192 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 107.796→— | — | 107.796→— | — | 10.0673→— | — | 10.0673→— | — | 227.967→— | — |
| 059f058234e753bd | 8192 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 77.9541→— | — | 155.908→— | — | 13.6386→— | — | 13.6386→— | — | 228.558→— | — |
| 8957bbac1574c1ba | 8192 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 50.1742→— | — | 200.697→— | — | 20.781→— | — | 20.781→— | — | 229.74→— | — |
| 376b22d0a726e6da | 8192 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 32.3553→— | — | 258.842→— | — | 31.8372→— | — | 31.8372→— | — | 232.104→— | — |
| 3902918ba005de00 | 8192 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 29.8621→— | — | 477.794→— | — | 34.5775→— | — | 34.5775→— | — | 236.832→— | — |
| 783ea9041cf577de | 8192 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.8745→— | — | 827.985→— | — | 40.058→— | — | 40.058→— | — | 246.288→— | — |
| 425572142d971289 | 8192 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 19.9322→— | — | 1275.66→— | — | 52.3896→— | — | 52.3896→— | — | 265.201→— | — |
| c2804483655e7d15 | 8192 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 5157ee9b4f6139a2 | 16384 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4afd317aa0f94132 | 16384 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 21299ef4ef45b7dd | 16384 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 133.055→— | — | 66.5275→— | — | 8.28879→— | — | 8.28879→— | — | 227.728→— | — |
| bd695becfdc4ac94 | 16384 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 107.631→— | — | 107.631→— | — | 10.0815→— | — | 10.0815→— | — | 228.08→— | — |
| c2aa4e692f65e39e | 16384 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 77.7825→— | — | 155.565→— | — | 13.6669→— | — | 13.6669→— | — | 228.784→— | — |
| 72750a1fc7f3952c | 16384 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 50.0321→— | — | 200.128→— | — | 20.8376→— | — | 20.8376→— | — | 230.193→— | — |
| 27ca68f41a056b6d | 16384 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 32.2372→— | — | 257.897→— | — | 31.9505→— | — | 31.9505→— | — | 233.01→— | — |
| 0f97b944ef16480b | 16384 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 29.6615→— | — | 474.584→— | — | 34.804→— | — | 34.804→— | — | 238.644→— | — |
| 2b44b764ad3e3412 | 16384 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.5748→— | — | 818.393→— | — | 40.511→— | — | 40.511→— | — | 249.912→— | — |
| 6390c8ad966e4587 | 16384 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 343305, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 19.5786→— | — | 1253.03→— | — | 53.2955→— | — | 53.2955→— | — | 272.448→— | — |
| 34db5e404c85f474 | 16384 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| e0133daaf2b0e323 | 32768 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9451ab25a198080b | 32768 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 915ab8b1e475ee6b | 32768 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0e38cde06d3209aa | 32768 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5f4064f4a0c9b642 | 32768 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4676b7527f18bd11 | 32768 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7959a476ebb2cf54 | 32768 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 14d896e0b435c790 | 32768 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 873b2746ba892867 | 32768 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f48e322f1cf2dfa1 | 32768 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3b750288946c5d44 | 32768 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 47a8b8d9434ed868 | 65536 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 80c048947c3e5416 | 65536 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ed0bf672c4e4a707 | 65536 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 64800e316b366586 | 65536 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 14546ff4d3cae2ea | 65536 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b995eb71bfb4ba29 | 65536 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d6723a24bc4522ac | 65536 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d90f3886bdcddd80 | 65536 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f4170dba1f64ff23 | 65536 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9ad1e40f0d4b16f6 | 65536 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0ba4ac3a7dbde474 | 65536 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| b703c9047e251a9b | 131072 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a92d9b863913217d | 131072 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 71a2a01a024063b5 | 131072 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bacf985969ded96a | 131072 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cf687e5af9dcd3d0 | 131072 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f20259b78f197979 | 131072 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 525a306dcd7112ef | 131072 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 03488e2b22349ff9 | 131072 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 23174fe7c0c43f28 | 131072 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 424f7d10d14270cb | 131072 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a6c47e984c3c61c8 | 131072 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 17e8c519c1ac1633 | 8192 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0828bdd0fdef9a3d | 8192 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 180.018→— | — | 45.0046→— | — | 6.23089→— | — | 6.23089→— | — | 218.651→— | — |
| de86094a7716eba0 | 8192 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 156.04→— | — | 78.0199→— | — | 7.13341→— | — | 7.13341→— | — | 218.883→— | — |
| ffde60eb754720a5 | 8192 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 122.093→— | — | 122.093→— | — | 8.93846→— | — | 8.93846→— | — | 219.349→— | — |
| c7c579cc52cf1c62 | 8192 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 84.9247→— | — | 169.849→— | — | 12.5486→— | — | 12.5486→— | — | 220.279→— | — |
| 05ed995e7df2f6f6 | 8192 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 52.7859→— | — | 211.144→— | — | 19.7687→— | — | 19.7687→— | — | 222.141→— | — |
| 35b01dbccf5276e5 | 8192 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 33.273→— | — | 266.184→— | — | 30.9804→— | — | 30.9804→— | — | 225.864→— | — |
| b4fdb75cc5cb3313 | 8192 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 30.3933→— | — | 486.292→— | — | 34.0316→— | — | 34.0316→— | — | 233.31→— | — |
| 5f3fb1591dc57c0a | 8192 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.9085→— | — | 829.072→— | — | 40.134→— | — | 40.134→— | — | 248.202→— | — |
| d5e10d7c4f987d2f | 8192 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 19.5356→— | — | 1250.28→— | — | 53.7094→— | — | 53.7094→— | — | 277.987→— | — |
| 49a0c68a35fc3f6c | 8192 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 2896e2fc59dc8a1f | 16384 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8ac4ea184597858d | 16384 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 179.561→— | — | 44.8902→— | — | 6.24504→— | — | 6.24504→— | — | 218.764→— | — |
| 2e5d03f6f3e2b924 | 16384 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 155.354→— | — | 77.6768→— | — | 7.16172→— | — | 7.16172→— | — | 219.11→— | — |
| a2a8f20873d14c96 | 16384 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 121.255→— | — | 121.255→— | — | 8.99508→— | — | 8.99508→— | — | 219.802→— | — |
| a9625426be8480a1 | 16384 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 84.1157→— | — | 168.231→— | — | 12.6618→— | — | 12.6618→— | — | 221.185→— | — |
| b2197d2dcc352091 | 16384 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 52.1623→— | — | 208.649→— | — | 19.9952→— | — | 19.9952→— | — | 223.953→— | — |
| d58e41ce771c5ac8 | 16384 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 32.779→— | — | 262.232→— | — | 31.4334→— | — | 31.4334→— | — | 229.488→— | — |
| a692112531045644 | 16384 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 29.5788→— | — | 473.261→— | — | 34.9376→— | — | 34.9376→— | — | 240.558→— | — |
| 1bf77cebecb7feff | 16384 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 24.7468→— | — | 791.897→— | — | 41.946→— | — | 41.946→— | — | 262.698→— | — |
| 329c2826e8de106d | 16384 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 24d9c2ccde7b0c46 | 16384 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 50a07a4183c40769 | 32768 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b4cab41313f22baa | 32768 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d2c07336373a6a64 | 32768 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6be2e405940bad9d | 32768 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 31efa39a995e114c | 32768 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0c6942b931bdc82d | 32768 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 48fa1d1ae215160a | 32768 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4b2329070c7c4ee0 | 32768 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2e086943a5cf43ff | 32768 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cd08ac049c16843f | 32768 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dfa916df42818ae2 | 32768 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 02b2971f8cef66b8 | 65536 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a8b3f299be8bade0 | 65536 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 96767f4436482d79 | 65536 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8c8a99e4f08135aa | 65536 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 996518576f362bc6 | 65536 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1928ed27da0279c8 | 65536 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 214b8292b0ed321c | 65536 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7b1cbdae476eb782 | 65536 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a29487ad1354523a | 65536 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 86378f600b5496c7 | 65536 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c2964003ecc40174 | 65536 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 745604e93d4cfb10 | 131072 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4c942c5b4c669aa2 | 131072 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fea0c721d189dde7 | 131072 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 69922d58d1c8ab0c | 131072 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ee90e06b52b5bfab | 131072 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7dbd8aa67bd93cf7 | 131072 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 121c7e948efe2e26 | 131072 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cbe01ad8d2300152 | 131072 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 73f1f7e801070885 | 131072 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4837db104cd42c8a | 131072 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| efb65146b3973693 | 131072 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| ecf072af3387b394 | 8192 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 431aff753ebbbad2 | 8192 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 180.197→— | — | 45.0493→— | — | 6.27542→— | — | 6.27542→— | — | 218.594→— | — |
| 9b653d466c867870 | 8192 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 156.309→— | — | 78.1545→— | — | 7.17448→— | — | 7.17448→— | — | 218.77→— | — |
| 34b748e8d4d81486 | 8192 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 122.423→— | — | 122.423→— | — | 8.97259→— | — | 8.97259→— | — | 219.122→— | — |
| 2b5e47c0f7c8812a | 8192 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 85.2442→— | — | 170.488→— | — | 12.5688→— | — | 12.5688→— | — | 219.826→— | — |
| a1e456c0db2a478e | 8192 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 53.033→— | — | 212.132→— | — | 19.7613→— | — | 19.7613→— | — | 221.235→— | — |
| 79d9be22d34b2f2e | 8192 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 33.4696→— | — | 267.757→— | — | 30.9175→— | — | 30.9175→— | — | 224.052→— | — |
| 704a384f795b265f | 8192 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 30.7229→— | — | 491.567→— | — | 33.8578→— | — | 33.8578→— | — | 229.686→— | — |
| 49e97364aaa0ba75 | 8192 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 26.3913→— | — | 844.522→— | — | 39.7384→— | — | 39.7384→— | — | 240.954→— | — |
| f8396a9950b6160f | 8192 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 20.0899→— | — | 1285.75→— | — | 52.8701→— | — | 52.8701→— | — | 263.49→— | — |
| e55aaa6966db6c89 | 8192 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| fff94d4329dd9911 | 16384 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9593c0432a419b95 | 16384 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 179.968→— | — | 44.9919→— | — | 6.2825→— | — | 6.2825→— | — | 218.651→— | — |
| 7220f503862e8444 | 16384 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 155.964→— | — | 77.9819→— | — | 7.18863→— | — | 7.18863→— | — | 218.883→— | — |
| 3869042c836a6096 | 16384 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 122→— | — | 122→— | — | 9.00091→— | — | 9.00091→— | — | 219.349→— | — |
| fa5d8aa010ec9d9e | 16384 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 84.8347→— | — | 169.669→— | — | 12.6254→— | — | 12.6254→— | — | 220.279→— | — |
| 75c74d3c1b478913 | 16384 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 52.7164→— | — | 210.866→— | — | 19.8745→— | — | 19.8745→— | — | 222.141→— | — |
| 0a1d47efe30fc7d4 | 16384 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 33.2178→— | — | 265.742→— | — | 31.144→— | — | 31.144→— | — | 225.864→— | — |
| 92403b88e5ff6957 | 16384 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 30.3012→— | — | 484.82→— | — | 34.3108→— | — | 34.3108→— | — | 233.31→— | — |
| 5777614e97168f43 | 16384 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.775→— | — | 824.801→— | — | 40.6443→— | — | 40.6443→— | — | 248.202→— | — |
| 7add2db86281c937 | 16384 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 19.3843→— | — | 1240.59→— | — | 54.682→— | — | 54.682→— | — | 277.986→— | — |
| 16a852c4a9953777 | 16384 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 8d2b7260009a2ac7 | 32768 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 608210226b7c853e | 32768 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3016770bbadea7ea | 32768 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 46b9376709d171b0 | 32768 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 126499b98b5e6871 | 32768 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 744ecc8bad2e5299 | 32768 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4be5437e4402ec5b | 32768 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c130bec54a43442a | 32768 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 90fff1be5d0d5ab1 | 32768 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| de17978ffd2a2c30 | 32768 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0a3dbc78ea36c479 | 32768 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| aa34c669b0bdfbce | 65536 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 22e64479af3afbaf | 65536 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 61caba7fc5303129 | 65536 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4a91bfce876c390a | 65536 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 621ef285ec00bd8e | 65536 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4dbf715ea4ff7f2d | 65536 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d543b2f2de6a33f6 | 65536 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 20dfdfd04a7d18f4 | 65536 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 34514de8413ca885 | 65536 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b4954c6a9748d70b | 65536 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ac631638a8329d5c | 65536 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| c99deda6d5478e46 | 131072 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8cb7bed61f32f72a | 131072 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c5a1ca9a0cb6e42e | 131072 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 94cfbb1ea8146cdf | 131072 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2c08c1db0287d6c8 | 131072 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 44a199a5760ca642 | 131072 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 62a043b78a5adb88 | 131072 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1cda7070498a9ff6 | 131072 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| aba4b4665021630b | 131072 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 81702c60b7b1eb3d | 131072 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7cc5f7459fe58593 | 131072 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| b352a7ef47dd0a63 | 8192 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b019024b055c6780 | 8192 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 180.259→— | — | 45.0647→— | — | 6.27763→— | — | 6.27763→— | — | 218.566→— | — |
| 7cee8ebe37640b20 | 8192 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 156.402→— | — | 78.2008→— | — | 7.17889→— | — | 7.17889→— | — | 218.713→— | — |
| db468a3474ed0d77 | 8192 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 122.536→— | — | 122.536→— | — | 8.98142→— | — | 8.98142→— | — | 219.009→— | — |
| 90e3a8cfc773d9c8 | 8192 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 85.3545→— | — | 170.709→— | — | 12.5865→— | — | 12.5865→— | — | 219.6→— | — |
| d89c4651a6e8c504 | 8192 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 53.1184→— | — | 212.474→— | — | 19.7966→— | — | 19.7966→— | — | 220.782→— | — |
| c92014b91524d5ed | 8192 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 33.5377→— | — | 268.301→— | — | 30.9881→— | — | 30.9881→— | — | 223.146→— | — |
| 4d703009e0597286 | 8192 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→ok | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→{"physical_weight_slices": 2654686, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"} | True→True | 30.8378→37.0779 | 20.2351 | 493.405→593.246 | 20.2351 | 33.999→30.3456 | 10.7458 | 33.999→30.3456 | 10.7458 | 227.874→200.38 | -12.0655 |
| 588ca22f9651f2d5 | 8192 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 26.5613→— | — | 849.962→— | — | 40.0208→— | — | 40.0208→— | — | 237.33→— | — |
| 7b26e713bab74a84 | 8192 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 20.2875→— | — | 1298.4→— | — | 53.435→— | — | 53.435→— | — | 256.243→— | — |
| 3febfa5af72d5d10 | 8192 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 5df75a0d297747f0 | 16384 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 21f96cc5f620ff88 | 16384 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 180.144→— | — | 45.036→— | — | 6.28117→— | — | 6.28117→— | — | 218.594→— | — |
| d2bd402cb989c229 | 16384 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 156.229→— | — | 78.1143→— | — | 7.18597→— | — | 7.18597→— | — | 218.77→— | — |
| fb440fd8db40c701 | 16384 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 122.324→— | — | 122.324→— | — | 8.99558→— | — | 8.99558→— | — | 219.122→— | — |
| 743e5cb5a1f2a5de | 16384 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 85.1487→— | — | 170.297→— | — | 12.6148→— | — | 12.6148→— | — | 219.826→— | — |
| df4aab315046e23e | 16384 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 52.9591→— | — | 211.836→— | — | 19.8532→— | — | 19.8532→— | — | 221.235→— | — |
| 1b99f3ea4d08ae40 | 16384 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 33.4108→— | — | 267.286→— | — | 31.1014→— | — | 31.1014→— | — | 224.052→— | — |
| f64bbfe48a0726dc | 16384 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 30.6239→— | — | 489.983→— | — | 34.2255→— | — | 34.2255→— | — | 229.686→— | — |
| af0e1f2c744b9fb8 | 16384 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 26.2455→— | — | 839.857→— | — | 40.4738→— | — | 40.4738→— | — | 240.954→— | — |
| 24af65db28f91385 | 16384 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 342891, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 19.9214→— | — | 1274.97→— | — | 54.341→— | — | 54.341→— | — | 263.49→— | — |
| 7ee0344cefacd0dd | 16384 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 9581972a0059114b | 32768 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c40c2c0b7c98bdda | 32768 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 675772e3f9c4f329 | 32768 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| efb32409cf3bf76a | 32768 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3faf4bd9d866ee99 | 32768 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0fc94aaea7f2dd1a | 32768 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d956d4cfbd4e3909 | 32768 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 79b3944ca845a048 | 32768 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fdaceff67f87ba4c | 32768 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e68fb5574820d079 | 32768 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1b599063c80afe4d | 32768 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 7f3236e6e1036dd2 | 65536 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f5cfd82ef413d355 | 65536 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9db10102665bc398 | 65536 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9a651f4d9ec509f1 | 65536 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c21f899cc5ed6f08 | 65536 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7027c3e8d8b805fc | 65536 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 27db2dcc6932e033 | 65536 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c3d05b30eb7b805a | 65536 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bab6cb8b508566cf | 65536 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f7d47cd756c71627 | 65536 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 96a3928f75bd4388 | 65536 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 0eca6420ddc2b004 | 131072 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e3aeabaca7a6c618 | 131072 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0cea4e8d58de87ad | 131072 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c7f8e04258363d61 | 131072 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 31a1812cb1fde985 | 131072 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4e28a9b5a61d6137 | 131072 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 35c594bff1f510b8 | 131072 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3ece04153bcf3f56 | 131072 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 32e4c3f4502dcfc4 | 131072 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 10e980bed20b24b9 | 131072 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 001dcf912d9952ce | 131072 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 1, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 0919c818b2986add | 8192 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 218.522→— | — | 27.3152→— | — | 5.01955→— | — | 5.01955→— | — | 214.112→— | — |
| bfd6966c9c2011ad | 8192 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 199.564→— | — | 49.8911→— | — | 5.4806→— | — | 5.4806→— | — | 214.285→— | — |
| 5fcdda8ed7d40a24 | 8192 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 170.058→— | — | 85.0291→— | — | 6.4027→— | — | 6.4027→— | — | 214.631→— | — |
| 800a5fc86d02ccba | 8192 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 131.248→— | — | 131.248→— | — | 8.24691→— | — | 8.24691→— | — | 215.323→— | — |
| 22ba3d206bd39b52 | 8192 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 90.0311→— | — | 180.062→— | — | 11.9353→— | — | 11.9353→— | — | 216.706→— | — |
| 9e807b2ac1ab8778 | 8192 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 54.4112→— | — | 217.645→— | — | 19.3122→— | — | 19.3122→— | — | 219.474→— | — |
| fbe92856623f43a3 | 8192 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 33.6785→— | — | 269.428→— | — | 30.8371→— | — | 30.8371→— | — | 225.009→— | — |
| cb98423dcd8ac4b7 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 30.3507→— | — | 485.611→— | — | 34.5149→— | — | 34.5149→— | — | 236.079→— | — |
| ba9095fbf84b68f8 | 8192 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.3424→— | — | 810.957→— | — | 41.8704→— | — | 41.8704→— | — | 258.219→— | — |
| 00399d26e5a92399 | 8192 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c9ef819f768217f5 | 8192 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 1, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 651d9bd972046b21 | 16384 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 217.848→— | — | 27.231→— | — | 5.0337→— | — | 5.0337→— | — | 214.225→— | — |
| 9b5d1bc3048f5aa4 | 16384 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 198.443→— | — | 49.6108→— | — | 5.50891→— | — | 5.50891→— | — | 214.511→— | — |
| a582611f9198ffb2 | 16384 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 168.436→— | — | 84.2181→— | — | 6.45933→— | — | 6.45933→— | — | 215.084→— | — |
| cd01685ff0dbf7d4 | 16384 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 129.325→— | — | 129.325→— | — | 8.36016→— | — | 8.36016→— | — | 216.229→— | — |
| 63679df47eedcc14 | 16384 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 88.2319→— | — | 176.464→— | — | 12.1618→— | — | 12.1618→— | — | 218.518→— | — |
| c8cbb623c20755d7 | 16384 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 53.1023→— | — | 212.409→— | — | 19.7651→— | — | 19.7651→— | — | 223.098→— | — |
| 0556d21b2a4be09d | 16384 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 32.6814→— | — | 261.451→— | — | 31.7431→— | — | 31.7431→— | — | 232.257→— | — |
| 723b120e6c61ead4 | 16384 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 28.7686→— | — | 460.297→— | — | 36.3268→— | — | 36.3268→— | — | 250.574→— | — |
| 99daff830839500a | 16384 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 23.2108→— | — | 742.745→— | — | 45.4943→— | — | 45.4943→— | — | 287.21→— | — |
| c4c716f42309dfa4 | 16384 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eecaa1de91111a22 | 16384 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 1, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| ca3d2d0c6a71663d | 32768 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9259c7a76f9b1a90 | 32768 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9e979d8c8fb2c818 | 32768 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bb09d5b0e2e2fcb3 | 32768 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3b697a5053ee52dd | 32768 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0560a3eb89a28d34 | 32768 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 56954bbee610b37a | 32768 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 725e342f5baa7735 | 32768 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7bff2fa616bf8fd4 | 32768 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9933c658b9c18be1 | 32768 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dd1524af477eb779 | 32768 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 1, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 896c4c27b36dbac8 | 65536 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ed58826881a984ac | 65536 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5abc7542d81f0f74 | 65536 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a40d241f8b9cebed | 65536 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 85611f070e10e2e1 | 65536 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6ffb7cba32984626 | 65536 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3172312d95b0c6ce | 65536 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fd6ff3561b059200 | 65536 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 748686d39887dcf6 | 65536 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c50e96e2e49fdaa8 | 65536 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e5ad4f7f49344d5f | 65536 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 1, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 78f32415abd4b58d | 131072 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9f50dcfd65b45981 | 131072 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a85717ba0b9f938e | 131072 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cd340957d1c675dc | 131072 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6790276380505b90 | 131072 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 56ca2af8133149da | 131072 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3f00acdf87181ec5 | 131072 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e7cdca405dad9eda | 131072 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 984beaaa5d6dedd2 | 131072 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 21a35491760e359a | 131072 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 82615c54eac9693c | 131072 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 2, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 458d239fe5165c2d | 8192 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 218.823→— | — | 27.3528→— | — | 5.06227→— | — | 5.06227→— | — | 214.055→— | — |
| 93b7fec907f6d91e | 8192 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 200.067→— | — | 50.0168→— | — | 5.51805→— | — | 5.51805→— | — | 214.172→— | — |
| 63f6e2ad0a2eb94e | 8192 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 170.79→— | — | 85.3949→— | — | 6.42961→— | — | 6.42961→— | — | 214.404→— | — |
| 45f52c5b7292d54b | 8192 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 132.121→— | — | 132.121→— | — | 8.25273→— | — | 8.25273→— | — | 214.87→— | — |
| 757a005c0003ef97 | 8192 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 90.8553→— | — | 181.711→— | — | 11.899→— | — | 11.899→— | — | 215.8→— | — |
| 42f8999eadea9417 | 8192 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 55.0144→— | — | 220.057→— | — | 19.1915→— | — | 19.1915→— | — | 217.662→— | — |
| eca17f9bafb6160f | 8192 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 34.1419→— | — | 273.136→— | — | 30.5477→— | — | 30.5477→— | — | 221.385→— | — |
| 1b95b7100fab2274 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 31.1118→— | — | 497.789→— | — | 33.8881→— | — | 33.8881→— | — | 228.831→— | — |
| c96b1087110a6464 | 8192 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 26.4219→— | — | 845.499→— | — | 40.5688→— | — | 40.5688→— | — | 243.723→— | — |
| 8f78a52830d26b26 | 8192 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 19.8182→— | — | 1268.37→— | — | 55.3008→— | — | 55.3008→— | — | 273.507→— | — |
| 464af8164af89dde | 8192 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 2, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| cf80099fb75cc8cc | 16384 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 218.484→— | — | 27.3105→— | — | 5.06935→— | — | 5.06935→— | — | 214.112→— | — |
| 910a6e8ff9452a87 | 16384 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 199.502→— | — | 49.8755→— | — | 5.53221→— | — | 5.53221→— | — | 214.285→— | — |
| 0414a456d16367af | 16384 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 169.968→— | — | 84.984→— | — | 6.45793→— | — | 6.45793→— | — | 214.631→— | — |
| 9c56ee019c927308 | 16384 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 131.14→— | — | 131.14→— | — | 8.30936→— | — | 8.30936→— | — | 215.323→— | — |
| ab5f5f77f19e07d6 | 16384 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 89.93→— | — | 179.86→— | — | 12.0122→— | — | 12.0122→— | — | 216.706→— | — |
| d0df78af87549478 | 16384 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 54.3373→— | — | 217.349→— | — | 19.418→— | — | 19.418→— | — | 219.474→— | — |
| 7c959bef2c033cad | 16384 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 33.6219→— | — | 268.976→— | — | 31.0007→— | — | 31.0007→— | — | 225.009→— | — |
| 6c52f05160886a18 | 16384 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 30.2589→— | — | 484.143→— | — | 34.7941→— | — | 34.7941→— | — | 236.079→— | — |
| 2729dd4ad1e8eb77 | 16384 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.2147→— | — | 806.87→— | — | 42.3807→— | — | 42.3807→— | — | 258.218→— | — |
| 3f1ccfc30b35ea86 | 16384 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 16ba5f25162bb92c | 16384 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 2, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 1e0b227bc2f3e2ff | 32768 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ae0b1a3f90c24be5 | 32768 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bb8fab5ae13c223d | 32768 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e0ce90750313152e | 32768 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a4043838e017c162 | 32768 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9075742f358132bc | 32768 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 508caaf858ca485e | 32768 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6c4e9c15b6bea181 | 32768 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9ba62a884b5080b8 | 32768 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9189d0ab851f8891 | 32768 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| baf9ae6a9a09cfbb | 32768 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 2, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 84b971d96351a4ad | 65536 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2a8f5053d1a3aa18 | 65536 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| be6bbf02b8f7ef27 | 65536 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6a1a0278b6c1080b | 65536 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ad8ab38612698c3d | 65536 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 90759d56c35f4b28 | 65536 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 75601f16771a89bc | 65536 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2a41d163fc6a274f | 65536 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5212c56000d3f969 | 65536 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9270df0d1e6cce2f | 65536 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d0f18182efdf337e | 65536 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 2, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 606afeb9c4428052 | 131072 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 38bde1b11d9c0382 | 131072 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bca8c6e21f395797 | 131072 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 36c1c56406e2374d | 131072 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8dee3c70653a1641 | 131072 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 97159d78e9006e23 | 131072 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cfa8b22186317fc8 | 131072 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c632163a64fa09f8 | 131072 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c0095dd547de1b38 | 131072 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3891e6f4e518d636 | 131072 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5fe93f810660fc29 | 131072 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 4, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 26952e7f25582a26 | 8192 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 218.953→— | — | 27.3691→— | — | 5.06161→— | — | 5.06161→— | — | 214.027→— | — |
| 3338116562d9036b | 8192 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 200.285→— | — | 50.0712→— | — | 5.51672→— | — | 5.51672→— | — | 214.115→— | — |
| 86f3d2c24304e3d3 | 8192 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 171.107→— | — | 85.5537→— | — | 6.42695→— | — | 6.42695→— | — | 214.291→— | — |
| 4426ff07ca8643b1 | 8192 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 132.502→— | — | 132.502→— | — | 8.24741→— | — | 8.24741→— | — | 214.643→— | — |
| 2db953c47d1137ee | 8192 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 91.2155→— | — | 182.431→— | — | 11.8883→— | — | 11.8883→— | — | 215.347→— | — |
| 0c4d8a48561953c3 | 8192 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 55.2787→— | — | 221.115→— | — | 19.1701→— | — | 19.1701→— | — | 216.756→— | — |
| c3567b70ad27a9ba | 8192 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 34.3458→— | — | 274.767→— | — | 30.5051→— | — | 30.5051→— | — | 219.573→— | — |
| 713e8445f214f217 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 31.4521→— | — | 503.233→— | — | 33.8028→— | — | 33.8028→— | — | 225.207→— | — |
| 2b584071fcf4aa83 | 8192 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 26.9165→— | — | 861.327→— | — | 40.3983→— | — | 40.3983→— | — | 236.475→— | — |
| 2525bca8cd13a905 | 8192 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 20.38→— | — | 1304.32→— | — | 54.9597→— | — | 54.9597→— | — | 259.011→— | — |
| 2b189ab77833f1b2 | 8192 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 4, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 5a7792187c14282e | 16384 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 218.783→— | — | 27.3479→— | — | 5.06515→— | — | 5.06515→— | — | 214.055→— | — |
| bd28a62be4b1ddca | 16384 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 200.001→— | — | 50.0003→— | — | 5.5238→— | — | 5.5238→— | — | 214.172→— | — |
| 770e2cbc1e4b3444 | 16384 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 170.694→— | — | 85.3469→— | — | 6.44111→— | — | 6.44111→— | — | 214.404→— | — |
| c75e0291ee577868 | 16384 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 132.006→— | — | 132.006→— | — | 8.27572→— | — | 8.27572→— | — | 214.87→— | — |
| 51b9d7db28c806ca | 16384 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 90.7468→— | — | 181.494→— | — | 11.9449→— | — | 11.9449→— | — | 215.8→— | — |
| c774df794b69ad74 | 16384 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 54.9348→— | — | 219.739→— | — | 19.2834→— | — | 19.2834→— | — | 217.662→— | — |
| 4c599a33aba0df13 | 16384 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 34.0807→— | — | 272.646→— | — | 30.7316→— | — | 30.7316→— | — | 221.385→— | — |
| 841fc0f6be4c8de9 | 16384 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 31.0103→— | — | 496.164→— | — | 34.2558→— | — | 34.2558→— | — | 228.831→— | — |
| 7f80c303c163a7eb | 16384 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 26.2757→— | — | 840.823→— | — | 41.3042→— | — | 41.3042→— | — | 243.723→— | — |
| a21a6e03caac2848 | 16384 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 19.6542→— | — | 1257.87→— | — | 56.7717→— | — | 56.7717→— | — | 273.507→— | — |
| 9f0c716f97c57bf3 | 16384 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 4, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 7406376ffac306c0 | 32768 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 835fb3c410509371 | 32768 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a9164861eb471258 | 32768 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d0e48461c82635b2 | 32768 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9814edf94e88301a | 32768 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b3f30a20d1ce425e | 32768 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b37fc7301a088b79 | 32768 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| deca1040da045f5c | 32768 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d81328a81c4f921c | 32768 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 39b8769f7c107733 | 32768 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| aeeed279d50db114 | 32768 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 4, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 7975fd374c18c2da | 65536 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 99ac15c7ec056a27 | 65536 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1c024fc7e1c08574 | 65536 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6c2fda5394f3793e | 65536 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7ed6b87e0e79ef13 | 65536 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2c9f97fe0e18f2ef | 65536 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7385fba8247ce736 | 65536 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 67e7b9287b99a6a0 | 65536 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e0a19c860a9b51cf | 65536 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cf2b94db9703c8b2 | 65536 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e2ffc0e6515b296c | 65536 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 4, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 29b5e4a2c6bc1457 | 131072 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 42b8e5b0c91f13fc | 131072 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7be537488b03849f | 131072 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| da2eb9c6b32ac8ee | 131072 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 497191da80763485 | 131072 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2b2c40e1a56705f9 | 131072 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 74ccdae1affec46d | 131072 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9e8c7684f9fc60c8 | 131072 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| afb79ce593ecd9dd | 131072 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5fac3ec128f7e9cf | 131072 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b564ea89692be993 | 131072 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 8, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 98fdb184d59b038e | 8192 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 218.959→— | — | 27.3699→— | — | 5.06558→— | — | 5.06558→— | — | 214.013→— | — |
| b453f0f93e8e30a8 | 8192 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 200.295→— | — | 50.0737→— | — | 5.52467→— | — | 5.52467→— | — | 214.087→— | — |
| 6caa5d0f39157d4d | 8192 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 171.122→— | — | 85.561→— | — | 6.44285→— | — | 6.44285→— | — | 214.235→— | — |
| 0ce9dea7841c29bf | 8192 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 132.519→— | — | 132.519→— | — | 8.27921→— | — | 8.27921→— | — | 214.531→— | — |
| 4933fbdfed82dec6 | 8192 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 91.2321→— | — | 182.464→— | — | 11.9519→— | — | 11.9519→— | — | 215.124→— | — |
| e7be9d519d45f31b | 8192 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 55.291→— | — | 221.164→— | — | 19.2974→— | — | 19.2974→— | — | 216.309→— | — |
| 43a7c737220fa297 | 8192 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 34.3553→— | — | 274.842→— | — | 30.7596→— | — | 30.7596→— | — | 218.679→— | — |
| bd6223ecb69b9941 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 31.4679→— | — | 503.486→— | — | 34.3118→— | — | 34.3118→— | — | 223.419→— | — |
| 518a5faddf357fe8 | 8192 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 26.9397→— | — | 862.069→— | — | 41.4161→— | — | 41.4161→— | — | 232.898→— | — |
| c62912d45733b11c | 8192 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 20.4066→— | — | 1306.02→— | — | 56.9955→— | — | 56.9955→— | — | 251.858→— | — |
| 6065e9fdf6ee6f81 | 8192 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | oom→ok | None→{"physical_weight_slices": 2654893, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"} | None→True | —→20.0314 | — | —→2564.02 | — | —→70.0438 | — | —→70.0438 | — | —→269.76 | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 8, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 8fe513ed0f9bb701 | 16384 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 218.874→— | — | 27.3593→— | — | 5.06735→— | — | 5.06735→— | — | 214.027→— | — |
| 50e19b28a37e05c7 | 16384 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 200.153→— | — | 50.0382→— | — | 5.52821→— | — | 5.52821→— | — | 214.115→— | — |
| e93afc61032b3644 | 16384 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 170.915→— | — | 85.4575→— | — | 6.44993→— | — | 6.44993→— | — | 214.292→— | — |
| c55ddd420e5bfbf7 | 16384 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 132.271→— | — | 132.271→— | — | 8.29337→— | — | 8.29337→— | — | 214.645→— | — |
| bab5f40168cba833 | 16384 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 90.9971→— | — | 181.994→— | — | 11.9802→— | — | 11.9802→— | — | 215.35→— | — |
| 8cd3ad1c57cf1aae | 16384 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 55.1184→— | — | 220.474→— | — | 19.354→— | — | 19.354→— | — | 216.762→— | — |
| b25c028ae1d097ae | 16384 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 34.2221→— | — | 273.777→— | — | 30.8728→— | — | 30.8728→— | — | 219.585→— | — |
| 3a802dc8abfdec3e | 16384 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 31.2452→— | — | 499.923→— | — | 34.5383→— | — | 34.5383→— | — | 225.231→— | — |
| 7273d6707667806c | 16384 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 26.6149→— | — | 851.676→— | — | 41.8691→— | — | 41.8691→— | — | 236.522→— | — |
| e06c90407e64cf31 | 16384 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 342684, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 20.0362→— | — | 1282.32→— | — | 57.9015→— | — | 57.9015→— | — | 259.106→— | — |
| 4ab8e5c8c540adcc | 16384 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 8, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 3850edde2d5a9dd5 | 32768 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 331dae2c1ee6a142 | 32768 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 444392de618a56c9 | 32768 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 87d26298c1e2019b | 32768 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7b27c5419a6c5fed | 32768 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ae26cce5d988f2cd | 32768 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8a7e37301c792412 | 32768 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b81da66ff8ad35d8 | 32768 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0cd63a3432170557 | 32768 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 99805db6a71801fb | 32768 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c54741b465820835 | 32768 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 8, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 7d600346d2fb314c | 65536 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b11f7b8ff2906065 | 65536 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f576b8c899fa7b0d | 65536 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d1a0d0dc7e374632 | 65536 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b780930775508e71 | 65536 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eecfa432f9ef39c4 | 65536 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 324cd943ddb0e8ef | 65536 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d5c86eb2bba2b7f1 | 65536 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7d1e1af64170e855 | 65536 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2a38aa25d997b78a | 65536 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 28673e3cfc837234 | 65536 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 8, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 666cdaa10c2d8c13 | 131072 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 91453a1fa846fac0 | 131072 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d099a65191d44f67 | 131072 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 49a9447a7c1687f0 | 131072 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| aaebbbfe437d0e99 | 131072 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 035cdb45e4f0f14b | 131072 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fa59f40d178c64d4 | 131072 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a6bee4dcf7eabd7c | 131072 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5f841c48a3f19f27 | 131072 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6aa71ae7a23a9ad8 | 131072 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f166fd28624c9dba | 131072 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 4, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 4, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| df1f43dd16c02580 | 8192 | 1 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 792ace98357c0380 | 8192 | 2 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2f7d8daee4d76ea6 | 8192 | 4 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 72.7211→— | — | 72.7211→— | — | 11.6914→— | — | 11.6914→— | — | 214.324→— | — |
| ec03ff6c6b9bfecd | 8192 | 8 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 55.8341→— | — | 111.668→— | — | 15.1102→— | — | 15.1102→— | — | 214.799→— | — |
| 09ca74e4b7c1b783 | 8192 | 16 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 38.1267→— | — | 152.507→— | — | 21.9478→— | — | 21.9478→— | — | 215.751→— | — |
| c6c8b4a5b547beaa | 8192 | 32 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 23.3293→— | — | 186.634→— | — | 35.623→— | — | 35.623→— | — | 217.655→— | — |
| 51b2734c6ceab2a3 | 8192 | 64 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.5814→— | — | 233.302→— | — | 56.5161→— | — | 56.5161→— | — | 221.463→— | — |
| 6feee2f568165be3 | 8192 | 128 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 13.8571→— | — | 443.427→— | — | 59.5579→— | — | 59.5579→— | — | 229.078→— | — |
| 04e1ed6d982a5bde | 8192 | 256 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.6049→— | — | 806.712→— | — | 65.6415→— | — | 65.6415→— | — | 244.309→— | — |
| f92c52366cf1f28f | 8192 | 512 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 10.5154→— | — | 1345.98→— | — | 79.1792→— | — | 79.1792→— | — | 274.771→— | — |
| 022622e915869ae3 | 8192 | 1024 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 4, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 4, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 977c34417ac0cc22 | 16384 | 1 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 79c18708a5f1afd8 | 16384 | 2 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d8fa999d590cd349 | 16384 | 4 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 72.6277→— | — | 72.6277→— | — | 11.7055→— | — | 11.7055→— | — | 214.427→— | — |
| 6e5ed4b5b7bc4071 | 16384 | 8 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 55.724→— | — | 111.448→— | — | 15.1385→— | — | 15.1385→— | — | 215.007→— | — |
| fa908e4a89e585b2 | 16384 | 16 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 38.0241→— | — | 152.096→— | — | 22.0044→— | — | 22.0044→— | — | 216.167→— | — |
| 9ca81b53bec7b015 | 16384 | 32 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 23.2525→— | — | 186.02→— | — | 35.7363→— | — | 35.7363→— | — | 218.486→— | — |
| d795bed280259232 | 16384 | 64 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.5215→— | — | 232.343→— | — | 56.7426→— | — | 56.7426→— | — | 223.124→— | — |
| d0bd475d7c175785 | 16384 | 128 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 13.7492→— | — | 439.975→— | — | 60.0109→— | — | 60.0109→— | — | 232.4→— | — |
| 217635336725e2bc | 16384 | 256 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.4275→— | — | 795.358→— | — | 66.5474→— | — | 66.5474→— | — | 250.953→— | — |
| 7a34a67e4fc59014 | 16384 | 512 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 337653, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 10.2708→— | — | 1314.67→— | — | 80.9911→— | — | 80.9911→— | — | 288.058→— | — |
| 6e511af8d376edf0 | 16384 | 1024 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 4, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 4, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 4f0215fe6e761926 | 32768 | 1 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2048a896fb542033 | 32768 | 2 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 175a19ddf6829f7d | 32768 | 4 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0c125bb7b7eb8674 | 32768 | 8 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bcc529fa7c1846fe | 32768 | 16 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fff4bb8e6153acca | 32768 | 32 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 11b74e8422adb20d | 32768 | 64 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 72c99f824df4d5af | 32768 | 128 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b2e6ce8c34b8e021 | 32768 | 256 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b5c5be1d3c9a3822 | 32768 | 512 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b4184ab9eb7c6fd1 | 32768 | 1024 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 4, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 4, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| f0005870e4ed645a | 65536 | 1 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 24ff5ec1f50a9084 | 65536 | 2 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8bb53682b171beff | 65536 | 4 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a984cfcb33255d57 | 65536 | 8 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 56bdc275c8b8c186 | 65536 | 16 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 608871449f9eaf1e | 65536 | 32 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9227d7c6d16012d0 | 65536 | 64 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e4afe2ea177e1277 | 65536 | 128 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e825011baa1405ea | 65536 | 256 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f1db0658864fcc03 | 65536 | 512 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 368e883123edaf82 | 65536 | 1024 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 4, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 4, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 60f2de3bf21e460a | 131072 | 1 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e4a4214f56f985e3 | 131072 | 2 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 80083f2a0c8ef23e | 131072 | 4 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3188b7c54d0c0934 | 131072 | 8 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f1a949ec7317d65f | 131072 | 16 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6e2fc6773128bf15 | 131072 | 32 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| df65ed2164a73fc7 | 131072 | 64 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b5b6b909398a318c | 131072 | 128 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6dd5b6ed8d844727 | 131072 | 256 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a3e9f676e2063bdd | 131072 | 512 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 305a58bd6746f590 | 131072 | 1024 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| d5a848d87d1666ce | 8192 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 61b3abd47e718211 | 8192 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 109.795→— | — | 54.8977→— | — | 8.17083→— | — | 8.17083→— | — | 204.955→— | — |
| 2897995d0494dad4 | 8192 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 89.3013→— | — | 89.3013→— | — | 9.89155→— | — | 9.89155→— | — | 205.245→— | — |
| f2b8427b4e9d4eeb | 8192 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 65.0261→— | — | 130.052→— | — | 13.333→— | — | 13.333→— | — | 205.825→— | — |
| 159327afde1f896d | 8192 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 42.1244→— | — | 168.497→— | — | 20.2159→— | — | 20.2159→— | — | 206.984→— | — |
| 0d8ebfe81c38ac7d | 8192 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 24.6074→— | — | 196.859→— | — | 33.9817→— | — | 33.9817→— | — | 209.304→— | — |
| 7d2c41eccb11eaa2 | 8192 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 15.0028→— | — | 240.045→— | — | 55.0559→— | — | 55.0559→— | — | 213.942→— | — |
| b178f36b155f6f0f | 8192 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.1489→— | — | 452.765→— | — | 58.46→— | — | 58.46→— | — | 223.218→— | — |
| a054b11264130b50 | 8192 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.7029→— | — | 812.986→— | — | 65.2682→— | — | 65.2682→— | — | 241.771→— | — |
| 2d724f3034c7188a | 8192 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 10.3909→— | — | 1330.03→— | — | 80.2552→— | — | 80.2552→— | — | 278.876→— | — |
| b0d7d07bf50cf3e3 | 8192 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| c596a21ce519c33b | 16384 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1a8478eb36b5236f | 16384 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 109.582→— | — | 54.7912→— | — | 8.18498→— | — | 8.18498→— | — | 205.059→— | — |
| d03fa1fe149bc5f5 | 16384 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 89.0199→— | — | 89.0199→— | — | 9.91986→— | — | 9.91986→— | — | 205.453→— | — |
| 5bd8f018f8fc0b8f | 16384 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 64.7282→— | — | 129.456→— | — | 13.3896→— | — | 13.3896→— | — | 206.24→— | — |
| 9b9cc9ce52a2a812 | 16384 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 41.8747→— | — | 167.499→— | — | 20.3292→— | — | 20.3292→— | — | 207.815→— | — |
| 7e7200e57c4bc089 | 16384 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 24.4372→— | — | 195.497→— | — | 34.2082→— | — | 34.2082→— | — | 210.964→— | — |
| f14bad56b169485c | 16384 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.8764→— | — | 238.023→— | — | 55.5089→— | — | 55.5089→— | — | 217.264→— | — |
| 5f9ad17b4d5e1138 | 16384 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 13.9258→— | — | 445.625→— | — | 59.366→— | — | 59.366→— | — | 230.167→— | — |
| 2b70a955b80bd107 | 16384 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.3476→— | — | 790.249→— | — | 67.0802→— | — | 67.0802→— | — | 256.816→— | — |
| e7b13a2fa33c4ce9 | 16384 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 9.92378→— | — | 1270.24→— | — | 83.8791→— | — | 83.8791→— | — | 310.115→— | — |
| 90717af69d6b4b82 | 16384 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 506838aed9df237c | 32768 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dc4593422e5274ad | 32768 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1cd3ffc7e044e1e2 | 32768 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cc38ce6227d631f6 | 32768 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4ae11049c9560e0d | 32768 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fb47fc42ee67a862 | 32768 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c3586eec88a6522f | 32768 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 676546e8da828222 | 32768 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 50c9605ec0a6b595 | 32768 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7a9ede3948f193cb | 32768 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4737e33c2d487db8 | 32768 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 4aaf7f12f5741ebf | 65536 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d44d2bc21751c314 | 65536 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cdebce0712f41df5 | 65536 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 064535171a5aa7e3 | 65536 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 237502f924a40cd0 | 65536 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e72777dda34c6645 | 65536 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d41d7541840fa2e7 | 65536 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9cdd9d02140f0f10 | 65536 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c1faad24c9a686fe | 65536 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5c88477ec4636689 | 65536 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d0d52a0e1b347759 | 65536 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| c72b1776409335e2 | 131072 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 41552214edc1c539 | 131072 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3a2317fb4f44a191 | 131072 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ea606f63293955c8 | 131072 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 702f2f7990c7c056 | 131072 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2aad697767ca6fb7 | 131072 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d0290cc22e0fa4b8 | 131072 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1d001ecb7720dc80 | 131072 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f9e4161a949c5d38 | 131072 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3661d8d756263ad5 | 131072 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e33f7831d531c40d | 131072 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 60d5c0cc299de232 | 8192 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0eba9265839ca05f | 8192 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 109.75→— | — | 54.8751→— | — | 8.21897→— | — | 8.21897→— | — | 204.903→— | — |
| 639db0558638679e | 8192 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 89.3054→— | — | 89.3054→— | — | 9.93984→— | — | 9.93984→— | — | 205.141→— | — |
| e141aa9515191568 | 8192 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 65.0644→— | — | 130.129→— | — | 13.3816→— | — | 13.3816→— | — | 205.617→— | — |
| ed3ba746f44c9e11 | 8192 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 42.1707→— | — | 168.683→— | — | 20.2651→— | — | 20.2651→— | — | 206.569→— | — |
| ae603a43ee6d85c1 | 8192 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 24.6439→— | — | 197.151→— | — | 34.0321→— | — | 34.0321→— | — | 208.473→— | — |
| 41328313d78e0c0d | 8192 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 15.0318→— | — | 240.508→— | — | 55.1086→— | — | 55.1086→— | — | 212.281→— | — |
| d7915d34830ade37 | 8192 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.2021→— | — | 454.467→— | — | 58.5174→— | — | 58.5174→— | — | 219.896→— | — |
| 0fb73bef394d05bc | 8192 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.7902→— | — | 818.574→— | — | 65.3349→— | — | 65.3349→— | — | 235.127→— | — |
| b5cf5d545513bc42 | 8192 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 10.5091→— | — | 1345.17→— | — | 80.3405→— | — | 80.3405→— | — | 265.588→— | — |
| 2506870e4cf93839 | 8192 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 7.57395→— | — | 1938.93→— | — | 112.925→— | — | 112.925→— | — | 326.51→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 3bff2aa9a0e4ad8c | 16384 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 334399820c33a3d4 | 16384 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 109.644→— | — | 54.8219→— | — | 8.22605→— | — | 8.22605→— | — | 204.955→— | — |
| 9c66b1f1785b9349 | 16384 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 89.1645→— | — | 89.1645→— | — | 9.954→— | — | 9.954→— | — | 205.245→— | — |
| 001609c837b559bd | 16384 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 64.9149→— | — | 129.83→— | — | 13.4099→— | — | 13.4099→— | — | 205.825→— | — |
| f28c56a8daa8bc2a | 16384 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 42.0452→— | — | 168.181→— | — | 20.3217→— | — | 20.3217→— | — | 206.984→— | — |
| ec3f12b5265eb780 | 16384 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 24.5582→— | — | 196.466→— | — | 34.1453→— | — | 34.1453→— | — | 209.303→— | — |
| 0af6e6337a485e34 | 16384 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.9681→— | — | 239.489→— | — | 55.3351→— | — | 55.3351→— | — | 213.942→— | — |
| 0fe7004a4ebf444a | 16384 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.0888→— | — | 450.842→— | — | 58.9703→— | — | 58.9703→— | — | 223.218→— | — |
| 04009b468492dcf9 | 16384 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.6076→— | — | 806.886→— | — | 66.2408→— | — | 66.2408→— | — | 241.77→— | — |
| 0cb75cf43c38d31e | 16384 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 337239, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 10.2648→— | — | 1313.89→— | — | 82.1524→— | — | 82.1524→— | — | 278.875→— | — |
| 66693a00472eea2f | 16384 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| b246cc3c2bda4328 | 32768 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8e76758d3407f631 | 32768 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e39936ccd65c07d3 | 32768 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 99623100aa0efcb8 | 32768 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6f004f91c4656d13 | 32768 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| acca5e5442f12e66 | 32768 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 126216e98b80bfd9 | 32768 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 799c3e61d45c3346 | 32768 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d71574318822c45d | 32768 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a113728583060b97 | 32768 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9dff3d5e4a5d11d0 | 32768 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 92cc52866b0635ed | 65536 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 67c44d865f7b846e | 65536 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c64f3816be3e52db | 65536 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a159d9aa5cd0b467 | 65536 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1c9d895650b95102 | 65536 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a348e0f425fd180e | 65536 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4b191a4af55b9cad | 65536 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b8751b5d9a407434 | 65536 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7dc5164cebf675e7 | 65536 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c05154412f934593 | 65536 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ffeee60796f54f4b | 65536 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 9c47a9c0fe283d45 | 131072 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 165aaf11240b5eec | 131072 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3dbb5b109ce04bde | 131072 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fcd37ca3a10fa787 | 131072 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ed3b5d8f81d67231 | 131072 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b85dcda3e57eff4b | 131072 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0c35e95d23a3ab4e | 131072 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| da7cfeb888e97eae | 131072 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dd47ed68e90c016d | 131072 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 71f10f0307ec166c | 131072 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5bd17202728b01a0 | 131072 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| b85389a64a227a2d | 8192 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 149.683→— | — | 37.4208→— | — | 5.99052→— | — | 5.99052→— | — | 200.271→— | — |
| 8cb7ab6ab01d33f4 | 8192 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 129.263→— | — | 64.6317→— | — | 6.86067→— | — | 6.86067→— | — | 200.468→— | — |
| 8571e07bf0f583e2 | 8192 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 101.555→— | — | 101.555→— | — | 8.60097→— | — | 8.60097→— | — | 200.862→— | — |
| bd6623c7b9a02929 | 8192 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 71.0819→— | — | 142.164→— | — | 12.0816→— | — | 12.0816→— | — | 201.649→— | — |
| 906174bb84fd03e4 | 8192 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 44.4224→— | — | 177.69→— | — | 19.0428→— | — | 19.0428→— | — | 203.224→— | — |
| 81e7a9ac7ba10605 | 8192 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.3827→— | — | 203.062→— | — | 32.9653→— | — | 32.9653→— | — | 206.373→— | — |
| 6870aeeb7518d4be | 8192 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 15.2411→— | — | 243.858→— | — | 54.3528→— | — | 54.3528→— | — | 212.672→— | — |
| 90ba1eacaf191f43 | 8192 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.2461→— | — | 455.876→— | — | 58.3834→— | — | 58.3834→— | — | 225.8→— | — |
| 33a281abcd95ad56 | 8192 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.6008→— | — | 806.453→— | — | 66.4447→— | — | 66.4447→— | — | 252.449→— | — |
| 00fb5489735d7974 | 8192 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 10.0678→— | — | 1288.68→— | — | 84.1134→— | — | 84.1134→— | — | 305.748→— | — |
| ea9e0eecdbaa98c3 | 8192 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| c411fb9221dff859 | 16384 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 149.288→— | — | 37.3219→— | — | 6.00467→— | — | 6.00467→— | — | 200.375→— | — |
| 30a3f50f48cd44f0 | 16384 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 128.675→— | — | 64.3374→— | — | 6.88898→— | — | 6.88898→— | — | 200.676→— | — |
| 66c237c7cf3d5475 | 16384 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 100.831→— | — | 100.831→— | — | 8.6576→— | — | 8.6576→— | — | 201.277→— | — |
| 0a095342a4ad1c89 | 16384 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 70.3738→— | — | 140.748→— | — | 12.1948→— | — | 12.1948→— | — | 202.479→— | — |
| 0fa02ddcc4b71aee | 16384 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 43.8707→— | — | 175.483→— | — | 19.2693→— | — | 19.2693→— | — | 204.885→— | — |
| be9acd5a7c5f5b4d | 16384 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.0231→— | — | 200.185→— | — | 33.4182→— | — | 33.4182→— | — | 209.739→— | — |
| 62204f9e3d080df5 | 16384 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.9825→— | — | 239.721→— | — | 55.2587→— | — | 55.2587→— | — | 220.327→— | — |
| 445ba39053a7286e | 16384 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 13.8008→— | — | 441.626→— | — | 60.1954→— | — | 60.1954→— | — | 241.503→— | — |
| 1be45f729ab7cd27 | 16384 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 11.9204→— | — | 762.906→— | — | 70.0686→— | — | 70.0686→— | — | 283.856→— | — |
| f1329c07cd982620 | 16384 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e678838d17feda07 | 16384 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 4de569390a9b8a7b | 32768 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 373f3e5dfe6cbb21 | 32768 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 49c1cbbd8b2fe13b | 32768 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dcc493feb730b558 | 32768 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 87627303742b77f6 | 32768 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 095e14db354bba36 | 32768 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 745198d965f553e6 | 32768 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7add7ed0810533bd | 32768 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 938edd6b1fee21ba | 32768 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 10a184e420534900 | 32768 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9cf3e2d35312ab85 | 32768 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| fd4f2f0b4453a3ca | 65536 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 52c285ffaeef70c5 | 65536 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8280b07d7777e49a | 65536 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f6c2e7652f753c3e | 65536 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3b1cbeaaf3ecec8b | 65536 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f0d01e78d90241d5 | 65536 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b650a6b6a0d98346 | 65536 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4fa899aef6fab916 | 65536 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4f5325311da221d6 | 65536 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2a0df074a38286fe | 65536 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 05b0774384af0334 | 65536 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| f31667299198eff0 | 131072 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0ceee6317829d94f | 131072 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 42217af473ac3068 | 131072 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b85d8c582b2e4006 | 131072 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c8a573d49cfbe927 | 131072 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0363e91eafe3dd77 | 131072 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 774ecb403083a2fc | 131072 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b20117beeb0b6bf1 | 131072 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9626041552dde1a5 | 131072 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1fd839785d65ac26 | 131072 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 089fef216caec5e1 | 131072 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 3d368489d074e82f | 8192 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 149.651→— | — | 37.4127→— | — | 6.03505→— | — | 6.03505→— | — | 200.219→— | — |
| 502bef972eb59d61 | 8192 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 129.349→— | — | 64.6744→— | — | 6.90174→— | — | 6.90174→— | — | 200.364→— | — |
| 09339719cf7cc130 | 8192 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 101.743→— | — | 101.743→— | — | 8.63511→— | — | 8.63511→— | — | 200.654→— | — |
| f00322d1d92aea9a | 8192 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 71.3071→— | — | 142.614→— | — | 12.1019→— | — | 12.1019→— | — | 201.234→— | — |
| dc433543532ac151 | 8192 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 44.6144→— | — | 178.458→— | — | 19.0354→— | — | 19.0354→— | — | 202.393→— | — |
| 885783b9799ae686 | 8192 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.5134→— | — | 204.107→— | — | 32.9023→— | — | 32.9023→— | — | 204.712→— | — |
| 6ffc003e9d022c65 | 8192 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 15.3373→— | — | 245.397→— | — | 54.1789→— | — | 54.1789→— | — | 209.35→— | — |
| ebf388f62524449d | 8192 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.4168→— | — | 461.337→— | — | 57.9878→— | — | 57.9878→— | — | 218.627→— | — |
| 97f81081dbd479d2 | 8192 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.8717→— | — | 823.786→— | — | 65.6054→— | — | 65.6054→— | — | 237.179→— | — |
| bdaec7d6a9053207 | 8192 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 10.419→— | — | 1333.63→— | — | 82.3867→— | — | 82.3867→— | — | 274.34→— | — |
| cfbceafa6bda3742 | 8192 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| c3ff8bc83b730081 | 16384 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 149.453→— | — | 37.3632→— | — | 6.04213→— | — | 6.04213→— | — | 200.271→— | — |
| 0ae1c723f1acabdc | 16384 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 129.053→— | — | 64.5267→— | — | 6.91589→— | — | 6.91589→— | — | 200.468→— | — |
| 45d5c7cca18b5a49 | 16384 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 101.378→— | — | 101.378→— | — | 8.66342→— | — | 8.66342→— | — | 200.862→— | — |
| 14355c73f6ea3270 | 16384 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 70.949→— | — | 141.898→— | — | 12.1585→— | — | 12.1585→— | — | 201.649→— | — |
| 8aa6cdf3bff55778 | 16384 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 44.3344→— | — | 177.338→— | — | 19.1486→— | — | 19.1486→— | — | 203.224→— | — |
| a800190d7ff402d4 | 16384 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.3304→— | — | 202.643→— | — | 33.1288→— | — | 33.1288→— | — | 206.373→— | — |
| b3b54e16b471ba15 | 16384 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 15.2053→— | — | 243.284→— | — | 54.6319→— | — | 54.6319→— | — | 212.672→— | — |
| 34e27bd3c71b4291 | 16384 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.1852→— | — | 453.926→— | — | 58.8937→— | — | 58.8937→— | — | 225.8→— | — |
| 94097c647404dee3 | 16384 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.507→— | — | 800.45→— | — | 67.4174→— | — | 67.4174→— | — | 252.449→— | — |
| 8bebbb037c8ceacc | 16384 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 9.94939→— | — | 1273.52→— | — | 86.0106→— | — | 86.0106→— | — | 305.747→— | — |
| db6a711b9e016e85 | 16384 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 611ed3724b8f1e15 | 32768 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 66c752ad194331b7 | 32768 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9cc748e27ce99e66 | 32768 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7c7939eaaea72f9e | 32768 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 74797c1c7113dc61 | 32768 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c4a26e396bce3679 | 32768 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c672a63255c50db5 | 32768 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5099254472c01d63 | 32768 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 89db57821284b898 | 32768 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 10ab09f6fb203714 | 32768 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ec4b0a0802102a86 | 32768 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 4e7ff699261dbaa4 | 65536 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 60c8809ead13fa21 | 65536 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eb102477dd8c3b79 | 65536 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e258a24e5016fd27 | 65536 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dc86e0ae1a54985d | 65536 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c7dcb32022a3d069 | 65536 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2a9d0abc142419dd | 65536 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 574d96a91385f523 | 65536 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b493da922ad355dc | 65536 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4f156904d6e421cc | 65536 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f6baf5f29f6bbe20 | 65536 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 5450017fd05888e5 | 131072 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c65d549a2a1ae68a | 131072 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f9efeb84605277c9 | 131072 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a4cb36030355a2f7 | 131072 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4809ca4cc9c91f66 | 131072 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ad7ed15efc232737 | 131072 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2b78aa40594a40cd | 131072 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c41bae7377f8d506 | 131072 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6549686f41a79558 | 131072 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 78754ba0a65a38df | 131072 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bb5994d1ed712c7d | 131072 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 2fe34ee7a24e3386 | 8192 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 149.688→— | — | 37.4221→— | — | 6.03726→— | — | 6.03726→— | — | 200.193→— | — |
| c4feebe128b6f14b | 8192 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 129.405→— | — | 64.7026→— | — | 6.90615→— | — | 6.90615→— | — | 200.312→— | — |
| e69ad2a0a487f079 | 8192 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 101.813→— | — | 101.813→— | — | 8.64394→— | — | 8.64394→— | — | 200.55→— | — |
| 6ef62bdcb81d12f9 | 8192 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 71.3757→— | — | 142.751→— | — | 12.1195→— | — | 12.1195→— | — | 201.026→— | — |
| 62610694cb187b0b | 8192 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 44.6681→— | — | 178.673→— | — | 19.0707→— | — | 19.0707→— | — | 201.978→— | — |
| b243ef71bc3c8551 | 8192 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.5485→— | — | 204.388→— | — | 32.973→— | — | 32.973→— | — | 203.882→— | — |
| 0d8624f4489040e5 | 8192 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 15.3627→— | — | 245.804→— | — | 54.3202→— | — | 54.3202→— | — | 207.69→— | — |
| 97f17ceb00f22716 | 8192 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.4617→— | — | 462.775→— | — | 58.2702→— | — | 58.2702→— | — | 215.305→— | — |
| d6f3903e795ba77a | 8192 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.9435→— | — | 828.385→— | — | 66.1703→— | — | 66.1703→— | — | 230.535→— | — |
| 1fa5735c4e1855a9 | 8192 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 10.5134→— | — | 1345.72→— | — | 83.5166→— | — | 83.5166→— | — | 260.997→— | — |
| 113ec4362fd55bcf | 8192 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 7.46192→— | — | 1910.25→— | — | 120.988→— | — | 120.988→— | — | 321.919→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 31ff6d8b2330e77b | 16384 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 149.589→— | — | 37.3973→— | — | 6.04079→— | — | 6.04079→— | — | 200.219→— | — |
| 52b676a215b1356f | 16384 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 129.257→— | — | 64.6286→— | — | 6.91323→— | — | 6.91323→— | — | 200.364→— | — |
| ca07beb72eedad74 | 16384 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 101.63→— | — | 101.63→— | — | 8.65809→— | — | 8.65809→— | — | 200.654→— | — |
| 9e62b326c59c9108 | 16384 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 71.1958→— | — | 142.392→— | — | 12.1478→— | — | 12.1478→— | — | 201.234→— | — |
| 30f6cd7cb224ac26 | 16384 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 44.5273→— | — | 178.109→— | — | 19.1273→— | — | 19.1273→— | — | 202.393→— | — |
| 33b77a40745c1ec1 | 16384 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.4564→— | — | 203.652→— | — | 33.0862→— | — | 33.0862→— | — | 204.712→— | — |
| 97d7b75e1aaf78b3 | 16384 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 15.2962→— | — | 244.739→— | — | 54.5467→— | — | 54.5467→— | — | 209.35→— | — |
| 739786dba01d4716 | 16384 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.3443→— | — | 459.017→— | — | 58.7232→— | — | 58.7232→— | — | 218.627→— | — |
| 0bef0f016b9fd9fd | 16384 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.7565→— | — | 816.417→— | — | 67.0763→— | — | 67.0763→— | — | 237.179→— | — |
| 7b5134d97507a9c1 | 16384 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 10.2689→— | — | 1314.42→— | — | 85.3285→— | — | 85.3285→— | — | 274.407→— | — |
| e60cc3c704c2ca52 | 16384 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 758182eade5a7823 | 32768 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f3435fe123e6e61e | 32768 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ef3ca2263ee9c339 | 32768 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c3dba18c8855fefc | 32768 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 20ae6ad8862c3cca | 32768 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1b928bc4592b3ae2 | 32768 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1c06cf60eea98b0d | 32768 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 545207fee8535250 | 32768 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f53d5a828ffa0e6d | 32768 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fb45ba90121fd54d | 32768 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a679b79d8c433b46 | 32768 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| b87ba27eb3470919 | 65536 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 385533ee29c6bce1 | 65536 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 64045b6020e07c31 | 65536 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7a298377615bf0d7 | 65536 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 37450f98235d48cb | 65536 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 64d5e1ba8537ab98 | 65536 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a188ad42a8d613b6 | 65536 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a71bc2ce898c8ba8 | 65536 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5ce650c52e470a6a | 65536 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6927787961663b74 | 65536 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f402b57b61fed68e | 65536 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| dfe6a50a94ceaef3 | 131072 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 364c756be4ec8ab1 | 131072 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c4b3fe8ef2f9c173 | 131072 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 34fd1f594bc2cec4 | 131072 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 57790b7e64fe51a6 | 131072 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f6ce37c34dc288f5 | 131072 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f88cda3033f47e9c | 131072 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4fddc67b53c4f12b | 131072 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2a518ec8efba471a | 131072 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| acdaf84189bb799a | 131072 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 90aaa6ca5f18de87 | 131072 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 2, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 1cbdfb3c581ae29b | 8192 | 1 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 618f38b945ee7220 | 8192 | 2 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 61.3781→— | — | 61.3781→— | — | 11.6306→— | — | 11.6306→— | — | 199.405→— | — |
| f308e81177f80850 | 8192 | 4 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 46.9489→— | — | 93.8978→— | — | 14.9847→— | — | 14.9847→— | — | 199.828→— | — |
| 34790035922a8c1e | 8192 | 8 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 31.7583→— | — | 127.033→— | — | 21.6928→— | — | 21.6928→— | — | 200.675→— | — |
| b041266ff89a3378 | 8192 | 16 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 19.2812→— | — | 154.25→— | — | 35.1091→— | — | 35.1091→— | — | 202.368→— | — |
| c47547e1f7612696 | 8192 | 32 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 10.7973→— | — | 172.756→— | — | 61.9416→— | — | 61.9416→— | — | 205.755→— | — |
| bf1165dcdd3efc8e | 8192 | 64 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.47385→— | — | 207.163→— | — | 102.692→— | — | 102.692→— | — | 212.528→— | — |
| 4ecf307d01078158 | 8192 | 128 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.24013→— | — | 399.368→— | — | 106.704→— | — | 106.704→— | — | 226.075→— | — |
| 8958c02703b2e26f | 8192 | 256 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 5.81991→— | — | 744.949→— | — | 114.727→— | — | 114.727→— | — | 253.168→— | — |
| 40e10fabface963b | 8192 | 512 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 5.08365→— | — | 1301.42→— | — | 132.145→— | — | 132.145→— | — | 307.356→— | — |
| 79580e5709b64bc1 | 8192 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 3.97349→— | — | 2034.42→— | — | 170.627→— | — | 170.627→— | — | 415.73→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 2, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 9530a3d970416618 | 16384 | 1 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 292896b8dbbf9db9 | 16384 | 2 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 61.2982→— | — | 61.2982→— | — | 11.6448→— | — | 11.6448→— | — | 199.518→— | — |
| 47b972dbec6db42e | 16384 | 4 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 46.8659→— | — | 93.7317→— | — | 15.013→— | — | 15.013→— | — | 200.054→— | — |
| 6bfd041a37cde966 | 16384 | 8 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 31.6824→— | — | 126.729→— | — | 21.7495→— | — | 21.7495→— | — | 201.128→— | — |
| 33d44c4b5b51da77 | 16384 | 16 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 19.2253→— | — | 153.802→— | — | 35.2223→— | — | 35.2223→— | — | 203.274→— | — |
| bbbf9a65f7c56466 | 16384 | 32 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 10.7622→— | — | 172.195→— | — | 62.1681→— | — | 62.1681→— | — | 207.567→— | — |
| 14128f0b78d48d18 | 16384 | 64 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.44863→— | — | 206.356→— | — | 103.145→— | — | 103.145→— | — | 216.152→— | — |
| c020d8fbe0a87859 | 16384 | 128 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.19344→— | — | 396.38→— | — | 107.61→— | — | 107.61→— | — | 233.323→— | — |
| 4db027b4bf12572c | 16384 | 256 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 5.73922→— | — | 734.62→— | — | 116.539→— | — | 116.539→— | — | 267.664→— | — |
| 0696aebee72da46d | 16384 | 512 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 334413, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 4.96178→— | — | 1270.21→— | — | 135.769→— | — | 135.769→— | — | 336.347→— | — |
| 57f174f7531eac51 | 16384 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 2, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 36d658f1882a34bf | 32768 | 1 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f0be8ba06267af5a | 32768 | 2 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 91d6464eb28cde5c | 32768 | 4 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2cbb486acf8e15b7 | 32768 | 8 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f2bfbe587a6a24da | 32768 | 16 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4b512b5faf5dd2bd | 32768 | 32 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 11749deae1a59224 | 32768 | 64 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7a8ae0cd29fab989 | 32768 | 128 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 81ec8b3b94cceb2d | 32768 | 256 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 880ac0019191b619 | 32768 | 512 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e266014612c57fa2 | 32768 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 2, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| a1f6224c9926a979 | 65536 | 1 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 29397983550ba23f | 65536 | 2 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d52b791d3eec8794 | 65536 | 4 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1062fdd73777b863 | 65536 | 8 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 41fb1a89e5ce44ef | 65536 | 16 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 286315fcbc6e36a6 | 65536 | 32 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7f916ab75c00ce2a | 65536 | 64 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 899647afdb6c88bf | 65536 | 128 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4cb0663da89ad910 | 65536 | 256 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 55546ff22b3d0da5 | 65536 | 512 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 218d94f8068f072b | 65536 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 2, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 2, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 8f2b964452eed3c3 | 131072 | 1 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5b843969c029d618 | 131072 | 2 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cc6c7769669e76d4 | 131072 | 4 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6c3c237c3bf5efb2 | 131072 | 8 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ae6c5e3e617efabf | 131072 | 16 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 63a1d361c35ce9e2 | 131072 | 32 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5acd5b6ec348dae3 | 131072 | 64 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7e24ec0321ea80de | 131072 | 128 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 286dbf3e8d3c56bc | 131072 | 256 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9928adadec7df436 | 131072 | 512 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a1dbdf5f74fa9629 | 131072 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 2ac22e482ebf0826 | 8192 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 91.0858→— | — | 45.5429→— | — | 7.93245→— | — | 7.93245→— | — | 194.604→— | — |
| bf1b0a49a124868b | 8192 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 74.7132→— | — | 74.7132→— | — | 9.62081→— | — | 9.62081→— | — | 194.872→— | — |
| 3cd4b72ea8c303ff | 8192 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 54.9564→— | — | 109.913→— | — | 12.9975→— | — | 12.9975→— | — | 195.409→— | — |
| 38eaf2368e3221ef | 8192 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 35.2514→— | — | 141.006→— | — | 19.7509→— | — | 19.7509→— | — | 196.482→— | — |
| 3e572b847485b63f | 8192 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 20.474→— | — | 163.792→— | — | 33.2578→— | — | 33.2578→— | — | 198.628→— | — |
| be35b86e2778c0e3 | 8192 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 11.1369→— | — | 178.19→— | — | 60.2715→— | — | 60.2715→— | — | 202.921→— | — |
| 67b72fe41e62fa35 | 8192 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.5773→— | — | 210.474→— | — | 101.384→— | — | 101.384→— | — | 211.506→— | — |
| 54ea741c91d1b09a | 8192 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.30467→— | — | 403.499→— | — | 106.121→— | — | 106.121→— | — | 228.677→— | — |
| f9bb6cbbac85aabc | 8192 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 5.82202→— | — | 745.219→— | — | 115.593→— | — | 115.593→— | — | 263.019→— | — |
| f49cc2ff1a90a35a | 8192 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 4.97858→— | — | 1274.52→— | — | 136.621→— | — | 136.621→— | — | 331.701→— | — |
| 80dd4e2cf54254fb | 8192 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 3.79081→— | — | 1940.89→— | — | 182.022→— | — | 182.022→— | — | 469.867→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| c5a764b2cdf7d137 | 16384 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 90.91→— | — | 45.455→— | — | 7.94661→— | — | 7.94661→— | — | 194.717→— | — |
| bc5455284129a4db | 16384 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 74.4769→— | — | 74.4769→— | — | 9.64912→— | — | 9.64912→— | — | 195.099→— | — |
| 838557fef044550d | 16384 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 54.701→— | — | 109.402→— | — | 13.0541→— | — | 13.0541→— | — | 195.862→— | — |
| 9dc3e9d82ebf3b9f | 16384 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 35.0648→— | — | 140.259→— | — | 19.8642→— | — | 19.8642→— | — | 197.388→— | — |
| 99bf464a13fe9e3b | 16384 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 20.3482→— | — | 162.786→— | — | 33.4843→— | — | 33.4843→— | — | 200.44→— | — |
| b6028e5f7a6f30dc | 16384 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 11.0625→— | — | 176.999→— | — | 60.7245→— | — | 60.7245→— | — | 206.545→— | — |
| 96c82df801356954 | 16384 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.52546→— | — | 208.815→— | — | 102.29→— | — | 102.29→— | — | 219.029→— | — |
| 0a68261b4c76a964 | 16384 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.21008→— | — | 397.445→— | — | 107.932→— | — | 107.932→— | — | 244.771→— | — |
| e2da1df08b6b421c | 16384 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 5.66272→— | — | 724.828→— | — | 119.217→— | — | 119.217→— | — | 296.255→— | — |
| a20642195c6ee201 | 16384 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 4.75005→— | — | 1216.01→— | — | 143.869→— | — | 143.869→— | — | 399.223→— | — |
| 905ba5cce19c8e15 | 16384 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 538d8c83acc4ba88 | 32768 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 36f16b577bd2ed9d | 32768 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2ce81142adc6646c | 32768 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ea0be57dcf651b85 | 32768 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 847801d82aa57034 | 32768 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fb0491112df1d6ef | 32768 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f9dc1cd39f3948f2 | 32768 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 11e0bc057f81275b | 32768 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7b506624d7d004ae | 32768 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f440296e080c8b9d | 32768 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 717adb5719b89800 | 32768 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| eedbff6453fe011b | 65536 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 60a0ad57c8fc9452 | 65536 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 64632f1c19f188b2 | 65536 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eec94a29b07aabd4 | 65536 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 314350f9ecd37152 | 65536 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f945048ba8cb0edd | 65536 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 73b7062c87b78a38 | 65536 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 02ed66750f8e472c | 65536 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1a687f2661b10a27 | 65536 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9717905a06a86485 | 65536 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 51a0876f81a42c27 | 65536 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 07e17dff0394cfc8 | 131072 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6275e59168d92733 | 131072 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dd1c5b95c0fe280b | 131072 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a75fe813e87a3607 | 131072 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3305be51ede5fb4d | 131072 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a29c64582c3ca168 | 131072 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 328ea1f4c31538c3 | 131072 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 56453f6fb413bcb6 | 131072 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2b83ff07e06af20d | 131072 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5196cdc311465019 | 131072 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0274902bf68afe18 | 131072 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 3fe11d65a4bd6421 | 8192 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 90.9911→— | — | 45.4955→— | — | 7.9806→— | — | 7.9806→— | — | 194.548→— | — |
| 39807ead60a29b61 | 8192 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 74.6748→— | — | 74.6748→— | — | 9.6691→— | — | 9.6691→— | — | 194.76→— | — |
| d3b3f484b2efe414 | 8192 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 54.9632→— | — | 109.926→— | — | 13.0461→— | — | 13.0461→— | — | 195.183→— | — |
| 860f5cbaa9fe7670 | 8192 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 35.2537→— | — | 141.015→— | — | 19.8001→— | — | 19.8001→— | — | 196.031→— | — |
| 3f7839dca1348419 | 8192 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 20.4856→— | — | 163.885→— | — | 33.3081→— | — | 33.3081→— | — | 197.726→— | — |
| cb6d4ba705dd182d | 8192 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 11.1467→— | — | 178.347→— | — | 60.3241→— | — | 60.3241→— | — | 201.117→— | — |
| db772edcfe17aaa9 | 8192 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.5852→— | — | 210.726→— | — | 101.441→— | — | 101.441→— | — | 207.898→— | — |
| 7a4898c0aee85a1d | 8192 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.32015→— | — | 404.49→— | — | 106.187→— | — | 106.187→— | — | 221.46→— | — |
| 7fe11d072bcda944 | 8192 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 5.8493→— | — | 748.711→— | — | 115.679→— | — | 115.679→— | — | 248.584→— | — |
| e6a66ed70f56f729 | 8192 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 5.01922→— | — | 1284.92→— | — | 136.744→— | — | 136.744→— | — | 302.833→— | — |
| 5dce5feac7f48201 | 8192 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 3.83849→— | — | 1965.31→— | — | 182.219→— | — | 182.219→— | — | 411.33→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| adb4cad514f6578a | 16384 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 90.9032→— | — | 45.4516→— | — | 7.98768→— | — | 7.98768→— | — | 194.604→— | — |
| cf05dcc16d6865f0 | 16384 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 74.5566→— | — | 74.5566→— | — | 9.68326→— | — | 9.68326→— | — | 194.873→— | — |
| 29444f0fbe9f4ee9 | 16384 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 54.8352→— | — | 109.67→— | — | 13.0744→— | — | 13.0744→— | — | 195.41→— | — |
| 336c1a1e47690c0c | 16384 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 35.1601→— | — | 140.64→— | — | 19.8567→— | — | 19.8567→— | — | 196.484→— | — |
| 0bfbc214992b605b | 16384 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 20.4224→— | — | 163.379→— | — | 33.4214→— | — | 33.4214→— | — | 198.632→— | — |
| f3cc4bc7055bfb83 | 16384 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 11.1093→— | — | 177.749→— | — | 60.5506→— | — | 60.5506→— | — | 202.929→— | — |
| a5b9248bd0a544d4 | 16384 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.55911→— | — | 209.892→— | — | 101.894→— | — | 101.894→— | — | 211.522→— | — |
| bb3b274d8fd762b6 | 16384 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.27227→— | — | 401.425→— | — | 107.093→— | — | 107.093→— | — | 228.708→— | — |
| 14fd40e0a17f7c74 | 16384 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 5.7678→— | — | 738.278→— | — | 117.491→— | — | 117.491→— | — | 263.08→— | — |
| 2bc6d8bf50c797da | 16384 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 4.90038→— | — | 1254.5→— | — | 140.368→— | — | 140.368→— | — | 331.824→— | — |
| 4fa92e4586b3106d | 16384 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 334206, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 3.7012→— | — | 1895.01→— | — | 189.467→— | — | 189.467→— | — | 469.975→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 7ef38e111337c37d | 32768 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d8afdd3496261361 | 32768 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 975f89b4a8318ab9 | 32768 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0237af892e275c0b | 32768 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 66614413a53afa07 | 32768 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a706273e9b6295b0 | 32768 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b6039eb8e350132f | 32768 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e60e71325329be5a | 32768 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0cea660c9927fc93 | 32768 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4034d719690fe805 | 32768 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9601831e8fb56a7d | 32768 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| fd6c7a686295dfdf | 65536 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ef510771a4c81092 | 65536 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 398285eef77523fb | 65536 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 257973a648095e26 | 65536 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 47414d12966b353b | 65536 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 084656073567b56b | 65536 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cc45d59d5d3a77fd | 65536 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d9053ea1f781025e | 65536 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0b099a3f202d847f | 65536 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 094be40d066e497e | 65536 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 44a42728d9c13914 | 65536 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| ba5cc067e8a29b2b | 131072 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6e5dea50d6acf70d | 131072 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 62434b013c1c11d0 | 131072 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 58628fa302a99354 | 131072 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 55b73fd80127fe68 | 131072 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a74f000852707d1d | 131072 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 209cc5d24b16e5a3 | 131072 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f9792d4d6bfb8b98 | 131072 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4db62c8398d56422 | 131072 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a213782fc0dc9b06 | 131072 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3dbbc2f9653eacd9 | 131072 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 1, "ep": 1, "pp": 8, "pp_partition": [12, 12, 12, 12, 12, 11, 11, 11]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| c50be5e0345c4b71 | 8192 | 1 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 45.4035→— | — | 45.4035→— | — | 11.3991→— | — | 11.3991→— | — | 196.734→— | — |
| d355cee1f3880c7f | 8192 | 2 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 34.7745→— | — | 69.5489→— | — | 14.7237→— | — | 14.7237→— | — | 197.126→— | — |
| 667cf2ee64d2f11e | 8192 | 4 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 23.4676→— | — | 93.8705→— | — | 21.3727→— | — | 21.3727→— | — | 197.911→— | — |
| b256f8069bf366a3 | 8192 | 8 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.2203→— | — | 113.762→— | — | 34.6709→— | — | 34.6709→— | — | 199.48→— | — |
| 04b88c4d491badf3 | 8192 | 16 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 7.95274→— | — | 127.244→— | — | 61.2672→— | — | 61.2672→— | — | 202.618→— | — |
| 52e0cf1bc05d6d64 | 8192 | 32 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 4.22683→— | — | 135.259→— | — | 114.46→— | — | 114.46→— | — | 208.895→— | — |
| e55647e12ea7b330 | 8192 | 64 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 2.47304→— | — | 158.274→— | — | 195.016→— | — | 195.016→— | — | 221.448→— | — |
| abbb1db4afdb3775 | 8192 | 128 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 2.40105→— | — | 307.335→— | — | 201.149→— | — | 201.149→— | — | 246.554→— | — |
| f8b944a3f5ac2af3 | 8192 | 256 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 2.26896→— | — | 580.854→— | — | 213.417→— | — | 213.417→— | — | 296.767→— | — |
| 9510a31539b059e2 | 8192 | 512 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 2.01955→— | — | 1034.01→— | — | 241.107→— | — | 241.107→— | — | 397.193→— | — |
| 315bbcf2462db380 | 8192 | 1024 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 1.63209→— | — | 1671.26→— | — | 300.963→— | — | 300.963→— | — | 598.045→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 1, "ep": 1, "pp": 8, "pp_partition": [12, 12, 12, 12, 12, 11, 11, 11]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 1dbcedd94336dfcc | 16384 | 1 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 45.3452→— | — | 45.3452→— | — | 11.4133→— | — | 11.4133→— | — | 196.847→— | — |
| 5082a7f39dc39080 | 16384 | 2 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 34.7061→— | — | 69.4122→— | — | 14.752→— | — | 14.752→— | — | 197.352→— | — |
| 01c0f672873bcaa0 | 16384 | 4 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 23.4054→— | — | 93.6217→— | — | 21.4294→— | — | 21.4294→— | — | 198.364→— | — |
| 49a29b5e7538f075 | 16384 | 8 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.1746→— | — | 113.397→— | — | 34.7841→— | — | 34.7841→— | — | 200.386→— | — |
| 77a1e95fa2ae10c7 | 16384 | 16 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 7.9242→— | — | 126.787→— | — | 61.4937→— | — | 61.4937→— | — | 204.43→— | — |
| cf0385a1a5bf2a29 | 16384 | 32 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 4.21071→— | — | 134.743→— | — | 114.913→— | — | 114.913→— | — | 212.519→— | — |
| d8861393c2295641 | 16384 | 64 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 2.46201→— | — | 157.568→— | — | 195.921→— | — | 195.921→— | — | 228.696→— | — |
| 949433eb3bb597f8 | 16384 | 128 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 2.38034→— | — | 304.684→— | — | 202.961→— | — | 202.961→— | — | 261.05→— | — |
| 6367a6179f2d6e9e | 16384 | 256 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 2.23225→— | — | 571.457→— | — | 217.041→— | — | 217.041→— | — | 325.758→— | — |
| 192cb92248572dde | 16384 | 512 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 332793, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 1.96211→— | — | 1004.6→— | — | 248.355→— | — | 248.355→— | — | 455.175→— | — |
| 6967d377878bab12 | 16384 | 1024 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 1, "ep": 1, "pp": 8, "pp_partition": [12, 12, 12, 12, 12, 11, 11, 11]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| aa7f7afca0603cee | 32768 | 1 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 272f08a8f65c8f0d | 32768 | 2 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 70a75ed35c478b2b | 32768 | 4 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 41ee7851c09e5cf5 | 32768 | 8 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bb6ee0c76948471f | 32768 | 16 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a276868387e31f1d | 32768 | 32 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f668c99d4cd4f76c | 32768 | 64 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d78688f258ca87d7 | 32768 | 128 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c247a555688c1cc1 | 32768 | 256 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 14c79aedfb4af531 | 32768 | 512 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e2fc0a2f944db914 | 32768 | 1024 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 1, "ep": 1, "pp": 8, "pp_partition": [12, 12, 12, 12, 12, 11, 11, 11]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| a6483cac9788b25c | 65536 | 1 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e987d0e56982ba96 | 65536 | 2 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 21ecf150c7429f4c | 65536 | 4 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8c6ee6dc5c747bea | 65536 | 8 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8e8be86c01e0c95b | 65536 | 16 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9fc9413979bc8784 | 65536 | 32 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a44356cdd8673e0f | 65536 | 64 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 649f145bdf880eb6 | 65536 | 128 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 746f424b986cefd2 | 65536 | 256 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b9c3cc556867a733 | 65536 | 512 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4dfcd7b1dc6db255 | 65536 | 1024 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 1, "ep": 1, "pp": 8, "pp_partition": [12, 12, 12, 12, 12, 11, 11, 11]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 6be54936af4fe3df | 131072 | 1 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 459974a654e81463 | 131072 | 2 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4fe977a3d0188374 | 131072 | 4 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5603384f11ace8c2 | 131072 | 8 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 052a1b3a9c1f8326 | 131072 | 16 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5fa15e048302bdd7 | 131072 | 32 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1d6d46a57d2ffd81 | 131072 | 64 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3e6b917fa633a779 | 131072 | 128 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f173489e9807df1b | 131072 | 256 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4f5626b7ac527d4d | 131072 | 512 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 68f87820d1e10be1 | 131072 | 1024 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [44, 49]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 869368edbfd9b0bb | 8192 | 1 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 150.352→— | — | 37.5879→— | — | 6.03726→— | — | 6.03726→— | — | 212.146→— | — |
| a106019bc24940ff | 8192 | 2 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 129.925→— | — | 64.9627→— | — | 6.90615→— | — | 6.90615→— | — | 212.27→— | — |
| b2d740fbfbe77c64 | 8192 | 4 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 102.166→— | — | 102.166→— | — | 8.64394→— | — | 8.64394→— | — | 212.518→— | — |
| 9a8054864539ca4d | 8192 | 8 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 71.5788→— | — | 143.158→— | — | 12.1195→— | — | 12.1195→— | — | 213.014→— | — |
| ceef4cc8c12eaceb | 8192 | 16 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 44.7712→— | — | 179.085→— | — | 19.0707→— | — | 19.0707→— | — | 214.006→— | — |
| 3c04f42fc80fb3aa | 8192 | 32 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.5976→— | — | 204.781→— | — | 32.973→— | — | 32.973→— | — | 215.991→— | — |
| 4abdab84443fef75 | 8192 | 64 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 15.3751→— | — | 246.001→— | — | 54.3202→— | — | 54.3202→— | — | 219.961→— | — |
| 78804e6a52ad01b7 | 8192 | 128 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.4778→— | — | 463.289→— | — | 58.2702→— | — | 58.2702→— | — | 227.901→— | — |
| 130450172847c7c1 | 8192 | 256 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.9646→— | — | 829.732→— | — | 66.1703→— | — | 66.1703→— | — | 243.78→— | — |
| 7871135007c03695 | 8192 | 512 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 10.5381→— | — | 1348.88→— | — | 83.5166→— | — | 83.5166→— | — | 275.538→— | — |
| cac6ca0e990c03ef | 8192 | 1024 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [44, 49]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 2be08a8848ad7960 | 16384 | 1 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 150.252→— | — | 37.5629→— | — | 6.04079→— | — | 6.04079→— | — | 212.176→— | — |
| bce37aba74c286bd | 16384 | 2 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 129.776→— | — | 64.8881→— | — | 6.91323→— | — | 6.91323→— | — | 212.331→— | — |
| 45b33f2aa82f4639 | 16384 | 4 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 101.981→— | — | 101.981→— | — | 8.65809→— | — | 8.65809→— | — | 212.64→— | — |
| 7043aedbeed69153 | 16384 | 8 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 71.398→— | — | 142.796→— | — | 12.1478→— | — | 12.1478→— | — | 213.259→— | — |
| 3f5f283c3e6d8bfe | 16384 | 16 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 44.6298→— | — | 178.519→— | — | 19.1273→— | — | 19.1273→— | — | 214.497→— | — |
| 714115ee77b86f3a | 16384 | 32 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.5052→— | — | 204.041→— | — | 33.0862→— | — | 33.0862→— | — | 216.973→— | — |
| b2929310a8e386bf | 16384 | 64 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 15.3085→— | — | 244.935→— | — | 54.5467→— | — | 54.5467→— | — | 221.924→— | — |
| 53528a6b3fd5324b | 16384 | 128 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.3601→— | — | 459.522→— | — | 58.7232→— | — | 58.7232→— | — | 231.826→— | — |
| 63d1e6a63266b695 | 16384 | 256 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.777→— | — | 817.726→— | — | 67.0763→— | — | 67.0763→— | — | 251.631→— | — |
| 11f780832896253a | 16384 | 512 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 10.2925→— | — | 1317.44→— | — | 85.3285→— | — | 85.3285→— | — | 291.241→— | — |
| fa550c8e4250c4bf | 16384 | 1024 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [44, 49]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| b7b212bce7777339 | 32768 | 1 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9757892919fa4911 | 32768 | 2 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b4c358248427aaf1 | 32768 | 4 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1c5b325d16d1ef79 | 32768 | 8 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2e786d0c41cd87da | 32768 | 16 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c0f6605f9f90938c | 32768 | 32 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 59ad4f17c1906b81 | 32768 | 64 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f0140302ac38058b | 32768 | 128 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 23c49d0759f104c9 | 32768 | 256 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6ee720f347b142d3 | 32768 | 512 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ae24540c46f2ad7f | 32768 | 1024 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [44, 49]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| c784533e183e75f7 | 65536 | 1 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a907a88cea7c8544 | 65536 | 2 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 06606927095df5ee | 65536 | 4 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d2219b09eb3f00da | 65536 | 8 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e71056f3d0a31bc0 | 65536 | 16 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6236752df2ff6e1a | 65536 | 32 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d3d9b11b50f98e1e | 65536 | 64 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e0a91a5ee24aefb8 | 65536 | 128 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 376c5cae708d6b25 | 65536 | 256 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 16650012a7ca262d | 65536 | 512 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2650e911e01b456a | 65536 | 1024 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [44, 49]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| f743d3fb889ec67c | 131072 | 1 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6b7d749679047b88 | 131072 | 2 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3ebc89dd580e1b59 | 131072 | 4 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9039603561881c73 | 131072 | 8 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6100fe0c7b56217e | 131072 | 16 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ecdbfe2b9712021d | 131072 | 32 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ebf977e71726d7f1 | 131072 | 64 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 94c7d4173a6391f3 | 131072 | 128 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5ab74641d357f923 | 131072 | 256 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 74c50d92991af4f8 | 131072 | 512 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4a39f2fdeeec9b96 | 131072 | 1024 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [48, 45]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 13dda9188f5e2953 | 8192 | 1 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 149.567→— | — | 37.3917→— | — | 6.03726→— | — | 6.03726→— | — | 204.444→— | — |
| 3d8b863d2135cf97 | 8192 | 2 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 129.299→— | — | 64.6493→— | — | 6.90615→— | — | 6.90615→— | — | 204.565→— | — |
| d894e015413d2500 | 8192 | 4 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 101.728→— | — | 101.728→— | — | 8.64394→— | — | 8.64394→— | — | 204.809→— | — |
| 37524d173ac91268 | 8192 | 8 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 71.3145→— | — | 142.629→— | — | 12.1195→— | — | 12.1195→— | — | 205.296→— | — |
| 7ae9700ab463b206 | 8192 | 16 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 44.6291→— | — | 178.517→— | — | 19.0707→— | — | 19.0707→— | — | 206.269→— | — |
| 88b72dde17bfa307 | 8192 | 32 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.5259→— | — | 204.207→— | — | 32.973→— | — | 32.973→— | — | 208.216→— | — |
| 7d793e3b34cf933b | 8192 | 64 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 15.3529→— | — | 245.647→— | — | 54.3202→— | — | 54.3202→— | — | 212.111→— | — |
| c2335bc247f5e67c | 8192 | 128 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.4453→— | — | 462.251→— | — | 58.2702→— | — | 58.2702→— | — | 219.899→— | — |
| 8b7ad40de914bd80 | 8192 | 256 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.918→— | — | 826.753→— | — | 66.1703→— | — | 66.1703→— | — | 235.476→— | — |
| fde338f9c0ab62cf | 8192 | 512 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 10.4804→— | — | 1341.5→— | — | 83.5166→— | — | 83.5166→— | — | 266.63→— | — |
| b59623e1e89dbd06 | 8192 | 1024 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | False→None | 7.42926→— | — | 1901.89→— | — | 120.988→— | — | 120.988→— | — | 328.937→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [48, 45]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| a8019f0553396c03 | 16384 | 1 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 149.468→— | — | 37.367→— | — | 6.04079→— | — | 6.04079→— | — | 204.472→— | — |
| d6650b52fddd118b | 16384 | 2 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 129.151→— | — | 64.5754→— | — | 6.91323→— | — | 6.91323→— | — | 204.622→— | — |
| d03e475fab4a6ac1 | 16384 | 4 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 101.545→— | — | 101.545→— | — | 8.65809→— | — | 8.65809→— | — | 204.922→— | — |
| 04fe5adce9ab4ad2 | 16384 | 8 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 71.1349→— | — | 142.27→— | — | 12.1478→— | — | 12.1478→— | — | 205.522→— | — |
| 59480c62e66e53bd | 16384 | 16 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 44.4886→— | — | 177.954→— | — | 19.1273→— | — | 19.1273→— | — | 206.722→— | — |
| c5712bbfd557b572 | 16384 | 32 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 25.434→— | — | 203.472→— | — | 33.0862→— | — | 33.0862→— | — | 209.122→— | — |
| cafc26ef82488191 | 16384 | 64 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 15.2865→— | — | 244.584→— | — | 54.5467→— | — | 54.5467→— | — | 213.922→— | — |
| e655f01b537081a5 | 16384 | 128 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.3281→— | — | 458.5→— | — | 58.7232→— | — | 58.7232→— | — | 223.523→— | — |
| 46b714aa856f2fa8 | 16384 | 256 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.7318→— | — | 814.833→— | — | 67.0763→— | — | 67.0763→— | — | 242.724→— | — |
| e077fc1e3f9e4768 | 16384 | 512 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 10.2374→— | — | 1310.39→— | — | 85.3285→— | — | 85.3285→— | — | 281.125→— | — |
| 0c7f3bc9bf8ec3e7 | 16384 | 1024 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [48, 45]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| a6aef9f79aa1dd55 | 32768 | 1 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a4d37786e8d0857f | 32768 | 2 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2ef7bc23b29c0d4f | 32768 | 4 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3cd404104f81a56a | 32768 | 8 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 17b59fdcf944a905 | 32768 | 16 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 11ad4951a980f218 | 32768 | 32 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 03301784d73c53db | 32768 | 64 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 353c256d94c80a8c | 32768 | 128 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a5e1689544defba3 | 32768 | 256 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dc7be4bb8363f3b9 | 32768 | 512 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 696547ac86db4f20 | 32768 | 1024 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [48, 45]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 0408dc8e3065ffe7 | 65536 | 1 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 55b7591ad31e0c16 | 65536 | 2 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 95bc062e153b8da7 | 65536 | 4 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 39dddb89adf3968e | 65536 | 8 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ecf02e594f2a6269 | 65536 | 16 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d18bd4292f8410c1 | 65536 | 32 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 446aa3cfa78e32b5 | 65536 | 64 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c5089fc75fb8cef8 | 65536 | 128 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f6afa52171c8b52a | 65536 | 256 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 82ec45ea228be9e5 | 65536 | 512 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cc54968c00f282f4 | 65536 | 1024 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [48, 45]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 93ba07b20cc7599b | 131072 | 1 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d724950cfc79b131 | 131072 | 2 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1bc2e7458d04c0e1 | 131072 | 4 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5db20541ce3446a7 | 131072 | 8 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fea271cab5cb024b | 131072 | 16 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e10da7b6be8e5273 | 131072 | 32 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b0262b520ff5dc4c | 131072 | 64 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ecdde63885e1bb19 | 131072 | 128 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 48b90b2e9ef596ff | 131072 | 256 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 99c24503e69eee91 | 131072 | 512 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5c73261d546c72c6 | 131072 | 1024 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [49, 44]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| ea5abfe448ee4d17 | 8192 | 1 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 170.588→— | — | 42.647→— | — | 6.03727→— | — | 6.03727→— | — | 208.736→— | — |
| b4d51123dc2cf54b | 8192 | 2 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 148.126→— | — | 74.0632→— | — | 6.90618→— | — | 6.90618→— | — | 208.86→— | — |
| 43b2e43314735de1 | 8192 | 4 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 117.126→— | — | 117.126→— | — | 8.644→— | — | 8.644→— | — | 209.108→— | — |
| 753f415962224ba3 | 8192 | 8 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 82.5669→— | — | 165.134→— | — | 12.1196→— | — | 12.1196→— | — | 209.604→— | — |
| 44a0926e6d3671e6 | 8192 | 16 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 51.9248→— | — | 207.699→— | — | 19.0709→— | — | 19.0709→— | — | 210.595→— | — |
| 5c1288df428c3941 | 8192 | 32 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 29.8036→— | — | 238.429→— | — | 32.9735→— | — | 32.9735→— | — | 212.579→— | — |
| dccad23ad8976f06 | 8192 | 64 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 18.0493→— | — | 288.789→— | — | 54.3212→— | — | 54.3212→— | — | 216.545→— | — |
| 3044176ff513660d | 8192 | 128 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 17.0427→— | — | 545.366→— | — | 58.2723→— | — | 58.2723→— | — | 224.477→— | — |
| 6532a21abead0360 | 8192 | 256 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 15.3325→— | — | 981.278→— | — | 66.1744→— | — | 66.1744→— | — | 240.342→— | — |
| 7f33bab8ccf6aaf9 | 8192 | 512 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.5327→— | — | 1604.18→— | — | 83.5247→— | — | 83.5247→— | — | 272.072→— | — |
| 27e175fa4e4e7267 | 8192 | 1024 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [49, 44]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 3682a5554ec1493c | 16384 | 1 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 170.485→— | — | 42.6213→— | — | 6.04081→— | — | 6.04081→— | — | 208.765→— | — |
| 296dc35624afa752 | 16384 | 2 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 147.971→— | — | 73.9856→— | — | 6.91326→— | — | 6.91326→— | — | 208.917→— | — |
| ac20d2e623021e44 | 16384 | 4 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 116.932→— | — | 116.932→— | — | 8.65816→— | — | 8.65816→— | — | 209.221→— | — |
| ec43e184f055028a | 16384 | 8 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 82.3743→— | — | 164.749→— | — | 12.148→— | — | 12.148→— | — | 209.83→— | — |
| cb150c5fdccd4336 | 16384 | 16 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 51.7726→— | — | 207.09→— | — | 19.1275→— | — | 19.1275→— | — | 211.048→— | — |
| 5e4f8164f435483b | 16384 | 32 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 29.7033→— | — | 237.627→— | — | 33.0867→— | — | 33.0867→— | — | 213.485→— | — |
| aa8287486bd46c64 | 16384 | 64 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 17.9758→— | — | 287.614→— | — | 54.5477→— | — | 54.5477→— | — | 218.357→— | — |
| 7c3d91f56a496f57 | 16384 | 128 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 16.9121→— | — | 541.188→— | — | 58.7252→— | — | 58.7252→— | — | 228.101→— | — |
| 0c22323d9735bae9 | 16384 | 256 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 15.1224→— | — | 967.834→— | — | 67.0804→— | — | 67.0804→— | — | 247.59→— | — |
| eec4c0e4a0133aaf | 16384 | 512 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 337032, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 12.2544→— | — | 1568.56→— | — | 85.3366→— | — | 85.3366→— | — | 286.567→— | — |
| 577403cfe333bd69 | 16384 | 1024 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [49, 44]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| c93003631109746e | 32768 | 1 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1b531ac37aaf349c | 32768 | 2 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6572e2f7292902f6 | 32768 | 4 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 80ea45dee40e600d | 32768 | 8 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a1d3c489d7dda5a7 | 32768 | 16 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 302b6d3af31365b1 | 32768 | 32 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f8db28d67779a2dc | 32768 | 64 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8e4963cf49ad4887 | 32768 | 128 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 81a0e9711b46e137 | 32768 | 256 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6a3869716c7b1c13 | 32768 | 512 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 88ba421897ac6345 | 32768 | 1024 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [49, 44]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 0ed729b294da101d | 65536 | 1 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fd58480d17186047 | 65536 | 2 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dccfe9c7f5b65834 | 65536 | 4 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 125ba2f19d4f0a83 | 65536 | 8 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1f6464c30e8d8823 | 65536 | 16 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9979d516397b61f4 | 65536 | 32 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 249a27ad48fb38bb | 65536 | 64 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1207751d025c9637 | 65536 | 128 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 91f3fafbf5cbff33 | 65536 | 256 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 52d1834e63aff01f | 65536 | 512 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7f3cabc30355c39b | 65536 | 1024 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## initial_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [49, 44]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| b542f206fac57130 | 131072 | 1 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 007117018b688be8 | 131072 | 2 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a780904f69208f80 | 131072 | 4 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eca8b0957c82c3cc | 131072 | 8 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 45adf1557b1a426f | 131072 | 16 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e819106a788aebbf | 131072 | 32 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d7ac2cd97c3860fc | 131072 | 64 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 250c50b2c604944f | 131072 | 128 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d7351216ea1fb013 | 131072 | 256 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 185f6ae6130d6db8 | 131072 | 512 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3289726a57dc15c4 | 131072 | 1024 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / table1_anchor

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| d5c399a2019543dc | 8192 | 1 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fb2387ad4aecc9fb | 8192 | 2 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5c2e18703a5d6334 | 8192 | 4 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c983d9ce8979f65a | 8192 | 8 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→ok | {"physical_weight_slices": 2656135, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→{"physical_weight_slices": 2654686, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"} | True→True | 117.619→193.666 | 64.6549 | 117.619→193.666 | 64.6549 | 9.53841→6.43565 | 32.529 | 9.53841→6.43565 | 32.529 | 222.227→195.433 | -12.0571 |
| 9c68b2d8813494f6 | 8192 | 16 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8c0a10c574b67692 | 8192 | 32 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 86dcd4a79004ef14 | 8192 | 64 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eec0264b3e816d39 | 8192 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 2656135, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 32.8752→— | — | 526.003→— | — | 32.7205→— | — | 32.7205→— | — | 231.082→— | — |
| 2b247d6c54e477a5 | 8192 | 256 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b9b379f0e4a41ebe | 8192 | 512 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a4bfce291e29a178 | 8192 | 1024 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / table2_strategies

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| eec0264b3e816d39 | 8192 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 2656135, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 32.8752→— | — | 526.003→— | — | 32.7205→— | — | 32.7205→— | — | 231.082→— | — |
| b5a81c09a27d4a90 | 8192 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b94e03d8c05f4f27 | 8192 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fed88b218706fb85 | 8192 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 633e4b25c5d136c1 | 8192 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 25c6d6ba9ca905e3 | 8192 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→ok | {"physical_weight_slices": 2654893, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→{"physical_weight_slices": 2654686, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"} | True→True | 36.1943→37.0779 | 2.44112 | 579.109→593.246 | 2.44112 | 30.621→30.3456 | 0.899395 | 30.621→30.3456 | 0.899395 | 204.208→200.38 | -1.87443 |
| ce5edf455aed4787 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1ae57aad75635376 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c206685811323dc8 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e75468438e89b916 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1b64cf7bccbf7fcf | 8192 | 128 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 1328511, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.685→— | — | 469.921→— | — | 56.9912→— | — | 56.9912→— | — | 218.677→— | — |
| f27cbd810bb043cc | 8192 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7967b5d8b9473cd1 | 8192 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4b5ceda05a04d471 | 8192 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e95ebedbee127962 | 8192 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9d3eb35a43b3f45c | 8192 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7d561f904d42c46c | 8192 | 128 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b9dbc53362e9059a | 8192 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 312cf3ad7f6e9ff7 | 8192 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| db1cd816c93fb05c | 8192 | 128 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 95fe148bafdf96e1 | 8192 | 128 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b732427c50f5b321 | 8192 | 128 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 03f360aa13d299ef | 8192 | 128 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / table3_contexts

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| eec0264b3e816d39 | 8192 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 2656135, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 32.8752→— | — | 526.003→— | — | 32.7205→— | — | 32.7205→— | — | 231.082→— | — |
| 90f646cfb207f92f | 16384 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| efe8ca81d0ed418b | 32768 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fffb15de718a271e | 65536 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 452925734de6ffca | 131072 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 8, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 8, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| d5c399a2019543dc | 8192 | 1 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fb2387ad4aecc9fb | 8192 | 2 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5c2e18703a5d6334 | 8192 | 4 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c983d9ce8979f65a | 8192 | 8 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→ok | {"physical_weight_slices": 2656135, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→{"physical_weight_slices": 2654686, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"} | True→True | 117.619→193.666 | 64.6549 | 117.619→193.666 | 64.6549 | 9.53841→6.43565 | 32.529 | 9.53841→6.43565 | 32.529 | 222.227→195.433 | -12.0571 |
| 9c68b2d8813494f6 | 8192 | 16 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8c0a10c574b67692 | 8192 | 32 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 86dcd4a79004ef14 | 8192 | 64 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eec0264b3e816d39 | 8192 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→UNTESTED | {"physical_weight_slices": 2656135, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 32.8752→— | — | 526.003→— | — | 32.7205→— | — | 32.7205→— | — | 231.082→— | — |
| 2b247d6c54e477a5 | 8192 | 256 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b9b379f0e4a41ebe | 8192 | 512 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a4bfce291e29a178 | 8192 | 1024 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | oom→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 8, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 8, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 4182d976766b0bec | 16384 | 1 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2acfd69ec413aba8 | 16384 | 2 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3b7c67b58b34fc74 | 16384 | 4 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8777fc893ce5257c | 16384 | 8 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 071c1d6c2a546ab1 | 16384 | 16 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e7b851695b27b233 | 16384 | 32 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4fbd6bbb94fc7b23 | 16384 | 64 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 90f646cfb207f92f | 16384 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3d514773d44022f0 | 16384 | 256 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 16f7c70ccb3f4dac | 16384 | 512 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | ok→ok | {"physical_weight_slices": 2656135, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→{"physical_weight_slices": 2654686, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"} | True→True | 25.3237→27.1513 | 7.21713 | 1620.72→1737.68 | 7.21713 | 45.8425→45.2296 | 1.33693 | 45.8425→45.2296 | 1.33693 | 266.664→239.87 | -10.0479 |
| 351bfe54654a8b27 | 16384 | 1024 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 8, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 8, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| f76a460410ce348f | 32768 | 1 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d888d97fc0e7deee | 32768 | 2 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0a752f343e40b3b5 | 32768 | 4 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 571e35337a0430e4 | 32768 | 8 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d9cbaae253900710 | 32768 | 16 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c892052a632864df | 32768 | 32 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cee34163c85193f0 | 32768 | 64 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| efe8ca81d0ed418b | 32768 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3d1945cf14475711 | 32768 | 256 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f23a691886b57acf | 32768 | 512 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 070b54239b58b0e7 | 32768 | 1024 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 8, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 8, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 1f2c239c83eba336 | 65536 | 1 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c84e9a136c31cf36 | 65536 | 2 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9a49899e32bfa286 | 65536 | 4 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 34efaacbb4269b99 | 65536 | 8 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dc47bf433928d8f2 | 65536 | 16 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6556d68934f27ebe | 65536 | 32 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 66667fb8c06b7358 | 65536 | 64 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fffb15de718a271e | 65536 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4e164f502fea31cb | 65536 | 256 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2bd7d6f8062ec201 | 65536 | 512 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 556970f65aac89a7 | 65536 | 1024 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 8, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 8, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| f904cb8b4b61a5c8 | 131072 | 1 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0077faecaf47a7ad | 131072 | 2 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 760d28a80d670bb9 | 131072 | 4 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fa3adbf1e104f3fe | 131072 | 8 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a45b03c0e5853f6c | 131072 | 16 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 60d85823d7e71788 | 131072 | 32 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 30bb3a71b5259d40 | 131072 | 64 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 452925734de6ffca | 131072 | 128 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 345f18d316a0a5e5 | 131072 | 256 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 58e776fe67dc7336 | 131072 | 512 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4aacec9c089e4e61 | 131072 | 1024 | PP1/[93] EP8 ADP8 ATP1 DCP1 CP1/DP8 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 3c18731c1e52bd04 | 8192 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0a9b14faf01e0814 | 8192 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fd572ab36cd30340 | 8192 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| da39fdc1ebf3a2ab | 8192 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 373f6d6263a32ce6 | 8192 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 806b8920d1caa6b4 | 8192 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 833d22b060d4aefc | 8192 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b5a81c09a27d4a90 | 8192 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c4c5d6e19a0e88c0 | 8192 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 26390fb20221ed53 | 8192 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2cecadb57bfecc53 | 8192 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| f994c6a53d9c9acd | 16384 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ccc9eb0a6f70d732 | 16384 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 75d1f04552bd5917 | 16384 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ea7f1f85dd2bd682 | 16384 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c3e6182cd540af34 | 16384 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bc1bc8594dd588e1 | 16384 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ba53058af325724b | 16384 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 16dc56bc6b4c8e10 | 16384 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9f7c249b6ff11877 | 16384 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 992df4601d486cb5 | 16384 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 42dc96bda1dd0ed7 | 16384 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 423addbe0ff7cd52 | 32768 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c1aa9b9720628141 | 32768 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 26d26c5503d58bd3 | 32768 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| be72a61fc433e29f | 32768 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| caa3a9621f83feb4 | 32768 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c5315452b882b857 | 32768 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 05366ae55e908740 | 32768 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 47f7789258971075 | 32768 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a22d50d34d763f49 | 32768 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 636efb3f2991dbca | 32768 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4f070b7b1ac508d5 | 32768 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| a48dc91e5fec6648 | 65536 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b441dc53eea2a3fe | 65536 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 34298061fc854adc | 65536 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8025517e0ce8e645 | 65536 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 59a2859bdc905551 | 65536 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d2e83dced1d31f93 | 65536 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 88b80f137ff0b456 | 65536 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4aee050e505df7bd | 65536 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3f38a3974d51b272 | 65536 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8e8c3c6a45d37f5d | 65536 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5cee471caa230e68 | 65536 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 736792f829702d9c | 131072 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e1c9e26cf712cc27 | 131072 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 61befcbb937ac86e | 131072 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fe08b58c91f54433 | 131072 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| efbf92e6f0c81531 | 131072 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3b8f69a721e96caf | 131072 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2d6552ec8b348e9e | 131072 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 51f157cefd968cca | 131072 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 67cbbc4c3fb72a6c | 131072 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 16e8141832c55e5e | 131072 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2a045bb9a2d80da4 | 131072 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| de5a6cad93b358b1 | 8192 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 80d0742b95b3d647 | 8192 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 72f415eec365221f | 8192 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 11ff8a2f75abd8a8 | 8192 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 46a9a11d68317a97 | 8192 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f1659656ca3f492d | 8192 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f9c892a6e24d2a5a | 8192 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b94e03d8c05f4f27 | 8192 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d2af65b308edb21c | 8192 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5ea377320c028da0 | 8192 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 178ef0bd55dd7f1c | 8192 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 50b092221c5a9123 | 16384 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7b1279f77b247f71 | 16384 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 71d4daa34aab0a99 | 16384 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a1b03c26c9d176ed | 16384 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 68377952085dce4d | 16384 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 604ab34e38a9df0a | 16384 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7df46a8e1c7e857c | 16384 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c877c39fc82844b5 | 16384 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 83c39f76aceea9ac | 16384 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 304f9352dd5b813c | 16384 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7c9f304fbde496d1 | 16384 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 476a3f402ed74caf | 32768 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 94894625c940ada9 | 32768 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 06302d4ca89be084 | 32768 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 451d096991d82f4f | 32768 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 15a0fc07617c2a7d | 32768 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3c2dd9406715b2f3 | 32768 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2c0118e1685af806 | 32768 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f185893df49b87bc | 32768 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 88b0d7b806cc7ecb | 32768 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f53b9580a7b5d32d | 32768 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0a78e2018e1b1612 | 32768 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| fbae0b254eca0165 | 65536 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8d319c799f9c8b32 | 65536 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7daafaac23e12660 | 65536 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a7f54af7a56ff335 | 65536 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 69232044b0f56953 | 65536 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e9e20c4aad1fd59e | 65536 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ba3db4b6afac553f | 65536 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 35088887cd8e7e1b | 65536 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6c85d40de3025d79 | 65536 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d263aed0ba5e392e | 65536 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6c4a86c21b79bd31 | 65536 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 4, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 4, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| f30704f9cb97ae29 | 131072 | 1 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a79676956c4fa84b | 131072 | 2 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0a048643cd321ebb | 131072 | 4 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3f0050f6abfcbf9f | 131072 | 8 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 48db1da5321e15e8 | 131072 | 16 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e706181b6341afa1 | 131072 | 32 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b06684d3eb0703ce | 131072 | 64 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a85c3647f6799a3c | 131072 | 128 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cdff11184564a487 | 131072 | 256 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 60d2f17b9e0d6683 | 131072 | 512 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4192fdb06304f7eb | 131072 | 1024 | PP1/[93] EP8 ADP4 ATP2 DCP2 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| cee21f9c8acf7bd3 | 8192 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 084c97bca7681b75 | 8192 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0f53a31f4b69f525 | 8192 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cf3ad1e9592a8daf | 8192 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 17a3d498b13fe6e5 | 8192 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7db6b1eefeff1c39 | 8192 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b1adcaeef3bd6152 | 8192 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fed88b218706fb85 | 8192 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 70063b56d0f2f9e0 | 8192 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b6aff6fc4095de3b | 8192 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b93d290512f52864 | 8192 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 7295c7c99b47707d | 16384 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8db5f4e5fac292c3 | 16384 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ffdd06f6ed3f8ad1 | 16384 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3df98aade9b4b792 | 16384 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7dfcb89f82ddbcae | 16384 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0ce148995c8068db | 16384 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bbe07640a12d726c | 16384 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c6a680fac42f9618 | 16384 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a87dc838650893be | 16384 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ad8ba3030e931037 | 16384 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ae4254c8f20b757f | 16384 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| ee917f2798930c39 | 32768 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c00896133b6e3f52 | 32768 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dd8162e0b525a12d | 32768 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0bdef02ddfa04fe8 | 32768 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4976fc11c8fbd28c | 32768 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cde6d1eed7d73613 | 32768 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b1c656f7911ce9fe | 32768 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c1c252951c01cd83 | 32768 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7ec23a42171d223f | 32768 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2ac98d37b131d29c | 32768 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0bf97c59021997cf | 32768 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 6e947286699b0015 | 65536 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e7b854274afb2134 | 65536 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fedcbdb84985bf0d | 65536 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| de46e771afd6d38a | 65536 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4b00d9a20eb1467a | 65536 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d8485be3b6fad3b7 | 65536 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3ac5486af478b1bb | 65536 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d4b7fec6a34a4511 | 65536 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 478ed6b03109eb7d | 65536 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 87c3980e9442c107 | 65536 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b139077bff131af7 | 65536 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 9d2b410ce3f2a4d0 | 131072 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e6f822264cbd1245 | 131072 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c65041dd04ba83de | 131072 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fd1507d702870e66 | 131072 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 145b1ede69fa7a43 | 131072 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 54241898177e653c | 131072 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 46a86a7712ee9ed4 | 131072 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8b3193ddbebc7be7 | 131072 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7a7d85be2775d10b | 131072 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 867322518c4e4dae | 131072 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eab68df6f239d54b | 131072 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| c45014156aaae082 | 8192 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a527aeb152466264 | 8192 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4fe246688c14153e | 8192 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 68779743862cd74b | 8192 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a6d7d10261a40708 | 8192 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 52ee543b34d2e217 | 8192 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f1c198636decd22c | 8192 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 633e4b25c5d136c1 | 8192 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 36d2c39c45961c4e | 8192 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0b206336ce33eeea | 8192 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3fdfe50141e72278 | 8192 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| ff6c83de56d53093 | 16384 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3e40b8bfe49be932 | 16384 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ec6b8cff25a6f11a | 16384 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9c557d156eba9efd | 16384 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 06e3152a1797fe78 | 16384 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 65360b2a68724269 | 16384 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dcfd014c931f8a67 | 16384 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 651e246dada608f8 | 16384 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ac3b805aae0765bc | 16384 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 22c158ad3573caab | 16384 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a6532ff5e8fbba01 | 16384 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 22ecdca7f7269e29 | 32768 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0bc4f7b01d6080ea | 32768 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7c562af9ff7ebd1e | 32768 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 408fbcf28adf4c26 | 32768 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c328338211d2242f | 32768 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b2a018c64b204d62 | 32768 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 98b60ea254d4399b | 32768 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2dadcb340f8dfec1 | 32768 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9a5902c4dffa138f | 32768 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8f7a100476db25ca | 32768 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 06d3d93f0453c89f | 32768 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 9d39831261176344 | 65536 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 83e234e465f80987 | 65536 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 039281ee17296bc5 | 65536 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e1879b3c4f2921ed | 65536 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 18c30e226cdd63eb | 65536 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e1b07e1f90b9cdf6 | 65536 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f1e5c87e42e7af44 | 65536 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3348aa024e330ef7 | 65536 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 52d489a7fd31c5ca | 65536 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c4d550c47532debf | 65536 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 58210cf3c78e10cf | 65536 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 2c754e824c390441 | 131072 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 251b4e1b1baaca30 | 131072 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2dff0668709e77e0 | 131072 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 254b124dc2c3db51 | 131072 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9bb24bc12b7f4916 | 131072 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3474d5fc6e44c8df | 131072 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ea42d1c93e2450e5 | 131072 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bf2fdf31e216451c | 131072 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 49be8b421a16f9e2 | 131072 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c183d80554c79149 | 131072 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 262f2fa8bbceebe9 | 131072 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 2236b352b57285d2 | 8192 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2b178ece81e27d58 | 8192 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f7f04d5a6e9fb1ab | 8192 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bafbb36164bdf90f | 8192 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1a0f1ac2f950953d | 8192 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fd6d01cc108e8965 | 8192 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 271e761663abf2ea | 8192 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 25c6d6ba9ca905e3 | 8192 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | ok→ok | {"physical_weight_slices": 2654893, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→{"physical_weight_slices": 2654686, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"} | True→True | 36.1943→37.0779 | 2.44112 | 579.109→593.246 | 2.44112 | 30.621→30.3456 | 0.899395 | 30.621→30.3456 | 0.899395 | 204.208→200.38 | -1.87443 |
| 43a4c69e1bd8c74d | 8192 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 73103761298938c9 | 8192 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ccfc42de9fb42e8f | 8192 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| abbb9ee0479418d3 | 16384 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 94a0fac3c470951b | 16384 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fb6495996b8c4570 | 16384 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 14a9aa116993a03e | 16384 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 53a6f5a77fa3a829 | 16384 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 777a19b5be38cf37 | 16384 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c688b22078b2031c | 16384 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e6ec2454a832a163 | 16384 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 76f647f55dc77429 | 16384 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1868d9e69e4c01e1 | 16384 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3c70e87d4eb231b1 | 16384 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| df7f6923f0203126 | 32768 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dae1d17a528c827d | 32768 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4d49df36fc886cf3 | 32768 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| df9f6eca365d6115 | 32768 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 25b716c62dc7700e | 32768 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b7159983828037fb | 32768 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9bcffc4e0448d2a2 | 32768 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5d465130b2f90215 | 32768 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 415ee8a044a35404 | 32768 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9bcf4aea6089a278 | 32768 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9c69e2e8f109ae26 | 32768 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 8c1339e5d77d55b2 | 65536 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0bbe8c7badb552c2 | 65536 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ba21d133261b6614 | 65536 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 22d2558e130139b8 | 65536 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f623bd0f80944214 | 65536 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3840620f60c5d4d3 | 65536 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7de6c49a8a377eb0 | 65536 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ed912e41a59a6ebc | 65536 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a17aec533593e21e | 65536 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 51f05a731b4130f6 | 65536 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 653cb84629cbca10 | 65536 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 2, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 426404e854950d8b | 131072 | 1 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 779f4672e589fd31 | 131072 | 2 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 91e41fccaef4a4ba | 131072 | 4 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4e3e2327ea0ba7bf | 131072 | 8 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5b6a18341e3b3983 | 131072 | 16 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bc3ba932258ed3da | 131072 | 32 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d5b3a19735632db7 | 131072 | 64 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c534ff21f12d185c | 131072 | 128 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0895ebde3ba841a0 | 131072 | 256 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e72868334ad0d8f7 | 131072 | 512 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5de263f72a9a1d9f | 131072 | 1024 | PP1/[93] EP8 ADP2 ATP4 DCP4 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 1, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| a6035b8bbb17f80d | 8192 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 569ebf14525e59cd | 8192 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fb4265fc2be9fc38 | 8192 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fc6df80914d26d9f | 8192 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5b73d834ef715008 | 8192 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8f2f653787514d10 | 8192 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 52358cb6952beaa6 | 8192 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ce5edf455aed4787 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b56da9c93231b184 | 8192 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8949570de21aa73b | 8192 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7630fdedcb316336 | 8192 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 1, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 5dca65ac1fbe0d0f | 16384 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5837515639b69ccd | 16384 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0dbc15b8a7eafd09 | 16384 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6ac25d8fd687a7c6 | 16384 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a0fdac94c0537d0d | 16384 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9cfcea230c20e840 | 16384 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f4d3a2d595a417ab | 16384 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cb41ce111fc644ae | 16384 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 876956a9ccdd2f61 | 16384 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8e6cf00dbc88b268 | 16384 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 53fbcb8c0de78e03 | 16384 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 1, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 5c57c7405cf7be54 | 32768 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 083f91e4c73025e9 | 32768 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c32f8ced2dabc37c | 32768 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f8d3ca0e53b3fa35 | 32768 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 43a76d2ca4df70c9 | 32768 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b1a662e6ec98356b | 32768 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2a92acc441adbb2d | 32768 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c19c2244023077a6 | 32768 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cf8ef6c238592701 | 32768 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7314a3f83d95a6d9 | 32768 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6c9eec7c393a6239 | 32768 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 1, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 88a89ff641637a22 | 65536 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 686240e2a378c1f5 | 65536 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 37459994ac1e8abf | 65536 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7207facc97517558 | 65536 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0454155edb2abad0 | 65536 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a7c3eba124173aa4 | 65536 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6f42d3b0d7339061 | 65536 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 76dd65a74a557c3a | 65536 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a94464e1f621cf99 | 65536 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a3e58a2fbbafbb00 | 65536 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 772fd23c17a3bf1e | 65536 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 1, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| e1329fce41aed2b9 | 131072 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 831711022deadfb7 | 131072 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3dab7268bd41ed4e | 131072 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5dc6440bf460201e | 131072 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bac41d9d9ccd44f8 | 131072 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d5dc0b3553d5f9a5 | 131072 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4ef0e48b5d28447e | 131072 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 05e3815927cbeea4 | 131072 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a25dbc04fe037723 | 131072 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8550067000efb883 | 131072 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 36b49c4981ccc60b | 131072 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 2, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| db4ca8a03d1da4c9 | 8192 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 89ab979e2f6ef58d | 8192 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2580da457cec9b67 | 8192 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 51a4d54d2f14de54 | 8192 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5d83dc51f02dfbf8 | 8192 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cb192b188edcdd77 | 8192 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| aaa5a429c0fd260a | 8192 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1ae57aad75635376 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ca1da2be3af08723 | 8192 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8f945e507478fa40 | 8192 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0886b947802704bc | 8192 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 2, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| bb28e2a09a79969d | 16384 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2c9056836e9bbbc2 | 16384 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 827d65ba4dc6b71e | 16384 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 81d5d31ff681dec9 | 16384 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2fc65484d62fbdb7 | 16384 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 340a771f7bcea817 | 16384 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e83eb24efb2b48c4 | 16384 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 05b9dc54f4b50e3d | 16384 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3265e9cddae61987 | 16384 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b3027905f9a93bcf | 16384 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 119fa595470842d8 | 16384 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 2, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| e84439dd62213c5b | 32768 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 25137d7c365ee08a | 32768 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 468581b4969451e6 | 32768 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1181383ba1a784a0 | 32768 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 686b35b58fc08e6c | 32768 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 429625f2d18beab3 | 32768 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a8d5708b5d7f0db3 | 32768 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0823856039e25618 | 32768 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4e04e4f7dbfe9f49 | 32768 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 50b155d907e467be | 32768 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 516e7cb2486b1688 | 32768 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 2, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| be024dfe1604f3f0 | 65536 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 936f622ab1d4ad13 | 65536 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 954c1ea21a9a9697 | 65536 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 28fb2cdbbc28facc | 65536 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 402c439be4793be8 | 65536 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 071ea9e9218202b0 | 65536 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1cf86816ee57114b | 65536 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 52508de1cb988a85 | 65536 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f1f40f9bb53b10fe | 65536 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9ad3966a3527f39d | 65536 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d6d3069bd04d580c | 65536 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 2, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| cf68d71a2e7c48ec | 131072 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5d29d58b7b5d1455 | 131072 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3368c320c3840f14 | 131072 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 81dd1d9be4ee0920 | 131072 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 71c357c5b639cbc5 | 131072 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 70746a459a685e4a | 131072 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 077b7faef8e9a097 | 131072 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 71da68e67a3bc085 | 131072 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7c141bf7503ea062 | 131072 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a45b724e23acdb34 | 131072 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 62460e68dd536a54 | 131072 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 4, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 4d9c97903fee8e08 | 8192 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c322ae79df4d45c7 | 8192 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3048e22bbdcc96a8 | 8192 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c0bd49376d989cf2 | 8192 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 55ac7b153986d1ea | 8192 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 330108cf48b5be50 | 8192 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| deb850861a547974 | 8192 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c206685811323dc8 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7fea18f6d460897d | 8192 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f6ce60e387226810 | 8192 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 164bf488fabacffc | 8192 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 4, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| fdc662370f17dba5 | 16384 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b6bee8a7f47e9d0e | 16384 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ef4a1cb8d107d454 | 16384 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6e1fa73f28edd583 | 16384 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4a977845d8c6dc76 | 16384 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0623765b9af5cb26 | 16384 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 163803d7ab421637 | 16384 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 49f1c9669ce54dd3 | 16384 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f9293967bc05aab9 | 16384 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dfde2c99b6750a58 | 16384 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 23b0aaac5ba5cef3 | 16384 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 4, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 6347d98e49bb6905 | 32768 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7ffcc1f1bb55dd37 | 32768 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9638d5c84af99250 | 32768 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5856630e5b5c3700 | 32768 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 44cd5ab305262003 | 32768 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 14958cc6e78f390b | 32768 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 01baa7e1bed4c761 | 32768 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7ba04795ddb040e5 | 32768 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b6360b39dc90c402 | 32768 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b291ff9c75e4c911 | 32768 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b73d867edac0eccb | 32768 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 4, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 5bcb63acf69adc14 | 65536 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 27d3b7305e5c258b | 65536 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b532a92d0ef0263f | 65536 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 79ff5f9eb64530a5 | 65536 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1b74a7d2db3db0d6 | 65536 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f24b92b458c308d7 | 65536 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 65b583d4eb1ac4fd | 65536 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 653cd1875c1fb069 | 65536 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 34afa43d39eca254 | 65536 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a42b4a5d7786c80d | 65536 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f95a822c8dbe1017 | 65536 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 4, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 4fbaba7354b4a07a | 131072 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f02ff49e799d4694 | 131072 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bcfb819d8aff30d1 | 131072 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 61baaf1fab2c5e25 | 131072 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 26f311b1b90a9ce7 | 131072 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3be6bbae1742153b | 131072 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 28fe7ba2bfe9bbf0 | 131072 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3e2eaec114cd0a9c | 131072 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 21eadf3155cc2663 | 131072 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1730cebf7c6a7c1d | 131072 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a648cd5613f896fa | 131072 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 8, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 6d0b09fbc6c48e97 | 8192 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 986d4e79117c8260 | 8192 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0b2d9f842fa7b21e | 8192 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8ffc78e4a2e86bce | 8192 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2c7747f30fa70eef | 8192 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ace66e5ae3c4558c | 8192 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fbc88fda0e52e7f0 | 8192 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e75468438e89b916 | 8192 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3b5d89ceef9ff94d | 8192 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2910fa24e430c601 | 8192 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 532dbfc0f3034da6 | 8192 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→ok | {"physical_weight_slices": 2654686, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→{"physical_weight_slices": 2654893, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"} | True→True | 20.3375→20.0314 | -1.50537 | 2603.2→2564.02 | -1.50537 | 72.3142→70.0438 | 3.13956 | 72.3142→70.0438 | 3.13956 | 265.933→269.76 | 1.43936 |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 8, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| f2ee13ce4b01333d | 16384 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a742aec91c7b7576 | 16384 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1c493de0cd72ec8b | 16384 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1d1ca27a730df358 | 16384 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d967eba1f2a60713 | 16384 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 589a53a0f77293ad | 16384 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e88041c70580e62f | 16384 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 309818f4690885ba | 16384 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| aa04f450c089cbcd | 16384 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e08aeebb302d044b | 16384 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 60d37bae11c0302c | 16384 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | ok→UNTESTED | {"physical_weight_slices": 2654686, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 19.6147→— | — | 2510.68→— | — | 74.1261→— | — | 74.1261→— | — | 280.428→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 8, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| f8fc9e1394aad74a | 32768 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bdd37dc13f37d13a | 32768 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3ab51ff4b6c2ba4a | 32768 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f3f94ccb3ceae5ce | 32768 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 376cd9df72fe6109 | 32768 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b6fe5d635a03fdbd | 32768 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e27ebee9276dbdc7 | 32768 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c900cc50ea930e05 | 32768 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| abbdc05307ef8985 | 32768 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ea6e7faa4d7ca2d3 | 32768 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6da0d8988d3ae04a | 32768 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 8, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| c54d6b7feb9fde89 | 65536 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 839bce08223c716a | 65536 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1a98c38042a5f38f | 65536 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7c9fa87c7ff6954e | 65536 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f0d0e313461ac1ff | 65536 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a9eea4db55381307 | 65536 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 04745484feebbf03 | 65536 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b0cc98987e174135 | 65536 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8dbbe80b1a3e72bf | 65536 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| be4db7cebcb708af | 65536 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c77dab30cc2d32ea | 65536 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 8, "cp": 1, "dcp": 8, "dp": 1, "ep": 8, "pp": 1, "pp_partition": [93]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 7c693c1f6690f9e2 | 131072 | 1 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5aad89a585deb810 | 131072 | 2 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 96a9c003161a0547 | 131072 | 4 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b27f8b9c0b30a177 | 131072 | 8 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2e9758f7987ec79d | 131072 | 16 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 983cd9e47e55f2ae | 131072 | 32 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1c6bfe12df8509ef | 131072 | 64 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 16660351f1761287 | 131072 | 128 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 815e58a18b3c48c7 | 131072 | 256 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 83aa287e7a569e17 | 131072 | 512 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5c32611304898cde | 131072 | 1024 | PP1/[93] EP8 ADP1 ATP8 DCP8 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 4, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 4, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 30f3e2c196789705 | 8192 | 1 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a7d1c0ef196fb4ac | 8192 | 2 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 58baee4a13e20867 | 8192 | 4 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 03f90934e99b1975 | 8192 | 8 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1485c16c61734e25 | 8192 | 16 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1e907674defc919c | 8192 | 32 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0e8d2e5a3df785d3 | 8192 | 64 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1b64cf7bccbf7fcf | 8192 | 128 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | ok→UNTESTED | {"physical_weight_slices": 1328511, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 14.685→— | — | 469.921→— | — | 56.9912→— | — | 56.9912→— | — | 218.677→— | — |
| d5fe7edcdf9188f7 | 8192 | 256 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1cf876bff76deb9f | 8192 | 512 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 84a10627ca956d43 | 8192 | 1024 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 4, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 4, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 231fb1fe003b8188 | 16384 | 1 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cea4f1dacb140fb8 | 16384 | 2 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e20b9ef49041c9a1 | 16384 | 4 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3524b7fc92c02491 | 16384 | 8 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bec85e5023a0fff3 | 16384 | 16 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6a7c437824c1d552 | 16384 | 32 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a736945138e619cb | 16384 | 64 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c999c6faa9b7445c | 16384 | 128 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8abae09d5eb182c4 | 16384 | 256 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 54c83c659b0a598b | 16384 | 512 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 38035b00d9001f11 | 16384 | 1024 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 4, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 4, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 65e47191435e3537 | 32768 | 1 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7c14ea6f01d1dd60 | 32768 | 2 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d0c04aee396e3611 | 32768 | 4 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1757700bd1b2d193 | 32768 | 8 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7fda5cd05d588c2f | 32768 | 16 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d8f4bd517de977a1 | 32768 | 32 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2fc5769fa911b7e3 | 32768 | 64 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a27650f050025e49 | 32768 | 128 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 757fc47c81853273 | 32768 | 256 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 59418573da13dddc | 32768 | 512 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bb0e16093f22d935 | 32768 | 1024 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 4, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 4, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 1f5d60ce96f084cf | 65536 | 1 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 091ac635eaa836a9 | 65536 | 2 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ec5866641de7492a | 65536 | 4 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| efa009d0e7da38ea | 65536 | 8 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eae02736340775cd | 65536 | 16 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 86c84bab5901c2e1 | 65536 | 32 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3e89e4f5ae0ba3ef | 65536 | 64 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| aa7083cdded98130 | 65536 | 128 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4c2ab79ffc2c9c73 | 65536 | 256 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 360483e83ffea5ea | 65536 | 512 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a1d1fec43977cbd1 | 65536 | 1024 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 4, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 4, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 6d1555526735b295 | 131072 | 1 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3d40795650f81935 | 131072 | 2 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d2ccf5fe14b0086e | 131072 | 4 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6f8febcca92ad268 | 131072 | 8 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b267568fadfaef4a | 131072 | 16 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1d23678c19308ea3 | 131072 | 32 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5e8feb014726e038 | 131072 | 64 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6f2eb692ea70f548 | 131072 | 128 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 245f625cdfaa113f | 131072 | 256 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 38225f97f742aa19 | 131072 | 512 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 081ace9bb016b041 | 131072 | 1024 | PP2/[47, 46] EP4 ADP4 ATP1 DCP1 CP1/DP4 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| cf15557f1436dc21 | 8192 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0da29548be86ee75 | 8192 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bd004b3de0417b14 | 8192 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 50eb158eefc849fd | 8192 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5d2432596493fb12 | 8192 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 085d1e7fb122bd23 | 8192 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e8ccbc884b0acf13 | 8192 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f27cbd810bb043cc | 8192 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eed454e21a9e0a78 | 8192 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 63f993f72c192e3d | 8192 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a312c143195ea156 | 8192 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| d72a6c61a8bbdb3a | 16384 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e6dbcc22f13edfbb | 16384 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 22fef098aeaf8850 | 16384 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 10d7e89ae1659397 | 16384 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0090df43524218a2 | 16384 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 94c32d82c8f72bc3 | 16384 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a1308fc7f74135fc | 16384 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8d5585b7208e6e08 | 16384 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 62169b6b847097dc | 16384 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a53690b9c8b5ca28 | 16384 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1495c727f096188d | 16384 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 3da89e1b3cf0ac92 | 32768 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5643378c6adeb552 | 32768 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5f9e136b6b0a4d3e | 32768 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e0c448869e397da5 | 32768 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 74939223ad38d44b | 32768 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fd63cb596e0a508f | 32768 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 01a0f242fcc1a3f3 | 32768 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5ac7e163fa975cc6 | 32768 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 23c74ff344b96007 | 32768 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 33c46c9e404b42db | 32768 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ef5af6de4ad7d3f2 | 32768 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| b4b4aac8d66f6eed | 65536 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| decbb2d51dbf7926 | 65536 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 317e1c685d48b294 | 65536 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 73c1570e3257031c | 65536 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 89990006bf8b1d28 | 65536 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a2f0830aa777c848 | 65536 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 973fd9951ca7d5ff | 65536 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a0dd05f6fca5f6e7 | 65536 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 14ead3c89254de91 | 65536 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d970f147d7df064e | 65536 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2ac3b0c6336ce070 | 65536 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| e3743c67259811f8 | 131072 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 63a8efd6d1f05cc0 | 131072 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d7b4018a82b9e906 | 131072 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5e7749bc7af5968f | 131072 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 82f1e831e560dee7 | 131072 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b8a956ef45bd9154 | 131072 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c320e73988ae34b3 | 131072 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b654a03feec59322 | 131072 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4bb041055c1b8cc7 | 131072 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 48e01277496b4c56 | 131072 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8fe7949a7474ec68 | 131072 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| aadaf06eed4e33cb | 8192 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 64c0a27b7c6917da | 8192 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e7f8bce92b864b4c | 8192 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b124b2dcccfd2121 | 8192 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 916d09195a410bfa | 8192 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1a59ab129fea94ac | 8192 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7c2034223de3d485 | 8192 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7967b5d8b9473cd1 | 8192 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e660b6338ff2be41 | 8192 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ea23cd66114b6c53 | 8192 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| beefe5ff16389872 | 8192 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 5034f6b860f8c9f5 | 16384 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 459c8c0bbc7d74cb | 16384 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0fffabca0fec7470 | 16384 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 90678b3330a8ae34 | 16384 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 28875fe40b8e9072 | 16384 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 201ebbd2801b71ba | 16384 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 54f6365eefb748cf | 16384 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5ae0e048e2ed8367 | 16384 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 120b501786ba6549 | 16384 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 968fcb5b12dd9b82 | 16384 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4550948f06fdc527 | 16384 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| f5be2243fdef77b6 | 32768 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 83b0625806cb18ff | 32768 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5c0fc3df06576e28 | 32768 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0331827380d11be9 | 32768 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b112bfeb82881b73 | 32768 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 04a9f6c74f063ea6 | 32768 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cb1c5b6b36785c50 | 32768 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6fc5aaeb5ee523d7 | 32768 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5ef5124c929c5222 | 32768 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a55e04e088b7ac8f | 32768 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4eea01a941e9049d | 32768 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| dfa821c0382cc802 | 65536 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 04e8fe9a927ddd13 | 65536 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 045806ef46a94c61 | 65536 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 60d8e88c61a7a607 | 65536 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5ce252e59709f024 | 65536 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b4cfb9e03f399499 | 65536 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 70e84169b4886ed7 | 65536 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 119b30b305231f00 | 65536 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4e2f48be6f0adde0 | 65536 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dfc139481577ac3e | 65536 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 76333c8afbb87db6 | 65536 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 2, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 3a72554fe3d42cc0 | 131072 | 1 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c31a6b5d2663ea86 | 131072 | 2 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1f651370356e5b5f | 131072 | 4 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 749460d2123b137a | 131072 | 8 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b6e94361f15a69f7 | 131072 | 16 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 49d16cac6a19ee7d | 131072 | 32 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a21c885b597bf3df | 131072 | 64 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 76b827b8c10388a7 | 131072 | 128 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 96245f36d812b987 | 131072 | 256 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5477efb73e084d6f | 131072 | 512 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f1b9dd39fad538a5 | 131072 | 1024 | PP2/[47, 46] EP4 ADP2 ATP2 DCP2 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 99dd45f4e840f69e | 8192 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c0f328cba9a0c37c | 8192 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 73c104891a9ac7e6 | 8192 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 180351e1afe41a33 | 8192 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 64964a5f9c420404 | 8192 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c6d84d3b16b18803 | 8192 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 280e4ed48e6074c9 | 8192 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4b5ceda05a04d471 | 8192 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 56fc20867af51591 | 8192 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eb5cba4ea2b84d54 | 8192 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 235622ca024fbe8d | 8192 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| dbf9c85a5db23599 | 16384 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7550b63dc6a0fa0f | 16384 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 073bd719e6ede3a0 | 16384 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 65407ad1de207d01 | 16384 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5b4d6ba74875e21a | 16384 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 57b9367517c49451 | 16384 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1275a2899a81c37a | 16384 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a9962796d95dddbb | 16384 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c9edeb8c9da1f4e3 | 16384 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 610f8180bdd8ad99 | 16384 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f1851b50cebe1893 | 16384 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 67a67ff5a30bae95 | 32768 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| abd51080e1b7d8f9 | 32768 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4265a27bafbfa154 | 32768 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 204642b96786f76d | 32768 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| aa58eaef63ca0dfa | 32768 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 44210843f9842349 | 32768 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fed6a4cf97ef80c2 | 32768 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6bc310db13f26bf0 | 32768 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| aea5c59a92f68ddf | 32768 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 13302d013b3d2080 | 32768 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 43cd54a9e7d27d30 | 32768 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 286ab3ecd22fa8e4 | 65536 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b3f1a8f68742f76b | 65536 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 78e4dd10d62b62c7 | 65536 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eaf17da3bf5bda1b | 65536 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 902ebce5cb2f125a | 65536 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ad7e122ad042ded2 | 65536 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 953d32930cb36da7 | 65536 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e215dc77e661926a | 65536 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 98c81c78d75d4235 | 65536 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 62f153effc6879e4 | 65536 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e8c7980a09a979a2 | 65536 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 1, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 4cd89d2edfb532e3 | 131072 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6dbd6c1c3bf28646 | 131072 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 150ad6b5c08f714b | 131072 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 156155eba42ad1de | 131072 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e23217f91f1bc1b3 | 131072 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5a8a886ff419b358 | 131072 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b4b070e1589e2f62 | 131072 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e46783b3507b68e8 | 131072 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 839612700a288bd9 | 131072 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bee7e2f124b4493e | 131072 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ec24d2e2a24ebe24 | 131072 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 0a5dd608b81e1887 | 8192 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 798a1c648339d8fe | 8192 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 43d9e95a172ff474 | 8192 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 826173b926bc9a56 | 8192 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b48f71c50e860f11 | 8192 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ad599b6ed9a66db7 | 8192 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6f809554797ca899 | 8192 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e95ebedbee127962 | 8192 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3fb334fcf30b02c9 | 8192 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 215eed16931b4087 | 8192 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fa6d391fd6018a47 | 8192 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 3d1fd08bb0e07104 | 16384 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| aa7bca4dbc73414b | 16384 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0e64fd45065a9519 | 16384 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a0a938b595f3858a | 16384 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ec121984305e374f | 16384 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 436ce7573f5e58e6 | 16384 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c070ef78035989f0 | 16384 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 08b799c442cc2f2c | 16384 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 085992c194642fef | 16384 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2bf11ca3eccc3eb3 | 16384 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ef2847c5658ea21e | 16384 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 7151b700b6acdf0b | 32768 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 374b3a6c104bf9d5 | 32768 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 14b98857771885ba | 32768 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c08b160ff91fa438 | 32768 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b167a85f17f4dd53 | 32768 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c2ac03a44b2ed4ac | 32768 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 953ee106909d5cdb | 32768 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ed6bdd81795a5fc1 | 32768 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9a0473dcc1fc2123 | 32768 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9678ba9698612e59 | 32768 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 14c094a05462ca11 | 32768 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 80197b7cc2ca6a2e | 65536 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eea2ed2b1072fab7 | 65536 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 211b0375afe4d71e | 65536 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8423313dd0acef45 | 65536 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| edb555ff01516568 | 65536 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cba318a3c7640999 | 65536 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cc42e9cbe70bb867 | 65536 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f5d1257f6f0b5db7 | 65536 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5fb2e284ca6fe7a0 | 65536 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| df9dc9edcd03740b | 65536 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d11a10f13945c114 | 65536 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 2, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| e8a53ef102d72c30 | 131072 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 86e1c443f14f3465 | 131072 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e11b4f843b6d0d46 | 131072 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 16f016159cedc1c7 | 131072 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0031a6c2f229c8df | 131072 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d99d78ddbbbe89c2 | 131072 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c1b9248f2a3268d2 | 131072 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b3bfba2ca6cf039a | 131072 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c9d8bd9c23f4d05e | 131072 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8054fd3a03f710f7 | 131072 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3c47e9f8430a3147 | 131072 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 45c79fa92c0abf19 | 8192 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 29517721406bcc77 | 8192 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 14f79c4fa009e30b | 8192 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4139fff6ad944966 | 8192 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2bedab019926b94d | 8192 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c0bd842f15940141 | 8192 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 882ead793c5a6647 | 8192 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9d3eb35a43b3f45c | 8192 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e1abffab781f71f9 | 8192 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ab911df5147dc4d9 | 8192 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6a97fd8f8f2a5043 | 8192 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 8707f683c29c478d | 16384 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5219ba93dc45e473 | 16384 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7c28ed127ddedc02 | 16384 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 127a5840d812defe | 16384 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e45a9579b67afe49 | 16384 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| aaf9d1064fd25111 | 16384 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 05bf29e645aa5396 | 16384 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3cb2cba115a397c5 | 16384 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 950695b944d5eb34 | 16384 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7c7f544a678cbf1d | 16384 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 741c6890c053a37d | 16384 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| fe801f1b16a097cf | 32768 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d6c3f446c5f41776 | 32768 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| df2f7a57f8d8e275 | 32768 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ef604b45df6ccb94 | 32768 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d7d4f90731cab023 | 32768 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9c687e81b9bca521 | 32768 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 33c05d8a2f3d00ae | 32768 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 87e97583ec8bb9ec | 32768 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9b16c47887bca9f1 | 32768 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fa05a8e52b0bb914 | 32768 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 79d6e00b5199d48d | 32768 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 27103ee52e983ba6 | 65536 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 63220af5c3d70ffb | 65536 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 653f481fc0812860 | 65536 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c5f2619e45f5c606 | 65536 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fb67bfe8e5678a94 | 65536 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f0785da2c830c0a0 | 65536 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f6133f72d8a63b18 | 65536 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6d411e8c88f333f3 | 65536 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f088c026ce8ee85f | 65536 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8b28b14f556597a9 | 65536 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a1b1bdb6fdfaa18f | 65536 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [47, 46]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 18830daee5599084 | 131072 | 1 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 762d128983027951 | 131072 | 2 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8ce6b5ca45198049 | 131072 | 4 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9f999ae59916d4d0 | 131072 | 8 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 13258de98e543f83 | 131072 | 16 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 602dc9f8fa41d818 | 131072 | 32 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8358db21d37b7d66 | 131072 | 64 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 90b2b681f0b54751 | 131072 | 128 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5eaf76685a49f3be | 131072 | 256 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bd6c3896516053c1 | 131072 | 512 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 28282e0ec6586003 | 131072 | 1024 | PP2/[47, 46] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 2, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 955ae2022d2c7b42 | 8192 | 1 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 39e856fd793bbf21 | 8192 | 2 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1ae5dca266ee777b | 8192 | 4 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 68ae0ce908bb0e25 | 8192 | 8 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 115a8bfb66486b82 | 8192 | 16 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d3b467db6aafe699 | 8192 | 32 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ccd06454e5811b17 | 8192 | 64 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7d561f904d42c46c | 8192 | 128 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 106df512979b0f84 | 8192 | 256 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1090e714c558d7b6 | 8192 | 512 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d3ed05b4798a8f1c | 8192 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 2, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| f377eac8715e5bd7 | 16384 | 1 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 08a51942bfd8e48c | 16384 | 2 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 46dc836a858c0a6d | 16384 | 4 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| deaef6739f98503d | 16384 | 8 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 600e3e0968bc0298 | 16384 | 16 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ab64767e16e6ca15 | 16384 | 32 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a4a818cfe91099e7 | 16384 | 64 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 80cb1543c0905aaf | 16384 | 128 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | ok→UNTESTED | {"physical_weight_slices": 664699, "scope": "frozen configuration search; not numerical equivalence", "status": "PASS", "version": "hybrid-contract-v1"}→None | True→None | 6.30507→— | — | 403.524→— | — | 106.439→— | — | 106.439→— | — | 229.083→— | — |
| 7a7b1651da1af47e | 16384 | 256 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f8430f5f9519cd26 | 16384 | 512 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 77957c4ced9d40ab | 16384 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 2, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| d826e0450ab03848 | 32768 | 1 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ef85d1cf80180726 | 32768 | 2 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 40932e91f8e5e45f | 32768 | 4 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c614278de887f15a | 32768 | 8 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e5f64e9deadd7010 | 32768 | 16 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f85b8fc7c20ccf3d | 32768 | 32 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4f08feb143d8064a | 32768 | 64 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 202bd48c09fc2bf5 | 32768 | 128 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 66406cfd05c11375 | 32768 | 256 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 204c9c346c5c18d2 | 32768 | 512 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7c7e912b77bd83ab | 32768 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 2, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 4978edb5e92d939a | 65536 | 1 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fe18677cccdd3527 | 65536 | 2 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9bdda007ad14320e | 65536 | 4 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4758454432ce9605 | 65536 | 8 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8a2c35788cfc2440 | 65536 | 16 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dc4fcd1b45beb25a | 65536 | 32 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| caa1609c6de4ce08 | 65536 | 64 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ff359814451d331d | 65536 | 128 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d42d32776f77c6cb | 65536 | 256 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 21aafecf27e7d198 | 65536 | 512 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9a3f2d96b177a5fd | 65536 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 2, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 2, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| a5518545d7330594 | 131072 | 1 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | INVALID→INVALID | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 778119f3e8454ef2 | 131072 | 2 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ca262ea06235f566 | 131072 | 4 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 65a73f2cd3fb176e | 131072 | 8 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f3923dd0bba27888 | 131072 | 16 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6651560016fb9726 | 131072 | 32 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f63ec097226b37ae | 131072 | 64 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f66e3d468e7247a4 | 131072 | 128 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3164d8043c56e916 | 131072 | 256 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 88acd663c9f302ef | 131072 | 512 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f39b2b80b842cd42 | 131072 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP2 ATP1 DCP1 CP1/DP2 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 54c7ccae464ee551 | 8192 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6c335445b9d7afcf | 8192 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 407b907cb9fb26b7 | 8192 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| af3cdb427e09b0bf | 8192 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 09eac8c2d73ea14b | 8192 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 821fc393586be04c | 8192 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1659aaa9b923d0df | 8192 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b9dbc53362e9059a | 8192 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ebc925f5488e5dfc | 8192 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1cf04ef8d6755b62 | 8192 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| baf04ff0e19e5072 | 8192 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 8ce1fa73d2e9f5e4 | 16384 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2464844ec3243366 | 16384 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 998d53ddc6e5e2ee | 16384 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f5899e926d369339 | 16384 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d6ce73c0927bffbd | 16384 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1cc87ba66f7d1c97 | 16384 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7e6f2f530ebcb28e | 16384 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c207c62b9a668e0f | 16384 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ad3c54578a53b237 | 16384 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6f12428f2d4c8435 | 16384 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 740b56f33ae66015 | 16384 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 9b291d7634ff7385 | 32768 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8da038890052e4c0 | 32768 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e2798492d5f9780c | 32768 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8cb9010d454a7452 | 32768 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eeed24c7276ef5a1 | 32768 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2d0328284f87ad1a | 32768 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a8d4a92b89b8814b | 32768 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7a7f6d25a2776286 | 32768 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d9e76954770f4be1 | 32768 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| db87befd1231b8ba | 32768 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f82820360b5fa28c | 32768 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 81d8d8b2f2391fcc | 65536 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c77ad9812436cf6e | 65536 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7ba3ed72a7cd2b7f | 65536 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b6894ebaf41c66cd | 65536 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4fbf33d179997050 | 65536 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c2cc34eb306efe95 | 65536 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d2a2ad83cebdb58f | 65536 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b61fc4919af13731 | 65536 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 138ac9bbd784e1b2 | 65536 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6e10564268b6cac8 | 65536 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ab2118fd6d4011a5 | 65536 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 1, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| be0b24d82fa78881 | 131072 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eb254aef1e2c561f | 131072 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c7e3ff413b3ee8d3 | 131072 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 993e1c75b292ba59 | 131072 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0e0bc33438892651 | 131072 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1712dfd39c3ee92a | 131072 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5f12bc88419ad8c8 | 131072 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 360f1db35d53344d | 131072 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3037a8925553c1ae | 131072 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4b5641bdbc316cc3 | 131072 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fd4f9be9e49ca23d | 131072 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| c05f1442529e81f3 | 8192 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7fc39d4abd9a0e67 | 8192 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9a6626fdb9a37787 | 8192 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b5377738248a8d8c | 8192 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0d48f34aa4db76f4 | 8192 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b3f345ede2a913b7 | 8192 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bbbb3d0ca5794325 | 8192 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 312cf3ad7f6e9ff7 | 8192 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4447d31807bbacb8 | 8192 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 22525f68881247db | 8192 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9207e41be012066e | 8192 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| f05c0bf4ef966864 | 16384 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 39571168bf1f0a42 | 16384 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 14aa05be4b91d12f | 16384 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0da597208a7d5ffb | 16384 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6c0f8b0fa5ba6a70 | 16384 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 853f19494ed39e3b | 16384 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 763683088e8f42a0 | 16384 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 308062e1813aa979 | 16384 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3f8d91653ef5ef64 | 16384 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ced4082b0e49a173 | 16384 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 84deb696c8e85840 | 16384 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| d938c7447970158a | 32768 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2bdc8c457cc6f660 | 32768 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 658d1c28970637da | 32768 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 91c4e59054a84216 | 32768 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dec535a1678111e8 | 32768 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c3ab1c99d5da699b | 32768 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f06d2d3918cb6357 | 32768 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e0948ef535ed4fdc | 32768 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 52e10434368a4747 | 32768 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 732a4a38d1b640c1 | 32768 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1d5d999369d23f3a | 32768 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 20f3afa6a6369e62 | 65536 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cb02a7a543003b26 | 65536 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 429bee8f90c88543 | 65536 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8fbf12520a94337d | 65536 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f390bb83adbd54fd | 65536 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a72a5fe95d0a6016 | 65536 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0e53d4014fe2203a | 65536 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7dd121e98c5e3ecc | 65536 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e15588217cff7bde | 65536 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f49bf7f98e05a4a4 | 65536 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2307abd5dd590b92 | 65536 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 2, "cp": 1, "dcp": 2, "dp": 1, "ep": 2, "pp": 4, "pp_partition": [24, 23, 23, 23]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 13586fdddc043e3b | 131072 | 1 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 37611288e5685025 | 131072 | 2 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7bd74cce885d80fc | 131072 | 4 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e6d2a7bed37b286e | 131072 | 8 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3910dfc466c19d63 | 131072 | 16 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dc27bf6598226b2d | 131072 | 32 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| af827d3d76574af5 | 131072 | 64 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3a48c454eab7eaab | 131072 | 128 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fafc95548f29edd6 | 131072 | 256 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ee16c630552ad304 | 131072 | 512 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e03251b2a50682a2 | 131072 | 1024 | PP4/[24, 23, 23, 23] EP2 ADP1 ATP2 DCP2 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 1, "ep": 1, "pp": 8, "pp_partition": [12, 12, 12, 12, 12, 11, 11, 11]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| a3371a904fafb17e | 8192 | 1 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 753a7b5e8a4d38b3 | 8192 | 2 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a3d8d4af959ffc7b | 8192 | 4 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c3bf26e0612a6505 | 8192 | 8 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e12bc09e4e5c4316 | 8192 | 16 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 13667ffe21faba04 | 8192 | 32 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| da1ddfb0df402daa | 8192 | 64 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| db1cd816c93fb05c | 8192 | 128 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 890dde613f15c9fa | 8192 | 256 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5d8d3633e4529ab9 | 8192 | 512 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f98e40e1f0cb5398 | 8192 | 1024 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 1, "ep": 1, "pp": 8, "pp_partition": [12, 12, 12, 12, 12, 11, 11, 11]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 164a22c39d82d5a7 | 16384 | 1 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ce9e82519dfd0c20 | 16384 | 2 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 46163ffec1ffaba2 | 16384 | 4 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 922ae22fa035a547 | 16384 | 8 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8785814603bab75a | 16384 | 16 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c7171c1cb5a244d6 | 16384 | 32 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4da18584cfb591fc | 16384 | 64 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 04bfcf5d45da4561 | 16384 | 128 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 033a780b3cda6260 | 16384 | 256 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f6050760f64964d4 | 16384 | 512 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 38e0fa1d1797c138 | 16384 | 1024 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 1, "ep": 1, "pp": 8, "pp_partition": [12, 12, 12, 12, 12, 11, 11, 11]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 8bdd173629df761a | 32768 | 1 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3f675be5ebfbbeed | 32768 | 2 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 38fcdc220cb8b144 | 32768 | 4 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5b5e93f1d3d21017 | 32768 | 8 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 700e16f91ab6a410 | 32768 | 16 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 94329d5e7ea804a7 | 32768 | 32 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 626e61d52f84c8ab | 32768 | 64 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dcf1832800d375c3 | 32768 | 128 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b4a317ea4e2c6ca2 | 32768 | 256 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ddeaa3c5d39cfd06 | 32768 | 512 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0d1c604a0b43d125 | 32768 | 1024 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 1, "ep": 1, "pp": 8, "pp_partition": [12, 12, 12, 12, 12, 11, 11, 11]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| baf111909834bf56 | 65536 | 1 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 13869ef0122dd10e | 65536 | 2 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2fcf1be03b5bf68e | 65536 | 4 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f3cc47f7190f47f2 | 65536 | 8 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 23178422e99b59e6 | 65536 | 16 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6f7423bfab42aa1f | 65536 | 32 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e3a596c31d255428 | 65536 | 64 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ada6919817a842f9 | 65536 | 128 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 34b07e41bdc99796 | 65536 | 256 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bd35f0a776051a92 | 65536 | 512 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8edfd95fa1d52011 | 65536 | 1024 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 1, "cp": 1, "dcp": 1, "dp": 1, "ep": 1, "pp": 8, "pp_partition": [12, 12, 12, 12, 12, 11, 11, 11]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 9392ab46f418ac5e | 131072 | 1 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 35897bcdd2108337 | 131072 | 2 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 59e3efb7bc0ea841 | 131072 | 4 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ea277ceb01922a35 | 131072 | 8 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6d23fb327c82123b | 131072 | 16 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 39bc31d35dd3f92e | 131072 | 32 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1f79e2c459e669e5 | 131072 | 64 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5d57bd86f10faf50 | 131072 | 128 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ace97804f14f8c52 | 131072 | 256 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 399737e340c70bb6 | 131072 | 512 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9dae95b0163d404e | 131072 | 1024 | PP8/[12, 12, 12, 12, 12, 11, 11, 11] EP1 ADP1 ATP1 DCP1 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [44, 49]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 582f65129e2d87c7 | 8192 | 1 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c2a06679ff92d9f6 | 8192 | 2 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a55857596231df50 | 8192 | 4 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8752458d0fb23996 | 8192 | 8 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f921e8969d63be17 | 8192 | 16 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 69a8402a4eb8b376 | 8192 | 32 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 40ede17174764ef5 | 8192 | 64 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 95fe148bafdf96e1 | 8192 | 128 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1eba1ab18f13e45a | 8192 | 256 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 203251db0bc94bd4 | 8192 | 512 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2c099c711d5a548c | 8192 | 1024 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [44, 49]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| da0552a9f952ceba | 16384 | 1 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c74dad7714b8a20d | 16384 | 2 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 501cb3b38c112da1 | 16384 | 4 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6dcbb2e4f5eb4cdc | 16384 | 8 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4abc5b5d17f70074 | 16384 | 16 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 854aa4768bf80420 | 16384 | 32 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2d7ae3e952997a5b | 16384 | 64 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 420be4c3163ba8d2 | 16384 | 128 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6b8e5dad6f161a32 | 16384 | 256 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5264b6c3f19c6381 | 16384 | 512 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6cc7735bb45a7bf7 | 16384 | 1024 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [44, 49]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 64f3f55a5bbfc352 | 32768 | 1 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f6b2f68c64ac34eb | 32768 | 2 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 69be727e321e8661 | 32768 | 4 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6bcfd1376b3d61e6 | 32768 | 8 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0c7a871a13a91ad4 | 32768 | 16 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3639f1b8a8c61a71 | 32768 | 32 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 726f3dc82f4ceb90 | 32768 | 64 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 501ae2aa749d718a | 32768 | 128 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7f679254a204e4de | 32768 | 256 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ed09d55fca9bcaeb | 32768 | 512 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 69f18ccf68fffc15 | 32768 | 1024 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [44, 49]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| b8385df9eb7e72e0 | 65536 | 1 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ee0a6513b1f08535 | 65536 | 2 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d2b194598220e691 | 65536 | 4 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 12978cf4b1c0693e | 65536 | 8 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 72c0e7fc00311901 | 65536 | 16 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bca258e0ffa5110d | 65536 | 32 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 08d5dac73d8f18ad | 65536 | 64 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6ccbf625f61892d2 | 65536 | 128 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 791e4dccae58c066 | 65536 | 256 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9efec33d879be29a | 65536 | 512 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5518501b82204c47 | 65536 | 1024 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [44, 49]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 785b9c53f3002e9f | 131072 | 1 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2194dc51ab384937 | 131072 | 2 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9e11aa9d414d4c2d | 131072 | 4 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 74af9391aa4c6876 | 131072 | 8 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 08a4194fcbe7c272 | 131072 | 16 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ef047fb0e3c70f1d | 131072 | 32 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ed1be677b268546d | 131072 | 64 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 86ba9f37ef34a735 | 131072 | 128 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 8c790612d8b8f460 | 131072 | 256 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3de6e2a53120b5e7 | 131072 | 512 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| cdf9edd118275d5d | 131072 | 1024 | PP2/[44, 49] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [48, 45]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| ab46c96f9c933420 | 8192 | 1 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7e3f094b87c7f71a | 8192 | 2 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9a215ff490e176bf | 8192 | 4 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e4936ed508c12e66 | 8192 | 8 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1bfeb97e4924cc4b | 8192 | 16 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dca94370ccb51f6d | 8192 | 32 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d6a3906fbe4da3e5 | 8192 | 64 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| b732427c50f5b321 | 8192 | 128 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| bb83b4b453912d88 | 8192 | 256 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 651556c9e587adc5 | 8192 | 512 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f3b764b2fc1b9b25 | 8192 | 1024 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [48, 45]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| bd519d9421a1bed4 | 16384 | 1 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ff46aec80b4645ac | 16384 | 2 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 11dcf13840e1269a | 16384 | 4 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5dd5095459f13ac6 | 16384 | 8 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3dd90fc07278ffac | 16384 | 16 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4493f025ef590b63 | 16384 | 32 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 053caf6718978b6a | 16384 | 64 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 55e68b71d6672b07 | 16384 | 128 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0cae76f53dccf111 | 16384 | 256 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ef2541e579a061c2 | 16384 | 512 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 86a54b9e40f0f28d | 16384 | 1024 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [48, 45]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| b40942534a7fe59f | 32768 | 1 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d9c6cd678aff8a8f | 32768 | 2 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e9102205ae25fc76 | 32768 | 4 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| db24672f4854470f | 32768 | 8 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3a8350bb81519cbc | 32768 | 16 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| da51ff5f2bbbae38 | 32768 | 32 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 592ccbf03b0590aa | 32768 | 64 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2beba0daa411a349 | 32768 | 128 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 15ccb459a9903a68 | 32768 | 256 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3148fc733a06458c | 32768 | 512 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f8665e8857341bb2 | 32768 | 1024 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [48, 45]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 536ec49e1ffbe59f | 65536 | 1 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| df4c2bde739e8404 | 65536 | 2 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| eba18ebb70f074d5 | 65536 | 4 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dda6acca5f8ce60a | 65536 | 8 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6428b6f0ea4f96de | 65536 | 16 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 33451e30861c2be5 | 65536 | 32 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e588fba4aee6a7a1 | 65536 | 64 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a71485e7ac445565 | 65536 | 128 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 29999323b53b68e0 | 65536 | 256 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 3076766d2735eaf9 | 65536 | 512 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ade33bf0cbd7b7d0 | 65536 | 1024 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [48, 45]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| d4565a360ff6a160 | 131072 | 1 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 385f50a61abbffb4 | 131072 | 2 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5700098a3d037351 | 131072 | 4 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| d7ebe1386acb9265 | 131072 | 8 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a2473efc30550806 | 131072 | 16 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| c6f2b7deb3d67527 | 131072 | 32 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 77c6f5713da9f467 | 131072 | 64 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 84e37f1dab4926c2 | 131072 | 128 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6f911eccffc6f646 | 131072 | 256 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5facea837fc3425d | 131072 | 512 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6840cd1547a6ac54 | 131072 | 1024 | PP2/[48, 45] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [49, 44]} context8192 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| 5b75174e7dfed7ea | 8192 | 1 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 66670ba3b38022d5 | 8192 | 2 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 95a170640559411e | 8192 | 4 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 156ec968b2ac2ffa | 8192 | 8 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 5a0ea20586035b1b | 8192 | 16 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f7b93642f9f91d13 | 8192 | 32 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| fa3902eabb016f3c | 8192 | 64 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 03f360aa13d299ef | 8192 | 128 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 64f3311ea596a7c1 | 8192 | 256 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9ce580c6df758a49 | 8192 | 512 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| dc68b1518f9775d1 | 8192 | 1024 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [49, 44]} context16384 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| e0cbce1c7087d029 | 16384 | 1 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f6dbfdd2132461ca | 16384 | 2 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9a9f408c4fd5de76 | 16384 | 4 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 028888c720402c91 | 16384 | 8 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ca70f52d827f4c2e | 16384 | 16 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 68068ee7e7c1584d | 16384 | 32 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2118f41768861378 | 16384 | 64 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0833341e1e3d03e3 | 16384 | 128 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 631d55a4bfe0d06f | 16384 | 256 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a5a9213c4be01b7d | 16384 | 512 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a2f19d16d2861f9a | 16384 | 1024 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [49, 44]} context32768 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| a23ec5a650754ab6 | 32768 | 1 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| aa0612c62b13ba8d | 32768 | 2 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9703d1c2c214e431 | 32768 | 4 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 2e918beda0d63ea2 | 32768 | 8 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 19a1e3c08092af59 | 32768 | 16 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a838c8118d63109a | 32768 | 32 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 7c0cab633fac8ac0 | 32768 | 64 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 37c628470eee12d4 | 32768 | 128 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f0072aedead2503e | 32768 | 256 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 54d4deece43d53de | 32768 | 512 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 4121fe2f9151913b | 32768 | 1024 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [49, 44]} context65536 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| e1fbbad7c4f7ec27 | 65536 | 1 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f3581a14e2db23db | 65536 | 2 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 1c789459c33aa90e | 65536 | 4 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0ca02c569a2aa9a0 | 65536 | 8 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 9b786b3479773e91 | 65536 | 16 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 38b4028479f9d086 | 65536 | 32 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 89191d6f181778b8 | 65536 | 64 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| f90a5e093c412d83 | 65536 | 128 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a83e2f69fd59d7e2 | 65536 | 256 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| de043dc12c04d86c | 65536 | 512 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6dd37e0d66a092d8 | 65536 | 1024 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## parent_to_candidate / {"attn_dp": 1, "attn_tp": 4, "cp": 1, "dcp": 4, "dp": 1, "ep": 4, "pp": 2, "pp_partition": [49, 44]} context131072 全11行

| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |
|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|
| f64f8344c91647ed | 131072 | 1 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| e64ee5622a540ce5 | 131072 | 2 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| aacc2c00da5c351a | 131072 | 4 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ba120e57273fdd74 | 131072 | 8 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| a522b627165e6625 | 131072 | 16 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 6121d9ef8f2adca1 | 131072 | 32 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 25fb9eb4620b29a2 | 131072 | 64 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| abd11c19c6b435ca | 131072 | 128 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 95e594c6046d000d | 131072 | 256 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| ee98d8065e2227f4 | 131072 | 512 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |
| 0b19221aa44297e8 | 131072 | 1024 | PP2/[49, 44] EP4 ADP1 ATP4 DCP4 CP1/DP1 | MISSING_BASELINE→UNTESTED | None→None | None→None | —→— | — | —→— | — | —→— | — | —→— | — | —→— | — |

## 覆盖计数

- ('initial_to_candidate', 'INVALID', 'INVALID', False): 75
- ('initial_to_candidate', 'ok', 'ok', True): 2
- ('initial_to_candidate', 'ok', 'UNTESTED', False): 430
- ('initial_to_candidate', 'oom', 'UNTESTED', False): 42
- ('initial_to_candidate', 'oom', 'ok', False): 2
- ('initial_to_candidate', 'MISSING_BASELINE', 'UNTESTED', False): 714
- ('parent_to_candidate', 'INVALID', 'INVALID', False): 75
- ('parent_to_candidate', 'ok', 'ok', True): 4
- ('parent_to_candidate', 'MISSING_BASELINE', 'UNTESTED', False): 1181
- ('parent_to_candidate', 'ok', 'UNTESTED', False): 4
- ('parent_to_candidate', 'oom', 'UNTESTED', False): 1
