"""Check effective container permissions without changing source bytes."""

import errno
import hashlib
import json
import os
from pathlib import Path
import tempfile


def main():
    root = Path('/workspace/rooflang')
    artifacts = Path('/workspace/artifacts')
    model = os.environ['ROOFLANG_MODEL']
    package = root / 'programs/models' / model
    modules = ['optimization']
    directories = [root / 'programs/experiments']
    if model == 'kimi_k3':
        modules += ['hybrid', 'dcp', 'mla_parallel', 'kda_tp']
        directories += [package / 'hybrid_optimizations']
    report = {'status': 'PASS', 'root_readonly_is_expected': True,
              'writable_files': [], 'writable_directories': [],
              'protected_files': [], 'errors': []}
    report['history_sources'] = []
    for relative in (
        'agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM',
        'agents/kimi_k3_search/runs/run-20261030T090845Z-avVYhr',
        'agents/kimi_k3_search/runs/run-20261103T020810Z-YRJhu3',
    ):
        history = root / relative
        available = (history / 'artifacts').is_dir() and (history / 'rooflang/programs').is_dir()
        report['history_sources'].append({'path': str(history), 'available': available})
    report['analysis_tools'] = {
        name: hashlib.sha256((root / 'analysis' / name).read_bytes()).hexdigest()
        for name in ('dense_feedback.py', 'dense_feedback_tables.py')
    }
    writable_files = [package / (module + '.py') for module in modules]
    if model == 'kimi_k3':
        writable_files.append(root / 'agents/kimi_k3_search/OPTIMIZATION_SKELETON.md')
    for path in writable_files:
        try:
            before = hashlib.sha256(path.read_bytes()).hexdigest()
            # Opening with write access tests the actual mount, unlike inspecting
            # only the read-only ancestor in mount output or Unix mode bits.
            with path.open('r+b'):
                pass
            assert hashlib.sha256(path.read_bytes()).hexdigest() == before
            report['writable_files'].append({'path': str(path), 'sha256': before})
        except (OSError, AssertionError) as exc:
            report['errors'].append(f'{path}: {exc}')
    for directory in directories:
        try:
            # Validate create/write/rename/delete, as used by generated helpers
            # and editors. TemporaryDirectory removes all probe files.
            with tempfile.TemporaryDirectory(prefix='.mount-probe-', dir=directory) as tmp:
                source = Path(tmp) / 'source'
                source.write_bytes(b'mount probe\n')
                target = Path(tmp) / 'target'
                source.replace(target)
                assert target.read_bytes() == b'mount probe\n'
            report['writable_directories'].append(str(directory))
        except (OSError, AssertionError) as exc:
            report['errors'].append(f'{directory}: {exc}')
    protected = [package / 'model.py', package / 'config.py',
                 root / 'runtime/simulator.py', root / 'language/tensor.py',
                 root / 'requirements.txt']
    if model == 'kimi_k3':
        protected.append(package / 'hybrid_contract.py')
    for path in protected:
        if not path.exists():
            continue
        try:
            with path.open('r+b'):
                pass
        except OSError as exc:
            if exc.errno in (errno.EROFS, errno.EACCES, errno.EPERM):
                report['protected_files'].append(str(path))
            else:
                report['errors'].append(f'{path}: {exc}')
        else:
            report['errors'].append(f'protected file is writable: {path}')
    if report['errors']:
        report['status'] = 'FAIL'
    output = artifacts / 'launcher_mount_check.json'
    output.write_text(json.dumps(report, indent=2) + '\n')
    print(f"[mount-check] {report['status']}: {output}", flush=True)
    for item in report['writable_files']:
        print(f"[mount-check] writable: {item['path']}", flush=True)
    for error in report['errors']:
        print(f'[mount-check] ERROR: {error}', flush=True)
    return 0 if report['status'] == 'PASS' else 2


if __name__ == '__main__':
    raise SystemExit(main())
