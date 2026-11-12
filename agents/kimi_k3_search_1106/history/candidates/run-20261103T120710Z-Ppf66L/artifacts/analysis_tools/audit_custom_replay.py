"""Independent custom-PP target, provenance, units and end-state audit."""
import pathlib,json,sys,hashlib,math,collections,datetime
A=pathlib.Path('/workspace/artifacts');meta=json.load(open(sys.argv[1]));root=pathlib.Path(meta['root']);identity=meta['identity'];errors=[];rows=[];fp=identity['source_fingerprint']
assert hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()==meta['replay_fingerprint']
assert json.load((root/'frozen_replay_identity.json').open())==identity
expected={(ctx,b,tuple(s['partition'])) for ctx in identity['contexts'] for b in identity['batches'] for s in identity['strategies']}
for p in root.glob('batch-*/raw_results.jsonl'):
 manifest=json.load((p.parent/'evaluation_manifest.json').open())
 if manifest['source_fingerprint']!=fp:errors.append([str(p),'manifest fingerprint'])
 for n,l in enumerate(p.open(),1):
  r=json.loads(l);rows.append(r)
  if r['source_fingerprint']!=fp or r['status'] not in ('ok','oom'):errors.append([str(p),n,'source/status'])
  if (r['ep'],r['dp'],r['attn_tp'],r['dcp'],r['pp'])!=(4,1,4,4,2):errors.append([str(p),n,'strategy'])
  if r['status']!='ok':continue
  if r['contract']['status']!='PASS':errors.append([str(p),n,'contract'])
  checks={'original_user':(r['tokens_per_s_user'],1000/r['latency_ms']),'original_gpu':(r['tokens_per_s_gpu'],r['batch_size']*1000/(8*r['latency_ms'])),'overlapped_gpu':(r['tokens_per_s_gpu_overlapped'],r['batch_size']*r['pp']*r['tokens_per_s_user_overlapped']/8),'state_user':(r['tokens_per_s_user_state_ready'],1000/r['state_ready_ms'])}
  for label,(x,y) in checks.items():
   if not math.isclose(x,y,rel_tol=1e-12):errors.append([str(p),n,label])
actual=collections.Counter((r['workload'],r['batch_size'],tuple(r['pp_partition'])) for r in rows);missing=expected-set(actual);extra=set(actual)-expected
complete=len(rows)==66 and len(actual)==66 and not errors and not missing and not extra and (root/'run_completed.json').exists()
out={'status':'PASS' if complete else 'FAIL','expected':66,'actual':len(rows),'missing':list(missing),'extra':list(extra),'errors':errors,'source_fingerprint':fp,'statuses':dict(collections.Counter(r['status'] for r in rows)),'eligible':sum(r['status']=='ok' and r.get('memory_feasible_overlapped') is True for r in rows),'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat()};(root/'independent_verification.json').write_text(json.dumps(out,indent=2));print(out)
if not complete:raise SystemExit(1)
