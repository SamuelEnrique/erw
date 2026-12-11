#!/usr/bin/env python3
"""EPA's AVoided Emissions and geneRation Tool (AVERT): the marginal CO2 rates EPA publishes for each AVERT region, and the
marginal CO2 rate of each hour of 2023 in Texas and California from AVERT's own regional data files (chain 840, session
15801: carbon at the marginal rate on the battery and generator tabs and on Decisions).

Energy Research Warehouse (ERW) connector. Two series tables:

    epa_avert_co2_rates_annual      EPA's avoided CO2 rates, one value a region, year (2017 to 2023) and resource shape,
                                    from the workbook "AVERT v4.3 Avoided Emission Rates 2017-2023 (April 2024)":
        https://www.epa.gov/system/files/documents/2024-04/avert_emission_rates_04-11-24_0.xlsx
        entity avert:<region> (avert:texas, ..., avert:national: EPA's weighted national average); variable
        co2_rate_avoided_<onshore_wind|offshore_wind|utility_pv|distributed_pv|utility_pv_storage|
        distributed_pv_storage|portfolio_ee|uniform_ee>; kgCO2/MWh (EPA's lb/MWh times 0.45359237); ts_utc the year's
        1 January; freq P1Y. EPA's "-" (no offshore wind in a region) has no row. EPA: "annual average marginal emission
        rates for specific EE/RE resources", each from a 0.5 percent displacement of the region's demand shaped as the
        resource; the EE and distributed PV rates already carry transmission and distribution losses (per retail MWh).

    epa_avert_marginal_co2_hourly   the marginal CO2 rate of each hour of 2023, avert:texas and avert:california, from
                                    the 2023 regional data files (RDFs) EPA publishes for AVERT v4.3:
        https://www.epa.gov/system/files/documents/2024-04/avert-rdf-2023-epa_netgen_pmvocnh3-texas-20240223-2023.xlsx
        https://www.epa.gov/system/files/documents/2024-04/avert-rdf-2023-epa_netgen_pmvocnh3-california-20240223-1159.xlsx
        variable co2_rate_marginal; kgCO2/MWh of fossil net generation displaced; ts_utc the hour's start (the RDF's
        hours are local standard time: UTC-6 in Texas, UTC-8 in California, 24 hours every day); freq PT1H.

How an hour's rate is computed, by AVERT's own displacement (AVERT User Manual v4.3): an RDF gives, for every fossil
unit of the region, its expected generation (MW) and CO2 (short tons, ozone season May to September and the rest of the
year apart) at each of the region's load bin edges (regional fossil load, MW), and the region's fossil load in each
hour of the year. At the hour's load L, the region's CO2 and generation are each unit's values interpolated linearly
between the bin edges and summed; the hour's marginal rate is the CO2 removed over the generation removed when L falls
by a flat displacement d (0.5 percent of the year's mean load, as EPA's rates assume):

    rate(h) = [CO2(L_h) - CO2(L_h - d)] / [GEN(L_h) - GEN(L_h - d)] x 907.18474 kg per short ton

The check, before anything is written: the same displacement in every hour of the year gives a rate per MWh of
generation that must equal EPA's published 2023 uniform EE rate for the region, brought from retail to generation by
EPA's own ratio of its distributed to utility PV rates (EPA's transmission and distribution adjustment), to within 1
percent. On 10 December 2026: Texas 1,234.55 lb/MWh against 1,236.65 (-0.17 percent), California 947.13 against
947.05 (+0.01 percent). A region that misses refuses the table.

AVERT models fossil units only: an hour in which a non-fossil resource is on the margin (solar curtailed, hydro
dispatched) is still given a fossil unit's rate. EPA's own words on its rates: for quick estimates; "not a tool for
emissions accounting". Nothing is filled: an hour with no generation change has no row.

    python warehouse/connectors/epa_avert.py [--offline] [--out-dir DIR]

Ceiling: three requests (one workbook, two RDFs), none while the saved files are on the machine. License: public (EPA,
a U.S. government work; the robots file and the AVERT pages read on 10 December 2026, runs/license_reads/s15801).
"""

import argparse
import datetime as dt
import io
import os
import re
import sys
import traceback

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_prices as ip  # noqa: E402

