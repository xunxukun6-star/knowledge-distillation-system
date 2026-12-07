# 元数据 14 项（全局统一）

> 状态：由《知识蒸馏系统搭建手册》提炼的摘要版契约；规则正文待补。

| # | 字段 | 必填 | 说明 |
|---|---|---|---|
| 1 | `title` | 是 | `中文名（English name）` |
| 2 | `name_en` | 是 | 英文名 |
| 3 | `type` | 是 | 15 类之一 |
| 4 | `sources` | 是 | 每条含 `citation`、`location`、`doc_id` |
| 5 | `created` | 是 | 创建日期 |
| 6 | `updated` | 是 | 每次实质更新一行：日期 + 摘要 |
| 7 | `aliases` | 否 | 显示名之外的一切名称形式 |
| 8 | `sub_type` | 否 | 受控子类 |
| 9 | `status` | 否 | `active / superseded` |
| 10 | `conflicts` | 否 | 异文与各自依据 |
| 11 | `evidence_status` | **派生** | 不手填 |
| 12 | `confidence` | **派生** | 不手填 |
| 13 | `links` | 否 | Wikidata／Wikipedia／权威库 |
| 14 | `location` | 否 | 粗粒度所在地 |

**硬规则**：任何类型不得新增元数据字段；类型专有信息写内容。
