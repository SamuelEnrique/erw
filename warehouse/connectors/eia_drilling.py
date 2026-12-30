#!/usr/bin/env python3
"""EIA's drilling activity: rotary rigs and well service rigs in operation, the U.S. onshore and offshore, a month
(session 603).

Energy Research Warehouse (ERW) connector. One series table, warehouse/output/eia_drilling_monthly.csv, from the U.S.
Energy Information Administration's API v2, route petroleum/crd/drill (crude oil and natural gas drilling activity), and
from the workbook of the same series on its page:

    https://api.eia.gov/v2/petroleum/crd/drill/data/?frequency=monthly&data[]=value&start=1973-01
    https://www.eia.gov/dnav/pet/xls/PET_CRD_DRILL_S1_M.xls

    entity    eia_drilling:<series>, EIA's series id (one a process, kind and area)
    variable  rotary_rigs (XR0) or service_rigs (XRS), as counts
    ts_utc    the month's first day at 00:00:00Z; freq P1M; geo US; node EIA's series name (areas NUS, RUSON onshore,
              RUSOF offshore: a sum takes one level)

Session 30103: the route stands at February 2026 and the workbook goes on, under the same series ids and names. The route
gives the months it holds, the workbook the later ones. At each run the two are compared over every month both hold (on 25
December 2026 all 3,431 were equal): when more than 1 in 100 differ they are not the same series and the run stops; a month
EIA has since revised takes the workbook's figure.

A blank has no row; nothing is filled. A unit, process or area not in the map stops the run; so does a key given twice, or a
sheet of the workbook whose headings are not as read.

    python warehouse/connectors/eia_drilling.py [--from 1973-01] [--offline | --fresh]

Ceiling: 9 requests a run to the API (pages of 5,000, 3 seconds apart; a page an earlier run saved in warehouse/raw is
reused unless --fresh; --offline asks nothing) and one for the workbook, asked at every run. License: public (EIA, record 1
of license_reads.csv; cite "U.S. Energy Information Administration, crude oil and natural gas drilling activity").
"""

import argparse
import datetime as dt
import json
import os
import sys
import time
import traceback

import pandas as pd
import requests
import xlrd   # the workbook is an .xls; gridstatus brings xlrd 2, and requirements-py314.txt pins it

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_prices as ip  # noqa: E402

NAME = "eia_drilling_monthly"
CONNECTOR = "eia_drilling"
SOURCE = "eia:petroleum/crd/drill"
API = "https://api.eia.gov/v2/petroleum/crd/drill/"
PAGE = "https://www.eia.gov/dnav/pet/pet_crd_drill_s1_m.htm"
BOOK = "https://www.eia.gov/dnav/pet/xls/PET_CRD_DRILL_S1_M.xls"
KEY = ["entity", "variable", "ts_utc"]
CEILING, PAUSE, RETRY_WAIT = 9, 3, 60   # session 603: one of 10 went to the probe
FIRST = "1973-01"
PROCESSES = {"XR0": "rotary_rigs", "XRS": "service_rigs"}
AREAS = {"NUS", "RUSON", "RUSOF"}
UNITS = {"count": ("count", 1.0, "")}


def rows(data, url, retrieved):
    out = []
    for r in data:
        if r.get("process") not in PROCESSES:
            raise RuntimeError(f"a process not asked for: {r.get('process')!r}")
        if str(r.get("duoarea")) not in AREAS:
            raise RuntimeError(f"an area not understood: {r.get('duoarea')!r}")
        v = pd.to_numeric(r.get("value"), errors="coerce")
        if pd.isna(v):
            continue
        u = str(r.get("units", "")).strip().lower()
        if u not in UNITS:
            raise RuntimeError(f"a unit not in the map: {r.get('units')!r}")
        unit, factor, suffix = UNITS[u]
        month = str(r["period"])[:7]
        dt.date.fromisoformat(month + "-01")
        out.append(dict(entity=f"eia_drilling:{str(r['series']).strip()}", variable=PROCESSES[r["process"]] + suffix,
                        ts_utc=f"{month}-01T00:00:00Z", value=float(v) * factor, unit=unit, freq="P1M", geo="US", market="",
                        node=str(r.get("series-description") or "").strip(), source=SOURCE, source_url=url,
                        retrieved_at=retrieved, vintage=""))
    t = pd.DataFrame(out)
    if len(t) and t.duplicated(["entity", "variable", "ts_utc"]).any():
        raise RuntimeError("an (entity, variable, ts_utc) is given twice")
    return t


