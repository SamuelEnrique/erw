#!/usr/bin/env python3
"""California's net interchange in the solar hours, by month, from EIA-930 (chain 975, session 31003).

Energy Research Warehouse (ERW), derived. Method: docs/methods/caiso_midday_exports.md. One `series` table, freq P1M:

    caiso_midday_exports_monthly

Balancing authority CISO only. EIA's sign: positive when power leaves the balancing authority. An hour's net interchange
is EIA's total interchange; where EIA prints none, the sum of the interchange CISO itself reported with each of its
neighbours, only if every neighbour is there (the two are equal wherever both exist). Months are Pacific calendar months
and the solar hours are the hours ending 10 to 16 on the Pacific clock (09:00 to 16:00), seven a day. A month with
under 95 percent of its hours is not written, nor is the month in progress.

    python warehouse/derived/caiso_midday_exports.py [--in-dir DIR] [--out-dir DIR]

The inputs are read as a stream and only CISO's rows are kept (the files are 0.3 to 1.2 GB).
"""

import argparse
import datetime as dt
import glob
import os
import sys
import traceback

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "connectors"))
import iso_prices as ip  # noqa: E402

NAME = "caiso_midday_exports_monthly"
TOTAL = "eia930_ba_supply_hourly"
TIES = "eia930_ba_interchange_hourly_"
ENTITY, GEO, TZ = "eia930:CISO", "US-CA", "America/Los_Angeles"
SOURCE = "erw:caiso_midday_exports_monthly"
METHOD = "docs/methods/caiso_midday_exports.md"
METHOD_URL = "https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_midday_exports.md"
FIRST_HE, LAST_HE = 10, 16  # hours ending, Pacific clock
MIN_HELD = 0.95


def stream(path, keep, cols):
    """The rows of one large table for which keep = (column, value) holds, read block by block."""
    import pyarrow as pa
    import pyarrow.compute as pc
    import pyarrow.csv as pcsv
    with open(path, encoding="utf-8") as f:
        n = 0
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    reader = pcsv.open_csv(path, read_options=pcsv.ReadOptions(skip_rows=n, block_size=1 << 24),
                           convert_options=pcsv.ConvertOptions(include_columns=cols, column_types={c: pa.string() for c in cols}))
    parts = [t for t in (pa.Table.from_batches([b]).filter(pc.equal(b.column(keep[0]), keep[1])) for b in reader) if t.num_rows]
    if not parts:
        raise RuntimeError(f"{os.path.basename(path)} holds no row with {keep[0]} {keep[1]}")
    return pa.concat_tables(parts).to_pandas()


def net_interchange(total, ties):
    """One row an hour: mw, from_ties. total: ts_utc, value. ties: entity, ts_utc, value (CISO's own reports)."""
    t = total.set_index("ts_utc")["value"].astype(float)
    if t.index.duplicated().any() or ties.duplicated(["entity", "ts_utc"]).any():
        raise RuntimeError("an hour is given twice")
    every = ties["entity"].nunique()
    g = ties.assign(value=ties["value"].astype(float)).groupby("ts_utc")["value"].agg(["sum", "count"])
    whole = g.loc[g["count"] == every, "sum"]
    both = pd.concat([t.rename("t"), whole.rename("s")], axis=1).dropna()
    agree = ((both["t"] - both["s"]).abs() <= 5).mean() if len(both) else 0.0
    if agree < 0.95:
        raise RuntimeError(f"EIA's total equals the sum of CISO's ties within 5 MW in only {agree:.1%} of the hours: the ties cannot stand in")
    add = whole[~whole.index.isin(t.index)]
    out = pd.concat([pd.DataFrame({"mw": t, "from_ties": False}), pd.DataFrame({"mw": add, "from_ties": True})]).sort_index()
    out.index = pd.to_datetime(out.index, utc=True)
    return out, agree


def month_hours(month):
    """Every hour of a Pacific calendar month, as UTC starts: clock changes make a month an hour short or long."""
    a = pd.Timestamp(month + "-01", tz=TZ)
    b = a + pd.offsets.MonthBegin(1)
    return pd.date_range(a.tz_convert("UTC"), b.tz_convert("UTC"), freq="h", inclusive="left")


def midday(index):
    he = index.tz_convert(TZ).hour + 1
    return (he >= FIRST_HE) & (he <= LAST_HE)


def monthly(hours):
    """(rows, months left out). hours: net_interchange()'s frame."""
    rows, out = [], []
    last = hours.index.max()
    for month in sorted(set(hours.index.tz_convert(TZ).strftime("%Y-%m"))):
        want = month_hours(month)
        if want[-1] > last:
            out.append((month, "in progress"))
            continue
        h = hours.reindex(want)
        mid = h[midday(want)]
        held, held_mid = h["mw"].notna().mean(), mid["mw"].notna().mean()
        if min(held, held_mid) < MIN_HELD:
            out.append((month, f"{held:.1%} of all hours, {held_mid:.1%} of the solar hours"))
            continue
        for tag, x in (("midday", mid), ("all", h)):
            v = x["mw"].dropna()
            up = v[v > 0]
            rows += [(month, f"{tag}_net_interchange_mw", round(v.mean(), 2), "MW"),
                     (month, f"{tag}_net_interchange_mwh", float(v.sum()), "MWh"),
                     (month, f"{tag}_exporting_hours", len(up), "count"),
                     (month, f"{tag}_exports_mwh", float(up.sum()), "MWh"),
                     (month, f"{tag}_hours_held", len(v), "count"),
                     (month, f"{tag}_hours_in_month", len(x), "count"),
                     (month, f"{tag}_hours_from_ties", int(x["from_ties"].eq(True).sum()), "count")]
    return rows, out


