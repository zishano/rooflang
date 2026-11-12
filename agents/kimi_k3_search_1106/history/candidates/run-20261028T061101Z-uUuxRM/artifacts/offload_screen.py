import sys,json,os,collections
sys.path.insert(0,'/workspace')
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.programs.models.kimi_k3 import optimization as opt
f._select_model('kimi_k3');original=f.optimize_model_cluster_decode
stats={}
def optimize(g,l,hw,*args,**kwargs):
 g,p=original(g,l,hw,*args,**kwargs)
 gpus,cpus,drams,ssds=opt._cluster_resources(hw)
 gby=collections.defaultdict(list)
 for d in gpus:gby[d.name.split('-',1)[0]].append(d)
 category=os.environ.get('OFFLOAD','nonexpert');quota=float(os.environ.get('QUOTA_GB','1000'))*1e9
 used=collections.Counter();seen=set()
 for k in g.topological_sort():
  if not k.weights:continue
  device=p.get_kernel_device(k).device
  for t in k.weights.values():
   label=repr(t.weight_id)
   expert='_expert' in label
   if (category=='nonexpert' and expert) or (category=='expert' and not expert):continue
   key=(device,t.weight_id)
   if key in seen:continue
   seen.add(key)
   if used[device]+t.size_bytes>quota:continue
   p.set_tensor_memory(t,opt._nearby_memory(device,gby,drams));used[device]+=t.size_bytes
 stats.update({d.name:v for d,v in used.items()})
 p.validate(g)
 return g,p
f.optimize_model_cluster_decode=optimize
c=json.loads(sys.argv[1]);c['pp_partition']=tuple(c['pp_partition'])
r=f.run_case(f.Case(**c));print(json.dumps({'record':r,'offload_bytes':stats}),flush=True)
