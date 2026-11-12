#!/usr/bin/env bash
set -euo pipefail

script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
if [[ -n "${TMP_DOCKER_CONFIG:-}" ]]; then
  export DOCKER_CONFIG="$TMP_DOCKER_CONFIG"
fi

bash agents/find_pareto_frontier/run-agent.sh \
  --agent codex \
  --agent-model 'gpt-6.1-sol' \
  --model kimi_k3 \
  --preset gb300 \
  --results "$script_dir/results/kimi_k3_gb300_8gpu_hybrid_v5_pareto" \
  --env-file "${RUNTIME_ENV:-$script_dir/agents/kimi_k3_hybrid_search/agent.env}" \
  --build

# bash agents/find_pareto_frontier/run-agent.sh \
#   --agent codex \
#   --agent-model gpt-5.6-sol \
#   --model kimi_k3 \
#   --preset gb300 \
#   --results results/kimi_k3_gb300_8gpu_decode \
#   --env-file agents/find_pareto_frontier/agent.env \
#   --resume-dir agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM