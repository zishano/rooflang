"""Build a self-contained report and editable diagrams from replay evidence."""
import csv, json, html, collections, xml.etree.ElementTree as ET
from pathlib import Path
BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[1]
RUN=ROOT/'agents/kimi_k3_search/runs/run-20261109T083536Z-JpVQiX'
D={(v,b):json.loads((BASE/f'data/{v}_B{b}/summary.json').read_text()) for v in ['initial','h38'] for b in [1,8,16]}
matched=json.loads((RUN/'artifacts/matched_case_comparison.json').read_text())
proof=[]
for b in [1,8,16]:
    r=next(x for x in matched if x['candidate_case']==f'decode-8k:gb300:g8:b{b}:cp1:dp1:ep8:pp93:hybrid-v3:tp8:dcp8')
    for v,prefix in [('initial','initial'),('h38','candidate')]:
        d=D[v,b]
        for k in ['tokens_per_s_gpu_overlapped','tokens_per_s_user_overlapped','latency_ms','state_ready_ms','peak_hbm_gb_overlapped']:
            err=abs(d['metrics'][k]-r[f'{prefix}_{k}'])
            assert err<1e-8,(v,b,k,err)
            proof.append(dict(version=v,batch=b,metric=k,replay=d['metrics'][k],record=r[f'{prefix}_{k}'],abs_error=err,raw_record=r[f'{prefix}_raw']))
(BASE/'validation.json').write_text(json.dumps(proof,indent=2))
E=html.escape
def table(headers,rows):
    return '<table><thead><tr>'+''.join('<th>'+E(str(x))+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+E(str(x))+'</td>' for x in r)+'</tr>' for r in rows)+'</tbody></table>'
def p(t):return '<p>'+t+'</p>'
def f(x):return f'{x:.6f}'
names={'embedding':'Embedding','KDA':'69 × KDA attention','MLA':'24 × MLA attention','dense_FFN':'1 × Dense FFN','MoE':'92 × MoE FFN','final_norm':'输出 AttnRes + RMSNorm','logits':'Logits','sampling':'Sampling','input_read':'Input','state_tail':'State tail'}
keys=list(names)
parts=['<!doctype html><html lang="zh"><meta charset="utf-8"><title>Kimi K3 H38 推理优化分析</title><style>body{font-family:system-ui,sans-serif;max-width:1300px;margin:36px auto;padding:0 24px;color:#183047;line-height:1.75;background:#f8fafc}h1,h2,h3{color:#12385e}table{border-collapse:collapse;width:100%;font-size:13px;background:white;margin:18px 0}th,td{border:1px solid #d9e2eb;padding:7px;text-align:right}th:first-child,td:first-child{text-align:left}th{background:#eaf1f9}section{background:white;padding:20px;margin:25px 0;border-radius:10px}code{background:#edf1f5}svg{max-width:100%;height:auto}a{color:#1557a1}.note{border-left:4px solid #e8a62e;padding:12px;background:#fff8e7}details{margin:14px 0}summary{cursor:pointer;font-weight:bold}</style><h1>Kimi K3：相同并行配置，推理图为什么更快？</h1>']
parts.append(p('来源：run-20261109T083536Z-JpVQiX；INITIAL 对比最终 H38。固定 GB300×8 / decode-8k / ATP8 / DCP8 / ADP1 / EP8 / PP1 / 分区 [93]。本报告于 2026-11-10 用保存的源码副本重新模拟，六个案例的吞吐、Original 延迟、state-ready、峰值 HBM 共 30 项数值均与 run 的 matched_case_comparison.json 对齐（绝对误差 &lt; 1e-8）。'))
parts.append('<p class="note">这些是 Rooflang 成本模型与模拟时间线，不是 GB300 真机 profiler。吞吐使用评估器的通信重叠投影；Original 是模拟器依赖与调度下的完成时间。不能把两者互相当作倒数，也不能把融合后的理论图直接当作已实现的 CUDA kernel。</p>')
parts.append(p('<a href="inference_comparison.drawio">H38 优化计算图（7页，并行分支用省略号表示）</a> · <a href="actual_graph/index.html">真实 DAG 浏览与节点/边数据</a> · <a href="inference_flow_summary.drawio">原六页流程对照示意图</a> · <a href="validation.json">复算校验</a> · <a href="comparison.csv">阶段比较 CSV</a> · <a href="collect.py">复算观察脚本</a>'))
parts.append('<h2>新增：逐算子计算 / HBM / 通信三轨分析</h2><p><a href="operator_views/index.html">打开交互分析页：切换 batch、层、版本，缩放、搜索和点击查看每个算子的动作</a>。页面同时提供与参考图同款的 PNG / SVG、逐算子 CSV，以及通信 O/E/Overlap 数据。计算和 HBM 需求从同一事件起点画起，不能当作顺序阶段相加。</p>')
rows=[]
for b in [1,8,16]:
    a,c=[D[v,b]['metrics'] for v in ['initial','h38']]
    rows.append([b,f"{a['tokens_per_s_gpu_overlapped']:.4f} → {c['tokens_per_s_gpu_overlapped']:.4f}",f"+{(c['tokens_per_s_gpu_overlapped']/a['tokens_per_s_gpu_overlapped']-1)*100:.2f}%",f"{a['latency_ms']:.6f} → {c['latency_ms']:.6f}",f"{(1-c['latency_ms']/a['latency_ms'])*100:.2f}%",f"{a['equivalent_projected_period_ms']:.6f} → {c['equivalent_projected_period_ms']:.6f}"])
