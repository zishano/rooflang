"""Public-input independent implementation and physical placement policy."""
import hashlib,json
BASE_COMMON=['projection_columns', 'expert_bundle', 'share_broadcasts', 'mla_output_bundle', 'kda_projection_bundle', 'moe_local_combine', 'mla_query_bundle', 'kda_output_bundle']
COMMON=['projection_columns', 'expert_bundle', 'share_broadcasts', 'mla_output_bundle', 'kda_projection_bundle', 'moe_local_combine', 'mla_query_bundle', 'kda_output_bundle', 'uneven_mla_columns', 'mla_subset_broadcast', 'mla_input_bundle']
CONDITIONAL={'tp>1': ['distributed_KDA_norm'], 'pp>1': ['pp_boundary_release']}
INDEPENDENT_POLICY={'revision': 'independent-I54-v1', 'priority': 'first matching base rule, then state rule', 'rules': [{'condition': {'contexts': [8192, 16384], 'pp': [1, 2, 4], 'batch_le': 7}, 'branch_id': 'tiny_owner_hbm', 'passes': ['projection_columns', 'expert_bundle', 'share_broadcasts', 'mla_output_bundle', 'kda_projection_bundle', 'moe_local_combine', 'mla_query_bundle', 'kda_output_bundle', 'uneven_mla_columns', 'mla_subset_broadcast', 'mla_input_bundle', 'expert_owner_bundle'], 'conditional_passes': {'tp>1': ['distributed_KDA_norm'], 'pp>1': ['pp_boundary_release']}, 'threshold_basis': 'I26 tiny HBM fallback verified at low batches; no offload gain extrapolated from B8.'}, {'condition': {'contexts': [8192, 16384], 'pp': [1, 2, 4], 'batch_le': 13}, 'branch_id': 'low_owner_dram4', 'passes': ['projection_columns', 'expert_bundle', 'share_broadcasts', 'mla_output_bundle', 'kda_projection_bundle', 'moe_local_combine', 'mla_query_bundle', 'kda_output_bundle', 'uneven_mla_columns', 'mla_subset_broadcast', 'mla_input_bundle', 'expert_owner_bundle', 'expert_dram_1_28'], 'conditional_passes': {'tp>1': ['distributed_KDA_norm'], 'pp>1': ['pp_boundary_release']}, 'threshold_basis': 'B*3584*4+3072*2+2*128*128*2+128*4<=256KiB; conservative implementation scratch bound'}, {'condition': {'contexts': [8192, 16384], 'pp': [1, 2, 4]}, 'branch_id': 'bulk_dram2', 'passes': ['projection_columns', 'expert_bundle', 'share_broadcasts', 'mla_output_bundle', 'kda_projection_bundle', 'moe_local_combine', 'mla_query_bundle', 'kda_output_bundle', 'uneven_mla_columns', 'mla_subset_broadcast', 'mla_input_bundle', 'expert_dram_1_56'], 'conditional_passes': {'tp>1': ['distributed_KDA_norm'], 'pp>1': ['pp_boundary_release']}}, {'condition': {'contexts': [8192, 16384], 'pp': [8]}, 'branch_id': 'pp8_dram5', 'passes': ['projection_columns', 'expert_bundle', 'share_broadcasts', 'mla_output_bundle', 'kda_projection_bundle', 'moe_local_combine', 'mla_query_bundle', 'kda_output_bundle', 'expert_dram_5_112'], 'conditional_passes': {'tp>1': ['distributed_KDA_norm'], 'pp>1': ['pp_boundary_release']}, 'threshold_basis': 'I37/I40 allfractions0..8; I48 bothcontexts B8/32/64/128 and feasible192 positive5/112; pureHBMparent infeasiblepoints no percentage. Samepass allbatches, no oraclecapacityfallback. B1 partitioncombination and nearcapacity require actualvalidation.'}, {'condition': 'otherwise', 'branch_id': 'initial', 'passes': []}], 'state_rules': {'condition': {'pp': 1, 'ATP': 8, 'DCP': 8, 'contexts': [8192, 16384]}, 'priority': 'first upper bound matches', 'rules': [{'batch_le': 128, 'pass': 'peer_kda_state', 'branch_suffix': '+peer4'}, {'batch_le': 256, 'pass': 'peer_kda_state_16', 'branch_suffix': '+peer16'}, {'contexts': [16384], 'pass': 'peer_kda_state_64', 'branch_suffix': '+peer64'}, {'contexts': [8192], 'batch_le': 1024, 'pass': 'peer_kda_state_128', 'branch_suffix': '+peer128'}, {'otherwise': 'local state', 'branch_suffix': ''}], 'basis': 'I51 period64 positive16kB512/1024/1159, period128 positive8kB512/1024 but negative1381; context-specific conservative1024 endpoint fixed before unseen384/768/1023/1025/1093. Existing128/256 boundaries remain. I53 all sparse-combinations screened; peer1/2 combinations regress high/capacity despite isolated512gain, so use statealone broadbranch. Not an optimalcrossover claim.'}, 'common_basis': 'I29 exactblock sharding and I30 communication/fusion ablations; I31 103bothfeasible pairs across19EP>1 strategies atB8/128/512 allpositive. Smallestbatch and actualselector coverage stillpending. Stable construction I35 removes observed own-source frozenset order variability, not a separate hardware utilization claim.', 'scope': 'GB300x8 hybrid decode8k/16k, fixedexternalconfiguration; physicalweight/state peer ownership unchanged; externalpartitionselection separatelyBtrack', 'weight_rules': {'condition': {'pp': 1, 'ATP': 8, 'DCP': 8, 'contexts': [8192, 16384]}, 'rules': [{'batch_le': 3, 'pass': 'peer_expert_8_112', 'branch_suffix': '+expertpeer8'}, {'batch_le': 13, 'pass': 'peer_expert_16_112', 'branch_suffix': '+expertpeer16'}], 'basis': 'I39/I41/I43 peer8 positive allintegers1..13; I45/I47 peer16 positive4/7/8/10/13 and negative1; conservative lowerbound4 before heldout5/6/9/11/12; upper13 inherited actual owner scratch256KiB and measured13/14 discontinuity. Publicbatch integer only, no case lookup. Numerator12B1 slightlyfaster but omitted to keep conservative tiny fallback. Domain1..3 peer8 already fullyseen; disclose finitecoverage.'}, 'rotation_rule': {'condition': {'pp': 1, 'ATP': 8, 'DCP': 8, 'contexts': [8192, 16384], 'batch_eq': 1}, 'pass': 'layer_rotation_block8', 'branch_suffix': '+rotate8', 'basis': 'I52/I52b fullrotations and block24 negative; block8 atB1 +0.312% bothcontexts, Original ~0.324%worse, B128/1024negative, so B1-only finite branch. Conservative B classification because layer-wise physical GPU duties change; no unseeninteger within B1 domain, not generalized.'}}
INDEPENDENT_POLICY_HASH=hashlib.sha256(json.dumps(INDEPENDENT_POLICY,sort_keys=True).encode()).hexdigest()
def select_independent(pp,tp,batch,context,dcp=1):
    for rule in INDEPENDENT_POLICY['rules']:
        c=rule['condition']
        if c=='otherwise':return rule['branch_id'],()
        if context not in c['contexts'] or pp not in c['pp'] or batch>c.get('batch_le',float('inf')):continue
        passes=list(rule['passes']);branch=rule['branch_id']
        if tp>1:passes+=rule['conditional_passes']['tp>1']
        if pp>1:passes+=rule['conditional_passes']['pp>1']
        if pp==1 and tp==8 and dcp==8:
            for state in INDEPENDENT_POLICY['state_rules']['rules']:
                if context not in state.get('contexts',[8192,16384]):continue
                if batch<=state.get('batch_le',float('inf')):
                    if 'pass'in state:passes.append(state['pass'])
                    branch+=state['branch_suffix'];break
            for weight in INDEPENDENT_POLICY['weight_rules']['rules']:
                if batch<=weight['batch_le']:
                    passes.append(weight['pass']);branch+=weight['branch_suffix'];break
            if batch==1:
                rotation=INDEPENDENT_POLICY['rotation_rule'];passes.append(rotation['pass']);branch+=rotation['branch_suffix']
        return branch,tuple(passes)
    raise AssertionError('missing fallback')

