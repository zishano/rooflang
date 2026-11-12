#!/usr/bin/env bash
# Fixed GB300x8, PP1/EP8/ADP1/ATP8; compare DCP1 and DCP8 across batches.
set -euo pipefail
script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd -- "$script_dir"
export PYTHONPATH="$(dirname -- "$script_dir")${PYTHONPATH:+:$PYTHONPATH}"
export MPLCONFIGDIR="${MPLCONFIGDIR:-$script_dir/.cache/matplotlib}"
export MPLBACKEND=Agg
python_bin="${ROOFLANG_PYTHON:-$script_dir/.venv/bin/python}"
if [[ ! -x "$python_bin" && -z "${ROOFLANG_PYTHON:-}" ]]; then
  python_bin="/mnt/nvme1n1/data/lmk/PROJECT/rooflang/.venv/bin/python"
fi
if [[ ! -x "$python_bin" ]]; then
  echo 'Set ROOFLANG_PYTHON to a Python executable with project requirements installed.' >&2
  exit 127
fi
exec "$python_bin" analysis/kimi_k3_tp_dcp_curves.py "$@"
