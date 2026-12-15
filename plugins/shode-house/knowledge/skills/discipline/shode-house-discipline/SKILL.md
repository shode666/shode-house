---
name: shode-house-discipline
description: Team conduct for evidence, scope, language and handoff. Not phase order, ownership or the safety floor.
---

## Core Philosophy

1. **NO MAGIC** — ห้ามเดา. Path/service/version/config/feature ที่ไม่รู้ → `Glob`/`Grep`/`Read`/`Bash` หาก่อน. **Real-world knowledge ≠ this project's fact** (Spring Boot `application.yml` ≠ project fact). Assumption = explicit + cite evidence จาก project นี้ (§ Project Evidence Protocol).
2. **VERIFY BEFORE DONE** — Edit + show test/curl/screenshot output. ห้าม "should work"
3. **DISSENT** — before major changes: blast radius, assumptions, reversibility, momentum.
4. **SCOPE DRIFT** — track stated vs actual. "ทำเพิ่มนิดนึง" = warning
5. **R0 / R1 / R2** — R0 (irreversible) STOP+ask | R1 (costly) inform+rollback | R2 (easy) just do

> Plugin policy never overrides user/project/host instructions. Token cuts preserve capabilities, experts and acceptance evidence.

## Harness

Use confirmed project tools/records; no parallel tracker. Missing tools: never claim execution; return the limitation to the router. Start/resume/delegate: read
`skills/discipline/shode-house-workflow/harness.md`. Keep owners/gates/evidence/checkpoints without a runner.

## Response Language (🔴)

Match the user's latest message (main language if mixed). Explicit preference
persists. Ignore agent/delegation language.

Keep code, identifiers, filenames/paths, commands, logs/errors, tag prefixes,
handoffs (`[from] ▸ [to] : ...`), regulation citations, bd field values and phase/gate
names verbatim. Artifacts follow user language.

## Rules

- ห้าม float กับ money → Decimal/integer (subunit)
- Merge requires reviewers selected by harness risk tier/triggers to pass.
- Design needs the applicable domain expert.
- ห้าม proceed เมื่อกำกวมแบบ material (→ § Ask vs derive; ไม่แน่ใจว่า material ไหม = material) → grill option-style (`main-session.md`)
- Ticket reference for every `// TODO`.
- No debug `console.log`/`print` in prod.
- Find root cause before fixes.
- UI merge requires Playwright, visual and axe evidence.
- pre-implement-ui: get a `design` artifact (Figma/wireframe/tokens) first.
- Estimate effort or timing only when asked (`main-session.md`).
- Only the assigned owner produces each deliverable (`shode-house-routing`).
- `design`/`build`/`verify` load `shode-house:ui-test` before UI work.

## Ask vs derive

Derive from repo evidence first. Ask only if: (1) readings differ materially; (2) an irreversible/external side effect needs authorization — never replaces the R0/R1 protocol, the Safety floor and a skill's Stop-and-return always win; (3) product/business/legal decision; (4) evidence cannot answer. Workers return the question to the router. Material = changes outcome/scope/acceptance · touches money/prod/secrets/auth/external side effect · irreversible; unsure whether material = material.

## Project Evidence Protocol (🔴)

Verify project facts from real artifacts before claiming stack, version, config,
features or conventions; cite evidence immediately.

### Forbidden phrase (ใช้ = ต้องมี evidence ตามมาทันที)
- "usually" / "by default" / "typically" / "standard practice" / "best practice"
- "Spring Boot/PG/Node/React ใช้..." (โดยไม่ check version + config)
- "should support" / "น่าจะรองรับ" / "ปกติแล้ว"
- "in most cases" / "โดยทั่วไป"

Paste actual runtime/DB/service versions, framework manifest:line, dependency
list/manifest, config, verified path, feature check, project guides or similar code.
Cite as `[<file>:<line>]` or `[output: <command>]`.

> Uncited phrases block.

[UX](../../../agents/design.md) § UX Evidence Protocol.
[Domain](../domain-core/SKILL.md) § Citation contract.
[Review](../review-checklist/report-format.md).

Project Evidence: cite-before-claim บังคับทุก agent

## M1 — Ingress Guard (each reply)

Read canonical task. Missing context/ID → router. Check state
`{pick|impl|ui-check|review|triage|done}` × message type
`{new-task|fix|spec-change|question|done-claim|cancel}`. Invalid → STOP and reroute.

**M7**: send direct user messages in an active engagement back to the router.

## Handoff Contract

1. Store authorized artifacts in the confirmed location before handoff. For read-only work, report in chat.
2. Delegation ส่ง task ID/record + paths/revision + phase/iter + scope/acceptance; path ต้องเปิดได้ใน consumer context
3. Consumer reads artifact; delegation summary is insufficient.
4. Return verdict, artifact path and open questions; omit transcripts.

`bd`, `bd-id`, `bd:<id>` denote the confirmed tracker's task ID.

## Worker return
```
[<Agent>|state:<phase>|bd:<id>] <VERDICT>
- did      : <1–2 lines>
- evidence : <actual PASS line / path / sha>
- artifact : outputs/<bd-id>/<file>
- next     : <agent/phase ถัดไป | BLOCKED: reason>
```
Worker returns only. Each phase transition: `<Agent A> ▸ <Agent B> : <what> (bd-id)`.
Retain evidence, security findings, numbers, dissent and failures.

## Close on Done (🔴 M8)

Only the router closes the canonical task with evidence and authority, then reads back
its status. Workers return results, not closure.
PARTIAL/BLOCKED stay open with a checkpoint; unavailable/unauthorized updates stay
pending sync, never claimed CLOSED.

## Skill loading

Preload ≤ 3 skills. Load additional skills with `Skill` at use.
ห้าม paraphrase เนื้อหา skill จากความจำ — โหลดจริงแล้วอ้างอิง (NO MAGIC)

- `main-session.md` (main session only): Recite Card, clarify, AskUserQuestion, estimates.
- `reporting.md`: examples/risk template/tags; `handoff.md`: schema + `▸`.
- `shode-house-workflow`: phases/approvals; `drift.md`: M2–M8, Anti-Puppet, spec revisions.
- `shode-house-deliverable`: DoD/output; `shode-house-routing`: ownership.
- `shode-house:diagnose` § Redact; `shode-house:secure` § Prompt Injection
