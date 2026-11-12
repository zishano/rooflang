# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=128; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 31.8735 |
| state_ready_ms | 31.8735 |
| tokens_per_s_user | 31.374 |
| tokens_per_s_gpu | 501.984 |
| tokens_per_s_user_state_ready | 31.374 |
| tokens_per_s_gpu_state_ready | 501.984 |
| tokens_per_s_user_overlapped | 33.7587 |
| tokens_per_s_gpu_overlapped | 540.14 |
| peak_hbm_gb_overlapped | 207.467 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 207.467 |
| peak_dram_gb | 5.12e-07 |
| simulator_measured_total_ms | 31.8735 |
| measurement_start_ms | 3205.95 |
| measured_operator_work_ms | 223.316 |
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
| n0-nvidia-gb300-0 | 202.402 | 192.946 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 195.311 | 185.873 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 195.311 | 185.873 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 195.311 | 185.873 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 195.311 | 185.873 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 195.311 | 185.873 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 200.038 | 190.6 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 207.467 | 198.029 | {'attention_state': 5610405888.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 2224 / StridedGemm | 0 | n0-nvidia-gb300-0 | 0.0618697 | 0.0248034 / 0.0618697 / 0 |
| 98863 / Gather | 92 | n0-nvidia-gb300-0 | 0.041778 | 0 / 0 / 0.041778 |
| 98863 / Gather | 92 | n0-nvidia-gb300-1 | 0.041778 | 0 / 0 / 0.041778 |
| 98863 / Gather | 92 | n0-nvidia-gb300-2 | 0.041778 | 0 / 0 / 0.041778 |
| 98863 / Gather | 92 | n0-nvidia-gb300-3 | 0.041778 | 0 / 0 / 0.041778 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| CostOp | 83937 | 185.56 | 2.15042 / 185.56 / 0.187579 |
| Gemm | 4842 | 7.22886 | 2.482 / 7.22886 / 0.187579 |
| AllToAll | 192 | 4.8988 | 0 / 0 / 4.8988 |
| KimiK3DeltaAttn | 552 | 3.93816 | 0.0410251 / 3.93816 / 0 |
| KimiK3DeltaAttnStateStore | 552 | 3.79847 | 0 / 3.79847 / 0 |
| Broadcast | 1504 | 3.14124 | 0 / 0 / 3.14124 |
| AllGather | 192 | 2.83441 | 0 / 0 / 2.83441 |
| Gather | 568 | 2.5967 | 0 / 0 / 2.5967 |
| BatchedOutputReduce | 744 | 2.26094 | 0.00191134 / 0 / 2.26094 |
| Scatter | 552 | 2.24021 | 0 / 0 / 2.24021 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 92 | 1070 | 2.97003 | 0.0780111 / 2.19891 / 0.775531 |
| 87 | 1054 | 2.61149 | 0.0780111 / 2.19891 / 0.416996 |
| 91 | 1054 | 2.61149 | 0.0780111 / 2.19891 / 0.416996 |
| 75 | 1054 | 2.61103 | 0.0780008 / 2.19845 / 0.416996 |
| 79 | 1054 | 2.61103 | 0.0780008 / 2.19845 / 0.416996 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| AllToAll | 192 | 4.8988 | 4.84128 | 4.23612 |
| Broadcast | 1504 | 3.14124 | 1.47352 | 1.47352 |
| AllGather | 192 | 2.83441 | 2.71791 | 2.37817 |
| Gather | 568 | 2.5967 | 2.08667 | 1.82583 |
| BatchedOutputReduce | 744 | 2.26094 | 1.36525 | 1.36525 |
| Scatter | 552 | 2.24021 | 1.73644 | 1.51939 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Fixed strategy match: True; evaluation version match: True.

Configuration changes: none.

Missing configuration metadata: {'baseline': [], 'candidate': []}.

| Metric | Baseline | Candidate | Change % |
|---|---:|---:|---:|
| latency_ms | 34.3118 | 31.8735 | -7.10615 |
| state_ready_ms | 34.3118 | 31.8735 | -7.10615 |
| tokens_per_s_user | 29.1445 | 31.374 | 7.64975 |
| tokens_per_s_gpu | 466.312 | 501.984 | 7.64975 |
| tokens_per_s_user_state_ready | 29.1445 | 31.374 | 7.64975 |
| tokens_per_s_gpu_state_ready | 466.312 | 501.984 | 7.64975 |
| tokens_per_s_user_overlapped | 31.4679 | 33.7587 | 7.27986 |
| tokens_per_s_gpu_overlapped | 503.486 | 540.14 | 7.27986 |
| peak_hbm_gb_overlapped | 223.419 | 207.467 | -7.13989 |
| memory_feasible_overlapped | 1 | 1 | 0 |
| peak_hbm_gb | 223.419 | 207.467 | -7.13989 |
| peak_dram_gb | 5.12e-07 | 5.12e-07 | 0 |

Largest type changes (candidate minus baseline; cumulative work):
- CostOp: count +82140, elapsed +179.971 ms, network service 0.187579 ms, memory service 179.971 ms.
- StridedGemm: count -82432, elapsed -120.873 ms, network service 0.187579 ms, memory service -120.873 ms.
- Gemm: count -82517, elapsed -61.2246 ms, network service 0.187579 ms, memory service -61.2246 ms.
- Gather: count +16, elapsed +0.356496 ms, network service 0.356496 ms, memory service 0 ms.
- TokenDispatch: count +0, elapsed +0.214825 ms, network service 0 ms, memory service -0.0105513 ms.

Graph/layout/placement signatures: 84068 added, 167306 removed; edge count delta -83444. Signature changes indicate graph/layout/placement changes, not proven per-operator correspondence or mathematical equivalence.

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 2.482 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: CostOp, 185.56 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: AllToAll, 4.8988 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
