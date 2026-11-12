"""Independent full-graph totals and exact edge index ledger comparison."""
import json,pathlib,ast,collections,math
A=pathlib.Path('/workspace/artifacts');b=json.load(open(A/'P27-edge-audit.json'));c=json.load(open(A/'P29-edge-audit.json'));checks={}
checks['contracts_PASS']=b['contract']['status']==c['contract']['status']=='PASS'
checks['exact_full_model_math_by_dtype']=b['flops_by_dtype_exact']==c['flops_by_dtype_exact']
checks['old_state_and_holds_unchanged']=b['preload_bytes']==c['preload_bytes'] and b['holds']==c['holds']
checks['actual_all_GPU_edges']=len(b['edge_weights'])==2 and len(c['edge_weights'])==16
for root,dim,total in [('L-1_emb_emb',1,7168),('L-1_logits_w',1,163840)]:
 rows=[x for x in c['edge_weights'] if x['root_weight_id'].split('/')[0]==root];byrank={int(x['device'].split('-')[-1]):x for x in rows};assert set(byrank)==set(range(8));width=total//8
 for rank,r in byrank.items():
  w=ast.literal_eval(r['weight_id']);assert r['read_fraction']==1.0 and r['dtype']=='bf16' and r['shape'][dim]==width
  if root=='L-1_emb_emb':assert w==(root,'column',rank*width,(rank+1)*width) and r['shape'][0]==163840
  else:assert w==f'{root}/col:{rank}' and r['shape'][0]==7168
 checks[root+'_exact_slice_cover']=sum(r['bytes'] for r in rows)==sum(r['bytes'] for r in b['edge_weights'] if r['root_weight_id']==root)
def nonedge(x,field,loc):
 out=x[field].copy()
 for e in x['edge_weights']:out[e[loc]]-=e['bytes']
 return out
checks['nonedge_resident_per_rank_unchanged']=nonedge(b,'resident_weight_bytes_by_memory','memory')==nonedge(c,'resident_weight_bytes_by_memory','memory')
br=nonedge(b,'loaded_weight_bytes_by_device','device');cr=nonedge(c,'loaded_weight_bytes_by_device','device');checks['nonedge_read_per_rank_unchanged']=all(abs(br[k]-cr[k])<1 for k in br)
comm=collections.Counter(c['communication_counts']);comm.subtract(b['communication_counts']);checks['two_broadcast_two_gather_added']=all(comm[k]==v for k,v in dict(Broadcast=2,Gather=2).items()) and all(v==0 for k,v in comm.items() if k not in ('Broadcast','Gather'))
out=dict(status='PASS' if all(checks.values()) else 'FAIL',checks=checks,parent_source=b['source_fingerprint'],candidate_source=c['source_fingerprint'],parent='P27-edge-audit.json',candidate='P29-edge-audit.json',communication_delta=dict(comm),limitation='No GPU numerical execution; exact column identity plus fullgraph protected contract, full output restoration and full-model dtype work checked. Additional collective payloads derive original shapes, not omitted or renamed.')
(A/'P29-legality-cost-audit.json').write_text(json.dumps(out,indent=2));print(json.dumps(out));assert all(checks.values())
