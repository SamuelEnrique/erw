"""Research answer: at which ERCOT trading hub the daily gap between the dearest and the cheapest real-time hours was widest.

Chain 910 (14 December 2026, the thirty's v01, a storage developer's question). ERCOT's real-time settlement point prices
at its four trading hubs (North, Houston, South, West; ercot_all_hub_prices_history, market ercot_rtm, each 15-minute
interval, USD per MWh). For each hub and each day on ERCOT's own clock (Central prevailing time): an hour's price is the
plain mean of the 15-minute intervals held in it; the day's gap is the mean of its N dearest hours less the mean of its N
cheapest (N from the question, one to eight; four when it names none); the hub's figure is the plain mean of the daily
gaps. The period is a calendar year named, or the twelve whole months to the latest whole month held. A period is
answered only when it is over and every hub holds at least 99 percent of its 15-minute intervals; a day counts only when
every hub holds at least 23 of its hours, so that the four hubs are compared over the same days. The hub average
(HB_HUBAVG) and the bus average are not hubs a project sits at and are not ranked. The gap is a spread of prices, not
what a battery earned: it takes the dearest and cheapest hours as known, and leaves out round-trip losses, the limit of
one cycle, charging that does not fit the day, ancillary services and any node's difference from its hub.

Chain 910 (session 23064, the seventh thirty's ib03): a question that names the day-ahead price is read on ERCOT's hourly day-ahead
settlement point prices (market ercot_dam, 24 a day; 99 percent of a month's hours at every hub), the same days and the same gap. "The
highest and the lowest hour" is one hour at each end. A highest and a lowest price with no day named is refused by name: it may be a
period's own highest and lowest hour.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "battery_spread_hubs"
TITLE = "THE DAILY PRICE GAP AT ERCOT'S HUBS, DEAREST HOURS AGAINST CHEAPEST"
ASKS = ("At which ERCOT trading hub (North, Houston, South or West) was the average daily gap between the dearest and the cheapest real-time (or day-ahead) hours "
        "widest, over a year named or the last twelve whole months, and how wide was it?")
EXAMPLE = "Over the last twelve months, which ERCOT hub had the widest average daily gap between its four dearest and its four cheapest real-time hours?"
# four groups, one more than the hub price answer (ERCOT, hub, price), which gives means and not a daily gap
MATCH = [("ercot", "texas"), ("hub",), ("gap", "spread", "difference", "apart"),
         ("dearest", "cheapest", "most expensive", "least expensive", "highest hours", "lowest hours", "top hours", "bottom hours", "top and bottom",
          "highest-priced", "lowest-priced", "highest priced", "lowest priced",
          # chain 910 (session 23064, the seventh thirty's ib03): "the highest and the lowest day-ahead hour ... on an average day"
          "highest and the lowest", "highest and lowest", "lowest and the highest", "lowest and highest")]
AVOID = ("forecast", "carbon", "premium", "node", "retail", "evening", "midday", "revenue", "earn", "batteries were added")
PLACES = {"texas", "ercot", "houston"}
COVERS = {"price"}
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["ercot_all_hub_prices_history"]
HUBS = {"HB_NORTH": "North", "HB_HOUSTON": "Houston", "HB_SOUTH": "South", "HB_WEST": "West"}
TZ = "America/Chicago"
CSV_NAME = "erw_2026_research_battery_spread_hubs.csv"
WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8}


def _n_hours(question):
    q = (question or "").lower()
    # session 23064: "the highest and the lowest day-ahead hour" names one hour at each end, in the singular
    if re.search(r"\b(?:highest|dearest|most expensive)\b(?:(?!\bhours\b)[^?.])*\b(?:lowest|cheapest|least expensive)\b(?:(?!\bhours\b)[^?.])*\bhour\b(?!s)", q) \
            and not re.search(r"\b(\d|" + "|".join(WORDS) + r")\s*[- ]?\s*(?:dearest|cheapest|highest|lowest|hours?)\b", q):
        return 1, True
    # chain 910 (session 23075, the ninth thirty's kb02): "how far apart were the highest and the lowest day-ahead hours" is one hour at
    # each end too: "the highest and the lowest" with no number is the day's one highest hour and its one lowest, plural or not ("the
    # dearest and the cheapest hours" with no number stays four at each end, as this answer has always read it)
    if re.search(r"\bhighest\s+and\s+(?:the\s+)?lowest\b|\blowest\s+and\s+(?:the\s+)?highest\b", q) \
            and not re.search(r"\b(\d|" + "|".join(WORDS) + r")\s*[- ]?\s*(?:dearest|cheapest|highest|lowest|hours?)\b", q):
        return 1, True
    num = r"(\d|" + "|".join(WORDS) + r")"
    m = (re.search(num + r"\s+(?:dearest|cheapest|most expensive|least expensive|highest|lowest|top|bottom)", q)
         or re.search(num + r"[- ]hours?\b(?! of)", q))
    if not m:
        return 4, False
    k = int(m.group(1)) if m.group(1).isdigit() else WORDS[m.group(1)]
    if not 1 <= k <= 8:
        raise NoData("this answer reads one to eight hours a day at each end")
    return k, True


def _ends(k, market="ercot_rtm"):
    """The hours at each end of the day, in words: one hour is said in the singular (chain 910, the near neighbours' n04)."""
    kind = MARKETS[market][0]
    return f"the {k} dearest and the {k} cheapest {kind} hours" if k > 1 else f"the dearest and the cheapest {kind} hour"


# session 23064 (the seventh thirty's ib03): the day-ahead price is read too, when the question names it. (words, values a day, what an
# hour's price is)
MARKETS = {"ercot_rtm": ("real-time", 96, "Each hour's price is the plain mean of its 15-minute real-time settlement prices"),
           "ercot_dam": ("day-ahead", 24, "Each hour's price is ERCOT's day-ahead settlement point price for the hour")}


def _market(question):
    q = (question or "").lower()
    da, rt = bool(re.search(r"\bday[- ]ahead\b", q)), bool(re.search(r"\breal[- ]time\b", q))
    if da and rt:
        raise NoData("the question names both the day-ahead and the real-time price; this answer reads one of them")
    # a highest and a lowest price with no day in the question may be the year's own highest and lowest hour, not a daily gap
    if (re.search(r"\b(?:highest|lowest)\b", q) and not re.search(r"\b(?:dearest|cheapest|most expensive|least expensive|top|bottom)\b", q)
            and not re.search(r"\b(?:day|days|daily)\b", q.replace("day-ahead", " ").replace("day ahead", " "))):
        raise NoData("the question asks for the gap between the highest and the lowest price with no day named; this answer reads the mean daily "
                     "gap (each day's dearest hours against its cheapest), and a period's own highest and lowest hour is another figure")
    return "ercot_dam" if da else "ercot_rtm"


def compute(in_dir=None, question=None):
    k, stated = _n_hours(question)
    market = _market(question)
    kind, per_day = MARKETS[market][0], MARKETS[market][1]
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", question or "")))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one year, or the last twelve whole months")
    now = pd.Timestamp.now(tz=TZ)
    want_years = [str(int(years[0]) + d) for d in (-1, 0, 1)] if years else [str(now.year - 2), str(now.year - 1), str(now.year), str(now.year + 1)]
    h = read_table("ercot_all_hub_prices_history", in_dir, usecols=["ts_utc", "value", "market", "node", "year", "retrieved_at"],
                   keep=lambda c: (c["market"] == market) & c["node"].isin(list(HUBS)) & c["year"].isin(want_years))
    if h.empty:
        raise NoData(f"no {kind} prices of ERCOT's trading hubs are held for the period")
    h = h.drop_duplicates(["node", "ts_utc"]).copy()
    t = pd.to_datetime(h["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True)
    h["value"] = h["value"].astype(float)
    # the hour is floored on the UTC clock and read on the Central one (its offsets are whole hours): November's repeated hour is two hours
    h["local_hour"] = t.dt.floor("h").dt.tz_convert(TZ)
    h["month"] = h["local_hour"].dt.strftime("%Y-%m")
    if years:
        months = [f"{years[0]}-{m:02d}" for m in range(1, 13)]
        if int(years[0]) >= now.year:
            raise NoData(f"{years[0]} is not over; this answer reads a whole year, or the last twelve whole months")
        words = f"in {years[0]}"
    else:
        # the latest whole month every hub holds at 99 percent of its intervals, and the eleven before it
        cnt = h.groupby(["month", "node"]).size().unstack("node")
        full = [m for m in sorted(cnt.index) if all(cnt.loc[m].get(n, 0) >= 0.99 * pd.Period(m, "M").days_in_month * per_day for n in HUBS)
                and pd.Period(m, "M") < pd.Period(now.strftime("%Y-%m"), "M")]
        if not full:
            raise NoData(f"no whole month of {kind} prices is held for the four hubs")
        end = pd.Period(full[-1], "M")
        months = [str(end - i) for i in range(11, -1, -1)]
        words = f"in the twelve months from {months[0]} to {months[-1]}"
    h = h[h["month"].isin(months)]
    lacking = []
    for m in months:
        need = 0.99 * pd.Period(m, "M").days_in_month * per_day
        for node in HUBS:
            got = int(((h["month"] == m) & (h["node"] == node)).sum())
            if got < need:
                lacking.append(f"{HUBS[node]} {m} ({got:,} of {pd.Period(m, 'M').days_in_month * per_day:,} {'hours' if per_day == 24 else 'intervals'})")
    if lacking:
        raise NoData(f"the {kind} prices {words} are not held at 99 percent for every hub: " + "; ".join(lacking[:6]))
    hourly = h.groupby(["node", "local_hour"]).agg(price=("value", "mean"), read=("retrieved_at", "max")).reset_index()
    hourly["day"] = hourly["local_hour"].dt.strftime("%Y-%m-%d")
    hours_in_day = hourly.groupby(["node", "day"]).size().unstack("node")
    days = sorted(d for d in hours_in_day.index if all(hours_in_day.loc[d].get(n, 0) >= 23 for n in HUBS))
    if not days:
        raise NoData("no day holds 23 hours at every hub")
    hourly = hourly[hourly["day"].isin(days)]
    rows = []
    for node, g in hourly.groupby("node"):
        g = g.sort_values(["day", "price", "local_hour"])
        low = g.groupby("day").head(k).groupby("day")["price"].mean()
        high = g.groupby("day").tail(k).groupby("day")["price"].mean()
        gap = (high - low).rename("gap").reset_index()
        gap["month"] = gap["day"].str[:7]
        read = g.groupby(g["day"].str[:7])["read"].max()
        for m, x in gap.groupby("month"):
            rows.append({"hub": HUBS[node], "node": node, "month": m, "hours_each_end": k, "days": int(len(x)), "sum_daily_gap_usd_mwh": round(float(x["gap"].sum()), 6),
                         "widest_day": x.loc[x["gap"].idxmax(), "day"], "widest_day_gap_usd_mwh": round(float(x["gap"].max()), 6),
                         "table": TABLES[0], "market": market, "read": read.loc[m]})
    # chain 910 (session 23017, the third twenty's k12): the hubs the question names lead the first sentence. All four are still
    # computed and ranked; a hub named is read by its word, and "West Texas" is not the West hub
    ql = (question or "").lower()
    asked = [name for name in HUBS.values() if re.search(rf"\b{name.lower()}\b(?! texas)", ql)]
    asked = asked if 0 < len(asked) < len(HUBS) else []
    asks = ((f"At ERCOT's {_and(asked)} hub{'s' if len(asked) > 1 else ''}, what was the average daily gap between {_ends(k, market)}, {words}, and at which "
             "of the four trading hubs was it widest?" if asked else
             f"At which ERCOT trading hub was the average daily gap between {_ends(k, market)} widest, {words}?")
            + ("" if stated else " (No number of hours was named: four at each end.)"))
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "asks": asks, "words": words, "days": len(days),
                  "days_period": sum(pd.Period(m, "M").days_in_month for m in months), "k": k, "asked": asked}


def _and(parts):
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]


