#!/usr/bin/env python3
"""EIA's uranium concentrate made in the U.S., a year from 1949, and the enrichment services U.S. reactor owners and operators
bought, a year, by the country that did the enriching (session 31013). eia_uranium_marketing_annual holds what the same
owners bought by U.S. or foreign origin only; this table names the countries.

Energy Research Warehouse (ERW) connector. One series table, warehouse/output/eia_uranium_supply_annual.csv, from four
files of the U.S. Energy Information Administration (EIA):

    uranium/production/annual/xls/uprodshiptbl3.xlsx    Domestic Uranium Production Report, Table 3: total uranium concentrate
                                                        production, thousand pounds U3O8, from 2011
    totalenergy/data/browser/csv.php?tbl=T08.02         Monthly Energy Review, Table 8.2: domestic concentrate production, million
                                                        pounds to two decimals, from 1949; read here for the years before Table 3
    uranium/marketing/xls/umartable16figure15.xlsx      Uranium Marketing Annual Report, Table 16: enrichment services by country of
                                                        origin, thousand SWU, the latest five years
    uranium/marketing/xls/umartable16figure15.xls       the same table of the 2024 edition (2020 to 2024), which EIA still serves
                                                        under the workbook's older name

    entity    eia_uranium_supply:us; ts_utc the year's 1 January; freq P1Y; geo US (the buyer's or the producer's country);
              node EIA's own row name
    variable  us_production, unit lb (pounds of U3O8);
              enrichment_from_<country> (russia, france, germany, netherlands, united_kingdom, united_states, and any other EIA
              names with a figure), enrichment_foreign_total, enrichment_total, unit SWU (separative work units)

A value EIA withholds ("W", "Withheld") has no row: it is not written as a zero, and the header names each one. Nothing is
filled. Where Table 3 and Table 8.2 hold the same year they must agree to Table 8.2's last digit, and foreign and U.S.
enrichment must add up to EIA's total; a heading, a unit or a mark not as read, or a key given twice, stops the run.

Table 16 holds five years. Where two editions hold the same year the newer one stands. The editions before 2024 are under
/archive/, which EIA's robots file disallows: they are not asked for. A year this table already holds that no edition read now
lists is kept, with its own source and retrieval time.

    python warehouse/connectors/eia_uranium_supply.py [--offline | --fresh]

Ceiling: four requests (the four files, saved in warehouse/raw/eia_uranium_supply/ and reused unless --fresh; the 2024
edition is always reused once saved). EIA's robots file allows the four addresses. License: public (EIA, record 1 of license_reads.csv).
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

NAME = "eia_uranium_supply_annual"
CONNECTOR = "eia_uranium_supply"
HOST = "www.eia.gov"
ENTITY = "eia_uranium_supply:us"
UA = {}      # chain 970: no name is sent; EIA has refused one since 19 December 2026 (eia860m_operating_generators)
PROD, MER, SWU = "eia:uranium_production_annual", "eia:total_energy_table_8_2", "eia:uranium_marketing_table_16"
URLS = {PROD: f"https://{HOST}/uranium/production/annual/xls/uprodshiptbl3.xlsx",
        MER: f"https://{HOST}/totalenergy/data/browser/csv.php?tbl=T08.02",
        SWU: f"https://{HOST}/uranium/marketing/xls/umartable16figure15.xlsx"}
EARLIER = f"https://{HOST}/uranium/marketing/xls/umartable16figure15.xls"      # Table 16 of the 2024 edition, a fixed file
PAGES = {PROD: ("Domestic Uranium Production Report (Annual), Table 3", f"https://{HOST}/uranium/production/annual/"),
         MER: ("Monthly Energy Review, Table 8.2, Uranium Overview", f"https://{HOST}/totalenergy/data/monthly/"),
         SWU: ("Uranium Marketing Annual Report, Table 16", f"https://{HOST}/uranium/marketing/")}
WITHHELD = {"W", "Withheld"}
NOT_NAMED = {"Europe": "europe_country_not_reported", "Other": "country_not_reported"}      # EIA's notes: the country was not reported
TOTALS = {"Foreign total": "enrichment_foreign_total", "United States": "enrichment_from_united_states", "Total": "enrichment_total"}


def text(v):
    if v is None or (isinstance(v, float) and pd.isna(v)):
        return ""
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return re.sub(r"\s+", " ", str(v)).strip()


def years_of(frame, r, what):
    """{column: year} of a heading row whose first cell names the rows."""
    out = {c: text(frame.iloc[r, c]) for c in range(1, frame.shape[1]) if text(frame.iloc[r, c])}
    if not out or not all(re.fullmatch(r"(19|20)\d{2}", y) for y in out.values()) or len(set(out.values())) != len(out):
        raise RuntimeError(f"{what}: the years are not as read: {list(out.values())}")
    return out


def row_of(frame, start, what):
    hit = [r for r in range(len(frame)) if text(frame.iloc[r, 0]).startswith(start)]
    if len(hit) != 1:
        raise RuntimeError(f"{what}: {len(hit)} rows begin {start!r}, not one")
    return hit[0]


def number(v, what):
    """A figure, or None for one EIA withholds; any other mark stops the run."""
    t = text(v)
    if t in WITHHELD:
        return None
    n = pd.to_numeric(t.replace(",", ""), errors="coerce")
    if pd.isna(n) or n < 0:
        raise RuntimeError(f"{what}: a value not as read: {t!r}")
    return float(n)


def production(frame):
    """Table 3: {year: pounds, or None when withheld}."""
    what = "Table 3"
    row_of(frame, "Table 3. U.S. uranium concentrate production", what)
    years = years_of(frame, row_of(frame, "Activity at U.S. mills", what), what)
    r = row_of(frame, "Total uranium concentrate production", what) + 1
    if text(frame.iloc[r, 0]) != "(thousand pounds U3O8)":
        raise RuntimeError(f"{what}: the unit of total production is not as read: {text(frame.iloc[r, 0])!r}")
    got = {y: number(frame.iloc[r, c], f"{what}, {y}") for c, y in years.items()}
    return {y: None if v is None else round(v * 1e3, 3) for y, v in got.items()}


def review(frame):
    """Table 8.2: {year: pounds, or None when withheld}."""
    what = "Table 8.2"
    d = frame[frame["MSN"] == "URPRPUS"]
    if set(zip(d["Description"], d["Unit"])) != {("Domestic Concentrate Production", "Million Pounds Uranium Oxide")}:
        raise RuntimeError(f"{what}: domestic concentrate production is not as read")
    if not d["YYYYMM"].str.fullmatch(r"(19|20)\d{2}13").all() or d["YYYYMM"].duplicated().any():      # 13: the year's figure
        raise RuntimeError(f"{what}: the years are not as read")
    got = {p[:4]: number(v, f"{what}, {p[:4]}") for p, v in zip(d["YYYYMM"], d["Value"])}
    return {y: None if v is None else round(v * 1e6, 3) for y, v in got.items()}


def agree(table3, table82):
    """The years both tables hold; they must give the same figure to Table 8.2's last digit (0.01 million pounds)."""
    both = sorted(set(table3) & set(table82))
    if not both:
        raise RuntimeError("Table 3 and Table 8.2 share no year")
    for y in both:
        a, b = table3[y], table82[y]
        if (a is None) != (b is None) or (a is not None and abs(a - b) > 5001):
            raise RuntimeError(f"{y}: Table 3 gives {a} pounds and Table 8.2 {b}")
    return both


