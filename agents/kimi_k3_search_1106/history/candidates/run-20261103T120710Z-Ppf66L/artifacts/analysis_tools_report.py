import json,csv,pathlib,hashlib,datetime
A=pathlib.Path('/workspace/artifacts')
def load(path):
 return [dict(record=json.loads(l),path=str(path),line=i) for i,l in enumerate(open(path),1) if l.strip()]
def key(r):
 return tuple(json.dumps(r.get(k),sort_keys=True) for k in ('workload','hardware','n_gpus','stage','seq_prefill','batch_size','parallel_family','cp','dp','ep','pp_partition','attn_tp','dcp','routing','cache_scope','evaluation_version'))
initial={key(x['record']):x for x in json.load(open(A/'compatible_initial_index.json'))}
for path in (A/'evaluations').glob('initial*/*results.jsonl'):
 for x in load(path):initial[key(x['record'])]=x
rows=[]
for p in (A/'evaluations').glob('P*/*results.jsonl'):
 for x in load(p):
  r=x['record'];b=initial.get(key(r));br=b['record'] if b else {};row={'candidate':p.parent.name,'case_id':r['case_id'],'baseline_status':br.get('status','MISSING_BASELINE'),'candidate_status':r['status'],'baseline_source':br.get('source_fingerprint'),'candidate_source':r.get('source_fingerprint'),'baseline_raw':b['path'] if b else None,'baseline_line':b['line'] if b else None,'candidate_raw':x['path'],'candidate_line':x['line'],'baseline_contract':br.get('contract',{}).get('status'),'candidate_contract':r.get('contract',{}).get('status'),'baseline_memory':br.get('memory_feasible_overlapped'),'candidate_memory':r.get('memory_feasible_overlapped')}
  ok=all(z.get('status')=='ok' and z.get('contract',{}).get('status')=='PASS' and z.get('memory_feasible_overlapped') is True for z in (r,br))
  for f in ('tokens_per_s_user_overlapped','tokens_per_s_gpu_overlapped','latency_ms','state_ready_ms','peak_hbm_gb_overlapped'):
   row['baseline_'+f]=br.get(f);row['candidate_'+f]=r.get(f)
   row[f+'_change_pct']=100*(r[f]/br[f]-1) if ok and br.get(f) else None
  rows.append(row)
if rows:
 with open(A/'screen_comparison.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
for r in rows:print(r['candidate'],r['case_id'],r['candidate_status'],r['tokens_per_s_user_overlapped_change_pct'])
