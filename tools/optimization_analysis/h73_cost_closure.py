"""Reconcile current-run event intervals and explain costs without new simulation."""
import collections,csv,html,json,hashlib,shutil
from pathlib import Path


def render(out):
    out=Path(out);dest=out/'optimization_details';data=out/'timeline_replay/data'
    parts=[];md=[];checks=[]
    run=out.parent
    freeze=json.loads((run/'artifacts/delivery_freeze.json').read_text())
    for name in ['programs/presets/gb300.py','runtime/simulator.py']:
        src=run/'rooflang'/name
        assert hashlib.sha256(src.read_bytes()).hexdigest()==freeze['manifest']['source_hashes'][name]
        shutil.copy2(src,dest/'evidence'/src.name)
    def p(s):parts.append('<p>'+html.escape(s)+'</p>');md.extend([s,''])
    def h(s):parts.append('<h3>'+html.escape(s)+'</h3>');md.extend(['### '+s,''])
    def table(headers,rows,name):
        parts.append('<div class="scroll"><table><thead><tr>'+''.join('<th>'+html.escape(x)+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(str(x))+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>')
        with (dest/name).open('w') as f:w=csv.writer(f);w.writerow(headers);w.writerows(rows)
        md.extend(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(map(str,row))+' |' for row in rows]+[''])
    def f(x):return f'{x:.6f}'
    summaries={(v,b):json.loads((data/f'{v}_B{b}/summary.json').read_text()) for v in ['initial','final'] for b in [1,8,16]}
    def window(v,b,layer,kind):
        d=data/f'{v}_B{b}';tl=list(csv.DictReader((d/'layer_timeline.csv').open()));ls=[x for x in tl if x['layer']==str(layer)];origin=min(float(x['start_ms']) for x in ls)*1000
        seg=next(x for x in ls if x['kind']==kind);lo=float(seg['start_ms'])*1000-origin;hi=float(seg['end_ms'])*1000-origin
        rows=[]
        for row in csv.DictReader((d/f'layer_{layer}_events.csv').open()):
            if not row['device'].endswith('-0'):continue
            s=max(lo,float(row['start_us']));e=min(hi,float(row['end_us']))
            if e-s<=1e-8:continue
            row['clipped_elapsed']=e-s;rows.append(row)
        intervals=sorted((max(lo,float(r['start_us'])),min(hi,float(r['end_us']))) for r in rows)
        union=0;last=lo
        for s,e in intervals:union+=max(0,e-max(s,last));last=max(last,e)
        total=sum(r['clipped_elapsed'] for r in rows)
        assert abs(total-union)<1e-6,(v,b,layer,kind,'overlapping GPU0 events')
        gap=hi-lo-union;assert gap>=-1e-6
        checks.append(dict(version=v,batch=b,layer=layer,kind=kind,span_us=hi-lo,event_sum_us=total,idle_gap_us=max(0,gap),closure_error_us=abs(total+gap-(hi-lo))))
        return rows,hi-lo,max(0,gap)
    def bucket(r):
        l=r['label']
        if l in ['expert','expert_bundle','expert_owner_bundle']:return '路由专家执行（含其远端权重）'
        if l in ['sw_up','sw_down','sharded_sw_up','sharded_sw_down']:return 'Shared FFN 本地投影'
        if l in ['routed_up','routed_down','sharded_routed_up','sharded_routed_down']:return 'Routed adapters 本地投影'
        if l in ['gate','sharded_gate']:return 'Router 本地投影'
        if l.startswith('projection_'):return '投影显式 Broadcast/Gather'
        if l in ['dispatch','combine','expert_partial_reduce'] or l.startswith('history_expert_'):return 'Dispatch / Combine / 路由通信'
        return '归一化、残差及其他'
    h('成本闭合 A / MoE 净变化：省下的本地工作，究竟被什么抵消？')
    p('以下与旧报告一样采用事件级成本闭合，但数据全部来自当前run的新重放。取L1的FFN bridge ready→下一层hidden ready窗口，只统计GPU0，将每个事件按职责互斥分组；专家算子的远端权重传输仍归入“专家执行”，不再重复算进显式通信。先验证窗口内事件无重叠，再把事件与空隙之和对齐到层窗口。')
    allrows=[];expert=[]
    for b in [1,8,16]:
        groups={};spans={}
        for v in ['initial','final']:
            rr,span,gap=window(v,b,1,'MoE');a=collections.defaultdict(float)
            for r in rr:a[bucket(r)]+=r['clipped_elapsed']
            a['GPU0未执行事件的空隙']=gap;groups[v]=a;spans[v]=span
            er=[r for r in rr if bucket(r)=='路由专家执行（含其远端权重）']
            expert.append([b,v,len(er)]+[sum(float(r[k]) for r in er) for k in ['weight_read_bytes','compute_us','hbm_us','network_base_us','network_elapsed_us','network_exposed_us','duration_us']])
        names=list(dict.fromkeys([*groups['initial'],*groups['final']]))
        rows=[[name,f(groups['initial'][name]),f(groups['final'][name]),f(groups['initial'][name]-groups['final'][name])] for name in names]
        rows.append(['L1 MoE窗口总计',f(spans['initial']),f(spans['final']),f(spans['initial']-spans['final'])])
        parts.append(f'<h4>B{b} · GPU0 / L1 · µs</h4>');md.extend([f'#### B{b} / GPU0 / L1 / µs',''])
        table(['实际事件组','INITIAL','H73','节省（负数=变慢）'],rows,f'moe_event_closure_B{b}.csv')
        allrows.extend([[b]+r for r in rows])
    p('B1：L1 MoE由35.625293→17.187103µs，省18.438190µs；B8：68.191060→66.851018µs，仅省1.340042µs；B16：105.409079→138.334611µs，反增32.925532µs。不是分片失效：Shared和adapter本地投影仍明显变快，差别主要出现在路由专家执行及新增显式通信。L1只是代表层，不能机械乘92替代全模型：层间放置、依赖与边界不同，完整92层的实测阶段总账仍以前表为准。')
    h('成本闭合 B / 专家权重没减少，执行为何从“省一点”变成“慢很多”？')
    rows=[]
    for b,v,n,w,c,m,nb,ne,ex,e in expert:rows.append([b,v,n,f(w/1e6),f(c),f(m),f(nb),f(ne),f(ex),f(e)])
    table(['B','版本','事件数','权重读取/MB','Compute/µs','HBM/µs','网络基础/µs','网络实际/µs','暴露网络/µs','事件elapsed/µs'],rows,'expert_cost_decomposition.csv')
    p('这张表使用同一L1/GPU0的专家事件。初始224个事件是112个expert各自up/down；B1/B8最终成为一个OwnerBundle；B16为112个分组专家bundle。数量减少不等于数学工作减少。三个batch的权重读取前后分别仍为35.094528、280.756224、561.512448MB。B16通用expert_bundle pass命中0，并不表示图中没有expert_bundle标签：那些bundle由先执行的history_expert_tp_1路径构造，这是“pass命中”与“最终节点标签”的区别。')
    p('B1：网络基础2.785280µs，小于OwnerBundle的本地HBM需求4.076160µs，未形成额外暴露网络；最终专家事件比初始4.393472µs略短。B8：本地HBM降到28.849152µs，但网络实际达到52.103301µs，暴露网络23.254149µs；整个专家事件比初始35.147776µs慢约16.956µs。不能用“HBM服务下降”证明“专家执行变快”。')
    formula='B1 peer读量 = 35.094528 MB × 8/112 = 2.506752 MB\nNVLink基础需求 = 2.506752 MB / 900 GB/s = 2.785280 µs\nB8 peer读量 = 280.756224 MB × 16/112 = 40.108032 MB\nNVLink基础需求 = 40.108032 MB / 900 GB/s = 44.564480 µs\nB16每个DRAM专家事件读取 = 5,013,504 bytes\n无竞争DRAM需求 = 5,013,504 / 384,000 = 13.056000 µs\n两GPU共用同一DRAM链路：实际网络需求 = 2 × 13.056000 = 26.112000 µs'
    parts.append('<pre>'+html.escape(formula)+'</pre>');md.extend(['```text',formula,'```',''])
    for b,ratio in [(1,8/112),(8,16/112)]:
        er=[r for r in window('final',b,1,'MoE')[0] if r['label']=='expert_owner_bundle'];assert len(er)==1
        pred=float(er[0]['weight_read_bytes'])*ratio/900000;obs=float(er[0]['network_base_us']);assert abs(pred-obs)<1e-6
        checks.append(dict(kind='peer_weight_base_formula',batch=b,predicted_us=pred,observed_us=obs))
    ev=list(csv.DictReader((data/'final_B16/layer_1_events.csv').open()));remote=[r for r in ev if r['device'] in ['n0-nvidia-gb300-0','n0-nvidia-gb300-1'] and r['label']=='expert_bundle' and float(r['network_base_us'])>0]
    assert len(remote)==4
    rr=[]
    for r in remote:
        pred=float(r['weight_read_bytes'])/384000;assert abs(pred-float(r['network_base_us']))<1e-6;assert abs(2*pred-float(r['network_elapsed_us']))<1e-6
        rr.append([r['device'],f(float(r['start_us'])),f(float(r['end_us'])),f(float(r['weight_read_bytes'])/1e6),f(pred),f(float(r['network_elapsed_us']))])
    table(['设备','层内起点/µs','层内终点/µs','权重读取/MB','基础/µs','实际网络/µs'],rr,'dram_competing_events_B16.csv')
    p('这不是仅凭耗时翻倍推测拥塞：两卡对应事件起止时间相同；冻结GB300预设将每两个GPU连接到同一Grace CPU/DRAM，DRAM链路384GB/s、C2C为450GB/s，因此这里瓶颈是共享DRAM。原模拟器按活跃传输共享链路带宽。两段GPU0 DRAM事件合计实际网络52.224µs，叠加其余本地专家事件后，专家组elapsed达到121.216µs。只把5MB除以C2C带宽，或把基础网络26.112µs当实际总网络，会漏掉竞争。')
    parts.append('<p class="sub">冻结源码依据：<a href="optimization_details/evidence/gb300.py">gb300.py（GPU/Grace配对及DRAM/C2C带宽）</a> · <a href="optimization_details/evidence/simulator.py">simulator.py（共享链路与进度更新）</a>。副本已按当前run冻结清单核验hash。</p>')
    p('这些物理放置动作没有消除权重访问：B8把部分访问放peer HBM/DRAM，B16保留1/56 DRAM份额。它们改善驻留或改变服务平衡，却可能延长实际模拟路径。这里是最终组合下的事件账本；若要分别给“DRAM放置”和“分组专家”一个独立增益，还需在最终组合中做合法消融，不能把上述差值分摊成因果百分比。')
    h('成本闭合 C / Shared FFN 与 adapters：8卡分片到底省了什么？')
    p('本版本PP1的Shared FFN没有使用旧H38的成对列/行融合。up与down分别输出列分片，up后仍有Gather，down前仍有Broadcast。下面直接按当前形状与权重计算本地服务，再对照trace；不把旧报告的“融合后中间不落HBM”公式搬过来。')
    formula='Shared I=6144，D=7168，FP8权重含block scales\nW_up=88,085,760 bytes；W_down=44,042,880 bytes\n初始HBM = [W_up+W_down + 4B(D+I)] / 8,000,000\n两次列分片本地HBM = [(W_up+W_down)/8 + 2B(D+I)(1+1/8)] / 8,000,000\nRouted adapter权重 = 2×7168×3584 = 51,380,224 bytes\n原down/up每次HBM = [W_adapter+2B(7168+3584)] / 8,000,000\n列切down本地HBM = [W_adapter/8+2B×7168+2B×3584/8] / 8,000,000\n列切up本地HBM = [W_adapter/8+2B×3584+2B×7168/8] / 8,000,000'
    parts.append('<pre>'+html.escape(formula)+'</pre>');md.extend(['```text',formula,'```',''])
    rows=[]
    for b in [1,8,16]:
        old=(132128640+4*b*(7168+6144))/8e6;new=(132128640/8+2*b*(7168+6144)*(1+1/8))/8e6
        for v,pred,labels in [('initial',old,['sw_up','sw_down']),('final',new,['sharded_sw_up','sharded_sw_down'])]:
            rr=window(v,b,1,'MoE')[0];obs=sum(float(r['hbm_us']) for r in rr if r['label'] in labels);assert abs(pred-obs)<1e-6
            checks.append(dict(kind='shared_column_cost',batch=b,version=v,predicted_us=pred,observed_us=obs))
        rr=window('final',b,1,'MoE')[0];comm=sum(r['clipped_elapsed'] for r in rr if r['label'] in ['projection_sw_up_Gather','projection_sw_down_Broadcast','projection_sw_down_Gather']);common=sum(r['clipped_elapsed'] for r in rr if r['label']=='projection_routed_down_Broadcast')
        rows.append([b,f(old),f(new),f(old-new),f(comm),f(common),f(new+comm+common)])
    table(['B','原Shared本地/µs','列切Shared本地/µs','本地节省/µs','专属Gather/Broadcast/µs','与其他分支共享输入广播/µs','含共同广播完整服务量/µs'],rows,'shared_ffn_column_costs.csv')
    p('B1的Shared本地服务由16.522736降到2.068254µs，主要是132.129MB权重分到8卡。仍需付up Gather、down Broadcast、down Gather，以及与其他消费者共用的输入广播；共同广播在完整MoE总账中只计一次，不能每条分支各扣一次。该表最后一列是路径涉及的服务量，不把多个并行分支相加当模型延迟。')
    h('成本闭合 D / KDA：统计量通信更小，为何整段反而变慢？')
    projection_rows=[]
    for b in [1,8,16]:
        old_rows=window('initial',b,1,'KDA')[0];new_rows=window('final',b,1,'KDA')[0]
        old=sum(float(r['hbm_us']) for r in old_rows if r['label'] in ['q','k','v','beta','gate'])
        new=sum(float(r['hbm_us']) for r in new_rows if r['label']=='kda_projection_bundle')
        saved_bytes=4*2*b*7168
        assert abs(old-new-saved_bytes/8e6)<1e-6
        checks.append(dict(kind='five_projection_shared_input',batch=b,saved_bytes=saved_bytes,predicted_saving_us=saved_bytes/8e6,observed_saving_us=old-new))
        projection_rows.append([b,f(old),f(new),f(saved_bytes/1e3),f(old-new)])
    table(['B','五投影原HBM/µs','共享输入后HBM/µs','少读输入/KB','本地节省/µs'],projection_rows,'kda_shared_input_formula.csv')
    p('五投影共享读取的收益可精确闭合：省掉4份BF16 hidden输入，即4×2×B×7168 bytes/rank/layer。B8少读458.752KB，HBM服务仅省0.057344µs；五套权重不变。它是正确且可计费的局部优化，但不能拿它解释整个模型数倍吞吐。')
    rows=[]
    for v in ['initial','final']:
        rr,span,gap=window(v,8,1,'KDA');groups=collections.defaultdict(float)
        for r in rr:
            l=r['label']
            if l in ['q','k','v','beta','gate','kda_projection_bundle']:name='五投影输入读取/计算'
            elif l in ['recurrent','state_store']:name='状态递推与写回'
            elif l in ['norm_gather','norm_scatter','global_norm','sigmoid_mul','wo','norm_stats','norm_stats_reduce','norm_stats_broadcast','kda_output_bundle']:name='全局norm、门控与输出投影'
            else:name='广播、AttnRes、卷积等其余'
            groups[name]+=r['clipped_elapsed']
        groups['空隙']=gap
        rows.append((v,groups,span))
    keys=list(dict.fromkeys([*rows[0][1],*rows[1][1]]));tab=[[k,f(rows[0][1][k]),f(rows[1][1][k]),f(rows[0][1][k]-rows[1][1][k])] for k in keys];tab.append(['L1 KDA窗口',f(rows[0][2]),f(rows[1][2]),f(rows[0][2]-rows[1][2])])
    table(['B8 GPU0 KDA事件组','INITIAL/µs','H73/µs','节省/µs'],tab,'kda_B8_event_closure.csv')
    p('B8 L1：初始recurrent约0.452022µs、state_store约0.430080µs；最终两者都约3.822933µs。这个L1命中peer_kda_state，把旧/新状态的物理驻留移到下一rank，远端状态访问压过了局部norm与投影共享输入的收益。该层KDA窗口由13.893530增至20.162824µs。并非所有69个KDA层都移动state，因而不能把该差值乘69作为全模型结果。全模型KDA净增加0.121448ms，使用真实层总账。')
    p('分布式norm仍有实在的局部收益：用FP32全局统计归约/广播取代完整BF16向量Gather/Scatter，同时保持全局归一化语义。只是更小的统计通信与更大的远端state成本同时存在，不能把局部优化名称当成整段KDA一定更快的证据。')
    h('成本闭合 E / Original 变慢，吞吐为什么还能提升43.70%？')
    rows=[]
    for b in [1,8,16]:
        for v in ['initial','final']:
            d=summaries[v,b];dev=max(d['devices'],key=lambda k:d['devices'][k]['projected_end_ms']);x=d['devices'][dev];period=max(z['projected_end_ms'] for z in d['devices'].values());rate=b/8*1000/period
            assert abs(rate-d['metrics']['tokens_per_s_gpu_overlapped'])<1e-6
            checks.append(dict(kind='projection_rate',batch=b,version=v,predicted_gpu_rate=rate,observed_gpu_rate=d['metrics']['tokens_per_s_gpu_overlapped']))
            rows.append([b,v,dev,f(x['local_ms']),f(x['exposed_network_ms']),f(x['bubble_ms']),f(x['last_ms']),f(min(x['local_ms'],x['exposed_network_ms'])),f(period),f(rate)])
    table(['B','版本','限制GPU','local/ms','暴露网络/ms','窗口内空隙/ms','结束/ms','理想扣除/ms','投影周期/ms','tok/s/GPU'],rows,'limiting_gpu_projection.csv')
    p('B16初始限制GPU1：7.252371ms本地、0.681587ms暴露网络、3.414788ms窗口内空隙，投影结束10.961049ms；H73限制GPU5：7.516981ms本地、6.996089ms暴露网络、0.110682ms空隙，投影结束7.627663ms。因此每GPU吞吐从182.464变成262.203，即+43.70%。这不是把14.624ms的Original直接取倒数；评价器会理想扣除min(local,exposed_network)，原有空隙与限制GPU也变了。物理放置增加网络服务，在此评价口径下可能变得有利，但真实调度能否隐藏这些网络工作是另一个验证问题。')
    p('结论不应写成“H73所有优化点都有效”。更准确的是：投影分片稳定削减leader本地访存；局部融合和通信复用降低部分流量；专家/state物理放置与分组组织重新分配了本地和网络服务；B1净收益显著，B8局部收益互相抵消，B16则牺牲Original换取更好的理想重叠吞吐。上述结论由当前run的公式、事件、层区间和全模型指标逐层核验，不依赖旧H38实验数字。')
    (dest/'cost_closure_validation.json').write_text(json.dumps({'status':'PASS','checks':checks,'scope':'current-run replay only; interval accounting, not individual causal ablation'},indent=2))
    (dest/'COST_CLOSURE.md').write_text('\n'.join(md))
    parts.append('<p><a href="optimization_details/COST_CLOSURE.md">下载成本闭合分析</a> · <a href="optimization_details/cost_closure_validation.json">公式/区间/投影核验</a></p>')
    return '\n'.join(parts),'\n'.join(md)
