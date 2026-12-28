#!/usr/bin/env python3
"""Verify archived bytes and resolve raw-row references without reading old runs."""
import argparse
import csv
import hashlib
import json
from pathlib import Path


def verify(root):
    manifest = [json.loads(line) for line in (root / 'manifest.jsonl').read_text().splitlines()]
    mapping = {r['original']: root / r['preserved'] for r in manifest if r.get('preserved')}
    hashes, errors = {}, []
    for r in manifest:
        if not r.get('preserved'):
            continue
        p = root / r['preserved']
        if not p.is_file():
            errors.append({'path': r['preserved'], 'error': 'MISSING'})
            continue
        inode = (p.stat().st_dev, p.stat().st_ino)
        if inode not in hashes:
            hashes[inode] = hashlib.file_digest(p.open('rb'), 'sha256').hexdigest()
        if hashes[inode] != r['sha256']:
            errors.append({'path': r['preserved'], 'error': 'HASH_MISMATCH'})
    missing, checked = [], 0
    cache = {}
    for table in sorted((root / 'comparisons').glob('*/baseline_comparison.csv')):
        run = table.parent.name
        for row_no, r in enumerate(csv.DictReader(table.open()), 2):
            for side in ['baseline', 'candidate']:
                raw, line = r.get(side + '_raw_path'), r.get(side + '_raw_line')
                if not raw or not line:
                    continue
                if raw.startswith('/workspace/artifacts/'):
                    path = root / 'candidates' / run / 'artifacts' / raw.removeprefix('/workspace/artifacts/')
                elif raw.startswith('/workspace/rooflang/'):
                    path = root / 'candidates' / run / 'rooflang' / raw.removeprefix('/workspace/rooflang/')
                else:
                    path = mapping.get(raw)
                try:
                    if path is None:
                        raise ValueError('UNRESOLVED_PATH')
                    if path not in cache:
                        cache[path] = path.read_text().splitlines()
                    record = json.loads(cache[path][int(line) - 1])
                    for field in ['tokens_per_s_gpu_overlapped', 'tokens_per_s_user_overlapped', 'latency_ms']:
                        expected = r.get(side + '_' + field)
                        if expected and record.get(field) is not None and abs(float(expected)-record[field]) > 1e-7 * max(1, abs(record[field])):
                            raise ValueError('RAW_METRIC_MISMATCH:' + field)
                    checked += 1
                except (OSError, ValueError, IndexError) as exc:
                    missing.append({'run': run, 'csv_line': row_no, 'side': side,
                                    'raw_path': raw, 'raw_line': line, 'error': str(exc)})
    result = {'hash_errors': errors, 'unique_contents_verified': len(hashes),
              'raw_references_verified': checked, 'raw_reference_errors': len(missing),
              'source_runs_read': False, 'deletion_authorized': False,
              'scope': 'Checks copied bytes and explicit comparison raw-row metrics, not all prose dependencies or candidate numerical correctness.'}
    (root / 'reference_errors.json').write_text(json.dumps(missing, ensure_ascii=False, indent=2))
    (root / 'independent_validation.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))
    return bool(errors or missing)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--history', type=Path, default=Path(__file__).parent / 'history')
    raise SystemExit(verify(p.parse_args().history.resolve()))
