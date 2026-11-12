"""Read-only replay observer. Never modifies the run or its evaluator."""
import argparse, collections, csv, hashlib, inspect, json, sys, time
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--source', required=True)
ap.add_argument('--version', required=True)
ap.add_argument('--batch', type=int, required=True)
ap.add_argument('--out', required=True)
args = ap.parse_args()
sys.path.insert(0, str(Path(args.source).parent))
from rooflang.programs.experiments import find_pareto_frontier as f
from rooflang.programs.models.kimi_k3.hybrid import HybridConfig, optimize_model_hybrid_decode
from rooflang.programs.models.kimi_k3.config import FULL_ATTN_LAYERS
from rooflang.language.hardware.component import Compute
from rooflang.language.kernels.comm import CommKernel

f._select_model('kimi_k3')
started = time.time()
hw = f.build_hardware('gb300', 8)
g, layers, emb, read_input, kv_reads, output_head = f.declare_model(
    batch_size=args.batch, seq_prefill=8192, decode=True)
roles = {}
for lid, layer in enumerate(layers):
    for field, value in vars(layer).items():
        for k in value if isinstance(value, list) else [value]:
            if hasattr(k, 'inputs'):
                roles[k] = ('expert' if field == 'experts' else field)
roles.update({emb:'embedding', read_input:'read_input', output_head[0]:'output_attn_res',
              output_head[1]:'final_norm', output_head[2]:'logits', output_head[3]:'sampling'})
cfg = HybridConfig(batch=args.batch, context=8192, dcp=8, tp=8, dpa=1,
                   ep=8, pp=1, pp_partition=(93,))
g, placement, meta = optimize_model_hybrid_decode(
    g,layers,hw,emb,read_input,kv_reads,output_head,config=cfg)
result = f.Simulator(g,placement,hw,measurement_start=read_input).run()
start = result.measurement_start_us
ends = collections.defaultdict(float)
for e in result.trace:
    ends[e.kernel] = max(ends[e.kernel], e.end_us)
def ready(k):
    if k in ends: return ends[k]
    if k not in g._dag: raise ValueError('removed timing landmark '+str(roles.get(k,k)))
    ends[k] = max([start] + [ready(e.src) for e in g._in_edges(k)])
    return ends[k]
outputs, path = f._output_path_kernels(g)
output_end = max(ready(k) for k in outputs)
path = f._hybrid_stage_work(g,meta)
duration = output_end-start
metrics = f._gpu_timing_metrics(result,args.batch,1,8,path,duration,
                                (tuple(f._ordered_gpus(hw)),))
metrics.update(latency_ms=duration/1000,
               state_ready_ms=(ready(meta['state_ready'])-start)/1000,
               preload_ms=start/1000,
               peak_hbm_gb_overlapped=f._peak_memory_gb(result,'hbm'),
               kernel_count=len(g.kernels))
metrics['equivalent_projected_period_ms']=1000/metrics['tokens_per_s_user_overlapped']
read_done=ready(read_input)
first=ready(layers[0].bridge)
sample=output_head[-1]
if output_head[1] in g._dag:
    final_norm=output_head[1]
    final_first=output_head[0]
else:
    queue=[sample];seen=set();final_norm=None
    while queue:
        k=queue.pop(0)
        if k in seen:continue
        seen.add(k)
        if getattr(k,'label','')=='attnres_norm_bundle':
            final_norm=k;break
        queue.extend(e.src for e in g._in_edges(k) if e.mapping)
    assert final_norm is not None
    final_first=final_norm
last_hidden=max(ready(e.src) for e in g._in_edges(final_first))
segments=[dict(layer=-1,kind='input_read',ms=(read_done-start)/1000),
          dict(layer=-1,kind='embedding',ms=(first-read_done)/1000)]
for lid, layer in enumerate(layers):
    a=ready(layer.bridge); b=ready(layer.ffn_bridge)
    c=ready(layers[lid+1].bridge) if lid<92 else last_hidden
    segments += [dict(layer=lid,kind='MLA' if lid in FULL_ATTN_LAYERS else 'KDA',
                      start_ms=(a-start)/1000,end_ms=(b-start)/1000,ms=(b-a)/1000),
                 dict(layer=lid,kind='dense_FFN' if lid==0 else 'MoE',
                      start_ms=(b-start)/1000,end_ms=(c-start)/1000,ms=(c-b)/1000)]
norm_done=ready(final_norm)
logits_done=max(ready(e.src) for e in g._in_edges(sample) if e.mapping)
sample_done=ready(sample)
segments += [dict(layer=-1,kind='final_norm',ms=(norm_done-last_hidden)/1000),
             dict(layer=-1,kind='logits',ms=(logits_done-norm_done)/1000),
             dict(layer=-1,kind='sampling',ms=(sample_done-logits_done)/1000),
             dict(layer=-1,kind='state_tail',ms=(output_end-sample_done)/1000)]
assert abs(sum(x['ms'] for x in segments)-metrics['latency_ms'])<1e-8
assert all(x['ms']>=-1e-8 for x in segments)
groups=collections.defaultdict(lambda:dict(count=0,elapsed_ms=0.,local_ms=0.,
               compute_service_ms=0.,memory_service_ms=0.,network_elapsed_ms=0.,
               exposed_network_ms=0.,first_ms=float('inf'),last_ms=0.))
devs=collections.defaultdict(lambda:dict(local_ms=0.,exposed_network_ms=0.,
                              first_ms=float('inf'),last_ms=0.))
