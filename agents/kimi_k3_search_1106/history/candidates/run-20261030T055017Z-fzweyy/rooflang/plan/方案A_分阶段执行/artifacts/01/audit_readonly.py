"""Read-only audit; prints JSON, never imports the simulator or writes files."""
import collections
import csv
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[4]
DATA = ROOT / 'results/kimi_k3_gb300_8gpu_decode'
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def front(rows, timing):
    suffix = '' if timing == 'original' else '_' + timing
    pts = [(r['tokens_per_s_user'+suffix], r['tokens_per_s_gpu'+suffix], r['case_id'], timing)
           for r in rows if r['status']=='ok' and (not suffix or r.get('memory_feasible'+suffix))]
    return pts
def select(pts):
    best = -float('inf'); out=[]
    for x,y,c,t in sorted(pts, key=lambda p:(-p[0],-p[1],p[2])):
        if y > best:
            out.append(dict(case_id=c,timing=t,x=x,y=y)); best=y
    return out
report={'source_hashes':{},'data_hashes':{},'jsonl':{},'csv':{},'evidence':{}}
paths = ['programs/models/kimi_k3','programs/presets/gb300.py','language/optimization/split.py',
         'language/kernels/forward.py','language/kernels/comm.py','language/kernels/kernel.py',
         'language/utils.py','language/placement.py','runtime/simulator.py',
         'programs/experiments/find_pareto_frontier.py','agents/find_pareto_frontier/AGENTS.md',
         'agents/find_pareto_frontier/run-agent.sh','agents/find_pareto_frontier/entrypoint.sh',
         'tests/unit_tests/programs/test_kimi_k3.py']
for rel in paths:
    p=ROOT/rel
    for f in ([p] if p.is_file() else p.glob('*.py')):
        text=f.read_text(); name=str(f.relative_to(ROOT));report['source_hashes'][name]=sha(f)
        report['evidence'][name]=[{'line':i,'text':s.strip()} for i,s in enumerate(text.splitlines(),1)
                                  if s.startswith(('def ','class ')) or any(k in s for k in ('cp * dp !=','Fraction(M * TOPK','H * KDA_HD)', 'kv_transform_tokens=','--mount','task_file=','codex update'))]
for f in ROOT.glob('run_kimik3*.sh'):
    report['source_hashes'][f.name]=sha(f)
    report.setdefault('run_scripts',{})[f.name]=f.read_text()
allrows=[]
for p in sorted(DATA.rglob('*.jsonl')):
    rows=[];errors=[]
    for i,s in enumerate(p.read_text().splitlines(),1):
        if not s.strip():continue
        try:rows.append(json.loads(s))
        except Exception as e:errors.append([i,str(e)])
    key=str(p.relative_to(ROOT));report['data_hashes'][key]=sha(p)
    stats={'count':len(rows),'parse_errors':errors,'duplicates':len(rows)-len({r['case_id'] for r in rows}),
           'status':dict(collections.Counter(r['status'] for r in rows)),'sweeps':[],'frontiers':{}}
    groups=collections.defaultdict(list)
    for r in rows:groups[(r['workload'],r['cp'],r['dp'],r['ep'],tuple(r['pp_partition']))].append(r)
    for k,g in sorted(groups.items()):
        stats['sweeps'].append({'layout':k,'ok_batches':sorted(r['batch_size'] for r in g if r['status']=='ok'),
          'failures':[r for r in g if r['status']!='ok']})
    for w in sorted({r['workload'] for r in rows}):
        rr=[r for r in rows if r['workload']==w]; ps=[]; fs={}
        for t in ('original','elapsed','overlapped'):
            q=front(rr,t); ps+=q;fs[t]=select(q)
        fs['combined']=select(ps);stats['frontiers'][w]=fs
    report['jsonl'][key]=stats
    if p.parent==DATA:allrows=rows
lookup={r['case_id']:r for r in allrows}
for p in sorted(DATA.rglob('*.csv')):
    rows=list(csv.DictReader(p.open())); key=str(p.relative_to(ROOT));report['data_hashes'][key]=sha(p)
    item={'count':len(rows),'status':dict(collections.Counter(r.get('status') for r in rows)),
          'missing_ids':[r.get('case_id') for r in rows if r.get('case_id') not in lookup],'field_mismatches':[]}
    for r in rows:
        orig=lookup.get(r.get('case_id'),{})
        for k,v in orig.items():
            if k not in r or r[k]=='':continue
            try:
                vv = r[k]=='True' if isinstance(v,bool) else float(r[k]) if isinstance(v,(int,float)) else r[k]
                if isinstance(v,list):continue
                if vv!=v:item['field_mismatches'].append([r['case_id'],k])
            except ValueError:item['field_mismatches'].append([r['case_id'],k])
    if p.name in ('pareto_frontier.csv','pareto_by_cp_frontier.csv'):
        sibling=p.parent/'all_points.csv'
        base=[lookup[r['case_id']] for r in csv.DictReader(sibling.open()) if r['case_id'] in lookup]
        expected=[]
        keys=sorted({(r['workload'],r['cp'] if p.name=='pareto_by_cp_frontier.csv' else None) for r in base})
        for w,cp in keys:
            pts=[]
            for t in ('original','elapsed','overlapped'):pts+=front([r for r in base if r['workload']==w and (cp is None or r['cp']==cp)],t)
            expected+=select(pts)
        item['combined_match']=set((r['case_id'],r['_plot_timing']) for r in rows)==set((r['case_id'],r['timing']) for r in expected)
    report['csv'][key]=item
report['initial_git_status']=subprocess.check_output(['git','status','--short'],cwd=ROOT,text=True)
report['missing_provenance']=['per-case source hash','historical exact CLI','dependency lock','per-case full trace','checkpoint numerical reference']
print(json.dumps(report,ensure_ascii=False,indent=2))
