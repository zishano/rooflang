"""Lossless disk relief for this run's completed diagnostic JSON only.
Never touches raw_results.jsonl, snapshots, mounted historical runs or active P9 profiles.
"""
import pathlib,json,gzip,hashlib,shutil,datetime
A=pathlib.Path('/workspace/artifacts');catalog=A/'profile_compression_catalog.json';rows=json.load(open(catalog)) if catalog.exists() else []
for name in ('independent-initial-profile','initial-dcp8-profile','PP-partition-P7','final-P7','P27-fresh-ADP8-B8','P31-screen-fresh','P31-PP-screen-fresh','P32b-screen-fresh','P33-screen-fresh'):
 for p in (A/'dense_feedback'/name).glob('*/profile.json'):
  digest=hashlib.sha256(p.read_bytes()).hexdigest();dest=p.with_suffix('.json.gz')
  assert not dest.exists(),dest
  with p.open('rb') as src,gzip.open(dest,'wb',compresslevel=3) as dst:shutil.copyfileobj(src,dst,1024*1024)
  h=hashlib.sha256()
  with gzip.open(dest,'rb') as src:
   for chunk in iter(lambda:src.read(1024*1024),b''):h.update(chunk)
  assert h.hexdigest()==digest,'lossless verification failure'
  row={'original_path':str(p),'compressed_path':str(dest),'uncompressed_sha256':digest,'uncompressed_bytes':p.stat().st_size,'compressed_bytes':dest.stat().st_size,'gzip_sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'lossless_roundtrip_verified':True,'time':datetime.datetime.now(datetime.timezone.utc).isoformat()};rows.append(row);catalog.write_text(json.dumps(rows,indent=2));p.unlink();print(name,'saved_bytes',row['uncompressed_bytes']-row['compressed_bytes'],flush=True)
idx=json.load(open(A/'analysis_index.json'));by={r['original_path']:r for r in rows}
for r in idx:
 if r.get('profile') in by:
  c=by[r['profile']];r.update(original_profile_path=r['profile'],profile=c['compressed_path'],status='AVAILABLE_LOSSLESS_GZIP',uncompressed_sha256=c['uncompressed_sha256'],restore='gzip.open(compressed_path, rb) restores exact original JSON; compression catalog retains original identity')
(A/'analysis_index.json').write_text(json.dumps(idx,indent=2))
print('verified_saved_bytes',sum(r['uncompressed_bytes']-r['compressed_bytes'] for r in rows))
