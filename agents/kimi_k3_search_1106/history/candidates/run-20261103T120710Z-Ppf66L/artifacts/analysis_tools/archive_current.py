import pathlib,json,difflib,sys
from rooflang.programs.experiments import find_pareto_frontier as f
f._select_model('kimi_k3');a=pathlib.Path('/workspace/artifacts');r=pathlib.Path('/workspace/rooflang');name=sys.argv[1];parent=sys.argv[2];c=a/'candidates'/name;c.mkdir(exist_ok=True)
rels=list(json.load(open(a/'initial_source_hashes.json')))+['programs/models/kimi_k3/hybrid_optimizations/embedding_shard.py']
for rel in rels:
 p=c/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((r/rel).read_bytes())
(c/'evaluation_manifest.json').write_text(json.dumps(f.evaluation_manifest(),indent=2))
for base in [parent,'INITIAL']:
 root=a/'initial_source_snapshot' if base=='INITIAL' else a/'candidates'/base
 diff=''.join(''.join(difflib.unified_diff((root/rel).read_text().splitlines(True) if (root/rel).exists() else [],(r/rel).read_text().splitlines(True),fromfile=base+'/'+rel,tofile=name+'/'+rel)) for rel in rels)
 (c/('patch_from_'+base+'.diff')).write_text(diff)
print(f.evaluation_manifest()['source_fingerprint'])
