# 💰 Conquest DCF: ASML — 2026-12-18
*Independent bottom-up 2-stage DCF (Claude-only, ไม่อิงตัวเลข fair value จากแหล่งอื่น) — REFRESH ต่อจาก briefs/ASML-conquest-2026-10-20.md (ไม่มีงบใหม่ตั้งแต่ Q3 2026; อัปเดตเฉพาะ macro input: rf, FX, ราคา)*

## Assumptions

- **Base FCF (FY2026E, ปี 0):** revenue midpoint guidance FY2026 €44-45B = **€44.5B** [SEC 6-K 2026-10-14 ผ่าน briefs/ASML-2026-12-18.md] × FCF margin 27.5% = **€12.24B** (FY2025 actual 27.67% [GuruFocus ผ่าน brief])
- **Growth fade (ปี 1-5, FY2027-2031):** +12% → +8% → +6% → +5% → +4%
  - **เปิดเผย: สมมติฐานเหมือนรอบ 2026-10-20 ทุกตัว (growth fade, FCF margin, terminal g, beta, ERP)** — ตั้งใจเพื่อแยกผลของ input ที่เปลี่ยน (rf, FX) ออกจากการเปลี่ยน view และเพราะไม่มีข้อมูลพื้นฐานใหม่ (ไม่มีงบใหม่, ไม่มี 2027 guide, ไม่มี 2030 target ใหม่ ตาม brief 12-18)
  - เหตุผล: revenue ปี 2031 ในโมเดล = €62.3B ใกล้ขอบบนกรอบ 2030 เดิม (€44-60B) → self-consistent; Q4 guide €14.2-15.2B (annualized ≈ €58.8B) ชี้ว่า fade ปี1 +12% อาจ conservative → ทดสอบใน Supplemental
- **FCF margin:** 28% → 28.5% → 29% → 29.5% → 30% (สอดคล้อง GM guide ~56%)
- **Terminal growth: 3%** (ผูก long-run GDP/inflation; semi capex cyclical จึงไม่สูงกว่านี้)
- **WACC = 11.985% ≈ 11.99%:** rf 4.985% (10Y ^TNX 2026-12-18 [Yahoo]) + beta 1.4 × ERP 5% = 4.985% + 7.0% — ใช้ cost of equity ตรงๆ (net cash)
  - **beta 1.4 เป็นค่าประมาณการ ไม่ได้ดึงใหม่รอบนี้** (คงเดิมจากรอบก่อน)
- **Net cash: €10.8B** (Q3 2026 [SEC 6-K ผ่าน brief]) — ไม่ได้ปรับตาม buyback ไตรมาส 4 / FCF ที่สะสมหลัง Q3
- **Shares: ~383.0M** (NI €4.96B ÷ EPS €12.95) — ไม่ได้ปรับ buyback หลัง Q3
- **FX EUR/USD: 1.0678** [Yahoo EURUSD=X 2026-12-18]
- **ราคา ADR: $1,386.76** [Yahoo chart API 2026-12-18 ~10:12 ET intraday]

## DCF Calculation (หน่วย €B, WACC 11.985%)

| ปี | Revenue | FCF margin | FCF | Discount factor | PV |
|---|---|---|---|---|---|
| Base (FY26E) | 44.50 | 27.5% | 12.24 | - | - |
| ปี1 (FY27) | 49.84 | 28.0% | 13.96 | 0.893 | 12.46 |
| ปี2 (FY28) | 53.83 | 28.5% | 15.34 | 0.797 | 12.23 |
| ปี3 (FY29) | 57.06 | 29.0% | 16.55 | 0.712 | 11.78 |
| ปี4 (FY30) | 59.91 | 29.5% | 17.67 | 0.636 | 11.24 |
| ปี5 (FY31) | 62.31 | 30.0% | 18.69 | 0.568 | 10.61 |

**Base (WACC 11.985%, g 3%):**
- Terminal Value = 18.69 × 1.03 / (0.11985 − 0.03) = €214.3B
- PV FCF ปี1-5 = €58.3B | PV TV = €121.7B | EV = €180.0B
- + Net cash €10.8B = Equity €190.8B
- ÷ 383.0M = **€498.2/share → $531.9/share** (× 1.0678)

## Fair Value (WACC ±1pp, g ±0.5pp)

| Case | WACC | g | EV (€B) | Equity (€B) | €/share | $/share |
|---|---|---|---|---|---|---|
| Bear | 12.985% | 2.5% | 156.1 | 166.9 | €435.7 | **$465.3** |
| **Base** | 11.985% | 3.0% | 180.0 | 190.8 | **€498.2** | **$531.9** |
| Bull | 10.985% | 3.5% | 213.4 | 224.2 | €585.3 | **$625.0** |

