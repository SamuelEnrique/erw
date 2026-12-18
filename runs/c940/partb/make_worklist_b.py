"""Chain 940, Part B (session 26011): the second work list for runs/c925/sec_fetch.py --worklist: (1) the filings of
runs/c940/partb/missed_filings.csv (8-Ks under Item 8.01 as kind "event": the 8-K's body and any exhibit 99; 10-K/A
and 10-Q/A as "periodic"); (2) for Central Hudson Gas & Electric (CIK 18647, no SEC filing from 2024 in the SEC's bulk
submissions file of 26 November 2026), its parent Fortis Inc.'s (CIK 1666175) annual 40-F and the quarterly 6-Ks that
carry its management discussion and its investor presentation (kind "fd": every exhibit). From the same bulk file; no
request.
    python -I runs/c940/partb/make_worklist_b.py ZIP OUT.csv
"""
import csv, json, os, re, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
cols = ["slug", "cik", "sec_name", "form", "kind", "accession", "filed", "period", "primary_doc", "items", "url"]
out = []
for r in csv.DictReader(l for l in open(os.path.join(HERE, "missed_filings.csv"), encoding="utf-8") if not l.startswith("#")):
    r["kind"] = "event" if r["form"] == "8-K" else "periodic"
    out.append({k: r[k] for k in cols})
z = zipfile.ZipFile(sys.argv[1])
d = json.loads(z.read("CIK0001666175.json"))
rc = d["filings"]["recent"]
for i in range(len(rc["form"])):
    f, fd, pdoc = rc["form"][i], rc["filingDate"][i], rc["primaryDocument"][i]
    if fd < "2024-01-01":
        continue
    if f == "40-F" or (f == "6-K" and re.search(r"form6k|investorprese|fts-20\d\d0630", pdoc, re.I)):
        acc = rc["accessionNumber"][i]
        out.append(dict(slug="cenhud", cik="1666175", sec_name=d["name"], form=f, kind="periodic" if f == "40-F" else ("event" if pdoc.startswith("fts-") else "fd"),
                        accession=acc, filed=fd, period=rc["reportDate"][i], primary_doc=pdoc, items="",
                        url=f"https://www.sec.gov/Archives/edgar/data/1666175/{acc.replace('-', '')}/{pdoc}"))
with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
    f.write("# Chain 940, Part B (session 26011): the filings chain 925's work list did not hold (Item 8.01 8-Ks, amendments) and Fortis's 40-F and quarterly 6-Ks for Central Hudson. Written by runs/c940/partb/make_worklist_b.py from the SEC's bulk submissions file of 26 November 2026; no request.\n")
    w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
    w.writeheader()
    w.writerows(out)
from collections import Counter
print(len(out), Counter((o["slug"] == "cenhud", o["kind"]) for o in out))
