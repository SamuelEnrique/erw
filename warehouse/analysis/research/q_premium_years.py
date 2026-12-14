"""Research answer: the Texas evening price premium in one year against another.

Chain 840 (part D2, the sixty's i01, which the planner had answered). The ERW's ERCOT peak premium (ercot_peak_premium_annual,
docs/methods/ercot_peak_premium.md): for each ERCOT operating year, at the bus average (HB_BUSAVG), the median real-time
price of the evening peak window less the median of the midday window, USD per MWh (peak_minus_midday_median), and the
15-minute intervals it was computed from. The question names two years (the earlier against the later) or one (against the
year before). A year is read only when the table holds every one of its 15-minute intervals; a year in progress is not.
This is the same premium the battery card (premium_batteries_texas) reads, without the battery fleet beside it.
"""

import os
import re

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "premium_years"
TITLE = "THE TEXAS EVENING PRICE PREMIUM, ONE YEAR AGAINST ANOTHER"
ASKS = "How far did the Texas evening price premium (ERCOT's bus average, evening median less midday median) move from one year to another?"
MATCH = [("premium",), ("texas", "ercot"), ("evening", "peak")]
AVOID = ("batter", "storage", "forecast", "carbon", "hour of", "which hours")
PLACES = {"texas", "ercot", "houston"}      # session 23018: ERCOT's Houston hub is a hub this answer reads
COVERS = {"price"}
TAKES_QUESTION = True
ANY_YEAR = True
SPANS = True      # chain 840: "since 2020" reads 2020 against the latest whole year held
TABLES = ["ercot_peak_premium_annual"]
HUB = "HB_BUSAVG"
CSV_NAME = "erw_2026_research_premium_years.csv"


def compute(in_dir=None, question=None):
    # chain 910 (session 23018, the fourth twenty's p20): "at ERCOT's West hub" was given the bus average's premium. The hub named is
    # read as the count answer reads it (the table holds six); a zone, a node or a region is refused there by name
    from q_premium_years_count import _hub
    hub, hub_named = _hub(question)
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", question or "")))
    since = re.search(r"\bsince (?:the (?:start|beginning|end) of )?((?:19|20)\d\d)\b", (question or "").lower())
    if not since and re.search(r"\b(?:last|past) (?:\d+|two|three|four|five|six|seven|eight|nine|ten) years?\b", (question or "").lower()):
        raise NoData("the question asks for the last years without naming them; this answer reads two years named, or a year since")
    if not since and (not years or len(years) > 2):      # chain 840 (window 2's row BW59): this line's own test had been lost
        raise NoData("the question names no year, or more than two; this answer reads one year against the year before, or two years")
    if len(years) == 1 and not since:
        years = [str(int(years[0]) - 1), years[0]]
    p = read_table("ercot_peak_premium_annual", in_dir, keep=lambda c: (c["entity"] == f"ercot:{hub}") & c["variable"].isin(["peak_minus_midday_median", "n_intervals"]))
    prem = {r["ts_utc"][:4]: (float(r["value"]), r["retrieved_at"]) for _, r in p[p["variable"] == "peak_minus_midday_median"].iterrows() if r["ts_utc"][5:7] == "01"}
    n = {r["ts_utc"][:4]: int(float(r["value"])) for _, r in p[p["variable"] == "n_intervals"].iterrows() if r["ts_utc"][5:7] == "01"}
    if since:      # the year named against the latest whole year the table holds
        if len(years) != 1:
            raise NoData("the question names a year since and another; this answer reads one span")
        whole = sorted(y for y in prem if n.get(y, 0) >= (366 if int(y) % 4 == 0 else 365) * 96)
        if not whole or whole[-1] <= years[0]:
            raise NoData(f"no whole year after {years[0]} is held")
        years = [years[0], whole[-1]]
    rows = []
    for y in years:
        days = 366 if int(y) % 4 == 0 else 365
        if y not in prem or n.get(y, 0) < days * 96:
            raise NoData(f"the premium of {y} is not held for every one of its 15-minute intervals" + (" (a year in progress)" if y in prem else ""))
        rows.append({"year": int(y), "hub": hub, "premium_usd_mwh": prem[y][0], "intervals": n[y], "table": TABLES[0], "read": prem[y][1]})
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES],
                  "hub_named": hub_named,
                  "asks": (f"How far did the Texas evening price premium move from {years[0]} to {years[1]}?" if not hub_named else
                           f"How far did the evening price premium at {_place(hub)} move from {years[0]} to {years[1]}?")}


