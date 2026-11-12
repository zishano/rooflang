"""Generate v3 strategy manifests, paired evidence, coverage, and checkpoint tables."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path


BATCHES = (1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024)
CONTEXTS = (8192, 16384)
N_LAYERS = 93
N_HEADS = 96
N_EXPERTS = 384


def read_jsonl(path):
    if not path.exists():
        return []
    result = []
    with path.open() as stream:
        for line_number, line in enumerate(stream, 1):
            if line.strip():
                row = json.loads(line)
                row["_source_path"] = str(path)
                row["_source_line"] = line_number
                result.append(row)
    return result


def strategy_tuple(row):
    return (
        row.get("cp"), row.get("dp"), row.get("ep"), row.get("pp"),
        row.get("attn_dp"), row.get("attn_tp"), row.get("dcp"),
        tuple(row.get("pp_partition", ())),
    )


def case_key(row):
    return (row.get("workload"), row.get("batch_size"), *strategy_tuple(row))


def manifest_for(row):
    pp = row["pp"]
    ep = row["ep"]
    adp = row["attn_dp"]
    atp = row["attn_tp"]
    dcp = row["dcp"]
    batch = row["batch_size"]
    context = row["seq_prefill"]
    partition = row["pp_partition"]
    stages, layer = [], 0
    for stage, count in enumerate(partition):
        groups = []
        for group in range(adp):
            ranks = []
            for rank in range(atp):
                head_start = rank * (N_HEADS // atp)
                head_stop = (rank + 1) * (N_HEADS // atp)
                ranks.append({
                    "logical_rank": rank,
                    "physical_gpu": stage * ep + group * atp + rank,
                    "heads": [head_start, head_stop],
                    "kda_state_heads": [head_start, head_stop],
                    "kv_position_rule": {
                        "dcp_local_rank": rank % dcp,
                        "start": rank % dcp,
                        "stop": context,
                        "stride": dcp,
                    },
                    "mla_query_column_slice": [head_start * 192, head_stop * 192],
                    "mla_output_row_slice": [head_start * 128, head_stop * 128],
                })
            local_batch = batch // adp
            groups.append({
                "attention_group": group,
                "batch_indices": [group * local_batch, (group + 1) * local_batch],
                "ranks": ranks,
                "dcp_groups": [list(range(base, base + dcp)) for base in range(0, atp, dcp)],
            })
        expert_owners = []
        for local_rank in range(ep):
            width = N_EXPERTS // ep
            expert_owners.append({
                "physical_gpu": stage * ep + local_rank,
                "expert_indices": [local_rank * width, (local_rank + 1) * width],
            })
        stages.append({
            "stage": stage,
            "physical_gpus": list(range(stage * ep, (stage + 1) * ep)),
            "layers": [layer, layer + count],
            "attention_groups": groups,
            "expert_owners": expert_owners,
        })
        layer += count
    layout_variant = row.get("_layout_variant", "initial-hybrid-v3")
    result = {
        "schema": "kimi-k3-sharding-v3",
        "global": {
            "batch": [0, batch], "heads": [0, N_HEADS],
            "context": [0, context], "experts": [0, N_EXPERTS],
            "layers": [0, N_LAYERS], "hidden": [0, 7168],
        },
        "strategy": {
            "CP": row["cp"], "DP": row["dp"], "EP": ep, "PP": pp,
            "ADP": adp, "ATP": atp, "DCP": dcp,
            "pp_partition": partition,
        },
        "internal_layout": {
            "variant": layout_variant,
            "embedding_columns": atp if layout_variant in ("embedding-column", "embedding-logits-column") else 1,
            "logits_vocabulary_columns": atp if layout_variant == "embedding-logits-column" else 1,
            "embedding_restore": "Broadcast token indices; Gather hidden columns" if layout_variant in ("embedding-column", "embedding-logits-column") else "none",
            "logits_restore": "Broadcast final hidden; Gather full vocabulary logits before unchanged Sampling" if layout_variant == "embedding-logits-column" else "none",
        },
        "stages": stages,
        "restoration": {
            "request_axis": "Scatter/Gather over ADP",
            "head_axis": "Broadcast inputs; row/column projection slices; Reduce partial outputs over ATP",
            "dcp_axis": "AllGather queries, AllToAll fp32 partial+LSE, exact max/LSE-weighted softmax merge",
            "moe_axis": "stage-local expert dispatch/combine with all 384 experts and unchanged top-k routing",
            "pp_axis": "explicit Send of hidden and residual-bank tensors at every stage boundary",
        },
        "state_ownership": "KDA old/new recurrent and conv state follow the same ATP head ranges; MLA KV follows DCP position strides; all holds precede full_state_ready.",
        "weight_identity": "Layer, attention-group, TP rank, original port, and global slice remain in weight_id; physical replicas are distinct by HBM.",
    }
    canonical = json.dumps(result, sort_keys=True, separators=(",", ":"))
    result["layout_signature"] = hashlib.sha256(canonical.encode()).hexdigest()
    return result


def eligible(row):
    return bool(
        row and row.get("status") == "ok"
        and row.get("contract", {}).get("status") == "PASS"
        and row.get("memory_feasible_overlapped") is True
    )


def pair(pair_id, baseline, candidate, track, comparison_kind, strategy_changed, note=""):
    record = {
        "pair_id": pair_id,
        "comparison_kind": comparison_kind,
        "optimization_track": track,
        "strategy_changed": strategy_changed,
        "external_strategy_match": strategy_tuple(baseline) == strategy_tuple(candidate) if baseline and candidate else None,
        "logical_layout_match": not strategy_changed if baseline and candidate else None,
        "baseline_status": baseline.get("status") if baseline else "MISSING_BASELINE",
        "candidate_status": candidate.get("status") if candidate else "UNTESTED",
        "note": note,
    }
    for side, row in (("baseline", baseline), ("candidate", candidate)):
        if not row:
            continue
        m = manifest_for(row)
        record.update({
            f"{side}_case_id": row.get("display_id", row.get("case_id")),
            f"{side}_workload": row.get("workload"),
            f"{side}_context": row.get("seq_prefill"),
            f"{side}_batch": row.get("batch_size"),
            f"{side}_strategy": json.dumps(m["strategy"], separators=(",", ":")),
            f"{side}_layout_signature": m["layout_signature"],
            f"{side}_source_fingerprint": row.get("source_fingerprint"),
            f"{side}_contract": row.get("contract", {}).get("status"),
            f"{side}_memory_feasible_overlapped": row.get("memory_feasible_overlapped"),
            f"{side}_user_overlapped": row.get("tokens_per_s_user_overlapped"),
            f"{side}_gpu_overlapped": row.get("tokens_per_s_gpu_overlapped"),
            f"{side}_original_ms": row.get("latency_ms"),
            f"{side}_state_ready_ms": row.get("state_ready_ms"),
            f"{side}_peak_hbm_gb_overlapped": row.get("peak_hbm_gb_overlapped"),
            f"{side}_raw_path": row.get("_source_path"),
            f"{side}_raw_line": row.get("_source_line"),
        })
    if eligible(baseline) and eligible(candidate):
        if baseline["workload"] == candidate["workload"] and baseline["batch_size"] == candidate["batch_size"]:
            record["user_gain_pct"] = 100 * (candidate["tokens_per_s_user_overlapped"] / baseline["tokens_per_s_user_overlapped"] - 1)
            record["gpu_gain_pct"] = 100 * (candidate["tokens_per_s_gpu_overlapped"] / baseline["tokens_per_s_gpu_overlapped"] - 1)
            record["original_reduction_pct"] = 100 * (baseline["latency_ms"] - candidate["latency_ms"]) / baseline["latency_ms"]
            record["formal"] = True
    return record


def write_csv(path, rows):
    fields = sorted({key for row in rows for key in row})
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifacts", type=Path, default=Path("/workspace/artifacts"))
    args = parser.parse_args()
    root = args.artifacts
    evals = root / "evaluations"
    initial_paths = [
        evals / "B0-initial-b128-screen" / "raw_results.jsonl",
        evals / "B0-initial-b128-16k" / "raw_results.jsonl",
        evals / "B0-initial-reference-atp8-curves" / "raw_results.jsonl",
    ]
    initial_rows = []
    for path in initial_paths:
        initial_rows.extend(read_jsonl(path))
    # Prefer the dedicated curve record when duplicate keys are identical.
    initial = {case_key(row): row for row in initial_rows}
    a1_rows = read_jsonl(evals / "A1-mla-query-absorb-fusion" / "raw_results.jsonl")
    a2_rows = read_jsonl(evals / "A2-mla-local-fusion" / "raw_results.jsonl")
    a4_rows = read_jsonl(evals / "A4-anchor-coverage" / "raw_results.jsonl")
    a1, a2, a4 = ({case_key(row): row for row in rows} for rows in (a1_rows, a2_rows, a4_rows))
    b1_rows = read_jsonl(evals / "B1-embedding-column-shard" / "raw_results.jsonl")
    for row in b1_rows:
        row["_layout_variant"] = "embedding-column"
    b1 = {case_key(row): row for row in b1_rows}
    b2_rows = []
    for name in ("B2fix-embedding-logits-column-shard", "B2-low-batch", "B2-16k-low-batch", "B2-mid-high", "B2-anchor-same-config"):
        b2_rows.extend(read_jsonl(evals / name / "raw_results.jsonl"))
    for row in b2_rows:
        row["_layout_variant"] = "embedding-logits-column" if row["attn_tp"] > 1 else "initial-hybrid-v3"
    b2 = {case_key(row): row for row in b2_rows}

    manifests = {}
    for row in [*initial.values(), *a1.values(), *a2.values(), *a4.values(), *b1.values(), *b2.values()]:
        if row.get("status") == "ok":
            m = manifest_for(row)
            manifests[m["layout_signature"]] = m
    (root / "sharding_manifests.json").write_text(json.dumps(manifests, indent=2, sort_keys=True) + "\n")

    pairs = []
    for key, candidate in sorted(a4.items(), key=lambda item: str(item[0])):
        pairs.append(pair(f"A4-init-{len(pairs)+1:03d}", initial.get(key), candidate,
                          "A_IMPLEMENTATION", "initial_to_candidate", False))
        pairs.append(pair(f"A4-parent-{len(pairs)+1:03d}", a2.get(key), candidate,
                          "A_IMPLEMENTATION", "parent_to_candidate", False))
    for context in CONTEXTS:
        workload = f"decode-{context // 1024}k"
        for batch in BATCHES:
            ref_key = (workload, batch, 1, 8, 8, 1, 8, 1, 1, (93,))
            best_key = (workload, batch, 1, 1, 8, 1, 1, 8, 8, (93,))
            baseline, candidate = initial.get(ref_key), initial.get(best_key)
            if baseline or candidate:
                pairs.append(pair(f"B-select-{context}-{batch}", baseline, candidate,
                                  "B_ARCHITECTURE_STRATEGY", "initial_reference_to_selected_strategy", True,
                                  "Initial source on both sides; STRATEGY_SELECTION_GAIN or capacity-only."))
                current = a4.get(best_key)
                if baseline or current:
                    pairs.append(pair(f"COMBINED-{context}-{batch}", baseline, current,
                                      "COMBINED", "initial_to_candidate", True,
                                      "Strategy selection plus A4 implementation; isolate implementation with A4-init rows."))
    for key, candidate in sorted(b2.items(), key=lambda item: str(item[0])):
        baseline = initial.get(key)
        layout_changed = key[7] > 1
        pairs.append(pair(f"B2-initial-{len(pairs)+1:03d}", baseline, candidate,
                          "B_ARCHITECTURE_STRATEGY" if layout_changed else "A_IMPLEMENTATION",
                          "initial_same_external_strategy_to_new_layout" if layout_changed else "initial_to_candidate",
                          layout_changed,
                          "NEW_ARCHITECTURE_GAIN when >=5%; capacity-only when initial is OOM." if layout_changed else "ATP1 does not activate column sharding; A4 fusion only."))
        parent = b1.get(key)
        if parent:
            pairs.append(pair(f"B2-parent-{len(pairs)+1:03d}", parent, candidate,
                              "B_ARCHITECTURE_STRATEGY", "parent_to_candidate", True,
                              "Incremental logits-vocabulary sharding over embedding-only parent."))
        reference_key = (key[0], key[1], 1, 8, 8, 1, 8, 1, 1, (93,))
        reference = initial.get(reference_key)
        if reference and layout_changed:
            pairs.append(pair(f"B2-overall-{len(pairs)+1:03d}", reference, candidate,
                              "COMBINED", "initial_reference_to_new_layout", True,
                              "Overall strategy selection plus new embedding/logits layout and A4 fusion."))
    write_csv(root / "matched_case_comparison.csv", pairs)

    coverage = []
    for context in CONTEXTS:
        workload = f"decode-{context // 1024}k"
        for batch in BATCHES:
            for adp, atp, dcp in ((8, 1, 1), (1, 8, 8)):
                key = (workload, batch, 1, adp, 8, 1, adp, atp, dcp, (93,))
                row = initial.get(key)
                coverage.append({
                    "workload": workload, "batch": batch, "PP": 1, "EP": 8,
                    "ADP": adp, "ATP": atp, "DCP": dcp,
                    "status": row.get("status") if row else ("INVALID" if batch % adp else "UNTESTED"),
                    "raw_path": row.get("_source_path") if row else "",
                    "raw_line": row.get("_source_line") if row else "",
                })
    write_csv(root / "coverage.csv", coverage)

    # Three required views, represented in one evidence CSV and a concise Markdown checkpoint.
    table_pairs = []
    for batch in BATCHES:
        key = ("decode-8k", batch, 1, 8, 8, 1, 8, 1, 1, (93,))
        table_pairs.append(pair(f"T1-anchor-b{batch}", initial.get(key), b2.get(key),
                                "A_IMPLEMENTATION", "initial_to_candidate", False))
    b128_keys = sorted((key for key in initial if key[0] == "decode-8k" and key[1] == 128), key=str)
    for index, key in enumerate(b128_keys, 1):
        table_pairs.append(pair(f"T2-b128-s{index:02d}", initial.get(key), b2.get(key),
                                "A_IMPLEMENTATION", "initial_to_candidate", False))
    for context in CONTEXTS:
        key = (f"decode-{context // 1024}k", 128, 1, 8, 8, 1, 8, 1, 1, (93,))
        table_pairs.append(pair(f"T3-context-{context}", initial.get(key), b2.get(key),
                                "A_IMPLEMENTATION", "initial_to_candidate", False))
    write_csv(root / "baseline_comparison.csv", table_pairs)

    def fmt(value):
        return "—" if value is None else f"{value:.2f}"
    def table(rows, title):
        lines = [f"## {title}", "", "| Pair | Workload/B | Status | GPU before→after | GPU gain | User before→after | User gain | Track/layout |", "|---|---|---|---:|---:|---:|---:|---|"]
        for row in rows:
            status = f"{row['baseline_status']}/{row['candidate_status']}"
            lines.append(f"| {row['pair_id']} | {row.get('baseline_workload','—')}/B{row.get('baseline_batch','—')} | {status} | {fmt(row.get('baseline_gpu_overlapped'))}→{fmt(row.get('candidate_gpu_overlapped'))} | {fmt(row.get('gpu_gain_pct'))}% | {fmt(row.get('baseline_user_overlapped'))}→{fmt(row.get('candidate_user_overlapped'))} | {fmt(row.get('user_gain_pct'))}% | {row['optimization_track']}; layout_changed={row['strategy_changed']} |")
        return lines
    t1 = [row for row in table_pairs if row["pair_id"].startswith("T1")]
    t2 = [row for row in table_pairs if row["pair_id"].startswith("T2")]
    t3 = [row for row in table_pairs if row["pair_id"].startswith("T3")]
    md = [
        "# Same-config baseline comparison — ACTIVE_CHECKPOINT", "",
        "Protocol `same-config-three-tables-v1`. Overlapped values are ideal simulator projections, not real-GPU measurements or an executed overlapped schedule.", "",
        "Initial fingerprint: `59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f`. Candidate B2 is fixed per table; missing rows remain UNTESTED and are never filled with zero.", "",
        *table(t1, "① decode-8k, anchor strategy, per batch"), "",
        *table(t2, "② decode-8k B128, per external strategy"), "",
        *table(t3, "③ B128 anchor strategy, per context"), "",
        "Diagnostics, source paths/lines, contract, memory feasibility, original/state-ready latency, HBM, signatures, and unrounded formulas are in `baseline_comparison.csv`.",
        "Parent→current A2→A4 pairs are in `matched_case_comparison.csv`; both are NO_INCREMENT. Cross-strategy B gains are separate and do not replace these same-config tables.",
    ]
    (root / "baseline_comparison.md").write_text("\n".join(md) + "\n")


if __name__ == "__main__":
    main()
