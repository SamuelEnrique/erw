"""D7, item 3, second part: one passing claim of each of six other patterns, recomputed from the tables.

The fixed rule (not a pick): the hunt file's patterns in alphabetical order, stress_day_imports left out (it is the
first part); for each, the passing claim whose key sorts first; a key of a held grid (ISO-NE, MISO, NYISO, SPP) is
written "held grid, not re-done" and the next key taken; stop after six patterns whose tables are on this disk.

Each measure below is my own code written from the definition in warehouse/analysis/findings/hunt_measures.py and the
method note's table; nothing of the engine is imported. Where a table is read once, the measure's other public regions
(CAISO, ERCOT, PJM, ERCOT's five hubs) are computed too, so that d7_2_claims.py can test more claims on yearly values;
no row of a held grid is computed or printed.

Reads (read only) C:/Users/Shared/Documents/erw/warehouse/output/: caiso_fuel_supply_history, caiso_fuel_supply,
iso_curtailment_monthly, ercot_all_hub_prices_history, eia_fuel_spot_prices, eia930_demand_weather, grid_stress_yearly,
eia930_daily_demand. Chunks and usecols; one process. Writes d7_3d_series.csv (a few KB) in this folder.
"""
import datetime as dt
import io
import json
import math
import os
import time

import numpy as np
import pandas as pd

OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
HERE = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd/"
HUNT = "C:/Users/Shared/Documents/erw/runs/hunt/2026-12-05/hunt.json"
HELD = ("isone", "miso", "nyiso", "spp")
DEC = {"battery_evening_discharge": 1, "curtailment_share": 2, "da_rt_spread": 2, "demand_growth_weather_adjusted": 1, "evening_ramp": 0, "implied_heat_rate": 2,
       "record_days": 0}
print("run at", dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
hunt = json.load(io.open(HUNT, encoding="utf-8"))
ROWS = {r["key"]: r for r in hunt["results"]}

# ---------------------------------------------------------------------------------------------------------------------
# the fixed rule
# ---------------------------------------------------------------------------------------------------------------------
print("\nThe fixed rule: patterns in alphabetical order, the passing claim whose key sorts first")
chosen = []
for name in sorted(hunt["patterns"]):
    keys = sorted(r["key"] for r in hunt["results"] if r["pattern"] == name and r.get("passed"))
    if name == "stress_day_imports":
        print(f"  {name}: the two drafts, done in d7_3a_stress.py")
        continue
    if not keys:
        print(f"  {name}: no passing claim")
        continue
    pick = None
    for k in keys:
        region = k.split("|", 1)[1].lower()
        if region.startswith(HELD):
            print(f"  {name}: {k}: held grid, not re-done")
            continue
        pick = k
        break
    if pick and len(chosen) < 6:
        chosen.append(pick)
        print(f"  {name}: {pick}  <- taken ({len(chosen)} of 6); passing keys of the pattern: {keys}")
    elif pick:
        print(f"  {name}: {pick} (not reached: six patterns taken)")
print("chosen:", chosen)


def header_lines(p):
    n = 0
    with open(p, encoding="utf-8", errors="replace") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return n


def table(name, usecols, keep, chunk=400_000):
    p = OUT + name + ".csv"
    st = os.stat(p)
    t0 = time.time()
    parts, n = [], 0
    for ch in pd.read_csv(p, skiprows=header_lines(p), dtype=str, usecols=usecols, chunksize=chunk, keep_default_na=False):
        n += len(ch)
        ch = keep(ch)
        if len(ch):
            parts.append(ch)
    d = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=usecols)
    print(f"  read {name}.csv ({st.st_size:,} bytes, modified {dt.datetime.fromtimestamp(st.st_mtime, dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}): "
          f"{n:,} rows, {len(d):,} kept, {time.time() - t0:.0f} s")
    return d


def utc(s):
    return pd.to_datetime(s, format="%Y-%m-%dT%H:%M:%SZ", utc=True)


SERIES = {}                                              # (pattern, region) -> {year: (value, n)}


def keep_series(pattern, region, s):
    SERIES[(pattern, region)] = {int(y): (float(v), float(n)) for y, (v, n) in sorted(s.items())}


