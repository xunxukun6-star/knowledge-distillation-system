# 关系与谓词

> 状态：由《知识蒸馏系统搭建手册》提炼的摘要版契约；规则正文待补。

- 44 个正向谓词，唯一机器事实源是 `predicates.yml`；**未列入的谓词不得使用**。
- `domain/range` 是强制表：例如 `member_of` 只允许 person → family/institution；不符的关系不建。
- 禁止泛关联：`related_to`、`associated_with` 一律禁止。

关系区写法：

```markdown
## 关系

**与人物**
- 父亲：[Maffeo Barberini](../persons/maffeo-barberini.md)。[S1，p.10]

**与作品**
- 创作者：[《圣马太蒙召》](../works/calling-of-saint-matthew.md)。1599–1600。[S1，p.22]
```

规则：每条一行、谓词受控、链接指向对方卡、双向都写、机器去重存一条边。

正式边必须经 `_relation_reviews.jsonl` 显式判读放行（`verdict: supported` +
`reviewed: true` + 方法/依据/理由；断言指纹匹配）。引用存在只证明可定位，不证明关系成立。
