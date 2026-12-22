#!/usr/bin/env python3
"""EIA's Form EIA-861M, net metering: homes with solar on net metering and their capacity, the U.S. and each state, a month,
the homes whose solar a third party owns, and the change from the month before (session 31015).

Energy Research Warehouse (ERW) connector. One series table, warehouse/output/eia_net_metering_monthly.csv, from the
U.S. Energy Information Administration's net metering workbook of the year now open:

    page   https://www.eia.gov/electricity/data/eia861m/
    file   https://www.eia.gov/electricity/data/eia861m/xls/net_metering<year>.xlsx

    entity    home_solar_monthly:<US or state>; ts_utc the month's first day, a value of the end of that month; freq P1M
    variable  homes                              residential customers with solar on net metering (count)
              homes_added                        the change of homes from the month before
              homes_added_steps_out              U.S. only: the same change without the utilities whose report stepped (STEP_*)
              capacity                           their solar capacity in AC, EIA's estimate for all utilities included (MW)
              capacity_added                     the change of capacity from the month before
              third_party_homes                  homes whose solar belongs to a company that files the form as a third party owner
              third_party_homes_added            the change of third_party_homes from the month before
              third_party_homes_added_steps_out  U.S. only: the same without the owners whose report stepped

The month is a sample of utilities, and homes is the sum of the utilities in it: EIA adds an estimate of the others to
capacity and none to homes. It is never joined to the yearly census (home_solar_net_metering_annual). EIA sets the sample
anew each year, so a January's change is written only when December and January hold the same utilities with the same data
status; else it is left out, as it is when December is not at hand. A cell EIA marks "." or "NM" has no row. A heading, a
mark or a sheet not as read, or a total that is not the sum of its parts, stops the run.

EIA keeps the files of the closed years under archive/, which its robots file disallows ("/*archive/"): this connector never
asks for them. A month the table already holds from an earlier file is kept. A person who has saved the closed years' files
by hand gives their folder with --saved (net_metering2025.xlsx, net_metering_2024.xlsx, as EIA names them).

    python warehouse/connectors/eia_net_metering_monthly.py [--offline] [--saved FOLDER] [--out-dir DIR]

Ceiling: two requests (the page and one file). License: public (EIA, record 1 of license_reads.csv).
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

NAME = "eia_net_metering_monthly"
CONNECTOR = "eia_net_metering_monthly"
HOST = "www.eia.gov"
PAGE = f"https://{HOST}/electricity/data/eia861m/"
SOURCE = "eia:eia861m:net_metering"
UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-connector/0.1; +https://github.com/SamuelEnrique/erw)"}
STATES = set("AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA "
             "RI SC SD TN TX UT VA VT WA WI WV WY".split())
MARKS = {".", "NM"}      # not reported or not applicable; not meaningful (large relative standard error)
ADJUSTMENT = 99999       # EIA's number for its own row, "Adjustment <year>": capacity only
PV = {"capacity": ("Photovoltaic", "Capacity MW", "Residential"), "homes": ("Photovoltaic", "Customers", "Residential")}
US_SHEET, STATE_SHEET, UTILITY_SHEET = "Monthly_Totals-US", "Monthly_Totals-States", "Utility_Level-States"
OWNER_SHEET, OWNER_US_SHEET = "Utility_State-TPO", "Utility_Total-TPO"
# a step: one respondent's count moves by more than this many homes and more than this share of the larger count in one month
STEP_HOMES, STEP_SHARE = 1000, 0.20


def text(v):
    return "" if v is None or (isinstance(v, float) and pd.isna(v)) else re.sub(r"\s+", " ", str(v)).strip()


def number(v, what):
    """A figure, or None for one of EIA's marks; anything else stops the run."""
    t = text(v)
    if t in MARKS:
        return None
    n = pd.to_numeric(t.replace(",", ""), errors="coerce")
    if pd.isna(n):
        raise RuntimeError(f"{what}: a value not as read: {t!r}")
    return float(n)


