#!/usr/bin/env python3
"""How much of CAISO's curtailed solar output local congestion explains, by month (chain 975, session 31021).

Energy Research Warehouse (ERW), derived. Method: docs/methods/caiso_curtailment_causes_monthly.md. One `series` table:

    caiso_curtailment_causes_monthly

Input: iso_curtailment_monthly, which holds the two causes CAISO gives for each megawatt-hour of solar output it curtails: local
(lines too full to carry it) and system (more power than the whole area needs).

    solar_local_share_pct        the local part of the month's curtailed solar output, percent
    solar_local_share_ytd_pct    the same over the year's months to that one, percent

A month held with no cause (January to March 2022) has no row. The build stops when the two causes of any other month do not add
up to its whole curtailed solar output, within half a percent. The
running share is written only while every month of its year up to that one is held.

    python warehouse/derived/caiso_curtailment_causes.py [--in-dir DIR] [--out-dir DIR]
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

NAME = "caiso_curtailment_causes_monthly"
INPUT = "iso_curtailment_monthly"
SOURCE = "erw:caiso_curtailment_causes_monthly"
METHOD = "docs/methods/caiso_curtailment_causes_monthly.md"
METHOD_URL = "https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_curtailment_causes_monthly.md"
ENTITY = "caiso:ISO"
LOCAL, SYSTEM, WHOLE = "curtailed_solar_local_mwh", "curtailed_solar_system_mwh", "curtailed_solar_mwh"


def read_curtailment(path):
    with open(path, encoding="utf-8") as f:
        n = next(i for i, line in enumerate(f) if not line.startswith("#"))
    d = pd.read_csv(path, skiprows=n, dtype=str, keep_default_na=False)
    d = d[(d["entity"] == ENTITY) & d["variable"].isin([LOCAL, SYSTEM, WHOLE])]
    if set(d["unit"]) != {"MWh"} or set(d["variable"]) != {LOCAL, SYSTEM, WHOLE}:
        raise RuntimeError(f"the input holds units {sorted(set(d['unit']))} and variables {sorted(set(d['variable']))}")
    return d


def shares(d):
    """[(variable, ts_utc, value)] of every month that holds both causes."""
    if d.duplicated(["variable", "ts_utc"]).any():
        raise RuntimeError("a month has two values")
    p = d.assign(value=d["value"].astype(float)).pivot(index="ts_utc", columns="variable", values="value").sort_index()
    p = p.dropna(subset=[LOCAL, SYSTEM])
    rows, year, months, local, whole = [], "", 0, 0.0, 0.0
    for t, r in p.iterrows():
        parts = r[LOCAL] + r[SYSTEM]
        if parts == 0 and r[WHOLE] > 0:      # January to March 2022: curtailed output held with no cause
            continue
        if parts <= 0 or abs(parts - r[WHOLE]) > 0.005 * r[WHOLE]:
            raise RuntimeError(f"{t[:7]}: the causes add up to {parts:.0f} MWh of {r[WHOLE]:.0f}")
        rows.append(("solar_local_share_pct", t, round(100 * r[LOCAL] / parts, 2)))
        if t[:4] != year:
            year, months, local, whole = t[:4], 0, 0.0, 0.0
        months, local, whole = months + 1, local + r[LOCAL], whole + parts
        if months == int(t[5:7]):
            rows.append(("solar_local_share_ytd_pct", t, round(100 * local / whole, 2)))
    if not rows:
        raise RuntimeError("no month holds both causes")
    return rows


def frame(rows, retrieved):
    return pd.DataFrame([{"entity": ENTITY, "variable": v, "ts_utc": t, "value": x, "unit": "pct", "freq": "P1M", "geo": "US-CA", "market": "CAISO",
                          "node": "", "source": SOURCE, "source_url": METHOD_URL, "retrieved_at": retrieved, "vintage": ""}
                         for v, t, x in rows], columns=ip.SERIES_COLS).sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description="the causes of CAISO solar curtailment by month")
    ap.add_argument("--in-dir", help="the folder of the input table (default warehouse/output)")
    ap.add_argument("--out-dir", help="a trial run: everything under this folder, nothing in warehouse/output")
    a = ap.parse_args(argv)
    in_dir = a.in_dir or ip.OUT_DIR
    if a.out_dir:
        ip.set_out_dir(a.out_dir)
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"caiso_curtailment_causes_{run_id}.log"))
    try:
        d = read_curtailment(os.path.join(in_dir, INPUT + ".csv"))
        rows = shares(d)
        retrieved = d["retrieved_at"].max()
        header = [
            "Energy Research Warehouse (ERW): the part of CAISO's curtailed solar output put down to local congestion, by month (session 31021)",
            "Shape: series (docs/datastandard.md v0). entity caiso:ISO; unit pct; ts_utc is the month's first day. solar_local_share_pct: local over local "
            "and system, the two causes CAISO gives. solar_local_share_ytd_pct: the same over the year's months up to that one.",
            f"Retrieved: {retrieved} (UTC), {d['source_url'].iloc[0].split('?')[0]}; built by warehouse/derived/caiso_curtailment_causes.py, run {run_id}",
            f"Run log: warehouse/output/logs/caiso_curtailment_causes_{run_id}.log",
            f"Source: {SOURCE} ERW derived table ({METHOD}), {METHOD_URL}",
            "Source: caiso:renewable_curtailment California ISO, daily renewable reports, https://www.caiso.com/library/daily-renewable-reports",
            f"Derived from: {INPUT}",
            "License: public, as iso_curtailment_monthly (CAISO's public figures, with attribution).",
        ]
        ip.write_snapshot(frame(rows, retrieved), NAME, header, log, ip.SERIES_COLS)
        ip.update_sources([dict(source=SOURCE, publisher="Energy Research Warehouse (ERW), derived",
                                report=f"The causes of CAISO solar curtailment by month ({METHOD})", report_url=METHOD_URL,
                                document_list=METHOD, license="public", tables=[NAME])])
        status = [dict(table=NAME, market="", status="ok", detail=f"{len(rows)} rows")]
    except Exception:
        tb = ip.redact(traceback.format_exc())
        last = tb.strip().splitlines()[-1]
        log(f"FAILED, no output file written:\n{tb}")
        print(f"caiso_curtailment_causes FAILED, no output file written: {last}", file=sys.stderr)
        status = [dict(table=NAME, market="", status="failed", detail=last[:300])]
    ip.write_status("caiso_curtailment_causes", run_id, status)
    log.close()
    return 1 if status[0]["status"] == "failed" else 0


if __name__ == "__main__":
    sys.exit(main())
