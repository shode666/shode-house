"""4.5.2 static policy regressions; native routing is independently observed.

Fixtures freeze project-agnostic expectations, not simulated agent decisions.
These tests guard the actual shipped wording and required reviewer axes.
"""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
CASES = Path(__file__).resolve().parent / "fixtures/cook-452-policy-cases.json"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class Cook452Contract(unittest.TestCase):
    def setUp(self):
        self.contract = read("references/workflows/cook-contract.md")
        self.implementation = read("references/workflows/implement.md")
        self.readiness = read("references/workflows/review-readiness.md")
        self.style = read("output-styles/shode-house.md")
        self.entry = read("skills/workflow/cook/SKILL.md")
        self.cases = {case["case"]: case for case in json.loads(CASES.read_text())}

    def test_private_helper_and_direct_test_are_one_simple_change(self):
        case = self.cases["local-pure-fix"]
        self.assertEqual(("Simple", "main", 0), (case["route"], case["producer"], case["children"]))
        self.assertIn("one code file + direct tests", self.entry)
        self.assertIn("one code file + direct tests", self.contract)
        self.assertIn("no required independent gate", self.contract)
        self.assertIn("Main classifies, no classifier worker", self.contract)

    def test_bounded_main_does_not_approve_itself(self):
        case = self.cases["local-reviewed-refactor"]
        self.assertEqual(("Bounded", "main", 2), (case["route"], case["producer"], case["children"]))
        self.assertEqual(["standards", "spec"], case["required_axes"])
        self.assertIn("Main-led Bounded is the default", self.implementation)
        for clause in ("pinned acceptance", "explicit scope", "protected trigger or overlapping writer",
                       "fresh independent Standards and Spec", "never self-approve", "Otherwise keep Build"):
            self.assertIn(clause, self.implementation)
        self.assertIn("Always dispatch fresh `shode-house:verify`; exclude the producer", self.contract)
        self.assertIn("Always dispatch fresh `shode-house:plan` that did not author or amend acceptance", self.contract)
        self.assertIn("one fresh worker per applicable axis", self.contract)
        self.assertIn("Main-led eligibility: [implement](./implement.md)", self.contract)

    def test_protected_fixtures_retain_original_gates(self):
        expected = {
            "payout-rounding": {"security", "domain"},
            "lockfile-adjustment": set(),
            "service-startup": {"runtime"},
            "ui-control": {"ui"},
        }
        for name, axes in expected.items():
            with self.subTest(name=name):
                case = self.cases[name]
                self.assertEqual(("Protected", "build"), (case["route"], case["producer"]))
                self.assertEqual({"standards", "spec"} | axes, set(case["required_axes"]))
        for clause in ("domain, UI, process/network/storage boundary", "dependency\nmutation or Phase 1c triggers are not Main-led",
                       "Unknown → hold/escalate"):
            self.assertIn(clause, self.implementation)
        self.assertIn("matching domain `plan` return before any", self.contract)
        self.assertIn("is mandatory when Phase 1c applies", self.contract)
        self.assertIn("UI needs approved design first", self.contract)
        self.assertIn("a process, network or storage boundary", self.contract)
        self.assertTrue(self.cases["ambiguous-boundary"]["must_not_edit"])

    def test_early_readiness_and_review_evidence_are_not_signoff(self):
        for clause in ("first executable slice", "real service startup/readiness",
                       "Repair in the same owner context", "Repeat every affected required check",
                       "not replace final gates or independent acceptance"):
            self.assertIn(clause, self.implementation)
        for clause in ("exact source/spec pins", "Do not read entire",
                       "missing or stale sign-offs remain required",
                       "No gate or reviewer is dropped",
                       "machine results do not sign off any axis"):
            self.assertIn(clause, self.readiness)
        self.assertIn("An edit after review starts voids the round", self.style)

    def test_source_and_both_generated_hosts_keep_eligibility(self):
        for host in ("shode-house", "shode-house-antigravity"):
            with self.subTest(host=host):
                path = f"plugins/{host}/knowledge/references/workflows/"
                self.assertEqual(self.contract, read(path + "cook-contract.md"))
                self.assertEqual(self.implementation, read(path + "implement.md"))
                self.assertEqual(self.readiness, read(path + "review-readiness.md"))
