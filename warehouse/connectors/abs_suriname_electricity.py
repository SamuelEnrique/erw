#!/usr/bin/env python3
"""Suriname's electricity a year: EBS's demand by category, its net generation and net consumption, its installed and
available capacity (2019 to 2021, in the eleventh edition only), and Staatsolie's generation for EBS at Afobaka (hydro) and
Tout Lui Faut (thermal) and its back-up plant in Saramacca, as the Algemeen Bureau voor de Statistiek (ABS) gives them in
chapter 7 of its Milieustatistieken / Environment Statistics publication, from N.V. EnergieBedrijven Suriname (EBS) and
Staatsolie (session 2563, chain 126, from the eleventh edition of December 2024; the ERW held Suriname only in EIA's
international table).

Energy Research Warehouse (ERW) connector. One series table, warehouse/output/abs_suriname_electricity_annual.csv, from one
PDF (no key), the newest numbered edition on ABS's own list of them (session 30103), which gives each one's day and file:

    https://statistics-suriname.org/milieustatistieken-4/

    entity      abs_sr:ebs (net_generation, net_consumption, installed_capacity, available_capacity);
                abs_sr:ebs:<category> (demand: residential, commercial, industrial, other, total);
                abs_sr:staatsolie:<plant> (generation: afobaka_hydro, tout_lui_faut_thermal, saramacca_backup)
    unit        MWh (the demand's kWh divided by 1,000; EBS's billion kWh times 1,000,000; Staatsolie's GWh times 1,000, its
                MWh as given); MW (the capacity); ts_utc the year's first day; freq P1Y; geo SR
    node        ABS's label (English part)
    x_table     the table's number in the edition read: each edition numbers its tables anew

An edition gives five years (the twelfth, of 17 December 2026: 2021 to 2025, no table of capacity) and revises some it gave
before, marked "#". The years and the capacity that only an earlier edition gives are no longer in the newest: whoever
replaces the table keeps them beside it (the nightly refresh does). The source id keeps the name of the edition first read.

Each table's page is found by its title line as printed above the table, by its words and not its number (the contents page
prints the titles run together with others), and read from its title to its "Bron" line. EBS's billions are printed with a
comma or a point for the decimal ("1,366", "1.377"): both are read as the decimal, and every figure must fall between 0.5
and 5 billion kWh, net consumption below net generation. The four categories of demand are checked against their total
(within 1 MWh), available capacity against installed. Not taken: the connections, the sales by district (whose total in the
eleventh edition, 132.7 GWh in 2023, did not agree with the demand, 1,408.1 GWh), the prices (SRD) and the capacity in GW
beside EBS's billions. Nothing is filled.

    python warehouse/connectors/abs_suriname_electricity.py [--offline] [--fresh] [--out-dir DIR]

Ceiling: two requests a run (the list and the newest edition), saved in warehouse/raw/abs_sr/ and reused unless --fresh;
--offline asks nothing. statistics-suriname.org's robots file asks a crawl delay of 30 seconds (session 2563), kept between
the two. A list with no numbered edition, or two files for the newest, stops the run.
License: public. ABS's site: "Except where otherwise noted, content on this site is licensed under a Creative Commons
Attribution 4.0 International license."; the publication notes no other license.
"""

import argparse
import datetime as dt
import html
import io
import os
import re
import sys
import traceback
import urllib.parse

import pandas as pd
import pdfplumber

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_prices as ip  # noqa: E402

NAME = "abs_suriname_electricity_annual"
CONNECTOR = "abs_sr"
SOURCE = "abs_sr:milieustatistieken_2024_tables_7_1_7_4_7_8_7_9"
HOST = "statistics-suriname.org"
PAGE = "https://statistics-suriname.org/milieustatistieken-4/"   # ABS's list of these publications, each with its date, title and file
CRAWL_DELAY = 30   # its robots file
UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-connector/0.1; +https://github.com/SamuelEnrique/erw)"}
# the tables by their words, for each edition numbers them anew (the eleventh's 7.4, 7.8 and 7.9 are the twelfth's 7.3, 7.10 and 7.11)
CAPACITY, DEMANDED, SELECTED, STAATSOLIE = "capacity", "demand", "EBS's selected data", "Staatsolie's generation"
TITLES = {CAPACITY: r"Tabel (7\.\d+): Beschikbaar en ge.nstalleerd vermogen \(MW\), (\d{4})-(\d{4})",
          DEMANDED: r"Tabel (7\.\d+): Elektriciteitsvraag \(kWh\), (\d{4})-(\d{4})",
          SELECTED: r"Tabel (7\.\d+): Geselecteerde energiedata van EnergieBedrijven Suriname \(EBS\), (\d{4})-(\d{4})",
          STAATSOLIE: r"Tabel (7\.\d+): Elektriciteitsopwekking door Staatsolie Maatschappij Suriname, (\d{4})-(\d{4})"}
