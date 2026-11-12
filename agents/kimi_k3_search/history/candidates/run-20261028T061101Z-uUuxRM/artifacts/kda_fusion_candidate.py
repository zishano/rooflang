from collections import defaultdict
from rooflang.language.kernels.kernel import Kernel
from rooflang.language.kernels.identity import Spawn
from rooflang.runtime.simulator import Simulator

class FusedKdaBlock(Kernel):
    """Original projection/independent-head KDA operations with on-chip intermediates."""
    def __init__(self,members,inputs,outputs):
        super().__init__(inputs=inputs,outputs=outputs)
        self.members=tuple(members)
        self._flops_by_dtype=defaultdict(float)
        for i,k in enumerate(members):
            assert not k.weights or k.weight_read_fraction==1
            for d,v in (k.flops_by_dtype or {Simulator._infer_dtype(k):k.flops}).items():self._flops_by_dtype[d]+=v
            self.weights.update({f'k{i}_{name}':t for name,t in k.weights.items()})
    @property
    def flops_by_dtype(self):return dict(self._flops_by_dtype)
    @property
    def flops(self):return sum(self._flops_by_dtype.values())

def fuse_kda(g,p,layers):
    count=0
    for layer in layers:
        if not layer.is_kda:continue
        f=layer._decode_copies['cp_dp']
        for rank in range(len(f['sa'])):
            members=[f[name][rank] for name in ('kda_wq','kda_wk','kda_wv','kda_f_b','kda_beta','output_gate','sa','sa_fan','state_store')]
            chosen=set(members);device=p.get_kernel_device(members[0]).device
            assert all(p.get_kernel_device(k).device is device for k in members)
            incoming={};outgoing=[];inputs={};outputs={};controls_in=set();controls_out=set();source_fans=set()
            for i,k in enumerate(members):
                for edge in g._in_edges(k):
                    if edge.src in chosen:continue
                    for op,ip in edge.mapping.items():
                        src=edge.src;t=k.inputs[ip]
                        alias=isinstance(src,Spawn) and len(src.inputs)==1 and t.shape==next(iter(src.inputs.values())).shape
                        identity=(src,None if alias else op,t.dtype,t.shape)
                        if identity not in incoming:
                            name=f'i{len(incoming)}';incoming[identity]=(src,op,name);inputs[name]=t
                        if isinstance(src,Spawn):source_fans.add(src)
                for edge in g._out_edges(k):
                    if edge.dst in chosen:continue
                    for op,ip in edge.mapping.items():
                        name=f'k{i}_{op}';outputs[name]=k.outputs[op];outgoing.append((name,edge.dst,ip))
                for pred in g._dag.predecessors(k):
                    if pred not in chosen and not g._dag.edges[pred,k]['mapping']:controls_in.add(pred)
                for succ in g._dag.successors(k):
                    if succ not in chosen and not g._dag.edges[k,succ]['mapping']:controls_out.add(succ)
            fused=FusedKdaBlock(members,inputs,outputs)
            g.add_kernel(fused)
            for src,op,name in incoming.values():g.add_data_edge(src,fused,{op:name})
            for name,dst,ip in outgoing:g.add_data_edge(fused,dst,{name:ip})
            for pred in controls_in:g.add_control_edge(pred,fused)
            for succ in controls_out:g.add_control_edge(fused,succ)
            for k in members:g.remove_kernel(k);p._mapping.pop(k,None)
            for fan in source_fans:
                used={op for edge in g._out_edges(fan) for op in edge.mapping}
                fan.outputs={name:t for name,t in fan.outputs.items() if name in used};fan.world=len(fan.outputs)
            p.set_kernel_device(fused,device)
            count+=1
    g.validate();p.validate(g)
    return count


def fuse_group(g,p,members):
    chosen=set(members);device=p.get_kernel_device(members[0]).device
    assert all(p.get_kernel_device(k).device is device for k in members)
    incoming={};outgoing=[];inputs={};outputs={};controls_in=set();controls_out=set();source_fans=set()
    for i,k in enumerate(members):
        for edge in g._in_edges(k):
            if edge.src in chosen:continue
            for op,ip in edge.mapping.items():
                src=edge.src;t=k.inputs[ip]
                alias=isinstance(src,Spawn) and len(src.inputs)==1 and t.shape==next(iter(src.inputs.values())).shape
                identity=(src,None if alias else op,t.dtype,t.shape)
                if identity not in incoming:
                    name=f'i{len(incoming)}';incoming[identity]=(src,op,name);inputs[name]=t
                if isinstance(src,Spawn):source_fans.add(src)
        for edge in g._out_edges(k):
            if edge.dst in chosen:continue
            for op,ip in edge.mapping.items():
                name=f'k{i}_{op}';outputs[name]=k.outputs[op];outgoing.append((name,edge.dst,ip))
        for pred in g._dag.predecessors(k):
            if pred not in chosen and not g._dag.edges[pred,k]['mapping']:controls_in.add(pred)
        for succ in g._dag.successors(k):
            if succ not in chosen and not g._dag.edges[k,succ]['mapping']:controls_out.add(succ)
    fused=FusedKdaBlock(members,inputs,outputs)
    g.add_kernel(fused)
    for src,op,name in incoming.values():g.add_data_edge(src,fused,{op:name})
    for name,dst,ip in outgoing:g.add_data_edge(fused,dst,{name:ip})
    for pred in controls_in:g.add_control_edge(pred,fused)
    for succ in controls_out:g.add_control_edge(fused,succ)
    for k in members:g.remove_kernel(k);p._mapping.pop(k,None)
    for fan in source_fans:
        used={op for edge in g._out_edges(fan) for op in edge.mapping}
        fan.outputs={name:t for name,t in fan.outputs.items() if name in used};fan.world=len(fan.outputs)
    p.set_kernel_device(fused,device)
    return fused
