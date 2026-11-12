import pathlib,types,os
p=pathlib.Path('/workspace/rooflang/programs/models/kimi_k3/optimization.py')
s=pathlib.Path('/workspace/artifacts/h2_optimization.py').read_text().replace('Nop, StridedGemm,','Nop, StridedGemm, KimiK3DeltaAttn, KimiK3DeltaAttnStateStore, ReadInput,')
pos=s.index('def optimize_model_cluster_decode(')
s=s[:pos]+pathlib.Path('/workspace/artifacts/head_helpers.txt').read_text()+s[pos:]
pos=s.index('def optimize_model_cluster_decode(');a,b=s[:pos],s[pos:]
b=b.replace('''    pp_degree = len(pp_partition)''','''    use_heads = cp == 1 and dp > 1 and H % dp == 0
    pp_degree = len(pp_partition)''',1)
b=b.replace('''            split = _decode_projection_split(kernel, cp, dp)''','''            split = _decode_projection_split(kernel, cp, dp)
            if use_heads and layer.is_kda and name in (
                    "sa", "sa_fan", "state_store", "kv_cache_fan", "conv_state_fan"):
                split = _decode_head_split''')
b=b.replace('''            _, copies, _ = g.split_kernel(batch_split, cache_read, dp)''','''            _, copies, _ = g.split_kernel(
                _decode_head_split if use_heads and layer.is_kda else batch_split,
                cache_read, dp)''')
b=b.replace('''    _, barrier_dp_copies, _ = g.split_kernel(batch_split, barrier, dp)''','''    _, barrier_dp_copies, _ = g.split_kernel(
        _decode_head_persistence_split if use_heads else batch_split, barrier, dp)''')
SOURCE=a+b
mode=os.environ.get('ROW_MODE')
if mode:
 SOURCE=SOURCE.replace('batch_split, column_split,', 'batch_split, row_split, column_split,')
 SOURCE=SOURCE.replace('AllGather, Broadcast,', 'AllGather, AllToAll, Broadcast,')
 SOURCE=SOURCE.replace('isinstance(kernel, AllGather)', 'isinstance(kernel, (AllGather, AllToAll))')
 SOURCE=SOURCE.replace('kernel.world, kernel.total_bytes,', 'type(kernel), kernel.world, kernel.total_bytes,')
 if mode=='all':
  SOURCE=SOURCE.replace('return column_split\n    return batch_split', 'return row_split if kernel.K > kernel.N and kernel.K % dp == 0 else column_split\n    return batch_split')
 else:
  SOURCE=SOURCE.replace('split = _decode_projection_split(kernel, cp, dp)', 'split = _decode_projection_split(kernel, cp, dp)\n            if cp == 1 and dp > 1 and name in ("wo", "dense_down") and kernel.K % dp == 0:\n                split = row_split')

def module():
 m=types.ModuleType('head_candidate_optimization');exec(compile(SOURCE,str(p),'exec'),m.__dict__);return m
