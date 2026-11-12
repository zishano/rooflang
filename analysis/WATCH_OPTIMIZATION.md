# 通用自主优化监控

入口：`bash analysis/watch_optimization.sh ACTION [参数]`，ACTION为start/status/stop/once。
脚本顶部已提供可编辑配置区：RUN_DIR、BASELINE、REPORT_DIR、INTERVAL、TOP、AGENT_PID。
默认填入run-20261109T024602Z-RBZxbN及其基线，修改后可以直接执行`bash analysis/watch_optimization.sh start`。
对应的status/stop/once也可以不带参数。AGENT_PID留空时不会随Agent退出自动停止。
REPORT_DIR默认根据配置区RUN_DIR的目录名生成；命令行参数优先于配置区，但命令行更换run时也应指定新的output-dir。
原`analysis/run_watch_20261109/watch.sh`保留，仍用于原来固定run；新run请用通用入口。

| 参数 | 含义 | 默认 |
|---|---|---|
| --run-dir | 目标自主优化run目录 | start/once必填 |
| --baseline | 基线JSONL文件，或包含raw_results.jsonl的目录 | start/once必填 |
| --pid | 被监控进程的PID，退出后自动停止 | 不填则一直监控，需stop |
| --interval | 检查间隔秒数 | 900 |
| --output-dir | 监控报告与日志目录 | analysis/optimization_monitors/<run目录名> |
| --artifacts-dir | 结果扫描根目录 | <run-dir>/artifacts |
| --result-glob | 相对扫描根目录的匹配规则，可重复传入 | *.jsonl、**/raw_results.jsonl |
| --baseline-glob | 优先采用的未修改版本复测文件规则；传空字符串可禁用 | untouched_*.jsonl |
| --top | 报告展示的最高收益记录数量 | 20 |

## 新run示例

将RUN_DIR、BASELINE和AGENT_PID替换为实际值。路径相对于当前终端目录解释。

```bash
bash analysis/watch_optimization.sh start \
  --run-dir "$RUN_DIR" \
  --baseline "$BASELINE" \
  --pid "$AGENT_PID" \
  --interval 900 \
  --output-dir analysis/optimization_monitors/my_new_run

bash analysis/watch_optimization.sh status --output-dir analysis/optimization_monitors/my_new_run
bash analysis/watch_optimization.sh stop --output-dir analysis/optimization_monitors/my_new_run
```

单次分析已结束的run：把start改成once，不需要PID。不提供--pid的start不会因程序结束而退出，需手动stop。
如数据在`artifacts/evaluations/trial/records.jsonl`，添加`--result-glob '**/records.jsonl'`。
自定义result-glob会替换默认规则，需要多种时重复指定。自定义artifacts-dir用来适配其他目录布局。

## 报告与边界

`LATEST.md`最新报告；`latest.json`完整结构化结果；`observations.jsonl`历史检查；`monitor.log`程序日志。
同一输出目录使用文件锁防止重复启动；不同run/基线/扫描规则不能混写同一目录，请指定新输出目录。
停止时核对进程启动时间和命令，避免PID重用；只停止监控，不停止目标程序。
被监控PID应代表整个运行生命周期。不要使用短暂子进程的PID；不确定时省略PID。

这不是任意软件的性能监控器：输入须为Rooflang格式的扁平JSONL记录，包括完整工作负载与并行参数、status、contract、显存可行性、overlapped吞吐和Original延迟。
只对同配置进行配对，基线冲突、数据缺失、OOM及不符合契约/显存条件的记录不计加速百分比，跳过原因会计数。
支持多个run并行监控，但每个run应使用独立输出目录。
明确的`候选名_rejected*`文件用于排除被拒绝候选；这是原run的命名约定，其他run若采用不同命名需要人工核对验证记录。
报告排名仍是观测值，不代表完整验证后的最终最佳；临时覆盖代码可能没有独立源码指纹，需检查实际候选证据。
监控只读已有结果，不运行仿真，不修改Agent，不提供聊天/邮件主动推送。历史检查会追加占用磁盘空间。

修改检查间隔或top：stop后用新参数start。已有PID方式固定run的旧入口仍可使用。

验证：`python3 analysis/test_watch_optimization.py`使用临时合成数据检查配对、冲突基线、扫描规则、报告隔离和启动/停止，不启动真实优化。
