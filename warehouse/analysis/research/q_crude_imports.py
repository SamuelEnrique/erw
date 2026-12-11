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
ASKS = "Which countries sent the most crude oil to the United States in a month or a year (the one named, else the latest month held), and how much came from Canada (or the country named)?"
MATCH = [("crude",), ("import", " sent ", "came from", "country of origin", "countries of origin")]
PLACES = {"canada", "mexico"}
COVERS = set()
TAKES_QUESTION = True      # the country named in the question is the one reported beside the ranking (engine.answer)
ANY_MONTH = True           # chain 840 (D2): a month named with its year
ANY_YEAR = True            # or a year alone (the sixty's i07): each month's rows, the year's barrels a day weighted by the months' days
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
    if focus == CANADA and " canada" not in (question or "").lower():
        # chain 840 (window 2's row BW62): a country named that the table does not list is not answered as Canada
        for m_ in re.finditer(r"\bfrom ((?:the )?[A-Z][a-z]+(?: [A-Z][a-z]+)*)", question or ""):
            name = m_.group(1)
            if name.lower() not in ("the united states", "united states", "the us", "eia") and not re.fullmatch(
                    r"(January|February|March|April|May|June|July|August|September|October|November|December)", name):
                raise NoData(f"{name} is not among the countries EIA's table lists as sending crude oil to the United States")
    d = read_table("eia_crude_imports_by_country", in_dir, keep=lambda c: c["variable"] == "imports")
    tot = d[d["entity"] == TOTAL]
    if tot.empty:
        raise NoData("no rows of the US total")
    asked = named_month(question)
    held = set(tot["ts_utc"].str[:7])
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", question or "")))
    if asked:
        months, label = [asked], pd.Period(asked, "M").strftime("%B %Y")
        if asked not in held:
            raise NoData(f"the US total of crude imports for {label} is not held")
    elif years:      # chain 840 (D2): a year alone, every one of its months held for the US total
        if len(years) > 1:
            raise NoData("the question names more than one year; this answer reads one")
        months, label = [f"{years[0]}-{k:02d}" for k in range(1, 13)], years[0]
        if not set(months) <= held:
            raise NoData(f"the US total of crude imports is not held for every month of {label}")
    else:
        months = [max(held)]
        label = pd.Period(months[0], "M").strftime("%B %Y")
    before = [str(pd.Period(m, "M") - 12) for m in months]
    rows = []
    for ms, role in ((months, "latest"), (before, "year_before")):
        for m in ms:
            g = d[d["ts_utc"].str[:7] == m]
            t = g[g["entity"] == TOTAL]
            days = pd.Period(m, "M").days_in_month
            rows.append({"role": role, "month": m, "days": days, "entity": TOTAL, "country": "all countries (US total)", "named": 0,
                         "kbbl_d": float(t["value"].iloc[0]) if len(t) else None, "table": TABLES[0], "read": t["retrieved_at"].iloc[0] if len(t) else None})
            for _, r in g[g["entity"].isin(list(who))].iterrows():
                if role == "latest" or r["entity"] == focus:
                    rows.append({"role": role, "month": m, "days": days, "entity": r["entity"], "country": who[r["entity"]], "named": int(r["entity"] == focus),
                                 "kbbl_d": float(r["value"]), "table": TABLES[0], "read": r["retrieved_at"]})
    if sum(1 for r in rows if r["named"] and r["role"] == "latest") < len(months):
        where = f"every month of {label}" if len(months) > 1 else months[0]
        raise NoData(f"{who[focus]} has no figure in {where}" + ("" if asked or years else ", the latest month held"))
    asks = ASKS if focus == CANADA else ASKS.replace("Canada (or the country named)", who[focus])
    if asked or years:
        asks = asks.replace("a month or a year (the one named, else the latest month held)", label)
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "asks": asks, "label": label, "months": len(months)}


