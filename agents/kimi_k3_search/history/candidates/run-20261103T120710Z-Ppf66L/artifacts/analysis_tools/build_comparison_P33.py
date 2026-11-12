"""Read-only exact-workload reporting; preserves missing/status records and source provenance."""
import json,csv,pathlib,datetime,hashlib,collections,sys,os
A=pathlib.Path('/workspace/artifacts');CURRENT=sys.argv[1] if len(sys.argv)>1 else 'P5-full-local-fusion'
# Preserve previous report bytes before updating current checkpoint views.
if (A/'baseline_comparison.csv').exists() and (A/'baseline_comparison.md').exists():
 csv_digest=hashlib.sha256((A/'baseline_comparison.csv').read_bytes()).hexdigest()
 md_digest=hashlib.sha256((A/'baseline_comparison.md').read_bytes()).hexdigest()
 archive=A/'report_history'/(csv_digest[:16]+'-'+md_digest[:16]);archive.mkdir(exist_ok=True,parents=True)
 for old in ['baseline_comparison.csv','baseline_comparison.md','baseline_comparison_generation.json']:
  if (A/old).exists():(archive/old).write_bytes((A/old).read_bytes())
BATCHES=[1,2,4,8,16,32,64,128,256,512,1024]
FIELDS=('workload','hardware','n_gpus','stage','seq_prefill','batch_size','parallel_family','cp','dp','ep','pp_partition','attn_tp','dcp','routing','cache_scope','evaluation_version')
def key(r):return tuple(json.dumps(r.get(k),sort_keys=True) for k in FIELDS)
def reads(p):return [dict(record=json.loads(l),path=str(p),line=i) for i,l in enumerate(open(p),1) if l.strip()]
def index(paths):
 out={}
 for p in paths:
  for x in reads(p):
   k=key(x['record'])
   if k in out:
    a,b=out[k]['record'],x['record']
    for f in ('status','tokens_per_s_user_overlapped','tokens_per_s_gpu_overlapped'):
     if a.get(f)!=b.get(f):raise ValueError(('conflicting duplicate',p,f,a.get(f),b.get(f)))
   out[k]=x
 return out
initial={key(x['record']):x for x in json.load(open(A/'compatible_initial_index.json'))}
initial.update(index(p for d in (A/'evaluations').glob('initial*') if d.is_dir() for p in d.rglob('raw_results.jsonl')))
candidate=index((A/'evaluations'/CURRENT).rglob('raw_results.jsonl'))
if os.environ.get('COMPARISON_CANDIDATE_EXTRA'):candidate.update(index(pathlib.Path(os.environ['COMPARISON_CANDIDATE_EXTRA']).rglob('raw_results.jsonl')))
pp_meta=json.load(open(A/'pp_final_replay_root.json')) if (A/'pp_final_replay_root.json').exists() else {}
if pp_meta and pp_meta['identity']['source_fingerprint']==CURRENT.removeprefix('final-replay-'):
 candidate.update(index(pathlib.Path(pp_meta['root']).rglob('raw_results.jsonl')))
PARENT=os.environ.get('COMPARISON_PARENT','P4-moe-join')
parent=index((A/'evaluations'/PARENT).rglob('raw_results.jsonl'))
if os.environ.get('COMPARISON_PARENT_EXTRA'):
 parent.update(index(pathlib.Path(os.environ['COMPARISON_PARENT_EXTRA']).rglob('raw_results.jsonl')))
