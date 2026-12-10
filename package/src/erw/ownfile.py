"""A reader's own file, checked on the reader's machine against the ERW data standard (chain 830, session 15401).

    import erw
    report = erw.check_file("my_dispatch.csv", kind="dispatch")   # or kind="prices"; without kind, the standard alone
    print(report)                            # that it fits, or each thing to change, in words
    report["fits"]                           # True or False
    df = erw.read_file("my_dispatch.csv")    # the file typed as erw.fetch types a table, to join with one

    python -m erw.ownfile my_dispatch.csv --kind dispatch         # the same from a shell: exit 0 fits, 1 not, 2 unreadable

The file never leaves the machine. This module opens no connection of any kind: it imports the standard library and
pandas only, never the package's backends, and package/tests/test_ownfile.py fails if a socket is opened while a
file is checked or read. Nothing is written either: no cache, no log, no copy of the file.

The rules are those of docs/datastandard.md for the `series` shape (prices and a battery's dispatch are both series),
as warehouse/validate/erw_validate.py enforces them: the same checks under the same names. An installed package has
no validator beside it, so the rules are written here; in a clone the tests hold the two to each other (the unit
vocabulary, the columns, and the verdict on a set of files). The check is stricter than the validator in two places,
both said in the report: a byte order mark at the start of the file, and a column name written twice (the validator's
reader renames the second one before its own check sees it). And it refuses as unreadable, with the line and what to
write, a file in which a row holds more fields than the header names (a decimal comma does it on every row): a plain
read would take the first column as an index and go on with every column moved one place.

With `kind`, a few checks beyond the standard are added, each named `kind_...`: a price file's unit is a price, a
dispatch file's unit is MW or MWh. They say what a join with an ERW price table needs, not what the standard asks.
"""

from __future__ import annotations

import csv
import difflib
import os
import re
import sys
import warnings
from typing import List, Optional

import pandas as pd

STANDARD = "ERW Data Standard v0"
REQUIRED = ["entity", "variable", "ts_utc", "value"]
RESERVED = ["unit", "freq", "geo", "market", "node", "source", "source_url", "retrieved_at", "vintage",
            "ba", "year", "event"]
REQUIRED_BY_VALIDATOR = ["unit", "source"]
# docs/datastandard.md, "Units": the closed vocabulary, as warehouse/validate/erw_validate.py holds it (72 on
# 10 December 2026; the test compares the two sets in a clone)
UNITS = frozenset({
    "Btu/ft3", "Btu/lb", "FTE-year/MW", "FTE/MW", "MJ/m2-day", "MMBtu/MWh", "MMcf", "MW", "MWh", "MWh/MW",
    "MWh/MW-day", "Mcf", "SWU", "TBtu", "USD", "USD/MMBtu", "USD/MW", "USD/MW-day", "USD/MW-hour", "USD/MW-year",
    "USD/MWh", "USD/Mcf", "USD/SWU", "USD/bbl", "USD/gal", "USD/kW", "USD/kW-month", "USD/kW-year", "USD/kWh",
    "USD/kg", "USD/lb", "USD/short_ton", "USD/t", "USD/tCO2", "acre", "acre-ft", "bbl", "bcf", "bcf/d", "count",
    "degAPI", "degC", "degF", "degF-day", "dwt", "ft", "ft3/s", "g", "gal", "hour", "in", "index",
    "interruption/customer", "kWh/person", "kbbl", "kbbl/d", "kgCO2/MWh", "lb", "m3", "m3/d", "minute/customer",
    "minute/interruption", "month", "mph", "pct", "ppm", "ratio", "short_ton", "t", "tCO2", "tCO2e", "year",
})
NAME_RE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+){2,}$")
NAME_MAX = 40
TS_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
TS_FMT = "%Y-%m-%dT%H:%M:%SZ"
REVISIONS_KEPT = "Revisions: kept, one row per vintage"
FREQ_RE = re.compile(r"^P(\d+[YMWD])*(T(\d+H)?(\d+M)?(\d+S)?)?$")
ENTITY_RE = re.compile(r"^[a-z0-9_]+:.+$")
GEO_RE = re.compile(r"^[A-Z]{2}(-[A-Z0-9]{1,3})?$")

KINDS = ("prices", "dispatch")
SENT = "Nothing was sent: the check read the file on this machine and opened no connection."

