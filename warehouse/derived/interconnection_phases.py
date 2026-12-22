#!/usr/bin/env python3
"""How long the two halves of connecting a US power project take, by year (chain 975, session 31017).

Energy Research Warehouse (ERW), derived. Method: docs/methods/interconnection_phases_annual.md. One `series` table, freq P1Y:

    interconnection_phases_annual

    request_to_agreement_*     months from the interconnection request to the signed agreement, by the year it was signed
    agreement_to_operation_*   months from the signed agreement to commercial operation, by the year operation began

Three parts of Berkeley Lab's Queued Up data file are read:

    sheets 29 and 34   its own yearly median, quartiles and sample size: the US rows, as published
    sheets 30 and 35   the durations behind them, project by project, 2018 to 2025: the sample by region, ERCOT, CAISO and
                       the median outside ERCOT
    the request rows   (lbnl_interconnection_queue) the sample by region before 2018

The request rows alone do NOT give the published medians: they hold no agreement date for one grid operator, SPP. The build
stops unless the listed durations give the published figures year by year, the published figures are those of Berkeley
Lab's report, and ERCOT's request rows agree with its listed durations.

    python warehouse/derived/interconnection_phases.py [--in-dir DIR] [--workbook FILE] [--out-dir DIR]
"""

import argparse
import datetime as dt
import os
import sys
import traceback

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import queue_outcomes as qo  # noqa: E402

ip, lq = qo.ip, qo.lq

NAME = "interconnection_phases_annual"
INPUT = "lbnl_interconnection_queue"
SOURCE = "erw:interconnection_phases_annual"
METHOD = "docs/methods/interconnection_phases_annual.md"
METHOD_URL = "https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interconnection_phases_annual.md"
# phase: (published sheet, listed sheet, year label, from, to, the report's median of 2025 in whole months)
PHASES = {"request_to_agreement": ("29.", "30.", "Year of IA", "q_date", "ia_date", 45),
          "agreement_to_operation": ("34.", "35.", "In-Service Year", "ia_date", "on_date", 31)}
MIN_PROJECTS = 30
LISTED = (2018, 2025)
MONTH = 30.4375
GROUPS = {"ercot": ["ERCOT"], "caiso": ["CAISO"], "other_grid_operators": ["ISO-NE", "MISO", "NYISO", "PJM", "SPP"],
          "west": ["West"], "southeast": ["Southeast"]}
STATS = ["median", "p25", "p75"]


def published(t, label):
    """Berkeley Lab's yearly table: index year, columns n, p25, median, p75."""
    b = qo.table_after(t, label)
    b = b.dropna(axis=1, how="all")
    p = b.iloc[1:].copy()
    p.columns = [str(v).strip().lower() for v in b.iloc[0]]
    p = p.set_index(label.lower())[["n", "p25", "median", "p75"]].astype(float)
    p.index = p.index.astype(int)
    return p


def listed(t, label):
    """The durations project by project: columns year, region, months. They stand under the last cell `label` of the sheet."""
    at = [(i, c) for c in range(t.shape[1]) for i in range(len(t)) if str(t.iat[i, c]).strip() == label]
    if len(at) != 2:
        raise RuntimeError(f"the sheet has {len(at)} cells {label!r}, not two")
    i, c = at[-1]
    if [str(t.iat[i, c + k]).strip() for k in (1, 2)] != ["Region", "Duration (months)"]:
        raise RuntimeError(f"the sheet's list under {label!r} has other columns than region and duration")
    b = t.iloc[i + 1:, c:c + 3].dropna(how="all")
    b.columns = ["year", "region", "months"]
    b = b.astype({"year": int, "region": str, "months": float}).reset_index(drop=True)
    regions(b)
    return b


def regions(b):
    strange = sorted(set(b["region"]) - {r for g in GROUPS.values() for r in g})
    if strange:
        raise RuntimeError(f"regions the method does not know: {strange}")


def from_requests(d, start, end):
    """The same from the request rows: every request that gives both dates, the second after the first."""
    a, b = pd.to_datetime(d[start], errors="coerce"), pd.to_datetime(d[end], errors="coerce")
    out = pd.DataFrame({"year": b.dt.year, "region": d["region"], "months": (b - a).dt.days / MONTH})
    out = out[out["months"] > 0].astype({"year": int}).reset_index(drop=True)
    regions(out)
    return out


