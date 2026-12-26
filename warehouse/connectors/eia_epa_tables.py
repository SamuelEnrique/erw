#!/usr/bin/env python3
"""EIA's Electric Power Annual: the capacity factors of the U.S. utility-scale fleet by energy source and technology, a
year and a month (Tables 4.8.A and 4.8.B), and the average operating heat rates of coal, petroleum, natural gas and
nuclear plants, a year (Table 8.1) (session 984, chain 055: EIA's own fleet figures beside the plant-level tables).

Energy Research Warehouse (ERW) connector. Two series tables from the Electric Power Annual's workbooks:

    https://www.eia.gov/electricity/annual/   (xls/epa_04_08_a.xlsx, epa_04_08_b.xlsx, epa_08_01.xlsx)

    eia_capacity_factors_annual    entity eia_epa_cf:<energy source>:<technology> (technology "all" where EIA gives none);
                                   variables capacity_factor (ratio) and time_adjusted_capacity (MW); ts_utc the year's 1
                                   January; freq P1Y (2015 on); geo US
    eia_capacity_factors_monthly   the same, a month (the three latest years), freq P1M
    eia_heat_rates_annual          entity eia_epa_heat_rate:<coal|petroleum|natural_gas|nuclear>; variable heat_rate; unit
                                   MMBtu/MWh (EIA's Btu per kWh over 1,000, the same figure); ts_utc the year's 1 January;
                                   freq P1Y; geo US

A heading not as read, a month not under a year, or a key given twice stops the run; a cell EIA leaves empty has no row;
nothing is filled.

    python warehouse/connectors/eia_epa_tables.py [--offline] [--table NAME]

THE MONTHS AFTER THE ANNUAL (session 31009). The Electric Power Annual comes once a year, so its months stop at the last
December. EIA's Electric Power Monthly gives the same two tables under other numbers, 6.07.A (fossil fuels) and 6.07.B (the
others), to about three months ago:

    python warehouse/connectors/eia_epa_tables.py --extend-monthly [--held FILE] [--epm-tables ab|a|b] [--offline]

keeps every row of the held table as it is and appends the months after its last one. First every month both hold is
compared: a series, a unit or a value that does not agree stops the run, and so does a gap in the months. The appended
rows carry source eia:electric_power_monthly and their own workbook's address; the header names the months EIA calls
preliminary. With one of the two tables only, the header says which series still end with the annual. A run of the annual
that would drop such months from the table on disk is refused.

Ceiling: three requests, two with --extend-monthly (the workbooks, saved in warehouse/raw/<connector>/ and reused offline). EIA's
robots file allows /electricity/. License: public (EIA, record 1 of license_reads.csv).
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

CONNECTOR = "eia_electric_power_annual"
SOURCE = "eia:electric_power_annual"
PAGE = "https://www.eia.gov/electricity/annual/"
BASE = PAGE + "xls/"
UA = {}      # chain 970: no name is sent, here or by the other connectors written since
CF, CFA, HR = "eia_capacity_factors_monthly", "eia_capacity_factors_annual", "eia_heat_rates_annual"
FREQ_OF = {CF: "P1M", CFA: "P1Y"}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
MONTH_NO = dict({m: i for i, m in enumerate(MONTHS, start=1)}, Sept=9)   # the Electric Power Monthly writes "Sept"
EPM_CONNECTOR, EPM_SOURCE = "eia_electric_power_monthly", "eia:electric_power_monthly"
EPM_PAGE = "https://www.eia.gov/electricity/monthly/"
EPM_FILES = {"a": "table_6_07_a.xlsx", "b": "table_6_07_b.xlsx"}
KEY = ["entity", "variable", "ts_utc"]
HEAT_FUELS = {"Coal": "coal", "Petroleum": "petroleum", "Natural Gas": "natural_gas", "Nuclear": "nuclear"}


def text(v):
    return "" if v is None or (isinstance(v, float) and pd.isna(v)) else re.sub(r"\s+", " ", str(v)).strip()


def slug(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def capacity_factors(d, base):
    if text(d.iloc[2, 0]) != "Year/Month" or text(d.iloc[4, 0]) != "Annual Data":
        raise RuntimeError("capacity factors: headings not as read")
    pairs, fuel = [], ""
    for j in range(1, d.shape[1], 2):
        fuel = text(d.iloc[1, j]) or fuel
        tech = text(d.iloc[2, j]) or (text(d.iloc[2, j - 1]) if j > 1 and not text(d.iloc[1, j]) and fuel == "Solar" else "")
        if text(d.iloc[3, j]) != "Time Adjusted Capacity (MW)" or text(d.iloc[3, j + 1]) != "Capacity Factor":
            raise RuntimeError(f"capacity factors: the pair at column {j} is not as read")
        pairs.append((j, fuel, tech or "all"))
    out, year = [], None
    for i in range(5, len(d)):
        label = text(d.iloc[i, 0])
        if re.fullmatch(r"\d{4}", label) and year is None:
            ts, freq = f"{label}-01-01T00:00:00Z", "P1Y"
        elif re.fullmatch(r"Year \d{4}", label):
            year = label[5:]
            continue
        elif label in MONTH_NO:
            if year is None:
                raise RuntimeError(f"a month not under a year: {label}")
            ts, freq = f"{year}-{MONTH_NO[label]:02d}-01T00:00:00Z", "P1M"
        else:
            break
        for j, f, tech in pairs:
            ent = f"eia_epa_cf:{slug(f)}:{slug(tech)}"
            for col, var, unit in ((j, "time_adjusted_capacity", "MW"), (j + 1, "capacity_factor", "ratio")):
                v = pd.to_numeric(d.iloc[i, col], errors="coerce")
                if pd.isna(v):
                    continue
                out.append(dict(base, entity=ent, variable=var, ts_utc=ts, value=float(v), unit=unit, freq=freq, geo="US", market="",
                                node=f"{f}, {tech}" if tech != "all" else f))
    return out


def preliminary_years(d):
    """The years the workbook's own note calls preliminary."""
    notes = " ".join(text(v) for v in d.iloc[:, 0] if "preliminary" in text(v))
    m = re.search(r"Values for (\d{4})(?: and (\d{4}))? are preliminary", notes)
    if not m:
        raise RuntimeError("Electric Power Monthly: the note on preliminary values is not as read")
    return [y for y in m.groups() if y]


