# Stage 05 fixed-key source comparison

Status: **INTERRUPTED / NO_CHANGE**. The final whitelist source was restored byte-for-byte to the initial snapshot. This is not `NO_GAIN` and not a theoretical-convergence claim.

Two source hypotheses completed a real sequential loop. H001 fused two byte-preserving MLA reshape copies into their producers. Across four exact-key pairs it reduced latency by 0.00447%–0.01085%, with inverse fixed-batch throughput gains, zero peak-HBM change, contract PASS, and 192–384 fewer kernels. H002 additionally bypassed the redundant KDA `input_dependency` copy after its synthetic roots had already been removed. On PP1 B8/B64, the combined change reduced latency by 0.02846%/0.06089% and raised throughput by 0.02847%/0.06092%; peak HBM was unchanged. These are valid implementation gains but do not reach the 5% significant-point threshold.

Every percentage in `matched_case_comparison.csv` fixes workload/context, batch, family, PP and exact partition, EP, ATP, ADP, DCP, hardware, GPU count and evaluation semantics. Original and state-ready endpoints coincide in all paired records. Decode units independently satisfy `tokens/s/user = 1000/latency_ms` and `tokens/s/GPU = batch*1000/(8*latency_ms)`.

The initial set S now has four initial-source baselines: decode-8k B8/B64 at PP1 `[93]`, and B8/B64 at PP2 `[47,46]`. H001 covers all four. H002 covers only PP1. Historical records remain diagnostic only because all 198 lack the required evaluation version, source fingerprint and contract evidence.

The source audit found no legal basis to delete MLA fp32→bf16 cast/value projection, KDA state stores/lifetime edges, TP gather/reduce, DCP collectives, or PP sends: these carry precision conversion, persistent state, or cross-device payload. This observation is not a quantitative exclusion of all placement, communication-order, dependency-overlap, DCP, ADP, PP4/8, OOM-boundary, decode-16k, or combined hypotheses.

`F_old` and the restored `F_final` are identical over the four completed S baselines. Candidate fingerprints provide diagnostic `F_union` improvements but no significant point. Because H002 PP2, broader topology/context/batch coverage, complete trace bounds, hypothesis combinations and the final regression suite remain incomplete, the mandated theoretical stop gate is not satisfied.