parts.append(table(['Batch','每 GPU token/s（投影）','吞吐提升','Original / ms','Original 降幅','等效投影周期 / ms'],rows))
parts.append('<h2>1. 一次 decode 到底在做什么</h2>')
parts.append(p('每个请求输入一个新 token，B=1/8/16 对应本轮生成 1/8/16 个 token；每条请求已有 8192 长度历史。历史 KV 与 KDA state 的 preload 位于测量起点前，测量覆盖本次 token 的前向和必要 state 持久化。这里不是把 8192 个 prompt token 重新做一遍 prefill。运行采用 snapshot_no_append，不能外推为任意长度增长的完整在线服务实测。'))
parts.append(p('全模型：Embedding → 93 个 Transformer 层 → 输出 AttnRes → RMSNorm → Logits → Sampling。层号从 0 开始，MLA 是 3,7,11,…,91,92 共 24 层，其余 69 层是 KDA；第 0 层使用 Dense FFN，其他 92 层使用 MoE。AttnRes 保留跨层残差块依赖，图里的链条省略了这些额外输入，未把它们删除。'))
parts.append(p('PP=[93] 表示所有 93 层都处在同一个流水线 stage，该 stage 内有 8 张卡。它不规定所有算子必须采用相同的切分方式。初始版已有 attention TP、DCP 和 expert parallel，但部分外围投影、共享 FFN、输出头仍集中于 leader。最终版改变的是这些算子的实际权重分片、通信和局部融合。'))
parts.append(table(['维度/算子','初始版','H38'],[
 ['隐藏维度 / 词表','D=7168，V=163840','不变'],
 ['Attention','96 heads；每 rank 最终负责 12 heads','不变；融合部分本地算子'],
 ['MLA DCP8','每 rank 扫描 1024 历史位置；AllGather query 后扫描 96 heads；AllToAll 后回到 12 heads','同样保留全局 softmax 合并与通信'],
 ['EP8','896 experts，每 rank 112 experts；TopK=16','expert 归属保持；up/down 局部融合'],
 ['Embedding','leader [163840,7168]','8 × [163840,896]；Gather hidden'],
 ['Logits','leader [7168,163840]','8 × [7168,20480]；Gather 全量 logits 后采样'],
 ['Dense / shared FFN','leader 上执行','intermediate 33792/8=4224；6144/8=768；局部 up/down 后 Reduce'],
 ['MoE gate / routed adapters','leader 上计算','输出列切分：896/8=112、3584/8=448、7168/8=896；Gather 保留'],
 ['MLA wq_a / wkv','leader 计算','输入 K=7168 按 8 切为 896；partial outputs 做 Reduce 再 norm']]))
