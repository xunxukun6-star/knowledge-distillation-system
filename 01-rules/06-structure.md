# 结构层数据约定

> 状态：由《知识蒸馏系统搭建手册》提炼的摘要版契约；规则正文待补。

- 数据目录：`03-knowledge/structure/{topics,themes,dimensions,domains}/`。
- `_index.json` 为派生索引，由 `structure_build.py` 生成，不手改。
- 每个结构节点须记录：名称、研究问题、成员 KU/Topic、边界、证据或语义依据、状态。
- 关系为多对多网状，允许一个 KU 同时属于多个 Topic。
