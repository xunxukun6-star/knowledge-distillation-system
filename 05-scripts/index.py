#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""由 units.csv 生成派生索引 _index.json。不手改、不判语义。"""
import argparse
from collections import Counter
from pathlib import Path

from kds_common import DEFAULT_INSTANCE, ROOT, emit, load_instance, write_json


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data-dir", default=str(DEFAULT_INSTANCE))
    ap.add_argument("--out", default=str(ROOT / "03-knowledge" / "units" / "_index.json"))
    a = ap.parse_args()
    units = load_instance(a.data_dir)["units"]
    index = {
        "generated": True,
        "count": len(units),
        "by_type": dict(Counter(u.get("type", "") for u in units)),
        "units": [
            {"id": u.get("id"), "title": u.get("title"), "type": u.get("type"),
             "path": u.get("path", "")}
            for u in units
        ],
    }
    write_json(Path(a.out), index)
    emit({"命令": "index", "输出": a.out, "知识元": len(units), "类型分布": index["by_type"]})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
