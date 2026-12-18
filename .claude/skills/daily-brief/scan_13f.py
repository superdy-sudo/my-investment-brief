#!/usr/bin/env python3
"""13F Quality-Fund Screener (เพิ่ม 2026-12-18)

หาหุ้นที่กองทุนคุณภาพ/growth ชื่อดังถือหรือเพิ่งซื้อ จาก SEC 13F-HR ล่าสุด (แหล่งหลัก EDGAR)
ใช้เป็น "ตัวหา candidate" เสริม Finviz — ผลที่ได้ยังไม่ผ่าน /brief ห้ามใช้เป็น fact เดี่ยวใน Layer ใดๆ

ใช้:
  python .claude/skills/daily-brief/scan_13f.py              # ใช้ cache ถ้าไม่มี filing ใหม่ (เช็ค EDGAR เบาๆ)
  python .claude/skills/daily-brief/scan_13f.py --classify   # + จัดกลุ่มด้วย scan_filter.py (HOLDING/BRIEFED/NEVER-SEEN ...)
  python .claude/skills/daily-brief/scan_13f.py --refresh    # ดึง filing ใหม่ทั้งหมดทิ้ง cache
  python .claude/skills/daily-brief/scan_13f.py --min-funds 2 --min-weight 2.0

ข้อจำกัดที่ต้องรู้ (อย่าตีความเกินจริง):
- 13F ล่าช้าได้ถึง ~45 วันหลังสิ้นไตรมาส (Q3 → ยื่นภายใน ~11-14 พ.ย.; Q4 → ~14 ก.พ.) = ข้อมูลเปลี่ยนแค่ไตรมาสละครั้ง
- ครอบคลุมเฉพาะ long equity ที่ US-listed — ไม่เห็น short / ตลาดนอกสหรัฐ
- กองทุนถือ ≠ thesis ถูก (ดู "Guru Holdings" ใน brief SKILL: ใช้เป็นหลักฐานเสริมเท่านั้น)
- ticker มาจาก OpenFIGI (CUSIP→ticker) ถ้าแปลงไม่ได้จะแสดง "?" พร้อมชื่อบริษัท
"""
import argparse, json, os, re, subprocess, sys, time, urllib.request, urllib.error
import xml.etree.ElementTree as ET

UA = "StockResearchBot/1.0 (personal research script)"  # ประกาศตัวเป็น bot ทั่วไป ไม่ใส่ข้อมูลส่วนตัว
STATE = os.path.join(".claude", "state")
CACHE = os.path.join(STATE, "13f-cache.json")
TICKMAP = os.path.join(STATE, "cusip-ticker.json")

# CIK ยืนยันกับ data.sec.gov/submissions แล้ว 2026-12-18 (ชื่อตรง + มี 13F-HR ล่าสุด)
# กลุ่ม quality (ตาม CLAUDE.md: Buffett/Fundsmith style) + growth (ตาม Investment Style ปัจจุบัน)
FUNDS = {
    "Berkshire Hathaway": (1067983, "quality"),
    "Fundsmith": (1569205, "quality"),
    "Akre Capital": (1112520, "quality"),
    "Polen Capital": (1034524, "quality"),
    "Baillie Gifford": (1088875, "growth"),
    "Coatue": (1135730, "growth"),
    "Altimeter": (1541617, "growth"),
    "Durable Capital": (1798849, "growth"),
    "Lone Pine": (1061165, "growth"),
}


def http(url, data=None, headers=None, retries=3):
    h = {"User-Agent": UA}
    if headers:
        h.update(headers)
    for i in range(retries):
        try:
            req = urllib.request.Request(url, data=data, headers=h)
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and i < retries - 1:
                time.sleep(3 * (i + 1))
                continue
            raise
        except Exception:
            if i < retries - 1:
                time.sleep(2)
                continue
            raise


def load(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False)


