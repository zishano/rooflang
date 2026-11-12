"""Hybrid attention integration with PP stages and stage-local EP on eight GPUs."""
from dataclasses import dataclass
from fractions import Fraction
from rooflang.programs.models.kimi_k3.hybrid_optimizations.embedding_shard import embedding_column_split
from rooflang.language.optimization.split import column_split, row_split

import networkx as nx

from rooflang.language.tensor import Tensor
from rooflang.language.placement import Placement
from rooflang.language.kernels.comm import Broadcast, CommKernel, Scatter, Gather, Send
from rooflang.language.kernels.forward import ElementwiseOp
from rooflang.language.kernels.identity import Spawn
from rooflang.programs.models.kimi_k3 import model
from rooflang.programs.models.kimi_k3.config import D, H, Q_LORA, QK_HD, V_HD
from rooflang.programs.models.kimi_k3.dcp import build_mla_core, CostOp, KeepAlive
from rooflang.programs.models.kimi_k3.mla_parallel import build_mla_parallel
from rooflang.programs.models.kimi_k3.kda_tp import build_kda_tp, KdaOutputReduce
from rooflang.programs.models.kimi_k3.optimization import (
    _place_experts_and_routes, _set_expert_weight_read_fraction,
    _place_comm_tensor_memories,
)


@dataclass(frozen=True)
class HybridConfig:
    batch: int = 1
    context: int = 8192
    dcp: int = 1
    dpa: int = 1
    tp: int = 8
    ep: int = 8
    pp: int = 1
    pp_partition: tuple[int, ...] | None = None
    expert_tp: bool = False
    projection_tp: bool = False

    def validate(self):
        if type(self.expert_tp) is not bool or type(self.projection_tp) is not bool:
            raise ValueError("expert_tp and projection_tp must explicitly be bools")
        if type(self.batch) is not int or self.batch<1 or not isinstance(self.context,int) or self.context<1:
            raise ValueError('requires positive integer batch and context')
        if (self.tp not in (1,2,4,8) or self.dcp not in (1,2,4,8)
                or self.pp not in (1,2,4,8) or self.ep*self.pp!=8):
            raise ValueError('requires PP*EP=8 and TP/DCP divisors of stage size')
        if self.dpa*self.tp!=self.ep or self.tp%self.dcp or H%self.tp or self.batch%self.dpa:
            raise ValueError('invalid hybrid layout')
        if self.pp_partition is not None and (len(self.pp_partition)!=self.pp or any(n<1 for n in self.pp_partition)):
            raise ValueError('invalid PP layer partition')


class BatchedOutputReduce(KdaOutputReduce):
    @property
    def flops(self):
        return self.batch_factor * super().flops


def expand_batch(core, batch, layer_id):
    """Adapt a fresh B1 cost graph, never mutate frozen builders or weights.

    Packed MLA [destination, head*(latent+LSE)] becomes
    [destination, batch*head*(latent+LSE)]; source dimension retained on receive.
    """
    tensors=set()
    for k in core.graph.kernels:
        k.layer_id=layer_id
        tensors.update(k.inputs.values());tensors.update(k.outputs.values())
        for t in k.weights.values():
            t.weight_id=f'L{layer_id}.{t.weight_id}'
        if isinstance(k,KdaOutputReduce):
            k.__class__=BatchedOutputReduce
            k.batch_factor=batch
        for attr in ('B','M'):
            if hasattr(k,attr):setattr(k,attr,getattr(k,attr)*batch)
        if isinstance(k,CostOp):k.work={d:f*batch for d,f in k.work.items()}
        if isinstance(k,CommKernel):k.total_bytes*=batch
    c=core.metadata.get('dcp',1);h=96//core.metadata['tp']
    for t in tensors:
        shape=t.shape
        grouped=c>1 and shape in ((c,h*513),(c,h))
        t.shape=(shape[0],shape[1]*batch) if grouped else (shape[0]*batch,*shape[1:])
    return core


