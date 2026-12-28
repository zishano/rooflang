# kimi_k3_search refactor: what changes, how to use it, how to reuse it
# kimi_k3_search 整理方案：变化、用法与复用

> Status: **proposal, not implemented yet**. Paths and commands below describe the target layout.
> 状态：**方案，尚未实施**。下文路径和命令描述的是整理后的目标结构。
>
> Date · 日期: 2026-12-07
>
> Scope: **only `agents/kimi_k3_search`**. The other agent directories (`kimi_k3_search_1106`, `kimi_k3_hybrid_search`, `find_pareto_frontier`, `find_new_arch`) are left as they are.
> 范围：**只整理 `agents/kimi_k3_search`**。其他 agent 目录（`kimi_k3_search_1106`、`kimi_k3_hybrid_search`、`find_pareto_frontier`、`find_new_arch`）保持不动。

---

## 1. Why · 为什么要整理

| Problem today · 现状问题 | Evidence · 依据 |
|---|---|
| Docs, scripts and data sit flat in one directory · 文档、脚本、数据平铺在一个目录里 | 6 Markdown docs, 3 Python scripts, 2 shell scripts and `history/` side by side; nothing under `kimi_k3_search/` is in git · 6 个 md、3 个 py、2 个 sh 和 `history/` 混在一起；`kimi_k3_search/` 下没有任何文件进 git |
| Model-specific logic is hardcoded in the launcher · 模型专用逻辑写死在启动脚本里 | `run-agent.sh` has `if model == kimi_k3` and a fixed writable-file list `hybrid dcp mla_parallel kda_tp` · 有 `if model == kimi_k3` 和固定的可写文件列表 |
| The task prompt is four protocols stacked together · 任务 prompt 是四套协议叠在一起 | `AGENTS.md` (301 lines) holds context-regime-search-v1, batch-regime-search-v1, final-batch-replay-v1 and history-transfer-v2 · `AGENTS.md`（301 行）里有这四套协议 |
| One experience file mixes three kinds of content · 一个经验文件混了三类内容 | `OPTIMIZATION_SKELETON.md` (592 lines): method cards EXP-001…011, 7 general patterns, and evidence from specific runs · 方法卡、7 条通用模式、具体 run 的证据 |
| Data lives inside the code directory · 数据放在代码目录里 | `history/` is 709 MB (`manifest.jsonl` has 9,243 lines, plus copies of candidate runs); `.gitignore` only excludes `/runs/` · `history/` 709 MB；`.gitignore` 只排除 `/runs/` |
| ⚠️ Credentials can be committed by accident · 凭据可能被误提交 | `agent.env.example` contains a real-looking `OPENAI_API_KEY`; `agent.env` sits next to it and is not ignored · 示例文件里有看起来是真实的 key；`agent.env` 也没被忽略 |

---

## 2. What changes · 整理后有什么变化

### 2.1 Directory layout · 目录结构

```
rooflang/
├── agents/kimi_k3_search/
│   ├── README.md                       # quickstart only · 只写快速上手
│   ├── run-agent.sh                    # ~10-line wrapper: exec python -m core.launcher · 约 10 行的包装脚本
│   ├── profile.yaml                    # NEW: everything model-specific · 新增：所有模型相关设置
│   ├── agent.env.example               # blank template · 空模板
│   ├── core/                           # NEW: launcher code, no model names inside · 新增：启动代码，不含模型名
│   │   ├── launcher.py                 # args → isolated copy → mounts → docker → resume
│   │   ├── profile.py                  # load and validate profile.yaml
│   │   ├── render.py                   # AGENTS.md + enabled protocols → task prompt
│   │   ├── check_mounts.py             # moved from the top level · 从顶层移入
│   │   ├── history.py                  # rebuild / verify / query (from rebuild_history.py and verify_history.py)
│   │   ├── docker/
│   │   │   ├── Dockerfile
│   │   │   └── entrypoint.sh           # only installs/updates the CLI and starts the agent · 只负责安装/更新 CLI 并启动 agent
│   │   └── tests/
│   ├── prompts/
│   │   ├── AGENTS.md                   # core task only, about 100 lines · 只写核心任务，约 100 行
│   │   └── protocols/                  # one file per protocol, enabled in profile.yaml · 一个协议一个文件
│   │       ├── context-regime-search-v1.md
│   │       ├── batch-regime-search-v1.md
│   │       ├── final-batch-replay-v1.md
│   │       └── history-transfer-v2.md
│   ├── skills/                         # loaded by stage · 按阶段加载
│   │   ├── profiling/SKILL.md                # ← ANALYSIS_TOOLS.md
│   │   ├── baseline-report/SKILL.md          # ← BASELINE_COMPARISON_TEMPLATE.md
│   │   │   └── template.md
│   │   ├── optimization-patterns/SKILL.md    # ← the 7 general patterns in OPTIMIZATION_SKELETON.md · 其中的 7 条通用模式
│   │   └── history/SKILL.md                  # ← HISTORY_MANAGEMENT.md + how to use method cards · 方法卡用法
│   ├── cards/EXP-001.md …              # curated method cards, in git · 整理过的方法卡，进 git
│   └── runs/                           # unchanged, not in git · 不变，不进 git
└── data/agent_history/kimi_k3/         # NEW: generated history data, outside agents/, not in git · 新增：生成的历史数据，在 agents/ 外，不进 git
    ├── lessons.jsonl
    ├── manifest.jsonl
    ├── validation.json
    └── candidates/<run-id>/            # copies of past run evidence · 历史 run 证据副本
```

