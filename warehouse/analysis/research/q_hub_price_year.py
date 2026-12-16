"""Research answer: CAISO's day-ahead price at one of its three trading hubs over a year: the highest and lowest hour, the
hours below zero, and the mean.

Chain 840 (part D2, the sixty's d11 and s10, refused until now). CAISO's day-ahead locational marginal prices (OASIS
PRC_LMP, market DAM) at its trading hubs, as the warehouse holds them (iso_hub_prices_history, variable lmp_dam, USD per
MWh, each hour): SP15 (TH_SP15_GEN-APND), NP15 (TH_NP15_GEN-APND) and ZP26 (TH_ZP26_GEN-APND). The question names the hub
(SP15 when it names CAISO alone, which the card says). The year is the one named, or the latest past year held; a year's
hours are those of California's local standard time (UTC-8), and a year is answered only when at least 99 percent of its
hours are held (the card then says which days lack hours; an hour not held is not filled). The mean is of the hours, not
weighted by load. Real-time prices are not read here.
"""

import calendar
import os
import re

import pandas as pd

from research_common import HOUR_OF_DAY, NoData, callout, do_file, fmt, read_table, summer_span, table_line

NAME = "hub_price_year"
TITLE = "A CAISO HUB'S DAY-AHEAD PRICE OVER A YEAR"
ASKS = "What was the day-ahead price at CAISO's SP15, NP15 or ZP26 hub over a year: its highest and lowest hour, its hours below zero, and its mean?"
MATCH = [("sp15", "np15", "zp26", "caiso"), ("price", "lmp"), ("day ahead", "hour", "negative", "below zero", "highest", "lowest", "average", "mean")]
# chain 910 (session 23092): engine.words keeps a hyphen, so "day ahead" never met "day-ahead", and a question came here only through
# another word of the group; a month asked ("the dearest month", "by month") is read too, and "day-ahead power" is its price
MATCH = [MATCH[0], MATCH[1] + ("day-ahead power",), MATCH[2] + ("day-ahead", "dearest", "cheapest", " month")]
AVOID = ("real time", "realtime", "premium", "spread", "batter", "earn", "revenue", "forecast", "carbon", "co2", "emission", "gas price", "retail",
         "bill", "residential", "commercial", "industrial", "peak demand", "load") + HOUR_OF_DAY + ("real-time",)      # chain 840 (BW31, BW33): real-time with its hyphen, and an hour of the day, are not its day-ahead year
PLACES = {"caiso", "california"}
COVERS = {"price"}
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["iso_hub_prices_history"]
READS = {"iso_hub_prices_history": ["CAISO"]}      # only CAISO's rows; ISO-NE, MISO and NYISO are held under a license the ERW does not have and are not read
HUBS = {"sp15": "caiso:TH_SP15_GEN-APND", "np15": "caiso:TH_NP15_GEN-APND", "zp26": "caiso:TH_ZP26_GEN-APND"}
OFFSET = -8
CSV_NAME = "erw_2026_research_hub_price_year.csv"


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    hubs = [h for h in HUBS if f" {h} " in q]
    if len(hubs) > 1:
        raise NoData("the question names more than one hub; this answer reads one")
    if " this year " in q:
        raise NoData("this year is not over; this answer reads a year named, or the latest past year")
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one")
    return (hubs[0] if hubs else "sp15"), bool(hubs), (years[0] if years else None)


# chain 910 (session 23039, the fifth thirty's gb04): "the summer of 2025" is read as June, July and August of that year, whole, in
# California's local standard time, and the card says so each time. One season only: a winter straddles two years and the question
# does not say which, so winter, spring and autumn stay conditions this answer does not apply (engine.CONDITION refuses them)
SUMMER_MONTHS = (6, 7, 8)
SUMMER_WORDS = "June, July and August"
CONDITIONS_READ = (r"\bsummers?\b",)