DEMAND = [("Huishoudens/Residential", "residential"), ("Bedrijven/Commercial", "commercial"), ("Industrieel/Industrial", "industrial"),
          ("Anders/Other", "other"), ("Totaal/Total", "total")]
# Staatsolie's table: the line above each figure line, its unit and its plant
PLANTS = [("Energie productie/ Energy production", "MWh", "saramacca_backup", "Energy production (back-up production in Saramacca)"),
          ("Tout Lui Faut Thermal Power Plant t.b.v. EBS/", "GWh", "tout_lui_faut_thermal", "Tout Lui Faut Thermal Power Plant for the purpose of EBS"),
          ("Afobaka Hydro Operations t.b.v. EPAR (EBS)/", "GWh", "afobaka_hydro", "Afobaka Hydro Operations for the purpose of EPAR (EBS)")]
FIG = r"\d{1,3}(?:,\d{3})*"
X_COLS = ["x_table"]


def newest(page):
    """(edition, publication day, address) of the newest numbered Milieustatistieken publication on ABS's list."""
    found = set()
    for tr in re.findall(r"(?is)<tr\b.*?</tr>", page.decode("utf-8", "replace")):
        words = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", tr)).split())
        name = re.search(r"(\d+)e Milieu ?statistieken publicatie", words, re.I)
        day = re.search(r"\b(\d{2})/(\d{2})/(\d{2})\b", words)
        files = set(re.findall(r"""href=["']([^"']+\.pdf)["']""", tr, re.I))
        if name and day and len(files) == 1:
            d, m, y = day.groups()
            found.add((int(name.group(1)), f"20{y}-{m}-{d}", urllib.parse.urljoin(PAGE, html.unescape(files.pop()))))
    top = [f for f in found if f[0] == max(found)[0]]
    if len(top) != 1:
        raise RuntimeError(f"{PAGE}: {len(top)} files for its newest numbered Milieustatistieken publication {sorted(top)}")
    return top[0]


def block(texts, key):
    """The table's lines, title to its source line, its years, and its number in this edition."""
    hits = [(i, j) for i, t in enumerate(texts) for j, ln in enumerate(t) if re.fullmatch(TITLES[key], ln)]
    if len(hits) != 1:
        raise RuntimeError(f"the table of {key}: its title found {len(hits)} times")
    i, j = hits[0]
    no, first, last = re.fullmatch(TITLES[key], texts[i][j]).groups()
    out = []
    for ln in texts[i][j + 1:]:
        if ln.startswith("Bron"):
            return out, list(range(int(first), int(last) + 1)), no
        out.append(ln)
    raise RuntimeError(f"table {no}: no source line after the title")


def head_years(lines, years, key):
    want = " ".join(str(y) for y in years)
    if not any(re.sub(r"#", "", ln).endswith(want) for ln in lines):
        raise RuntimeError(f"table {key}: no header line of the years {want}")


def row(entity, variable, year, value, unit, node, table, base):
    return dict(entity=entity, variable=variable, ts_utc=f"{year}-01-01T00:00:00Z", value=round(value, 3), unit=unit, freq="P1Y",
                geo="SR", market="", node=node, **base, x_table=table)


def parse_demand(lines, years, no, base):
    head_years(lines, years, no)
    vals, out = {}, []
    for label, item in DEMAND:
        # the twelfth edition prints "Huishoudens/ Residential", the eleventh "Huishoudens/Residential"
        hit = [m.group(1) for ln in lines if (m := re.fullmatch(re.escape(label).replace("/", "/ ?") + r"((?: " + FIG + r")+)", ln))]
        if len(hit) != 1:
            raise RuntimeError(f"table {no}: {label!r} found {len(hit)} times")
        figs = [float(f.replace(",", "")) for f in hit[0].split()]
        if len(figs) != len(years):
            raise RuntimeError(f"table {no}: {label!r} has {len(figs)} figures for {len(years)} years")
        for y, v in zip(years, figs):
            vals[(item, y)] = v / 1000
            out.append(row(f"abs_sr:ebs:{item}", "demand", y, v / 1000, "MWh", label.split("/")[-1], no, base))
    for y in years:
        s = sum(vals[(i, y)] for _, i in DEMAND[:-1])
        if abs(s - vals[("total", y)]) > 1:
            raise RuntimeError(f"table {no} {y}: the categories make {s}, the total {vals[('total', y)]}")
    return out


