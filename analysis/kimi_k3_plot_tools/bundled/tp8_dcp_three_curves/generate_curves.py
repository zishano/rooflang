#!/usr/bin/env python3
"""Three frozen-source batch trajectories. --capture once, then render from local copies."""
import argparse,csv,hashlib,json,math
from pathlib import Path
from datetime import datetime,timezone
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[1]
RUN=ROOT/'agents/kimi_k3_search/runs/run-20261103T120710Z-Ppf66L'
REPORT=RUN/'performance_report_20261106_full'
SNAPSHOT=RUN/'rooflang_20261106'
INITIAL='59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f'
P39='9d4fee00fe8d236979a088dd99d205c8dccbf3f4d6848bffae67db964040ac1f'
WORKLOADS=[f'decode-{n}k' for n in [8,16,32,64,128]]
X='tokens_per_s_user_overlapped';Y='tokens_per_s_gpu_overlapped'
SERIES=[('initial_tp8',INITIAL,1,'Initial TP8 / DCP1','#0072B2','o'),
        ('initial_tp8_dcp8',INITIAL,8,'Initial TP8 / DCP8','#D55E00','s'),
        ('optimized_tp8_dcp8',P39,8,'Optimized P39 TP8 / DCP8','#009E73','^')]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def matches(r):
    return (r.get('workload') in WORKLOADS and r.get('hardware')=='gb300' and r.get('n_gpus')==8
      and r.get('parallel_family')=='hybrid' and r.get('stage')=='decode' and r.get('pp_partition')==[93]
      and r.get('cp')==r.get('dp')==r.get('attn_dp')==1 and r.get('ep')==r.get('attn_tp')==8
      and r.get('dcp') in [1,8])
def capture():
    assert not (OUT/'capture_manifest.json').exists(),'Snapshot exists; omit --capture'
    m=read(SNAPSHOT/'SNAPSHOT_EVALUATION_MANIFEST.json');assert m['source_fingerprint']==P39
    for f,h in m['source_hashes'].items():assert sha(SNAPSHOT/f)==h,('snapshot has changed',f)
    maps=read(REPORT/'raw_path_map.json');sources={};selected={};provenance=[]
    refs=read(REPORT/'evidence/artifacts/compatible_initial_index.json')
    def load(local):
        if local not in sources:sources[local]=[json.loads(l) for l in (REPORT/local).read_text().splitlines() if l.strip()]
        return sources[local]
    def add(r,local,line):
        if not matches(r):return
        fp=r['source_fingerprint'];assert fp in [INITIAL,P39]
        if fp==P39 and r['dcp']!=8:return
        k=(fp,r['workload'],r['dcp'],r['batch_size'])
        if k in selected:
            old=selected[k]
            for f in [X,Y,'latency_ms','state_ready_ms','status','memory_feasible_overlapped','expert_tp','projection_tp']:
                assert old.get(f)==r.get(f),('conflicting duplicate',k,f)
            return
        selected[k]=r
        provenance.append({'key':k,'report_raw_file':local,'raw_line':line,'raw_file_sha256':sha(REPORT/local)})
    for ref in refs:
        local=maps[ref['path']];r=load(local)[int(ref['line'])-1]
        assert r==ref['record'] and r['source_fingerprint']==INITIAL
        add(r,local,ref['line'])
    seen=set()
    for raw,local in maps.items():
        if f'final-replay-{P39}/' not in raw or local in seen:continue
        seen.add(local)
        for n,r in enumerate(load(local),1):
            assert r['source_fingerprint']==P39
            add(r,local,n)
    rows=[r for k,r in sorted(selected.items())]
    for fp in [INITIAL,P39]:
        rr=[r for r in rows if r['source_fingerprint']==fp]
        for r in rr:
            expected=fp==P39
            assert bool(r.get('expert_tp',False))==expected and bool(r.get('projection_tp',False))==expected
    for f in ['evaluation_version','cache_scope','routing']:
        assert len({r.get(f) for r in rows})==1,('incompatible evaluation',f)
    rawfile=OUT/'selected_raw_results.jsonl'
    rawfile.write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in rows))
    (OUT/'raw_provenance.json').write_text(json.dumps(provenance,indent=2))
    (OUT/'P39_evaluation_manifest.json').write_text(json.dumps(m,indent=2))
    manifest={'captured_at':datetime.now(timezone.utc).isoformat(),'initial':INITIAL,'optimized':P39,
      'optimized_snapshot':str(SNAPSHOT),'snapshot_source_files_verified':len(m['source_hashes']),
      'input_report':str(REPORT),'records':len(rows),'new_simulations':0,
      'note':'Reuse actual frozen P39 replay matching snapshot source hashes, not a fresh simulation.',
      'sha256':{f:sha(OUT/f) for f in ['selected_raw_results.jsonl','raw_provenance.json','P39_evaluation_manifest.json']}}
    (OUT/'capture_manifest.json').write_text(json.dumps(manifest,indent=2))
