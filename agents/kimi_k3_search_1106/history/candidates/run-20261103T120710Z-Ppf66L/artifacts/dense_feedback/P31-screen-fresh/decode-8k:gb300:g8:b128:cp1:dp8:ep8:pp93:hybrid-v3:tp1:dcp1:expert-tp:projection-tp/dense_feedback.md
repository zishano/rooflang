# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=128; parallel_family=hybrid; cp=1; dp=8; ep=8; pp=1; pp_partition=[93]; attn_tp=1; attn_dp=8; dcp=1; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 32.7205 |
| state_ready_ms | 32.7205 |
| tokens_per_s_user | 30.5619 |
| tokens_per_s_gpu | 488.99 |
| tokens_per_s_user_state_ready | 30.5619 |
| tokens_per_s_gpu_state_ready | 488.99 |
| tokens_per_s_user_overlapped | 32.8752 |
| tokens_per_s_gpu_overlapped | 526.003 |
| peak_hbm_gb_overlapped | 231.082 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 231.082 |
| peak_dram_gb | 5.12e-07 |
| simulator_measured_total_ms | 32.7205 |
| measurement_start_ms | 3205.95 |
| measured_operator_work_ms | 256.116 |
| operator_count | 687152 |
| measured_operator_count | 685112 |
| layer_assignment_coverage | 0.999969 |

Hardware: 8 GPUs; fabric links and directional bandwidths are recorded in profile.json.

| GPU | TFLOPS by dtype | HBM capacity GB | Read / Write GB/s |
|---|---|---:|---|
| n0-nvidia-gb300-0 | {'fp4': 15000.0, 'fp8': 5000.0, 'bf16': 2500.0, 'fp16': 2500.0, 'fp32': 1250.0} | 288.0 | 8000.0 / 8000.0 |
| n0-nvidia-gb300-1 | {'fp4': 15000.0, 'fp8': 5000.0, 'bf16': 2500.0, 'fp16': 2500.0, 'fp32': 1250.0} | 288.0 | 8000.0 / 8000.0 |
| n0-nvidia-gb300-2 | {'fp4': 15000.0, 'fp8': 5000.0, 'bf16': 2500.0, 'fp16': 2500.0, 'fp32': 1250.0} | 288.0 | 8000.0 / 8000.0 |
| n0-nvidia-gb300-3 | {'fp4': 15000.0, 'fp8': 5000.0, 'bf16': 2500.0, 'fp16': 2500.0, 'fp32': 1250.0} | 288.0 | 8000.0 / 8000.0 |
| n0-nvidia-gb300-4 | {'fp4': 15000.0, 'fp8': 5000.0, 'bf16': 2500.0, 'fp16': 2500.0, 'fp32': 1250.0} | 288.0 | 8000.0 / 8000.0 |
| n0-nvidia-gb300-5 | {'fp4': 15000.0, 'fp8': 5000.0, 'bf16': 2500.0, 'fp16': 2500.0, 'fp32': 1250.0} | 288.0 | 8000.0 / 8000.0 |
| n0-nvidia-gb300-6 | {'fp4': 15000.0, 'fp8': 5000.0, 'bf16': 2500.0, 'fp16': 2500.0, 'fp32': 1250.0} | 288.0 | 8000.0 / 8000.0 |
| n0-nvidia-gb300-7 | {'fp4': 15000.0, 'fp8': 5000.0, 'bf16': 2500.0, 'fp16': 2500.0, 'fp32': 1250.0} | 288.0 | 8000.0 / 8000.0 |

HBM: weight bytes are static; KV/state are tagged footprints. These are not a decomposition of simultaneous peak usage.

| GPU | Peak total GB | Resident weights GB | Tagged KV/state bytes | Activations / Workspace |
|---|---:|---:|---|---|
| n0-nvidia-gb300-0 | 231.082 | 221.637 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 229.51 | 220.083 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 229.51 | 220.083 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 229.51 | 220.083 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 229.51 | 220.083 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 229.51 | 220.083 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 229.51 | 220.083 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 229.51 | 220.083 | {'attention_state': 5610405888.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 686381 / Gather | 92 | n0-nvidia-gb300-0 | 0.041778 | 0 / 0 / 0.041778 |
| 686381 / Gather | 92 | n0-nvidia-gb300-1 | 0.041778 | 0 / 0 / 0.041778 |
| 686381 / Gather | 92 | n0-nvidia-gb300-2 | 0.041778 | 0 / 0 / 0.041778 |
| 686381 / Gather | 92 | n0-nvidia-gb300-3 | 0.041778 | 0 / 0 / 0.041778 |
| 686381 / Gather | 92 | n0-nvidia-gb300-4 | 0.041778 | 0 / 0 / 0.041778 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 661160 | 186.036 | 1.90644 / 186.036 / 0 |
| Gemm | 7356 | 38.6837 | 2.72403 / 38.6837 / 0 |
| Broadcast | 2232 | 4.89073 | 0 / 0 / 4.89073 |
| BatchedOutputReduce | 1480 | 4.49757 | 0.00380214 / 0 / 4.49757 |
| KimiK3DeltaAttn | 552 | 3.9634 | 0.0410251 / 3.9634 / 0 |
| Gather | 1496 | 3.82034 | 0 / 0 / 3.82034 |
| KimiK3DeltaAttnStateStore | 552 | 3.79847 | 0 / 3.79847 / 0 |
| Scatter | 1672 | 3.72925 | 0 / 0 / 3.72925 |
| ExpertPartialReduce | 736 | 1.48631 | 0.000945396 / 0 / 1.48631 |
| TokenDispatch | 736 | 1.47718 | 0.000101292 / 1.47718 / 0 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 7435 | 2.94918 | 0.078008 / 2.38745 / 0.561733 |
| 85 | 7453 | 2.82869 | 0.0452465 / 2.63655 / 0.192139 |
| 86 | 7453 | 2.82869 | 0.0452465 / 2.63655 / 0.192139 |
| 88 | 7453 | 2.82869 | 0.0452465 / 2.63655 / 0.192139 |
| 89 | 7453 | 2.82869 | 0.0452465 / 2.63655 / 0.192139 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 2232 | 4.89073 | 2.39285 | 2.39285 |
| BatchedOutputReduce | 1480 | 4.49757 | 2.71581 | 2.71581 |
| Gather | 1496 | 3.82034 | 2.39075 | 2.09191 |
| Scatter | 1672 | 3.72925 | 2.11603 | 1.85152 |
| ExpertPartialReduce | 736 | 1.48631 | 0.675283 | 0.675283 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 2.72403 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 186.036 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 4.89073 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
