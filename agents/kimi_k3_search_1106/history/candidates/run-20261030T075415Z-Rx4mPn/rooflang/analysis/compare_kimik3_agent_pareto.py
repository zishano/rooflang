#!/usr/bin/env python3
"""Plot baseline and agent Pareto frontiers for matching decode workloads."""

from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict
from pathlib import Path


RUN = Path(__file__).resolve().parent.parent / (
    "agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/rooflang"
)
DEFAULT_BASELINE = RUN / "results/kimi_k3_gb300_8gpu_decode"
DEFAULT_OPTIMIZED = RUN / "results/kimi_k3_gb300_8gpu_decode_agent"
METRICS = {
    "original": ("tokens_per_s_user", "tokens_per_s_gpu", None),
    "elapsed": (
        "tokens_per_s_user_elapsed", "tokens_per_s_gpu_elapsed",
        "memory_feasible_elapsed",
    ),
    "overlapped": (
        "tokens_per_s_user_overlapped", "tokens_per_s_gpu_overlapped",
        "memory_feasible_overlapped",
    ),
}


def load_records(directory: Path) -> dict[str, dict]:
    path = directory / "raw_results.jsonl"
    if not path.is_file():
        raise ValueError(f"Missing result file: {path}")
    records = {}
    for line_number, line in enumerate(path.read_text().splitlines(), 1):
        if not line.strip():
            continue
        try:
            record = json.loads(line)
        except json.JSONDecodeError as error:
            raise ValueError(f"Invalid JSON in {path}:{line_number}: {error}") from error
        case_id = record.get("case_id")
        if not case_id:
            raise ValueError(f"Missing case_id in {path}:{line_number}")
        records[case_id] = record  # Latest result wins if a resumed search repeats a case.
    return records


def usable(record: dict, metrics: tuple[str, str, str | None]) -> bool:
    x_name, y_name, memory_name = metrics
    return (
        record.get("status") == "ok"
        and (memory_name is None or record.get(memory_name) is True)
        and all(
            isinstance(record.get(name), (int, float))
            and math.isfinite(record[name]) and record[name] > 0
            for name in (x_name, y_name)
        )
    )


def frontier(records: list[dict], metrics: tuple[str, str, str | None]) -> list[dict]:
    x_name, y_name, _ = metrics
    points = sorted(
        (record for record in records if usable(record, metrics)),
        key=lambda record: (-record[x_name], -record[y_name], record["case_id"]),
    )
    result = []
    best_y = -math.inf
    for point in points:
        if point[y_name] > best_y:
            result.append(point)
            best_y = point[y_name]
    return sorted(result, key=lambda point: point[x_name])


def group_records(records: dict[str, dict]) -> dict[tuple[str, str, int], list[dict]]:
    grouped = defaultdict(list)
    for record in records.values():
        key = (record.get("workload"), record.get("hardware"), record.get("n_gpus"))
        if all(value is not None for value in key):
            grouped[key].append(record)
    return grouped


def plot_group(
    key: tuple[str, str, int], baseline: list[dict], optimized: list[dict],
    metrics: tuple[str, str, str | None], output: Path, timing: str,
    common_cases: bool,
) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    x_name, y_name, _ = metrics
    old_frontier = frontier(baseline, metrics)
    new_frontier = frontier(optimized, metrics)
    if not old_frontier or not new_frontier:
        print(f"Skipping {key}: one side has no feasible points")
        return

    fig, ax = plt.subplots(figsize=(10, 7), constrained_layout=True)
    for label, points, color, marker in (
        ("Before", old_frontier, "#3274a1", "o"),
        ("After agent", new_frontier, "#d35436", "s"),
    ):
        ax.plot(
            [point[x_name] for point in points],
            [point[y_name] for point in points],
            color=color, marker=marker, markersize=4, linewidth=2,
            label=f"{label} ({len(points)} frontier points)",
        )

    old_peak = max(old_frontier, key=lambda point: point[y_name])
    new_peak = max(new_frontier, key=lambda point: point[y_name])
    gain = 100 * (new_peak[y_name] / old_peak[y_name] - 1)
    workload, hardware, n_gpus = key
    scope = "common case IDs" if common_cases else "full searched domains"
    ax.set_title(f"{workload} | {hardware} x {n_gpus} GPUs | {timing} | {scope}")
    ax.set_xlabel("Per-user throughput (tokens/s/user)")
    ax.set_ylabel("Per-GPU throughput (tokens/s/GPU)")
    ax.grid(alpha=0.25)
    ax.legend()
    ax.text(
        0.02, 0.98,
        f"Max GPU throughput: {old_peak[y_name]:,.1f} -> "
        f"{new_peak[y_name]:,.1f} tokens/s/GPU ({gain:+.1f}%)\n"
        f"Before: {old_peak['case_id']}\nAfter: {new_peak['case_id']}",
        transform=ax.transAxes, va="top", fontsize=8,
        bbox={"facecolor": "white", "edgecolor": "#cccccc", "alpha": 0.9},
    )
    fig.savefig(output, dpi=170)
    plt.close(fig)
    print(f"{output}: before={len(old_frontier)} points, after={len(new_frontier)} "
          f"points, max GPU throughput {gain:+.2f}%")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, default=DEFAULT_BASELINE)
    parser.add_argument("--optimized", type=Path, default=DEFAULT_OPTIMIZED)
    parser.add_argument("--output-dir", type=Path, default=RUN / "results/pareto_before_after")
    parser.add_argument("--workload", action="append", help="Repeat to select workloads")
    parser.add_argument("--timing", choices=METRICS, default="overlapped")
    parser.add_argument(
        "--common-cases", action="store_true",
        help="Restrict both curves to case IDs present in both result files",
    )
    parser.add_argument(
        "--include-partial", action="store_true",
        help="Plot workloads even when optimized results lack baseline case IDs",
    )
    args = parser.parse_args()

    old = load_records(args.baseline)
    new = load_records(args.optimized)
    if args.common_cases:
        shared_ids = old.keys() & new.keys()
        old = {key: old[key] for key in shared_ids}
        new = {key: new[key] for key in shared_ids}
    old_groups = group_records(old)
    new_groups = group_records(new)
    shared_groups = sorted(old_groups.keys() & new_groups.keys())
    if args.workload:
        shared_groups = [key for key in shared_groups if key[0] in args.workload]
    if not shared_groups:
        raise SystemExit("No matching workload/hardware/GPU-count groups found")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    for key in shared_groups:
        workload, hardware, n_gpus = key
        missing = (
            {record["case_id"] for record in old_groups[key]}
            - {record["case_id"] for record in new_groups[key]}
        )
        if missing and not args.include_partial:
            print(f"Skipping {key}: optimized results are incomplete "
                  f"({len(missing)} baseline case IDs missing); "
                  "use --include-partial to plot them")
            continue
        suffix = "_common_cases" if args.common_cases else ""
        output = args.output_dir / (
            f"pareto_before_after_{workload}_{hardware}_g{n_gpus}_{args.timing}{suffix}.png"
        )
        plot_group(key, old_groups[key], new_groups[key], METRICS[args.timing],
                   output, args.timing, args.common_cases)


if __name__ == "__main__":
    main()
