"""Research answer: where US crude oil imports came from in a month (the one named, else the latest held), and one country's share among them.

Chain 840 (part D2, the twenty's o02 and o06; the sixty's i07 had been refused because the planner reads only the live
set). EIA's monthly imports of crude oil by country of origin, as the warehouse holds them (eia_crude_imports_by_country,
thousand barrels a day, each month's average): the latest month in which the US total (series MCRIMUS2) is held, each
country's figure that month, ranked, and the same month a year before for the total and for the country the question
names (Canada when it names none). Country names are those of the table's own header ("U.S. Imports from <country> of
Crude Oil"); its groups (OPEC, non-OPEC and Persian Gulf countries) are not counted as countries. A country with no row
that month is not filled: it is not in the ranking, and a question about it is not answered.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, in_dir_of, named_month, read_table, table_line

NAME = "crude_imports_month"
TITLE = "WHERE US CRUDE IMPORTS CAME FROM"
ASKS = "Which countries sent the most crude oil to the United States in a month (the one named, else the latest held), and how much came from Canada (or the country named)?"
MATCH = [("crude",), ("import", " sent ", "came from", "country of origin", "countries of origin")]
PLACES = {"canada", "mexico"}
COVERS = set()
TAKES_QUESTION = True      # the country named in the question is the one reported beside the ranking (engine.answer)
ANY_MONTH = True           # chain 840 (D2): a month named with its year; a year alone is not read (it would need each month's rows)
TABLES = ["eia_crude_imports_by_country"]
TOTAL = "eia:MCRIMUS2"
CANADA = "eia:MCRIMUSCA2"
GROUPS = ("OPEC", "Persian Gulf", "Countries")
CSV_NAME = "erw_2026_research_crude_imports_month.csv"


def names(in_dir=None):
    """{entity: country} from the table's header line "Series: <id> = U.S. Imports from <country> of Crude Oil (...)"."""
    lines = []
    with open(os.path.join(in_dir_of(in_dir), TABLES[0] + ".csv"), encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            lines.append(line[1:].strip())
    head = " ".join(lines)
    out = {}
    for sid, country in re.findall(r"(\S+) = U\.S\. Imports from (.+?) of Crude Oil", head):
        if not any(g in country for g in GROUPS):
            out["eia:" + sid.strip()] = country.strip()
    return out


def named_in(question, who):
    """The entity of the country the question names (the longest name matched whole, its brackets dropped), or Canada."""
    w = " " + re.sub(r"[^a-z ]+", " ", (question or "").lower()) + " "
    w = re.sub(r"\s+", " ", w)
    best = None
    for ent, country in who.items():
        plain = re.sub(r"\s+", " ", re.sub(r"\(.*?\)", "", country).lower()).strip()
        if plain and f" {plain} " in w and (best is None or len(plain) > len(best[1])):
            best = (ent, plain)
    return best[0] if best else CANADA


def compute(in_dir=None, question=None):
    who = names(in_dir)
    if CANADA not in who:
        raise NoData("the table's header does not name Canada's series")
    focus = named_in(question, who)
    d = read_table("eia_crude_imports_by_country", in_dir, keep=lambda c: c["variable"] == "imports")
    tot = d[d["entity"] == TOTAL]
    if tot.empty:
        raise NoData("no rows of the US total")
    asked = named_month(question)
    month = asked or max(tot["ts_utc"].str[:7])
    if asked and asked not in set(tot["ts_utc"].str[:7]):
        raise NoData(f"the US total of crude imports for {pd.Period(asked, 'M').strftime('%B %Y')} is not held")
    before = str(pd.Period(month, "M") - 12)
    rows = []
    for m, role in ((month, "latest"), (before, "year_before")):
        g = d[d["ts_utc"].str[:7] == m]
        t = g[g["entity"] == TOTAL]
        rows.append({"role": role, "month": m, "entity": TOTAL, "country": "all countries (US total)", "named": 0,
                     "kbbl_d": float(t["value"].iloc[0]) if len(t) else None, "table": TABLES[0], "read": t["retrieved_at"].iloc[0] if len(t) else None})
        for _, r in g[g["entity"].isin(list(who))].iterrows():
            if role == "latest" or r["entity"] == focus:
                rows.append({"role": role, "month": m, "entity": r["entity"], "country": who[r["entity"]], "named": int(r["entity"] == focus),
                             "kbbl_d": float(r["value"]), "table": TABLES[0], "read": r["retrieved_at"]})
    if not any(r["named"] and r["role"] == "latest" for r in rows):
        raise NoData(f"{who[focus]} has no figure in {month}" + ("" if asked else ", the latest month held"))
    asks = ASKS if focus == CANADA else ASKS.replace("Canada (or the country named)", who[focus])
    if asked:
        asks = asks.replace("a month (the one named, else the latest held)", pd.Period(asked, "M").strftime("%B %Y"))
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "asks": asks}


