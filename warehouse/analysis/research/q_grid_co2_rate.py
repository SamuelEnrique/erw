"""Research answer: how much CO2 a MWh carried on a grid, on average, one grid against another.

Chain 910 (session 23031, the fourth thirty's fb05 and fd01). The first thing a buyer or an investor asks before any
dollar figure: how many kilograms of CO2 a MWh carries on ERCOT against CAISO (or SPP). The rate is the one the flat-load
answer reads and the decision record uses: carbon_intensity_hourly, intensity_demand (EIA-930's CO2 of the electricity
consumed over demand, kg per MWh, by balancing authority: ERCO, CISO, SWPP). The figure is the plain mean of the hours:
each hour counted once, which is what a load that takes the same MW in every hour carries per MWh; a mean weighted by
the grid's own demand would differ and is not given. The period is a calendar year named, or the twelve whole months to
the latest whole month the series hold, on the UTC clock. As in the flat-load answer, a grid is in the answer only when
it holds a rate in at least 95 percent of the period's hours (the series is held for 98.9 percent of 2025 in ERCOT and
98.4 in CAISO, so a 99 percent rule would refuse every grid's 2025), the grids kept are compared over the same hours,
those every kept grid holds, the count is on the card, and no missing hour is filled.

When the question asks for the marginal rate, the same hours are given at EPA AVERT's marginal rate too
(research_marginal.py), for ERCOT and CAISO; a grid with no marginal rate held is left out by name, and a machine
without the table refuses with the table's name. NYISO, ISO-NE, MISO and PJM are in EIA's table; the written answers
compare the three grids whose prices the ERW publishes, and a question that names another is refused by the engine.

Chain 910 (session 23041, the fifth thirty's gd02): the rate by hour of the day. When the question asks for the hours of
the day ("by hour of the day", "the cleanest hour", "on an average day", "the daily shape"), the same hours of the same
period are sorted into the 24 clock hours of the grid's local standard time, all year with no daylight saving shift:
Pacific standard time (UTC-8) for CAISO, as the curtailment-hours answer counts its hours of the day, and Central
standard time (UTC-6) for ERCOT and SPP, as the marginal rate's reader does for Texas. An hour is named by its start, and
in the months of daylight saving time the wall clock reads one hour later. The mean of an hour of the day is the plain
mean of the hourly rates held in it, each hour once, not weighted by demand, as the period's figure is. The cleanest hour
is the one with the lowest mean and the dirtiest the one with the highest (a tie goes to the earlier hour), and the
difference is theirs. The period stays as this answer reads it (a calendar year or the last twelve whole months, cut on
the UTC clock), with the same 95 percent floor for a grid; the floor is also asked of each hour of the day (held on 95
percent of the period's days), and an hour under it keeps its mean in the file, is named in the first sentence and is not
ranked. Two or three grids: each grid's own cleanest and dirtiest hour, over the hours every grid kept holds. One part of
the day (solar hours, peak hours, overnight, a clock hour), a season, and one hour of the year by its date stay refused
by name. No marginal rate is given by hour of the day: asked, it is refused, naming EPA AVERT's table.
"""

import os
import re

import pandas as pd

import ci_caution as cc
import q_flat_load_dollars_tons as flat
import research_marginal as rm
from research_common import NoData, callout, do_file, fmt, named_month, table_line

NAME = "grid_co2_rate"
TITLE = "CO2 PER MWH ON EACH GRID"
ASKS = ("How many kilograms of CO2 did a MWh carry on average on ERCOT, CAISO and SPP (the grid's average hourly rate, EIA-930), one grid against "
        "another, over a year named, a month named with its year, or the last twelve whole months (and at EPA AVERT's marginal rate on ERCOT and "
        "CAISO when that is asked for)? Or how many of those hours the average rate was above or below a rate named in kg per MWh. "
        "Or, asked by hour of the day: the mean in each of the 24 hours of the day, the cleanest and the dirtiest hour, and the difference.")
EXAMPLE = "How many kilograms of CO2 per MWh did ERCOT's grid emit on average in 2025, against CAISO's?"
# three groups; the flat-load answer has four and keeps every question that names a flat load and a size
MATCH = [("co2", "carbon", "emission", " emit"),
         ("per mwh", " a mwh ", "each mwh", "kilogram", " kg ", "intensity", "carbon rate", "co2 rate", "emission rate", "emissions rate", "how clean",
          "how dirty", "per megawatt hour", "per megawatt-hour"),
         ("grid", "ercot", "texas", "caiso", "california", "spp", "southwest power pool")]
AVOID = ("flat", " load", "batter", "storage", "allowance", "curtail", "plant", "generator", "solar farm", "wind farm", "gas turbine", "forecast",
         "per capita", "state's", "county", "vehicle", "retail", "tariff")
# session 23041 (the sixth thirty's hd03 and hc05, taken by no answer at first asking). "Which grid had the lowest-carbon electricity in 2025"
# names the rate by a comparison and no unit: the first group held it ("carbon") and the second did not. "How clean is the Southwest Power
# Pool's grid at night" held the second ("how clean") and the third and no word of the first. The words added are a comparison of the rate
# itself. Bare "low-carbon" is not one of them: it names kinds of generation ("low-carbon capacity in the queue"), which is not this figure.
# engine.words keeps a hyphen, so each is written both ways. A carbon allowance, a credit and an auction stay with the allowance answer (AVOID)
MATCH = [MATCH[0] + ("how clean", "how dirty", "cleanest", "dirtiest"),
         MATCH[1] + ("lowest-carbon", "lowest carbon", "lower-carbon", "lower carbon", "highest-carbon", "highest carbon", "higher-carbon",
                     "higher carbon", "how low-carbon", "how low carbon", "low-carbon grid", "low carbon grid", "carbon-intensive", "carbon intensive",
                     "cleanest grid", "dirtiest grid", "cleanest electricity", "dirtiest electricity", "cleanest power", "dirtiest power",
                     # session 23056: "the cleanest hour of the day on ERCOT's grid in 2025" held the first and third groups and no word of this
                     # one, and was picked by no answer; the hours of the day are this answer's since session 23041
                     "cleanest hour", "dirtiest hour", "greenest hour",
                     # session 23057: "cleaner than 100 g of CO2 per kWh" was picked by no answer and refused with no name; here the count
                     # refuses a rate per kWh by name, and the mean is given in kg per MWh, which is the same number as g per kWh
                     "per kwh", "per kilowatt hour", "per kilowatt-hour"),
         MATCH[2]]
AVOID = AVOID + ("credit", "fuel standard", "auction", "cap-and-trade", "cap and trade", "queue", "capacity")
# chain 910 (session 23069, the eighth thirty's jc04 and jc07): "at which hour of the day was CAISO's grid cleanest" held the first and
# third groups and no word of the second, and "how much dirtier was ERCOT's grid at 7 p.m. than at noon" held none of the first two;
# both were picked by no answer. The hours of the day, and a clock hour (two of them compared are read below), are words of the second
# group; "cleaner" and "dirtier" of the first
MATCH = [MATCH[0] + (" cleaner", " dirtier"),
         MATCH[1] + ("hour of the day", "hours of the day", "hour of day", "time of day", "times of day", "which hour", "what hour",
                     "average day", "typical day", " a m ", " p m ", " am ", " pm ", " noon ", " midnight "),
         MATCH[2]]
NOT_APPLIED = flat.PART_OF_DAY      # session 23049: a part of the day named by a word is refused at the pick whatever the engine's own list holds
PLACES = set(flat.PLACES)
COVERS = {"emission", "carbon intensit"}
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True      # session 23056: a month named with its year (_period)
# session 23083 (the tenth thirty's lc08, "was ERCOT's grid cleaner or dirtier in 2025 than in 2023?", refused as naming more than one
# year): one year set against another is asked once a year (engine.sides_named) for one grid. The grids are not sides: this answer sets
# grids against each other in one card of its own
YEAR_SIDES = True


def SIDE_NUMBER(question, meta, n):      # noqa: N802
    if meta.get("by_hour"):
        raise NoData("one year set against another is read for a grid's average rate over the year, not by hour of the day")
    if meta.get("cut"):
        raise NoData("one year set against another is read for a grid's average rate, not for a count of hours above or below a rate")
    grids = sorted(k[:-len("_kg_mwh")] for k in n if k.endswith("_kg_mwh"))
    if len(grids) != 1:
        raise NoData("one year set against another is read for one grid; the question names more than one")
    g = grids[0]
    if re.search(r"\bmarginal\b", (question or "").lower()) and f"{g}_kg_mwh_marginal" in n:
        return (f"{g}_kg_mwh_marginal", f"EPA AVERT's marginal CO2 rate for {g.upper()}, {meta['words']}", "{} kg of CO2 per MWh", 1)
    return (f"{g}_kg_mwh", f"Average CO2 rate of {g.upper()}'s grid, {meta['words']}", "{} kg of CO2 per MWh", 1)


TABLES = [flat.CI_TABLE, rm.TABLE]
CSV_NAME = "erw_2026_research_grid_co2_rate.csv"
FLOOR = flat.FLOOR
CONDITIONS_READ = (r"summers?", r"winters?", r"springs?", r"autumns?")      # refused by name in compute (the flat-load answer's spans)
# session 23034 (the fifth thirty's ga05 and gd02, asked 13 minutes after this answer was written): "how many tons does a MWh of new solar
# displace" and "the cleanest hour of the day against the dirtiest" were each given the period's mean. Neither is this answer's figure
DISPLACED = re.compile(r"\b(displac\w*|avoid\w*|offset\w*|abat\w*|saves?|saved|saving)\b")
BY_HOUR = re.compile(r"\b(hours? of (?:the |a |an average |a typical )?day|time of day|(?:clean|dirti|green|low|high|bes|wors)\w* hours?|by hour|hour by hour|"
                     r"\d{1,2} ?(?:a m|p m|am|pm)|midnight|noon|midday|evenings?|nights?|overnight|mornings?|afternoons?|daytime|on peak|off peak|peak hours?|"
                     r"solar hours?|weekends?|weekdays?|daily)\b")