Keeping `core/` inside `kimi_k3_search/` means the whole tool is one self-contained directory: copy it and you have everything except the generated history data.
`core/` 放在 `kimi_k3_search/` 里面，整个工具就是一个自包含目录：复制这个目录就得到全部内容，只有生成的历史数据不在里面。

### 2.2 File-by-file mapping · 文件对应关系

| Today · 现在 | After · 整理后 | Change · 变化 |
|---|---|---|
| `run-agent.sh` (388 lines) | `core/launcher.py` + 10-line `run-agent.sh` | Same flags; logic moves to Python · 参数不变；逻辑移到 Python |
| `entrypoint.sh` (245 lines) | `core/docker/entrypoint.sh` | Resume patching moves to the launcher and is driven by protocol IDs · resume 修补移到 launcher，由协议 ID 驱动 |
| `Dockerfile` | `core/docker/Dockerfile` | Content unchanged · 内容不变 |
| `check_mounts.py` | `core/check_mounts.py` | Writable list read from `profile.yaml` · 可写列表从 `profile.yaml` 读取 |
| `rebuild_history.py`, `verify_history.py` | `core/history.py` | One CLI: `rebuild`, `verify`, `query` · 合成一个命令行工具 |
| `AGENTS.md` (301 lines) | `prompts/AGENTS.md` + `prompts/protocols/*.md` | Core task split from versioned protocols · 核心任务和带版本的协议分开 |
| `ANALYSIS_TOOLS.md` | `skills/profiling/SKILL.md` | Loaded in the profiling stage · 在 profiling 阶段加载 |
| `BASELINE_COMPARISON_TEMPLATE.md` | `skills/baseline-report/` | Loaded before writing the report · 写报告前加载 |
| `OPTIMIZATION_SKELETON.md` (592 lines) | `skills/optimization-patterns/` + `cards/` | General patterns become a skill; EXP cards become one file each; run evidence goes back to the history data · 通用模式变 skill；EXP 卡一张一个文件；run 证据回到历史数据 |
| `HISTORY_MANAGEMENT.md` | `skills/history/SKILL.md` | Same rules, plus how to query cards · 规则不变，补充如何查询方法卡 |
| `history/` (709 MB) | `data/agent_history/kimi_k3/` (method cards go to `cards/`) | Generated data leaves the code directory and git · 生成的数据移出代码目录和 git |
| `analysis.md`, `archives/` | Merged into README or deleted · 并入 README 或删除 | |

### 2.3 What stays the same · 不变的部分

- How runs are isolated: each run gets its own `runs/run-<timestamp>-<random>/` with a private RoofLang copy, `artifacts/` and `agent.trace.log`. · run 的隔离方式不变：每个 run 有独立的目录、私有 RoofLang 副本、`artifacts/` 和 `agent.trace.log`。
- The permission model: the source root is read-only, and only the files listed as writable are bind-mounted writable. · 权限模型不变：源码根目录只读，只有列为可写的文件以可写方式挂载。
- The automatic `--check-mounts` before every agent start. · 每次启动 agent 前自动做 `--check-mounts`。
- `--agent codex|claude`, `WORKERS`, `--resume-dir` and the `ROOFLANG_*` environment variables. · 这些参数和环境变量都不变。
- Old runs in `runs/` can still be resumed (see §4.4). · `runs/` 里的旧 run 仍能 resume（见 §4.4）。

