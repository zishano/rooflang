"""Per-batch actual boundary evaluation; prevents evaluator OOM pruning larger targets."""
import json,pathlib,sys,subprocess,os
from rooflang.programs.experiments import find_pareto_frontier as f
f._select_model('kimi_k3');manifest=f.evaluation_manifest();A=pathlib.Path('/workspace/artifacts');root=pathlib.Path(sys.argv[1]);root.mkdir(exist_ok=True,parents=True);cases=json.load((A/'growth-boundary-cases.json').open());selection={name:True for name,flag in [('expert_tp','--expert-tp'),('projection_tp','--projection-tp')] if flag in sys.argv};cases=[{**c,**selection} for c in cases];existing=[json.loads(l) for l in (root/'raw_results.jsonl').open()] if (root/'raw_results.jsonl').exists() else []
for batch in sorted({c['batch'] for c in cases}):
 assert f.evaluation_manifest()==manifest
 out=root/f'growth-batch-{batch}';out.mkdir(exist_ok=True);casefile=out/'cases.json';casefile.write_text(json.dumps([c for c in cases if c['batch']==batch],indent=2))
 if not (out/'raw_results.jsonl').exists():
  seed=[r for r in existing if r['batch_size']==batch];(out/'raw_results.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in seed));(out/'evaluation_manifest.json').write_text(json.dumps(manifest,indent=2))
 command=[sys.executable,str(A/'analysis_tools/run_exact_cases.py'),'--cases',str(casefile),'--output-dir',str(out),'--workers','8'];print('GROWTH_BATCH',batch,flush=True);subprocess.run(command,cwd='/workspace/rooflang',env={**os.environ,'PYTHONPATH':'/workspace','WORKERS':'8'},check=True)
 rows=[json.loads(l) for l in (out/'raw_results.jsonl').open()];assert len(rows)==sum(c['batch']==batch for c in cases) and all(r['status'] in ('ok','oom') for r in rows)
assert f.evaluation_manifest()==manifest
(root/'growth_completed.json').write_text(json.dumps({'complete':True,'source_fingerprint':manifest['source_fingerprint'],'actual_targets':len(cases)}))
