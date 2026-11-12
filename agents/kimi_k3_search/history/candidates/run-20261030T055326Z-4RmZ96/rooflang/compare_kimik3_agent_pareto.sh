#!/usr/bin/env bash
set -euo pipefail

script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
python_bin=${ROOFLANG_PYTHON:-/mnt/nvme1n1/data/lmk/PROJECT/rooflang/.venv/bin/python}

if [[ ! -x "$python_bin" ]]; then
    echo "Python environment not found: $python_bin" >&2
    echo "Set ROOFLANG_PYTHON to a Python executable with matplotlib installed." >&2
    exit 127
fi

export MPLBACKEND=Agg
exec "$python_bin" "$script_dir/analysis/compare_kimik3_agent_pareto.py" "$@"
