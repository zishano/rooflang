# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=8; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 6.83986 |
| state_ready_ms | 6.83986 |
| tokens_per_s_user | 146.202 |
| tokens_per_s_gpu | 146.202 |
| tokens_per_s_user_state_ready | 146.202 |
| tokens_per_s_gpu_state_ready | 146.202 |
| tokens_per_s_user_overlapped | 159.759 |
| tokens_per_s_gpu_overlapped | 159.759 |
| peak_hbm_gb_overlapped | 198.619 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 198.619 |
| peak_dram_gb | 3.2e-08 |
| simulator_measured_total_ms | 6.83986 |
| measurement_start_ms | 200.372 |
| measured_operator_work_ms | 39.6293 |
| operator_count | 99634 |
| measured_operator_count | 97594 |
| layer_assignment_coverage | 0.999785 |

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
| n0-nvidia-gb300-0 | 193.537 | 192.946 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 186.463 | 185.873 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 186.463 | 185.873 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 186.463 | 185.873 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 186.463 | 185.873 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 186.463 | 185.873 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 191.19 | 190.6 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 198.619 | 198.029 | {'attention_state': 350650368.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 2224 / StridedGemm | 0 | n0-nvidia-gb300-0 | 0.0606409 | 0.00155021 / 0.0606409 / 0 |
| 98848 / Gemm | unavailable | n0-nvidia-gb300-0 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 98849 / Gemm | unavailable | n0-nvidia-gb300-1 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 98850 / Gemm | unavailable | n0-nvidia-gb300-2 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 98851 / Gemm | unavailable | n0-nvidia-gb300-3 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 83937 | 26.716 | 0.134401 / 26.716 / 0.0117237 |
| Gemm | 4842 | 6.13295 | 0.155125 / 6.13295 / 0.0117237 |
| Broadcast | 1504 | 1.60633 | 0 / 0 / 1.60633 |
| StridedGemm | 93 | 1.07476 | 0.0274811 / 1.07476 / 0.0117237 |
| BatchedOutputReduce | 744 | 0.838809 | 0.000119459 / 0 / 0.838809 |
| Gather | 568 | 0.694794 | 0 / 0 / 0.694794 |
| Scatter | 552 | 0.657513 | 0 / 0 / 0.657513 |
| AllToAll | 192 | 0.486175 | 0 / 0 / 0.486175 |
| AllGather | 192 | 0.357151 | 0 / 0 / 0.357151 |
| Embedding | 8 | 0.293616 | 0 / 0.293616 / 0 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| unavailable | 21 | 0.588164 | 0.0075197 / 0.588164 / 8.33333e-08 |
| 92 | 1070 | 0.453053 | 0.00487571 / 0.351612 / 0.100971 |
| 85 | 1060 | 0.423843 | 0.00282336 / 0.376091 / 0.0472818 |
| 86 | 1060 | 0.423843 | 0.00282336 / 0.376091 / 0.0472818 |
| 88 | 1060 | 0.423843 | 0.00282336 / 0.376091 / 0.0472818 |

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

Fixed strategy match: True; evaluation version match: True.

Configuration changes: none.

Missing configuration metadata: {'baseline': [], 'candidate': []}.

| Metric | Baseline | Candidate | Change % |
|---|---:|---:|---:|
| latency_ms | 8.27921 | 6.83986 | -17.3852 |
| state_ready_ms | 8.27921 | 6.83986 | -17.3852 |
| tokens_per_s_user | 120.784 | 146.202 | 21.0437 |
| tokens_per_s_gpu | 120.784 | 146.202 | 21.0437 |
| tokens_per_s_user_state_ready | 120.784 | 146.202 | 21.0437 |
| tokens_per_s_gpu_state_ready | 120.784 | 146.202 | 21.0437 |
| tokens_per_s_user_overlapped | 132.519 | 159.759 | 20.555 |
| tokens_per_s_gpu_overlapped | 132.519 | 159.759 | 20.555 |
| peak_hbm_gb_overlapped | 214.531 | 198.619 | -7.41737 |
| memory_feasible_overlapped | 1 | 1 | 0 |
| peak_hbm_gb | 214.531 | 198.619 | -7.41737 |
| peak_dram_gb | 3.2e-08 | 3.2e-08 | 0 |

Largest type changes (candidate minus baseline; cumulative work):
- CostOp: count +82140, elapsed +26.3313 ms, network service 0.0117237 ms, memory service 26.3313 ms.
- StridedGemm: count -82432, elapsed -17.2406 ms, network service 0.0117237 ms, memory service -17.2406 ms.
- Gemm: count -82517, elapsed -9.22352 ms, network service 0.0117237 ms, memory service -9.22352 ms.
- TokenDispatch: count +0, elapsed +0.0820656 ms, network service 0 ms, memory service -0.000659456 ms.
- Gather: count +16, elapsed +0.037281 ms, network service 0.037281 ms, memory service 0 ms.

Graph/layout/placement signatures: 83324 added, 166562 removed; edge count delta -83444. Signature changes indicate graph/layout/placement changes, not proven per-operator correspondence or mathematical equivalence.

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 0.155125 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 26.716 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 1.60633 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
