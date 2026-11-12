"""Independent structural/cost guards for the frozen hybrid search space.

This is not a numerical equivalence checker or authorization for arbitrary
graph rewrites. Search selects configurations; new transforms require review.
"""
import networkx as nx
from rooflang.language.kernels.comm import (
    CommKernel, AllGather, AllToAll, Broadcast, Scatter, Gather, Reduce, Send,
)

CONTRACT_VERSION = 'hybrid-contract-v1'


def validate_hybrid(graph, placement, config, reader, meta):
    config.validate()
    graph.validate()
    placement.validate(graph)
    allowed_roots = {reader, *meta['preloads']}
    for k in graph.kernels:
        if k.inputs and not graph._in_edges(k) and k not in allowed_roots:
            raise ValueError('unapproved external input in hybrid graph')
        if not isinstance(k, CommKernel):
            continue
        ins = [t.size_bytes for t in k.inputs.values()]
        outs = [t.size_bytes for t in k.outputs.values()]
        if isinstance(k, (AllToAll, Broadcast, Reduce, Send)):
            valid = all(n == k.total_bytes for n in ins + outs)
        elif isinstance(k, (Scatter, AllGather)):
            valid = (sum(ins) == k.total_bytes and
                     (sum(outs) == k.total_bytes if isinstance(k, Scatter)
                      else all(n == k.total_bytes for n in outs)))
        elif isinstance(k, Gather):
            valid = sum(ins) == k.total_bytes and sum(outs) == k.total_bytes
        else:
            raise ValueError(f'unreviewed hybrid communication: {type(k).__name__}')
        if not ins or not outs or not valid:
            raise ValueError('hybrid communication payload mismatch')
        devices = placement.infer_comm_devices(k)
        ranks = [int(d.name.rsplit('-', 1)[1]) for d in devices]
        if getattr(k, 'label', '') != 'pp_send':
            if len({r // config.ep for r in ranks}) != 1:
                raise ValueError('attention communication crosses PP stages')
            if len(devices) != k.world:
                raise ValueError('collective participants do not match world')
    ready = meta['state_ready']
    ancestors = nx.ancestors(graph._dag, ready)
    if meta['sampling'] not in ancestors or not set(meta['holds']) <= ancestors:
        raise ValueError('missing output/state completion dependency')
    sample_ancestors = nx.ancestors(graph._dag, meta['sampling'])
    for preload in meta['preloads']:
        if preload not in sample_ancestors:
            raise ValueError('unused attention state input')
        if any(placement.get_tensor_memory(t).kind != 'hbm' for t in preload.outputs.values()):
            raise ValueError('attention state must reside in HBM')
    identities = set()
    for k in graph.kernels:
        for t in k.weights.values():
            key = (placement.get_tensor_memory(t), t.weight_id)
            if t.weight_id is None or key in identities:
                raise ValueError('missing or duplicate physical hybrid weight identity')
            identities.add(key)
    return {'version': CONTRACT_VERSION, 'status': 'PASS',
            'scope': 'frozen configuration search; not numerical equivalence',
            'physical_weight_slices': len(identities)}