if os.environ.get('COMPARISON_PARENT_EXTRA2'):parent.update(index(pathlib.Path(os.environ['COMPARISON_PARENT_EXTRA2']).rglob('raw_results.jsonl')))
strategies=json.load(open(A/'full_strategy_registry.json'));man=json.load(open(A/'full_sharding_manifests.json'));actual_layouts=json.load(open(A/'P33-full-sharding-manifests.json'));parent_layouts=json.load(open(A/'P31-full-sharding-manifests.json'))
def target(s,context,batch):return {'workload':f'decode-{context//1024}k','hardware':'gb300','n_gpus':8,'stage':'decode','seq_prefill':context,'batch_size':batch,'parallel_family':'hybrid','cp':1,'dp':s['dp'],'ep':s['ep'],'pp_partition':s['pp_partition'],'attn_tp':s['attn_tp'],'dcp':s['dcp'],'routing':'approximate_balanced_routing','cache_scope':'snapshot_no_append','evaluation_version':'hybrid-audit-v1'}
def eligible(r):return r.get('status')=='ok' and r.get('contract',{}).get('status')=='PASS' and r.get('memory_feasible_overlapped') is True
metrics=['tokens_per_s_user_overlapped','tokens_per_s_gpu_overlapped','latency_ms','state_ready_ms','peak_hbm_gb_overlapped']
rows=[]
for comparison,base in [('initial_to_candidate',initial),('parent_to_candidate',parent)]:
 for s,m in zip(strategies,man):
  for context in (8192,16384,32768,65536,131072):
   for batch in BATCHES:
    t=target(s,context,batch);k=key(t);b=base.get(k);c=candidate.get(k);br=b['record'] if b else {};cr=c['record'] if c else {};illegal=batch%s['attn_dp']!=0
    views=[]
    if context==8192 and s['pp']==1 and s['attn_tp']==1:views.append('table1_anchor')
    if context==8192 and batch==128:views.append('table2_strategies')
    if batch==128 and s['pp']==1 and s['attn_tp']==1:views.append('table3_contexts')
    if s['pp']==1 and s['attn_tp']==8:views.append('full_claim_curve')
    layout_changed=s['attn_tp']>1 and s['pp']==1
    row={'pair_id':hashlib.sha256((comparison+json.dumps(t,sort_keys=True)).encode()).hexdigest()[:16],'comparison_kind':comparison,'table_views':';'.join(views),'workload_key':json.dumps({kk:t[kk] for kk in FIELDS if kk not in ('cp','dp','ep','pp_partition','attn_tp','dcp','parallel_family')},sort_keys=True),'context':context,'batch':batch,'external_strategy':json.dumps(s,sort_keys=True),'strategy_key':hashlib.sha256(json.dumps([s,m['layout_signature']],sort_keys=True).encode()).hexdigest(),'sharding_manifest':str(A/'sharding_manifests.json'),'layout_signature':m['layout_signature'],'optimization_track':'B' if layout_changed and comparison=='initial_to_candidate' else 'A','logical_layout_changed':layout_changed if comparison=='initial_to_candidate' else False,'external_strategy_match':True,'baseline_layout_signature':m['layout_signature_initial'] if comparison=='initial_to_candidate' else m['layout_signature_final'],'candidate_layout_signature':m['layout_signature_final'],'baseline_status':'INVALID' if illegal else br.get('status','MISSING_BASELINE'),'candidate_status':'INVALID' if illegal else cr.get('status','UNTESTED'),'reason':'batch%ADP != 0, HybridConfig.validate' if illegal else None}
    # P17 changes true shared/routed indices at EP>1, including ATP1.
    # Communication CSE is implementation detail at that same new layout.
    actual_layout=next((x for x in actual_layouts if x['strategy']==s and x['batch']==batch and x['status']=='REGISTERED'),next(x for x in parent_layouts if x['strategy']==s))
    semantic=actual_layout['layout']
    candidate_layout=actual_layout['layout_signature'] if s['ep']>1 else m['layout_signature_final']
    baseline_layout=m['layout_signature_initial'] if comparison=='initial_to_candidate' else (next(x for x in parent_layouts if x['strategy']==s)['layout_signature'] if s['ep']>1 else m['layout_signature_final'])
    changed=baseline_layout!=candidate_layout
    baseline_strategy_key=hashlib.sha256(json.dumps([s,baseline_layout],sort_keys=True).encode()).hexdigest()
    candidate_strategy_key=hashlib.sha256(json.dumps([s,candidate_layout],sort_keys=True).encode()).hexdigest()
    row.update(optimization_track='B' if changed else 'A',logical_layout_changed=changed,
      layout_signature=candidate_layout,baseline_layout_signature=baseline_layout,candidate_layout_signature=candidate_layout,
      baseline_strategy_key=baseline_strategy_key,candidate_strategy_key=candidate_strategy_key,strategy_key=candidate_strategy_key,
      sharding_manifest=str(A/'P33-full-sharding-manifests.json'),baseline_sharding_manifest=str(A/('full_sharding_manifests.json' if comparison=='initial_to_candidate' else 'P31-full-sharding-manifests.json')),
      candidate_sharding_manifest=str(A/'P33-full-sharding-manifests.json'),layout_semantics=json.dumps(semantic,sort_keys=True),
      initial_new_layout_support='NEW_LAYOUT_UNSUPPORTED_BY_INITIAL' if s['ep']>1 else 'SUPPORTED',
      reference_strategy='registered same-external INITIAL reference plus complete measured native/custom INITIAL strategy frontier',
      structural_parent='P31',retained_parent_reference='P9',same_layout_ablation='P33 canonical KDA weight/state/cost audit and actual P31 paired controls; when selected KDA TP equals declared MLA TP layout is unchanged and no structural gain is claimed')
    wk=json.loads(row['workload_key'])
    frozen=json.load(open(A/'candidates/P33/evaluation_manifest.json'))['source_hashes']
    wk.update(model='kimi_k3',precision_and_model_semantics={p:frozen[p] for p in ['programs/models/kimi_k3/config.py','programs/models/kimi_k3/model.py']},hardware_preset_hash=frozen['programs/presets/gb300.py'],decode_output_tokens_per_request=1,acceptance_metric='overlapped-v1',state_scope='snapshot_no_append; full state_ready diagnostics; existing PP overlap projection')
    row['workload_key']=json.dumps(wk,sort_keys=True)
    row['candidate_selection_flags']=json.dumps({'expert_tp':True,'projection_tp':True},sort_keys=True)
    row['baseline_selection_flags']='original source native layout; see archived source/layout manifest' if comparison=='initial_to_candidate' else json.dumps({'expert_tp':True,'projection_tp':True},sort_keys=True)
    row['api_change_attribution']='P33 adds independently selected KDA batch/head layout using public-shape unchanged-kernel service proxy; full graph evaluates selected weights/state/communications; inherited P31 edge/dense changes remain cumulative'
    row['declared_candidate_source_fingerprint']=json.load(open(A/'candidates/P33/evaluation_manifest.json'))['source_fingerprint']
    row['declared_baseline_source_fingerprint']='59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f' if comparison=='initial_to_candidate' else next(iter(parent.values()))['record']['source_fingerprint']
    row['legality_evidence']='HybridConfig.validate batch%ADP; hashedsource in frozen_candidate_manifest; no simulation or PASScontract invented for illegal point' if illegal else 'declared resource/divisibility rules plus actual protected graphcontract whenrecordpresent'

    for prefix,raw,ref in [('baseline',br,b),('candidate',cr,c)]:
     for field in ['source_fingerprint','contract','memory_feasible_overlapped']+metrics:row[prefix+'_'+field]=json.dumps(raw[field],sort_keys=True) if field=='contract' and field in raw else raw.get(field)
     row[prefix+'_raw_path']=ref['path'] if ref else None;row[prefix+'_raw_line']=ref['line'] if ref else None
     manifest_path=pathlib.Path(ref['path']).parent/'evaluation_manifest.json' if ref else None
     manifest=json.load(open(manifest_path)) if manifest_path and manifest_path.exists() else {}
     for category,substring in [('model_hash','programs/models/kimi_k3/'),('experiment_hash','programs/experiments/')]:
      hashes={p:h for p,h in manifest.get('source_hashes',{}).items() if p.startswith(substring)}
      row[prefix+'_'+category]=hashlib.sha256(json.dumps(hashes,sort_keys=True).encode()).hexdigest() if hashes else None
    ok=not illegal and eligible(br) and eligible(cr)
    for f in metrics:
     sign=-1 if f in ('latency_ms','state_ready_ms') else 1
     row[f+'_change_pct']=sign*100*(cr[f]/br[f]-1) if ok and br.get(f) else None
    row['paired_eligible']=ok
    if ok:
     gains=[row[f+'_change_pct'] for f in metrics[:2]];row['significant']=min(gains)>=0 and max(gains)>=5;row['regression']=min(gains)<0
    else:row['significant']=False;row['regression']=False
    row['gain_classification']=('NEW_ARCHITECTURE_GAIN' if row['optimization_track']=='B' else 'NEW_IMPLEMENTATION_GAIN') if ok and max(row[f+'_change_pct'] for f in metrics[:2])>0 and not row['regression'] else 'REGRESSION' if row['regression'] else 'NO_INCREMENT' if ok else 'INELIGIBLE_OR_MISSING'
    if comparison=='parent_to_candidate' and not changed and ok:
     row['gain_classification']='COVERAGE_ONLY'
     row['same_layout_graph_increment']='NONE: P33 chosen TP equals declared MLA TP; inherited P31 graph, metadata/policy analysis has no performance credit'
    else:row['same_layout_graph_increment']='B KDA ownership change' if comparison=='parent_to_candidate' else 'cumulative versus INITIAL; attribution separately audited'
    row['gain_attribution_scope']='initial cumulative; inherited gains included' if comparison=='initial_to_candidate' else 'increment versus direct structural parent P31; previous retained fallback P9 separately audited'
    if comparison=='initial_to_candidate' and row['gain_classification'].startswith('NEW_'):
     row['gain_classification']='CUMULATIVE_'+row['gain_classification'][4:]
    rows.append(row)