# session 23041 (the fifth thirty's gd02, refused since session 23034): the 24 hours of the day are now given when they are what is asked.
# The clock is the grid's local standard time all year (no daylight saving shift): UTC-8 for CAISO, which is how the curtailment-hours answer
# counts its hours of the day (q_curtailment_hours_price_co2: "Pacific standard time, UTC-8 all year"), and UTC-6 for ERCOT and SPP, which is
# research_marginal's offset for Texas. SPP's footprint is almost all on Central time; its one rate is read on Central standard time
STANDARD_UTC = {"ERCOT": -6, "CAISO": -8, "SPP": -6}
ZONE = {"ERCOT": "Central standard time", "CAISO": "Pacific standard time", "SPP": "Central standard time"}
HOUR_MEASURE = "hour of the day"
_OF_DAY = r"(?: of (?:the |a |an average |a typical )?day)?"
_CO2 = r"(?:(?:carbon|co2|emitting|emissions?|polluting|intensive|intensity|rate) )"
# the wordings that ask for the hours of the day. Each is taken out of the question before the spans and the parts of the day are looked for,
# so that "the daily shape" is not refused as "daily" while "the cleanest hour of the day in summer" is still refused for its summer
HOURS_ASKED = re.compile(r"\b(?:(?:cleanest|dirtiest|greenest) hours?" + _OF_DAY + r"|(?:lowest|highest) " + _CO2 + r"*hours?" + _OF_DAY
                         + r"|(?:least|most) " + _CO2 + r"+hours?" + _OF_DAY + r"|(?:which|what) hours?" + _OF_DAY
                         + r"|hours? of (?:the |a |an average |a typical )?day|times? of (?:the )?day|by (?:the )?hour|hour by hour|"
                         r"hourly (?:shape|profile|pattern|curve)|(?:each|every|all|the) (?:of the )?(?:24|twenty four) hours|"
                         r"(?:an?|the) (?:average|typical|mean) day|(?:daily|diurnal|intraday) (?:shape|profile|pattern|cycle|curve|swing|range)|"
                         r"diurnal|intraday)\b")
# one hour of the year, or a day, asked for by its date: neither the period's mean nor an hour of the day is that
ONE_HOUR = re.compile(r"\b((?:single|one|individual|particular|exact|specific) (?:(?:clean|dirti|green|low|high|wors|bes)\w* )?hours?|"
                      r"hours? of (?:the (?:year|month|week|period)|(?:19|20)\d\d)|(?:which|what) (?:day|date|days|dates))\b")


# session 23041: the months of the period are not given by this answer. Until session 23040 these words were in the flat-load answer's
# SPAN_NOT_READ, which this answer reads; that answer now gives the months and took them out of its list, and "in which month of 2025 did
# ERCOT's grid emit the most" came back here as the year's mean. The whole list is kept here as session 23034 wrote it, so that a word
# taken out of the other answer's list is still refused by this one; that answer's list is read beside it, for a word it adds
SPAN_KEPT = re.compile(r"\b(summer|winter|spring|autumn|last fall|this fall|in the fall|quarter|q[1-4]|week|weekend|weekday|yesterday|today|this year|"
                       r"year to date|so far|last year|each month|by month|per month|monthly|each day|per day|daily|peak hours?|on peak|off peak|"
                       r"overnight|at night|evening|morning|midday|(?:which|what|every|a single|one) months?|month by month|"
                       r"(?:dearest|cheapest|costliest|priciest|worst|best|highest|lowest|cleanest|dirtiest|most expensive|least expensive) months?)\b")
# session 23041 (the sixth thirty's hd03): "low-carbon" is now a word of this answer, and "what share of ERCOT's electricity was low-carbon"
# is not its figure. "By what percent" a grid's rate is above another's stays answered (the ratio is in the paragraph)
SHARE = re.compile(r"\b(shares?|fraction|proportion|portion|percent(?:age)? of)\b")
# session 23057 (the seventh thirty's id04, "In how many hours of 2025 was CAISO's grid cleaner than 100 kg of CO2 per MWh?", refused as
# "one hour by its date" for its "hours of 2025"): a count of the hours whose rate was above or below a rate named in kilograms per MWh.
# COUNT is matched against flat._words(question); the rate is read from the question as written, so that "1,000" and "0.5" stay whole
COUNT = re.compile(r"\b(how many (?:of (?:the|its) )?hours|number of hours|count of hours|(?:share|percent(?:age)?|fraction|proportion) of "
                   r"(?:the |its |all )?hours|how often)\b")
CUT = re.compile(r"\b(cleaner than|dirtier than|at or below|at or above|at most|at least|no more than|no less than|not above|not below|below|"
                 r"under|less than|lower than|above|over|more than|higher than|greater than)\s+(?:a rate of\s+)?(\d[\d,]*(?:\.\d+)?)\s*"
                 r"(kg|kgs|kilograms?|kilos?|g|grams?|metric tons?|tonnes?|tons?|t|lbs?|pounds?)\b")
CUT_OP = {"cleaner than": "<", "below": "<", "under": "<", "less than": "<", "lower than": "<",
          "at or below": "<=", "at most": "<=", "no more than": "<=", "not above": "<=",
          "dirtier than": ">", "above": ">", "over": ">", "more than": ">", "higher than": ">", "greater than": ">",
          "at or above": ">=", "at least": ">=", "no less than": ">=", "not below": ">="}
CUT_SAID = {"<": "below", "<=": "at or below", ">": "above", ">=": "at or above"}
KG = ("kg", "kgs", "kilogram", "kilograms", "kilo", "kilos")
PER_KWH = re.compile(r"\bkwh\b|kilowatt")
KWH_SAME = "A rate in grams of CO2 per kWh is the same number as in kilograms per MWh. "


def _cut(question):
    """Session 23057: (op, value, words) of the one rate a count of hours is made against, or NoData by name."""
    q = (question or "").lower()
    found = CUT.findall(q)
    if not found:
        raise NoData("the question counts hours and names no rate in kilograms of CO2 per MWh to count them against (such as \"below 300 kg of "
                     "CO2 per MWh\")")
    if len(found) > 1:
        raise NoData("the question names more than one rate to count hours against; this answer counts against one")
    word, num, unit = found[0]
    kwh = PER_KWH.search(q) is not None
    grams_kwh = unit in ("g", "gram", "grams") and kwh      # grams per kWh is the same number as kilograms per MWh
    if not grams_kwh and (unit not in KG or kwh):
        raise NoData(f"the question names a rate in {unit}{' per kWh' if kwh else ''}; this answer counts hours against a rate in kilograms "
                     "of CO2 per MWh, the unit EIA-930's rate is held in (or in grams per kWh, the same number)")
    op = CUT_OP[word]
    value = float(num.replace(",", ""))
    places = len(num.split(".")[1]) if "." in num else 0      # the rate printed as the question wrote it
    return {"op": op, "value": value, "words": f"{CUT_SAID[op]} {fmt(value, places)} kg of CO2 per MWh", "grams_kwh": grams_kwh}


def _meets(series, cut):
    v = cut["value"]
    return {"<": series < v, "<=": series <= v, ">": series > v, ">=": series >= v}[cut["op"]]


def _clock(k):
    return f"{int(k):02d}:00"


def _period(question, in_dir, grids):
    """Session 23056 (the seventh thirty's ic05, "the average carbon intensity of ERCOT's grid in July 2025", refused as a period): a month
    named with its year is read as that month, cut on the UTC clock as the year is; else the flat-load answer's reader (a year named, or
    the last twelve whole months). A month without its year, more than one month, or a month with more than one year is refused by name."""
    month = named_month(question)
    if month is None:
        return flat._period(question, in_dir, grids, ["co2"])
    if len(set(re.findall(r"\b(?:19|20)\d\d\b", question or ""))) > 1:
        raise NoData("the question names a month and more than one year; this answer reads one month, one year, or the last twelve whole months")
    a = pd.Timestamp(month + "-01", tz="UTC")
    return a, a + pd.DateOffset(months=1), "in " + a.strftime("%B %Y")


def _under_floor(question, in_dir, w):
    """For the refusal of a part of the day (session 23041, hc05): the grids the question names that hold a rate in under 95 percent of the
    period's hours, with their counts, so that the reader is not sent to ask by hour of the day for a period that cannot be given. Words to
    add to the refusal, or "" (no grid named, none under the floor, or a period that cannot be read: the refusal then stands as it is)."""
    grids = [g for g, keys in flat.NAMED.items() if any(f" {k} " in w for k in keys)]
    out = []
    try:
        if not grids:
            return ""
        a, b, words = _period(question, in_dir, grids)
        total = int((b - a) / pd.Timedelta(hours=1))
        for g in grids:
            rate, _read = flat._rates(g, in_dir, a, b)
            if len(rate) < FLOOR * total:
                out.append(f"{g} holds an hourly CO2 rate in {len(rate):,} of the {total:,} hours {words}")
    except NoData:
        return ""
    return ("; " + "; ".join(out) + ", under 95 percent, so its hours of the day are not given for that period either") if out else ""


