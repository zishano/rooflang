# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=128; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=1; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 34.5149 |
| state_ready_ms | 34.5149 |
| tokens_per_s_user | 28.973 |
| tokens_per_s_gpu | 463.568 |
| tokens_per_s_user_state_ready | 28.973 |
| tokens_per_s_gpu_state_ready | 463.568 |
| tokens_per_s_user_overlapped | 30.3507 |
| tokens_per_s_gpu_overlapped | 485.611 |
| peak_hbm_gb_overlapped | 236.079 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 236.079 |
| peak_dram_gb | 5.12e-07 |
| simulator_measured_total_ms | 34.5149 |
| measurement_start_ms | 10453.7 |
| measured_operator_work_ms | 226.612 |
| operator_count | 181720 |
| measured_operator_count | 179840 |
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
| n0-nvidia-gb300-0 | 236.079 | 213.939 | {'attention_state': 18293981184.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 207.384 | 185.286 | {'attention_state': 18293981184.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 207.384 | 185.286 | {'attention_state': 18293981184.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 207.384 | 185.286 | {'attention_state': 18293981184.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 207.384 | 185.286 | {'attention_state': 18293981184.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 207.384 | 185.286 | {'attention_state': 18293981184.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 207.384 | 185.286 | {'attention_state': 18293981184.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 207.384 | 185.286 | {'attention_state': 18293981184.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 180949 / Gemm | unavailable | n0-nvidia-gb300-0 | 0.299074 | 0.120259 / 0.299074 / 0 |
| 2041 / Embedding | unavailable | n0-nvidia-gb300-0 | 0.293831 | 0 / 0.293831 / 0 |
| 6160 / CostOp | 3 | n0-nvidia-gb300-0 | 0.0761126 | 0.00552642 / 0.0761126 / 0 |
| 6161 / CostOp | 3 | n0-nvidia-gb300-1 | 0.0761126 | 0.00552642 / 0.0761126 / 0 |
| 6162 / CostOp | 3 | n0-nvidia-gb300-2 | 0.0761126 | 0.00552642 / 0.0761126 / 0 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| StridedGemm | 82525 | 121.966 | 0.992889 / 121.966 / 0 |
| Gemm | 87359 | 68.4534 | 3.00062 / 68.4534 / 0 |
| CostOp | 1221 | 14.9473 | 1.07665 / 14.9473 / 0 |
| KimiK3DeltaAttn | 552 | 3.93816 | 0.0410251 / 3.93816 / 0 |
| KimiK3DeltaAttnStateStore | 552 | 3.79847 | 0 / 3.79847 / 0 |
| Broadcast | 1488 | 3.10892 | 0 / 0 / 3.10892 |
| BatchedOutputReduce | 744 | 2.26094 | 0.00191134 / 0 / 2.26094 |
| Gather | 552 | 2.24021 | 0 / 0 / 2.24021 |
| Scatter | 552 | 2.24021 | 0 / 0 / 2.24021 |
| TokenDispatch | 92 | 1.31305 | 1.26616e-05 / 0.0369295 / 1.31305 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 87 | 1930 | 2.75759 | 0.0779351 / 2.66968 / 0.0886622 |
| 91 | 1930 | 2.75759 | 0.0779351 / 2.66968 / 0.0886622 |
| 92 | 1930 | 2.75759 | 0.0779351 / 2.66968 / 0.0886622 |
| 75 | 1930 | 2.75714 | 0.0779248 / 2.66922 / 0.0886622 |
| 79 | 1930 | 2.75714 | 0.0779248 / 2.66922 / 0.0886622 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 1488 | 3.10892 | 1.45883 | 1.45883 |
| BatchedOutputReduce | 744 | 2.26094 | 1.36525 | 1.36525 |
| Gather | 552 | 2.24021 | 1.73644 | 1.51939 |
| Scatter | 552 | 2.24021 | 1.73644 | 1.51939 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 3.00062 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: StridedGemm, 121.966 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 3.10892 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
