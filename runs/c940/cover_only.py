"""Chain 940 (session 26023, C940-314): the Forms 8-K of which no document was read, because the
filing's index names no document but the 8-K itself, which the rule of what is read leaves out as the cover (an Item 7.01
filing: every document but its cover; an Item 2.02 filing: its exhibits 99, releases and presentations). Read from
runs/c925/extract/manifest.csv (each 8-K's index), with the items and primary document from the work lists. No request, no model.
    python -I runs/c940/cover_only.py OUT_CSV
"""
import csv, glob, json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
C925 = os.path.join(HERE, "..", "c925")
out = sys.argv[1]
M = [r for r in csv.DictReader(ln for ln in open(os.path.join(C925, "extract", "manifest.csv"), encoding="utf-8") if not ln.startswith("#"))]
read = {m["accession"] for m in M if m["kind"] != "index" and m["status"] == "200"}
W = {}
for wp in (os.path.join(C925, "filings_worklist.csv"), os.path.join(HERE, "worklist_all.csv")):  # items and primary document
    if os.path.exists(wp):
        W.update({r["accession"]: r for r in csv.DictReader(ln for ln in open(wp, encoding="utf-8") if not ln.startswith("#"))})
rows = []
for m in M:  # every filing whose documents were found from its index: an 8-K
    if m["kind"] != "index" or m["accession"] in read:
        continue
    empty = m["status"] == "200" and json.loads(m["exhibits"] or "[]") == []
    w = W.get(m["accession"], {})
    rows.append(dict(slug=m["slug"], form=m["form"], kind=w.get("kind", ""), items=w.get("items", ""), accession=m["accession"], filed=m["filed"],
                     primary_doc=w.get("primary_doc", ""), url=w.get("url", ""), index_status=m["status"], index_fetched_utc=m["fetched_utc"],
                     why="the index names no document but the 8-K itself" if empty else f"the index answered {m['status']}; no document read"))
with open(out, "w", newline="", encoding="utf-8") as f:
    f.write("# Chain 940 (C940-314): Forms 8-K of which no document was read: the filing's index names no document but the 8-K\n"
            "# itself, left out as the cover, or the index was not answered. Their text is not read. Built by runs/c940/cover_only.py; no request.\n")
    wr = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["slug"], lineterminator="\n")
    wr.writeheader()
    wr.writerows(rows)
from collections import Counter
print(f"8-K indexes {sum(1 for m in M if m['kind'] == 'index')}; no document read {len(rows)}")
print(Counter(r["why"] for r in rows))
print(Counter(r["kind"] for r in rows), Counter(r["filed"][:4] for r in rows))
print(len({r["slug"] for r in rows}), "parents")
