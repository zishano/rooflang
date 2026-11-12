"""Readable real DAG: GPU0, GPU7 and two experts per shown rank; ellipses."""
from pathlib import Path
import base64, collections, json, shutil, subprocess, urllib.parse, zlib, xml.etree.ElementTree as ET
BASE=Path(__file__).resolve().parent
# Share node/edge rendering helpers without running the full 55-page export.
helper=BASE/'build_actual_drawio.py'
env={'__file__':str(helper)}
exec(compile(helper.read_text().split("index=page('index'")[0],str(helper),'exec'),env)
OUT=BASE/'actual_graph/compact';OUT.mkdir(exist_ok=True)
env['OUT']=OUT
def simple_node_text(n):
    location='GPU '+n['device'].rsplit('-',1)[-1] if n['device'] else 'Collective'
    return f'{n["label"]}\n{n["operator"]} | {location} | {n["id"]}'
env['text']=simple_node_text
env['DOT_NODE_HEIGHT']=0.8
page,vertex,edge,text,color,tooltip,dot_layout=[env[k] for k in ['page','vertex','edge','text','color','tooltip','dot_layout']]
mx=env['mx'];audit=[]
index=page('index','导航 · 并行分支省略版')
vertex(index,'intro','H38 优化计算图 · 并行分支省略版\nGPU0  ｜  … GPU1–6 …  ｜  GPU7\n每张代表 GPU 的 expert 展示首尾两个，中间 110 个用省略号表示。\n保留实际算子、融合、通信和依赖；省略仅影响展示，不改变 ATP8/DCP8/EP8。',30,30,1400,170,'#dae8fc')
for bi,b in enumerate([1,8,16]):
    for li,lid in enumerate([1,3]):
        key=f'B{b}_L{lid}'
        d=json.loads((BASE/f'actual_graph/{key}.json').read_text());raw={n['id']:n for n in d['nodes']}
        keep={k:n for k,n in raw.items() if n['device'] is None or n['device'].endswith(('-0','-7')) or n['boundary']}
        owners={k:k for k in keep};groups=collections.defaultdict(list)
        for n in keep.values():
            if n['expert']:groups[n['device']].append(n)
        for dev,ns in groups.items():
            ns.sort(key=env['expert_id']);hidden=ns[1:-1];rank=dev.rsplit('-',1)[-1];nid=f'ellipsis_experts_{rank}'
            for n in hidden:owners[n['id']]=nid;keep.pop(n['id'])
            keep[nid]=dict(id=nid,bank=True,device=dev,boundary=False,label=f'… {len(hidden)} experts …\nGPU {rank}',members=[n['id'] for n in hidden])
        edges=collections.defaultdict(list);omitted=0
        for e in d['edges']:
            if e['source'] not in owners or e['target'] not in owners:omitted+=1;continue
            s,t=owners[e['source']],owners[e['target']]
            if s!=t:edges[s,t,e['control']].append(e)
        pos,bb=dot_layout(keep,edges,key)
        root=page(key,f'{key} · GPU0 … GPU7')
        vertex(root,'title',f'{key} · H38 优化后的计算图\nGPU0   … GPU1–6（省略重复分支）…   GPU7\n每卡 expert：首个 ｜ … ｜ 末个；由 dispatch 分发，计算后在 combine 汇合。\nCollective 仍为 8 卡通信；未绘制中间 6 卡的边。虚线是控制依赖。',30,20,max(1800,min(bb[2],2800)),160,'#dae8fc',link='data:page/id,index')
        layout=json.loads((OUT/f'{key}_layout.json').read_text())
        for c in layout['objects']:
            if 'bb' not in c:continue
            x1,y1,x2,y2=map(float,c['bb'].split(','))
            cell=ET.SubElement(root,'mxCell',id='frame_'+c['name'],value=c.get('label',''),vertex='1',parent='1',style='fillColor=none;strokeColor=#cbd5e1;fontSize=20;verticalAlign=top;')
            ET.SubElement(cell,'mxGeometry',x=str(x1+30),y=str(bb[3]-y2+210),width=str(x2-x1),height=str(y2-y1),attrib={'as':'geometry'})
        for nid,n in keep.items():
            vertex(root,nid,n['label'] if n.get('bank') else text(n),*pos[nid],color(n),tooltip(n),metadata=n)
        for i,((s,t,ctrl),es) in enumerate(edges.items()):
            label='control' if ctrl else f'… {len(es)} parallel routes …' if len(es)>1 else ', '.join(f'{a}→{b}' for a,b in es[0]['mapping'].items())
            edge(root,f'e{i}',s,t,label,ctrl,es)
        audit.append(dict(case=key,display_nodes=len(keep),display_edges=len(edges),omitted_gpu_edges=omitted,shown_gpus=[0,7],experts_shown_per_gpu=2,experts_omitted_per_gpu=110))
        vertex(index,'nav_'+key,f'{key} · '+('KDA + MoE' if lid==1 else 'MLA + MoE')+'\n打开计算图：GPU0 … GPU7',30+li*720,250+bi*160,680,120,'#dbeafe',link='data:page/id,'+key)
        print('Built',key,len(keep),flush=True)
