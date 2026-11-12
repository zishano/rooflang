import sys,json,collections
sys.path.insert(0,'/workspace')
from rooflang.programs.models.kimi_k3 import model
from rooflang.language.kernels.forward import KimiK3DeltaAttn,KimiK3DeltaAttnStateStore,KimiK3MlaAttn
from rooflang.runtime.simulator import Simulator
from rooflang.programs.models.kimi_k3.config import TOPK,N_EXPERTS
B=8;g,l,e,r,k,o=model.declare_model(batch_size=B,seq_prefill=8192,decode=True)
experts={a for layer in l for a in layer.experts};total=collections.defaultdict(float);by=collections.defaultdict(lambda:collections.defaultdict(float))
for a in g.kernels:
 t=by[type(a).__name__]
 for d,fl in (a.flops_by_dtype or {Simulator._infer_dtype(a):a.flops}).items():total['flops_'+d]+=float(fl)/B
 for dest in [total,t]:
  dest['expert_weight_bytes' if a in experts else 'other_weight_bytes']+=float(sum(v.size_bytes for v in a.weights.values()))
  dest['input_bytes_per_user']+=float(a.input_bytes)/B;dest['output_bytes_per_user']+=float(a.output_bytes)/B
 if isinstance(a,(KimiK3DeltaAttn,KimiK3MlaAttn)):
  for port in ['kv','state','conv_state']:
   if port in a.inputs:total['persistent_read_bytes_per_user']+=float(a.inputs[port].size_bytes)/B
 if isinstance(a,KimiK3DeltaAttnStateStore):total['persistent_write_bytes_per_user']+=float(sum(t.size_bytes for t in a.outputs.values()))/B
json.dump({'totals':total,'by_type':by},open('/workspace/artifacts/cost_envelope.json','w'),indent=2)
for b in [8,16,32,64,128,256,512,1024,2048,4096]:
 weight=total['expert_weight_bytes']*min(1,b*TOPK/N_EXPERTS)+total['other_weight_bytes']
 mem_us=(weight+b*(total['persistent_read_bytes_per_user']+total['persistent_write_bytes_per_user']))/(8*8e6)
 ct_us=sum(total.get('flops_'+d,0)*b/(8*peak*1e6) for d,peak in [('fp4',15000),('fp8',5000),('bf16',2500),('fp32',1250)])
 print('B',b,'weight_GB',weight/1e9,'universal_mem_us',mem_us,'universal_ct_us',ct_us,'upper_x',1e6/max(mem_us,ct_us),'upper_y',b/8*1e6/max(mem_us,ct_us),flush=True)
