# 💰 Conquest DCF: BAM — 2026-12-16
*Independent bottom-up 2-stage DCF (Claude-only, ไม่อิงตัวเลข fair value จากแหล่งอื่น — ไม่ได้อ่าน FV ของ Morningstar/GuruFocus มาคำนวณ)*

## Cash-flow proxy
ใช้ **Distributable Earnings (DE) per share** (levered-to-equity แล้ว) คิดลดด้วย cost of equity ตรงๆ; FRE ใช้ cross-check เท่านั้น (วิธีเดียวกับรอบ 2026-09-04)

## Assumptions
- **Base DE/share (LTM):** $1.839 = LTM DE $2,939M ÷ 1,597.9M shares (LTM DE +14% YoY; Q3'26 DE $763M +15% YoY) [SEC 8-K 2026-11-06 Ex.99.1 ตาม brief 12-16; shares = Webull totalShares [รอง]]
- **Growth fade:** ปี1 15% → ปี2 12% → ปี3 9% → ปี4 6% → ปี5 4% (คงเดิมจากรอบก่อนเพื่อแยกผลของตัวแปรอื่น) เหตุผล: เริ่มจาก run-rate DE ล่าสุด (+15%), FBC โต +13% (ชะลอลงจากนิยามเดิม), FRE ชะลอ Q2 +20% → Q3 +15%, base ใหญ่ขึ้น, คู่แข่ง megafund แย่ง deal flow, DE มี realized-carry cyclicality
- **Terminal growth:** 3% (long-run GDP + inflation; ไม่ใส่ premium เพราะ DE มี cyclical component)
- **Cost of equity:** 11.38% = risk-free 4.88% + beta 1.3 × ERP 5%
  - 10Y UST 4.88% = ปิด 12-11-2026 [Advisor Perspectives]; 12-14 intraday 4.891%; ปิด 12-15 หาไม่เจอ -> ใช้ 4.88%
  - Beta 1.3 = ประมาณ (ช่วงที่หาได้: Yahoo 5Y 1.25, Google Finance 1.27, Motley Fool NYSE 1.24; TradingView 1-yr 1.67) คงค่าเดิม 1.3 เป็นขอบ conservative ของกลุ่ม 1.24-1.27
  - ERP 5% = มาตรฐานตลาด
- **Net debt:** corporate borrowings $3,466M − cash $688M = $2,778M ≈ $1.74/share [SEC 8-K Q3'26 ตาม brief] (รอบก่อน ~$1.4B / $0.86 ต่อหุ้น)

## DCF Calculation (Base)
| ปี | Growth | DE/share | PV factor @11.38% | PV |
|---|---|---|---|---|
| 1 | 15% | $2.115 | 0.898 | $1.90 |
| 2 | 12% | $2.369 | 0.806 | $1.91 |
| 3 | 9% | $2.582 | 0.724 | $1.87 |
| 4 | 6% | $2.737 | 0.650 | $1.78 |
| 5 | 4% | $2.847 | 0.583 | $1.66 |

- PV Stage 1 = **$9.12**
- Terminal value = 2.847 × 1.03 ÷ (0.1138 − 0.03) = $35.0 → PV = **$20.41**
- Equity value/share ก่อนหักหนี้ = $29.53
- หัก net debt $1.74 -> **$27.79/share**

## Fair Value
- Bear (Ke 12.38%, g 2.5%): **$23.6**
- **Base: $27.8**
- Bull (Ke 10.38%, g 3.5%): **$33.8**
- Sensitivity เพิ่ม: ถ้า growth fade เร็วขึ้น (18/15/12/8/5%) ที่ Ke 11.38%, g 3% -> $30.8

## เทียบราคาปัจจุบัน $49.16 (ปิด 12-15-2026)
🔴 **Expensive** — ราคาสูงกว่า Base FV **+76.9%** (สูงกว่า Bull case ที่ $33.8 อยู่ +45.6%; สูงกว่าแม้ fade เร็วขึ้นที่ $30.8)

## อะไรเปลี่ยนจากรอบ 2026-09-04 (FV $27.7 @ ราคา $50.29)
| ตัวแปร | 09-04 | 12-16 | ผล |
|---|---|---|---|
| Base DE/share | $1.75 | $1.839 (LTM DE $2.8B -> $2.939B) | ขึ้น |
| Risk-free (10Y) | 4.75% | 4.88% | Ke 11.25% -> 11.38% (ลด FV) |
| Beta / ERP | 1.3 / 5% | 1.3 / 5% | เท่าเดิม |
| Growth fade / g | 15/12/9/6/4, 3% | เท่าเดิม | - |
| Net debt/share | ~$0.86 | ~$1.74 (หนี้เพิ่ม ~$1.0B ใน 9 เดือน) | ลด FV ~ $0.9 |
| **FV base** | $27.7 | $27.8 | ทรงตัว: DE โตหนุน (+) หักล้างกับ Ke สูงขึ้นและหนี้เพิ่ม (-) |
| ราคา | $50.29 | $49.16 | ส่วนต่างจาก FV +81.6% -> +76.9% |

หมายเหตุ: หัก net debt ทั้งที่ DE/share เป็น levered metric อยู่แล้ว — เป็นการ conservative ซ้ำเล็กน้อย (วิธีเดียวกับรอบก่อน เพื่อเปรียบเทียบได้)

## ข้อจำกัด
- ไม่มีงบใหม่ตั้งแต่ Q3 (11-06) -> ตัวเลข fundamental เท่าเดิมกับ brief 12-16; 10Y ปิด 12-15 หาไม่ได้ (ใช้ 12-11)
- Beta เป็นค่าประมาณ; DCF อ่อนไหวต่อ Ke มาก (±1% = ราว -$4.2 / +$6.0)
- Methodology นี้มี bias เชิงระบบไปทาง Expensive (รอบก่อนบันทึกไว้ 10/11 ครั้ง) — อ่านเป็น "มุมมองที่เข้มที่สุด" ไม่ใช่คำตัดสินเดี่ยว
- ไม่ได้เทียบ Morningstar/GuruFocus ในไฟล์นี้ตามคำสั่ง (ให้ผู้เรียกเทียบเอง)
