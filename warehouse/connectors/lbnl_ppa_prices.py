#!/usr/bin/env python3
"""Berkeley Lab's power purchase agreement prices, one row a PPA: each wind and utility-scale solar PPA's execution date,
contract capacity, term, region and levelized price, as Lawrence Berkeley National Laboratory's report data files give
them (session 915, chain 051: the price a buyer signs for, which the ERW held nowhere).

Energy Research Warehouse (ERW) connector. One events table, warehouse/output/lbnl_ppa_prices.csv, from two LBNL data
files, each the newest edition's. An edition has a page and a file name of its own, so each run finds it on the page where
LBNL's publications server lists a report's editions (session 30103: the solar half stood at the 2025 edition's address):

    the land-based wind report's data file: sheet "Wind PPAs by Plant"
        https://eta-publications.lbl.gov/research-areas/land-based-wind-market-report
    the utility-scale solar report's data file: sheet "PPA Price by Project (PV only)"
        https://eta-publications.lbl.gov/research-areas/utility-scale-solar

    event_id     lbnl_ppa:<wind|solar>:<12 hex of the row's date, MW, term, region and price>, with -2, -3 for a second
                 identical row (LBNL names no project)
    event_date   the PPA's execution date; event_type ppa; mw the contract capacity (MW); price the PPA price levelized
                 over its term (USD/MWh in real dollars of x_dollar_year, the year each sheet names); currency USD
    x_*          the technology, term (years), region (CAISO, West (non-ISO), MISO, SPP, ERCOT, PJM, NYISO, ISO-NE,
                 Southeast (non-ISO), Hawaii) and LBNL's consolidated region, the price's unit and dollar year

LBNL levelizes each contract's price over its full term after escalation and time-of-delivery factors, in real dollars.
Each edition restates every price in its own dollars (solar: 2024 in the 2025 edition, 2025 in the 2026 edition), and the
2026 edition levelizes solar prices at a weighted average cost of capital where the one before used a 4 percent real rate;
the header quotes the solar sheet's own note. An event_id holds the price, so a solar PPA's id is its edition's. The solar
dollar year is the one its averages name (the 2025 edition's note named 2023, its averages and the report 2024). Solar PPAs
here are PV only, without PV+battery. A heading not as read, a row with no region or two, or a price not a number stops the
run. Nothing is filled.

    python warehouse/connectors/lbnl_ppa_prices.py [--offline]

Ceiling: four requests (the two lists, asked at each run, and the two workbooks; saved in warehouse/raw/lbnl_ppa_prices/ and
reused). eta-publications.lbl.gov's robots file allows these paths (session 253; read again by session 915). License:
CC BY 4.0, as each file's own copyright notice states ("This work is openly licensed via CC BY 4.0"); cite Berkeley Lab.
"""

import argparse
import datetime as dt
import hashlib
import html
import io
import os
import re
import sys
import traceback

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_prices as ip  # noqa: E402

NAME = "lbnl_ppa_prices"
CONNECTOR = "lbnl_ppa_prices"
SOURCE = "lbnl:ppa_prices"
HOST = "https://eta-publications.lbl.gov"
UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-connector/0.1; +https://github.com/SamuelEnrique/erw)"}
FILES = {  # the page that lists the report's editions, the words of its titles, the sheet read here
    "wind": (HOST + "/research-areas/land-based-wind-market-report", "Land-Based Wind", "Wind PPAs by Plant"),
    "solar": (HOST + "/research-areas/utility-scale-solar", "Utility-Scale Solar", "PPA Price by Project (PV only)"),
}
READERS = ("lbnl_ppa_prices", "lbnl_solar_projects", "lbnl_hybrid_ppa_prices")  # they read one solar data file: a copy any of them saved serves all
REGIONS = ["CAISO", "West (non-ISO)", "MISO", "SPP", "ERCOT", "PJM", "NYISO", "ISO-NE", "Southeast (non-ISO)", "Hawaii"]
EVENT_COLS = ["event_id", "event_date", "event_type", "parties", "entity_ids", "mw", "price", "currency", "status",
              "source", "source_url", "retrieved_at"]
X_COLS = ["x_technology", "x_term_years", "x_region", "x_macro_region", "x_price_unit", "x_dollar_year"]


def text(v):
    return "" if v is None or (isinstance(v, float) and pd.isna(v)) else re.sub(r"\s+", " ", str(v)).strip()


def num(v):
    x = pd.to_numeric(v, errors="coerce")
    return None if pd.isna(x) else float(x)


