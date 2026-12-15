"""Research answer: what an ERCOT reserve (ancillary service) product cleared at on average in one year against another.

Chain 910 (session 23011, the thirty's l05). ERCOT's day-ahead market clearing price for capacity (MCPC) of one reserve
product, as the ERW's daily roll-up of ERCOT's hourly prices holds it (ercot_as_prices_daily, variable mcpc_dam_mean,
docs/methods/ercot_as_prices_rollup.md): each local operating day's mean of its hours, in USD per MW per hour (the payment
for 1 MW of capacity held for one hour; not USD per MWh). The question names the product (Regulation Up, Regulation Down,
Responsive Reserve, Non-Spin or ECRS, one) and two years, or one year (read against the year before), or none (the latest
whole year held against the year before, said). A year's figure is the plain mean of its daily means, as the roll-up's
note reads a year; it differs from the mean of every hour only through the two clock-change days of 23 and 25 hours. A
year is answered only when the table holds every one of its days for the product and at least 99 percent of its hours;
otherwise the answer names the days lacking. Real-time reserve prices are not held and not read.
"""

import datetime as dt
import os
import re

from research_common import HOUR_OF_DAY, NoData, callout, do_file, fmt, pct_of, read_table, table_line

NAME = "ercot_as_price_year"
TITLE = "AN ERCOT RESERVE PRICE, ONE YEAR AGAINST ANOTHER"
ASKS = ("What did an ERCOT reserve product (Regulation Up, Regulation Down, Responsive Reserve, Non-Spin or ECRS) clear at on average in the "
        "day-ahead market in one year against another, in USD per MW per hour?")
EXAMPLE = "What did regulation up pay on average in ERCOT in 2025 against 2024, in dollars per MW per hour?"
# the products as ERCOT's table names them, and the words a person types for each (matched on the question with hyphens read as spaces)
PRODUCTS = {"REGUP": ("Regulation Up", ("regulation up", "reg up", "regup")),
            "REGDN": ("Regulation Down", ("regulation down", "reg down", "regdn", "regdown")),
            "RRS": ("Responsive Reserve", ("responsive reserve", " rrs ")),
            "NSPIN": ("Non-Spin", ("non spin", "nonspin", "nspin")),
            "ECRS": ("ERCOT Contingency Reserve Service (ECRS)", (" ecrs ", "contingency reserve"))}
# four groups: the ERCOT hub price answer holds three of these words when a question says "day-ahead price", and a reserve
# product's clearing price is not a hub's energy price; the last group repeats the product so that the product decides
MATCH = [("regulation up", "regulation down", "regulation-up", "regulation-down", "reg up", "reg down", "reg-up", "reg-down", "regup", "regdn",
          "regulation service", "responsive reserve", " rrs ", "non-spin", "non spin", "nonspin", " ecrs ", "contingency reserve", "ancillary"),
         ("ercot", "texas"),
         ("pay", "paid", "price", "clear", "cost", "average", "mean", "mcpc", "worth", "fetch"),
         ("regulation", "reg", "reserve", "spin", "ecrs", "rrs", "ancillary")]
AVOID = ("batter", "storage", "forecast", "carbon", "co2", "premium", " hub", "procure", "quantit", "how many mw", "how much capacity", "requirement",
         "award", "offer", "deploy", "reserve margin", "planning reserve", "median", "percentile", "quartile", "highest", "lowest", "maximum", "minimum",
         "spike", " peak", "which month", "what month", "which day", "what day", "how many hours", "how many days", "hours above", "hours below",
         "month by month", "each month", "monthly", "by month", "daily", "each day", "quarter", "storm", " uri ", "summer", "winter") + HOUR_OF_DAY
PLACES = {"ercot", "texas"}
COVERS = {"price", "pay", "cost"}
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["ercot_as_prices_daily"]
CSV_NAME = "erw_2026_research_ercot_as_price_year.csv"


