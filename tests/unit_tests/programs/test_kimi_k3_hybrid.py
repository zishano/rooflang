"""Stage04 structural validation; unit tests never run the full simulator."""
from collections import Counter
import networkx as nx
import numpy as np
import pytest

from rooflang.programs.models.kimi_k3 import model
from rooflang.programs.models.kimi_k3.hybrid import HybridConfig, optimize_model_hybrid_decode
from rooflang.programs.models.kimi_k3.dcp import build_mla_core
from rooflang.programs.models.kimi_k3.kda_tp import build_kda_tp
from rooflang.programs.presets.gb300 import GB300Cluster
from rooflang.language.kernels.comm import CommKernel,AllToAll
from rooflang.language.kernels.forward import AttnRes,Sampling


@pytest.mark.parametrize('batch,dcp',[(1,1),(1,8),(8,1),(8,8)])
def test_thirteen_layer_integration(monkeypatch,batch,dcp):
    monkeypatch.setattr(model,'N_LAYERS',13)
    args=model.declare_model(batch_size=batch,seq_prefill=129,decode=True)
    g,layers,emb,reader,caches,head=args
    original_weights=sum(k.weight_bytes for k in g.kernels)
    original_flops=sum(k.flops for k in g.kernels)
    hw=GB300Cluster(nvl_scope=8,n_nodes=1)
    g,p,meta=optimize_model_hybrid_decode(g,layers,hw,emb,reader,caches,head,
                config=HybridConfig(batch=batch,context=129,dcp=dcp))
    assert sum(k.weight_bytes for k in g.kernels)==original_weights
    assert sum(k.flops for k in g.kernels)>=original_flops
    assert Counter(r['type'] for r in meta['layer_records'])=={'KDA':10,'MLA':3}
    assert len([k for k in g.kernels if isinstance(k,Sampling)])==1
    assert head[-1].outputs['y'].shape==(batch,1,1)
    assert all(k.rank==0 for k in g.kernels if getattr(k,'label',None)=='global_norm')
    assert all(k.inputs['x'].shape==(batch,1,12288) for k in g.kernels
               if getattr(k,'label',None)=='global_norm')
    assert layers[12].block_append in g.kernels
    assert layers[12].pre_attn_res in g.kernels
    assert any(isinstance(k,AttnRes) and k.R==2 for k in g.kernels)
    assert len([k for k in g.kernels if isinstance(k,AllToAll)])==(3 if dcp==8 else 0)
    # Persistence is global, not just the local attention output boundary.
    for hold in meta['holds']:
        assert nx.has_path(g._dag,head[-1],hold)
        assert nx.has_path(g._dag,hold,meta['state_ready'])
    assert len(meta['preloads'])==13*8
    for k in meta['preloads']:
        assert nx.has_path(g._dag,k,reader)
        assert all(p.get_tensor_memory(t).kind=='ssd' for t in k.inputs.values())
    for layer in layers[1:]:
        assert layer.dispatch in g.kernels and layer.combine in g.kernels
        assert len(layer.experts)==1792
        for eid in (0,111,112,895):
            gpu=p.get_kernel_device(layer.experts[eid*2]).device
            assert gpu.name.endswith('-'+str(eid//112))
            assert all(p.get_tensor_memory(t) is hw.find_local_memory(gpu)
                       for k in layer.experts[eid*2:eid*2+2] for t in k.weights.values())
            assert p.get_tensor_memory(layer.dispatch.outputs[f'o{eid}']) is hw.find_local_memory(gpu)
            assert p.get_tensor_memory(layer.combine.inputs[f'i{eid}']) is hw.find_local_memory(gpu)
    # Weight identities and memory: every physical slice unique, no TP expert replicas.
    ids=[t.weight_id for k in g.kernels for t in k.weights.values()]
    assert len(ids)==len(set(ids))
    assert all(p.get_kernel_device(k).stream==0 for k in g.kernels if not isinstance(k,CommKernel))


def test_batch_cost_adapter():
    from rooflang.programs.models.kimi_k3.hybrid import expand_batch
    for builder in (lambda:build_mla_core(129,8),lambda:build_kda_tp(steps=1)):
        core=builder()
        flops=sum(k.flops for k in core.graph.kernels)
        weights=sum(k.weight_bytes for k in core.graph.kernels)
        bytes0=sum(t.size_bytes for k in core.graph.kernels for t in k.outputs.values())
        expand_batch(core,8,7)
        assert sum(k.flops for k in core.graph.kernels)==8*flops
        assert sum(k.weight_bytes for k in core.graph.kernels)==weights
        assert sum(t.size_bytes for k in core.graph.kernels for t in k.outputs.values())==8*bytes0
        core.graph.validate()


def test_fixed_route_reference_and_skew():
    # Independent fixed-route algebra: each token dispatched exactly top-k times,
    # expert outputs combine back to original token, preserving route weights.
    x=np.arange(12,dtype=float).reshape(3,4)
    routes=[[0,112],[112,895],[0,895]]
    probs=[[.25,.75],[.6,.4],[.8,.2]]
    by_expert={}
    for token,experts in enumerate(routes):
        for slot,eid in enumerate(experts):
            by_expert.setdefault(eid,[]).append((token,probs[token][slot],x[token].copy()))
    out=np.zeros_like(x)
    for eid,items in by_expert.items():
        for token,weight,value in items:out[token]+=weight*(value*(eid+1))
    expected=np.array([x[t]*sum(w*(eid+1) for w,eid in zip(probs[t],routes[t])) for t in range(3)])
    assert np.allclose(out,expected)
    assert sum(map(len,by_expert.values()))==6
    skew=[i//112 for i in range(16)]
    assert Counter(skew)=={0:16}  # B1 balanced model would assign only 2 routes/rank.


@pytest.mark.parametrize('kwargs',[{'batch':0},{'batch':1.5},{'dpa':8},{'dcp':3},
                                   {'tp':4},{'ep':4},{'pp':2},{'context':0}])
def test_invalid_hybrid(kwargs):
    with pytest.raises(ValueError):HybridConfig(**kwargs).validate()
