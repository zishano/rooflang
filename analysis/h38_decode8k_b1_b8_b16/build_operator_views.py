"""Adapt exact H38 replay events to the existing three-track plotter.

Also exports a standalone, searchable, zoomable per-event browser.
No simulation or cost changes are performed here.
"""
import collections, concurrent.futures, csv, html, json, subprocess, sys
from pathlib import Path

BASE=Path(__file__).resolve().parent
PLOT=BASE.parent/'plot_two_lane_timeline.py'
OUT=BASE/'operator_views'
OUT.mkdir(exist_ok=True)
cases=[]
def prepare(v,b,lid):
    src=BASE/f'data/{v}_B{b}'
    rows=list(csv.DictReader((src/f'layer_{lid}_events.csv').open()))
    rows=[r for r in rows if r['device'].endswith('-0')]
    numeric=['start_us','end_us','duration_us','compute_us','hbm_us','network_base_us','network_elapsed_us','network_exposed_us','weight_read_bytes','input_bytes','output_bytes']
    for i,r in enumerate(rows):
        for k in numeric:r[k]=float(r[k])
        r['kernel_id']=f'event_{i:04d}'
        r['field']=r['label']
        label=r['label']
        if r['network_base_us']>0:category='Communication'
        elif label=='expert':category='MoE experts'
        elif label=='local_gated_ffn_bundle':category=('Shared expert' if abs(r['weight_read_bytes']-16516080)<1 else 'MoE experts')
        elif label.startswith('sw_'):category='Shared expert'
        elif 'gate'==label or 'routed_' in label:category='MoE gate'
        elif any(k in label for k in ['attention','merge','recur','state']):category='Attention core'
        elif any(k in label for k in ['wq','wkv','wo','query','projection']) or label in ['q','k','v']:category='Attention projections'
        else:category='Small / local ops'
        r['category']=category
        if category=='MoE experts':
            suffix='bundle' if r['label']=='local_gated_ffn_bundle' else 'up' if r['operator']=='StridedGemm' else 'down'
            r['field']=f'expert_{i:04d}_{suffix}'
        elif category=='Shared expert' and r['label']=='local_gated_ffn_bundle':
            r['field']='shared_ffn_bundle'
    timeline=list(csv.DictReader((src/'layer_timeline.csv').open()))
    sel=[r for r in timeline if int(r['layer'])==lid]
    start=min(float(r['start_ms']) for r in sel)*1000
    span=max(float(r['end_ms']) for r in sel)*1000-start
    m=json.loads((src/'summary.json').read_text())['metrics']
    key=f'{v}_B{b}_L{lid}'
    folder=OUT/key;folder.mkdir(exist_ok=True)
    with (folder/'events.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    summary=dict(device=rows[0]['device'],layer=lid,layer_span_us=span,
      start_after_measurement_us=start,full_run_us=m['latency_ms']*1000,
      config=dict(gpu_index=0,stage=f'decode B={b} / {v.upper()} / ATP8 DCP8 EP8 PP1'))
    (folder/'summary.json').write_text(json.dumps(summary,indent=2))
    return dict(key=key,version=v,batch=b,layer=lid,span=span,rows=rows)
for b in [1,8,16]:
    for lid in [1,3]:
        for v in ['initial','h38']:cases.append(prepare(v,b,lid))
def plot(case):
    p=subprocess.run([sys.executable,str(PLOT),'--input-dir',str(OUT/case['key']),'--dense-labels'],capture_output=True,text=True)
    (OUT/case['key']/'plot.log').write_text(p.stdout+p.stderr)
    if p.returncode:raise RuntimeError(case['key']+': '+p.stderr)
    return case['key']
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    for name in pool.map(plot,cases):print('Plotted',name,flush=True)

