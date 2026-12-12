# 💰 Conquest DCF: TARS — 2026-12-12
*Independent bottom-up 2-stage DCF (Claude-only, ไม่อิงตัวเลข fair value จากแหล่งอื่น) — single-source case: ไม่มี Morningstar/GuruFocus ที่ใช้ได้*

## Assumptions
- **Base FCF:** FCF จริง 1H26 = ~$26.7M (margin 7.9%) น้อยเกินไปที่จะเป็นฐาน DCF แบบ FCF ตรงๆ (บริษัทเพิ่งพลิกเป็นบวก) จึงใช้ **revenue-driven**: base revenue FY26E ≈ **$745M** (guidance XDEMVY $715-730M [รอง: Vision Monday ยังไม่ยืนยัน 8-K] + license ~$17M [อนุมาน]) แล้วคูณ FCF margin ramp
- **Revenue growth fade (ปี1=2027 → ปี5=2031):** 35% → 28% → 20% → 14% → 9%
  เหตุผล: Q3'26 โต +64% / FY26 ~+70% แต่ฐานใหญ่ขึ้น, single-product (TAM/penetration ยังไม่ยืนยัน), มีคู่แข่ง/ความเสี่ยง patent, mean-reversion ของธุรกิจ launch เร็ว; pipeline (TP-04/05, IRX-101, gildeuretinol) ไม่นับเป็น upside (ผลปี 2027-2029)
- **FCF margin ramp:** 10% → 15% → 20% → 24% → 26% — เหตุผล: GM ~93% แต่ SG&A $168M/ไตรมาส (86% ของ rev) ต้องเกิด operating leverage; เพดาน 26% ตั้งต่ำกว่าระดับ specialty pharma ที่โตเต็มที่ (~30%+) เผื่อ R&D จาก pipeline ใหม่และต้นทุน Pharmakon
- **Terminal growth:** 2.0% (ต่ำกว่าปกติ 2-3% เล็กน้อย เพราะ single-product ความเสี่ยง patent cliff / ยังไม่ยืนยัน durability)
- **WACC:** 11.0% = risk-free ~4.3% (ประมาณ ไม่ได้ดึงค่าวันนี้) + beta ~1.3 (**ประมาณ** สำหรับ small-cap biotech/specialty pharma ไม่ได้ดึงจริง) × ERP 5.0% = 10.8% ปัดขึ้น 11% (หนี้เล็ก $72.9M จึงใช้ cost of equity)
- **Shares:** basic 49.30M [8-K] + ~5% เผื่อ options/RSU/dilution = **~51.8M** (ประมาณ)
- **Net cash:** cash+securities $309.6M − debt $72.9M − contingent consideration $85.7M = **~$151.0M** [อนุมาน; หัก contingent เพื่อ conservative]

## DCF Calculation (Base: WACC 11%, g 2%)
| ปี | Revenue ($M) | FCF margin | FCF ($M) | DF | PV ($M) |
|---|---|---|---|---|---|
| 1 (2027) | 1,005.8 | 10% | 100.6 | 1.110 | 90.6 |
| 2 | 1,287.4 | 15% | 193.1 | 1.232 | 156.7 |
| 3 | 1,544.9 | 20% | 309.0 | 1.368 | 225.9 |
| 4 | 1,761.2 | 24% | 422.7 | 1.518 | 278.4 |
| 5 | 1,919.7 | 26% | 499.1 | 1.685 | 296.2 |

- PV Stage 1 = $1,047.8M
- Terminal value = 499.1 × 1.02 ÷ (0.11 − 0.02) = $5,656M → PV = $3,357M (≈76% ของ EV — อ่อนไหวต่อ terminal assumption มาก)
- EV = $4,405M | + net cash $151M → Equity = $4,556M | ÷ 51.8M shares

## Fair Value
- Bear (WACC 12%, g 1.5%): **~$75**
- **Base (WACC 11%, g 2%): ~$88**
- Bull (WACC 10%, g 2.5%): **~$106**

## เทียบราคาปัจจุบัน $75.08 (ปิด 2026-12-11)
🟡 **Fair** — ราคาต่ำกว่า Base FV ~14.6% (อยู่ใน ±20%); ราคา ≈ Bear case พอดี

## เทียบกับ Morningstar/GuruFocus
- Morningstar FV: ไม่มี (ไม่มี analyst coverage)
- GuruFocus GF Value: stale ใช้ไม่ได้
- **สรุป:** single-source — conquest ไม่มีแหล่งเทียบอิสระ; (reference เท่านั้น ไม่ใช่ FV: SWS consensus ~$99.5 อยู่ระหว่าง Base กับ Bull) ความมั่นใจต่ำ-ปานกลาง เพราะ FCF base เล็กมาก ผลขึ้นกับสมมติฐาน margin ramp (ยังไม่พิสูจน์) และ TV ~76% ของ EV; beta/risk-free/diluted shares เป็นค่าประมาณ
