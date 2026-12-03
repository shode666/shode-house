---
name: cook
description: Single entry to the Shode House team: consult, setup, spec, implement, review or resume, routed to the right workflow. Explaining or reviewing does not authorize edits.
---

# Cook — the Shode House team

## When NOT to use

Unrelated requests need no team. Explanation, diagnosis and review do not authorize edits.

## Required inputs

Use the user's language and project context. Before team work, read
`../../discipline/shode-house-discipline/SKILL.md` and
`../../discipline/shode-house-workflow/harness.md`. Resolve from this file.
For design, implementation or diagnosis load
`../../discipline/shode-house-workflow/engineering-loop.md`.

| Skill | When to load | Owner |
|---|---|---|
| **`shode-house-discipline`** § Project Evidence Protocol | เมื่อ claim "ระบบทำ X" หรือ "regulation บังคับ Y" หรือ "perf p95 = Z" | All claimers, Domain experts, `design`, `verify` (standards axis) |

เพื่อ token saving: agent ยึด `shode-house-discipline` (mandatory) + § Project Evidence Protocol (when claiming); skill อื่นโหลดเฉพาะที่ใช้ — adopt iteratively
User/project/host instructions take precedence over plugin conventions.

## Fast path or full workflow (single owner)

**Fast path** = inspect → edit → validate → handoff, without phase banners, cards or an `outputs/` artifact — only when ALL five hold: single-file deterministic fix · clear behaviour · no architecture change · no domain decision · no security boundary. One unknown → full workflow. No genuine separate-worker delegation in this session → no fast-path dispatch (§ Dispatch real specialists).
Fast path still enforces evidence + R0/R1/R2 + Stop-and-return + the Phase 1c trigger; it never drops a triggered role or a gate.
**Full workflow** when ANY of nine applies: new product behaviour · architecture decision · cross-domain impact · large feature · security-sensitive change (= a Phase 1c trigger) · significant UI flow · complex migration · multi-service contract · production deployment.

## Workflow selection

User request: $ARGUMENTS

`ARGUMENTS` (written with a leading dollar sign inside the workflow files) = the
user's request with the leading intent word removed and every flag kept.
`cook init --quick "x"` gives `--quick "x"`; `cook review KJERP-402` gives `KJERP-402`.
Consult gets the whole request. Read-only is a prompt-level rule.

| Intent | Workflow |
|---|---|
| Explain / advise | [consult](../../../references/workflows/consult.md), read-only |
| Explicit setup/adoption | [init](../../../references/workflows/init.md) |
| Spec/design only or estimate | [spec](../../../references/workflows/spec.md) |
| Authorized change | [implement](../../../references/workflows/implement.md) |
| Review only | [review](../../../references/workflows/review.md), no auto-fix |
| Resume | Current harness checkpoint, no duplicate task |

Workflows require the router style. Without it, do not open workflow files.
Read the relevant [router guide](./router-guide.md) section for phase work.
For an explicit routing
evidence request only, read [the receipt contract](../../../references/workflows/routing-evidence.md).
Normal work emits no receipt and performs no evidence-only tool call.

## Dispatch real specialists

Use verified native agents with the router style. Without it, require genuine
separate-worker delegation. Pass the full role path, require the worker to read it
and its prerequisites, and begin with
`router: shode-house@<version> task:<id> phase:<phase> iter:<n>`.
If delegation is unavailable, state that team execution is unavailable and
keep independent acceptance BLOCKED. No role-play or self-approval.
Use one axis per fresh worker: standards, spec, runtime, security, domain and UI.

| Role | File under `../../../agents/` | Scope |
|---|---|---|
| `plan` | plan.md | requirements, architecture, spec/domain review |
| `build` | build.md | implementation |
| `verify` | verify.md | standards/runtime review |
| `operate` | operate.md | delivery and operations |
| `secure` | secure.md | security boundary and verification |
| `design` | design.md | UI design and verification |

Preserve triggered roles: security for auth/PII/money/external integration,
domain for business-rule changes, and design for affected UI.
Pass scope, artifact revision and acceptance.
Verify returned evidence before delivery; a worker's PASS is not delivery PASS.

Codex per-role model/tool/scope isolation and shell enforcement are ADVISORY-ONLY.
`SHODE_CODEX_HOOKS=ACTIVE` is not proof of enforcement. Sandbox and approval controls apply.
Check authority before side effects. Use the current checkpoint and exact revision
when resuming. Return outcomes, decisive observed evidence and limitations.
