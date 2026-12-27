# Cook cross-host contract

All hosts: read pre-workflow. Router style only selects dispatch adapter.

## Intent and authority

| Intent | Workflow | Authority |
|---|---|---|
| Consult | [consult](./consult.md) | Read-only; route changes to implement. |
| Init | [init](./init.md) | Explicit setup/adoption scope only; preserve brownfield content. |
| Spec | [spec](./spec.md) | Design/estimate only; `--stop` never grants implementation. |
| Implement | [implement](./implement.md) | Only the already-authorized change scope. |
| Review | [review](./review.md) | Read-only, no auto-fix or external posting. |
| Resume | Harness checkpoint | Continue the same task from current evidence; no duplicate. |

## Tier and gates

Simple is the fast path: main runs a targeted check with zero children.
Require deterministic local fix/private helper (one code file + direct tests),
clear behaviour, a runnable focused check and no required independent gate. Exclude architecture changes,
domain decisions, security boundaries, UI, schema or migration, dependency manifest/lockfile changes,
CI/deploy, hooks, permissions/IAM, agent instructions/skills, MCP/runner config,
`.envrc` and registry config. Use at least the harness's Bounded tier outside fast path.
Main classifies, no classifier worker. Unclear risk or new boundary: stop Simple
edits; name the gate, carry task/pin and evidence. Missing required worker → BLOCKED.
Skill first: main produces at every tier ([implement](./implement.md) § Producer).
Investigate unknowns. Unclear behaviour/diagnosis? Hold edits, end with a final question,
no async follow-up, polling or dependent dispatch.
Require matching domain `plan` return before any
implementer starts business-rule work, even settled or one file. Hold and report gaps.
UI: a new page or flow, or a design-system change, needs approved design first. A small change on the
existing design system does not wait: capture a before screenshot, build, then `design` reviews the rendered result.
Require user authority for wider scope, R0, external or destructive acts.
Edits exclude deploy, migration, publication, funds and deletion. Hooks grant nothing.
Read `skills/discipline/shode-house-workflow/SKILL.md` for approval gates and Phase 1c triggers.
Security review before implementation
is mandatory when Phase 1c applies. `secure` supplies STRIDE, abuse cases and security AC,
`plan` binds AC and confirms ADR. Keep `--stop` across handoffs. Hold blocked dependencies only.

[Locked restore](./dependency-readiness.md) adds no worker or tier.

## Asking the user

Inform and continue; do not ask for the engagement mode (Hybrid unless the user set one), the file plan or a settled choice.
- Reversible and inside scope: take the recommended default, report it as an assumption.
- Otherwise hold only the dependent work, finish the independent part, then ask once with the question last.
- Give every question a recommended default, the secure one for auth and security; "use defaults" answers them all.
- Always ask before the edit: unclear expected behaviour, business policy, wider scope.
- A default never stands in for R0, a deploy, a migration on a real database or the Phase 1c threat model.
- Use a question popup only when the host lists that tool for this turn; otherwise ask one short plain-text question.
  On Codex an approval is always plain text.

## Review parity

Await implementers. Pin before the first reviewer, including resume:
- Both SHAs and `git diff <base>...HEAD` even for a parent.
- Pending: HEAD, SHA-256 of scoped `git diff --binary HEAD` and untracked file hashes.
Send paths, commands and pins. Reviewers recompute. Recheck before acceptance.
Drift/gap → BLOCKED until re-pinned and reviewed. Use one fresh worker per applicable axis.

| Axis | Rule |
|---|---|
| Standards | Main self-checks with `review-checklist` after machine checks. Explicit review, user ask or project rule: fresh `shode-house:verify`; exclude the producer. |
| Spec | Main self-checks against pinned acceptance. Same cases: fresh `shode-house:plan` that did not author or amend acceptance. Bounded work without a spec file: main pins acceptance (quote, AC IDs) from the user's own request; too vague to pin, ask. Missing spec gives `BLOCKED: no-spec`. |
| Runtime | `shode-house:verify` for a process, network or storage boundary, Standard-tier work, a full review, or a project requirement; any requested integration check (never main). |
| Security | `shode-house:secure` for Phase 1c (including auth/session/PII/money/external integration) or when the security sentinel matches. |
| Domain | `shode-house:plan` with matching reference for affected business rules. |
| UI | `shode-house:design` for affected UI: visual, interaction and accessibility evidence. Implementation may reuse same-revision Phase 3a. |

Report `SELF-CHECK (not independently reviewed)`; findings block.
Triggered axes: once, fresh, final pin.
Log axes and SKIP reasons on [review](./review.md) `[REVIEW DISPATCH CARD]`.
Separate findings from verdicts. Required FAIL/BLOCKED bars acceptance, merge and closure.
Record requested/served models for security and domain. Missing or mismatched required model
evidence keeps the corresponding gate `BLOCKED` (§ Model record). Same for missing scans.
Domain needs reference path and domain-core citations.
Self-review and producer PASS never count, even renamed. Disclose gaps, continue authorized checks. Keep every required independent verdict `BLOCKED`,
never convert missing independence
to PASS or SKIP.

## Model record

Per security or domain return: `model: required= requested= served= source=host/self result=`.
- Required: `opus` for security, the routed tier for domain. `model_policy: sonnet-only` sets `sonnet`, result `downgraded`.
  Codex: the model the user set for the session or agent; never pass a Claude alias.
- Match = requested and served in the required family or higher (haiku < sonnet < opus < fable); versions may differ.
- Mismatch = lower, unavailable, or a host reroute notice. `.shode-house/config.yaml` `model_downgrade`:
  `block` (default): no retry, `BLOCKED: model-downgraded`, ask the user.
  `accept` (say so once per session): one `sonnet` retry, `PASS (model_downgraded)`, never a plain PASS.
- `source=host` = worker transcript or host result. Only the worker's word, or no served model exposed (Codex):
  `served=unobservable` or `source=self`, `PASS (model unverified)`.
- Other roles: retry once on the next lower tier, record `model_downgraded`; never blocks.

## Host dispatch adapter

At dispatch, record [host capabilities](./cook-capabilities.md) and bind the
[acceptance and revision](../../skills/discipline/shode-house-discipline/handoff.md).
Active style: verified native `shode-house:<id>` agents.
Reading the style file does not activate its
native adapter. Else use genuine separate-worker delegation.
If you cannot establish a genuine separate worker, apply the BLOCKED rule above.
State sandbox limits; send worker-only manuals by path; load full role and prerequisites once, fetch missing ranges only; one terminal return with proof.
Tight: reserve a slot for Security, free completed slots (`close_agent`), never close active workers; retry rejected spawns after capacity changes.
Await completion events or one long interruptible wait within remaining deadline, no status polling. Honor stops; timeout keeps pending gates BLOCKED.
Main produces and coordinates; check artifacts, pins and results. Repeat only for changes, missing or conflicting evidence or required checks.
Packaged: `knowledge/agents/`, `knowledge/skills/`. Missing `CLAUDE_PLUGIN_ROOT`? Resolve via entry.
