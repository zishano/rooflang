"""Audit full KDA global weight slices/replicas, head/request state cover and actual costs."""
import pathlib,json,ast,re,collections,sys
from fractions import Fraction
A=pathlib.Path('/workspace/artifacts');name=sys.argv[1] if len(sys.argv)>1 else 'P32b';b=json.load(open(A/'P32b-mixed-attention-audit.json'));c=json.load(open(A/(name+'-mixed-attention-audit.json'))); parent=json.load(open(A/'P31-combined-audit.json')); b['source_fingerprint']=parent['source_fingerprint'];b['full_work_by_dtype_exact']=parent['flops_by_dtype_exact'];b['preload_bytes']=parent['preload_bytes'];b['holds']=parent['holds'];b['loaded_weight_bytes_by_device']=parent['loaded_weight_bytes_by_device'];b['resident_weight_bytes_by_memory']=parent['resident_weight_bytes_by_memory']
pat=re.compile(r'A(\d+)\.L(\d+)\.KDA0\.(.+)\.TP(\d+)\.rank(\d+)\.(.+)')
attrs={'q':'kda_wq','k':'kda_wk','v':'kda_wv','beta':'kda_beta','gate':'output_gate','f_a':'kda_f_a','f_b':'kda_f_b','recurrent':'sa','global_norm':'attn_out_norm','wo':'wo'}
def group(x,T,Agroup):
 out=collections.defaultdict(list);ledger=[]
 for r in x['KDA_weights']:
  a,lid,label,tp,rank,port=pat.fullmatch(ast.literal_eval(r['weight_id'])).groups();a,lid,tp,rank=map(int,(a,lid,tp,rank));assert tp==T and 0<=a<Agroup and 0<=rank<T and r['read_fraction']==1.0;assert int(r['memory'].split('-')[-1])==a*T+rank and r['consumer_device'].endswith('-'+str(a*T+rank));assert attrs[label]
  root=f'L{lid}_{attrs[label]}_{port}';out[(a,root)].append(r);lo,hi=rank*(96//T),(rank+1)*(96//T)
  if label in ('q','k','v','gate','beta','f_b'):
   unit=1 if label=='beta' else 128;sl=dict(kind='output_columns' if port=='w' else 'FP8_scale_output_blocks',columns=[lo*unit,hi*unit],K_full=128 if label=='f_b' else 7168)
  elif label=='wo':sl=dict(kind='contracting_rows' if port=='w' else 'FP8_scale_K_blocks',rows=[lo*128,hi*128],N_full=7168)
  elif label=='recurrent':sl=dict(kind='head',head=[lo,hi],head_axis=1 if port in ('conv_w','conv_b') else 0)
  else:assert rank==0;sl=dict(kind='full_weight_replica',reason='f_a or full H*128 normalization')
  ledger.append(dict(original_weight_id=root,physical_weight_id=r['weight_id'],logical_group=a,logical_head_rank=rank,request_range=[a*8//Agroup,(a+1)*8//Agroup],head_range=[lo,hi] if label not in ('f_a','global_norm') else [0,96],global_slice=sl,shape=r['shape'],dtype=r['dtype'],bytes=r['bytes'],memory=r['memory'],consumer=r['consumer_device'],read_fraction=r['read_fraction']))
 return out,ledger
old,oldledger=group(c,8,1);new,newledger=group(b,1,8);checks={'contracts_PASS':b['contract']['status']==c['contract']['status']=='PASS'}
for (a,root),rows in new.items():
 original=old[(0,root)];assert len(rows)==1;assert len({r['dtype'] for r in original+rows})==1;assert sum(r['bytes'] for r in original)==rows[0]['bytes'];assert sum(len(r['shape']) for r in original)==len(original)*len(rows[0]['shape'])
checks['all_original_weight_ids_slices_replicas_covered']=set(root for a,root in new)==set(root for a,root in old) and len(new)==8*len(old)
checks['KDA_resident_read_weights_one_eighth']=8*sum(r['bytes'] for r in c['KDA_weights'])==sum(r['bytes'] for r in b['KDA_weights'])
K=sum(r['type']=='KDA' for r in b['layer_records']);expected={k:Fraction(v) for k,v in b['full_work_by_dtype_exact'].items()};expected['bf16']+=K*8*7*7168
checks['full_math_preserved_except_newly_required_head_reduce_additions']=expected=={k:Fraction(v) for k,v in c['full_work_by_dtype_exact'].items()}
checks['KDA_work_matches_existing_TP8']=c['work_by_layer_type']['KDA']==json.load(open(A/'P31-mixed-attention-audit.json'))['work_by_layer_type']['KDA']
checks['preload_and_completion_holds_preserved']=b['preload_bytes']==c['preload_bytes'] and b['holds']==c['holds']
state_coverage=[]
for src,T,Ag in [(b,1,8),(c,8,1)]:
 cover=collections.defaultdict(set);count=collections.Counter()
 for r in src['KDA_old_state']:
  a=r['group'];rank=int(r['memory'].split('-')[-1])-a*T;assert r['dtype']=='bf16';assert r['shape'][:2]==[8//Ag,96//T];assert r['shape'][2:]==([128,128] if r['port']=='state' else [3,128,4]);key=(r['layer'],r['port']);count[key]+=1
  for q in range(a*8//Ag,(a+1)*8//Ag):
   for h in range(rank*96//T,(rank+1)*96//T):assert (q,h) not in cover[key];cover[key].add((q,h))
 assert len(cover)==2*K and all(len(v)==8*96 for v in cover.values()) and all(v==8 for v in count.values());state_coverage.append({str(k):len(v) for k,v in cover.items()})
checks['old_recurrent_and_conv_exact_B_H_coverage']=state_coverage[0]==state_coverage[1]
for src in [b,c]:
 totals=collections.Counter()
 for r in src['KDA_old_state']:totals[r['memory']]+=r['bytes']
 if src is b:bs=totals
 else:checks['per_rank_old_state_bytes_preserved']=bs==totals
# All non-KDA resident/read costs remain unchanged; per-rank KDA deltas include replicas.
for field,loc in [('resident_weight_bytes_by_memory','memory'),('loaded_weight_bytes_by_device','consumer_device')]:
 left=b[field].copy();right=c[field].copy()
 for r in b['KDA_weights']:left[r[loc]]-=r['bytes']
 for r in c['KDA_weights']:right[r[loc]]-=r['bytes']
 checks[field+'_non_KDA_unchanged']=all(abs(left[k]-right[k])<1 for k in left)
for k in ['norm_gather','norm_scatter','broadcast','wo_reduce']:checks['KDA_'+k+'_charged_addition']=c['comm_counts'].get(str(('KDA',k)),0)==K*(2 if k=='broadcast' else 1) and b['comm_counts'].get(str(('KDA',k)),0)==0
for k in ['request_scatter','request_gather']:checks['KDA_'+k+'_charged_elimination']=b['comm_counts'].get(str(('KDA',k)),0)==K and c['comm_counts'].get(str(('KDA',k)),0)==0
(A/(name+'-KDA-weight-index-ledger.json')).write_text(json.dumps(dict(parent=newledger,candidate=oldledger,source_fingerprint=c['source_fingerprint'],original_identity_mapping=attrs,scale_mapping='UE8 scale vectors represent 128x128 (K,N) blocks. Column shards restrict N blocks, row shards restrict K blocks; all dimensions here divisible128. Beta BF16 has no scales.'),indent=2))
out=dict(status='PASS' if all(checks.values()) else 'FAIL',checks=checks,source_fingerprint=c['source_fingerprint'],parent_source=b['source_fingerprint'],KDA_layer_count=K,added_required_BF16_reduce_FLOPs=K*8*7*7168,KDA_parent_weight_bytes=sum(r['bytes'] for r in b['KDA_weights']),KDA_candidate_weight_bytes=sum(r['bytes'] for r in c['KDA_weights']),state_ready_proof='Unchanged build_kda_tp constructs old recurrent/conv preload, same per-head recurrence, separate StateStore new state and old/new lifetime holds. import_core moves all input/output/state/compute tensors jointly by group*T+rank; holds linked through original Sampling to full_state_ready. Only A/T ownership changes; no operation/store or output dependency removed.',limitations='Actual graph and index/cost proof plus toy FP64 algebra; no FP8/BF16 GPU numerical execution')
(A/(name+'-legality-cost-audit.json')).write_text(json.dumps(out,indent=2));print(json.dumps(out));assert all(checks.values())