def sheet(frame, name, year):
    """One sheet as rows of month, geo, homes, capacity and, where the sheet has them, number, name and status. Columns are
    found by their three rows of headings."""
    top = [r for r in range(min(8, len(frame))) if text(frame.iloc[r, 0]) == "Year"]
    if len(top) != 1 or top[0] < 2:
        raise RuntimeError(f"{name}: the row of headings is not found")
    h, tech, block, cols = top[0], "", "", {}
    for c in range(frame.shape[1]):
        if text(frame.iloc[h - 2, c]):
            tech, block = text(frame.iloc[h - 2, c]), ""
        block = text(frame.iloc[h - 1, c]) or block
        low = text(frame.iloc[h, c])
        cols.setdefault(low if c < 7 and low in ("Year", "Month", "State", "Utility Number", "Utility Name", "Data Status")
                        else (tech, block, low), []).append(c)
    want = {"month": "Month", "geo": "State", "status": "Data Status", **PV}
    if name.startswith("Utility"):
        want.update(number="Utility Number", name="Utility Name")
    bad = [str(w) for w in ["Year", *want.values()] if len(cols.get(w, [])) != 1]
    if bad:
        raise RuntimeError(f"{name}: the headings are not as read: {', '.join(bad)}")
    out = []
    for r in range(h + 1, len(frame)):
        first = text(frame.iloc[r, 0])
        if not re.fullmatch(r"\d{4}", first):
            if first and not first.startswith("Note:"):
                raise RuntimeError(f"{name}: a row not as read: {first[:80]!r}")
            continue
        if int(first) != year:
            raise RuntimeError(f"{name}: a row of {first} in the file of {year}")
        row = {k: frame.iloc[r, cols[w][0]] for k, w in want.items()}
        row = {**row, "month": pd.Period(year=year, month=int(row["month"]), freq="M"), "geo": text(row["geo"]), "status": text(row["status"])}
        for k in PV:
            row[k] = number(row[k], f"{name}, {row['month']}, {row['geo']}, {k}")
        if "number" in row:
            row["number"], row["name"] = int(row["number"]), text(row["name"])
        out.append(row)
    d = pd.DataFrame(out)
    if d.empty or d.duplicated([k for k in ("month", "geo", "number") if k in d]).any():
        raise RuntimeError(f"{name}: no row, or a key given twice")
    return d


def near(a, b, tolerance, what):
    """Two series by month, the same months and the same figures within the tolerance."""
    if set(a.index) != set(b.index) or (a - b).abs().max() > tolerance:
        raise RuntimeError(f"{what}: a total is not the sum of its parts")


def read(book, year):
    """One year's workbook: its sheets, each total checked against its parts."""
    frames = pd.read_excel(io.BytesIO(book), sheet_name=None, header=None)
    names = (US_SHEET, STATE_SHEET, UTILITY_SHEET, OWNER_SHEET, OWNER_US_SHEET)
    gone = [n for n in names if n not in frames]
    if gone:
        raise RuntimeError(f"{year}: the workbook has no sheet {', '.join(gone)}")
    us, states, utilities, owners, owners_us = (sheet(frames[n], n, year) for n in names)
    if set(us["geo"]) != {"US"} or set(states["geo"]) - STATES or set(utilities["geo"]) - STATES:
        raise RuntimeError(f"{year}: a place not as read")
    total = us.set_index("month")
    near(total["homes"], states.groupby("month")["homes"].sum(), 0.5, f"{year}, homes of the states")
    near(total["homes"], utilities.groupby("month")["homes"].sum(), 0.5, f"{year}, homes of the utilities")
    # a state whose capacity EIA marks NM is in the U.S. figure and in no other: under 0.1 percent of it
    near(total["capacity"], states.groupby("month")["capacity"].sum(), total["capacity"].min() / 1000, f"{year}, capacity of the states")
    near(owners_us.groupby("month")["homes"].sum(), owners.groupby("month")["homes"].sum(), 0.5, f"{year}, homes of the third party owners")
    by = lambda d: d[d["number"] != ADJUSTMENT]  # noqa: E731
    return dict(us=us, states=states, utilities=by(utilities), owners=by(owners[owners["geo"].isin(STATES)]))


def changes(total, parts, us=False):
    """{month: change} of one place, {month: change without the steps} and the steps [(month, respondent, before, after)].
    total: {month: value}; parts: the respondents' rows. A January is left out unless its respondents, and the data status
    of each, are December's."""
    held = {m: g for m, g in parts.groupby("month")}
    added, smooth, steps = {}, {}, []
    for m in sorted(total):
        if m - 1 not in total or m - 1 not in held or m not in held:
            continue
        a, b = held[m - 1], held[m]
        if m.month == 1 and set(zip(a["number"], a["geo"], a["status"])) != set(zip(b["number"], b["geo"], b["status"])):
            continue
        added[m] = total[m] - total[m - 1]
        if us:
            pair = pd.concat([a.groupby("number")["homes"].sum().rename("a"), b.groupby("number")["homes"].sum().rename("b")], axis=1).fillna(0)
            names = {**dict(zip(a["number"], a["name"])), **dict(zip(b["number"], b["name"]))}
            move = pair["b"] - pair["a"]
            out = move[(move.abs() > STEP_HOMES) & (move.abs() > STEP_SHARE * pair.max(axis=1))]
            steps += [(m, names[n], int(pair.loc[n, "a"]), int(pair.loc[n, "b"])) for n in out.index]
            smooth[m] = added[m] - out.sum()
    return added, smooth, steps


