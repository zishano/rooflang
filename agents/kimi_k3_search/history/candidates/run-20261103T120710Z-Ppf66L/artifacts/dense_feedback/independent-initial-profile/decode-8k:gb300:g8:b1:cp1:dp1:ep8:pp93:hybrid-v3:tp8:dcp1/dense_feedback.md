# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=1; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=1; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 5.01955 |
| state_ready_ms | 5.01955 |
| tokens_per_s_user | 199.221 |
| tokens_per_s_gpu | 24.9027 |
| tokens_per_s_user_state_ready | 199.221 |
| tokens_per_s_gpu_state_ready | 24.9027 |
| tokens_per_s_user_overlapped | 218.522 |
| tokens_per_s_gpu_overlapped | 27.3152 |
| peak_hbm_gb_overlapped | 214.112 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 214.112 |
| peak_dram_gb | 4e-09 |
| simulator_measured_total_ms | 5.01955 |
| measurement_start_ms | 81.6696 |
| measured_operator_work_ms | 14.8941 |
| operator_count | 181720 |
| measured_operator_count | 179680 |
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
| n0-nvidia-gb300-0 | 214.112 | 213.939 | {'attention_state': 142921728.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 185.459 | 185.286 | {'attention_state': 142921728.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 185.459 | 185.286 | {'attention_state': 142921728.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 185.459 | 185.286 | {'attention_state': 142921728.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 185.459 | 185.286 | {'attention_state': 142921728.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 185.459 | 185.286 | {'attention_state': 142921728.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 185.459 | 185.286 | {'attention_state': 142921728.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 185.459 | 185.286 | {'attention_state': 142921728.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 180949 / Gemm | unavailable | n0-nvidia-gb300-0 | 0.293644 | 0.000939524 / 0.293644 / 0 |
| 2041 / Embedding | unavailable | n0-nvidia-gb300-0 | 0.293603 | 0 / 0.293603 / 0 |
| 2201 / StridedGemm | 0 | n0-nvidia-gb300-0 | 0.0605692 | 0.000193777 / 0.0605692 / 0 |
| 2202 / Gemm | 0 | n0-nvidia-gb300-0 | 0.0302897 | 9.68884e-05 / 0.0302897 / 0 |
| 2354 / StridedGemm | 1 | n0-nvidia-gb300-0 | 0.011014 | 3.52322e-05 / 0.011014 / 0 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| Gemm | 87359 | 7.73897 | 0.0234424 / 7.73897 / 0 |
| StridedGemm | 82525 | 3.22878 | 0.00775695 / 3.22878 / 0 |
| Broadcast | 1488 | 1.50066 | 0 / 0 / 1.50066 |
| BatchedOutputReduce | 744 | 0.755851 | 1.49324e-05 / 0 / 0.755851 |
| Gather | 552 | 0.565189 | 0 / 0 / 0.565189 |
| Scatter | 552 | 0.565189 | 0 / 0 / 0.565189 |
| Embedding | 1 | 0.293603 | 0 / 0.293603 / 0 |
| CostOp | 1221 | 0.154232 | 0.00841137 / 0.154232 / 0 |
| KimiK3DeltaAttn | 552 | 0.0343454 | 0.000320509 / 0.0343454 / 0 |
| KimiK3DeltaAttnStateStore | 552 | 0.0296755 | 0 / 0.0296755 / 0 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| unavailable | 7 | 0.587315 | 0.000939968 / 0.587315 / 1.04167e-08 |
| 0 | 158 | 0.188117 | 0.000473334 / 0.147477 / 0.0406394 |
| 85 | 1959 | 0.163657 | 0.00035293 / 0.122801 / 0.0408624 |
| 86 | 1959 | 0.163657 | 0.00035293 / 0.122801 / 0.0408624 |
| 88 | 1959 | 0.163657 | 0.00035293 / 0.122801 / 0.0408624 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 1488 | 1.50066 | 0.0113971 | 0.0113971 |
| BatchedOutputReduce | 744 | 0.755851 | 0.010666 | 0.010666 |
| Gather | 552 | 0.565189 | 0.013566 | 0.0118702 |
| Scatter | 552 | 0.565189 | 0.013566 | 0.0118702 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 0.0234424 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: Gemm, 7.73897 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 1.50066 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
