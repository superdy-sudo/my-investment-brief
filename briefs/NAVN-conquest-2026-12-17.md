# 💰 Conquest DCF: NAVN — 2026-12-17
*Independent bottom-up 2-stage DCF (Claude-only, ไม่อิงตัวเลข fair value จากแหล่งอื่น) — single-source, บริษัทยังขาดทุน GAAP จึงอ่อนไหวต่อ assumption สูงมาก. อัปเดตจาก conquest 2026-10-09 ด้วยผล Q3 FY27 (รายงาน 2026-12-08)*

## Raw fundamentals ที่ใช้ (source)
- Revenue FY26 (จบ 2026-01-31) $702.3M; H1 FY27 $453.0M vs H1 FY26 $329.4M — SEC 10-K/10-Q (จาก conquest 2026-10-09)
- Revenue Q3 FY27 $273M (+40% YoY) ผ่าน Finviz/Benzinga/Panabee [รอง] — Q3 FY26 ≈ $195M (คำนวณ 273/1.40)
- **Revenue TTM ≈ $904M** (คำนวณ: 702.3 + 453.0 + 273 − 329.4 − 195 = 903.9; ตรวจซ้ำแล้ว) 
- Guidance FY27 revenue $963–965M (+37%), non-GAAP op income $100–101M; Q4 rev $237–239M (~+34%), Q4 non-GAAP op income $7.5–8.5M (~3%); FY28 preliminary: revenue โตกลาง-30s% [รอง: press release ผ่าน Benzinga/Finviz — ยังไม่ได้ยืนยัน 8-K/10-Q]
- FCF: 9M FY27 $8.6M (≈1% margin), Q3 ≈ −$1.3M [รอง/Panabee]
- SBC Q3 ≈ $40–41M (~15% ของ revenue) [รอง]
- Net cash ≈ $618M (cash+ST inv $760M − debt $142M ที่ 2026-10-31; debt ส่วนใหญ่เป็น warehouse debt)
- Shares 260.4M (Webull ต.ค. 2026 — **STALE** ไม่ได้อัปเดตหลัง Q3, ไม่รวม dilution options/RSU: unrecognized SBC RSU $333M + options $49M)
- ราคา $31.285 (price_check.py 2026-12-17)

## Assumptions
- Base revenue FY27E $964M (กลาง guidance) → growth fade ปี1 30% → 22% → 17% → 13% → ปี5 9%
  - เหตุผล: ปี1 ต่ำกว่า FY28 preliminary "กลาง-30s%" ของฝ่ายบริหาร (~35%) ประมาณ 5pt ตาม mean-reversion ของธุรกิจโตเร็ว + Q4 guide ชะลอเป็น ~+34%; TAM $185B (S-1, บริษัทประเมินเอง) ใหญ่ แต่คู่แข่ง BCD/Amex GBT/Concur/Brex/Ramp แรง. ปรับ ปี1 จาก 28% (ต.ค.) เป็น 30% เพราะ Q3 เร่งเป็น +40% และ signed GBV +72%
- FCF margin ก่อน SBC: 11% → 15% → 18% → 20% → 21% (เดิม 10/14/17/19/20; ปรับขึ้น 1pt เพราะ FY27 non-GAAP op guide ขึ้น $82–86M→$100M; แต่ 9M FCF จริงเพียง ~1% และ Q4 margin guide ~3% จึงไม่ปรับมากกว่านี้)
- หัก SBC เป็นต้นทุนจริง: 14% → 12% → 10% → 9% → 8% ของ revenue (Q3 อยู่ที่ ~15%) → margin สุทธิ −3% → 3% → 8% → 11% → 13%
- Terminal growth 3.0% (เหตุผลเดียวกับเดิม: software/payments โตเหนือ GDP ได้ระยะหนึ่ง)
- WACC 12.74% = rf 5.242% + beta 1.5 × ERP 5% — **rf คือค่า ^TNX ของ 2026-10-08 (stale ไม่ได้เช็คใหม่ 12-17) และ beta 1.5 เป็นค่าประมาณ** (IPO ใหม่ ไม่มี beta จริง); คงค่าเดิมเพื่อเทียบ apples-to-apples กับ conquest 10-09. net cash ไม่ต้องถ่วง debt weight
- Net cash $618M; shares 260.4M (stale)

## DCF Calculation (Base, $M)
| ปี | Revenue | FCF margin (หัก SBC) | FCF | PV @12.74% |
|---|---|---|---|---|
| 1 | 1,253 | −3% | −38 | −33 |
| 2 | 1,529 | 3% | 46 | 36 |
| 3 | 1,789 | 8% | 143 | 100 |
| 4 | 2,021 | 11% | 222 | 138 |
| 5 | 2,203 | 13% | 286 | 157 |
- PV stage 1 = $398M | Terminal value = 286 × 1.03 ÷ (12.74% − 3%) = $3,029M → PV $1,663M
- EV ≈ $2,061M + net cash $618M = Equity $2,679M ÷ 260.4M shares = $10.29

## Fair Value
- Bear case (WACC 13.74%, g 2.5%): **$9.11**
- **Base case: $10.29**
- Bull case (WACC 11.74%, g 3.5%): **$11.89**
- ข้อมูลอ้างอิงเท่านั้น (ไม่ใช่ base): ถ้า *ไม่หัก SBC* (FCF margin 11/15/18/20/21%) ≈ $16.65

## เทียบราคาปัจจุบัน $31.285 (2026-12-17)
🔴 Expensive — ราคาสูงกว่า Base FV ≈ +204% (สูงกว่า Bull $11.89 ≈ +163% และสูงกว่าแม้ไม่หัก SBC $16.65 ≈ +88%) — single-source, ห้ามฟันธงขาดเกินกว่า bucket
- เทียบ conquest 10-09: Base $8.86 → $10.29 (+16%) จาก revenue base สูงขึ้น + margin +1pt + net cash $528M→$618M; ราคาขึ้นจาก $23.08 → $31.285 (+36%) เร็วกว่า FV → ช่องว่างกว้างขึ้น (+160% → +204%)
- Morningstar: quant-only ไม่พบตัวเลข (⚪) | GuruFocus GF Value: ไม่มี (ขาดทุน GAAP)
- **สรุป:** ตลาดราคา growth + margin expansion ล่วงหน้ามากกว่า base อย่างมีนัยสำคัญ (ต้องได้ FCF margin หลัง SBC สูงกว่า 13% ที่ปี 5 และ/หรือโตเร็วกว่า fade นี้มาก) ตัวแปรหลักที่ขยับ FV: (1) SBC % revenue ปี 5 (หัก vs ไม่หัก ≈ +$6.4/หุ้น), (2) FCF margin terminal, (3) WACC/beta (ประมาณ), (4) share count stale/dilution