POLICY={'revision': 'history-H69-batch-regime-v1', 'domain': {'hardware': 'gb300', 'gpus': 8, 'contexts': [8192, 16384], 'PP': [1, 2, 4, 8], 'legal': 'EP=8/PP;ADP*ATP=EP;ATP%DCP=0;batch%ADP=0;positive integer batch'}, 'priority': 'independent base/fallback, shared passes, PP8 owner or ETP1 bulk, then state override; deterministic, no result lookup', 'common_passes': ['history_dcp_bundle', 'history_kda_stagewide', 'history_moe_adds'], 'ffn': {'pp': [2, 4], 'passes': ['paired_ffn', 'ffn_pair_bundle'], 'basis': 'H62/H63 low,middle,high bothcontexts actual all eligible paired positive, H66 ETP1 combinations positive'}, 'grouped': {'pp': [1, 2, 4], 'batch_ge': 14, 'pass': 'history_expert_tp_1', 'extra_pass': 'history_merge_output', 'basis': '13 is bounded owner scratch endpoint. H64/H66 groupEEP=EP ETP1 reduces replicated expert buffers/dispatch remote writes; B14/16/32/55/56/57/64 and mid/high positive bothcontexts. ETP2/4/full screened and state combinations screened. No lower weight readfraction.'}, 'pp8_owner': {'pp': 8, 'batch_le': 13, 'passes': ['history_single_owner', 'expert_owner_bundle', 'expert_dram_10_112'], 'basis': 'Explicit singleowner zero-init, same expert/index strategy. H65/H66/H67/H68 rates0..12/16/24/32/56/full;10positiveB1/8/13 bothcontexts.11fasterB1/8 but slower13; conservative same10 across bounded low domain, not perpointfastest. Scratch <=256KiB ends13.'}, 'local_state': {'pp': 1, 'ATP': 8, 'DCP': 8, 'batch_ge': 768, 'basis': 'H66/H67 local state beats periods16/32/64/128 at1024/capacity; H68 unseen768 positive1.30%16k,1.94%8k vs inherited state+merge.512 inherited beats local so conservative768 threshold chosen before actual767/769/896 verification.'}, 'fallback': 'Exact independent-I54 policy for unsupported contexts; no claimed generalization outside registered domain', 'classification': 'KDA stage layout and grouped expert routing B when logical duties change; DCP/merge/MoE/owner fusions A relative same strategy; physicalDRAM/state placement A; initial-to-final common projection layout B', 'not_final': 'Exploratory actual-selector version pending complete boundary/PP/capacity regressions and fresh final replay'}
POLICY['high_weight']={'condition':{'pp':1,'ATP':8,'DCP':8,'context':8192,'batch_ge':768,'batch_le':1362},'pass':'expert_dram_1_112','basis':'H70/H71 ETP1 physicalDRAM0/1/2/3/4/5/8;1positive8k768/896/1024/1152/1280 and negative16k. Restore2above capacity-safe bound. 1362 follows affine HBM proposal1152/1280 and H72actual1362=287.94154926GB;1363fallback remainsfeasible. H72heldout832/960/1200/1333 positive; forcedDRAM1 abovebound separatelydiagnostic. Lower768 conservative positive screen, not exact optimum.'}
POLICY['revision']='history-H72-batch-regime-v2'
POLICY["independent_base"]=INDEPENDENT_POLICY
POLICY.pop('not_final',None)
POLICY_HASH=hashlib.sha256(json.dumps(POLICY,sort_keys=True).encode()).hexdigest()

