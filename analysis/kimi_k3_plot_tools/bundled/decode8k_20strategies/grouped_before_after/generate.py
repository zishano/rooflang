"""Six-panel INITIAL/P39 comparison using frozen parent-directory evidence."""
from pathlib import Path
import sys
import json
import math
import csv
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from generate_plots import INITIAL, P39, X, Y, strategies, status, sha, read
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import LogLocator, ScalarFormatter, NullFormatter

OUT = Path(__file__).resolve().parent
SOURCE = OUT.parent
manifest = read(SOURCE / 'manifest.json')
for name, digest in manifest['hashes'].items():
    assert sha(SOURCE / name) == digest
rows = [json.loads(line) for line in (SOURCE / 'raw_results.jsonl').read_text().splitlines()]
ss = strategies()
groups = [
    ('PP1 / EP8 | ATP1 & ATP2', [s for s in ss if s['pp'] == 1 and s['tp'] <= 2]),
    ('PP1 / EP8 | ATP4', [s for s in ss if s['pp'] == 1 and s['tp'] == 4]),
    ('PP1 / EP8 | ATP8', [s for s in ss if s['pp'] == 1 and s['tp'] == 8]),
    ('PP2 / EP4 | ATP1 & ATP2', [s for s in ss if s['pp'] == 2 and s['tp'] <= 2]),
    ('PP2 / EP4 | ATP4', [s for s in ss if s['pp'] == 2 and s['tp'] == 4]),
    ('PP4 / EP2 & PP8 / EP1', [s for s in ss if s['pp'] >= 4]),
]
ids = [s['id'] for _, group in groups for s in group]
assert len(ids) == len(set(ids)) == 20
assert [len(g) for _, g in groups] == [3, 3, 4, 3, 3, 4]
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11})
fig, axes = plt.subplots(3, 2, figsize=(23, 21), layout='constrained')
coverage = []
points = []
for panel, (ax, (title, group)) in enumerate(zip(axes.flat, groups), 1):
    handles = []
    valid_all = []
    for index, s in enumerate(group):
        color = ['#0072B2', '#D55E00', '#009E73', '#CC79A7'][index]
        marker = ['o', 's', '^', 'D'][index]
        label = f'ADP{s["adp"]} / ATP{s["tp"]} / DCP{s["dcp"]}'
        if panel == 6:
            label = f'PP{s["pp"]}/EP{s["ep"]} | ' + label
        handles.append(Line2D([], [], color=color, marker=marker, linestyle='-', label=label))
        for version, fp in [('INITIAL', INITIAL), ('P39', P39)]:
            rr = sorted([r for r in rows if r['source_fingerprint'] == fp and r['pp'] == s['pp']
                         and r['attn_tp'] == s['tp'] and r['dcp'] == s['dcp']], key=lambda r: r['batch_size'])
            valid = [r for r in rr if status(r) == 'ok']
            assert len(valid) >= 2, (s, version)
            valid_all.extend(valid)
            coverage.append({'panel': panel, 'strategy': s['id'], 'version': version,
                             'valid_points': len(valid), 'tested_points': len(rr)})
            for r in rr:
                points.append({'panel': panel, 'strategy': s['id'], 'version': version,
                               'batch': r['batch_size'], 'status': status(r), X: r.get(X), Y: r.get(Y)})
            ax.plot([r[X] if status(r) == 'ok' else math.nan for r in rr],
                    [r[Y] if status(r) == 'ok' else math.nan for r in rr],
                    color=color, marker=marker, linestyle='--' if version == 'INITIAL' else '-',
                    markerfacecolor='white' if version == 'INITIAL' else color,
                    markersize=5, linewidth=1.7, alpha=.9)
            for r in [valid[0], valid[-1]]:
                ax.annotate(str(r['batch_size']), (r[X], r[Y]), xytext=(3, (-1 if version == 'INITIAL' else 1)*(4+index*3)),
                            textcoords='offset points', fontsize=8, color=color)
    ax.set_xscale('log'); ax.set_yscale('log')
    for axis in [ax.xaxis, ax.yaxis]:
        axis.set_major_locator(LogLocator(base=10, subs=(1, 2, 5), numticks=15))
        axis.set_major_formatter(ScalarFormatter())
        axis.set_minor_formatter(NullFormatter())
    for field, setter in [(X, ax.set_xlim), (Y, ax.set_ylim)]:
        lo, hi = min(r[field] for r in valid_all), max(r[field] for r in valid_all)
        pad = (hi / lo) ** .1
        setter(lo / pad, hi * pad)
    ax.set(title=f'{panel}. {title}\n{len(group)} strategies / {2*len(group)} curves',
           xlabel='Per-user speed (tokens/s/user)', ylabel='Throughput (tokens/s/GPU)')
    ax.grid(which='major', alpha=.25)
    ax.legend(handles=handles, loc='upper left', bbox_to_anchor=(1.01, 1), fontsize=10, borderaxespad=0)
