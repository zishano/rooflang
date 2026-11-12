# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=512; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 52.7247 |
| state_ready_ms | 52.7247 |
| tokens_per_s_user | 18.9664 |
| tokens_per_s_gpu | 1213.85 |
| tokens_per_s_user_state_ready | 18.9664 |
| tokens_per_s_gpu_state_ready | 1213.85 |
| tokens_per_s_user_overlapped | 22.1604 |
| tokens_per_s_gpu_overlapped | 1418.27 |
| peak_hbm_gb_overlapped | 235.78 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 235.78 |
| peak_dram_gb | 2.048e-06 |
| simulator_measured_total_ms | 52.7247 |
| measurement_start_ms | 12823.8 |
| measured_operator_work_ms | 316.608 |
| operator_count | 99634 |
| measured_operator_count | 97594 |
| layer_assignment_coverage | 0.999785 |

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
| n0-nvidia-gb300-0 | 230.77 | 192.946 | {'attention_state': 22441623552.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 223.625 | 185.873 | {'attention_state': 22441623552.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 223.625 | 185.873 | {'attention_state': 22441623552.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 223.625 | 185.873 | {'attention_state': 22441623552.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 223.625 | 185.873 | {'attention_state': 22441623552.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 223.625 | 185.873 | {'attention_state': 22441623552.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 228.352 | 190.6 | {'attention_state': 22441623552.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 235.78 | 198.029 | {'attention_state': 22441623552.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 98863 / Gather | 92 | n0-nvidia-gb300-0 | 0.164112 | 0 / 0 / 0.164112 |
| 98863 / Gather | 92 | n0-nvidia-gb300-1 | 0.164112 | 0 / 0 / 0.164112 |
| 98863 / Gather | 92 | n0-nvidia-gb300-2 | 0.164112 | 0 / 0 / 0.164112 |
| 98863 / Gather | 92 | n0-nvidia-gb300-3 | 0.164112 | 0 / 0 / 0.164112 |
| 98863 / Gather | 92 | n0-nvidia-gb300-4 | 0.164112 | 0 / 0 / 0.164112 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 83937 | 198.098 | 8.60169 / 197.931 / 0.750314 |
| AllToAll | 192 | 19.0192 | 0 / 0 / 19.0192 |
| KimiK3DeltaAttn | 552 | 15.7418 | 0.164101 / 15.7418 / 0 |
| KimiK3DeltaAttnStateStore | 552 | 15.1939 | 0 / 15.1939 / 0 |
| Gemm | 4842 | 11.943 | 9.92802 / 10.7358 / 0.750314 |
| AllGather | 192 | 10.7616 | 0 / 0 / 10.7616 |
| Gather | 568 | 8.68281 | 0 / 0 / 8.68281 |
| Broadcast | 1504 | 8.05296 | 0 / 0 / 8.05296 |
| Scatter | 552 | 7.30483 | 0 / 0 / 7.30483 |
| BatchedOutputReduce | 744 | 6.81176 | 0.00764538 / 0 / 6.81176 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 1070 | 5.64703 | 0.312044 / 2.71974 / 2.93412 |
| 87 | 1054 | 4.26089 | 0.312044 / 2.71974 / 1.54798 |
| 91 | 1054 | 4.26089 | 0.312044 / 2.71974 / 1.54798 |
| 75 | 1054 | 4.25906 | 0.312003 / 2.71791 / 1.54798 |
| 79 | 1054 | 4.25906 | 0.312003 / 2.71791 / 1.54798 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| AllToAll | 192 | 19.0192 | 19.3651 | 16.9445 |
| AllGather | 192 | 10.7616 | 10.8716 | 9.51268 |
| Gather | 568 | 8.68281 | 8.34666 | 7.30333 |
| Broadcast | 1504 | 8.05296 | 5.89406 | 5.89406 |
| Scatter | 552 | 7.30483 | 6.94577 | 6.07755 |
| BatchedOutputReduce | 744 | 6.81176 | 5.46098 | 5.46098 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Fixed strategy match: True; evaluation version match: True.

Configuration changes: none.

Missing configuration metadata: {'baseline': [], 'candidate': []}.

| Metric | Baseline | Candidate | Change % |
|---|---:|---:|---:|
| latency_ms | 56.9955 | 52.7247 | -7.49325 |
| state_ready_ms | 56.9955 | 52.7247 | -7.49325 |
| tokens_per_s_user | 17.5452 | 18.9664 | 8.10023 |
| tokens_per_s_gpu | 1122.9 | 1213.85 | 8.10023 |
| tokens_per_s_user_state_ready | 17.5452 | 18.9664 | 8.10023 |
| tokens_per_s_gpu_state_ready | 1122.9 | 1213.85 | 8.10023 |
| tokens_per_s_user_overlapped | 20.4066 | 22.1604 | 8.59407 |
| tokens_per_s_gpu_overlapped | 1306.02 | 1418.27 | 8.59407 |
| peak_hbm_gb_overlapped | 251.858 | 235.78 | -6.38357 |
| memory_feasible_overlapped | 1 | 1 | 0 |
| peak_hbm_gb | 251.858 | 235.78 | -6.38357 |
| peak_dram_gb | 2.048e-06 | 2.048e-06 | 0 |

Largest type changes (candidate minus baseline; cumulative work):
- CostOp: count +82140, elapsed +175.855 ms, network service 0.750314 ms, memory service 175.688 ms.
- StridedGemm: count -82432, elapsed -121.792 ms, network service 0.750314 ms, memory service -121.877 ms.
- Gemm: count -82517, elapsed -61.9586 ms, network service 0.750314 ms, memory service -62.3186 ms.
- Gather: count +16, elapsed +1.37798 ms, network service 1.37798 ms, memory service 0 ms.
- ElementwiseOp: count -184, elapsed -0.506462 ms, network service 0 ms, memory service -0.506462 ms.

Graph/layout/placement signatures: 84069 added, 167307 removed; edge count delta -83444. Signature changes indicate graph/layout/placement changes, not proven per-operator correspondence or mathematical equivalence.

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 9.92802 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 197.931 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: AllToAll, 19.0192 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
