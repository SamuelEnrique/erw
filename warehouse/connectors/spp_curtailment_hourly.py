#!/usr/bin/env python3
"""SPP wind and solar curtailment by balancing authority and hour, from SPP's 5-minute files (chain 870, session 17060).

Energy Research Warehouse (ERW). One table, spp_curtailment_hourly (series). INTERNAL: the table's total does not yet
match SPP's market monitor in every year (below), so nothing of it is on the site's public view, in a public Redivis
dataset or in the live set. Its license is the registry's word for SPP's curtailment files, public, as for
spp_curtailment_daily (license_verdicts.csv, SPP: may be public; a commercial use needs SPP's written permission).

    python warehouse/connectors/spp_curtailment_hourly.py                    # ask SPP: every day from FIRST to yesterday
                                                                             # (written to warehouse/output/analysis_internal)
    python warehouse/connectors/spp_curtailment_hourly.py --from-dir DIR     # read the files an earlier run saved; no request
    python warehouse/connectors/spp_curtailment_hourly.py --out-dir DIR      # a trial: the table, its log and the raw files under DIR
    python warehouse/connectors/spp_curtailment_hourly.py --retotal          # the totals again from the parts held; no request (session 41102)
    --first YYYY-MM-DD, --last YYYY-MM-DD  the Central days asked (default FIRST to yesterday)

Why (Samuel's part A of 11 December 2026: curtailment by place and hour for CAISO and SPP, from their public reports
below the system level). SPP's "VER Curtailments" files (portal.spp.org, file browser ver-curtailments; the same files
warehouse/connectors/curtailment.py reads for spp_curtailment_daily) give each 5-minute interval's curtailed MW by
balancing authority area (column BAA: SPP, and SWPW since SPP's western expansion of April 2026) and by fuel and kind:
redispatch, manual, and "curtailed for energy" (SPP's words; the daily table's _economic_). That BAA is the only place
SPP publishes below its system: a chain 870 search of SPP's public portal folders, its market monitor's reports and
CAISO's found no curtailment by zone, node or county from either operator. This table keeps SPP's place and adds the
hour, which the daily table sums away.

Rows: entity spp:<BAA>; ts_utc the hour's start (UTC); freq PT1H; unit MWh; variables curtailed_<fuel>_redispatch_mwh,
_manual_mwh, _economic_mwh and curtailed_<fuel>_mwh, fuel wind or solar. The last is redispatch plus manual: "curtailed for
energy" is a part of redispatch (session 41101; until then it was added again). MWh = each 5-minute MW x 5/60,
summed over the twelve intervals that START in the hour (an interval ending 00:05 is the hour 00:00). An hour is
written only when all twelve intervals are in the files; zero is written as zero. The two files around a day's edge
are read together, so the hours of a day are whole whatever the Central clock does.

The total against a published figure (chain 870, 11 December 2026): SPP's Market Monitoring Unit, State of the Market
2025, page 53: average hourly curtailments of 137 MW in 2019, 1,483 MW in 2024, 1,382 MW in 2025. The daily table
(BAA SPP) gives 136 MW for 2019 (every kind; "curtailed for energy" did not exist yet), and redispatch plus manual gives
1,487 MW for 2024, within 0.3 percent, but 1,324 MW for 2025, 4.2 percent below the monitor. Until a person finds why,
the table is not checked, and stays internal.

License: SPP's terms (https://www.spp.org/terms-conditions/): "Permission is implicitly granted to copy and distribute
... (with appropriate citation) EXCEPT when such materials will be used, in whole or in part, within a commercial
publication". The ERW's verdict (warehouse/metadata/license_verdicts.csv): written permission needed for commercial
use. Held.

An approved pull (Samuel's part A, 11 December 2026): one file a day, at most CEILING_REQUESTS requests and CEILING_ROWS
rows, a pause between requests. portal.spp.org is the host the daily curtailment connector asks every day.
"""

import argparse
import datetime as dt
import glob
import io
import os
import sys
import time
import traceback

import pandas as pd
import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_prices as ip  # noqa: E402

