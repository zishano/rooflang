import pathlib,json,hashlib,subprocess,sys,os,datetime
from rooflang.programs.experiments import find_pareto_frontier as f
f._select_model('kimi_k3');m=f.evaluation_manifest();assert m['source_fingerprint']=='59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f';A=pathlib.Path('/workspace/artifacts');parts=[[44,49],[48,45],[49,44]]
identity={'source_fingerprint':m['source_fingerprint'],'case_driver_hash':hashlib.sha256((A/'analysis_tools/run_exact_cases.py').read_bytes()).hexdigest(),'strategies':[{'pp':2,'ep':4,'atp':4,'adp':1,'dcp':4,'partition':p} for p in parts],'contexts':['decode-8k','decode-16k'],'batches':[1,2,4,8,16,32,64,128,256,512,1024]};fp=hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest();root=A/'evaluations'/('initial-pp-supplement-'+fp);root.mkdir(exist_ok=True);(root/'frozen_replay_identity.json').write_text(json.dumps(identity,indent=2))
(A/'pp_initial_replay_root.json').write_text(json.dumps({'root':str(root),'replay_fingerprint':fp,'identity':identity},indent=2))
for b in identity['batches']:
 assert f.evaluation_manifest()==m
 out=root/f'batch-{b}';out.mkdir(exist_ok=True);cases=[{'workload':ctx,'batch':b,'adp':1,'ep':4,'atp':4,'dcp':4,'partition':p} for ctx in identity['contexts'] for p in parts];casefile=out/'cases.json';casefile.write_text(json.dumps(cases,indent=2))
 cmd=[sys.executable,str(A/'analysis_tools/run_exact_cases.py'),'--cases',str(casefile),'--workers','8','--output-dir',str(out)];print('PP_FINAL_REPLAY',b,flush=True);subprocess.run(cmd,env={**os.environ,'PYTHONPATH':'/workspace','WORKERS':'8'},cwd='/workspace/rooflang',check=True)
 assert f.evaluation_manifest()==m
 records=[json.loads(l) for l in open(out/'raw_results.jsonl')];assert len(records)==6 and all(r['status'] in ('ok','oom') for r in records)
(root/'run_completed.json').write_text(json.dumps({'complete':True,'identity':identity,'ended_at':datetime.datetime.now(datetime.timezone.utc).isoformat()},indent=2));print('PP_REPLAY_COMPLETED',root,flush=True)
