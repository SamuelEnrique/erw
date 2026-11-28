"""site/data/siting/large_load_rules.json at the audit and now: rules, changes and laws by status, the changes' dates and
states, and the two research files of changes (13 and 26 November). Standard library; writes nothing.
Usage: largeload.py <file at audit> <file now>"""
import collections
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))


def show(path):
    d = json.load(open(path, encoding="utf-8"))
    ch = d["changes"]
    print("==", os.path.basename(path), "built", d["built"], "retrieved", d["retrieved"])
    print("rules", len(d["rules"]), "held", len(d["held_rules"]), "| changes", len(ch), "held", len(d["held_changes"]),
          "| laws", len(d["laws"]), "held", len(d["held_laws"]))
    print("laws by status", dict(collections.Counter(x["status"] for x in d["laws"])))
    print("changes: first", min(c["date"] for c in ch), "last", max(c["date"] for c in ch), "| after 13 November:", [c["id"] for c in ch if c["date"] > "2026-11-13"])
    print("changes by state", dict(sorted(collections.Counter(c["state"] for c in ch).items())))
    print("changes by group", dict(collections.Counter(c["group"] for c in ch)))
    return d


for p in sys.argv[1:]:
    show(p)

for name in ("changes_2026-11-13.csv", "changes_2026-11-26.csv"):
    path = os.path.join(ROOT, "docs", "research", "large_load", name)
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    key = [k for k in rows[0] if "date" in k.lower()]
    print("==", name, len(rows), "rows; date columns", key)
a = {tuple(sorted(r.items())) for r in csv.DictReader(open(os.path.join(ROOT, "docs", "research", "large_load", "changes_2026-11-13.csv"), encoding="utf-8"))}
b = list(csv.DictReader(open(os.path.join(ROOT, "docs", "research", "large_load", "changes_2026-11-26.csv"), encoding="utf-8")))
idk = list(b[0].keys())[0]
ids_a = {dict(t)[idk] for t in a}
for r in b:
    if r[idk] not in ids_a:
        print("only in 26 November:", {k: v[:120] for k, v in r.items() if k in (idk, "utility", "state", "event_date", "date", "status", "what", "license")})
