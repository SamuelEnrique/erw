#!/usr/bin/env python3
"""EIA's biodiesel and renewable diesel, the U.S., a month: what U.S. biofuels plants made and what was imported (session
31010).

Energy Research Warehouse (ERW) connector. One series table, warehouse/output/eia_biofuels_supply_monthly.csv, from the U.S.
Energy Information Administration's API v2, route petroleum/sum/snd (Petroleum Supply Monthly, supply and disposition),
four of its series, each by EIA's own id:

    M_EPOORDB_YNP_NUS_MBBL        U.S. Biofuels Plant Net Production of Biodiesel               biofuels_plant_net_production
    M_EPOORDO_YNP_NUS_MBBL        U.S. Biofuels Plant Net Production of Renewable Diesel Fuel   biofuels_plant_net_production
    M_EPOORDB_IM0_NUS-Z00_MBBL    U.S. Imports of Biodiesel                                     imports
    M_EPOORDO_IM0_NUS-Z00_MBBL    U.S. Imports of Renewable Diesel Fuel                         imports

    entity    eia_biofuels_supply:<EIA's series id>; ts_utc the month's first day at 00:00:00Z; unit kbbl (EIA's MBBL, thousand
              barrels in the month, factor 1); freq P1M; geo US; node EIA's own name of the series, word for word

EIA names the two fuels apart in this route: neither is part of a group. The same four series, from 2015, are among the
4,459 of eia_petroleum_snd_monthly; this small table holds them from EIA's first month, for a reader of the two fuels.

A month EIA lists no record for, or a record without a number, has no row: nothing is filled, and a missing month is not
written as a zero. The header names those months. A series, a name or a unit not as read stops the run; so do a key given
twice, a read shorter than EIA's count, and a month missing from inside a production series.

    python warehouse/connectors/eia_biofuels_supply.py [--offline | --fresh]

Ceiling: 3 requests a run, one when nothing is saved (a page an earlier run saved in warehouse/raw is reused unless --fresh;
--offline asks nothing). License: public (EIA, record 1 of license_reads.csv; cite "U.S. Energy Information Administration,
Petroleum Supply Monthly").
"""

import argparse
import datetime as dt
import json
import os
import sys
import time
import traceback

import pandas as pd
import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_prices as ip  # noqa: E402

NAME = "eia_biofuels_supply_monthly"
CONNECTOR = "eia_biofuels_supply"
SOURCE = "eia:petroleum/sum/snd"
API = "https://api.eia.gov/v2/petroleum/sum/snd/data/"
PAGE = "https://www.eia.gov/petroleum/supply/monthly/"
UA = {}      # chain 970: no name is sent; EIA has refused one since 19 December 2026 (eia860m_operating_generators)
CEILING, PAUSE, RETRY_WAIT, LENGTH = 3, 3, 60, 5000
MADE, IMPORTS = "biofuels_plant_net_production", "imports"
# EIA's series id: (variable, EIA's product name, EIA's name of the series)
SERIES = {
    "M_EPOORDB_YNP_NUS_MBBL": (MADE, "Biodiesel", "U.S. Biofuels Plant Net Production of Biodiesel (Thousand Barrels)"),
    "M_EPOORDO_YNP_NUS_MBBL": (MADE, "Renewable Diesel Fuel", "U.S. Biofuels Plant Net Production of Renewable Diesel Fuel (Thousand Barrels)"),
    "M_EPOORDB_IM0_NUS-Z00_MBBL": (IMPORTS, "Biodiesel", "U.S. Imports of Biodiesel (Thousand Barrels)"),
    "M_EPOORDO_IM0_NUS-Z00_MBBL": (IMPORTS, "Renewable Diesel Fuel", "U.S. Imports of Renewable Diesel Fuel (Thousand Barrels)"),
}


def text(v):
    return "" if v is None or (isinstance(v, float) and pd.isna(v)) else str(v).strip()


def rows(data, url, retrieved):
    """EIA's records as rows; a record without a number has none."""
    out = []
    for r in data:
        sid = text(r.get("series"))
        if sid not in SERIES:
            raise RuntimeError(f"a series not asked for: {sid!r}")
        variable, product, name = SERIES[sid]
        if (text(r.get("product-name")), text(r.get("series-description"))) != (product, name):
            raise RuntimeError(f"{sid}: EIA's name is not as read: {r.get('product-name')!r}, {r.get('series-description')!r}")
        if text(r.get("units")) != "MBBL":
            raise RuntimeError(f"{sid}: a unit not as read: {r.get('units')!r}")
        month = text(r.get("period"))
        dt.date.fromisoformat(month + "-01")
        v = pd.to_numeric(r.get("value"), errors="coerce")
        if pd.isna(v):
            continue
        out.append(dict(entity=f"eia_biofuels_supply:{sid}", variable=variable, ts_utc=f"{month}-01T00:00:00Z", value=float(v), unit="kbbl",
                        freq="P1M", geo="US", market="", node=name, source=SOURCE, source_url=url, retrieved_at=retrieved, vintage=""))
    t = pd.DataFrame(out)
    if not len(t):
        raise RuntimeError("no record with a number")
    if t.duplicated(["entity", "variable", "ts_utc"]).any():
        raise RuntimeError("an (entity, variable, ts_utc) is given twice")
    gone = [s for s in SERIES if f"eia_biofuels_supply:{s}" not in set(t["entity"])]
    if gone:
        raise RuntimeError(f"no value for {', '.join(gone)}")
    return t


