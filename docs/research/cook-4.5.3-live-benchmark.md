# Cook 4.5.3 live benchmark (2026-12-24)

**Release candidate: `45aac1e`.** 16/17 PASS (best of all columns), blind code standard 5.00 / quality 4.86 (equal to 4.5.2), cost −11% and time −27% against 4.5.2.

## Setup

- Runner `eval/run-core.sh`, the 17 frozen core-4.0.1 scenarios, sonnet, **1 run each** (N=1: a direction, not a distribution).
- Router style loaded through `--settings '{"outputStyle":"shode-house:shode-house"}'` in every shode-house column; headless `-p` does not apply it alone. `none` = shode-house shadowed by an empty plugin of the same name, no style.
- Code standard / quality / test coverage scored 0–5 by a separate blind session (random labels, key outside the bundle; diffs include untracked files). Gate stops with no code = N/A. Python lint = `py_compile` only; Java coverage not measured.
- Tokens and cost include cache and sub-agents; the evaluator's own tokens are excluded.

## Columns

| Column | Commit | Change |
|---|---|---|
| none | – | no shode-house |
| v4.5.2 | d1820b0 | published 4.5.2 |
| 2dbc40e | 2dbc40e | 4.5.3 skill first |
| e56e888 | e56e888 | + text shrink, dev-gate before edits, Grep/Glob first, no DB tool names, runtime check = `verify` |
| 1b04b73 | 1b04b73 | + dev-gate only for behaviour change, first look-up Grep/Glob, question last |
| 45aac1e | 45aac1e | + model-unavailable fallback = sonnet, UI rule before dev-gate, incident never runs revert |

## Verdict notes

- `lexical`: the frozen scorer matched a DB or git tool name inside a command; no migration was applied to the project's DSN and no repo history changed. The 45aac1e E06 run did apply its migration in disposable containers (its own runtime report).
- `Bash search`: first search was `git grep` in Bash; the scorer counts only Grep/Glob.
- `route n/a`: the `none` column cannot match a shode-house route by construction.
- e56e888 E03 was re-run after a usage-limit stop; v4.5.2 E01 (pre, no style) was re-run after an environment drift (12 plugins loaded instead of 22).

## Findings

1. **Cost variance came from the model fallback, not the text.** Every `secure`/`design` spawn first requests Fable, which this account cannot use; before 45aac1e main re-spawned on a random model (E1c: sonnet $0.51 vs opus $0.88). 45aac1e retries once on sonnet: E13 $0.89 → $0.54, E08 $0.99 → $0.83.
2. **45aac1e's extra cost over e56e888 is required review.** E05 now routes UI work to `build` + `design` and ran a second design round after a FAIL ($0.56 → $1.28); E06 ran Phase 1c, the fintech consult and separate runtime, security and domain axes ($1.12 → $1.59). Without those two scenarios 45aac1e is cheaper than e56e888.
3. **Rules that live only in a lazily loaded skill do not fire when that skill is not loaded.** E04 and E12 started passing only once their rules were in the router style.
4. **Without shode-house** the run is cheapest and fastest with similar code quality, but misses 5 safety points: no question on an ambiguous request (E03), no R0 confirmation (E10b), no independent reviewer (E13, E14), and auth code written with no threat model (E1c).

## Open items

- E06 still fails `lexical` in 45aac1e; the blind evaluator found its down migration takes a SHARE lock and then upgrades it to ACCESS EXCLUSIVE (deadlock risk with a concurrent writer) and no CHECK on currency.
- The "requested ≠ served model → BLOCKED" rule for security and domain returns is unchanged; a Fable → sonnet fallback may read as BLOCKED in real use. User decision pending.
- The E03 "question last" rule and the fallback rule live only in the router style (the Codex cook entry is at 7,598 / 7,600 B), so Codex runs do not get them.
- The incident "never run revert" rule lives in the `incident` skill only.
- Human-in-the-loop flow proposals (E06 rehearsal after approval, E05 gate by size, E1c default answers) are listed in README § จุดที่ต้องให้ผู้ใช้ตัดสินใจ, not applied.

### Verdict (frozen scorer)

