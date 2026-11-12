# Copyright (c) 2026 Ziyue Yang
# Licensed under the MIT License.

"""Search and plot DSV4 Pro throughput/latency Pareto frontiers.

The two maximized Pareto metrics are:

* tokens/s/GPU: aggregate token throughput divided by the physical GPU count;
* tokens/s/user: one user's token throughput (S / TTFT for prefill and
  1 / TPOT for one-step decode).

Each successful point also records pipeline-steady-state tokens/s/user and
tokens/s/GPU variants.  A GPU's active span runs from its first measured
kernel through its final kernel, excluding leading and trailing idle time.
Each pipeline stage runs from its earliest GPU start through its latest GPU
completion, and the pipeline cycle is set by the slowest stage.  Compute time
is each kernel's
elapsed local compute/memory path after resource contention; communication
time is only the elapsed network path exposed beyond that local path.  The
ratios use the full GPU pool over one slowest-stage cycle, so PP imbalance is
reported as bubble.  Ideal-overlap variants additionally hide, independently
on each GPU, the shorter of total compute and exposed communication time
before selecting the slowest stage.

The simulator executes and accounts for one batch.  Memory feasibility for
the derived elapsed and ideal-overlap frontiers uses the same KV concurrency:
prefill uses one copy and decode uses ``PP`` concurrent copies.  Ideal overlap
does not represent multi-batch overlap or double buffering.  It assumes that
each kernel's data can be divided finely enough for local compute/memory work
and exposed communication to overlap as a dataflow, for example at tile
granularity.  Only the tagged KV-cache footprint is replicated; weights and
activations keep their simulated peak usage.

Each simulation is an independent process.  Results are appended to JSONL as
they finish, so an interrupted search can resume without repeating completed
cases.  Cases with the same workload, hardware, GPU count, and parallel
configuration form a sweep: batches run in ascending order, and the first
baseline OOM skips all larger batches in that sweep.  Independent sweeps
remain parallel up to the requested worker limit.

CSV files retain separate original, elapsed, and ideal-overlap frontiers.  A
plot combines the feasible points from all three timing/memory projections and
finds one frontier over the combined candidates.
"""

from __future__ import annotations

import argparse
import hashlib
import csv
import json
import math
import multiprocessing
import os
import time
from collections import deque
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from dataclasses import asdict, dataclass, replace
from pathlib import Path
from typing import Iterable, Iterator, Sequence

from rooflang.language.hardware.component import Compute, Memory
from rooflang.language.kernels.forward import Nop, Sampling
from rooflang.programs.models import MODEL_NAMES, load_model
from rooflang.programs.presets.ascend950dt import Ascend950DTCluster
from rooflang.programs.presets.b300 import B300Cluster
from rooflang.programs.presets.gb300 import GB300Cluster
from rooflang.programs.presets.gh200 import GH200Cluster
from rooflang.programs.presets.h200 import H200Cluster
from rooflang.programs.presets.rtx6000d import RTX6000DCluster
from rooflang.runtime.simulator import OOMError, Simulator


_MODEL_NAME = None
EVALUATION_VERSION = 'hybrid-audit-v1'


def evaluation_manifest():
    root = Path(__file__).resolve().parents[2]
    paths = []
    for directory in ('language', 'runtime', 'programs/presets',
                      f'programs/models/{_MODEL_NAME}', 'programs/experiments'):
        paths.extend((root / directory).rglob('*.py'))
    hashes = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in sorted(paths)}
    digest = hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest()
    return {'evaluation_version': EVALUATION_VERSION, 'source_fingerprint': digest,
            'source_hashes': hashes, 'model': _MODEL_NAME}


def _check_run_manifest(output_dir, existing):
    path = output_dir / 'evaluation_manifest.json'
    expected = evaluation_manifest()
    if existing:
        if not path.exists() or json.loads(path.read_text()) != expected:
            raise ValueError('Evaluation/source changed or unversioned results; use a fresh --output-dir')
        if any(r.get('source_fingerprint') != expected['source_fingerprint'] for r in existing):
            raise ValueError('Mixed source fingerprints; use a fresh --output-dir')
    path.write_text(json.dumps(expected, indent=2, sort_keys=True) + '\n')


def _hybrid_stage_work(graph, meta):
    """Useful stage work only; persistence waits are not stage service work.

Include state writes and current-KV generation, exclude preloads and pure
completion/retention nodes. Actual scheduling and original latency unchanged.
"""
    from rooflang.programs.models.kimi_k3.dcp import KeepAlive
    preloads = set(meta['preloads'])
    return {k for k in graph.kernels if k not in preloads
            and not isinstance(k, KeepAlive)
            and not (isinstance(k, Nop) and not k.outputs)}


def _select_model(name):
    """Load the model API used by this process."""
    global _MODEL_NAME
    global COMPRESS_RATIOS, N_EXPERTS, N_LAYERS, WINDOW
    global declare_model
    global optimize_model_cluster_decode, optimize_model_cluster_prefill

    model = load_model(name)
    _MODEL_NAME = name
    COMPRESS_RATIOS = getattr(model, "COMPRESS_RATIOS", ())
    N_EXPERTS = model.N_EXPERTS
    N_LAYERS = model.N_LAYERS
    WINDOW = getattr(model, "WINDOW", None)
    declare_model = model.declare_model
    optimize_model_cluster_decode = model.optimize_model_cluster_decode
    optimize_model_cluster_prefill = model.optimize_model_cluster_prefill

WORKLOADS = {
    "prefill-8k": ("prefill", 8192),
    "decode-8k": ("decode", 8192),
    "prefill-16k": ("prefill", 16384),
    "decode-16k": ("decode", 16384),
    "prefill-32k": ("prefill", 32768),
    "decode-32k": ("decode", 32768),
    "prefill-64k": ("prefill", 65536),
    "decode-64k": ("decode", 65536),
    "prefill-128k": ("prefill", 131072),
    "decode-128k": ("decode", 131072),
    "prefill-256k": ("prefill", 262144),
    "decode-256k": ("decode", 262144),
    "prefill-1m": ("prefill", 1048576),
    "decode-1m": ("decode", 1048576),
}
HARDWARE_NAMES = (
    "h200", "gh200", "b300", "gb300", "ascend950dt", "rtx6000d",
)
GPU_COUNTS = (8, 16, 32, 64, 128, 256, 512)
THROUGHPUT_METRICS = {
    "original": ("tokens_per_s_user", "tokens_per_s_gpu"),
    "elapsed": (
        "tokens_per_s_user_elapsed", "tokens_per_s_gpu_elapsed"),
    "overlapped": (
        "tokens_per_s_user_overlapped", "tokens_per_s_gpu_overlapped"),
}
MEMORY_FEASIBILITY_FIELDS = {
    "original": None,
    "elapsed": "memory_feasible_elapsed",
    "overlapped": "memory_feasible_overlapped",
}
_PLOT_USER_METRIC = "_plot_tokens_per_s_user"
_PLOT_GPU_METRIC = "_plot_tokens_per_s_gpu"


@dataclass(frozen=True)
class ParallelConfig:
    cp: int
    dp: int
    ep: int
    pp_partition: tuple[int, ...]

    @property
    def pp(self) -> int:
        return len(self.pp_partition)


@dataclass(frozen=True)
class Case:
    workload: str
    hardware: str
    n_gpus: int
    batch_size: int
    cp: int
    dp: int
    ep: int
    pp_partition: tuple[int, ...]
    parallel_family: str = "legacy"
    attn_tp: int = 1
    dcp: int = 1
    expert_tp: bool = False
    projection_tp: bool = False

    @property
    def case_id(self) -> str:
        partition = "-".join(map(str, self.pp_partition))
        legacy_id = (
            f"{self.workload}:{self.hardware}:g{self.n_gpus}:"
            f"b{self.batch_size}:cp{self.cp}:dp{self.dp}:ep{self.ep}:"
            f"pp{partition}"
        )
        if self.parallel_family == "hybrid":
            return f"{legacy_id}:hybrid-v3:tp{self.attn_tp}:dcp{self.dcp}" + (":expert-tp" if self.expert_tp else "") + (":projection-tp" if self.projection_tp else "")
        return legacy_id

    @property
    def display_id(self) -> str:
        """Readable strategy label; keep case_id stable for existing resumes."""
        if self.parallel_family != "hybrid":
            return self.case_id
        prefix = self.case_id.split(":hybrid-v3:", 1)[0]
        partition = "-".join(map(str, self.pp_partition))
        return (
            f"{prefix}:hybrid-v3:adp{self.dp}:atp{self.attn_tp}:"
            f"dcp{self.dcp}:ep{self.ep}:pp{partition}" + (":expert-tp" if self.expert_tp else "") + (":projection-tp" if self.projection_tp else "")
        )


SweepKey = tuple[str, str, int, int, int, int, tuple[int, ...]]


def _sweep_key(case: Case) -> SweepKey:
    key = (
        case.workload,
        case.hardware,
        case.n_gpus,
        case.cp,
        case.dp,
        case.ep,
        case.pp_partition,
    )
    return key if case.parallel_family == "legacy" else (*key, "hybrid-v3", case.attn_tp, case.dcp, *(("expert-tp",) if case.expert_tp else ()), *(("projection-tp",) if case.projection_tp else ()))


