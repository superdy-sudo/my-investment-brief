# 💰 Conquest DCF: NTAP — 2026-12-02
*Independent bottom-up 2-stage DCF (Claude-only, ไม่อิงตัวเลข fair value จากแหล่งอื่น) — อัปเดตหลังงบ Q2 FY27 (ประกาศ 2026-12-01) | เทียบ conquest เดิม 2026-09-03*

## Assumptions
- **Base year FY27 revenue: $9.05B** (midpoint guidance ใหม่ $8.925-9.175B, brief NTAP-2026-12-02; เดิม $8.10B) — ใช้ guidance ไม่ใช่ extrapolate ไตรมาสเดียว
- **Base FCF FY27E ≈ $1,720M** (= $9.05B x FCF margin 19.0%)
  - ข้อมูลอ้างอิง: FCF Q2 FY27 $347M (margin 15.1%), Q1 FY27 $401M (NetApp press release/Finviz), FY26 FCF $1,869M, Q4 FY26 $900M (NetApp Q4 FY26 release ผ่านผลค้นหา)
  - FCF TTM = FY26 $1,869M − (Q1 FY26 $620M + Q2 FY26 $78M) + (Q1 FY27 $401M + Q2 FY27 $347M) = **$1,919M** (คำนวณเอง; Q2 FY26 $78M สอดคล้องกับ +$269M YoY ใน brief)
  - ไม่ใช้ TTM $1.92B ตรงๆ เพราะ FY26 ถูกหนุนจาก collections ก้อนใหญ่ Q4 ($900M) และ gross margin ล่าสุดตก -610bps (component cost) ; H1 FY27 FCF margin ≈ 17.3% ($748M / ~$4.33B) จึงตั้ง 19% (H2 ปกติแข็งกว่า H1) เป็นฐานระมัดระวัง
- **Growth fade (FY28-FY32): 12% → 10% → 8% → 6% → 4%**
  - เหตุผล: FY27 guide โตราว +30% (จาก FY26 $6.93B) ส่วนหนึ่งมาจากราคา/ต้นทุน component สูงขึ้นและ AI refresh cycle ซึ่งไม่ควรคิดว่ายั่งยืน; ปี FY28 เจอ comp ยากมาก จึงลดจากเดิม 14% เหลือ 12% ใน FY28 (เดิมฐานต่ำกว่า จึงโตจากฐานใหม่ที่สูงกว่า) ; ปลายทางเข้าใกล้ enterprise storage ระยะยาว low-mid single digit + premium เล็กน้อยจาก switching cost ; คู่แข่ง Dell/Pure/HPE/hyperscaler
- **FCF margin: 19.0% → 19.3% → 19.6% → 19.8% → 20.0%** (ปรับเดิม 21% ลงเหลือ 20% เพราะ GM ถูกกดจาก component cost และ product mix 57% ของรายได้ (46% ปีก่อน) ซึ่งมี margin ต่ำกว่า)
- **Terminal growth: 3.0%** (เท่าเดิม — switching-cost moat ONTAP แต่ mature industry)
- **WACC 9.5%** = risk-free 4.2% + beta 1.1 x ERP 5.0% (risk-free และ beta **ยกมาจาก conquest 09-03 ไม่ได้ดึงใหม่**; beta เป็นการประมาณ ไม่ใช่ค่าจาก data provider) — ใช้ cost of equity ตรงเพราะ net cash
- **Diluted shares: ~199.5M** (คำนวณเอง: Q1 FY27 GAAP net income $375M / GAAP EPS $1.88 จาก release; ไม่พบจำนวน diluted shares ที่รายงานตรงๆ ของ Q2) ; cross-check: market cap Yahoo $33.08B / $168.43 = ~196.4M (basic โดยประมาณ) — ใช้ 199.5M ที่สูงกว่าเพื่อระมัดระวัง
- **Net cash: ~$908M** (cash+investments $3,396M − debt $2,488M, จาก brief 12-02)

## DCF Calculation (Base: WACC 9.5%, terminal g 3.0%)
| ปี | Revenue ($B) | FCF margin | FCF ($M) | Discount factor | PV FCF ($M) |
|---|---|---|---|---|---|
| FY28 (1) | 10.136 | 19.0% | 1,925.8 | 0.9132 | 1,758.8 |
| FY29 (2) | 11.150 | 19.3% | 2,151.9 | 0.8340 | 1,794.7 |
| FY30 (3) | 12.042 | 19.6% | 2,360.1 | 0.7617 | 1,797.6 |
| FY31 (4) | 12.764 | 19.8% | 2,527.3 | 0.6956 | 1,757.9 |
| FY32 (5) | 13.275 | 20.0% | 2,654.9 | 0.6352 | 1,686.5 |

- Sum PV FCF = $8,795M
- Terminal value = 2,654.9 x 1.03 / (0.095 − 0.03) = $42,070M ; PV TV = $26,724M (ราว 75% ของ EV — อ่อนไหวต่อ WACC/g มาก)
- EV = $35,520M + net cash $908M = Equity $36,428M ÷ 199.5M = **$182.6/หุ้น**

## Fair Value
| Scenario | WACC | Terminal g | Fair Value/share |
|---|---|---|---|
| Bear | 10.5% | 2.5% | **$151.0** |
| **Base** | **9.5%** | **3.0%** | **$182.6** |
| Bull | 8.5% | 3.5% | **$233.1** |

## เทียบราคาปัจจุบัน $168.43 (2026-12-02, Yahoo/price_check.py)
🟡 **Fair** — ราคาต่ำกว่า Base FV **-7.8%** (อยู่ใน ±20%) ; สูงกว่า Bear +11.6% ; ต่ำกว่า Bull -27.7% → downside ถึง Bear ราว -10% vs upside ถึง Bull +38% (ไม่ใช่คำแนะนำซื้อขาย)

## เทียบกับ conquest เดิม (2026-09-03: base $181.6, bear $150.3, bull $231.5)
Base เกือบไม่ขยับ ($181.6 → $182.6) ทั้งที่ revenue ฐานขึ้น ~12% ($8.10B → $9.05B) เพราะชดเชยด้วย FCF margin ฐานต่ำลง (19.8%/20% → 19%/20% ปลายทาง) , growth ปี 1 ลดลง, diluted shares ที่ใช้สูงกว่า (196.4M → 199.5M) และ net cash ลดลง ($1.1B → $0.9B) ; ราคาตลาดลงจาก $180.77 → $168.43 จึงเปลี่ยนจาก ~0.5% ต่ำกว่า FV เป็น ~7.8%

## Morningstar / GuruFocus
ไม่มีค่าปัจจุบัน (⚪ ไม่พบ) → **conquest เป็น single-source** ไม่มีการเทียบ 2-ใน-3 รอบนี้ ควรอ่านผลนี้ด้วยความระวัง

## ข้อจำกัด
- ข้อมูลงบ Q2 FY27 อ่านผ่าน mirror/สรุป (press release ตรงโดน 403) ควรตรวจกับ 8-K
- ไม่พบ diluted shares ที่รายงานตรงๆ และ rf/beta ไม่ได้ดึงใหม่
- FCF NTAP lumpy ตาม collections ; ผลอ่อนไหวต่อ FCF margin มาก (±1pt margin ≈ ±$9-10/หุ้น โดยประมาณ)
