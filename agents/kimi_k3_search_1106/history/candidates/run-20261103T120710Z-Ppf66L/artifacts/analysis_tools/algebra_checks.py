import numpy as np,json,pathlib
rng=np.random.default_rng(20261103);results=[]
for tp in (1,2,4,8):
 v,d,b=32,16,3;W=rng.normal(size=(v,d));ids=np.array([0,13,31]);parts=[W[:,r*d//tp:(r+1)*d//tp][ids] for r in range(tp)];assert np.array_equal(np.concatenate(parts,axis=-1),W[ids]);results.append({'check':'embedding column index coverage + gather exact','tp':tp,'pass':True})
 X=rng.normal(size=(b,d));L=rng.normal(size=(d,v));parts=[X@L[:,r*v//tp:(r+1)*v//tp] for r in range(tp)];assert np.allclose(np.concatenate(parts,axis=-1),X@L,rtol=1e-13,atol=1e-13);results.append({'check':'logits vocabulary columns + full Sampling input','tp':tp,'pass':True})
for c in (1,2,4,8):
 logits=rng.normal(size=(2,24));values=rng.normal(size=(24,5));full=np.exp(logits-logits.max(axis=-1,keepdims=True));full=full/full.sum(axis=-1,keepdims=True);partial=[];lse=[]
 for rank in range(c):
  z=logits[:,rank::c];m=z.max(axis=-1,keepdims=True);s=np.exp(z-m);den=s.sum(axis=-1,keepdims=True);partial.append((s/den)@values[rank::c]);lse.append((m+np.log(den))[:,0])
 z=np.stack(lse);w=np.exp(z-z.max(axis=0));w=w/w.sum(axis=0);merge=sum(w[r,:,None]*partial[r] for r in range(c));assert np.allclose(merge,full@values,rtol=1e-13,atol=1e-13);results.append({'check':'strided KV complete positions + LSE exact softmax merge algebra','dcp':c,'pass':True})
for p in ([47,46],[44,49],[48,45],[49,44]):
 ranges=[];first=0
 for n in p:ranges.extend(range(first,first+n));first+=n
 assert ranges==list(range(93));results.append({'check':'PP complete unique layer coverage','partition':p,'pass':True})
from rooflang.programs.models.kimi_k3.mla_parallel import build_mla_parallel
for tp,c in [(1,1),(4,4),(8,1),(8,8)]:
 before=build_mla_parallel(128,c,tp);after=build_mla_parallel(128,c,tp,fuse_local=True)
 def work(g):
  out={}
  for k in g.graph.kernels:
   for dt,v in (k.flops_by_dtype or {'untyped':k.flops}).items():out[dt]=out.get(dt,0)+v
  return out
 assert work(before)==work(after),(work(before),work(after));assert sum(k.weight_bytes for k in before.graph.kernels)==sum(k.weight_bytes for k in after.graph.kernels)
 def payloads(g):return sorted((type(k).__name__,getattr(k,'total_bytes',0)) for k in g.graph.kernels if type(k).__name__ in ('AllGather','AllToAll'))
 assert payloads(before)==payloads(after);results.append({'check':'opt-in DCP fusion exact dtype FLOPs / physical weights / collective payload','tp':tp,'dcp':c,'pass':True})
pathlib.Path('/workspace/artifacts/algebra_and_cost_checks.json').write_text(json.dumps({'results':results,'status':'PASS','scope':'small algebra and static cost checks; no actual checkpoint weights or GPU numerical execution'},indent=2));print(len(results),'checks PASS')
