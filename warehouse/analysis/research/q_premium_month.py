"""Research answer: the month of a year with the widest (or narrowest) Texas evening price premium, at a hub.

Chain 910 (session 23103, the twelfth thirty's na04, a battery operator's "Which month of 2025 had the widest evening price premium at
ERCOT's West hub?", given the year's change by premium_years). The ERW's ERCOT peak premium by month (ercot_peak_premium_monthly,
docs/methods/ercot_peak_premium.md): for each hub and month, the median real-time price of the evening peak window less the median of
the midday window, USD per MWh (peak_minus_midday_median), and the 15-minute intervals it was computed from (n_intervals). The hub is
read as premium_years reads it (ERCOT's four trading hubs, the hub average, or the bus average when none is named). The year must be
named. A month is ranked only when the table holds all its 15-minute intervals in Central time (its days times 96, less the 4 of the
spring change in March); a month short of that is named and not ranked, and fewer than two whole months is a refusal. The card names
the widest and the narrowest month, with every month's figure in the file; of two months level the earlier is named.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "premium_month"
TITLE = "THE TEXAS EVENING PRICE PREMIUM, MONTH BY MONTH"
ASKS = ("Which month of a year named had the widest (or narrowest) Texas evening price premium (the evening median less the midday median of "
        "the real-time price) at an ERCOT hub or the bus average?")
EXAMPLE = "Which month of 2025 had the widest evening price premium at ERCOT's West hub?"
# four groups, one more than premium_years: a month asked of the premium
MATCH = [("premium",), ("texas", "ercot"), ("evening", "peak"),
         ("which month", "what month", "month of", "each month", "every month", "by month", "month by month", "monthly", "months of")]
AVOID = ("batter", "storage", "forecast", "carbon", "hour of", "which hours")
PLACES = {"texas", "ercot", "houston"}
COVERS = {"price"}
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["ercot_peak_premium_monthly"]
LOW_WORDS = re.compile(r"\b(narrowest|smallest|lowest|least|thinnest|weakest|tightest)\b")
CSV_NAME = "erw_2026_research_premium_month.csv"


def _whole(month, n):
    """All the month's 15-minute intervals in Central time: its days times 96, less the 4 lost at the spring change (March)."""
    p = pd.Period(month, "M")
    return n >= p.days_in_month * 96 - (4 if p.month == 3 else 0)


def compute(in_dir=None, question=None):
    from q_premium_years_count import _hub
    hub, hub_named = _hub(question)
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", question or "")))
    if len(years) != 1:
        raise NoData("the question names no year, or more than one; this answer ranks the months of one year named")
    year = years[0]
    p = read_table("ercot_peak_premium_monthly", in_dir,
                   keep=lambda c: (c["entity"] == f"ercot:{hub}") & c["variable"].isin(["peak_minus_midday_median", "n_intervals"]) & c["ts_utc"].str.startswith(year))
    prem = {r["ts_utc"][:7]: (float(r["value"]), r["retrieved_at"]) for _, r in p[p["variable"] == "peak_minus_midday_median"].iterrows()}
    n = {r["ts_utc"][:7]: int(float(r["value"])) for _, r in p[p["variable"] == "n_intervals"].iterrows()}
    if not prem:
        raise NoData(f"no month of {year} is held")
    rows = []
    for m in sorted(prem):
        rows.append({"month": m, "hub": hub, "premium_usd_mwh": prem[m][0], "intervals": n.get(m, 0), "ranked": "yes" if _whole(m, n.get(m, 0)) else "no",
                     "table": TABLES[0], "read": prem[m][1]})
    if sum(r["ranked"] == "yes" for r in rows) < 2:
        raise NoData(f"fewer than two months of {year} are held for every one of their 15-minute intervals")
    lead = "min" if LOW_WORDS.search((question or "").lower()) else "max"
    from q_premium_years_count import HUBS      # session 23103 mend: the hub's name read here, not through q_premium_years._place (C910-8 only)
    where = HUBS[hub][0] if hub_named else "the bus average (HB_BUSAVG)"
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "year": year, "where": where, "lead": lead,
                  "asks": f"Which month of {year} had the widest and the narrowest evening price premium at {where}?"}