def summer_asked(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    other = re.search(r" (winter|spring|autumn)s? ", q)
    if other:      # the engine's list of conditions refuses these before this answer is asked; said here too, for an engine without that list
        raise NoData(f"the question names a season this answer does not read ({other.group(1)}); it reads a whole year, or the summer of a year "
                     f"named, as {SUMMER_WORDS} of that year")
    if not re.search(r" summers? ", q):
        return False
    if re.search(r" (?:last|this|next|past|each|every) summers? | summers (?:of|since|from) | summer (?:peak|months? of (?!june)) ", q):
        raise NoData("the question names a summer this answer does not read (last, this, each summer, or a part of one); it reads the summer of a year "
                     f"named, as {SUMMER_WORDS} of that year")
    return True


# chain 910 (session 23092, the eleventh thirty's mb08, "Which month of 2025 had the lowest average day-ahead price at CAISO's SP15
# hub?", given the year's hours below zero, highest and lowest hour and mean, and no month): the words that ask for a month of the year.
# Asked, the first sentence names the month with the lowest and the month with the highest mean of its hours (the superlative asked
# first), or with the most hours below zero when those are asked; a month is ranked only when 99 percent of its hours are held.
# A month asked by its single highest or lowest hour is the year's card, which names the day of each
BY_MONTH = re.compile(r" (?:each month|by month|every month|month by month|(?:which|what) months?|in which month|"
                      r"(?:dearest|cheapest|costliest|priciest|highest|lowest|most expensive|least expensive|worst|best) months?) ")
BY_HOUR = re.compile(r" (?:single|one|an|any) hour | hourly | hour s | spikes? | (?:highest|lowest|dearest|cheapest) hour ")
LOW_WORDS = re.compile(r" (?:lowest|cheapest|least expensive|least|fewest|smallest|weakest|best) ")
HIGH_WORDS = re.compile(r" (?:highest|dearest|costliest|priciest|most expensive|most|largest|strongest|worst) ")
NEGATIVE_WORDS = re.compile(r" below zero | negative | under zero | less than zero ")


def month_asked(question):
    """{} when no month of the year is asked; else what is ranked (the mean, or the hours below zero) and which end leads."""
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    if not BY_MONTH.search(q) or BY_HOUR.search(q):
        return {}
    measure = "negative" if NEGATIVE_WORDS.search(q) else "mean"
    low, high = bool(LOW_WORDS.search(q)), bool(HIGH_WORDS.search(q))
    lead = "both" if low == high else ("min" if low else "max")
    if measure == "negative" and lead == "both":
        lead = "max"
    return {"by_month": measure, "month_lead": lead}


def compute(in_dir=None, question=None):
    question = summer_span(question)      # session 23085: "June to August 2025" is the summer of 2025
    rows, meta = _compute(in_dir, question)
    meta.update(month_asked(question))      # session 23092
    return rows, meta


def _compute(in_dir=None, question=None):
    hub, named, year = read_question(question)
    summer = summer_asked(question)
    ent = HUBS[hub]
    d = read_table("iso_hub_prices_history", in_dir, keep=lambda c: (c["entity"] == ent) & (c["variable"] == "lmp_dam"))
    if d.empty:
        raise NoData(f"no day-ahead prices are held for CAISO's {hub.upper()} hub")
    t = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True)
    d = d.assign(local=(t + pd.Timedelta(hours=OFFSET)).dt.tz_localize(None))
    d = d.drop_duplicates("local")
    d["year"] = d["local"].dt.year.astype(str)
    need = {y: pd.date_range(f"{y}-01-01", f"{int(y) + 1}-01-01", freq="h", inclusive="left") for y in d["year"].unique()}
    held = d.groupby("year")["local"].nunique().to_dict()
    near = sorted(y for y in held if held[y] >= 0.99 * len(need[y]))
    if summer:      # session 23039: the season's own hours are what must be held, so a summer of a year not yet whole is read
        if year is None:
            raise NoData(f"the question names a summer and no year; this answer reads the summer of a year named, as {SUMMER_WORDS} of that year")
        season = pd.date_range(f"{year}-{SUMMER_MONTHS[0]:02d}-01", f"{year}-{SUMMER_MONTHS[-1] + 1:02d}-01", freq="h", inclusive="left")
        g = d[(d["year"] == year) & d["local"].dt.month.isin(SUMMER_MONTHS)]
        if len(g) < 0.99 * len(season):
            raise NoData(f"the table holds {len(g):,} of the {len(season):,} hours of {SUMMER_WORDS} {year} at {hub.upper()}, under 99 percent")
        lacking = sorted({h.strftime("%d %B").lstrip("0") for h in season.difference(pd.DatetimeIndex(g["local"]))})
        rows = [{"hub": hub.upper(), "entity": ent, "hour_utc": r["ts_utc"], "month_local": r["local"].strftime("%Y-%m"), "usd_per_mwh": float(r["value"]),
                 "table": TABLES[0], "read": r["retrieved_at"]}
                for _, r in g.sort_values("ts_utc").iterrows()]
        words = f"CAISO's {hub.upper()} hub" + ("" if named else " (the question names no hub: SP15, CAISO's southern hub, is read)")
        when = f"the summer of {year} ({SUMMER_WORDS})"
        kind = f"the summer of the year named, read as {SUMMER_WORDS}"
        return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "hub": hub.upper(), "words": words, "year": year, "kind": kind,
                      "hours_in_year": len(season), "lacking": lacking, "when": when, "summer": True,
                      "asks": f"What was the day-ahead price at CAISO's {hub.upper()} hub in {when}: its highest and lowest hour, its hours below zero, "
                              f"and its mean? ({kind})"}
    if year is not None:
        if year not in near:
            raise NoData(f"the table holds {held.get(year, 0):,} of the hours of {year} at {hub.upper()}, under 99 percent")
        kind = "the year named"
    else:
        past = [y for y in near if int(y) < pd.Timestamp.now(tz="UTC").year]
        if not past:
            raise NoData(f"the table holds no past year at {hub.upper()} with 99 percent of its hours")
        year, kind = past[-1], "no year was named: the latest past year held"
    g = d[d["year"] == year]
    lacking = sorted({h.strftime("%d %B").lstrip("0") for h in need[year].difference(pd.DatetimeIndex(g["local"]))})
    rows = [{"hub": hub.upper(), "entity": ent, "hour_utc": r["ts_utc"], "month_local": r["local"].strftime("%Y-%m"), "usd_per_mwh": float(r["value"]),
             "table": TABLES[0], "read": r["retrieved_at"]}
            for _, r in g.sort_values("ts_utc").iterrows()]
    words = f"CAISO's {hub.upper()} hub" + ("" if named else " (the question names no hub: SP15, CAISO's southern hub, is read)")
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "hub": hub.upper(), "words": words, "year": year, "kind": kind,
                  "hours_in_year": len(need[year]), "lacking": lacking,
                  "asks": f"What was the day-ahead price at CAISO's {hub.upper()} hub in {year}: its highest and lowest hour, its hours below zero, and its mean? ({kind})"}


