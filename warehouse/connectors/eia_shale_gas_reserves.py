#!/usr/bin/env python3
"""EIA's shale gas proved reserves and their changes, the U.S., the states and the reporting districts, a year from 2007
(session 2250, chain 101: a third source of the session's own choosing).

Energy Research Warehouse (ERW) connector. One series table, warehouse/output/eia_shale_gas_reserves_annual.csv, from the
U.S. Energy Information Administration's API v2, route natural-gas/enr/shalegas (U.S. Crude Oil and Natural Gas Proved
Reserves, shale gas), and from the yearly report of that name:

    https://api.eia.gov/v2/natural-gas/enr/shalegas/data/?frequency=annual&data[]=value&start=2007
    https://www.eia.gov/naturalgas/crudeoilreserves/ (the workbook of all its tables, the newest the page names)

    entity    eia_shale_gas_reserves:<series>, EIA's series id (one a measure and area)
    variable  proved_reserves, reserves_based_production, revision_increases, revision_decreases, sales, acquisitions,
              extensions, extensions_and_discoveries, new_field_discoveries, new_reservoir_discoveries_in_old_fields and
              adjustments (EIA's processes R5301 to R5309, R5307A and R53R02), all in bcf (EIA's "BCF")
    ts_utc    the year's 1 January at 00:00:00Z (the reserves are as of 31 December of that year); freq P1Y
    geo       US for the U.S., the lower 48 and the federal offshore; US-<state> for a state (EIA's S<state>) and for the
              districts within a state (California's coastal, San Joaquin and state offshore, North and South Louisiana,
              East and West New Mexico, Texas's Railroad Commission districts and state offshore); node EIA's description

The route stands at 2021 and the report goes on (session 30103). Its table of the proved reserves and production of shale
plays by states and areas gives each edition's last four years: from it come the years after the route's of proved_reserves
and reserves_based_production, under the route's series ids and names. Where both give a year the two are compared: on 25
December 2026 all 56 figures of 2021 were equal; when more than 1 in 10 differ the run stops; a figure EIA has since revised
is the report's. The yearly changes end with the route: the report gives them for its last year alone, and revisions and
adjustments as one net figure, which is none of the route's. The states it puts together as "Other States" have no row.

The states and their districts overlap, and the U.S. holds both: a sum takes one level. A blank has no row; nothing is
filled. A process, unit, area or heading not as read stops the run; so does a key given twice.

    python warehouse/connectors/eia_shale_gas_reserves.py [--from 2007] [--offline | --fresh]

Ceiling: 10 requests a run to the API (pages of 5,000, 3 seconds apart; a page an earlier run saved in warehouse/raw is
reused unless --fresh; --offline asks nothing), and the report's page and workbook, asked at every run. License: public
(EIA, record 1 of license_reads.csv; cite "U.S. Energy Information Administration, U.S. Crude Oil and Natural Gas Proved
Reserves").
"""

import argparse
import datetime as dt
import io
import json
import os
import re
import sys
import time
import traceback
import urllib.parse

import openpyxl
import pandas as pd
import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_prices as ip  # noqa: E402

NAME = "eia_shale_gas_reserves_annual"
CONNECTOR = "eia_shale_gas_reserves"
SOURCE = "eia:natural-gas/enr/shalegas"
API = "https://api.eia.gov/v2/natural-gas/enr/shalegas/"
PAGE = "https://api.eia.gov/v2/natural-gas/enr/shalegas/"  # the route, as read in session 2250
REPORT = "https://www.eia.gov/naturalgas/crudeoilreserves/"
CEILING, PAUSE, RETRY_WAIT = 10, 3, 60
FIRST = "2007"
SPLIT, EARLY_END = "2007", "2006"   # one window: the route starts in 2007
PROCESSES = {"R5301": "proved_reserves", "R5302": "reserves_based_production", "R5303": "revision_increases",
             "R5304": "revision_decreases", "R5305": "sales", "R5306": "acquisitions", "R5307": "extensions",
             "R5307A": "extensions_and_discoveries", "R5308": "new_field_discoveries",
             "R5309": "new_reservoir_discoveries_in_old_fields", "R53R02": "adjustments"}
