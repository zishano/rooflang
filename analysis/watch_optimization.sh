#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(cd -- "$SCRIPT_DIR/.." && pwd)"

# ===== 常用配置：监控新实验时修改这里 =====
RUN_DIR="$REPO_DIR/agents/find_pareto_frontier/runs/run-20261109T054624Z-CTfPMi"
AGENT_PID="4086445"                # 可选：填当前Agent进程PID，退出后自动停止；留空需手动stop
# =========================================

BASELINE="$REPO_DIR/results/kimi_k3_gb300_8gpu_hybrid_v5_pareto"
REPORT_DIR="$REPO_DIR/analysis/optimization_monitors/$(basename -- "$RUN_DIR")"
INTERVAL=900                 # 检查间隔，单位秒；900=15分钟
TOP=20                      # 报告展示的最高收益记录数量
# 命令行参数放在最后，可覆盖上面的默认配置。
# 如果命令行更换--run-dir，也请指定--output-dir，避免沿用原报告目录。
defaults=(--run-dir "$RUN_DIR" --baseline "$BASELINE"
          --output-dir "$REPORT_DIR" --interval "$INTERVAL" --top "$TOP")
if [[ -n "$AGENT_PID" ]]; then
    defaults+=(--pid "$AGENT_PID")
fi
exec "${PYTHON:-python3}" "$SCRIPT_DIR/watch_optimization.py" "${defaults[@]}" "$@"
