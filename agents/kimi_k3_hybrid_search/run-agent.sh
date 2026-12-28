#!/usr/bin/env bash
# Copyright (c) 2026 Ziyue Yang
# Licensed under the MIT License.

set -euo pipefail

script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
default_rooflang_dir=$(cd -- "$script_dir/../.." && pwd)

agent=${ROOFLANG_AGENT:-codex}
agent_model=${ROOFLANG_AGENT_MODEL:-}
rooflang_dir=${ROOFLANG_ROOT:-$default_rooflang_dir}
model=${ROOFLANG_MODEL:-kimi_k3}
preset=${ROOFLANG_PRESET:-gb300}
results_path=${ROOFLANG_RESULTS:-}
image=${ROOFLANG_AGENT_IMAGE:-rooflang-kimi-hybrid-search:latest}
env_file=${ROOFLANG_AGENT_ENV_FILE:-}
runs_root=${ROOFLANG_RUNS_ROOT:-$script_dir/runs}
resume_dir=${ROOFLANG_RESUME_DIR:-}
build_image=false
prepare_only=false

usage() {
    cat <<'EOF'
Usage:
  run-agent.sh --agent codex --model kimi_k3 --preset gb300 \
      --results PATH [options]

Required:
  --agent NAME          Coding-agent frontend (default: codex only).
  --model NAME          Frozen model (default: kimi_k3 only).
  --preset NAME         Frozen hardware (default: gb300 only).
  --results PATH        Complete prior search result file or directory.

Options:
  --rooflang PATH       Input Rooflang root (default: two levels above script).
  --runs-root PATH      Parent for isolated retained runs (default: ./runs).
  --resume-dir PATH     Continue an existing retained run in place.
  --agent-model NAME    Optional model override passed to the coding-agent CLI.
  --image NAME          Docker image tag (default: rooflang-kimi-hybrid-search:latest).
  --env-file PATH       Explicit Docker env file for credentials/provider config.
  --prepare-only        Prepare and verify snapshot; do not start Docker/Agent.
  --build               Rebuild the Docker image before running.
  -h, --help            Show this help.

The corresponding ROOFLANG_* environment variables may be used instead of
flags. Command-line flags take precedence. Host CLI configuration and proxy
variables are not inherited; place every required value explicitly in the env
file. Every invocation creates and retains a private Rooflang copy and trace.
EOF
}

die() {
    echo "error: $*" >&2
    exit 2
}

