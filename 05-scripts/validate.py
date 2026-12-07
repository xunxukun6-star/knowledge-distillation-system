#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""卡片格式、关系槽位与证据 9 列的机械校验。

只做机械检查：不判类型是否贴切、不判关系方向是否合理、不判知识结构。
"""
import argparse
from collections import Counter

from kds_common import (
    DEFAULT_INSTANCE, EVIDENCE_FIELDS, TYPES, emit, load_instance,
    load_predicates, predicate_map,
)


def validate(data_dir, predicate_file=None, strict=False):
    inst = load_instance(data_dir)
    units, relations, evidence, sources = (
        inst["units"], inst["relations"], inst["evidence"], inst["sources"]
    )
    errors = []
    warnings = []
    pdata = load_predicates(predicate_file)
    preds = predicate_map(pdata)
    banned = set(pdata.get("banned", []))
    srcids = {s.get("id") for s in sources}

    ids = [u.get("id", "") for u in units]
    for k, v in Counter(ids).items():
        if v > 1 and k:
            errors.append("知识元ID重复: %s x%d" % (k, v))
    idset = set(ids)

    for u in units:
        uid = u.get("id", "?")
        for field in ("id", "title", "type"):
            if not u.get(field):
                errors.append("%s 缺少必填字段 %s" % (uid, field))
        if u.get("type") not in TYPES:
            errors.append("%s 非法类型 %s" % (uid, u.get("type")))
        for field in ("evidence_status", "confidence"):
            if u.get(field) and u[field] != "derived":
                errors.append("%s 的 %s 是派生字段，禁止手填" % (uid, field))
        if u.get("source_id") and srcids and u["source_id"] not in srcids:
            errors.append("%s 无效来源 %s" % (uid, u["source_id"]))

    seen = Counter()
    for r in relations:
        rid = r.get("id", "?")
        subj, pred, obj = r.get("subj"), r.get("pred"), r.get("obj")
        if subj not in idset or obj not in idset:
            errors.append("%s 悬空引用 %s -> %s" % (rid, subj, obj))
        if subj == obj:
            errors.append("%s 自环 %s" % (rid, subj))
        if pred in banned:
            errors.append("%s 使用禁用谓词 %s" % (rid, pred))
        if pred not in preds:
            errors.append("%s 未登记谓词 %s" % (rid, pred))
        else:
            p = preds[pred]
            st = next((u.get("type") for u in units if u.get("id") == subj), None)
            ot = next((u.get("type") for u in units if u.get("id") == obj), None)
            if st and st not in p.get("domain", []):
                errors.append("%s 槽位违规 domain: %s --%s--> %s" % (rid, st, pred, ot))
            if ot and ot not in p.get("range", []):
                errors.append("%s 槽位违规 range: %s --%s--> %s" % (rid, st, pred, ot))
        if r.get("source_id") and srcids and r["source_id"] not in srcids:
            errors.append("%s 无效来源 %s" % (rid, r["source_id"]))
        seen[(subj, pred, obj, r.get("source_id"))] += 1

    for key, n in seen.items():
        if n > 1:
            msg = "完全重复关系 x%d: %s（graph.py 会去重）" % (n, key)
            (errors if strict else warnings).append(msg)

    for row in evidence:
        eid = row.get("evidence_id", "?")
        missing = [f for f in EVIDENCE_FIELDS if f not in row]
        if missing:
            errors.append("%s 证据表缺列 %s" % (eid, missing))
        if row.get("ku_id") not in idset:
            errors.append("%s 证据指向未知知识元 %s" % (eid, row.get("ku_id")))
        if row.get("source_id") and srcids and row["source_id"] not in srcids:
            errors.append("%s 无效来源 %s" % (eid, row["source_id"]))

    report = {
        "命令": "validate",
        "知识元": len(units),
        "关系": len(relations),
        "证据": len(evidence),
        "来源": len(sources),
        "谓词总数": len(preds),
        "问题数": len(errors),
        "警告数": len(warnings),
        "errors": errors,
        "warnings": warnings,
    }
    emit(report)
    return 1 if errors else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data-dir", default=str(DEFAULT_INSTANCE))
    ap.add_argument("--predicates", default=None)
    ap.add_argument("--strict", action="store_true", help="把重复关系也视为错误")
    a = ap.parse_args()
    return validate(a.data_dir, a.predicates, a.strict)


if __name__ == "__main__":
    raise SystemExit(main())
