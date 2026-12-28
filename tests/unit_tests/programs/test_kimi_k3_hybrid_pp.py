"""Stage-local attention/EP and explicit PP hidden/residual transfers."""
from collections import Counter
import pytest
import networkx as nx
from rooflang.programs.models.kimi_k3 import model
from rooflang.programs.models.kimi_k3.hybrid import HybridConfig,optimize_model_hybrid_decode
from rooflang.programs.presets.gb300 import GB300Cluster
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.language.kernels.comm import CommKernel
from rooflang.runtime.simulator import Simulator

LAYOUTS=[(pp,8//pp,t,c) for pp in (2,4,8) for t in (1,2,4,8)
         if (8//pp)%t==0 for c in (1,2,4,8) if t%c==0]


@pytest.mark.parametrize('pp,ep,tp,dcp',LAYOUTS)
def test_pipeline_placements_and_costs(monkeypatch,pp,ep,tp,dcp):
    monkeypatch.setattr(model,'N_LAYERS',8)
    hw=GB300Cluster(nvl_scope=8,n_nodes=1)
    args=model.declare_model(batch_size=8,seq_prefill=129,decode=True)
    declared=sum(k.weight_bytes for k in args[0].kernels)
    g,p,meta=optimize_model_hybrid_decode(args[0],args[1],hw,*args[2:],
            config=HybridConfig(batch=8,context=129,pp=pp,ep=ep,tp=tp,dpa=ep//tp,dcp=dcp))
    assert sum(k.weight_bytes for k in g.kernels)==declared+sum(
        r['replaced_weight_bytes']*(ep//tp-1) for r in meta['layer_records'])
    for lid,layer in enumerate(args[1]):
        stage=lid//(8//pp)
        for field in ('attn_norm','ffn_norm'):
            assert int(p.get_kernel_device(getattr(layer,field)).device.name.rsplit('-',1)[1])==stage*ep
        for eid in (0,895):
            if not layer.experts:continue
            owner=stage*ep+eid//(896//ep)
            for k in layer.experts[eid*2:eid*2+2]:
                dev=p.get_kernel_device(k).device
                assert int(dev.name.rsplit('-',1)[1])==owner
                assert all(p.get_tensor_memory(t) is hw.find_local_memory(dev) for t in k.weights.values())
    for k in g.kernels:
        if isinstance(k,CommKernel) and getattr(k,'label','')!='pp_send':
            stages={int(d.name.rsplit('-',1)[1])//ep for d in p.infer_comm_devices(k)}
            assert len(stages)==1
    assert len(meta['pp_sends'])==2*(pp-1)
    for send in meta['pp_sends']:
        src=p.get_tensor_memory(send.inputs['x']);dst=p.get_tensor_memory(send.outputs['y'])
        assert src is not dst
        assert send.total_bytes==send.inputs['x'].size_bytes==send.outputs['y'].size_bytes
        assert int(dst.name.rsplit('-',1)[1])//ep==int(src.name.rsplit('-',1)[1])//ep+1
    assert int(p.get_kernel_device(meta['sampling']).device.name.rsplit('-',1)[1])==(pp-1)*ep
    for hold in meta['holds']:
        assert nx.has_path(g._dag,meta['sampling'],hold)
    r=Simulator(g,p,hw,measurement_start=args[3]).run()
    assert r.measured_time_us>0
    assert all(any(e.kernel is send for e in r.trace) for send in meta['pp_sends'])


def test_attnres_block_boundary_pp(monkeypatch):
    monkeypatch.setattr(model,'N_LAYERS',13)
    args=model.declare_model(batch_size=1,seq_prefill=129,decode=True)
    g,p,m=optimize_model_hybrid_decode(args[0],args[1],GB300Cluster(nvl_scope=8,n_nodes=1),*args[2:],
        config=HybridConfig(context=129,pp=2,ep=4,tp=4,dcp=2,pp_partition=(12,1)))
    assert len(m['pp_sends'])==2
    assert sorted(s.inputs['x'].shape for s in m['pp_sends'])==[(1,1,1,7168),(1,1,7168)]
    assert all(s.layer_id==12 for s in m['pp_sends'])
    assert args[1][12].block_append in g.kernels


def test_pp_enumeration_counts():
    f._select_model('kimi_k3')
    try:
        args=dict(workloads=['decode-8k'],hardware_names=['gb300'],gpu_counts=[8],
                  batch_multipliers=None,hybrid_batch_sizes=[1,8],parallel_families=['hybrid'],dcp_degrees=[1,2,4,8])
        cs=list(f.enumerate_cases(**args))
        assert Counter(c.batch_size for c in cs)=={1:10,8:20}
        assert Counter(len(c.pp_partition) for c in cs if c.batch_size==8)=={1:10,2:6,4:3,8:1}
        assert len({c.case_id for c in cs})==30
        assert all(c.ep*len(c.pp_partition)==8 and c.dp*c.attn_tp==c.ep for c in cs)
        assert {c.pp_partition for c in cs}=={(93,),(47,46),(24,23,23,23),(12,12,12,12,12,11,11,11)}
        assert len(list(f.enumerate_cases(**args,pp_degrees=[2,4])))==14
    finally:f._select_model('dsv4_pro')
