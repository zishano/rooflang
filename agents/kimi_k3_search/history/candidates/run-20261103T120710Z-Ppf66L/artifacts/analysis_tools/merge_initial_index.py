"""Merge exact INITIAL supplements; preserve original evidence references."""
import pathlib,json,collections,datetime
A=pathlib.Path('/workspace/artifacts');fp='59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f'
fields=('workload','batch_size','hardware','n_gpus','stage','seq_prefill','parallel_family','cp','dp','ep','pp_partition','attn_tp','dcp','routing','cache_scope','evaluation_version')
def key(r):return tuple(json.dumps(r.get(f),sort_keys=True) for f in fields)
p=A/'compatible_initial_index.json';old=json.load(p.open());out={key(x['record']):x for x in old};added=[];conflicts=[]
for root in sorted((A/'evaluations').glob('initial*')):
 for raw in sorted(root.rglob('raw_results.jsonl')):
  for line,text in enumerate(raw.open(),1):
   r=json.loads(text)
   assert r.get('source_fingerprint')==fp,(raw,line,'initial fingerprint mismatch')
   assert r.get('status') in ('ok','oom'),(raw,line,r.get('status'))
   if r['status']=='ok':assert r.get('contract',{}).get('status')=='PASS'
   k=key(r)
   if k in out:
    for f in ('status','tokens_per_s_user_overlapped','tokens_per_s_gpu_overlapped','memory_feasible_overlapped'):
     if out[k]['record'].get(f)!=r.get(f):conflicts.append([str(raw),line,f])
   else:
    out[k]={'record':r,'path':str(raw),'line':line};added.append([str(raw),line])
assert not conflicts,conflicts
backup=A/'compatible_initial_index_before_supplement_111.json'
if not backup.exists():backup.write_text(json.dumps(old,indent=2))
p.write_text(json.dumps(list(out.values()),indent=2))
audit={'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'initial_fingerprint':fp,'unique_before':len(old),'unique_after':len(out),'added':added,'conflicts':conflicts,'original_references_preserved':True}
with (A/'initial_index_merges.jsonl').open('a') as f:f.write(json.dumps(audit)+'\n')
print('INITIAL unique',len(out),'added',len(added))
