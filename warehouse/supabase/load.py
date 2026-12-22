#!/usr/bin/env python3
"""Load the ERW live set into Supabase (session 10).

Energy Research Warehouse (ERW). Upserts only the live set that
warehouse/supabase/live_set.yaml defines. Rows go into the shape tables
series, entities and events (with table_name and license); coverage.csv goes
into catalogue and sources.csv into sources. The schema is
warehouse/supabase/migrations/, applied by warehouse/supabase/apply.py.

    python warehouse/supabase/load.py              # load, reconcile, check the size
    python warehouse/supabase/load.py --dry-run    # select and count only; no network
    python warehouse/supabase/load.py --only '^energy_projects$'   # some tables only (session 16)

Writes with SUPABASE_URL and SUPABASE_SERVICE_KEY (the service role bypasses
row-level security; the key is never printed). For each table:
- the live-set rows are selected from the CSV (whole, or the last N days);
- the rows Supabase already holds for that table are read and compared with
  them, column by column (session 11);
- only rows that are new or changed are upserted, stamped with this run's
  loaded_at (so loaded_at is the run that last wrote a row);
- rows Supabase holds that the selection no longer has (older than the window,
  or gone from the source) are deleted;
- count(*) in Supabase for that table_name must equal the selected CSV rows.
Session 13: a table whose selected rows hash (SHA-256, with its license) to the
value stored in catalogue.rows_sha256 by the last successful load is skipped
without reading it back; its count is still reconciled.
Session 11: the session 10 loader upserted every row on every run. Postgres keeps
the old copy of an updated row until a vacuum, so each full rewrite added the
size of the live set again (219 MB after the first load, 339 MB after the
second). Writing only what changed keeps a daily run's churn to the new days.
Session 16: --only REGEX (repeatable) loads only the live-set tables it matches, with their
headers and catalogue rows, and leaves every other table, and the catalogue's other rows, as
Supabase has them. For a machine whose other tables are older than the last CI load.
Then pg_database_size (function erw_db_size) must be under max_mb (400 since session 19; 7,500 since session 59, the Pro plan), or the
run fails. Exit 1 on any failure.
Session 18: GitHub run 4 failed twice over: "sources: CSV 100, Supabase 101" (a source that
left sources.csv stayed in Supabase, as sources were only upserted) and pg_database_size
300.6 MB, over max_mb (the series table held 62,631 dead row versions). Deleting from and
compacting the shared database is left to a person: every run now names the stale sources,
--prune-source NAME deletes one such source by name and nothing else (session 30026).
--prune deletes them and the rows of every table in coverage.csv no live-set rule matches,
and --vacuum-full compacts the shape tables through SUPABASE_DB_URL (only VACUUM FULL
shrinks pg_database_size). The scheduled run passes neither flag.
live_set.yaml "select" also takes include (keep only these values), since (series rows from
this time on) and days (series rows of the last N days, a window for one table).
Session 29 (human ruling, after 274.8 MB became 377.2 MB of 400 in one day): every load ends
with a vacuum of the shape tables through SUPABASE_DB_URL, VACUUM (FULL, ANALYZE), which
returns the space of the rows the load replaced, and prints pg_database_size before the load
and after the vacuum; the max_mb check reads the size after. Without SUPABASE_DB_URL (a
repository secret the daily workflow passes when it is set) the vacuum is skipped with a
warning and the run is not failed for it. --no-vacuum skips it on purpose.
Session 45: daily run 12's VACUUM FULL held the shape tables for about ten minutes, so every
load now ends with a plain VACUUM (ANALYZE), which marks the replaced rows' space for reuse and
takes no exclusive lock. VACUUM (FULL, ANALYZE), which returns the space to the operating system
and shrinks pg_database_size, runs only with --vacuum-full, a person's command (docs/runbook.md).
The warn_mb warning (350 MB) is unchanged.
Session 90: /contracts timed out on production. Its summary (internal_eqr_summary, migration 020) counted the live rows
of ferc_eqr_contracts on every request, with the public key, whose statements are cancelled after 3 seconds. The summary
is now computed here, from the rows this run loads (eqr_summary), and stored once (eqr_summary_store, migration 021);
the page's function reads that one row. A load of the table that cannot store its summary fails the table.
"""

import argparse
import datetime as dt
import hashlib
import json
import math
import os
import re
import sys
import urllib.parse

import pandas as pd
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "warehouse", "output")
LIVE = yaml.safe_load(open(os.path.join(HERE, "live_set.yaml"), encoding="utf-8"))
BATCH = 1000
TS_FMT = "%Y-%m-%dT%H:%M:%SZ"

SERIES_COLS = ["entity", "variable", "ts_utc", "value", "unit", "freq", "geo", "market", "node",
               "source", "source_url", "retrieved_at", "vintage"]
ENTITY_COLS = ["entity_id", "entity_type", "name", "geo", "lat", "lon", "capacity_mw", "status",
               "status_date", "operator", "source", "source_url", "retrieved_at", "vintage"]
EVENT_COLS = ["event_id", "event_date", "event_type", "parties", "entity_ids", "mw", "price",
              "currency", "status", "source", "source_url"]
SHAPES = {"series": (SERIES_COLS, ["table_name", "entity", "variable", "ts_utc", "event"]),
          "entities": (ENTITY_COLS, ["table_name", "entity_id"]),
          "events": (EVENT_COLS, ["table_name", "event_id"])}
NUMERIC = {"value", "lat", "lon", "capacity_mw", "mw", "price"}
# Session 29: partition columns of consolidated series tables that Supabase stores (migration 009). A row that
# has none is compared exactly as before, so no other table's rows are rewritten.
SERIES_PARTITION = ["ba", "event"]  # session 36C: event (migration 011), part of the series key
MIGRATIONS = os.path.join(ROOT, "warehouse", "metadata", "table_migrations.csv")
TIMESTAMP = {"ts_utc", "retrieved_at", "event_date"}
# Session 455: when a row was retrieved, not what it says. A rebuild stamps every row anew; a row whose values have not
# moved is not written again (session 438 wrote 30,232 rows for 8 changed values), and a copy older by its stamps but
# equal in value is no rollback (session 374's 31 refusals)
STAMPS = {"retrieved_at"}
VACUUM_SHARE = 0.01  # session 455: series is vacuumed after a load only when the load changed more than this share of it
# Session 477: the database gate before the first write (scripts/db_probe.py, session 431: one page-shaped read under
# 5 seconds, open under 3), a skip under warehouse/health.py when it is closed; and a pause after a large table's write,
# so that the disk is not asked for the next table at once (the night of 20 to 21 October 2026, docs/state/database_2026-10-21.md)
GATE_SKIP = 75
PAUSE_ROWS, PAUSE_S = 100_000, 10
CAT_NUMERIC = {"n_nodes", "n_rows"}


def env(name):
    v = os.environ.get(name)
    if not v:
        from dotenv import dotenv_values
        v = dotenv_values(os.path.join(ROOT, ".env")).get(name)
    v = (v or "").strip()
    if not v:
        raise SystemExit(f"{name} is not set (.env or environment); nothing loaded")
    return v


# the owner's yes of 30 November 2026, item 2: the rows of a table marked "license needed" that the ERW does not
# hold a license to show are stored with this license, which row-level security (migration 002) serves to nobody, so the
# public key reads the table's other rows and none of these. The warehouse and the live set keep them.
HELD_ROW_LICENSE = "internal"
# A grid publisher's prefix, as the site has it (site/lib/license.ts, GRID_PREFIX)
GRID_PREFIX = {"ISO-NE": "isone", "MISO": "miso", "NYISO": "nyiso", "PJM": "pjm", "SPP": "spp", "CAISO": "caiso", "ERCOT": "ercot"}
# Rows of a held grid that rest on EIA's public data alone (item 4 of the same page): the variables that stay public
EIA_VARIABLES = {"clean_energy_summary": re.compile(r"^(?!.*cost)"), "hub_price_comparison": re.compile(r"^grid_carbon_")}
_HELD = {}


def grid_of(entity):
    """The grid an id is a grid's own by, or "": what site/lib/license.ts gridOfEntity answers ("nyiso:N.Y.C.", "iso:nyiso",
    "nyiso_queue:1630", "nyiso_load_queue:1"), so a row the site draws today is a row the public key still reads."""
    got = re.match(r"^([A-Za-z0-9_-]+):(.*)$", str(entity or ""))
    if not got:
        return ""
    head, rest, names = got.group(1).lower(), got.group(2).lower(), set(GRID_PREFIX.values())
    queue = re.match(r"^([a-z]+)_(?:load_)?queue$", head)
    if head in names:
        return head
    if queue and queue.group(1) in names:
        return queue.group(1)
    return rest if head == "iso" and rest in names else ""


