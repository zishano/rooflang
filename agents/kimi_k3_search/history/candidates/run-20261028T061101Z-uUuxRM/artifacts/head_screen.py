import sys,json
sys.path.insert(0,'/workspace')
from rooflang.programs.experiments import find_pareto_frontier as f
import head_candidate
f._select_model('kimi_k3');m=head_candidate.module();f.optimize_model_cluster_decode=m.optimize_model_cluster_decode
c=json.loads(sys.argv[1]);c['pp_partition']=tuple(c['pp_partition'])
print(json.dumps(f.run_case(f.Case(**c)),sort_keys=True),flush=True)
