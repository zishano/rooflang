"""One bounded KDA unit cost simulation; JSON stdout, no full-model execution."""
import argparse
import hashlib
import json
from pathlib import Path
import time

from rooflang.programs.models.kimi_k3.kda_tp import build_kda_tp
from rooflang.runtime.simulator import Simulator


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tp',type=int,choices=(1,8),default=8)
    parser.add_argument('--steps',type=int,choices=(1,2),default=2)
    args=parser.parse_args()
    wall=time.perf_counter()
    core=build_kda_tp(args.tp,args.steps)
    result=Simulator(core.graph,core.placement,core.hardware,measurement_start=core.start).run()
    def end(k):
        return max(e.end_us for e in result.trace if e.kernel is k)
    steps=[{'step':s,'start_us':end(core.step_starts[s]),
            'output_ready_us':end(core.outputs[s]),'state_ready_us':end(core.ready[s]),
            'output_latency_us':end(core.outputs[s])-end(core.step_starts[s]),
            'state_ready_latency_us':end(core.ready[s])-end(core.step_starts[s])}
           for s in range(args.steps)]
    root=Path(__file__).resolve().parents[2]
    paths=['programs/models/kimi_k3/kda_tp.py','programs/models/kimi_k3/dcp.py',
           'programs/models/kimi_k3/model.py','programs/models/kimi_k3/config.py',
           'language/kernels/forward.py','language/kernels/comm.py','language/utils.py',
           'programs/presets/gb300.py','runtime/simulator.py',
           'programs/experiments/kimi_k3_kda_tp.py']
    print(json.dumps({**core.metadata,'status':'ok','preload_us':result.measurement_start_us,
                      'completion_latency_us':result.measured_time_us,'step_timings':steps,
                      'peak_hbm_bytes':{m.name:v for m,v in result.peak_memory.items() if m.kind=='hbm'},
                      'trace':[{'label':getattr(e.kernel,'label',type(e.kernel).__name__),
                                'step':getattr(e.kernel,'step',None),'rank':getattr(e.kernel,'rank',None),
                                'device':e.device.name,'start_us':e.start_us,'end_us':e.end_us,
                                'flops':e.kernel.flops,'local_us':e.local_elapsed_time_us,
                                'network_us':e.network_elapsed_time_us} for e in result.trace],
                      'source_hashes':{p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths},
                      'wall_time_s':time.perf_counter()-wall}))


if __name__=='__main__':
    main()
