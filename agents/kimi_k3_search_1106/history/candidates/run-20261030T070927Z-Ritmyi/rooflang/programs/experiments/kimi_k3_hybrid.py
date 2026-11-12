"""Bounded Kimi hybrid integration case with stage-local EP. No search."""
import argparse
from collections import Counter,defaultdict
from dataclasses import asdict
import gzip
import hashlib
import importlib.metadata
import json
from pathlib import Path
import sys
import time
import traceback
from unittest.mock import patch

from rooflang.programs.models.kimi_k3 import model
from rooflang.programs.models.kimi_k3.hybrid import HybridConfig,optimize_model_hybrid_decode
from rooflang.programs.models.kimi_k3.optimization import optimize_model_cluster_decode
from rooflang.programs.presets.gb300 import GB300Cluster
from rooflang.language.kernels.forward import Sampling
from rooflang.programs.experiments.find_pareto_frontier import _output_path_kernels,_gpu_timing_totals_us
from rooflang.runtime.simulator import Simulator,OOMError


ROOT=Path(__file__).resolve().parents[2]
ARTIFACTS=ROOT/'plan/方案A_分阶段执行/artifacts/04'


def dump(path,value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2,default=float)+'\n')


def provenance():
    paths=['programs/models/kimi_k3/'+f for f in
           ('model.py','config.py','optimization.py','dcp.py','kda_tp.py','hybrid.py','mla_parallel.py')]
    paths+=['runtime/simulator.py','language/kernels/forward.py','language/kernels/comm.py',
            'programs/presets/gb300.py','programs/experiments/find_pareto_frontier.py',
            'programs/experiments/kimi_k3_hybrid.py']
    hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}
    migrations=[]
    for stage in ('02','03'):
        h=json.loads((ROOT/f'plan/方案A_分阶段执行/artifacts/{stage}/handoff.json').read_text())
        if h['status']!='PASS' or not h['next_stage_allowed']:raise ValueError('prior stage not PASS')
        for p,want in h['source_hashes'].items():
            if hashlib.sha256((ROOT/p).read_bytes()).hexdigest()!=want:
                if p=='programs/models/kimi_k3/kda_tp.py':
                    migrations.append({'stage':stage,'file':p,'reason':'hybrid-v2 TP2/TP4 support',
                                       'old_sha256':want,'new_sha256':hashes[p]})
                else:raise ValueError(f'frozen stage{stage} source changed: {p}')
    return {'source_hashes':hashes,'prior_stage_migrations':migrations,
            'layout_version':'hybrid-v3','python':sys.version,'executable':sys.executable,
            'dependencies':{d:importlib.metadata.version(d) for d in ('numpy','networkx','pytest')},
            'argv':sys.argv,'seed':None,'routing':'approximate_balanced_routing',
            'cache':'snapshot historical context; current KV generation counted, no append',
            'timing':'Simulator read_input start; token=Sampling, state=completion barrier; original includes terminal KV sinks; overlapped is ideal bound'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode',choices=('hybrid','dpa'),required=True)
    parser.add_argument('--batch',type=int,required=True)
    parser.add_argument('--context',type=int,required=True)
    parser.add_argument('--dcp',type=int,choices=(1,2,4,8),default=1)
    parser.add_argument('--attn-tp',type=int,choices=(1,2,4,8),default=8)
    parser.add_argument('--pp',type=int,choices=(1,2,4,8),default=1)
    parser.add_argument('--layers',type=int,choices=(4,13,93),default=93,
                        help='4/13 are labelled fixtures, not full model results')
    parser.add_argument('--run-id',required=True)
    args=parser.parse_args()
    if not args.run_id.replace('-','').replace('_','').isalnum():parser.error('invalid run-id')
    if args.mode=='dpa' and (args.batch!=8 or args.dcp!=1 or args.pp!=1):parser.error('this DPA baseline requires B8/C1/PP1')
    if args.context<1:parser.error('context must be positive')
    config=HybridConfig(batch=args.batch,context=args.context,dcp=args.dcp,
                        tp=args.attn_tp,dpa=(8//args.pp)//args.attn_tp,pp=args.pp,ep=8//args.pp)
    config.validate()
    manifest=provenance()
    out=ARTIFACTS/'runs'/args.run_id
    out.mkdir(parents=True,exist_ok=False)
    dump(out/'manifest.json',manifest)
    record={'run_id':args.run_id,'mode':args.mode,'batch':args.batch,'context':args.context,
            'dcp':args.dcp if args.mode=='hybrid' else None,'layers':args.layers,
            'full_model':args.layers==93,'status':'started','config':asdict(config) if args.mode=='hybrid'
            else {'cp':1,'dp':8,'ep':8,'pp':1},'routing':'approximate_balanced_routing'}
    dump(out/'record.json',record)
    wall=time.perf_counter()
    try:
        hw=GB300Cluster(nvl_scope=8,n_nodes=1)
        # Fixture count is scoped to construction; production config file unchanged.
        with patch.object(model,'N_LAYERS',args.layers):
            g,layers,emb,reader,cache_reads,head=model.declare_model(
                batch_size=args.batch,seq_prefill=args.context,decode=True)
        declared_weight=sum(k.weight_bytes for k in g.kernels)
        types=Counter('KDA' if l.is_kda else 'MLA' for l in layers)
        if args.mode=='hybrid':
            g,p,meta=optimize_model_hybrid_decode(g,layers,hw,emb,reader,cache_reads,head,config=config)
        else:
            g,p=optimize_model_cluster_decode(g,layers,hw,emb,reader,cache_reads,head,
                 seq_prefill=args.context,cp=1,dp=8,ep=8,pp_partition=[args.layers],n_gpus=8)
            meta={}
        physical={};kernel_weights=0
        for k in g.kernels:
            for port,t in k.weights.items():
                m=p.get_tensor_memory(t)
                key=(m.name,t.weight_id if t.weight_id is not None else id(t))
                if key in physical and physical[key]!=t.size_bytes:raise ValueError('weight alias size mismatch')
                physical[key]=t.size_bytes
                kernel_weights+=t.size_bytes
        per_memory=defaultdict(float)
        for (m,_),v in physical.items():per_memory[m]+=v
        expected_weight=declared_weight
        if args.mode=='hybrid':
            expected_weight+=sum(r['replaced_weight_bytes']*(config.dpa-1) for r in meta['layer_records'])
        if args.mode=='hybrid' and sum(physical.values())!=expected_weight:
            raise ValueError('integrated global physical weight bytes differ from declaration')
        costs={'declared_weight_bytes':declared_weight,'expected_replicated_weight_bytes':expected_weight,
               'physical_weight_bytes':sum(physical.values()),
               'physical_weights_by_memory':dict(per_memory),'kernel_weight_bytes_with_references':kernel_weights,
               'layer_types':dict(types),'kernel_count':len(g.kernels),
               'flops':sum(k.flops for k in g.kernels),'layer_records':meta.get('layer_records',[])}
        dump(out/'costs.json',costs)
        record.update(graph_valid=True,placement_valid=True,kernel_count=len(g.kernels),layer_types=dict(types))
        print(json.dumps({'run_id':args.run_id,'event':'simulation_start','kernels':len(g.kernels)}),flush=True)
        result=Simulator(g,p,hw,measurement_start=reader).run()
        outputs,path=_output_path_kernels(g)
        output_end=max(e.end_us for e in result.trace if e.kernel in outputs)
        samples={k for k in g.kernels if isinstance(k,Sampling)}
        token_end=max(e.end_us for e in result.trace if e.kernel in samples)
        if args.mode=='hybrid':
            state_end=max(e.end_us for e in result.trace if e.kernel is meta['state_ready'])
            for hold in meta['holds']:
                if not any(e.kernel is hold and e.end_us<=state_end+1e-6 for e in result.trace):
                    raise ValueError('missing state lifetime completion')
        else:state_end=result.total_time_us
        gpu=sorted((n for n in hw.nodes if getattr(n,'kind',None)=='gpu'),key=lambda n:n.name)
        stage_devices=[gpu[s*(8//args.pp):(s+1)*(8//args.pp)] for s in range(args.pp)]
        elapsed,compute,communication,overlapped,active=_gpu_timing_totals_us(result,8,path,stage_devices)
        record.update(status='ok',preload_us=result.measurement_start_us,
            original_latency_us=output_end-result.measurement_start_us,
            token_ready_us=token_end-result.measurement_start_us,
            state_ready_us=state_end-result.measurement_start_us,
            elapsed_us=elapsed/8*args.pp,ideal_overlapped_us=overlapped/8*args.pp,
            post_output_us=result.total_time_us-output_end,
            peak_memory_bytes={m.name:v for m,v in result.peak_memory.items()},
            tokens_per_s=args.batch/((token_end-result.measurement_start_us)/1e6),
            state_ready_tokens_per_s=args.batch/((state_end-result.measurement_start_us)/1e6))
        with gzip.open(out/'trace.jsonl.gz','wt') as f:
            for e in result.trace:
                f.write(json.dumps({'label':getattr(e.kernel,'label',type(e.kernel).__name__),
                    'layer':getattr(e.kernel,'layer_id',None),'device':e.device.name,'stream':e.stream,
                    'start_us':e.start_us,'end_us':e.end_us,'local_us':e.local_elapsed_time_us,
                    'network_us':e.network_elapsed_time_us,'flops':float(e.kernel.flops)})+'\n')
    except OOMError as error:
        record.update(status='oom',error=str(error),memory=error.memory.name,
                      used_bytes=error.used_bytes,capacity_bytes=error.capacity_bytes)
    except Exception as error:
        record.update(status='error',error=repr(error))
        (out/'error.log').write_text(traceback.format_exc())
    finally:
        record['wall_time_s']=time.perf_counter()-wall
        dump(out/'record.json',record)
        print(json.dumps(record,ensure_ascii=False),flush=True)
    if record['status']=='error':raise SystemExit(1)


if __name__=='__main__':main()
