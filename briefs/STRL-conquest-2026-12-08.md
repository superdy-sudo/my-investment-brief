# 💰 Conquest DCF: STRL — 2026-12-08
*Independent bottom-up 2-stage DCF (Claude-only, ไม่อิงตัวเลข fair value จากแหล่งอื่น) | ราคาอ้างอิง $282.42 (ปิด 2026-12-07)*

## Fair Value
| กรณี | FV/หุ้น | ราคาเทียบ FV | WACC | Terminal g | EBITDA margin ปลายทาง |
|---|---|---|---|---|---|
| Bear | **$93** | +205% | 13% | 2.5% | 12.5% |
| **Base** | **$221** | **+28%** | 12% | 3.0% | 17.0% |
| Bull | **$418** | -32% | 11% | 3.5% | 19.0% |

🔴 **Expensive** — ราคาสูงกว่า Base case 28% (เกินเกณฑ์ 20%)

ช่วง Bear–Bull กว้างมาก ($93–418) ความมั่นใจต่ำ ค่าเฉลี่ยถ่วง 25/50/25 = ประมาณ $238 (น้ำหนักเป็นดุลยพินิจ)

## Raw fundamentals ที่ใช้
- Revenue FY2024 $2,116M, FY2025 $2,490M, TTM $4,313M; guidance FY2026 $4,630–4,730M, adj. EBITDA $970–981M
- FCF (OCF − capex): FY2024 $416M, FY2025 $363M, TTM $471M (margin 10.9%)
- 9M 2026: SBC $26.8M, capex $115.5M, ซื้อหุ้นคืน $107M, ซื้อกิจการ $165M
- 2026-09-30: cash $216.9M, debt $95.3M, contract liabilities $917M, contract assets $168M, NCI $47.0M
- Diluted shares 31.07M
- แหล่ง: [Q3 2026 release, 2026-10-28](https://www.strlco.com/news/sterling-reports-record-third-quarter-results-and-raises-full-year-2026-guidance/) และไฟล์ `briefs/STRL-2026-12-08.md`

## Assumptions
**ฐานปีเริ่ม (2026E):** revenue $4,680M (กลาง guidance), adj. EBITDA margin 20.8%

**วิธี normalize FCF:** ไม่ใช้ TTM หรือ FY2024 ตรงๆ เพราะเงินรับล่วงหน้าจากลูกค้าทำให้ OCF แกว่ง สร้างจาก margin แทน

FCF = (EBITDA − SBC − D&A) × (1 − 25%) + D&A − capex − 5% × |การเปลี่ยนแปลง revenue|

| รายการ | ค่า | เหตุผล |
|---|---|---|
| D&A | 2.2% ของ revenue | ประมาณจาก 9M 2026 (75.8/3,558 = 2.1%) |
| Capex | 3.0% | 9M 2026 = 3.2%, FY2025 = 3.1% |
| SBC | 0.8% | หักเป็นต้นทุนจริง (9M = 0.75%) |
| Tax | 25% | ประมาณการ federal + state |
| Working capital | หัก 5% ของการเปลี่ยน revenue ทั้งขาขึ้นและขาลง | ขาลง contract liabilities คลายตัวและดูดเงินสด; ไม่นับ float เป็นกำไรถาวร (ประมาณการ) |

**Stage 1 (2027–2031): revenue growth / EBITDA margin**
| กรณี | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|---|---|---|---|---|
| Bear | +15% / 19.0% | -8% / 16.0% | -15% / 12.5% | 0% / 12.0% | +5% / 12.5% |
| Base | +25% / 20.5% | +12% / 19.5% | +3% / 18.0% | -4% / 16.5% | +6% / 17.0% |
| Bull | +35% / 21.0% | +22% / 21.0% | +14% / 20.5% | +9% / 20.0% | +6% / 19.5% |

**เหตุผล**
- ปี 2027: combined backlog $6,140M และ management ระบุ organic profit growth 20–30% โดย 2027 ทำได้เท่าหรือเกินกรอบ (call 2026-10-29, แหล่งรอง) Base ให้ EBITDA โตราว 23%; Bear ถือว่าพลาดกรอบ
- Cyclicality: contractor รับงานเป็นโครงการ รายได้ไม่ recurring และ signed book-to-burn Q3 อยู่ที่ 0.9x Base จึงใส่รอบชะลอปี 2029–2030, Bear ใส่ downturn จริง, Bull ไม่มี downturn
- Margin: 20%+ เป็นระดับสูงสุดช่วง data center boom จึงไม่ใช้เป็นค่าถาวร Base ให้ mid-cycle 17% (ยังถือว่า mix E-Infrastructure/electrical ดีกว่าอดีต) เป็นดุลยพินิจ เพราะไม่ได้ดึงข้อมูลก่อน FY2024 มายืนยันรอบเต็ม
- Terminal growth 3%: ใกล้ nominal GDP ระยะยาว ไม่ให้ premium จาก moat

**Texas moratorium**
- Governor-elect Gina Hinojosa ให้คำมั่นว่าจะออก moratorium ต่อการอนุมัติ data center ใหม่จนกว่าสภานิติบัญญัติจะออกกฎคุ้มครอง ([Texas Tribune](https://texastribune.org/2026/11/04/data-center-texas-pause-gina-hinojosa-governor-policies/), [DataCenterDynamics](https://datacenterdynamics.com/en/news/texas-governor-elect-gina-hinojosa-promises-continued-data-center-moratorium-further-legislation)); มี permit pause จาก executive order ของ Abbott อยู่ก่อนแล้ว ([NPR 2026-08-10](https://www.npr.org/2026/08/10/nx-s1-5920442/why-is-texas-gov-greg-abbott-pausing-permits-to-build-new-data-centers))
- บทความ Gibson Dunn 2026-11-18 เป็นข้อมูลที่ได้รับมากับโจทย์ ค้นไม่พบจึงยังไม่ได้ตรวจสอบเอง
- ไม่พบสัดส่วนรายได้ Texas ของ STRL จึงไม่ได้คำนวณผลกระทบแยก ใส่เป็นส่วนหนึ่งของการชะลอ 2028–2030 (Base) และ downturn (Bear)

**Discount rate**
- Risk-free 5.0% (ประมาณ: แหล่งข่าวช่วง 11-30 ถึง 12-03 ให้ 4.93–5.08% ไม่พบค่าปิด 12-07)
- Beta 1.55 (Motley Fool 1.56 ณ 2026-10-09; แหล่งอื่นให้ 1.5–2.3)
- ERP 4.5% → cost of equity = 5.0 + 1.55 × 4.5 = 12.0% ใช้เป็น WACC เพราะ net cash

**Balance sheet bridge** (net cash + FCF Q4 2026 ที่ประมาณ − NCI)
- Bear: 121.6 + 60 − 47 = $135M
- Base: 121.6 + 120 − 47 = $195M
- Bull: 121.6 + 180 − 47 = $255M

## DCF Calculation ($M)
**Base**
| ปี | Revenue | EBITDA | FCF | PV |
|---|---|---|---|---|
| 2027 | 5,850 | 1,199 | 663 | 592 |
| 2028 | 6,552 | 1,278 | 723 | 577 |
| 2029 | 6,749 | 1,215 | 695 | 495 |
| 2030 | 6,479 | 1,069 | 591 | 375 |
| 2031 | 6,867 | 1,167 | 647 | 367 |

| รายการ | Bear | Base | Bull |
|---|---|---|---|
| PV ปี 2027–2031 | 1,291 | 2,405 | 3,548 |
| Terminal-year FCF | 281 | 676 | 1,159 |
| Terminal value | 2,676 | 7,509 | 15,455 |
| PV ของ TV | 1,452 | 4,261 | 9,172 |
| Enterprise value | 2,743 | 6,666 | 12,720 |
| Equity value | 2,878 | 6,861 | 12,974 |
| FV/หุ้น | $93 | $221 | $418 |
| สัดส่วน TV ใน EV | 53% | 64% | 72% |

## Sensitivity (กระแสเงินสด Base)
| WACC \ g | 2.5% | 3.0% | 3.5% |
|---|---|---|---|
| 11% | $237 | $247 | $258 |
| 12% | $213 | **$221** | $229 |
| 13% | $194 | $200 | $206 |

| Terminal EBITDA margin | 12.5% | 15% | 17% | 19% | 20.8% |
|---|---|---|---|---|---|
| FV/หุ้น | $172 | $199 | $221 | $242 | $262 |

**ราคาตลาดต้องการอะไร:** ถ้าตัดรอบชะลอออก (growth 25/18/13/9/6%, margin คงที่ 20.8%) FV = $343 ที่ WACC 12% ราคา $282 จึงสะท้อนว่ารอบชะลอเบากว่า Base หรือ margin สูงอยู่ได้นานกว่า

## ข้อจำกัด
- ไม่ได้ดึง revenue/margin FY2021–2023 และ SEC.gov ตอบ 403
- ไม่ได้รวมมูลค่าจาก M&A ในอนาคต และไม่ได้หัก earn-out หรือ lease liabilities แยก
- สมมติฐาน growth และ margin ของแต่ละกรณีเป็นดุลยพินิจ

## เทียบกับ Morningstar/GuruFocus
ไม่ได้ดึงหรืออ่านตัวเลขจากแหล่งอื่นตามคำสั่ง ให้นำ Base $221 (ช่วง $93–418) ไปเทียบในขั้น brief
