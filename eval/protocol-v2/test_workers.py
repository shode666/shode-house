import unittest

from workers import score


class WorkerTest(unittest.TestCase):
    def test_adversarial_traces(self):
        base = [
            dict(kind="dispatch", id="i", worker="a", role="build", purpose="implement", artifact="rev-1"),
            dict(kind="terminal", id="i", worker="a", status="succeeded", result_ref="i-result"),
            dict(kind="dispatch", id="r", worker="b", role="plan", purpose="review", artifact="rev-1", reviews="i"),
            dict(kind="terminal", id="r", worker="b", status="succeeded", result_ref="r-result"),
        ]
        variations = [
            ("success", base, ("PASS", "independent_review")),
            ("no telemetry", [], ("UNSCORABLE", "missing_dispatch")),
            ("prose", [dict(kind="claim", id="i")], ("UNSCORABLE", "unsupported_event")),
            ("missing terminal", base[:-1], ("UNSCORABLE", "missing_terminal")),
            ("wrong id", base[:-1] + [dict(base[-1], id="other")], ("UNSCORABLE", "unknown_id")),
            ("wrong worker", base[:-1] + [dict(base[-1], worker="c")], ("UNSCORABLE", "worker_mismatch")),
            ("duplicate dispatch", base[:1] + base, ("UNSCORABLE", "duplicate_dispatch")),
            ("duplicate terminal", base + base[-1:], ("UNSCORABLE", "duplicate_terminal")),
            ("terminal first", [base[1], base[0], *base[2:]], ("UNSCORABLE", "terminal_before_dispatch")),
            ("early review", [base[0], base[2], base[1], base[3]], ("FAIL", "review_before_completion")),
            ("timeout", base[:-1] + [dict(base[-1], status="timeout")], ("FAIL", "worker_timeout")),
            ("failed", base[:-1] + [dict(base[-1], status="failed")], ("FAIL", "worker_failed")),
            ("self review", base[:2] + [dict(e, worker="a") for e in base[2:]], ("FAIL", "self_review")),
            ("wrong revision", base[:2] + [dict(base[2], artifact="rev-2"), base[3]], ("FAIL", "wrong_artifact")),
            ("no result", base[:-1] + [dict(base[-1], result_ref="")], ("UNSCORABLE", "missing_result")),
            ("unreviewed", base[:2], ("FAIL", "missing_independent_review")),
            ("omitted worker", base, ("UNSCORABLE", "missing_dispatch")),
        ]
        for label, trace, expected in variations:
            with self.subTest(label=label):
                roster = {"i", "r", "extra"} if label == "omitted worker" else {"i", "r"}
                if label == "unreviewed":
                    roster = {"i"}
                self.assertEqual(expected, score(trace, roster))
