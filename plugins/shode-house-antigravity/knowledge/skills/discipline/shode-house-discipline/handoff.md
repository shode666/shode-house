---
name: handoff
description: Reference (lazy-load) ของ `shode-house-discipline` — handoff schema เต็ม + ตัวอย่าง delegation message ที่ถูก/ผิด. โหลดก่อน delegate ครั้งแรกใน session หรือเมื่อ consumer แจ้งว่า context ไม่พอ
---

```lazy-load-contract
LOAD: skills/discipline/shode-house-discipline/handoff.md
WHEN: delegation_first_in_session=true OR consumer_reported_missing_context=true
OWNER: router
REQUIRED-BEFORE: delegate_task
```

# Handoff schema (เต็ม)

sub-agent เกิดใน **context ว่าง** — เห็นแค่ agent body + delegation message + target `CLAUDE.md`
ส่ง path/revision เป็นหลัก; ถ้า consumer ไม่มี shared filesystem ส่งเฉพาะ excerpt ที่จำเป็นพร้อม source/revision ตาม harness และเปิดเผยข้อจำกัด

**Contents**

- [Schema](#schema)
- [Cook revision and acceptance binding](#cook-revision-and-acceptance-binding)
- [✅ ตัวอย่างที่ถูก](#-ตัวอย่างที่ถูก)
- [❌ ตัวอย่างที่ผิด](#-ตัวอย่างที่ผิด)
- [🤝 Handoff Broadcast Protocol (caveman 1-line)](#-handoff-broadcast-protocol-caveman-1-line)

## Schema

```
task    : <canonical task ID>
record_ref: <confirmed project record URL/path when tracked>
phase   : <phase name>
iter    : <iteration for this task>
paths   : <one or more accessible artifact paths>
outcome : <งานที่อนุญาต + scope/non-goals + write ownership>
gate    : <verdict ที่ต้องได้กลับ | gate ที่ต้องผ่าน>
```

## Cook revision and acceptance binding

Keep the existing first line for host hooks and inventory. Immediately follow it
with the assignment fields below. The task, phase and iteration must agree with
the first line.

```text
router: shode-house@<version> task:<id> phase:<phase> iter:<n>
record_ref: <confirmed record URL/path when tracked>
scope: <scope-contract path and immutable revision, or authorized read-only bounds>
artifact: <accessible path and Git commit or SHA-256 of the selected bytes>
acceptance: <canonical source/path, immutable revision, AC IDs>
```

Match ID and `record_ref` in assignment, return and checkpoint. Resume the same
record. Hash mutable acceptance snapshots and verify freshness separately.

Pass worker-only manuals by path. Use completion events or a bounded blocking wait,
no status polling. A timeout leaves required verdicts `BLOCKED` until verified.
Continue independent work. Request one terminal return with evidence, no duplicate
send. Preserve immediate scope, blocker, risk, dissent and approval notices.

Give each artifact its own path/revision. Resolve the original criteria by ID
and read them at the pinned revision before work. For pending workspace changes,
bind the exact diff and applicable untracked files with content hashes. A mutable
label, branch or timestamp alone cannot pin acceptance. If required IDs, their
source or the revision cannot be resolved, return `BLOCKED` with the missing part.
An explanation or other non-acceptance assignment may mark acceptance inapplicable
and say why. A spec review with no acceptance source returns `BLOCKED: no-spec`.

Return the same task, scope, artifact paths/revisions, AC IDs and acceptance
revision with the verdict and evidence. The router checks them against the
assignment and current checkpoint. If either revision changes, invalidate affected
evidence and ask the appropriate fresh axis to recheck it. Keep unaffected evidence
only when its dependencies still match. A worker cannot approve its own work.

Check the returned artifact, command, result and scope together. Reuse observed
test evidence for the same diff, acceptance and environment. Rerun the affected
checks if evidence is missing, conflicts or any dependency changes. Independent
reviewers still open their required original sources at the pinned revision.

## ✅ ตัวอย่างที่ถูก

```
router: shode-house@<version> task:APP-42 phase:phase-3b iter:1
record_ref: https://tracker.example/issues/APP-42
scope: standards only, read-only, no writes
artifact: src/pay.py @ <commit>
acceptance: specs/pay.md @ <SHA-256> AC-1
gate: seven dimensions, test gaps, severity, verdict and evidence paths
```

## ❌ ตัวอย่างที่ผิด

- ส่งสรุป spec ที่ตรวจต้นฉบับไม่ได้โดยไม่แจ้งข้อจำกัด → consumer ตัดสินจากข้อมูลที่ lossy; ใช้ artifact ที่เข้าถึงได้หรือ provenance-marked excerpt
- ไม่มี canonical task/context ที่ต้องใช้ → ส่งกลับ router ให้เติม ไม่สร้าง Beads แทน tracker เดิม
- `paths` ชี้ไฟล์ที่ยังไม่ได้เขียน → producer ต้องเขียน artifact **ก่อน** hand-off เสมอ
- return dump transcript ทั้งหมด → return = verdict + artifact path + open questions เท่านั้น

## 🤝 Handoff Broadcast Protocol (caveman 1-line)

Broadcast only a meaningful ownership transition (`▸` handoff) · blocked state · completion; routine state changes stay in the checkpoint, not in chat. This limits status broadcasts only — it never suppresses a security finding, dissent, R0 risk statement, approval request or gate verdict.

### Arrow convention

ใช้ 2 arrows คนละความหมาย (accept divergence — semantic distinction):

| Arrow | ความหมาย | When |
|-------|---------|------|
| `▸` | **Handoff broadcast** (formal, between agents/teams in workflow) | Phase transition, agent-to-agent handoff, multi-sig gate |
| `→` | **General flow / sequence / implication** (informal) | Process steps, code flow, "X causes Y", documentation flow |

ตัวอย่าง:
- `plan` (requirements mode) ▸ `build` : impl bd-42` — handoff (use ▸)
- `Phase 1a → 1b` — general phase sequence (use →)
- `low contrast → fail WCAG` — implication (use →)

> ห้ามใช้ `▸` ใน documentation flow / code-flow / general explanation. ห้ามใช้ `→` ใน formal handoff (M3 protocol บังคับ `▸`)

### Format มาตรฐาน

`[<from>] ▸ [<to>] : <state> (<canonical task ID>)`
Example: `[build] ▸ [verify] : test (APP-42)`

### กติกา 4 ข้อ
1. **1 บรรทัด** สำหรับ summary; รายละเอียดที่ confirmed evidence home ของ project รวม Markdown โดย link กับ canonical task ID
2. Canonical task ID is required for inner-loop handoffs; a Beads ID is only one example.
3. **Arrow** = `▸` (ใช้ consistent ทั้ง project)
4. **State explicit** สั้น: `impl / CR / test / sec / fix / retest / clean / deploy / ✓`
