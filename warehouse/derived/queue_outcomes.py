#!/usr/bin/env python3
"""What became of the requests in the US interconnection queues, by the year they entered (chain 975, session 31003).

Energy Research Warehouse (ERW), derived. Method: docs/methods/queue_outcomes.md. One `series` table, freq P1Y:

    queue_outcomes_annual

Two kinds of rows:

    cohort_*      an exact count over lbnl_interconnection_queue: for requests that entered in year Y, how many (and
                  how many MW) were withdrawn, operating, active or suspended at the end of 2025. No withdrawal date
                  is used. US total and four regions: ERCOT, CAISO, and Berkeley Lab's West and Southeast outside the ISOs.
    the others    Berkeley Lab's own figures, read from its workbook: capacity withdrawn by year of the withdrawal date
                  (sheet 22, only the 64 percent of withdrawn requests that give one) and the year-end balance of 2025
                  (sheet 06, whose last line is the "more than 750 GW").

The build stops unless its counts equal Berkeley Lab's own sheets 23 (status by entry year), 25 (by region, 2000 to 2020)
and 22, count for count and to 0.1 MW. Rows for PJM, MISO, NYISO, ISO-NE and SPP are never written.

    python warehouse/derived/queue_outcomes.py [--in-dir DIR] [--workbook FILE] [--out-dir DIR]

--workbook: the Queued Up data file as published; without it, the copy the connector saved, else one download.
"""

import argparse
import datetime as dt
import os
import sys
import traceback

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "connectors"))
import iso_prices as ip  # noqa: E402
import lbnl_queues as lq  # noqa: E402

NAME = "queue_outcomes_annual"
INPUT = "lbnl_interconnection_queue"
SOURCE = "erw:queue_outcomes_annual"
METHOD = "docs/methods/queue_outcomes.md"
METHOD_URL = "https://github.com/SamuelEnrique/erw/blob/main/docs/methods/queue_outcomes.md"
STATUSES = ["withdrawn", "operational", "active", "suspended"]
WORD = {"withdrawn": "withdrawn", "operational": "operating", "active": "active", "suspended": "suspended"}
# Berkeley Lab's status-by-entry-year tables leave out the balancing areas that do not give "comprehensive status
# information" and keep 33 outside the ISOs, without naming them. These fifteen are the ones left out: every one of them
# is needed, and with them left out the counts and MW of sheet 23 are met in every year (check() holds it).
NOT_COMPREHENSIVE = ["AEC", "CPUD", "CSU", "GrantPUD", "IID", "N-C", "PSCo", "SMUD", "SRP_Gila", "SRP_SWV", "TEP", "TPU",
                     "WAPA-DSW", "WAPA-MPP", "WAPA-SN"]
REGIONS = {"ERCOT": ("queue:ercot:all", "US-TX"), "CAISO": ("queue:caiso:all", "US-CA"),
           "West": ("queue:west:all", ""), "Southeast": ("queue:southeast:all", "")}
US = ("queue:us:all", "US")
FIRST_ENTRY_YEAR = 2003  # Berkeley Lab's own completion trend starts here; before it CAISO and ERCOT hold 0 to 8 requests a year
LAST = 2025
MIN_IN_REGION = 10       # a region counts as held in a year with at least this many requests
MIN_REGIONS = 6          # of nine: a US year (and every later one) needs this many regions held
MIN_COHORT = 30          # a region's own row needs this many requests in the year


def read_queue(path):
    d = pd.read_csv(path, skiprows=ip_header_rows(path), dtype=str, keep_default_na=False,
                    usecols=["q_status", "region", "lbnl_entity", "q_year", "wd_date", "capacity_mw"])
    d["year"] = pd.to_numeric(d["q_year"], errors="coerce")
    d["mw"] = pd.to_numeric(d["capacity_mw"], errors="coerce")
    d["wd_year"] = pd.to_numeric(d["wd_date"].str[:4], errors="coerce")
    if d["mw"].isna().any():
        raise RuntimeError(f"{int(d['mw'].isna().sum())} requests without a capacity: the MW shares would be of a part")
    return d


def ip_header_rows(path):
    with open(path, encoding="utf-8") as f:
        n = 0
        for line in f:
            if not line.startswith("#"):
                return n
            n += 1
    return n


