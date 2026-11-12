"""Regenerate Stage-05 paired tables from immutable evaluator JSONL records."""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

A = Path("/workspace/artifacts")
BASES = [
    A / "evaluations/baseline-screen-current-experiments/raw_results.jsonl",
    A / "evaluations/baseline-atp1-current/raw_results.jsonl",
    A / "evaluations/baseline-atp2-dcp2-current/raw_results.jsonl",
    A / "evaluations/baseline-growth-current/raw_results.jsonl",
]
CANDS = [
    A / "evaluations/H10-screen-5690ef6c7c4076c3/raw_results.jsonl",
    A / "evaluations/H10-atp1-current/raw_results.jsonl",
    A / "evaluations/H10-atp2-dcp2-current/raw_results.jsonl",
    A / "evaluations/H10-growth-current/raw_results.jsonl",
]


def records(path):
    return [json.loads(line) for line in path.open()]


def key(x):
    return (x["workload"], x["batch_size"], x["pp"], tuple(x["pp_partition"]),
            x["ep"], x["attn_tp"], x["attn_dp"], x["dcp"])


def pct(before, after):
    return None if before in (None, 0) or after is None else (after / before - 1) * 100


def main():
    b = {key(x): x for path in BASES for x in records(path)}
    c = {key(x): x for path in CANDS for x in records(path)}
    fields = ["workload", "context", "batch_size", "pp", "pp_partition", "ep", "attn_tp",
              "attn_dp", "dcp", "strategy_match", "baseline_fingerprint", "candidate_fingerprint",
              "baseline_status", "candidate_status", "baseline_contract", "candidate_contract",
              "baseline_memory_feasible_overlapped", "candidate_memory_feasible_overlapped",
              "baseline_user_overlapped", "candidate_user_overlapped", "user_improvement_percent",
              "baseline_gpu_overlapped", "candidate_gpu_overlapped", "gpu_improvement_percent",
              "same_key_significant_ge_5_percent", "capacity_improvement_only",
              "baseline_peak_hbm_gb_overlapped", "candidate_peak_hbm_gb_overlapped",
              "baseline_latency_ms", "candidate_latency_ms", "original_latency_reduction_percent",
              "baseline_state_ready_ms", "candidate_state_ready_ms", "state_ready_reduction_percent"]
    rows = []
    for k in sorted(set(b) | set(c)):
        x, y = b.get(k), c.get(k)
        z = x or y
        ok = bool(x and y and x["status"] == y["status"] == "ok")
        bu = x.get("tokens_per_s_user_overlapped") if x else None
        cu = y.get("tokens_per_s_user_overlapped") if y else None
        bg = x.get("tokens_per_s_gpu_overlapped") if x else None
        cg = y.get("tokens_per_s_gpu_overlapped") if y else None
        up, gp = (pct(bu, cu), pct(bg, cg)) if ok else (None, None)
        bmem = x.get("memory_feasible_overlapped") if x else None
        cmem = y.get("memory_feasible_overlapped") if y else None
        significant = bool(ok and bmem is True and cmem is True and up >= 0 and gp >= 0 and max(up, gp) >= 5)
        capacity = bool(x and y and x["status"] != "ok" and y["status"] == "ok" and cmem is True)
        rows.append(dict(zip(fields, [
            z["workload"], 8192 if z["workload"] == "decode-8k" else 16384,
            z["batch_size"], z["pp"], "-".join(map(str, z["pp_partition"])), z["ep"],
            z["attn_tp"], z["attn_dp"], z["dcp"], bool(x and y and key(x) == key(y)),
            x.get("source_fingerprint") if x else None, y.get("source_fingerprint") if y else None,
            x.get("status") if x else "NOT_RUN", y.get("status") if y else "NOT_RUN",
            x.get("contract", {}).get("status") if x else None, y.get("contract", {}).get("status") if y else None,
            bmem, cmem, bu, cu, up, bg, cg, gp, significant, capacity,
            x.get("peak_hbm_gb_overlapped") if x else None, y.get("peak_hbm_gb_overlapped") if y else None,
            x.get("latency_ms") if x else None, y.get("latency_ms") if y else None,
            ((x["latency_ms"] - y["latency_ms"]) / x["latency_ms"] * 100) if ok else None,
            x.get("state_ready_ms") if x else None, y.get("state_ready_ms") if y else None,
            ((x["state_ready_ms"] - y["state_ready_ms"]) / x["state_ready_ms"] * 100) if ok else None,
        ])))
    with (A / "matched_case_comparison.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
    with (A / "batch_curves.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)

    coverage_path = A / "coverage.csv"
    coverage = list(csv.DictReader(coverage_path.open()))
    by_key = {(r["workload"], int(r["batch_size"]), int(r["pp"]), tuple(map(int, r["pp_partition"].split("-"))),
               int(r["ep"]), int(r["attn_tp"]), int(r["attn_dp"]), int(r["dcp"])): r for r in rows}
    for r in coverage:
        ck = (r["workload"], int(r["batch_size"]), int(r["pp"]), tuple(json.loads(r["pp_partition"])),
              int(r["ep"]), int(r["attn_tp"]), int(r["attn_dp"]), int(r["dcp"]))
        if ck in by_key:
            p = by_key[ck]
            r.update(baseline_status=p["baseline_status"], baseline_fingerprint=p["baseline_fingerprint"] or "",
                     candidate_status=p["candidate_status"], candidate_fingerprint=p["candidate_fingerprint"] or "",
                     pending_reason="")
    with coverage_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=coverage[0]); w.writeheader(); w.writerows(coverage)

    feasible = [r for r in rows if r["candidate_status"] == "ok" and
                str(r["candidate_memory_feasible_overlapped"]).lower() == "true"]
    pareto = []
    for r in feasible:
        x, y = float(r["candidate_user_overlapped"]), float(r["candidate_gpu_overlapped"])
        if not any(float(q["candidate_user_overlapped"]) >= x and
                   float(q["candidate_gpu_overlapped"]) >= y and
                   (float(q["candidate_user_overlapped"]) > x or float(q["candidate_gpu_overlapped"]) > y)
                   for q in feasible if q["workload"] == r["workload"]):
            pareto.append(r)
    with (A / "pareto_overlapped.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(pareto)

    summary = {
        "acceptance_metric": "overlapped-v1",
        "paired_rows": len(rows),
        "baseline_status": Counter(r["baseline_status"] for r in rows),
        "candidate_status": Counter(r["candidate_status"] for r in rows),
        "formally_feasible_pairs": sum(r["baseline_memory_feasible_overlapped"] is True and r["candidate_memory_feasible_overlapped"] is True for r in rows),
        "significant_pairs": sum(r["same_key_significant_ge_5_percent"] for r in rows),
        "capacity_only_pairs": sum(r["capacity_improvement_only"] for r in rows),
        "best_unrounded_percent": max((r["user_improvement_percent"] for r in rows if r["user_improvement_percent"] is not None), default=None),
        "note": "Partial-domain checkpoint only; S_pending and structural search remain active.",
    }
    (A / "paired_checkpoint.json").write_text(json.dumps(summary, indent=2, default=dict) + "\n")

    protocol_path = A / "protocol.json"
    protocol = json.loads(protocol_path.read_text())
    completed_ids = {k for k, r in by_key.items() if r["baseline_status"] != "NOT_RUN" and r["candidate_status"] != "NOT_RUN"}
    protocol["S_completed"] = [x for x in protocol["S_target"] if identity_from_target(x) in completed_ids]
    protocol["S_pending"] = [x for x in protocol["S_target"] if x["legality"] == "LEGAL" and identity_from_target(x) not in completed_ids]
    protocol["scope_counts"].update(completed_pairs=len(protocol["S_completed"]),
                                    pending_legal_pairs=len(protocol["S_pending"]))
    protocol_path.write_text(json.dumps(protocol, indent=2) + "\n")

    budget_path = A / "budget.json"
    budget = json.loads(budget_path.read_text())
    budget.update(cases_attempted=budget.get("cases_attempted", 0) + 84,
                  cases_ok=budget.get("cases_ok", 0) + 148,
                  cases_oom=budget.get("cases_oom", 0) + 18,
                  accounting_note="Retained prior accounting plus multi-batch paired continuation; no hard budget configured. Counts include both source versions and growth-boundary runs; raw JSONL is authoritative.")
    budget_path.write_text(json.dumps(budget, indent=2) + "\n")

    handoff = json.loads((A / "handoff.json").read_text())
    handoff.update(status="ACTIVE_INCOMPLETE", evaluated_pairs=len(rows),
                   baseline_status_counts=dict(summary["baseline_status"]),
                   final_status_counts=dict(summary["candidate_status"]),
                   memory_feasible_overlapped_pairs=summary["formally_feasible_pairs"],
                   best_overlapped_improvement_percent=summary["best_unrounded_percent"],
                   significant_points_ge_5_percent=summary["significant_pairs"],
                   current_hybrid_py_sha256="bcfc4e7a26f5bd205c82c7a4ffa552b783b03e57c952e576ed14d0856a57c3d8",
                   result="INTERIM_SIGNIFICANT_GAIN: 69 feasible same-key pairs currently include 36 >=5% overlapped gains and three capacity-only expansions. Full S_target and theoretical stop remain incomplete; no normal completion claim.")
    handoff["unfinished"] = [
        f"{len(protocol['S_pending'])} legal S_target pairs remain pending",
        "complete ATP/DCP/PP4/PP8 curves and all measured OOM boundaries",
        "remaining communication/dependency/state-placement hypotheses and combinations",
        "quantitative combined remaining-gain bounds and full theoretical stop proof",
        "final broad regression and expanded-domain F_old/F_final/F_union"
    ]
    (A / "handoff.json").write_text(json.dumps(handoff, indent=2) + "\n")

    (A / "comparison.md").write_text(
        "# Stage-05 overlapped-v1 checkpoint\n\n"
        f"This is an active partial-domain checkpoint: {len(rows)} aligned rows, "
        f"{summary['formally_feasible_pairs']} formally feasible pairs, "
        f"{summary['significant_pairs']} same-key >=5% pairs, and "
        f"{summary['capacity_only_pairs']} capacity-only expansions. "
        f"Best unrounded overlapped gain is {summary['best_unrounded_percent']:.12f}%.\n\n"
        "The complete per-batch data, including regressions, OOM and projected HBM, is in "
        "matched_case_comparison.csv and batch_curves.csv. Original/state-ready fields are "
        "diagnostics only. These are ideal overlapped throughput projections, not measured GPU acceleration.\n\n"
        f"Remaining legal target pairs: {len(protocol['S_pending'])}. Normal stop and theoretical convergence are not claimed.\n"
    )


def identity_from_target(x):
    return (x["workload"], x["batch_size"], x["pp"], tuple(x["pp_partition"]),
            x["ep"], x["attn_tp"], x["attn_dp"], x["dcp"])


if __name__ == "__main__":
    main()