def select(pp,tp,batch,context,dcp=1):
    old_branch,old_passes=select_independent(pp,tp,batch,context,dcp)
    if old_branch=='initial':return old_branch,old_passes
    passes=list(old_passes)+POLICY['common_passes']
    branch='history.'+old_branch.split('+')[0]
    if pp in POLICY['ffn']['pp']:passes+=POLICY['ffn']['passes']
    if pp==8 and batch<=POLICY['pp8_owner']['batch_le']:
        passes=[p for p in passes if not(p.startswith('expert_dram')or p=='offload_expert_weights')]+POLICY['pp8_owner']['passes']
        branch='history.pp8_owner_dram10'
    elif pp in POLICY['grouped']['pp'] and batch>=POLICY['grouped']['batch_ge']:
        passes=[p for p in passes if not p.startswith('peer_expert')]+[POLICY['grouped']['pass'],POLICY['grouped']['extra_pass']]
        branch='history.bulk_eep_ep_etp1'
    if pp==1 and tp==8 and dcp==8 and batch>=POLICY['local_state']['batch_ge']:
        passes=[p for p in passes if not p.startswith('peer_kda_state')]
    high=POLICY['high_weight']['condition']
    if pp==high['pp'] and tp==high['ATP'] and dcp==high['DCP'] and context==high['context'] and high['batch_ge']<=batch<=high['batch_le']:
        passes=[p for p in passes if not p.startswith('expert_dram')]+[POLICY['high_weight']['pass']]
        branch+='.dram1_capacity_safe'
    state=next((p.removeprefix('peer_kda_state')or '_4'for p in passes if p.startswith('peer_kda_state')),None)
    branch+='.state_peer'+state if state else '.state_local'
    weight=next((p.removeprefix('peer_expert_')for p in passes if p.startswith('peer_expert_')),None)
    if weight:branch+='.expertpeer_'+weight
    if 'layer_rotation_block8'in passes:branch+='.rotate8'
    if pp in POLICY['ffn']['pp']:branch+='.paired_ffn'
    return branch,tuple(dict.fromkeys(passes))
