#!/usr/bin/env python3
"""EIA's Annual Coal Distribution Report: U.S. domestic coal shipped from each coal-origin state (or region of one) to
each destination state, by consuming sector and transportation mode, a quarter (session 957, chain 054: where the coal
the ERW's plants burn comes from, beside eia_coal_production_annual and eia_coal_receipts_annual).

Energy Research Warehouse (ERW) connector. One series table, warehouse/output/eia_coal_distribution_quarterly.csv, from
the report's "Domestic distribution by origin state" workbook (o_<yy>state.xlsx), the latest year the page links, and,
for the quarters after that year, from the Quarterly Coal Distribution Report's workbooks (session 30103), the same flows in
the same columns, which EIA calls preliminary:

    https://www.eia.gov/coal/distribution/annual/
    https://www.eia.gov/coal/distribution/quarterly/   (xls/q<n>_origin.xlsx, the quarters the page shows)

    entity     eia_coal_flow:<origin>:<destination>:<consumer type>:<mode>, each a slug of EIA's words; the origin is EIA's
               coal-origin state or region (Kentucky (East), West Virginia (Southern), Pennsylvania (Anthracite) ...);
               "U.S. (All States)" is EIA's total level: a sum takes one level
    variable   shipments; unit short_ton; ts_utc the quarter's first day; freq P3M; geo US-<destination state>, US for the
               U.S. rows
    x_*        the origin, destination, consumer type and mode as EIA writes them; x_status preliminary for a quarter of
               the quarterly report, empty for a final one (the annual report)

Each report holds its own year only. A quarter that neither gives any more stays as it is held, with the retrieved_at and
vintage it was read with; one that either still gives is today's edition whole, so that a final quarter takes the place of
its preliminary one and no flow revised away stays. EIA ended the annual report with its 2025 edition (its page, 18
December 2026: "we will no longer publish the Annual Coal Distribution Report"), so a later quarter may stay preliminary.
A quarterly workbook's address holds no year: the year is read inside it, and a quarter of a year the annual report has
made final is passed over.

The destination workbook (d_<yy>state.xlsx, q<n>_destination.xlsx) holds the same rows in another order; it is read and
must agree row for row, or the run stops. A heading not as read or a key given twice stops the run; nothing is filled.

    python warehouse/connectors/eia_coal_distribution.py [--offline]

Ceiling: twelve requests (the two pages, the year's two workbooks and two for each quarter shown, saved in
warehouse/raw/eia_coal_distribution/ and reused offline). EIA's robots file allows /coal/distribution/. License: public
(EIA, record 1 of license_reads.csv).
"""

import argparse
import datetime as dt
import io
import os
import re
import sys
import traceback
import urllib.parse

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_prices as ip  # noqa: E402

NAME = "eia_coal_distribution_quarterly"
CONNECTOR = "eia_coal_distribution"
SOURCE = "eia:coal_distribution"
PAGE = "https://www.eia.gov/coal/distribution/annual/"
QUARTERLY = "https://www.eia.gov/coal/distribution/quarterly/"
UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-connector/0.1; +https://github.com/SamuelEnrique/erw)"}
VOL = "Coal Volume (short tons)"
O_HEAD = ["Year", "Quarter", "Origin State", "Destination State", "Consumer Type", "Transportation Mode", VOL]
D_HEAD = ["Year", "Quarter", "Destination State", "Origin State", "Consumer Type", "Transportation Mode", VOL]
KEY = ["Year", "Quarter", "Origin State", "Destination State", "Consumer Type", "Transportation Mode"]
STATES = {"Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR", "California": "CA", "Colorado": "CO", "Connecticut": "CT",
          "Delaware": "DE", "Florida": "FL", "Georgia": "GA", "Hawaii": "HI", "Idaho": "ID", "Illinois": "IL", "Indiana": "IN", "Iowa": "IA",
          "Kansas": "KS", "Kentucky": "KY", "Louisiana": "LA", "Maine": "ME", "Maryland": "MD", "Massachusetts": "MA", "Michigan": "MI",
          "Minnesota": "MN", "Mississippi": "MS", "Missouri": "MO", "Montana": "MT", "Nebraska": "NE", "Nevada": "NV", "New Hampshire": "NH",
          "New Jersey": "NJ", "New Mexico": "NM", "New York": "NY", "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH", "Oklahoma": "OK",
          "Oregon": "OR", "Pennsylvania": "PA", "Rhode Island": "RI", "South Carolina": "SC", "South Dakota": "SD", "Tennessee": "TN",
          "Texas": "TX", "Utah": "UT", "Vermont": "VT", "Virginia": "VA", "Washington": "WA", "West Virginia": "WV", "Wisconsin": "WI",
          "Wyoming": "WY", "U.S. (All States)": "US"}
X_COLS = ["x_origin", "x_destination", "x_consumer_type", "x_mode", "x_status"]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "_", str(s).lower()).strip("_")


