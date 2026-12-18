---
name: daily-brief
description: อัปเดตพอร์ต + Top Pick + Watchlist ประจำวัน
---

# Daily Brief — Minimal System

## หลักการ
> "ข่าวที่ไม่เปลี่ยน Thesis ไม่ต้องใส่"

เป้าหมายคือ **ช่วยตัดสินใจ** ไม่ใช่รวบรวมข่าว

---

## Pre-flight (ทำก่อนเสมอ — < 30 วินาที)

```
☐ อ่าน portfolio.md — ห้ามใช้ memory
☐ อ่าน knowledge/INDEX.md (สรุป 1 บรรทัด/ticker) — เปิด knowledge/[TICKER].md เต็มเฉพาะตัวที่จำเป็น (ราคาเปลี่ยนแรง/มี earnings ใกล้/user ถามเจาะจง) ประหยัด token
☐ เช็ควันที่ — weekend แจ้ง "ตลาดปิด ราคา T-1"
☐ เช็ค .env มี OPENAI_API_KEY ไหม
```

## ⚠️ กฎราคาหุ้น — curl (Bash) เท่านั้น ห้าม WebFetch tool

**ห้ามใช้ WebSearch สำหรับราคา** — AI summary ของ WebSearch มักคืนราคาเก่าหรือผิดพลาด

**ห้ามใช้ WebFetch tool ดึงราคาจาก Yahoo Finance** — พบว่า WebFetch tool (ที่ผ่าน AI summarization) โดน Yahoo block/fail บ่อยมาก (2026-07-13/14) แต่ยิง `curl` ตรงจาก Bash กลับใช้ได้ปกติ 100% — สาเหตุคือ WebFetch tool proxy โดน rate-limit/block ไม่ใช่ API ตายจริง

ใช้ **Bash curl** ตรง Yahoo Finance API (ต้องใส่ User-Agent ไม่งั้นบาง endpoint อาจ reject):
```bash
curl -s -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64)" "https://query1.finance.yahoo.com/v8/finance/chart/[TICKER]?interval=1d&range=1d"
```
Parse ค่า `meta.regularMarketPrice` จาก JSON output = ราคา real-time — fetch หลาย ticker พร้อมกันได้ด้วย loop เดียว:
```bash
for t in GWRE PLTR AVGO V SPGI; do
  echo "=== $t ==="
  curl -s -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64)" "https://query1.finance.yahoo.com/v8/finance/chart/$t?interval=1d&range=1d" | grep -o '"regularMarketPrice":[0-9.]*'
done
```

**⚠️ ห้ามใช้วันที่จาก JSON/timestamp มาแปลงเอง** — Unix timestamp แปลงผิดบ่อย (เจอเคสจริง: ราคาถูกต้อง แต่บอกวันที่เป็น "May 2024" ทั้งที่จริงคือ Jul 2026)
→ **ใช้วันที่ปัจจุบันของระบบเสมอ** (วันที่รัน brief) ไม่ใช่วันที่จาก JSON/timestamp — ราคาที่ได้คือราคา ณ ตอนรันอยู่แล้ว ไม่ต้องพึ่งวันที่จาก API

**✅ ตรวจวันของราคา + cross-check 2 endpoint (2026-10-31) — ใช้สคริปต์นี้แทน loop ข้างบนเป็นค่าเริ่มต้น:**
```bash
python .claude/skills/daily-brief/price_check.py GWRE PLTR AVGO IOT %5EGSPC %5EIXIC %5EVIX %5ETNX [Watchlist ticker ทั้งหมด]
```
ผลลัพธ์ต่อ ticker: `price | prev_close | pct | status` — สคริปต์ดึงทั้ง `query1` และ `query2`, เทียบวันของแท่งราคา (เวลา ET) กับวันซื้อขายล่าสุดที่คำนวณจากนาฬิการะบบ (เสาร์-อาทิตย์/ก่อนตลาดเปิด → ใช้ศุกร์/วันทำการก่อนหน้า)
- `OK` → ใช้ได้
- `CHECK-DATE` → วันของแท่งราคาไม่ตรง (วันหยุดตลาด หรือข้อมูลค้าง) **ห้ามใช้เลขนั้นจนกว่าจะตรวจมือ** แล้วระบุใน brief ว่า "ราคาอาจไม่ใช่ปิดล่าสุด"
- `CHECK-XSRC` → query1/query2 ต่างกัน >0.5% **ห้ามใช้เลขจนกว่าจะยืนยัน**
- `FAIL` → ดึงไม่ได้ ใช้ fallback ด้านล่าง
- กฎ "ห้ามคัดลอกวันที่จาก API ไปเขียนใน brief" ยังอยู่เหมือนเดิม — สคริปต์ใช้วันที่แค่ตรวจความสอดคล้อง ผลที่เขียนใน brief ยังใช้วันที่ระบบ
- ticker ที่ขึ้นต้นด้วย `^` ต้อง encode เป็น `%5E` (เช่น `%5EGSPC`)

**Fallback ถ้า curl โดน block ด้วย** (rare): ลอง `query2.finance.yahoo.com` แทน `query1` ก่อน ถ้ายัง fail ทั้งคู่ค่อย fallback ไป WebSearch ตามกฎเดิม (ราคาอาจ lag)

WebSearch ใช้ได้เฉพาะ: ค้นข่าว/catalyst เท่านั้น ห้ามใช้ดึงราคา

## 🔎 ลำดับแหล่งข้อมูล (Source Hierarchy, 2026-10-31) — fact ทุกข้อต้องติดป้ายระดับแหล่ง

WebSearch ในระบบนี้มักคืนผลของวัน/ปีอื่นปนมา (เจอเคสจริง 2026-10-31: ค้นข่าว 30 ต.ค. ได้แต่ผลเดือนอื่น) → **WebSearch ใช้ชี้ทางไปหาแหล่งหลักเท่านั้น ห้ามใช้เป็นแหล่งยืนยัน fact เอง**

| ข้อมูล | แหล่งหลัก (ต้องใช้) | แหล่งรอง (ใช้ได้แค่เป็นสัญญาณ ต้องติดป้าย) |
|---|---|---|
| วัน earnings | IR ของบริษัท / press release บริษัท | Webull, เว็บข่าว, ปฏิทิน earnings |
| Insider buying/selling | SEC EDGAR Form 4 (`sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=[TICKER]&type=4`) | Quiver Quant, เว็บสรุป insider |
| ตัวเลขงบ/guidance | 10-K/10-Q/earnings release (keen/North) | สรุปข่าว, AI summary |
| สาเหตุราคาขยับ | ข่าวจาก ≥2 แหล่งอิสระที่ตรง**วัน**เดียวกัน | แหล่งเดียว หรือบทความไม่ระบุวัน |

**ป้ายที่ต้องแปะท้าย fact สำคัญใน brief** (ใช้ในหัวข้อ Fact Check และบรรทัดที่อ้างวัน earnings/insider/สาเหตุราคา):
- `[หลัก]` = ยืนยันจากแหล่งหลักในตารางแล้ว
- `[รอง]` = มาจากแหล่งรองเท่านั้น ยังไม่ยืนยันกับแหล่งหลัก
- `[อนุมาน]` = ไม่มีแหล่งโดยตรง เป็นการสรุปเองจากบริบท (เช่น "ร่วงตามตลาดรวม")

กฎ: ถ้าหาแหล่งหลักไม่เจอ ให้เขียน `[รอง]`/`[อนุมาน]` ตรงๆ หรือ "ไม่ทราบ" — ห้ามเขียนเหมือนยืนยันแล้ว | สาเหตุราคาขยับที่ไม่มี ≥2 แหล่งตรงวัน → เขียน "ไม่พบสาเหตุเฉพาะตัวที่ยืนยันได้" ห้ามเดา | Insider buying ที่จะนำไปเป็น Pre-Consensus candidate ต้องเทียบ Form 4 ก่อน ถ้าเทียบไม่ได้ให้ติดป้าย `[รอง]` และห้ามจัดเป็น candidate

---

## Mode Detection

| Argument | Mode |
|----------|------|
| (ไม่มี) | Full Brief |
| `close` | Close Brief — สรุปปลายวัน |
| `topup [จำนวน]` | Top-up — แนะนำซื้อตัวไหน (breakdown เต็ม) — **หมายเหตุ (2026-08-21): Full Brief รัน check นี้อัตโนมัติแล้วด้วย Cash Reserve เต็มก้อนทุกครั้ง (ดูข้อ 3d) โหมดนี้ยังมีไว้ใช้เวลาอยากดู breakdown เต็มหรือจะทดลองจำนวนอื่น** |
| `TICKER,...` | Spot Brief — วิเคราะห์ตัวที่ระบุ |

---

## Full Brief

### 1. ดึงข้อมูล (ทำพร้อมกัน)

