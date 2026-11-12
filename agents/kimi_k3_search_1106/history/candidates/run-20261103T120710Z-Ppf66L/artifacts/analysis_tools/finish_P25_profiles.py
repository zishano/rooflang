import pathlib,json,csv,hashlib,datetime
A=pathlib.Path('/workspace/artifacts');root=A/'dense_feedback/P25-fresh-representatives';records=[json.loads(l) for l in (A/'evaluations/P25-fresh-representatives/raw_results.jsonl').open()];refs={json.loads(l)['case_id']:(json.loads(l),str(p),n) for d in ['P24-expert-tp-plus-routed-up-screen','P25-expert-routed-up-PP-edge-screen'] for p in (A/'evaluations'/d).glob('raw_results.jsonl') for n,l in enumerate(p.open(),1)};idx=json.load(open(A/'analysis_index.json'));out=[]
for r in records:
 d=root/r['case_id'];assert (d/'operator_diagnosis.md').exists();b,bp,bn=refs[r['case_id']];fields=[k for k in r if any(s in k for s in ['tokens_per_s','latency','peak','memory_feasible'])];differences={k:[b.get(k),r[k]] for k in fields if b.get(k)!=r[k]};assert not differences,differences
 if b['source_fingerprint']!=r['source_fingerprint']:assert r['pp']==1,'P25 vsP24 has identical graph branch onlyatPP1'
 profile=d/'profile.json';h=hashlib.sha256()
 with profile.open('rb') as f:
  for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
 entry={'profile':str(profile),'sha256':h.hexdigest(),'raw':str(A/'evaluations/P25-fresh-representatives/raw_results.jsonl'),'source_fingerprint':r['source_fingerprint'],'operators':str(d/'operators.csv'),'diagnosis':str(d/'operator_diagnosis.md'),'status':'AVAILABLE','metric_invariance':not differences,'reference':[bp,bn],'reference_source':b['source_fingerprint'],'reference_scope':'sameP25 source' if b['source_fingerprint']==r['source_fingerprint'] else 'P24 samePP1 branch; P25 onlyextends PP edgeguard','units':'ms,bytes,decimalGB','limitations':'cumulative service/union are not causalcriticalpath; no realGPU numericalexecution'}
 idx=[x for x in idx if x.get('profile')!=str(profile)];idx.append(entry);out.append({**entry,'devices':list(csv.DictReader((d/'devices.csv').open(encoding='utf-8-sig'))),'hbm':list(csv.DictReader((d/'hbm.csv').open(encoding='utf-8-sig')))})
assert len(out)==4,'must wait wholeprofile pool before invoking final audit'
(A/'analysis_index.json').write_text(json.dumps(idx,indent=2));(A/'P25-profile-final-invariance-diagnostics.json').write_text(json.dumps(out,indent=2));print('PASS4 freshprofiles; metric invariance')
