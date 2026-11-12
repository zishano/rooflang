"""Lock, reread, merge, and update the shared history bind in place."""

from pathlib import Path

path = Path('/workspace/rooflang/agents/kimi_k3_search/OPTIMIZATION_SKELETON.md')
marker = '### Run evidence: stage5-dual-track-2026-11-03-current'
addition = r'''

### Run evidence: stage5-dual-track-2026-11-03-current

- **EXP-001 additional evidence**: on the current hybrid graph, moving the unchanged shared-expert up/down chain to each PP stage's last rank and routed-down to the penultimate rank improved the fixed PP1/EP8/ADP1/ATP8/DCP8 parent by +22.513%/+12.831%/+4.825%/+3.456% overlapped throughput at 8k B1/B8/B128/B512. All 16 screened B128 PP1/PP2 strategies improved (+2.547% to +4.825%); no strategy regression was observed. The physical move preserves logical shards and leaves remote tensor traffic to placement accounting. Evidence: `/workspace/artifacts/parent_increment_comparison.csv` and `evaluations/exp001-placement-b128-strategies/raw_results.jsonl`.
- **EXP-005 additional evidence and combination boundary**: explicit Embedding hidden-column and logits vocabulary-column slices with Gather restoration reproduced +12.126%/+10.490%/+8.026% at 8k B1/B2/B4, but only +4.931% at B8 and +0.212% at B512. It reduced peak overlapped HBM by about 4.11GB; 8k B1024 changed OOM→feasible, while 16k B1024 remained OOM. Some B128 ATP2/PP2 configurations regressed up to 0.506%, so unconditional cross-strategy enablement is unsafe. Combined with EXP-001, same-strategy initial→final gains were +37.369% at 8k B1, +18.395% at B8, +5.449% at B128 and +3.675% at B512. Evidence: `/workspace/artifacts/matched_case_comparison.csv`.
- **EXP-006 replication**: independent initial-source enumeration reproduced ADP8/ATP1/DCP1→ADP1/ATP8/DCP8 gains of +51.439% at 8k B8 and +10.447% at B128; B512 was only +3.107% and Original latency regressed 8.159%. This remains strategy selection and is not added to implementation percentages.
- **Validation boundary**: Dense Feedback failed on tensorless `KeepAlive` device inference, so layer/device/operator critical-path detail is unavailable. EXP-002/003/004/010 remain pending or need development support; this run does not establish a global stopping bound. Full migration states are in `/workspace/artifacts/history_transfer_results.jsonl`.
'''
with path.open('r+', encoding='utf-8') as f:
    current = f.read()
    if marker not in current:
        f.seek(0, 2)
        if current and not current.endswith('\n'):
            f.write('\n')
        f.write(addition)
        f.flush()
