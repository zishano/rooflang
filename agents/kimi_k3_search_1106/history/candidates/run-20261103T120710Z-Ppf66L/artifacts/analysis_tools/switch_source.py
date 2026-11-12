"""In-place restoration of authorized source files only; call only with no pool live."""
import pathlib,json,sys,hashlib,datetime
A=pathlib.Path('/workspace/artifacts');R=pathlib.Path('/workspace/rooflang');name=sys.argv[1]
allowed=set(json.load(open(A/'initial_source_hashes.json')));archive=A/'initial_source_snapshot' if name=='INITIAL' else A/'candidates'/name
assert archive.exists(),archive
expected='59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f' if name=='INITIAL' else json.load(open(archive/'evaluation_manifest.json'))['source_fingerprint']
# All data are archived before any in-place mutation. No protected model/runtime files.
files={rel:(archive/rel).read_bytes() for rel in allowed if (archive/rel).exists()}
helper_dir='programs/models/kimi_k3/hybrid_optimizations'
archived_helpers={str(p.relative_to(archive)):p.read_bytes() for p in (archive/helper_dir).rglob('*.py')}
files.update(archived_helpers)
remove_helpers=[p for p in (R/helper_dir).rglob('*.py') if str(p.relative_to(R)) not in archived_helpers]
for p in remove_helpers:
 assert any((a/p.relative_to(R)).exists() for a in (A/'candidates').iterdir()),p
assert len(files)>=len(allowed)
for rel,data in files.items():
 p=R/rel;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('wb') as f:f.write(data)
for p in remove_helpers:p.unlink()
from rooflang.programs.experiments import find_pareto_frontier as f
f._select_model('kimi_k3');m=f.evaluation_manifest();assert m['source_fingerprint']==expected,(m['source_fingerprint'],expected)
log={'source':name,'source_fingerprint':expected,'operation':'in-place writes of whitelisted existing files; helper restored/removed inside authorized directory','time':datetime.datetime.now(datetime.timezone.utc).isoformat()}
with (A/'source_switch_log.jsonl').open('a') as out:out.write(json.dumps(log)+'\n')
print(json.dumps(log))
