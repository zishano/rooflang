import sys,json,collections
sys.path.insert(0,'/workspace')
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.language.kernels.forward import ReadInput
from fusion_candidate import fuse_experts
from kda_fusion_candidate import fuse_kda
f._select_model('kimi_k3');opt=f.optimize_model_cluster_decode;sim=f.Simulator.run

def optimize(g,l,*args,**kwargs):
 g,p=opt(g,l,*args,**kwargs);fuse_experts(g,p,l);fuse_kda(g,p,l);return g,p
f.optimize_model_cluster_decode=optimize

def run(s):
 stats=collections.defaultdict(lambda:collections.defaultdict(float))
 for k in s._graph.kernels:
  if not k._requires_placement or (isinstance(k,ReadInput) and k is not s._measurement_start):continue
  dev=s._placement.get_kernel_device(k).device
  ct,mt,*_=s._base_times(k,dev,())
  a=stats[type(k).__name__];a['count']+=1;a['ct']+=ct/8;a['mt']+=mt/8;a['max']+=max(ct,mt)/8
  a['weight_GB']+=float(sum(t.size_bytes for t in k.weights.values())*k.weight_read_fraction)/1e9
  a['input_GB']+=float(k.input_bytes)/1e9;a['output_GB']+=float(k.output_bytes)/1e9
 print(json.dumps(stats,indent=2),flush=True)
 raise RuntimeError('cost probe only: simulation intentionally not requested')
f.Simulator.run=run
print(json.dumps(f.run_case(f.Case('decode-8k','gb300',8,2048,1,8,8,(93,)))),flush=True)
