"""Chain 940, Part D (session 26012): the work list of 2022 and 2023 for runs/c925/sec_fetch.py --worklist: for every CIK
of chain 925's work list and Part B's (Fortis for Central Hudson), the same kinds chain 925 read (10-K, 10-Q, 20-F,
40-F as "periodic"; 8-K under Item 2.02 as "earnings"; 8-K under Item 7.01 as "fd"; Fortis's quarterly 6-Ks as Part B
read them), filed 1 January 2022 to 31 December 2023. From the SEC's bulk submissions file on the data machine
(warehouse/raw/sec_edgar/submissions_20261126.zip: each filer's recent list and its older pages); no request.
    python -I runs/c940/partd/make_worklist_d.py ZIP OUT.csv
"""
import csv, json, os, re, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
C925 = os.path.join(HERE, "..", "..", "c925")
cols = ["slug", "cik", "sec_name", "form", "kind", "accession", "filed", "period", "primary_doc", "items", "url"]
rd = lambda p: [r for r in csv.DictReader(l for l in open(p, encoding="utf-8") if not l.startswith("#"))]
wl = rd(os.path.join(C925, "filings_worklist.csv")) + rd(os.path.join(HERE, "..", "partb", "worklist_b.csv"))
ciks = {}
for r in wl:
    ciks.setdefault(int(r["cik"]), r["slug"])
z = zipfile.ZipFile(sys.argv[1])
names = set(z.namelist())
out, seen = [], set()
for cik, slug in sorted(ciks.items(), key=lambda x: x[1]):
    d = json.loads(z.read(f"CIK{cik:010d}.json"))
    pages = [d["filings"]["recent"]] + [json.loads(z.read(f["name"])) for f in d["filings"].get("files", []) if f["name"] in names
                                        and f.get("filingTo", "9999") >= "2022-01-01" and f.get("filingFrom", "0000") <= "2023-12-31"]
    for r in pages:
        n = len(r.get("form", []))
        for i in range(n):
            f, fd, items, pdoc = r["form"][i], r["filingDate"][i], (r.get("items") or [""] * n)[i] or "", r["primaryDocument"][i]
            if not ("2022-01-01" <= fd <= "2023-12-31"):
                continue
            its = items.split(",")
            if f in ("10-K", "10-Q", "20-F", "40-F"):
                kind = "periodic"
            elif f == "8-K" and "2.02" in its:
                kind = "earnings"
            elif f == "8-K" and "7.01" in its:
                kind = "fd"
            elif cik == 1666175 and f == "6-K" and re.search(r"form6k|investorprese|fts-20\d\d0630", pdoc, re.I):
                kind = "event" if pdoc.startswith("fts-") else "fd"
            else:
                continue
            acc = r["accessionNumber"][i]
            if acc in seen:
                continue
            seen.add(acc)
            out.append(dict(slug=slug, cik=cik, sec_name=d.get("name"), form=f, kind=kind, accession=acc, filed=fd, period=r["reportDate"][i],
                            primary_doc=pdoc, items=items, url=f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}/{pdoc}"))
with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
    f.write("# Chain 940, Part D (session 26012): the same filers' 2022 and 2023 filings of the kinds chain 925 read. Written by runs/c940/partd/make_worklist_d.py from the SEC's bulk submissions file of 26 November 2026; no request.\n")
    w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
    w.writeheader()
    w.writerows(out)
from collections import Counter
print(len(out), "filings;", Counter(o["kind"] for o in out), "; parents:", len({o["slug"] for o in out}))
print(sorted(Counter(o["slug"] for o in out).items()))