def summary(b):
    g = b.groupby("year")["months"]
    return pd.DataFrame({"n": g.count(), "p25": g.quantile(.25), "median": g.median(), "p75": g.quantile(.75)})


def check(phase, pub, lst, req):
    """Raises unless the three parts of the file agree as the method note says."""
    got, years = summary(lst), range(LISTED[0], LISTED[1] + 1)
    if list(got.index) != list(years):
        raise RuntimeError(f"{phase}: the listed durations cover {list(got.index)}")
    diff = (got - pub.reindex(years)).abs()
    if not (diff["n"].max() <= 1 and diff[["p25", "median", "p75"]].max().max() <= 0.05):
        raise RuntimeError(f"{phase}: the listed durations do not give Berkeley Lab's own figures:\n{diff}")
    said = PHASES[phase][5]
    if abs(pub.loc[LISTED[1], "median"] - said) > 0.5:
        raise RuntimeError(f"{phase}: the published median of {LISTED[1]} is {pub.loc[LISTED[1], 'median']}, the report says {said}")
    if (req["region"] == "SPP").any():
        raise RuntimeError(f"{phase}: the request rows now date SPP's agreements; the method note says they do not")
    a = summary(lst[lst["region"] == "ERCOT"])
    b = summary(req[(req["region"] == "ERCOT") & req["year"].isin(years)])
    if not (a["n"].equals(b["n"]) and (a["median"] - b["median"]).abs().max() <= 0.1):
        raise RuntimeError(f"{phase}: ERCOT's request rows and its listed durations differ")


def phase_rows(phase, pub, lst, req):
    """([rows as published], [rows the ERW computes]): (entity, geo, year, variable, value, unit). No year under MIN_PROJECTS."""
    own, erw = [], []

    def add(to, who, year, what, x, unit):
        to.append((who[0], who[1], int(year), f"{phase}_{what}", x, unit))

    def stats(to, who, s):
        for y, r in s[s["n"] >= MIN_PROJECTS].iterrows():
            for k in STATS:
                add(to, who, y, f"{k}_months", round(float(r[k]), 2), "month")
            add(to, who, y, "projects", int(r["n"]), "count")

    stats(own, qo.US, pub)
    for y in pub.index[pub["n"] >= MIN_PROJECTS]:
        inside = y >= LISTED[0]
        b = lst if inside else req
        b = b[b["year"] == y]
        for g, names in GROUPS.items():
            add(erw, qo.US, y, f"{'projects' if inside else 'dated_requests'}_{g}", int(b["region"].isin(names).sum()), "count")
    for y, r in summary(lst[lst["region"] != "ERCOT"]).iterrows():
        if r["n"] >= MIN_PROJECTS:
            add(erw, qo.US, y, "median_months_outside_ercot", round(float(r["median"]), 2), "month")
    for region in ("ERCOT", "CAISO"):
        stats(erw, qo.REGIONS[region], summary(lst[lst["region"] == region]))
    return own, erw


def frame(own, erw, retrieved):
    out = []
    for rows, src, url in ((own, lq.SOURCE, lq.URL), (erw, SOURCE, METHOD_URL)):
        for entity, geo, y, v, x, u in rows:
            out.append({"entity": entity, "variable": v, "ts_utc": f"{y}-01-01T00:00:00Z", "value": x, "unit": u, "freq": "P1Y",
                        "geo": geo, "market": "", "node": "", "source": src, "source_url": url, "retrieved_at": retrieved, "vintage": ""})
    s = pd.DataFrame(out, columns=ip.SERIES_COLS).sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True)
    if s.duplicated(["entity", "variable", "ts_utc"]).any():
        raise RuntimeError("a key is written twice")
    return s


