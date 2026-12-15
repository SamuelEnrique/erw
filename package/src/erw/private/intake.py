"""A reader's own file, typed into the private workspace (chain 915, session 24001).

    from erw.private import Workspace, add
    ws = Workspace.create()                                   # ~/erw-private, outside any repository
    add(ws, "bills.csv", label="home", kind="bills", state="CA")
    add(ws, "usage.csv", label="home", kind="meter", tz="America/Los_Angeles")
    add(ws, "plan.csv", label="home", kind="terms")
    add(ws, "my_plants.csv", label="fleet", kind="standard")  # a file already in a standard shape

Five kinds. Four are plain files a person can type from paper or a statement, each turned into the standard's
`series` shape by rules this module states and docs/methods/private_data.md repeats:

bills     period_start, period_end, kwh, amount_usd [, demand_kw]      one row a bill
meter     start, kwh (or kw)                                           one row an interval; or a utility's export in
                                                                       the Green Button layout (DATE, START TIME, USAGE)
terms     term, value, unit [, from]                                   one row a term of a contract or a rate plan
statements start, discharged_mwh, charged_mwh, energy_usd [, as_usd,    one row an interval of a battery's
          regup_mw, regdn_mw, rrs_mw, ecrs_mw, nonspin_mw]                statements (chain 906)

The fifth, `standard`, is a file already in one of the standard's three shapes (series, entities, events): it is
checked by erw.private.check and stamped.

Every typed row carries `source` (private:<label>_<kind>), `retrieved_at` (when the file was read, UTC) and
`x_license` = private. The typed table is written to <workspace>/private/ and nowhere else. What is never copied:
the name of the reader's file, its folder, any line above a utility export's header row (those lines hold a name, an
address and an account number), and any column the kind does not name.

Standard library and pandas only. Opens no connection.
"""

from __future__ import annotations

import csv
import hashlib
import os
import re
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from typing import Dict, List, Optional, Tuple

import pandas as pd

from .. import ownfile
from ..ownfile import GEO_RE, RESERVED, REQUIRED, STANDARD, TS_FMT
from . import shapes
from .workspace import LICENSE, MADE_UP_LINE, MADE_UP_WORDS, Workspace, now_utc

__all__ = ["add", "PrivateFileRefused", "KINDS", "TERMS"]

