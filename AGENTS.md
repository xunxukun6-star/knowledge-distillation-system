# AGENTS.md

面向 Agent 的工作约定。完整规则见 `01-rules/`，命令速查见 `README.md` 与手册第十四章。

## 硬约束

1. 先分类，后建卡；过准入四问才建卡。
2. 分类按知识种类，不按对象属性；`type` 回答「这条知识是什么」。
3. 一个字段一个维度；类型、子类、角色分开存。
4. 证据状态 `evidence_status` 与置信度 `confidence` 是派生的，禁止手填。
5. 写不出知识陈述就不建卡；至少一条可追溯陈述。
6. 知识发现靠纯语义推理，涌现不写死。
7. 进池，不删除、可复活：Other / 候选关系 / 休眠 / mention。
8. 脚本只做机械：不判类型、不判关系方向、不判知识结构。

## 脚本清单

已实现：`validate.py` · `status.py` · `index.py` · `graph.py` · `kb_import.py` ·
`kds_common.py` · `test_pipeline.py`（5 项回归测试）

仍为占位：`structure_build.py` · `check_pipeline.py` · `verify_fullmd.py` ·
`semantic_review.py` · `fetch_wiki_full.py` · `extract_wiki_literature.py` ·
`apply_research_literature.py` · `migrate_s1_evidence.py` · `refill_original_quote.py` ·
`evidence_utils.py` · `relation_rules.py` · `source_registry.py` · `relation_gate.py` ·
`test_00*.py`（6 个占位测试）