NAME = CONNECTOR = "spp_curtailment_hourly"
INTERNAL_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "output", "analysis_internal")
SOURCE = "spp:ver_curtailments"
BASE = "https://portal.spp.org/file-browser-api/download/ver-curtailments"
PAGE = "https://portal.spp.org/pages/ver-curtailments"
UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-connector/0.1; +https://github.com/SamuelEnrique/erw)"}
FIRST = "2025-01-01"
CEILING_REQUESTS = 1_000
CEILING_ROWS = 600_000
PAUSE = 0.5
COLS = {"WindRedispatchCurtailments": "curtailed_wind_redispatch_mwh",
        "WindManualCurtailments": "curtailed_wind_manual_mwh",
        "WindCurtailedForEnergy": "curtailed_wind_economic_mwh",
        "SolarRedispatchCurtailments": "curtailed_solar_redispatch_mwh",
        "SolarManualCurtailments": "curtailed_solar_manual_mwh",
        "SolarCurtailedForEnergy": "curtailed_solar_economic_mwh"}


def url_of(day):
    return f"{BASE}?path=/{day:%Y}/{day:%m}/VER-Curtailments-{day:%Y%m%d}.csv"


def frame(content, url):
    """One day's file: its 5-minute rows with the interval's start (UTC), the BAA and the six MW columns. A file whose
    header is not SPP's, or whose rows do not have the header's number of fields, raises: nothing is guessed."""
    df = pd.read_csv(io.BytesIO(content), dtype=str, keep_default_na=False)
    need = ["GMTIntervalEnding"] + list(COLS)
    missing = [c for c in need if c not in df.columns]
    if missing:
        raise ValueError(f"{url}: columns {missing} are not in the file ({list(df.columns)})")
    lines = content.decode("utf-8", "replace").splitlines()
    width = len(lines[0].split(","))
    short = [i for i, ln in enumerate(lines[1:], 2) if ln.strip() and len(ln.split(",")) != width]
    if short:
        raise ValueError(f"{url}: {len(short)} rows do not have the header's {width} fields (first at line {short[0]})")
    df = df[df["GMTIntervalEnding"].str.strip() != ""]
    end = pd.to_datetime(df["GMTIntervalEnding"], format="%m/%d/%Y %H:%M:%S.%f", utc=True)
    out = pd.DataFrame({"start": end - pd.Timedelta(minutes=5),
                        # a file with no BAA column is SPP's (as curtailment.py reads it): a column of "SPP", not a string
                        "baa": (df["BAA"].replace("", "SPP").values if "BAA" in df else ["SPP"] * len(df))})
    for c in COLS:
        out[c] = pd.to_numeric(df[c], errors="raise").values
    out["url"] = url
    return out


def hours(df):
    """5-minute rows to rows of the table: an hour and BAA with all twelve intervals, MWh by kind and fuel."""
    df = df.drop_duplicates(["start", "baa"], keep="last")
    df = df.assign(hour=df["start"].dt.floor("h"))
    g = df.groupby(["hour", "baa"])
    n = g.size()
    sums = g[list(COLS)].sum() * 5 / 60
    url = g["url"].first()
    whole = n[n == 12].index
    return sums.loc[whole], url.loc[whole], int((n != 12).sum())


def rows_of(sums, urls, retrieved):
    rows = []
    for (hour, baa), r in sums.iterrows():
        vals = {COLS[c]: float(r[c]) for c in COLS}
        # session 41101: "curtailed for energy" is inside redispatch, so it is not added (curtailment.py, SPP_TOTAL_KINDS)
        vals.update({f"curtailed_{f}_mwh": vals[f"curtailed_{f}_redispatch_mwh"] + vals[f"curtailed_{f}_manual_mwh"] for f in ("wind", "solar")})
        ts = hour.strftime("%Y-%m-%dT%H:%M:%SZ")
        for v, x in vals.items():
            rows.append(dict(entity=f"spp:{baa}", variable=v, ts_utc=ts, value=round(x, 4), unit="MWh", freq="PT1H", geo="",
                             market="", node=baa, source=SOURCE, source_url=urls[(hour, baa)], retrieved_at=retrieved, vintage=""))
    return pd.DataFrame(rows, columns=ip.SERIES_COLS)


def ask(first, last, log):
    """Ask SPP for each Central day's file. Returns [(content, url)]; a 404 is logged and left (a day SPP has not posted)."""
    days = pd.date_range(first, last, freq="D")
    if len(days) > CEILING_REQUESTS:
        raise RuntimeError(f"{len(days)} requests would pass the pull's ceiling of {CEILING_REQUESTS}; none made")
    got = []
    for d in days:
        url = url_of(d)
        r = ip.with_retries(f"SPP {d:%Y-%m-%d}", lambda: requests.get(url, headers=UA, timeout=120), log, attempts=3, wait=5)
        time.sleep(PAUSE)
        if r.status_code == 404:
            log(f"  {d:%Y-%m-%d}: HTTP 404, no file")
            continue
        if r.status_code != 200:
            raise RuntimeError(f"{url}: HTTP {r.status_code}")
        got.append((r.content, url))
    return got