def enrichment(frame):
    """Table 16: {(variable, EIA's row name): {year: SWU, or None when withheld}}."""
    what = "Table 16"
    title = text(frame.iloc[row_of(frame, "Table 16.", what), 0])
    if "Purchases of enrichment services by owners and operators of U.S. civilian nuclear power reactors by origin country" not in title:
        raise RuntimeError(f"{what}: the title is not as read: {title!r}")
    h, last = row_of(frame, "Country of enrichment service", what), row_of(frame, "Average price (US$ per SWU)", what)
    if not any(text(frame.iloc[r, 0]) == "thousand separative work units (SWU)" for r in range(h)):
        raise RuntimeError(f"{what}: the unit is not as read")
    years, out = years_of(frame, h, what), {}
    for r in range(h + 1, last):
        name = re.sub(r"^(Europe|Other) [a-z0-9]$", r"\1", text(frame.iloc[r, 0]))      # the note's letter, or its number in an earlier edition
        if not re.fullmatch(r"[A-Za-z][A-Za-z .'-]*", name):
            raise RuntimeError(f"{what}: a row not as read: {name!r}")
        slug = NOT_NAMED.get(name) or re.sub(r"[^a-z]+", "_", name.lower()).strip("_")
        got = {y: number(frame.iloc[r, c], f"{what}, {name}, {y}") for c, y in years.items()}
        key = (TOTALS.get(name) or f"enrichment_from_{slug}", name)
        if key in out:
            raise RuntimeError(f"{what}: {name} is given twice")
        out[key] = {y: None if v is None else round(v * 1e3, 3) for y, v in got.items()}
    by = {name: v for (_, name), v in out.items()}
    gone = [n for n in ["Russia", *TOTALS] if n not in by]
    if gone:
        raise RuntimeError(f"{what}: no row for {', '.join(gone)}")
    for y in years.values():
        us, foreign, total = (by[n][y] for n in ("United States", "Foreign total", "Total"))
        if None not in (us, foreign, total) and abs(us + foreign - total) > 2000:
            raise RuntimeError(f"{what}, {y}: foreign {foreign} and U.S. {us} do not add up to {total}")
        named = sum(v[y] or 0 for n, v in by.items() if n not in TOTALS)
        if foreign is not None and named > foreign + 5000:
            raise RuntimeError(f"{what}, {y}: the countries named, {named}, are more than the foreign total, {foreign}")
    return out