CONNECTOR = "epa_avert"
ANNUAL = "epa_avert_co2_rates_annual"
HOURLY = "epa_avert_marginal_co2_hourly"
SOURCE_RATES = "epa:avert_rates"
SOURCE_RDF = "epa:avert_rdf"
PAGE_RATES = "https://www.epa.gov/avert/avoided-emission-rates-generated-avert"
PAGE_RDF = "https://www.epa.gov/avert/download-avert"
URL_RATES = "https://www.epa.gov/system/files/documents/2024-04/avert_emission_rates_04-11-24_0.xlsx"
RDF = {"texas": ("https://www.epa.gov/system/files/documents/2024-04/avert-rdf-2023-epa_netgen_pmvocnh3-texas-20240223-2023.xlsx", -6),
       "california": ("https://www.epa.gov/system/files/documents/2024-04/avert-rdf-2023-epa_netgen_pmvocnh3-california-20240223-1159.xlsx", -8)}
RDF_YEAR = 2023
UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-connector/0.1; +https://github.com/SamuelEnrique/erw)"}
LB_KG, SHORT_TON_KG = 0.45359237, 907.18474
DISPLACE = 0.005            # EPA's rates: a 0.5 percent displacement of the region's demand
CHECK_PCT = 1.0             # the uniform displacement against EPA's uniform EE rate, at generation
RESOURCES = {"Onshore Wind": "onshore_wind", "Offshore Wind": "offshore_wind", "Utility PV": "utility_pv",
             "Distributed PV": "distributed_pv", "Utility PV-Plus-Storage": "utility_pv_storage",
             "Distributed PV-Plus-Storage": "distributed_pv_storage", "Portfolio EE": "portfolio_ee", "Uniform EE": "uniform_ee"}
REGIONS = ["California", "Carolinas", "Central", "Florida", "Mid-Atlantic", "Midwest", "New England", "New York",
           "Northwest", "Rocky Mountains", "Southeast", "Southwest", "Tennessee", "Texas"]


def slug(name):
    return re.sub(r"[^a-z0-9]+", "_", name.strip().lower()).strip("_")


def rates_of_sheet(raw, year):
    """{(region slug, resource slug): lb/MWh} from one year's sheet: the national row of 'National Weighted Averages' and
    the region rows under the header 'Avoided CO2 Rate (lb/MWh)'. A missing header or region stops the run."""
    cells = raw.astype(str)
    out = {}
    nat = [i for i in range(len(raw)) if cells.iat[i, 0].strip() == "Avoided CO2 Rate"]
    hdr = [i for i in range(len(raw)) if cells.iat[i, 0].strip().startswith("Avoided CO2 Rate (lb/MWh)")]
    if len(nat) != 1 or len(hdr) != 1:
        raise RuntimeError(f"sheet {year}: {len(nat)} national CO2 rows and {len(hdr)} regional CO2 headers (one each expected)")
    for start, rows in ((nat[0] - 1, [nat[0]]), (hdr[0] + 1, None)):
        names = {}
        for j in range(1, raw.shape[1]):
            v = cells.iat[start, j].strip()
            if v in RESOURCES:
                names[j] = RESOURCES[v]
            elif names:
                break                     # the CO2 block ends where the next pollutant's columns begin
        if "uniform_ee" not in names.values():
            raise RuntimeError(f"sheet {year}: the resource columns of the CO2 block were not found at row {start}")
        if rows is None:
            rows = list(range(start + 1, start + 1 + len(REGIONS)))
            got = [cells.iat[i, 0].strip() for i in rows]
            if got != REGIONS:
                raise RuntimeError(f"sheet {year}: the regions are {got}, not AVERT's fourteen")
        for i in rows:
            region = "national" if cells.iat[i, 0].strip() == "Avoided CO2 Rate" else slug(cells.iat[i, 0])
            for j, res in names.items():
                v = pd.to_numeric(raw.iat[i, j], errors="coerce")
                if pd.notna(v):
                    if (region, res) in out:
                        raise RuntimeError(f"sheet {year}: {region} {res} given twice")
                    out[(region, res)] = float(v)
    return out


