# RoofLang Dense Feedback

## 1. Experiment Configuration

Status: ok; detail: simulation_result_and_placement.

model=kimi_k3; hardware=gb300; n_gpus=8; stage=decode; workload=decode-8k; seq_prefill=8192; batch_size=128; parallel_family=hybrid; cp=1; dp=1; ep=8; pp=1; pp_partition=[93]; attn_tp=8; attn_dp=1; dcp=8; precision=model_defined

Placement and tensor shapes/memory are indexed by operator layout_id in profile.json; logical shard index maps are unavailable.

## 2. Performance Summary

| Metric | Value |
|---|---:|
| latency_ms | 34.3118 |
| state_ready_ms | 34.3118 |
| tokens_per_s_user | 29.1445 |
| tokens_per_s_gpu | 466.312 |
| tokens_per_s_user_state_ready | 29.1445 |
| tokens_per_s_gpu_state_ready | 466.312 |
| tokens_per_s_user_overlapped | 31.4679 |
| tokens_per_s_gpu_overlapped | 503.486 |
| peak_hbm_gb_overlapped | 223.419 |
| memory_feasible_overlapped | 1 |
| peak_hbm_gb | 223.419 |
| peak_dram_gb | 5.12e-07 |
| simulator_measured_total_ms | 34.3118 |
| measurement_start_ms | 3205.95 |
| measured_operator_work_ms | 224.987 |
| operator_count | 182872 |
| measured_operator_count | 180992 |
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
| n0-nvidia-gb300-0 | 223.419 | 213.939 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-1 | 194.746 | 185.286 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-2 | 194.746 | 185.286 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-3 | 194.746 | 185.286 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-4 | 194.746 | 185.286 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-5 | 194.746 | 185.286 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-6 | 194.746 | 185.286 | {'attention_state': 5610405888.0} | unavailable / unavailable |
| n0-nvidia-gb300-7 | 194.746 | 185.286 | {'attention_state': 5610405888.0} | unavailable / unavailable |

## 3. Top Bottlenecks

Cumulative operator durations/service demand may overlap across GPUs/resources; do not sum compute + memory + network to obtain latency.

### Top-5 individual operators

| ID / Type | Layer | Device | Elapsed ms | Compute / Memory / Network service ms |
|---|---|---|---:|---|
| 182101 / Gemm | unavailable | n0-nvidia-gb300-0 | 0.299074 | 0.120259 / 0.299074 / 0 |
| 2041 / Embedding | unavailable | n0-nvidia-gb300-0 | 0.293831 | 0 / 0.293831 / 0 |
| 2201 / StridedGemm | 0 | n0-nvidia-gb300-0 | 0.0618697 | 0.0248034 / 0.0618697 / 0 |
| 2202 / Gemm | 0 | n0-nvidia-gb300-0 | 0.0315902 | 0.0124017 / 0.0315902 / 0 |
| 6191 / AllToAll | 3 | n0-nvidia-gb300-0 | 0.0255146 | 0 / 0 / 0.0255146 |

### Operator type totals (top 10)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| StridedGemm | 82525 | 121.966 | 0.992889 / 121.966 / 0 |
| Gemm | 87359 | 68.4534 | 3.00062 / 68.4534 / 0 |
| CostOp | 1797 | 5.58898 | 1.07848 / 5.58898 / 0 |
| AllToAll | 192 | 4.8988 | 0 / 0 / 4.8988 |
| KimiK3DeltaAttn | 552 | 3.93816 | 0.0410251 / 3.93816 / 0 |
| KimiK3DeltaAttnStateStore | 552 | 3.79847 | 0 / 3.79847 / 0 |
| Broadcast | 1488 | 3.10892 | 0 / 0 / 3.10892 |
| AllGather | 192 | 2.83441 | 0 / 0 / 2.83441 |
| BatchedOutputReduce | 744 | 2.26094 | 0.00191134 / 0 / 2.26094 |
| Gather | 552 | 2.24021 | 0 / 0 / 2.24021 |

### Layer totals (top 5)

| Group | Count | Cumulative work ms | Compute / Memory / Network service ms |
|---|---:|---:|---|
| 87 | 1978 | 2.68988 | 0.0780111 / 2.27975 / 0.410879 |
| 91 | 1978 | 2.68988 | 0.0780111 / 2.27975 / 0.410879 |
| 92 | 1978 | 2.68988 | 0.0780111 / 2.27975 / 0.410879 |
| 75 | 1978 | 2.68942 | 0.0780008 / 2.27929 / 0.410879 |
| 79 | 1978 | 2.68942 | 0.0780008 / 2.27929 / 0.410879 |

### Communication

| Type | Count | Cumulative elapsed ms | Logical payload GB | Algorithm transferred GB |
|---|---:|---:|---:|---:|
| AllToAll | 192 | 4.8988 | 4.84128 | 4.23612 |
| Broadcast | 1488 | 3.10892 | 1.45883 | 1.45883 |
| AllGather | 192 | 2.83441 | 2.71791 | 2.37817 |
| BatchedOutputReduce | 744 | 2.26094 | 1.36525 | 1.36525 |
| Gather | 552 | 2.24021 | 1.73644 | 1.51939 |
| Scatter | 552 | 2.24021 | 1.73644 | 1.51939 |

logical_payload_bytes/algorithm transferred_bytes per kernel; not actual per-link traffic under contention.

## 4. Baseline Comparison

Baseline: unavailable (single candidate analysis).

## 5. Diagnosis

- Observed compute demand hotspot: Gemm, 3.00062 cumulative ms. Hypothesis for next experiment: inspect the dominant arithmetic path; preserve mathematical work and precision; critical-path benefit is unproven.
- Observed memory demand hotspot: StridedGemm, 121.966 cumulative ms. Hypothesis for next experiment: inspect repeated weight/input reads and same-device intermediate traffic; critical-path benefit is unproven.
- Observed elapsed network work hotspot: AllToAll, 4.8988 cumulative ms. Hypothesis for next experiment: inspect collective payloads, repeated identical collectives and data placement; critical-path benefit is unproven.

Limitations:
- Service times and overlapping operator durations are not additive wall time.
- Top operators/layers rank cumulative work, not proven critical-path impact.
- No exact timeline/critical-path analysis or automatic causal proof in V0.1.
- Tensor shape/placement does not prove logical shard index equivalence.
- Measured operator work covers measurement_start to simulation completion, including required post-output work; original latency keeps its existing endpoint.
- Activation/workspace peaks and exact KV/state index maps are unavailable; static footprints must not be subtracted from the total to invent them.
