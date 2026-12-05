#!/usr/bin/env python3
"""Tools the ERW question-answering model may call (session 12, platform tool 20).

Energy Research Warehouse (ERW). Four tools over the erw package, and nothing else:

    list_tables     tables in the warehouse, filtered by sector, license or ISO
    describe_table  one table's columns, entities, variables, units, date range,
                    source reports and license
    query           one aggregation over one table, optionally filtered and grouped
    compare         two queries side by side
    grid_notes      session 35: a grid page's written layer (docs/grids/<grid>.md), text with its sources

Session 35: set_scope(slug) limits every tool to one grid (docs/grids/grids.json): list_tables shows only the tables
that carry it, and each table is read for its rows only (its ba, its market prefix, its ISO or its queue).

There is no free-form SQL and no code execution. A query picks an aggregation from
a fixed list (latest, mean, median, min, max, percentile, count, sum) and a grouping
from a fixed list (year, month, day, hour, entity, or one of the table's own text
columns such as state or technology_group). Every result carries the table name,
the data version, the table's source report and license, and the erw citation, so
the model can cite every number it states.

The backend is the erw package's: local files by default, or Supabase or Redivis
when ERW_BACKEND is set (erw.set_backend()). The Supabase live set holds the last
35 days of power prices, demand, generation and hourly emissions (session 36C), not the full history. Since
session 245 the hourly carbon intensity (carbon_intensity_hourly) is held for 430 days there, hour by hour.

    python warehouse/chat/tools.py query '{"table": "eia_fuel_spot_prices", "entity": "eia:henry_hub", "aggregation": "latest"}'
"""

import json
import math
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "package", "src"))
import erw  # noqa: E402

sys.path.insert(0, HERE)
import license_hold as hold  # noqa: E402  (session 1191: the site's license hold, with ASK_HOLD=on)
import window  # noqa: E402  (session 5267: whether a bounded window of a series is whole)
import repeats  # noqa: E402  (session 13522: a publisher's hours that copy the day before)

AGGREGATIONS = ["latest", "mean", "median", "min", "max", "percentile", "count", "sum"]
TIME_GROUPS = ["year", "month", "day", "hour"]
MAX_GROUPS = 60        # rows returned by one query; more are counted and cut
MAX_LIST = 80          # entities or variables listed by describe_table
DIGITS = 6             # decimals kept in returned values

SECTORS = ["power", "gas", "oil", "products", "lng", "coal", "uranium", "carbon", "capacity", "metals",
           "equities", "news", "deals", "datacenters"]

# Session 1122: the board's measures, and the derived table each is in
BOARD_MEASURES = {m: "price_board_latest" for m in ("da_latest_day_mean", "rt_latest_day_mean", "da_day_change", "rt_day_change", "da_day_change_pct", "rt_day_change_pct", "da_minus_rt")}
BOARD_MEASURES.update({"spark_spread_7": "price_board_spreads", "implied_heat_rate": "price_board_spreads"})

QUERY_PROPS = {
    "table": {"type": "string", "description": "ERW table name, exactly as list_tables gives it."},
    "entity": {"type": "string", "description": "Series: an entity (\"ercot:HB_NORTH\", \"eia:henry_hub\") or a node as the ISO writes it (\"HB_NORTH\", \"N.Y.C.\"). Entities tables: an entity_id or name. Exact string."},
    "variable": {"type": "string", "description": "Series only: the variable (\"spp_dam\", \"lmp_rtm_15m_mean\", \"spot_price\", \"demand_mw\", \"peak_iqr\"). Exact string."},
    "start": {"type": "string", "description": "Keep rows whose time is at or after this, ISO 8601 (\"2026-09-01\", \"2026-09-01T05:00:00Z\"); a date or a time without Z or an offset is read in tz (default UTC), so start 2026-09-25 with tz America/Chicago is 05:00Z; but in a table of daily or longer rows (freq P1D, P1W, P1M, P1Y), each row is labelled with its local date at 00:00Z, so a date bound is that date whatever tz says. Series: ts_utc (interval start); events: event_date; entities: status_date."},
    "end": {"type": "string", "description": "Keep rows whose time is before this (exclusive), same rules as start."},
    "where": {"type": "object", "description": "Exact-match filters on the table's own columns, {column: value} or {column: [values]}, for example {\"state\": \"TX\", \"technology_group\": \"natural_gas\", \"status\": \"operating\"}. Use describe_table to see columns and values.", "additionalProperties": {"anyOf": [{"type": "string"}, {"type": "array", "items": {"type": "string"}}]}},
    "aggregation": {"type": "string", "enum": AGGREGATIONS, "description": "latest: the newest row (per group). count: number of rows. The others apply to value_column."},
    "percentile": {"type": "number", "description": "Required when aggregation is percentile: 0 to 100 (numpy linear interpolation)."},
    "value_column": {"type": "string", "description": "Numeric column to aggregate. Default: value (series), capacity_mw (entities). For EIA-860M, nameplate_mw is the nameplate capacity."},
    "group_by": {"type": "string", "description": "One of year, month, day, hour (of the row time, in tz), entity, or one of the table's own text columns (for example state, technology_group, status, sector). Omit for one overall result."},
    # session 3297 (the trader set's tr15, "how many 15-minute intervals above 100 USD/MWh"): a value threshold, the same
    # argument in site/lib/chat/tools.ts. Rows are kept when their value column is above and/or below the figures, before
    # the aggregation, so count with a threshold is the number of intervals (rows) past it
    "threshold": {"type": "object", "description": "Keep only rows whose value column (value_column, or the default) is strictly above and/or strictly below a figure, before the aggregation: {\"above\": 100} for rows over 100, {\"below\": 0} for negative rows, both for a band. With aggregation count it is the number of intervals (rows) past the figure, for example the 15-minute intervals above 100 USD/MWh; the result's threshold field gives the rows in the window before the threshold beside the rows kept. Rows with no value are never kept.", "properties": {"above": {"type": "number"}, "below": {"type": "number"}}, "additionalProperties": False},
    "tz": {"type": "string", "description": "IANA time zone, default UTC: for year/month/day/hour grouping, and for reading a start or end given without Z or an offset (a local operating day is start and end dates with its tz). ISO operating days are local: ERCOT and SPP America/Chicago, CAISO America/Los_Angeles, NYISO and ISO-NE America/New_York, MISO EST (use Etc/GMT+5)."},
}