def compute(in_dir=None, question=None):
    w = flat._words(question)
    by_hour = bool(HOURS_ASKED.search(w))
    rest = HOURS_ASKED.sub(" ", w) if by_hour else w      # session 23041: the question without its words for the hours of the day
    moved = DISPLACED.search(w)
    if moved:
        raise NoData(f"the question asks what is {moved.group(1)}; a grid's average rate is what its average MWh carried, not what one more MWh of "
                     "generation or one less of load takes off the grid, and the ERW holds no table of displaced CO2 by fuel or project")
    # session 23057: a count of the hours above or below a rate. "the hours of 2025" and "the share of the hours" are then the count's words,
    # not one hour by its date and not a share of the grid's electricity; a rate named beside the hours of the day is not applied by them
    count = COUNT.search(w)
    cut = _cut(question) if count else None
    if by_hour and (count or CUT.search((question or "").lower())):
        raise NoData("the question asks for the hours of the day and a rate to count them against; asked by hour of the day this answer gives "
                     "the mean of each hour of the day, and asked how many hours of a period were above or below a rate it counts the hours of "
                     "the period, not both at once")
    share = None if count else SHARE.search(w)
    if share:
        raise NoData(f"the question asks for a share ({share.group(1)}); this answer gives kilograms of CO2 per MWh, a grid's average rate, and not "
                     "the share of a grid's electricity that came from one kind of source")
    one = None if count else ONE_HOUR.search(w)
    if one:
        raise NoData(f"the question asks for one hour or one day of the period by its date ({one.group(1)}); this answer gives the mean of every hour "
                     "of the period, or, asked by hour of the day, the mean in each of the 24 hours of the day, and names no single hour or day")
    # session 23041 (the sixth thirty's hc05, "at night compared with the daytime"): a part of the day is looked for before the spans, so that
    # the refusal says what is read by hour (the span list holds "at night" too, and its refusal names only the year and the twelve months)
    # session 23069 (jc07): two clock hours set against each other ("at 7 p.m. than at noon") are read as two hours of the day, from the
    # same 24 means; a window between two clock hours ("from 10 a.m. to 4 p.m.") stays a part of the day, refused below
    named = _two_hours(question)
    if named:
        by_hour = True
        rest = re.sub(r"\b\d{1,2} ?(?:a m|p m|am|pm)\b|\bnoon\b|\bmidnight\b", " ", rest)
    parts = list(dict.fromkeys(m.group(1) for m in BY_HOUR.finditer(rest)))
    if parts:
        raise NoData(f"the question asks for part of the day or the week ({', '.join(parts)}); this answer gives the mean of every hour of the "
                     "period, or, asked by hour of the day, the mean in each of the 24 hours of the day with the cleanest and the dirtiest, and not "
                     "the rate of one part of the day or of the week" + _under_floor(question, in_dir, w))
    span = SPAN_KEPT.search(rest) or flat.SPAN_NOT_READ.search(rest)
    if span:
        raise NoData(f"the question names a span this answer does not read ({span.group(1)}); it reads a calendar year named, a month named with its "
                     "year, or the last twelve whole months")
    grids = flat._grids(question)
    marginal = rm.asked(question)
    if cut and marginal:      # session 23057: before the marginal table is opened, so the refusal names the count on any machine
        raise NoData(f"the question counts the hours {cut['words']} at the marginal rate; this answer counts hours at each grid's average hourly "
                     f"rate only ({flat.CI_TABLE}, {flat.CI_VARIABLE}), and gives EPA AVERT's marginal rate ({rm.TABLE}) only as the mean of a "
                     "period")
    average = not marginal or any(k in w for k in flat.AVERAGE_WORDS)
    no_marginal = []
    if marginal:
        no_marginal = [g for g in grids if g not in rm.REGION]
        grids = [g for g in grids if g in rm.REGION]
        if not grids:
            raise NoData(rm.not_held(", ".join(no_marginal)))
        for g in grids:      # before any large table: a machine without the table refuses at once and names it
            rm.profile(g, in_dir)
        if by_hour:      # session 23041: no marginal rate by hour of the day, on any machine; the refusal names the table either way
            raise NoData(f"the question asks for the marginal rate by hour of the day; this answer gives the hours of the day at the grid's average "
                         f"rate only ({flat.CI_TABLE}, {flat.CI_VARIABLE}), and EPA AVERT's marginal rate ({rm.TABLE}) only as the mean of a year "
                         "or of the last twelve whole months, asked without the hours of the day")
    a, b, words = _period(question, in_dir, grids)
    total = int((b - a) / pd.Timedelta(hours=1))
    every = pd.Index(pd.date_range(a, b - pd.Timedelta(hours=1), freq="h").strftime("%Y-%m-%dT%H:%M:%SZ"))
    held, left = {}, []
    for g in grids:
        rate, read = flat._rates(g, in_dir, a, b) if average else (None, "")
        own = every if rate is None else rate.index
        if len(own) < FLOOR * total:
            left.append({"grid": g, "hours_held": int(len(own)), "hours_period": total})
            continue
        held[g] = (rate, read, own)
    if not held:
        raise NoData(f"no grid named holds an hourly CO2 rate in at least 95 percent of the hours {words}: "
                     + "; ".join(f"{x['grid']} {x['hours_held']:,} of {x['hours_period']:,} hours" for x in left))
    joint = None
    for g, v in held.items():
        joint = v[2] if joint is None else joint.intersection(v[2])
    if len(joint) < FLOOR * total:
        raise NoData(f"the grids named hold an hourly CO2 rate together in {len(joint):,} of the {total:,} hours {words}, under 95 percent")
    joint = sorted(joint)
    if by_hour:
        return _hours_of_day(in_dir, held, left, joint, total, words, named)
    months = pd.Series([h[:7] for h in joint], index=joint)
    rows = []
    for g, (rate, read, _own) in held.items():
        mrate, mread = rm.rates(g, joint, in_dir) if marginal else (None, "")
        for m, hrs in months.groupby(months).groups.items():
            hrs = list(hrs)
            in_month = pd.Period(m, "M").days_in_month * 24
            if rate is not None:
                rows.append({"grid": g, "measure": "average", "month": m, "hours": len(hrs), "hours_in_month": in_month,
                             "sum": round(float(rate.loc[hrs].sum()), 4), "unit": "kg CO2 per MWh summed over the hours", "table": flat.CI_TABLE,
                             "tables": f"{flat.CI_TABLE} {flat.BA[g]} {flat.CI_VARIABLE}", "read": read,
                             # session 23057: the month's hours whose rate meets the condition asked
                             **({"hours_meeting": int(_meets(rate.loc[hrs], cut).sum()), "condition": cut["words"]} if cut else {})})
            if mrate is not None:
                rows.append({"grid": g, "measure": "marginal", "month": m, "hours": len(hrs), "hours_in_month": in_month,
                             "sum": round(float(mrate.loc[hrs].sum()), 4), "unit": "kg CO2 per MWh summed over the hours (the marginal rate)",
                             "table": rm.TABLE, "tables": f"{rm.TABLE} {rm.REGION[g]} {rm.VARIABLE}", "read": mread})
    for x in left:
        rows.append({"grid": x["grid"], "measure": "left out", "month": "", "hours": x["hours_held"], "hours_in_month": x["hours_period"], "sum": "",
                     "unit": f"hours with a rate {x['hours_held']}; in the period {x['hours_period']}", "table": flat.CI_TABLE, "tables": "", "read": ""})
    for g in no_marginal:
        rows.append({"grid": g, "measure": "left out", "month": "", "hours": 0, "hours_in_month": total, "sum": "",
                     "unit": "no marginal CO2 rate is held for this grid (EPA AVERT's hourly table holds Texas and California only)",
                     "table": rm.TABLE, "tables": "", "read": ""})
    rate_words = ("at each grid's average hourly rate and at EPA AVERT's marginal rate" if average and marginal
                  else "at EPA AVERT's marginal rate" if marginal else "at each grid's average hourly rate")
    asks = ((f"In how many of the hours {words} was the CO2 rate {cut['words']}, at each grid's average hourly rate, on {', '.join(held)}?"
             if cut else f"How many kilograms of CO2 did a MWh carry on average, {rate_words}, {words}, on {', '.join(held)}?")
            + "".join(f" ({x['grid']} was named and is left out: it holds an hourly CO2 rate in under 95 percent of the hours.)" for x in left)
            + "".join(f" ({g} was named and is left out: no marginal rate is held for it.)" for g in no_marginal))
    used = [t for t in TABLES if (t == flat.CI_TABLE and average) or (t == rm.TABLE and marginal)]
    return rows, {"tables": [table_line(t, in_dir) for t in used], "asks": asks, "words": words, "first": joint[0], "last": joint[-1],
                  "hours_period": total, "left": left, "no_marginal": no_marginal, "one_month": total <= 744, "cut": cut,
                  "kwh": PER_KWH.search((question or "").lower()) is not None}


def _two_hours(question):
    """Session 23069: (first, second), two clock hours of the day the question sets against each other ("at 7 p.m. than at noon", "at 6 a.m.
    against 6 p.m."), as hours 0 to 23 on the grid's standard clock; None when it names fewer or more, or two joined as a window."""
    q = (question or "").lower()
    found = list(flat._CLOCK.finditer(q))
    if len(found) != 2:
        return None
    between = q[found[0].end():found[1].start()]
    if not re.search(r"\b(?:than|against|versus|vs|compared (?:with|to))\b", between):
        return None
    hours = []
    for m in found:
        if m.group(6):
            hours.append(12 if m.group(6) == "noon" else 0)
            continue
        twelve = m.group(3) is not None
        h, minutes = int(m.group(1) if twelve else m.group(4)), (m.group(2) if twelve else m.group(5))
        if minutes not in (None, "00") or (twelve and not 1 <= h <= 12) or h > 24:
            raise NoData(f"the question names a clock time this answer cannot read as a whole hour of the day ({m.group(0).strip()})")
        hours.append((h % 12 + (12 if m.group(3).startswith("p") else 0)) if twelve else h % 24)
    if hours[0] == hours[1]:
        raise NoData("the question sets one hour of the day against itself")
    return tuple(hours)


def _hours_of_day(in_dir, held, left, joint, total, words, named=None):
    """Session 23041: (rows, meta) for the hours of the day. One row for each grid kept and each of the 24 hours of its local standard time:
    the hours of the comparison that fall in it, the sum of their rates and their plain mean; an hour of the day held on under 95 percent
    of the period's days is marked not ranked. The period is a whole number of UTC days, so every hour of the day has the same count of days."""
    days = total // 24
    rows = []
    for g, (rate, read, _own) in held.items():
        off = STANDARD_UTC[g]
        r = rate.loc[joint]
        hod = pd.Series([(int(h[11:13]) + off) % 24 for h in joint], index=joint)      # the UTC hour on the grid's standard clock
        for k in range(24):
            v = r[hod == k]
            cnt, s = int(len(v)), round(float(v.sum()), 4)
            rows.append({"grid": g, "measure": HOUR_MEASURE, "hour_of_day": k, "clock": _clock(k), "zone": f"{ZONE[g]} (UTC{off})",
                         "hours": cnt, "days_in_period": days, "sum": s, "mean": round(s / cnt, 4) if cnt else "",
                         "ranked": int(cnt >= FLOOR * days), "hours_in_period": total,
                         "unit": "kg CO2 per MWh: the sum over the hours held in this hour of the day, and their plain mean",
                         "table": flat.CI_TABLE, "tables": f"{flat.CI_TABLE} {flat.BA[g]} {flat.CI_VARIABLE}", "read": read,
                         # session 23069: the two hours the question named, 1 and 2, on the rows of an answer that names them
                         **({"named": 1 if k == named[0] else 2 if k == named[1] else 0} if named else {})})
    for x in left:
        rows.append({"grid": x["grid"], "measure": "left out", "hour_of_day": "", "clock": "", "zone": "", "hours": x["hours_held"],
                     "days_in_period": days, "sum": "", "mean": "", "ranked": "", "hours_in_period": x["hours_period"],
                     "unit": f"hours with a rate {x['hours_held']}; in the period {x['hours_period']}", "table": flat.CI_TABLE, "tables": "", "read": ""})
    zones = flat._list([f"{ZONE[g]}, UTC{STANDARD_UTC[g]}, for {g}" for g in held])
    asks = (f"On an average day {words}, at the grid's average hourly rate: how many kilograms of CO2 a MWh carried in each of the 24 hours of the "
            f"day on {', '.join(held)}, which hour of the day was the cleanest and which the dirtiest, and the difference between the two. The hours "
            f"of the day are local standard time all year ({zones}); the period is cut on the UTC clock."
            + "".join(f" ({x['grid']} was named and is left out: it holds an hourly CO2 rate in under 95 percent of the hours.)" for x in left))
    return rows, {"tables": [table_line(flat.CI_TABLE, in_dir)], "asks": asks, "words": words, "first": joint[0], "last": joint[-1],
                  "hours_period": total, "left": left, "no_marginal": [], "by_hour": True, "days": days, "named": named}


