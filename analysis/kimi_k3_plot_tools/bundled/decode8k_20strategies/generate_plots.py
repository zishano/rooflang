"""Twenty standard strategies, fixed decode-8k, INITIAL vs frozen P39. No simulations."""
import argparse,csv,hashlib,json,math,itertools
from pathlib import Path
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[1]
REPORT=ROOT/'agents/kimi_k3_search/runs/run-20261103T120710Z-Ppf66L/performance_report_20261106_full'
INITIAL='59268c4ba7ebe26128b3bcd5f3027e11b91aeb9a702f17cc7cc4102b2aae206f'
P39='9d4fee00fe8d236979a088dd99d205c8dccbf3f4d6848bffae67db964040ac1f'
PARTITIONS={1:[93],2:[47,46],4:[24,23,23,23],8:[12,12,12,12,12,11,11,11]}
X='tokens_per_s_user_overlapped';Y='tokens_per_s_gpu_overlapped'
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def strategies():
    return [{'pp':pp,'ep':8//pp,'adp':8//pp//tp,'tp':tp,'dcp':dcp,'partition':PARTITIONS[pp],
      'id':f'PP{pp}_EP{8//pp}_ADP{8//pp//tp}_ATP{tp}_DCP{dcp}'}
      for pp in [1,2,4,8] for tp in [1,2,4,8] if tp<=8//pp for dcp in [1,2,4,8] if dcp<=tp]
def key(r):return (r['source_fingerprint'],r['pp'],r['attn_tp'],r['dcp'],r['batch_size'])
def keep(r):
    b=r.get('batch_size',0);pp=r.get('pp')
    return (r.get('workload')=='decode-8k' and r.get('seq_prefill')==8192 and r.get('hardware')=='gb300'
      and r.get('n_gpus')==8 and r.get('stage')=='decode' and r.get('parallel_family')=='hybrid'
      and r.get('cp')==1 and pp in PARTITIONS and r.get('pp_partition')==PARTITIONS.get(pp)
      and b>0 and b<=1024 and b&(b-1)==0)
def capture():
    assert not (OUT/'manifest.json').exists(),'Use existing evidence or a new folder'
    mapping=read(REPORT/'raw_path_map.json');cache={};records={};refs=[]
    def load(local):
        if local not in cache:cache[local]=[json.loads(l) for l in (REPORT/local).read_text().splitlines() if l.strip()]
        return cache[local]
    def add(r,local,line):
        if not keep(r):return
        assert r['ep']==8//r['pp'] and r['attn_dp']*r['attn_tp']==r['ep'] and r['dp']==r['attn_dp']
        assert r['attn_tp']%r['dcp']==0
        k=key(r)
        if k in records:
            assert all(records[k].get(f)==r.get(f) for f in [X,Y,'latency_ms','state_ready_ms','status','memory_feasible_overlapped'])
            return
        records[k]=r;refs.append({'key':k,'report_file':local,'line':line,'sha256':sha(REPORT/local)})
    for ref in read(REPORT/'evidence/artifacts/compatible_initial_index.json'):
        local=mapping[ref['path']];r=load(local)[int(ref['line'])-1]
        assert r==ref['record'] and r['source_fingerprint']==INITIAL
        add(r,local,ref['line'])
    seen=set()
    for raw,local in mapping.items():
        if f'final-replay-{P39}/' not in raw or local in seen:continue
        seen.add(local)
        for n,r in enumerate(load(local),1):
            assert r['source_fingerprint']==P39
            add(r,local,n)
    for s in strategies():
        for b in [2**i for i in range(11) if 2**i>=s['adp']]:
            for fp in [INITIAL,P39]:assert (fp,s['pp'],s['tp'],s['dcp'],b) in records,('missing',fp,s,b)
    for field in ['routing','cache_scope','evaluation_version']:
        assert len({r.get(field) for r in records.values()})==1,field
    (OUT/'raw_results.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for k,r in sorted(records.items())))
    (OUT/'raw_provenance.json').write_text(json.dumps(refs,indent=2))
    (OUT/'manifest.json').write_text(json.dumps({'initial':INITIAL,'optimized':P39,'source_report':str(REPORT),'workload':'decode-8k',
      'strategies':strategies(),'batch_policy':'powers of two from ADP to 1024; same test domain in both versions',
      'new_simulations':0,'hashes':{n:sha(OUT/n) for n in ['raw_results.jsonl','raw_provenance.json']}},indent=2))
def status(r):
    if r['status']!='ok':return r['status']
    if r.get('contract',{}).get('status')!='PASS':return 'contract_not_pass'
    if r.get('memory_feasible_overlapped') is not True:return 'projection_memory_infeasible'
    if any(not isinstance(r.get(f),(float,int)) or not math.isfinite(r[f]) or r[f]<=0 for f in [X,Y]):return 'invalid_metric'
    return 'ok'
def csvwrite(name,rows):
    with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def render():
    m=read(OUT/'manifest.json')
    for n,h in m['hashes'].items():assert sha(OUT/n)==h
    rows=[json.loads(l) for l in (OUT/'raw_results.jsonl').read_text().splitlines()]
    lookup={key(r):r for r in rows};ss=strategies();assert len(ss)==20
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
    bounds={}
    for pp in PARTITIONS:
        valid=[r for r in rows if r['pp']==pp and status(r)=='ok']
        bounds[pp]=(max(r[X] for r in valid)*1.16,max(r[Y] for r in valid)*1.12)
    points=[];coverage=[];overlaps=[]
    for version,fp in [('initial',INITIAL),('optimized_P39',P39)]:
        fig,axes=plt.subplots(2,2,figsize=(22,14),layout='constrained')
        for ax,pp in zip(axes.flat,PARTITIONS):
            group=[s for s in ss if s['pp']==pp];actual=0;trajectories={}
            for idx,s in enumerate(group):
                color=plt.get_cmap('tab10')(idx);marker={1:'o',2:'s',4:'^',8:'D'}[s['dcp']]
                style={1:'-',2:'--',4:'-.',8:':'}[s['dcp']]
                xx=[];yy=[];valid=[];counts={};last_status=None
                for b in [2**i for i in range(11) if 2**i>=s['adp']]:
                    r=lookup[(fp,pp,s['tp'],s['dcp'],b)];st=status(r);last_status=st;counts[st]=counts.get(st,0)+1
                    points.append({'version':version,'strategy':s['id'],'batch':b,'status':st,'source_fingerprint':fp,
                        X:r.get(X),Y:r.get(Y),'original_ms':r.get('latency_ms'),'state_ready_ms':r.get('state_ready_ms'),
                        'peak_hbm_gb_overlapped':r.get('peak_hbm_gb_overlapped')})
                    xx.append(r[X] if st=='ok' else math.nan);yy.append(r[Y] if st=='ok' else math.nan)
                    if st=='ok':
                        valid.append((b,r[X],r[Y]))
                        ax.annotate(str(b),(r[X],r[Y]),xytext=(3,(idx%3-1)*4),textcoords='offset points',color=color,fontsize=6.5,va='center')
                if valid:actual+=1
                trajectories[s['id']]=valid
                ax.plot(xx,yy,color=color,marker=marker,linestyle=style,markersize=3.5,linewidth=1.3,
                  label=f'ADP{s["adp"]} / ATP{s["tp"]} / DCP{s["dcp"]}')
                coverage.append({'version':version,'pp':pp,'ep':s['ep'],'strategy':s['id'],'valid_points':len(valid),
                  'has_visible_trajectory':len(valid)>=2,'tested_points':sum(counts.values()),'statuses':json.dumps(counts),
                  'end_status_at_B1024':last_status,'end_is_test_limit':last_status=='ok'})
            for a,b in itertools.combinations(trajectories,2):
                aa,bb=trajectories[a],trajectories[b]
                same=len(aa)==len(bb) and bool(aa) and all(x[0]==y[0] and math.isclose(x[1],y[1],rel_tol=1e-9) and math.isclose(x[2],y[2],rel_tol=1e-9) for x,y in zip(aa,bb))
                if same:overlaps.append({'version':version,'pp':pp,'strategy_a':a,'strategy_b':b,'relation':'identical feasible batch coordinates (1e-9 relative tolerance)'})
            ax.set(xlim=(0,bounds[pp][0]),ylim=(0,bounds[pp][1]),xlabel='Per-user speed (tokens/s/user)',ylabel='Throughput (tokens/s/GPU)',
              title=f'PP{pp} / EP{8//pp} | {len(group)} strategies, {actual} with feasible points\nlayers={PARTITIONS[pp]}')
            ax.grid(alpha=.22);ax.legend(loc='upper left',bbox_to_anchor=(1.01,1),fontsize=9,borderaxespad=0)
        fig.suptitle(f'Kimi-K3 | GB300 x8 | decode-8k | {"INITIAL (unoptimized)" if version=="initial" else "Optimized P39"}\n'
            'Ideal-overlap simulation; labels: batch; matched panel axes across versions; standard partitions only',fontsize=16)
        for ext in ['png','pdf']:fig.savefig(OUT/f'decode8k_20strategies_{version}.{ext}',dpi=170,bbox_inches='tight')
        plt.close(fig)
    csvwrite('batch_points.csv',points);csvwrite('curve_coverage.csv',coverage)
    (OUT/'overlap_audit.json').write_text(json.dumps(overlaps,indent=2))
    summary=[]
    for version in ['initial','optimized_P39']:
        for pp in PARTITIONS:
            a=[r for r in coverage if r['version']==version and r['pp']==pp]
            summary.append({'version':version,'pp':pp,'strategies':len(a),'curves_with_two_or_more_points':sum(r['has_visible_trajectory'] for r in a),
                'feasible_points':sum(r['valid_points'] for r in a),'still_feasible_at_batch1024':sum(r['end_is_test_limit'] for r in a)})
    csvwrite('curve_counts.csv',summary)
    text=['# Decode-8k：20种策略，初始与P39对照','',
      '两张图分别为INITIAL和P39；每张PP1/PP2/PP4/PP8四个子图。横轴overlapped用户速度、纵轴overlapped每卡吞吐，点旁为batch。不是Pareto筛选。',
      '同一种策略在两张图中的颜色、线型和标记一致，对应PP子图的坐标范围一致；不同PP子图允许不同坐标范围。',
      '标准20种策略：PP1/EP8有10条，PP2/EP4有6条，PP4/EP2有3条，PP8/EP1有1条。具体ADP/ATP/DCP在图例与manifest.json中。',
      'batch使用相同已测域：从合法ADP起点按2倍增加至1024。OOM、contract不通过、投影显存不可行点不绘制，未跨越这些点连线。B1024仍可行的曲线仅表示达到测试上限，不代表OOM。',
      '优化后外部策略标签不变，但专家TP、投影分片与KDA内部布局等可能改变；曲线差异是优化实现组合收益，不能称纯参数不变的局部算子加速。',
      '输入为报告封存的原始实际仿真记录，P39与rooflang_20261106保存版本一致；本次没有补跑仿真，没有修改活动Agent。','',
      '| 版本 | PP | 策略数 | 至少2个有效点的曲线数 | 有效点数 | B1024仍可行的曲线数 |',
      '|---|---:|---:|---:|---:|---:|']
    for r in summary:text.append(f'| {r["version"]} | {r["pp"]} | {r["strategies"]} | {r["curves_with_two_or_more_points"]} | {r["feasible_points"]} | {r["still_feasible_at_batch1024"]} |')
    text+=['',f'完整有效轨迹重合的曲线对数（相同batch，坐标相对容差1e-9）：{len(overlaps)}，详见overlap_audit.json。近似重合不等于没有绘制。',
       '', '文件：PNG/PDF图、batch_points.csv、curve_coverage.csv、curve_counts.csv、raw_results.jsonl、原始行来源与SHA256。',
       '复现：使用安装matplotlib的Python执行 `python generate_plots.py`；只读取本目录证据。--capture仅用于首次采集。']
    (OUT/'README.md').write_text('\n'.join(text)+'\n')
    print(json.dumps({'output':str(OUT),'counts':summary,'identical_pairs':overlaps},indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--capture',action='store_true');a=p.parse_args()
    if a.capture:capture()
    render()