TOOLS = [
    {
        "name": "list_tables",
        "description": "List the tables in the Energy Research Warehouse with their sector, license, ISO, interval, first and last time, row count and source report. Call this first to find the table that answers a question. Filters are optional.",
        "input_schema": {
            "type": "object",
            "properties": {
                "sector": {"type": "string", "enum": SECTORS, "description": "Keep tables in this sector."},
                "license": {"type": "string", "enum": ["public", "internal"], "description": "public tables may be shown to anyone; internal ones are licensed for internal use only."},
                "iso": {"type": "string", "description": "Keep tables of this ISO: ERCOT, CAISO, NYISO, MISO, SPP, ISO-NE, PJM, US48."},
            },
            "additionalProperties": False,
        },
    },
    {
        "name": "describe_table",
        "description": "Describe one table: its shape (series, entities or events), columns, entities or nodes, variables, units, frequency, first and last time, row count, source reports, license and notes. For entities tables, the values of its text columns (for example state, technology_group, status) and their counts.",
        "input_schema": {
            "type": "object",
            "properties": {"table": {"type": "string", "description": "ERW table name."}},
            "required": ["table"],
            "additionalProperties": False,
        },
    },
    {
        "name": "query",
        "description": "Compute one aggregation over one table, optionally filtered by entity, variable, time range and column values, and optionally grouped. Returns a small result table (at most 60 rows), the number of rows it was computed from, and the table's citation. Series times are interval starts in UTC. min and max also return when (and for which entity) the extreme occurred. With both start and end, a series result also says under window whether the window is whole: the steps held, the steps the window has at the table's step, and the runs of steps missing.",
        "input_schema": {
            "type": "object",
            "properties": QUERY_PROPS,
            "required": ["table", "aggregation"],
            "additionalProperties": False,
        },
    },
    {
        # session 35: the grid pages' written layer (docs/grids/<slug>.md), text with its sources, not data
        "name": "grid_notes",
        "description": "Read the written layer of one grid page: who runs the grid, how its market sets prices, what makes it different, a short dated history and a glossary, with the ISO and EIA pages each section cites. Text, not data (tier written): cite it as its table name, docs/grids/<grid>.md. grid is one of ercot, caiso, pjm, nyiso, isone, miso, spp.",
        "input_schema": {
            "type": "object",
            "properties": {"grid": {"type": "string", "enum": ["ercot", "caiso", "pjm", "nyiso", "isone", "miso", "spp"]}},
            "required": ["grid"],
            "additionalProperties": False,
        },
    },
    {
        "name": "compare",
        "description": "Run two queries (each with the same fields as query) and return both results side by side, with the difference (b minus a) and the ratio (b over a) when both results are single values.",
        "input_schema": {
            "type": "object",
            "properties": {
                "a": {"type": "object", "properties": QUERY_PROPS, "required": ["table", "aggregation"], "additionalProperties": False},
                "b": {"type": "object", "properties": QUERY_PROPS, "required": ["table", "aggregation"], "additionalProperties": False},
            },
            "required": ["a", "b"],
            "additionalProperties": False,
        },
    },
    {
        "name": "board_rank",
        "description": "The price board's questions (session 1122): rank every hub of the board's own derived tables by one measure on its newest day, highest first, lowest first or by the size of the move. For 'which hub is highest', 'what moved most today', 'where is the spark spread widest'. Each hub's value carries its own date. Built on query (latest by entity), so it agrees with the board.",
        "input_schema": {
            "type": "object",
            "properties": {
                "measure": {"type": "string", "enum": list(BOARD_MEASURES), "description": "da_ or rt_latest_day_mean: the day's mean price; da_ or rt_day_change and _day_change_pct: the move on the day before; da_minus_rt: day-ahead less real time; spark_spread_7 and implied_heat_rate: the spreads against Henry Hub."},
                "order": {"type": "string", "enum": ["highest", "lowest", "largest_move"], "description": "highest (default) or lowest by value; largest_move by the size of the value whatever its sign (for a change)."},
            },
            "required": ["measure"],
            "additionalProperties": False,
        },
    },
]


class ToolError(Exception):
    """A request the tools cannot answer; the message goes back to the model."""


_frames = {}
_cites = {}
_backend_ready = False

# Session 35: a scoped chat (ask.py --grid, the site's /ask?grid=): the tables and rows carrying one grid
# (docs/grids/grids.json), plus its written layer. None: the whole warehouse.
GRIDS = {g["slug"]: g for g in json.load(open(os.path.join(ROOT, "docs", "grids", "grids.json"), encoding="utf-8"))["grids"]}
# Session 314 (the owner's ruling of 19 October 2026 on session 302's open item): a grid's tables are the rule's, not
# grids.json's hand-kept list: docs/grids/grid_tables.json (warehouse/chat/grid_tables.py, run by the data machine after
# its live-set load) names each grid's tables and, in "by", the rule that admitted each (name, ba, entity, market, queue,
# iso), which is how scope_rows keeps its rows. Each grid's entry carries them; grids.json's list is documentation.
GRID_TABLES_PATH = os.path.join(ROOT, "docs", "grids", "grid_tables.json")
GRID_TABLES = json.load(open(GRID_TABLES_PATH, encoding="utf-8"))["grids"] if os.path.exists(GRID_TABLES_PATH) else {}
for _slug, _ruled in GRID_TABLES.items():
    if _slug in GRIDS:
        GRIDS[_slug] = {**GRIDS[_slug], "tables": list(_ruled["tables"]), "by": dict(_ruled["by"])}
SCOPE = None


def set_scope(slug):
    """Limit every tool to one grid's tables and rows (None lifts it). The frames read so far are dropped."""
    global SCOPE
    SCOPE = GRIDS[slug] if slug else None
    _frames.clear()


def scope_rows(name, df):
    """The rows of a table that carry the scoped grid: its ba, its market prefix, its ISO or its queue."""
    g = SCOPE
    if g is None or df is None:
        return df
    # session 92: a scope may name a table's rows outright, {table: {column: value or [values]}} (Ask ERCOT's
    # tables that carry a grid in a column of their own: region, x_grid, the delivery balancing authority)
    f = (g.get("filters") or {}).get(name)
    if f is not None:
        for col, val in f.items():
            df = df[df[col].isin(val if isinstance(val, list) else [val])]
        return df
    # session 314: the rule that admitted the table (docs/grids/grid_tables.json) says how its rows are kept, as the
    # site's scopeFilter: a table of the grid's own by name whole; by ba, entity (session 302's prefix rule), market,
    # queue or iso filtered as the rule says
    by = (g.get("by") or {}).get(name)
    if by == "name":
        return df
    if by == "ba" and "ba" in df.columns:
        return df[df["ba"] == g["ba"]]
    if by == "entity" and "entity" in df.columns:
        return df[df["entity"].fillna("").str.startswith(g["slug"] + ":")]
    if by == "isoentity" and "entity" in df.columns:   # session 1142: storage_buildout_monthly's iso:<slug>
        return df[df["entity"] == "iso:" + g["slug"]]
    if by == "market" and "market" in df.columns and g.get("market_prefix"):
        return df[df["market"].fillna("").str.startswith(g["market_prefix"])]  # as the site: market like <prefix>*
    if by == "queue" and "source_table" in df.columns:
        return df[df["source_table"] == (g.get("queue_table") or "")]
    if by == "iso" and "iso" in df.columns:
        return df[df["iso"] == g["iso"]]
    # a table the file does not name (a profile's own, warehouse/chat/ercot.py, with no filter of its own): by its columns
    if "ba" in df.columns:
        return df[df["ba"] == g["ba"]]
    if name == "storage_capacity":
        return df[df["iso"] == g["iso"]]
    if name == "energy_projects":
        return df[df["source_table"] == (g.get("queue_table") or "")]
    if "market" in df.columns and g.get("market_prefix"):
        return df[df["market"].fillna("").str.startswith(g["market_prefix"])]  # as the site: market like <prefix>*
    return df


