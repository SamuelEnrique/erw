#!/usr/bin/env python3
"""EIA's estimate of the capacity of small-scale solar in the U.S. by sector, a month, and the residential capacity added
in the month (session 31018).

Energy Research Warehouse (ERW) connector. One series table, warehouse/output/eia_small_scale_solar_monthly.csv, from one
file of the U.S. Energy Information Administration (EIA):

    electricity/monthly/xls/table_6_01_b.xlsx    Electric Power Monthly, Table 6.1.B: estimated net summer solar photovoltaic
                                                 capacity from small scale facilities by sector, megawatts; the months of the
                                                 current year and of the two before it

    entity    small_scale_solar:US; ts_utc the month's first day, a value of the end of that month; freq P1M; unit MW
    variable  residential_capacity, commercial_capacity, industrial_capacity, total_capacity
              residential_capacity_added    the change of residential_capacity from the month before

It is an estimate for every utility, of systems under 1 MW on net metering or not. eia_net_metering_monthly holds the net
metering part of it, and the count of homes in EIA's sample.

The estimate of a month rests on a yearly census of utilities (Form EIA-861) and a monthly sample of them (EIA-861M), and both
change with the year (EIA's technical notes); the newest year is preliminary and the years before it final. So no January has a
residential_capacity_added: its step from December mixes a new base with new systems. Nothing is filled.

The run stops on a title, a heading, a month or a mark not as read, when the sectors do not add to EIA's total, or when a
year's December is not the annual figure of the same table. A month an earlier edition held and this one no longer lists is
kept. EIA's Table 6.2.B gives states for two months only and by no sector, so this table is of the U.S.

    python warehouse/connectors/eia_small_scale_solar_monthly.py [--offline] [--out-dir DIR]

Ceiling: one request. EIA's robots file allows the address. License: public (EIA, record 1 of license_reads.csv).
"""

import argparse
import datetime as dt
import io
import os
import re
import sys
import traceback

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_prices as ip  # noqa: E402