parts.append('<h2>2. 生效的优化与不能归因的优化</h2>')
parts.append(p('<b>① 分摊权重读取和计算。</b>Embedding、Logits、Dense/shared FFN、router/adapters、MLA preprocessing 分到 8 卡。它们会增加 Broadcast、Gather 或 Reduce，代价不是零；收益来自原本单卡瓶颈得到分摊。Embedding 的成本模型会计入完整 embedding 权重读取，因此其约 0.294→0.039 ms 收益不能直接照搬到采用 indexed gather 的真实 embedding kernel。'))
parts.append(p('<b>② 避免中间张量落 HBM。</b>同卡 gated up/down 融合保留全部数学工作与权重读取，只去掉内部中间张量的显式写回/再读。MLA 融合 query+absorb、attention+pack、merge+cast+value+gate/wo；AllGather/AllToAll 仍在融合边界外。MoE 的最后相加与残差相加合并，AttnRes→norm 等独占链也能融合。不能说省掉了 expert GEMM、softmax 或路由计算。'))
parts.append(p('<b>③ KDA 全局 norm 改写。</b>初始版收集完整 96×128=12288 维向量，在 leader 计算全局 RMSNorm 后再 scatter；H38 各 rank 对 1536 维局部片段求平方和，跨卡归约并广播每 token 的统计量，再做本地归一化、门控、输出投影融合。全局归一化维度不变，绝不是各卡独立 RMSNorm。只传统计量，减少大向量往返。'))
parts.append(p('<b>④ 复用相同通信、移除冗余 view 拷贝。</b>相同输入和布局的通信可以共享，保留真实消费者依赖。PP1 下没有跨 stage 流水线收益。H38 中 physical block rotation、residual tiles、后期 MLA gate tile 和 routing tiles 的门槛为 B×16≥896，即 B≥56；本报告的三个 batch 均不触发这些优化。不能用“最终 H38”这个名字推断每个 H38 pass 都参与了当前加速。'))
parts.append(p('说明：源码某些标签仍叫 <code>mla_gate_row</code> / <code>mla_routed_down_row</code>，实际分支调用的是 column_split；报告按代码实际切分方向解释，不按标签名字猜测。'))
from quantitative_costs import render as render_quantitative_costs
parts.append(render_quantitative_costs(BASE))
comparison=[]
for b in [1,8,16]:
    a,c=[D[v,b] for v in ['initial','h38']];ma,mc=a['metrics'],c['metrics'];total=ma['latency_ms']-mc['latency_ms']
    parts.append(f'<section><h2>3.{[1,8,16].index(b)+1} Batch={b}：完整推理阶段对照</h2>')
    parts.append(p(f'输入 hidden 为 [{b},1,7168]。每层 MoE 一共有 {b*16} 个 token–expert assignment；模拟器采用 approximate_balanced_routing，将每个 expert 的平均工作量设为 B×16/896={b/56:.6f}，允许分数工作量。这不是一次真实离散路由追踪，尤其不能把 B=1 的结果解释为“896 个专家各执行了一个 token”。'))
    tr=[]
    for k in keys:
        x=a['endpoint_segments_ms'][k];y=c['endpoint_segments_ms'][k];delta=x-y
        tr.append([names[k],f(x),f(y),f(delta),f'{delta/total*100:.2f}%'])
        comparison.append(dict(batch=b,stage=k,initial_ms=x,h38_ms=y,saved_ms=delta,share_of_total_saving_pct=delta/total*100))
    tr.append(['总计',f(ma['latency_ms']),f(mc['latency_ms']),f(total),'100%'])
    parts.append(table(['阶段（全模型汇总）','INITIAL / ms','H38 / ms','节省 / ms（负值=变慢）','占总节省'],tr))
    parts.append(p(f"本轮总共节省 {total:.6f} ms，其中 MoE 节省 {a['endpoint_segments_ms']['MoE']-c['endpoint_segments_ms']['MoE']:.6f} ms。MLA 合计增加 {c['endpoint_segments_ms']['MLA']-a['endpoint_segments_ms']['MLA']:.6f} ms：新增 preprocessing 切分通信与调度代价在这个 batch 下没有被局部融合完全抵消。这里是整套变换后的阶段差值，不是单独关闭某一个 pass 的因果消融。"))
    parts.append(p('表中的 69 个 KDA 与 24 个 MLA 为按类型汇总，真实执行是按层交错的，不是先跑完全部 KDA 再跑 MLA。每层 attention 区间取 hidden bridge ready→FFN bridge ready，FFN 区间取 FFN bridge ready→下一层 hidden ready；所有区间加总严格等于 Original。区间包含依赖等待与边界工作，不等同于该类算子的独占设备服务时间。'))
    for lid,kind in [(1,'KDA + MoE'),(3,'MLA + MoE')]:
        parts.append(f'<h3>第 {lid} 层（{kind}，0-based）：GPU0 算子成本</h3>')
        stage_rows=[]
        for v in ['initial','h38']:
            timeline=list(csv.DictReader((BASE/f'data/{v}_B{b}/layer_timeline.csv').open()))
            selected=[x for x in timeline if int(x['layer'])==lid]
            stage_rows.append([v]+[f(float(x['ms'])*1000) for x in selected]+[f(sum(float(x['ms']) for x in selected)*1000)])
        parts.append(table(['版本','Attention 区间 / µs','MoE 区间 / µs','整层 hidden→hidden / µs'],stage_rows))
        representative=[]
        for v in ['initial','h38']:
            folder=BASE/f'data/{v}_B{b}'
            events=list(csv.DictReader((folder/f'layer_{lid}_events.csv').open()))
            leader=[e for e in events if e['device'].endswith('-0')]
            shared=([e for e in leader if e['label'] in ['sw_up','sw_down']] if v=='initial' else [max([e for e in leader if e['label']=='local_gated_ffn_bundle'],key=lambda e:float(e['weight_read_bytes']))])
            adapter=[e for e in leader if e['label']==('routed_down' if v=='initial' else 'mla_routed_down_row')]
            for title,group in [('Shared FFN 本地计算',shared),('routed_down 本地投影',adapter)]:
                representative.append([v,title]+[f(sum(float(e[k]) for e in group)) for k in ['compute_us','hbm_us','network_exposed_us','duration_us']])
            ag=collections.defaultdict(lambda:[0,0.,0.,0.,0.,0.,0.])
            for e in events:
                if not e['device'].endswith('-0'):continue
                z=ag[e['label']];z[0]+=1
                for i,k in enumerate(['compute_us','hbm_us','network_elapsed_us','hbm_exposed_us','network_exposed_us','duration_us'],1):z[i]+=float(e[k])
            order=sorted(ag.items(),key=lambda x:-x[1][-1])
            parts.append(f'<details><summary>{v.upper()}：{len(order)} 类算子；展开全部计算/HBM/通信成本（µs）</summary>')
            parts.append(table(['算子','事件数','Compute','HBM','Network elapsed','HBM exposed','Network exposed','Σ事件时长'],[[k,z[0]]+[f(x) for x in z[1:]] for k,z in order]))
            parts.append(f'<a href="data/{v}_B{b}/layer_{lid}_events.csv">全部 8 卡逐事件 CSV（包含权重读取字节、起止时间）</a></details>')
        parts.append(table(['版本','代表算子 / GPU0','Compute µs','HBM µs','Network exposed µs','本地事件总时长 µs'],representative))
        parts.append(p('Shared FFN 初始权重读取约 132.129 MB/leader，H38 每卡约 16.516 MB；本地算子 HBM 成本接近八分之一，但 H38 还须支付 ffn_hidden_broadcast 与 ffn_down_reduce，见上方完整表。routed_down 同样由约 51.380 MB/leader 分到约 6.423 MB/GPU，并新增 Broadcast/Gather。这里单列本地算子是为了展示瓶颈变化，不能把本地降幅当成整个 FFN 的端到端收益。'))
        parts.append(f'<img style="width:100%" src="timeline_B{b}_L{lid}.svg" alt="B{b} L{lid} GPU0 roofline 时间线">')
    parts.append('</section>')
