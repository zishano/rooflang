"""Read-only real graph identity/memory/cost audit, no simulator or source mutation."""
import pathlib,json,hashlib,collections,sys
from fractions import Fraction
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.programs.models.kimi_k3.hybrid import HybridConfig,optimize_model_hybrid_decode
from rooflang.programs.models.kimi_k3.config import N_EXPERTS
A=pathlib.Path('/workspace/artifacts');name=sys.argv[1];f._select_model('kimi_k3');manifest=f.evaluation_manifest();args=f.declare_model(batch_size=8,seq_prefill=8192,decode=True);hw=f.build_hardware('gb300',8);cfg=HybridConfig(batch=8,context=8192,dcp=8,dpa=1,tp=8,ep=8,pp=1,pp_partition=(93,),expert_tp=True,projection_tp=True);g,p,meta=optimize_model_hybrid_decode(args[0],args[1],hw,*args[2:],config=cfg)
mod=1<<256;weights=collections.defaultdict(lambda:{'count':0,'digest_sum_mod2_256':0,'resident_bytes':0,'loaded_bytes':Fraction(0)});buffers=collections.defaultdict(lambda:collections.Counter());grouped=0
for k in g.kernels:
 try:dev=p.get_kernel_device(k).device.name
 except KeyError:dev='collective'
 for t in k.weights.values():
  mem=p.get_tensor_memory(t).name;v=[repr(t.weight_id),t.dtype,list(t.shape),mem,dev,getattr(k,'layer_id',None),str(Fraction(k.weight_read_fraction))];h=int.from_bytes(hashlib.sha256(json.dumps(v,separators=(',',':')).encode()).digest(),'big');row=weights[mem];row['count']+=1;row['digest_sum_mod2_256']=(row['digest_sum_mod2_256']+h)%mod;row['resident_bytes']+=t.size_bytes;row['loaded_bytes']+=Fraction(t.size_bytes)*Fraction(k.weight_read_fraction)
 label=getattr(k,'label','')
 if label not in ('grouped_tp_expert_pairs','fused_tp_expert_up_down'):continue
 key=(k.layer_id,dev)
 for role,ts in [('input',k.inputs),('output',k.outputs)]:
  for t in ts.values():buffers[str(key)][role+'_ports']+=1;buffers[str(key)][role+'_bytes']+=t.size_bytes
 if label=='grouped_tp_expert_pairs':
  grouped+=1;assert k.expert_ids==tuple(range(N_EXPERTS));assert set(k.inputs)=={f'x{i}' for i in range(N_EXPERTS)};assert set(k.outputs)=={f'y{i}' for i in range(N_EXPERTS)}
  incoming=[e for e in g._in_edges(k) if e.mapping];outgoing=[e for e in g._out_edges(k) if e.mapping];assert len(incoming)==len(outgoing)==1;assert incoming[0].mapping=={f'o{i}':f'x{i}' for i in range(N_EXPERTS)};assert outgoing[0].mapping=={f'y{i}':f'i{i}' for i in range(N_EXPERTS)}
for v in weights.values():v['digest_sum_mod2_256']=hex(v['digest_sum_mod2_256']);v['loaded_bytes_exact']=str(v.pop('loaded_bytes'))
assert f.evaluation_manifest()==manifest
out={'candidate':name,'source_fingerprint':manifest['source_fingerprint'],'case':{'context':8192,'batch':8,'PP':1,'EP':8,'ADP':1,'ATP':8,'DCP':8,'expert_tp':True,'projection_tp':True},'contract':meta['contract'],'weights_by_memory':dict(weights),'expert_materialized_buffers':dict(buffers),'grouped_nodes_verified_all896distinct_ports':grouped,'identity_fields':['original_weight_id_repr','dtype','shape','physicalmemory','consumerdevice','layer','exactreadfraction'],'digest':'order-independent SHA256 multiset sum modulo2^256 plus counts and exactbytes; collision-resistant evidence, source index proof retained separately','limits':'single actual static representative graph; not numericalGPU execution or performance','tool_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()};(A/(name+'-expert-full-identity-ledger.json')).write_text(json.dumps(out,indent=2));print(name,'weights',sum(v['count'] for v in weights.values()),'groups',grouped,'PASS')