def book_rows(content, retrieved, vintage=""):
    """The workbook's series, a sheet at a time: row 2 EIA's series ids, row 3 their names, then a month a row."""
    book, out = xlrd.open_workbook(file_contents=content), []
    for sheet in book.sheets():
        if not sheet.name.startswith("Data"):
            continue
        if [str(sheet.cell_value(i, 0)).strip() for i in (1, 2)] != ["Sourcekey", "Date"]:
            raise RuntimeError(f"{sheet.name}: its headings are not Sourcekey and Date")
        for c in range(1, sheet.ncols):
            series, name = str(sheet.cell_value(1, c)).strip(), str(sheet.cell_value(2, c)).strip()
            _, process, area = (series.rsplit("_", 3) + ["", ""])[:3]
            if process not in PROCESSES or area not in AREAS or not name.endswith("(Count)"):
                raise RuntimeError(f"{sheet.name}: a series not understood: {series!r}, {name!r}")
            for i in range(3, sheet.nrows):
                v = sheet.cell_value(i, c)
                if v == "":
                    continue
                month = xlrd.xldate_as_datetime(sheet.cell_value(i, 0), book.datemode).strftime("%Y-%m")
                out.append(dict(entity=f"eia_drilling:{series}", variable=PROCESSES[process], ts_utc=f"{month}-01T00:00:00Z",
                                value=float(v), unit="count", freq="P1M", geo="US", market="", node=name, source=SOURCE,
                                source_url=BOOK, retrieved_at=retrieved, vintage=vintage))
    t = pd.DataFrame(out)
    if not len(t) or t.duplicated(KEY).any():
        raise RuntimeError("the workbook gives no figure, or a series' month twice")
    return t


def join(api, book):
    """(the route's rows and the workbook's later ones, what the comparison of the months both hold says)."""
    if set(book["entity"]) != set(api["entity"]):
        raise RuntimeError(f"the workbook's series are not the route's: {sorted(set(book['entity']) ^ set(api['entity']))}")
    both = api.merge(book[KEY + ["value"]], on=KEY, suffixes=("", "_book"))
    gap = (both["value"] - both["value_book"]).abs()
    said = f"{len(both):,} months in both, {int((gap == 0).sum()):,} equal, largest difference {gap.max():g}"
    if not len(both) or (gap > 0).mean() > 0.01:
        raise RuntimeError(f"the workbook and the route are not the same series: {said}")
    revised = pd.MultiIndex.from_frame(both.loc[gap > 0, KEY])
    api = api[~pd.MultiIndex.from_frame(api[KEY]).isin(revised)]
    later = book[~pd.MultiIndex.from_frame(book[KEY]).isin(pd.MultiIndex.from_frame(api[KEY]))]
    return pd.concat([api, later], ignore_index=True).sort_values(["ts_utc", "entity"], kind="stable"), said


