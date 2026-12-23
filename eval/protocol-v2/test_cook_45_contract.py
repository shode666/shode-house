"""Static regression of Cook 4.5 dispatch links and acceptance invariants.

Native qualification must still verify that a real host follows the contract.
"""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


class Cook45Contract(unittest.TestCase):
    def setUp(self):
        self.contract = read("references/workflows/cook-contract.md")
        self.readiness = read("references/workflows/review-readiness.md")

    def test_dependency_readiness_contract_keeps_scope_and_review(self):
        section = read("references/workflows/dependency-readiness.md")
        for state, requirement in {
            "READY": "do not reinstall",
            "RESTORE": "No tier escalation solely for locked restore and no bootstrap worker",
            "MODIFY": "Route at least Bounded with the applicable authority and independent gates",
            "BLOCKED": "No unlocked fallback or unchanged retries",
        }.items():
            with self.subTest(state=state):
                row = next(line for line in section.splitlines() if line.startswith(f"| {state} |"))
                self.assertIn(requirement, row)
        for requirement in (
            "preserve host/sandbox, scope, approval",
            "Preflight lifecycle policy before executing",
            "explicit authority and host confinement for child writes and network",
            "check for out-of-scope writes",
            "unexpected drift blocks progress",
            "Fetch alone is not a build/test",
        ):
            self.assertIn(requirement, section)
        self.assertIn("[Locked restore](./dependency-readiness.md) adds no worker or tier", self.contract)
        self.assertIn("./dependency-readiness.md", read("references/workflows/implement.md"))
        self.assertIn("../workflows/dependency-readiness.md", read("references/runbooks/build-method.md"))
        self.assertIn("one fresh worker per applicable axis", self.contract)

    def test_required_runtime_blocker_preserves_axis(self):
        readiness = self.readiness
        for condition in (
            "before post-change review",
            "machine results do not sign off any axis",
            "only the independent Runtime worker",
            "keep Runtime BLOCKED",
            "Do not dispatch solely to restate that blocker",
            "producer exclusion, UI order, runtime/security and approvals stay unchanged",
        ):
            self.assertIn(condition, readiness)
        review = read("references/workflows/review.md")
        self.assertIn("runtime axis stays DISPATCH", review)
        self.assertIn("not SKIP", review)
        self.assertIn("./review-readiness.md", read("references/workflows/implement.md"))

    def test_reuse_is_bounded_and_fresh_verdict_is_required(self):
        for condition in (
            "artifact",
            "one fresh worker per applicable axis",
            "A prior verdict is not a fresh verdict for a new pin",
            "Deduplicate by task, pin, axis, objective and evidence revision",
            "skip gates or stop an otherwise authorized dispatch",
        ):
            self.assertIn(condition, self.contract + self.readiness)
        self.assertIn(
            "The row is a locator, not authority or acceptance.",
            read("skills/discipline/shode-house-workflow/harness.md"),
        )

    def test_router_dispatch_table_blocks_before_spawn_and_continues_same_owner(self):
        rows = [
            tuple(cell.strip() for cell in line.strip("|").split("|"))
            for line in self.readiness.splitlines() if line.startswith("| ")
        ][1:]
        self.assertEqual(len(rows), 4)
        for (condition, action), (predicate, expected) in zip(rows, (
            ("known missing and unchanged", "BLOCKED, no spawn"),
            ("terminal with identical inputs", "WAIT for active work; otherwise READ"),
            ("eligible after a real change", "CONTINUE the same worker ID"),
            ("New required independent axis/role", "SPAWN once"),
        )):
            with self.subTest(condition=condition):
                self.assertIn(predicate, condition)
                self.assertTrue(action.startswith(expected), action)
        for clause in (
            "not prose or iteration labels",
            "not proof it is unavailable",
            "if freshness is not required",
        ):
            self.assertIn(clause, self.readiness)
        implementation = read("references/workflows/implement.md")
        self.assertIn("Before any dispatch or repair, apply", implementation)
        self.assertIn("one fresh spawn each", implementation)
        self.assertIn("exclude the producer", self.contract)

    def test_simple_is_a_main_session_exception_not_a_new_entry(self):
        entry = read("skills/workflow/cook/SKILL.md")
        style = read("output-styles/shode-house.md")
        self.assertIn("Fast path** (Simple, 0 children) = inspect", entry)
        self.assertIn("Simple is the fast path: main edits and runs a targeted check with zero children.", self.contract)
        self.assertIn("Main classifies, no classifier worker", self.contract)
        self.assertIn("Simple: main + targeted check, zero children", style)
        self.assertNotIn("dispatch one genuine", entry)

    def test_simple_requires_positive_evidence_and_escalates_in_context(self):
        entry = read("skills/workflow/cook/SKILL.md")
        self.assertIn("one local deterministic change (one code file + direct tests) · clear behaviour", entry)
        self.assertIn("One unknown → full workflow", entry)
        for clause in (
            "runnable focused", "check and no required independent gate",
            "Unclear risk or new boundary: stop Simple",
            "name the gate, carry task/pin and evidence",
            "Missing required worker → BLOCKED",
            "UI, schema or migration, dependency manifest/lockfile changes",
        ):
            self.assertIn(clause, self.contract)

    def test_simple_does_not_authorize_self_review_or_skip_protected_gates(self):
        entry = read("skills/workflow/cook/SKILL.md")
        self.assertIn("never drops a triggered role or a gate", entry)
        self.assertIn("Simple checks its own scoped diff and test, not independent acceptance", entry)
        for clause in (
            "Bounded implementation requires a separate standards reviewer plus triggered axes",
            "is mandatory when Phase 1c applies",
            "one fresh worker per applicable axis",
            "Self-review and producer PASS never count",
        ):
            self.assertIn(clause, self.contract)
