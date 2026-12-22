#!/usr/bin/env python3
"""US LNG export capacity at each year's end, and what is being built or approved (chain 975, session 31016).

Energy Research Warehouse (ERW), derived. Method: docs/methods/us_lng_capacity_annual.md. One `series` table:

    us_lng_capacity_annual

Input: eia_lng_liquefaction_projects, EIA's U.S. Liquefaction Capacity file as the warehouse holds it. Every figure is a sum of
EIA's baseload capacities, in Bcf a day. A train counts from its in-service date, which EIA defines as the day its first
commissioning cargo shipped. EIA's date for a train still being built is a plan (a year or half year) and is never read.

    baseload_in_operation    trains EIA lists in commercial operation today, at each year's end
    baseload_shipping        the same and the trains EIA lists as commissioning, which have shipped cargoes
    *_added                  what each measure gained in the year
    *_at_file_date           the present day: operating, commissioning, under construction, approved and not begun

The build stops on a status, date or capacity it does not know, and unless the end of 2023 meets the 11.4 Bcf a day of
baseload capacity EIA itself stated for that year.

    python warehouse/derived/lng_capacity.py [--in-dir DIR] [--out-dir DIR]
"""

import argparse
import datetime as dt
import os
import sys
import traceback

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "connectors"))
import iso_prices as ip  # noqa: E402

NAME = "us_lng_capacity_annual"
INPUT = "eia_lng_liquefaction_projects"
SOURCE = "erw:us_lng_capacity_annual"
METHOD = "docs/methods/us_lng_capacity_annual.md"
METHOD_URL = "https://github.com/SamuelEnrique/erw/blob/main/docs/methods/us_lng_capacity_annual.md"
ENTITY = "lng_capacity:us"
STAGES = {("existing_under_construction", "operating"): "operating", ("existing_under_construction", ""): "commissioning",
          ("existing_under_construction", "under_construction"): "under_construction", ("approved", "planned"): "approved"}
EIA_STATED = (2023, 11.4)  # EIA, Today in Energy 62984: North America, baseload, 2023, when only the United States exported


def read_projects(path):
    with open(path, encoding="utf-8") as f:
        n = next(i for i, line in enumerate(f) if not line.startswith("#"))
    return pd.read_csv(path, skiprows=n, dtype=str, keep_default_na=False)


def number(v, what):
    try:
        x = float(v)
    except ValueError:
        x = float("nan")
    if not x > 0:
        raise RuntimeError(f"{what}: no capacity ({v!r})")
    return x


def prepare(d):
    """(rows with stage, bcfd and first_cargo; the file's own day). Raises on anything the method does not cover."""
    if d["entity_id"].duplicated().any():
        raise RuntimeError("a train is listed twice")
    vintages = set(d["vintage"])
    if len(vintages) != 1:
        raise RuntimeError(f"the table mixes {len(vintages)} editions of EIA's file")
    day = pd.Timestamp(vintages.pop()).tz_localize(None).normalize()
    out = []
    for _, r in d.iterrows():
        stage = STAGES.get((r["x_sheet"], r["status"]))
        if stage is None or (stage == "commissioning" and r["x_status"].strip().lower() != "commissioning"):
            raise RuntimeError(f"{r['entity_id']}: a status the method does not know ({r['x_sheet']}, {r['status']!r}, {r['x_status']!r})")
        first = pd.NaT
        if stage in ("operating", "commissioning"):
            first = pd.to_datetime(r["status_date"], format="%Y-%m-%d", errors="coerce")
            if pd.isna(first) or first > day:
                raise RuntimeError(f"{r['entity_id']}: {stage} without an in-service date up to {day.date()} ({r['status_date']!r})")
        elif r["status_date"]:
            raise RuntimeError(f"{r['entity_id']}: {stage}, but with an in-service day {r['status_date']}")
        if stage == "approved":
            if "baseload_bcfd:Note A" in r["x_marks"]:  # a second application for a project already on the sheet
                continue
            x = number(r["x_peak_bcfd"], r["entity_id"])  # this sheet's column is the whole project's design capacity
            each, trains = number(r["x_baseload_bcfd"], r["entity_id"]), number(r["x_trains"], r["entity_id"])
            if abs(each * trains - x) > 0.0151:
                raise RuntimeError(f"{r['entity_id']}: {trains:g} trains of {each} are not the project's {x}")
        else:
            x = number(r["x_baseload_bcfd"], r["entity_id"])
        out.append((r["entity_id"], stage, x, first))
    return pd.DataFrame(out, columns=["entity_id", "stage", "bcfd", "first_cargo"]), day


