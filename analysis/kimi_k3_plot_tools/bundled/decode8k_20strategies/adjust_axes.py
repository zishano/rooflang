"""Render alternate axes from frozen evidence only; no simulations."""
import json
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import LogLocator, ScalarFormatter, NullFormatter
from generate_plots import OUT, INITIAL, P39, PARTITIONS, X, Y, strategies, status, read, sha

m = read(OUT / 'manifest.json')
for name, digest in m['hashes'].items():
    assert sha(OUT / name) == digest
rows = [json.loads(line) for line in (OUT / 'raw_results.jsonl').read_text().splitlines()]
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10})
audit = {}
for mode in ['log_axes', 'batch_le32_zoom']:
    selected = [r for r in rows if status(r) == 'ok' and (mode == 'log_axes' or r['batch_size'] <= 32)]
    bounds = {}
    for pp in PARTITIONS:
        rr = [r for r in selected if r['pp'] == pp]
        limits = []
        for field in [X, Y]:
            lo, hi = min(r[field] for r in rr), max(r[field] for r in rr)
            if mode == 'log_axes':
                pad = (hi / lo) ** .07
                limits.append((lo / pad, hi * pad))
            else:
                pad = (hi - lo) * .06
                limits.append((max(0, lo - pad), hi + pad))
        bounds[pp] = limits
    audit[mode] = {'bounds': bounds, 'valid_points': len(selected)}
    for version, fp in [('initial', INITIAL), ('optimized_P39', P39)]:
        fig, axes = plt.subplots(2, 2, figsize=(22, 14), layout='constrained')
        for ax, pp in zip(axes.flat, PARTITIONS):
            group = [s for s in strategies() if s['pp'] == pp]
            for idx, s in enumerate(group):
                rr = sorted([r for r in rows if r['source_fingerprint'] == fp and r['pp'] == pp
                             and r['attn_tp'] == s['tp'] and r['dcp'] == s['dcp']
                             and (mode == 'log_axes' or r['batch_size'] <= 32)], key=lambda r: r['batch_size'])
                color = plt.get_cmap('tab10')(idx)
                valid = [r for r in rr if status(r) == 'ok']
                ax.plot([r[X] if status(r) == 'ok' else math.nan for r in rr],
                        [r[Y] if status(r) == 'ok' else math.nan for r in rr],
                        color=color, marker={1:'o',2:'s',4:'^',8:'D'}[s['dcp']],
                        linestyle={1:'-',2:'--',4:'-.',8:':'}[s['dcp']], markersize=4, linewidth=1.35,
                        label=f'ADP{s["adp"]} / ATP{s["tp"]} / DCP{s["dcp"]}')
                labels = valid if mode != 'log_axes' else ([valid[0], valid[-1]] if valid else [])
                for r in labels:
                    ax.annotate(str(r['batch_size']), (r[X], r[Y]), xytext=(3, (idx % 3 - 1)*4),
                                textcoords='offset points', color=color, fontsize=7, va='center')
            if mode == 'log_axes':
                ax.set_xscale('log'); ax.set_yscale('log')
                for axis in [ax.xaxis, ax.yaxis]:
                    axis.set_major_locator(LogLocator(base=10, subs=(1, 2, 5), numticks=15))
                    axis.set_major_formatter(ScalarFormatter())
                    axis.set_minor_formatter(NullFormatter())
            ax.set(xlim=bounds[pp][0], ylim=bounds[pp][1],
                   xlabel='Per-user speed (tokens/s/user)', ylabel='Throughput (tokens/s/GPU)',
                   title=f'PP{pp} / EP{8//pp} | {len(group)} strategies | layers={PARTITIONS[pp]}')
            ax.grid(which='major', alpha=.3)
            ax.legend(loc='upper left', bbox_to_anchor=(1.01,1), fontsize=9, borderaxespad=0)
        subtitle = 'Logarithmic X/Y axes; all valid batches; endpoint batch labels' if mode == 'log_axes' else 'Linear axes, zoom to batch <= 32; labels: batch'
        fig.suptitle(f'Kimi-K3 | GB300 x8 | decode-8k | {version}\n{subtitle}\nIdeal-overlap simulation; matching panel limits across versions', fontsize=15)
        for ext in ['png', 'pdf']:
            fig.savefig(OUT / f'decode8k_20strategies_{version}_{mode}.{ext}', dpi=170, bbox_inches='tight')
        plt.close(fig)
(OUT / 'axis_ranges.json').write_text(json.dumps(audit, indent=2))
(OUT / 'AXIS_VIEWS.md').write_text('''# 坐标调整版

- `*_log_axes.png/pdf`：全部有效点，横纵轴均为对数刻度；仅起点和终点标 batch，减少数字遮挡。
- `*_batch_le32_zoom.png/pdf`：仅 B≤32，采用收紧范围的线性坐标，各有效点标 batch。
- 对应 PP 子图在初始/P39 两版中使用相同范围；不同 PP 可以使用不同范围。线性放大图坐标不一定从零开始。
- 不移动数据点、不改变性能数值、不重新仿真。仍为每图 10+6+3+1=20 条策略曲线。原版图保留。
- 极其接近的策略仍可能重叠；坐标调整不能使相同性能产生不存在的差异。
- 复现：`python adjust_axes.py`。坐标范围见 `axis_ranges.json`。
''')
print('Wrote logarithmic overview and B<=32 zoom views for INITIAL and P39.')