def _numbers_hours(rows):
    """Session 23041: the numbers of the hours of the day, from the rows alone. For each grid: the mean of each hour of the day that holds an
    hour, the cleanest and the dirtiest of the hours ranked (a tie goes to the earlier hour), their difference and ratio from the means as
    printed to four decimals, and the plain mean of every hour counted, which is the period's figure over the same hours."""
    hod = [r for r in rows if r["measure"] == HOUR_MEASURE]
    kept = sorted({r["grid"] for r in hod})
    n = {"grids": len(kept)}
    apart = {}
    for g in kept:
        k = g.lower()
        rs = sorted((r for r in hod if r["grid"] == g), key=lambda r: int(float(r["hour_of_day"])))
        h = sum(int(float(r["hours"])) for r in rs)
        n["hours"], n["hours_period"], n["days_period"] = h, int(float(rs[0]["hours_in_period"])), int(float(rs[0]["days_in_period"]))
        n[f"{k}_kg_mwh"] = round(sum(float(r["sum"]) for r in rs) / h, 4)
        means = {}
        for r in rs:
            hr, cnt = int(float(r["hour_of_day"])), int(float(r["hours"]))
            if cnt:
                n[f"{k}_h{hr:02d}_kg_mwh"] = round(float(r["sum"]) / cnt, 4)
                if int(float(r["ranked"])):
                    means[hr] = n[f"{k}_h{hr:02d}_kg_mwh"]
        n[f"{k}_hours_of_day_ranked"] = len(means)
        if len(means) < 2:
            raise NoData(f"{g} holds its hourly CO2 rate on at least 95 percent of the period's days in {len(means)} of the 24 hours of the day: "
                         "there is no cleanest and dirtiest hour to set apart")
        lo, hi = min(means, key=lambda x: (means[x], x)), max(means, key=lambda x: (means[x], -x))
        n[f"{k}_cleanest_hour"], n[f"{k}_cleanest_kg_mwh"] = lo, means[lo]
        n[f"{k}_dirtiest_hour"], n[f"{k}_dirtiest_kg_mwh"] = hi, means[hi]
        apart[g] = n[f"{k}_cleanest_dirtiest_kg_apart"] = round(means[hi] - means[lo], 4)
        if means[lo] > 0:
            n[f"{k}_dirtiest_over_cleanest"] = round(means[hi] / means[lo], 4)
        named = {int(float(r["named"])): int(float(r["hour_of_day"])) for r in rs if str(r.get("named", "")) not in ("", "0", "0.0")}
        if len(named) == 2:      # session 23069: the first hour named less the second, from the means as printed to four decimals
            a, b = named[1], named[2]
            if f"{k}_h{a:02d}_kg_mwh" not in n or f"{k}_h{b:02d}_kg_mwh" not in n:
                raise NoData(f"{g} holds no hourly CO2 rate in one of the two hours of the day named")
            n[f"{k}_first_named_hour"], n[f"{k}_second_named_hour"] = a, b
            n[f"{k}_first_less_second_kg"] = round(n[f"{k}_h{a:02d}_kg_mwh"] - n[f"{k}_h{b:02d}_kg_mwh"], 4)
    if len(apart) > 1:
        n["narrowest_grid"], n["widest_grid"] = min(apart, key=apart.get), max(apart, key=apart.get)
    return n


def numbers(rows):
    if any(r["measure"] == HOUR_MEASURE for r in rows):      # session 23041: the question was asked by hour of the day
        return _numbers_hours(rows)
    kept = sorted({r["grid"] for r in rows if r["measure"] in ("average", "marginal")})
    n = {"grids": len(kept)}
    avg, mar = {}, {}
    for g in kept:
        k = g.lower()
        a = [r for r in rows if r["grid"] == g and r["measure"] == "average"]
        m = [r for r in rows if r["grid"] == g and r["measure"] == "marginal"]
        h = sum(int(r["hours"]) for r in (a or m))
        n["hours"] = h
        n["hours_period"] = sum(int(r["hours_in_month"]) for r in (a or m))
        if a:
            avg[g] = n[f"{k}_kg_mwh"] = round(sum(float(r["sum"]) for r in a) / h, 4)
            if a[0].get("hours_meeting") not in (None, ""):      # session 23057: a count of the hours above or below a rate
                meet = sum(int(float(r["hours_meeting"])) for r in a)
                n[f"{k}_hours_meeting"] = meet
                n[f"{k}_share_meeting_pct"] = round(meet / h * 100, 4)
        if m:
            mar[g] = n[f"{k}_kg_mwh_marginal"] = round(sum(float(r["sum"]) for r in m) / h, 4)
        if a and m:
            n[f"{k}_marginal_over_average"] = round(sum(float(r["sum"]) for r in m) / sum(float(r["sum"]) for r in a), 4)
    if len(avg) > 1:
        n["lowest_grid"], n["highest_grid"] = min(avg, key=avg.get), max(avg, key=avg.get)
        n["kg_apart"] = round(max(avg.values()) - min(avg.values()), 4)
        n["highest_over_lowest"] = round(max(avg.values()) / min(avg.values()), 4)
    if len(mar) > 1:
        n["lowest_marginal_grid"], n["highest_marginal_grid"] = min(mar, key=mar.get), max(mar, key=mar.get)
        n["kg_apart_marginal"] = round(max(mar.values()) - min(mar.values()), 4)
    return n


def _card_hours(rows, meta, n):
    """Session 23041: the card of the hours of the day. The grid with the widest difference comes first."""
    hod = [r for r in rows if r["measure"] == HOUR_MEASURE]
    kept = sorted({r["grid"] for r in hod}, key=lambda g: (-n[g.lower() + "_cleanest_dirtiest_kg_apart"], g))
    days = n["days_period"]
    share = n["hours"] / meta["hours_period"] * 100
    over = (f"over the {'same ' if len(kept) > 1 else ''}{fmt(n['hours'], 0)} hours {'every grid compared' if len(kept) > 1 else 'it'} holds "
            f"({fmt(share, 1)}% of the period's {fmt(meta['hours_period'], 0)})")

    def of(g, what):
        return n[f"{g.lower()}_{what}"]
    if len(kept) == 1:
        g = kept[0]
        sub = (f"On an average day {meta['words']} on {g}, the cleanest hour of the day began at {_clock(of(g, 'cleanest_hour'))} with "
               f"{fmt(of(g, 'cleanest_kg_mwh'), 1)} kg of CO2 per MWh and the dirtiest at {_clock(of(g, 'dirtiest_hour'))} with "
               f"{fmt(of(g, 'dirtiest_kg_mwh'), 1)} kg, {fmt(of(g, 'cleanest_dirtiest_kg_apart'), 1)} kg apart ({ZONE[g]}), {over}")
    else:
        sub = (f"On an average day {meta['words']}, the dirtiest hour of the day carried "
               + flat._list([f"{fmt(of(g, 'cleanest_dirtiest_kg_apart'), 1)} kg "
                             + ("of CO2 per MWh more than the cleanest" if i == 0 else "more") + f" on {g} "
                             f"({fmt(of(g, 'cleanest_kg_mwh'), 1)} kg in the hour from {_clock(of(g, 'cleanest_hour'))}, "
                             f"{fmt(of(g, 'dirtiest_kg_mwh'), 1)} kg from {_clock(of(g, 'dirtiest_hour'))}, {ZONE[g]})" for i, g in enumerate(kept)])
               + f", {over}")
    if meta.get("named"):      # session 23069: the two hours named lead, and the cleanest and the dirtiest follow
        def pair(g):
            d = of(g, "first_less_second_kg")
            return (f"on {g} the hour from {_clock(of(g, 'first_named_hour'))} carried {fmt(of(g, 'h%02d_kg_mwh' % of(g, 'first_named_hour')), 1)} kg "
                    f"of CO2 per MWh and the hour from {_clock(of(g, 'second_named_hour'))} "
                    f"{fmt(of(g, 'h%02d_kg_mwh' % of(g, 'second_named_hour')), 1)} kg, {fmt(abs(d), 1)} kg "
                    f"{'more' if d > 0 else 'less' if d < 0 else 'apart'} ({ZONE[g]} all year)")
        rest = sub.replace(f", {over}", "")
        for lead in (f"On an average day {meta['words']} on {kept[0]}, ", f"On an average day {meta['words']}, "):
            if rest.startswith(lead):      # the period is said once, in the first sentence
                rest = rest[len(lead):]
                break
        sub = f"On an average day {meta['words']}, " + flat._list([pair(g) for g in kept]) + f", {over}. " + rest[0].upper() + rest[1:]
    sub += "".join(f". {x['grid']} was named and is left out: it holds an hourly CO2 rate in {fmt(x['hours_held'], 0)} of the period's "
                   f"{fmt(x['hours_period'], 0)} hours" for x in meta["left"])
    under = {g: sorted((int(r["hour_of_day"]), int(r["hours"])) for r in hod if r["grid"] == g and not int(r["ranked"])) for g in kept}
    for g in kept:      # an hour of the day under the floor is named in the first sentence, with its days, and is not ranked
        if under[g]:
            many = len(under[g]) > 1
            sub += (f". On {g} the hour{'s' if many else ''} of the day from " + flat._list([f"{_clock(k)} ({fmt(c, 0)} days)" for k, c in under[g]])
                    + f" {'are' if many else 'is'} held on under 95 percent of the period's {fmt(days, 0)} days and {'are' if many else 'is'} not ranked")
    why = ("Each of the 24 hours of the day is the plain mean of the hourly rates held in that clock hour over the period: each hour held counted "
           "once, not weighted by the grid's demand, as this answer's figure for the whole period is. The cleanest hour is the one with the lowest "
           "mean and the dirtiest the one with the highest; a tie goes to the earlier hour; the difference is between those two means. The clock is "
           "local standard time all year, with no daylight saving shift: "
           + flat._list([f"{ZONE[g]} (UTC{STANDARD_UTC[g]}) for {g}" for g in kept])
           + ", the same convention the curtailment-hours answer uses for CAISO's hours of the day. An hour is named by its start (12:00 is the "
           "hour from 12:00 to 13:00), and in the months of daylight saving time the wall clock reads one hour later than the hour named. The "
           "period is cut on the UTC clock, as this answer's figure for a year is: its first hour is "
           + flat._list([f"{_clock(24 + off)} of the day before on {z}" for z, off in dict.fromkeys((ZONE[g], STANDARD_UTC[g]) for g in kept)])
           + f". An hour of the day is ranked only when it is held on at least 95 percent of the period's {fmt(days, 0)} days. ")
    for g in kept:
        why += (f"{g}: {fmt(of(g, 'hours_of_day_ranked'), 0)} of the 24 hours of the day are ranked; the mean of every hour counted was "
                f"{fmt(of(g, 'kg_mwh'), 1)} kg of CO2 per MWh"
                + (f", and the dirtiest hour carried {fmt(of(g, 'dirtiest_over_cleanest'), 2)} times the cleanest" if f"{g.lower()}_dirtiest_over_cleanest" in n else "")
                + ". ")
        if under[g]:
            why += ("Not ranked on " + g + ", each with its mean over the days it holds: "
                    + flat._list([f"{_clock(k)} ({fmt(c, 0)} of {fmt(days, 0)} days"
                                  + (f", {fmt(of(g, f'h{k:02d}_kg_mwh'), 1)} kg" if f"{g.lower()}_h{k:02d}_kg_mwh" in n else ", no hour held") + ")"
                                  for k, c in under[g]]) + ". ")
    if len(kept) > 1:
        why += f"The difference between the cleanest and the dirtiest hour was widest on {n['widest_grid']} and narrowest on {n['narrowest_grid']}. "
    for x in meta["left"]:
        why += (f"{x['grid']} was named and is not in it: it holds an hourly CO2 rate in {fmt(x['hours_held'], 0)} of the period's "
                f"{fmt(x['hours_period'], 0)} hours, under 95 percent. ")
    if cc.applies(kept):      # session 23047 (find C910-F9): CAISO's hours of the day are read from a rate under a caution
        sub += ". " + cc.SHORT
        why += cc.caution(meta.get("first"), meta.get("last"))
    why += ("The rate is EIA-930's CO2 of the electricity consumed over demand, by balancing authority (carbon_intensity_hourly, intensity_demand: "
            "ERCO, CISO, SWPP). It is what the grid's average MWh carried in the hour, not what one more MWh of load would add: no marginal rate is "
            "given by hour of the day. Every season and every day of the week is in each hour's mean: the hours of one season, of weekdays or of one "
            "part of the day are not given apart. The figures are of the hours counted, not of the whole period; no missing hour is filled. The "
            "file holds one row for each grid and hour of the day.")
    x = [_clock(k) for k in range(24)]
    series = [{"name": f"{g}, {ZONE[g]}", "type": "line", "unit": "kg/MWh",
               "values": [round(of(g, f"h{k:02d}_kg_mwh"), 1) if f"{g.lower()}_h{k:02d}_kg_mwh" in n else None for k in range(24)]} for g in kept]
    label = f"{ZONE[kept[0]]} (UTC{STANDARD_UTC[kept[0]]})" if len({ZONE[g] for g in kept}) == 1 else "each grid's own local standard time"
    chart = {"kind": "lines", "x": x, "x_label": f"Hour of the day beginning, {label}, {meta['words']}", "series": series,
             "y_left_label": "kg CO2 per MWh", "decimals": 1}
    outs = [callout(f"{g}: CO2 per MWh by hour of the day", f"cleanest, from {_clock(of(g, 'cleanest_hour'))}", f"{fmt(of(g, 'cleanest_kg_mwh'), 1)} kg",
                    f"dirtiest, from {_clock(of(g, 'dirtiest_hour'))}", f"{fmt(of(g, 'dirtiest_kg_mwh'), 1)} kg", "") for g in kept]
    outs.append(callout("Hours counted", "of the period", fmt(meta["hours_period"], 0), "counted", fmt(n["hours"], 0), ""))
    return {"title": TITLE + ", BY HOUR OF THE DAY", "subtitle": sub, "why": why, "chart": chart, "callouts": outs}


