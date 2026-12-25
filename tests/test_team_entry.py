"""Structural routing regression, not behavioral or host-parity proof.

Role inventory comes from the frozen 3.15 baseline (minus RETIRED) plus every agents/*.md on disk
(v4 ADR §7 W1: sets read from files, so a new or retired role flips the check by data); the
entrypoint must route to every role and every declared prerequisite -- bare or `<plugin>:<name>` --
must exist in shipped buckets.
Mutation cases prove that missing knowledge cannot silently pass this check.
"""
import importlib.util
import json
from pathlib import Path
import re
import unittest
import subprocess

ROOT = Path(__file__).resolve().parents[1]


# v4 persona rename (ADR iter5 §5.3, UD R9): the explicit 3.x persona -> 4.0 agent id mapping. Pinned here
# on purpose (not derived from the file under test): ownership.md § Formerly must equal it, and every 3.x
# pinned row is compared after this rename, so a dropped owner/phase/domain row still turns red.
PERSONA_TO_AGENT = {
    "Oliver": "router", "Patrick": "product-manager", "Bella": "business-analyst", "Sara": "solution-architect",
    "Stan": "staff-engineer", "Sentinel": "security-engineer", "Dave": "developer", "Chris": "code-reviewer",
    "Quinn": "qa-engineer", "Aaron": "devops-engineer", "Uma": "ux-ui-designer", "Reggie": "sre-engineer",
    "Felix": "fintech-expert", "Elena": "erp-expert", "Sam": "sap-expert", "Tara": "trading-expert",
    "Iris": "insurance-expert", "Brooke": "booking-expert", "Emma": "ecommerce-expert",
}


def formerly_map(root=ROOT):
    """The `formerly` table of ownership.md as parsed from the file (compared with PERSONA_TO_AGENT)."""
    path = root / "skills/discipline/shode-house-routing/ownership.md"
    text = path.read_text()
    if "## Formerly" not in text:
        return {}
    table = text[text.index("## Formerly"):].split("\n### ", 1)[0]
    return dict(re.findall(r"^\| ([A-Z][a-z]+) \| ([a-z][a-z-]*)", table, re.M))


# 4.0.1 (shode-house-jni): the 18 agent ids became 6 types. The same pinned rename, one step further: each 4.0.0 id as it
# reads in the 3.x row becomes the phrase the 4.0.1 text uses for it (type + mode/axis/reference). Pinned here on purpose,
# like PERSONA_TO_AGENT, so a dropped owner/phase/domain row still turns red after the roster change.
AGENT_TO_TYPE = {
    "developer": "`build`", "staff-engineer": "`build` (staff-grade brief)",
    "product-manager": "`plan` (discover mode)", "business-analyst": "`plan` (requirements mode)",
    "solution-architect": "`plan` (architecture mode)",
    "code-reviewer": "`verify` (standards axis)", "qa-engineer": "`verify` (runtime axis)",
    "security-engineer": "`secure`", "ux-ui-designer": "`design`",
    "devops-engineer": "`operate` (deploy mode)", "sre-engineer": "`operate` (reliability mode)",
    **{f"{d}-expert": f"`plan` with the {d} domain reference" for d in
       ("fintech", "erp", "sap", "trading", "insurance", "booking", "ecommerce")},
}


def v4_names(line):
    """Old pinned rows are compared after the explicit renames (persona -> 4.0.0 id -> 4.0.1 type); a no-op on a 3.x tree."""
    if not formerly_map():
        return line
    pat = re.compile(r"(?<![A-Za-z0-9_.-])(" + "|".join(map(re.escape, PERSONA_TO_AGENT)) + r")(?![A-Za-z0-9_])")
    line = pat.sub(lambda m: PERSONA_TO_AGENT[m.group(1)], line)
    ids = "|".join(sorted(AGENT_TO_TYPE, key=len, reverse=True))
    # a run `a/b/c` of ids is the unique list of their types; `agents/<id>.md` is `agents/<type>.md`
    run = re.compile(r"(?<![\w./:-])((?:%s)(?:/(?:%s))+)(?![\w/-])" % (ids, ids))
    kind = lambda n: re.match(r"`(\w+)`", AGENT_TO_TYPE[n]).group(1)

    def runfix(m):
        seen = []
        for n in m.group(1).split("/"):
            seen += [kind(n)] if kind(n) not in seen else []
        return "/".join("`%s`" % s for s in seen)
    line = run.sub(runfix, line)
    line = re.sub(r"agents/(%s)\.md" % ids, lambda m: "agents/%s.md" % kind(m.group(1)), line)
    bare = re.compile(r"(?<![\w./:-])(`?)(%s)(`?)(?![\w/-]|\.md|\.json|\.sh)" % ids)
    return bare.sub(lambda m: AGENT_TO_TYPE[m.group(2)], line)


