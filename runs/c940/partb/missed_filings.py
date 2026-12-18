"""Chain 940, Part B (session 26011): the filings chain 925's work list did not hold. For every CIK of the work list,
the SEC's bulk submissions file on the data machine (warehouse/raw/sec_edgar/submissions_20261126.zip, the SEC's own
list as of 26 November 2026) gives its 10-K, 10-Q, 20-F and 40-F filings and its 8-Ks under Items 2.02, 7.01 or 8.01
from 1 January 2024; each one whose accession is not in runs/c925/filings_worklist.csv is written out. No request.
    python -I runs/c940/partb/missed_filings.py ZIP OUT.csv
"""
import csv, json, os, sys, zipfile
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WL = os.path.join(HERE, "..", "..", "c925", "filings_worklist.csv")
wl = list(csv.DictReader(l for l in open(WL, encoding="utf-8") if not l.startswith("#")))
have = {r["accession"] for r in wl}
ciks = {}
for r in wl:
    ciks.setdefault(int(r["cik"]), r["slug"])
z = zipfile.ZipFile(sys.argv[1])
out, per = [], {}
for cik, slug in sorted(ciks.items(), key=lambda x: x[1]):
    d = json.loads(z.read(f"CIK{cik:010d}.json"))
    r = d.get("filings", {}).get("recent", {})
    n = len(r.get("form", []))
    if d.get("filings", {}).get("files"):
        pass  # older pages hold filings before the recent list's first; the recent list reaches back past 2024 for these filers
    for i in range(n):
        f, fd, items = r["form"][i], r["filingDate"][i], r.get("items", [""] * n)[i] or ""
        if fd < "2024-01-01":
            continue
        keep = f in ("10-K", "10-Q", "20-F", "40-F", "10-K/A", "10-Q/A") or (f == "8-K" and any(x in items.split(",") for x in ("2.02", "7.01", "8.01")))
        if keep and r["accessionNumber"][i] not in have:
            acc = r["accessionNumber"][i]
            out.append(dict(slug=slug, cik=cik, sec_name=d.get("name"), form=f, accession=acc, filed=fd, period=r["reportDate"][i],
                            primary_doc=r["primaryDocument"][i], items=items,
                            url=f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}/{r['primaryDocument'][i]}"))
            per[slug] = per.get(slug, 0) + 1
    oldest = min(r["filingDate"]) if n else ""
    if oldest > "2024-01-01":
        print(f"note: {slug} {cik}: the recent list starts {oldest}; older filings are on another page of its submissions")
with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
    f.write("# Chain 940, Part B (session 26011): filings from 2024 in the SEC's bulk submissions file of 26 November 2026 that runs/c925/filings_worklist.csv does not hold (10-K, 10-Q, 20-F, 40-F; 8-K Items 2.02, 7.01, 8.01). Written by runs/c940/partb/missed_filings.py; no request.\n")
    w = csv.DictWriter(f, fieldnames=list(out[0]) if out else ["slug"], lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(len(out), "filings not in the work list;", sorted(per.items(), key=lambda x: -x[1]))
from collections import Counter
print(Counter((o["form"], o["items"]) for o in out).most_common(20))
