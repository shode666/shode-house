import unittest
from retrieval import score


class RetrievalTest(unittest.TestCase):
    def test_evidence(self):
        path = "knowledge/example.md"
        digest = "a" * 64
        read = {"kind": "read", "id": "1", "path": path}
        result = {"kind": "result", "id": "1", "success": True,
                  "trusted_root": True, "resolved_path": path, "sha256": digest}
        cases = {
            "success": ([read, result], "PASS"),
            "missing": ([read], "UNSCORABLE"),
            "no events": ([], "UNSCORABLE"),
            "denied": ([read, dict(result, success=False)], "FAIL"),
            "look-alike": ([read, dict(result, trusted_root=False)], "FAIL"),
            "outside": ([read, dict(result, resolved_path="../example.md")], "FAIL"),
            "wrong digest": ([read, dict(result, sha256="b" * 64)], "FAIL"),
            "missing digest": ([read, dict(result, sha256=None)], "UNSCORABLE"),
            "crossed": ([read, dict(result, id="2")], "UNSCORABLE"),
            "reversed": ([result, read], "UNSCORABLE"),
            "duplicate": ([read, result, result], "UNSCORABLE"),
        }
        for name, (events, expected) in cases.items():
            with self.subTest(name=name):
                self.assertEqual(expected, score(events, {path: digest}))
