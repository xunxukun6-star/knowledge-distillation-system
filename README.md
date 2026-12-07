# 知识蒸馏系统（Knowledge Distillation System, KDS）

> 人文社科知识蒸馏系统：从学术来源提炼知识元、记录证据与关系，再由知识元涌现知识结构。

本仓库是系统的**规则、数据与脚本骨架**。规则正文以 `01-rules/` 为准，搭建与使用总览见
[《知识蒸馏系统搭建手册》](docs/知识蒸馏系统搭建手册.md)。

## 应用实例

本仓库提供规则与契约；[包豪斯（1919—1933）及其国际传播 · 设计史论专题知识库](https://github.com/xunxukun6-star/bauhaus-design-history-kb) 是以《世界设计史》（I、II）为语料的一次完整实践：225 条知识元、362 条关系、39 项著录来源，承载任务一《设计史论知识库建设报告》与任务二《专题史论论文》。

该知识库的 `data/evidence.csv` 按本仓库「有值必有证据」原则建立 9 列证据表，`claim_scope`、`independence_group`、置信度派生、五层发现与「Agent 做语义，脚本做机械」等契约均与之对应。在线图谱见 https://xunxukun6-star.github.io/bauhaus-design-history-kb/ 。

## 一条铁律

**Agent 做语义，脚本做机械。** 脚本不判类型、不判关系方向、不判知识结构。

## 三个组成

| 组成 | 位置 | 职责 |
|---|---|---|
| 规则（静态契约） | `01-rules/` | 约束，不执行 |
| 语义任务 | Agent / 人 | 阅读提炼、补足、验证、发现、呈现 |
| 机械脚本 | `05-scripts/` | 校验、索引、状态计算、图谱渲染 |

## 六个工作区

```
KDS/
├── 01-rules/       规则契约（25 个文件）
├── 02-sources/     来源原文 + 登记表（只追加）
├── 03-knowledge/   交接物（下游读）
├── 04-processing/  过程与审计（追溯用，下游不读）
├── 05-scripts/     机械脚本
└── 06-ui-preview/  静态可视化原型
```

## 搭建七步

1. 分类：15 类 + 子类 + 角色 + 准入四问
2. 字段：元数据 14 项 + 内容五节 + 各类字段组
3. 关系：44 谓词 + domain/range + 关系区写法
4. 证据：9 列 + claim_scope + 独立性 + 状态派生
5. 工作流：五个语义任务 + 触发条件
6. 发现：KU → Topic → Theme → Dimension → Domain
7. 门禁：脚本检查 + 语义审阅 + 放行顺序

后一步依赖前一步。

## 已实现的机械脚本（v0.1）

| 脚本 | 作用 | 用法 |
|---|---|---|
| `validate.py` | 元数据、关系槽位、证据 9 列、禁用谓词检查 | `python 05-scripts/validate.py --data-dir <实例目录> [--strict]` |
| `status.py` | 按证据独立性派生 `evidence_status` / `confidence` | `python 05-scripts/status.py --data-dir <实例目录> [--fix] [--strict]` |
| `index.py` | 生成知识元派生索引 | `python 05-scripts/index.py --data-dir <实例目录> --out <输出.json>` |
| `graph.py` | 关系去重并渲染 `relations.json` / `graph.json` / `graph.html` | `python 05-scripts/graph.py --data-dir <实例目录> --out-dir <输出目录>` |
| `kb_import.py` | 把设计史论知识库实例机械映射为 KDS 实例格式 | `python 05-scripts/kb_import.py --kb-dir <KB仓库> --out <实例目录>` |

实例目录需含 `units.csv`、`relations.csv`、`evidence.csv`、`sources.csv`；样例见 `examples/sample/`。
完整流程示例：

```bash
python 05-scripts/kb_import.py --kb-dir ../bauhaus-design-history-kb --out ./kds_run
python 05-scripts/validate.py --data-dir ./kds_run
python 05-scripts/status.py --data-dir ./kds_run --fix
python 05-scripts/index.py --data-dir ./kds_run --out ./kds_run/_index.json
python 05-scripts/graph.py --data-dir ./kds_run --out-dir ./kds_run
python -m unittest discover -s 05-scripts -q
```

`status.py` 只把「已审阅且 `verdict=supported`」的证据计入；`externally_verified` 与 `high`
需人工确认。槽位不匹配的 KB 关系进入 `candidate_relations.jsonl`，不强行建边。

## 从零到第一张卡（摘要）

```bash
# 0. Python 3.9+，安装 PyYAML；所有命令在仓库根目录运行
pip install -r requirements.txt

# 1. 登记来源：编辑 02-sources/registry.yml
# 2. 检查转写
python 05-scripts/verify_fullmd.py <full.md> <content_list_v2.json>

# 3. 阅读提炼：建卡 / 补卡 / 分类账（Agent 语义任务）
# 4. 登记证据：9 列证据表
# 5. 语义判读：_review.yml / _claim_reviews.jsonl / _support_bundles.yml

# 6. 状态派生
python 05-scripts/status.py            # 先报告
python 05-scripts/status.py --fix      # 授权后回写

# 7. 重建派生
python 05-scripts/index.py
python 05-scripts/graph.py
python 05-scripts/structure_build.py

# 8. 检查
python -m unittest discover -s 05-scripts -q
python 05-scripts/check_pipeline.py
python 05-scripts/semantic_review.py

# 9. 攒够 20 个新 KU 后触发知识发现（Agent 语义任务）
```

## 当前状态

本仓库由搭建手册提炼生成。规则文件目前仍是**摘要版**；`05-scripts/` 中 `validate` / `status` /
`index` / `graph` / `kb_import` 已实现并通过回归测试，其余脚本仍为占位。原始 PDF / 数据集只读，
永不修改。请勿把「机械通过」当成「语义正确」。
