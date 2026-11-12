"""Independent small FP64 index/algebra check, not real GPU/dtype numerics."""
import numpy as np,json,pathlib,hashlib
rng=np.random.default_rng(2930);B,D,H,V=3,32,64,48
x=rng.normal(size=(B,D));emb=rng.normal(size=(V,D));logits=rng.normal(size=(D,V));up=rng.normal(size=(D,2*H));down=rng.normal(size=(H,D));idx=np.array([1,4,29]);records=[]
def gate(y):a,b=np.split(y,2,axis=-1);return a/(1+np.exp(-a))*b
for n in [1,2,4,8]:
 e=np.concatenate([emb[idx,r*D//n:(r+1)*D//n] for r in range(n)],axis=-1);l=np.concatenate([x@logits[:,r*V//n:(r+1)*V//n] for r in range(n)],axis=-1)
 parts=[];coverage=[]
 for r in range(n):
  lo,hi=r*H//n,(r+1)*H//n;cols=np.r_[lo:hi,H+lo:H+hi];coverage+=list(cols);parts.append(gate(x@up[:,cols])@down[lo:hi])
 actual=sum(parts);reference=gate(x@up)@down
 assert np.array_equal(e,emb[idx]);assert np.allclose(l,x@logits,rtol=1e-12,atol=1e-12);assert sorted(coverage)==list(range(2*H));assert np.allclose(actual,reference,rtol=1e-12,atol=1e-12)
 records.append(dict(degree=n,embedding_max_error=float(np.max(abs(e-emb[idx]))),logits_max_error=float(np.max(abs(l-x@logits))),dense_max_error=float(np.max(abs(actual-reference))),gate_up_exact_index_coverage=True))
p=pathlib.Path(__file__);out=dict(status='PASS',checks=records,script_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),limitations='Toy FP64 algebra; full graph weight/scale/cost/placement audit and contract required independently; no low precision GPU numerical execution')
pathlib.Path('/workspace/artifacts/P29-P30-algebra-reference.json').write_text(json.dumps(out,indent=2));print('PASS4 degrees edge and paired dense algebra/index')