def optimize_model_hybrid_decode(g,layers,hw,emb,read_input,cache_reads,output_head,*,config):
    config.validate()
    if emb.outputs['y'].shape[0]!=config.batch:
        raise ValueError('declared batch does not match hybrid config')
    if emb.outputs['y'].shape[1] != 1:
        raise ValueError('hybrid requires a one-token decode graph')
    for layer in layers:
        if not layer.is_kda and layer.sa.S_kv != config.context:
            raise ValueError('declared context does not match hybrid config')
    B=config.batch
    A,T,C=config.dpa,config.tp,config.dcp
    b=B//A;h=H//T
    devices=sorted((n for n in hw.nodes if getattr(n,'kind',None)=='gpu'),key=lambda n:n.name)
    if len(devices)!=8:raise ValueError('requires exactly eight GPU devices')
    all_devices=devices
    partition=config.pp_partition or tuple(len(layers)//config.pp+(i<len(layers)%config.pp) for i in range(config.pp))
    if sum(partition)!=len(layers) or any(n<1 for n in partition):raise ValueError('partition must cover all layers')
    layer_stages=[s for s,n in enumerate(partition) for _ in range(n)]
    offset=0
    memories={n.name:n for n in hw.nodes if getattr(n,'kind',None) in ('hbm','ssd','dram')}
    ssd=next(n for n in hw.nodes if getattr(n,'kind',None)=='ssd')
    dram=next(n for n in hw.nodes if getattr(n,'kind',None)=='dram')
    placement=Placement(hw,g)
    desired={}
    explicit={}
    imported=[];holds=[];preloads=[];layer_records=[]
    sampling=output_head[-1]
    embedding_copies = [emb]
    logits_sources = [
        edge.src for edge in g._in_edges(sampling)
        if "logits" in edge.mapping.values()
    ]
    if len(logits_sources) != 1 or not hasattr(logits_sources[0], "N"):
        raise ValueError("hybrid requires one sharded-capable logits producer")
    logits = logits_sources[0]
    logits_copies = [logits]
    # Edge column distribution is enabled for the single-stage layout.
    # PP boundaries retain the original full edge operators and placement.
    if T > 1 and (config.pp == 1 or config.projection_tp):
        emb_prev, embedding_copies, emb_next = g.split_kernel(embedding_column_split, emb, T)
        for comm in (*emb_prev.values(), *emb_next.values()):
            comm.layer_id = 0
        for rank, copy in enumerate(embedding_copies):
            desired[copy] = rank
        logit_prev, logits_copies, logit_next = g.split_kernel(column_split, logits, T)
        for comm in (*logit_prev.values(), *logit_next.values()):
            comm.layer_id = len(layers)-1
        last_stage_offset = (config.pp - 1) * config.ep
        for rank, copy in enumerate(logits_copies):
            desired[copy] = last_stage_offset + rank
    old_barriers={l.kv_persist_barrier for l in layers}
    for k in old_barriers:
        if k in g.kernels:g.remove_kernel(k)

    def add(k,rank=0,layer_id=None):
        g.add_kernel(k);desired[k]=offset+rank;k.layer_id=layer_id
        return k

    def connect(src,port,dst,target):g.add_data_edge(src,dst,{port:target})

    def import_core(core,group):
        for k in core.graph.kernels:
            g.add_kernel(k);imported.append(k)
            try:
                dev=core.placement.get_kernel_device(k).device
                desired[k]=offset+group*T+int(dev.name.rsplit('-',1)[1])
            except KeyError:pass
            for t in (*k.inputs.values(),*k.outputs.values(),*k.weights.values()):
                m=core.placement.get_tensor_memory(t)
                if m is not None:
                    old_index=int(m.name.rsplit('-',1)[1])
                    explicit[t]=hw.find_local_memory(devices[group*T+old_index])
            for t in k.weights.values():t.weight_id=f'A{group}.{t.weight_id}'
            k.attention_group=group
        for a,b,data in core.graph._dag.edges(data=True):
            if data['mapping']:g.add_data_edge(a,b,data['mapping'])
            else:g.add_control_edge(a,b)

    def broadcast(src,port,layer_id,group):
        t=src.outputs[port]
        k=add(Broadcast(t.size_bytes,T),layer_id=layer_id)
        k.inputs={'x':Tensor(t.dtype,t.shape)}
        k.outputs={f'o{r}':Tensor(t.dtype,t.shape) for r in range(T)}
        explicit[k.inputs['x']]=hw.find_local_memory(devices[group*T])
        for r in range(T):explicit[k.outputs[f'o{r}']]=hw.find_local_memory(devices[group*T+r])
        connect(src,port,k,'x');return k

    def split_requests(src,port,lid):
        if A==1:return [(src,port)]
        t=src.outputs[port]
        k=add(Scatter(t.size_bytes,A,dim=0),layer_id=lid)
        k.label='request_scatter'
        k.inputs={'x':Tensor(t.dtype,t.shape)}
        k.outputs={f'o{a}':Tensor(t.dtype,(b,*t.shape[1:])) for a in range(A)}
        explicit[k.inputs['x']]=hw.find_local_memory(devices[0])
        for a in range(A):explicit[k.outputs[f'o{a}']]=hw.find_local_memory(devices[a*T])
        connect(src,port,k,'x');return [(k,f'o{a}') for a in range(A)]

    def join_requests(results,lid):
        if A==1:return results[0]
        k=add(Gather(B*D*2,A,dim=0),layer_id=lid);k.label='request_gather'
        k.inputs={f'i{a}':Tensor('bf16',(b,1,D)) for a in range(A)}
        k.outputs={'y':Tensor('bf16',(B,1,D))}
        explicit[k.outputs['y']]=hw.find_local_memory(devices[0])
        for a,src in enumerate(results):
            explicit[k.inputs[f'i{a}']]=hw.find_local_memory(devices[a*T])
            connect(src,'y',k,f'i{a}')
        return k

    for lid,layer in enumerate(layers):
        offset=layer_stages[lid]*config.ep
        devices=all_devices[offset:offset+config.ep]
        for value in vars(layer).values():
            for k in (value if isinstance(value,list) else [value]):
                if hasattr(k,'inputs'):
                    k.layer_id=lid;desired[k]=offset
        outgoing=list(g._out_edges(layer.wo))
        if layer.is_kda:
            # Walk backwards only within the attention region, stopping at norm.
            region=set();stack=[layer.wo,layer.state_store]
            while stack:
                k=stack.pop()
                if k is layer.attn_norm or k in region:continue
                region.add(k);stack.extend(e.src for e in g._in_edges(k))
            expected_weights=sum(k.weight_bytes for k in region)
            for k in region:g.remove_kernel(k)
            xs=split_requests(layer.attn_norm,'y',lid)
            actual_weights=0;results=[]
            for a in range(A):
                core=expand_batch(build_kda_tp(tp=T,steps=1),b,lid)
                remove=core.operations['hidden_input']+core.operations['measurement_start']+core.operations['step_start']
                for k in remove:core.graph.remove_kernel(k)
                import_core(core,a)
                boundary=core.operations['input_dependency'][0]
                connect(*xs[a],boundary,'x')
                results.append(core.outputs[0])
                g.remove_kernel(core.ready[0])
                holds.extend(core.operations['state_lifetime'])
                preloads.extend(core.operations['state_preload'])
                actual_weights+=sum(k.weight_bytes for k in core.graph.kernels)
            result=join_requests(results,lid)
        else:
            region={layer.sa,layer.wq_b,layer.output_gate,layer.attn_gate,layer.wo}
            stack=[layer.kv_cache_fan]
            while stack:
                k=stack.pop()
                if k in region:continue
                region.add(k);stack.extend(e.src for e in g._in_edges(k))
            expected_weights=sum(k.weight_bytes for k in region)
            gate_edge=next(e for e in g._in_edges(layer.output_gate) if e.mapping)
            gate_port=next(iter(gate_edge.mapping))
            for k in region:g.remove_kernel(k)
            qs=split_requests(layer.q_norm,'y',lid)
            gs=split_requests(gate_edge.src,gate_port,lid)
            actual_weights=0;results=[]
            for a in range(A):
                core=expand_batch(build_mla_parallel(config.context,C,T,fuse_local=True),b,lid)
                for k in core.operations['q_input']+core.operations['measurement_start']:
                    core.graph.remove_kernel(k)
                import_core(core,a)
                qb=broadcast(*qs[a],lid,a) if T>1 else None
                gb=broadcast(*gs[a],lid,a) if T>1 else None
                partials=[];new_weights=0
                for r in range(T):
                    rank=a*T+r
                    def gemm(name,N,K):
                        k=model._make_gemm(b,1,N,K,'fp8')
                        model._tag_weights(k,lid,f'hybrid_{name}_{rank}')
                        add(k,rank,lid);return k
                    q=gemm('wq_b',h*QK_HD,Q_LORA)
                    connect(qb,f'o{r}',q,'x') if T>1 else connect(*qs[a],q,'x')
                    gate=gemm('output_gate',h*V_HD,D)
                    connect(gb,f'o{r}',gate,'x') if T>1 else connect(*gs[a],gate,'x')
                    mul=ElementwiseOp(b,h*V_HD,'bf16',op='sigmoid_mul')
                    mul.inputs={p:Tensor('bf16',(b,1,h*V_HD)) for p in ('a','b')}
                    mul.outputs={'y':Tensor('bf16',(b,1,h*V_HD))};add(mul,rank,lid)
                    out=core.operations['value_project'][r];old=core.operations['resident_boundary'][r]
                    g._remove_data_mapping(out,old,'y');del old.inputs['out'];g.add_control_edge(out,old)
                    reshape=add(CostOp('mla_output_view_copy',{'x':Tensor('bf16',(b,h,128))},
                                       {'y':Tensor('bf16',(b,1,h*128))}),rank,lid)
                    connect(out,'y',reshape,'x');connect(reshape,'y',mul,'a');connect(gate,'y',mul,'b')
                    wo=gemm('wo',D,h*128);connect(mul,'y',wo,'x');partials.append(wo)
                    new_weights+=q.weight_bytes+gate.weight_bytes+wo.weight_bytes
                    qshape=add(CostOp('mla_query_view_copy',{'x':Tensor('bf16',(b,1,h*192))},
                                      {'y':Tensor('bf16',(b,h,192))}),rank,lid)
                    connect(q,'y',qshape,'x');connect(qshape,'y',core.operations['q_absorb'][r],'q')
                result=partials[0]
                if T>1:
                    result=BatchedOutputReduce(b*D*2,T);result.batch_factor=b
                    result.inputs={f'i{r}':Tensor('bf16',(b,1,D)) for r in range(T)}
                    result.outputs={'y':Tensor('bf16',(b,1,D))};add(result,layer_id=lid)
                    for r,wo in enumerate(partials):
                        explicit[result.inputs[f'i{r}']]=hw.find_local_memory(devices[a*T+r])
                        connect(wo,'y',result,f'i{r}')
                    explicit[result.outputs['y']]=hw.find_local_memory(devices[a*T])
                results.append(result)
                holds.extend(core.operations['resident_boundary']);preloads.extend(core.operations['kv_preload'])
                actual_weights+=sum(k.weight_bytes for k in core.graph.kernels)+new_weights
            result=join_requests(results,lid)
            # Preserve original new-KV generation and its sink as snapshot-only work.
            holds.append(layer.kv_sink)
        if expected_weights*A!=actual_weights:
            raise ValueError(f'layer {lid} weight ledger mismatch: {expected_weights} != {actual_weights}')
        for e in outgoing:
            g.add_data_edge(result,e.dst,e.mapping)
        layer_records.append({'layer':lid,'type':'KDA' if layer.is_kda else 'MLA',
                              'replaced_weight_bytes':expected_weights,'integrated_weight_bytes':actual_weights,
                              'attention_dp_replicas':A,'pp_stage':layer_stages[lid]})

    state_ready=add(KeepAlive('full_state_ready',{},{}))
    g.add_control_edge(sampling,state_ready)
    for hold in holds:
        g.add_control_edge(sampling,hold);g.add_control_edge(hold,state_ready)
    for k in preloads:g.add_control_edge(k,read_input)
    _set_expert_weight_read_fraction(layers,B,1,config.ep)
    for lid,layer in enumerate(layers):
        # B trial: preserve original full routed norm, split only the following
        # linear contraction rows. All partial hidden outputs are fully reduced
        # before the unchanged MoE/residual joins. EP1 keeps parent fusion.
        if config.ep > 1 and config.projection_tp and layer.routed_up is not None:
            up=layer.routed_up
            if up.K % config.ep:
                raise ValueError('routed-up contraction rows not divisible by EP')
            def routed_up_rows(kernel,degree):
                before,parts,after=row_split(kernel,degree)
                old=after['y']
                full=BatchedOutputReduce(old.total_bytes,degree)
                full.batch_factor=B;full.inputs=old.inputs;full.outputs=old.outputs
                after['y']=full
                for part in parts:part.weight_read_fraction=kernel.weight_read_fraction
                return before,parts,after
            incoming_controls=[e.src for e in g._in_edges(up) if not e.mapping]
            outgoing_controls=[e.dst for e in g._out_edges(up) if not e.mapping]
            prev,parts,nxt=g.split_kernel(routed_up_rows,up,config.ep)
            scatter,reduce=prev['x'],nxt['y']
            for predecessor in incoming_controls:g.add_control_edge(predecessor,scatter)
            for successor in outgoing_controls:g.add_control_edge(reduce,successor)
            stage=layer_stages[lid]*config.ep
            scatter.layer_id=reduce.layer_id=lid
            for rank,part in enumerate(parts):
                part.layer_id=lid;desired[part]=stage+rank
                memory=hw.find_local_memory(all_devices[stage+rank])
                explicit[scatter.outputs[f'o{rank}']]=memory
                explicit[reduce.inputs[f'i{rank}']]=memory
            source=next(e.src for e in g._in_edges(scatter) if e.mapping)
            consumer=next(e.dst for e in g._out_edges(reduce) if e.mapping)
            explicit[scatter.inputs['x']]=hw.find_local_memory(all_devices[desired[source]])
            explicit[reduce.outputs['y']]=hw.find_local_memory(all_devices[desired[consumer]])
            layer.routed_up=reduce
            continue
        # Keep the routed branch on its existing leader, but consume the
        # normalized combine tile directly in the sole routed-up projection.
        # This retains normalization/GEMM work and routed-up weights while
        # avoiding a ROUTED_D-wide intermediate HBM round trip.
        if layer.routed_norm is not None and layer.routed_up is not None:
            norm=layer.routed_norm
            up=layer.routed_up
            incoming=list(g._in_edges(norm))
            join=layer.moe_add
            shared_edge=next(edge for edge in g._in_edges(join)
                             if edge.src is not up and edge.mapping)
            final=layer.ffn_add
            residual_edge=next(edge for edge in g._in_edges(final)
                               if edge.src is not join and edge.mapping)
            outgoing=list(g._dag.out_edges(final,data=True))
            work={}
            for op in (norm,up,join,final):
                op_work=op.flops_by_dtype or {getattr(op,'w_dtype','bf16'):op.flops}
                for dtype,flops in op_work.items():
                    work[dtype]=work.get(dtype,0)+flops
            weights={f'routed_norm_{name}':tensor for name,tensor in norm.weights.items()}
            weights.update({f'routed_up_{name}':tensor for name,tensor in up.weights.items()})
            residual_port=next(iter(residual_edge.mapping))
            fused=CostOp('fused_routed_norm_up_moe_ffn_join',
                         {'x':Tensor(norm.inputs['x'].dtype,norm.inputs['x'].shape),
                          'shared':Tensor(shared_edge.src.outputs[next(iter(shared_edge.mapping))].dtype,
                                          shared_edge.src.outputs[next(iter(shared_edge.mapping))].shape),
                          'residual':Tensor(residual_edge.src.outputs[residual_port].dtype,
                                            residual_edge.src.outputs[residual_port].shape)},
                         {'y':Tensor(final.outputs['y'].dtype,final.outputs['y'].shape)},
                         work,weights)
            fused.layer_id=lid
            g.add_kernel(fused)
            desired[fused]=desired[norm]
            for edge in incoming:
                g.add_data_edge(edge.src,fused,edge.mapping)
            g.add_data_edge(shared_edge.src,fused,
                            {next(iter(shared_edge.mapping)):'shared'})
            g.add_data_edge(residual_edge.src,fused,{residual_port:'residual'})
            for _,consumer,data in outgoing:
                if data['mapping']:
                    g.add_data_edge(fused,consumer,data['mapping'])
                else:
                    g.add_control_edge(fused,consumer)
            g.remove_kernel(norm);g.remove_kernel(up);g.remove_kernel(join);g.remove_kernel(final)
            layer.routed_norm=fused;layer.routed_up=fused;layer.moe_add=fused;layer.ffn_add=fused
    # B architecture: all stage ranks hold paired expert-intermediate columns
    # and matching down rows for every expert. Local weighted sums commute
    # with the final full hidden Reduce; nonlinear gates stay within each
    # paired intermediate slice. Routing is recomputed and charged per rank.
    if config.ep > 1 and config.expert_tp:
        for lid,layer in enumerate(layers):
            if not layer.experts:
                continue
            dispatch,combine=layer.dispatch,layer.combine
            old_experts=list(layer.experts)
            involved=[dispatch,combine,*old_experts]
            if any(not e.mapping for op in involved for e in (*g._in_edges(op),*g._out_edges(op))):
                raise ValueError('expert TP requires review of external controls')
            allowed=set(involved)
            for op in old_experts:
                if any(e.src not in allowed for e in g._in_edges(op)) or any(e.dst not in allowed for e in g._out_edges(op)):
                    raise ValueError('expert has an unhandled external consumer/producer')
            stage=layer_stages[lid]*config.ep
            group=all_devices[stage:stage+config.ep]
            before={}
            for name,tensor in dispatch.inputs.items():
                broad=Broadcast(tensor.size_bytes,config.ep)
                broad.inputs={'x':Tensor(tensor.dtype,tensor.shape)}
                broad.outputs={f'o{rank}':Tensor(tensor.dtype,tensor.shape) for rank in range(config.ep)}
                broad.layer_id=lid;g.add_kernel(broad);desired[broad]=stage
                edges=[e for e in g._in_edges(dispatch) if name in e.mapping.values()]
                if len(edges)!=1:raise ValueError('ambiguous dispatch input version')
                edge=edges[0];port=next(p for p,n in edge.mapping.items() if n==name)
                connect(edge.src,port,broad,'x')
                explicit[broad.inputs['x']]=hw.find_local_memory(all_devices[desired[edge.src]])
                for rank in range(config.ep):explicit[broad.outputs[f'o{rank}']]=hw.find_local_memory(group[rank])
                before[name]=broad
            rank_dispatch=[];rank_combine=[];partials=[]
            rank_pairs=[[] for _ in range(config.ep)]
            output=combine.outputs['y']
            for rank in range(config.ep):
                local_dispatch=type(dispatch)(dispatch.M,dispatch.D,dispatch.N_experts,
                    dispatch.topk,dispatch.a_dtype,scoring_func=dispatch.scoring_func)
                local_dispatch.inputs={name:Tensor(t.dtype,t.shape) for name,t in dispatch.inputs.items()}
                local_dispatch.outputs={name:Tensor(t.dtype,t.shape) for name,t in dispatch.outputs.items()}
                local_combine=type(combine)(combine.M,combine.D,combine.N_experts,combine.topk,combine.a_dtype)
                local_combine.inputs={name:Tensor(t.dtype,t.shape) for name,t in combine.inputs.items()}
                local_combine.outputs={'y':Tensor(output.dtype,output.shape)}
                for op in (local_dispatch,local_combine):
                    op.layer_id=lid;g.add_kernel(op);desired[op]=stage+rank
                for name,broad in before.items():connect(broad,f'o{rank}',local_dispatch,name)
                rank_dispatch.append(local_dispatch);rank_combine.append(local_combine)
            for expert_id,(up,down) in enumerate(zip(old_experts[::2],old_experts[1::2])):
                width=up.outputs['y'].shape[-1]
                if up.N!=2*width or down.K!=width or width%(32*config.ep):
                    raise ValueError('FP4 expert paired columns/K32 blocks not aligned')
                if up.weight_read_fraction!=down.weight_read_fraction:
                    raise ValueError('expert-pair read fractions differ')
                _,ups,_=column_split(up,config.ep)
                _,downs,_=row_split(down,config.ep)
                work={}
                for op in (up,down):
                    for dtype,value in (op.flops_by_dtype or {op.w_dtype:op.flops}).items():
                        work[dtype]=work.get(dtype,0)+value/config.ep
                for rank,(up_part,down_part) in enumerate(zip(ups,downs)):
                    start,stop=rank*(width//config.ep),(rank+1)*(width//config.ep)
                    up_part.weights['w'].weight_id=(up.weights['w'].weight_id,'paired_gate_up_columns',(start,stop),(width+start,width+stop))
                    if 's' in up_part.weights:
                        up_part.weights['s'].weight_id=(up.weights['s'].weight_id,'fp4_output_columns_K32_blocks',(start,stop),(width+start,width+stop),(0,up.K//32))
                    down_part.weights['w'].weight_id=(down.weights['w'].weight_id,'contracting_rows',(start,stop))
                    if 's' in down_part.weights:
                        down_part.weights['s'].weight_id=(down.weights['s'].weight_id,'fp4_all_output_columns_K32_blocks',(0,down.N),(start//32,stop//32))
                    weights={f'up_{name}':t for name,t in up_part.weights.items()}
                    weights.update({f'down_{name}':t for name,t in down_part.weights.items()})
                    part=CostOp('fused_tp_expert_up_down',
                        {'x':Tensor(up.inputs['x'].dtype,up.inputs['x'].shape)},
                        {'y':Tensor(down.outputs['y'].dtype,down.outputs['y'].shape)},dict(work),weights)
                    part.weight_read_fraction=up.weight_read_fraction
                    part.layer_id=lid;part.expert_id=expert_id;part.expert_shard_rank=rank
                    # Draft A implementation: preserve every expert port, slice,
                    # and materialized dispatch/partial-output tensor. No common
                    # input, weight-read or accumulator cache credit is taken.
                    rank_pairs[rank].append(part)
            for rank,pairs in enumerate(rank_pairs):
                fractions={part.weight_read_fraction for part in pairs}
                if len(fractions)!=1:
                    raise ValueError('grouped expert launch needs equal declared read fractions')
                grouped_work={}
                for part in pairs:
                    for dtype,value in part.flops_by_dtype.items():
                        grouped_work[dtype]=grouped_work.get(dtype,Fraction(0))+Fraction(value)
                grouped=CostOp('grouped_tp_expert_pairs',
                    {f'x{part.expert_id}':part.inputs['x'] for part in pairs},
                    {f'y{part.expert_id}':part.outputs['y'] for part in pairs},
                    grouped_work,
                    {f'e{part.expert_id}_{name}':tensor for part in pairs for name,tensor in part.weights.items()})
                grouped.weight_read_fraction=next(iter(fractions))
                grouped.layer_id=lid;grouped.expert_shard_rank=rank
                grouped.expert_ids=tuple(part.expert_id for part in pairs)
                g.add_kernel(grouped);desired[grouped]=stage+rank;partials.append(grouped)
                g.add_data_edge(rank_dispatch[rank],grouped,
                    {f'o{eid}':f'x{eid}' for eid in grouped.expert_ids})
                g.add_data_edge(grouped,rank_combine[rank],
                    {f'y{eid}':f'i{eid}' for eid in grouped.expert_ids})
            class ExpertPartialReduce(BatchedOutputReduce):
                @property
                def flops(self):return self.batch_factor*(self.world-1)*self.output_width
            reduce=ExpertPartialReduce(output.size_bytes,config.ep)
            reduce.batch_factor=B;reduce.output_width=output.shape[-1]
            reduce.inputs={f'i{rank}':Tensor(output.dtype,output.shape) for rank in range(config.ep)}
            reduce.outputs={'y':Tensor(output.dtype,output.shape)}
            reduce.layer_id=lid;g.add_kernel(reduce);desired[reduce]=stage
            for rank,local_combine in enumerate(rank_combine):
                connect(local_combine,'y',reduce,f'i{rank}')
                explicit[reduce.inputs[f'i{rank}']]=hw.find_local_memory(group[rank])
            outgoing=list(g._out_edges(combine))
            for edge in outgoing:g.add_data_edge(reduce,edge.dst,edge.mapping)
            explicit[reduce.outputs['y']]=hw.find_local_memory(all_devices[desired[outgoing[0].dst]])
            for op in involved:g.remove_kernel(op);desired.pop(op,None)
            layer.experts=[];layer.expert_tp_parts=partials
            layer.dispatch=before['x'];layer.combine=reduce
    for lid,layer in enumerate(layers):
        fused_experts=[]
        for expert_id in range(len(layer.experts)//2):
            up=layer.experts[2*expert_id]
            down=layer.experts[2*expert_id+1]
            incoming=list(g._in_edges(up))
            outgoing=list(g._dag.out_edges(down,data=True))
            work={}
            for op in (up,down):
                op_work=op.flops_by_dtype or {op.w_dtype:op.flops}
                for dtype,flops in op_work.items():
                    work[dtype]=work.get(dtype,0)+flops
            weights={f'up_{name}':tensor for name,tensor in up.weights.items()}
            weights.update({f'down_{name}':tensor for name,tensor in down.weights.items()})
            fused=CostOp('fused_routed_expert_up_down',
                         {'x':Tensor(up.inputs['x'].dtype,up.inputs['x'].shape)},
                         {'y':Tensor(down.outputs['y'].dtype,down.outputs['y'].shape)},
                         work,weights)
            fused.layer_id=lid
            fused.expert_id=expert_id
            fused.weight_read_fraction=up.weight_read_fraction
            g.add_kernel(fused)
            for edge in incoming:
                g.add_data_edge(edge.src,fused,edge.mapping)
            for _,consumer,data in outgoing:
                if data['mapping']:
                    g.add_data_edge(fused,consumer,data['mapping'])
                else:
                    g.add_control_edge(fused,consumer)
            g.remove_kernel(up);g.remove_kernel(down)
            # The placement helper consumes pairs to recover one owner per
            # expert; both entries deliberately name the same composite.
            fused_experts.extend((fused,fused))
        layer.experts=fused_experts
    # EXP-001: unchanged logical shards; default placement charges remote inputs.
    for lid,layer in enumerate(layers):
        if (layer.experts or getattr(layer,'expert_tp_parts',None)) and config.ep > 1:
            for op in (layer.sw_up, layer.sw_down):
                desired[op]=layer_stages[lid]*config.ep+(1+lid%(config.ep-1) if A==1 and config.ep>=4 else config.ep-1)
            desired[layer.routed_down]=layer_stages[lid]*config.ep+(1+(lid-1)%(config.ep-1) if A==1 and config.ep>=4 else config.ep-2)
    # B trial: paired gated-up columns and matching down contraction rows.
    # Gate/up global intervals are paired, not one contiguous 2*N interval.
    if config.ep > 1:
        for lid,layer in enumerate(layers):
            if layer.sw_up is None or layer.sw_down is None:
                continue
            up,down=layer.sw_up,layer.sw_down
            width=up.outputs['y'].shape[-1]
            if up.N != 2*width or down.K != width or width % (128*config.ep):
                raise ValueError('shared FFN requires paired gate/up and aligned scale blocks')
            # This transform only contracts the original private two-op chain.
            edges=g._out_edges(up)
            if len(edges)!=1 or edges[0].dst is not down or not edges[0].mapping:
                raise ValueError('shared-up has an unhandled external consumer')
            controls=[e for k in (up,down) for e in (*g._in_edges(k),*g._out_edges(k)) if not e.mapping]
            if controls:
                raise ValueError('shared FFN has unhandled external control edges')
            def paired_up(kernel,degree):
                before,parts,after=column_split(kernel,degree)
                shard=width//degree
                for rank,part in enumerate(parts):
                    start,stop=rank*shard,(rank+1)*shard
                    part.weights['w'].weight_id=(kernel.weights['w'].weight_id,
                          'paired_gate_up_columns',(start,stop),(width+start,width+stop))
                    if 's' in part.weights:
                        part.weights['s'].weight_id=(kernel.weights['s'].weight_id,
                          'paired_gate_up_column_blocks',(start//128,stop//128),
                          ((width+start)//128,(width+stop)//128))
                    part.weight_read_fraction=kernel.weight_read_fraction
                return before,parts,after
            def matching_down(kernel,degree):
                before,parts,after=row_split(kernel,degree)
                old_reduce=after['y']
                full_reduce=BatchedOutputReduce(old_reduce.total_bytes,degree)
                full_reduce.batch_factor=B
                full_reduce.inputs=old_reduce.inputs;full_reduce.outputs=old_reduce.outputs
                after['y']=full_reduce
                for part in parts:part.weight_read_fraction=kernel.weight_read_fraction
                return before,parts,after
            up_prev,up_parts,up_next=g.split_kernel(paired_up,up,config.ep)
            down_prev,down_parts,down_next=g.split_kernel(matching_down,down,config.ep)
            # Identical global intermediate indices and version at both ends:
            # directly retain each local gated slice, no Gather/Scatter needed.
            g.remove_kernel(up_next['y']);g.remove_kernel(down_prev['x'])
            for first,second in zip(up_parts,down_parts):
                connect(first,'y',second,'x')
            stage=layer_stages[lid]*config.ep
            broad=up_prev['x'];reduce=down_next['y']
            broad.layer_id=reduce.layer_id=lid
            for rank,(first,second) in enumerate(zip(up_parts,down_parts)):
                first.layer_id=second.layer_id=lid
                desired[first]=desired[second]=stage+rank
                memory=hw.find_local_memory(all_devices[stage+rank])
                explicit[broad.outputs[f'o{rank}']]=memory
                explicit[reduce.inputs[f'i{rank}']]=memory
            source=next(e.src for e in g._in_edges(broad) if e.mapping)
            consumer=next(e.dst for e in g._out_edges(reduce) if e.mapping)
            explicit[broad.inputs['x']]=hw.find_local_memory(all_devices[desired[source]])
            explicit[reduce.outputs['y']]=hw.find_local_memory(all_devices[desired[consumer]])
            layer.sw_up=up_parts;layer.sw_down=down_parts
            layer.shared_tp_broadcast=broad;layer.shared_tp_reduce=reduce
    # EXP-009 B trial: real output-column slices of the remaining routed-down.
    # Full Gather restores ROUTED_D before all original fanout/norm/routing users.
    if config.ep > 1:
        for lid,layer in enumerate(layers):
            down=layer.routed_down
            if down is None:
                continue
            if down.N % config.ep:
                raise ValueError('routed-down output columns not divisible by EP')
            incoming_controls=[edge.src for edge in g._in_edges(down) if not edge.mapping]
            outgoing_controls=[edge.dst for edge in g._out_edges(down) if not edge.mapping]
            prev,copies,nxt=g.split_kernel(column_split,down,config.ep)
            for predecessor in incoming_controls:
                g.add_control_edge(predecessor,prev['x'])
            for successor in outgoing_controls:
                g.add_control_edge(nxt['y'],successor)
            stage=layer_stages[lid]*config.ep
            for rank,copy in enumerate(copies):
                copy.layer_id=lid
                copy.weight_read_fraction=down.weight_read_fraction
                desired[copy]=stage+rank
            broadcast=prev['x'];gather=nxt['y']
            broadcast.layer_id=gather.layer_id=lid
            for rank in range(config.ep):
                memory=hw.find_local_memory(all_devices[stage+rank])
                explicit[broadcast.outputs[f'o{rank}']]=memory
                explicit[gather.inputs[f'i{rank}']]=memory
            source=next(e.src for e in g._in_edges(broadcast) if e.mapping)
            consumer=next(e.dst for e in g._out_edges(gather) if e.mapping)
            explicit[broadcast.inputs['x']]=hw.find_local_memory(all_devices[desired[source]])
            explicit[gather.outputs['y']]=hw.find_local_memory(all_devices[desired[consumer]])
            shared_broadcast=layer.shared_tp_broadcast
            shared_input=next(e for e in g._in_edges(shared_broadcast) if e.mapping)
            routed_input=next(e for e in g._in_edges(broadcast) if e.mapping)
            alias_source=shared_input.src
            if alias_source is not routed_input.src or not isinstance(alias_source,Spawn):
                raise ValueError('broadcast reuse requires exact common Spawn data version')
            shared_port=next(iter(shared_input.mapping))
            routed_port=next(iter(routed_input.mapping))
            if shared_port==routed_port:
                raise ValueError('expected distinct original alias outputs')
            lhs,rhs=alias_source.outputs[shared_port],alias_source.outputs[routed_port]
            if lhs.dtype!=rhs.dtype or lhs.shape!=rhs.shape:
                raise ValueError('broadcast alias shape/dtype mismatch')
            if any(not e.mapping for e in (*g._in_edges(broadcast),*g._out_edges(broadcast))):
                raise ValueError('unhandled broadcast controls')
            for rank,copy in enumerate(copies):
                port=f'o{rank}'
                users=[e for e in g._out_edges(shared_broadcast) if port in e.mapping]
                if len(users)!=1:
                    raise ValueError('expected sole shared-up consumer before reuse')
                user=users[0];target=user.mapping[port]
                fan=Spawn(2)
                tensor=shared_broadcast.outputs[port]
                fan.inputs={'x':Tensor(tensor.dtype,tensor.shape)}
                fan.outputs={name:Tensor(tensor.dtype,tensor.shape) for name in ('shared','routed')}
                fan.layer_id=lid;g.add_kernel(fan);desired[fan]=stage+rank
                g._remove_data_mapping(shared_broadcast,user.dst,port)
                connect(shared_broadcast,port,fan,'x')
                connect(fan,'shared',user.dst,target)
                # Duplicate broadcast is removed below, so disconnect its old
                # destination before creating the new routed input edge.
                g._remove_data_mapping(broadcast,copy,port)
                connect(fan,'routed',copy,'x')
                memory=hw.find_local_memory(all_devices[stage+rank])
                for tensor in (*fan.inputs.values(),*fan.outputs.values()):explicit[tensor]=memory
            g.remove_kernel(broadcast)
            if any(routed_port in e.mapping for e in g._out_edges(alias_source)):
                raise ValueError('original alias still consumed')
            del alias_source.outputs[routed_port]
            alias_source.world=len(alias_source.outputs)
            layer.routed_down=gather
    # Placement preserves existing tensor memories on subsequent device changes.
    # Assign expert ownership before the first tensor-memory placement.
    for lid,layer in enumerate(layers):
        for index,k in enumerate(layer.experts):
            desired[k]=layer_stages[lid]*config.ep+(index//2)//(model.N_EXPERTS//config.ep)
    for k in output_head:desired[k]=(config.pp-1)*config.ep
    desired[emb]=desired[read_input]=0
    # Explicitly materialize each cross-stage hidden/AttnRes tensor once.
    # Both ordinary hidden and carried residual-bank paths cross these edges.
    pp_sends=[]
    def stage_of(k):
        if isinstance(k,CommKernel):
            lid=getattr(k,'layer_id',None)
            return layer_stages[lid] if lid is not None else config.pp-1
        return desired.get(k,0)//config.ep
    for src,dst,data in list(g._dag.edges(data=True)):
        if not data['mapping'] or stage_of(src)==stage_of(dst):continue
        for port,target in list(data['mapping'].items()):
            t=src.outputs[port]
            send=Send(t.size_bytes);send.label='pp_send';send.layer_id=getattr(dst,'layer_id',None)
            send.inputs={'x':Tensor(t.dtype,t.shape)};send.outputs={'y':Tensor(t.dtype,t.shape)}
            g.add_kernel(send)
            sm=hw.find_local_memory(all_devices[desired.get(src,stage_of(src)*config.ep)])
            dm=hw.find_local_memory(all_devices[desired.get(dst,stage_of(dst)*config.ep)])
            explicit[send.inputs['x']]=sm;explicit[send.outputs['y']]=dm
            g._remove_data_mapping(src,dst,port)
            connect(src,port,send,'x');connect(send,'y',dst,target)
            pp_sends.append(send)
    for k in g.topological_sort():
        if not isinstance(k,CommKernel):placement.set_kernel_device(k,all_devices[desired.get(k,0)])
    for t,m in explicit.items():placement.set_tensor_memory(t,m)
    for k in preloads:
        for t in k.inputs.values():placement.set_tensor_memory(t,ssd)
        for t in k.outputs.values():
            placement.record_memory_footprint(placement.get_tensor_memory(t),t.size_bytes,'attention_state')
    placement.set_tensor_memory(read_input.inputs['tokens'],dram)
    for lid,layer in enumerate(layers):
        start=layer_stages[lid]*config.ep
        devices=all_devices[start:start+config.ep]
        _place_experts_and_routes(g,layer,{'dispatch':[layer.dispatch],'combine':[layer.combine]},
                                  devices,placement,hw,shard_experts=True)
    _place_comm_tensor_memories(g,placement)
    meta={'layer_records':layer_records,'state_ready':state_ready,
                       'sampling':sampling,'preloads':preloads,'holds':holds,
                       'pp_sends':pp_sends,'pp_partition':partition,
                       'routing':'approximate_balanced_routing','cache':'snapshot; context is supplied historical KV, no append'}
    from rooflang.programs.models.kimi_k3.hybrid_contract import validate_hybrid
    meta['contract'] = validate_hybrid(g, placement, config, read_input, meta)
    return g,placement,meta