# column names a reader's file often uses for a required column: said as "rename X to Y", never applied
LIKELY = {
    "ts_utc": ["timestamp", "timestamp_utc", "time", "time_utc", "datetime", "datetime_utc", "date_time", "date", "ts",
               "interval_start", "interval_start_utc", "hour_beginning", "start", "start_time", "period", "utc"],
    "value": ["price", "lmp", "spp", "mw", "mwh", "dispatch", "power", "energy", "output", "val", "amount"],
    "entity": ["asset", "battery", "resource", "site", "plant", "location", "hub", "zone", "settlement_point",
               "id", "name"],
    "variable": ["metric", "measure", "series", "quantity", "type", "product"],
}
TO_Z = "df['ts_utc'] = pd.to_datetime(df['ts_utc'], utc=True).dt.strftime('%Y-%m-%dT%H:%M:%SZ')"
FROM_LOCAL = ("df['ts_utc'] = pd.to_datetime(df['ts_utc']).dt.tz_localize('America/Chicago', ambiguous='infer', "
              "nonexistent='shift_forward').dt.tz_convert('UTC').dt.strftime('%Y-%m-%dT%H:%M:%SZ')")


class ERWFileUnreadable(ValueError):
    """The file could not be read as a CSV at all (no such file, not UTF-8, no header row)."""


class ERWFileDoesNotFit(ValueError):
    """read_file was given a file that does not fit the standard; the message is the report, and .report holds it."""

    def __init__(self, report):
        super().__init__(str(report))
        self.report = report


class Report(dict):
    """The check's result: a dict (file, standard, shape, kind, fits, fits_standard, rows, columns, errors, warnings,
    notes, sent), printed as words."""

    def __str__(self) -> str:
        return words(self)


def _examples(values, k: int = 5) -> str:
    return ", ".join(repr(v) for v in list(values)[:k])


def _read(path: str):
    """(comment lines, header row's names, frame of strings, byte order mark seen). Raises ERWFileUnreadable."""
    if not os.path.isfile(path):
        raise ERWFileUnreadable(f"no such file: {path}")
    nul = False
    with open(path, "rb") as f:
        start = f.read(4)
        chunk = start
        while chunk:
            if b"\x00" in chunk:
                nul = True
                break
            chunk = f.read(1 << 20)
    bom = start[:3] == b"\xef\xbb\xbf"
    # what a spreadsheet leaves under a .csv name, each said with what to do in place of a decoder's message
    if start[:2] in (b"\xff\xfe", b"\xfe\xff"):
        raise ERWFileUnreadable("the file is UTF-16 (a spreadsheet's \"Unicode Text\"), not UTF-8. Save it as CSV in "
                                "UTF-8, or: pd.read_csv(path, encoding='utf-16', sep=None, engine='python')"
                                ".to_csv(path, index=False). Then check it again.")
    if start == b"PK\x03\x04":
        raise ERWFileUnreadable("the file is a spreadsheet workbook or a zip archive under this name, not a CSV. Open "
                                "it in the spreadsheet and save the one sheet as CSV (comma delimited, UTF-8), then "
                                "check it again.")
    if nul:
        raise ERWFileUnreadable("the file holds NUL bytes, which no CSV does: it is another format under this name, "
                                "or a copy that was cut short. Write it again as a CSV in UTF-8, then check it again.")
    enc = "utf-8-sig" if bom else "utf-8"
    comments, first = [], None
    try:
        with open(path, encoding=enc, newline="") as f:
            for line in f:
                line = line.rstrip("\r\n")
                if line.startswith("#"):
                    comments.append(line)
                    continue
                first = line
                break
    except UnicodeDecodeError as exc:
        raise ERWFileUnreadable(f"not UTF-8: {exc}. Save the file as UTF-8, then check it again.")
    if first is None or not first.strip():
        raise ERWFileUnreadable("no header row after the comment lines: the first line that does not begin with # "
                                "names the columns")
    names = next(csv.reader([first]))
    # a header that is one field holding a semicolon, a tab or a bar: the file is read with that separator, so that
    # check_file can say "not comma separated" whatever the rows hold (a decimal comma in each, often)
    other = re.search(r"[;\t|]", names[0]) if len(names) == 1 else None
    try:
        # index_col=False and the warning as an error: when a row holds more fields than the header names (a decimal
        # comma does it on every row), the parser would otherwise take the first column as an index, or drop the
        # last field, and read on with every column moved one place
        with warnings.catch_warnings():
            warnings.simplefilter("error", pd.errors.ParserWarning)
            df = pd.read_csv(path, skiprows=len(comments), dtype=str, keep_default_na=False, na_values=[],
                             encoding=enc, index_col=False, sep=other.group(0) if other else ",")
    except UnicodeDecodeError as exc:
        raise ERWFileUnreadable(f"not UTF-8: {exc}. Save the file as UTF-8, then check it again.")
    except Exception as exc:  # the parser's own words say which line
        long = None if other else _first_long_row(path, enc, len(comments), len(names))
        if long:
            raise ERWFileUnreadable(
                f"cannot be read as a CSV: line {long[0]} of the file holds {long[1]} fields where the header row "
                f"names {len(names)}. A value that holds a comma is put in double quotes, and a number is written "
                "with a point and no thousands separator (10.5, not 10,5; 1010.5, not 1,010.5). Correct that line "
                "and any like it, then check it again.")
        raise ERWFileUnreadable(f"cannot be read as a CSV: {exc}")
    return comments, names, df, bom


