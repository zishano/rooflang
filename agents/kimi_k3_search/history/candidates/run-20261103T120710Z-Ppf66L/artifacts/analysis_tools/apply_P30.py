"""Registered dense TP-only trial from P27; never run during source-frozen work."""
import pathlib,difflib
A=pathlib.Path('/workspace/artifacts');R=pathlib.Path('/workspace/rooflang');p=R/'programs/models/kimi_k3/hybrid.py';old=p.read_text();assert old==(A/'candidates/P27/programs/models/kimi_k3/hybrid.py').read_text()
a=old.index('    # B trial: paired gated-up columns');b=old.index('    # EXP-009 B trial:',a);block=old[a:b]
block=block.replace('        for lid,layer in enumerate(layers):\n            if layer.sw_up is None or layer.sw_down is None:\n                continue\n            up,down=layer.sw_up,layer.sw_down', '        chains = [(lid, layer, "sw_up", "sw_down") for lid, layer in enumerate(layers)]\n        if config.projection_tp:\n            chains += [(lid, layer, "dense_up", "dense_down") for lid, layer in enumerate(layers)]\n        for lid,layer,up_name,down_name in chains:\n            up,down=getattr(layer,up_name,None),getattr(layer,down_name,None)\n            if up is None or down is None:\n                continue')
block=block.replace('            layer.sw_up=up_parts;layer.sw_down=down_parts','            setattr(layer,up_name,up_parts);setattr(layer,down_name,down_parts)')
block=block.replace('            layer.shared_tp_broadcast=broad;layer.shared_tp_reduce=reduce','            if up_name == "sw_up":\n                layer.shared_tp_broadcast=broad;layer.shared_tp_reduce=reduce\n            else:\n                layer.dense_tp_broadcast=broad;layer.dense_tp_reduce=reduce')
new=old[:a]+block+old[b:];assert new!=old
with p.open('w') as f:f.write(new)
(A/'P30-vs-P27.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='P27/hybrid.py',tofile='P30/hybrid.py')))
print('Applied P30 in-place')
