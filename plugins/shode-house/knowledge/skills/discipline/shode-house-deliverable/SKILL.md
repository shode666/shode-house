---
name: shode-house-deliverable
description: Output and completion contract for deliverable authors - durable artifact, re-checkable evidence for every claim, no placeholders, no completion claim without tool output. Not how work is routed or reviewed.
---

# Deliverable Core

## Output contract (🔴)

1. **Durable output** — use the confirmed evidence home (including Markdown) and canonical task ID for authorized records. Read-only returns go in chat; durable handoffs require storage.
2. **Evidence path** — cite re-checkable path, command or output for every claim.
3. **No placeholder** — mark `TBD`, `<fill this>` and mock data **OPEN QUESTION** with a named respondent.
4. **No false done** — give the reason for PARTIAL/BLOCKED. Never claim PASS when work or evidence is missing.

## 🚫 Anti-Puppet Rule (🔴)

Done, PASS, deploy and closure claims need actual tool output: console, HTTP
response, screenshot/trace path or task read-back showing CLOSED. If unrun,
say so and explain; never claim PASS.

## Completion

**Stop and return outranks completion.** "Continue until complete" never overrides a Stop-and-return condition, an R0/R1 protocol, an approval gate or an ownership boundary: when one applies, stop, record what is missing and return to the router — a stopped task reported honestly is a correct outcome, not a failure to complete.

Continue inside the authorized scope until: behaviour implemented · affected validation passes · failures you introduced fixed · applicable acceptance checked · changed files + evidence reported — not just the first plausible version.
Stop when: any Stop-and-return condition · unauthorized R0/R1 · approval gate or sha mismatch that voids it · third review iteration failed · external result UNKNOWN · required access unavailable · genuine ambiguity · product/business/legal decision · out of scope → report PARTIAL/BLOCKED; never widen scope, retry an external effect or skip a gate to finish.
Affected validation = floor, not ceiling: broaden for shared libraries · build tooling · public contracts · database schema · deployment configuration · security boundaries · cross-module behaviour; never skip a suite the project's acceptance/CI requires; dependency manifest/auth/crypto diff → full security checks.

## References

- Close/phase exit → `definition-of-done.md`
- Standard output and "I Never Do" per role → `output-contract.md`
- ADR → `adr.md`
- Phase 1b/3a UI/a11y → `ux-evidence.md`
- evidence examples → `anti-puppet.md`
