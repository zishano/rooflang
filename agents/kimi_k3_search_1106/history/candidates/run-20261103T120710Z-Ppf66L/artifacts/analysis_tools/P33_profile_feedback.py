"""Streaming read-only actual operator/device/layer/network/HBM comparison. Units ms/bytes."""
import pathlib,json,csv,collections,hashlib,datetime
A=pathlib.Path('/workspace/artifacts');out=[];types={str(r['layer']):r['type'] for r in json.load(open(A/'P33-mixed-attention-audit.json'))['layer_records']}
for d in sorted((A/'dense_feedback/P33-screen-fresh').iterdir()):
 assert (d/'operator_diagnosis.md').exists();entry=dict(candidate=str(d),parent=None,units='ms, bytes, decimal GB',tables={},observations=[],limitations='Cumulative service and activity unions are not critical path, GPU utilization, or additive end-to-end savings; graph and numerical audits separate')
 roots={'candidate':d};p=A/'dense_feedback/P31-screen-fresh'/d.name
 if p.exists():roots['parent']=p;entry['parent']=str(p)
 for name,root in roots.items():
  totals=collections.defaultdict(lambda:collections.Counter());labels=collections.defaultdict(lambda:collections.Counter());ranks=collections.defaultdict(lambda:collections.Counter());count=0
  with (root/'operators.csv').open(encoding='utf-8-sig',newline='') as f:
   for r in csv.DictReader(f):
    if r['measured']!='True':continue
    count+=1;kind=types.get(r['layer'],'unavailable')
    for k in ['compute_service_ms','memory_service_ms','network_service_ms','loaded_weight_bytes','input_bytes','output_bytes','logical_payload_bytes','transferred_bytes']:
     v=float(r[k] or 0);totals[kind][k]+=v;labels[(kind,r['label'])][k]+=v;ranks[r['device']][k]+=v
  def csvrows(file):
   with (root/file).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
  entry['tables'][name]=dict(measured_operator_count=count,layer_type_services={k:dict(v) for k,v in totals.items()},rank_services={k:dict(v) for k,v in ranks.items()},KDA_label_services={str(k):dict(v) for k,v in labels.items() if k[0]=='KDA'},devices=csvrows('devices.csv'),hbm=csvrows('hbm.csv'),layers_path=str(root/'layers.csv'),communication_path=str(root/'communication.csv'),diagnosis_path=str(root/'operator_diagnosis.md'),operator_csv_sha256=hashlib.sha256((root/'operators.csv').read_bytes()).hexdigest())
 if 'parent' in roots:
  x=entry['tables']['candidate']['layer_type_services']['KDA'];b=entry['tables']['parent']['layer_type_services']['KDA'];entry['observations'].append(dict(KDA_service_delta={k:x[k]-b[k] for k in x},inference='less KDA replicated-weight service, offset by full-head norm/output communication; validate throughput from raw records, not cumulative time sums'))
 out.append(entry)
(A/'P33-profile-feedback.json').write_text(json.dumps(dict(tool_sha256=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),source_fingerprint='e92504685dccfd62298bed404f5610d2e8ead1b204805452e6c191a1400801a1',fresh_profiles=out),indent=2));print('profiles',len(out))
idx=json.load(open(A/'analysis_index.json'));existing={r.get('original_profile_path',r.get('profile')) for r in idx}
for d in sorted((A/'dense_feedback/P33-screen-fresh').iterdir()):
 if str(d/'profile.json') not in existing:idx.append(dict(profile=str(d/'profile.json.gz') if (d/'profile.json.gz').exists() else str(d/'profile.json'),original_profile_path=str(d/'profile.json'),operators=str(d/'operators.csv'),layers=str(d/'layers.csv'),devices=str(d/'devices.csv'),communication=str(d/'communication.csv'),hbm=str(d/'hbm.csv'),diagnosis=str(d/'operator_diagnosis.md'),status='AVAILABLE',source_fingerprint='e92504685dccfd62298bed404f5610d2e8ead1b204805452e6c191a1400801a1',units='ms/bytes/decimalGB',limitation='not exact critical path or GPU execution'))
(A/'analysis_index.json').write_text(json.dumps(idx,indent=2))
