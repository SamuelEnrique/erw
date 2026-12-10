#!/usr/bin/env python3
"""The CO2 of a generator's output on the generator tab (/cost-of-power/seller), at its grid's average rate (chain 820,
session 15005, part A item 5).

Energy Research Warehouse (ERW). The generator tab's model (warehouse/derived/merchant_revenue.py) gives a MW of solar
or wind the output of its balancing authority's whole fleet that hour over the fleet's installed nameplate that month
(EIA-930's Adjusted SUN and WND generation, EIA-860M's generators). That output does not depend on the hub it is priced
at or on the financing, so the tons are per MW of a grid and fuel, the same for scenarios A and B. For each hour of the
page's last twelve months (the snapshot's months, its own rule):

    t CO2 at the average rate = output (MWh per MW) x the balancing authority's intensity (kg per MWh consumed) / 1000

the CO2 the grid's average MWh carried in the hours the plant produced: the average emissions of the energy its output
stands beside, not the emissions it displaces (a marginal figure the warehouse does not hold). An hour of output with no
intensity leaves its local day out whole, and the days are named; nothing is scaled up for them. Before it writes, the
builder sums each month's output as the model does and refuses unless it equals the snapshot's energy_per_mw (to its
fourth decimal), so the hours are the page's own.

    python warehouse/derived/generator_carbon.py                    # tables from warehouse/output
    python warehouse/derived/generator_carbon.py --ci-dir DIR --cache-dir DIR   # an intensity table elsewhere; the fleet's hours cached

It writes site/data/seller/carbon.json, nothing under warehouse/output, and needs no data lock.
Method: docs/methods/battery_carbon.md, "The generator tab".
"""
import argparse
import datetime as dt
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import battery_carbon as bc  # noqa: E402
import cost_of_power as cp  # noqa: E402
import generator_hourly_export as gx  # noqa: E402
import iso_prices as ip  # noqa: E402
import merchant_hubs as mh  # noqa: E402
import merchant_revenue as mr  # noqa: E402
import price_board as pb  # noqa: E402

OUT = os.path.join(ROOT, "site", "data", "seller", "carbon.json")
SNAPSHOT = os.path.join(ROOT, "site", "data", "merchant_snapshot.json")
GRIDS = ("ercot", "caiso")
FUELS = {"solar": ("sun", "SUN"), "wind": ("wnd", "WND")}
TOL = 0.00005 + 1e-7


def last_twelve(snap_iso, near, fuel):
    months = snap_iso["months"]
    for m in sorted(months, reverse=True):
        def held(t):
            r = months.get(t, {})
            a = r.get(fuel)
            return bool(a) and a.get("hours", 0) / r["him"] >= near - 1e-9
        if not held(m):
            continue
        twelve = [gx.prev_month(m, k) for k in range(11, -1, -1)]
        if all(held(t) for t in twelve):
            return twelve
    return None


def grid_case(iso, snap, gens, ci_dir, cache_dir, log):
    tz = pb.TZ[iso]
    df, table = cp.prices_of(iso, "rtm", log)
    price = cp.hourly(df)
    fuel, path = mh.fleet_hours(iso, cache_dir, log)
    start = max(price.index.min(), pd.Timestamp(mr.SHAPE_START, tz="UTC"))
    h = pd.DataFrame({"p": price}).loc[start:].join(fuel, how="left")
    h["month"] = h.index.tz_convert(tz).strftime("%Y-%m")
    h["day"] = h.index.tz_convert(tz).strftime("%Y-%m-%d")
    inten = bc.read_intensity(ci_dir, bc.BA[iso])
    h["ci"] = inten.reindex(h.index).values
    s_iso = snap["isos"][iso]
    out = {}
    for name, (col, src) in FUELS.items():
        l12 = last_twelve(s_iso, snap["defaults"]["near"], name)
        if not l12:
            out[name] = dict(why="no twelve months held")
            continue
        caps = {m: mr.capacity(gens, mr.BA[iso], src, m) for m in l12}
        g = h[h["month"].isin(l12)].copy()
        g["mw"] = g["month"].map(caps)
        g["e"] = np.where(g["mw"] > 0, g[col] / g["mw"], np.nan)
        g = g.dropna(subset=["e"])
        bad = []
        for m in l12:
            e = float(g.loc[g["month"] == m, "e"].sum())
            want = s_iso["months"][m][name]["energy_per_mw"]
            if abs(e - want) > TOL:
                bad.append(f"{m}: {e:.4f} here, {want} in the snapshot")
        if bad:
            raise RuntimeError(f"{iso} {name}: the hours are not the model's: " + "; ".join(bad[:4]))
        lack = g["ci"].isna() & (g["e"].abs() > 1e-9)
        out_days = sorted(g.loc[lack, "day"].unique())
        kept = g[~g["day"].isin(out_days)]
        kg = float((kept["e"] * kept["ci"].fillna(0)).sum())
        mwh = float(kept["e"].sum())
        out[name] = dict(months=l12, mwh_per_mw=round(float(g["e"].sum()), 4), mwh_per_mw_carbon=round(mwh, 4), t_per_mw=round(kg / 1000, 4),
                         kg_per_mwh=round(kg / mwh, 4) if mwh else None, days_out_list=out_days, days=int(g["day"].nunique()))
        log(f"  {iso} {name}: {out[name]['t_per_mw']} t per MW over {l12[0]} to {l12[-1]}; {len(out_days)} days left out")
    return out, table, os.path.relpath(path, ROOT).replace(os.sep, "/")


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW: the CO2 of a generator's output on the generator tab, at the average rate")
    ap.add_argument("--in-dir", default=ip.OUT_DIR)
    ap.add_argument("--ci-dir", default="")
    ap.add_argument("--cache-dir", default="")
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args(argv)
    in_dir = os.path.abspath(a.in_dir)
    ci_dir = os.path.abspath(a.ci_dir) if a.ci_dir else in_dir
    ip.OUT_DIR = in_dir
    with open(SNAPSHOT, encoding="utf-8") as f:
        snap = json.load(f)
    gens, _ = mr.read_gens()
    cases, tables = {}, {}
    for iso in GRIDS:
        cases[iso], tables[iso], wb = grid_case(iso, snap, gens, ci_dir, a.cache_dir or None, print)
        tables[iso] = f"{tables[iso]}; eia860m_operating_generators; eia860m_retired_generators; {wb}"
    p = os.path.join(ci_dir, bc.CI_TABLE + ".csv")
    doc = dict(what="ERW: the CO2 of a MW of solar or wind on the generator tab, at the balancing authority's average rate in each hour (chain 820). Average, not marginal.",
               built=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), built_by="warehouse/derived/generator_carbon.py",
               snapshot_built=snap["built"], intensity=dict(table=bc.CI_TABLE, variable=bc.CI_VARIABLE, entities={g: bc.BA[g] for g in GRIDS},
               retrieved=gx.header_value(p, "Retrieved: ").split(" (UTC)")[0]), tables=tables, cases=cases)
    out = os.path.abspath(a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out + ".tmp", "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, separators=(",", ":"))
        f.write("\n")
    os.replace(out + ".tmp", out)
    print(f"{out}: bytes={os.path.getsize(out)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
