"""Complete registered 23-strategy/five-context actual replay; one pool and fixed fingerprint."""
import pathlib,json,hashlib,subprocess,os,sys,datetime
from rooflang.programs.experiments import find_pareto_frontier as f
f._select_model('kimi_k3');A=pathlib.Path('/workspace/artifacts');mode=sys.argv[1];assert mode in ('initial','final');m=f.evaluation_manifest();fp=m['source_fingerprint'];assert mode!='initial' or fp=='59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f'
scope=json.load(open(A/'registered_full_replay_scope.json'));root=A/'evaluations'/('final-replay-'+fp if mode=='final' else 'initial-registered-supplement-'+fp);root.mkdir(exist_ok=True,parents=True);driver_hash=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest();identity={'source':m,'scope':scope,'driver_sha256':driver_hash,'case_driver_sha256':hashlib.sha256((A/'analysis_tools/run_exact_cases.py').read_bytes()).hexdigest(),'mode':mode,'workers':8};freeze=root/'registered_freeze.json'
if freeze.exists():assert json.load(freeze.open())==identity,'frozen source/driver/scope changed; use separate final fingerprint directory'
else:freeze.write_text(json.dumps(identity,indent=2))
initial=json.load(open(A/'compatible_initial_index.json')) if mode=='initial' else []
for b in scope['batches']:
 assert f.evaluation_manifest()==m
 cases=[]
 for w in scope['contexts']:
  for s in scope['strategies']:
   if b%s['attn_dp']:continue
   cases.append({'workload':w,'batch':b,'adp':s['attn_dp'],'ep':s['ep'],'atp':s['attn_tp'],'dcp':s['dcp'],'partition':s['pp_partition'], 'expert_tp':mode=='final', 'projection_tp':mode=='final'})
 out=root/f'registered-batch-{b}';out.mkdir(exist_ok=True);cf=out/'cases.json';cf.write_text(json.dumps(cases,indent=2))
 if mode=='initial' and not (out/'raw_results.jsonl').exists():
  wanted={(c['workload'],b,c['adp'],c['atp'],c['dcp'],tuple(c['partition'])) for c in cases};seeds=[x['record'] for x in initial if (x['record']['workload'],x['record']['batch_size'],x['record']['dp'],x['record']['attn_tp'],x['record']['dcp'],tuple(x['record']['pp_partition'])) in wanted];assert len({r['case_id'] for r in seeds})==len(seeds)
  (out/'raw_results.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in seeds));(out/'evaluation_manifest.json').write_text(json.dumps(m,indent=2))
 cmd=[sys.executable,str(A/'analysis_tools/run_exact_cases.py'),'--cases',str(cf),'--output-dir',str(out),'--workers','8'];print('REGISTERED_REPLAY',mode,b,flush=True)
 with (root/'registered_commands.jsonl').open('a') as log:log.write(json.dumps({'argv':cmd,'fingerprint':fp,'driver_sha256':driver_hash,'time':datetime.datetime.now(datetime.timezone.utc).isoformat()})+'\n')
 subprocess.run(cmd,cwd='/workspace/rooflang',env={**os.environ,'PYTHONPATH':'/workspace','WORKERS':'8'},check=True)
 rows=[json.loads(l) for l in (out/'raw_results.jsonl').open()];assert len(rows)==len(cases);assert all(r['status'] in ('ok','oom') and r['source_fingerprint']==fp for r in rows);assert f.evaluation_manifest()==m
(root/'registered_completed.json').write_text(json.dumps({'complete':True,'fingerprint':fp,'identity_sha256':hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest(),'time':datetime.datetime.now(datetime.timezone.utc).isoformat()}));print('REGISTERED_REPLAY_COMPLETE',root,flush=True)
