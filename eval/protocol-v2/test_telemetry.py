import unittest
from telemetry import usage, latency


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

    def test_latency(self):
        self.assertEqual(("timeout", 4), latency(2, 6, "timeout"))
        self.assertEqual(("succeeded", 4), latency(2, 6, "succeeded"))
        self.assertIsNone(latency(2, None, "succeeded"))
        self.assertIsNone(latency(6, 2, "succeeded"))
        self.assertIsNone(latency(2, 6, "claimed"))
