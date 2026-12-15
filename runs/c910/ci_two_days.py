"""Chain 910: one balancing authority's two CO2 rates hour by hour on days named, with each row's source and read day (csv module only).

    <python> runs\\c910\\ci_two_days.py <folder of the tables> <entity> <day YYYY-MM-DD> [<day> ...]

Reads carbon_intensity_hourly.csv: intensity_demand and intensity_generation, kg CO2 per MWh.
"""
import csv
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
folder, entity, days = sys.argv[1], sys.argv[2], set(sys.argv[3:])
got = {}
with open(os.path.join(folder, "carbon_intensity_hourly.csv"), encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    e, v, t, x, s, ra = (head.index(c) for c in ("entity", "variable", "ts_utc", "value", "source", "retrieved_at"))
    for r in rows:
        if r[e] == entity and r[t][:10] in days and r[v] in ("intensity_demand", "intensity_generation") and len(r[t]) == 20:
            got.setdefault(r[t], {})[r[v]] = (r[x], r[s], r[ra][:10])
for ts in sorted(got):
    d, g = got[ts].get("intensity_demand", ("", "", "")), got[ts].get("intensity_generation", ("", "", ""))
    print(f"{ts} | demand {d[0][:7]:>7} ({d[1][:28]}, read {d[2]}) | generation {g[0][:7]:>7} ({g[1][:28]}, read {g[2]})")