def read_question(question):
    """(product code, the years named): read from the question's words, or NoData."""
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    if " real time " in q or "realtime" in q or " rtm " in q:
        raise NoData("ERCOT's real-time reserve prices are not held; the day-ahead market clearing price for capacity is (ercot_as_prices_daily)")
    found = [code for code, (_, ws) in PRODUCTS.items() if any(w in q for w in ws)]
    if not found:
        raise NoData("the question names no reserve product this answer reads; the table holds Regulation Up, Regulation Down, Responsive Reserve, "
                     "Non-Spin and ECRS, and this answer reads one")
    if len(found) > 1:
        raise NoData("the question names more than one reserve product; this answer reads one")
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) > 2:
        raise NoData("the question names more than two years; this answer reads one year against the year before, or two years named")
    if not years and re.search(r"\b(this year|year to date|so far|ytd)\b", q):
        raise NoData("this year is not whole in the table; this answer reads whole years, every day held")
    return found[0], [int(y) for y in years]


def days_of(year):
    d, out = dt.date(year, 1, 1), []
    while d.year == year:
        out.append(d.isoformat())
        d += dt.timedelta(days=1)
    return out


def spans(days):
    """Days in a row as "1 January to 9 June 2023", for a sentence naming the days lacking (at most four runs)."""
    runs, ds = [], [dt.date.fromisoformat(x) for x in sorted(days)]
    for d in ds:
        if runs and (d - runs[-1][1]).days == 1:
            runs[-1][1] = d
        else:
            runs.append([d, d])
    say = lambda d: f"{d.day} {d.strftime('%B')}"      # noqa: E731
    out = [say(a) if a == b else f"{say(a)} to {say(b)}" for a, b in runs[:4]]
    return ", ".join(out) + (" and other days" if len(runs) > 4 else "") + f" {ds[0].year}"


def compute(in_dir=None, question=None):
    code, years = read_question(question)
    name = PRODUCTS[code][0]
    d = read_table("ercot_as_prices_daily", in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                   keep=lambda c: (c["entity"] == f"ercot:{code}") & c["variable"].isin(["mcpc_dam_mean", "mcpc_dam_hours", "mcpc_dam_hours_in_day"]))
    if d.empty:
        raise NoData(f"no rows of {name} in ercot_as_prices_daily")
    if d.duplicated(["variable", "ts_utc"]).any():
        raise NoData("the table holds more than one row for a day and a statistic; it is not read")
    by = {}
    for _, r in d.iterrows():
        by.setdefault(r["ts_utc"][:10], {})[r["variable"]] = (float(r["value"]), r["retrieved_at"])
    held = sorted(k for k, v in by.items() if "mcpc_dam_mean" in v)
    first, last = held[0], held[-1]
    span = f"the table holds {name} from {dt.date.fromisoformat(first).strftime('%d %B %Y').lstrip('0')} to {dt.date.fromisoformat(last).strftime('%d %B %Y').lstrip('0')}"

    def lacking(y):
        return [x for x in days_of(y) if "mcpc_dam_mean" not in by.get(x, {})]

    kind = "the years named"
    one_named = len(years) == 1
    if not years:
        whole = [y for y in range(int(first[:4]), int(last[:4]) + 1) if not lacking(y)]
        if not whole:
            raise NoData(f"no whole year of {name} is held; {span}")
        years, kind = [whole[-1] - 1, whole[-1]], "no year was named: the latest whole year held against the year before"
    elif len(years) == 1:
        years, kind = [years[0] - 1, years[0]], "one year was named: it is read against the year before"
    rows = []
    alone = None
    for y in sorted(years, reverse=True):      # the later year first, so a refusal names the year asked before the year it is read against
        gone = lacking(y)
        if gone and one_named and y == min(years):
            # chain 910 (session 23023, the third thirty's y03): one year was asked, and the year the answer sets beside it is not held
            # whole. The year asked is given alone and the card says why; it was refused, which the question had not earned
            alone = (f"{y} is held for {len(days_of(y)) - len(gone)} of its {len(days_of(y))} days"
                     + (f" (lacking {spans(gone)})" if len(gone) < len(days_of(y)) else "") + ", so no year is set beside it")
            continue
        if gone:
            raise NoData(f"{name} is not held for every day of {y}: {len(days_of(y)) - len(gone)} of its {len(days_of(y))} days are held"
                         + (f", lacking {spans(gone)}" if len(gone) < len(days_of(y)) else "") + f"; {span}")
    if alone:
        years, kind = [max(years)], "one year was named: the year before is not held whole, so it is given alone"
    for y in sorted(years):
        for x in days_of(y):
            b = by[x]
            if "mcpc_dam_hours" not in b or "mcpc_dam_hours_in_day" not in b:
                raise NoData(f"the count of hours of {name} on {x} is not held, so the day cannot be shown whole")
            rows.append({"year": y, "day": x, "product": code, "mcpc_dam_mean": b["mcpc_dam_mean"][0], "hours": int(b["mcpc_dam_hours"][0]),
                         "hours_in_day": int(b["mcpc_dam_hours_in_day"][0]), "table": TABLES[0], "read": max(v[1] for v in b.values())})
        got, has = sum(r["hours"] for r in rows if r["year"] == y), sum(r["hours_in_day"] for r in rows if r["year"] == y)
        if got < 0.99 * has:
            raise NoData(f"the table holds {got:,} of the {has:,} hours of {name} in {y}, under 99 percent")
    short = [r["day"] for r in rows if r["hours"] < r["hours_in_day"]]
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "name": name, "kind": kind, "short": short, "alone": alone,
                  "asks": (f"What did {name} clear at on average in ERCOT's day-ahead market in {years[0]}, in USD per MW per hour (the mean of the "
                           f"year's daily means)? ({kind})" if alone else
                           f"What did {name} clear at on average in ERCOT's day-ahead market in {years[1]} against {years[0]}, in USD per MW per hour "
                           f"(the mean of each year's daily means)? ({kind})")}


