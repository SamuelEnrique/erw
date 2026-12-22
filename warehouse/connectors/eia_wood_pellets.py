#!/usr/bin/env python3
"""EIA's densified biomass (wood pellets): prices, export and production tonnage, plants and employees, a month (session 558).

Energy Research Warehouse (ERW) connector. One series table, warehouse/output/eia_wood_pellets_monthly.csv, from the U.S.
Energy Information Administration's API v2, five routes of densified-biomass (the Monthly Densified Biomass Fuel Report,
2016 on):

    sales-and-price-by-region   average-price           variable domestic_price (USD/short_ton), by region
    export-sales-and-price      average-price           variable export_price (USD/short_ton), the U.S.
                                quantity                variable export_quantity (short_ton), the U.S. (session 31002)
    production-by-region        production              variable production (short_ton), by region and fuel type (session 31002)
    capacity-by-region          number-of-facilities    variable facilities (count), by region
                                number-of-fte-employees variable fte_employees (count), by region
    feedstocks-and-cost         cost                    variable feedstock_cost (USD/short_ton), by fuel type (session 575)

    entity    eia_wood_pellets:<route>:<region or fuel type>, and eia_wood_pellets:production:<region>:<fuel type>; ts_utc the
              month's first day at 00:00:00Z; freq P1M; geo US; node EIA's region or fuel name. EIA's tons are short tons.

What export_quantity counts: the tons of densified biomass fuel U.S. manufacturers report on Form EIA-63C as the month's
export sales, the same sales export_price averages. It is a producers' survey, not a customs count of cargoes, and it
can exceed the month's production (sales come from stocks too).

What the API does not hold (session 31014). The API trails the report: on 22 December 2026 its five routes ended in May 2026,
while the report of 14 December gave September. It also has no export record for the twelve months of 2019. Both are read from
the report's own pages, with source eia:densified-biomass-report:

    biofuels/biomass/densified_biomass_data.json    the tables of the report's page, the current year's months: every month
                                                    later than the API's last
    biofuels/biomass/?year=2019&month=<MM>          the page of each month without an export record: its highlights give the month's
                                                    exports to 0.01 million tons and their price to the cent

A 2019 export quantity is therefore a figure rounded to 10,000 tons, and quantity and price are as first published, without EIA's
later revisions. The exact figures stand under /biofuels/biomass/archive/, which EIA's robots file disallows: not asked for.
Where the API holds a month its figure stands; a report's month that differs from it is counted in the header. A report's row
is kept from run to run until the API holds its month (the report's file starts again each January).
production has no all-fuels total from EIA, only the fuel types: wood pellets for utilities (WPU), premium and standard
wood pellets (WPPS), compressed bricks and logs (CBL). Session 558 left the tonnages out because the unit vocabulary had
no tonnage; short_ton joined it in session 685 (Decision 50). Still not taken: domestic sales, feedstock, inventory and
capacity in tons.

A figure EIA withholds has no row; nothing is filled. A unit not in the map stops the run; so does a key given twice.

    python warehouse/connectors/eia_wood_pellets.py [--offline | --fresh]

Ceiling: 13 requests to the API a run, five when nothing is saved (pages of 5,000, 3 seconds apart; a page an earlier run saved
in warehouse/raw is reused unless --fresh; --offline asks nothing), and to www.eia.gov one for the report's file and one for
each missing month not yet held, 3 seconds apart (its robots file names no delay). License: public (EIA, record 1 of license_reads.csv; cite "U.S. Energy Information
Administration, Monthly Densified Biomass Fuel Report").
"""

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import traceback

import pandas as pd
import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_prices as ip  # noqa: E402

