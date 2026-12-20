# 💰 Conquest DCF: GKOS — 2026-12-20
*Independent bottom-up 2-stage DCF (Claude-only, ไม่อิงตัวเลข fair value จากแหล่งอื่น) — ใช้ raw fundamentals จาก briefs/GKOS-2026-12-20.md เท่านั้น. อัปเดตจาก conquest 2026-10-31 (ไม่มีงบไตรมาสใหม่ตั้งแต่นั้น — เปลี่ยนแค่ rf, จำนวนหุ้น, timing และราคา)*

## Assumptions
- **Base:** ยังไม่มี FCF TTM เต็มปีที่ใช้ได้ (9M'26 FCF +$32.1M; Q3 +$36.5M = 17.3% ไตรมาสเดียว [หลัก 10-Q]) -> **ใช้ revenue-driven DCF**: FY26 guide mid $780M -> FY27 guide $1.0B (reiterate 8-K 2026-12-10 [หลัก]) แล้ว fade; FCF = Revenue x FCF margin ramp
- **Growth fade (ปี1 = FY27):** +28% (guide) $1,000M -> +22% $1,220M -> +18% $1,440M -> +14% $1,641M -> +10% $1,805M
  - เหตุผล: Q3 +58% บางส่วนมาจาก Epioxa launch (ฐานต่ำ) และ iDose ramp; FY27 guide เองก็ชะลอเหลือ +28%; LCD final (มีผล 2027-01-24) มีเงื่อนไข step-therapy (ยาหยอด >=2 ตัว + SLT ล้มเหลว) จำกัดกลุ่มผู้ป่วย; Alcon แข่ง MIGS; Intl Glaucoma โตแค่ +13%; mean-reversion ปกติของธุรกิจโตเร็ว. FY31 revenue ~$1.8B = ~2.3x FY26 (CAGR FY26-31 ~18%)
- **FCF margin ramp (ประมาณการของ conquest ไม่ใช่ guidance):** 15% -> 20% -> 24% -> 27% -> 28%. เหตุผล: Q3 17.3% แต่ 9M แค่ ~5.9%; GM 85% GAAP / 88% adj. ให้ operating leverage สูง แต่บริษัทยังลงทุน R&D pipeline หนัก (iDose TRIO/TREX, Retina XR) และยังไม่มี trend FCF บวกหลายไตรมาส
- **FCF:** $150M / $244M / $346M / $443M / $505M
- **Terminal growth:** 3.0% (base) — สูงกว่ากลาง 2-3% เล็กน้อยเพราะ procedural pharma + re-administration (รายได้ซ้ำ) + ประชากรสูงอายุ; bear 2.5% / bull 3.5%
- **WACC:** 10.49% = rf 4.985% (10Y ^TNX ปิด 2026-12-18 [Yahoo, จาก briefs/ASML-2026-12-18.md]) + beta 1.1 x ERP 5%. **beta 1.1 = ประมาณการ (ไม่ได้ตรวจค่าจริง)** — medtech growth ปกติ ~1.0-1.3. Net cash ไม่มีหนี้ -> ใช้ cost of equity ตรง
- **Shares:** 59.20M (Webull totalShares [รอง]; outstanding 56.94M) — ใช้ 59.20M เป็นตัวแทน diluted (conservative); ไม่ได้ตรวจ diluted count ใน 10-Q
- **Net cash:** +$339.8M (30 ก.ย. 2026 [หลัก]) — ไม่หัก finance lease $66.9M (ค่าเช่าสะท้อนใน FCF แล้ว)
- **Discount timing:** t = 1.03, 2.03 ... 5.03 ปี (จาก 2026-12-20 ถึงสิ้น FY27...FY31)

## DCF Calculation (base, WACC 10.49%, g 3.0%)
| ปี | Revenue | Growth | FCF margin | FCF |
|---|---|---|---|---|
| FY27 | $1,000M | +28% | 15% | $150M |
| FY28 | $1,220M | +22% | 20% | $244M |
| FY29 | $1,440M | +18% | 24% | $346M |
| FY30 | $1,641M | +14% | 27% | $443M |
| FY31 | $1,805M | +10% | 28% | $505M |
- PV ของ FCF 5 ปี ≈ **$1,193M**
- Terminal value = $505M x 1.03 / (10.49% - 3.0%) ≈ **$6,956M**, PV ≈ **$4,212M**
- EV ≈ $5,405M + net cash $340M = Equity ≈ **$5,745M** / 59.20M = **$97.0**

## Fair Value
- Bear (WACC 11.49%, g 2.5%): **$82**
- **Base (WACC 10.49%, g 3.0%): $97**
- Bull (WACC 9.49%, g 3.5%): **$120**
- (ข้อมูลประกอบ — operating-bull scenario: growth 28/25/22/18/15% -> FY31 $2.07B, margin 17->35%: FV $134 ที่ base WACC, $167 ที่ bull WACC — ยังต่ำกว่าราคามาก)

## เทียบราคาปัจจุบัน $267.19 (ปิด 2026-12-18)
🔴 **Expensive** — ราคาสูงกว่า Base FV **+175%** (Base FV ต่ำกว่าราคา -64%); สูงกว่าแม้ Bull case +123% และ operating-bull ที่ bull WACC +60%

## Reverse DCF — ราคา $267.19 สะท้อนอะไร
EV ที่ตลาดให้ ≈ $267.19 x 59.20M - $339.8M ≈ **$15.48B** (≈ 15.5x FY27 guide sales)
- **ใช้ growth fade ของ base เท่าเดิม:** ต่อให้ terminal FCF margin 70% ก็ได้ EV แค่ ~$12.8B -> ราคาปัจจุบัน **อธิบายด้วย margin อย่างเดียวไม่ได้** ต้องโตเร็วกว่า base มาก
- **ล็อก FY27 = $1.0B แล้วแก้หา growth FY28-31 (ที่ WACC 10.49%, g 3%):**
  | Terminal FCF margin (FY31) | Growth/ปี FY28-31 ที่ต้องการ | Revenue FY31 | CAGR FY26-31 |
  |---|---|---|---|
  | 28% | ~54% | ~$5.6B | ~49% |
  | 35% | ~46% | ~$4.5B | ~42% |
  | 40% | ~41% | ~$3.9B | ~38% |
  | 45% | ~37% | ~$3.5B | ~35% |
- ที่ bull WACC 9.49% / g 3.5%: margin 35% -> ต้องโต ~37%/ปี (FY31 ~$3.5B, CAGR ~35%); margin 40% -> ~32%/ปี (FY31 ~$3.1B, CAGR ~31%)
- **สรุป implied:** $267 ต้องการ revenue CAGR **~31-42% ต่อเนื่อง 5 ปี** (FY31 revenue ~$3.1-4.5B = 4-6x FY26) **และ** FCF margin terminal **35-40%+** พร้อมกัน — ขณะที่ FY27 guide เองโตแค่ +28% และ FCF margin 9M'26 ~6%. เป็นไปได้ถ้า iDose (re-administration) + Retina XR + Epioxa สำเร็จหมด แต่เป็น bull case ที่ไม่มี margin of safety

## เทียบกับ Morningstar/GuruFocus
- Morningstar FV: **ไม่พบ** (brief 12-20 ค้นซ้ำแล้วไม่เจอ)
- GuruFocus GF Value $153.16 (2026-09-23, **stale** ก่อน beat+raise): conquest base $97 ต่ำกว่า ~37% — GF Value (regression จาก multiple ในอดีต) สูงกว่าเพราะ GKOS เคยซื้อขายที่ P/S สูงตลอด; conquest อิง FCF จริงซึ่งยังเพิ่งเริ่มบวก. ทั้งสองต่ำกว่าราคาปัจจุบันมาก
- (ไม่นับ: Simply Wall St consensus narrative $248.08 — ไม่อิสระ)
- **สรุป:** conquest เห็นทิศทางเดียวกับ GF Value (ราคาแพงกว่า fair value) และเข้มกว่า. ไม่มีแหล่งอิสระใดที่ให้ FV ใกล้ $267

## Confidence
- **ระดับ FV: ต่ำ-กลาง** — FCF base มีแค่ 1 ไตรมาสบวก, FCF margin ramp + beta เป็นประมาณการ, terminal value = ~78% ของ EV (อ่อนไหวสูงต่อ margin/growth ระยะยาว)
- **Bucket 🔴 Expensive: สูง** — Bull case ($120) และ operating-bull ที่ bull WACC ($167) ยังต่ำกว่าราคามาก; reverse DCF ต้องการ CAGR ~31-42% + margin 35-40% พร้อมกัน ซึ่งเกิน guidance ที่มีอยู่
- สิ่งที่จะทำให้ FV ขยับขึ้นมีนัย: Q4'26 FCF บวกต่อ (margin >20%), FY27 actual เกิน $1.0B, iDose ยอดหลัง LCD (มีผล 2027-01-24) โตแรง, Retina XR ได้ผลบวก
