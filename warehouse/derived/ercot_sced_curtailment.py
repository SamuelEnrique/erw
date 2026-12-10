#!/usr/bin/env python3
"""ERCOT wind and solar dispatched below their limit, by zone and hour, from the 60-day SCED disclosure (chain 820,
session 15004, part C).

    python warehouse/derived/ercot_sced_curtailment.py --reduce            # each saved zip to a day file (no request)
    python warehouse/derived/ercot_sced_curtailment.py --reduce --only 2026-08-27
    python warehouse/derived/ercot_sced_curtailment.py --combine --out DIR # the day files to one series file

Energy Research Warehouse (ERW). ERCOT publishes no curtailment figure. Its 60-Day SCED Disclosure (report type 13052,
one zip a day for the operating day 60 days before) holds, in 60d_SCED_Gen_Resource_Data, a row for every generation
resource at every SCED run (about every five minutes): its High Sustained Limit (HSL, the output it reports it can
sustain), its Base Point (the output SCED dispatched it to), its Telemetered Net Output and its status. For a wind
(WIND) or solar (PVGR) resource:

    dispatched below the limit (MW) = max(0, HSL - Base Point)      the measure of this file
    output below the limit (MW)     = max(0, HSL - Telemetered Net Output)   beside it, as the system-wide estimate has it

The first is the usual reading of economic and congestion curtailment in ERCOT: SCED told the resource to produce less
than it said it could. It is still the ERW's estimate and not a figure of ERCOT's: an HSL can be set low or high by the
resource's own forecast. A run counts when the resource's status is not OFF or OUT and its HSL is above zero.

An hour's MWh is the mean MW over the runs in the hour (the runs are about five minutes apart; their exact spacing is
not weighted). A resource is placed in a zone of ERCOT's Capacity, Demand and Reserves report (ercot_cdr_units: COASTAL,
HOUSTON, NORTH, PANHANDLE, SOUTH, WEST) by its unit code, else by its station (the code before the first '_') when all
the station's units carry one zone; a resource placed by neither is counted as "not placed", never guessed.

ERCOT stamps a run in Central prevailing time; the stamps are read to UTC. A day with a repeated hour (the autumn
change) is left out with its reason, as ercot_sced_esr.py does. Calendar 2025 and 2026 only. No request is made: the
zips are those saved by ercot_sced_esr.py under warehouse/raw/ercot_60d_sced/zips/. Method:
docs/methods/ercot_sced_curtailment.md.
"""
import argparse
import datetime as dt
import glob
import io
import json
import os
import re
import sys
import zipfile

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
RAW = os.path.join(ROOT, "warehouse", "raw", "ercot_60d_sced")
ZIPS = os.path.join(RAW, "zips")
DAYS = os.path.join(RAW, "curtail_days")
TYPES = {"WIND": "wind", "PVGR": "solar"}
COLS = ["SCED Time Stamp", "Repeated Hour Flag", "Resource Name", "Resource Type", "HSL", "Base Point", "Telemetered Net Output", "Telemetered Resource Status"]
OFF = {"OFF", "OUT"}
YEARS = ("2025", "2026")
CDR = "ercot_cdr_units"
TZ = "America/Chicago"


def header_rows(path):
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return n


def zone_map(out_dir):
    """{resource name: zone}, {station: zone}: CDR units by unit code, and stations whose units all carry one zone."""
    p = os.path.join(out_dir, CDR + ".csv")
    d = pd.read_csv(p, skiprows=header_rows(p), dtype=str, usecols=["x_unit_code", "x_zone"]).dropna()
    by_unit = d.groupby("x_unit_code")["x_zone"].agg(lambda s: sorted(set(s)))
    units = {u: z[0] for u, z in by_unit.items() if len(z) == 1}
    d["station"] = d["x_unit_code"].str.split("_").str[0]
    by_st = d.groupby("station")["x_zone"].agg(lambda s: sorted(set(s)))
    stations = {s: z[0] for s, z in by_st.items() if len(z) == 1}
    return units, stations


def place(name, units, stations):
    if name in units:
        return units[name], "unit"
    st = name.split("_")[0]
    if st in stations:
        return stations[st], "station"
    return "not placed", "none"


def operating_day(z, gen_name):
    """The operating day: the date of the generation file's first SCED run (Central). The file's name carries the day
    the zip was posted, 60 days later, not the operating day."""
    with z.open(gen_name) as f:
        first = pd.read_csv(f, usecols=["SCED Time Stamp"], nrows=1)["SCED Time Stamp"].iloc[0]
    return dt.datetime.strptime(first, "%m/%d/%Y %H:%M:%S").date()


