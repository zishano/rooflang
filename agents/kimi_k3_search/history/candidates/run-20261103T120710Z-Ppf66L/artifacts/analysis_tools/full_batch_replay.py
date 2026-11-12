"""Supervised CLI driver: separate batch directories prevent automatic OOM pruning.
No model/evaluator mutation; a single worker pool is live at a time.
"""
import pathlib,json,subprocess,sys,os,hashlib,datetime
from rooflang.programs.experiments import find_pareto_frontier as f
f._select_model('kimi_k3');m=f.evaluation_manifest();A=pathlib.Path('/workspace/artifacts');mode=sys.argv[1];root=A/'evaluations'/('final-replay-'+m['source_fingerprint'] if mode=='final' else 'initial-domain-supplement-'+m['source_fingerprint']);root.mkdir(parents=True,exist_ok=True)
(root/'frozen_source_manifest.json').write_text(json.dumps(m,indent=2));script_hash=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
(root/'replay_protocol.json').write_text(json.dumps({'mode':mode,'source_fingerprint':m['source_fingerprint'],'driver_sha256':script_hash,'batches':[1,2,4,8,16,32,64,128,256,512,1024],'contexts':['decode-8k','decode-16k'],'strategies':str(A/'strategy_registry.json'),'workers':8,'one_pool_at_a_time':True,'per_batch_subdirectories':'Avoid initial/earlier candidate OOM suppressing later candidate executions','started_at':datetime.datetime.now(datetime.timezone.utc).isoformat()},indent=2))
for batch in (1,2,4,8,16,32,64,128,256,512,1024):
 assert f.evaluation_manifest()==m,'source changed during replay'
 out=root/f'batch-{batch}';out.mkdir(exist_ok=True)
 if mode=='initial' and not (out/'raw_results.jsonl').exists():
  records={}
  for x in json.load(open(A/'compatible_initial_index.json')):
   r=x['record']
   if r['batch_size']==batch:records[r['case_id']]=r
  for p in (A/'evaluations').glob('initial*/*results.jsonl'):
   for l in open(p):
    r=json.loads(l)
    if r['batch_size']==batch:records[r['case_id']]=r
  (out/'raw_results.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in records.values()));(out/'evaluation_manifest.json').write_text(json.dumps(m,indent=2,sort_keys=True)+'\n')
 command=[sys.executable,'-m','rooflang.programs.experiments.find_pareto_frontier','--model','kimi_k3','--hardware','gb300','--gpu-counts','8','--parallel-families','hybrid','--workloads','decode-8k','decode-16k','--pp-degrees','1','2','4','8','--attn-tp-degrees','1','2','4','8','--dcp-degrees','1','2','4','8','--hybrid-batch-sizes',str(batch),'--workers','8','--no-plot','--output-dir',str(out)]
 print('REPLAY',mode,'B',batch,' '.join(command),flush=True)
 with (root/'commands.jsonl').open('a') as log:log.write(json.dumps({'argv':command,'source_fingerprint':m['source_fingerprint'],'driver_sha256':script_hash,'time':datetime.datetime.now(datetime.timezone.utc).isoformat()})+'\n')
 result=subprocess.run(command,cwd='/workspace/rooflang',env={**os.environ,'PYTHONPATH':'/workspace','WORKERS':'8'})
 if result.returncode:raise SystemExit(result.returncode)
 assert f.evaluation_manifest()==m,'source changed during replay'
 records=[json.loads(l) for l in open(out/'raw_results.jsonl')]
 if any(r['status'] not in ('ok','oom') for r in records):raise RuntimeError(('unresolved errors',str(out)))
(root/'run_completed.json').write_text(json.dumps({'completed':True,'source_fingerprint':m['source_fingerprint'],'time':datetime.datetime.now(datetime.timezone.utc).isoformat()},indent=2));print('REPLAY_COMPLETED',root,flush=True)