def _first_long_row(path: str, enc: str, skipped: int, width: int):
    """(line of the file, fields) of the first row that holds more fields than the header names, or None. Read only
    after the parser has refused the file."""
    try:
        with open(path, encoding=enc, newline="") as f:
            for _ in range(skipped):
                f.readline()
            reader = csv.reader(f)
            for row in reader:
                if len(row) > width:
                    return skipped + reader.line_num, len(row)
    except (csv.Error, UnicodeDecodeError):
        return None
    return None


def _ts_change(bad: List[str]) -> str:
    """What to do about timestamps that are not YYYY-MM-DDTHH:MM:SSZ, from what they look like."""
    one = str(bad[0]).strip() if bad else ""
    start = "The standard stores the START of each interval, in UTC, written 2026-09-01T05:00:00Z. "
    if re.match(r"^\d{4}-\d{2}-\d{2}$", one):
        return (start + "These are dates with no time: for a daily or longer series write the date at 00:00:00Z "
                "(df['ts_utc'] = df['ts_utc'] + 'T00:00:00Z').")
    if re.match(r"^\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}(:\d{2}(\.\d+)?)?$", one):
        return (start + "These times name no zone. If they are already UTC: " + TO_Z + ". If they are local market "
                "time, convert them, daylight saving handled explicitly (the zone here is an example): " + FROM_LOCAL
                + ". A column of hour-ending times is moved back one interval first.")
    if re.match(r"^\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}(:\d{2}(\.\d+)?)?\s*(Z|UTC|[+-]\d{2}:?\d{2})$", one):
        return start + "These times carry a zone or an offset in another form; convert and rewrite them: " + TO_Z + "."
    if re.match(r"^\d{1,2}[/.]\d{1,2}[/.]\d{2,4}", one):
        return (start + "These are written day and month first or month first, which a reader cannot tell apart: "
                "parse them with their exact format (pd.to_datetime(df['ts_utc'], format='%m/%d/%Y %H:%M')), convert "
                "local market time to UTC with daylight saving handled explicitly, then write them in the form above.")
    return (start + "Parse these with their exact format, convert local market time to UTC with daylight saving "
            "handled explicitly, then write them in the form above.")


def _unit_change(bad: List[str]) -> str:
    """The nearest unit of the vocabulary for each unit that is not in it."""
    by_lower = {u.lower(): u for u in UNITS}
    said = []
    for b in bad[:5]:
        t = str(b).strip()
        norm = t.replace("$", "USD").replace("%", "pct").replace(" ", "")
        if norm.lower() in by_lower:
            said.append(f"write {t!r} as {by_lower[norm.lower()]!r}")
        elif norm.lower() in ("kw", "kwh"):
            said.append(f"the vocabulary holds no {t}: divide by 1,000 and write {'MW' if norm.lower() == 'kw' else 'MWh'}")
        elif norm.lower() in ("usd/kwh", "c/kwh", "cents/kwh") and t != "USD/kWh":
            said.append(f"write {t!r} in USD/MWh (USD per kWh times 1,000; cents per kWh times 10)")
        else:
            near = difflib.get_close_matches(norm, sorted(UNITS), n=2, cutoff=0.6)
            said.append(f"{t!r} is not in the vocabulary" + (f" (close: {', '.join(near)})" if near else ""))
    return ("Unit strings come from the standard's closed vocabulary (docs/datastandard.md, \"Units\"): "
            + "; ".join(said) + ". Power is MW, energy MWh, a power price USD/MWh.")