def held_rule(name):
    """How a table's rows are held today: None (not held for a license), ("whole", ()) or ("rows", its deciding publishers).
    Held by row when every publisher that decides it is a grid operator, or one whose rows are known by their ids
    (held_public.PUBLISHER_ROWS); else whole, as the site holds it (site/lib/license.ts, licenseByGrid). A table is held for
    the grids that decide it and no other: PJM's rows of a table ISO-NE, MISO and NYISO decide are EIA's, and are drawn."""
    if not _HELD:
        sys.path.insert(0, os.path.join(ROOT, "warehouse"))
        import held_public as hp
        _HELD.update(tables=hp.held_tables(ROOT), pubs=hp.publishers(ROOT), by_id=hp.PUBLISHER_ROWS)
    if _HELD["tables"].get(name) != "license needed":
        return None
    pubs = tuple(_HELD["pubs"].get(name) or ())
    by_row = bool(pubs) and all(p in GRID_PREFIX or p in _HELD["by_id"] for p in pubs)
    return ("rows" if by_row else "whole", pubs)


def held_mask(name, rows):
    """For each row (a dict of the table's own columns, or of the live set's), whether it is held for a license."""
    rule = held_rule(name)
    if rule is None:
        return [False] * len(rows)
    if rule[0] == "whole":
        return [True] * len(rows)
    ids = [_HELD["by_id"][p] for p in rule[1] if p in _HELD["by_id"]]
    grids = {GRID_PREFIX[p] for p in rule[1] if p in GRID_PREFIX}
    eia = EIA_VARIABLES.get(name)

    def one(r):
        if eia and eia.search(str(r.get("variable") or "")):
            return False
        if any(grid_of(r.get(c)) in grids for c in ("entity", "entity_id", "event_id")) or str(r.get("market") or "").split("_")[0] in grids:
            return True
        return any(p.search(str(r.get(c) or "")) for p in ids for c in ("entity_id", "event_id", "source", "source_url", "operator"))
    return [one(r) for r in rows]


def read_table(name):
    path = os.path.join(OUT, name + ".csv")
    with open(path, encoding="utf-8") as f:
        n = sum(1 for line in f if line.startswith("#"))
    return pd.read_csv(path, skiprows=n, dtype=str, keep_default_na=False, na_values=[])


def shape_of(df):
    cols = list(df.columns)
    if cols[:2] == ["entity_id", "entity_type"]:
        return "entities"
    if cols[:1] == ["event_id"]:
        return "events"
    return "series"


def live_rule(n):
    """(rule, days) of the live-set rule a table name matches, or None."""
    if any(re.match(p, n) for p in LIVE["full"]):
        return "full", None
    if any(re.match(p, n) for p in LIVE["recent"]["tables"]):
        return "recent", LIVE["recent"]["days"]
    return None


def hold(cov, plan, held=None):
    """Session 85: the tables live_set.yaml's catalogue_hold names stay out of the live catalogue and of the live set.
    The home page counts the catalogue's public tables and rows; a new public table would move those numbers the day
    it is loaded, and while the live site is frozen for a reviewer no live number may move. A held table is in
    coverage.csv, the archive and its Redivis draft as any other; only Supabase does not hear of it, until a person
    takes its name off the list. Returns (coverage without them, plan without them, the names held)."""
    held = set(LIVE.get("catalogue_hold") or [] if held is None else held)
    return (cov[~cov["table"].isin(held)].reset_index(drop=True), [p for p in plan if p[0] not in held],
            sorted(held & set(cov["table"])))


def live_flag(table, live_names, review=None):
    """Session 102: what the catalogue says of a table: "yes" loaded, "no" not loaded, "review" loaded for a page in
    review and held out of the public catalogue (live_set.yaml, review_hold)."""
    review = set(LIVE.get("review_hold") or [] if review is None else review)
    if table not in live_names:
        return "no"
    return "review" if table in review else "yes"


# Chain 900 (session 21001): the hub histories' daily append lines, as warehouse/metadata/build_coverage.py reads them
# (chain 840, row FW31). From 10 December build_coverage.py set a table's last_run to the later of its 'Retrieved:'
# run and these, while this loader still read the 'Retrieved:' run alone: on 11 December the two disagreed on
# iso_hub_prices_history and the daily run's load was refused ("coverage describes the run 2026-12-11T15:14:39Z, the
# file is from 2026-11-30T04:00:30Z"). Both now read the header by the same rule; tests/test_c900_load_header.py
# holds them to it.
APPENDED_RUNS = (re.compile(r"Appended: (\d{8}T\d{6}Z) \(UTC\) by warehouse/connectors/hub_history\.py"),
                 re.compile(r"newest (?:appended )?run (\d{8}T\d{6}Z) \(UTC\) by warehouse/connectors/hub_history\.py"))


def header_run(header):
    """The run a table's header names, as build_coverage.last_run reads it: the first 'Retrieved:' run, or the later
    run of the hub histories' daily append where the header names one; '' when there is no 'Retrieved:' line."""
    run = ""
    for line in header:
        m = re.search(r"Retrieved: (\d{8}T\d{6}Z)", line)
        if m:
            run = m.group(1)
            break
    if not run:
        return ""
    for line in header:
        for rx in APPENDED_RUNS:
            for m in rx.finditer(line):
                run = max(run, m.group(1))
    return dt.datetime.strptime(run, "%Y%m%dT%H%M%SZ").strftime(TS_FMT)


def coverage_stale(cov, names, out=None):
    """Session 65: the tables whose coverage row no longer describes the file on this machine, as (table, reason).

    Session 64 ran `build_coverage.py | tail`: the pipe hid the build's failure, coverage.csv stayed as it was, and
    the loader ran on it. Coverage gives each loaded row its license and the catalogue its counts, so a load on a
    coverage older than the tables is refused. A table is described when coverage's n_rows is the file's row count
    and coverage's last_run is the run in the file's own 'Retrieved:' header line (what build_coverage.py reads);
    comparing contents, not file times, so a table restored from Redivis or the archive still matches."""
    out = OUT if out is None else out
    by = {r["table"]: r for r in cov.to_dict("records")}
    stale = []
    for n in names:
        if n not in by:
            stale.append((n, "not in coverage.csv"))
            continue
        import csv
        header = []
        with open(os.path.join(out, n + ".csv"), encoding="utf-8", newline="") as f:
            pos = f.tell()
            line = f.readline()
            while line.startswith("#"):  # the provenance header; comment lines come only before the header row
                header.append(line)
                pos = f.tell()
                line = f.readline()
            f.seek(pos)
            rows = sum(1 for _ in csv.reader(f)) - 1  # records, not lines: a quoted field may hold a line break
        run = header_run(header)
        if str(by[n]["n_rows"]) != str(rows):
            stale.append((n, f"coverage says {by[n]['n_rows']} rows, the file holds {rows}"))
        elif by[n].get("last_run", "") != run:
            stale.append((n, f"coverage describes the run {by[n].get('last_run') or 'none'}, the file is from {run or 'none'}"))
    return stale


def select_live():
    """[(table, rule, days)] for every table in warehouse/output the live set includes."""
    names = sorted(os.path.splitext(f)[0] for f in os.listdir(OUT) if f.endswith(".csv"))
    return [(n, *live_rule(n)) for n in names if live_rule(n)]


def delete_table_rows(client, shape, names):
    """Delete every row of these tables from a shape table, in batches by primary key, so a
    large table does not hit the API's statement timeout."""
    key = SHAPES[shape][1][1]
    for name in names:
        while True:
            ids = [r[key] for r in client.table(shape).select(key).eq("table_name", name)
                   .limit(BATCH).execute().data]
            if not ids:
                break
            for i in range(0, len(ids), 200):
                client.table(shape).delete().eq("table_name", name).in_(key, ids[i:i + 200]).execute()


EQR = "ferc_eqr_contracts"


