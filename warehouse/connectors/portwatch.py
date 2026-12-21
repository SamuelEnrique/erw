#!/usr/bin/env python3
"""IMF PortWatch daily chokepoint transits: Strait of Hormuz, Suez Canal, Panama Canal.

Energy Research Warehouse (ERW) connector, session 8 (docs/price-sources.md,
section 8). Reads IMF PortWatch's public ArcGIS FeatureServer
(Daily_Chokepoints_Data) and writes one `series` table,
portwatch_chokepoint_transits:

    entity    portwatch:<portid>   (chokepoint6 Strait of Hormuz, chokepoint1 Suez Canal,
                                    chokepoint2 Panama Canal)
    variable  n_tanker, n_container, n_dry_bulk, n_general_cargo, n_roro, n_cargo, n_total
              (vessel transits per day, unit count) and capacity_tanker, capacity_container,
              capacity_dry_bulk, capacity_general_cargo, capacity_roro, capacity_cargo,
              capacity (deadweight tonnage of those transits, unit dwt)
    freq      P1D; ts_utc is PortWatch's date at 00:00:00Z

    python warehouse/connectors/portwatch.py

Full history each run (from 2019-01-01). Since session 30001 it is read from the
file PortWatch itself keeps ready for download (hub.arcgis.com, two requests a
minute apart, as its robots file asks), and from the query service, 10,000 rows
per request (its maximum), only when no file is ready. Completeness: every calendar day
from each chokepoint's first date to its last must be present exactly once,
or the table is not written. The newest date must be within 10 days.

License: internal. Citation "IMF PortWatch". Session 8 ruled it internal while the
IMF's terms page answered 403; the page was read on 12 October 2026 (read 13, HTTP 200),
and since session 311 PortWatch is held to that verdict (may be public; a commercial
reuse needs the IMF's permission). The table stays internal until a ruling changes it. PortWatch is its own
connector because it is its own source (CLAUDE.md: one connector per source).
"""

import datetime as dt
import io
import os
import sys
import time
import traceback

import pandas as pd
import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_prices as ip  # noqa: E402

NAME = "portwatch_chokepoint_transits"
URL = ("https://services9.arcgis.com/weJ1QsnbMYJlCHdG/arcgis/rest/services/"
       "Daily_Chokepoints_Data/FeatureServer/0/query")
# Session 30001 (chain 970): the query service's quota (6,000 units a minute) is shared by every reader of PortWatch. On 21
# December 2026 it stood at 6,469 to 8,227 units whenever it was asked, for hours, while one of our requests costs 3: no
# spacing of tries mends that. The download service answers with the whole layer as one CSV file made when the layer last
# changed; its figures are the query's (121,968 of 121,968 rows on that day, 145 of them one tonne apart in rounding).
ITEM = "3da2b9ca97684916b75c4013f95d18ab"      # the layer's own serviceItemId
READY = f"https://hub.arcgis.com/api/download/v1/items/{ITEM}/csv?redirect=false&layers=0"
CRAWL_DELAY = 61                               # hub.arcgis.com/robots.txt: Crawl-delay: 60
PAGE = "https://portwatch.imf.org/pages/cb5856222a5b4105adc6ee7e880a1730"
SOURCE = "imf:portwatch-daily-chokepoints"
CHOKEPOINTS = {"chokepoint6": "Strait of Hormuz", "chokepoint1": "Suez Canal", "chokepoint2": "Panama Canal"}
KINDS = ["tanker", "container", "dry_bulk", "general_cargo", "roro", "cargo"]
COUNT_VARS = [f"n_{k}" for k in KINDS] + ["n_total"]
CAP_VARS = [f"capacity_{k}" for k in KINDS] + ["capacity"]
PAGE_SIZE = 10000    # the layer's maxRecordCount on 21 December 2026 (1,000 before): a chokepoint's history in one request
STALE_DAYS = 10
# Session 3967 (chain 278): the layer is ArcGIS Online's, whose quota is counted per minute across every reader of it.
# On 14 November 2026 the daily run's third page answered HTTP 429 ("API calls quota exceeded") four times inside 30
# seconds (the shared waits of 5, 10 and 15 seconds). Waits of 20, 40 and 60 seconds put the retries in later minutes.
RETRY_WAIT = 20
# Session 30001 (chain 970): a 429 waits the minute the service asks for, and longer each time; the waits together, and the
# file's minute before them, stay inside the step's budget of 15 minutes.
QUOTA_WAITS = (65, 95, 125, 155)


class QuotaExceeded(RuntimeError):
    """ArcGIS Online's HTTP 429: every reader of the layer shares one quota a minute."""


