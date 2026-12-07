# -*- coding: utf-8 -*-
"""KDS 机械脚本回归测试。运行：python -m unittest discover -s 05-scripts -q"""
import json
import tempfile
import unittest
from pathlib import Path

import index
import validate
from kds_common import DEFAULT_INSTANCE, load_predicates, predicate_map
from status import derive


class PipelineTest(unittest.TestCase):
    def test_predicates_empty_four_four(self):
        data = load_predicates()
        self.assertEqual(len(data["predicates"]), 44)
        self.assertEqual(len(predicate_map(data)), 44)
        self.assertIn("related_to", data["banned"])

    def test_validate_sample(self):
        self.assertEqual(validate.validate(str(DEFAULT_INSTANCE)), 0)

    def test_validate_rejects_unregistered_predicate(self):
        with tempfile.TemporaryDirectory() as d:
            src = DEFAULT_INSTANCE
            for name in ("units.csv", "evidence.csv", "sources.csv", "relations.csv"):
                (Path(d) / name).write_text((src / name).read_text(encoding="utf-8"), encoding="utf-8")
            (Path(d) / "relations.csv").write_text(
                "id,subj,pred,obj,source_id\nREL-001,gropius,related_to,bauhaus,WD21\n",
                encoding="utf-8",
            )
            self.assertEqual(validate.validate(d), 1)

    def test_status_derives_from_independent_groups(self):
        fields, ku_status = derive([
            {"ku_id": "k1", "field": "f1", "reviewed": "true", "verdict": "supported", "independence_group": "g1"},
            {"ku_id": "k1", "field": "f1", "reviewed": "true", "verdict": "supported", "independence_group": "g2"},
        ])
        self.assertEqual(fields[("k1", "f1")]["evidence_status"], "partially_verified")
        self.assertEqual(ku_status["k1"]["confidence"], "high")

    def test_status_ignores_unreviewed_evidence(self):
        fields, ku_status = derive([
            {"ku_id": "k1", "field": "f1", "reviewed": "", "verdict": "supported", "independence_group": "g1"},
        ])
        self.assertEqual(fields[("k1", "f1")]["evidence_status"], "unverified")
        self.assertEqual(ku_status["k1"]["confidence"], "low")


if __name__ == "__main__":
    unittest.main()
