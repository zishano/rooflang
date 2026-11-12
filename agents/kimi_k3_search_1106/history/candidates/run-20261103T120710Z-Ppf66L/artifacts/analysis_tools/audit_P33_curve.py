"""Independent P33 trial target/raw/source/layout/contract/units audit; no replay."""
import pathlib,json,hashlib,math,collections,datetime
A=pathlib.Path('/workspace/artifacts');fp='e92504685dccfd62298bed404f5610d2e8ead1b204805452e6c191a1400801a1';root=A/'evaluations'/('final-replay-'+fp);freeze=json.load(open(root/'P33_trial_freeze.json'));scope=freeze['scope'];man=json.load(open(A/'P33-full-sharding-manifests.json'));expected={};invalid=[];actual={};errors=[];rows=[]
for B in scope['batches']:
 for w in scope['contexts']:
  for s in scope['strategies']:
   k=(w,B,s['adp'],s['ep'],s['atp'],s['dcp'],tuple(s['partition']))
   if B%s['adp']:invalid.append(dict(key=k,status='INVALID',evidence='HybridConfig.validate: batch%ADP!=0'))
   else:expected[k]=s
for p in sorted(root.glob('trial-batch-*/raw_results.jsonl')):
 m=json.load(open(p.parent/'evaluation_manifest.json'));assert m==freeze['source']
 for n,l in enumerate(p.open(),1):
  r=json.loads(l);k=(r['workload'],r['batch_size'],r['dp'],r['ep'],r['attn_tp'],r['dcp'],tuple(r['pp_partition']));ref=[str(p),n];assert k in expected and k not in actual;actual[k]=ref;rows.append(r);assert r['source_fingerprint']==fp and r['expert_tp'] is True and r['projection_tp'] is True;assert r['status'] in ('ok','oom')
  if r['status']=='oom':continue
  assert r['contract']['status']=='PASS' and isinstance(r['memory_feasible_overlapped'],bool)
  entry=next(x for x in man if x['batch']==r['batch_size'] and x['status']=='REGISTERED' and all(x['strategy'][a]==r[b] for a,b in [('attn_dp','dp'),('attn_tp','attn_tp'),('dcp','dcp'),('ep','ep'),('pp_partition','pp_partition')]))
  T=entry['policy']['selected_tp'];assert r['kda_layout_policy']['selected_tp']==T
  ls=r['layer_attention_layouts'];assert len(ls)==93 and len({x['layer'] for x in ls})==93
  for x in ls:
   assert x['attention_tp']==(T if x['type']=='KDA' else r['attn_tp'])
   assert x['attention_dp_replicas']==(r['ep']//T if x['type']=='KDA' else r['dp'])
   assert x['attention_dcp']==(1 if x['type']=='KDA' else r['dcp'])
  for v,w in [(r['tokens_per_s_user'],1000/r['latency_ms']),(r['tokens_per_s_gpu'],r['batch_size']*1000/(8*r['latency_ms'])),(r['tokens_per_s_gpu_overlapped'],r['tokens_per_s_user_overlapped']*r['batch_size']*r['pp']/8)]:assert math.isclose(v,w,rel_tol=1e-12)
missing=[k for k in expected if k not in actual];complete=(root/'P33_trial_completed.json').exists() and not missing
out=dict(status='PASS' if complete else 'RUNNING_INCOMPLETE',fingerprint=fp,expected_legal=len(expected),invalid=len(invalid),actual=len(actual),missing=missing,statuses=dict(collections.Counter(r['status'] for r in rows)),eligible=sum(r['status']=='ok' and r.get('memory_feasible_overlapped') is True for r in rows),actual_per_layer_layouts_verified=True,completion_marker=(root/'P33_trial_completed.json').exists(),not_full_registered_acceptance=True,tool_sha256=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),time=datetime.datetime.now(datetime.timezone.utc).isoformat())
(root/'P33-independent-verification.json').write_text(json.dumps(out,indent=2));(root/'P33-invalid-cases.json').write_text(json.dumps(invalid,indent=2));print({k:v for k,v in out.items() if k!='missing'})
