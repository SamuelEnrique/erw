"""Chain 910: the interconnection_time_grids card's numbers by another route.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_interconnection_time_grids.py <card.json>

The csv and statistics modules only, no pandas and no code shared with the module. The grids, the fuel and the years of
operation are read from the card's own line ("This card answers"); the table's file is streamed; each project's months
are recomputed from its two dates (days over 30.4375) and set beside the table's own months_to_operation; the median and
the quartiles are taken with statistics.quantiles(method="inclusive"), the linear rule.
"""
import csv
import datetime as dt
import json
import re
import statistics
import sys

PATH = r"C:\Users\lossa\Documents\erw\runs\c910\in\interconnection_durations.csv"
NAMES = {"CAISO": "CAISO", "ERCOT": "ERCOT", "the Southwest Power Pool": "SPP", "the West outside the ISOs": "West", "the Southeast": "Southeast"}
with open(sys.argv[1], encoding="utf-8") as f:
    card = json.load(f)
n = card["numbers"]
ans = card["answers"]
m = re.search(r"How long did (\w+ )?projects that reached operation in (\d{4})(?: to (\d{4}))? take .* operation in (.*)\? \(", ans)
fuel = (m.group(1) or "").strip().title() or None
y0, y1 = int(m.group(2)), int(m.group(3) or m.group(2))
grids = [NAMES[g] for g in m.group(4).split(" against ")]
print("card answers:", ans)
print("grids", grids, "| fuel", fuel, "| years of operation", y0, "to", y1)
months = {g: [] for g in grids}
date_diff = 0
with open(PATH, encoding="utf-8", newline="") as f:
    pos = f.tell()
    line = f.readline()
    while line.startswith("#"):
        pos = f.tell()
        line = f.readline()
    f.seek(pos)
    for r in csv.DictReader(f):
        if r["grid"] not in months or not (y0 <= int(r["operation_year"]) <= y1) or (fuel and r["fuel"] != fuel):
            continue
        a = dt.date.fromisoformat(r["request_date"][:10])
        b = dt.date.fromisoformat(r["operation_date"][:10])
        mine = (b - a).days / 30.4375
        if abs(mine - float(r["months_to_operation"])) > 0.06:      # the table rounds to one decimal
            date_diff += 1
        months[r["grid"]].append(float(r["months_to_operation"]))
print("projects whose months differ from their own two dates by more than the table's rounding:", date_diff)
ok = date_diff == 0
med = {}
for g in grids:
    k = g.lower()
    v = sorted(months[g])
    q = statistics.quantiles(v, n=4, method="inclusive")
    med[g] = statistics.median(v)
    for label, mine, theirs in ((f"{k}_projects", len(v), n[f"{k}_projects"]), (f"{k}_median_months", med[g], n[f"{k}_median_months"]),
                                (f"{k}_p25_months", q[0], n[f"{k}_p25_months"]), (f"{k}_p75_months", q[2], n[f"{k}_p75_months"])):
        same = abs(float(mine) - float(theirs)) < 1e-6
        ok = ok and same
        print(f"{label}: by hand {mine:.6f} | card {theirs:.6f} | {'MATCH' if same else 'DIFFER'}")
apart = max(med.values()) - min(med.values())
same = abs(apart - n["medians_apart_months"]) < 1e-6
ok = ok and same
print(f"medians_apart_months: by hand {apart:.6f} | card {n['medians_apart_months']:.6f} | {'MATCH' if same else 'DIFFER'}")
print("ALL MATCH" if ok else "NOT ALL MATCH")
sys.exit(0 if ok else 1)