def _record_sweep_key(record: dict) -> SweepKey:
    key = (
        record["workload"],
        record["hardware"],
        record["n_gpus"],
        record["cp"],
        record["dp"],
        record["ep"],
        tuple(record["pp_partition"]),
    )
    return key if record.get("parallel_family", "legacy") == "legacy" else (
        *key, ("hybrid-v3" if ':hybrid-v3:' in record.get('case_id','') else
               "hybrid-v2" if ':hybrid-v2:' in record.get('case_id','') else "hybrid-v1"),
        record["attn_tp"], record["dcp"], *(("expert-tp",) if record.get("expert_tp",False) else ()), *(("projection-tp",) if record.get("projection_tp",False) else ()))


def _next_pending_batch(
    case: Case,
    completed_ids: set[str],
    oom_cutoff: int | None,
) -> Case | None:
    while oom_cutoff is None or case.batch_size < oom_cutoff:
        if case.case_id not in completed_ids:
            return case
        case = replace(case, batch_size=case.batch_size * 2)
    return None


def _divisors(value: int) -> list[int]:
    result = set()
    for candidate in range(1, math.isqrt(value) + 1):
        if value % candidate == 0:
            result.add(candidate)
            result.add(value // candidate)
    return sorted(result)


def _balanced_partition(total: int, parts: int) -> tuple[int, ...]:
    quotient, remainder = divmod(total, parts)
    return tuple(
        quotient + (index < remainder)
        for index in range(parts)
    )


def enumerate_parallel_configs(
    n_gpus: int,
    seq_prefill: int,
    pp_degrees: Sequence[int] | None = None,
) -> list[ParallelConfig]:
    """Enumerate every balanced PP and legal CP×DP=EP configuration."""
    requested_pp = set(pp_degrees) if pp_degrees else None
    configs = []
    for pp in _divisors(n_gpus):
        if pp > N_LAYERS or requested_pp is not None and pp not in requested_pp:
            continue
        ep = n_gpus // pp
        if N_EXPERTS % ep != 0:
            continue
        for cp in _divisors(ep):
            if seq_prefill % cp != 0:
                continue
            if WINDOW is not None and WINDOW % cp != 0:
                continue
            if any(
                seq_prefill % ratio != 0
                or (seq_prefill // ratio) % cp != 0
                for ratio in set(COMPRESS_RATIOS) - {0}
            ):
                continue
            configs.append(ParallelConfig(
                cp=cp,
                dp=ep // cp,
                ep=ep,
                pp_partition=_balanced_partition(N_LAYERS, pp),
            ))
    return configs


def batch_quantum(stage: str, seq_prefill: int, config: ParallelConfig) -> int:
    """Return the smallest batch satisfying optimizer divisibility checks."""
    return config.dp if stage == "prefill" else config.cp * config.dp


def _default_batch_multipliers(maximum: int) -> list[int]:
    """Double from one and include an exact, possibly non-power-of-two cap."""
    if maximum < 1:
        return []
    multipliers = []
    multiplier = 1
    while multiplier < maximum:
        multipliers.append(multiplier)
        multiplier *= 2
    multipliers.append(maximum)
    return multipliers


def enumerate_cases(
    workloads: Sequence[str],
    hardware_names: Sequence[str],
    gpu_counts: Sequence[int],
    batch_multipliers: Sequence[int] | None,
    pp_degrees: Sequence[int] | None = None,
    max_batch_size: int | None = None,
    parallel_families: Sequence[str] = ("legacy",),
    hybrid_batch_sizes: Sequence[int] | None = None,
    dcp_degrees: Sequence[int] | None = None,
    attn_tp_degrees: Sequence[int] | None = None,
) -> Iterator[Case]:
    if "hybrid" in parallel_families:
        if (_MODEL_NAME != "kimi_k3" or set(hardware_names) != {"gb300"}
                or set(gpu_counts) != {8}
                or any(WORKLOADS[w][0] != "decode" for w in workloads)):
            raise ValueError("hybrid requires kimi_k3, GB300, 8 GPUs and decode")
        pps=_divisors(8) if pp_degrees is None else sorted(set(pp_degrees))
        if any(pp not in _divisors(8) for pp in pps):
            raise ValueError("hybrid PP must divide eight")
        tps=_divisors(8) if attn_tp_degrees is None else sorted(set(attn_tp_degrees))
        if (hybrid_batch_sizes is not None and any(type(b) is not int or b<1 for b in hybrid_batch_sizes)
                or any(t not in _divisors(8) for t in tps)
                or dcp_degrees is not None and any(c not in _divisors(8) for c in dcp_degrees)):
            raise ValueError("hybrid requires positive batches and TP/DCP divisors of eight")
        for workload in workloads:
            for pp in pps:
                if pp>N_LAYERS:continue
                ep=8//pp
                for tp in tps:
                    if ep%tp:continue
                    dpa=ep//tp
                    if hybrid_batch_sizes is not None:
                        batches=sorted(set(hybrid_batch_sizes))
                    elif batch_multipliers is not None:
                        batches=sorted({dpa*m for m in batch_multipliers})
                    elif max_batch_size is not None:
                        batches=[dpa*m for m in _default_batch_multipliers(max_batch_size//dpa)]
                    else:
                        batches=[dpa]
                    dcps=[1] if dcp_degrees is None else sorted(set(dcp_degrees)&set(_divisors(tp)))
                    for dcp in dcps:
                        for batch in batches:
                            if batch%dpa==0 and (max_batch_size is None or batch <= max_batch_size):
                                yield Case(workload, "gb300", 8, batch, 1, dpa, ep,
                                           _balanced_partition(N_LAYERS,pp), "hybrid", tp, dcp)
    if "legacy" not in parallel_families:
        return
    for workload in workloads:
        stage, seq_prefill = WORKLOADS[workload]
        for n_gpus in gpu_counts:
            configs = enumerate_parallel_configs(
                n_gpus, seq_prefill, pp_degrees)
            for config in configs:
                quantum = batch_quantum(stage, seq_prefill, config)
                if batch_multipliers is not None:
                    multipliers = batch_multipliers
                elif max_batch_size is not None:
                    multipliers = _default_batch_multipliers(
                        max_batch_size // quantum)
                else:
                    multipliers = (1,)
                batches = sorted({
                    quantum * multiplier
                    for multiplier in multipliers
                    if max_batch_size is None
                    or quantum * multiplier <= max_batch_size
                })
                for hardware in hardware_names:
                    for batch_size in batches:
                        yield Case(
                            workload=workload,
                            hardware=hardware,
                            n_gpus=n_gpus,
                            batch_size=batch_size,
                            cp=config.cp,
                            dp=config.dp,
                            ep=config.ep,
                            pp_partition=config.pp_partition,
                        )


def _largest_node_scope(n_gpus: int, maximum: int, quantum: int = 1) -> int:
    """Return the largest legal per-node scope dividing ``n_gpus``."""
    for scope in range(min(n_gpus, maximum), quantum - 1, -1):
        if scope % quantum == 0 and n_gpus % scope == 0:
            return scope
    raise ValueError(
        f"GPU count {n_gpus} cannot be divided into scopes of {quantum}")


def build_hardware(name: str, n_gpus: int):
    """Construct the requested cluster with exactly ``n_gpus`` accelerators."""
    if name == "h200":
        if n_gpus % 8:
            raise ValueError("H200 GPU count must be divisible by 8")
        return H200Cluster(n_nodes=n_gpus // 8)
    if name == "b300":
        if n_gpus % 8:
            raise ValueError("B300 GPU count must be divisible by 8")
        return B300Cluster(n_nodes=n_gpus // 8)
    if name == "gh200":
        scope = _largest_node_scope(n_gpus, maximum=GH200Cluster.max_scope)
        return GH200Cluster(nvl_scope=scope, n_nodes=n_gpus // scope)
    if name == "gb300":
        scope = _largest_node_scope(
            n_gpus, maximum=GB300Cluster.max_scope, quantum=4)
        return GB300Cluster(nvl_scope=scope, n_nodes=n_gpus // scope)
    if name == "ascend950dt":
        scope = _largest_node_scope(
            n_gpus, maximum=Ascend950DTCluster.max_scope, quantum=8)
        return Ascend950DTCluster(ub_scope=scope, n_nodes=n_gpus // scope)
    if name == "rtx6000d":
        if n_gpus % 8:
            raise ValueError("RTX 6000D GPU count must be divisible by 8")
        return RTX6000DCluster(eth_scope=n_gpus)
    raise ValueError(f"Unknown hardware: {name}")


def _ordered_gpus(hardware) -> list[Compute]:
    """Return GPUs in the node/rank order used by model optimizers."""
    return sorted(
        (
            device for device in hardware.nodes
            if isinstance(device, Compute) and device.kind == "gpu"
        ),
        key=lambda device: (
            int(device.name.split("-", 1)[0][1:]),
            int(device.name.rsplit("-", 1)[1]),
        ),
    )


def _max_memory_gb(memory_usage, kind: str) -> float:
    values = [
        value / 1e9
        for memory, value in memory_usage.items()
        if isinstance(memory, Memory) and memory.kind == kind
    ]
    return max(values, default=0.0)


def _peak_memory_gb(result, kind: str) -> float:
    return _max_memory_gb(result.peak_memory, kind)


def _kv_cache_memory(result) -> dict[Memory, float]:
    usage = {}
    for footprint in result.memory_footprints:
        if footprint.role not in ("kv_cache", "attention_state"):
            continue
        usage[footprint.memory] = \
            usage.get(footprint.memory, 0.0) + footprint.size_bytes
    return usage


def _project_memory(result, concurrent_batches: int) -> dict[Memory, float]:
    """Project peaks while replicating only persistent KV cache state."""
    projected = dict(result.peak_memory)
    for memory, size_bytes in _kv_cache_memory(result).items():
        projected[memory] = projected.get(memory, 0.0) \
            + (concurrent_batches - 1) * size_bytes
    return projected


def _concurrent_kv_batches(stage: str, pp_degree: int) -> int:
    """Return the number of concurrent persistent KV cache copies."""
    return 1 if stage == "prefill" else pp_degree


def _memory_feasible(memory_usage) -> bool:
    return all(
        size_bytes <= memory.capacity_gb * 1e9
        for memory, size_bytes in memory_usage.items()
    )


def _output_path_kernels(graph) -> tuple[set, set]:
    """Return stage-completion kernels and their dependency ancestors.

    Sampling produces the user-visible token.  A terminal, outputless Nop is
    an explicit dependency sink: DSV4 Pro uses one per layer to require that
    the newly computed decode KV has completed even though the simplified
    one-step model omits the cache-append data path.
    """
    outputs = {
        kernel for kernel in graph.kernels
        if isinstance(kernel, Sampling)
        or (isinstance(kernel, Nop) and kernel.inputs and not kernel.outputs)
    }
    ancestors = set(outputs)
    stack = list(outputs)
    while stack:
        kernel = stack.pop()
        for predecessor in graph._dag.predecessors(kernel):
            if predecessor not in ancestors:
                ancestors.add(predecessor)
                stack.append(predecessor)
    return outputs, ancestors


def _gpu_timing_totals_us(
    result, n_gpus: int, included_kernels: set,
    stage_devices: Sequence[Sequence[Compute]] | None = None,
) -> tuple[float, float, float, float, float]:
    """Return bottleneck-stage and roofline-decomposed GPU-times.

    The simulator records the elapsed local compute/memory path and network
    path separately after resource contention.  Their overlap belongs to the
    local path; only the exposed network tail belongs to communication.  Time
    not covered by either path remains a dependency/scheduling bubble.

    Stage duration covers its earliest GPU start through its latest GPU
    completion.  The returned elapsed and overlapped times are the
    slowest-stage duration multiplied by every physical GPU, so throughput
    includes both rank skew and idle capacity in faster PP stages.
    """
    measurement_start = result.measurement_start_us
    first_start_by_gpu = {}
    final_end_by_gpu = {}
    # Trace entries are appended as kernels complete, so end_us is
    # nondecreasing. In reverse, the first entry for a GPU is its final one.
    for entry in reversed(result.trace):
        if entry.end_us <= measurement_start:
            break
        if entry.kernel not in included_kernels:
            continue
        if not isinstance(entry.device, Compute) \
                or entry.device.kind != "gpu":
            continue
        final_end_by_gpu.setdefault(entry.device, entry.end_us)
        if len(final_end_by_gpu) == n_gpus:
            break

    compute_time_by_gpu = {device: 0.0 for device in final_end_by_gpu}
    communication_time_by_gpu = {
        device: 0.0 for device in final_end_by_gpu
    }
    for entry in result.trace:
        if entry.kernel not in included_kernels \
                or entry.device not in final_end_by_gpu \
                or entry.end_us <= measurement_start:
            continue
        start_us = max(entry.start_us, measurement_start)
        end_us = min(entry.end_us, final_end_by_gpu[entry.device])
        if end_us <= start_us:
            continue
        local_end_us = entry.start_us + entry.local_elapsed_time_us
        network_end_us = entry.start_us + entry.network_elapsed_time_us
        local_elapsed_us = max(0.0, min(end_us, local_end_us) - start_us)
        network_elapsed_us = max(
            0.0, min(end_us, network_end_us) - start_us)
        compute_time_by_gpu[entry.device] += local_elapsed_us
        communication_time_by_gpu[entry.device] += max(
            0.0, network_elapsed_us - local_elapsed_us)
        first_start_by_gpu[entry.device] = min(
            first_start_by_gpu.get(entry.device, start_us), start_us)

    elapsed_by_gpu = {}
    overlapped_by_gpu = {}
    active_elapsed_time_us = 0.0
    compute_time_us = 0.0
    communication_time_us = 0.0
    for device, final_end_us in final_end_by_gpu.items():
        elapsed = final_end_us - first_start_by_gpu[device]
        compute = compute_time_by_gpu[device]
        communication = communication_time_by_gpu[device]
        elapsed_by_gpu[device] = elapsed
        overlapped_by_gpu[device] = elapsed - min(compute, communication)
        active_elapsed_time_us += elapsed
        compute_time_us += compute
        communication_time_us += communication

    if stage_devices is None:
        stage_devices = (tuple(final_end_by_gpu),)

    def stage_span_us(devices, end_by_gpu):
        active_devices = [
            device for device in devices if device in end_by_gpu
        ]
        if not active_devices:
            return 0.0
        return (
            max(end_by_gpu[device] for device in active_devices)
            - min(first_start_by_gpu[device] for device in active_devices)
        )

    slowest_stage_time_us = max(
        stage_span_us(devices, final_end_by_gpu)
        for devices in stage_devices
    )
    overlapped_end_by_gpu = {
        device: first_start_by_gpu[device] + overlapped
        for device, overlapped in overlapped_by_gpu.items()
    }
    slowest_overlapped_stage_time_us = max(
        stage_span_us(devices, overlapped_end_by_gpu)
        for devices in stage_devices
    )
    return (
        slowest_stage_time_us * n_gpus,
        compute_time_us,
        communication_time_us,
        slowest_overlapped_stage_time_us * n_gpus,
        active_elapsed_time_us,
    )


def _gpu_timing_metrics(
    result, total_tokens: int, tokens_per_user: int, n_gpus: int,
    included_kernels: set, duration_us: float,
    stage_devices: Sequence[Sequence[Compute]] | None = None,
) -> dict:
    """Calculate slowest-stage and ideal-overlap throughput metrics."""
    elapsed_time_us, compute_time_us, communication_time_us, \
        overlapped_time_us, active_elapsed_time_us = _gpu_timing_totals_us(
        result, n_gpus, included_kernels, stage_devices)
    pp_degree = len(stage_devices) if stage_devices is not None else 1
    user_elapsed_time_us = elapsed_time_us / n_gpus * pp_degree
    user_overlapped_time_us = overlapped_time_us / n_gpus * pp_degree
    return {
        "tokens_per_s_user_elapsed": (
            tokens_per_user / (user_elapsed_time_us / 1e6)),
        "tokens_per_s_user_overlapped": (
            tokens_per_user / (user_overlapped_time_us / 1e6)),
        "tokens_per_s_gpu_elapsed": total_tokens / (elapsed_time_us / 1e6),
        "tokens_per_s_gpu_overlapped": (
            total_tokens / (overlapped_time_us / 1e6)),
        "compute_ratio": compute_time_us / elapsed_time_us,
        "communication_ratio": communication_time_us / elapsed_time_us,
        "gpu_completion_fraction": (
            active_elapsed_time_us / (n_gpus * duration_us)),
        "total_gpu_elapsed_ms": elapsed_time_us / 1000,
    }


def run_case(case: Case) -> dict:
    """Build, optimize, and simulate one point.  Runs inside a worker."""
    started = time.perf_counter()
    stage, seq_prefill = WORKLOADS[case.workload]
    record = {
        "case_id": case.case_id,
        "display_id": case.display_id,
        **asdict(case),
        "pp": len(case.pp_partition),
        "stage": stage,
        "seq_prefill": seq_prefill,
        "pid": os.getpid(),
    }
    provenance = evaluation_manifest()
    record.update(evaluation_version=EVALUATION_VERSION,
                  source_fingerprint=provenance['source_fingerprint'])
    result = None
    try:
        hybrid_meta = None
        if case.parallel_family not in ("legacy", "hybrid"):
            raise ValueError("unknown parallel family")
        if case.parallel_family == "hybrid":
            if (_MODEL_NAME != "kimi_k3" or stage != "decode" or case.hardware != "gb300"
                    or case.n_gpus != 8 or case.cp != 1
                    or sum(case.pp_partition)!=N_LAYERS):
                raise ValueError("invalid Kimi hybrid case")
            from rooflang.programs.models.kimi_k3.hybrid import HybridConfig, optimize_model_hybrid_decode
            hybrid_config = HybridConfig(batch=case.batch_size, context=seq_prefill, dcp=case.dcp,
                                         tp=case.attn_tp,dpa=case.dp,ep=case.ep,
                                         pp=len(case.pp_partition),pp_partition=case.pp_partition, expert_tp=case.expert_tp, projection_tp=case.projection_tp)
            hybrid_config.validate()
        hardware = build_hardware(case.hardware, case.n_gpus)
        graph, layers, emb, read_input, kv_reads, output_head = declare_model(
            batch_size=case.batch_size,
            seq_prefill=seq_prefill,
            decode=stage == "decode",
        )
        kwargs = dict(
            cp=case.cp,
            dp=case.dp,
            ep=case.ep,
            pp_partition=list(case.pp_partition),
            n_gpus=case.n_gpus,
        )
        if case.parallel_family == "hybrid":
            graph, placement, hybrid_meta = optimize_model_hybrid_decode(
                graph, layers, hardware, emb, read_input, kv_reads, output_head,
                config=hybrid_config)
            record.update(routing="approximate_balanced_routing", cache_scope="snapshot_no_append",
                          attn_dp=case.dp, layout_version="hybrid-v3",
                          expert_tp_enabled=hybrid_config.expert_tp, projection_tp_enabled=hybrid_config.projection_tp,
                          effective_expert_tp=case.ep if case.expert_tp else 1,
                          effective_expert_ep=1 if case.expert_tp else case.ep,
                          expert_layout="paired_intermediate_columns_matching_down_rows" if case.expert_tp else "original_expert_EP",
                          pipeline_scope="single_wave; stage throughput/overlap are analytic projections",
                          pp_send_count=len(hybrid_meta['pp_sends']),
                          layer_attention_layouts=hybrid_meta['layer_records'],
                          kda_layout_policy=hybrid_meta['kda_layout_policy'],
                          attention_state_bytes=sum(t.size_bytes for k in hybrid_meta['preloads']
                                                    for t in k.outputs.values()))
        elif stage == "prefill":
            graph, placement = optimize_model_cluster_prefill(
                graph, layers, hardware, emb, read_input, output_head,
                **kwargs,
            )
        else:
            graph, placement = optimize_model_cluster_decode(
                graph, layers, hardware, emb, read_input, kv_reads,
                output_head, seq_prefill=seq_prefill, **kwargs,
            )

        result = Simulator(
            graph, placement, hardware, measurement_start=read_input,
        ).run()
        output_kernels, output_path = _output_path_kernels(graph)
        output_end_us = max(
            entry.end_us for entry in result.trace
            if entry.kernel in output_kernels
        )
        duration_us = output_end_us - result.measurement_start_us
        duration_s = duration_us / 1e6
        token_end_us = max(e.end_us for e in result.trace if isinstance(e.kernel, Sampling))
        state_end_us = (max(e.end_us for e in result.trace if e.kernel is hybrid_meta['state_ready'])
                        if hybrid_meta is not None else result.total_time_us)
        tokens_per_user = seq_prefill if stage == "prefill" else 1
        total_tokens = case.batch_size * tokens_per_user
        record.update({
            "status": "ok",
            "latency_ms": duration_us / 1000,
            "token_ready_ms": (token_end_us - result.measurement_start_us) / 1000,
            "state_ready_ms": (state_end_us - result.measurement_start_us) / 1000,
            "preload_ms": result.measurement_start_us / 1000,
            "post_output_ms": (result.total_time_us - output_end_us) / 1000,
            "tokens_per_s_user": tokens_per_user / duration_s,
            "tokens_per_s_gpu": (
                total_tokens / duration_s / case.n_gpus
            ),
            "peak_hbm_gb": _peak_memory_gb(result, "hbm"),
            "peak_dram_gb": _peak_memory_gb(result, "dram"),
            "peak_ssd_gb": _peak_memory_gb(result, "ssd"),
            "kernel_count": len(graph.kernels),
        })
        state_duration_s = (state_end_us - result.measurement_start_us) / 1e6
        record.update(tokens_per_s_user_state_ready=tokens_per_user / state_duration_s,
                      tokens_per_s_gpu_state_ready=total_tokens / state_duration_s / case.n_gpus,
                      pipeline_projection='analytic_only; not executed multi-batch scheduling')
        if hybrid_meta is not None:
            record['contract'] = hybrid_meta['contract']
            output_path = _hybrid_stage_work(graph, hybrid_meta)
        kv_cache_memory = _kv_cache_memory(result)
        pp_degree = len(case.pp_partition)
        concurrent_batches = _concurrent_kv_batches(
            stage, pp_degree)
        projected_memory = _project_memory(result, concurrent_batches)
        record.update({
            "concurrent_batches_elapsed": concurrent_batches,
            "concurrent_batches_overlapped": concurrent_batches,
            "kv_cache_hbm_gb": _max_memory_gb(kv_cache_memory, "hbm"),
            "kv_cache_ssd_gb": _max_memory_gb(kv_cache_memory, "ssd"),
            "memory_feasible_elapsed": _memory_feasible(projected_memory),
            "memory_feasible_overlapped": _memory_feasible(
                projected_memory),
            "peak_hbm_gb_elapsed": _max_memory_gb(
                projected_memory, "hbm"),
            "peak_dram_gb_elapsed": _max_memory_gb(
                projected_memory, "dram"),
            "peak_ssd_gb_elapsed": _max_memory_gb(
                projected_memory, "ssd"),
            "peak_hbm_gb_overlapped": _max_memory_gb(
                projected_memory, "hbm"),
            "peak_dram_gb_overlapped": _max_memory_gb(
                projected_memory, "dram"),
            "peak_ssd_gb_overlapped": _max_memory_gb(
                projected_memory, "ssd"),
        })
        gpu_devices = _ordered_gpus(hardware)
        stage_devices = tuple(
            tuple(gpu_devices[stage * case.ep:(stage + 1) * case.ep])
            for stage in range(pp_degree)
        )
        record.update(_gpu_timing_metrics(
            result, total_tokens, tokens_per_user, case.n_gpus, output_path,
            duration_us, stage_devices))
    except OOMError as error:
        record.update({
            "status": "oom",
            "error": str(error),
            "oom_memory": error.memory.name,
            "oom_memory_kind": error.memory.kind,
            "oom_used_gb": error.used_bytes / 1e9,
            "oom_capacity_gb": error.capacity_bytes / 1e9,
        })
    except Exception as error:  # Keep a large sweep running after one failure.
        record.update({
            "status": "error",
            "error": f"{type(error).__name__}: {error}",
        })
    record["wall_time_s"] = time.perf_counter() - started
    # Optional observer runs after all original metrics have been finalized.
    # Reporting failure must never turn a successful simulation into an error.
    feedback_root = os.environ.get("ROOFLANG_DENSE_FEEDBACK_DIR")
    if feedback_root:
        try:
            from rooflang.analysis.dense_feedback import (
                load_input, profile_simulation, write_report,
            )
            profile = profile_simulation(
                {**record, "model": _MODEL_NAME, "precision": "model_defined"},
                result, locals().get("graph"), locals().get("placement"),
                locals().get("hardware"), locals().get("layers", ()))
            baseline = None
            baseline_root = os.environ.get("ROOFLANG_DENSE_FEEDBACK_BASELINE")
            if baseline_root:
                baseline_path = Path(baseline_root)
                if baseline_path.is_dir():
                    baseline_path = baseline_path / case.case_id / "profile.json"
                if baseline_path.is_file():
                    baseline = load_input(baseline_path, case.case_id)
                else:
                    profile["limitations"].append(
                        f"Baseline profile unavailable: {baseline_path}")
            write_report(profile, Path(feedback_root) / case.case_id, baseline)
        except Exception as error:
            import sys
            print(f"[dense-feedback] {case.case_id}: {type(error).__name__}: {error}",
                  file=sys.stderr, flush=True)
    return record


def pareto_frontier(
    records: Iterable[dict],
    user_metric: str = "tokens_per_s_user",
    gpu_metric: str = "tokens_per_s_gpu",
    memory_feasible_field: str | None = None,
) -> list[dict]:
    """Return points not dominated on both maximized throughput metrics."""
    points = [
        record for record in records
        if record.get("status") == "ok"
        and (memory_feasible_field is None
             or record.get(memory_feasible_field, False))
    ]
    points.sort(
        key=lambda record: (
            -record[user_metric],
            -record[gpu_metric],
            record["case_id"],
        )
    )
    frontier = []
    best_gpu_throughput = -math.inf
    for point in points:
        gpu_throughput = point[gpu_metric]
        if gpu_throughput > best_gpu_throughput:
            frontier.append(point)
            best_gpu_throughput = gpu_throughput
    return sorted(frontier, key=lambda record: record[user_metric])


def grouped_frontiers(
    records: Sequence[dict],
    user_metric: str = "tokens_per_s_user",
    gpu_metric: str = "tokens_per_s_gpu",
    memory_feasible_field: str | None = None,
) -> dict[tuple, list[dict]]:
    groups = {}
    for record in records:
        if record.get("status") != "ok":
            continue
        key = (record["workload"], record["hardware"], record["n_gpus"])
        groups.setdefault(key, []).append(record)
    return {
        key: pareto_frontier(
            group, user_metric, gpu_metric, memory_feasible_field)
        for key, group in groups.items()
    }


def _combined_plot_frontiers(
    records: Sequence[dict],
) -> dict[tuple, list[dict]]:
    """Merge all feasible timing/memory projections before Pareto filtering."""
    groups = {}
    for timing, (user_metric, gpu_metric) in THROUGHPUT_METRICS.items():
        memory_feasible_field = MEMORY_FEASIBILITY_FIELDS[timing]
        for record in records:
            if record.get("status") != "ok":
                continue
            if (memory_feasible_field is not None
                    and not record.get(memory_feasible_field, False)):
                continue
            point = dict(record)
            point[_PLOT_USER_METRIC] = record[user_metric]
            point[_PLOT_GPU_METRIC] = record[gpu_metric]
            point["_plot_timing"] = timing
            key = (
                record["workload"], record["hardware"], record["n_gpus"])
            groups.setdefault(key, []).append(point)
    return {
        key: pareto_frontier(
            group, _PLOT_USER_METRIC, _PLOT_GPU_METRIC)
        for key, group in groups.items()
    }


def _cp_plot_frontiers(
    records: Sequence[dict], cp_degrees: Sequence[int],
) -> dict[tuple, list[dict]]:
    """Compute a separate multi-batch frontier for each CP degree."""
    frontiers = {}
    for cp in cp_degrees:
        cp_records = [record for record in records if record.get("cp") == cp
                      and record.get("parallel_family", "legacy") == "legacy"]
        for key, points in _combined_plot_frontiers(cp_records).items():
            frontiers[(*key, cp)] = points
    return frontiers


def _dcp_plot_frontiers(
    records: Sequence[dict], dcp_degrees: Sequence[int],
    timings: Sequence[str],
) -> dict[tuple, list[dict]]:
    """Compute a hybrid frontier per DCP degree and timing projection."""
    frontiers = {}
    for timing in timings:
        user_metric, gpu_metric = THROUGHPUT_METRICS[timing]
        memory_feasible_field = MEMORY_FEASIBILITY_FIELDS[timing]
        for dcp in dcp_degrees:
            dcp_records = [
                record for record in records
                if record.get("parallel_family") == "hybrid"
                and record.get("dcp") == dcp
            ]
            for key, points in grouped_frontiers(
                    dcp_records, user_metric, gpu_metric,
                    memory_feasible_field).items():
                frontiers[(*key, dcp, timing)] = [
                    {
                        **point,
                        _PLOT_USER_METRIC: point[user_metric],
                        _PLOT_GPU_METRIC: point[gpu_metric],
                        "_plot_timing": timing,
                    }
                    for point in points
                ]
    return frontiers


def _read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    records = []
    with path.open(encoding="utf-8") as file:
        for line_number, line in enumerate(file, 1):
            if not line.strip():
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as error:
                raise ValueError(
                    f"Invalid JSONL at {path}:{line_number}: {error}") from error
    return records


def _write_csv(path: Path, records: Sequence[dict]) -> None:
    if not records:
        path.write_text("", encoding="utf-8")
        return
    fieldnames = sorted({key for record in records for key in record})
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            row = dict(record)
            row["pp_partition"] = "-".join(map(str, row["pp_partition"]))
            writer.writerow(row)


def _point_label(point: dict) -> str:
    """Return the batch size and parallelism settings for a frontier point."""
    timing = point.get("_plot_timing", "")
    timing_label = f"{timing} " if timing else ""
    if point.get("parallel_family") == "hybrid":
        return (f"{timing_label}B{point['batch_size']} "
                f"ADP{point['dp']}/ATP{point['attn_tp']}/DCP{point['dcp']}/EP{point['ep']}/PP{point['pp']}")
    return (
        f"{timing_label}B{point['batch_size']} "
        f"CP{point['cp']}/DP{point['dp']}/EP{point['ep']}/PP{point['pp']}"
    )


def _shared_axis_limits(
    frontiers: dict[tuple, list[dict]],
    workload: str,
    gpu_counts: Sequence[int],
    hardware_names: Sequence[str],
    user_metric: str,
    gpu_metric: str,
    axis_scale: str = "linear",
) -> tuple[tuple[float, float], tuple[float, float]]:
    """Return common axis limits for one figure's subplots."""
    points = [
        point
        for n_gpus in gpu_counts
        for hardware in hardware_names
        for point in frontiers.get((workload, hardware, n_gpus), [])
    ]

    def padded_limits(metric: str) -> tuple[float, float]:
        values = [point[metric] for point in points if point[metric] > 0]
        if not values:
            return (1.0, 2.0) if axis_scale == "log" else (0.0, 1.0)
        lower, upper = min(values), max(values)
        if axis_scale == "log":
            if lower == upper:
                return lower / 2, upper * 2
            return lower / 1.05, upper * 1.05
        return 0.0, upper * 1.05

    return padded_limits(user_metric), padded_limits(gpu_metric)


def _plain_tick_label(
        value: float, _position=None, unit_base: int = 1000) -> str:
    """Format ticks as plain numbers with K/M/G/T suffixes."""
    if value < 0:
        return ""
    if value == 0:
        return "0"
    for scale, suffix in (
        (unit_base ** 4, "T"),
        (unit_base ** 3, "G"),
        (unit_base ** 2, "M"),
        (unit_base, "K"),
    ):
        if value >= scale:
            scaled = value / scale
            number = f"{scaled:.3f}".rstrip("0").rstrip(".")
            return f"{number}{suffix}"
    if value >= 1:
        return f"{value:,.0f}"
    return f"{value:.6f}".rstrip("0").rstrip(".")


def write_outputs(
    output_dir: Path,
    records: Sequence[dict],
    model: str,
    point_labels: bool = False,
    axis_scale: str = "linear",
    fixed_batch_size: int | None = None,
) -> None:
    """Write all points, the final frontier CSV, and frontier plots."""
    output_dir.mkdir(parents=True, exist_ok=True)
    _write_csv(output_dir / "all_points.csv", records)
    frontiers = _combined_plot_frontiers(records)
    candidates = {}
    if fixed_batch_size is not None:
        for record in records:
            if (record.get("status") != "ok"
                    or not record.get("memory_feasible_overlapped", False)):
                continue
            key = (record["workload"], record["hardware"], record["n_gpus"])
            candidates.setdefault(key, []).append(record)
    frontier_records = [
        point for group in frontiers.values() for point in group
    ]
    _write_csv(output_dir / "pareto_frontier.csv", frontier_records)
    for timing in ("elapsed", "overlapped"):
        (output_dir / f"pareto_frontier_{timing}.csv").unlink(
            missing_ok=True)

    for workload in WORKLOADS:
        for timing in ("elapsed", "overlapped"):
            (output_dir / f"pareto_{workload}_{timing}.png").unlink(
                missing_ok=True)

    if not records:
        return

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter

    workloads = [
        workload for workload in WORKLOADS
        if any(record.get("workload") == workload for record in records)
    ]
    gpu_counts = [
        n_gpus for n_gpus in GPU_COUNTS
        if any(record.get("n_gpus") == n_gpus for record in records)
    ]
    hardware_names = [
        hardware for hardware in HARDWARE_NAMES
        if any(record.get("hardware") == hardware for record in records)
    ]
    hardware_colors = {
        hardware: f"C{index}"
        for index, hardware in enumerate(hardware_names)
    }
    rows = 1 if len(gpu_counts) <= 2 else 2
    columns = math.ceil(len(gpu_counts) / rows)
    for workload in workloads:
        x_limits, y_limits = _shared_axis_limits(
            {key: points + [
                {**point,
                 _PLOT_USER_METRIC: point["tokens_per_s_user_overlapped"],
                 _PLOT_GPU_METRIC: point["tokens_per_s_gpu_overlapped"]}
                for point in candidates.get(key, [])]
             for key, points in frontiers.items()},
            workload, gpu_counts, hardware_names,
            _PLOT_USER_METRIC, _PLOT_GPU_METRIC, axis_scale)
        n_frontier_points = sum(
            len(frontiers.get((workload, hardware, n_gpus), []))
            for n_gpus in gpu_counts for hardware in hardware_names)
        figure_height = max(5 * rows, 0.22 * n_frontier_points + 1.5)
        figure, axes = plt.subplots(
            rows, columns,
            figsize=(6 * columns + (4.2 if point_labels else 0), figure_height),
            squeeze=False, sharex=True, sharey=True)
        flat_axes = list(axes.flat)
        legend_handles = {}
        point_settings = []
        point_index = 0
        label_offsets = [
            (8, -10), (8, -22), (8, -34), (8, -46), (8, -58),
            (-20, -10), (-20, -22), (-20, -34), (-20, -46), (-20, -58),
        ]
        for axis, n_gpus in zip(flat_axes, gpu_counts):
            for hardware in hardware_names:
                if fixed_batch_size is not None:
                    other_points = candidates.get(
                        (workload, hardware, n_gpus), [])
                    axis.scatter(
                        [point["tokens_per_s_user_overlapped"]
                         for point in other_points],
                        [point["tokens_per_s_gpu_overlapped"]
                         for point in other_points],
                        color="0.7", s=18, zorder=1)
                points = frontiers.get((workload, hardware, n_gpus), [])
                if not points:
                    continue
                user_values = [
                    point[_PLOT_USER_METRIC] for point in points]
                gpu_values = [
                    point[_PLOT_GPU_METRIC] for point in points]
                line, = axis.plot(
                    user_values,
                    gpu_values,
                    marker="o",
                    label=hardware,
                    color=hardware_colors[hardware],
                )
                legend_handles.setdefault(hardware, line)
                if point_labels:
                    for point, user_value, gpu_value in zip(
                            points, user_values, gpu_values):
                        point_index += 1
                        label_offset = (
                            label_offsets[point_index - 1]
                            if point_index <= 7 else (5, 5)
                        )
                        axis.annotate(
                            f"#{point_index}",
                            (user_value, gpu_value),
                            xytext=label_offset,
                            textcoords="offset points",
                            arrowprops={"arrowstyle": "-", "color": "0.45",
                                        "linewidth": 0.5, "shrinkA": 1, "shrinkB": 1},
                            fontsize=7,
                            bbox={"boxstyle": "round,pad=0.15", "facecolor": "white",
                                  "edgecolor": "none", "alpha": 0.85},
                            alpha=0.85,
                        )
                        point_settings.append(
                            f"#{point_index} {n_gpus}G {hardware}: "
                            f"{_point_label(point)}"
                        )
            axis.set_title(f"{n_gpus} GPUs")
            if axis_scale == "log":
                axis.set_xscale("log", base=2)
                axis.set_yscale("log", base=2)
                unit_base = 1024
            else:
                axis.set_xscale("linear")
                axis.set_yscale("linear")
                unit_base = 1000
            formatter = FuncFormatter(
                lambda value, position: _plain_tick_label(
                    value, position, unit_base))
            axis.xaxis.set_major_formatter(formatter)
            axis.yaxis.set_major_formatter(formatter)
            axis.set_xlim(x_limits)
            axis.set_ylim(y_limits)
            axis.tick_params(
                axis="both", which="both", labelbottom=True, labelleft=True)
            axis.set_xlabel("tokens/s/user")
            axis.set_ylabel("tokens/s/GPU")
            axis.grid(True, which="major", alpha=0.25)
        for axis in flat_axes[len(gpu_counts):]:
            axis.axis("off")
        legend_labels = [
            hardware for hardware in hardware_names
            if hardware in legend_handles
        ]
        bottom_margin = 0.04
        if legend_labels:
            legend_columns = min(6, len(legend_labels))
            legend_rows = math.ceil(len(legend_labels) / legend_columns)
            figure.legend(
                [legend_handles[hardware] for hardware in legend_labels],
                legend_labels,
                loc="lower center",
                bbox_to_anchor=(0.5, 0.01),
                ncol=legend_columns,
            )
            bottom_margin = 0.08 + 0.04 * (legend_rows - 1)
        plot_right = 1.0
        if point_labels:
            plot_right = (6 * columns) / (6 * columns + 4.2)
            figure.text(
                plot_right + 0.018, 0.92,
                "Pareto point settings\n" + "\n".join(point_settings),
                ha="left", va="top", family="monospace", fontsize=7,
            )
        figure.suptitle(
            f"{model} Pareto Frontier: {workload}"
            + (f", batch={fixed_batch_size}"
               if fixed_batch_size is not None else ""))
        figure.tight_layout(rect=(0, bottom_margin, plot_right, 0.96))
        figure.savefig(
            output_dir / f"pareto_{workload}.png", dpi=160)
        plt.close(figure)


def write_strategy_outputs(output_dir, records, model, point_labels=False, axis_scale="linear"):
    """Compare strategy families using original timings only, never ideal overlap."""
    groups = {}
    for r in records:
        if r.get("status") != "ok":
            continue
        key = (r["workload"], r["hardware"], r["n_gpus"])
        groups.setdefault(key, []).append(r)
    overall = [p for rs in groups.values() for p in pareto_frontier(rs)]
    _write_csv(output_dir / "pareto_frontier_original.csv", overall)
    curves = []
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    for (workload, hardware, n_gpus), rs in groups.items():
        families = {}
        for r in rs:
            label = (f"PP{r['pp']}/EP{r['ep']}/ADP{r['dp']}/ATP{r['attn_tp']}/DCP{r['dcp']}" if r.get("parallel_family") == "hybrid"
                     else "Legacy CP/DP/EP/PP")
            families.setdefault(label, []).append(r)
        fig, axis = plt.subplots(figsize=(9, 6))
        for label, points in sorted(families.items()):
            frontier = pareto_frontier(points)
            curves.extend(dict(p, strategy_label=label, timing="original") for p in frontier)
            axis.plot([p['tokens_per_s_user'] for p in frontier],
                      [p['tokens_per_s_gpu'] for p in frontier], marker='o', label=label)
            if point_labels:
                for p in frontier:
                    axis.annotate(f"B{p['batch_size']}", (p['tokens_per_s_user'],p['tokens_per_s_gpu']),
                                  xytext=(3, 3), textcoords='offset points', fontsize=7)
        if axis_scale == 'log':
            axis.set_xscale('log', base=2); axis.set_yscale('log', base=2)
        axis.set_xlabel('tokens/s/user'); axis.set_ylabel('tokens/s/GPU')
        axis.set_title(f'{model}: original timing, {workload}, {hardware}, {n_gpus} GPUs')
        axis.legend(); axis.grid(True, alpha=.25); fig.tight_layout()
        fig.savefig(output_dir / f'pareto_strategies_original_{workload}_{hardware}_{n_gpus}gpu.png', dpi=160)
        plt.close(fig)
    _write_csv(output_dir / 'pareto_strategies_original.csv', curves)


def write_cp_comparison_outputs(
    output_dir: Path,
    records: Sequence[dict],
    model: str,
    cp_degrees: Sequence[int],
    axis_scale: str = "linear",
    point_labels: bool = False,
) -> None:
    """Plot one multi-batch Pareto curve per CP degree on shared axes."""
    output_dir.mkdir(parents=True, exist_ok=True)
    cp_degrees = tuple(dict.fromkeys(cp_degrees))
    frontiers = _cp_plot_frontiers(records, cp_degrees)
    _write_csv(
        output_dir / "pareto_by_cp_frontier.csv",
        [point for points in frontiers.values() for point in points],
    )
    if not frontiers:
        return

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter

    groups = sorted({key[:3] for key in frontiers})
    for workload, hardware, n_gpus in groups:
        key = (workload, hardware, n_gpus)
        all_points = [
            point for cp in cp_degrees
            for point in frontiers.get((*key, cp), [])
        ]
        x_limits, y_limits = _shared_axis_limits(
            {key: all_points}, workload, [n_gpus], [hardware],
            _PLOT_USER_METRIC, _PLOT_GPU_METRIC, axis_scale)
        figure, axis = plt.subplots(figsize=(9, 6))
        labeled_batches = set()
        markers = ("o", "s", "^", "D")
        line_styles = ("-", "--", "-.", ":")
        for index, cp in enumerate(cp_degrees):
            points = frontiers.get((*key, cp), [])
            if not points:
                continue
            axis.plot(
                [point[_PLOT_USER_METRIC] for point in points],
                [point[_PLOT_GPU_METRIC] for point in points],
                color=f"C{index}", marker=markers[index % len(markers)],
                markersize=max(4, 11 - 2 * index),
                linestyle=line_styles[index % len(line_styles)],
                linewidth=1.5, alpha=0.85,
                label=f"CP{cp}",
            )
            if point_labels:
                for point in points:
                    if point["batch_size"] in labeled_batches:
                        continue
                    labeled_batches.add(point["batch_size"])
                    axis.annotate(
                        f"B{point['batch_size']}",
                        (point[_PLOT_USER_METRIC], point[_PLOT_GPU_METRIC]),
                        xytext=(4, 4), textcoords="offset points",
                        fontsize=7, color=f"C{index}",
                    )
        if axis_scale == "log":
            axis.set_xscale("log", base=2)
            axis.set_yscale("log", base=2)
            unit_base = 1024
        else:
            unit_base = 1000
        formatter = FuncFormatter(
            lambda value, position: _plain_tick_label(
                value, position, unit_base))
        axis.xaxis.set_major_formatter(formatter)
        axis.yaxis.set_major_formatter(formatter)
        axis.set_xlim(x_limits)
        axis.set_ylim(y_limits)
        axis.set_xlabel("tokens/s/user")
        axis.set_ylabel("tokens/s/GPU")
        axis.set_title(f"{model} Pareto by CP: {workload}, {hardware}, {n_gpus} GPUs")
        axis.grid(True, which="major", alpha=0.25)
        axis.legend(title="Context parallelism")
        figure.tight_layout()
        figure.savefig(
            output_dir / f"pareto_by_cp_{workload}_{hardware}_{n_gpus}gpu.png",
            dpi=160,
        )
        plt.close(figure)


def write_dcp_comparison_outputs(
    output_dir: Path,
    records: Sequence[dict],
    model: str,
    dcp_degrees: Sequence[int],
    axis_scale: str = "linear",
    point_labels: bool = False,
    timings: Sequence[str] = tuple(THROUGHPUT_METRICS),
) -> None:
    """Plot timing projections for each multi-batch hybrid DCP frontier."""
    output_dir.mkdir(parents=True, exist_ok=True)
    dcp_degrees = tuple(sorted(set(dcp_degrees)))
    timings = tuple(dict.fromkeys(timings))
    frontiers = _dcp_plot_frontiers(records, dcp_degrees, timings)
    for timing in timings:
        _write_csv(
            output_dir / f"pareto_by_dcp_{timing}_frontier.csv",
            [point for key, points in frontiers.items()
             if key[-1] == timing for point in points],
        )
    if not frontiers:
        return

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter

    groups = sorted({key[:3] for key in frontiers})
    for workload, hardware, n_gpus in groups:
        key = (workload, hardware, n_gpus)
        all_points = [point for fkey, points in frontiers.items()
                      if fkey[:3] == key for point in points]
        x_limits, y_limits = _shared_axis_limits(
            {key: all_points}, workload, [n_gpus], [hardware],
            _PLOT_USER_METRIC, _PLOT_GPU_METRIC, axis_scale)
        figure, axes = plt.subplots(
            1, len(timings), figsize=(7 * len(timings), 5.5), squeeze=False)
        axes = axes[0]
        dcp_colors = {1: "C0", 2: "C1", 4: "C2", 8: "C3"}
        dcp_markers = {1: "o", 2: "s", 4: "^", 8: "D"}
        timing_styles = {"original": "-", "elapsed": "--", "overlapped": ":"}
        for axis, timing in zip(axes, timings):
            for dcp in dcp_degrees:
                points = frontiers.get((*key, dcp, timing), [])
                if not points:
                    continue
                color = dcp_colors[dcp]
                axis.plot(
                    [point[_PLOT_USER_METRIC] for point in points],
                    [point[_PLOT_GPU_METRIC] for point in points],
                    color=color, marker=dcp_markers[dcp], markersize=6,
                    linestyle=timing_styles[timing], linewidth=1.5, alpha=0.85,
                    label=f"DCP{dcp}",
                )
                if point_labels:
                    for point in points:
                        axis.annotate(
                            f"B{point['batch_size']}",
                            (point[_PLOT_USER_METRIC], point[_PLOT_GPU_METRIC]),
                            xytext=(4, 4), textcoords="offset points",
                            fontsize=7, color=color,
                        )
        unit_base = 1024 if axis_scale == "log" else 1000
        formatter = FuncFormatter(
            lambda value, position: _plain_tick_label(
                value, position, unit_base))
        for axis, timing in zip(axes, timings):
            if axis_scale == "log":
                axis.set_xscale("log", base=2)
                axis.set_yscale("log", base=2)
            axis.xaxis.set_major_formatter(formatter)
            axis.yaxis.set_major_formatter(formatter)
            axis.set_xlim(x_limits)
            axis.set_ylim(y_limits)
            axis.set_xlabel("tokens/s/user")
            axis.set_title(timing.capitalize())
            axis.grid(True, which="major", alpha=0.25)
            axis.legend(title="Decode CP", fontsize=8)
        axes[0].set_ylabel("tokens/s/GPU")
        figure.suptitle(
            f"{model} Hybrid Pareto by DCP: {workload}, "
            f"{hardware}, {n_gpus} GPUs")
        figure.tight_layout()
        figure.savefig(
            output_dir / (
                f"pareto_by_dcp_{workload}_{hardware}_{n_gpus}gpu_"
                f"{'_'.join(timings)}.png"),
            dpi=160,
        )
        plt.close(figure)


def _grows(case: Case, grow_batches: bool | set[str]) -> bool:
    """Boolean API grows all families; a family set supports mixed finite/growing runs."""
    return grow_batches if isinstance(grow_batches, bool) else case.parallel_family in grow_batches


def _pending_sweeps(
    cases: Iterable[Case],
    completed_ids: set[str],
    baseline_oom_cutoffs: dict[SweepKey, int] | None = None,
    grow_batches: bool | set[str] = False,
) -> deque[deque[Case]]:
    """Group pending cases into batch-ordered, baseline-OOM-capped sweeps."""
    baseline_oom_cutoffs = baseline_oom_cutoffs or {}
    grouped_cases: dict[SweepKey, list[Case]] = {}
    for case in cases:
        grouped_cases.setdefault(_sweep_key(case), []).append(case)

    sweeps = deque()
    for key, sweep_cases in grouped_cases.items():
        sweep_cases.sort(key=lambda case: case.batch_size)
        oom_cutoff = baseline_oom_cutoffs.get(key)
        if _grows(sweep_cases[0],grow_batches):
            candidate = _next_pending_batch(
                sweep_cases[0], completed_ids, oom_cutoff)
            pending = deque([candidate] if candidate is not None else [])
        else:
            pending = deque(
                case for case in sweep_cases
                if case.case_id not in completed_ids
                and (oom_cutoff is None or case.batch_size < oom_cutoff)
            )
        if pending:
            sweeps.append(pending)
    return sweeps


def _run_parallel(
    cases: Iterable[Case],
    workers: int,
    raw_path: Path,
    completed_ids: set[str],
    baseline_oom_cutoffs: dict[SweepKey, int] | None = None,
    grow_batches: bool | set[str] = False,
) -> list[dict]:
    baseline_oom_cutoffs = baseline_oom_cutoffs or {}
    sweeps = _pending_sweeps(
        cases, completed_ids, baseline_oom_cutoffs, grow_batches)

    new_records = []
    submitted = completed = 0
    context = multiprocessing.get_context("spawn")
    with raw_path.open("a", encoding="utf-8") as output, ProcessPoolExecutor(
        max_workers=workers, mp_context=context,
        initializer=_select_model, initargs=(_MODEL_NAME,),
    ) as executor:
        futures = {}

        def submit_next(sweep) -> None:
            nonlocal submitted
            case = sweep.popleft()
            futures[executor.submit(run_case, case)] = (case, sweep)
            submitted += 1

        for _ in range(min(workers, len(sweeps))):
            submit_next(sweeps.popleft())
        while futures:
            done, _ = wait(futures, return_when=FIRST_COMPLETED)
            for future in done:
                case, sweep = futures.pop(future)
                try:
                    record = future.result()
                except BaseException as error:
                    record = {
                        "case_id": case.case_id,
                        "display_id": case.display_id,
                        **asdict(case),
                        "status": "worker_error",
                        "error": f"{type(error).__name__}: {error}",
                    }
                output.write(json.dumps(record, sort_keys=True) + "\n")
                output.flush()
                new_records.append(record)
                completed += 1
                print(
                    f"[{completed}/{submitted}] {record['status']:>12} "
                    f"{case.display_id} ({record.get('wall_time_s', 0):.1f}s)",
                    flush=True,
                )
                status = record.get("status")
                if status == "oom" or (_grows(case,grow_batches) and status != "ok"):
                    sweep.clear()
                elif _grows(case,grow_batches) and not sweep:
                    oom_cutoff = baseline_oom_cutoffs.get(_sweep_key(case))
                    candidate = _next_pending_batch(
                        replace(case, batch_size=case.batch_size * 2),
                        completed_ids,
                        oom_cutoff,
                    )
                    if candidate is not None:
                        sweep.append(candidate)
                if sweep:
                    submit_next(sweep)
                elif sweeps:
                    submit_next(sweeps.popleft())
    return new_records


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--model", choices=MODEL_NAMES, default="dsv4_pro",
        help="Model implementation (default: dsv4_pro)",
    )
    parser.add_argument("--parallel-families", nargs="+", choices=("legacy", "hybrid"),
                        default=["legacy"], help="legacy CP/DP/EP/PP and/or validated Kimi TP/DCP")
    parser.add_argument("--hybrid-batch-sizes", nargs="+", type=int,
                        help="Optional finite hybrid batch list; default doubles from Attention DP until OOM")
    parser.add_argument("--attn-tp-degrees", nargs="+", type=int, choices=(1,2,4,8),
                        help="Hybrid TP filter; default enumerates divisors of eight")
    parser.add_argument("--dcp-degrees", nargs="+", type=int, choices=(1,2,4,8),
                        help="Hybrid DCP filter; default is 1 (disabled); pass 1 2 4 8 to enumerate legal divisors of TP")
    parser.add_argument(
        "--output-dir", type=Path, default=Path("dsv4_pro_pareto"),
        help="Result directory (default: dsv4_pro_pareto)",
    )
    parser.add_argument("--dense-feedback-dir", type=Path,
                        help="Optionally write profile.json and dense_feedback.md per completed case")
    parser.add_argument("--dense-feedback-baseline", type=Path,
                        help="Read-only baseline profile root (same case_id) or single profile file")
    parser.add_argument(
        "--workers", type=int, default=8,
        help="Parallel simulation processes (default: 8)",
    )
    parser.add_argument(
        "--workloads", nargs="+", choices=WORKLOADS, default=list(WORKLOADS),
    )
    parser.add_argument(
        "--hardware", nargs="+", choices=HARDWARE_NAMES,
        default=list(HARDWARE_NAMES),
    )
    parser.add_argument(
        "--gpu-counts", nargs="+", type=int, choices=GPU_COUNTS,
        default=list(GPU_COUNTS),
    )
    parser.add_argument(
        "--batch-multipliers", nargs="+", type=int,
        help="Explicit multipliers applied to each configuration's legal "
             "batch quantum; by default doubles until baseline OOM",
    )
    parser.add_argument(
        "--pp-degrees", nargs="+", type=int,
        help="Restrict PP degrees; default enumerates every legal divisor",
    )
    parser.add_argument(
        "--max-batch-size", type=int,
        help="Skip generated batch sizes above this value",
    )
    parser.add_argument(
        "--overwrite", action="store_true",
        help="Discard an existing raw_results.jsonl instead of resuming",
    )
    parser.add_argument(
        "--rerun-failures", action="store_true",
        help="On resume, rerun non-successful cases",
    )
    parser.add_argument(
        "--plot-only", action="store_true",
        help="Only regenerate CSV and plots from raw_results.jsonl",
    )
    parser.add_argument(
        "--plot-batch-sizes", nargs="+", type=int,
        help="Also write separate Pareto CSVs and plots for these exact batch sizes",
    )
    parser.add_argument(
        "--plot-cp-degrees", nargs="+", type=int,
        help="Also plot separate multi-batch Pareto curves by CP degree",
    )
    parser.add_argument(
        "--plot-dcp-degrees", nargs="+", type=int, choices=(1, 2, 4, 8),
        help="Also plot separate multi-batch hybrid Pareto curves by DCP degree",
    )
    parser.add_argument(
        "--plot-dcp-timings", "--plot-dcp-timing", dest="plot_dcp_timings",
        nargs="+", choices=tuple(THROUGHPUT_METRICS),
        default=tuple(THROUGHPUT_METRICS),
        help="Timing projections to draw together for each DCP degree",
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Print the generated case count without running simulations",
    )
    parser.add_argument(
        "--no-plot", action="store_true",
        help="Collect JSONL data without producing CSV and plots",
    )
    parser.add_argument(
        "--point-labels", action="store_true",
        help="Label Pareto points with batch size and parallelism",
    )
    parser.add_argument(
        "--axis-scale", choices=("linear", "log"), default="linear",
        help="Plot axes using linear or base-2 logarithmic scale "
             "(default: linear)",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.dense_feedback_baseline and not args.dense_feedback_dir:
        raise ValueError("--dense-feedback-baseline requires --dense-feedback-dir")
    if args.dense_feedback_dir:
        os.environ["ROOFLANG_DENSE_FEEDBACK_DIR"] = str(args.dense_feedback_dir.resolve())
    if args.dense_feedback_baseline:
        os.environ["ROOFLANG_DENSE_FEEDBACK_BASELINE"] = str(args.dense_feedback_baseline.resolve())
    _select_model(args.model)
    if args.hybrid_batch_sizes is not None and any(b<1 for b in args.hybrid_batch_sizes):
        raise ValueError("--hybrid-batch-sizes must be positive")
    if args.max_batch_size is not None and args.max_batch_size<1:
        raise ValueError("--max-batch-size must be positive")
    if args.workers <= 0:
        raise ValueError("--workers must be positive")
    if args.batch_multipliers is not None and any(
            multiplier <= 0 for multiplier in args.batch_multipliers):
        raise ValueError("--batch-multipliers must be positive")
    if args.plot_batch_sizes is not None and any(
            batch_size <= 0 for batch_size in args.plot_batch_sizes):
        raise ValueError("--plot-batch-sizes must be positive")
    if args.plot_cp_degrees is not None and any(
            cp <= 0 for cp in args.plot_cp_degrees):
        raise ValueError("--plot-cp-degrees must be positive")
    if args.plot_dcp_degrees is not None and any(
            dcp <= 0 for dcp in args.plot_dcp_degrees):
        raise ValueError("--plot-dcp-degrees must be positive")

    def write_requested_outputs(records: Sequence[dict]) -> None:
        write_outputs(
            args.output_dir, records, args.model,
            point_labels=args.point_labels,
            axis_scale=args.axis_scale)
        if (any(r.get("parallel_family") == "hybrid" for r in records)
                and not args.plot_dcp_degrees):
            write_strategy_outputs(args.output_dir, records, args.model,
                                   args.point_labels, args.axis_scale)
        if args.plot_cp_degrees:
            write_cp_comparison_outputs(
                args.output_dir, records, args.model,
                args.plot_cp_degrees, axis_scale=args.axis_scale,
                point_labels=args.point_labels)
        if args.plot_dcp_degrees:
            dcp_records = [
                record for record in records
                if record.get("workload") in args.workloads
            ]
            write_dcp_comparison_outputs(
                args.output_dir, dcp_records, args.model,
                args.plot_dcp_degrees, axis_scale=args.axis_scale,
                point_labels=args.point_labels,
                timings=args.plot_dcp_timings)
        for batch_size in sorted(set(args.plot_batch_sizes or [])):
            batch_records = [
                record for record in records
                if record.get("batch_size") == batch_size
            ]
            if not batch_records:
                raise ValueError(
                    f"No batch size {batch_size} records in "
                    f"{args.output_dir / 'raw_results.jsonl'}")
            write_outputs(
                args.output_dir / f"batch_{batch_size}",
                batch_records, args.model,
                point_labels=args.point_labels,
                axis_scale=args.axis_scale,
                fixed_batch_size=batch_size)
            if any(r.get("parallel_family") == "hybrid" for r in batch_records):
                write_strategy_outputs(args.output_dir / f"batch_{batch_size}", batch_records,
                                       args.model, args.point_labels, args.axis_scale)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    raw_path = args.output_dir / "raw_results.jsonl"
    if args.overwrite and raw_path.exists():
        raw_path.unlink()
    existing = _read_jsonl(raw_path)

    if args.plot_only:
        if not existing:
            raise ValueError(f"No records found in {raw_path}")
        write_requested_outputs(existing)
        return 0

    cases = list(enumerate_cases(
        workloads=args.workloads,
        hardware_names=args.hardware,
        gpu_counts=args.gpu_counts,
        batch_multipliers=args.batch_multipliers,
        pp_degrees=args.pp_degrees,
        max_batch_size=args.max_batch_size,
        parallel_families=args.parallel_families,
        hybrid_batch_sizes=args.hybrid_batch_sizes,
        dcp_degrees=args.dcp_degrees,
        attn_tp_degrees=args.attn_tp_degrees,
    ))
    grow_batches = set()
    if args.batch_multipliers is None and args.max_batch_size is None:
        grow_batches=set(args.parallel_families)
        if args.hybrid_batch_sizes is not None:grow_batches.discard('hybrid')
    if args.dry_run:
        if "hybrid" in args.parallel_families:
            print(f"Hybrid: {sum(c.parallel_family == 'hybrid' for c in cases)} "
                  f"{'batch sweeps (double until OOM)' if 'hybrid' in grow_batches else 'explicit cases'}; "
                  f"batches={args.hybrid_batch_sizes or 'legal quantum x multipliers'}, "
                  f"ATP={args.attn_tp_degrees or 'stage divisors'}, DCP={args.dcp_degrees or [1]}")
            for c in cases:
                if c.parallel_family=='hybrid':
                    print(f"  {c.display_id} (PP={len(c.pp_partition)}, layers={c.pp_partition})")
        if grow_batches and "hybrid" not in args.parallel_families:
            print(
                f"Generated {len(cases)} batch sweeps; "
                "each doubles until baseline OOM"
            )
        else:
            print(f"Generated {len(cases)} cases")
            if grow_batches:
                print(f"Auto-growing families: {', '.join(sorted(grow_batches))}; listed batches are sweep seeds.")
        return 0

    if 'hybrid' in args.parallel_families:
        _check_run_manifest(args.output_dir, existing)
    latest_records = {record["case_id"]: record for record in existing}
    completed_ids = {
        case_id for case_id, record in latest_records.items()
        if not args.rerun_failures or record.get("status") == "ok"
    }
    cases_by_id = {case.case_id: case for case in cases}
    baseline_oom_cutoffs = {}
    if not args.rerun_failures:
        for case_id, record in latest_records.items():
            if record.get("status") != "oom":
                continue
            try:
                key = _record_sweep_key(record)
                batch_size = record["batch_size"]
            except KeyError:
                case = cases_by_id.get(case_id)
                if case is None:
                    continue
                key = _sweep_key(case)
                batch_size = case.batch_size
            baseline_oom_cutoffs[key] = min(
                batch_size,
                baseline_oom_cutoffs.get(key, batch_size),
            )
    remaining = sum(
        len(sweep) for sweep in
        _pending_sweeps(
            cases, completed_ids, baseline_oom_cutoffs, grow_batches)
    )
    if grow_batches:
        progress = (
            f"Generated {len(cases)} batch sweeps; {remaining} ready")
    else:
        progress = f"Generated {len(cases)} cases; {remaining} remaining"
    print(f"{progress}; workers={args.workers}", flush=True)
    new_records = _run_parallel(
        cases, args.workers, raw_path, completed_ids,
        baseline_oom_cutoffs, grow_batches)
    records = existing + new_records
    if not args.no_plot:
        write_requested_outputs(records)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
