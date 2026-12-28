# RoofLang 上手指南

RoofLang 用模型结构和硬件参数预测大模型推理的延迟、吞吐和显存占用。先跑一次本地仿真，再比较并行配置。只有想让外部编码模型尝试改进实现时，才需要启动 Agent。

## 1. 安装并运行一次仿真

在 `lmk_dev` 分支的仓库根目录（目录名 `rooflang`）打开 Bash。以下命令在同一终端执行，推荐 Python 3.12。普通仿真无需模型权重、真实 GPU、Docker 或 API 密钥。

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
export ROOFLANG_PYTHON="$PWD/.venv/bin/python"
export PYTHONPATH="$(dirname "$PWD")"

bash run.sh --model dsv4_flash --hardware H200Cluster1Node \
  --stage decode --batch-size 8 --cp 1 --dp 8 --ep 8 --pp-partition 43
```

最后一条也可用 `bash run_dsv4_flash_h200_decode.sh` 代替。它模拟 8 张 H200 对 8 个请求各解码一个 token。终端会显示模拟耗时（µs 和 ms），缓存预加载时间单列。根目录生成 `dsv4_flash_decode_H200Cluster1Node.json`，可用 Perfetto 查看。文件可能很大，同模型、阶段和硬件再次运行会覆盖它。

`bash run.sh --help` 可查参数。`--hardware` 和 `--stage` 必填，`prefill` 处理输入前缀，`decode` 模拟单步解码。想看 Kimi-K3 在 8 张 GB300 上的单步结果，可运行 `bash run_kimik3.sh`。

## 2. 新建一份本地搜索基线

先固定 Kimi-K3、GB300×8、8k 上下文和批量 8，只比较 DCP 1 和 8。第一条 Python 命令预览两个配置，第二条执行仿真。每次新建目录，避免混入旧版本结果。

```bash
mkdir -p results
BASE=$(mktemp -d "$PWD/results/kimi-base.XXXXXX")
args=(--model kimi_k3 --hardware gb300 --gpu-counts 8
      --parallel-families hybrid --workloads decode-8k --pp-degrees 1
      --attn-tp-degrees 8 --dcp-degrees 1 8 --hybrid-batch-sizes 8
      --workers 1 --output-dir "${BASE:?未创建基线目录}")
"$ROOFLANG_PYTHON" -m rooflang.programs.experiments.find_pareto_frontier "${args[@]}" --dry-run
"$ROOFLANG_PYTHON" -m rooflang.programs.experiments.find_pareto_frontier "${args[@]}"
printf '基线目录 %s\n' "$BASE"
```

- 先看 `$BASE/raw_results.jsonl`，`ok` 表示成功，`oom` 表示超出模拟容量，`error` 或 `worker_error` 需检查错误信息。确认有成功结果后再交给 Agent。
- `all_points.csv` 汇总全部点，`pareto_frontier.csv` 和 PNG 展示每用户与每卡吞吐的权衡。比较时保持计时口径一致，`overlapped` 是理想重叠估算。
- 可调整 `--workloads` 和 `--hybrid-batch-sizes` 扩大基线。两点示例只用于入门，Agent 可能补跑更多配置。旧 `results/kimi_k3_gb300_8gpu_hybrid_v5_pareto` 不随仓库提供，源码指纹不匹配时请另建目录。

## 3. 按需启动外部 Agent

Agent 会在运行副本里修改允许的文件、调用仿真器并比较基线。需要可用的 Docker、rsync、网络和外部模型服务权限。**正式运行可能发送代码给服务商并持续产生费用。** 请先检查服务预算和主机资源，在无敏感文件的干净克隆中运行。启动器会复制工作树，Git 忽略规则不能阻止复制。

在仓库外准备 Docker 环境文件，例如 `$HOME/.config/rooflang/agent.env`，按服务填写 `OPENAI_API_KEY`，自定义网关还需 `OPENAI_BASE_URL`。示例沿用上一步的 `BASE`，也可将它设为自己已有的、包含 `raw_results.jsonl` 的匹配目录。

```bash
RUNTIME_ENV="$HOME/.config/rooflang/agent.env"
AGENT_DIR=kimi_k3_search
WORKERS=1 bash "agents/$AGENT_DIR/run-agent.sh" \
  --agent codex --model kimi_k3 --preset gb300 \
  --results "${BASE:?请先生成或指定基线目录}" --env-file "$RUNTIME_ENV" \
  --image "rooflang-$AGENT_DIR:local" --build
```

`--model` 选择待仿真的模型，可追加 `--agent-model` 和服务支持的模型名指定编码模型。Kimi 专用入口默认 `WORKERS=128`，示例降到 1，只限制仿真并发。若先检查挂载，在上面命令末尾加 `--check-mounts`，仍会创建副本并可能联网构建镜像，但不会调用模型。

| 根目录快捷脚本 | 用途 | 上方命令的 `AGENT_DIR` |
|---|---|---|
| `run_kimik3_agent.sh` | Kimi 混合并行的实现与策略优化 | `kimi_k3_search` |
| `run_kimik3_agent_original.sh` | 通用 Pareto 优化，侧重模型放置和搜索 | `find_pareto_frontier` |
| `run_kimik3_agent_arch.sh` | 探索新并行结构和调度方案 | `find_new_arch` |

这三个快捷脚本预设了旧 v5 路径和编码模型，不转发额外参数。自选基线时用上方命令并修改 `AGENT_DIR`，`WORKERS` 和 `--check-mounts` 的说明仅适用于 Kimi 专用入口。

- **`run_kimik3_pareto_agent.sh` 只做本地搜索**，默认跑 32k、64k、128k 的 legacy 配置。`run_kimik3_pareto.sh` 默认搜索 8k、16k 的 legacy 和 hybrid 配置。两者未限制批量时会翻倍搜索到容量边界。
- `run_dsv4_flash.sh` 会启动外部 Agent。只做 Flash 单次仿真请用第 1 节的命令。
- 默认在 `agents/<AGENT_DIR>/runs/run-*/` 查看 `agent.trace.log`、`artifacts/` 和 `rooflang/` 副本。Kimi 专用入口还允许写入宿主仓库的 `agents/kimi_k3_search/OPTIMIZATION_SKELETON.md`。运行副本中的代码改动不会自动合回项目。