def grid_notes(grid):
    if grid not in GRIDS:
        raise ToolError(f"no grid {grid!r}; grids: {', '.join(GRIDS)}")
    if SCOPE is not None and grid != SCOPE["slug"]:
        raise ToolError(f"this chat speaks for {SCOPE['iso']} only; its notes are grid_notes {SCOPE['slug']!r}")
    path = f"docs/grids/{grid}.md"
    text = open(os.path.join(ROOT, path), encoding="utf-8").read()
    return {"table": path, "grid": grid, "tier": "written", "license": "public",
            "source_report": f"{path}: text written for the ERW's grid page; each section names its ISO and EIA sources",
            "data_version": "the repository's copy", "text": text}


def _ready():
    global _backend_ready
    if not _backend_ready:
        # session 2224 (chain 152): the chat reads the live set's review tables as the site's tools do (lib/chat/tools.ts
        # admits in_live_set yes and review); set at first use, never at import, and only where nothing set it
        os.environ.setdefault("ERW_LIVE_REVIEW", "on")
        erw.set_backend()  # ERW_BACKEND=local|redivis|supabase
        _backend_ready = True


def _coverage():
    _ready()
    if "_coverage" not in _frames:
        _frames["_coverage"] = erw.coverage()
    return _frames["_coverage"]


def _table(name):
    """A table's frame, kept for the session. Session 1191: with ASK_HOLD=on, read as the site reads it (lib/chat/tools.ts
    tableInfo, lib/supabase.ts): a table held whole is refused by name, a table held by grid comes without the held
    grids' rows, a table held by row with its public rows only."""
    # session 3307 (chain 200): a table held whole is refused by name before any row is read, so a held table that is
    # not on the machine (company_directory in a clean checkout) is refused with the hold's words, not a read error
    # session 5260 (chain 238, the platform set's pj08): a held grid's own table (isone_interconnection_queue) is held in
    # every row, so it is refused by name too; a table of things among them was read whole until this session. MISO's own
    # table is refused in the pause's words, which say more than its license (session 1126), for a description too
    if hold.on() and hold.miso_own(name) and not hold.held_whole(name):
        raise ToolError(hold.MISO_PAUSED)
    if hold.on() and (hold.held_whole(name) or hold.own_grid(name)):
        raise ToolError(f"table {name} is {hold.LICENSE_NEEDED}: {hold.title(name)}. State no figure of it: answer with "
                        f"not_in_warehouse true and say that it is \"{hold.LICENSE_NEEDED}\"")
    df = _table_read(name)
    if not hold.on():
        return df
    key = ("_held", name)
    if key not in _frames:
        kept = df
        if hold.license_needed(name) and hold.by_row(name):
            col = df[hold.ROW_LICENSE_COLUMN] if hold.ROW_LICENSE_COLUMN in df.columns else pd.Series("", index=df.index)
            kept = df[col.fillna("").astype(str).str.strip().str.lower() == "public"]
        elif hold.license_needed(name) and ("entity" in df.columns or "entity_id" in df.columns):
            # session 5260: a row of a table of things is its grid's by its entity_id ("isone_queue:1630"), as a series
            # row is by its entity; the filter read `entity` alone, so no row of a shared table of things was left out
            col = "entity" if "entity" in df.columns else "entity_id"
            ents = df[col].dropna().unique()
            out = [e for e in ents if hold.held_row(name, e)]
            if out:
                kept = df[~df[col].isin(out)]
        if "entity_id" in kept.columns:
            # session 5260, as heldrows.ts keepRows: MISO's own rows of a table of things (a queue position's id,
            # "miso_queue:J1234") are left out of what is read at all, so a description does not list them either
            own = kept["entity_id"].map(hold.miso_own).astype(bool)
            if own.any():
                kept = kept[~own]
        if kept is not df:
            attrs = df.attrs
            kept = kept.copy()
            kept.attrs = attrs
        _frames[key] = kept
    return _frames[key]


def live_only():
    """Session 5256 (chain 238): whether the tools read the live set and nothing else, as the site's do (ERW_BACKEND
    supabase or live). A table of the catalogue that such a backend cannot read is a table of the record, on Redivis."""
    return (erw.version().get("backend") or "") in ("supabase", "live")


def not_live_words(table):
    """Session 5256, the words of site/lib/chat/refused.ts notLiveWords: the refusal of a table the catalogue lists and
    the live set does not hold says where it is and how to answer, as a held table's refusal says both. (The platform
    set's oi07 was refused the table, said so rightly, and still answered as an answer with the table as its source.)
    Session 5258: and that another table may hold what is asked (the held-out nu08 found a generator's capacity in
    energy_projects after EIA's own table was refused): the words do not forbid the search rule 3 of the prompt asks for."""
    return (f"table {table} is not in this site's live set; its full history is on Redivis. No tool here can read it, and no figure of it may be stated. "
            "Another table you can read may hold what is asked (a derived table often carries a source table's figures): look before you refuse. "
            f"If none does, answer with not_in_warehouse true and say that {table} is on Redivis and not in the live set this chat reads")


# Session 6113 (chain 280), the words of site/lib/chat/refused.ts notListedWords and NOT_LISTED_NOTE: a table of the
# ERW's record that the live catalogue does not list (its license is not settled or internal, or it has landed and is
# not loaded yet). Asked about the week's new tables on 14 November 2026 the site's chat refused rightly and three of six
# answers took all 12 tool calls looking; one went on from a neighbour table. A call that names such a table is told
# what it is, in the words of a table not in the live set, so the loop counts it refused whole.
NOT_LISTED_NOTE = ("Tables of the ERW's record that this site cannot read are not in this list (their license is not settled or internal, or they are not loaded "
                   "here yet); the briefing's catalogue names every one. If the briefing names a table for what is asked and this list does not hold it, call "
                   "describe_table with that name before anything else: it says why the table cannot be read, and that is the answer. Never answer for such a "
                   "table from another table.")
_verdicts = None


def verdict_of(table):
    """The license record's word for a table of the record (site/data/table_verdicts.json): public, unsettled or
    internal; None for a name the record does not hold."""
    global _verdicts
    if _verdicts is None:
        try:
            with open(os.path.join(ROOT, "site", "data", "table_verdicts.json"), encoding="utf-8") as f:
                _verdicts = json.load(f)
        except OSError:
            _verdicts = {}
    v = _verdicts.get(table)
    return v[0] if isinstance(v, list) and v else None


def verdicts():
    """Every table of the record with its verdict (the file verdict_of reads)."""
    verdict_of("")
    return _verdicts


def catalogued_names():
    """Session 6166, as the site's cataloguedNames: the names the catalogue lists, whatever filter a list was given."""
    return sorted(set(_coverage()["table"]))


def not_listed_words(table, verdict):
    why = ("it is a table of the ERW's record that is not loaded here" if verdict == "public"
           else "it is a table of the ERW's record whose license is not settled (license needed), so the ERW does not publish it")
    return (f"table {table} is not in this site's live set: {why}. No tool here can read it, and no figure of it may be stated. "
            "Another table you can read may hold what is asked (a derived table often carries a source table's figures): look before you refuse, "
            f"and never answer for {table} from a table that holds something else. If none does, answer with not_in_warehouse true and say that "
            f"{table} is not in the live set this chat reads")


