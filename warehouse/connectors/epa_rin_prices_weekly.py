#!/usr/bin/env python3
"""EPA's weekly average prices of Renewable Fuel Standard credits (RINs) by D code, and the RINs traded (session 31019).

Energy Research Warehouse (ERW) connector. One series table, warehouse/output/epa_rin_prices_weekly.csv, from the public
dashboard of the U.S. Environmental Protection Agency's (EPA) page RIN Trades and Price Information. EPA publishes these data
there only; its sheet tells a visitor to export the tables, and the three objects read here carry EPA's right to export:

    chart    Weekly D3, D4, D5 and D6 RINs Prices     one volume-weighted average price a week and D code
    price    RIN Price Table                          the same by RIN year (vintage) and QAP service type
    volume   RIN Transaction Volumes Export           RINs traded, by RIN year, assignment and QAP type

    entity    epa_rin:d3 (d4, d5, d6): all vintages together. THE SERIES TO DRAW.
              epa_rin:d3:rin2026:unverified (or q_rin): one vintage and QAP type, as EPA's table splits it
    variable  price_weekly_avg             USD for one RIN, separated RINs only, EPA's own average
              price_weekly_avg_new_year    vintage entities only: EPA splits the week that holds 1 January by the year of the
                                           transfer, and this is its row for the days from 1 January
              volume_separated, volume_assigned    RINs traded in the week (count), D code entities only: the sum of the rows of
                                           EPA's volume table over vintage, QAP type and transfer year
    ts_utc    the Monday the week begins on, as EPA dates it; freq P1W

No price is computed. A price is EPA's figure as its export gives it, rounded here to six decimals (its screen shows two). A
week in which EPA lists no trade has no row; nothing is filled.

The run stops when an object's title, columns or formula are not as read, when the rows are not all there, when a week is not a
Monday, when a price is outside EPA's own filters, when a chart price is outside the range of the vintages it averages, when the
two price objects do not hold the same weeks, or when the volumes do not add to EPA's total. Each run replaces the table whole.

    python warehouse/connectors/epa_rin_prices_weekly.py [--offline] [--out-dir DIR]

Ceiling: one page and one connection (about 30 questions on it). www.epa.gov's robots file allows the page; edap.epa.gov has no
robots file (HTTP 400 at its address) and shows an anonymous visitor no terms. License: public (EPA, read 55 of license_reads.csv).
"""

import argparse
import datetime as dt
import json
import os
import sys
import traceback

import pandas as pd
import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iso_prices as ip  # noqa: E402

NAME = CONNECTOR = "epa_rin_prices_weekly"
SOURCE = "epa:rfs_rin_prices"
HOST = "edap.epa.gov"
APP = "73b2b6a5-70c6-4820-b3fa-186ac094f10d"
PAGE = "https://www.epa.gov/fuels-registration-reporting-and-compliance-help/rin-trades-and-price-information"
SHEET = f"https://{HOST}/public/single/?appid={APP}&sheet="       # the two sheets EPA's page shows
TREND, DATA = SHEET + "cf371a09-8987-4eff-ae89-48a0d6a434ba", SHEET + "807da6b7-4d65-48bc-8615-013e01dd61c4"
SOCKET = f"wss://{HOST}/public/app/{APP}"
THROUGH = "c6ccbac6-6e00-4e91-b74f-0e9d0cb7d683"                  # EPA's line "EMTS transactions through ..."
UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-connector/0.1; +https://github.com/SamuelEnrique/erw)"}
CELLS = 10000                                                      # the most cells the dashboard gives in one answer

_ONLY = '{$<[Price_FUEL_CD]={"3","4","5","6"}>}'
OBJECTS = {
    "chart": dict(id="7c8498d9-0ecb-4580-9d5c-9ede039ea654", sheet=TREND, title="Weekly D3, D4, D5 and D6 RINs Prices",
                  columns=["Transfer Date by Week", "FUEL (D Code)", "RIN Prices"],
                  formula=f"Sum({_ONLY}Price_INTERMEDIATE_PRICE)/Sum({_ONLY}Price_TOTAL_RINS)"),
    "price": dict(id="302609e3-8b43-4ff5-ad9b-ebd53778889b", sheet=DATA, title="RIN Price Table",
                  columns=["Transfer Date by Week", "Transfer Year", "RIN Year", "Fuel (D Code)", "QAP Service Type", "RIN Price"],
                  formula="SUM(Price_INTERMEDIATE_PRICE)/Sum(Price_TOTAL_RINS)"),
    "volume": dict(id="679e0428-fa34-49ea-8e34-0d1457ca9f77", sheet=DATA, title="RIN Transaction Volumes Export",
                   columns=["Transfer Date by Week", "Transfer Year", "RIN Year", "Fuel (D Code)", "Assignment", "QAP Type", "Total RINs Traded"],
                   formula="Sum(VolumeTrade_TOTAL_RINS)"),
}
FIRST = pd.Timestamp("2010-06-28")                                 # the week of 1 July 2010, when EMTS opened
CAP = {"D3": 3.5, "D4": 3.0, "D5": 3.0, "D6": 3.0}                 # EPA's own price filters, the wider of its two periods
QAP = {"Unverified": "unverified", "Q-RIN": "q_rin"}
COLS = ip.SERIES_COLS + ["x_rin_year", "x_qap_type"]


