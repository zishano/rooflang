import json,pathlib,collections,decimal,sys
D=decimal.Decimal;decimal.getcontext().prec=60
root=pathlib.Path('/workspace/artifacts');source=pathlib.Path(sys.argv[1]);dest=root/(sys.argv[2] if len(sys.argv)>2 else 'comparison');dest.mkdir(exist_ok=True)
def read(p):return [json.loads(l,parse_float=D) for l in p.read_text().splitlines() if l.strip()]
x='tokens_per_s_user_overlapped';y='tokens_per_s_gpu_overlapped'
def group(a):return(a['workload'],a['hardware'],a['n_gpus'])
def feasible(a):return a.get('status')=='ok' and a.get('memory_feasible_overlapped') is True
def weak(a,b):return a[x]>=b[x] and a[y]>=b[y]
def strict(a,b):return weak(a,b) and (a[x]>b[x] or a[y]>b[y])
def frontier(rs):
 a=[r for r in rs if feasible(r)];return [r for r in a if not any(group(r)==group(o) and strict(o,r) for o in a)]
def point(a):return {'case_id':a['case_id'],'x':str(a[x]),'y':str(a[y]),'group':group(a)}
old=read(pathlib.Path('/workspace/results/raw_results.jsonl'));new=read(source);fo=frontier(old);fn=frontier(new);fu=frontier(fo+fn)
removed=[o for o in fo if any(group(n)==group(o) and strict(n,o) for n in fu)]
missing=[point(o) for o in fo if not any(group(n)==group(o) and weak(n,o) for n in fn)]
witness=[]
for n in fn:
 if not any(n is a for a in fu):continue
 ds=[o for o in removed if group(n)==group(o) and weak(n,o)]
 if not ds:continue
 deltas=[]
 for o in ds:
  assert o[x]>0 and o[y]>0,'Zero/nonpositive denominator; explicit absolute threshold required'
  dx=(n[x]-o[x])/o[x];dy=(n[y]-o[y])/o[y]
  deltas.append({'old':point(o),'delta_x':str(dx),'delta_y':str(dy),'passes':dx>=D('.05') or dy>=D('.05')})
 witness.append({'new':point(n),'D':deltas,'significant':all(d['passes'] for d in deltas)})
report={'old_count':len(old),'final_count':len(new),'old_status':dict(collections.Counter(a['status'] for a in old)),'final_status':dict(collections.Counter(a['status'] for a in new)),'F_old':[point(a) for a in fo],'F_final':[point(a) for a in fn],'F_union':[point(a) for a in fu],'missing_preservation':missing,'witnesses':witness,'acceptance':not missing and any(w['significant'] for w in witness),'missing_supplied_identities':sorted({a['case_id'] for a in old}-{a['case_id'] for a in new})}
(dest/'report.json').write_text(json.dumps(report,indent=2))
print(json.dumps({k:v for k,v in report.items() if k not in ['F_old','F_final','F_union','witnesses','missing_supplied_identities']},indent=2));print('significant',sum(w['significant'] for w in witness),'missing_cases',len(report['missing_supplied_identities']))