STATES = ("AK AL AR CA CO KS KY LA MI MS MT ND NM NY OH OK PA TX UT VA WV WY").split()
DISTRICTS = {"RCAC": "CA", "RCAJ": "CA", "RCASF": "CA", "RLAN": "LA", "RLASO": "LA", "RNMEAST": "NM", "RNMWEST": "NM",
             "RTXSF": "TX", **{f"RTX{d}": "TX" for d in ("01", "02", "03", "04", "05", "06", "07B", "07C", "08", "08A", "09", "10")}}
AREAS = {"NUS", "R48", "RUSF"} | {"S" + st for st in STATES} | set(DISTRICTS)   # as EIA's route answered in session 2250


def GEO_OF(area):
    """US for the U.S., the lower 48 and the federal offshore; US-<state> for a state or a district within one."""
    if area in ("NUS", "R48", "RUSF"):
        return "US"
    return "US-" + (DISTRICTS[area] if area in DISTRICTS else area[1:])
UNITS = {"bcf": ("bcf", 1.0, "")}
KEY = ["entity", "variable", "ts_utc"]
# session 30103: the report's table, as its edition of 7 April 2026 heads it and names its areas
TITLE = "natural gas, wet after lease separation, proved reserves and production of shale plays, by states and areas"
MEASURES = {"natural gas production from shale plays": "R5302", "natural gas proved reserves of shale plays": "R5301"}
NAMED = {"U.S. Total": "NUS", "Lower 48 States": "R48", "Federal Offshore": "RUSF", **dict(zip(
    ("Alaska", "Alabama", "Arkansas", "California", "Colorado", "Kansas", "Kentucky", "Louisiana", "Michigan", "Mississippi", "Montana",
     "North Dakota", "New Mexico", "New York", "Ohio", "Oklahoma", "Pennsylvania", "Texas", "Utah", "Virginia", "West Virginia", "Wyoming"),
    ("S" + st for st in STATES)))}
PARTS = {("California", "Coastal Region Onshore"): "RCAC", ("California", "San Joaquin Basin Onshore"): "RCAJ",
         ("California", "State Offshore"): "RCASF", ("Louisiana", "North Onshore"): "RLAN", ("Louisiana", "South Onshore"): "RLASO",
         ("New Mexico", "East"): "RNMEAST", ("New Mexico", "West"): "RNMWEST", ("Texas", "State Offshore"): "RTXSF"}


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
        year = str(r["period"]).strip()
        dt.date(int(year), 1, 1)
        out.append(dict(entity=f"eia_shale_gas_reserves:{str(r['series']).strip()}", variable=PROCESSES[r["process"]] + suffix,
                        ts_utc=f"{year}-01-01T00:00:00Z", value=float(v) * factor, unit=unit, freq="P1Y",
                        geo=GEO_OF(str(r["duoarea"])), market="",
                        node=str(r.get("series-description") or "").strip(), source=SOURCE, source_url=url,
                        retrieved_at=retrieved, vintage=""))
    t = pd.DataFrame(out)
    if len(t) and t.duplicated(["entity", "variable", "ts_utc"]).any():
        raise RuntimeError("an (entity, variable, ts_utc) is given twice")
    return t


def newest_book(html):
    """The address of the newest workbook of all the report's tables among the page's links (robots.txt closes /archive/)."""
    links = re.findall(r"""href\s*=\s*["']([^"']*ARR_(\d{4})_TABLES_ALL\.xlsx)["']""", html, re.I)
    links = [(int(year), urllib.parse.urljoin(REPORT, link)) for link, year in links]
    links = [(year, address) for year, address in links if "/archive/" not in address]
    if not links:
        raise RuntimeError(f"{REPORT} names no workbook of all its tables (ARR_<year>_TABLES_ALL.xlsx)")
    return max(links)[1]


def area_of(state, name):
    """The route's code for a line of the report: a state or a total (state None), or a part of the state it stands under."""
    district = re.fullmatch(r"RRC District (\d+)([A-C]?)(?: Onshore)?", name)
    if state == "Texas" and district:
        return f"RTX{int(district[1]):02d}{district[2]}"
    return PARTS.get((state, name)) if state else NAMED.get(name)


