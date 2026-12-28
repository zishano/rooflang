"""Read-only post-simulation performance feedback. All times are milliseconds.

API: profile_simulation(record, result, graph, placement, hardware, layers=()).
CLI: python -m rooflang.analysis.dense_feedback --candidate RECORD_OR_PROFILE
     [--case-id ID] [--baseline RECORD_OR_PROFILE] --output-dir DIR
No simulator, cost, placement, or metric is modified by this module.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

UNAVAILABLE = "unavailable"
CONFIG_FIELDS = (
    "model", "hardware", "n_gpus", "stage", "workload", "seq_prefill",
    "batch_size", "parallel_family", "cp", "dp", "ep", "pp", "pp_partition",
    "attn_tp", "attn_dp", "dcp", "precision",
)
METRICS = (
    "latency_ms", "state_ready_ms", "tokens_per_s_user", "tokens_per_s_gpu",
    "tokens_per_s_user_state_ready", "tokens_per_s_gpu_state_ready",
    "tokens_per_s_user_overlapped", "tokens_per_s_gpu_overlapped",
    "peak_hbm_gb_overlapped", "memory_feasible_overlapped", "peak_hbm_gb", "peak_dram_gb",
)
COST_FIELDS = ("elapsed_ms", "compute_service_ms", "memory_service_ms",
               "network_service_ms", "local_elapsed_ms", "network_elapsed_ms",
               "input_bytes", "loaded_weight_bytes", "output_bytes",
               "logical_payload_bytes", "transferred_bytes")


def _json_default(value):
    # Exact fractional workload dimensions are retained as strings.
    return str(value)


def _digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True,
                                     default=_json_default).encode()).hexdigest()


def _aggregate(rows, key):
    groups = {}
    for row in rows:
        name = str(row[key])
        item = groups.setdefault(name, {key: row[key], "count": 0,
                                      **{f: 0.0 for f in COST_FIELDS}})
        item["count"] += 1
        for field in COST_FIELDS:
            if isinstance(row.get(field), (int, float)):
                item[field] += row[field]
    return sorted(groups.values(), key=lambda r: r["elapsed_ms"], reverse=True)


def _union_ms(intervals):
    end = None
    total = 0.0
    for left, right in sorted(intervals):
        total += max(0, right - max(left, end if end is not None else left))
        end = max(right, end if end is not None else right)
    return total / 1000


def _base(record):
    config = {key: record.get(key, UNAVAILABLE) for key in CONFIG_FIELDS}
    if isinstance(config["pp_partition"], tuple):
        config["pp_partition"] = list(config["pp_partition"])
    config["parallel_family"] = record.get("parallel_family", "legacy")
    # Legacy has CP/DP/EP/PP, no independently declared Attention TP/DCP.
    if config["parallel_family"] == "legacy":
        config["attn_tp"] = config["attn_dp"] = config["dcp"] = "not_applicable"
    return {
        "schema_version": "rooflang-dense-feedback-v0.1",
        "units": {"time": "ms", "memory": "bytes (GB = 1e9 bytes)"},
        "configuration": config,
        "provenance": {k: record.get(k, UNAVAILABLE) for k in
                       ("case_id", "source_fingerprint", "optimization_sha256",
                        "evaluation_version", "contract")},
        "record": dict(record),
        "performance": {k: record.get(k, UNAVAILABLE) for k in METRICS},
        "status": record.get("status", UNAVAILABLE),
        "hardware": UNAVAILABLE, "operators": UNAVAILABLE,
        "operator_types": UNAVAILABLE, "layers": UNAVAILABLE,
        "communication": UNAVAILABLE, "hbm": UNAVAILABLE,
        "graph": UNAVAILABLE, "layouts": UNAVAILABLE,
        "limitations": [
            "Service times and overlapping operator durations are not additive wall time.",
            "Top operators/layers rank cumulative work, not proven critical-path impact.",
            "No exact timeline/critical-path analysis or automatic causal proof in V0.1.",
            "Tensor shape/placement does not prove logical shard index equivalence.",
        ],
    }


def profile_record(record):
    """Existing summary-only records remain useful; missing detail stays explicit."""
    profile = _base(record)
    profile["detail_source"] = "summary_record_only"
    profile["limitations"].append(
        "This record has no operator trace/placement; rerun with the reporting hook "
        "or supply a previously generated profile for detailed attribution.")
    return profile


def attach_legacy_trace_summary(profile, path):
    """Reuse run_one.py's aggregate microsecond stats without inventing events."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    fields = {"elapsed_ms": "elapsed", "compute_service_ms": "ct",
              "memory_service_ms": "mt", "network_elapsed_ms": "network",
              "local_elapsed_ms": "local"}
    types = []
    for name, stats in data["stats"].items():
        types.append({"type": name, "count": int(stats["count"]),
                      **{field: (stats[fields[field]]/1000 if field in fields
                                and fields[field] in stats else UNAVAILABLE)
                         for field in COST_FIELDS}})
    profile = dict(profile)
    profile["operator_types"] = sorted(types, key=lambda r:r["elapsed_ms"], reverse=True)
    profile["detail_source"] = "legacy_aggregate_trace_summary"
    profile["legacy_trace_summary"] = str(Path(path).resolve())
    profile["limitations"] = [v for v in profile["limitations"]
                              if not v.startswith("This record has no operator trace")]
    profile["limitations"].append(
        "Legacy summary is caller-bound to this record, not independently fingerprinted. "
        "It aggregates output-path work after measurement_start in microseconds; "
        "individual operators, layers, communication payloads and placement remain unavailable.")
    return profile


