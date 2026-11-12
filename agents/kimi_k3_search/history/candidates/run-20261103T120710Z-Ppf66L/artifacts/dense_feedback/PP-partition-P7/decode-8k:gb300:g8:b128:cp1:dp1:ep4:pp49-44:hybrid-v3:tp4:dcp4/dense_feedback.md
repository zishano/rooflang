# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=128; parallel_family=hybrid; cp=1; dp=1; ep=4; pp=2; pp_partition=[49, 44]; attn_tp=4; attn_dp=1; dcp=4; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 56.2678 |
| state_ready_ms | 56.2678 |
| tokens_per_s_user | 17.7721 |
| tokens_per_s_gpu | 284.354 |
| tokens_per_s_user_state_ready | 17.7721 |
| tokens_per_s_gpu_state_ready | 284.354 |
| tokens_per_s_user_overlapped | 17.665 |
| tokens_per_s_gpu_overlapped | 565.28 |
| peak_hbm_gb_overlapped | 215.668 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 209.782 |
| peak_dram_gb | 5.12e-07 |
| simulator_measured_total_ms | 56.2678 |
| measurement_start_ms | 3205.95 |
| measured_operator_work_ms | 211.816 |
| operator_count | 91972 |
| measured_operator_count | 91037 |
| layer_assignment_coverage | 0.999923 |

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
| n0-nvidia-gb300-0 | 209.782 | 199.804 | {'attention_state': 5885657088.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 203.389 | 193.425 | {'attention_state': 5885657088.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 205.857 | 195.891 | {'attention_state': 5885657088.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 209.735 | 199.767 | {'attention_state': 5885657088.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 191.442 | 182.538 | {'attention_state': 5335154688.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 186.038 | 177.147 | {'attention_state': 5335154688.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 188.299 | 179.408 | {'attention_state': 5335154688.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 191.852 | 182.961 | {'attention_state': 5335154688.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 91573 / Gemm | unavailable | n0-nvidia-gb300-4 | 0.299074 | 0.120259 / 0.299074 / 0 |
| 1021 / Embedding | unavailable | n0-nvidia-gb300-0 | 0.293831 | 0 / 0.293831 / 0 |
| 1113 / StridedGemm | 0 | n0-nvidia-gb300-0 | 0.0618697 | 0.0248034 / 0.0618697 / 0 |
| 1114 / Gemm | 0 | n0-nvidia-gb300-0 | 0.0315902 | 0.0124017 / 0.0315902 / 0 |
| 3118 / CostOp | 3 | n0-nvidia-gb300-0 | 0.0237957 | 0.0110528 / 0.0237957 / 0 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 83265 | 184.784 | 2.14945 / 184.784 / 0.187579 |
| Gemm | 2615 | 6.79751 | 2.482 / 6.79751 / 0.187579 |
| KimiK3DeltaAttn | 276 | 3.93816 | 0.0410251 / 3.93816 / 0 |
| KimiK3DeltaAttnStateStore | 276 | 3.79847 | 0 / 3.79847 / 0 |
| AllToAll | 96 | 2.1132 | 0 / 0 / 2.1132 |
| Broadcast | 744 | 1.55446 | 0 / 0 / 1.55446 |
| TokenDispatch | 92 | 1.3403 | 1.26616e-05 / 0.0474808 / 1.12547 |
| AllGather | 96 | 1.22846 | 0 / 0 / 1.22846 |
| BatchedOutputReduce | 372 | 1.13047 | 0.000409574 / 0 / 1.13047 |
| TokenCombine | 92 | 1.12547 | 0.000540226 / 0.0527565 / 1.12547 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 87 | 986 | 2.36005 | 0.0779544 / 2.16504 / 0.199878 |
| 91 | 986 | 2.36005 | 0.0779544 / 2.16504 / 0.199878 |
| 92 | 986 | 2.36005 | 0.0779544 / 2.16504 / 0.199878 |
| 75 | 986 | 2.35959 | 0.0779442 / 2.16459 / 0.199878 |
| 79 | 986 | 2.35959 | 0.0779442 / 2.16459 / 0.199878 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| AllToAll | 96 | 2.1132 | 2.42064 | 1.81548 |
| Broadcast | 744 | 1.55446 | 0.729416 | 0.729416 |
| AllGather | 96 | 1.22846 | 1.35895 | 1.01922 |
| BatchedOutputReduce | 372 | 1.13047 | 0.682623 | 0.682623 |
| Gather | 276 | 0.999517 | 0.868221 | 0.651166 |
| Scatter | 276 | 0.999517 | 0.868221 | 0.651166 |
| Send | 4 | 0.0284668 | 0.0220201 | 0.0220201 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 2.482 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 184.784 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: AllToAll, 2.1132 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