def _place(hub):
    from q_premium_years_count import HUBS
    return HUBS[hub][0]


def numbers(rows):
    a, b = rows[0], rows[1]
    return {"year_a": a["year"], "premium_a": a["premium_usd_mwh"], "year_b": b["year"], "premium_b": b["premium_usd_mwh"],
            "change_usd": round(b["premium_usd_mwh"] - a["premium_usd_mwh"], 4),
            "change_pct": round((b["premium_usd_mwh"] - a["premium_usd_mwh"]) / a["premium_usd_mwh"] * 100, 6) if a["premium_usd_mwh"] > 0 else None}      # chain 840 (BW64): no percent of a premium at or below zero


def card(rows, meta, n):
    way = "rose" if n["change_usd"] > 0 else "fell" if n["change_usd"] < 0 else "held level"
    named = meta.get("hub_named")
    sub = (f"The Texas evening premium{' at ' + _place(rows[0]['hub']) if named else ''} {way} from USD {fmt(n['premium_a'], 2)} per MWh in {n['year_a']} to USD {fmt(n['premium_b'], 2)} in {n['year_b']}"
           + (f", USD {fmt(abs(n['change_usd']), 2)} {'more' if n['change_usd'] > 0 else 'less'} ({'+' if n['change_pct'] > 0 else ''}{fmt(n['change_pct'], 1)}%)"
              if n["change_pct"] is not None and n["change_usd"] else
              f", USD {fmt(abs(n['change_usd']), 2)} {'more' if n['change_usd'] > 0 else 'less'}" if n["change_usd"] else ""))
    why = ((f"The ERW's ERCOT peak premium at {_place(rows[0]['hub'])} ({rows[0]['hub']})" if named else
            "The ERW's ERCOT peak premium at the bus average (HB_BUSAVG)") + ": the median real-time price of the evening peak window less the median of the "
           "midday window, each year's 15-minute intervals in Central time, all of them held (docs/methods/ercot_peak_premium.md). The bus average is not "
           "the hub average.")
    chart = {"kind": "bars_free", "x": [str(r["year"]) for r in rows], "x_label": "ERCOT operating year",
             "series": [{"name": "Evening premium, USD per MWh", "type": "bar", "unit": "USD/MWh", "values": [r["premium_usd_mwh"] for r in rows]}],
             "y_left_label": "USD per MWh", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Texas evening premium", str(n["year_a"]), f"USD {fmt(n['premium_a'], 2)}", str(n["year_b"]), f"USD {fmt(n['premium_b'], 2)}", "per MWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, premium_years). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip).sort_values("year")
a, b = d["premium_usd_mwh"].iloc[0], d["premium_usd_mwh"].iloc[1]
print("premium_a=%%.4f" %% a)
print("premium_b=%%.4f" %% b)
print("change_usd=%%.4f" %% (b - a))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, premium_years: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring premium_usd_mwh year, replace force",
        "sort year",
        'display "premium_a=" %12.4f premium_usd_mwh[1]',
        'display "premium_b=" %12.4f premium_usd_mwh[2]',
        'display "change_usd=" %12.4f premium_usd_mwh[2] - premium_usd_mwh[1]',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = 'How far did the Texas evening price premium move from 2019 to 2025?'
