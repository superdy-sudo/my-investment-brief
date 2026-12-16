# Conquest DCF: GWRE — 2026-12-16
*Independent bottom-up 2-stage DCF (Claude-only, คำนวณเองจาก raw fundamentals ไม่อิง fair value ของแหล่งอื่น)*

## Raw fundamentals (FY26 = ปีงบสิ้น 31 ก.ค. 2026)
แหล่ง: SEC 8-K Ex.99.1 earnings release 2026-09-03 (sec.gov/Archives/edgar/data/0001528396/000152839626000039/gwreex991earningsrelease73.htm) + brief Q1 FY27 (2026-12-03) ใน briefs/GWRE-2026-12-16.md
- Revenue FY26: $1,475.4M (+23%) [verified]
- OCF FY26: $389.7M; capex PP&E $12.1M + capitalized software $19.0M → **FCF FY26 $358.7M** [verified, คำนวณตามนิยามบริษัท]
- Cash+investments 31 ก.ค. 2026: $1,215.3M; Q1 FY27 (31 ต.ค.): $1,128.7M [verified]
- Convertible senior notes (carrying) 31 ก.ค. 2026: $678.1M [verified]; principal ไม่ระบุใน release [อนุมาน ใกล้เคียง carrying]
- Diluted weighted avg shares FY26: 85.4M (release หน้านี้) [verified] — shares outstanding จริงไม่ได้อ่านจาก 10-K; Webull mkt cap $10.72B ที่ $129.76 ชี้ ~82.6M [อนุมาน] → ใช้ 85.4M (conservative, สอดคล้อง diluted)
- FY27 guide (ล่าสุด Q1, 12-03): OCF $339–359M, revenue $1,698–1,718M, ARR $1,450–1,460M [จาก brief, รอง]
- **ข้อสังเกต:** release เดือน ก.ย. ให้ guide FY27 OCF $445–465M; guide ใหม่ $339–359M ต่ำลง ~$106M — ไม่ได้ตรวจสาเหตุ (อาจเกี่ยวกับ hyperexponential/timing ภาษี/การจ่าย) — ผลลัพธ์ DCF อ่อนไหวต่อจุดนี้มาก

## Assumptions
- Base FCF (ปี 1 = FY27E): OCF กลาง $349M − capex ~$31M (เท่า FY26) = **$318M** [อนุมานส่วน capex]. ใช้ FY figure ไม่ใช่ Q1 (Q1 FCF ติดลบตามฤดูกาล −$83.2M)
- Fade FCF growth: ปี1 = guide $318M → ปี2 +22% → ปี3 +18% → ปี4 +14% → ปี5 +10% (FCF $318 / 388 / 458 / 522 / 574M). เหตุผล: ARR โต ~19% cc และ guide FY27 ARR +17% ประมาณ → FCF ฟื้นจากปีที่ guide ลดแล้วค่อย fade ตาม TAM P&C core-system ที่โตช้าลง + margin ขยายจาก subscription mix; ปี 5 ยัง 10% เพราะ recurring + switching costs
- Terminal growth 3.0% (บน; เหตุผล: moat switching cost + pricing power แต่ไม่เกิน nominal GDP)
- WACC 10.0% = Rf ~4.3% [อนุมาน ไม่ได้เช็ค 10Y วันนี้] + beta ~1.2 [อนุมาน ไม่ได้ดึงจริง] × ERP 5% = 10.3% ปัดเป็น 10%. หนี้ ~6% ของ EV ผลกระทบน้อย ใช้ cost of equity
- Net cash: cash $1,128.7M (31 ต.ค.) − converts ~$680M ≈ **+$449M** [อนุมาน; ไม่รวมการจ่ายซื้อ hyperexponential ที่คาดปิด ธ.ค.]
- Shares: 85.4M

## DCF Calculation (Base, $M)
| ปี | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| FCF | 318 | 388 | 458 | 522 | 574 |
- PV ของ FCF ปี 1-5 = $1,667M
- Terminal value = 574 × 1.03 ÷ (0.10 − 0.03) = $8,447M → PV = $5,245M (**76% ของ EV**)
- EV = $6,912M; + net cash $449M = Equity $7,361M ÷ 85.4M = **$86.2/หุ้น**

## Fair Value
- Bear (WACC 11%, g 2.5%): **$72.3** (fade ช้าลง 15/12/9/7% → $62.4)
- **Base (WACC 10%, g 3%): $86.2**
- Bull (WACC 9%, g 3.5%): **$107.6** (fade เร็วขึ้น 25/21/17/13% → $117.5)

Sensitivity ($/หุ้น, fade base):
| WACC \ g | 2.5% | 3.0% | 3.5% |
|---|---|---|---|
| 9.0% | 94.2 | 100.3 | 107.6 |
| 9.5% | 87.6 | 92.7 | 98.7 |
| 10.0% | 81.8 | **86.2** | 91.2 |
| 10.5% | 76.8 | 80.5 | 84.8 |
| 11.0% | 72.3 | 75.6 | 79.3 |

Stress เพิ่ม: หัก SBC ~$150M [อนุมาน — non-GAAP op inc $339.9M vs GAAP $149.9M FY26 ห่าง ~$190M] ออกจาก FCF → Base ≈ $48 (FCF ตามนิยามบริษัทบวก SBC กลับ จึงเป็น upside-biased)

## เทียบราคาปัจจุบัน $129.76
**🔴 Expensive** — ราคาสูงกว่า Base FV $86.2 ราว **+50.5%** (Base FV ต่ำกว่าราคา −33.6%) | สูงกว่า Bull $107.6 ถึง +20.6% → แม้ Bull ก็ยังไม่ถึงราคา
(ราคา ณ 12-16 intraday จาก brief [Yahoo])

## เทียบ Morningstar/GuruFocus (stale ทั้งคู่ ตาม brief)
- Morningstar $220 (ก่อนงบ Q4 FY26, stale) — ห่าง +155% จาก conquest; Morningstar ใช้ growth/margin ระยะยาวสูงกว่ามากและ WACC ต่ำกว่า
- GuruFocus GF Value $205.18 (ไม่ระบุวัน, stale) — ห่าง +138%; backward multiple regression อิง P/S/P/E ย้อนหลังที่สูง
- **สรุป:** conquest ไม่เห็นด้วยกับทั้งสองฝั่ง และต่ำกว่าอย่างมีนัยสำคัญ ราคาตลาด $129.76 อยู่ระหว่าง conquest กับ MS/GF → ชี้ว่า DCF ของเราเข้มกว่า (guide OCF ถูกลด + SBC)

## Limitations
- ไม่ได้อ่าน 10-K ตัวเต็ม: share count ปัจจุบัน, principal/conversion price ของ converts (อาจ dilute ถ้า in-the-money ที่ราคานี้ — ยังไม่คิด if-converted) เป็น [อนุมาน]
- Rf, beta เป็นค่าประมาณ ไม่ได้ดึงจริง; WACC ±1% เปลี่ยน FV ราว ±$10-14
- TV = 76% ของ EV; ผลไวต่อ guide OCF FY27 ที่ลดลง (สาเหตุยังไม่ตรวจ) และ FCF ปีฐาน
- FCF ไม่หัก SBC (ดู stress) และไม่รวมผล hyperexponential (ARR +$85M, op income −$15M, ต้องจ่ายเงินสด)
- ไม่ใช่ buy/sell recommendation
