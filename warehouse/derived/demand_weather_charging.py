#!/usr/bin/env python3
"""California's demand growth with the weather taken out, read again without the power its batteries draw to charge
(chain 1010, item ECO-04).

Energy Research Warehouse (ERW). EIA's demand for California (Form EIA-930, CISO) counts the power the grid's batteries
take when they charge. The weather view of the demand page fits demand to temperature on 2019 to 2021, when the fleet
was small, and reads each later year against that fit, so the fleet's growth lands in the part the temperature does not
explain. This script reads California's figures a second time with the charging taken off hour by hour before the fit,
so that the page works its sentence out from a file and nothing is typed.

    charging of an hour    CAISO's own supply by fuel, the column batteries (positive discharging): where the hour's
                           mean is below zero, that mean with its sign turned, MW; zero in every other hour held
                           (the reading of demand_growth_charging.py, word for word)
    demand without it      EIA's demand of the hour, set right for its late hours as the demand tables set it
                           (caiso_join.true_hours), less the charging of the same hour. An hour CAISO's supply does
                           not hold keeps EIA's figure: nothing is taken off and the hour is counted (hours_kept)
    the fit                demand_weather.py's own, called for California alone with the terms the site's file was
                           built with: the same 48 kinds of hour, the same years, the same rule for a finding

Before anything is written the script fits EIA's demand as printed and sets every figure beside the site's own file
(site/data/demand_weather.json): if one differs by more than 0.0001 it stops, because then this reading is not the
builder's and the two figures could not stand in one sentence.

It reads four tables and writes none: eia930_ba_demand_hourly, caiso_fuel_supply_history, caiso_fuel_supply and
noaa_grid_weather_hourly.

Written (no data lock: nothing under warehouse/output):

    site/data/demand_weather_charging.json    each year's four figures without the charging, the fit's error, the
                                              hours, and each table's own source and retrieval lines

    python warehouse/derived/demand_weather_charging.py --in-dir C:/.../warehouse/output [--site-dir site]

Method: docs/methods/demand_weather.md, "California without the batteries' charging". The builder itself is not
changed here: taking the charging off inside demand_weather.py waits for a rebuild.
"""

import argparse
import datetime as dt
import json
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import caiso_join as cj  # noqa: E402
import demand_growth as dg  # noqa: E402
import demand_growth_charging as ch  # noqa: E402
import demand_weather as dw  # noqa: E402

BA = "CISO"
DEMAND = "eia930_ba_demand_hourly"
ENTITY = "eia930:CISO"
VARIABLE = "demand_mw"
KEPT = ("actual", "expected", "base", "base_expected", "growth_pct", "weather_pct", "unexplained_pct", "used", "wanted",
        "base_years", "at", "uncertainty_pct", "holdouts", "window", "outside", "finding")
SAME = ("actual", "expected", "growth_pct", "weather_pct", "unexplained_pct", "uncertainty_pct")
NEAR = 0.0001


def read_demand(path):
    """EIA's hourly demand for California from the table: a series by the hour's start (UTC), and the table's
    "# Source" and "# Retrieved" lines. The comment lines are skipped at the top of the file only."""
    ts, mw, said, cols = [], [], [], None
    with open(path, encoding="utf-8", newline="") as f:
        for line in f:
            if cols is None and line.startswith("#"):
                if line.startswith("# Source") or line.startswith("# Retrieved"):
                    said.append(line[1:].strip())
                continue
            if cols is None:
                cols = line.rstrip("\r\n").split(",")
                e, v, t, x = (cols.index(c) for c in ("entity", "variable", "ts_utc", "value"))
                continue
            if not line.startswith(ENTITY + "," + VARIABLE + ","):
                continue
            r = line.split(",", max(e, v, t, x) + 1)
            if r[e] != ENTITY or r[v] != VARIABLE or r[x] == "":
                continue
            ts.append(r[t])
            mw.append(float(r[x]))
    s = pd.Series(mw, index=pd.to_datetime(ts, utc=True))
    s = s[~s.index.duplicated(keep="last")].sort_index()
    return s[s.index >= pd.Timestamp(f"{dg.BASE - 1}-12-31", tz="UTC")], said


def read_charging(in_dir):
    """The charging of each hour CAISO's supply holds, MW (zero where the batteries were not drawing), and the tables."""
    hours, tables = {}, []
    for name in ch.TABLES:
        got, said = ch.read(os.path.join(in_dir, name + ".csv"))
        if not got:
            raise SystemExit(f"FAILED: {name} holds no hour of {ch.ENTITY} {ch.VARIABLE}; nothing written")
        hours.update(got)
        tables.append({"table": name, "hours": len(got), "first": min(got), "last": max(got), "said": said})
    s = pd.Series(hours)
    s.index = pd.to_datetime(s.index, utc=True)
    return (-s.clip(upper=0)).sort_index(), tables


