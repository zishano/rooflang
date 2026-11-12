# Same-config baseline comparison — ACTIVE_CHECKPOINT

Protocol `same-config-three-tables-v1`. Overlapped values are ideal simulator projections, not real-GPU measurements or an executed overlapped schedule.

Initial fingerprint: `59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f`. Candidate B2 is fixed per table; missing rows remain UNTESTED and are never filled with zero.

## ① decode-8k, anchor strategy, per batch

| Pair | Workload/B | Status | GPU before→after | GPU gain | User before→after | User gain | Track/layout |
|---|---|---|---:|---:|---:|---:|---|
| T1-anchor-b1 | —/B— | MISSING_BASELINE/UNTESTED | —→— | —% | —→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T1-anchor-b2 | —/B— | MISSING_BASELINE/UNTESTED | —→— | —% | —→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T1-anchor-b4 | —/B— | MISSING_BASELINE/UNTESTED | —→— | —% | —→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T1-anchor-b8 | decode-8k/B8 | ok/ok | 87.51→87.53 | 0.02% | 87.51→87.53 | 0.02% | A_IMPLEMENTATION; layout_changed=False |
| T1-anchor-b16 | decode-8k/B16 | ok/UNTESTED | 135.09→— | —% | 67.54→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T1-anchor-b32 | decode-8k/B32 | ok/UNTESTED | 183.02→— | —% | 45.76→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T1-anchor-b64 | decode-8k/B64 | ok/UNTESTED | 244.45→— | —% | 30.56→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T1-anchor-b128 | decode-8k/B128 | ok/ok | 455.86→456.33 | 0.10% | 28.49→28.52 | 0.10% | A_IMPLEMENTATION; layout_changed=False |
| T1-anchor-b256 | decode-8k/B256 | ok/UNTESTED | 803.20→— | —% | 25.10→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T1-anchor-b512 | decode-8k/B512 | ok/UNTESTED | 1266.67→— | —% | 19.79→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T1-anchor-b1024 | decode-8k/B1024 | oom/UNTESTED | —→— | —% | —→— | —% | A_IMPLEMENTATION; layout_changed=False |

## ② decode-8k B128, per external strategy

| Pair | Workload/B | Status | GPU before→after | GPU gain | User before→after | User gain | Track/layout |
|---|---|---|---:|---:|---:|---:|---|
| T2-b128-s01 | decode-8k/B128 | ok/UNTESTED | 307.33→— | —% | 2.40→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s02 | decode-8k/B128 | ok/UNTESTED | 403.50→— | —% | 6.30→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s03 | decode-8k/B128 | ok/UNTESTED | 404.49→— | —% | 6.32→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s04 | decode-8k/B128 | ok/UNTESTED | 455.88→— | —% | 14.25→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s05 | decode-8k/B128 | ok/UNTESTED | 461.34→— | —% | 14.42→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s06 | decode-8k/B128 | ok/UNTESTED | 462.78→— | —% | 14.46→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s07 | decode-8k/B128 | ok/ok | 485.61→489.03 | 0.70% | 30.35→30.56 | 0.70% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s08 | decode-8k/B128 | ok/UNTESTED | 497.79→— | —% | 31.11→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s09 | decode-8k/B128 | ok/UNTESTED | 503.23→— | —% | 31.45→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s10 | decode-8k/B128 | ok/ok | 503.49→507.16 | 0.73% | 31.47→31.70 | 0.73% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s11 | decode-8k/B128 | ok/UNTESTED | 399.37→— | —% | 6.24→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s12 | decode-8k/B128 | ok/UNTESTED | 452.77→— | —% | 14.15→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s13 | decode-8k/B128 | ok/UNTESTED | 454.47→— | —% | 14.20→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s14 | decode-8k/B128 | ok/UNTESTED | 486.29→— | —% | 30.39→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s15 | decode-8k/B128 | ok/UNTESTED | 491.57→— | —% | 30.72→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s16 | decode-8k/B128 | ok/UNTESTED | 493.40→— | —% | 30.84→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s17 | decode-8k/B128 | ok/UNTESTED | 443.43→— | —% | 13.86→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s18 | decode-8k/B128 | ok/UNTESTED | 475.99→— | —% | 29.75→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s19 | decode-8k/B128 | ok/UNTESTED | 477.79→— | —% | 29.86→— | —% | A_IMPLEMENTATION; layout_changed=False |
| T2-b128-s20 | decode-8k/B128 | ok/ok | 455.86→456.33 | 0.10% | 28.49→28.52 | 0.10% | A_IMPLEMENTATION; layout_changed=False |

## ③ B128 anchor strategy, per context

| Pair | Workload/B | Status | GPU before→after | GPU gain | User before→after | User gain | Track/layout |
|---|---|---|---:|---:|---:|---:|---|
| T3-context-8192 | decode-8k/B128 | ok/ok | 455.86→456.33 | 0.10% | 28.49→28.52 | 0.10% | A_IMPLEMENTATION; layout_changed=False |
| T3-context-16384 | decode-16k/B128 | ok/ok | 452.94→453.40 | 0.10% | 28.31→28.34 | 0.10% | A_IMPLEMENTATION; layout_changed=False |

Diagnostics, source paths/lines, contract, memory feasibility, original/state-ready latency, HBM, signatures, and unrounded formulas are in `baseline_comparison.csv`.
Parent→current A2→A4 pairs are in `matched_case_comparison.csv`; both are NO_INCREMENT. Cross-strategy B gains are separate and do not replace these same-config tables.
