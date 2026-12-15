"""The three shapes of the ERW data standard, checked for a reader's own file (chain 915, session 24001).

erw.ownfile (chain 830) checks the series shape. This module adds the entities and events shapes, under the names
warehouse/validate/erw_validate.py gives each check, so that one call types a file as series, entities or events and
says whether it fits:

    from erw.private import check
    report = check("my_plants.csv")          # report["shape"] is series, entities or events; print(report) is words

Two rules differ from the warehouse's validator, both because a private document has no public address:

- an events row may leave `source_url` empty (the validator requires one);
- an entities table that has a `source_url` column may leave it empty on a row (the validator asks for an http(s)
  address on every row of such a column). When it is filled, it is still an http(s) address, in both shapes.

Everything else is the validator's rule. In a clone the tests hold the two to each other (the columns, the entity
types, the statuses, and the verdict on a set of files).

Standard library and pandas only. Opens no connection and writes nothing.
"""

from __future__ import annotations

import os
import re
from typing import List, Optional

import pandas as pd

from .. import ownfile
from ..ownfile import ENTITY_RE, GEO_RE, NAME_MAX, STANDARD, TS_FMT, TS_RE, Report, _examples

__all__ = ["check", "shape_of_columns", "ENTITIES_COLS", "EVENTS_COLS", "ENTITY_TYPES", "ENTITY_STATUS"]

EVENTS_NAME_RE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)+$")
EVENTS_COLS = ["event_id", "event_date", "event_type", "parties", "entity_ids", "mw", "price", "currency", "status",
               "source", "source_url"]
# the validator also requires source_url; a private row may leave it empty (this module's first difference)
EVENTS_REQUIRED = ["event_id", "event_date", "event_type", "source"]
ENTITIES_COLS = ["entity_id", "entity_type", "name", "geo", "lat", "lon", "capacity_mw", "status", "status_date",
                 "operator", "source"]
ENTITIES_REQUIRED = ["entity_id", "entity_type", "name", "source"]
# docs/datastandard.md, shape (b), as the validator holds it on 14 December 2026 (the test compares the two in a clone)
ENTITY_TYPES = frozenset({
    "plant", "generator", "project", "datacenter", "substation", "utility", "company", "counterparty", "equipment",
    "dam", "county", "balancing_authority", "resource", "transmission_line", "pipeline", "platform", "company_alias",
    "company_link",
})
ENTITY_STATUS = frozenset({"operating", "planned", "under_construction", "retired", "withdrawn", "active", "completed",
                           "suspended"})
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
CURRENCY_RE = re.compile(r"^[A-Z]{3}$")


def shape_of_columns(cols: List[str]) -> str:
    """series, entities or events, from a file's header row, as the validator decides it."""
    if cols[:2] == ["entity_id", "entity_type"]:
        return "entities"
    if "event_id" in cols:
        return "events"
    return "series"


def _name_checks(path: str, err) -> None:
    base = os.path.basename(path)
    stem, ext = os.path.splitext(base)
    if ext.lower() != ".csv":
        err("file_extension", f"expected .csv, got {ext or 'none'}", "Name the file with the extension .csv.")
    if len(stem) > NAME_MAX:
        err("file_name_length", f"'{stem}' is {len(stem)} characters, max {NAME_MAX}", "Shorten the name's last part.")
    if not EVENTS_NAME_RE.match(stem):
        err("file_name_pattern", f"'{stem}' is not lowercase letters, digits and underscores in at least two parts",
            "Rename the file source_product.csv, for example mine_contracts.csv.")


def _order(cols: List[str], standard: List[str], shape: str, err) -> None:
    present = [c for c in cols if c in standard]
    if present != [c for c in standard if c in cols] or cols[:len(present)] != present:
        err("required_order", f"{shape} standard columns must come first, in the order {standard}; got "
            f"{cols[:len(standard)]}",
            f"Put the standard columns first, in that order: df = df[[c for c in {standard} if c in df.columns] + "
            f"[c for c in df.columns if c not in {standard}]].")


def _numeric(df, c: str, err, lo: Optional[float] = None, hi: Optional[float] = None) -> None:
    v = df[c][df[c].str.strip() != ""]
    num = pd.to_numeric(v, errors="coerce")
    if num.isna().any():
        err(f"{c}_numeric", f"{int(num.isna().sum())} non-numeric {c} value(s): {_examples(v[num.isna()].unique())}",
            f"`{c}` holds a plain number, or is left empty: no unit, no currency sign, no thousands separator.")
    if lo is not None:
        out = num[(num < lo) | (num > hi)]
        if len(out):
            err(f"{c}_range", f"{len(out)} {c} value(s) outside [{lo}, {hi}]: {_examples(out.unique())}",
                f"`{c}` is in decimal degrees (WGS84), between {lo} and {hi}.")


