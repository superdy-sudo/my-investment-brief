# 💰 Conquest DCF: HHH — 2026-12-12
*Independent bottom-up 2-stage DCF (Claude-only, ไม่อิงตัวเลข fair value จากแหล่งอื่น)*

## สรุป: FCF-based DCF คำนวณไม่ได้อย่างเชื่อถือได้
**คำนวณไม่ได้เพราะ:**
1. ไม่มี FCF ที่ยืนยันได้ — 9M OCF $572.3M (จาก brief, แหล่งรอง ไม่ได้อ่าน 10-Q) แต่ไม่ทราบ capex/development spend; สำหรับ land developer การ develop ที่ดิน/condo อยู่ใน OCF (inventory) และ capex แยกกันตามการจัด classification จึงสรุป FCF ไม่ได้
2. OCF 9M ถูกพองจากรายการครั้งเดียว: condo closings, ขาย MUD receivables (เงินสด $177.6M), consolidate Vantage (insurance float ไม่ใช่ FCF ของ owner)
3. FY2025 (ก่อน Vantage) กับปัจจุบันเป็นคนละธุรกิจ → ไม่มี base ปีล่าสุดที่เปรียบเทียบได้; ผล organic: MPC EBT -56%, revenue ex-premiums ประมาณ -18% [อนุมาน]
4. Insurance holdco ต้อง value แบบ P/B / earnings power ไม่ใช่ FCF; ไม่ควรบวก restricted cash $0.87B เป็น cash ของผู้ถือหุ้น

## Illustrative cross-check (ไม่ใช่ FV, ความน่าเชื่อถือต่ำ)
ใช้ earnings to common เป็น proxy แทน FCF เพื่อดูลำดับขนาดเท่านั้น
- Base earnings ≈ $233M = $71.67 ÷ forward P/E 18.33 (Webull) × 59.72M หุ้น [อนุมาน, พึ่ง consensus ซึ่งรวม investment gains ที่ผันผวน]
- Growth fade: 6% / 5% / 4% / 3% / 3% (conservative — organic MPC อ่อน, TAM จำกัดที่ Las Vegas/Houston, โมเดลใหม่ยังไม่พิสูจน์)
- Terminal g 2.5% | Discount: risk-free ≈ 4.2% [ประมาณ — ไม่ได้ดึงค่าล่าสุด] + beta ≈ 1.3 [ประมาณ] × ERP 5% = ~10.7% (cost of equity ตรงๆ เพราะ proxy เป็น earnings หลังดอกเบี้ย/ปันผล preferred แล้ว จึงไม่ลบหนี้/preferred ซ้ำ)
- PV Stage 1 ≈ $991M; PV terminal ≈ $2,151M; รวม ≈ $3,142M ÷ 59.72M

| Case | WACC / g | Equity $M | $/share |
|---|---|---|---|
| Bear | 11.7% / 2.0% | ~2,695 | ~$45 |
| Base | 10.7% / 2.5% | ~3,142 | ~$53 |
| Bull | 9.7% / 3.0% | ~3,785 | ~$63 |

## เทียบราคาปัจจุบัน $71.67
⚪ **Reliability ต่ำ — ไม่ตัดสิน bucket อย่างเป็นทางการ** (ถ้าถือ illustrative base $53 ตามตัวอักษร = 🔴 Expensive +35%; แม้ bull $63 ก็ยังต่ำกว่าราคา)
ข้อควรระวัง: ขัดกับมุม asset-value (BVPS ≈ $66.53, P/B 0.86) — earnings proxy ต่ำกว่า book เพราะ ROIC ต่ำ (~3.8% [รอง]) และกำไรที่ปรับ one-off ยังไม่เห็น; book value อาจเป็นเพดานล่างที่เหมาะกว่าสำหรับ holdco นี้

## เทียบกับ Morningstar/GuruFocus
- Morningstar: ไม่มี FV; GuruFocus GF Value $84.37 (2025-07-06) stale → ไม่มีแหล่งให้เทียบ
- **สรุป:** conquest ไม่สามารถเป็นแหล่งที่ 3 ที่เชื่อถือได้ใน HHH; ควรรอ 10-Q (capex, EBITDA, interest) และ 1-2 ไตรมาสของ earnings power Vantage ก่อน
