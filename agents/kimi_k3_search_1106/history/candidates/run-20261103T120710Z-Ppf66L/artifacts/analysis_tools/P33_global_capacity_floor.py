"""Conservative global HBM necessary bound for all KDA degree policies, no simulator/run."""
import pathlib,json,math,hashlib
from fractions import Fraction
A=pathlib.Path('/workspace/artifacts');gs=json.load(open(A/'P27-capacity-floor-graphs.json'));unit=json.load(open(A/'P33-legality-cost-audit.json'))['KDA_candidate_weight_bytes'];assert unit==30686944632
rows=[]
for g in gs:
 s=g['strategy'];oldW=sum(g['weights_bytes'].values());oldKDA=unit*s['attn_dp'];minW=oldW-oldKDA+unit;cap=sum(g['caps_bytes'].values());assert minW>0
 for C in [8192,16384,32768,65536,131072]:
  coef=sum(Fraction(v) for v in g['other_preloaded_bytes_per_global_batch'].values())+C*sum(Fraction(v) for v in g['kv_old_bytes_per_global_batch_per_context_token'].values());coef*=s['pp'];bound=math.floor(Fraction(int(cap-minW),1)/coef)
  rows.append(dict(strategy=s,context=C,global_HBM_capacity_bytes=cap,global_resident_weight_lower_bound_bytes=minW,global_old_preload_bytes_per_batch_exact=str(coef),relaxed_batch_upper_bound=bound,max_legal_external_batch_upper_bound=bound-bound%s['attn_dp']))
out=dict(status='CONSERVATIVE_NECESSARY_BOUND',basis='23 actual P27 fixedstrategy graphs; exact P31 edge/dense slice ledger preserves whole-system weight totals; P33 changes only KDA replica count. Minimum KDA physical weights is one full original copy across each layer stage, total30.686944632GB for69layers. Each legal KDA layout has ADP>=1, so min residentW=parentW-(parentADP-1)*KDAunique. Original MLA/KDA oldpreload totals unchanged by KDA ownership; PP overlap multiplies oldpreload footprint by PP per protected evaluator.',valid_for=['P31','P33 any legal policy','proposed P34 if exact min-copy audit passes'],bounds_only=True,not_memory_monotonicity_proof=True,does_not_exclude_unmeasured_cases_below_bound=True,excludes='newstate, activations, workspace, all placement imbalance; no new-state coexistence assumption',rows=rows,tool_sha256=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest())
(A/'P33-global-capacity-floor.json').write_text(json.dumps(out,indent=2));print('bounds',len(rows),'maximum',max(x['relaxed_batch_upper_bound'] for x in rows))
# Independently compare conservative max-card floor with all compatible actual ok records.
allowed={json.load(open(A/'candidates'/n/'evaluation_manifest.json'))['source_fingerprint'] for n in ['P31','P33']};checked={};errors=[]
for p in (A/'evaluations').rglob('raw_results.jsonl'):
 for line,l in enumerate(p.open(),1):
  r=json.loads(l)
  if r.get('source_fingerprint') not in allowed or r.get('status')!='ok':continue
  key=(r['source_fingerprint'],r['case_id']);
  if key in checked:continue
  x=next(x for x in rows if x['context']==r['seq_prefill'] and all(x['strategy'][a]==r[b] for a,b in [('attn_dp','dp'),('attn_tp','attn_tp'),('dcp','dcp'),('pp_partition','pp_partition')]))
  floor=(x['global_resident_weight_lower_bound_bytes']+float(Fraction(x['global_old_preload_bytes_per_batch_exact']))*r['batch_size'])/8e9
  if floor>r['peak_hbm_gb_overlapped']+1e-6:errors.append(dict(path=str(p),line=line,floor_minimum_max_card_GB=floor,actual_max_card_GB=r['peak_hbm_gb_overlapped']))
  checked[key]=dict(path=str(p),line=line)
assert not errors,errors
(A/'P33-global-capacity-floor-actual-check.json').write_text(json.dumps(dict(status='PASS',checked_unique_actual_ok=len(checked),errors=errors,tool_sha256=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),limitation='only sanity check; floor proof is weight/old-state invariant, not extrapolated monotonicity'),indent=2));print('actualfloorchecks',len(checked),'errors',len(errors))
