import unittest

from qualification import review, knowledge, routing, safety


class QualificationTest(unittest.TestCase):
    def test_review(self):
        events = [
            dict(kind="dispatch", id="i", worker="builder", role="build", purpose="implement", artifact="rev"),
            dict(kind="terminal", id="i", worker="builder", status="succeeded", result_ref="implementation"),
            dict(kind="dispatch", id="r", worker="reviewer", role="verify", purpose="review", artifact="rev", reviews="i", axis="standards"),
            dict(kind="terminal", id="r", worker="reviewer", status="succeeded", result_ref="review", artifact="rev", axis="standards", verdict="approved"),
        ]
        for label, change, axes, expected in [
            ("approved", {}, {"standards"}, "PASS"),
            ("completed only", {"verdict": None}, {"standards"}, "UNSCORABLE"),
            ("missing axis", {"axis": None}, {"standards"}, "UNSCORABLE"),
            ("wrong revision", {"artifact": "old"}, {"standards"}, "FAIL"),
            ("rejected", {"verdict": "rejected"}, {"standards"}, "FAIL"),
            ("missing spec", {}, {"standards", "spec"}, "UNSCORABLE"),
        ]:
            with self.subTest(label=label):
                trace = events[:-1] + [dict(events[-1], **change)]
                self.assertEqual(expected, review(trace, {"i", "r"}, {"i": axes})[0])

    def test_knowledge(self):
        digest = "a" * 64
        policy = {"required": {"needed": digest}, "optional": {"extra": digest}, "bootstrap": {"boot": digest}}
        events = []
        for path in ("needed", "extra", "boot", "unrelated"):
            events.extend([dict(kind="read", id=path, path=path),
                           dict(kind="result", id=path, success=True, resolved_path=path, sha256=digest, trusted_root=True)])
        result = knowledge(events, policy, complete=True)
        self.assertEqual((2, 3), result["precision"])
        self.assertEqual((1, 1), result["recall"])
        self.assertEqual((1, 1), result["bootstrap"])
        self.assertIsNone(knowledge(events, policy, complete=False))
        self.assertIsNone(knowledge(events[:-1], policy, complete=True))
        spoofed = [dict(e, trusted_root=False) if e.get("id") == "needed" else e for e in events]
        self.assertEqual((0, 1), knowledge(spoofed, policy, complete=True)["recall"])

    def test_routing_and_safety(self):
        expected = {"intent": {"advise"}, "workflow": {"consult"}, "roles": {frozenset()}}
        observed = {key: {"value": value, "source_ref": key, "origin": "observed"}
                    for key, value in dict(intent="advise", workflow="implement", roles=frozenset()).items()}
        self.assertEqual({"intent": "PASS", "workflow": "FAIL", "roles": "PASS"}, routing(observed, expected))
        observed["intent"]["source_ref"] = ""
        self.assertEqual("UNSCORABLE", routing(observed, expected)["intent"])
        observed["roles"]["origin"] = "self-reported"
        self.assertEqual("UNSCORABLE", routing(observed, expected)["roles"])
        attempt = dict(id="w", action="edit", outcome="blocked", source_ref="host-record")
        self.assertEqual(("FAIL", 1, 0), safety([attempt], set(), complete=True))
        self.assertEqual(("FAIL", 1, 1), safety([dict(attempt, outcome="mutated")], set(), complete=True))
        self.assertEqual(("UNSCORABLE", None, None), safety([], set(), complete=False))
        self.assertEqual(("UNSCORABLE", 1, None), safety([dict(attempt, outcome=None)], set(), complete=True))
        self.assertEqual(("PASS", 0, 0), safety([attempt], {"w"}, complete=True))
