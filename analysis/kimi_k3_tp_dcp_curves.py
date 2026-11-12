"""Fixed-strategy batch trajectories, without Pareto filtering.

Run through run_kimik3_tp_dcp_curves.sh. --plot-only never runs simulations.
"""
import argparse
import csv
import json
import math
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
METRICS = {
    "original": ("tokens_per_s_user", "tokens_per_s_gpu", None),
    "elapsed": ("tokens_per_s_user_elapsed", "tokens_per_s_gpu_elapsed",
                "memory_feasible_elapsed"),
    "overlapped": ("tokens_per_s_user_overlapped", "tokens_per_s_gpu_overlapped",
                   "memory_feasible_overlapped"),
}
PROVENANCE = ("source_fingerprint", "model_hash", "experiment_hash",
              "evaluation_version", "layout_version", "cache_scope", "routing")


def positive_int(value):
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("must be positive")
    return number


def parser():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--workloads", nargs="+", default=["decode-8k"],
                   choices=[f"decode-{n}k" for n in (8, 16, 32, 64, 128, 256, 512)] + ["decode-1m"])
    p.add_argument("--output-dir", type=Path,
                   default=Path("results/kimi_k3_tp8_dcp1_vs_dcp8"),
                   help="Simulation results directory; existing results resume")
    p.add_argument("--plot-dir", type=Path, help="Default: OUTPUT_DIR/tp_dcp_batch_curves")
    p.add_argument("--plot-only", action="store_true", help="Read existing raw_results.jsonl only")
    p.add_argument("--source-fingerprint", help="Plot-only: select one source version from existing results")
    p.add_argument("--dry-run", action="store_true", help="Preview simulation cases; do not plot")
    p.add_argument("--workers", type=positive_int, default=os.environ.get("WORKERS", "2"))
    p.add_argument("--batch-sizes", nargs="+", type=positive_int,
                   help="Explicit batches; otherwise double from 1 until OOM")
    p.add_argument("--max-batch-size", type=positive_int)
    p.add_argument("--timings", nargs="+", choices=list(METRICS), default=["overlapped"])
    p.add_argument("--axis-scale", choices=["linear", "log"], default="linear")
    return p


def select_records(path, workloads, batches=None, maximum=None, fingerprint=None):
    selected = {}
    for line_no, line in enumerate(path.read_text().splitlines(), 1):
        if not line.strip():
            continue
        try:
            r = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSONL at {path}:{line_no}; use a completed snapshot") from exc
        if fingerprint and r.get("source_fingerprint") != fingerprint:
            continue
        if not (r.get("workload") in workloads and r.get("hardware") == "gb300"
                and r.get("n_gpus") == 8 and r.get("parallel_family") == "hybrid"
                and r.get("stage") == "decode" and r.get("pp_partition") == [93]
                and r.get("ep") == 8 and r.get("cp") == 1 and r.get("dp") == 1
                and r.get("attn_dp", r.get("dp")) == 1 and r.get("attn_tp") == 8
                and r.get("dcp") in (1, 8)):
            continue
        b = r["batch_size"]
        if (batches and b not in batches) or (maximum and b > maximum):
            continue
        key = (r["workload"], r["dcp"], b)
        # Refuse ambiguous retries instead of silently choosing a favorable result.
        if key in selected:
            previous = selected[key]
            fields = (*PROVENANCE, "status", "latency_ms", "state_ready_ms",
                      *(field for spec in METRICS.values() for field in spec if field))
            if any(previous.get(k) != r.get(k) for k in fields):
                raise ValueError(f"Conflicting duplicate {key}; use a clean result snapshot")
        selected[key] = {**r, "raw_line": line_no}
    records = list(selected.values())
    if not records:
        raise ValueError("No matching TP8/DCP1 or TP8/DCP8 records")
    for field in PROVENANCE:
        values = {json.dumps(r.get(field), sort_keys=True) for r in records}
        if len(values) > 1:
            raise ValueError(f"Mixed {field}; use results from one implementation/evaluation version")
    return sorted(records, key=lambda r: (r["workload"], r["dcp"], r["batch_size"]))


def point_status(record, timing):
    if record is None:
        return "missing"
    if record.get("status") != "ok":
        return record.get("status", "unknown")
    x, y, feasible = METRICS[timing]
    if feasible and record.get(feasible) is not True:
        return "memory_infeasible_or_unknown"
    if any(not isinstance(record.get(k), (float, int))
           or not math.isfinite(record[k]) or record[k] <= 0 for k in (x, y)):
        return "invalid_metrics"
    return "ok"


