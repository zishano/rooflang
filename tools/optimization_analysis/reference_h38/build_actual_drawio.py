"""Build a navigable draw.io of actual H38 DAGs, not hand-authored flows."""
import base64, collections, html, json, re, shutil, subprocess, urllib.parse, zlib, xml.etree.ElementTree as ET
from pathlib import Path

BASE=Path(__file__).resolve().parent
OUT=BASE/'actual_graph'
mx=ET.Element('mxfile',host='app.diagrams.net',agent='H38 actual ComputeGraph export',version='24.7.17')
audit=[]
def page(pid,title,width=1800,height=1400):
    d=ET.SubElement(mx,'diagram',id=pid,name=title)
    m=ET.SubElement(d,'mxGraphModel',dx='1800',dy='1000',grid='1',gridSize='10',page='0',pageWidth=str(width),pageHeight=str(height),tooltips='1',connect='1',arrows='1')
    r=ET.SubElement(m,'root');ET.SubElement(r,'mxCell',id='0');ET.SubElement(r,'mxCell',id='1',parent='0')
    return r
def vertex(root,nid,label,x,y,w,h,color='#ffffff',tooltip='',link=None,metadata=None):
    attrs=dict(id=nid,label=label,tooltip=tooltip)
    if link:attrs['link']=link
    if metadata is not None:attrs['source_data']=json.dumps(metadata,ensure_ascii=False)
    obj=ET.SubElement(root,'object',attrs)
    c=ET.SubElement(obj,'mxCell',vertex='1',parent='1',style=f'rounded=1;whiteSpace=wrap;html=0;fillColor={color};strokeColor=#52677b;fontColor=#183047;fontSize=12;align=left;verticalAlign=top;spacing=10;')
    ET.SubElement(c,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h),attrib={'as':'geometry'})
def edge(root,eid,src,dst,label='',control=False,meta=None,points=None):
    obj=ET.SubElement(root,'object',id=eid,label=label,tooltip=json.dumps(meta,ensure_ascii=False,indent=2) if meta else '',source_edges=json.dumps(meta,ensure_ascii=False) if meta else '[]')
    c=ET.SubElement(obj,'mxCell',edge='1',parent='1',source=src,target=dst,style=f'edgeStyle=orthogonalEdgeStyle;rounded=0;html=0;endArrow=block;fontSize=9;labelBackgroundColor=#ffffff;strokeWidth=1.2;strokeColor={"#94a3b8" if control else "#466d91"};dashed={1 if control else 0};')
    geo=ET.SubElement(c,'mxGeometry',relative='1',attrib={'as':'geometry'})
    if points:
        arr=ET.SubElement(geo,'Array',attrib={'as':'points'})
        for x,y in points:ET.SubElement(arr,'mxPoint',x=str(x),y=str(y))
def shape(t):return str(t['dtype'])+' ['+','.join(f'{v:g}' if isinstance(v,float) else str(v) for v in t['shape'])+']'
def expert_id(n):
    for w in n['weights'].values():
        m=re.search(r'expert(\d+)',w['weight_id'] or '')
        if m:return int(m[1])
    return -1
def text(n):
    gpu=n['device'].rsplit('-',1)[-1] if n['device'] else 'collective / tensor placement'
    header=(f'Expert {expert_id(n)} · ' if n.get('expert') else '')+n['label']
    lines=[header,f'{n["operator"]} | GPU {gpu} | {n["id"]}']
    if n['boundary']:lines.append(f'EXTERNAL boundary · layer {n["layer"]}')
    for title,key in [('IN','inputs'),('OUT','outputs')]:
        vals=list(n[key].items())
        for p,t in vals[:2]:lines.append(f'{title} {p}: {shape(t)}')
        if len(vals)>2:lines.append(f'{title}: +{len(vals)-2} ports (full ports in tooltip)')
    if n['weights']:
        w=list(n['weights'].items());lines.append('W '+ '; '.join(p+':'+shape(t) for p,t in w[:2]))
        lines.append(f'Weight reads {n["loaded_weight_bytes"]/1e6:.4f} MB · FLOPs {n["flops"]:.5g}')
    if n['trace']:
        ts=[t for t in n['trace'] if 'gb300' in t['device']]
        if ts:
            t=max(ts,key=lambda t:t['end_us']-t['start_us'])
            lines.append(f'C {t["compute_us"]:.4g} / HBM {t["hbm_us"]:.4g} / NET {t["network_us"]:.4g} µs')
            if t['end_us']<=0:lines.append('PRELOAD · before decode measurement')
    return '\n'.join(lines)
