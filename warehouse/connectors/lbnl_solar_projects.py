#!/usr/bin/env python3
"""Berkeley Lab's utility-scale solar projects: each project's place, technology, size, design, storage, offtaker, value,
cost and PPA price, and its capacity factor in each year since 2008 (session 939, chain 053: the projects behind
lbnl_ppa_prices' solar contracts, from the same data file).

Energy Research Warehouse (ERW) connector. One entities table, warehouse/output/lbnl_solar_projects.csv, from the
"Individual_Project_Data" sheet of the newest edition of LBNL's utility-scale solar data file, which each run finds on the page
that lists the editions (session 30103; lbnl_ppa_prices.py's data_file, whose saved copy serves this run as well):

    https://eta-publications.lbl.gov/research-areas/utility-scale-solar

    entity_id    lbnl_solar:<EIA ID> as LBNL writes it (a suffix such as "ret", "a" or "b" kept); a project with no EIA id
                 lbnl_solar:none-<name as a slug>
    entity_type  plant; name the project's name; geo US-<state>; lat, lon; capacity_mw the AC capacity (MW-AC)
    status       empty (LBNL lists projects that reached commercial operation; its "ret" ids are named, not mapped)
    status_date  the solar commercial operation date
    the rest     LBNL's columns, renamed with their units: region, irradiance (GHI), technology and its sub-type, DC capacity,
                 inverter loading ratio, mount, tracking, tilt, azimuth, hybrid configuration, storage technology, coupling,
                 year, MW and MWh, one year's energy and capacity value (USD/MWh), LCOE without and with federal tax credits
                 and levelized PPA price (USD/MWh in that year's dollars), offtaker type, and the capacity factor of each year
                 since 2008 (a fraction, as LBNL gives it)

An edition gives one year's values, LCOE and PPA price, and names the year in the heading, so the column names it too:
ppa_2024_usd_mwh from the 2025 edition, x_ppa_2025_usd_mwh from the 2026 edition (a column added since session 30103 has the
standard's x_ prefix). The years an earlier edition gave stay in the table as that edition gave them, from the held table, for
the projects the newest edition still lists. Values as LBNL publishes them; a blank stays blank; nothing is filled. A heading
not as read or an id given twice stops the run.

    python warehouse/connectors/lbnl_solar_projects.py [--offline]

Ceiling: two requests (the list, and the data file where no copy is saved). License: CC BY 4.0, as the file's copyright
notice states ("This work is openly licensed via CC BY 4.0"); cite Berkeley Lab.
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
import lbnl_ppa_prices as ppa  # noqa: E402  (the same data file: its newest edition, and the copy it saved)

NAME = "lbnl_solar_projects"
CONNECTOR = "lbnl_solar_projects"
SOURCE = "lbnl:solar_projects"
SHEET = "Individual_Project_Data"
ENTITY_COLS = ["entity_id", "entity_type", "name", "geo", "lat", "lon", "capacity_mw", "status", "status_date", "operator",
               "source", "source_url", "retrieved_at", "vintage"]
FIRST = "2024"  # the year of the edition the table was first built from: the headings below are its, and its columns have no prefix
FIELDS = {"EIA ID": "eia_id", "Solar COD Year": "cod_year", "Region": "region", "State": "state", "Avg GHI": "ghi_kwh_m2_day",
          "Solar Tech Main": "technology", "Solar Tech Sub": "technology_sub", "Solar Capacity MW-DC": "capacity_dc_mw", "ILR": "ilr",
          "Mount": "mount", "Tracking Type": "tracking", "Tilt": "tilt", "Azimuth": "azimuth_deg", "Hybrid?": "hybrid",
          "Storage Tech": "storage_technology", "Storage Coupling": "storage_coupling", "Storage COD Year": "storage_cod_year",
          "Storage Capacity MW": "storage_mw", "Storage Energy MWh": "storage_mwh", "2024 Energy Value ($/MWh)": "energy_value_2024_usd_mwh",
          "2024 Capacity Value ($/MWh)": "capacity_value_2024_usd_mwh", "PV LCOE no Tax Credits (2024$/MWh)": "lcoe_no_credits_2024_usd_mwh",
          "PV LCOE with Federal Tax Credits (2024$/MWh)": "lcoe_with_credits_2024_usd_mwh", "Offtaker Type": "offtaker",
          "Levelized PV PPA 2024$/MWh": "ppa_2024_usd_mwh"}
CF_YEARS = list(range(2008, 2025))
PLACED = {"Project Name", "Solar COD", "Latitude", "Longitude", "Solar Capacity MW-AC"}  # in the standard's own columns
NAMED = PLACED | {f"{y} Capacity Factor" for y in CF_YEARS}
NUMBERS = {"Avg GHI", "Solar Capacity MW-DC", "ILR", "Azimuth", "Storage Capacity MW", "Storage Energy MWh", "2024 Energy Value ($/MWh)",
           "2024 Capacity Value ($/MWh)", "PV LCOE no Tax Credits (2024$/MWh)", "PV LCOE with Federal Tax Credits (2024$/MWh)",
           "Levelized PV PPA 2024$/MWh"}
EXTRA = list(FIELDS.values()) + [f"cf_{y}" for y in CF_YEARS]


def cell(v):
    if v is None or (isinstance(v, float) and pd.isna(v)):
        return ""
    return re.sub(r"\s+", " ", str(v)).strip()


def number(v):
    s = cell(v)
    if s == "":
        return ""
    x = pd.to_numeric(s, errors="coerce")
    return s if pd.isna(x) else (int(x) if float(x).is_integer() else float(x))


def slug(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def of_year(year):
    """({heading: column}, the number headings, {year of a capacity factor: column}) as the edition of `year` has them."""
    def named(column):
        return column if year == FIRST or FIRST not in column else "x_" + column.replace(FIRST, year)
    fields = {h.replace(FIRST, year): named(c) for h, c in FIELDS.items()}
    return fields, {h.replace(FIRST, year) for h in NUMBERS}, {y: f"cf_{y}" if y in CF_YEARS else f"x_cf_{y}" for y in range(CF_YEARS[0], int(year) + 1)}


def year_of(columns):
    """The one year whose values the edition gives, from the heading of its energy value."""
    years = {m.group(1) for m in (re.fullmatch(r"(20\d\d) Energy Value \(\$/MWh\)", str(c)) for c in columns) if m}
    if len(years) != 1:
        raise RuntimeError(f"headings not as read: energy values of {len(years)} years, not one: {sorted(years)}")
    return years.pop()


def projects(frame, url, retrieved, vintage):
    fields, numbers, factors = of_year(year_of(frame.columns))
    named = PLACED | {f"{y} Capacity Factor" for y in factors}
    unknown = [c for c in frame.columns if c not in fields and c not in named]
    missing = [c for c in list(fields) + sorted(named) if c not in frame.columns]
    if unknown or missing:
        raise RuntimeError(f"headings not as read: unknown {unknown}, missing {missing}")
    rows = []
    for _, r in frame.iterrows():
        name, eia = cell(r["Project Name"]), cell(r["EIA ID"])
        if not name and not eia:
            continue
        cod = pd.to_datetime(cell(r["Solar COD"]), errors="coerce")
        st = cell(r["State"])
        row = {"entity_id": f"lbnl_solar:{eia}" if eia else f"lbnl_solar:none-{slug(name)}", "entity_type": "plant", "name": name,
               "geo": f"US-{st}" if re.fullmatch(r"[A-Z]{2}", st) else "", "lat": number(r["Latitude"]), "lon": number(r["Longitude"]),
               "capacity_mw": number(r["Solar Capacity MW-AC"]), "status": "", "status_date": "" if pd.isna(cod) else cod.strftime("%Y-%m-%d"),
               "operator": "", "source": SOURCE, "source_url": url, "retrieved_at": retrieved, "vintage": vintage}
        for k, v in fields.items():
            row[v] = number(r[k]) if k in numbers else cell(r[k])
        for y, v in factors.items():
            row[v] = number(r[f"{y} Capacity Factor"])
        rows.append(row)
    t = pd.DataFrame(rows)
    if t.entity_id.duplicated().any():
        raise RuntimeError(f"an id given twice: {t.loc[t.entity_id.duplicated(), 'entity_id'].head(3).tolist()}")
    return t[laid_out(t.columns)].sort_values("entity_id").reset_index(drop=True)


def laid_out(columns):
    """The columns in the table's order: as first built, then those added since, a year at a time."""
    first = ENTITY_COLS + EXTRA
    return [c for c in first if c in columns] + sorted((c for c in columns if c not in first), key=lambda c: re.search(r"20\d\d", c).group())


