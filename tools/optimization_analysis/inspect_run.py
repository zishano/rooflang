"""Inventory existing evidence only; never import/run the simulator or edit a run."""
import argparse
import csv
import json
from pathlib import Path
from collections import Counter


def inspect(run):
    artifacts = run / 'artifacts'
    names = ['delivery_freeze.json', 'handoff.json', 'initial_source_manifest.json',
             'initial_baseline_compatibility.json', 'candidate_catalog.json',
             'batch_dispatch_policy.json', 'matched_case_comparison.csv',
             'hypothesis_ledger.jsonl', 'feedback.jsonl', 'history_transfer_results.jsonl',
             'protected_source_verification.json', 'sharding_algebra_validation.json',
             'weight_kv_state_placement_audit.json', 'analysis_index.json']
    result = {'run_dir': str(run), 'mode': 'read_only_inventory_no_simulation',
              'evidence': {n: {'path': str(artifacts / n), 'exists': (artifacts / n).exists()}
                           for n in names},
              'source_locations': {n: (artifacts / n).exists()
                                   for n in ['initial_source', 'candidates']},
              'reports': sorted(str(p) for p in run.glob('performance_report*/REPORT.md')),
              'warnings': ['Inventory is not semantic validation or a performance audit.']}
    freeze = artifacts / 'delivery_freeze.json'
    if freeze.exists():
        try:
            result['delivery_freeze'] = json.loads(freeze.read_text())
        except (ValueError, OSError) as e:
            result['warnings'].append(f'Cannot read freeze: {e}')
    table = artifacts / 'matched_case_comparison.csv'
    counts = Counter()
    selected = []
    fields = ['pair_id', 'comparison_kind', 'context', 'batch', 'external_strategy',
              'baseline_status', 'candidate_status', 'baseline_raw', 'baseline_line',
              'candidate_raw', 'candidate_line', 'baseline_source_hash', 'candidate_source_hash',
              'branch_id', 'policy_hash', 'actual_passes',
              'baseline_tokens_per_s_gpu_overlapped', 'candidate_tokens_per_s_gpu_overlapped',
              'baseline_latency_ms', 'candidate_latency_ms', 'baseline_state_ready_ms',
              'candidate_state_ready_ms', 'baseline_peak_hbm_gb_overlapped',
              'candidate_peak_hbm_gb_overlapped', 'gain_classification']
    if table.exists():
        with table.open(newline='') as stream:
            reader = csv.DictReader(stream)
            result['comparison_columns'] = reader.fieldnames
            for row in reader:
                counts[(row.get('context', ''), row.get('baseline_status', ''),
                        row.get('candidate_status', ''))] += 1
                if row.get('batch') in {'1', '8', '16'} and row.get('context') in {'decode-8k', '8192'}:
                    selected.append({k: row.get(k, '') for k in fields})
    result['comparison_status_counts'] = [dict(context=k[0], baseline=k[1], candidate=k[2], rows=v)
                                          for k, v in sorted(counts.items())]
    result['sample_rows'] = selected
    if not table.exists():
        result['warnings'].append('No matched CSV; inspect JSON/raw evaluations before comparison.')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-dir', type=Path, required=True)
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    run = args.run_dir.resolve()
    out = args.output_dir.resolve()
    if not run.is_dir():
        parser.error('run directory does not exist')
    if out == run or run in out.parents:
        parser.error('use an output directory outside the source run')
    if out.exists():
        parser.error('output directory exists; choose a new directory')
    result = inspect(run)
    out.mkdir(parents=True)
    (out / 'inventory.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    with (out / 'sample_pairs.csv').open('w', newline='') as stream:
        if result['sample_rows']:
            writer = csv.DictWriter(stream, fieldnames=result['sample_rows'][0])
            writer.writeheader()
            writer.writerows(result['sample_rows'])
    missing = [name for name, value in result['evidence'].items() if not value['exists']]
    (out / 'PREFLIGHT.md').write_text(
        '# 新 run 证据检查\n\n'
        f'- 来源：`{run}`\n- 本次只读取文件，没有重放仿真。\n'
        f'- 匹配表行数：{sum(x["rows"] for x in result["comparison_status_counts"])}；不是唯一有效用例数。\n'
        f'- 缺失项：{", ".join(missing) or "清单文件均存在"}\n\n'
        '下一步按工具包 AGENTS.md 核验冻结版本、完整源码/补丁、raw 行、配置及评价口径。'
        'sample_pairs.csv 仅筛选 decode-8k 的 B1/B8/B16，包含不同策略及无效行，不能直接求最高收益。'
        'inventory.json 的 freeze 仅复制声明，并未独立验证其中哈希。\n')
    print(out)


if __name__ == '__main__':
    main()
