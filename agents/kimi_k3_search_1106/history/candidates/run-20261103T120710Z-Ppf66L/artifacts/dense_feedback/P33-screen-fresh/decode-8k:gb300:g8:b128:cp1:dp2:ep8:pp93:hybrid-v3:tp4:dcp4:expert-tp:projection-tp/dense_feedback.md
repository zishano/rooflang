# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=128; parallel_family=hybrid; cp=1; dp=2; ep=8; pp=1; pp_partition=[93]; attn_tp=4; attn_dp=2; dcp=4; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 30.3456 |
| state_ready_ms | 30.3456 |
| tokens_per_s_user | 32.9538 |
| tokens_per_s_gpu | 527.26 |
| tokens_per_s_user_state_ready | 32.9538 |
| tokens_per_s_gpu_state_ready | 527.26 |
| tokens_per_s_user_overlapped | 37.0779 |
| tokens_per_s_gpu_overlapped | 593.246 |
| peak_hbm_gb_overlapped | 200.38 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 200.38 |
| peak_dram_gb | 5.12e-07 |
| simulator_measured_total_ms | 30.3456 |
| measurement_start_ms | 3205.95 |
| measured_operator_work_ms | 235.588 |
| operator_count | 687596 |
| measured_operator_count | 685556 |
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
| n0-nvidia-gb300-0 | 200.38 | 190.935 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 198.743 | 189.316 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 198.743 | 189.316 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 198.743 | 189.316 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 198.743 | 189.316 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 198.743 | 189.316 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 198.743 | 189.316 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 198.743 | 189.316 | {'attention_state': 5610405888.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 686825 / Gather | 92 | n0-nvidia-gb300-0 | 0.041778 | 0 / 0 / 0.041778 |
| 686825 / Gather | 92 | n0-nvidia-gb300-1 | 0.041778 | 0 / 0 / 0.041778 |
| 686825 / Gather | 92 | n0-nvidia-gb300-2 | 0.041778 | 0 / 0 / 0.041778 |
| 686825 / Gather | 92 | n0-nvidia-gb300-3 | 0.041778 | 0 / 0 / 0.041778 |
| 686825 / Gather | 92 | n0-nvidia-gb300-4 | 0.041778 | 0 / 0 / 0.041778 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 660869 | 186.542 | 1.90729 / 186.542 / 0 |
| Gemm | 6873 | 8.88194 | 2.72403 / 8.88194 / 0 |
| Broadcast | 3720 | 7.76197 | 0 / 0 / 7.76197 |
| BatchedOutputReduce | 2224 | 6.56277 | 0.00532593 / 0 / 6.56277 |
| Gather | 1352 | 4.08616 | 0 / 0 / 4.08616 |
| KimiK3DeltaAttn | 552 | 3.93816 | 0.0410251 / 3.93816 / 0 |
| KimiK3DeltaAttnStateStore | 552 | 3.79847 | 0 / 3.79847 / 0 |
| Scatter | 1384 | 3.78815 | 0 / 0 / 3.78815 |
| AllToAll | 192 | 2.2092 | 0 / 0 / 2.2092 |
| ExpertPartialReduce | 736 | 1.48631 | 0.000945396 / 0 / 1.48631 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 7465 | 2.96263 | 0.0780479 / 2.25669 / 0.705939 |
| 87 | 7449 | 2.60409 | 0.0780479 / 2.25669 / 0.347404 |
| 91 | 7449 | 2.60409 | 0.0780479 / 2.25669 / 0.347404 |
| 75 | 7449 | 2.60363 | 0.0780376 / 2.25623 / 0.347404 |
| 79 | 7449 | 2.60363 | 0.0780376 / 2.25623 / 0.347404 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 3720 | 7.76197 | 3.63778 | 3.63778 |
| BatchedOutputReduce | 2224 | 6.56277 | 3.9049 | 3.9049 |
| Gather | 1352 | 4.08616 | 2.85003 | 2.46075 |
| Scatter | 1384 | 3.78815 | 2.51868 | 2.16374 |
| AllToAll | 192 | 2.2092 | 2.42064 | 1.81548 |
| ExpertPartialReduce | 736 | 1.48631 | 0.675283 | 0.675283 |
| AllGather | 192 | 1.32446 | 1.35895 | 1.01922 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 2.72403 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 186.542 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 7.76197 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