def reduce_zip(path, units, stations):
    """(day, frame of resource-hour rows, a note) for one zip. Rows: hour_utc, resource, fuel, zone, how, runs,
    hsl_mwh, base_point_mwh, tno_mwh, below_dispatch_mwh, below_output_mwh."""
    z = zipfile.ZipFile(path)
    gen = [n for n in z.namelist() if "SCED_Gen_Resource_Data" in n]
    if len(gen) != 1:
        raise ValueError(f"{os.path.basename(path)}: {len(gen)} generation files")
    day = operating_day(z, gen[0])
    parts = []
    with z.open(gen[0]) as f:
        for ch in pd.read_csv(f, usecols=COLS, chunksize=250_000, low_memory=False):
            ch = ch[ch["Resource Type"].isin(TYPES)]
            if len(ch):
                parts.append(ch)
    df = pd.concat(parts, ignore_index=True)
    if (df["Repeated Hour Flag"].astype(str).str.upper() == "Y").any():
        return day, None, "a repeated hour (the autumn change): left out"
    ts = pd.to_datetime(df["SCED Time Stamp"], format="%m/%d/%Y %H:%M:%S")
    df["ts"] = ts.dt.tz_localize(TZ, ambiguous="raise", nonexistent="raise").dt.tz_convert("UTC")
    for c in ("HSL", "Base Point", "Telemetered Net Output"):
        df[c] = pd.to_numeric(df[c], errors="coerce")
    ok = ~df["Telemetered Resource Status"].astype(str).str.upper().isin(OFF) & (df["HSL"] > 0) & df["Base Point"].notna()
    df = df[ok].copy()
    df["below_dispatch"] = (df["HSL"] - df["Base Point"]).clip(lower=0)
    df["below_output"] = (df["HSL"] - df["Telemetered Net Output"]).clip(lower=0)
    df["hour_utc"] = df["ts"].dt.floor("h")
    g = df.groupby(["hour_utc", "Resource Name", "Resource Type"]).agg(
        runs=("HSL", "size"), hsl_mwh=("HSL", "mean"), base_point_mwh=("Base Point", "mean"), tno_mwh=("Telemetered Net Output", "mean"),
        below_dispatch_mwh=("below_dispatch", "mean"), below_output_mwh=("below_output", "mean")).reset_index()
    g["fuel"] = g["Resource Type"].map(TYPES)
    pl = g["Resource Name"].map(lambda n: place(n, units, stations))
    g["zone"] = pl.str[0]
    g["how"] = pl.str[1]
    g = g.rename(columns={"Resource Name": "resource"}).drop(columns=["Resource Type"])
    return day, g, f"{len(df):,} runs of {g['resource'].nunique()} resources"


def cmd_reduce(a):
    units, stations = zone_map(a.out_dir)
    os.makedirs(DAYS, exist_ok=True)
    zips = sorted(glob.glob(os.path.join(ZIPS, "*.zip")))
    log = open(os.path.join(DAYS, "reduce.log"), "a", encoding="utf-8")
    done = 0
    for p in zips:
        try:
            z = zipfile.ZipFile(p)
            gen = [n for n in z.namelist() if "SCED_Gen_Resource_Data" in n]
            day = operating_day(z, gen[0]) if len(gen) == 1 else None
        except Exception as e:  # noqa: BLE001
            print(f"{os.path.basename(p)}: unreadable: {e}", file=log, flush=True)
            continue
        if day is None or str(day.year) not in YEARS or (a.only and str(day) not in a.only):
            continue
        out = os.path.join(DAYS, f"{day}.csv")
        if os.path.exists(out) and not a.again:
            continue
        t0 = dt.datetime.now(dt.timezone.utc)
        try:
            day, g, note = reduce_zip(p, units, stations)
        except Exception as e:  # noqa: BLE001
            print(f"{day}: failed: {type(e).__name__}: {e}", file=log, flush=True)
            print(f"{day}: failed: {e}")
            continue
        if g is None:
            print(f"{day}: {note}", file=log, flush=True)
            continue
        g.to_csv(out + ".tmp", index=False, float_format="%.4f")
        os.replace(out + ".tmp", out)
        done += 1
        secs = (dt.datetime.now(dt.timezone.utc) - t0).total_seconds()
        msg = f"{day}: {note}; {os.path.basename(p)}; {secs:.0f} s"
        print(msg, file=log, flush=True)
        print(msg, flush=True)
    print(f"reduced {done} days")
    return 0