def pull(log):
    """{name: the answer as bytes, saved as a raw file}. An anonymous visit: the page gives a session, and the page's own
    connection gives the three objects and EPA's line on what the data run through."""
    from websockets.sync.client import connect      # installed with supabase (requirements.txt)
    web = requests.Session()
    r = web.get(TREND, headers=UA, timeout=60)
    if r.status_code != 200 or not web.cookies:
        raise RuntimeError(f"HTTP {r.status_code} for {TREND}, {len(web.cookies)} session cookies")
    cookie = "; ".join(f"{c.name}={c.value}" for c in web.cookies)
    with connect(SOCKET, additional_headers={"Cookie": cookie}, user_agent_header=UA["User-Agent"], max_size=2 ** 26, open_timeout=60, ping_interval=None) as ws:
        asked = 0

        def ask(handle, method, *params):
            nonlocal asked
            asked += 1
            ws.send(json.dumps(dict(jsonrpc="2.0", id=asked, handle=handle, method=method, params=list(params))))
            while True:
                a = json.loads(ws.recv(timeout=ip.budget_timeout(SOCKET, 300)))
                if a.get("id") == asked:
                    if "error" in a:
                        raise RuntimeError(f"{method}: {a['error']}")
                    return a["result"]

        doc = ask(-1, "OpenDoc", APP)["qReturn"]["qHandle"]
        app = ask(doc, "GetAppLayout")["qLayout"]

        def layout(i):
            h = ask(doc, "GetObject", i)["qReturn"].get("qHandle")
            if not h:
                raise RuntimeError(f"the dashboard has no object {i}")
            return h, ask(h, "GetLayout")["qLayout"]

        through = layout(THROUGH)[1]["qHyperCube"]["qGrandTotalRow"][0]["qText"]
        out = {}
        for name, o in OBJECTS.items():
            h, lay = layout(o["id"])
            cube, prop = lay["qHyperCube"], ask(h, "GetProperties")["qProp"]
            wide, high = cube["qSize"]["qcx"], cube["qSize"]["qcy"]
            step, rows = CELLS // wide, []
            for top in range(0, high, step):
                area = dict(qLeft=0, qTop=top, qWidth=wide, qHeight=min(step, high - top))
                rows += ask(h, "GetHyperCubeData", "/qHyperCubeDef", [area])["qDataPages"][0]["qMatrix"]
            body = dict(app=app["qTitle"], reloaded=app["qLastReloadTime"], through=through, object=o["id"],
                        title=prop.get("title") or lay["qMeta"].get("title") or "", privileges=lay["qMeta"].get("privileges") or [],
                        selections=lay.get("qSelectionInfo") or {}, columns=[c["qFallbackTitle"] for c in cube["qDimensionInfo"] + cube["qMeasureInfo"]],
                        formula=[m["qDef"]["qDef"] for m in prop["qHyperCubeDef"]["qMeasures"]], size=[wide, high],
                        total=cube["qGrandTotalRow"][0]["qNum"], rows=[[[c.get("qText"), c.get("qNum")] for c in row] for row in rows])
            out[name] = json.dumps(body).encode("utf-8")
            ip.RAW.record(address(name), 200, out[name], {})
            log(f"  {name}: {high} rows, {len(out[name])} bytes")
    return out


def address(name):
    """The name a raw file is kept under: the sheet's address with the object's id."""
    return f"{OBJECTS[name]['sheet']}&obj={OBJECTS[name]['id']}"


