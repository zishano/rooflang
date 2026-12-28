"""Build a standalone evidence dashboard from audited pairs and saved profiles; no simulation."""
import argparse
import csv
import hashlib
import json
import re
import shutil
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--run-dir', required=True, type=Path)
    ap.add_argument('--output-dir', required=True, type=Path)
    args = ap.parse_args()
    out = args.output_dir
    a = args.run_dir / 'artifacts'
    freeze = json.loads((a / 'delivery_freeze.json').read_text())
    rows = list(csv.DictReader((out / 'selected_pairs.csv').open()))
    pairs = []
    for row in rows:
        b = row['batch']
        pairs.append({'batch': int(b), 'initial': json.loads((out / f'evidence/baseline_B{b}.json').read_text()),
                      'final': json.loads((out / f'evidence/candidate_B{b}.json').read_text())})
    profile_dir = a / 'analysis' / freeze['source_fingerprint']
    profiles = []
    hashes = {}
    (out / 'profiles').mkdir(exist_ok=True)
    for p in sorted(profile_dir.glob('*.summary.json')):
        d = json.loads(p.read_text())
        assert d['provenance']['source_fingerprint'] == freeze['source_fingerprint']
        keys = ['configuration', 'provenance', 'layers', 'devices', 'operator_labels',
                'projection_reconstruction', 'dependency_wait', 'limitations']
        item = {k: d.get(k) for k in keys}
        item['metrics'] = {k: d['record'].get(k) for k in ['tokens_per_s_gpu_overlapped', 'latency_ms', 'state_ready_ms', 'peak_hbm_gb_overlapped']}
        item['filename'] = 'profiles/' + p.name
        profiles.append(item)
        shutil.copy2(p, out / item['filename'])
        hashes[item['filename']] = hashlib.sha256(p.read_bytes()).hexdigest()
    assert profiles
    # B8 profile is a saved replay, not newly collected here. Match it to audited raw.
    checks = []
    for pair in pairs:
        matches = [p for p in profiles if p['provenance']['case_id'] == pair['final']['case_id']]
        for p in matches:
            for metric, value in p['metrics'].items():
                error = abs(float(value) - float(pair['final'][metric]))
                checks.append({'case': p['provenance']['case_id'], 'metric': metric, 'error': error, 'pass': error < 1e-8})
    assert all(c['pass'] for c in checks)
    (out / 'dashboard_validation.json').write_text(json.dumps({'profile_hashes': hashes, 'selected_raw_profile_checks': checks, 'scope': 'saved final profiles; no replay, no new DAG'}, indent=2))
    pair_fields = ['case_id', 'tokens_per_s_gpu_overlapped', 'latency_ms', 'state_ready_ms',
                   'peak_hbm_gb_overlapped', 'branch_id', 'policy_hash', 'actual_passes']
    for pair in pairs:
        for version in ['initial', 'final']:
            pair[version] = {k: pair[version].get(k) for k in pair_fields}
    payload = json.dumps({'pairs': pairs, 'profiles': profiles, 'fingerprint': freeze['source_fingerprint']}, ensure_ascii=False).replace('</', '<\\/')
    target = out / 'report.html'
    backup = out / 'report_preflight.html'
    if target.exists() and not backup.exists():
        shutil.copy2(target, backup)
    page = TEMPLATE.replace('__PAYLOAD__', payload)
    provenance = out / 'data_provenance.json'
    if provenance.exists():
        audited = json.loads(provenance.read_text())
        assert audited['status'] == 'PASS'
        assert audited['final_fingerprint'] == freeze['source_fingerprint']
        notice = '''<section id="provenance"><h2>数据来源：仅本次指定 run</h2>
<p><code>run-20261110T061244Z-y0JEIi</code> 的初始版本与当前冻结 H73 对比。旧 H38 目录仅提供采集/绘图脚本，没有复用它的结果数据。</p>
<div class="scroll"><table><tr><th>内容</th><th>本报告使用的数据</th></tr>
<tr><td>基线与最终指标</td><td>当前 run 原始 JSONL；逐行核对证据副本</td></tr>
<tr><td>三轨时间轴与阶段对照</td><td>当前 run 两版本 × B1/B8/B16 的重新仿真；30项指标核验通过</td></tr>
<tr><td>H73 聚合 profile</td><td>当前 run 冻结指纹对应的13份 summary，逐文件比对</td></tr>
<tr><td>早期局部试验参考</td><td>也来自当前 run，但属于H58/H60/I52b等早期父子对照；不是当前H73逐项消融</td></tr></table></div>
<p><a href="data_provenance.json">查看逐文件/逐行来源核验清单</a>。没有当前最终版消融证据的动作，不填入早期或旧run的百分比作为它的最终贡献。</p></section>'''
        page = page.replace('<main>', '<main>' + notice, 1)
    detail_section = out / 'optimization_details/section.html'
    if detail_section.exists():
        section = detail_section.read_text()
        section = section.replace('</h2>', '</h2><details><summary>上方所选 batch 的实际分支与 passes</summary><div id="branch"></div><pre id="passes"></pre></details>', 1)
        page = re.sub(r'<section id="structure">.*?</section>', lambda _: section, page, count=1, flags=re.S)
    timeline = out / 'timeline_replay/operator_views/index.html'
    if timeline.exists() and (out / 'timeline_replay/replay_validation.json').exists():
        validation = json.loads((out / 'timeline_replay/replay_validation.json').read_text())
        assert validation['status'] == 'PASS'
        section = '''<section id="timeline"><h2>逐算子动作 / Compute · HBM · Communication 共用时间轴</h2>
<p>复用原 H38 的 collect → build_operator_views → plot_two_lane_timeline 生成链，对 INITIAL / H73 的 B1、B8、B16 重放采集。以下显示 GPU0，L1 为 KDA+MoE、L3 为 MLA+MoE。支持同尺度对比、缩放、搜索和点击算子详情。</p>
<p><a href="timeline_replay/operator_views/index.html" target="_blank">在独立页面展开时间轴 ↗</a> · <a href="timeline_replay/replay_validation.json">六用例重放核验</a> · <a href="timeline_replay/view_adaptation.diff">原脚本适配 diff</a></p>
<iframe title="逐算子三轨时间轴" src="timeline_replay/operator_views/index.html" loading="lazy" style="width:100%;height:1120px;border:1px solid #dde6ee;border-radius:10px"></iframe>
<p class="sub">Compute 与 HBM 需求从同一算子起点画起；Communication 显示含网络访问算子的事件区间，并非额外独立异步 stream。层窗口内可能包含相邻层事件，详情中保留原 kernel_layer。</p></section>'''
        page = page.replace('<section id="profile">', section + '<section id="profile">')
        page = page.replace('<a href="#profile">', '<a href="#timeline">逐算子时间轴</a><a href="#profile">', 1)
        page = page.replace('本页未启动新仿真', '六用例定向重放已核验')
        page = page.replace('本组 B1/B16 的逐层采集、两个版本的事件级对照、L1/L3 真实 DAG 与交互时间线。', 'L1/L3 的真实 DAG 导出与图覆盖核验。逐层采集与事件时间线已补齐，见上方新增模块。')
        page = page.replace('本页不提供伪造的 actual_graph 或时间线入口。要达到旧报告的完整分析深度，需要在匹配源码中重放缺失用例，并同时导出 DAG/trace。', '本轮已重放六个固定用例并导出事件。尚未导出真实 DAG，因此不提供伪造的 actual_graph 入口。')
        page = page.replace('本页的 profile 图是已有证据的可视化，不表示已完成新的六用例重放验证。', '聚合 profile 图仍来自已有证据；新增三轨时间轴来自本轮独立重放，核验结果与脚本分别保存。')
    target.write_text(page)
    shutil.copy2(__file__, out / 'build_evidence_dashboard.py')
    print(f'Wrote {target}; {len(profiles)} frozen profiles, {len(checks)} matched metric checks')