def main(argv=None):
    ap = argparse.ArgumentParser(description="Interconnection request to agreement, agreement to operation, by year")
    ap.add_argument("--in-dir", help="the folder of the input table (default warehouse/output)")
    ap.add_argument("--workbook", help="Berkeley Lab's data file, already downloaded")
    ap.add_argument("--out-dir", help="a trial run: everything under this folder, nothing in warehouse/output")
    a = ap.parse_args(argv)
    in_dir = a.in_dir or ip.OUT_DIR
    if a.out_dir:
        ip.set_out_dir(a.out_dir)
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"interconnection_phases_{run_id}.log"))
    try:
        table = os.path.join(in_dir, INPUT + ".csv")
        d = pd.read_csv(table, skiprows=qo.ip_header_rows(table), dtype=str, keep_default_na=False,
                        usecols=["region", "q_date", "ia_date", "on_date"])
        path, retrieved, lm = qo.workbook(a.workbook, log)
        own, erw, alone = [], [], []
        for phase, (s_pub, s_list, label, start, end, _) in PHASES.items():
            pub, lst = published(qo.sheet(path, s_pub), label), listed(qo.sheet(path, s_list), label)
            req = from_requests(d, start, end)
            check(phase, pub, lst, req)
            o, e = phase_rows(phase, pub, lst, req)
            own, erw = own + o, erw + e
            r = summary(req).loc[LISTED[1]]
            alone.append(f"{r['median']:.2f} months over {int(r['n'])} against {pub.loc[LISTED[1], 'median']:.2f} over {int(pub.loc[LISTED[1], 'n'])}")
        log("the listed durations give Berkeley Lab's yearly figures; the request rows alone, 2025: " + "; ".join(alone))
        s = frame(own, erw, retrieved)
        header = [
            "Energy Research Warehouse (ERW): Months from interconnection request to signed agreement and from agreement to commercial "
            "operation, US power projects, by year (session 31017)",
            "Shape: series (docs/datastandard.md v0). freq P1Y: ts_utc is 1 January of the year the agreement was signed (request_to_agreement_*) or "
            "operation began (agreement_to_operation_*). entity queue:<grid>:all, the us, ercot and caiso. Median, p25 and p75 in months; projects is "
            "the sample. Only projects that finished the phase are counted: not those still waiting or withdrawn.",
            "US medians, quartiles and samples are Berkeley Lab's own, as published in its data file (sheets 29 and 34). projects_<group>, "
            "median_months_outside_ercot and the ERCOT and CAISO rows are counted by the ERW over the durations the file lists for 2018 to 2025 "
            "(sheets 30 and 35); dated_requests_<group> (before 2018) over its request rows, which lack SPP's agreement dates.",
            "The request rows alone do not give the published medians. For 2025: request to agreement " + "; agreement to operation ".join(alone) + ".",
            f"Retrieved: {retrieved} (UTC), Berkeley Lab's workbook {lq.URL} (Last-Modified {lm or 'Thu, 07 May 2026 18:07:07 GMT'}); "
            f"built by warehouse/derived/interconnection_phases.py, run {run_id}",
            f"Run log: warehouse/output/logs/interconnection_phases_{run_id}.log",
            f"Source: {SOURCE} ERW derived table ({METHOD}), {METHOD_URL}",
            f"Source: {lq.SOURCE} Lawrence Berkeley National Laboratory and GridTracker, Queued Up: 2026 Edition data file, {lq.PAGE}",
            f"Derived from: {INPUT}",
            f"No year with fewer than {MIN_PROJECTS} projects is written. No row for PJM, MISO, NYISO, ISO-NE or SPP: they are in the US total and "
            "in other_grid_operators, counted together. The sample changes from year to year: read the median with the counts by group.",
            lq.LICENSE_LINE,
        ]
        ip.write_snapshot(s, NAME, header, log, ip.SERIES_COLS)
        ip.update_sources([dict(source=SOURCE, publisher="Energy Research Warehouse (ERW), derived",
                                report=f"Interconnection phase durations by year ({METHOD})", report_url=METHOD_URL,
                                document_list=METHOD, license="public", tables=[NAME])])
        status = [dict(table=NAME, market="", status="ok", detail=f"{len(s)} rows")]
    except Exception:
        tb = ip.redact(traceback.format_exc())
        last = tb.strip().splitlines()[-1]
        log(f"FAILED, no output file written:\n{tb}")
        print(f"interconnection_phases FAILED, no output file written: {last}", file=sys.stderr)
        status = [dict(table=NAME, market="", status="failed", detail=last[:300])]
    ip.write_status("interconnection_phases", run_id, status)
    log.close()
    return 1 if status[0]["status"] == "failed" else 0


if __name__ == "__main__":
    sys.exit(main())
