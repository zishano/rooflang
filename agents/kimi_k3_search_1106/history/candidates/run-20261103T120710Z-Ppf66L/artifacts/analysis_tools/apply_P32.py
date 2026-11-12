"""Legitimate constructor per-layer strategy; call after all frozen P31 processes exit."""
import pathlib,difflib
A=pathlib.Path('/workspace/artifacts');R=pathlib.Path('/workspace/rooflang');p=R/'programs/models/kimi_k3/hybrid.py';old=p.read_text();assert old==(A/'candidates/P31/programs/models/kimi_k3/hybrid.py').read_text()
new=old.replace('    for lid,layer in enumerate(layers):\n        offset=layer_stages[lid]*config.ep','    for lid,layer in enumerate(layers):\n        # B trial: KDA owns complete heads for disjoint request groups.\n        # MLA keeps the declared ATP/ADP/DCP layout; every layer boundary\n        # restores the original full hidden tensor with charged collectives.\n        A,T,C=config.dpa,config.tp,config.dcp\n        kda_batch_layout=(config.projection_tp and layer.is_kda\n                          and config.tp>1 and B%config.ep==0)\n        if kda_batch_layout:\n            A,T,C=config.ep,1,1\n        b=B//A;h=H//T\n        offset=layer_stages[lid]*config.ep')
new=new.replace("'attention_dp_replicas':A,'pp_stage':layer_stages[lid]}","'attention_dp_replicas':A,'attention_tp':T,'attention_dcp':C,\n                              'kda_batch_layout':kda_batch_layout,'pp_stage':layer_stages[lid]}")
new=new.replace("    state_ready=add(KeepAlive('full_state_ready',{},{}))","    # Later stateless branch placement retains the parent's declared policy.\n    A,T,C=config.dpa,config.tp,config.dcp\n    b=B//A;h=H//T\n    state_ready=add(KeepAlive('full_state_ready',{},{}))")
assert new!=old and 'kda_batch_layout' in new
with p.open('w') as f:f.write(new)
(A/'P32-vs-P31-hybrid.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='P31/hybrid.py',tofile='P32/hybrid.py')))
p=R/'programs/experiments/find_pareto_frontier.py';old=p.read_text();assert old==(A/'candidates/P31/programs/experiments/find_pareto_frontier.py').read_text()
a="                          attention_state_bytes=sum(t.size_bytes for k in hybrid_meta['preloads']"
b="                          layer_attention_layouts=hybrid_meta['layer_records'],\n                          attention_state_bytes=sum(t.size_bytes for k in hybrid_meta['preloads']"
assert old.count(a)==1;new=old.replace(a,b)
with p.open('w') as f:f.write(new)
(A/'P32-vs-P31-metadata.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='P31/find_pareto_frontier.py',tofile='P32/find_pareto_frontier.py')))
print('P32 in-place: actual per-layer constructor and diagnostic layout metadata only')
