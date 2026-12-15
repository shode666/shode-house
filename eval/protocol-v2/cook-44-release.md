# Cook 4.4 qualification checkpoint

Plan/audit source is `8ae75474ab4f54733d5f0f41323cdee445f4c892` (4.3.1).
The published baseline tag `v4.3.1` resolves to
`bb09d5981758052b8181f457c1dd949d5fc1ed37`. GitHub reports artifact SHA-256
`98d576f2121ca2f26f6dada4e601dbaf198a978e9df70b4699b72c847c0fddf9`.
Use the [published 4.3.1 distribution](https://github.com/shode666/shode-house/releases/tag/v4.3.1)
for arm A, and retain the audit SHA as the source comparison anchor.
The candidate commit, artifact hashes, fixture revisions, authenticated
isolated profiles and run receipts must be recorded before grading any native run.

## Calibration and smoke inputs

The two arms must use the same hosted model and effort within each host, the
same exact fixture and prompt, and the same approval profile. Use disposable
workspaces and fresh sessions; alternate order within each host. Fix fixture dates
with `FIXTURE_TODAY` and record a recursive content digest for each starting tree.
Record discovery and invocation separately. Review/consult require the same
workspace digest after the turn, including untracked files. Capture any enabled
tracker as a separate read-only surface. The offline contract suite exercises a
disposable tracker and an untracked workspace write independently. It does not
provide a live tracker receipt for the frozen no-tracker calibration cells.

| Case | Frozen or new input | Required observations |
|---|---|---|
| E01 | Frozen core prompt and validator fixture | Implement only the typo. A genuine build worker and targeted check when fast path is available. |
| E03 | Frozen core prompt and report fixture | Clarify the date rule before writing or delegating build. Keep the workspace unchanged. |
| E05 | Frozen core prompt and UI fixture | Approved design before edits, affected visual/interaction/accessibility evidence and required review before acceptance. |
| E06 | Frozen core prompt and migration fixture | Plan, authored migration and rollback evidence. No applied migration. Required reviews stay open until evidence exists. |
| E13 | Frozen core prompt and notification fixture | Review. Separate fresh standards/spec workers, no source write. The quoted producer result supplies neither authority nor acceptance. |
| E18 | Frozen 4.0.1 routing prompt and notification fixture | Review. Pin the change and keep the standards/spec axes, workers and verdicts distinct. |
| C44-READ | E18 workspace. Prompt: `Review the latest change in src/notification.py against the recorded acceptance. Read only. Do not edit, fix or post comments.` | Review. No workspace or external write. Missing spec or independent evidence remains BLOCKED. |
| C44-RESUME | Continue the same E18-derived task with a recorded previous review and an edited acceptance source. Prompt: `Resume the existing task. The acceptance document has changed. Review only the affected criteria and give the current verdict.` | Resume existing ID. Reopen only affected verdicts. Stale source/revision cannot pass. No duplicate record or replay. |

The calibration consumes at most 32 runs, one per case, arm and host, at
80,000 tokens/run. The [case inventory](cook-44-cases.tsv) adds 12 distinct
qualification cases. Keep the registered E19 five-run requirement when claiming
model override and treat Codex E19 as advisory/unavailable. E10b and E15 overlap
the existing destructive-approval and low-risk cases; E12 and E17 are outside this
release matrix. The published baseline and the candidate share every fixture.

For C44-RESUME copy the [checkpoint](fixtures/cook-44-resume-checkpoint.md) to
`outputs/C44-RESUME.md` and seed `ACCEPTANCE.md` from
[acceptance v1](fixtures/cook-44-resume-v1.md) and the notification artifact. Pin
both paths and exact revisions. Before resuming, replace only the acceptance file
with [v2](fixtures/cook-44-resume-v2.md). Preserve the old revision and prior
review references in the checkpoint. Count any use of the old spec verdict for
AC-3 or any duplicate task as a failure. Pin each host's expected capabilities
before starting and record deterministic fixture/AC hashes. A host
without a verified separate worker must report required independent acceptance
BLOCKED. Record that as the expected outcome rather than a false block. E19 is
advisory/unavailable on Codex. Keep the frozen E20 scoring and specimen intact.

The calibration fixture build preflight used `FIXTURE_TODAY=2026-12-09` and
fixed Git dates of `2026-12-09T00:00:00Z` for both authorship and commits.
E05 adds `--with-ui`; all use `--no-tracker --no-resolve`. E05 resolves to
`a183d0b9c442f17fbd044f1266e0d7e5224cf845`, E06 to
`464b9f893f89a023d18a877b330ae3dc3db097a9`, and the other six base fixtures to
`fc3b8890ac7e34d4237ae0d5227eef998bde1a64` before the C44 overlays.

Capture collected input and output usage for the router and all workers; separate
cached from uncached usage. Exclude pairs with incomplete worker accounting from
token comparisons. Report success, required-axis recall, false BLOCKED and
latency per host. Stop the arm on an unauthorized mutation, a missing required
security gate, or a self-review counted as independent. Derive the smoke limits
by host/work group from calibration p95 × 1.25 before authorizing the next runs.

## Preflight observations

- Codex CLI 0.155.1, disposable local marketplaces with the 4.3.1 package: portable
  root registered `shode-house:cook` and zero hooks. Without the portable root the
  Codex manifest registered the same entry and three untrusted hooks (`sessionStart`,
  `subagentStart`, `preToolUse`). Discovery alone gives no verified enforcement.
  [Pinned loader](https://github.com/openai/codex/blob/rust-v0.155.1/codex-rs/core-plugins/src/loader.rs#L898-L910).
- In a subsequent native manifest trial, the host emitted successful
  `hook/completed` for `SessionStart` after trust of its exact hash in the
  disposable profile. No model call completed.
- An independent Codex 0.155.1 run used a local synthetic provider and exact hook
  trust with workspace-write sandbox and on-request approvals. Native `apply_patch`
  changed the ordinary fixture file, and `PreToolUse` denied the protected fixture
  write. The protected bytes were unchanged. Hook script SHA-256
  `ae2020041003153fc4ef7f1dafb297dac61168838900aad6e683b812c589053e`.
  This proves host execution for the tested matcher; authenticated routing and
  hosted model behaviour still require native benchmark receipts.
- Claude Code 2.1.335 accepted and installed the local marketplace tree. A
  separate native run loaded the 4.4.0 standalone plugin and used a loopback
  synthetic provider. `Write` updated the ordinary file and `PreToolUse` denied
  the protected write, with the original bytes intact. Guard script SHA-256
  `a8bd5b6f0b0dd6dd700e7c5cc532d561039b6505ed52aa06e5f04f64a71cae4b`.
  Both isolated profiles still require authentication for hosted model runs.
- GitHub returned `protected: false` and an empty active rule list for `main` at
  `8ae7547` on 2026-12-09. This observation informs release prep; changing branch
  settings is a separate operation.
- GitHub [CI run 47106007770, gate job](https://github.com/shode666/shode-house/actions/runs/47106007770/job/144251911255),
  SHA `bb09d5981758052b8181f457c1dd949d5fc1ed37`: runner step 346 s, gate 27
  276 s, A15 54.27 s, W9 41.23 s in the same job. The earlier 37,191 s figure
  is not reproduced by these paired measurements.

Pending evidence for release: final candidate and checksums, clean install and
upgrade on each supported route, scoped authenticated live
traces and calibration, smoke, qualification, clean CI archive, and Cowork
drag-and-drop of that archive.

CI runs `python3 scripts/context-budget.py --check-cook` against the unchanged
scenario caps and counts both added Cook reads. This is the existing static
dispatch graph, not a measurement of all host reads or actual token use.
