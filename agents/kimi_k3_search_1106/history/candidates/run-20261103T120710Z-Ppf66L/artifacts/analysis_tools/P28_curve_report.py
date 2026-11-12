"""Independent complete-target/source/eligibility/formula audit and trial table. No metric changes."""
import pathlib,json,csv,hashlib,collections,math,datetime
A=pathlib.Path('/workspace/artifacts');C='f72685dffef80c97d6ec15c880a617b63a1c716e623734e4467dafe9e8829941';P='e3cefeab6b10c247c2ef008292476c80222a1f4e418865435c04de6b01255cfa';root=A/'evaluations'/('final-replay-'+C);scope=json.load(open(A/'P28-fullcurve-scope.json'));fr=json.load(open(root/'P28_trial_freeze.json'));assert fr['source']['source_fingerprint']==C;assert fr['driver_sha256']==hashlib.sha256((A/'analysis_tools/P28_fullcurve.py').read_bytes()).hexdigest();assert fr['exact_case_driver_sha256']==hashlib.sha256((A/'analysis_tools/run_exact_cases.py').read_bytes()).hexdigest()
fields=('workload','hardware','n_gpus','stage','seq_prefill','batch_size','cp','dp','ep','pp_partition','attn_tp','dcp','routing','cache_scope','evaluation_version');key=lambda r:tuple(json.dumps(r.get(f),sort_keys=True) for f in fields)
def load(paths,expected_fp):
 out={}
 for p in paths:
  m=json.load(open(p.parent/'evaluation_manifest.json'));assert m['source_fingerprint']==expected_fp
  for n,l in enumerate(p.open(),1):
   r=json.loads(l);assert r['source_fingerprint']==expected_fp;assert key(r) not in out;out[key(r)]={'record':r,'path':str(p),'line':n,'manifest':m}
 return out
candidate=load(root.glob('trial-batch-*/raw_results.jsonl'),C);parent=load((A/'evaluations'/('final-replay-'+P)).glob('registered-batch-*/raw_results.jsonl'),P);initial={key(x['record']):x for x in json.load(open(A/'compatible_initial_index.json'))}
for d in (A/'evaluations').glob('initial*'):
 for p in d.rglob('raw_results.jsonl'):
  for n,l in enumerate(p.open(),1):
   r=json.loads(l);assert r['source_fingerprint']=='59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f';initial[key(r)]={'record':r,'path':str(p),'line':n}
metrics=['tokens_per_s_user_overlapped','tokens_per_s_gpu_overlapped','latency_ms','state_ready_ms','peak_hbm_gb_overlapped'];eligible=lambda r:r.get('status')=='ok' and r.get('contract',{}).get('status')=='PASS' and r.get('memory_feasible_overlapped') is True
expected={};rows=[];status=collections.Counter();eligible_count=0;gains=[];memdelta=[]
for b in scope['batches']:
 for w in scope['contexts']:
  for s in scope['strategies']:
   t={'workload':w,'hardware':'gb300','n_gpus':8,'stage':'decode','seq_prefill':int(w[7:-1])*1024,'batch_size':b,'cp':1,'dp':s['adp'],'ep':s['ep'],'pp_partition':s['partition'],'attn_tp':s['atp'],'dcp':s['dcp'],'routing':'approximate_balanced_routing','cache_scope':'snapshot_no_append','evaluation_version':'hybrid-audit-v1'};k=key(t);expected[k]=t;c=candidate.get(k);p=parent[k]
   if c:
    r=c['record'];status[r['status']]+=1;assert r['expert_tp'] is True and r['projection_tp'] is True;assert r['status'] in ('ok','oom')
    if r['status']=='ok':
     assert r['contract']['status']=='PASS'
     assert math.isclose(r['tokens_per_s_user'],1000/r['latency_ms'],rel_tol=1e-12)
     assert math.isclose(r['tokens_per_s_gpu_overlapped'],b*len(s['partition'])*r['tokens_per_s_user_overlapped']/8,rel_tol=1e-12)
   for name,base in [('parent_P27',p),('initial',initial.get(k))]:
    br=base['record'] if base else {};cr=c['record'] if c else {};ok=eligible(br) and eligible(cr);x={'comparison':name,'optimization_track':'A' if name=='parent_P27' else 'B','workload_key':json.dumps({f:t[f] for f in fields if f not in ['cp','dp','ep','pp_partition','attn_tp','dcp']},sort_keys=True),'model_semantics_hash':fr['source']['source_hashes']['programs/models/kimi_k3/model.py'],'precision_config_hash':fr['source']['source_hashes']['programs/models/kimi_k3/config.py'],'strategy':json.dumps(s,sort_keys=True),'candidate_manifest':'P28-sharding-manifests.json','baseline_manifest':'P27-full-sharding-manifests.json' if name=='parent_P27' else 'full_sharding_manifests.json','batch':b,'context':w,'baseline_status':br.get('status','MISSING_BASELINE'),'candidate_status':cr.get('status','UNTESTED'),'paired_eligible':ok}
    for side,ref,r in [('baseline',base,br),('candidate',c,cr)]:
     x[side+'_raw_path']=ref['path'] if ref else '';x[side+'_raw_line']=ref['line'] if ref else '';x[side+'_source_fingerprint']=r.get('source_fingerprint','');x[side+'_contract']=json.dumps(r.get('contract'),sort_keys=True);x[side+'_memory_feasible_overlapped']=r.get('memory_feasible_overlapped');
     for m in metrics:x[side+'_'+m]=r.get(m)
    for m in metrics:x[m+'_change_pct']=(100*(br[m]-cr[m])/br[m] if m in ('latency_ms','state_ready_ms') else 100*(cr[m]/br[m]-1)) if ok else None
    if name=='parent_P27' and ok:
     eligible_count+=1;gains.append(x[metrics[0]+'_change_pct']);memdelta.append(cr[metrics[-1]]-br[metrics[-1]])
    rows.append(x)