parts.append('<h2>4. 为什么 batch 越大，相对收益变小</h2>')
parts.append(p('B=1→8→16，总 Original 节省约 2.50→2.51→2.52 ms，绝对值很接近；同时初始时间从约 5.07 ms 增长到 11.95 ms。因此相同量级的固定成本节省占比下降。MoE 的 expert 工作随 token–expert assignments 增长，优化后 MoE 仍从约 1.34 ms 增长到 7.84 ms，逐渐主导总时间。吞吐投影还受到可隐藏通信量的影响，不能只用上述比例换算。'))
parts.append('<h2>5. 吞吐 +213.68%，为何 Original 只下降约 49.31%</h2>')
parts.append(p('同配置 PP1、并发 batch 数=1：每 GPU token/s = B / 8 × 1000 / 投影周期(ms)。评估器逐 GPU 从完成位置扣除 min(本地服务时间, 暴露通信时间)，再取最慢 GPU / stage 的周期；这是理想重叠投影。Original 则包含实际模拟顺序中的通信与等待。'))
rows=[]
for b in [1,8,16]:
    for v in ['initial','h38']:
        d=D[v,b]
        for rank in [0,1]:
            t=d['devices'][f'n0-nvidia-gb300-{rank}']
            rows.append([b,v,rank]+[f(t[k]) for k in ['local_ms','exposed_network_ms','bubble_ms','last_ms','projected_end_ms']])