def kept(path, first):
    """The enrichment rows of the table already written for years before the first an edition read now holds (EIA drops a year
    from Table 16 with each edition, and most earlier editions are not open to an automated reader)."""
    if not os.path.exists(path):
        return pd.DataFrame(columns=ip.SERIES_COLS)
    old = ip.read_series(path)
    return old[old["variable"].str.startswith("enrichment_") & (old["ts_utc"].str[:4] < first)]


def main(argv=None):
    ap = argparse.ArgumentParser(description="EIA's U.S. uranium concentrate production, and enrichment bought by country, a year")
    ap.add_argument("--offline", action="store_true", help="the saved files only, no request")
    ap.add_argument("--fresh", action="store_true", help="ask again, even for a file saved in warehouse/raw")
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
        if ip.paused(CONNECTOR) or ip.paused_host(HOST):
            raise RuntimeError(f"{HOST} is paused (warehouse/metadata/paused_sources.csv): no request made")
        body, base = {}, {}
        for source, url in URLS.items():
            body[source], rec = ip.fetch_raw(CONNECTOR, url, log, offline=args.offline, fresh=args.fresh, pause=2, timeout=120, headers=UA)
            base[source] = dict(source=source, source_url=url, retrieved_at=rec.get("retrieved_at") or "", vintage=ip.vintage_of(rec))
        t3 = production(pd.read_excel(io.BytesIO(body[PROD]), header=None))
        t82 = review(pd.read_csv(io.BytesIO(body[MER]), dtype=str, keep_default_na=False))
        editions = [(base[SWU], enrichment(pd.read_excel(io.BytesIO(body[SWU]), header=None)))]
        try:
            content, rec = ip.fetch_raw(CONNECTOR, EARLIER, log, offline=args.offline, pause=2, timeout=120, headers=UA)
            editions.append((dict(source=SWU, source_url=EARLIER, retrieved_at=rec.get("retrieved_at") or "", vintage=ip.vintage_of(rec)),
                             enrichment(pd.read_excel(io.BytesIO(content), header=None))))
        except ip.SourceGap as e:
            log(f"  the 2024 edition is no longer served ({e}): its years stand as the table holds them")
        both = agree(t3, t82)
        rows, withheld = [], {}

        def add(where, variable, node, unit, values):
            for y, v in values.items():
                if v is None:
                    withheld.setdefault(node, []).append(y)
                else:
                    rows.append(dict(where, entity=ENTITY, variable=variable, ts_utc=f"{y}-01-01T00:00:00Z", value=v, unit=unit, freq="P1Y",
                                     geo="US", market="", node=node))

        add(base[MER], "us_production", "Domestic Concentrate Production", "lb", {y: v for y, v in t82.items() if y < min(t3)})
        add(base[PROD], "us_production", "Total uranium concentrate production", "lb", t3)
        first16 = None      # the first year of the editions read so far, the newest first
        for where, t16 in editions:
            for (variable, node), values in t16.items():
                add(where, variable, node, "SWU", {y: v for y, v in values.items() if first16 is None or y < first16})
                if first16:
                    now = editions[0][1].get((variable, node), {})
                    for y in sorted(y for y in values if y in now and values[y] != now[y]):
                        log(f"  {node}, {y}: the newer edition gives {now[y]}, the earlier {values[y]}; the newer stands")
            first16 = min([min(v) for v in t16.values()] + ([first16] if first16 else []))
        old = kept(os.path.join(ip.OUT_DIR, NAME + ".csv"), first16)
        s = pd.DataFrame(rows)[ip.SERIES_COLS]
        if len(old):
            s = pd.concat([old, s], ignore_index=True)
        if s.duplicated(["entity", "variable", "ts_utc"]).any():
            raise RuntimeError("an (entity, variable, ts_utc) given twice")
        s = s.sort_values(["variable", "ts_utc"]).reset_index(drop=True)
        prod, swu = s[s["variable"] == "us_production"], s[s["variable"] != "us_production"]
        header = [
            "Energy Research Warehouse (ERW): EIA, uranium concentrate made in the U.S., and enrichment services bought by U.S. reactor owners and operators by country of enrichment, a year (session 31013)",
            "Shape: series (docs/datastandard.md v0). entity eia_uranium_supply:us; variable us_production, unit lb (pounds of U3O8), and enrichment_from_<country>, "
            "enrichment_foreign_total, enrichment_total, unit SWU (separative work units); ts_utc the year's 1 January; freq P1Y; geo US; node EIA's row name.",
            f"Production {prod.ts_utc.min()[:4]} to {prod.ts_utc.max()[:4]}: Table 3 of the Domestic Uranium Production Report from {min(t3)} (thousand pounds times 1,000), Table 8.2 of the Monthly "
            f"Energy Review before (million pounds to two decimals, times 1,000,000). The two agree to Table 8.2's last digit in all {len(both)} years both hold ({both[0]} to {both[-1]}). "
            "EIA marks 2002 and 2003 as estimates, rounded to avoid disclosure.",
            f"Enrichment {swu.ts_utc.min()[:4]} to {swu.ts_utc.max()[:4]}: Table 16 of the Uranium Marketing Annual Report (thousand SWU times 1,000), years {first16} on, the newer edition where two hold a year; "
            f"{len(old)} rows of earlier years kept from the table's previous state.",
            "Withheld by EIA to avoid disclosure of individual company data, so no row and never a zero: " + "; ".join(f"{n} {', '.join(sorted(y))}" for n, y in withheld.items()) + ". Nothing is filled.",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/eia_uranium_supply.py; the files retrieved {', '.join(base[k]['retrieved_at'] for k in URLS)}",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
        ]
        for k in URLS:
            header += [f"Source: {k} U.S. Energy Information Administration, {PAGES[k][0]}, {PAGES[k][1]}", f"  access: {URLS[k]}"]
        if len(editions) > 1:
            header.append(f"  access: {EARLIER} (the 2024 edition; retrieved {editions[1][0]['retrieved_at']})")
        header.append('License: public (a work of the U.S. government; cite "U.S. Energy Information Administration" and the report named above).')
        ip.write_snapshot(s, NAME, header, log, ip.SERIES_COLS)
        if not args.out_dir:
            ip.update_sources([dict(source=k, publisher="U.S. Energy Information Administration (EIA)", report=PAGES[k][0], report_url=PAGES[k][1],
                                    document_list=PAGES[k][1], license="public", tables=[NAME]) for k in URLS])
        results.append(dict(table=NAME, market="all", status="ok", detail=f"{len(s):,} rows"))
        print(f"{NAME}: {len(s):,} rows, {s['variable'].nunique()} variables")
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