def eqr_summary(df):
    """Session 90: the counts /contracts states, over the rows of ferc_eqr_contracts the live set holds: what migration
    020's internal_eqr_summary counted in SQL on every request, computed once here. Counts only: rows, rows with a rate
    filed as a number, the first and last execution date, the quarters filed for, and rows by month of execution, by
    product name (in capitals: FERC's names come in more than one spelling) and by delivery balancing authority."""
    def col(c):
        return df[c] if c in df.columns else pd.Series([""] * len(df), index=df.index)
    day = df["event_date"].str[:10]
    priced = col("x_rate") != ""
    product = col("x_product_name").str.upper()
    ba = col("x_point_of_delivery_balancing_authority").where(col("x_point_of_delivery_balancing_authority") != "", "not stated")
    g = pd.DataFrame({"month": day.str[:7], "product": product, "ba": ba, "priced": priced})

    def by(key, with_priced=True):
        t = g.groupby(key, sort=True).agg(rows=("priced", "size"), priced=("priced", "sum")).reset_index()
        return [{key: r[key], "rows": int(r["rows"]), **({"priced": int(r["priced"])} if with_priced else {})}
                for r in t.to_dict("records")]
    most = lambda rows, key: sorted(rows, key=lambda r: (-r["rows"], r[key]))
    out = {
        "rows": int(len(df)), "priced": int(priced.sum()),
        "first": day.min() if len(df) else None, "last": day.max() if len(df) else None,
        "quarters": sorted(q for q in col("x_quarter").unique() if q != ""),
        "by_month": by("month"), "by_product": most(by("product"), "product"), "by_ba": most(by("ba", False), "ba"),
    }
    # session 7019 (chain 301, done-line request 20): the rows and the priced rows by quarter of execution, product group
    # and delivery balancing authority, so the page's count beside a quarter can follow the product and authority chosen
    # and a year reads as its four quarters. The groups are warehouse/derived/eqr_buyers.py's (PRODUCTS), every other
    # product "other"; the authority's code trimmed and in capitals, "not stated" for none.
    groups = {"ENERGY": "energy", "CAPACITY": "capacity", "TOLLING ENERGY": "tolling"}
    d = pd.to_datetime(day, errors="coerce")
    quarter = d.dt.year.astype("Int64").astype(str) + "_Q" + d.dt.quarter.astype("Int64").astype(str)
    code = col("x_point_of_delivery_balancing_authority").str.strip().str.upper()
    q = pd.DataFrame({"quarter": quarter.where(d.notna(), "not dated"), "group": product.str.strip().map(groups).fillna("other"),
                      "ba": code.where(code != "", "not stated"), "priced": priced})
    t = q.groupby(["quarter", "group", "ba"], sort=True).agg(rows=("priced", "size"), priced=("priced", "sum")).reset_index()
    out["by_quarter_group_ba"] = [{"quarter": r["quarter"], "group": r["group"], "ba": r["ba"], "rows": int(r["rows"]), "priced": int(r["priced"])}
                                  for r in t.to_dict("records")]
    # chain 795: which quarter's filings the rows of each quarter of execution come from, so the page says it
    if "x_quarter" in df.columns and len(df):
        f = pd.DataFrame({"quarter": execution_quarter(df["event_date"]), "file": df["x_quarter"]})
        f = f[(f["quarter"] != "") & (f["file"] != "")].groupby(["quarter", "file"], sort=True).size()
        out["by_quarter_file"] = [{"quarter": a, "file": b, "rows": int(n)} for (a, b), n in f.items()]
    largest = eqr_largest()
    if largest:
        out["largest"] = largest  # session 99: the largest buyers and sellers, from the whole quarter's file
    terms = eqr_terms()
    if terms:
        out["terms"] = terms      # session 125: megawatts, prices read from words, tags, changes by quarter
    return out


def eqr_terms(top=None, out_dir=None):
    """Session 125: what /contracts states from warehouse/derived/eqr_terms.py's three tables: the parties ranked by the
    megawatts their contracts state, the count of prices read from words and of those left unread by reason, the tags,
    and the contracts new and gone by quarter. None when the tables are not on this machine. Internal, like
    eqr_largest: it goes only into the stored summary, which answers only with the internal token."""
    top = top or EQR_TOP
    d = out_dir or OUT
    paths = {n: os.path.join(d, n + ".csv") for n in ("ferc_eqr_contract_terms", "ferc_eqr_party_mw", "ferc_eqr_quarter_changes")}
    if not all(os.path.exists(p) for p in paths.values()):
        return None

    def table(path):
        with open(path, encoding="utf-8") as f:
            n = 0
            for line in f:
                if not line.startswith("#"):
                    break
                n += 1
        return pd.read_csv(path, skiprows=n, dtype=str, keep_default_na=False, na_values=[], low_memory=False)
    t, m, c = table(paths["ferc_eqr_contract_terms"]), table(paths["ferc_eqr_party_mw"]), table(paths["ferc_eqr_quarter_changes"])
    by_mw = {}
    for role in ("buyer", "seller"):
        by_mw[role] = {}
        for product in ("energy", "capacity", "tolling"):
            g = m[(m["x_role"] == role) & (m["x_product"] == product)].copy()
            g["rank"] = g["x_rank_mw"].astype(int)
            g = g.sort_values("rank")
            by_mw[role][product] = {
                "parties": int(len(g)), "mw": round(float(g["x_mw_stated"].astype(float).sum()), 1), "contracts_with_mw": int(g["x_contracts_with_mw"].astype(int).sum()),
                "top": [{"rank": int(r.rank), "name": r.name, "mw": float(r.x_mw_stated), "contracts_with_mw": int(r.x_contracts_with_mw), "contracts": int(r.x_contracts),
                         # session 7016: the place in ferc_eqr_party_totals; blank (None) for a party that table does not hold
                         "rank_contracts": int(r.x_rank_contracts) if str(r.x_rank_contracts) not in ("", "nan") else None,
                         "contracts_over": int(r.x_contracts_over)} for r in g.head(top).itertuples()],
            }
    scope = t[(t["status"] == "in_force") & t["x_product"].isin(["energy", "capacity", "tolling"])]
    stated = {}
    for product, g in scope.groupby("x_product"):
        ranked = g[g["x_mw_ranked"] == "yes"]
        stated[product] = {"contracts": int(g["x_contract"].nunique()), "contracts_with_mw": int(ranked["x_contract"].nunique()),
                           "contracts_over": int(g[g["x_mw_ranked"] == "no"]["x_contract"].nunique())}
    words = t[(t["x_price_words"] != "") | (t["x_price_unread"] != "")]
    read = t[t["x_price_words"] != ""]
    tolling = t[t["x_tag"] == "tolling"]
    quarters = sorted(c["ts_utc"].unique())
    changes = []
    for ts in quarters:
        for product in ("all", "energy", "capacity", "tolling"):
            g = c[(c["ts_utc"] == ts) & (c["entity"] == f"ferc_eqr:{product}")]
            v = {r.variable: int(float(r.value)) for r in g.itertuples()}
            changes.append({"quarter": f"{ts[:4]}_Q{(int(ts[5:7]) - 1) // 3 + 1}", "product": product, **v})
    ceiling = float(m["x_mw_ceiling"].iloc[0]) if len(m) else None
    return {
        "quarter": t["x_quarter"].iloc[0] if len(t) else None, "top": top, "rows": int(len(t)), "mw_ceiling": ceiling,
        "mw": {"rows_stated": int((t["mw"] != "").sum()), "rows_over": int((t["x_mw_ranked"] == "no").sum()), "by_product": stated},
        "prices": {"filed_number": int((t["x_rate_kind"] == "number").sum()), "none": int((t["x_rate_kind"] == "none").sum()),
                   "words_only": int(len(words)), "read": int(len(read)), "read_usd_per_mwh": int((t["x_price_source"] == "words").sum()),
                   "read_by_unit": {k: int(v) for k, v in read["x_price_words_unit"].value_counts().items()},
                   "unread": {k: int(v) for k, v in words[words["x_price_words"] == ""]["x_price_unread"].value_counts().items()}},
        "buyers": {"rows_merged": int((t["x_buyer_merged"] == "yes").sum())},
        "tags": {"tolling_rows": int(len(tolling)), "tolling_contracts": int(tolling["x_contract"].nunique()), "storage_rows": int((t["x_tag"] == "storage").sum()),
                 "storage_words_elsewhere": {k: int(t["x_storage_words_in"].str.split(";").map(lambda s: k in s).sum())
                                             for k in ("rate_description", "agreement_id", "tariff_reference", "seller_name")},
                 "storage_words_rows": int((t["x_storage_words_in"] != "").sum())},
        "by_mw": by_mw, "changes": changes,
    }


EQR_TOP = 25


def eqr_largest(top=EQR_TOP, out_dir=None):
    """Session 99: the largest buyers and sellers of energy, capacity and tolling for /contracts?view=largest, from
    ferc_eqr_party_totals (warehouse/derived/eqr_buyers.py: the whole quarter's file, contracts in force, buyers by their
    name after the rules, sellers by FERC's company identifier): the first `top` of each role and product, how many
    parties each list holds, and the counts of the name rules. None when the tables are not on this machine. Internal,
    like the table they come from: it goes only into the stored summary, which answers only with the internal token."""
    d = out_dir or OUT
    paths = {n: os.path.join(d, n + ".csv") for n in ("ferc_eqr_party_totals", "ferc_eqr_buyer_names", "ferc_eqr_buyer_doubtful")}
    if not all(os.path.exists(p) for p in paths.values()):
        return None

    def table(path):
        with open(path, encoding="utf-8") as f:
            n = 0
            for line in f:
                if not line.startswith("#"):
                    break
                n += 1
        return pd.read_csv(path, skiprows=n, dtype=str, keep_default_na=False, na_values=[])
    t, names, pairs = table(paths["ferc_eqr_party_totals"]), table(paths["ferc_eqr_buyer_names"]), table(paths["ferc_eqr_buyer_doubtful"])
    lists = {}
    for role in ("buyer", "seller"):
        lists[role] = {}
        for product in ("energy", "capacity", "tolling"):
            g = t[(t["x_role"] == role) & (t["x_product"] == product)].copy()
            g["rank"] = g["x_rank"].astype(int)
            g = g.sort_values("rank")
            lists[role][product] = {
                "parties": int(len(g)), "contracts": int(g["x_contracts"].astype(int).sum()), "rows": int(g["x_rows"].astype(int).sum()),
                "top": [{"rank": int(r.rank), "name": r.name, "contracts": int(r.x_contracts), "rows": int(r.x_rows), "counterparties": int(r.x_counterparties),
                         "mw_filed": float(r.x_mw_filed), "rows_with_mw": int(r.x_rows_with_mw)} for r in g.head(top).itertuples()],
            }
    return {"quarter": t["x_quarter"].iloc[0] if len(t) else None, "top": top,
            "names": {"filed": int(len(names)), "after_rules": int(names["x_key"].nunique()), "merged_groups": int(names[names["x_merged"] == "yes"]["x_key"].nunique()),
                      "merged_names": int((names["x_merged"] == "yes").sum()), "doubtful_pairs": int(len(pairs))},
            "lists": lists}