def report_rows(content, url, names, retrieved, vintage=""):
    """The report's table as rows. names: every series id of the route and its name, those without a figure too."""
    sheets = [[list(r) for r in sheet.iter_rows(values_only=True)] for sheet in openpyxl.load_workbook(io.BytesIO(content), data_only=True).worksheets]
    tables = [t for t in sheets if TITLE in " ".join(str(c) for r in t[:4] for c in r if c is not None).lower()]
    if len(tables) != 1:
        raise RuntimeError(f"{len(tables)} sheets of {url} are headed {TITLE!r}, not one")
    table = tables[0]
    head = next((i for i, r in enumerate(table) if str(r[0] or "").strip() == "State and Subdivision"), 0)
    if not head or not any(str(r[0] or "").strip().lower() == "(billion cubic feet)" for r in table[:head]):
        raise RuntimeError("the report's table does not say State and Subdivision, or billion cubic feet")
    columns, process = {}, None
    for c in range(1, len(table[head])):
        above, year = str(table[head - 1][c] or "").strip().lower(), table[head][c]
        if above:
            process = MEASURES.get(above)
        if year is None and not above:
            continue
        if process is None or not re.fullmatch(r"20\d\d", str(year)):
            raise RuntimeError(f"a column of the report's table not understood: {above!r}, {year!r}")
        columns[c] = (process, int(year))
    if {p for p, _ in columns.values()} != set(MEASURES.values()):
        raise RuntimeError("the report's table does not give both production and reserves")
    out, state, name = [], None, ""
    for r in table[head + 1:]:
        label = str(r[0] or "")
        name = label.strip()
        part = label[:1] == " "
        state = state if part else name
        for c, (process, year) in columns.items():
            if r[c] is None or str(r[c]).strip() == "-" or name.startswith("Other States"):   # "- No data reported"
                continue
            area = area_of(state if part else None, name)
            series = f"RES_EPG0_{process}_{area}_BCF"
            if series not in names or not isinstance(r[c], (int, float)):
                raise RuntimeError(f"a figure of the report's table not understood: {state!r}, {name!r}, {year}: {r[c]!r}")
            out.append(dict(entity=f"eia_shale_gas_reserves:{series}", variable=PROCESSES[process], ts_utc=f"{year}-01-01T00:00:00Z",
                            value=float(r[c]), unit="bcf", freq="P1Y", geo=GEO_OF(area), market="", node=names[series], source=SOURCE,
                            source_url=url, retrieved_at=retrieved, vintage=vintage))
        if name == "U.S. Total":
            break
    t = pd.DataFrame(out)
    if name != "U.S. Total" or not len(t) or t.duplicated(KEY).any():
        raise RuntimeError("the report's table has no line for the U.S., no figure, or an area twice")
    return t


def join(api, report):
    """(the route's rows and the report's later ones, what the comparison of the years both give says)."""
    both = api.merge(report[KEY + ["value"]], on=KEY, suffixes=("", "_report"))
    gap = (both["value"] - both["value_report"]).abs()
    said = f"{len(both)} figures in both, {int((gap == 0).sum())} equal, largest difference {gap.max():g}" if len(both) else "no year in both"
    if (gap > 0).mean() > 0.1:
        raise RuntimeError(f"the report's table and the route are not the same series: {said}")
    revised = pd.MultiIndex.from_frame(both.loc[gap > 0, KEY])
    api = api[~pd.MultiIndex.from_frame(api[KEY]).isin(revised)]
    later = report[~pd.MultiIndex.from_frame(report[KEY]).isin(pd.MultiIndex.from_frame(api[KEY]))]
    return pd.concat([api, later], ignore_index=True).sort_values(["ts_utc", "entity"], kind="stable"), said


