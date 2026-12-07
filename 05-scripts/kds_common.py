#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KDS 机械脚本共用工具。只读写、只解析、只派生，不判语义。"""
import csv
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INSTANCE = ROOT / "examples" / "sample"

TYPES = {
    "person", "family", "institution", "political-entity", "civilization",
    "culture", "place", "building", "work", "publication", "archive",
    "term", "concept", "event", "procedure",
}

EVIDENCE_FIELDS = [
    "evidence_id", "ku_id", "field", "source_id", "source_span",
    "original_quote", "claim_scope", "independence_group", "accessed_date",
]


def load_predicates(path=None):
    path = Path(path) if path else ROOT / "01-rules" / "predicates.yml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data


def predicate_map(data):
    return {p["name"]: p for p in data.get("predicates", [])}


def read_csv(path):
    path = Path(path)
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, fields):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def write_json(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_instance(data_dir):
    d = Path(data_dir)
    return {
        "units": read_csv(d / "units.csv"),
        "relations": read_csv(d / "relations.csv"),
        "evidence": read_csv(d / "evidence.csv"),
        "sources": read_csv(d / "sources.csv"),
    }


def emit(report):
    print(json.dumps(report, ensure_ascii=False, indent=2))