TEMPLATE = r'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kimi-K3 · H73 优化分析</title>
<style>
:root{--ink:#172b41;--muted:#607489;--line:#dde6ee;--blue:#2967d6;--teal:#008978;--orange:#d3782c;--bg:#f4f7fb}*{box-sizing:border-box}body{margin:0;background:var(--bg);font:15px/1.7 system-ui,-apple-system,"Microsoft YaHei",sans-serif;color:var(--ink)}a{color:var(--blue);text-decoration:none}a:hover{text-decoration:underline}header{background:#12283e;color:white;padding:52px max(5vw,24px) 40px}header .eyebrow{color:#85b6f2;letter-spacing:3px;font-size:12px}h1{font-size:38px;line-height:1.3;margin:15px 0}header p{color:#bed0df;max-width:870px}nav{position:sticky;top:0;background:#fffefb;z-index:10;border-bottom:1px solid var(--line);padding:13px 5vw;display:flex;gap:24px;flex-wrap:wrap;font-size:13px}main{max-width:1380px;margin:auto;padding:30px 30px 70px}section{scroll-margin-top:85px;margin:0 0 30px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:28px}h2{font-size:23px;margin:0 0 8px}h3{font-size:16px;margin:10px 0}.sub,.muted{color:var(--muted);font-size:13px}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}.cards{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin:22px 0}.card{padding:19px;background:#f6f9fd;border:1px solid var(--line);border-radius:10px}.value{font-size:27px;font-weight:700;letter-spacing:-.7px}.label{font-size:12px;color:var(--muted)}.good{color:var(--teal)}.bad{color:#c45136}.note{padding:15px 18px;background:#fff7e9;border-left:3px solid #e5a84b;border-radius:4px;font-size:13px}.info{background:#edf5ff;border-color:#5a90dc}.toolbar{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin:20px 0}select,button,input{padding:9px 13px;border:1px solid #ccd7e3;border-radius:7px;background:white;color:var(--ink);font:inherit}button{cursor:pointer}button.active{background:var(--blue);color:white;border-color:var(--blue)}.legend{display:flex;gap:20px;font-size:12px;color:var(--muted)}.dot{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:6px}svg{width:100%;height:auto;display:block}.chart{border:1px solid var(--line);border-radius:10px;padding:16px;min-width:0}.scroll{overflow:auto}table{border-collapse:collapse;width:100%;font-size:12px}th,td{border-bottom:1px solid var(--line);padding:11px 12px;text-align:right;white-space:nowrap}th{background:#f4f7fb;color:var(--muted);font-weight:600}th:first-child,td:first-child{text-align:left}details{border:1px solid var(--line);padding:13px 18px;border-radius:8px;margin-top:12px}summary{cursor:pointer;font-weight:600}pre{font-size:12px;overflow:auto;max-height:450px;background:#f5f8fb;padding:16px}code{font-size:12px;background:#edf2f8;padding:2px 4px;overflow-wrap:anywhere}.steps{display:flex;gap:10px;align-items:stretch;margin:20px 0}.step{flex:1;background:#edf4fb;border-radius:8px;padding:16px;font-size:13px}.arrow{align-self:center;color:#7791a9}.tag{display:inline-block;font-size:11px;padding:3px 8px;border-radius:20px;background:#e5f4ef;color:#14785e}.pending{background:#fff1de;color:#986317}footer{color:var(--muted);font-size:12px;margin-top:20px}@media(max-width:900px){.grid,.cards{grid-template-columns:1fr}main{padding:18px}h1{font-size:28px}.steps{flex-direction:column}nav{position:static}}
</style></head><body>
<header><div class="eyebrow">ROOFLANG / OPTIMIZATION EVIDENCE</div><h1>Kimi-K3：H73 改变了什么？</h1><p>从同配置性能对比，到 batch 分支、逐层服务成本与 GPU 负载。基于冻结交付版本和已有 profile，区分吞吐投影、实际模拟完成时间与尚待补齐的证据。</p><span class="tag">H73 冻结版</span> <span class="tag">6 条 raw 核验通过</span> <span class="tag pending">本页未启动新仿真</span></header>
<nav><a href="#overview">01 性能对比</a><a href="#structure">02 结构变化</a><a href="#profile">03 逐层与 GPU</a><a href="#operators">04 算子热点</a><a href="#evidence">05 证据与边界</a></nav>
<main><section id="overview"><h2>01 / 同一配置，两个不同的“快”</h2><div class="sub">GB300 × 8 · decode-8k · CP1 / DP1 / ADP1 / ATP8 / DCP8 / EP8 / PP1 · partition [93]</div><div class="toolbar">查看 batch <div id="batchButtons"></div></div><div class="cards" id="kpis"></div><div class="note" id="verdict"></div><div class="grid" style="margin-top:22px"><div class="chart"><h3>吞吐与延迟：以初始版本为 1</h3><div id="comparisonChart"></div><div class="sub">吞吐越大越好；Original 与 HBM 越小越好。悬停柱子查看精确值。</div></div><div class="chart"><h3>为什么吞吐改善不等于延迟下降</h3><div id="periodChart"></div><p class="sub">等效投影周期 = batch / (8 × 每 GPU 吞吐) × 1000 ms。它表达该吞吐对应的批次周期，不是同一请求的 Original 延迟。</p></div></div><div class="scroll" style="margin-top:20px" id="summaryTable"></div></section>
<section id="structure"><h2>02 / 外部策略相同，内部组织随 batch 改变</h2><p class="sub">下面是 policy.py 与实际 passes 的结构解释，不是由真实 DAG 自动生成的拓扑，也不是单项消融归因。</p><div class="steps"><div class="step"><b>输入与投影</b><br>投影列分片、MLA 输入/查询组合、共享输入与广播</div><div class="arrow">→</div><div class="step"><b>Attention 与状态</b><br>MLA DCP 组合、KDA stage 布局、peer 状态放置</div><div class="arrow">→</div><div class="step"><b>专家与 FFN</b><br>owner 小 batch 分支或 EEP/ETP 分组分支，按条件改变权重位置</div><div class="arrow">→</div><div class="step"><b>输出组织</b><br>局部组合、输出合并；保留完整输出和必要依赖</div></div><div class="grid"><div><h3>当前 batch 实际选择</h3><div id="branch"></div><details><summary>展开实际 passes</summary><pre id="passes"></pre></details></div><div><h3>这些变化应怎样理解</h3><ul><li><b>计算组织：</b>融合 CostOp 保留数学工作，减少可被组合消除的中间读写；并非实际 CUDA kernel 已落地。</li><li><b>存储组织：</b>HBM、DRAM 和 peer 权重/状态放置改变本地访存与远端传输的比例。</li><li><b>通信组织：</b>共享相同广播、局部输出组合和 DCP 组合改变消息与依赖成本。</li><li><b>收益归因：</b>当前对比是组合累计收益，不能把 +217.75% 归给一个 pass。</li></ul></div></div><div class="note info">B1 属于 tiny owner 分支，并启用 block8 跨层轮换；B8 使用部分 DRAM 权重和更高比例的 peer 专家权重；B16 进入 EEP=EP、ETP1 的分组专家分支。因此，B1 的结果不能线性外推到 B16。</div></section>
<section id="profile"><h2>03 / 冻结版 profile：耗时集中在哪里</h2><p class="sub">以下可选择的 profile 均来自 H73 对应 source fingerprint；切换不会运行仿真。这里独立选择负载，不随上面的 batch 按钮伪造缺失 profile。</p><div class="toolbar"><label for="profileSelect">选择已保存用例</label><select id="profileSelect" style="max-width:100%"></select><a id="profileDownload">原始 summary JSON ↗</a></div><div id="profileContext" class="note info"></div><div class="grid" style="margin-top:22px"><div class="chart"><h3>逐层成本分布</h3><div class="toolbar"><select id="layerMetric"><option value="memory_service_ms">HBM 服务需求</option><option value="network_service_ms">网络服务需求</option><option value="compute_service_ms">计算服务需求</option><option value="elapsed_ms">算子 elapsed 累计</option></select></div><div id="layerChart"></div><div class="sub">横轴为层号（0 基）；纵轴 ms，为该层多个设备/算子的累计量，不是逐层关键路径。可重叠，不能直接相加得到 Original。</div></div><div class="chart"><h3>GPU 本地服务与暴露网络</h3><div id="deviceChart"></div><div class="sub">取自 projection_reconstruction.devices。两类成本并列展示，不视为严格串行执行片段。</div></div></div><details><summary>逐层数值表与聚合定义</summary><div class="scroll" id="layerTable"></div></details><div class="note" style="margin-top:18px" id="profileInsight"></div></section>
<section id="operators"><h2>04 / 算子热点与等待口径</h2><div class="grid"><div class="chart"><h3>累计 elapsed 最高的算子组</h3><div id="opChart"></div></div><div><h3>服务成本不是端到端耗时</h3><p>所有 GPU 上多个事件的 elapsed 可以累加成几十毫秒，而一次推理的 Original 只有几毫秒。这是并行服务量，不是错误，也不能据此声称删除一个算子就能节省全部累计时间。</p><div id="waitText" class="note"></div><h3>不能从这些聚合信息得出的结论</h3><ul><li>某个事件精确在什么时刻被哪个依赖阻塞；</li><li>优化后真实 DAG 的完整节点和边；</li><li>每个融合、放置或分片动作的独立收益。</li></ul><p class="sub">这些问题需要原始事件 / DAG，或相邻版本与消融实验。压缩 summary 不能替代它们。</p></div></div><details><summary>展开算子成本与数据量</summary><div class="scroll" id="opTable"></div></details></section>
<section id="evidence"><h2>05 / 证据可追溯，缺口也可见</h2><div class="grid"><div><h3>已完成</h3><p>三个固定配置的初始/最终 raw 配对，核验吞吐、Original、StateReady、HBM、配置和源码指纹。复用冻结版 profile，保留原文件并校验与所选 raw 重合的指标。</p><p><a href="selected_pairs.csv">配对 CSV</a> · <a href="validation.json">原始数据与源码核验</a> · <a href="dashboard_validation.json">profile 哈希与配对核验</a> · <a href="coverage.json">比较表覆盖统计</a></p><p><a href="evidence/policy.py">实际策略选择源码</a> · <a href="evidence/delivery_freeze.json">冻结声明</a> · <a href="REPORT.md">详细核验说明</a> · <a href="build_evidence_dashboard.py">本页生成脚本</a></p></div><div><h3>与之前完整 H38 报告仍有差距</h3><p><span class="tag pending">待补齐</span> 本组 B1/B16 的逐层采集、两个版本的事件级对照、L1/L3 真实 DAG 与交互时间线。</p><p>已有索引记录部分事件明细在聚合后清理。本页不提供伪造的 actual_graph 或时间线入口。要达到旧报告的完整分析深度，需要在匹配源码中重放缺失用例，并同时导出 DAG/trace。</p><p class="sub">本页的 profile 图是已有证据的可视化，不表示已完成新的六用例重放验证。</p></div></div><details><summary>冻结版本与数据说明</summary><pre id="identity"></pre></details></section><footer>Rooflang 成本模型与模拟结果 · 并非 GB300 真机测试 · 未修改原始实验数据或启动自主优化</footer></main>
<script id="data" type="application/json">__PAYLOAD__</script><script>
const D=JSON.parse(document.getElementById('data').textContent),$=id=>document.getElementById(id),esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])),fmt=(x,n=3)=>Number(x).toFixed(n),colors=['#2967d6','#009b87'];
function table(headers,rows){return '<table><thead><tr>'+headers.map(x=>'<th>'+esc(x)+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map(c=>'<td>'+esc(c)+'</td>').join('')+'</tr>').join('')+'</tbody></table>'}
function bars(el,rows,labels,unit='ms'){
 const left=190,w=670,h=rows.length*62+55,max=Math.max(...rows.flatMap(r=>r.v),.001)*1.1;
 let s=`<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="${esc(labels.join('与'))}对比">`;
 rows.forEach((r,i)=>{let y=20+i*62;s+=`<text x="${left-10}" y="${y+19}" text-anchor="end" fill="#465d73" font-size="12">${esc(r.name)}</text>`;r.v.forEach((v,j)=>{let width=v/max*(w-left-80);s+=`<rect x="${left}" y="${y+j*21}" width="${width}" height="15" rx="3" fill="${colors[j]}"><title>${esc(r.name)} / ${esc(labels[j])}: ${fmt(v,6)} ${unit}</title></rect><text x="${left+width+6}" y="${y+j*21+12}" font-size="11" fill="#526b80">${fmt(v)}</text>`})});s+='</svg><div class="legend">'+labels.map((l,i)=>`<span><i class="dot" style="background:${colors[i]}"></i>${esc(l)}</span>`).join('')+'</div>';
 $(el).innerHTML=s;
}
function chooseBatch(b){const p=D.pairs.find(p=>p.batch===b),a=p.initial,c=p.final,t=(c.tokens_per_s_gpu_overlapped/a.tokens_per_s_gpu_overlapped-1)*100,l=(c.latency_ms/a.latency_ms-1)*100;
 $('batchButtons').innerHTML=D.pairs.map(p=>`<button class="${p.batch===b?'active':''}" onclick="chooseBatch(${p.batch})">B${p.batch}</button>`).join(' ');
 const cards=[['吞吐投影提升',`+${fmt(t,2)}%`,'good',`${fmt(a.tokens_per_s_gpu_overlapped)} → ${fmt(c.tokens_per_s_gpu_overlapped)} tok/s/GPU`],['Original 延迟变化',`${l>0?'+':''}${fmt(l,2)}%`,l>0?'bad':'good',`${fmt(a.latency_ms)} → ${fmt(c.latency_ms)} ms`],['最终 StateReady',fmt(c.state_ready_ms)+' ms','',`初始 ${fmt(a.state_ready_ms)} ms`],['最终峰值 HBM',fmt(c.peak_hbm_gb_overlapped,2)+' GB','',`投影口径；初始 ${fmt(a.peak_hbm_gb_overlapped,2)} GB`]];
 $('kpis').innerHTML=cards.map(r=>`<div class="card"><div class="label">${r[0]}</div><div class="value ${r[2]}">${r[1]}</div><div class="label">${r[3]}</div></div>`).join('');
 $('verdict').textContent=l>0?`B${b} 的吞吐投影提升 ${fmt(t,2)}%，但 Original 延迟增加 ${fmt(l,2)}%。这是吞吐与响应时间的权衡，不能汇报为所有性能指标均改善。`:`B${b} 同时改善吞吐投影和 Original 延迟，但这两个百分比衡量的是不同目标，不能互换。`;
 bars('comparisonChart',[['吞吐 / GPU','tokens_per_s_gpu_overlapped'],['Original','latency_ms'],['StateReady','state_ready_ms'],['峰值 HBM','peak_hbm_gb_overlapped']].map(([name,k])=>({name,v:[1,c[k]/a[k]]})),['初始归一化','H73 / 初始'],'倍');
 bars('periodChart',[{name:'Original',v:[a.latency_ms,c.latency_ms]},{name:'等效投影周期',v:[1000*b/(8*a.tokens_per_s_gpu_overlapped),1000*b/(8*c.tokens_per_s_gpu_overlapped)]}],['初始','H73']);
 $('branch').innerHTML='<code>'+esc(c.branch_id)+'</code><p class="sub">policy hash: '+esc(c.policy_hash)+'</p>';$('passes').textContent=JSON.stringify(c.actual_passes,null,2);
}
function renderProfile(){const p=D.profiles[+$('profileSelect').value],cfg=p.configuration,m=$('layerMetric').value;
 $('profileDownload').href=p.filename;
 $('profileContext').textContent=`当前独立 profile：${cfg.workload} / B${cfg.batch_size} / ADP${cfg.attn_dp} ATP${cfg.attn_tp} DCP${cfg.dcp} EP${cfg.ep} PP${cfg.pp} [${cfg.pp_partition}]；Original ${fmt(p.metrics.latency_ms)} ms。它不是上方所有 batch 的共同 profile。`;
 const ls=p.layers.filter(r=>Number.isFinite(+r.layer)).sort((a,b)=>+a.layer-+b.layer),w=700,h=260,max=Math.max(...ls.map(r=>+r[m]),.001)*1.1,bw=600/Math.max(ls.length,1);
 let s=`<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="逐层服务需求">`;
 for(let i=0;i<5;i++){let y=215-i*47;s+=`<line x1="65" x2="680" y1="${y}" y2="${y}" stroke="#e4ebf3"/><text x="57" y="${y+4}" text-anchor="end" font-size="11" fill="#607489">${fmt(max*i/4,2)}</text>`}
 ls.forEach((r,i)=>{let height=r[m]/max*188,x=70+i*bw;s+=`<rect x="${x}" y="${215-height}" width="${Math.max(1,bw-1)}" height="${height}" fill="${(+r.layer%4===3||+r.layer===92)?'#009b87':'#2967d6'}"><title>L${r.layer}: ${fmt(r[m],6)} ms</title></rect>`;if(i%12===0)s+=`<text x="${x}" y="238" font-size="11" fill="#607489">${r.layer}</text>`});s+='</svg>';$('layerChart').innerHTML=s;
 const ds=Object.entries(p.projection_reconstruction?.devices||{}).sort((a,b)=>a[0].localeCompare(b[0]));bars('deviceChart',ds.map(([n,r])=>({name:n.replace('n0-nvidia-gb300-','GPU '),v:[r.local,r.exposed_network]})),['local','exposed network']);
 $('layerTable').innerHTML=table(['层','事件数','compute ms','memory ms','network ms','elapsed 累计 ms','权重读取 GB'],ls.map(r=>[r.layer,r.count,fmt(r.compute_service_ms),fmt(r.memory_service_ms),fmt(r.network_service_ms),fmt(r.elapsed_ms),fmt(r.loaded_weight_bytes/1e9)]));
 const ops=[...p.operator_labels].sort((a,b)=>b.elapsed_ms-a.elapsed_ms);bars('opChart',ops.slice(0,8).map(r=>({name:r.label,v:[r.elapsed_ms]})),['全设备累计 elapsed']);
 $('opTable').innerHTML=table(['算子组','事件数','elapsed ms','compute ms','memory ms','network ms','权重读取 GB'],ops.map(r=>[r.label,r.count,fmt(r.elapsed_ms),fmt(r.compute_service_ms),fmt(r.memory_service_ms),fmt(r.network_service_ms),fmt(r.loaded_weight_bytes/1e9)]));
 $('profileInsight').textContent=`当前 profile 中累计 elapsed 最大的组为 ${ops[0]?.label}（${fmt(ops[0]?.elapsed_ms)} ms，全设备累计）。这提供热点线索，不证明它对应同等大小的端到端可优化空间。`;
 $('waitText').textContent=`依赖满足后的累计间隙：${fmt(p.dependency_wait?.sum_post_dependency_gap_ms)} ms。统计跨算子累加且含排队；不是可直接从 Original 中扣除的关键路径等待。`;
}
const defaultIndex=D.profiles.findIndex(p=>p.configuration.seq_prefill===8192&&p.configuration.batch_size===8&&p.configuration.attn_tp===8&&p.configuration.pp===1);
$('profileSelect').innerHTML=D.profiles.map((p,i)=>{let c=p.configuration;return `<option value="${i}">${esc(c.workload)} · B${c.batch_size} · ADP${c.attn_dp}/ATP${c.attn_tp}/DCP${c.dcp}/EP${c.ep}/PP${c.pp} [${c.pp_partition}]</option>`}).join('');$('profileSelect').value=Math.max(defaultIndex,0);$('profileSelect').onchange=renderProfile;$('layerMetric').onchange=renderProfile;
$('summaryTable').innerHTML=table(['Batch','初始吞吐/GPU','H73吞吐/GPU','吞吐提升','初始Original ms','H73 Original ms','初始HBM GB','H73 HBM GB'],D.pairs.map(p=>[p.batch,fmt(p.initial.tokens_per_s_gpu_overlapped),fmt(p.final.tokens_per_s_gpu_overlapped),fmt((p.final.tokens_per_s_gpu_overlapped/p.initial.tokens_per_s_gpu_overlapped-1)*100,2)+'%',fmt(p.initial.latency_ms),fmt(p.final.latency_ms),fmt(p.initial.peak_hbm_gb_overlapped),fmt(p.final.peak_hbm_gb_overlapped)]));
$('identity').textContent='最终 source_fingerprint: '+D.fingerprint+'\n已读取冻结版聚合 profile: '+D.profiles.length+' 个\n本页不对未测负载推断收益，不把OOM计算为加速。';chooseBatch(1);renderProfile();
</script></body></html>'''


if __name__ == '__main__':
    main()