def numbers(rows):
    lat = [r for r in rows if r["role"] == "latest" and r["entity"] != TOTAL and r["kbbl_d"] is not None]
    lat.sort(key=lambda r: -r["kbbl_d"])
    total = next(r for r in rows if r["role"] == "latest" and r["entity"] == TOTAL)
    tb = next(r for r in rows if r["role"] == "year_before" and r["entity"] == TOTAL)
    nm = next(r for r in lat if r["named"])
    nb = next((r for r in rows if r["role"] == "year_before" and r["named"]), None)
    out = {"month": total["month"], "total_kbbl_d": total["kbbl_d"], "year_before_month": tb["month"], "total_year_before_kbbl_d": tb["kbbl_d"],
           "countries": len(lat), "named_country": nm["country"], "named_rank": lat.index(nm) + 1, "named_kbbl_d": nm["kbbl_d"],
           "named_year_before_kbbl_d": nb["kbbl_d"] if nb else None}
    out["named_share_pct"] = round(nm["kbbl_d"] / total["kbbl_d"] * 100, 2) if total["kbbl_d"] else None
    for i, r in enumerate(lat[:3], 1):
        out[f"top{i}_country"], out[f"top{i}_kbbl_d"] = r["country"], r["kbbl_d"]
        out[f"top{i}_share_pct"] = round(r["kbbl_d"] / total["kbbl_d"] * 100, 2)
    return out


def card(rows, meta, n):
    if n["total_kbbl_d"] is None or "top3_country" not in n:
        raise NoData("the latest month holds no US total, or fewer than three countries")
    mname = pd.Period(n["month"], "M").strftime("%B %Y")
    top = ", ".join(f"{n[f'top{i}_country']} {fmt(n[f'top{i}_kbbl_d'], 0)} ({fmt(n[f'top{i}_share_pct'], 1)}%)" for i in (1, 2, 3))
    c = n["named_country"]
    sub = (f"In {mname} the United States imported {fmt(n['total_kbbl_d'], 0)} thousand barrels a day of crude oil; the most came from {top}. "
           f"{c} sent {fmt(n['named_kbbl_d'], 0)} thousand barrels a day, {fmt(n['named_share_pct'], 1)}% of the total, "
           f"ranked {n['named_rank']} of {n['countries']} countries")
    yb = pd.Period(n["year_before_month"], "M").strftime("%B %Y")
    why = (f"EIA's crude oil imports by country of origin, each month's average in thousand barrels a day: the US total (MCRIMUS2) of {mname} and "
           f"{n['countries']} countries with a figure that month, ranked. A year before, in {yb}: the total "
           f"{fmt(n['total_year_before_kbbl_d'], 0) if n['total_year_before_kbbl_d'] is not None else 'not held'}, {c} "
           f"{fmt(n['named_year_before_kbbl_d'], 0) if n['named_year_before_kbbl_d'] is not None else 'not held'}. The groups of the table "
           "(OPEC, non-OPEC and Persian Gulf countries) are not counted as countries.")
    lat = sorted([r for r in rows if r["role"] == "latest" and r["entity"] != TOTAL], key=lambda r: -r["kbbl_d"])[:10]
    chart = {"kind": "bars_free", "x": [r["country"] for r in lat], "x_label": f"Country of origin, {mname} (the ten largest)",
             "series": [{"name": "Crude oil imports, thousand barrels a day", "type": "bar", "unit": "kbbl/d", "values": [r["kbbl_d"] for r in lat]}],
             "y_left_label": "thousand barrels a day", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("US crude imports", yb, f"{fmt(n['total_year_before_kbbl_d'], 0)} kbbl/d" if n["total_year_before_kbbl_d"] is not None else "not held",
                                 mname, f"{fmt(n['total_kbbl_d'], 0)} kbbl/d"),
                         callout(f"From {c}", yb, f"{fmt(n['named_year_before_kbbl_d'], 0)} kbbl/d" if n["named_year_before_kbbl_d"] is not None else "not held",
                                 mname, f"{fmt(n['named_kbbl_d'], 0)} kbbl/d")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, crude_imports_month). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
lat = d[d["role"] == "latest"]
total = lat.loc[lat["entity"] == "%s", "kbbl_d"].iloc[0]
c = lat[lat["entity"] != "%s"].sort_values("kbbl_d", ascending=False)
named = lat.loc[lat["named"] == 1, "kbbl_d"].iloc[0]
print("total_kbbl_d=%%.3f" %% total)
print("named_kbbl_d=%%.3f" %% named)
print("named_share_pct=%%.2f" %% (named / total * 100))
for i in range(3):
    print("top%%d_kbbl_d=%%.3f" %% (i + 1, c["kbbl_d"].iloc[i]))
    print("top%%d_share_pct=%%.2f" %% (i + 1, c["kbbl_d"].iloc[i] / total * 100))
''' % (CSV_NAME, TOTAL, TOTAL)


def stata(nhead):
    return do_file([
        "* ERW Research, crude_imports_month: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring kbbl_d named, replace force",
        'keep if role == "latest"',
        f'summarize kbbl_d if entity == "{TOTAL}"',
        "scalar total = r(mean)",
        "summarize kbbl_d if named == 1",
        "scalar named_c = r(mean)",
        'display "total_kbbl_d=" %12.3f total',
        'display "named_kbbl_d=" %12.3f named_c',
        'display "named_share_pct=" %9.2f named_c / total * 100',
        f'drop if entity == "{TOTAL}"',
        "gsort -kbbl_d",
        "forvalues i = 1/3 {",
        '    display "top`i\'_kbbl_d=" %12.3f kbbl_d[`i\']',
        "}",
    ])


SOURCE_PATH = os.path.abspath(__file__)