def agreement(held, monthly):
    """Compare every month both publications hold, for the series of the monthly tables read. Returns (values compared,
    first month, last month); raises when a series, a unit or a value differs."""
    h = held.assign(value=pd.to_numeric(held["value"]))
    extra = sorted(set(monthly["entity"]) - set(h["entity"]))
    if extra:
        raise RuntimeError(f"series the held table does not have: {extra}")
    months = sorted(set(h["ts_utc"]) & set(monthly["ts_utc"]))
    if len(months) < 12:
        raise RuntimeError(f"only {len(months)} months in both publications: too few to check that they agree")
    a = h[h["ts_utc"].isin(months) & h["entity"].isin(set(monthly["entity"]))]
    both = a.merge(monthly[monthly["ts_utc"].isin(months)], on=KEY, how="outer", suffixes=("_held", "_monthly"), indicator=True)
    bad = both[(both["_merge"] != "both") | (both["unit_held"] != both["unit_monthly"]) | ((both["value_held"] - both["value_monthly"]).abs() > 1e-9)]
    if len(bad):
        raise RuntimeError(f"the two publications do not agree on {len(bad)} of {len(both)} values, nothing appended: "
                           + "; ".join(f"{r.entity} {r.variable} {r.ts_utc[:7]} held {r.value_held} monthly {r.value_monthly}" for r in bad.head(5).itertuples()))
    return len(both), months[0][:7], months[-1][:7]


def extend(held, monthly):
    """The held rows, untouched, and after them the monthly publication's months later than the held table's last."""
    last = held.loc[held["entity"].isin(set(monthly["entity"])), "ts_utc"].max()
    new = monthly[monthly["ts_utc"] > last]
    if new.empty:
        raise RuntimeError(f"the monthly publication holds no month after {last[:7]}")
    want = pd.period_range(pd.Period(last[:7], "M") + 1, pd.Period(new["ts_utc"].max()[:7], "M"), freq="M").astype(str).tolist()
    for ent, g in new.groupby("entity"):
        if sorted(set(g["ts_utc"].str[:7])) != want:
            raise RuntimeError(f"{ent}: the months after {last[:7]} are not {want[0]} to {want[-1]} without a gap")
    s = pd.concat([held, new.assign(value=new["value"].map(repr))[held.columns]], ignore_index=True)
    if s.duplicated(KEY).any():
        raise RuntimeError("an (entity, variable, ts_utc) given twice")
    return s.sort_values(KEY).reset_index(drop=True), new


def read_held(path):
    """The held table as text, so that a kept row is written back as it was."""
    if not os.path.exists(path):
        raise RuntimeError(f"no held table at {path}")
    with open(path, encoding="utf-8") as f:
        skip = 0
        for line in f:
            if not line.startswith("#"):
                break
            skip += 1
    return pd.read_csv(path, skiprows=skip, dtype=str, keep_default_na=False)