def numbers(rows):
    hubs = sorted({r["hub"] for r in rows})
    n = {"hours_each_end": int(rows[0]["hours_each_end"]), "days": sum(int(r["days"]) for r in rows if r["hub"] == hubs[0])}
    gap = {}
    for hub in hubs:
        x = [r for r in rows if r["hub"] == hub]
        gap[hub] = sum(float(r["sum_daily_gap_usd_mwh"]) for r in x) / sum(int(r["days"]) for r in x)
        n[f"{hub.lower()}_gap_usd_mwh"] = round(gap[hub], 4)
    wide, narrow = max(gap, key=gap.get), min(gap, key=gap.get)
    top = max((r for r in rows if r["hub"] == wide), key=lambda r: float(r["widest_day_gap_usd_mwh"]))
    n.update({"widest_hub": wide, "widest_gap_usd_mwh": round(gap[wide], 4), "narrowest_hub": narrow, "narrowest_gap_usd_mwh": round(gap[narrow], 4),
              "hubs_apart_usd_mwh": round(gap[wide] - gap[narrow], 4), "widest_hub_widest_day": top["widest_day"],
              "widest_hub_widest_day_gap_usd_mwh": round(float(top["widest_day_gap_usd_mwh"]), 4)})
    return n


def card(rows, meta, n):
    k = n["hours_each_end"]
    market = rows[0].get("market", "ercot_rtm")
    order = sorted({r["hub"] for r in rows}, key=lambda hub: -n[f"{hub.lower()}_gap_usd_mwh"])
    sub = (f"{meta['words'][0].upper() + meta['words'][1:]}, the average daily gap between {_ends(k, market)} was widest at "
           f"ERCOT's {n['widest_hub']} hub, USD {fmt(n['widest_gap_usd_mwh'], 2)} per MWh, and narrowest at {n['narrowest_hub']}, USD {fmt(n['narrowest_gap_usd_mwh'], 2)}")
    asked = meta.get("asked") or []
    if asked and set(asked) != {n["widest_hub"], n["narrowest_hub"]}:      # the hubs asked first, then where they stand among the four
        said = _and([f"USD {fmt(n[a.lower() + '_gap_usd_mwh'], 2)} per MWh at {'ERCOT' + chr(39) + 's' if i == 0 else 'the'} {a} hub" for i, a in enumerate(asked)])
        sub = (f"{meta['words'][0].upper() + meta['words'][1:]}, the average daily gap between {_ends(k, market)} was {said}; of the four trading hubs it was "
               f"widest at {n['widest_hub']} (USD {fmt(n['widest_gap_usd_mwh'], 2)}) and narrowest at {n['narrowest_hub']} "
               f"(USD {fmt(n['narrowest_gap_usd_mwh'], 2)})")
    why = ("By hub, USD per MWh: " + "; ".join(f"{hub} {fmt(n[hub.lower() + '_gap_usd_mwh'], 2)}" for hub in order)
           + f". The hubs are USD {fmt(n['hubs_apart_usd_mwh'], 2)} apart. Counted over {fmt(n['days'], 0)} of the period's {fmt(meta['days_period'], 0)} days, those on which "
           f"every hub holds at least 23 hours. The widest single day at {n['widest_hub']} was {n['widest_hub_widest_day']}, USD "
           f"{fmt(n['widest_hub_widest_day_gap_usd_mwh'], 2)}; a mean of daily gaps is pulled up by a few such days. {MARKETS[market][2]}, "
           "on ERCOT's own clock (Central prevailing time). The gap is a spread of prices, not what a battery earned: "
           "it takes each day's dearest and cheapest hours as known, and leaves out round-trip losses, the limit of one cycle a day, ancillary services and a "
           "node's difference from its hub. The hub average and the bus average are not ranked.")
    months = sorted({r["month"] for r in rows})
    chart = {"kind": "lines", "x": months, "x_label": "Month (Central time)",
             "series": [{"name": f"{hub} hub, mean daily gap, USD/MWh", "type": "line", "unit": "USD/MWh",
                         "values": [round(next(float(r["sum_daily_gap_usd_mwh"]) / int(r["days"]) for r in rows if r["hub"] == hub and r["month"] == m), 2) for m in months]}
                        for hub in order],
             "y_left_label": "USD per MWh", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Mean daily gap", n["narrowest_hub"], f"USD {fmt(n['narrowest_gap_usd_mwh'], 2)}", n["widest_hub"], f"USD {fmt(n['widest_gap_usd_mwh'], 2)}", "per MWh"),
                         callout("Days counted", "of the period", fmt(meta["days_period"], 0), "counted", fmt(n["days"], 0), "")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, battery_spread_hubs). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