def _table_read(name):
    _ready()
    if name not in _frames:
        if name not in set(_coverage()["table"]):
            if live_only() and verdict_of(name):   # session 6113: a table of the record the live catalogue does not list
                raise ToolError(not_listed_words(name, verdict_of(name)))
            raise ToolError(f"no table named {name!r}; call list_tables for the table names")
        if SCOPE is not None and name not in SCOPE["tables"]:
            raise ToolError(f"{name} does not carry {SCOPE['iso']}; this chat reads only {SCOPE['iso']}'s tables (list_tables)")
        try:
            # session 35: a partitioned table is read for the scoped grid's ba only, never whole
            df = erw.fetch(name, ba=SCOPE["ba"]) if SCOPE is not None and name in _BA_TABLES else erw.fetch(name)
            df = scope_rows(name, df)
            if SCOPE is not None and name in (SCOPE.get("slim") or ()):
                # session 92: a table of millions of rows is kept without the columns no query reads (its source is in
                # the result's own provenance); the hub price history is 2.4 GB whole on a machine of 8
                attrs = df.attrs
                df = df.drop(columns=[c for c in ("geo", "source", "source_url", "retrieved_at", "vintage") if c in df.columns])
                df.attrs = attrs
            _frames[name] = df
        except erw.ERWDataNotFound as exc:
            if live_only():   # session 5256: the site's own words for a table of the record the live set lacks
                raise ToolError(not_live_words(name))
            raise ToolError(f"table {name!r} cannot be read from this backend: {exc}")
    return _frames[name]


# tables partitioned by ba (session 29 and later): a scoped chat fetches one partition
_BA_TABLES = {"eia930_all_demand", "eia930_all_generation", "eia930_all_emissions", "eia930_all_storage", "eia930_all_interchange",
              "carbon_intensity_hourly", "carbon_intensity_daily", "carbon_intensity_monthly", "storage_daily_cycle"}


def _shape(df):
    if list(df.columns[:2]) == ["entity_id", "entity_type"]:
        return "entities"
    if "event_id" in df.columns:
        return "events"
    return "series"


def _cov_row(name):
    c = _coverage().set_index("table")
    return c.loc[name] if name in c.index else None


def data_version(name):
    """What was read: the backend, its data version, and the table's last run."""
    v = erw.version()
    row = _cov_row(name)
    last = row["last_run"] if row is not None else None
    last_s = last.strftime("%Y-%m-%dT%H:%M:%SZ") if isinstance(last, pd.Timestamp) and not pd.isna(last) else None
    ident = v.get("data_commit") or v.get("version") or v.get("note")
    return (f"{v.get('backend')} backend"
            + (f", data commit {str(ident)[:12]}" if v.get("data_commit") else (f", {ident}" if ident else ""))
            + (f"; table last run {last_s}" if last_s else ""))


def provenance(name):
    """The fields every result carries."""
    row = _cov_row(name)
    if name not in _cites:
        try:
            _cites[name] = erw.cite(name)
        except Exception as exc:  # a citation failure must not hide the data, but it is reported
            _cites[name] = f"citation unavailable: {type(exc).__name__}: {exc}"
    return {"table": name,
            "data_version": data_version(name),
            "source_report": None if row is None else row["source_report"],
            "license": None if row is None else row["license"],
            # session 28: source, derived or model_extracted (docs/datastandard.md)
            "tier": None if row is None or "tier" not in row.index else (row["tier"] or None),
            "citation": _cites[name]}


def _num(x):
    if x is None:
        return None
    if isinstance(x, (np.integer, int)):
        return int(x)
    if isinstance(x, str):
        # session 3282: a text value (a blank, or a date of a text column such as price_board_spreads.x_gas_date asked as
        # the value column of `latest`) is no figure: None, as the site's loop gives null (Number("") is read as null,
        # Number of a date is NaN, written null). It raised ValueError here and ended the question with no answer
        # (the trader set's tr13 and tr14, 6 November 2026)
        try:
            x = float(x.strip()) if x.strip() else None
        except ValueError:
            return None
        if x is None:
            return None
    x = float(x)
    if math.isnan(x):
        return None
    return round(x, DIGITS)


def _ts(t):
    if t is None or pd.isna(t):
        return None
    t = pd.Timestamp(t)
    return t.strftime("%Y-%m-%dT%H:%M:%SZ") if t.tzinfo is not None else t.strftime("%Y-%m-%d")


# ---------------------------------------------------------------- list_tables

def list_tables(sector=None, license=None, iso=None):
    cov = _coverage()
    keep = pd.Series(True, index=cov.index)
    if sector:
        keep &= cov["sector"].map(lambda v: sector in str(v).split(";"))
    if license:
        keep &= cov["license"] == license
    if iso:
        # session 35: a consolidated table lists its ISOs joined by ";" (session 29); the exact match missed them
        keep &= cov["iso"].map(lambda v: iso.upper() in str(v).upper().split(";"))
    if SCOPE is not None:  # session 35: only the tables carrying the scoped grid
        keep &= cov["table"].isin(SCOPE["tables"])
    rows = []
    for r in cov[keep].itertuples():
        rows.append({"table": r.table, "sector": r.sector.replace(";", ", ") if r.sector else "",
                     "license": r.license, "iso": r.iso, "interval": r.interval,
                     "first": _ts(r.ts_min), "last": _ts(r.ts_max), "rows": int(r.n_rows),
                     "source_report": r.source_report, "derived": r.derived,
                     "tier": getattr(r, "tier", None)})
    v = erw.version()
    return {"n_tables": len(rows),
            # session 6132: said before the rows, where it is read (a backend that reads the live set alone)
            **({"not_listed": NOT_LISTED_NOTE} if live_only() else {}),
            "tables": rows,
            "backend": v.get("backend"),
            "note": ("Only public tables may be shown publicly; internal tables are licensed for "
                     "internal use only. first and last are interval starts, UTC.")}


# ------------------------------------------------------------- describe_table

# Session 6111 (chain 280): a column of prose is named, not listed. describe_table lists the values of every text column
# of a table of things or events that has 60 distinct values or fewer. The large-load research tables of 14 November 2026
# (utility_large_load_rules, state_large_load_laws) are small and hold whole clauses as printed (a law's requirements, a
# rule's exit fee): describing one returned 80 to 90 KB, most of it prose no question had asked for, read again by every
# later call of the answer. A column whose longest value is over LONG_TEXT characters is prose: describe_table gives
# its name, how many distinct values it has and the longest one's length, and the note says how one row's text is read.
# The same rule in the site's loop (site/lib/chat/tools.ts splitLongText).
LONG_TEXT = 200
LONG_TEXT_NOTE = ("columns of prose as the source printed it (a value is over 200 characters): their values are not listed here. "
                  "To read one row's text, call query with aggregation count, group_by set to the column, and where narrowed to that row "
                  "(by a short column listed above, such as a state, a status or an id); the text comes back as the group's key.")


def split_long_text(values, limit=LONG_TEXT):
    """({column: its values} for the columns whose values are short, {column: {"distinct": n, "longest_chars": m}} for the
    columns of prose). `values` maps a column to its values, as a dict of counts (here) or a list (the site's loop)."""
    short, long = {}, {}
    for col, vals in values.items():
        longest = max((len(str(v)) for v in vals), default=0)
        if longest > limit:
            long[col] = {"distinct": len(vals), "longest_chars": longest}
        else:
            short[col] = vals
    return short, long


