#!/usr/bin/env python3
"""The ERW forecast's walk-forward backtests as warehouse tables: predict_demand_backtest and predict_price_backtest.

Energy Research Warehouse (ERW), session 11200 (chain 760, part D), data requests 3, 5 and 17 of
docs/state/data_requests_predict.md. warehouse/predict/run.py (and price_hubs.py) write each day's backtests as files in
the shape the method chose (data request 17, landed with chain 730's v6 in landing 1 of chain 760): the method in the
variable, so no key repeats. This script writes them as two tables in the series shape:

- predict_demand_backtest: entity eia930:<code> of the place; variable demand_forecast_<method>_mw (the two regressions);
  ts_utc the forecast hour's start; value the forecast (MW); vintage the hour the forecast is taken as made (x_made_utc
  of the file: the walk-forward's making time, nothing known later); x_lo and x_hi the band; x_horizon_days.
- predict_price_backtest: the price regression's backtest of each price place and of each hub of price_hubs.json, one
  row a place and hour (entity the place, or the hub; x_hub the hub).

Kept to the last 730 days before the newest hour (the backtest's cut that chooses the method, docs/methods/predict.md):
the whole backtest from July 2019 is about 8 million rows of demand (1.2 GB), which neither the archive nor Redivis is
asked to hold; the page files carry the scores of the whole span. Rewritten whole each run (iso_prices.write_snapshot),
a row already held with the same figure, band and making time keeping its earlier retrieved_at (keep_retrieved), so the
archive stores each day's new rows, not the whole table again.
Tier derived: a model's output, never a published or official figure. No request is made and no model is called.

    python warehouse/predict/predict_backtest_tables.py                       # the two tables, under the data lock
    python warehouse/predict/predict_backtest_tables.py --out-dir DIR         # a trial: the tables under DIR
    python warehouse/predict/predict_backtest_tables.py --from DIR            # the backtest files' folder (runs/predict_out)
"""
import argparse
import datetime as dt
import os
import sys
import traceback

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import iso_prices as ip  # noqa: E402

CONNECTOR = "predict_backtest_tables"
SOURCE = "erw:predict"
FROM = os.path.join(ROOT, "runs", "predict_out")
METHODS = "https://github.com/SamuelEnrique/erw/blob/main/docs/methods/"
DAYS = 730
COLS = ["entity", "variable", "ts_utc", "value", "unit", "freq", "source", "source_url", "retrieved_at", "vintage",
        "x_place", "x_hub", "x_method", "x_horizon_days", "x_lo", "x_hi"]
TABLES = {
    "demand": dict(name="predict_demand_backtest", files=["predict_demand_backtest.csv"], unit="MW", method="predict.md",
                   what="hourly demand of each EIA-930 region and large balancing authority, the walk-forward backtest of "
                        "the two regressions"),
    "price": dict(name="predict_price_backtest", files=["predict_price_backtest.csv", "predict_price_hubs_backtest.csv"],
                  unit="USD/MWh", method="predict_price.md",
                  what="day-ahead price at each price place's hub and at the hubs of price_hubs.json, the walk-forward "
                       "backtest of the regression"),
}


def read_file(path):
    return pd.read_csv(path, skiprows=ip.header_rows(path), dtype=str, keep_default_na=False)


