"""Read existing raw evidence and append exact-workload trial comparisons."""
import pathlib,json,collections,datetime
A=pathlib.Path('/workspace/artifacts')
fields=('workload','batch_size','hardware','n_gpus','stage','seq_prefill','parallel_family','cp','dp','ep','pp_partition','attn_tp','dcp','routing','cache_scope','evaluation_version')
def key(r):return tuple(json.dumps(r.get(k),sort_keys=True) for k in fields)
def load(root):
 out={}
 for p in root.rglob('raw_results.jsonl'):
  for n,l in enumerate(open(p),1):
   r=json.loads(l);out[key(r)]={'record':r,'path':str(p),'line':n}
 return out
initial={key(x['record']):x for x in json.load(open(A/'compatible_initial_index.json'))}
p7=load(A/'evaluations/final-replay-2e585d5a07e3fe0e6a258a20c362f578c4c390411df725a5215407a6861874b6')
trials=[('P5-full-local-fusion','P4-moe-join','EXP-002'),('P6-routed-expert-only','P4-moe-join','EXP-002'),('P8-layer-cyclic-placement',None,'EXP-001'),('P9-symmetric-cyclic-placement',None,'EXP-001')]
output=[]
def eligible(r):return r.get('status')=='ok' and r.get('contract',{}).get('status')=='PASS' and r.get('memory_feasible_overlapped') is True
for name,parent,exp in trials:
 b=load(A/'evaluations'/parent) if parent else p7
 for k,c in load(A/'evaluations'/name).items():
  cr=c['record'];br=b.get(k,{}).get('record',{});ir=initial.get(k,{}).get('record',{})
  row={'experience_id':exp,'candidate_id':name,'parent':parent or 'P7-final','optimization_track':'A','workload':cr['workload'],'full_case':{f:cr.get(f) for f in fields},'source_fingerprint':cr.get('source_fingerprint'),'candidate_raw':c,'parent_raw':b.get(k),'initial_raw':initial.get(k),'retained':False,'status':'PENDING','significant':False,'real_gpu_validated':False,'sharding_manifest':str(A/'full_sharding_manifests.json')}
  for label,base in [('parent',br),('initial',ir)]:
   ok=eligible(base) and eligible(cr)
   row[label+'_gains_pct']={f:100*(cr[f]/base[f]-1) if ok else None for f in ('tokens_per_s_user_overlapped','tokens_per_s_gpu_overlapped')}
   row[label+'_latency_reduction_pct']={f:100*(1-cr[f]/base[f]) if ok else None for f in ('latency_ms','state_ready_ms')}
  gains=list(row['parent_gains_pct'].values())
  if eligible(br) and eligible(cr):
   row['status']='REGRESSION' if min(gains)<0 else 'GAIN' if max(gains)>0 else 'NO_INCREMENT'
   row['significant']=min(gains)>=0 and max(gains)>=5
  elif br.get('status')=='oom' and eligible(cr):row['status']='CAPACITY_EXTENSION';row['speedup_vs_oom']=None
  else:row['status']='INELIGIBLE_OR_MISSING_PAIR'
  output.append(row)
(A/'trial_reconciliation.json').write_text(json.dumps(output,indent=2))
existing={}
for line in open(A/'history_transfer_results.jsonl'):
 r=json.loads(line)
 if 'reconciliation_id' in r:existing[r['reconciliation_id']]=True
with (A/'history_transfer_results.jsonl').open('a') as f:
 for i,r in enumerate(output):
  ident=r['candidate_id']+':'+json.dumps(r['full_case'],sort_keys=True)
  if ident not in existing:f.write(json.dumps({**r,'reconciliation_id':ident})+'\n')
print(dict(collections.Counter((r['candidate_id'],r['status']) for r in output)))