---

## 3. The config file: profile.yaml · 配置文件 profile.yaml

Everything that differs between models or agents goes here, so the launcher contains no model names.
模型或 agent 之间所有不同的地方都写在这里，launcher 里不再出现任何模型名。

```yaml
# agents/kimi_k3_search/profile.yaml
name: kimi_k3_search
model: kimi_k3                    # rooflang/programs/models/<model>
preset: gb300                     # default; --preset overrides · 默认值，可用 --preset 覆盖
results: results/kimi_k3_gb300_8gpu_hybrid_v4_pareto   # default prior results · 默认的历史结果

writable:                         # what the agent may edit, relative to the rooflang root · agent 可改的文件
  files:
    - programs/models/kimi_k3/optimization.py
    - programs/models/kimi_k3/hybrid.py
    - programs/models/kimi_k3/dcp.py
    - programs/models/kimi_k3/mla_parallel.py
    - programs/models/kimi_k3/kda_tp.py
  dirs:
    - programs/models/kimi_k3/hybrid_optimizations   # created if missing · 不存在则创建
    - programs/experiments

prompt:
  task: prompts/AGENTS.md
  protocols:                      # order matters; IDs are recorded in run metadata · 有顺序；ID 写入 run 元数据
    - context-regime-search-v1
    - batch-regime-search-v1
    - final-batch-replay-v1
    - history-transfer-v2
  vars: {MODEL: kimi_k3, PRESET: gb300}

skills:                           # stage → skill · 阶段 → skill
  profiling: skills/profiling
  search: skills/optimization-patterns
  final_sprint: skills/history    # only after the independent stage is frozen · 独立阶段冻结后才加载
  report: skills/baseline-report

history:
  cards: cards                                # in this directory · 在本目录
  library: ../../data/agent_history/kimi_k3   # mounted read-only · 只读挂载
  available_after: independent_stage_frozen   # enforces history-transfer-v2 · 执行 history-transfer-v2

runtime:
  workers: 128                    # WORKERS env var still overrides · WORKERS 环境变量仍可覆盖
  image: rooflang-pareto-agent:latest   # same tag as today · 和现在相同
```

The launcher validates the profile before starting. It checks that:
launcher 启动前会校验 profile，检查：

- every writable file exists in the RoofLang copy · 每个可写文件在 RoofLang 副本里存在
- every listed protocol file exists · 每个列出的协议文件存在
- the history path is outside `agents/` · 历史数据路径在 `agents/` 之外

---

## 4. How to use it · 如何使用

### 4.1 First-time setup · 第一次使用

```bash
cd rooflang
cp agents/kimi_k3_search/agent.env.example ~/secrets/kimi_agent.env   # outside the repo · 放在仓库外
# Fill in ONE provider: OPENAI_API_KEY (+ OPENAI_BASE_URL) or ANTHROPIC_API_KEY.
# Proxies must also go in this file; host settings are not inherited.
# 只填一种 provider：OPENAI_API_KEY（+ OPENAI_BASE_URL）或 ANTHROPIC_API_KEY。
# 代理也要写进这个文件，不继承主机设置。
```

### 4.2 Start a new run · 启动新 run

```bash
bash agents/kimi_k3_search/run-agent.sh \
  --agent codex \
  --env-file ~/secrets/kimi_agent.env \
  --build                      # only when the image needs rebuilding · 只在需要重建镜像时加
```

`--model`, `--preset` and `--results` now default from `profile.yaml`. Pass them only to override.
`--model`、`--preset`、`--results` 现在默认取自 `profile.yaml`，只在要覆盖时才传。

```bash
# Same profile on a different preset and prior result · 同一个 profile，换硬件和历史结果
bash agents/kimi_k3_search/run-agent.sh --agent claude --preset b300 \
  --results results/kimi_k3_b300_pareto --env-file ~/secrets/kimi_agent.env
```

### 4.3 Check without starting an agent · 不启动 agent 的检查

```bash
# Render the prompt and list mounts; no docker, no model call · 渲染 prompt、列出挂载；不启动 docker，不调用模型
bash agents/kimi_k3_search/run-agent.sh --dry-run

# Real permission check inside the container, no network · 在容器里实际检查权限，无网络
bash agents/kimi_k3_search/run-agent.sh --resume-dir agents/kimi_k3_search/runs/<run> --check-mounts
```

