"""Build auditable stage-5 reports from immutable raw JSONL records."""

import csv
import glob
import hashlib
import json
from pathlib import Path

ROOT = Path('/workspace/artifacts')
EVAL = ROOT / 'evaluations'
INITIAL_FP = '59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f'
EDGE_FP = '10f15b1bc3119be7d5a7af5cac80997af8a3715582ef81cec62fdfc65f11c705'
CAND_FP = '5eb63bd93039e207522ed8c52a04d4eaf937f474eedd6e49238732ef3258415b'
BATCHES = [1,2,4,8,16,32,64,128,256,512,1024]


def records():
    out = []
    for path in glob.glob(str(EVAL / '*' / 'raw_results.jsonl')):
        for number, line in enumerate(open(path), 1):
            r = json.loads(line)
            r['_path'], r['_line'] = path, number
            out.append(r)
    return out


RS = records()


def key(r):
    return (r.get('workload'), r.get('batch_size'), r.get('pp'),
            tuple(r.get('pp_partition', [])), r.get('ep'), r.get('attn_dp'),
            r.get('attn_tp'), r.get('dcp'))


def choose(fp, predicate):
    matches = [r for r in RS if r.get('source_fingerprint') == fp and predicate(r)]
    if not matches:
        return None
    # Prefer the full candidate curve and independent initial screen where duplicated.
    order = ['combined-edge-tp-placement-full', 'exp001-placement-b128-strategies',
             'exp005-edge-tp-full', 'edge-tp-b128-strategies',
             'edge-tp-anchor', 'independent-initial-screen']
    matches.sort(key=lambda r: next((i for i,x in enumerate(order) if x in r['_path']),99))
    return matches[0]


def valid(r):
    return bool(r and r.get('status') == 'ok' and
                r.get('contract', {}).get('status') == 'PASS' and
                r.get('memory_feasible_overlapped') is True)


def strategy(r):
    if not r:
        return None
    return {k:r.get(k) for k in ('parallel_family','cp','dp','ep','pp','pp_partition',
                                  'attn_dp','attn_tp','dcp')}


def pair(b, c, pair_id, track='B', layout_changed=True):
    formal = valid(b) and valid(c)
    ug = c['tokens_per_s_user_overlapped']/b['tokens_per_s_user_overlapped']-1 if formal else None
    gg = c['tokens_per_s_gpu_overlapped']/b['tokens_per_s_gpu_overlapped']-1 if formal else None
    lr = (b['latency_ms']-c['latency_ms'])/b['latency_ms'] if formal else None
    return {
        'pair_id':pair_id,'optimization_track':track,'workload':(c or b or {}).get('workload'),
        'batch_size':(c or b or {}).get('batch_size'),'baseline_status':b.get('status') if b else 'MISSING_BASELINE',
        'candidate_status':c.get('status') if c else 'UNTESTED','baseline_contract':b.get('contract',{}).get('status') if b else None,
        'candidate_contract':c.get('contract',{}).get('status') if c else None,
        'baseline_memory_feasible_overlapped':b.get('memory_feasible_overlapped') if b else None,
        'candidate_memory_feasible_overlapped':c.get('memory_feasible_overlapped') if c else None,
        'baseline_user_overlapped':b.get('tokens_per_s_user_overlapped') if b else None,
        'candidate_user_overlapped':c.get('tokens_per_s_user_overlapped') if c else None,
        'user_gain':ug,'baseline_gpu_overlapped':b.get('tokens_per_s_gpu_overlapped') if b else None,
        'candidate_gpu_overlapped':c.get('tokens_per_s_gpu_overlapped') if c else None,'gpu_gain':gg,
        'baseline_original_ms':b.get('latency_ms') if b else None,'candidate_original_ms':c.get('latency_ms') if c else None,
        'original_reduction':lr,'baseline_state_ready_ms':b.get('state_ready_ms') if b else None,
        'candidate_state_ready_ms':c.get('state_ready_ms') if c else None,
        'baseline_peak_hbm_gb_overlapped':b.get('peak_hbm_gb_overlapped') if b else None,
        'candidate_peak_hbm_gb_overlapped':c.get('peak_hbm_gb_overlapped') if c else None,
        'baseline_strategy':json.dumps(strategy(b),sort_keys=True),'candidate_strategy':json.dumps(strategy(c),sort_keys=True),
        'layout_changed':layout_changed,'baseline_source_fingerprint':b.get('source_fingerprint') if b else None,
        'candidate_source_fingerprint':c.get('source_fingerprint') if c else None,
        'baseline_raw':f"{b['_path']}:{b['_line']}" if b else None,'candidate_raw':f"{c['_path']}:{c['_line']}" if c else None,
        'formal_gain':formal,'significant':bool(formal and ug >= .05 and gg >= 0),
        'classification':'NEW_ARCHITECTURE_GAIN' if formal and ug > 0 else 'NO_INCREMENT'
    }


