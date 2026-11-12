"""Use unchanged evaluator Pareto function, with explicit overlapped axes and memory field."""
import pathlib,json,csv,collections,hashlib,sys
from rooflang.programs.experiments.find_pareto_frontier import pareto_frontier
A=pathlib.Path('/workspace/artifacts');freeze=json.load(open(A/'final_candidate_freeze.json'));fp=sys.argv[1] if len(sys.argv)>1 else freeze['source_fingerprint'];root=A/'evaluations'/('final-replay-'+fp)
def load(paths):
 out={}
 for p in paths:
  for n,l in enumerate(open(p),1):
   r=json.loads(l);out[r['case_id']]={**r,'raw_path':str(p),'raw_line':n}
 return out
initial={x['record']['case_id']:{**x['record'],'raw_path':x['path'],'raw_line':x['line']} for x in json.load(open(A/'compatible_initial_index.json'))}
initial.update(load(p for d in (A/'evaluations').glob('initial*') if d.is_dir() for p in d.rglob('raw_results.jsonl')))
final=load(root.glob('batch-*/raw_results.jsonl'))
pp_meta=json.load(open(A/'pp_final_replay_root.json')) if (A/'pp_final_replay_root.json').exists() else {}
if pp_meta and pp_meta['identity']['source_fingerprint']==fp:
 final.update(load(pathlib.Path(pp_meta['root']).glob('batch-*/raw_results.jsonl')))
# Formal A groups exclude candidate's changed PP1 edge layouts; B groups allow all strategies at fixed workload.
metrics=('tokens_per_s_user_overlapped','tokens_per_s_gpu_overlapped');mem='memory_feasible_overlapped'
def eligible(r):return r.get('status')=='ok' and r.get('contract',{}).get('status')=='PASS' and r.get(mem) is True
I=[r for r in initial.values() if eligible(r)];F=[r for r in final.values() if eligible(r)]
def workload(r):return tuple(r.get(k) for k in ('workload','hardware','n_gpus','batch_size','stage','seq_prefill','routing','cache_scope','evaluation_version'))
def strategy(r):return r['cp'],r['dp'],r['ep'],tuple(r['pp_partition']),r['attn_tp'],r['dcp']
def frontier(rs):return pareto_frontier(rs,*metrics,memory_feasible_field=mem)
def weak(a,b):return all(a[k]>=b[k] for k in metrics)
outputs={};witnesses=[]
for track in ('A','B'):
 ig=collections.defaultdict(list);fg=collections.defaultdict(list)
 for r in I:
  if track=='A' and r['pp']==1 and r['attn_tp']>1:continue
  ig[(workload(r),strategy(r)) if track=='A' else workload(r)].append(r)
 for r in F:
  if track=='A' and r['pp']==1 and r['attn_tp']>1:continue
  fg[(workload(r),strategy(r)) if track=='A' else workload(r)].append(r)
 rows=[]
 for key in set(ig)|set(fg):
  old=frontier(ig[key]);new=frontier(fg[key]);union=frontier(ig[key]+fg[key]);rows.append({'group':str(key),'F_old':[r['case_id'] for r in old],'F_final':[r['case_id'] for r in new],'F_union':[{'case_id':r['case_id'],'source':r['source_fingerprint']} for r in union]})
  for o in old:
   ws=[r for r in new if weak(r,o)];witnesses.append({'track':track,'group':str(key),'old_case':o['case_id'],'old_raw':o['raw_path'],'old_line':o['raw_line'],'witnesses':[{'case':r['case_id'],'raw':r['raw_path'],'line':r['raw_line'],'same_workload':workload(r)==workload(o)} for r in ws],'retained':bool(ws)})
 outputs[track]=rows
(A/'pareto_by_fixed_workload.json').write_text(json.dumps(outputs,indent=2));(A/'pareto_retention_witnesses.json').write_text(json.dumps(witnesses,indent=2))
# Cross-batch frontiers kept separately, never witnesses for fixed-workload claims.
cross={}
for ctx in ('decode-8k','decode-16k'):
 cross[ctx]={name:[{'case_id':r['case_id'],'batch':r['batch_size'],'user':r[metrics[0]],'gpu':r[metrics[1]],'raw':r['raw_path'],'line':r['raw_line']} for r in frontier(rs) if r['workload']==ctx] for name,rs in [('initial',[r for r in I if r['workload']==ctx]),('final',[r for r in F if r['workload']==ctx])]}
(A/'cross_batch_frontiers_diagnostic.json').write_text(json.dumps(cross,indent=2));print('initial eligible',len(I),'final eligible',len(F),'witnesses',len(witnesses),'missing retention',sum(not r['retained'] for r in witnesses))