NAME = "eia_wood_pellets_monthly"
CONNECTOR = "eia_wood_pellets"
SOURCE = "eia:densified-biomass"
API = "https://api.eia.gov/v2/densified-biomass/"
PAGE = "https://www.eia.gov/biofuels/biomass/"
HOST = "www.eia.gov"
REPORT = "eia:densified-biomass-report"      # the report's own pages, for what the API does not hold
REPORT_FILE = PAGE + "densified_biomass_data.json"
UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-connector/0.1; +https://github.com/SamuelEnrique/erw)"}
CEILING, PAUSE, RETRY_WAIT = 13, 3, 60   # session 558: seven of 20 went to the probes
FIRST = "2016-01"
# route: [(EIA's data column, variable, {EIA's unit: (unit, factor)})]
ROUTES = {
    "sales-and-price-by-region": [("average-price", "domestic_price", {"usd per ton": ("USD/short_ton", 1.0)})],
    # session 31002: the tons sold for export, and production by region and fuel type
    "export-sales-and-price": [("average-price", "export_price", {"usd per ton": ("USD/short_ton", 1.0)}),
                               ("quantity", "export_quantity", {"tons": ("short_ton", 1.0)})],
    "production-by-region": [("production", "production", {"tons": ("short_ton", 1.0)})],
    "capacity-by-region": [("number-of-facilities", "facilities", {"number of facilities": ("count", 1.0)}),
                           ("number-of-fte-employees", "fte_employees", {"number of fte employees": ("count", 1.0)})],
    # session 575: the feedstocks' cost by fuel type (the route is keyed by fuelTypeId, not by region)
    "feedstocks-and-cost": [("cost", "feedstock_cost", {"usd per ton": ("USD/short_ton", 1.0)})],
}
SHORT = {"sales-and-price-by-region": "sales", "export-sales-and-price": "export", "capacity-by-region": "capacity",
         "feedstocks-and-cost": "feedstocks", "production-by-region": "production"}


def text(v):
    return "" if v is None or (isinstance(v, float) and pd.isna(v)) else str(v).strip()


def rows(route, data, url, retrieved):
    out = []
    for r in data:
        month = text(r.get("period"))[:7]
        dt.date.fromisoformat(month + "-01")
        region = text(r.get("region") or r.get("fuelTypeId")) or "US"
        name = text(r.get("regionDescription") or r.get("region-name") or r.get("regionName") or r.get("fuelTypeDescription")) or region
        if route == "production-by-region":   # keyed by region and fuel type, both
            fuel = text(r.get("fuelTypeId"))
            if not fuel or not text(r.get("region")):
                raise RuntimeError(f"{route}: a record without a region or a fuel type: {r}")
            region, name = f"{region}:{fuel}", f"{region}, {text(r.get('fuelTypeDescription')) or fuel}"
        for col, variable, units in ROUTES[route]:
            v = pd.to_numeric(r.get(col), errors="coerce")
            if pd.isna(v):
                continue
            u = text(r.get(f"{col}-units")).lower()
            if u not in units:
                raise RuntimeError(f"{route} {col}: a unit not in the map: {r.get(col + '-units')!r}")
            unit, factor = units[u]
            out.append(dict(entity=f"eia_wood_pellets:{SHORT[route]}:{region}", variable=variable, ts_utc=f"{month}-01T00:00:00Z",
                            value=float(v) * factor, unit=unit, freq="P1M", geo="US", market="", node=name, source=SOURCE,
                            source_url=url, retrieved_at=retrieved, vintage=""))
    t = pd.DataFrame(out)
    if len(t) and t.duplicated(["entity", "variable", "ts_utc"]).any():
        raise RuntimeError(f"{route}: an (entity, variable, ts_utc) is given twice")
    return t


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
# the report's file, table by table: its heading rows, and (column, entity, variable, unit) of each figure taken
_T, _C = "quantity (tons)", "cost (USD per ton)"
REPORT_TABLES = {
    "table2": ([["Region", "Month", "Number of facilities", "Capacity (tons per year)", "Number of FTE employees"]],
               [(2, "capacity:{}", "facilities", "count"), (4, "capacity:{}", "fte_employees", "count")]),
    "table3": ([["Month"] + [n for n in ("Roundwood/pulpwood", "Sawmill residuals", "Wood product manufacturing residuals", "Other residuals") for _ in (0, 1)],
                ["Month"] + [_T, _C] * 4],
               [(2, "feedstocks:RP", "feedstock_cost", "USD/short_ton"), (4, "feedstocks:SR", "feedstock_cost", "USD/short_ton"),
                (6, "feedstocks:WPMR", "feedstock_cost", "USD/short_ton"), (8, "feedstocks:OR", "feedstock_cost", "USD/short_ton")]),
    "table4": ([["Region", "Month", "Wood pellets, premium/standard", "Wood pellets, utility"]],
               [(2, "production:{}:WPPS", "production", "short_ton"), (3, "production:{}:WPU", "production", "short_ton")]),
    "table7": ([["Region", "Month", "Quantity (tons)", "Average price (USD per ton)"]], [(3, "sales:{}", "domestic_price", "USD/short_ton")]),
    "table8": ([["Month", "Quantity (tons)", "Average price (USD per ton)"]],
               [(1, "export:US", "export_quantity", "short_ton"), (2, "export:US", "export_price", "USD/short_ton")]),
}
REGIONS = {"east": "EAST", "south": "SOUTH", "west": "WEST", "us_total": "US-TOTAL"}


