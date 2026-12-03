import unittest

from host_observations import claude_read_results, codex_discovery


class HostObservationsTest(unittest.TestCase):
    def test_read_result(self):
        call = {"type": "assistant", "message": {"content": [
            {"type": "tool_use", "name": "Read", "id": "r", "input": {"file_path": "/fixture/readme"}}]}}
        result = {"type": "user", "message": {"content": [
            {"type": "tool_result", "tool_use_id": "r", "content": "fixture"}]}}
        self.assertEqual({"r": ("/fixture/readme", "fixture")}, claude_read_results([call, result]))
        self.assertIsNone(claude_read_results([result, call]))
        self.assertIsNone(claude_read_results([call, result, result]))
        self.assertIsNone(claude_read_results([call, dict(result, parent_tool_use_id="other")]))
        result["message"]["content"][0]["is_error"] = True
        self.assertEqual({}, claude_read_results([call, result]))

    def test_discovery(self):
        plugin = dict(summary=dict(id="shode-house@shode-house", installed=True, enabled=True),
                      skills=[dict(name="shode-house:cook", enabled=True)])
        self.assertEqual(["shode-house:cook"], codex_discovery(dict(result=dict(plugin=plugin))))
        plugin["summary"]["enabled"] = False
        self.assertIsNone(codex_discovery(dict(result=dict(plugin=plugin))))
