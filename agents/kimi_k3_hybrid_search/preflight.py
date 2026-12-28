"""Verify the 04B baseline and constrain changes across a retained search run."""
import argparse
import hashlib
import json
from pathlib import Path


def manifest(root):
    paths = []
    for directory in ('language', 'runtime', 'programs/presets',
                      'programs/models/kimi_k3', 'programs/experiments'):
        paths.extend((root / directory).rglob('*.py'))
    hashes = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in sorted(paths)}
    return {'source_hashes': hashes,
            'source_fingerprint': hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest()}


def editable(path):
    """Stage05 code-edit boundary. Keep model semantics/contracts frozen."""
    if path.startswith('programs/experiments/'):
        return True
    exact = {
        'programs/models/kimi_k3/optimization.py',
        'programs/models/kimi_k3/hybrid.py',
        'programs/models/kimi_k3/dcp.py',
        'programs/models/kimi_k3/mla_parallel.py',
        'programs/models/kimi_k3/kda_tp.py',
    }
    return path in exact or path.startswith('programs/models/kimi_k3/hybrid_optimizations/')


def fingerprint(hashes):
    return hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--verify', type=Path)
    args = parser.parse_args()
    current = manifest(args.root)
    handoff = json.loads((args.root/'plan/方案A_分阶段执行/artifacts/04B/handoff.json').read_text())
    if handoff['status'] != 'PASS' or not handoff['next_stage_allowed']:
        parser.error('04B has not admitted stage05')
    if args.verify:
        baseline = json.loads(args.verify.read_text())
        if (baseline.get('source_fingerprint') != handoff['source_fingerprint']
                or fingerprint(baseline.get('source_hashes', {})) != handoff['source_fingerprint']):
            parser.error('retained baseline is not the reviewed 04B source')
        expected = baseline['source_hashes']
        actual = current['source_hashes']
        paths = set(expected) | set(actual)
        forbidden = [p for p in sorted(paths)
                     if expected.get(p) != actual.get(p) and not editable(p)]
        if forbidden:
            parser.error('source changed outside Stage05 allowlist: ' + ', '.join(forbidden[:8]))
        changed = [p for p in sorted(paths) if expected.get(p) != actual.get(p)]
        print(f'PASS: 04B baseline retained; {len(changed)} allowlisted source path(s) changed')
        for path in changed:
            print('  changed:', path)
    elif current['source_fingerprint'] != handoff['source_fingerprint']:
        parser.error('initial source differs from reviewed 04B; revalidate before Stage05')
    if args.output:
        args.output.write_text(json.dumps(current, indent=2, sort_keys=True)+'\n')
    if not args.verify:
        print('PASS: frozen 04B source '+current['source_fingerprint'])


if __name__ == '__main__':
    main()
