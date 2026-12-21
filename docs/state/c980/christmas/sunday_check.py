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
# --- the readers' question: is Christmas only another Sunday? Same method, against ordinary Sundays at the same morning temperature.
def quiet(d): return d.month in (11, 12, 1) and not (d.month == 11 and d.day >= 22) and not (d.month == 12 and d.day >= 22) and not (d.month == 1 and d.day <= 5)
mw = {r: np.mean([v.mean() for (q, d), v in D.items() if q == r and d.month == 12 and d.year == 2025]) for r in TZ}
rec = []
for r in TZ:
    sun = [(d, v) for (q, d), v in D.items() if q == r and d.weekday() == 6 and quiet(d) and (r, d) in F]
    for y in range(2019, 2026):
        X = dt.date(y, 12, 25)
        if (r, X) not in D: continue
        P = [half(v) for d, v in sun if abs(F[(r, d)] - F[(r, X)]) <= 6]                       # Sundays are few: every winter 2018-19 to 2025-26, within 6 degF
        lvl = [v[4:10].mean() / v.mean() for d, v in sun if abs(F[(r, d)] - F[(r, X)]) <= 6]
        if len(P) >= 5: rec.append((r, y, round(half(D[(r, X)]) - np.mean(P)), len(P)))
z = pd.DataFrame(rec, columns=["region", "year", "later_than_sunday_min", "sundays"]); z["mw"] = z.region.map(mw)
print(z.pivot(index="region", columns="year", values="later_than_sunday_min").to_string())
print("later than Sundays in", int((z.later_than_sunday_min > 0).sum()), "of", len(z)); med = z.groupby("region").later_than_sunday_min.median()
print("median by region:", med.to_dict(), "weighted", round(sum(med[r] * mw[r] for r in med.index) / sum(mw[r] for r in med.index)))
z.drop(columns="mw").to_csv(os.path.join(out, "against_sundays.csv"), index=False)
# --- which day of the year is the latest morning? Every region, every day of 2025: rank of 25 December
print("\nrank of 25 Dec 2025's half-climb among all days of Nov 2025-Jan 2026 (1 = latest):")
for r in TZ:
    q = pd.Series({d: half(v) for (a, d), v in D.items() if a == r and dt.date(2025, 11, 1) <= d <= dt.date(2026, 1, 31)}).sort_values(ascending=False)
    print(f"{r:5} {list(q.index).index(dt.date(2025, 12, 25)) + 1} of {len(q)}; latest: {[f'{d:%d%b%a}' for d in q.index[:3]]}")
