import pathlib,json
A=pathlib.Path('/workspace/artifacts');roots={'P9':A/'evaluations/final-replay-6ce6079c853e432c96bd529f246195ddb03b0c8c19e6a2f5f6d5295c07ee4cdc/growth','P17':A/'evaluations/final-replay-e6f5406e2fd93ff0d2679282266bb17d945389366cab4151819bca13fca7b899/growth'}
rows={v:{json.loads(l)['case_id']:(json.loads(l),str(p),n) for p in root.glob('growth-batch-*/raw_results.jsonl') for n,l in enumerate(p.open(),1)} for v,root in roots.items()};assert len(rows['P9'])==len(rows['P17'])==15
out=[]
for k,(r,p,n) in rows['P17'].items():
 b,bp,bn=rows['P9'][k];ok=lambda x:x['status']=='ok' and x['contract']['status']=='PASS' and x.get('memory_feasible_overlapped') is True
 out.append({'case_id':k,'parent_status':b['status'],'candidate_status':r['status'],'parent_memory_feasible':b.get('memory_feasible_overlapped'),'candidate_memory_feasible':r.get('memory_feasible_overlapped'),'throughput_change_pct':{m:100*(r[m]/b[m]-1) if ok(r) and ok(b) else None for m in ['tokens_per_s_user_overlapped','tokens_per_s_gpu_overlapped']},'parent_source':b['source_fingerprint'],'candidate_source':r['source_fingerprint'],'parent_raw':[bp,bn],'candidate_raw':[p,n]})
(A/'P9-P17-growth-paired-audit.json').write_text(json.dumps(out,indent=2));print('PASS',len(out),'eligible parent',sum(x['parent_memory_feasible'] is True for x in out),'eligible P17',sum(x['candidate_memory_feasible'] is True for x in out))