def with_earlier(t, path):
    """(the table, the years kept): t with the columns of the years its edition no longer gives, project by project, as the held
    table has them. A project the earlier edition did not list stays blank there."""
    if not os.path.exists(path):
        return t, []
    with open(path, encoding="utf-8", newline="") as f:
        skip = next(i for i, line in enumerate(f) if not line.startswith("#"))
    held = pd.read_csv(path, skiprows=skip, dtype=str, keep_default_na=False).set_index("entity_id")
    kept = [c for c in held.columns if c not in t.columns and re.search(r"_20\d\d(_|$)", c)]
    for c in kept:
        t[c] = t.entity_id.map(held[c]).fillna("")
    return t[laid_out(t.columns)], sorted({re.search(r"20\d\d", c).group() for c in kept})


def main(argv=None):
    ap = argparse.ArgumentParser(description="Berkeley Lab's utility-scale solar projects (Individual_Project_Data)")
    ap.add_argument("--offline", action="store_true", help="the saved data file only, no request")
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
        content, rec, listed, newest = ppa.data_file("solar", CONNECTOR, log, args.offline)
        title, page, url = listed[newest]
        retrieved, vintage = rec.get("retrieved_at") or "", ip.vintage_of(rec)
        frame = pd.read_excel(io.BytesIO(content), sheet_name=SHEET, dtype=str)
        year = year_of(frame.columns)
        t, kept = with_earlier(projects(frame, url, retrieved, vintage), os.path.join(ip.OUT_DIR, NAME + ".csv"))
        log(f"{len(t):,} projects from {title}; values of {year}" + (f"; the values of {', '.join(kept)} kept from the held table" if kept else ""))
        cap = pd.to_numeric(t.capacity_mw, errors="coerce")
        tech = t.technology.value_counts().to_dict()
        hyb = int((t.hybrid != "").sum())
        header = [
            f"Energy Research Warehouse (ERW): Berkeley Lab, utility-scale solar projects ({title}, {SHEET}) (session 939)",
            "Shape: entities (docs/datastandard.md v0). entity_id lbnl_solar:<EIA ID as LBNL writes it, suffixes kept> (none-<name> where it gives none); "
            "entity_type plant; geo US-<state>; capacity_mw the AC capacity; status empty; status_date the solar commercial operation date; the other "
            f"columns LBNL's, renamed with units: the values, LCOE and PPA price of {year}, in {year} USD/MWh, in the columns that name {year}; cf_<year> and "
            f"x_cf_<year> the capacity factor (a fraction) of 2008 to {year}.",
            f"{len(t):,} projects ({', '.join(f'{v:,} {k}' for k, v in tech.items())}), {cap.sum():,.0f} MW-AC; {hyb} with a hybrid configuration. "
            + "".join(f"The columns that name {y} are as {listed[int(y) + 1][0] if int(y) + 1 in listed else 'an earlier edition'} gave them"
                      f"{' (' + listed[int(y) + 1][2] + ')' if int(y) + 1 in listed else ''}, blank for a project it did not list. " for y in kept)
            + "Values as LBNL publishes them; a blank stays blank; nothing is filled.",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/lbnl_solar_projects.py; the data file retrieved {retrieved}, last modified {vintage}",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/<{', '.join(ppa.READERS)}>/, whichever saved the file (not in git)",
            f"Source: {SOURCE} Lawrence Berkeley National Laboratory, {title}, {page}",
            f"  access: {url}",
            "License: CC BY 4.0, as the data file's copyright notice states (Copyright The Regents of the University of California, through Lawrence "
            "Berkeley National Laboratory); cite Berkeley Lab and the report.",
        ]
        ip.write_snapshot(t, NAME, header, log, cols=list(t.columns))
        if not args.out_dir:
            ip.update_sources([dict(source=SOURCE, publisher="Lawrence Berkeley National Laboratory (Berkeley Lab)",
                                    report="Utility-Scale Solar Data Update (Individual_Project_Data)", report_url=page,
                                    document_list=ppa.FILES["solar"][0], license="public", tables=[NAME])])
        results.append(dict(table=NAME, market="all", status="ok", detail=f"{len(t):,} projects"))
        print(f"{NAME}: {len(t):,} projects, {cap.sum():,.0f} MW-AC")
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
