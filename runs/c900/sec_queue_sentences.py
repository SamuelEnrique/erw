"""Chain 900, part E (session 21017): the sentences a company's quarterly earnings releases (SEC Form 8-K, Item 2.02,
Exhibit 99.1) write about a queue of large loads, one file a release, printed with the release's date. No figure is
taken here: a person (or a later, company-specific rule, as runs/c900/oncor_queue.py's) reads them.

Through warehouse/connectors/sec_edgar.py's own client (the contact string from .env, never written here; a quarter
of a second apart). www.sec.gov's robots file was read at 12:12 UTC on 14 December 2026 (runs/c900/raw_oncor/sec_robots.txt):
/Archives/edgar/data allowed.

    python runs/c900/sec_queue_sentences.py <name> <CIK> [from YYYY-MM-DD]     list, fetch (once), print
"""
import html
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
spec = importlib.util.spec_from_file_location("sec_c900", os.path.join(ROOT, "warehouse", "connectors", "sec_edgar.py"))
sec = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sec)

name, cik = sys.argv[1], sys.argv[2].zfill(10)
since = sys.argv[3] if len(sys.argv) > 3 else "2023-01-01"
RAW = os.path.join(ROOT, "runs", "c900", f"raw_{name}")
os.makedirs(RAW, exist_ok=True)
c = sec.Client(print)
lst = os.path.join(RAW, "filings.json")
if os.path.exists(lst):
    fl = json.load(open(lst))
else:
    d = c.get(f"https://data.sec.gov/submissions/CIK{cik}.json").json()
    f = d["filings"]["recent"]
    fl = [dict(accession=a, filed=dt_, items=it) for fm, a, dt_, it in zip(f["form"], f["accessionNumber"], f["filingDate"], f["items"])
          if fm == "8-K" and "2.02" in (it or "") and dt_ >= since]
    print(f"{d.get('name')}: {len(fl)} earnings 8-Ks from {since}")
for x in fl:
    path = os.path.join(RAW, x["accession"] + ".htm")
    if os.path.exists(path):
        continue
    base = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{x['accession'].replace('-', '')}"
    ix = c.get(base + "/index.json")
    names = [i["name"] for i in ix.json().get("directory", {}).get("item", [])] if ix.status_code == 200 else []
    ex = [n for n in names if re.search(r"ex-?99(\.|_)?0?1\b|ex991|dex991|exhibit991|ex99-1|ex99_1", n, re.I) and n.lower().endswith((".htm", ".html"))]
    if not ex:
        ex = [n for n in names if re.search(r"99", n) and n.lower().endswith((".htm", ".html")) and "index" not in n]
    if not ex:  # releases named by quarter or as a release (PG&E's "q32026..."): any HTML file but the 8-K itself and the index
        ex = [n for n in names if n.lower().endswith((".htm", ".html")) and "index" not in n
              and not re.match(r"[a-z]+-\d{8}\.htm$", n) and re.search(r"earn|release|q[1-4]|press", n, re.I)]
    if not ex:
        print(f"{x['filed']}: no release exhibit in {names}")
        continue
    x["url"] = f"{base}/{ex[0]}"
    r = c.get(x["url"])
    print(f"{x['filed']}: {ex[0]} HTTP {r.status_code}, {len(r.content)} bytes")
    if r.status_code == 200:
        open(path, "wb").write(r.content)
json.dump(fl, open(lst, "w"), indent=1)
print(f"requests this run: {c.n}")
for x in sorted(fl, key=lambda y: y["filed"]):
    path = os.path.join(RAW, x["accession"] + ".htm")
    if not os.path.exists(path):
        continue
    s = open(path, encoding="utf-8", errors="replace").read()
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)))
    parts = re.split(r"(?<=[.;])\s+(?=[A-Z(])", t)
    hits = [p for p in parts if re.search(r"queue|pipeline", p, re.I) and re.search(r"load|data cent|interconnect|GW|gigawatt|MW", p, re.I)]
    print(f"== filed {x['filed']} {x.get('url', '')}")
    for p in hits:
        print("   " + p[:600])
