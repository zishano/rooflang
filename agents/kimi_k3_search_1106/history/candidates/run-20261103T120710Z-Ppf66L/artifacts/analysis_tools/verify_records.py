import json,pathlib,math,collections
A=pathlib.Path('/workspace/artifacts');freeze=json.load(open(A/'final_candidate_freeze.json'));root=A/'evaluations'/('final-replay-'+freeze['source_fingerprint']);records=[];errors=[]
for p in root.glob('batch-*/raw_results.jsonl'):
 manifest=json.load(open(p.parent/'evaluation_manifest.json'))
 assert manifest['source_fingerprint']==freeze['source_fingerprint']
 for i,l in enumerate(open(p),1):
  r=json.loads(l);records.append(r);assert r['source_fingerprint']==freeze['source_fingerprint'];assert r['status'] in ('ok','oom')
  if r['status']!='ok':continue
  checks={'original_user':(r['tokens_per_s_user'],1000/r['latency_ms']),'original_gpu':(r['tokens_per_s_gpu'],r['batch_size']*1000/(8*r['latency_ms'])),'overlap_normalization':(r['tokens_per_s_gpu_overlapped'],r['batch_size']*r['pp']*r['tokens_per_s_user_overlapped']/8),'elapsed_normalization':(r['tokens_per_s_gpu_elapsed'],r['batch_size']*r['pp']*r['tokens_per_s_user_elapsed']/8),'state_user':(r['tokens_per_s_user_state_ready'],1000/r['state_ready_ms'])}
  for name,(a,b) in checks.items():
   if not math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-10):errors.append([str(p),i,name,a,b])
  assert r['contract']['status']=='PASS'
ids=[r['case_id'] for r in records];assert len(ids)==len(set(ids))==410
expected=collections.Counter()
for r in json.load(open(A/'target_cases.json')):
 if r['legality']=='LEGAL':expected[(r['context'],r['batch'],r['pp'],r['attn_tp'],r['dcp'])]+=1
actual=collections.Counter((r['seq_prefill'],r['batch_size'],r['pp'],r['attn_tp'],r['dcp']) for r in records)
assert actual==expected
out={'source_fingerprint':freeze['source_fingerprint'],'status':'PASS' if not errors else 'FAIL','actual_unique_cases':len(ids),'target_legal_cases':410,'target_invalid_cases':30,'statuses':dict(collections.Counter(r['status'] for r in records)),'overlapped_eligible':sum(r['status']=='ok' and r.get('memory_feasible_overlapped') is True for r in records),'projected_memory_infeasible_ok':sum(r['status']=='ok' and r.get('memory_feasible_overlapped') is False for r in records),'formula_errors':errors,'cross_pp_normalization':'GPU/user = batch*PP/8; user uses PP times slow-stage overlap cycle; GPU uses aggregate batch over 8 GPU slow-stage cycle','diagnostic_disclaimer':'1000/overlapped-user is only equivalent projection period; default-stream single-wave trace, not executed overlap'}
(A/'final_replay_verification.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
