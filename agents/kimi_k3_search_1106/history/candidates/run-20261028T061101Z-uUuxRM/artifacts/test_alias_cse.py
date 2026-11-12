from rooflang.language.graph import ComputeGraph
from rooflang.language.tensor import Tensor
from rooflang.language.kernels.kernel import Kernel
from rooflang.language.kernels.identity import Spawn
from rooflang.language.kernels.comm import AllGather
from rooflang.programs.models.kimi_k3.optimization import _deduplicate_alias_allgathers

def graph():
 g=ComputeGraph();fans=[]
 for i in range(2):
  k=Kernel(outputs={'x':Tensor('bf16',(1,2))});g.add_kernel(k)
  s=Spawn(2);s.inputs={'x':Tensor('bf16',(1,2))};s.outputs={p:Tensor('bf16',(1,2)) for p in ('a','b')};g.add_kernel(s);g.add_data_edge(k,s,{'x':'x'});fans.append(s)
 gathers=[];sinks=[]
 for port in ('a','b'):
  a=AllGather(8,2);a.inputs={f'i{i}':Tensor('bf16',(1,2)) for i in range(2)};a.outputs={f'o{i}':Tensor('bf16',(2,2)) for i in range(2)};g.add_kernel(a)
  for i,s in enumerate(fans):g.add_data_edge(s,a,{port:f'i{i}'})
  
  for rank in range(2):
   k=Kernel(inputs={'x':Tensor('bf16',(2,2))});g.add_kernel(k);g.add_data_edge(a,k,{f'o{rank}':'x'});sinks.append(k)
  gathers.append(a)
 return g,gathers,sinks

def test_alias_collective_reuse_preserves_all_consumers_and_controls():
 g,a,sinks=graph();control=Kernel();g.add_kernel(control);g.add_control_edge(a[1],control)
 _deduplicate_alias_allgathers(g)
 assert a[0] in g.kernels and a[1] not in g.kernels
 assert all(isinstance(g._in_edges(k)[0].src,Spawn) and g._in_edges(g._in_edges(k)[0].src)[0].src is a[0] for k in sinks)
 assert g._dag.has_edge(a[0],control)
 g.validate()

def test_distinct_ordering_predecessor_prevents_reuse():
 g,a,sinks=graph();control=Kernel();g.add_kernel(control);g.add_control_edge(control,a[1]);_deduplicate_alias_allgathers(g)
 assert all(k in g.kernels for k in a);g.validate()

def test_distinct_values_are_not_merged():
 g,a,sinks=graph();s=next(iter(g._dag.predecessors(a[1])));s.outputs['b']=Tensor('bf16',(1,2))
 # A producer without alias semantics has distinct output values even with equal shapes.
 s.__class__=Kernel
 _deduplicate_alias_allgathers(g)
 assert all(k in g.kernels for k in a);g.validate()
