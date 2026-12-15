"""Reproduces the card's numbers from its CSV (ERW Research, large_load_waits_stated). Python 3, pandas.

Each row is one statement of a wait, as a public document writes it (duration_as_stated), with who stated it, the
document's date, its title, page and link. The numbers are counts only: no duration is added, averaged or ranked.
"""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_large_load_waits_stated.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, keep_default_na=False, dtype=str)
known = {"measured": "measured", "expected": "expected", "general statement": "general_statement",
         "what happened, no duration written": "no_duration_written"}
print("statements=%d" % len(d))
for value, key in known.items():
    print("%s=%d" % (key, (d["wait_basis"] == value).sum()))
other = int((~d["wait_basis"].isin(list(known))).sum())
if other:
    print("other_basis=%d" % other)
print("documents=%d" % d["source_url"].nunique())
print("entities=%d" % d["parties"].nunique())
days = sorted(x for x in d["event_date"] if x.strip())
print("oldest_document=%s" % (days[0] if days else ""))
print("newest_document=%s" % (days[-1] if days else ""))