# ---------------------------------------------------------------------------------------------------------------------
# 1. battery_evening_discharge, caiso: percent of the year's battery discharge delivered in local hours 17 to 21
# ---------------------------------------------------------------------------------------------------------------------
print("\n[battery_evening_discharge] caiso_fuel_supply_history then caiso_fuel_supply, variable batteries_mw, entity caiso:ISO")
k = lambda c: c[(c["variable"] == "batteries_mw") & (c["entity"] == "caiso:ISO")]  # noqa: E731
a = table("caiso_fuel_supply_history", ["entity", "variable", "ts_utc", "value"], k)
b = table("caiso_fuel_supply", ["entity", "variable", "ts_utc", "value"], k)
for x in (a, b):
    x["value"] = pd.to_numeric(x["value"], errors="coerce")
a, b = a.dropna(subset=["value"]), b.dropna(subset=["value"])
both = pd.concat([a, b], ignore_index=True)
print(f"  history {len(a):,} hours, live {len(b):,} hours; hours in both tables {int(both.duplicated('ts_utc').sum())} (the history's row is kept)")
both = both.drop_duplicates("ts_utc")
loc = utc(both["ts_utc"]).dt.tz_convert("America/Los_Angeles")
w = pd.DataFrame({"year": loc.dt.year.values, "h": loc.dt.hour.values, "out": both["value"].clip(lower=0).values})
s = {}
for y, g in w.groupby("year"):
    tot = g["out"].sum()
    s[y] = (g.loc[(g["h"] >= 17) & (g["h"] <= 21), "out"].sum() / tot * 100 if tot > 0 else float("nan"), len(g))
keep_series("battery_evening_discharge", "caiso", s)
del a, b, both, w

# ---------------------------------------------------------------------------------------------------------------------
# 2. curtailment_share, caiso: curtailed over curtailed plus output, the year's months summed
# ---------------------------------------------------------------------------------------------------------------------
print("\n[curtailment_share] iso_curtailment_monthly, variables share_curtailed_mwh, share_output_mwh, share_hours_held")
V = ["share_curtailed_mwh", "share_output_mwh", "share_hours_held"]
c = table("iso_curtailment_monthly", ["entity", "variable", "ts_utc", "value"], lambda c: c[c["variable"].isin(V)])
c["value"] = pd.to_numeric(c["value"], errors="coerce")
c = c.dropna(subset=["value"])
print("  entities with these variables (names only):", sorted(c["entity"].unique()))
g = c[c["entity"].str.split(":").str[0] == "caiso"]
print("  caiso rows:", len(g), "| second rows of an entity, variable and month:", int(g.duplicated(["entity", "variable", "ts_utc"]).sum()))
p = g.pivot_table(index="ts_utc", columns="variable", values="value", aggfunc="mean").dropna()
p["year"] = p.index.str[:4].astype(int)
s = {}
for y, m in p.groupby("year"):
    cut, out = m["share_curtailed_mwh"].sum(), m["share_output_mwh"].sum()
    s[y] = (cut / (cut + out) * 100 if cut + out > 0 else float("nan"), m["share_hours_held"].sum())
keep_series("curtailment_share", "caiso", s)

# ---------------------------------------------------------------------------------------------------------------------
# 4. demand_growth_weather_adjusted: the table's energy_unexplained_pct of whole years
# ---------------------------------------------------------------------------------------------------------------------
print("\n[demand_growth_weather_adjusted] eia930_demand_weather, variable energy_unexplained_pct, x_window 'the year'")
d = table("eia930_demand_weather", ["entity", "variable", "ts_utc", "value", "x_window", "x_used"],
          lambda c: c[(c["variable"] == "energy_unexplained_pct") & (c["x_window"] == "the year") & c["entity"].isin(["eia930:CISO", "eia930:ERCO", "eia930:PJM"])])
for e, region in (("eia930:CISO", "caiso"), ("eia930:ERCO", "ercot"), ("eia930:PJM", "pjm")):
    g = d[d["entity"] == e]
    s = {}
    for _, r in g.iterrows():
        y = int(r["ts_utc"][:4])
        if y not in s:                                   # the first row of a year, as the engine's yearly() keeps
            s[y] = (float(r["value"]), float(r["x_used"]))
    keep_series("demand_growth_weather_adjusted", region, s)

# ---------------------------------------------------------------------------------------------------------------------
# 5. evening_ramp: the table's evening_ramp_median_mw_per_h, with hours_held as the sample
# ---------------------------------------------------------------------------------------------------------------------
print("\n[evening_ramp] grid_stress_yearly, variables evening_ramp_median_mw_per_h and hours_held")
d = table("grid_stress_yearly", ["entity", "variable", "ts_utc", "value"],
          lambda c: c[c["variable"].isin(["evening_ramp_median_mw_per_h", "hours_held"]) & c["entity"].isin(["iso:caiso", "iso:ercot", "iso:pjm"])])