template=r'''<!doctype html><html lang="zh"><meta charset="utf-8"><title>逐算子三轨时间线</title>
<style>body{font-family:system-ui,sans-serif;color:#1e293b;margin:24px}h1{font-size:26px}p{line-height:1.7;max-width:1300px}select,input,button{padding:8px;margin:5px}#viewport{overflow:auto;border:1px solid #cbd5e1;background:#fff}table{border-collapse:collapse;width:100%;font-size:12px}td,th{border:1px solid #ddd;padding:6px;text-align:right}td:nth-child(2){text-align:left}th{position:sticky;top:0;background:#eff6ff}tr:hover,tr.active{background:#fff0b5;cursor:pointer}#tab{max-height:470px;overflow:auto}#detail{white-space:pre-wrap;background:#f1f5f9;padding:16px;line-height:1.7}a{color:#1455a0}label{white-space:nowrap}.note{background:#fff8dc;padding:12px}</style>
<h1>逐算子动作：Compute / HBM / Communication 共用时间轴</h1>
<p>固定 GB300×8、decode-8k、ATP8/DCP8/EP8/PP1。第 1 层为 KDA+MoE，第 3 层为 MLA+MoE，层号从 0 开始。所有数据来自已校验的 INITIAL/H38 复算；本页不重新估算成本。</p>
<p class="note">蓝色是计算需求，黄色是 HBM 需求：两者均从同一算子的开始时刻画起，不能相加。红色是通信算子的实际事件区间，并非新增的独立异步 stream。O=网络基础估计；E=事件持续时间；Overlap=与非通信算子事件的时间交集。空白表示该轨没有相应需求，不等于 GPU 整体空闲。细竖线仅帮助定位极短事件，不代表放大后的耗时。</p>
<div><label>Batch <select id="batch"><option>1</option><option>8</option><option>16</option></select></label>
<label>层 <select id="layer"><option value="1">1 · KDA + MoE</option><option value="3">3 · MLA + MoE</option></select></label>
<label>版本 <select id="version"><option value="initial">INITIAL</option><option value="h38">H38</option></select></label>
<label>缩放 <input id="zoom" type="range" min="1" max="30" value="1"><span id="zoomvalue">1×</span></label>
<label><input id="pair" type="checkbox" checked>前后使用相同时间尺度</label>
<label>搜索 <input id="filter" placeholder="例如 routed、Gather、bundle"></label></div>
<p id="meta"></p><div id="viewport"><svg id="chart" xmlns="http://www.w3.org/2000/svg"></svg></div>
<p id="downloads"></p><div id="detail">悬停查看精确值；点击条形或表格行，查看这个算子的动作。缩放后可水平滚动。</div>
<div id="tab"><table><thead><tr><th>事件</th><th>算子 / 类型</th><th>起点 µs</th><th>终点 µs</th><th>E µs</th><th>Compute µs</th><th>HBM µs</th><th>网络 O µs</th><th>权重读取 MB</th></tr></thead><tbody id="rows"></tbody></table></div>
<p><a href="../report.html">返回完整优化报告</a> · 静态图使用仓库原有 plot_two_lane_timeline.py 绘制；交互页保留每个事件，没有把重复 expert 事件合成一个虚构算子。框选层窗口边缘的事件保留完整需求，超出窗口部分裁剪显示。</p>
<script>
const cases=__DATA__;
const $=id=>document.getElementById(id),ns='http://www.w3.org/2000/svg';
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const num=n=>Number(n).toFixed(6);
let current;
function el(tag,attrs,text){let e=document.createElementNS(ns,tag);for(const [k,v]of Object.entries(attrs))e.setAttribute(k,v);if(text!==undefined)e.textContent=text;$('chart').appendChild(e);return e;}
function overlap(r){let spans=current.rows.filter(x=>!x.network_base_us&&x.duration_us>0).map(x=>[Math.max(r.start_us,x.start_us),Math.min(r.end_us,x.end_us)]).filter(x=>x[1]>x[0]).sort((a,b)=>a[0]-b[0]);let sum=0,last=-Infinity;for(let[a,b]of spans){sum+=Math.max(0,b-Math.max(a,last));last=Math.max(last,b)}return sum;}
function select(r){$('detail').textContent=`${r.kernel_id} | ${r.label} | ${r.operator} | GPU0 stream ${r.stream}\n开始 ${num(r.start_us)} → 完成 ${num(r.end_us)} µs；事件 E=${num(r.duration_us)} µs\nCompute=${num(r.compute_us)} µs；HBM=${num(r.hbm_us)} µs；网络基础 O=${num(r.network_base_us)} µs；网络 elapsed=${num(r.network_elapsed_us)} µs\n${r.network_base_us?'通信与非通信事件交集 Overlap='+num(overlap(r))+' µs':'本地工作按 max(Compute, HBM) 计时，二者不顺序相加。'}\n权重读取 ${(r.weight_read_bytes/1e6).toFixed(6)} MB；输入 ${(r.input_bytes/1e3).toFixed(3)} KB；输出 ${(r.output_bytes/1e3).toFixed(3)} KB\n原始 kernel_layer=${r.kernel_layer}；是否跨越所选层窗口=${r.clipped_by_window}。字节字段为成本模型的逻辑数据量，不是硬件计数器。`;document.querySelectorAll('tr.active').forEach(e=>e.classList.remove('active'));let tr=document.getElementById(r.kernel_id);if(tr)tr.classList.add('active');}
function draw(){current=cases.find(c=>c.batch==$('batch').value&&c.layer==$('layer').value&&c.version==$('version').value);let q=$('filter').value.toLowerCase(),z=+$('zoom').value;$('zoomvalue').textContent=z+'×';let span=$('pair').checked?Math.max(...cases.filter(c=>c.batch==current.batch&&c.layer==current.layer).map(c=>c.span)):current.span;let width=Math.max(1100,$('viewport').clientWidth)*z,left=190,scale=(width-left-30)/span;$('chart').innerHTML='';$('chart').setAttribute('width',width);$('chart').setAttribute('height',540);
 for(let i=0;i<=10;i++){let x=left+i*(width-left-30)/10;el('line',{x1:x,x2:x,y1:70,y2:430,stroke:'#e2e8f0'});el('text',{x,y:465,'text-anchor':'middle','font-size':12},(span*i/10).toFixed(3));}
 const lanes=[['Compute demand',125,'#2563eb'],['HBM / memory demand',270,'#e3a125'],['Communication ops',405,'#ef4444']];for(let[label,y,c]of lanes){el('text',{x:8,y:y+18,'font-size':14},label);el('rect',{x:left,y,width:current.span*scale,height:25,fill:'#f1f5f9'});}
 let labels=[-Infinity,-Infinity,-Infinity],counts=[0,0,0];
 for(const r of current.rows){let match=!q||(r.label+' '+r.operator+' '+r.kernel_id).toLowerCase().includes(q);
  const tracks=[[r.compute_us,0],[r.hbm_us,1],...(r.network_base_us>0?[[r.duration_us,2]]:[])];
  for(let[duration,lane]of tracks){if(duration<=0)continue;let a=Math.max(0,r.start_us),b=Math.min(current.span,r.start_us+duration);if(b<=a)continue;let x=left+a*scale,w=(b-a)*scale,y=lanes[lane][1];let node=el('rect',{x,y,width:w,height:25,fill:lanes[lane][2],opacity:match?1:.12,style:'cursor:pointer'});let title=document.createElementNS(ns,'title');title.textContent=`${r.kernel_id} ${r.label}\nstart=${num(r.start_us)}; E=${num(r.duration_us)}; Compute=${num(r.compute_us)}; HBM=${num(r.hbm_us)}; network O=${num(r.network_base_us)} µs`;node.appendChild(title);node.onclick=()=>select(r);if(w<1){let line=el('line',{x1:x,x2:x,y1:y,y2:y+25,stroke:lanes[lane][2],opacity:match?.65:.08,'stroke-width':.7});line.onclick=()=>select(r);}
   if(match&&x>labels[lane]+150){let row=counts[lane]++%3,ty=y-12-row*24;el('line',{x1:x,x2:x,y1:y,y2:ty+3,stroke:lanes[lane][2],'stroke-width':.6});el('text',{x:x+2,y:ty,'font-size':11,fill:lanes[lane][2]},`${r.label} (${duration.toFixed(4)} µs)`);labels[lane]=x;}
  }
 }
 el('text',{x:left,y:505,'font-size':13},'Time since layer hidden-ready (µs) · zoom to separate events; hover / click for exact data');
 $('meta').textContent=`${current.version.toUpperCase()} · Batch ${current.batch} · Layer ${current.layer} · GPU0 · 窗口 ${num(current.span)} µs · ${current.rows.length} 个事件（含零时长依赖节点）`;
 let dir=current.key,name=`gpu0_layer${current.layer}_two_lane`;$('downloads').innerHTML=`同款静态图：<a href="${dir}/${name}.png">PNG</a> · <a href="${dir}/${name}.svg">SVG（算子悬停详情）</a> · <a href="${dir}/events.csv">全部算子 CSV</a> · <a href="${dir}/communication_timing.csv">通信 O/E/Overlap CSV</a>`;
 $('rows').innerHTML=current.rows.filter(r=>!q||(r.label+' '+r.operator+' '+r.kernel_id).toLowerCase().includes(q)).map(r=>`<tr id="${r.kernel_id}"><td>${r.kernel_id}</td><td>${esc(r.label)} / ${esc(r.operator)}</td>${['start_us','end_us','duration_us','compute_us','hbm_us','network_base_us'].map(k=>'<td>'+num(r[k])+'</td>').join('')}<td>${num(r.weight_read_bytes/1e6)}</td></tr>`).join('');for(let r of current.rows){let tr=$(r.kernel_id);if(tr)tr.onclick=()=>select(r);}
}
for(const id of ['batch','layer','version','zoom','filter','pair'])$(id).addEventListener('input',draw);draw();
</script></html>'''
(OUT/'index.html').write_text(template.replace('__DATA__',json.dumps(cases,ensure_ascii=False).replace('</','<\\/')))
print('Wrote',OUT/'index.html')
