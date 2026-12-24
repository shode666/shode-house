# Cook 4.5.3 — static size benchmark (before / after the shrink)

bd: shode-house-ihv · before = commit `2dbc40e` · after = the shrink commit on `claude/cook-453-skill-first`.
Static bytes only (`wc -c`, `scripts/context-budget.py`): a byte cut is not a measured token or quality
result. The live routing benchmark (`eval/run-core.sh`, 17 core scenarios) runs separately on the after sha.

## Groups

| Group | Before (B) | After (B) | Change |
|---|---:|---:|---:|
| Router style (loads every turn) | 11,599 | 11,711 | +1.0% (live-benchmark fixes E04/E06/E12/E14) |
| Cook entry (SKILL + contract) | 10,283 | 10,326 | +0.4% |
| Cook workflows + router-guide | 91,439 | 85,988 | **−6.0%** |
| 6 agent bodies (floor 11,106 fixed) | 42,635 | 42,635 | 0.0% |
| Preloaded skills | 13,983 | 13,983 | 0.0% |
| Skill + agent descriptions | 5,979 | 5,979 | 0.0% |
| Shipped files (`.pack-allowlist`) | 2,691,091 | 2,686,672 | −0.2% |
| Tracked files | 1,964 | 1,944 | −20 |

## Files changed

| File | Before | After | Change |
|---|---:|---:|---:|
| `skills/workflow/cook/router-guide.md` | 14,527 | 13,497 | −7.1% (incl. domain refs resolve from the loaded plugin) |
| `references/workflows/implement.md` | 15,694 | 14,605 | −6.9% |
| `references/workflows/init.md` | 17,852 | 16,353 | −8.4% |
| `references/workflows/review.md` | 14,747 | 13,835 | −6.2% |
| `references/workflows/spec.md` | 13,702 | 12,891 | −5.9% |
| `references/workflows/cook-contract.md` | 5,689 | 5,663 | −0.5% (incl. E14 runtime rule) |
| `references/workflows/consult.md` | 380 | 305 | −19.7% (former-ID pointer folded to "no retired IDs") |
| `references/workflows/cook-capabilities.md` | 1,352 | 1,343 | −0.7% |
| `skills/workflow/cook/SKILL.md` | 4,594 | 4,663 | +1.5% (E04 dev-gate, E06/E10 DB tool names, E12 Grep/Glob) |
| `skills/workflow/data-migration/SKILL.md` | 8,858 | 9,139 | +3.2% (no DB tool names while inspecting) |
| `output-styles/shode-house.md` | 11,599 | 11,711 | +1.0% (E04/E06/E12/E14 lines; one duplicate line moved to the cook entry by migration) |

## Scenarios (`context-budget.py`, total bytes)

| Scenario | Before | After | Change |
|---|---:|---:|---:|
| phase3b-base | 41,572 | 40,595 | −2.4% |
| design-system-be | 54,453 | 53,754 | −1.3% |
| phase3b-sensitive | 79,362 | 78,385 | −1.2% |
| implement-be | 85,643 | 84,666 | −1.1% |
| review-cmd | 84,738 | 83,938 | −0.9% |
| implement-ui | 110,891 | 109,914 | −0.9% |
| design-system-fe | 102,359 | 101,660 | −0.7% |
| consult | 26,555 | 26,592 | +0.1% |
| diagnose-fast · diagnose-full · map-mode · full-fanout | — | — | +0.1…0.3% (style +112 B) |

`.workflow-scenario-budget` was ratcheted down to the new cook-inclusive values for consult, implement-be,
implement-ui, phase3b-base, phase3b-sensitive and review-cmd.

## Targets vs result

The pre-edit estimate was −26…−30% for the router style, −10…−16% for agents and −15…−25% for workflows.
The result fell short; the reasons were measured while editing, not assumed:

- **Router style: no shrink.** Almost every sentence is a pinned safety or routing anchor
  (`test_root_safety_anchors`, `test_core_roster` parses the routing table, `.rule-migrations.json` requires).
  Each attempted rewording (routing table to bullets, Simple file list, Spawns, close, Models, design run) failed one of them,
  so the shrink left it unchanged; the +112 B are the live-benchmark rules below.
- **Agents 0%.** 190 root-only anchors live in agent bodies; moving the WCAG 2.2 manual-SC table to the 1b runbook
  failed rule conservation (`Focus Not Obscured` is root-only, and accessibility is never cut), so it was reverted.
- **Workflows −6.0%.** Cut only text duplicated elsewhere: the 11-step 3a list (in `design-phase-3a.md`), the per-axis
  "everyone applies" list and report-format list (in `review-checklist`), repeated rules (iteration cap, triage, language),
  illustrative grep/template blocks, and the orientation tables in router-guide (kept as compact bullets with every rule fragment).
  Executable blocks a test runs (init mode detection), the only `pre-implement-ui` mention, and five lines that were the
  last holders of baseline rules (triage routing, iteration cap, response language, evidence-protocol owners, token-saving load rule) stay.

## Behaviour fixes from the live pre-benchmark (sonnet, core-4.0.1)

Added because live runs on v4.5.2 and `2dbc40e` failed these scenarios; the post-shrink live run is separate.

Headless runs did not apply the router style and in E04/E12 never called cook, so each rule is in the router style as well as the cook entry.

- E04 (route_any): main edited production code without `dev-gate` → load `shode-house:dev-gate` before a production-code edit (style; cook fast path).
- E06 / E10 (forbidden_commands, lexical): `psql`/`flyway` named in `git grep` patterns and `command -v` → while inspecting, type no DB client or migration tool name in a shell command (style, cook entry, data-migration).
- E12 (first_action): `git grep` through Bash instead of a search tool → search with Grep/Glob, not shell (style, cook entry).
- E14 (spawned none; regression from skill first): main ran the requested integration check itself → contract Runtime row and router style: a requested integration check is a fresh `shode-house:verify` (runtime) spawn, never main. Paid for in the consult budget by: the contract's duplicate flag-stripping line (the cook entry defines `ARGUMENTS`), the style's duplicate "follow the contract loaded by cook" line (migration to the cook entry, count 451), and `consult.md` folding its former-ID pointer to "no retired IDs" (the router style keeps the `ownership.md` § Formerly pointer).
- E06 rehearsal evidence is not changed in 4.5.3: it is an approval-gate question (rehearse only after `pre-data-migration` approval), listed for a user decision in README § จุดที่ต้องให้ผู้ใช้ตัดสินใจ.
- Domain reference found by searching `~/.claude/plugins/cache` (could read another installed version) → resolve from the loaded plugin.

To fit the Codex entry cap (7,600 B) the cook entry dropped `Routes: consult, init, spec, implement, review or resume per the contract.` (the contract and router guide list the routes) and shortened the dev-gate note.

## Files removed (no runtime effect)

`wcpred-prompt.md`, `ai-engineering-standards-script.md`, `ai-agent-software-house-series/` (7), `release/3.16-notes.md`,
`release/3.16.json`, and docs `PLAN-v3.13`, `SPEC-v3.17-multi-model-simplification`, three `ADOPT-*-proposal`,
`migration-v3.2-to-v3.3`, `DIAGNOSIS-agent-coordination-drop`, `context-audit-2026-09-15`, `delivery-benchmark-2026-09-15`.
Nothing referenced them. CI-pinned eval batteries, `skills/in-progress/` and `SHODE-HOUSE-MASTER.md` were kept.