def comprehensive(d):
    """The requests Berkeley Lab counts by status: known status, balancing areas with comprehensive status."""
    return d[d["q_status"].isin(STATUSES) & ~d["lbnl_entity"].isin(NOT_COMPREHENSIVE)]


def by_status(d, key):
    n = d.pivot_table(index=key, columns="q_status", values="mw", aggfunc="count").reindex(columns=STATUSES)
    m = d.pivot_table(index=key, columns="q_status", values="mw", aggfunc="sum").reindex(columns=STATUSES)
    return n.fillna(0), m.fillna(0)


def held_from(counts, first, last=LAST):
    """The first year from which, in it and every later year, MIN_REGIONS regions hold MIN_IN_REGION requests."""
    held = (counts.reindex(range(first, last + 1)).fillna(0) >= MIN_IN_REGION).sum(axis=1)
    start = last + 1
    for y in range(last, first - 1, -1):
        if held[y] < MIN_REGIONS:
            break
        start = y
    return start, held


def sheet(path, prefix):
    x = pd.ExcelFile(path)
    name = [s for s in x.sheet_names if s.startswith(prefix)]
    if len(name) != 1:
        raise RuntimeError(f"the workbook has {len(name)} sheets named {prefix}")
    return x.parse(name[0], header=None)


def table_after(t, label):
    """The rows under the cell `label` of the first column, to the first empty cell."""
    at = t.index[t[0].astype(str).str.strip() == label]
    if len(at) != 1:
        raise RuntimeError(f"the sheet has {len(at)} cells {label!r} in its first column")
    b = t.loc[at[0]:].reset_index(drop=True)
    end = b.index[b[0].isna()]
    return b.iloc[: end[0] if len(end) else len(b)]


def published(path):
    """Berkeley Lab's sheets 06, 22, 23 and 25: {balance: GW by category, withdrawn, n23, m23, n25, m25}."""
    b = table_after(sheet(path, "06."), "Category")
    balance = {str(r[0]).strip(): float(r[1]) for _, r in b.iloc[1:].iterrows()}
    w = table_after(sheet(path, "22."), "Withdrawn Year").iloc[1:, :3].astype(float).set_index(0)
    w.columns = ["n", "gw"]
    out = {"balance": balance, "withdrawn": w}
    for tag, pre, lab in (("23", "23.", "Request Year"), ("25", "25.", "Region")):
        t = table_after(sheet(path, pre), lab)
        head = [str(v).strip() for v in t.iloc[0]]
        second = head.index(lab, 1)
        parts = []
        for at in (0, second):
            p = t.iloc[1:, at:at + 5].copy()
            p.columns = [lab] + [h.lower() for h in head[at + 1:at + 5]]
            parts.append(p.set_index(lab)[STATUSES].apply(pd.to_numeric).fillna(0.0))
        n, m = parts if tag == "23" else parts[::-1]  # sheet 25 gives the capacity first
        out["n" + tag], out["m" + tag] = n, m
    return out


def same(a, b, what, tol):
    b = b.reindex(index=a.index, columns=a.columns)
    worst = (a - b).abs().max().max()
    if not worst <= tol or b.isna().any().any():
        raise RuntimeError(f"{what}: the count over the file differs from Berkeley Lab's own by {worst}")


def check(d, pub):
    """The counts over the public file against Berkeley Lab's own sheets. Raises on any difference."""
    c = comprehensive(d)
    n, m = by_status(c[c["year"].between(2000, LAST)], "year")
    n.index = n.index.astype(int)
    m.index = m.index.astype(int)
    same(n, pub["n23"], "requests by entry year (sheet 23)", 0)
    same(m, pub["m23"], "MW by entry year (sheet 23)", 0.1)
    n, m = by_status(c[c["year"].between(2000, 2020)], "region")
    same(n, pub["n25"], "requests by region (sheet 25)", 0)
    same(m, pub["m25"], "MW by region (sheet 25)", 0.1)
    w = d[(d["q_status"] == "withdrawn") & d["wd_year"].between(2000, LAST)].groupby("wd_year")["mw"].agg(["count", "sum"])
    same(w["count"].to_frame("n"), pub["withdrawn"][["n"]], "dated withdrawals (sheet 22)", 0)
    same((w["sum"] / 1000).to_frame("gw"), pub["withdrawn"][["gw"]], "GW of dated withdrawals (sheet 22)", 0.0001)


