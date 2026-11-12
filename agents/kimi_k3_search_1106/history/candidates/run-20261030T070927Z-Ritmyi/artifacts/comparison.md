# Stage 05 hybrid comparison

Status: **INTERRUPTED**. The run produced useful configuration gains but did not satisfy the complete-search or theoretical-stop gates.

## Evidence admission

- The supplied `/workspace/results/raw_results.jsonl` contains 198 hybrid records (178 ok, 20 OOM) for decode-8k/decode-16k. None has `evaluation_version`, `source_fingerprint`, or contract evidence, so all are diagnostic only.
- Formal `F_old` consists of the two 04B smoke records under fingerprint `91c0a8...`; after Pareto filtering, the PP1/TP4/DCP1/batch128 point is the sole decode-8k old-frontier point.
- The isolated initial source fingerprint is `375b92...`. Replaying both exact 04B identities produced 0.0% differences in latency, state-ready latency, throughput, peak HBM, and kernel count, with contract PASS.
- `F_final` uses only the 22 current-fingerprint ok/contract-PASS records. Original and state-ready frontiers are independently written to `pareto_original.csv` and `pareto_state_ready.csv`.

## Measured gains

The strongest matched result is a **configuration gain**, not a graph/source optimization:

| Workload | Batch | PP/ATP/ADP | Baseline | Candidate | Latency change | Throughput change | Peak HBM |
|---|---:|---|---|---|---:|---:|---:|
| decode-128k | 32 | 1/8/1 | DCP1: 26.1069338681 ms | DCP8: 20.1467239289 ms | -22.829988% | +29.584016% | 273.832116388 → 223.103668388 GB |
| decode-128k | 64 | 1/4/2 | DCP1: 37.7752088945 ms | DCP4: 32.6868279455 ms | -13.470160% | +15.567069% | 280.222163376 → 236.735545776 GB |

At decode-128k, TP4/batch128 DCP1 is measured OOM, while DCP2 and DCP4 are feasible; DCP4 reaches 427.848467934 tokens/s/GPU at 37.3964176552 ms. TP2/batch128 likewise changes from DCP1 OOM to DCP2 feasible. These are capacity observations, not single-request latency claims.

At decode-8k, DCP does not meet the 5% criterion: batch1 regresses by at least 0.838%, and the best batch32 result (DCP4) lowers latency only 0.735%. Communication ratio rises from 3.627% to 4.418% in that comparison, directly supporting the interpretation that DCP overhead outweighs most of the saved attention work at short context.

## Formal Pareto acceptance

The strict task-wide `IMPROVED` predicate is not yet established. The old formal evidence has no decode-128k group, so the new 128k points have no nonempty `D(n)` against formal `F_old`. In decode-8k, the old PP1/batch128 point is exactly reproduced and remains on `F_union`; no new point both removes it and supplies a >=5% throughput witness. Thus the measured 128k gains are real within current-source matched baselines, but cannot be promoted into the specified global acceptance claim.

Original/state-ready unit checks passed for every current ok record. In these evaluated records state-ready equals original, but the two frontiers were still computed separately. Elapsed/overlapped values were not used for gains.

## Remaining credible paths

Uncovered work includes current-fingerprint DCP sweeps for decode-16k/32k/64k/256k/1m, denser batches and exact OOM movement at 128k, PP4/8 and nonuniform contiguous partitions, trace-backed placement/communication/dependency hypotheses, graph transformations with conservation checks, and combinations of those paths. Because these paths lack measured or defensible combined upper bounds, theoretical convergence cannot be claimed.

No whitelist source was changed. Consequently there is no architecture/source gain, no failed source patch to restore, and the initial snapshot already is the final source state.
