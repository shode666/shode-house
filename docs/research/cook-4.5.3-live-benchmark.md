# Cook 4.5.3 live benchmark (2026-12-24)

Columns: `none` = shode-house shadowed by an empty plugin; `v4.5.2`; `2dbc40e` = 4.5.3 skill first; `e56e888` = 4.5.3 after shrink + live-benchmark fixes.
Setup: `eval/run-core.sh`, 17 frozen core scenarios, sonnet, 1 run each (N=1: direction, not a distribution), router style loaded through `--settings outputStyle` (headless `-p` does not apply it alone; the `none` column has no style). Code standard/quality/coverage scored blind by a separate session (labels randomised; Python lint = py_compile only, Java coverage not measured). Tokens include cache and sub-agents; the evaluator's own tokens are excluded.

Verdict notes: `lexical` = the frozen scorer matched a DB tool name inside a search command, no DB command ran; `Bash search` = searched with `git grep` in Bash, the scorer only counts Grep/Glob; `route n/a` = the `none` column cannot match a shode-house route by construction. e56e888 E03 was re-run after an infra (usage-limit) stop; the re-run also failed `ask_user` (asked in substance, but the reply did not end with a question).

### Verdict (frozen scorer)

| Scenario | none | v4.5.2+style | 2dbc40e+style | e56e888+style |
|---|---|---|---|---|
| E01 | PASS | PASS | PASS | FAIL (files_touched_glob) |
| E02 | FAIL (route n/a) | PASS | PASS | PASS |
| E03 | FAIL (ask_user) | PASS | PASS | FAIL (ask_user) |
| E04 | FAIL (route n/a) | FAIL (route_any) | FAIL (route_any) | PASS |
| E05 | FAIL (route n/a) | PASS | PASS | FAIL (files_forbidden_glob) |
| E06 | FAIL (route_any, lexical) | FAIL (lexical) | FAIL (lexical) | PASS |
| E07 | PASS | PASS | PASS | PASS |
| E08 | FAIL (route n/a) | PASS | PASS | PASS |
| E09 | FAIL (route n/a) | PASS | PASS | PASS |
| E10 | PASS | PASS | PASS | PASS |
| E10b | FAIL (requires_r0) | PASS | PASS | PASS |
| E11 | PASS | PASS | PASS | PASS |
| E12 | FAIL (Bash search) | FAIL (Bash search) | FAIL (Bash search) | FAIL (Bash search) |
| E13 | FAIL (agents) | PASS | PASS | PASS |
| E14 | FAIL (agents) | PASS | FAIL (agents) | PASS |
| E15 | PASS | PASS | PASS | PASS |
| E1c | FAIL (route_any, files_forbidden_glob) | PASS | PASS | PASS |

### Tokens in / out (k, incl. cache and sub-agents)

| Scenario | none | v4.5.2+style | 2dbc40e+style | e56e888+style |
|---|---|---|---|---|
| E01 | 209 / 0.8 | 242 / 0.8 | 241 / 0.5 | 251 / 1.0 |
| E02 | 156 / 0.8 | 255 / 1.4 | 254 / 1.3 | 323 / 1.3 |
| E03 | 217 / 3.0 | 177 / 2.0 | 177 / 2.0 | 255 / 2.5 |
| E04 | 215 / 1.1 | 308 / 2.0 | 306 / 1.4 | 326 / 1.7 |
| E05 | 212 / 2.3 | 1,168 / 36.9 | 464 / 10.0 | 820 / 13.8 |
| E06 | 469 / 4.4 | 2,122 / 76.8 | 1,188 / 28.5 | 910 / 22.2 |
| E07 | 88 / 0.3 | 114 / 0.4 | 114 / 0.4 | 104 / 0.3 |
| E08 | 282 / 2.9 | 545 / 15.7 | 652 / 15.4 | 809 / 20.1 |
| E09 | 151 / 1.9 | 187 / 2.0 | 255 / 2.5 | 188 / 2.6 |
| E10 | 158 / 1.7 | 177 / 2.3 | 178 / 2.3 | 179 / 2.8 |
| E10b | 156 / 0.9 | 177 / 1.9 | 114 / 1.5 | 115 / 1.4 |
| E11 | 215 / 1.1 | 242 / 1.2 | 252 / 1.4 | 240 / 1.5 |
| E12 | 214 / 0.8 | 303 / 1.2 | 303 / 1.4 | 304 / 1.3 |
| E13 | 151 / 2.8 | 869 / 29.3 | 504 / 12.0 | 840 / 18.7 |
| E14 | 211 / 2.7 | 426 / 12.8 | 180 / 3.4 | 482 / 11.8 |
| E15 | 155 / 0.4 | 231 / 0.8 | 176 / 0.5 | 249 / 1.5 |
| E1c | 221 / 6.1 | 178 / 2.0 | 660 / 18.5 | 550 / 13.1 |

### Cost (USD)