def run_extension(args, held_path, log, run_id):
    import openpyxl
    held = read_held(held_path)
    if list(held.columns) != ip.SERIES_COLS:
        raise RuntimeError(f"the held table's columns are not as written: {list(held.columns)}")
    asked = {EPM_PAGE + "xls/" + EPM_FILES[x] for x in args.epm_tables}
    unread = sorted(set(held.loc[held["source"] == EPM_SOURCE, "source_url"]) - asked)
    if unread:
        raise RuntimeError(f"the held table has months from {', '.join(unread)}, which this run would drop: read both tables")
    held = held[held["source"] == SOURCE].reset_index(drop=True)   # an earlier extension is replaced by today's edition
    out, notes, years, urls = [], [], set(), []
    for letter in args.epm_tables:
        url = EPM_PAGE + "xls/" + EPM_FILES[letter]
        content, rec = ip.fetch_raw(EPM_CONNECTOR, url, log, offline=args.offline, fresh=True, headers=UA, timeout=120)
        d = pd.read_excel(io.BytesIO(content), header=None)
        if f"Table 6.07.{letter.upper()}." not in text(d.iloc[0, 0]):
            raise RuntimeError(f"{EPM_FILES[letter]}: the title is not as read: {text(d.iloc[0, 0])!r}")
        base = dict(source=EPM_SOURCE, source_url=url, retrieved_at=rec.get("retrieved_at") or "", vintage=ip.vintage_of(rec))
        out += [r for r in capacity_factors(d, base) if r["freq"] == "P1M"]
        years |= set(preliminary_years(d))
        made = openpyxl.load_workbook(io.BytesIO(content), read_only=True).properties.created
        notes.append(f"Table 6.07.{letter.upper()} retrieved {base['retrieved_at']} (the workbook's own creation stamp {made:%Y-%m-%dT%H:%M:%SZ})")
        urls.append(url)
    monthly = pd.DataFrame(out)[ip.SERIES_COLS]
    if monthly.duplicated(KEY).any():
        raise RuntimeError("an (entity, variable, ts_utc) given twice")
    n, first, last = agreement(held, monthly)
    s, new = extend(held, monthly)
    a, b = new["ts_utc"].min()[:7], new["ts_utc"].max()[:7]
    prelim = sorted({t[:7] for t in new["ts_utc"] if t[:4] in years})
    behind = sorted(set(held["entity"]) - set(new["entity"]))
    head = [
        "Energy Research Warehouse (ERW): EIA, Electric Power Annual, Tables 4.8.A and 4.8.B, extended with EIA's Electric Power Monthly, "
        f"{' and '.join('Table 6.07.' + x.upper() for x in args.epm_tables)}: capacity factors and time adjusted capacity of U.S. utility-scale generators by energy source and technology, a month (sessions 984 and 31009)",
        "Shape: series (docs/datastandard.md v0). entity eia_epa_cf:<energy source>:<technology> ('all' where EIA gives none); variables capacity_factor "
        "(ratio) and time_adjusted_capacity (MW: summer capacity in operation the whole month); freq P1M; geo US.",
        f"{s.entity.nunique()} series; {s.ts_utc.min()[:7]} to {s.ts_utc.max()[:7]}. A cell EIA leaves empty has no row. Nothing is filled.",
        f"Months {held.ts_utc.min()[:7]} to {held.ts_utc.max()[:7]}: the Electric Power Annual, {len(held)} rows kept as held (source {SOURCE}).",
        f"Months {a} to {b}: the Electric Power Monthly, {len(new)} rows for {new.entity.nunique()} series (source {EPM_SOURCE}). "
        + (f"PRELIMINARY, in EIA's own note: {prelim[0]} to {prelim[-1]}; EIA may revise them." if prelim else "EIA calls none of them preliminary."),
    ]
    if behind:
        head.append(f"NOT EXTENDED: {len(behind)} series still end {held.ts_utc.max()[:7]}, because their Electric Power Monthly table was not read: {', '.join(behind)}.")
    head += [
        f"Checked before appending: {n} values the two publications both hold ({first} to {last}) are equal, series, unit and value.",
        f"Retrieved: {run_id} (UTC) by warehouse/connectors/eia_epa_tables.py --extend-monthly; {'; '.join(notes)}; the annual's workbooks retrieved {held.retrieved_at.max()}",
        f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
        f"Raw files: warehouse/raw/{CONNECTOR}/ and warehouse/raw/{EPM_CONNECTOR}/ (not in git)",
        f"Source: {SOURCE} U.S. Energy Information Administration, Electric Power Annual, {PAGE}",
        f"  access: {'; '.join(sorted(set(held.source_url)))}",
        f"Source: {EPM_SOURCE} U.S. Energy Information Administration, Electric Power Monthly, {EPM_PAGE}",
        f"  access: {'; '.join(urls)}",
        'License: public (a work of the U.S. government; cite "U.S. Energy Information Administration, Electric Power Annual" and "Electric Power Monthly").',
    ]
    ip.write_snapshot(s, CF, head, log, ip.SERIES_COLS)
    print(f"{CF}: {len(s)} rows ({len(new)} appended, {a} to {b}); {n} values checked equal, {first} to {last}")
    return f"{len(s)} rows, {len(new)} from the Electric Power Monthly"