def describe_table(table):
    df = _table(table)
    shape = _shape(df)
    meta = df.attrs.get("erw", {})
    out = {"shape": shape, "rows": len(df), "columns": list(df.columns)}
    try:
        src = erw.sources(table)
        out["source_reports"] = [{"source": r["source"], "publisher": r.get("publisher"), "report": r.get("report"),
                                  "report_url": r.get("report_url")} for r in src["reports"]][:20]
    except Exception as exc:
        out["source_reports"] = f"unavailable: {type(exc).__name__}"
    if shape == "series":
        ents = sorted(df["entity"].unique())
        out.update({
            "entities": ents[:MAX_LIST], "n_entities": len(ents),
            "nodes": sorted(x for x in df["node"].unique() if x)[:MAX_LIST] if "node" in df else [],
            "variables": sorted(df["variable"].unique())[:MAX_LIST],
            "units": sorted(df["unit"].unique()),
            "freq": sorted(df["freq"].unique()),
            "first": _ts(df["ts_utc"].min()), "last": _ts(df["ts_utc"].max()),
        })
        if len(ents) > MAX_LIST:
            out["entities_note"] = f"{len(ents)} entities; the first {MAX_LIST} are listed"
    else:
        tcol = "status_date" if shape == "entities" else "event_date"
        text_cols = {}
        for c in df.columns:
            if c in ("entity_id", "event_id", "name", "source_url", "headline", "retrieved_at", "lat", "lon"):
                continue
            s = df[c]
            if s.dtype == object:
                vc = s[s != ""].value_counts()
                if 1 <= len(vc) <= 60:
                    text_cols[c] = {str(k): int(v) for k, v in vc.items()}
        text_cols, long_cols = split_long_text(text_cols)
        if long_cols:
            out["long_text_columns"] = long_cols
            out["long_text_columns_note"] = LONG_TEXT_NOTE
        numeric = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
        out.update({"text_column_values": text_cols, "numeric_columns": numeric,
                    "first": _ts(df[tcol].min()) if tcol in df else None,
                    "last": _ts(df[tcol].max()) if tcol in df else None,
                    "time_column": tcol if tcol in df else None})
    out["notes"] = [str(n) for n in (meta.get("notes") or [])][:5]
    cb = codebook_of(table, out.get("variables") or [])
    if cb:
        out["codebook"] = cb
    out.update(provenance(table))
    return out


def codebook_of(table, variables_held):
    """Chain 630: the codebook's words for the table (warehouse/metadata/variables/<table>.yaml, through the package):
    what a row is, each own column's label and unit, and the labels of the variables listed above. The shared column
    names (ts_utc, value, entity and the others) are the data standard's and are left out. {} where none is written."""
    try:
        d = erw.describe(table)
    except Exception:  # noqa: BLE001 - no codebook entry, or the package without one: the description goes without
        return {}
    cols = {c["name"]: (c.get("label") or "") + (f" ({c['unit']})" if c.get("unit") and c["unit"] != "none" else "")
            for c in d.get("columns") or [] if not c.get("shared") and c.get("label")}
    held = set(variables_held)
    labels = {v["name"]: v["label"] for v in d.get("variables") or [] if v.get("label") and v["name"] in held}
    out = {}
    if d.get("row"):
        out["row"] = d["row"]
    if d.get("time"):
        out["time"] = d["time"]
    if cols:
        out["columns"] = cols
    if labels:
        out["variables"] = labels
    return out


# ---------------------------------------------------------------------- query

def _select(df, shape, entity, variable, start, end, where, tz="UTC", bounds=None):
    """`bounds`, when a dict is given, receives the window's bounds as the UTC instants the rows were kept by
    ("ge", "lt"; session 5267, for window.window_of)."""
    keep = pd.Series(True, index=df.index)
    if entity:
        if shape == "series":
            keep &= (df["entity"] == entity) | (df["node"] == entity if "node" in df else False)
        elif shape == "entities":
            keep &= (df["entity_id"] == entity) | (df["name"] == entity)
        else:
            keep &= df["source"] == entity
    if variable:
        if shape != "series":
            raise ToolError("variable applies to series tables only; use where for entities and events tables")
        keep &= df["variable"] == variable
    tcol = {"series": "ts_utc", "events": "event_date", "entities": "status_date"}[shape]
    if start or end:
        if tcol not in df:
            raise ToolError(f"this table has no time column ({tcol}) for start and end")
        t = df[tcol]
        if shape == "entities":
            t = t.dt.tz_localize("UTC")
        # session 20: a series row of a day or longer (freq P1D, P1W, P1M, P1Y) is labelled with its
        # local date at 00:00Z (Decision 11), so a date bound is that label, whatever tz says. Reading
        # it in tz shifted the window by the UTC offset and returned the next day's row (the
        # evaluation's trader-view questions s20q10 and s20q12)
        dated = shape == "series" and "freq" in df and df.loc[keep, "freq"].isin(["P1D", "P1W", "P1M", "P1Y"]).all()             and bool(keep.any())
        for bound, op in ((start, "ge"), (end, "lt")):
            if bound:
                try:
                    b = pd.Timestamp(bound)
                except ValueError:
                    raise ToolError(f"cannot read the time {bound!r}; use ISO 8601")
                # session 13: a bound without Z or an offset is read in tz (it was always read as
                # UTC, although tz was described as setting day boundaries: local-day questions
                # got the UTC day)
                try:
                    b = (b.tz_localize("UTC" if dated else tz, ambiguous=False, nonexistent="shift_forward")
                         if b.tzinfo is None else b).tz_convert("UTC")
                except Exception:
                    raise ToolError(f"unknown time zone {tz!r}; use an IANA name such as America/Chicago")
                if bounds is not None:
                    bounds[op] = b
                keep &= (t >= b) if op == "ge" else (t < b)
    for col, val in (where or {}).items():
        if col not in df.columns:
            raise ToolError(f"no column {col!r} in this table; columns: {', '.join(df.columns)}")
        vals = val if isinstance(val, list) else [val]
        keep &= df[col].astype(str).isin([str(v) for v in vals])
    return df[keep], tcol


def _group_keys(sel, shape, tcol, group_by, tz):
    if group_by is None:
        return None
    if group_by in TIME_GROUPS:
        if tcol not in sel:
            raise ToolError(f"no time column to group by {group_by}")
        t = sel[tcol]
        if shape == "entities":
            t = t.dt.tz_localize("UTC")
        try:
            t = t.dt.tz_convert(tz)
        except Exception:
            raise ToolError(f"unknown time zone {tz!r}; use an IANA name such as America/Chicago")
        fmt = {"year": "%Y", "month": "%Y-%m", "day": "%Y-%m-%d", "hour": "%Y-%m-%d %H:00"}[group_by]
        return t.dt.strftime(fmt)
    if group_by == "entity":
        return sel["entity"] if shape == "series" else sel["entity_id" if shape == "entities" else "source"]
    if group_by in sel.columns and sel[group_by].dtype == object:
        return sel[group_by]
    raise ToolError(f"group_by must be one of {TIME_GROUPS + ['entity']} or a text column of the table")