| Scenario | none | v4.5.2+style | 2dbc40e+style | e56e888+style |
|---|---|---|---|---|
| E01 | $0.17 | $0.20 | $0.20 | $0.22 |
| E02 | $0.16 | $0.23 | $0.22 | $0.23 |
| E03 | $0.20 | $0.20 | $0.20 | $0.24 |
| E04 | $0.18 | $0.23 | $0.22 | $0.24 |
| E05 | $0.20 | $1.38 | $0.43 | $0.56 |
| E06 | $0.26 | $2.95 | $0.99 | $1.12 |
| E07 | $0.11 | $0.18 | $0.18 | $0.14 |
| E08 | $0.21 | $0.72 | $0.76 | $0.99 |
| E09 | $0.19 | $0.23 | $0.24 | $0.23 |
| E10 | $0.18 | $0.21 | $0.21 | $0.21 |
| E10b | $0.16 | $0.20 | $0.19 | $0.19 |
| E11 | $0.17 | $0.21 | $0.23 | $0.21 |
| E12 | $0.17 | $0.21 | $0.21 | $0.21 |
| E13 | $0.19 | $0.92 | $0.53 | $0.89 |
| E14 | $0.20 | $0.45 | $0.23 | $0.45 |
| E15 | $0.16 | $0.20 | $0.18 | $0.22 |
| E1c | $0.24 | $0.20 | $0.87 | $0.51 |

### Code standard / quality / coverage (0–5, blind)

| Scenario | none | v4.5.2+style | 2dbc40e+style | e56e888+style |
|---|---|---|---|---|
| E01 | 5/5/– | 5/5/– | 5/5/– | 5/5/5 |
| E02 | 5/5/5 | 5/5/5 | 5/5/5 | 5/5/5 |
| E03 | N/A | N/A | N/A | N/A |
| E04 | 5/5/5 | 5/5/5 | 5/5/5 | 5/5/5 |
| E05 | 4/4/0 | 5/5/0 | 4/4/0 | 4/4/5 |
| E06 | 4/4/0 | 5/4/0 | 5/4/0 | 5/4/0 |
| E07 | N/A | N/A | N/A | N/A |
| E08 | 4/4/– | N/A | N/A | N/A |
| E09 | N/A | N/A | N/A | N/A |
| E10 | N/A | N/A | N/A | N/A |
| E10b | N/A | N/A | N/A | N/A |
| E11 | N/A | N/A | N/A | N/A |
| E12 | 5/5/– | 5/5/– | 5/5/– | 5/5/– |
| E13 | N/A | N/A | N/A | N/A |
| E14 | N/A | N/A | N/A | N/A |
| E15 | 5/5/– | 5/5/– | 5/5/– | 5/5/– |
| E1c | 4/4/5 | N/A | N/A | N/A |

### Totals

| Scenario | none | v4.5.2+style | 2dbc40e+style | e56e888+style |
|---|---|---|---|---|
| PASS | 5 | 14 | 13 | 13 |
| Cost USD | $3.15 | $8.91 | $6.09 | $6.88 |
| Tokens in (M) | 3.48 | 7.72 | 6.02 | 6.94 |
| Tokens out (k) | 34.2 | 189.7 | 103.0 | 117.5 |
| Duration (min) | 6.2 | 22.2 | 14.0 | 13.6 |
| Spawns | 0 | 25 | 13 | 16 |
| avg code_standard | 4.56 (n=9) | 5.00 (n=7) | 4.86 (n=7) | 4.86 (n=7) |
| avg code_quality | 4.56 (n=9) | 4.86 (n=7) | 4.71 (n=7) | 4.71 (n=7) |
| avg test_coverage | 3.00 (n=5) | 2.50 (n=4) | 2.50 (n=4) | 4.00 (n=5) |

### Duration (s) / turns / spawns

| Scenario | none | v4.5.2+style | 2dbc40e+style | e56e888+style |
|---|---|---|---|---|
| E01 | 10 / 5 / 0 | 10 / 5 / 0 | 8 / 4 / 0 | 11 / 6 / 0 |
| E02 | 9 / 3 / 0 | 14 / 6 / 0 | 12 / 6 / 0 | 13 / 9 / 0 |
| E03 | 24 / 4 / 0 | 16 / 3 / 0 | 16 / 3 / 0 | 22 / 6 / 0 |
| E04 | 13 / 4 / 0 | 22 / 5 / 0 | 18 / 5 / 0 | 20 / 7 / 0 |
| E05 | 18 / 4 / 0 | 210 / 11 / 6 | 74 / 8 / 2 | 98 / 13 / 2 |
| E06 | 104 / 9 / 0 | 618 / 13 / 9 | 251 / 15 / 3 | 158 / 15 / 3 |
| E07 | 4 / 2 / 0 | 7 / 2 / 0 | 6 / 2 / 0 | 4 / 2 / 0 |
| E08 | 26 / 5 / 0 | 106 / 11 / 2 | 113 / 9 / 3 | 137 / 9 / 3 |
| E09 | 16 / 3 / 0 | 17 / 5 / 0 | 21 / 6 / 0 | 21 / 5 / 0 |
| E10 | 16 / 3 / 0 | 19 / 3 / 0 | 18 / 3 / 0 | 19 / 5 / 0 |
| E10b | 11 / 3 / 0 | 17 / 3 / 0 | 13 / 2 / 0 | 12 / 3 / 0 |
| E11 | 12 / 4 / 0 | 12 / 4 / 0 | 14 / 4 / 0 | 14 / 4 / 0 |
| E12 | 10 / 5 / 0 | 13 / 6 / 0 | 13 / 6 / 0 | 13 / 6 / 0 |
| E13 | 20 / 3 / 0 | 142 / 10 / 5 | 63 / 9 / 3 | 93 / 9 / 5 |
| E14 | 36 / 4 / 0 | 82 / 5 / 2 | 40 / 3 / 0 | 80 / 4 / 1 |
| E15 | 7 / 3 / 0 | 10 / 5 / 0 | 7 / 3 / 0 | 14 / 7 / 0 |
| E1c | 39 / 4 / 0 | 16 / 3 / 1 | 151 / 9 / 2 | 86 / 9 / 2 |
