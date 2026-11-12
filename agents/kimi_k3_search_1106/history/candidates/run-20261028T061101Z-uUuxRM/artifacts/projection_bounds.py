import sys,json,collections
sys.path.insert(0,'/workspace')
from rooflang.programs.models.kimi_k3 import model
from rooflang.language.kernels.forward import Gemm,StridedGemm
from rooflang.language.utils import dtype_bytes
G,L,*_=model.declare_model(batch_size=8,seq_prefill=8192,decode=True)
experts={x for l in L for x in l.experts};ks=[k for k in G.kernels if isinstance(k,(Gemm,StridedGemm)) and k not in experts]
for B in [8,16,32,64,128,256,512,1024,2048]:
 col=row=best=0
 for k in ks:
  w=sum(t.size_bytes for t in k.weights.values());ab=dtype_bytes(k.a_dtype);ob=dtype_bytes(k.out_dtype)
  # Standard projection input/output dimensions; gated up output is half N.
  O=k._out_elems/k.M if isinstance(k,StridedGemm) else k.N
  I=k._in_elems/k.M if isinstance(k,StridedGemm) else k.K
  cv=w/8+B*I*ab+B*O*ob/8
  rv=w/8+B*I*ab/8+B*O*ob
  col+=cv;row+=min(cv,rv)
  best+=min(w/t+B*t*min(I*ab,O*ob)/8+B*max(I*ab,O*ob)/8 for t in [1,2,4,8] if k.N%t==0 and k.K%t==0)
 fusion_savings=B*7168*2*(4*69+2*24)/8e6
 print(B,'col_to_min_rowcol_us',(col-row)/8e6,'extra_hybrid_tp_upper_saving_us',(row-best)/8e6,'same_input_fusion_upper_saving_us',fusion_savings,flush=True)
