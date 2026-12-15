"""Research answer: the planning reserve margin of ERCOT's latest Capacity, Demand and Reserves report held.

Chain 840 (part D2, the sixty's c11, refused until now). ERCOT's Capacity, Demand and Reserves report (CDR), as the
warehouse holds it (ercot_cdr_reserve_margins): for each season of the years the report covers, at the peak load hour and
at the peak net load hour, the firm peak load, the total capacity counted and ERCOT's reserve margin, (total capacity less
firm peak load) over firm peak load. The report read is the latest posted that the warehouse holds (its posting date is
said; ERCOT may have posted a later one). The season is the one named, else summer; a year of the report's span may be
named. The margins of later years are ERCOT's own projections in that report, shown as it prints them.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "ercot_reserve_margin"
TITLE = "ERCOT'S PLANNING RESERVE MARGIN, AS ITS REPORT PRINTS IT"
ASKS = "What planning reserve margin does ERCOT's latest Capacity, Demand and Reserves report held give, season by season (summer unless another is named)?"
MATCH = [("reserve margin", "planning reserve", "capacity, demand and reserves", "capacity demand and reserves", " cdr "), ("ercot", "texas")]
AVOID = ("price", "cost", "carbon", "battery earn", "queue")
PUBLISHED_AHEAD = True      # chain 840 (BW32): the report publishes margins for coming seasons; a year to come within its span is answered
PLACES = {"ercot", "texas"}
COVERS = {"demand", "capacity", "reserve"}      # chain 840 (BW32): the words of the report's own name
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["ercot_cdr_reserve_margins"]
SEASONS = ("summer", "winter", "spring", "fall")
CSV_NAME = "erw_2026_research_ercot_reserve_margin.csv"


def compute(in_dir=None, question=None):
    q = " " + re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower()).replace("autumn", "fall") + " "
    named = [s for s in SEASONS if f" {s} " in q]
    if len(named) > 1:
        raise NoData("the question names more than one season; this answer reads one")
    season = named[0] if named else "summer"
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one, or every year of the report")
    d = read_table("ercot_cdr_reserve_margins", in_dir,
                   keep=lambda c: c["variable"].isin(["reserve_margin", "firm_peak_load", "total_capacity"]))
    if d.empty:
        raise NoData("no rows of the report")
    vintage = d["vintage"].max()
    d = d[(d["vintage"] == vintage) & d["entity"].str.startswith(f"ercot_cdr:{season}:")]
    if years:
        d = d[d["ts_utc"].str[:4] == years[0]]
        if d.empty:
            raise NoData(f"the latest report held (posted {vintage[:10]}) does not cover {season} {years[0]}")
    rows = []
    for (ent, ts), g in d.groupby(["entity", "ts_utc"]):
        v = dict(zip(g["variable"], g["value"].astype(float)))
        if len(v) < 3:
            continue
        rows.append({"season": season, "hour": ent.split(":")[2], "season_start": ts[:10], "label": g["node"].iloc[0],
                     "firm_peak_load_mw": round(v["firm_peak_load"], 3), "total_capacity_mw": round(v["total_capacity"], 3),
                     "reserve_margin_pct": round(v["reserve_margin"], 4), "report": g["x_report"].iloc[0], "posted": vintage[:10],
                     "table": TABLES[0], "read": g["retrieved_at"].iloc[0]})
    rows.sort(key=lambda r: (r["hour"], r["season_start"]))
    if not any(r["hour"] == "peak_load" for r in rows):
        raise NoData(f"the report held gives no {season} margin at the peak load hour")
    span = years[0] if years else f"each year the report covers"
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "season": season, "posted": vintage[:10], "report": rows[0]["report"],
                  "asks": f"What planning reserve margin does ERCOT's latest Capacity, Demand and Reserves report held give for {season}, {span}?"}


def numbers(rows):
    pl = [r for r in rows if r["hour"] == "peak_load"]
    nl = [r for r in rows if r["hour"] == "peak_net_load"]
    out = {"seasons": len(pl), "first_season": pl[0]["season_start"], "first_margin_pct": round(pl[0]["reserve_margin_pct"], 4),
           "first_firm_load_mw": round(pl[0]["firm_peak_load_mw"], 3), "first_capacity_mw": round(pl[0]["total_capacity_mw"], 3),      # chain 840 (BW65): kept as the table gives them, rounded once when printed
           "last_season": pl[-1]["season_start"], "last_margin_pct": round(pl[-1]["reserve_margin_pct"], 4),
           "recomputed_first_margin_pct": round((pl[0]["total_capacity_mw"] - pl[0]["firm_peak_load_mw"]) / pl[0]["firm_peak_load_mw"] * 100, 6)}
    if nl:
        out["first_net_margin_pct"] = round(nl[0]["reserve_margin_pct"], 4)      # chain 840 (BW52): four places, so one rounding when printed
        out["last_net_margin_pct"] = round(nl[-1]["reserve_margin_pct"], 4)
    return out


def card(rows, meta, n):
    pl = [r for r in rows if r["hour"] == "peak_load"]
    posted = pd.Timestamp(meta["posted"]).strftime("%d %B %Y").lstrip("0")
    first = pl[0]["label"].split(",")[0].lower()
    last = pl[-1]["label"].split(",")[0].lower()
    sub = (f"ERCOT's Capacity, Demand and Reserves report posted {posted}, the latest the warehouse holds, gives a planning reserve margin of "
           f"{fmt(n['first_margin_pct'], 1)}% for {first} at the peak load hour ({fmt(n['first_capacity_mw'], 0)} MW counted against a firm peak load of "
           f"{fmt(n['first_firm_load_mw'], 0)} MW)")
    if n["seasons"] > 1:
        sub += f", and {fmt(n['last_margin_pct'], 1)}% for {last}"
    if "first_net_margin_pct" in n:
        sub += f"; at the peak net load hour, {fmt(n['first_net_margin_pct'], 1)}%" + (f" and {fmt(n['last_net_margin_pct'], 1)}%" if n["seasons"] > 1 else "")
    why = (f"ERCOT's report ({meta['report']}), its Seasonal Summary as the warehouse holds it: the reserve margin is ERCOT's, total capacity less "
           f"firm peak load, over firm peak load (recomputed from the two rows: {fmt(n['recomputed_first_margin_pct'], 1)}% for {first}). The margins of "
           "later years are ERCOT's projections in that report, as it prints them; a later report may give others. The peak net load hour is the hour "
           "of the highest load less wind and solar.")
    chart = {"kind": "bars_free", "x": [r["label"].split(",")[0] for r in pl], "x_label": f"Season, ERCOT's report posted {posted}",
             "series": [{"name": "Reserve margin at the peak load hour, %", "type": "bar", "unit": "%", "values": [round(r["reserve_margin_pct"], 1) for r in pl]}],
             "y_left_label": "%", "decimals": 1}
    nl = [r for r in rows if r["hour"] == "peak_net_load"]
    if len(nl) == len(pl):
        chart["series"].append({"name": "Reserve margin at the peak net load hour, %", "type": "bar", "unit": "%", "values": [round(r["reserve_margin_pct"], 1) for r in nl]})
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("ERCOT reserve margin", first, f"{fmt(n['first_margin_pct'], 1)}%", last, f"{fmt(n['last_margin_pct'], 1)}%")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, ercot_reserve_margin). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
pl = d[d["hour"] == "peak_load"].sort_values("season_start")
f = pl.iloc[0]
print("first_margin_pct=%%.4f" %% f["reserve_margin_pct"])
print("last_margin_pct=%%.4f" %% pl.iloc[-1]["reserve_margin_pct"])
print("recomputed_first_margin_pct=%%.6f" %% ((f["total_capacity_mw"] - f["firm_peak_load_mw"]) / f["firm_peak_load_mw"] * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, ercot_reserve_margin: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring firm_peak_load_mw total_capacity_mw reserve_margin_pct, replace force",
        'keep if hour == "peak_load"',
        "sort season_start",
        'display "first_margin_pct=" %9.4f reserve_margin_pct[1]',
        'display "last_margin_pct=" %9.4f reserve_margin_pct[_N]',
        'display "recomputed_first_margin_pct=" %9.6f (total_capacity_mw[1] - firm_peak_load_mw[1]) / firm_peak_load_mw[1] * 100',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23018): a condition the engine's list (engine.CONDITION) holds since the fourth twenty, which this answer reads
CONDITIONS_READ = (r"summers?", r"winters?", r"springs?", r"autumns?")      # the season named is the season read


# chain 910 (session 23108, the twelfth thirty's nf04, a data center developer's "How many MW of firm resources did ERCOT's latest capacity
# report count against its summer 2026 peak forecast?", refused as a forecast): the report's capacity and firm resources are its words too,
# and the MW asked leads with the MW the report counts against its firm peak load. The report counts no firm resources apart: its total
# capacity holds wind, solar and storage at the MW it credits them at that hour, and the card says so
MATCH = [tuple(MATCH[0]) + ("capacity report", "firm resources", "firm capacity", "capacity and reserves"), MATCH[1]]
MW_ASKED = re.compile(r"\bhow (?:many|much) (?:mw|megawatts?|gw|gigawatts?)\b|\bfirm (?:resources|capacity)\b|\bcapacity (?:did|does|was|is) .*\bcount")
_card_margin = card


def card(rows, meta, n):      # noqa: F811
    out = _card_margin(rows, meta, n)
    if meta.get("mw_asked"):
        pl = [r for r in rows if r["hour"] == "peak_load"]
        posted = pd.Timestamp(meta["posted"]).strftime("%d %B %Y").lstrip("0")
        first = pl[0]["label"].split(",")[0].lower()
        out["subtitle"] = (f"ERCOT's Capacity, Demand and Reserves report posted {posted}, the latest the warehouse holds, counts "
                           f"{fmt(n['first_capacity_mw'], 0)} MW of capacity for {first} at the peak load hour against a firm peak load of "
                           f"{fmt(n['first_firm_load_mw'], 0)} MW, a planning reserve margin of {fmt(n['first_margin_pct'], 1)}%; the report counts no "
                           "firm resources apart: its total holds wind, solar and storage at the MW it credits them at that hour")
    return out


_compute_margin = compute


def compute(in_dir=None, question=None):      # noqa: F811
    rows, meta = _compute_margin(in_dir, question)
    meta["mw_asked"] = MW_ASKED.search((question or "").lower()) is not None
    return rows, meta


# chain 910 (session 23124, the thirteenth thirty's ob04, a private credit lender's "In ERCOT's capacity reports, how did the planning reserve
# margin for summer 2025 compare with the one shown for summer 2024?", refused as naming two years). Two years named are read from the latest
# report held, the later against the earlier, when it covers both; when it does not, the refusal names the report and the years it covers
# (the warehouse holds one report: the seasons of earlier years are in earlier reports, which are not held)
_compute_124 = compute
_numbers_124 = numbers
_card_124 = card


def compute(in_dir=None, question=None):      # noqa: F811
    q = (question or "").lower()
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) != 2:
        return _compute_124(in_dir, question)
    rows, meta = _compute_124(in_dir, re.sub(r"\b(?:19|20)\d\d\b", " ", question))
    covered = sorted({r["season_start"][:4] for r in rows if r["hour"] == "peak_load"})
    missing = [y for y in years if y not in covered]
    if missing:
        posted = pd.Timestamp(meta["posted"]).strftime("%d %B %Y").lstrip("0")
        held = read_table("ercot_cdr_reserve_margins", in_dir, usecols=["vintage"])["vintage"].str[:10].nunique()
        raise NoData(f"the latest of ERCOT's Capacity, Demand and Reserves reports the warehouse holds, posted {posted}, covers {meta['season']} "
                     f"{covered[0]} to {covered[-1]}; {meta['season']} {' and '.join(missing)} {'is' if len(missing) == 1 else 'are'} not in it"
                     + (", and no earlier report is held" if held == 1 else
                        f" (this answer reads the latest report only; {held - 1} earlier {'one is' if held == 2 else 'ones are'} held)"))
    rows = [r for r in rows if r["season_start"][:4] in years]
    meta["years"] = years
    meta["asks"] = (f"What planning reserve margin does ERCOT's latest Capacity, Demand and Reserves report held give for {meta['season']} "
                    f"{years[1]}, against {meta['season']} {years[0]}?")
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_124(rows)
    if out.get("seasons") == 2:
        out["margin_change_pp"] = round(out["last_margin_pct"] - out["first_margin_pct"], 4)
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_124(rows, meta, n)
    if not meta.get("years") or n.get("seasons") != 2:
        return out
    pl = [r for r in rows if r["hour"] == "peak_load"]
    posted = pd.Timestamp(meta["posted"]).strftime("%d %B %Y").lstrip("0")
    a, b = pl[0]["label"].split(",")[0].lower(), pl[-1]["label"].split(",")[0].lower()
    ch = n["margin_change_pp"]
    out["subtitle"] = (f"ERCOT's Capacity, Demand and Reserves report posted {posted}, the latest the warehouse holds, gives {b} a planning "
                       f"reserve margin of {fmt(n['last_margin_pct'], 1)}% at the peak load hour, against {fmt(n['first_margin_pct'], 1)}% for {a}: "
                       + (f"{fmt(abs(ch), 1)} percentage points {'lower' if ch < 0 else 'higher'}" if ch else "the same")
                       + (f"; at the peak net load hour, {fmt(n['last_net_margin_pct'], 1)}% against {fmt(n['first_net_margin_pct'], 1)}%"
                          if "first_net_margin_pct" in n else ""))
    return out


PY = PY + '''if len(pl) == 2:      # session 23124: two seasons named, the later less the earlier
    print("margin_change_pp=%.4f" % (pl.iloc[-1]["reserve_margin_pct"] - pl.iloc[0]["reserve_margin_pct"]))
'''
