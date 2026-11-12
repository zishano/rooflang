# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=128; parallel_family=hybrid; cp=1; dp=1; ep=4; pp=2; pp_partition=[47, 46]; attn_tp=4; attn_dp=1; dcp=4; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 55.4763 |
| state_ready_ms | 55.4763 |
| tokens_per_s_user | 18.0257 |
| tokens_per_s_gpu | 288.411 |
| tokens_per_s_user_state_ready | 18.0257 |
| tokens_per_s_gpu_state_ready | 288.411 |
| tokens_per_s_user_overlapped | 15.4332 |
| tokens_per_s_gpu_overlapped | 493.863 |
| peak_hbm_gb_overlapped | 204.904 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 199.279 |
| peak_dram_gb | 5.12e-07 |
| simulator_measured_total_ms | 55.4763 |
| measurement_start_ms | 3205.95 |
| measured_operator_work_ms | 219.13 |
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
| n0-nvidia-gb300-0 | 199.279 | 189.664 | {'attention_state': 5624561664.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 198.474 | 188.868 | {'attention_state': 5624561664.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 198.474 | 188.868 | {'attention_state': 5624561664.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 198.474 | 188.868 | {'attention_state': 5624561664.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 198.558 | 189.285 | {'attention_state': 5596250112.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 197.724 | 188.462 | {'attention_state': 5596250112.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 197.724 | 188.462 | {'attention_state': 5596250112.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 197.724 | 188.462 | {'attention_state': 5596250112.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 344142 / Gemm | unavailable | n0-nvidia-gb300-4 | 0.0749404 | 0.0300648 / 0.0749404 / 0 |
| 344143 / Gemm | unavailable | n0-nvidia-gb300-5 | 0.0749404 | 0.0300648 / 0.0749404 / 0 |
| 344144 / Gemm | unavailable | n0-nvidia-gb300-6 | 0.0749404 | 0.0300648 / 0.0749404 / 0 |
| 344145 / Gemm | unavailable | n0-nvidia-gb300-7 | 0.0749404 | 0.0300648 / 0.0749404 / 0 |
| 1025 / Embedding | unavailable | n0-nvidia-gb300-0 | 0.0734577 | 0 / 0.0734577 / 0 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 330469 | 185.154 | 1.90729 / 185.154 / 0 |
| Gemm | 3541 | 7.63244 | 2.72403 / 7.63244 / 0 |
| Broadcast | 1860 | 3.99983 | 0 / 0 / 3.99983 |
| KimiK3DeltaAttn | 276 | 3.93816 | 0.0410251 / 3.93816 / 0 |
| KimiK3DeltaAttnStateStore | 276 | 3.79847 | 0 / 3.79847 / 0 |
| BatchedOutputReduce | 1112 | 3.37925 | 0.00122432 / 0 / 3.37925 |
| AllToAll | 96 | 2.1132 | 0 / 0 / 2.1132 |
| Gather | 652 | 1.80281 | 0 / 0 / 1.80281 |
| Scatter | 644 | 1.64889 | 0 / 0 / 1.64889 |
| AllGather | 96 | 1.22846 | 0 / 0 / 1.22846 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 3739 | 2.59342 | 0.0779835 / 2.19538 / 0.398038 |
| 47 | 3735 | 2.46001 | 0.0779424 / 2.19354 / 0.266462 |
| 87 | 3731 | 2.43745 | 0.0779835 / 2.19538 / 0.242073 |
| 91 | 3731 | 2.43745 | 0.0779835 / 2.19538 / 0.242073 |
| 75 | 3731 | 2.43699 | 0.0779732 / 2.19492 / 0.242073 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 1860 | 3.99983 | 1.92584 | 1.92584 |
| BatchedOutputReduce | 1112 | 3.37925 | 2.04053 | 2.04053 |
| AllToAll | 96 | 2.1132 | 2.42064 | 1.81548 |
| Gather | 652 | 1.80281 | 1.38097 | 1.03573 |
| Scatter | 644 | 1.64889 | 1.20586 | 0.904397 |
| AllGather | 96 | 1.22846 | 1.35895 | 1.01922 |
| ExpertPartialReduce | 368 | 0.743157 | 0.337641 | 0.337641 |
| Send | 4 | 0.024389 | 0.0183501 | 0.0183501 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 2.72403 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 185.154 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 3.99983 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