def frame(rows_, nodes):
    out = [dict(r, freq="P1M", geo="US", market="", node=nodes.get(r["entity"], "US" if r["entity"].endswith(":US") else r["entity"].rsplit(":", 1)[-1]), source=REPORT)
           for r in rows_]
    t = pd.DataFrame(out, columns=ip.SERIES_COLS)
    if t.duplicated(["entity", "variable", "ts_utc"]).any():
        raise RuntimeError("the report gives an (entity, variable, ts_utc) twice")
    return t


def report_rows(content, base, nodes):
    """The figures of the report's file (densified_biomass_data.json), one row each. W is withheld: no row. N/A is EIA's "no
    production": a zero, as the API writes it."""
    j = json.loads(content.decode("utf-8-sig"))
    year = text(j["report_year"])
    if not re.fullmatch(r"20\d{2}", year):
        raise RuntimeError(f"the report's year is not as read: {year!r}")
    out = []
    for table, (head, cols) in REPORT_TABLES.items():
        got = [[text(c) for c in h] for h in j[table]["table_header"]]
        if got != head:
            raise RuntimeError(f"the report's {table}: the headings are not as read: {got}")
        body = j[table]["table_body"]
        for region, lines in (body.items() if isinstance(body, dict) else [("", body)]):
            if region and region not in REGIONS:
                raise RuntimeError(f"the report's {table}: a region not as read: {region!r}")
            for line in lines:
                month = f"{year}-{MONTHS.index(text(line[1 if region else 0])) + 1:02d}"
                for c, ent, variable, unit in cols:
                    v = text(line[c]).replace(",", "")
                    if v == "W" or (v == "N/A" and variable != "production"):
                        continue
                    out.append(dict(base, entity="eia_wood_pellets:" + ent.format(REGIONS.get(region)), variable=variable,
                                    ts_utc=f"{month}-01T00:00:00Z", value=0.0 if v == "N/A" else float(v), unit=unit))
    return frame(out, nodes)


