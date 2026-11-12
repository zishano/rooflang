"""Read-only reproduction check; exploratory rows never seed actual final replay."""
import json,pathlib,hashlib,datetime
A=pathlib.Path('/workspace/artifacts');root=A/'evaluations/final-replay-e3cefeab6b10c247c2ef008292476c80222a1f4e418865435c04de6b01255cfa'
def key(r):return tuple(json.dumps(r.get(k),sort_keys=True) for k in ('workload','batch_size','hardware','n_gpus','cp','dp','ep','attn_tp','dcp','pp_partition','expert_tp','projection_tp','source_fingerprint'))
actual={}
for p in root.glob('registered-batch-*/raw_results.jsonl'):
 for n,line in enumerate(p.open(),1):
  r=json.loads(line);assert key(r) not in actual;actual[key(r)]=(r,str(p),n)
p=A/'evaluations/P27-explicit-layout-screen/raw_results.jsonl';rows=[]
for n,line in enumerate(p.open(),1):
 r=json.loads(line);x=actual.get(key(r));fields=[k for k in r if k.startswith(('tokens_per_s_','peak_','memory_feasible_')) or k in ('latency_ms','token_ready_ms','state_ready_ms','status','contract')];diff={k:[r[k],x[0].get(k)] for k in fields if x and r[k]!=x[0].get(k)}
 rows.append({'case':r['case_id'],'screen_raw':[str(p),n],'actual_final_raw':[x[1],x[2]] if x else None,'metric_fields':fields,'differences':diff,'status':'PASS' if x and not diff else 'FAIL' if diff else 'PENDING_FINAL_BATCH'})
assert not any(r['status']=='FAIL' for r in rows),rows
out={'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'rows':rows,'status':'PASS' if all(r['status']=='PASS' for r in rows) else 'RUNNING_INCOMPLETE','script_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),'limitation':'reproducibility only; all final rows must actually execute, full coverage/correctness/retention still separate'};(A/'P27-screen-final-replay-invariance.json').write_text(json.dumps(out,indent=2));print(out['status'],[r['status'] for r in rows])
