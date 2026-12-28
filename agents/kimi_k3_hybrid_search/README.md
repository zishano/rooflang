# Kimi-K3 Hybrid 第五阶段自主搜索

独立于 `agents/find_pareto_frontier`，复用其隔离副本、Docker、任务注入和日志保留方式。任务见 [AGENTS.md](AGENTS.md)。本目录的创建和验证没有启动自主搜索。

## 搜索边界

本Agent只搜索hybrid并行族，不生成或运行legacy候选。搜索范围不锁定单一batch、context或PP：Agent先审计历史hybrid结果与当前支持的配置，再提出本轮范围；GB300×8、B128、decode-8k、PP1/EP8/DCP1及其ADP/ATP拆分只是可选起点。Agent可根据反馈扩展到其他合法batch、context、PP/EP/ADP/ATP/DCP组合。小空间枚举，大空间分批搜索，每批利用结果决定下一步。

源码基线、任务和历史数据只读。运行副本中，仅 hybrid.py、optimization.py、dcp.py、mla_parallel.py、kda_tp.py、hybrid_optimizations/ 和 `programs/experiments/` 挂载为可写；Kimi模型定义、config及contract仍通过只读父目录保护，Codex任务进一步按白名单限制改动。允许调优hybrid图/放置和实验搜索实现，但不能改模型定义、校验器、硬件、基础计费规则或指标语义。宿主仓库不被容器修改。

`preflight.py` 首次准备时核验第四阶段04B基线指纹；恢复时允许白名单路径变化，并拒绝白名单外的源码漂移。源码改动后每个fingerprint必须用独立评估目录，不能混合不同源码版本的JSONL。旧历史数据不是可直接恢复的缓存。Agent须在运行前登记预算，再分批执行、记录失败和重复成本并复核；启动器不强制全局实验预算。

## 使用

从仓库根目录运行，先只准备（需要 Python3、rsync，不需要 Docker）：

```bash
agents/kimi_k3_hybrid_search/run-agent.sh \
  --results results/kimi_k3_hybrid_audit_v1_smoke \
  --prepare-only
```

保存输出的 `run-...` 路径，检查 `task/AGENTS.md` 和 `artifacts/frozen_manifest.json`。随后配置凭据：

```bash
cp agents/kimi_k3_hybrid_search/agent.env.example agents/kimi_k3_hybrid_search/agent.env
```

手动填写 env 文件。真正启动时才运行下列命令，并把占位路径替换为上一步的实际路径：

```bash
agents/kimi_k3_hybrid_search/run-agent.sh \
  --results results/kimi_k3_hybrid_audit_v1_smoke \
  --env-file agents/kimi_k3_hybrid_search/agent.env \
  --resume-dir agents/kimi_k3_hybrid_search/runs/run-实际目录
```

首次启动会构建独立镜像 `rooflang-kimi-hybrid-search:latest`，需要 Docker 和安装依赖的网络。可用 `--agent-model NAME` 指定服务模型。容器启动时不自动更新Codex；重建镜像可能改变CLI和依赖版本，跨运行比较应记录镜像ID。启动器不继承宿主CLI配置，服务配置应显式放在env文件中。

结果在运行目录 `artifacts/`，终端记录在 `agent.trace.log`。恢复使用同一个 `--resume-dir`，不能清空预算后重跑。恢复时工具会核验白名单外文件仍与04B基线一致；不得改写基线manifest绕过检查。每个源码版本的仿真结果需单独留档，并注明被改动的文件和评价器语义审计。

验收优先检查 `protocol.json`、`hypothesis_ledger.jsonl`、原始结果、两套Pareto、`comparison.md`、`budget.json`、`handoff.json`。区分闭环跑通、仿真性能改善和Agent有效性证据；没有收益也是合法结论。
