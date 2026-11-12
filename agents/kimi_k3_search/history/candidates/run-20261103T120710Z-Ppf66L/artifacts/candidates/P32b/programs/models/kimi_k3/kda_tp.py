"""B1 KDA TP cost graph with explicit two-token state dependencies.

Not a numerical KDA implementation. Formulas and dtypes follow model.py and
forward.py; no model configuration, generic split or runtime is changed.
"""
from dataclasses import dataclass

from rooflang.language.graph import ComputeGraph
from rooflang.language.placement import Placement
from rooflang.language.tensor import Tensor
from rooflang.language.kernels.identity import Spawn
from rooflang.language.kernels.comm import Broadcast, Gather, Scatter, Reduce
from rooflang.language.kernels.forward import (
    KimiK3DeltaAttn, KimiK3DeltaAttnStateStore, ElementwiseOp,
)
from rooflang.programs.models.kimi_k3.model import _make_gemm, _make_norm
from rooflang.programs.models.kimi_k3.config import D, H, KDA_HD, KDA_CONV, KDA_CHUNK
from rooflang.programs.models.kimi_k3.dcp import CostOp, KeepAlive
from rooflang.programs.presets.gb300 import GB300Cluster


def head_indices(rank, tp=8):
    if tp not in (1, 2, 4, 8) or not 0 <= rank < tp:
        raise ValueError('supports TP dividing eight and rank in TP group')
    return range(rank * (H // tp), (rank + 1) * (H // tp))


def layout_slice(name, rank, tp=8):
    """Axis and original index range; flattened vectors expand each head."""
    heads = head_indices(rank, tp)
    if name in ('q', 'k', 'v', 'g', 'gate'):
        return 2, range(heads.start * KDA_HD, heads.stop * KDA_HD)
    if name == 'beta':
        return 2, heads
    if name in ('state', 'conv_state', 'conv_w', 'conv_b'):
        return 1, heads
    if name in ('A_log', 'dt_bias'):
        return 0, heads
    raise ValueError(f'unknown tensor: {name}')


def projection_slice(name, rank, tp=8):
    """Original weight/scale axis intervals; scale order is metadata only."""
    heads = head_indices(rank, tp)
    if name == 'f_a':
        if rank != 0:
            raise ValueError('f_a exists only on leader')
        return dict(axis=None, start=0, stop=KDA_HD, scale_axis=None)
    axis = 0 if name == 'wo' else 1
    width = 1 if name == 'beta' else KDA_HD
    start, stop = heads.start * width, heads.stop * width
    return dict(axis=axis, start=start, stop=stop,
                scale_axis=None if name == 'beta' else axis,
                scale_start=None if name == 'beta' else start // 128,
                scale_stop=None if name == 'beta' else stop // 128)


class KdaOutputReduce(Reduce):
    """Charge all (TP-1)*D additions; preserve existing network cost model."""
    @property
    def flops(self):
        return (self.world - 1) * D


@dataclass
class KdaGraph:
    graph: ComputeGraph
    placement: Placement
    hardware: GB300Cluster
    start: object
    step_starts: list
    outputs: list
    ready: list
    operations: dict
    metadata: dict


def build_kda_tp(tp=8, steps=2, batch=1):
    if tp not in (1, 2, 4, 8) or steps not in (1, 2) or batch != 1:
        raise ValueError('supports B1, TP dividing eight, one or two tokens')
    hw = GB300Cluster(nvl_scope=8, n_nodes=1)
    graph = ComputeGraph()
    placement = Placement(hw, graph)
    devices = sorted((n for n in hw.nodes if getattr(n, 'kind', None) == 'gpu'), key=lambda n:n.name)
    ops = {}

    def add(k, label, rank=None, step=None):
        k.label, k.rank, k.step = label, rank, step
        graph.add_kernel(k)
        if rank is not None:
            placement.set_kernel_device(k, devices[rank])
        ops.setdefault(label, []).append(k)
        return k

    def edge(src, dst, port):
        graph.add_data_edge(src[0], dst, {src[1]: port})

    def copy_tensor(t):
        return Tensor(t.dtype, t.shape)

    def fan(src, count, rank, step):
        t = src[0].outputs[src[1]]
        k = Spawn(count)
        k.inputs = {'x':copy_tensor(t)}
        k.outputs = {f'o{i}':copy_tensor(t) for i in range(count)}
        add(k, 'fan', rank, step)
        edge(src, k, 'x')
        return [(k, f'o{i}') for i in range(count)]

    def scatter_or_broadcast(src, broadcast, step):
        if tp == 1:
            return [src]
        t = src[0].outputs[src[1]]
        k = Broadcast(t.size_bytes, tp) if broadcast else Scatter(t.size_bytes, tp, dim=2)
        shape = t.shape if broadcast else (*t.shape[:-1], t.shape[-1] // tp)
        k.inputs = {'x':copy_tensor(t)}
        k.outputs = {f'o{r}':Tensor(t.dtype, shape) for r in range(tp)}
        add(k, 'broadcast' if broadcast else 'norm_scatter', step=step)
        placement.set_tensor_memory(k.inputs['x'], hw.find_local_memory(devices[0]))
        for r in range(tp):
            placement.set_tensor_memory(k.outputs[f'o{r}'], hw.find_local_memory(devices[r]))
        edge(src, k, 'x')
        return [(k, f'o{r}') for r in range(tp)]

    def collect(srcs, reduction, step):
        if tp == 1:
            return srcs[0]
        t = srcs[0][0].outputs[srcs[0][1]]
        shape = t.shape if reduction else (*t.shape[:-1], t.shape[-1] * tp)
        full = Tensor(t.dtype, shape)
        k = KdaOutputReduce(full.size_bytes, tp) if reduction else Gather(full.size_bytes, tp, dim=2)
        k.inputs = {f'i{r}':copy_tensor(t) for r in range(tp)}
        k.outputs = {'y':full}
        add(k, 'wo_reduce' if reduction else 'norm_gather', step=step)
        for r, src in enumerate(srcs):
            placement.set_tensor_memory(k.inputs[f'i{r}'], hw.find_local_memory(devices[r]))
            edge(src, k, f'i{r}')
        placement.set_tensor_memory(full, hw.find_local_memory(devices[0]))
        return k, 'y'

    def weighted(k, name, rank, step):
        for port, t in k.weights.items():
            t.weight_id = f'KDA0.{name}.TP{tp}.rank{rank}.{port}'
        return add(k, name, rank, step)

    h = H // tp
    state_shape = (1, h, KDA_HD, KDA_HD)
    conv_shape = (1, h, 3, KDA_HD, KDA_CONV)
    state, conv, preload = [], [], []
    for r in range(tp):
        k = add(CostOp('state_preload',
                      {'old':Tensor('bf16',state_shape), 'old_conv':Tensor('bf16',conv_shape)},
                      {'state':Tensor('bf16',state_shape), 'conv':Tensor('bf16',conv_shape)}),
                'state_preload', r)
        state.append((k,'state')); conv.append((k,'conv')); preload.append(k)
    hidden = []
    for s in range(steps):
        k = add(CostOp('hidden_input', {'x':Tensor('bf16',(1,1,D))},
                      {'y':Tensor('bf16',(1,1,D))}), 'hidden_input', 0, s)
        hidden.append((k,'y')); preload.append(k)
    start = add(KeepAlive('measurement_start',{},{}), 'measurement_start', 0)
    for k in preload:
        graph.add_control_edge(k,start)
    starts, outputs, ready = [], [], []
    for s in range(steps):
        step_start = add(KeepAlive('step_start',{},{}), 'step_start', 0, s)
        graph.add_control_edge(ready[-1] if s else start, step_start)
        starts.append(step_start)
        gate_input = add(CostOp('input_dependency', {'x':Tensor('bf16',(1,1,D))},
                                       {'y':Tensor('bf16',(1,1,D))}), 'input_dependency', 0, s)
        edge(hidden[s], gate_input, 'x'); graph.add_control_edge(step_start,gate_input)
        # An explicit local copy, charged at output, gates this token's hidden input.
        x_fa, x_proj = fan((gate_input,'y'),2,0,s)
        fa = weighted(_make_gemm(1,1,KDA_HD,D,'fp8'), 'f_a',0,s)
        edge(x_fa,fa,'x')
        fs = scatter_or_broadcast((fa,'y'),True,s)
        xs = scatter_or_broadcast(x_proj,True,s)
        attn, stores, old_holds, wo = [], [], [], []
        gates = []
        for r in range(tp):
            parts = fan(xs[r],5,r,s)
            projections = {}
            for j,name in enumerate(('q','k','v','beta','gate')):
                k = weighted(_make_gemm(1,1,h if name=='beta' else h*KDA_HD,D,
                                         'bf16' if name=='beta' else 'fp8',
                                         out_dtype='fp32' if name=='beta' else 'bf16'),name,r,s)
                edge(parts[j],k,'x'); projections[name] = k
            fb = weighted(_make_gemm(1,1,h*KDA_HD,KDA_HD,'fp8'),'f_b',r,s)
            edge(fs[r],fb,'x')
            k = KimiK3DeltaAttn(1,h,1,KDA_HD,KDA_HD,'recurrent',KDA_CHUNK,KDA_CONV,'bf16','bf16')
            k.inputs = {n:Tensor('bf16',(1,1,h*KDA_HD)) for n in ('q','k','v','g')}
            k.inputs.update(beta=Tensor('fp32',(1,1,h)),state=Tensor('bf16',state_shape),conv_state=Tensor('bf16',conv_shape))
            k.outputs = {'y':Tensor('bf16',(1,1,h*KDA_HD))}
            k.weights = {'conv_w':Tensor('bf16',(3,h,KDA_HD,KDA_CONV)),
                         'conv_b':Tensor('bf16',(3,h,KDA_HD)),
                         'A_log':Tensor('fp32',(h,)), 'dt_bias':Tensor('fp32',(h,KDA_HD))}
            weighted(k,'recurrent',r,s)
            for n in ('q','k','v','beta'): edge((projections[n],'y'),k,n)
            edge((fb,'y'),k,'g')
            sf = fan(state[r],2,r,s); cf = fan(conv[r],2,r,s)
            edge(sf[0],k,'state');edge(cf[0],k,'conv_state')
            old_holds.append((sf[1],cf[1]))
            af = fan((k,'y'),2,r,s)
            store = KimiK3DeltaAttnStateStore(1,h,1,KDA_HD,KDA_HD,KDA_CONV,'bf16')
            store.inputs = {'x':Tensor('bf16',(1,1,h*KDA_HD))}
            store.outputs = {'state':Tensor('bf16',state_shape),'conv_state':Tensor('bf16',conv_shape)}
            add(store,'state_store',r,s);edge(af[1],store,'x')
            stores.append(store);attn.append(af[0]);gates.append(projections['gate'])
        gathered = collect(attn,False,s)
        norm = weighted(_make_norm(1,1,H*KDA_HD),'global_norm',0,s)
        edge(gathered,norm,'x')
        normalized = scatter_or_broadcast((norm,'y'),False,s)
        for r in range(tp):
            gate = ElementwiseOp(1,h*KDA_HD,'bf16',op='sigmoid_mul')
            gate.inputs = {n:Tensor('bf16',(1,1,h*KDA_HD)) for n in ('a','b')}
            gate.outputs = {'y':Tensor('bf16',(1,1,h*KDA_HD))}
            add(gate,'sigmoid_mul',r,s);edge(normalized[r],gate,'a');edge((gates[r],'y'),gate,'b')
            out = weighted(_make_gemm(1,1,D,h*KDA_HD,'fp8'),'wo',r,s)
            edge((gate,'y'),out,'x');wo.append((out,'y'))
        output = collect(wo,True,s)
        outputs.append(output[0])
        barrier = add(KeepAlive('state_ready',{'out':Tensor('bf16',(1,1,D))},{}),'state_ready',0,s)
        edge(output,barrier,'out')
        new_state, new_conv = [], []
        for r,store in enumerate(stores):
            hold = KeepAlive('state_lifetime',{}, {})
            add(hold,'state_lifetime',r,s)
            for name,src in zip(('old','old_conv'),old_holds[r]):
                hold.inputs[name] = copy_tensor(src[0].outputs[src[1]])
                placement.set_tensor_memory(hold.inputs[name],hw.find_local_memory(devices[r]))
                edge(src,hold,name)
            for name in ('state','conv_state'):
                src = (store,name)
                if s+1 < steps:
                    f = fan(src,2,r,s);src=f[0]
                    (new_state if name=='state' else new_conv).append(f[1])
                hold.inputs[name] = copy_tensor(store.outputs[name])
                placement.set_tensor_memory(hold.inputs[name],hw.find_local_memory(devices[r]))
                edge(src,hold,name)
            # Retain old and new distinct buffers through this token's output.
            graph.add_control_edge(output[0],hold)
            graph.add_control_edge(hold,barrier)
        ready.append(barrier);state,conv = new_state,new_conv
    graph.validate();placement.validate(graph)
    return KdaGraph(graph,placement,hw,start,starts,outputs,ready,ops,
                    {'scope':'single KDA unit, normalized hidden input to wo output and persisted state; no residual/AttnRes/FFN',
                     'tp':tp,'batch':1,'steps':steps,'state_bytes_per_rank':2*h*KDA_HD*KDA_HD,
                     'conv_bytes_per_rank':2*h*3*KDA_HD*KDA_CONV,
                     'state_buffering':'old/new distinct, retained through output; preload also materializes HBM inputs',
                     'numerical_execution':False,'context_dependence':'none for fixed-size recurrent state'})
