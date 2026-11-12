"""Apply registered costpolicy and real per-layer KDA constructor, after P31 pools exit."""
import pathlib,difflib
A=pathlib.Path('/workspace/artifacts');R=pathlib.Path('/workspace/rooflang');p=R/'programs/models/kimi_k3/hybrid.py';old=p.read_text();assert old==(A/'candidates/P31/programs/models/kimi_k3/hybrid.py').read_text()
new=old.replace('    for lid,layer in enumerate(layers):\n        offset=layer_stages[lid]*config.ep','    kda_policy=None\n    if config.projection_tp:\n        from rooflang.programs.models.kimi_k3.hybrid_optimizations.kda_policy import choose_kda_layout\n        kda_policy=choose_kda_layout(B,config.ep,config.tp,expand_batch)\n    for lid,layer in enumerate(layers):\n        # MLA retains the declared layout; KDA selects a legal independent\n        # batch/head layout from public shapes and unchanged kernel costs.\n        A,T,C=config.dpa,config.tp,config.dcp\n        if layer.is_kda and kda_policy is not None:\n            T=kda_policy["selected_tp"];A=config.ep//T;C=1\n        b=B//A;h=H//T\n        offset=layer_stages[lid]*config.ep')
new=new.replace("'attention_dp_replicas':A,'pp_stage':layer_stages[lid]}","'attention_dp_replicas':A,'attention_tp':T,\n                              'attention_dcp':1 if layer.is_kda else C,\n                              'kda_layout_changed':layer.is_kda and T!=config.tp,\n                              'pp_stage':layer_stages[lid]}")
new=new.replace("    state_ready=add(KeepAlive('full_state_ready',{},{}))","    # Preserve the parent's declared stateless branch placement policy.\n    A,T,C=config.dpa,config.tp,config.dcp\n    b=B//A;h=H//T\n    state_ready=add(KeepAlive('full_state_ready',{},{}))")
new=new.replace("    meta={'layer_records':layer_records,'state_ready':state_ready,","    meta={'layer_records':layer_records,'kda_layout_policy':kda_policy,'state_ready':state_ready,")
assert new!=old and 'kda_layout_changed' in new
with p.open('w') as f:f.write(new)
helper=R/'programs/models/kimi_k3/hybrid_optimizations/kda_policy.py';assert not helper.exists();helper.write_bytes((A/'P33-kda_policy.py.proposed').read_bytes())
(A/'P33-vs-P31-hybrid.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='P31/hybrid.py',tofile='P33/hybrid.py')))
p=R/'programs/experiments/find_pareto_frontier.py';old=p.read_text();assert old==(A/'candidates/P31/programs/experiments/find_pareto_frontier.py').read_text()
a="                          attention_state_bytes=sum(t.size_bytes for k in hybrid_meta['preloads']";b="                          layer_attention_layouts=hybrid_meta['layer_records'],\n                          kda_layout_policy=hybrid_meta['kda_layout_policy'],\n                          attention_state_bytes=sum(t.size_bytes for k in hybrid_meta['preloads']";assert old.count(a)==1;new=old.replace(a,b)
with p.open('w') as f:f.write(new)
(A/'P33-vs-P31-metadata.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='P31/find_pareto_frontier.py',tofile='P33/find_pareto_frontier.py')))
print('P33 in-place: real independent KDA layout, pure service chooser, diagnostic metadata')
