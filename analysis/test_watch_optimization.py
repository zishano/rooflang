"""Small synthetic-data checks; no Rooflang simulation or real Agent control."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest

CLI = Path(__file__).with_name('watch_optimization.py')

class MonitorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.run = self.root/'run-new'
        self.art = self.run/'artifacts'
        self.art.mkdir(parents=True)
        self.out = self.root/'report'
        self.base = self.root/'base.jsonl'
        self.record = dict(workload='decode-8k', hardware='gb300', n_gpus=8, batch_size=1,
                           cp=1, dp=1, ep=8, pp_partition=[93], parallel_family='hybrid', attn_tp=8,
                           dcp=1, seq_prefill=8192, stage='decode', evaluation_version='test',
                           routing='balanced', cache_scope='snapshot', status='ok',
                           memory_feasible_overlapped=True, contract={'status':'PASS'},
                           tokens_per_s_gpu_overlapped=10, latency_ms=5, case_id='synthetic')
        self.base.write_text(json.dumps(self.record)+'\n')
        self.candidate = dict(self.record, tokens_per_s_gpu_overlapped=15, latency_ms=4)
        (self.art/'candidate.jsonl').write_text(json.dumps(self.candidate)+'\n')

    def tearDown(self):
        self.call('stop')
        self.temp.cleanup()

    def call(self, action, *extra):
        command = [sys.executable, str(CLI), action, '--output-dir', str(self.out)]
        if action in ('once','start'):
            command += ['--run-dir', str(self.run), '--baseline', str(self.base)]
        return subprocess.run(command+list(extra), capture_output=True, text=True, timeout=15)

    def test_pairing_and_partial_line(self):
        with (self.art/'candidate.jsonl').open('a') as f:
            f.write('{incomplete')
        result = self.call('once')
        self.assertEqual(result.returncode, 0, result.stderr)
        snapshot = json.loads((self.out/'latest.json').read_text())
        row = snapshot['observations'][0]
        self.assertAlmostEqual(row['throughput_gain_pct'], 50)
        self.assertAlmostEqual(row['original_reduction_pct'], 20)
        self.assertEqual(snapshot['run'], str(self.run))
        self.assertIsNone(snapshot['launcher_running'])

    def test_ambiguous_baseline_not_selected(self):
        with self.base.open('a') as f:
            f.write(json.dumps(dict(self.record, tokens_per_s_gpu_overlapped=9))+'\n')
        self.assertEqual(self.call('once').returncode, 0)
        snapshot = json.loads((self.out/'latest.json').read_text())
        self.assertEqual(snapshot['observations'], [])
        self.assertEqual(snapshot['skipped']['ambiguous_baseline'], 1)

    def test_nested_glob_and_output_isolation(self):
        nested = self.art/'evaluations'/'trial'
        nested.mkdir(parents=True)
        (nested/'records.jsonl').write_text(json.dumps(self.candidate)+'\n')
        result = self.call('once','--result-glob','**/records.jsonl')
        self.assertEqual(result.returncode, 0, result.stderr)
        snapshot = json.loads((self.out/'latest.json').read_text())
        self.assertEqual(snapshot['observations'][0]['file'], 'evaluations/trial/records.jsonl')
        self.assertNotEqual(self.call('once').returncode, 0)  # Different config cannot mix reports.

    def test_start_duplicate_and_stop(self):
        result = self.call('start','--interval','1')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('运行中', self.call('status').stdout)
        self.assertNotEqual(self.call('start').returncode, 0)
        self.assertEqual(self.call('stop').returncode, 0)
        for _ in range(20):
            if '未运行' in self.call('status').stdout:
                break
            time.sleep(.1)
        self.assertIn('未运行', self.call('status').stdout)

if __name__ == '__main__':
    unittest.main()
