import sys,json
sys.path.insert(0,'/workspace')
from rooflang.programs.experiments import find_pareto_frontier as f
from fusion_candidate import fuse_experts
from kda_fusion_candidate import fuse_kda
f._select_model('kimi_k3');original=f.optimize_model_cluster_decode

def optimize(g,l,*args,**kwargs):
 g,p=original(g,l,*args,**kwargs)
 fuse_experts(g,p,l);fuse_kda(g,p,l)
 return g,p
f.optimize_model_cluster_decode=optimize
c=json.loads(sys.argv[1]);c['pp_partition']=tuple(c['pp_partition'])
print(json.dumps(f.run_case(f.Case(**c)),sort_keys=True),flush=True)
