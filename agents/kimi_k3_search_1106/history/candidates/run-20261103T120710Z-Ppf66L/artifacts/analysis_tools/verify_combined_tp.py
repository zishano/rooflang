"""Independent union audit: exact actual P31 cost/weight ledger vs actual independent graphs."""
import pathlib,json,collections
from fractions import Fraction
A=pathlib.Path('/workspace/artifacts');b=json.load(open(A/'P27-edge-audit.json'));e=json.load(open(A/'P29-edge-audit.json'));d=json.load(open(A/'P30-dense-audit.json'));c=json.load(open(A/'P31-combined-audit.json'));checks={'protected_contract_PASS':c['contract']['status']=='PASS'}
expected={k:Fraction(e['flops_by_dtype_exact'][k])+Fraction(d['flops_by_dtype_exact'][k])-Fraction(v) for k,v in b['flops_by_dtype_exact'].items()};checks['exact_math_union_including_required_reduce']=expected=={k:Fraction(v) for k,v in c['flops_by_dtype_exact'].items()}
for field in ['resident_weight_bytes_by_memory','loaded_weight_bytes_by_device','communication_counts']:
 expected={k:e[field].get(k,0)+d[field].get(k,0)-b[field].get(k,0) for k in set(e[field])|set(d[field])|set(b[field])};checks[field+'_union']=all(abs(expected.get(k,0)-c[field].get(k,0))<1 for k in set(expected)|set(c[field]))
for field in ['preload_bytes','holds']:checks[field+'_unchanged']=c[field]==b[field]
key=lambda r:json.dumps(r,sort_keys=True);checks['exact_all_edge_dense_weight_identity_shape_dtype_read_placement']=collections.Counter(map(key,c['selected_weights']))==collections.Counter(map(key,e['edge_weights']+d['dense_weights']))
checks['48_edge_dense_weights_and_scales']=len(c['selected_weights'])==48
out=dict(status='PASS' if all(checks.values()) else 'FAIL',checks=checks,source_fingerprint=c['source_fingerprint'],parent_source=b['source_fingerprint'],component_sources=[e['source_fingerprint'],d['source_fingerprint']],scope='Actual ADP8/ATP1/DCP1/EP8 PP1 B8 graph; parameterized column and paired gate/up/down identity proof in23strategy manifests; no GPU numerical execution',source_evidence=['P27-edge-audit.json','P29-edge-audit.json','P30-dense-audit.json','P31-combined-audit.json','P29-P30-algebra-reference.json'])
(A/'P31-legality-cost-audit.json').write_text(json.dumps(out,indent=2));print(json.dumps(out));assert all(checks.values())