`--dry-run` is new. It writes `runs/dry-run/AGENTS.rendered.md` and `runs/dry-run/mounts.txt` so you can see exactly what the agent will be given.
`--dry-run` 是新增的。它写出 `runs/dry-run/AGENTS.rendered.md` 和 `runs/dry-run/mounts.txt`，可以直接看到 agent 会拿到什么。

### 4.4 Resume · 继续 run

```bash
bash agents/kimi_k3_search/run-agent.sh --agent codex \
  --resume-dir agents/kimi_k3_search/runs/run-20261030T075415Z-Rx4mPn \
  --env-file ~/secrets/kimi_agent.env
```

- A new run records its protocol IDs in `artifacts/run_meta.json`. · 新 run 会把协议 ID 记在 `artifacts/run_meta.json`。
- On resume, the launcher compares them with the current profile. · resume 时 launcher 会和当前 profile 对比。
- If a protocol was added since the run started, its file is appended to the continuation prompt and the change is logged in `agent.trace.log`. This replaces the hand-written override in today's `entrypoint.sh`. · 如果 run 开始后新增了协议，就把该协议文件追加到继续运行的 prompt 里，并在 `agent.trace.log` 里记录。这替代现在 `entrypoint.sh` 里手写的覆盖逻辑。
- Old runs have no `run_meta.json`. They are treated as having all four current protocols, which matches what `entrypoint.sh` injects today. · 旧 run 没有 `run_meta.json`，按"已有现在四个协议"处理，和现在 `entrypoint.sh` 注入的内容一致。

### 4.5 History tools · 历史数据工具

```bash
cd agents/kimi_k3_search
python -m core.history verify  --library ../../data/agent_history/kimi_k3   # every card's evidence link resolves · 检查每张方法卡的证据链接都有效
python -m core.history rebuild --library ../../data/agent_history/kimi_k3 --runs runs
python -m core.history query   --library ../../data/agent_history/kimi_k3 --tag fusion   # list matching cards · 列出匹配的方法卡
```

---

## 5. Can it be reused? · 可以复用吗

Yes, at three levels. · 可以，分三个层次。

### 5.1 A new model in RoofLang (most common) · RoofLang 里的新模型（最常见）

Example: running the same search on `dsv4_pro`. · 例：对 `dsv4_pro` 做同样的搜索。

```bash
cp -r agents/kimi_k3_search agents/dsv4_pro_search
# 1. Edit profile.yaml: model, preset, results, writable files · 修改 profile.yaml：model、preset、results、可写文件
# 2. Edit prompts/AGENTS.md: model-specific facts only · 只改模型相关的事实
# 3. Choose protocols; drop history-transfer-v2 if there is no history yet · 选协议；没有历史数据就去掉 history-transfer-v2
# 4. Point history.library to data/agent_history/dsv4_pro (may start empty) · 指向新的历史目录（可以是空的）
bash agents/dsv4_pro_search/run-agent.sh --dry-run
```

No launcher, Dockerfile or entrypoint changes are needed. · 不需要改 launcher、Dockerfile 或 entrypoint。

### 5.2 A different search goal on the same model · 同一模型的不同搜索目标

Copy the directory the same way, keep `profile.yaml`'s model, and change `prompts/AGENTS.md` and the protocol list. Protocol files can also point into another copy:
同样复制目录，保留 `profile.yaml` 里的 model，改 `prompts/AGENTS.md` 和协议列表。协议文件也可以引用另一个副本里的文件：

```yaml
prompt:
  protocols:
    - ../kimi_k3_search/prompts/protocols/final-batch-replay-v1.md
```

Copies do not share `core/`, so a fix to `core/` must be copied to each. If more copies appear later, `core/` can be promoted to `agents/_core/` without changing any profile.
副本之间不共享 `core/`，修改 `core/` 时需要同步到每个副本。如果以后副本多了，可以把 `core/` 提到 `agents/_core/`，profile 不需要改。

### 5.3 Outside RoofLang · RoofLang 之外