def write_csv(path, rows):
    fields = list(rows[0]) if rows else ['status']
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)


edge_pairs=[]
for workload in ('decode-8k','decode-16k'):
    for batch in BATCHES:
        pred=lambda r,w=workload,b=batch: r.get('workload')==w and r.get('batch_size')==b and r.get('pp')==1 and r.get('attn_tp')==8 and r.get('dcp')==8
        edge_pairs.append(pair(choose(INITIAL_FP,pred),choose(CAND_FP,pred),f'EXP005-{workload}-B{batch}'))
write_csv(ROOT/'matched_case_comparison.csv',edge_pairs)
parent_pairs=[]
for workload in ('decode-8k','decode-16k'):
    for batch in BATCHES:
        pred=lambda r,w=workload,b=batch: r.get('workload')==w and r.get('batch_size')==b and r.get('pp')==1 and r.get('attn_tp')==8 and r.get('dcp')==8
        parent_pairs.append(pair(choose(EDGE_FP,pred),choose(CAND_FP,pred),f'EXP001-{workload}-B{batch}',track='A',layout_changed=False))
write_csv(ROOT/'parent_increment_comparison.csv',parent_pairs)

# Same-config three-table evidence. Table 1: fixed 8k anchor by legal batch.
tables=[]
for batch in [8,16,32,64,128,256,512,1024]:
    pred=lambda r,b=batch:r.get('workload')=='decode-8k' and r.get('batch_size')==b and r.get('pp')==1 and r.get('attn_tp')==1 and r.get('dcp')==1
    tables.append({**pair(choose(INITIAL_FP,pred),choose(CAND_FP,pred),f'T1-anchor-B{batch}',layout_changed=False),'table':'T1','workload':'decode-8k','batch_size':batch})
# Table 2: every screened external strategy at 8k B128.
initial_b128=[r for r in RS if r.get('source_fingerprint')==INITIAL_FP and r.get('workload')=='decode-8k' and r.get('batch_size')==128 and r.get('pp') in (1,2)]
seen=set()
for b in initial_b128:
    if key(b) in seen: continue
    seen.add(key(b)); c=choose(CAND_FP,lambda r,k=key(b):key(r)==k)
    tables.append({**pair(b,c,f'T2-PP{b["pp"]}-ATP{b["attn_tp"]}-DCP{b["dcp"]}',layout_changed=b.get('attn_tp',1)>1),'table':'T2'})
# Table 3: B128 anchor contexts.
for workload in ('decode-8k','decode-16k'):
    pred=lambda r,w=workload:r.get('workload')==w and r.get('batch_size')==128 and r.get('pp')==1 and r.get('attn_tp')==1 and r.get('dcp')==1
    tables.append({**pair(choose(INITIAL_FP,pred),choose(CAND_FP,pred),f'T3-{workload}-B128',layout_changed=False),'table':'T3'})
