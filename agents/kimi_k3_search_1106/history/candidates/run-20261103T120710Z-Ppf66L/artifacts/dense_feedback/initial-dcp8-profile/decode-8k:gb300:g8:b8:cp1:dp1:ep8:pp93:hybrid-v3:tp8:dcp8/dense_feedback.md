# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=8; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 8.27921 |
| state_ready_ms | 8.27921 |
| tokens_per_s_user | 120.784 |
| tokens_per_s_gpu | 120.784 |
| tokens_per_s_user_state_ready | 120.784 |
| tokens_per_s_gpu_state_ready | 120.784 |
| tokens_per_s_user_overlapped | 132.519 |
| tokens_per_s_gpu_overlapped | 132.519 |
| peak_hbm_gb_overlapped | 214.531 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 214.531 |
| peak_dram_gb | 3.2e-08 |
| simulator_measured_total_ms | 8.27921 |
| measurement_start_ms | 200.372 |
| measured_operator_work_ms | 39.6351 |
| operator_count | 182872 |
| measured_operator_count | 180991 |
| layer_assignment_coverage | 0.999961 |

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
| n0-nvidia-gb300-0 | 214.531 | 213.939 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 185.877 | 185.286 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 185.877 | 185.286 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 185.877 | 185.286 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 185.877 | 185.286 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 185.877 | 185.286 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 185.877 | 185.286 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 185.877 | 185.286 | {'attention_state': 350650368.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 182101 / Gemm | unavailable | n0-nvidia-gb300-0 | 0.293943 | 0.00751619 / 0.293943 / 0 |
| 2041 / Embedding | unavailable | n0-nvidia-gb300-0 | 0.293616 | 0 / 0.293616 / 0 |
| 2201 / StridedGemm | 0 | n0-nvidia-gb300-0 | 0.0606409 | 0.00155021 / 0.0606409 / 0 |
| 2202 / Gemm | 0 | n0-nvidia-gb300-0 | 0.0303614 | 0.000775107 / 0.0303614 / 0 |
| 2354 / StridedGemm | 1 | n0-nvidia-gb300-0 | 0.0110373 | 0.000281857 / 0.0110373 / 0 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| StridedGemm | 82525 | 18.3154 | 0.0620556 / 18.3154 / 0 |
| Gemm | 87359 | 15.3565 | 0.187539 / 15.3565 / 0 |
| Broadcast | 1488 | 1.58931 | 0 / 0 / 1.58931 |
| BatchedOutputReduce | 744 | 0.838809 | 0.000119459 / 0 / 0.838809 |
| Gather | 552 | 0.657513 | 0 / 0 / 0.657513 |
| Scatter | 552 | 0.657513 | 0 / 0 / 0.657513 |
| AllToAll | 192 | 0.486175 | 0 / 0 / 0.486175 |
| CostOp | 1797 | 0.384703 | 0.0674049 / 0.384703 / 0 |
| AllGather | 192 | 0.357151 | 0 / 0 / 0.357151 |
| Embedding | 1 | 0.293616 | 0 / 0.293616 / 0 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| unavailable | 7 | 0.588064 | 0.0075197 / 0.588064 / 8.33333e-08 |
| 85 | 1961 | 0.423263 | 0.00282336 / 0.37641 / 0.0468995 |
| 86 | 1961 | 0.423263 | 0.00282336 / 0.37641 / 0.0468995 |
| 88 | 1961 | 0.423263 | 0.00282336 / 0.37641 / 0.0468995 |
| 89 | 1961 | 0.423263 | 0.00282336 / 0.37641 / 0.0468995 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 1488 | 1.58931 | 0.091177 | 0.091177 |
| BatchedOutputReduce | 744 | 0.838809 | 0.0853279 | 0.0853279 |
| Gather | 552 | 0.657513 | 0.108528 | 0.0949617 |
| Scatter | 552 | 0.657513 | 0.108528 | 0.0949617 |
| AllToAll | 192 | 0.486175 | 0.30258 | 0.264757 |
| AllGather | 192 | 0.357151 | 0.169869 | 0.148636 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 0.187539 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: StridedGemm, 18.3154 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 1.58931 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