def execution_quarter(dates):
    """The quarter of each execution date (YYYY-MM-DD or a UTC time) as YYYY_Qn, the form of x_quarter; "" when the
    date cannot be read."""
    d = dates.str[:10]
    month = pd.to_numeric(d.str[5:7], errors="coerce")
    q = ((month - 1) // 3 + 1).astype("Int64").astype(str)
    return (d.str[:4] + "_Q" + q).where(month.notna(), "")


OWN_QUARTERS_NOT_READ = {}  # {table: why} of this run: own_quarters fell back to the newest file alone


def eqr_key(df):
    """A contract row's contract and product: the filer's company identifier, its contract identifier and the product name
    trimmed and in capitals."""
    return df["x_company_id"] + "|" + df["x_contract_unique_id"] + "|" + df["x_product_name"].str.strip().str.upper()


def own_quarters(df, history_path, cut=None, chunksize=20000, name=EQR):
    """Decided by chain 795 on 29 November 2026 (docs/reviews/rulings-decided-2026-11-29.md; the contracts audit's finding
    1): a quarter of execution whose own file the history table holds is read from that file (its rows filed for the
    quarter they were signed in, the strips that have since ended included), plus the rows of the newest file signed in
    that quarter and first filed later: those whose contract and product the quarter's own file does not hold as signed in
    it. The quarters with no file of their own, the newest quarter and the rows dated after it are the newest file's, as
    they were. The history is read in chunks (347 MB). A history that is not on this machine fails nothing: the rows stay
    the newest file's, and a line says so (held_reason keeps the live rows when they came from a load that had it)."""
    why = None
    if not os.path.exists(history_path):
        why = f"{os.path.basename(history_path)} is not on this machine"
    else:
        with open(history_path, encoding="utf-8") as f:
            skip = sum(1 for line in f if line.startswith("#"))
        newest = set(q for q in df["x_quarter"].unique() if q)
        held, parts, keys = set(), [], {}
        for chunk in pd.read_csv(history_path, skiprows=skip, dtype=str, keep_default_na=False, na_values=[], chunksize=chunksize):
            held.update(q for q in chunk["x_quarter"].unique() if q and q not in newest)
            own = chunk[(execution_quarter(chunk["event_date"]) == chunk["x_quarter"]) & ~chunk["x_quarter"].isin(newest)]
            for q, part in own.groupby("x_quarter"):
                keys.setdefault(q, set()).update(eqr_key(part))
            if cut is not None:
                own = own[own["event_date"].str[:10] >= cut]
            if len(own):
                parts.append(own)
        if not held:
            why = f"{os.path.basename(history_path)} holds no quarter before the newest"
    if why:
        OWN_QUARTERS_NOT_READ[name] = why
        print(f"  {name}: NOTE {why}: every quarter is read from the newest quarter's file alone, as before")
        return df
    q = execution_quarter(df["event_date"])
    k = eqr_key(df)
    replaced = pd.Series([a in held and b in keys.get(a, ()) for a, b in zip(q, k)], index=df.index, dtype=bool)
    late = int((q.isin(held) & ~replaced).sum())
    out = pd.concat([df[~replaced]] + parts, ignore_index=True)[list(df.columns)].fillna("")
    if out["event_id"].duplicated().any():
        raise RuntimeError(f"own_quarter_from: {int(out['event_id'].duplicated().sum())} duplicate event ids; the table is not loaded")
    print(f"  {name}: {', '.join(x.replace('_', ' ') for x in sorted(held))} read from their own files ({sum(len(p) for p in parts):,} rows) "
          f"with {late:,} rows of the newest file signed then and first filed later; {int(replaced.sum()):,} rows of the newest file not read twice")
    return out


def filtered(name, days, now):
    df = read_table(name)
    shape = shape_of(df)
    # session 16: live_set.yaml "select" keeps some extra columns and leaves out some rows of
    # a table, so a large table fits the size limit; Redivis and the CSV keep everything
    sel = (LIVE.get("select") or {}).get(name)
    if sel:
        for col, values in (sel.get("exclude") or {}).items():
            df = df[~df[col].isin(values)]
        for col, values in (sel.get("include") or {}).items():  # session 18: keep only these
            df = df[df[col].isin(values)]
        if sel.get("since"):  # session 18: series rows from this time on (ISO 8601 UTC)
            df = df[df["ts_utc"] >= sel["since"]]
        if sel.get("days"):  # session 18: series rows of the last N days only (a table's own window)
            df = df[df["ts_utc"] >= (now - pd.Timedelta(days=int(sel["days"]))).strftime(TS_FMT)]
        cut = None
        if sel.get("event_days"):  # session 83: events rows dated in the last N days (event_date, YYYY-MM-DD or a UTC time)
            cut = (now - pd.Timedelta(days=int(sel["event_days"]))).strftime("%Y-%m-%d")
            df = df[df["event_date"].str[:10] >= cut]
        if sel.get("own_quarter_from"):  # chain 795: a quarter of execution read from the file filed for it
            df = own_quarters(df, os.path.join(OUT, sel["own_quarter_from"] + ".csv"), cut, name=name)
        if sel.get("columns") is not None:
            std = SHAPES[shape][0]
            df = df[[c for c in df.columns if c in std or c in sel["columns"]]]
    if days is not None:
        if shape != "series":
            raise RuntimeError(f"{name}: a day window applies to series tables only")
        cut = (now - pd.Timedelta(days=days)).strftime(TS_FMT)
        df = df[df["ts_utc"] >= cut]  # ISO 8601 UTC strings sort as times
    return df, shape


def records(name, df, shape, license_, loaded_at):
    cols, _ = SHAPES[shape]
    extra_cols = [c for c in df.columns if c not in cols]
    out = []
    rows = df.to_dict("records")
    for row, is_held in zip(rows, held_mask(name, rows)):
        r = {"table_name": name, "license": HELD_ROW_LICENSE if is_held else license_, "loaded_at": loaded_at}
        for c in cols:
            v = row.get(c, "")
            if v == "":
                r[c] = None
            elif c in NUMERIC:
                x = float(v)
                r[c] = None if math.isnan(x) else x
            else:
                r[c] = v
        if shape != "series":
            r["extra"] = {c: row[c] for c in extra_cols if row[c] != ""}
        else:  # session 29: the partition column, where the table has one
            for c in SERIES_PARTITION:
                if c in row:
                    r[c] = row[c] or ("" if c == "event" else None)  # event is a key column: '' when unset
        out.append(r)
    return out


def _ts(v):
    try:
        t = pd.Timestamp(v)
        t = t.tz_localize("UTC") if t.tzinfo is None else t.tz_convert("UTC")
        return t.strftime(TS_FMT)
    except (ValueError, TypeError):
        return str(v)


def canon(r, shape, stamps=True):
    """A row (a record written by this loader, or one read back from Supabase) in one
    comparable form: key tuple, value tuple. stamps=False (session 455): the body leaves out
    STAMPS, so two copies that differ only in when they were retrieved compare equal."""
    cols, key = SHAPES[shape]
    vals = {}
    for c in cols:
        v = r.get(c)
        if not stamps and c in STAMPS:
            vals[c] = None
        elif v is None or v == "":
            vals[c] = None
        elif c in NUMERIC:
            vals[c] = float(v)
        elif c in TIMESTAMP:
            vals[c] = _ts(v)
        elif c == "status_date":
            vals[c] = str(v)[:10]
        else:
            vals[c] = str(v)
    vals["event"] = r.get("event") or ""  # session 36C: a key column of series, '' for tables without events
    k = (r["table_name"],) + tuple(vals[c] for c in key[1:])
    body = tuple(vals[c] for c in cols) + (r["license"],)
    if shape == "series":  # session 29: only when set, so a table without a partition compares as before
        body += tuple((c, r[c]) for c in SERIES_PARTITION if r.get(c) and c != "event")
    if shape != "series":
        body += (json.dumps(r.get("extra") or {}, sort_keys=True),)
    return k, body


def db_reader():
    """Session 166: a direct Postgres connection (SUPABASE_DB_URL, the one the vacuum uses) for the three reads that
    touch a whole table: what Supabase holds for one table, its newest retrieved_at, and its count. Through the API
    every statement runs under the authenticator role's 8-second statement_timeout, and the paged read of a large
    table (ercot_as_prices, 336,692 rows: 337 pages, each an ORDER BY with a growing OFFSET) or the unindexed sort for
    the newest retrieved_at crossed it on the runner: the load failed on 5, 6, 7 and 8 October 2026 with the API's
    "canceling statement due to statement timeout" and "JSON could not be generated". Returns None without the URL or
    when the connection fails (the API path then runs as before, and says so)."""
    url = db_url()
    if url is None:
        print("no SUPABASE_DB_URL: the whole-table reads go through the API (8-second statement timeout)")
        return None
    try:
        import psycopg
        from psycopg.rows import dict_row
        conn = psycopg.connect(url, autocommit=True, connect_timeout=30, row_factory=dict_row)
        conn.execute("set statement_timeout = '600s'")
        return conn
    except Exception as exc:
        print(f"the direct connection could not be opened ({type(exc).__name__}: {str(exc)[:150]}); "
              "the whole-table reads go through the API")
        return None


def existing_rows(client, shape, name, conn=None):
    """Every row Supabase holds for one ERW table: one SELECT through the direct connection (session 166), else paged
    in key order through the API."""
    cols, key = SHAPES[shape]
    fields = ",".join(["table_name"] + cols + ["license"] + (["extra"] if shape != "series" else SERIES_PARTITION))
    if conn is not None:
        return list(conn.execute(f"select {fields} from {shape} where table_name = %s", (name,)))
    rows, start = [], 0
    while True:
        q = client.table(shape).select(fields).eq("table_name", name)
        for c in key[1:]:
            q = q.order(c)
        batch = q.range(start, start + BATCH - 1).execute().data
        rows += batch
        if len(batch) < BATCH:
            return rows
        start += BATCH


def live_count(client, shape, name, conn=None):
    """How many rows Supabase holds for one ERW table (session 166: through the direct connection where it is open)."""
    if conn is not None:
        return conn.execute(f"select count(*) as n from {shape} where table_name = %s", (name,)).fetchone()["n"]
    return client.table(shape).select("table_name", count="exact", head=True).eq("table_name", name).execute().count or 0


def older_than_live(client, name, df, shape, conn=None):
    """Session 60: a reason to refuse loading this table, or None. On 2026-10-02 a data machine whose working copies were
    days older than the daily run's loaded them over Supabase's newer rows (30 tables, repaired the same hour from the
    Redivis draft). A table is refused when its newest retrieved_at is older than the newest Supabase holds for it, or,
    where it has no retrieved_at (a ledger, a list of reads), when it has fewer rows than Supabase holds."""
    try:
        if "retrieved_at" in df.columns and shape != "events":
            mine = str(df["retrieved_at"].dropna().astype(str).max() or "")
            if conn is not None:  # session 166: max() over the table's rows, under the connection's own timeout
                theirs = conn.execute(f"select max(retrieved_at) as t from {shape} where table_name = %s", (name,)).fetchone()["t"]
                theirs = str(theirs) if theirs else ""
            else:
                got = client.table(shape).select("retrieved_at").eq("table_name", name).order("retrieved_at", desc=True).limit(1).execute().data
                theirs = str(got[0]["retrieved_at"]) if got and got[0].get("retrieved_at") else ""
            mine_t, theirs_t = pd.to_datetime(mine, utc=True, errors="coerce"), pd.to_datetime(theirs, utc=True, errors="coerce")
            if pd.notna(mine_t) and pd.notna(theirs_t) and mine_t < theirs_t:
                return f"its newest retrieved_at here is {mine}, Supabase holds rows retrieved {theirs}"
        else:
            n = live_count(client, shape, name, conn)
            if len(df) < n:
                return f"it has {len(df):,} rows here and {n:,} in Supabase (no retrieved_at to compare)"
    except Exception as exc:  # the guard must not stop a load on its own failure: say so and go on
        print(f"WARNING {name}: the older-than-live check could not run ({type(exc).__name__}: {str(exc)[:150]})")
    return None


def union_table(name):
    """Session 206: a table loaded as a union by its key (live_set.yaml, union_by_key): rows added and rewritten, none
    removed, and the older-than-live guard not applied. The cost ledger, which every machine appends to."""
    return any(re.search(p, name) for p in LIVE.get("union_by_key") or [])


REFUSED_OLDER = "refused, older than the live copy"


def held_reason(name, exc, tier):
    """Session 10000 (chain 701, part C1): why a table's failure is a hold, or None when it is a failure. From 21 November
    2026 every daily load "failed" on datacenter_projects, energy_deals and news_index: the guard of older_than_live
    refused them because Supabase holds rows (loaded 13 November) that no copy in the repository holds, and the three are
    model-extracted, rebuilt only with a model call, which the owner's rule 4 of 16 November 2026 closes while the key is
    at its limit. The guard is right and stands; such a table is held, its live rows kept, and the step says so in place
    of a failure. Any other refusal, and any refusal of a table the ERW builds without a model, stays a failure."""
    if tier == "model_extracted" and str(exc).startswith(REFUSED_OLDER):
        return (f"{name}: older here than the live copy and model-extracted (rebuilt only with a model call); "
                "the guard stands and the live rows are kept")
    if name in OWN_QUARTERS_NOT_READ and str(exc).startswith(REFUSED_OLDER):  # chain 795: the history is elsewhere
        return (f"{name}: {OWN_QUARTERS_NOT_READ[name]}, and the live copy holds more rows than the newest file alone gives; "
                "the live rows are kept (load it on the machine that holds the history)")
    return None


def sources_held(want, n, stale, prune):
    """Session 10000: the sources count differs only by names Supabase holds that sources.csv no longer has, which only a
    person deletes (load.py --prune, session 18). A hold with the names, not a failure. None when it is anything else."""
    if prune or not stale or n != want + len(stale):
        return None
    return f"sources: {len(stale)} in Supabase and not in sources.csv ({', '.join(stale[:3])}); only a person prunes them (load.py --prune, or --prune-source NAME)"


def sources_to_prune(stale, asked, registry):
    """Session 30026: the sources --prune-source may delete: asked for by name, in Supabase (stale) and gone from
    sources.csv. A name sources.csv still has stops the load before anything is written."""
    kept = sorted(set(asked) & set(registry))
    if kept:
        raise SystemExit(f"--prune-source: sources.csv still has {kept}; nothing loaded")
    return [s for s in stale if s in set(asked)]


def gate(probe=None, url=None):
    """Session 477: None when the database gate is open, else why it is closed. Without SUPABASE_DB_URL the probe
    cannot run and the load goes on as before (the API path), saying so."""
    url = url or db_url()
    if url is None:
        print("the database gate was not asked: SUPABASE_DB_URL is not set")
        return None
    if probe is None:
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import db_probe
        probe = db_probe.probe
    code, s, what = probe(url)
    print(f"the database gate: {'open' if code == 0 else 'CLOSED'}, {s:.2f} s, {what}")
    return None if code == 0 else f"{s:.2f} s, {what}"


def pause_after(written, sleep=None):
    """Session 477: after a table that wrote PAUSE_ROWS rows or more, PAUSE_S seconds before the next. Returns the pause."""
    if written < PAUSE_ROWS:
        return 0
    (sleep or __import__("time").sleep)(PAUSE_S)
    print(f"         {written:,} rows written: a pause of {PAUSE_S} s before the next table")
    return PAUSE_S


def value_diff(client, name, df, shape, license_, loaded_at, conn=None):
    """Session 455: the rows to write (new keys, or values that moved) and the keys Supabase holds that the file does
    not, each row compared without its STAMPS. Returns (records to write, keys gone)."""
    want = {}
    for r in records(name, df, shape, license_, loaded_at):
        k, body = canon(r, shape, stamps=False)
        want[k] = (body, r)
    have = {}
    for r in existing_rows(client, shape, name, conn):
        k, body = canon(r, shape, stamps=False)
        have[k] = body
    write = [r for k, (body, r) in want.items() if have.get(k) != body]
    gone = [k for k in have if k not in want]
    return write, gone


def sync_table(client, name, df, shape, license_, loaded_at, days, now, conn=None, union=False):
    """Make Supabase hold exactly the selected rows of one table, writing only the
    difference. Returns (written, deleted). union (session 206): add and rewrite, remove nothing."""
    cols, key = SHAPES[shape]
    write, gone = value_diff(client, name, df, shape, license_, loaded_at, conn)
    if union:
        gone = []
    for i in range(0, len(write), BATCH):
        client.table(shape).upsert(write[i:i + BATCH], on_conflict=",".join(key)).execute()
    deleted = 0
    if days is not None:  # the rolling window: one delete for everything older than the cut
        cut = (now - pd.Timedelta(days=days)).strftime(TS_FMT)
        old = [k for k in gone if k[3] < cut]
        if old:
            client.table(shape).delete().eq("table_name", name).lt("ts_utc", cut).execute()
            deleted += len(old)
        gone = [k for k in gone if k[3] >= cut]
    if shape == "series":  # anything else, grouped by entity and variable
        groups = {}
        for k in gone:
            groups.setdefault((k[1], k[2], k[4]), []).append(k[3])
        for (ent, var, ev), tss in groups.items():
            for i in range(0, len(tss), 100):
                client.table(shape).delete().eq("table_name", name).eq("entity", ent) \
                    .eq("variable", var).eq("event", ev).in_("ts_utc", tss[i:i + 100]).execute()
    else:
        ids = [k[1] for k in gone]
        for i in range(0, len(ids), 100):
            client.table(shape).delete().eq("table_name", name).in_(key[1], ids[i:i + 100]).execute()
    deleted += len(gone)
    return len(write), deleted


def rows_sha256(df, license_):
    """SHA-256 of a table's selected rows: its license, then the rows as CSV."""
    h = hashlib.sha256()
    h.update(f"license={license_}\n".encode("utf-8"))
    h.update(df.to_csv(index=False, lineterminator="\n").encode("utf-8"))
    return h.hexdigest()


def digest_of(name, df, license_):
    """What a load's hash stands for: the rows with their license, and which of them are held (the owner's yes of 30 November 2026, item 2):
    a hold that begins or ends is a change, so the table is compared again. A table with no held row keeps its old hash."""
    digest, mask = rows_sha256(df, license_), held_mask(name, df.to_dict("records")) if held_rule(name) else []
    if not any(mask):
        return digest
    return hashlib.sha256((digest + "|held=" + "".join("1" if x else "0" for x in mask)).encode("utf-8")).hexdigest()


def relicense(client, shape, name, license_, conn=None):
    """Give the live rows of a table the license held_mask says, writing no other column: for a table the loader refuses
    to write because the copy here is older (held_reason), whose live rows must not stay public. Returns the rows changed."""
    if held_rule(name) is None:
        return 0
    rows = existing_rows(client, shape, name, conn)
    flat = [dict(r.get("extra") or {}, **r) if shape != "series" else r for r in rows]
    moves = {}
    for r, is_held in zip(rows, held_mask(name, flat)):
        want = HELD_ROW_LICENSE if is_held else license_
        if r["license"] != want:
            moves.setdefault(want, []).append(r)
    n = 0
    for want, part in moves.items():
        if shape == "series":
            groups = {}
            for r in part:
                groups.setdefault((r["entity"], r["variable"]), []).append(r)
            for (ent, var), g in groups.items():
                ts = sorted({_ts(r["ts_utc"]) for r in g})
                for i in range(0, len(ts), 100):
                    client.table(shape).update({"license": want}).eq("table_name", name).eq("entity", ent).eq("variable", var) \
                        .in_("ts_utc", ts[i:i + 100]).execute()
        else:
            key = SHAPES[shape][1][1]
            ids = [r[key] for r in part]
            for i in range(0, len(ids), 100):
                client.table(shape).update({"license": want}).eq("table_name", name).in_(key, ids[i:i + 100]).execute()
        n += len(part)
    return n


def db_size_mb(client):
    return int(client.rpc("erw_db_size").execute().data) / 1024 / 1024


def db_url():
    """SUPABASE_DB_URL from the environment or .env, or None (session 29: the vacuum is then skipped)."""
    v = os.environ.get("SUPABASE_DB_URL")
    if not v:
        from dotenv import dotenv_values
        v = dotenv_values(os.path.join(ROOT, ".env")).get("SUPABASE_DB_URL")
    return (v or "").strip() or None


def vacuum(url=None, full=False, changed=None, connect=None):
    """Session 45: VACUUM (ANALYZE) the shape tables after every load (no exclusive lock; the
    space of replaced rows is reused by later loads), or VACUUM (FULL, ANALYZE) when full is
    True (--vacuum-full, a person's command). Needs SUPABASE_DB_URL. Session 455: with changed
    (rows written or deleted by shape table), a shape table the load changed by VACUUM_SHARE of
    its rows or less is analysed only: a VACUUM of series (2.1 GB on 21 October 2026) after a
    load of 474 rows read the whole table from disk."""
    if full:
        return vacuum_full(url)
    if connect is None:
        import psycopg
        connect = psycopg.connect
    with connect(url or env("SUPABASE_DB_URL"), autocommit=True, connect_timeout=30) as conn:
        for t in ("series", "entities", "events", "headers", "catalogue", "sources"):
            if changed is not None and t in SHAPES:
                rows = conn.execute(f"select greatest(reltuples, 0)::bigint from pg_class where oid = 'public.{t}'::regclass").fetchone()[0]
                n = changed.get(t, 0)
                if n <= VACUUM_SHARE * rows:
                    conn.execute(f"ANALYZE public.{t}")
                    print(f"ANALYZE {t}: {n:,} rows changed, not over {VACUUM_SHARE:.0%} of its {rows:,}; no vacuum")
                    continue
            before = conn.execute(f"select pg_total_relation_size('public.{t}')").fetchone()[0]
            conn.execute(f"VACUUM (ANALYZE) public.{t}")
            after = conn.execute(f"select pg_total_relation_size('public.{t}')").fetchone()[0]
            print(f"VACUUM {t}: {before / 1048576:.1f} MB -> {after / 1048576:.1f} MB")


def vacuum_full(url=None):
    """Session 18: return the space of dead row versions to the operating system. Postgres
    reuses a dead row's space after a plain (auto)vacuum, but pg_database_size, which the
    max_mb check reads, shrinks only after VACUUM FULL. GitHub run 4 measured 300.6 MB, of
    which the series table held 62,631 dead rows. Needs SUPABASE_DB_URL. Session 29: run
    after every load (each table is locked for seconds while it is rewritten)."""
    import psycopg
    with psycopg.connect(url or env("SUPABASE_DB_URL"), autocommit=True, connect_timeout=30) as conn:
        for t in ("series", "entities", "events", "headers", "catalogue", "sources"):
            before = conn.execute(f"select pg_total_relation_size('public.{t}')").fetchone()[0]
            conn.execute(f"VACUUM (FULL, ANALYZE) public.{t}")
            after = conn.execute(f"select pg_total_relation_size('public.{t}')").fetchone()[0]
            print(f"VACUUM FULL {t}: {before / 1048576:.1f} MB -> {after / 1048576:.1f} MB")


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW Supabase live-set loader")
    ap.add_argument("--dry-run", action="store_true", help="select and count only, no network")
    ap.add_argument("--only", action="append", metavar="REGEX",
                    help="load only the live-set tables matching this pattern (repeatable; session 16)")
    ap.add_argument("--prune", action="store_true",
                    help="session 18: also delete sources gone from sources.csv and the rows of tables "
                         "no live-set rule matches; for a person to run, never the schedule")
    ap.add_argument("--prune-source", action="append", default=[], metavar="NAME",
                    help="session 30026: delete this one source from Supabase, by its exact name (repeatable), and only when "
                         "sources.csv no longer has it; nothing else is pruned. Works with --only, so a machine whose other "
                         "tables differ from coverage.csv can do it. For a person to run, never the schedule")
    ap.add_argument("--vacuum-full", action="store_true",
                    help="session 18: after loading, VACUUM FULL the shape tables through SUPABASE_DB_URL "
                         "(a direct Postgres connection; locks each table for seconds) and measure again. "
                         "Session 45: a person's command only; the daily load runs a plain VACUUM (ANALYZE)")
    ap.add_argument("--no-vacuum", action="store_true",
                    help="session 29: skip the vacuum that ends every load")
    ap.add_argument("--allow-older", action="append", default=[], metavar="TABLE",
                    help="session 60: load this table although it is older than what Supabase holds (a person's "
                         "decision, such as a deliberate rollback)")
    args = ap.parse_args(argv)
    if not args.dry_run:  # session 59: loading Supabase is a data write, under the data lock (warehouse/lock.py)
        sys.path.insert(0, os.path.join(ROOT, "warehouse"))
        import lock
        lock.require(what="the Supabase load")
    now = pd.Timestamp.now(tz="UTC")
    loaded_at = now.strftime(TS_FMT)
    if args.prune_source:
        sources_to_prune([], args.prune_source, pd.read_csv(os.path.join(ROOT, LIVE["sources"]), dtype=str, keep_default_na=False)["source"])
    cov = pd.read_csv(os.path.join(ROOT, LIVE["catalogue"]), dtype=str, keep_default_na=False)
    lic = dict(zip(cov["table"], cov["license"]))
    plan = select_live()
    cov, plan, held = hold(cov, plan)
    if held:
        print(f"held out of the live catalogue (live_set.yaml, catalogue_hold): {', '.join(held)}")
    if args.only:
        plan = [p for p in plan if any(re.search(o, p[0]) for o in args.only)]
        if not plan:
            raise SystemExit(f"--only {args.only}: no live-set table matches; nothing loaded")
    stale = coverage_stale(cov, [p[0] for p in plan])
    if stale:  # session 65: never load on a coverage older than the tables it describes
        raise SystemExit("FAILED: coverage.csv is older than the tables it describes; nothing loaded. Run "
                         "python warehouse/metadata/build_coverage.py (and read its exit code) first.\n"
                         + "\n".join(f"  {t}: {why}" for t, why in stale))
    print(f"live set: {len(plan)} tables ({sum(r == 'full' for _, r, _ in plan)} whole, "
          f"{sum(r == 'recent' for _, r, _ in plan)} last {LIVE['recent']['days']} days)")

    selected = {}
    for name, rule, days in plan:
        df, shape = filtered(name, days, now)
        selected[name] = (df, shape)
        rule_held = held_rule(name)
        kept_back = sum(held_mask(name, df.to_dict("records"))) if rule_held else 0
        print(f"  {name}: {shape}, {rule}, {len(df):,} rows, license {lic.get(name)}"
              + (f"; {kept_back:,} held for a license, not served to the public key" if rule_held else ""))
    total = sum(len(df) for df, _ in selected.values())
    print(f"rows selected: {total:,}")
    if args.dry_run:
        return 0
    closed = gate()
    if closed:  # session 477: the database gate (scripts/db_probe.py), before the first write
        print(f"the database gate is closed ({closed}): nothing loaded; a skip (exit {GATE_SKIP})")
        return GATE_SKIP

    from supabase import create_client
    u = urllib.parse.urlparse(env("SUPABASE_URL"))
    client = create_client(f"{u.scheme}://{u.netloc}", env("SUPABASE_SERVICE_KEY"))
    # Session 33: the probe reads one row of one column (no count(*) over series' half a million rows, which timed out
    # with HTTP 500 twice in session 30), with three tries 5, 15 and 45 seconds apart before failing
    import time
    for t in ("series", "entities", "events", "catalogue", "sources", "headers"):
        for attempt in range(1, 4):
            try:
                client.table(t).select("source" if t == "sources" else "table_name").limit(1).execute()
                break
            except Exception as exc:
                if attempt == 3:
                    raise SystemExit(f"FAILED: Supabase table {t} is not reachable after 3 tries "
                                     f"({type(exc).__name__}: {str(exc)[:200]}). Apply the migrations first: "
                                     "warehouse/supabase/apply.py")
                wait = 5 * 3 ** (attempt - 1)
                print(f"Supabase table {t}: try {attempt} failed ({type(exc).__name__}); retrying in {wait} s")
                time.sleep(wait)
    size_before = db_size_mb(client)
    print(f"pg_database_size before the load: {size_before:.1f} MB")

    try:  # the hashes of the last successful load of each table (migration 004)
        prev = {r["table_name"]: r.get("rows_sha256")
                for r in client.table("catalogue").select("table_name,rows_sha256").execute().data}
    except Exception as exc:
        prev = {}
        print(f"no stored row hashes ({type(exc).__name__}: {str(exc)[:150]}); every table is compared row by row")
    hashes = {}
    failed = []
    held = []  # session 10000: refusals the guard is right to make (held_reason), and the sources only a person prunes
    tiers = dict(zip(cov["table"], cov["tier"])) if "tier" in cov.columns else {}
    recon = []
    changed = {}  # session 455: rows written or deleted, by shape table, for the vacuum's choice
    conn = db_reader()  # session 166: the whole-table reads, outside the API's 8-second statement timeout
    for name, (df, shape) in selected.items():
        days = dict((n, d) for n, _, d in plan)[name]
        try:
            if name not in lic:
                raise RuntimeError("not in coverage.csv")
            digest = digest_of(name, df, lic[name])
            unchanged = prev.get(name) == digest
            union = union_table(name)  # session 206: the ledger is added to, never replaced, so no copy is "older"
            stale = None if unchanged or union or name in args.allow_older else older_than_live(client, name, df, shape, conn)
            equal = False
            if stale:  # session 455: older by its stamps is a rollback only when the values differ
                w, g = value_diff(client, name, df, shape, lic[name], loaded_at, conn)
                if w or g:
                    raise RuntimeError(f"refused, older than the live copy: {stale}; {len(w):,} rows differ in value, "
                                       f"{len(g):,} only in Supabase. Sync this machine from the cloud first "
                                       f"(python scripts/sync.py --refresh), or pass --allow-older {name} to roll it back on purpose")
                equal = True
                print(f"         {name}: older by its retrieved_at than the live copy ({stale}), equal in value: "
                      "nothing written, the live rows keep their stamps")
            if unchanged or equal:
                written = deleted = 0
            else:
                written, deleted = sync_table(client, name, df, shape, lic[name], loaded_at, days, now, conn, union=union)
            changed[shape] = changed.get(shape, 0) + written + deleted
            pause_after(written + deleted)
            n = live_count(client, shape, name, conn)
            ok = n >= len(df) if union else n == len(df)  # a union holds every row of the file, and may hold more
            if union:
                print(f"         {name}: loaded as a union by key (live_set.yaml, union_by_key): {written:,} rows added or "
                      f"rewritten, none removed; the file holds {len(df):,}, Supabase {n:,}")
            if ok and name == EQR:  # session 90: the page's summary, from the rows just reconciled (migration 021)
                stored = client.rpc("eqr_summary_store", {"p_summary": eqr_summary(df)}).execute().data
                print(f"         {name}: the summary of {stored['rows']:,} rows stored for /contracts ({stored['computed_at']})")
            if ok:
                hashes[name] = digest
            recon.append((name, shape, len(df), n, "match" if ok else "MISMATCH", written, deleted, unchanged))
            print(f"{'match   ' if ok else 'MISMATCH'} {name}: CSV (filtered) {len(df):,}, Supabase {n:,}; "
                  + ("unchanged (same SHA-256), skipped" if unchanged else f"written {written:,}, deleted {deleted:,}"))
            if not ok:
                failed.append(name)
        except Exception as exc:
            why_held = held_reason(name, exc, tiers.get(name))
            if why_held:  # session 10000: the guard is right and stands; a hold, not a failure
                try:  # the owner's yes of 30 November 2026, item 2: the live rows are kept, and the held ones of them are not served
                    moved = relicense(client, shape, name, lic[name], conn)
                    print(f"         {name}: {moved:,} live rows given the license the hold says, nothing else of them written")
                except Exception as again:
                    failed.append(name)
                    recon.append((name, shape, len(df), None, f"FAILED {type(again).__name__}", None, None, False))
                    print(f"FAILED {name}: its held rows' license could not be set: {type(again).__name__}: {str(again)[:300]}")
                    continue
                held.append(why_held)
                recon.append((name, shape, len(df), None, "HELD", None, None, False))
                print(f"HELD   {name}: {str(exc)[:300]}")
                continue
            failed.append(name)
            recon.append((name, shape, len(df), None, f"FAILED {type(exc).__name__}", None, None, False))
            print(f"FAILED {name}: {type(exc).__name__}: {str(exc)[:300]}")
            if conn is not None and (conn.closed or conn.broken):  # session 166: a dropped connection fails one table, not the rest
                print("the direct connection dropped; opening it again")
                conn = db_reader()
    if conn is not None:
        conn.close()

    # provenance headers of every live-set table
    hdr = []
    for name in selected:
        path = os.path.join(OUT, name + ".csv")
        with open(path, encoding="utf-8") as f:
            lines = [ln.rstrip("\r\n")[1:].strip() for ln in f if ln.startswith("#")]
        hdr += [{"table_name": name, "line_no": i, "line": ln, "license": lic[name]}
                for i, ln in enumerate(lines, 1)]
    # session 14: replace the headers of this run's tables only. A machine that holds some
    # tables (the CI runner restores only the rolling windows) must not erase the others'.
    names = list(selected)
    for i in range(0, len(names), 50):
        client.table("headers").delete().in_("table_name", names[i:i + 50]).execute()
    for i in range(0, len(hdr), BATCH):
        client.table("headers").insert(hdr[i:i + BATCH]).execute()

    # catalogue (coverage.csv) and sources, loaded whole
    live_names = set(selected)
    # session 14: a table in coverage.csv whose CSV is not on this machine (carried over by
    # build_coverage.py on the CI runner) keeps its live-set fields as Supabase has them
    on_disk = {os.path.splitext(f)[0] for f in os.listdir(OUT) if f.endswith(".csv")}
    cat, cat_absent = [], []
    for r in cov.to_dict("records"):
        row = {("table_name" if k == "table" else k): (None if v == "" else v) for k, v in r.items()}
        for k in CAT_NUMERIC:
            row[k] = None if row.get(k) is None else int(row[k])
        if args.only and r["table"] not in selected:
            continue  # session 16: --only leaves the other catalogue rows as they are
        if r["table"] not in on_disk:
            cat_absent.append(row)  # coverage fields only; in_live_set, columns, rows_sha256 kept
            continue
        # session 102: a table under review_hold is loaded, and its catalogue row says "review", which the site's
        # catalogue reader leaves out of every count a visitor sees (site/lib/data.ts)
        row["in_live_set"] = live_flag(r["table"], live_names)
        # the table's own columns, in CSV order (migration 003), so a reader returns exactly them
        row["columns"] = json.dumps(list(selected[r["table"]][0].columns)) if r["table"] in live_names else None
        row["rows_sha256"] = hashes.get(r["table"])  # null after a failed load, so the next run retries
        cat.append(row)
    client.table("catalogue").upsert(cat, on_conflict="table_name").execute()
    if cat_absent:
        client.table("catalogue").upsert(cat_absent, on_conflict="table_name").execute()
        print(f"catalogue: {len(cat_absent)} tables not on this machine kept their live-set fields")
    cat = cat + cat_absent
    if not args.only:
        client.table("catalogue").delete().not_.in_("table_name", list(cov["table"])).execute()
    reg = pd.read_csv(os.path.join(ROOT, LIVE["sources"]), dtype=str, keep_default_na=False)
    srcs = [{k: (None if v == "" else v) for k, v in r.items()} for r in reg.to_dict("records")]
    for i in range(0, len(srcs), BATCH):
        client.table("sources").upsert(srcs[i:i + BATCH], on_conflict="source").execute()
    # session 18: GitHub run 4 failed on "sources: CSV 100, Supabase 101": a source that left
    # sources.csv stayed in Supabase, since sources are only ever upserted. It is named on every
    # run; only --prune (run by a person, never by the schedule) deletes it.
    stale = [r["source"] for r in client.table("sources").select("source").execute().data
             if r["source"] not in set(reg["source"])]
    named = sources_to_prune(stale, args.prune_source, reg["source"])
    if named:
        client.table("sources").delete().in_("source", named).execute()
        stale = [s for s in stale if s not in named]
        print(f"sources: deleted {len(named)} asked for by name, no longer in {LIVE['sources']}: {named}")
    if stale and not args.prune:
        print(f"sources: {len(stale)} in Supabase but not in {LIVE['sources']}: {stale[:5]} "
              "(run load.py --prune to delete them)")
    if stale and args.prune and not args.only:
        for i in range(0, len(stale), 50):
            client.table("sources").delete().in_("source", stale[i:i + 50]).execute()
        print(f"sources: deleted {len(stale)} no longer in {LIVE['sources']}: {stale[:5]}")

    # session 29: the tables consolidated into others (warehouse/metadata/table_migrations.csv) leave Supabase in the
    # same run that loads their consolidated tables: their rows and headers are deleted (their catalogue rows went with
    # coverage.csv above). Only when every consolidated table in the live set loaded, so a page never goes empty.
    if not args.only and os.path.exists(MIGRATIONS):
        mig = pd.read_csv(MIGRATIONS, dtype=str, keep_default_na=False)
        loaded = [n for n in mig["new_table"].unique() if n in selected]
        if any(n in failed for n in loaded):
            print(f"migrated tables kept: a consolidated table failed to load ({[n for n in loaded if n in failed]})")
        else:
            olds = sorted(mig.loc[mig["new_table"].isin(loaded), "old_table"])
            for shape in SHAPES:
                for i in range(0, len(olds), 50):
                    part = olds[i:i + 50]
                    n = client.table(shape).select("table_name", count="exact", head=True)                         .in_("table_name", part).execute().count
                    if n:
                        delete_table_rows(client, shape, part)
                        print(f"consolidated (session 29): deleted {n:,} {shape} rows of the old tables {part}")
            for i in range(0, len(olds), 50):
                client.table("headers").delete().in_("table_name", olds[i:i + 50]).execute()

    # session 18, --prune only: rows of a table in coverage.csv that no live-set rule matches
    # any more are deleted (after a person narrows live_set.yaml). A table still in the live
    # set is never touched here.
    if args.prune and not args.only:
        gone = [t for t in cov["table"] if not live_rule(t)]
        for shape in SHAPES:
            for i in range(0, len(gone), 50):
                part = gone[i:i + 50]
                n = client.table(shape).select("table_name", count="exact", head=True) \
                    .in_("table_name", part).execute().count
                if n:
                    delete_table_rows(client, shape, part)
                    print(f"left the live set: deleted {n:,} {shape} rows of {part}")
        for i in range(0, len(gone), 50):
            client.table("headers").delete().in_("table_name", gone[i:i + 50]).execute()
    for t, want in ((("sources", len(srcs)),) if args.only else (("catalogue", len(cat)), ("sources", len(srcs)))):
        n = client.table(t).select("*", count="exact", head=True).execute().count
        ok = n == want
        why_held = None if ok or t != "sources" else sources_held(want, n, stale, args.prune)
        recon.append((t, "meta", want, n, "match" if ok else ("HELD" if why_held else "MISMATCH"), want, None, False))
        print(f"{'match   ' if ok else ('HELD    ' if why_held else 'MISMATCH')} {t}: CSV {want:,}, Supabase {n:,}")
        if why_held:
            held.append(why_held)
        elif not ok:
            failed.append(t)

    # session 29 (human ruling): vacuum after every load, and print the size before and after;
    # session 45: plain VACUUM (ANALYZE) by default, FULL only with --vacuum-full
    vacuum_kind = "VACUUM (FULL, ANALYZE)" if args.vacuum_full else "VACUUM (ANALYZE)"
    vac = "skipped (--no-vacuum)"
    if not args.no_vacuum:
        url = db_url()
        if url is None:
            vac = "skipped: SUPABASE_DB_URL is not set"
            print("WARNING: vacuum skipped, SUPABASE_DB_URL is not set (.env or the repository secret)")
        else:
            try:
                vacuum(url, full=args.vacuum_full, changed=changed)
                vac = vacuum_kind
            except Exception as exc:
                vac = f"FAILED {type(exc).__name__}"
                failed.append("vacuum")
                print(f"FAILED vacuum: {type(exc).__name__}: {str(exc)[:300]}")
    size = client.rpc("erw_db_size").execute().data
    mb = int(size) / 1024 / 1024
    # session 58: on 2026-09-30 the daily load wrote every table and then failed the size check at 448.5 MB: the plain
    # vacuum marks replaced rows for reuse but never shrinks the database, and the weekly VACUUM FULL came the next day
    # (356.6 MB after it). Over the limit after the plain vacuum, the load now runs VACUUM (FULL, ANALYZE) once and
    # measures again; the tables are locked for a few minutes, which a failed run cost more than.
    if mb > LIVE["max_mb"] and not args.no_vacuum and not args.vacuum_full and db_url() is not None and not vac.startswith("FAILED"):
        print(f"{mb:.1f} MB after VACUUM (ANALYZE), over the {LIVE['max_mb']} MB limit: VACUUM (FULL, ANALYZE) once (session 58)")
        try:
            vacuum(db_url(), full=True)
            vac = "VACUUM (ANALYZE), then VACUUM (FULL, ANALYZE) over the limit"
        except Exception as exc:
            vac = f"VACUUM (ANALYZE); the escalation to FULL FAILED {type(exc).__name__}"
            failed.append("vacuum")
            print(f"FAILED vacuum full: {type(exc).__name__}: {str(exc)[:300]}")
        size = client.rpc("erw_db_size").execute().data
        mb = int(size) / 1024 / 1024
    print(f"pg_database_size: {size_before:.1f} MB before the load, {mb:.1f} MB after the load and vacuum "
          f"({vac}); {int(size):,} bytes; limit {LIVE['max_mb']} MB")
    os.makedirs(os.path.join(ROOT, "runs"), exist_ok=True)
    pd.DataFrame(recon, columns=["table", "shape", "csv_rows", "supabase_rows", "result", "written",
                                 "deleted", "unchanged"]).to_csv(
        os.path.join(ROOT, "runs", "supabase_reconcile.csv"), index=False)
    with open(os.path.join(ROOT, "runs", "supabase_size.json"), "w", encoding="utf-8") as f:
        json.dump({"bytes": int(size), "mb": round(mb, 1), "mb_before": round(size_before, 1),
                   "vacuum": vac, "at": loaded_at}, f)
    if mb > LIVE["max_mb"]:
        print(f"FAILED: database is {mb:.1f} MB, over the {LIVE['max_mb']} MB limit", file=sys.stderr)
        return 1
    # session 36C: a warning well before the limit, so windows are trimmed by a person, not by a failed run
    warn_mb = LIVE.get("warn_mb")
    if warn_mb and mb > warn_mb:
        print(f"WARNING: database is {mb:.1f} MB, over the {warn_mb} MB warning line (limit {LIVE['max_mb']} MB); "
              "trim a live window in warehouse/supabase/live_set.yaml", file=sys.stderr)
    for h in held:
        print(f"held: {h}")
    if failed:
        print(f"FAILED tables: {failed}", file=sys.stderr)
        return 1
    if held:  # session 10000: every table not held loaded; the step is a skip whose reason says held (health.py run)
        names = [h.split(":", 1)[0] for h in held]
        print(f"supabase_load SKIPPED: held: {', '.join(names)} (the guard stands; see the held lines above)")
        sys.stdout.flush()
        return GATE_SKIP
    return 0


if __name__ == "__main__":
    sys.exit(main())
