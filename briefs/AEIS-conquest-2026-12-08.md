# Conquest DCF: AEIS — 2026-12-08 (ราคาปิด 2026-12-07 $211.20)
*2-stage DCF อิสระ (Claude-only) ไม่ใช้ fair value จากแหล่งอื่นเป็น input*

## ผลลัพธ์
| Scenario | FV/หุ้น | ราคาเทียบ FV |
|---|---|---|
| Bear | $66 | +220% |
| **Base** | **$139** | **+51%** |
| Bull | $282 | -25% |

**Bucket: Expensive** (ราคาสูงกว่า Base เกิน 20%) — ความมั่นใจต่ำถึงปานกลาง เพราะช่วง bear–bull กว้างมาก

## Assumptions
- จุดเริ่ม: รายได้ FY2026 = 9M26 $1,781.5M + กลางกรอบ Q4 guide $735M = $2,516.5M
- ไม่ใช้ TTM FCF $71.1M (margin 3.1%) เป็นฐาน เพราะถูกกดด้วย working capital และ capex ใช้ normalized FCF margin แทน
- FCF margin ในอดีต: FY21–23 ประมาณ 7–9% (คำนวณจาก revenue/FCF ใน search snippet: Macrotrends และ company release — แหล่งรอง ค่าโดยประมาณ), FY24 5.1%, FY25 7.1% (brief)

| | Growth FY27→31 | FCF margin FY27→31 | WACC | Terminal g |
|---|---|---|---|---|
| Bear | 20, 0, -18, 8, 8% | 5, 8, 8, 10, 10% | 12% | 2.5% |
| Base | 28, 15, -5, 8, 8% | 7, 11, 14, 13, 13% | 11% | 3.0% |
| Bull | 33, 22, 12, 10, 8% | 9, 13, 15, 17, 17% | 10% | 3.5% |

เหตุผลของ Base
- Growth: FY27 ต่ำกว่าค่าทิศทางของบริษัท (~30%) เล็กน้อย, FY28 ชะลอ, FY29 มีรอบขาลง semiconductor หนึ่งครั้ง แล้วฟื้นที่ 8% (CAGR FY26–31 ประมาณ 10% ใกล้กรอบเดิมของบริษัทที่ organic >9%)
- Margin 13%: สูงกว่าอดีตชัดเจน ให้เครดิตกับ non-GAAP op margin 24.4% และเป้า GM ~43% แต่เผื่อค่าเฉลี่ยทั้งวัฏจักร ภาษี capex และ working capital (เป็นดุลยพินิจ ไม่ใช่ guidance — บริษัทไม่มี FCF guidance)
- Terminal 3%: เท่าขอบบนของช่วงปกติ เพราะมีแรงหนุน semi และ data center
- WACC 11%: 10Y ~5.0% (ประมาณ; search ให้ 4.93% ณ 11-30 และ ~5.01% ต้นธันวาคม ไม่พบค่าปิด 12-07) + beta ~1.4 (แหล่งต่างๆ 1.30–1.71; Yahoo 5Y monthly 1.41) x ERP 4.5% = cost of equity ~11.3% และถ่วงหนี้เล็กน้อย (บริษัท net cash) ได้ประมาณ 11%
- Net cash $158.7M, diluted shares 41.4M (ถ้าใช้ 40.1M: bear $68 / base $144 / bull $291)

## DCF Calculation (Base, $M)
| ปี | Revenue | FCF | PV |
|---|---|---|---|
| 2027 | 3,221 | 225 | 203 |
| 2028 | 3,704 | 407 | 331 |
| 2029 | 3,519 | 493 | 360 |
| 2030 | 3,801 | 494 | 325 |
| 2031 | 4,105 | 534 | 317 |

PV ปี 1–5 = 1,536 | Terminal value = 6,870 (PV 4,077 = 73% ของ EV) | EV = 5,613 | Equity = 5,772 | **ต่อหุ้น $139**

วิธีคิดลด: สิ้นปี, ณ ธันวาคม 2026 (ไม่นับ FCF ของ Q4'26)

## Sensitivity (Base operating case)
ปรับเฉพาะ WACC ±1% และ terminal g ±0.5%: $119 – $169

FCF margin ปี FY29–31/terminal x WACC

| margin \ WACC | 9% | 10% | 11% | 12% |
|---|---|---|---|---|
| 10% | 147 | 126 | 111 | 98 |
| 13% | 186 | 159 | **139** | 123 |
| 16% | 225 | 192 | 167 | 148 |
| 19% | 264 | 225 | 195 | 172 |
| 22% | 303 | 258 | 223 | 197 |

สลับทีละตัวจาก Base
- ใช้ growth path ของ bear / bull: $101 / $180
- ใช้ margin path ของ bear / bull: $106 / $178
- WACC 12% / 10%: $123 / $160
- Terminal g 2.5% / 3.5%: $133 / $146

**อ่อนไหวที่สุด:** normalized FCF margin และ growth path (ขนาดวัฏจักร) ใกล้เคียงกัน รองลงมาคือ WACC ส่วน terminal g มีผลน้อยที่สุด

**Reverse DCF:** ที่ growth และ WACC ของ Base ราคา $211.20 ต้องการ FCF margin ระยะยาวประมาณ 20.7% (อดีตประมาณ 5–9%)

## ข้อจำกัด
- FCF = OCF − capex ไม่หัก stock-based compensation แยก (อาจทำให้ FV สูงไป)
- หักหนี้ convertible เต็มจำนวนพร้อมใช้ diluted shares อาจนับซ้อนเล็กน้อย (ทำให้ FV ต่ำไป)
- ไม่รวม M&A

## เทียบกับแหล่งอื่น (ดูหลังคำนวณเสร็จ ไม่ใช่ input)
- Morningstar: brief ระบุว่าไม่พบ
- GuruFocus GF Value $179.36: สูงกว่า Base ประมาณ 29% อยู่ระหว่าง Base กับ Bull
- สรุป: Conquest ระมัดระวังกว่า GF Value ต้องมี margin ระยะยาวประมาณ 17.5% ขึ้นไปจึงจะได้ค่าใกล้ GF Value

## Sources
- C:\Users\Admin\Desktop\my-first-project\briefs\AEIS-2026-12-08.md (Raw fundamentals)
- https://stocktwits.com/news/markets/equity/the-weekly-spread-what-shaped-us-treasury-yields-and-the-dollar-this-week-3/cN5JmuXR9sn
- https://stockmarketwatch.com/bonds/reports/december-2026
- https://finance.yahoo.com/quote/AEIS
- https://www.macrotrends.net/stocks/charts/AEIS/AEIS/free-cash-flow
