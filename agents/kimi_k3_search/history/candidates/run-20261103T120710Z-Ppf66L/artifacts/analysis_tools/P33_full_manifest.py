"""Serializable index/layout ownership for every registered strategy and batch."""
import pathlib,json,hashlib
from rooflang.programs.models.kimi_k3.hybrid_optimizations.kda_policy import choose_kda_layout
from rooflang.programs.models.kimi_k3.hybrid import expand_batch
A=pathlib.Path('/workspace/artifacts');parents=json.load(open(A/'P31-full-sharding-manifests.json'));scope=json.load(open(A/'registered_full_replay_scope.json'));fp=json.load(open(A/'candidates/P33/evaluation_manifest.json'))['source_fingerprint'];cache={};out=[]
for p in parents:
 s=p['strategy']
 for B in scope['batches']:
  if B%s['attn_dp']:out.append(dict(strategy=s,batch=B,status='INVALID',evidence='HybridConfig.validate requires batch%ADP==0'));continue
  k=(B,s['ep'],s['attn_tp'])
  if k not in cache:cache[k]=choose_kda_layout(*k,expand_batch)
  pol=cache[k];T=pol['selected_tp'];D=s['ep']//T;changed=T!=s['attn_tp'];layout=dict(parent_layout=p['layout'],KDA=dict(override=changed,tp=T,adp=D,dcp=1,request_range='[a*(B/KDA_ADP),(a+1)*(B/KDA_ADP))',head_range='[r*(96/KDA_TP),(r+1)*(96/KDA_TP))',physical_rank='stage*EP+a*KDA_TP+r',global_weight_ids='same original layer KDA tensors: q/k/v/gate/beta/f_b column slices, wo row slices; conv/recurrent head slices; f_a/full global RMS pergroup; original dtype/scales and reads',state='same owner preload->old read->recurrent/conv->separate new StateStore->Sampling-controlled old/new holds->full_state_ready',communication='actual protected KDA TP Broadcast/norm Gather+Scatter/wo Reduce; request Scatter+Gather when KDA_ADP>1; full hidden restored before all original stateless consumers',math='complete global B*96 head grid exactly once, full RMS12288, unchanged original KDA dynamics and output; headreduce B*(KDA_TP-1)*7168 BF16 additions charged'))
  sig=hashlib.sha256(json.dumps(layout,sort_keys=True).encode()).hexdigest() if changed else p['layout_signature']
  out.append(dict(candidate='P33',source_fingerprint=fp,strategy=s,batch=B,status='REGISTERED',applicable_contexts=scope['contexts'],parent_layout_signature=p['layout_signature'],layout_signature=sig,strategy_changed_vs_parent=changed,optimization_track_vs_parent='B' if changed else 'A',layout=layout,policy=pol))
(A/'P33-full-sharding-manifests.json').write_text(json.dumps(out,indent=2));print(len(out),'rows',len(cache),'unique publicshape selections')
