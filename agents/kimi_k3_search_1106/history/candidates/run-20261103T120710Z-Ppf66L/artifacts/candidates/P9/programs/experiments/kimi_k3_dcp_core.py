"""Bounded single-case MLA core simulation; emits JSON to stdout only."""
import argparse
import hashlib
import json
from pathlib import Path
import time

from rooflang.programs.models.kimi_k3.dcp import build_mla_core
from rooflang.runtime.simulator import Simulator


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--context',type=int,required=True)
    parser.add_argument('--dcp',type=int,choices=(1,8),required=True)
    args=parser.parse_args()
    wall=time.perf_counter()
    core=build_mla_core(args.context,args.dcp)
    result=Simulator(core.graph,core.placement,core.hardware,measurement_start=core.start).run()
    end=max(e.end_us for e in result.trace if e.kernel in core.finishes)
    trace=[dict(label=getattr(e.kernel,'label',type(e.kernel).__name__),
                device=e.device.name,start_us=e.start_us,end_us=e.end_us,
                flops=e.kernel.flops,local_us=e.local_elapsed_time_us,network_us=e.network_elapsed_time_us)
           for e in result.trace]
    root=Path(__file__).resolve().parents[2]
    paths=['programs/models/kimi_k3/dcp.py','programs/presets/gb300.py','runtime/simulator.py',
           'language/kernels/comm.py','programs/experiments/kimi_k3_dcp_core.py']
    print(json.dumps(dict(**core.metadata,status='ok',preload_us=result.measurement_start_us,
                         output_latency_us=end-result.measurement_start_us,
                         completion_latency_us=result.measured_time_us,
                         post_output_us=result.total_time_us-end,
                         peak_hbm_bytes={m.name:v for m,v in result.peak_memory.items() if m.kind=='hbm'},
                         trace=trace,source_hashes={p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths},
                         wall_time_s=time.perf_counter()-wall),ensure_ascii=False))


if __name__=='__main__':main()