def local_day(hour_utc):
    return (pd.Timestamp(hour_utc) + pd.Timedelta(hours=OFFSET)).strftime("%d %B %Y").lstrip("0")


def months_held(rows):
    """Session 23092: {month: (mean, hours held, hours in the month, hours below zero)}, months of local standard time (UTC-8)."""
    by = {}
    for r in rows:
        m = r.get("month_local") or (pd.Timestamp(r["hour_utc"]) + pd.Timedelta(hours=OFFSET)).strftime("%Y-%m")
        s, c, neg = by.get(m, (0.0, 0, 0))
        by[m] = (s + r["usd_per_mwh"], c + 1, neg + (1 if r["usd_per_mwh"] < 0 else 0))
    return {m: (s / c, c, calendar.monthrange(int(m[:4]), int(m[5:]))[1] * 24, neg) for m, (s, c, neg) in sorted(by.items())}


def numbers(rows):
    v = [r["usd_per_mwh"] for r in rows]
    hi = max(rows, key=lambda r: r["usd_per_mwh"])
    lo = min(rows, key=lambda r: r["usd_per_mwh"])
    out = {"hours": len(v), "mean_usd": round(sum(v) / len(v), 4), "max_usd": hi["usd_per_mwh"], "max_hour_utc": hi["hour_utc"],
           "min_usd": lo["usd_per_mwh"], "min_hour_utc": lo["hour_utc"], "negative_hours": sum(1 for x in v if x < 0),
           "zero_or_below_hours": sum(1 for x in v if x <= 0)}
    # session 23092: the months ranked (99 percent of their hours held), the lowest and highest mean, the most hours below zero; the
    # earliest month wins a tie, and the count of months tied is kept for the card
    ranked = {m: x for m, x in months_held(rows).items() if x[1] >= 0.99 * x[2]}
    if ranked:
        lo_m = min(ranked, key=lambda m: (round(ranked[m][0], 4), m))
        hi_m = min(ranked, key=lambda m: (-round(ranked[m][0], 4), m))
        neg_m = min(ranked, key=lambda m: (-ranked[m][3], m))
        out.update({"months_ranked": len(ranked), "month_min": lo_m, "month_min_usd": round(ranked[lo_m][0], 4),
                    "month_min_count": sum(1 for m in ranked if round(ranked[m][0], 4) == round(ranked[lo_m][0], 4)),
                    "month_max": hi_m, "month_max_usd": round(ranked[hi_m][0], 4),
                    "month_max_count": sum(1 for m in ranked if round(ranked[m][0], 4) == round(ranked[hi_m][0], 4)), "month_most_negative": neg_m,
                    "month_most_negative_hours": ranked[neg_m][3],
                    "month_most_negative_count": sum(1 for m in ranked if ranked[m][3] == ranked[neg_m][3])})
    return out


def month_words(m):
    return pd.Timestamp(m + "-01").strftime("%B %Y")


def month_sentence(meta, n, when):
    """Session 23092: the card's first sentence when a month of the year is asked."""
    if "months_ranked" not in n:
        raise NoData(f"no month of {when} has 99 percent of its hours held at CAISO's {meta['hub']} hub, so no month is ranked")
    left = [m for m, x in months_held(meta["_rows"]).items() if x[1] < 0.99 * x[2]]
    out_ = (f"; not ranked, under 99 percent of their hours held: {', '.join(month_words(m) for m in left)}" if left else "")
    if meta["by_month"] == "negative":
        tie = (f" (the earliest of {n['month_most_negative_count']} months with that many)" if n["month_most_negative_count"] > 1 else "")
        return (f"In {when}, the month with the most hours of a day-ahead price below zero at CAISO's {meta['hub']} hub was "
                f"{month_words(n['month_most_negative'])}, {fmt(n['month_most_negative_hours'], 0)} hours{tie}, of {fmt(n['negative_hours'], 0)} in the "
                f"{n['months_ranked']} months ranked{out_}")
    lo = f"{month_words(n['month_min'])}, USD {fmt(n['month_min_usd'], 2)} per MWh"
    hi = f"{month_words(n['month_max'])}, USD {fmt(n['month_max_usd'], 2)} per MWh"
    lo += f" (the earliest of {n['month_min_count']} months at that mean)" if n["month_min_count"] > 1 else ""
    hi += f" (the earliest of {n['month_max_count']} months at that mean)" if n["month_max_count"] > 1 else ""
    pair = ((f"the month with the highest mean day-ahead price at CAISO's {meta['hub']} hub was {hi}; the lowest, {lo}") if meta["month_lead"] == "max"
            else f"the month with the lowest mean day-ahead price at CAISO's {meta['hub']} hub was {lo}; the highest, {hi}")
    return (f"In {when}, {pair} (the plain mean of each month's hours, {n['months_ranked']} months ranked; the year's mean USD "
            f"{fmt(n['mean_usd'], 2)}){out_}")


