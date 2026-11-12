# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=512; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 56.9955 |
| state_ready_ms | 56.9955 |
| tokens_per_s_user | 17.5452 |
| tokens_per_s_gpu | 1122.9 |
| tokens_per_s_user_state_ready | 17.5452 |
| tokens_per_s_gpu_state_ready | 1122.9 |
| tokens_per_s_user_overlapped | 20.4066 |
| tokens_per_s_gpu_overlapped | 1306.02 |
| peak_hbm_gb_overlapped | 251.858 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 251.858 |
| peak_dram_gb | 2.048e-06 |
| simulator_measured_total_ms | 56.9955 |
| measurement_start_ms | 12823.8 |
| measured_operator_work_ms | 323.556 |
| operator_count | 182872 |
| measured_operator_count | 180992 |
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
| n0-nvidia-gb300-0 | 251.858 | 213.939 | {'attention_state': 22441623552.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 223.125 | 185.286 | {'attention_state': 22441623552.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 223.125 | 185.286 | {'attention_state': 22441623552.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 223.125 | 185.286 | {'attention_state': 22441623552.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 223.125 | 185.286 | {'attention_state': 22441623552.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 223.125 | 185.286 | {'attention_state': 22441623552.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 223.125 | 185.286 | {'attention_state': 22441623552.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 223.125 | 185.286 | {'attention_state': 22441623552.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 182101 / Gemm | unavailable | n0-nvidia-gb300-0 | 0.481036 | 0.481036 / 0.31549 / 0 |
| 2041 / Embedding | unavailable | n0-nvidia-gb300-0 | 0.294519 | 0 / 0.294519 / 0 |
| 2201 / StridedGemm | 0 | n0-nvidia-gb300-0 | 0.0992137 | 0.0992137 / 0.0658018 / 0 |
| 6191 / AllToAll | 3 | n0-nvidia-gb300-0 | 0.0990582 | 0 / 0 / 0.0990582 |
| 6191 / AllToAll | 3 | n0-nvidia-gb300-1 | 0.0990582 | 0 / 0 / 0.0990582 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| StridedGemm | 82525 | 123.551 | 3.97156 / 123.028 / 0 |
| Gemm | 87359 | 73.9017 | 12.0025 / 73.0543 / 0 |
| CostOp | 1797 | 22.2427 | 4.31392 / 22.2427 / 0 |
| AllToAll | 192 | 19.0192 | 0 / 0 / 19.0192 |
| KimiK3DeltaAttn | 552 | 15.7418 | 0.164101 / 15.7418 / 0 |
| KimiK3DeltaAttnStateStore | 552 | 15.1939 | 0 / 15.1939 / 0 |
| AllGather | 192 | 10.7616 | 0 / 0 / 10.7616 |
| Broadcast | 1488 | 7.97169 | 0 / 0 / 7.97169 |
| Gather | 552 | 7.30483 | 0 / 0 / 7.30483 |
| Scatter | 552 | 7.30483 | 0 / 0 / 7.30483 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 87 | 1978 | 4.57621 | 0.312044 / 3.0431 / 1.52352 |
| 91 | 1978 | 4.57621 | 0.312044 / 3.0431 / 1.52352 |
| 92 | 1978 | 4.57621 | 0.312044 / 3.0431 / 1.52352 |
| 75 | 1978 | 4.57438 | 0.312003 / 3.04126 / 1.52352 |
| 79 | 1978 | 4.57438 | 0.312003 / 3.04126 / 1.52352 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| AllToAll | 192 | 19.0192 | 19.3651 | 16.9445 |
| AllGather | 192 | 10.7616 | 10.8716 | 9.51268 |
| Broadcast | 1488 | 7.97169 | 5.83533 | 5.83533 |
| Gather | 552 | 7.30483 | 6.94577 | 6.07755 |
| Scatter | 552 | 7.30483 | 6.94577 | 6.07755 |
| BatchedOutputReduce | 744 | 6.81176 | 5.46098 | 5.46098 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 12.0025 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: StridedGemm, 123.028 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: AllToAll, 19.0192 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
