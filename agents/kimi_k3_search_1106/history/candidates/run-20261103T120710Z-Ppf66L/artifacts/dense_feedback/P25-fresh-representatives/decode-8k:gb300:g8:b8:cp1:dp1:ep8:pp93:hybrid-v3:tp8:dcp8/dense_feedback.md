# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=8; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 6.0619 |
| state_ready_ms | 6.0619 |
| tokens_per_s_user | 164.965 |
| tokens_per_s_gpu | 164.965 |
| tokens_per_s_user_state_ready | 164.965 |
| tokens_per_s_gpu_state_ready | 164.965 |
| tokens_per_s_user_overlapped | 213.412 |
| tokens_per_s_gpu_overlapped | 213.412 |
| peak_hbm_gb_overlapped | 191.511 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 191.511 |
| peak_dram_gb | 3.2e-08 |
| simulator_measured_total_ms | 6.0619 |
| measurement_start_ms | 200.372 |
| measured_operator_work_ms | 46.129 |
| operator_count | 687422 |
| measured_operator_count | 685541 |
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
| n0-nvidia-gb300-0 | 191.511 | 190.92 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 189.164 | 188.574 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 189.164 | 188.574 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 189.164 | 188.574 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 189.164 | 188.574 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 189.164 | 188.574 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 189.164 | 188.574 | {'attention_state': 350650368.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 189.164 | 188.574 | {'attention_state': 350650368.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 2224 / StridedGemm | 0 | n0-nvidia-gb300-0 | 0.0606409 | 0.00155021 / 0.0606409 / 0 |
| 686636 / Gemm | unavailable | n0-nvidia-gb300-0 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 686637 / Gemm | unavailable | n0-nvidia-gb300-1 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 686638 / Gemm | unavailable | n0-nvidia-gb300-2 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |
| 686639 / Gemm | unavailable | n0-nvidia-gb300-3 | 0.0367555 | 0.000939524 / 0.0367555 / 0 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 660869 | 26.2695 | 0.119267 / 26.2695 / 0 |
| Gemm | 6866 | 6.75482 | 0.170252 / 6.75482 / 0 |
| Broadcast | 3712 | 3.97846 | 0 / 0 / 3.97846 |
| BatchedOutputReduce | 2216 | 2.49839 | 0.000355808 / 0 / 2.49839 |
| Gather | 1304 | 1.47183 | 0 / 0 / 1.47183 |
| Scatter | 1288 | 1.43455 | 0 / 0 / 1.43455 |
| StridedGemm | 737 | 1.08531 | 0.0274811 / 1.08531 / 0 |
| ExpertPartialReduce | 736 | 0.782895 | 5.90873e-05 / 0 / 0.782895 |
| AllToAll | 192 | 0.486175 | 0 / 0 / 0.486175 |
| AllGather | 192 | 0.357151 | 0 / 0 / 0.357151 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| unavailable | 21 | 0.588164 | 0.0075197 / 0.588164 / 8.33333e-08 |
| 92 | 7460 | 0.523702 | 0.00488155 / 0.355673 / 0.168029 |
| 85 | 7451 | 0.494492 | 0.0028292 / 0.380152 / 0.11434 |
| 86 | 7451 | 0.494492 | 0.0028292 / 0.380152 / 0.11434 |
| 88 | 7451 | 0.494492 | 0.0028292 / 0.380152 / 0.11434 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 3712 | 3.97846 | 0.239813 | 0.239813 |
| BatchedOutputReduce | 2216 | 2.49839 | 0.254149 | 0.254149 |
| Gather | 1304 | 1.47183 | 0.172622 | 0.151044 |
| Scatter | 1288 | 1.43455 | 0.150733 | 0.131891 |
| ExpertPartialReduce | 736 | 0.782895 | 0.0422052 | 0.0422052 |
| AllToAll | 192 | 0.486175 | 0.30258 | 0.264757 |
| AllGather | 192 | 0.357151 | 0.169869 | 0.148636 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 0.170252 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 26.2695 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 3.97846 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