def _wide(df: pd.DataFrame, cols: List[str]) -> Optional[str]:
    """The melt line when the file looks wide: one column of times and two or more columns of numbers."""
    if "value" in cols or len(df) == 0:
        return None
    time_col = next((c for c in cols if c.strip().lower() in ["ts_utc"] + LIKELY["ts_utc"]), None)
    if time_col is None:
        return None
    head = df.head(200)
    numeric = [c for c in cols if c != time_col
               and pd.to_numeric(head[c][head[c].str.strip() != ""], errors="coerce").notna().all()
               and (head[c].str.strip() != "").any()]
    if len(numeric) < 2:
        return None
    return (f"The file looks wide: {time_col!r} and {len(numeric)} columns of numbers ({', '.join(numeric[:4])}"
            f"{', ...' if len(numeric) > 4 else ''}). The standard is long, one row per observation: "
            f"df = df.melt(id_vars=[{time_col!r}], var_name='variable', value_name='value').rename(columns="
            f"{{{time_col!r}: 'ts_utc'}}), then add `entity` (what was observed, written namespace:id) and put "
            "the four required columns first.")


def check_file(path, kind: Optional[str] = None) -> Report:
    """Whether a reader's own CSV fits docs/datastandard.md (the `series` shape), and what to change if it does not.

    kind: None (the standard alone), "prices" or "dispatch" (a battery's hourly dispatch), which add the few checks a
    join with an ERW price table needs. The file is read on this machine; nothing is sent and nothing is written.
    Returns a Report (a dict that prints as words); raises ERWFileUnreadable when the file cannot be read at all.
    """
    if kind is not None and kind not in KINDS:
        raise ValueError(f"kind is {' or '.join(repr(k) for k in KINDS)}, or left out; got {kind!r}")
    path = os.fspath(path)
    errors, warnings, notes = [], [], []

    def err(check, detail, change):
        errors.append({"check": check, "detail": detail, "change": change})

    def warn(check, detail, change):
        warnings.append({"check": check, "detail": detail, "change": change})

    def note(check, detail):
        notes.append({"check": check, "detail": detail})

    base = os.path.basename(path)
    stem, ext = os.path.splitext(base)
    comments, names, df, bom = _read(path)
    cols = list(df.columns)

    def done(shape, fits="count"):
        kind_errors = [e for e in errors if e["check"].startswith("kind_")]
        return Report({
            "file": path, "standard": STANDARD, "shape": shape, "kind": kind,
            "fits": (not errors) if fits == "count" else fits,
            "fits_standard": (len(errors) == len(kind_errors)) if fits == "count" else fits,
            "rows": int(len(df)), "columns": len(cols), "errors": errors, "warnings": warnings, "notes": notes,
            "sent": SENT,
        })

    if len(names) == 1 and re.search(r"[;\t|]", names[0]):
        sep, code = (("a semicolon", "';'") if ";" in names[0] else ("a tab", "'\\t'") if "\t" in names[0]
                     else ("a bar", "'|'"))
        # a semicolon file is what a spreadsheet writes where the decimal sign is a comma: say so when one is seen
        decimal = bool(len(df)) and any(df[c].head(200).str.match(r"^-?\d+,\d+$").any() for c in cols)
        err("comma_separated", f"the header row is one field holding {sep}: the file is not comma separated",
            f"Write it with commas (pd.read_csv(path, sep={code}{', decimal=' + repr(',') if decimal else ''})"
            ".to_csv(path, index=False)), then check it again: the other checks were not run."
            + (" Its numbers are written with a decimal comma (10,5); decimal=',' reads them as 10.5."
               if decimal else ""))
        return done(None)
    if cols[:2] == ["entity_id", "entity_type"] or "event_id" in cols:
        shape = "entities" if cols[:2] == ["entity_id", "entity_type"] else "events"
        note("shape_not_checked", f"this is the {shape} shape, which this check does not read: it reads the series "
             "shape (prices, dispatch). In a clone of the repository, python warehouse/validate/erw_validate.py "
             "checks all three.")
        return done(shape, fits=None)

    # the file's name (docs/datastandard.md, "File naming")
    if ext.lower() != ".csv":
        err("file_extension", f"expected .csv, got {ext or 'none'}", "Name the file with the extension .csv.")
    if len(stem) > NAME_MAX:
        err("file_name_length", f"'{stem}' is {len(stem)} characters, max {NAME_MAX}",
            "Shorten the last part of the name (the product), never the first (the source).")
    if not NAME_RE.match(stem):
        err("file_name_pattern", f"'{stem}' is not source_market_product (lowercase letters, digits, underscores, "
            "at least three parts)",
            "Rename the file source_market_product.csv: who the values come from, the market or program (`all` when "
            "there is none), what the table holds. For your own battery, for example: mine_all_dispatch.csv.")
    if bom:
        err("byte_order_mark", "the file begins with a byte order mark",
            "Save it as UTF-8 without the mark (pandas: encoding='utf-8', not 'utf-8-sig'; a spreadsheet's "
            "\"CSV UTF-8\" writes the mark). The standard's readers skip the comment lines by counting them, and "
            "the mark makes the first one look like the header row.")
    if not comments:
        warn("provenance_header", "no '#' provenance header lines",
             "Before the header row, add lines beginning with # that say where the values came from and when "
             "(the standard requires them of a connector's file; in your own they are your note to a later reader).")

    # required columns, present and first, in order
    missing = [c for c in REQUIRED if c not in cols]
    if missing:
        renames = []
        for m in missing:
            hit = next((c for c in cols if c not in REQUIRED and c not in RESERVED
                        and (c.strip().lower() == m or c.strip().lower() in LIKELY[m])), None)
            if hit is not None:
                renames.append(f"rename `{hit}` to `{m}`")
        wide = _wide(df, cols)
        change = wide or ("; ".join(renames) + "." if renames else "")
        if not wide and len(renames) < len(missing):
            change = (change + " " if change else "") + (
                "A series table begins entity, variable, ts_utc, value: what was observed (namespace:id), what was "
                "measured (snake_case), the interval's start in UTC, the number.")
        err("required_columns", f"missing required column(s): {', '.join(missing)}", change[:1].upper() + change[1:])
    elif cols[:len(REQUIRED)] != REQUIRED:
        err("required_order", f"first columns must be {REQUIRED}, got {cols[:len(REQUIRED)]}",
            f"Put the required columns first, in this order: df = df[{REQUIRED} + [c for c in df.columns if c not "
            f"in {REQUIRED}]].")

    for c in REQUIRED_BY_VALIDATOR:
        about = ("the unit of `value` from the standard's vocabulary, the same on every row of one variable (MW, MWh, "
                 "USD/MWh)" if c == "unit" else
                 "where the value came from, written organization:report_id; for your own file your own name for "
                 "it, such as mine:dispatch_log")
        if c not in cols:
            # the column under another spelling (capitals, a space after the comma): a rename, not a new column
            spelled = next((x for x in cols if x.strip().lower() == c), None)
            err(f"{c}_present", f"column '{c}' is required in v0",
                f"Rename `{spelled}` to `{c}`." if spelled is not None else f"Add a column `{c}`: {about}.")
        else:
            blank = int((df[c].str.strip() == "").sum())
            if blank:
                err(f"{c}_present", f"{blank} row(s) with empty '{c}'", f"Fill `{c}` on every row: {about}.")

    unknown = [c for c in cols if c not in REQUIRED + RESERVED and not c.startswith("x_")]
    if unknown:
        warn("unknown_columns", f"not reserved and not prefixed x_: {', '.join(unknown)}",
             "A column the standard does not name goes after the reserved ones with the prefix x_ "
             f"(`x_{re.sub(r'[^a-z0-9]+', '_', unknown[0].strip().lower()).strip('_') or 'name'}`); column names "
             "are lowercase snake_case.")
    present_reserved = [c for c in cols if c in RESERVED]
    if present_reserved != [c for c in RESERVED if c in cols]:
        warn("reserved_order", f"reserved columns out of standard order: {present_reserved}",
             f"Order them as the standard lists them: {[c for c in RESERVED if c in cols]}.")
    if len(set(names)) != len(names):
        twice = sorted({n for n in names if names.count(n) > 1})
        err("duplicate_columns", f"a column name appears more than once: {', '.join(twice)}",
            "Keep one column of each name; a second series is more rows with another `variable`, not another column.")

    if len(df) == 0:
        err("empty", "no data rows", "A table holds at least one observation.")

    if "ts_utc" in cols:
        ts = df["ts_utc"]
        ok = ts.str.match(TS_RE)
        bad = ts[~ok]
        if len(bad):
            err("ts_utc_format", f"{len(bad)} value(s) not YYYY-MM-DDTHH:MM:SSZ (UTC): {_examples(bad)}",
                _ts_change(list(bad.head(3))))
        good = ts[ok]
        parsed = pd.to_datetime(good, format=TS_FMT, utc=True, errors="coerce")
        if parsed.isna().any():
            err("ts_utc_parse", f"{int(parsed.isna().sum())} value(s) are not real UTC times: "
                f"{_examples(good[parsed.isna()])}", "Correct them: no month 13, no hour 24 (hour 24 of a day is "
                "00:00 of the next).")
        if parsed.notna().any():
            note("ts_utc", f"{parsed.min():%Y-%m-%dT%H:%M:%SZ} to {parsed.max():%Y-%m-%dT%H:%M:%SZ}")

    num = None
    if "value" in cols:
        v = df["value"]
        blank = v.str.strip() == ""
        if blank.any():
            err("value_missing", f"{int(blank.sum())} empty value(s); omit the row instead",
                "A missing observation is an omitted row: df = df[df['value'].str.strip() != ''].")
        num = pd.to_numeric(v[~blank], errors="coerce")
        nonnum = v[~blank][num.isna()]
        if len(nonnum):
            seen = [str(x).strip() for x in nonnum.unique()[:5]]
            if any(s.lower() in ("na", "n/a", "nan", "null", "none", "-") for s in seen):
                change = ("The standard has no code for a missing value (NA, null, -999): omit those rows.")
            elif any(re.match(r"^[$-]*\d{1,3}(,\d{3})+(\.\d+)?$", s) or s.startswith("$") for s in seen):
                change = ("Write plain numbers, no currency sign and no thousands separator: df['value'] = "
                          "df['value'].str.replace('[$,]', '', regex=True).")
            elif any(re.match(r"^-?\d+,\d+$", s) for s in seen):
                change = "Write the decimal mark as a point: df['value'] = df['value'].str.replace(',', '.')."
            else:
                change = "`value` holds the number alone; its unit goes in `unit`, anything else in an x_ column."
            err("value_numeric", f"{len(nonnum)} non-numeric value(s): {_examples(nonnum.unique())}", change)
        inf = num[num.abs() == float("inf")]
        if len(inf):
            err("value_numeric", f"{len(inf)} infinite value(s)", "Omit the rows: an infinite value is not an observation.")
        if num.notna().any():
            note("value", f"{num.min()} to {num.max()}")
            codes = num[num.isin([-999.0, -9999.0, -99999.0, 999999.0])]
            if len(codes):
                note("sentinel_suspected", f"{len(codes)} value(s) equal to {_examples(sorted(codes.unique()))}: if "
                     "they stand for a missing value, omit those rows (the standard has no such code)")

    if not missing:
        key = ["entity", "variable", "ts_utc"] + (["event"] if "event" in cols else [])
        if "vintage" in cols and any(h.lstrip("# ").startswith(REVISIONS_KEPT) for h in comments):
            key.append("vintage")
            blank_v = df["vintage"].astype(str).str.strip() == ""
            if blank_v.any():
                err("vintage_required", f"{int(blank_v.sum())} row(s) of a table that keeps its revisions have no "
                    "vintage", "Give every row the time its source published it, in `vintage`.")
        dup = df.duplicated(key, keep=False)
        if dup.any():
            first = df.loc[dup, key].head(3).to_dict("records")
            err("duplicate_key", f"{int(dup.sum())} rows share an ({', '.join(key)}) key, e.g. {first}",
                "One row for each entity, variable and time. Repeats often come from local time: the hour that "
                "happens twice when daylight saving ends is two different UTC hours. If they are revisions, keep the "
                "latest (df.drop_duplicates(key, keep='last')).")
        bad_ent = df["entity"][~df["entity"].str.match(ENTITY_RE)]
        if len(bad_ent):
            warn("entity_namespace", f"{len(bad_ent)} entity value(s) not namespace:id: {_examples(bad_ent.unique())}",
                 "Write `entity` as namespace:native_id, the namespace being the first part of the file's name: "
                 "mine:battery_1. An ERW table's own entities keep theirs (ercot:HB_NORTH).")
        note("series", f"entities={df['entity'].nunique()} variables={df['variable'].nunique()}")

    for c in ("retrieved_at", "vintage"):
        if c in cols:
            s = df[c][df[c].str.strip() != ""]
            bad = s[~s.str.match(TS_RE)]
            if len(bad):
                warn(f"{c}_format", f"{len(bad)} value(s) not ISO 8601 UTC: {_examples(bad.unique())}",
                     f"Write `{c}` as `ts_utc` is written: 2026-09-01T05:00:00Z.")
    ts_all = None
    if "freq" in cols:
        s = df["freq"][df["freq"].str.strip() != ""]
        bad = s[~s.str.match(FREQ_RE)]
        if len(bad):
            warn("freq_format", f"{len(bad)} value(s) not an ISO 8601 duration: {_examples(bad.unique())}",
                 "Write the interval's length as PT5M, PT15M, PT1H, P1D or P1M.")
    if "freq" in cols and "ts_utc" in cols:
        m = df["freq"].str.extract(r"^PT(?:(\d+)H)?(?:(\d+)M)?$")
        step = m[0].astype(float).fillna(0) * 60 + m[1].astype(float).fillna(0)
        ts_all = pd.to_datetime(df["ts_utc"], format=TS_FMT, utc=True, errors="coerce")
        has = (step > 0) & ts_all.notna()
        if has.any():
            mins = (ts_all[has].dt.hour * 60 + ts_all[has].dt.minute).astype(int)
            off_grid = (mins % step[has].astype(int) != 0) | (ts_all[has].dt.second != 0)
            off = pd.Series(False, index=df.index)
            off.loc[has] = off_grid.to_numpy(dtype=bool)
            if off.any():
                err("ts_freq_alignment", f"{int(off.sum())} ts_utc value(s) not on the grid of their freq: "
                    f"{_examples((df.loc[off, 'freq'] + ' ' + df.loc[off, 'ts_utc']).unique())}",
                    "An interval starts on its grid: a PT1H row at minute 0, a PT15M row at 0, 15, 30 or 45. A time "
                    "that marks the interval's end is moved back one interval; else `freq` is not the rows' interval.")
        dated = df["freq"].str.match(r"^P\d+[DWMY]$") & ts_all.notna()
        if dated.any():
            t = ts_all[dated]
            off = (t.dt.hour != 0) | (t.dt.minute != 0) | (t.dt.second != 0)
            if off.any():
                err("ts_freq_alignment", f"{int(off.sum())} ts_utc value(s) with a daily or longer freq are not at "
                    f"00:00:00Z: {_examples(df.loc[off[off].index, 'ts_utc'].unique())}",
                    "A daily or longer row names a date: write it at 00:00:00Z (the date the source reports, not an "
                    "instant).")
    units_seen: List[str] = []
    if "unit" in cols:
        s = df["unit"][df["unit"].str.strip() != ""]
        units_seen = sorted(s.unique())
        bad = s[~s.isin(UNITS)]
        if len(bad):
            err("unit_vocabulary", f"{len(bad)} value(s) not in the unit vocabulary: {_examples(bad.unique())}",
                _unit_change(list(bad.unique())))
    if "geo" in cols:
        s = df["geo"][df["geo"].str.strip() != ""]
        ok = s.str.split(",").map(lambda parts: all(GEO_RE.match(p) for p in parts))
        bad = s[~ok.astype(bool)] if len(s) else s
        if len(bad):
            err("geo_format", f"{len(bad)} value(s) not ISO 3166-2 codes separated by commas (no spaces): "
                f"{_examples(bad.unique())}", "Write the smallest region that holds the entity as its ISO 3166-2 "
                "code: US-TX; several as US-CT,US-MA with no space.")

    # beyond the standard: what a join with an ERW price table needs of a file of this kind
    in_vocab = [u for u in units_seen if u in UNITS]
    if kind == "prices" and in_vocab:
        not_price = [u for u in in_vocab if not u.startswith("USD/")]
        if not_price:
            err("kind_unit", f"a price file with unit(s) that are not prices: {', '.join(not_price)}",
                "A price is USD per something; the ERW's power prices are USD/MWh.")
        other = [u for u in in_vocab if u.startswith("USD/") and u != "USD/MWh"]
        if other:
            note("kind_unit", f"unit(s) {', '.join(other)}: the ERW's power prices are USD/MWh, so convert before "
                 "comparing with one (USD/kWh times 1,000)")
    if kind == "dispatch":
        not_power = [u for u in in_vocab if u not in ("MW", "MWh")]
        if not_power:
            err("kind_unit", f"a dispatch file with unit(s) other than MW or MWh: {', '.join(not_power)}",
                "A battery's dispatch is power in MW (the interval's average) or energy in MWh (the interval's sum).")
        note("kind_sign", "the standard sets no sign for dispatch: say yours in the variable's name (`discharge` and "
             "`charge`, each never negative) or in a # line for one `net_dispatch` (which way is positive)")
        if "freq" not in cols:
            note("kind_hourly", "no `freq` column: add one (PT1H for hourly rows), so that a reader and the check know "
                 "the interval a row covers")
        else:
            f = sorted(set(df["freq"][df["freq"].str.strip() != ""]))
            if f and f != ["PT1H"]:
                note("kind_hourly", f"freq {', '.join(f)}: an hourly price joins to hourly rows, so bring the rows to "
                     "the hour first (MW averaged, MWh summed)")
        if not missing and "ts_utc" in cols:
            t = pd.to_datetime(df["ts_utc"], format=TS_FMT, utc=True, errors="coerce") if ts_all is None else ts_all
            if t.notna().all() and len(t):
                hours = int((t.max() - t.min()) / pd.Timedelta(hours=1)) + 1
                series = df.groupby(["entity", "variable"])["ts_utc"].nunique()
                short = int((hours - series).clip(lower=0).sum())
                if short and ("freq" not in cols or set(df["freq"]) == {"PT1H"}):
                    note("kind_gaps", f"{short} hour(s) between the first and the last have no row: the file fits (a "
                         "missing observation is an omitted row), and a join gives nothing for those hours")

    return done("series")


