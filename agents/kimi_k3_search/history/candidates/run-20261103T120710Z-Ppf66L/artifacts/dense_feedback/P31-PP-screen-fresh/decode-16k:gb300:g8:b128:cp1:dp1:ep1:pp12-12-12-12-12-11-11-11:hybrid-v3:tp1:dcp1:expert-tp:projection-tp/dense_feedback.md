# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-16k; seq_prefill=16384; batch_size=128; parallel_family=hybrid; cp=1; dp=1; ep=1; pp=8; pp_partition=[12, 12, 12, 12, 12, 11, 11, 11]; attn_tp=1; attn_dp=1; dcp=1; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 202.566 |
| state_ready_ms | 202.566 |
| tokens_per_s_user | 4.93665 |
| tokens_per_s_gpu | 78.9864 |
| tokens_per_s_user_state_ready | 4.93665 |
| tokens_per_s_gpu_state_ready | 78.9864 |
| tokens_per_s_user_overlapped | 2.38502 |
| tokens_per_s_gpu_overlapped | 305.282 |
| peak_hbm_gb_overlapped | 261.05 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 207.937 |
| peak_dram_gb | 5.12e-07 |
| simulator_measured_total_ms | 202.566 |
| measurement_start_ms | 4241.34 |
| measured_operator_work_ms | 202.652 |
| operator_count | 85792 |
| measured_operator_count | 85537 |
| layer_assignment_coverage | 0.999918 |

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
| n0-nvidia-gb300-0 | 195.045 | 183.447 | {'attention_state': 7587495936.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 207.937 | 196.341 | {'attention_state': 7587495936.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 207.937 | 196.341 | {'attention_state': 7587495936.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 207.937 | 196.341 | {'attention_state': 7587495936.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 207.937 | 196.341 | {'attention_state': 7587495936.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 190.502 | 180.139 | {'attention_state': 6379536384.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 190.619 | 179.926 | {'attention_state': 7147094016.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 193.107 | 182.063 | {'attention_state': 7914651648.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 85672 / Gemm | unavailable | n0-nvidia-gb300-7 | 0.299074 | 0.120259 / 0.299074 / 0 |
| 256 / Embedding | unavailable | n0-nvidia-gb300-0 | 0.293831 | 0 / 0.293831 / 0 |
| 2163 / CostOp | 3 | n0-nvidia-gb300-0 | 0.155916 | 0.0884227 / 0.155916 / 0 |
| 5870 / CostOp | 7 | n0-nvidia-gb300-0 | 0.155916 | 0.0884227 / 0.155916 / 0 |
| 9577 / CostOp | 11 | n0-nvidia-gb300-0 | 0.155916 | 0.0884227 / 0.155916 / 0 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 82737 | 185.885 | 3.20967 / 185.885 / 0 |
| Gemm | 950 | 6.49631 | 2.482 / 6.49631 / 0 |
| KimiK3DeltaAttn | 69 | 3.93816 | 0.0410251 / 3.93816 / 0 |
| KimiK3DeltaAttnStateStore | 69 | 3.79847 | 0 / 3.79847 / 0 |
| StridedGemm | 93 | 1.11405 | 0.439697 / 1.11405 / 0 |
| Embedding | 1 | 0.293831 | 0 / 0.293831 / 0 |
| AttnRes | 186 | 0.273165 | 0.00514988 / 0.273165 / 0 |
| TokenDispatch | 92 | 0.184648 | 1.26616e-05 / 0.184648 / 0 |
| TokenCombine | 92 | 0.179372 | 0.000540226 / 0.179372 / 0 |
| Send | 28 | 0.170723 | 0 / 0 / 0.170723 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 71 | 933 | 2.24368 | 0.122105 / 2.21114 / 0.0325446 |
| 82 | 933 | 2.22261 | 0.0451428 / 2.18599 / 0.0366224 |
| 60 | 934 | 2.21308 | 0.045127 / 2.18461 / 0.0284668 |
| 87 | 929 | 2.21206 | 0.122126 / 2.21206 / 0 |
| 91 | 929 | 2.21206 | 0.122126 / 2.21206 / 0 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| Send | 28 | 0.170723 | 0.128451 | 0.128451 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: CostOp, 3.20967 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 185.885 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: Send, 0.170723 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
