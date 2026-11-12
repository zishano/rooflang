import csv,json,hashlib,collections,datetime,shutil,html
from pathlib import Path
R=Path('/mnt/nvme1n1/data/lmk/PROJECT/TEST2/results/runs_kimi_k3_search_1111/run-20261110T061244Z-y0JEIi')
A=R/'artifacts'
O=R/('optimization_analysis_'+datetime.datetime.now().strftime('%Y%m%dT%H%M%S'))
O.mkdir();(O/'evidence').mkdir()
def dump(name,data): (O/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
freeze=json.loads((A/'delivery_freeze.json').read_text())
snap=A/freeze['source_snapshot']
rows=list(csv.DictReader((A/'matched_case_comparison.csv').open()))
selected=[r for r in rows if r['comparison_kind']=='initial_to_candidate' and r['context']=='decode-8k' and r['batch'] in ['1','8','16'] and all(json.loads(r['external_strategy']).get(k)==v for k,v in {'ADP':1,'ATP':8,'DCP':8,'EP':8,'PP':1}.items())]
assert len(selected)==3
selected.sort(key=lambda r:int(r['batch']))
checks=[];sourcechecks=[];raw_evidence={}; metrics=['tokens_per_s_gpu_overlapped','latency_ms','state_ready_ms','peak_hbm_gb_overlapped']
targets=collections.defaultdict(list)
for r in selected:
 for side in ['baseline','candidate']:
  ref=r[side+'_raw']; assert ref.startswith('/workspace/artifacts/')
  p=A/ref.removeprefix('/workspace/artifacts/')
  targets[p].append((int(r[side+'_line']),r,side))
for p, requests in targets.items():
 wanted={n for n,_,_ in requests};found={}
 with p.open() as f:
  for n,line in enumerate(f,1):
   if n in wanted:found[n]=json.loads(line)
   if n>=max(wanted):break
 for n,r,side in requests:
  raw=found[n]; raw_evidence[f'{side}_B{r["batch"]}']=raw
  errs=[]
  for m in metrics:
   if abs(float(r[side+'_'+m])-float(raw[m]))>1e-8:errs.append(m)
  for k,val in {'batch_size':int(r['batch']),'seq_prefill':8192,'attn_dp':1,'attn_tp':8,'dcp':8,'ep':8,'pp':1}.items():
   if raw.get(k)!=val:errs.append(k)
  if raw.get('source_fingerprint')!=r[side+'_source_hash']:errs.append('source_fingerprint')
  checks.append(dict(batch=r['batch'],side=side,path=str(p),line=n,errors=errs,status='PASS' if not errs else 'FAIL'))
  dump('evidence/'+side+'_B'+r['batch']+'.json',raw)
for label,base,manifest in [('candidate',snap,json.loads((snap/'manifest.json').read_text())),('initial',A/'initial_source',json.loads((A/'initial_source_manifest.json').read_text()))]:
 for name,expected in manifest.items():
  if not isinstance(expected,str):continue
  p=base/name
  if label=='initial':p=base/Path(name).name
  sourcechecks.append(dict(version=label,file=name,path=str(p),expected=expected,actual=sha(p) if p.exists() else None,status='PASS' if p.exists() and sha(p)==expected else 'FAIL'))
for name,expected in freeze['manifest'].get('source_hashes',{}).items():
 p=snap/name
 if not p.exists():p=R/'rooflang'/name
 sourcechecks.append(dict(version='final_full_overlay',file=name,path=str(p),expected=expected,actual=sha(p) if p.exists() else None,status='PASS' if p.exists() and sha(p)==expected else 'FAIL'))
counts=collections.Counter((r['comparison_kind'],r['context'],r['baseline_status'],r['candidate_status'],r['baseline_memory_feasible'],r['candidate_memory_feasible']) for r in rows)
dump('coverage.json',[dict(comparison=k[0],context=k[1],baseline=k[2],candidate=k[3],baseline_memory=k[4],candidate_memory=k[5],rows=v) for k,v in sorted(counts.items())])
dump('validation.json',{'scope':'three fixed-strategy pairs only; no simulation or numerical validation','raw_checks':checks,'source_checks':sourcechecks})
with (O/'selected_pairs.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=selected[0]);w.writeheader();w.writerows(selected)
for name in ['delivery_freeze.json','handoff.json','initial_source_manifest.json','batch_dispatch_policy.json']:
 shutil.copy2(A/name,O/'evidence'/name)
shutil.copy2(snap/'manifest.json',O/'evidence/candidate_manifest.json')
shutil.copy2(snap/'programs/models/kimi_k3/hybrid_optimizations/policy.py',O/'evidence/policy.py')
shutil.copy2(__file__,O/'generate_analysis.py')
text=['# H73 优化结果证据分析与后续采集计划','',f'来源：`{R}`',f'输出：`{O}`','',f'冻结版本：`{freeze["source_snapshot"]}`；指纹：`{freeze["source_fingerprint"]}`。','本次只读既有数据，没有运行仿真。没有生成新的真实 DAG 或逐层 trace。','', '## 1. 固定配置原始结果复核','', 'decode-8k，CP1/DP1/ADP1/ATP8/DCP8/EP8/PP1，partition=[93]。吞吐单位 tokens/s/GPU，延迟 ms，HBM 十进制 GB。','', '|Batch|初始→最终吞吐|吞吐提升|Original 初始→最终|Original 变化|StateReady 初始→最终|投影峰值HBM 初始→最终|','|---:|---:|---:|---:|---:|---:|---:|']
for r in selected:
 b=raw_evidence['baseline_B'+r['batch']];c=raw_evidence['candidate_B'+r['batch']]
 text.append(f'|{r["batch"]}|{b[metrics[0]]:.4f} → {c[metrics[0]]:.4f}|{(c[metrics[0]]/b[metrics[0]]-1)*100:+.4f}%|{b["latency_ms"]:.4f} → {c["latency_ms"]:.4f}|{(c["latency_ms"]/b["latency_ms"]-1)*100:+.4f}%|{b["state_ready_ms"]:.4f} → {c["state_ready_ms"]:.4f}|{b[metrics[3]]:.4f} → {c[metrics[3]]:.4f}|')
text+=['','Original变化正数表示变慢。overlapped吞吐是评价器的理想重叠投影，不能等同于单次执行加速。B16应明确保留延迟回退。',f'所选6条原始记录复核：{sum(not c["errors"] for c in checks)}/6通过（四项指标、配置和源码指纹）；不代表全量2424行已审计。','', '## 2. 实际策略与结构差异','']
for r in selected:
 c=raw_evidence['candidate_B'+r['batch']]
 text += [f'### B{r["batch"]}: `{c.get("branch_id")}`','', '实际passes：`'+', '.join(c.get('actual_passes',[]))+'`。','']
text+=['策略代码依据：evidence/policy.py 的 select_independent 与 select。B≤7选择tiny owner HBM；8–13选择部分专家DRAM放置；B≥14在PP1/2/4加入history_expert_tp_1与history_merge_output。B1还启用跨层block8轮换，B1/B8有不同份额的peer专家权重；本组B1/8/16均沿用小batch的peer KDA状态规则。','', '共同方向包括投影分片、专家/投影局部组合、共享广播、DCP组合和KDA布局。这里只核对实际passes及选择代码，尚未重建DAG验证每个pass的具体节点和字节变化；不能把累计提升拆成各pass的独立贡献。', '', '## 3. 源码完整性与恢复','',f'清单核验 {len(sourcechecks)} 项，失败/缺失 {sum(c["status"]!="PASS" for c in sourcechecks)} 项，详见validation.json。','initial_source仅保存部分文件，candidate也是覆盖文件。后续恢复候选时用本run的rooflang作为基础，仅在freeze source_hashes逐项匹配后叠加候选；初始版还需核对protected_hashes及初始兼容性报告，不能假定未列出的辅助代码天然等价。此次未恢复或导入任何源码，也未认证未登记文件。','', '## 4. 覆盖、限制与现有profile','',f'比较表共{len(rows)}行，按比较类型/context/状态/显存可行性分组在coverage.json；不能把初始→最终和父版本→最终混算。','交付声明覆盖decode-8k/16k；父版本为独立I54。历史经验贡献需用parent_to_candidate原始配对验证，不以初始累计收益代替。本次聚焦三个固定配置，不重新声称全域最优或完整搜索。','', '冻结声明中的profile列表见evidence/delivery_freeze.json。目标8k B8 ATP8/DCP8在profile列表内，B1/B16不在该列表内；不因此断言整个run绝无其他trace。已有profile要核对源码hash、配置、生成脚本后才可复用，不能拿B128或ADP8的profile解释本组B1。','', '## 5. 后续可执行采集计划','', '1. 在独立analysis目录重建initial/final两个rooflang包，保存完整manifest和实际导入路径。先解决validation中的失败项及初始源码兼容性。','2. 复制工具包collect.py并适配固定配置、版本标签、输出路径及H73层边界。检查policy调用入口，确认actual_passes与本次六条raw一致。','3. 首先重放两版本B1作冒烟；通过后补B8/B16。默认六次全模型重放；若图导出仍调用collect会多三次，应改为复用当次graph/trace。运行成本以B1实测wall time估计，不预先保证耗时。','4. 每次同时保存层分段、各GPU事件与L1/L3实际优化图。验证Original分段和、StateReady、四项raw指标、完整图覆盖。失败时停止对应报告，不填零或沿用H38数据。','5. 基于新数据生成report.html、actual_graph/index.html、operator_views/index.html。移除H38固定文字、带宽公式及旧路径；紧凑图隐藏项单列。','', '本轮停止于既有数据分析。按工具包README的默认流程，重放仿真另行授权；因此尚无新的逐层归因、完整图或算子时间线。']
report='\n'.join(text)+'\n';(O/'REPORT.md').write_text(report)
(O/'report.html').write_text('<!doctype html><meta charset="utf-8"><title>H73 evidence analysis</title><style>body{max-width:1200px;margin:30px auto}pre{white-space:pre-wrap;font:15px/1.6 sans-serif}</style><pre>'+html.escape(report)+'</pre>')
dump('evidence_manifest.json',{str(p.relative_to(O)):sha(p) for p in (O/'evidence').iterdir()})
print(O);print('raw',checks);print('source fails',[x for x in sourcechecks if x['status']!='PASS'])