**Holdings — fetch ราคาเฉพาะตัวที่เข้าเงื่อนไข:**
- มี earnings วันนี้ → WebSearch ข่าวเต็ม
- ราคาเปลี่ยน >3% → WebSearch หาสาเหตุ (ถ้าข่าวทั่วไปไม่ชัดเจน ลองเช็คเพิ่ม `ลงทุน Diary TICKER` / `The Dam Investor TICKER` / `The Investor's Podcast TICKER` — มุมมองเสริม ไม่ใช่ fact source ต้องระบุกำกับว่าเป็นความเห็นช่อง)
- ที่เหลือ → fetch ราคาอย่างเดียว ไม่ search news

**⚠️ Dynamic TP Reset check — เฉพาะตัวที่มี earnings วันนี้ (GWRE/PLTR/AVGO เท่านั้น, ไม่ใช่ V):**
ถ้าวันนี้ตรงกับ "Re-evaluate เมื่อ" ของ ticker นั้นใน portfolio.md (earnings checkpoint) ให้เช็คตามกฎ "Dynamic TP Reset" ใน portfolio.md ก่อนตอบคำถามอื่น:
- Growth ยัง ≥30% YoY หรือ accelerating → reset TP1/TP2 ใหม่จากราคาวันนี้ (×1.5 / ×2.0) แล้วอัปเดต portfolio.md + knowledge/[TICKER].md
- Growth ชะลอแต่ยังผ่าน ≥30% → คง TP เดิม ไม่ต้องแก้ไฟล์
- ถ้า reset เกิดขึ้น → แจ้งใน output ด้วยบรรทัด "🔧 TP Reset: [TICKER] TP1/TP2 ใหม่ $X/$Y (จาก growth ยังผ่านเกณฑ์ ณ earnings วันนี้)"

**Market (WebSearch 1 ครั้ง):**
- S&P, NASDAQ, VIX, 10Y Yield

**Top Pick:**
- fetch ราคา + เช็ค entry zone เทียบ portfolio.md (เฉพาะตัวใน Watchlist ที่ผ่าน /brief แล้ว — ดู step 3)

**Watchlist Price Refresh (2026-10-31) — fetch ราคา Watchlist "ทุกตัว" ทุก Full Brief ด้วย `price_check.py` (ยิงครั้งเดียวจบ):**
- รายชื่อ ticker ดึงจากตาราง Watchlist ใน portfolio.md (อ่านด้วย grep/awk ไม่ต้อง Read ทั้งไฟล์) รวมกับ Holdings และดัชนี
- บันทึกราคาทุกตัวเป็นบรรทัด snapshot รายวันใน section Watchlist ของ portfolio.md (รูปแบบเดียวกับโน้ต 🗒️ ที่มีอยู่) พร้อม status ของสคริปต์ — ตัวที่เป็น `CHECK-*` ห้ามลงเลข ให้ระบุว่า "รอตรวจ"
- คอลัมน์ "ราคาล่าสุด" ในตาราง Watchlist เซลล์ยาวและมีข้อความผสม → **อัปเดตเฉพาะตัวที่รัน `/brief` ในรอบนั้น** ส่วนตัวอื่นให้ถือ snapshot รายวันเป็นราคาปัจจุบัน และห้ามอ้างราคาในคอลัมน์ตารางที่ไม่ได้ลงวันที่
- ตัวที่ขยับ >3% ใน snapshot → flag ใน "Watchlist Due" (ไม่ต้อง search ข่าวทุกตัว เฉพาะที่ user สนใจหรือเป็น Starter)

**Watchlist Next Review Check — เช็คทุกวันพร้อมกับ Top Pick (เทียบวันที่/เงื่อนไข ใช้ราคาจาก Watchlist Price Refresh ข้างบน):**

อ่าน column `Next Review` ของทุก Watchlist ticker ใน portfolio.md แล้ว flag ตัวที่เข้าเงื่อนไข:
- `earnings YYYY-MM-DD` → วันนี้ ≥ วันนั้น → flag
- `stale YYYY-MM-DD` → วันนี้ ≥ วันนั้น → flag
- `event: [description]` → flag เสมอ (user ต้องยืนยันเองว่า event เกิดหรือยัง)
- `price: <$XXX` หรือ `price: $XXX–$YYY` → flag เฉพา���ถ้าตลาดย่อ >3% วันนั้น (ไม���ต้อง fetch ราคา Watchlist ทุกวัน — **ยกเลิกแล้ว 2026-10-31:** ตอนนี้ fetch ทุกตัวทุกวันผ่าน Watchlist Price Refresh ข้างบน ให้ flag `price:` เมื่อราคาจริงของตัวนั้นเข้าเงื่อนไข ไม่ต้องรอตลาดรวมย่อ >3%)
- `⚠️ ย���งไม่ผ่าน /brief` → flag ทุกวัน

แสดงผลใน output (ใน "สรุป Data vs Decision" ต่อจาก Market Scan):
```
📋 Watchlist Due: TICKER (earnings/stale/event/no brief) — รัน `/brief TICKER` ถ้าสนใจ
```
ถ้าไม่มีตัวไหน due → ข้ามบรรทัดนี้ (ไม่ต้องแสดง "ไม่มี")

**หลังรัน /brief Watchlist ticker แล้ว — อัปเดต Next Review ใน portfolio.md ด้วยทันที:**
- ถ้า brief ให���่ → ตั้ง `stale [วันที่ brief + 4 สัปดาห์]` เป็น fallback
- ถ้ามี earnings ถัดไปรู้แล้ว → ใส่ `earnings YYYY-MM-DD` แทน (priority สูงกว่า stale)
- ถ้า thesis ยังรอ event → คง `event: [description]`

**Market Scan (หาหุ้นใหม่ทั้งตลาด US ตรง growth style) — รันทุกเช้าคู่กับ Top Pick:**

ใช้ Finviz screener ผ่าน Bash curl (ทดสอบแล้วว่าใช้ได้โดยไม่ต้อง login/paywall — ต้องใส่ User-Agent) — **ดึง 10 หน้า (~200 ตัว) เรียงตาม market cap มากไปน้อย** ห้ามปล่อย default sort (ตัวอักษร A-Z) เพราะจะได้ list ที่ bias ไปทางชื่อขึ้นต้นด้วย A-C ไม่สะท้อนหุ้นที่น่าสนใจจริง — **ขยายจาก 5 หน้าเดิมเป็น 10 หน้า (2026-09-08)** เพราะ pool ของหุ้นที่ผ่านเกณฑ์หมดต่อเนื่องหลายวันติดกัน (ทุก ticker ใน 5 หน้าเดิมถูก briefed ไปแล้วทั้งหมด) — ก้าวลึกลงไปหา mkt cap เล็กลงที่ยังไม่เคย briefed (⚠️ หุ้นในหน้าท้ายๆ mkt cap เล็กลง ผันผวนสูงขึ้น เป็น trade-off ที่ยอมรับได้):
```bash
for r in "" "&r=21" "&r=41" "&r=61" "&r=81" "&r=101" "&r=121" "&r=141" "&r=161" "&r=181"; do
  curl -sL -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36" "https://finviz.com/screener.ashx?v=111&f=cap_midover,fa_salesqoq_o30,geo_usa,sh_avgvol_o500,sh_price_o5&o=-marketcap${r}&ft=4"
done | grep -oE 'quote\?t=[A-Z.\-]+&amp;b=1' | sed 's/quote?t=//;s/&amp;b=1//' | awk '!seen[$0]++'
```
**ห้ามใช้ `sort -u`** — จะทำให้ list กลับไปเรียงตัวอักษรทิ้ง market cap order ที่ตั้งใจไว้ ใช้ `awk '!seen[$0]++'` แทน (dedupe แต่รักษาลำดับเดิม)
Filter ที่ใช้: `cap_midover` (mkt cap ≥$2B กันหุ้นเล็ก/ผันผวนเกิน) + `fa_salesqoq_o30` (sales growth QoQ >30% — proxy ของ growth bar ≥30% YoY ใน portfolio.md) + `geo_usa` + `sh_avgvol_o500` (สภาพคล่องพอ) + `sh_price_o5` (กัน penny stock) + `o=-marketcap` (เรียง market cap มากไปน้อย — ได้หุ้นตัวใหญ่/รู้จักก่อน) — 20 ตัว/หน้า ดึง 10 หน้า (`r=21/41/.../181` = หน้า 2-10) รวม ~200 ตัว

