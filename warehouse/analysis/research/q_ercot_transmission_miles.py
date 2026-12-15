"""Research answer: how many miles of transmission circuit ERCOT's transmission owners put into service in a year, new and rebuilt, by voltage.

Chain 910 (session 23137, the thirteenth thirty's of03, a data center developer's "How many miles of new transmission line did ERCOT
energize in 2025?", given no answer). ERCOT's Transmission Project and Information Tracking workbook (TPIT, the public edition without
costs), as the warehouse holds it (ercot_transmission_projects): one row a project phase, with ERCOT's actual in-service date where it gives
one (ERCOT's 9999-01-01 is no date), the new circuit miles and the rebuilt or upgraded circuit miles, and the service level in kV. A phase
is counted in a year when its actual in-service date falls in it; a cancelled phase is not counted. The miles are circuit miles as the
transmission owners report them: a line built with two circuits counts each. The table is one edition of the workbook, replaced whole by
each run; its completed phases begin on a day of its own (25 May 2023 when the table was written), so a year that begins before the earliest
actual date held is refused by name, and the current year is not over. A phase the workbook no longer lists is not counted. The rows of a
machine without the table are not read: the engine refuses with the table's name.
"""

import datetime as dt
import os
import re

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "ercot_transmission_miles"
TITLE = "TRANSMISSION CIRCUIT MILES ERCOT PUT INTO SERVICE"
ASKS = ("How many miles of new (and rebuilt or upgraded) transmission circuit did ERCOT's transmission owners put into service in a year, by "
        "voltage (ERCOT's Transmission Project and Information Tracking workbook, actual in-service dates)?")
EXAMPLE = "How many miles of new transmission line did ERCOT energize in 2025?"
MATCH = [("transmission", "circuit", "power line", "power lines", " line "), (" mile", "miles"), ("ercot", "texas")]
AVOID = ("planned", "proposed", "future", "will be", "expected", "forecast", "cost", "price", "dollar", "usd", "spend", "queue", "congestion",
         "outage", "county", "counties", "which owner", "which utility", "by owner", "by utility", "each year", "by year", "per year", "since ")
PLACES = {"ercot", "texas"}
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["ercot_transmission_projects"]
NO_DATE = "9999-01-01"
CSV_NAME = "erw_2026_research_ercot_transmission_miles.csv"


def _num(x):
    s = str(x).strip()
    return float(s) if s and s.lower() != "nan" else None


def compute(in_dir=None, question=None):
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", question or "")))
    if len(years) > 1:
        raise NoData(f"the question names {' and '.join(years)}; this answer reads one year, asked one year at a time")
    d = read_table("ercot_transmission_projects", in_dir)
    if d.empty:
        raise NoData("no rows of ERCOT's transmission projects")
    actual = d[(d["x_actual_in_service"].astype(str).str[:10] != NO_DATE) & (d["x_actual_in_service"].astype(str).str.strip() != "")]
    if actual.empty:
        raise NoData("no project phase in the table carries an actual in-service date")
    first = min(actual["x_actual_in_service"].astype(str).str[:10])
    this_year = dt.datetime.now(dt.timezone.utc).year
    if years:
        year, kind = years[0], "the year named"
    else:
        year, kind = str(this_year - 1), "no year was named: the latest whole year"
    if int(year) >= this_year:
        raise NoData(f"{year} is not over; this answer reads a whole past year")
    if f"{year}-01-01" < first:
        raise NoData(f"the workbook held lists actual in-service dates from {first}, so {year} is not whole in it")
    g = actual[actual["x_actual_in_service"].astype(str).str[:4] == year]
    cancelled = int((g["status"].astype(str).str.lower() == "cancelled").sum())
    g = g[g["status"].astype(str).str.lower() != "cancelled"]
    if g.empty:
        raise NoData(f"no project phase of the workbook held went into service in {year}")
    rows = [{"event_id": r["event_id"], "project": r["x_project_number"], "phase": r["x_phase"], "owner": r["x_owner"], "title": r["x_title"],
             "kv": _num(r["x_kv"]), "new_circuit_miles": _num(r["x_new_circuit_miles"]) or 0.0,
             "upgraded_circuit_miles": _num(r["x_upgraded_circuit_miles"]) or 0.0, "actual_in_service": str(r["x_actual_in_service"])[:10],
             "sheet": r["x_sheet"], "workbook": r["source_url"], "table": TABLES[0], "read": r["retrieved_at"]}
            for _, r in g.sort_values(["x_actual_in_service", "event_id"]).iterrows()]
    book = sorted(set(d["source_url"].astype(str)))
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "year": year, "kind": kind, "first": first, "cancelled": cancelled,
                  "workbook": book[-1].rsplit("/", 1)[-1] if book else "",
                  "asks": f"How many miles of new (and rebuilt or upgraded) transmission circuit did ERCOT's transmission owners put into service in "
                          f"{year}, by voltage? ({kind})"}


