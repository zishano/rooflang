"""Exact paired dense index, physical reads and full-model work comparison."""
import pathlib,json,ast,collections,csv
from fractions import Fraction
A=pathlib.Path('/workspace/artifacts');b=json.load(open(A/'P27-edge-audit.json'));c=json.load(open(A/'P30-dense-audit.json'))
q=next((A/'dense_feedback/P27-fresh-ADP8-B8').rglob('weight_consumers.csv'))
with q.open(encoding='utf-8-sig') as f:old=[r for r in csv.DictReader(f) if r['weight_id'].startswith('L0_dense_')]
assert len(old)==4;checks={'contract_PASS':c['contract']['status']=='PASS','actual_dense_shards':len(c['dense_weights'])==32}
for root,up in [('L0_dense_up_w',True),('L0_dense_down_w',False)]:
 rows=[r for r in c['dense_weights'] if r['root_weight_id'].split('/')[0]==root];assert len(rows)==8
 for r in rows:
  rank=int(r['device'].split('-')[-1]);lo,hi=rank*4224,(rank+1)*4224;w=ast.literal_eval(r['weight_id']);assert r['read_fraction']==1.0 and r['dtype']=='fp8'
  if up:assert w==(root,'paired_gate_up_columns',(lo,hi),(33792+lo,33792+hi)) and r['shape']==[7168,8448]
  else:assert w==f'{root}/row:{rank}' and r['shape']==[4224,7168]
 checks[root+'_full_unique_coverage']=sum(r['bytes'] for r in rows)==sum(float(r['bytes']) for r in old if r['weight_id']==root)
for root,up in [('L0_dense_up_s',True),('L0_dense_down_s',False)]:
 rows=[r for r in c['dense_weights'] if r['root_weight_id'].split('/')[0]==root];assert len(rows)==8
 for r in rows:
  rank=int(r['device'].split('-')[-1]);lo,hi=rank*33,(rank+1)*33;w=ast.literal_eval(r['weight_id']);assert r['read_fraction']==1.0 and r['dtype']=='ue8m0'
  if up:assert w==(root,'paired_gate_up_column_blocks',(lo,hi),(264+lo,264+hi)) and r['shape']==[3696]
  else:assert w==f'{root}/row:{rank}' and r['shape']==[1848]
 checks[root+'_scale_block_full_cover']=sum(r['bytes'] for r in rows)==sum(float(r['bytes']) for r in old if r['weight_id']==root)
expected_work={k:Fraction(v) for k,v in b['flops_by_dtype_exact'].items()};expected_work['bf16']+=8*7*7168
checks['full_math_plus_required_reduce_additions']={k:Fraction(v) for k,v in c['flops_by_dtype_exact'].items()}==expected_work
checks['old_state_and_completion_holds_unchanged']=b['preload_bytes']==c['preload_bytes'] and b['holds']==c['holds']
def non_dense(x,field,oldver):
 out=x[field].copy()
 if oldver:
  for r in old:
   loc=r['memory'] if field.startswith('resident') else r['device'];out[loc]-=float(r['bytes'])
 else:
  for r in c['dense_weights']:
   loc=r['memory'] if field.startswith('resident') else r['device'];out[loc]-=r['bytes']
 return out
for field in ['resident_weight_bytes_by_memory','loaded_weight_bytes_by_device']:
 left,right=non_dense(b,field,True),non_dense(c,field,False);checks[field+'_non_dense_unchanged']=all(abs(left[k]-right[k])<1 for k in left)
comm=collections.Counter(c['communication_counts']);comm.subtract(b['communication_counts']);checks['broadcast_and_full_output_reduce_charged']=comm['Broadcast']==comm['BatchedOutputReduce']==1 and all(v==0 for k,v in comm.items() if k not in ('Broadcast','BatchedOutputReduce'))
out=dict(status='PASS' if all(checks.values()) else 'FAIL',checks=checks,source_fingerprint=c['source_fingerprint'],parent_source=b['source_fingerprint'],communication_delta=dict(comm),extra_required_bf16_reduce_FLOPs=8*7*7168,parent_profile_weights=str(q),candidate_graph='P30-dense-audit.json',limitations='Actual graph+index/weight/cost proof and protected contract, toy FP64 algebra separate; no BF16/FP8 numerical GPU execution')
(A/'P30-legality-cost-audit.json').write_text(json.dumps(out,indent=2));print(json.dumps(out));assert all(checks.values())