VARS = {"hsl_mwh": "hsl_mwh", "base_point_mwh": "base_point_mwh", "below_dispatch_mwh": "below_dispatch_mwh", "below_output_mwh": "below_output_mwh"}
NAME = "ercot_sced_curtailment_hourly"
SOURCE = "ercot:np3-965-er"
SOURCE_URL = "https://www.ercot.com/mp/data-products/data-product-details?id=NP3-965-ER"


def read_days():
    files = sorted(glob.glob(os.path.join(DAYS, "20*.csv")))
    if not files:
        raise RuntimeError(f"no day files in {DAYS}: run --reduce first")
    return files, pd.concat((pd.read_csv(p) for p in files), ignore_index=True)


def cmd_combine(a):
    """The series table (zone and fuel by UTC hour, the four MWh variables, with the resources placed and counted) and
    the page file (by month and by Central hour of day)."""
    files, d = read_days()
    days = [os.path.basename(p)[:10] for p in files]
    run_at = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    g = d.groupby(["zone", "fuel", "hour_utc"])[list(VARS)].sum().reset_index()
    tot = d.groupby(["fuel", "hour_utc"])[list(VARS)].sum().reset_index().assign(zone="ALL")
    g = pd.concat([g, tot], ignore_index=True)
    rows = g.melt(id_vars=["zone", "fuel", "hour_utc"], value_vars=list(VARS), var_name="v", value_name="value")
    rows["entity"] = "ercot:" + rows["zone"].str.upper().str.replace(" ", "_")
    rows["variable"] = rows["fuel"] + "_" + rows["v"]
    ts = pd.to_datetime(rows["hour_utc"], utc=True)
    out = pd.DataFrame({
        "entity": rows["entity"], "variable": rows["variable"], "ts_utc": ts.dt.strftime("%Y-%m-%dT%H:%M:%SZ"), "value": rows["value"].round(4),
        "unit": "MWh", "freq": "PT1H", "geo": "US-TX", "market": "ercot_rtm", "node": rows["zone"], "source": SOURCE, "source_url": SOURCE_URL,
        "retrieved_at": dt.datetime.strptime(run_at, "%Y%m%dT%H%M%SZ").strftime("%Y-%m-%dT%H:%M:%SZ"), "vintage": ""})
    out = out.sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True)
    placed = d.drop_duplicates("resource").groupby("how")["resource"].count().to_dict()
    log = os.path.join(DAYS, "reduce.log")
    left = [l.strip() for l in open(log, encoding="utf-8")] if os.path.exists(log) else []
    zips = sorted({m.group(0) for l in left for m in [re.search(r"ext\.\S+?\.zip", l)] if m})
    left = [l for l in left if "left out" in l or "failed" in l or "unreadable" in l]
    # when ERCOT's files were retrieved: the saved zips' times, as ercot_sced_esr.py wrote them
    when = sorted(dt.datetime.fromtimestamp(os.path.getmtime(os.path.join(ZIPS, z)), dt.timezone.utc) for z in zips if os.path.exists(os.path.join(ZIPS, z)))
    got = f"{when[0]:%Y-%m-%dT%H:%MZ} to {when[-1]:%Y-%m-%dT%H:%MZ} ({len(when)} zips)" if when else "not read (no zip found)"
    os.makedirs(a.out, exist_ok=True)
    path = os.path.join(a.out, NAME + ".csv")
    head = [
        "# Energy Research Warehouse (ERW): ERCOT wind and solar dispatched below their High Sustained Limit, by CDR zone and hour, from the 60-day SCED disclosure (chain 820, session 15004). The ERW's estimate; ERCOT publishes no curtailment figure.",
        "# Shape: series (docs/datastandard.md v0). entity ercot:<zone> (the zones of ERCOT's CDR report, NOT_PLACED for resources no CDR unit or station places, ALL the sum); variable <wind|solar>_<hsl|base_point|below_dispatch|below_output>_mwh; below_dispatch = max(0, HSL - Base Point), below_output = max(0, HSL - Telemetered Net Output), each the hour's mean MW over its SCED runs.",
        f"# Days: {len(days)}, {days[0]} to {days[-1]} (operating days, Central). Left out: {'; '.join(left) if left else 'none'}.",
        f"# Resources placed: {placed.get('unit', 0)} by unit code, {placed.get('station', 0)} by station, {placed.get('none', 0)} not placed (ercot_cdr_units).",
        f"# Source: {SOURCE} ERCOT, 60-Day SCED Disclosure Reports (report type 13052), 60d_SCED_Gen_Resource_Data, {SOURCE_URL}; the zips saved by warehouse/connectors/ercot_sced_esr.py under warehouse/raw/ercot_60d_sced/zips (no request made), retrieved {got}.",
        f"# Retrieved: {run_at} (UTC) by warehouse/derived/ercot_sced_curtailment.py; method docs/methods/ercot_sced_curtailment.md. Internal: no published figure covers these months.",
    ]
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(head) + "\n")
        out.to_csv(f, index=False, lineterminator="\n")
    os.replace(path + ".tmp", path)
    print(f"{path}: {len(out):,} rows")
    if a.page:
        write_page(d, days, placed, left, run_at, a.page)
    return 0


