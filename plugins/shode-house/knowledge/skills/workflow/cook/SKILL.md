---
name: cook
description: Routes Shode House team work. Explanation and review do not authorize edits.
---

# Cook — the Shode House team

## When NOT to use

Unrelated requests need no team. Explanation, diagnosis and review do not authorize edits.

## Required inputs

Use the user's language and project context. Before team work, read
`../../discipline/shode-house-discipline/SKILL.md` and
`../../discipline/shode-house-workflow/harness.md`. Resolve from this file.
After the authority and ambiguity screen, the actor doing design, implementation
or diagnosis loads `../../discipline/shode-house-workflow/engineering-loop.md`.
Use current code and directly related evidence. If a material decision needs
the user's input, ask in the final response and end the turn.

Each agent must follow mandatory skill `shode-house-discipline` § Project Evidence Protocol when claiming facts.
Cite each claim (ระบบทำ X, regulation, perf p95). Load other skills as needed.
User/project/host instructions take precedence over plugin conventions.

Search with Grep/Glob, not shell. Never type DB client or migration tool names (`psql`, `flyway`) in shell.

## Fast path or full workflow (single owner)

**Fast path** (Simple, 0 children) = inspect → edit (load `shode-house:dev-gate` first) → targeted check → handoff in main, no phase artifact. ALL five: one local deterministic change (one code file + direct tests) · clear behaviour · no architecture change · no domain decision · no security boundary. One unknown → full workflow. No genuine separate-worker delegation in this session → no protected dispatch.
Fast path still enforces evidence + R0/R1/R2 + Stop-and-return + the Phase 1c trigger; it never drops a triggered role or a gate.
**Full workflow** when ANY of nine applies: new product behaviour · architecture decision · cross-domain impact · large feature · security-sensitive change (= a Phase 1c trigger) · significant UI flow · complex migration · multi-service contract · production deployment.

## Workflow selection

User request: $ARGUMENTS

Read the host-neutral [cook contract](../../../references/workflows/cook-contract.md)
first. On every host open the selected workflow when its phase is needed.
Eligible fast-path work follows the contract. Select producer and gates before dispatch.
The router style only selects the native dispatch adapter.

`ARGUMENTS` (written with a leading dollar sign inside the workflow files) = the
user's request with the leading intent word removed and every flag kept.
`cook init --quick "x"` gives `--quick "x"`; `cook review KJERP-402` gives `KJERP-402`.
Consult gets the whole request. Read-only is a prompt-level rule.

Use the [router guide](./router-guide.md) section for multi-phase work.
Reuse already loaded, unchanged references in this context.
For an explicit routing
evidence request only, read [the receipt contract](../../../references/workflows/routing-evidence.md).
Normal work emits no receipt and performs no evidence-only tool call.

## Dispatch real specialists

Use verified native agents with the router style. Without it, require genuine
separate-worker delegation. Pass the full role path, require the worker to read it
and its prerequisites, and begin with
`router: shode-house@<version> task:<id> phase:<phase> iter:<n>`.
If delegation is unavailable, state that team execution is unavailable and
keep triggered independent gates BLOCKED. No role-play or self-approval.
Skill first: main produces and self-checks standards/spec (contract § Review parity);
one fresh worker per dispatched axis only.

Resolve role files under `../../../agents/`.

| `plan` | `build` | `verify` | `operate` | `secure` | `design` |
|---|---|---|---|---|---|
| plan.md | build.md | verify.md | operate.md | secure.md | design.md |

Preserve triggered roles: security for auth/PII/money/external integration,
domain for business-rule changes, and design for affected UI.
Pass scope, artifact revision and acceptance.
Await worker events or block until a return or deadline. Avoid short polling loops and redundant status calls.
Verify returned evidence before delivery; a worker's PASS is not delivery PASS.
Simple checks its own scoped diff and test, not independent acceptance.
Require a fresh check for missing or changed evidence.

Codex per-role model/tool/scope isolation and shell enforcement are ADVISORY-ONLY.
`SHODE_CODEX_HOOKS=ACTIVE` is not proof of enforcement. Sandbox and approval controls apply.
Check authority before side effects. Use the current checkpoint and exact revision
when resuming. Return outcomes, decisive observed evidence and limitations.