g = d.groupby("hub").agg(s=("sum_daily_gap_usd_mwh", "sum"), days=("days", "sum"))
g["gap"] = g["s"] / g["days"]
for hub, r in g.iterrows():
    print("%%s_gap_usd_mwh=%%.4f" %% (hub.lower(), r["gap"]))
print("days=%%d" %% int(g["days"].iloc[0]))
print("widest_hub=%%s" %% g["gap"].idxmax())
print("widest_gap_usd_mwh=%%.4f" %% g["gap"].max())
print("narrowest_hub=%%s" %% g["gap"].idxmin())
print("narrowest_gap_usd_mwh=%%.4f" %% g["gap"].min())
print("hubs_apart_usd_mwh=%%.4f" %% (g["gap"].max() - g["gap"].min()))
print("widest_hub_widest_day_gap_usd_mwh=%%.4f" %% d[d["hub"] == g["gap"].idxmax()]["widest_day_gap_usd_mwh"].max())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, battery_spread_hubs: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring days sum_daily_gap_usd_mwh widest_day_gap_usd_mwh, replace force",
        "collapse (sum) s = sum_daily_gap_usd_mwh days (max) widest = widest_day_gap_usd_mwh, by(hub)",
        "gen double gap = s / days",
        "sort gap",
        "format gap %12.4f",
        "list hub gap days widest, noobs",
        'display "days=" days[1]',
        'display "narrowest_hub=" hub[1]',
        'display "narrowest_gap_usd_mwh=" %12.4f gap[1]',
        'display "widest_hub=" hub[_N]',
        'display "widest_gap_usd_mwh=" %12.4f gap[_N]',
        'display "hubs_apart_usd_mwh=" %12.4f gap[_N] - gap[1]',
        'display "widest_hub_widest_day_gap_usd_mwh=" %12.4f widest[_N]',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23185, the sixteenth thirty's ra03, a battery operator's "At ERCOT's Houston hub, what was the average gap between the