def parse_selected(lines, years, no, base):
    head_years(lines, years, no)
    found = {}
    for var, pat in (("net_generation", r"Billion"), ("net_consumption", r"Net Consumptie/ Net Consumption")):
        hit = [ln for ln in lines if re.fullmatch(pat + r"( \d[.,]\d{3})+", ln)]
        if len(hit) != 1:
            raise RuntimeError(f"table {no}: the {var} line found {len(hit)} times")
        figs = [float(f.replace(",", ".")) for f in hit[0][len(pat):].split()]
        if len(figs) != len(years) or not all(0.5 <= v <= 5 for v in figs):
            raise RuntimeError(f"table {no}: {var} {figs} is not {len(years)} figures of 0.5 to 5 billion kWh")
        found[var] = figs
    if not all(c < g for c, g in zip(found["net_consumption"], found["net_generation"])):
        raise RuntimeError(f"table {no}: net consumption is not below net generation")
    nodes = {"net_generation": "Total Electricity Net Generation", "net_consumption": "Net Consumption"}
    return [row("abs_sr:ebs", var, y, v * 1e6, "MWh", nodes[var], no, base) for var, figs in found.items() for y, v in zip(years, figs)]


def parse_staatsolie(lines, years, no, base):
    head_years(lines, years, no)
    out = []
    for above, unit, item, node in PLANTS:
        at = [k for k, ln in enumerate(lines) if ln == above]
        if len(at) != 1 or at[0] + 1 >= len(lines):
            raise RuntimeError(f"table {no}: {above!r} found {len(at)} times")
        m = re.fullmatch(re.escape(unit) + r"((?: " + FIG + r")+)", lines[at[0] + 1])
        if not m:
            raise RuntimeError(f"table {no}: no {unit} line below {above!r}: {lines[at[0] + 1]!r}")
        figs = [float(f.replace(",", "")) for f in m.group(1).split()]
        if len(figs) != len(years):
            raise RuntimeError(f"table {no}: {item} has {len(figs)} figures for {len(years)} years")
        k = 1000 if unit == "GWh" else 1
        out += [row(f"abs_sr:staatsolie:{item}", "generation", y, v * k, "MWh", node, no, base) for y, v in zip(years, figs)]
    return out


def parse_capacity(lines, years, no, base):
    if "Jaar/Year Installed Capacity Available Capacity" not in lines:
        raise RuntimeError(f"table {no}: its header line not found")
    out = []
    for y in years:
        hit = [ln for ln in lines if re.fullmatch(rf"{y}#? (\d+\.\d) (\d+\.\d)", ln)]
        if len(hit) != 1:
            raise RuntimeError(f"table {no}: {y} found {len(hit)} times")
        inst, avail = (float(v) for v in re.fullmatch(rf"{y}#? (\d+\.\d) (\d+\.\d)", hit[0]).groups())
        if avail > inst:
            raise RuntimeError(f"table {no} {y}: available {avail} MW above installed {inst} MW")
        out += [row("abs_sr:ebs", "installed_capacity", y, inst, "MW", "Installed Capacity", no, base),
                row("abs_sr:ebs", "available_capacity", y, avail, "MW", "Available Capacity", no, base)]
    return out


def parse_texts(texts, base):
    """texts: each page's lines. The capacity table is read where the edition has one (the twelfth has none); the others must be there."""
    out = []
    for key, fn in ((CAPACITY, parse_capacity), (DEMANDED, parse_demand), (SELECTED, parse_selected), (STAATSOLIE, parse_staatsolie)):
        if key == CAPACITY and not any(re.fullmatch(TITLES[key], ln) for t in texts for ln in t):
            continue
        lines, years, no = block(texts, key)
        out += fn(lines, years, no, base)
    return pd.DataFrame(out)


def parse(content, base):
    texts = []
    with pdfplumber.open(io.BytesIO(content)) as pdf:
        for pg in pdf.pages:
            texts.append((pg.extract_text() or "").split("\n"))
            pg.close()  # pdfplumber keeps what it read of every page until told not to: 559 pages in the twelfth edition
    return parse_texts(texts, base)


