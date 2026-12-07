#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把设计史论知识库的实例数据机械映射为 KDS 实例格式。

只做类型/谓词对照与格式转换：不做语义判断。槽位不匹配的机械性失败进入候选关系池，
不丢弃、不强行建边。
"""
import argparse
import json
from pathlib import Path

from kds_common import EVIDENCE_FIELDS, emit, predicate_map, read_csv, write_csv, write_json, load_predicates

TYPE_MAP = {
    "人物": "person", "作品/器物": "work", "概念": "concept", "流派/运动": "culture",
    "机构": "institution", "事件": "event", "文献": "publication", "地点": "place",
    "学术数据库": "institution", "课程/工作室": "institution",
}

PRED_MAP = {
    "师承/影响": "influenced",
    "提出/阐释": "interpreted",
    "任职/参与": "employed_by",
    "设计/创作": "designer_of",
    "成员/归属": "member_of",
    "演变/转化": "derived_from",
    "批评/回应": "critiqued",
    "著录/引证": "documented_in",
    "合作": "collaborator_with",
    "流散/传播": "spread_to",
    "组成部分": "part_of",
    "课程/教学": "directed",
    "实践/产出": "creator",
    "展览/展示": "exhibited_at",
    "所在地": "located_in",
    "发生于": "happened_at",
    "参与": "participated_in",
}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--kb-dir", required=True, help="设计史论知识库仓库根目录")
    ap.add_argument("--out", required=True, help="KDS 实例目录")
    ap.add_argument("--predicates", default=None)
    a = ap.parse_args()

    kb = Path(a.kb_dir)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    data = json.loads((kb / "data" / "knowledge_base.json").read_text(encoding="utf-8"))
    preds = predicate_map(load_predicates(a.predicates))

    units = []
    type_of = {}
    for e in data.get("entities", []):
        kds_type = TYPE_MAP.get(e.get("type"))
        if not kds_type:
            continue
        type_of[e["id"]] = kds_type
        units.append({
            "id": e["id"], "title": e.get("label", ""), "type": kds_type,
            "source_id": (e.get("src") or "").split("@")[0],
            "evidence_status": "derived", "confidence": "derived",
            "origin": "bauhaus-design-history-kb", "path": "",
        })
    write_csv(out / "units.csv", units,
              ["id", "title", "type", "source_id", "evidence_status", "confidence", "origin", "path"])

    candidates = []
    relations = []
    for i, r in enumerate(data.get("relations", []), 1):
        subj, obj = r.get("subj"), r.get("obj")
        pred = PRED_MAP.get(r.get("pred"))
        if not pred or subj not in type_of or obj not in type_of:
            candidates.append({"relation_id": "REL-%03d" % i, "subj": subj, "pred": r.get("pred"),
                               "obj": obj, "reason": "未映射谓词或端点"})
            continue
        p = preds.get(pred, {})
        st, ot = type_of[subj], type_of[obj]
        if pred == "employed_by" and ot not in p.get("range", []):
            pred = "participated_in"
            p = preds.get(pred, {})
        if st not in p.get("domain", []) or ot not in p.get("range", []):
            candidates.append({"relation_id": "REL-%03d" % i, "subj": subj, "pred": pred,
                               "obj": obj, "reason": "槽位不匹配 %s --%s--> %s" % (st, pred, ot)})
            continue
        relations.append({"id": "REL-%03d" % i, "subj": subj, "pred": pred, "obj": obj,
                          "source_id": (r.get("src") or "").split("@")[0]})
    write_csv(out / "relations.csv", relations, ["id", "subj", "pred", "obj", "source_id"])
    write_json(out / "candidate_relations.jsonl", candidates)

    src_rows = []
    for s in data.get("sources", []):
        src_rows.append({"id": s.get("id"), "title": s.get("title", ""),
                         "independence_group": "book_WD21" if str(s.get("id", "")).startswith("WD") else "authority_record",
                         "status": s.get("status", "")})
    write_csv(out / "sources.csv", src_rows, ["id", "title", "independence_group", "status"])

    evidence = []
    for row in read_csv(kb / "data" / "evidence.csv"):
        item = {f: row.get(f, "") for f in EVIDENCE_FIELDS}
        item["reviewed"] = ""
        item["verdict"] = ""
        evidence.append(item)
    write_csv(out / "evidence.csv", evidence, EVIDENCE_FIELDS + ["reviewed", "verdict"])

    emit({"命令": "kb_import", "知识元": len(units), "关系": len(relations),
          "候选关系": len(candidates), "证据": len(evidence), "来源": len(src_rows),
          "输出": str(out)})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