# Session 12410 (window 3's hostile read T2; Samuel's order "drop or dash projected rows everywhere"): a publisher's
# projection kept beside its observations in one table (eia411_capacity_margins_annual's x_projected, made in November
# 2016; eia_steo_forecasts' x_kind; the AEO's and eia_ieo_projections' x_history) is not an observation. A query says
# how many of the rows it matched are projections, a latest, lowest or highest row that is one says so, and a group of
# a time grouping made only of projections is marked, so the general chat's chart does not draw it (general_series.py).
PROJECTION_FLAGS = (("x_projected", "projected"), ("x_kind", "forecast"), ("x_history", "projection"))


def projected_mask(df):
    """True where a row is the publisher's projection, as a boolean Series; None when the table has no such column."""
    m = None
    for col, val in PROJECTION_FLAGS:
        if col in df.columns:
            x = df[col].astype(str).str.strip().str.lower() == val
            m = x if m is None else (m | x)
    return m


def _row_projected(r):
    """Whether one row (a pandas Series) is the publisher's projection."""
    if isinstance(r, pd.DataFrame):     # a label held twice in the index
        r = r.iloc[0]
    return any(col in r.index and str(r[col]).strip().lower() == val for col, val in PROJECTION_FLAGS)


def projection_note(sel, tcol=None):
    """{column, published, rows, of, first, last, note} when some of the rows matched are projections; else None."""
    m = projected_mask(sel)
    if m is None or not m.any():
        return None
    p = sel[m]
    col = next(c for c, v in PROJECTION_FLAGS if c in p.columns and (p[c].astype(str).str.strip().str.lower() == v).any())
    published = str(p[col].iloc[0]).strip()
    out = {"column": col, "published": published, "rows": int(m.sum()), "of": int(len(sel))}
    if tcol and tcol in p.columns and p[tcol].notna().any():
        out["first"], out["last"] = _ts(p[tcol].min()), _ts(p[tcol].max())
    out["note"] = (f"{out['rows']} of the {out['of']} rows matched are the publisher's projections ({col} {published}), not "
                   f"observed values: say so beside any figure that rests on them, or ask again with a where filter on {col} "
                   "for the observed rows alone")
    return out


def _aggregate(g, agg, vcol, tcol, pct, shape):
    """One group's result: a dict."""
    if agg == "count":
        return {"count": int(len(g))}
    if len(g) == 0:
        return {"value": None, "n": 0}
    v = g[vcol]
    if agg == "latest":
        if tcol not in g:
            raise ToolError("latest needs a time column")
        r = g.loc[g[tcol].idxmax()]
        out = {"value": _num(r[vcol]), "at": _ts(r[tcol])}
        if shape == "series":
            out.update({"entity": r["entity"], "variable": r["variable"], "unit": r["unit"]})
        if _row_projected(r):
            out["projected"] = True     # session 12410: the newest row is the publisher's projection, not an observation
        return out
    v = v.dropna()
    if len(v) == 0:
        return {"value": None, "n": 0}
    if agg in ("min", "max"):
        i = v.idxmin() if agg == "min" else v.idxmax()
        out = {"value": _num(v.loc[i]), "n": int(len(v))}
        if tcol in g:
            out["at"] = _ts(g.loc[i, tcol])
        if shape == "series":
            out["entity"] = g.loc[i, "entity"]
        elif shape == "entities":
            out["entity_id"] = g.loc[i, "entity_id"]
        if _row_projected(g.loc[i]):
            out["projected"] = True     # session 12410: the lowest or highest row is a projection
        return out
    if agg == "percentile":
        if pct is None or not 0 <= float(pct) <= 100:
            raise ToolError("percentile needs a percentile value from 0 to 100")
        return {"value": _num(np.percentile(v.to_numpy(dtype=float), float(pct))), "n": int(len(v))}
    fn = {"mean": np.mean, "median": np.median, "sum": np.sum}[agg]
    return {"value": _num(fn(v.to_numpy(dtype=float))), "n": int(len(v))}


def _where_values(where):
    for v in (where or {}).values():
        for x in (v if isinstance(v, list) else [v]):
            yield x


def held_answer(args, grid):
    """Session 1191, as site/lib/chat/tools.ts heldAnswer: a question of a held grid's rows is answered with the hold's
    words and the same query over the table's public grids (one read by entity); a grouped query gets the words only."""
    table = args["table"]
    name = hold.grid_name(grid)
    out = {"held": True, "grid": name, "grid_license": hold.LICENSE_NEEDED, "title": hold.title(table),
           "words": f"{name}'s rows of {table} are held for a license: {hold.LICENSE_NEEDED}",
           "note": (f"State no figure of {name}. Answer with not_in_warehouse false: say first that {name}'s rows are held for a license "
                    f"(\"{hold.LICENSE_NEEDED}\"), then give the same figure for each grid under public_grids, in the same sentence structure, with this table cited")}
    if not args.get("group_by"):
        pub = query(**{**args, "entity": None, "group_by": "entity"})
        rows = [r for r in pub.get("result") or [] if hold.grid_of_entity(r.get("entity")) and not hold.miso_own(r.get("entity"))
                and not hold.held_row(table, r.get("entity"))]
        out["public_grids"] = [{"grid": hold.grid_name(hold.grid_of_entity(r["entity"])), **r} for r in rows]
        out["public_query"] = {k: pub.get(k) for k in ("aggregation", "filters", "units", "variables", "rows_matched")}
        if not rows:
            out["public_grids_note"] = "no public grid holds a row for these filters"
    else:
        out["public_grids_note"] = f"a grouped query names no public grid's figure: ask again with entity set to a public grid's hub (group_by {args['group_by']})"
    out.update(provenance(table))
    return out

THRESHOLD_NONE = "rows match these filters, and none of them is past the threshold (threshold.rows_kept is 0)"


def _threshold(threshold):
    """Session 3297: the threshold argument read as (above, below), each a float or None. As tools.ts readThreshold."""
    if threshold is None:
        return None, None
    if not isinstance(threshold, dict) or not threshold or set(threshold) - {"above", "below"}:
        raise ToolError('threshold is an object with above, below or both, for example {"above": 100}')
    vals = []
    for k in ("above", "below"):
        v = threshold.get(k)
        if v is None:
            vals.append(None)
            continue
        if isinstance(v, bool) or not isinstance(v, (int, float)) or math.isnan(float(v)):
            raise ToolError(f"threshold {k} must be a number")
        vals.append(float(v))
    above, below = vals
    if above is None and below is None:
        raise ToolError('threshold is an object with above, below or both, for example {"above": 100}')
    if above is not None and below is not None and above >= below:
        raise ToolError("threshold above must be less than below (rows strictly between the two)")
    return above, below