# 3.x lines the 4.0 tree rewrites rather than renames: each one is replaced by the pinned 4.0 line(s),
# asserted in its place (never just skipped).
V4_ROSTER = {  # superseded by the 4.0.1 roster + § Formerly
    "- **Core (12)**": (
        "- **Router**: the main session under `output-styles/shode-house.md`; routes, gates, relays and closes. "
        "It is not a spawnable agent.",
        "- `plan` \u2014 discover (Why + What) \u00b7 requirements + AC \u00b7 architecture/ADR/NFR \u00b7 the spec review axis \u00b7 "
        "domain consult and the domain review axis (a `references/domain/<domain>.md` reference loaded through "
        "`shode-house:domain-core`)",
        "- `build` \u2014 implementation (parallel `build#N`) \u00b7 refactor \u00b7 behaviour tests \u00b7 staff-grade briefs "
        "(cross-team consistency, tech radar, refactor strategy)",
        "- `verify` \u2014 the runtime axis, and the standards axis when dispatched (never one spawn for both)",  # 4.5.3 skill first
        "- `operate` \u2014 CI/CD, IaC, deploy (Phase 5) \u00b7 SLO, incident, runbook, postmortem (Phase 6)",
        "- `secure` \u2014 Phase 1c threat model \u00b7 the security axis \u00b7 secrets, pen test",
        "- `design` \u2014 UX, design system, WCAG \u00b7 the ui axis (Phase 3a) \u00b7 design-run requests (no Bash)"),
    "- **Domain (7, pluggable)**": (
        "- **Domain (7, pluggable)**: `references/domain/<domain>.md` for fintech \u00b7 erp \u00b7 sap \u00b7 trading \u00b7 "
        "insurance \u00b7 booking \u00b7 ecommerce, loaded by a `plan` spawn through `shode-house:domain-core` "
        "(no domain agent exists).",),
}
V4_REWRITTEN = dict(V4_ROSTER, **{
    "## 👥 ทีม (19 agents": ("## 👥 Team (6 agent types, plus the router)",),  # 6 agent types + router style
    # A8 (tests/test_skill_names.py) reads a backticked agent type after a load verb ("Lazy-load") as a skill load
    "- **Lazy-load**: Dave": ("- **Lazy-load**: build agent อ่าน `references/languages/<lang>.md` เฉพาะภาษาที่ใช้; skill โหลดเมื่อ trigger เท่านั้น",),
    # pointer re-aimed: the orchestrator Harness Contract section is retired
    # 4.2.0 (shode-house-wy5): the retired slash commands are named by their cook workflow; the whole new line is pinned
    "> T-shirt = **internal signal**": (
        "> T-shirt = **internal signal** สำหรับ router decide parallel vs sequential delegation. **ห้ามใช้เป็น time estimate ส่งให้ user** "
        "(per `shode-house-discipline/main-session.md` § No Man-Day). ถ้า user explicit ขอ effort → ใช้ `cook spec --estimate`.",),
    "long run = หลาย bd ต่อเนื่อง.": ("long run = หลาย bd ต่อเนื่อง. enforce ด้วย harness contract (ดู `cook init` rule 11 + "
                                       "`shode-house-workflow/harness.md`):",),
})


def v4_replacement(line):
    """-> the pinned 4.0.1 lines that replace a rewritten 3.x line, or None (line must survive as renamed)."""
    if not formerly_map():
        return None
    return next((new for prefix, new in V4_REWRITTEN.items() if line.startswith(prefix)), None)
PLUGIN = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())["name"]
spec = importlib.util.spec_from_file_location("inventory", ROOT / "tests/test_team_package.py")
inventory = importlib.util.module_from_spec(spec)
spec.loader.exec_module(inventory)


