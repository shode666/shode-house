# Cook dispatch and review readiness

Before implementation or review delegation, reconcile the checkpoint and actual
host worker IDs. Decide in order; task/role/scope ownership survives re-pinning.

| When | Action |
|---|---|
| Required capability, API, build or fixture is known missing and unchanged | BLOCKED, no spawn. Record what must change. |
| Same assignment still active, or terminal with identical inputs | WAIT for active work; otherwise READ its receipt. Never spawn a retry by rewording. |
| Same owner/scope is eligible after a real change | CONTINUE the same worker ID (including fixes/re-pin); send only changed scope, test, pin and evidence pointers. |
| New required independent axis/role, justified disjoint work, or original worker proved unavailable | SPAWN once; record why and carry the prior handoff. |

Deduplicate by task, pin, axis, objective and evidence revision. Compare canonical
scope and objective, not prose or iteration labels. Log owner ID, decision,
blocker/readiness evidence and any replacement reason in existing records.
A capacity rejection may retry only after capacity changes. Unknown worker
status is unresolved, not proof it is unavailable.

Keep the narrowest authorized team: one producer (main only when eligible); dispatch required independent axes. Required PRE, separate fresh review axes,
producer exclusion, UI order, runtime/security and approvals stay unchanged.
An existing independent reviewer can clarify its own result or check a delta only
if freshness is not required. A prior verdict is not a fresh verdict for a new pin.

Run applicable deterministic checks (build, lint/types, focused tests) before post-change review.
Record command, outcome and pin; machine results do not sign off any axis.
Before Runtime or UI review, verify required build, fixture, entry point and
permissions. If only the independent Runtime worker can prepare or run the
authorized check, give it that task once. Otherwise keep Runtime BLOCKED
and resume on changed evidence. Do not dispatch solely to restate that blocker.
Read-only work never gains write authority.
When a known blocker invalidates the remaining axes' evidence, repair/re-pin
before dispatch; independent axes may run in parallel when evidence is ready.
No gate or reviewer is dropped.

Send only an evidence index (path, digest, criterion, outcome and range); underlying
artifacts remain available.
Each reviewer receives its axis, exact source/spec pins, affected criteria,
deterministic check outcomes and relevant evidence ranges. Do not read entire
evidence trees unless a criterion, conflict or missing proof requires it.
Read all mandatory role/safety instructions; reuse unchanged context.
Do not copy logs or transcripts into every handoff. Before PRE dispatch,
check existing approved artifact, revision and applicable gate evidence;
reuse only matching, valid evidence; missing or stale sign-offs remain required.
Reuse receipts only when relevant source, criteria,
fixture, environment and inputs match. Report tier overruns; alerts never
skip gates or stop an otherwise authorized dispatch. Record stage/role usage
and changed findings when host telemetry permits, separating cache reads.
