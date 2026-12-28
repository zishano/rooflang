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

User workflow override: history-transfer-v2 (history only in the final sprint) (applies to new and resumed runs).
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
KeepAlive failures do not establish a current diagnostic limitation.
Recollect a small representative profile with --dense-feedback-dir, inspect
operators/layers/devices/communication/hbm and operator_diagnosis.md. Use a
fresh output directory: existing JSONL records skipped on resume have no trace.
Workflow order: substantial independent exploration -> freeze independent results
-> history-assisted final sprint -> full final-candidate validation.
During independent exploration, derive and test your own hypotheses and credible
combinations from this run's initial graph, costs and measured feedback. Do not
read experience cards, historical optimized sources, patches or best candidates
to choose the route or start by reproducing historical best. Task/API/tool docs
and compatible designated INITIAL baseline records remain usable.
Repair failed implementations and recheck bottlenecks. Continue while actionable,
potentially useful independent hypotheses remain. One failed/successful trial,
a few points, a checkpoint or a fixed elapsed time does not complete this stage.
Before switching, save artifacts/independent_stage_best.json with source/strategy
hashes, raw evidence, gains/regressions, explored or concretely excluded routes
for the main bottlenecks and combinations, and the reason for switching. This
stage does not require global optimality proof or final full-domain replay.
Only then read the history index, OPTIMIZATION_SKELETON.md and exact historical
candidates for a final improvement sprint. Check launcher_mount_check.json
history_sources and exact paths at that stage. Historical artifacts are read-only.
Test applicable methods and combinations with your independent best on about
2-4 discriminating cases first, reusing compatible baselines. Record sources,
applicability, exclusions, raw results, regressions and parent/initial gains in
artifacts/history_transfer_results.jsonl. Never replace INITIAL with historical
best or reuse historical percentages as current gains. Report INITIAL-to-own-best,
own-best-to-history-combination and INITIAL-to-final separately.
On resume, verify completed independent exploration, not merely a best/no-gain
file. Disclose prior history exposure; do not relabel informed work as independent
discovery or rerun old trials for appearances.
At independent checkpoints keep reusable findings locally in run artifacts.
Only after entering the final history sprint, merge findings into the shared
OPTIMIZATION_SKELETON.md at checkpoints and run end. Use an exclusive file lock,
reread within the lock, merge and write in place; do not replace the bind mount
or overwrite concurrent additions. This is the only extra writable documentation
file. Preserve source permissions, baseline identity and A/B scope. History does
not waive full final replay, correctness, frontier retention or stopping checks.

EOF
    printf '\nSimulation concurrency override for this invocation: WORKERS=%s.\n' "${WORKERS:-128}"
    cat <<'EOF'
For multi-case simulation batches, pass --workers "$WORKERS" explicitly to
programs.experiments.find_pareto_frontier. This overrides old task snapshots,
handoffs and examples with old worker defaults (1 or 8), including resumes.
Default WORKERS is 128. Custom supervised simulation drivers may use
ProcessPoolExecutor(max_workers=int(os.environ.get("WORKERS", "128")),
                    mp_context=multiprocessing.get_context("spawn")).
Thus the default permits ProcessPoolExecutor(max_workers=128); honor an explicit
WORKERS override in custom drivers too. Submit independent cases concurrently;
actual concurrency may be lower when fewer independent cases are ready.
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
