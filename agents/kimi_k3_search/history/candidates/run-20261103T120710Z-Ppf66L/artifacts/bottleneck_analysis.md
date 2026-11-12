# Bottleneck analysis

Raw overlapped metrics are ideal-overlap projections, not executed GPU schedules.

## Observations

Initial ATP8/DCP1 B1: rank0 resident weights 213.939GB versus 185.286GB on rank1. Rank0 loaded weights 36.361GB versus 7.708GB; cumulative device work 5.0195ms versus 1.4106ms. These observations motivate placement and edge-weight sharding; they do not prove a critical path.

## Falsifiable trials

| Candidate | Evidence / action | Expected cost | Counterexample |
|---|---|---|---|
| P1-placement | See hypothesis_ledger.jsonl; fixed workload pairing | Preserve weights, dtype FLOPs, persistent writes and required collectives | larger wait set / network traffic / contract failure |
| P2-placement-embedding | See hypothesis_ledger.jsonl; fixed workload pairing | Preserve weights, dtype FLOPs, persistent writes and required collectives | larger wait set / network traffic / contract failure |
| P3-pack-merge | See hypothesis_ledger.jsonl; fixed workload pairing | Preserve weights, dtype FLOPs, persistent writes and required collectives | larger wait set / network traffic / contract failure |
| P4-moe-join | See hypothesis_ledger.jsonl; fixed workload pairing | Preserve weights, dtype FLOPs, persistent writes and required collectives | larger wait set / network traffic / contract failure |
| P5-full-local-fusion | See hypothesis_ledger.jsonl; fixed workload pairing | Preserve weights, dtype FLOPs, persistent writes and required collectives | larger wait set / network traffic / contract failure |

## Observed per-label demand (cumulative, ms)

/workspace/artifacts/dense_feedback/independent-initial-profile/decode-8k:gb300:g8:b128:cp1:dp1:ep8:pp93:hybrid-v3:tp8:dcp1/operator_labels.csv
- StridedGemm: elapsed 121.96557611483315; input 1521221632.0 bytes; output 1310982144.001286 bytes
- Gemm: elapsed 63.680077108614576; input 2326265856.000635 bytes; output 2412642304.0 bytes
- local_attention: elapsed 14.613626880168871; input 116303855616.0 bytes; output 605159424.0 bytes
- latent_cast: elapsed 0.11324620807170853; input 603979776.0 bytes; output 301989888.0 bytes
- value_project: elapsed 0.06606144011020672; input 301989888.0 bytes; output 75497472.0 bytes
/workspace/artifacts/dense_feedback/initial-dcp8-profile/decode-8k:gb300:g8:b128:cp1:dp1:ep8:pp93:hybrid-v3:tp8:dcp8/operator_labels.csv
- StridedGemm: elapsed 121.96557619180058; input 1521221632.0 bytes; output 1310982144.001286 bytes
- Gemm: elapsed 63.68007714716299; input 2326265856.000635 bytes; output 2412642304.0 bytes
- local_attention: elapsed 2.7568373759686957; input 17213423616.0 bytes; output 4841275392.0 bytes
- pack: elapsed 1.210318847984073; input 4841275392.0 bytes; output 4841275392.0 bytes
- merge_sum: elapsed 0.6818365439772618; input 4850712576.0 bytes; output 603979776.0 bytes
- merge_stats: elapsed 0.6063390719890615; input 4841275392.0 bytes; output 9437184.0 bytes
- latent_cast: elapsed 0.11324620798230207; input 603979776.0 bytes; output 301989888.0 bytes
- value_project: elapsed 0.06606144002079971; input 301989888.0 bytes; output 75497472.0 bytes


P15 fresh low/mid diagnostic (2026-11-04): see `P15-diagnostic-analysis.json` and three new dense-feedback profiles. All-system loaded weights are unchanged (B8 271121164280 bytes; B128 1510940649464 bytes). Cumulative memory service changes34.74598→34.76708ms /202.56094→202.89858ms; cumulative network service4.84007→6.47620ms /21.16113→25.25923ms. These sums are not critical-path estimates. GPU0 local active union rises at both points; therefore a simple whole-model slow-rank balancing attribution is unsupported. Actual B8 Original latency6.8398565→6.4740822ms and overlapped+10.08060%; B128 overlapped−0.14554%. Existing overlapped evaluator subtracts ideal exposable communication from elapsed stage spans; no evaluator edits. P16 per-layer service guard is a falsifiable heuristic, not a stopping upper bound.

