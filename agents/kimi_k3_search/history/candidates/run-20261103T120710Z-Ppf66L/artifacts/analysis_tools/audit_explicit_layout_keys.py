import pathlib,json,dataclasses,hashlib
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.programs.models.kimi_k3.hybrid import HybridConfig
f._select_model('kimi_k3');rows=[]
for expert in [False,True]:
 for projection in [False,True]:
  c=f.Case('decode-8k','gb300',8,8,1,1,8,(93,),'hybrid',8,8,expert_tp=expert,projection_tp=projection);r={**dataclasses.asdict(c),'case_id':c.case_id};assert f._sweep_key(c)==f._record_sweep_key(r);rows.append({'selection':{'expert_tp':expert,'projection_tp':projection},'case_id':c.case_id,'display_id':c.display_id,'sweep_key':f._sweep_key(c)})
assert len({r['case_id'] for r in rows})==4;assert len({json.dumps(r['sweep_key']) for r in rows})==4
assert HybridConfig().expert_tp is False and HybridConfig().projection_tp is False
for flags in [{'expert_tp':'True'},{'projection_tp':1}]:
 try:HybridConfig(**flags).validate()
 except ValueError:pass
 else:raise AssertionError('nonboolflag accepted')
A=pathlib.Path('/workspace/artifacts');out={'status':'PASS','source_fingerprint':f.evaluation_manifest()['source_fingerprint'],'four_layout_cache_identities':rows,'default_API_flags':'False/False','strictbool_validation':'PASS','scope':'case/sweep provenance andinputlegality only; no simulation or changedmetrics','script_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()};(A/'P27-explicit-layout-key-audit.json').write_text(json.dumps(out,indent=2));print('PASS4 unique explicitlayout identities; strictbool/defaults')
