"""Construct through the authorized builder; no simulation/evaluator changes.
Lower bound counts only static weights plus old attention-state preload resident
at measurement start (PP projection multiplies existing tagged footprints).
New state buffers/activation/workspace are deliberately excluded from the bound.
"""
import json,pathlib,collections,gc,hashlib,sys
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.programs.models.kimi_k3.hybrid import HybridConfig,optimize_model_hybrid_decode
f._select_model('kimi_k3');A=pathlib.Path('/workspace/artifacts');manifest=f.evaluation_manifest();selection={name:True for name,flag in [('expert_tp','--expert-tp'),('projection_tp','--projection-tp')] if flag in sys.argv};selection_id=hashlib.sha256(json.dumps(selection,sort_keys=True).encode()).hexdigest()[:12];audit_path=A/('static_capacity_audit-'+manifest['source_fingerprint']+'-'+selection_id+'.json');rows=json.load(audit_path.open()) if audit_path.exists() else []
for s in json.load(open(A/'full_strategy_registry.json')):
 for context in (8192,16384,32768,65536,131072):
  if any(row["strategy"]==s and row["context"]==context for row in rows):continue
  assert f.evaluation_manifest()==manifest
  args=f.declare_model(batch_size=8,seq_prefill=context,decode=True);hw=f.build_hardware('gb300',8)
  cfg=HybridConfig(batch=8,context=context,dcp=s['dcp'],dpa=s['attn_dp'],tp=s['attn_tp'],ep=s['ep'],pp=s['pp'],pp_partition=tuple(s['pp_partition']),**selection)
  g,p,meta=optimize_model_hybrid_decode(args[0],args[1],hw,*args[2:],config=cfg)
  weights=collections.Counter();actual_weights=collections.Counter();seen=set();old=collections.Counter()
  for k in g.kernels:
   for t in k.weights.values():
    mem=p.get_tensor_memory(t);identity=(mem.name,t.weight_id);assert identity not in seen;seen.add(identity);actual_weights[mem.name]+=t.size_bytes
    # A guarded shared-FFN policy can change ownership at other batches.
    # Excluding its whole weight pair is a conservative common lower bound.
    if '_sw_up_' not in repr(t.weight_id) and '_sw_down_' not in repr(t.weight_id):
     weights[mem.name]+=t.size_bytes
  for k in meta['preloads']:
   for t in k.outputs.values():old[p.get_tensor_memory(t).name]+=t.size_bytes/8
  per=[]
  for name in sorted(weights):
   w=weights[name];state=old[name]*s['pp'];cap=next(n.capacity_gb for n in hw.nodes if n.name==name)*1e9
   per.append({'hbm':name,'unavoidable_weight_floor_bytes':w,'actual_B8_resident_weight_bytes':actual_weights[name],'old_attention_state_bytes_per_batch':old[name],'projected_old_state_bytes_per_batch':state,'max_batch_from_weight_plus_old_state':int((cap-w)//state) if state else None,'B2048_lower_bound_gb':(w+2048*state)/1e9,'B4096_lower_bound_gb':(w+4096*state)/1e9})
  row={'strategy':s,'selection_flags':selection,'context':context,'ranks':per,'source_fingerprint':manifest['source_fingerprint'],'max_legal_feasible_batch_relaxed_upper_bound':min(x['max_batch_from_weight_plus_old_state'] for x in per if x['max_batch_from_weight_plus_old_state'] is not None),'limitations':'necessary bound only: excludes entire shared FFN weights to remain valid across guarded ownership changes; includes original PP old-state projection; excludes new-state/activation/workspace costs; cannot predict exact OOM threshold'};rows.append(row)
  audit_path.write_text(json.dumps(rows,indent=2));print(s['pp'],s['attn_tp'],s['dcp'],context,row['max_legal_feasible_batch_relaxed_upper_bound'],flush=True)
  del g,p,meta,args,hw;gc.collect()