def numbers(rows):
    ys = sorted({r["year"] for r in rows})
    if len(ys) == 1:      # session 23023: one year given alone
        return {"year_b": ys[0], "mean_b": round(sum(r["mcpc_dam_mean"] for r in rows) / len(rows), 6), "days_b": len(rows),
                "hours_b": sum(r["hours"] for r in rows)}
    ya, yb = ys
    a, b = [r for r in rows if r["year"] == ya], [r for r in rows if r["year"] == yb]
    ma, mb = sum(r["mcpc_dam_mean"] for r in a) / len(a), sum(r["mcpc_dam_mean"] for r in b) / len(b)
    pct = pct_of(mb, ma)
    return {"year_a": ya, "mean_a": round(ma, 6), "days_a": len(a), "hours_a": sum(r["hours"] for r in a),
            "year_b": yb, "mean_b": round(mb, 6), "days_b": len(b), "hours_b": sum(r["hours"] for r in b),
            "change_usd": round(mb - ma, 6), "change_pct": round(pct, 6) if pct is not None else None}


def card(rows, meta, n):
    name = meta["name"]
    if "year_a" not in n:      # session 23023 (y03): the year asked, alone
        short = (f" {len(meta['short'])} days hold fewer hours than they have; their means are of the hours held, not filled." if meta["short"] else "")
        sub = (f"{name} in ERCOT's day-ahead market paid an average of USD {fmt(n['mean_b'], 2)} per MW per hour in {n['year_b']}; "
               f"{meta['alone']}")
        why = (f"ERCOT's day-ahead market clearing price for capacity (MCPC) of {name}, from the ERW's daily roll-up of ERCOT's hourly prices "
               "(ercot_as_prices_daily, variable mcpc_dam_mean; docs/methods/ercot_as_prices_rollup.md). The year's figure is the plain mean of its "
               f"daily means, every day of the year held: {fmt(n['days_b'], 0)} days and {fmt(n['hours_b'], 0)} hours in {n['year_b']}, each day the "
               f"mean of its hours on ERCOT's Central clock.{short} USD per MW per hour is the payment for 1 MW of capacity held for one hour; it is "
               "not USD per MWh. Left out: ERCOT's real-time reserve prices (not held), the MW ERCOT bought, whether a given offer cleared, and any "
               f"energy sold or bought when a reserve is deployed. ({meta['kind'].capitalize()}.)")
        chart = {"kind": "bars_free", "x": [str(n["year_b"])], "x_label": f"Year, ERCOT day-ahead market, {name}",
                 "series": [{"name": f"{name}, mean of the daily means, USD per MW per hour", "type": "bar", "unit": "USD/MW-hour",
                             "values": [round(n["mean_b"], 4)]}], "y_left_label": "USD per MW per hour", "decimals": 2}
        return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
                "callouts": [callout(name + ", day-ahead", str(n["year_b"]), f"USD {fmt(n['mean_b'], 2)}", "the year before", "not held whole",
                                     "per MW per hour")]}
    way = "more" if n["change_usd"] > 0 else "less"
    sub = (f"{name} in ERCOT's day-ahead market paid an average of USD {fmt(n['mean_b'], 2)} per MW per hour in {n['year_b']} against USD "
           f"{fmt(n['mean_a'], 2)} in {n['year_a']}" + (f", USD {fmt(abs(n['change_usd']), 2)} {way}" if n["change_usd"] else ", the same"))
    pct = (f" The change is {'+' if n['change_pct'] > 0 else ''}{fmt(n['change_pct'], 1)} percent." if n["change_pct"] is not None and n["change_usd"] else "")
    short = (f" {len(meta['short'])} days hold fewer hours than they have ({', '.join(meta['short'][:6])}{' and others' if len(meta['short']) > 6 else ''}); "
             "their means are of the hours held, not filled." if meta["short"] else "")
    why = (f"ERCOT's day-ahead market clearing price for capacity (MCPC) of {name}, from the ERW's daily roll-up of ERCOT's hourly prices "
           "(ercot_as_prices_daily, variable mcpc_dam_mean; docs/methods/ercot_as_prices_rollup.md). Each year's figure is the plain mean of its "
           f"daily means, every day of the year held: {fmt(n['days_a'], 0)} days and {fmt(n['hours_a'], 0)} hours in {n['year_a']}, "
           f"{fmt(n['days_b'], 0)} days and {fmt(n['hours_b'], 0)} hours in {n['year_b']}, each day the mean of its hours on ERCOT's Central clock. "
           f"It differs from the mean of every hour only through the two clock-change days of 23 and 25 hours.{short}{pct} USD per MW per hour is the "
           "payment for 1 MW of capacity held for one hour; it is not USD per MWh. Left out: ERCOT's real-time reserve prices (not held), the MW ERCOT "
           f"bought, whether a given offer cleared, and any energy sold or bought when a reserve is deployed. ({meta['kind'].capitalize()}.)")
    chart = {"kind": "bars_free", "x": [str(n["year_a"]), str(n["year_b"])], "x_label": f"Year, ERCOT day-ahead market, {name}",
             "series": [{"name": f"{name}, mean of the daily means, USD per MW per hour", "type": "bar", "unit": "USD/MW-hour",
                         "values": [round(n["mean_a"], 4), round(n["mean_b"], 4)]}],
             "y_left_label": "USD per MW per hour", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(name + ", day-ahead", str(n["year_a"]), f"USD {fmt(n['mean_a'], 2)}", str(n["year_b"]), f"USD {fmt(n['mean_b'], 2)}",
                                 "per MW per hour")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, ercot_as_price_year). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