def latest_13f(cik, n=2):
    d = json.loads(http(f"https://data.sec.gov/submissions/CIK{cik:010d}.json"))
    r = d["filings"]["recent"]
    out = []
    for i, form in enumerate(r["form"]):
        if form == "13F-HR":  # ไม่รวม /A เพื่อกันซ้ำ
            out.append({"acc": r["accessionNumber"][i], "report": r["reportDate"][i], "filed": r["filingDate"][i]})
            if len(out) >= n:
                break
    return d["name"], out


def parse_infotable(cik, acc):
    base = f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}/"
    idx = json.loads(http(base + "index.json"))
    xmls = [x for x in idx["directory"]["item"] if x["name"].lower().endswith(".xml") and "primary_doc" not in x["name"].lower()]
    if not xmls:
        raise RuntimeError("ไม่พบ infotable xml")
    # ไฟล์ infotable มักใหญ่สุด
    xmls.sort(key=lambda x: int(x["size"] or 0), reverse=True)
    root = ET.fromstring(http(base + xmls[0]["name"]))
    hold = {}
    for e in root.iter():
        if not e.tag.endswith("infoTable"):
            continue
        g = lambda t: next((c.text for c in e.iter() if c.tag.endswith(t) and c.text), None)
        if g("putCall"):  # ข้าม option
            continue
        cusip = (g("cusip") or "").strip().upper()
        if not cusip:
            continue
        val = float(g("value") or 0)
        sh = float(g("sshPrnamt") or 0)
        h = hold.setdefault(cusip, {"name": (g("nameOfIssuer") or "").strip(), "value": 0.0, "shares": 0.0})
        h["value"] += val
        h["shares"] += sh
    return hold


def get_fund(name, cik, refresh, cache):
    fname, fl = latest_13f(cik, 2)
    if not fl:
        return None
    ent = cache.get(name)
    if ent and not refresh and ent.get("acc") == fl[0]["acc"]:
        return ent
    ent = {"cik": cik, "acc": fl[0]["acc"], "report": fl[0]["report"], "filed": fl[0]["filed"],
           "hold": parse_infotable(cik, fl[0]["acc"]), "prev_report": None, "prev": {}}
    if len(fl) > 1:
        try:
            ent["prev_report"] = fl[1]["report"]
            ent["prev"] = parse_infotable(cik, fl[1]["acc"])
        except Exception as ex:
            print(f"  (prev 13F ของ {name} อ่านไม่ได้: {ex})", file=sys.stderr)
    cache[name] = ent
    return ent


