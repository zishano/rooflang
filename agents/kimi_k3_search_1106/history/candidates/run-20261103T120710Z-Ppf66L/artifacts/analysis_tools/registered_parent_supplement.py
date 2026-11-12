"""Supplement compatible actual parent controls; never a final candidate replay."""
import pathlib,json,hashlib,subprocess,os,sys,datetime
from rooflang.programs.experiments import find_pareto_frontier as f
A=pathlib.Path('/workspace/artifacts');f._select_model('kimi_k3');name=sys.argv[1];m=f.evaluation_manifest();assert m==json.load(open(A/'candidates'/name/'evaluation_manifest.json'));fp=m['source_fingerprint'];scope=json.load(open(A/'registered_full_replay_scope.json'));root=A/'evaluations'/('parent-supplement-'+fp);root.mkdir(exist_ok=True);identity=dict(source=m,scope=scope,workers=8,mode='parent_compatible_supplement',candidate=name,driver_sha256=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),case_driver_sha256=hashlib.sha256((A/'analysis_tools/run_exact_cases.py').read_bytes()).hexdigest());freeze=root/'parent_freeze.json'
if freeze.exists():assert json.load(freeze.open())==identity
else:freeze.write_text(json.dumps(identity,indent=2))
def key(r):return r['workload'],r['batch_size'],r['dp'],r['attn_tp'],r['dcp'],tuple(r['pp_partition'])
index={}
for p in sorted((A/'evaluations').rglob('raw_results.jsonl')):
 if root in p.parents:continue
 for n,l in enumerate(p.open(),1):
  r=json.loads(l)
  if r.get('source_fingerprint')!=fp or r.get('status') not in ('ok','oom') or r.get('expert_tp') is not True or r.get('projection_tp') is not True:continue
  if r['status']=='ok' and r.get('contract',{}).get('status')!='PASS':continue
  index.setdefault(key(r),dict(record=r,path=str(p),line=n))
(root/'compatible_seed_index.json').write_text(json.dumps(list(index.values()),indent=2))
for B in scope['batches']:
 assert f.evaluation_manifest()==m
 cases=[dict(workload=w,batch=B,adp=s['attn_dp'],ep=s['ep'],atp=s['attn_tp'],dcp=s['dcp'],partition=s['pp_partition'],expert_tp=True,projection_tp=True) for w in scope['contexts'] for s in scope['strategies'] if B%s['attn_dp']==0];out=root/f'registered-batch-{B}';out.mkdir(exist_ok=True);cf=out/'cases.json';cf.write_text(json.dumps(cases,indent=2))
 if not (out/'raw_results.jsonl').exists():
  seeds=[index[(c['workload'],B,c['adp'],c['atp'],c['dcp'],tuple(c['partition']))]['record'] for c in cases if (c['workload'],B,c['adp'],c['atp'],c['dcp'],tuple(c['partition'])) in index];(out/'raw_results.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in seeds));(out/'evaluation_manifest.json').write_text(json.dumps(m,indent=2))
 cmd=[sys.executable,str(A/'analysis_tools/run_exact_cases.py'),'--cases',str(cf),'--output-dir',str(out),'--workers','8'];print('PARENT_SUPPLEMENT',name,B,flush=True);subprocess.run(cmd,cwd='/workspace/rooflang',env={**os.environ,'PYTHONPATH':'/workspace','WORKERS':'8'},check=True)
 rs=[json.loads(l) for l in (out/'raw_results.jsonl').open()];assert len(rs)==len(cases) and all(r['source_fingerprint']==fp and r['status'] in ('ok','oom') for r in rs)
(root/'parent_completed.json').write_text(json.dumps(dict(complete=True,source_fingerprint=fp,workers=8,time=datetime.datetime.now(datetime.timezone.utc).isoformat())));assert f.evaluation_manifest()==m