def card(rows, meta, n):
    if meta.get("by_hour"):      # session 23041
        return _card_hours(rows, meta, n)
    has_a, has_m = any(r["measure"] == "average" for r in rows), any(r["measure"] == "marginal" for r in rows)
    kept = sorted({r["grid"] for r in rows if r["measure"] in ("average", "marginal")},
                  key=lambda g: n[g.lower() + ("_kg_mwh" if has_a else "_kg_mwh_marginal")])
    share = n["hours"] / meta["hours_period"] * 100
    over = (f"over the {'same ' if len(kept) > 1 else ''}{fmt(n['hours'], 0)} hours {'every grid compared' if len(kept) > 1 else 'it'} holds "
            f"({fmt(share, 1)}% of the period's {fmt(meta['hours_period'], 0)})") if has_a else f"over the period's {fmt(n['hours'], 0)} hours"
    parts = []
    if has_a:
        parts.append("a MWh carried " + flat._list([f"{fmt(n[g.lower() + '_kg_mwh'], 1)} kg of CO2 on {g}" for g in kept])
                     + (" at the grid's average rate" if has_m else "")
                     + (f", {fmt(n['kg_apart'], 1)} kg apart" if len(kept) > 1 else ""))
    if has_m:
        parts.append(("and " if has_a else "a MWh carried ") + flat._list([f"{fmt(n[g.lower() + '_kg_mwh_marginal'], 1)} kg on {g}" for g in kept])
                     + " at EPA AVERT's marginal rate")
    out_first = "".join(f". {x['grid']} was named and is left out: it holds an hourly CO2 rate in {fmt(x['hours_held'], 0)} of the period's "
                        f"{fmt(x['hours_period'], 0)} hours" for x in meta["left"])
    out_first += "".join(f". {g} was named and is left out: no marginal rate is held for it" for g in meta.get("no_marginal", []))
    sub = f"On average {meta['words']}, " + ", ".join(parts) + f", {over}" + out_first
    why = "The figure is the plain mean of the hours counted: each hour once, which is what a load taking the same MW in every hour carries per MWh. "
    cut = meta.get("cut")
    if cut:      # session 23057: the count of the hours above or below a rate leads; the mean follows it
        said = meta["words"][0].upper() + meta["words"][1:]
        if len(kept) == 1:
            g, k = kept[0], kept[0].lower()
            sub = (f"{said}, {g}'s grid rate was {cut['words']} in {fmt(n[k + '_hours_meeting'], 0)} of the {fmt(n['hours'], 0)} hours it holds "
                   f"({fmt(n[k + '_share_meeting_pct'], 1)}%); the period has {fmt(meta['hours_period'], 0)} hours, and the rate's mean over the hours "
                   f"held was {fmt(n[k + '_kg_mwh'], 1)} kg" + out_first)
        else:
            sub = (f"{said}, the grid rate was {cut['words']} in "
                   + flat._list([f"{fmt(n[g.lower() + '_hours_meeting'], 0)} hours on {g} ({fmt(n[g.lower() + '_share_meeting_pct'], 1)}%)" for g in kept])
                   + f", of the same {fmt(n['hours'], 0)} hours every grid compared holds ({fmt(share, 1)}% of the period's "
                   f"{fmt(meta['hours_period'], 0)})" + out_first)
        why = (f"An hour is counted when the grid's average rate in it, as EIA-930 gives it, was {cut['words']}; an hour with no rate held is "
               "counted neither way, and none is filled. The share is of the hours held, not of the period. The mean is the plain mean of the hours "
               "held, each hour once. ")
    if meta.get("kwh"):      # session 23057: the question named a rate per kWh
        why += KWH_SAME
    if meta.get("one_month"):      # session 23056
        why += (f"The month is cut on the UTC clock, as a year is: from its first day at 00:00 UTC, {meta['hours_period']:,} hours, so its first "
                "hours on the grid's own clock fall in the month before. ")
    if has_a and len(kept) > 1:
        why += (f"The highest average rate was on {n['highest_grid']} and the lowest on {n['lowest_grid']}: {fmt(n['highest_over_lowest'], 2)} times as much "
                "CO2 per MWh. ")
    if has_a and has_m:
        why += ("The marginal rate is " + flat._list([f"{fmt(n[g.lower() + '_marginal_over_average'], 2)} times the average rate on {g}" for g in kept]) + ". ")
    if has_m and len(kept) > 1:
        why += (f"At the marginal rate the highest was on {n['highest_marginal_grid']} and the lowest on {n['lowest_marginal_grid']}, "
                f"{fmt(n['kg_apart_marginal'], 1)} kg apart. ")
    for x in meta["left"]:
        why += (f"{x['grid']} was named and is not in it: it holds an hourly CO2 rate in {fmt(x['hours_held'], 0)} of the period's "
                f"{fmt(x['hours_period'], 0)} hours, under 95 percent. ")
    for g in meta.get("no_marginal", []):
        why += f"{g} was named and is not in it: {rm.not_held(g)}. "
    first = "average" if has_a else "marginal"
    lacking = sorted({r["month"] for r in rows if r["measure"] == first and int(r["hours"]) < 0.99 * int(r["hours_in_month"])})
    if lacking:
        why += "Months with under 99 percent of their hours in the comparison: " + ", ".join(lacking) + ". "
    if has_a:
        why += ("The average rate is EIA-930's CO2 of the electricity consumed over demand, by balancing authority (carbon_intensity_hourly, "
                "intensity_demand: ERCO, CISO, SWPP). It is what the grid's average MWh carried in the hour, not what one more MWh of load would add, "
                "and a mean weighted by the grid's own demand would differ from this one. ")
        if cc.applies(kept):      # session 23047 (find C910-F9)
            sub += ". " + cc.SHORT
            why += cc.caution(meta.get("first"), meta.get("last"))
    if has_m:
        why += f"The marginal rate of an hour is {rm.WORDS}. {rm.CAVEAT} "
    why += ("The figures are of the hours counted, not of the whole period; no missing hour is filled. The comparison is of ERCOT, CAISO and SPP, the "
            "three grids whose prices the ERW publishes.")
    series = []
    if has_a:
        series.append({"name": "Average rate, kg CO2 per MWh", "type": "bar", "unit": "kg/MWh", "values": [round(n[g.lower() + "_kg_mwh"], 1) for g in kept]})
    if has_m:
        series.append({"name": "EPA AVERT's marginal rate, kg CO2 per MWh", "type": "bar", "unit": "kg/MWh",
                       "values": [round(n[g.lower() + "_kg_mwh_marginal"], 1) for g in kept]})
    chart = {"kind": "bars_free", "x": kept, "x_label": "Grid", "series": series, "y_left_label": "kg CO2 per MWh", "decimals": 1}
    lo, hi = kept[0], kept[-1]
    outs = []
    if cut:      # session 23057: the hours that met the rate, month by month (UTC months), one bar for each grid
        months = sorted({r["month"] for r in rows if r["measure"] == "average"})
        chart = {"kind": "bars_free", "x": months, "x_label": "Month (UTC)", "y_left_label": "Hours", "decimals": 0,
                 "series": [{"name": f"Hours {cut['words']} on {g}", "type": "bar", "unit": "hours",
                             "values": [sum(int(r["hours_meeting"]) for r in rows if r["measure"] == "average" and r["grid"] == g and r["month"] == mo)
                                        for mo in months]} for g in kept]}
        outs.append(callout(f"Hours {cut['words']}", lo, fmt(n[lo.lower() + "_hours_meeting"], 0), hi, fmt(n[hi.lower() + "_hours_meeting"], 0), ""))
    if has_a:
        outs.append(callout("CO2 per MWh at the average hourly rate", lo, f"{fmt(n[lo.lower() + '_kg_mwh'], 1)} kg", hi, f"{fmt(n[hi.lower() + '_kg_mwh'], 1)} kg", ""))
    if has_m:
        outs.append(callout("CO2 per MWh at EPA AVERT's marginal rate", lo, f"{fmt(n[lo.lower() + '_kg_mwh_marginal'], 1)} kg", hi,
                            f"{fmt(n[hi.lower() + '_kg_mwh_marginal'], 1)} kg", ""))
    outs.append(callout("Hours counted", "of the period", fmt(meta["hours_period"], 0), "counted", fmt(n["hours"], 0), ""))
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart, "callouts": outs}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, grid_co2_rate). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
hod = d[d["measure"] == "hour of the day"]      # a question asked by hour of the day: one row for each grid and hour of its local standard time
for g, x in hod.groupby("grid"):
    k = g.lower()
    hours, sums = [int(v) for v in x["hours"]], [float(v) for v in x["sum"]]
    print("%%s_kg_mwh=%%.4f" %% (k, sum(sums) / sum(hours)))      # the plain mean of every hour counted
    means = {}
    for hr, c, s, ranked in zip(x["hour_of_day"], hours, sums, x["ranked"]):
        if c:
            m = round(s / c, 4)      # the hour of the day's mean, as printed to four decimals
            print("%%s_h%%02d_kg_mwh=%%.4f" %% (k, int(hr), m))
            if int(ranked):      # held on at least 95 percent of the period's days
                means[int(hr)] = m
    lo, hi = min(means, key=lambda v: (means[v], v)), max(means, key=lambda v: (means[v], -v))      # a tie goes to the earlier hour
    print("%%s_hours_of_day_ranked=%%d" %% (k, len(means)))
    print("%%s_cleanest_hour=%%d" %% (k, lo))
    print("%%s_cleanest_kg_mwh=%%.4f" %% (k, means[lo]))
    print("%%s_dirtiest_hour=%%d" %% (k, hi))
    print("%%s_dirtiest_kg_mwh=%%.4f" %% (k, means[hi]))
    if "named" in x.columns and (x["named"] > 0).sum() == 2:      # the two hours the question named, first less second
        a, b = int(x.loc[x["named"] == 1, "hour_of_day"].iloc[0]), int(x.loc[x["named"] == 2, "hour_of_day"].iloc[0])
        ma = round(float(x.loc[x["named"] == 1, "sum"].iloc[0]) / int(x.loc[x["named"] == 1, "hours"].iloc[0]), 4)
        mb = round(float(x.loc[x["named"] == 2, "sum"].iloc[0]) / int(x.loc[x["named"] == 2, "hours"].iloc[0]), 4)
        print("%%s_first_named_hour=%%d" %% (k, a))
        print("%%s_second_named_hour=%%d" %% (k, b))
        print("%%s_first_less_second_kg=%%.4f" %% (k, ma - mb))
    print("%%s_cleanest_dirtiest_kg_apart=%%.4f" %% (k, means[hi] - means[lo]))
    if means[lo] > 0:
        print("%%s_dirtiest_over_cleanest=%%.4f" %% (k, means[hi] / means[lo]))