parts.append(table(['B','版本','GPU','本地服务 ms','暴露通信 ms','等待 ms','完成 ms','投影完成 ms'],rows))
parts.append(p('以 B=1 为例，GPU0 本地服务 4.567→1.436 ms，其他卡的等待约 3.009→0.033 ms，说明 leader 瓶颈明显缓解；但 GPU0 暴露通信 0.499→1.132 ms，通信实际增加。投影周期 4.567→1.456 ms 才对应 3.1368 倍吞吐，Original 5.066→2.568 ms 仅对应约 1.9726 倍。收益来自分摊本地工作并在投影中隐藏通信，不能描述为“所有通信都减少了”。'))
parts.append('<h2>6. 单算子时间线的读法与边界</h2>')
parts.append(p('沿用 analysis/kimi_k3_single_layer_timing.py 的公式：local=max(compute, HBM)；HBM exposed=max(HBM−compute,0)；network exposed=duration−local。compute+HBM exposed+network exposed=duration。图中三种颜色是 roofline 成本归因，不是三个先后发生的真实物理阶段；原始 compute、HBM、network elapsed 不能直接相加。八卡数据也不能加总当作端到端延迟。'))
parts.append(p('原 run_kimik3_layer_timeline.sh 默认 CP2/DP4，且现有 Python 后端未提供 hybrid TP/DCP 参数，所以不能用默认脚本结果充当本报告案例。新增 collect.py 在保存源码的隔离副本上构造精确 hybrid 配置，复用同一 Simulator 与原评估器，输出 L1/L3 全 GPU 窗口事件；窗口内可能包含相邻层的状态操作，CSV 保留 kernel_layer 与 clipped_by_window 标志。成本表保留跨边界事件的完整服务需求，时间线裁剪到窗口，二者不要强行相加等同窗口时长。'))
parts.append(p('所有权重精度和数学工作以源码保留为准；融合通过成本模型删除内部 activation materialization，不证明已有对应高效 GPU 实现。初始副本包含最终版遗留但未引用的辅助模块，因此整目录 source_fingerprint 与存档 INITIAL 指纹不同；实际 INITIAL 快照文件逐一按字节核验，且六组 30 项核心结果全部对齐。H38 指纹与最终记录一致。'))
parts.append('<h2>7. 可追溯证据与复现</h2>')
parts.append(p('阶段 CSV：data/{initial,h38}_B{1,8,16}/layer_timeline.csv；算子聚合：operator_aggregates.csv；逐层事件：layer_1_events.csv、layer_3_events.csv。运行 collect.py --source &lt;独立源码副本的 rooflang 路径&gt; --version initial|h38 --batch 1|8|16 --out &lt;data目录&gt;；副本应由 run/rooflang 的 Python 源码复制后覆盖对应 source_snapshots/INITIAL 或 H38_ROUTING_GATE_COMBINATION。然后运行 build_report.py。'))
for file in ['hybrid.py','mla_parallel.py','hybrid_optimizations/boundary_columns.py','hybrid_optimizations/ffn_columns.py','hybrid_optimizations/preprocessing_rows.py','hybrid_optimizations/distributed_norm.py','hybrid_optimizations/local_bundles.py','hybrid_optimizations/history_bundles.py','hybrid_optimizations/residual_tiles.py']:
    rel='../../'+str((RUN/'rooflang/programs/models/kimi_k3'/file).relative_to(ROOT))
    parts.append(p(f'<a href="{rel}">{E(file)}</a>'))