**⚠️ ขั้นกรอง list ต้องรัน `scan_filter.py` เสมอ (2026-10-31) — ห้ามตัดตัวที่เคยมี brief ออกจากชื่อไฟล์อย่างเดียว:**
```bash
# บันทึก ticker จาก Finviz ลงไฟล์ (คั่นด้วยช่องว่าง ตามลำดับ market cap) แล้วรันที่ root โปรเจกต์
python .claude/skills/daily-brief/scan_filter.py < scan.txt
```
สคริปต์อ่านเนื้อหา brief ล่าสุดของแต่ละ ticker (ไม่ใช่แค่ชื่อไฟล์) แล้วจัดกลุ่ม (รายละเอียดอยู่ใน docstring ของสคริปต์):
- `HOLDING/WATCHLIST`, `BRIEFED-ACTIVE`, `AVOID-TOO-RECENT` → ตัดออก
- `AVOID-NEEDS-READ` (Avoid และ ≥90 วัน) → **ต้องเปิด `briefs/[TICKER]-[DATE].md` อ่าน Layer 1 + Layer 4 เองเพื่อตัดสินเงื่อนไขข้อ 1** (สคริปต์ไม่ตัดสินแทน เพราะตรวจ ❌ อัตโนมัติจับเกินจริง)
- `UNCLEAR` → เปิดไฟล์อ่านเอง ห้ามข้าม
- `MENTIONED-NO-BRIEF` → ดูไฟล์ที่สคริปต์แสดง; ถ้าเป็นแค่โน้ต scan เก่า (ไม่มี brief) นับเป็น New Candidate ได้ แต่ถ้า mkt cap สูงมากและเพิ่งโผล่ ให้ตรวจก่อนว่าทำไมไม่เคยขึ้น
- `NEVER-SEEN` → New Candidate

**หลังได้ list ตัวเลือก:**
1. ตัดตัวที่อยู่ใน Holdings หรือ Watchlist (portfolio.md) ออก — ไม่ต้องเอามาเทียบซ้ำ (สคริปต์ทำให้แล้ว)
2. ตัดตัวที่เคย Avoid มาแล้วออกด้วย — **ยกเว้นเข้าเงื่อนไข Avoid Recheck ด้านล่าง** (2026-09-08) — **ต้องประเมิน `AVOID-NEEDS-READ` ทุกตัวจริงก่อนสรุป** ห้ามเขียน "ไม่มีตัวเข้าเกณฑ์" ถ้ายังไม่ได้อ่าน
3. ตัวที่เหลือ = **New Candidates** — **ห้ามฟันธง Buy/Avoid ทันที** เพราะยังไม่ผ่าน 4-Layer analysis (Moat, Valuation, ฯลฯ) ของ `/brief` แค่ผ่านตัวกรอง growth เชิงปริมาณเท่านั้น
4. โชว์ New Candidates สูงสุด 5 ตัวใน output (**เรียงตาม market cap ที่ได้จาก screener แล้ว — เอาตัวแรกสุดของ list ที่เหลือหลังตัด**) พร้อมข้อความแนะนำให้รัน `/brief TICKER` ถ้าสนใจตัวไหน

**หมายเหตุ:** ขั้นนี้แค่ "ค้นพบ" ตัวใหม่ที่ผ่าน growth filter เชิงปริมาณ ไม่ได้แทนที่ 4-Layer analysis — Top Pick ยังคงเลือกจาก Watchlist ที่ผ่าน `/brief` แล้วเท่านั้น (ดู step 3) ตัวจาก Market Scan ต้องผ่าน `/brief` ก่อนถึงจะเข้า Watchlist และมีสิทธิ์เป็น Top Pick ได้

**🔁 Avoid Recheck (2026-09-08)** — ตัดปัญหา "หุ้นเดิม Avoid ตลอดกาลแม้ fundamentals เปลี่ยนแล้ว" (ค้างคุยไว้ตั้งแต่ [[project-pending-market-scan-avoid-recheck]]) — ticker ที่เคย Avoid มีสิทธิ์กลับมาเป็น candidate ได้อีกครั้ง **เฉพาะเมื่อเข้าเงื่อนไขครบทั้ง 3 ข้อ:**

1. **Avoid เดิมมาจาก Layer 2 (growth) เท่านั้น ไม่ใช่ Layer 1 (quality)** — เช็คจาก Layer 4 Action reason ในไฟล์ brief ล่าสุดของ ticker นั้น: ถ้า Layer 1 มี ❌ confirmed (No Moat, balance sheet แย่, FCF ติดลบไม่เข้า exception ฯลฯ) → **ไม่เข้าเกณฑ์ recheck ตลอดไป** (ปัญหาเชิงโครงสร้างไม่หายเองตามเวลา) เฉพาะ Avoid ที่มาจาก growth ไม่ผ่าน 30% bar เพียงอย่างเดียว (Layer 1 สะอาด) ถึงจะเข้าเกณฑ์นี้ได้
2. **ผ่านมาแล้ว ≥90 วัน (1 ไตรมาส) นับจากวันที่ brief ล่าสุด** — กันการเช็คซ้ำถี่เกินไปโดยไม่มีข้อมูลใหม่จริง (1 ไตรมาสคือรอบเวลาขั้นต่ำที่ growth rate จะเปลี่ยนแปลงมีนัยสำคัญ)
3. **ปรากฏใน Finviz Market Scan ของวันนี้อีกครั้ง** (ผ่านเกณฑ์ `fa_salesqoq_o30` จริง) — นี่คือหลักฐานเชิงตัวเลขที่แข็งแรงอยู่แล้วว่า growth QoQ กลับมา >30% จริง ไม่ใช่แค่คาดเดา

ถ้าเข้าเกณฑ์ครบ 3 ข้อ → ใส่ใน section แยกต่างหาก **"🔁 Avoid Recheck Candidates"** (ไม่ปนกับ New Candidates ปกติ เพื่อให้เห็นชัดว่าเป็นตัวที่เคย Avoid มาก่อน) พร้อมระบุวันที่ Avoid เดิมและเหตุผลเดิมสั้นๆ กำกับไว้เสมอ — แนะนำรัน `/brief TICKER` ซ้ำถ้าสนใจ เหมือน New Candidates ทุกประการ (ไม่ auto-upgrade เป็น Buy ทันที)

**Catalyst Scan (เสริม Market Scan) — 2026-08-03:** Finviz screener ข้างบนเป็น backward-looking (จับได้แค่หุ้นที่ revenue โตแรง**ไปแล้ว**ในงบที่ผ่านมา) จะพลาดหุ้นที่กำลังจะโตเพราะเพิ่งได้ catalyst ใหม่ (ชนะสัญญาใหญ่, ยกระดับ guidance, partnership ใหม่) ที่ยังไม่ทันสะท้อนใน revenue ตัวเลขจริง — เหมือนที่ PLTR เจอ NGC2/NATO/Nvidia partnership ก่อนตัวเลข revenue จะขยับตาม

รัน **หลัง** Finviz Market Scan เสมอ (เป็นส่วนเสริม ไม่ใช่แทนที่) ด้วย WebSearch 2-3 query กว้างๆ หาข่าว 7 วันล่าสุด:
```
"company wins contract" OR "awarded contract" billion [เดือน ปีปัจจุบัน]
"raises guidance" OR "raises full-year forecast" stock [เดือน ปีปัจจุบัน]
"announces partnership" OR "signs deal" stock market cap [เดือน ปีปัจจุบัน]
```
ดึงชื่อบริษัท/ticker ที่ปรากฏซ้ำในหลายแหล่งข่าวออกมา (ไม่ใช่แค่ mention ผ่านๆ) แล้วทำตามขั้นตอนเดียวกับ Finviz list: ตัด Holdings/Watchlist/เคย Avoid ออก ที่เหลือคือ **Catalyst Candidates**

**กฎการแสดงผล:** แยก section จาก Finviz New Candidates เสมอ (ระบุกำกับว่า "จากข่าว catalyst" ไม่ใช่ "จาก growth screener") เพราะความน่าเชื่อถือต่างกัน — Finviz filter เป็นตัวเลขเชิงปริมาณที่ verify ได้ทันที ส่วน catalyst จากข่าวเป็นแค่สัญญาณเบื้องต้นที่ยังไม่ผ่านการตรวจสอบเชิงตัวเลขเลย **ห้ามข้าม 4-Layer analysis** เด็ดขาดแม้ข่าว catalyst จะดูน่าตื่นเต้นแค่ไหน — โชว์สูงสุด 3 ตัวใน output พร้อมระบุ catalyst สั้นๆ 1 บรรทัด (เช่น "ชนะสัญญา $XXXM จาก [ลูกค้า], ก.ค. 2026")

**ข้อควรระวัง:** query แบบนี้กว้างกว่า Finviz มาก มีโอกาสได้ผลลัพธ์ที่ noise สูง (ข่าว PR เกินจริง, หุ้นเล็กที่ปั่นราคา) — ถ้าหาไม่เจอชื่อที่น่าเชื่อถือจริงๆ (mkt cap ≥$2B, มีแหล่งข่าวมากกว่า 1 แหล่งยืนยัน) ให้เขียนว่า "ไม่พบ catalyst candidate ที่น่าเชื่อถือวันนี้" ไม่ต้องฝืนหา

---

### 🧪 Catalyst Scan v2 — "Pre-Consensus Signal Scan" (2026-08-30, ทดลอง — รันคู่กับ Catalyst Scan เดิมข้างบน ไม่ใช่แทนที่)

