"""Research answer: US commercial crude oil stocks in the latest week, against a year before and the five-year average.

Chain 840 (part D2, the twenty's o01 and o05; the sixty's c12 had been refused because the planner reads only the live
set). EIA's Weekly Petroleum Status Report, as the warehouse holds it (eia_petroleum_stocks_weekly), gives U.S. ending
stocks of crude oil excluding the Strategic Petroleum Reserve (series WCESTUS1, thousand barrels) for each report week.
The latest week held is compared with the same week one year before (364 days earlier, the same weekday) and with the
plain mean of the same week in each of the five years before it. A week the table does not hold is not filled: the
average is then not given. EIA's own five-year range is computed by EIA and can differ slightly.

Chain 840 (D2, window 2's row BW27): a question that asks for stocks including the reserve reads the total (WCRSTUS1), and
one that asks for the reserve itself reads the reserve (WCSSTUS1), the same way; any other reads commercial stocks.
"""

import os

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line, pct_of

NAME = "crude_stocks_week"
TITLE = "US CRUDE OIL STOCKS, THIS WEEK AGAINST THE PAST"
ASKS = "How much commercial crude oil was in US stocks in the latest week, against a year before and the five-year average?"
MATCH = [("crude", "strategic petroleum reserve", "gasoline", "distillate", "diesel", "heating oil", "jet fuel", "kerosene", "propane"),      # chain 840 (BW38): the products the table holds
         ("stock", "inventor", "storage", "stored", "reserve")]      # chain 840 (BW27): the reserve asked by name
AVOID = ("proved", "proven", " reserves", "forecast")      # chain 840 (BW27): proved reserves are not the reserve's stocks
PLACES = set()
COVERS = set()
TAKES_QUESTION = True
SERIES = {"eia:WCESTUS1": ("US commercial crude oil stocks (excluding the Strategic Petroleum Reserve)", "crude oil stocks excluding the SPR"),
          "eia:WCRSTUS1": ("US crude oil stocks including the Strategic Petroleum Reserve", "crude oil stocks including the SPR"),
          "eia:WCSSTUS1": ("Crude oil in the US Strategic Petroleum Reserve", "crude oil in the SPR"),
          # chain 840 (window 2's row BW38): the products of the same weekly report, as the table names them
          "eia:WGTSTUS1": ("US stocks of total gasoline", "total gasoline stocks"),
          "eia:WDISTUS1": ("US stocks of distillate fuel oil (diesel and heating oil)", "distillate fuel oil stocks"),
          "eia:WKJSTUS1": ("US stocks of kerosene-type jet fuel", "kerosene-type jet fuel stocks"),
          "eia:WPRSTUS1": ("US stocks of propane and propylene (excluding propylene at terminals)", "propane and propylene stocks")}
TITLES = {"eia:WGTSTUS1": "US GASOLINE STOCKS, THIS WEEK AGAINST THE PAST", "eia:WDISTUS1": "US DISTILLATE STOCKS, THIS WEEK AGAINST THE PAST",
          "eia:WKJSTUS1": "US JET FUEL STOCKS, THIS WEEK AGAINST THE PAST", "eia:WPRSTUS1": "US PROPANE STOCKS, THIS WEEK AGAINST THE PAST"}
TABLES = ["eia_petroleum_stocks_weekly"]
ENTITY = "eia:WCESTUS1"
CSV_NAME = "erw_2026_research_crude_stocks_week.csv"


def series_of(question):
    q = " " + " ".join((question or "").lower().replace("-", " ").split()) + " "
    products = [e for e, words in (("eia:WGTSTUS1", ("gasoline",)), ("eia:WDISTUS1", ("distillate", "diesel", "heating oil")),
                                   ("eia:WKJSTUS1", ("jet fuel", "kerosene")), ("eia:WPRSTUS1", ("propane",))) if any(w in q for w in words)]
    if len(products) > 1 or (products and " crude " in q):
        raise NoData("the question names more than one product; this answer reads one")
    if products:
        return products[0]
    if " strategic " not in q and " spr " not in q and " reserve " not in q:
        return ENTITY
    if any(w in q for w in ("exclud", " commercial ", " not counting ", " without ", " other than ", " outside ")):
        return ENTITY
    if any(w in q for w in ("includ", " total ", " with the ", " plus ", " and the strategic ", " and the spr ")):
        return "eia:WCRSTUS1"
    return "eia:WCSSTUS1"


