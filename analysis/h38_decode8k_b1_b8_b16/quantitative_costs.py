"""Byte/FLOP-derived cost explanations, checked against replay records."""
import collections, csv, html, json, math
from pathlib import Path

def render(base):
    base=Path(base);checks=[];out=[]
    D,V,P=7168,163840,8
    H,N=8_000_000,900_000  # bytes / microsecond, from saved GB300 preset
    def check(name,b,pred,obs):
        error=abs(pred-obs)
        assert error<1e-6,(name,b,pred,obs,error)
        checks.append(dict(name=name,batch=b,formula_us=pred,trace_us=obs,abs_error_us=error))
    def table(headers,rows):
        return '<table><tr>'+''.join('<th>'+html.escape(str(x))+'</th>' for x in headers)+'</tr>'+''.join('<tr>'+''.join('<td>'+html.escape(str(x))+'</td>' for x in r)+'</tr>' for r in rows)+'</table>'
    def f(x):return f'{x:.6f}'
    def formula(t):return '<pre style="overflow:auto;background:#eef3fa;padding:16px;line-height:1.8">'+html.escape(t)+'</pre>'
    def agg(v,b):return list(csv.DictReader((base/f'data/{v}_B{b}/operator_aggregates.csv').open()))
    def amount(rows,lid,label,key='memory_service_ms'):
        return sum(float(r[key])*1000 for r in rows if r['layer']==str(lid) and r['label']==label and r['device'].endswith('-0'))
    bc=lambda size:1+size/N
    gather=lambda size:1+(P-1)/P*size/N
    W=2*V*D
    out.append('<section id="quantitative-costs"><h2>定量归因：把字节、带宽、通信代入公式，而不是只看降幅</h2>')
    out.append('<p>以下全部时间单位为 <b>µs</b>，MB=10⁶ bytes。采用该 run 保存的 GB300 成本模型：HBM=8000 GB/s=8,000,000 bytes/µs；NVLink=900 GB/s=900,000 bytes/µs；FP8=5000 TFLOP/s=5×10⁹ FLOP/µs；BF16=2500 TFLOP/s=2.5×10⁹ FLOP/µs。节点本地服务取 max(计算, HBM)，不是相加。HBM 本地字节项不额外加链路 alpha；本拓扑 collective 的启动项为 1 µs（两段各 0.5 µs）。这些是代码预设和模型公式，不是实测有效带宽。</p>')
    out.append(formula('T_HBM = (实际本地输入读取 + 权重读取 + 输出写入字节) / 8,000,000\nT_compute = Σ_dtype FLOPs_dtype / 各精度算力\nT_local = max(T_compute, T_HBM)\nT_broadcast(S) = 1 + S / 900,000\nT_gather(S) = 1 + (7/8)S / 900,000\nT_FFN_reduce(S) = max(归约计算, 1 + S / 900,000)\n本报告三个 batch 的 FFN Reduce 均由网络项主导。'))
    out.append('<h3>A. Embedding：不是查表运算变快，而是整表读取被分摊</h3>')
    out.append('<p>原图在 leader 上读取 [V,D] 的 BF16 表；新图沿 hidden 列切分，每卡持有 [V,D/8]，先广播 B 个 int32 token ID，八卡读取各自分片，最后 Gather [B,D] hidden。没有缩小词表，也没有降低精度。</p>')
    out.append(formula(f'W = V×D×2 = 163840×7168×2 = {W:,} bytes\n优化前：T₀(B) = (W + 4B + 2BD) / 8,000,000\n优化后：T₁(B) = T_broadcast(4B)\n                    + (W/8 + 4B + 2BD/8) / 8,000,000\n                    + T_gather(2BD)\nB=1：T₀ = (2,348,810,240 + 4 + 14,336)/8,000,000 = 293.603073\n     T₁ = 1.000004 + 36.700384 + 1.013938 = 38.714327\n     净节省 = 254.888746 µs = 0.254889 ms；速度比约 7.584 倍（不是无代价的 8 倍）。'))
    rows=[]
    for b in [1,8,16]:
        a=(W+4*b+2*b*D)/H;c=bc(4*b)+(W/P+4*b+2*b*D/P)/H+gather(2*b*D)
        for v,value in [('initial',a),('h38',c)]:
            obs=json.loads((base/f'data/{v}_B{b}/summary.json').read_text())['endpoint_segments_ms']['embedding']*1000
            check('embedding endpoint '+v,b,value,obs)
        rows.append([b,f(a),f(bc(4*b)),f((W/P+4*b+2*b*D/P)/H),f(gather(2*b*D)),f(c),f(a-c)])
    out.append(table(['B','原始','广播','每卡本地读取','Gather','优化后','节省'],rows))
    out.append('<p class="note"><b>这个结论受 Embedding 计费假设限制。</b>当前 Embedding 的 weight_read_fraction=1，模拟器将完整 embedding table 计入每步权重读取，而实际 indexed lookup 通常只访问所选行。因此上式准确解释了本次模拟的约 0.255 ms 收益，却不能证明真机 embedding 会同幅加速。若要研究该假设，必须另立成本模型验证实验，不能在本次前后对照中偷偷改变计费。</p>')
    out.append('<h3>B. Logits：同样的权重分摊，但必须保留全量词表通信</h3>')
    out.append(formula('W_logits = D×V×2 = 2,348,810,240 bytes\nF₀(B) = 2BDV；T_compute,0 = F₀ / (2.5×10⁹)\nT_HBM,0 = (W + 2BD + 2BV) / 8,000,000\nT₁(B) = T_broadcast(2BD) + max(F₀/8/(2.5×10⁹),\n                 (W/8 + 2BD + 2BV/8)/8,000,000) + T_gather(2BV)\nB=1：计算 0.939524 µs < HBM 293.644032 µs，访存主导。\n分片后：1.015929 + max(0.117441, 36.707072) + 1.318578\n       = 39.041579 µs；净节省 254.602453 µs。'))
    rows=[]
    for b in [1,8,16]:
        ct=2*b*D*V/2.5e9;a=max(ct,(W+2*b*D+2*b*V)/H)
        local=max(ct/P,(W/P+2*b*D+2*b*V/P)/H);c=bc(2*b*D)+local+gather(2*b*V)
        for v,value in [('initial',a),('h38',c)]:
            obs=json.loads((base/f'data/{v}_B{b}/summary.json').read_text())['endpoint_segments_ms']['logits']*1000
            check('logits endpoint '+v,b,value,obs)
        rows.append([b,f(a),f(bc(2*b*D)),f(local),f(gather(2*b*V)),f(c),f(a-c)])
    out.append(table(['B','原始','广播 hidden','每卡 GEMM','Gather 全词表','优化后','节省'],rows))
    out.append('<p>Gather 的对象是 B×163840 个 BF16 logits，采样语义未改变；这里没有通过删掉全词表输出、局部 TopK 或少算词表获得收益。</p>')
    out.append('<h3>C. Shared / Dense FFN：权重分摊与融合分别省了多少</h3>')
    out.append(formula('中间维 I：shared=6144；dense=33792；隐藏维 D=7168\nFP8 gated-up 权重 [D,2I]，down 权重 [I,D]；另含 128×128 block scales\nW(I) = 3DI + ceil(2I/128)ceil(D/128) + ceil(D/128)ceil(I/128)\n原始本地 HBM = [W(I) + 4B(D+I)] / 8,000,000\n八卡切分但未融合 = [W(I)/8 + 4BD + 4BI/8] / 8,000,000\n八卡切分且融合 = [W(I)/8 + 4BD] / 8,000,000\n融合额外省掉的中间读写 = 4BI/8 bytes；权重读取没有被融合消除。\n完整 FFN 路径还需 T_broadcast(2BD) + T_FFN_reduce(2BD)。'))
    rows=[]
    for title,I,lid in [('Shared',6144,1),('Dense',33792,0)]:
        weight=3*D*I+math.ceil(2*I/128)*math.ceil(D/128)+math.ceil(D/128)*math.ceil(I/128)
        out.append(f'<p><b>{title}</b>：W={weight:,} bytes，分片后每卡 W/8={weight//8:,} bytes。</p>')
        for b in [1,8,16]:
            old=(weight+4*b*(D+I))/H;new=(weight/P+4*b*D)/H;cut=(weight/P+4*b*D+4*b*I/P)/H
            if lid==0:
                initial=agg('initial',b);final=agg('h38',b)
                oa=amount(initial,0,'dense_up')+amount(initial,0,'dense_down');oc=amount(final,0,'local_gated_ffn_bundle')
            else:
                er=list(csv.DictReader((base/f'data/initial_B{b}/layer_1_events.csv').open()))
                oa=sum(float(r['hbm_us']) for r in er if r['device'].endswith('-0') and r['label'] in ['sw_up','sw_down'])
                er=list(csv.DictReader((base/f'data/h38_B{b}/layer_1_events.csv').open()))
                oc=sum(float(r['hbm_us']) for r in er if r['device'].endswith('-0') and r['label']=='local_gated_ffn_bundle' and abs(float(r['weight_read_bytes'])-weight/P)<1)
            check(title+' local initial',b,old,oa);check(title+' local h38',b,new,oc)
            comm=2*bc(2*b*D)
            rows.append([title,b,f(old),f(cut),f(new),f(cut-new),f(comm),f(new+comm),f(old-new-comm)])
    out.append(table(['FFN','B','原始本地','只切分（反事实字节计算）','切分+融合本地','融合另省','新增广播+归约','优化路径','净路径节省'],rows))
    out.append('<p>例如 B1 shared：16.522736 → 2.068094 µs 的本地降耗中，融合单独只省 0.000384 µs；主要收益来自 132.129 MB 权重从单卡分摊成每卡 16.516 MB。加入约 2.031858 µs 通信，路径约为 4.099952 µs，净省约 12.422784 µs。“只切分”一列是字节模型反事实，不是另一次实测消融。Dense B1 本地 90.858920 → 11.358389 µs，加通信后为 13.390247 µs；与完整 Dense FFN 阶段的细小差额来自 AttnRes/norm/边界操作，不能漏记或强行归入 GEMM。</p>')
    out.append('<h3>D. MoE routed_down / routed_up：为什么多了通信仍会加速</h3>')
    out.append(formula('R=3584；两次 BF16 adapter 权重均为 W_adapter=2DR=51,380,224 bytes\n原始每次本地：T₀ = [W_adapter + 2B(D+R)]/8,000,000\n切分 routed_down：T_local = [W_adapter/8 + 2BD + 2BR/8]/8,000,000\n切分 routed_up：T_local = [W_adapter/8 + 2BR + 2BD/8]/8,000,000\nB1 routed_down：6.425216 → 0.804720 µs\nB1 routed_up：  6.425216 → 0.803936 µs\nrouted_up 完整路径：1.007964 + 0.803936 + 1.013938 = 2.825838 µs\n因此 routed_up 净省 3.599378 µs；不是把本地约 8 倍直接当作整个路径约 8 倍。'))
    rows=[]
    for b in [1,8,16]:
        r=3584;w=2*D*r;old=(w+2*b*(D+r))/H
        for name,local in [('routed_down',(w/P+2*b*D+2*b*r/P)/H),('routed_up',(w/P+2*b*r+2*b*D/P)/H)]:
            for v,label,val in [('initial',name,old),('h38','mla_'+name+'_row',local)]:
                es=list(csv.DictReader((base/f'data/{v}_B{b}/layer_1_events.csv').open()))
                obs=sum(float(e['hbm_us']) for e in es if e['device'].endswith('-0') and e['label']==label)
                check(name+' '+v,b,val,obs)
            rows.append([b,name,f(old),f(local),f(old-local)])
    out.append(table(['B','投影','原始本地','分片后本地','本地节省（未扣通信）'],rows))
    out.append('<p>routed_down 的输入广播可以与其他消费者共享，所以不能把每条逻辑分支的广播重复加到总账；以下采用实际 GPU0 事件核对 MoE 净收益。</p>')
    out.append('<h3>E. MoE 净收益闭合：本地省下的时间 − 新增通信成本</h3>')
    buckets=['shared FFN','routed adapters','router gate','routed experts','communication events','other local']
    summaries={}
    for b in [1,8,16]:
        for v in ['initial','h38']:
            er=list(csv.DictReader((base/f'data/{v}_B{b}/layer_1_events.csv').open()))
            tl=list(csv.DictReader((base/f'data/{v}_B{b}/layer_timeline.csv').open()))
            seg=[x for x in tl if x['layer']=='1'];origin=float(seg[0]['start_ms']);lo=(float(seg[1]['start_ms'])-origin)*1000;hi=(float(seg[1]['end_ms'])-origin)*1000
            sums=collections.defaultdict(float)
            for e in er:
                if not e['device'].endswith('-0') or float(e['end_us'])<=lo+1e-7 or float(e['start_us'])>=hi-1e-7:continue
                label=e['label'];w=float(e['weight_read_bytes'])
                assert float(e['start_us'])>=lo-1e-6 and float(e['end_us'])<=hi+1e-6
                if float(e['network_base_us'])>0:k='communication events'
                elif label in ['sw_up','sw_down'] or label=='local_gated_ffn_bundle' and abs(w-16516080)<1:k='shared FFN'
                elif label=='expert' or label=='local_gated_ffn_bundle':k='routed experts'
                elif label in ['routed_down','routed_up','mla_routed_down_row','mla_routed_up_row']:k='routed adapters'
                elif label in ['gate','mla_gate_row']:k='router gate'
                else:k='other local'
                sums[k]+=float(e['duration_us'])
            check('L1 FFN additive event closure '+v,b,sum(sums.values()),hi-lo)
            summaries[v,b]=sums
        rows=[[k,f(summaries['initial',b][k]),f(summaries['h38',b][k]),f(summaries['initial',b][k]-summaries['h38',b][k])] for k in buckets]
        rows.append(['总计',f(sum(summaries['initial',b].values())),f(sum(summaries['h38',b].values())),f(sum(summaries['initial',b].values())-sum(summaries['h38',b].values()))])
        out.append(f'<h4>B={b}，第 1 层 MoE / GPU0，单位 µs</h4>'+table(['实际事件组','INITIAL','H38','节省（负值=增加）'],rows))
    out.append('<p>此表按完整事件时长互斥分组；communication events 包含通信算子自身的本地工作，不与其他行重复计费。当前选定 GPU0 区间无额外空闲，组内总和与 FFN hidden-ready 区间一致。它是模拟调度的成本闭合，不是逐个开关 pass 的独立因果消融，也不能把八卡同类成本再相加当总延迟。</p>')
    out.append(formula('为什么更大的 batch 仍被 expert 读取支配？（仅 B=1/8/16 的当前路由模型）\n每 expert 平均 token 数 M=B×16/896=B/56；每 GPU 112 experts。\n单 expert 的 packed FP4 up/down 权重+scales = 17,547,264 bytes\n每 GPU expert 权重读取 = 112×(B/56)×17,547,264 = 35,094,528B bytes\n原始含中间读写：T_expert = (35,094,528B + 53,248B)/8,000,000\n                         = 4.393472B µs\n融合后：T_expert = (35,094,528B + 28,672B)/8,000,000 = 4.390400B µs\n融合只省 0.003072B µs；主要权重读取不变。\n因此不能把 MoE 的大部分收益归于 routed-expert fusion：主要收益来自 shared FFN、adapters 和 router 的分片，减去新增通信。'))
    for b in [1,8,16]:
        for v,coef in [('initial',4.393472),('h38',4.3904)]:check('expert weight + IO formula '+v,b,coef*b,summaries[v,b]['routed experts'])
    out.append('<h3>F. 回到整模型：避免局部算子解释与总时间脱节</h3>')
    rows=[]
    for b in [1,8,16]:
        a,c=[json.loads((base/f'data/{v}_B{b}/summary.json').read_text()) for v in ['initial','h38']]
        get=lambda k:(a['endpoint_segments_ms'][k]-c['endpoint_segments_ms'][k])*1000
        main=get('embedding')+get('logits')+get('dense_FFN')+get('MoE');total=(a['metrics']['latency_ms']-c['metrics']['latency_ms'])*1000
        rows.append([b,f(get('embedding')),f(get('logits')),f(get('dense_FFN')),f(get('MoE')),f(total-main),f(total)])
    out.append(table(['B','Embedding 节省','Logits 节省','Dense 阶段节省','92层 MoE 节省','其余阶段净节省','总节省 / µs'],rows))
    out.append('<p>这些阶段差值按同一次前向的里程碑闭合，包含各自通信和边界；不能再把上面的本地 GEMM 节省额外加一遍。KDA、MLA、输出 norm 等其余阶段可能抵消部分收益。公式解释的是 Original 模拟完成时间；overlapped 吞吐仍按报告后文的投影周期另算。</p>')
    out.append('<p>公式已对照六组复算验证：<a href="formula_validation.json">逐项计算值 / trace 值 / 误差</a>。源代码依据为该 run 的 language/kernels/forward.py、language/utils.py、language/kernels/comm.py、runtime/simulator.py、programs/presets/gb300.py 及 hybrid_optimizations 下的分片/融合实现。没有改变评价器或原始测量记录。</p></section>')
    (base/'formula_validation.json').write_text(json.dumps(checks,indent=2))
    return '\n'.join(out)
