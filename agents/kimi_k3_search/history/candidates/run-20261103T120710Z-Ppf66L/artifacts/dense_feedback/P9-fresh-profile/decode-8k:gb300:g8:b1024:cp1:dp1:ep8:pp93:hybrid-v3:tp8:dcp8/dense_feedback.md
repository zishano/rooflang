# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=1024; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 82.1064 |
| state_ready_ms | 82.1064 |
| tokens_per_s_user | 12.1793 |
| tokens_per_s_gpu | 1558.95 |
| tokens_per_s_user_state_ready | 12.1793 |
| tokens_per_s_gpu_state_ready | 1558.95 |
| tokens_per_s_user_overlapped | 14.8751 |
| tokens_per_s_gpu_overlapped | 1904.01 |
| peak_hbm_gb_overlapped | 268.594 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 268.594 |
| peak_dram_gb | 4.096e-06 |
| simulator_measured_total_ms | 82.1064 |
| measurement_start_ms | 25647.6 |
| measured_operator_work_ms | 446.679 |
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
| n0-nvidia-gb300-0 | 268.594 | 192.946 | {'attention_state': 44883247104.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 263.813 | 188.31 | {'attention_state': 44883247104.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 263.894 | 188.391 | {'attention_state': 44883247104.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 263.762 | 188.259 | {'attention_state': 44883247104.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 263.762 | 188.259 | {'attention_state': 44883247104.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 263.762 | 188.259 | {'attention_state': 44883247104.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 263.762 | 188.259 | {'attention_state': 44883247104.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 263.762 | 188.259 | {'attention_state': 44883247104.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 98863 / Gather | 92 | n0-nvidia-gb300-0 | 0.327224 | 0 / 0 / 0.327224 |
| 98863 / Gather | 92 | n0-nvidia-gb300-1 | 0.327224 | 0 / 0 / 0.327224 |
| 98863 / Gather | 92 | n0-nvidia-gb300-2 | 0.327224 | 0 / 0 / 0.327224 |
| 98863 / Gather | 92 | n0-nvidia-gb300-3 | 0.327224 | 0 / 0 / 0.327224 |
| 98863 / Gather | 92 | n0-nvidia-gb300-4 | 0.327224 | 0 / 0 / 0.327224 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 83937 | 215.35 | 17.2034 / 214.426 / 1.50063 |
| AllToAll | 192 | 37.8464 | 0 / 0 / 37.8464 |
| KimiK3DeltaAttn | 552 | 31.48 | 0.328201 / 31.48 / 0 |
| KimiK3DeltaAttnStateStore | 552 | 30.3877 | 0 / 30.3877 / 0 |
| Gemm | 4842 | 22.2449 | 19.856 / 15.4116 / 1.50063 |
| AllGather | 192 | 21.3313 | 0 / 0 / 21.3313 |
| Gather | 568 | 16.7976 | 0 / 0 / 16.7976 |
| Broadcast | 1504 | 14.6019 | 0 / 0 / 14.6019 |
| Scatter | 552 | 14.0577 | 0 / 0 / 14.0577 |
| BatchedOutputReduce | 744 | 12.8795 | 0.0152908 / 0 / 12.8795 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 1070 | 9.25907 | 0.624089 / 3.41419 / 5.81225 |
| 87 | 1054 | 6.50279 | 0.624089 / 3.41419 / 3.05597 |
| 91 | 1054 | 6.50279 | 0.624089 / 3.41419 / 3.05597 |
| 75 | 1054 | 6.49912 | 0.624007 / 3.41052 / 3.05597 |
| 79 | 1054 | 6.49912 | 0.624007 / 3.41052 / 3.05597 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| AllToAll | 192 | 37.8464 | 38.7302 | 33.8889 |
| AllGather | 192 | 21.3313 | 21.7433 | 19.0254 |
| Gather | 568 | 16.7976 | 16.6933 | 14.6067 |
| Broadcast | 1504 | 14.6019 | 11.7881 | 11.7881 |
| Scatter | 552 | 14.0577 | 13.8915 | 12.1551 |
| BatchedOutputReduce | 744 | 12.8795 | 10.922 | 10.922 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 19.856 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 214.426 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: AllToAll, 37.8464 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
- Baseline profile unavailable: /workspace/artifacts/dense_feedback/final-P7/decode-8k:gb300:g8:b1024:cp1:dp1:ep8:pp93:hybrid-v3:tp8:dcp8/profile.json
