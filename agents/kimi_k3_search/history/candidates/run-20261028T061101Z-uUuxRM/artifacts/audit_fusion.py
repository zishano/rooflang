import sys,collections,json,types
sys.path.insert(0,'/workspace')
from rooflang.programs.models.kimi_k3 import model,optimization
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.runtime.simulator import Simulator
from fusion_candidate import fuse_experts,FusedExpert
from kda_fusion_candidate import fuse_kda,fuse_group
model.N_LAYERS=4

def totals(g,p):
 flops=collections.defaultdict(float);weights=collections.Counter();reads=collections.Counter()
 for k in g.kernels:
  if k._requires_placement:
   for d,v in (k.flops_by_dtype or {Simulator._infer_dtype(k):k.flops}).items():flops[d]+=v
  for t in k.weights.values():
   key=(p.get_kernel_device(k).device.name,repr(t.weight_id),t.dtype,t.shape)
   weights[key]+=t.size_bytes;reads[key]+=t.size_bytes*k.weight_read_fraction
 return dict(flops),weights,reads

def audit(partition,dp,batch):
 g,l,e,r,k,o=model.declare_model(batch_size=batch,seq_prefill=128,decode=True)
 hw=f.build_hardware('gb300',8)
 g,p=optimization.optimize_model_cluster_decode(g,l,hw,e,r,k,o,seq_prefill=128,cp=1,dp=dp,ep=dp,pp_partition=partition,n_gpus=8)
 before=totals(g,p);original=set(g.kernels);edges=list(g._dag.edges(data=True));footprints=list(p.memory_footprints)
 fuse_experts(g,p,l);fuse_kda(g,p,l)
 for layer in l:
  fields=layer._decode_copies['cp_dp']
  if not layer.is_kda:
   df=layer._decode_copies['dp']
   for rank in range(len(df['wq_a'])):fuse_group(g,p,[df[n][rank] for n in ('wq_a','wkv','output_gate')])
  if layer.experts:
   for rank in range(len(fields['gate'])):fuse_group(g,p,[fields[n][rank] for n in ('gate','routed_down')])
  for group in (layer._decode_copies['dp'],fields):
   for left,right in [('pre_attn_res','attn_norm'),('mlp_res','ffn_norm'),('attn_out_norm','attn_gate')]:
    if left in group and right in group:
     for a,b in zip(group[left],group[right]):fuse_group(g,p,[a,b])
 after=totals(g,p)
 assert before==after,'Arithmetic/weights/read mismatch'
 assert footprints==list(p.memory_footprints)
 assert all(x.stream==0 for x in p._mapping.values())
 owners={}
 def leaves(k):
  if hasattr(k,'members'):
   for m in k.members:yield from leaves(m)
  else:yield k
 for k in g.kernels:
  for a in leaves(k):
   assert a not in owners;owners[a]=k
 assert set(owners)==original,'Operation loss'
 controls=0
 for a,b,data in edges:
  aa,bb=owners[a],owners[b]
  if aa is bb:continue
  assert g._dag.has_edge(aa,bb),(type(a),type(b),data)
  if not data['mapping']:controls+=1
 g.validate();p.validate(g)
 return dict(partition=partition,dp=dp,batch=batch,flops=before[0],weights=len(before[1]),operations=len(original),external_controls=controls,composites=sum(hasattr(a,'members') for a in g.kernels),footprints=len(footprints))
print(json.dumps([audit(part,dp,b) for part,dp in [([4],8),([2,2],4)] for b in [8,128]],indent=2))
