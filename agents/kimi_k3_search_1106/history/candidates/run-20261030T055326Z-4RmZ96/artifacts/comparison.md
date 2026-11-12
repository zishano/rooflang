# Stage05 comparison

All comparisons are same workload/context/batch (B128), hybrid-only, matching source/evaluator, contract PASS.

| workload | baseline | selected | latency change | throughput change | peak HBM change |
|---|---|---|---:|---:|---:|
| decode-8k | TP4/DCP1 34.031635 ms | TP8/DCP4 33.802815 ms | -0.672% | +0.677% | -8.103 GB |
| decode-16k | TP4/DCP1 34.937604 ms | TP8/DCP4 34.255799 ms | -1.951% | +1.990% | -11.727 GB |

Original and state-ready are equal for these records, so their independently recomputed frontiers contain the same case IDs. Elapsed/overlapped fields were not used for gain claims.

No source graph/placement optimization was attempted: the registered 12-case conservative budget was consumed by version isolation, DCP topology search, and holdout validation. This is a configuration-level architecture/topology gain, not a new graph-transform gain.

Search is history-informed on decode-8k. Decode-16k candidate choice was frozen before its performance was read; its two-point result is limited blind validation, not broad generalization evidence. Agent-efficiency evidence is insufficient because no equal-budget fixed/random independent control was run.