def highlight_rows(content, month, base, log=print):
    """A month's export quantity and price from the highlights of its page: the tons to 0.01 million, as first published.
    A sentence that names the month with another year (February 2019's page says "Exports in February 2018") is taken only
    when it adds up, with the page's domestic sales, to all the tons the page says were sold in the month."""
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", content.decode("utf-8", "replace")))
    word, year = MONTHS[int(month[5:]) - 1], month[:4]
    if f"Highlights for {word} {year}" not in t:
        raise RuntimeError(f"the page of {month} does not head its highlights {word} {year}")
    t = t[t.index(f"Highlights for {word} {year}"):]
    exports = set(re.findall(rf"Exports in {word} (20\d\d) were (\d+\.\d\d) million tons and averaged \$(\d+\.\d\d) per ton", t))
    home = set(re.findall(rf"Domestic sales of densified biomass fuel in {word} {year} were (\d+\.\d\d) million tons", t))
    sold = set(re.findall(r"and sold (\d+\.\d\d) million tons", t))
    if len(exports) != 1 or len(home) != 1 or len(sold) != 1:
        raise RuntimeError(f"the page of {month}: its sales are not as read: {sorted(exports)}, {sorted(home)}, {sorted(sold)}")
    (named, tons, price), = exports
    off = round(float(tons) + float(*home) - float(*sold), 2)
    if named != year and abs(off) > 0.01:
        raise RuntimeError(f"the page of {month} gives the exports of {word} {named}, and they do not add up to the month's sales")
    if named != year or abs(off) > 0.01:
        log(f"  {month}: the page names {word} {named} in its sentence on exports; exports and domestic sales are {off:+.2f} million tons from all it says were sold")
    out = [("export_quantity", round(float(tons) * 1e6), "short_ton"), ("export_price", float(price), "USD/short_ton")]
    return frame([dict(base, entity="eia_wood_pellets:export:US", variable=v, ts_utc=f"{month}-01T00:00:00Z", value=float(x), unit=u) for v, x, u in out], {})


def released(content, month):
    """The page's release date as the row's vintage, or "" (October 2019's page prints a date before the month it reports)."""
    day = re.search(r'id="release_date">\s*([A-Z][a-z]+ \d{1,2}, 20\d\d)', content.decode("utf-8", "replace"))
    day = f"{dt.datetime.strptime(day.group(1), '%B %d, %Y'):%Y-%m-%d}" if day else ""
    return f"{day}T00:00:00Z" if day[:7] > month else ""


def missing(s):
    """The months between export_quantity's first and last with no record."""
    have = {t[:7] for t in s.loc[s["variable"] == "export_quantity", "ts_utc"]}
    return [m for m in pd.period_range(min(have), max(have), freq="M").astype(str) if m not in have] if have else []


def only(t, test):
    """The rows of t whose (entity, variable, ts_utc) passes the test."""
    keys = t[["entity", "variable", "ts_utc"]].itertuples(index=False, name=None)
    return t[pd.Series([bool(test(k)) for k in keys], index=t.index, dtype=bool)]


def from_report(s, old, log, offline=False, fresh=False):
    """(rows the API does not hold, notes): from the report's file, from the page of each month without an export record, and
    from what the table already held of either."""
    def get(url, fresh_):
        content, rec = ip.fetch_raw(CONNECTOR, url, log, offline=offline, fresh=fresh_, pause=PAUSE, timeout=120, headers=UA)
        return content, dict(source_url=url, retrieved_at=rec.get("retrieved_at") or "", vintage=ip.vintage_of(rec))

    key = ["entity", "variable", "ts_utc"]
    api = s.set_index(key)["value"]
    last = s.groupby(["entity", "variable"])["ts_utc"].max()
    content, base = get(REPORT_FILE, True)
    rep = report_rows(content, base, dict(zip(s["entity"], s["node"])))
    here = only(rep, lambda k: k in api.index)
    moved = [((e, v, m), x, api[(e, v, m)]) for e, v, m, x in here[key + ["value"]].itertuples(index=False, name=None) if abs(x - api[(e, v, m)]) > 1e-6]
    for k, v, a in moved:
        log(f"  {' '.join(k)}: the report gives {v:g}, the API {a:g}; the API's stands")
    # later than the API's last month of the same route: a figure withheld from the API's months is not filled from the report
    route_last = {}
    for (e, _), m in last.items():
        r = e.split(":")[1]
        route_last[r] = max(route_last.get(r, ""), m)
    new = [only(rep, lambda k: k[2] > route_last.get(k[0].split(":")[1], ""))]
    old = only(old[old["source"] == REPORT], lambda k: k not in api.index)
    held = {t[:7] for t in old.loc[old["variable"] == "export_quantity", "ts_utc"]}
    for m in missing(s):
        if fresh or m not in held:
            content, base = get(f"{PAGE}?year={m[:4]}&month={m[5:]}", fresh)
            new.append(highlight_rows(content, m, dict(base, vintage=released(content, m)), log))
    new = pd.concat([f for f in new if len(f)], ignore_index=True) if any(len(f) for f in new) else rep.iloc[:0]
    now = set(new[key].itertuples(index=False, name=None))
    old = only(old, lambda k: k not in now)
    out = pd.concat([f[ip.SERIES_COLS] for f in (new, old) if len(f)], ignore_index=True) if len(new) or len(old) else new
    return out.assign(value=pd.to_numeric(out["value"])), (len(here), len(moved), max(rep["ts_utc"])[:7])


