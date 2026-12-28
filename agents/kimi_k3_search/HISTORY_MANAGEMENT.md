# 历史经验管理与清理前检查

入口：[history/INDEX.md](history/INDEX.md)。本次保留了10个 kimi_k3_search run，
以及规则显式引用的 legacy run `run-20261028T061101Z-uUuxRM` 的精简证据。
未删除、移动任何原 run，未启动优化 Agent 或仿真。

## AGENTS.md 要求与归档对应关系

| 历史信息 | 新位置（相对 history/） |
|---|---|
| 经验方法、适用条件、失败及迁移事件 | lessons.jsonl；candidates/shared_rules/OPTIMIZATION_SKELETON.md |
| 任务规则与协议 | candidates/<run>/task/；artifacts/protocol 等原文件 |
| 假设、父版本、回退、未完成项 | candidates/<run>/artifacts/ 下 ledger、feedback、handoff、coverage 等 |
| 初始/候选快照、补丁、hash | artifacts/ 下原有源码档案；rooflang/ 下捕获时源码 |
| 分片、权重、状态、通信与验证 | artifacts/ 下各候选 manifest、audit、测试日志 |
| 原始性能结果 | artifacts/evaluations/ 等原路径及 rooflang/results/ 内 raw_results.jsonl |
| 三类配对表 | comparisons/<run>/baseline_comparison.csv；artifacts/ 下原始报告 |
| 小型逐层/设备/算子类型汇总 | artifacts/dense_feedback/ 中已迁移文件 |
| 路径映射和完整性 | manifest.jsonl、validation.json、independent_validation.json |

不能拿捕获时 rooflang/ 源码冒充任意历史候选或初始源码；只有有对应hash和来源的
快照/补丁可以用于重建。摘要峰值不等于最终验收，失败和待测结果不能转换成成功经验。

## 检查结果

快照时间为 validation.json 中 recorded captured_at（2026-11-05）。
历史库约709MiB，6,854个文件条目，4,341份唯一内容，396条经验/事件。
相同内容只在新归档内部硬链接，不连接可变的原 run 文件。
独立检查哈希无错误；530处配对表原始JSONL行引用及吞吐/延迟字段可仅靠历史库核对，
无引用错误。该检查不等于全部自然语言链接或候选数值正确性重新认证。

## 后续使用与启动器

先独立探索，再按 history/INDEX.md、lessons.jsonl 检索经验及候选证据。
容器 /workspace/artifacts/X 按所属run解析到 candidates/<run>/artifacts/X；
/workspace/rooflang/X 对应 candidates/<run>/rooflang/X，严禁跨run猜同名候选。
共享经验仍按锁协议追加 OPTIMIZATION_SKELETON.md；历史库为只读快照，不自动同步活动run。

启动器排除 agents/*/runs/、history/、archives/ 的递归源码复制，减少新run重复占用。
history/ 通过只读挂载提供；已有三个历史路径优先用原run，原目录被批准清理后才回退
到精简归档 artifacts 和 rooflang/programs。缺失的trace不能通过此回退恢复。
现有运行容器与旧task快照不修改。已做shell/Python语法检查，未执行Docker挂载实测。

## 暂不能直接删除全部runs

manifest.jsonl 的 EXCLUDED 条目逐项记录原路径、字节数和排除原因。
约51.0GB逻辑数据未迁移：约27.8GB大型逐算子明细，约23.2GB嵌套历史/生成数据，
另有私有配置和图像等；该数字不是整个runs可释放空间，也不代表全部可安全删除。

- 活动或计划resume的run必须保留；本库不支持完整Agent会话恢复。
- 要继续做时间线分析，先把所需profile/trace保存到其他磁盘的archives。
- 已结束run若只需经验迁移，先确认关键基线/候选源码、结果、验证和证据齐备，
  接受失去未迁移trace及原会话恢复能力后，由用户批准具体清理目录。
- 根目录agent.trace.log、nohup.log、performance_report*等非task/artifacts/rooflang/
  内容不在本次完整覆盖范围，删除前单独评估。
- 活动run新增记录未包含在旧快照，删除前须重新截取一致快照。
- 被排除的文件和原本就缺失的候选源码只能标unavailable，不能凭摘要伪造。

## 维护命令

```bash
python3 agents/kimi_k3_search/rebuild_history.py --output /path/to/new-history-snapshot
python3 agents/kimi_k3_search/verify_history.py --history /path/to/new-history-snapshot
```

输出目录必须不存在；工具不覆盖旧快照、不删除源文件。验证后由维护者安排切换，
不要改写正在被容器只读挂载的快照。脚本会排除私有配置、二进制、大型明细以及
超过128MiB的文件，必须复核排除清单。archives/目前只有预留说明，没有完整run压缩包。
