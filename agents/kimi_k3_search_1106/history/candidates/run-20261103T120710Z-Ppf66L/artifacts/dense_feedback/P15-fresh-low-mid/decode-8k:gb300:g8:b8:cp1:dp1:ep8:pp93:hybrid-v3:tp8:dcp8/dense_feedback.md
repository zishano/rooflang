# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=8; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 6.47408 |
| state_ready_ms | 6.47408 |
| tokens_per_s_user | 154.462 |
| tokens_per_s_gpu | 154.462 |
| tokens_per_s_user_state_ready | 154.462 |
| tokens_per_s_gpu_state_ready | 154.462 |
| tokens_per_s_user_overlapped | 175.863 |
| tokens_per_s_gpu_overlapped | 175.863 |
| peak_hbm_gb_overlapped | 195.056 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 195.056 |
| peak_dram_gb | 3.2e-08 |
| simulator_measured_total_ms | 6.47408 |
| measurement_start_ms | 200.372 |
| measured_operator_work_ms | 41.2279 |
| operator_count | 102394 |
| measured_operator_count | 100513 |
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
| n0-nvidia-gb300-0 | 195.056 | 194.465 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 188.702 | 188.112 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 188.65 | 188.061 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 188.65 | 188.061 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 188.65 | 188.061 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 188.65 | 188.061 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 188.65 | 188.061 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 188.65 | 188.061 | {'attention_state': 350650368.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 2224 / StridedGemm | 0 | n0-nvidia-gb300-0 | 0.0606409 | 0.00155021 / 0.0606409 / 0 |
| 101608 / Gemm | unavailable | n0-nvidia-gb300-0 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 101609 / Gemm | unavailable | n0-nvidia-gb300-1 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 101610 / Gemm | unavailable | n0-nvidia-gb300-2 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 101611 / Gemm | unavailable | n0-nvidia-gb300-3 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 83937 | 26.7173 | 0.134401 / 26.7173 / 0 |
| Gemm | 5486 | 6.14218 | 0.155125 / 6.14218 / 0.0117237 |
| Broadcast | 2240 | 2.43612 | 0 / 0 / 2.43612 |
| BatchedOutputReduce | 1480 | 1.6686 | 0.000237634 / 0 / 1.6686 |
| StridedGemm | 737 | 1.08531 | 0.0274811 / 1.08531 / 0 |
| Gather | 568 | 0.694794 | 0 / 0 / 0.694794 |
| Scatter | 552 | 0.657513 | 0 / 0 / 0.657513 |
| AllToAll | 192 | 0.486175 | 0 / 0 / 0.486175 |
| AllGather | 192 | 0.357151 | 0 / 0 / 0.357151 |
| Embedding | 8 | 0.293616 | 0 / 0.293616 / 0 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| unavailable | 21 | 0.588164 | 0.0075197 / 0.588164 / 8.33333e-08 |
| 92 | 1101 | 0.470429 | 0.00487699 / 0.351841 / 0.118755 |
| 85 | 1092 | 0.44122 | 0.00282465 / 0.376321 / 0.0650658 |
| 86 | 1092 | 0.44122 | 0.00282465 / 0.376321 / 0.0650658 |
| 88 | 1092 | 0.44122 | 0.00282465 / 0.376321 / 0.0650658 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 2240 | 2.43612 | 0.176505 | 0.176505 |
| BatchedOutputReduce | 1480 | 1.6686 | 0.169738 | 0.169738 |
| Gather | 568 | 0.694794 | 0.130417 | 0.114115 |
| Scatter | 552 | 0.657513 | 0.108528 | 0.0949617 |
| AllToAll | 192 | 0.486175 | 0.30258 | 0.264757 |
| AllGather | 192 | 0.357151 | 0.169869 | 0.148636 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 0.155125 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 26.7173 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 2.43612 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
