from collections import defaultdict
from rooflang.language.kernels.kernel import Kernel
from rooflang.language.kernels.comm import Gather,Scatter
from rooflang.runtime.simulator import Simulator

class FusedExpert(Kernel):
    """One routed expert, retaining both original matrix operations.

    Local gather/scatter addressing and the gated-up intermediate stay inside
    the fused kernel. External tensors, resident weights, read fraction, and
    mixed-dtype arithmetic are inherited exactly from the original subgraph.
    """
    def __init__(self,members):
        super().__init__()
        self.members=tuple(members)
        self.inputs=dict(members[0].inputs)
        self.outputs=dict(members[-1].outputs)
        self._flops_by_dtype=defaultdict(float)
        fractions=set()
        for index,kernel in enumerate(members):
            for dtype,flops in (kernel.flops_by_dtype or {Simulator._infer_dtype(kernel):kernel.flops}).items():
                self._flops_by_dtype[dtype]+=flops
            for name,tensor in kernel.weights.items():
                self.weights[f'k{index}_{name}']=tensor
            if kernel.weights:fractions.add(kernel.weight_read_fraction)
        assert len(fractions)==1
        self.weight_read_fraction=fractions.pop()
    @property
    def flops_by_dtype(self):return dict(self._flops_by_dtype)
    @property
    def flops(self):return sum(self._flops_by_dtype.values())

def fuse_experts(g,p,layers):
    count=0
    for layer in layers:
        for up,down in zip(layer.experts[::2],layer.experts[1::2]):
            device=p.get_kernel_device(up).device
            assert p.get_kernel_device(down).device is device
            members=[up,down]
            incoming=g._in_edges(up);outgoing=g._out_edges(down)
            if len(incoming)==1 and isinstance(incoming[0].src,Gather):
                gather=incoming[0].src
                if len(g._out_edges(gather))==1 and p.infer_comm_devices(gather)==[device]:members.insert(0,gather)
            if len(outgoing)==1 and isinstance(outgoing[0].dst,Scatter):
                scatter=outgoing[0].dst
                if len(g._in_edges(scatter))==1 and p.infer_comm_devices(scatter)==[device]:members.append(scatter)
            chosen=set(members);controls_in=set();controls_out=set()
            for kernel in members:
                for pred in g._dag.predecessors(kernel):
                    if pred not in chosen and not g._dag.edges[pred,kernel]['mapping']:controls_in.add(pred)
                for succ in g._dag.successors(kernel):
                    if succ not in chosen and not g._dag.edges[kernel,succ]['mapping']:controls_out.add(succ)
            fused=g.fuse_kernels(FusedExpert,members)
            fused.layer = layer
            for pred in controls_in:g.add_control_edge(pred,fused)
            for succ in controls_out:g.add_control_edge(fused,succ)
            for kernel in members:p._mapping.pop(kernel,None)
            p.set_kernel_device(fused,device)
            count+=1
    g.validate();p.validate(g)
    return count
