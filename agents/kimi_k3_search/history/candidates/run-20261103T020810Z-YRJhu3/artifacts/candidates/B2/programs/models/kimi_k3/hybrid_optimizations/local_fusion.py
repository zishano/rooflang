"""Conservative same-device fusion for explicitly selected hybrid pairs."""
from collections import defaultdict

from rooflang.language.kernels.kernel import Kernel
from rooflang.runtime.simulator import Simulator


class LocalHybridFusion(Kernel):
    """One local kernel with the exact arithmetic and weights of its members."""

    def __init__(self, members, inputs, outputs, read_fractions):
        super().__init__(
            inputs=inputs,
            outputs=outputs,
            has_side_effect=any(k.has_side_effect for k in members),
        )
        self.members = tuple(members)
        self.label = "+".join(getattr(k, "label", type(k).__name__) for k in members)
        self._read_fractions = read_fractions
        self._flops = defaultdict(float)
        weight_fractions = set()
        for index, member in enumerate(members):
            arithmetic = member.flops_by_dtype
            if arithmetic is None:
                arithmetic = {Simulator._infer_dtype(member): member.flops}
            for dtype, count in arithmetic.items():
                self._flops[dtype] += count
            for name, tensor in member.weights.items():
                self.weights[f"k{index}_{name}"] = tensor
            if member.weights:
                weight_fractions.add(member.weight_read_fraction)
        if len(weight_fractions) > 1:
            raise ValueError("fusion members have different weight read fractions")
        if weight_fractions:
            self.weight_read_fraction = weight_fractions.pop()

    @property
    def flops_by_dtype(self):
        return dict(self._flops)

    @property
    def flops(self):
        return sum(self._flops.values())

    def input_read_fraction(self, port):
        return self._read_fractions[port]


def fuse_linear_pair(graph, placement, first, second):
    """Fuse a strict first->second pair while preserving its complete boundary."""
    data_successors = [
        target for target in graph._dag.successors(first)
        if graph._dag.edges[first, target]["mapping"]
    ]
    if data_successors != [second]:
        raise ValueError("first fusion member must have exactly one data successor")
    data_edge = graph._dag.edges[first, second]
    if not data_edge["mapping"]:
        raise ValueError("fusion pair requires a data edge")
    if placement.get_kernel_device(first).device is not placement.get_kernel_device(second).device:
        raise ValueError("fusion pair must be on one device")
    chosen = {first, second}
    inputs, outputs, fractions = {}, {}, {}
    incoming, outgoing = [], []
    controls_in, controls_out = set(), set()
    for member_index, kernel in enumerate((first, second)):
        for edge in graph._in_edges(kernel):
            if edge.src in chosen:
                continue
            for source_port, target_port in edge.mapping.items():
                name = f"i{len(inputs)}"
                inputs[name] = kernel.inputs[target_port]
                fractions[name] = kernel.input_read_fraction(target_port)
                incoming.append((edge.src, source_port, name))
            if not edge.mapping:
                controls_in.add(edge.src)
        for edge in graph._out_edges(kernel):
            if edge.dst in chosen:
                continue
            for source_port, target_port in edge.mapping.items():
                name = f"k{member_index}_{source_port}"
                outputs[name] = kernel.outputs[source_port]
                outgoing.append((name, edge.dst, target_port))
            if not edge.mapping:
                controls_out.add(edge.dst)
    fused = LocalHybridFusion((first, second), inputs, outputs, fractions)
    fused.layer_id = getattr(second, "layer_id", getattr(first, "layer_id", None))
    fused.attention_group = getattr(second, "attention_group", None)
    graph.add_kernel(fused)
    for source, port, name in incoming:
        graph.add_data_edge(source, fused, {port: name})
    for name, target, port in outgoing:
        graph.add_data_edge(fused, target, {name: port})
    for source in controls_in:
        graph.add_control_edge(source, fused)
    for target in controls_out:
        graph.add_control_edge(fused, target)
    device = placement.get_kernel_device(first).device
    for kernel in (first, second):
        graph.remove_kernel(kernel)
        placement._mapping.pop(kernel, None)
    placement.set_kernel_device(fused, device)
    return fused


def fuse_mla_query_absorb_pairs(graph, placement):
    """Fuse only reviewed MLA view-copy -> q-absorb linear pairs."""
    pairs = []
    for first in list(graph.kernels):
        if getattr(first, "label", "") != "mla_query_view_copy":
            continue
        successors = list(graph._dag.successors(first))
        if len(successors) != 1 or getattr(successors[0], "label", "") != "q_absorb":
            raise ValueError("unexpected MLA query-view consumer")
        pairs.append((first, successors[0]))
    fused = [fuse_linear_pair(graph, placement, first, second) for first, second in pairs]
    graph.validate()
    placement.validate(graph)
    return fused


def fuse_mla_value_view_pairs(graph, placement):
    """Fuse reviewed MLA value projection -> output view-copy pairs."""
    pairs = []
    for second in list(graph.kernels):
        if getattr(second, "label", "") != "mla_output_view_copy":
            continue
        data_predecessors = [
            source for source in graph._dag.predecessors(second)
            if graph._dag.edges[source, second]["mapping"]
        ]
        if len(data_predecessors) != 1 or getattr(data_predecessors[0], "label", "") != "value_project":
            raise ValueError("unexpected MLA output-view producer")
        pairs.append((data_predecessors[0], second))
    fused = [fuse_linear_pair(graph, placement, first, second) for first, second in pairs]
    graph.validate()
    placement.validate(graph)
    return fused


def fuse_expert_up_down_pairs(graph, placement, layers):
    """Fuse each routed expert's local up/down pair without changing routing."""
    pairs = []
    for layer in layers:
        if len(layer.experts) % 2:
            raise ValueError("expert list must contain up/down pairs")
        for first, second in zip(layer.experts[::2], layer.experts[1::2]):
            if first not in graph.kernels or second not in graph.kernels:
                raise ValueError("missing expert fusion member")
            pairs.append((first, second))
    fused = [fuse_linear_pair(graph, placement, first, second) for first, second in pairs]
    graph.validate()
    placement.validate(graph)
    return fused


def fuse_shared_expert_pairs(graph, placement, layers):
    """Fuse the always-active shared expert up/down pair in each MoE layer."""
    pairs = [
        (layer.sw_up, layer.sw_down) for layer in layers
        if layer.sw_up is not None and layer.sw_down is not None
    ]
    fused = [fuse_linear_pair(graph, placement, first, second) for first, second in pairs]
    graph.validate()
    placement.validate(graph)
    return fused
