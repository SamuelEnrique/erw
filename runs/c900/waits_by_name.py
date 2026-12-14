"""Chain 900, part E (session 21028): large_load_waits, request to energized, split by whether any name the request
carried (request_name or request_names_seen) says "data center", "data centre", "data load", "crypto", "bitcoin" or
"hyperscale". A name is the publisher's words; a request with no such word may still be a data centre, so the split is
by name, not by use. By the summary's rules: requests, measured, lower bounds; the medians of the shorter and the
longer ends of the measured ranges, in months of 30.4375 days, only where five or more are measured. No request named.
    python runs/c900/waits_by_name.py [table.csv]
"""
import sys

import pandas as pd

MONTH = 30.4375
PAT = r"(?i)data ?cent(?:er|re)|data load|crypto|bitcoin|hyperscal"


def read(p):
    n = 0
    with open(p, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return pd.read_csv(p, skiprows=n, low_memory=False)


path = sys.argv[1] if len(sys.argv) > 1 else "warehouse/output/large_load_waits.csv"
d = read(path)
d = d[d.interval == "request to energized"].copy()
names = d.request_name.fillna("").astype(str) + " " + d.request_names_seen.fillna("").astype(str)
d["named"] = names.str.contains(PAT, regex=True).map({True: "name says data centre", False: "no such word"})
print(f"{path}: request to energized, by publisher and by name")
print(f"{'publisher':45s} {'name':22s} {'requests':>8s} {'measured':>8s} {'lower':>6s}  median months (at least to at most); lower bounds' median days_at_least")
for (pub, nm), g in d.groupby(["entity_group", "named"]):
    m = g[g.label == "measured"]
    lo = g[g.label.astype(str).str.startswith("lower")]
    med = (f"{m.days_at_least.median() / MONTH:.2f} to {m.days_at_most.median() / MONTH:.2f}"
           if len(m) >= 5 else "(fewer than five measured: no median)")
    lmed = f"{lo.days_at_least.median() / MONTH:.2f}" if len(lo) >= 5 else "-"
    print(f"{pub[:45]:45s} {nm:22s} {g.request_id.nunique():8d} {len(m):8d} {len(lo):6d}  {med}; {lmed}")