def write_page(d, days, placed, left, run_at, page):
    """The page file: by zone and fuel, each month's four sums and the share below dispatch; and each zone's mean MW
    below dispatch by Central hour of day (the clock of the day, 0 to 23), over the days held."""
    d = d.copy()
    t = pd.to_datetime(d["hour_utc"], utc=True).dt.tz_convert(TZ)
    d["month"] = t.dt.strftime("%Y-%m")
    d["hod"] = t.dt.hour
    zones = sorted(z for z in d["zone"].unique() if z != "not placed") + ["not placed"]
    months = sorted(d["month"].unique())
    mo = d.groupby(["zone", "fuel", "month"])[list(VARS)].sum()
    by_month = {}
    for (z, f, m), r in mo.iterrows():
        by_month.setdefault(z, {}).setdefault(f, {})[m] = [round(float(r[k]), 1) for k in VARS]
    tot = d.groupby(["fuel", "month"])[list(VARS)].sum()
    for (f, m), r in tot.iterrows():
        by_month.setdefault("ALL", {}).setdefault(f, {})[m] = [round(float(r[k]), 1) for k in VARS]
    # by hour of day: total MWh below dispatch in that clock hour over all days, over the number of such hours held
    hh = d.groupby(["zone", "hod", "hour_utc"])["below_dispatch_mwh"].sum().reset_index()
    hod = hh.groupby(["zone", "hod"])["below_dispatch_mwh"].agg(["sum", "size"])
    by_hour = {z: [None] * 24 for z in zones}
    for (z, h), r in hod.iterrows():
        by_hour[z][int(h)] = round(float(r["sum"] / r["size"]), 1)
    doc = dict(what="ERCOT wind and solar dispatched below their High Sustained Limit, by CDR zone: the ERW's estimate from ERCOT's 60-day SCED disclosure. Not a curtailment figure of ERCOT's.",
               built=run_at, built_by="warehouse/derived/ercot_sced_curtailment.py", method="docs/methods/ercot_sced_curtailment.md", table=NAME,
               days=len(days), first=days[0], last=days[-1], left_out=left, placed=placed, vars=list(VARS), zones=zones, months=months,
               by_month=by_month, by_hour_mw=by_hour, clock="US Central prevailing time, hour beginning")
    os.makedirs(os.path.dirname(os.path.abspath(page)), exist_ok=True)
    with open(page + ".tmp", "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, separators=(",", ":"))
        f.write("\n")
    os.replace(page + ".tmp", page)
    print(f"{page}: {os.path.getsize(page):,} bytes")


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW: ERCOT wind and solar dispatched below their limit, by zone and hour")
    ap.add_argument("--reduce", action="store_true")
    ap.add_argument("--only", nargs="*", default=[])
    ap.add_argument("--again", action="store_true")
    ap.add_argument("--out-dir", default=os.path.join(ROOT, "warehouse", "output"), help="where ercot_cdr_units.csv is read")
    ap.add_argument("--combine", action="store_true")
    ap.add_argument("--out", default=os.path.join(ROOT, "warehouse", "output", "analysis_internal"), help="where the series table is written")
    ap.add_argument("--page", default="", help="also write the page file here (site/data/curtailment/ercot_zones.json)")
    a = ap.parse_args(argv)
    if a.reduce:
        return cmd_reduce(a)
    if a.combine:
        return cmd_combine(a)
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
