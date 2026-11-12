"""Export observed simulator data for optimization; never alter evaluation."""
import csv
import json
from collections import defaultdict
from pathlib import Path


def _rows(profile, name):
    value = profile.get(name)
    return value if isinstance(value, list) else []


def _write(path, rows):
    if not rows:
        path.write_text('status\nunavailable\n')
        return
    fields = list(dict.fromkeys(k for r in rows for k in r))
    with path.open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v
                        for k, v in r.items()})


def grouped_operators(profile):
    """Comparable aggregates, not purported one-to-one node matches."""
    groups = {}
    for r in _rows(profile, 'operators'):
        if not r.get('measured'):
            continue
        key = (str(r['layer']), r['device'], r['type'], r['label'])
        g = groups.setdefault(key, dict(zip(('layer', 'device', 'type', 'label'), key),
                                       count=0, elapsed_ms=0., memory_service_ms=0.,
                                       compute_service_ms=0., network_service_ms=0.,
                                       input_bytes=0., output_bytes=0., loaded_weight_bytes=0.))
        g['count'] += 1
        for field in g:
            if field not in ('layer', 'device', 'type', 'label', 'count'):
                g[field] += r.get(field, 0.)
    return groups


def export_diagnostics(profile, output_dir, baseline=None):
    out = Path(output_dir)
    ops = _rows(profile, 'operators')
    measured = [r for r in ops if r.get('measured')]
    _write(out/'operators.csv', ops)
    for name in ('operator_types', 'operator_labels', 'layers', 'devices', 'hbm'):
        _write(out/(name+'.csv'), _rows(profile, name))
    _write(out/'top_operators.csv', sorted(measured, key=lambda r: r['elapsed_ms'], reverse=True)[:50])
    _write(out/'communication.csv', [r for r in measured if r.get('communication')])
    _write(out/'dependencies.csv', [dict(source=e[0], destination=e[1], mapping=e[2])
                                   for e in profile.get('graph', {}).get('edges', [])]
           if isinstance(profile.get('graph'), dict) else [])
    layouts = profile.get('layouts', {})
    layouts = layouts if isinstance(layouts, dict) else {}
    weights = []
    for r in ops:
        for port, t in layouts.get(r['layout_id'], {}).get('weights', {}).items():
            weights.append(dict(operator_id=r['id'], layer=r['layer'], device=r['device'],
                                label=r['label'], port=port, **t))
    _write(out/'weight_consumers.csv', weights)
    _write(out/'operator_groups.csv', list(grouped_operators(profile).values()))
    compared = []
    if baseline is not None:
        old, new = grouped_operators(baseline), grouped_operators(profile)
        for key in sorted(old.keys() | new.keys()):
            a, b = old.get(key), new.get(key)
            row = dict(zip(('layer', 'device', 'type', 'label'), key))
            row['match_scope'] = 'aggregate only; not semantic operator identity'
            row['presence'] = 'both' if a and b else ('added_group' if b else 'removed_group')
            for field in ('count', 'elapsed_ms', 'compute_service_ms', 'memory_service_ms',
                          'network_service_ms', 'input_bytes', 'output_bytes', 'loaded_weight_bytes'):
                row['baseline_'+field] = a[field] if a else None
                row['candidate_'+field] = b[field] if b else None
                row['delta_'+field] = b[field]-a[field] if a and b else None
            compared.append(row)
        _write(out/'operator_group_comparison.csv', compared)
        for name, key in [('layers', 'layer'), ('devices', 'device'), ('hbm', 'memory')]:
            old = {str(r[key]): r for r in _rows(baseline, name)}
            new = {str(r[key]): r for r in _rows(profile, name)}
            rows = []
            for group in sorted(old.keys() | new.keys()):
                a, b = old.get(group, {}), new.get(group, {})
                row = {key: group}
                for field in sorted(a.keys() | b.keys()):
                    if field == key:
                        continue
                    row['baseline_'+field], row['candidate_'+field] = a.get(field), b.get(field)
                    if isinstance(a.get(field), (int, float)) and isinstance(b.get(field), (int, float)):
                        row['delta_'+field] = b[field]-a[field]
                rows.append(row)
            _write(out/(name+'_comparison.csv'), rows)
    lines = ['# 逐算子优化诊断', '',
             '所有成本读取现有trace；不修改仿真或吞吐。累计服务时间、跨卡elapsed、活动区间并集不可相加为端到端延迟。', '',
             f'算子总数：{len(ops)}；测量窗口内：{len(measured)}。',
             '无张量控制节点保留在operators/dependencies中，不误标为通信。', '',
             '## Top-5 测量窗口算子', '',
             '| ID | Layer | Device | Label | elapsed ms | compute服务ms | memory服务ms | network服务ms |',
             '|---|---|---|---|---:|---:|---:|---:|']
    for r in sorted(measured, key=lambda r:r['elapsed_ms'], reverse=True)[:5]:
        lines.append('| '+' | '.join(str(r[k]) for k in ('id','layer','device','label','elapsed_ms',
                     'compute_service_ms','memory_service_ms','network_service_ms'))+' |')
    lines += ['', '## 如何据此选择改进', '',
              '- 查看devices.csv、hbm.csv和weight_consumers.csv，寻找单卡权重驻留/读取与工作集中；热点累计量不自动等于吞吐瓶颈。',
              '- 查看operators.csv的memory_service_ms及输入/输出字节，结合dependencies.csv识别可融合的同卡短链；权重读取不能随意省略。',
              '- 查看communication.csv的参与卡、逻辑payload、算法传输量和网络耗时。普通算子的远程内存访问也可能有network成本，不能仅统计collective。',
              '- post_dependency_gap_ms是实际开始到最晚前驱结束的非负差，可能包含stream排队/资源约束；不是已证明可消除的等待，也不是精确关键路径。',
              '- 分片与控制依赖在profile.json的layouts/graph中；不同版本按layer/device/type/label汇总差异，不能把数字ID视为跨版本算子身份。',
              '- 层和设备成本包含测量窗口内算子；服务成本来自整算子。若算子跨越窗口起点，服务成本不能精确拆成窗口内部分。',
              '- 显存分类仅提供真实峰值、去重静态权重和已有state标签，Activation/Workspace生命周期仍unavailable。',
              '- 效果用原始同case吞吐/延迟配对验证；需要的精确关键路径、因果归因、数值等价检查不由本诊断自动证明。']
    if baseline is not None:
        lines += ['', '## 基线比较', '',
                  'operator_group_comparison.csv按层/设备/类型/标签聚合，新增/消失组不假造配对；layers/devices/hbm_comparison.csv提供对应层级差异。',
                  '配对是否满足固定策略/工作负载条件见profile.json中的comparison；策略不同的差异只能描述，不能作为固定策略改图收益。']
    (out/'operator_diagnosis.md').write_text('\n'.join(lines)+'\n')
