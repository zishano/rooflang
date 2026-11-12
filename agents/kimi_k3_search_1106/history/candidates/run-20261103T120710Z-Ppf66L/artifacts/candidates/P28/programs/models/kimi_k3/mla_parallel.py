"""MLA cost graph for TP divisors of eight and nested DCP groups.

Each rank owns H/TP final heads. A C-rank DCP group scans H*C/TP heads,
position p belongs to local c=p%C; independent DCP groups replicate KV.
"""
from rooflang.language.graph import ComputeGraph
from rooflang.language.placement import Placement
from rooflang.language.tensor import Tensor
from rooflang.language.kernels.identity import Spawn
from rooflang.language.kernels.comm import AllGather, AllToAll
from rooflang.programs.presets.gb300 import GB300Cluster
from rooflang.programs.models.kimi_k3.dcp import CostOp, KeepAlive, CoreGraph


def _build_mla_parallel_reference(context, dcp, tp=8):
    if tp not in (1,2,4,8) or dcp not in (1,2,4,8) or tp%dcp or context<1:
        raise ValueError('requires TP dividing 8, DCP dividing TP, positive context')
    hw=GB300Cluster(nvl_scope=8,n_nodes=1)
    g=ComputeGraph();p=Placement(hw,g)
    devices=sorted((x for x in hw.nodes if getattr(x,'kind',None)=='gpu'),key=lambda x:x.name)
    ops={};h=96//tp

    def add(k,rank=None):
        g.add_kernel(k)
        if rank is not None:p.set_kernel_device(k,devices[rank])
        k.local_rank=rank
        ops.setdefault(getattr(k,'label',type(k).__name__),[]).append(k)
        return k

    def edge(src,port,dst,target):g.add_data_edge(src,dst,{port:target})

    def fan(src,port,r):
        t=src.outputs[port];k=Spawn(2)
        k.inputs={'x':Tensor(t.dtype,t.shape)}
        k.outputs={n:Tensor(t.dtype,t.shape) for n in ('a','b')}
        add(k,r);edge(src,port,k,'x');return k

    def place_ports(k,base):
        for c in range(dcp):
            mem=hw.find_local_memory(devices[base+c])
            for t in (k.inputs[f'i{c}'],k.outputs[f'o{c}']):p.set_tensor_memory(t,mem)

    caches=[];queries=[];absorbed=[]
    for r in range(tp):
        n=len(range(r%dcp,context,dcp))
        caches.append(add(CostOp('kv_preload',{'source':Tensor('fp8',(1,n,576))},
                                 {'kv':Tensor('fp8',(1,n,576))}),r))
        queries.append(add(CostOp('q_input',{'source':Tensor('bf16',(1,h,192))},
                                  {'q':Tensor('bf16',(1,h,192))}),r))
    start=add(CostOp('measurement_start',{},{}),0)
    for k in caches+queries:g.add_control_edge(k,start)
    cache_fans=[fan(k,'kv',r) for r,k in enumerate(caches)]
    for r in range(tp):
        k=add(CostOp('q_absorb',{'q':Tensor('bf16',(1,h,192))},
                    {'q':Tensor('bf16',(1,h,576))},{'fp8':2*h*128*512},
                    {'w':Tensor('fp8',(h,128,512),f'K0.kb.{r}'),
                     'scale':Tensor('ue8m0',(h*4,),f'K0.kb.scale.{r}')}),r)
        edge(queries[r],'q',k,'q');g.add_control_edge(start,k);absorbed.append(k)
    merged={};scans={};payload=dcp*h*513*4
    for base in range(0,tp,dcp):
        qsrc=[(absorbed[base+c],'q') for c in range(dcp)]
        if dcp>1:
            ag=AllGather(dcp*h*576*2,dcp)
            ag.inputs={f'i{c}':Tensor('bf16',(1,h,576)) for c in range(dcp)}
            ag.outputs={f'o{c}':Tensor('bf16',(1,dcp*h,576)) for c in range(dcp)}
            add(ag);place_ports(ag,base)
            for c in range(dcp):edge(absorbed[base+c],'q',ag,f'i{c}')
            qsrc=[(ag,f'o{c}') for c in range(dcp)]
        packs=[]
        for c in range(dcp):
            r=base+c;n=len(range(c,context,dcp));heads=h*dcp
            k=add(CostOp('local_attention',{'q':Tensor('bf16',(1,heads,576)),
                         'kv':Tensor('fp8',(1,n,576))},
                         {'partial':Tensor('fp32',(1,heads,512)),'lse':Tensor('fp32',(1,heads))},
                         {'fp8':2*heads*n*(576+512),'fp32':heads*(5*n+2)}),r)
            edge(*qsrc[c],k,'q');edge(cache_fans[r],'a',k,'kv');scans[r]=k;merged[r]=k
            if dcp>1:
                pack=add(CostOp('pack',{'partial':Tensor('fp32',(1,heads,512)),
                                      'lse':Tensor('fp32',(1,heads))},
                                {'packed':Tensor('fp32',(dcp,h*513))}),r)
                edge(k,'partial',pack,'partial');edge(k,'lse',pack,'lse');packs.append(pack)
        if dcp>1:
            a2a=AllToAll(payload,dcp)
            a2a.inputs={f'i{c}':Tensor('fp32',(dcp,h*513)) for c in range(dcp)}
            a2a.outputs={f'o{c}':Tensor('fp32',(dcp,h*513)) for c in range(dcp)}
            add(a2a);place_ports(a2a,base)
            for c in range(dcp):
                r=base+c;edge(packs[c],'packed',a2a,f'i{c}');recv=fan(a2a,f'o{c}',r)
                stats=add(CostOp('merge_stats',{'packed':Tensor('fp32',(dcp,h*513))},
                                 {'weights':Tensor('fp32',(dcp,h))},
                                 {'fp32':h*((dcp-1)*2+dcp*3)}),r)
                edge(recv,'a',stats,'packed')
                m=add(CostOp('merge_sum',{'packed':Tensor('fp32',(dcp,h*513)),
                                        'weights':Tensor('fp32',(dcp,h))},
                            {'partial':Tensor('fp32',(1,h,512))},{'fp32':h*512*(2*dcp-1)}),r)
                edge(recv,'b',m,'packed');edge(stats,'weights',m,'weights');merged[r]=m
    finishes=[]
    for r in range(tp):
        cast=add(CostOp('latent_cast',{'x':Tensor('fp32',(1,h,512))},
                        {'y':Tensor('bf16',(1,h,512))},{'fp32':h*512}),r)
        edge(merged[r],'partial',cast,'x')
        out=add(CostOp('value_project',{'x':Tensor('bf16',(1,h,512))},
                      {'y':Tensor('bf16',(1,h,128))},{'fp8':2*h*512*128},
                      {'w':Tensor('fp8',(h,512,128),f'K0.vb.{r}'),
                       'scale':Tensor('ue8m0',(h*4,),f'K0.vb.scale.{r}')}),r)
        edge(cast,'y',out,'x');finishes.append(out)
        hold=add(KeepAlive('resident_boundary',{'kv':Tensor('fp8',caches[r].outputs['kv'].shape),
                                              'out':Tensor('bf16',(1,h,128))},{}),r)
        edge(cache_fans[r],'b',hold,'kv');edge(out,'y',hold,'out')
        if dcp==1:
            hold.inputs['lse']=Tensor('fp32',(1,h));p.set_tensor_memory(hold.inputs['lse'],hw.find_local_memory(devices[r]))
            edge(scans[r],'lse',hold,'lse')
    g.validate();p.validate(g)
    return CoreGraph(g,p,hw,start,finishes,ops,{'tp':tp,'dcp':dcp,'batch':1,'context':context,
        'kv_bytes_by_rank':[k.outputs['kv'].size_bytes for k in caches],
        'a2a_payload_per_rank':payload if dcp>1 else 0,
        'a2a_remote_per_rank':payload*(dcp-1)//dcp if dcp>1 else 0})


def _build_mla_parallel_fused(context, dcp, tp=8):
    if tp not in (1,2,4,8) or dcp not in (1,2,4,8) or tp%dcp or context<1:
        raise ValueError('requires TP dividing 8, DCP dividing TP, positive context')
    hw=GB300Cluster(nvl_scope=8,n_nodes=1)
    g=ComputeGraph();p=Placement(hw,g)
    devices=sorted((x for x in hw.nodes if getattr(x,'kind',None)=='gpu'),key=lambda x:x.name)
    ops={};h=96//tp

    def add(k,rank=None):
        g.add_kernel(k)
        if rank is not None:p.set_kernel_device(k,devices[rank])
        k.local_rank=rank
        ops.setdefault(getattr(k,'label',type(k).__name__),[]).append(k)
        return k

    def edge(src,port,dst,target):g.add_data_edge(src,dst,{port:target})

    def fan(src,port,r):
        t=src.outputs[port];k=Spawn(2)
        k.inputs={'x':Tensor(t.dtype,t.shape)}
        k.outputs={n:Tensor(t.dtype,t.shape) for n in ('a','b')}
        add(k,r);edge(src,port,k,'x');return k

    def place_ports(k,base):
        for c in range(dcp):
            mem=hw.find_local_memory(devices[base+c])
            for t in (k.inputs[f'i{c}'],k.outputs[f'o{c}']):p.set_tensor_memory(t,mem)

    caches=[];queries=[];absorbed=[]
    for r in range(tp):
        n=len(range(r%dcp,context,dcp))
        caches.append(add(CostOp('kv_preload',{'source':Tensor('fp8',(1,n,576))},
                                 {'kv':Tensor('fp8',(1,n,576))}),r))
        queries.append(add(CostOp('q_input',{'source':Tensor('bf16',(1,h,192))},
                                  {'q':Tensor('bf16',(1,h,192))}),r))
    start=add(CostOp('measurement_start',{},{}),0)
    for k in caches+queries:g.add_control_edge(k,start)
    cache_fans=[fan(k,'kv',r) for r,k in enumerate(caches)]
    for r in range(tp):
        k=add(CostOp('q_absorb',{'q':Tensor('bf16',(1,h,192))},
                    {'q':Tensor('bf16',(1,h,576))},{'fp8':2*h*128*512},
                    {'w':Tensor('fp8',(h,128,512),f'K0.kb.{r}'),
                     'scale':Tensor('ue8m0',(h*4,),f'K0.kb.scale.{r}')}),r)
        edge(queries[r],'q',k,'q');g.add_control_edge(start,k);absorbed.append(k)
    merged={};scans={};payload=dcp*h*513*4
    for base in range(0,tp,dcp):
        qsrc=[(absorbed[base+c],'q') for c in range(dcp)]
        if dcp>1:
            ag=AllGather(dcp*h*576*2,dcp)
            ag.inputs={f'i{c}':Tensor('bf16',(1,h,576)) for c in range(dcp)}
            ag.outputs={f'o{c}':Tensor('bf16',(1,dcp*h,576)) for c in range(dcp)}
            add(ag);place_ports(ag,base)
            for c in range(dcp):edge(absorbed[base+c],'q',ag,f'i{c}')
            qsrc=[(ag,f'o{c}') for c in range(dcp)]
        packs=[]
        for c in range(dcp):
            r=base+c;n=len(range(c,context,dcp));heads=h*dcp
            if dcp>1:
                pack=add(CostOp('fused_local_attention_pack',
                                {'q':Tensor('bf16',(1,heads,576)),
                                 'kv':Tensor('fp8',(1,n,576))},
                                {'packed':Tensor('fp32',(dcp,h*513))},
                                {'fp8':2*heads*n*(576+512),
                                 'fp32':heads*(5*n+2)}),r)
                edge(*qsrc[c],pack,'q');edge(cache_fans[r],'a',pack,'kv')
                packs.append(pack)
            else:
                k=add(CostOp('local_attention',{'q':Tensor('bf16',(1,heads,576)),
                             'kv':Tensor('fp8',(1,n,576))},
                             {'partial':Tensor('fp32',(1,heads,512)),
                              'lse':Tensor('fp32',(1,heads))},
                             {'fp8':2*heads*n*(576+512),
                              'fp32':heads*(5*n+2)}),r)
                edge(*qsrc[c],k,'q');edge(cache_fans[r],'a',k,'kv')
                scans[r]=k;merged[r]=k
        if dcp>1:
            a2a=AllToAll(payload,dcp)
            a2a.inputs={f'i{c}':Tensor('fp32',(dcp,h*513)) for c in range(dcp)}
            a2a.outputs={f'o{c}':Tensor('fp32',(dcp,h*513)) for c in range(dcp)}
            add(a2a);place_ports(a2a,base)
            for c in range(dcp):
                r=base+c;edge(packs[c],'packed',a2a,f'i{c}')
                m=add(CostOp('fused_merge_stats_sum',
                            {'packed':Tensor('fp32',(dcp,h*513))},
                            {'partial':Tensor('fp32',(1,h,512))},
                            {'fp32':h*((dcp-1)*2+dcp*3)+h*512*(2*dcp-1)}),r)
                edge(a2a,f'o{c}',m,'packed');merged[r]=m
    finishes=[]
    for r in range(tp):
        cast=add(CostOp('latent_cast',{'x':Tensor('fp32',(1,h,512))},
                        {'y':Tensor('bf16',(1,h,512))},{'fp32':h*512}),r)
        edge(merged[r],'partial',cast,'x')
        out=add(CostOp('value_project',{'x':Tensor('bf16',(1,h,512))},
                      {'y':Tensor('bf16',(1,h,128))},{'fp8':2*h*512*128},
                      {'w':Tensor('fp8',(h,512,128),f'K0.vb.{r}'),
                       'scale':Tensor('ue8m0',(h*4,),f'K0.vb.scale.{r}')}),r)
        edge(cast,'y',out,'x');finishes.append(out)
        hold=add(KeepAlive('resident_boundary',{'kv':Tensor('fp8',caches[r].outputs['kv'].shape),
                                              'out':Tensor('bf16',(1,h,128))},{}),r)
        edge(cache_fans[r],'b',hold,'kv');edge(out,'y',hold,'out')
        if dcp==1:
            hold.inputs['lse']=Tensor('fp32',(1,h));p.set_tensor_memory(hold.inputs['lse'],hw.find_local_memory(devices[r]))
            edge(scans[r],'lse',hold,'lse')
    g.validate();p.validate(g)
    return CoreGraph(g,p,hw,start,finishes,ops,{'tp':tp,'dcp':dcp,'batch':1,'context':context,
        'kv_bytes_by_rank':[k.outputs['kv'].size_bytes for k in caches],
        'a2a_payload_per_rank':payload if dcp>1 else 0,
        'a2a_remote_per_rank':payload*(dcp-1)//dcp if dcp>1 else 0})


def build_mla_parallel(context, dcp, tp=8, *, fuse_local=False):
    """Default preserves the standalone reference API; hybrid opts into fusion."""
    builder = _build_mla_parallel_fused if fuse_local else _build_mla_parallel_reference
    return builder(context, dcp, tp)
