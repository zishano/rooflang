# 自主优化历史索引

快照时间：2026-11-05T01:29:52.053772+00:00

先独立探索，再按 OPTIMIZATION_SKELETON.md 验证历史；历史收益不代表当前收益。
lessons.jsonl 保留经验卡及失败/待测事件，runs.json 给出各 run 摘要。
manifest.jsonl 将原仓库路径映射到本快照；所有已迁移文件有 SHA256。
容器 /workspace/artifacts/X 按所属 run 解析为 candidates/<run>/artifacts/X；
/workspace/rooflang/X 解析为 candidates/<run>/rooflang/X。不得跨 run 猜路径。
EXCLUDED 或无映射代表证据未迁移，不得用摘要冒充原始证据。
本库用于经验迁移，不是原运行会话的完整恢复镜像；未经检查不得删除原 run。

| Run | 已验证文件 | 源文件变化 | 摘要 |
|---|---:|---:|---|
| run-20261030T054931Z-t8g0x2 | 184 | 0 | [SUMMARY](candidates/run-20261030T054931Z-t8g0x2/SUMMARY.json) |
| run-20261030T055017Z-fzweyy | 184 | 0 | [SUMMARY](candidates/run-20261030T055017Z-fzweyy/SUMMARY.json) |
| run-20261030T055326Z-4RmZ96 | 226 | 0 | [SUMMARY](candidates/run-20261030T055326Z-4RmZ96/SUMMARY.json) |
| run-20261030T063328Z-76ersD | 190 | 0 | [SUMMARY](candidates/run-20261030T063328Z-76ersD/SUMMARY.json) |
| run-20261030T070927Z-Ritmyi | 227 | 0 | [SUMMARY](candidates/run-20261030T070927Z-Ritmyi/SUMMARY.json) |
| run-20261030T075415Z-Rx4mPn | 219 | 0 | [SUMMARY](candidates/run-20261030T075415Z-Rx4mPn/SUMMARY.json) |
| run-20261030T090845Z-avVYhr | 325 | 0 | [SUMMARY](candidates/run-20261030T090845Z-avVYhr/SUMMARY.json) |
| run-20261103T020810Z-YRJhu3 | 278 | 0 | [SUMMARY](candidates/run-20261103T020810Z-YRJhu3/SUMMARY.json) |
| run-20261103T062515Z-OZ65MN | 298 | 0 | [SUMMARY](candidates/run-20261103T062515Z-OZ65MN/SUMMARY.json) |
| run-20261103T120710Z-Ppf66L | 2270 | 0 | [SUMMARY](candidates/run-20261103T120710Z-Ppf66L/SUMMARY.json) |
| run-20261028T061101Z-uUuxRM | 2449 | 0 | [SUMMARY](candidates/run-20261028T061101Z-uUuxRM/SUMMARY.json) |
