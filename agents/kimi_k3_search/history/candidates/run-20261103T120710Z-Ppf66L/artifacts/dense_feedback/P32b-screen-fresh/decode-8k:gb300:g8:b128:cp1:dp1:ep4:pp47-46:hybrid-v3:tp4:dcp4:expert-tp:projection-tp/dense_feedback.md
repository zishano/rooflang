# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=128; parallel_family=hybrid; cp=1; dp=1; ep=4; pp=2; pp_partition=[47, 46]; attn_tp=4; attn_dp=1; dcp=4; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 57.5575 |
| state_ready_ms | 57.5575 |
| tokens_per_s_user | 17.3739 |
| tokens_per_s_gpu | 277.983 |
| tokens_per_s_user_state_ready | 17.3739 |
| tokens_per_s_gpu_state_ready | 277.983 |
| tokens_per_s_user_overlapped | 14.734 |
| tokens_per_s_gpu_overlapped | 471.489 |
| peak_hbm_gb_overlapped | 216.886 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 211.261 |
| peak_dram_gb | 5.12e-07 |
| simulator_measured_total_ms | 57.5575 |
| measurement_start_ms | 3205.95 |
| measured_operator_work_ms | 227.785 |
| operator_count | 344548 |
| measured_operator_count | 343610 |
| layer_assignment_coverage | 0.999962 |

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
| n0-nvidia-gb300-0 | 211.261 | 201.646 | {'attention_state': 5624561664.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 210.491 | 200.885 | {'attention_state': 5624561664.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 210.491 | 200.885 | {'attention_state': 5624561664.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 210.491 | 200.885 | {'attention_state': 5624561664.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 209.542 | 200.269 | {'attention_state': 5596250112.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 208.739 | 199.477 | {'attention_state': 5596250112.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 208.739 | 199.477 | {'attention_state': 5596250112.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 208.739 | 199.477 | {'attention_state': 5596250112.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 344142 / Gemm | unavailable | n0-nvidia-gb300-4 | 0.0749404 | 0.0300648 / 0.0749404 / 0 |
| 344143 / Gemm | unavailable | n0-nvidia-gb300-5 | 0.0749404 | 0.0300648 / 0.0749404 / 0 |
| 344144 / Gemm | unavailable | n0-nvidia-gb300-6 | 0.0749404 | 0.0300648 / 0.0749404 / 0 |
| 344145 / Gemm | unavailable | n0-nvidia-gb300-7 | 0.0749404 | 0.0300648 / 0.0749404 / 0 |
| 1025 / Embedding | unavailable | n0-nvidia-gb300-0 | 0.0734577 | 0 / 0.0734577 / 0 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 330676 | 185.154 | 1.90729 / 185.154 / 0 |
| Gemm | 3748 | 18.8429 | 2.72403 / 18.8429 / 0 |
| KimiK3DeltaAttn | 276 | 3.94898 | 0.0410251 / 3.94898 / 0 |
| KimiK3DeltaAttnStateStore | 276 | 3.79847 | 0 / 3.79847 / 0 |
| Broadcast | 1308 | 2.87504 | 0 / 0 / 2.87504 |
| BatchedOutputReduce | 836 | 2.54052 | 0.00092044 / 0 / 2.54052 |
| AllToAll | 96 | 2.1132 | 0 / 0 / 2.1132 |
| Gather | 652 | 1.50135 | 0 / 0 / 1.50135 |
| Scatter | 644 | 1.34742 | 0 / 0 / 1.34742 |
| AllGather | 96 | 1.22846 | 0 / 0 / 1.22846 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 3739 | 2.59342 | 0.0779835 / 2.19538 / 0.398038 |
| 85 | 3733 | 2.47301 | 0.0451821 / 2.38 / 0.0930113 |
| 86 | 3733 | 2.47301 | 0.0451821 / 2.38 / 0.0930113 |
| 88 | 3733 | 2.47301 | 0.0451821 / 2.38 / 0.0930113 |
| 89 | 3733 | 2.47301 | 0.0451821 / 2.38 / 0.0930113 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Broadcast | 1308 | 2.87504 | 1.41034 | 1.41034 |
| BatchedOutputReduce | 836 | 2.54052 | 1.53407 | 1.53407 |
| AllToAll | 96 | 2.1132 | 2.42064 | 1.81548 |
| Gather | 652 | 1.50135 | 1.01922 | 0.764412 |
| Scatter | 644 | 1.34742 | 0.844104 | 0.633078 |
| AllGather | 96 | 1.22846 | 1.35895 | 1.01922 |
| ExpertPartialReduce | 368 | 0.743157 | 0.337641 | 0.337641 |
| Send | 4 | 0.024389 | 0.0183501 | 0.0183501 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 2.72403 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 185.154 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Broadcast, 2.87504 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