def _layer_map(layers):
    owners = defaultdict(set)
    def visit(value, layer, seen):
        identity = id(value)
        if identity in seen:
            return
        seen.add(identity)
        if isinstance(value, dict):
            for child in value.values():
                visit(child, layer, seen)
        elif isinstance(value, (list, tuple)):
            for child in value:
                visit(child, layer, seen)
        elif hasattr(value, "inputs") and hasattr(value, "outputs"):
            owners[value].add(layer)
            for member in getattr(value, "members", ()):
                visit(member, layer, seen)
    for index, layer in enumerate(layers):
        seen = set()
        for value in vars(layer).values():
            visit(value, index, seen)
    return owners


def profile_simulation(record, result, graph, placement, hardware, layers=()):
    """Observe existing objects after simulation. Never mutate the model/result."""
    if result is None:
        return profile_record(record)
    from rooflang.language.kernels.comm import CommKernel
    profile = _base(record)
    profile["detail_source"] = "simulation_result_and_placement"
    devices = sorted((n for n in hardware.nodes if getattr(n, "kind", None) == "gpu"),
                     key=lambda n: n.name)
    gpu_info = []
    for device in devices:
        memory = hardware.find_local_memory(device)
        fabric = hardware.find_fabric(device, memory)
        gpu_info.append({"device": device.name, "tflops_by_dtype": device.tflops,
                         "hbm": memory.name, "hbm_capacity_gb": memory.capacity_gb,
                         "hbm_read_bandwidth_gbs": fabric.dst_to_src_bandwidth_gbs,
                         "hbm_write_bandwidth_gbs": fabric.src_to_dst_bandwidth_gbs})
    profile["hardware"] = {"gpus": gpu_info, "fabrics": [
        {"name": e.name, "src": e.src.name, "dst": e.dst.name,
         "src_to_dst_bandwidth_gbs": e.src_to_dst_bandwidth_gbs,
         "dst_to_src_bandwidth_gbs": e.dst_to_src_bandwidth_gbs,
         "alpha_us": e.alpha_us, "full_duplex": e.is_full_duplex}
        for _, _, attr in hardware._graph.edges(data=True) for e in attr["fabrics"]]}
    entries = list(result.trace)
    ids = {entry.kernel: index for index, entry in enumerate(entries)}
    owners = _layer_map(layers)
    layouts, rows = {}, []
    signatures = Counter()
    weight_totals, seen_weights = defaultdict(float), set()
    for entry in entries:
        k = entry.kernel
        layer = getattr(k, "layer_id", None)
        if layer is None:
            known = owners.get(k, set())
            if not known and getattr(k, "members", None):
                known = set().union(*(owners.get(m, set()) for m in k.members))
            layer = next(iter(known)) if len(known) == 1 else UNAVAILABLE
        tensors = {}
        for role in ("inputs", "outputs", "weights"):
            tensors[role] = {}
            for port, tensor in getattr(k, role).items():
                memory = placement.get_tensor_memory(tensor)
                tensors[role][port] = {"shape": list(tensor.shape), "dtype": tensor.dtype,
                                       "bytes": float(tensor.size_bytes),
                                       "memory": memory.name if memory else UNAVAILABLE}
                if role == "weights":
                    tensors[role][port]["weight_id"] = str(tensor.weight_id)
                if role == "weights" and memory is not None:
                    # Match simulator's (memory, weight_id) de-duplication.
                    wid = tensor.weight_id
                    identity = (memory, wid) if wid is not None else None
                    if identity is None or identity not in seen_weights:
                        weight_totals[memory] += float(tensor.size_bytes)
                        if identity is not None:
                            seen_weights.add(identity)
        layout_id = _digest(tensors)
        layouts.setdefault(layout_id, tensors)
        measured_us = max(0.0, entry.end_us - max(entry.start_us, result.measurement_start_us))
        row = {
            "id": ids[k], "type": type(k).__name__,
            "label": getattr(k, "label", type(k).__name__), "layer": layer,
            "device": entry.device.name, "stream": entry.stream,
            "layout_id": layout_id, "bound": entry.bound.value,
            "elapsed_ms": measured_us / 1000,
            "start_ms": entry.start_us / 1000,
            "end_ms": entry.end_us / 1000,
            "full_elapsed_ms": (entry.end_us-entry.start_us) / 1000,
            "compute_service_ms": entry.compute_time_us / 1000,
            "memory_service_ms": entry.memory_time_us / 1000,
            "network_service_ms": entry.network_time_us / 1000,
            "local_elapsed_ms": entry.local_elapsed_time_us / 1000,
            "network_elapsed_ms": entry.network_elapsed_time_us / 1000,
            "input_bytes": float(k.input_bytes),
            "loaded_weight_bytes": float(k.loaded_weight_bytes),
            "output_bytes": float(k.output_bytes),
            "logical_payload_bytes": float(getattr(k, "total_bytes", 0)),
            "transferred_bytes": float(getattr(k, "transferred_bytes", 0)),
        }
        row["measured"] = entry.end_us > result.measurement_start_us
        row["cost_scope"] = "whole_operator; includes preload for unmeasured operators"
        # Kernel defines transferred_bytes even for tensorless control nodes.
        # Attribute presence is not a collective classifier.
        row["communication"] = isinstance(k, CommKernel)
        row["participants"] = ([d.name for d in placement.infer_comm_devices(k)]
                               if row["communication"] else [entry.device.name])
        signature = (row["type"], str(layer), row["device"], layout_id)
        signatures["|".join(signature)] += 1
        rows.append(row)
    measured = [row for row in rows if row["measured"]]
    profile["operators"], profile["layouts"] = rows, layouts
    profile["operator_types"] = _aggregate(measured, "type")
    profile["operator_labels"] = _aggregate(measured, "label")
    profile["devices"] = _aggregate(measured, "device")
    profile["layers"] = _aggregate(measured, "layer")
    for layer in profile["layers"]:
        intervals = [(max(e.start_us, result.measurement_start_us), e.end_us)
                     for e, row in zip(entries, rows)
                     if row["measured"] and row["layer"] == layer["layer"]]
        layer["active_union_ms"] = _union_ms(intervals)
        layer["span_ms"] = ((max(r for _, r in intervals) - min(l for l, _ in intervals))
                            / 1000 if intervals else 0)
    profile["communication"] = {
        "by_type": _aggregate([r for r in measured if r["communication"]], "type"),
        "bytes_semantics": "logical_payload_bytes/algorithm transferred_bytes per kernel; "
                           "not actual per-link traffic under contention",
    }
    edges = [[ids[src], ids[dst], attr["mapping"]]
             for src, dst, attr in graph._dag.edges(data=True)]
    profile["graph"] = {"operator_count": len(rows), "edges": edges,
                        "edge_count": len(edges), "signature_counts": dict(signatures),
                        "diff_scope": "type/layer/device/tensor-layout histogram; "
                                      "counts do not identify semantically equivalent operators"}
    predecessors = defaultdict(list)
    for src, dst, mapping in edges:
        predecessors[dst].append(src)
    by_id = {r["id"]: r for r in rows}
    for row in rows:
        pred = predecessors[row['id']]
        row['predecessor_count'] = len(pred)
        row['latest_predecessor_end_ms'] = max((by_id[i]['end_ms'] for i in pred), default=None)
        row['post_dependency_gap_ms'] = (max(0.0, row['start_ms'] - row['latest_predecessor_end_ms'])
                                         if pred else None)
        # Observed gap can include stream/resource/measurement constraints;
        # it is not a removable wait or a proven critical-path delay.
    for device in profile['devices']:
        intervals = [(max(e.start_us, result.measurement_start_us), e.end_us)
                     for e, row in zip(entries, rows)
                     if row['measured'] and row['device'] == device['device']]
        device['active_union_ms'] = _union_ms(intervals)
    footprints = defaultdict(lambda: defaultdict(float))
    for footprint in result.memory_footprints:
        footprints[footprint.memory][footprint.role] += float(footprint.size_bytes)
    profile["hbm"] = []
    for device in devices:
        memory = hardware.find_local_memory(device)
        profile["hbm"].append({
            "device": device.name, "memory": memory.name,
            "capacity_bytes": memory.capacity_gb * 1e9,
            "peak_total_bytes": result.peak_memory.get(memory, UNAVAILABLE),
            "resident_weight_bytes": weight_totals[memory],
            "tagged_kv_state_footprints_bytes": dict(footprints[memory]) or UNAVAILABLE,
            "activation_peak_bytes": UNAVAILABLE, "workspace_peak_bytes": UNAVAILABLE,
            "category_scope": "weights: static deduplicated resident bytes; KV/state: "
                              "tagged footprint, not simultaneous peak decomposition",
        })
    profile["performance"].update(
        simulator_measured_total_ms=result.measured_time_us / 1000,
        measurement_start_ms=result.measurement_start_us / 1000,
        measured_operator_work_ms=sum(r["elapsed_ms"] for r in measured),
        operator_count=len(rows), measured_operator_count=len(measured),
        layer_assignment_coverage=(sum(r["layer"] != UNAVAILABLE for r in measured)
                                   / len(measured) if measured else 0))
    profile["limitations"].extend([
        "Measured operator work covers measurement_start to simulation completion, "
        "including required post-output work; original latency keeps its existing endpoint.",
        "Activation/workspace peaks and exact KV/state index maps are unavailable; "
        "static footprints must not be subtracted from the total to invent them.",
    ])
    return profile