def compute(in_dir=None, question=None):
    ent = series_of(question)
    d = read_table("eia_petroleum_stocks_weekly", in_dir, keep=lambda c: (c["entity"] == ent) & (c["variable"] == "stocks"))
    if d.empty:
        raise NoData(f"no rows of {SERIES[ent][1]}")
    d["day"] = d["ts_utc"].str[:10]
    by = {r["day"]: (float(r["value"]), r["retrieved_at"]) for _, r in d.iterrows()}
    last = max(by)
    t = pd.Timestamp(last)
    rows = [{"role": "latest", "week": last, "years_before": 0, "stocks_kbbl": by[last][0], "table": TABLES[0], "read": by[last][1]}]
    for k in range(1, 6):
        wk = (t - pd.Timedelta(days=364 * k)).strftime("%Y-%m-%d")
        v = by.get(wk)
        rows.append({"role": "same_week_before", "week": wk, "years_before": k, "stocks_kbbl": None if v is None else v[0],
                     "table": TABLES[0], "read": None if v is None else v[1]})
    for w in sorted(x for x in by if x > (t - pd.Timedelta(days=364 * 2)).strftime("%Y-%m-%d") and x != last):      # the chart's two years
        rows.append({"role": "chart", "week": w, "years_before": None, "stocks_kbbl": by[w][0], "table": TABLES[0], "read": by[w][1]})
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "entity": ent,
                  **({"asks": f"How much {SERIES[ent][1].replace(' stocks', '')} was in US stocks in the latest week, against a year before and the five-year average?"}
                     if ent in TITLES else {})}


def numbers(rows):
    latest = next(r for r in rows if r["role"] == "latest")
    before = sorted((r for r in rows if r["role"] == "same_week_before"), key=lambda r: r["years_before"])
    out = {"latest_week": latest["week"], "latest_kbbl": latest["stocks_kbbl"], "year_before_week": before[0]["week"],
           "year_before_kbbl": before[0]["stocks_kbbl"]}
    a = out["year_before_kbbl"]
    out["vs_year_before_kbbl"] = round(out["latest_kbbl"] - a, 6) if a is not None else None
    out["vs_year_before_pct"] = round((out["latest_kbbl"] - a) / a * 100, 6) if a else None
    vals = [r["stocks_kbbl"] for r in before]
    out["five_year_avg_kbbl"] = round(sum(vals) / 5, 6) if all(v is not None for v in vals) else None
    f = out["five_year_avg_kbbl"]
    out["vs_five_year_kbbl"] = round(out["latest_kbbl"] - f, 6) if f is not None else None
    out["vs_five_year_pct"] = round((out["latest_kbbl"] - f) / f * 100, 6) if f else None
    return out


