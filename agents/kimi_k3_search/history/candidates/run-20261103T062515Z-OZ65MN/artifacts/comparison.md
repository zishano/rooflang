# Kimi-K3 stage-5 comparison (fusion checkpoint)

This checkpoint adds three graph changes to the retained edge-TP plus physical-placement candidate: DCP attention packing/merge fusion (EXP-003), MoE norm/up/two-join fusion (EXP-004), and routed expert up/down fusion (EXP-002). All preserve the external strategy and therefore are A-track implementation changes.

Against the immediate retained parent, the combined gains are +1.8246%/+1.7362%/+4.7448% at decode-8k B8/B128/B512 and +1.8205%/+1.7234%/+4.6543% at decode-16k. All pairs are ok, contract PASS and overlapped-memory feasible; Original/state-ready also improve. Because every parent increment is below 5%, the new code is classified NO_INCREMENT, not NEW_IMPLEMENTATION_GAIN. The previously reported EXP-001/005 and B-track strategy-selection gains remain unchanged and are not re-counted.

Fresh Dense Feedback succeeded and is indexed in `analysis_index.json`. PP4/PP8 candidate smoke cases passed, but their immutable-initial same-strategy baselines are missing. The run remains ACTIVE_INCOMPLETE: it does not claim full action-domain coverage or global optimality. Overlapped throughput is an ideal simulator projection, not real GPU acceleration or an executed schedule.

## Retention decision

EXP-002/003/004 were reverted because their combined immediate-parent gain remained below 5%. `hybrid.py` and `mla_parallel.py` are byte-exact to the pre-trial retained parent. The targeted frozen suite reports 22 passed and one inherited failure, `test_pp_projection_does_not_span_whole_model`, which reproduces after revert. Therefore this checkpoint remains ACTIVE_INCOMPLETE and does not claim final acceptance.
