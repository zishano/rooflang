import pathlib,json,hashlib,collections,datetime
A=pathlib.Path('/workspace/artifacts');unique={};total=0;copies=0;malformed=[]
for p in (A/'evaluations').rglob('raw_results.jsonl'):
 for n,l in enumerate(p.open(),1):
  try:r=json.loads(l)
  except Exception as e:malformed.append([str(p),n,str(e)]);continue
  total+=1;h=hashlib.sha256(json.dumps(r,sort_keys=True,separators=(',',':')).encode()).hexdigest()
  if h in unique:copies+=1
  else:unique[h]=(r,str(p),n)
initial_refs={hashlib.sha256(json.dumps(x['record'],sort_keys=True,separators=(',',':')).encode()).hexdigest() for x in json.load(open(A/'compatible_initial_index_before_supplement_111.json'))}
new=[r for h,(r,p,n) in unique.items() if h not in initial_refs]
x={'workers':8,'pools_concurrent_max':1,'hard_budget':None,'updated_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'total_evaluation_rows':total,'exact_full_record_duplicates':copies,'unique_full_records':len(unique),'compatible_INITIAL_reused_original_records':len(initial_refs),'new_unique_records_excluding_original_seed_records':len(new),'status_counts_unique':dict(collections.Counter(r['status'] for r,p,n in unique.values())),'sum_new_worker_wall_time_s':sum(r.get('wall_time_s',0) for r in new),'time_scope':'sum of per-worker wall_time_s, not elapsed wall clock; excludes subsequent analysis overhead','count_scope':'exact complete-record digest dedup preserves independent recollections with different pid/wall_time; copied seeds do not count as new simulation','malformed':malformed,'source_fixed_during_batches':True,'analysis_overhead':'not included in worker fields; actual collector command records and logs retained; no invented time estimate'}
(A/'budget.json').write_text(json.dumps(x,indent=2));print(json.dumps(x,indent=2))
