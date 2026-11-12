import pathlib,json,hashlib,csv,datetime
A=pathlib.Path('/workspace/artifacts');idx=json.load(open(A/'analysis_index.json'));known={x.get('profile') for x in idx};out=[]
raw=[json.loads(l) for p in (A/'evaluations/final-replay-e6f5406e2fd93ff0d2679282266bb17d945389366cab4151819bca13fca7b899').glob('batch-*/raw_results.jsonl') for l in p.open()]
for root in sorted((A/'dense_feedback').glob('P17-fresh-*')):
 for p in root.glob('*/profile.json'):
  d=p.parent; pr=json.load(p.open()); rr=[json.loads(l) for l in (A/'evaluations'/root.name/'raw_results.jsonl').open()]; r=next(x for x in rr if x['case_id']==d.name); b=next(x for x in raw if x['case_id']==r['case_id']);fields=[k for k in r if any(s in k for s in ('latency','tokens_per_s','peak','memory_feasible'))];diff={k:[b.get(k),r[k]] for k in fields if b.get(k)!=r[k]};assert not diff,diff
  entry={'profile':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'status':'AVAILABLE','source_fingerprint':r['source_fingerprint'],'raw':str(A/'evaluations'/root.name/'raw_results.jsonl'),'units':'ms, bytes, decimal GB','operators':str(d/'operators.csv'),'diagnosis':str(d/'operator_diagnosis.md'),'metric_invariance_vs_actual_replay':not diff,'limitation':'cumulative services and active union are not causal critical path; no real GPU execution'}
  if str(p) not in known:idx.append(entry)
  out.append({**entry,'devices':list(csv.DictReader((d/'devices.csv').open())),'hbm':list(csv.DictReader((d/'hbm.csv').open())),'communication':list(csv.DictReader((d/'communication.csv').open()))})
(A/'analysis_index.json').write_text(json.dumps(idx,indent=2));(A/'P17-profile-final-invariance-diagnostics.json').write_text(json.dumps(out,indent=2));print('PASS',len(out))
