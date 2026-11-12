from pathlib import Path
p=Path('/workspace/rooflang/programs/models/kimi_k3/optimization.py')
s=Path('/workspace/artifacts/h3_optimization.py').read_text()
s=s.replace('from rooflang.language.kernels.identity import Spawn','from rooflang.language.kernels.identity import Spawn\nfrom rooflang.language.kernels.kernel import Kernel\nfrom rooflang.runtime.simulator import Simulator')
s=s.replace('batch_split, column_split,','batch_split, row_split, column_split,')
s=s.replace('            split = _decode_projection_split(kernel, cp, dp)','            split = _decode_projection_split(kernel, cp, dp)\n            if cp == 1 and batch_size * TOPK >= N_EXPERTS and name == "sw_down":\n                split = row_split')
pos=s.index('def optimize_model_cluster_decode(')
s=s[:pos]+Path('/workspace/artifacts/local_fusion_helpers.txt').read_text()+s[pos:]
pos=s.index('def optimize_model_cluster_decode(')
a,b=s[:pos],s[pos:]
b=b.replace('    return g, placement','    if cp == 1:\n        _fuse_local_decode(g, placement, layers)\n    return g, placement',1)
s=a+b
p.write_text(s)
Path('/workspace/artifacts/h8_optimization.py').write_text(s)