ys = sorted(d["year"].unique())
if len(ys) == 1:      # one year given alone: the year before was not held whole
    print("year_b=%%d" %% ys[0])
    print("mean_b=%%.6f" %% d["mcpc_dam_mean"].mean())
    print("days_b=%%d" %% len(d))
    print("hours_b=%%d" %% d["hours"].sum())
    raise SystemExit(0)
ya, yb = ys
a, b = d[d["year"] == ya], d[d["year"] == yb]
ma, mb = a["mcpc_dam_mean"].mean(), b["mcpc_dam_mean"].mean()
print("year_a=%%d" %% ya)
print("mean_a=%%.6f" %% ma)
print("days_a=%%d" %% len(a))
print("hours_a=%%d" %% a["hours"].sum())
print("year_b=%%d" %% yb)
print("mean_b=%%.6f" %% mb)
print("days_b=%%d" %% len(b))
print("hours_b=%%d" %% b["hours"].sum())
print("change_usd=%%.6f" %% (mb - ma))
if ma != 0:
    print("change_pct=%%.6f" %% ((mb - ma) / ma * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, ercot_as_price_year: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring year mcpc_dam_mean hours hours_in_day, replace force",
        "summarize year",
        "local ya = r(min)",
        "local yb = r(max)",
        "summarize mcpc_dam_mean if year == `ya'",
        "local ma = r(mean)",
        'display "year_a=" `ya\'',
        'display "mean_a=" %12.6f `ma\'',
        'display "days_a=" r(N)',
        "summarize mcpc_dam_mean if year == `yb'",
        "local mb = r(mean)",
        'display "year_b=" `yb\'',
        'display "mean_b=" %12.6f `mb\'',
        'display "days_b=" r(N)',
        'display "change_usd=" %12.6f `mb\' - `ma\'',
        'display "change_pct=" %12.6f (`mb\' - `ma\') / `ma\' * 100',
        "summarize hours if year == `ya'",
        'display "hours_a=" r(sum)',
        "summarize hours if year == `yb'",
        'display "hours_b=" r(sum)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23128, the thirteenth thirty's oa03, a battery operator's "What did ERCOT's Regulation Up clear at on average in August
# 2025, against August 2024?", given no answer: a month was not a period this answer read). One month named with its year is read against
# the same month a year before, or against the same month of the other year named; each month is read only with every one of its days held
# and 99 percent of its hours, its figure the plain mean of its daily means, as a year's is. Two different months are refused by name
ANY_MONTH = True
_MONTHS_128 = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
_MONTH_RE_128 = re.compile(r"\b(" + "|".join(_MONTHS_128) + r")\b(?:,? (?:of )?((?:19|20)\d\d))?")
_compute_128 = compute
_card_128 = card


def _month_asked(question):
    """(month number, [years]) when the question names a month, else None."""
    q = re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())
    found = [(m.group(1), m.group(2)) for m in _MONTH_RE_128.finditer(q) if not (m.group(1) == "may" and not m.group(2))]
    if not found:
        return None
    if len({m for m, _ in found}) > 1:
        raise NoData("the question names two different months; this answer reads one month against the same month of another year")
    years = sorted({int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b", q)})
    if not years:
        raise NoData(f"the question names {found[0][0].capitalize()} without its year; this answer reads a month it can date")
    if len(years) > 2:
        raise NoData("the question names more than two years; this answer reads one month against the same month of another year")
    return _MONTHS_128.index(found[0][0]) + 1, years


def compute(in_dir=None, question=None):      # noqa: F811
    asked = _month_asked(question)
    if asked is None:
        return _compute_128(in_dir, question)
    mon, years = asked
    code, _ = read_question(re.sub(r"\b(?:19|20)\d\d\b", " ", question))
    name = PRODUCTS[code][0]
    if len(years) == 1:
        years, kind = [years[0] - 1, years[0]], "one month was named: it is read against the same month a year before"
    else:
        kind = "the month named in the two years named"
    d = read_table("ercot_as_prices_daily", in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                   keep=lambda c: (c["entity"] == f"ercot:{code}") & c["variable"].isin(["mcpc_dam_mean", "mcpc_dam_hours", "mcpc_dam_hours_in_day"]))
    if d.empty:
        raise NoData(f"no rows of {name} in ercot_as_prices_daily")
    if d.duplicated(["variable", "ts_utc"]).any():
        raise NoData("the table holds more than one row for a day and a statistic; it is not read")
    by = {}
    for _, r in d.iterrows():
        by.setdefault(r["ts_utc"][:10], {})[r["variable"]] = (float(r["value"]), r["retrieved_at"])
    rows = []
    label = dt.date(2000, mon, 1).strftime("%B")
    for y in sorted(years, reverse=True):
        days = [x for x in days_of(y) if int(x[5:7]) == mon]
        gone = [x for x in days if "mcpc_dam_mean" not in by.get(x, {})]
        if gone:
            raise NoData(f"{name} is not held for every day of {label} {y}: {len(days) - len(gone)} of its {len(days)} days are held"
                         + (f", lacking {spans(gone)}" if len(gone) < len(days) else ""))
        for x in days:
            b = by[x]
            if "mcpc_dam_hours" not in b or "mcpc_dam_hours_in_day" not in b:
                raise NoData(f"the count of hours of {name} on {x} is not held, so the day cannot be shown whole")
            rows.append({"year": y, "month": f"{y}-{mon:02d}", "day": x, "product": code, "mcpc_dam_mean": b["mcpc_dam_mean"][0],
                         "hours": int(b["mcpc_dam_hours"][0]), "hours_in_day": int(b["mcpc_dam_hours_in_day"][0]), "table": TABLES[0],
                         "read": max(v[1] for v in b.values())})
        got = sum(r["hours"] for r in rows if r["year"] == y)
        has = sum(r["hours_in_day"] for r in rows if r["year"] == y)
        if got < 0.99 * has:
            raise NoData(f"the table holds {got:,} of the {has:,} hours of {name} in {label} {y}, under 99 percent")
    rows.sort(key=lambda r: r["day"])
    short = [r["day"] for r in rows if r["hours"] < r["hours_in_day"]]
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "name": name, "kind": kind, "short": short, "alone": None,
                  "month": label,
                  "asks": f"What did {name} clear at on average in ERCOT's day-ahead market in {label} {max(years)}, against {label} {min(years)}?"}


def card(rows, meta, n):      # noqa: F811
    out = _card_128(rows, meta, n)
    mon = meta.get("month")
    if not mon or "year_a" not in n:
        return out
    ya, yb = n["year_a"], n["year_b"]
    out["title"] = "AN ERCOT RESERVE PRICE, ONE MONTH AGAINST THE SAME MONTH OF ANOTHER YEAR"
    out["subtitle"] = out["subtitle"].replace(f"per MW per hour in {yb} against USD {fmt(n['mean_a'], 2)} in {ya}",
                                              f"per MW per hour in {mon} {yb} against USD {fmt(n['mean_a'], 2)} in {mon} {ya}", 1)
    out["why"] = (out["why"].replace("Each year's figure is the plain mean of its daily means, every day of the year held",
                                     "Each month's figure is the plain mean of its daily means, every day of the month held")
                  .replace(f"hours in {ya},", f"hours in {mon} {ya},").replace(f"hours in {yb}, each", f"hours in {mon} {yb}, each")
                  .replace("It differs from the mean of every hour only through the two clock-change days of 23 and 25 hours.",
                           "It differs from the mean of every hour only on a clock-change day of 23 or 25 hours, where the month holds one."))
    out["chart"]["x"] = [f"{mon} {ya}", f"{mon} {yb}"]
    out["chart"]["x_label"] = f"Month, ERCOT day-ahead market, {meta['name']}"
    out["callouts"] = [callout(meta["name"] + ", day-ahead", f"{mon} {ya}", f"USD {fmt(n['mean_a'], 2)}", f"{mon} {yb}", f"USD {fmt(n['mean_b'], 2)}",
                               "per MW per hour")]
    return out


# chain 910 (session 23144, the fourteenth thirty's pa02, a battery operator's "From June to August 2025, what did ERCOT's contingency reserve
# service (ECRS) clear at on average, per MW per hour?", refused as two different months). A span of whole months named ("June to August
# 2025", "December 2024 to February 2025", research_common.month_span) is read as one month is: against the same months a year before, each
# span only with every one of its days held and 99 percent of its hours, its figure the plain mean of its daily means
from research_common import MONTH_NAMES as _MN_144, month_span as _month_span_144      # noqa: E402

_compute_144 = compute
_card_144 = card


def _span_words_144(months):
    a, b = months[0], months[-1]
    t = lambda ym: _MN_144[int(ym[5:7]) - 1].title()      # noqa: E731
    return f"{t(a)} to {t(b)} {b[:4]}" if a[:4] == b[:4] else f"{t(a)} {a[:4]} to {t(b)} {b[:4]}"


def compute(in_dir=None, question=None):      # noqa: F811
    span = _month_span_144(question)
    if span is None:
        return _compute_144(in_dir, question)
    months = span[2]
    before = [f"{int(m[:4]) - 1}{m[4:]}" for m in months]
    code, _ = read_question(re.sub(r"\b(?:19|20)\d\d\b", " ", question))
    name = PRODUCTS[code][0]
    d = read_table("ercot_as_prices_daily", in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                   keep=lambda c: (c["entity"] == f"ercot:{code}") & c["variable"].isin(["mcpc_dam_mean", "mcpc_dam_hours", "mcpc_dam_hours_in_day"]))
    if d.empty:
        raise NoData(f"no rows of {name} in ercot_as_prices_daily")
    if d.duplicated(["variable", "ts_utc"]).any():
        raise NoData("the table holds more than one row for a day and a statistic; it is not read")
    by = {}
    for _, r in d.iterrows():
        by.setdefault(r["ts_utc"][:10], {})[r["variable"]] = (float(r["value"]), r["retrieved_at"])
    yb = int(months[-1][:4])
    rows = []
    for ms, y in ((months, yb), (before, yb - 1)):
        lab = _span_words_144(ms)
        days = [x for m in ms for x in days_of(int(m[:4])) if x[:7] == m]
        gone = [x for x in days if "mcpc_dam_mean" not in by.get(x, {})]
        if gone:
            raise NoData(f"{name} is not held for every day of {lab}: {len(days) - len(gone)} of its {len(days)} days are held"
                         + (f", lacking {spans(gone)}" if len(gone) < len(days) and len({g[:4] for g in gone}) == 1 else ""))
        part = []
        for x in days:
            b = by[x]
            if "mcpc_dam_hours" not in b or "mcpc_dam_hours_in_day" not in b:
                raise NoData(f"the count of hours of {name} on {x} is not held, so the day cannot be shown whole")
            part.append({"year": y, "month": x[:7], "day": x, "product": code, "mcpc_dam_mean": b["mcpc_dam_mean"][0],
                         "hours": int(b["mcpc_dam_hours"][0]), "hours_in_day": int(b["mcpc_dam_hours_in_day"][0]), "table": TABLES[0],
                         "read": max(v[1] for v in b.values())})
        got, has = sum(r["hours"] for r in part), sum(r["hours_in_day"] for r in part)
        if got < 0.99 * has:
            raise NoData(f"the table holds {got:,} of the {has:,} hours of {name} in {lab}, under 99 percent")
        rows += part
    rows.sort(key=lambda r: r["day"])
    short = [r["day"] for r in rows if r["hours"] < r["hours_in_day"]]
    la, lb = _span_words_144(before), _span_words_144(months)
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "name": name, "short": short, "alone": None, "span": (la, lb),
                  "kind": "a span of months was named: it is read against the same months a year before",
                  "asks": f"What did {name} clear at on average in ERCOT's day-ahead market over {lb}, against {la}?"}


def card(rows, meta, n):      # noqa: F811
    out = _card_144(rows, meta, n)
    if not meta.get("span") or "year_a" not in n:
        return out
    la, lb = meta["span"]
    ya, yb = n["year_a"], n["year_b"]
    out["title"] = "AN ERCOT RESERVE PRICE, A SPAN OF MONTHS AGAINST THE SAME MONTHS A YEAR BEFORE"
    out["subtitle"] = out["subtitle"].replace(f"per MW per hour in {yb} against USD {fmt(n['mean_a'], 2)} in {ya}",
                                              f"per MW per hour over {lb} against USD {fmt(n['mean_a'], 2)} over {la}", 1)
    out["why"] = (out["why"].replace("Each year's figure is the plain mean of its daily means, every day of the year held",
                                     "Each span's figure is the plain mean of its daily means, every day of its months held")
                  .replace(f"hours in {ya},", f"hours in {la},", 1).replace(f"hours in {yb}, each", f"hours in {lb}, each", 1)
                  .replace("It differs from the mean of every hour only through the two clock-change days of 23 and 25 hours.",
                           "It differs from the mean of every hour only on a clock-change day of 23 or 25 hours, where the span holds one."))
    out["chart"]["x"] = [la, lb]
    out["chart"]["x_label"] = f"Months, ERCOT day-ahead market, {meta['name']}"
    out["callouts"] = [callout(meta["name"] + ", day-ahead", la, f"USD {fmt(n['mean_a'], 2)}", lb, f"USD {fmt(n['mean_b'], 2)}", "per MW per hour")]
    return out