def entry_errors(entry, contents):
    errors = []
    baseline = inventory.required_paths()
    roles = sorted({p for p in baseline if p.startswith("agents/") and p.endswith(".md")}
                   | {p for p in contents if p.startswith("agents/") and p.count("/") == 1 and p.endswith(".md")})
    skills = {Path(p).parent.name: p for p in contents if p.endswith("/SKILL.md")}
    for role in roles:
        if not re.search(r"\|\s*" + re.escape(Path(role).name) + r"\s*\|", entry):
            errors.append("unrouted: " + role)
        body = contents.get(role, "")
        if not body.strip():
            errors.append("missing role: " + role)
            continue
        match = re.search(r"^skills:\s*(\[.*\])$", body, re.M)
        if not match:
            errors.append("missing prerequisites: " + role)
            continue
        for name in json.loads(match.group(1)):
            path = skills.get(name[len(PLUGIN) + 1:] if name.startswith(PLUGIN + ":") else name)
            if not path or not contents[path].strip():
                errors.append("missing prerequisite: " + role + ": " + name)
    # Validate the new entry's literal relative resource pointers.
    for relative in re.findall(r"`(\.\./[^`]+\.md)`", entry):
        path = (ROOT / "skills/workflow/cook" / relative).resolve()
        try:
            key = str(path.relative_to(ROOT))
        except ValueError:
            errors.append("escaped plugin root: " + relative)
            continue
        if key not in contents:
            errors.append("broken entry reference: " + relative)
    return errors