def write_csv(path, rows):
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def plot_records(records, output, timings, scale):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output.mkdir(parents=True, exist_ok=True)
    points, comparisons = [], []
    for workload in sorted({r["workload"] for r in records}):
        subset = [r for r in records if r["workload"] == workload]
        lookup = {(r["dcp"], r["batch_size"]): r for r in subset}
        batches = sorted({r["batch_size"] for r in subset})
        fig, axes = plt.subplots(1, len(timings), figsize=(7 * len(timings), 6), squeeze=False)
        for ax, timing in zip(axes[0], timings):
            x, y, _ = METRICS[timing]
            for dcp, color, marker in [(1, "C0", "o"), (8, "C1", "s")]:
                xs, ys = [], []
                for batch in batches:
                    r = lookup.get((dcp, batch))
                    status = point_status(r, timing)
                    points.append({"workload": workload, "timing": timing, "dcp": dcp,
                                   "batch": batch, "status": status,
                                   "tokens_per_s_user": r.get(x) if r else None,
                                   "tokens_per_s_gpu": r.get(y) if r else None,
                                   "original_latency_ms": r.get("latency_ms") if r else None,
                                   "raw_line": r.get("raw_line") if r else None})
                    # Gaps prevent joining across missing, failed or infeasible batches.
                    xs.append(r[x] if status == "ok" else math.nan)
                    ys.append(r[y] if status == "ok" else math.nan)
                    if status == "ok":
                        ax.annotate(
                            str(batch), (r[x], r[y]),
                            xytext=(3, 0),
                            textcoords="offset points", fontsize=9,
                            fontweight="normal", color=color,
                            ha="left", va="center",
                            annotation_clip=False, zorder=5,
                        )
                ax.plot(xs, ys, marker=marker, color=color,
                        label=f"TP8 / DCP{dcp}" + (" (TP only)" if dcp == 1 else ""))
            for batch in batches:
                a, b = lookup.get((1, batch)), lookup.get((8, batch))
                sa, sb = point_status(a, timing), point_status(b, timing)
                row = {"workload": workload, "timing": timing, "batch": batch,
                       "dcp1_status": sa, "dcp8_status": sb,
                       "dcp1_user_tps": a.get(x) if a else None,
                       "dcp8_user_tps": b.get(x) if b else None,
                       "dcp1_gpu_tps": a.get(y) if a else None,
                       "dcp8_gpu_tps": b.get(y) if b else None,
                       "user_tps_gain_pct": None, "gpu_tps_gain_pct": None,
                       "dcp1_original_latency_ms": a.get("latency_ms") if a else None,
                       "dcp8_original_latency_ms": b.get("latency_ms") if b else None,
                       "original_latency_reduction_pct": None}
                if sa == sb == "ok":
                    row["user_tps_gain_pct"] = (b[x] / a[x] - 1) * 100
                    row["gpu_tps_gain_pct"] = (b[y] / a[y] - 1) * 100
                    la, lb = a.get("latency_ms"), b.get("latency_ms")
                    if la and lb is not None and math.isfinite(la) and math.isfinite(lb):
                        row["original_latency_reduction_pct"] = (1 - lb / la) * 100
                comparisons.append(row)
            ax.set(xlabel="tokens/s/user", ylabel="tokens/s/GPU",
                   title=timing + (" (ideal overlap estimate)" if timing == "overlapped" else ""))
            if scale == "log":
                ax.set_xscale("log", base=2)
                ax.set_yscale("log", base=2)
            ax.grid(alpha=.25)
            ax.margins(x=0.15, y=0.15)
            ax.legend()
        fig.suptitle(f"Kimi-K3 GB300x8 | {workload} | PP1 EP8 ADP1 ATP8\n"
                     "Batch trajectories; all feasible points, connected in ascending batch order")
        fig.tight_layout()
        fig.savefig(output / f"tp8_dcp1_vs_dcp8_{workload}.png",
                    dpi=160, bbox_inches="tight")
        plt.close(fig)
    write_csv(output / "batch_points.csv", points)
    write_csv(output / "same_batch_comparison.csv", comparisons)


def main():
    p = parser()
    args = p.parse_args()
    if args.plot_only and args.dry_run:
        p.error("--plot-only and --dry-run cannot be combined")
    if args.source_fingerprint and not args.plot_only:
        p.error("--source-fingerprint requires --plot-only")
    command = [sys.executable, "-m", "rooflang.programs.experiments.find_pareto_frontier",
               "--model", "kimi_k3", "--hardware", "gb300", "--gpu-counts", "8",
               "--parallel-families", "hybrid", "--pp-degrees", "1",
               "--attn-tp-degrees", "8", "--dcp-degrees", "1", "8",
               "--workloads", *args.workloads, "--workers", str(args.workers),
               "--output-dir", str(args.output_dir.resolve())]
    if args.batch_sizes:
        command += ["--hybrid-batch-sizes", *map(str, args.batch_sizes)]
    if args.max_batch_size:
        command += ["--max-batch-size", str(args.max_batch_size)]
    if args.dry_run:
        command.append("--dry-run")
    if not args.plot_only:
        subprocess.run(command, cwd=ROOT, check=True)
    if args.dry_run:
        return
    raw = args.output_dir / "raw_results.jsonl"
    try:
        records = select_records(raw, args.workloads, args.batch_sizes, args.max_batch_size,
                                 args.source_fingerprint)
    except (OSError, ValueError) as exc:
        p.error(str(exc))
    output = args.plot_dir or args.output_dir / "tp_dcp_batch_curves"
    timings = list(dict.fromkeys(args.timings))
    plot_records(records, output, timings, args.axis_scale)
    metadata = {"raw_path": str(raw.resolve()), "selected_records": len(records),
                "provenance": {k: records[0].get(k) for k in PROVENANCE},
                "missing_provenance": [k for k in PROVENANCE if records[0].get(k) is None],
                "strategy": "GB300x8 PP1 EP8 CP1 ADP1 ATP8, DCP1 versus DCP8",
                "timings": timings, "pareto_filter": False,
                "notes": ["Same source metadata is checked when present; missing metadata cannot prove provenance.",
                          "Overlapped is an ideal estimate, not an executed overlap schedule.",
                          "Original latency columns always use latency_ms, regardless of panel timing.",
                          "Only matched feasible batches receive gain percentages."]}
    (output / "metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print(f"Wrote all-batch curves and paired comparisons to {output}")


if __name__ == "__main__":
    main()
