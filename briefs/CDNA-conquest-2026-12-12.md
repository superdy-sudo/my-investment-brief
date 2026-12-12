# 💰 Conquest DCF: CDNA — 2026-12-12
*Independent bottom-up 2-stage DCF (Claude-only, ไม่อิงตัวเลข fair value จากแหล่งอื่น)*

## Assumptions
- Base revenue FY2026E: $525M (midpoint guide $520-530M) [หลัก — 8-K 2026-10-29]
- Base FCF reported: Q2 $29M + Q3 $11.1M; Adj. EBITDA guide $90-100M; SBC ~9% rev (~$47M) [หลัก]. **ใช้ FCF แบบหัก SBC (SBC-burdened)** เพราะ SBC เป็นต้นทุนจริงต่อผู้ถือหุ้นเดิม; ปี 2026E burdened margin ~ 2.5% (ประมาณ [อนุมาน]) → เริ่มปี 1 ที่ 8%
- Revenue growth fade: ปี1 22% -> ปี2 18% -> ปี3 14% -> ปี4 11% -> ปี5 8%
  เหตุผล: Q3 โต +39% reported / ~+32% ตัด out-of-period; guide FY26 +38% base ปน Lab Products ที่ขายไป; transplant surveillance แข่งกับ Natera/Eurofins, Medicare ~34% ของ revenue, reimbursement ลด 4% -> ต้อง mean-revert เร็วกว่า growth ปัจจุบัน
- SBC-burdened FCF margin: 8% -> 12% -> 15% -> 17% -> 18% (Adj. EBITDA 22% ตอนนี้ + operating leverage แต่หัก SBC ~6-9% และภาษีเมื่อ NOL หมด)
- Terminal growth: 3.0% (ธุรกิจ diagnostics ยังโตเหนือ GDP ได้เล็กน้อย แต่ moat ยังไม่ชัด จึงไม่ตั้งสูงกว่านี้)
- WACC: 12.9% = Rf 4.93% (10Y, Yahoo 12-10 จาก portfolio.md) + beta 1.6 x ERP 5%
  beta: Motley Fool 1.56 vs Yahoo 5Y 2.38 -> ใช้ 1.6 (ประมาณ — 5Y monthly พอง จากช่วงหุ้นเคยตกหนัก); บริษัท net cash จึงใช้ cost of equity ตรงๆ
- Diluted shares: 55.0M (Q3 weighted diluted 54,984,989)
- Net cash: $250.5M - contingent consideration $14.0M = $236.5M, ไม่มี borrowings

## DCF Calculation ($M, base)
| ปี | Revenue | FCF margin | FCF | PV @12.9% |
|---|---|---|---|---|
| 1 | 640.5 | 8% | 51.2 | 45.3 |
| 2 | 755.8 | 12% | 90.7 | 71.2 |
| 3 | 861.6 | 15% | 129.2 | 89.8 |
| 4 | 956.4 | 17% | 162.6 | 100.1 |
| 5 | 1,032.9 | 18% | 185.9 | 101.3 |

- PV Stage 1 = $407.7M
- Terminal value = 185.9 x 1.03 / (0.129-0.03) = $1,934M; PV = $1,054.5M
- EV = $1,462M; + net cash $236.5M = Equity $1,698M; / 55.0M = **$30.9**
- TV คิดเป็น ~72% ของ EV (ความไม่แน่นอนสูง)

## Fair Value
- Bear (WACC 13.9%, g 2.5%): **$27.3**
- **Base (WACC 12.9%, g 3.0%): $30.9**
- Bull (WACC 11.9%, g 3.5%): **$35.7**
- Cross-check: ถ้าไม่หัก SBC (add back ~6-7pt margin) base ≈ $41 — ยังต่ำกว่าราคามาก
- Reverse check: ราคา $81.17 (EV ≈ $4.2B) ต้องการ burdened FCF margin ปี 5 ราว 35%+ หรือ growth สูงกว่า fade นี้มาก

## เทียบราคาปัจจุบัน $81.17
🔴 Expensive — ราคาสูงกว่า Base FV ~+163% (Base FV ต่ำกว่าราคา ~62%); สูงกว่า Bull case ~+127%

## เทียบกับ Morningstar/GuruFocus
- Morningstar FV: ไม่พบ (locked) ⚪
- GuruFocus GF Value $15.64 (2025-04) stale ใช้ไม่ได้ ⚪
- Simply Wall St $93.50 เป็นข้อมูลประกอบ ไม่นับ — ต่างจาก conquest มาก (น่าจะใช้ growth/margin อ่อนไหวกว่า)
- **สรุป:** มี conquest แหล่งเดียวที่ใช้ได้ -> ต้องระบุ single-source; DCF ชี้ว่าราคาสะท้อนสมมติฐานที่โตสูงและ margin สูงกว่าที่ guide รองรับมาก. ข้อจำกัด: base FCF/margin path เป็นการประมาณ (ไม่มี FCF Q1/Q4 ที่ยืนยัน), beta เป็นการประมาณ, DCF ของหุ้นกำลังพลิกตัวมีความอ่อนไหวสูง

Sources: Motley Fool / Yahoo Finance (beta), 8-K 2026-10-29 (จาก brief)
