"""Research answer: the implied heat rate of an ERCOT hub's day-ahead price against Henry Hub gas over a year, a span of months or a month.

Chain 910 (session 23114, the twelfth thirty's nb04, a private credit lender's "What implied heat rate did ERCOT's North hub day-ahead price
and Henry Hub gas give over 2025?", taken by the spot price answer and given the latest Henry Hub day). The warehouse's own rule
(docs/methods/trader_view.md and warehouse/derived/board_page.py): each operating day's implied heat rate is the hub's day-ahead daily mean
over Henry Hub's spot price of that day, else of the newest trading day up to 4 days before, in MMBtu per MWh. The period's figure is the
mean of its daily values; the ratio of the period's means (the day-ahead daily means' mean over the mean of the Henry Hub trading days in it)
is given beside. Day-ahead prices from ercot_all_hub_prices_history (spp_dam, hourly), Henry Hub from eia_fuel_spot_prices (EIA's daily
spot price). An operating day is a Central prevailing day, read only when every one of its hours is held; a period is read only when it is
over in the table and 99 percent of its days have a value, the others named. It is not any plant's heat rate, and it ignores the basis
between Henry Hub (Louisiana) and the gas a Texas plant burns, which the ERW does not hold.
"""

import calendar
import datetime as dt
import os
import re

import pandas as pd

import q_ercot_hub_price as hub_answer
from research_common import NoData, callout, do_file, fmt, month_span, named_month, read_table, table_line

NAME = "implied_heat_rate"
TITLE = "AN ERCOT HUB'S IMPLIED HEAT RATE"
ASKS = ("What implied heat rate did an ERCOT hub's day-ahead price give against Henry Hub gas over a year, a span of months or a month: the "
        "mean of its daily values, the ratio of the means, and its highest and lowest day?")
EXAMPLE = "What implied heat rate did ERCOT's North hub day-ahead price and Henry Hub gas give over 2025?"
MATCH = [("heat rate", "heat-rate", "heatrate"), ("ercot", "texas"), ("implied", "henry hub", "gas", "day-ahead", "day ahead", "power price", "hub")]
AVOID = ("forecast", "predict", "plant", "fleet", "unit's", "generator", "combined cycle", "combined-cycle", "peaker", "spark spread", "coal",
         "real-time", "real time", "waha", "basis", "by month", "each month", "which month", "each day", "by year", "each year")
PLACES = {"ercot", "texas", "houston", "north", "south", "west", "louisiana"}
COVERS = {"price", "cost"}
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True
TABLES = ["ercot_all_hub_prices_history", "eia_fuel_spot_prices"]
TZ = "America/Chicago"
GAS_BACK = 4      # days: the newest Henry Hub trading day up to this many days before the operating day (board_page.GAS_BACK)
FLOOR = 0.99
CSV_NAME = "erw_2026_research_implied_heat_rate.csv"


def _period(question):
    span = month_span(question)
    if span:
        a, b, _, words = span
        y, m = int(b[:4]), int(b[5:])
        return dt.date(int(a[:4]), int(a[5:]), 1), dt.date(y + (m == 12), m % 12 + 1, 1), words
    mo = named_month(question)
    if mo:
        y, m = int(mo[:4]), int(mo[5:])
        return dt.date(y, m, 1), dt.date(y + (m == 12), m % 12 + 1, 1), f"{calendar.month_name[m]} {y}"
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", question or "")))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one year, one span of months or one month")
    if years:
        y = int(years[0])
        return dt.date(y, 1, 1), dt.date(y + 1, 1, 1), str(y)
    return None


