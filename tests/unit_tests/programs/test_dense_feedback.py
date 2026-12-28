"""Feedback must observe costs, preserve results, and reject misleading comparisons."""
import json

import pytest

from rooflang.analysis.dense_feedback import (
    attach_legacy_trace_summary, compare_profiles, load_input, profile_record, profile_simulation,
    render_markdown, write_report,
)
from rooflang.language.graph import ComputeGraph, FabricEdge, HardwareGraph
from rooflang.language.hardware.component import Compute, Memory
from rooflang.language.kernels.kernel import Kernel
from rooflang.language.placement import Placement
from rooflang.language.tensor import Tensor
from rooflang.runtime.simulator import Simulator


class Work(Kernel):
    @property
    def flops(self):
        return 2e6


def record():
    return dict(model="fixture", precision="bf16", hardware="fixture", n_gpus=1,
                stage="decode", workload="decode-8k", seq_prefill=8192,
                batch_size=8, parallel_family="legacy", cp=1, dp=1, ep=1,
                pp=1, pp_partition=[1], status="ok", case_id="fixture:b8",
                latency_ms=2.0, tokens_per_s_gpu=4000,
                evaluation_version="test-v1")


def simulation(with_control=False):
    hw = HardwareGraph()
    gpu = Compute("gpu0", {"bf16": 1}, kind="gpu")
    memory = Memory("hbm0", capacity_gb=80, kind="hbm")
    hw.add_node(gpu)
    hw.add_node(memory)
    hw.add_edge(FabricEdge("hbm", gpu, memory, 1000, 1000, False))
    graph = ComputeGraph()
    first = Work(inputs={"x": Tensor("bf16", (128,))},
                 outputs={"y": Tensor("bf16", (128,))},
                 weights={"w": Tensor("bf16", (128,), weight_id="shared")})
    second = Work(inputs={"x": Tensor("bf16", (128,))},
                  outputs={"y": Tensor("bf16", (128,))},
                  weights={"w": Tensor("bf16", (128,), weight_id="shared")})
    first.layer_id = second.layer_id = 0
    graph.add_kernel(first)
    graph.add_kernel(second)
    graph.add_data_edge(first, second, {"y": "x"})
    placement = Placement(hw, graph)
    placement.set_kernel_device(first, gpu)
    placement.set_kernel_device(second, gpu)
    if with_control:
        from rooflang.programs.models.kimi_k3.dcp import KeepAlive
        control = KeepAlive('test_lifetime', {}, {})
        graph.add_kernel(control)
        graph.add_control_edge(second, control)
        placement.set_kernel_device(control, gpu)
    placement.record_memory_footprint(memory, 128, "kv_cache")
    result = Simulator(graph, placement, hw).run()
    return result, graph, placement, hw


def test_tensorless_control_and_diagnostic_exports(tmp_path):
    import csv
    result, graph, placement, hw = simulation(with_control=True)
    before = [(e.start_us, e.end_us) for e in result.trace]
    profile = profile_simulation(record(), result, graph, placement, hw)
    control = next(r for r in profile['operators'] if r['type'] == 'KeepAlive')
    assert not control['communication']
    assert control['participants'] == ['gpu0']
    assert control['predecessor_count'] == 1
    assert before == [(e.start_us, e.end_us) for e in result.trace]
    write_report(profile, tmp_path, baseline=profile)
    rows = list(csv.DictReader((tmp_path/'operators.csv').open(encoding='utf-8-sig')))
    assert len(rows) == len(result.trace)
    assert any(r['type'] == 'KeepAlive' for r in rows)
    diffs = list(csv.DictReader((tmp_path/'operator_group_comparison.csv').open(encoding='utf-8-sig')))
    assert all(float(r['delta_elapsed_ms']) == 0 for r in diffs)
    assert (tmp_path/'operator_diagnosis.md').exists()


def test_observer_preserves_objects_and_reports_real_costs(tmp_path):
    result, graph, placement, hw = simulation()
    before = [(e.kernel, e.start_us, e.end_us) for e in result.trace]
    peaks = dict(result.peak_memory)
    profile = profile_simulation(record(), result, graph, placement, hw)
    assert [(e.kernel, e.start_us, e.end_us) for e in result.trace] == before
    assert result.peak_memory == peaks
    assert len(graph.kernels) == 2
    assert profile["operator_types"][0]["count"] == 2
    assert len(profile["graph"]["edges"]) == 1
    assert profile["hbm"][0]["resident_weight_bytes"] == 256  # shared ID
    assert profile["hbm"][0]["peak_total_bytes"] == next(
        value for memory, value in peaks.items() if memory.name == "hbm0")
    assert profile["hbm"][0]["activation_peak_bytes"] == "unavailable"
    assert profile["hbm"][0]["tagged_kv_state_footprints_bytes"] == {"kv_cache": 128}
    assert profile["performance"]["layer_assignment_coverage"] == 1
    assert profile["layers"][0]["span_ms"] == pytest.approx(result.total_time_us/1000)
    write_report(profile, tmp_path)
    saved = load_input(tmp_path)
    assert saved["performance"] == profile["performance"]
    assert "Top-5 individual operators" in (tmp_path / "dense_feedback.md").read_text()


