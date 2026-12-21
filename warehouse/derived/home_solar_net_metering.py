#!/usr/bin/env python3
"""US homes with solar on net metering, and how many more each year (chain 975, session 31005).

Energy Research Warehouse (ERW), derived. Method: docs/methods/home_solar_net_metering.md. One `series` table, freq P1Y:

    home_solar_net_metering_annual

    systems        homes with solar panels on net metering at the end of the year, the sum of the utilities' reports
    systems_added  the change of `systems` from the end of the year before

for the United States (50 states and DC, as EIA's own total) and each state. The input is eia861_net_metering, each
utility's own report by state. The build stops unless its US count equals EIA's published total, Electric Power Annual
table 4.10, in every year of it, to the customer. The capacity is not summed: utilities report it in DC or AC and EIA
converts it, so a sum over the file stands 2 to 4 percent above EIA's own (checked 21 December 2026).

    python warehouse/derived/home_solar_net_metering.py [--in-dir DIR] [--out-dir DIR]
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

NAME = "home_solar_net_metering_annual"
INPUT = "eia861_net_metering"
SOURCE = "erw:home_solar_net_metering_annual"
METHOD = "docs/methods/home_solar_net_metering.md"
METHOD_URL = "https://github.com/SamuelEnrique/erw/blob/main/docs/methods/home_solar_net_metering.md"
# EIA renamed the column in 2021: the same count before and after (the published table runs across it)
VARIABLES = ("photovoltaic_customers_residential", "photovoltaic_installations_residential")
TERRITORIES = {"US-PR", "US-GU", "US-VI", "US-AS", "US-MP"}
EIA_TABLE = "https://www.eia.gov/electricity/annual/html/epa_04_10.html"
# Electric Power Annual, table 4.10, Photovoltaic, Customers, Residential, read 21 December 2026
PUBLISHED = {2015: 958850, 2016: 1321277, 2017: 1626283, 2018: 1911892, 2019: 2283702, 2020: 2661029, 2021: 3157429,
             2022: 3788427, 2023: 4549601, 2024: 5077543, 2025: 5513622}
MIN_STATE = 1000         # a state is written when it ends the last year with at least this many homes


def header_rows(path):
    with open(path, encoding="utf-8") as f:
        n = 0
        for line in f:
            if not line.startswith("#"):
                return n
            n += 1
    return n


def count(d):
    """{geo: {year: homes}} with "US" the 50 states and DC. Raises when a year reports both names, or a key twice."""
    d = d[d["variable"].isin(VARIABLES)].copy()
    d["year"] = d["ts_utc"].str[:4].astype(int)
    if d.duplicated(["entity", "year"]).any():
        raise RuntimeError("a utility reports one year twice")
    if (d.groupby("year")["variable"].nunique() > 1).any():
        raise RuntimeError("one year holds both of EIA's names of the count")
    d["value"] = pd.to_numeric(d["value"], errors="raise")
    states = d.groupby(["geo", "year"])["value"].sum().unstack("year")
    out = {g: {int(y): int(v) for y, v in r.dropna().items()} for g, r in states.iterrows()}
    out["US"] = {int(y): int(v) for y, v in states[~states.index.isin(TERRITORIES)].sum().items()}
    return out


def check(us, published=None):
    """The US count against EIA's published total: every year of it, to the customer."""
    for y, n in (published or PUBLISHED).items():
        if us.get(y) != n:
            raise RuntimeError(f"{y}: the utilities' reports add to {us.get(y)}, EIA's table 4.10 gives {n}")


def rows(counts):
    last = max(counts["US"])
    out = []
    for geo, by in counts.items():
        if geo != "US" and by.get(last, 0) < MIN_STATE:
            continue
        for y in sorted(by):
            out.append((f"home_solar:{geo}", geo, y, "systems", by[y]))
            if y - 1 in by:
                out.append((f"home_solar:{geo}", geo, y, "systems_added", by[y] - by[y - 1]))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="US homes with solar on net metering, by year")
    ap.add_argument("--in-dir", help="the folder of the input table (default warehouse/output)")
    ap.add_argument("--out-dir", help="a trial run: everything under this folder, nothing in warehouse/output")
    a = ap.parse_args(argv)
    in_dir = a.in_dir or ip.OUT_DIR
    if a.out_dir:
        ip.set_out_dir(a.out_dir)
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"home_solar_net_metering_{run_id}.log"))
    try:
        path = os.path.join(in_dir, INPUT + ".csv")
        d = pd.read_csv(path, skiprows=header_rows(path), dtype=str, keep_default_na=False)
        counts = count(d)
        check(counts["US"])
        log(f"the US count equals EIA's table 4.10 in all {len(PUBLISHED)} years")
        retrieved = max(d["retrieved_at"])
        s = pd.DataFrame([{"entity": e, "variable": v, "ts_utc": f"{y}-01-01T00:00:00Z", "value": x, "unit": "count", "freq": "P1Y",
                           "geo": g, "market": "", "node": "", "source": SOURCE, "source_url": METHOD_URL, "retrieved_at": retrieved,
                           "vintage": ""} for e, g, y, v, x in rows(counts)], columns=ip.SERIES_COLS)
        s = s.sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True)
        header = [
            "Energy Research Warehouse (ERW): US homes with solar on net metering, and the change each year (session 31005)",
            "Shape: series (docs/datastandard.md v0). freq P1Y: ts_utc is 1 January of the year; a value is of the end of that year. "
            "entity home_solar:<US or state>. systems: homes with solar panels on net metering. systems_added: the change from the "
            "end of the year before, net of systems taken off and of utilities that report in one year and not the other.",
            f"Retrieved: {retrieved} (UTC), the input's newest page; built by warehouse/derived/home_solar_net_metering.py, run {run_id}",
            f"Run log: warehouse/output/logs/home_solar_net_metering_{run_id}.log",
            f"Source: {SOURCE} ERW derived table ({METHOD}), {METHOD_URL}",
            f"Source: eia:eia861:net_metering U.S. Energy Information Administration, Form EIA-861, checked against {EIA_TABLE}",
            f"Derived from: {INPUT}",
            f"Coverage: the 50 states and DC in the US total, as EIA's; a state with fewer than {MIN_STATE} homes in the last year is not written.",
            'License: public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861").',
        ]
        ip.write_snapshot(s, NAME, header, log, ip.SERIES_COLS)
        ip.update_sources([dict(source=SOURCE, publisher="Energy Research Warehouse (ERW), derived",
                                report=f"US homes with solar on net metering ({METHOD})", report_url=METHOD_URL,
                                document_list=METHOD, license="public", tables=[NAME])])
        status = [dict(table=NAME, market="", status="ok", detail=f"{len(s)} rows")]
    except Exception:
        tb = ip.redact(traceback.format_exc())
        last = tb.strip().splitlines()[-1]
        log(f"FAILED, no output file written:\n{tb}")
        print(f"home_solar_net_metering FAILED, no output file written: {last}", file=sys.stderr)
        status = [dict(table=NAME, market="", status="failed", detail=last[:300])]
    ip.write_status("home_solar_net_metering", run_id, status)
    log.close()
    return 1 if status[0]["status"] == "failed" else 0


if __name__ == "__main__":
    sys.exit(main())