target=BASE/'inference_comparison.drawio';full=BASE/'inference_full.drawio'
if not full.exists():shutil.copy2(target,full)
for diagram in mx:
    model=diagram.find('mxGraphModel');root=model.find('root');ids={e.get('id') for e in root}
    for e in root:
        c=e.find('mxCell') if e.tag=='object' else e
        for key in ['source','target','parent']:
            if c.get(key):assert c.get(key) in ids
    raw=ET.tostring(model,encoding='unicode');enc=urllib.parse.quote(raw,safe="~()*!.'-_").encode()
    z=zlib.compressobj(9,zlib.DEFLATED,-15);payload=base64.b64encode(z.compress(enc)+z.flush()).decode()
    assert urllib.parse.unquote(zlib.decompress(base64.b64decode(payload),-15).decode())==raw
    diagram.remove(model);diagram.text=payload
ET.ElementTree(mx).write(target,encoding='utf-8',xml_declaration=True)
(OUT/'display_manifest.json').write_text(json.dumps(audit,indent=2))
links=''.join(f'<li><a href="compact/{a["case"]}.svg">{a["case"]}：GPU0 … GPU7</a></li>' for a in audit)
(BASE/'actual_graph/index.html').write_text('<!doctype html><meta charset="utf-8"><title>H38 计算图</title><style>body{font:18px system-ui;margin:40px;line-height:1.8}</style><h1>H38 优化计算图 · 并行分支省略版</h1><p><a href="../inference_comparison.drawio">打开 draw.io：7 页</a></p><p>只展示 GPU0、GPU7；各卡 expert 展示首尾两个，中间用省略号表示。实际并行度和通信保持 8 卡。原始全部节点仍在 JSON 中。</p><ul>'+links+'</ul><p><a href="../inference_full.drawio">原完整展开版（55 页）</a></p>')
for file in [BASE/'report.html',BASE/'build_report.py']:
    content=file.read_text().replace('H38 实际优化计算图（55页，含完整 expert 子图）','H38 优化计算图（7页，并行分支用省略号表示）')
    file.write_text(content)
print('Saved compact 7-page drawio; original full graph retained.')

# Publish the same notation at the original actual_graph/B*_L*.svg paths.
graph_dir=BASE/'actual_graph';archive=graph_dir/'full_expanded';archive.mkdir(exist_ok=True)
cards=[]
for item in audit:
    key=item['case']
    for suffix in ['.svg','.dot','_layout.json','_preview.png']:
        old=graph_dir/f'{key}{suffix}'
        if old.exists() and not (archive/old.name).exists():shutil.copy2(old,archive/old.name)
    dot=OUT/f'{key}.dot'
    code=dot.read_text()
    banner=f'{key} / H38 optimized graph\nGPU 0  |  ... GPU 1-6 omitted ...  |  GPU 7\nTwo representative experts per shown GPU; middle 110 omitted. Collectives still use 8 GPUs.'
    code=code.replace('digraph G {', 'digraph G { graph [labelloc="t",fontsize=24,label='+json.dumps(banner)+'];',1)
    dot.write_text(code)
    subprocess.run(['dot','-Tsvg',str(dot),'-o',str(OUT/f'{key}.svg')],check=True)
    subprocess.run(['dot','-Tpng','-Gsize=20,20','-Gdpi=120',str(dot),'-o',str(graph_dir/f'{key}_preview.png')],check=True)
    for suffix in ['.svg','.dot','_layout.json']:shutil.copy2(OUT/f'{key}{suffix}',graph_dir/f'{key}{suffix}')
    ET.parse(graph_dir/f'{key}.svg')
    cards.append(f'<section><h2>{key}</h2><p><a href="{key}.svg">打开 SVG 放大查看</a> · <a href="{key}_preview.png">PNG</a> · <a href="{key}.json">完整原始图数据</a> · <a href="full_expanded/{key}.svg">原全部 GPU 展开图</a></p><a href="{key}.svg"><img src="{key}_preview.png" alt="{key} GPU0 … GPU7"></a></section>')
(graph_dir/'index.html').write_text('<!doctype html><html lang="zh"><meta charset="utf-8"><title>H38 并行分支省略计算图</title><style>body{font:17px system-ui;margin:32px;line-height:1.8;color:#183047}section{border-top:1px solid #ddd;margin-top:30px}img{max-width:100%;max-height:850px;object-fit:contain}a{color:#1455a0}</style><h1>H38 优化计算图：两个代表分支 + 省略号</h1><p>GPU0 ｜ … GPU1–6 … ｜ GPU7；每个代表 GPU 展示首尾两个 expert，中间 110 个用省略号表示。实际仍为 8 卡并行。图中保留关键算子、融合、通信与真实依赖；完整 JSON 未做删减。</p><p><a href="../inference_comparison.drawio">可编辑 draw.io（7 页）</a> · <a href="../inference_full.drawio">原完整 draw.io</a></p>'+''.join(cards)+'</html>')
print('Published six compact SVGs and PNG previews at actual_graph root; full views archived.')
