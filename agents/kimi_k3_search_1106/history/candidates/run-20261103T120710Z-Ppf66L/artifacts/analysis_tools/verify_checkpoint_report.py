"""Independent raw-line/workload/formula/status and complete11-row audit; no evaluator changes."""
import pathlib,json,csv,sys,hashlib,math,collections
A=pathlib.Path('/workspace/artifacts');name=sys.argv[1];fp=json.load(open(A/'candidates'/name/'evaluation_manifest.json'))['source_fingerprint'];rows=list(csv.DictReader((A/'baseline_comparison.csv').open()));cache={};eligible=0;groups=collections.defaultdict(list);metrics=['tokens_per_s_user_overlapped','tokens_per_s_gpu_overlapped','latency_ms','state_ready_ms','peak_hbm_gb_overlapped']
for x in rows:
 groups[(x['comparison_kind'],x['context'],x['external_strategy'])].append(int(x['batch']))
 raw={}
 for side in ['baseline','candidate']:
  path=x[side+'_raw_path'];line=x[side+'_raw_line']
  if not path:continue
  if path not in cache:cache[path]=[json.loads(l) for l in pathlib.Path(path).read_text().splitlines()]
  r=cache[path][int(line)-1];raw[side]=r;assert r['source_fingerprint']==x[side+'_source_fingerprint'];assert r['batch_size']==int(x['batch']) and r['seq_prefill']==int(x['context']);assert r['status']==x[side+'_status'];s=json.loads(x['external_strategy'])
  for f,v in [('cp',s['cp']),('dp',s['dp']),('ep',s['ep']),('attn_tp',s['attn_tp']),('dcp',s['dcp']),('pp_partition',s['pp_partition'])]:assert r[f]==v,(f,r[f],v)
  if side=='candidate':assert r['source_fingerprint']==fp
  for m in metrics:
   if x[side+'_'+m]:assert float(x[side+'_'+m])==r[m]
 ok=all(side in raw and raw[side]['status']=='ok' and raw[side]['contract']['status']=='PASS' and raw[side].get('memory_feasible_overlapped') is True for side in ['baseline','candidate'])
 assert (x['paired_eligible']=='True')==ok
 if ok:
  eligible+=1
  for m in metrics:
   v=100*(raw['candidate'][m]/raw['baseline'][m]-1)*(-1 if m in ['latency_ms','state_ready_ms'] else 1);assert math.isclose(v,float(x[m+'_change_pct']),abs_tol=1e-12)
 else:assert all(not x[m+'_change_pct'] for m in metrics)
for g,bs in groups.items():assert sorted(bs)==[1,2,4,8,16,32,64,128,256,512,1024],g
for v in ['table1_anchor','table2_strategies','table3_contexts']:assert any(v in x['table_views'] for x in rows)
out={'status':'PASS_CHECKPOINT','candidate':name,'fingerprint':fp,'rows':len(rows),'eligible_pairs':eligible,'eleven_row_curves':len(groups),'csv_sha256':hashlib.sha256((A/'baseline_comparison.csv').read_bytes()).hexdigest(),'not_final_acceptance':True};(A/(name+'-checkpoint-report-independent-audit.json')).write_text(json.dumps(out,indent=2));print(json.dumps(out))
