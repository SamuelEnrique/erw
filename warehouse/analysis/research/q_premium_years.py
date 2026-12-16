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


# chain 910 (session 23198, the seventeenth thirty's sd04, a battery developer's "In which year was the evening price premium in Texas at its
# widest, and how wide was it?", refused for naming no year). Which year the premium was widest (or narrowest) is read by ranking the whole
# years the table holds (each with every one of its 15-minute intervals): all of them, those since a year named, or those from one year named
# to another. The widest leads, or the narrowest when only it is asked; a tie goes to the earlier year; every year's premium is in the why
WHICH_YEAR_198 = re.compile(r"\b(?:which|what) (?:calendar |operating )?year\b|\bthe year (?:in which|when|that)\b")
WIDE_198 = re.compile(r"\b(?:widest|wides?t|largest|biggest|highest|greatest|most|peak(?:ed)?|top)\b")
NARROW_198 = re.compile(r"\b(?:narrowest|smallest|lowest|least|weakest|thinnest)\b")
AVOID = tuple(a for a in AVOID if a not in ("which year", "what year"))
_compute_198 = compute
_numbers_198 = numbers
_card_198 = card


def compute(in_dir=None, question=None):      # noqa: F811
    q = (question or "").lower()
    if not WHICH_YEAR_198.search(q) or not (WIDE_198.search(q) or NARROW_198.search(q)):
        return _compute_198(in_dir, question)
    from q_premium_years_count import _hub
    hub, hub_named = _hub(question)
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    since = re.search(r"\bsince (?:the (?:start|beginning|end) of )?((?:19|20)\d\d)\b", q)
    span = re.search(r"\b(?:from|between) ((?:19|20)\d\d) (?:to|and|through|until) ((?:19|20)\d\d)\b", q)
    if years and not (since and len(years) == 1) and not (span and len(years) == 2):
        raise NoData("the question asks which year and names a year without a span; this answer ranks every whole year held, the years since one "
                     "named, or the years from one named to another")
    p = read_table("ercot_peak_premium_annual", in_dir, keep=lambda c: (c["entity"] == f"ercot:{hub}") & c["variable"].isin(["peak_minus_midday_median", "n_intervals"]))
    prem = {r["ts_utc"][:4]: (float(r["value"]), r["retrieved_at"]) for _, r in p[p["variable"] == "peak_minus_midday_median"].iterrows() if r["ts_utc"][5:7] == "01"}
    n = {r["ts_utc"][:4]: int(float(r["value"])) for _, r in p[p["variable"] == "n_intervals"].iterrows() if r["ts_utc"][5:7] == "01"}
    whole = sorted(y for y in prem if n.get(y, 0) >= (366 if int(y) % 4 == 0 else 365) * 96)
    lo, hi = (since.group(1), "9999") if since else (span.group(1), span.group(2)) if span else ("0000", "9999")
    if lo > hi:
        raise NoData("the question names a span of years whose last year is before its first")
    pick = [y for y in whole if lo <= y <= hi]
    if span and any(str(y) not in whole for y in range(int(lo), int(hi) + 1)):
        gone = next(str(y) for y in range(int(lo), int(hi) + 1) if str(y) not in whole)
        raise NoData(f"the premium of {gone} is not held for every one of its 15-minute intervals" + (" (a year in progress)" if gone in prem else ""))
    if len(pick) < 2:
        raise NoData("fewer than two whole years are held in the span asked; this answer ranks two or more")
    rows = [{"year": int(y), "hub": hub, "premium_usd_mwh": prem[y][0], "intervals": n[y], "table": TABLES[0], "read": prem[y][1], "ranked": 1}
            for y in pick]
    lead = "narrow" if NARROW_198.search(q) and not WIDE_198.search(q) else "wide"
    where = f"at {_place(hub)}" if hub_named else "in Texas"
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "hub_named": hub_named, "rank_lead": lead,
                  "asks": f"In which whole year from {pick[0]} to {pick[-1]} was the evening price premium {where} widest, and how wide was it?"}


def numbers(rows):      # noqa: F811
    out = _numbers_198(rows)
    if not rows or not rows[0].get("ranked"):
        return out
    wide = min(rows, key=lambda r: (-r["premium_usd_mwh"], r["year"]))
    narrow = min(rows, key=lambda r: (r["premium_usd_mwh"], r["year"]))
    out.update({"years_ranked": len(rows), "first_year": rows[0]["year"], "last_year": rows[-1]["year"],
                "widest_year": wide["year"], "widest_usd_mwh": wide["premium_usd_mwh"], "narrowest_year": narrow["year"],
                "narrowest_usd_mwh": narrow["premium_usd_mwh"]})
    for r in rows:
        out[f"premium_{r['year']}"] = r["premium_usd_mwh"]
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_198(rows, meta, n)
    if not meta.get("rank_lead"):
        return out
    where = f" at {_place(rows[0]['hub'])}" if meta.get("hub_named") else ""
    span = f"the {n['years_ranked']} whole years from {n['first_year']} to {n['last_year']}"
    if meta["rank_lead"] == "narrow":
        lead = (f"Of {span}, the Texas evening premium{where} was narrowest in {n['narrowest_year']}, USD {fmt(n['narrowest_usd_mwh'], 2)} per MWh; "
                f"it was widest in {n['widest_year']}, USD {fmt(n['widest_usd_mwh'], 2)}")
    else:
        lead = (f"Of {span}, the Texas evening premium{where} was widest in {n['widest_year']}, USD {fmt(n['widest_usd_mwh'], 2)} per MWh; it "
                f"was narrowest in {n['narrowest_year']}, USD {fmt(n['narrowest_usd_mwh'], 2)}")
    out["subtitle"] = lead
    out["why"] = ("Each year, USD per MWh: " + "; ".join(f"{r['year']} {fmt(r['premium_usd_mwh'], 2)}" for r in rows) + ". " + out["why"]
                  + " A tie goes to the earlier year; a year in progress is not ranked.")
    out["callouts"] = [callout("Texas evening premium", f"widest, {n['widest_year']}", f"USD {fmt(n['widest_usd_mwh'], 2)}",
                               f"narrowest, {n['narrowest_year']}", f"USD {fmt(n['narrowest_usd_mwh'], 2)}", "per MWh")]
    return out


PY = PY + '''if "ranked" in d.columns:      # session 23198: the whole years ranked
    print("widest_usd_mwh=%.4f" % d["premium_usd_mwh"].max())
    print("narrowest_usd_mwh=%.4f" % d["premium_usd_mwh"].min())
    for y, v in zip(d["year"], d["premium_usd_mwh"]):
        print("premium_%d=%.4f" % (y, v))
'''
