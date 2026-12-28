#!/usr/bin/env python3
"""Build a verified, non-destructive history snapshot. Never delete run files."""
import argparse
import csv
import hashlib
import json
import os
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SKIP_DIRS = {'.git', '.venv', '__pycache__', '.cache', '.codex', '.agents', 'node_modules', 'runs', 'archives', 'history'}
BULK = {'operators.csv', 'dependencies.csv', 'weight_consumers.csv', 'operator_labels.csv'}


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def files_under(path):
    if not path.exists():
        return
    for directory, dirs, files in os.walk(path):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not (Path(directory) / d).is_symlink())
        for name in sorted(files):
            yield Path(directory) / name


def build(output):
    output.mkdir(parents=True, exist_ok=False)
    runs = sorted((HERE / 'runs').glob('run-*'))
    legacy = ROOT / 'agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM'
    if legacy.exists():
        runs.append(legacy)
    inventory, summaries, lessons = [], [], []
    stamp = datetime.now(timezone.utc).isoformat()
    objects = {}  # Hardlink only within the new snapshot, never to a mutable run.

    def copy(src, dst, run_id):
        before = src.stat()
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        sha = digest(dst)
        stable = before.st_size == src.stat().st_size and before.st_mtime_ns == src.stat().st_mtime_ns
        verified = stable and digest(src) == sha
        if sha in objects:
            dst.unlink()
            os.link(objects[sha], dst)
        else:
            objects[sha] = dst
        inventory.append(dict(run=run_id, original=str(src.relative_to(ROOT)),
                              preserved=str(dst.relative_to(output)), bytes=dst.stat().st_size,
                              sha256=sha, status='VERIFIED' if verified else 'SOURCE_CHANGED'))

    shared = output / 'candidates/shared_rules'
    for name in ['AGENTS.md', 'OPTIMIZATION_SKELETON.md', 'ANALYSIS_TOOLS.md', 'BASELINE_COMPARISON_TEMPLATE.md']:
        src = HERE / name
        if src.exists():
            copy(src, shared / name, 'shared')
    skeleton = (shared / 'OPTIMIZATION_SKELETON.md').read_text()
    for i, match in enumerate(re.finditer(r'^### (.+)\n(.*?)(?=^### |\Z)', skeleton, re.M | re.S)):
        lessons.append(dict(id=f'card-{i+1:03}', kind='experience_card', title=match[1],
                            content=match[2].strip(), evidence='candidates/shared_rules/OPTIMIZATION_SKELETON.md',
                            status='historical_claim_requires_applicability_check'))

    for run in runs:
        run_id = run.name
        start = len(inventory)
        destination = output / 'candidates' / run_id
        for section in ['task', 'artifacts', 'rooflang']:
            for src in files_under(run / section):
                rel = src.relative_to(run)
                reason = None
                if src.is_symlink():
                    reason = 'symlink_not_followed'
                elif src.name == 'agent.env' or src.suffix in {'.pem', '.key'} or src.name in {'.env', 'auth.json'}:
                    reason = 'private_configuration'
                elif section == 'rooflang' and (rel.parts[1] in {'agents', 'results'} or (len(rel.parts) == 2 and src.suffix not in {'.py', '.sh', '.txt', '.toml', '.md'})):
                    # Preserve baseline result records separately; never copy nested run repositories.
                    if 'results' in rel.parts and src.name == 'raw_results.jsonl':
                        pass
                    else:
                        reason = 'nested_history_or_generated_result'
                elif src.name.startswith(('profile.json', 'trace.json')) or src.name in BULK:
                    reason = 'large_trace_detail_not_migrated'
                elif src.suffix in {'.png', '.jpg', '.svg', '.pdf', '.gz', '.zip', '.tar', '.pyc'}:
                    reason = 'binary_or_rendered_artifact_not_migrated'
                elif src.stat().st_size > 128 * 1024 * 1024:
                    reason = 'oversize_requires_manual_review'
                if reason:
                    inventory.append(dict(run=run_id, original=str(src.relative_to(ROOT)),
                                          bytes=src.lstat().st_size, status='EXCLUDED', reason=reason))
                    continue
                copy(src, destination / rel, run_id)

        # Explicit machine-readable hypotheses, feedback, transfer outcomes remain separate from prose cards.
        for name in ['hypothesis_ledger.jsonl', 'history_transfer_results.jsonl', 'feedback.jsonl']:
            src = destination / 'artifacts' / name
            if src.exists():
                for n, line in enumerate(src.read_text().splitlines(), 1):
                    if not line.strip():
                        continue
                    try:
                        record = json.loads(line)
                    except ValueError:
                        record = {'unparsed_line': line, 'status': 'INCOMPLETE_OR_INVALID_JSON'}
                    lessons.append(dict(id=f'{run_id}/{name}:{n}', kind='raw_history_event', run=run_id,
                                        evidence=str(src.relative_to(output)), line=n, record=record))
        summary = dict(run=run_id, original=str(run.relative_to(ROOT)), captured_at=stamp,
                       source='candidates/' + run_id + '/rooflang',
                       artifacts='candidates/' + run_id + '/artifacts',
                       resume_supported=False, deletion_approved=False)
        table = destination / 'artifacts/baseline_comparison.csv'
        if table.exists():
            target = output / 'comparisons' / run_id / table.name
            target.parent.mkdir(parents=True, exist_ok=True)
            os.link(table, target)
            rows = list(csv.DictReader(table.open()))
            eligible = [r for r in rows if r.get('paired_eligible', '').lower() == 'true'
                        and r.get('comparison_kind') == 'initial_to_candidate'
                        and r.get('tokens_per_s_gpu_overlapped_change_pct')]
            summary['eligible_initial_pairs'] = len(eligible)
            if eligible:
                best = max(eligible, key=lambda r: float(r['tokens_per_s_gpu_overlapped_change_pct']))
                summary['reported_peak_not_acceptance'] = {k: best.get(k) for k in
                    ['pair_id', 'context', 'batch', 'external_strategy', 'tokens_per_s_gpu_overlapped_change_pct', 'candidate_source_fingerprint', 'gain_classification']}
        entries = inventory[start:]
        summary['verified_files'] = sum(e['status'] == 'VERIFIED' for e in entries)
        summary['changed_files'] = sum(e['status'] == 'SOURCE_CHANGED' for e in entries)
        summary['excluded_bytes'] = sum(e['bytes'] for e in entries if e['status'] == 'EXCLUDED')
        summaries.append(summary)
        (destination / 'SUMMARY.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2))
        print(run_id, summary['verified_files'], 'verified;', summary['changed_files'], 'changed', flush=True)

    for name, rows in [('manifest.jsonl', inventory), ('lessons.jsonl', lessons)]:
        with (output / name).open('w') as f:
            for row in rows:
                f.write(json.dumps(row, ensure_ascii=False) + '\n')
    (output / 'runs.json').write_text(json.dumps(summaries, ensure_ascii=False, indent=2))
    report = dict(captured_at=stamp, runs=len(runs), entries=len(inventory), lessons=len(lessons),
                  verified=sum(e['status']=='VERIFIED' for e in inventory),
                  source_changed=[e['original'] for e in inventory if e['status']=='SOURCE_CHANGED'],
                  unique_preserved_bytes=sum(p.stat().st_size for p in objects.values()),
                  excluded_bytes=sum(e['bytes'] for e in inventory if e['status']=='EXCLUDED'),
                  originals_deleted=False, safe_to_delete_runs=False)
    (output / 'validation.json').write_text(json.dumps(report, indent=2))
    lines = ['# 自主优化历史索引', '', f'快照时间：{stamp}', '',
             '先独立探索，再按 OPTIMIZATION_SKELETON.md 验证历史；历史收益不代表当前收益。',
             'lessons.jsonl 保留经验卡及失败/待测事件，runs.json 给出各 run 摘要。',
             'manifest.jsonl 将原仓库路径映射到本快照；所有已迁移文件有 SHA256。',
             '容器 /workspace/artifacts/X 按所属 run 解析为 candidates/<run>/artifacts/X；',
             '/workspace/rooflang/X 解析为 candidates/<run>/rooflang/X。不得跨 run 猜路径。',
             'EXCLUDED 或无映射代表证据未迁移，不得用摘要冒充原始证据。',
             '本库用于经验迁移，不是原运行会话的完整恢复镜像；未经检查不得删除原 run。', '',
             '| Run | 已验证文件 | 源文件变化 | 摘要 |', '|---|---:|---:|---|']
    for s in summaries:
        lines.append(f"| {s['run']} | {s['verified_files']} | {s['changed_files']} | [SUMMARY](candidates/{s['run']}/SUMMARY.json) |")
    (output / 'INDEX.md').write_text('\n'.join(lines)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path, required=True, help='New snapshot directory; must not exist')
    build(p.parse_args().output.resolve())
