# 💰 Conquest DCF: PWR (Quanta Services) — 2026-12-08
*Independent bottom-up 2-stage DCF (Claude-only, ไม่อิงตัวเลข fair value จากแหล่งอื่น)*

ราคาอ้างอิง $622.69 (ปิด 2026-12-07) | ตัวเลขบริษัทจาก Q3 2026 press release + Commentary (2026-10-29) ตามที่รวบรวมใน `briefs/PWR-2026-12-08.md`

## Assumptions

### Base FCF: $2,500M (normalized, ใช้เป็นฐาน FY2026)

| ตัวเลือก | FCF ($M) | FCF margin (บน revenue FY26 midpoint $41.45B) | การตัดสิน |
|---|---|---|---|
| FY26 guidance midpoint | 2,750 | 6.6% | ไม่ใช้เป็นฐาน เพราะได้แรงหนุนจาก advance billing |
| **FY26 guidance low end** | **2,500** | **6.0%** | **ใช้** |
| margin เฉลี่ย FY22-25 (5.3%) | ~2,200 | 5.3% | ใช้เป็น downside check |

- Contract liabilities เพิ่มจาก $3,258M (31 ธ.ค. 2025) เป็น $5,536M (Q3 2026) คือ **+$2,278M** ใกล้เคียง FCF 9M26 ทั้งก้อน ($2,270M) เงินรับล่วงหน้าส่วนนี้จะกลับทางได้ถ้างานใหม่ชะลอ
- ไม่ได้หักออกทั้งก้อน เพราะยอดนี้ถูกหักล้างบางส่วนด้วยลูกหนี้และ contract assets ที่โตตาม revenue และอาจรวมยอดที่ติดมากับกิจการที่ซื้อ (ยังไม่ได้แยก)
- $2,500M = ~56% ของ adj EBITDA midpoint ($4,445M) อยู่ในกรอบ FCF conversion 55-60% ที่บริษัทตั้งเป็นเป้า 2030 (Investor Day, [รอง]) ขณะที่ guidance ปีนี้ midpoint = ~62%
- margin 6.0% ยังสูงกว่าค่าเฉลี่ย FY22-25 (4.1%, 5.5%, 6.2%, 5.3%) จึงไม่ได้อนุรักษ์นิยมสุดขั้ว

### Growth fade (FCF, FY2027-31): 22% → 18% → 14% → 11% → 8%

- **ปี 1 (22%):** backlog $63.7B และ 12-month backlog $38.4B (~93% ของ revenue FY26) ให้ visibility สูง บวกผลเต็มปีของกิจการที่ซื้อในปี 2026 (acquired revenue 9M26 $3,280M) organic 9M26 โต +26.8%
- **ปี 2-3 (18%, 14%):** ดีมานด์ transmission, power generation และ large load ยังหนุน แต่ต้องพึ่งงานที่ยังไม่เซ็นมากขึ้น และมีข้อจำกัดด้านแรงงานทักษะ
- **ปี 4-5 (11%, 8%):** mean reversion ของธุรกิจรับเหมา/วิศวกรรมหลัง supercycle
- เส้นทางนี้สูงกว่าเป้า Investor Day 2030 (revenue $44-49B, organic CAGR 7-10%) อย่างชัดเจน เพราะ revenue FY26 ($41.3-41.6B) ใกล้ถึงเป้านั้นแล้ว จึงถือว่าเป้าเดิมล้าสมัย ที่ margin 6.0% FCF ปีที่ 5 ($4.9B) เท่ากับ revenue ~$82B หรือโตเฉลี่ย ~14.5% ต่อปี (ถ้า margin ดีขึ้น revenue ที่ต้องใช้จะต่ำลง)
- ไม่มีการหักเงินซื้อกิจการในอนาคตออกจาก FCF ดังนั้น growth หลังปี 1 ควรอ่านเป็น organic ถ้าต้อง M&A เพื่อให้ได้ growth นี้ FV จะต่ำกว่าที่คำนวณ

### อื่นๆ