assert set(candidate)<=set(expected);complete=(root/'P28_trial_completed.json').exists() and len(candidate)==len(expected)==110
with (A/'P28-fullcurve-comparison.csv').open('w') as f:
 wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
lines=['# P28 complete-curve trial versus frozen parent P27 and immutable INITIAL','','Overlapped is an ideal simulation projection. P28 is a trial, not retained. All signs remain unrounded in CSV; OOM/ineligible pairs have no percentages.']
for comparison in ['parent_P27','initial']:
 for w in scope['contexts']:
  for s in scope['strategies']:
   rs=[x for x in rows if x['comparison']==comparison and x['context']==w and x['strategy']==json.dumps(s,sort_keys=True)];assert len(rs)==11
   lines+=['',f'## {comparison} {w} {s}','','|B|status before→after|contract before→after|memory before→after|user before→after|change%|GPU before→after|change%|Original ms before→after|reduction%|state ms before→after|reduction%|HBM GB before→after|change%|','|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
   for x in rs:
    cells=[str(x['batch']),x['baseline_status']+'→'+x['candidate_status'],x['baseline_contract']+'→'+x['candidate_contract'],str(x['baseline_memory_feasible_overlapped'])+'→'+str(x['candidate_memory_feasible_overlapped'])]
    for m in metrics:cells.extend([str(x['baseline_'+m])+'→'+str(x['candidate_'+m]),str(x[m+'_change_pct'])])
    lines.append('|'+ '|'.join(cells)+'|')
(A/'P28-fullcurve-comparison.md').write_text('\n'.join(lines)+'\n');summary={'status':'PASS' if complete else 'RUNNING_INCOMPLETE','actual':len(candidate),'expected':110,'source':C,'parent':P,'statuses':dict(status),'eligible_parent_pairs':eligible_count,'positive_parent_pairs':sum(g>0 for g in gains),'negative_parent_pairs':sum(g<0 for g in gains),'exact_zero_parent_pairs':sum(g==0 for g in gains),'min_parent_gain_pct':min(gains) if gains else None,'max_parent_gain_pct':max(gains) if gains else None,'significant_parent_pairs':sum(g>=5 for g in gains),'all_paired_peak_HBM_increase':all(d>0 for d in memdelta),'parent_peak_HBM_increase_GB_range':[min(memdelta),max(memdelta)] if memdelta else None,'table_rows':len(rows),'complete11row_comparison_tables':20,'csv_sha256':hashlib.sha256((A/'P28-fullcurve-comparison.csv').read_bytes()).hexdigest(),'tool_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'not_final_acceptance':True};(A/'P28-fullcurve-independent-verification.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary))
