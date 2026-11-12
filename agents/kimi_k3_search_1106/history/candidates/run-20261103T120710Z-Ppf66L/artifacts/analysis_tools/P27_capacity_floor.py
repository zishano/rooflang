"""23 actual frozen graphs; necessary weight+preload floor, context scaling from real KV slices.
No simulation, metrics changes, OOM pruning, or source mutation. Run with no other pool.
"""
import pathlib,json,collections,hashlib,math,os,gc,datetime
from fractions import Fraction
from concurrent.futures import ProcessPoolExecutor,as_completed
from multiprocessing import get_context
A=pathlib.Path('/workspace/artifacts');FP='e3cefeab6b10c247c2ef008292476c80222a1f4e418865435c04de6b01255cfa'
def collect(s):
 gc.collect()
 from rooflang.programs.experiments import find_pareto_frontier as f
 from rooflang.programs.models.kimi_k3.hybrid import HybridConfig,optimize_model_hybrid_decode
 f._select_model('kimi_k3');assert f.evaluation_manifest()['source_fingerprint']==FP
 args=f.declare_model(batch_size=8,seq_prefill=8192,decode=True);hw=f.build_hardware('gb300',8);cfg=HybridConfig(batch=8,context=8192,dcp=s['dcp'],dpa=s['attn_dp'],tp=s['attn_tp'],ep=s['ep'],pp=s['pp'],pp_partition=tuple(s['pp_partition']),expert_tp=True,projection_tp=True);g,p,meta=optimize_model_hybrid_decode(args[0],args[1],hw,*args[2:],config=cfg)
 seen={};w=collections.Counter();kv=collections.defaultdict(Fraction);fixed=collections.defaultdict(Fraction);caps={n.name:int(n.capacity_gb*1e9) for n in hw.nodes if getattr(n,'kind',None)=='hbm'}
 for k in g.kernels:
  for t in k.weights.values():
   m=p.get_tensor_memory(t);assert m.name in caps and t.weight_id is not None;key=(m.name,t.weight_id)
   if key in seen:assert seen[key]==t.size_bytes
   else:seen[key]=t.size_bytes;w[m.name]+=t.size_bytes
 for k in meta['preloads']:
  for t in k.outputs.values():
   m=p.get_tensor_memory(t);assert m.name in caps
   if getattr(k,'label',None)=='kv_preload':assert t.dtype=='fp8';kv[m.name]+=Fraction(t.size_bytes)/(8*8192)
   else:fixed[m.name]+=Fraction(t.size_bytes)/8
 assert f.evaluation_manifest()['source_fingerprint']==FP
 out={'source_fingerprint':FP,'tool_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),'strategy':s,'contract':meta['contract'],'actual_construction':{'batch':8,'context':8192,'expert_tp':True,'projection_tp':True},'weights_bytes':dict(w),'kv_old_bytes_per_global_batch_per_context_token':{n:str(kv[n]) for n in caps},'other_preloaded_bytes_per_global_batch':{n:str(fixed[n]) for n in caps},'caps_bytes':caps,'physical_weight_identities_deduped':len(seen)}
 return out
if __name__=='__main__':
 from rooflang.programs.experiments import find_pareto_frontier as f
 f._select_model('kimi_k3');manifest=f.evaluation_manifest();assert manifest['source_fingerprint']==FP;workers=int(os.environ.get('WORKERS','8'));assert workers==8
 source=A/'P27-capacity-floor-graphs.json';strategies=json.load(open(A/'full_strategy_registry.json'));graphs=json.load(source.open()) if source.exists() else [];assert all(x['source_fingerprint']==FP and x['tool_sha256']==hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest() for x in graphs);done={json.dumps(x['strategy'],sort_keys=True) for x in graphs};todo=[s for s in strategies if json.dumps(s,sort_keys=True) not in done]
 with ProcessPoolExecutor(max_workers=workers,mp_context=get_context('spawn')) as pool:
  fs=[pool.submit(collect,s) for s in todo]
  for fu in as_completed(fs):
   row=fu.result();graphs.append(row);source.write_text(json.dumps(graphs,indent=2));print('ACTUAL_GRAPH_FLOOR',row['strategy']['pp'],row['strategy']['attn_tp'],row['strategy']['dcp'],row['strategy']['pp_partition'],flush=True)
 rows=[]
 for g in graphs:
  s=g['strategy']
  for context in (8192,16384,32768,65536,131072):
   assert context%s['dcp']==0;ranks=[]
   for mem,cap in g['caps_bytes'].items():
    old=Fraction(g['kv_old_bytes_per_global_batch_per_context_token'][mem])*context+Fraction(g['other_preloaded_bytes_per_global_batch'][mem]);coef=old*s['pp'];weight=g['weights_bytes'].get(mem,0);upper=math.floor(Fraction(cap-weight)/coef) if coef>0 else None;ranks.append({'hbm':mem,'weight_bytes':weight,'old_preload_bytes_per_global_batch_exact':str(old),'projected_old_preload_bytes_per_global_batch_exact':str(coef),'capacity_bytes':cap,'relaxed_batch_upper_bound':upper})
   bound=min(r['relaxed_batch_upper_bound'] for r in ranks if r['relaxed_batch_upper_bound'] is not None);rows.append({'strategy':s,'context':context,'ranks':ranks,'relaxed_batch_upper_bound':bound,'max_legal_batch_upper_bound':bound-bound%s['attn_dp']})
 scope=json.load(open(A/'registered_full_replay_scope.json'));root=A/'evaluations'/('final-replay-'+FP);checked=0;errors=[]
 for p in root.glob('registered-batch-*/raw_results.jsonl'):
  for n,l in enumerate(p.open(),1):
   r=json.loads(l)
   if r['status']!='ok':continue
   g=next(x for x in rows if x['context']==r['seq_prefill'] and (x['strategy']['attn_dp'],x['strategy']['attn_tp'],x['strategy']['dcp'],x['strategy']['pp_partition'])==(r['dp'],r['attn_tp'],r['dcp'],r['pp_partition']));floor=max(x['weight_bytes']+float(Fraction(x['projected_old_preload_bytes_per_global_batch_exact']))*r['batch_size'] for x in g['ranks'])/1e9
   if floor>r['peak_hbm_gb_overlapped']+1e-6:errors.append({'raw':str(p),'line':n,'floor_GB':floor,'actual_peak_GB':r['peak_hbm_gb_overlapped']})
   checked+=1
 assert f.evaluation_manifest()==manifest
 x={'status':'PASS' if len(graphs)==23 and not errors else 'FAIL','source_fingerprint':FP,'source_manifest':manifest,'workers':workers,'actual_graphs':len(graphs),'derived_context_strategy_rows':len(rows),'actual_ok_records_checked':checked,'errors':errors,'rows':rows,'context_scaling_proof':'MLA kv_preload actual Tensor(fp8,(1,len(range(rank%DCP,context,DCP)),576)); all5contexts divisibleDCP, so oldKVsize scales exactly with context; otherpreloads independentcontext. expand_batch scales byB/ADP with fixedrankownership. Protected projection adds(PP-1)preloadfootprint copies.','ownership_proof':'selectedP27 uses fixed config/layer/globalweight slices; sharedFFN split unconditionalEP>1; physicalcyclicbranch depends onlyADP/EP/layer; expertTP rank and edgeTP groups independentB/context. Weight readfraction maydependB but residentbytesdonot. Source identities frozen and exactfullweightledger retained.','limitations':'necessary capacity upper bound only; excludes newstate/activation/workspace and doesnot predict exactOOMthreshold or memorymonotonicity. Actual1190replay remains sole pointwise capacity evidence. Growthpoints stillrequired whereapplicable.','tool_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),'time':datetime.datetime.now(datetime.timezone.utc).isoformat()};(A/'P27-capacity-floor-audit.json').write_text(json.dumps(x,indent=2));print(x['status'],len(graphs),checked,len(errors));assert not errors
