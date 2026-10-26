#!/usr/bin/env python3
"""AST (Augstsprieguma tikls, Latvia's transmission system operator): Latvia's electricity production by type and balance a
month from 2022, from the raw data workbook of its Electricity Market Review (session 2835, chain 145).

Energy Research Warehouse (ERW) connector. One series table, warehouse/output/ast_latvia_monthly.csv, from one workbook (one
request), its sheet "1. Electricity balance" ("Electricity production and consumption balance in Latvia, MWh"):

    https://www.ast.lv/sites/default/files/editor/tirgus%20apskats/TA%202026/Market%20overview%20-%20for%20download.xlsx
    (linked from https://www.ast.lv/en/electricity-market-review)

    entity      ast:lv, or ast:lv:<type> for production by type (hydro, fossil_gas, wind, biomass, biogas, solar, battery)
    variable    generation (by type, and the total), generation_transmission_grid, generation_distribution_grid,
                received_into_transmission (electricity received into the Latvian transmission network),
                transferred_from_transmission (electricity transferred from it), net_exchange, consumption
    unit        MWh, as the sheet gives them
    ts_utc      the month's first day at 00:00:00Z; freq P1M; geo LV
    node        "AST Latvia, <the sheet's column>"
    x_*         the sheet's column heading

The sheet's last column, the share of consumption covered by local generation, is not written: it is computed from the rows
written. A blank (the battery storage before it reports) has no row; nothing is filled. Compared every month, within 1 MWh: the
types against the total; the transmission and distribution grids against the total; received less transferred against the net
exchange; production plus the net exchange against consumption. A month that does not hold is counted and listed in the run
log, kept as published. A month given twice (August and September 2025 so far) keeps the sheet's later row, the repeat counted
and the columns that differ listed in the run log. Checks that stop the run: the sheet or its header not the expected ones, a
month name not English, a value not a number.

    python warehouse/connectors/ast_latvia.py [--offline] [--out-dir DIR]

Ceiling: one request, reused from warehouse/raw/ast_latvia/ with --offline. www.ast.lv's robots file (session 2835, read 1654)
disallows the Drupal core, profile, admin, search and user paths, not /sites/default/files/, and names no Claude agent.
License: see the ERW's license record (docs/licenses.md) for AST's terms.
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

NAME = "ast_latvia_monthly"
CONNECTOR = "ast_latvia"
SOURCE = "ast:market_overview_raw_data"
URL = "https://www.ast.lv/sites/default/files/editor/tirgus%20apskats/TA%202026/Market%20overview%20-%20for%20download.xlsx"
PAGE = "https://www.ast.lv/en/electricity-market-review"
UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-connector/0.1; +https://github.com/SamuelEnrique/erw)"}
SHEET = "1. Electricity balance"
TYPES = {"Hydro": "hydro", "Fossil Gas": "fossil_gas", "Wind": "wind", "Biomass": "biomass", "Biogas": "biogas", "Solar": "solar",
         "Battery Energy Storage System": "battery"}
OTHERS = {"Total production, including:": ("", "generation"), "In transmission grid": ("", "generation_transmission_grid"),
          "In distribution grid": ("", "generation_distribution_grid"),
          "Electricity received into the Latvian transmission network": ("", "received_into_transmission"),
          "Electricity transferred from the Latvian transmission grid": ("", "transferred_from_transmission"),
          "Net exchange": ("", "net_exchange"), "Electricity consumption in Latvia": ("", "consumption")}
SKIPPED = "Electricity consumption covered by local generation"
MONTHS = {m: i + 1 for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August", "September",
                                          "October", "November", "December"])}
TOL = 1.0   # MWh
COLS = ["entity", "variable", "ts_utc", "value", "unit", "freq", "geo", "market", "node", "source", "source_url",
        "retrieved_at", "vintage", "x_column"]


def clean(h):
    """The sheet marks the two grid columns with a leading dash (U+2013), dropped here, never written."""
    return str(h).replace(chr(0x2013), "").replace(chr(0x2022), "").strip() if h is not None else ""


def parse(content):
    wb = openpyxl.load_workbook(io.BytesIO(content), read_only=True, data_only=True)
    if SHEET not in wb.sheetnames:
        raise RuntimeError(f"no sheet {SHEET!r}: {wb.sheetnames}")
    rows = [r for r in wb[SHEET].iter_rows(values_only=True) if any(c is not None for c in r)]
    if "balance in Latvia, MWh" not in str(rows[0][0]):
        raise RuntimeError(f"the sheet's title is not the expected one: {rows[0][0]!r}")
    head = [clean(h) for h in rows[1]]
    want = ["Year", "Month"] + list(TYPES) + list(OTHERS) + [SKIPPED]
    if head[:len(want)] != want:
        raise RuntimeError(f"the sheet's header is not the expected one: {head}")
    out, repeats = {}, []
    for r in rows[2:]:
        y, m = r[0], r[1]
        if not isinstance(y, (int, float)) or m not in MONTHS:
            raise RuntimeError(f"a year or month not readable: {r[:2]}")
        key = (int(y), MONTHS[m])
        vals = {}
        for h, c in zip(want[2:-1], r[2:len(want) - 1]):
            if c is None:
                continue
            if not isinstance(c, (int, float)):
                raise RuntimeError(f"{key} {h}: not a number: {c!r}")
            vals[h] = float(c)
        if key in out:     # a month given twice (August and September 2025): the later row kept, the repeat counted
            repeats.append((f"{key[0]}-{key[1]:02d}", sorted(h for h in vals if abs(vals[h] - out[key].get(h, vals[h])) > TOL)))
        out[key] = vals
    return out, repeats


def frame(out, retrieved, vintage):
    rows = []
    for (y, m), vals in sorted(out.items()):
        for h, v in vals.items():
            suffix, var = (TYPES[h], "generation") if h in TYPES else OTHERS[h]
            rows.append({"entity": "ast:lv" + (f":{suffix}" if suffix else ""), "variable": var, "ts_utc": f"{y}-{m:02d}-01T00:00:00Z",
                         "value": round(v, 3), "unit": "MWh", "freq": "P1M", "geo": "LV", "market": "", "node": f"AST Latvia, {h}",
                         "source": SOURCE, "source_url": URL, "retrieved_at": retrieved, "vintage": vintage, "x_column": h})
    t = pd.DataFrame(rows, columns=COLS)
    twice = t[t.duplicated(["entity", "variable", "ts_utc"], keep=False)]
    if len(twice):
        raise RuntimeError(f"a key given twice: {twice.entity.iloc[0]} {twice.variable.iloc[0]} {twice.ts_utc.iloc[0]}")
    return t.sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True)


def checks(out):
    off = []
    for k, v in sorted(out.items()):
        g = lambda h: v.get(h, 0.0)  # noqa: E731
        total = g("Total production, including:")
        tests = {"types against the total": sum(g(h) for h in TYPES) - total,
                 "grids against the total": g("In transmission grid") + g("In distribution grid") - total,
                 "received less transferred against the net exchange": g("Electricity received into the Latvian transmission network")
                 - g("Electricity transferred from the Latvian transmission grid") - g("Net exchange"),
                 "production and net exchange against consumption": total + g("Net exchange") - g("Electricity consumption in Latvia")}
        off += [(f"{k[0]}-{k[1]:02d}", name, round(d, 3)) for name, d in tests.items() if abs(d) > TOL]
    return 4 * len(out), off


def main(argv=None):
    ap = argparse.ArgumentParser(description="AST: Latvia's electricity production by type and balance, a month")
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
        if not args.offline and (ip.paused("ast") or ip.paused_host("www.ast.lv")):
            raise RuntimeError("AST is paused (warehouse/metadata/paused_sources.csv): not requested")
        content, rec = ip.fetch_raw(CONNECTOR, URL, log, offline=args.offline, fresh=not args.offline, headers=UA, timeout=180)
        out, repeats = parse(content)
        t = frame(out, rec.get("retrieved_at") or "", ip.vintage_of(rec))
        n, off = checks(out)
        for x in off:
            log(f"  not as expected, kept as published: {x}")
        for x in repeats:
            log(f"  a month given twice, the later row kept (columns that differ): {x}")
        months = sorted(out)
        header = [
            f"Energy Research Warehouse (ERW): AST, Electricity Market Review raw data, sheet 1: Latvia's electricity production by type and balance a month, {months[0][0]}-{months[0][1]:02d} to {months[-1][0]}-{months[-1][1]:02d} (session 2835)",
            "Shape: series (docs/datastandard.md v0). entity ast:lv or ast:lv:<type> (hydro, fossil_gas, wind, biomass, biogas, solar, battery); variable generation, generation_transmission_grid, generation_distribution_grid, received_into_transmission, transferred_from_transmission, net_exchange or consumption; unit MWh; "
            "ts_utc the month's first day; freq P1M; geo LV; x_column the sheet's heading. The share of consumption covered by local generation is not written (computed from these).",
            f"{len(t)} rows, {len(months)} months. {len(repeats)} month(s) given twice in the sheet, the later row kept ({'; '.join(f'{k}: {len(d)} column(s) differ' for k, d in repeats) or 'none'}). The sheet's balances within {TOL:g} MWh: {n - len(off)} of {n} hold, the others kept as published and listed in the run log. A blank has no row; nothing is filled.",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/ast_latvia.py; the workbook retrieved {rec.get('retrieved_at') or ''} (last modified {rec.get('last_modified') or 'not given'})",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
            f"Source: {SOURCE} AST (Augstsprieguma tikls), Electricity Market Review, raw data for download, {PAGE}",
            f"  access: {URL}",
            "License: see the ERW's license record (docs/licenses.md) for AST's terms. Source: AST; reshaped by the ERW.",
        ]
        ip.write_csv(t, NAME, header, log, cols=COLS)
        if not args.out_dir:
            ip.update_sources([dict(source=SOURCE, publisher="AST (the Latvian transmission system operator)",
                                    report="Electricity Market Review, raw data for download, sheet 1 (Latvia's balance)",
                                    report_url=PAGE, document_list=URL, license="internal", tables=[NAME])])
        results.append(dict(table=NAME, market="all", status="ok", detail=f"{len(t)} rows"))
        print(f"{NAME}: {len(t)} rows, {len(months)} months; balances {n - len(off)} of {n}")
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
