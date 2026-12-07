# 机械脚本

脚本只做机械：校验、索引、状态计算、图谱渲染。脚本不判类型、不判关系方向、不判知识结构。

## 已实现（v0.1）

| 脚本 | 职责 |
|---|---|
| `kds_common.py` | 共用读写工具、15 类类型表、证据 9 列定义 |
| `validate.py` | 知识元必填项、ID 唯一、类型枚举、派生字段禁填、关系槽位、禁用谓词、悬空引用、自环、重复关系、证据列 |
| `status.py` | 逐字段派生 `evidence_status`，逐知识元派生 `confidence`；默认只报告，`--fix` 写 `_status.json` |
| `index.py` | 由 `units.csv` 生成 `_index.json` |
| `graph.py` | 关系去重 → `relations.json` / `graph.json` / `graph.html` |
| `kb_import.py` | 设计史论知识库 → KDS 实例格式的机械映射；槽位不匹配者进候选关系池 |
| `test_pipeline.py` | 5 项回归测试 |

## 仍未实现

`check_pipeline` / `semantic_review` / `verify_fullmd` / `fetch_wiki_full` /
`extract_wiki_literature` / `apply_research_literature` / `migrate_s1_evidence` /
`refill_original_quote` / `evidence_utils` / `relation_rules` / `source_registry` /
`relation_gate` / `structure_build` 仍为占位。

实现顺序建议：`source_registry` → `evidence_utils` → `relation_rules` →
`structure_build` → `check_pipeline` / `semantic_review` → `verify_fullmd` /
`relation_gate` → 抓取与迁移辅助脚本。

## 实例目录格式

`units.csv`：`id,title,type,source_id,evidence_status,confidence,origin,path`
`relations.csv`：`id,subj,pred,obj,source_id`
`evidence.csv`：9 列 + `reviewed,verdict`
`sources.csv`：`id,title,independence_group,status`

样例在 `examples/sample/`。命令速查见根目录 README 与手册第十四章。