def compute(in_dir=None, question=None):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    q = re.sub(r" (north|houston|south|west) hub (average|avg) ", r" \1 hub ", q)
    hubs = [h for h, (_, words) in hub_answer.HUBS.items() if any(w in q for w in words)]
    if len(hubs) > 1:
        raise NoData("the question names more than one hub; this answer reads one")
    node = hubs[0] if hubs else "HB_HUBAVG"
    label = hub_answer.HUBS[node][0]
    d = read_table(TABLES[0], in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                   keep=lambda c: (c["entity"] == "ercot:" + node) & (c["variable"] == "spp_dam"))
    g = read_table(TABLES[1], in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                   keep=lambda c: (c["entity"] == "eia:henry_hub") & (c["variable"] == "spot_price"))
    if d.empty or g.empty:
        raise NoData(f"no day-ahead prices of {label}, or no Henry Hub spot prices, are held")
    d = d.drop_duplicates("ts_utc")
    t = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True).dt.tz_convert(TZ)
    d = d.assign(day=t.dt.date)
    gas = {dt.date.fromisoformat(x[:10]): float(v) for x, v in zip(g["ts_utc"], g["value"])}
    gas_days = sorted(gas)
    p = _period(question)
    newest = max(d["day"])
    if p is None:
        y = newest.year - 1 if newest < dt.date(newest.year, 12, 31) else newest.year
        p = (dt.date(y, 1, 1), dt.date(y + 1, 1, 1), str(y))
        kind = f"no period was named: the latest whole year held, {y}"
    else:
        kind = f"the period named, {p[2]}"
    start, end, words = p
    if newest < end - dt.timedelta(days=1):
        raise NoData(f"{words} is not over in the table (its newest operating day held is {newest:%Y-%m-%d})")
    if gas_days[-1] < end - dt.timedelta(days=1 + GAS_BACK):
        raise NoData(f"Henry Hub's spot price is held to {gas_days[-1]:%Y-%m-%d}; {words} is not covered")
    rows, lacking = [], []
    day = start
    by_day = {k: v for k, v in d.groupby("day")}
    while day < end:
        z = by_day.get(day)
        a = pd.Timestamp(day, tz=TZ)
        hours = int((pd.Timestamp(day + dt.timedelta(days=1), tz=TZ) - a) / pd.Timedelta(hours=1))
        cands = [x for x in gas_days if day - dt.timedelta(days=GAS_BACK) <= x <= day]
        if z is None or len(z) != hours or not cands or gas[max(cands)] <= 0:
            lacking.append(day.isoformat())
        else:
            gd = max(cands)
            m = float(z["value"].astype(float).mean())
            rows.append({"kind": "day", "day": day.isoformat(), "dam_mean_usd": m, "gas_day": gd.isoformat(), "gas_usd_mmbtu": gas[gd],
                         "heat_rate": m / gas[gd], "hub": node, "table": TABLES[0], "read": z["retrieved_at"].max()})
        day += dt.timedelta(days=1)
    n_days = (end - start).days
    if len(rows) < FLOOR * n_days:
        raise NoData(f"{words} has a value on {len(rows)} of its {n_days} operating days, under 99 percent")
    for x in gas_days:
        if start <= x < end:
            rows.append({"kind": "gas", "day": x.isoformat(), "dam_mean_usd": None, "gas_day": x.isoformat(), "gas_usd_mmbtu": gas[x],
                         "heat_rate": None, "hub": "eia:henry_hub", "table": TABLES[1], "read": ""})
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "label": label, "named": bool(hubs), "words": words, "kind": kind,
                  "lacking": lacking, "n_days": n_days,
                  "asks": f"What implied heat rate did {label}'s day-ahead price give against Henry Hub gas over {words}? ({kind})"}


def numbers(rows):
    days = [r for r in rows if r["kind"] == "day"]
    gas = [r["gas_usd_mmbtu"] for r in rows if r["kind"] == "gas"]
    hi = max(days, key=lambda r: r["heat_rate"])      # a tie goes to the earliest day
    lo = min(days, key=lambda r: r["heat_rate"])
    dam = sum(r["dam_mean_usd"] for r in days) / len(days)
    gm = sum(gas) / len(gas)
    return {"days": len(days), "mean_heat_rate": sum(r["heat_rate"] for r in days) / len(days), "dam_mean_usd": dam, "gas_trading_days": len(gas),
            "gas_mean_usd": gm, "ratio_of_means": dam / gm, "high_heat_rate": hi["heat_rate"], "high_day": hi["day"],
            "low_heat_rate": lo["heat_rate"], "low_day": lo["day"]}


def _d(x):
    t = dt.date.fromisoformat(x)
    return f"{t.day} {t:%B %Y}"


