#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按证据派生 evidence_status 与 confidence。

默认只报告；--fix 写派生文件；--check/--strict 比对卡片中手填值。
脚本不判证据是否真的支持陈述：supported 必须由语义审阅预先写入。
"""
import argparse
from collections import defaultdict

from kds_common import DEFAULT_INSTANCE, emit, load_instance, write_json


def truthy(v):
    return str(v or "").strip().lower() in {"1", "true", "yes", "y"}


def derive(evidence):
    """按 (ku_id, field) 聚合。只有已审阅且 verdict=supported 的证据计入。"""
    buckets = defaultdict(list)
    for e in evidence:
        buckets[(e.get("ku_id", ""), e.get("field", ""))].append(e)

    fields = {}
    for key, rows in buckets.items():
        eligible = [r for r in rows if truthy(r.get("reviewed")) and r.get("verdict") == "supported"]
        groups = {r.get("independence_group", "") for r in eligible if r.get("independence_group")}
        unsupported = sum(1 for r in rows if r.get("verdict") == "unsupported")
        partial = sum(1 for r in rows if r.get("verdict") == "partial")
        if not groups:
            status = "unverified"
        elif len(groups) == 1:
            status = "source_backed"
        else:
            status = "partially_verified"
        fields[key] = {
            "evidence_status": status,
            "independent_groups": sorted(groups),
            "supported_evidence": len(eligible),
            "partial_reviews": partial,
            "unsupported_reviews": unsupported,
            "externally_verified": False,
        }

    ku_status = {}
    for (ku, _field), info in fields.items():
        cur = ku_status.get(ku, {})
        rank = {"unverified": 0, "source_backed": 1, "partially_verified": 2, "externally_verified": 3}
        if "evidence_status" not in cur or rank[info["evidence_status"]] < rank[cur["evidence_status"]]:
            cur["evidence_status"] = info["evidence_status"]
        ku_status[ku] = cur

    for ku in ku_status:
        ku_fields = [v for (k, _), v in fields.items() if k == ku]
        if not ku_fields:
            ku_status[ku]["confidence"] = "low"
        elif all(v["evidence_status"] == "partially_verified" for v in ku_fields):
            ku_status[ku]["confidence"] = "high"
        elif any(v["evidence_status"] == "unverified" for v in ku_fields):
            ku_status[ku]["confidence"] = "low"
        else:
            ku_status[ku]["confidence"] = "medium"
        ku_status[ku]["needs_human_confirm"] = True
    return fields, ku_status


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data-dir", default=str(DEFAULT_INSTANCE))
    ap.add_argument("--fix", action="store_true", help="写 _status.json 派生文件")
    ap.add_argument("--check", action="store_true", help="比对 units.csv 中的手填值")
    ap.add_argument("--strict", action="store_true", help="同 --check，且发现差异即失败")
    a = ap.parse_args()

    inst = load_instance(a.data_dir)
    fields, ku_status = derive(inst["evidence"])
    mismatches = []
    if a.check or a.strict:
        for u in inst["units"]:
            uid = u.get("id")
            if uid not in ku_status:
                continue
            for field in ("evidence_status", "confidence"):
                if u.get(field) and u[field] != ku_status[uid][field]:
                    mismatches.append("%s.%s: 卡片=%s 派生=%s" % (uid, field, u[field], ku_status[uid][field]))

    report = {
        "命令": "status",
        "字段数": len(fields),
        "知识元数": len(ku_status),
        "需人工确认 high/externally_verified": len([k for k, v in ku_status.items() if v["confidence"] == "high"]),
        "卡值不一致": mismatches,
        "knowledge_units": ku_status,
    }
    emit(report)
    if a.fix:
        out = a.data_dir.rstrip("/\\") + "/_status.json"
        write_json(out, {"fields": {f"{k[0]}.{k[1]}": v for k, v in fields.items()}, "knowledge_units": ku_status})
    return 1 if (a.strict and mismatches) else 0


if __name__ == "__main__":
    raise SystemExit(main())
