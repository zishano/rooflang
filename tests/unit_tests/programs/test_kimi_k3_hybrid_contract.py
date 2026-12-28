"""Fault injection and evaluation isolation for the frozen search boundary."""
import json
from dataclasses import replace
import pytest
from rooflang.programs.models.kimi_k3 import model
from rooflang.programs.models.kimi_k3.hybrid import HybridConfig, optimize_model_hybrid_decode
from rooflang.programs.models.kimi_k3.hybrid_contract import validate_hybrid
from rooflang.programs.models.kimi_k3.dcp import CostOp
from rooflang.programs.presets.gb300 import GB300Cluster
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.language.graph import ComputeGraph
from rooflang.language.tensor import Tensor
from rooflang.language.kernels.comm import AllToAll


@pytest.fixture
def built(monkeypatch):
    monkeypatch.setattr(model, 'N_LAYERS', 4)
    args = model.declare_model(batch_size=3, seq_prefill=129, decode=True)
    cfg = HybridConfig(batch=3, context=129, dcp=8)
    g, p, meta = optimize_model_hybrid_decode(args[0], args[1], GB300Cluster(8,1),
                                             *args[2:], config=cfg)
    return g, p, meta, cfg, args[3]


def test_context_mismatch_rejected(monkeypatch):
    monkeypatch.setattr(model, 'N_LAYERS', 4)
    args = model.declare_model(batch_size=1, seq_prefill=129, decode=True)
    with pytest.raises(ValueError, match='context'):
        optimize_model_hybrid_decode(args[0], args[1], GB300Cluster(8,1),
                                     *args[2:], config=HybridConfig(context=257))


@pytest.mark.parametrize('fault', ['payload', 'producer', 'state', 'weight'])
def test_contract_rejects_mutations(built, fault):
    g,p,m,cfg,reader = built
    if fault == 'payload':
        next(k for k in g.kernels if isinstance(k,AllToAll)).total_bytes = 0
    elif fault == 'producer':
        # Well-formed external root is illegal even if generic graph validation passes.
        k = CostOp('invented_input', {'x':Tensor('bf16',(1,))}, {})
        g.add_kernel(k)
        p.set_kernel_device(k, p.get_kernel_device(reader).device)
    elif fault == 'state':
        g.remove_control_edge(m['holds'][0], m['state_ready'])
    else:
        next(t for k in g.kernels for t in k.weights.values()).weight_id = None
    with pytest.raises(ValueError):
        validate_hybrid(g,p,cfg,reader,m)


def test_final_edge_shape_rechecked():
    g=ComputeGraph()
    a=CostOp('a',{}, {'y':Tensor('bf16',(1,4))})
    b=CostOp('b',{'x':Tensor('bf16',(1,4))},{})
    g.add_kernel(a);g.add_kernel(b);g.add_data_edge(a,b,{'y':'x'})
    b.inputs['x'].shape=(1,8)
    with pytest.raises(ValueError,match='shape/dtype'):
        g.validate()


def test_manifest_blocks_old_or_changed_sources(tmp_path, monkeypatch):
    expected={'source_fingerprint':'a','evaluation_version':'test'}
    monkeypatch.setattr(f,'evaluation_manifest',lambda:expected)
    with pytest.raises(ValueError):f._check_run_manifest(tmp_path,[{}])
    f._check_run_manifest(tmp_path,[])
    f._check_run_manifest(tmp_path,[{'source_fingerprint':'a'}])
    with pytest.raises(ValueError):
        f._check_run_manifest(tmp_path,[{'source_fingerprint':'b'}])


def test_stage_work_keeps_state_writes_not_retention(built):
    g,p,m,cfg,reader=built
    work=f._hybrid_stage_work(g,m)
    assert not set(m['holds']) & work
    assert not set(m['preloads']) & work
    assert m['state_ready'] not in work
    assert any(getattr(k,'label','')=='state_store' for k in work)


def test_pp_projection_does_not_span_whole_model(monkeypatch):
    f._select_model('kimi_k3')
    try:
        monkeypatch.setattr(model,'N_LAYERS',8)
        monkeypatch.setattr(f,'N_LAYERS',8)
        c=f.Case('decode-8k','gb300',8,8,1,1,4,(4,4),'hybrid',4,1)
        r=f.run_case(c)
        assert r['status']=='ok',r
        assert r['total_gpu_elapsed_ms']/8 < r['latency_ms']*.9
        assert r['state_ready_ms'] >= r['token_ready_ms']
        assert r['contract']['status']=='PASS'
    finally:f._select_model('dsv4_pro')
