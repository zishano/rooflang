"""Read-only source/trace audit; writes stage04 aggregate artifacts only."""
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]


def save(name,value):
    (HERE/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')


def main():
    planned=json.loads((HERE/'planned_cases.json').read_text())['planned']
    repeat_id='repeat-hybrid-b8-l131072-c8'
    if (HERE/'runs'/repeat_id/'record.json').exists():
        planned.append({'id':repeat_id,'repeat_of':'full-hybrid-b8-l131072-c8'})
    records=[];costs={};manifests={};checks={}
    for case in planned:
        d=HERE/'runs'/case['id']
        r=json.loads((d/'record.json').read_text())
        if 'repeat_of' in case:r['repeat_of']=case['repeat_of']
        manifest=json.loads((d/'manifest.json').read_text())
        assert r['status']!='started',f'unfinished {case}'
        assert r['full_model'] and r['layers']==93
        for file,expected in manifest['source_hashes'].items():
            assert hashlib.sha256((ROOT/file).read_bytes()).hexdigest()==expected,file
        records.append(r);manifests[case['id']]=manifest
        if (d/'costs.json').exists():costs[case['id']]=json.loads((d/'costs.json').read_text())
        if r['status']!='ok':continue
        c=costs[case['id']]
        assert c['layer_types']=={'KDA':69,'MLA':24}
        labels=Counter();layers=Counter();end={};state_end=0
        with gzip.open(d/'trace.jsonl.gz','rt') as f:
            for line in f:
                e=json.loads(line)
                labels[e['label']]+=1
                if e['layer'] is not None:layers[e['layer']]+=1
                assert e['stream']==0
                end[e['label']]=max(end.get(e['label'],0),e['end_us'])
                if e['label'] in ('state_store','kv_preload','state_preload'):
                    state_end=max(state_end,e['end_us'])
        if r['mode']=='hybrid':
            assert labels['Sampling']==1
            assert labels['recurrent']==69*8
            assert labels['state_store']==69*8
            assert labels['global_norm']==69
            assert labels['q_absorb']==24*8 and labels['value_project']==24*8
            assert labels['TokenDispatch']==92 and labels['TokenCombine']==92
            assert set(layers)==set(range(93))
            assert end['full_state_ready']>=state_end
            assert end['full_state_ready']>=end['Sampling']
            assert c['physical_weight_bytes']==c['declared_weight_bytes']
        checks[case['id']]={'trace_labels':dict(labels),'traced_layer_count':len(layers),
                            'state_write_before_completion':state_end<=r['preload_us']+r['state_ready_us']+1e-6,
                            'all_default_stream':True,'source_hashes_match':True}
    assert len({json.dumps(m['source_hashes'],sort_keys=True) for m in manifests.values()})==1
    pairs=[]
    for b,ctx in ((1,8192),(1,131072),(8,131072)):
        rs={r['dcp']:r for r in records if r['mode']=='hybrid' and r['batch']==b and r['context']==ctx and 'repeat_of' not in r}
        if all(rs[c]['status']=='ok' for c in (1,8)):
            a,z=rs[1],rs[8]
            assert costs[a['run_id']]['physical_weight_bytes']==costs[z['run_id']]['physical_weight_bytes']
            pairs.append({'batch':b,'context':ctx,'baseline':'TP8/DCP1','candidate':'TP8/DCP8',
                'latency_reduction_fraction':1-z['token_ready_us']/a['token_ready_us'],
                'same_batch_throughput_gain_fraction':a['token_ready_us']/z['token_ready_us']-1})
    dpa=next(r for r in records if r['mode']=='dpa')
    comparisons=[]
    if dpa['status']=='ok':
        for r in records:
            if r['mode']=='hybrid' and r['batch']==8 and r['context']==dpa['context'] and r['status']=='ok' and 'repeat_of' not in r:
                comparisons.append({'candidate':r['run_id'],'baseline':dpa['run_id'],
                    'latency_reduction_fraction':1-r['token_ready_us']/dpa['token_ready_us'],
                    'same_batch_throughput_gain_fraction':dpa['token_ready_us']/r['token_ready_us']-1})
    repeats=[]
    for r in records:
        if 'repeat_of' in r:
            original=next(x for x in records if x['run_id']==r['repeat_of'])
            delta=abs(r['token_ready_us']-original['token_ready_us'])
            relative=delta/original['token_ready_us']
            repeats.append({'repeat':r['run_id'],'original':r['repeat_of'],
                            'absolute_latency_difference_us':delta,'relative_difference':relative})
            assert relative<0.001,'repeat variability exceeds 0.1%; inspect scheduler before reporting gain'
    (HERE/'raw_results.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records))
    save('baseline_manifest.json',{'runs':manifests,'planned_cases':planned,
         'not_historical_reproduction':True,'fixture_excluded':'fixture-b1-c8 had wrong initial expert placement; retained for debugging only'})
    save('cost_summary.json',{'runs':costs,'checks':checks,'paired_dcp_comparisons':pairs,
                              'same_batch_dpa_comparisons':comparisons,'repeatability':repeats})
    print(json.dumps({'statuses':dict(Counter(r['status'] for r in records)),
                      'dcp_comparisons':pairs,'dpa_comparisons':comparisons},ensure_ascii=False,indent=2))


if __name__=='__main__':main()
