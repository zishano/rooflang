"""Batch enumeration and mocked scheduling only: no model simulations."""
from collections import Counter
from concurrent.futures import Future
from dataclasses import replace
import json

import pytest
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.programs.models.kimi_k3.hybrid import HybridConfig


@pytest.fixture(autouse=True)
def select():
    f._select_model('kimi_k3')
    yield
    f._select_model('dsv4_pro')


def cases(**kwargs):
    args = dict(workloads=['decode-8k'], hardware_names=['gb300'],
                gpu_counts=[8], batch_multipliers=None, parallel_families=['hybrid'])
    args.update(kwargs)
    return list(f.enumerate_cases(**args))


def test_twenty_legal_seeds():
    seeds = cases(dcp_degrees=[1,2,4,8])
    assert len(seeds) == 20
    assert Counter(len(c.pp_partition) for c in seeds) == {1:10, 2:6, 4:3, 8:1}
    assert all(c.batch_size == c.dp for c in seeds)
    for c in seeds:
        for multiple in (1, 2, 4, 16, 128):
            HybridConfig(batch=c.dp*multiple, dpa=c.dp, tp=c.attn_tp,
                         dcp=c.dcp, ep=c.ep, pp=len(c.pp_partition)).validate()


def test_default_dcp_disabled():
    seeds = cases()
    assert len(seeds) == 10
    assert Counter(len(c.pp_partition) for c in seeds) == {1:4, 2:3, 4:2, 8:1}
    assert all(c.dcp == 1 and c.batch_size == c.dp for c in seeds)


def test_finite_lists_and_caps():
    args = dict(pp_degrees=[1], attn_tp_degrees=[4], dcp_degrees=[2])
    assert [c.batch_size for c in cases(**args, max_batch_size=16)] == [2,4,8,16]
    assert cases(**args, max_batch_size=1) == []
    assert [c.batch_size for c in cases(**args, batch_multipliers=[1,3,8])] == [2,6,16]
    assert [c.batch_size for c in cases(**args, hybrid_batch_sizes=[1,2,3,8])] == [2,8]


def test_resume_fills_gap_and_obeys_oom():
    seed = cases(pp_degrees=[1], attn_tp_degrees=[8], dcp_degrees=[8])[0]
    done = {replace(seed, batch_size=b).case_id for b in (1,8)}
    assert f._pending_sweeps([seed], done, grow_batches={'hybrid'})[0][0].batch_size == 2
    done.update(replace(seed, batch_size=b).case_id for b in (2,4))
    assert f._pending_sweeps([seed], done, grow_batches={'hybrid'})[0][0].batch_size == 16
    assert not f._pending_sweeps([seed], done, {f._sweep_key(seed):16}, {'hybrid'})


@pytest.mark.parametrize('terminal_status', ['oom', 'error', 'worker_error'])
def test_scheduler_doubles_and_stops_per_strategy(tmp_path, monkeypatch, terminal_status):
    seeds = cases(pp_degrees=[1], attn_tp_degrees=[8], dcp_degrees=[1,8])
    submitted = []

    class Executor:
        def __init__(self, **kwargs): pass
        def __enter__(self): return self
        def __exit__(self, *args): return False
        def submit(self, function, case):
            submitted.append(case)
            future = Future()
            limit = 4 if case.dcp == 1 else 8
            status = terminal_status if case.batch_size >= limit else 'ok'
            if status == 'worker_error':
                future.set_exception(RuntimeError('mock worker failure'))
            else:
                future.set_result(dict(case_id=case.case_id, status=status))
            return future

    monkeypatch.setattr(f, 'ProcessPoolExecutor', Executor)
    path = tmp_path/'raw.jsonl'
    records = f._run_parallel(seeds, 2, path, set(), grow_batches={'hybrid'})
    assert [c.batch_size for c in submitted if c.dcp == 1] == [1,2,4]
    assert [c.batch_size for c in submitted if c.dcp == 8] == [1,2,4,8]
    assert len(records) == 7
    assert len([json.loads(line) for line in path.read_text().splitlines()]) == 7


def test_explicit_hybrid_list_stays_finite_in_mixed_run():
    finite = cases(pp_degrees=[1], attn_tp_degrees=[8], dcp_degrees=[1],
                   hybrid_batch_sizes=[1,8])
    legacy = replace(finite[0], parallel_family='legacy')
    pending = f._pending_sweeps([legacy, *finite], {legacy.case_id}, grow_batches={'legacy'})
    assert [[c.batch_size for c in sweep] for sweep in pending] == [[2],[1,8]]
