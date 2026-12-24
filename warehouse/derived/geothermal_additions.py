#!/usr/bin/env python3
"""Geothermal generating units started in the United States, by year (chain 975, session 31022).

Energy Research Warehouse (ERW), derived. Method: docs/methods/geothermal_additions_annual.md. One `series` table:

    geothermal_additions_annual

Input: EIA's monthly list of generators (Form EIA-860M) as the warehouse holds it: eia860m_operating_generators, the units in operation, and
eia860m_retired_generators_all, every unit retired since, each with the year it started.

    added_mw         nameplate capacity of the units that started in the year, units since retired included
    units            how many units that is

A year with no unit is written as 0: the two lists together hold every utility-scale unit (1 MW or more at a plant). The year under way at the
list's own month is not written. The build stops when a unit stands on both lists, has no year, or when the lists hold no geothermal unit.

    python warehouse/derived/geothermal_additions.py [--in-dir DIR] [--out-dir DIR]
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

NAME = "geothermal_additions_annual"
OPERATING, RETIRED = "eia860m_operating_generators", "eia860m_retired_generators_all"
SOURCE = "erw:geothermal_additions_annual"
METHOD = "docs/methods/geothermal_additions_annual.md"
METHOD_URL = "https://github.com/SamuelEnrique/erw/blob/main/docs/methods/geothermal_additions_annual.md"
ENTITY = "geothermal_additions:US"
FIRST_YEAR = 2001


def read_list(path):
    with open(path, encoding="utf-8") as f:
        n = next(i for i, line in enumerate(f) if not line.startswith("#"))
    d = pd.read_csv(path, skiprows=n, dtype=str, keep_default_na=False)
    return d[d["technology_group"] == "geothermal"]


def years(operating, retired):
    """[(variable, ts_utc, value, unit)] of every finished year from FIRST_YEAR."""
    both = pd.concat([operating, retired], ignore_index=True)
    if operating.empty:
        raise RuntimeError("the list of operating generators holds no geothermal unit")
    if both.duplicated("entity_id").any():
        raise RuntimeError(f"on both lists, or twice on one: {sorted(both[both.duplicated('entity_id')]['entity_id'])[:5]}")
    if (both["operating_year"].str.strip() == "").any():
        raise RuntimeError("a unit has no year of its start")
    mw = both["nameplate_mw"].astype(float)
    year = both["operating_year"].astype(float).astype(int)
    under_way = int(str(operating["vintage"].max())[:4])
    rows = []
    for y in range(FIRST_YEAR, under_way):
        t = f"{y}-01-01T00:00:00Z"
        rows += [("added_mw", t, round(float(mw[year == y].sum()), 1), "MW"), ("units", t, int((year == y).sum()), "count")]
    return rows


def frame(rows, retrieved, vintage):
    return pd.DataFrame([{"entity": ENTITY, "variable": v, "ts_utc": t, "value": x, "unit": u, "freq": "P1Y", "geo": "US", "market": "", "node": "",
                          "source": SOURCE, "source_url": METHOD_URL, "retrieved_at": retrieved, "vintage": vintage}
                         for v, t, x, u in rows], columns=ip.SERIES_COLS).sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Geothermal units started, by year")
    ap.add_argument("--in-dir", help="the folder of the input table (default warehouse/output)")
    ap.add_argument("--out-dir", help="a trial run: everything under this folder, nothing in warehouse/output")
    a = ap.parse_args(argv)
    in_dir = a.in_dir or ip.OUT_DIR
    if a.out_dir:
        ip.set_out_dir(a.out_dir)
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"geothermal_additions_{run_id}.log"))
    try:
        operating, retired = (read_list(os.path.join(in_dir, n + ".csv")) for n in (OPERATING, RETIRED))
        rows = years(operating, retired)
        retrieved, vintage = operating["retrieved_at"].max(), str(operating["vintage"].max())
        header = [
            "Energy Research Warehouse (ERW): geothermal generating units started in the United States, by year (session 31022)",
            "Shape: series (docs/datastandard.md v0). entity geothermal_additions:US; ts_utc is the year's first day. added_mw: nameplate MW of the units "
            "whose first year of operation is that year, on EIA's lists of operating and of retired generators together; units: how many.",
            f"Retrieved: {retrieved} (UTC), {operating['source_url'].iloc[0]}; built by warehouse/derived/geothermal_additions.py, run {run_id}",
            f"Run log: warehouse/output/logs/geothermal_additions_{run_id}.log",
            f"Source: {SOURCE} ERW derived table ({METHOD}), {METHOD_URL}",
            "Source: eia:860m U.S. Energy Information Administration, Preliminary Monthly Electric Generator Inventory (Form EIA-860M), "
            f"list of {vintage}; retired units from the list of {retired['vintage'].max()}, https://www.eia.gov/electricity/data/eia860m/",
            f"Derived from: {OPERATING}; {RETIRED}",
            "A year with no unit is 0. The year under way is not written.",
            "License: public (EIA: U.S. government publications are in the public domain).",
        ]
        ip.write_snapshot(frame(rows, retrieved, vintage), NAME, header, log, ip.SERIES_COLS)
        ip.update_sources([dict(source=SOURCE, publisher="Energy Research Warehouse (ERW), derived",
                                report=f"Geothermal units started, by year ({METHOD})", report_url=METHOD_URL,
                                document_list=METHOD, license="public", tables=[NAME])])
        status = [dict(table=NAME, market="", status="ok", detail=f"{len(rows)} rows")]
    except Exception:
        tb = ip.redact(traceback.format_exc())
        last = tb.strip().splitlines()[-1]
        log(f"FAILED, no output file written:\n{tb}")
        print(f"geothermal_additions FAILED, no output file written: {last}", file=sys.stderr)
        status = [dict(table=NAME, market="", status="failed", detail=last[:300])]
    ip.write_status("geothermal_additions", run_id, status)
    log.close()
    return 1 if status[0]["status"] == "failed" else 0


if __name__ == "__main__":
    sys.exit(main())