def _check_events(df, cols: List[str], err, note) -> None:
    missing = [c for c in EVENTS_REQUIRED if c not in cols]
    if missing:
        err("required_columns", f"missing required events column(s): {', '.join(missing)}",
            "An events table begins event_id, event_date, event_type and carries source: one row a deal, a filing or "
            "an announcement.")
        return
    _order(cols, EVENTS_COLS, "events", err)
    if len(df) == 0:
        err("empty", "no data rows", "A table holds at least one event.")
        return
    blank_id = df["event_id"].str.strip() == ""
    if blank_id.any():
        err("event_id_missing", f"{int(blank_id.sum())} empty event_id value(s)",
            "Give every event an id, written namespace:id (mine:contract_1).")
    dup = df["event_id"].duplicated(keep=False) & ~blank_id
    if dup.any():
        err("duplicate_key", f"{int(dup.sum())} rows share an event_id, e.g. "
            f"{_examples(df.loc[dup, 'event_id'].unique())}", "One row for each event: an id is used once.")
    d = df["event_date"]
    bad = d[~(d.str.match(DATE_RE) | d.str.match(TS_RE))]
    if len(bad):
        err("event_date_format", f"{len(bad)} value(s) neither YYYY-MM-DD nor YYYY-MM-DDTHH:MM:SSZ: "
            f"{_examples(bad.unique())}", "Write the date the event happened as 2026-09-01.")
    else:
        parsed = pd.to_datetime(d.where(d.str.match(TS_RE), d + "T00:00:00Z"), format=TS_FMT, utc=True,
                                errors="coerce")
        if parsed.isna().any():
            err("event_date_parse", f"{int(parsed.isna().sum())} value(s) are not real dates",
                "Correct them: no month 13, no day 31 in a month of 30.")
        else:
            note("event_date", f"{parsed.min():%Y-%m-%d} to {parsed.max():%Y-%m-%d}")
    for c in ("event_type", "source"):
        blank = df[c].str.strip() == ""
        if blank.any():
            err(f"{c}_present", f"{int(blank.sum())} row(s) with empty '{c}'", f"Fill `{c}` on every row.")
    if "source_url" in cols:
        filled = df["source_url"][df["source_url"].str.strip() != ""]
        not_http = filled[~filled.str.match(r"^https?://")]
        if len(not_http):
            err("source_url_format", f"{len(not_http)} source_url value(s) not http(s): "
                f"{_examples(not_http.unique())}",
                "`source_url` is a public web address or is left empty: a private document has none. Never a path "
                "on your machine.")
    for c in ("mw", "price"):
        if c in cols:
            _numeric(df, c, err)
    if "currency" in cols:
        v = df["currency"][df["currency"].str.strip() != ""]
        bad = v[~v.str.match(CURRENCY_RE)]
        if len(bad):
            err("currency_format", f"{len(bad)} currency value(s) not ISO 4217: {_examples(bad.unique())}",
                "Write the currency as its three capital letters: USD.")
    note("events", f"events={len(df)} event_types={sorted(df['event_type'].unique())}")