def card(rows, meta, n):
    above = lambda x: "above" if x >= 0 else "below"      # noqa: E731
    mb = lambda v: fmt(v / 1000, 1)                         # noqa: E731  million barrels, from thousand
    if n["vs_year_before_pct"] is None:
        raise NoData(f"the same week a year before ({n['year_before_week']}) is not held")
    five = (f" and {fmt(abs(pct_of(n['latest_kbbl'], n['five_year_avg_kbbl'])), 1)}% {above(n['vs_five_year_pct'])} the five-year average" if n["vs_five_year_pct"] is not None
            else "; the five-year average is not given, a week of the five is not held")
    ent = meta.get("entity", ENTITY)
    sub = (f"{SERIES[ent][0]} {'was' if ent == 'eia:WCSSTUS1' else 'were'} {mb(n['latest_kbbl'])} million barrels in the week of "
           f"{n['latest_week']}, {fmt(abs(pct_of(n['latest_kbbl'], n['year_before_kbbl'])), 1)}% {above(n['vs_year_before_pct'])} a year before{five}")
    why = (f"EIA's weekly petroleum status report, series {ent[4:]}: {fmt(n['latest_kbbl'], 0)} thousand barrels on {n['latest_week']}, "
           f"{fmt(n['year_before_kbbl'], 0)} on {n['year_before_week']} ({fmt(n['vs_year_before_kbbl'], 0)} thousand barrels)"
           + (f", and a five-year average of {fmt(n['five_year_avg_kbbl'], 0)} thousand barrels for the same week of the five years before. "
              "The average is the plain mean of those five weeks as the table holds them; EIA computes its own range." if n["five_year_avg_kbbl"] is not None else "."))
    ch = sorted([r for r in rows if r["role"] in ("chart", "latest")], key=lambda r: r["week"])
    ch = ch[::-1][::8][::-1]     # every eighth week back from the latest, so the frozen card's axis labels do not touch (row BW1)
    chart = {"kind": "bars_free", "x": [r["week"] for r in ch], "x_label": "Report week (every eighth)",
             "series": [{"name": f"US {SERIES[ent][1]}, million barrels", "type": "line", "unit": "million bbl",
                         "values": [round(r["stocks_kbbl"] / 1000, 1) for r in ch]}],
             "y_left_label": "million barrels", "decimals": 1}
    return {"title": TITLES.get(ent, TITLE), "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Crude stocks, the same week", n["year_before_week"], f"{mb(n['year_before_kbbl'])} million bbl", n["latest_week"], f"{mb(n['latest_kbbl'])} million bbl"),
                         callout("Against the five-year average", "five-year average",
                                 f"{mb(n['five_year_avg_kbbl'])} million bbl" if n["five_year_avg_kbbl"] is not None else "not given", n["latest_week"],
                                 f"{fmt(n['vs_five_year_pct'], 1)}%" if n["vs_five_year_pct"] is not None else "not given")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, crude_stocks_week). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
latest = d.loc[d["role"] == "latest", "stocks_kbbl"].iloc[0]
before = d[d["role"] == "same_week_before"].sort_values("years_before")
year = before["stocks_kbbl"].iloc[0]
print("latest_kbbl=%%.3f" %% latest)
print("year_before_kbbl=%%.3f" %% year)
print("vs_year_before_pct=%%.6f" %% ((latest - year) / year * 100))
if before["stocks_kbbl"].notna().all():
    avg = before["stocks_kbbl"].mean()
    print("five_year_avg_kbbl=%%.3f" %% avg)
    print("vs_five_year_pct=%%.6f" %% ((latest - avg) / avg * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, crude_stocks_week: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring stocks_kbbl years_before, replace force",
        'summarize stocks_kbbl if role == "latest"',
        "scalar latest = r(mean)",
        'summarize stocks_kbbl if role == "same_week_before" & years_before == 1',
        "scalar year = r(mean)",
        'summarize stocks_kbbl if role == "same_week_before"',
        "scalar avg5 = r(mean)",
        'display "latest_kbbl=" %12.3f latest',
        'display "vs_year_before_pct=" %9.6f (latest - year) / year * 100',
        'display "five_year_avg_kbbl=" %12.3f avg5',
        'display "vs_five_year_pct=" %9.6f (latest - avg5) / avg5 * 100',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's row BW53, p01: Cushing or a district is not held; the card gives the US)
AVOID = tuple(globals().get("AVOID", ())) + ("cushing", "padd", "gulf coast", "east coast", "west coast", "midwest", "rocky mountain", "refiner")


# chain 840 (window 2's row BW58): the card reads the reserve left out or put in, by its series
CONDITIONS_READ = (r"(?:excluding|except|other than|not counting|apart from) (?:the )?(?:us )?(?:strategic petroleum reserve|spr)",)