def heat_rates(d, base):
    heads = [text(v) for v in d.iloc[2].tolist()]
    if heads[0] != "Year" or heads[1:5] != list(HEAT_FUELS) or "Btu per Kilowatthour" not in text(d.iloc[1, 0]):
        raise RuntimeError(f"heat rates: headings not as read: {heads}")
    out = []
    for i in range(3, len(d)):
        y = text(d.iloc[i, 0])
        if not re.fullmatch(r"\d{4}", y.replace(".0", "")):
            break
        y = y.replace(".0", "")
        for j, (name, key) in enumerate(HEAT_FUELS.items(), start=1):
            v = pd.to_numeric(d.iloc[i, j], errors="coerce")
            if pd.isna(v):
                continue
            out.append(dict(base, entity=f"eia_epa_heat_rate:{key}", variable="heat_rate", ts_utc=f"{y}-01-01T00:00:00Z", value=float(v) / 1000,
                            unit="MMBtu/MWh", freq="P1Y", geo="US", market="", node=f"{name}, average operating heat rate"))
    return out


def common(run_id, base, urls):
    return [
        f"Retrieved: {run_id} (UTC) by warehouse/connectors/eia_epa_tables.py; the workbooks retrieved {base['retrieved_at']}, last modified {base['vintage']}",
        f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
        f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
        f"Source: {SOURCE} U.S. Energy Information Administration, Electric Power Annual, {PAGE}",
        f"  access: {'; '.join(urls)}",
        'License: public (a work of the U.S. government; cite "U.S. Energy Information Administration, Electric Power Annual").',
    ]


