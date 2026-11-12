"""Independent FP64 algebra/index reference; NOT FP4/BF16 GPU numerical validation."""
import numpy as np,json,pathlib,hashlib
A=pathlib.Path('/workspace/artifacts');rng=np.random.default_rng(83027);B,D,H,E,K=3,64,256,4,2
x=rng.normal(size=(B,D));scores=rng.normal(size=(B,E));routes=np.argsort(scores,axis=1)[:,-K:];prob=1/(1+np.exp(-scores));prob=prob/prob.sum(axis=1,keepdims=True);q_up=rng.integers(-7,8,size=(E,D,2*H));q_dn=rng.integers(-7,8,size=(E,H,D));up=q_up*np.repeat(rng.uniform(.002,.02,size=(E,D//32,2*H)),32,axis=1);dn=q_dn*np.repeat(rng.uniform(.002,.02,size=(E,H//32,D)),32,axis=1)
def gated(z):a,b=np.split(z,2,axis=-1);return a/(1+np.exp(-a))*b
def rms(v):return v/np.sqrt(np.mean(v*v,axis=-1,keepdims=True)+1e-6)
expert=np.stack([gated(x@up[e])@dn[e] for e in range(E)],axis=1);reference=sum(prob[np.arange(B),routes[:,k],None]*expert[np.arange(B),routes[:,k]] for k in range(K));routed_up=rng.normal(scale=.01,size=(D,2*D));expected=rms(reference)@routed_up;checks=[]
for T in [1,2,4,8]:
 local=[];gate_cover=[];up_cover=[];down_cover=[]
 for rank in range(T):
  lo,hi=rank*H//T,(rank+1)*H//T;cols=np.r_[lo:hi,H+lo:H+hi];gate_cover+=list(range(lo,hi));up_cover+=list(range(H+lo,H+hi));down_cover+=list(range(lo//32,hi//32))
  partial=np.stack([gated(x@up[e][:,cols])@dn[e][lo:hi] for e in range(E)],axis=1);local.append(sum(prob[np.arange(B),routes[:,k],None]*partial[np.arange(B),routes[:,k]] for k in range(K)))
 assert sorted(gate_cover)==list(range(H)) and sorted(up_cover)==list(range(H,2*H)) and sorted(down_cover)==list(range(H//32))
 reconstructed=sum(local);normalized=rms(reconstructed);actual=sum(normalized[:,r*D//T:(r+1)*D//T]@routed_up[r*D//T:(r+1)*D//T] for r in range(T));assert np.allclose(reference,reconstructed,rtol=1e-12,atol=1e-12);assert np.allclose(expected,actual,rtol=1e-12,atol=1e-12)
 checks.append({'TP':T,'expert_partial_combine_max_abs_error':float(np.max(np.abs(reference-reconstructed))),'globalnorm_then_routedup_row_reduce_max_abs_error':float(np.max(np.abs(expected-actual))),'paired_columns_and_K32_scale_index_coverage':'PASS'})
out={'status':'PASS','checks':checks,'dimensions':{'B':B,'D':D,'H':H,'experts':E,'topk':K},'seed':83027,'script_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),'scope':'independent dense reference vs explicitly sliced expert gated-up/down, fullweightedcombine then globalnorm and routed-up row reduction; originalinteger weights and nonuniform K32 scales preserved','limitations':'FP64 algebra only; no BF16 rounding/FP4 packing or GPU execution; actual896-expert fullmodel proof comes from sourceindex/scale ledgers and protectedgraphcontract'};(A/'P27-expert-tp-algebra-reference.json').write_text(json.dumps(out,indent=2));print('PASS4 TP algebra/index/scale cases')
