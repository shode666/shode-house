Implement: **$ARGUMENTS** (task ID, record URL or feature description)

Use the harness's confirmed record homes, available tools and verification tier.
The full pipeline below applies when that tier requires it; retain triggered experts
and their knowledge. Reuse approved design and implementation authority. Beads,
shell and UI-tool examples are not prerequisites or permission to commit/deploy.

**Contents**

- [Completion](#completion)
- [Pipeline (Phase 2 → 3a → 3b → 4)](#pipeline-phase-2--3a--3b--4)
- [⚠️ Rules](#️-rules)

## Completion

Implement the authorized scope; continue until the changed behaviour is implemented and affected validation passes. Resolve ordinary implementation details from repository evidence; ask only per `shode-house-discipline` § Ask vs derive;
continue-until · stop-when · validation scope → `shode-house-deliverable` § Completion; finishing without intervention is not closing: only the router closes, then reads back (Rule 10).

## Pipeline (Phase 2 → 3a → 3b → 4)

### 0. UI Precondition Check (router — 🔴 auto-trigger)

Before any dispatch or repair, apply [dispatch readiness](./review-readiness.md).
**Producer (skill first):** outside Simple, main produces at every tier. It loads
`skills/discipline/shode-house-workflow/engineering-loop.md`, the `build` method and
`dev-gate`, and follows Context/Plan/Implement/Smoke including build method, dependency
and scope rules. Require pinned acceptance and explicit scope. PRE gates stay before
any edit: Phase 1c `secure`, domain `plan`, approved UI design. Spawn `shode-house:build` only for
parallel independently testable slices (Scope Contract) or on user request. Then main self-checks Standards and Spec and dispatches triggered axes per
[the cook contract](./cook-contract.md) § Review parity; never self-approve.


**🔴 Auto-trigger Phase 3a detection (บังคับ Bash check)**:
```bash
# Detect frontend trigger จาก spec scope (`build`'s planned Files):
echo "$DEV_PLANNED_FILES" | grep -qE "\.(vue|tsx|jsx|svelte|html|css|scss|sass|less)$|/(frontend|components|pages|views|app)/" \
  && export FRONTEND_TRIGGER=1 \
  || export FRONTEND_TRIGGER=0
```

- ถ้า `FRONTEND_TRIGGER=1`:
  - task มี approved spec ที่ Phase 1b ส่งมาไหม?
  - มี `design` artifact (Figma + tokens + a11y + baseline + `design`'s AC) ครบไหม?
  - ไม่มี = **STOP**, route to `cook spec` Phase 1b
  - **🔴 บังคับ ส่ง design POST (Phase 3a) ก่อน Phase 3b reviewers** — ห้าม router "decide skip เพราะ minor change"; auto-detected = auto-required
- ถ้า `FRONTEND_TRIGGER=0` (pure backend/API/data/CLI): proceed without `design`; Phase 3a skip ผ่าน gate อัตโนมัติ

**Detection หลังจาก `build` Phase 2 done** (re-check ก่อน Step 5):
```bash
# TASK_BASE = verified revision recorded before this task; include current task edits
git diff --name-only "$TASK_BASE" --
```

Inspect the successful output for the frontend patterns above. A missing base or
failed diff is unresolved detection, never evidence that frontend was unchanged.
Also inspect task-owned untracked files. In a dirty checkout, attribute changes to
this task using its recorded scope; do not count unrelated user edits as `build`'s work.

ถ้า frontend detected แต่ Phase 1b ไม่มี `design` artifact = `build` touch UI โดยไม่ผ่าน design = scope drift = STOP + escalate

### 1. Context (`build`)

- Read the task in the confirmed tracker and its pinned original spec in the confirmed requirements home. Preserve the canonical ID and record URL/path.
- ปรึกษา `plan` (architecture/requirements/domain reference) ถ้า spec ไม่ชัด — กลับ Phase 1a/1b

### 2. Plan (`build` present)

- Files ที่จะแตะ (Scope Contract format: IN/OUT/Files/Stop/Echo)
- Dependencies ใหม่: distinguish [locked restore from dependency changes](./dependency-readiness.md) before widening scope.
- Migration plan (ถ้า schema change)
- Open questions
- → the router ตรวจเทียบสิทธิ์กับ scope เดิม; ถ้า user สั่ง implement แล้วให้ดำเนินต่อ ไม่ขออนุมัติ file plan ซ้ำ ขอ user เฉพาะ policy, scope ใหม่ หรือผลกระทบที่ยังไม่อนุญาต

### 3. Implement (`build` — Phase 2)

- The existing implementer checks [dependency readiness](./dependency-readiness.md) before implementation or affected checks; report environment BLOCKED separately from implementation or test failure.
- Run the earliest executable-slice checks in Step 4 before expanding dependent work.
- Follow project convention + `design`'s wireframe + design tokens (ห้าม hardcode)
- Money → Decimal/integer (ห้าม float)
- Parallel `build`#1/#2 only for independently testable slices with non-overlapping scope and demonstrated benefit (Scope Contract); otherwise one producer.
- Commit only when authorized; if committing, use Conventional Commits + task ref (`feat(...): ... [bd:42]`). Otherwise record the source revision and uncommitted diff/artifact evidence.

### 4. Smoke Test (`build`) — 🔴 screenshot mandatory ถ้า frontend

Run the existing smallest applicable locked compile/type/lint/test check at
the first executable slice; for an affected process, network or storage
boundary, attempt authorized real service startup/readiness at that slice.
Record command, environment, exit status and failure category (code, environment
or unresolved). Repair in the same owner context before expanding dependent
work. Repeat every affected required check on the final pin; early smoke does
not replace final gates or independent acceptance.

- Start server + curl happy path → paste 200
- Lint + type + unit pass → paste output
- **🔴 ถ้า frontend changed (touch *.vue/*.tsx/*.jsx/*.svelte/*.html/css/scss/components/pages/views/frontend/)**:
  ```bash
  # MUST capture screenshot:
  pnpm exec playwright screenshot --viewport-size=1440,900 http://localhost:3000/<route> tests/visual/<feature>-after.png
  pnpm exec playwright screenshot --viewport-size=375,812 http://localhost:3000/<route> tests/visual/<feature>-mobile-after.png
  ls -lh tests/visual/<feature>-*.png    # paste paths
  ```
  ห้าม hand-off `design` POST ถ้าไม่ paste screenshot path — `design` มี baseline แล้ว ต้องการ "after" เพื่อ diff
- Task note: "Phase 2 done: smoke ok, files: [...], screenshot: [paths ถ้า frontend]"

⏸️ **Gate: pre-ui-check** — lint clean + unit green + smoke pass + screenshot evidence (ถ้า frontend) → unlock Phase 3a

### 5. UI Check (`design` — Phase 3a, sequential gate 🔴 auto-trigger)

**🔴 Auto-trigger** (จาก Step 0 detection): ถ้า frontend changed (git diff match `.vue/.tsx/.jsx/.svelte/.html/.css/.scss` หรือ `frontend/components/pages/views/`) = **MANDATORY**. ห้าม router/`design` "skip เพราะ minor"

`design` เข้า Phase 3a ทำตาม `references/runbooks/design-phase-3a.md` § Process (11 steps). `design` has no Bash: each tool step is a design-run request (catalogue template + typed params) that the router runs per the design-run order in `output-styles/shode-house.md` § Delegation:
1. Read context (task + SPEC-id)
2. App reachable at a loopback URL (Playwright `webServer` templates start it; otherwise the router asks `build` or `operate` (deploy mode))
3. Capture current screenshot (`ui-capture` / `ui-screenshot`)
4. Visual diff (`visual-diff`; Chromatic is not in the catalogue)
5. Design adherence (Grep hardcoded color + off-grid spacing, read-only)
6. a11y axe (`axe-scan` report: violations by id/impact)
7. a11y manual (keyboard + screen reader + paste observations)
8. Contrast verify (`contrast-pair`)
9. Component state (`state-tests`)
10. Content design (manual paste vs spec)
11. AC verification (bullet per AC + evidence path)

**🔴 Anti-Puppet UX/UI (บังคับ — `shode-house-deliverable` § Anti-Puppet Rule)**: ห้าม claim PASS โดยไม่ paste tool output. Verdict format: `references/runbooks/design-phase-3a.md` § Verdict format

Verdict:
- **PASS** → task note "Phase 3a `design` POST PASS — evidence: [visual-diff run id, axe report path, AC bullets]" → unlock Phase 3b
- **FAIL** → task note "Phase 3a FAIL — [specific issues + paths]" → Triage routing:
  - Implementation gap (`build` ทำผิด wireframe) → loop Phase 2
  - Design baseline ผิด (`design`'s own AC ไม่ถูก) → loop Phase 1b

⏸️ **Gate: pre-code-review** — `design` POST PASS → unlock Phase 3b. Pure backend (no frontend trigger) skip Phase 3a → ผ่าน gate อัตโนมัติ

### 6. Code Review (Phase 3b — self-check, then one fresh spawn per dispatched axis)

> Read `skills/discipline/review-checklist/SKILL.md` via the host's skill or file loader. Axis plan = [the cook contract](./cook-contract.md) § Review parity:
> record it as the `[REVIEW DISPATCH CARD]`, then dispatch every DISPATCH axis only after the selected producer has returned pinned evidence;
> first bind pending work with the contract SHA-256 pin. Run `git diff --binary HEAD -- <paths>` with checked exit status,
> hash its exact bytes, include untracked hashes separately and require each reviewer to confirm the digest in its return.
> Apply [Dispatch readiness](./review-readiness.md) to the pinned Build output. Reviewers still run required checks.
> standards and spec are main's SELF-CHECK; the contract names when they dispatch fresh; runtime, security and domain rules → `references/workflows/review.md` § Step 1 (rules 1-2)

Kickoff: pin fixed point ก่อน fan-out (`skills/discipline/review-checklist/intake.md`); method per axis = the 6 Kickoff lines of
`references/workflows/review.md` § Step 1 (standards, runtime, security, domain, ui, spec). Here: runtime
(`shode-house:verify`, Integration/E2E/Contract/Load/a11y/Pen) is DISPATCH when review.md rule 1 says so — harness
risk tier, process/network/storage boundary or project requirements; ui reuses the Phase 3a verdict when it covers the
current revision and is dispatched again only if UI files changed after 3a.
Spec axis (`shode-house:plan` when dispatched, แยกจาก standards; otherwise main's self-check): (a) requirement ที่ขาด/ทำครึ่ง (b) scope creep (c) implement ผิด
— `skills/discipline/review-checklist/spec-axis.md`; input = diff range ที่ pin ไว้ + pinned spec URL/path, revision and AC IDs (ส่ง path ไม่ส่งเนื้อหา);
ไม่มี spec → `BLOCKED: no-spec` ("no spec available") พร้อม sources ที่ตรวจแล้ว = missing acceptance ที่ router relay ให้ user ห้าม pass เงียบ

🔴 **aggregate ห้าม merge/rerank ข้ามแกน** — รายงานแยกหัวข้อ `## Standards` / `## Spec` + ปิดท้าย 1 บรรทัดบอกจำนวน finding และตัวแย่สุด **ในแต่ละแกน**

**ทุกคน apply**:
- Severity grading (🔴/🟠/🟡/🔵/💡) — see `review-checklist` § Severity Grading
- confirmed evidence home, Markdown fallback — see `skills/discipline/review-checklist/report-format.md`
- Loop routing recommendation — see `skills/discipline/review-checklist/report-format.md` § Loop Routing
- Anti-Puppet gate (paste tool output, no "should be fine") — see `review-checklist` § Gate ที่ทุกแกนต้องผ่าน

Return a summary with separate axis verdicts. Store only with write authority in the confirmed evidence home.

### 7. Triage (router — Phase 4)

Use only authorized tracker operations. If unavailable, report proposed changes
and pending sync. Reconcile the same record before retrying. Read back the actual
terminal status from that tracker before reporting closure.

```bash
# router decides loop routing:
if any critical/major:
  create bug task linked discovered-from <id>   # confirmed tracker; Markdown fallback
  # Route loop:
  if finding_type in [code, perf, security_impl, test_coverage]:
    → Phase 2 (`build` fix)
  elif finding_type in [ui, design_adherence, visual_diff, a11y_manual]:
    → Phase 1b (`design` redesign baseline)
  elif finding_type in [spec, ac, regulation, business_rule]:
    → Phase 1a (`plan` (requirements mode) ∥ `plan` (architecture mode) revise)
elif any minor:
  create low-priority task (defer P4 backlog)
  → close <id>, reason "minor deferred <source_revision_and_diff_evidence> <test_result>" # when closure authorized
else: # clean
  close <id>, reason "clean <source_revision_and_diff_evidence> <test_result>" # when closure authorized

# 🔴 M8 Close-on-Done Guard (บังคับหลังทุก close):
read back <id>   # ต้องอ่านได้ว่า CLOSED แล้ว paste output — ห้าม claim "ปิดแล้ว" ลอย ๆ

if iter > 3:
  STOP — broadcast "[router] <id> exceeded iter 3 — escalating user"
```

⏸️ **Gate: pre-loop-exit** — clean + iter ≤ 3 → Phase 5 (continuous per-task deploy or user manual batch — v3.3 no sprint)

## ⚠️ Rules

0. 🔴 frontend involved → `design` artifact ต้องมีก่อน `build` start (pre-implement-ui)
1. ต้องมี spec ที่ยืนยันแหล่งและ revision แล้ว → ถ้าไม่มีรัน `cook spec <id>` ก่อน
2. 🔴 **Phase 3a `design` POST = sequential gate** ก่อน Phase 3b. Phase 3b reviewers ห้าม start ถ้า `design` ยังไม่ approve
3. **Phase 3b reviewers คนละ reviewer context** (fresh spawn per axis) — parallel เมื่อทำได้; sequential ได้แต่ห้ามใช้ self-review แทน independent verdict
4. 🔴 **Phase 4 Triage routing precise** (code→2, UI→1b, spec→1a) — ห้าม "ผ่านครึ่ง ๆ" ข้าม deploy
5. 🔴 Loop iter ≤ 3 ต่อ task; > 3 → escalate user
6. Producer เขียน unit test + mutation; standards check ตรวจ quality
7. `verify` (runtime axis) integration/E2E + contract + load + a11y axe สำหรับ critical path
8. domain type validation บังคับสำหรับ sensitive (parallel ใน Phase 3b)
9. ห้าม merge จน Phase 3a + 3b ผ่าน + Phase 4 clean (pre-loop-exit gate)
10. 🔴 **Close-on-Done (M8)**: เมื่อ closure อยู่ใน authority ให้บันทึก verdict + source revision/diff evidence + test result แล้ว read back สถานะจริง. Commit/merge เป็นเงื่อนไขเฉพาะเมื่อ acceptance ต้องการและได้รับ authorization; ห้ามสร้าง commit เพื่อให้ template ครบ
11. Batch หลาย task อิสระในรอบเดียว → ใช้ `shode-house:drain` skill (worktree fan-out + serial cherry-pick + close-on-done) ไม่ใช่ cook implement ซ้ำ ๆ
12. ตอบภาษาเดียวกับที่ user เขียนมาล่าสุด (`shode-house-discipline` § Response Language); code/path/command/log verbatim
