"""Actual graph, ownership, math and KDA weight/state ledger; no evaluator mutation."""
import pathlib,json,sys,collections
from fractions import Fraction
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.programs.models.kimi_k3.hybrid import HybridConfig,optimize_model_hybrid_decode
from rooflang.language.kernels.comm import CommKernel
from rooflang.runtime.simulator import Simulator
A=pathlib.Path('/workspace/artifacts');name=sys.argv[1];f._select_model('kimi_k3');m=f.evaluation_manifest();args=f.declare_model(batch_size=8,seq_prefill=8192,decode=True);hw=f.build_hardware('gb300',8);g,p,meta=optimize_model_hybrid_decode(args[0],args[1],hw,*args[2:],config=HybridConfig(batch=8,context=8192,dpa=8,tp=1,dcp=1,ep=8,pp=1,pp_partition=(93,),expert_tp=True,projection_tp=True))
types={r['layer']:r['type'] for r in meta['layer_records']};weights=[];state=[];work=collections.defaultdict(Fraction);bytype=collections.defaultdict(lambda:collections.defaultdict(Fraction));comms=collections.Counter();reads=collections.Counter();resident=collections.Counter()
for k in g.kernels:
 lid=getattr(k,'layer_id',None);typ=types.get(lid,'unavailable')
 for dt,v in (k.flops_by_dtype or {Simulator._infer_dtype(k):k.flops}).items():work[dt]+=Fraction(v);bytype[typ][dt]+=Fraction(v)
 if isinstance(k,CommKernel):comms[(typ,getattr(k,'label',type(k).__name__))]+=1
 else:reads[p.get_kernel_device(k).device.name]+=k.loaded_weight_bytes
 for port,t in k.weights.items():
  mem=p.get_tensor_memory(t).name;resident[mem]+=t.size_bytes
  if typ=='KDA' and getattr(k,'attention_group',None) is not None:weights.append(dict(layer=lid,group=k.attention_group,port=port,weight_id=repr(t.weight_id),shape=list(t.shape),dtype=t.dtype,bytes=t.size_bytes,memory=mem,consumer_device=p.get_kernel_device(k).device.name,read_fraction=k.weight_read_fraction))
for k in meta['preloads']:
 if types[getattr(k,'layer_id',None)]=='KDA':
  for port,t in k.outputs.items():state.append(dict(layer=k.layer_id,group=getattr(k,'attention_group',None),label=getattr(k,'label',None),port=port,shape=list(t.shape),dtype=t.dtype,bytes=t.size_bytes,memory=p.get_tensor_memory(t).name))
assert f.evaluation_manifest()==m
out=dict(candidate=name,source_fingerprint=m['source_fingerprint'],contract=meta['contract'],layer_records=meta['layer_records'],kda_layout_policy=meta.get('kda_layout_policy'),KDA_weights=weights,KDA_old_state=state,full_work_by_dtype_exact={k:str(v) for k,v in work.items()},work_by_layer_type={k:{dt:str(v) for dt,v in vs.items()} for k,vs in bytype.items()},comm_counts={str(k):v for k,v in comms.items()},loaded_weight_bytes_by_device=dict(reads),resident_weight_bytes_by_memory=dict(resident),preload_bytes=sum(t.size_bytes for k in meta['preloads'] for t in k.outputs.values()),holds=len(meta['holds']),limitations='Actual graph/placement and dtype cost ledger; numerical GPU execution unavailable')
(A/(name+'-mixed-attention-audit.json')).write_text(json.dumps(out,indent=2,default=lambda x:float(x) if isinstance(x,Fraction) else str(x)));print(name,meta['contract'],len(weights),len(state),flush=True)
