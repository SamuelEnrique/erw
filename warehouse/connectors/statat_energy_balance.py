#!/usr/bin/env python3
"""Austria's electricity balance each year from 1970, as Statistics Austria (Statistik Austria) gives it in its energy
balances, sheet "Electricity" of "Energy balances Austria 1970-<last year>" (session 2764, chain 140: Austria's national
statistics office, beside E-Control's monthly statistics, held since chain 080).

Energy Research Warehouse (ERW) connector. One series table, warehouse/output/statat_austria_electricity_annual.csv, from one
file (no key), an OpenDocument spreadsheet of 10 MB whose content.xml (263 MB) is read by streaming, with the standard library
only (no ODS reader is a dependency of the ERW). A new edition comes each autumn and the file's name does not stay the same
(energy_balances_austria_1970-2024_data.ods, then EnergyBalancesAustria.ods), so each run takes the newest edition that the
page links under the words "Energy balances Austria 1970-<last year>", and the years are the file's own (session 30103):

    https://www.statistik.at/en/statistics/energy-and-environment/energy/energy-balances

The source id keeps the name of the first edition read, 1970 to 2024, whichever edition the rows come from (source_url).

The sheet gives the balance three times (in TJ, in MWh, and the conversion factor between them); this table reads its block "in
MWh", its "Final energy use by sectors" block in MWh and its "Energy sector use" block in MWh, so no unit is converted.

    entity      statat_ele:at for a balance item's total; statat_ele:<plant>[:<owner>[:<fuel>[:<sub-fuel>]]] for the
                transformation input and output by plant type (coke_oven, blast_furnace, refinery, charcoal_production,
                power_plants, chp_plants, heating_plants, gas_production), owner (public_plants, autoproducers) and fuel (the row
                as a slug without "from"); statat_ele:sector:<sector> for final energy use by sector; statat_ele:branch:<branch>
                for the energy sector's use by branch
    variable    the balance item: indigenous_primary_production, imports, stock_changes, recycling_prod_trans, exports,
                gross_inland_consumption, transformation_input, transformation_output, energy_sector_use, transport_losses,
                non_energy_use, final_energy_use
    unit        MWh; ts_utc the year's first day; freq P1Y; geo AT; node the sheet's labels, outermost first, in the words of
                the first edition read, from which the ids are made

The 2025 edition was laid out afresh (session 30103; as_first reads it as the first edition, so ids and nodes stay). It words
some labels anew (WAS: "Public plants" is now "Main activity producers", "from other wind" is "from other biogas", which it
always was); it gives the energy sector's branches from 1990, not 1999, and no total of them; and where a year has no figure
it prints a dot, where the first edition printed 0: a sub-fuel before 2005 is now no figure, and no row. In one group, the main
activity producers' power plants, it prints the electricity from renewable municipal waste in the row "from fuelwood", though
its own sheet Fuelwood gives these plants none in any year: waste_not_wood puts it back under its fuel while that is so.

Statistics Austria's "Gross inland consumption" of electricity is its net imports (no electricity is produced as primary
energy in the balance's convention; generation is the transformation output). A row that is 0 in every year is not written
(counted in the header); a zero in a written row stays a zero, and a dot is no row. A sub-fuel breakdown that is 0 or a dot in
a year while its fuel is not (the breakdown begins in 2005) is not checked that year and is counted.

Checks that stop the run, within 1 MWh in every year:
    gross inland consumption = primary production + imports + stock changes + recycling - exports;
    final energy use = gross inland consumption - transformation input + transformation output - energy sector use
                       - transport losses - non energy use;
    each parent row = the sum of its direct children (plant types, owners, fuels, sub-fuels) where the children are split;
    final energy use = industry + transport + other sectors, each the sum of its branches;
    the energy sector use by branch sums to the balance's, and to its own total where one is printed.
A year row not each year from 1970, a label not in the sheet's known structure, a key given twice, or a value not a number
stops the run. Nothing is filled.

    python warehouse/connectors/statat_energy_balance.py [--offline] [--fresh] [--out-dir DIR]

Ceiling: two requests a run (the page and the file it links), saved in warehouse/raw/statistik_austria/ and reused unless
--fresh; --offline asks nothing. A page that links no such file, or two of the newest edition, stops the run.
www.statistik.at's robots file closes only its search pages and names no Claude agent (session 2764, read 1509). License:
Statistics Austria's general terms, section 10 (read 1518): reproduction, distribution and making available, commercial or
not, are permitted with the source "STATISTIK AUSTRIA" cited and edits stated; public.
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
import xml.etree.ElementTree as ET
import zipfile

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_prices as ip  # noqa: E402

NAME = "statat_austria_electricity_annual"
CONNECTOR = "statistik_austria"
SOURCE = "statat:energy_balances_1970_2024"
HOST = "www.statistik.at"
PAGE = "https://www.statistik.at/en/statistics/energy-and-environment/energy/energy-balances"
LINK = re.compile(r'<a\b[^>]*\bhref="((?:https://www\.statistik\.at)?/fileadmin/[^"]+\.ods)"[^>]*>(.*?)</a>', re.S)
EDITION = re.compile(r"Energy balances Austria 1970\W+(\d{4})")
UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-connector/0.1; +https://github.com/SamuelEnrique/erw)"}
SHEET = "Electricity"
YEARS = list(range(1970, 2025))  # the first edition read; parse_sheet puts the file's own years here
TOL = 1.0
TOP = ["Indigenious primary production", "Imports", "Stock changes", "Recycling/Prod. Trans.", "Exports",
       "Gross inland consumption", "Transformation input", "Transformation output", "Energy sector use", "Transport losses",
       "Non energy use", "Final energy use"]
VAR = {"Indigenious primary production": "indigenous_primary_production", "Recycling/Prod. Trans.": "recycling_prod_trans"}
PLANT = ["Coke oven", "Blast furnace", "Refinery", "Charcoal production", "Power plants", "CHP plants", "Heating plants",
         "Gas production"]
OWN = ["Public plants", "Autoproducers"]
FUELS = ["from hard coal", "from lignite", "from oil", "from natural gas", "from coal gas", "from waste", "from renewables",
         "from hydropower", "from wind, pv, geothermal", "from electricity", "from solar, ambient heat, geothermal"]
GROUPS = {"from waste": ["from industrial waste non-renewable", "from municipal waste non-renewable"],
          "from coal gas": ["from coke oven gas", "from blast furnace gas"],
          "from renewables": ["from municipal waste renewable", "from fuelwood", "from wood pellets", "from wood waste",
                              "from black liquor", "from landfill gas", "from sewage sludge gas", "from other wind",
                              "from liquid biofuels", "from other solid biofuels"],
          "from hydropower": ["from hydropower <=1MW", "from hydropower 1 - 10 MW", "from hydropower >10MW"],
          "from wind, pv, geothermal": ["from wind", "from PV", "from geothermal", "from process heat"]}
INDUSTRY = ["Iron and Steel", "Chemical and Petrochemical", "Non Ferrous Metals", "Non Metalic Minerals", "Transport Equipment",
            "Machinery", "Mining and Quarrying", "Food Tobacco and Beverages", "Pulp Paper and Print", "Wood and Wood Products",
            "Construction", "Textiles and Leather", "Non Specified Industry"]
TRANSPORT = ["Railways", "Other Transport", "Pipeline Transport", "Internal Navigation", "Air Transport"]
OTHER = ["Commercial and Public Services", "Residential", "Agriculture"]
SECTORS = INDUSTRY + TRANSPORT + OTHER + ["Industry", "Transport", "Other Sectors"]
BRANCHES = ["Oil and gas extraction", "Coal mines", "Oil refineries", "Coke ovens", "Blast furnaces",
            "Electricity, CHP and heat plants", "Total"]
# The 2025 edition's layout: a block's title and its years are one row; each as the rows the first edition began it with.
TITLES = {"Energy balances in MWh": [["in MWh"], [None]],
          "Final energy consumption by sector in MWh": [["Final energy use by sectors"], ["in MWh"], [None]],
          "Energy sector use in MWh": [["Energy sector use"], ["in MWh"]]}
WAS = {"Indigenous primary production": "Indigenious primary production", "Stock changes1": "Stock changes",
       "Recycling/products transferred": "Recycling/Prod. Trans.", "Main activity producers": "Public plants",
       "from renewable municipal waste": "from municipal waste renewable", "from other biogas": "from other wind",
       "from hydropower 1-10 MW": "from hydropower 1 - 10 MW", "from wind, PV, geothermal": "from wind, pv, geothermal",
       **{s.capitalize(): s for s in SECTORS}, "Non-ferrous metals": "Non Ferrous Metals",
       "Non-metallic minerals": "Non Metalic Minerals", "Food, tobacco and beverages": "Food Tobacco and Beverages",
       "Pulp, paper and print": "Pulp Paper and Print", "Non-specified industry": "Non Specified Industry"}
WAS_BRANCH = {"Coke oven": "Coke ovens", "Blast furnace": "Blast furnaces"}
X_COLS = []
_T = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
_O = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
_X = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"


def link_of(page_html):
    """The address of the newest edition the page links, by the year its words end in."""
    found = set()
    for href, words in LINK.findall(page_html):
        m = EDITION.search(" ".join(html.unescape(re.sub(r"<[^>]+>", " ", words)).split()))
        if m:
            found.add((m.group(1), urllib.parse.urljoin(PAGE, html.unescape(href))))
    newest = [url for year, url in sorted(found) if year == max(found)[0]]
    if len(newest) != 1:
        raise RuntimeError(f"the page links {len(newest)} newest editions of the energy balances: {newest}")
    return newest[0]


def sheet_rows(content, name, max_cols=80):
    """The rows of one sheet of an .ods file, read by streaming its content.xml: each a list of floats (office:value) or
    strings (the cell's text), trailing blanks dropped, a repeated empty row kept once."""
    rows, inside, found = [], False, False
    with zipfile.ZipFile(io.BytesIO(content)).open("content.xml") as f:
        for ev, el in ET.iterparse(f, events=("start", "end")):
            if ev == "start" and el.tag == _T + "table":
                inside = el.get(_T + "name") == name
                found = found or inside
            elif ev == "end" and el.tag == _T + "table":
                if inside:
                    return rows
                el.clear()
            elif ev == "end" and el.tag == _T + "table-row":
                if inside:
                    row = []
                    for c in el:
                        if c.tag not in (_T + "table-cell", _T + "covered-table-cell"):
                            continue
                        n = int(c.get(_T + "number-columns-repeated", "1"))
                        v = c.get(_O + "value")
                        if v is None:
                            v = " ".join("".join(p.itertext()) for p in c.findall(_X + "p")) or None
                        else:
                            v = float(v)
                        row += [v] * min(n, max_cols - len(row))
                        if len(row) >= max_cols:
                            break
                    while row and row[-1] is None:
                        row.pop()
                    rr = int(el.get(_T + "number-rows-repeated", "1"))
                    rows += [row] * (rr if row else 1)
                el.clear()
    raise RuntimeError(f"no sheet named {name!r}" if not found else f"the sheet {name!r} did not end")


def slug(s):
    s = re.sub(r"^from ", "", s)
    s = s.replace("<=", "le").replace(">", "gt").replace("&", "and")
    return re.sub(r"_+", "_", re.sub(r"[^a-z0-9]+", "_", s.lower())).strip("_")


def block_start(rows, label, after=0):
    """The index of the year row of the block titled `label` (the title, then a row whose first cell is blank or a unit)."""
    for i in range(after, len(rows) - 1):
        r = rows[i]
        if r and r[0] == label:
            for k in range(i + 1, min(i + 3, len(rows))):
                if len(rows[k]) > 1 and rows[k][1] == float(YEARS[0]):
                    return k
    raise RuntimeError(f"no block {label!r} with a year row")


def as_first(rows):
    """The rows of a sheet laid out as the 2025 edition's, as the first edition gave them; those of an older file as they are."""
    title = lambda r: re.sub(r"\W+", " ", r[0]) if r and isinstance(r[0], str) else ""
    if not any(title(r) in TITLES for r in rows):
        return rows
    out, words, begun = [], WAS, False
    for r in rows:
        t = title(r)
        if t in TITLES:
            *above, first = TITLES[t]
            out += above + [first + r[1:]]
            words = {**WAS, **WAS_BRANCH} if t.startswith("Energy sector use") else WAS
        elif r or not begun:                                                 # a blank row under a title goes
            out.append([words.get(r[0], r[0])] + r[1:] if r else r)
        begun = t in TITLES
    return out


def years_of(r):
    """The years of a block's year row, which must be each year from 1970 and nothing after them."""
    if len(r) < 2 or r[1:] != [float(YEARS[0] + j) for j in range(len(r) - 1)]:
        raise RuntimeError(f"the MWh block's years are not each year from {YEARS[0]}: {r[1:3]} to {r[-3:]}")
    return [int(v) for v in r[1:]]


def numbers(r, where, years=None):
    """The row's value in each year, None where a dot is printed; where `years` (the block's year row) is blank, the cell must
    be blank and is None."""
    vals = list(r[1:1 + len(YEARS)]) + [None] * (len(YEARS) - len(r[1:1 + len(YEARS)]))
    for j, v in enumerate(vals):
        if years is not None and years[j] is None:
            if v is not None:
                raise RuntimeError(f"{where}: a value in a year the block does not cover: {YEARS[j]}")
        elif v == ".":
            vals[j] = None
        elif not isinstance(v, float):
            raise RuntimeError(f"{where}: not a number in {YEARS[j]}: {v!r}")
    return vals


def parse_sheet(rows):
    global YEARS
    rows = as_first(rows)
    y = block_start(rows, "in MWh")
    YEARS = years_of(rows[y])
    vals, nodes = {}, {}
    top = plant = own = grp = None
    for r in rows[y + 1:]:
        if not r or r[0] is None:
            if top == "Final energy use":
                break
            continue
        lab = r[0]
        if lab in TOP:
            top, plant, own, grp = lab, None, None, None
            key = (lab,)
        elif top in ("Transformation input", "Transformation output") and lab in PLANT:
            plant, own, grp = lab, None, None
            key = (top, lab)
        elif plant and lab in OWN:
            own, grp = lab, None
            key = (top, plant, lab)
        elif own and lab in FUELS:
            grp = lab if lab in GROUPS else None
            key = (top, plant, own, lab)
        elif own and grp and lab in GROUPS[grp]:
            key = (top, plant, own, grp, lab)
        else:
            raise RuntimeError(f"a label not in the known structure: {lab!r} (under {top}, {plant}, {own}, {grp})")
        if key in vals:
            raise RuntimeError(f"{key} given twice")
        vals[key] = numbers(r, " / ".join(key))
        if lab == "Final energy use":
            break
    if [k[0] for k in vals if len(k) == 1] != TOP:
        raise RuntimeError("the balance items are not the twelve expected, in order")
    sec_at = block_start(rows, "in MWh", after=block_start(rows, "Final energy use by sectors") - 2)
    sec = {}
    for r in rows[sec_at + 1:sec_at + 1 + len(SECTORS)]:
        if not r or r[0] not in SECTORS or r[0] in sec:
            raise RuntimeError(f"the sectors' MWh block: an unexpected row {r[:2]}")
        sec[r[0]] = numbers(r, r[0])
    br_title = [i for i, r in enumerate(rows) if r and r[0] == "Energy sector use" and i > sec_at]
    br_year = [i for i in br_title if len(rows[i + 1]) > 1 and rows[i + 1][0] == "in MWh"]
    if len(br_year) != 1:
        raise RuntimeError("no single energy sector use block in MWh")
    yr = list(rows[br_year[0] + 1][1:1 + len(YEARS)]) + [None] * len(YEARS)
    yr = yr[:len(YEARS)]
    if [int(v) for v in yr if v is not None] != [YEARS[j] for j, v in enumerate(yr) if v is not None] or yr[-1] is None:
        raise RuntimeError("the energy sector's MWh block: its years are not in their columns")
    br = {}
    for r in rows[br_year[0] + 2:br_year[0] + 2 + len(BRANCHES)]:
        if not r or r[0] not in BRANCHES or r[0] in br:
            raise RuntimeError(f"the energy sector's MWh block: an unexpected row {r[:2]}")
        br[r[0]] = numbers(r, r[0], yr)
    return vals, sec, br


def waste_not_wood(vals, wood):
    """Whether the main activity producers' power plants' electricity from renewable municipal waste stood in the row "from
    fuelwood", and is put back: so when that row has figures, the waste row none, and the file's Fuelwood sheet (`wood`, its first
    block) gives these plants no fuelwood in any year."""
    group = ("Transformation output", "Power plants", "Public plants", "from renewables")
    a, b = group + ("from fuelwood",), group + ("from municipal waste renewable",)
    if a not in vals or not any(vals[a]) or any(vals[b]):
        return False
    at = 0
    for labels in (("Transformation input",), ("Power plants",), ("Public plants", "Main activity producers")):
        at = next((i for i in range(at, len(wood)) if wood[i] and wood[i][0] in labels), None)
        if at is None:
            raise RuntimeError(f"the Fuelwood sheet has no row {labels[-1]!r} where its power plants' input is read")
    if any(isinstance(v, float) and v for v in wood[at][1:]):
        return False
    vals[a], vals[b] = vals[b], vals[a]
    return True


def check(vals, sec, br):
    """The identities, within TOL MWh in every year; returns the count of (parent, year) pairs whose children are not split."""
    unsplit = 0
    g = lambda k, j: vals[(k,)][j] or 0.0
    for j, yr in enumerate(YEARS):
        gic = g(TOP[0], j) + g("Imports", j) + g("Stock changes", j) + g("Recycling/Prod. Trans.", j) - g("Exports", j)
        if abs(gic - g("Gross inland consumption", j)) > TOL:
            raise RuntimeError(f"{yr}: gross inland consumption is not production plus net imports and stocks")
        fe = (g("Gross inland consumption", j) - g("Transformation input", j) + g("Transformation output", j)
              - g("Energy sector use", j) - g("Transport losses", j) - g("Non energy use", j))
        if abs(fe - g("Final energy use", j)) > TOL:
            raise RuntimeError(f"{yr}: final energy use is not the balance's remainder ({fe - g('Final energy use', j):+.1f} MWh)")
        for k in vals:
            kids = [c for c in vals if len(c) == len(k) + 1 and c[:len(k)] == k]
            if not kids:
                continue
            s, whole = sum(vals[c][j] or 0.0 for c in kids), vals[k][j] or 0.0
            if not any(vals[c][j] for c in kids) and whole != 0 and len(k) >= 4:
                unsplit += 1
                continue
            if abs(s - whole) > TOL:
                raise RuntimeError(f"{yr} {' / '.join(k)}: its parts make {s:,.1f} MWh, it {whole:,.1f}")
        for tot, parts in (("Industry", INDUSTRY), ("Transport", TRANSPORT), ("Other Sectors", OTHER)):
            if None in [sec[p][j] for p in parts + [tot]] or abs(sum(sec[p][j] for p in parts) - sec[tot][j]) > TOL:
                raise RuntimeError(f"{yr}: {tot}'s branches do not make it")
        if abs(sec["Industry"][j] + sec["Transport"][j] + sec["Other Sectors"][j] - g("Final energy use", j)) > TOL:
            raise RuntimeError(f"{yr}: the sectors do not make final energy use")
        given = [br[b][j] for b in BRANCHES[:-1] if br[b][j] is not None]
        total = br["Total"][j]
        if (given and abs(sum(given) - g("Energy sector use", j)) > TOL) or (total is not None and abs(sum(given) - total) > TOL):
            raise RuntimeError(f"{yr}: the energy sector's branches do not make its use")
    return unsplit


def rows_of(vals, sec, br, base):
    out, dropped = [], 0

    def add(entity, variable, node, series):
        nonlocal dropped
        if all(v == 0 or v is None for v in series):
            dropped += 1
            return
        for yr, v in zip(YEARS, series):
            if v is None:
                continue
            out.append(dict(entity=entity, variable=variable, ts_utc=f"{yr}-01-01T00:00:00Z", value=round(v, 3), unit="MWh",
                            freq="P1Y", geo="AT", market="", node=node, **base))

    for k, series in vals.items():
        var = VAR.get(k[0], slug(k[0]))
        ent = "statat_ele:at" if len(k) == 1 else "statat_ele:" + ":".join(slug(x) for x in k[1:])
        add(ent, var, " / ".join(k), series)
    for s in SECTORS:
        add(f"statat_ele:sector:{slug(s)}", "final_energy_use", f"Final energy use by sectors / {s}", sec[s])
    for b in BRANCHES[:-1]:
        add(f"statat_ele:branch:{slug(b)}", "energy_sector_use", f"Energy sector use / {b}", br[b])
    return pd.DataFrame(out), dropped


def main(argv=None):
    ap = argparse.ArgumentParser(description="Statistics Austria: Austria's electricity balance a year from 1970")
    ap.add_argument("--offline", action="store_true", help="the saved file only, no request")
    ap.add_argument("--fresh", action="store_true", help="ask for the file again")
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
        page, _ = ip.fetch_raw(CONNECTOR, PAGE, log, offline=args.offline, fresh=args.fresh, headers=UA, timeout=60, pause=1)
        url = link_of(page.decode("utf-8", errors="replace"))
        content, rec = ip.fetch_raw(CONNECTOR, url, log, offline=args.offline, fresh=args.fresh, headers=UA, timeout=300, pause=1)
        base = dict(source=SOURCE, source_url=url, retrieved_at=rec.get("retrieved_at") or "", vintage=ip.vintage_of(rec))
        vals, sec, br = parse_sheet(sheet_rows(content, SHEET))
        first, last = YEARS[0], YEARS[-1]
        moved = waste_not_wood(vals, sheet_rows(content, "Fuelwood"))
        unsplit = check(vals, sec, br)
        t, dropped = rows_of(vals, sec, br, base)
        if t.duplicated(["entity", "variable", "ts_utc"]).any():
            raise RuntimeError("a key given twice")
        cols = ip.SERIES_COLS + X_COLS
        t = t[cols].sort_values(["variable", "entity", "ts_utc"]).reset_index(drop=True)
        out = t[(t.entity == "statat_ele:at") & (t.variable == "transformation_output")].set_index("ts_utc").value
        fe = t[(t.entity == "statat_ele:at") & (t.variable == "final_energy_use")].set_index("ts_utc").value
        head = [
            f"Energy Research Warehouse (ERW): Statistics Austria, Energy balances Austria {first}-{last}, sheet Electricity, its blocks in "
            "MWh: the balance items, the transformation input and output by plant type, owner and fuel, final energy use by sector "
            f"and the energy sector's use by branch, each year from {first} to {last} (session 2764)",
            "Shape: series (docs/datastandard.md v0). entity statat_ele:at (a total), statat_ele:<plant>[:<owner>[:<fuel>[:<sub-fuel>]]], "
            "statat_ele:sector:<sector> or statat_ele:branch:<branch>; variable the balance item; unit MWh (the sheet's own MWh "
            "blocks, nothing converted); ts_utc the year's first day; freq P1Y; geo AT; node the sheet's labels, in the words of the "
            "1970-2024 edition (its public plants are the later editions' main activity producers, its other wind their other "
            "biogas). Gross inland consumption of electricity is its net imports; generation is the transformation output."
            + (" The file prints the main activity producers' power plants' electricity from renewable municipal waste in its row "
               "'from fuelwood', though its own sheet Fuelwood gives these plants none in any year: it is given here under "
               "renewable municipal waste, as the 1970-2024 edition had the same figures." if moved else ""),
            f"{len(t)} rows; generation (transformation output) and final energy use, MWh: " + ", ".join(
                f"{k[:4]} {out[k]:,.0f} and {fe[k]:,.0f}" for k in out.index if k[:4] in (str(first), "2000", str(last)))
            + f". The balance, every parent row and the sectors checked every year within {TOL:g} MWh; {unsplit} parent years "
            f"whose fuel breakdown is not yet split are not checked; {dropped} rows with no figure but 0 in any year are not "
            "written, nor is a year for which the file prints a dot; nothing is filled.",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/statat_energy_balance.py; the file retrieved {base['retrieved_at']}; "
            f"last modified {base['vintage']}",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
            f"Source: {SOURCE} STATISTIK AUSTRIA, Energy balances Austria {first}-{last}, sheet {SHEET}",
            f"  access: {url} (the newest listed on {PAGE})",
            "License: Statistics Austria's general terms, section 10: reproduction and distribution, commercial or not, with the "
            "source cited and edits stated. Credit: STATISTIK AUSTRIA; edited by the ERW (reshaped, zero rows left out).",
        ]
        ip.write_snapshot(t, NAME, head, log, cols)
        results.append(dict(table=NAME, market="all", status="ok", detail=f"{len(t)} rows"))
        print(f"{NAME}: {len(t)} rows, {t.entity.nunique()} entities, {t.variable.nunique()} variables; unsplit {unsplit}, "
              f"zero rows left {dropped}")
    except Exception:
        tb = ip.redact(traceback.format_exc())
        log(f"{NAME} FAILED, no output file written:\n{tb}")
        print(f"{NAME} FAILED, no output file written: {tb.strip().splitlines()[-1]}", file=sys.stderr)
        results.append(dict(table=NAME, market="all", status="failed", detail=tb.strip().splitlines()[-1][:300]))
    if not args.out_dir:
        if results and results[0]["status"] == "ok":
            ip.update_sources([dict(source=SOURCE, publisher="Statistics Austria (Statistik Austria)",
                                    report=f"Energy balances Austria {first}-{last}, sheet {SHEET}", report_url=PAGE,
                                    document_list=PAGE, license="public", tables=[NAME])])  # general terms, section 10
        ip.write_status(CONNECTOR, run_id, results)
    log.close()
    return 0 if all(r["status"] == "ok" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