def editions(page_html, words):
    """{year: (title, page, data file)} of a report's editions, from the page that lists them: each publication whose title
    has the report's words and a year, with the first workbook linked after it. An edition with no workbook yet is left out."""
    out, here = {}, None
    for href, inside in re.findall(r'<a [^>]*?href="([^"]+)"[^>]*>(.*?)</a>', page_html, re.S):
        url = href if href.startswith("http") else HOST + href
        if "/publications/" in href:
            title = text(html.unescape(re.sub(r"<[^>]+>", "", inside)))
            year = re.search(r"\b20\d\d\b", title)
            here = (int(year.group()), title, url) if year and words.lower() in title.lower() else None
        elif here and url.startswith(HOST) and re.search(r"\.xls[xm]$", url):
            if out.setdefault(here[0], here[1:] + (url,)) != here[1:] + (url,):
                raise RuntimeError(f"the page lists two data files of {here[0]}: {out[here[0]][2]} and {url}")
            here = None
    if not out:
        raise RuntimeError(f"the page lists no edition of {words} with a data file")
    return out


def data_file(tech, connector, log, offline=False):
    """The newest edition's data file: (its bytes, its raw record, every edition by year, the newest's year). The list is asked at each run;
    the workbook only where none of the READERS saved it, or, under the nightly refresh, where the publisher has a newer one."""
    def fetch(url, **kw):
        holder = next((c for c in READERS if ip.raw_saved(c, url)), connector)
        return ip.fetch_raw(holder, url, log, offline=offline, headers=UA, **kw)
    listing, words, _ = FILES[tech]
    listed = editions(fetch(listing, fresh=True)[0].decode("utf-8", errors="replace"), words)
    newest = max(listed)
    content, rec = fetch(listed[newest][2], timeout=600)
    if content[:2] != b"PK":
        raise RuntimeError(f"{listed[newest][2]} is not a workbook")
    return content, rec, listed, newest


def head_row(frame):
    for i in range(min(60, len(frame))):
        if text(frame.iloc[i, 0]) == "PPA Execution Date":
            return i
    raise RuntimeError("no 'PPA Execution Date' heading in the sheet's first 60 rows")


def dollar_year(frame, tech):
    """The year of the sheet's real dollars: the wind price column's heading, the heading of the solar sheet's averages."""
    cells = [text(v) for v in frame.iloc[head_row(frame)]] if tech == "wind" else [text(v) for v in frame.to_numpy().ravel()]
    years = {m.group(1) for m in (re.fullmatch(r"Real (20\d\d)\$/MWh" if tech == "wind" else r"(20\d\d) \$/MWh", c) for c in cells) if m}
    if len(years) != 1:
        raise RuntimeError(f"the {tech} sheet names {len(years)} dollar years, not one: {sorted(years)}")
    return years.pop()


def note(frame):
    """The sheet's own note on how its prices are made, or ""."""
    return next((c for c in (text(v) for v in frame.iloc[:head_row(frame), 0]) if re.match(r"Notes?: Prices", c)), "")


def wind_rows(frame):
    h = head_row(frame)
    want = ["PPA Execution Date", "Capacity (MW)", "Term (years)", "Region", "Macro Region"]
    head = [text(v) for v in frame.iloc[h]]
    if head[:5] != want or not re.fullmatch(r"Real 20\d\d\$/MWh", head[5]):
        raise RuntimeError(f"the wind sheet's headings are not as read: {head[:6]}")
    out = []
    for _, r in frame.iloc[h + 1:].iterrows():
        d = pd.to_datetime(r.iloc[0], errors="coerce")
        if pd.isna(d):
            continue
        region, macro, price = text(r.iloc[3]), text(r.iloc[4]), num(r.iloc[5])
        if region not in REGIONS or price is None:
            raise RuntimeError(f"a wind row not as read: {[text(v) for v in r.iloc[:6]]}")
        out.append(("wind", d, num(r.iloc[1]), num(r.iloc[2]), region, macro, price))
    return out


def solar_rows(frame):
    h = head_row(frame)
    head = [text(v) for v in frame.iloc[h]]
    if head[:3] != ["PPA Execution Date", "Capacity (MW)", "Term (years)"] or head[3:13] != REGIONS:
        raise RuntimeError(f"the solar sheet's headings are not as read: {head[:13]}")
    macros = {c: head[c] for c in range(14, 19)}
    if list(macros.values()) != ["Hawaii", "West", "Central", "Northeast", "Southeast"]:
        raise RuntimeError(f"the solar sheet's consolidated regions are not as read: {list(macros.values())}")
    out = []
    for _, r in frame.iloc[h + 1:].iterrows():
        d = pd.to_datetime(r.iloc[0], errors="coerce")
        if pd.isna(d):
            continue
        hits = [(REGIONS[c - 3], num(r.iloc[c])) for c in range(3, 13) if num(r.iloc[c]) is not None]
        mac = [macros[c] for c in macros if num(r.iloc[c]) is not None]
        if len(hits) != 1 or len(mac) != 1:
            raise RuntimeError(f"a solar row with {len(hits)} regions and {len(mac)} consolidated regions: {[text(v) for v in r.iloc[:19]]}")
        out.append(("solar", d, num(r.iloc[1]), num(r.iloc[2]), hits[0][0], mac[0], hits[0][1]))
    return out