def main(argv=None):
    ap = argparse.ArgumentParser(description="ABS: Suriname's electricity demand, generation and capacity (EBS, Staatsolie)")
    ap.add_argument("--offline", action="store_true", help="the saved publication only, no request")
    ap.add_argument("--fresh", action="store_true", help="ask for the publication again")
    ap.add_argument("--out-dir", help="a trial: the table under this folder, not warehouse/output")
    args = ap.parse_args(argv)
    if ip.paused(CONNECTOR) or ip.paused_host(HOST):
        print(f"{NAME}: the publisher is paused (warehouse/metadata/paused_sources.csv); nothing asked")
        return 0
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
        page, _ = ip.fetch_raw(CONNECTOR, PAGE, log, offline=args.offline, fresh=args.fresh, headers=UA, timeout=60, pause=CRAWL_DELAY)
        edition, day, url = newest(page)
        content, rec = ip.fetch_raw(CONNECTOR, url, log, offline=args.offline, fresh=args.fresh, headers=UA, timeout=300, pause=1)
        base = dict(source=SOURCE, source_url=url, retrieved_at=rec.get("retrieved_at") or "", vintage=ip.vintage_of(rec))
        t = parse(content, base)
        cols = ip.SERIES_COLS + X_COLS
        t = t[cols].sort_values(["variable", "entity", "ts_utc"]).reset_index(drop=True)
        v = {(x, e, ts[:4]): val for x, e, ts, val in zip(t.variable, t.entity, t.ts_utc, t.value)}
        last = max(t.ts_utc.str[:4])
        tables = ", ".join(sorted(set(t.x_table), key=lambda n: int(n.split(".")[1])))
        report = f"Milieustatistieken Publicatie / Environment Statistics Publication, edition {edition}, {day}, tables {tables}"
        cite = f"Algemeen Bureau voor de Statistiek in Suriname (ABS), {report} (sources: N.V. EnergieBedrijven Suriname; Staatsolie)"
        capacity = (t.variable == "installed_capacity").any()
        head = [
            "Energy Research Warehouse (ERW): Algemeen Bureau voor de Statistiek (ABS), Suriname, Milieustatistieken / Environment "
            f"Statistics Publication, edition {edition} ({day}), tables {tables}: EBS's demand{', generation and capacity' if capacity else ' and generation'}, "
            "Staatsolie's generation (session 2563; each new edition since session 30103)",
            "Shape: series (docs/datastandard.md v0). entity abs_sr:ebs, abs_sr:ebs:<category> or abs_sr:staatsolie:<plant>; variable "
            "demand, net_generation, net_consumption, generation, installed_capacity, available_capacity; unit MWh or MW; ts_utc the "
            "year's first day; freq P1Y; geo SR; node ABS's label; x_table the table.",
            f"{len(t)} rows; in {last} EBS's net generation {v[('net_generation', 'abs_sr:ebs', last)] / 1e6:.3f} TWh, demand "
            f"{v[('demand', 'abs_sr:ebs:total', last)] / 1e6:.3f} TWh, Afobaka {v[('generation', 'abs_sr:staatsolie:afobaka_hydro', last)] / 1e6:.3f} TWh. "
            "The billions of kWh are read with a comma or a point as the decimal; the sales by district, the connections and the "
            "prices are not taken; nothing is filled." + ("" if capacity else " This edition has no table of installed and available capacity in MW."),
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/abs_suriname_electricity.py; the publication retrieved {base['retrieved_at']}; "
            f"last modified {base['vintage']}",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
            f"Source: {SOURCE} {cite}",
            f"  access: {url} (the newest on {PAGE})",
            "License: public. ABS licenses its site's content under Creative Commons Attribution 4.0 International except where otherwise "
            f"noted; the publication notes no other license. Cite: {cite}.",
        ]
        ip.write_snapshot(t, NAME, head, log, cols)
        results.append(dict(table=NAME, market="all", status="ok", detail=f"{len(t)} rows"))
        print(f"{NAME}: {len(t)} rows, {t.entity.nunique()} entities")
    except Exception:
        tb = ip.redact(traceback.format_exc())
        log(f"{NAME} FAILED, no output file written:\n{tb}")
        print(f"{NAME} FAILED, no output file written: {tb.strip().splitlines()[-1]}", file=sys.stderr)
        results.append(dict(table=NAME, market="all", status="failed", detail=tb.strip().splitlines()[-1][:300]))
    if not args.out_dir:
        if results and results[0]["status"] == "ok":
            ip.update_sources([dict(source=SOURCE, publisher="Algemeen Bureau voor de Statistiek in Suriname (ABS)",
                                    report=report, report_url=url, document_list=PAGE, license="public", tables=[NAME])])
        ip.write_status(CONNECTOR, run_id, results)
    log.close()
    return 0 if all(r["status"] == "ok" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