parts.append('</html>')
(BASE/'report.html').write_text('\n'.join(parts))
with (BASE/'comparison.csv').open('w',newline='') as h:
    w=csv.DictWriter(h,fieldnames=list(comparison[0]));w.writeheader();w.writerows(comparison)

# Editable draw.io pages, explicit node-edge graphs, no embedded raster images.
mx=ET.Element('mxfile',host='app.diagrams.net',agent='Rooflang analysis',version='24.7.17')
def page(name,left,right,note):
    diag=ET.SubElement(mx,'diagram',name=name,id='page'+str(len(mx)))
    model=ET.SubElement(diag,'mxGraphModel',dx='1500',dy='1800',grid='1',gridSize='10',page='1',pageWidth='1500',pageHeight='1800')
    root=ET.SubElement(model,'root');ET.SubElement(root,'mxCell',id='0');ET.SubElement(root,'mxCell',id='1',parent='0')
    def node(i,label,x,y,w,h,color):
        c=ET.SubElement(root,'mxCell',id=i,value=label,style=f'rounded=1;whiteSpace=wrap;html=0;fillColor={color};strokeColor=#527596;fontSize=16;align=left;spacing=12;',vertex='1',parent='1')
        ET.SubElement(c,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h),attrib={'as':'geometry'})
    node('title',name,30,20,1400,55,'#dae8fc')
    node('note',note,30,90,1400,110,'#fff2cc')
    for col,items in enumerate([left,right]):
        prefix='a' if col==0 else 'b';x=30+col*720
        node(prefix+'title','INITIAL / 优化前' if col==0 else 'H38 / 优化后',x,220,680,50,'#f8cecc' if col==0 else '#d5e8d4')
        for i,label in enumerate(items):
            nid=prefix+str(i);node(nid,label,x,300+i*150,680,115,'#ffffff')
            if i:
                c=ET.SubElement(root,'mxCell',id=prefix+'edge'+str(i),style='edgeStyle=orthogonalEdgeStyle;endArrow=block;strokeWidth=2;',edge='1',parent='1',source=prefix+str(i-1),target=nid)
                ET.SubElement(c,'mxGeometry',relative='1',attrib={'as':'geometry'})
for b in [1,8,16]:
    cols=[]
    for v in ['initial','h38']:
        d=D[v,b];s=d['endpoint_segments_ms'];m=d['metrics'];opt=v=='h38'
        cols.append([f'输入：{b} 个新 token；历史 8192/token request\n历史 KV/state 已 preload，测量从 input read 开始',
          f'Embedding：{s["embedding"]:.6f} ms\n'+('8 卡各持有 hidden 896 列 → Gather 7168' if opt else 'leader 完整权重 [163840,7168]'),
          f'93 层按原顺序交错执行\n69 × KDA attention 合计 {s["KDA"]:.6f} ms\n24 × MLA attention 合计 {s["MLA"]:.6f} ms',
          f'每层 attention 后执行 FFN\nL0 Dense {s["dense_FFN"]:.6f} ms；L1–92 MoE 合计 {s["MoE"]:.6f} ms\n'+('共享 FFN / adapters 切分；局部融合' if opt else 'expert 已 EP8；共享 FFN / adapters leader 执行'),
          f'最终 AttnRes + norm：{s["final_norm"]:.6f} ms\nLogits：{s["logits"]:.6f} ms\n'+('每 GPU 20480 vocab → Gather 全量 logits' if opt else 'leader 计算 163840 vocab'),
          f'Sampling：{s["sampling"]:.6f} ms；生成 {b} token\nOriginal {m["latency_ms"]:.6f} ms\n投影周期 {m["equivalent_projected_period_ms"]:.6f} ms；每 GPU {m["tokens_per_s_gpu_overlapped"]:.4f} token/s'])
    page(f'Batch {b}：端到端推理与时间',*cols,'固定 GB300×8 / ATP8 DCP8 EP8 PP1 [93]。类型合计不是实际层执行顺序；中间层重复结构见后三页。数值为模拟，吞吐来自重叠投影。')