# day's highest and lowest day-ahead hour in August 2025, against February 2025?", refused for naming a month). A month named with its year,
# or two set against each other, is read from its year's reading (the year must be over and held at 99 percent at every hub, as before):
# each hub's mean daily gap in each month asked, over the days of the month every hub holds; the hub asked leads, and the first month named
# less the second is given. A month named without its year is refused by name
ANY_MONTH = True
MONTHS_185 = ("january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december")
MONTH_YEAR_185 = re.compile(r"\b(" + "|".join(MONTHS_185) + r"),? (?:of )?((?:19|20)\d\d)\b", re.IGNORECASE)
_compute_185 = compute
_numbers_185 = numbers
_card_185 = card


def compute(in_dir=None, question=None):      # noqa: F811
    q = question or ""
    named = [f"{m.group(2)}-{MONTHS_185.index(m.group(1).lower()) + 1:02d}" for m in MONTH_YEAR_185.finditer(q)]
    if not named:
        bare = re.search(r"\b(" + "|".join(x for x in MONTHS_185 if x != "may") + r")\b", q, re.IGNORECASE)
        if bare:
            raise NoData(f"the question names {bare.group(1).title()} without its year; this answer reads a month named with its year, a year "
                         "named, or the last twelve whole months")
        return _compute_185(in_dir, question)
    named = list(dict.fromkeys(named))
    if len(named) > 2:
        raise NoData("the question names more than two months; this answer reads one month, or two set against each other")
    rest = MONTH_YEAR_185.sub(" ", q)
    rows, meta = [], None
    for y in sorted({m[:4] for m in named}):
        r_y, meta_y = _compute_185(in_dir, f"{rest} in {y}")
        rows += [dict(r, month_asked=named.index(r["month"]) + 1) for r in r_y if r["month"] in named]
        meta = meta or meta_y
    label = lambda m: pd.Period(m, "M").strftime("%B %Y")      # noqa: E731
    meta.update({"months": named, "words": "in " + " against ".join(label(m) for m in named),
                 "days_period": sum(pd.Period(m, "M").days_in_month for m in named),
                 "asks": meta["asks"].split(", in ")[0].split(", over ")[0] + " in " + " against ".join(label(m) for m in named) + "?"})
    return rows, meta


