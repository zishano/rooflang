"""Construct through the authorized builder; no simulation/evaluator changes.
Lower bound counts only static weights plus old attention-state preload resident
at measurement start (PP projection multiplies existing tagged footprints).
New state buffers/activation/workspace are deliberately excluded from the bound.
"""
import json,pathlib,collections,gc,hashlib
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.programs.models.kimi_k3.hybrid import HybridConfig,optimize_model_hybrid_decode
f._select_model('kimi_k3');A=pathlib.Path('/workspace/artifacts');manifest=f.evaluation_manifest();rows=json.load(open(A/"static_capacity_audit.json")) if (A/"static_capacity_audit.json").exists() else []
for s in json.load(open(A/'strategy_registry.json')):
 if s['dcp'] != s['attn_tp']:continue
 for context in (8192,16384):
  if any(row["strategy"]==s and row["context"]==context for row in rows):continue
  assert f.evaluation_manifest()==manifest
  args=f.declare_model(batch_size=8,seq_prefill=context,decode=True);hw=f.build_hardware('gb300',8)
  cfg=HybridConfig(batch=8,context=context,dcp=s['dcp'],dpa=s['attn_dp'],tp=s['attn_tp'],ep=s['ep'],pp=s['pp'],pp_partition=tuple(s['pp_partition']))
  g,p,meta=optimize_model_hybrid_decode(args[0],args[1],hw,*args[2:],config=cfg)
  weights=collections.Counter();seen=set();old=collections.Counter()
  for k in g.kernels:
   for t in k.weights.values():
    mem=p.get_tensor_memory(t);identity=(mem.name,t.weight_id);assert identity not in seen;seen.add(identity);weights[mem.name]+=t.size_bytes
  for k in meta['preloads']:
   for t in k.outputs.values():old[p.get_tensor_memory(t).name]+=t.size_bytes/8
  per=[]
  for name in sorted(weights):
   w=weights[name];state=old[name]*s['pp'];cap=288e9
   per.append({'hbm':name,'resident_weight_bytes':w,'old_attention_state_bytes_per_batch':old[name],'projected_old_state_bytes_per_batch':state,'max_batch_from_weight_plus_old_state':int((cap-w)//state) if state else None,'B2048_lower_bound_gb':(w+2048*state)/1e9,'B4096_lower_bound_gb':(w+4096*state)/1e9})
  row={'strategy':s,'context':context,'ranks':per,'source_fingerprint':manifest['source_fingerprint'],'max_legal_feasible_batch_relaxed_upper_bound':min(x['max_batch_from_weight_plus_old_state'] for x in per if x['max_batch_from_weight_plus_old_state'] is not None),'limitations':'necessary bound only, includes original PP old-state projection, excludes all new-state/activation/workspace costs; cannot predict exact OOM threshold'};rows.append(row)
  (A/'static_capacity_audit.json').write_text(json.dumps(rows,indent=2));print(s['pp'],s['attn_tp'],s['dcp'],context,row['max_legal_feasible_batch_relaxed_upper_bound'],flush=True)
  del g,p,meta,args,hw;gc.collect()
