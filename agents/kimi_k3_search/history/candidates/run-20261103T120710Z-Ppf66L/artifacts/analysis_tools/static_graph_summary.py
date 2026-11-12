"""Read-only actual builder audit; no simulation or evaluator mutations."""
import pathlib,json,sys,collections,re
from fractions import Fraction
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.programs.models.kimi_k3.hybrid import HybridConfig,optimize_model_hybrid_decode
from rooflang.language.kernels.comm import CommKernel
from rooflang.runtime.simulator import Simulator
f._select_model('kimi_k3');A=pathlib.Path('/workspace/artifacts');version=sys.argv[1];manifest=f.evaluation_manifest()
args=f.declare_model(batch_size=8,seq_prefill=8192,decode=True);hw=f.build_hardware('gb300',8);cfg=HybridConfig(batch=8,context=8192,dcp=8,dpa=1,tp=8,ep=8,pp=1,pp_partition=(93,),**{name:True for name,flag in [("expert_tp","--expert-tp"),("projection_tp","--projection-tp")] if flag in sys.argv})
g,p,meta=optimize_model_hybrid_decode(args[0],args[1],hw,*args[2:],config=cfg)
work=collections.defaultdict(Fraction);resident=collections.Counter();reads=collections.Counter();comms=collections.Counter();payloads=collections.Counter();shared=[];routed=[]
for k in g.kernels:
 for dt,v in (k.flops_by_dtype or {Simulator._infer_dtype(k):k.flops}).items():work[dt]+=Fraction(v)
 if isinstance(k,CommKernel):
  comms[type(k).__name__]+=1;payloads[type(k).__name__]+=k.total_bytes
 try:device=p.get_kernel_device(k).device.name
 except KeyError:device='collective'
 for port,t in k.weights.items():
  mem=p.get_tensor_memory(t).name;resident[mem]+=t.size_bytes
  w=t.weight_id
  while isinstance(w,tuple):w=w[0]
  if re.match(r'L\d+_routed_down_',str(w)):
   routed.append({'weight_id':repr(t.weight_id),'shape':list(t.shape),'dtype':t.dtype,'bytes':t.size_bytes,'memory':mem,'consumer_device':device,'layer':getattr(k,'layer_id',None),'port':port})
  if re.match(r'L\d+_sw_down_',str(w)):
   shared.append({'weight_id':repr(t.weight_id),'shape':list(t.shape),'dtype':t.dtype,'bytes':t.size_bytes,'memory':mem,'consumer_device':device,'layer':getattr(k,'layer_id',None),'port':port})
 if not isinstance(k,CommKernel):reads[device]+=k.loaded_weight_bytes
assert f.evaluation_manifest()==manifest
conv=lambda x:float(x) if isinstance(x,Fraction) else x
out={'candidate':version,'source_fingerprint':manifest['source_fingerprint'],'case':{'context':8192,'batch':8,'PP':1,'EP':8,'ADP':1,'ATP':8,'DCP':8,'partition':[93]},'contract':meta['contract'],'flops_by_dtype_exact':{k:str(v) for k,v in work.items()},'resident_weight_bytes_by_memory':dict(resident),'loaded_weight_bytes_by_compute_device':dict(reads),'communication_counts':dict(comms),'logical_collective_payload_sum_bytes':dict(payloads),'routed_down_weight_slices':routed,'routed_down_resident_bytes':sum(t['bytes'] for t in routed),'shared_down_weight_slices':shared,'shared_down_resident_bytes':sum(t['bytes'] for t in shared),'state_preload_bytes':sum(t.size_bytes for k in meta['preloads'] for t in k.outputs.values()),'hold_count':len(meta['holds']),'kernel_count':len(g.kernels),'limitations':'static real graph/placement cost ledger, not runtime critical path or numerical GPU validation'}
(A/(version+'-static-graph-summary.json')).write_text(json.dumps(out,indent=2,default=conv));print(version,'contract',meta['contract']['status'],'shared_down_slices',len(shared),'shared_down_bytes',out['shared_down_resident_bytes'])
