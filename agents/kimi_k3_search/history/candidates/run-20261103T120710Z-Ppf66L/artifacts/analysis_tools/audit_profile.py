"""Read-only provenance audit. Units are profile ms/bytes; no critical-path inference."""
import json,pathlib,collections,hashlib,sys
p=pathlib.Path(sys.argv[1]);x=json.load(open(p));ops={o['id']:o for o in x['operators']};inc=collections.defaultdict(list)
for src,dst,m in x['graph']['edges']:inc[dst].append((src,m))
def origin(node,port):
 op=ops[node]
 if op['type']=='Spawn':
  data=[(s,m) for s,m in inc[node] if m]
  if len(data)==1 and len(data[0][1])==1:return origin(data[0][0],next(iter(data[0][1])))
 return node,port
seen={};duplicates=[];counts=collections.Counter()
for o in ops.values():
 if o['type'] not in ('AllGather','Broadcast','Gather','Scatter','Send'):continue
 data=sorted((target,*origin(src,port)) for src,m in inc[o['id']] for port,target in m.items())
 controls=sorted(s for s,m in inc[o['id']] if not m)
 sig=json.dumps([o['type'],o['participants'],o['layout_id'],data,controls],sort_keys=True)
 counts[o['type']]+=1
 if sig in seen:duplicates.append([seen[sig],o['id']])
 else:seen[sig]=o['id']
a={'input':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'units':x['units'],'collective_counts':dict(counts),'exact_alias_duplicate_collectives':duplicates,'criterion':'type + participants order + complete layout + alias-resolved input versions/ports + control predecessors; conservative exact match','hbm':x['hbm'],'limitations':['not a general equivalence proof; exclusion only for exact alias CSE','logical slices derived separately from builder source','no numeric execution or critical path proof']}
pathlib.Path(sys.argv[2]).write_text(json.dumps(a,indent=2))
print('duplicates',len(duplicates),'counts',dict(counts))
