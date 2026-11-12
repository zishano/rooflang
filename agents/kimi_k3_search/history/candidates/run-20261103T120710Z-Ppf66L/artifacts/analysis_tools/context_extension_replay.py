"""Actual per-batch registered context replay using existing evaluator, no OOM pruning across batches."""
import pathlib,json,subprocess,os,sys,datetime,hashlib
from rooflang.programs.experiments import find_pareto_frontier as f
f._select_model('kimi_k3');A=pathlib.Path('/workspace/artifacts');mode=sys.argv[1];assert mode in ('initial','final','parent');m=f.evaluation_manifest();fp=m['source_fingerprint'];assert mode!='initial' or fp=='59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f'
root=A/'evaluations'/('initial-context-extension-'+fp if mode=='initial' else 'parent-context-supplement-'+fp if mode=='parent' else 'final-replay-'+fp)/'historical-contexts';root.mkdir(exist_ok=True,parents=True)
strategies=json.load(open(A/'full_strategy_registry.json'));contexts=['decode-32k','decode-64k','decode-128k'];batches=[1,2,4,8,16,32,64,128,256,512,1024]
registered=[];invalid=[]
for b in batches:
 for w in contexts:
  for s in strategies:
   c={'workload':w,'batch':b,'adp':s['attn_dp'],'ep':s['ep'],'atp':s['attn_tp'],'dcp':s['dcp'],'partition':s['pp_partition']}
   (invalid if b%c['adp'] else registered).append(c)
protocol={'source_fingerprint':fp,'mode':mode,'contexts':contexts,'batches':batches,'workers':8,'strategies':strategies,'legal_targets':registered,'invalid_targets':[{'case':c,'status':'INVALID','reason':'batch%ADP!=0; HybridConfig.validate requires full integer local batch'} for c in invalid],'script_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),'no_exploration_or_parent_seed':mode=='final','created':datetime.datetime.now(datetime.timezone.utc).isoformat()}
old=root/'extension_protocol.json'
if old.exists():assert json.load(old.open())['source_fingerprint']==fp
old.write_text(json.dumps(protocol,indent=2));(root/'frozen_source_manifest.json').write_text(json.dumps(m,indent=2))
for b in batches:
 assert f.evaluation_manifest()==m
 out=root/f'batch-{b}';out.mkdir(exist_ok=True);cases=[c for c in registered if c['batch']==b];cf=out/'cases.json';cf.write_text(json.dumps(cases,indent=2))
 if mode=='initial' and not (out/'raw_results.jsonl').exists():
  seeds=[x['record'] for x in json.load(open(A/'compatible_initial_index.json')) if x['record']['workload'] in contexts and x['record']['batch_size']==b]
  (out/'raw_results.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in seeds));(out/'evaluation_manifest.json').write_text(json.dumps(m,indent=2))
 cmd=[sys.executable,str(A/'analysis_tools/run_exact_cases.py'),'--cases',str(cf),'--output-dir',str(out),'--workers','8'];print('CONTEXT_EXTENSION',b,flush=True)
 subprocess.run(cmd,cwd='/workspace/rooflang',env={**os.environ,'PYTHONPATH':'/workspace','WORKERS':'8'},check=True)
 rows=[json.loads(l) for l in (out/'raw_results.jsonl').open()];assert len(rows)==len(cases);assert all(r['status'] in ('ok','oom') and r['source_fingerprint']==fp for r in rows)
 assert f.evaluation_manifest()==m
(root/'run_completed.json').write_text(json.dumps({'completed':True,'source_fingerprint':fp,'targets':len(registered),'invalid':len(invalid)}));print('CONTEXT_EXTENSION_COMPLETE',root,flush=True)
