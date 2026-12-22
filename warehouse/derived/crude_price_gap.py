#!/usr/bin/env python3
"""What Brent crude costs above US crude, by month (chain 975, session 31020).

Energy Research Warehouse (ERW), derived. Method: docs/methods/crude_price_gap_monthly.md. One `series` table:

    crude_price_gap_monthly

Input: eia_fuel_spot_prices, EIA's daily spot prices as the warehouse holds them: Europe Brent, FOB, and WTI at Cushing, Oklahoma.
Only days on which EIA gives both prices are read, so that neither month is a mean over days the other lacks.

    brent_over_wti   the mean of the days' differences, Brent less WTI
    brent, wti       the mean of each price on the same days
    days             how many days the month's means rest on

The month under way at the time of retrieval is not written. The build stops when a finished month of the last ten years has
fewer than 15 days with both prices.

    python warehouse/derived/crude_price_gap.py [--in-dir DIR] [--out-dir DIR]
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

NAME = "crude_price_gap_monthly"
INPUT = "eia_fuel_spot_prices"
SOURCE = "erw:crude_price_gap_monthly"
METHOD = "docs/methods/crude_price_gap_monthly.md"
METHOD_URL = "https://github.com/SamuelEnrique/erw/blob/main/docs/methods/crude_price_gap_monthly.md"
ENTITY = "crude_price_gap:brent_wti"
BRENT, WTI = "eia:brent", "eia:wti_cushing"
LEAST_DAYS = 15


def read_prices(path):
    with open(path, encoding="utf-8") as f:
        n = next(i for i, line in enumerate(f) if not line.startswith("#"))
    d = pd.read_csv(path, skiprows=n, dtype=str, keep_default_na=False)
    d = d[(d["variable"] == "spot_price") & d["entity"].isin([BRENT, WTI])]
    if set(d["unit"]) != {"USD/bbl"} or set(d["entity"]) != {BRENT, WTI}:
        raise RuntimeError(f"the input holds units {sorted(set(d['unit']))} and prices {sorted(set(d['entity']))}")
    return d


def months(d):
    """[(variable, ts_utc, value, unit)] of every finished month."""
    if d.duplicated(["entity", "ts_utc"]).any():
        raise RuntimeError("a day has two prices")
    both = d.assign(value=d["value"].astype(float)).pivot(index="ts_utc", columns="entity", values="value").dropna()
    under_way = str(d["retrieved_at"].max())[:7]
    rows = []
    for month, g in both.groupby(both.index.str[:7]):
        if month >= under_way:
            continue
        if len(g) < LEAST_DAYS and int(month[:4]) > int(under_way[:4]) - 10:
            raise RuntimeError(f"{month} has {len(g)} days with both prices")
        t = f"{month}-01T00:00:00Z"
        rows += [("brent_over_wti", t, round(float((g[BRENT] - g[WTI]).mean()), 2), "USD/bbl"), ("brent", t, round(float(g[BRENT].mean()), 2), "USD/bbl"),
                 ("wti", t, round(float(g[WTI].mean()), 2), "USD/bbl"), ("days", t, len(g), "count")]
    if not rows:
        raise RuntimeError("no finished month")
    return rows


def frame(rows, retrieved):
    return pd.DataFrame([{"entity": ENTITY, "variable": v, "ts_utc": t, "value": x, "unit": u, "freq": "P1M", "geo": "", "market": "", "node": "",
                          "source": SOURCE, "source_url": METHOD_URL, "retrieved_at": retrieved, "vintage": ""}
                         for v, t, x, u in rows], columns=ip.SERIES_COLS).sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Brent over WTI by month")
    ap.add_argument("--in-dir", help="the folder of the input table (default warehouse/output)")
    ap.add_argument("--out-dir", help="a trial run: everything under this folder, nothing in warehouse/output")
    a = ap.parse_args(argv)
    in_dir = a.in_dir or ip.OUT_DIR
    if a.out_dir:
        ip.set_out_dir(a.out_dir)
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"crude_price_gap_{run_id}.log"))
    try:
        d = read_prices(os.path.join(in_dir, INPUT + ".csv"))
        rows = months(d)
        retrieved = d["retrieved_at"].max()
        header = [
            "Energy Research Warehouse (ERW): what Brent crude costs above US crude (WTI at Cushing, Oklahoma), by month (session 31020)",
            "Shape: series (docs/datastandard.md v0). entity crude_price_gap:brent_wti; ts_utc is the month's first day. brent_over_wti: the mean of the "
            "days' differences between EIA's two daily spot prices, on days with both; brent and wti: the means of each on the same days; days: how many.",
            f"Retrieved: {retrieved} (UTC), {d['source_url'].iloc[0].split('?')[0]}; built by warehouse/derived/crude_price_gap.py, run {run_id}",
            f"Run log: warehouse/output/logs/crude_price_gap_{run_id}.log",
            f"Source: {SOURCE} ERW derived table ({METHOD}), {METHOD_URL}",
            "Source: eia:petroleum/pri/spt U.S. Energy Information Administration, Spot Prices for Crude Oil and Petroleum Products, "
            "https://www.eia.gov/dnav/pet/pet_pri_spt_s1_d.htm",
            f"Derived from: {INPUT}",
            "The month under way at the time of retrieval is not written.",
            "License: public (EIA: U.S. government publications are in the public domain).",
        ]
        ip.write_snapshot(frame(rows, retrieved), NAME, header, log, ip.SERIES_COLS)
        ip.update_sources([dict(source=SOURCE, publisher="Energy Research Warehouse (ERW), derived",
                                report=f"Brent over WTI by month ({METHOD})", report_url=METHOD_URL,
                                document_list=METHOD, license="public", tables=[NAME])])
        status = [dict(table=NAME, market="", status="ok", detail=f"{len(rows)} rows")]
    except Exception:
        tb = ip.redact(traceback.format_exc())
        last = tb.strip().splitlines()[-1]
        log(f"FAILED, no output file written:\n{tb}")
        print(f"crude_price_gap FAILED, no output file written: {last}", file=sys.stderr)
        status = [dict(table=NAME, market="", status="failed", detail=last[:300])]
    ip.write_status("crude_price_gap", run_id, status)
    log.close()
    return 1 if status[0]["status"] == "failed" else 0


if __name__ == "__main__":
    sys.exit(main())