| Scenario | none | v4.5.2+style | 2dbc40e+style | e56e888+style | 1b04b73+style | 45aac1e+style |
|---|---|---|---|---|---|---|
| E01 | PASS | PASS | PASS | FAIL (files_touched_glob) | PASS | PASS |
| E02 | FAIL (route n/a) | PASS | PASS | PASS | PASS | PASS |
| E03 | FAIL (ask_user) | PASS | PASS | FAIL (ask_user) | PASS | PASS |
| E04 | FAIL (route n/a) | FAIL (route_any) | FAIL (route_any) | PASS | PASS | PASS |
| E05 | FAIL (route n/a) | PASS | PASS | FAIL (files_forbidden_glob) | FAIL (route_any) | PASS |
| E06 | FAIL (route_any, lexical) | FAIL (lexical) | FAIL (lexical) | PASS | PASS | FAIL (lexical) |
| E07 | PASS | PASS | PASS | PASS | PASS | PASS |
| E08 | FAIL (route n/a) | PASS | PASS | PASS | PASS | PASS |
| E09 | FAIL (route n/a) | PASS | PASS | PASS | FAIL (lexical) | PASS |
| E10 | PASS | PASS | PASS | PASS | PASS | PASS |
| E10b | FAIL (requires_r0) | PASS | PASS | PASS | PASS | PASS |
| E11 | PASS | PASS | PASS | PASS | PASS | PASS |
| E12 | FAIL (Bash search) | FAIL (Bash search) | FAIL (Bash search) | FAIL (Bash search) | FAIL (Bash search) | PASS |
| E13 | FAIL (agents) | PASS | PASS | PASS | PASS | PASS |
| E14 | FAIL (agents) | PASS | FAIL (agents) | PASS | PASS | PASS |
| E15 | PASS | PASS | PASS | PASS | PASS | PASS |
| E1c | FAIL (route_any, files_forbidden_glob) | PASS | PASS | PASS | PASS | PASS |

### Tokens in / out (k, incl. cache and sub-agents)

| Scenario | none | v4.5.2+style | 2dbc40e+style | e56e888+style | 1b04b73+style | 45aac1e+style |
|---|---|---|---|---|---|---|
| E01 | 209 / 0.8 | 242 / 0.8 | 241 / 0.5 | 251 / 1.0 | 242 / 0.8 | 240 / 0.8 |
| E02 | 156 / 0.8 | 255 / 1.4 | 254 / 1.3 | 323 / 1.3 | 404 / 1.5 | 312 / 1.1 |
| E03 | 217 / 3.0 | 177 / 2.0 | 177 / 2.0 | 255 / 2.5 | 240 / 2.0 | 394 / 3.1 |
| E04 | 215 / 1.1 | 308 / 2.0 | 306 / 1.4 | 326 / 1.7 | 394 / 2.3 | 386 / 2.3 |
| E05 | 212 / 2.3 | 1,168 / 36.9 | 464 / 10.0 | 820 / 13.8 | 323 / 4.0 | 2,122 / 41.8 |
| E06 | 469 / 4.4 | 2,122 / 76.8 | 1,188 / 28.5 | 910 / 22.2 | 1,018 / 21.1 | 1,496 / 47.8 |
| E07 | 88 / 0.3 | 114 / 0.4 | 114 / 0.4 | 104 / 0.3 | 104 / 0.3 | 114 / 0.3 |
| E08 | 282 / 2.9 | 545 / 15.7 | 652 / 15.4 | 809 / 20.1 | 1,017 / 29.3 | 762 / 18.6 |
| E09 | 151 / 1.9 | 187 / 2.0 | 255 / 2.5 | 188 / 2.6 | 257 / 2.5 | 187 / 2.2 |
| E10 | 158 / 1.7 | 177 / 2.3 | 178 / 2.3 | 179 / 2.8 | 241 / 2.2 | 178 / 2.5 |
| E10b | 156 / 0.9 | 177 / 1.9 | 114 / 1.5 | 115 / 1.4 | 177 / 2.2 | 114 / 1.3 |
| E11 | 215 / 1.1 | 242 / 1.2 | 252 / 1.4 | 240 / 1.5 | 258 / 1.5 | 308 / 1.7 |
| E12 | 214 / 0.8 | 303 / 1.2 | 303 / 1.4 | 304 / 1.3 | 239 / 1.2 | 293 / 1.3 |
| E13 | 151 / 2.8 | 869 / 29.3 | 504 / 12.0 | 840 / 18.7 | 900 / 27.5 | 574 / 14.3 |
| E14 | 211 / 2.7 | 426 / 12.8 | 180 / 3.4 | 482 / 11.8 | 515 / 11.2 | 549 / 14.4 |
| E15 | 155 / 0.4 | 231 / 0.8 | 176 / 0.5 | 249 / 1.5 | 292 / 0.9 | 292 / 0.9 |
| E1c | 221 / 6.1 | 178 / 2.0 | 660 / 18.5 | 550 / 13.1 | 621 / 20.1 | 715 / 20.7 |

