# 机械脚本（占位）

脚本只做机械：校验、索引、状态计算、图谱渲染。脚本不判类型、不判关系方向、不判知识结构。

全部脚本当前为占位实现（`NotImplementedError`）。实现顺序建议：
`source_registry` → `evidence_utils` → `relation_rules` → `validate` → `status` →
`index` → `graph` → `structure_build` → `check_pipeline` / `semantic_review` →
`verify_fullmd` / `relation_gate` → 抓取与迁移辅助脚本。

命令速查见手册第十四章。
