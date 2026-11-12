"""Actual graph/placement audit for stage-wide edge columns; no evaluator mutation."""
import json,pathlib,sys,collections,hashlib
from fractions import Fraction
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.programs.models.kimi_k3.hybrid import HybridConfig,optimize_model_hybrid_decode
from rooflang.language.kernels.comm import CommKernel
from rooflang.runtime.simulator import Simulator
A=pathlib.Path('/workspace/artifacts');name=sys.argv[1]
f._select_model('kimi_k3');manifest=f.evaluation_manifest();args=f.declare_model(batch_size=8,seq_prefill=8192,decode=True);hw=f.build_hardware('gb300',8)
g,p,meta=optimize_model_hybrid_decode(args[0],args[1],hw,*args[2:],config=HybridConfig(batch=8,context=8192,dpa=8,tp=1,dcp=1,ep=8,pp=1,pp_partition=(93,),expert_tp=True,projection_tp=True))
root=lambda w:root(w[0]) if isinstance(w,tuple) else w
edge=[];work=collections.defaultdict(Fraction);resident=collections.Counter();reads=collections.Counter();comm=collections.Counter()
for k in g.kernels:
 for dt,v in (k.flops_by_dtype or {Simulator._infer_dtype(k):k.flops}).items():work[dt]+=Fraction(v)
 if isinstance(k,CommKernel):comm[type(k).__name__]+=1
 for port,t in k.weights.items():
  m=p.get_tensor_memory(t).name;resident[m]+=t.size_bytes
  if 'emb' in str(root(t.weight_id)).lower() or 'head' in str(root(t.weight_id)).lower() or 'logit' in str(root(t.weight_id)).lower() or 'dense_up' in str(root(t.weight_id)) or 'dense_down' in str(root(t.weight_id)):
   edge.append(dict(weight_id=repr(t.weight_id),root_weight_id=str(root(t.weight_id)),shape=list(t.shape),dtype=t.dtype,bytes=float(t.size_bytes),port=port,memory=m,device=p.get_kernel_device(k).device.name,read_fraction=k.weight_read_fraction,loaded_weight_bytes=float(k.loaded_weight_bytes)))
 if not isinstance(k,CommKernel):reads[p.get_kernel_device(k).device.name]+=k.loaded_weight_bytes
assert f.evaluation_manifest()==manifest
out=dict(candidate=name,source_fingerprint=manifest['source_fingerprint'],contract=meta['contract'],selected_weights=edge,flops_by_dtype_exact={k:str(v) for k,v in work.items()},resident_weight_bytes_by_memory=dict(resident),loaded_weight_bytes_by_device=dict(reads),communication_counts=dict(comm),preload_bytes=sum(t.size_bytes for k in meta['preloads'] for t in k.outputs.values()),holds=len(meta['holds']),kernel_count=len(g.kernels),limitations='Static graph/placement and exact dtype work; not GPU numerical execution or critical-path proof')
(A/(name+'-combined-audit.json')).write_text(json.dumps(out,indent=2,default=lambda x: float(x) if isinstance(x,Fraction) else str(x)));print(name,meta['contract'],'edge_weights',len(edge),flush=True)