def _check_entities(df, cols: List[str], err, note) -> None:
    missing = [c for c in ENTITIES_REQUIRED if c not in cols]
    if missing:
        err("required_columns", f"missing required entities column(s): {', '.join(missing)}",
            "An entities table begins entity_id, entity_type, name and carries source: one row a thing.")
        return
    _order(cols, ENTITIES_COLS, "entities", err)
    if len(df) == 0:
        err("empty", "no data rows", "A table holds at least one thing.")
        return
    for c in ("entity_id", "entity_type", "source"):
        blank = df[c].str.strip() == ""
        if blank.any():
            err(f"{c}_present", f"{int(blank.sum())} row(s) with empty '{c}'", f"Fill `{c}` on every row.")
    bad = df["entity_id"][~df["entity_id"].str.match(ENTITY_RE)]
    if len(bad):
        err("entity_id_format", f"{len(bad)} entity_id value(s) not namespace:id: {_examples(bad.unique())}",
            "Write `entity_id` as namespace:id, lowercase namespace first: mine:plant_1.")
    dup = df["entity_id"].duplicated(keep=False)
    if dup.any():
        err("duplicate_key", f"{int(dup.sum())} rows share an entity_id, e.g. "
            f"{_examples(df.loc[dup, 'entity_id'].unique())}", "One row for each thing: an id is used once.")
    bad = df["entity_type"][~df["entity_type"].isin(ENTITY_TYPES)]
    if len(bad):
        err("entity_type_vocabulary", f"{len(bad)} entity_type value(s) not in the standard's list: "
            f"{_examples(bad.unique())}", f"Use one of: {', '.join(sorted(ENTITY_TYPES))}.")
    if "geo" in cols:
        g = df["geo"][df["geo"].str.strip() != ""]
        bad = g[~g.str.match(GEO_RE)]
        if len(bad):
            err("geo_format", f"{len(bad)} geo value(s) not ISO 3166: {_examples(bad.unique())}",
                "Write the region as its ISO 3166-2 code: US-TX.")
    for c, lo, hi in (("lat", -90, 90), ("lon", -180, 180)):
        if c in cols:
            _numeric(df, c, err, lo, hi)
    if "lat" in cols and "lon" in cols:
        half = (df["lat"].str.strip() == "") != (df["lon"].str.strip() == "")
        if half.any():
            err("lat_lon_pair", f"{int(half.sum())} row(s) with lat or lon but not both",
                "Give both coordinates or neither.")
    for c in [c for c in cols if c == "capacity_mw" or c.endswith("_mw")]:
        _numeric(df, c, err)
    if "status" in cols:
        s = df["status"][df["status"].str.strip() != ""]
        bad = s[~s.isin(ENTITY_STATUS)]
        if len(bad):
            err("status_vocabulary", f"{len(bad)} status value(s) not in the standard's list: "
                f"{_examples(bad.unique())}", f"Use one of: {', '.join(sorted(ENTITY_STATUS))}; your own status "
                "word goes in a column of its own.")
    for c in [c for c in cols if c == "status_date" or c.endswith("_date")]:
        v = df[c][df[c].str.strip() != ""]
        bad = v[~v.str.match(DATE_RE)]
        if len(bad):
            err(f"{c}_format", f"{len(bad)} {c} value(s) not YYYY-MM-DD: {_examples(bad.unique())}",
                f"Write `{c}` as 2026-09-01.")
        elif len(v) and pd.to_datetime(v, format="%Y-%m-%d", errors="coerce").isna().any():
            err(f"{c}_parse", f"{c} holds impossible dates", "Correct them: no month 13, no day 31 in a month of 30.")
    if "source_url" in cols:
        filled = df["source_url"][df["source_url"].str.strip() != ""]
        not_http = filled[~filled.str.match(r"^https?://")]
        if len(not_http):
            err("source_url_format", f"{len(not_http)} source_url value(s) not http(s): "
                f"{_examples(not_http.unique())}",
                "`source_url` is a public web address or is left empty. Never a path on your machine.")
    note("entities", f"entities={len(df)} entity_types={sorted(df['entity_type'].unique())}")


def check(path, kind: Optional[str] = None) -> Report:
    """Whether a reader's own CSV fits the ERW data standard, typed as series, entities or events from its header
    row. A series file goes to erw.check_file (kind as there); the other two shapes are checked here. The file is read
    on this machine; nothing is sent and nothing is written. Raises erw.ERWFileUnreadable when it cannot be read."""
    path = os.fspath(path)
    comments, names, df, bom = ownfile._read(path)
    cols = list(df.columns)
    shape = shape_of_columns(cols)
    if shape == "series" or (len(names) == 1 and re.search(r"[;\t|]", names[0])):
        return ownfile.check_file(path, kind=kind)
    errors, warnings, notes = [], [], []

    def err(check_, detail, change):
        errors.append({"check": check_, "detail": detail, "change": change})

    def note(check_, detail):
        notes.append({"check": check_, "detail": detail})

    _name_checks(path, err)
    if bom:
        err("byte_order_mark", "the file begins with a byte order mark",
            "Save it as UTF-8 without the mark (pandas: encoding='utf-8', not 'utf-8-sig').")
    if not comments:
        warnings.append({"check": "provenance_header", "detail": "no '#' provenance header lines",
                         "change": "Before the header row, add lines beginning with # that say where the rows came "
                                   "from and when."})
    if len(set(names)) != len(names):
        twice = sorted({n for n in names if names.count(n) > 1})
        err("duplicate_columns", f"a column name appears more than once: {', '.join(twice)}",
            "Keep one column of each name.")
    (_check_entities if shape == "entities" else _check_events)(df, cols, err, note)
    return Report({
        "file": path, "standard": STANDARD, "shape": shape, "kind": kind, "fits": not errors,
        "fits_standard": not errors, "rows": int(len(df)), "columns": len(cols), "errors": errors,
        "warnings": warnings, "notes": notes, "sent": ownfile.SENT,
    })