def patiently(what, call, log, waits=QUOTA_WAITS):
    """call(), asked again after each of `waits` seconds while the service says its quota is spent. Any other error, and
    a wait that would pass the step's budget, is raised at once."""
    for n, wait in enumerate(waits + (None,)):
        try:
            return call()
        except QuotaExceeded as exc:
            deadline = ip.pull_deadline()
            if wait is None or (deadline is not None and time.time() + wait >= deadline):
                raise RuntimeError(f"{what}: the shared quota was spent on {n + 1} tries: {exc}") from exc
            log(f"    {what}: quota spent, waiting {wait} s ({n + 1}/{len(waits)}): {exc}")
            time.sleep(wait)


def retried(what, call, log):
    """ip.with_retries for every fault but the quota, which passes through to patiently()."""
    def guarded():
        try:
            return call(), None
        except QuotaExceeded as exc:
            return None, exc
    got, quota = ip.with_retries(what, guarded, log, wait=RETRY_WAIT)
    if quota is not None:
        raise quota
    return got


def fetch(portid, log):
    rows, offset = [], 0
    while True:
        params = {"where": f"portid='{portid}'", "outFields": "*", "f": "json", "orderByFields": "ObjectId",
                  "resultOffset": offset, "resultRecordCount": PAGE_SIZE, "returnGeometry": "false"}

        def call():
            r = requests.get(URL, params=params, timeout=120)
            if r.status_code == 429:
                raise QuotaExceeded("PortWatch HTTP 429")
            if r.status_code != 200:
                raise RuntimeError(f"PortWatch HTTP {r.status_code}")
            j = r.json()
            if "error" in j and (j["error"] or {}).get("code") == 429:
                raise QuotaExceeded(f"PortWatch error {j['error']}")
            if "error" in j:
                raise RuntimeError(f"PortWatch error {j['error']}")
            return r, j
        what = f"PortWatch {portid} offset {offset}"
        r, j = patiently(what, lambda: retried(what, call, log), log)
        got = ip.utc_iso(pd.Timestamp.now(tz="UTC"))
        feats = [f["attributes"] for f in j.get("features", [])]
        for f in feats:
            f["_url"], f["_got"] = r.url, got
        rows += feats
        log(f"  {portid} offset {offset}: {len(feats)} rows")
        if not j.get("exceededTransferLimit") and len(feats) < PAGE_SIZE:
            break
        if not feats:
            break
        offset += len(feats)
    return pd.DataFrame(rows)


def ready_file(log):
    """The whole layer from the file PortWatch keeps ready, as fetch() would give it, for the three chokepoints; None when
    the service says it has no file ready now. Any other answer is an error."""
    r = requests.get(READY, timeout=60, allow_redirects=False)
    if r.status_code != 200:
        raise RuntimeError(f"PortWatch download HTTP {r.status_code}")
    j = r.json()
    if j.get("status") != "Completed" or not j.get("resultUrl"):
        log(f"  the download has no file ready ({str(j.get('status'))[:60]})")
        return None
    url = j["resultUrl"]
    if not url.startswith("https://hub.arcgis.com/api/"):      # a host whose robots file nobody has read is not asked
        raise RuntimeError(f"PortWatch download points to another host: {url[:120]}")
    time.sleep(CRAWL_DELAY)
    r = requests.get(url, timeout=180, allow_redirects=False)
    if r.status_code != 200 or not r.headers.get("content-type", "").startswith("text/csv"):
        raise RuntimeError(f"PortWatch file HTTP {r.status_code}, {r.headers.get('content-type')}")
    d = pd.read_csv(io.BytesIO(r.content), encoding="utf-8-sig")
    d = d[d["portid"].isin(CHOKEPOINTS)].copy()
    d["date"] = d["date"].astype(str).str.replace("/", "-", regex=False)
    d["_url"], d["_got"] = url, ip.utc_iso(pd.Timestamp.now(tz="UTC"))
    log(f"  the ready file: {len(r.content)} bytes, last-modified {r.headers.get('last-modified')}, {len(d)} rows of three chokepoints")
    return d


def whole_layer(log):
    """The ready file, or None (said in the log) when it cannot be had: the caller then asks the query service."""
    try:
        return ready_file(log)
    except Exception as exc:
        log(f"  the ready file was not read, the query service is asked: {exc!r}")
        return None


