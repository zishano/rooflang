"""Public shape-based KDA strategy selection using unchanged kernel service costs.
No Simulator.run, measured-answer table, GPU cache credit or cost modification.
The proxy excludes contention/dependency gaps; official evaluation is separate.
"""
import collections
from rooflang.programs.models.kimi_k3.kda_tp import build_kda_tp
from rooflang.language.kernels.comm import CommKernel,Scatter,Gather
from rooflang.language.tensor import Tensor
from rooflang.runtime.simulator import Simulator

def estimate_kda_layout(batch,ep,tp,expand_batch):
 adp=ep//tp;assert batch%adp==0;b=batch//adp;core=expand_batch(build_kda_tp(tp,1),b,0);sim=Simulator(core.graph,core.placement,core.hardware);excluded=set(core.operations['state_preload']+core.operations['hidden_input']+core.operations['measurement_start']+core.operations['step_start']);local=collections.Counter();network=collections.Counter();weights=collections.Counter()
 for k in core.graph.kernels:
  if k in excluded:continue
  dev,stream,cap,parts=sim._resolve(k);assert stream==0;ct,mt,alpha,xfer,_=sim._base_times(k,dev,parts);lt=max(ct,mt);nt=alpha+xfer
  targets=parts if isinstance(k,CommKernel) and parts else (dev,)
  for d in targets:
   r=int(d.name.split('-')[-1]);local[r]+=lt;network[r]+=max(0,nt-lt)
  for t in k.weights.values():weights[int(dev.name.split('-')[-1])]+=t.size_bytes
 l={a*tp+r:local[r] for a in range(adp) for r in range(tp)};n={a*tp+r:network[r] for a in range(adp) for r in range(tp)};w={a*tp+r:weights[r] for a in range(adp) for r in range(tp)}
 if adp>1:
  devs=sorted((d for d in core.hardware.nodes if getattr(d,'kind',None)=='gpu'),key=lambda x:x.name);parts=[devs[a*tp] for a in range(adp)]
  for cls in (Scatter,Gather):
   k=cls(batch*7168*2,adp,dim=0);ct,mt,alpha,xfer,_=sim._base_times(k,parts[0],parts)
   for d in parts:n[int(d.name.split('-')[-1])]+=alpha+xfer
 score=max(max(l[r],n[r]) for r in l)
 return dict(batch=batch,ep=ep,tp=tp,adp=adp,local_us=dict(l),network_excess_us=dict(n),weight_resident_bytes=dict(w),optimistic_overlap_proxy_us=score,scope='isolated KDA groups + request Scatter/Gather, zero dependency gaps/contention, uses existing Simulator._base_times without running Simulator; no workload throughput claim')

def choose_kda_layout(batch,ep,declared_tp,expand_batch):
    options=[estimate_kda_layout(batch,ep,tp,expand_batch)
             for tp in (1,2,4,8) if ep%tp==0 and batch%(ep//tp)==0]
    chosen=min(options,key=lambda x:(x['optimistic_overlap_proxy_us'],
                                     x['tp']!=declared_tp,-x['tp']))
    return {'policy':'minimum_uncontended_KDA_max_rank_local_network_service_v1',
            'selected_tp':chosen['tp'],'selected_adp':chosen['adp'],
            'declared_mla_tp':declared_tp,'options':options,
            'units':'microseconds and bytes',
            'limitations':'isolated service proxy, not an executed schedule or official throughput; all actual selected weights/state/communications are rebuilt and evaluated normally'}
