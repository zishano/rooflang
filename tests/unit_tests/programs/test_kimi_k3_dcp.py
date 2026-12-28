"""Stage02 structural/cost tests: no Simulator.run, no precision execution."""
import pytest
from rooflang.programs.models.kimi_k3.dcp import build_mla_core, positions, packed_offset
from rooflang.language.kernels.comm import AllGather, AllToAll


@pytest.mark.parametrize('length',[1,7,8,13,8192,131072])
def test_position_ownership(length):
    shards=[list(positions(length,r,8)) for r in range(8)]
    assert sorted(p for s in shards for p in s)==list(range(length))
    assert max(map(len,shards))-min(map(len,shards))<=1
    assert all(list(positions(length,r,1))==list(range(length)) for r in range(8))


def test_packed_layout_bijection():
    offsets=[packed_offset(d,h,k) for d in range(8) for h in range(12) for k in range(512)]
    offsets += [packed_offset(d,h,'lse') for d in range(8) for h in range(12)]
    assert sorted(offsets)==list(range(49248))
    assert packed_offset(1,0,0)*4==24624
    assert packed_offset(0,0,'lse')*4==24576


@pytest.mark.parametrize('length',[3,8192])
def test_cost_conservation(length):
    cores=[build_mla_core(length,c) for c in (1,8)]
    for c,core in zip((1,8),cores):
        assert sum(core.metadata['kv_bytes_by_rank'])==576*length*(8 if c==1 else 1)
        assert sum(k.work['fp8'] for k in core.operations['local_attention'])==2*96*length*1088
        for label in ('q_absorb','value_project'):
            assert sum(k.flops for k in core.operations[label])==12582912
        for r in range(8):
            kernels=[core.operations[x][r] for x in ('q_absorb','value_project')]
            assert sum(t.size_bytes for k in kernels for t in k.weights.values())==1572960
            assert core.operations['resident_boundary'][r].input_read_fraction('kv')==0
        comms=[k for k in core.graph.kernels if isinstance(k,(AllGather,AllToAll))]
        if c==1:assert not comms
        else:
            a2a=next(k for k in comms if isinstance(k,AllToAll))
            assert a2a.transferred_bytes==172368
            assert all(t.size_bytes==196992 for t in a2a.inputs.values())
            assert len(core.placement.infer_comm_devices(a2a))==8
            pack=core.operations['pack'][0]
            assert pack.input_bytes==pack.output_bytes==196992
            assert core.operations['merge_stats'][0].output_bytes==384
            assert core.operations['latent_cast'][0].output_bytes==12288
    assert len({t.weight_id for k in cores[1].graph.kernels for t in k.weights.values()})==32


@pytest.mark.parametrize('context,dcp,batch',[(0,8,1),(8,2,1),(8,8,2),(-1,1,1)])
def test_invalid(context,dcp,batch):
    with pytest.raises(ValueError):build_mla_core(context,dcp,batch)
