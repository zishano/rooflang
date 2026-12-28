"""Control independent, read-only optimization run monitors."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
ENGINE = Path(__file__).resolve().parent/'run_watch_20261109/monitor.py'
spec = importlib.util.spec_from_file_location('run_monitor', ENGINE)
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)

def main():
    p = argparse.ArgumentParser(description='Rooflang自主优化监控：start/status/stop/once；只读实验数据，不运行仿真。')
    p.add_argument('action', choices=['start','status','stop','once'], nargs='?', default='status')
    p.add_argument('--run-dir', type=Path, help='目标run目录；默认扫描其artifacts')
    p.add_argument('--baseline', type=Path, help='基线JSONL，或包含raw_results.jsonl的目录')
    p.add_argument('--output-dir', type=Path, help='独立监控输出目录；默认analysis/optimization_monitors/<run名>')
    p.add_argument('--artifacts-dir', type=Path, help='自定义结果扫描根目录')
    p.add_argument('--pid', type=int, help='目标进程PID；退出后监控自动结束。不填则持续监控至stop')
    p.add_argument('--interval', type=int, default=900, help='检查间隔秒数')
    p.add_argument('--top', type=int, default=20, help='报告展示的最高收益记录数')
    p.add_argument('--result-glob', action='append', help='扫描根目录下匹配规则，可重复；默认*.jsonl及**/raw_results.jsonl')
    p.add_argument('--baseline-glob', default='untouched_*.jsonl', help='优先基线复测文件，空字符串禁用')
    a = p.parse_args()
    if a.interval <= 0 or a.top <= 0 or (a.pid is not None and a.pid <= 0):
        p.error('interval/top/pid必须为正整数')
    if not a.output_dir and not a.run_dir:
        p.error('指定--run-dir，或用--output-dir定位已有监控')
    out = (a.output_dir or ROOT/'analysis/optimization_monitors'/a.run_dir.resolve().name).resolve()
    pid = None
    metadata = out/'monitor_process.json'
    if metadata.exists():
        try:
            record = json.loads(metadata.read_text())
            if engine.alive(record['pid'], record['identity']):
                pid = record['pid']
        except (ValueError, KeyError, OSError):
            pass
    if a.action == 'status':
        print(f'监控运行中，PID={pid}' if pid else '监控未运行')
        print(f'报告：{out/"LATEST.md"}')
        if (out/'LATEST.md').exists():
            print('\n'.join((out/'LATEST.md').read_text().splitlines()[:7]))
        return
    if a.action == 'stop':
        if pid:
            os.kill(pid, signal.SIGTERM)
            print(f'已请求停止监控{pid}，未停止被监控程序。')
        else:
            print('监控未运行，无需停止。')
        return
    if pid:
        p.error(f'该输出目录已有监控PID={pid}，不要重复启动')
    if not a.run_dir or not a.baseline:
        p.error('start/once需要--run-dir和--baseline，避免误用旧基线')
    command = [sys.executable, str(ENGINE), '--run-dir', str(a.run_dir.resolve()),
               '--baseline', str(a.baseline.resolve()), '--output-dir', str(out),
               '--interval', str(a.interval), '--top', str(a.top), '--baseline-glob', a.baseline_glob]
    if a.pid:
        command += ['--pid', str(a.pid)]
    if a.artifacts_dir:
        command += ['--artifacts-dir', str(a.artifacts_dir.resolve())]
    for pattern in a.result_glob or []:
        command += ['--result-glob', pattern]
    if a.action == 'once':
        sys.exit(subprocess.call(command+['--once']))
    out.mkdir(parents=True, exist_ok=True)
    with (out/'monitor.log').open('ab', buffering=0) as log:
        process = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                                   start_new_session=True)
    # Wait for successful engine initialization, not just process creation.
    for _ in range(30):
        if process.poll() is not None:
            p.error(f'启动失败，查看{out/"monitor.log"}')
        if metadata.exists():
            try:
                if json.loads(metadata.read_text()).get('pid') == process.pid:
                    break
            except ValueError:
                pass
        time.sleep(.1)
    else:
        p.error(f'尚未确认初始化，请查看{out/"monitor.log"}，不要重复启动')
    print(f'已启动监控PID={process.pid}；间隔{a.interval}秒；报告：{out/"LATEST.md"}')

if __name__ == '__main__':
    main()