## เทียบราคาปัจจุบัน $1,386.76

🔴 **Expensive** — ราคาสูงกว่า Base FV **+161%** (2.61x) และสูงกว่า Bull ($625.0) **+122%**

## Supplemental (ไม่ใช่ base — growth สูงขึ้นปี 1-2 จาก exit-rate Q4)

fade +25% / +15% / +8% / +5% / +4% (สมมติเพื่อทดสอบ ไม่ใช่ guidance; revenue 2031 = €75.4B เกินกรอบ 2030 เดิมชัดเจน), margin/terminal เดิม:
- Bear $553.0 (€517.9) | Base **$633.7** (€593.4) | Bull $746.3 (€698.9)
- ราคา $1,386.76 ยังสูงกว่า Base ~+119% → bucket 🔴 ไม่เปลี่ยน

## Sensitivity เพิ่ม (beta — ค่าประมาณ)

- beta 1.2 (WACC 10.985%) → Base $596.2; beta 1.0 (WACC 9.985%) → Base $679.0 (g 3%, fade base) — แม้ beta ต่ำสุดที่สมเหตุสมผล ราคายังสูงกว่า ~+104%

## สิ่งที่เปลี่ยนจากรอบ 2026-10-20 (base $551.6 → $531.9, -3.6%; € 491.0 → 498.2, +1.5%)

- **rf 5.12% → 4.985%** → WACC 12.12% → 11.985% (-0.135pp): base € +1.5% (€491.0 → €498.2) ปัจจัยบวก
- **FX 1.1233 → 1.0678** (EUR อ่อนลง ~4.9%): ลดมูลค่าเป็น USD ประมาณ -4.9% → ปัจจัยลบหลัก; สุทธิ $ ลดลง
- ราคา ADR $1,638.84 → $1,386.76 (-15.4%): ยัง Expensive; ส่วนเกิน +197% → +161%
- สมมติฐานอื่นทั้งหมด (growth, margin, g, beta, ERP, net cash, shares, base FCF) **ไม่เปลี่ยน**

## เทียบกับแหล่งอื่น (เพื่อเปรียบเทียบเท่านั้น ไม่ใช่ input) [ตาม brief 12-18]

- Morningstar FV €1,800 ≈ $1,922 (€ × FX 1.0678; ตัวเลข ADR $2,050 ณ 2026-09-24 [รอง]) — สูงกว่า conquest base ~3.6 เท่า
- GuruFocus GF Value $1,408.88 (2026-12-17 [รอง]); $1,420.19 (12-14 [หลัก-GF]) — ใกล้ราคาตลาด, สูงกว่า conquest ~2.6 เท่า
- สรุป: conquest ต่ำสุดในสามแหล่งอย่างมีนัยสำคัญ — อ่านเป็น "ราคาปัจจุบันฝังสมมติฐาน growth runway ยาวกว่า / discount rate ต่ำกว่ามาก" ไม่ใช่ราคาเป้าหมายแม่นยำ

## ข้อจำกัด

1. **ไม่มีข้อมูลพื้นฐานใหม่** — fundamentals ทั้งหมดคือ Q3 2026 (ประกาศ 10-14); net cash/shares ไม่ปรับตาม buyback/FCF หลัง Q3; Q4 earnings คาด 2027-01-27 [Webull รอง]
2. **beta 1.4 เป็นค่าประมาณ ไม่ได้ดึงใหม่** — WACC เป็นตัวกดมูลค่าหลัก; ERP 5% เป็นกลางช่วง 4-6%
3. **Growth fade ตรึงเท่ารอบ 10-20** — Q4 guide annualized (~€58.8B) และ "demand > supply ถึง 2028" ชี้ว่าอาจ conservative; ไม่มี 2027 guide / 2030 target ใหม่ จึงไม่ปรับ (ดู Supplemental)
4. **FCF margin 27.5% ใช้ค่า FY2025 เป็นฐาน** — FY2026 FCF จริงยังไม่ทราบ; capex สำหรับ capacity expansion 2028 อาจกดหรือเพิ่ม FCF
5. **MATCH Act / NDAA ไม่รวมในโมเดล** — ยังไม่ผ่าน (ติด House rule vote 12-10, 12-15; สมัยประชุมสิ้นสุด 3 ม.ค. 2027); ความเสี่ยงรายได้ ~16% worst case (Bernstein [รอง]) เป็น downside เพิ่ม
6. **DCF 2-stage 5 ปีอ่อนไหวต่อ terminal value (~68% ของ EV)**; ไม่ได้โมเดล cyclicality ของ semi capex
7. ราคา $1,386.76 เป็น intraday (~10:12 ET) ไม่ใช่ราคาปิด; FX เป็น spot ณ วันนั้น; ADR/ordinary share ratio 1:1 สมมติ
