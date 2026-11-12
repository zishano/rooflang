# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=128; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 30.8954 |
| state_ready_ms | 30.8954 |
| tokens_per_s_user | 32.3673 |
| tokens_per_s_gpu | 517.877 |
| tokens_per_s_user_state_ready | 32.3673 |
| tokens_per_s_gpu_state_ready | 517.877 |
| tokens_per_s_user_overlapped | 37.1026 |
| tokens_per_s_gpu_overlapped | 593.641 |
| peak_hbm_gb_overlapped | 200.376 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 200.376 |
| peak_dram_gb | 5.12e-07 |
| simulator_measured_total_ms | 30.8954 |
| measurement_start_ms | 3205.95 |
| measured_operator_work_ms | 240.089 |
| operator_count | 687422 |
| measured_operator_count | 685382 |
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
| n0-nvidia-gb300-0 | 200.376 | 190.92 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 198.012 | 188.574 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 198.012 | 188.574 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 198.012 | 188.574 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 198.012 | 188.574 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 198.012 | 188.574 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 198.012 | 188.574 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 198.012 | 188.574 | {'attention_state': 5610405888.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 2224 / StridedGemm | 0 | n0-nvidia-gb300-0 | 0.0618697 | 0.0248034 / 0.0618697 / 0 |
| 686651 / Gather | 92 | n0-nvidia-gb300-0 | 0.041778 | 0 / 0 / 0.041778 |
| 686651 / Gather | 92 | n0-nvidia-gb300-1 | 0.041778 | 0 / 0 / 0.041778 |
| 686651 / Gather | 92 | n0-nvidia-gb300-2 | 0.041778 | 0 / 0 / 0.041778 |
| 686651 / Gather | 92 | n0-nvidia-gb300-3 | 0.041778 | 0 / 0 / 0.041778 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 660869 | 187.279 | 1.90827 / 187.279 / 0 |
| Gemm | 6866 | 8.31564 | 2.72403 / 8.31564 / 0 |
| Broadcast | 3712 | 7.97534 | 0 / 0 / 7.97534 |
| BatchedOutputReduce | 2216 | 6.7342 | 0.00569293 / 0 / 6.7342 |
| AllToAll | 192 | 4.8988 | 0 / 0 / 4.8988 |
| Gather | 1304 | 3.98923 | 0 / 0 / 3.98923 |
| KimiK3DeltaAttn | 552 | 3.93816 | 0.0410251 / 3.93816 / 0 |
| KimiK3DeltaAttnStateStore | 552 | 3.79847 | 0 / 3.79847 / 0 |
| Scatter | 1288 | 3.63273 | 0 / 0 / 3.63273 |
| AllGather | 192 | 2.83441 | 0 / 0 / 2.83441 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 7459 | 3.15234 | 0.0781046 / 2.26388 / 0.888464 |
| 87 | 7443 | 2.79381 | 0.0781046 / 2.26388 / 0.529929 |
| 91 | 7443 | 2.79381 | 0.0781046 / 2.26388 / 0.529929 |
| 75 | 7443 | 2.79335 | 0.0780943 / 2.26342 / 0.529929 |
| 79 | 7443 | 2.79335 | 0.0780943 / 2.26342 / 0.529929 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 3712 | 7.97534 | 3.83701 | 3.83701 |
| BatchedOutputReduce | 2216 | 6.7342 | 4.06638 | 4.06638 |
| AllToAll | 192 | 4.8988 | 4.84128 | 4.23612 |
| Gather | 1304 | 3.98923 | 2.76195 | 2.41671 |
| Scatter | 1288 | 3.63273 | 2.41172 | 2.11026 |
| AllGather | 192 | 2.83441 | 2.71791 | 2.37817 |
| ExpertPartialReduce | 736 | 1.48631 | 0.675283 | 0.675283 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 2.72403 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 187.279 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 7.97534 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