while (($#)); do
    case "$1" in
        --agent)
            (($# >= 2)) || die "--agent requires a value"
            agent=$2
            shift 2
            ;;
        --agent-model)
            (($# >= 2)) || die "--agent-model requires a value"
            agent_model=$2
            shift 2
            ;;
        --rooflang)
            (($# >= 2)) || die "--rooflang requires a value"
            rooflang_dir=$2
            shift 2
            ;;
        --runs-root)
            (($# >= 2)) || die "--runs-root requires a value"
            runs_root=$2
            shift 2
            ;;
        --resume-dir)
            (($# >= 2)) || die "--resume-dir requires a value"
            resume_dir=$2
            shift 2
            ;;
        --model)
            (($# >= 2)) || die "--model requires a value"
            model=$2
            shift 2
            ;;
        --preset)
            (($# >= 2)) || die "--preset requires a value"
            preset=$2
            shift 2
            ;;
        --results)
            (($# >= 2)) || die "--results requires a value"
            results_path=$2
            shift 2
            ;;
        --image)
            (($# >= 2)) || die "--image requires a value"
            image=$2
            shift 2
            ;;
        --env-file)
            (($# >= 2)) || die "--env-file requires a value"
            env_file=$2
            shift 2
            ;;
        --prepare-only)
            prepare_only=true
            shift
            ;;
        --build)
            build_image=true
            shift
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        *)
            die "unknown argument: $1"
            ;;
    esac
done

if [[ "$prepare_only" == false ]]; then
    command -v docker >/dev/null 2>&1 || die "docker is not installed"
fi
command -v rsync >/dev/null 2>&1 || die "rsync is not installed"

[[ "$agent" == codex ]] || die "only codex is supported"
[[ "$model" == kimi_k3 && "$preset" == gb300 ]] || die "frozen scope is kimi_k3/gb300"
python3 "$script_dir/preflight.py" --root "$rooflang_dir"
[[ -d "$rooflang_dir" ]] || die "Rooflang directory does not exist: $rooflang_dir"
[[ -e "$results_path" ]] || die "results path does not exist: $results_path"

rooflang_dir=$(realpath -e -- "$rooflang_dir")
if [[ -d "$results_path" ]]; then
    results_path=$(realpath -e -- "$results_path")
    [[ -f "$results_path/raw_results.jsonl" ]] \
        || die "results directory has no raw_results.jsonl: $results_path"
    results_target=/workspace/results
else
    results_path=$(realpath -e -- "$results_path")
    [[ "$results_path" == *.jsonl ]] \
        || die "a results file must be JSONL (expected a .jsonl suffix)"
    results_target=/workspace/results/raw_results.jsonl
fi

target_rel=programs/models/$model/optimization.py
hybrid_model_rel=programs/models/$model
experiments_rel=programs/experiments
target_file=$rooflang_dir/$target_rel
hybrid_model_dir=$rooflang_dir/$hybrid_model_rel
experiments_dir=$rooflang_dir/$experiments_rel
preset_file=$rooflang_dir/programs/presets/$preset.py
searcher_file=$experiments_dir/find_pareto_frontier.py

[[ -f "$target_file" ]] || die "model optimization file does not exist: $target_file"
[[ -d "$experiments_dir" ]] || die "experiment directory does not exist: $experiments_dir"
[[ -f "$preset_file" ]] || die "preset module does not exist: $preset_file"
[[ -f "$searcher_file" ]] || die "find_pareto_frontier.py does not exist: $searcher_file"
[[ -f "$rooflang_dir/requirements.txt" ]] \
    || die "Rooflang requirements.txt does not exist: $rooflang_dir/requirements.txt"

if [[ -n "$env_file" ]]; then
    [[ -f "$env_file" ]] || die "env file does not exist: $env_file"
    env_parent=$(cd -- "$(dirname -- "$env_file")" && pwd)
    env_file=$env_parent/$(basename -- "$env_file")
fi

build_agent_image() (
    build_context=$(mktemp -d /tmp/rooflang-agent-build.XXXXXX)
    trap 'rm -rf -- "$build_context"' EXIT
    cp -- "$script_dir/Dockerfile" "$build_context/Dockerfile"
    cp -- "$script_dir/entrypoint.sh" "$build_context/entrypoint.sh"
    cp -- "$rooflang_dir/requirements.txt" "$build_context/requirements.txt"
    docker build \
        --file "$build_context/Dockerfile" \
        --tag "$image" \
        "$build_context"
)


mkdir -p -- "$runs_root"
runs_root=$(realpath -e -- "$runs_root")
default_runs_root=$(realpath -m -- "$script_dir/runs")

rsync_args=(
    -a
    --exclude /agents/*/runs/
    --exclude /results/
    --exclude .venv/
    --exclude __pycache__/
    --exclude .cache/
    --exclude agent.env
    --exclude AGENTS.md
    --exclude AGENTS.override.md
    --exclude CLAUDE.md
    --exclude .agents/
    --exclude .claude/
    --exclude .codex/
    --exclude .git/
    --exclude .mcp.json
)
if [[ -n "$env_file" && "$env_file" == "$rooflang_dir/"* ]]; then
    rsync_args+=(--exclude "/${env_file#"$rooflang_dir/"}")
fi
if [[ "$runs_root" == "$rooflang_dir" ]]; then
    die "--runs-root may not be the Rooflang root"
elif [[ "$runs_root" == "$rooflang_dir/"* ]]; then
    [[ "$runs_root" == "$default_runs_root" ]] \
        || die "a runs root inside Rooflang is allowed only at $default_runs_root"
    runs_rel=${runs_root#"$rooflang_dir/"}
    rsync_args+=(--exclude "/$runs_rel/")
fi

[[ "$rooflang_dir" != *','* \
    && "$results_path" != *','* \
    && "$runs_root" != *','* ]] \
    || die "Docker bind-mount source paths may not contain commas"

if [[ -n "$resume_dir" ]]; then
    run_dir=$(realpath -e -- "$resume_dir")
    [[ -d "$run_dir" ]] || die "resume directory does not exist: $run_dir"
else
    run_stamp=$(date -u +%Y%m%dT%H%M%SZ)
    run_dir=$(mktemp -d "$runs_root/run-${run_stamp}-XXXXXX")
fi
run_rooflang=$run_dir/rooflang
run_task_dir=$run_dir/task
run_artifacts_dir=$run_dir/artifacts
trace_log=$run_dir/agent.trace.log

if [[ -n "$resume_dir" ]]; then
    [[ -f "$run_task_dir/AGENTS.md" && -d "$run_artifacts_dir" \
        && -f "$run_rooflang/$target_rel" \
        && -d "$run_rooflang/$hybrid_model_rel/hybrid_optimizations" \
        && -d "$run_rooflang/$experiments_rel" \
        && -f "$trace_log" ]] \
        || die "resume directory is missing retained run data: $run_dir"
else
    mkdir -p -- "$run_task_dir" "$run_artifacts_dir"
    rsync "${rsync_args[@]}" "$rooflang_dir/" "$run_rooflang/"
fi
mkdir -p -- "$run_rooflang/programs/models/kimi_k3/hybrid_optimizations"

run_target_file=$run_rooflang/$target_rel
run_hybrid_model_dir=$run_rooflang/$hybrid_model_rel
run_experiments_dir=$run_rooflang/$experiments_rel
[[ -f "$run_target_file" ]] || die "isolated copy is missing $target_rel"
[[ -d "$run_hybrid_model_dir/hybrid_optimizations" ]] || die "isolated copy is missing hybrid helper directory"
[[ -d "$run_experiments_dir" ]] || die "isolated copy is missing $experiments_rel"
if [[ -z "$resume_dir" ]]; then

    sed \
        -e "s/{{MODEL}}/$model/g" \
        -e "s/{{PRESET}}/$preset/g" \
        "$script_dir/AGENTS.md" > "$run_task_dir/AGENTS.md"
    chmod 0444 "$run_task_dir/AGENTS.md"
fi

if [[ -n "$resume_dir" ]]; then
    python3 "$script_dir/preflight.py" --root "$run_rooflang" --verify "$run_artifacts_dir/frozen_manifest.json"
else
    python3 "$script_dir/preflight.py" --root "$run_rooflang" --output "$run_artifacts_dir/frozen_manifest.json"
fi
if [[ "$prepare_only" == true ]]; then
    echo "Prepared (Agent NOT started): $run_dir" | tee -a "$trace_log"
    exit 0
fi
if [[ "$build_image" == true ]] || ! docker image inspect "$image" >/dev/null 2>&1; then
    build_agent_image
fi


docker_args=(
    run
    --rm
    --init
    --network host
    --read-only
    --cap-drop ALL
    --security-opt no-new-privileges
    --user "$(id -u):$(id -g)"
    --tmpfs "/tmp:rw,exec,nosuid,nodev,uid=$(id -u),gid=$(id -g),mode=1777"
    --tmpfs "/home/agent:rw,exec,nosuid,nodev,uid=$(id -u),gid=$(id -g),mode=0700"
)

if [[ -n "$env_file" ]]; then
    docker_args+=(--env-file "$env_file")
fi
docker_args+=(--mount "type=bind,source=$script_dir/entrypoint.sh,target=/usr/local/bin/rooflang-agent,readonly")

# These values deliberately follow --env-file so session locations cannot be
# redirected to host or shared state by provider configuration.
docker_args+=(
    --env "ROOFLANG_AGENT=$agent"
    --env "ROOFLANG_AGENT_MODEL=$agent_model"
    --env "HOME=/home/agent"
    --env "CODEX_HOME=/home/agent/.codex"
    --env "CLAUDE_CONFIG_DIR=/home/agent/.claude"
    --env "XDG_CONFIG_HOME=/home/agent/.config"
    --env "XDG_DATA_HOME=/home/agent/.local/share"
    --env "XDG_STATE_HOME=/home/agent/.local/state"
    --env "XDG_CACHE_HOME=/tmp/cache"
    --env "ROOFLANG_ARTIFACTS=/workspace/artifacts"
    --env "ROOFLANG_RESUME=$([[ -n "$resume_dir" ]] && echo 1 || echo 0)"
    --mount "type=bind,source=$run_artifacts_dir,target=/workspace/artifacts"
    --mount "type=bind,source=$run_task_dir/AGENTS.md,target=/workspace/task/AGENTS.md,readonly"
    --mount "type=bind,source=$run_rooflang,target=/workspace/rooflang,readonly"
    --mount "type=bind,source=$script_dir/preflight.py,target=/workspace/rooflang/agents/kimi_k3_hybrid_search/preflight.py,readonly"
    --mount "type=bind,source=$run_hybrid_model_dir/hybrid.py,target=/workspace/rooflang/$hybrid_model_rel/hybrid.py"
    --mount "type=bind,source=$run_hybrid_model_dir/optimization.py,target=/workspace/rooflang/$hybrid_model_rel/optimization.py"
    --mount "type=bind,source=$run_hybrid_model_dir/dcp.py,target=/workspace/rooflang/$hybrid_model_rel/dcp.py"
    --mount "type=bind,source=$run_hybrid_model_dir/mla_parallel.py,target=/workspace/rooflang/$hybrid_model_rel/mla_parallel.py"
    --mount "type=bind,source=$run_hybrid_model_dir/kda_tp.py,target=/workspace/rooflang/$hybrid_model_rel/kda_tp.py"
    --mount "type=bind,source=$run_hybrid_model_dir/hybrid_optimizations,target=/workspace/rooflang/$hybrid_model_rel/hybrid_optimizations"
    --mount "type=bind,source=$run_experiments_dir,target=/workspace/rooflang/$experiments_rel"
    --mount "type=bind,source=$results_path,target=$results_target,readonly"
)

{
    echo "Agent:             $agent"
    echo "Input Rooflang:    $rooflang_dir"
    echo "Isolated Rooflang: $run_rooflang"
    echo "Model:             $model"
    echo "Preset:            $preset"
    echo "Results:           $results_path"
    echo "Writable model files: hybrid.py, optimization.py, dcp.py, mla_parallel.py, kda_tp.py, hybrid_optimizations/"
    echo "Writable search scope: $experiments_rel (metric semantics remain frozen)"
    echo "Run artifacts:     $run_artifacts_dir"
    echo "Docker image:      $image"
    echo "Run directory:     $run_dir"
    echo "Trace log:         $trace_log"
} | if [[ -n "$resume_dir" ]]; then tee -a "$trace_log"; else tee "$trace_log"; fi

set +e
docker "${docker_args[@]}" "$image" 2>&1 | tee -a "$trace_log"
docker_status=${PIPESTATUS[0]}
set -e

echo "Agent exit status: $docker_status" | tee -a "$trace_log"
echo "Retained run:      $run_dir" | tee -a "$trace_log"
exit "$docker_status"
