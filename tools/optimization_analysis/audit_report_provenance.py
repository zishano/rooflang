"""Verify report inputs belong to the requested run; never import H38 results."""
import argparse, collections, hashlib, json
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--run-dir', type=Path, required=True)
    ap.add_argument('--output-dir', type=Path, required=True)
    args = ap.parse_args()
    run, out = args.run_dir.resolve(), args.output_dir.resolve()
    freeze = json.loads((run / 'artifacts/delivery_freeze.json').read_text())
    rows, needed = [], collections.defaultdict(list)
    original = json.loads((out / 'validation.json').read_text())
    for x in original['raw_checks']:
        needed[Path(x['path'])].append((x['line'], out / f'evidence/{x["side"]}_B{x["batch"]}.json', 'current_run_baseline_or_final'))
    local = json.loads((out / 'optimization_details/validation.json').read_text())
    for x in local['local_raw_checks']:
        batch = x['case'].split(':b')[1].split(':')[0]
        for side in ['parent', 'candidate']:
            needed[Path(x[side+'_path'])].append((x[side+'_line'], out / f'optimization_details/evidence/{x["experiment"]}_B{batch}_{side}.json', 'same_run_historical_screen_not_final_ablation'))
    for path, items in needed.items():
        assert path.resolve().is_relative_to(run), path
        wanted = {n for n, _, _ in items}
        found = {}
        with path.open() as stream:
            for n, line in enumerate(stream, 1):
                if n in wanted:
                    found[n] = json.loads(line)
                if n >= max(wanted):
                    break
        for n, copy, kind in items:
            assert found[n] == json.loads(copy.read_text()), copy
            rows.append(dict(kind=kind, source=str(path), line=n, copy=str(copy.relative_to(out)), status='PASS'))
    for copy in (out / 'profiles').glob('*.json'):
        source = run / 'artifacts/analysis' / freeze['source_fingerprint'] / copy.name
        assert source.read_bytes() == copy.read_bytes(), copy
        rows.append(dict(kind='current_final_profile', source=str(source), copy=str(copy.relative_to(out)), status='PASS'))
    for version in ['initial', 'final']:
        root = Path('/tmp/k3_h73_timeline_20261111') / version / 'rooflang'
        hashes = json.loads((out / f'timeline_replay/{version}_source_hashes.json').read_text())
        for name, expected in hashes.items():
            assert hashlib.sha256((root/name).read_bytes()).hexdigest() == expected, name
        for batch in [1, 8, 16]:
            copy = out / f'timeline_replay/data/{version}_B{batch}/summary.json'
            d = json.loads(copy.read_text())
            if version == 'final':
                assert d['source_fingerprint'] == freeze['source_fingerprint']
            rows.append(dict(kind='fresh_replay_of_requested_run', source=str(root), copy=str(copy.relative_to(out)), status='PASS', version=version, batch=batch, source_fingerprint=d['source_fingerprint']))
    report = dict(status='PASS', run_dir=str(run), final_fingerprint=freeze['source_fingerprint'], checks=rows,
                  reused_from_H38='collector and plotting code only; no H38 result data',
                  initial_note='Restored current-run initial model/protected files, retaining final helper modules. Full fingerprint differs; per-file hashes and replay metrics are verified.',
                  limitation='Historical screens inside this run are not final-H73 leave-one-out ablations. No standalone causal gain is inferred for untested final-pass removals.')
    (out / 'data_provenance.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print('PASS', len(rows), 'provenance records; final fingerprint', freeze['source_fingerprint'])


if __name__ == '__main__':
    main()