with open(A/'baseline_comparison.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
lines=['# 同配置基线对比','',f'数据截点：{datetime.datetime.now(datetime.timezone.utc).isoformat()}。候选 {CURRENT}；初始固定为快照 fingerprint 59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f。父版本 {PARENT}。','', 'overlapped 为理想重叠仿真投影；不是实机加速或已执行调度。当前是检查点，未测/缺失不得当作完整验收。CSV 保留原始未舍入值、配置、contract、显存、hash和原始行。','']
def fmt(v):return '—' if v is None else f'{v:.6g}' if isinstance(v,(float,int)) else str(v)
def table(rs,title):
 lines.extend([f'## {title}','','| Pair | Context | B | Strategy | Status 前→后 | Contract 前→后 | Memory 前→后 | User 前→后 | 增益% | GPU 前→后 | 增益% | Original 前→后 ms | 降低% | State 前→后 ms | 降低% | HBM 前→后 GB | 变化% |','|---|---:|---:|---|---|---|---|---|---:|---|---:|---|---:|---|---:|---|---:|'])
 for r in rs:
  s=json.loads(r['external_strategy']);st=f"PP{s['pp']}/{s['pp_partition']} EP{s['ep']} ADP{s['attn_dp']} ATP{s['attn_tp']} DCP{s['dcp']} CP1/DP{s['dp']}"
  cells=[r['pair_id'],r['context'],r['batch'],st,r['baseline_status']+'→'+r['candidate_status']]
  for f in ('contract','memory_feasible_overlapped'):cells.append(f"{r['baseline_'+f]}→{r['candidate_'+f]}")
  for f in metrics:cells.extend([fmt(r['baseline_'+f])+'→'+fmt(r['candidate_'+f]),fmt(r[f+'_change_pct'])])
  lines.append('| '+' | '.join(map(str,cells))+' |')
 lines.append('')
for kind in ('initial_to_candidate','parent_to_candidate'):
 for view in ('table1_anchor','table2_strategies','table3_contexts'):
  table([r for r in rows if r['comparison_kind']==kind and view in r['table_views']],kind+' / '+view)
 for strategy in strategies:
  for ctx in (8192,16384,32768,65536,131072):
   table([r for r in rows if r['comparison_kind']==kind and r['context']==ctx and json.loads(r['external_strategy'])==strategy],kind+' / '+json.dumps(strategy,sort_keys=True)+f' context{ctx} 全11行')
counts=collections.Counter((r['comparison_kind'],r['baseline_status'],r['candidate_status'],r['paired_eligible']) for r in rows);lines+=['## 覆盖计数','',*['- '+str(k)+': '+str(v) for k,v in counts.items()]]
(A/'baseline_comparison.md').write_text('\n'.join(lines)+'\n');(A/'coverage.csv').write_bytes((A/'baseline_comparison.csv').read_bytes());print('rows',len(rows),'eligible',sum(r['paired_eligible'] for r in rows),'significant',sum(r['significant'] for r in rows),'regressions',sum(r['regression'] for r in rows))

# Persist exact report inputs and prefix cutpoints, even if active JSONL later appends.
cutpoints={}
for row in rows:
 for prefix in ('baseline','candidate'):
  path,line=row[prefix+'_raw_path'],row[prefix+'_raw_line']
  if path and line:cutpoints[path]=max(cutpoints.get(path,0),line)
evidence=[]
for path,count in sorted(cutpoints.items()):
 h=hashlib.sha256()
 with open(path,'rb') as stream:
  for index,line in enumerate(stream,1):
   if index>count:break
   h.update(line)
 evidence.append({'path':path,'through_line':count,'prefix_sha256':h.hexdigest()})
generation={'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'argv':sys.argv,'script':str(pathlib.Path(__file__)),'script_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),'parent':PARENT,'parent_extra':os.environ.get('COMPARISON_PARENT_EXTRA'),'candidate':CURRENT,'candidate_extra':os.environ.get('COMPARISON_CANDIDATE_EXTRA'),'csv_sha256':hashlib.sha256((A/'baseline_comparison.csv').read_bytes()).hexdigest(),'markdown_sha256':hashlib.sha256((A/'baseline_comparison.md').read_bytes()).hexdigest(),'row_count':len(rows),'data_cutpoints':evidence,'not_final_acceptance':True}
(A/'baseline_comparison_generation.json').write_text(json.dumps(generation,indent=2))
with (A/'baseline_comparison_generations.jsonl').open('a') as log:log.write(json.dumps(generation)+'\n')
