# Bottleneck analysis (updated)

Fresh Dense Feedback succeeded for decode-8k B8/B128/B512 on the retained ATP8/DCP8 parent. Layer assignment coverage is 99.9707%. At B128/B512, cumulative AllToAll elapsed work is 4.8988/19.0192 ms and StridedGemm memory service is 121.944/122.943 ms; these are overlapping work totals, not endpoint critical-path time.

EXP-003 fused DCP local-attention packing and stats/sum merge without changing AllToAll payload. EXP-004 fused the same-leader MoE norm/up and two joins while retaining shared/residual arrival dependencies. EXP-002 fused each routed expert up/down pair with both weights and the original read fraction. All three representative 8k cases and three 16k regressions passed contract and memory feasibility. The combined parent gains are +1.8246%, +1.7362%, +4.7448% at 8k B8/B128/B512 and +1.8205%, +1.7234%, +4.6543% at 16k, so this is positive NO_INCREMENT, not a >=5% new implementation gain.

The B512 boundary supports the hypothesis that activation/communication exposure increases the value of fusion, but no exact critical-path causality is claimed.
