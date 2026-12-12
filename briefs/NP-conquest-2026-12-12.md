# 💰 Conquest DCF: NP — 2026-12-12
*Independent bottom-up 2-stage DCF (Claude-only, ไม่อิงตัวเลข fair value จากแหล่งอื่น) — ใช้ raw fundamentals จาก briefs/NP-2026-12-12.md*

## Assumptions
- **Base FCF: ~$84.7M (ประมาณการ)** = FCF margin 9M ~43% (op CF $69.3M − capex $3.2M = $66.1M ÷ rev 9M $153.2M) × TTM revenue $197.0M. TTM FCF จริงไม่มีในไฟล์ จึงประมาณจาก margin 9M (ไม่ใช่ตัวเลขที่รายงานโดยบริษัท)
- **Growth fade (FCF โตตาม revenue, margin คงที่):** ปี1 17% → ปี2 15% → ปี3 12% → ปี4 9% → ปี5 6%
  - เหตุผล: ปี1 = guide 2027 revenue ~$238M (+17%) [รอง: Finviz, ยังไม่ยืนยัน primary] ลดจาก +34% ปัจจุบัน; ปีถัดไปลดหลั่นเพราะ retention ลด ~89%, premium/policy โตแค่ ~2%, niche ตลาดเล็กที่ NFIP ยังเป็นรายใหญ่, mean-reversion ของธุรกิจโตเร็ว ไม่ได้ใส่ upside จาก housing recovery/M&A
- **Terminal growth: 3.0%** (ค่อนข้างสูงเพราะ asset-light/ผู้นำ niche แต่ moat ยังไม่ confirm จึงไม่เกิน 3%)
- **WACC: 11.0%** = risk-free 5.0% (10Y ~5.01% ปิด 2026-12-08 [TradingEconomics/stockmarketwatch via WebSearch; ไม่ได้ค่า 12-11 เป๊ะ]) + beta 1.2 × ERP 5.0% = cost of equity 11.0%
  - **beta 1.2 = ค่าประมาณ**: Yahoo ไม่มี 5Y beta (IPO ต.ค. 2025), TradingView 1Y beta 1.16 (ไม่ชัดวันที่), Fox Business 0.03 (float บาง ไม่น่าเชื่อถือ) — หนี้ ~5% ของ capital จึงใช้ cost of equity เป็น WACC ตรงๆ
- Diluted shares: 146.4M [release Q3'26] (ใช้ diluted ตามที่ระบุ ไม่ใช่ basic 137–138M)
- Net debt: $197.6M (revolver $215.0M − cash $17.4M, ไม่รวม fiduciary cash)

## DCF Calculation (base: WACC 11.0%, g 3.0%) — หน่วย $M
| ปี | FCF | PV |
|---|---|---|
| 1 | 99.1 | 89.3 |
| 2 | 114.0 | 92.5 |
| 3 | 127.6 | 93.3 |
| 4 | 139.1 | 91.6 |
| 5 | 147.5 | 87.5 |

- PV Stage 1 = $454.3M
- Terminal value = 147.5 × 1.03 ÷ (0.11 − 0.03) = $1,898.7M → PV $1,126.8M
- Enterprise Value = $1,581.1M; − net debt $197.6M = Equity $1,383.5M
- ÷ 146.4M diluted = **$9.45/หุ้น**

## Fair Value
- Bear (WACC 12.0%, g 2.5%): **$7.84**
- **Base (WACC 11.0%, g 3.0%): $9.45**
- Bull (WACC 10.0%, g 3.5%): **$11.80**
- หมายเหตุ sensitivity: FCF base นี้ **ไม่หัก SBC** (SBC TTM ~$21M ถูก add back ใน op CF) — ถ้าหัก SBC ออก (base FCF ~$63.7M) base จะเหลือ ~$6.77

## เทียบราคาปัจจุบัน $27.07 (ปิด 2026-12-11)
🔴 **Expensive** — ราคาสูงกว่า Base FV ~+186% (หรือ FV ต่ำกว่าราคา −65%). แม้ Bull case $11.80 ก็ยังต่ำกว่าราคา −56%
ราคาตลาดสะท้อน multiple ~19x sales / fwd P/E ~73 ซึ่งต้องการ growth สูงเกินกว่า fade นี้มาก (ตลาดเกือบแน่ใจว่าคาด growth ยาวและ margin สูงต่อเนื่องเกิน 5 ปี)

## เทียบกับ Morningstar/GuruFocus
- Morningstar FV: ไม่มีตัวเลข (ค้นแล้ว paywall) — ไม่มีให้เทียบ
- GuruFocus GF Value: ไม่มีตัวเลขในไฟล์ (มีแค่ Moat Score 4)
- Analyst PT $30–$39 เฉลี่ย $34.40 [Benzinga snippet ไม่ระบุวัน] — ไม่ใช้ใน conquest; ไกลจาก conquest มาก
- **สรุป:** NP เป็น single-source (conquest เท่านั้น) — ไม่มี 2-ใน-3. DCF ชี้ว่าราคาปัจจุบันต้องการ growth/margin ยั่งยืนกว่า fade 17%→6% มาก; ผลสูงอ่อนไหวต่อ base FCF (ประมาณการ) และ beta (ประมาณการ) แต่ทุกสถานการณ์ในช่วงที่ทดสอบยังต่ำกว่าราคา >55%
