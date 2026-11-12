# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=8; parallel_family=hybrid; cp=1; dp=8; ep=8; pp=1; pp_partition=[93]; attn_tp=1; attn_dp=8; dcp=1; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 6.43565 |
| state_ready_ms | 6.43565 |
| tokens_per_s_user | 155.384 |
| tokens_per_s_gpu | 155.384 |
| tokens_per_s_user_state_ready | 155.384 |
| tokens_per_s_gpu_state_ready | 155.384 |
| tokens_per_s_user_overlapped | 193.666 |
| tokens_per_s_gpu_overlapped | 193.666 |
| peak_hbm_gb_overlapped | 195.433 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 195.433 |
| peak_dram_gb | 3.2e-08 |
| simulator_measured_total_ms | 6.43565 |
| measurement_start_ms | 200.372 |
| measured_operator_work_ms | 49.756 |
| operator_count | 686876 |
| measured_operator_count | 684836 |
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
| n0-nvidia-gb300-0 | 195.433 | 194.843 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 193.813 | 193.224 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 193.813 | 193.224 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 193.813 | 193.224 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 193.813 | 193.224 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 193.813 | 193.224 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 193.813 | 193.224 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 193.813 | 193.224 | {'attention_state': 350650368.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 686090 / Gemm | unavailable | n0-nvidia-gb300-0 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 686091 / Gemm | unavailable | n0-nvidia-gb300-1 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 686092 / Gemm | unavailable | n0-nvidia-gb300-2 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 686093 / Gemm | unavailable | n0-nvidia-gb300-3 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 686094 / Gemm | unavailable | n0-nvidia-gb300-4 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 660677 | 26.4395 | 0.119153 / 26.4395 / 0 |
| Gemm | 6873 | 11.0438 | 0.170252 / 11.0438 / 0 |
| Broadcast | 3336 | 3.57377 | 0 / 0 / 3.57377 |
| BatchedOutputReduce | 2032 | 2.29094 | 0.000326264 / 0 / 2.29094 |
| Scatter | 1672 | 1.84454 | 0 / 0 / 1.84454 |
| Gather | 1496 | 1.68524 | 0 / 0 / 1.68524 |
| StridedGemm | 744 | 1.08541 | 0.0274811 / 1.08541 / 0 |
| ExpertPartialReduce | 736 | 0.782895 | 5.90873e-05 / 0 / 0.782895 |
| Embedding | 8 | 0.293616 | 0 / 0.293616 / 0 |
| KimiK3DeltaAttn | 552 | 0.249516 | 0.00256407 / 0.249516 / 0 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 7435 | 0.674068 | 0.00487551 / 0.54146 / 0.132608 |
| 87 | 7419 | 0.636659 | 0.00487551 / 0.54146 / 0.0951999 |
| 91 | 7419 | 0.636659 | 0.00487551 / 0.54146 / 0.0951999 |
| 75 | 7419 | 0.636631 | 0.00487487 / 0.541431 / 0.0951999 |
| 79 | 7419 | 0.636631 | 0.00487487 / 0.541431 / 0.0951999 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 3336 | 3.57377 | 0.213992 | 0.213992 |
| BatchedOutputReduce | 2032 | 2.29094 | 0.233046 | 0.233046 |
| Scatter | 1672 | 1.84454 | 0.177471 | 0.155288 |
| Gather | 1496 | 1.68524 | 0.194642 | 0.170312 |
| ExpertPartialReduce | 736 | 0.782895 | 0.0422052 | 0.0422052 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 0.170252 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 26.4395 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 3.57377 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