class TeamEntryTest(unittest.TestCase):
    def test_routing_dedup_retains_owner_and_phase_tables(self):
        path = "skills/discipline/shode-house-routing/SKILL.md"
        old = subprocess.check_output(["git", "show", "v3.16.2:" + path], cwd=ROOT, text=True)
        current = (ROOT / path).read_text()
        # These tables assign responsibility; shortening handoff examples must
        # not remove an owner, phase, or domain route.
        for start, end in (
            ("### Domain Selection", "## ⚖️ Conflict Resolution"),
            ("### Single-owner capability matrix", "## 🤝 Handoff Broadcast Protocol"),
            ("## 📋 RACI per Phase", "### Adversarial relation"),
        ):
            section = old[old.index(start):old.index(end)]
            rows = [line for line in section.splitlines() if line.startswith("|") or " → " in line]
            self.assertTrue(rows)
            for row in rows:
                self.assertIn(v4_names(row), current)
        link = "../shode-house-discipline/handoff.md"
        self.assertIn("(" + link + ")", current)
        self.assertTrue(((ROOT / path).parent / link).resolve().is_file())

    def test_language_matrix_retains_released_rows(self):
        old = subprocess.check_output(["git", "show", "v3.16.2:skills/workflow/dev-gate/SKILL.md"], cwd=ROOT, text=True)
        section = old[old.index("### Per-language tool matrix"):old.index("### Gate 1: Format")]
        reference = (ROOT / "skills/workflow/dev-gate/tool-matrix.md").read_text()
        rows = [line for line in section.splitlines() if line.startswith("|")]
        self.assertEqual(10, len(rows))
        for row in rows:
            self.assertIn(row, reference)
        core = (ROOT / "skills/workflow/dev-gate/SKILL.md").read_text()
        self.assertIn("[tool-matrix.md](tool-matrix.md)", core)
        self.assertNotIn(rows[0], core)

    def test_full_diagnosis_reference_preserves_released_instructions(self):
        old = subprocess.check_output(["git", "show", "v3.16.2:skills/workflow/diagnose/SKILL.md"], cwd=ROOT, text=True)
        start = old.index("### 2. Reproduce + Minimise")
        end = old.index("### 4. Fix + Regression test")
        reference = (ROOT / "skills/workflow/diagnose/full-investigation.md").read_text()
        self.assertIn(old[start:end].strip(), reference)
        core = (ROOT / "skills/workflow/diagnose/SKILL.md").read_text()
        self.assertIn("[full-investigation.md](full-investigation.md)", core)
        self.assertNotIn(old[start:end].strip(), core)

    # --- v3.17 P4 thin-router: text moved out of a root must still exist verbatim somewhere loadable ---
    @staticmethod
    def _baseline_body_lines(path, tag="baseline-3.17"):
        old = subprocess.check_output(["git", "show", tag + ":" + path], cwd=ROOT, text=True)
        return [line for line in old.split("---", 2)[2].splitlines() if line.strip()]

    # T-tracker-neutral (8ss.52): the only wording change allowed on a pinned baseline line.
    TRACKER_NEUTRAL = (("log เป็น bd discovered", "log เป็น discovered task"), ("ไม่มี bd id", "ไม่มี task id"),
                       ("bd track", "ticket"), ("bd issue", "ticket"))

    @classmethod
    def _neutral(cls, line):
        for old, new in cls.TRACKER_NEUTRAL:
            line = line.replace(old, new)
        return v4_names(line).strip()   # v4 W7 (S3): skill text carries agent ids (UD R9), same explicit rename

    @classmethod
    def _skill_lines(cls, skill_dir, names=None):
        """Stripped-line SET (not substring): a lost line that is a substring of another still fails."""
        return {line.strip() for line in cls._skill_text(skill_dir, names).splitlines()}

    @staticmethod
    def _skill_text(skill_dir, names=None):
        files = sorted((ROOT / skill_dir).glob("*.md")) if names is None else [ROOT / skill_dir / n for n in names]
        return "\n".join(p.read_text() for p in files)

    def test_dev_gate_router_keeps_every_baseline_line(self):
        d = "skills/workflow/dev-gate"
        lines = self._skill_lines(d)
        dropped = {  # history notes (no rule) + cross-refs re-pointed at the new files + headings of relocated pointer blocks
            "# Dev Gate (TDD + Quality Gates) — v3.0 merged",
            "> Merged from v2 skills: `tdd` + `code-quality` — ลด context, รวม dev-time discipline",
            "> ทุกครั้งที่ตัด (ขั้น 1) หรือใช้ทางลัด → mark ด้วย `shortcut(bd:N):` comment (ดู Gate 3) เพื่อให้ debt harvest เก็บได้",
            "รูปร่างของ interface เองยังไม่นิ่ง (ลึกแค่ไหน seam อยู่ตรงไหน) → ดู § Gate 0 § Deep module",
            "### Per-language tool matrix",
            "## Pre-commit integration (when authorized)",
            "## Hand-off",  # now "## Hand-off + completion boundary"
            # P6 integration: checklist re-aligned with the 11-gate table (the source of truth); the prefix must survive
            '- [ ] **Quality gate ผ่านครบ 11** (Gate 0-10, ดู Part 2): YAGNI · format · lint · type · complexity ≤10 · naming · test · coverage ≥ threshold · doc/comment "why" · security · observability',
            # P5 (8ss.28) byte payment: illustrative hand-off chain, owned by the workflow root (no rule)
            "Dave  ▸ Chris   : impl + smoke (dev-gate passed)",
            "Chris ▸ Quinn   : 7-dim + unit quality vs adopted targets",
        }
        p5 = {  # P5 (8ss.28): whole baseline line -> the whole line that replaces it (must exist verbatim)
            "## Required inputs — refuse without": "## Inputs and decision boundaries",
            'ก่อน hand-off Phase 2 → 3, confirm ทุก checklist. ถ้าขาด **list สิ่งที่ขาด แล้วหยุด** — ห้าม claim "done":':
                "ขาดข้อใด → **list สิ่งที่ขาด แล้วหยุด** ส่งกลับ Oliver:",
            "| Test pass แต่ยังไม่มี CI gate | → `automate-test` | Pyramid ratio + CI threshold + contract test (dev-gate = per-task; automate-test = project-wide) |":
                "| Test pass แต่ยังไม่มี CI gate | → `automate-test` | Pyramid ratio + CI threshold + contract test |",
            "| Code touches frontend | → `ui-test` | E2E + visual + a11y automation (dev-gate ไม่ครอบ visual) |":
                "| Code touches frontend | → `ui-test` | E2E + visual + a11y automation |",
            "| Hand-off Phase 2 → 3b review | → `review-checklist` skill | Chris 7-dim + Quinn integration matrix (used by /implement Phase 3b + /review)":
                "| Hand-off Phase 2 → 3b review | → `shode-house:review-checklist` skill | standards/spec self-check (or dispatch) + triggered axes",
            # 4.5.3 skill first (shode-house-xv4): the producer hands off to a standards check, not a fixed verify spawn
            "Dave ▸ Chris : impl bd-42 (dev-gate passed 1-10)": "producer ▸ standards check : impl bd-42 (dev-gate passed 1-10)",
            '> ถ้า self-check fail → refactor ก่อน hand-off ห้าม "Chris จะ review ให้". Chris จะ reject + bd revision รอบใหม่':
                '> ถ้า self-check fail → refactor ก่อน hand-off ห้าม "standards check จะ review ให้". standards check จะ reject + revision รอบใหม่',
            # 4.2.0 (shode-house-wy5): the retired /review command is named by its cook workflow
            "- `grep -rn 'shortcut(bd' .` / `/review --debt` รวบเป็น ledger → \"later\" ไม่กลาย \"never\"":
                "- `grep -rn 'shortcut(bd' .` / `cook review --debt` รวบเป็น ledger → \"later\" ไม่กลาย \"never\"",
            # v4 W7 (ADR iter5 §7 W7 "namespaced loads"): the load names the plugin skill, the line is otherwise kept
            "- **Production hot-fix P0/P1** — ใช้ `incident` skill ก่อน; dev-gate ตามมาตอน follow-up fix":
                "- **Production hot-fix P0/P1** — ใช้ `shode-house:incident` skill ก่อน; dev-gate ตามมาตอน follow-up fix",
        }
        # 4.2.0: these five migrated rows are now covered by the ordered ladder contract below.
        ladder_migrations = {
            "| 2 | stdlib ทำได้ไหม? | ใช้ stdlib |",
            "| 3 | native platform feature? (`<input type=date>`, `crypto`, ...) | ใช้ native |",
            "| 4 | dep ที่ลงแล้วทำได้? | ใช้ของเดิม ห้ามลง dep ใหม่ |",
            "| 5 | one-liner พอไหม? | เขียนบรรทัดเดียว |",
            '| 6 | ถ้าผ่านทั้งหมด | เขียน "ขั้นต่ำที่ work" เท่านั้น |',
        }
        missing = [l for l in self._baseline_body_lines(d + "/SKILL.md")
                   if self._neutral(l) not in lines and l not in dropped and l not in ladder_migrations
                   and (v4_names(p5[l]) if l in p5 else None) not in lines]
        self.assertEqual([], missing)
        self.assertIn('### Hand-off evidence (Phase 2 → 3) — ขาดข้อใด = ยังไม่ done, ห้าม claim "done"', lines)
        self.assertIn("### Stop and return", lines)
        core = (ROOT / d / "SKILL.md").read_text()
        for ref in ("tdd.md", "quality-gates.md"):
            self.assertIn("[%s](%s)" % (ref, ref), core)
        self.assertIn("`shortcut(bd:N):` comment", core)
        self.assertIn("**Quality gate ผ่านครบ 11** (Gate 0-10, ดู Part 2): architecture · format", core)

    def test_dev_gate_prefers_reuse_before_minimal_readable_code(self):
        core = (ROOT / "skills/workflow/dev-gate/SKILL.md").read_text()
        ladder = core.split("### 0.", 1)[1].split("### 1.", 1)[0]
        rows = re.findall(r"^\| (\d+) \| .*? \| (.*?) \|$", ladder, re.M)
        self.assertEqual(["1", "2", "3", "4", "5", "6"], [number for number, _ in rows])
        for (_, result), required in zip(rows, (
            "skip (YAGNI)", "ใช้ของใน repo ก่อน", "ใช้ stdlib", "ใช้ native",
            "ใช้ของเดิม ห้ามลง dep ใหม่", "เขียนให้น้อยที่สุดเท่าที่ทำงานได้ครบและอ่านรู้เรื่อง",
        )):
            self.assertIn(required, result)
        self.assertIn("ไม่ย่อเพื่อให้เหลือบรรทัดเดียว", rows[-1][1])
        self.assertIn("validation/security/a11y/regulation ห้ามตัด", ladder)

    def test_ui_test_router_keeps_every_baseline_line(self):
        d = "skills/ui/ui-test"
        lines = self._skill_lines(d, ["SKILL.md", "automation-patterns.md"])
        # P5 CH-1 (8ss.28): the one reworded baseline line; its BLOCKED-not-PASS half must survive on the SAME line
        url = "- [ ] URL หรือ dev server ที่เปิดได้จริง (ไม่มี = BLOCKED ไม่ใช่ PASS)"
        new_url = [l for l in lines if l.startswith("- [ ] URL หรือ dev server ที่เปิดได้จริง — ")]
        self.assertEqual(1, len(new_url))
        self.assertIn("(ไม่มี = BLOCKED ไม่ใช่ PASS)", new_url[0])
        self.assertIn("จนกว่าจะได้ authorization", new_url[0])
        # v7u.8: the parenthetical named `.mcp.json`, a file the .plugin archive does not ship; the rule half survives
        mcp = ("plugin **ไม่ได้จัดหา** browser MCP (`.mcp.json` มีแค่ Context7) และชื่อ tool ต่างกันตาม config ของผู้ใช้ "
               "→ บังคับ MCP ตรง ๆ = ออกแบบให้ block ด้วยของที่ agent ใช้ไม่ได้")
        self.assertIn(mcp.replace(" (`.mcp.json` มีแค่ Context7)", ""), lines)
        selector_rewrites = {
            "1. `data-testid` (Dave add ตอน implement) — stable":
                "1. ARIA role + accessible name (`getByRole('button', {name: 'Pay'})`) หรือ label",
            "2. ARIA role + accessible name (`getByRole('button', {name: 'Pay'})`)":
                "2. Text (i18n-aware: alias text key)",
            "3. Text (i18n-aware: alias text key)":
                "3. `data-testid` (`build` add ตอน implement) — explicit contract เมื่อ semantics ระบุ element ไม่พอ",
            "4. ❌ CSS class / xpath (brittle — break เมื่อ CSS เปลี่ยน)":
                "4. ❌ CSS class / XPath structure (brittle — break เมื่อ DOM/CSS เปลี่ยน)",
        }
        self.assertEqual([], [l for l in self._baseline_body_lines(d + "/SKILL.md")
                              if self._neutral(l) not in lines and l not in (url, mcp)
                              and selector_rewrites.get(l) not in lines])
        self.assertIn("automation-patterns.md", (ROOT / d / "SKILL.md").read_text())

    def test_drain_router_keeps_invariants_in_root_and_moved_blocks_in_execution(self):
        d = "skills/ops/drain"
        core, execution = (ROOT / d / "SKILL.md").read_text(), (ROOT / d / "execution.md").read_text()
        baseline = self._baseline_body_lines(d + "/SKILL.md")
        for anchor in ("**Worktree isolation** — 1 worktree ใหม่ต่อ agent",
                       "independent review + integrated acceptance + closure authority"):
            self.assertIn(anchor, core)
            self.assertNotIn(anchor, execution)
        self.assertIn("execution.md", core)
        moved = (  # sample of blocks moved verbatim (tracker-neutral rewordings are covered by rule-conservation)
            "**COMMON brief** (ฝังในทุก agent prompt — sub-agent เกิดใน context ว่าง):",
            "4. Stop at the first conflict or failed gate; preserve prior integrations and worker branches. Do not publish or continue the remaining picks.",
            "3. **ห้ามคิด behaviour ใหม่ระหว่าง resolve** — resolve ไม่ใช่ที่สำหรับออกแบบ",
            "Do not reapply an integrated commit or repeat push/closure after a lost response.",
            next(l for l in baseline if l.startswith("> Abort only the integration operation started by this run")),
        )
        for line in moved:
            self.assertIn(line, baseline)
            self.assertIn(line, execution)
            self.assertNotIn(line, core)

    def test_routing_roster_and_team_tables_live_in_ownership_reference(self):
        d = "skills/discipline/shode-house-routing"
        old = subprocess.check_output(["git", "show", "baseline-3.17:" + d + "/SKILL.md"], cwd=ROOT, text=True)
        ownership = self._skill_lines(d, ["ownership.md"])
        for start, end in (("## 👥 ทีม (19 agents", "## 💯 Universal Quality"),
                           ("## 👥 Team Structure", "### Single-owner capability matrix")):
            rows = [l for l in old[old.index(start):old.index(end)].splitlines() if l.startswith(("|", "- **"))]
            self.assertGreaterEqual(len(rows), 2)
            for row in rows:
                new = v4_replacement(row) if row.startswith(tuple(V4_ROSTER)) else None
                if new is None:
                    self.assertIn(v4_names(row.strip()), ownership)
                    continue
                for line in new:  # rewritten roster row: its 4.0 replacement is pinned in its place
                    self.assertIn(line, ownership)
                # owner coverage: every 3.x persona of the row still has its agent (or the router) in the roster
                for persona in re.findall(r"\b([A-Z][a-z]+) \(", row.split("**:", 1)[1]):
                    agent = PERSONA_TO_AGENT[persona]
                    want = "router" if agent == "router" else re.match(r"`(\w+)`", AGENT_TO_TYPE[agent]).group(1)
                    self.assertIn(want, " ".join(new).lower(), persona)
        if formerly_map():
            self.assertEqual(PERSONA_TO_AGENT, formerly_map())  # the explicit rename map == ownership.md § Formerly
        core = (ROOT / d / "SKILL.md").read_text()
        for ref in ("ownership.md", "orchestration.md"):
            self.assertIn(ref, core)

    def test_routing_router_keeps_every_post_merge_line(self):
        # Chris C1: rule-conservation does not protect table rows (capability matrix, RACI, conflict table).
        d = "skills/discipline/shode-house-routing"
        lines = self._skill_lines(d, ["SKILL.md", "ownership.md", "orchestration.md"])
        repointed = ("- **XL** = cross-service / cross-domain → ",  # "`bd` examples below" -> orchestration.md
                     "> Interim owner = ไม่มี dedicated agent ตอนนี้ (YAGNI)",  # "ด้านบน" -> ownership.md § Add agent
                     "**Pattern**: ")  # P7 FR-P7-5: printing the trust label is no longer mandatory; citing the source still is
        # v7u.8: two notes pointed at files the .plugin archive does not ship (README § Model Strategy,
        # skills/in-progress/); the pointer went, the statement stays in ownership.md -- the WHOLE new line is pinned
        unshipped_pointer = {
            "> **Model**: inherit host/session settings by default.":
                "> **Model**: inherit host/session settings by default. Agent frontmatter is a host-specific preference, "
                "not a portable model ID or permission to override the user's selection.",
            "> Dropped Eval team (Evan agent over-engineer for current scale).":
                "> Dropped Eval team (Evan agent over-engineer for current scale). Bias discipline embedded in each agent "
                "prompt (ไม่มี § No-Bias ใน discipline; อย่าอ้างถึง). Eval harness is not shipped; maintainers keep it for "
                "major-release regression (offline use).",
        }
        baseline = self._baseline_body_lines(d + "/SKILL.md", "baseline-3.17-m")
        missing = [l for l in baseline
                   if v4_names(l.strip()) not in lines and not l.startswith(repointed + tuple(unshipped_pointer))
                   and v4_replacement(l) is None]
        self.assertEqual([], missing)
        for l in baseline:  # rewritten lines: the pinned 4.0 replacement must be present instead
            for new in v4_replacement(l) or ():
                self.assertIn(new, lines, l[:40])
        for prefix, whole in unshipped_pointer.items():
            self.assertEqual(1, len([l for l in lines if l == whole]), prefix)
        core = (ROOT / d / "SKILL.md").read_text()
        for prefix in repointed:
            self.assertIn(prefix, core)
        # P7 FR-P7-5 / P7-C5: the label is internal, the behaviour is not
        self.assertIn("claim ต้อง cite source เสมอ", core)
        self.assertIn("ห้าม upgrade trust ของ chain", core)

    def test_diagnose_loop_sharpening_moved_verbatim_and_safety_stays_in_root(self):
        d = "skills/workflow/diagnose"
        old = subprocess.check_output(["git", "show", "baseline-3.17:" + d + "/SKILL.md"], cwd=ROOT, text=True)
        start = old.index("**ลับ loop ให้คม**")
        block = old[start:old.index("\n\n", start)]
        self.assertGreaterEqual(block.count("\n"), 3)
        core = (ROOT / d / "SKILL.md").read_text()
        self.assertIn(block, (ROOT / d / "loop-ladder.md").read_text())
        self.assertNotIn("**ลับ loop ให้คม**", core)
        self.assertIn("`loop-ladder.md`", core)
        self.assertRegex(core, r"(?m)^## .*Redact ก่อน paste")
        self.assertIn("→ `incident` ก่อน", core)

    def test_decompose_root_keeps_its_gates(self):
        path = "skills/workflow/decompose/SKILL.md"
        old = subprocess.check_output(["git", "show", "baseline-3.17:" + path], cwd=ROOT, text=True)
        core = (ROOT / path).read_text()
        for text in ("**Spec หรือ BRD ที่ sign-off แล้ว**",
                     "**Confirmed record location and write authority**",
                     "Planning does not authorize creating remote tickets",
                     "**leaf 1 ใบ = outcome ที่ verify ได้จริง ผ่านเฉพาะ layer ที่เกี่ยวข้อง**",
                     "ขาดข้อใด → list สิ่งที่ขาด แล้วหยุด ห้ามเดา"):
            self.assertIn(text, old)
            self.assertIn(text, core)
        self.assertLess(len(core.encode()), len(old.encode()))

    def test_incident_has_exactly_one_postmortem_template(self):
        d = ROOT / "skills/ops/incident"
        headers = [l for p in sorted(d.glob("*.md")) for l in p.read_text().splitlines() if l.startswith("# Postmortem:")]
        self.assertEqual(1, len(headers))

    @classmethod
    def setUpClass(cls):
        cls.contents = {
            str(p.relative_to(ROOT)): p.read_text()
            for base in [ROOT / "agents", *[ROOT / "skills" / b for b in inventory.BUCKETS]]
            for p in base.rglob("*.md")
        }
        cls.entry = cls.contents["skills/workflow/cook/SKILL.md"]

    def test_all_baseline_roles_and_prerequisites_reachable(self):
        self.assertEqual([], entry_errors(self.entry, self.contents))

    def test_missing_domain_route_is_detected(self):
        mutated = self.entry.replace("| plan.md |", "| absent.md |")
        self.assertIn("unrouted: agents/plan.md", entry_errors(mutated, self.contents))

    def test_missing_domain_knowledge_is_detected(self):
        mutated = dict(self.contents)
        mutated["agents/plan.md"] = ""
        self.assertIn("missing role: agents/plan.md", entry_errors(self.entry, mutated))

    def test_missing_prerequisite_is_detected(self):
        mutated = dict(self.contents)
        mutated.pop("skills/discipline/shode-house-deliverable/SKILL.md")   # preloaded by plan
        self.assertTrue(any("missing prerequisite:" in e for e in entry_errors(self.entry, mutated)))

    HARNESS_INVARIANTS = (
        "Iteration cap: three review",
        "no user channel exists",
        "mark the task BLOCKED",
        "Do not decide business policy, widen scope or add",
        "Amending an acceptance criterion is the requirements owner's call",
        "never end the\nturn with workers still running",
        "Verification depth follows risk, not habit",
        "nothing\nremoves a triggered role",
        "A blocking finding (Critical/High) must name the recorded acceptance criterion",
        "append a three-line retro to the checkpoint",
    )

    def harness_missing(self, text):
        return [f for f in self.HARNESS_INVARIANTS if f not in text]

    def test_harness_unattended_invariants_present(self):
        harness = self.contents["skills/discipline/shode-house-workflow/harness.md"]
        self.assertEqual([], self.harness_missing(harness))

    def test_harness_invariant_removal_is_detected(self):
        harness = self.contents["skills/discipline/shode-house-workflow/harness.md"]
        start = harness.index("Iteration cap:")
        mutated = harness[:start] + harness[harness.index("\n\n", start) + 2:]
        self.assertTrue(self.harness_missing(mutated))

    def test_namespaced_prerequisite_resolves_and_dangling_one_is_detected(self):
        mutated = dict(self.contents)
        body = mutated["agents/build.md"]

        def with_skills(names):  # rewrite the whole line: works on bare (3.x) and namespaced (4.0.0) trees
            return re.sub(r"^skills:.*$", "skills: " + json.dumps(names), body, count=1, flags=re.M)
        mutated["agents/build.md"] = with_skills([PLUGIN + ":shode-house-discipline", PLUGIN + ":shode-house-deliverable"])
        self.assertEqual([], entry_errors(self.entry, mutated))
        mutated["agents/build.md"] = with_skills([PLUGIN + ":shode-house-discipline", PLUGIN + ":code-index"])
        self.assertEqual(["missing prerequisite: agents/build.md: %s:code-index" % PLUGIN], entry_errors(self.entry, mutated))

    def test_new_agent_on_disk_must_be_routed(self):
        mutated = dict(self.contents)
        mutated["agents/new-role.md"] = '---\nname: new-role\nskills: ["shode-house-discipline"]\n---\nbody\n'
        self.assertEqual(["unrouted: agents/new-role.md"], entry_errors(self.entry, mutated))

    def test_broken_entry_reference_is_detected(self):
        mutated = self.entry.replace("engineering-loop.md", "does-not-exist.md")
        self.assertTrue(any("broken entry reference:" in e for e in entry_errors(mutated, self.contents)))


if __name__ == "__main__":
    unittest.main()
