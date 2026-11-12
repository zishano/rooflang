import json,collections,csv,pathlib
P=pathlib.Path('/workspace/artifacts')
r=[json.loads(l) for l in open('/workspace/results/raw_results.jsonl') if l.strip()]
x='tokens_per_s_user_overlapped'; y='tokens_per_s_gpu_overlapped'
def dom(a,b): return a[x]>=b[x] and a[y]>=b[y] and (a[x]>b[x] or a[y]>b[y])
def frontier(rs):
 f=[a for a in rs if a.get('status')=='ok' and a.get('memory_feasible_overlapped') is True]
 return sorted([a for a in f if not any(dom(b,a) for b in f)],key=lambda a:a[x])
groups=collections.defaultdict(list); sweeps=collections.defaultdict(list)
for a in r:
 groups[a['workload'],a['hardware'],a['n_gpus']].append(a)
 sweeps[a['workload'],a['hardware'],a['n_gpus'],a['cp'],a['dp'],a['ep'],tuple(a['pp_partition'])].append(a)
f=[a for g in groups.values() for a in frontier(g)]
json.dump(f,open(P/'F_old.json','w'),indent=2)
json.dump(r,open(P/'case_manifest.json','w'),indent=2)
with open(P/'baseline_analysis.txt','w') as o:
 print('status',collections.Counter(a['status'] for a in r),'unique',len({a['case_id'] for a in r}),file=o)
 print('groups',list(groups),file=o)
 print('zero denominators',[(a['case_id'],a[x],a[y]) for a in f if a[x]<=0 or a[y]<=0],file=o)
 for k,v in sweeps.items():
  print('SWEEP',k,[(a['batch_size'],a['status'],a.get('memory_feasible_overlapped')) for a in v],file=o)
 for a in f: print('FRONTIER',a['case_id'],repr(a[x]),repr(a[y]),'compute',a['compute_ratio'],'comm',a['communication_ratio'],'bubble',1-a['compute_ratio']-a['communication_ratio'],'hbm',a['peak_hbm_gb_overlapped'],file=o)
print(open(P/'baseline_analysis.txt').read())