page('KDA：第 1 层 attention（0-based）',[
 'AttnRes / input norm → Q/K/V + gate projections\n96 heads / 8 = 12 heads per GPU',
 '每 GPU：卷积历史 / recurrence state → KDA 本地计算\n保留 state 读写；不是扫描全部 MLA KV',
 'Gather：收集 96×128=12288 维 attention 向量',
 'leader：全局 RMSNorm（全 12288 维）',
 'Scatter 归一化向量 → 每 GPU gate / output projection',
 '合并输出 + AttnRes / FFN norm → MoE（下一页）'],[
 'AttnRes / norm 局部链融合；Q/K/V 与 heads 分工不变',
 '每 GPU：同样的 KDA 状态更新与持久化',
 '每 GPU 对本地 1536 维求平方和 → Reduce FP32 标量/token',
 'Broadcast 全局统计量；仍用 12288 维的全局归一化',
 '本地 norm apply + gate + output projection 融合\n避免完整向量 Gather/Scatter 和内部中间量落 HBM',
 '合并输出 + AttnRes / FFN norm → MoE；通信与 state 保留'],
 'KDA attention ≠ 整层。每层还带 FFN / AttnRes。窗口事件 CSV 包含完整计算、HBM、通信服务，报告给出 batch=1/8/16 对照。')
page('MLA：第 3 层 attention（0-based）',[
 'input norm → leader wq_a / wkv → q norm / kv norm',
 '每 rank 12 heads：query projection → q_absorb',
 'AllGather query → 每 rank 扫描 96 heads × 1024 KV positions',
 'local_attention → pack partial + LSE → AllToAll',
 '每 rank 12 heads：merge_stats → merge_sum → cast → value projection',
 'gate → output projection → 合并输出 → FFN bridge'],[
 'wq_a / wkv：K=7168 分 8 份 → partial Reduce → 全局 norm\n新增通信，保留真实 reduction arithmetic',
 'query projection + q_absorb 本地融合',
 'AllGather 保留；仍扫描同样 8192 总 context',
 'local_attention + pack 融合 → AllToAll 保留',
 'merge + cast + value + 独占 gate/wo 链本地融合\nsoftmax/LSE 的跨分片合并完全保留',
 '合并输出 → FFN bridge；三个小 batch 的 MLA 时间合计略增'],
 '同为 DCP8，未减少历史长度、head 数、精度或 softmax 工作。小 batch 的新增分片通信可能超过融合收益；不能宣称每个阶段都更快。')
page('MoE / FFN：第 1、3 层共同结构',[
 'FFN norm → leader 上计算 router gate 与 routed_down\n共享专家分支从同一 hidden 输入出发（与 routed 分支汇合）',
 'FP32 路由评分 / TopK16；routed_norm；token dispatch\n全局 896 experts，EP8 各 112 experts',
 '每 rank expert gated up → 中间 tensor → down\n权重与平均 active fraction 按原模型计费',
 'token combine → leader routed_up\n共享专家分支：leader shared up → down',
 'routed 与 shared 分支相加 → 残差相加 → 下层 hidden'],[
 'gate / routed_down 列切分；8 卡 Broadcast → 投影 → Gather\n输出列分别 112 / 448；路由与 global norm 输入保持完整',
 '同样 FP32 routing / TopK16 / dispatch；相同 EP8 expert 归属',
 '每 rank expert gated up/down 局部融合\n去掉内部 activation 往返，保留权重和数学工作',
 'combine → routed_up 列切分 896/GPU → Gather\nshared intermediate 768/GPU；本地 up/down → Reduce sum',
 'shared/routed 相加 + 残差相加局部融合 → 下层 hidden'],
 'shared 与 routed 为两条依赖分支，并非按此框序强制串行。B<56：后期 TokenCombineNorm 等 routing tile 未启用。L0 Dense 类似 shared 切分，但 intermediate=4224/GPU。')
