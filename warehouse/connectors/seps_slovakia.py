#!/usr/bin/env python3
"""SEPS (Slovakia's transmission system operator): Slovakia's gross electricity production, consumption and exchange balance a
year, 1983 to 2019, from the workbook on its yearly operational data page (session 2834, chain 145).

Energy Research Warehouse (ERW) connector. One series table, warehouse/output/seps_slovakia_annual.csv, from one workbook (one
request):

    https://www.sepsas.sk/media/3999/vyroba-spotreba-1983-2019.xlsx
    (listed on https://www.sepsas.sk/en/for-partners/control-centre/operational-data/yearly-operational-data/)

    entity      seps:sk
    variable    gross_generation (Vyroba, production), gross_consumption (Spotreba, consumption), net_imports (Saldo, the
                balance: import positive, export negative)
    unit        MWh (the workbook's GWh times 1,000)
    ts_utc      the year's 1 January at 00:00:00Z; freq P1Y; geo SK
    node        "SEPS Slovakia, <the workbook's column>"
    x_*         the workbook's column heading (Slovak / English)

The workbook's title: "Brutto vyroba a spotreba elektriny Slovenska /GWh/" (Brutto electricity production and consumption of
Slovakia). SEPS last modified it on 7 April 2020; its last year is 2019, and the page offers no later workbook (the later years
are in SEPS's yearbooks, PDFs). Compared every year, within 1 GWh: consumption less production against the balance; a year that
does not hold is counted, kept as published. Checks that stop the run: the title or the header not the workbook's, a year not a
year, a value not a number, a year given twice. Nothing is filled.

    python warehouse/connectors/seps_slovakia.py [--offline] [--out-dir DIR]

Ceiling: one request, reused from warehouse/raw/seps_slovakia/ with --offline. www.sepsas.sk's robots file (session 2834, read
1652) disallows search, feeds and the WordPress paths other than uploads and themes, not /media/, and names no Claude agent.
License: see the ERW's license record (docs/licenses.md) for SEPS's terms.
"""

import argparse
import datetime as dt
import io
import os
import sys
import traceback

import openpyxl
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_prices as ip  # noqa: E402

NAME = "seps_slovakia_annual"
CONNECTOR = "seps_slovakia"
SOURCE = "seps:vyroba_spotreba_1983_2019"
URL = "https://www.sepsas.sk/media/3999/vyroba-spotreba-1983-2019.xlsx"
PAGE = "https://www.sepsas.sk/en/for-partners/control-centre/operational-data/yearly-operational-data/"
UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-connector/0.1; +https://github.com/SamuelEnrique/erw)"}
COLUMNS = [("gross_generation", "Production"), ("gross_consumption", "Consumption"), ("net_imports", "Export (-) Import (+)")]
TOL = 1.0   # GWh
COLS = ["entity", "variable", "ts_utc", "value", "unit", "freq", "geo", "market", "node", "source", "source_url",
        "retrieved_at", "vintage", "x_column"]


def parse(content):
    rows = [r for r in openpyxl.load_workbook(io.BytesIO(content), read_only=True, data_only=True).worksheets[0].iter_rows(values_only=True)
            if any(c is not None for c in r)]
    if len(rows) < 5 or "Production  and  Consumption  of  Slovakia" not in str(rows[1][0]) or "/GWh/" not in str(rows[1][0]):
        raise RuntimeError(f"the workbook's title is not the expected one: {rows[:2]}")
    if [str(c).strip() for c in rows[3][:4]] != ["Year", "Production", "Consumption", "Export (-) Import (+)"]:
        raise RuntimeError(f"the workbook's header is not the expected one: {rows[2:4]}")
    out = {}
    for r in rows[4:]:
        y = r[0]
        if not isinstance(y, (int, float)) or int(y) != y or not 1900 < y < 2100:
            raise RuntimeError(f"a year not a year: {r[:4]}")
        y = int(y)
        if y in out:
            raise RuntimeError(f"a year given twice: {y}")
        vals = []
        for c in r[1:4]:
            if not isinstance(c, (int, float)):
                raise RuntimeError(f"{y}: a value not a number: {r[:4]}")
            vals.append(float(c))
        out[y] = vals
    return out


