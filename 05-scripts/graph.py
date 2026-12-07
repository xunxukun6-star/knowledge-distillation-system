#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""关系规范化/去重 → relations.json、graph.json、graph.html。

只做机械去重与渲染；不判关系是否成立、不判方向是否合理。
"""
import argparse
import html
import math
from pathlib import Path

from kds_common import DEFAULT_INSTANCE, ROOT, emit, load_instance, write_json


def render_html(nodes, edges):
    n = max(len(nodes), 1)
    cx = cy = 320
    radius = 230
    pos = {}
    for i, node in enumerate(nodes):
        angle = 2 * math.pi * i / n
        pos[node["id"]] = (cx + radius * math.cos(angle), cy + radius * math.sin(angle))
    lines = []
    for e in edges:
        if e["subj"] in pos and e["obj"] in pos:
            x1, y1 = pos[e["subj"]]
            x2, y2 = pos[e["obj"]]
            lines.append(
                '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#999" stroke-width="0.6"/>'
                % (x1, y1, x2, y2)
            )
    dots = []
    for node in nodes:
        x, y = pos[node["id"]]
        label = html.escape(node.get("title") or node["id"])
        dots.append('<circle cx="%.1f" cy="%.1f" r="6" fill="#4a7ebb"/><text x="%.1f" y="%.1f" font-size="10">%s</text>'
                    % (x, y, x + 8, y + 3, label))
    return """<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><title>KDS 图谱</title></head>
<body><h1>KDS 图谱（机械派生）</h1>
<p>节点 %d · 边 %d</p>
<svg viewBox="0 0 640 640" width="100%%" height="640">
%s
%s
</svg>
<ul>
%s
</ul>
</body></html>
""" % (len(nodes), len(edges), "\n".join(lines), "\n".join(dots),
       "\n".join("<li>%s --%s--> %s</li>" % (
           html.escape(e["subj"]), html.escape(e["pred"]), html.escape(e["obj"])) for e in edges))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data-dir", default=str(DEFAULT_INSTANCE))
    ap.add_argument("--out-dir", default=str(ROOT / "03-knowledge"))
    a = ap.parse_args()
    inst = load_instance(a.data_dir)
    nodes = [{"id": u["id"], "title": u.get("title", ""), "type": u.get("type", "")}
             for u in inst["units"] if u.get("id")]
    seen = set()
    edges = []
    for r in inst["relations"]:
        key = (r.get("subj"), r.get("pred"), r.get("obj"))
        if key in seen:
            continue
        seen.add(key)
        edges.append({"subj": r.get("subj"), "pred": r.get("pred"), "obj": r.get("obj"),
                      "source_id": r.get("source_id", "")})
    out = Path(a.out_dir)
    write_json(out / "relations.json", {"generated": True, "relations": edges})
    write_json(out / "graph.json", {"generated": True, "nodes": nodes, "edges": edges})
    (out / "graph.html").write_text(render_html(nodes, edges), encoding="utf-8")
    emit({"命令": "graph", "节点": len(nodes), "边": len(edges),
          "输出": [str(out / "relations.json"), str(out / "graph.json"), str(out / "graph.html")]})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
