import sys,json,collections
sys.path.insert(0,'/workspace')
from rooflang.programs.models.kimi_k3 import model,optimization
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.runtime.simulator import Simulator
import head_candidate
model.N_LAYERS=4

def audit(opt,partition,ngpu,degree):
 g,l,e,r,k,o=model.declare_model(batch_size=8,seq_prefill=128,decode=True)
 hw=f.build_hardware('gb300',ngpu)
 g,p=opt.optimize_model_cluster_decode(g,l,hw,e,r,k,o,seq_prefill=128,cp=1,dp=degree,ep=degree,pp_partition=partition,n_gpus=ngpu)
 g.validate();p.validate(g)
 flops=collections.defaultdict(float)
 for a in g.kernels:
  if a._requires_placement:
   for d,v in (a.flops_by_dtype or {Simulator._infer_dtype(a):a.flops}).items():flops[d]+=float(v)
 assert all(a.stream==0 for a in p._mapping.values())
 state=[]
 for layer in l:
  if not layer.is_kda:continue
  fields=layer._decode_copies['cp_dp']
  for sa,store in zip(fields['sa'],fields['state_store']):
   assert sa.B==store.B and sa.H==store.H
   assert p.get_kernel_device(sa).device is p.get_kernel_device(store).device
   assert sa.inputs['state'].shape==store.outputs['state'].shape
   state.append((sa.B,sa.H))
 return {'flops':dict(flops),'kv_bytes':sum(v.size_bytes for v in p.memory_footprints if v.role=='kv_cache'),'states':state}
report=[]
for partition,ngpu,degree in [([4],8,8),([2,2],8,4)]:
 old=audit(optimization,partition,ngpu,degree);new=audit(head_candidate.module(),partition,ngpu,degree)
 assert old['flops']==new['flops'],(old['flops'],new['flops'])
 assert old['kv_bytes']==new['kv_bytes']
 report.append({'partition':partition,'old':old,'head':new})
print(json.dumps(report,indent=2),flush=True)