def words(report) -> str:
    """The report in words: the verdict, each thing to change, the warnings, the notes, and that nothing was sent."""
    name = os.path.basename(str(report["file"]))
    kind = f"; checked as {report['kind']}" if report.get("kind") else ""
    size = f"{report['rows']:,} rows, {report['columns']} columns"
    lines = []
    if report["fits"] is None:
        lines.append(f"{name}: not checked ({size}).")
    elif report["fits"]:
        lines.append(f"{name} fits the {report['standard']} ({report['shape']}; {size}{kind}).")
    else:
        n = len(report["errors"])
        lines.append(f"{name} does not fit the {report['standard']} yet: {n} thing{'s' if n != 1 else ''} to change "
                     f"({size}{kind}).")
    if report["errors"]:
        lines.append("To change:")
        for i, e in enumerate(report["errors"], 1):
            lines.append(f"  {i}. {e['check']}: {e['detail']}")
            lines.append(f"     {e['change']}")
    if report["warnings"]:
        lines.append("Warnings (the file fits with these; the standard asks for them):")
        for w in report["warnings"]:
            lines.append(f"  - {w['check']}: {w['detail']}")
            lines.append(f"    {w['change']}")
    if report["notes"]:
        lines.append("Notes:")
        for n_ in report["notes"]:
            lines.append(f"  - {n_['check']}: {n_['detail']}")
    lines.append(report["sent"])
    return "\n".join(lines)


