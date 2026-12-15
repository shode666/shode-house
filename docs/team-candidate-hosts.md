# เมทริกซ์แพ็กเกจและหลักฐานรายโฮสต์

## รูปแบบการแจกจ่าย

| รูปแบบ | ทางเข้าที่แพ็กเกจจัดให้ | บทบาทและไฟล์งาน |
|---|---|---|
| Source ที่ root ของ repository | [Claude manifest](../.claude-plugin/plugin.json) ระบุห้า bucket รวม 20 skills ทางเข้าทีมคือ `cook` | สัญญาต้นฉบับ 6 บทบาทใต้ [agents](../agents/) กับ workflow ใต้ [references](../references/workflows/) รวมทั้ง router style, Claude Code hooks และ MCP config สำหรับ source checkout |
| Marketplace หลัก `plugins/shode-house` | [Claude manifest](../plugins/shode-house/.claude-plugin/plugin.json) และ [Codex manifest](../plugins/shode-house/.codex-plugin/plugin.json) ลงทะเบียน `cook` เป็น skill เดียว ส่วน Cursor ใช้ [manifest ของตัวเอง](../plugins/shode-house/.cursor-plugin/plugin.json) | `agents/` และ `skills/cook/` สร้างจาก source พร้อมลิงก์และคำแนะนำที่อ้างไปยัง `knowledge/` ทั้ง 20 ต้นฉบับอยู่ใน `knowledge/skills/` และอีก 19 skills ใช้เป็นไฟล์อ่านตามงาน |
| แพ็กเกจ Antigravity `plugins/shode-house-antigravity` | [Portable manifest แยก](../plugins/shode-house-antigravity/plugin.json) และ `skills/cook/` เพียงรายการเดียว | มีไฟล์สัญญา 6 บทบาทกับ `knowledge/` รูปแบบเดียวกับ marketplace หลัก โดยแพ็กเกจนี้ตัด Codex/Cursor manifests และ lifecycle hook bundles ออก |
| Standalone `.plugin` | `make pack` สร้างจาก root ตาม [allowlist](../.pack-allowlist) เก็บรูปแบบ Claude และครบ 20 skills | สัญญา 6 บทบาท, workflow, router style และ Claude Code hooks ใช้ตำแหน่งเดียวกับ source |

[ตัวสร้าง marketplace trees](../scripts/pack-team.py) กับ [ขั้นตอนสร้าง standalone](../Makefile) เป็นคนละเส้นทาง
สำหรับรายการไฟล์ของแต่ละ tree ดู [main HOST-NOTES](../plugins/shode-house/HOST-NOTES.md) และ
[Antigravity HOST-NOTES](../plugins/shode-house-antigravity/HOST-NOTES.md)

## การทำงานของ `cook` รายโฮสต์

| โฮสต์และช่องทาง | การมอบหมายงาน | ขอบเขต hook และการบังคับใช้ |
|---|---|---|
| Claude Code · marketplace หลัก | `/shode-house:cook` ใช้ router style และ native agents ที่ลงทะเบียน `model:` กับ `tools:` เป็นการตั้งค่าของ native agent ส่วน prerequisite ใน `skills:` มีคำแนะนำใน generated role ให้อ่านไฟล์จาก `knowledge/` | [Claude hooks](../plugins/shode-house/hooks/hooks.json) มี state/scope guard สำหรับ Write/Edit/NotebookEdit, scope guard สำหรับ Bash, collision scan และ Stop/SubagentStop ตามเงื่อนไขของ [guard](security-notes.md) |
| Codex · marketplace หลัก | เลือก skill `cook` ใช้ worker แยกเมื่อยืนยัน capability ได้ โดยให้ worker อ่านสัญญาใน `knowledge/agents/` และ prerequisite ใน `knowledge/skills/` ค่า model, tool และ scope ต่อบทบาทเป็น `ADVISORY-ONLY` | [Codex hook bundle](../plugins/shode-house/codex-hooks/hooks.json) มี lifecycle hooks กับ matcher `apply_patch`, `Edit`, `Write` การทำงานต้องอาศัย trust และ Python 3 การคุม shell อาศัย sandbox และ approval ของโฮสต์ |
| Cursor · marketplace หลัก | มีไฟล์ `cook` และสัญญาบทบาทใน tree ส่วนการมอบหมาย worker ยังไม่มีหลักฐานยืนยัน | Manifest ชี้ไปที่ [Cursor hook config ว่าง](../plugins/shode-house/cursor-hooks/hooks.json) ผลบน Cursor จริงยังรอตรวจ |
| Antigravity · แพ็กเกจแยก | มีไฟล์ `cook` และสัญญาบทบาท ส่วนการมอบหมาย worker ยังไม่มีหลักฐานยืนยัน | ใช้ sandbox และ approval ของโฮสต์ |
| Cowork · standalone หรือ GitHub marketplace | แยกทดสอบการรับ standalone, การติดตั้ง marketplace และการเรียก `cook` | การที่ validator รับไฟล์ยืนยันได้เฉพาะการรับแพ็กเกจ |

