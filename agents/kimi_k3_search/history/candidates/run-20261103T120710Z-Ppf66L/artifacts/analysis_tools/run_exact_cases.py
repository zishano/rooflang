"""Select declared Cases through the existing protected run_case semantics.
Does not rewrite workloads, evaluator, model or costs. --workers is explicit.
"""
import argparse,json,pathlib,hashlib
from rooflang.programs.experiments import find_pareto_frontier as f

def main():
 p=argparse.ArgumentParser();p.add_argument('--cases',required=True);p.add_argument('--output-dir',required=True);p.add_argument('--workers',type=int,required=True);a=p.parse_args()
 f._select_model('kimi_k3');out=pathlib.Path(a.output_dir);out.mkdir(parents=True,exist_ok=True);path=out/'raw_results.jsonl';existing=[json.loads(l) for l in open(path)] if path.exists() else [];f._check_run_manifest(out,existing)
 raw=json.load(open(a.cases));cases=[]
 for r in raw:
  for flag in ['expert_tp','projection_tp']:
   if flag in r:assert type(r[flag]) is bool
  c=f.Case(workload=r['workload'],hardware='gb300',n_gpus=8,batch_size=r['batch'],cp=1,dp=r['adp'],ep=r['ep'],pp_partition=tuple(r['partition']),parallel_family='hybrid',attn_tp=r['atp'],dcp=r['dcp'],**{flag:True for flag in ['expert_tp','projection_tp'] if r.get(flag,False)})
  assert sum(c.pp_partition)==93 and c.dp*c.attn_tp==c.ep and c.ep*len(c.pp_partition)==8 and c.batch_size%c.dp==0 and c.attn_tp%c.dcp==0
  cases.append(c)
 (out/'driver_manifest.json').write_text(json.dumps({'driver_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),'cases_sha256':hashlib.sha256(pathlib.Path(a.cases).read_bytes()).hexdigest(),'cases':raw,'workers':a.workers,'evaluation':'existing run_case unchanged','source_fingerprint':f.evaluation_manifest()['source_fingerprint']},indent=2))
 f._run_parallel(cases,a.workers,path,{r['case_id'] for r in existing},grow_batches=False)
if __name__=='__main__':main()
