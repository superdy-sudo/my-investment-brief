# 💰 Conquest DCF: LFTO — 2026-12-12
*Independent bottom-up 2-stage DCF (Claude-only, ไม่อิงตัวเลข fair value จากแหล่งอื่น)*

## Assumptions
- Base FCF: $249.3M (TTM ถึง Q3'26, หลักจาก PR ใน brief) — **เป็น FCF หลังดอกเบี้ยแล้ว (levered FCF / FCFE-like)** ดอกเบี้ย 9M $93.3M
- วิธี: discount levered FCF ด้วย **cost of equity** → ผลลัพธ์คือ **Equity Value โดยตรง ไม่ลบ net debt ซ้ำ** (ลบหนี้ $1,021M อีกครั้งจะนับหนี้ซ้ำ)
- Growth fade (FCF): ปี1 22% → ปี2 18% → ปี3 14% → ปี4 10% → ปี5 7%
  เหตุผล: revenue โต +32-33% FY26 แต่ Q4 guide ชะลอเหลือ 26-28%; ad-tech มือถือผูกกับ ad budget และสัญญาลูกค้ายกเลิกได้ระยะสั้น (moat ไม่ชัด) จึง fade ตาม mean-reversion; FCF โตเร็วกว่า revenue ใน 1-2 ปีแรกเพราะ delever ทำให้ดอกเบี้ยลด (FCF โต +158% YoY ใน TTM) แต่ไม่ถือว่าคงอยู่ เพราะ swaps $850M หมดอายุ 12-31-2026 → collars ความเสี่ยงอัตราดอกเบี้ย (ตัวเลข fade เป็นการประมาณของผู้วิเคราะห์ ไม่ใช่ guidance)
- Terminal growth: 2.5% (กลางช่วง 2-3% ปกติ; ไม่ให้สูงกว่านี้เพราะ moat ยืนยันไม่ได้)
- Cost of equity: **11.8%** = risk-free 4.3% [ประมาณ ไม่ได้ดึงค่าจริงรอบนี้] + beta 1.5 [**ประมาณ** — หุ้น IPO ใหม่ Jun 2026 ไม่มี beta ประวัติยาว, ad-tech cyclical, net leverage 2.1x] × ERP 5.0%
- Diluted shares: 183M (basic 169.4M — ใช้ diluted ตามหลักระมัดระวัง; ส่วนต่างอาจรวม convertible preferred ของ General Atlantic)
- Net debt: ~$1,021M (ใช้เป็นข้อมูลอ้างอิง/ cross-check เท่านั้น ไม่ลบใน base case)

## DCF Calculation (base: Ke 11.8%, g 2.5%)
| ปี | FCF ($M) | PV @11.8% |
|---|---|---|
| 1 | 304.1 | 272 |
| 2 | 358.9 | 287 |
| 3 | 409.1 | 293 |
| 4 | 450.1 | 288 |
| 5 | 481.6 | 276 |
- PV Stage 1 รวม ≈ $1,416M
- Terminal value = 481.6 × 1.025 ÷ (0.118 − 0.025) = $5,307M → PV ≈ $3,039M (≈68% ของมูลค่ารวม)
- Equity Value ≈ $4,454M → ÷ 183M = **$24.34/หุ้น** (ถ้าใช้ basic 169.4M = $26.29)

## Fair Value
| Case | Ke / g | Equity ($M) | FV/หุ้น (183M) |
|---|---|---|---|
| Bear | 12.8% / 2.0% | 3,869 | **$21.14** |
| **Base** | 11.8% / 2.5% | 4,454 | **$24.34** |
| Bull | 10.8% / 3.0% | 5,263 | **$28.76** |

(Range แคบพอสมควร แต่ TV คิดเป็น ~68% จึงอ่อนไหวต่อ Ke/g; basic share count ขยับ FV ขึ้น ~8%)

## เทียบราคาปัจจุบัน $26.88 (ปิด 2026-12-11)
🟡 **Fair** — ราคาสูงกว่า Base FV +10.4% (อยู่ใน ±20%) ; ราคาสูงกว่า Bear +27%, ต่ำกว่า Bull −6.5% → ราคาตลาดพอดีกับกรณี optimistic เล็กน้อย ไม่มี margin of safety ชัดเจน (เน้น downside protection: Bear case ต่ำกว่าราคา 21%)

## Cross-check (ไม่ใช้เป็นผลหลัก)
ลอง unlevered: เติมดอกเบี้ยหลังภาษีกลับ (~$95M [ประมาณ]) → FCF ~$344M, WACC 9-10%, ลบ net debt $1,021M ได้ ~$34-43/หุ้น — **สูงกว่ามาก** เพราะสมมติ WACC ต่ำ/ดอกเบี้ยไม่ได้ปรับตามการ delever และ unlevered FCF ไม่ได้สะท้อนความเสี่ยง leverage; ไม่เชื่อถือเท่า levered ที่ใช้ Ke สะท้อน leverage + beta สูง แสดงให้เห็นว่าผลอ่อนไหวต่อวิธี/ WACC มาก

## เทียบกับ Morningstar/GuruFocus
- Morningstar FV: ไม่มี (ไม่พบค่าที่ใช้ได้ใน brief)
- GuruFocus GF Value: ไม่มี (GF Score 13/100 ไม่มี GF Value)
- **สรุป:** LFTO เป็น **single-source (conquest เท่านั้น)** ตามกฎ 2026-10-03 — ยืนยัน 2-ใน-3 ไม่ได้ ผลบ่งว่า Fair-to-slightly-rich ที่ $26.88 ภายใต้ assumption beta 1.5 / Rf 4.3% ที่เป็นค่าประมาณ ถ้า beta จริงต่ำกว่านี้ FV จะสูงขึ้น (Bull $28.76 ≈ Ke 10.8%)
