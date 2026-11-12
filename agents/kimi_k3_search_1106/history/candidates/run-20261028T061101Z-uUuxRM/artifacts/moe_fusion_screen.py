import sys,json,types,os
sys.path.insert(0,'/workspace')
from rooflang.programs.experiments import find_pareto_frontier as f
from fusion_candidate import fuse_experts,FusedExpert
from kda_fusion_candidate import fuse_kda,fuse_group
import head_candidate
f._select_model('kimi_k3')
s=head_candidate.SOURCE.replace('batch_split, column_split,','batch_split, row_split, column_split,')
s=s.replace('''            split = _decode_projection_split(kernel, cp, dp)''','''            split = _decode_projection_split(kernel, cp, dp)
            if cp == 1 and batch_size * TOPK >= N_EXPERTS and name == "sw_down":
                split = row_split''')
m=types.ModuleType('moe_candidate_optimization');exec(compile(s,'moe_candidate_optimization','exec'),m.__dict__)
original=m.optimize_model_cluster_decode

def optimize(g,l,*args,**kwargs):
 g,p=original(g,l,*args,**kwargs)
 fuse_experts(g,p,l);fuse_kda(g,p,l)
 by_layer_device={}
 for k in g.kernels:
  if isinstance(k,FusedExpert) and k.weight_read_fraction==1:
   by_layer_device.setdefault((id(k.layer),p.get_kernel_device(k).device),[]).append(k)
 for layer in l:
  if not layer.experts:continue
  fields=layer._decode_copies['cp_dp']
  for up,down in zip(fields['sw_up'],fields['sw_down']):
   device=p.get_kernel_device(up).device
   experts=by_layer_device.get((id(layer),device))
   if not experts:continue
   assert g._in_edges(down)[0].src is up
   fuse_group(g,p,[up,down,*experts])
 if os.environ.get('FUSE_LOCAL_REST'):
  for layer in l:
   fields=layer._decode_copies['cp_dp']
   if not layer.is_kda:
    dpfields=layer._decode_copies['dp']
    for rank in range(len(dpfields['wq_a'])):
     fuse_group(g,p,[dpfields[name][rank] for name in ('wq_a','wkv','output_gate')])
   if layer.experts:
    for rank in range(len(fields['gate'])):
     fuse_group(g,p,[fields[name][rank] for name in ('gate','routed_down')])
   for group in (layer._decode_copies['dp'],fields):
    for left,right in [('pre_attn_res','attn_norm'),('mlp_res','ffn_norm'),('attn_out_norm','attn_gate')]:
     if left in group and right in group:
      for a,b in zip(group[left],group[right]):fuse_group(g,p,[a,b])
 g.validate();p.validate(g)
 return g,p
f.optimize_model_cluster_decode=optimize
c=json.loads(sys.argv[1]);c['pp_partition']=tuple(c['pp_partition'])
print(json.dumps(f.run_case(f.Case(**c)),sort_keys=True),flush=True)
