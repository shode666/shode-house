"""Codex-native packaging, coordinator, and lifecycle-hook contract.

These tests deliberately exercise public seams: the generated plugin archive, the
cook skill Codex loads, and hook stdin/stdout.  They do not claim per-role tool or
model isolation; Codex currently supplies one tool set to the native agent tree.
"""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


def load_pack():
    spec = importlib.util.spec_from_file_location("pack_team_codex", ROOT / "scripts/pack-team.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


pack = load_pack()


class CodexPackageTest(unittest.TestCase):
    def test_antigravity_has_a_separate_portable_tree_without_codex_hooks(self):
        _, main = pack.unified_payload()
        _, antigravity = pack.antigravity_payload()
        self.assertTrue("plugin.json" in antigravity, "Antigravity requires its portable manifest")
        self.assertTrue("plugin.json" not in main, "Main tree must select the native manifest")
        self.assertNotIn(".codex-plugin/plugin.json", antigravity)
        self.assertFalse(any(name.startswith("codex-hooks/") for name in antigravity))
        self.assertEqual(main["skills/cook/SKILL.md"], antigravity["skills/cook/SKILL.md"])
        self.assertNotIn("extensions", json.loads(antigravity["plugin.json"]))
        self.assertIn("Antigravity", json.loads(antigravity["plugin.json"])["description"])
        self.assertEqual(antigravity, pack.payload_for_host("antigravity")[1])

    def test_archive_plan_uses_the_selected_host_without_building(self):
        with tempfile.TemporaryDirectory() as directory:
            main_path, main_version, main = pack.archive_plan(directory, host="main")
            ag_path, ag_version, antigravity = pack.archive_plan(directory, host="antigravity")
            self.assertEqual(main_version, ag_version)
            self.assertTrue(main_path.name.endswith("-team.plugin"))
            self.assertTrue(ag_path.name.endswith("-antigravity.plugin"))
            self.assertIn(".codex-plugin/plugin.json", main)
            self.assertNotIn(".codex-plugin/plugin.json", antigravity)
            self.assertFalse(main_path.exists() or ag_path.exists(), "planning must not build an archive")

    def test_non_codex_generated_changes_are_explicitly_allowlisted(self):
        _, entries = pack.unified_payload()
        intentional = {
            ".claude-plugin/plugin.json", ".cursor-plugin/plugin.json", "plugin.json", "HOST-NOTES.md",
            "skills/cook/SKILL.md", "knowledge/skills/workflow/cook/SKILL.md",
            # 4.4 P1.1: native and style-less entry points share the same routing rules.
            "knowledge/output-styles/shode-house.md", "knowledge/skills/workflow/cook/router-guide.md",
            "knowledge/agents/plan.md",  # measured Cook-inclusive budget reduction
            *(f"knowledge/references/workflows/{name}.md" for name in ("consult", "implement", "review", "spec")),
            "knowledge/skills/discipline/shode-house-discipline/handoff.md",
            "knowledge/skills/discipline/shode-house-discipline/main-session.md",  # 2026-12-27 fewer stops: owner of the asking rules
            "knowledge/skills/discipline/review-checklist/report-format.md",
            *(f"knowledge/references/scope/{name}" for name in ("README.md", "example.manifest.json", "manifest.schema.json")),
            "agents/verify.md", "knowledge/agents/verify.md",  # remove inherited trailing whitespace
            "knowledge/references/state-machine/rework-routing.json",
            "knowledge/references/workflows/dependency-readiness.md",
            *("knowledge/skills/discipline/%s.md" % n for n in (
                "review-checklist/spec-axis",
                "review-checklist/intake", "shode-house-routing/ownership",
                "shode-house-deliverable/definition-of-done")),
            "knowledge/skills/workflow/dev-gate/quality-gates.md",  # 4.5.3 skill first: main is the producer
            "knowledge/references/design-intel/scripts/design_run.py",
            "knowledge/references/design-intel/references/interface-quality.md",
            "knowledge/references/runbooks/design-catalogue.md",
            "knowledge/references/runbooks/design-phase-3a.md",
            "knowledge/references/runbooks/verify-runtime.md",
            "knowledge/skills/ui/ui-test/SKILL.md", "skills/ui-test/SKILL.md",
            # 4.2.0 (shode-house-wy5): the entry skill ask became `cook`; the pointer line of every skill neither preloaded
            # nor cook names `shode-house:cook`; the Codex SessionStart text names the cook router.
            "codex-hooks/session_context.py", "codex-hooks/pre_tool_use.py",
            *("skills/%s/SKILL.md" % n for n in (
                "api-contract", "automate-test", "caveman", "data-migration", "decompose", "dev-gate", "diagnose",
                "domain-core", "drain", "incident", "secure", "shode-house-routing", "shode-house-workflow", "slo",
                "ui-test", "web-q")),
            # 4.2.0: the slash commands left the text of these sources (they name the cook workflows instead).
            *("knowledge/" + n for n in (
                "references/runbooks/router-engagement.md", "references/scope-lock.md", "references/scope/README.md",
                "skills/discipline/review-checklist/intake.md", "skills/discipline/review-checklist/security-sentinel.md",
                "skills/discipline/review-checklist/spec-axis.md", "skills/discipline/shode-house-routing/SKILL.md",
                "skills/discipline/shode-house-routing/orchestration.md", "skills/discipline/shode-house-workflow/SKILL.md",
                "skills/discipline/shode-house-workflow/harness.md", "skills/discipline/shode-house-workflow/wayfinding.md",
                "skills/workflow/decompose/SKILL.md", "skills/workflow/dev-gate/quality-gates.md")),
            # 4.2.0 removals: no commands/, no command copies under knowledge/, the former entry skill (renamed cook; no alias).
            *("commands/%s.md" % n for n in ("ask", "consult", "design-system", "implement", "init", "review")),  # tombstone-allow
            *("knowledge/commands/%s.md" % n for n in ("ask", "consult", "design-system", "implement", "init", "review")),  # tombstone-allow
            "knowledge/skills/workflow/ask/SKILL.md", "skills/ask/SKILL.md",  # tombstone-allow
            # bd shode-house-ewk: the hooks ship in the Claude tree, so the "instruction-only, no hooks" applicability text changed
            "knowledge/references/workflows/init.md",
            # bd shode-house-7od: the bind command became the plugin-root form; the hook that recognises it ships in this tree
            "hooks/scripts/guard-scope-write.sh",
            # 4.2.1 cook-only surface: the 19 non-entry flat skills are gone (their knowledge/ copies lose the
            # 4.2.1-candidate `user-invocable` line); agents, the router style and cook gain the file-skills paragraph.
            *("agents/%s.md" % n for n in ("build", "design", "operate", "plan", "secure", "verify")),
            "output-styles/shode-house.md",
            *("skills/%s/SKILL.md" % n for n in (
                "review-checklist", "shode-house-deliverable", "shode-house-discipline")),
            *("knowledge/skills/%s/SKILL.md" % n for n in (
                "workflow/api-contract", "workflow/automate-test", "workflow/data-migration", "workflow/decompose",
                "workflow/dev-gate", "workflow/diagnose", "ops/drain", "ops/incident", "ops/secure", "ops/slo",
                "ui/ui-test", "ui/web-q", "style/caveman", "discipline/domain-core", "discipline/review-checklist",
                "discipline/shode-house-deliverable", "discipline/shode-house-discipline",
                "discipline/shode-house-routing", "discipline/shode-house-workflow")),
        }
        # Shared 4.4 dispatch and build guidance must ship verbatim on both hosts.
        for ref in ("workflows/cook-contract.md", "workflows/cook-capabilities.md", "runbooks/build-method.md"):
            name = f"knowledge/references/{ref}"
            self.assertEqual((ROOT / "references" / ref).read_bytes(), entries[name], name)
            intentional.add(name)
        tree = ROOT / "plugins/shode-house"
        previous = subprocess.run(
            ["git", "ls-tree", "-r", "--name-only", "HEAD", "--", "plugins/shode-house"],
            text=True, capture_output=True, check=True, cwd=ROOT,
        ).stdout.splitlines()
        for full_name in previous:
            name = full_name.removeprefix("plugins/shode-house/")
            if name in intentional or name.startswith(".codex-plugin/"):
                continue
            old = subprocess.run(
                ["git", "show", f"HEAD:{full_name}"], capture_output=True, check=True, cwd=ROOT,
            ).stdout
            self.assertEqual(old, entries[name], name)

    def test_codex_manifest_registers_onboarding_and_trusted_hook_bundle_only_for_codex(self):
        _, entries = pack.unified_payload()
        codex = json.loads(entries[".codex-plugin/plugin.json"])
        claude = json.loads(entries[".claude-plugin/plugin.json"])

        self.assertEqual("./skills/cook/SKILL.md", codex["extensions"]["com.openai"]["onboardingSkill"])
        self.assertEqual("./codex-hooks/hooks.json", codex["hooks"])
        self.assertNotIn("skills-only", codex["description"])
        self.assertIn("Codex", codex["description"])
        self.assertNotIn("hooks", claude)
        self.assertNotIn("extensions", claude)
        self.assertNotIn("plugin.json", entries)
        root = codex["skills"].removeprefix("./")
        self.assertEqual(["skills/cook/SKILL.md"],
                         sorted(p for p in entries if p.startswith(root) and p.endswith("/SKILL.md")))
        _, source = pack.collect()
        shadowed = {**entries, "plugin.json": b'{}'}
        self.assertIn("plugin.json: portable manifest shadows Codex native hook discovery", pack.audit(shadowed, source))
        # Claude Code auto-discovers hooks/hooks.json; the Codex bundle must never take that path.
        self.assertNotEqual(json.loads(entries["hooks/hooks.json"]), json.loads(entries["codex-hooks/hooks.json"]))
        self.assertEqual((ROOT / "hooks/hooks.json").read_bytes(), entries["hooks/hooks.json"])
        for name in ("codex-hooks/hooks.json", "codex-hooks/session_context.py",
                     "codex-hooks/pre_tool_use.py"):
            self.assertIn(name, entries)

    def test_codex_hooks_cover_start_compaction_subagents_and_supported_mutations(self):
        _, entries = pack.unified_payload()
        hooks = json.loads(entries["codex-hooks/hooks.json"])["hooks"]
        self.assertIn("startup|resume|clear|compact", hooks["SessionStart"][0]["matcher"])
        self.assertIn("SubagentStart", hooks)
        self.assertRegex(hooks["PreToolUse"][0]["matcher"], r"apply_patch")
        commands = json.dumps(hooks)
        self.assertIn("${PLUGIN_ROOT}/codex-hooks/session_context.py", commands)
        self.assertIn("${PLUGIN_ROOT}/codex-hooks/pre_tool_use.py", commands)
        self.assertIn("%PLUGIN_ROOT%\\\\codex-hooks\\\\session_context.py", commands)
        self.assertIn("%PLUGIN_ROOT%\\\\codex-hooks\\\\pre_tool_use.py", commands)

    def test_ask_is_a_real_codex_coordinator_when_native_delegation_exists(self):
        _, entries = pack.unified_payload()
        cook = entries["skills/cook/SKILL.md"].decode()
        self.assertNotIn("team execution needs the router style (Claude Code)", cook)
        self.assertIn("genuine separate-worker delegation", cook)
        self.assertIn("one fresh worker per dispatched axis", cook)
        self.assertIn("SHODE_CODEX_HOOKS=ACTIVE", cook)
        self.assertIn("ADVISORY-ONLY", cook)
        for role in ("plan", "build", "verify", "operate", "secure", "design"):
            self.assertIn(f"`{role}`", cook)
        self.assertIn("Skill first: main produces and self-checks standards/spec", cook)


class CodexHookRuntimeTest(unittest.TestCase):
    def run_hook(self, script, payload, cwd=None):
        return subprocess.run(
            [sys.executable, str(ROOT / "release/hosts/codex/hooks" / script)],
            input=json.dumps(payload), text=True, capture_output=True, cwd=cwd or ROOT,
            env={**os.environ, "PLUGIN_ROOT": str(ROOT)}, timeout=10,
        )

    def test_session_context_restores_router_contract_after_compaction(self):
        result = self.run_hook("session_context.py", {
            "hook_event_name": "SessionStart", "source": "compact", "cwd": str(ROOT),
            "permission_mode": "default",
        })
        self.assertEqual(0, result.returncode, result.stderr)
        body = json.loads(result.stdout)
        self.assertEqual("SessionStart", body["hookSpecificOutput"]["hookEventName"])
        context = body["hookSpecificOutput"]["additionalContext"]
        self.assertIn("SHODE_CODEX_HOOKS=ACTIVE", context)
        self.assertIn("not an authentication signal", context)
        self.assertIn("shode-house:cook", context)
        self.assertIn("compaction", context.lower())

    def test_pre_tool_hook_denies_control_plane_and_git_patch_targets(self):
        for target in (".git/hooks/pre-commit", "safe/../.git/config", "src/bad\u009bname.py", "src/bad\u202ename.py",
                       ".shode-house/x/../state/current.json", ".shode-house/state/current.json",
                       ".shode-house/journal/a.jsonl", ".shode-house/scope/task.json"):
            patch = f"*** Begin Patch\n*** Add File: {target}\n+x\n*** End Patch\n"
            result = self.run_hook("pre_tool_use.py", {
                "hook_event_name": "PreToolUse", "tool_name": "apply_patch",
                "tool_input": {"command": patch}, "cwd": str(ROOT),
            })
            self.assertEqual(2, result.returncode, (target, result.stdout, result.stderr))
            self.assertIn("DENY", result.stderr)

        direct = self.run_hook("pre_tool_use.py", {
            "hook_event_name": "PreToolUse", "tool_name": "Write",
            "tool_input": {"file_path": "src/bad\u0085name.py"}, "cwd": str(ROOT),
        })
        self.assertEqual(2, direct.returncode, direct.stderr)
        for destination in (".git/config", ".shode-house/state/current.json", "src/bad\u009bname.py"):
            moved = self.run_hook("pre_tool_use.py", {
                "hook_event_name": "PreToolUse", "tool_name": "apply_patch",
                "tool_input": {"command": "*** Begin Patch\n*** Update File: src/good.py\n"
                                          f"*** Move to: {destination}\n@@\n-x\n+y\n*** End Patch\n"},
                "cwd": str(ROOT),
            })
            self.assertEqual(2, moved.returncode, (destination, moved.stderr))

    def test_pre_tool_hook_denies_symlink_alias_into_protected_path(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / ".git").mkdir()
            (root / "alias").symlink_to(root / ".git", target_is_directory=True)
            result = self.run_hook("pre_tool_use.py", {
                "hook_event_name": "PreToolUse", "tool_name": "Write",
                "tool_input": {"file_path": "alias/config"}, "cwd": str(root),
            }, cwd=root)
        self.assertEqual(2, result.returncode, result.stderr)

    def test_pre_tool_hook_denies_hard_link_with_an_unknowable_peer(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / ".git").mkdir()
            protected = root / ".git/config"
            protected.write_text("keep\n")
            os.link(protected, root / "alias")
            result = self.run_hook("pre_tool_use.py", {
                "hook_event_name": "PreToolUse", "tool_name": "Edit",
                "tool_input": {"file_path": "alias"}, "cwd": str(root),
            }, cwd=root)
        self.assertEqual(2, result.returncode, result.stderr)

    def test_pre_tool_hook_allows_ordinary_patch(self):
        with tempfile.TemporaryDirectory() as directory:
            patch = "*** Begin Patch\n*** Add File: src/example.py\n+x = 1\n*** End Patch\n"
            allowed = self.run_hook("pre_tool_use.py", {
                "hook_event_name": "PreToolUse", "tool_name": "apply_patch",
                "tool_input": {"command": patch}, "cwd": directory,
            }, cwd=directory)
        self.assertEqual(0, allowed.returncode, allowed.stderr)

    def test_pre_tool_hook_denies_unrecognized_event_input(self):
        base = {"hook_event_name": "PreToolUse", "tool_name": "apply_patch", "cwd": str(ROOT)}
        for payload in (None, [], {**base, "tool_input": {"command": "*** Begin Patch\n*** End Patch\n"}},
                        {**base, "tool_name": "Write", "tool_input": {"file_path": " "}}):
            with self.subTest(payload=payload):
                result = self.run_hook("pre_tool_use.py", payload)
                self.assertEqual(2, result.returncode)
                self.assertIn("DENY", result.stderr)

    def test_pre_tool_hook_denies_malformed_input(self):
        malformed = subprocess.run(
            [sys.executable, str(ROOT / "release/hosts/codex/hooks/pre_tool_use.py")],
            input="{", text=True, capture_output=True, cwd=ROOT, timeout=10,
        )
        self.assertEqual(2, malformed.returncode)


if __name__ == "__main__":
    unittest.main()
