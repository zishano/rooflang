# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=128; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 32.4756 |
| state_ready_ms | 32.4756 |
| tokens_per_s_user | 30.7923 |
| tokens_per_s_gpu | 492.677 |
| tokens_per_s_user_state_ready | 30.7923 |
| tokens_per_s_gpu_state_ready | 492.677 |
| tokens_per_s_user_overlapped | 33.7096 |
| tokens_per_s_gpu_overlapped | 539.353 |
| peak_hbm_gb_overlapped | 203.921 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 203.921 |
| peak_dram_gb | 5.12e-07 |
| simulator_measured_total_ms | 32.4756 |
| measurement_start_ms | 3205.95 |
| measured_operator_work_ms | 227.912 |
| operator_count | 102394 |
| measured_operator_count | 100514 |
| layer_assignment_coverage | 0.999791 |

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
| n0-nvidia-gb300-0 | 203.921 | 194.465 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 197.55 | 188.112 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 197.498 | 188.061 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 197.498 | 188.061 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 197.498 | 188.061 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 197.498 | 188.061 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 197.498 | 188.061 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 197.498 | 188.061 | {'attention_state': 5610405888.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 2224 / StridedGemm | 0 | n0-nvidia-gb300-0 | 0.0618697 | 0.0248034 / 0.0618697 / 0 |
| 101623 / Gather | 92 | n0-nvidia-gb300-0 | 0.041778 | 0 / 0 / 0.041778 |
| 101623 / Gather | 92 | n0-nvidia-gb300-1 | 0.041778 | 0 / 0 / 0.041778 |
| 101623 / Gather | 92 | n0-nvidia-gb300-2 | 0.041778 | 0 / 0 / 0.041778 |
| 101623 / Gather | 92 | n0-nvidia-gb300-3 | 0.041778 | 0 / 0 / 0.041778 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 83937 | 185.581 | 2.15042 / 185.581 / 0 |
| Gemm | 5486 | 7.37657 | 2.482 / 7.37657 / 0.187579 |
| Broadcast | 2240 | 5.37787 | 0 / 0 / 5.37787 |
| AllToAll | 192 | 4.8988 | 0 / 0 / 4.8988 |
| BatchedOutputReduce | 1480 | 4.49757 | 0.00380214 / 0 / 4.49757 |
| KimiK3DeltaAttn | 552 | 3.93816 | 0.0410251 / 3.93816 / 0 |
| KimiK3DeltaAttnStateStore | 552 | 3.79847 | 0 / 3.79847 / 0 |
| AllGather | 192 | 2.83441 | 0 / 0 / 2.83441 |
| Gather | 568 | 2.5967 | 0 / 0 / 2.5967 |
| Scatter | 552 | 2.24021 | 0 / 0 / 2.24021 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 1101 | 3.01999 | 0.0780317 / 2.20258 / 0.820075 |
| 87 | 1085 | 2.66145 | 0.0780317 / 2.20258 / 0.46154 |
| 91 | 1085 | 2.66145 | 0.0780317 / 2.20258 / 0.46154 |
| 75 | 1085 | 2.66099 | 0.0780214 / 2.20212 / 0.46154 |
| 79 | 1085 | 2.66099 | 0.0780214 / 2.20212 / 0.46154 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 2240 | 5.37787 | 2.82408 | 2.82408 |
| AllToAll | 192 | 4.8988 | 4.84128 | 4.23612 |
| BatchedOutputReduce | 1480 | 4.49757 | 2.71581 | 2.71581 |
| AllGather | 192 | 2.83441 | 2.71791 | 2.37817 |
| Gather | 568 | 2.5967 | 2.08667 | 1.82583 |
| Scatter | 552 | 2.24021 | 1.73644 | 1.51939 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 2.482 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 185.581 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 5.37787 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
