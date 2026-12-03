import unittest

from native_entry import ENTRY, HOSTS, score


class NativeEntryTest(unittest.TestCase):
    def test_normalized_contract(self):
        revision = "a" * 40
        for host in HOSTS:
            invocation = dict(session_id="fresh", entry=ENTRY, outcome="succeeded")
            sample = dict(origin="native-observed", host=host, host_version="fixture",
                          revision=revision, session_id="fresh", inventory_complete=True,
                          public_entries=[ENTRY], inventory_ref="fixture:1",
                          invocation_ref="fixture:2", invocation=invocation)
            cases = [
                ({}, "PASS"),
                ({"origin": "synthetic"}, "UNSCORABLE"),
                ({"invocation": None}, "UNSCORABLE"),
                ({"invocation_ref": ""}, "UNSCORABLE"),
                ({"inventory_complete": False}, "UNSCORABLE"),
                ({"public_entries": [ENTRY, "shode-house:legacy"]}, "FAIL"),
                ({"revision": "b" * 40}, "FAIL"),
                ({"invocation": dict(invocation, session_id="other")}, "FAIL"),
                ({"invocation": dict(invocation, entry="shode-house:legacy")}, "FAIL"),
                ({"invocation": dict(invocation, outcome="timeout")}, "FAIL"),
            ]
            for change, expected in cases:
                with self.subTest(host=host, change=change):
                    self.assertEqual(expected, score(dict(sample, **change), host, revision))