def gap_note(s):
    """The months between export_quantity's first and last that EIA lists no record for, in words."""
    have = {t[:7] for t in s.loc[s["variable"] == "export_quantity", "ts_utc"]}
    if not have:
        raise RuntimeError("no export quantity read")
    miss = [m for m in pd.period_range(min(have), max(have), freq="M").astype(str) if m not in have]
    return f"EIA lists no export quantity for {len(miss)} month{'s' if len(miss) > 1 else ''} ({', '.join(miss)})." if miss else "No month is missing."


def main(argv=None):
    ap = argparse.ArgumentParser(description="EIA's densified biomass (wood pellets): prices, tonnage, plants and employees, a month")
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

    def get(route, params):
        url = requests.Request("GET", API + route + "/data/", params=params).prepare().url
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
        if ip.paused(CONNECTOR) or ip.paused_host(HOST) or ip.paused_host("api.eia.gov"):
            raise RuntimeError(f"{HOST} is paused (warehouse/metadata/paused_sources.csv): no request made")
        key = ip.load_key("EIA_API_KEY", log)
        if not key:
            raise RuntimeError("EIA_API_KEY is not set (.env or the environment)")
        retrieved = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        frames, counts = [], {}
        for route, cols in ROUTES.items():
            offset, total = 0, None
            while True:
                body, url = get(route, {"api_key": key, "frequency": "monthly", "data[]": [c for c, _, _ in cols], "start": FIRST,
                                        "length": 5000, "offset": offset, "sort[0][column]": "period", "sort[0][direction]": "asc"})
                resp = body["response"]
                total = int(resp["total"])
                frames.append(rows(route, resp["data"], url.split("&length")[0], retrieved))
                offset += len(resp["data"])
                if offset >= total or len(resp["data"]) < 5000:
                    break
            if offset != total:
                raise RuntimeError(f"{route}: {offset:,} records read of the {total:,} EIA counts")
            counts[route] = total
        s = pd.concat([f for f in frames if len(f)], ignore_index=True)
        if s.duplicated(["entity", "variable", "ts_utc"]).any():
            raise RuntimeError("a row on two pages")
        s = s[ip.SERIES_COLS]
        api_gap, api_to = gap_note(s), s["ts_utc"].max()[:7]
        path = os.path.join(ip.OUT_DIR, NAME + ".csv")
        old = ip.read_series(path) if os.path.exists(path) else pd.DataFrame(columns=ip.SERIES_COLS)
        more, (both, moved, report_to) = from_report(s, old, log, offline=args.offline, fresh=args.fresh)
        if len(more):
            s = pd.concat([s, more], ignore_index=True)
        if s.duplicated(["entity", "variable", "ts_utc"]).any():
            raise RuntimeError("a month from the API and from the report both")
        rounded = more[more["source_url"].str.contains("?year=", regex=False) & (more["variable"] == "export_quantity")]
        later = more[~more["source_url"].str.contains("?year=", regex=False)]
        span = f"{s['ts_utc'].min()[:7]} to {s['ts_utc'].max()[:7]}"
        header = [
            "Energy Research Warehouse (ERW): EIA, densified biomass (wood pellets): domestic and export prices, export and production tonnage, plants and employees, a month (session 558; tonnage session 31002; the months the API lacks session 31014)",
            "Shape: series (docs/datastandard.md v0). entity eia_wood_pellets:<sales|export|capacity|feedstocks>:<region or fuel type> or eia_wood_pellets:production:<region>:<fuel type>; variable domestic_price or export_price (USD/short_ton), "
            "facilities or fte_employees (count), feedstock_cost (USD/short_ton, by fuel type), export_quantity and production (short_ton); ts_utc the month's first day; freq P1M; node EIA's region or fuel name.",
            "export_quantity: the tons of densified biomass fuel U.S. manufacturers report on Form EIA-63C as the month's export sales, the same sales export_price "
            "averages; a producers' survey, not a customs count of cargoes. " + api_gap.replace("EIA lists", "EIA's API lists") + " EIA's tons are short tons (2,000 lb).",
            f"From the report's own pages (source {REPORT}): {len(later)} rows of the months after the API's last, {api_to}, to {report_to}, from {REPORT_FILE}; "
            f"and the export quantity and price of {len(rounded)} months the API lacks" + (f" ({rounded.ts_utc.min()[:7]} to {rounded.ts_utc.max()[:7]})" if len(rounded) else "")
            + ", from the highlights of each month's page: quantities ROUNDED by EIA to 0.01 million tons, quantity and price as first published (docs/methods/eia_wood_pellets_monthly.md names two slips in those pages). "
            f"In the {both} figures the API and the report's file both hold, {moved} differ; the API's stands.",
            "production: tons made in the month, by region and fuel type (WPU wood pellets utility, WPPS wood pellets premium and standard, CBL compressed bricks and logs); "
            "a zero is EIA's own; US-TOTAL holds the regions, so a sum takes one level. EIA gives no all-fuels total. Not taken: domestic sales, feedstock, inventory and capacity in tons.",
            f"A figure EIA withholds has no row; nothing is filled. Months {span}; records of EIA's: " + ", ".join(f"{k} {v:,}" for k, v in counts.items()) + ".",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/eia_wood_pellets.py; {asked[0]} requests of {CEILING}",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
            f"Source: {SOURCE} U.S. Energy Information Administration, Monthly Densified Biomass Fuel Report (API v2, routes densified-biomass/sales-and-price-by-region, export-sales-and-price, production-by-region, capacity-by-region, feedstocks-and-cost), {PAGE}",
            f"  access: {API}<route>/data/?frequency=monthly&data[]=<column>&start={FIRST}",
            f"Source: {REPORT} the same report's own page and the page of each month, {PAGE}",
            'License: public (a work of the U.S. government; cite "U.S. Energy Information Administration, Monthly Densified Biomass Fuel Report").',
        ]
        ip.write_snapshot(s, NAME, header, log, ip.SERIES_COLS)
        if not args.out_dir:
            ip.update_sources([dict(source=SOURCE, publisher="U.S. Energy Information Administration (EIA)",
                                    report="Monthly Densified Biomass Fuel Report (API v2)", report_url=PAGE, document_list=API,
                                    license="public", tables=[NAME]),
                               dict(source=REPORT, publisher="U.S. Energy Information Administration (EIA)",
                                    report="Monthly Densified Biomass Fuel Report (the report's own pages)", report_url=PAGE, document_list=PAGE,
                                    license="public", tables=[NAME])])
        results.append(dict(table=NAME, market="all", status="ok", detail=f"{len(s):,} rows"))
        print(f"{NAME}: {len(s):,} rows, {s['entity'].nunique()} series, {span}; {asked[0]} requests")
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