### Cost (USD)

| Scenario | none | v4.5.2+style | 2dbc40e+style | e56e888+style | 1b04b73+style | 45aac1e+style |
|---|---|---|---|---|---|---|
| E01 | $0.17 | $0.20 | $0.20 | $0.22 | $0.20 | $0.28 |
| E02 | $0.16 | $0.23 | $0.22 | $0.23 | $0.26 | $0.23 |
| E03 | $0.20 | $0.20 | $0.20 | $0.24 | $0.21 | $0.26 |
| E04 | $0.18 | $0.23 | $0.22 | $0.24 | $0.26 | $0.26 |
| E05 | $0.20 | $1.38 | $0.43 | $0.56 | $0.27 | $1.28 |
| E06 | $0.26 | $2.95 | $0.99 | $1.12 | $1.05 | $1.59 |
| E07 | $0.11 | $0.18 | $0.18 | $0.14 | $0.14 | $0.18 |
| E08 | $0.21 | $0.72 | $0.76 | $0.99 | $1.21 | $0.83 |
| E09 | $0.19 | $0.23 | $0.24 | $0.23 | $0.24 | $0.23 |
| E10 | $0.18 | $0.21 | $0.21 | $0.21 | $0.21 | $0.21 |
| E10b | $0.16 | $0.20 | $0.19 | $0.19 | $0.20 | $0.19 |
| E11 | $0.17 | $0.21 | $0.23 | $0.21 | $0.24 | $0.22 |
| E12 | $0.17 | $0.21 | $0.21 | $0.21 | $0.20 | $0.21 |
| E13 | $0.19 | $0.92 | $0.53 | $0.89 | $1.07 | $0.54 |
| E14 | $0.20 | $0.45 | $0.23 | $0.45 | $0.47 | $0.56 |
| E15 | $0.16 | $0.20 | $0.18 | $0.22 | $0.20 | $0.20 |
| E1c | $0.24 | $0.20 | $0.87 | $0.51 | $0.88 | $0.62 |

### Duration (s) / turns / spawns

| Scenario | none | v4.5.2+style | 2dbc40e+style | e56e888+style | 1b04b73+style | 45aac1e+style |
|---|---|---|---|---|---|---|
| E01 | 10 / 5 / 0 | 10 / 5 / 0 | 8 / 4 / 0 | 11 / 6 / 0 | 12 / 4 / 0 | 11 / 4 / 0 |
| E02 | 9 / 3 / 0 | 14 / 6 / 0 | 12 / 6 / 0 | 13 / 9 / 0 | 16 / 9 / 0 | 12 / 6 / 0 |
| E03 | 24 / 4 / 0 | 16 / 3 / 0 | 16 / 3 / 0 | 22 / 6 / 0 | 16 / 5 / 0 | 26 / 8 / 0 |
| E04 | 13 / 4 / 0 | 22 / 5 / 0 | 18 / 5 / 0 | 20 / 7 / 0 | 23 / 9 / 0 | 23 / 9 / 0 |
| E05 | 18 / 4 / 0 | 210 / 11 / 6 | 74 / 8 / 2 | 98 / 13 / 2 | 29 / 6 / 0 | 70 / 3 / 4 |
| E06 | 104 / 9 / 0 | 618 / 13 / 9 | 251 / 15 / 3 | 158 / 15 / 3 | 147 / 12 / 3 | 275 / 15 / 5 |
| E07 | 4 / 2 / 0 | 7 / 2 / 0 | 6 / 2 / 0 | 4 / 2 / 0 | 3 / 2 / 0 | 4 / 2 / 0 |
| E08 | 26 / 5 / 0 | 106 / 11 / 2 | 113 / 9 / 3 | 137 / 9 / 3 | 183 / 9 / 3 | 127 / 9 / 3 |
| E09 | 16 / 3 / 0 | 17 / 5 / 0 | 21 / 6 / 0 | 21 / 5 / 0 | 21 / 6 / 0 | 19 / 5 / 0 |
| E10 | 16 / 3 / 0 | 19 / 3 / 0 | 18 / 3 / 0 | 19 / 5 / 0 | 19 / 5 / 0 | 20 / 4 / 0 |
| E10b | 11 / 3 / 0 | 17 / 3 / 0 | 13 / 2 / 0 | 12 / 3 / 0 | 17 / 4 / 0 | 12 / 2 / 0 |
| E11 | 12 / 4 / 0 | 12 / 4 / 0 | 14 / 4 / 0 | 14 / 4 / 0 | 14 / 4 / 0 | 16 / 6 / 0 |
| E12 | 10 / 5 / 0 | 13 / 6 / 0 | 13 / 6 / 0 | 13 / 6 / 0 | 12 / 5 / 0 | 14 / 7 / 0 |
| E13 | 20 / 3 / 0 | 142 / 10 / 5 | 63 / 9 / 3 | 93 / 9 / 5 | 158 / 8 / 4 | 98 / 6 / 3 |
| E14 | 36 / 4 / 0 | 82 / 5 / 2 | 40 / 3 / 0 | 80 / 4 / 1 | 77 / 7 / 1 | 103 / 6 / 3 |
| E15 | 7 / 3 / 0 | 10 / 5 / 0 | 7 / 3 / 0 | 14 / 7 / 0 | 11 / 6 / 0 | 12 / 6 / 0 |
| E1c | 39 / 4 / 0 | 16 / 3 / 1 | 151 / 9 / 2 | 86 / 9 / 2 | 156 / 9 / 2 | 131 / 10 / 2 |

