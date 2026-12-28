"""All ten nested attention topologies: indices, cost, placement and small DES."""
from collections import Counter
import pytest
from rooflang.programs.models.kimi_k3 import model
from rooflang.programs.models.kimi_k3.hybrid import HybridConfig,optimize_model_hybrid_decode
from rooflang.programs.models.kimi_k3.mla_parallel import build_mla_parallel
from rooflang.programs.models.kimi_k3.dcp import build_mla_core
from rooflang.programs.models.kimi_k3.kda_tp import head_indices,projection_slice
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.programs.presets.gb300 import GB300Cluster
from rooflang.language.kernels.comm import AllGather,AllToAll
from rooflang.runtime.simulator import Simulator

TOPOLOGIES=[(t,c) for t in (1,2,4,8) for c in (1,2,4,8) if t%c==0]


@pytest.mark.parametrize('tp,c',TOPOLOGIES)
def test_mla_ownership_cost_and_groups(tp,c):
    for length in (3,129):
        core=build_mla_parallel(length,c,tp)
        assert sum(core.metadata['kv_bytes_by_rank'])==576*length*(tp//c)
        assert sum(k.flops_by_dtype['fp8'] for k in core.operations['local_attention'])==2*96*length*1088
        for label in ('q_absorb','value_project'):
            assert sum(k.flops for k in core.operations[label])==2*96*128*512
        assert sum(k.weight_bytes for k in core.graph.kernels)==12583680
        comms=[k for k in core.graph.kernels if isinstance(k,(AllGather,AllToAll))]
        assert len(comms)==(0 if c==1 else 2*tp//c)
        for k in comms:
            ranks=sorted(int(d.name.rsplit('-',1)[1]) for d in core.placement.infer_comm_devices(k))
            assert len(ranks)==c and ranks==list(range(ranks[0],ranks[0]+c))
            assert ranks[0]%c==0
        for base in range(0,tp,c):
            assert sorted(p for rank in range(c) for p in range(rank,length,c))==list(range(length))
        assert [i for r in range(tp) for i in head_indices(r,tp)]==list(range(96))
        slices=[projection_slice('wo',r,tp) for r in range(tp)]
        assert [i for s in slices for i in range(s['scale_start'],s['scale_stop'])]==list(range(96))


@pytest.mark.parametrize('c',[1,8])
def test_old_tp8_cost_compatibility(c):
    old=build_mla_core(129,c);new=build_mla_parallel(129,c,8)
    for label in old.operations:
        a,b=old.operations[label],new.operations[label]
        assert len(a)==len(b)
        for attr in ('flops','input_bytes','output_bytes','weight_bytes','transferred_bytes'):
            assert sum(getattr(k,attr) for k in a)==sum(getattr(k,attr) for k in b)


@pytest.mark.parametrize('tp,c',TOPOLOGIES)
def test_four_layer_all_topologies(monkeypatch,tp,c):
    monkeypatch.setattr(model,'N_LAYERS',4)
    hw=GB300Cluster(nvl_scope=8,n_nodes=1)
    args=model.declare_model(batch_size=8,seq_prefill=129,decode=True)
    original_weight=sum(k.weight_bytes for k in args[0].kernels)
    g,p,meta=optimize_model_hybrid_decode(args[0],args[1],hw,*args[2:],
            config=HybridConfig(batch=8,context=129,dpa=8//tp,tp=tp,dcp=c))
    replicas=8//tp
    extra=sum(r['replaced_weight_bytes']*(replicas-1) for r in meta['layer_records'])
    assert sum(k.weight_bytes for k in g.kernels)==original_weight+extra
    ids=[t.weight_id for k in g.kernels for t in k.weights.values()]
    assert len(ids)==len(set(ids))
    assert len(meta['preloads'])==4*8
    assert len([k for k in g.kernels if getattr(k,'label','')=='global_norm'])==3*replicas
    assert sum(k.outputs['kv'].size_bytes for k in meta['preloads'] if 'kv' in k.outputs)==8*129*576*tp//c
    kda=[k for k in meta['preloads'] if 'state' in k.outputs]
    assert sum(k.outputs['state'].size_bytes for k in kda)==3*8*96*128*128*2
    for k in g.kernels:
        if getattr(k,'attention_group',None) is not None:
            for t in (*k.inputs.values(),*k.outputs.values(),*k.weights.values()):
                m=p.get_tensor_memory(t)
                if m.kind=='hbm':
                    rank=int(m.name.rsplit('-',1)[1])
                    assert rank//tp==k.attention_group
    result=Simulator(g,p,hw,measurement_start=args[3]).run()
    assert result.measured_time_us>0
    assert max(e.end_us for e in result.trace if e.kernel is meta['state_ready'])>=max(
        e.end_us for e in result.trace if e.kernel is meta['sampling'])


def test_default_enumeration_counts_and_filters():
    f._select_model('kimi_k3')
    try:
        kwargs=dict(workloads=['decode-8k'],hardware_names=['gb300'],gpu_counts=[8],
                    batch_multipliers=None,hybrid_batch_sizes=[1,8],parallel_families=['hybrid'],pp_degrees=[1])
        cs=list(f.enumerate_cases(**kwargs,dcp_degrees=[1,2,4,8]))
        assert Counter(c.batch_size for c in cs)=={1:4,8:10}
        assert {(c.attn_tp,c.dcp) for c in cs}==set(TOPOLOGIES)
        assert all(c.dp*c.attn_tp==8 and c.batch_size%c.dp==0 and c.attn_tp%c.dcp==0 for c in cs)
        assert len({c.case_id for c in cs})==14
        filtered=list(f.enumerate_cases(**kwargs,attn_tp_degrees=[4],dcp_degrees=[2,8]))
        assert len(filtered)==1 and (filtered[0].attn_tp,filtered[0].dcp)==(4,2)
    finally:f._select_model('dsv4_pro')