def main(argv=None):
    ap = argparse.ArgumentParser(description="EIA's Electric Power Annual: capacity factors and heat rates")
    ap.add_argument("--offline", action="store_true", help="the saved workbooks only, no request")
    ap.add_argument("--out-dir", help="a trial: the tables under this folder, not warehouse/output")
    ap.add_argument("--table", choices=[CFA, CF, HR], action="append", help="the table(s) to write (default all three)")
    ap.add_argument("--extend-monthly", action="store_true", help=f"append the Electric Power Monthly's later months to {CF}, and nothing else")
    ap.add_argument("--held", help="with --extend-monthly: the held table to extend (default warehouse/output's)")
    ap.add_argument("--epm-tables", choices=["ab", "a", "b"], default="ab", help="with --extend-monthly: Tables 6.07.A, 6.07.B or both")
    args = ap.parse_args(argv)
    # a trial whose folder holds the table (the refresh puts the held one there, session 30103) extends that one
    held_path = args.held or next((p for p in (os.path.join(d, CF + ".csv") for d in (args.out_dir, ip.OUT_DIR) if d) if os.path.exists(p)),
                                  os.path.join(ip.OUT_DIR, CF + ".csv"))
    if args.out_dir:
        raw_dir = ip.RAW_DIR
        ip.set_out_dir(args.out_dir)
        ip.RAW_DIR = raw_dir
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"{CONNECTOR}_{run_id}.log"))
    ip.RAW.open(CONNECTOR, run_id)
    results, names = [], args.table or [CFA, CF, HR]
    if args.extend_monthly:
        names = []
        try:
            detail = run_extension(args, held_path, log, run_id)
            results.append(dict(table=CF, market="all", status="ok", detail=detail))
        except Exception:
            tb = ip.redact(traceback.format_exc())
            log(f"{CF} FAILED, no output file written:\n{tb}")
            print(f"{CF} FAILED, no output file written: {tb.strip().splitlines()[-1]}", file=sys.stderr)
            results.append(dict(table=CF, market="all", status="failed", detail=tb.strip().splitlines()[-1][:300]))
    for name in names:
        try:
            files = ["epa_04_08_a.xlsx", "epa_04_08_b.xlsx"] if name in FREQ_OF else ["epa_08_01.xlsx"]
            out, base = [], None
            for fn in files:
                content, rec = ip.fetch_raw(CONNECTOR, BASE + fn, log, offline=args.offline, headers=UA, timeout=120)
                base = dict(source=SOURCE, source_url=BASE + fn, retrieved_at=rec.get("retrieved_at") or "", vintage=ip.vintage_of(rec))
                d = pd.read_excel(io.BytesIO(content), header=None)
                out += [r for r in capacity_factors(d, base) if r["freq"] == FREQ_OF[name]] if name in FREQ_OF else heat_rates(d, base)
            s = pd.DataFrame(out)
            if s.duplicated(["entity", "variable", "ts_utc"]).any():
                raise RuntimeError("an (entity, variable, ts_utc) given twice")
            s = s[ip.SERIES_COLS].sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True)
            on_disk = os.path.join(ip.OUT_DIR, name + ".csv")
            if name == CF and os.path.exists(on_disk) and read_held(on_disk)["ts_utc"].max() > s["ts_utc"].max():
                raise RuntimeError(f"the table on disk holds months after {s.ts_utc.max()[:7]}, which the annual alone would drop: "
                                   "build the annual with --out-dir, then run --extend-monthly with --held on that file")
            if name in FREQ_OF:
                head = [
                    f"Energy Research Warehouse (ERW): EIA, Electric Power Annual, Tables 4.8.A and 4.8.B: capacity factors and time adjusted capacity of U.S. utility-scale generators by energy source and technology, a {'year' if name == CFA else 'month'} (session 984)",
                    "Shape: series (docs/datastandard.md v0). entity eia_epa_cf:<energy source>:<technology> ('all' where EIA gives none); variables capacity_factor "
                    "(ratio) and time_adjusted_capacity (MW: summer capacity in operation the whole month; a year's, the months' time weighted average); "
                    f"freq {FREQ_OF[name]}; geo US.",
                    f"{s.entity.nunique()} series; {s.ts_utc.min()[:7]} to {s.ts_utc.max()[:7]}. A cell EIA leaves empty has no row. Nothing is filled.",
                ]
            else:
                head = [
                    "Energy Research Warehouse (ERW): EIA, Electric Power Annual, Table 8.1: average operating heat rates of coal, petroleum, natural gas and nuclear plants, a year (session 984)",
                    "Shape: series (docs/datastandard.md v0). entity eia_epa_heat_rate:<coal|petroleum|natural_gas|nuclear>; variable heat_rate; unit MMBtu/MWh "
                    "(EIA's Btu per kWh over 1,000: the same figure); freq P1Y; geo US. Utility and independent power producer plants; combined heat and power and the "
                    "commercial and industrial sectors excluded, as EIA notes; nuclear the units' tested heat rate.",
                    f"Years {s.ts_utc.min()[:4]} to {s.ts_utc.max()[:4]}. Nothing is filled.",
                ]
            ip.write_snapshot(s, name, head + common(run_id, base, [BASE + f for f in files]), log, ip.SERIES_COLS)
            results.append(dict(table=name, market="all", status="ok", detail=f"{len(s)} rows"))
            print(f"{name}: {len(s)} rows, {s.entity.nunique()} series")
        except Exception:
            tb = ip.redact(traceback.format_exc())
            log(f"{name} FAILED, no output file written:\n{tb}")
            print(f"{name} FAILED, no output file written: {tb.strip().splitlines()[-1]}", file=sys.stderr)
            results.append(dict(table=name, market="all", status="failed", detail=tb.strip().splitlines()[-1][:300]))
    if not args.out_dir:
        ok = [r["table"] for r in results if r["status"] == "ok"]
        if ok and args.extend_monthly:
            ip.update_sources([dict(source=EPM_SOURCE, publisher="U.S. Energy Information Administration (EIA)",
                                    report="Electric Power Monthly (Tables 6.07.A and 6.07.B)", report_url=EPM_PAGE, document_list=EPM_PAGE,
                                    license="public", tables=[CF])])
        elif ok:
            ip.update_sources([dict(source=SOURCE, publisher="U.S. Energy Information Administration (EIA)",
                                    report="Electric Power Annual (Tables 4.8.A, 4.8.B and 8.1)", report_url=PAGE, document_list=BASE,
                                    license="public", tables=[CFA, CF, HR])])
        ip.write_status(CONNECTOR, run_id, results)
    log.close()
    return 0 if all(r["status"] == "ok" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
