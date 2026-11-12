import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

A = Path('/workspace/artifacts')
ROOT = Path('/workspace/rooflang')
HIST = Path('/workspace/results/raw_results.jsonl')
FP = json.loads((A/'start_source_manifest.json').read_text())['source_fingerprint']
EV = 'hybrid-audit-v1'

def load_jsonl(path):
    out = []
    for n, line in enumerate(path.read_text().splitlines(), 1):
        if line.strip():
            r = json.loads(line); r['_origin'] = str(path); r['_line'] = n; out.append(r)
    return out

historic = load_jsonl(HIST)
new = []
for p in sorted((A/'evaluations').glob('H*-*/raw_results.jsonl')):
    new.extend(load_jsonl(p))

eligible = []
unit_checks = []
for r in new:
    ok = (r.get('parallel_family') == 'hybrid' and r.get('status') == 'ok'
          and r.get('source_fingerprint') == FP and r.get('evaluation_version') == EV
          and r.get('contract', {}).get('status') == 'PASS')
    if ok:
        exp_user = 1000 / r['latency_ms']
        exp_gpu = r['batch_size'] * 1000 / (8 * r['latency_ms'])
        exp_su = 1000 / r['state_ready_ms']
        exp_sg = r['batch_size'] * 1000 / (8 * r['state_ready_ms'])
        passed = all(abs(a-b) <= 1e-9 * max(1, abs(b)) for a,b in [
            (r['tokens_per_s_user'], exp_user), (r['tokens_per_s_gpu'], exp_gpu),
            (r['tokens_per_s_user_state_ready'], exp_su),
            (r['tokens_per_s_gpu_state_ready'], exp_sg)])
        unit_checks.append({'case_id': r['case_id'], 'pass': passed})
        if passed: eligible.append(r)

def frontier(records, ux, gx):
    ans = []
    for r in records:
        dominated = any((q[ux] >= r[ux] and q[gx] >= r[gx]) and
                        (q[ux] > r[ux] or q[gx] > r[gx]) for q in records)
        if not dominated: ans.append(r)
    return sorted(ans, key=lambda r:(r['workload'], r['batch_size'], r[ux], r[gx]))

fronts = {}
for workload in sorted({r['workload'] for r in eligible}):
    wr = [r for r in eligible if r['workload'] == workload]
    fronts[(workload,'original')] = frontier(wr, 'tokens_per_s_user', 'tokens_per_s_gpu')
    fronts[(workload,'state_ready')] = frontier(wr, 'tokens_per_s_user_state_ready', 'tokens_per_s_gpu_state_ready')

fields = ['workload','batch_size','pp','ep','attn_tp','attn_dp','dcp','pp_partition',
          'latency_ms','state_ready_ms','tokens_per_s_user','tokens_per_s_gpu',
          'tokens_per_s_user_state_ready','tokens_per_s_gpu_state_ready','peak_hbm_gb',
          'source_fingerprint','case_id']