def figures(res):
    """A fit's years as the site's file writes them: {year: {figure: {...}}}, rounded as the builder rounds."""
    return dw.clean({y: {m: (None if g is None else {k: g[k] for k in KEPT if k in g}) for m, g in row.items()} for y, row in res["years"].items()})


def same_as_site(printed, site):
    """Every figure of the fit on EIA's demand as printed, beside the site's file: the list of those that differ."""
    off = []
    for y, row in site["grids"][BA]["years"].items():
        for m, g in row.items():
            mine = (printed.get(y) or {}).get(m)
            if (g is None) != (mine is None):
                off.append(f"{y} {m}: one is absent")
                continue
            if g is None:
                continue
            for k in SAME:
                a, b = g.get(k), mine.get(k)
                if (a is None) != (b is None) or (a is not None and abs(a - b) > NEAR):
                    off.append(f"{y} {m} {k}: the site's file {a}, this reading {b}")
            if g.get("finding") != mine.get("finding"):
                off.append(f"{y} {m}: finding differs")
    return off


def build(in_dir, site_dir):
    with open(os.path.join(site_dir, "data", "demand_weather.json"), encoding="utf-8") as f:
        site = json.load(f)
    dew = bool((site.get("dew") or {}).get("adopted"))
    features = dw.FEATURES_DEW if dew else dw.FEATURES
    tz = dg.AREAS[BA]["tz"]
    demand, said = read_demand(os.path.join(in_dir, DEMAND + ".csv"))
    if demand.empty:
        raise SystemExit(f"FAILED: {DEMAND} holds no hour of {ENTITY} {VARIABLE}; nothing written")
    demand = cj.true_hours(demand.to_frame("demand"))["demand"]
    charging, tables = read_charging(in_dir)
    weather_path = os.path.join(in_dir, dw.WEATHER + ".csv")
    weather = dw.read_weather(weather_path)[BA]
    printed = dw.analyse(demand, weather, tz, BA, features)
    off = same_as_site(figures(printed), site)
    if off:
        raise SystemExit("FAILED: this reading of EIA's demand is not the site's file's; nothing written\n  " + "\n  ".join(off[:12]))
    held = charging.reindex(demand.index)
    less = demand - held.fillna(0.0)
    res = dw.analyse(less, weather, tz, BA, features)
    if not res["years"]:
        raise SystemExit("FAILED: no year could be fitted without the charging; nothing written")
    f = res["fit"]
    with_d = demand.notna()
    return {
        "file": "demand_weather_charging",
        "what": "California's demand growth with the weather taken out, read again with the power its batteries draw to charge taken off "
                "EIA's demand hour by hour before the fit. The fit, its years and its rule for a finding are those of demand_weather.json.",
        "built": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "by": "warehouse/derived/demand_weather_charging.py",
        "grid": BA, "train": list(dw.TRAIN), "dew": dew, "through": f"{res['newest']}-{res['through']}" if res["through"] else None, "newest": res["newest"],
        "site_file_built_at": site.get("built_at"), "site_file_through": site.get("through"), "same_as_site": True,
        "hours": {"demand": int(with_d.sum()), "charging_held": int((with_d & held.notna()).sum()), "hours_kept": int((with_d & held.isna()).sum())},
        "fit": {k: (round(f[k], 4) if isinstance(f[k], float) else f[k]) for k in ("hours", "in_sample_mape_pct", "oos_mape_pct", "oos_daily_mape_pct")},
        "tables": [{"table": DEMAND, "hours": int(with_d.sum()), "first": demand.index.min().strftime("%Y-%m-%dT%H:%M:%SZ"),
                    "last": demand.index.max().strftime("%Y-%m-%dT%H:%M:%SZ"), "said": said}] + tables + [{"table": dw.WEATHER}],
        "years": figures(res),
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW: California's weather fit without the batteries' charging, for the demand page")
    ap.add_argument("--in-dir", required=True, help="the folder of the warehouse's tables (read only)")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"), help="the site's folder; demand_weather.json is read from its data/ and the file goes there")
    a = ap.parse_args(argv)
    out = build(a.in_dir, a.site_dir)
    path = os.path.join(a.site_dir, "data", "demand_weather_charging.json")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")
    for y, row in out["years"].items():
        print(f"  {y}: " + "; ".join(f"{m} {g['unexplained_pct']:+.2f} give or take {g['uncertainty_pct']:.2f} ({'a finding' if g['finding'] else 'not a finding'})" for m, g in row.items() if g and g.get("uncertainty_pct") is not None))
    print(f"demand_weather_charging: {len(out['years'])} years; {out['hours']['hours_kept']} of {out['hours']['demand']} hours keep EIA's figure; {os.path.getsize(path)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
