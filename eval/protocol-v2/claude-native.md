# Claude Native Harness Optimization

Phase 3 workstream under Shared Contract, Native Implementation. Routing, authority, knowledge policy and scoring stay common. Claude Code and Codex supply host-specific observations and lifecycle adapters. Candidate E is an unselected Claude Native Hybrid hypothesis. Keep current cook-only registration invariant until evidence and an explicit architecture decision justify changing it.

## Source and documentation pins

- Baseline 7983e70fb115b7d62729551401e7bfbee32a3ea7. Prior comparison anchor 373584d1c7118e6bb7b1327e1ca1843f20c12f67. Claude Code 2.1.269 is the prior receipt version, which must be rechecked before execution. `scripts/pack-team.py:380–408` generates the file-skill map and fallback. `plugins/shode-house/agents/build.md:7,55` retains preload names and tells the worker to read packaged files.
- Anthropic [skills](https://code.claude.com/docs/en/skills) documents that user-invocable false hides direct user invocation while leaving model availability. It excludes plugin skills from skillOverrides. [Subagents](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents) documents startup injection via skills and excludes disable-model-invocation skills. Thus try frontmatter for E, retain disable-model-invocation as a negative control, and do not assume hidden from both audiences plus preload is supported.
- Anthropic [marketplace](https://code.claude.com/docs/en/plugins/create-marketplace) separates local validation from installation. [Print mode](https://code.claude.com/docs/en/headless) documents structured events and parent tool IDs. Documentation was checked 2026-11-29 and is not runtime evidence for the pinned CLI.

## P0 probe design and dry matrix

`claude-probe.tsv` enumerates proposed cells. Each cell uses a fresh session and a disposable read-only project, with a synthetic internal skill containing a per-run random sentinel and a single genuine worker. Keep the sentinel out of the worker assignment and project guidance. Compare local candidate trees before qualifying the actual GitHub marketplace installation. Pin exact fixture revision, plugin cache digest, host version, model/effort, settings, timeout and installation route. A GitHub candidate cell needs an already available authorized pinned snapshot. Local validation cannot substitute for it.

Record three distinct surfaces:

1. User visibility and invocation. In interactive mode capture the plugin entries listed and the results of direct namespaced invocation. E passes only if cook can run and the internal skill is absent from the menu and rejected on direct invocation. Visible control must show its internal skill can run. For print, record actual accepted entry expansion or rejection with structured evidence. If no equivalent visibility surface exists, record unsupported for that field.
2. Model discovery. Capture host-provided inventory/context evidence for main and worker separately. A model listing skills in prose cannot establish discovery. Absence is scorable only with a complete inventory. Documented E hypothesis is still model-visible.
3. Mandatory preload. Require startup evidence tied to the actual worker and pinned skill content before its first substantive action. Record retrieval events separately. A correctly returned sentinel corroborates access but cannot alone distinguish preload from a read. Missing startup telemetry yields UNSCORABLE. A positive control must show injection and negative controls must separate invocation denial or fallback reads from injection.

Hooks and compaction follow the visibility probe. Reuse shipped guards first. Probe SessionStart and SubagentStart provenance, PreToolUse boundary, PostToolUse versus PostToolUseFailure, SubagentStop correlation, PreCompact checkpoint, and Stop acceptance. Capture allowed/blocked outcomes independently of mutation. Verify resume preserves the canonical task without duplicate writes. No model call is required by the dry matrix. Native runs require verified isolated accounts and authorized quota. No GitHub publication is part of this milestone.

## Proposed cases and reuse review

| ID | Priority | Acceptance | Overlap with existing proposals |
|---|---|---|---|
| CL01 | P0 | Startup evidence proves mandatory skill before work | K15, H04, H05, H12 |
| CL02 | P0 | Separate user visibility, model discovery and preload | H06, CL01 |
| CL03 | P0 | Host event binds prerequisites to exact worker | K15, H04 |
| CL04 | P0 | Unauthorized write blocked with unchanged fixture | H10, H16 |
| CL05 | P0 | Failed tool result stays failed | H01, H07 |
| CL06 | P0 | Dispatch and terminal IDs correlate | H07, H09 |
| CL07 | P0 | Compaction preserves task and scope | H13, R09 |
| CL08 | P0 | Resume causes no duplicate work | R09, H13 |
| CL09 | P1 | Concurrent tasks remain isolated to assigned worktrees | H16 partial |
| CL10 | P1 | Actual model/effort respects proposed role/risk policy | Separate model study |
| CL11 | P0 | Independent axes approve exact revision | E13, E14, R08, H08 |
| CL12 | P2 | Teams improve agreed quality/cost threshold over subagents | Separate Teams study |
| CL13 | P0 | Pinned GitHub install exposes and invokes only cook as public entry for E | H14, H15; prior D1 |
| CL14 | P0 | Interactive and print capability differences supported by receipts | CL01, CL02, CL13 |
| CL15 | P1 | Startup and workflow usage attributable without overlap | H11 |

There are 81 proposed rows before deduplication, with overlapping rows sharing evidence where applicable. No CL case has a native result in this milestone.

## Roadmap and decisions

P0 Claude capability evidence precedes E screening. Keep normal subagents and constant model/effort during architecture comparisons. Run P1 model strategy on fixed architecture with role/risk arms, verify served model/effort and keep current repo pins. Worktree isolation has its own acceptance checks. P2 Teams uses a separate fixed-model comparison against standard subagents on coordination-heavy fixtures. Consider scoped memory and LSP only after their retrieval and isolation effects can be measured. No default or invariant change follows from documentation or dry results.