- **Terminal growth: 2.5%** ผูกกับ GDP/inflation ระยะยาว ไม่ให้สูงกว่านี้เพราะเป็นธุรกิจรับเหมาที่ใช้แรงงานเข้มข้น มีวัฏจักร capex ของลูกค้า และ pricing power ระยะยาวยังพิสูจน์ได้จำกัด
- **WACC: 10.0%**
  - Risk-free 5.0% (10Y Treasury ปิด 5.01% สัปดาห์สิ้นสุด 4 ธ.ค. 2026, [Stocktwits weekly recap](https://stocktwits.com/news/markets/equity/the-weekly-spread-what-shaped-us-treasury-yields-and-the-dollar-this-week-3/cN5JmuXR9sn); ไม่พบค่าปิด 12-07 และแหล่งรองให้ตัวเลขต่างกันเล็กน้อย)
  - Beta 1.1 (ประมาณ: Yahoo 5Y monthly ~1.11-1.13, Google Finance 1.27 ตาม snapshot ที่ WebSearch เจอ ซึ่งวันที่ไม่สม่ำเสมอ)
  - ERP 5.0% → cost of equity 10.5%
  - ถ่วงหนี้ ~7% (หนี้ $6,991M เทียบ market cap ~$93.8B) ด้วย cost of debt หลังภาษี ~4.4% (ประมาณ) → WACC ~10.1% ปัดเป็น 10.0%
- **Diluted shares:** 152.5M (guidance FY26)
- **Net debt:** $4,676M (หนี้ $6,991M − เงินสด $2,315M, Q3 2026) เงินสดส่วนนี้รวมประโยชน์จากเงินรับล่วงหน้าแล้ว

## DCF Calculation (Base: WACC 10.0%, terminal g 2.5%)

| ปี | Growth | FCF ($M) | Discount factor | PV ($M) |
|---|---|---|---|---|
| FY27 | 22% | 3,050 | 0.9091 | 2,773 |
| FY28 | 18% | 3,599 | 0.8264 | 2,974 |
| FY29 | 14% | 4,103 | 0.7513 | 3,083 |
| FY30 | 11% | 4,554 | 0.6830 | 3,111 |
| FY31 | 8% | 4,919 | 0.6209 | 3,054 |

- PV ของ FCF ปี 1-5: $14,994M
- Terminal value = $4,919M × 1.025 ÷ (0.10 − 0.025) = $67,220M → PV $41,738M (74% ของ EV)
- Enterprise value: $56,732M
- Equity value = $56,732M − $4,676M = $52,056M
- **Fair value ต่อหุ้น = $52,056M ÷ 152.5M = $341**

## Fair Value

| Scenario | WACC | Terminal g | Fair value/หุ้น | ราคา $622.69 เทียบ FV |
|---|---|---|---|---|
| Bear | 11.0% | 2.0% | **$282** | +121% |
| **Base** | **10.0%** | **2.5%** | **$341** | **+82%** |
| Bull | 9.0% | 3.0% | **$430** | +45% |

Bear/Base/Bull ใช้ base FCF และ growth path เดียวกัน ต่างกันที่ WACC และ terminal growth

### Sensitivity (FV ต่อหุ้น)

| WACC \ terminal g | 2.0% | 2.5% | 3.0% |
|---|---|---|---|
| 9.0% | $376 | $401 | $430 |
| 10.0% | $323 | $341 | $362 |
| 11.0% | $282 | $296 | $311 |

### Stress test สมมติฐานธุรกิจ

| กรณี | Bear / Base / Bull หรือค่าที่ WACC 10%, g 2.5% |
|---|---|
| Base FCF = guidance midpoint $2,750M | $313 / $379 / $476 |
| Base FCF = $2,200M (margin เฉลี่ย FY22-25) | $297 (WACC 10%) |
| Aggressive: FCF $2,750M + growth 30/25/20/15/10% | $474 (WACC 10%) / $597 (WACC 9%, g 3%) |

**Reverse DCF:** ที่ WACC 10% และ terminal g 2.5% ราคา $622.69 ต้องการให้ FCF โต ~30% ต่อปีติดกัน 5 ปี จาก $2.5B เป็น ~$9.2B ใน FY31

## เทียบราคาปัจจุบัน $622.69

🔴 **Expensive** — ราคาสูงกว่า Base case FV $341 อยู่ +82% และยังสูงกว่า Bull case $430 อยู่ +45%

- EV ตลาด ~$99.6B = ~40x ของ base FCF $2.5B (~36x ของ guidance midpoint) เทียบกับ EV จาก Base DCF ที่ ~23x
- แม้กรณี aggressive ที่สุดในตาราง stress test ($597) ก็ยังต่ำกว่าราคาตลาด
- ข้อจำกัด: terminal value เป็น 74% ของ EV, ถ้าตลาดดีมานด์ไฟฟ้าโตยาวเกิน 5 ปี โมเดล 2-stage ที่ fade ลงในปีที่ 5 จะประเมินต่ำไป; ไม่ได้ปรับ SBC, lease และ noncontrolling interests; discount แบบสิ้นปีและไม่ได้นับ FCF ที่เหลือของ Q4 2026

## เทียบกับ conquest รอบก่อน (2026-09-17)

Base FV ลดจาก $373 เป็น $341 แม้ guidance รายได้ FY26 สูงขึ้นและ net debt ลดลง เหตุผลหลักคือรอบก่อนใส่ growth 32% ต่อจาก FCF TTM $2,288M ซึ่งส่วนหนึ่งคือการกระโดดของปี 2026 เอง รอบนี้ตั้งฐานที่ FY26 ($2,500M) แล้วเริ่ม growth ที่ FY27 และไม่นับ FCF ส่วนที่มาจากเงินรับล่วงหน้าเต็มจำนวน ทำให้ FCF ปีที่ 5 เป็น $4.9B (เดิม $5.4B) ถ้าใช้ guidance midpoint เป็นฐาน FV จะเป็น $379 ใกล้รอบก่อน

## เทียบกับ Morningstar/GuruFocus

ดู brief หลัก