def annual_table(content, base):
    xl = pd.ExcelFile(io.BytesIO(content))
    years = sorted(int(s) for s in xl.sheet_names if re.fullmatch(r"20\d\d", s.strip()))
    if not years or years[-1] != RDF_YEAR:
        raise RuntimeError(f"the workbook's year sheets are {years}; {RDF_YEAR} expected last")
    rows, by_year = [], {}
    for y in years:
        r = rates_of_sheet(xl.parse(str(y), header=None), y)
        by_year[y] = r
        for (region, res), lb in sorted(r.items()):
            name = "National (EPA's weighted average)" if region == "national" else next(n for n in REGIONS if slug(n) == region)
            rows.append(dict(base, entity=f"avert:{region}", variable=f"co2_rate_avoided_{res}", ts_utc=f"{y}-01-01T00:00:00Z",
                             value=round(lb * LB_KG, 6), unit="kgCO2/MWh", freq="P1Y", geo="", market="", node=name))
    return pd.DataFrame(rows), by_year


def rdf_rates(content, region, tz_hours, published):
    """(hourly frame, check line) for one region's RDF. published: EPA's 2023 rates of the region in lb/MWh."""
    df = pd.read_excel(io.BytesIO(content), sheet_name="Data", header=None)
    if str(df.iat[1, 14]).strip() != "Load bin edge value (MW)":
        raise RuntimeError(f"{region}: the load bin edges are not where AVERT v4.3's RDF holds them")
    edges = pd.to_numeric(df.iloc[1, 15:], errors="coerce").dropna().to_numpy(dtype=float)
    if len(edges) < 10 or not np.all(np.diff(edges) > 0):
        raise RuntimeError(f"{region}: {len(edges)} load bin edges, not increasing")
    head = [str(x).strip() for x in df.iloc[2, 0:6]]
    if head != ["Hour of Year", "Year", "Month", "Day", "Hour", "Regional Load (MW)"]:
        raise RuntimeError(f"{region}: the hour columns are {head}")
    hours = df.iloc[3:, 0:6]
    hours = hours[pd.to_numeric(hours[0], errors="coerce").notna()].astype(float)
    hours.columns = ["hoy", "year", "month", "day", "hour", "load"]
    if len(hours) != 8760 or set(hours.year) != {RDF_YEAR} or hours.groupby(["month", "day"]).size().nunique() != 1:
        raise RuntimeError(f"{region}: {len(hours)} hours of years {sorted(set(hours.year))}; 8,760 hours of {RDF_YEAR}, 24 a day, expected")
    labels = df[7].astype(str).str.strip()
    starts = {v: i for i, v in labels.items() if v.startswith("Data:")}

    def block(name):
        if name not in starts:
            raise RuntimeError(f"{region}: the block '{name}' is not in the RDF")
        i = starts[name]
        later = sorted(j for j in starts.values() if j > i)
        b = df.iloc[i + 3:(later[0] if later else len(df)), 15:15 + len(edges)]
        return b[b.notna().any(axis=1)].apply(pd.to_numeric, errors="coerce").fillna(0.0).to_numpy().sum(axis=0)

    gen = block("Data: Generation (MW)")
    co2 = {True: block("Data: CO2 Ozone Season (Tons)"), False: block("Data: CO2 Not Ozone Season (Tons)")}
    L = hours["load"].to_numpy()
    oz = hours["month"].between(5, 9).to_numpy()
    d = DISPLACE * L.mean()

    def at(x):
        e = np.where(oz, np.interp(x, edges, co2[True]), np.interp(x, edges, co2[False]))
        return e, np.interp(x, edges, gen)

    e1, g1 = at(L)
    e0, g0 = at(L - d)
    de, dg = e1 - e0, g1 - g0
    uniform_lb = de.sum() * SHORT_TON_KG / dg.sum() / LB_KG
    td = published["distributed_pv"] / published["utility_pv"]
    want = published["uniform_ee"] / td
    gap = 100 * (uniform_lb / want - 1)
    check = (f"{region}: a flat {d:,.1f} MW displacement in every hour of {RDF_YEAR} gives {uniform_lb:,.2f} lb/MWh at generation; "
             f"EPA's {RDF_YEAR} uniform EE rate {published['uniform_ee']:,.2f} lb/MWh at retail over EPA's distributed to utility PV ratio "
             f"{td:.5f} is {want:,.2f}: {gap:+.2f} percent")
    if abs(gap) > CHECK_PCT:
        raise RuntimeError(f"the replication of EPA's rate misses by more than {CHECK_PCT} percent: {check}")
    local = pd.to_datetime(dict(year=hours.year.astype(int), month=hours.month.astype(int), day=hours.day.astype(int), hour=hours.hour.astype(int)))
    utc = (local - pd.Timedelta(hours=tz_hours)).dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    keep = dg > 0
    rate = np.where(keep, de * SHORT_TON_KG / np.where(keep, dg, 1.0), np.nan)
    out = pd.DataFrame(dict(ts_utc=utc.to_numpy(), value=np.round(rate, 4)))[keep]
    return out, check, d