if len(hod):
    print("grids=%%d" %% hod["grid"].nunique())
    print("hours=%%d" %% sum(int(v) for v in x["hours"]))      # the same hours for every grid compared
    print("hours_period=%%d" %% int(hod["hours_in_period"].iloc[0]))
    print("days_period=%%d" %% int(hod["days_in_period"].iloc[0]))
    sys.exit(0)
d = d[d["measure"].isin(["average", "marginal"])]
avg, mar = {}, {}
for g, x in d.groupby("grid"):
    a, m = x[x["measure"] == "average"], x[x["measure"] == "marginal"]
    h = int((a if len(a) else m)["hours"].sum())
    k = g.lower()
    if len(a):
        avg[g] = a["sum"].astype(float).sum() / h
        print("%%s_kg_mwh=%%.4f" %% (k, avg[g]))
        if "hours_meeting" in a.columns and a["hours_meeting"].notna().any():      # a count of the hours above or below a rate
            meet = int(a["hours_meeting"].astype(float).sum())
            print("%%s_hours_meeting=%%d" %% (k, meet))
            print("%%s_share_meeting_pct=%%.4f" %% (k, meet / h * 100))      # of the hours held
    if len(m):
        mar[g] = m["sum"].astype(float).sum() / h
        print("%%s_kg_mwh_marginal=%%.4f" %% (k, mar[g]))
    if len(a) and len(m):
        print("%%s_marginal_over_average=%%.4f" %% (k, m["sum"].astype(float).sum() / a["sum"].astype(float).sum()))
print("hours=%%d" %% h)
if len(avg) > 1:
    print("kg_apart=%%.4f" %% (round(max(avg.values()), 4) - round(min(avg.values()), 4)))
    print("highest_over_lowest=%%.4f" %% (round(max(avg.values()), 4) / round(min(avg.values()), 4)))
if len(mar) > 1:
    print("kg_apart_marginal=%%.4f" %% (round(max(mar.values()), 4) - round(min(mar.values()), 4)))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, grid_co2_rate: reproduces the card's numbers from its CSV",
        "* a rate the question did not ask for has no rows: its column then prints as missing",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "* session 23041: a question asked by hour of the day. The file then holds one row for each grid and hour of the day, in a column",
        "* hour_of_day; the block below prints those numbers and ends the do-file. A tie between two hours goes to the earlier one on the card",
        "capture confirm variable hour_of_day",
        ["if _rc == 0 {",
         '    keep if measure == "hour of the day"',
         "    destring hour_of_day hours sum ranked hours_in_period days_in_period, replace force",
         "    gen double kg_mwh_hour = round(sum / hours, 0.0001) if hours > 0",
         "    bysort grid: egen double h = total(hours)",
         "    bysort grid: egen double s = total(sum)",
         "    gen double kg_mwh = s / h",
         "    bysort grid: egen double cleanest_kg_mwh = min(kg_mwh_hour) if ranked == 1",
         "    bysort grid: egen double dirtiest_kg_mwh = max(kg_mwh_hour) if ranked == 1",
         "    bysort grid: egen double hours_of_day_ranked = total(ranked)",
         "    gen double cleanest_dirtiest_kg_apart = dirtiest_kg_mwh - cleanest_kg_mwh",
         "    gen double dirtiest_over_cleanest = dirtiest_kg_mwh / cleanest_kg_mwh if cleanest_kg_mwh > 0",
         "    format kg_mwh_hour kg_mwh cleanest_kg_mwh dirtiest_kg_mwh cleanest_dirtiest_kg_apart dirtiest_over_cleanest %12.4f",
         "    sort grid hour_of_day",
         "    list grid hour_of_day hours ranked kg_mwh_hour, noobs sepby(grid)",
         "    list grid hour_of_day cleanest_kg_mwh kg_mwh hours_of_day_ranked if ranked == 1 & kg_mwh_hour == cleanest_kg_mwh, noobs",
         "    list grid hour_of_day dirtiest_kg_mwh cleanest_dirtiest_kg_apart dirtiest_over_cleanest if ranked == 1 & kg_mwh_hour == dirtiest_kg_mwh, noobs",
         '    display "hours=" h[1]',
         '    display "hours_period=" hours_in_period[1]',
         '    display "days_period=" days_in_period[1]',
         "    exit",
         "}"],
        'keep if measure == "average" | measure == "marginal"',
        "destring hours sum, replace force",
        "* session 23057: a count of the hours above or below a rate (the column condition says which): the hours that met it, by grid,",
        "* and their share of the hours held",
        "capture confirm variable hours_meeting",
        ["if _rc == 0 {",
         "    preserve",
         '    keep if measure == "average"',
         "    destring hours_meeting, replace force",
         "    collapse (sum) hours_meeting hours, by(grid)",
         "    gen double share_meeting_pct = hours_meeting / hours * 100",
         "    format share_meeting_pct %12.4f",
         "    list grid hours_meeting hours share_meeting_pct, noobs",
         "    restore",
         "}"],
        'gen double s_avg = sum if measure == "average"',
        'gen double s_mar = sum if measure == "marginal"',
        "bysort grid measure: egen double h = total(hours)",
        "collapse (sum) s_avg s_mar (max) h (count) n_avg = s_avg n_mar = s_mar, by(grid)",
        "gen double kg_mwh = s_avg / h if n_avg > 0",
        "gen double kg_mwh_marginal = s_mar / h if n_mar > 0",
        "gen double marginal_over_average = s_mar / s_avg if n_avg > 0 & n_mar > 0",
        "format kg_mwh kg_mwh_marginal marginal_over_average %12.4f",
        "list grid kg_mwh kg_mwh_marginal marginal_over_average h, noobs",
        "quietly summarize kg_mwh",
        'display "kg_apart=" %12.4f r(max) - r(min)',
        'display "highest_over_lowest=" %12.4f r(max) / r(min)',
        "quietly summarize kg_mwh_marginal",
        'display "kg_apart_marginal=" %12.4f r(max) - r(min)',
        'display "hours=" h[1]',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23166, the fifteenth thirty's qf03, "In how many hours of 2025 did ERCOT's grid emit less than 0.2 tons of CO2 per MWh?",
# refused for its unit). A rate named in tons, tonnes or metric tons per MWh is read in kilograms: a ton as a metric ton (1,000 kg), the unit
# of every CO2 tonnage the ERW gives, the card saying so and that a US short ton is 907.18474 kg; a rate in pounds per MWh at 0.45359237 kg a
# pound, exact. Per kWh, a ton or a pound is still refused by name. The count is then made as before, against the rate in kilograms
TON_166 = ("metric ton", "metric tons", "tonne", "tonnes", "ton", "tons", "t")
LB_166 = ("lb", "lbs", "pound", "pounds")
_cut_166 = _cut
_card_166 = card