**เหตุผลที่เพิ่ม:** ย้อนดู win ใหญ่สุด 2 ตัวของพอร์ต (GWRE +91%, PLTR +58%) พบว่าทั้งคู่ซื้อ**ก่อน**ตลาดรู้ตัวเต็มที่ ไม่ใช่หลังงบยืนยันแล้วค่อยไล่ซื้อ — Catalyst Scan เดิม (ข้างบน) ยัง surface แต่ mega-cap ที่ราคาสะท้อนข่าวไปแล้ว (เช่น Boeing/Lockheed/IBM ที่เจอวัน 2026-08-30) เพราะ query กว้างเกินไปและไม่กรอง market cap ใหญ่ออก — v2 นี้เจาะจงหา "สัญญาณก่อน consensus" แบบที่ Chris Camillo เรียกว่า Social Arbitrage (ดู [[youtube-digests/longtoon-diary.md]] คลิป "ส่องมุมมองคนดังวงการลงทุน")

**รันหลัง Catalyst Scan เดิมเสมอ เป็น 3 sub-scan:**

**A) Insider Buying Scan** (สัญญาณแรงสุด — เงินจริงของคนใน ไม่ใช่แค่คำพูด):
```
"insider buying" OR "insider purchase" "open market" stock [เดือน ปีปัจจุบัน]
```
ต่างจาก insider **selling** (ที่มี materiality filter กรองอยู่แล้วในกฎ `/brief` เพราะส่วนใหญ่เป็น routine 10b5-1) — insider **buying** แบบ open-market (ไม่ใช่ option exercise) หายากกว่ามากและเป็นสัญญาณบวกที่จริงใจกว่า เกณฑ์กรอง: ผู้บริหาร ≥2 คนซื้อในช่วงใกล้กัน + มูลค่าซื้อมีนัยสำคัญเทียบราคาหุ้น (ไม่ใช่ token buy สัญลักษณ์)

**B) Product/Launch Momentum Scan** (แนว Social Arbitrage — จับ product-market-fit ก่อน revenue สะท้อน):
```
"sold out" OR "waitlist" OR "record demand" new product [เดือน ปีปัจจุบัน]
"going viral" OR "trending" app OR product stock [เดือน ปีปัจจุบัน]
```

**C) Early Partnership Scan** (ใช้ query เดิมจาก Catalyst Scan ข้างบน แต่เพิ่ม filter):
ใช้ผลลัพธ์เดิมจากขั้นตอนก่อนหน้า แต่**ตัด ticker ที่ market cap >$50B ออก** (เช่น Boeing/Lockheed/IBM) เพราะชื่อใหญ่ขนาดนี้ราคาสะท้อนข่าวเร็วมากอยู่แล้ว ไม่มี edge เหลือให้เรา — เก็บเฉพาะ sub-$20B ที่ตลาดยังตามไม่ทัน

**หลังได้ candidates จากทั้ง 3 sub-scan:** ตัด Holdings/Watchlist/เคย Avoid ออกเหมือนเดิม ที่เหลือคือ **Pre-Consensus Candidates** — แสดงแยก section จาก Market Scan/Catalyst Scan เดิมเสมอ (ระบุกำกับว่ามาจาก sub-scan ไหน A/B/C) โชว์สูงสุด 3 ตัว

**🔑 กฎเชื่อมกับการตัดสินใจจริง (ต่างจาก Catalyst Scan เดิมตรงนี้):** ถ้า ticker มาจาก sub-scan A หรือ B (ไม่ใช่ C) แล้วรัน `/brief` พบว่า Layer 2 ข้อ growth ยังไม่ผ่าน 4/5 **เพราะตัวเลขยังไม่ทันสะท้อน catalyst** (ไม่ใช่เพราะธุรกิจแย่จริง — ต้องมีเหตุผลชัดเจนรองรับ) → **อนุญาตให้เป็น Starter Position (Provisional) ได้แม้ Layer 2 แค่ 3/5** (ผ่อนจากกฎเดิมที่ต้อง ≥4/5) — เพราะ pattern นี้คือสิ่งที่ scan ใหม่ตั้งใจจะจับตั้งแต่ก่อนตัวเลขยืนยัน ไม่ใช่หลัง

**⚠️ Trade-off ที่ต้องรู้ (บันทึกไว้ตั้งแต่ช่วงทดลอง):**
- Insider buying + product momentum หาผ่าน WebSearch ธรรมดา **noise สูงกว่า Finviz screener เดิมมาก** (ไม่มี structured data feed ฟรีที่เชื่อถือได้ 100%)
- เป็นสาย **speculative สูงกว่า** Market Scan เดิมชัดเจน — Starter Position ที่เข้าทางกฎนี้ควรพิจารณา size เล็กกว่าปกติ (แนวคิด barbell sleeve — ส่วนใหญ่ของพอร์ตยังอยู่ใน discipline เดิม กันเงินก้อนเล็กไว้สำหรับ high-conviction bet แบบนี้)
- **ช่วงทดลอง:** ยังไม่ตัด Catalyst Scan เดิมออก รันคู่กันไปก่อนจนกว่าจะเห็นผลจริงว่า v2 หา candidate ที่มีคุณภาพกว่าไหม

---

### 🏦 13F Quality-Fund Scan (2026-12-18) — แหล่งหา candidate เสริม (คนละมุมกับ Finviz)

**เหตุผลที่เพิ่ม:** Finviz screener (`sales QoQ >30%`) ใช้ตัวเลขย้อนหลังอย่างเดียวและ pool ซ้ำกับที่ brief ไปแล้วเกือบหมด (2026-12-18 เหลือ New Candidate แค่ 1 ตัว) ส่วน CLAUDE.md ระบุ "Quality Fund 13F" เป็น primary screener มาตลอดแต่ไม่เคยถูก implement — scan นี้ดึง 13F-HR จาก SEC EDGAR [หลัก] ของ 9 กองทุน (quality: Berkshire, Fundsmith, Akre, Polen | growth: Baillie Gifford, Coatue, Altimeter, Durable, Lone Pine) แล้วหาหุ้นที่หลายกองทุนถือร่วมกัน หรือกองทุนเพิ่งซื้อ/เพิ่มสถานะ (NEW/ADD ≥20% shares)

```bash
python .claude/skills/daily-brief/scan_13f.py --classify     # ใช้ cache ใน .claude/state/13f-cache.json; ดึงใหม่เฉพาะเมื่อมี 13F-HR ฉบับใหม่
```
- ครั้งแรก/เมื่อมี filing ใหม่ใช้เวลา ~3-4 นาที (rate limit ของ OpenFIGI); ครั้งถัดไปที่ cache ยังใหม่เร็วมาก
- ข้อมูลเปลี่ยนแค่**ไตรมาสละครั้ง** (ยื่นภายใน ~45 วันหลังสิ้นไตรมาส: Q4 → ~14 ก.พ.) → รันได้ **สัปดาห์ละครั้ง หรือเมื่อ Full Brief ถูกเรียกหลังมี filing ใหม่** ไม่ต้องรันทุกวัน
- ใช้ `--refresh` บังคับดึงใหม่ทั้งหมด | `--min-funds N` `--min-weight X` ปรับเกณฑ์ | ถ้าจะเพิ่ม/เปลี่ยนกองทุน แก้ dict `FUNDS` ในสคริปต์ (ต้องยืนยัน CIK กับ `data.sec.gov/submissions/CIK##########.json` ก่อนทุกครั้ง ห้ามเดา CIK)

**วิธีใช้ผล (ใช้กฎเดียวกับ Market Scan):**
- `NEVER-SEEN`, `MENTIONED-NO-BRIEF` → **13F Candidates** (โชว์สูงสุด 5 ตัว เรียงตาม score ของสคริปต์) แนะนำรัน `/brief TICKER` — **ห้ามข้าม 4-Layer** กองทุนถือ ≠ thesis ถูก
- `HOLDING/WATCHLIST`, `BRIEFED-ACTIVE`, `AVOID-TOO-RECENT` → ตัดออก
- `AVOID-NEEDS-READ`/`UNCLEAR` → เปิดอ่าน brief เดิมเอง; **13F ไม่ใช่หลักฐานว่า growth กลับมา** จึงไม่ปลด Avoid เดิมโดยอัตโนมัติ — ถ้า Avoid เดิมมาจาก growth/valuation ล้วนๆ (Layer 1 สะอาด) และ ≥90 วัน ให้ใส่ไว้ใน "🔁 Avoid Recheck Candidates" โดยระบุว่าสัญญาณมาจาก 13F ไม่ใช่ Finviz
- Layer 1 ❌ confirmed เดิม (เช่น No Moat) → ตัดถาวรเหมือนเดิม

