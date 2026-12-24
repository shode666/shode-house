# cook init — Project Scaffold

Apply the requested scaffold/adoption scope and actual host capabilities. Reuse
confirmed project choices and authorization; ask only for missing decisions or
new scope. The examples below do not authorize installing tools, hooks, a tracker,
or a runtime beyond that scope. Preserve existing project record homes and use
the harness checkpoint when no separate script runtime has been adopted.

**Mode detection** (router):

```bash
if [ -z "$ARGUMENTS" ] || [[ "$ARGUMENTS" != --quick* ]]; then
  MODE="interactive"   # Phase 1+2+3+4 (current cook init wizard)
else
  MODE="quick"         # Skip Phase 1, jump to `operate` (deploy mode) direct (replaces /setup-project)
  STACK="${ARGUMENTS#--quick }"
fi
```

**Contents**

- [🛡️ Phase 0 — Brownfield guard (บังคับก่อนทุก mode; ห้ามทำลายโครงสร้างเดิม)](#️-phase-0--brownfield-guard-บังคับก่อนทุก-mode-ห้ามทำลายโครงสร้างเดิม)
- [Mode A — Interactive wizard (default; no args หรือ project-name)](#mode-a--interactive-wizard-default-no-args-หรือ-project-name)
- [Mode B — `--quick "<stack>"` (replaces /setup-project)](#mode-b----quick-stack-replaces-setup-project)
- [⚠️ Rules (ทุก mode)](#️-rules-ทุก-mode)
- [Skill composition](#skill-composition)

## 🛡️ Phase 0 — Brownfield guard (บังคับก่อนทุก mode; ห้ามทำลายโครงสร้างเดิม)

ตรวจว่า fresh หรือ brownfield ก่อน scaffold:

```bash
# brownfield = มี git repo (.git เป็น dir / file ของ worktree / symlink แม้ชี้ไปที่ไม่มี) หรือมีไฟล์ใด ๆ (manifest, source, dotfile)
# fresh = โฟลเดอร์ว่างเท่านั้น (false brownfield ปลอดภัย; false fresh ทับไฟล์เดิม)
{ [ -e .git ] || [ -L .git ] || ls -A | grep -q . ; } && PROJECT="brownfield" || PROJECT="fresh"
```

- **fresh** → scaffold เต็ม (Phase 2 / Mode B ตามปกติ)
- **brownfield** → **ADOPT mode (non-destructive)** — *check-first → reuse → gap-fill*:
  1. **Check ของเดิมก่อนเสมอ** (ห้ามเดา/ห้ามทับ): `harness-contract` marker มีไหม? · มี `CLAUDE.md`/`AGENTS.md` ไหม? · มี CI / test runner / pre-commit / Makefile / tracker (bd/Jira/Linear) อยู่แล้วไหม? (Glob/Grep ของจริง)
  2. **มีอยู่แล้ว → reuse + ปรับใช้** ของเขา (ไม่สร้างซ้ำ ไม่ทับ); เติมเฉพาะ **ส่วนที่ขาด**
  3. **ขาดส่วนไหน → ตรวจ scope ที่อนุญาต**: เติมส่วนที่อยู่ในคำขอได้; ถ้าเป็น scope ใหม่ให้ถามก่อน เขียนเฉพาะไฟล์ที่ยังไม่มี
  4. ไฟล์ที่จะชน → `<file>.shode-house.new` + ถาม user ก่อน merge; ไม่ auto-replace
  5. **เมื่อ scope รวมการบันทึก harness ใน project guidance** ให้ append section `## Harness (shode-house)` ลง project's `CLAUDE.md` (ถ้าไม่มีใช้ `AGENTS.md`; ไม่ทับเนื้อเดิม); มิฉะนั้นใช้ confirmed record home:
     ```md
     ## Harness (shode-house) — <date>
     <!-- harness-contract -->
     - Contract: fan-out cap=<N> · retry=backoff · checkpoint=<bd|ledger> · token budget=<...>
     - Long-run: map-reduce batch subagent + idempotent resume
     - Tracker: <bd|jira|linear (reuse ของเดิม)>
     - Runner: <generated path | ยังไม่ generate (YAGNI; gen เมื่อมี long-run need)>
     - Reused: <ของเดิมที่ปรับใช้> | Added: <ส่วนที่เติม>
     ```
  6. ตรวจ diff ทุกไฟล์; ไม่ขอ confirm ซ้ำสำหรับงานใน scope ที่อนุญาตแล้ว Commit แยก `chore(shode-house): adopt harness contract` เฉพาะเมื่อมี commit authority

> data-loss = carve-out "ห้ามตัด/ห้ามเสี่ยง". brownfield adopt = **check ของเดิม → reuse → เติมที่ขาด → document ใน CLAUDE.md** โดยโครงสร้าง project เดิมไม่เปลี่ยน

### Phase 0 — runtime ignore rule (only for an adopted script runtime)

Apply this section only when the target project explicitly uses the script
runtime described below. Claude Code installs ship the hooks and scripts, but hooks being
present is not engagement: the guards judge a project only once it has `.shode-house/state`,
which the plugin never creates implicitly. Do not install a runner, change hooks, or create
runtime state to satisfy this reference. For other projects, keep the project's
tracker/Markdown checkpoint workflow and skip this runtime-specific step.

`.shode-house/` คือ runtime dir ที่ script ของ milestone นี้เขียน state/approval/side-effect ลงไป
(bd:shode-house-5cs.5) — ต้องมี root-anchored ignore rule ใน target project's `.gitignore` ก่อน
scaffold ต่อ ไม่งั้น approval JSON ที่ script เขียนจะโผล่เป็น untracked dirt ทุกครั้งที่ grant ใหม่
(bd:shode-house-5cs.5 iter4 root cause). Leading slash ตั้งใจ — ระบุ dir ที่ ROOT เท่านั้น ไม่ ignore
ทุก dir ชื่อนี้ทุก depth:

Rule line (exact spelling): `/.shode-house/`. ทำด้วย Read + Edit/Write tool เท่านั้น **ห้ามทำผ่าน Bash**
(ทั้ง script, `printf >>`, `grep`, `cat`): ใน project ที่มี engagement อยู่แล้ว hook ของ scope lock DENY ทุก Bash
command ที่เอ่ยชื่อ directory นี้ (`references/scope-lock.md` § Enforcement ceiling) — `cook init` ซ้ำผ่าน Bash จะถูกปฏิเสธ.
Idempotent — รันซ้ำกี่ครั้งก็เหลือ rule ที่ effective เดียว; ไม่ทับ/reorder/reformat entry เดิม:

1. Read `.gitignore` ที่ project root ด้วย Read tool
2. มีบรรทัดที่ตัด `/` นำหน้า 1 ตัวและ `/` ท้าย 1 ตัวแล้วเท่ากับ `.shode-house` (exact หรือ equivalent spelling:
   `/.shode-house/`, `.shode-house/`, `.shode-house`, `/.shode-house`) → no-op, จบ. prefix/glob แบบ `.shode-house/*`
   คือคนละความหมาย ไม่นับเทียบเท่า
3. ไม่มีไฟล์ → Write tool สร้าง `.gitignore` ที่ project root = rule นี้บรรทัดเดียว + newline
4. มีไฟล์ → append rule ที่ท้ายไฟล์จริง (หลังบรรทัดว่างท้ายไฟล์ด้วย) เก็บทุก byte เดิมไว้; ไฟล์ที่ไม่ลงท้ายด้วย
   newline → ใส่ newline 1 ตัวก่อน rule (ไม่ glue กับบรรทัดสุดท้าย); ไฟล์ลงท้ายด้วย newline หลัง rule เสมอ:
   - ไฟล์ว่าง หรือมีแต่บรรทัดว่าง → Write tool = เนื้อหาเดิมทุกตัวอักษร (+ newline ถ้าเนื้อหาไม่ว่างและไม่ลงท้ายด้วย
     newline) + rule นี้ + newline — append ไม่ทับ: บรรทัดว่างเดิมยังอยู่ครบ
   - ไม่งั้น → Edit tool: `old_string` = ข้อความตั้งแต่บรรทัดสุดท้ายที่ไม่ว่างจนจบไฟล์ (รวมบรรทัดว่างท้ายไฟล์;
     ขยายขึ้นไปทีละบรรทัดจน unique), `new_string` = ข้อความเดิมนั้นทุกตัวอักษร (+ newline ถ้าไม่ลงท้ายด้วย newline)
     + rule นี้ + newline — ไม่แตะ entry เดิม
5. Read `.gitignore` ที่ project root อีกครั้ง → ยืนยันว่ามี effective rule เดียว (ไม่มี duplicate line),
   rule เป็นบรรทัดสุดท้ายของไฟล์ และไฟล์ลงท้ายด้วย newline

- เกิดก่อน Phase 2 scaffold (`operate` (deploy mode)'s `.gitignore` step ด้านล่างเติมรายการอื่นต่อจากที่นี่ ไม่ทับ)

---

## Mode A — Interactive wizard (default; no args หรือ project-name)

### Phase 1: Discover (router clarify ก่อน scaffold)

ถาม batch 4-6 คำถาม option-style ผ่าน `AskUserQuestion`:

- Q1 Project type: web app (FE + BE) · API service · mobile · CLI/library · full-stack monorepo
- Q2 Primary stack: TypeScript (Next/Nest/Bun) (Recommended modern) · Python (FastAPI/Django + uv) · Go (Chi/Echo + sqlc) · Java/Kotlin (Spring Boot) · other
- Q3 Domain focus: generic, or `plan` with the fintech · erp · sap · booking · insurance · trading · ecommerce domain reference
- Q4 Tracker (reuse the confirmed project choice): Beads · GitHub Issues · Linear · Jira · Asana · Redmine · other or Markdown
- Q5 Engagement mode: Hybrid (Recommended; AFK pre-deploy + interactive deploy) · AFK (R0 only asks) · Interactive (every hand-off asks)
- Q6 Sandbox: Docker (default) · Podman (rootless) · Devcontainer · Cloud (Codespaces/Vercel)

### Phase 2: Scaffold (`operate` (deploy mode) + `plan` (requirements mode) parallel)

> 🔴 brownfield (Phase 0) → ADOPT mode: เขียนเฉพาะไฟล์ที่ยังไม่มี; ห้ามทับของเดิม; ชน → `*.shode-house.new` + ถาม

[`operate` (deploy mode)] รับ stack/sandbox → setup:
- Folder structure ตาม convention
- Dockerfile + docker-compose (multi-stage, non-root, healthcheck)
- Pre-commit hooks (format/lint/type/secret)
- Makefile (`make dev/test/build/deploy/worktree`)
- CI workflow (GitHub Actions / GitLab CI)
- `.env.example` + `.gitignore`
- README + CONTRIBUTING + CLAUDE.md (AI agent onboarding)
- **UI test toolchain** (auto ถ้า Q1=Web app/Full-stack monorepo): Playwright + @axe-core/playwright + visual baseline + `make ui-test/ui-baseline/ui-test-ui` + ui-test CI job (required check on main, blocks `pre-merge-ui` gate)

[`plan` (requirements mode)] รับ domain → seed:
- BRD template (`outputs/brd.md`) + sample FR
- Tracker: reuse the confirmed tracker (harness contract; Markdown fallback) — no install/migrate
- Sample BR/FR/Story tracker entry
- Glossary template (ubiquitous language)

[router] record confirmed engagement defaults in the selected checkpoint;
if the project explicitly adopted the script runtime, its config may be:
- `.shode-house/config.yaml`:
  ```yaml
  mode: hybrid
  tracker: "<confirmed tracker>"
  sandbox: docker
  domain: fintech
  stack: typescript
  ```

### Phase 3: Verify (`operate` (deploy mode) — anti-puppet)

```bash
make dev                     # ต้อง up healthy
docker compose ps             # paste output
curl localhost:PORT/health   # paste 200
# confirmed tracker: find ready → paste list (Markdown fallback: task file)
git log --oneline             # paste init commit

# ถ้า Web app/Full-stack:
make ui-test                 # paste Playwright + axe output (sample test = 1 placeholder spec)
ls tests/e2e/                # paste folder structure
```

### Phase 4: Hand-off (router)

Report project, stack, domain, tracker, mode and sandbox, then next steps: `cook spec [feature]` (or `--stop --estimate` for a proposal), or `cook implement [feature]` if a spec exists.

---

## Mode B — `--quick "<stack>"` (replaces /setup-project)

ตัวอย่าง: `cook init --quick "FastAPI + Postgres + Redis"`

### 0. Prerequisite (`operate` (deploy mode))
- ยืนยันว่า CLI ที่ stack และ tracker ต้องใช้ (เช่น `bd`, `npx`, `uv`) พร้อมใช้; ติดตั้งเฉพาะเมื่อได้รับอนุญาต

### 1. Mini-clarify (`operate` (deploy mode) prepares; router asks — up to 2 unresolved questions)

`operate` (deploy mode) returns missing decisions to the router. Reuse confirmed answers; only the router
asks the user, using the host's available question channel.
- Deploy target (VPS / ECS / K8s / Cloud Run)
- CI (GitHub Actions / GitLab / CircleCI)

### 2. Project Structure

> 🔴 brownfield (Phase 0) → ADOPT mode: ไฟล์ที่มีอยู่ห้ามทับ; เขียนเฉพาะที่ขาด + contract marker

- Folder convention ตาม stack
- Dep file (pyproject.toml/package.json/go.mod/build.gradle.kts)
- `.gitignore` + `.editorconfig` + `.dockerignore`
- Makefile (`make dev/test/build/lint`)
- Pre-commit hooks
- **Tracker** — the project's confirmed tracker (harness contract); Markdown fallback under `outputs/`
- `README.md` quickstart + `CLAUDE.md` (agent onboarding)

### 3. Dockerize
- Dockerfile multi-stage, non-root, distroless/alpine, pinned base
- docker-compose.yml — app + DB + cache + dev tool + healthcheck
- `.env.example` + local/prod profile

### 4. CI/CD
- Lint + type-check + test + build
- SAST (Semgrep) + SCA (Trivy/Grype)
- Image scan + push registry
- Deploy staging → E2E → prod (approval)

### 5. Observability
- Structured log config
- `/health` + `/ready` + `/metrics` (Prometheus)
- OpenTelemetry skeleton
- Log aggregation ready

### 6. Reverse Proxy (ถ้าต้อง)
Default: **Caddy** (auto HTTPS, simple)
- Container stack → Traefik
- Microservices ≥ 10 → Envoy
- High-throughput L4/L7 → HAProxy

### 7. Documentation
- README (quickstart, arch, env vars)
- CONTRIBUTING (branch, commit, PR)
- docs/DEPLOY.md (runbook + rollback)

---

## ⚠️ Rules (ทุก mode)

1. **Interactive mode** — บังคับ option-style ทุกคำถาม (ใช้ `AskUserQuestion`)
2. **Quick mode** — ≤ 2 clarifying questions; ที่เหลือใช้ default
3. **Docker-first** — ทุก service runnable via Docker
4. **Reproducible** — `git clone && make dev` พอ
5. **No secret in repo** → `.env` + `.env.example`
6. **Pin versions** → ไม่ใช้ `latest`
7. **Security baseline** → non-root, image scan
8. **Observability from day 1** → log/metric/trace
9. บังคับ verify (anti-puppet) — paste output จริง
10. Save confirmed defaults in the existing record home; `.shode-house/config.yaml` is only for an explicitly adopted script runtime.
11. **Harness contract** — establish coordination using the host tools and confirmed checkpoint described in `skills/discipline/shode-house-workflow/harness.md`. Do not require marker/config files, hooks or a generated runner merely to satisfy the plugin. `operate` (deploy mode) generates a project runner only for an authorized concrete runtime need; preserve brownfield structure and existing guidance.

## Skill composition

- After `cook init` → `cook spec` (start first feature design) หรือ skill `shode-house:automate-test` (test pyramid setup)
- After `cook init` setup project → invoke `shode-house:automate-test` skill ทันทีเพื่อ wire CI gate ตั้งแต่ day 1
- `--quick` mode แทน `/setup-project` เดิม (ไม่มี alias เหลือ)