def compare_profiles(baseline, candidate):
    changes = {k: {"baseline": baseline["configuration"].get(k, UNAVAILABLE),
                   "candidate": candidate["configuration"].get(k, UNAVAILABLE)}
               for k in CONFIG_FIELDS if baseline["configuration"].get(k, UNAVAILABLE)
               != candidate["configuration"].get(k, UNAVAILABLE)}
    metrics = {}
    for field in METRICS:
        old, new = baseline["performance"].get(field), candidate["performance"].get(field)
        if isinstance(old, (int, float)) and isinstance(new, (int, float)):
            metrics[field] = {"baseline": old, "candidate": new, "delta": new-old,
                              "change_percent": (new/old-1)*100 if old else UNAVAILABLE}
    old_types = {r["type"]: r for r in baseline.get("operator_types", [])
                 if isinstance(r, dict)}
    new_types = {r["type"]: r for r in candidate.get("operator_types", [])
                 if isinstance(r, dict)}
    types = []
    if isinstance(baseline.get("operator_types"), list) and isinstance(candidate.get("operator_types"), list):
        for name in old_types.keys() | new_types.keys():
            old, new = old_types.get(name, {}), new_types.get(name, {})
            types.append({"type": name, "count_delta": new.get("count", 0)-old.get("count", 0),
                          **{f+"_delta": (new.get(f, 0)-old.get(f, 0)
                                          if isinstance(new.get(f, 0), (int,float))
                                          and isinstance(old.get(f, 0), (int,float)) else UNAVAILABLE)
                             for f in COST_FIELDS}})
    graph_delta = UNAVAILABLE
    if isinstance(baseline.get("graph"), dict) and isinstance(candidate.get("graph"), dict):
        old = Counter(baseline["graph"]["signature_counts"])
        new = Counter(candidate["graph"]["signature_counts"])
        graph_delta = {"added_signatures": dict(new-old), "removed_signatures": dict(old-new),
                       "edge_count_delta": candidate["graph"]["edge_count"]-baseline["graph"]["edge_count"],
                       "note": "Signature changes indicate graph/layout/placement changes, "
                               "not proven per-operator correspondence or mathematical equivalence."}
    known_keys = all(baseline["configuration"].get(k, UNAVAILABLE) != UNAVAILABLE
                     for k in CONFIG_FIELDS)
    old_version = baseline["provenance"].get("evaluation_version", UNAVAILABLE)
    new_version = candidate["provenance"].get("evaluation_version", UNAVAILABLE)
    version_match = (old_version == new_version if UNAVAILABLE not in (old_version, new_version)
                     else UNAVAILABLE)
    missing = {side: [k for k in CONFIG_FIELDS if profile["configuration"].get(k, UNAVAILABLE) == UNAVAILABLE]
               for side, profile in (("baseline", baseline), ("candidate", candidate))}
    return {"configuration_changes": changes, "missing_configuration_fields": missing,
            "fixed_strategy_match": (not changes if known_keys else UNAVAILABLE),
            "performance_comparable": not changes and known_keys
                and baseline["status"] == candidate["status"] == "ok" and version_match is True,
            "evaluation_version_match": version_match,
            "metrics": metrics,
            "operator_type_changes": sorted(types, key=lambda r: abs(r["elapsed_ms_delta"]), reverse=True)
                if types else UNAVAILABLE,
            "graph_changes": graph_delta,
            "hbm_baseline": baseline.get("hbm", UNAVAILABLE),
            "hbm_candidate": candidate.get("hbm", UNAVAILABLE),
            "interpretation": "Descriptive comparison; provenance/equivalence must be "
                              "verified independently before claiming a source optimization gain."}


