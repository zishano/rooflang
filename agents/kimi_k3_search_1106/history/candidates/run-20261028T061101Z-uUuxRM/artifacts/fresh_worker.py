import sys,json,hashlib,collections
sys.path.insert(0,'/workspace')
from rooflang.programs.experiments import find_pareto_frontier as f
from pathlib import Path
f._select_model('kimi_k3')
a=json.loads(sys.argv[1]);a['pp_partition']=tuple(a['pp_partition'])
audit={};original=f.Simulator.run

def run(sim):
 seen=set();weights=collections.defaultdict(float);kv=collections.defaultdict(float)
 for kernel in sim._graph.kernels:
  for tensor in kernel.weights.values():
   memory=sim._placement.get_tensor_memory(tensor)
   ident=(memory,tensor.weight_id) if tensor.weight_id is not None else (memory,id(tensor))
   if ident not in seen:
    seen.add(ident);weights[memory.name]+=float(tensor.size_bytes)
 for footprint in sim._placement.memory_footprints:
  if footprint.role=='kv_cache':kv[footprint.memory.name]+=float(footprint.size_bytes)
 audit['weight_bytes_by_memory']=dict(weights);audit['kv_bytes_by_memory']=dict(kv)
 audit['all_streams_default']=all(x.stream==0 for x in sim._placement._mapping.values())
 return original(sim)
f.Simulator.run=run
r=f.run_case(f.Case(**a));r['placement_audit']=audit
r['optimization_sha256']=hashlib.sha256(Path('/workspace/rooflang/programs/models/kimi_k3/optimization.py').read_bytes()).hexdigest()
print(json.dumps(r,sort_keys=True),flush=True)