def saved(d):
    """The day files an earlier run saved (its manifest names each file's address). No request."""
    m = pd.read_csv(os.path.join(d, "manifest.csv"), dtype=str, keep_default_na=False)
    out = []
    for r in m.to_dict("records"):
        if r["status"] == "200" and "VER-Curtailments-" in r["url"] and os.path.exists(os.path.join(d, r["file"])):
            with open(os.path.join(d, r["file"]), "rb") as fh:
                out.append((fh.read(), r["url"]))
    return out


def retotal(run_id, log):
    """Session 41102: curtailed_<fuel>_mwh again from the parts held, no request; only the rows whose value changes are written."""
    path = os.path.join(ip.OUT_DIR, f"{NAME}.csv")
    if not os.path.exists(path):
        raise ip.SourceGap(f"{NAME} is not on this machine: nothing to add again")
    held = ip.read_series(path, ip.SERIES_COLS)
    held["_x"] = pd.to_numeric(held["value"])
    wide = held.pivot(index=["entity", "ts_utc"], columns="variable", values="_x")
    out = []
    for f in ("wind", "solar"):
        parts = wide[[f"curtailed_{f}_redispatch_mwh", f"curtailed_{f}_manual_mwh"]]
        if parts.isna().any(axis=None):
            raise RuntimeError(f"a part of curtailed_{f}_mwh is not held for every hour; nothing written")
        x = parts.sum(axis=1).round(4).rename("_new").reset_index()
        t = held[held["variable"] == f"curtailed_{f}_mwh"].merge(x, on=["entity", "ts_utc"])
        t = t[(t["_new"] - t["_x"]).abs() > 0.00015]       # the parts are held to four decimals
        out.append(t.assign(value=t["_new"])[ip.SERIES_COLS])
    rows = pd.concat(out, ignore_index=True)
    log(f"totals again from the parts held: {len(rows)} of {2 * len(wide)} change")
    if len(rows):
        with open(path, encoding="utf-8") as fh:
            head = []
            for line in fh:
                if not line.startswith("#"):
                    break
                if not line.startswith(("# Retrieved:", "# Run log:", "# File holds")):
                    head.append(line[1:].strip().replace("(their sum)", "(redispatch plus manual)").replace("(SPP's 'curtailed for energy')", "(SPP's 'curtailed for energy', a part of redispatch)"))
        ip.write_csv(rows, NAME, head + [f"Retrieved: no request in run {run_id} (UTC); warehouse/connectors/{CONNECTOR}.py --retotal added the parts held again (session 41102)",
                                         f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log"], log)
    return len(rows)


def main(argv=None):
    ap = argparse.ArgumentParser(description="SPP wind and solar curtailment by BAA and hour (internal)")
    ap.add_argument("--from-dir", help="read the day files saved by an earlier run (its raw folder with manifest.csv)")
    ap.add_argument("--out-dir", help="a trial run: the table, its log and the raw files under this directory")
    ap.add_argument("--first", default=FIRST)
    ap.add_argument("--last", default="")
    ap.add_argument("--retotal", action="store_true", help="the totals again from the parts held; no request")
    a = ap.parse_args(argv)
    if a.retotal and (a.from_dir or a.last or a.first != FIRST):
        ap.error("--retotal takes --out-dir alone")
    # internal: the table, its log, its raw files and its registry row go under warehouse/output/analysis_internal, as
    # ercot_sced_curtailment_hourly's do (chain 820), outside coverage, the live set and every release, until it is matched
    ip.set_out_dir(a.out_dir or INTERNAL_DIR)
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    now = dt.datetime.now(dt.timezone.utc)
    run_id = now.strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"{CONNECTOR}_{run_id}.log"))
    status = dict(table=NAME, market="curtailment", status="ok", detail="")
    if a.retotal:
        try:
            status["detail"] = f"{retotal(run_id, log)} totals added again"
        except Exception as exc:
            log(f"FAILED, no output file written:\n{ip.redact(traceback.format_exc())}")
            status.update(status="failed", detail=str(exc)[:300])
        ip.write_status(CONNECTOR, run_id, [status])
        log.close()
        print(f"{CONNECTOR}: {status['status']}: {status['detail']}; run log {os.path.relpath(log.path, ip.ROOT)}")
        return 1 if status["status"] == "failed" else 0
    try:
        if ip.paused("spp"):
            raise ip.SourceGap(ip.pause_line("spp"))
        last = a.last or (pd.Timestamp.now(tz="America/Chicago").normalize() - pd.Timedelta(days=1)).strftime("%Y-%m-%d")
        if a.from_dir:
            files = saved(a.from_dir)
            log(f"{a.from_dir}: {len(files)} day files saved by an earlier run; no request")
        else:
            ip.RAW.open(CONNECTOR, run_id)
            files = ask(a.first, last, log)
            log(f"asked {a.first} to {last}: {len(files)} day files")
        if not files:
            raise ip.SourceGap("no SPP day file was read; no table written")
        df = pd.concat([frame(c, u) for c, u in files], ignore_index=True)
        sums, urls, partial = hours(df)
        rows = rows_of(sums, urls, ip.utc_iso(pd.Timestamp(now)))
        if len(rows) > CEILING_ROWS:
            raise RuntimeError(f"{len(rows)} rows would pass the pull's ceiling of {CEILING_ROWS}; nothing written")
        if rows.empty:
            raise ip.SourceGap("no hour had all twelve intervals; no table written")
        span = f"{rows['ts_utc'].min()} to {rows['ts_utc'].max()}"
        baas = sorted(rows["entity"].unique())
        log(f"{len(rows)} rows, {rows['ts_utc'].nunique()} hours, BAAs {baas}; {partial} hour-BAA pairs left out without all twelve intervals")
        ip.write_csv(rows, NAME, [
            "Energy Research Warehouse (ERW): SPP wind and solar curtailment by balancing authority area and hour, MWh (chain 870, session 17060). INTERNAL",
            "Shape: series (docs/datastandard.md v0). entity spp:<BAA> (the BAA column of SPP's files: SPP, and SWPW since April 2026); ts_utc the hour's "
            "start; freq PT1H; variables curtailed_<fuel>_redispatch_mwh, _manual_mwh, _economic_mwh (SPP's 'curtailed for energy', a part of redispatch) and curtailed_<fuel>_mwh "
            "(redispatch plus manual). MWh = 5-minute MW x 5/60 over the twelve intervals that start in the hour; an hour is written only with all twelve.",
            "Below the system, SPP publishes curtailment by BAA alone: no zone, node or county (chain 870's search of SPP's public portal and reports).",
            "Checked against a published figure: NOT YET. SPP's market monitor (State of the Market 2025, p. 53) gives 1,483 MW average hourly curtailment in "
            "2024 and 1,382 MW in 2025; redispatch plus manual for BAA SPP gives 1,487 and 1,324. The 2025 gap (4.2 percent) is not explained.",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/{CONNECTOR}.py" + (f"; day files read from {a.from_dir}, saved by an earlier run" if a.from_dir else ""),
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Source: {SOURCE} Southwest Power Pool (SPP), VER Curtailments (5-minute, by BAA), {PAGE} (files {BASE})",
            "License: public, the registry's word for SPP's curtailment files (license_verdicts.csv, SPP: may be public; a commercial use needs SPP's written permission: https://www.spp.org/terms-conditions/). Internal until its total is matched.",
            f"An approved pull (Samuel's part A, 11 December 2026): ceilings {CEILING_REQUESTS:,} requests and {CEILING_ROWS:,} rows. Span {span}.",
        ], log)
        ip.update_sources([dict(source=SOURCE, publisher="Southwest Power Pool (SPP)", report="VER Curtailments (5-minute, by BAA)",
                                # the registry's word for the source, as curtailment.py writes it: the hold on SPP's tables
                                # is the license record's (licenses.py), per table, not the source's
                                report_url=PAGE, document_list=BASE, license="public", tables=[NAME])])
        status["detail"] = f"{len(rows)} rows, {span}, {len(baas)} BAAs, {partial} incomplete hour-BAA pairs left out"
    except Exception:
        tb = ip.redact(traceback.format_exc())
        last_line = tb.strip().splitlines()[-1]
        log(f"FAILED, no output file written:\n{tb}")
        print(f"{CONNECTOR} {NAME} FAILED, no output file written: {last_line}", file=sys.stderr)
        status.update(status="failed", detail=last_line[:300])
    ip.write_status(CONNECTOR, run_id, [status])
    log.close()
    print(f"{CONNECTOR}: {status['status']}: {status['detail']}; run log {os.path.relpath(log.path, ip.ROOT)}")
    return 1 if status["status"] == "failed" else 0


if __name__ == "__main__":
    sys.exit(main())