NAME = "eia_small_scale_solar_monthly"
CONNECTOR = "eia_small_scale_solar_monthly"
HOST = "www.eia.gov"
URL = f"https://{HOST}/electricity/monthly/xls/table_6_01_b.xlsx"
PAGE = f"https://{HOST}/electricity/monthly/"
SOURCE = "eia:electric_power_monthly:table_6_1_b"
ENTITY = "small_scale_solar:US"
UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-connector/0.1; +https://github.com/SamuelEnrique/erw)"}
TITLE = "Table 6.1.B. Estimated Net Summer Solar Photovoltaic Capacity From Small Scale Facilities by Sector (Megawatts)"
SECTORS = ["Residential", "Commercial", "Industrial", "Total"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def text(v):
    if v is None or (isinstance(v, float) and pd.isna(v)):
        return ""
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return re.sub(r"\s+", " ", str(v)).strip()


def figures(frame, r):
    """The four figures of a row, the sectors checked against EIA's total to its last digit."""
    out = {}
    for c, sector in enumerate(SECTORS, 1):
        n = pd.to_numeric(text(frame.iloc[r, c]).replace(",", ""), errors="coerce")
        if pd.isna(n) or n <= 0:
            raise RuntimeError(f"{text(frame.iloc[r, 0])}, {sector}: a value not as read: {text(frame.iloc[r, c])!r}")
        out[sector] = float(n)
    if abs(sum(out[s] for s in SECTORS[:3]) - out["Total"]) > 0.21:
        raise RuntimeError(f"{text(frame.iloc[r, 0])}: the sectors do not add to {out['Total']}")
    return out


def table(frame):
    """({month: {sector: MW}}, EIA's sentence on what is final and what preliminary)."""
    title = text(frame.iloc[0, 0]).rstrip(":")
    if title != TITLE or [text(v) for v in frame.iloc[2]] != ["Period", *SECTORS]:
        raise RuntimeError(f"Table 6.1.B: the title or the headings are not as read: {title!r}, {[text(v) for v in frame.iloc[2]]}")
    annual, months, year, note = {}, {}, None, ""
    for r in range(3, len(frame)):
        name = text(frame.iloc[r, 0])
        head = re.fullmatch(r"Year (20\d\d)", name)
        month = [i for i, m in enumerate(MONTHS, 1) if name in (m, m[:3], m[:4])]
        if head:
            year = int(head[1])
        elif re.fullmatch(r"20\d\d", name) and year is None:
            annual[int(name)] = figures(frame, r)
        elif month and year:
            m = pd.Period(year=year, month=month[0], freq="M")
            if (months and m != max(months) + 1) or (not months and m.month != 1):
                raise RuntimeError(f"Table 6.1.B: {m} does not follow the month before it")
            months[m] = figures(frame, r)
        elif name.startswith("Values for "):
            note = " ".join(re.findall(r"Values for [^.]*\.", name))
        elif name not in ("", "Annual Totals"):
            raise RuntimeError(f"Table 6.1.B: a row not as read: {name[:80]!r}")
    span = re.fullmatch(r"20\d\d - (\w+) (20\d\d)", text(frame.iloc[1, 0]))
    last = max(months, default=None)
    if last is None or not span or (span[1], int(span[2])) != (MONTHS[last.month - 1], last.year) or not note:
        raise RuntimeError(f"Table 6.1.B: the months, {text(frame.iloc[1, 0])!r}, or the note are not as read")
    for m in months:
        if m.month == 12 and annual.get(m.year) != months[m]:
            raise RuntimeError(f"Table 6.1.B: the annual figure of {m.year} is not its December")
    return months, note


def added(values):
    """{month: change from the month before}, no January among them: the base of the estimate changes with the year."""
    return {m: values[m] - values[m - 1] for m in sorted(values) if m.month != 1 and m - 1 in values}


def main(argv=None):
    ap = argparse.ArgumentParser(description="EIA's estimate of U.S. small-scale solar capacity by sector, a month")
    ap.add_argument("--offline", action="store_true", help="the saved file only, no request")
    ap.add_argument("--out-dir", help="a trial: everything under this folder, not warehouse/output")
    args = ap.parse_args(argv)
    if args.out_dir:
        ip.set_out_dir(args.out_dir)
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"{CONNECTOR}_{run_id}.log"))
    ip.RAW.open(CONNECTOR, run_id)
    results = []
    try:
        if ip.paused(CONNECTOR) or ip.paused_host(HOST):
            raise RuntimeError(f"{HOST} is paused (warehouse/metadata/paused_sources.csv): no request made")
        content, rec = ip.fetch_raw(CONNECTOR, URL, log, offline=args.offline, fresh=True, timeout=120, headers=UA)
        retrieved, vintage = rec.get("retrieved_at") or "", ip.vintage_of(rec)
        months, note = table(pd.read_excel(io.BytesIO(content), header=None))
        made = [(f"{s.lower()}_capacity", m, v[s]) for m, v in months.items() for s in SECTORS]
        made += [("residential_capacity_added", m, round(v, 1)) for m, v in added({m: v["Residential"] for m, v in months.items()}).items()]
        s = pd.DataFrame([dict(entity=ENTITY, variable=v, ts_utc=f"{m}-01T00:00:00Z", value=x, unit="MW", freq="P1M", geo="US", market="", node="",
                               source=SOURCE, source_url=URL, retrieved_at=retrieved, vintage=vintage) for v, m, x in made], columns=ip.SERIES_COLS)
        path = os.path.join(ip.OUT_DIR, NAME + ".csv")
        old = ip.read_series(path) if os.path.exists(path) else s.iloc[:0]
        old = old[old["ts_utc"] < s["ts_utc"].min()]
        if len(old):
            s = pd.concat([old, s], ignore_index=True)
        if s.duplicated(["entity", "variable", "ts_utc"]).any():
            raise RuntimeError("an (entity, variable, ts_utc) given twice")
        s = s.sort_values(["variable", "ts_utc"]).reset_index(drop=True)
        res = {m: v["Residential"] for m, v in months.items()}
        steps = "; ".join(f"{m} {res[m] - res[m - 1]:,.1f} MW" for m in sorted(res) if m.month == 1 and m - 1 in res) or "none in this file"
        header = [
            "Energy Research Warehouse (ERW): EIA's estimate of small-scale solar capacity in the U.S. by sector, a month, and the residential capacity added (session 31018)",
            "Shape: series (docs/datastandard.md v0). entity small_scale_solar:US; variable <sector>_capacity (residential, commercial, industrial, total) and residential_capacity_added, the change from the month before; "
            "unit MW, net summer capacity; ts_utc the month's first day, a value of the end of that month; freq P1M.",
            f"Months {s['ts_utc'].min()[:7]} to {s['ts_utc'].max()[:7]}. {len(old)} rows of earlier months kept from the table's previous state. EIA's note: {note}",
            "An estimate for all utilities, of systems under 1 MW on net metering or not. eia_net_metering_monthly holds the net metering part, and a count of homes in EIA's sample of utilities; the two are not joined.",
            f"January has no residential_capacity_added: the base of the estimate changes with the year. EIA's December to January steps, new base and new systems together: {steps}. Nothing is filled.",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/eia_small_scale_solar_monthly.py; the file retrieved {retrieved}, Last-Modified {vintage or 'not known'}",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
            f"Source: {SOURCE} U.S. Energy Information Administration, Electric Power Monthly, Table 6.1.B, {PAGE}",
            f"  access: {URL}",
            'License: public (a work of the U.S. government; cite "U.S. Energy Information Administration, Electric Power Monthly").',
        ]
        ip.write_snapshot(s, NAME, header, log, ip.SERIES_COLS)
        if not args.out_dir:
            ip.update_sources([dict(source=SOURCE, publisher="U.S. Energy Information Administration (EIA)", report="Electric Power Monthly, Table 6.1.B",
                                    report_url=PAGE, document_list=PAGE, license="public", tables=[NAME])])
        results.append(dict(table=NAME, market="all", status="ok", detail=f"{len(s):,} rows"))
        print(f"{NAME}: {len(s):,} rows, {s['variable'].nunique()} variables, {s['ts_utc'].min()[:7]} to {s['ts_utc'].max()[:7]}")
    except Exception:
        tb = ip.redact(traceback.format_exc())
        log(f"FAILED, no output file written:\n{tb}")
        print(f"{CONNECTOR} FAILED, no output file written: {tb.strip().splitlines()[-1]}", file=sys.stderr)
        results.append(dict(table=NAME, market="all", status="failed", detail=tb.strip().splitlines()[-1][:300]))
    if not args.out_dir:
        ip.write_status(CONNECTOR, run_id, results)
    log.close()
    return 0 if all(r["status"] == "ok" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
