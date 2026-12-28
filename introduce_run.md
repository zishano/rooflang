# RoofLang

RoofLang 在本地模拟大模型推理。拿 Kimi-K3 来说，假设 8 张 GB300 同时处理 8 个请求，跑一次仿真就能估算每位用户要等多久才能收到下一个 token，以及每张卡要用多少显存。

同样是这 8 张卡，计算任务可以有不同的分法。你可以用 RoofLang 比较几种并行方案，也可以让 Codex 在代码副本里修改方案，再用同一组请求跑一次仿真，看看速度有没有提高。

## 跑一次 Kimi-K3 仿真

这个例子用 Python 3.12 就能跑，不需要 GPU，也不用下载模型权重。

```bash
git clone -b lmk_dev https://github.com/zishano/rooflang.git
cd rooflang
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
bash run_kimik3.sh
```

终端里的 `decode` 显示这一批请求各生成一个 token 预计需要多少毫秒。`KV preload` 单独计算加载历史缓存的时间。

RoofLang 把仿真记录保存到仓库根目录的 `kimi_k3_decode_GB300Cluster8GPU.json`。在 `otherData.peak_memory` 里，名称含 `hbm3e` 的条目记录了每张卡的显存峰值，单位是字节。再次运行这个脚本会覆盖同名文件。

## 比较并行方案

如果你对生成速度有要求，可以先挑出每位用户每秒收到的 token 数达标的方案，再比较每张卡每秒能生成多少个 token。

<details>
<summary>在本地比较两种配置</summary>

你可以在同一个 Bash 终端里继续运行下面的命令。两次仿真都用 8K 上下文，只把解码上下文并行度（DCP）分别设为 1 和 8。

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

最后一条命令会打印新目录的路径。你可以在 `$BASE/all_points.csv` 里比较 `status` 为 `ok` 的结果。`tokens_per_s_user` 表示每位用户每秒收到的 token 数，`tokens_per_s_gpu` 表示每张卡平均每秒生成的 token 数。

</details>

<details>
<summary>让 Codex 根据仿真结果尝试优化</summary>

前面的本地仿真不调用外部服务。Codex 会联网调用模型服务，可能把代码发给服务商并产生费用。

你需要安装 Docker 和 rsync，并在仓库外的 `$HOME/.config/rooflang/agent.env` 中写入 `OPENAI_API_KEY=你的密钥`。如果你使用自定义网关，另起一行填写 `OPENAI_BASE_URL=网关地址`。启动脚本也会复制 Git 忽略的文件，请在不含敏感文件的仓库里运行。

上一步仿真成功后，你可以用 `--results` 直接指定新建的基线目录 `$BASE`。如果你已有同一版本的仿真结果，把 `BASE` 设为包含 `raw_results.jsonl` 的目录即可。

```bash
WORKERS=1 bash agents/kimi_k3_search/run-agent.sh \
  --agent codex --model kimi_k3 --preset gb300 \
  --results "${BASE:?请先生成或指定基线目录}" \
  --env-file "$HOME/.config/rooflang/agent.env" \
  --image rooflang-kimi-k3:local --build
```

如果服务商不支持 Codex 的默认模型，你可以在命令末尾加上 `--agent-model 模型名`。

Codex 不会自动合并副本里的代码，但可以直接修改原仓库的 `agents/kimi_k3_search/OPTIMIZATION_SKELETON.md`。每次运行的日志 `agent.trace.log`、结果目录 `artifacts/` 和代码副本 `rooflang/` 都在 `agents/kimi_k3_search/runs/run-*/` 下。

</details>
