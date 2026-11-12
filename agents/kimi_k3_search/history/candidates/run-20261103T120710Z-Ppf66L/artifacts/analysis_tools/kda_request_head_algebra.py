"""Independent toy FP64 head-vs-request ownership algebra; not GPU recurrence numerics."""
import numpy as np,json,pathlib,hashlib
rng=np.random.default_rng(3208);B,H,K,D=8,8,4,16
q,k,v=[rng.normal(size=(B,H,K)) for _ in range(3)];old=rng.normal(size=(B,H,K,K));convold=rng.normal(size=(B,H,3,K));wo=rng.normal(size=(H*K,D));alpha=.9
new=alpha*old+np.einsum('bhk,bhl->bhkl',v,k);convnew=np.concatenate((convold[:,:,1:,:],q[:,:,None,:]),axis=2);y=np.einsum('bhkl,bhl->bhk',new,q);flat=y.reshape(B,H*K);norm=flat/np.sqrt(np.mean(flat*flat,axis=1,keepdims=True)+1e-6);reference=norm@wo
checks=[]
for E in (2,4,8):
 heads=[];grid=[]
 for rank in range(E):
  lo,hi=rank*H//E,(rank+1)*H//E;heads.append(np.einsum('bhkl,bhl->bhk',new[:,lo:hi],q[:,lo:hi]));grid +=[(b,h) for b in range(B) for h in range(lo,hi)]
 parent=np.concatenate(heads,axis=1).reshape(B,H*K);parent/=np.sqrt(np.mean(parent*parent,axis=1,keepdims=True)+1e-6);parent_out=sum(parent[:,r*H*K//E:(r+1)*H*K//E]@wo[r*H*K//E:(r+1)*H*K//E] for r in range(E))
 outputs=[];newparts=[];convparts=[];batchgrid=[]
 for rank in range(E):
  lo,hi=rank*B//E,(rank+1)*B//E;state=alpha*old[lo:hi]+np.einsum('bhk,bhl->bhkl',v[lo:hi],k[lo:hi]);cv=np.concatenate((convold[lo:hi,:,1:,:],q[lo:hi,:,None,:]),axis=2);z=np.einsum('bhkl,bhl->bhk',state,q[lo:hi]).reshape(hi-lo,H*K);z/=np.sqrt(np.mean(z*z,axis=1,keepdims=True)+1e-6);outputs.append(z@wo);newparts.append(state);convparts.append(cv);batchgrid +=[(b,h) for b in range(lo,hi) for h in range(H)]
 candidate=np.concatenate(outputs);assert sorted(grid)==sorted(batchgrid)==[(b,h) for b in range(B) for h in range(H)];assert len(set(grid))==B*H;assert np.array_equal(np.concatenate(newparts),new) and np.array_equal(np.concatenate(convparts),convnew);assert not np.shares_memory(new,old);assert np.allclose(parent_out,reference,rtol=1e-12,atol=1e-12) and np.allclose(candidate,reference,rtol=1e-12,atol=1e-12)
 checks.append(dict(E=E,head_vs_request_output_max_abs_error=float(np.max(abs(candidate-parent_out))),all_B_H_state_indices_exact_cover=True,separate_old_new_state=True,conv_and_recurrent_new_state_equal=True,full_H_norm_preserved=True))
p=pathlib.Path(__file__);out=dict(status='PASS',checks=checks,script_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),limitation='Toy FP64 independent-head recurrence with full-head RMS and output projection verifies sharding identity, not actual lowprecision KDA recurrence or GPU numerical execution. Fullmodel uses unchanged protected KDA builder/state operations, static index/weight/communication checks separately.')
pathlib.Path('/workspace/artifacts/P32-KDA-request-head-algebra.json').write_text(json.dumps(out,indent=2));print('PASS3 degrees exactstate/conv/headnorm/output algebra')