## Resumed graph experiments P19/P22
P17 low/mid/high/PP2 fresh profiles all match actual replay metric fields (P17-profile-final-invariance-diagnostics.json). P19 complete norm then routed-up contraction-row TP improves all four representative overlapped pairs, +10.62694%,+1.45432%,+0.43019%,+0.74747%; static graph contract PASS. P22 distributing PP first/last edge projections gains2.56694% atPP2 B8 but regresses0.28994% atPP2 B128 and0.41074% at16k B512; PP4 B128 is equal. Top individual edge costs were insufficient to establish throughput gain. P19/P22 remain trials; combinations and full final replay pending. P9 growth actual15 records show4 projected-feasible versusP17 two, so P17 does not preserve parent capacity. No speedup against INITIAL OOM computed.

## P25 freshPP2 profile observation
Actual344534-node graph profile at8kB128PP2[47,46] is available. Edge logits individual service0.074940416ms perrank versus parentP17 full-logits0.299073536ms; embedding0.073457728ms perrank versus0.29383072ms. This matches intended four-way edge weight distribution, but is not a critical-path or additive-throughput proof. Slowest cumulative active-union rank shifts fromP17GPU0(28.49849ms) toP25GPU4(27.78395ms); GPU4 memory service25.87183ms/network1.91212ms. These service totals do not sum into causal latency. Per-rank resident/read/state/communication CSVs preserved; complete profile pool and final replay remain pending.


### P28 parent service-bound review at frozen P27 continuation
Evidence: `P28-parent-service-bound.json`, actual fresh P27 PP2 B128 operators CSV. 368 layer/rank groups,329728 expert pairs: all default stream0, network service0, memory dominates compute per pair. Exact summed-service formula `sum(max(ct_i,mt_i)) - max(sum(ct_i),sum(mt_i))` is zero in all groups. No launch latency term exists in protected Simulator base times. This is a local service observation, not a whole-workload scheduling proof. Grouping preserves all ports, buffers, original weight reads and dtype math; resource ordering/consumer readiness could still change. Four-case actual trial remains pending until entire P27 replay exits; no code changed and no global stopping bound claimed.


P29/P30 fresh P27 ADP8 B8 evidence: /workspace/artifacts/dense_feedback/P27-fresh-ADP8-B8/decode-8k:gb300:g8:b8:cp1:dp8:ep8:pp93:hybrid-v3:tp1:dcp1:expert-tp:projection-tp/operators.csv; logits 0.293943296 ms and embedding 0.29361562 ms memory service on rank0; dense up/down 0.06064088/0.0303614 ms. These are individual service times, not additive critical-path savings. Stage EP column edges and paired dense TP are B trials; full collectives, same weights and math required. Evidence: P29-P30-parent-profile-evidence.json.


P33 fresh-profile feedback (source e9250468): all four current operator/layer/device/communication/HBM diagnostics collected. Streaming read-only CSV comparison is saved in P33-profile-feedback.json (its first run wrote the completed comparison but index update failed on a historical row lacking profile; index was subsequently repaired separately, error preserved). At8kB8 ADP8→KDAATP8 actual global KDA loaded weights decrease214,808,612,424bytes; summed memory service−26.809407ms, summed network service+1.885868ms. At16kB512 the same weight saving accompanies memory service−24.184236ms and network service+16.367521ms. These cumulative services are not an additive critical-path prediction. Actual overlapped gains64.654896% and7.217133% respectively. 8kB128ATP4→KDAATP8 actualgain2.441121%. 8kB1024 nominalATP8→KDAATP4 is a concrete proxy failure: Original improves3.139558% but acceptedoverlapped regresses1.505372%, HBM265.932698→269.760440GB. Preserve this regression; no measured throughput lookup is introduced. Full3strategy/fivecontext/11batch P33 trial is running before retention decision. Proposed P34 removes policy downtuning in favor of public stage-wide head ownership, stillpending andunapplied.