**ข้อจำกัดที่ต้องบอกผู้ใช้เสมอเมื่อแสดงผล:** (1) ข้อมูล ณ สิ้นไตรมาสที่ระบุ ล่าช้าได้ถึง ~45 วัน กองทุนอาจขายไปแล้ว (2) เห็นเฉพาะ long equity ที่ US-listed (3) น้ำหนักของ NEW/ADD ในพอร์ตใหญ่ (เช่น Polen/Baillie Gifford ถือ 250+ ตัว) ที่ 0.0% เป็น noise ไม่ใช่สัญญาณ (4) ticker แปลงจาก CUSIP ผ่าน OpenFIGI — ตัด ETF/ADR/ต่างประเทศออกตามกฎ US only (5) ใช้ป้าย `[หลัก]` ได้เฉพาะ "กองทุน X รายงานถือ Y% ณ ไตรมาส Z" ไม่ใช่ข้อสรุปเรื่องคุณภาพหุ้น

---

### 2. ตอบ 4 คำถามต่อ Holding ทุกตัว

```
[TICKER] $XXX [+X%]
├─ Thesis เปลี่ยนไหม?     ✅ No change / ⚠️ [อะไรเปลี่ยน]
├─ Valuation เปลี่ยนไหม?  ✅ Fair / ⚠️ Expensive / 🟢 Cheap
├─ Entry/Exit Zone?        ✅ ถืออยู่ (buffer X%) / 🚨 Kill ใกล้ / 🎯 TP1 ใกล้
└─ Action วันนี้           Hold / Watch / ⚠️ Review
```

**Conviction Score (0-10)** — คำนวณจาก 4 คำถามข้างบน ไม่ใช่ตัวเลขลอยๆ:
- Thesis: No change +3 / Improved +4 / Weakened +1
- Valuation: Cheap +3 / Fair +2 / Expensive +1
- Zone: buffer >10% หรือถือปกติ +2 / ใกล้ TP +2 / ใกล้ Kill +0
- Growth bar (revenue growth ≥30% YoY ตาม style ปัจจุบัน) ผ่าน +1 / ไม่ผ่าน +0

### 3. Top Pick

```
🏆 Top Pick: [TICKER]  (Conviction: X.X/10)
   ราคา: $XXX | Zone: $X–$X [✅ อยู่ใน zone / ⚠️ เกิน zone]
   เหตุผล: [1 ประโยค]
   ❓ Thesis ผิดได้ถ้า: [เหตุผลอันดับ 1]
   Action: Buy / Starter Position
```

**กฎ Top Pick (2026-07-20): ต้องเป็น Buy หรือ Starter เท่านั้น — ห้ามเป็น Watch/Avoid**

Top Pick เลือกจาก **Watchlist เท่านั้น** (ตัวที่ผ่าน `/brief` 4-Layer แล้ว) โดยใช้ **Layer 4 Action ล่าสุดจากไฟล์ `briefs/[TICKER]-[DATE].md` ล่าสุดของ ticker นั้น** เป็นตัวกรอง — ตัวที่เจอจาก Market Scan ยังไม่ผ่านการ vet เต็ม จะไม่ถูกเลือกจนกว่าจะรัน `/brief` แล้วเข้า Watchlist ก่อน

ทุกครั้งที่รัน Full Brief ให้เช็ค Action ล่าสุดของ Top Pick ปัจจุบันก่อนเสมอ (จากไฟล์ brief ล่าสุด ไม่ใช่ Watchlist table ที่อาจไม่ sync):
- ถ้ายังเป็น **Buy หรือ Starter** → คง Top Pick เดิม (หรืออัปเดตราคา/conviction)
- ถ้าเปลี่ยนเป็น **Watch หรือ Avoid** (ราคาแพงขึ้นจนเกิน zone, thesis อ่อนลง, หรือ /brief refresh ใหม่ปรับ Action ลง) → **เอาออกจาก Top Pick ทันที** แล้วหาตัวถัดไปใน Watchlist ที่ Action ล่าสุด = Buy/Starter มาแทน
- ถ้า**ไม่มี ticker ไหนใน Watchlist ที่เป็น Buy/Starter เลย** → ไม่ต้องมี Top Pick วันนี้ เขียนในสรุปว่า "🏆 Top Pick: ไม่มี — ไม่มี Watchlist ticker ที่ผ่านเกณฑ์ Buy/Starter ตอนนี้" และ **ต้องลบ Top Pick ออกจาก showcase/index.html ด้วย** (ดู step 5)

### 3b. Funding Source

หาว่า Holding ตัวไหนควรเป็นแหล่งเงินทุนสำหรับซื้อ Top Pick/Watchlist ตัวใหม่ — ใช้เกณฑ์ style เดิม ("⚠️ Holdings เดิม...ให้พิจารณาตอนมี TP/kill/earnings" ใน portfolio.md):

```
💰 Funding Source
   [TICKER] — Status: Funding Candidate
   จะขายเมื่อ: [เช็คลิสต์ — ระบุว่าผ่านข้อไหนแล้ว/ยังขาดข้อไหน]
     ☐ Top Pick ซ้ำ ≥3 Brief
     ☐ Bull ชนะ Bear (จาก /brief ล่าสุดของ Top Pick)
     ☐ Fact Check ผ่าน
     ☐ เข้า Entry Zone
```

ถ้าไม่มี Holding ไหนเข้าเกณฑ์ funding candidate (เช่น thesis ยังแข็งแรงและตรง growth style อยู่) → เขียน "ไม่มี — Holdings ทั้งหมดยังตรง style" แทน ไม่ต้อง force หา candidate

### 3c. Watchlist Status — "รออะไรบ้าง" (2026-07-27)

Section ถาวรทุก Full Brief — สรุป 1 บรรทัด/ticker ว่า Watchlist แต่ละตัวกำลังรออะไรอยู่ก่อนจะเข้าเงื่อนไข Buy/Starter จริง (ไม่ต้อง fetch ราคาใหม่ — ใช้ราคาที่ fetch ไปแล้วตอน Top Pick/Watchlist Next Review Check ในขั้นตอน 1)

**วิธีสร้าง:** อ่าน column `เหตุผลที่สนใจ` + `ราคาที่จะซื้อ` + `Next Review` ของทุกแถวใน Watchlist table (portfolio.md) แล้วสรุปเป็น 1 บรรทัด/ticker แยก **Entry Zone ออกเป็นคอลัมน์ของตัวเอง** (ตัวเลข/ช่วงราคาที่ต้องเข้าไปถึงเท่านั้น — ไม่ผสมกับ catalyst) เพื่อให้ดูง่ายว่าราคาต้องไปถึงไหนโดยไม่ต้องอ่านประโยคยาว:

[ราคาปัจจุบัน] | Entry Zone: [ตัวเลข/ช่วงราคาล้วนๆ เช่น "$225-230" หรือ "อยู่ใน zone แล้ว" ถ้าไม่มีเลขชัดเจนให้เขียน "ไม่ระบุชัด"] | รอ: [catalyst/เงื่อนไขที่ไม่ใช่ตัวเลขราคา เช่น earnings ยืนยันอะไร, Second Opinion ต้องพลิกไหม] | Next: [earnings/stale date]

**เรียงลำดับ (2026-07-27): Tier ตามโอกาสจะเป็น Buy ก่อน แล้วค่อยเรียงตามวันที่ใกล้สุดในแต่ละ Tier** — ห้ามเรียงตามวันที่อย่างเดียว เพราะ ticker ที่ earnings ใกล้ที่สุดอาจมีโอกาสเป็น Buy ต่ำมาก (เช่น growth ไม่ผ่านเกณฑ์เชิงโครงสร้าง) ในขณะที่ ticker ที่ยังไม่มี event ใกล้ๆ อาจใกล้ Buy กว่ามาก:

- **Tier 1 — Buy/Starter อยู่แล้ว (ผ่าน 4-Layer มาแล้ว โอกาสสูงสุด):** เรียงย่อยตาม (a) ใกล้ full-Buy แค่ไหน (Buy-Provisional > Starter ที่ราคาใกล้ entry zone/valuation ใกล้ Cheap > Starter ที่ยังติดเงื่อนไขอื่นค้าง เช่น Second Opinion ไม่ผ่าน) แล้วค่อย (b) วันที่ catalyst ใกล้สุด
- **Tier 2 — Watch แต่ Valuation Inconclusive (สองแหล่งต่างกันแต่ยังไม่ปิดประตู Buy):** เรียงตามวันที่ catalyst ใกล้สุด — โอกาสเป็น Buy ขึ้นกับว่า valuation จะบรรจบไปทางถูกไหม
- **Tier 3 — Watch ที่ growth/valuation ไม่ผ่านเกณฑ์เชิงโครงสร้าง (เช่น growth <30% YoY แบบถาวรของธุรกิจ หรือ premium สูงมากต้องรอ correction ใหญ่):** โอกาสต่ำสุดเสมอไม่ว่า catalyst จะใกล้แค่ไหน เพราะวันที่ไม่ได้แก้ปัญหาเชิงโครงสร้าง — วางท้ายตารางเสมอ

