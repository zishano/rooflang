# RoofLang 本地仿真与 Agent 优化

RoofLang 在本地估算大模型推理的延迟、吞吐量和显存占用。假设 8 张 GB300 同时处理 8 个 Kimi-K3 请求，你可以先看每个请求生成下一个 token 要多久，再比较几种现有的并行配置。整个过程不需要 GPU、模型权重或外部模型服务。

如果想试试新的分工，你可以让 Agent 在代码副本里调整每张卡负责的计算，再用同一组请求仿真，看看用户的等待时间有没有缩短，每张卡的吞吐量有没有提高。

| 用法 | 能做什么 | 脚本入口 |
| --- | --- | --- |
| 单次仿真 | 估算生成下一个 token 的耗时 | [run_kimik3.sh](run_kimik3.sh) |
| 本地配置搜索 | 用同一批请求比较多种现有配置 | [run_kimik3_pareto.sh](run_kimik3_pareto.sh) |
| 原有通用 Agent | 调整计算和数据在各卡上的分布，只修改模型的 `optimization.py` 和实验代码 | [run_kimik3_agent_original.sh](run_kimik3_agent_original.sh) |
| Kimi-K3 专用 Agent | 调整注意力计算的切分方式和卡间通信，比较计算与通信理想重叠时的吞吐量 | [run_kimik3_agent.sh](run_kimik3_agent.sh) |
| 新架构 Agent | 重新划分 GPU 组，尝试让多批请求交错执行 | [run_kimik3_agent_arch.sh](run_kimik3_agent_arch.sh) |
| 分阶段 Hybrid Agent | 搜索混合并行配置，也可修改实现。分别按输出完成和状态更新完成的时间比较吞吐量 | [独立启动脚本](agents/kimi_k3_hybrid_search/run-agent.sh) |

分阶段任务目前无法直接启动。当前分支的源码与 04B 冻结版不匹配，也缺少配套验收数据。

`rooflang` 分支已有单次仿真、本地搜索和通用 Agent。`lmk_dev` 新增了表中最后三个任务和 Kimi-K3 快捷脚本。三个 `run_kimik3_agent*.sh` 都依赖仓库里没有的旧结果，首次运行请用下文的命令指定自己的结果目录。

`run_kimik3_pareto_agent.sh` 只做本地搜索。`run_dsv4_flash.sh` 会启动通用 Agent。

## 在本地运行 RoofLang

请在同一个 Bash 终端里运行下面的命令。最后一行只跑一次仿真，可以跳过。

```bash
git clone -b lmk_dev https://github.com/zishano/rooflang.git
cd rooflang
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
bash run_kimik3.sh
```

终端里的 `decode` 显示这批请求各生成一个 token 的预计耗时。RoofLang 把仿真记录保存到仓库根目录的 `kimi_k3_decode_GB300Cluster8GPU.json`。

下面的命令新建结果目录，用 8K 上下文和 8 个请求比较常规并行（`legacy`）和混合并行（`hybrid`）。

```bash
mkdir -p results
BASE=$(mktemp -d "$PWD/results/kimi-base.XXXXXX")
WORKERS=1 bash run_kimik3_pareto.sh \
  --workloads decode-8k --pp-degrees 1 --max-batch-size 8 \
  --hybrid-batch-sizes 8 --dcp-degrees 1 8 \
  --output-dir "${BASE:?未能创建结果目录}"
printf '%s\n' "$BASE"
```

你可以在 `$BASE/all_points.csv` 里比较 `status` 为 `ok` 的配置。`legacy` 中 `cp=1` 的那一行对应上面的单次仿真。只做本地比较时，你不需要 Docker 或外部模型服务。

## 用自己的仿真结果启动 Agent

Agent 用 `$BASE/raw_results.jsonl` 做对照，单次仿真的 JSON 文件不能代替它。如果你已有同版本的搜索结果，把 `BASE` 设为 `raw_results.jsonl` 所在目录即可。启动前请确认至少有一条记录的 `status` 为 `ok`。

这次小范围搜索只提供初始结果。通用和新架构任务读取全部记录，包括失败记录。新架构任务还会为排队和调度单独做对照实验。Kimi-K3 专用任务只复用兼容的混合并行结果，还会补跑其他负载。

你需要安装 Docker 和 rsync，在仓库外的 `$HOME/.config/rooflang/agent.env` 中写入 `OPENAI_API_KEY=你的密钥`。使用自定义网关时，另起一行填写 `OPENAI_BASE_URL=网关地址`。

默认镜像用 Codex 执行任务，没有安装 Claude Code。Codex 会调用外部模型服务，可能发送项目代码并产生费用。启动脚本也会复制 Git 忽略的文件，请在不含敏感文件的仓库里运行。

切换任务时，只需替换 `TASK` 的值。你可以用 `--agent-model 模型名` 指定 Codex 使用的模型。首次运行 Kimi-K3 专用任务时，可以先用 `WORKERS=1` 降低仿真并发。

```bash
# TASK=find_pareto_frontier  # 原有通用 Agent
# TASK=find_new_arch         # 新架构 Agent
TASK=kimi_k3_search          # Kimi-K3 专用 Agent
WORKERS=1 bash "agents/$TASK/run-agent.sh" \
  --agent codex --model kimi_k3 --preset gb300 \
  --results "${BASE:?请先生成或指定基线目录}" \
  --env-file "$HOME/.config/rooflang/agent.env" \
  --image "rooflang-$TASK:local" --build
```

Agent 不会自动合并副本里的代码。Kimi-K3 专用任务可以直接更新原仓库的 `agents/kimi_k3_search/OPTIMIZATION_SKELETON.md`。

## 对比修改前后的结果

每次运行的目录是 `agents/<任务目录>/runs/run-*/`。其中，`agent.trace.log` 记录运行过程，`rooflang/` 保存代码副本，`artifacts/` 保存实验结果。

你可以选出卡数、上下文长度和请求数都相同的记录，比较原方案和各个 Agent 方案的单步耗时（`latency_ms`）和每卡吞吐量（`tokens_per_s_gpu`）。计算和通信理想重叠时的估算值（`overlapped`）与包含排队时间的调度结果要分开比较。

<details>
<summary>把本地搜索和一次 Agent 运行的结果画在同一张图上</summary>

把 `OPT` 设为 Agent 生成的 `raw_results.jsonl` 所在目录。脚本只用双方都有的配置（`case_id` 相同）绘制优化前后的吞吐量曲线，把图片保存在 `$OPT/comparison/`。

```bash
bash compare_kimik3_agent_pareto.sh \
  --baseline "${BASE:?请指定本地搜索目录}" --optimized "${OPT:?请指定 Agent 结果目录}" \
  --workload decode-8k --timing original --common-cases \
  --output-dir "$OPT/comparison"
```

</details>
