# Kimi-K3 性能曲线绘图工具

整理自 20261106 两个结果目录，包含 4 个原始 Matplotlib 绘图脚本、统一入口和输入清单。仅重新绘图，不运行模拟器。原始脚本与所需数据的 SHA256 见 `SOURCE_MANIFEST.json`。

**公开分支仅提供脚本和清单。** 复现 20261106 INITIAL/P39 图表前，请按下方“数据与绘图规则”补齐原始输入。需要生成自己的对照曲线时，参见 [TP/DCP 批量曲线](../TP_DCP_BATCH_CURVES.md)。

## 使用

在本目录执行（Python 3，依赖 Matplotlib；验证环境版本为 3.11.2）：

```bash
python3 -m pip install -r requirements.txt  # 已安装时跳过
python3 plot.py
```

默认生成到 `outputs/`，共 13 张 PNG 及对应 13 份 PDF，同时生成各脚本的 CSV、校验 JSON 和说明。输出目录必须尚不存在，重复运行请指定新目录：

```bash
python3 plot.py --view all --output-dir /tmp/kimi-k3-figures-new
python3 plot.py --view three --output-dir /tmp/kimi-k3-three-new
```

| --view | 原始脚本（位于 bundled/ 下） | 输出 |
|---|---|---|
| standard | decode8k_20strategies/generate_plots.py | INITIAL、P39 各一张 2×2 子图，20 种策略 |
| axes | decode8k_20strategies/adjust_axes.py | 双对数坐标和 batch≤32 放大，各两张 |
| grouped | decode8k_20strategies/grouped_before_after/generate.py | 3×2 子图，20 种策略优化前后共 40 条线 |
| three | tp8_dcp_three_curves/generate_curves.py | 8k/16k/32k/64k/128k 五张三线图及总览 |
| all | 以上全部 | 13 张图，每张 PNG/PDF 两种格式 |

统一入口先验证文件哈希，再将脚本和证据复制到新的输出目录运行。因此原始 bundled/ 不会被绘图过程改写，输出目录也可独立复现。

## 数据与绘图规则

- 横轴：`tokens_per_s_user_overlapped`；纵轴：`tokens_per_s_gpu_overlapped`。数字标记为 batch。
- 每条线固定外部策略，按 batch 递增连线；不做 Pareto 筛选，不插值或外推。
- 状态不是 ok、contract 不是 PASS、overlapped 显存不可行或指标无效的点跳过并断线。
- 20 策略图固定 GB300×8、decode-8k、PP1/2/4/8，从合法 ADP 起点按 batch 翻倍至 1024。
- 三线图固定 PP1、EP8、ADP1、ATP8，对比 INITIAL DCP1、INITIAL DCP8、P39 DCP8；从 B1 翻倍至首个实测 OOM。
- P39 含 expert/projection TP 与内部布局修改；橙绿差异代表优化组合的收益。所有性能值均来自模拟器。

`decode8k_20strategies/` 的输入为 `raw_results.jsonl`、`raw_provenance.json`、`manifest.json`。
`tp8_dcp_three_curves/` 的输入为 `selected_raw_results.jsonl`、`raw_provenance.json`、`capture_manifest.json`、`P39_evaluation_manifest.json`。
清单中的来源路径仅用于说明数据来源。

## 修改和迁移到新实验

本次整理保留了原始图的固定策略、版本指纹和数据完整性断言，并非任意 run 的通用结果解析器。要调整样式，可先运行统一入口，再修改输出目录中的脚本并单独执行；不要直接改 bundled/，否则入口的哈希校验会拒绝运行。

要使用新 run 的数据，需要在独立副本中替换 JSONL 和 manifest，更新脚本中的 INITIAL/P39 指纹、版本名称、负载、策略和相应覆盖断言（分组图还校验 364 个有效点），并重新建立来源记录。不能只替换路径就把新数据标成 P39。

原脚本保留的 `--capture` 是针对旧报告目录结构的一次性采集入口；本工具不调用它，迁移后的目录也不应运行它。直接执行复制后的脚本不传 `--capture` 即可重画。