def csvwrite(name,rows):
    keys=list(dict.fromkeys(k for r in rows for k in r))
    with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
def status(r):
    if r is None:return 'missing'
    if r['status']!='ok':return r['status']
    if r.get('contract',{}).get('status')!='PASS':return 'contract_not_pass'
    if r.get('memory_feasible_overlapped') is not True:return 'projection_memory_infeasible'
    if any(not isinstance(r.get(f),(int,float)) or not math.isfinite(r[f]) or r[f]<=0 for f in [X,Y]):return 'invalid_metric'
    return 'ok'
def render():
    meta=read(OUT/'capture_manifest.json')
    for f,h in meta['sha256'].items():assert sha(OUT/f)==h
    rows=[json.loads(l) for l in (OUT/'selected_raw_results.jsonl').read_text().splitlines()]
    lookup={(r['source_fingerprint'],r['workload'],r['dcp'],r['batch_size']):r for r in rows}
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
    points=[];comparison=[];coverage=[]
    fig_all,axs=plt.subplots(2,3,figsize=(19,11))
    for index,workload in enumerate(WORKLOADS):
        fig,ax=plt.subplots(figsize=(9,6.5));panels=[ax,axs.flat[index]]
        for series,fp,dcp,label,color,marker in SERIES:
            xs=[];ys=[];good=0;missing=[];oom=None;last=None
            for batch in [2**i for i in range(12)]:
                r=lookup.get((fp,workload,dcp,batch));s=status(r);last=batch
                point={'series':series,'workload':workload,'batch':batch,'status':s,'dcp':dcp,'source_fingerprint':fp,
                  'attn_dp':1,'attn_tp':8,'ep':8,'pp_partition':'[93]','cp':1,'dp':1,
                  'expert_tp':fp==P39,'projection_tp':fp==P39,
                  **{f:r.get(f) if r else None for f in [X,Y,'latency_ms','state_ready_ms','peak_hbm_gb_overlapped']}}
                points.append(point)
                xs.append(r[X] if s=='ok' else math.nan);ys.append(r[Y] if s=='ok' else math.nan)
                if s=='ok':
                    good+=1
                    offset={'initial_tp8':-4,'initial_tp8_dcp8':4,'optimized_tp8_dcp8':0}[series]
                    for panel in panels:panel.annotate(str(batch),(r[X],r[Y]),xytext=(3,offset),textcoords='offset points',fontsize=8,color=color,ha='left',va='center')
                if s=='missing':missing.append(batch)
                if s=='oom':oom=batch;break
            for panel in panels:panel.plot(xs,ys,marker=marker,color=color,label=label,linewidth=1.6,markersize=4)
            coverage.append({'workload':workload,'series':series,'feasible_points':good,'first_tested_power2_oom':oom,
                'missing_before_stop':json.dumps(missing),'last_scanned_batch':last,'complete_to_power2_oom':oom is not None and not missing})
        for batch in [2**i for i in range(12)]:
            for title,afp,adcp,bfp,bdcp in [('DCP_effect',INITIAL,1,INITIAL,8),('P39_structural_effect',INITIAL,8,P39,8)]:
                a=lookup.get((afp,workload,adcp,batch));b=lookup.get((bfp,workload,bdcp,batch))
                if a is None and b is None:continue
                ok=status(a)==status(b)=='ok'
                row={'comparison':title,'workload':workload,'batch':batch,'baseline_status':status(a),'candidate_status':status(b)}
                for f in [X,Y,'latency_ms','state_ready_ms','peak_hbm_gb_overlapped']:
                    row['baseline_'+f]=a.get(f) if a else None;row['candidate_'+f]=b.get(f) if b else None
                    row[f+'_improvement_pct']=100*(b[f]/a[f]-1 if f in [X,Y] else 1-b[f]/a[f]) if ok else None
                comparison.append(row)
        for panel in panels:
            panel.set(xlabel='Per-user speed (tokens/s/user)',ylabel='Throughput (tokens/s/GPU)',title=f'Kimi-K3 GB300 x8 | {workload}')
            panel.grid(alpha=.25);panel.margins(x=.17,y=.12);panel.legend(fontsize=8)
            panel.set_xlim(left=0);panel.set_ylim(bottom=0)
        fig.text(.5,.015,'PP1 EP8 ADP1 ATP8 | ideal-overlap simulation | labels: batch | no Pareto filtering',ha='center',fontsize=9)
        fig.tight_layout(rect=(0,.035,1,1))
        for ext in ['png','pdf']:fig.savefig(OUT/f'three_curves_{workload}.{ext}',dpi=180,bbox_inches='tight')
        plt.close(fig)
    axs.flat[-1].axis('off')
    axs.flat[-1].text(.05,.8,'Three fixed-strategy batch trajectories\n\nBlue: INITIAL TP8/DCP1\nOrange: INITIAL TP8/DCP8\nGreen: P39 TP8/DCP8\n\nLabels are batch sizes.\nOnly feasible overlapped points are plotted.\nLines stop at the first measured power-of-two OOM.\nP39 includes expert/projection layout changes.',va='top',fontsize=12)
    fig_all.tight_layout()
    for ext in ['png','pdf']:fig_all.savefig(OUT/f'three_curves_overview.{ext}',dpi=160,bbox_inches='tight')
    plt.close(fig_all)
    csvwrite('batch_points.csv',points);csvwrite('same_batch_comparison.csv',comparison);csvwrite('coverage.csv',coverage)
    assert all(r['complete_to_power2_oom'] for r in coverage), 'Coverage incomplete: inspect coverage.csv; no missing results fabricated'
    (OUT/'README.md').write_text('''# 原始TP8、原始TP8+DCP8、优化P39 TP8+DCP8三线对比

每张图固定context，横轴overlapped用户速度，纵轴overlapped每卡吞吐。每点旁的数字为batch。按batch升序连接所有可行点，不做Pareto筛选。仅绘制overlapped，不画Original或elapsed曲线。

三条线固定GB300×8、PP1[93]、EP8、ADP1、ATP8；原始蓝线DCP1、原始橙线DCP8、优化绿线DCP8。绿线为P39，包含expert_tp/projection_tp及内部布局改变，故橙绿差异是该优化组合的收益，不是新增DCP的收益。

默认使用8k、16k、32k、64k、128k已有完整数据，各曲线从B1按2倍取点至首个实测OOM。OOM及投影显存不可行点不画作性能点；不存在数据填补或外推。此目录未覆盖256k/512k，不把五负载结果外推到其他context。

P39结果来自该run已完成的固定源码复测。本次核对rooflang_20261106副本的47个评估源码哈希一致后复用已有实测仿真记录，未重复启动仿真，也没有使用当前活动P40源码。这里的“测试”是模拟器测试，不是真实GPU测量。

## 文件

- three_curves_overview.png/pdf：五个负载总览。
- three_curves_decode-*.png/pdf：每个负载的单独图。
- batch_points.csv：每个点的指标、状态、完整外部策略和源码指纹。
- same_batch_comparison.csv：原始DCP影响与P39优化影响分别配对；OOM不算百分比。
- coverage.csv：各曲线点数及首个倍增batch OOM。
- selected_raw_results.jsonl：原始记录内容副本，包含未绘制的中间batch。
- raw_provenance.json、capture_manifest.json：原始行来源、证据哈希与版本核验。

重新绘图：用已安装matplotlib的Python执行 `python generate_curves.py`，只读取本目录证据，不再访问活动优化代码。不要重复使用--capture；新数据应保存到新目录。
''')
    print(json.dumps({'output':str(OUT),'workloads':WORKLOADS,'figures':6,'new_simulations':0,'coverage':coverage},indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--capture',action='store_true');args=p.parse_args()
    if args.capture:capture()
    render()