def _number(value):
    return f"{value:.6g}" if isinstance(value, (int, float)) else str(value)


def render_markdown(profile):
    c, p = profile["configuration"], profile["performance"]
    lines = ["# RoofLang Dense Feedback", "", "## 1. Experiment Configuration", "",
             f"Status: {profile['status']}; detail: {profile['detail_source']}.", "",
             "; ".join(f"{k}={v}" for k, v in c.items()), "",
             ("Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; "
              "logical shard index maps are unavailable." if isinstance(profile["layouts"], dict)
              else "Placement, tensor layouts and logical shard index maps: unavailable."),
             "", "## 2. Performance Summary", "",
             "| Metric | Value |", "|---|---:|"]
    lines.extend(f"| {k} | {_number(v)} |" for k, v in p.items())
    hw = profile["hardware"]
    if isinstance(hw, dict):
        lines += ["", f"Hardware: {len(hw['gpus'])} GPUs; fabric links and directional bandwidths "
                  "are recorded in profile.json.", "",
                  "| GPU | TFLOPS by dtype | HBM capacity GB | Read / Write GB/s |",
                  "|---|---|---:|---|"]
        lines.extend(f"| {r['device']} | {r['tflops_by_dtype']} | {r['hbm_capacity_gb']} | "
                     f"{r['hbm_read_bandwidth_gbs']} / {r['hbm_write_bandwidth_gbs']} |" for r in hw["gpus"])
    lines += ["", "HBM: weight bytes are static; KV/state are tagged footprints. "
              "These are not a decomposition of simultaneous peak usage.", "",
              "| GPU | Peak total GB | Resident weights GB | Tagged KV/state bytes | Activations / Workspace |",
              "|---|---:|---:|---|---|"]
    if isinstance(profile["hbm"], list):
        for item in profile["hbm"]:
            peak = item["peak_total_bytes"]
            lines.append(f"| {item['device']} | {_number(peak/1e9) if isinstance(peak,(int,float)) else peak} | "
                         f"{item['resident_weight_bytes']/1e9:.6g} | "
                         f"{item['tagged_kv_state_footprints_bytes']} | unavailable / unavailable |")
    else:
        lines.append("| unavailable | unavailable | unavailable | unavailable | unavailable |")
    lines += ["", "## 3. Top Bottlenecks", "",
              "Cumulative operator durations/service demand may overlap across GPUs/resources; "
              "do not sum compute + memory + network to obtain latency.", "",
              "### Top-5 individual operators", "",
              "| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |",
              "|---|---|---|---:|---|"]
    ops = profile["operators"] if isinstance(profile["operators"], list) else []
    for row in sorted((r for r in ops if r["measured"]), key=lambda r:r["elapsed_ms"], reverse=True)[:5]:
        lines.append(f"| {row['id']} / {row['type']} | {row['layer']} | {row['device']} | "
                     f"{row['elapsed_ms']:.6g} | {row['compute_service_ms']:.6g} / "
                     f"{row['memory_service_ms']:.6g} / {row['network_service_ms']:.6g} |")
    if not ops:
        lines.append("| unavailable | unavailable | unavailable | unavailable | unavailable |")
    for title, key, field in (("Operator type totals (top 10)", "operator_types", "type"),
                              ("Layer totals (top 5)", "layers", "layer")):
        lines += ["", f"### {title}", "", "| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |",
                  "|---|---:|---:|---|"]
        values = profile[key] if isinstance(profile[key], list) else []
        lines.extend(f"| {r[field]} | {r['count']} | {r['elapsed_ms']:.6g} | "
                     f"{_number(r['compute_service_ms'])} / {_number(r['memory_service_ms'])} / "
                     f"{_number(r['network_service_ms'])} |" for r in values[:10 if field=="type" else 5])
        if not values:
            lines.append("| unavailable | unavailable | unavailable | unavailable |")
    lines += ["", "### Communication", "",
              "| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |",
              "|---|---:|---:|---:|---:|"]
    comm = profile["communication"]
    if isinstance(comm, dict):
        lines.extend(f"| {r['type']} | {r['count']} | {r['elapsed_ms']:.6g} | "
                     f"{r['logical_payload_bytes']/1e9:.6g} | {r['transferred_bytes']/1e9:.6g} |"
                     for r in comm["by_type"][:10])
        lines += ["", comm["bytes_semantics"]+"."]
    else:
        lines.append("| unavailable | unavailable | unavailable | unavailable | unavailable |")
    lines += ["", "## 4. Baseline Comparison", ""]
    comparison = profile.get("comparison")
    if comparison:
        lines += [f"Fixed strategy match: {comparison['fixed_strategy_match']}; "
                  f"evaluation version match: {comparison['evaluation_version_match']}.", "",
                  f"Configuration changes: {comparison['configuration_changes'] or 'none'}.", "",
                  f"Missing configuration metadata: {comparison['missing_configuration_fields']}.", "",
                  "| Metric | Baseline | Candidate | Change % |", "|---|---:|---:|---:|"]
        lines.extend(f"| {k} | {_number(v['baseline'])} | {_number(v['candidate'])} | "
                     f"{_number(v['change_percent'])} |" for k,v in comparison["metrics"].items())
        changes = comparison["operator_type_changes"]
        if isinstance(changes, list):
            lines += ["", "Largest type changes (candidate minus baseline; cumulative work):"]
            lines.extend(f"- {r['type']}: count {r['count_delta']:+d}, elapsed "
                         f"{r['elapsed_ms_delta']:+.6g} ms, network service "
                         f"{_number(r['network_service_ms_delta'])} ms, memory service "
                         f"{_number(r['memory_service_ms_delta'])} ms." for r in changes[:5])
            diff = comparison["graph_changes"]
            if isinstance(diff, dict):
                lines += ["", f"Graph/layout/placement signatures: "
                          f"{sum(diff['added_signatures'].values())} added, "
                          f"{sum(diff['removed_signatures'].values())} removed; "
                          f"edge count delta {diff['edge_count_delta']:+d}. {diff['note']}"]
        else:
            lines += ["", "Operator/graph attribution: unavailable in summary-only records."]
    else:
        lines.append("Baseline: unavailable (single candidate analysis).")
    lines += ["", "## 5. Diagnosis", ""]
    if profile["status"] != "ok":
        lines.append(f"- Experiment did not succeed: {profile['record'].get('error', UNAVAILABLE)}. "
                     "Do not interpret failure/OOM as low latency.")
    if comparison:
        if not comparison["performance_comparable"]:
            lines.append("- Configuration/status/metadata mismatch: differences are descriptive; "
                         "they are not fixed-strategy optimization gains. Establish a matched baseline.")
        latency = comparison["metrics"].get("latency_ms", {})
        overlap = comparison["metrics"].get("tokens_per_s_gpu_overlapped", {})
        if latency.get("delta", 0) > 0 and overlap.get("delta", 0) > 0:
            lines.append("- Evidence: original latency regressed while overlapped throughput improved. "
                         "The analytic overlap projection cannot establish executed acceleration. "
                         "Inspect increased communication and memory service in matched traces.")
    types = profile["operator_types"] if isinstance(profile["operator_types"], list) else []
    for field, title, suggestion in (
        ("compute_service_ms", "compute demand", "inspect the dominant arithmetic path; preserve mathematical work and precision"),
        ("memory_service_ms", "memory demand", "inspect repeated weight/input reads and same-device intermediate traffic"),
        ("network_elapsed_ms", "elapsed network work", "inspect collective payloads, repeated identical collectives and data placement"),
    ):
        if types:
            available = [r for r in types if isinstance(r[field], (int, float))]
            top = max(available, key=lambda r:r[field]) if available else None
            if top and top[field] > 0:
                lines.append(f"- Observed {title} hotspot: {top['type']}, {top[field]:.6g} cumulative ms. "
                             f"Hypothesis for next experiment: {suggestion}; critical-path benefit is unproven.")
    if not types:
        lines.append("- Detailed bottleneck attribution is unavailable. Capture the existing SimulationResult "
                     "with the optional reporting hook before selecting a graph rewrite.")
    lines += ["", "Limitations:"] + [f"- {v}" for v in profile["limitations"]]
    return "\n".join(lines)+"\n"


