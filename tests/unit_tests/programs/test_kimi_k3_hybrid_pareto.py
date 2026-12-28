"""Hybrid enumeration, execution routing, resume, OOM isolation and output tests."""
from dataclasses import replace
import json
import pytest
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.programs.models.kimi_k3 import model


@pytest.fixture(autouse=True)
def select():
    f._select_model('kimi_k3')
    yield
    f._select_model('dsv4_pro')


def cases(**kw):
    args=dict(workloads=['decode-8k'],hardware_names=['gb300'],gpu_counts=[8],
              batch_multipliers=None,hybrid_batch_sizes=[1,8],parallel_families=['hybrid'],attn_tp_degrees=[8],dcp_degrees=[1,8],pp_degrees=[1])
    args.update(kw)
    return list(f.enumerate_cases(**args))


def test_space_and_keys():
    cs=cases()
    assert {(c.batch_size,c.dcp) for c in cs}=={(1,1),(8,1),(1,8),(8,8)}
    assert all(c.attn_tp==8 and c.dp==1 and c.pp_partition==(93,) for c in cs)
    assert len({c.case_id for c in cs})==4
    for c in cs:
        r=dict(case_id=c.case_id,workload=c.workload,hardware=c.hardware,n_gpus=c.n_gpus,cp=c.cp,dp=c.dp,
               ep=c.ep,pp_partition=list(c.pp_partition),parallel_family='hybrid',attn_tp=8,dcp=c.dcp)
        assert f._record_sweep_key(r)==f._sweep_key(c)
        assert f._sweep_key(c)!=f._sweep_key(replace(c,parallel_family='legacy'))
    assert [c.batch_size for c in cases(max_batch_size=1)]==[1,1]


@pytest.mark.parametrize('kw',[{'hardware_names':['b300']},{'gpu_counts':[16]},
    {'workloads':['prefill-8k']},{'pp_degrees':[3]},{'hybrid_batch_sizes':[0]},{'dcp_degrees':[3]}])
def test_reject_invalid(kw):
    with pytest.raises(ValueError):cases(**kw)


def test_pending_does_not_skip_b8_or_share_oom():
    cs=cases()
    done={cs[0].case_id}
    pending=f._pending_sweeps(cs,done,grow_batches={'legacy'})
    assert sum(map(len,pending))==3
    cut={f._sweep_key(replace(cs[0],parallel_family='legacy')):1}
    assert sum(map(len,f._pending_sweeps(cs,set(),cut,{'legacy'})))==4
    cut={f._sweep_key(cs[0]):8}
    assert sum(map(len,f._pending_sweeps(cs,set(),cut,{'legacy'})))==3


@pytest.mark.parametrize('dcp',[1,8])
def test_real_small_run_case(monkeypatch,dcp):
    monkeypatch.setattr(model,'N_LAYERS',4)
    monkeypatch.setattr(f,'N_LAYERS',4)
    r=f.run_case(next(c for c in cases() if c.batch_size==1 and c.dcp==dcp))
    assert r['status']=='ok',r
    assert r['state_ready_ms']>=r['token_ready_ms']>0
    assert r['kv_cache_hbm_gb']>0
    assert r['routing']=='approximate_balanced_routing'
    assert r['parallel_family']=='hybrid'


def test_labels_cp_exclusion_and_strategy_plot(tmp_path):
    hybrid=dict(case_id='h',workload='decode-8k',hardware='gb300',n_gpus=8,batch_size=1,
        cp=1,dp=1,ep=8,pp=1,pp_partition=[93],parallel_family='hybrid',attn_tp=8,dcp=8,
        status='ok',tokens_per_s_user=100,tokens_per_s_gpu=12.5)
    assert 'TP8/DCP8' in f._point_label(hybrid)
    assert f._cp_plot_frontiers([hybrid],[1])=={}
    f.write_strategy_outputs(tmp_path,[hybrid],'kimi_k3',True)
    assert (tmp_path/'pareto_frontier_original.csv').exists()
    assert list(tmp_path.glob('pareto_strategies_original_*.png'))


def test_dry_run_and_parser(tmp_path,capsys):
    assert f.main(['--model','kimi_k3','--parallel-families','hybrid','--hardware','gb300',
                  '--gpu-counts','8','--workloads','decode-8k','--dry-run',
                  '--output-dir',str(tmp_path)])==0
    assert '10 batch sweeps' in capsys.readouterr().out
    assert not (tmp_path/'raw_results.jsonl').exists()