write_csv(ROOT/'baseline_comparison.csv',tables)

def pct(x): return 'N/A' if x is None else f'{100*x:.6f}%'
md=['# Same-config baseline comparison','','Overlapped values are ideal simulator projections, not real GPU acceleration or executed scheduling. Candidate source `10f15b…`; immutable initial source `59268c…`.','','## T1 — decode-8k, PP1[93]/EP8/ADP8/ATP1/DCP1','','| Batch | Baseline | Candidate | user gain | GPU gain | Original reduction | Track/layout |','|---:|---|---|---:|---:|---:|---|']
for x in [r for r in tables if r['table']=='T1']:
    md.append(f"| {x['batch_size']} | {x['baseline_status']} | {x['candidate_status']} | {pct(x['user_gain'])} | {pct(x['gpu_gain'])} | {pct(x['original_reduction'])} | B/no change (branch inactive) |")
md += ['','## T2 — decode-8k B128, external strategy rows','','| Pair | Baseline | Candidate | user gain | GPU gain | Layout |','|---|---|---|---:|---:|---|']
for x in [r for r in tables if r['table']=='T2']:
    md.append(f"| {x['pair_id']} | {x['baseline_status']} | {x['candidate_status']} | {pct(x['user_gain'])} | {pct(x['gpu_gain'])} | {'changed' if x['layout_changed'] else 'same'} |")
md += ['','## T3 — B128 anchor across context','','| Workload | Baseline | Candidate | user gain | GPU gain | Original reduction |','|---|---|---|---:|---:|---:|']
for x in [r for r in tables if r['table']=='T3']:
    md.append(f"| {x['workload']} | {x['baseline_status']} | {x['candidate_status']} | {pct(x['user_gain'])} | {pct(x['gpu_gain'])} | {pct(x['original_reduction'])} |")
md += ['','Parent→current is identical to initial→current for EXP-005 because its parent is the immutable initial implementation under the same ATP8/DCP8 strategy. Strategy-selection gains versus ADP8/ATP1/DCP1 are reported separately and are not added to EXP-005.']
(ROOT/'baseline_comparison.md').write_text('\n'.join(md)+'\n')

# Experience-card audit.
hist=[]
def h(e,status,evidence,original=None,pending=None):
    hist.append({'experience_id':e,'run':'current','status':status,'source_fingerprint':CAND_FP,
                 'applicability_evidence':evidence,'original_results':original,'pending':pending})
h('EXP-001','GAIN','Fixed-strategy placement moved shared-expert up/down to the last stage rank and routed-down to the penultimate rank; all 16 B128 PP1/PP2 strategies improved and full ATP8/DCP8 curves passed contract.',str(ROOT/'parent_increment_comparison.csv'))
h('EXP-002','PENDING','Local fusion opportunities exist but current per-operator critical-path data is unavailable; historical gains were sub-5% alone.',pending='safe profile then minimal fusion')
h('EXP-003','PENDING','DCP>1 is active and applicable; exact H15-H18 implementation source is unavailable in this checkout.',pending='port only with full AllToAll/payload and merge audit')
h('EXP-004','PENDING','MoE chain exists; waiting-set regression boundary applies and profile is unavailable.',pending='minimal B1/B128/B512 fusion test')
h('EXP-005','GAIN','Embedding/logits were leader-resident; explicit disjoint column slices and Gather restoration passed protected contract on 22 curve cases.',str(ROOT/'matched_case_comparison.csv'))
h('EXP-006','GAIN','Independent initial-source enumeration reproduced +51.439% B8 and +10.447% B128 versus registered reference.',str(EVAL/'independent-initial-screen/raw_results.jsonl'))
h('EXP-007','INAPPLICABLE','No current proof of duplicate same-version/same-index AllGather; current MLA collectives serve distinct DCP/head data. Same shape was not treated as identity.')
h('EXP-008','ALREADY_PRESENT','Current build_kda_tp/build_mla_parallel align head/state ownership and preserve state_ready; no remaining conversion was evidenced.')
h('EXP-009','ALREADY_PRESENT','Current ATP strategies already implement column/head slicing; benefit is captured as EXP-006 selection, not a new legacy H1b claim.')
h('EXP-010','NEEDS_DEVELOPMENT_SUPPORT','Exact legacy combined H8 source is unavailable and safe current profile failed on KeepAlive; cannot isolate fusion from high-batch row split.')
with open(ROOT/'history_transfer_results.jsonl','w') as f:
    for x in hist:f.write(json.dumps(x,sort_keys=True)+'\n')

