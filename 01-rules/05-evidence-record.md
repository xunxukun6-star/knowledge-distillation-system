# 证据记录 9 列

> 状态：由《知识蒸馏系统搭建手册》提炼的摘要版契约；规则正文待补。

```
| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
```

| 字段 | 要求 |
|---|---|
| `evidence_id` | 全局唯一，`evd-<slug>-<NNN>` |
| `ku_id` | 对应知识元 |
| `field` | 支持的字段 |
| `source_id` | 精确等于卡 `sources[].doc_id` |
| `source_span` | 可回访粒度：章/印刷页/行段，或网页小节 + 访问日期 |
| `original_quote` | **原书来源必填逐字**；外部网页按需摘引 |
| `claim_scope` | 五级之一 |
| `independence_group` | 独立性分组 |
| `accessed_date` | 外部来源必填 |

不得把摘要加引号当原文；引文必须逐字，否则写转述。