def numbers(rows):
    out = {"phases": len(rows), "phases_with_new_miles": sum(1 for r in rows if r["new_circuit_miles"] > 0),
           "new_miles": round(sum(r["new_circuit_miles"] for r in rows), 6), "upgraded_miles": round(sum(r["upgraded_circuit_miles"] for r in rows), 6)}
    for kv in sorted({r["kv"] for r in rows if r["kv"] is not None}, reverse=True):
        out[f"new_miles_{int(kv)}kv"] = round(sum(r["new_circuit_miles"] for r in rows if r["kv"] == kv), 6)
    return out


def card(rows, meta, n):
    year = meta["year"]
    kvs = sorted((int(k[len("new_miles_"):-2]), v) for k, v in n.items() if k.startswith("new_miles_") and k.endswith("kv"))
    by_kv = ", ".join(f"{kv} kV {fmt(v, 1)}" for kv, v in sorted(kvs, reverse=True) if v > 0)
    sub = (f"In {year}, ERCOT's transmission owners put {fmt(n['new_miles'], 1)} miles of new transmission circuit into service, in "
           f"{fmt(n['phases_with_new_miles'], 0)} of the {fmt(n['phases'], 0)} project phases that went into service that year, and rebuilt or "
           f"upgraded {fmt(n['upgraded_miles'], 1)} miles" + (f"; new miles by voltage: {by_kv}" if by_kv else ""))
    why = ("ERCOT's Transmission Project and Information Tracking workbook (TPIT, public edition without costs; ercot_transmission_projects, "
           f"the workbook {meta['workbook']}): a project phase is counted in {year} ({meta['kind']}) when ERCOT's actual in-service date falls "
           "in it (ERCOT's 9999-01-01 is no date); cancelled phases are left out"
           + (f" ({fmt(meta['cancelled'], 0)} carried a date in {year})" if meta["cancelled"] else "")
           + ". The miles are circuit miles as the transmission owners report them (Trans Circuit Miles New and Rebuilt): a line built with two "
           f"circuits counts each. The workbook held lists actual in-service dates from {meta['first']}; it is one edition, and a phase it no "
           "longer lists is not counted.")
    months = sorted({r["actual_in_service"][:7] for r in rows})
    chart = {"kind": "bars_free", "x": months, "x_label": f"Month of {year}, by actual in-service date",
             "series": [{"name": "New circuit miles put into service", "type": "bar", "unit": "miles",
                         "values": [round(sum(r["new_circuit_miles"] for r in rows if r["actual_in_service"][:7] == m), 1) for m in months]}],
             "y_left_label": "circuit miles", "decimals": 1}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"ERCOT transmission put into service, {year}", "new circuit miles", fmt(n["new_miles"], 1),
                                 "rebuilt or upgraded", fmt(n["upgraded_miles"], 1))]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, ercot_transmission_miles). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
print("phases=%%d" %% len(d))
print("phases_with_new_miles=%%d" %% (d["new_circuit_miles"] > 0).sum())
print("new_miles=%%.4f" %% d["new_circuit_miles"].sum())
print("upgraded_miles=%%.4f" %% d["upgraded_circuit_miles"].sum())
for kv, g in d.dropna(subset=["kv"]).groupby("kv"):
    print("new_miles_%%dkv=%%.4f" %% (int(kv), g["new_circuit_miles"].sum()))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, ercot_transmission_miles: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring kv new_circuit_miles upgraded_circuit_miles, replace force",
        "gen byte with_new = new_circuit_miles > 0",
        "preserve",
        "collapse (count) phases=new_circuit_miles (sum) phases_with_new_miles=with_new new_miles=new_circuit_miles upgraded_miles=upgraded_circuit_miles",
        "list, noobs",
        "restore",
        "collapse (sum) new_miles=new_circuit_miles, by(kv)",
        "list, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)