ใส่ tier label กำกับสั้นๆ ในบรรทัดด้วย (🟢 ใกล้ Buy / 🟡 Inconclusive / ⚪ โครงสร้างไม่ผ่าน) ให้ user เห็นเหตุผลของอันดับทันที

ตัวที่เป็น **Top Pick ปัจจุบันอยู่แล้ว** (เช่น META) → ไม่ต้องซ้ำในตารางนี้ ใส่บรรทัดท้ายตารางแทนว่า "(TICKER = Top Pick ปัจจุบัน ดูรายละเอียดในการ์ด Top Pick ด้านบน)"

```
📋 Watchlist รออะไรบ้าง (X ตัว) — เรียงตามโอกาสเป็น Buy มากสุด → น้อยสุด แล้วค่อยตามวันที่ใกล้สุด
🟢 ใกล้ Buy:
   TICKER   $XXX | Entry Zone: $YYY-ZZZ | รอ: [catalyst 1 บรรทัด] | Next: [earnings YYYY-MM-DD / stale YYYY-MM-DD]
   ...
🟡 Inconclusive:
   TICKER   ...
⚪ โครงสร้างไม่ผ่าน:
   TICKER   ...

   (TICKER = Top Pick ปัจจุบัน ดูรายละเอียดในการ์ด Top Pick ด้านบน — ถ้ามี)
```

**Save:** อัปเดต `showcase/briefs.html` ด้วย — มี section ถาวร `<!-- WATCHLIST_STATUS_START -->`/`<!-- WATCHLIST_STATUS_END -->` อยู่บนสุดของหน้า (เหนือ day-log ที่เรียงตามวันที่) เป็นตารางเดียวที่ **แทนที่ทั้งหมด** ทุกครั้งที่รัน Full Brief (ไม่ใช่ log สะสมแบบ day-section ด้านล่าง — table นี้คือ current status เท่านั้น ไม่ต้องเก็บประวัติ)

### 3d. Top-up Check (auto, 2026-08-21) — รันทุกครั้งที่มี Cash Reserve >0

**เหตุผล:** เดิม Top-up Mode ต้องพิมพ์ `/daily-brief topup [จำนวน]` แยกต่างหากเท่านั้น ทำให้ user ต้องจำไปเช็คเงินสดเองว่าควรเอาไปทำอะไร — ย้าย logic เดิมของ Top-up Mode มารันอัตโนมัติทุกครั้งที่ทำ Full Brief แทน (ไม่ต้องรอ user สั่ง)

