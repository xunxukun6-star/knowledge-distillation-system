# 工作流

> 状态：由《知识蒸馏系统搭建手册》提炼的摘要版契约；规则正文待补。

五个语义任务：

| 任务 | 做什么 | 触发 |
|---|---|---|
| 阅读提炼 | 切分 → 逐段读 → 消歧 → 判角色/类型/准入 → 建卡或补卡 | 新来源 |
| 补足 | 从来源外补缺口，逐行阅读后写入，标 `origin: external` | 有缺口 |
| 验证 | 核对事实、裁决冲突 | 要核对/有冲突 |
| 发现 | KU → Topic → Theme → Dimension → Domain | 攒够 20 个新 KU |
| 呈现 | 查询、图谱、报告 | 按需 |

一次完整流程：登记来源 → 检查转写 → 阅读提炼 → 登记证据 → 语义判读 →
状态派生 → 重建派生 → 检查 → 知识发现。

修改后必做：

```bash
python 05-scripts/status.py
python 05-scripts/index.py
python 05-scripts/graph.py
python 05-scripts/structure_build.py
python -m unittest discover -s 05-scripts -q
python 05-scripts/check_pipeline.py
```