def frame(name, body):
    """The rows of one object, its title, columns, formula and size checked: w the Monday, the texts, and last the number."""
    o = OBJECTS[name]
    got = (body["title"], body["columns"], body["formula"])
    if got != (o["title"], o["columns"], [o["formula"]]):
        raise RuntimeError(f"{name}: the title, the columns or the formula are not as read: {got}")
    if "exportdata" not in body["privileges"] or body["selections"]:
        raise RuntimeError(f"{name}: not open to export, or shown with a selection: {body['privileges']}, {body['selections']}")
    if [len(o["columns"]), len(body["rows"])] != body["size"] or not body["rows"]:
        raise RuntimeError(f"{name}: {len(body['rows'])} rows read, the object has {body['size']}")
    d = pd.DataFrame([[r[0][1]] + [c[0] for c in r[1:-1]] + [r[-1][1]] for r in body["rows"]], columns=["w"] + o["columns"][1:-1] + ["value"])
    d["w"] = pd.Timestamp("1899-12-30") + pd.to_timedelta(pd.to_numeric(d["w"], errors="coerce"), unit="D")
    shown = pd.to_datetime(pd.Series([r[0][0] for r in body["rows"]]), format="%m/%d/%Y", errors="coerce")
    d["value"] = pd.to_numeric(d["value"], errors="coerce")
    if d.isna().any().any() or (d["w"] != shown).any() or (d["w"].dt.dayofweek != 0).any() or d["w"].min() != FIRST:
        raise RuntimeError(f"{name}: an empty cell, a week that is not a Monday, or a first week that is not {FIRST:%Y-%m-%d} (it is {d['w'].min()})")
    code = d.pop("FUEL (D Code)").radd("D") if name == "chart" else d.pop("Fuel (D Code)")
    if set(code) != set(CAP):
        raise RuntimeError(f"{name}: the D codes are {sorted(set(code))}")
    d["d"] = code
    if (d["value"] <= 0).any() or (name != "volume" and (d["value"] > code.map(CAP) + 1e-9).any()):
        raise RuntimeError(f"{name}: a value not above zero, or a price above EPA's own filter")
    if d.drop(columns="value").duplicated().any():
        raise RuntimeError(f"{name}: a row given twice")
    return d


def shape(bodies):
    """The table's rows (entity, variable, w, value, unit, node, x_rin_year, x_qap_type)."""
    chart, price, volume = (frame(n, bodies[n]) for n in OBJECTS)
    if len({(b["reloaded"], b["through"]) for b in bodies.values()}) != 1 or not bodies["chart"]["through"].startswith("EMTS transactions through "):
        raise RuntimeError("the three objects are not of one state of the dashboard, or EPA's line on what they run through is not as read")
    if volume["value"].sum() != bodies["volume"]["total"]:
        raise RuntimeError(f"volume: the rows add to {volume['value'].sum():,.0f}, EPA's total is {bodies['volume']['total']:,.0f}")
    parts = price.groupby(["w", "d"])["value"].agg(["min", "max"]).reset_index().merge(chart, on=["w", "d"], how="outer")
    if parts.isna().any().any():
        raise RuntimeError("the chart and the price table do not hold the same weeks")
    if ((parts["value"] < parts["min"] - 1e-6) | (parts["value"] > parts["max"] + 1e-6)).any():
        raise RuntimeError("a chart price outside the range of the vintages it averages")
    late = price["Transfer Year"].astype(int) - price["w"].dt.year          # 1: the days from 1 January of a week that holds it
    if not (late.isin([0, 1]) & ((late == 0) | ((price["w"] + pd.Timedelta(days=6)).dt.year > price["w"].dt.year))).all():
        raise RuntimeError("price: a transfer year that is not the week's")
    entity = "epa_rin:" + chart["d"].str.lower()
    one = pd.DataFrame(dict(entity=entity, variable="price_weekly_avg", w=chart["w"], value=chart["value"].round(6), unit="USD", node=chart["d"], x_rin_year="", x_qap_type=""))
    vint = pd.DataFrame(dict(entity="epa_rin:" + price["d"].str.lower() + ":rin" + price["RIN Year"] + ":" + price["QAP Service Type"].map(QAP),
                             variable=late.map({0: "price_weekly_avg", 1: "price_weekly_avg_new_year"}), w=price["w"], value=price["value"].round(6), unit="USD",
                             node=price["d"], x_rin_year=price["RIN Year"], x_qap_type=price["QAP Service Type"]))
    if set(volume["Assignment"]) != {"Assigned", "Separated"}:
        raise RuntimeError(f"volume: the assignments are {sorted(set(volume['Assignment']))}")
    v = volume.groupby(["w", "d", "Assignment"], as_index=False)["value"].sum()
    vol = pd.DataFrame(dict(entity="epa_rin:" + v["d"].str.lower(), variable="volume_" + v["Assignment"].str.lower(), w=v["w"], value=v["value"].astype("int64").astype(object),
                            unit="count", node=v["d"], x_rin_year="", x_qap_type=""))
    s = pd.concat([one.astype({"value": object}), vint.astype({"value": object}), vol], ignore_index=True)
    if s["entity"].isna().any() or s.duplicated(["entity", "variable", "w"]).any():
        raise RuntimeError("a QAP type not as read, or an (entity, variable, ts_utc) given twice")
    return s