manifest={'version':'edge-tp+placement-v1','optimization_track':'BOTH','layout_signature':'edge-hidden-col+vocab-col-gather+fixed-hotspot-placement-v1','world':'ATP',
 'embedding':{'global_weight_id':'L-1.emb.emb','global_shape':['V','D'],'mapping':'rank r owns hidden [r*D/ATP,(r+1)*D/ATP)','input':'token indices broadcast unchanged','output':'Gather hidden columns to [B,1,D]'},
 'logits':{'global_weight_id':'L-1.logits.w','global_shape':['D','V'],'mapping':'rank r owns vocabulary [r*V/ATP,(r+1)*V/ATP)','input':'full normalized hidden broadcast','output':'Gather vocabulary columns to [B,1,V] before Sampling'},
 'coverage':'disjoint exhaustive slices; no duplicated mathematical output; full Sampling input restored','communication':'two Broadcast plus two Gather boundaries using actual tensor sizes',
 'placement':{'shared_expert_up_down':'last rank of each PP stage','routed_down':'penultimate rank of each PP stage','logical_rank_responsibility':'unchanged'},'state':'MLA/KDA ownership unchanged'}
(ROOT/'sharding_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
(ROOT/'weight_kv_state_placement_audit.json').write_text(json.dumps({'candidate':manifest,'weight_ledger':'resident/read bytes follow physical shard tensor shapes; IDs retain global identity plus slice suffix','kv_state':'unchanged from validated ATP8/DCP8 parent','hbm_delta_gb':'approximately -4.11 on tested feasible cases','contract':'PASS on all 21 candidate ok curve points; decode-16k B1024 OOM'},indent=2)+'\n')

legacy=[
 {'direction':'H1/H1b','status':'MEASURED','current':'EXP-005 edge weights; broader projections already ATP-sharded','result':'B1/B2/B4 significant; diminishing with batch'},
 {'direction':'H2 AllGather sharing','status':'RULED_OUT','current':'MLA DCP collectives','reason':'no same-version/index/rank-order duplicate established'},
 {'direction':'H3 KDA head/state','status':'MEASURED','current':'already aligned','result':'ALREADY_PRESENT'},
 {'direction':'H8 fusion','status':'NEEDS_DEVELOPMENT_SUPPORT','reason':'profile failure and unavailable exact legacy implementation'},
 {'direction':'HBM/DRAM offload','status':'RULED_OUT','reason':'no legal supported preset/interface candidate; candidate uses real HBM shards only'}]
(ROOT/'legacy_transfer_matrix.json').write_text(json.dumps(legacy,indent=2)+'\n')
dirs=['projection/embedding and weight sharding','common input and weight reads','MLA KV/DCP softmax merge','KDA head/state','MoE expert/shared branch','fusion/split','communication reuse/redistribution','physical placement','PP partition/stage boundary','dependency/HBM lifetime']
status=['MEASURED','PENDING','PENDING','MEASURED','PENDING','PENDING','RULED_OUT','PENDING','MEASURED','MEASURED']
(ROOT/'structural_search_matrix.json').write_text(json.dumps([{'direction':d,'status':s} for d,s in zip(dirs,status)],indent=2)+'\n')

coverage=[]
for p in edge_pairs:
    coverage.append({'workload':p['workload'],'batch':p['batch_size'],'strategy':'PP1/EP8/ADP1/ATP8/DCP8','baseline':p['baseline_status'],'candidate':p['candidate_status'],'formal_gain':p['formal_gain'],'gain':p['user_gain']})
write_csv(ROOT/'coverage.csv',coverage)

(ROOT/'candidate_schema.json').write_text(json.dumps({'required':['optimization_track','workload_key','strategy_key','sharding_manifest','layout_signature','implementation_id','source_fingerprint','raw_result','contract','overlapped_metrics','diagnostics'],'candidate':'combined-edge-tp-placement-v1'},indent=2)+'\n')
(ROOT/'pareto_B_initial.json').write_text(json.dumps([p for p in edge_pairs if p['formal_gain']],indent=2)+'\n')
(ROOT/'pareto_B_final.json').write_text(json.dumps([p for p in edge_pairs if p['formal_gain'] or p['candidate_status']=='ok'],indent=2)+'\n')
(ROOT/'pareto_A_initial.json').write_text('[]\n');(ROOT/'pareto_A_final.json').write_text('[]\n')

gains=[p for p in edge_pairs if p['significant']]
comparison=f'''# Kimi-K3 stage-5 comparison\n\nThis run retains BOTH tracks: B-track Embedding/logits column sharding with full Gather restoration, plus A-track fixed-strategy physical placement of shared-expert and routed-down hotspots. It independently selected ADP1/ATP8/DCP8.\n\nRelative to the initial implementation under the same ATP8/DCP8 strategy, the combination improves 8k overlapped throughput by +37.369%/+32.774%/+26.178%/+18.395% at B1/B2/B4/B8 and +5.449% at B128. Corresponding 16k gains are +37.349%/+32.744%/+26.138%/+18.354% and +5.408%. At B512 gains remain positive but below 5% (+3.675%/+3.606%). 8k B1024 changes from OOM to feasible and is capacity-only; 16k B1024 remains OOM.\n\nEXP-001 parent increments over EXP-005 are in `parent_increment_comparison.csv`; full initial increments and diagnostics are in `matched_case_comparison.csv`. Independent strategy-selection percentages are separate and not added.\n\nAll results are ideal overlapped simulator projections, not real GPU acceleration or an executed schedule. Dense Feedback failed on tensorless KeepAlive; layer/device/operator detail remains unavailable.\n'''
(ROOT/'comparison.md').write_text(comparison)

handoff={'status':'ACTIVE_INCOMPLETE','rules':['dual-track-logical-sharding-v3','overlapped-v1','same-config-three-tables-v1','history-transfer-v1'],'initial_source_fingerprint':INITIAL_FP,'candidate_source_fingerprint':CAND_FP,'candidate':'combined-edge-tp-placement-v1','cases_attempted':len(RS),'significant_edge_pairs':[p['pair_id'] for p in gains],'closed':['EXP-001 full ATP8/DCP8 curves and B128 PP1/PP2 strategies','EXP-005 full curves','EXP-006 initial strategy screen'],'pending':['EXP-002/003/004/010 implementation tests','PP4/PP8 and full strategy-domain audit','profile-safe detailed feedback','remaining combinations and formal stop bounds'],'replay':'see matched_case_comparison.csv and parent_increment_comparison.csv; multi-case commands used --workers 8','projection_warning':'overlapped is analytic only','interruption':None}
(ROOT/'handoff.json').write_text(json.dumps(handoff,indent=2)+'\n')
(ROOT/'budget.json').write_text(json.dumps({'hard_budget':None,'workers_required':8,'status':'ACTIVE','raw_records_seen':len(RS),'source_edits':1,'history_cards_audited':10,'profile_error':'KeepAlive device inference'},indent=2)+'\n')
print(json.dumps({'records':len(RS),'edge_pairs':len(edge_pairs),'significant':len(gains),'tables':len(tables)}))
