"""Chain 910 (session 23149): from iso_hub_prices_history alone, CAISO's day-ahead hub prices over a year of California's standard time
(UTC-8): the hours a hub's price passed a level, and the hours one hub's price exceeded another's by more than a level.

    <python> runs/c910/hand_149.py <iso_hub_prices_history.csv> <year> <hub a> <hub b or -> <level>
"""
import csv
import datetime as dt
import sys

path, year, a, b, x = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5])
ent = {"SP15": "caiso:TH_SP15_GEN-APND", "NP15": "caiso:TH_NP15_GEN-APND", "ZP26": "caiso:TH_ZP26_GEN-APND"}
want = {ent[a]: a} | ({ent[b]: b} if b != "-" else {})
p = {h: {} for h in want.values()}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] in want and r["variable"] == "lmp_dam":
            local = dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ") - dt.timedelta(hours=8)
            if str(local.year) == year:
                p[want[r["entity"]]].setdefault(r["ts_utc"], float(r["value"]))
if b == "-":
    v = list(p[a].values())
    print(a, year, "hours", len(v), "above", x, sum(1 for y in v if y > x), "max", max(v))
else:
    both = sorted(set(p[a]) & set(p[b]))
    g = [round(p[a][h] - p[b][h], 5) for h in both]
    print(a, "less", b, year, "hours both", len(both), "gap above", x, sum(1 for y in g if y > x), "a above b", sum(1 for y in g if y > 0),
          "a below b", sum(1 for y in g if y < 0), "equal", sum(1 for y in g if y == 0), "mean gap", round(sum(g) / len(g), 4), "max", max(g), "min", min(g))
