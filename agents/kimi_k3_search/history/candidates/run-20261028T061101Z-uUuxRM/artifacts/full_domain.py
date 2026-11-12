import pathlib,sys,json,subprocess,collections,time,hashlib,os
root=pathlib.Path('/workspace/artifacts');out=root/sys.argv[1];out.mkdir(exist_ok=True)
source=pathlib.Path('/workspace/rooflang/programs/models/kimi_k3/optimization.py').read_bytes();sha=hashlib.sha256(source).hexdigest()
mark=out/'source.sha256'
if mark.exists():assert mark.read_text()==sha
else: mark.write_text(sha)
manifest=json.load(open(root/'case_manifest.json'));fields=['workload','hardware','n_gpus','batch_size','cp','dp','ep','pp_partition']
def ident(a):return f"{a['workload']}:{a['hardware']}:g{a['n_gpus']}:b{a['batch_size']}:cp{a['cp']}:dp{a['dp']}:ep{a['ep']}:pp"+'-'.join(map(str,a['pp_partition']))
def key(a):return (a['workload'],a['hardware'],a['n_gpus'],a['cp'],a['dp'],a['ep'],tuple(a['pp_partition']))
latest={};path=out/'raw_results.jsonl'
if path.exists():latest={r['case_id']:r for r in map(json.loads,path.read_text().splitlines())}
last={}
for a in manifest:
 if key(a) not in last or a['batch_size']>last[key(a)]['batch_size']:last[key(a)]=a
queue=collections.deque({k:a[k] for k in fields} for a in manifest if a['case_id'] not in latest)
# Continue any completed moved boundary on resume.
for k,a in last.items():
 c={f:a[f] for f in fields}
 while ident(c) in latest and latest[ident(c)]['status']=='ok':c={**c,'batch_size':c['batch_size']*2}
 if c['batch_size']>a['batch_size'] and ident(c) not in latest:queue.append(c)
running={};count=0;heartbeat=0;start=time.time();workers=int(sys.argv[2])
with path.open('a') as raw:
 while queue or running:
  assert hashlib.sha256(pathlib.Path('/workspace/rooflang/programs/models/kimi_k3/optimization.py').read_bytes()).hexdigest()==sha,'Source changed during required run'
  while queue and len(running)<workers:
   a=queue.popleft();cid=ident(a)
   if cid in latest:continue
   target=out/(cid+'.log');log=target.open('w')
   p=subprocess.Popen([sys.executable,str(root/'fresh_worker.py'),json.dumps(a)],stdout=log,stderr=subprocess.STDOUT)
   running[p.pid]=(p,a,log,target,time.time())
  for pid,(p,a,log,target,t0) in list(running.items()):
   rc=p.poll()
   if rc is None:continue
   log.close();content=target.read_text()
   try:
    r=json.loads(content.splitlines()[-1]);assert r['case_id']==ident(a)
   except Exception:
    r={**a,'case_id':ident(a),'status':'worker_error','error':f'exit={rc}; '+content[-2000:]}
   if rc or r['status'] in ['worker_error','error']:
    print('FAIL',pid,rc,ident(a),r.get('error'),flush=True)
   raw.write(json.dumps(r,sort_keys=True)+'\n');raw.flush();os.fsync(raw.fileno());latest[r['case_id']]=r;count+=1
   print('DONE',count,r['status'],r['case_id'],'wall',round(time.time()-t0,1),flush=True)
   if a['batch_size']>=last[key(a)]['batch_size'] and r['status']=='ok':queue.append({**a,'batch_size':a['batch_size']*2})
   del running[pid]
  if time.time()-heartbeat>30:
   print('HEARTBEAT','elapsed',round(time.time()-start,1),'completed',len(latest),'queued',len(queue),'running',{pid:(ident(v[1]),round(time.time()-v[4],1)) for pid,v in running.items()},flush=True);heartbeat=time.time()
  time.sleep(1)
print('COMPLETE',len(latest),collections.Counter(r['status'] for r in latest.values()),flush=True)
