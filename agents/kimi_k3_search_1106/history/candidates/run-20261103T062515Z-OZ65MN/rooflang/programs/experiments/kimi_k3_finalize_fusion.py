import csv, difflib, fcntl, hashlib, json
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path('/workspace/artifacts')
REPO=Path('/workspace/rooflang')
BASE=ROOT/'evaluations/profile-current-atp8-dcp8-fresh/raw_results.jsonl'
E3=ROOT/'evaluations/exp003-mla-dcp-pack-merge/raw_results.jsonl'
E4=ROOT/'evaluations/exp004-moe-chain-on-exp003/raw_results.jsonl'
FINAL8=ROOT/'evaluations/exp002-routed-expert-on-exp003-exp004/raw_results.jsonl'
FINAL16=ROOT/'evaluations/final-fusion-16k-representatives/raw_results.jsonl'
PARENT16=ROOT/'evaluations/combined-edge-tp-placement-full/raw_results.jsonl'
PP=ROOT/'evaluations/final-fusion-pp4-pp8-b128/raw_results.jsonl'

def load(path):
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
def by_batch(path): return {r['batch_size']:r for r in load(path)}
def gain(c,b,k='tokens_per_s_user_overlapped'): return c[k]/b[k]-1
def reduction(c,b,k='latency_ms'): return (b[k]-c[k])/b[k]

base,e3,e4,fin8=map(by_batch,(BASE,E3,E4,FINAL8))
p16,f16=map(by_batch,(PARENT16,FINAL16))
rows=[]
for ctx,bs,cs,bpath,cpath in ((8192,base,fin8,BASE,FINAL8),(16384,p16,f16,PARENT16,FINAL16)):
    for b in (8,128,512):
        x,y=bs[b],cs[b]
        rows.append({'pair_id':f'FUSION-decode-{ctx//1024}k-B{b}','context':ctx,'batch':b,
          'optimization_track':'A','strategy_changed':False,'baseline_source_fingerprint':x['source_fingerprint'],
          'candidate_source_fingerprint':y['source_fingerprint'],'baseline_raw':str(bpath),'candidate_raw':str(cpath),
          'baseline_status':x['status'],'candidate_status':y['status'],'baseline_contract':x['contract']['status'],
          'candidate_contract':y['contract']['status'],'baseline_feasible':x['memory_feasible_overlapped'],
          'candidate_feasible':y['memory_feasible_overlapped'],'user_gain':gain(y,x),'gpu_gain':gain(y,x,'tokens_per_s_gpu_overlapped'),
          'original_reduction':reduction(y,x),'state_ready_reduction':reduction(y,x,'state_ready_ms'),
          'baseline_user':x['tokens_per_s_user_overlapped'],'candidate_user':y['tokens_per_s_user_overlapped'],
          'baseline_gpu':x['tokens_per_s_gpu_overlapped'],'candidate_gpu':y['tokens_per_s_gpu_overlapped'],
          'baseline_hbm':x['peak_hbm_gb_overlapped'],'candidate_hbm':y['peak_hbm_gb_overlapped'],
          'classification':'NO_INCREMENT'})