def color(n):
    if n.get('bank'):return '#bbf7d0'
    if n['boundary']:return '#f1f5f9'
    if n['device'] is None:return '#fee2e2'
    if n['expert']:return '#d1fae5'
    if 'bundle' in n['label'] or 'history' in n['label']:return '#ede9fe'
    if 'preload' in n['label'] or 'store' in n['label']:return '#fef3c7'
    return '#dbeafe'
def tooltip(n):
    if n.get('bank'):return json.dumps(n,ensure_ascii=False,indent=2)
    brief=dict(n)
    for k in ['inputs','outputs']:
        if len(brief[k])>16:
            brief[k]=dict(list(brief[k].items())[:16])
            brief[k+'_note']='First 16 shown; every port retained in source_data (Edit Data) and source JSON.'
    return json.dumps(brief,ensure_ascii=False,indent=2)
def dot_layout(nodes,edges,key):
    node_height=globals().get('DOT_NODE_HEIGHT',2.25)
    dot=['digraph G { graph [rankdir=TB, nodesep=0.30, ranksep=1.25, splines=polyline, newrank=true, bgcolor="white"]; node [shape=box, style="rounded,filled", fontname="DejaVu Sans", fontsize=10, width=4.8, height='+str(node_height)+', fixedsize=true]; edge [arrowsize=0.6,color="#64748b"];']
    groups=collections.defaultdict(list)
    for n in nodes.values():groups[n.get('device') or 'collectives'].append(n)
    for i,(dev,ns) in enumerate(sorted(groups.items())):
        dot.append(f'subgraph cluster_{i} {{ label={json.dumps(dev)}; color="#cbd5e1";')
        for n in ns:
            label=n['label'] if n.get('bank') else text(n)
            dot.append(f'{n["id"]} [label={json.dumps(label)},fillcolor="{color(n)}"];')
        dot.append('}')
    for (s,t,control),es in edges.items():dot.append(f'{s} -> {t} [style={"dashed" if control else "solid"}];')
    dot.append('}');path=OUT/f'{key}.dot';path.write_text('\n'.join(dot))
    p=subprocess.run(['dot','-Tjson',str(path)],capture_output=True,text=True,check=True,timeout=120)
    layout=json.loads(p.stdout);bb=list(map(float,layout['bb'].split(',')));height=bb[3]
    pos={o['name']:(float(o['pos'].split(',')[0])-float(o['width'])*36+30,height-float(o['pos'].split(',')[1])-float(o['height'])*36+210,float(o['width'])*72,float(o['height'])*72) for o in layout['objects'] if 'pos' in o}
    (OUT/f'{key}_layout.json').write_text(p.stdout)
    subprocess.run(['dot','-Tsvg',str(path),'-o',str(OUT/f'{key}.svg')],check=True,timeout=120)
    return pos,bb

