# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-16k; seq_prefill=16384; batch_size=1024; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 74.3519 |
| state_ready_ms | 74.3519 |
| tokens_per_s_user | 13.4496 |
| tokens_per_s_gpu | 1721.54 |
| tokens_per_s_user_state_ready | 13.4496 |
| tokens_per_s_gpu_state_ready | 1721.54 |
| tokens_per_s_user_overlapped | 19.515 |
| tokens_per_s_gpu_overlapped | 2497.92 |
| peak_hbm_gb_overlapped | 281.064 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 281.064 |
| peak_dram_gb | 4.096e-06 |
| simulator_measured_total_ms | 74.3519 |
| measurement_start_ms | 33930.7 |
| measured_operator_work_ms | 550.263 |
| operator_count | 687422 |
| measured_operator_count | 685382 |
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
| n0-nvidia-gb300-0 | 281.064 | 190.92 | {'attention_state': 59378761728.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 278.573 | 188.574 | {'attention_state': 59378761728.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 278.573 | 188.574 | {'attention_state': 59378761728.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 278.573 | 188.574 | {'attention_state': 59378761728.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 278.573 | 188.574 | {'attention_state': 59378761728.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 278.573 | 188.574 | {'attention_state': 59378761728.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 278.573 | 188.574 | {'attention_state': 59378761728.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 278.573 | 188.574 | {'attention_state': 59378761728.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 686651 / Gather | 92 | n0-nvidia-gb300-0 | 0.327224 | 0 / 0 / 0.327224 |
| 686651 / Gather | 92 | n0-nvidia-gb300-1 | 0.327224 | 0 / 0 / 0.327224 |
| 686651 / Gather | 92 | n0-nvidia-gb300-2 | 0.327224 | 0 / 0 / 0.327224 |
| 686651 / Gather | 92 | n0-nvidia-gb300-3 | 0.327224 | 0 / 0 / 0.327224 |
| 686651 / Gather | 92 | n0-nvidia-gb300-4 | 0.327224 | 0 / 0 / 0.327224 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 660869 | 246.816 | 23.7547 / 246.816 / 0 |
| BatchedOutputReduce | 2216 | 38.3616 | 0.0455434 / 0 / 38.3616 |
| AllToAll | 192 | 37.8464 | 0 / 0 / 37.8464 |
| Broadcast | 3712 | 37.8187 | 0 / 0 / 37.8187 |
| KimiK3DeltaAttn | 552 | 31.48 | 0.328201 / 31.48 / 0 |
| KimiK3DeltaAttnStateStore | 552 | 30.3877 | 0 / 30.3877 / 0 |
| Gemm | 6866 | 23.6375 | 21.7922 / 19.9698 / 0 |
| Gather | 1304 | 22.7858 | 0 / 0 / 22.7858 |
| AllGather | 192 | 21.3313 | 0 / 0 / 21.3313 |
| Scatter | 1288 | 20.0459 | 0 / 0 / 20.0459 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 7459 | 10.8314 | 0.978527 / 4.53793 / 6.26771 |
| 87 | 7443 | 8.07512 | 0.978527 / 4.53793 / 3.51144 |
| 91 | 7443 | 8.07512 | 0.978527 / 4.53793 / 3.51144 |
| 75 | 7443 | 8.07145 | 0.978445 / 4.53426 / 3.51144 |
| 79 | 7443 | 8.07145 | 0.978445 / 4.53426 / 3.51144 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| BatchedOutputReduce | 2216 | 38.3616 | 32.531 | 32.531 |
| AllToAll | 192 | 37.8464 | 38.7302 | 33.8889 |
| Broadcast | 3712 | 37.8187 | 30.696 | 30.696 |
| Gather | 1304 | 22.7858 | 22.0956 | 19.3336 |
| AllGather | 192 | 21.3313 | 21.7433 | 19.0254 |
| Scatter | 1288 | 20.0459 | 19.2938 | 16.8821 |
| ExpertPartialReduce | 736 | 6.73852 | 5.40226 | 5.40226 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: CostOp, 23.7547 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 246.816 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: BatchedOutputReduce, 38.3616 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
