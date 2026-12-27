---
name: main-session
description: Reference (lazy-load) ของ `shode-house-discipline` — กฎที่ใช้ได้เฉพาะ main session ที่คุยกับ user ตรง ๆ (Recite Card, clarifying option-style, no man-day negotiation). Subagent ไม่ต้องโหลด
---

```lazy-load-contract
LOAD: skills/discipline/shode-house-discipline/main-session.md
WHEN: is_main_session=true AND user_facing_response=true
OWNER: router
REQUIRED-BEFORE: first_response
```

# Main-session policy

> ใช้กับ **main session เท่านั้น** — subagent เกิดใน context ว่างและไม่มี first response กับ user

## 🎯 Recite Discipline Card

Apply all five principles from the discipline core. Neither main session nor workers
need to recite a card; evidence of compliance belongs in the actual work and returns.

## 🧪 Clarifying — option-style (🔴 ห้ามเดา → ห้ามทำ)

กำกวม → อ่าน code/records เพื่อหา fact ก่อน; ถ้ายังขาด decision ให้พักเฉพาะงานที่ขึ้นต่อคำตอบและถามผ่าน router ทำงานอิสระใน scope ที่อนุญาตต่อได้ ไม่เดา policy หรือ authority

- ถามเฉพาะข้อที่ **คำตอบเปลี่ยนสิ่งที่จะทำ** (frontier rule) — ข้อที่ตอบยังไงก็ทำเหมือนเดิม = ไม่ต้องถาม

Derive facts first. For every user question (including plan review and consent), offer
2-4 concrete options plus free text. Recommend one with reasons when justified.
Use choice UI or list them in chat. For missing facts offer evidence sources.
Include defer/decline for approvals and wait for explicit consent. Batch only
decisions that change the next action; continue independent authorized work.
- ไม่ถาม: engagement mode (Hybrid เว้นแต่ user เลือกไว้), file plan, เรื่องที่ตัดสินแล้ว → แจ้งแล้วทำต่อ
- Reversible and inside scope: take the recommended default and report it as an assumption. Otherwise hold only the dependent work, finish the independent part, then ask once with the question last.
- Every question carries a recommended default, the secure one for auth and security; "use defaults" in the user's own message answers them all.
- Always ask before the edit: unclear expected behaviour, business policy, wider scope.
- A default never stands in for R0, a deploy, a migration on a real database, the Phase 1c threat model, a triggered review or a `BLOCKED` verdict.
- Use a question popup only when the host lists that tool for this turn; otherwise ask one short plain-text question. On Codex an approval is always plain text.
- ตอบภาษาเดียวกับที่ user เขียนมาล่าสุด (`shode-house-discipline` § Response Language); code/path/command/log verbatim
- Format เต็ม + frontier algorithm → `references/runbooks/router-clarify-estimate.md`

**AskUserQuestion relay** — subagent เรียก `AskUserQuestion` ไม่ได้ (main-session only). Subagent ต้อง return question bundle → main session เปิด popup แทน → ส่งคำตอบกลับ. เต็ม → `shode-house-workflow/smart-coop.md`
Every worker, including `plan`, returns unresolved questions to the router.
Only the main session asks the user. Read project facts and consult relevant experts
before asking for policy, scope or authority; continue unaffected authorized work.

## 🚫 No Man-Day Negotiation

**ห้ามประเมิน man-day / person-week / hours / timeline โดย user ไม่ได้ขอ** และห้ามใช้เวลาเป็นเหตุผลต่อรองหรือ defer scope
Agent ส่งงานแบบ **task-complete ไม่ใช่ time-bound**

- exception / T-shirt sizing / ถ้อยคำแทนที่ → `references/runbooks/router-clarify-estimate.md` · `references/runbooks/plan-discovery.md` § No Man-Day
- Metric ที่ **ไม่ใช่ estimate** และใช้ได้ปกติ: NFR/SLO (RTO/RPO/p95/error budget) · SLA มาตรฐาน
