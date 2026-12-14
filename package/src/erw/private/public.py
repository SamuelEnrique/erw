"""The public side of a private workspace: copies of public ERW tables (chain 915, session 24002).

    from erw.private import Workspace, pull
    ws = Workspace.open()
    pull(ws, "eia_retail_electricity_prices")                    # the whole table, from the backend erw.fetch uses
    pull(ws, "ercot_peak_premium_monthly", start="2024-01-01")   # or from a date the reader types
    pull(ws, "eia_retail_electricity_prices", from_file="eia_retail_electricity_prices.csv")   # a copy already on disk

This is the one step of erw.private that opens a connection, and it is kept apart from the reader's rows on purpose:

- it takes a table's name (and, if the reader types one, a first and a last date) and nothing else;
- it never opens the workspace's private folder, so no private value can shape what is asked for (the test
  package/tests/test_private_seal.py fails if it does);
- it refuses a table whose license verdict is not `public` (a held or internal table is never copied);
- it refuses to run while a private run is open.

What the other side learns from a pull is what any reader of the ERW shows: that this machine asked for a named public
table. With from_file nothing is asked of anyone: the copy on disk is checked and placed.

The copy keeps the table's own header under four lines of its own: that it is a public copy, the license verdict, the
version line (what was read, from where, when) and the citation.
"""

from __future__ import annotations

import os
import re
from datetime import date
from typing import List, Optional

from .. import ownfile
from .seal import is_sealed
from .shapes import shape_of_columns
from .workspace import MADE_UP_WORDS, PrivateWorkspaceRefused, Workspace, now_utc

__all__ = ["pull", "read_public", "read_public_rows", "PUBLIC_MARK"]

PUBLIC_MARK = "# PUBLIC. A copy of the ERW table "
TS_OUT = "%Y-%m-%dT%H:%M:%SZ"


def pull(ws: Workspace, table: str, start: Optional[str] = None, end: Optional[str] = None,
         backend: Optional[str] = None, from_file=None) -> dict:
    """Copy one public ERW table into <workspace>/public/<table>.csv. Returns {table, rows, path, version_line}."""
    if is_sealed():
        raise PrivateWorkspaceRefused("a private run is open: pull is the step with a connection and is never part "
                                      "of one.")
    if not isinstance(table, str) or not re.match(r"^[a-z0-9]+(_[a-z0-9]+)*$", table):
        raise PrivateWorkspaceRefused(f"{table!r} is not a table's name (lowercase letters, digits, underscores).")
    for name, value in (("start", start), ("end", end)):
        # what goes to the other side is a table's name and at most two dates: a date is checked to be one
        if value is not None and not (isinstance(value, str) and _is_date(value)):
            raise PrivateWorkspaceRefused(f"{name} is {value!r}: a date is written 2026-09-01. pull takes a table's "
                                          "name and two dates, and nothing else.")
    out = ws.public / f"{table}.csv"
    if from_file is not None:
        return _place(ws, table, os.fspath(from_file), out)
    import erw  # the backends are imported here and nowhere else in erw.private

    try:
        verdict = erw.license(table)
    except Exception as exc:  # the package says in its own words that it knows no such table
        raise PrivateWorkspaceRefused(f"{table}: {exc} Nothing was copied.") from exc
    if verdict.get("verdict") != "public":
        raise PrivateWorkspaceRefused(
            f"{table} is not public ({verdict.get('verdict')}): {verdict.get('words', '')} A private run reads "
            "public tables only, so it is not copied.")
    try:
        df = erw.fetch(table, start=start, end=end, backend=backend)
    except Exception as exc:  # no file on this machine, no key, no network: each backend says it its own way
        raise PrivateWorkspaceRefused(
            f"{table} could not be read ({type(exc).__name__}: {exc}). Nothing was copied. pull reads from the "
            "backend the erw package uses on this machine; name another (backend='live' or 'redivis', --backend "
            "live), or place a copy already on disk (from_file, --from-file).") from exc
    facts = df.attrs.get("erw", {})
    if len(df) == 0:
        raise PrivateWorkspaceRefused(f"{table} gave no rows for the dates asked; nothing was copied.")
    for c in ("ts_utc", "retrieved_at", "vintage"):
        if c in df.columns and str(df[c].dtype).startswith("datetime"):
            df[c] = df[c].dt.strftime(TS_OUT)
    asked = "the whole table" if start is None and end is None else f"start {start or 'none'}, end {end or 'none'}"
    version = facts.get("version_line") or f"ERW {table}; fetched {now_utc()}; {len(df)} rows"
    header = [
        f"{PUBLIC_MARK}{table}, placed by erw.private.pull at {now_utc()}. Asked for: {asked}.",
        f"# License: public. {verdict.get('words', '')}".rstrip(),
        f"# Version: {version}",
        f"# Cite: {erw.cite(table)}",
        "# The table's own header follows.",
    ] + [f"# {h}" for h in facts.get("header", [])]
    _write(out, header, df)
    ws.log("pull", table, shape_of_columns(list(df.columns)), len(df), version)
    return {"table": table, "rows": int(len(df)), "path": str(out), "version_line": version}