def main():
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"portwatch_{run_id}.log"))
    ip.RAW.open("portwatch", run_id)
    results = []
    try:
        frames = []
        layer = whole_layer(log)
        for portid, pname in CHOKEPOINTS.items():
            log(f"{pname} ({portid}):")
            d = fetch(portid, log) if layer is None else layer[layer["portid"] == portid]
            if d.empty:
                raise RuntimeError(f"PortWatch returned no rows for {portid}")
            if set(d["portname"]) != {pname}:
                raise RuntimeError(f"{portid}: portname {set(d['portname'])}, expected {pname}")
            missing = [c for c in COUNT_VARS + CAP_VARS + ["date"] if c not in d.columns]
            if missing:
                raise RuntimeError(f"{portid}: fields missing {missing}")
            if d["date"].duplicated().any():
                raise RuntimeError(f"{portid}: {int(d['date'].duplicated().sum())} dates appear twice")
            days = pd.to_datetime(d["date"], format="%Y-%m-%d")
            full = pd.date_range(days.min(), days.max(), freq="D")
            gap = full.difference(days)
            if len(gap):
                raise RuntimeError(f"{portid}: {len(gap)} days missing between {days.min().date()} and "
                                   f"{days.max().date()}, e.g. {[str(x.date()) for x in gap[:5]]}")
            age = (pd.Timestamp.now().normalize() - days.max()).days
            if age > STALE_DAYS:
                raise RuntimeError(f"{portid}: newest date {days.max().date()} is {age} days old (limit {STALE_DAYS})")
            log(f"  {len(d)} days, {days.min().date()} to {days.max().date()}, no gaps")
            long = d.melt(id_vars=["date", "_url", "_got"], value_vars=COUNT_VARS + CAP_VARS,
                          var_name="variable", value_name="value")
            if long["value"].isna().any():
                raise RuntimeError(f"{portid}: {int(long['value'].isna().sum())} empty values")
            frames.append(pd.DataFrame({
                "entity": f"portwatch:{portid}", "variable": long["variable"],
                "ts_utc": long["date"] + "T00:00:00Z", "value": long["value"].astype(float),
                "unit": long["variable"].map(lambda v: "count" if v.startswith("n_") else "dwt"),
                "freq": "P1D", "geo": "", "market": "", "node": pname, "source": SOURCE,
                "source_url": long["_url"].map(ip.redact), "retrieved_at": long["_got"], "vintage": ""}))
        s = pd.concat(frames, ignore_index=True).sort_values(["entity", "variable", "ts_utc"])
        header = [
            "Energy Research Warehouse (ERW): IMF PortWatch daily chokepoint transits: Strait of Hormuz, "
            "Suez Canal, Panama Canal",
            "Shape: series (docs/datastandard.md v0). freq P1D: ts_utc is PortWatch's date at 00:00:00Z. "
            "n_* are vessel transits per day (count); capacity* the deadweight tonnage of those transits (dwt).",
            "Window: the full history the service offers (from 2019-01-01); each run merges into the file by key (ip.write_csv), so a day the service stops serving keeps its row.",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/portwatch.py",
            f"Run log: warehouse/output/logs/portwatch_{run_id}.log",
            f"Raw files: warehouse/raw/portwatch/{run_id}/ (not in git)",
            f"Source: {SOURCE} IMF PortWatch Daily Chokepoints Data, " + (f"the query service, {URL}" if layer is None else f"the file it keeps ready, {READY}"),
            f"  portal: {PAGE}",
            "License: internal. Cite \"IMF PortWatch\"; internal by the session 8 ruling; the IMF's terms page, read 13 of license_reads.csv, "
            "allows reuse with attribution and asks permission for a commercial one.",
        ]
        ip.write_csv(s[ip.SERIES_COLS], NAME, header, log)
        ip.update_sources([dict(source=SOURCE, publisher="International Monetary Fund (IMF PortWatch)",
                                report="Daily Chokepoints Data (vessel transits)", report_url=PAGE,
                                document_list=URL, license="internal", tables=[NAME])])
        results.append(dict(table=NAME, market="daily", status="ok", detail=""))
    except Exception:
        tb = ip.redact(traceback.format_exc())
        last = tb.strip().splitlines()[-1]
        log(f"{NAME} FAILED, no output file written:\n{tb}")
        print(f"portwatch {NAME} FAILED, no output file written: {last}", file=sys.stderr)
        results.append(dict(table=NAME, market="daily", status="failed", detail=last[:300]))
    ip.write_status("portwatch", run_id, results)
    failures = sum(r["status"] != "ok" for r in results)
    log(f"done, failures={failures}")
    log.close()
    print(f"portwatch run log: {os.path.relpath(log.path, ip.ROOT)}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
