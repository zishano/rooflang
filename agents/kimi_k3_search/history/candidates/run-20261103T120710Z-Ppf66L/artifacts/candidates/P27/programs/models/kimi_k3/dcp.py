"""Single-layer MLA attention-core cost graph, not a full decoder layer.

Boundary: head-sharded Q (after wq_b) and resident latent KV -> head-sharded
attention output (before output gate/wo). No numerical execution is provided.
FP32 scalar operations, including exp/log, use a one-FLOP proxy; this is an
explicit uncalibrated roofline approximation, not a hardware kernel model.
"""
from dataclasses import dataclass

from rooflang.language.graph import ComputeGraph
from rooflang.language.kernels.kernel import Kernel
from rooflang.language.kernels.comm import AllGather, AllToAll
from rooflang.language.kernels.identity import Spawn
from rooflang.language.placement import Placement
from rooflang.language.tensor import Tensor
from rooflang.programs.presets.gb300 import GB300Cluster


class CostOp(Kernel):
    def __init__(self, label, inputs, outputs, work=None, weights=None):
        super().__init__(inputs=inputs, outputs=outputs, weights=weights)
        self.label = label
        self.work = work or {}

    @property
    def flops(self):
        return sum(self.work.values())

    @property
    def flops_by_dtype(self):
        return self.work


class KeepAlive(CostOp):
    """Dependency-only pin: retains tensors without rereading them."""
    def input_read_fraction(self, port):
        return 0.0


@dataclass
class CoreGraph:
    graph: ComputeGraph
    placement: Placement
    hardware: GB300Cluster
    start: Kernel
    finishes: list
    operations: dict
    metadata: dict


def positions(length, rank, dcp):
    if dcp not in (1, 8) or not 0 <= rank < 8 or length < 1:
        raise ValueError('requires positive context, rank 0..7, DCP1/8')
    return range(0 if dcp == 1 else rank, length, dcp)


def packed_offset(destination, head, component):
    """FP32-element offset in one sender's destination-major packed buffer."""
    if not 0 <= destination < 8 or not 0 <= head < 12:
        raise ValueError('invalid head/destination')
    base = destination * (12 * 512 + 12)
    if component == 'lse':
        return base + 12 * 512 + head
    if isinstance(component, int) and 0 <= component < 512:
        return base + head * 512 + component
    raise ValueError('invalid component')