def period(rows, role):
    """{entity: (country, named, kbbl_d)} for a role: each entity held in every month the US total is held in that role,
    the months' barrels a day weighted by their days (one month: its own figure). Others are left out, not filled."""
    rs = [r for r in rows if r["role"] == role and r["kbbl_d"] is not None]
    need = {r["month"] for r in rs if r["entity"] == TOTAL}
    out = {}
    for e in {r["entity"] for r in rs}:
        g = [r for r in rs if r["entity"] == e]
        if {r["month"] for r in g} == need and need:
            out[e] = (g[0]["country"], g[0]["named"], sum(r["kbbl_d"] * r["days"] for r in g) / sum(r["days"] for r in g))
    return out


def numbers(rows):
    a, b = period(rows, "latest"), period(rows, "year_before")
    ms = sorted({r["month"] for r in rows if r["role"] == "latest"})
    bs = sorted({r["month"] for r in rows if r["role"] == "year_before"})
    # chain 840 (window 2's row BW67): the order is the figure, then the country's name, so a run gives one order; a country level with
    # others takes the place of the first of them, and the others level with it are counted
    lat = sorted(((e, v) for e, v in a.items() if e != TOTAL), key=lambda x: (-x[1][2], x[1][0]))
    total = a[TOTAL][2]
    nm = next(x for x in lat if x[1][1])
    nb = next((v for e, v in b.items() if v[1]), None)
    out = {"month": ms[0] if len(ms) == 1 else ms[0][:4], "months": len(ms), "total_kbbl_d": round(total, 6),
           "year_before_month": bs[0] if len(bs) == 1 else bs[0][:4], "total_year_before_kbbl_d": round(b[TOTAL][2], 6) if TOTAL in b else None,
           "countries": len(lat), "named_country": nm[1][0], "named_rank": 1 + sum(1 for x in lat if x[1][2] > nm[1][2]),
           "named_level_with": sum(1 for x in lat if x[1][2] == nm[1][2] and x is not nm), "named_kbbl_d": round(nm[1][2], 6),
           "named_year_before_kbbl_d": round(nb[2], 6) if nb else None,
           "countries_not_every_month": len({r["entity"] for r in rows if r["role"] == "latest"} - set(a))}
    out["named_share_pct"] = round(nm[1][2] / total * 100, 6) if total else None
    for i, (e, v) in enumerate(lat[:3], 1):
        out[f"top{i}_country"], out[f"top{i}_kbbl_d"] = v[0], round(v[2], 6)
        out[f"top{i}_share_pct"] = round(v[2] / total * 100, 6)
    return out


