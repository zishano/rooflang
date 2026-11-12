"""Generate additional legal batches between an existing sweep's probes.

This supplements the original doubling sweeps; it never replaces their
required cases or changes simulation, feasibility, or frontier evaluation.
Use records from the source state being explored, since OOM bounds can move.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from dataclasses import asdict
from decimal import Decimal, ROUND_FLOOR
from pathlib import Path

from rooflang.programs.experiments.find_pareto_frontier import (
    Case, ParallelConfig, WORKLOADS, batch_quantum,
)


def refinement_cases(records, relative_step=Decimal("0.04")):
    """Refine every recorded sweep up to its first recorded baseline OOM.

    Integer quantum steps are exhaustive where a relative step would be
    smaller than one quantum. Existing identities are omitted only from the
    additional manifest, and errors are not interpreted as capacity bounds.
    """
    relative_step = Decimal(str(relative_step))
    if not 0 < relative_step < 1:
        raise ValueError("relative_step must be between zero and one")
    sweeps = defaultdict(list)
    existing = {record["case_id"] for record in records}
    for record in records:
        key = tuple(record[name] for name in (
            "workload", "hardware", "n_gpus", "cp", "dp", "ep"))
        sweeps[(*key, tuple(record["pp_partition"]))].append(record)
    for key, sweep in sorted(sweeps.items()):
        workload, hardware, n_gpus, cp, dp, ep, partition = key
        ooms = [r["batch_size"] for r in sweep if r.get("status") == "oom"]
        if not ooms:
            raise ValueError(f"Sweep has no baseline OOM bound: {key}")
        config = ParallelConfig(cp, dp, ep, partition)
        stage, context = WORKLOADS[workload]
        quantum = batch_quantum(stage, context, config)
        batch = quantum
        while batch < min(ooms):
            case = Case(workload, hardware, n_gpus, batch, cp, dp, ep, partition)
            if case.case_id not in existing:
                yield case
            grown = int((Decimal(batch) * (1 + relative_step) / quantum)
                        .to_integral_value(rounding=ROUND_FLOOR)) * quantum
            batch = max(batch + quantum, grown)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--relative-step", type=Decimal, default=Decimal("0.04"))
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve():
        raise ValueError("Input records and output manifest must differ")
    records = [json.loads(line) for line in args.input.read_text().splitlines()
               if line.strip()]
    cases = [asdict(case) for case in refinement_cases(records, args.relative_step)]
    args.output.write_text(json.dumps(cases, indent=2) + "\n")
    print(f"Generated {len(cases)} additional legal cases")


if __name__ == "__main__":
    main()
