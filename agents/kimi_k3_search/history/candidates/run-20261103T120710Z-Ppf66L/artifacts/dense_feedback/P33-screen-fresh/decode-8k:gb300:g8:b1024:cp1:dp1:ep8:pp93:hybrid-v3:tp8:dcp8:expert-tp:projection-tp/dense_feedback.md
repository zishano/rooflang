# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=1024; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 70.0438 |
| state_ready_ms | 70.0438 |
| tokens_per_s_user | 14.2768 |
| tokens_per_s_gpu | 1827.43 |
| tokens_per_s_user_state_ready | 14.2768 |
| tokens_per_s_gpu_state_ready | 1827.43 |
| tokens_per_s_user_overlapped | 20.0314 |
| tokens_per_s_gpu_overlapped | 2564.02 |
| peak_hbm_gb_overlapped | 269.76 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 269.76 |
| peak_dram_gb | 4.096e-06 |
| simulator_measured_total_ms | 70.0438 |
| measurement_start_ms | 25647.6 |
| measured_operator_work_ms | 513.573 |
| operator_count | 688004 |
| measured_operator_count | 686125 |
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
| n0-nvidia-gb300-0 | 269.76 | 194.112 | {'attention_state': 44883247104.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 267.996 | 192.493 | {'attention_state': 44883247104.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 267.996 | 192.493 | {'attention_state': 44883247104.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 267.996 | 192.493 | {'attention_state': 44883247104.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 268.061 | 192.558 | {'attention_state': 44883247104.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 267.996 | 192.493 | {'attention_state': 44883247104.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 267.996 | 192.493 | {'attention_state': 44883247104.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 267.996 | 192.493 | {'attention_state': 44883247104.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 687233 / Gather | 92 | n0-nvidia-gb300-0 | 0.327224 | 0 / 0 / 0.327224 |
| 687233 / Gather | 92 | n0-nvidia-gb300-1 | 0.327224 | 0 / 0 / 0.327224 |
| 687233 / Gather | 92 | n0-nvidia-gb300-2 | 0.327224 | 0 / 0 / 0.327224 |
| 687233 / Gather | 92 | n0-nvidia-gb300-3 | 0.327224 | 0 / 0 / 0.327224 |
| 687233 / Gather | 92 | n0-nvidia-gb300-4 | 0.327224 | 0 / 0 / 0.327224 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 660938 | 232.321 | 15.2661 / 232.321 / 0 |
| AllToAll | 192 | 37.8464 | 0 / 0 / 37.8464 |
| BatchedOutputReduce | 2224 | 33.9982 | 0.0367941 / 0 / 33.9982 |
| Broadcast | 3720 | 33.3749 | 0 / 0 / 33.3749 |
| KimiK3DeltaAttn | 552 | 31.4836 | 0.328201 / 31.4836 / 0 |
| KimiK3DeltaAttnStateStore | 552 | 30.3877 | 0 / 30.3877 / 0 |
| Gemm | 6942 | 23.1554 | 21.7922 / 20.7669 / 0 |
| AllGather | 192 | 21.3313 | 0 / 0 / 21.3313 |
| Gather | 1442 | 16.3318 | 0 / 0 / 16.3318 |
| Scatter | 1426 | 13.5918 | 0 / 0 / 13.5918 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 7460 | 10.2274 | 0.624837 / 3.93395 / 6.26771 |
| 87 | 7444 | 7.47114 | 0.624837 / 3.93395 / 3.51144 |
| 91 | 7444 | 7.47114 | 0.624837 / 3.93395 / 3.51144 |
| 75 | 7444 | 7.46747 | 0.624754 / 3.93028 / 3.51144 |
| 79 | 7444 | 7.46747 | 0.624754 / 3.93028 / 3.51144 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| AllToAll | 192 | 37.8464 | 38.7302 | 33.8889 |
| BatchedOutputReduce | 2224 | 33.9982 | 28.5968 | 28.5968 |
| Broadcast | 3720 | 33.3749 | 26.6894 | 26.6894 |
| AllGather | 192 | 21.3313 | 21.7433 | 19.0254 |
| Gather | 1442 | 16.3318 | 17.1757 | 13.4008 |
| Scatter | 1426 | 13.5918 | 14.3739 | 10.9492 |
| ExpertPartialReduce | 736 | 6.73852 | 5.40226 | 5.40226 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 21.7922 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 232.321 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: AllToAll, 37.8464 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