index=page('index','00 · H38 真实计算图 · 导航')
vertex(index,'intro','H38 优化后的真实计算图\n来源：最终优化后的 ComputeGraph + Placement + Simulator trace\nGB300×8 / decode-8k / ATP8 DCP8 EP8 PP1 [93]\n六个层实例：B=1/8/16，各展开 L1 KDA+MoE、L3 MLA+MoE。不是整个 93 层模型的全量展开。',30,30,1400,150,'#dae8fc')
vertex(index,'guide','读图方式\n蓝色：普通计算 / identity；紫色：真实融合节点；红色：collective；黄色：state/KV 预载或持久化；灰色：层外边界。\n实线：真实数据边（端口映射）；虚线：真实控制依赖。GPU 分组来自 placement；collective 的参与内存位置见节点数据。\n绿色 Expert bank 仅用于导航：点击打开对应 GPU 的 112 个真实 expert 节点及全部入出边。\n所有节点可右键 Edit Data 查看完整 inputs/outputs、权重 ID/shape/dtype、设备、FLOPs 与 trace。融合节点保持真实 composite kernel，不捏造内部执行图。\n端口形状中的分数来自 approximate_balanced_routing。C/HBM/NET 是单设备成本（collective 展示最长参与事件），不是三个顺序阶段。',30,200,1400,230,'#fff2cc')
for bi,b in enumerate([1,8,16]):
    for li,lid in enumerate([1,3]):
        key=f'B{b}_L{lid}'
        d=json.loads((OUT/f'{key}.json').read_text());raw={n['id']:n for n in d['nodes']}
        experts=collections.defaultdict(list)
        for n in raw.values():
            if n['expert']:experts[n['device']].append(n)
        main={k:n for k,n in raw.items() if not n['expert']};owners={k:k for k in main}
        for device,ns in experts.items():
            rank=device.rsplit('-',1)[-1];bid=f'bank_gpu{rank}'
            for n in ns:owners[n['id']]=bid
            main[bid]=dict(id=bid,bank=True,boundary=False,device=device,label=f'GPU {rank} · Expert bank\n{len(ns)} actual fused experts\nClick to expand all nodes\nEP8 · balanced routing\nNo expert is deleted from exported graph',members=[n['id'] for n in ns])
        grouped=collections.defaultdict(list)
        for e in d['edges']:
            s,t=owners[e['source']],owners[e['target']]
            if s!=t:grouped[s,t,e['control']].append(e)
        pos,bb=dot_layout(main,grouped,key)
        root=page(key,f'{key} · H38 全8GPU实际DAG',int(bb[2]+100),int(bb[3]+400))
        vertex(root,'title',f'{key} · H38 实际优化计算图 | {d["node_count"]} 层内节点 + {d["boundary_count"]} 层外边界 | {len(d["edges"])} 条真实依赖\n主图保留所有非 expert 节点；896 个 expert 按 GPU 导航到子页。每条 bank 边保留原始边列表。\n展开节点 / 端口 / 权重请右键 Edit Data；双击文字可编辑。灰色边界不是新增算子。',30,20,min(max(bb[2],1400),2600),150,'#dae8fc',link='data:page/id,index')
        layout=json.loads((OUT/f'{key}_layout.json').read_text())
        for cluster in layout['objects']:
            if 'bb' not in cluster:continue
            x1,y1,x2,y2=map(float,cluster['bb'].split(','))
            c=ET.SubElement(root,'mxCell',id='frame_'+cluster['name'],value=cluster.get('label',''),vertex='1',parent='1',style='rounded=0;fillColor=none;strokeColor=#cbd5e1;fontSize=22;fontColor=#64748b;align=center;verticalAlign=top;spacingTop=5;connectable=0;')
            ET.SubElement(c,'mxGeometry',x=str(x1+30),y=str(bb[3]-y2+210),width=str(x2-x1),height=str(y2-y1),attrib={'as':'geometry'})
        for nid,n in main.items():
            label=n['label'] if n.get('bank') else text(n)
            link=f'data:page/id,{key}_GPU{n["device"].rsplit("-",1)[-1]}' if n.get('bank') else None
            vertex(root,nid,label,*pos[nid],color(n),tooltip(n),link,n)
        for i,((s,t,control),es) in enumerate(grouped.items()):
            if control:label='control' if len(es)==1 else f'{len(es)} controls'
            elif len(es)>1:label=f'{len(es)} exact tensor routes · expand bank'
            else:
                e=es[0];label='\n'.join(f'{a} → {b}: {shape(raw[e["source"]]["outputs"][a])}' for a,b in e['mapping'].items())
            edge(root,f'e{i}',s,t,label,control,es)
        represented=set(n['id'] for n in raw.values() if not n['expert'])
        represented_edges={json.dumps(e,sort_keys=True) for es in grouped.values() for e in es}
        for device,ns in sorted(experts.items()):
            rank=device.rsplit('-',1)[-1];pid=f'{key}_GPU{rank}';members={n['id'] for n in ns}
            es=[e for e in d['edges'] if e['source'] in members or e['target'] in members]
            boundary={e[k] for e in es for k in ['source','target']}-members
            inbound=sorted(n for n in boundary if any(e['source']==n for e in es))
            outbound=sorted(boundary-set(inbound))
            root=page(pid,f'{key} · GPU{rank} · 112 Experts',2700,6300)
            vertex(root,'title',f'{key} / GPU{rank} · 全部 {len(ns)} 个实际 expert 融合节点\n位置为可读性排列，不表示新增串行顺序；所有箭头来自真实图。每个 expert 的 up/down 在 H38 中就是一个融合节点。\n灰色框为真实入出边界。点击本标题返回主图。',30,20,2560,120,'#dae8fc',link=f'data:page/id,{key}')
            coords={}
            for j,nid in enumerate(inbound):coords[nid]=(30+j*390,175,365,230)
            for j,n in enumerate(sorted(ns,key=expert_id)):coords[n['id']]=(30+(j%7)*390,490+(j//7)*310,365,240)
            bottom=490+((len(ns)+6)//7)*310
            for j,nid in enumerate(outbound):coords[nid]=(30+j*390,bottom+80,365,230)
            for nid,xy in coords.items():
                n=raw[nid];vertex(root,nid,text(n),*xy,'#d1fae5' if nid in members else '#f1f5f9',tooltip(n),metadata=n)
            for i,e in enumerate(es):
                label='control' if e['control'] else ', '.join(f'{a}→{b}' for a,b in e['mapping'].items())
                edge(root,f'e{i}',e['source'],e['target'],label,e['control'],[e])
            represented.update(members);represented_edges.update(json.dumps(e,sort_keys=True) for e in es)
        assert represented==set(raw)
        assert represented_edges=={json.dumps(e,sort_keys=True) for e in d['edges']}
        audit.append(dict(case=key,all_nodes=len(raw),layer_nodes=d['node_count'],expert_nodes=d['expert_count'],all_edges=len(d['edges']),represented_nodes=len(represented),represented_edges=len(represented_edges),status='PASS'))
        vertex(index,'nav_'+key,f'{key} · '+('KDA + MoE' if lid==1 else 'MLA + MoE')+f'\n{d["node_count"]} nodes / {len(d["edges"])} edges\n打开实际 8-GPU 计算图',30+li*720,470+bi*180,680,140,'#dbeafe',link='data:page/id,'+key)
        print('Built',key,flush=True)
target=BASE/'inference_comparison.drawio'
backup=BASE/'inference_flow_summary.drawio'
if target.exists() and not backup.exists():shutil.copy2(target,backup)
for diagram in mx:
    root=diagram.find('mxGraphModel/root');ids={e.attrib['id'] for e in root}
    for e in root:
        cell=e.find('mxCell') if e.tag=='object' else e
        for k in ['source','target','parent']:
            if k in cell.attrib:assert cell.attrib[k] in ids,(diagram.attrib['id'],k,cell.attrib[k])
# Native draw.io per-page compression keeps complete metadata but avoids a
# 100 MB text file. Verify lossless decode before saving the actual artifact.
page_ids={d.get('id') for d in mx}
for diagram in mx:
    model=diagram.find('mxGraphModel')
    for ob in model.iter('object'):
        link=ob.get('link','')
        if link.startswith('data:page/id,'):assert link.split(',',1)[1] in page_ids
    raw=ET.tostring(model,encoding='unicode')
    encoded=urllib.parse.quote(raw,safe="~()*!.'-_").encode()
    compressor=zlib.compressobj(9,zlib.DEFLATED,-15)
    payload=base64.b64encode(compressor.compress(encoded)+compressor.flush()).decode()
    decoded=urllib.parse.unquote(zlib.decompress(base64.b64decode(payload),-15).decode())
    assert decoded==raw
    diagram.remove(model);diagram.text=payload
ET.ElementTree(mx).write(target,encoding='utf-8',xml_declaration=True)
(OUT/'coverage_validation.json').write_text(json.dumps(audit,indent=2))
links=''.join(f'<li><a href="{a["case"]}.svg">{a["case"]} 全8GPU主图 SVG</a> · <a href="{a["case"]}.json">完整节点/端口/权重/边 JSON</a> — {a["layer_nodes"]} 层内节点，{a["all_edges"]} 条边</li>' for a in audit)
(OUT/'index.html').write_text('<!doctype html><meta charset="utf-8"><title>H38 实际计算图</title><style>body{font:17px system-ui;line-height:1.8;margin:40px;max-width:1200px}a{color:#1455a0}</style><h1>H38 实际优化计算图</h1><p><a href="../inference_comparison.drawio">打开 / 下载完整 draw.io（55 页，含 48 个 GPU expert 子图）</a></p><p>真实 ComputeGraph 导出；不是流程示意图。主图保留所有非 expert 节点，expert bank 可在 draw.io 内点击展开全部 112 个融合节点。SVG 用于浏览主图；所有原始节点和边均保存在 JSON，覆盖校验为 PASS。</p><ul>'+links+'</ul><p><a href="coverage_validation.json">节点和边全覆盖校验</a> · <a href="../inference_flow_summary.drawio">旧流程示意图（保留）</a></p>')
print('DONE:',target,'pages',len(mx),flush=True)
