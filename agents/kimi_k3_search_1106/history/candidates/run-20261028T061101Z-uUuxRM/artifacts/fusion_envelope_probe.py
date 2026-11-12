import sys,json,collections,os
sys.path.insert(0,'/workspace')
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.programs.models.kimi_k3 import optimization as opt
from rooflang.language.kernels.comm import CommKernel
from rooflang.language.kernels.forward import ReadInput, Sampling, Nop
f._select_model('kimi_k3');
if os.environ.get('REDUCED'):
 from rooflang.programs.models.kimi_k3 import model
 model.N_LAYERS=4
original=f.optimize_model_cluster_decode
stats={}
def optimize(g,l,*args,**kwargs):
 g,p=original(g,l,*args,**kwargs)
 # Communication levels form acyclic cuts: no nontrivial multi-rank
 # communication may occur inside a group. Retain read/measurement endpoints.
 levels={};devices={};groups=collections.defaultdict(list)
 for k in g.topological_sort():
  level=max((levels[a] for a in g._dag.predecessors(k)),default=0)
  if isinstance(k,CommKernel):
   participants=p.infer_comm_devices(k)
   device=participants[0] if len(participants)==1 else None
  else:
   device=p._mapping[k].device if k in p._mapping else None
  barrier=(device is None or isinstance(k,(ReadInput, Sampling, Nop))
           or (k.weights and k.weight_read_fraction!=1))
  if barrier or any(devices[a] is not device for a in g._dag.predecessors(k)):
   level+=1
  levels[k]=level;devices[k]=device
  if not barrier:groups[level,device].append(k)
 stats['before']=len(g.kernels);stats['groups']=len(groups)
 if os.environ.get('APPLY'):
  for ks in groups.values():
   if len(ks)>1:opt._fuse_local_decode_group(g,p,ks)
  g.validate();p.validate(g)
 stats['after']=len(g.kernels)
 return g,p
f.optimize_model_cluster_decode=optimize
original_run=f.Simulator.run
def run(sim):
 typ=collections.defaultdict(lambda:collections.defaultdict(float));sums=collections.defaultdict(float)
 for k in sim._graph.kernels:
  if not k._requires_placement or (isinstance(k,ReadInput) and k is not sim._measurement_start):continue
  device=sim._placement.get_kernel_device(k).device
  ct,mt,*_=sim._base_times(k,device,())
  typ[type(k).__name__]['ct']+=ct/8;typ[type(k).__name__]['mt']+=mt/8;typ[type(k).__name__]['max']+=max(ct,mt)/8
  sums['ct']+=ct/8;sums['mt']+=mt/8;sums['max']+=max(ct,mt)/8
 stats['cost']=dict(typ);stats['sums']=dict(sums)
 return original_run(sim)
f.Simulator.run=run
c=json.loads(sys.argv[1]);c['pp_partition']=tuple(c['pp_partition'])
r=f.run_case(f.Case(**c));print(json.dumps({'record':r,'stats':stats}),flush=True)
