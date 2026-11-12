"""Tensor-parallel edge weights with explicit full-tensor restoration."""

from rooflang.language.kernels.comm import Broadcast, Gather
from rooflang.language.kernels.forward import Embedding
from rooflang.language.optimization.split import column_split
from rooflang.language.tensor import Tensor


def embedding_hidden_column_split(kernel, world):
    """Split ``[V,D]`` into disjoint ``[V,D/world]`` hidden slices."""
    if not isinstance(kernel, Embedding):
        raise TypeError("embedding hidden split requires Embedding")
    if kernel.D % world:
        raise ValueError("embedding hidden dimension must divide TP world")
    source = kernel.inputs["idx"]
    output = kernel.outputs["y"]
    local_d = kernel.D // world
    broadcast = Broadcast(source.size_bytes, world)
    broadcast.inputs = {"x": Tensor(source.dtype, source.shape)}
    broadcast.outputs = {f"o{rank}": Tensor(source.dtype, source.shape)
                         for rank in range(world)}
    copies = []
    for rank in range(world):
        copy = Embedding(kernel.M, kernel.V, local_d, kernel.w_dtype,
                         kernel.idx_dtype, kernel.out_dtype)
        copy.inputs = {"idx": Tensor(source.dtype, source.shape)}
        copy.weights = {"emb": Tensor(kernel.weights["emb"].dtype,
                                       (kernel.V, local_d))}
        copy.weights["emb"].weight_id = (
            f"{kernel.weights['emb'].weight_id}/hidden_col:{rank}")
        copy.outputs = {"y": Tensor(output.dtype,
                                     (*output.shape[:-1], local_d))}
        copies.append(copy)
    gather = Gather(output.size_bytes, world, dim=len(output.shape) - 1)
    local_shape = (*output.shape[:-1], local_d)
    gather.inputs = {f"i{rank}": Tensor(output.dtype, local_shape)
                     for rank in range(world)}
    gather.outputs = {"y": Tensor(output.dtype, output.shape)}
    return {"idx": broadcast}, copies, {"y": gather}


def shard_edge_weights(graph, embedding, logits, world):
    """Apply edge TP and return graph objects for placement/audit."""
    if world == 1:
        return None
    emb_comms, emb_copies, emb_joins = graph.split_kernel(
        embedding_hidden_column_split, embedding, world)
    logit_comms, logit_copies, logit_joins = graph.split_kernel(
        column_split, logits, world)
    return {"embedding_input": emb_comms["idx"],
            "embedding_shards": emb_copies,
            "embedding_gather": emb_joins["y"],
            "logits_input": logit_comms["x"],
            "logits_shards": logit_copies,
            "logits_gather": logit_joins["y"]}