def main(argv=None):
    ap = argparse.ArgumentParser(description="EPA's AVERT marginal CO2 rates")
    ap.add_argument("--offline", action="store_true", help="the saved files only, no request")
    ap.add_argument("--out-dir", help="a trial: the tables under this folder, not warehouse/output")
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

    def get(url):
        hit = ip.raw_cached(CONNECTOR, url)
        if hit:
            log(f"  saved file reused: {hit[1]['file']}")
            return hit
        return ip.fetch_raw(CONNECTOR, url, log, offline=args.offline, headers=UA, timeout=600)

    by_year = None
    try:
        content, rec = get(URL_RATES)
        base = dict(source=SOURCE_RATES, source_url=URL_RATES, retrieved_at=rec.get("retrieved_at") or "", vintage=ip.vintage_of(rec))
        s, by_year = annual_table(content, base)
        s = s[ip.SERIES_COLS].sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True)
        tx = by_year[RDF_YEAR][("texas", "utility_pv")] * LB_KG
        header = [
            "Energy Research Warehouse (ERW): EPA, AVERT v4.3 avoided CO2 rates by region, year and resource shape, 2017 to 2023 (chain 840, session 15801)",
            "Shape: series (docs/datastandard.md v0). entity avert:<region> or avert:national (EPA's weighted average); variable co2_rate_avoided_<resource>, "
            "resource one of onshore_wind, offshore_wind, utility_pv, distributed_pv, utility_pv_storage, distributed_pv_storage, portfolio_ee, uniform_ee; "
            "kgCO2/MWh (EPA's lb/MWh times 0.45359237); ts_utc the year's 1 January; freq P1Y; geo empty; node the region's name.",
            f"{s.entity.nunique()} entities, years {s.ts_utc.str[:4].min()} to {s.ts_utc.str[:4].max()}, {len(s)} rows. Texas {RDF_YEAR}, utility PV: {tx:,.2f} kgCO2/MWh. "
            "EPA's '-' (no offshore wind) has no row. EE and distributed PV rates are per retail MWh (EPA adjusts them for T&D losses). Nothing is filled.",
            "EPA: annual average marginal emission rates from a 0.5 percent displacement of each region's demand; for quick estimates, not emissions accounting.",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/epa_avert.py; the workbook retrieved {base['retrieved_at']}, last modified {base['vintage']}",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
            f"Source: {SOURCE_RATES} U.S. Environmental Protection Agency, AVERT v4.3 Avoided Emission Rates 2017-2023 (April 2024), {PAGE_RATES}",
            f"  access: {URL_RATES}",
            "License: public (a work of the U.S. government; cite EPA, AVERT).",
        ]
        ip.write_snapshot(s, ANNUAL, header, log, ip.SERIES_COLS)
        results.append(dict(table=ANNUAL, market="all", status="ok", detail=f"{len(s)} rows"))
        print(f"{ANNUAL}: {len(s)} rows, {s.entity.nunique()} entities")
    except Exception:
        tb = ip.redact(traceback.format_exc())
        log(f"{ANNUAL} FAILED, no output file written:\n{tb}")
        print(f"{CONNECTOR} {ANNUAL} FAILED, no output file written: {tb.strip().splitlines()[-1]}", file=sys.stderr)
        results.append(dict(table=ANNUAL, market="all", status="failed", detail=tb.strip().splitlines()[-1][:300]))
    try:
        if by_year is None:
            raise RuntimeError(f"the published rates were not read, so the RDFs cannot be checked against them; nothing written")
        frames, checks, recs = [], [], []
        for region, (url, tz) in RDF.items():
            content, rec = get(url)
            recs.append((region, url, rec))
            pub = {res: by_year[RDF_YEAR][(region, res)] for res in ("uniform_ee", "distributed_pv", "utility_pv")}
            h, check, d = rdf_rates(content, region, tz, pub)
            log("  " + check)
            checks.append(check)
            h = h.assign(entity=f"avert:{region}", variable="co2_rate_marginal", unit="kgCO2/MWh", freq="PT1H", geo="", market="",
                         node=f"{region.title()} AVERT region, {RDF_YEAR} fleet", source=SOURCE_RDF, source_url=url,
                         retrieved_at=rec.get("retrieved_at") or "", vintage=ip.vintage_of(rec))
            frames.append(h)
        s = pd.concat(frames, ignore_index=True)[ip.SERIES_COLS].sort_values(["entity", "ts_utc"]).reset_index(drop=True)
        means = "; ".join(f"{e.split(':')[1]} {g.value.mean():,.1f}" for e, g in s.groupby("entity"))
        header = [
            f"Energy Research Warehouse (ERW): the marginal CO2 rate of each hour of {RDF_YEAR}, Texas and California, by AVERT's displacement on EPA's AVERT v4.3 regional data files (chain 840, session 15801)",
            "Shape: series (docs/datastandard.md v0). entity avert:texas, avert:california; variable co2_rate_marginal (kgCO2 per MWh of fossil net generation displaced); "
            f"ts_utc the hour's start (the RDF's local standard hours: UTC-6 Texas, UTC-8 California); freq PT1H; node the region and fleet year.",
            f"Method: each fossil unit's CO2 and generation interpolated between the load bin edges at the hour's regional fossil load L and at L - d (d = {DISPLACE * 100:.1f} percent of the year's mean load); rate = dCO2 / dGEN. Mean of the hours: {means} kgCO2/MWh.",
            "Checked against EPA's own published rate before writing: " + " | ".join(checks),
            "AVERT models fossil units only: an hour with a non-fossil resource on the margin (curtailed solar, hydro) still gets a fossil rate. Nothing is filled.",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/epa_avert.py; " + "; ".join(f"{r} RDF retrieved {rec.get('retrieved_at')}, last modified {ip.vintage_of(rec)}" for r, _, rec in recs),
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
            f"Source: {SOURCE_RDF} U.S. Environmental Protection Agency, AVERT v4.3 regional data files for {RDF_YEAR} (April 2024), {PAGE_RDF}",
        ] + [f"  access: {u}" for _, u, _ in recs] + [
            "Method note: docs/methods/avert_marginal.md",
            "License: public (a work of the U.S. government; cite EPA, AVERT).",
        ]
        ip.write_snapshot(s, HOURLY, header, log, ip.SERIES_COLS)
        results.append(dict(table=HOURLY, market="all", status="ok", detail=f"{len(s)} rows"))
        print(f"{HOURLY}: {len(s)} rows; " + " | ".join(checks))
    except Exception:
        tb = ip.redact(traceback.format_exc())
        log(f"{HOURLY} FAILED, no output file written:\n{tb}")
        print(f"{CONNECTOR} {HOURLY} FAILED, no output file written: {tb.strip().splitlines()[-1]}", file=sys.stderr)
        results.append(dict(table=HOURLY, market="all", status="failed", detail=tb.strip().splitlines()[-1][:300]))
    if not args.out_dir:
        ok = [r["table"] for r in results if r["status"] == "ok"]
        entries = []
        if ANNUAL in ok:
            entries.append(dict(source=SOURCE_RATES, publisher="U.S. Environmental Protection Agency (EPA)", report="AVERT v4.3 Avoided Emission Rates 2017-2023",
                                report_url=PAGE_RATES, document_list=URL_RATES, license="public", tables=[ANNUAL]))
        if HOURLY in ok:
            entries.append(dict(source=SOURCE_RDF, publisher="U.S. Environmental Protection Agency (EPA)", report=f"AVERT v4.3 regional data files {RDF_YEAR}",
                                report_url=PAGE_RDF, document_list=PAGE_RDF, license="public", tables=[HOURLY]))
        if entries:
            ip.update_sources(entries)
        ip.write_status(CONNECTOR, run_id, results)
    log.close()
    return 0 if all(r["status"] == "ok" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