def card(rows, meta, n):
    who = meta["label"]
    sub = (f"Over {meta['words']}, {who}'s day-ahead price gave an implied heat rate of {fmt(n['mean_heat_rate'], 2)} MMBtu per MWh against Henry "
           f"Hub gas, the mean of {fmt(n['days'], 0)} daily values; as a ratio of the means, USD {fmt(n['dam_mean_usd'], 2)} per MWh over USD "
           f"{fmt(n['gas_mean_usd'], 2)} per MMBtu, it is {fmt(n['ratio_of_means'], 2)}. Its highest day was {fmt(n['high_heat_rate'], 2)} on "
           f"{_d(n['high_day'])} and its lowest {fmt(n['low_heat_rate'], 2)} on {_d(n['low_day'])}"
           + ("" if meta["named"] else "; the question names no hub, so the hub average is read"))
    why = (f"The warehouse's own rule (the trader view's implied heat rate): each operating day's day-ahead daily mean at the hub "
           f"(ercot_all_hub_prices_history, hourly, Central prevailing time, read only when every hour is held) over Henry Hub's spot price "
           f"(eia_fuel_spot_prices, EIA) of that day, else of the newest trading day up to {GAS_BACK} days before. {meta['kind'][0].upper() + meta['kind'][1:]}. "
           f"The figure first given is the mean of the daily values; the ratio of the means divides the mean of the daily day-ahead means by "
           f"the mean of the {fmt(n['gas_trading_days'], 0)} Henry Hub trading days in the period, so a weekend does not repeat Friday's gas price. "
           + (f"Days with no value ({len(meta['lacking'])}): {', '.join(meta['lacking'][:10])}. " if meta["lacking"] else "")
           + "Left out: it is not any plant's heat rate, and it ignores the basis between Henry Hub, in Louisiana, and the gas a Texas plant burns, "
           "which the ERW does not hold.")
    days = [r for r in rows if r["kind"] == "day"]
    chart = {"kind": "line", "x_time": True, "x": [r["day"] + "T00:00:00Z" for r in days], "y_label": "MMBtu/MWh",
             "series": [{"name": f"{meta['label']} implied heat rate", "values": [round(r["heat_rate"], 2) for r in days]}]}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"Implied heat rate, {meta['words']}", "mean of the days", fmt(n["mean_heat_rate"], 2), "ratio of the means",
                                 fmt(n["ratio_of_means"], 2), "MMBtu per MWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, implied_heat_rate). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
days = d[d["kind"] == "day"]
gas = d.loc[d["kind"] == "gas", "gas_usd_mmbtu"]
print("days=%%d" %% len(days))
print("mean_heat_rate=%%.6f" %% days["heat_rate"].mean())
print("dam_mean_usd=%%.6f" %% days["dam_mean_usd"].mean())
print("gas_trading_days=%%d" %% len(gas))
print("gas_mean_usd=%%.6f" %% gas.mean())
print("ratio_of_means=%%.6f" %% (days["dam_mean_usd"].mean() / gas.mean()))
print("high_heat_rate=%%.6f" %% days["heat_rate"].max())
print("low_heat_rate=%%.6f" %% days["heat_rate"].min())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, implied_heat_rate: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring dam_mean_usd gas_usd_mmbtu heat_rate, replace force",
        'count if kind == "day"',
        'display "days=" r(N)',
        'summarize heat_rate if kind == "day"',
        'display "mean_heat_rate=" %12.6f r(mean)',
        'display "high_heat_rate=" %12.6f r(max)',
        'display "low_heat_rate=" %12.6f r(min)',
        'summarize gas_usd_mmbtu if kind == "gas"',
        'display "gas_mean_usd=" %12.6f r(mean)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23153, the fourteenth thirty's pe03, a trader's "Over 2025, how closely did daily Henry Hub settles track the daily average
