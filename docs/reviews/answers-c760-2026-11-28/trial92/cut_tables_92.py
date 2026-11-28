"""Chain 760, five-tools data request 92: the forecast's input tables as they stood at 14:00 UTC on 27 November 2026, in a
scratch root (runs/c760/t92/warehouse/output), for a trial making of request 63 with the tables cut.

Two rules, each exact for what it covers and counted where it is not:
- A table with retrieved_at (the price tables, the fuel spot prices, the forecast errors): a row retrieved after the cut
  is left out. A row whose value was replaced after the cut keeps the newer value (its earlier value is not in the
  table); such rows are counted only where the archive can tell them, which it is not asked to here.
- The demand table (no retrieved_at), for the members of the four trial places (CAL: BANC, CISO, IID, LDWP, TIDC; CENT:
  SPA, SWPP), from the archive's November file (every new or changed row of each run, with the time it was archived):
  a key written only after the cut is left out when its hour is after the last hour the pre-cut runs held for that
  authority (new hours); a key also written before the cut takes its last pre-cut value; a key written after the cut
  and in no earlier November run is kept as it is now, and counted. Other authorities' rows are kept as they are now
  (the four places read their own members).
Every table is streamed in chunks (the data machine's nightly run is working beside it). Reads warehouse/output and
warehouse/archive only; writes the scratch root; prints the counts.

    python runs/c760/cut_tables_92.py
"""
import os
import shutil

import pandas as pd

ROOT = r"C:\Users\Shared\Documents\erw"
OUT = os.path.join(ROOT, "warehouse", "output")
DST = os.path.join(ROOT, "runs", "c760", "t92", "warehouse", "output")
CUT = "2026-11-27T14:00:00Z"
WITH_RETRIEVED = ["ercot_all_hub_prices_history", "iso_hub_prices_history_2018", "iso_hub_prices_history", "iso_dam_hub_prices",
                  "eia_fuel_spot_prices"]
AS_IS = ["eia930_all_history", "eia930_forecast_error_hourly", "region_weather_hourly"]   # kept as now: EIA's files to June 2018; the operator's forecast errors and the observed weather, which feed the comparison lines, not the ERW price forecast
DEMAND = "eia930_ba_demand_hourly"
ENT = {"eia930:" + b for b in ("BANC", "CISO", "IID", "LDWP", "TIDC", "SPA", "SWPP")}
CHUNK = 1_000_000
os.makedirs(DST, exist_ok=True)


def header(path):
    lines = []
    with open(path, encoding="utf-8") as fh:
        for ln in fh:
            if not ln.startswith("#"):
                break
            lines.append(ln)
    return lines


def stream(name, fix):
    """Read OUT/name.csv in chunks, pass each through fix(chunk) -> chunk, write DST/name.csv with the header."""
    p = os.path.join(OUT, name + ".csv")
    hdr = header(p)
    q = os.path.join(DST, name + ".csv")
    with open(q, "w", encoding="utf-8", newline="") as fh:
        fh.writelines(hdr)
        fh.write(f"# Chain 760, data request 92: cut to what the table held at {CUT} (runs/c760/cut_tables_92.py); a trial copy.\n")
        first = True
        for chunk in pd.read_csv(p, skiprows=len(hdr), dtype=str, keep_default_na=False, chunksize=CHUNK):
            out = fix(chunk)
            out.to_csv(fh, index=False, header=first)
            first = False


for name in WITH_RETRIEVED:
    n = {"rows": 0, "left": 0}

    def fix(c, n=n):
        keep = (c["retrieved_at"] == "") | (c["retrieved_at"] <= CUT)
        n["rows"] += len(c)
        n["left"] += int((~keep).sum())
        return c[keep]
    stream(name, fix)
    print(f"{name}: {n['rows']} rows, {n['left']} retrieved after the cut left out", flush=True)

for name in AS_IS:
    shutil.copyfile(os.path.join(OUT, name + ".csv"), os.path.join(DST, name + ".csv"))
    print(f"{name}: copied as it is", flush=True)

arch = os.path.join(ROOT, "warehouse", "archive", DEMAND, "2026-11.csv")
parts = []
use = ["_archived_at", "_op", "entity", "variable", "ts_utc", "value"]
for chunk in pd.read_csv(arch, skiprows=len(header(arch)), dtype=str, keep_default_na=False, chunksize=CHUNK, usecols=use):
    parts.append(chunk[chunk["entity"].isin(ENT) & (chunk["_op"] == "upsert")])
a = pd.concat(parts, ignore_index=True)
pre, post = a[a["_archived_at"] <= CUT], a[a["_archived_at"] > CUT]
k = ["entity", "variable", "ts_utc"]
last_pre = pre.sort_values("_archived_at").drop_duplicates(k, keep="last").set_index(k)["value"].to_dict()
pre_max = pre.groupby(["entity", "variable"])["ts_utc"].max().to_dict()
post_keys = set(map(tuple, post[k].drop_duplicates().values))
print(f"archive (the seven authorities): {len(a)} lines, {len(pre)} before the cut, {len(post)} after", flush=True)
cnt = {"drop": 0, "revert": 0, "unknown": 0, "rows": 0}


def fix_demand(c):
    cnt["rows"] += len(c)
    m = c["entity"].isin(ENT)
    if not m.any():
        return c
    keep = pd.Series(True, index=c.index)
    for i in c.index[m]:
        key = (c.at[i, "entity"], c.at[i, "variable"], c.at[i, "ts_utc"])
        if key not in post_keys:
            continue
        if key in last_pre:
            c.at[i, "value"] = last_pre[key]
            cnt["revert"] += 1
        elif key[2] > pre_max.get(key[:2], ""):
            keep[i] = False
            cnt["drop"] += 1
        else:
            cnt["unknown"] += 1
    return c[keep]


stream(DEMAND, fix_demand)
print(f"{DEMAND}: {cnt['rows']} rows; the seven authorities after the cut: {cnt['drop']} new hours left out, {cnt['revert']} "
      f"values set back to their last pre-cut value, {cnt['unknown']} changed rows whose earlier value is in an earlier month "
      "(kept as now)", flush=True)
print("done")