def workbooks(page):
    """The two workbooks' addresses as the page links them (the latest year only)."""
    links = sorted(set(re.findall(r'href="(xls/[od]_(\d\d)state\.xlsx)"', page)))
    years = sorted({y for _, y in links})
    if not years:
        raise RuntimeError("the page links no origin or destination workbook")
    y = years[-1]
    o = [l for l, yy in links if yy == y and "/o_" in l]
    d = [l for l, yy in links if yy == y and "/d_" in l]
    if len(o) != 1 or len(d) != 1:
        raise RuntimeError(f"the page's workbooks for 20{y} are not one of each: {links}")
    return PAGE + o[0], PAGE + d[0]


def quarter_workbooks(page):
    """[(quarter, origin workbook, destination workbook)] as the quarterly page shows them. EIA keeps the quarters still to
    come in an HTML comment, whose addresses lead elsewhere: they are not shown, so not asked for."""
    shown = re.sub(r"<!--.*?-->", "", page, flags=re.S)
    links = {(int(q), kind): urllib.parse.urljoin(QUARTERLY, link)
             for link, q, kind in re.findall(r'href="([^"]*xls/q([1-4])_(origin|destination)\.xlsx)"', shown)}
    quarters = sorted({q for q, _ in links})
    if not quarters or len(links) != 2 * len(quarters):
        raise RuntimeError(f"the quarterly page does not show an origin and a destination workbook for each quarter: {sorted(links)}")
    return [(q, links[q, "origin"], links[q, "destination"]) for q in quarters]


def year_of(o, quarter):
    """The year of a quarterly workbook, read inside it: every row must be of that one year and of the quarter in its name."""
    if list(o.columns) != O_HEAD:
        raise RuntimeError(f"headings not as read: {list(o.columns)}")
    held = sorted({(int(y), int(q)) for y, q in zip(o["Year"], o["Quarter"])})
    if len(held) != 1 or held[0][1] != quarter:
        raise RuntimeError(f"the workbook of quarter {quarter} holds {held}")
    return held[0][0]


def build(o, d, base):
    if list(o.columns) != O_HEAD or list(d.columns) != D_HEAD:
        raise RuntimeError(f"headings not as read: {list(o.columns)} / {list(d.columns)}")
    if o.duplicated(KEY).any():
        raise RuntimeError("a flow given twice")
    m = o.merge(d, on=KEY, suffixes=("_o", "_d"), how="outer", indicator=True)
    if (m["_merge"] != "both").any() or (m[VOL + "_o"] != m[VOL + "_d"]).any():
        raise RuntimeError("the origin and destination workbooks do not agree row for row")
    rows = []
    for _, r in o.iterrows():
        dest = str(r["Destination State"]).strip()
        if dest not in STATES:
            raise RuntimeError(f"a destination not in the map: {dest!r}")
        q = int(r["Quarter"])
        if q not in (1, 2, 3, 4):
            raise RuntimeError(f"a quarter not 1 to 4: {q}")
        ts = f"{int(r['Year'])}-{3 * q - 2:02d}-01T00:00:00Z"
        rows.append(dict(base, entity=f"eia_coal_flow:{slug(r['Origin State'])}:{slug(dest)}:{slug(r['Consumer Type'])}:{slug(r['Transportation Mode'])}",
                         variable="shipments", ts_utc=ts, value=float(r[VOL]), unit="short_ton", freq="P3M", geo=f"US-{STATES[dest]}" if STATES[dest] != "US" else "US",
                         market="", node=f"{r['Origin State']} to {dest}, {r['Consumer Type']}, {r['Transportation Mode']}",
                         x_origin=r["Origin State"], x_destination=dest, x_consumer_type=r["Consumer Type"], x_mode=r["Transportation Mode"]))
    return pd.DataFrame(rows)


def read_held(name):
    """The table as held (under a refresh, the copy set beside the run), its text as written; None before a first build."""
    path = os.path.join(ip.OUT_DIR, name + ".csv")
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        skip = 0
        for line in f:
            if not line.startswith("#"):
                break
            skip += 1
    return pd.read_csv(path, skiprows=skip, dtype=str, keep_default_na=False)


def with_held(t, held):
    """(today's rows with the held ones of every quarter today's workbooks do not give, those held ones)."""
    if held is None:
        return t, t.iloc[0:0]
    old = held[~held["ts_utc"].isin(set(t["ts_utc"]))]
    old = old.assign(value=pd.to_numeric(old["value"])).reindex(columns=t.columns, fill_value="")   # x_status: empty where none was written
    return (pd.concat([old, t], ignore_index=True) if len(old) else t), old