def card(rows, meta, n):
    whole = n["hours"] == meta["hours_in_year"]
    span = f"all {fmt(n['hours'], 0)} hours" if whole else f"the {fmt(n['hours'], 0)} of {fmt(meta['hours_in_year'], 0)} hours held"
    when = meta.get("when") or meta["year"]      # session 23039: "the summer of 2025 (June, July and August)" when a summer was asked
    sub = (f"In {when}, the day-ahead price at CAISO's {meta['hub']} hub was below zero in {fmt(n['negative_hours'], 0)} of {span}; its highest hour "
           f"was USD {fmt(n['max_usd'], 2)} per MWh, on {local_day(n['max_hour_utc'])}, its lowest USD {fmt(n['min_usd'], 2)}, and its mean "
           f"USD {fmt(n['mean_usd'], 2)}")
    if meta.get("by_month"):      # session 23092: a month of the year asked is the first sentence; the year's figures follow it
        sub = month_sentence(dict(meta, _rows=rows), n, when) + ". " + sub
    gap = "" if whole else (f" The table lacks {meta['hours_in_year'] - n['hours']} hours of {when}, on {', '.join(meta['lacking'][:8])}"
                            f"{' and other days' if len(meta['lacking']) > 8 else ''}; an hour not held is not filled.")
    why = (f"CAISO's day-ahead locational marginal price (OASIS PRC_LMP) at {meta['words']}, each hour of {when} in California's local standard "
           f"time ({meta['kind']}).{gap} The highest hour is the one beginning {n['max_hour_utc'][:13].replace('T', ' ')}:00 UTC; the lowest the one "
           f"beginning {n['min_hour_utc'][:13].replace('T', ' ')}:00 UTC. The mean is of the hours, not weighted by load; "
           f"{fmt(n['zero_or_below_hours'], 0)} hours were at zero or below.")
    month = {}
    for r in rows:
        m = (pd.Timestamp(r["hour_utc"]) + pd.Timedelta(hours=OFFSET)).strftime("%Y-%m")
        month[m] = month.get(m, 0) + (1 if r["usd_per_mwh"] < 0 else 0)
    ms = sorted(month)
    chart = {"kind": "bars_free", "x": ms, "x_label": f"Month of {when}, CAISO {meta['hub']}",
             "series": [{"name": "Hours with a day-ahead price below zero", "type": "bar", "unit": "hours", "values": [month[m] for m in ms]}],
             "y_left_label": "hours", "decimals": 0}
    if meta.get("by_month") == "mean":      # session 23092: the months' means, when they are what was asked
        held_ = months_held(rows)
        chart = {"kind": "bars_free", "x": ms, "x_label": f"Month of {when}, CAISO {meta['hub']}",
                 "series": [{"name": "Mean day-ahead price of the month's hours", "type": "bar", "unit": "USD per MWh",
                             "values": [round(held_[m][0], 2) for m in ms]}],
                 "y_left_label": "USD per MWh", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"CAISO {meta['hub']}, day-ahead", f"summer {meta['year']}" if meta.get("summer") else meta["year"],
                                 f"{fmt(n['negative_hours'], 0)} hours below zero",
                                 "highest hour", f"USD {fmt(n['max_usd'], 2)}")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, hub_price_year). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
v = d["usd_per_mwh"]
print("hours=%%d" %% len(v))
print("mean_usd=%%.4f" %% v.mean())
print("max_usd=%%.5f" %% v.max())
print("min_usd=%%.5f" %% v.min())
print("negative_hours=%%d" %% (v < 0).sum())
''' % CSV_NAME
# session 23092: each month's mean and hours below zero, ranked when 99 percent of the month's hours are held (local standard time)
PY = PY + '''import calendar
g = d.groupby("month_local")["usd_per_mwh"].agg(["mean", "count", lambda x: (x < 0).sum()])
g.columns = ["mean", "count", "neg"]
need = pd.Series([calendar.monthrange(int(m[:4]), int(m[5:]))[1] * 24 for m in g.index], index=g.index)
g = g[g["count"] >= 0.99 * need]
if len(g):
    print("months_ranked=%d" % len(g))
    print("month_min_usd=%.4f" % g["mean"].min())
    print("month_max_usd=%.4f" % g["mean"].max())
    print("month_most_negative_hours=%d" % g["neg"].max())