def main(argv=None):
    ap = argparse.ArgumentParser(description="EIA's drilling activity, a month")
    ap.add_argument("--from", dest="first", default=FIRST, help="the first month, YYYY-MM")
    ap.add_argument("--offline", action="store_true", help="the pages from warehouse/raw only, no request")
    ap.add_argument("--fresh", action="store_true", help="ask every page again, even one saved in warehouse/raw")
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
    asked = [0]

    def get(params):
        url = requests.Request("GET", API + "data/", params=params).prepare().url
        hit = None if args.fresh else ip.raw_cached(CONNECTOR, url)
        if hit:
            log(f"  raw file reused: {ip.redact(url)}")
            return json.loads(hit[0]), ip.redact(url)
        if args.offline:
            raise RuntimeError(f"offline: {ip.redact(url)} is not in warehouse/raw/{CONNECTOR}/")
        for attempt in (1, 2):
            if asked[0] >= CEILING:
                raise RuntimeError(f"the ceiling of {CEILING} requests is reached")
            asked[0] += 1
            time.sleep(PAUSE)
            r = requests.get(url, timeout=180)
            if r.status_code < 500 and r.status_code != 429:
                r.raise_for_status()
                return r.json(), ip.redact(r.url)
            log(f"  {ip.redact(r.url)}: HTTP {r.status_code}; " + (f"asked once more in {RETRY_WAIT} s" if attempt == 1 else "not asked again"))
            time.sleep(RETRY_WAIT)
        raise RuntimeError(f"HTTP {r.status_code} twice for {ip.redact(r.url)}")

    try:
        key = ip.load_key("EIA_API_KEY", log)
        if not key:
            raise RuntimeError("EIA_API_KEY is not set (.env or the environment)")
        retrieved = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        frames, offset, total = [], 0, None
        while True:
            body, url = get({"api_key": key, "frequency": "monthly", "data[]": "value", "facets[process][]": list(PROCESSES),
                             "start": args.first, "length": 5000, "offset": offset,
                             "sort[0][column]": "period", "sort[0][direction]": "asc",
                             "sort[1][column]": "series", "sort[1][direction]": "asc"})
            resp = body["response"]
            total = int(resp["total"])
            frames.append(rows(resp["data"], url.split("&length")[0], retrieved))
            offset += len(resp["data"])
            if offset >= total or len(resp["data"]) < 5000:
                break
        if offset != total:
            raise RuntimeError(f"{offset:,} rows read of the {total:,} EIA counts")
        s = pd.concat([f for f in frames if len(f)], ignore_index=True)
        if s.duplicated(["entity", "variable", "ts_utc"]).any():
            raise RuntimeError("a row on two pages")
        route_end = s["ts_utc"].max()[:7]
        content, rec = ip.fetch_raw(CONNECTOR, BOOK, log, offline=args.offline, fresh=True, pause=PAUSE, timeout=120)
        book = book_rows(content, rec.get("retrieved_at") or retrieved, ip.vintage_of(rec))
        s, said = join(s, book[book["ts_utc"] >= args.first])
        log(f"  the route to {route_end}, the workbook to {book['ts_utc'].max()[:7]}: {said}")
        s = s[ip.SERIES_COLS]
        span = f"{s['ts_utc'].min()[:7]} to {s['ts_utc'].max()[:7]}"
        header = [
            "Energy Research Warehouse (ERW): EIA, drilling activity: rotary rigs and well service rigs in operation, the U.S. onshore and offshore, a month (session 603)",
            "Shape: series (docs/datastandard.md v0). entity eia_drilling:<series>; variable rotary_rigs or service_rigs (count); ts_utc the month's first day; freq P1M; node EIA's series name. "
            "Areas NUS, RUSON (onshore) and RUSOF (offshore): a sum takes one level.",
            f"A blank has no row; nothing is filled. Months {span}; {total:,} records of EIA's route, {len(s):,} rows, {int((s['source_url'] == BOOK).sum()):,} of them from the workbook.",
            f"The route stands at {route_end}; the later months are from EIA's workbook of the same series ({said}).",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/eia_drilling.py; {asked[0]} requests of {CEILING} to the API, and the workbook",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
            f"Source: {SOURCE} U.S. Energy Information Administration, crude oil and natural gas drilling activity (API v2, route petroleum/crd/drill), {PAGE}",
            f"  access: {API}data/?frequency=monthly&data[]=value&facets[process][]=XR0&facets[process][]=XRS&start={args.first} and {BOOK}",
            'License: public (a work of the U.S. government; cite "U.S. Energy Information Administration, crude oil and natural gas drilling activity").',
        ]
        ip.write_snapshot(s, NAME, header, log, ip.SERIES_COLS)
        if not args.out_dir:
            ip.update_sources([dict(source=SOURCE, publisher="U.S. Energy Information Administration (EIA)",
                                    report="Crude oil and natural gas drilling activity (API v2, and the page's workbook)", report_url=PAGE, document_list=API,
                                    license="public", tables=[NAME])])
        results.append(dict(table=NAME, market="all", status="ok", detail=f"{len(s):,} rows"))
        print(f"{NAME}: {len(s):,} rows, {s['entity'].nunique()} series, {span}; {asked[0]} requests to the API; {said}")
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