def build_mla_core(context, dcp, batch=1):
    if batch != 1 or dcp not in (1, 8) or not isinstance(context, int) or context < 1:
        raise ValueError('stage02 supports B1, TP8, DCP1/8 and positive context only')
    hw = GB300Cluster(nvl_scope=8, n_nodes=1)
    g = ComputeGraph(); p = Placement(hardware=hw, graph=g)
    devices = sorted((x for x in hw.nodes if getattr(x, 'kind', None) == 'gpu'), key=lambda x:x.name)
    ops = {}

    def add(k, rank=None):
        g.add_kernel(k)
        if rank is not None:
            p.set_kernel_device(k, devices[rank])
        ops.setdefault(getattr(k, 'label', type(k).__name__), []).append(k)
        return k

    def edge(src, port, dst, target):
        g.add_data_edge(src, dst, {port:target})

    def fan(src, port, rank):
        t=src.outputs[port]
        k=Spawn(world=2)
        k.inputs={'x':Tensor(t.dtype,t.shape)}
        k.outputs={'a':Tensor(t.dtype,t.shape),'b':Tensor(t.dtype,t.shape)}
        add(k,rank);edge(src,port,k,'x')
        return k

    # Explicit HBM materialization phase; not SSD traffic and not timed decode.
    caches=[]; queries=[]
    for r in range(8):
        n=len(positions(context,r,dcp))
        caches.append(add(CostOp('kv_preload', {'source':Tensor('fp8',(1,n,576))},
                                 {'kv':Tensor('fp8',(1,n,576))}),r))
        queries.append(add(CostOp('q_input', {'source':Tensor('bf16',(1,12,192))},
                                  {'q':Tensor('bf16',(1,12,192))}),r))
    start=add(CostOp('measurement_start',{},{}),0)
    for k in caches+queries:g.add_control_edge(k,start)
    cache_fans=[fan(k,'kv',r) for r,k in enumerate(caches)]
    absorbed=[]
    for r in range(8):
        k=add(CostOp('q_absorb',{'q':Tensor('bf16',(1,12,192))},
                     {'q':Tensor('bf16',(1,12,576))},{'fp8':2*12*128*512},
                     {'w':Tensor('fp8',(12,128,512),f'K0.kb.{r}'),
                      'scale':Tensor('ue8m0',(48,),f'K0.kb.scale.{r}')}),r)
        edge(queries[r],'q',k,'q');g.add_control_edge(start,k);absorbed.append(k)
    qsrc=absorbed
    if dcp==8:
        ag=AllGather(96*576*2,8)
        ag.inputs={f'i{r}':Tensor('bf16',(1,12,576)) for r in range(8)}
        ag.outputs={f'o{r}':Tensor('bf16',(1,96,576)) for r in range(8)}
        add(ag)
        for r in range(8):
            edge(absorbed[r],'q',ag,f'i{r}')
            for t in (ag.inputs[f'i{r}'],ag.outputs[f'o{r}']):p.set_tensor_memory(t,hw.find_local_memory(devices[r]))
        qsrc=[ag]*8
    scans=[];packs=[]
    for r in range(8):
        h=12*dcp;n=len(positions(context,r,dcp))
        # Stable softmax/LSE proxy includes reductions, exp/log and normalization.
        k=add(CostOp('local_attention',{'q':Tensor('bf16',(1,h,576)),
                     'kv':Tensor('fp8',(1,n,576))},
                     {'partial':Tensor('fp32',(1,h,512)), 'lse':Tensor('fp32',(1,h))},
                     {'fp8':2*h*n*(576+512),'fp32':h*(5*n+2)}),r)
        edge(qsrc[r],f'o{r}' if dcp==8 else 'q',k,'q');edge(cache_fans[r],'a',k,'kv');scans.append(k)
        if dcp==8:
            pack=add(CostOp('pack',{'partial':Tensor('fp32',(1,96,512)), 'lse':Tensor('fp32',(1,96))},
                            {'packed':Tensor('fp32',(8,12*513))}),r)
            edge(k,'partial',pack,'partial');edge(k,'lse',pack,'lse');packs.append(pack)
    merged=scans
    if dcp==8:
        a2a=AllToAll(196992,8)
        a2a.inputs={f'i{r}':Tensor('fp32',(8,12*513)) for r in range(8)}
        a2a.outputs={f'o{r}':Tensor('fp32',(8,12*513)) for r in range(8)}
        add(a2a);merged=[]
        for r in range(8):
            edge(packs[r],'packed',a2a,f'i{r}')
            for t in (a2a.inputs[f'i{r}'],a2a.outputs[f'o{r}']):p.set_tensor_memory(t,hw.find_local_memory(devices[r]))
            recv=fan(a2a,f'o{r}',r)
            # Explicit stats then weighted sum exposes scratch and its HBM traffic.
            stats=add(CostOp('merge_stats',{'packed':Tensor('fp32',(8,12*513))},
                             {'weights':Tensor('fp32',(8,12))},{'fp32':12*(7+8+7+8+8)}),r)
            edge(recv,'a',stats,'packed')
            m=add(CostOp('merge_sum',{'packed':Tensor('fp32',(8,12*513)), 'weights':Tensor('fp32',(8,12))},
                         {'partial':Tensor('fp32',(1,12,512))},{'fp32':12*512*15}),r)
            edge(recv,'b',m,'packed');edge(stats,'weights',m,'weights');merged.append(m)
    finishes=[]
    for r in range(8):
        cast=add(CostOp('latent_cast',{'x':Tensor('fp32',(1,12,512))},
                        {'y':Tensor('bf16',(1,12,512))},{'fp32':12*512}),r)
        edge(merged[r],'partial',cast,'x')
        out=add(CostOp('value_project',{'x':Tensor('bf16',(1,12,512))},
                      {'y':Tensor('bf16',(1,12,128))},{'fp8':2*12*512*128},
                      {'w':Tensor('fp8',(12,512,128),f'K0.vb.{r}'),
                       'scale':Tensor('ue8m0',(48,),f'K0.vb.scale.{r}')}),r)
        edge(cast,'y',out,'x');finishes.append(out)
        keep=add(KeepAlive('resident_boundary',{'kv':Tensor('fp8',caches[r].outputs['kv'].shape),
                           'out':Tensor('bf16',(1,12,128))},{}),r)
        edge(cache_fans[r],'b',keep,'kv');edge(out,'y',keep,'out')
        if dcp==1:
            keep.inputs['lse']=Tensor('fp32',(1,12))
            p.set_tensor_memory(keep.inputs['lse'],hw.find_local_memory(devices[r]))
            edge(scans[r],'lse',keep,'lse')
        p.record_memory_footprint(hw.find_local_memory(devices[r]),caches[r].outputs['kv'].size_bytes,'mla_kv')
    g.validate();p.validate(g)
    meta={'scope':'single MLA attention core; excludes upstream Q projection, new KV generation, gate/wo, FFN and all other layers',
          'context':context,'batch':batch,'tp':8,'dcp':dcp,
          'kv_bytes_by_rank':[k.outputs['kv'].size_bytes for k in caches],
          'a2a_payload_per_rank':196992 if dcp==8 else 0,
          'a2a_remote_per_rank':172368 if dcp==8 else 0,
          'q_allgather_remote_per_rank':96768 if dcp==8 else 0,
          'scalar_cost':'one fp32 FLOP per exp/log/div/compare; uncalibrated',
          'empty_shards':'zero partial / -inf LSE semantics, constant initialization cost; no numerical execution'}
    return CoreGraph(g,p,hw,start,finishes,ops,meta)
