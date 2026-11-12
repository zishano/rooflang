"""Independent raw-line/formula/state/identity checks for P17 report artifacts."""
import csv,json,pathlib,math,hashlib,collections,datetime
A=pathlib.Path('/workspace/artifacts');rows=list(csv.DictReader((A/'baseline_comparison.csv').open()));errors=[];cache={};counts=collections.Counter()
expected_fp={'initial_to_candidate':'59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f','parent_to_candidate':'6ce6079c853e432c96bd529f246195ddb03b0c8c19e6a2f5f6d5295c07ee4cdc'};candidate_fp='e6f5406e2fd93ff0d2679282266bb17d945389366cab4151819bca13fca7b899'
metrics=('tokens_per_s_user_overlapped','tokens_per_s_gpu_overlapped','latency_ms','state_ready_ms','peak_hbm_gb_overlapped')
def fail(row,reason):errors.append({'pair_id':row.get('pair_id'),'reason':reason})
def raw(row,prefix):
 p=row[prefix+'_raw_path'];n=row[prefix+'_raw_line']
 if not p:return None
 if p not in cache:cache[p]=[json.loads(l) for l in open(p)]
 return cache[p][int(n)-1]
def eq(a,b):return math.isclose(float(a),float(b),rel_tol=1e-12,abs_tol=1e-10)
def eligible(r):return bool(r) and r.get('status')=='ok' and r.get('contract',{}).get('status')=='PASS' and r.get('memory_feasible_overlapped') is True
for row in rows:
 s=json.loads(row['external_strategy']);b=raw(row,'baseline');c=raw(row,'candidate');illegal=int(row['batch'])%s['attn_dp']!=0
 counts[(row['comparison_kind'],row['baseline_status'],row['candidate_status'])]+=1
 if illegal:
  if row['baseline_status']!='INVALID' or row['candidate_status']!='INVALID':fail(row,'illegal batch state')
 for label,r in (('baseline',b),('candidate',c)):
  if not r:continue
  expected_source=candidate_fp if label=='candidate' else expected_fp[row['comparison_kind']]
  if r['source_fingerprint']!=expected_source or row[label+'_source_fingerprint']!=expected_source:fail(row,label+' fingerprint')
  target={'workload':f"decode-{int(row['context'])//1024}k",'seq_prefill':int(row['context']),'batch_size':int(row['batch']),'hardware':'gb300','n_gpus':8,'stage':'decode','parallel_family':'hybrid','cp':s['cp'],'dp':s['dp'],'ep':s['ep'],'pp_partition':s['pp_partition'],'attn_tp':s['attn_tp'],'dcp':s['dcp'],'routing':'approximate_balanced_routing','cache_scope':'snapshot_no_append','evaluation_version':'hybrid-audit-v1'}
  for k,v in target.items():
   if r.get(k)!=v:fail(row,label+' workload/strategy field '+k)
  if row[label+'_status']!=r['status']:fail(row,label+' status')
  if row[label+'_contract'] and json.loads(row[label+'_contract'])!=r.get('contract'):fail(row,label+' contract')
  if row[label+'_memory_feasible_overlapped']!=(str(r['memory_feasible_overlapped']) if 'memory_feasible_overlapped' in r else ''):fail(row,label+' memory state')
  for m in metrics:
   value=row[label+'_'+m]
   if (value=='')!=(r.get(m) is None) or value and not eq(value,r[m]):fail(row,label+' metric '+m)
  if label=='candidate' and '/evaluations/final-replay-' not in row[label+'_raw_path']:fail(row,'candidate is not actual final-replay root')
 both=not illegal and eligible(b) and eligible(c)
 if (row['paired_eligible']=='True')!=both:fail(row,'paired eligibility')
 for m in metrics:
  value=row[m+'_change_pct']
  if not both:
   if value!='':fail(row,'ineligible/OOM percentage '+m)
  else:
   expected=(1-c[m]/b[m])*100 if m in ('latency_ms','state_ready_ms') else (c[m]/b[m]-1)*100
   if value=='' or not eq(value,expected):fail(row,'percentage formula '+m)
 if row['optimization_track']!=('B' if s['ep']>1 else 'A'):fail(row,'P17 actual logical-layout classification')
 if (row['logical_layout_changed']=='True')!=(s['ep']>1):fail(row,'layout-change flag')
 if both:
  gains=[float(row[m+'_change_pct']) for m in metrics[:2]]
  if (row['significant']=='True')!=(min(gains)>=0 and max(gains)>=5):fail(row,'significance')
  if (row['regression']=='True')!=(min(gains)<0):fail(row,'regression')
groups=collections.Counter((r['comparison_kind'],r['context'],r['external_strategy']) for r in rows)
if len(rows)!=1012 or any(n!=11 for n in groups.values()):errors.append({'reason':'complete eleven-row table structure','rows':len(rows)})
g=json.load((A/'baseline_comparison_generation.json').open())
if g['csv_sha256']!=hashlib.sha256((A/'baseline_comparison.csv').read_bytes()).hexdigest():errors.append({'reason':'CSV generation digest'})
for x in g['data_cutpoints']:
 h=hashlib.sha256()
 with open(x['path'],'rb') as f:
  for n,line in enumerate(f,1):
   if n>x['through_line']:break
   h.update(line)
 if h.hexdigest()!=x['prefix_sha256']:errors.append({'reason':'raw prefix changed','path':x['path']})
out={'status':'PASS' if not errors else 'FAIL','rows':len(rows),'errors':errors,'state_counts':{str(k):v for k,v in counts.items()},'eligible_pairs':sum(r['paired_eligible']=='True' for r in rows),'not_final_acceptance':True,'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'independent raw line/state/hash/strict key/formula/unit/layout classification audit; full target coverage and stopping proof remain separate'};(A/'baseline_comparison_independent_verification.json').write_text(json.dumps(out,indent=2));print(out['status'],'rows',len(rows),'errors',len(errors))
if errors:print(errors[:10]);raise SystemExit(1)
