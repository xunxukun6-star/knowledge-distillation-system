# 证据与判读

- 证据表：`evidence/<类型>/<slug>.md`，9 列。
- `_review.yml`：证据行级判读；每条证据须有 claim_ids。
- `_claim_reviews.jsonl`：陈述句级判读；每条陈述须有 outcome。
- `_support_bundles.yml`：多段/多源组合支持，写明成员角色与联合理由。
- `_claim_history.jsonl`：失效判读归档。
- `_relation_reviews.jsonl`：关系门禁，正式边须显式判读放行。

审阅完成 ≠ 支持成立。partial / unsupported / unverifiable 仍须修订或补证；
不得为使门禁变绿而删除陈述或忽略负面判读。