def _cut(question):      # noqa: F811
    q = (question or "").lower()
    found = CUT.findall(q)
    if len(found) != 1 or found[0][2] not in TON_166 + LB_166 or PER_KWH.search(q):
        return _cut_166(question)
    word, num, unit = found[0]
    value = float(num.replace(",", ""))
    places = len(num.split(".")[1]) if "." in num else 0
    if unit in LB_166:
        kg = value * 0.45359237
        said = f"{fmt(value, places)} pounds of CO2 per MWh ({fmt(kg, 1)} kg)"
        note = (f"The rate asked, {fmt(value, places)} pounds of CO2 per MWh, is {fmt(kg, 3)} kg at 0.45359237 kg a pound; EIA-930's rate is held in "
                "kilograms. ")
    else:
        kg = value * 1000
        metric = unit in ("metric ton", "metric tons", "tonne", "tonnes")
        said = f"{fmt(value, places)} {'tonnes' if metric else 'tons'} of CO2 per MWh ({fmt(kg, 0 if kg == round(kg) else 1)} kg)"
        note = (f"The rate asked is read in kilograms, {fmt(kg, 1)} kg per MWh: " + ("a tonne is 1,000 kg. " if metric else
                f"a ton is read as a metric ton (1,000 kg), the unit of every CO2 tonnage the ERW gives; in US short tons (907.18474 kg) the rate "
                f"would be {fmt(value * 907.18474, 1)} kg, and the count is not given for it. "))
    op = CUT_OP[word]
    return {"op": op, "value": round(kg, 9), "words": f"{CUT_SAID[op]} {said}", "grams_kwh": False, "note": note}


def card(rows, meta, n):      # noqa: F811
    out = _card_166(rows, meta, n)
    if (meta.get("cut") or {}).get("note"):
        out["why"] = out["why"] + (" " if not out["why"].endswith(" ") else "") + meta["cut"]["note"].strip()
    return out


# chain 910 (session 23175, the sixteenth thirty's ra04, a battery operator's "In which month of 2025 was ERCOT's grid CO2 rate highest on
# average, in kg per MWh, and what did the North hub's day-ahead price average that month?", given the month of the highest price by
# ercot_hub_price, with the year's rate). The months of the period ranked by each grid's average rate: the rows were already a month each
# (the UTC clock, as the year is cut); a month is ranked when it holds 99 percent of its hours, and at least two must be. "Highest",
# "dirtiest" or none asks the highest first; "lowest", "cleanest" or "least" the lowest. One of ERCOT's hubs named with a price beside a
# single grid ERCOT gives that hub's mean day-ahead price over the same month's hours (the UTC clock too), from the hub tables the flat-load
# answer reads. A part of the day, a count of hours against a rate, the marginal rate and "by hour" are not read by month: they keep their
# own readings or refusals
MONTHS_175 = re.compile(r"\b(?:in )?(?:which|what) months?(?: of)?\b|\b(?:in |for )?each month\b|\bby month\b|\bper month\b|\bmonth by month\b|"
                        r"\b(?:in |for )?every month\b|\bmonthly\b|\b(?:highest|lowest|cleanest|dirtiest) months?\b")
LOW_175 = re.compile(r"\b(lowest|cleanest|least|smallest)\b")
THAT_MONTH_175 = re.compile(r"\b(?:in |over |for |during )?(?:that|this|the same) month\b")
HUB_175 = {"HB_NORTH": "north hub", "HB_HOUSTON": "houston hub", "HB_SOUTH": "south hub", "HB_WEST": "west hub", "HB_HUBAVG": "hub average"}
HUB_SAID_175 = {"HB_NORTH": "North hub", "HB_HOUSTON": "Houston hub", "HB_SOUTH": "South hub", "HB_WEST": "West hub", "HB_HUBAVG": "hub average"}
PRICE_175 = re.compile(r"\b(prices?|day[- ]ahead|power cost|usd|dollars?)\b")
_compute_175 = compute
_numbers_175 = numbers
_card_175 = card


def _hub_175(question):
    q = (question or "").lower()
    named = [h for h, w in HUB_175.items() if re.search(rf"\b{w}\b", q)]
    if not named or not PRICE_175.search(q):
        return None
    if len(named) > 1:
        raise NoData("the question names more than one of ERCOT's hubs; this answer gives one hub's day-ahead price beside the month of a CO2 rate")
    return named[0]


def compute(in_dir=None, question=None):      # noqa: F811
    w = flat._words(question)
    # session 23175: "price" is in COVERS so that the engine lets ra04 through; any price but the one below is refused here by name
    priced = " price" in w
    plain = not MONTHS_175.search(w) or HOURS_ASKED.search(w) or COUNT.search(w) or rm.asked(question)
    if priced and (plain or _hub_175(question) is None):
        raise NoData("the question asks for a price beside the CO2 rate; this answer gives a grid's CO2 rate, and a price only as one of ERCOT's "
                     "hubs named, its mean day-ahead price in the month of the rate asked by month (\"in which month of 2025 was ERCOT's grid "
                     "CO2 rate highest, and what did the North hub's day-ahead price average that month?\"); a load's dollars and tons are the "
                     "flat-load answer's")
    if plain:
        return _compute_175(in_dir, question)
    low = LOW_175.search(w) is not None
    hub = _hub_175(question)
    q2 = MONTHS_175.sub(" ", (question or "").lower())
    if hub:
        q2 = THAT_MONTH_175.sub(" ", q2)
    rows, meta = _compute_175(in_dir, q2)
    if meta.get("by_hour") or meta.get("cut"):
        return rows, meta
    grids = sorted({r["grid"] for r in rows if r["measure"] == "average"})
    if hub and grids != ["ERCOT"]:
        raise NoData("the question names one of ERCOT's hubs beside the CO2 rate of another grid; this answer gives an ERCOT hub's price beside "
                     "ERCOT's own rate only")
    for r in rows:
        if r["measure"] in ("average", "marginal"):
            r["ranked"] = "yes" if int(r["hours"]) >= 0.99 * int(r["hours_in_month"]) else "no"
    for g in grids:
        ranked = [r for r in rows if r["grid"] == g and r["measure"] == "average" and r["ranked"] == "yes"]
        if len(ranked) < 2:
            raise NoData(f"the question asks for the months, and {len(ranked)} of {g}'s months {meta['words']} hold 99 percent of their hours; "
                         "a month under that is not ranked against a whole one, and fewer than two are left to rank")
    meta.update({"by_month": True, "low_first": low, "hub": hub})
    if hub:
        mine = [r for r in rows if r["grid"] == "ERCOT" and r["measure"] == "average" and r["ranked"] == "yes"]
        means = {r["month"]: float(r["sum"]) / int(r["hours"]) for r in sorted(mine, key=lambda r: r["month"])}
        month = (min(means, key=means.get) if low else min(means, key=lambda m: -means[m]))      # a tie goes to the earlier month
        a = pd.Timestamp(month + "-01", tz="UTC")
        b = a + pd.DateOffset(months=1)
        z = "%Y-%m-%dT%H:%M:%SZ"
        d = flat._hub_rows("ERCOT", "ercot_dam", hub, in_dir, a.strftime(z), b.strftime(z), cols=("ts_utc", "value", "retrieved_at"))
        in_month = pd.Period(month, "M").days_in_month * 24
        if len(d) < 0.99 * in_month:
            raise NoData(f"ERCOT's {HUB_SAID_175[hub]} holds a day-ahead price in {len(d):,} of the {in_month:,} hours of "
                         f"{pd.Period(month, 'M').strftime('%B %Y')}, under 99 percent; its month's price is not given")
        rows.append({"grid": "ERCOT", "measure": "hub_price", "month": month, "hours": len(d), "hours_in_month": in_month,
                     "sum": round(float(d["value"].astype(float).sum()), 4), "unit": "USD per MWh summed over the hours (day-ahead)",
                     "table": ", ".join(sorted(d["table"].unique())) if "table" in d.columns else "ercot_all_hub_prices_history",
                     "tables": f"ercot_all_hub_prices_history ercot_dam {hub}", "read": d["retrieved_at"].max(), "ranked": ""})
        meta["tables"] = list(meta["tables"]) + [table_line("ercot_all_hub_prices_history", in_dir)]
    return rows, meta


def numbers(rows):      # noqa: F811
    n = _numbers_175([r for r in rows if r["measure"] != "hub_price"])
    if not any(r.get("ranked") == "yes" for r in rows):
        return n
    for g in sorted({r["grid"] for r in rows if r["measure"] == "average"}):
        k = g.lower()
        mm = {r["month"]: round(float(r["sum"]) / int(r["hours"]), 4)
              for r in sorted(rows, key=lambda r: r["month"]) if r["grid"] == g and r["measure"] == "average" and r.get("ranked") == "yes"}
        top, lo = min(mm, key=lambda m: -mm[m]), min(mm, key=mm.get)      # a tie goes to the earlier month
        n.update({f"{k}_months_ranked": len(mm), f"{k}_top_month": top, f"{k}_top_month_kg_mwh": mm[top], f"{k}_low_month": lo,
                  f"{k}_low_month_kg_mwh": mm[lo]})
    hp = [r for r in rows if r["measure"] == "hub_price"]
    if hp:
        n.update({"hub_month": hp[0]["month"], "hub_hours": int(hp[0]["hours"]), "hub_usd_mwh": round(float(hp[0]["sum"]) / int(hp[0]["hours"]), 4)})
    return n


