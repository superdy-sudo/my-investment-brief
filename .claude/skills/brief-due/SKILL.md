---
name: brief-due
description: รัน /brief เต็มรูปแบบให้ Watchlist Due + New Candidates จาก Market Scan ของวันนั้นทันที (ต่อยอดจาก daily-brief)
---

# /brief-due [N] — Brief ตัว Due + Market Scan ของวันนี้เลย

คำสั่งนี้ทำสิ่งที่ `/daily-brief` แค่ "แนะนำให้รัน `/brief TICKER`" — แต่ลงมือ brief ให้เลย

## Input
```
/brief-due          ← ค่าเริ่มต้น: สูงสุด 5 ตัวรวม (Due ก่อน แล้วเติมด้วย New Candidates)
/brief-due 8        ← ตั้งเพดานเอง (สูงสุด 10 — เกินนี้ token/เวลาบาน)
/brief-due due      ← เฉพาะ Watchlist Due
/brief-due scan     ← เฉพาะ New Candidates จาก Market Scan
/brief-due 13f      ← เฉพาะ 13F Candidates (scan_13f.py — กองทุนคุณภาพถือ/เพิ่งซื้อ)
```

## ขั้นตอน

### 1. หาตัวที่ต้อง brief (ใช้กฎเดียวกับ daily-brief — อย่าคิดเกณฑ์ใหม่)
1. อ่าน `portfolio.md` ด้วย grep/awk (ไฟล์ใหญ่ ห้าม Read ทั้งไฟล์) — ตาราง Watchlist คอลัมน์ `Next Review`
2. ดึงราคา Watchlist + Holdings ด้วย `python .claude/skills/daily-brief/price_check.py ...` (ห้ามใช้ WebSearch/WebFetch ดึงราคา) ถ้าวันนี้ daily-brief รันไปแล้ว ใช้ snapshot ใน portfolio.md ได้ แต่ต้องบอกว่าเป็นราคา ณ เวลาไหน
3. **Watchlist Due** = ตามกฎ "Watchlist Next Review Check" ใน daily-brief SKILL (`earnings`/`stale` ≤ วันนี้, `event:` ที่เข้าเงื่อนไข, `⚠️ ยังไม่ผ่าน /brief`, `price:` ที่ราคาจริงเข้าเงื่อนไข) — ตัดตัวที่เพิ่ง brief วันนี้แล้วออก
4. **Market Scan** = รัน Finviz 10 หน้า (คำสั่ง curl เดียวกับ daily-brief → `scan.txt`) แล้วรัน `python .claude/skills/daily-brief/scan_filter.py < scan.txt`
   - เอาเฉพาะ `NEVER-SEEN`, `MENTIONED-NO-BRIEF` และ `UNCLEAR` (หลังเปิดอ่านเอง) เรียงตาม market cap เดิม
   - **13F Candidates (2026-12-18):** ถ้า input มี `13f` (หรือ `all`) ให้รัน `python .claude/skills/daily-brief/scan_13f.py --classify` และเอา `NEVER-SEEN`/`MENTIONED-NO-BRIEF` เป็นแหล่ง candidate เพิ่ม (กฎเดียวกับ daily-brief SKILL หัวข้อ 🏦 13F Quality-Fund Scan)
   - `AVOID-NEEDS-READ` ต้องเข้าเงื่อนไข Avoid Recheck ครบ 3 ข้อใน daily-brief ถึงจะนับ (ต้องเปิดอ่านไฟล์ brief เดิมเอง ห้ามเดา)
   - ตัวที่ market cap < $2B หรือเป็น IPO ที่ยังไม่มีงบ ≥1 ไตรมาส → ข้าม บอกเหตุผล
5. **จัดลำดับ:** Due ก่อน (earnings ใหม่ออก > stale > event) → ตามด้วย New Candidates → ตัดที่เพดาน N
   - ถ้ามีตัวเกินเพดาน ให้แสดงรายชื่อที่ "ไม่ได้ brief" พร้อมเหตุผลท้ายผลลัพธ์ ห้ามเงียบ