d["value"] = pd.to_numeric(d["value"], errors="coerce")
d = d.dropna(subset=["value"])
for region in ("caiso", "ercot", "pjm"):
    p = d[d["entity"] == "iso:" + region].pivot_table(index="ts_utc", columns="variable", values="value", aggfunc="mean").dropna()
    keep_series("evening_ramp", region, {int(t[:4]): (r["evening_ramp_median_mw_per_h"], r["hours_held"]) for t, r in p.iterrows()})

# ---------------------------------------------------------------------------------------------------------------------
# a table already read by d7_3a: record_days (not one of the six; for d7_2's yearly values only)
# ---------------------------------------------------------------------------------------------------------------------
print("\n[record_days] eia930_daily_demand, the days above the highest day of every earlier year held")
BA = {"eia930:CISO": "caiso", "eia930:ERCO": "ercot", "eia930:PJM": "pjm"}
d = table("eia930_daily_demand", ["entity", "variable", "ts_utc", "value"], lambda c: c[(c["variable"] == "demand_mwh") & c["entity"].isin(list(BA))], chunk=100_000)
d["value"] = pd.to_numeric(d["value"], errors="coerce")
d = d.dropna(subset=["value"])
d = d[d["value"] > 0].drop_duplicates(["entity", "ts_utc"])
d["year"] = d["ts_utc"].str[:4].astype(int)
med = d.groupby(["entity", "year"])["value"].transform("median")
d = d[(d["value"] >= med / 3) & (d["value"] <= med * 3)]
for e, region in BA.items():
    best, s = None, {}
    for y, g in sorted(d[d["entity"] == e].groupby("year"), key=lambda kv: kv[0]):
        if best is not None:
            s[y] = (float((g["value"] > best).sum()), len(g))
        best = max(best or 0.0, float(g["value"].max()))
    keep_series("record_days", region, s)

# ---------------------------------------------------------------------------------------------------------------------
# 3 and 6. ERCOT's hub prices: da_rt_spread by part of the local day, implied_heat_rate
# ---------------------------------------------------------------------------------------------------------------------
print("\n[da_rt_spread, implied_heat_rate] ercot_all_hub_prices_history, markets ercot_rtm and ercot_dam, the five hubs; eia_fuel_spot_prices, Henry Hub")
HUBS = ["HB_HUBAVG", "HB_NORTH", "HB_HOUSTON", "HB_SOUTH", "HB_WEST"]
PARTS = [("night", 0, 5), ("morning", 6, 10), ("midday", 11, 15), ("evening", 16, 20), ("late", 21, 23)]
acc = []


def keep_hubs(ch):
    ch = ch[ch["market"].isin(["ercot_rtm", "ercot_dam"]) & ch["node"].isin(HUBS)]
    if not len(ch):
        return ch
    v = pd.to_numeric(ch["value"], errors="coerce")
    out = pd.DataFrame({"node": pd.Categorical(ch["node"].values, categories=HUBS), "da": (ch["market"].values == "ercot_dam"),
                        "hour": utc(ch["ts_utc"]).dt.floor("h").values, "value": v.values})
    return out.dropna(subset=["value"])


raw = table("ercot_all_hub_prices_history", ["ts_utc", "value", "market", "node"], keep_hubs)
print(f"  rows with a number: real-time {int((~raw['da']).sum()):,}, day-ahead {int(raw['da'].sum()):,}")
h = raw.groupby(["node", "da", "hour"], observed=True)["value"].agg(["mean", "size"]).reset_index()
del raw
rt = h[~h["da"]].rename(columns={"mean": "rt", "size": "n_rt"})[["node", "hour", "rt", "n_rt"]]
da = h[h["da"]].rename(columns={"mean": "da_price"})[["node", "hour", "da_price"]]
print("  real-time intervals held in an hour (count of hours):", rt["n_rt"].value_counts().sort_index().to_dict())
w = rt.merge(da, on=["node", "hour"], how="outer")
loc = pd.DatetimeIndex(w["hour"]).tz_localize("UTC").tz_convert("America/Chicago")
w["year"], w["lh"], w["day"] = loc.year, loc.hour, loc.strftime("%Y-%m-%d")
gas = table("eia_fuel_spot_prices", ["entity", "variable", "ts_utc", "value"], lambda c: c[(c["variable"] == "spot_price") & (c["entity"] == "eia:henry_hub")])
gas["value"] = pd.to_numeric(gas["value"], errors="coerce")
gas = gas.dropna(subset=["value"])
gas = gas[gas["value"] > 0]
print(f"  Henry Hub: {len(gas):,} trading days with a price above zero, {gas['ts_utc'].min()[:10]} to {gas['ts_utc'].max()[:10]}; second rows of a day {int(gas.duplicated('ts_utc').sum())}")
hh = dict(zip(gas["ts_utc"].str[:10], gas["value"]))
for node in HUBS:
    g = w[w["node"] == node]
    bothp = g.dropna(subset=["rt", "da_price"])
    for part, h0, h1 in PARTS:
        pp = bothp[(bothp["lh"] >= h0) & (bothp["lh"] <= h1)]
        keep_series("da_rt_spread", f"ercot_{node}_{part}", {y: (float(np.median(m["da_price"] - m["rt"])), len(m)) for y, m in pp.groupby("year")})
    r = g.dropna(subset=["rt"])
    day = r.groupby("day").agg(rt=("rt", "mean"), hours=("rt", "size"), year=("year", "first"))
    day = day[day["hours"] >= 20]
    day["hh"] = day.index.map(hh)
    day = day.dropna(subset=["hh"])
    keep_series("implied_heat_rate", f"ercot_{node}", {y: (float(np.median(m["rt"] / m["hh"])), len(m)) for y, m in day.groupby("year")})