def card(rows, meta, n):
    if n["total_kbbl_d"] is None or "top3_country" not in n:
        raise NoData("the period holds no US total, or fewer than three countries")
    whole_year = n["months"] > 1
    mname = n["month"] if whole_year else pd.Period(n["month"], "M").strftime("%B %Y")
    top = ", ".join(f"{n[f'top{i}_country']} {fmt(n[f'top{i}_kbbl_d'], 0)} ({fmt(n[f'top{i}_share_pct'], 1)}%)" for i in (1, 2, 3))
    c = n["named_country"]
    sub = (f"In {mname} the United States imported {fmt(n['total_kbbl_d'], 0)} thousand barrels a day of crude oil; the most came from {top}. "
           f"{c} sent {fmt(n['named_kbbl_d'], 0)} thousand barrels a day, {fmt(n['named_share_pct'], 1)}% of the total, "
           f"ranked {n['named_rank']} of {n['countries']} countries"
           + (f", level with {n['named_level_with']} other{'s' if n['named_level_with'] != 1 else ''}" if n.get("named_level_with") else ""))
    yb = n["year_before_month"] if whole_year else pd.Period(n["year_before_month"], "M").strftime("%B %Y")
    span = (f"as the year's average (each month's barrels a day weighted by its days), and the {n['countries']} countries held in every month of "
            f"{mname}, ranked" + (f" ({n['countries_not_every_month']} with a figure in only some months are left out, not filled)"
                                  if n["countries_not_every_month"] else "")
            if whole_year else f"and {n['countries']} countries with a figure that month, ranked")
    why = (f"EIA's crude oil imports by country of origin, each month's average in thousand barrels a day: the US total (MCRIMUS2) of {mname} "
           f"{span}. A year before, in {yb}: the total "
           f"{fmt(n['total_year_before_kbbl_d'], 0) if n['total_year_before_kbbl_d'] is not None else 'not held'}, {c} "
           f"{fmt(n['named_year_before_kbbl_d'], 0) if n['named_year_before_kbbl_d'] is not None else 'not held'}. The groups of the table "
           "(OPEC, non-OPEC and Persian Gulf countries) are not counted as countries.")
    lat = sorted([(v[0], v[2]) for e, v in period(rows, "latest").items() if e != TOTAL], key=lambda x: -x[1])[:10]
    chart = {"kind": "bars_free", "x": [c_ for c_, _ in lat], "x_label": f"Country of origin, {mname} (the ten largest)",
             "series": [{"name": "Crude oil imports, thousand barrels a day", "type": "bar", "unit": "kbbl/d", "values": [round(v, 1) for _, v in lat]}],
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
lat = d[(d["role"] == "latest") & d["kbbl_d"].notna()].copy()
need = lat.loc[lat["entity"] == "%s", "month"].nunique()
lat = lat[lat.groupby("entity")["month"].transform("nunique") == need]      # held in every month of the period
lat["kd"] = lat["kbbl_d"] * lat["days"]
g = lat.groupby("entity").agg(kd=("kd", "sum"), days=("days", "sum"), named=("named", "max"))
g["avg"] = g["kd"] / g["days"]      # one month: its own figure; a year: weighted by the months' days
total = g.loc["%s", "avg"]
c = g.drop(index="%s").sort_values("avg", ascending=False)
named = g.loc[g["named"] == 1, "avg"].iloc[0]
print("total_kbbl_d=%%.3f" %% total)
print("named_kbbl_d=%%.3f" %% named)
print("named_share_pct=%%.6f" %% (named / total * 100))
for i in range(3):
    print("top%%d_kbbl_d=%%.3f" %% (i + 1, c["avg"].iloc[i]))
    print("top%%d_share_pct=%%.6f" %% (i + 1, c["avg"].iloc[i] / total * 100))
''' % (CSV_NAME, TOTAL, TOTAL, TOTAL)


def stata(nhead):
    return do_file([
        "* ERW Research, crude_imports_month: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring kbbl_d named days, replace force",
        'keep if role == "latest" & !missing(kbbl_d)',
        "bysort entity: generate nm = _N",
        f'summarize nm if entity == "{TOTAL}"',
        "keep if nm == r(mean)",
        "generate kd = kbbl_d * days",
        "collapse (sum) kd days (max) named, by(entity)",
        "generate kbbl_d = kd / days",
        f'summarize kbbl_d if entity == "{TOTAL}"',
        "scalar total = r(mean)",
        "summarize kbbl_d if named == 1",
        "scalar named_c = r(mean)",
        'display "total_kbbl_d=" %12.3f total',
        'display "named_kbbl_d=" %12.3f named_c',
        'display "named_share_pct=" %9.6f named_c / total * 100',
        f'drop if entity == "{TOTAL}"',
        "gsort -kbbl_d",
        "forvalues i = 1/3 {",
        '    display "top`i\'_kbbl_d=" %12.3f kbbl_d[`i\']',
        "}",
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's rows BW37 and BW39): one word turned; BW39: the most, not the least
AVOID = tuple(globals().get("AVOID", ())) + ("least", "fewest", "smallest", "lowest")


# chain 840 (window 2's row BW53, p03: imports into a district are not held; the card gives the US by origin)
AVOID = tuple(globals().get("AVOID", ())) + ("padd", "gulf coast", "east coast", "west coast", "midwest", "rocky mountain", "into the", "by port", "which port", "refiner")