def write_report(profile, output_dir, baseline=None):
    output_dir = Path(output_dir)
    # Never overwrite a baseline supplied from this destination.
    if baseline and baseline.get("_loaded_from") == str((output_dir / "profile.json").resolve()):
        raise ValueError("Report destination would overwrite the baseline profile")
    output_dir.mkdir(parents=True, exist_ok=True)
    if baseline is not None:
        profile = dict(profile)
        profile["comparison"] = compare_profiles(baseline, profile)
    (output_dir / "profile.json").write_text(
        json.dumps(profile, ensure_ascii=False, default=_json_default, allow_nan=False)+"\n", encoding="utf-8")
    (output_dir / "dense_feedback.md").write_text(render_markdown(profile), encoding="utf-8")
    from rooflang.analysis.dense_feedback_tables import export_diagnostics
    export_diagnostics(profile, output_dir, baseline)
    return output_dir


def load_input(path, case_id=None):
    """Read an existing profile, JSON record, or uniquely selected JSONL row."""
    path = Path(path)
    if path.is_dir():
        path = path / "profile.json"
    content = path.read_text(encoding="utf-8")
    try:
        value = json.loads(content)
        rows = value if isinstance(value, list) else [value]
    except json.JSONDecodeError:
        rows = [json.loads(line) for line in content.splitlines() if line.strip()]
    if case_id:
        rows = [r for r in rows if r.get("case_id", r.get("provenance", {}).get("case_id")) == case_id]
    if len(rows) != 1:
        raise ValueError(f"Expected exactly one record from {path}; found {len(rows)}. Use --case-id.")
    row = rows[0]
    profile = row if row.get("schema_version") == "rooflang-dense-feedback-v0.1" else profile_record(row)
    profile["_loaded_from"] = str(path.resolve())
    return profile


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", required=True, type=Path)
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--case-id")
    parser.add_argument("--baseline-case-id")
    parser.add_argument("--candidate-trace-summary", type=Path,
                        help="Optional existing run_one.py aggregate trace summary (microseconds)")
    parser.add_argument("--baseline-trace-summary", type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args(argv)
    candidate = load_input(args.candidate, args.case_id)
    baseline = load_input(args.baseline, args.baseline_case_id or args.case_id) if args.baseline else None
    if args.candidate_trace_summary:
        candidate = attach_legacy_trace_summary(candidate, args.candidate_trace_summary)
    if args.baseline_trace_summary:
        if baseline is None:
            parser.error("--baseline-trace-summary requires --baseline")
        baseline = attach_legacy_trace_summary(baseline, args.baseline_trace_summary)
    print(write_report(candidate, args.output_dir, baseline))


if __name__ == "__main__":
    main()
