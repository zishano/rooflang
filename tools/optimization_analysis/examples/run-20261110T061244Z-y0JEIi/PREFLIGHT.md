# 新 run 证据检查

- 来源：`/mnt/nvme1n1/data/lmk/PROJECT/TEST2/results/runs_kimi_k3_search_1111/run-20261110T061244Z-y0JEIi`
- 本次只读取文件，没有重放仿真。
- 匹配表行数：2424；不是唯一有效用例数。
- 缺失项：清单文件均存在

下一步按工具包 AGENTS.md 核验冻结版本、完整源码/补丁、raw 行、配置及评价口径。sample_pairs.csv 仅筛选 decode-8k 的 B1/B8/B16，包含不同策略及无效行，不能直接求最高收益。inventory.json 的 freeze 仅复制声明，并未独立验证其中哈希。
