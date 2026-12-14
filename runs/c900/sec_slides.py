"""Chain 900, part E (session 21019): a company's quarterly earnings slides (an HTML or PDF exhibit of the Form 8-K,
Item 2.02), fetched once each, and the words around a phrase printed. Through warehouse/connectors/sec_edgar.py's
client (robots of www.sec.gov read at 12:12 UTC on 14 December 2026).
    python runs/c900/sec_slides.py <name> <CIK> <from YYYY-MM-DD> <file-name regex> fetch
    python runs/c900/sec_slides.py <name> <CIK> <from> <regex> read "<phrase regex>" [chars]
"""
import html
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
name, cik, since, pat, cmd = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
RAW = os.path.join(ROOT, "runs", "c900", f"raw_{name}")
os.makedirs(RAW, exist_ok=True)
LIST = os.path.join(RAW, "slides.json")


def client():
    spec = importlib.util.spec_from_file_location("sec_c900", os.path.join(ROOT, "warehouse", "connectors", "sec_edgar.py"))
    sec = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sec)
    return sec.Client(print)


if cmd == "fetch":
    c = client()
    if os.path.exists(LIST):
        fl = json.load(open(LIST))
    else:
        d = c.get(f"https://data.sec.gov/submissions/CIK{cik.zfill(10)}.json").json()
        f = d["filings"]["recent"]
        fl = [dict(accession=a, filed=dt_) for fm, a, dt_, it in zip(f["form"], f["accessionNumber"], f["filingDate"], f["items"])
              if fm == "8-K" and "2.02" in (it or "") and dt_ >= since]
        print(f"{d.get('name')}: {len(fl)} earnings 8-Ks from {since}")
    for x in fl:
        if x.get("file"):
            continue
        base = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{x['accession'].replace('-', '')}"
        ix = c.get(base + "/index.json")
        names = [i["name"] for i in ix.json().get("directory", {}).get("item", [])] if ix.status_code == 200 else []
        sl = [n for n in names if re.search(pat, n, re.I) and n.lower().endswith((".htm", ".html", ".pdf"))]
        if not sl:
            print(f"{x['filed']}: none matching in {names}")
            x["file"] = "none"
            continue
        x["url"] = f"{base}/{sl[0]}"
        r = c.get(x["url"])
        x["file"] = x["accession"] + "_" + sl[0]
        print(f"{x['filed']}: {sl[0]} HTTP {r.status_code}, {len(r.content)} bytes")
        if r.status_code == 200:
            open(os.path.join(RAW, x["file"]), "wb").write(r.content)
    json.dump(fl, open(LIST, "w"), indent=1)
    print(f"requests this run: {c.n}")
else:
    phrase, chars = sys.argv[6], int(sys.argv[7]) if len(sys.argv) > 7 else 900
    for x in sorted(json.load(open(LIST)), key=lambda y: y["filed"]):
        p = os.path.join(RAW, x.get("file") or "none")
        if not os.path.exists(p):
            continue
        if p.lower().endswith(".pdf"):
            import subprocess
            t = subprocess.run(["pdftotext", "-layout", p, "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
            t = re.sub(r"[ \t]+", " ", t)
        else:
            s = open(p, encoding="utf-8", errors="replace").read()
            s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
            t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)))
        print(f"== filed {x['filed']} {x.get('url')}")
        for m in list(re.finditer(phrase, t))[:2]:
            print("   " + t[max(0, m.start() - 150): m.start() + chars].replace("\n", " | "))
