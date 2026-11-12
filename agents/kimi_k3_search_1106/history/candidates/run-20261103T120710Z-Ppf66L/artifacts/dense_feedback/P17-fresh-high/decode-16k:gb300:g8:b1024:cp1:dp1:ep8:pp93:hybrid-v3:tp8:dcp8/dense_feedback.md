# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-16k; seq_prefill=16384; batch_size=1024; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 86.0943 |
| state_ready_ms | 86.0943 |
| tokens_per_s_user | 11.6152 |
| tokens_per_s_gpu | 1486.74 |
| tokens_per_s_user_state_ready | 11.6152 |
| tokens_per_s_gpu_state_ready | 1486.74 |
| tokens_per_s_user_overlapped | 14.8295 |
| tokens_per_s_gpu_overlapped | 1898.18 |
| peak_hbm_gb_overlapped | 285.2 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 285.2 |
| peak_dram_gb | 4.096e-06 |
| simulator_measured_total_ms | 86.0943 |
| measurement_start_ms | 33930.7 |
| measured_operator_work_ms | 491.852 |
| operator_count | 104510 |
| measured_operator_count | 102470 |
| layer_assignment_coverage | 0.999795 |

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
| n0-nvidia-gb300-0 | 285.2 | 195.056 | {'attention_state': 59378761728.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 277.982 | 187.984 | {'attention_state': 59378761728.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 277.982 | 187.984 | {'attention_state': 59378761728.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 277.982 | 187.984 | {'attention_state': 59378761728.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 277.982 | 187.984 | {'attention_state': 59378761728.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 277.982 | 187.984 | {'attention_state': 59378761728.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 277.982 | 187.984 | {'attention_state': 59378761728.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 277.982 | 187.984 | {'attention_state': 59378761728.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 103739 / Gather | 92 | n0-nvidia-gb300-0 | 0.327224 | 0 / 0 / 0.327224 |
| 103739 / Gather | 92 | n0-nvidia-gb300-1 | 0.327224 | 0 / 0 / 0.327224 |
| 103739 / Gather | 92 | n0-nvidia-gb300-2 | 0.327224 | 0 / 0 / 0.327224 |
| 103739 / Gather | 92 | n0-nvidia-gb300-3 | 0.327224 | 0 / 0 / 0.327224 |
| 103739 / Gather | 92 | n0-nvidia-gb300-4 | 0.327224 | 0 / 0 / 0.327224 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 83937 | 229.846 | 25.692 / 229.09 / 0 |
| AllToAll | 192 | 37.8464 | 0 / 0 / 37.8464 |
| KimiK3DeltaAttn | 552 | 31.48 | 0.328201 / 31.48 / 0 |
| KimiK3DeltaAttnStateStore | 552 | 30.3877 | 0 / 30.3877 / 0 |
| Broadcast | 2240 | 27.3429 | 0 / 0 / 27.3429 |
| BatchedOutputReduce | 1480 | 25.6205 | 0.0304171 / 0 / 25.6205 |
| Gather | 1304 | 22.7858 | 0 / 0 / 22.7858 |
| Gemm | 6130 | 21.6117 | 19.856 / 17.9439 / 0 |
| AllGather | 192 | 21.3313 | 0 / 0 / 21.3313 |
| Scatter | 552 | 14.0577 | 0 / 0 / 14.0577 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 1123 | 10.1965 | 0.977944 / 4.06312 / 6.10538 |
| 87 | 1107 | 7.44023 | 0.977944 / 4.06312 / 3.3491 |
| 91 | 1107 | 7.44023 | 0.977944 / 4.06312 / 3.3491 |
| 75 | 1107 | 7.43656 | 0.977862 / 4.05945 / 3.3491 |
| 79 | 1107 | 7.43656 | 0.977862 / 4.05945 / 3.3491 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| AllToAll | 192 | 37.8464 | 38.7302 | 33.8889 |
| Broadcast | 2240 | 27.3429 | 22.5927 | 22.5927 |
| BatchedOutputReduce | 1480 | 25.6205 | 21.7265 | 21.7265 |
| Gather | 1304 | 22.7858 | 22.0956 | 19.3336 |
| AllGather | 192 | 21.3313 | 21.7433 | 19.0254 |
| Scatter | 552 | 14.0577 | 13.8915 | 12.1551 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: CostOp, 25.692 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 229.09 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: AllToAll, 37.8464 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
