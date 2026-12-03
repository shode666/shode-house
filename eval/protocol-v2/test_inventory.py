import csv
import json
import unittest
from collections import Counter
from pathlib import Path


class InventoryTest(unittest.TestCase):
    def test_unique_proposals_and_reused_core(self):
        root = Path(__file__).resolve().parent
        with (root / "cases.tsv").open() as stream:
            ids = [row["id"] for row in csv.DictReader(stream, delimiter="\t")]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual({"E": 17, "R": 15, "K": 18, "H": 16},
                         Counter(case[0] for case in ids))
        frozen = root.parent / "scenarios/core-4.0.1/core-4.0.1.json"
        core_ids = {case["id"] for case in json.loads(frozen.read_text())["scenarios"]}
        self.assertEqual(core_ids, {case for case in ids if case.startswith("E")})