KINDS = ("bills", "meter", "terms", "statements", "standard")
LABEL_RE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)*$")
LABEL_MAX = 20
NUMBER_RE = re.compile(r"^-?\d+(\.\d+)?$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
US_DATE_RE = re.compile(r"^(\d{1,2})/(\d{1,2})/(\d{4})$")
SERIES_ORDER = REQUIRED + RESERVED

BILL_COLUMNS = ["period_start", "period_end", "kwh", "amount_usd", "demand_kw"]
BILL_REQUIRED = ["period_start", "period_end", "kwh", "amount_usd"]
METER_STEPS = {15: "PT15M", 30: "PT30M", 60: "PT1H"}
# a battery's statement lines, one row an interval (chain 906, session 22112): column: (variable, unit, what it is).
# The first four are required; an empty optional cell is a line the statement does not give for that interval.
STATEMENT_LINES = {
    "discharged_mwh": ("discharged", "MWh", "the energy the battery delivered to the grid in the interval"),
    "charged_mwh": ("charged", "MWh", "the energy the battery drew from the grid in the interval"),
    "energy_usd": ("energy_amount", "USD",
                   "the statement's energy amount for the interval: paid to the owner is positive, paid by the owner "
                   "(charging) negative"),
    "as_usd": ("as_amount", "USD", "the statement's ancillary service amount for the interval"),
    "regup_mw": ("held_regup", "MW", "Regulation Up held"),
    "regdn_mw": ("held_regdn", "MW", "Regulation Down held"),
    "rrs_mw": ("held_rrs", "MW", "Responsive Reserve held"),
    "ecrs_mw": ("held_ecrs", "MW", "ERCOT Contingency Reserve Service held"),
    "nonspin_mw": ("held_nonspin", "MW", "Non-Spinning Reserve held"),
}
STATEMENT_REQUIRED = ["start", "discharged_mwh", "charged_mwh", "energy_usd"]

_RATE = {"USD/kWh": ("USD/kWh", "1"), "cents/kWh": ("USD/kWh", "0.01"), "USD/MWh": ("USD/kWh", "0.001")}
# term: (the variable it is typed as, {unit as written: (unit of the standard, factor)}, what it is)
TERMS: Dict[str, Tuple[str, Dict[str, Tuple[str, str]], str]] = {
    "energy_rate": ("energy_rate", _RATE, "the energy rate of a plan with one rate"),
    "energy_rate_peak": ("energy_rate_peak", _RATE, "the energy rate in the plan's peak hours"),
    "energy_rate_offpeak": ("energy_rate_offpeak", _RATE, "the energy rate outside the peak hours"),
    "demand_charge": ("demand_charge", {"USD/kW-month": ("USD/kW-month", "1")},
                      "the charge on the month's highest demand; 0 when the plan has none"),
    "fixed_charge": ("fixed_charge_monthly", {"USD/month": ("USD", "1")}, "the fixed charge of a month"),
    "peak_start_hour": ("peak_start_hour", {"hour": ("hour", "1")}, "the hour of the day the peak rate begins, 0 to 23"),
    "peak_end_hour": ("peak_end_hour", {"hour": ("hour", "1")}, "the hour of the day the peak rate ends, 1 to 24"),
    "peak_days_per_month": ("peak_days_monthly", {"days": ("count", "1")}, "the days of a month the peak rate applies"),
    "battery_power": ("battery_power", {"kW": ("MW", "0.001"), "MW": ("MW", "1")}, "a battery's rated power"),
    "battery_energy": ("battery_energy", {"kWh": ("MWh", "0.001"), "MWh": ("MWh", "1")}, "a battery's usable energy"),
    "round_trip": ("round_trip", {"pct": ("pct", "1")}, "energy out over energy in, in percent"),
    "contract_price": ("contract_price", {"USD/MWh": ("USD/MWh", "1"), "USD/kWh": ("USD/MWh", "1000")},
                       "the price of a contract for energy"),
    "contract_share": ("contract_share", {"pct": ("pct", "1")}, "the share of the energy the contract covers"),
    "contract_mw": ("contract_power", {"MW": ("MW", "1"), "kW": ("MW", "0.001")}, "the power the contract covers"),
}


class PrivateFileRefused(ValueError):
    """The file was not typed. The message says what was found and what to write; nothing was added."""

    def __init__(self, message, report=None):
        super().__init__(message)
        self.report = report


# ----------------------------------------------------------------------------------------------------- small parts

def _sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _norm(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", name.strip().lower()).strip("_")


def _number(text: str, what: str, line: int) -> Decimal:
    t = text.strip()
    if not NUMBER_RE.match(t):
        raise PrivateFileRefused(
            f"line {line}: {what} is {text!r}, which is not a plain number. Write it with a point and nothing else: "
            "1234.56 (no currency sign, no thousands separator, no unit).")
    try:
        return Decimal(t)
    except InvalidOperation:  # the pattern lets nothing through that Decimal refuses; kept for a reader's sake
        raise PrivateFileRefused(f"line {line}: {what} is {text!r}, which is not a number.")


def _plain(d: Decimal) -> str:
    """A decimal as the plain number a CSV holds: no exponent, no trailing zeros."""
    s = format(d.normalize(), "f")
    return "0" if s in ("-0", "") else s


def _date(text: str, what: str, line: int) -> date:
    t = text.strip()
    if not DATE_RE.match(t):
        raise PrivateFileRefused(f"line {line}: {what} is {text!r}. Write a date as 2026-09-01 (year, month, day).")
    try:
        return date.fromisoformat(t)
    except ValueError:
        raise PrivateFileRefused(f"line {line}: {what} is {text!r}, which is not a real date.")


def _says_made_up(path: str) -> bool:
    """Whether the reader's file says FIXTURE or MADE UP of itself: in its first line, or in a line beginning
    with # among its first thirty. A word further down, in a row or a column's name, is not read: a real bill may
    hold it (a lighting fixture's charge). The words themselves are not copied: the typed table gets one fixed
    line."""
    try:
        with open(path, encoding="utf-8-sig", errors="replace", newline="") as f:
            head = [next(f, "") for _ in range(30)]
    except OSError:
        return False
    said = head[:1] + [text for text in head[1:] if text.startswith("#")]
    return any(word in text for text in said for word in MADE_UP_WORDS)


def _geo(state: Optional[str]) -> str:
    if state is None or not str(state).strip():
        return ""
    s = str(state).strip().upper()
    code = s if "-" in s else f"US-{s}"
    if not GEO_RE.match(code) or len(code) != 5:
        raise PrivateFileRefused(f"state is {state!r}: write the two letters of a US state (CA, TX), or an ISO 3166-2 "
                                 "code (US-CA).")
    return code


def _template(path: str, known: List[str], required: List[str], kind: str):
    """The rows of a plain file of one kind: (frame of strings with normalized column names, each row's line in the
    file). A spreadsheet saves the empty columns to the right of a table and the empty rows under it: a column with no
    name and no value is passed over, and so are the rows with no value at the file's end."""
    comments, names, df, _bom = ownfile._read(path)
    cols = [_norm(n) for n in names]
    lines = _data_lines(path, len(comments), len(df))
    filled = [bool((df.iloc[:, j].str.strip() != "").any()) for j in range(len(cols))]
    for j, c in enumerate(cols):
        if not c and filled[j]:
            raise PrivateFileRefused(f"column {j + 1} has no name in the header row and holds values. Name it, or take "
                                     "it out.")
    keep = [j for j, c in enumerate(cols) if c]
    df, cols = df.iloc[:, keep].copy(), [cols[j] for j in keep]
    while len(df) and not (df.iloc[-1].str.strip() != "").any():
        df, lines = df.iloc[:-1], lines[:-1]
    twice = sorted({c for c in cols if cols.count(c) > 1})
    if twice:
        raise PrivateFileRefused(f"a column name appears more than once: {', '.join(twice)}. Keep one column of each "
                                 "name.")
    unknown = [c for c in cols if c not in known]
    if unknown:
        raise PrivateFileRefused(
            f"a {kind} file holds the columns {', '.join(known)}; this one also holds {', '.join(unknown)}. Take "
            "those out: a typed table holds dates and numbers only, never a name, an address or an account number.")
    missing = [c for c in required if c not in cols]
    if missing:
        raise PrivateFileRefused(f"a {kind} file needs the column(s) {', '.join(missing)}; this one holds "
                                 f"{', '.join(cols)}.")
    df.columns = cols
    if len(df) == 0:
        raise PrivateFileRefused(f"the {kind} file holds no rows under its header.")
    return df, lines


def _data_lines(path: str, above: int, rows: int) -> List[int]:
    """The line of the file each data row stands on: the parser passes over a blank line, so a row's place in the
    frame is not its line. When the count does not come out (a quoted value that runs over two lines), the rows are
    numbered in order from the header."""
    found = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        for n, text in enumerate(f, start=1):
            if n > above + 1 and text.strip():
                found.append(n)
    return found if len(found) == rows else [above + 2 + i for i in range(rows)]


# ------------------------------------------------------------------------------------------------------------ bills

def _bills(path: str, label: str, geo: str, read_at: str):
    df, lines = _template(path, BILL_COLUMNS, BILL_REQUIRED, "bills")
    rows, periods = [], []
    for line, r in zip(lines, df.to_dict("records")):
        start = _date(r["period_start"], "period_start", line)
        end = _date(r["period_end"], "period_end", line)
        if end < start:
            raise PrivateFileRefused(f"line {line}: the period ends ({end}) before it starts ({start}).")
        days = (end - start).days + 1
        if days > 100:
            raise PrivateFileRefused(f"line {line}: the period {start} to {end} is {days} days. A bill covers about a "
                                     "month; check the two dates.")
        kwh = _number(r["kwh"], "kwh", line)
        amount = _number(r["amount_usd"], "amount_usd", line)
        if kwh < 0:
            raise PrivateFileRefused(f"line {line}: kwh is {r['kwh']}. Energy used is zero or more; a bill for energy "
                                     "sent back to the grid is not read by this kind.")
        periods.append((start, end, line))
        common = {"entity": f"private:{label}", "ts_utc": f"{start.isoformat()}T00:00:00Z", "freq": f"P{days}D",
                  "geo": geo, "source": f"private:{label}_bills", "retrieved_at": read_at, "x_license": LICENSE,
                  "x_period_end": end.isoformat()}
        rows.append({**common, "variable": "billed_energy", "value": _plain(kwh / Decimal(1000)), "unit": "MWh"})
        rows.append({**common, "variable": "billed_amount", "value": _plain(amount), "unit": "USD"})
        if "demand_kw" in r and r["demand_kw"].strip():
            kw = _number(r["demand_kw"], "demand_kw", line)
            rows.append({**common, "variable": "billed_demand", "value": _plain(kw / Decimal(1000)), "unit": "MW"})
    periods.sort()
    for (s1, e1, l1), (s2, e2, l2) in zip(periods, periods[1:]):
        if s2 <= e1:
            raise PrivateFileRefused(f"lines {l1} and {l2}: two bills cover {s2} ({s1} to {e1}, and {s2} to {e2}). "
                                     "period_end is the last day the bill covers, that day included.")
    rules = ["Rule: one bill is two rows (three with a billed demand): billed_energy in MWh (kWh / 1,000, exact), "
             "billed_amount in USD, billed_demand in MW (kW / 1,000).",
             "Rule: ts_utc is the first day of the billing period at 00:00:00Z; x_period_end is its last day, "
             "included; freq is the period's length in days (P30D)."]
    return pd.DataFrame(rows), rules, f"{len(periods)} bills, {periods[0][0]} to {periods[-1][1]}"


# ------------------------------------------------------------------------------------------------------------ meter

def _meter_rows(path: str):
    """(header fields normalized, data rows, lines skipped above the header). A utility's export opens with lines that
    hold a name, an address and an account number: they are passed over and never kept."""
    with open(path, "rb") as f:
        start = f.read(4)
    if start[:2] in (b"\xff\xfe", b"\xfe\xff") or start == b"PK\x03\x04":
        ownfile._read(path)  # says in words what the file is and what to do
    try:
        with open(path, encoding="utf-8-sig", newline="") as f:
            lines = list(csv.reader(f))
    except UnicodeDecodeError as exc:
        raise PrivateFileRefused(f"not UTF-8: {exc}. Save the file as UTF-8, then add it again.")
    for i, fields in enumerate(lines[:200]):
        cols = [_norm(x) for x in fields]
        plain = "start" in cols and ("kwh" in cols or "kw" in cols)
        export = "date" in cols and "start_time" in cols and any(c.startswith("usage") for c in cols)
        if plain or export:
            return cols, [(i + 2 + j, r) for j, r in enumerate(lines[i + 1:]) if any(x.strip() for x in r)], i
    raise PrivateFileRefused(
        "no header row found in the first 200 lines. A meter file has a row naming its columns: start and kwh (or "
        "kw), or a utility's export with DATE, START TIME and USAGE.")


def _interval_times(starts, tz: Optional[str], ambiguous: str, twice: str):
    """(UTC times, how they were read, the step in minutes, the times in order, the gaps) of a file's interval
    starts [(line, text)]: UTC as written on every row, or local time on the clock tz. The rows lie on one grid
    of 15, 30 or 60 minutes; a start given twice is refused with twice (what to do when a file holds two). Shared
    by the meter and the statements kinds."""
    texts = pd.Series([t for _, t in starts])
    utc = texts.str.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
    if utc.all():
        ts = pd.to_datetime(texts, format=TS_FMT, utc=True, errors="coerce")
        how = "the file's times are UTC as written"
    else:
        local = texts.str.match(r"^\d{4}-\d{2}-\d{2} \d{1,2}:\d{2}(:\d{2})?$")
        if not local.all():
            line, text = starts[int((~local).idxmax())]
            raise PrivateFileRefused(
                f"line {line}: the start is {text!r}. Write the start of each interval as 2026-09-01 14:00 (local "
                "time, with tz), or 2026-09-01T21:00:00Z (UTC) on every row.")
        if not tz:
            raise PrivateFileRefused(
                "the file's times name no zone. Say which clock they are on: tz='America/Los_Angeles' (--tz "
                "America/Los_Angeles), or the zone of the place. The standard stores UTC.")
        naive = pd.to_datetime(texts, format="mixed", errors="coerce")
        if naive.isna().any():
            line, text = starts[int(naive.isna().idxmax())]
            raise PrivateFileRefused(f"line {line}: {text!r} is not a real date and time.")
        how = f"local time on the clock {tz}, daylight saving handled ({ambiguous})"
        try:
            # pandas: True takes an ambiguous time as summer time (the first of the two), False as the second
            amb = "infer" if ambiguous == "infer" else [ambiguous == "first"] * len(naive)
            ts = naive.dt.tz_localize(tz, ambiguous=amb, nonexistent="raise").dt.tz_convert("UTC")
        except Exception as exc:  # pandas and the zone database each say it their own way
            raise PrivateFileRefused(
                f"the times could not be put on the clock {tz!r}: {exc}. If the hour that happens twice when daylight "
                "saving ends appears once in the file, say which of the two it is: ambiguous='first' (still summer "
                "time) or 'second'. A time in the hour that is skipped in spring is a fault of the file. An unknown "
                "zone name is written like America/Chicago.")
    if ts.isna().any():
        line, text = starts[int(ts.isna().idxmax())]
        raise PrivateFileRefused(f"line {line}: {text!r} is not a real time.")
    if ts.duplicated().any():
        line, text = starts[int(ts.duplicated().idxmax())]
        raise PrivateFileRefused(f"line {line}: the interval starting {text} appears twice. One row for each "
                                 f"interval; {twice}")
    order = ts.sort_values()
    steps = order.diff().dropna().dt.total_seconds().div(60)
    step = int(steps.mode().iloc[0]) if len(steps) else 60
    if step not in METER_STEPS:
        raise PrivateFileRefused(f"the rows are {step} minutes apart. This kind reads intervals of 15, 30 or 60 "
                                 "minutes.")
    minutes = ts.dt.hour * 60 + ts.dt.minute
    off = (minutes % step != 0) | (ts.dt.second != 0)
    if off.any():
        line, text = starts[int(off.idxmax())]
        raise PrivateFileRefused(f"line {line}: {text} does not start on the {step}-minute grid of the other rows.")
    gaps = int((steps > step).sum())
    return ts, how, step, order, gaps


def _meter(path: str, label: str, geo: str, read_at: str, tz: Optional[str], ambiguous: str):
    cols, data, skipped = _meter_rows(path)
    if not data:
        raise PrivateFileRefused("the meter file holds no rows under its header.")
    export = "start" not in cols
    idx = {c: cols.index(c) for c in cols}
    quantity, unit, variable, scale = "kwh", "MWh", "energy_use", Decimal(1000)
    if export:
        usage = next(c for c in cols if c.startswith("usage"))
        if "units" not in cols and "kwh" not in usage:
            raise PrivateFileRefused("the export's USAGE column names no unit and there is no UNITS column: this kind "
                                     "reads kWh only.")
        quantity = usage
    elif "kwh" not in cols:
        quantity, unit, variable = "kw", "MW", "load"
    starts, values, other = [], [], 0
    for line, r in data:
        r = list(r) + [""] * (len(cols) - len(r))
        if export:
            if "type" in idx and r[idx["type"]].strip() and "electric" not in r[idx["type"]].lower():
                other += 1
                continue
            if "units" in idx and r[idx["units"]].strip().lower() != "kwh":
                raise PrivateFileRefused(f"line {line}: UNITS is {r[idx['units']]!r}; this kind reads kWh only.")
            d = r[idx["date"]].strip()
            m = US_DATE_RE.match(d)
            if m:
                d = f"{m.group(3)}-{int(m.group(1)):02d}-{int(m.group(2)):02d}"
            text = f"{d} {r[idx['start_time']].strip()}"
        else:
            text = r[idx["start"]].strip()
        starts.append((line, text))
        values.append(_number(r[idx[quantity]], quantity, line))
    if not starts:
        raise PrivateFileRefused("the file holds no electricity rows.")
    ts, how, step, order, gaps = _interval_times(starts, tz, ambiguous,
                                                 "if the file holds two meters, type each from its own file.")
    out = pd.DataFrame({
        "entity": f"private:{label}", "variable": variable, "ts_utc": ts.dt.strftime(TS_FMT),
        "value": [_plain(v / scale) for v in values], "unit": unit, "freq": METER_STEPS[step], "geo": geo,
        "source": f"private:{label}_meter", "retrieved_at": read_at, "x_license": LICENSE,
    }).sort_values("ts_utc").reset_index(drop=True)
    rules = [f"Rule: one interval is one row: {variable} in {unit} ({quantity.split('_')[0]} / 1,000, exact); ts_utc is "
             f"the interval's start in UTC ({how}); freq {METER_STEPS[step]}.",
             f"Rule: {skipped} line(s) above the header row and {other} row(s) of another service were passed over "
             "and are not kept. A missing interval is an omitted row: "
             f"{gaps} gap(s) between the first row and the last."]
    return out, rules, f"{len(out)} intervals of {step} minutes, {order.iloc[0]:%Y-%m-%d} to {order.iloc[-1]:%Y-%m-%d} UTC"


# ------------------------------------------------------------------------------------------------------- statements

def _statements(path: str, label: str, geo: str, read_at: str, tz: Optional[str], ambiguous: str):
    """A battery's statement lines, one row an interval (chain 906, session 22112)."""
    df, lines = _template(path, ["start"] + list(STATEMENT_LINES), STATEMENT_REQUIRED, "statements")
    starts = [(line, r["start"].strip()) for line, r in zip(lines, df.to_dict("records"))]
    ts, how, step, order, gaps = _interval_times(starts, tz, ambiguous,
                                                 "if the file holds two batteries, type each from its own file.")
    rows = []
    for (line, _text), t, r in zip(starts, ts.dt.strftime(TS_FMT), df.to_dict("records")):
        for column, (variable, unit, _what) in STATEMENT_LINES.items():
            text = r.get(column, "")
            if column not in STATEMENT_REQUIRED and not text.strip():
                continue
            value = _number(text, column, line)
            if unit != "USD" and value < 0:
                raise PrivateFileRefused(f"line {line}: {column} is {text}. Energy and megawatts held are written as "
                                         "zero or more: charging goes in charged_mwh, not as a negative discharge.")
            rows.append({"entity": f"private:{label}", "variable": variable, "ts_utc": t, "value": _plain(value),
                         "unit": unit, "freq": METER_STEPS[step], "geo": geo, "source": f"private:{label}_statements",
                         "retrieved_at": read_at, "x_license": LICENSE})
    out = pd.DataFrame(rows).sort_values(["ts_utc", "variable"]).reset_index(drop=True)
    given = [c for c in STATEMENT_LINES if c in df.columns]
    rules = [f"Rule: one interval is up to {len(STATEMENT_LINES)} rows, one a statement line: "
             + "; ".join(f"{c} as {STATEMENT_LINES[c][0]} ({STATEMENT_LINES[c][1]})" for c in given)
             + f". ts_utc is the interval's start in UTC ({how}); freq {METER_STEPS[step]}.",
             "Rule: an empty cell of an optional column is a line the statement does not give for that interval, and "
             f"no row is written for it. A missing interval is an omitted row: {gaps} gap(s) between the first row "
             "and the last."]
    return out, rules, (f"{len(df)} intervals of {step} minutes, {order.iloc[0]:%Y-%m-%d} to {order.iloc[-1]:%Y-%m-%d} "
                        f"UTC, lines: {', '.join(given)}")


# ------------------------------------------------------------------------------------------------------------ terms

def _terms(path: str, label: str, geo: str, read_at: str, start: Optional[str]):
    df, lines = _template(path, ["term", "value", "unit", "from"], ["term", "value", "unit"], "terms")
    rows = []
    for line, r in zip(lines, df.to_dict("records")):
        term = _norm(r["term"])
        if term not in TERMS:
            raise PrivateFileRefused(f"line {line}: the term {r['term']!r} is not one this kind reads. The terms: "
                                     + "; ".join(f"{k} ({v[2]}, in {' or '.join(v[1])})" for k, v in TERMS.items())
                                     + ".")
        variable, units, _what = TERMS[term]
        unit = r["unit"].strip()
        match = next((u for u in units if u.lower() == unit.lower()), None)
        if match is None:
            raise PrivateFileRefused(f"line {line}: {term} is written in {' or '.join(units)}; the file says "
                                     f"{unit!r}.")
        value = _number(r["value"], f"the value of {term}", line) * Decimal(units[match][1])
        since = (r.get("from") or "").strip() or (start or "")
        if not since:
            raise PrivateFileRefused(f"line {line}: from which date does {term} hold? Add a column `from` "
                                     "(2026-01-01), or pass start='2026-01-01' (--from 2026-01-01) for every term.")
        day = _date(since, "from", line)
        rows.append({"entity": f"private:{label}", "variable": variable, "ts_utc": f"{day.isoformat()}T00:00:00Z",
                     "value": _plain(value), "unit": units[match][0], "geo": geo, "source": f"private:{label}_terms",
                     "retrieved_at": read_at, "x_license": LICENSE})
    out = pd.DataFrame(rows)
    if out.duplicated(["variable", "ts_utc"]).any():
        d = out[out.duplicated(["variable", "ts_utc"], keep=False)].iloc[0]
        raise PrivateFileRefused(f"the term {d['variable']} is given twice from {d['ts_utc'][:10]}. One value for each "
                                 "term and date; a later value takes a later `from`.")
    rules = ["Rule: one term is one row: the term as `variable`, the date it holds from as ts_utc (00:00:00Z), its "
             "value in the standard's unit (cents/kWh x 0.01 and USD/MWh x 0.001 to USD/kWh; kW and kWh / 1,000 to MW "
             "and MWh; USD/month as USD; days as count)."]
    return out, rules, f"{len(out)} terms: {', '.join(sorted(out['variable'].unique()))}"


# --------------------------------------------------------------------------------------------------------- standard

def _standard(path: str, read_at: str):
    """A file already in a standard shape: checked, then stamped with retrieved_at (where empty) and x_license."""
    report = shapes.check(path)
    name_only = {"file_name_pattern", "file_name_length", "file_extension"}  # the typed table gets its own name
    errors = [e for e in report["errors"] if e["check"] not in name_only]
    if errors or report["fits"] is None:
        report["errors"], report["fits"] = errors, False
        raise PrivateFileRefused(f"the file does not fit the {STANDARD} yet, so it was not added:\n{report}", report)
    _comments, _names, df, _bom = ownfile._read(path)
    shape = report["shape"]
    if "retrieved_at" not in df.columns:
        df["retrieved_at"] = read_at
    else:
        df.loc[df["retrieved_at"].str.strip() == "", "retrieved_at"] = read_at
    df["x_license"] = LICENSE
    if shape == "series":
        cols = list(df.columns)
        df = df[[c for c in SERIES_ORDER if c in cols] + [c for c in cols if c not in SERIES_ORDER]]
    rules = ["Rule: the reader's file was already in this shape. Its columns are kept as written; retrieved_at was "
             "filled where it was empty and x_license was set on every row."]
    return df, shape, rules, f"{len(df)} rows"


# -------------------------------------------------------------------------------------------------------------- add

def add(ws: Workspace, path, label: str, kind: str, state: Optional[str] = None, tz: Optional[str] = None,
        start: Optional[str] = None, ambiguous: str = "infer", replace: bool = False) -> dict:
    """Type one of the reader's own files into the workspace's private folder.

    label: the reader's short name for the site or the set (home, site1): lowercase letters, digits, underscores. It
    is written into every row, so it names nothing a stranger could use: not a street, a person or an account.
    kind: bills, meter, terms, statements or standard (the module's words say what each reads).
    state: the US state of the site, two letters (written to `geo` as US-XX); the bills comparison needs it.
    tz: for a meter or statements file in local time, the zone's name (America/Los_Angeles). start: the date a terms
    file holds from, when it has no `from` column. replace: type the table again when the workspace already holds it.

    Returns {table, shape, rows, path, summary, report}. Raises PrivateFileRefused, with what to change, when the
    file cannot be typed; nothing is added then. The file is read on this machine and nothing is sent.
    """
    if kind not in KINDS:
        raise PrivateFileRefused(f"kind is one of {', '.join(KINDS)}; got {kind!r}.")
    if ambiguous not in ("infer", "first", "second"):
        raise PrivateFileRefused("ambiguous is infer, first or second.")
    if not isinstance(label, str) or not LABEL_RE.match(label) or len(label) > LABEL_MAX:
        raise PrivateFileRefused(f"label is {label!r}: write a short name in lowercase letters, digits and "
                                 f"underscores, at most {LABEL_MAX} characters (home, site1). It is written into "
                                 "every row: no street, person or account number.")
    path = os.fspath(path)
    if not os.path.isfile(path):
        raise PrivateFileRefused("no such file.")
    geo = _geo(state)
    read_at = now_utc()
    try:
        if kind == "bills":
            df, rules, summary = _bills(path, label, geo, read_at)
            shape = "series"
        elif kind == "meter":
            df, rules, summary = _meter(path, label, geo, read_at, tz, ambiguous)
            shape = "series"
        elif kind == "terms":
            df, rules, summary = _terms(path, label, geo, read_at, start)
            shape = "series"
        elif kind == "statements":
            df, rules, summary = _statements(path, label, geo, read_at, tz, ambiguous)
            shape = "series"
        else:
            df, shape, rules, summary = _standard(path, read_at)
    except ownfile.ERWFileUnreadable as exc:
        raise PrivateFileRefused(f"the file cannot be read: {exc}")
    if shape == "series":
        if not geo and "geo" in df.columns and (df["geo"] == "").all():
            df = df.drop(columns=["geo"])
        cols = list(df.columns)
        df = df[[c for c in SERIES_ORDER if c in cols] + [c for c in cols if c not in SERIES_ORDER]]
    table = f"private_{label}_{kind if kind != 'standard' else shape}"
    if len(table) > ownfile.NAME_MAX:
        raise PrivateFileRefused(f"the table's name {table} is over {ownfile.NAME_MAX} characters: shorten the label.")
    out = ws.private / f"{table}.csv"
    if out.exists() and not replace:
        raise PrivateFileRefused(f"the workspace already holds {table}. To type it again from this file, pass "
                                 "replace=True (--replace).")
    header = [
        f"# PRIVATE. A reader's own rows, typed on this machine by erw.private ({STANDARD}, shape: {shape}).",
        f"# License: {LICENSE}. Not ERW data. Keep this file out of any repository, upload or message.",
        f"# Kind: {kind}. Read: {read_at}. The name and the folder of the reader's file are not recorded; its "
        f"SHA-256 is {_sha256(path)}.",
    ] + [f"# {r}" for r in rules] + ([MADE_UP_LINE] if _says_made_up(path) else [])
    tmp = ws.private / f"{table}.csv.part"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(header) + "\n")
        df.to_csv(f, index=False, lineterminator="\n")
    os.replace(tmp, out)
    report = shapes.check(out)
    if not report["fits"]:  # a fault of this module, not of the reader's file: leave nothing half typed behind
        os.remove(out)
        raise PrivateFileRefused(f"the typed table did not pass its own check and was not kept:\n{report}", report)
    ws.log("add", table, shape, len(df), f"kind {kind}")
    return {"table": table, "shape": shape, "rows": int(len(df)), "path": str(out), "summary": summary,
            "report": report}