def _is_date(text: str) -> bool:
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", text):
        return False
    try:
        date.fromisoformat(text)
    except ValueError:
        return False
    return True


def _place(ws: Workspace, table: str, path: str, out) -> dict:
    """A copy of a public table already on disk (a clone's warehouse/output, a download): checked and placed. No
    connection is opened. The reader vouches that the file is the public table it is named for."""
    if not os.path.isfile(path):
        raise PrivateWorkspaceRefused("no such file.")
    comments, _names, df, _bom = ownfile._read(path)
    if any("License: private" in c or c.startswith("# PRIVATE") for c in comments):
        raise PrivateWorkspaceRefused("that file is a private table of a workspace, not a public ERW table.")
    if any(c.startswith(PUBLIC_MARK) for c in comments):
        header = comments
        version = next((c[len("# Version: "):] for c in comments if c.startswith("# Version: ")), "")
    else:
        version = f"ERW {table}: a copy from a file on this machine, placed {now_utc()}; {len(df)} rows"
        header = [
            f"{PUBLIC_MARK}{table}, placed by erw.private.pull at {now_utc()} from a file on this machine.",
            "# License: public, as the reader who placed it says: the file's own header below names its source.",
            f"# Version: {version}",
            f"# Cite: the Energy Research Warehouse (ERW), table `{table}`, with the publisher its header names.",
            "# The table's own header follows.",
        ] + comments
    _write(out, header, df)
    report = ownfile.check_file(str(out))
    if report["fits"] is False:
        os.remove(out)
        raise PrivateWorkspaceRefused(f"that file does not fit the ERW standard as a series table, so it was not "
                                      f"placed:\n{report}")
    ws.log("pull", table, "series", len(df), "from a file on this machine")
    return {"table": table, "rows": int(len(df)), "path": str(out), "version_line": version}


def _write(out, header: List[str], df) -> None:
    tmp = str(out) + ".part"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(h.replace("\r", " ").replace("\n", " ") for h in header) + "\n")
        df.to_csv(f, index=False, lineterminator="\n")
    os.replace(tmp, out)


def read_public(ws: Workspace, table: str):
    """(frame of strings, {license, version, cite}) of a public copy in the workspace. Refuses a file that pull did
    not place."""
    path = ws.path_of(table, "public")
    comments, _names, df, _bom = ownfile._read(str(path))
    if not any(c.startswith(PUBLIC_MARK) for c in comments):
        raise PrivateWorkspaceRefused(f"public/{table}.csv was not placed by pull (its first line does not say it is "
                                      "a public copy). Place it again: python -m erw.private pull " + table)

    return df, _facts(table, comments)


def _facts(table: str, comments: List[str]) -> dict:
    def line(prefix: str) -> str:
        return next((c[len(prefix):] for c in comments if c.startswith(prefix)), "")

    return {"table": table, "license": line("# License: "), "version": line("# Version: "), "cite": line("# Cite: "),
            "fixture": any(word in c for c in comments for word in MADE_UP_WORDS)}


def read_public_rows(ws: Workspace, table: str, entity: str, variable: str, first: str, last: str,
                     chunk: int = 200000):
    """The rows of one entity and variable of a public copy whose ts_utc lies from first to last (both included,
    written as the copy writes a time), read in pieces so that a long table is never held whole in memory.
    Returns (frame of strings, the copy's facts). Refuses a file that pull did not place."""
    import pandas as pd

    path = ws.path_of(table, "public")
    comments: List[str] = []
    with open(path, encoding="utf-8", newline="") as f:
        for text in f:
            if not text.startswith("#"):
                break
            comments.append(text.rstrip("\r\n"))
    if not any(c.startswith(PUBLIC_MARK) for c in comments):
        raise PrivateWorkspaceRefused(f"public/{table}.csv was not placed by pull (its first line does not say it is "
                                      "a public copy). Place it again: python -m erw.private pull " + table)
    kept, columns = [], None
    for part in pd.read_csv(path, skiprows=len(comments), dtype=str, keep_default_na=False, na_values=[],
                            encoding="utf-8", chunksize=chunk):
        if columns is None:
            columns = list(part.columns)
            lacking = [c for c in ("entity", "variable", "ts_utc", "value") if c not in columns]
            if lacking:
                raise PrivateWorkspaceRefused(f"public/{table}.csv is not a series table: it lacks "
                                              f"{', '.join(lacking)}.")
        hit = part[(part["entity"] == entity) & (part["variable"] == variable)
                   & (part["ts_utc"] >= first) & (part["ts_utc"] <= last)]
        if len(hit):
            kept.append(hit)
    df = pd.concat(kept, ignore_index=True) if kept else pd.DataFrame(columns=columns or [])
    return df, _facts(table, comments)