def rows(d):
    """The table's (geo, variable, unit, month, value), and the steps of the utilities and of the owners."""
    out, steps = [], {}

    def put(geo, variable, unit, values):
        out.extend((geo, variable, unit, m, round(v, 3)) for m, v in values.items())

    owned = d["owners"].dropna(subset=["homes"])
    for geo in ["US", *sorted(set(d["states"]["geo"]))]:
        us = geo == "US"
        total = d["us"] if us else d["states"][d["states"]["geo"] == geo]
        parts = d["utilities"] if us else d["utilities"][d["utilities"]["geo"] == geo]
        for variable, unit in (("homes", "count"), ("capacity", "MW")):
            values = dict(total.dropna(subset=[variable]).set_index("month")[variable])
            added, smooth, step = changes(values, parts, us and variable == "homes")
            put(geo, variable, unit, values)
            put(geo, variable + "_added", unit, added)
            if us and variable == "homes":
                put(geo, "homes_added_steps_out", unit, smooth)
                steps["utilities"] = step
        o = owned if us else owned[owned["geo"] == geo]
        values = dict(o.groupby("month")["homes"].sum())
        added, smooth, step = changes(values, d["owners"] if us else d["owners"][d["owners"]["geo"] == geo], us)
        put(geo, "third_party_homes", "count", values)
        put(geo, "third_party_homes_added", "count", added)
        if us:
            put(geo, "third_party_homes_added_steps_out", "count", smooth)
            steps["owners"] = step
    return out, steps


def open_file(page):
    """(year, address) of the newest net metering file the page links outside archive/."""
    links = {int(y): PAGE + re.sub(r"^\./", "", h) for h, y in re.findall(r'href="((?:\./)?xls/net_metering_?(20\d\d)\.xlsx)"', page)}
    if not links:
        raise RuntimeError("the EIA-861M page links no net metering file outside archive/")
    return max(links.items())


