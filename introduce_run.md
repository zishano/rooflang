# 用 RoofLang 和 Agent 优化大模型推理

RoofLang 让编程 Agent 根据仿真结果改进大模型的推理方案。拿 Kimi-K3 来说，假设用 8 张 GB300 同时处理 8 个请求，Codex 会先看原方案里哪些步骤最耗时，再到代码副本里调整这 8 张卡的分工。

修改后，Codex 会用同一组请求重新仿真，比较用户等下一个 token 的时间和每张卡每秒能生成的 token 数。RoofLang 在本地估算这些数值，不需要 GPU，也不用下载模型权重。

## 准备仿真基线

你可以在同一个 Bash 终端里依次运行下面的命令。本地仿真不调用外部模型服务。

```bash
git clone -b lmk_dev https://github.com/zishano/rooflang.git
cd rooflang
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Codex 用原方案的仿真结果做对照。如果你已有同一版本生成的 `raw_results.jsonl`，把 `BASE` 设为文件所在的目录，就可以跳过下面这段命令。

<details>
<summary>首次使用时展开，在新目录里生成两组基线</summary>

两次仿真都用 8K 上下文，只把解码上下文并行度（DCP）分别设为 1 和 8。

```bash
mkdir -p results
BASE=$(mktemp -d "$PWD/results/kimi-base.XXXXXX")
PYTHONPATH="$PWD/.." .venv/bin/python \
  -m rooflang.programs.experiments.find_pareto_frontier \
  --model kimi_k3 --hardware gb300 --gpu-counts 8 \
  --workloads decode-8k --parallel-families hybrid --pp-degrees 1 \
  --attn-tp-degrees 8 --dcp-degrees 1 8 --hybrid-batch-sizes 8 \
  --workers 1 --output-dir "${BASE:?未能创建结果目录}"
printf '%s\n' "$BASE"
```

</details>

启动 Codex 前，请确认 `$BASE/raw_results.jsonl` 里有 `status` 为 `ok` 的记录。

## 启动 Codex

你需要安装 Docker 和 rsync，在仓库外创建 `$HOME/.config/rooflang/agent.env`，写入 `OPENAI_API_KEY=你的密钥`。如果你使用自定义网关，另起一行填写 `OPENAI_BASE_URL=网关地址`。你可以在命令末尾加上 `--agent-model 模型名`，指定 Codex 使用的模型。

Codex 会调用外部模型服务，可能把代码发给服务商并产生费用。启动脚本也会复制 Git 忽略的文件，请在不含敏感文件的仓库里运行。

Codex 不会自动合并副本里的改动，但可以直接更新原仓库的 `agents/kimi_k3_search/OPTIMIZATION_SKELETON.md`。

```bash
WORKERS=1 bash agents/kimi_k3_search/run-agent.sh \
  --agent codex --model kimi_k3 --preset gb300 \
  --results "${BASE:?请先生成或指定基线目录}" \
  --env-file "$HOME/.config/rooflang/agent.env" \
  --image rooflang-kimi-k3:local --build
```

## 查看优化结果

启动脚本会打印本次运行的目录 `agents/kimi_k3_search/runs/run-*/`。其中，`agent.trace.log` 记录运行过程，`rooflang/` 保存 Codex 修改后的代码。

等 Codex 写好对比报告 `artifacts/baseline_comparison.md`，你可以对照请求数和上下文长度相同的记录，看看修改后用户的等待时间有没有缩短，每张卡的吞吐量有没有提高。

如果只想估算一次解码的耗时，安装依赖后运行 `bash run_kimik3.sh` 即可。这个脚本生成的 JSON 记录不能用作 Agent 的基线。