'''


def stata(nhead):
    return do_file([
        "* ERW Research, hub_price_year: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring usd_per_mwh, replace force",
        'display "hours=" _N',
        "summarize usd_per_mwh",
        'display "mean_usd=" %12.4f r(mean)',
        'display "max_usd=" %12.5f r(max)',
        'display "min_usd=" %12.5f r(min)',
        "count if usd_per_mwh < 0",
        'display "negative_hours=" r(N)',
        "* session 23092: each month's mean and hours below zero, ranked when 99 percent of its hours are held",
        "gen byte neg = usd_per_mwh < 0",
        "bysort month_local: gen long nh = _N",
        "bysort month_local: egen double mmean = mean(usd_per_mwh)",
        "bysort month_local: egen long mneg = total(neg)",
        "gen long need = daysinmonth(mdy(real(substr(month_local, 6, 2)), 1, real(substr(month_local, 1, 4)))) * 24",
        "bysort month_local: keep if _n == 1",
        "keep if nh >= 0.99 * need",
        "summarize mmean",
        'display "months_ranked=" r(N)',
        'display "month_min_usd=" %12.4f r(min)',
        'display "month_max_usd=" %12.4f r(max)',
        "summarize mneg",
        'display "month_most_negative_hours=" r(max)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's rows BW37 and BW39): one word turned; BW39: every hour of the year, not some of them
AVOID = tuple(globals().get("AVOID", ())) + (" evening", " morning", "overnight", " night", "peak hours", "off-peak", "on-peak")


# chain 840 (the sixth twenty): a median, or a size threshold, is not the card's figure
AVOID = tuple(globals().get("AVOID", ())) + ("median", "percentile", "quartile")
# chain 910 (session 23061, the seventh thirty's id06): "Which grid had the lowest average day-ahead price in 2025: ERCOT, CAISO or SPP?" sets
# grids against each other; this answer reads CAISO's hubs alone (the grids' answer is q_flat_load_spread)
AVOID = AVOID + ("which grid", "what grid", "which market", "what market")


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = "What was the day-ahead price at CAISO's SP15 hub over 2025: its highest and lowest hour, its hours below zero, and its mean?"


# chain 910 (session 23019, the second thirty's n05): side by side (engine.side_by_side), as SPP's hubs are since session 23014. The
# three hubs are this answer's interchangeable entities; the one number they are compared on is the figure the question asks for:
# the mean unless it asks for the hours below zero, the highest hour or the lowest hour, and no card when it asks for more than one
SIDES = ("sp15", "np15", "zp26")


def SIDE_NUMBER(question, meta, n):      # noqa: N802
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    y = meta.get("when") or meta["year"]      # session 23039: the summer of the year, when a summer was asked
    if meta.get("by_month"):      # session 23092
        raise NoData("the question asks for a month of each side; this answer names the month of one hub and one year at a time, and side by "
                     "side sets one figure against the other")
    asked = [k for k, rx in (("negative_hours", r" below zero | negative | under zero | less than zero "), ("max_usd", r" (highest|maximum|max|dearest) "),
                             ("min_usd", r" (lowest|minimum|min|cheapest) "), ("mean_usd", r" (average|mean|averaged) ")) if re.search(rx, q)]
    if len(asked) > 1:
        raise NoData("the question asks for more than one figure of the hub's year (its mean, its highest hour, its lowest hour, its hours below zero); "
                     "side by side sets one figure against the other")
    key = asked[0] if asked else "mean_usd"
    return {"negative_hours": (key, f"Hours of {y} with a day-ahead price below zero", "hours", 0),
            "max_usd": (key, f"Highest hourly day-ahead price of {y}", "USD {} per MWh", 2),
            "min_usd": (key, f"Lowest hourly day-ahead price of {y}", "USD {} per MWh", 2),
            "mean_usd": (key, f"Mean day-ahead price over {y}", "USD {} per MWh", 2)}[key]


# chain 910 (session 23024): this answer reads one year at a time, so a question that sets one year against another ("in 2025, against
# 2024") is asked once a year and given one card (engine.sides_named, after the entity sides)
YEAR_SIDES = True


# chain 910 (session 23130, the thirteenth thirty's od02, an early-stage investor's "Across 2025, what was the average gap between the dearest
# and the cheapest day-ahead hour of each day at SP15?", given no answer: "dearest" and "cheapest" were not this answer's price words). Each
# day's gap is its dearest hour less its cheapest (or, when a number of hours is named, "the four dearest and the four cheapest", the mean of
# its N dearest hours less the mean of its N cheapest), on California's standard time, for the days whose 24 hours are all held; the mean of
# those gaps leads, with the widest and narrowest day, and the period's sentence follows. This answer reads a calendar year, or the summer of
# one: "the last twelve months" (or past twelve months, past year) asked with no year is refused by name, where it was read as the latest
# past year held without saying so
MATCH = [MATCH[0], tuple(MATCH[1]) + ("dearest", "cheapest", "priciest")] + list(MATCH[2:])
_NUM_130 = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12}
_N_130 = r"(?:(\d{1,2}|" + "|".join(_NUM_130) + r") )?"
DAILY_GAP = re.compile(r"\b(?:gap|difference|range|swing)\b[^?.]{0,60}?\b" + _N_130 + r"(?:dearest|highest|priciest|most expensive|top)\b[^?.]{0,40}?"
                       r"\b(?:cheapest|lowest|least expensive|bottom)\b[^?.]{0,40}?\bhours?\b|"
                       r"\bdaily (?:price )?(?:gap|range|swing|high[- ]low)\b")
LAST_TWELVE = re.compile(r"\b(?:last|past|trailing|latest) (?:twelve|12) months\b|\bpast year\b|\blast 12 ?m\b|\bttm\b")
_compute_130 = compute
_numbers_130 = numbers
_card_130 = card


def compute(in_dir=None, question=None):      # noqa: F811
    q = (question or "").lower()
    if LAST_TWELVE.search(q) and not re.search(r"\b(?:19|20)\d\d\b", q):
        raise NoData("the question asks for the last twelve months; this answer reads a calendar year named, or the summer of one")
    rows, meta = _compute_130(in_dir, question)
    m = DAILY_GAP.search(q)
    if m:
        n_ = re.search(r"\b(\d{1,2}|" + "|".join(_NUM_130) + r") (?:dearest|highest|priciest|most expensive|top|cheapest|lowest)\b", q)
        k = n_.group(1) if n_ else None
        hours = int(k) if k and k.isdigit() else _NUM_130.get(k, 1)
        if not 1 <= hours <= 12:
            raise NoData(f"the question names {hours} hours at each end of a day; this answer reads from 1 to 12")
        meta["daily_gap"] = hours
        for r in rows:
            r["day_local"] = (pd.Timestamp(r["hour_utc"]) + pd.Timedelta(hours=OFFSET)).strftime("%Y-%m-%d")
            r["gap_hours"] = hours
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_130(rows)
    if rows and "day_local" in rows[0]:
        k = rows[0]["gap_hours"]
        by = {}
        for r in rows:
            by.setdefault(r["day_local"], []).append(r["usd_per_mwh"])
        gaps = {d: sum(sorted(v)[-k:]) / k - sum(sorted(v)[:k]) / k for d, v in by.items() if len(v) == 24}
        if gaps:
            wide = min(gaps, key=lambda d: (-round(gaps[d], 6), d))
            narrow = min(gaps, key=lambda d: (round(gaps[d], 6), d))
            out.update({"gap_hours": k, "gap_days": len(gaps), "gap_days_short": len(by) - len(gaps),
                        "gap_mean_usd": round(sum(gaps.values()) / len(gaps), 6), "gap_max_usd": round(gaps[wide], 6), "gap_max_day": wide,
                        "gap_min_usd": round(gaps[narrow], 6), "gap_min_day": narrow})
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_130(rows, meta, n)
    if not meta.get("daily_gap") or "gap_mean_usd" not in n:
        return out
    when = meta.get("when") or meta["year"]
    k = n["gap_hours"]
    words = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve"}

    def day(x):
        return pd.Timestamp(x).strftime("%d %B").lstrip("0")
    ends = ("the dearest and the cheapest day-ahead hour" if k == 1 else
            f"the mean of the {words[k]} dearest and of the {words[k]} cheapest day-ahead hours")
    lead = (f"Across {when}, the gap between {ends} of each day at CAISO's {meta['hub']} hub averaged USD {fmt(n['gap_mean_usd'], 2)} per MWh over "
            f"the {fmt(n['gap_days'], 0)} days whose 24 hours are all held; it was widest on {day(n['gap_max_day'])}, USD {fmt(n['gap_max_usd'], 2)}, "
            f"and narrowest on {day(n['gap_min_day'])}, USD {fmt(n['gap_min_usd'], 2)}. ")
    out["subtitle"] = lead + out["subtitle"]
    out["why"] += (f" A day's gap is {'its dearest hour less its cheapest' if k == 1 else f'the mean of its {words[k]} dearest hours less the mean of its {words[k]} cheapest'}, "
                   f"its days on California's standard time (UTC-8); a day missing an hour is left out ({fmt(n['gap_days_short'], 0)} here), and a tie "
                   "for the widest or narrowest goes to the earliest day.")
    return out


PY = PY + '''if "day_local" in d.columns:      # session 23130: each whole day's N dearest hours' mean less its N cheapest hours' mean
    k = int(d["gap_hours"].iloc[0])
    g = d.groupby("day_local")["usd_per_mwh"].apply(lambda s: s.nlargest(k).mean() - s.nsmallest(k).mean() if len(s) == 24 else None).dropna()
    print("gap_days=%d" % len(g))
    print("gap_mean_usd=%.6f" % g.mean())
    print("gap_max_usd=%.6f" % g.max())
    print("gap_min_usd=%.6f" % g.min())
