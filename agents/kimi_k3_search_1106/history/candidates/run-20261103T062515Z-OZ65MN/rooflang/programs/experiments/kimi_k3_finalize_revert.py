import fcntl,json
from pathlib import Path

root=Path('/workspace/artifacts'); repo=Path('/workspace/rooflang')
event={'event':'FUSION_REVERT','status':'NO_INCREMENT_REVERTED','reason':'All representative parent increments stayed below 5%; model files restored byte-exact to the retained parent. The PP projection test failure reproduces after revert and is inherited from that parent, not caused by EXP-002/003/004.','restored_hashes':{'hybrid.py':'1881baaad9d0aa40bbf6066ded925a39bfc19bfdbb0850e3bf4eacfa12e911a5','mla_parallel.py':'03a256d2ad0db08ebcbfe07b2e531b822180eb2f5c483e78d8eb0471fb646122'},'tests':'22 passed, 1 failed: test_pp_projection_does_not_span_whole_model; identical failure after revert'}
with (root/'hypothesis_ledger.jsonl').open('a') as f:f.write(json.dumps(event,sort_keys=True)+'\n')
with (root/'history_transfer_results.jsonl').open('a') as f:
    for eid in ('EXP-002','EXP-003','EXP-004'):
        f.write(json.dumps({'experience_id':eid,'run':'current','status':'NO_INCREMENT','disposition':'REVERTED','evidence':'/workspace/artifacts/fusion_matched_case_comparison.csv','boundary':'positive representative simulation increments below 5%; not retained','inherited_test_gap':'test_pp_projection_does_not_span_whole_model also fails on restored parent'},sort_keys=True)+'\n')
h=json.loads((root/'handoff.json').read_text())
h.update(candidate='combined-edge-tp-placement-v1 (fusion trials reverted)',candidate_source_fingerprint='5eb63bd93039e207522ed8c52a04d4eaf937f474eedd6e49238732ef3258415b',status='ACTIVE_INCOMPLETE')
h['pending']=['resolve inherited PP projection regression on retained parent','initial same-strategy PP4/PP8 baselines','full PP4/PP8 and remaining batch-domain audit','EXP-010 separated A/B implementation','remaining combinations and formal stop bounds']
h['validation']={'targeted_tests':'22 passed, 1 failed','failure':'test_pp_projection_does_not_span_whole_model','failure_scope':'reproduces on byte-exact restored parent; fusion not causal'}
(root/'handoff.json').write_text(json.dumps(h,indent=2)+'\n')
with (root/'comparison.md').open('a') as f:
    f.write('\n## Retention decision\n\nEXP-002/003/004 were reverted because their combined immediate-parent gain remained below 5%. `hybrid.py` and `mla_parallel.py` are byte-exact to the pre-trial retained parent. The targeted frozen suite reports 22 passed and one inherited failure, `test_pp_projection_does_not_span_whole_model`, which reproduces after revert. Therefore this checkpoint remains ACTIVE_INCOMPLETE and does not claim final acceptance.\n')
sk=repo/'agents/kimi_k3_search/OPTIMIZATION_SKELETON.md'
with sk.open('r+') as f:
    fcntl.flock(f,fcntl.LOCK_EX); t=f.read(); marker='- **Retention correction**:'
    if marker not in t:
        f.seek(0,2);f.write('\n'+marker+' EXP-002/003/004 trial code was reverted after positive but sub-5% results. The PP projection frozen-test failure reproduces on the byte-exact restored parent, so it is an inherited retained-parent validation gap rather than a fusion-caused regression. Do not treat these trials as retained implementation gain.\n')
    fcntl.flock(f,fcntl.LOCK_UN)
print(json.dumps(event))