`cook` เปิด [สัญญา workflow ร่วม](../references/workflows/cook-contract.md) ในทุกโฮสต์ ส่วน router style ใช้เลือกตัว dispatch
[สัญญาความสามารถของโฮสต์](../references/workflows/cook-capabilities.md) ระบุหลักฐานของ delegation, tool scope, write hook, shell guard และ model override ที่ต้องตรวจก่อนมอบหมาย
เมื่อยืนยัน worker แยกจริงไม่ได้ ให้รายงาน `BLOCKED` สำหรับการรับรองอิสระที่จำเป็น ผลตรวจของผู้ผลิตนับเป็นหลักฐานประกอบเท่านั้น

## สถานะหลักฐานจริง

| โฮสต์ | หลักฐานก่อน 4.4 | สิ่งที่ยังต้องยืนยันสำหรับ candidate 4.4 |
|---|---|---|
| Claude Code 2.1.269 | local marketplace smoke เรียกทางเข้าในโจทย์ E03 และถามให้ชัดก่อนแก้ไฟล์ มีหลักฐาน native entry และ resume จาก candidate ก่อนหน้า | ติดตั้งและอัปเดตผ่าน GitHub marketplace แล้วตรวจ workflow, worker, independent review และข้อจำกัดของ hook บน revision ที่ตรึง |
| Codex 0.155.1 | E03 ใน local marketplace เคยเรียก `cook` ได้ การทดลองในโปรไฟล์แยกพบว่า portable manifest เห็น 0 hooks ส่วนเส้นทาง `.codex-plugin` เห็น 3 hooks ในสถานะ `untrusted` | ติดตั้งและอัปเดตผ่าน GitHub marketplace แล้วตรวจ manifest, workflow, worker, independent review, ผล hook หลัง trust และ workspace diff เทียบ scope บน revision ที่ตรึง |
| Cowork | รับ standalone จาก CI และแสดงเวอร์ชัน 4.3.1 | ยืนยันแพ็กเกจ 4.4 แยกตามเส้นทางที่ทดสอบ ทั้งการติดตั้งและการเรียก `cook` |
| Cursor / Antigravity | ตรวจรูปแบบแพ็กเกจได้จาก source | ยืนยัน discovery และความสามารถแยก worker บนแต่ละโฮสต์จริง |

หลักฐานเดิมอธิบายรุ่นและช่องทางที่ทดสอบไว้เท่านั้น รายละเอียดอยู่ใน [หลักฐานรายรุ่น](../README.md),
[Protocol V2](../eval/protocol-v2/README.md) และ [checkpoint การรับรอง 4.3.0](../eval/protocol-v2/release-qualification.md)
สถานะของ 4.4 คือรอ candidate SHA ที่ตรึงและหลักฐานการรับรองรายโฮสต์
