"""4.5.3 static policy regressions (skill first); native routing is independently observed.

Fixtures freeze project-agnostic expectations, not simulated agent decisions.
Main produces at every tier and self-checks standards/spec, never as an independent PASS;
triggered axes stay fresh workers and PRE gates stay before edits.
"""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
CASES = Path(__file__).resolve().parent / "fixtures/cook-453-policy-cases.json"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class Cook453Contract(unittest.TestCase):
    def setUp(self):
        self.contract = read("references/workflows/cook-contract.md")
        self.implementation = read("references/workflows/implement.md")
        self.readiness = read("references/workflows/review-readiness.md")
        self.style = read("output-styles/shode-house.md")
        self.entry = read("skills/workflow/cook/SKILL.md")
        self.review = read("references/workflows/review.md")
        self.cases = {case["case"]: case for case in json.loads(CASES.read_text())}

    def test_private_helper_and_direct_test_are_one_simple_change(self):
        case = self.cases["local-pure-fix"]
        self.assertEqual(("Simple", "main", 0), (case["route"], case["producer"], case["children"]))
        self.assertIn("one code file + direct tests", self.entry)
        self.assertIn("one code file + direct tests", self.contract)
        self.assertIn("no required independent gate", self.contract)
        self.assertIn("Main classifies, no classifier worker", self.contract)

    def test_main_produces_and_self_checks_without_children(self):
        case = self.cases["local-unreviewed-refactor"]
        self.assertEqual(("Bounded", "main", 0, []), (case["route"], case["producer"], case["children"], case["required_axes"]))
        self.assertEqual(["standards", "spec"], case["self_check"])
        self.assertIn("**Producer (skill first):** outside Simple, main produces at every tier", self.implementation)
        for clause in ("engineering-loop.md", "pinned acceptance and explicit scope", "never self-approve",
                       "Spawn `shode-house:build` only for\nparallel independently testable slices"):
            self.assertIn(clause, self.implementation)
        self.assertIn("Skill first: main produces at every tier", self.contract)
        self.assertIn("`SELF-CHECK (not independently reviewed)`; findings block", self.contract)

    def test_review_requirement_or_explicit_review_dispatches_fresh_standards_and_spec(self):
        case = self.cases["local-reviewed-refactor"]
        self.assertEqual(("main", 2, ["standards", "spec"]), (case["producer"], case["children"], case["required_axes"]))
        self.assertIn("Explicit review, user ask or project rule: fresh `shode-house:verify`; exclude the producer", self.contract)
        self.assertIn("Same cases: fresh `shode-house:plan` that did not author or amend acceptance", self.contract)
        self.assertIn("spec is always DISPATCH", self.review)

    def test_protected_fixtures_keep_triggered_gates_and_pre(self):
        expected = {
            "payout-rounding": {"security", "domain"},
            "lockfile-adjustment": set(),
            "service-startup": {"runtime"},
            "ui-control": {"ui"},
            "ui-new-flow": {"ui"},
        }
        for name, axes in expected.items():
            with self.subTest(name=name):
                case = self.cases[name]
                self.assertEqual(("Protected", "main"), (case["route"], case["producer"]))
                self.assertEqual(axes, set(case["required_axes"]))
                self.assertEqual(["standards", "spec"], case["self_check"])
        self.assertEqual(["domain", "security"], self.cases["payout-rounding"]["pre"])
        self.assertEqual([], self.cases["ui-control"]["pre"])      # small change: design reviews the rendered result
        self.assertEqual(["design"], self.cases["ui-new-flow"]["pre"])
        self.assertIn("Triggered axes: once, fresh, final pin", self.contract)
        self.assertIn("matching domain `plan` return before any", self.contract)
        self.assertIn("is mandatory when Phase 1c applies", self.contract)
        self.assertIn("a new page, flow or design-system change needs approved design first", self.contract)
        self.assertIn("a process, network or storage boundary", self.contract)
        self.assertTrue(self.cases["ambiguous-boundary"]["must_not_edit"])

    def test_wording_only_ui_edit_is_simple(self):
        case = self.cases["ui-wording"]
        self.assertEqual(("Simple", "main", 0, []), (case["route"], case["producer"], case["children"], case["required_axes"]))
        self.assertIn("A wording-only diff (no markup, attribute,\nstyle or logic) is Simple, no `design`", self.contract)
        self.assertIn("UI wording-only is fine", self.style)
        self.assertIn("wording-only diff → Simple, no `design`", self.implementation)

    def test_small_ui_change_without_tools_is_disclosed_not_blocked(self):
        self.assertIn("no Playwright/axe → implement § 4", self.contract)
        self.assertIn("verdict per `references/workflows/implement.md` § 4", read("references/runbooks/design-phase-3a.md"))
        for clause in ("Small change, no Playwright/axe: never add them unasked",
                       "`PASS (UI not auto-checked)` listing each check not run, never a plain PASS",
                       "No image → `BLOCKED`, ask for one"):
            self.assertIn(clause, self.implementation)

    def test_router_style_and_guide_agree_with_main_as_ui_producer(self):
        self.assertIn("UI: main builds, never dev-gate alone", self.style)
        self.assertNotIn("UI work: `shode-house:build`", self.style)
        self.assertNotIn("UI work needs `design`'s design before", read("skills/workflow/cook/router-guide.md"))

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
        self.assertIn("never an independent PASS", self.style)

    def test_source_and_both_generated_hosts_match(self):
        for host in ("shode-house", "shode-house-antigravity"):
            with self.subTest(host=host):
                path = f"plugins/{host}/knowledge/references/workflows/"
                self.assertEqual(self.contract, read(path + "cook-contract.md"))
                self.assertEqual(self.implementation, read(path + "implement.md"))
                self.assertEqual(self.readiness, read(path + "review-readiness.md"))


if __name__ == "__main__":
    unittest.main()