def cohort_rows(d):
    c = comprehensive(d)
    counts = c.pivot_table(index="year", columns="region", values="mw", aggfunc="count").fillna(0)
    start, held = held_from(counts, 2000)
    start = max(start, FIRST_ENTRY_YEAR)
    rows = []
    frames = [(US, c)] + [(REGIONS[r], c[c["region"] == r]) for r in REGIONS]
    for (entity, geo), g in frames:
        n, m = by_status(g[g["year"].between(start, LAST)], "year")
        for y in n.index:
            tn, tm = int(n.loc[y].sum()), float(m.loc[y].sum())
            if entity != US[0] and tn < MIN_COHORT:
                continue
            add = lambda v, x, u: rows.append((entity, geo, int(y), v, x, u))  # noqa: E731
            add("cohort_requests", tn, "count")
            add("cohort_mw", round(tm, 2), "MW")
            for s in STATUSES:
                add(f"cohort_{WORD[s]}_requests", int(n.loc[y, s]), "count")
                add(f"cohort_{WORD[s]}_mw", round(float(m.loc[y, s]), 2), "MW")
                add(f"cohort_{WORD[s]}_requests_pct", round(100 * n.loc[y, s] / tn, 4), "pct")
                add(f"cohort_{WORD[s]}_mw_pct", round(100 * m.loc[y, s] / tm, 4), "pct")
            if entity == US[0]:
                add("cohort_regions_held", int(held[y]), "count")
    return rows


def published_rows(d, pub):
    w = d[(d["q_status"] == "withdrawn")]
    counts = w.pivot_table(index="wd_year", columns="region", values="mw", aggfunc="count").fillna(0)
    start, held = held_from(counts, 2000)
    rows = []
    add = lambda y, v, x, u: rows.append((US[0], US[1], int(y), v, x, u))  # noqa: E731
    for y in range(start, LAST + 1):
        add(y, "withdrawn_dated_requests", int(pub["withdrawn"].loc[y, "n"]), "count")
        add(y, "withdrawn_dated_mw", round(1000 * pub["withdrawn"].loc[y, "gw"], 1), "MW")
        add(y, "withdrawn_dated_regions_held", int(held[y]), "count")
    b = pub["balance"]
    want = {"Active (2024)": (2024, "active_year_end_mw", 1), "Suspended (2024)": (2024, "suspended_year_end_mw", 1),
            "New additions (2025)": (2025, "entered_mw", 1), "Active (2025)": (2025, "active_year_end_mw", -1),
            "Suspended (2025)": (2025, "suspended_year_end_mw", -1), "Online (2025)": (2025, "online_mw", -1),
            "Withdrawn (2025, implied)": (2025, "withdrawn_implied_mw", 1)}
    if set(b) != set(want):
        raise RuntimeError(f"sheet 06 names other categories than expected: {sorted(b)}")
    left = sum(v for k, v in b.items() if not k.startswith("Withdrawn"))
    if abs(left - b["Withdrawn (2025, implied)"]) > 0.05:
        raise RuntimeError(f"sheet 06 does not add up: {left} against {b['Withdrawn (2025, implied)']}")
    for k, (y, v, sign) in want.items():
        add(y, v, round(1000 * sign * b[k], 1), "MW")
    return rows


def frame(cohort, pub, retrieved, vintage):
    out = []
    for rows, src, url, vin in ((cohort, SOURCE, METHOD_URL, ""), (pub, lq.SOURCE, lq.URL, vintage)):
        for entity, geo, y, v, x, u in rows:
            out.append({"entity": entity, "variable": v, "ts_utc": f"{y}-01-01T00:00:00Z", "value": x, "unit": u, "freq": "P1Y",
                        "geo": geo, "market": "", "node": "", "source": src, "source_url": url, "retrieved_at": retrieved, "vintage": vin})
    s = pd.DataFrame(out, columns=ip.SERIES_COLS).sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True)
    if s.duplicated(["entity", "variable", "ts_utc"]).any():
        raise RuntimeError("a key is written twice")
    return s


