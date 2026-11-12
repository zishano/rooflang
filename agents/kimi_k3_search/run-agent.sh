#!/usr/bin/env bash
# Copyright (c) 2026 Ziyue Yang
# Licensed under the MIT License.

set -euo pipefail

script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
default_rooflang_dir=$(cd -- "$script_dir/../.." && pwd)

agent=${ROOFLANG_AGENT:-}
agent_model=${ROOFLANG_AGENT_MODEL:-}
rooflang_dir=${ROOFLANG_ROOT:-$default_rooflang_dir}
model=${ROOFLANG_MODEL:-}
preset=${ROOFLANG_PRESET:-}
results_path=${ROOFLANG_RESULTS:-}
image=${ROOFLANG_AGENT_IMAGE:-rooflang-pareto-agent:latest}
env_file=${ROOFLANG_AGENT_ENV_FILE:-}
runs_root=${ROOFLANG_RUNS_ROOT:-$script_dir/runs}
resume_dir=${ROOFLANG_RESUME_DIR:-}
workers=${WORKERS:-128}
build_image=false
check_mounts=false

usage() {
    cat <<'EOF'
Usage:
  run-agent.sh --agent codex|claude --model NAME --preset NAME \
      --results PATH [options]

Required:
  --agent NAME          Coding-agent frontend: codex or claude.
  --model NAME          Rooflang model package name.
  --preset NAME         Rooflang hardware preset/module name.
  --results PATH        Complete prior search result file or directory.

Options:
  --rooflang PATH       Input Rooflang root (default: two levels above script).
  --runs-root PATH      Parent for isolated retained runs (default: ./runs).
  --resume-dir PATH     Continue an existing retained run in place.
  --agent-model NAME    Optional model override passed to the coding-agent CLI.
  --image NAME          Docker image tag (default: rooflang-pareto-agent:latest).
  --env-file PATH       Explicit Docker env file for credentials/provider config.
  --build               Rebuild the Docker image before running.
  --check-mounts        Verify real container permissions, then exit without an agent.
  -h, --help            Show this help.

The corresponding ROOFLANG_* environment variables may be used instead of
flags. Command-line flags take precedence. Host CLI configuration and proxy
variables are not inherited; place every required value explicitly in the env
file. Every invocation creates and retains a private Rooflang copy and trace.
Simulation concurrency: WORKERS defaults to 128; set WORKERS=N on this launcher
to override. It is passed explicitly into the container (overrides env-file).
EOF
}

die() {
    echo "error: $*" >&2
    exit 2
}

[[ "$workers" =~ ^[1-9][0-9]*$ ]] || die "WORKERS must be a positive integer"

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
        --build)
            build_image=true
            shift
            ;;
        --check-mounts)
            check_mounts=true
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

command -v docker >/dev/null 2>&1 || die "docker is not installed"
command -v rsync >/dev/null 2>&1 || die "rsync is not installed"

[[ "$agent" == codex || "$agent" == claude ]] \
    || die "--agent must be 'codex' or 'claude'"
[[ "$model" =~ ^[a-zA-Z0-9_]+$ ]] \
    || die "--model must contain only letters, digits, and underscores"
[[ "$preset" =~ ^[a-zA-Z0-9_]+$ ]] \
    || die "--preset must contain only letters, digits, and underscores"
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
experiments_rel=programs/experiments
target_file=$rooflang_dir/$target_rel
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

if [[ "$build_image" == true ]] || ! docker image inspect "$image" >/dev/null 2>&1; then
    build_agent_image
fi

mkdir -p -- "$runs_root"
runs_root=$(realpath -e -- "$runs_root")
default_runs_root=$(realpath -m -- "$script_dir/runs")

rsync_args=(
    -a
    --exclude AGENTS.md
    --exclude AGENTS.override.md
    --exclude CLAUDE.md
    --exclude .agents/
    --exclude .claude/
    --exclude .codex/
    --exclude .git/
    --exclude .mcp.json
    --exclude /agents/kimi_k3_search/history/
    --exclude /agents/kimi_k3_search/archives/
    --exclude '/agents/*/runs/'
)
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
        && -f "$run_rooflang/$target_rel" && -d "$run_rooflang/$experiments_rel" \
        && -f "$trace_log" ]] \
        || die "resume directory is missing retained run data: $run_dir"
else
    mkdir -p -- "$run_task_dir" "$run_artifacts_dir"
    rsync "${rsync_args[@]}" "$rooflang_dir/" "$run_rooflang/"
fi

run_target_file=$run_rooflang/$target_rel
run_experiments_dir=$run_rooflang/$experiments_rel
# Writable overrides must match the task's model-file allowlist, including resumes.
model_write_rels=("$target_rel")
if [[ "$model" == kimi_k3 ]]; then
    for module in hybrid dcp mla_parallel kda_tp; do
        model_write_rels+=("programs/models/kimi_k3/$module.py")
    done
    helper_rel=programs/models/kimi_k3/hybrid_optimizations
    mkdir -p -- "$run_rooflang/$helper_rel"
fi
for rel in "${model_write_rels[@]}"; do
    [[ -f "$run_rooflang/$rel" ]] || die "isolated copy is missing $rel"
    chmod u+rw -- "$run_rooflang/$rel"
