import sys,json,collections
sys.path.insert(0,'/workspace')
from rooflang.programs.models.kimi_k3 import model,optimization
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.language.kernels.forward import Gemm
from rooflang.language.hardware.component import Compute
from rooflang.runtime.simulator import Simulator
f._select_model('kimi_k3')
g,l,e,r,k,o=model.declare_model(batch_size=8,seq_prefill=8192,decode=True)
orig={type(a).__name__:0 for a in g.kernels}; before=collections.defaultdict(float)
for a in g.kernels:
 for dtype,flops in (a.flops_by_dtype or {Simulator._infer_dtype(a):a.flops}).items(): before[dtype]+=float(flops)
weights=sum(sum(t.size_bytes for t in a.weights.values()) for a in g.kernels)
g,p=optimization.optimize_model_cluster_decode(g,l,f.build_hardware('gb300',8),e,r,k,o,seq_prefill=8192,cp=1,dp=8,ep=8,pp_partition=[93],n_gpus=8)
after=collections.defaultdict(float)
for a in g.kernels:
 if a._requires_placement:
  for dtype,flops in (a.flops_by_dtype or {Simulator._infer_dtype(a):a.flops}).items():after[dtype]+=float(flops)
assert all(p.get_kernel_device(a).stream==0 for a in p.placed_kernels)
g.validate();p.validate(g)
print(json.dumps({'before_compute_flops':before,'after_compute_flops':after,'logical_weight_bytes':weights,'physical_weight_bytes':sum(t.size_bytes for a in g.kernels for t in a.weights.values()),'kernels':len(g.kernels)},indent=2))