def main(argv=None):
    ap = argparse.ArgumentParser(description="EIA's Annual Coal Distribution Report, domestic flows a quarter")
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
        page, _ = ip.fetch_raw(CONNECTOR, PAGE, log, offline=args.offline, fresh=not args.offline, headers=UA, timeout=120)
        o_url, d_url = workbooks(page.decode("utf-8", "replace"))
        oc, rec = ip.fetch_raw(CONNECTOR, o_url, log, offline=args.offline, headers=UA, timeout=300)
        dc, _ = ip.fetch_raw(CONNECTOR, d_url, log, offline=args.offline, headers=UA, timeout=300)
        base = dict(source=SOURCE, source_url=o_url, retrieved_at=rec.get("retrieved_at") or "", vintage=ip.vintage_of(rec), x_status="")
        t = build(pd.read_excel(io.BytesIO(oc)), pd.read_excel(io.BytesIO(dc)), base)
        year = t.ts_utc.str[:4].max()
        us = t[t.x_origin == "U.S. (All States)"].value.sum()
        page, _ = ip.fetch_raw(CONNECTOR, QUARTERLY, log, offline=args.offline, fresh=not args.offline, headers=UA, timeout=120, pause=1)
        parts, later, names, access = [t], [], [], []
        for q, qo_url, qd_url in quarter_workbooks(page.decode("utf-8", "replace")):
            # fresh: the address is the same every year
            oc, qrec = ip.fetch_raw(CONNECTOR, qo_url, log, offline=args.offline, fresh=not args.offline, headers=UA, timeout=300, pause=1)
            o = pd.read_excel(io.BytesIO(oc))
            y = year_of(o, q)
            if y <= int(year):
                log(f"{qo_url}: quarter {q} of {y}, which the annual report has made final: not used")
                continue
            dc, _ = ip.fetch_raw(CONNECTOR, qd_url, log, offline=args.offline, fresh=not args.offline, headers=UA, timeout=300, pause=1)
            p = build(o, pd.read_excel(io.BytesIO(dc)), dict(source=SOURCE, source_url=qo_url, retrieved_at=qrec.get("retrieved_at") or "",
                                                             vintage=ip.vintage_of(qrec), x_status="preliminary"))
            parts.append(p)
            names.append(f"Q{q} {y}")
            later.append(f"{names[-1]} {p[p.x_origin == 'U.S. (All States)'].value.sum() / 1e6:,.1f}")
            access += [qo_url, qd_url]
        cols = ip.SERIES_COLS + X_COLS
        t, kept = with_held(pd.concat(parts, ignore_index=True)[cols], read_held(NAME))
        t = t.sort_values(["entity", "ts_utc"]).reset_index(drop=True)
        header = [
            f"Energy Research Warehouse (ERW): EIA, Annual Coal Distribution Report, U.S. domestic coal shipments by origin, destination state, consuming sector and mode, a quarter, {year}"
            + (f", and the Quarterly Coal Distribution Report, {', '.join(names)}, preliminary" if later else "") + " (session 957)",
            "Shape: series (docs/datastandard.md v0). entity eia_coal_flow:<origin>:<destination>:<consumer type>:<mode>; variable shipments; unit short_ton; "
            "ts_utc the quarter's first day; freq P3M; geo US-<destination state> (US for EIA's U.S. rows); x_* EIA's words. The origin is EIA's "
            "coal-origin state or region; 'U.S. (All States)' is EIA's total level: a sum takes one level. x_status preliminary for a quarter of the "
            "quarterly report, empty for a final one.",
            f"{len(t):,} rows, {t['entity'].nunique():,} flows, {t.ts_utc.min()[:7]} to {t.ts_utc.max()[:7]}; {year}'s domestic distribution {us / 1e6:,.1f} million short tons (the U.S. rows), final"
            + (f"; preliminary, in million short tons: {', '.join(later)}" if later else "") + ". Each destination workbook agrees row for row. Nothing is filled."
            + (f" Kept as held: {len(kept):,} rows of {kept.ts_utc.nunique()} quarters, {kept.ts_utc.min()[:7]} to {kept.ts_utc.max()[:7]}, which neither report gives any "
               "more (each row's retrieved_at and vintage say when it was read)." if len(kept) else ""),
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/eia_coal_distribution.py; {year}'s workbooks retrieved {base['retrieved_at']}, last modified {base['vintage']}",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
            f"Source: {SOURCE} U.S. Energy Information Administration, Annual Coal Distribution Report (domestic distribution by origin and by destination state), {PAGE}"
            + (f", and Quarterly Coal Distribution Report (the same, preliminary), {QUARTERLY}" if later else ""),
            f"  access: {'; '.join([o_url, d_url] + access)}",
            'License: public (a work of the U.S. government; cite "U.S. Energy Information Administration, Annual Coal Distribution Report", or for a '
            'preliminary quarter "Quarterly Coal Distribution Report").',
        ]
        ip.write_snapshot(t, NAME, header, log, cols)
        if not args.out_dir:
            ip.update_sources([dict(source=SOURCE, publisher="U.S. Energy Information Administration (EIA)",
                                    report="Annual Coal Distribution Report (domestic distribution by origin and destination state) and, for the quarters after "
                                           "its last year, Quarterly Coal Distribution Report (the same, preliminary)",
                                    report_url=PAGE, document_list=PAGE, license="public", tables=[NAME])])
        results.append(dict(table=NAME, market="all", status="ok", detail=f"{len(t):,} rows"))
        print(f"{NAME}: {len(t):,} rows, {len(kept):,} of them kept as held; {year} domestic {us / 1e6:,.1f} million short tons; preliminary: {', '.join(later) or 'none'}")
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
