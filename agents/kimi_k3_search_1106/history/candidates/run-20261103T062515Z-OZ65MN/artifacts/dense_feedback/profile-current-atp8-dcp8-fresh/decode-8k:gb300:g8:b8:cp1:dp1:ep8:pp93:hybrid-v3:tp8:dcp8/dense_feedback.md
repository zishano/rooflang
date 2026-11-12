# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=8; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 6.95407 |
| state_ready_ms | 6.95407 |
| tokens_per_s_user | 143.801 |
| tokens_per_s_gpu | 143.801 |
| tokens_per_s_user_state_ready | 143.801 |
| tokens_per_s_gpu_state_ready | 143.801 |
| tokens_per_s_user_overlapped | 156.896 |
| tokens_per_s_gpu_overlapped | 156.896 |
| peak_hbm_gb_overlapped | 198.62 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 198.62 |
| peak_dram_gb | 3.2e-08 |
| simulator_measured_total_ms | 6.95407 |
| measurement_start_ms | 200.372 |
| measured_operator_work_ms | 39.7767 |
| operator_count | 182918 |
| measured_operator_count | 180878 |
| layer_assignment_coverage | 0.999707 |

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
| n0-nvidia-gb300-0 | 193.538 | 192.946 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 186.464 | 185.873 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 186.464 | 185.873 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 186.464 | 185.873 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 186.464 | 185.873 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 186.464 | 185.873 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 191.191 | 190.6 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 198.62 | 198.029 | {'attention_state': 350650368.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 2224 / StridedGemm | 0 | n0-nvidia-gb300-0 | 0.0606409 | 0.00155021 / 0.0606409 / 0 |
| 182132 / Gemm | unavailable | n0-nvidia-gb300-0 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 182133 / Gemm | unavailable | n0-nvidia-gb300-1 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 182134 / Gemm | unavailable | n0-nvidia-gb300-2 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 182135 / Gemm | unavailable | n0-nvidia-gb300-3 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| StridedGemm | 82525 | 18.3141 | 0.0620556 / 18.3141 / 0.0117237 |
| Gemm | 87366 | 15.3553 | 0.187539 / 15.3553 / 0.0117237 |
| Broadcast | 1504 | 1.60633 | 0 / 0 / 1.60633 |
| BatchedOutputReduce | 744 | 0.838809 | 0.000119459 / 0 / 0.838809 |
| Gather | 568 | 0.694794 | 0 / 0 / 0.694794 |
| Scatter | 552 | 0.657513 | 0 / 0 / 0.657513 |
| AllToAll | 192 | 0.486175 | 0 / 0 / 0.486175 |
| CostOp | 1797 | 0.384703 | 0.0674049 / 0.384703 / 0 |
| AllGather | 192 | 0.357151 | 0 / 0 / 0.357151 |
| Embedding | 8 | 0.293616 | 0 / 0.293616 / 0 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| unavailable | 53 | 0.642465 | 0.0075197 / 0.588164 / 0.0543008 |
| 85 | 1959 | 0.42421 | 0.00282336 / 0.37636 / 0.0472818 |
| 86 | 1959 | 0.42421 | 0.00282336 / 0.37636 / 0.0472818 |
| 88 | 1959 | 0.42421 | 0.00282336 / 0.37636 / 0.0472818 |
| 89 | 1959 | 0.42421 | 0.00282336 / 0.37636 / 0.0472818 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 1504 | 1.60633 | 0.0920947 | 0.0920947 |
| BatchedOutputReduce | 744 | 0.838809 | 0.0853279 | 0.0853279 |
| Gather | 568 | 0.694794 | 0.130417 | 0.114115 |
| Scatter | 552 | 0.657513 | 0.108528 | 0.0949617 |
| AllToAll | 192 | 0.486175 | 0.30258 | 0.264757 |
| AllGather | 192 | 0.357151 | 0.169869 | 0.148636 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 0.187539 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: StridedGemm, 18.3141 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 1.60633 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