def events(rows, urls, retrieved, years):
    out, seen = [], {}
    for tech, d, mw, term, region, macro, price in rows:
        key = f"{tech}|{d:%Y-%m-%d}|{mw}|{term}|{region}|{price:.6f}"
        h = hashlib.sha1(key.encode()).hexdigest()[:12]
        seen[h] = seen.get(h, 0) + 1
        eid = f"lbnl_ppa:{tech}:{h}" + (f"-{seen[h]}" if seen[h] > 1 else "")
        out.append(dict(event_id=eid, event_date=f"{d:%Y-%m-%d}", event_type="ppa", parties="", entity_ids="",
                        mw="" if mw is None else mw, price=round(price, 4), currency="USD", status="", source=SOURCE,
                        source_url=urls[tech], retrieved_at=retrieved[tech], x_technology=tech,
                        x_term_years="" if term is None else int(term) if float(term).is_integer() else term,
                        x_region=region, x_macro_region=macro, x_price_unit=f"USD/MWh, levelized, real {years[tech]} dollars",
                        x_dollar_year=years[tech]))
    t = pd.DataFrame(out)
    if t.event_id.duplicated().any():
        raise RuntimeError("an event_id given twice")
    return t.sort_values(["x_technology", "event_date", "event_id"]).reset_index(drop=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Berkeley Lab's wind and solar PPA prices, one row a PPA")
    ap.add_argument("--offline", action="store_true", help="the saved pages and workbooks only, no request")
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
        rows, urls, retrieved, years, titles, got, said = [], {}, {}, {}, {}, [], ""
        for tech, (_, _, sheet) in FILES.items():
            content, rec, listed, newest = data_file(tech, CONNECTOR, log, args.offline)
            titles[tech], _, url = listed[newest]
            frame = pd.read_excel(io.BytesIO(content), sheet_name=sheet, header=None)
            got_rows = wind_rows(frame) if tech == "wind" else solar_rows(frame)
            years[tech] = dollar_year(frame, tech)
            said = note(frame) if tech == "solar" else said
            log(f"{tech}: {len(got_rows):,} PPAs in {years[tech]} dollars from {titles[tech]}, {url}")
            rows += got_rows
            urls[tech], retrieved[tech] = url, rec.get("retrieved_at") or ""
            got.append(f"{titles[tech]}, sheet '{sheet}': {url} (retrieved {retrieved[tech]})")
        t = events(rows, urls, retrieved, years)
        n = t.x_technology.value_counts().to_dict()
        span = {k: f"{g.event_date.min()[:4]} to {g.event_date.max()[:4]}" for k, g in t.groupby("x_technology")}
        header = [
            "Energy Research Warehouse (ERW): Berkeley Lab, wind and utility-scale solar PPA prices, one row a power purchase agreement (session 915)",
            "Shape: events (docs/datastandard.md v0). event_id lbnl_ppa:<wind|solar>:<12 hex of the row's fields> (LBNL names no project); event_date the PPA's "
            "execution date; event_type ppa; mw the contract capacity; price the PPA's price levelized over its term, in USD/MWh of real dollars of "
            f"x_dollar_year (wind {years['wind']}, solar {years['solar']}: the year each sheet names, which moves with the edition); x_region the region, "
            "x_macro_region LBNL's consolidated region (wind: West, Central, East; solar: Hawaii, West, Central, Northeast, Southeast).",
            f"Wind {n.get('wind', 0):,} PPAs ({span.get('wind', '')}), solar PV {n.get('solar', 0):,} ({span.get('solar', '')}; PV only, no PV+battery). "
            f"The solar sheet's own note: '{said}' Values as LBNL gives them; nothing is filled.",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/lbnl_ppa_prices.py",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
            f"Source: {SOURCE} Lawrence Berkeley National Laboratory, {titles['wind']} and {titles['solar']}, "
            f"{FILES['wind'][0]} and {FILES['solar'][0]}",
            "  access: " + "; ".join(got),
            "License: CC BY 4.0, as each data file's copyright notice states (Copyright The Regents of the University of California, through Lawrence "
            "Berkeley National Laboratory); cite Berkeley Lab and the report.",
        ]
        ip.write_snapshot(t, NAME, header, log, cols=EVENT_COLS + X_COLS)
        if not args.out_dir:
            ip.update_sources([dict(source=SOURCE, publisher="Lawrence Berkeley National Laboratory (Berkeley Lab)",
                                    report="Land-Based Wind Energy Technology Data Update; Utility-Scale Solar Data Update (PPA prices)",
                                    report_url=FILES["wind"][0], document_list=FILES["solar"][0], license="public", tables=[NAME])])
        results.append(dict(table=NAME, market="all", status="ok", detail=f"{len(t):,} PPAs"))
        print(f"{NAME}: {len(t):,} PPAs ({n})")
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
