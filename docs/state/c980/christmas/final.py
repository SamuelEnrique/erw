#!/usr/bin/env python3
"""Chain 980 part A: the figures of the Christmas map, and the tables of the review page.

For each region and each Christmas 2019 to 2025: the local time at which the morning climb is half done (morning.half),
less its mean over that region's ordinary working days (Monday to Friday, November to January, no holiday weeks) of the
same 3 to 9 am temperature within 4 degF, from the November of the year before to the January two years on. Fewer than
five such days: not compared. A region's figure is the median of its Christmases. Second route: morning.shift against the
mean curve of the same matched days.
Usage: final.py <regional pickle> <temperature folder> <noaa_region_stations.csv> <out folder>"""
import sys, os, glob, json, csv, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from regions import TZ; from morning import half, shift
NAMES = {"CAL": "California", "NW": "Northwest", "SW": "Southwest", "TEX": "Texas", "CENT": "Central", "MIDW": "Midwest", "TEN": "Tennessee",
         "SE": "Southeast", "MIDA": "Mid-Atlantic", "CAR": "Carolinas", "FLA": "Florida", "NY": "New York", "NE": "New England"}
s, m, reg = pd.read_pickle(sys.argv[1]); out = sys.argv[4]
n0 = sum(1 for l in open(sys.argv[3], encoding="utf-8") if l[0] == "#")
st = pd.read_csv(sys.argv[3], skiprows=n0); st = st[st.variable == "station_weight"][["node", "x_region", "value"]].rename(columns={"value": "w"})
t = pd.concat([pd.read_csv(f, names=["e", "ts", "f"]) for f in sorted(glob.glob(sys.argv[2] + "/t20*.csv"))])
t["node"] = t.e.str[5:]; t = t.merge(st, on="node"); t["ts"] = pd.to_datetime(t.ts, utc=True); t["wf"] = t.w * t.f
g = t.groupby(["x_region", "ts"])[["wf", "w"]].sum(); T = g.wf / g.w
D, F = {}, {}
for r, tz in TZ.items():
    x = s[r]; miss = m[r]
    bad = set(miss[miss > 0].index.date)
    for d, v in x.groupby(x.index.date):
        if len(v) == 24 and d not in bad and v.notna().all(): D[(r, d)] = v.values
    q = T[r]; q.index = q.index.tz_convert(tz); q = q[(q.index.hour >= 3) & (q.index.hour < 9)]
    for d, v in q.groupby(q.index.date): F[(r, d)] = v.mean()
def ordinary(d):
    return d.weekday() < 5 and d.month in (11, 12, 1) and not (d.month == 11 and (d.day >= 22 or d.day == 11)) and not (d.month == 12 and d.day >= 22) and not (d.month == 1 and (d.day <= 5 or (d.weekday() == 0 and 15 <= d.day <= 21)))
rows, res = [], {}
for r in TZ:
    base = [(d, v) for (q, d), v in D.items() if q == r and ordinary(d) and (r, d) in F]
    for y in range(2019, 2026):
        X = dt.date(y, 12, 25)
        if (r, X) not in D or (r, X) not in F: rows.append([r, y, "", "", "", "", "", ""]); continue
        P = [v for d, v in base if dt.date(y - 1, 11, 1) <= d <= dt.date(y + 2, 1, 31) and abs(F[(r, d)] - F[(r, X)]) <= 4]
        if len(P) < 5: rows.append([r, y, round(F[(r, X)], 1), len(P), "", "", "", ""]); continue
        c = D[(r, X)]; H = [half(v) for v in P]
        rows.append([r, y, round(F[(r, X)], 1), len(P), round(half(c)), round(np.mean(H)), round(half(c) - np.mean(H)), round(shift(c, np.mean(P, axis=0)))])
    a = [z for z in rows if z[0] == r and z[6] != ""]
    res[r] = {"name": NAMES[r], "median_min": float(np.median([z[6] for z in a])), "shift_median_min": float(np.median([z[7] for z in a])), "christmases": len(a), "later_in": sum(z[6] > 0 for z in a),
              "min": min(z[6] for z in a), "max": max(z[6] for z in a), "dec_mw": round(float(np.mean([v.mean() for (q, d), v in D.items() if q == r and d.month == 12 and d.year == 2025]))),
              "thu2025_min": round(half(D[(r, dt.date(2025, 12, 25))]) - np.mean([half(D[(r, dt.date(2025, 12, k))]) for k in (4, 11, 18)]))}
W = sum(v["dec_mw"] for v in res.values())
nat = {k: round(sum(v[k] * v["dec_mw"] for v in res.values()) / W, 1) for k in ("median_min", "shift_median_min", "thu2025_min")}
tot = [z for z in rows if z[6] != ""]
nat.update(region_christmases=len(tot), later=sum(z[6] > 0 for z in tot), shift_later=sum(z[7] > 0 for z in tot))
with open(os.path.join(out, "late_morning.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["region", "christmas", "temp_3to9am_f", "matched_days", "christmas_half_climb_min_after_midnight", "matched_mean_min_after_midnight", "later_min", "later_min_second_route"]); w.writerows(rows)
json.dump({"national": nat, "regions": res}, open(os.path.join(out, "late_morning.json"), "w"), indent=1)
print(nat)
for r, v in sorted(res.items(), key=lambda z: -z[1]["median_min"]): print(r, v)
print("by year, demand weighted:", {y: round(sum(z[6] * res[z[0]]["dec_mw"] for z in tot if z[1] == y) / sum(res[z[0]]["dec_mw"] for z in tot if z[1] == y)) for y in range(2019, 2026)})