done
[[ -f "$run_target_file" ]] || die "isolated copy is missing $target_rel"
[[ -d "$run_experiments_dir" ]] || die "isolated copy is missing $experiments_rel"
if [[ -z "$resume_dir" ]]; then
    chmod u+rw -- "$run_target_file"
    chmod -R u+rwX -- "$run_experiments_dir"

    sed \
        -e "s/{{MODEL}}/$model/g" \
        -e "s/{{PRESET}}/$preset/g" \
        "$script_dir/AGENTS.md" > "$run_task_dir/AGENTS.md"
    chmod 0444 "$run_task_dir/AGENTS.md"
fi
chmod -R u+rwX -- "$run_experiments_dir"
if [[ "$model" == kimi_k3 ]]; then
    chmod -R u+rwX -- "$run_rooflang/$helper_rel"
fi

docker_args=(
    run
    --rm
    --init
    --network "$([[ "$check_mounts" == true ]] && echo none || echo host)"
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
docker_args+=(--mount "type=bind,source=$script_dir/check_mounts.py,target=/usr/local/lib/rooflang-check-mounts.py,readonly")

# These values deliberately follow --env-file so session locations cannot be
# redirected to host or shared state by provider configuration.
docker_args+=(
    --env "ROOFLANG_AGENT=$agent"
    --env "ROOFLANG_AGENT_MODEL=$agent_model"
    --env "ROOFLANG_MODEL=$model"
    --env "WORKERS=$workers"
    --env "ROOFLANG_CHECK_MOUNTS_ONLY=$([[ "$check_mounts" == true ]] && echo 1 || echo 0)"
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
    --mount "type=bind,source=$rooflang_dir/analysis,target=/workspace/rooflang/analysis,readonly"
    --mount "type=bind,source=$script_dir/OPTIMIZATION_SKELETON.md,target=/workspace/rooflang/agents/kimi_k3_search/OPTIMIZATION_SKELETON.md"
    --mount "type=bind,source=$run_experiments_dir,target=/workspace/rooflang/$experiments_rel"
    --mount "type=bind,source=$results_path,target=$results_target,readonly"
)

history_library="$script_dir/history"
if [[ -f "$history_library/INDEX.md" ]]; then
    mkdir -p -- "$run_rooflang/agents/kimi_k3_search/history"
    docker_args+=(--mount "type=bind,source=$history_library,target=/workspace/rooflang/agents/kimi_k3_search/history,readonly")
fi

# Mount only historical model/experiment sources and evidence, never env files
# or credentials. Preserve the paths referenced by experience cards on resumes.
for history_rel in \
    agents/find_pareto_frontier/runs/run-20261028T061101Z-uUuxRM \
    agents/kimi_k3_search/runs/run-20261030T090845Z-avVYhr \
    agents/kimi_k3_search/runs/run-20261103T020810Z-YRJhu3; do
    history_source="$rooflang_dir/$history_rel"
    [[ "$(realpath -m -- "$history_source")" != "$run_dir" ]] || continue
    # Keep originals while available; fall back to compact evidence after cleanup.
    history_archive="$history_library/candidates/${history_rel##*/}"
    if [[ ! -d "$history_source/artifacts" && -d "$history_archive/artifacts" && -d "$history_archive/rooflang/programs" ]]; then
        history_source="$history_archive"
    fi
    for history_part in artifacts rooflang/programs; do
        if [[ -d "$history_source/$history_part" ]]; then
            # Docker cannot create nested targets under the read-only root bind.
            mkdir -p -- "$run_rooflang/$history_rel/$history_part"
            docker_args+=(--mount "type=bind,source=$history_source/$history_part,target=/workspace/rooflang/$history_rel/$history_part,readonly")
        else
            echo "[history] unavailable: $history_source/$history_part" >&2
        fi
    done
done

for rel in "${model_write_rels[@]}"; do
    docker_args+=(--mount "type=bind,source=$run_rooflang/$rel,target=/workspace/rooflang/$rel")
done
if [[ "$model" == kimi_k3 ]]; then
    docker_args+=(--mount "type=bind,source=$run_rooflang/$helper_rel,target=/workspace/rooflang/$helper_rel")
fi

{
    echo "Agent:             $agent"
    echo "Input Rooflang:    $rooflang_dir"
    echo "Isolated Rooflang: $run_rooflang"
    echo "Model:             $model"
    echo "Preset:            $preset"
    echo "Results:           $results_path"
    echo "Writable model files: ${model_write_rels[*]}"
    echo "Writable search:   $run_experiments_dir"
    echo "Run artifacts:     $run_artifacts_dir"
    echo "Docker image:      $image"
    echo "Run directory:     $run_dir"
    echo "Trace log:         $trace_log"
} | if [[ -n "$resume_dir" ]]; then tee -a "$trace_log"; else tee "$trace_log"; fi

set +e
docker "${docker_args[@]}" "$image" 2>&1 | tee -a "$trace_log"
docker_status=${PIPESTATUS[0]}
set -e

if [[ "$check_mounts" == true ]]; then
    echo "Mount check exit status: $docker_status" | tee -a "$trace_log"
else
    echo "Agent exit status: $docker_status" | tee -a "$trace_log"
fi
echo "Retained run:      $run_dir" | tee -a "$trace_log"
exit "$docker_status"
