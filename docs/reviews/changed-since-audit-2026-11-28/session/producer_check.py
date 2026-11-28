"""The waiting problem set "a producer beside the price of oil": its rule picks,
among the segment exploration_production, the company whose file holds the
periods the set reads with the largest revenue for the three months to
2026-09-30. Restated from the page files alone. Read only.
Usage: producer_check.py SITE_DATA_EQUITIES"""
import json
import os
import sys

D = sys.argv[1]
idx = json.load(open(os.path.join(D, "index.json"), encoding="utf-8"))
ep = [c for c in idx["companies"] if "exploration_production" in c["segments"]]
need = [("2026-09-30", 3), ("2026-06-30", 3), ("2025-09-30", 3)]
rows = []
for c in ep:
    f = os.path.join(D, "series", c["id"] + ".json")
    if not os.path.exists(f):
        continue
    s = json.load(open(f, encoding="utf-8"))
    cols = s["quarterly_columns"]
    ix = {n: i for i, n in enumerate(cols)}
    have = {}
    for r in s["quarterly"]:
        have[(r[ix["period_end"]], r[ix["months"]])] = r[ix["revenue"]]
    rev = have.get(("2026-09-30", 3))
    whole = all(have.get(k) is not None for k in need)
    rows.append((rev or 0, c["id"], whole, rev))
rows.sort(reverse=True)
print("segment companies:", len(ep), "with a file:", len(rows))
for rev, t, whole, r in rows[:8]:
    print("%-6s revenue Q3 2026 (3 months) %s  holds every period: %s" % (t, r, whole))
p = json.load(open(os.path.join(D, "energy_prices.json"), encoding="utf-8"))
wti = dict(p["daily"].get("wti", []))
for d in ("2026-09-30", "2026-06-30", "2025-09-30"):
    print("wti", d, wti.get(d))
if wti.get("2026-09-30") and wti.get("2026-06-30"):
    print("wti Q3/Q2 percent", round(100 * wti["2026-09-30"] / wti["2026-06-30"], 1))
if wti.get("2026-09-30") and wti.get("2025-09-30"):
    print("wti year apart percent", round(100 * wti["2026-09-30"] / wti["2025-09-30"], 1))
print("wti series label:", [x for x in p["series"] if x["id"] == "wti"])
