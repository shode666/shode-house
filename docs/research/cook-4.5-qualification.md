# Cook 4.5.0: one release, with measured qualification

The owner chose one release, not a 4.4.1 followed by a 4.5.0. Build this
candidate on the released 4.4.0 commit 653f9ce. Do not inherit uncommitted
work from another checkout. The prior Creator Studio A/B/C/D runs are
retired; do not resume, recreate or continue into Phase 2 for them.

## What ships in the candidate

- Existing deterministic project checks and revision-bound evidence before
  post-change review when permitted. Known inability to run is one recorded
  blocker, not a redundant Runtime dispatch and never a pass. If the independent
  reviewer alone can execute the authorized check, give it that task once.
- A short resume row in the existing checkpoint, using pinned evidence pointers.
  Reviewers get a compact index and their own objective; they can inspect
  original evidence and must independently validate required checks.
- Reconcile actual worker identity and prerequisites before assignment. Same
  owner/scope resumes across fixes and pins; fresh required review axes still
  use separate independent workers. Duplicate or unchanged blocked work does
  not respawn. A replacement needs recorded worker unavailability and handoff;
  disjoint parallel work needs a recorded reason. No second state store,
  generic runner, new command, or universal numeric token cap.
- Canonical owner: the Cook contract; resume state belongs to the harness, and
  the review card is the dispatch record. These prompt/contract changes prevent
  avoidable dispatch and context duplication. They are advisory until a native
  host check demonstrates behavior. Code review axes, permission and trust
  boundaries, PRE Security, and configured model/effort defaults stay intact.

## Qualification and decisions

The prior GPT pair measured 5.33M vs 0.75M tokens excluding cache reads at a matched
checkpoint; native/code differences and workload confound cause. Claude C/D
trend was reported qualitatively; original C/D used medium effort, not a new
portable baseline. Do not infer raw Claude ratios from GPT or claim savings on 4.5.

When the owner authorizes a fresh run, freeze fixtures, prompt, plugin digests,
actual model/effort and tool permissions. Score exact locked builds, central
F01–F07 tests and blind source review. The scorer must not load Shode House,
help produce a candidate, or see labels. Keep all blocked/failed runs. For
attribution compare Native, Native + one independent end review, and Cook within
each host. For release improvement compare Cook 4.4.0 against the 4.5 candidate
within each host: this comparison is not a two-version rollout. Start with
at least three matched blocks per host/stratum and extend if results are unstable.

Report gross, uncached input, cache creation/read, output, native main/child
attribution, latency to accepted, earned findings and rework. Missing usage is
unknown; never add child usage to a total that already includes it. Rank
reviewer findings by confirmed repair/acceptance impact, deduping across axes.
Measure startup prompt separately from runtime evidence loading where available.
Keep gross usage distinct from billed cost and report scope/permissions failures.

Serial gate ordering, role/effort changes, and cache-prefix design are controlled
options, not mandatory production defaults. Adopt only if one-variable paired
results show a win without missing findings, invalidation problems, or latency
regression. For caching, compare cold/warm and include cache creation. For role
models, hold Security and Runtime models fixed. For prompt compression, keep
the common safety floor and role prerequisites. Document either adoption or
retention of baseline defaults in the same 4.5 release decision.

Release gate: local invariants, locked artifact package, and native install,
hook and review validation on the target hosts (including Cowork validator
before release). For the efficiency claim: at least 25% median paired reduction
on Bounded cases excluding cache reads, no false pass, safety/gate regression,
or material quality loss; report latency/rework alongside. No threshold is
claimed passed by pack/lint/unit checks. Do not tag, push or publish based on
static checks alone.
