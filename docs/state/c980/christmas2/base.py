#!/usr/bin/env python3
"""Chain 980, the second Christmas review: one frame a region and local day, 2018 to 2026, for the four readings.

Input folder: cuts of five public tables (November to January only): dem.csv (eia930_ba_demand_hourly, demand_mw),
fuel.csv (eia930_region_fuel_hourly), pair.csv (eia930_region_pair_hourly), co2.csv (eia930_all_emissions),
temp.csv (written by temps.py from the NOAA stations). Days are each region's own clock (Eastern for the Lower 48).
An ordinary December day: 1 to 21 December. Matched: the ordinary days of the same region whose mean temperature is within
4 degF of that Christmas's, from the same December and those of the year before and after; weekdays and weekend days are
averaged apart and weighted 5 to 2, so that the comparison is an average day of the week. Fewer than 4 weekdays or 2
weekend days: not compared, and said so."""
import datetime as dt, sys
import numpy as np, pandas as pd
TZ = {"CAL": "America/Los_Angeles", "NW": "America/Los_Angeles", "SW": "America/Phoenix", "TEX": "America/Chicago", "CENT": "America/Chicago", "MIDW": "America/Chicago",
      "TEN": "America/Chicago", "SE": "America/Chicago", "MIDA": "America/New_York", "CAR": "America/New_York", "FLA": "America/New_York", "NY": "America/New_York", "NE": "America/New_York"}
NAMES = {"CAL": "California", "NW": "Northwest", "SW": "Southwest", "TEX": "Texas", "CENT": "Central", "MIDW": "Midwest", "TEN": "Tennessee",
         "SE": "Southeast", "MIDA": "Mid-Atlantic", "CAR": "Carolinas", "FLA": "Florida", "NY": "New York", "NE": "New England"}
FUELS = ["coal", "natural_gas", "nuclear", "hydro", "wind", "solar", "storage", "other"]
YEARS = range(2019, 2026)
def ts(s): return pd.to_datetime(s.str[:13], format="%Y-%m-%dT%H", utc=True)

def hourly(D):
    """{region: frame on local hours}: temp, dem, every fuel, gen, net_in (power in less out)"""
    d = pd.read_csv(D + "/dem.csv", names=["ba", "ts", "v", "reg"]); d = d[d.reg.isin(TZ)]; d["ts"] = ts(d.ts)
    w = d.pivot_table(index="ts", columns="ba", values="v"); reg = d.groupby("ba").reg.last()
    f = pd.read_csv(D + "/fuel.csv", names=["e", "var", "ts", "v", "n"]); f["r"] = f.e.str[7:]; f = f[f.r.isin(TZ)]; f["ts"] = ts(f.ts); f["var"] = f["var"].str[15:-3]
    p = pd.read_csv(D + "/pair.csv", names=["e", "ts", "v"]); p["ts"] = ts(p.ts); p[["a", "b"]] = p.e.str[7:].str.split("-", expand=True)
    t = pd.read_csv(D + "/temp.csv", names=["e", "ts", "v"]); t["r"] = t.e.str[7:]; t["ts"] = ts(t.ts)
    out = {}
    for r, tz in TZ.items():
        x = w[[b for b in w.columns if reg[b] == r]]
        act = x.groupby([x.index.year, x.index.month]).transform(lambda s: s.notna().mean() > .5)
        q = pd.DataFrame({"dem": x.sum(axis=1, min_count=1), "dem_missing": ((x.isna() & act) * (x.mean() / x.mean().sum())).sum(axis=1)})
        g = f[f.r == r].pivot_table(index="ts", columns="var", values="v")
        q = q.join(g, how="outer"); q["gen"] = g.sum(axis=1)
        i = p[p.b == r].groupby("ts").v.sum().sub(p[p.a == r].groupby("ts").v.sum(), fill_value=0); q["net_in"] = i
        q["temp"] = t[t.r == r].set_index("ts").v; q.index = q.index.tz_convert(tz); out[r] = q
    return out, p, f

def clean(v):
    """a day is used when every hour is held and none is under 0.4 or over 2.2 times that day's own median hour"""
    a = np.asarray(v, float); m = np.nanmedian(a); return bool(np.isfinite(a).all() and m > 0 and a.min() > .4 * m and a.max() < 2.2 * m)
def ordinary(d): return d.month == 12 and d.day <= 21
def matched(T, r, y, days, tol=4):
    X = dt.date(y, 12, 25)
    if (r, X) not in T: return None
    P = [d for d in days if ordinary(d) and abs(d.year - y) <= 1 and abs(T.get((r, d), 999) - T[(r, X)]) <= tol]
    wd, we = [d for d in P if d.weekday() < 5], [d for d in P if d.weekday() >= 5]
    return (wd, we) if len(wd) >= 4 and len(we) >= 2 else None
def avg(get, m): return (5 * np.mean([get(d) for d in m[0]], axis=0) + 2 * np.mean([get(d) for d in m[1]], axis=0)) / 7