with (ROOT/'fusion_matched_case_comparison.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

now=datetime.now(timezone.utc).isoformat()
ledger=[
 {'hypothesis_id':'EXP-003-TRANSFER','phase':'history-transfer','track':'A','parent':'combined-edge-tp-placement-v1','cases':['decode-8k B8','B128','B512'],'result':'NO_INCREMENT','parent_gain':[gain(e3[b],base[b]) for b in (8,128,512)],'contract':'PASS','raw_result':str(E3),'timestamp':now},
 {'hypothesis_id':'EXP-004-TRANSFER','phase':'history-transfer','track':'A','parent':'EXP-003-TRANSFER','cases':['decode-8k B8','B128','B512'],'result':'NO_INCREMENT','parent_gain':[gain(e4[b],e3[b]) for b in (8,128,512)],'contract':'PASS','raw_result':str(E4),'timestamp':now},
 {'hypothesis_id':'EXP-002-TRANSFER','phase':'history-transfer','track':'A','parent':'EXP-003+004','cases':['decode-8k B8','B128','B512'],'result':'NO_INCREMENT','parent_gain':[gain(fin8[b],e4[b]) for b in (8,128,512)],'combined_gain':[gain(fin8[b],base[b]) for b in (8,128,512)],'contract':'PASS','raw_result':str(FINAL8),'timestamp':now},
]
with (ROOT/'hypothesis_ledger.jsonl').open('a') as f:
    for x in ledger:f.write(json.dumps(x,sort_keys=True)+'\n')
hist=[
 {'experience_id':'EXP-002','run':'current','status':'NO_INCREMENT','source_fingerprint':fin8[8]['source_fingerprint'],'complete_cases':['decode-8k B8/B128/B512','decode-16k B8/B128/B512'],'applicability_evidence':'Routed expert up/down fusion preserved physical weights/read fraction and passed contract; combined EXP-002/003/004 remained positive but below 5%.','original_results':str(ROOT/'fusion_matched_case_comparison.csv'),'parent_increment':[gain(fin8[b],e4[b]) for b in (8,128,512)],'initial_gain':[gain(fin8[b],base[b]) for b in (8,128,512)],'pending':'other attention/FFN fusion subchains not independently re-ported'},
 {'experience_id':'EXP-003','run':'current','status':'NO_INCREMENT','source_fingerprint':e3[8]['source_fingerprint'],'complete_cases':['decode-8k B8/B128/B512'],'applicability_evidence':'DCP8 local_attention-pack and merge_stats-sum fusion retained AllToAll payload and math; contract PASS.','original_results':str(E3),'parent_increment':[gain(e3[b],base[b]) for b in (8,128,512)],'pending':None},
 {'experience_id':'EXP-004','run':'current','status':'NO_INCREMENT','source_fingerprint':e4[8]['source_fingerprint'],'complete_cases':['decode-8k B8/B128/B512'],'applicability_evidence':'MoE norm/up/add/residual join fusion passed contract without low/mid/high-batch regression.','original_results':str(E4),'parent_increment':[gain(e4[b],e3[b]) for b in (8,128,512)],'pending':None},
 {'experience_id':'EXP-010','run':'current','status':'NEEDS_DEVELOPMENT_SUPPORT','source_fingerprint':fin8[8]['source_fingerprint'],'applicability_evidence':'Legacy source is available, correcting the earlier unavailable claim, but H8 combines broad fusion with high-batch row sharding and cannot be isolated as one A-track minimal transform from its final diff.','original_results':'agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM/artifacts/final_optimization.diff','pending':'separate row-sharding B transform from large-fusion A transform with explicit current sharding manifest'}]
with (ROOT/'history_transfer_results.jsonl').open('a') as f:
    for x in hist:f.write(json.dumps(x,sort_keys=True)+'\n')

idx={'tool':'analysis/dense_feedback.py + dense_feedback_tables.py','tool_status':'PASS','tool_hashes':json.loads((ROOT/'launcher_mount_check.json').read_text())['analysis_tools'],
 'command_scope':'decode-8k B8/B128/B512 PP1 ATP8 DCP8 current parent','profile_root':str(ROOT/'dense_feedback/profile-current-atp8-dcp8-fresh'),
 'raw_results':str(BASE),'layer_assignment_coverage':0.999707,'views':['operators.csv','layers.csv','devices.csv','communication.csv','hbm.csv','operator_diagnosis.md'],
 'limitations':'No exact critical path; cumulative service/work is not additive endpoint latency.','status_time':now}
(ROOT/'analysis_index.json').write_text(json.dumps(idx,indent=2)+'\n')

analysis='''# Bottleneck analysis (updated)\n\nFresh Dense Feedback succeeded for decode-8k B8/B128/B512 on the retained ATP8/DCP8 parent. Layer assignment coverage is 99.9707%. At B128/B512, cumulative AllToAll elapsed work is 4.8988/19.0192 ms and StridedGemm memory service is 121.944/122.943 ms; these are overlapping work totals, not endpoint critical-path time.\n\nEXP-003 fused DCP local-attention packing and stats/sum merge without changing AllToAll payload. EXP-004 fused the same-leader MoE norm/up and two joins while retaining shared/residual arrival dependencies. EXP-002 fused each routed expert up/down pair with both weights and the original read fraction. All three representative 8k cases and three 16k regressions passed contract and memory feasibility. The combined parent gains are +1.8246%, +1.7362%, +4.7448% at 8k B8/B128/B512 and +1.8205%, +1.7234%, +4.6543% at 16k, so this is positive NO_INCREMENT, not a >=5% new implementation gain.\n\nThe B512 boundary supports the hypothesis that activation/communication exposure increases the value of fusion, but no exact critical-path causality is claimed.\n'''
(ROOT/'bottleneck_analysis.md').write_text(analysis)

sm=json.loads((ROOT/'structural_search_matrix.json').read_text())
for x in sm:
    if x['direction'] in ('MoE expert/shared branch','fusion/split','MLA KV/DCP softmax merge'):
        x['status']='MEASURED';x['evidence']=str(ROOT/'fusion_matched_case_comparison.csv');x['result']='positive NO_INCREMENT on representative points'
(ROOT/'structural_search_matrix.json').write_text(json.dumps(sm,indent=2)+'\n')

# Preserve the existing three-table report, but add the final-candidate checkpoint and explicit missing rows.
with (ROOT/'baseline_comparison.md').open('a') as f:
    f.write('\n## Fusion checkpoint (A track, same PP1/ATP8/DCP8 strategy)\n\n')
    f.write('| context | batch | parent user | final user | gain | Original reduction | status | evidence |\n|---:|---:|---:|---:|---:|---:|---|---|\n')
    for r in rows:
        f.write(f"| {r['context']} | {r['batch']} | {r['baseline_user']:.6f} | {r['candidate_user']:.6f} | {100*r['user_gain']:.4f}% | {100*r['original_reduction']:.4f}% | NO_INCREMENT | {r['pair_id']} |\n")
    f.write('\nPP4/PP8 B128 candidate rows passed, but immutable-initial same-strategy baselines remain MISSING_BASELINE and no formal gain is reported. Overlapped values are analytic projections.\n')

# Source patch against the immutable launcher snapshots.
parts=[]
snap=REPO/'agents/kimi_k3_search/runs/run-20261103T020810Z-YRJhu3/artifacts/initial_source_snapshot/programs/models/kimi_k3'
for name in ('hybrid.py','mla_parallel.py'):
    a=(snap/name).read_text().splitlines(True);b=(REPO/'programs/models/kimi_k3'/name).read_text().splitlines(True)
    parts.extend(difflib.unified_diff(a,b,fromfile=f'initial/{name}',tofile=f'final/{name}'))
(ROOT/'final_optimization.diff').write_text(''.join(parts))

handoff=json.loads((ROOT/'handoff.json').read_text())
handoff.update(status='ACTIVE_INCOMPLETE',candidate='combined-edge-tp-placement+exp002+exp003+exp004-v1',candidate_source_fingerprint=fin8[8]['source_fingerprint'],cases_attempted=175,
 closed=handoff['closed']+['fresh dense feedback B8/B128/B512','EXP-002/003/004 representative transfer trials','candidate PP4/PP8 B128 smoke','16k fusion regression'],
 pending=['initial same-strategy PP4/PP8 baselines','full PP4/PP8 and remaining batch-domain audit','EXP-010 separated A/B implementation','remaining combinations and formal stop bounds'],
 interruption=None,analysis_index=str(ROOT/'analysis_index.json'),fusion_comparison=str(ROOT/'fusion_matched_case_comparison.csv'))
(ROOT/'handoff.json').write_text(json.dumps(handoff,indent=2)+'\n')

summary='''# Kimi-K3 stage-5 comparison (fusion checkpoint)\n\nThis checkpoint adds three graph changes to the retained edge-TP plus physical-placement candidate: DCP attention packing/merge fusion (EXP-003), MoE norm/up/two-join fusion (EXP-004), and routed expert up/down fusion (EXP-002). All preserve the external strategy and therefore are A-track implementation changes.\n\nAgainst the immediate retained parent, the combined gains are +1.8246%/+1.7362%/+4.7448% at decode-8k B8/B128/B512 and +1.8205%/+1.7234%/+4.6543% at decode-16k. All pairs are ok, contract PASS and overlapped-memory feasible; Original/state-ready also improve. Because every parent increment is below 5%, the new code is classified NO_INCREMENT, not NEW_IMPLEMENTATION_GAIN. The previously reported EXP-001/005 and B-track strategy-selection gains remain unchanged and are not re-counted.\n\nFresh Dense Feedback succeeded and is indexed in `analysis_index.json`. PP4/PP8 candidate smoke cases passed, but their immutable-initial same-strategy baselines are missing. The run remains ACTIVE_INCOMPLETE: it does not claim full action-domain coverage or global optimality. Overlapped throughput is an ideal simulator projection, not real GPU acceleration or an executed schedule.\n'''
(ROOT/'comparison.md').write_text(summary)

# Lock, reread, and append in place to the writable bind mount.
sk=REPO/'agents/kimi_k3_search/OPTIMIZATION_SKELETON.md'
with sk.open('r+') as f:
    fcntl.flock(f,fcntl.LOCK_EX);text=f.read();marker='### Run evidence: stage5-fusion-transfer-2026-11-03'
    if marker not in text:
        addition=f'''\n\n{marker}\n\n- Fresh Dense Feedback on ATP8/DCP8 now succeeds (99.9707% layer assignment), superseding this run's historical KeepAlive collector failure.\n- EXP-003 DCP pack/merge fusion: +0.2233%/+0.7597%/+1.9607% at 8k B8/B128/B512 versus the retained parent; contract PASS, AllToAll payload unchanged.\n- EXP-004 MoE norm/up/two-join fusion on EXP-003: +0.2472%/+0.8459%/+2.4022%; no representative regression, but below 5%.\n- EXP-002 routed expert up/down fusion on the combination: +1.3472%/+0.1221%/+0.3207%. Full combination versus the pre-fusion retained candidate is +1.8246%/+1.7362%/+4.7448% at 8k and +1.8205%/+1.7234%/+4.6543% at 16k. Classify as positive NO_INCREMENT, not a new significant implementation gain.\n- EXP-010 source is available in the mounted legacy run. Its final diff mixes broad fusion with high-batch row sharding, so a current A/B-separated port remains pending; source unavailability is no longer a valid exclusion.\n- Evidence: `/workspace/artifacts/fusion_matched_case_comparison.csv`, `analysis_index.json`, and `history_transfer_results.jsonl`.\n'''
        f.seek(0,2);f.write(addition);f.flush()
    fcntl.flock(f,fcntl.LOCK_UN)
print(json.dumps({'rows':len(rows),'final_fp':fin8[8]['source_fingerprint'],'pp_cases':len(load(PP))}))