def frame(out, retrieved, vintage):
    rows = []
    for y, vals in sorted(out.items()):
        for (var, head), v in zip(COLUMNS, vals):
            rows.append({"entity": "seps:sk", "variable": var, "ts_utc": f"{y}-01-01T00:00:00Z", "value": v * 1000.0, "unit": "MWh",
                         "freq": "P1Y", "geo": "SK", "market": "", "node": f"SEPS Slovakia, {head}", "source": SOURCE,
                         "source_url": URL, "retrieved_at": retrieved, "vintage": vintage, "x_column": head})
    return pd.DataFrame(rows, columns=COLS)


def checks(out):
    return [(y, round(c - p - b, 3)) for y, (p, c, b) in sorted(out.items()) if abs(c - p - b) > TOL]


def main(argv=None):
    ap = argparse.ArgumentParser(description="SEPS: Slovakia's gross electricity production and consumption, a year")
    ap.add_argument("--offline", action="store_true", help="the saved workbook only, no request")
    ap.add_argument("--out-dir", help="a trial: the table under this folder, not warehouse/output")
    args = ap.parse_args(argv)
    if args.out_dir:
        raw_dir = ip.RAW_DIR
        ip.set_out_dir(args.out_dir)
        ip.RAW_DIR = raw_dir
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"{CONNECTOR}_{run_id}.log"))
    ip.RAW.open(CONNECTOR, run_id)
    results = []
    try:
        if not args.offline and (ip.paused("seps") or ip.paused_host("www.sepsas.sk")):
            raise RuntimeError("SEPS is paused (warehouse/metadata/paused_sources.csv): not requested")
        content, rec = ip.fetch_raw(CONNECTOR, URL, log, offline=args.offline, fresh=not args.offline, headers=UA, timeout=120)
        out = parse(content)
        t = frame(out, rec.get("retrieved_at") or "", ip.vintage_of(rec))
        off = checks(out)
        for x in off:
            log(f"  consumption less production against the balance, kept as published: {x}")
        years = sorted(out)
        header = [
            f"Energy Research Warehouse (ERW): SEPS, Brutto vyroba a spotreba elektriny Slovenska: Slovakia's gross electricity production, consumption and exchange balance, {years[0]} to {years[-1]} (session 2834)",
            "Shape: series (docs/datastandard.md v0). entity seps:sk; variable gross_generation, gross_consumption or net_imports (import positive, export negative); unit MWh (the workbook's GWh times 1,000); ts_utc the year's 1 January; freq P1Y; geo SK; x_column the workbook's heading.",
            f"{len(t)} rows, {len(years)} years. Consumption less production equals the balance within {TOL:g} GWh in {len(years) - len(off)} of {len(years)} years; the others kept as published and listed in the run log. Nothing is filled. The workbook ends at 2019 (SEPS last modified it on 7 April 2020).",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/seps_slovakia.py; the workbook retrieved {rec.get('retrieved_at') or ''} (last modified {rec.get('last_modified') or 'not given'})",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
            f"Source: {SOURCE} SEPS (Slovenska elektrizacna prenosova sustava), yearly operational data, {PAGE}",
            f"  access: {URL}",
            "License: see the ERW's license record (docs/licenses.md) for SEPS's terms. Source: SEPS; reshaped by the ERW (GWh written as MWh).",
        ]
        ip.write_csv(t, NAME, header, log, cols=COLS)
        if not args.out_dir:
            ip.update_sources([dict(source=SOURCE, publisher="SEPS (the Slovak transmission system operator)",
                                    report="Brutto vyroba a spotreba elektriny Slovenska 1983 to 2019 (yearly operational data)",
                                    report_url=PAGE, document_list=URL, license="internal", tables=[NAME])])
        results.append(dict(table=NAME, market="all", status="ok", detail=f"{len(t)} rows"))
        print(f"{NAME}: {len(t)} rows, {years[0]} to {years[-1]}; balance off {len(off)}")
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