fig.suptitle('Kimi-K3 | GB300 x8 | decode-8k | INITIAL vs optimized P39\n'
             'Same color = same external strategy; dashed / hollow = INITIAL; solid / filled = P39\n'
             'Ideal-overlap simulation | logarithmic X/Y axes | endpoint labels: batch | panel-specific limits', fontsize=17)
for ext in ['png', 'pdf']:
    fig.savefig(OUT / f'decode8k_20strategies_before_after.{ext}', dpi=180, bbox_inches='tight')
plt.close(fig)
for name, data in [('curve_coverage.csv', coverage), ('batch_points.csv', points)]:
    with (OUT / name).open('w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=list(data[0]))
        writer.writeheader(); writer.writerows(data)
audit = {'source': str(SOURCE / 'raw_results.jsonl'), 'source_sha256': sha(SOURCE / 'raw_results.jsonl'),
         'initial': INITIAL, 'optimized': P39, 'strategies': len(ids), 'curves': len(coverage),
         'valid_points': sum(r['valid_points'] for r in coverage), 'new_simulations': 0,
         'groups': [{'panel': i, 'title': title, 'strategy_ids': [s['id'] for s in group]}
                    for i, (title, group) in enumerate(groups, 1)]}
assert audit['curves'] == 40 and audit['valid_points'] == 364
(OUT / 'validation.json').write_text(json.dumps(audit, indent=2))
(OUT / 'README.md').write_text('''# Decode-8k：20种策略优化前后对照

主图：decode8k_20strategies_before_after.png / .pdf，3行×2列。

| 子图 | 策略分组 | 策略数 | 曲线数 |
|---|---|---:|---:|
| 1 | PP1/EP8，ATP1、2 | 3 | 6 |
| 2 | PP1/EP8，ATP4 | 3 | 6 |
| 3 | PP1/EP8，ATP8 | 4 | 8 |
| 4 | PP2/EP4，ATP1、2 | 3 | 6 |
| 5 | PP2/EP4，ATP4 | 3 | 6 |
| 6 | PP4/EP2和PP8/EP1 | 4 | 8 |

横轴overlapped单用户速度，纵轴overlapped每GPU吞吐；延续调整版双对数坐标。各子图自适应范围，子图内部两版本共用坐标。
同色、同形标记表示同一外部策略；虚线空心点表示INITIAL，实线实心点表示P39。策略颜色在不同子图中复用，以各图例为准。
每条曲线仅起点、终点标batch数字。完整batch值见CSV。没有人为错开点的位置，近似重合可能仍存在。

仅复用上级目录已封存的INITIAL与P39原始数据，不运行新仿真。20种策略全部覆盖，无重复，共40条曲线、364个有效点。
合法batch起点到1024的二倍序列；OOM、契约不通过或投影显存不可行点不绘制且不跨缺口连线。B1024仍可行表示测试域结束，不表示OOM。
优化后内部逻辑分片、投影分片、KDA布局等可能改变，比较的是相同外部策略下的实现组合收益。
数据源哈希、分组、检查结果见validation.json；复现：使用已安装matplotlib的Python执行generate.py，需要保留上级目录证据及generate_plots.py。
''')
print(json.dumps({'output': str(OUT), 'curves': len(coverage), 'valid_points': audit['valid_points']}, indent=2))
