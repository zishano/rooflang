"""Exact-workload trial evidence; no metric or eligibility substitutions."""
import pathlib,json,sys,math,os
A=pathlib.Path('/workspace/artifacts');name,folder,track,exp=sys.argv[1:5]
fields=('workload','batch_size','hardware','n_gpus','stage','seq_prefill','parallel_family','cp','dp','ep','pp_partition','attn_tp','dcp','routing','cache_scope','evaluation_version')
key=lambda r:tuple(json.dumps(r.get(f),sort_keys=True) for f in fields)
def load(root):
 out={}
 for p in root.rglob('raw_results.jsonl'):
  for n,l in enumerate(open(p),1):
   r=json.loads(l);out[key(r)]={'record':r,'path':str(p),'line':n}
 return out
initial={key(x['record']):x for x in json.load(open(A/'compatible_initial_index.json'))}
parent_name=os.environ.get('TRIAL_PARENT_NAME','P9')
parent=load(A/'evaluations'/os.environ.get('TRIAL_PARENT_FOLDER','final-replay-6ce6079c853e432c96bd529f246195ddb03b0c8c19e6a2f5f6d5295c07ee4cdc'))
if os.environ.get('TRIAL_PARENT_EXTRA'):parent.update(load(pathlib.Path(os.environ['TRIAL_PARENT_EXTRA'])))
if os.environ.get('TRIAL_PARENT_INDEX'):parent.update({key(x['record']):x for x in json.load(open(os.environ['TRIAL_PARENT_INDEX']))})
pp=json.load(open(A/'pp_final_replay_root.json'))
if parent_name=='P9' and pp['identity']['source_fingerprint']=='6ce6079c853e432c96bd529f246195ddb03b0c8c19e6a2f5f6d5295c07ee4cdc':parent.update(load(pathlib.Path(pp['root'])))
def eligible(r):return r.get('status')=='ok' and r.get('contract',{}).get('status')=='PASS' and r.get('memory_feasible_overlapped') is True
out=[]
for k,c in load(A/'evaluations'/folder).items():
 r=c['record'];b=parent.get(k,{}).get('record',{});i=initial.get(k,{}).get('record',{});x={'candidate_id':name,'experience_id':exp,'parent':parent_name,'optimization_track':track,'full_case':{f:r.get(f) for f in fields},'strategy_changed':track=='B','source_fingerprint':r['source_fingerprint'],'candidate_raw':c,'parent_raw':parent.get(k),'initial_raw':initial.get(k),'candidate_contract':r.get('contract'),'candidate_status':r['status'],'retained':False,'significance_criterion':'both overlapped coordinates nondecreasing and at least one >=5%; positive smaller values remain positive','real_gpu_validated':False}
 if 'sharding_decisions' in r:
  changed=any(q['enabled'] for q in r['sharding_decisions'])
  x['strategy_changed']=changed
  x['strategy_changed_vs_parent']=changed
  x['optimization_track_vs_parent']='B' if changed else 'A'
  x['strategy_changed_vs_initial']=changed or (r.get('pp')==1 and r.get('attn_tp',1)>1)
  x['optimization_track_vs_initial']='B' if x['strategy_changed_vs_initial'] else 'A'
  x['enabled_shared_tp_layers']=[q['layer'] for q in r['sharding_decisions'] if q['enabled']]
 for label,base in [('parent',b),('initial',i)]:
  ok=eligible(r) and eligible(base);x[label+'_paired_eligible']=ok
  x[label+'_throughput_change_pct']={f:100*(r[f]/base[f]-1) if ok else None for f in ('tokens_per_s_user_overlapped','tokens_per_s_gpu_overlapped')}
  x[label+'_latency_reduction_pct']={f:100*(1-r[f]/base[f]) if ok else None for f in ('latency_ms','state_ready_ms')}
 if x['parent_paired_eligible']:
  gains=list(x['parent_throughput_change_pct'].values());x['status']='REGRESSION' if min(gains)<0 else 'GAIN' if max(gains)>0 else 'NO_INCREMENT';x['significant']=min(gains)>=0 and max(gains)>=5
 elif b.get('status')=='oom' and eligible(r):x['status']='CAPACITY_EXTENSION';x['significant']=False
 elif not b:x['status']='MISSING_PARENT';x['significant']=False
 else:x['status']='INELIGIBLE';x['significant']=False
 x['optimization_track_vs_parent']=track
 x['optimization_track_vs_initial']=os.environ.get('TRIAL_INITIAL_TRACK',track)
 x['comparison_track_scope']='optimization_track is relative to parent; initial classification is separate'
 x['sharding_manifest']=os.environ.get('TRIAL_MANIFEST',name+'-sharding-manifests.json' if track=='B' else 'full_sharding_manifests.json')
 out.append(x)
(A/(name+'-matched-screen-evidence.json')).write_text(json.dumps(out,indent=2))
ids=set()
for l in open(A/'history_transfer_results.jsonl'):
 r=json.loads(l)
 if r.get('trial_pair_id'):ids.add(r['trial_pair_id'])
with (A/'history_transfer_results.jsonl').open('a') as f:
 for r in out:
  ident=name+(':'+os.environ['TRIAL_PHASE'] if os.environ.get('TRIAL_PHASE') else '')+':'+json.dumps(r['full_case'],sort_keys=True)
  if ident not in ids:f.write(json.dumps({**r,'trial_pair_id':ident,'trial_phase':os.environ.get('TRIAL_PHASE','screen'),'gain_counting':'candidate increment counted once; replay/curve adds coverage and validation'})+'\n')
print(name,'cases',len(out),'significant',sum(x['significant'] for x in out),'regressions',sum(x['status']=='REGRESSION' for x in out),'missing_parent',sum(x['status']=='MISSING_PARENT' for x in out))