def map_cusips(cusips, tmap):
    todo = [c for c in cusips if c not in tmap]
    for i in range(0, len(todo), 10):  # OpenFIGI ไม่มี key = 10 jobs/request, ~25 req/นาที
        chunk = todo[i:i + 10]
        body = json.dumps([{"idType": "ID_CUSIP", "idValue": c} for c in chunk]).encode()
        try:
            res = json.loads(http("https://api.openfigi.com/v3/mapping", data=body, headers={"Content-Type": "application/json"}))
        except Exception as ex:
            print(f"  (OpenFIGI ล้ม: {ex})", file=sys.stderr)
            time.sleep(5)
            continue
        for c, r in zip(chunk, res):
            pick = None
            for d in r.get("data", []) or []:
                if d.get("exchCode") == "US" and d.get("securityType") == "Common Stock":
                    pick = d
                    break
            tmap[c] = {"ticker": pick["ticker"], "type": "Common Stock"} if pick else {"ticker": None, "type": (r.get("data") or [{}])[0].get("securityType", "?")}
        time.sleep(2.6)
    return tmap


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--classify", action="store_true")
    ap.add_argument("--min-funds", type=int, default=2, help="จำนวนกองทุนขั้นต่ำที่ถือ (ถ้าไม่ใช่ NEW/ADD เด่น)")
    ap.add_argument("--min-weight", type=float, default=2.0, help="% น้ำหนักในพอร์ตกองทุนขั้นต่ำสำหรับ NEW/ADD ที่ 1 กองทุนก็นับ")
    ap.add_argument("--top", type=int, default=40)
    a = ap.parse_args()

    cache = load(CACHE, {})
    funds = {}
    for name, (cik, grp) in FUNDS.items():
        try:
            ent = get_fund(name, cik, a.refresh, cache)
        except Exception as ex:
            print(f"✗ {name}: {ex}", file=sys.stderr)
            continue
        if ent:
            funds[name] = (ent, grp)
            time.sleep(0.3)
    save(CACHE, cache)
    if not funds:
        print("ไม่มีข้อมูล 13F (ทุกกองทุนดึงไม่ได้)")
        return

    rows = {}  # cusip -> info
    for name, (ent, grp) in funds.items():
        tot = sum(h["value"] for h in ent["hold"].values()) or 1
        ptot = sum(h["value"] for h in ent["prev"].values()) or 1
        for cusip, h in ent["hold"].items():
            w = h["value"] / tot * 100
            p = ent["prev"].get(cusip)
            if not ent["prev"]:
                st = "?"
            elif not p or p["shares"] == 0:
                st = "NEW"
            else:
                ch = h["shares"] / p["shares"] - 1
                st = "ADD" if ch >= 0.20 else "TRIM" if ch <= -0.20 else "HOLD"
            r = rows.setdefault(cusip, {"name": h["name"], "f": []})
            r["f"].append((name, grp, w, st))

    # เลือก candidate ก่อนแปลง ticker (ลดจำนวน CUSIP ที่ต้องเรียก OpenFIGI)
    cand = {}
    for cusip, r in rows.items():
        nf = len(r["f"])
        strong = [x for x in r["f"] if x[3] in ("NEW", "ADD") and x[2] >= a.min_weight]
        if nf >= a.min_funds or strong:
            cand[cusip] = r
    tmap = map_cusips(list(cand), load(TICKMAP, {}))
    save(TICKMAP, tmap)

    out = []
    for cusip, r in cand.items():
        t = tmap.get(cusip, {})
        if not t.get("ticker"):
            continue  # ไม่ใช่ US common stock (ETF/ADR/ตลาดนอก) → ตัด (geography US only)
        nf = len(r["f"])
        nnew = sum(1 for x in r["f"] if x[3] == "NEW" and x[2] >= 1.0)
        nadd = sum(1 for x in r["f"] if x[3] == "ADD" and x[2] >= 1.0)
        maxw = max(x[2] for x in r["f"])
        score = nf * 2 + nnew * 3 + nadd * 2 + min(maxw, 10) * 0.3
        out.append((score, t["ticker"], r["name"], nf, r["f"]))
    out.sort(reverse=True)
    out = out[: a.top]

    print("13F Quality-Fund Screener — ข้อมูลล่าสุดต่อกองทุน:")
    for name, (ent, grp) in funds.items():
        print(f"  {name:20s} [{grp}] quarter {ent['report']} (ยื่น {ent['filed']}) holdings {len(ent['hold'])}")
    print(f"\nเกณฑ์: ถือ ≥{a.min_funds} กองทุน หรือ NEW/ADD(≥20% shares) ที่น้ำหนัก ≥{a.min_weight}% | ตัด ETF/ADR/ต่างประเทศ\n")
    groups = {}
    if a.classify and out:
        inp = " ".join(t for _, t, _, _, _ in out)
        p = subprocess.run([sys.executable, os.path.join(".claude", "skills", "daily-brief", "scan_filter.py")], input=inp, capture_output=True, text=True, encoding="utf-8")
        for line in p.stdout.splitlines():
            parts = line.split("\t")
            if len(parts) >= 2:
                groups[parts[0]] = parts[1]
    for score, tk, nm, nf, fl in out:
        det = "; ".join(f"{n.split()[0]} {w:.1f}% {s}" for n, g, w, s in sorted(fl, key=lambda x: -x[2])[:4])
        g = f" | {groups.get(tk, '—')}" if a.classify else ""
        print(f"{tk:6s} {nm[:28]:28s} {nf} กองทุน | {det}{g}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
