# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-16k; seq_prefill=16384; batch_size=512; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 49.8458 |
| state_ready_ms | 49.8458 |
| tokens_per_s_user | 20.0619 |
| tokens_per_s_gpu | 1283.96 |
| tokens_per_s_user_state_ready | 20.0619 |
| tokens_per_s_gpu_state_ready | 1283.96 |
| tokens_per_s_user_overlapped | 25.179 |
| tokens_per_s_gpu_overlapped | 1611.46 |
| peak_hbm_gb_overlapped | 262.15 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 262.15 |
| peak_dram_gb | 2.048e-06 |
| simulator_measured_total_ms | 49.8458 |
| measurement_start_ms | 16965.4 |
| measured_operator_work_ms | 380.252 |
| operator_count | 687728 |
| measured_operator_count | 685688 |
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
| n0-nvidia-gb300-0 | 262.15 | 217.078 | {'attention_state': 29689380864.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 260.524 | 215.524 | {'attention_state': 29689380864.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 260.524 | 215.524 | {'attention_state': 29689380864.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 260.524 | 215.524 | {'attention_state': 29689380864.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 260.524 | 215.524 | {'attention_state': 29689380864.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 260.524 | 215.524 | {'attention_state': 29689380864.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 260.524 | 215.524 | {'attention_state': 29689380864.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 260.524 | 215.524 | {'attention_state': 29689380864.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 686957 / Gather | 92 | n0-nvidia-gb300-0 | 0.164112 | 0 / 0 / 0.164112 |
| 686957 / Gather | 92 | n0-nvidia-gb300-1 | 0.164112 | 0 / 0 / 0.164112 |
| 686957 / Gather | 92 | n0-nvidia-gb300-2 | 0.164112 | 0 / 0 / 0.164112 |
| 686957 / Gather | 92 | n0-nvidia-gb300-3 | 0.164112 | 0 / 0 / 0.164112 |
| 686957 / Gather | 92 | n0-nvidia-gb300-4 | 0.164112 | 0 / 0 / 0.164112 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 661352 | 213.831 | 11.8774 / 213.831 / 0 |
| Gemm | 7356 | 37.641 | 10.8961 / 37.4742 / 0 |
| AllToAll | 192 | 19.0192 | 0 / 0 / 19.0192 |
| KimiK3DeltaAttn | 552 | 15.7671 | 0.164101 / 15.7671 / 0 |
| BatchedOutputReduce | 1672 | 15.3081 | 0.0171815 / 0 / 15.3081 |
| KimiK3DeltaAttnStateStore | 552 | 15.1939 | 0 / 15.1939 / 0 |
| Broadcast | 2616 | 15.1523 | 0 / 0 / 15.1523 |
| AllGather | 192 | 10.7616 | 0 / 0 / 10.7616 |
| Gather | 1304 | 9.23123 | 0 / 0 / 9.23123 |
| Scatter | 1288 | 7.85325 | 0 / 0 / 7.85325 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 7459 | 6.47547 | 0.489264 / 3.28162 / 3.19386 |
| 87 | 7443 | 5.08933 | 0.489264 / 3.28162 / 1.80772 |
| 91 | 7443 | 5.08933 | 0.489264 / 3.28162 / 1.80772 |
| 75 | 7443 | 5.0875 | 0.489222 / 3.27978 / 1.80772 |
| 79 | 7443 | 5.0875 | 0.489222 / 3.27978 / 1.80772 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| AllToAll | 192 | 19.0192 | 19.3651 | 16.9445 |
| BatchedOutputReduce | 1672 | 15.3081 | 12.2725 | 12.2725 |
| Broadcast | 2616 | 15.1523 | 11.2827 | 11.2827 |
| AllGather | 192 | 10.7616 | 10.8716 | 9.51268 |
| Gather | 1304 | 9.23123 | 8.15373 | 7.13451 |
| Scatter | 1288 | 7.85325 | 6.75283 | 5.90873 |
| ExpertPartialReduce | 736 | 3.73726 | 2.70113 | 2.70113 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: CostOp, 11.8774 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 213.831 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: AllToAll, 19.0192 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