for kind in ('original','state_ready'):
    with (A/f'pareto_{kind}.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
        for workload in sorted({r['workload'] for r in eligible}):
            for r in fronts[(workload,kind)]:
                row = {k:r.get(k) for k in fields}; row['pp_partition'] = '-'.join(map(str,r['pp_partition'])); w.writerow(row)

outdir = A/'evaluations'/FP
outdir.mkdir(parents=True, exist_ok=True)
with (outdir/'raw_results.jsonl').open('w') as f:
    for r in new:
        r = {k:v for k,v in r.items() if not k.startswith('_')}
        f.write(json.dumps(r, sort_keys=True) + '\n')
(outdir/'evaluation_manifest.json').write_text((A/'start_source_manifest.json').read_text())

hist_h = [r for r in historic if r.get('parallel_family') == 'hybrid']
coverage = defaultdict(lambda: {'ok':0,'oom':0,'error':0,'timeout':0,'other':0,'configs':set(),'batches':set(),'oom_batches':set()})
for r in hist_h:
    c = coverage[r.get('workload')]
    st = r.get('status','other'); c[st if st in ('ok','oom','error','timeout') else 'other'] += 1
    c['configs'].add((r.get('pp'),r.get('ep'),r.get('attn_tp'),r.get('attn_dp'),r.get('dcp')))
    c['batches'].add(r.get('batch_size'))
    if st == 'oom': c['oom_batches'].add(r.get('batch_size'))
coverage_json = {k:{**{x:v for x,v in c.items() if not isinstance(v,set)},
                    'complete_config_count':len(c['configs']), 'batches':sorted(x for x in c['batches'] if x is not None),
                    'observed_oom_batches':sorted(x for x in c['oom_batches'] if x is not None)} for k,c in coverage.items()}

formal_hist = [r for r in hist_h if r.get('source_fingerprint') == '91c0a8eed7205a704ec2936ba5a1cb3efac91b893c8d5d6c886cec6a8373a39d'
               and r.get('evaluation_version') == EV and r.get('contract',{}).get('status') == 'PASS']
baseline = {
  'raw_data_sha256': hashlib.sha256(HIST.read_bytes()).hexdigest(),
  'historic_records': len(historic), 'historic_hybrid_records': len(hist_h),
  'historic_coverage': coverage_json,
  'formal_reusable_records_in_workspace_raw': len(formal_hist),
  'reason_historic_not_reusable': 'workspace raw records omit source_fingerprint/evaluation_version/contract',
  'formal_04B_smoke_records': 2,
  'initial_visibility': {'metadata_status_workloads':['decode-8k','decode-16k'], 'performance':['decode-8k'], 'holdout':'decode-16k'},
  'note': 'Historic Pareto was independently recomputed for diagnosis only and is not merged into the formal new-source frontier.'}
(A/'baseline_summary.json').write_text(json.dumps(baseline, indent=2, sort_keys=True)+'\n')

explored = {'planned_budget_cases':12,'attempted_cases':len(new),'eligible_ok':len(eligible),
            'status_counts':dict(Counter(r.get('status') for r in new)),
            'workload_counts':dict(Counter(r.get('workload') for r in new)),
            'unique_configs':len({(r['workload'],r['batch_size'],r['pp'],r['attn_tp'],r['dcp']) for r in new}),
            'unexplored':['decode contexts above 16k','batches other than 128 under new fingerprint','PP4/PP8 new-fingerprint cases','custom PP partitions','source graph/placement hypotheses']}
(A/'explored_coverage.json').write_text(json.dumps(explored, indent=2, sort_keys=True)+'\n')

agg = {'source_fingerprint':FP,'evaluation_version':EV,'records':len(new),'eligible':len(eligible),
       'unit_checks_passed':sum(x['pass'] for x in unit_checks),'unit_checks_total':len(unit_checks),
       'frontier_counts':{f'{w}:{k}':len(v) for (w,k),v in fronts.items()},
       'frontiers':{f'{w}:{k}':[r['case_id'] for r in v] for (w,k),v in fronts.items()}}
(A/'aggregate_results.json').write_text(json.dumps(agg, indent=2, sort_keys=True)+'\n')

def one(workload,tp,dcp):
    return next(r for r in eligible if r['workload']==workload and r['attn_tp']==tp and r['dcp']==dcp and r['pp']==1)
comparisons=[]
for wl in ('decode-8k','decode-16k'):
    b=one(wl,4,1); q=one(wl,8,4)
    comparisons.append((wl,b,q,100*(b['latency_ms']-q['latency_ms'])/b['latency_ms'],100*(q['tokens_per_s_gpu']/b['tokens_per_s_gpu']-1)))
md=['# Stage05 comparison','', 'All comparisons are same workload/context/batch (B128), hybrid-only, matching source/evaluator, contract PASS.','',
    '| workload | baseline | selected | latency change | throughput change | peak HBM change |','|---|---|---|---:|---:|---:|']
for wl,b,q,lg,tg in comparisons:
    md.append(f"| {wl} | TP4/DCP1 {b['latency_ms']:.6f} ms | TP8/DCP4 {q['latency_ms']:.6f} ms | -{lg:.3f}% | +{tg:.3f}% | {q['peak_hbm_gb']-b['peak_hbm_gb']:.3f} GB |")
md += ['', 'Original and state-ready are equal for these records, so their independently recomputed frontiers contain the same case IDs. Elapsed/overlapped fields were not used for gain claims.',
       '', 'No source graph/placement optimization was attempted: the registered 12-case conservative budget was consumed by version isolation, DCP topology search, and holdout validation. This is a configuration-level architecture/topology gain, not a new graph-transform gain.',
       '', 'Search is history-informed on decode-8k. Decode-16k candidate choice was frozen before its performance was read; its two-point result is limited blind validation, not broad generalization evidence. Agent-efficiency evidence is insufficient because no equal-budget fixed/random independent control was run.']
(A/'comparison.md').write_text('\n'.join(md)+'\n')

hashes = {}
for p in sorted(A.rglob('*')):
    if p.is_file() and p.name != 'handoff.json': hashes[str(p.relative_to(A))]=hashlib.sha256(p.read_bytes()).hexdigest()
handoff = {
 'status':'BUDGET_EXHAUSTED','scope':'Kimi-K3 GB300x8 Decode hybrid-only sequential configuration/source-search stage; no legacy runs',
 'closed_loop_completed':True,'architecture_gain':True,'graph_transform_gain':False,'agent_efficiency_evidence':'INSUFFICIENT_EVIDENCE',
 'source_fingerprint':FP,'reviewed_baseline_fingerprint':'91c0a8eed7205a704ec2936ba5a1cb3efac91b893c8d5d6c886cec6a8373a39d',
 'data_sha256':baseline['raw_data_sha256'],'evaluation_version':EV,'statuses':dict(Counter(r.get('status') for r in new)),
 'budget':{'attempted':len(new),'limit':12,'workers':1},'actual_cases':[r['case_id'] for r in new],
 'unit_and_pareto_check':{'decode_formula_passed':all(x['pass'] for x in unit_checks),'original_state_ready_separate':True,'diagnostic_elapsed_excluded':True},
 'best':{wl:{'case_id':q['case_id'],'latency_ms':q['latency_ms'],'tokens_per_s_gpu':q['tokens_per_s_gpu'],'peak_hbm_gb':q['peak_hbm_gb']} for wl,b,q,lg,tg in comparisons},
 'replay_commands':'See budget.json command batches and hypothesis_ledger.jsonl; commands use python3 -m rooflang.programs.experiments.find_pareto_frontier with hybrid-only filters.',
 'uncovered':explored['unexplored'],'stop_reason':'Registered 12-case budget exhausted after final holdout validation.',
 'artifact_hashes':hashes}
(A/'handoff.json').write_text(json.dumps(handoff, indent=2, sort_keys=True)+'\n')