def workbook(path, log):
    """(path, retrieved, last modified) of Berkeley Lab's workbook: the one named, the one saved, or one download."""
    if path:
        return path, dt.datetime.fromtimestamp(os.path.getmtime(path), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), ""
    got = lq.saved()
    if not got:
        import requests
        ip.RAW.open("lbnl_queues", dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ"))
        r = ip.with_retries("LBNL data file", lambda: requests.get(lq.URL, timeout=600), log)
        if r.status_code != 200 or r.content[:2] != b"PK":
            raise RuntimeError(f"LBNL data file: HTTP {r.status_code}, not an xlsx")
        got = lq.saved()
        if not got:
            raise RuntimeError("the download was not saved")
    return got


def main(argv=None):
    ap = argparse.ArgumentParser(description="Interconnection queue outcomes by entry year")
    ap.add_argument("--in-dir", help="the folder of the input table (default warehouse/output)")
    ap.add_argument("--workbook", help="Berkeley Lab's data file, already downloaded")
    ap.add_argument("--out-dir", help="a trial run: everything under this folder, nothing in warehouse/output")
    a = ap.parse_args(argv)
    in_dir = a.in_dir or ip.OUT_DIR
    if a.out_dir:
        ip.set_out_dir(a.out_dir)
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"queue_outcomes_{run_id}.log"))
    try:
        d = read_queue(os.path.join(in_dir, INPUT + ".csv"))
        path, retrieved, lm = workbook(a.workbook, log)
        pub = published(path)
        check(d, pub)
        log("the counts equal Berkeley Lab's sheets 22, 23 and 25")
        cohort, own = cohort_rows(d), published_rows(d, pub)
        s = frame(cohort, own, retrieved, "")
        no_year = int(d["year"].isna().sum())
        header = [
            "Energy Research Warehouse (ERW): What became of the requests in the US interconnection queues, by the year they entered, "
            "and Berkeley Lab's own yearly withdrawals (session 31003)",
            "Shape: series (docs/datastandard.md v0). freq P1Y: ts_utc is 1 January of the year. entity queue:<grid>:all, the us, ercot, "
            "caiso, west and southeast (outside the ISOs). cohort_*: requests that ENTERED in the year, by their status at the end of 2025 "
            "(withdrawn, operating, active, suspended; the four shares sum to 100). withdrawn_dated_*: requests WITHDRAWN in the year, only "
            "those that give a date (64 percent), so less than the year's total. withdrawn_implied_mw: Berkeley Lab's estimate of all of 2025.",
            f"Retrieved: {retrieved} (UTC), Berkeley Lab's workbook {lq.URL} (Last-Modified {lm or 'Thu, 07 May 2026 18:07:07 GMT'}); "
            f"built by warehouse/derived/queue_outcomes.py, run {run_id}",
            f"Run log: warehouse/output/logs/queue_outcomes_{run_id}.log",
            f"Source: {SOURCE} ERW derived table ({METHOD}), {METHOD_URL}",
            f"Source: {lq.SOURCE} Lawrence Berkeley National Laboratory and GridTracker, Queued Up: 2026 Edition data file, {lq.PAGE}",
            f"Derived from: {INPUT}",
            "Coverage: 33 non-ISO balancing areas and the 7 ISOs, those with comprehensive status, as Berkeley Lab counts; "
            f"{no_year} requests without an entry year are in no row. The US from {FIRST_ENTRY_YEAR}; a region's year with fewer than {MIN_COHORT} requests is not "
            "written (CAISO 2004, 2022, 2024 and 2025 among them). No row for PJM, MISO, NYISO, ISO-NE or SPP: they are in the US total only.",
            "Entry years after 2020 are not settled: many of their requests are still active, and the shares will move.",
            lq.LICENSE_LINE,
        ]
        ip.write_snapshot(s, NAME, header, log, ip.SERIES_COLS)
        ip.update_sources([dict(source=SOURCE, publisher="Energy Research Warehouse (ERW), derived",
                                report=f"Interconnection queue outcomes by entry year ({METHOD})", report_url=METHOD_URL,
                                document_list=METHOD, license="public", tables=[NAME])])
        status = [dict(table=NAME, market="", status="ok", detail=f"{len(s)} rows")]
    except Exception:
        tb = ip.redact(traceback.format_exc())
        last = tb.strip().splitlines()[-1]
        log(f"FAILED, no output file written:\n{tb}")
        print(f"queue_outcomes FAILED, no output file written: {last}", file=sys.stderr)
        status = [dict(table=NAME, market="", status="failed", detail=last[:300])]
    ip.write_status("queue_outcomes", run_id, status)
    log.close()
    return 1 if status[0]["status"] == "failed" else 0


if __name__ == "__main__":
    sys.exit(main())