def numbers(rows):      # noqa: F811
    n = _numbers_185(rows)
    if not rows or "month_asked" not in rows[0]:
        return n
    for r in rows:
        k = f"{r['hub'].lower()}_m{int(r['month_asked'])}"
        n[f"{k}_gap_usd_mwh"] = round(float(r["sum_daily_gap_usd_mwh"]) / int(r["days"]), 4)
        n[f"{k}_days"] = int(r["days"])
    for hub in sorted({r["hub"] for r in rows}):
        k = hub.lower()
        if f"{k}_m2_gap_usd_mwh" in n:
            n[f"{k}_m1_less_m2_usd_mwh"] = round(n[f"{k}_m1_gap_usd_mwh"] - n[f"{k}_m2_gap_usd_mwh"], 4)
    return n


def card(rows, meta, n):      # noqa: F811
    out = _card_185(rows, meta, n)
    if not meta.get("months"):
        return out
    label = lambda m: pd.Period(m, "M").strftime("%B %Y")      # noqa: E731
    market = rows[0].get("market", "ercot_rtm")
    months = meta["months"]
    hubs = meta.get("asked") or []
    by = {i: {r["hub"]: n[f"{r['hub'].lower()}_m{i}_gap_usd_mwh"] for r in rows if int(r["month_asked"]) == i} for i in range(1, len(months) + 1)}
    wide = {i: max(b, key=b.get) for i, b in by.items()}
    ends = _ends(n["hours_each_end"], market)
    if len(hubs) == 1:
        h = hubs[0]
        sub = (f"The average daily gap between {ends} at ERCOT's {h} hub was "
               + " and ".join(f"USD {fmt(by[i][h], 2)}{' per MWh' if i == 1 else ''} in {label(m)}" for i, m in enumerate(months, 1)))
        if len(months) == 2:
            d = n[f"{h.lower()}_m1_less_m2_usd_mwh"]
            sub += (f", USD {fmt(abs(d), 2)} {'wider' if d > 0 else 'narrower'} in {label(months[0])}" if round(d, 2) else ", level")
        others = [i for i in by if wide[i] != h]
        if others:
            sub += ("; of the four hubs " + ("; ".join(f"{wide[i]} was widest in {label(months[i - 1])} (USD {fmt(by[i][wide[i]], 2)})" for i in others)
                                              if len({wide[i] for i in others}) > 1 or len(others) < len(by) else
                                              f"{wide[others[0]]} was widest{' in each' if len(by) > 1 else ''} ("
                                              + ", ".join(f"USD {fmt(by[i][wide[i]], 2)}" for i in others) + ")"))
    elif hubs:
        sub = (f"The average daily gap between {ends} at ERCOT's {_and(hubs)} hubs: "
               + "; ".join(f"in {label(m)} " + ", ".join(f"{h} USD {fmt(by[i][h], 2)}" for h in hubs) for i, m in enumerate(months, 1))
               + " per MWh")
    else:
        sub = (f"The average daily gap between {ends} at ERCOT's trading hubs was widest at "
               + "; ".join(f"{wide[i]} in {label(m)}, USD {fmt(by[i][wide[i]], 2)} per MWh" for i, m in enumerate(months, 1)))
    out["subtitle"] = sub
    out["why"] = ("Each month is read from its year's reading, over the days of the month on which every hub holds at least 23 hours ("
                  + ", ".join(f"{label(m)}: {n[(hubs[0] if hubs else rows[0]['hub']).lower() + '_m' + str(i) + '_days']} days" for i, m in enumerate(months, 1))
                  + "). The figures beside the hubs' ranking below are of the months asked together. " + out["why"])
    return out


PY = PY + '''if "month_asked" in d.columns:      # session 23185: each hub's mean daily gap in each month asked
    for (hub, i), x in d.groupby(["hub", "month_asked"]):
        print("%s_m%d_gap_usd_mwh=%.4f" % (hub.lower(), int(i), x["sum_daily_gap_usd_mwh"].sum() / x["days"].sum()))
    for hub, x in d.groupby("hub"):
        if x["month_asked"].nunique() == 2:
            a = x[x["month_asked"] == 1]
            b = x[x["month_asked"] == 2]
            print("%s_m1_less_m2_usd_mwh=%.4f" % (hub.lower(), round(a["sum_daily_gap_usd_mwh"].sum() / a["days"].sum(), 4)
                                                  - round(b["sum_daily_gap_usd_mwh"].sum() / b["days"].sum(), 4)))
'''
