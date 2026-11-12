# Same-config baseline comparison

Overlapped values are ideal simulator projections, not real GPU acceleration or executed scheduling. Candidate source `10f15b…`; immutable initial source `59268c…`.

## T1 — decode-8k, PP1[93]/EP8/ADP8/ATP1/DCP1

| Batch | Baseline | Candidate | user gain | GPU gain | Original reduction | Track/layout |
|---:|---|---|---:|---:|---:|---|
| 8 | ok | UNTESTED | N/A | N/A | N/A | B/no change (branch inactive) |
| 16 | MISSING_BASELINE | UNTESTED | N/A | N/A | N/A | B/no change (branch inactive) |
| 32 | MISSING_BASELINE | UNTESTED | N/A | N/A | N/A | B/no change (branch inactive) |
| 64 | MISSING_BASELINE | UNTESTED | N/A | N/A | N/A | B/no change (branch inactive) |
| 128 | ok | ok | 4.307367% | 4.307367% | 4.040474% | B/no change (branch inactive) |
| 256 | MISSING_BASELINE | UNTESTED | N/A | N/A | N/A | B/no change (branch inactive) |
| 512 | ok | UNTESTED | N/A | N/A | N/A | B/no change (branch inactive) |
| 1024 | MISSING_BASELINE | UNTESTED | N/A | N/A | N/A | B/no change (branch inactive) |

## T2 — decode-8k B128, external strategy rows

| Pair | Baseline | Candidate | user gain | GPU gain | Layout |
|---|---|---|---:|---:|---|
| T2-PP1-ATP8-DCP1 | ok | ok | 5.245458% | 5.245458% | changed |
| T2-PP1-ATP1-DCP1 | ok | ok | 4.307367% | 4.307367% | same |
| T2-PP1-ATP4-DCP2 | ok | ok | 5.061379% | 5.061379% | changed |
| T2-PP1-ATP8-DCP2 | ok | ok | 5.384084% | 5.384084% | changed |
| T2-PP1-ATP2-DCP1 | ok | ok | 4.410437% | 4.410437% | changed |
| T2-PP1-ATP4-DCP1 | ok | ok | 5.004348% | 5.004348% | changed |
| T2-PP1-ATP4-DCP4 | ok | ok | 5.081265% | 5.081265% | changed |
| T2-PP1-ATP2-DCP2 | ok | ok | 4.427846% | 4.427846% | changed |
| T2-PP1-ATP8-DCP4 | ok | ok | 5.446177% | 5.446177% | changed |
| T2-PP2-ATP1-DCP1 | ok | ok | 2.547138% | 2.547138% | same |
| T2-PP1-ATP8-DCP8 | ok | ok | 5.449068% | 5.449068% | changed |
| T2-PP2-ATP2-DCP2 | ok | ok | 2.093360% | 2.093360% | changed |
| T2-PP2-ATP2-DCP1 | ok | ok | 2.085356% | 2.085356% | changed |
| T2-PP2-ATP4-DCP2 | ok | ok | 2.350844% | 2.350844% | changed |
| T2-PP2-ATP4-DCP4 | ok | ok | 2.358348% | 2.358348% | changed |
| T2-PP2-ATP4-DCP1 | ok | ok | 2.322370% | 2.322370% | changed |

## T3 — B128 anchor across context

| Workload | Baseline | Candidate | user gain | GPU gain | Original reduction |
|---|---|---|---:|---:|---:|
| decode-8k | ok | ok | 4.307367% | 4.307367% | 4.040474% |
| decode-16k | ok | UNTESTED | N/A | N/A | N/A |

Parent→current is identical to initial→current for EXP-005 because its parent is the immutable initial implementation under the same ATP8/DCP8 strategy. Strategy-selection gains versus ADP8/ATP1/DCP1 are reported separately and are not added to EXP-005.

## Fusion checkpoint (A track, same PP1/ATP8/DCP8 strategy)

| context | batch | parent user | final user | gain | Original reduction | status | evidence |
|---:|---:|---:|---:|---:|---:|---|---|
| 8192 | 8 | 156.895808 | 159.758504 | 1.8246% | 1.6423% | NO_INCREMENT | FUSION-decode-8k-B8 |
| 8192 | 128 | 33.182612 | 33.758723 | 1.7362% | 1.5879% | NO_INCREMENT | FUSION-decode-8k-B128 |
| 8192 | 512 | 21.156562 | 22.160400 | 4.7448% | 3.9025% | NO_INCREMENT | FUSION-decode-8k-B512 |
| 16384 | 8 | 156.548117 | 159.398024 | 1.8205% | 1.6390% | NO_INCREMENT | FUSION-decode-16k-B8 |
| 16384 | 128 | 32.935085 | 33.502559 | 1.7230% | 1.5769% | NO_INCREMENT | FUSION-decode-16k-B128 |
| 16384 | 512 | 20.758676 | 21.724250 | 4.6514% | 3.8391% | NO_INCREMENT | FUSION-decode-16k-B512 |

PP4/PP8 B128 candidate rows passed, but immutable-initial same-strategy baselines remain MISSING_BASELINE and no formal gain is reported. Overlapped values are analytic projections.