def read_recent(paths, days=DAYS, chunk=1_000_000):
    """The files' rows of the last `days` days before their newest hour, read in chunks: the demand backtest is about
    1.3 GB, so it is never held whole (a first pass reads only ts_utc for the newest hour)."""
    newest = max(pd.read_csv(p, skiprows=ip.header_rows(p), usecols=["ts_utc"], dtype=str)["ts_utc"].max() for p in paths)
    cut = (pd.Timestamp(newest) - pd.Timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    out = []
    for p in paths:
        for c in pd.read_csv(p, skiprows=ip.header_rows(p), dtype=str, keep_default_na=False, chunksize=chunk):
            out.append(c[c["ts_utc"] > cut])
    return out


def table(frames, kind, retrieved):
    """The backtest files of one kind as the table's rows, kept to the last DAYS days before the newest hour."""
    x = pd.concat(frames, ignore_index=True)
    if x.empty:
        raise ValueError(f"the {kind} backtest files hold no row")
    for c in ("entity", "variable", "ts_utc", "value", "x_made_utc"):
        if c not in x.columns:
            raise ValueError(f"the {kind} backtest files have no column {c}")
    if (x[["entity", "variable", "ts_utc", "value"]] == "").any().any():
        raise ValueError(f"the {kind} backtest files have a row without its place, variable, hour or figure")
    newest = pd.Timestamp(x["ts_utc"].max())
    cut = (newest - pd.Timedelta(days=DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    x = x[x["ts_utc"] > cut]
    out = pd.DataFrame({
        "entity": x["entity"], "variable": x["variable"], "ts_utc": x["ts_utc"], "value": x["value"],
        "unit": TABLES[kind]["unit"], "freq": "PT1H", "source": SOURCE, "source_url": METHODS + TABLES[kind]["method"],
        "retrieved_at": retrieved, "vintage": x["x_made_utc"], "x_place": x.get("x_place", ""),
        "x_hub": x.get("x_hub", ""), "x_method": x.get("x_method", ""), "x_horizon_days": x.get("x_horizon_days", ""),
        "x_lo": x.get("x_lo", ""), "x_hi": x.get("x_hi", ""),
    })
    dup = out.duplicated(["entity", "variable", "ts_utc"])
    if dup.any():
        raise ValueError(f"the {kind} backtest repeats {int(dup.sum())} keys (entity, variable, ts_utc): not the chosen shape")
    return out.sort_values(["entity", "variable", "ts_utc"]).reset_index(drop=True), cut


KEEP_COLS = ["entity", "variable", "ts_utc", "value", "vintage", "x_lo", "x_hi", "retrieved_at"]


def keep_retrieved(t, prev_path, chunk=1_000_000):
    """A row the table already holds with the same figure, band and making time keeps its earlier retrieved_at, as the
    ERCOT reserve rollup's rows do: the archive stores only new or changed rows, and a 2.2 million row table rewritten
    with a new retrieved_at each day would be stored whole every day. Returns how many rows kept theirs."""
    if not os.path.exists(prev_path):
        return 0
    parts = [c for c in pd.read_csv(prev_path, skiprows=ip.header_rows(prev_path), dtype=str, keep_default_na=False,
                                    usecols=lambda c: c in KEEP_COLS, chunksize=chunk)]
    if not parts:
        return 0
    prev = pd.concat(parts, ignore_index=True)
    if set(prev.columns) != set(KEEP_COLS):
        return 0
    m = t[KEEP_COLS[:-1]].merge(prev, on=KEEP_COLS[:-1], how="left")["retrieved_at"]
    same = m.notna().values
    t.loc[same, "retrieved_at"] = m[same].values
    return int(same.sum())


def header(kind, t, cut, run_id, files):
    m = TABLES[kind]
    return [
        f"Energy Research Warehouse (ERW): the ERW forecast of the {m['what']} (tier derived: a model's output, not a "
        "published or official figure). Session 11200 (chain 760), data requests 3, 5 and 17.",
        "Shape: series (docs/datastandard.md v0). entity eia930:<code> of the place (a hub's own entity for a hub of "
        "price_hubs.json); variable the method's forecast; ts_utc the forecast hour's start (UTC); vintage the hour the "
        "forecast is taken as made in the walk-forward (nothing known later); x_lo and x_hi the band. Key: entity, "
        "variable, ts_utc.",
        f"Span: the last {DAYS} days before the newest hour (from {cut}, exclusive, to {t['ts_utc'].max()}): the "
        "backtest's cut that chooses the method; the whole span's scores are in site/data/predict/scores.json. "
        f"{t['entity'].nunique()} places; {t['variable'].nunique()} variables; {len(t)} rows.",
        f"Retrieved: {run_id} (UTC) by warehouse/predict/predict_backtest_tables.py, from runs/predict_out/{', '.join(files)} "
        "(written by warehouse/predict/run.py and price_hubs.py in the data machine's daily run)",
        f"Run log: warehouse/output/logs/{CONNECTOR}_{run_id}.log",
        f"Source: {SOURCE} the ERW's own forecast, from public EIA-930 demand and the operators' public hub prices, "
        f"{METHODS}{m['method']}",
        "License: public (derived by the ERW from public data).",
        f"Method: docs/methods/{m['method']}",
    ]


def main(argv=None):
    ap = argparse.ArgumentParser(description="The ERW forecast's backtests as warehouse tables (data requests 3, 5, 17)")
    ap.add_argument("--out-dir", help="a trial: the tables under this folder, not warehouse/output")
    ap.add_argument("--from", dest="src", default=FROM, help="the folder of run.py's backtest files")
    args = ap.parse_args(argv)
    if args.out_dir:
        raw_dir = ip.RAW_DIR
        ip.set_out_dir(args.out_dir)
        ip.RAW_DIR = raw_dir
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    now = dt.datetime.now(dt.timezone.utc)
    run_id = now.strftime("%Y%m%dT%H%M%SZ")
    retrieved = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"{CONNECTOR}_{run_id}.log"))
    results, written = [], []
    for kind, m in TABLES.items():
        try:
            files = [f for f in m["files"] if os.path.exists(os.path.join(args.src, f))]
            if not files:
                raise FileNotFoundError(f"none of {m['files']} under {args.src}")
            t, cut = table(read_recent([os.path.join(args.src, f) for f in files]), kind, retrieved)
            kept = keep_retrieved(t, os.path.join(ip.OUT_DIR, m["name"] + ".csv"))
            log(f"{m['name']}: {kept} of {len(t)} rows unchanged, their retrieved_at kept")
            ip.write_snapshot(t, m["name"], header(kind, t, cut, run_id, files), log, cols=COLS)
            written.append(m["name"])
            results.append(dict(table=m["name"], market="all", status="ok", detail=f"{len(t)} rows from {cut}"))
            print(f"{m['name']}: {len(t)} rows, {t['entity'].nunique()} places, from {cut} to {t['ts_utc'].max()}")
        except Exception:
            tb = ip.redact(traceback.format_exc())
            log(f"{m['name']} FAILED, no output file written:\n{tb}")
            print(f"{m['name']} FAILED, no output file written: {tb.strip().splitlines()[-1]}", file=sys.stderr)
            results.append(dict(table=m["name"], market="all", status="failed", detail=tb.strip().splitlines()[-1][:300]))
    if written and not args.out_dir:
        ip.update_sources([dict(source=SOURCE, publisher="Energy Research Warehouse (ERW), derived",
                                report="The ERW forecast of hourly demand and of day-ahead hub prices (warehouse/predict/)",
                                report_url=METHODS + "predict.md", document_list="", license="public", tables=written)])
    if not args.out_dir:
        ip.write_status(CONNECTOR, run_id, results)
    log.close()
    return 0 if all(r["status"] == "ok" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