def numbers(rows):
    r = [x for x in rows if x["ranked"] == "yes"]
    r = sorted(r, key=lambda x: x["month"])
    hi = max(r, key=lambda x: x["premium_usd_mwh"])      # max and min keep the first of two level: the earlier month
    lo = min(r, key=lambda x: x["premium_usd_mwh"])
    return {"months_ranked": len(r), "widest_month": hi["month"], "widest_usd": hi["premium_usd_mwh"], "narrowest_month": lo["month"],
            "narrowest_usd": lo["premium_usd_mwh"], "apart_usd": round(hi["premium_usd_mwh"] - lo["premium_usd_mwh"], 4)}


def card(rows, meta, n):
    def named(m):
        return pd.Period(m, "M").strftime("%B %Y")
    first = (f"widest in {named(n['widest_month'])}, USD {fmt(n['widest_usd'], 2)} per MWh, and narrowest in {named(n['narrowest_month'])}, "
             f"USD {fmt(n['narrowest_usd'], 2)}") if meta["lead"] == "max" else \
        (f"narrowest in {named(n['narrowest_month'])}, USD {fmt(n['narrowest_usd'], 2)} per MWh, and widest in {named(n['widest_month'])}, "
         f"USD {fmt(n['widest_usd'], 2)}")
    short = [r for r in rows if r["ranked"] == "no"]
    sub = (f"In {meta['year']}, the evening price premium at {meta['where']} was {first}, of the {n['months_ranked']} months ranked"
           + (f"; not ranked, short of their 15-minute intervals: {', '.join(named(r['month']) + ' (' + fmt(r['intervals'], 0) + ')' for r in short)}"
              if short else ""))
    why = (f"The ERW's ERCOT peak premium by month at {meta['where']}: the median real-time price of the evening peak window (16:00 to 21:00 Central) "
           "less the median of the midday window (12:00 to 16:00), each month's 15-minute intervals in Central time (docs/methods/ercot_peak_premium.md). "
           "A month is ranked only when every one of its intervals is held. Each month: "
           + "; ".join(f"{named(r['month'])} USD {fmt(r['premium_usd_mwh'], 2)}" for r in rows) + ".")
    chart = {"kind": "bars_free", "x": [r["month"] for r in rows], "x_label": f"Month of {meta['year']}",
             "series": [{"name": "Evening premium, USD per MWh", "type": "bar", "unit": "USD/MWh", "values": [r["premium_usd_mwh"] for r in rows]}],
             "y_left_label": "USD per MWh", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Evening premium", named(n["narrowest_month"]), f"USD {fmt(n['narrowest_usd'], 2)}", named(n["widest_month"]),
                                 f"USD {fmt(n['widest_usd'], 2)}", "per MWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, premium_month). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
r = d[d["ranked"] == "yes"]
print("months_ranked=%%d" %% len(r))
print("widest_usd=%%.4f" %% r["premium_usd_mwh"].max())
print("narrowest_usd=%%.4f" %% r["premium_usd_mwh"].min())
print("apart_usd=%%.4f" %% (r["premium_usd_mwh"].max() - r["premium_usd_mwh"].min()))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, premium_month: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring premium_usd_mwh, replace force",
        'keep if ranked == "yes"',
        'display "months_ranked=" _N',
        "summarize premium_usd_mwh",
        'display "widest_usd=" %12.4f r(max)',
        'display "narrowest_usd=" %12.4f r(min)',
        'display "apart_usd=" %12.4f r(max) - r(min)',
    ])


SOURCE_PATH = os.path.abspath(__file__)