def card(rows, meta, n):      # noqa: F811
    out = _card_175([r for r in rows if r["measure"] != "hub_price"], meta, n)
    if not meta.get("by_month"):
        return out
    low = meta.get("low_first")
    said = []
    for g in sorted({r["grid"] for r in rows if r["measure"] == "average"}):
        k = g.lower()
        first, second = (("low", "lowest"), ("top", "highest")) if low else (("top", "highest"), ("low", "lowest"))
        m1, m2 = n[f"{k}_{first[0]}_month"], n[f"{k}_{second[0]}_month"]
        if n[f"{k}_top_month_kg_mwh"] == n[f"{k}_low_month_kg_mwh"]:      # every month ranked level: no highest or lowest is named
            said.append(f"on {g}'s grid every one of the {fmt(n[f'{k}_months_ranked'], 0)} months ranked averaged the same CO2 rate, "
                        f"{fmt(n[f'{k}_top_month_kg_mwh'], 1)} kg per MWh ({fmt(n[f'{k}_top_month_kg_mwh'] / 1000, 3)} t)")
            continue
        said.append(f"on {g}'s grid the month with the {first[1]} average CO2 rate was {pd.Period(m1, 'M').strftime('%B %Y')}, "
                    f"{fmt(n[f'{k}_{first[0]}_month_kg_mwh'], 1)} kg per MWh ({fmt(n[f'{k}_{first[0]}_month_kg_mwh'] / 1000, 3)} t), and the "
                    f"{second[1]} {pd.Period(m2, 'M').strftime('%B %Y')}, {fmt(n[f'{k}_{second[0]}_month_kg_mwh'], 1)} kg "
                    f"({fmt(n[f'{k}_months_ranked'], 0)} months ranked; {fmt(n[f'{k}_kg_mwh'], 1)} kg over all the hours)")
    words = meta["words"]
    sub = (words[0].upper() + words[1:] + ", " + "; ".join(said))
    if n.get("hub_month"):
        sub += (f". In {pd.Period(n['hub_month'], 'M').strftime('%B %Y')} the day-ahead price at ERCOT's {HUB_SAID_175[meta['hub']]} averaged "
                f"USD {fmt(n['hub_usd_mwh'], 2)} per MWh over {fmt(n['hub_hours'], 0)} hours")
    out["subtitle"] = sub
    out["why"] = (out["why"] + (" " if not out["why"].endswith(" ") else "")
                  + "By month: each month's rate is the plain mean of its hours, on the UTC clock as the year is cut; a month is ranked when it "
                  "holds 99 percent of its hours, and of two months level the earlier is named."
                  + (f" The hub's price is the plain mean of ERCOT's day-ahead hourly settlement point prices at {HUB_SAID_175[meta['hub']]} "
                     f"({meta['hub']}) over the same month's hours, on the same clock." if n.get("hub_month") else ""))
    return out


PY = PY + '''r = pd.read_csv(path, skiprows=skip)      # session 23175: the months ranked, and a hub's price in the month asked
if "ranked" in r.columns and (r["ranked"] == "yes").any():
    x = r[(r["measure"] == "average") & (r["ranked"] == "yes")].sort_values("month")
    for g, y in x.groupby("grid"):
        k = g.lower()
        mm = {m: round(float(s) / int(h), 4) for m, s, h in zip(y["month"], y["sum"], y["hours"])}
        top, lo = min(mm, key=lambda m: -mm[m]), min(mm, key=mm.get)      # a tie goes to the earlier month
        print("%s_months_ranked=%d" % (k, len(mm)))
        print("%s_top_month=%s" % (k, top))
        print("%s_top_month_kg_mwh=%.4f" % (k, mm[top]))
        print("%s_low_month=%s" % (k, lo))
        print("%s_low_month_kg_mwh=%.4f" % (k, mm[lo]))
    hp = r[r["measure"] == "hub_price"]
    if len(hp):
        print("hub_month=%s" % hp["month"].iloc[0])
        print("hub_hours=%d" % int(hp["hours"].iloc[0]))
        print("hub_usd_mwh=%.4f" % (float(hp["sum"].iloc[0]) / int(hp["hours"].iloc[0])))
'''
COVERS = set(COVERS) | {"price"}      # session 23175: compute refuses by name any price but an ERCOT hub's in the month asked by month
# session 23175: "Houston" names ERCOT's Houston hub when the hub's price is asked beside the month of the rate; a Houston without its hub is
# refused by name in compute (the rate is a grid's, not a city's)
PLACES = set(PLACES) | {"houston"}
_compute_175b = compute


def compute(in_dir=None, question=None):      # noqa: F811
    q = (question or "").lower()
    if re.search(r"\bhouston\b", q) and not re.search(r"\bhouston hub\b", q):
        raise NoData("the question names Houston; this answer gives a grid's CO2 rate (EIA-930 reports ERCOT's as one balancing authority), not a "
                     "city's, and reads Houston only as ERCOT's Houston hub, whose day-ahead price it gives beside the month of the rate asked by month")
    return _compute_175b(in_dir, question)


# chain 910 (session 23184, the sixteenth thirty's rf04, a data center developer's "Over 2025, what was ERCOT's grid CO2 rate on average from
# 10 a.m. to 4 p.m. Central, against from 7 p.m. to 11 p.m.?", refused as a part of the day). A daily window between two whole clock hours
# (read as the flat-load answer reads one: "from 10 a.m. to 4 p.m." is the hours beginning 10 a.m. to 3 p.m.), or two set against each other,
# is read from the 24 hours of the day this answer gives: each window's rate is the mean over every hour of the period that falls in it, on
# the grid's local standard time all year (the clock the hours of the day are read on; the card says so), and the first window less the
# second is given. One window alone is set against the mean of every hour
_WINDOW_SPAN_184 = re.compile(r"(?:\b(?:from|between)\s+)?" + flat._CLOCK.pattern + r"\s*(?:to|until|till|through|-|and)\s*" + flat._CLOCK.pattern
                              + r"(?:\s+(?:central|pacific|eastern|mountain|local)(?:\s+(?:standard|prevailing|daylight))?(?:\s+time)?)?")
_AGAINST_184 = re.compile(r"\b(?:against|versus|vs|than|compared (?:with|to))\b")
_compute_184 = compute
_numbers_184 = numbers
_card_184 = card


def _windows_184(question):
    q = (question or "").lower()
    spans = list(_WINDOW_SPAN_184.finditer(q))
    if not spans or len(spans) > 2 or len(list(flat._CLOCK.finditer(q))) != 2 * len(spans):
        return None
    if len(spans) == 2 and not _AGAINST_184.search(q[spans[0].end():spans[1].start()]):
        return None
    out = []
    for s in spans:
        w = flat._window("from " + re.sub(r"^(?:from|between)\s+", "", s.group(0)).replace(" and ", " to "))
        if w is None:
            return None
        out.append(w)
    return out, [s.span() for s in spans]


def compute(in_dir=None, question=None):      # noqa: F811
    got = _windows_184(question)
    if got is None:
        return _compute_184(in_dir, question)
    wins, spans = got
    q = question
    for a, b in sorted(spans, reverse=True):
        q = q[:a] + " " + q[b:]
    q = _AGAINST_184.sub(" ", q) + " by hour of the day"
    rows, meta = _compute_184(in_dir, q)
    if not meta.get("by_hour"):
        raise NoData("the question names windows of the day; this answer reads them from the 24 hours of the day, which it could not read here")
    for r in rows:
        if r["measure"] == HOUR_MEASURE:
            for i, w in enumerate(wins, 1):
                r[f"window{i}"] = int(int(r["hour_of_day"]) in w["hours"])
    meta.update({"windows": [w["words"] for w in wins],
                 "asks": "How many kilograms of CO2 did a MWh carry on average " + " against ".join(w["words"] for w in wins)
                         + f", {meta['words']}, on {', '.join(sorted({r['grid'] for r in rows if r['measure'] == HOUR_MEASURE}))}, on the grid's local "
                         "standard time all year?"})
    return rows, meta


def numbers(rows):      # noqa: F811
    n = _numbers_184(rows)
    hod = [r for r in rows if r["measure"] == HOUR_MEASURE and "window1" in r]
    for g in sorted({r["grid"] for r in hod}):
        k = g.lower()
        for w in ("window1", "window2"):
            part = [r for r in hod if r["grid"] == g and r.get(w) == 1 and int(float(r["hours"]))]
            if part:
                n[f"{k}_{w}_hours"] = sum(int(float(r["hours"])) for r in part)
                n[f"{k}_{w}_kg_mwh"] = round(sum(float(r["sum"]) for r in part) / n[f"{k}_{w}_hours"], 4)
        if f"{k}_window2_kg_mwh" in n:
            n[f"{k}_window1_less_window2_kg"] = round(n[f"{k}_window1_kg_mwh"] - n[f"{k}_window2_kg_mwh"], 4)
    return n


def card(rows, meta, n):      # noqa: F811
    out = _card_184(rows, meta, n)
    if not meta.get("windows"):
        return out
    said = []
    for g in sorted({r["grid"] for r in rows if r["measure"] == HOUR_MEASURE}):
        k = g.lower()
        if f"{k}_window1_kg_mwh" not in n:
            raise NoData(f"{g} holds no hourly CO2 rate in the window of the day named")
        a = f"{fmt(n[k + '_window1_kg_mwh'], 1)} kg of CO2 {meta['windows'][0]}"
        if f"{k}_window2_kg_mwh" in n:
            d = n[f"{k}_window1_less_window2_kg"]
            b = (f" and {fmt(n[k + '_window2_kg_mwh'], 1)} kg {meta['windows'][1]}, "
                 + (f"{fmt(abs(d), 1)} kg {'less' if d < 0 else 'more'} in the first" if round(d, 1) else "level to a tenth of a kg"))
        else:
            b = f", against {fmt(n[k + '_kg_mwh'], 1)} kg over every hour of the day"
        said.append(f"on {g}'s grid a MWh carried on average {a}{b}")
    out["subtitle"] = (f"{meta['words'][0].upper() + meta['words'][1:]}, " + "; ".join(said)
                       + f" ({flat._list(sorted({ZONE[r['grid']] for r in rows if r['measure'] == HOUR_MEASURE}))} all year)")
    out["why"] = ("Each window's rate is the mean over every hour of the period that falls in it (a window from 10 a.m. to 4 p.m. holds the hours "
                  "beginning 10 a.m. to 3 p.m.), read from the same hourly rates as the 24 hours of the day, on the grid's local standard time all "
                  "year, so in summer a window is an hour later on the clocks people keep. " + out["why"])
    return out


PY = PY.replace('''if len(hod):
    print("grids=%d" % hod["grid"].nunique())''', '''if len(hod) and "window1" in hod.columns:      # session 23184: the windows of the day named, each the mean over its hours
    for g, x in hod.groupby("grid"):
        k = g.lower()
        got = {}
        for w in ("window1", "window2"):
            if w in x.columns:
                y = x[(x[w] == 1) & (x["hours"].astype(float) > 0)]
                if len(y):
                    got[w] = round(y["sum"].astype(float).sum() / y["hours"].astype(float).sum(), 4)
                    print("%s_%s_kg_mwh=%.4f" % (k, w, got[w]))
        if len(got) == 2:
            print("%s_window1_less_window2_kg=%.4f" % (k, got["window1"] - got["window2"]))
if len(hod):
    print("grids=%d" % hod["grid"].nunique())''', 1)
