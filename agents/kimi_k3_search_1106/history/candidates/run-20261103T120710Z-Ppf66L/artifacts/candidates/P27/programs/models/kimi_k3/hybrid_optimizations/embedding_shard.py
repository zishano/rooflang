"""True column sharding for the hybrid input embedding."""
from rooflang.language.tensor import Tensor
from rooflang.language.kernels.comm import Broadcast, Gather
from rooflang.language.kernels.forward import Embedding


def embedding_column_split(kernel, world):
    """Partition hidden columns and restore the original full hidden tensor."""
    if not isinstance(kernel, Embedding) or kernel.D % world:
        raise ValueError("embedding column shard requires divisible Embedding.D")
    source = kernel.inputs["idx"]
    output = kernel.outputs["y"]
    shard_shape = (*output.shape[:-1], output.shape[-1] // world)
    broadcast = Broadcast(source.size_bytes, world)
    broadcast.inputs = {"x": Tensor(source.dtype, source.shape)}
    broadcast.outputs = {
        f"o{rank}": Tensor(source.dtype, source.shape) for rank in range(world)
    }
    gather = Gather(output.size_bytes, world, dim=len(output.shape) - 1)
    gather.inputs = {
        f"i{rank}": Tensor(output.dtype, shard_shape) for rank in range(world)
    }
    gather.outputs = {"y": Tensor(output.dtype, output.shape)}
    copies = []
    width = kernel.D // world
    for rank in range(world):
        copy = Embedding(kernel.M, kernel.V, width,
                         kernel.w_dtype, kernel.idx_dtype, kernel.out_dtype)
        copy.inputs = {"idx": Tensor(source.dtype, source.shape)}
        copy.outputs = {"y": Tensor(output.dtype, shard_shape)}
        weight = kernel.weights["emb"]
        copy.weights = {"emb": Tensor(
            weight.dtype, (kernel.V, width),
            weight_id=(weight.weight_id, "column", rank * width, (rank + 1) * width),
        )}
        copies.append(copy)
    return {"idx": broadcast}, copies, {"y": gather}