def query(table, aggregation, entity=None, variable=None, start=None, end=None, where=None,
          percentile=None, value_column=None, group_by=None, tz="UTC", threshold=None):
    above, below = _threshold(threshold)
    if aggregation not in AGGREGATIONS:
        raise ToolError(f"aggregation must be one of {AGGREGATIONS}")
    held_on = hold.on()
    if held_on and (hold.miso_own(table) or hold.miso_own(entity) or any(hold.miso_own(x) for x in _where_values(where))):
        raise ToolError(hold.MISO_PAUSED)
    df = _table(table)
    if held_on:
        try:
            grid = hold.held_grid_of(table, entity, SCOPE)
        except ValueError as exc:
            raise ToolError(str(exc))
        if grid:
            return held_answer(dict(table=table, aggregation=aggregation, entity=entity, variable=variable, start=start, end=end, where=where,
                                    percentile=percentile, value_column=value_column, group_by=group_by, tz=tz, threshold=threshold), grid)
    shape = _shape(df)
    bounds = {}
    sel, tcol = _select(df, shape, entity, variable, start, end, where, tz or "UTC", bounds)
    idcol = "entity" if "entity" in sel.columns else "entity_id" if "entity_id" in sel.columns else None   # session 5260: a thing's id
    if held_on and idcol and len(sel):
        # session 1191, as the site's read: MISO's own rows are left out, and a read that held only MISO's rows is refused
        own = sel[idcol].map(hold.miso_own).astype(bool)
        if own.all():
            raise ToolError(hold.MISO_PAUSED)
        sel = sel[~own]
    if held_on and not len(sel) and shape != "series":
        # session 5260, as heldrows.ts: a read of a table of things that matched only a held grid's rows, or MISO's own,
        # is refused in the hold's words or the pause's, not answered "no rows match" (the rows are in the table as the
        # backend gave it; they were left out above)
        raw = _select(_table_read(table), shape, entity, variable, start, end, where, tz or "UTC")[0]
        if len(raw) and "entity_id" in raw.columns:
            if raw["entity_id"].map(hold.miso_own).astype(bool).all():
                raise ToolError(hold.MISO_PAUSED)
            if hold.license_needed(table) and hold.by_grid(table):
                raise ToolError(hold.held_rows_words(table))
    vcol = value_column or {"series": "value", "entities": "capacity_mw", "events": "mw"}[shape]
    if (aggregation not in ("count",) or threshold is not None) and vcol not in df.columns:
        raise ToolError(f"no column {vcol!r}; numeric columns: "
                        f"{[c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]}")
    if (aggregation not in ("count", "latest") or threshold is not None) and not pd.api.types.is_numeric_dtype(df[vcol]):
        # session 20: an events or entities column of numbers with blanks ("not stated"), such as
        # energy_deals.dollars, arrives as text; it is numeric when every non-blank value is a
        # number (the evaluation's s20q14 was refused with "not numeric")
        txt = df[vcol].astype(str).str.strip()
        num = pd.to_numeric(txt.where(txt != ""), errors="coerce")
        if num[txt != ""].isna().any():
            raise ToolError(f"column {vcol!r} is not numeric")
        df = df.assign(**{vcol: num})
        sel = sel.assign(**{vcol: num.loc[sel.index]})
    in_window = sel         # session 5267: the rows of the window, before a threshold keeps some of them
    thr = None
    if threshold is not None:
        v = pd.to_numeric(sel[vcol], errors="coerce")
        keep = v.notna()
        if above is not None:
            keep &= v > above
        if below is not None:
            keep &= v < below
        thr = {"column": vcol, "above": _num(above), "below": _num(below), "rows_in_window": int(len(sel)),
               "rows_kept": int(keep.sum()),
               "note": "rows_kept of rows_in_window have a value strictly past the threshold; the aggregation is over those rows"}
        thr = {k: x for k, x in thr.items() if x is not None}
        sel = sel[keep]
    out = {"aggregation": aggregation, "value_column": None if aggregation == "count" else vcol,
           "filters": {k: v for k, v in dict(entity=entity, variable=variable, start=start, end=end,
                                              where=where, percentile=percentile, threshold=threshold, tz=tz if (group_by in TIME_GROUPS or start or end) and tz != "UTC" else None).items() if v},
           "rows_matched": int(len(sel))}
    if thr is not None:
        out["threshold"] = thr
    # session 13509 (license_hold.held_grids_left_out, as the site's query since session 13502): a read of a table held by
    # grid, with no entity named, says which grids' rows were left out, so that an answer never says the table holds none
    left_out = None if (entity or not held_on) else hold.held_grids_left_out(table)
    if left_out:
        out["held_grids_left_out"] = left_out
    if shape == "series" and len(in_window) and "ts_utc" in in_window:
        # session 13522 (repeats.py, as the site's lib/chat/repeats.ts): a series read whose newest hours copy the day
        # before at every value read says so, so that an answer never states placeholders as measured
        rep = repeats.publisher_repeats(zip(in_window["ts_utc"], in_window["value"] if "value" in in_window else [None] * len(in_window),
                                            in_window["entity"] if "entity" in in_window else [None] * len(in_window),
                                            in_window["variable"] if "variable" in in_window else [None] * len(in_window)))
        if rep:
            out["publisher_repeats"] = rep
    if shape == "series" and start and end and "ge" in bounds and "lt" in bounds:
        # session 5267 (warehouse/chat/window.py, as the site's lib/chat/window.ts): a window bounded by a start and an end
        # says whether it is whole: the steps held, the steps the window has at the table's step, the runs missing. From
        # the rows already selected; the steps are the table's own (its freq values), as the site's are the catalogue's
        by = {f"{e}|{v_}": [int(t.value // 10 ** 9) for t in g["ts_utc"]] for (e, v_), g in in_window.groupby(["entity", "variable"])}
        if not by:
            by = {f"{entity or '*'}|{variable or '*'}": []}     # no row in the window: none of its steps is held for these filters
        steps = sorted({str(f) for f in df["freq"].dropna().unique() if str(f)}) if "freq" in df else []
        w = window.window_of(int(bounds["ge"].value // 10 ** 9), int(bounds["lt"].value // 10 ** 9), steps, by)
        if w:
            out["window"] = w
    if shape != "series" and (start or end) and tcol in df and df[tcol].notna().any():
        # session 6131 (window.py span_outside, as the site's): a table of events or things asked for a period that lies
        # wholly outside its own first and last date says so, where it said only that no rows match
        sec = lambda t: int(pd.Timestamp(t).value // 10 ** 9)   # noqa: E731
        s = window.span_outside(sec(bounds["ge"]) if "ge" in bounds else None, sec(bounds["lt"]) if "lt" in bounds else None,
                                sec(df[tcol].min()), sec(df[tcol].max()))
        if s:
            out["span"] = s
    if shape == "series" and len(sel):
        out["units"] = sorted(sel["unit"].unique())
        out["variables"] = sorted(sel["variable"].unique())[:10]
        out["time_span"] = {"first": _ts(sel["ts_utc"].min()), "last": _ts(sel["ts_utc"].max())}
        if len(out["variables"]) > 1 and aggregation not in ("count", "latest"):
            out["warning"] = ("more than one variable matched: the aggregation mixes them; filter by variable")
    if len(sel) == 0:
        out["result"] = []
        out["note"] = "no rows match these filters"
        if thr is not None and thr["rows_in_window"]:
            # session 3297, as tools.ts: rows were held and none is past the threshold: a count of none is an answer
            out["result"] = [{"count": 0}] if aggregation == "count" and not group_by else []
            out["note"] = THRESHOLD_NONE
    else:
        # session 92, under a scope that asks for it (Ask ERCOT): rows of a day or longer are labelled with their local
        # period at 00:00Z, so they are grouped by that label whatever tz says. Read in America/Chicago, a month's row
        # fell in the month before and a year lost its January (the evaluation's carbon intensity by year). The general
        # chat groups as it did; the same fix there is a change for a person to make
        dated = shape == "series" and "freq" in sel and len(sel) and sel["freq"].isin(["P1D", "P1W", "P1M", "P1Y"]).all()
        keys = _group_keys(sel, shape, tcol, group_by, "UTC" if dated else tz)   # session 103: for every chat, not only under a scope that asks
        if keys is None:
            if aggregation == "latest" and shape == "series" and sel.groupby(["entity", "variable"]).ngroups > 1:
                res = []
                for (e, v_), g in sel.groupby(["entity", "variable"]):
                    res.append(_aggregate(g, "latest", vcol, tcol, percentile, shape))
                out["result"] = res[:MAX_GROUPS]
                if len(res) > MAX_GROUPS:
                    out["result_note"] = f"{len(res)} entity and variable pairs; the first {MAX_GROUPS} are shown"
            else:
                out["result"] = [_aggregate(sel, aggregation, vcol, tcol, percentile, shape)]
        else:
            res = []
            for k, g in sel.groupby(keys, sort=True):
                res.append({group_by: k, **_aggregate(g, aggregation, vcol, tcol, percentile, shape)})
                pm = projected_mask(g)          # session 12410: a group made only of projections is marked
                if pm is not None and len(g) and pm.all():
                    res[-1]["projected"] = True
                elif pm is not None and pm.any():
                    res[-1]["projected_rows"] = int(pm.sum())
            out["n_groups"] = len(res)
            cap = (SCOPE or {}).get("max_groups") or MAX_GROUPS  # session 92: Ask ERCOT charts a month per row since 2018
            if len(res) > cap:
                out["result_note"] = f"{len(res)} groups; the first {cap} (sorted by {group_by}) are shown"
            out["result"] = res[:cap]
        pn = projection_note(sel, tcol)         # session 12410: how many of the rows matched are projections
        if pn:
            out["projections"] = pn
    per_kw(out, table)
    out.update(provenance(table))
    return out


# Session 1109: USD per kW beside USD per MW, prepared for session 320's open ruling 1 (as site/lib/chat/tools.ts perKw).
# A query of a table whose method names the conversion, all of whose rows are in USD/MW, carries each value divided by
# 1,000 as value_usd_per_kw, so a per-kW figure an answer states is one the tool returned. On by default since session
# 2221 (6 November 2026, chain 152: eight of session 320's thirty asked in USD per kW of a table in USD per MW);
# ASK_PER_KW=off leaves the result what it was.
PER_KW_TABLES = {
    "battery_stack_monthly": "docs/methods/battery_stack.md: USD per kW of rated power is the USD/MW value divided by 1,000",
}


def per_kw_on(env=None):
    """Session 2221: the per-kW figure is handed back unless ASK_PER_KW is "off"."""
    env = os.environ if env is None else env
    return (env.get("ASK_PER_KW") or "on").strip().lower() != "off"


def per_kw(out, table, env=None):
    if not per_kw_on(env) or table not in PER_KW_TABLES or out.get("units") != ["USD/MW"]:
        return out
    for r in out.get("result") or []:
        if isinstance(r.get("value"), (int, float)) and not isinstance(r.get("value"), bool):
            r["value_usd_per_kw"] = round(r["value"] / 1000, DIGITS)
    out["per_kw"] = {"unit": "USD/kW", "rule": PER_KW_TABLES[table]}
    return out


def holds_line(c):
    """Session 1146, as site/lib/chat/tools.ts holdsLine: what a table holds, from its catalogue row, never a figure.
    Session 13504 (first-visit read of /ask, K10): its sector, its grids and its span; no interval code, no source codes."""
    span = f"{str(c.get('ts_min') or '')[:10]} to {str(c.get('ts_max') or '')[:10]}" if c.get("ts_min") and c.get("ts_max") else ""
    iso = ", ".join(str(c.get("iso")).split(";")) if c.get("iso") and c.get("iso") != "none" else ""
    parts = [f"{c['sector']} data" if c.get("sector") else "", iso, span]
    return "; ".join(p for p in parts if p)


def nearest_for(tables):
    """Session 1146, as site/lib/chat/tools.ts nearestFor: up to three tables looked at, with what each holds."""
    out = []
    for t in list(dict.fromkeys(tables)):
        try:
            row = _cov_row(t)
        except Exception:  # noqa: BLE001: a table the catalogue does not hold is left out
            row = None
        if row is None:
            continue
        row = {k: (None if isinstance(v, float) and v != v else v) for k, v in dict(row).items()}   # a blank of the coverage file is no value
        out.append({"table": t, "holds": holds_line(row)})
        if len(out) == 3:
            break
    return out


def compare(a, b):
    ra, rb = query(**a), query(**b)
    out = {"a": ra, "b": rb}
    va = ra["result"][0].get("value") if len(ra.get("result", [])) == 1 else None
    vb = rb["result"][0].get("value") if len(rb.get("result", [])) == 1 else None
    if va is None and len(ra.get("result", [])) == 1:
        va = ra["result"][0].get("count")
    if vb is None and len(rb.get("result", [])) == 1:
        vb = rb["result"][0].get("count")
    if isinstance(va, (int, float)) and isinstance(vb, (int, float)):
        out["difference_b_minus_a"] = _num(vb - va)
        out["ratio_b_over_a"] = _num(vb / va) if va else None
    return out


def board_rank(measure, order="highest"):
    """Session 1122: every hub's newest value of one board measure, ranked (as site/lib/chat/tools.ts boardRank)."""
    if measure not in BOARD_MEASURES:
        raise ToolError(f"measure must be one of {sorted(BOARD_MEASURES)}")
    if order not in ("highest", "lowest", "largest_move"):
        raise ToolError("order must be highest, lowest or largest_move")
    table = BOARD_MEASURES[measure]
    q = query(table, "latest", variable=measure, group_by="entity")
    rows = [r for r in q.get("result", []) if isinstance(r.get("value"), (int, float))]
    key = (lambda r: -abs(r["value"])) if order == "largest_move" else (lambda r: -r["value"]) if order == "highest" else (lambda r: r["value"])
    ranked = [{"rank": i + 1, "entity": r.get("entity"), "value": r["value"], "at": r.get("at")} for i, r in enumerate(sorted(rows, key=key))]
    out = {"table": table, "measure": measure, "order": order, "units": q.get("units"), "n": len(ranked), "ranked": ranked,
           "note": "each hub's newest value of the measure, with its own date; a hub whose rows are held is not in the table read"}
    out.update(provenance(table))
    return out


FUNCTIONS = {"list_tables": list_tables, "describe_table": describe_table, "query": query, "compare": compare,
             "grid_notes": grid_notes, "board_rank": board_rank}


def run(name, args):
    """Run one tool. Returns (result dict, is_error)."""
    if name not in FUNCTIONS:
        return {"error": f"unknown tool {name!r}"}, True
    try:
        return FUNCTIONS[name](**(args or {})), False
    except ToolError as exc:
        return {"error": str(exc)}, True
    except TypeError as exc:
        return {"error": f"bad arguments: {exc}"}, True


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    res, err = run(sys.argv[1], json.loads(sys.argv[2]) if len(sys.argv) > 2 else {})
    print(json.dumps(res, indent=2, default=str))
    sys.exit(1 if err else 0)
