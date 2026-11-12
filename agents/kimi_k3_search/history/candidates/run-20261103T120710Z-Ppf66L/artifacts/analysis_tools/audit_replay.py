"""Independent read-only raw replay coverage and formula validation."""
import pathlib,json,sys,collections,math,datetime
A=pathlib.Path('/workspace/artifacts');fp=sys.argv[1];root=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else A/'evaluations'/('final-replay-'+fp);records=[];errors=[]
for p in root.glob('batch-*/raw_results.jsonl'):
 manifest=json.load(open(p.parent/'evaluation_manifest.json'))
 if manifest['source_fingerprint']!=fp:errors.append([str(p),'manifest fingerprint mismatch'])
 for n,l in enumerate(open(p),1):
  r=json.loads(l);records.append(r)
  if r.get('source_fingerprint')!=fp:errors.append([str(p),n,'raw fingerprint mismatch'])
  if r['status'] not in ('ok','oom'):errors.append([str(p),n,r['status']])
  if r['status']!='ok':continue
  if r.get('contract',{}).get('status')!='PASS':errors.append([str(p),n,'contract not PASS'])
  tests={'original_user':(r['tokens_per_s_user'],1000/r['latency_ms']),'original_gpu':(r['tokens_per_s_gpu'],r['batch_size']*1000/(8*r['latency_ms'])),'overlapped_normalization':(r['tokens_per_s_gpu_overlapped'],r['batch_size']*r['pp']*r['tokens_per_s_user_overlapped']/8),'state_user':(r['tokens_per_s_user_state_ready'],1000/r['state_ready_ms'])}
  for label,(actual,expected) in tests.items():
   if not math.isclose(actual,expected,rel_tol=1e-12,abs_tol=1e-10):errors.append([str(p),n,label,actual,expected])
expected=collections.Counter((r['context'],r['batch'],r['pp'],r['attn_tp'],r['dcp']) for r in json.load(open(A/'target_cases.json')) if r['legality']=='LEGAL');actual=collections.Counter((r['seq_prefill'],r['batch_size'],r['pp'],r['attn_tp'],r['dcp']) for r in records)
missing=list((expected-actual).elements());extra=list((actual-expected).elements());complete=not missing and not extra and len(records)==410 and len({r['case_id'] for r in records})==410 and not errors and (root/'run_completed.json').exists()
x={'source_fingerprint':fp,'status':'PASS' if complete else 'RUNNING_INCOMPLETE' if not errors else 'FAIL','actual_cases':len(records),'expected_cases':410,'invalid_cases':30,'missing_cases':missing,'unexpected_cases':extra,'errors':errors,'statuses':dict(collections.Counter(r['status'] for r in records)),'eligible':sum(r['status']=='ok' and r.get('memory_feasible_overlapped') is True for r in records),'projected_memory_infeasible_ok':sum(r['status']=='ok' and r.get('memory_feasible_overlapped') is False for r in records),'completion_marker':(root/'run_completed.json').exists(),'timestamp':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'native strategy domain only; independent custom PP and capacity extension audits required; no real GPU validation'}
(root/'independent_verification.json').write_text(json.dumps(x,indent=2));print({k:v for k,v in x.items() if k not in ('missing_cases','unexpected_cases')})
