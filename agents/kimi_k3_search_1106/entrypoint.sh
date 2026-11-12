#!/usr/bin/env bash
# Copyright (c) 2026 Ziyue Yang
# Licensed under the MIT License.

set -euo pipefail

readonly task_file=/workspace/task/AGENTS.md

if [[ ! -r "$task_file" ]]; then
    echo "error: $task_file is not readable" >&2
    exit 2
fi

if [[ ! -r /workspace/rooflang/programs/experiments/find_pareto_frontier.py ]]; then
    echo "error: /workspace/rooflang is not a Rooflang source tree" >&2
    exit 2
fi

if [[ ! -d /workspace/artifacts || ! -w /workspace/artifacts ]]; then
    echo "error: /workspace/artifacts is not a writable directory" >&2
    exit 2
fi

# Use real file opens and temporary directory probes before contacting a model.
# The parent source mount is intentionally read-only; child bind mounts override it.
python3 /usr/local/lib/rooflang-check-mounts.py
if [[ "${ROOFLANG_CHECK_MOUNTS_ONLY:-0}" == 1 ]]; then
    exit 0
fi

task_prompt() {
    cat "$task_file"
    cat <<'EOF'

User workflow override: history-transfer-v1 (applies to new and resumed runs).
Final performance delivery override: final-batch-replay-v1.
Screen hypotheses on a few representative points first. Once a beneficial
candidate is selected for delivery, freeze its model/experiment hashes and
actually rerun the optimized evaluator on batches 1 2 4 8 16 32 64 128 256
512 1024 for decode-8k and decode-16k, separately for every strategy whose
benefit is claimed. Use a fresh final-replay-<fingerprint> output directory;
resume completed records only within this final replay at the same fingerprint.
Do not substitute exploratory/parent results, plot-only output, or different
candidate versions across batches. Reuse compatible INITIAL baseline records;
only missing/incompatible baselines need rerunning. Record genuinely illegal
cases with concrete evidence; baseline OOM does not skip candidate execution.
A positive increment below 5% is not zero gain and is not, by itself, a reason
to revert before full-batch validation. Preserve trial code, evaluate the full
curve and correctness, and decide retention from evidence. Report initial-to-
final cumulative gains separately from parent-to-final increments; 5% remains
the significance label. Reverted trial versions must not be called retained.
Final tables must include all 11 batch rows per context/strategy, both statuses,
contract/memory feasibility, overlapped user/GPU throughput, Original and
state-ready latency, HBM, change percentages, hashes and raw record references.
Account for regressions, OOM, invalid cases and missing data. A partial checkpoint
is not final acceptance; complete this replay before final performance delivery.
This changes the final validation phase, not the small-screen exploration phase,
model semantics, code permissions or theoretical stopping requirements.
Diagnostic update: the current host analysis/ tools are mounted read-only,
including the KeepAlive-safe collector and per-operator CSV exporter. Prior
KeepAlive failures are historical, not a current reason to defer EXP-002/003/004.
Recollect a small representative profile with --dense-feedback-dir, inspect
operators/layers/devices/communication/hbm and operator_diagnosis.md. Use a
fresh output directory: existing JSONL records skipped on resume have no trace.
Historical artifacts and rooflang/programs from the legacy 20261028 run,
avVYhr and YRJhu3 are mounted read-only at the original paths named in the
experience library. Read launcher_mount_check.json history_sources and check
specific paths before claiming source unavailable. They are reference inputs,
not permissions to modify old runs or replace the initial baseline.
Finish applicable EXP-002/003/004 minimal trials or record concrete exclusions;
missing profiles are not a reason to stop while legal diagnostics/trials remain.
First pursue your own graph-driven hypotheses and record an independent-stage
best candidate, including a no-gain outcome. Then, before final acceptance,
read /workspace/rooflang/agents/kimi_k3_search/OPTIMIZATION_SKELETON.md and
audit every experience card against this run. Test applicable, legally
expressible methods on about 2-4 discriminating cases first; reuse compatible
baseline records. Prior completed independent work satisfies the first stage.
Record applicability, exclusion evidence, original results, parent increments,
initial gains, regressions and combinations in
/workspace/artifacts/history_transfer_results.jsonl. Do not replace initial
baselines or count a historical percentage as this run's improvement.
At checkpoints and run end, append reusable findings and validation boundaries
to the shared OPTIMIZATION_SKELETON.md; existing methods receive new evidence,
not duplicate cards. This exact file has a writable bind mount to the host
experience library, including on resumes. It is the only additional writable
documentation file: model/runtime permissions and A/B scope stay unchanged.
Use an exclusive file lock, reread inside the lock, merge and write in place;
do not replace the bind mount or overwrite other runs' additions. Keep pending
tests explicit. History review does not authorize an early stop or global
optimality claims, and exploration must not indefinitely defer this review.
EOF
    printf '\nSimulation concurrency override for this invocation: WORKERS=%s.\n' "${WORKERS:-8}"
    cat <<'EOF'
For multi-case simulation batches, pass --workers "$WORKERS" explicitly to
programs.experiments.find_pareto_frontier. This overrides old task snapshots,
handoffs and example commands that default to --workers 1, including resumes.
It controls independent CPU simulation processes, not GPU streams or model
parallelism. Keep source/config versions fixed until the whole batch finishes;
do not multiply this budget by launching several worker pools concurrently.
Single-case checks may use one worker. Lower concurrency only for observed
resource limits/errors, and record the reason and actual worker count.
This override changes experiment concurrency only, not optimization permissions,
logical-sharding rules, the initial baseline, or evaluation semantics.
EOF
    cat <<'EOF'

Launcher permission contract (verified in this container before this prompt):
Read /workspace/artifacts/launcher_mount_check.json. A read-only mount at
/workspace/rooflang is EXPECTED: allowed source files have individual writable
child bind mounts, and experiments/helper directories have writable child mounts.
Do not infer a blocker from the parent mount's `ro` flag. A PASS report supersedes
old handoffs that diagnosed the entire source tree as read-only. Resume pending
work in this same tree and reuse completed baselines; no remount is needed.
Edit whitelisted existing model files in place. Because these files are bind
mount points, replacing/unlinking/renaming the file itself may fail with EBUSY;
use an in-place write rather than an editor's atomic temp-file rename. This does
not authorize editing protected files or changing task acceptance criteria.
If an actual allowed-file write fails, record the exact path, operation, errno,
and its own mount entry. Do not attempt remount, chmod protected paths, or copy
the repository elsewhere to bypass the task boundary.
EOF
    if [[ "${ROOFLANG_RESUME:-0}" == 1 ]]; then
        cat <<'EOF'

Continuation instructions: Continue this existing retained run from source and
artifacts mounted at /workspace/rooflang and /workspace/artifacts. Read the
existing hypothesis ledger, results, reports and prior trace to reconstruct
context. Do not restart completed experiments or create another run directory.
Append logs and update existing reports. Recheck old blockers against the new
launcher mount report before stopping; preserve baseline hashes and case keys.
EOF
    fi
}