def main(argv=None):
    ap = argparse.ArgumentParser(description="EPA's weekly average RIN prices by D code, and the RINs traded")
    ap.add_argument("--offline", action="store_true", help="the saved answers only, no request")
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
        if args.offline:
            hits = {n: ip.raw_cached(CONNECTOR, address(n)) for n in OBJECTS}
            if not all(hits.values()):
                raise RuntimeError(f"offline: not in warehouse/raw/{CONNECTOR}/: {[n for n, h in hits.items() if not h]}")
            raw, retrieved = {n: h[0] for n, h in hits.items()}, min(h[1]["retrieved_at"] for h in hits.values())
        else:
            raw, retrieved = ip.with_retries(SOCKET, lambda: pull(log), log), ip.utc_iso(pd.Timestamp.now(tz="UTC"))
        bodies = {n: json.loads(b) for n, b in raw.items()}
        s = shape(bodies)
        through, vintage = bodies["chart"]["through"], ip.utc_iso(pd.Timestamp(bodies["chart"]["reloaded"]))
        s["ts_utc"] = s["w"].dt.strftime("%Y-%m-%dT00:00:00Z")
        s["source_url"] = [TREND if v == "price_weekly_avg" and not y else DATA for v, y in zip(s["variable"], s["x_rin_year"])]
        s = s.assign(freq="P1W", geo="US", market="", source=SOURCE, retrieved_at=retrieved, vintage=vintage)[COLS]
        s = s.sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True)
        main4 = s[(s["x_rin_year"] == "") & (s["variable"] == "price_weekly_avg")]
        spans = "; ".join(f"{n} {len(g)} weeks, {g['ts_utc'].min()[:10]} to {g['ts_utc'].max()[:10]}" for n, g in main4.groupby("node"))
        header = [
            "Energy Research Warehouse (ERW): EPA's weekly average prices of Renewable Fuel Standard credits (RINs) by D code, and the RINs traded (session 31019)",
            "Shape: series (docs/datastandard.md v0). entity epa_rin:d<code>, all vintages together, the series to draw, or epa_rin:d<code>:rin<year>:<QAP type>, one vintage and QAP type; "
            "variable price_weekly_avg, unit USD, the price of ONE RIN; price_weekly_avg_new_year, the days from 1 January of a week EPA splits there (vintage entities only); volume_separated and volume_assigned, unit count, RINs traded; "
            "ts_utc the Monday the week begins on, as EPA dates it; freq P1W; node the D code.",
            f"Prices of all vintages: {spans}. {through} (EPA's words). A week EPA lists no trade in has no row; nothing is filled.",
            "Prices are EPA's own: the volume-weighted average of the week's trades of separated RINs by transfer date, after EPA's price filters (docs/methods/epa_rin_prices_weekly.md), rounded here to six decimals. "
            "Volumes are the sums of EPA's rows over vintage, QAP type and transfer year, with no price filter.",
            f"Retrieved: {run_id} (UTC) by warehouse/connectors/epa_rin_prices_weekly.py; the data retrieved {retrieved}; EPA last reloaded the dashboard {vintage}",
            f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
            f"Raw files: warehouse/raw/{CONNECTOR}/ (not in git)",
            f"Source: {SOURCE} U.S. Environmental Protection Agency, RIN Trades and Price Information (EPA Moderated Transaction System), {PAGE}",
            f"  access: {TREND} (the chart), {DATA} (the price and volume tables)",
            'License: public (EPA: the agency\'s information is in the public domain unless noted; cite "U.S. EPA, RIN Trades and Price Information, EMTS data").',
        ]
        ip.write_snapshot(s, NAME, header, log, COLS)
        if not args.out_dir:
            ip.update_sources([dict(source=SOURCE, publisher="U.S. Environmental Protection Agency (EPA)", report="RIN Trades and Price Information (EMTS)",
                                    report_url=PAGE, document_list=DATA, license="public", tables=[NAME])])
        results.append(dict(table=NAME, market="all", status="ok", detail=f"{len(s):,} rows"))
        print(f"{NAME}: {len(s):,} rows, {s['entity'].nunique()} entities; {spans}; {through}")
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
