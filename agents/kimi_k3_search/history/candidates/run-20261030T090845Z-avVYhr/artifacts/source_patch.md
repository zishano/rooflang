# Current whitelist source patch

Only `programs/models/kimi_k3/hybrid.py` differs from the initial whitelist snapshot.

- MLA query path: `wq_b`, layout materialization and `q_absorb` are represented by one same-rank mixed-work `CostOp`; former consumers are reconnected exactly.
- MLA output path: `value_project`, layout materialization, `sigmoid_mul` and `wo` are represented by one two-input same-rank mixed-work `CostOp`; value/wo weights and resident-boundary completion control are retained.
- KDA output path: `sigmoid_mul` and `wo` are represented by one two-input same-rank mixed-work `CostOp`; recurrent/state-store paths are unchanged.
- Routed experts: each same-owner gated-up/down pair is represented as one tiled mixed-work `CostOp`; all physical weight/scale identities, expected weight-read fraction, dispatch input and combine output are retained.
- Dense/shared FFN: same-device up/down pairs are represented as tiled composites with unchanged arithmetic and physical weights.
- Physical placement: for MoE layers within each fixed PP stage, the shared-expert composite is placed on the last stage GPU and `routed_down` on the second-last stage GPU. Logical EP/ATP/ADP/DCP/PP factors, layer ownership and collective payloads are unchanged. Existing placement propagation accounts for stage-local tensor movement.

Current accepted source fingerprint: `5690ef6c7c4076c3d71db9e81c07378d033ecd8c5aae44eb210f85bedc448c32`.
Current `hybrid.py` SHA-256: `bcfc4e7a26f5bd205c82c7a4ffa552b783b03e57c952e576ed14d0856a57c3d8`.

The exact auditable difference is reproducible with:

`diff -u /workspace/artifacts/initial_source_snapshot/programs/models/kimi_k3/hybrid.py /workspace/rooflang/programs/models/kimi_k3/hybrid.py`