def read_file(path, kind: Optional[str] = None) -> pd.DataFrame:
    """A reader's own file that fits the standard, typed as erw.fetch types a series table: `ts_utc` a timezone-aware
    UTC time (the START of each interval), `value` a float, the rest text. Raises ERWFileDoesNotFit, whose message is
    the report, when it does not fit. Read on this machine; nothing is sent. df.attrs["erw"] says the rows are the
    reader's own file and not ERW data, so a frame that travels on keeps that with it."""
    report = check_file(path, kind=kind)
    if not report["fits"]:
        raise ERWFileDoesNotFit(report)
    comments, _, df, _ = _read(os.fspath(path))
    df["value"] = pd.to_numeric(df["value"], errors="raise").astype(float)
    df["ts_utc"] = pd.to_datetime(df["ts_utc"], format=TS_FMT, utc=True)
    df.attrs["erw"] = {
        "table": None, "own_file": True, "file": os.fspath(path), "header": comments, "standard": STANDARD,
        "version_line": f"A reader's own file ({os.path.basename(os.fspath(path))}), read locally; not ERW data; "
                        f"{len(df)} rows",
    }
    return df


def main(argv=None) -> int:
    """python -m erw.ownfile FILE [--kind prices|dispatch]: prints the report; exit 0 fits, 1 does not, 2 unreadable
    or not a series file."""
    argv = list(sys.argv[1:] if argv is None else argv)
    kind = None
    if "--kind" in argv:
        i = argv.index("--kind")
        if i + 1 >= len(argv):
            print("usage: python -m erw.ownfile FILE [--kind prices|dispatch]", file=sys.stderr)
            return 2
        kind = argv[i + 1]
        del argv[i:i + 2]
    if len(argv) != 1 or (kind is not None and kind not in KINDS):
        print("usage: python -m erw.ownfile FILE [--kind prices|dispatch]", file=sys.stderr)
        return 2
    try:
        report = check_file(argv[0], kind=kind)
    except ERWFileUnreadable as exc:
        print(f"{argv[0]}: cannot be read: {exc}", file=sys.stderr)
        return 2
    print(words(report))
    if report["fits"] is None:  # an entities or events file: not checked here
        return 2
    return 0 if report["fits"] else 1


if __name__ == "__main__":
    sys.exit(main())
