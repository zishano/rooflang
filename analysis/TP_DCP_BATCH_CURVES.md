# Fixed TP8 versus TP8+DCP8 batch curves

Entry point: `./run_kimik3_tp_dcp_curves.sh`.

Both curves use Kimi-K3, GB300x8, PP1 (93 layers), EP8, CP1,
ADP1 and ATP8. Only DCP changes (1 versus 8). This does not launch
an optimization agent or modify the model. Simulations use the current
repository implementation. Use a fresh output directory after source changes.

```bash
# Preview two sweeps; no simulation.
./run_kimik3_tp_dcp_curves.sh --dry-run

# Default decode-8k; each strategy doubles batch from 1 until OOM.
WORKERS=8 ./run_kimik3_tp_dcp_curves.sh

# Bounded explicit batch list, separate figure for each context.
./run_kimik3_tp_dcp_curves.sh --workers 8 \
  --workloads decode-8k decode-16k \
  --batch-sizes 1 2 4 8 16 32 64 128 256 \
  --output-dir results/kimi_k3_tp_dcp_bounded

# Regenerate plots only; no simulation.
./run_kimik3_tp_dcp_curves.sh --plot-only
```

Default output: `results/kimi_k3_tp8_dcp1_vs_dcp8/`.
The existing evaluator writes raw results and its normal Pareto outputs there.
The new, non-Pareto outputs live in `tp_dcp_batch_curves/`:

- `tp8_dcp1_vs_dcp8_<workload>.png`: original, elapsed and ideal-overlapped
  panels, with tokens/s/user on x and tokens/s/GPU on y. Every feasible
  batch is retained and labeled. Lines follow ascending batch order, not x.
- `batch_points.csv`: all selected batches, including failure/missing statuses.
- `same_batch_comparison.csv`: DCP8 relative to DCP1, paired by workload,
  batch and timing. Positive throughput gain or latency reduction is better.
- `metadata.json`: source path, source metadata, selected record count and caveats.

OOM, missing, invalid and memory-infeasible points are excluded from curves
and percentage comparisons; missing points break the line. Different maximum
feasible batches represent capacity differences, not matched-batch speedups.
Original latency columns always use `latency_ms`; they are not inferred from
the elapsed or ideal-overlapped throughput. Ideal overlap is an estimate, not
an executed schedule. No Pareto filtering is performed by the new plotter.

Conflicting duplicate cases and mixed source/evaluation metadata are rejected.
Missing provenance is listed in metadata and cannot establish equal source
versions. For existing mixed result directories, `--plot-only
--source-fingerprint HASH` can select one version, but that version may lack
one of the two strategies. Do not combine versions to fill those gaps.
Avoid reading actively appended JSONL files; use a completed snapshot.

Additional options: `--max-batch-size`, `--timings original elapsed overlapped`,
`--axis-scale log`, `--plot-dir`. Use `--help` for details.
