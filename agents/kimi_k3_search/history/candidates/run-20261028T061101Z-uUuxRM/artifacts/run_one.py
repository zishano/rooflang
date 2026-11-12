import sys,json,collections,time
sys.path.insert(0,'/workspace')
from rooflang.programs.experiments import find_pareto_frontier as f
f._select_model('kimi_k3')
r=json.load(open('/workspace/artifacts/case_manifest.json'))
case=next(a for a in r if a['case_id']==sys.argv[1])
c=f.Case(**{k:tuple(case[k]) if k=='pp_partition' else case[k] for k in f.Case.__dataclass_fields__})
orig=f.Simulator.run
def run(s):
 t=time.time(); result=orig(s)
 output,path=f._output_path_kernels(s._graph)
 stats=collections.defaultdict(lambda:collections.defaultdict(float)); devices=collections.defaultdict(lambda:collections.defaultdict(float))
 for e in result.trace:
  if e.kernel not in path or e.end_us<=result.measurement_start_us:continue
  k=type(e.kernel).__name__; d=e.device.name
  for target in (stats[k],devices[d]):
   target['count']+=1;target['elapsed']+=e.end_us-e.start_us;target['local']+=e.local_elapsed_time_us;target['network']+=e.network_elapsed_time_us;target['ct']+=e.compute_time_us;target['mt']+=e.memory_time_us
 json.dump({'stats':stats,'devices':devices,'sim_wall':time.time()-t},open(sys.argv[2]+'.trace_summary.json','w'),indent=2)
 return result
f.Simulator.run=run
record=f.run_case(c)
json.dump(record,open(sys.argv[2]+'.json','w'),indent=2)
print(json.dumps(record),flush=True)
