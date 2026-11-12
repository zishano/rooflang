"""Uncontended service proxy from existing kernel costs, NOT official throughput/schedule."""
import pathlib,json,collections,hashlib
from rooflang.programs.models.kimi_k3.kda_tp import build_kda_tp
from rooflang.programs.models.kimi_k3.hybrid import expand_batch
from rooflang.language.kernels.comm import CommKernel,Scatter,Gather
from rooflang.language.tensor import Tensor
from rooflang.runtime.simulator import Simulator

def estimate(batch,ep,tp):
 adp=ep//tp;assert batch%adp==0;b=batch//adp;core=expand_batch(build_kda_tp(tp,1),b,0);sim=Simulator(core.graph,core.placement,core.hardware);excluded=set(core.operations['state_preload']+core.operations['hidden_input']+core.operations['measurement_start']+core.operations['step_start']);local=collections.Counter();network=collections.Counter();weights=collections.Counter();out=[]
 for k in core.graph.kernels:
  if k in excluded:continue
  dev,stream,cap,parts=sim._resolve(k);assert stream==0;ct,mt,alpha,xfer,_=sim._base_times(k,dev,parts);lt=max(ct,mt);nt=alpha+xfer
  targets=parts if isinstance(k,CommKernel) and parts else (dev,)
  for d in targets:
   r=int(d.name.split('-')[-1]);local[r]+=lt;network[r]+=max(0,nt-lt)
  for t in k.weights.values():weights[int(dev.name.split('-')[-1])]+=t.size_bytes
  out.append(dict(label=getattr(k,'label',type(k).__name__),compute_us=ct,memory_us=mt,network_us=nt))
 l={a*tp+r:local[r] for a in range(adp) for r in range(tp)};n={a*tp+r:network[r] for a in range(adp) for r in range(tp)};w={a*tp+r:weights[r] for a in range(adp) for r in range(tp)}
 if adp>1:
  devs=sorted((d for d in core.hardware.nodes if getattr(d,'kind',None)=='gpu'),key=lambda x:x.name);parts=[devs[a*tp] for a in range(adp)]
  for cls in (Scatter,Gather):
   k=cls(batch*7168*2,adp,dim=0);ct,mt,alpha,xfer,_=sim._base_times(k,parts[0],parts)
   for d in parts:n[int(d.name.split('-')[-1])]+=alpha+xfer
 score=max(max(l[r],n[r]) for r in l)
 return dict(batch=batch,ep=ep,tp=tp,adp=adp,local_us=dict(l),network_excess_us=dict(n),weight_resident_bytes=dict(w),optimistic_overlap_proxy_us=score,scope='isolated KDA groups + request Scatter/Gather, zero dependency gaps/contention, uses existing Simulator._base_times without running Simulator; no workload throughput claim')
if __name__=='__main__':
 rows=[]
 for E,T in [(8,8),(4,4),(2,2)]:
  for B in [8,128,512,896,960,1024]:
   options=[estimate(B,E,t) for t in [1,2,4,8] if E%t==0 and B%(E//t)==0];base=next(x for x in options if x['tp']==T);best=min(options,key=lambda x:(x['optimistic_overlap_proxy_us'],-x['tp']));rows.append(dict(batch=B,ep=E,declared_tp=T,best_tp=best['tp'],best_vs_declared_proxy_change_pct=100*(base['optimistic_overlap_proxy_us']/best['optimistic_overlap_proxy_us']-1),options=options));print(E,B,'best',best['tp'],'gainproxy%',rows[-1]['best_vs_declared_proxy_change_pct'],flush=True)
 p=pathlib.Path(__file__);pathlib.Path('/workspace/artifacts/P33-KDA-policy-probe.json').write_text(json.dumps(dict(rows=rows,tool_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),units='us, bytes',limitation='Proxy is optimistic per-device local/network service floor; excludes graph dependency and interference, so gains are hypotheses only. Includes every original kernel cost except explicitly removed probe external/preload roots. No evaluator or cost changes.'),indent=2))