def test_resource_service_times_are_not_added_as_latency():
    result, graph, placement, hw = simulation()
    profile = profile_simulation(record(), result, graph, placement, hw)
    row = profile["operators"][0]
    assert row["elapsed_ms"] < row["compute_service_ms"] + row["memory_service_ms"]
    assert profile["performance"]["latency_ms"] == 2.0  # preserve evaluator metric


def test_original_regression_not_hidden_by_overlap_gain():
    old, new = record(), record()
    old["tokens_per_s_gpu_overlapped"] = 100
    new.update(latency_ms=2.2, tokens_per_s_gpu_overlapped=120)
    profile = profile_record(new)
    profile["comparison"] = compare_profiles(profile_record(old), profile)
    assert profile["comparison"]["fixed_strategy_match"]
    assert profile["comparison"]["metrics"]["latency_ms"]["change_percent"] == pytest.approx(10)
    assert "original latency regressed" in render_markdown(profile)


@pytest.mark.parametrize("field,value", [("cp", 2), ("dp", 2), ("batch_size", 16),
                                         ("pp_partition", [2]), ("precision", "fp8")])
def test_changed_strategy_is_descriptive_only(field, value):
    old, new = record(), record()
    new[field] = value
    compared = compare_profiles(profile_record(old), profile_record(new))
    assert not compared["fixed_strategy_match"]
    assert not compared["performance_comparable"]
    assert field in compared["configuration_changes"]


def test_missing_metadata_and_oom_are_not_gains():
    old, new = record(), record()
    del old["model"]
    assert not compare_profiles(profile_record(old), profile_record(new))["performance_comparable"]
    new.update(status="oom", error="capacity exceeded")
    p = profile_record(new)
    assert p["operators"] == "unavailable"
    assert "capacity exceeded" in render_markdown(p)
    assert not compare_profiles(profile_record(record()), p)["performance_comparable"]


def test_jsonl_requires_unique_selection(tmp_path):
    path = tmp_path / "raw_results.jsonl"
    one, two = record(), {**record(), "case_id": "fixture:b16", "batch_size": 16}
    path.write_text(json.dumps(one)+"\n"+json.dumps(two)+"\n")
    with pytest.raises(ValueError, match="exactly one"):
        load_input(path)
    assert load_input(path, "fixture:b16")["configuration"]["batch_size"] == 16


def test_refuses_overwriting_baseline(tmp_path):
    write_report(profile_record(record()), tmp_path)
    baseline = load_input(tmp_path)
    before = (tmp_path / "profile.json").read_bytes()
    with pytest.raises(ValueError, match="overwrite"):
        write_report(profile_record(record()), tmp_path, baseline)
    assert (tmp_path / "profile.json").read_bytes() == before


def test_existing_aggregate_summary_preserves_missing_detail(tmp_path):
    source = tmp_path / "trace_summary.json"
    source.write_text(json.dumps({"stats": {"AllGather": {
        "count": 4, "elapsed": 2000, "ct": 0, "mt": 500,
        "local": 500, "network": 1500}}}))
    profile = attach_legacy_trace_summary(profile_record(record()), source)
    row = profile["operator_types"][0]
    assert row["elapsed_ms"] == 2
    assert row["network_elapsed_ms"] == 1.5
    assert row["network_service_ms"] == "unavailable"
    assert profile["operators"] == "unavailable"
    assert profile["layers"] == "unavailable"
    assert profile["performance"]["latency_ms"] == 2
    profile["comparison"] = compare_profiles(profile, profile)
    write_report(profile, tmp_path / "output")
    assert "AllGather" in render_markdown(profile)


def test_live_tuple_partition_matches_saved_json_baseline(tmp_path):
    value = {**record(), "pp_partition": (1,)}
    write_report(profile_record(value), tmp_path)
    baseline = load_input(tmp_path)
    assert compare_profiles(baseline, profile_record(value))["fixed_strategy_match"]
