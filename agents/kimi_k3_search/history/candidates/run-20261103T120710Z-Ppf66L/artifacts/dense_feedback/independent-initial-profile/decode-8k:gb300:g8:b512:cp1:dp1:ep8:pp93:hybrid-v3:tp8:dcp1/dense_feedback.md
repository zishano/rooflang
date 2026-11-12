# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: oom; detail: summary_record_only.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=512; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=1; precision=model_defined

Placement, tensor layouts and logical shard index maps: unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | unavailable |
| state_ready_ms | unavailable |
| tokens_per_s_user | unavailable |
| tokens_per_s_gpu | unavailable |
| tokens_per_s_user_state_ready | unavailable |
| tokens_per_s_gpu_state_ready | unavailable |
| tokens_per_s_user_overlapped | unavailable |
| tokens_per_s_gpu_overlapped | unavailable |
| peak_hbm_gb_overlapped | unavailable |
| memory_feasible_overlapped | unavailable |
| peak_hbm_gb | unavailable |
| peak_dram_gb | unavailable |

HBM: weight bytes are static; KV/state are tagged footprints. These are not a decomposition of simultaneous peak usage.

| GPU | Peak total GB | Resident weights GB | Tagged KV/state bytes | Activations / Workspace |
|---|---:|---:|---|---|
| unavailable | unavailable | unavailable | unavailable | unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| unavailable | unavailable | unavailable | unavailable | unavailable |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| unavailable | unavailable | unavailable | unavailable |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| unavailable | unavailable | unavailable | unavailable |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| unavailable | unavailable | unavailable | unavailable | unavailable |

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Experiment did not succeed: OOM on 'n0-hbm3e-0': 288.01 GB used, 288.00 GB capacity. Do not interpret failure/OOM as low latency.
- Detailed bottleneck attribution is unavailable. Capture the existing SimulationResult with the optional reporting hook before selecting a graph rewrite.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- This record has no operator trace/placement; rerun with the reporting hook or supply a previously generated profile for detailed attribution.