mkdir -p \
    "$HOME" \
    "$CODEX_HOME" \
    "$CLAUDE_CONFIG_DIR" \
    "$XDG_CONFIG_HOME" \
    "$XDG_DATA_HOME" \
    "$XDG_STATE_HOME" \
    "$HOME/.local/bin" \
    /tmp/cache \
    /tmp/matplotlib \
    /tmp/rooflang-pareto-agent

agent=${ROOFLANG_AGENT:-}
agent_model=${ROOFLANG_AGENT_MODEL:-}
cd /tmp/rooflang-pareto-agent

case "$agent" in
    codex)
        mkdir -p "$CODEX_HOME/packages"
        cp -R /opt/rooflang-agent/codex/standalone \
            "$CODEX_HOME/packages/standalone"
        ln -s "$CODEX_HOME/packages/standalone/current/bin/codex" \
            "$HOME/.local/bin/codex"
        echo "[agent-update] Running codex update" >&2
        codex update >&2
        hash -r
        codex --version >&2

        command=(
            codex exec
            --dangerously-bypass-approvals-and-sandbox
            --skip-git-repo-check
            --ignore-user-config
            --ignore-rules
            --ephemeral
            --json
            --color never
            --cd /tmp/rooflang-pareto-agent
            --add-dir /workspace/rooflang
            --add-dir /workspace/artifacts
        )
        if [[ -n "$agent_model" ]]; then
            command+=(--model "$agent_model")
        fi
        if [[ -n "${OPENAI_BASE_URL:-}" ]]; then
            [[ -n "${OPENAI_API_KEY:-}" ]] || {
                echo "error: OPENAI_API_KEY is required" >&2
                exit 2
            }

            command+=(
                --config 'model_provider="local_gateway"'
                --config 'model_providers.local_gateway.name="Local Gateway"'
                --config "model_providers.local_gateway.base_url=\"$OPENAI_BASE_URL\""
                --config 'model_providers.local_gateway.env_key="OPENAI_API_KEY"'
                --config 'model_providers.local_gateway.wire_api="responses"'
                --config 'model_providers.local_gateway.requires_openai_auth=false'
            )
        fi

        exec "${command[@]}" - < <(task_prompt)
        ;;
    claude)
        mkdir -p "$XDG_DATA_HOME/claude"
        cp -R /opt/rooflang-agent/claude/versions \
            "$XDG_DATA_HOME/claude/versions"
        claude_seed=$(find "$XDG_DATA_HOME/claude/versions" \
            -mindepth 1 -maxdepth 1 -type f -print -quit)
        [[ -n "$claude_seed" ]] \
            || { echo "error: Claude CLI seed is missing" >&2; exit 2; }
        ln -s "$claude_seed" "$HOME/.local/bin/claude"
        echo "[agent-update] Running claude update" >&2
        claude update >&2
        hash -r
        claude --version >&2

        command=(
            claude
            --print
            --safe-mode
            --dangerously-skip-permissions
            --no-session-persistence
            --output-format stream-json
            --verbose
            --add-dir /workspace/rooflang
            --add-dir /workspace/artifacts
        )
        if [[ -n "$agent_model" ]]; then
            command+=(--model "$agent_model")
        fi
        exec "${command[@]}" < <(task_prompt)
        ;;
    *)
        echo "error: ROOFLANG_AGENT must be 'codex' or 'claude'" >&2
        exit 2
        ;;
esac