'''


# chain 910 (session 23149, the fourteenth thirty's pe02, a trader's "In how many hours of 2025 did NP15's day-ahead price exceed SP15's by
# more than $10/MWh?", refused for naming two hubs; and, found beside it, "In how many hours of 2025 did NP15's day-ahead price exceed
# $100/MWh?" given the year's hours below zero, a figure it did not ask for). A price level in dollars named is counted: the hours of the
# period whose price is above it (exceed, above, over, more than, higher than), at or above it (at least, or more), below it (below, under,
# less than, lower than) or at or below it (at most, or less); two levels named are refused. Two hubs named with a level after "by" ("NP15's
# price exceeded SP15's by more than $10") are one hub's price less the other's, each hour both hubs hold, the first hub named first; the
# year (or summer) must have 99 percent of its hours held at both. Such a gap below a level, a level with no word saying which side, months
# or a daily gap with it are refused by name
_LEVEL_149 = re.compile(r"(?:\$|\busd ?)(-?\d[\d,]*(?:\.\d+)?)|(?<![\w.])(-?\d[\d,]*(?:\.\d+)?) ?(?:dollars|usd)\b")
_SIDES_149 = ((">=", r"\bat least\b|\bor more\b|\bor above\b|\bor higher\b"), ("<=", r"\bat most\b|\bor less\b|\bor below\b|\bor lower\b"),
              ("<", r"\bbelow\b|\bunder\b|\bless than\b|\blower than\b|\bbeneath\b|\bfell short\b"),
              (">", r"\bexceed(?:s|ed|ing)?\b|\babove\b|\bover\b|\bmore than\b|\bhigher than\b|\bgreater than\b|\btop(?:s|ped)?\b|\bbeyond\b"))
_WORDS_149 = {">": "above", ">=": "at or above", "<": "below", "<=": "at or below"}
_ABOVE_149 = re.compile(r"\b(?:exceed(?:s|ed|ing)?|above|over|higher than|greater than|more than|top(?:s|ped)?|beyond|outpriced?)\b")
_EITHER_149 = re.compile(r"\b(?:differ\w*|apart|gap|spread|difference|separat\w*|diverg\w*)\b")
# the engine's list refuses "at least 45" and "greater than" for an answer that does not read them: this one reads them beside a level
# in dollars, and refuses them, below, when no level in dollars is named
CONDITIONS_READ = tuple(CONDITIONS_READ) + (r"\bat least \d[\d,]*", r"\bgreater than\b")
_compute_149 = compute
_numbers_149 = numbers
_card_149 = card
_side_number_149 = SIDE_NUMBER


def _level_149(question):
    ql = (question or "").lower()
    found = [(m.start(), float((m.group(1) or m.group(2)).replace(",", ""))) for m in _LEVEL_149.finditer(ql)]
    if not found:
        return None
    if len({x for _, x in found}) > 1:
        raise NoData("the question names more than one price level; this answer counts the hours past one")
    at, x = found[0]
    before = ql[max(0, at - 45):at]
    for op, rx in _SIDES_149:
        if re.search(rx, before):
            return op, x, before
    raise NoData(f"the question names a price of USD {fmt(x, 2)} per MWh and does not say whether the hours above it or below it are counted")


def _hubs_149(question):
    ql = (question or "").lower()
    return [h for _, h in sorted((m.start(), h) for h in HUBS for m in [re.search(rf"\b{h}\b", ql)] if m)]


def _x_149(x):
    return fmt(x, 0) if float(x).is_integer() else fmt(x, 2)


def compute(in_dir=None, question=None):      # noqa: F811
    level = _level_149(question)
    ql = (question or "").lower()
    if level is None:
        if re.search(r"\bat (?:least|most) \d|\bgreater than\b", ql):
            raise NoData("the question names a level with no dollar sign; this answer counts the hours past a price in dollars per MWh, named as "
                         "\"$45\" or \"USD 45\"")
        return _compute_149(in_dir, question)
    op, x, before = level
    hubs = _hubs_149(question)
    if len(hubs) < 2:
        rows, meta = _compute_149(in_dir, question)
        if meta.get("daily_gap") or meta.get("by_month"):
            raise NoData("the question asks for a price level and for months or a daily gap; this answer counts the hours past a level over the "
                         "year (or summer) named, as a whole")
        for r in rows:
            r["level_op"], r["level_usd"] = op, x
        meta["level"] = (op, x)
        return rows, meta
    if len(hubs) > 2:
        raise NoData("the question names three hubs; this answer sets one hub's price against one other's")
    a, b = hubs
    between = ql[re.search(rf"\b{a}\b", ql).end():re.search(rf"\b{b}\b", ql).start()]
    if not re.search(r"\bby\b", before) or op not in (">", ">=") or not _ABOVE_149.search(between) or _EITHER_149.search(ql):
        raise NoData("the question names two hubs and a price level, and does not ask by how much more one hub's price was than the other's "
                     "(as \"NP15's price exceeded SP15's by more than $10\"); this answer counts those hours, and no gap either way")
    got = {}
    for h, o in ((a, b), (b, a)):
        rows, meta = _compute_149(in_dir, re.sub(rf"\b{o}\b(?:'s)?", " ", question, flags=re.IGNORECASE))
        if meta.get("daily_gap") or meta.get("by_month"):
            raise NoData("the question sets one hub against another by a level and asks for months or a daily gap; this answer counts those hours "
                         "over the year (or summer) named, as a whole")
        got[h] = ({r["hour_utc"]: r for r in rows}, meta)
    (ra, ma), (rb, mb) = got[a], got[b]
    if (ma["year"], ma.get("summer")) != (mb["year"], mb.get("summer")):
        raise NoData("the two hubs' periods read are not the same; this answer sets them hour by hour")
    both = sorted(set(ra) & set(rb))
    if len(both) < 0.99 * ma["hours_in_year"]:
        raise NoData(f"the table holds both hubs' prices for {len(both):,} of the {ma['hours_in_year']:,} hours of {ma.get('when') or ma['year']}, "
                     "under 99 percent")
    rows = [{"hub": f"{a.upper()} less {b.upper()}", "entity": f"{HUBS[a]} less {HUBS[b]}", "hour_utc": h, "month_local": ra[h]["month_local"],
             "usd_per_mwh": round(ra[h]["usd_per_mwh"] - rb[h]["usd_per_mwh"], 5), "usd_a": ra[h]["usd_per_mwh"], "usd_b": rb[h]["usd_per_mwh"],
             "level_op": op, "level_usd": x, "table": TABLES[0], "read": max(ra[h]["read"], rb[h]["read"])} for h in both]
    span = pd.DatetimeIndex([pd.Timestamp(h) for h in both]).tz_localize(None) + pd.Timedelta(hours=OFFSET)
    if ma.get("summer"):
        need = pd.date_range(f"{ma['year']}-{SUMMER_MONTHS[0]:02d}-01", f"{ma['year']}-{SUMMER_MONTHS[-1] + 1:02d}-01", freq="h", inclusive="left")
    else:
        need = pd.date_range(f"{ma['year']}-01-01", f"{int(ma['year']) + 1}-01-01", freq="h", inclusive="left")
    meta = dict(ma)
    meta.update({"level": (op, x), "pair": (a.upper(), b.upper()), "hub": f"{a.upper()} and {b.upper()}",
                 "lacking": sorted({t.strftime("%d %B").lstrip("0") for t in need.difference(span)}),
                 "words": f"CAISO's {a.upper()} and {b.upper()} hubs",
                 "asks": f"In how many hours of {ma.get('when') or ma['year']} did the day-ahead price at CAISO's {a.upper()} hub exceed {b.upper()}'s "
                         f"by {'more than ' if op == '>' else ''}USD {_x_149(x)} per MWh{' or more' if op == '>=' else ''}? ({ma['kind']})"})
    return rows, meta


def _count_149(v, op, x):
    return sum(1 for y in v if (y > x if op == ">" else y >= x if op == ">=" else y < x if op == "<" else y <= x))


def numbers(rows):      # noqa: F811
    out = _numbers_149(rows)
    if rows and "level_op" in rows[0]:
        op, x = rows[0]["level_op"], rows[0]["level_usd"]
        out["level_usd"] = x
        out["level_hours"] = _count_149([r["usd_per_mwh"] for r in rows], op, x)
        if "usd_a" in rows[0]:
            out["above_hours"] = sum(1 for r in rows if r["usd_per_mwh"] > 0)
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_149(rows, meta, n)
    if not meta.get("level"):
        return out
    op, x = meta["level"]
    when = meta.get("when") or meta["year"]
    month = {}
    for r in rows:
        month.setdefault(r["month_local"], []).append(r["usd_per_mwh"])
    ms = sorted(month)
    whole = n["hours"] == meta["hours_in_year"]
    if meta.get("pair"):
        a, b = meta["pair"]
        by = f"by more than USD {_x_149(x)} per MWh" if op == ">" else f"by USD {_x_149(x)} per MWh or more"
        span = (f"all {fmt(n['hours'], 0)} hours, both hubs held in each" if whole else
                f"the {fmt(n['hours'], 0)} of {fmt(meta['hours_in_year'], 0)} hours both hubs hold")
        wide = (f"the widest gap of {a} over {b} was USD {fmt(n['max_usd'], 2)}, on {local_day(n['max_hour_utc'])}" if n["max_usd"] > 0 else
                f"{a} was never above {b}")
        tie = n["hours"] - n["above_hours"] - n["negative_hours"]
        eq = f", equal in {fmt(tie, 0)}" if tie else ""
        under = (f"; the widest of {b} over {a}, USD {fmt(-n['min_usd'], 2)}, on {local_day(n['min_hour_utc'])}" if n["min_usd"] < 0 else "")
        out["subtitle"] = (f"In {when}, the day-ahead price at CAISO's {a} hub exceeded {b}'s {by} in {fmt(n['level_hours'], 0)} of {span}; {a} was above "
                           f"{b} in {fmt(n['above_hours'], 0)} hours and below it in {fmt(n['negative_hours'], 0)}{eq}; {wide}{under}; and the mean gap, {a} "
                           f"less {b}, was USD {fmt(n['mean_usd'], 2)}")
        gap = "" if whole else (f" The table lacks one hub's price or both for {meta['hours_in_year'] - n['hours']} hours of {when}, on "
                                f"{', '.join(meta['lacking'][:8])}{' and other days' if len(meta['lacking']) > 8 else ''}; an hour not held is not filled.")
        out["why"] = (f"CAISO's day-ahead locational marginal price (OASIS PRC_LMP) at its {a} and {b} hubs, each hour of {when} in California's local "
                      f"standard time ({meta['kind']}). An hour's gap is {a}'s price less {b}'s, over the hours both hubs hold; it is counted when it is "
                      f"{'more than' if op == '>' else 'at least'} USD {_x_149(x)}.{gap}")
        name = f"Hours {a} exceeded {b} {by}"
        out["callouts"] = [callout(f"CAISO {a} less {b}, day-ahead", f"summer {meta['year']}" if meta.get("summer") else meta["year"],
                                   f"{fmt(n['level_hours'], 0)} hours", "mean gap", f"USD {fmt(n['mean_usd'], 2)}")]
    else:
        w = f"{_WORDS_149[op]} USD {_x_149(x)} per MWh"
        out["subtitle"] = re.sub(r"was below zero in [\d,]+ of ", f"was {w} in {fmt(n['level_hours'], 0)} of ", out["subtitle"], count=1)
        out["why"] += f" An hour is counted when its price is {w}; {fmt(n['negative_hours'], 0)} hours were below zero."
        name = f"Hours with a day-ahead price {w}"
        out["callouts"] = [callout(f"CAISO {meta['hub']}, day-ahead", f"summer {meta['year']}" if meta.get("summer") else meta["year"],
                                   f"{fmt(n['level_hours'], 0)} hours {w}", "highest hour", f"USD {fmt(n['max_usd'], 2)}")]
    out["chart"] = {"kind": "bars_free", "x": ms, "x_label": f"Month of {when}, CAISO {meta['hub']}",
                    "series": [{"name": name, "type": "bar", "unit": "hours", "values": [_count_149(month[m], op, x) for m in ms]}],
                    "y_left_label": "hours", "decimals": 0}
    return out


def SIDE_NUMBER(question, meta, n):      # noqa: F811,N802
    if meta.get("level") and not meta.get("pair"):      # session 23149: the hours past the level named are the figure set side by side
        op, x = meta["level"]
        return ("level_hours", f"Hours of {meta.get('when') or meta['year']} with a day-ahead price {_WORDS_149[op]} USD {_x_149(x)} per MWh", "hours", 0)
    return _side_number_149(question, meta, n)


PY = PY + '''if "level_op" in d.columns:      # session 23149: the hours past the level named (a hub's price, or one hub's price less another's)
    op, x = d["level_op"].iloc[0], float(d["level_usd"].iloc[0])
    v = d["usd_per_mwh"]
    print("level_hours=%d" % {">": v > x, ">=": v >= x, "<": v < x, "<=": v <= x}[op].sum())
    if "usd_a" in d.columns:
        print("above_hours=%d" % (v > 0).sum())
'''


# chain 910 (session 23204, the seventeenth thirty's se02, "For how many hours of 2024 did ZP26 clear negative in the day-ahead market?",
# taken by no answer: no word of its price group). A hub that clears (settles, goes, turns) negative or below zero names its price
MATCH = [MATCH[0], tuple(MATCH[1]) + tuple(f"{v} {w}" for v in ("clear", "clears", "cleared", "clearing", "settle", "settles", "settled", "go", "goes",
                                                                  "went", "turn", "turns", "turned") for w in ("negative", "below zero"))] + list(MATCH[2:])