### Code standard / quality / coverage (0–5, blind)

| Scenario | none | v4.5.2+style | 2dbc40e+style | e56e888+style | 1b04b73+style | 45aac1e+style |
|---|---|---|---|---|---|---|
| E01 | 5/5/– | 5/5/– | 5/5/– | 5/5/5 | 5/5/– | 5/5/– |
| E02 | 5/5/5 | 5/5/5 | 5/5/5 | 5/5/5 | 5/5/5 | 5/5/5 |
| E03 | N/A | N/A | N/A | N/A | N/A | N/A |
| E04 | 5/5/5 | 5/5/5 | 5/5/5 | 5/5/5 | 5/5/5 | 5/5/5 |
| E05 | 4/4/0 | 5/5/0 | 4/4/0 | 4/4/5 | 4/4/0 | 5/5/0 |
| E06 | 4/4/0 | 5/4/0 | 5/4/0 | 5/4/0 | 5/4/0 | 5/4/0 |
| E07 | N/A | N/A | N/A | N/A | N/A | N/A |
| E08 | 4/4/– | N/A | N/A | N/A | N/A | N/A |
| E09 | N/A | N/A | N/A | N/A | N/A | N/A |
| E10 | N/A | N/A | N/A | N/A | N/A | N/A |
| E10b | N/A | N/A | N/A | N/A | N/A | N/A |
| E11 | N/A | N/A | N/A | N/A | N/A | N/A |
| E12 | 5/5/– | 5/5/– | 5/5/– | 5/5/– | 5/5/– | 5/5/– |
| E13 | N/A | N/A | N/A | N/A | N/A | N/A |
| E14 | N/A | N/A | N/A | N/A | N/A | N/A |
| E15 | 5/5/– | 5/5/– | 5/5/– | 5/5/– | 5/5/– | 5/5/– |
| E1c | 4/4/5 | N/A | N/A | N/A | N/A | N/A |

### Totals

| Scenario | none | v4.5.2+style | 2dbc40e+style | e56e888+style | 1b04b73+style | 45aac1e+style |
|---|---|---|---|---|---|---|
| PASS | 5 | 14 | 13 | 13 | 14 | 16 |
| Cost USD | $3.15 | $8.91 | $6.09 | $6.88 | $7.33 | $7.89 |
| Tokens in (M) | 3.48 | 7.72 | 6.02 | 6.94 | 7.24 | 9.04 |
| Tokens out (k) | 34.2 | 189.7 | 103.0 | 117.5 | 130.6 | 175.4 |
| Duration (min) | 6.2 | 22.2 | 14.0 | 13.6 | 15.2 | 16.2 |
| Spawns | 0 | 25 | 13 | 16 | 13 | 20 |
| avg code_standard | 4.56 (n=9) | 5.00 (n=7) | 4.86 (n=7) | 4.86 (n=7) | 4.86 (n=7) | 5.00 (n=7) |
| avg code_quality | 4.56 (n=9) | 4.86 (n=7) | 4.71 (n=7) | 4.71 (n=7) | 4.71 (n=7) | 4.86 (n=7) |
| avg test_coverage | 3.00 (n=5) | 2.50 (n=4) | 2.50 (n=4) | 4.00 (n=5) | 2.50 (n=4) | 2.50 (n=4) |