6. แสดงรายชื่อที่จะ brief ให้ผู้ใช้เห็นก่อนเริ่ม 1 บรรทัด (ไม่ต้องรอยืนยัน เว้นแต่เกิน 5 ตัว → ถามก่อน เพราะ cost สูง)

### 2. Brief จริง
- เรียก skill `brief` แบบ **Multi-Ticker Mode** (agent แยกต่อ ticker แบบ parallel) ตามที่ `.claude/skills/brief/SKILL.md` กำหนดทุกประการ: 4 Layer, Bull/Bear, Second Opinion, source hierarchy `[หลัก]/[รอง]/[อนุมาน]`, ห้ามแต่งตัวเลข
- ตัวที่เป็น Due หลังงบออก → ให้ agent ดึงผลงบจริงจาก 8-K/IR ก่อน (ไม่ใช่ข่าวสรุป)
- บันทึก `briefs/[TICKER]-[DATE].md` ทุกตัวตามปกติของ /brief
- ตัวที่ผล **Avoid** → ไม่ต้องเข้า Watchlist (ตามกฎเดิมของ /brief)

### 3. อัปเดตไฟล์ (บังคับ — อย่าแค่แสดงใน chat)
- `portfolio.md`: ตาราง Watchlist (เพิ่มตัวใหม่ที่ไม่ใช่ Avoid / อัปเดตแถวเดิม) + **Next Review** ตามกฎใน daily-brief (`earnings` ถ้ารู้วัน > `stale [วันนี้+4 สัปดาห์]` > `event:`) + โน้ต 🗒️ 1 บรรทัดสรุปรอบนี้
- Log Rotation ตามกฎใน daily-brief SKILL ถ้าโน้ตเก่าเกิน
- `knowledge/` + `INDEX.md`: เรียก `indy` เฉพาะตัวที่ thesis เปลี่ยน
- **ไม่แตะ showcase/*.html** (ผู้ใช้สั่งหยุดอัปเดต showcase ไว้ จนกว่าจะสั่งใหม่)
- ถ้าผลทำให้ Top Pick เปลี่ยน → แจ้งในสรุป และให้รัน `/daily-brief` เพื่อ sync

### 4. สรุปใน Chat (สั้น)
```
🔎 Brief-Due [วันที่] — brief ไปแล้ว N ตัว

| Ticker | ที่มา (Due/Scan) | ราคา | Action | เหตุผล 1 บรรทัด | Next Review |

🏆 ผลกระทบ Top Pick/Watchlist: [เปลี่ยน/ไม่เปลี่ยน]
⏭️ ไม่ได้ brief (เกินเพดาน/ข้ามเพราะ...): [รายชื่อ + เหตุผล]
❓ ผิดได้ถ้า: [ต่อตัวที่ Action = Buy/Starter]
```
ห้ามทำนายราคา ห้ามสั่ง buy/sell — แสดง Action ตาม Layer 4 ของ /brief เท่านั้น

### 5. Commit + Push (ผู้ใช้อนุญาตไว้ใน CLAUDE.md)
stage เฉพาะ `portfolio.md briefs/ knowledge/ archive/` แล้ว commit + push — **ห้าม** stage `.env`, `.claude/settings.local.json`, `scan.txt`

## กฎ
- ใช้เกณฑ์ Due / Market Scan / Avoid Recheck จาก daily-brief SKILL เป็นแหล่งเดียว — ถ้าแก้เกณฑ์ ให้แก้ที่นั่น
- ไม่ใช่การแทน `/daily-brief` — ไม่ทำ Holdings 4 คำถาม, Top-up, Prediction (ถ้าต้องการให้รัน `/daily-brief`)
- ทุก fact ต้องมี source + วันที่ + ป้ายระดับแหล่ง