| Component · 组件 | Reusable as-is? · 能直接复用吗 | Notes · 说明 |
|---|---|---|
| Isolated run copy + resume · run 隔离副本 + resume | Yes · 能 | Only assumes a source tree and a list of writable paths · 只要求有源码树和可写路径列表 |
| Mount permission check · 挂载权限检查 | Yes · 能 | Same · 同上 |
| Docker image + Codex/Claude entrypoint | Yes · 能 | Nothing RoofLang-specific · 没有 RoofLang 专用内容 |
| Protocol modules + stage skills · 协议模块 + 阶段 skill | The mechanism yes; content no · 机制能，内容不能 | Write new content for the new domain · 新领域要重写内容 |
| History library (cards, lessons, verify) · 历史库 | Yes · 能 | The card format is generic · 方法卡格式是通用的 |
| `programs/experiments` evaluator · 评估器 | No · 不能 | RoofLang simulator · RoofLang 模拟器专用 |

For example, the SGLang real-GPU agent (`sglang-agent-gpu67-agentx`) could reuse the history library and protocol/skill layout. Its evaluator, GPU queue and noise gate are different and would stay in that project.
例如 SGLang 真机 agent（`sglang-agent-gpu67-agentx`）可以复用历史库和协议/skill 的组织方式，但它的评估器、GPU 队列和噪声门槛不同，留在那个项目里。

Ideas worth bringing back from the SGLang agent into RoofLang profiles: · 值得从 SGLang agent 搬回 RoofLang 的机制：

- **Time ledger and phases / 时间账本与阶段:** explore < 60%, exploit 60–85%, wrap_up > 85%.
- **Ceiling and dev-hours estimates / 上限与开发时间估计:** each proposal states its expected gain and cost, and later sees how its estimates compared with the measured results.
  每个提案写预期收益和成本，之后能看到估计和实测结果的对比。
- **Auto-updated strategy log / 自动更新的策略日志:** one line per strategy tried.
  每试一个策略记一行。

The noise gate is not needed: RoofLang is a deterministic simulator, so repeats give the same number.
噪声门槛用不上：RoofLang 是确定性模拟器，重复运行结果相同。

---

## 6. Tests · 测试

| Test · 测试 | What it checks · 检查内容 | Needs docker? |
|---|---|---|
| `test_profile.py` | `profile.yaml` loads and validates · `profile.yaml` 能加载并通过校验 | No |
| `test_render.py` | Rendered prompt equals a stored snapshot · 渲染出的 prompt 与保存的快照一致 | No |
| `test_dry_run.py` | `--dry-run` lists exactly the profile's writable paths · `--dry-run` 列出的可写路径与 profile 完全一致 | No |
| `test_history.py` | `history verify` passes on a small fixture library · 在小型测试库上 `history verify` 通过 | No |
| `--check-mounts` | Real container permissions · 容器里的实际权限 | Yes (manual) |

The four non-docker tests run in `.github` CI. · 前四个不需要 docker 的测试放进 `.github` CI。

---

## 7. Migration steps · 迁移步骤

Each step leaves the agent runnable. · 每一步完成后 agent 都能正常运行。

1. **Credentials / 凭据** — rotate the key found in `agent.env.example`, blank the file, and add `agent.env` and `*.env` (except `*.env.example`) to `.gitignore`. · 换掉 `agent.env.example` 里的 key，清空该文件，并把 `agent.env` 和 `*.env`（`*.env.example` 除外）加进 `.gitignore`。
2. **Move data / 迁移数据** — move `history/` to `data/agent_history/kimi_k3/`, split the EXP cards into `cards/`, and run `history verify`. · 把 `history/` 移到 `data/agent_history/kimi_k3/`，把 EXP 卡拆进 `cards/`，运行 `history verify`。
3. **Core launcher / 核心 launcher** — write `core/launcher.py` and `profile.yaml`. Check that `--dry-run` produces the same mounts and prompt as today's launcher, then run `--check-mounts` on an old run. · 写 `core/launcher.py` 和 `profile.yaml`。确认 `--dry-run` 产生的挂载和 prompt 与现在的 launcher 一致，再对一个旧 run 做 `--check-mounts`。
4. **Split prompt and skills / 拆分 prompt 和 skill** — the rendered prompt must contain the same rules as the current `AGENTS.md`; compare the two. · 渲染出的 prompt 必须包含和现在 `AGENTS.md` 相同的规则，对比两者。
5. **Add CI tests / 加 CI 测试**, and add `kimi_k3_search/` (without `runs/` and `agent.env`) to git. · 并把 `kimi_k3_search/`（不含 `runs/` 和 `agent.env`）加进 git。

Not decided yet · 尚未决定：

- where the 709 MB history data should live long term (local disk, shared storage, or Git LFS) · 709 MB 的历史数据长期放在哪里（本地盘、共享存储或 Git LFS）
