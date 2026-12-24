# My First Project — US Stock Research System

## Project Purpose
ระบบวิจัยและติดตามหุ้น US สำหรับนักลงทุนระยะยาว (Naphat, Bangkok)
- วิเคราะห์หุ้นแบบ Moat-focused ถือธุรกิจดีระยะยาว
- อัปเดต Holdings และ Watchlist ทุกวันอัตโนมัติ
- หา Top Pick รายวัน → เถียงกับ Gemini (Bull vs Bear debate)
- แสดงผลใน showcase: https://capable-rabanadas-bd7540.netlify.app/

## Agent System
- **augustus** — WebSearch + ราคาหุ้นจาก Yahoo Finance + วิเคราะห์ข้อมูล
- **keen** — อ่าน 10-K SEC filing → fundamentals
- **bear** — เรียก Gemini API → หา bear case โต้แย้ง bull thesis
- **Skills:** /daily-brief (รัน pipeline ทั้งหมด), /company-brief

## File Structure
- `portfolio.md` — Holdings (shares, buy price), Kill Conditions, Watchlist
- `briefs/` — brief ทุกไฟล์เรียงตามวัน
- `sources/` — SEC filings, earnings data
- `showcase/index.html` — หน้าเว็บแสดงผล
- `archive/` — log เก่าที่ย้ายออกจาก portfolio.md (Top Pick notes, Prediction เดิม, Holdings log, Cash top-up log, Watchlist scan log) — portfolio.md เก็บเฉพาะสถานะปัจจุบัน + log ล่าสุด (กฎ rotation ดู daily-brief SKILL)

## How I work
- ตอบเป็นภาษาไทยเสมอ
- ถ้าไม่แน่ใจให้ถามก่อนทำ
- บันทึกผลลัพธ์ลงในไฟล์เสมอ อย่าแค่แสดงใน chat
- ราคาหุ้น → ดึงจาก Yahoo Finance (finance.yahoo.com/quote/TICKER) เสมอ ห้ามเดา

## My investing style
(ผู้ใช้ยืนยัน 2026-12-24 — กฎเต็มอยู่ที่ `portfolio.md` หัวข้อ Investment Style)
- ถือธุรกิจดีระยะยาว 3-5 ปีขึ้นไป ไม่ใช่ trader | เป้าหมาย: ชนะ S&P 500 ในช่วง 3-5 ปี
- พอร์ตกระจุก: เป้า 4 ตัว เพดาน 6 ตัว — ผู้ใช้รับความเสี่ยงได้สูง
- ขายเมื่อ thesis พัง | ราคาลง 20% จากราคาซื้อ = ทบทวน ไม่ใช่ขาย
- ห้าม leverage / options / เงินที่ต้องใช้ใน 3-5 ปี
- ผู้ใช้ยังเรียนรู้อยู่ — อธิบายเหตุผลด้วยภาษาง่าย และท้วงตรงๆ ถ้าเป้าหมายไม่สมจริง
- สนใจบริษัทที่มี moat ชัดเจน และ management น่าเชื่อถือ
- ไม่ชอบบริษัทที่ leverage สูงโดยไม่จำเป็น
- ถ้า valuation แพงเกินไป บอกตรงๆ อย่าเกลี้ยกล่อม
- ใช้ Morningstar Wide Moat + Quality Fund 13F เป็น primary screener

## Screener criteria
- **Sector:** ทุก sector (Tech, Healthcare, Consumer, Energy, Financials ฯลฯ)
- **Market cap:** Large cap ($10B+) และ Mid cap ($2B-$10B)
- **Valuation:** ไม่มี P/E limit แต่ต้องอธิบายได้ว่า premium สมเหตุสมผลกับ moat/growth
- **Geography:** US only (NYSE, NASDAQ)

## Current Holdings (ดูรายละเอียดใน portfolio.md)
- GWRE, PLTR, AVGO, IOT (ณ 2026-12-24) — จำนวนหุ้นและราคาซื้อให้อ่านจาก `portfolio.md` เท่านั้น

## Rules
- ห้ามแต่งตัวเลข — ทุก claim ต้องมี source + วันที่
- ห้ามทำนายราคา ห้าม buy/sell recommendation
- Kill condition (thesis พัง) trigger → แสดง 🚨 alert เสมอ (ไม่ขายอัตโนมัติ)

## Git — commit + push (2026-07-15)
- **Commit + push อัตโนมัติได้เลยหลัง /brief หรือ /daily-brief ทุกครั้ง ไม่ต้องถามก่อน** (ยืนยันโดยผู้ใช้ 2026-07-15) — repo `superdy-sudo/my-investment-brief` เป็น public และมีข้อมูลการเงินส่วนตัวอยู่แล้วเป็นปกติของ workflow นี้ ไม่ใช่การเปิดเผยครั้งใหม่
- **ห้าม commit `.env` และ `.claude/settings.local.json` เสมอ** — ไฟล์นี้เป็น local/อาจมี secret ให้ stage เฉพาะไฟล์ที่เกี่ยวข้องกับงาน (briefs/, portfolio.md, showcase/index.html, .claude/skills/) เท่านั้น
