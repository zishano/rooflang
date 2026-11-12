"""Build the auditable Stage-05 hybrid target domain and coverage table.

This helper is reporting/search orchestration only.  It does not construct or
modify a model graph and deliberately mirrors the frozen hybrid legality rules.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path


ARTIFACTS = Path("/workspace/artifacts")
BATCHES = (1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024)
WORKLOADS = (("decode-8k", 8192), ("decode-16k", 16384))
PARTITIONS = {
    1: (93,),
    2: (47, 46),
    4: (24, 23, 23, 23),
    8: (12, 12, 12, 12, 12, 11, 11, 11),
}


def cases():
    for workload, context in WORKLOADS:
        for pp in (1, 2, 4, 8):
            ep = 8 // pp
            for atp in (1, 2, 4, 8):
                if ep % atp:
                    continue
                adp = ep // atp
                for dcp in (1, 2, 4, 8):
                    if atp % dcp:
                        continue
                    for batch in BATCHES:
                        legal = batch % adp == 0
                        yield {
                            "workload": workload,
                            "context": context,
                            "batch_size": batch,
                            "parallel_family": "hybrid",
                            "pp": pp,
                            "pp_partition": list(PARTITIONS[pp]),
                            "ep": ep,
                            "attn_tp": atp,
                            "attn_dp": adp,
                            "dcp": dcp,
                            "legality": "LEGAL" if legal else "INVALID",
                            "exclusion_reason": "" if legal else f"batch {batch} is not divisible by ADP {adp}",
                        }


def identity(c):
    return (c["workload"], c["batch_size"], c["pp"], tuple(c["pp_partition"]),
            c["ep"], c["attn_tp"], c["attn_dp"], c["dcp"])


def main():
    target = list(cases())
    completed = {
        ("decode-8k", 8, 1, (93,), 8, 1, 8, 1),
        ("decode-8k", 128, 1, (93,), 8, 4, 2, 1),
        ("decode-8k", 128, 2, (47, 46), 4, 4, 1, 1),
    }
    screen_keys = {
        # Low/mid/high representatives, topology extremes, DCP and context.
        ("decode-8k", 8, 1, 8, 1), ("decode-8k", 128, 1, 4, 1),
        ("decode-8k", 512, 1, 8, 8), ("decode-8k", 8, 2, 4, 4),
        ("decode-8k", 128, 4, 2, 2), ("decode-8k", 512, 8, 1, 1),
        ("decode-16k", 8, 1, 8, 1), ("decode-16k", 128, 2, 4, 4),
        ("decode-16k", 512, 4, 2, 2), ("decode-16k", 1024, 8, 1, 1),
    }
    screen = [c for c in target if c["legality"] == "LEGAL" and
              (c["workload"], c["batch_size"], c["pp"], c["attn_tp"], c["dcp"]) in screen_keys]
    done = [c for c in target if identity(c) in completed]
    pending = [c for c in target if c["legality"] == "LEGAL" and identity(c) not in completed]

    protocol_path = ARTIFACTS / "protocol.json"
    protocol = json.loads(protocol_path.read_text())
    protocol.update({
        "search_scope_revision": "multi-batch-structural-v1",
        "search_scope_revision_reason": (
            "The retained three-point/DCP1/PP1-2 screen was historical ordering only. "
            "The revised domain explicitly audits every legal PP/ATP/ADP/DCP and B1-1024 "
            "for decode-8k and decode-16k; screening controls order, never target membership."
        ),
        "S_target": target,
        "S_screen": screen,
        "S_completed": done,
        "S_pending": pending,
        "scope_counts": {
            "audit_cells": len(target),
            "legal_target_cases": sum(c["legality"] == "LEGAL" for c in target),
            "static_invalid_cells": sum(c["legality"] == "INVALID" for c in target),
            "completed_pairs": len(done),
            "pending_legal_pairs": len(pending),
            "screen_cases": len(screen),
        },
        "execution_order": [
            "paired S_screen initial-source baselines and current H10 candidates",
            "expand promising mechanisms across complete affected batch curves",
            "fill remaining legal decode-8k topology curves",
            "fill decode-16k validation curves and measured OOM boundaries",
            "rerun final source for every applicable baseline identity and recompute F_old/F_final/F_union",
        ],
        "scope_stop_condition": (
            "S_screen is not a stopping set. Continue S_pending and structural hypotheses until "
            "the prompt's complete-domain or evidence-backed exclusion and quantitative stop gates hold."
        ),
    })
    protocol_path.write_text(json.dumps(protocol, indent=2) + "\n")

    fields = list(target[0]) + ["baseline_status", "baseline_fingerprint",
                                "candidate_status", "candidate_fingerprint", "pending_reason"]
    with (ARTIFACTS / "coverage.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for c in target:
            row = dict(c)
            if c["legality"] == "INVALID":
                row.update(baseline_status="INVALID", candidate_status="INVALID", pending_reason=c["exclusion_reason"])
            elif identity(c) in completed:
                row.update(baseline_status="ok", baseline_fingerprint="59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f",
                           candidate_status="ok", candidate_fingerprint="5690ef6c7c4076c3d71db9e81c07378d033ecd8c5aae44eb210f85bedc448c32",
                           pending_reason="")
            else:
                row.update(baseline_status="PENDING", candidate_status="PENDING",
                           pending_reason="paired simulation pending")
            writer.writerow(row)


if __name__ == "__main__":
    main()