def main(argv=None):
    ap = argparse.ArgumentParser(description="California's net interchange in the solar hours, by month")
    ap.add_argument("--in-dir", help="the folder of the EIA-930 tables (default warehouse/output)")
    ap.add_argument("--out-dir", help="a trial run: everything under this folder, nothing in warehouse/output")
    a = ap.parse_args(argv)
    in_dir = a.in_dir or ip.OUT_DIR
    if a.out_dir:
        ip.set_out_dir(a.out_dir)
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"caiso_midday_exports_{run_id}.log"))
    try:
        t = stream(os.path.join(in_dir, TOTAL + ".csv"), ("entity", ENTITY), ["entity", "variable", "ts_utc", "value"])
        t = t[t["variable"] == "total_interchange_mw"]
        files = sorted(glob.glob(os.path.join(in_dir, TIES + "[0-9][0-9][0-9][0-9].csv")))
        if not files:
            raise RuntimeError(f"no {TIES}<year> table in {in_dir}")
        ties = pd.concat([stream(p, ("ba", "ciso"), ["entity", "ba", "ts_utc", "value"]) for p in files], ignore_index=True)
        hours, agree = net_interchange(t, ties)
        rows, out = monthly(hours)
        for m, why in out:
            log(f"  {m} not written: {why}")
        now = ip.utc_iso(pd.Timestamp.now(tz="UTC"))
        s = pd.DataFrame([{"entity": ENTITY, "variable": v, "ts_utc": f"{m}-01T00:00:00Z", "value": x, "unit": u, "freq": "P1M", "geo": GEO,
                           "market": "", "node": "", "source": SOURCE, "source_url": METHOD_URL, "retrieved_at": now, "vintage": ""}
                          for m, v, x, u in rows], columns=ip.SERIES_COLS).sort_values(["variable", "ts_utc"]).reset_index(drop=True)
        names = [os.path.basename(p)[:-4] for p in files]
        stood = int(hours["from_ties"].sum())
        log(f"{len(hours):,} hours; {stood:,} from CISO's ties; total equals the ties within 5 MW in {agree:.2%} of common hours")
        header = [
            "Energy Research Warehouse (ERW): California ISO net interchange in the solar hours and over all hours, by month, EIA-930 (session 31003)",
            "Shape: series (docs/datastandard.md v0). freq P1M: ts_utc is the first of the month, 00:00:00Z; the month is the Pacific calendar "
            "month. Balancing authority CISO. Positive: power leaves California's grid (net export); negative: net import (EIA's sign). midday_*: "
            f"hours ending {FIRST_HE} to {LAST_HE}, Pacific clock; all_*: every hour. *_net_interchange_mw is the mean, _mwh the sum; "
            "*_exports_mwh sums only the hours of net export, *_exporting_hours counts them.",
            f"Retrieved: {run_id} (UTC) by warehouse/derived/caiso_midday_exports.py, from the tables below as they stood",
            f"Run log: warehouse/output/logs/caiso_midday_exports_{run_id}.log",
            f"Source: {SOURCE} ERW derived table ({METHOD}), {METHOD_URL}",
            "Derived from: " + "; ".join([TOTAL] + names),
            "  input sources: eia:gridmonitor/sixMonthFiles EIA-930 six-month files (Hourly Electric Grid Monitor), https://www.eia.gov/electricity/gridmonitor/about",
            f"An hour is EIA's total interchange of CISO; for {stood:,} hours EIA prints no total and the sum of the interchange CISO reported with all "
            f"{ties['entity'].nunique()} neighbours is used (*_hours_from_ties counts them; the two agree within 5 MW in {agree:.1%} of the hours that have both).",
            f"A month under {MIN_HELD:.0%} of its hours, or in progress, is not written: " + ("; ".join(f"{m} ({w})" for m, w in out) or "none") + ".",
            "License: public (U.S. Energy Information Administration).",
        ]
        ip.write_snapshot(s, NAME, header, log, ip.SERIES_COLS)
        ip.update_sources([dict(source=SOURCE, publisher="Energy Research Warehouse (ERW), derived",
                                report=f"California's net interchange in the solar hours, by month ({METHOD})", report_url=METHOD_URL,
                                document_list=METHOD, license="public", tables=[NAME])])
        status = [dict(table=NAME, market="", status="ok", detail=f"{len(s)} rows")]
    except Exception:
        tb = ip.redact(traceback.format_exc())
        last = tb.strip().splitlines()[-1]
        log(f"FAILED, no output file written:\n{tb}")
        print(f"caiso_midday_exports FAILED, no output file written: {last}", file=sys.stderr)
        status = [dict(table=NAME, market="", status="failed", detail=last[:300])]
    ip.write_status("caiso_midday_exports", run_id, status)
    log.close()
    return 1 if status[0]["status"] == "failed" else 0


if __name__ == "__main__":
    sys.exit(main())
