#!/usr/bin/env bash
set -u
cd /mnt/nvme1n1/data/lmk/PROJECT/TEST2/rooflang
if [ -d 'plan/方案A_分阶段执行/artifacts/04/runs/full-hybrid-b1-l8192-c1' ]; then
  echo 'Refusing duplicate run full-hybrid-b1-l8192-c1'
  exit 1
fi
if [ -d 'plan/方案A_分阶段执行/artifacts/04/runs/full-hybrid-b1-l8192-c8' ]; then
  echo 'Refusing duplicate run full-hybrid-b1-l8192-c8'
  exit 1
fi
if [ -d 'plan/方案A_分阶段执行/artifacts/04/runs/full-hybrid-b1-l131072-c1' ]; then
  echo 'Refusing duplicate run full-hybrid-b1-l131072-c1'
  exit 1
fi
if [ -d 'plan/方案A_分阶段执行/artifacts/04/runs/full-hybrid-b1-l131072-c8' ]; then
  echo 'Refusing duplicate run full-hybrid-b1-l131072-c8'
  exit 1
fi
if [ -d 'plan/方案A_分阶段执行/artifacts/04/runs/full-hybrid-b8-l131072-c1' ]; then
  echo 'Refusing duplicate run full-hybrid-b8-l131072-c1'
  exit 1
fi
if [ -d 'plan/方案A_分阶段执行/artifacts/04/runs/full-hybrid-b8-l131072-c8' ]; then
  echo 'Refusing duplicate run full-hybrid-b8-l131072-c8'
  exit 1
fi
if [ -d 'plan/方案A_分阶段执行/artifacts/04/runs/full-dpa-b8-l131072-c1' ]; then
  echo 'Refusing duplicate run full-dpa-b8-l131072-c1'
  exit 1
fi
env PYTHONPATH=.. timeout 900 /mnt/nvme1n1/data/lmk/PROJECT/rooflang/.venv/bin/python -m rooflang.programs.experiments.kimi_k3_hybrid --mode hybrid --batch 1 --context 8192 --dcp 1 --run-id full-hybrid-b1-l8192-c1 > 'plan/方案A_分阶段执行/artifacts/04/full-hybrid-b1-l8192-c1.log' 2>&1
case_exit=$?
printf '%s exit=%s\n' 'full-hybrid-b1-l8192-c1' "$case_exit"
if [ "$case_exit" -ne 0 ]; then exit "$case_exit"; fi
env PYTHONPATH=.. timeout 900 /mnt/nvme1n1/data/lmk/PROJECT/rooflang/.venv/bin/python -m rooflang.programs.experiments.kimi_k3_hybrid --mode hybrid --batch 1 --context 8192 --dcp 8 --run-id full-hybrid-b1-l8192-c8 > 'plan/方案A_分阶段执行/artifacts/04/full-hybrid-b1-l8192-c8.log' 2>&1
case_exit=$?
printf '%s exit=%s\n' 'full-hybrid-b1-l8192-c8' "$case_exit"
if [ "$case_exit" -ne 0 ]; then exit "$case_exit"; fi
env PYTHONPATH=.. timeout 900 /mnt/nvme1n1/data/lmk/PROJECT/rooflang/.venv/bin/python -m rooflang.programs.experiments.kimi_k3_hybrid --mode hybrid --batch 1 --context 131072 --dcp 1 --run-id full-hybrid-b1-l131072-c1 > 'plan/方案A_分阶段执行/artifacts/04/full-hybrid-b1-l131072-c1.log' 2>&1
case_exit=$?
printf '%s exit=%s\n' 'full-hybrid-b1-l131072-c1' "$case_exit"
if [ "$case_exit" -ne 0 ]; then exit "$case_exit"; fi
env PYTHONPATH=.. timeout 900 /mnt/nvme1n1/data/lmk/PROJECT/rooflang/.venv/bin/python -m rooflang.programs.experiments.kimi_k3_hybrid --mode hybrid --batch 1 --context 131072 --dcp 8 --run-id full-hybrid-b1-l131072-c8 > 'plan/方案A_分阶段执行/artifacts/04/full-hybrid-b1-l131072-c8.log' 2>&1
case_exit=$?
printf '%s exit=%s\n' 'full-hybrid-b1-l131072-c8' "$case_exit"
if [ "$case_exit" -ne 0 ]; then exit "$case_exit"; fi
env PYTHONPATH=.. timeout 900 /mnt/nvme1n1/data/lmk/PROJECT/rooflang/.venv/bin/python -m rooflang.programs.experiments.kimi_k3_hybrid --mode hybrid --batch 8 --context 131072 --dcp 1 --run-id full-hybrid-b8-l131072-c1 > 'plan/方案A_分阶段执行/artifacts/04/full-hybrid-b8-l131072-c1.log' 2>&1
case_exit=$?
printf '%s exit=%s\n' 'full-hybrid-b8-l131072-c1' "$case_exit"
if [ "$case_exit" -ne 0 ]; then exit "$case_exit"; fi
env PYTHONPATH=.. timeout 900 /mnt/nvme1n1/data/lmk/PROJECT/rooflang/.venv/bin/python -m rooflang.programs.experiments.kimi_k3_hybrid --mode hybrid --batch 8 --context 131072 --dcp 8 --run-id full-hybrid-b8-l131072-c8 > 'plan/方案A_分阶段执行/artifacts/04/full-hybrid-b8-l131072-c8.log' 2>&1
case_exit=$?
printf '%s exit=%s\n' 'full-hybrid-b8-l131072-c8' "$case_exit"
if [ "$case_exit" -ne 0 ]; then exit "$case_exit"; fi
env PYTHONPATH=.. timeout 900 /mnt/nvme1n1/data/lmk/PROJECT/rooflang/.venv/bin/python -m rooflang.programs.experiments.kimi_k3_hybrid --mode dpa --batch 8 --context 131072 --dcp 1 --run-id full-dpa-b8-l131072-c1 > 'plan/方案A_分阶段执行/artifacts/04/full-dpa-b8-l131072-c1.log' 2>&1
case_exit=$?
printf '%s exit=%s\n' 'full-dpa-b8-l131072-c1' "$case_exit"
if [ "$case_exit" -ne 0 ]; then exit "$case_exit"; fi