def saved_files(folder):
    """{year: path} of the closed years' files a person saved."""
    out = {}
    for f in sorted(os.listdir(folder)):
        m = re.fullmatch(r"net_metering_?(20\d\d)\.xlsx", f)
        if m and int(m[1]) in out:
            raise RuntimeError(f"{folder}: two files of {m[1]}")
        if m:
            out[int(m[1])] = os.path.join(folder, f)
    if not out:
        raise RuntimeError(f"{folder}: no file named net_metering<year>.xlsx")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="EIA-861M: homes with solar on net metering, the U.S. and each state, a month")
    ap.add_argument("--offline", action="store_true", help="the saved page and file only, no request")
    ap.add_argument("--saved", help="a folder of the closed years' files a person saved from EIA's page")
    ap.add_argument("--out-dir", help="a trial: everything under this folder, not warehouse/output")
    args = ap.parse_args(argv)
    if args.out_dir:
        ip.set_out_dir(args.out_dir)
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"{CONNECTOR}_{run_id}.log"))
    ip.RAW.open(CONNECTOR, run_id)
    results = []
    try:
        if ip.paused(CONNECTOR) or ip.paused_host(HOST):
            raise RuntimeError(f"{HOST} is paused (warehouse/metadata/paused_sources.csv): no request made")
        page, _ = ip.fetch_raw(CONNECTOR, PAGE, log, offline=args.offline, fresh=True, pause=2, timeout=120, headers=UA)
        year, url = open_file(page.decode("utf-8", errors="replace"))
        content, rec = ip.fetch_raw(CONNECTOR, url, log, offline=args.offline, fresh=True, timeout=300, headers=UA)
        files = {year: (url, rec.get("retrieved_at") or "", ip.vintage_of(rec))}
        books = {year: read(content, year)}
        for y, path in (saved_files(args.saved) if args.saved else {}).items():
            if y in books:
                log(f"  {path}: {y} is read from EIA's page, the saved file is not used")
                continue
            with open(path, "rb") as f:
                books[y] = read(f.read(), y)
            files[y] = (f"{PAGE}archive/xls/{os.path.basename(path)}", ip.utc_iso(pd.Timestamp(os.path.getmtime(path), unit="s", tz="UTC")), "")
            log(f"  {y}: a file a person saved, {path}")
        d = {k: pd.concat([books[y][k] for y in sorted(books)], ignore_index=True) for k in books[year]}
        made, steps = rows(d)
        s = pd.DataFrame([dict(entity=f"home_solar_monthly:{g}", variable=v, ts_utc=f"{m}-01T00:00:00Z", value=x, unit=u, freq="P1M",
                               geo="US" if g == "US" else f"US-{g}", market="", node="", source=SOURCE, source_url=files[m.year][0],
                               retrieved_at=files[m.year][1], vintage=files[m.year][2]) for g, v, u, m, x in made], columns=ip.SERIES_COLS)
        path = os.path.join(ip.OUT_DIR, NAME + ".csv")
        old = ip.read_series(path) if os.path.exists(path) else s.iloc[:0]
        old = old[~old["ts_utc"].str[:4].isin({str(y) for y in books})]      # a year read now is written anew, any other is kept
        if len(old):
            s = pd.concat([old, s], ignore_index=True)
        if s.duplicated(["entity", "variable", "ts_utc"]).any():
            raise RuntimeError("an (entity, variable, ts_utc) given twice")
        s = s.sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True)
        us = s[(s["entity"] == "home_solar_monthly:US") & (s["variable"] == "homes")]
        januaries = [m for m in us["ts_utc"].str[:7] if m.endswith("-01")]
        given = set(s[(s["entity"] == "home_solar_monthly:US") & (s["variable"] == "homes_added")]["ts_utc"].str[:7])
        said = lambda k: "; ".join(f"{m} {n}, {a:,} to {b:,}" for m, n, a, b in steps[k]) or "none"  # noqa: E731
        status = "; ".join(f"{y} {', '.join(sorted(set(b['us']['status'])))}" for y, b in sorted(books.items()))
        owners = d["owners"][d["owners"]["homes"].fillna(0) > 0]["name"].drop_duplicates()
        blank = {k: sorted(set(d["states"][d["states"][k].isna()]["geo"])) for k in PV}
        header = [
            "Energy Research Warehouse (ERW): EIA, homes with solar on net metering, their capacity and the homes whose solar a third party owns, the U.S. and each state, a month (session 31015)",
            "Shape: series (docs/datastandard.md v0). entity home_solar_monthly:<US or state>; ts_utc the month's first day, a value of the end of that month; freq P1M. homes: residential customers with solar on "
            "net metering. capacity: their solar capacity, MW in AC. third_party_homes: homes whose solar belongs to a company that files the form as a third party owner. _added: the change from the month before.",
            f"Months {us['ts_utc'].min()[:7]} to {us['ts_utc'].max()[:7]}; EIA's data status: {status}. {len(old)} rows of earlier years kept from the table's previous state.",
            "A sample of utilities: homes is the sum of the utilities in it, with no estimate of the others; capacity includes EIA's estimate of the others, so the two are not divided. "
            "Never joined to the yearly census (home_solar_net_metering_annual).",
            "January: EIA sets the sample anew each year, so a January's change is written only when December's utilities and their data status are the same; left out for the U.S.: "
            f"{', '.join(m for m in januaries if m not in given) or 'none'}.",
            f"Steps of a report, not homes (one respondent, over {STEP_HOMES:,} homes and over {STEP_SHARE:.0%} of the larger count in a month): utilities: {said('utilities')}; third party owners: {said('owners')}. "
            "homes_added and third_party_homes_added hold them; the U.S. variables ending _steps_out leave these respondents out in that month.",
            f"Third party owners with homes: {', '.join(sorted(owners)).rstrip('.')}. Other owners do not file the form. A home here is also in homes when its utility is in the sample. Puerto Rico is in no figure.",
            f"EIA's marks \".\" and \"NM\" have no row: homes {', '.join(blank['homes']) or 'none'}; capacity {', '.join(blank['capacity']) or 'none'}. Nothing is filled.",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/eia_net_metering_monthly.py; files: " + "; ".join(f"{y} {u}, {r}, Last-Modified {v or 'not known'}" for y, (u, r, v) in sorted(files.items())),
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
            f"Source: {SOURCE} U.S. Energy Information Administration, Form EIA-861M, net metering, {PAGE}",
            'License: public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861M").',
        ]
        ip.write_snapshot(s, NAME, header, log, ip.SERIES_COLS)
        if not args.out_dir:
            ip.update_sources([dict(source=SOURCE, publisher="U.S. Energy Information Administration (EIA)", report="Form EIA-861M, net metering, monthly",
                                    report_url=PAGE, document_list=PAGE, license="public", tables=[NAME])])
        results.append(dict(table=NAME, market="all", status="ok", detail=f"{len(s):,} rows"))
        print(f"{NAME}: {len(s):,} rows, {s['entity'].nunique()} places, {us['ts_utc'].min()[:7]} to {us['ts_utc'].max()[:7]}")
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
