"""Independent fixed-target coverage, raw status, source, flags and unit audit."""
import pathlib,json,collections,math,hashlib,sys,datetime
A=pathlib.Path('/workspace/artifacts');root=pathlib.Path(sys.argv[1]);freeze=json.load(open(root/'registered_freeze.json'));fp=freeze['source']['source_fingerprint'];scope=freeze['scope'];mode=freeze['mode'];errors=[];expected={};invalid=[]
def key(c):return (c['workload'],c['batch'],c['adp'],c['ep'],c['atp'],c['dcp'],tuple(c['partition']))
for b in scope['batches']:
 for w in scope['contexts']:
  for s in scope['strategies']:
   c={'workload':w,'batch':b,'adp':s['attn_dp'],'ep':s['ep'],'atp':s['attn_tp'],'dcp':s['dcp'],'partition':s['pp_partition']}
   if b%c['adp']:invalid.append({'case':c,'status':'INVALID','reason':'batch%ADP!=0; actual protectedHybridConfig.validate'})
   else:expected[key(c)]=c
rows=[];actual={};completed_batches=[]
for raw in sorted(root.glob('registered-batch-*/raw_results.jsonl')):
 manifest=json.load(open(raw.parent/'evaluation_manifest.json'));assert manifest['source_fingerprint']==fp
 for n,l in enumerate(raw.open(),1):
  r=json.loads(l);rows.append(r);k=(r['workload'],r['batch_size'],r['dp'],r['ep'],r['attn_tp'],r['dcp'],tuple(r['pp_partition']))
  if k in actual:errors.append([str(raw),n,'duplicate target'])
  actual[k]=(str(raw),n)
  if k not in expected:errors.append([str(raw),n,'unexpected target'])
  if r.get('source_fingerprint')!=fp:errors.append([str(raw),n,'source mismatch'])
  if mode=='final' and not(r.get('expert_tp') is True and r.get('projection_tp') is True):errors.append([str(raw),n,'missing explicit selectedflags'])
  if r['status'] not in ['ok','oom']:errors.append([str(raw),n,r['status']])
  if r['status']!='ok':continue
  if r.get('contract',{}).get('status')!='PASS':errors.append([str(raw),n,'contract'])
  if type(r.get('memory_feasible_overlapped')) is not bool:errors.append([str(raw),n,'overlapmemoryboolean'])
  for label,v,want in [('original_user',r['tokens_per_s_user'],1000/r['latency_ms']),('original_GPU',r['tokens_per_s_gpu'],r['batch_size']*1000/(8*r['latency_ms'])),('state_user',r['tokens_per_s_user_state_ready'],1000/r['state_ready_ms']),('overlapped_PP_normalization',r['tokens_per_s_gpu_overlapped'],r['batch_size']*r['pp']*r['tokens_per_s_user_overlapped']/8)]:
   if not math.isclose(v,want,rel_tol=1e-12,abs_tol=1e-10):errors.append([str(raw),n,label,v,want])
 for b in [int(raw.parent.name.rsplit('-',1)[-1])]:
  if sum(k[1]==b for k in actual)==sum(k[1]==b for k in expected):completed_batches.append(b)
missing=[v for k,v in expected.items() if k not in actual];done=(root/'registered_completed.json').exists();complete=done and not errors and not missing and len(actual)==len(expected)
x={'status':'PASS' if complete else 'FAIL' if errors else 'RUNNING_INCOMPLETE','source_fingerprint':fp,'mode':mode,'expected_legal':len(expected),'invalid':len(invalid),'actual':len(actual),'complete_batches':sorted(completed_batches),'missing':missing,'errors':errors,'statuses':dict(collections.Counter(r['status'] for r in rows)),'eligible':sum(r['status']=='ok' and r.get('contract',{}).get('status')=='PASS' and r.get('memory_feasible_overlapped') is True for r in rows),'completion_marker':done,'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'audit_script_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),'limitations':'finite registered domain only; additional growth/capacity/Pareto/stopping and reportaudit required; idealprojection, nottrueGPU'}
(root/'registered_independent_verification.json').write_text(json.dumps(x,indent=2));(root/'registered_invalid_targets.json').write_text(json.dumps(invalid,indent=2));print(json.dumps({k:v for k,v in x.items() if k not in ['missing','errors']}));assert not errors,errors