for e in result.trace:
    if e.end_us<=start or not isinstance(e.device,Compute) or e.device.kind!='gpu':continue
    k=e.kernel;label=getattr(k,'label',None) or roles.get(k,type(k).__name__)
    lid=getattr(k,'layer_id',None)
    lid=lid if isinstance(lid,int) else -1
    key=(lid,label,e.device.name)
    x=groups[key];x['count']+=1
    s=max(start,e.start_us);end=e.end_us
    local=max(0,min(end,e.start_us+e.local_elapsed_time_us)-s)
    net=max(0,min(end,e.start_us+e.network_elapsed_time_us)-s)
    for name,v in [('elapsed_ms',end-s),('local_ms',local),
                   ('compute_service_ms',e.compute_time_us),('memory_service_ms',e.memory_time_us),
                   ('network_elapsed_ms',net),('exposed_network_ms',max(0,net-local))]:x[name]+=v/1000
    x['first_ms']=min(x['first_ms'],(s-start)/1000);x['last_ms']=max(x['last_ms'],(end-start)/1000)
    if k in path:
        d=devs[e.device.name];d['local_ms']+=local/1000;d['exposed_network_ms']+=max(0,net-local)/1000
        d['first_ms']=min(d['first_ms'],(s-start)/1000);d['last_ms']=max(d['last_ms'],(end-start)/1000)
for d in devs.values():
    d['span_ms']=d['last_ms']-d['first_ms']
    d['overlap_removed_ms']=min(d['local_ms'],d['exposed_network_ms'])
    d['projected_end_ms']=d['last_ms']-d['overlap_removed_ms']
    d['bubble_ms']=d['span_ms']-d['local_ms']-d['exposed_network_ms']
labels=collections.Counter(getattr(k,'label',None) or roles.get(k,type(k).__name__) for k in g.kernels)
weight_load=collections.defaultdict(float)
for k in g.kernels:
    if k not in placement._mapping:continue
    dev=placement.get_kernel_device(k).device.name
    weight_load[dev]+=float(k.weight_bytes)*float(k.weight_read_fraction)
out=Path(args.out)/f'{args.version}_B{args.batch}';out.mkdir(parents=True,exist_ok=True)
aggregate=[dict(layer=lid,label=label,device=dev,**values) for (lid,label,dev),values in sorted(groups.items())]
with (out/'operator_aggregates.csv').open('w',newline='') as h:
    w=csv.DictWriter(h,fieldnames=list(aggregate[0]));w.writeheader();w.writerows(aggregate)
with (out/'layer_timeline.csv').open('w',newline='') as h:
    w=csv.DictWriter(h,fieldnames=['layer','kind','start_ms','end_ms','ms']);w.writeheader();w.writerows(segments)
for selected in (1,3):
    spans=[x for x in segments if x['layer']==selected]
    lo=min(x['start_ms'] for x in spans)*1000+start
    hi=max(x['end_ms'] for x in spans)*1000+start
    events=[]
    for e in result.trace:
        if not isinstance(e.device,Compute) or e.device.kind!='gpu':continue
        if e.end_us<=lo or e.start_us>=hi:continue
        ct,mt=e.compute_time_us,e.memory_time_us
        dur=e.end_us-e.start_us
        assert abs(e.local_elapsed_time_us-max(ct,mt))<1e-6
        net=max(dur-max(ct,mt),0)
        assert abs(ct+max(mt-ct,0)+net-dur)<1e-6
        k=e.kernel
        events.append(dict(device=e.device.name,stream=e.stream,
          kernel_layer=getattr(k,'layer_id',None),
          label=getattr(k,'label',None) or roles.get(k,type(k).__name__),
          operator=type(k).__name__,start_us=e.start_us-lo,end_us=e.end_us-lo,
          duration_us=dur,compute_us=ct,hbm_us=mt,hbm_exposed_us=max(mt-ct,0),
          network_base_us=e.network_time_us,network_elapsed_us=e.network_elapsed_time_us,
          network_exposed_us=net,weight_read_bytes=float(k.loaded_weight_bytes),
          input_bytes=float(k.input_bytes),output_bytes=float(k.output_bytes),
          clipped_by_window=e.start_us<lo or e.end_us>hi,bound=e.bound.value))
    with (out/f'layer_{selected}_events.csv').open('w',newline='') as h:
        w=csv.DictWriter(h,fieldnames=list(events[0]));w.writeheader();w.writerows(events)
totals=collections.defaultdict(float)
for row in segments:totals[row['kind']]+=row['ms']
metadata={}
for key in ['contract','local_bundle_counts','history_bundle_counts','residual_tile_counts',
            'mla_gate_tile_count','routing_tile_counts','physical_block_rotation_ledger',
            'distributed_norm_ledger','communication_reuse_ledger']:
    v=meta.get(key,'unavailable');metadata[key]=len(v) if isinstance(v,list) else v
summary=dict(version=args.version,batch=args.batch,source=args.source,metrics=metrics,
    endpoint_segments_ms=dict(totals),devices=dict(devs),labels=dict(labels),
    weight_read_bytes_by_gpu=dict(weight_load),optimization_metadata=metadata,
    source_fingerprint=f.evaluation_manifest()['source_fingerprint'],wall_s=time.time()-started,
    methodology='Exact hidden-ready milestones; per-layer attention/FFN intervals partition Original latency. Resource service sums are separate diagnostics, not critical-path attribution. Preload excluded.')
(out/'summary.json').write_text(json.dumps(summary,indent=2))
print(json.dumps({k:summary[k] for k in ['version','batch','metrics','endpoint_segments_ms','optimization_metadata','wall_s']},ensure_ascii=False),flush=True)
