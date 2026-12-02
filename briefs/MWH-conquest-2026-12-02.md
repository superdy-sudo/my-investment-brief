# 💰 Conquest DCF: MWH (SOLV Energy) — 2026-12-02
*Independent bottom-up 2-stage DCF (Claude-only, ไม่อิงตัวเลข fair value จากแหล่งอื่น; ไม่ได้ใช้ Simply Wall St DCF / analyst target ใน brief)*

## Assumptions
- Base: revenue FY2026E ~$4,075M (midpoint guidance $4.03-4.12B, 8-K 2026-11-12). Base FCF FY26E ≈ 5.5% x 4,075 = ~$224M
  - เหตุผล FCF margin 5.5%: 9M'26 จริง 5.2% (~$150.3M), 9M'25 6.5%, Q3 เดี่ยว 9.7% แต่ H1 เพียง 1.8% และ receivables/working capital พองขึ้น (แหล่งรอง) → ใช้ค่ากลางเชิงอนุรักษ์ ไม่ extrapolate Q3
  - EPC capex เบา FCF margin ถูกจำกัดด้วย Adj EBITDA margin ~13% และ working capital ที่โตตามรายได้
- Revenue growth fade: ปี1 25% → ปี2 18% → ปี3 13% → ปี4 9% → ปี5 6% (เหตุผล: FY26 โต ~+65-69% มี M&A ปน, backlog $9.2B/RPO EPC รับรู้ 12-18 เดือน ช่วยปี1; หลังปี 2028 ขึ้นกับ ITC/policy/tariff, EPC cyclical และ mean-reversion ของธุรกิจโตเร็ว)
- FCF margin คงที่ 5.5% (Base) — ไม่ให้ margin ขยายเพราะ Adj EBITDA margin YoY ลด (16.1%→13.9%) และ guide Q4 implied ต่ำกว่า Q3
- Terminal growth: 3.0% (Base) — ปลายบนของช่วงปกติ เพราะ O&M >24 GW เป็น recurring base; แต่ moat ไม่ชัด จึงไม่สูงกว่านี้
- WACC: 11.7% = risk-free 4.2% [ประมาณ ไม่ได้ดึงค่าจริงรอบนี้] + beta 1.5 [ประมาณ: IPO Feb 2026 ยังไม่มี beta ที่เชื่อถือ, EPC cyclical, ผันผวนสูง] x ERP 5.0%; net cash มาก/ไม่มี term debt จึงใช้ cost of equity ตรงๆ
- Shares: 202.39M (Class A 131.07M + Class B 71.33M, 30 ก.ย. 2026, 10-Q; ไม่รวม dilution จาก equity awards ที่ไม่ทราบ)
- Net cash: +$399.4M (cash $422.1M − equipment financing $22.7M, term debt $0; ไม่นับ lease; ยังไม่หัก ~$36M ซื้อ ASB 10-30)
- ข้อจำกัด: ไม่ได้ปรับ non-controlling interest (Class B/ Up-C: หุ้น 202.39M รวม Class B แล้ว จึงสอดคล้อง); ไม่มีตัวเลข FCF TTM เป๊ะ (ใช้ 9M + margin)

## DCF Calculation (Base, $M)
| ปี | Revenue | FCF (5.5%) |
|---|---|---|
| FY26E | 4,075 | ~224 |
| 1 | 5,094 | 280 |
| 2 | 6,011 | 331 |
| 3 | 6,793 | 374 |
| 4 | 7,404 | 407 |
| 5 | 7,848 | 432 |

- PV ของ FCF ปี 1-5 (WACC 11.7%): ~$1,294M
- Terminal value = 432 x 1.03 / (0.117 − 0.03) ≈ $5,110M → PV ~$2,939M (~69% ของ EV)
- EV ≈ $4,232M; + net cash $399.4M = Equity ~$4,632M; ÷ 202.39M = **$22.88**

## Fair Value
| Case | WACC | TG | FCF margin | FV/share |
|---|---|---|---|---|
| Bear | 12.7% | 2.5% | 5.0% | $18.35 |
| **Base** | 11.7% | 3.0% | 5.5% | **$22.88** |
| Bull | 10.7% | 3.5% | 6.0% | $29.25 |

(Bear/Bull ปรับ WACC ±1%, TG ±0.5%, และ FCF margin ±0.5pt พร้อมกัน — range จึงกว้างโดยตั้งใจ)

## เทียบราคาปัจจุบัน $30.465
🔴 Expensive — ราคาสูงกว่า Base FV +33.2% (Base FV ต่ำกว่าราคา −24.9%); ราคาปัจจุบันสูงกว่าแม้แต่ Bull case ($29.25) ~+4%

## เทียบกับ Morningstar/GuruFocus
- Morningstar FV: ไม่มี (quantitative rating ไม่มี FV/moat analyst) ; GF Value: ไม่มี → เทียบไม่ได้
- ข้อมูลประกอบที่ไม่ได้ใช้คำนวณ: ตัวเลขภายนอกใน brief (Simply Wall St DCF $37.89, analyst target ~$45) สูงกว่า conquest มาก — ต่างที่ assumption (margin/WACC) ไม่ได้ตรวจสอบ
- **สรุป:** conquest เป็นแหล่งเดียวที่คำนวณได้; ผลชี้แพงเมื่อ FCF margin คงที่ ~5.5% และ WACC ~11.7% ราคาปัจจุบันรับรู้ upside (margin ขยาย / โตเร็วกว่า fade นี้) ไปแล้ว

## ความมั่นใจ: ต่ำ-ปานกลาง
- Terminal value ~69% ของ EV; WACC และ beta เป็นค่าประมาณ; FCF margin ผันผวนมาก (1.8%-9.7% รายไตรมาส/ครึ่งปี); รายได้มี M&A ปน; material weakness (แหล่งรอง)
- Sensitivity: ถ้า FCF margin 7% (Q3-like บางส่วน) ที่ WACC 11.7% FV จะอยู่ราว $28-29 (ประมาณจากสัดส่วน FCF; ยังต่ำกว่าราคา)
