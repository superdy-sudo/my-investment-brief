# 💰 Conquest DCF: APH — 2026-12-11
*Independent bottom-up 2-stage DCF (Claude-only, ไม่อิงตัวเลข fair value จากแหล่งอื่น) | ตัวเลขทั้งหมด post-split 2-for-1*

แหล่งตัวเลข: `briefs/APH-2026-12-11.md` (SEC XBRL 10-Q Q3 2026 / 10-K 2025 / 8-K 10-28, ดึง 2026-12-11) | 10Y yield 4.929% จาก Yahoo (ปิด 12-10, บันทึกใน portfolio.md) | ไม่ได้ WebSearch เพิ่ม

## Assumptions
- **Base FCF: $5,736M** = FY2026E revenue $37,008M × FCF margin 15.5%
  - FY2026E revenue = 9M 2026 $26,607.9M + Q4 guide กลาง $10,400M [8-K 10-28]
  - Margin 15.5% = FCF margin LTM ($5,121.4M / $33,046.9M) — **ไม่ใช้ 19% ของ FY2025** เพราะ LTM สะท้อน capex ที่สูงขึ้น ($1,358M LTM) + working capital ของ CommScope ที่รวมเข้ามาแล้ว; การใช้ revenue FY2026E แทน LTM ทำให้นับ CommScope เต็มปีขึ้น (Q4'25 ยังไม่มี CCS เต็ม) แต่ไม่ได้สมมติว่า margin จะกลับไป 19%
- **Growth fade (FCF):** ปี1 (2027) 20% → ปี2 16% → ปี3 12% → ปี4 9% → ปี5 6%
  - เหตุผล: organic Q3 +37% (ตัวเลข +65% รวม M&A ซึ่งไม่ซ้ำ) แต่ ~48% ของยอดขายเป็น IT datacom และราว 3/4 เกี่ยวกับ AI [รอง แหล่งเดียว] → วัฏจักร AI capex มีความเสี่ยง mean-reversion สูง; ปี1 เริ่มต่ำกว่า organic เพราะฐานสูงและ capex/working capital ยังกิน FCF; ลดลง ~4 pt/ปี จนเข้าใกล้ growth ระยะยาวของ connector industry (~mid-single digit + M&A)
- **Terminal growth: 3.0%** — ระดับบนของช่วงปกติ 2–3% เพราะ Wide Moat (switching costs, design-in) + โมเดล M&A ต่อเนื่อง แต่ไม่สูงกว่านั้นเพราะ end-market เป็น hardware cycle
- **WACC: 10.0%**
  - Cost of equity = rf 4.93% + beta 1.15 × ERP 5.0% = 10.68%
  - **Beta 1.15 = ค่าประมาณ** (ไม่ได้ดึงตัวเลขจริง; อิงลักษณะหุ้น industrial-tech ที่ผูก AI cycle ซึ่งผันผวนกว่าตลาดเล็กน้อย)
  - Cost of debt after-tax ≈ 3.9% (pre-tax ~4.7–5% = interest 9M $633.9M annualized / debt $17,870.8M; tax 21%)
  - น้ำหนัก D/(D+E) ≈ 8.6% (debt $17.9B vs market cap diluted ~$189B) → 0.914×10.68% + 0.086×3.9% ≈ 10.1% → ปัด 10.0%
- **Diluted shares: 2,582.9M** (Q3 2026)
- **Net debt: $12,569M** (debt $17,870.8M − cash+ST inv $5,301.4M, 30 ก.ย. 2026)

## DCF Calculation (base case, $M)
| ปี | Growth | FCF | PV @10% |
|---|---|---|---|
| 1 (2027) | 20% | 6,883 | 6,258 |
| 2 (2028) | 16% | 7,985 | 6,599 |
| 3 (2029) | 12% | 8,943 | 6,719 |
| 4 (2030) | 9% | 9,748 | 6,658 |
| 5 (2031) | 6% | 10,333 | 6,416 |
| **รวม PV Stage 1** | | | **32,650** |

- Terminal value = 10,333 × 1.03 ÷ (10% − 3%) = $152,039M → PV $94,404M (74% ของ EV)
- EV = $127,054M → − net debt $12,569M → Equity $114,485M
- **FV/หุ้น = $114,485M ÷ 2,582.9M = $44.32**

## Fair Value
- Bear case (WACC 11%, g 2.5%): **$36.06**
- **Base case (WACC 10%, g 3.0%): $44.32**
- Bull case (WACC 9%, g 3.5%): **$57.06**
- (เพิ่มเติม: WACC 9.5% / g 3% → $48.22)

**Reverse DCF:** ราคา $73.26 ต้องการ FCF โตเฉลี่ย **~24.9%/ปี ต่อเนื่อง 5 ปี** (ที่ WACC 10%, g 3%) — คือคงอัตราใกล้ปี 1 ไว้ตลอด 5 ปีโดยไม่ fade

## เทียบราคาปัจจุบัน $73.26 (ปิด 2026-12-10)
🔴 **Expensive** — ราคาสูงกว่า Base case FV **+65%** (สูงกว่า Bull case $57.06 ด้วย +28%)

## เทียบกับ Morningstar/GuruFocus
- Morningstar FV ~$95 (post-split; วันที่ไม่ชัด อาจ stale) — **ไกลมาก** (+114% จาก conquest base) → Morningstar น่าจะสมมติ AI datacom growth ยาวกว่า 5 ปี และ/หรือ FCF margin กลับสู่ ~19%+ เมื่อ capex/integration CommScope จบ; conquest fade เร็วกว่าและใช้ margin LTM 15.5%
- GuruFocus GF Value $83.47 — **ไกลเช่นกัน** (+88%) → GF Value เป็น historical-multiple regression ซึ่งตลาดให้ APH premium P/E ~30x+ มาตลอด จึงสะท้อน multiple ไม่ใช่ cash flow
- **สรุป:** conquest **ไม่เห็นด้วยกับทั้งสองฝั่ง** — ต่ำกว่าทั้งคู่และต่ำกว่าราคาตลาด ผลต่างหลักมาจาก (1) FCF margin 15.5% vs ~19% ในอดีต (2) fade ของ AI growth ภายใน 5 ปี ข้อสังเกต: DCF ที่ WACC ~10% (rf 4.93%) มักให้ค่าต่ำกับหุ้น quality ที่ตลาดให้ premium ตลอดมา → ถือว่า conquest เป็น **มุมระมัดระวัง (downside anchor)** — ราคาปัจจุบันสมเหตุสมผลได้ก็ต่อเมื่อ FCF โต ~25%/ปี ต่อเนื่อง 5 ปี หรือ margin กลับไป ~19%+ (ถ้าใช้ margin 19% base FV จะเพิ่มราว +25% เป็น ~$55.4 ยังต่ำกว่าราคา)

⚠️ ข้อจำกัด: beta เป็นค่าประมาณ; ไม่ได้แยก one-off integration cost ของ CommScope ออกจาก OCF; ไม่ได้รวม dilution จาก option/SBC (0.5% ของ revenue, ผลกระทบน้อย)
