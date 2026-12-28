"""Export optimized ComputeGraph, including every layer edge and tensor port."""
import argparse, json, runpy, sys, collections
from pathlib import Path
import networkx as nx

p=argparse.ArgumentParser()
p.add_argument('--batch',type=int,required=True)
p.add_argument('--source',required=True)
a=p.parse_args()
base=Path(__file__).resolve().parent
sys.argv=['collect.py','--source',a.source,'--version','h38','--batch',str(a.batch),'--out',str(base/'data')]
env=runpy.run_path(str(base/'collect.py'))
g=env['g'];placement=env['placement'];layers=env['layers'];roles=env['roles']
ordered=list(nx.topological_sort(g._dag));ids={k:f'k{i:06d}' for i,k in enumerate(ordered)}
trace=collections.defaultdict(list)
for e in env['result'].trace:
    trace[e.kernel].append(dict(device=e.device.name,start_us=e.start_us-env['start'],end_us=e.end_us-env['start'],
       compute_us=e.compute_time_us,hbm_us=e.memory_time_us,network_us=e.network_elapsed_time_us))
def tensor(t):
    m=placement.get_tensor_memory(t)
    return dict(shape=[float(x) if not isinstance(x,int) else x for x in t.shape],dtype=str(t.dtype),bytes=float(t.size_bytes),weight_id=getattr(t,'weight_id',None),memory=m.name if m else None)
def node(k,expert=False):
    ass=placement._mapping.get(k)
    return dict(id=ids[k],label=getattr(k,'label',None) or roles.get(k,type(k).__name__),operator=type(k).__name__,
       layer=getattr(k,'layer_id',None),device=ass.device.name if ass else None,stream=ass.stream if ass else None,
       expert=expert,inputs={n:tensor(t) for n,t in k.inputs.items()},outputs={n:tensor(t) for n,t in k.outputs.items()},
       weights={n:tensor(t) for n,t in k.weights.items()},flops=float(k.flops),flops_by_dtype=k.flops_by_dtype,
       weight_read_fraction=float(k.weight_read_fraction),loaded_weight_bytes=float(k.loaded_weight_bytes),trace=trace[k])
out=base/'actual_graph';out.mkdir(exist_ok=True)
for lid in [1,3]:
    layer=layers[lid]
    selected={k for k in ordered if getattr(k,'layer_id',None)==lid}
    # Include graph vertices on real layer input -> next hidden paths even if
    # an optimization helper omitted layer_id; preserve state branches by tag.
    selected |= (nx.descendants(g._dag,layer.bridge)&nx.ancestors(g._dag,layers[lid+1].bridge))
    selected.add(layer.bridge)
    experts=set(layer.experts)&selected
    boundary=set();edges=[]
    for k in ordered:
        for e in g._out_edges(k):
            if e.src not in selected and e.dst not in selected:continue
            boundary.update({e.src,e.dst}-selected)
            edges.append(dict(source=ids[e.src],target=ids[e.dst],mapping=dict(e.mapping),control=not bool(e.mapping)))
    nodes=[]
    for k in ordered:
        if k in selected or k in boundary:
            n=node(k,k in experts);n['boundary']=k in boundary;nodes.append(n)
    d=dict(batch=a.batch,layer=lid,source_fingerprint=env['summary']['source_fingerprint'],
      config='GB300x8 decode-8k ATP8 DCP8 EP8 PP1 [93]',nodes=nodes,edges=edges,
      scope='Actual optimized layer vertices plus one-hop external boundary vertices. No mathematical expansion of fused kernels.',
      node_count=len(selected),boundary_count=len(boundary),expert_count=len(experts))
    (out/f'B{a.batch}_L{lid}.json').write_text(json.dumps(d,ensure_ascii=False,indent=2,default=str))
    print('Exported',a.batch,lid,len(selected),len(boundary),len(experts),len(edges),flush=True)
