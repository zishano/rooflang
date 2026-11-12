"""Archive authorized source in artifacts, without touching current source."""
import pathlib,json,sys,shutil,hashlib
from rooflang.programs.experiments import find_pareto_frontier as f
A=pathlib.Path('/workspace/artifacts');R=pathlib.Path('/workspace/rooflang');name=sys.argv[1];out=A/'candidates'/name
f._select_model('kimi_k3');m=f.evaluation_manifest()
if out.exists():assert json.load(open(out/'evaluation_manifest.json'))==m
else:
 out.mkdir()
 for rel in json.load(open(A/'initial_source_hashes.json')):
  p=out/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((R/rel).read_bytes())
 for p in (R/'programs/models/kimi_k3/hybrid_optimizations').rglob('*.py'):
  q=out/p.relative_to(R);q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(p.read_bytes())
 (out/'evaluation_manifest.json').write_text(json.dumps(m,indent=2))
print(name,m['source_fingerprint'])
