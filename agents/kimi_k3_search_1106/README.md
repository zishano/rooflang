# Rooflang Pareto Agent Launcher

Ubuntu 24.04 launcher for the English task in `AGENTS.md`, supporting Codex and Claude Code.

## Run

```bash
cp agent.env.example /secure/path/agent.env
./run-agent.sh \
  --agent codex \
  --model dsv4_pro \
  --preset b300 \
  --results ../../../dsv4_pro_pareto_frontier \
  --env-file /secure/path/agent.env \
  --build
```

Use `--agent claude` for Claude Code, `--agent-model` for a model override, and `--runs-root` to change the retained-run parent. Equivalent `ROOFLANG_*` environment variables are supported; see `./run-agent.sh --help`.

### Build networking without changing system configuration

Use `--base-image REGISTRY/PATH/ubuntu:24.04` (or `ROOFLANG_BASE_IMAGE`)
to select an Ubuntu 24.04 image from a registry reachable by the Docker daemon.
The default remains `ubuntu:24.04`. An explicit alternative registry avoids
Docker Hub mirror selection; it must contain the image and be reachable without
depending on shell proxy variables being inherited by the daemon.

Exported host `HTTP_PROXY`, `HTTPS_PROXY`, `ALL_PROXY`, `NO_PROXY` and lowercase
equivalents are forwarded as predefined Docker build arguments for `RUN` steps.
They do not configure the daemon's base-image downloads. Build credentials and
API keys are not read from `--env-file`; that file is only for the running agent.
Runtime proxies must still be included explicitly in that file.

## Performance analysis for Kimi-K3 search

Read [ANALYSIS_TOOLS.md](ANALYSIS_TOOLS.md) for the required layer/device/operator
feedback workflow and [../../analysis/DENSE_FEEDBACK.md](../../analysis/DENSE_FEEDBACK.md)
for existing CLI/API usage. Reuse existing collectors first. Missing analysis may
be implemented as read-only helpers in the run's `artifacts/analysis_tools/`, or
as a separate collector in the writable `programs/experiments/` tree; the agent
must not write into the read-only `agents/` or `analysis/` directories.
Keep evidence and bottleneck hypotheses linked to the three comparison tables
in [BASELINE_COMPARISON_TEMPLATE.md](BASELINE_COMPARISON_TEMPLATE.md).
New runs receive these instructions through the main AGENTS.md; resuming an old
run does not automatically refresh its task snapshot or repository documentation.

## Isolation and Output

Every invocation creates `runs/run-<timestamp>-<random>/` containing the rendered task, an independent Rooflang copy, persistent `artifacts/`, and `agent.trace.log`. Runs are retained and safe to execute in parallel; the input Rooflang tree is untouched.

For Kimi-K3, `optimization.py`, `hybrid.py`, `dcp.py`, `mla_parallel.py`,
`kda_tp.py`, `hybrid_optimizations/`, and copied `programs/experiments/` are
writable. Prior results, task, remaining source, and container root are read-only.
Provider instruction/config files and `.git` are excluded from the copy.

The prompt contains the rendered `AGENTS.md`, launcher permission instructions,
and continuation instructions when resuming. `/workspace/artifacts` is a private
writable host mount; HOME/CLI/XDG state and the work directory remain fresh tmpfs.
Host CLI config, auth directories, and proxy settings are not inherited.

## Check permissions and resume

From the repository root, check an existing run without starting a model client
or simulation (the container uses no network):

```bash
bash agents/kimi_k3_search/run-agent.sh \
  --agent codex --model kimi_k3 --preset gb300 \
  --results results/kimi_k3_gb300_8gpu_hybrid_v4_pareto \
  --resume-dir agents/kimi_k3_search/runs/run-20261030T075415Z-Rx4mPn \
  --check-mounts
```

Expect `Mount check exit status: 0` and `artifacts/launcher_mount_check.json`
with `status: PASS`. The check opens each allowed model file with write access,
probes creation/write/rename/removal of temporary files in allowed directories,
and verifies protected files cannot be opened for writing. Source bytes are
unchanged. This same check runs automatically before every agent invocation;
failure exits before contacting the model service.

The source root is intentionally read-only with writable child bind mounts.
Its `ro` flag alone does not mean allowed files are blocked. Existing model files
must be edited in place; an atomic rename over a file mount can return `EBUSY`.
Do not remount the source root. A successful new check supersedes old handoffs
that inferred a source-wide blocker from the root mount.

To actually resume, replace `--check-mounts` with
`--agent-model gpt-5.6-sol --env-file agents/kimi_k3_hybrid_search/agent.env`.
Existing task/source/baseline artifacts are retained, and the latest launcher,
entrypoint and permission checker are used without rebuilding the image.

Put credentials, provider endpoints, and proxies explicitly in `--env-file`. Codex and Claude are installed with their official native `install.sh` scripts and the selected CLI updates at every run; Node/npm are not installed.

Codex emits JSONL events and Claude emits verbose `stream-json`. CLI updates, versions, stdout, stderr, metadata, and exit status are all streamed to the terminal and saved in `agent.trace.log`.