**เงื่อนไข:** ถ้า Cash Reserve ใน portfolio.md > $0 → รัน logic เดียวกับ [Top-up Mode](#top-up-mode-daily-brief-topup-จำนวน) ทั้งหมด (ข้อ 1-4) โดยใช้ **จำนวนเงิน = Cash Reserve ปัจจุบันเต็มก้อน** เป็น input (ไม่ต้อง fetch ราคาซ้ำ — ใช้ราคาที่ fetch ไปแล้วตอน Top Pick/Watchlist Next Review Check ในขั้นตอน 1) — ถ้า Cash Reserve = $0 ข้ามขั้นนี้ทั้งหมด ไม่ต้องเขียนอะไร

**ผลลัพธ์ที่ได้ใส่ในสรุป Chat** (ดูตำแหน่งในขั้นตอน 4) เป็นบรรทัดเดียวสั้นๆ ไม่ใช่ block เต็มแบบ Top-up Mode แยก:
```
💰 Top-up Check ($[Cash Reserve]): [TICKER — เหตุผล 1 ประโยค + Action %] หรือ "ไม่มีตัวเข้าเกณฑ์วันนี้ — ถือเงินสดรอ"
```
ถ้า user อยากดู breakdown เต็มแบบ Top-up Mode (หลาย ticker พร้อมเหตุผลยาว) ให้แนะนำให้พิมพ์ `/daily-brief topup [จำนวน]` เพิ่มเพื่อดูรายละเอียด — ไม่ต้อง expand เต็มในนี้ (กัน chat ยาวเกิน token target)

### 4. สรุปใน Chat

```
📊 [วันที่] — Daily Brief

🌍 ตลาด: S&P [+X%] | NASDAQ [+X%] | VIX [XX]

📌 Holdings:
   TICKER  $XXX [+X%] | ✅/⚠️/🚨 | [เหตุผล ถ้าเปลี่ยน]
   ...
   (ตัวที่ไม่เปลี่ยน Thesis → แสดงแค่ราคาและ ✅)

🏆 Top Pick: TICKER $XXX (Conviction: X.X/10)
   Action: [Buy/Starter/Watch] — [เหตุผล 1 ประโยค]
   ❓ ผิดได้ถ้า: [เหตุผลอันดับ 1]

💰 Funding Source: [TICKER — เงื่อนไขที่ผ่าน/ยังขาด] หรือ "ไม่มี"

💰 Top-up Check ($[Cash Reserve]): [TICKER — เหตุผล 1 ประโยค + Action %] หรือ "ไม่มีตัวเข้าเกณฑ์วันนี้ — ถือเงินสดรอ" (ข้ามบรรทัดนี้ถ้า Cash Reserve = $0)

📋 Watchlist รออะไรบ้าง (X ตัว):
   TICKER   $XXX | รอ: [catalyst 1 บรรทัด] | Next: [earnings/stale date]
   ... (เรียงตาม Next Review ใกล้สุดก่อน — ดูรายละเอียดขั้นตอน 3c)

📅 Earnings ใน 7 วัน: [ถ้ามี]
⚠️ ต้องทำวันนี้: [action เดียว หรือ "ไม่มี"]

🔮 Predictions for Today:
   1. [สิ่งที่คาดว่าจะเกิด — พร้อม trigger ที่จะ confirm/deny]
   2. [ถ้ามี]
   3. [ถ้ามี]

🔍 Fact Check & Confidence:
   [ข้อมูล/ข่าวสำคัญวันนี้] ★★★★★ Confirmed / ★★★☆☆ หลายแหล่งไม่ตรง / ★★☆☆☆ ยังเป็น Rumor
   ...
   Today's Confidence: XX% — [เหตุผลสั้นๆ อิงจาก fact check ข้างบน เช่น "✅ CPI ออกแล้ว ✅ ไม่มี Earnings ⚠️ ข่าว Iran ยังไม่นิ่ง"]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📝 สรุป (Data vs Decision)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
สรุป Brief: [สิ่งที่สำคัญที่สุดวันนี้ — 1 ประโยค]
Fact Check: [อะไร confirmed แล้ว / อะไรยัง unconfirmed — 1 ประโยค]
Comment ระบบ: [thesis ตัวไหนเปลี่ยนหรือไม่ + ระบบควรทำอะไร] | Confidence XX% | Action: Do Nothing / [action เดียว]
🆕 Market Scan: [TICKER1, TICKER2, ...] (ยังไม่ผ่าน /brief — รัน `/brief TICKER` ถ้าสนใจ) หรือ "ไม่มีตัวใหม่วันนี้"
🔁 Avoid Recheck: [TICKER1 — เคย Avoid วันที่/เหตุผลเดิมสั้นๆ, ...] (เข้าเกณฑ์ recheck ครบ 3 ข้อ — ยังไม่ผ่าน /brief) | **ต้องแสดงบรรทัดนี้ทุกครั้ง (2026-10-31)** เลือกอย่างใดอย่างหนึ่ง: "ประเมินแล้ว N ตัว (AVOID-NEEDS-READ: [รายชื่อ]) ไม่มีตัวเข้าเกณฑ์ — [เหตุผลสั้นๆ ต่อตัว]" หรือ "ไม่ได้เช็ค — [เหตุผล]" ห้ามเขียน "ไม่มีตัวเข้าเกณฑ์" ลอยๆ โดยไม่ได้อ่าน brief เดิม
🆕 Catalyst Scan: [TICKER1 — catalyst สั้นๆ 1 บรรทัด, ...] (จากข่าว ไม่ใช่ growth screener — ยังไม่ผ่าน /brief) หรือ "ไม่พบ catalyst candidate ที่น่าเชื่อถือวันนี้"
🧪 Pre-Consensus Scan (v2, ทดลอง): [TICKER1 — sub-scan A/B/C + สัญญาณสั้นๆ 1 บรรทัด, ...] (speculative สูงกว่า Catalyst Scan ปกติ — ยังไม่ผ่าน /brief) หรือ "ไม่พบสัญญาณ pre-consensus ที่น่าเชื่อถือวันนี้"
🏦 13F Scan: [TICKER1 — กองทุนที่ถือ/NEW/ADD + ไตรมาส, ...] (จาก 13F ล่าสุด ณ [quarter] — ยังไม่ผ่าน /brief) หรือ "ไม่รันวันนี้ (cache ยังเป็นไตรมาสล่าสุด — ดูผลล่าสุดใน portfolio.md)" — ระบุข้อจำกัด 45 วันเสมอ

🎯 สิ่งที่จะทำให้เปลี่ยนใจ
   • [trigger 1 — เช่น earnings/event ที่รอผล]
   • [trigger 2]
   • [trigger 3 — เช่น "หุ้นใน Watchlist ลงเข้า Entry Zone"]
```

**หมายเหตุ:** Predictions section บังคับทุกครั้ง — Close Brief จะใช้ grade accuracy
**หมายเหตุ:** "สรุป (Data vs Decision)" + "🎯 สิ่งที่จะทำให้เปลี่ยนใจ" คือส่วนปิดท้ายเสมอ (ต่อกัน ไม่แยก section) — แยกข้อมูลออกจากการตัดสินใจ และบอกชัดว่าต้องรออะไรก่อนถึงจะพิจารณา action ใหม่ ให้อ่านแค่นี้แล้วรู้ทันทีว่าวันนี้ต้องทำอะไร/รออะไรอยู่ โดยไม่ต้องไล่อ่านทั้ง brief
**หมายเหตุ (2026-07-17):** Market Scan ต้องอยู่ตรงนี้เสมอ (ในบล็อกปิดท้ายติดกับ "สรุป Data vs Decision") ไม่ใช่แทรกกลาง brief — เหตุผล: ผู้ใช้อ่านแค่บล็อกปิดท้ายเป็นหลัก ถ้า Market Scan อยู่กลาง brief จะหลุดสายตาไปง่าย (เกิดเหตุการณ์จริง 2026-07-17 ที่ผู้ใช้ไม่เห็น candidates เพราะ section อยู่กลางไม่ใช่ท้าย)

### 4.5 Quality Gate + Knowledge Atomize (2026-07-20) — เฉพาะวันที่มีการเปลี่ยนแปลงจริง

**ไม่ต้องทำทุกวัน** — วันที่ไม่มีอะไรเปลี่ยน (ราคาขยับปกติ, thesis ทุกตัว No Change) ข้ามขั้นนี้ไปเลย ไปที่ step 5 ตรงๆ

**เรียก `vera`** (`subagent_type: vera`, synchronous) เมื่อเข้าเงื่อนไขข้อใดข้อหนึ่ง: 🔧 TP Reset เกิดขึ้น, Top Pick เปลี่ยนตัว/หลุดจาก Buy-Starter, หรือมี 🚨 Kill Condition trigger — ให้อ่าน output แบบ draft ที่กำลังจะส่งแล้วเช็ค math consistency (kill buffer, P&L %, TP ใหม่คำนวณถูกไหม) ก่อน save จริง — ถ้าเจอ 🔴 issue ต้องแก้ก่อนไป step 5

**เรียก `indy`** (`subagent_type: indy`, background ได้) เมื่อ Holding ตัวไหนตอบคำถาม "Thesis เปลี่ยนไหม?" เป็น ⚠️ (ไม่ใช่ ✅ No change) ในขั้นตอนที่ 2 — ให้เขียน atom entry ใหม่เข้า `knowledge/[TICKER].md` + sync `knowledge/INDEX.md` สรุปว่าอะไรเปลี่ยนไปจาก daily-brief วันนี้

### 5. Save + Push

```bash
git add portfolio.md showcase/index.html showcase/briefs.html knowledge/
git commit -m "brief [วันที่]: [Top Pick] | [market 1 ประโยค]"
git push origin main
```

**📦 Log Rotation (2026-10-01) — กัน portfolio.md บวมจน Read ไม่ได้ (เคยโต 323KB):** portfolio.md เก็บเฉพาะ "สถานะปัจจุบัน" + log ล่าสุดเท่านั้น — ก่อน prepend log ของวันนี้ ให้ย้าย log ของวันก่อนหน้า**ทั้งหมด**ที่เกินวันล่าสุด 1 วันไปต่อท้ายไฟล์ `archive/portfolio-[หมวด]-YYYY-MM.md` (ย้ายทั้งบรรทัดแบบไม่แก้เนื้อหา แล้วเหลือบรรทัดชี้ `> 📦 ... ย้ายไป [archive/...]` ไว้ที่เดิม) ครอบคลุม 4 หมวด: (1) Top Pick daily notes (2) Prediction เดิม (เก็บแค่ "Today's Prediction" ล่าสุด) (3) Holdings daily log (ห้ามย้ายบรรทัดประวัติซื้อ/ขาย 💰💸🛒 และตาราง Holdings) (4) Cash Reserve Top-up Check log (เก็บแค่รอบล่าสุด) — และ Watchlist scan/brief log รายวัน/บันทึกลบหุ้นหลัง Final Check ย้ายไป `archive/portfolio-watchlist-scan-log-YYYY-MM.md` เมื่อมีเกิน ~10 รายการ (ตารางและกฎ Final Check ห้ามย้าย) — ถ้าไฟล์ archive เดือนใหม่ยังไม่มีให้สร้างใหม่ ตั้งชื่อตามเดือน

อัปเดต showcase/index.html ด้วย comment markers เดิม (แทนที่เฉพาะ content ระหว่าง markers) — รวมถึง `<!-- SUMMARY_START -->`/`<!-- SUMMARY_END -->` ที่ต้อง sync กับ "สรุป (Data vs Decision)" 3 บรรทัดในแชททุกครั้ง ห้ามลืม

**showcase/index.html scope (2026-07-17):** หน้านี้จบที่ Holdings section เท่านั้น (Header → What's Changed → Market → Zones → Analysis → Summary → Holdings) — ห้ามเพิ่ม Thesis Change Log, Company Briefs card, หรือ Watchlist/scout log กลับเข้ามา ข้อมูลพวกนี้อยู่ที่ portfolio.md / knowledge/[TICKER].md / briefs/[TICKER]-[DATE].md / showcase/briefs.html อยู่แล้ว

**หุ้นที่ขายแล้ว:** ลบการ์ดออกจาก Holdings section ใน showcase/index.html ทันทีที่ขาย (ไม่ต้องเก็บการ์ด "SOLD ✅" ไว้) — realized P&L ดูได้จาก portfolio.md และ knowledge/_sold/[TICKER].md อยู่แล้ว

**Top Pick เป็น card แยกต่างหาก (2026-07-20):** showcase/index.html มี section `<!-- TOPPICK_START -->`/`<!-- TOPPICK_END -->` อยู่ท้ายสุดของหน้า (ใต้ Holdings) เป็นการ์ดสไตล์เดียวกับ Holdings cards — **นี่คือที่แสดงผล Top Pick หลัก** ไม่ใช่แค่ข้อความสั้นๆ ในหัวข้ออื่น

รูปแบบการ์ด:
```html
<!-- TOPPICK_START -->
<div class="section">
  <div class="section-title">🏆 Top Pick</div>
  <div class="cards-grid">
    <div class="card" style="border:2px solid #4299e1;">
      <div class="card-header">
        <div><div class="ticker">[TICKER]</div><div class="company-name">[ชื่อบริษัท]</div></div>
        <span class="badge badge-scout">[BUY/STARTER]</span>
      </div>
      <div class="sector-tag">[sector]</div>
      <div class="action-box action-[enter สำหรับ Buy / hold สำหรับ Starter]">
        <span class="action-label">[🟢 Buy / 🔵 Starter Position] — $XXX | Conviction X.X/10</span>
        <span class="action-detail">[เหตุผล valuation + compounder + second opinion ถ้ามี]</span>
      </div>
      <div><span class="moat-tag">[moat type]</span></div>
      <div class="metrics">
        <div class="metric"><div class="metric-label">ราคา [วันที่]</div><div class="metric-value">$XXX (+/-X%)</div></div>
        <div class="metric"><div class="metric-label">Fair Value</div><div class="metric-value">$XXX</div></div>
        <div class="metric"><div class="metric-label">Valuation</div><div class="metric-value">[🟢/🟡] [Cheap/Fair]</div></div>
        <div class="metric"><div class="metric-label">Compounder</div><div class="metric-value">X/5</div></div>
      </div>
      <div class="trend">🐂 Bull: [...] | 🐻 Bear: [...] | /brief [DATE]</div>
      <div class="thesis-status thesis-watch">❓ Thesis ผิดได้ถ้า: [...]</div>
    </div>
  </div>
</div>
<!-- TOPPICK_END -->
```

**ทุกครั้งที่รัน Full Brief:**
- Top Pick ยังเป็น Buy/Starter เหมือนเดิม → แค่อัปเดตราคา/% change/valuation ในการ์ดนี้ (แทนที่ content ระหว่าง markers)
- Top Pick เปลี่ยนตัว (ตัวเดิมหลุด Buy/Starter, ตัวใหม่ขึ้นมาแทน) → แทนที่ทั้งการ์ดด้วยตัวใหม่
- ไม่มี ticker ไหนใน Watchlist เป็น Buy/Starter เลย → **ลบทั้ง section `<!-- TOPPICK_START -->` ถึง `<!-- TOPPICK_END -->` ออกจากหน้าทั้งหมด** (รวม `<hr class="divider">` ที่นำหน้า section นี้ด้วย) ไม่ปล่อยว่างค้างไว้

ส่วนข้อความ Top Pick สั้นๆ ที่ปรากฏใน Header `<p>`, `<!-- WHATS_CHANGED_START -->`, และ `<!-- SUMMARY_START -->` ยังคงอัปเดตตามปกติให้ตรงกับการ์ดนี้เสมอ (เป็นแค่ pointer สั้นๆ ให้เห็นเร็ว การ์ดคือแหล่งข้อมูลหลัก) — ถ้าไม่มี Top Pick ให้ตัดคำว่า "Top Pick: ..." ออกจากจุดเหล่านี้ด้วยเช่นกัน

**เมื่อ daily-brief ทำ /brief ตัวไหน (เช่น Market Scan candidate, spot brief):** นอกจากบันทึก `briefs/[TICKER]-[DATE].md` ตามปกติแล้ว ให้เพิ่มการ์ดใน `showcase/briefs.html` ด้วย — ถ้ามี section ของวันนี้ (`<!-- YYYY-MM-DD -->`) อยู่แล้วให้เพิ่มการ์ดต่อท้าย `cards-grid` ของวันนั้น ถ้ายังไม่มีให้สร้าง section ใหม่ (คัดลอกโครงจาก section ล่าสุด) แล้ววางไว้บนสุด (ใหม่สุดอยู่บน) — ห้ามผสมหลายวันไว้การ์ดเดียวหรือย้อนกลับไปแก้การ์ดของวันเก่า

---

## Close Brief (`/daily-brief close`)

**เป้าหมาย:** ตรวจ prediction + เรียนรู้จากสิ่งที่ผิด + เตรียมพรุ่งนี้
**ไม่ใช่:** สรุปข่าวซ้ำ / เขียน Holdings ใหม่ทุกตัว / เขียน TP/Kill ซ้ำ

Search เฉพาะตัวที่เปลี่ยน >1% หรือมี after-hours news — ที่เหลือไม่ต้อง search

```
📊 Close — [วันที่]   🌍 ปิด: S&P [+X%] | NASDAQ [+X%] | VIX [XX]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔮 1. Prediction Review
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[copy Predictions จาก Morning Brief มา grade]

   Predicted → Reality → ✅/❌
   [prediction 1]  → [เกิดจริง?]  → ✅/❌
   [prediction 2]  → [เกิดจริง?]  → ✅/❌

   Accuracy: X/X ([%])
   ผิดเพราะ: [ถ้าผิด — 1 ประโยค อย่า justify แค่อธิบาย]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📈 2. What's Changed (vs Morning Brief)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[เขียนเฉพาะตัวที่เปลี่ยน >1% หรือมีข่าวใหม่]
   TICKER [+X%] — [เหตุผล 1 ประโยค]
   ...
   (ถ้าไม่มีอะไรเปลี่ยน → "No material changes")

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🧭 3. Thesis Check
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[เฉพาะตัวที่เปลี่ยน — ตัวที่ No Change ไม่ต้องเขียน]
   TICKER → Improved / No Change / Weakened — [เหตุผล ≤1 บรรทัด]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📚 4. Lessons Learned (≤3 ข้อ)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   • [สิ่งที่ตลาดสอนวันนี้ — ไม่ใช่แค่ fact แต่คือ pattern]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📅 5. Tomorrow Watch (≤3 ข้อ)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   • [สิ่งที่ต้องดูพรุ่งนี้ — เฉพาะที่ actionable]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📝 6. สรุป (Data vs Decision)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
สรุป Brief: [สิ่งที่สำคัญที่สุดวันนี้ — 1 ประโยค]
Fact Check: [อะไร confirmed แล้ว / อะไรยัง unconfirmed — 1 ประโยค]
Comment ระบบ: [thesis ตัวไหนเปลี่ยนหรือไม่ + ระบบควรทำอะไร] | Confidence XX% | Action: Do Nothing / [action เดียว]

🎯 สิ่งที่จะทำให้เปลี่ยนใจ
   • [trigger 1]
   • [trigger 2]
   • [trigger 3]
```

**Token target:** 700–900 tokens | อ่านจบ 3 นาที

**เรียก `indy`** (background) ถ้า Thesis Check (ข้อ 3) มีตัวไหน Improved/Weakened — เขียน atom entry เข้า `knowledge/[TICKER].md` สรุปสิ่งที่เปลี่ยนจาก Close Brief วันนี้ ถ้า "No material changes" ทั้งหมด ไม่ต้องเรียก

---

## Top-up Mode (`/daily-brief topup [จำนวน]`)

```
1. อ่าน portfolio.md (ไม่ต้อง search)
2. Fetch ราคา Holdings + Top Pick ทั้งหมด
3. คัดกรอง:
   - Size Up (แก้ 2026-09-04 — fair-value-based แทน cost-basis): ราคาปัจจุบันอยู่ในหรือต่ำกว่า Entry Zone ตาม fair value ล่าสุด (MS/GuruFocus จาก /brief ล่าสุด) + thesis ✅ หรือ Improved + kill buffer >10% — ดูเหตุผลเต็มใน portfolio.md Cash Reserve section
   - เข้าใหม่: Watchlist ที่ราคาอยู่ใน entry zone **และ Layer 4 Action ล่าสุดจาก `/brief` ต้องเป็น 🟢 Buy เต็มรูปแบบเท่านั้น (2026-08-04)** — Starter Position/Watch/Provisional/มี Second Opinion flag ค้าง **ไม่นับเป็นตัวเลือก "เข้าใหม่" อีกต่อไป** ต่อให้ราคาจะอยู่ใน entry zone ก็ตาม — **เช็ค Holdings Cap ≤5 ตัวก่อนเสมอ** นับจำนวน ticker ใน Holdings table ปัจจุบัน ถ้าเต็ม 5 แล้ว → ห้ามแนะนำ "เข้าใหม่" เว้นแต่ตัวใหม่เป็น Buy เต็มรูปแบบและ conviction สูงกว่าตัวที่แย่สุดใน 5 ตัวเดิมชัดเจน (ถ้าเข้าเงื่อนไขนี้ ให้ระบุด้วยว่าแนะนำสลับตัวไหนออก) — ถ้าไม่มีตัวไหนเป็น Buy เต็มรูปแบบเลย → เอนไปทาง Size Up ตัวเดิม (ที่ยัง Buy/Starter thesis ✅) หรือถือเงินสดรอ ไม่ต้องฝืนหาตัวเข้าใหม่
4. **Concentration Risk Check** (เฉพาะ Size Up ของ ticker ที่ถืออยู่แล้ว) — คำนวณ % ของพอร์ตรวมที่ ticker นั้นจะกลายเป็นหลัง top-up นี้ ถ้าเกิน 40% ให้เติม "⚠️ Concentration สูง — จะเป็น ~X% ของพอร์ต" ต่อท้ายคำแนะนำ (ไม่ใช่ Avoid อัตโนมัติ แค่เตือน เพราะ style นี้ยอมรับ concentration สูง)
5. ตอบ:
```

```
💰 Top-up แนะนำ — $[จำนวน]

[TICKER]  $XXX | [เหตุผล 1 ประโยค] | Action: [%] [⚠️ Concentration สูง ถ้าเข้าเงื่อนไข]
[TICKER]  $XXX | [เหตุผล 1 ประโยค] | Action: [%]

❓ Thesis ผิดได้ถ้า: [เหตุผลอันดับ 1 ของตัวที่แนะนำ]
```

ไม่ save ไฟล์ — ตอบใน chat อย่างเดียว

---

## Spot Brief (`/daily-brief TICKER`)

```
1. Fetch ราคา + WebSearch news 48 ชม.
2. ตรวจ 4 Layer (ถ้าตัวใหม่ — ดู company-brief SKILL)
3. ตอบ:
```

```
[TICKER] — [ชื่อบริษัท]
ราคา: $XXX | Moat: Wide/Narrow/None
Thesis: [2 ประโยค]
Action: 🟢 Buy / 🟡 Starter / 🟠 Watch / 🔴 Avoid
❓ ผิดได้ถ้า: [เหตุผลอันดับ 1]
```

---

## กฎ

- ข่าวที่ไม่เปลี่ยน Thesis → ไม่ใส่
- Search เฉพาะ: earnings วันนี้ หรือ ราคาเปลี่ยน >3%
- ตัวที่เงียบ → แสดงแค่ราคา + ✅
- ทุก recommendation ต้องมี "❓ Thesis ผิดได้ถ้า"
- ห้ามแต่งข้อมูล — ถ้าหาไม่ได้บอกตรงๆ
