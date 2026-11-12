# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=128; parallel_family=hybrid; cp=1; dp=1; ep=2; pp=4; pp_partition=[24, 23, 23, 23]; attn_tp=2; attn_dp=1; dcp=2; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 104.789 |
| state_ready_ms | 104.789 |
| tokens_per_s_user | 9.54301 |
| tokens_per_s_gpu | 152.688 |
| tokens_per_s_user_state_ready | 9.54301 |
| tokens_per_s_gpu_state_ready | 152.688 |
| tokens_per_s_user_overlapped | 6.44901 |
| tokens_per_s_gpu_overlapped | 412.737 |
| peak_hbm_gb_overlapped | 217.208 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 199.881 |
| peak_dram_gb | 5.12e-07 |
| simulator_measured_total_ms | 104.789 |
| measurement_start_ms | 3205.95 |
| measured_operator_work_ms | 208.66 |
| operator_count | 173102 |
| measured_operator_count | 172592 |
| layer_assignment_coverage | 0.999948 |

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
| n0-nvidia-gb300-0 | 199.881 | 190.097 | {'attention_state': 5775556608.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 199.471 | 189.691 | {'attention_state': 5775556608.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 197.894 | 188.435 | {'attention_state': 5473566720.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 197.5 | 188.045 | {'attention_state': 5473566720.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 197.659 | 188.336 | {'attention_state': 5555355648.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 197.248 | 187.932 | {'attention_state': 5555355648.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 198.618 | 189.411 | {'attention_state': 5637144576.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 198.192 | 188.993 | {'attention_state': 5637144576.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 172886 / Gemm | unavailable | n0-nvidia-gb300-6 | 0.149651 | 0.0601295 / 0.149651 / 0 |
| 172887 / Gemm | unavailable | n0-nvidia-gb300-7 | 0.149651 | 0.0601295 / 0.149651 / 0 |
| 513 / Embedding | unavailable | n0-nvidia-gb300-0 | 0.146915 | 0 / 0.146915 / 0 |
| 514 / Embedding | unavailable | n0-nvidia-gb300-1 | 0.146915 | 0 / 0.146915 / 0 |
| 4349 / CostOp | 3 | n0-nvidia-gb300-0 | 0.0426701 | 0.0221057 / 0.0426701 / 0 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 165269 | 184.091 | 1.90681 / 184.091 / 0 |
| Gemm | 1875 | 7.29004 | 2.72403 / 7.29004 / 0 |
| KimiK3DeltaAttn | 138 | 3.93816 | 0.0410251 / 3.93816 / 0 |
| KimiK3DeltaAttnStateStore | 138 | 3.79847 | 0 / 3.79847 / 0 |
| Broadcast | 930 | 1.99991 | 0 / 0 / 1.99991 |
| BatchedOutputReduce | 556 | 1.68963 | 0.000204053 / 0 / 1.68963 |
| StridedGemm | 186 | 1.13538 | 0.439697 / 1.13538 / 0 |
| AllToAll | 48 | 0.720399 | 0 / 0 / 0.720399 |
| Gather | 326 | 0.709604 | 0 / 0 / 0.709604 |
| Scatter | 322 | 0.656962 | 0 / 0 / 0.656962 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 1879 | 2.31395 | 0.0779383 / 2.16113 / 0.152825 |
| 70 | 1879 | 2.28973 | 0.0451411 / 2.1966 / 0.093133 |
| 47 | 1879 | 2.28183 | 0.0778972 / 2.15929 / 0.122533 |
| 24 | 1880 | 2.27113 | 0.0451048 / 2.19431 / 0.0768218 |
| 87 | 1875 | 2.25927 | 0.0779383 / 2.16113 / 0.0981442 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 930 | 1.99991 | 0.962921 | 0.962921 |
| BatchedOutputReduce | 556 | 1.68963 | 1.02026 | 1.02026 |
| AllToAll | 48 | 0.720399 | 1.21032 | 0.605159 |
| Gather | 326 | 0.709604 | 0.690487 | 0.345244 |
| Scatter | 322 | 0.656962 | 0.602931 | 0.301466 |
| AllGather | 48 | 0.425487 | 0.679477 | 0.339739 |
| ExpertPartialReduce | 184 | 0.371579 | 0.168821 | 0.168821 |
| Send | 12 | 0.0731669 | 0.0550502 | 0.0550502 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 2.72403 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 184.091 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 1.99991 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