# day-ahead price at ERCOT's North hub?", taken by the spot price answer and refused for naming ERCOT). How closely the two moved together is
# the Pearson correlation of the hub's day-ahead daily mean and Henry Hub's spot price on the same day, over the Henry Hub trading days of
# the period whose operating day is whole (a day carried from an earlier trading day is not a pair), and the correlation of their changes
# from one such day to the next. Henry Hub is EIA's daily spot price, not the NYMEX futures settlement, which the ERW does not hold: the
# card says so. The implied heat rate's own figures follow. The period is read as this answer reads it (99 percent of the days)
MATCH = [tuple(MATCH[0]) + ("track", "tracked", "tracking", "correlat", "move together", "moved together", "in step", "in lockstep", "co-move")] + list(MATCH[1:])
TRACK = re.compile(r"\btrack(?:ed|s|ing)?\b|\bcorrelat\w*|\bmove[ds]? together\b|\bmoving together\b|\bin (?:lock)?step\b|\bco-?mov\w*",
                   re.IGNORECASE)
AVOID = tuple(a for a in AVOID if a not in ("each day",))
_compute_153 = compute
_numbers_153 = numbers
_card_153 = card


def _corr_153(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    return sxy / (sxx * syy) ** 0.5


def compute(in_dir=None, question=None):      # noqa: F811
    track = TRACK.search(question or "") is not None
    if track and not re.search(r"\bhenry hub\b|\bgas\b", (question or "").lower()):
        raise NoData("the question asks how closely two prices moved and names no gas price; this answer sets an ERCOT hub's day-ahead price "
                     "beside Henry Hub's")
    rows, meta = _compute_153(in_dir, question)
    if track:
        pairs = [r for r in rows if r["kind"] == "day" and r["gas_day"] == r["day"]]
        if len(pairs) < 20:
            raise NoData(f"{meta['words']} holds {len(pairs)} Henry Hub trading days with a whole operating day at the hub; this answer sets the two "
                         "side by side over at least 20")
        for r in rows:
            r["pair"] = int(r["kind"] == "day" and r["gas_day"] == r["day"])
        meta["track"] = True
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_153(rows)
    pairs = sorted((r for r in rows if r.get("pair")), key=lambda r: r["day"])
    if pairs:
        p = [r["dam_mean_usd"] for r in pairs]
        g = [r["gas_usd_mmbtu"] for r in pairs]
        dp = [b - a for a, b in zip(p, p[1:])]
        dg = [b - a for a, b in zip(g, g[1:])]
        out.update({"pair_days": len(pairs), "corr_levels": round(_corr_153(p, g), 6), "corr_changes": round(_corr_153(dp, dg), 6)})
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_153(rows, meta, n)
    if not meta.get("track"):
        return out
    r, c = n["corr_levels"], n["corr_changes"]

    def how(x):
        a = abs(x)
        word = "closely" if a >= 0.7 else "loosely" if a >= 0.4 else "weakly" if a >= 0.2 else "hardly at all"
        return word + (" and in opposite directions" if x < 0 and a >= 0.2 else "")
    lead = (f"Over {meta['words']}, the daily day-ahead average at {meta['label']} and Henry Hub's daily spot price moved together {how(r)}: "
            f"their correlation was {fmt(r, 2)} over the {fmt(n['pair_days'], 0)} Henry Hub trading days with a whole operating day at the hub "
            f"(1 is in lockstep, 0 unrelated), and that of their changes from one such day to the next {fmt(c, 2)}. ")
    out["subtitle"] = lead + out["subtitle"]
    out["why"] = (f"How closely they moved is the Pearson correlation of the hub's day-ahead daily mean and Henry Hub's price of the same day, over "
                  "the trading days only (a weekend or holiday that carries Friday's gas price is not a pair), and of the two series' changes from "
                  "one trading day to the next, which a shared trend over the year does not lift. Henry Hub here is EIA's daily spot price "
                  "(eia_fuel_spot_prices), not the NYMEX futures settlement, which the ERW does not hold. " + out["why"])
    return out


PY = PY + '''if "pair" in d.columns:      # session 23153: the same-day pairs, their correlation and that of their changes
    p = d[(d["kind"] == "day") & (d["pair"] == 1)].sort_values("day")
    print("pair_days=%d" % len(p))
    print("corr_levels=%.6f" % p["dam_mean_usd"].corr(p["gas_usd_mmbtu"]))
    print("corr_changes=%.6f" % p["dam_mean_usd"].diff().corr(p["gas_usd_mmbtu"].diff()))
'''


# chain 910 (session 23189, the sixteenth thirty's re03, "In which month of 2025 was the implied heat rate at ERCOT's North hub highest, using
# Henry Hub gas?", taken by the spot price answer and refused for naming ERCOT: "which month" was in this answer's AVOID). The months of a
# year named are ranked: each month's implied heat rate is the mean of its daily values (as the period's own figure is), over the days that
# have one; the highest month leads, or the lowest when only the lowest is asked, and every month's figure is given. A span of months or a
# month named is not ranked (it is refused by name: this ranks the months of a year)
MONTHS_ASKED_189 = re.compile(r"\b(?:(?:in )?(?:which|what) months?|by month|each month|every month|month by month|(?:highest|lowest|dearest|"
                              r"cheapest) months?|months? (?:with|had|was|were) the (?:highest|lowest))\b", re.IGNORECASE)
AVOID = tuple(a for a in AVOID if a not in ("which month", "by month", "each month"))
_compute_189 = compute
_numbers_189 = numbers
_card_189 = card


def compute(in_dir=None, question=None):      # noqa: F811
    by_month = MONTHS_ASKED_189.search(question or "") is not None
    rows, meta = _compute_189(in_dir, question)
    if by_month:
        if not re.fullmatch(r"(?:19|20)\d\d", meta["words"]):
            raise NoData(f"the question asks for the months of {meta['words']}; this answer ranks the months of a calendar year")
        for r in rows:
            r["month"] = r["day"][:7] if r["kind"] == "day" else None
        ql = (question or "").lower()
        meta["by_month"] = "low" if re.search(r"\blowest\b|\bleast\b|\bsmallest\b", ql) and not re.search(r"\bhighest\b|\bmost\b|\blargest\b", ql) else "high"
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_189(rows)
    days = [r for r in rows if r["kind"] == "day" and r.get("month")]
    if not days:
        return out
    by = {}
    for r in days:
        by.setdefault(r["month"], []).append(r["heat_rate"])
    means = {m: sum(v) / len(v) for m, v in sorted(by.items())}
    hi, lo = max(means, key=means.get), min(means, key=means.get)
    out.update({"months": len(means), "month_high": hi, "month_high_heat_rate": round(means[hi], 6), "month_high_days": len(by[hi]),
                "month_low": lo, "month_low_heat_rate": round(means[lo], 6), "month_low_days": len(by[lo])})
    for m, v in means.items():
        out[f"heat_rate_{m.replace('-', '_')}"] = round(v, 6)
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_189(rows, meta, n)
    if not meta.get("by_month") or "month_high" not in n:
        return out
    name = lambda m: f"{calendar.month_name[int(m[5:])]} {m[:4]}"      # noqa: E731
    first, second = ("high", "low") if meta["by_month"] == "high" else ("low", "high")
    word = {"high": "highest", "low": "lowest"}
    out["subtitle"] = (f"In {meta['words']}, {meta['label']}'s implied heat rate against Henry Hub gas was {word[first]} in {name(n['month_' + first])}, "
                       f"{fmt(n['month_' + first + '_heat_rate'], 2)} MMBtu per MWh (the mean of its {fmt(n['month_' + first + '_days'], 0)} daily values), "
                       f"and {word[second]} in {name(n['month_' + second])}, {fmt(n['month_' + second + '_heat_rate'], 2)}; over the year, "
                       f"{fmt(n['mean_heat_rate'], 2)}" + ("" if meta["named"] else "; the question names no hub, so the hub average is read"))
    months = sorted(k for k in n if re.fullmatch(r"heat_rate_\d{4}_\d\d", k))
    out["why"] = ("By month, MMBtu per MWh, each the mean of the month's daily values: "
                  + "; ".join(f"{calendar.month_abbr[int(k[-2:])]} {fmt(n[k], 2)}" for k in months) + ". " + out["why"])
    return out


PY = PY + '''if "month" in d.columns and d["month"].notna().any():      # session 23189: the months ranked by the mean of their daily values
    m = d[d["kind"] == "day"].groupby("month")["heat_rate"].mean()
    print("months=%d" % len(m))
    print("month_high_heat_rate=%.6f" % m.max())
    print("month_low_heat_rate=%.6f" % m.min())
    for k, v in m.items():
        print("heat_rate_%s=%.6f" % (k.replace("-", "_"), v))
'''
