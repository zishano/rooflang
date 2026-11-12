# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-16k; seq_prefill=16384; batch_size=256; parallel_family=hybrid; cp=1; dp=1; ep=4; pp=2; pp_partition=[49, 44]; attn_tp=4; attn_dp=1; dcp=4; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 63.285 |
| state_ready_ms | 63.285 |
| tokens_per_s_user | 15.8015 |
| tokens_per_s_gpu | 505.649 |
| tokens_per_s_user_state_ready | 15.8015 |
| tokens_per_s_gpu_state_ready | 505.649 |
| tokens_per_s_user_overlapped | 16.8345 |
| tokens_per_s_gpu_overlapped | 1077.4 |
| peak_hbm_gb_overlapped | 236.845 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 221.45 |
| peak_dram_gb | 1.024e-06 |
| simulator_measured_total_ms | 63.285 |
| measurement_start_ms | 8482.68 |
| measured_operator_work_ms | 248.192 |
| operator_count | 344548 |
| measured_operator_count | 343528 |
| layer_assignment_coverage | 0.999962 |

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
| n0-nvidia-gb300-0 | 221.45 | 197.85 | {'attention_state': 15395192832.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 220.594 | 197.012 | {'attention_state': 15395192832.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 220.594 | 197.012 | {'attention_state': 15395192832.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 220.594 | 197.012 | {'attention_state': 15395192832.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 202.523 | 181.1 | {'attention_state': 14294188032.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 201.724 | 180.318 | {'attention_state': 14294188032.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 201.724 | 180.318 | {'attention_state': 14294188032.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 201.724 | 180.318 | {'attention_state': 14294188032.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 8633 / CostOp | 3 | n0-nvidia-gb300-0 | 0.0853402 | 0.0442114 / 0.0853402 / 0 |
| 8634 / CostOp | 3 | n0-nvidia-gb300-1 | 0.0853402 | 0.0442114 / 0.0853402 / 0 |
| 8635 / CostOp | 3 | n0-nvidia-gb300-2 | 0.0853402 | 0.0442114 / 0.0853402 / 0 |
| 8636 / CostOp | 3 | n0-nvidia-gb300-3 | 0.0853402 | 0.0442114 / 0.0853402 / 0 |
| 23542 / CostOp | 7 | n0-nvidia-gb300-0 | 0.0853402 | 0.0442114 / 0.0853402 / 0 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 330469 | 193.086 | 5.93673 / 193.086 / 0 |
| Gemm | 3541 | 8.61412 | 5.44805 / 8.61412 / 0 |
| KimiK3DeltaAttn | 276 | 7.87271 | 0.0820503 / 7.87271 / 0 |
| KimiK3DeltaAttnStateStore | 276 | 7.59693 | 0 / 7.59693 / 0 |
| Broadcast | 1860 | 6.13965 | 0 / 0 / 6.13965 |
| BatchedOutputReduce | 1112 | 5.64651 | 0.00244863 / 0 / 5.64651 |
| AllToAll | 96 | 4.1304 | 0 / 0 / 4.1304 |
| Gather | 652 | 2.95362 | 0 / 0 / 2.95362 |
| Scatter | 644 | 2.65377 | 0 / 0 / 2.65377 |
| AllGather | 96 | 2.36092 | 0 / 0 / 2.36092 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 3739 | 3.25253 | 0.24439 / 2.51645 / 0.736077 |
| 87 | 3731 | 2.9486 | 0.24439 / 2.51645 / 0.432145 |
| 91 | 3731 | 2.9486 | 0.24439 / 2.51645 / 0.432145 |
| 75 | 3731 | 2.94768 | 0.244369 / 2.51554 / 0.432145 |
| 79 | 3731 | 2.94768 | 0.244369 / 2.51554 / 0.432145 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 1860 | 6.13965 | 3.85169 | 3.85169 |
| BatchedOutputReduce | 1112 | 5.64651 | 4.08106 | 4.08106 |
| AllToAll | 96 | 4.1304 | 4.84128 | 3.63096 |
| Gather | 652 | 2.95362 | 2.76195 | 2.07146 |
| Scatter | 644 | 2.65377 | 2.41172 | 1.80879 |
| AllGather | 96 | 2.36092 | 2.71791 | 2.03843 |
| ExpertPartialReduce | 368 | 1.11831 | 0.675283 | 0.675283 |
| Send | 4 | 0.0529335 | 0.0440402 | 0.0440402 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: CostOp, 5.93673 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 193.086 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 6.13965 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
