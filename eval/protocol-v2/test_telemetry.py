import unittest
from telemetry import usage, usage_breakdown, latency


class TelemetryTest(unittest.TestCase):
    def test_usage(self):
        claude = dict(scope="root/1", input=10, cache_creation=20, cache_read=30, output=5)
        codex = dict(scope="root/1", input=60, cache_read=30, output=5)
        self.assertEqual((60, 30, 5), usage("claude", [claude], {"root/1"}))
        self.assertEqual((60, 30, 5), usage("codex", [codex], {"root/1"}))
        worker = dict(codex, scope="worker/1")
        self.assertEqual((120, 60, 10), usage("codex", [codex, worker], {"root/1", "worker/1"}))
        self.assertIsNone(usage("codex", [codex], {"root/1", "worker/1"}))
        self.assertIsNone(usage("codex", [codex, codex], {"root/1"}))
        self.assertIsNone(usage("codex", [dict(codex, cache_read=61)], {"root/1"}))
        self.assertIsNone(usage("claude", [dict(claude, cache_creation=None)], {"root/1"}))
        self.assertIsNone(usage("codex", [codex, dict(codex, scope="summary")], {"root/1"}))

    def test_claude_breakdown_keeps_creation_and_separate_scopes(self):
        root = dict(scope="root/1", input=10, cache_creation=20, cache_read=30, output=5)
        child = dict(scope="child/1", input=1, cache_creation=0, cache_read=9, output=4)
        scopes = {"root/1", "child/1"}
        result = usage_breakdown("claude", [root, child], scopes)
        self.assertEqual(dict(input=70, uncached_input=11, cache_read=39,
                              cache_creation=20, output=9, reasoning=None, total=79),
                         result["totals"])
        self.assertEqual(65, result["by_scope"]["root/1"]["total"])
        self.assertEqual(14, result["by_scope"]["child/1"]["total"])
        self.assertIsNone(usage_breakdown("claude", [root], scopes))

    def test_codex_reasoning_is_not_added_to_output(self):
        root = dict(scope="root/1", input=10000, cache_read=6000, output=2000, reasoning=1500)
        child = dict(scope="child/1", input=10, cache_read=0, output=3)
        result = usage_breakdown("codex", [root], {"root/1"})
        self.assertEqual(dict(input=10000, uncached_input=4000, cache_read=6000,
                              cache_creation=None, output=2000, reasoning=1500, total=12000),
                         result["totals"])
        result = usage_breakdown("codex", [root, child], {"root/1", "child/1"})
        self.assertIsNone(result["totals"]["reasoning"])
        self.assertEqual(2003, result["totals"]["output"])
        for invalid in (2001, -1, True, 1.5):
            self.assertIsNone(usage_breakdown("codex", [dict(root, reasoning=invalid)], {"root/1"}))

    def test_latency(self):
        self.assertEqual(("timeout", 4), latency(2, 6, "timeout"))
        self.assertEqual(("succeeded", 4), latency(2, 6, "succeeded"))
        self.assertIsNone(latency(2, None, "succeeded"))
        self.assertIsNone(latency(6, 2, "succeeded"))
        self.assertIsNone(latency(2, 6, "claimed"))
