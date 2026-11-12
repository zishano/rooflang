# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=8; parallel_family=hybrid; cp=1; dp=8; ep=8; pp=1; pp_partition=[93]; attn_tp=1; attn_dp=8; dcp=1; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 10.1231 |
| state_ready_ms | 10.1231 |
| tokens_per_s_user | 98.7843 |
| tokens_per_s_gpu | 98.7843 |
| tokens_per_s_user_state_ready | 98.7843 |
| tokens_per_s_gpu_state_ready | 98.7843 |
| tokens_per_s_user_overlapped | 109.942 |
| tokens_per_s_gpu_overlapped | 109.942 |
| peak_hbm_gb_overlapped | 226.974 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 226.974 |
| peak_dram_gb | 3.2e-08 |
| simulator_measured_total_ms | 10.1231 |
| measurement_start_ms | 200.372 |
| measured_operator_work_ms | 74.6069 |
| operator_count | 687076 |
| measured_operator_count | 685036 |
| layer_assignment_coverage | 0.99999 |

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
| n0-nvidia-gb300-0 | 226.974 | 226.383 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 219.994 | 219.405 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 219.994 | 219.405 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 219.994 | 219.405 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 219.994 | 219.405 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 219.994 | 219.405 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 219.994 | 219.405 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 219.994 | 219.405 | {'attention_state': 350650368.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 686305 / Gemm | unavailable | n0-nvidia-gb300-0 | 0.293943 | 0.00751619 / 0.293943 / 0 |
| 2041 / Embedding | unavailable | n0-nvidia-gb300-0 | 0.293616 | 0 / 0.293616 / 0 |
| 2205 / StridedGemm | 0 | n0-nvidia-gb300-0 | 0.0606409 | 0.00155021 / 0.0606409 / 0 |
| 2206 / Gemm | 0 | n0-nvidia-gb300-0 | 0.0303614 | 0.000775107 / 0.0303614 / 0 |
| 2098 / Gemm | 0 | n0-nvidia-gb300-1 | 0.0110156 | 3.52322e-05 / 0.0110156 / 0 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| Gemm | 7342 | 37.8262 | 0.170252 / 37.8262 / 0 |
| CostOp | 661160 | 26.4395 | 0.119153 / 26.4395 / 0 |
| Broadcast | 2208 | 2.37213 | 0 / 0 / 2.37213 |
| Scatter | 1672 | 1.80058 | 0 / 0 / 1.80058 |
| BatchedOutputReduce | 1472 | 1.65958 | 0.000236349 / 0 / 1.65958 |
| Gather | 1480 | 1.60399 | 0 / 0 / 1.60399 |
| StridedGemm | 737 | 1.08531 | 0.0274811 / 1.08531 / 0 |
| ExpertPartialReduce | 736 | 0.782895 | 5.90873e-05 / 0 / 0.782895 |
| Embedding | 1 | 0.293616 | 0 / 0.293616 / 0 |
| KimiK3DeltaAttn | 552 | 0.274764 | 0.00256407 / 0.274764 / 0 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 85 | 7453 | 0.855703 | 0.00282792 / 0.768694 / 0.0870087 |
| 86 | 7453 | 0.855703 | 0.00282792 / 0.768694 / 0.0870087 |
| 88 | 7453 | 0.855703 | 0.00282792 / 0.768694 / 0.0870087 |
| 89 | 7453 | 0.855703 | 0.00282792 / 0.768694 / 0.0870087 |
| 90 | 7453 | 0.855703 | 0.00282792 / 0.768694 / 0.0870087 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 2208 | 2.37213 | 0.147718 | 0.147718 |
| Scatter | 1672 | 1.80058 | 0.132252 | 0.11572 |
| BatchedOutputReduce | 1472 | 1.65958 | 0.168821 | 0.168821 |
| Gather | 1480 | 1.60399 | 0.127533 | 0.111591 |
| ExpertPartialReduce | 736 | 0.782895 | 0.0422052 | 0.0422052 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 0.170252 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: Gemm, 37.8262 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 2.37213 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
