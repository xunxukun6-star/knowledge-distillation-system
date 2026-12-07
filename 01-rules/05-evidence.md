# 证据模型

> 状态：由《知识蒸馏系统搭建手册》提炼的摘要版契约；规则正文待补。

有值必有证据；状态由证据算。

- 证据记录 9 列，见 `05-evidence-record.md`。
- `claim_scope` 五级，见 `05-claim-scope.md`；单源一律封顶 `source_backed`。
- 独立性分组，见 `05-independence.md`；同组不算独立第二来源。
- 状态派生，见 `05-status-derivation.md`。
- 语义判读三件套：`_review.yml`（证据行级）、`_claim_reviews.jsonl`（陈述句级）、
  `_support_bundles.yml`（组合级）。

**审阅完成 ≠ 支持成立**。partial / unsupported / unverifiable 仍须修订或补证。