ET.indent(mx)
# Make the shared expert path an explicit parallel dependency branch.
root=mx[-1].find('mxGraphModel/root')
for col,prefix in enumerate(['a','b']):
    x=30+720*col
    for i in [1,2,3]:
        c=next(c for c in root if c.attrib['id']==prefix+str(i))
        c.find('mxGeometry').set('width','320')
    c=next(c for c in root if c.attrib['id']==prefix+'3')
    c.set('value','token combine → leader routed_up' if col==0 else 'token combine → routed_up 列切分\n896 cols/GPU → Gather')
    label=('shared 分支：leader\nshared up → 中间张量 → down\nintermediate=6144' if col==0 else 'shared 分支：8 GPUs\nintermediate=768/GPU\nBroadcast → local up/down bundle → Reduce')
    c=ET.SubElement(root,'mxCell',id=prefix+'shared',value=label,style='rounded=1;whiteSpace=wrap;html=0;fillColor=#e1d5e7;strokeColor=#9673a6;fontSize=16;',vertex='1',parent='1')
    ET.SubElement(c,'mxGeometry',x=str(x+360),y='600',width='320',height='160',attrib={'as':'geometry'})
    for i,src,dst in [('fork',prefix+'0',prefix+'shared'),('join',prefix+'shared',prefix+'4')]:
        c=ET.SubElement(root,'mxCell',id=prefix+i,style='edgeStyle=orthogonalEdgeStyle;endArrow=block;strokeWidth=2;',edge='1',parent='1',source=src,target=dst)
        ET.SubElement(c,'mxGeometry',relative='1',attrib={'as':'geometry'})
ET.ElementTree(mx).write(BASE/'inference_flow_summary.drawio',encoding='utf-8',xml_declaration=True)
for diagram in mx:
    root=diagram.find('mxGraphModel/root');ids={c.attrib['id'] for c in root}
    for c in root:
        for attr in ['source','target','parent']:
            if attr in c.attrib:assert c.attrib[attr] in ids

# Roofline attribution timeline for the leader GPU. Full events remain in CSV.
for b in [1,8,16]:
    for lid in [1,3]:
        allrows=[];spans=[]
        for v in ['initial','h38']:
            events=list(csv.DictReader((BASE/f'data/{v}_B{b}/layer_{lid}_events.csv').open()))
            events=[e for e in events if e['device'].endswith('-0')]
            intervals=list(csv.DictReader((BASE/f'data/{v}_B{b}/layer_timeline.csv').open()))
            chosen=[e for e in intervals if int(e['layer'])==lid]
            span=(max(float(e['end_ms']) for e in chosen)-min(float(e['start_ms']) for e in chosen))*1000
            allrows.append(events);spans.append(span)
        scale=1000/max(spans);svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1250" height="270" viewBox="0 0 1250 270"><rect width="1250" height="270" fill="white"/>',f'<text x="20" y="25" font-family="sans-serif" font-size="18">B{b} / Layer {lid} / GPU0 — roofline attribution (µs)</text>']
        for j,(v,events,span) in enumerate(zip(['INITIAL','H38'],allrows,spans)):
            y=60+j*80
            svg.append(f'<text x="20" y="{y+25}" font-size="15">{v}</text><rect x="130" y="{y}" width="{span*scale}" height="38" fill="#e2e8f0"/>')
            for e in events:
                start=float(e['start_us'])
                for k,color in [('compute_us','#4361ee'),('hbm_exposed_us','#e9a23b'),('network_exposed_us','#df625b')]:
                    dur=float(e[k]);a=max(0,start);z=min(span,start+dur)
                    if z>a:svg.append(f'<rect x="{130+a*scale:.3f}" y="{y}" width="{(z-a)*scale:.4f}" height="38" fill="{color}"><title>{E(e["label"])}: {k}={dur:.6f} us; full event {float(e["duration_us"]):.6f} us</title></rect>')
                    start+=dur
            svg.append(f'<text x="{140+span*scale}" y="{y+25}" font-size="13">{span:.3f}</text>')
        for i,(label,color) in enumerate([('Compute','#4361ee'),('HBM exposed','#e9a23b'),('Network exposed','#df625b'),('Waiting','#e2e8f0')]):
            svg.append(f'<rect x="{130+i*230}" y="220" width="18" height="18" fill="{color}"/><text x="{155+i*230}" y="235" font-size="15">{label}</text>')
        svg.append('</svg>');(BASE/f'timeline_B{b}_L{lid}.svg').write_text('\n'.join(svg))
report=(BASE/'report.html').read_text()
for b in [1,8,16]:
    for lid in [1,3]:
        tag=f'<img style="width:100%" src="timeline_B{b}_L{lid}.svg" alt="B{b} L{lid} GPU0 roofline 时间线">'
        report=report.replace(tag,(BASE/f'timeline_B{b}_L{lid}.svg').read_text())
(BASE/'report.html').write_text(report)
print('Generated report.html, 6-page drawio, 6 SVG timelines, comparison.csv; validated 30 metrics.')