def missing(t):
    """{EIA's series id: the months without a value, from the series' first to the newest month of the whole table}."""
    newest, out = t["ts_utc"].max()[:7], {}
    for sid in SERIES:
        have = {x[:7] for x in t.loc[t["entity"] == f"eia_biofuels_supply:{sid}", "ts_utc"]}
        out[sid] = [m for m in pd.period_range(min(have), newest, freq="M").astype(str) if m not in have]
        last = max(have)
        if SERIES[sid][0] == MADE and [m for m in out[sid] if m < last]:
            raise RuntimeError(f"{sid}: a month missing from inside a production series: {[m for m in out[sid] if m < last]}")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="EIA's biodiesel and renewable diesel: U.S. plants' net production and imports, a month")
    ap.add_argument("--offline", action="store_true", help="the page from warehouse/raw only, no request")
    ap.add_argument("--fresh", action="store_true", help="ask again, even for a page saved in warehouse/raw")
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
    asked = [0]

    def get(params):
        """(EIA's answer, the address without the key, when it was retrieved)."""
        url = requests.Request("GET", API, params=params).prepare().url
        hit = None if args.fresh else ip.raw_cached(CONNECTOR, url)
        if hit:
            log(f"  raw file reused: {ip.redact(url)}")
            return json.loads(hit[0]), ip.redact(url), hit[1]["retrieved_at"]
        if args.offline:
            raise RuntimeError(f"offline: {ip.redact(url)} is not in warehouse/raw/{CONNECTOR}/")
        for attempt in (1, 2):
            if asked[0] >= CEILING:
                raise RuntimeError(f"the ceiling of {CEILING} requests is reached")
            asked[0] += 1
            time.sleep(PAUSE)
            r = requests.get(url, headers=UA, timeout=180)
            if r.status_code < 500 and r.status_code != 429:
                r.raise_for_status()
                return r.json(), ip.redact(url), dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            log(f"  {ip.redact(url)}: HTTP {r.status_code}; " + (f"asked once more in {RETRY_WAIT} s" if attempt == 1 else "not asked again"))
            if attempt == 1:
                time.sleep(RETRY_WAIT)
        raise RuntimeError(f"HTTP {r.status_code} twice for {ip.redact(url)}")

    try:
        key = ip.load_key("EIA_API_KEY", log)
        if not key:
            raise RuntimeError("EIA_API_KEY is not set (.env or the environment)")
        body, url, retrieved = get({"api_key": key, "frequency": "monthly", "data[]": "value", "facets[series][]": list(SERIES), "offset": 0,
                                    "length": LENGTH, "sort[0][column]": "period", "sort[0][direction]": "asc"})
        data, total = body["response"]["data"], int(body["response"]["total"])
        if len(data) != total:
            raise RuntimeError(f"{len(data):,} records read of the {total:,} EIA counts")
        s = rows(data, url, retrieved)[ip.SERIES_COLS].sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True)
        gaps, spans = missing(s), []
        for sid, (_, _, name) in SERIES.items():
            g = s[s["entity"] == f"eia_biofuels_supply:{sid}"]
            spans.append(f"{name.replace(' (Thousand Barrels)', '')} ({sid}) {g.ts_utc.min()[:7]} to {g.ts_utc.max()[:7]}, {len(g)} months"
                         + (f", none listed for {', '.join(gaps[sid])}" if gaps[sid] else ""))
        header = [
            "Energy Research Warehouse (ERW): EIA, biodiesel and renewable diesel fuel, the U.S.: net production of the biofuels plants, and imports, a month (session 31010)",
            "Shape: series (docs/datastandard.md v0). entity eia_biofuels_supply:<EIA's series id>; variable biofuels_plant_net_production or imports; unit kbbl "
            "(EIA's MBBL: thousand barrels in the month); ts_utc the month's first day; freq P1M; geo US; node EIA's name of the series, word for word.",
            f"Series: {'; '.join(spans)}.",
            f"A month EIA lists no record for, or gives without a number, has no row and is not written as a zero; nothing is filled. {total:,} records of EIA's, {len(s):,} rows. EIA revises past months.",
            "Production is fuel made at U.S. plants; imports are fuel made abroad. The two are not the parts of one total here: EIA's stocks, exports and use are in eia_petroleum_snd_monthly.",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/eia_biofuels_supply.py; {asked[0]} requests of {CEILING}; EIA's answer retrieved {retrieved}",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
            f"Source: {SOURCE} U.S. Energy Information Administration, Petroleum Supply Monthly, supply and disposition (API v2, route petroleum/sum/snd), {PAGE}",
            f"  access: {API}?frequency=monthly&data[]=value&facets[series][]=<each of the four>",
            'License: public (a work of the U.S. government; cite "U.S. Energy Information Administration, Petroleum Supply Monthly").',
        ]
        ip.write_snapshot(s, NAME, header, log, ip.SERIES_COLS)
        if not args.out_dir:
            ip.update_sources([dict(source=SOURCE, publisher="U.S. Energy Information Administration (EIA)",
                                    report="Petroleum Supply Monthly, supply and disposition (API v2)", report_url=PAGE, document_list=API,
                                    license="public", tables=[NAME])])
        results.append(dict(table=NAME, market="all", status="ok", detail=f"{len(s):,} rows"))
        print(f"{NAME}: {len(s):,} rows, {s['entity'].nunique()} series; {asked[0]} requests")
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