# ---------------------------------------------------------------------------------------------------------------------
# against the hunt's file
# ---------------------------------------------------------------------------------------------------------------------
THIS = 2026


def full_years(s):
    most = max(n for _, n in s.values())
    return [y for y, (_, n) in s.items() if y < THIS and n >= 0.9 * most]


def fmt(x, nd):
    return f"{x:,.{nd}f}"


print("\n" + "=" * 110)
print("Each series against the hunt file's row (first and last full year). 'printed' is the pattern's decimals on a card.")
print("pattern | region | chosen by the rule | full years mine | file's first_year to last_year | first: file, mine, difference | last: file, mine, difference | "
      "same to the printed precision | same to 1e-9")
n_same = n_all = 0
for (pattern, region), s in SERIES.items():
    key = f"{pattern}|{region}"
    r = ROWS.get(key)
    full = full_years(s) if s else []
    if r is None:
        print(f"{pattern} | {region} | | {full} | no row of this key in the file")
        continue
    if "passed" not in r:
        print(f"{pattern} | {region} | | {len(full)} full years {full} | the file has no claim: {r['reason']}")
        continue
    nd = DEC[pattern]
    f0, f1 = s[full[0]][0], s[full[-1]][0]
    yrs = (str(full[0]) == r["first_year"]) and (str(full[-1]) == r["last_year"]) and (len(full) == r["years_after"] + 1)
    p_ok = yrs and fmt(f0, nd) == fmt(r["first"], nd) and fmt(f1, nd) == fmt(r["last"], nd)
    e_ok = yrs and abs(f0 - r["first"]) < 1e-9 and abs(f1 - r["last"]) < 1e-9
    n_all += 1
    n_same += e_ok
    print(f"{pattern} | {region} | {'CHOSEN' if key in chosen else ''} | {len(full)}: {full[0]} to {full[-1]} | {r['first_year']} to {r['last_year']} ({r['years_after'] + 1}) | "
          f"{r['first']!r}, {f0!r}, {f0 - r['first']:+.3g} | {r['last']!r}, {f1!r}, {f1 - r['last']:+.3g} | {'yes' if p_ok else 'NO'} | {'yes' if e_ok else 'NO'}")
print(f"series set against a claim of the file: {n_all}; first and last the same to 1e-9 with the same full years: {n_same}")

print("\nThe six chosen claims, every year (value at the card's decimals and in full, n)")
for key in chosen:
    pattern, region = key.split("|", 1)
    s = SERIES[(pattern, region)]
    full = full_years(s)
    nd = DEC[pattern]
    print(f"  {key}: " + "; ".join(f"{y}{'' if y in full else ' (not full)'}: {fmt(v, nd)} [{v!r}] n {n:,.0f}" for y, (v, n) in s.items()))

with io.open(HERE + "d7_3d_series.csv", "w", encoding="utf-8", newline="\n") as f:
    f.write("pattern,region,year,value,n\n")
    for (pattern, region), s in SERIES.items():
        for y, (v, n) in s.items():
            f.write(f"{pattern},{region},{y},{v!r},{n!r}\n")
print("\nwrote d7_3d_series.csv:", sum(len(s) for s in SERIES.values()), "rows of", len(SERIES), "series")