def capacity_rows(p, day):
    """[(variable, ts_utc, value, freq)]. Year ends only for whole years: the last is the one before the file's own."""
    rows = []
    groups = {"baseload_in_operation": ["operating"], "baseload_shipping": ["operating", "commissioning"]}
    first = int(p["first_cargo"].dt.year.min())
    for name, stages in groups.items():
        g = p[p["stage"].isin(stages)]
        year = g["first_cargo"].dt.year
        for y in range(first, day.year):
            rows.append((name, f"{y}-01-01T00:00:00Z", round(float(g.loc[year <= y, "bcfd"].sum()), 2), "P1Y"))
            rows.append((name + "_added", f"{y}-01-01T00:00:00Z", round(float(g.loc[year == y, "bcfd"].sum()), 2), "P1Y"))
    names = {"operating": "baseload_operating_at_file_date", "commissioning": "baseload_commissioning_at_file_date",
             "under_construction": "baseload_under_construction_at_file_date", "approved": "approved_not_begun_at_file_date"}
    for stage, name in names.items():
        rows.append((name, day.strftime("%Y-%m-%dT00:00:00Z"), round(float(p.loc[p["stage"] == stage, "bcfd"].sum()), 2), "P1D"))
    return rows


def check(rows):
    year, stated = EIA_STATED
    got = {(v, t[:4]): x for v, t, x, _ in rows}.get(("baseload_in_operation", str(year)))
    if got is None or abs(got - stated) > 0.05:
        raise RuntimeError(f"the end of {year} is {got} Bcf a day; EIA states {stated} of baseload capacity")


def frame(rows, retrieved):
    return pd.DataFrame([{"entity": ENTITY, "variable": v, "ts_utc": t, "value": x, "unit": "bcf/d", "freq": f, "geo": "US", "market": "",
                          "node": "", "source": SOURCE, "source_url": METHOD_URL, "retrieved_at": retrieved, "vintage": ""}
                         for v, t, x, f in rows], columns=ip.SERIES_COLS).sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description="US LNG export capacity by year")
    ap.add_argument("--in-dir", help="the folder of the input table (default warehouse/output)")
    ap.add_argument("--out-dir", help="a trial run: everything under this folder, nothing in warehouse/output")
    a = ap.parse_args(argv)
    in_dir = a.in_dir or ip.OUT_DIR
    if a.out_dir:
        ip.set_out_dir(a.out_dir)
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"lng_capacity_{run_id}.log"))
    try:
        d = read_projects(os.path.join(in_dir, INPUT + ".csv"))
        p, day = prepare(d)
        rows = capacity_rows(p, day)
        check(rows)
        retrieved, url = d["retrieved_at"].max(), d["source_url"].iloc[0]
        header = [
            "Energy Research Warehouse (ERW): US LNG export capacity at each year's end, and what is under construction or approved (session 31016)",
            "Shape: series (docs/datastandard.md v0). entity lng_capacity:us; unit bcf/d. freq P1Y: ts_utc is 1 January of the year, the value is at "
            "the year's END (for *_added, in the year). freq P1D: the day of EIA's file. BASELOAD nameplate capacity, not peak and not the volume "
            "authorized for export, which are both larger.",
            "baseload_in_operation: trains EIA lists in commercial operation today, from the date of their first cargo. baseload_shipping: those and the "
            "trains EIA lists as commissioning, which have shipped cargoes; EIA gives a group of trains one date, so the group counts whole from its "
            "first cargo and the ends of 2024 and 2025 are upper figures. approved_not_begun: design capacity of projects without an investment decision.",
            f"Retrieved: {retrieved} (UTC), EIA's file of {day.date()}, {url}; built by warehouse/derived/lng_capacity.py, run {run_id}",
            f"Run log: warehouse/output/logs/lng_capacity_{run_id}.log",
            f"Source: {SOURCE} ERW derived table ({METHOD}), {METHOD_URL}",
            "Source: eia:us_liquefaction_capacity U.S. Energy Information Administration, U.S. Liquefaction Capacity (quarterly), "
            "https://www.eia.gov/naturalgas/data.php",
            f"Derived from: {INPUT}",
            "Planned in-service dates are not used. No row for the year of the file, which is not over.",
            "License: public (EIA: U.S. government publications are in the public domain).",
        ]
        ip.write_snapshot(frame(rows, retrieved), NAME, header, log, ip.SERIES_COLS)
        ip.update_sources([dict(source=SOURCE, publisher="Energy Research Warehouse (ERW), derived",
                                report=f"US LNG export capacity by year ({METHOD})", report_url=METHOD_URL,
                                document_list=METHOD, license="public", tables=[NAME])])
        status = [dict(table=NAME, market="", status="ok", detail=f"{len(rows)} rows")]
    except Exception:
        tb = ip.redact(traceback.format_exc())
        last = tb.strip().splitlines()[-1]
        log(f"FAILED, no output file written:\n{tb}")
        print(f"lng_capacity FAILED, no output file written: {last}", file=sys.stderr)
        status = [dict(table=NAME, market="", status="failed", detail=last[:300])]
    ip.write_status("lng_capacity", run_id, status)
    log.close()
    return 1 if status[0]["status"] == "failed" else 0


if __name__ == "__main__":
    sys.exit(main())