def main(argv=None):
    ap = argparse.ArgumentParser(description="EIA's shale gas proved reserves and their changes, a year")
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
            # session 2247: a reused page keeps the time EIA served it
            return json.loads(hit[0]), ip.redact(url), (hit[1] or {}).get("retrieved_at") or retrieved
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
                return r.json(), ip.redact(r.url), dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            log(f"  {ip.redact(r.url)}: HTTP {r.status_code}; " + (f"asked once more in {RETRY_WAIT} s" if attempt == 1 else "not asked again"))
            time.sleep(RETRY_WAIT)
        raise RuntimeError(f"HTTP {r.status_code} twice for {ip.redact(r.url)}")

    try:
        key = ip.load_key("EIA_API_KEY", log)
        if not key:
            raise RuntimeError("EIA_API_KEY is not set (.env or the environment)")
        retrieved = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        # session 635: months before SPLIT are a window of their own, so the pages of SPLIT on answer again
        windows = [(args.first, EARLY_END), (SPLIT, None)] if args.first < SPLIT else [(args.first, None)]
        frames, records, names = [], 0, {}
        for first, last in windows:
            offset, total = 0, None
            while True:
                params = {"api_key": key, "frequency": "annual", "data[]": "value", "facets[process][]": list(PROCESSES),
                          "start": first}
                if last:
                    params["end"] = last
                params.update({"length": 5000, "offset": offset, "sort[0][column]": "period", "sort[0][direction]": "asc",
                               "sort[1][column]": "series", "sort[1][direction]": "asc"})
                body, url, served = get(params)
                resp = body["response"]
                total = int(resp["total"])
                frames.append(rows(resp["data"], url.split("&length")[0], served))
                names.update((str(r["series"]).strip(), str(r.get("series-description") or "").strip()) for r in resp["data"])
                offset += len(resp["data"])
                if offset >= total or len(resp["data"]) < 5000:
                    break
            if offset != total:
                raise RuntimeError(f"{first} to {last or 'the latest'}: {offset:,} rows read of the {total:,} EIA counts")
            records += total
        total = records
        s = pd.concat([f for f in frames if len(f)], ignore_index=True)
        if s.duplicated(["entity", "variable", "ts_utc"]).any():
            raise RuntimeError("a row on two pages")
        route_end = s["ts_utc"].max()[:4]
        page, _ = ip.fetch_raw(CONNECTOR, REPORT, log, offline=args.offline, fresh=True, pause=PAUSE, timeout=120)
        book = newest_book(page.decode("utf-8", errors="replace"))
        content, rec = ip.fetch_raw(CONNECTOR, book, log, offline=args.offline, fresh=True, pause=PAUSE, timeout=120)
        report = report_rows(content, book, names, rec.get("retrieved_at") or retrieved, ip.vintage_of(rec))
        s, said = join(s, report[report["ts_utc"] >= args.first])
        log(f"  the route to {route_end}, {book} to {report['ts_utc'].max()[:4]}: {said}")
        s = s[ip.SERIES_COLS]
        span = f"{s['ts_utc'].min()[:7]} to {s['ts_utc'].max()[:7]}"
        header = [
            f"Energy Research Warehouse (ERW): EIA, shale gas proved reserves and their changes, the U.S., the states and the reporting districts, a year, {span[:4]} to {span[-7:-3]} (session 2250)",
            "Shape: series (docs/datastandard.md v0). entity eia_shale_gas_reserves:<series>; variable proved_reserves, reserves_based_production and the reserves' changes, in bcf; ts_utc the year's 1 January (as of 31 December); freq P1Y; "
            "geo US or US-<state>; node EIA's description. States and their districts overlap: a sum takes one level.",
            f"A blank has no row; nothing is filled. Years {span[:4]} to {span[-7:-3]}; {total:,} records of EIA's route, {len(s):,} rows, {int((s['source_url'] == book).sum()):,} of them from the report.",
            f"The route stands at {route_end}. The later years of proved_reserves and reserves_based_production are from EIA's yearly report, its table of the shale plays by states and areas ({said}); "
            f"the yearly changes end in {route_end}, for the report nets revisions and adjustments into one figure and gives its last year alone; its Other States, put together there, have no row.",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/eia_shale_gas_reserves.py; {asked[0]} requests of {CEILING} to the API, and the report's page and workbook",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
            f"Source: {SOURCE} U.S. Energy Information Administration, U.S. Crude Oil and Natural Gas Proved Reserves, shale gas (API v2, route natural-gas/enr/shalegas, and the yearly report), {PAGE} and {REPORT}",
            f"  access: {API}data/?frequency=annual&data[]=value&" + "&".join(f"facets[process][]={k}" for k in PROCESSES) + f"&start={args.first} and {book}",
            'License: public (a work of the U.S. government; cite "U.S. Energy Information Administration, U.S. Crude Oil and Natural Gas Proved Reserves").',
        ]
        ip.write_snapshot(s, NAME, header, log, ip.SERIES_COLS)
        if not args.out_dir:
            ip.update_sources([dict(source=SOURCE, publisher="U.S. Energy Information Administration (EIA)",
                                    report="U.S. Crude Oil and Natural Gas Proved Reserves, shale gas (API v2, and the yearly report)", report_url=REPORT, document_list=API,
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
