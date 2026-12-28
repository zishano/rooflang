"""Stage03 index, state dependency, normalization and independent cost checks."""
import math
import numpy as np
import pytest
import networkx as nx

from rooflang.programs.models.kimi_k3.kda_tp import (
    build_kda_tp, head_indices, layout_slice, projection_slice,
)
from rooflang.language.kernels.comm import CommKernel


@pytest.mark.parametrize('name,shape,axis',[
    ('q',(1,1,12288),2),('k',(1,1,12288),2),('v',(1,1,12288),2),
    ('g',(1,1,12288),2),('gate',(1,1,12288),2),('beta',(1,1,96),2),
    ('state',(1,96,128,128),1),('conv_state',(1,96,3,128,4),1),
    ('conv_w',(3,96,128,4),1),('conv_b',(3,96,128),1),
    ('A_log',(96,),0),('dt_bias',(96,128),0),
])
def test_index_reconstruction(name,shape,axis):
    original=np.arange(math.prod(shape)).reshape(shape)
    pieces=[]
    for r in range(8):
        actual_axis, indices=layout_slice(name,r)
        assert actual_axis==axis
        pieces.append(np.take(original,list(indices),axis=axis))
    assert np.array_equal(np.concatenate(pieces,axis=axis),original)


def test_projection_scale_indices():
    for name in ('q','k','v','gate','f_b','wo'):
        slices=[projection_slice(name,r) for r in range(8)]
        assert {s['axis'] for s in slices}=={0 if name=='wo' else 1}
        assert [i for s in slices for i in range(s['start'],s['stop'])]==list(range(12288))
        assert [i for s in slices for i in range(s['scale_start'],s['scale_stop'])]==list(range(96))
    assert list(head_indices(7))==list(range(84,96))
    assert projection_slice('beta',7)['start']==84


@pytest.mark.parametrize('tp',[1,8])
def test_costs_and_two_step_state(tp):
    core=build_kda_tp(tp=tp,steps=2)
    ops=core.operations
    for label in ('q','k','v','gate','wo'):
        assert sum(k.flops for k in ops[label] if k.step==0)==2*7168*12288
    assert ops['f_a'][0].flops==2*7168*128
    assert sum(k.flops for k in ops['f_b'] if k.step==0)==2*128*12288
    assert sum(k.flops for k in ops['beta'] if k.step==0)==2*7168*96
    recurrence=96*(7*128*128+2*128)
    preprocessing=96*(3*128*(2*4+4)+2*(3*128+1)+5*128+3)
    assert sum(k.flops for k in ops['recurrent'] if k.step==0)==recurrence+preprocessing
    assert sum(k.output_bytes for k in ops['state_store'] if k.step==0)==3440640
    assert all(k.input_bytes==0 for k in ops['state_store'])
    assert all(k.input_bytes==0 for k in ops['state_lifetime'])
    for r in range(tp):
        recurrent=next(k for k in ops['recurrent'] if k.step==1 and k.rank==r)
        ancestors=nx.ancestors(core.graph._dag,recurrent)
        old_store=next(k for k in ops['state_store'] if k.step==0 and k.rank==r)
        # Follow data only: barrier control dependencies must not hide wrong ownership.
        for port,source_port in [('state','state'),('conv_state','conv_state')]:
            node,target=recurrent,port
            for _ in range(3):
                incoming=[(src,data['mapping']) for src,_,data in core.graph._dag.in_edges(node,data=True)
                          if target in data['mapping'].values()]
                assert len(incoming)==1
                node,mapping=incoming[0]
                target=next(key for key,value in mapping.items() if value==target)
                if node is old_store:
                    break
                assert node.label=='fan' and node.rank==r
                target='x'
            assert node is old_store and target==source_port
        assert core.ready[0] in ancestors
        hold=next(k for k in ops['state_lifetime'] if k.step==1 and k.rank==r)
        assert set(hold.inputs)=={'old','old_conv','state','conv_state'}
        assert nx.has_path(core.graph._dag,hold,core.ready[1])
    assert len(ops['global_norm'])==2
    assert all(k.D==12288 and k.rank==0 for k in ops['global_norm'])
    if tp==8:
        assert all(k.transferred_bytes==21504 for k in ops['norm_gather']+ops['norm_scatter'])
        assert all(k.flops==7*7168 for k in ops['wo_reduce'])
        assert all(k.total_bytes==14336 for k in ops['wo_reduce'])
    else:
        assert not any(isinstance(k,CommKernel) for k in core.graph.kernels)


def test_weight_residency_conservation_and_step_reuse():
    models=[build_kda_tp(tp=p) for p in (1,8)]
    for label in ('q','k','v','gate','f_a','f_b','beta','wo','recurrent','global_norm'):
        totals=[]
        for core in models:
            kernels=core.operations[label]
            totals.append(sum(k.weight_bytes for k in kernels if k.step==0))
            for k in (x for x in kernels if x.step==1):
                prev=next(x for x in kernels if x.step==0 and x.rank==k.rank)
                assert [t.weight_id for t in k.weights.values()]==[t.weight_id for t in prev.weights.values()]
        assert totals[0]==totals[1]
    core=models[1]
    step0=[t.weight_id for k in core.graph.kernels if k.step==0 for t in k.weights.values()]
    assert len(step0)==len(set(step0))
    assert sum(t.size_bytes for k in core.graph.kernels if k.step==0
               for t in k.weights.values() if t.dtype=='ue8m0')==27032


def test_local_rmsnorm_counterexample_and_graph_dependency():
    # Algebraic fixture only, not a precision/real KDA recurrent implementation.
    x=np.repeat(np.arange(1,9,dtype=float),1536)
    full=x/np.sqrt(np.mean(x*x))
    local=np.concatenate([v/np.sqrt(np.mean(v*v)) for v in np.split(x,8)])
    assert np.max(np.abs(full-local))>0.5
    core=build_kda_tp()
    norm=core.operations['global_norm'][0]
    for attn in (k for k in core.operations['recurrent'] if k.step==0):
        assert nx.has_path(core.graph._dag,attn,norm)


@pytest.mark.parametrize('kwargs',[{'batch':2},{'tp':3},{'steps':0},{'steps':3}])
def test_invalid(kwargs):
    with pytest.raises(ValueError): build_kda_tp(**kwargs)
