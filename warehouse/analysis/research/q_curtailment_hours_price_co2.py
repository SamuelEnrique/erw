"""Research answer: the hours in which CAISO curtailed wind or solar, with the day-ahead price and the CO2 rate of those hours beside the other hours.

Chain 910 (session 23029), for the people who decide where and when to run a flexible load. Three series are set side by
side, hour by hour, and each is read by the answer that already reads it, so that there is one definition of each. The
curtailment hours are those of the curtailment-hours answer (q_caiso_curtailment_hours.compute, asked here for the same
period: caiso_curtailment_intervals summed into clock hours of Pacific standard time, UTC-8 all year, an hour counted
when its curtailed energy is above zero or above a threshold the question names; every Pacific day of the period held).
The price is CAISO's day-ahead hourly price as the flat-load answer reads it (q_flat_load_dollars_tons._prices: the plain
mean of SP15 and NP15, iso_hub_prices_history first and iso_dam_hub_prices only where the history lacks the hour; one of
the two hubs alone when the question names it for the price). The
CO2 rate is the grid's average rate in the hour as that answer reads it (carbon_intensity_hourly, eia930:CISO,
intensity_demand: EIA-930's CO2 of the electricity consumed over demand, kg per MWh). The period is a calendar year
named, or the twelve whole months to the latest whole month all three series hold, on Pacific standard time (the
flat-load answer's year is on the UTC clock). Only hours that hold all three are compared, and their count is on the
card: the price must be held in 99 percent of the period's hours; the rate in 99 percent, or, because EIA-930's rate for
California is held for 98.3 percent of 2025's hours, in at least the 95 percent the flat-load answer asks of the same
series, said on the card. No hour is filled. The file holds one row for each hour of the day. A load of a stated MW is
priced and given its tons in the curtailment hours beside the same MW in every hour compared. Tons are at the grid's
average rate; EPA AVERT's marginal rate is added beside it only when the question asks (research_marginal, the one reader
of that table), with its caveats. A load that runs in curtailment hours is not shown to use the energy that was
curtailed: CAISO publishes one figure for its whole system and nothing says where on the grid a curtailment was. Day-ahead
energy only: no real-time price, no transmission, capacity, delivery or ancillary charge. ERCOT has no curtailment table
in the warehouse and SPP's is daily: both are refused by name.

Chain 910 (session 23038, the fourth thirty's fd06): the hours with a day-ahead price below zero. When the question asks
how many hours had a price below zero (negative, below zero, under zero, less than zero) together with curtailment, the same
hours compared are counted by their price: the hours with a day-ahead price below zero (at the hub named, else at the plain mean
of SP15 and NP15), how many of them were curtailment hours, that share, and the other way round, the share of the
curtailment hours that had a price below zero. A price of exactly zero is not below zero, and the hours at exactly zero
are counted beside. The hours that hold a price and no CO2 rate are not compared, as in every figure of this answer; their
count below zero is given apart, so that the count over every hour with a price can be read. The file's 24 rows gain these
counts by hour of the day, and only then. A level other than zero, "at or below zero", why prices were below zero, how far
below, a load or a CO2 rate in those hours, and their hours of the day are refused by name; so is a count of hours asked
with no price below zero, whose count of curtailment hours is the curtailment-hours answer's.

Chain 910 (session 23053): the real-time price. Until now a question that asked for a real-time price was refused by name. When the
question says real-time (real time, realtime, RTM, RT) the same comparison is made with CAISO's real-time price in place of the
day-ahead price: the same curtailment hours, the same hubs rule (one hub named gives that hub alone, else the plain mean of SP15 and
NP15), the same period rule and the same floor (PRICE_FLOOR). What the warehouse holds for CAISO's real-time market is
iso_hub_prices_history, market caiso_rtm, variable lmp_rtm_15m_mean: the warehouse's own 15-minute means of CAISO's 5-minute real-time
dispatch prices (OASIS PRC_INTVL_LMP; each the mean of exactly three 5-minute prices). It is not CAISO's fifteen-minute market price, and
the card says so. An hour's real-time price is the plain mean of its four 15-minute values; an hour that does not hold all four at a hub
it needs is not counted, its count is on the card, and nothing is filled. Only the history table is read for it (the day-ahead reading
also reads iso_dam_hub_prices where the history lacks an hour). A load's dollars at the real-time price fall out of the same sums and are
given, as the hub's energy price and not as a bill. The file gains two columns, and only then: price_market and
hours_price_incomplete. Refused by name: a five-minute price (5 minute, five minute, RTD) and a 15-minute or fifteen-minute market price
(the 15-minute values are means, not that market's price); a "spot" price, which names neither market; a question that asks for both the
day-ahead and the real-time price (one market is read at a time, each over the hours that hold its own price); and a count of hours with a
real-time price below zero (hours are counted by their price only at the day-ahead price).
"""

import datetime as dt
import os
import re

import pandas as pd

import ci_caution as cc
import q_caiso_curtailment_hours as hours_answer
import q_flat_load_dollars_tons as flat_load
import research_marginal
from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "curtailment_hours_price_co2"
TITLE = "THE HOURS CAISO CURTAILED WIND OR SOLAR: THEIR DAY-AHEAD PRICE AND CO2 RATE"
TITLE_RT = "THE HOURS CAISO CURTAILED WIND OR SOLAR: THEIR REAL-TIME PRICE AND CO2 RATE"      # session 23053: the card's title when the price is real-time
ASKS = ("In the clock hours in which CAISO curtailed wind or solar, over a year named or the last twelve whole months: what was the day-ahead price "
        "(or the real-time price, when the question says real-time) and "
        "the grid's average CO2 rate against the other hours, what would a load of a stated MW have paid and carried in those hours against the same "
        "load in every hour, and at which hours of the day does the curtailment fall? Or: in how many of those hours compared was the day-ahead "
        "price below zero, and in how many of the hours below zero was CAISO curtailing?")
EXAMPLE = "In the hours CAISO curtailed solar or wind in 2025, what was the day-ahead price and the grid's CO2 rate, against the other hours?"
# what the question must hold beside curtailment: a word of time (the hours, or "when"), and a price, a cost or CO2 word, or the hours of the day
MEASURE_WORDS = ("price", "co2", "carbon", "emission", " cost", "paid", " pay", "dollar", " tons", "tonnes", " bill", "spend", " usd ",
                 "hour of the day", "hours of the day", "hour of day", "hours of day", "time of day", "times of day")
# Five groups, the first written twice. engine.pick gives a question to the answer with the most groups, and the first of two that tie. "In the
# hours when CAISO curtailed solar, what was the price?" holds every word of the curtailment-hours answer's four groups, which refuses it for its
# price; this answer, later in the engine's list, takes such a question only with a group more. The count questions stay with that answer (AVOID;
# session 23038 narrowed two of its words, see below).
# chain 910 (session 23035, the fourth thirty's fa08): "how much wind did the Southwest Power Pool curtail between midnight and 6 a.m." names
# hours by the clock and no word of the groups below: it was taken by no answer. A clock word now counts as a word of time and of the hours
# of the day, so the question comes here and is refused by name (SPP's table is daily; for CAISO one named hour or run of hours is not given)
CLOCK_WORDS = ("midnight", " noon ", "midday", " a m ", " p m ", " am ", " pm ", "overnight", "at night", "in the morning", "in the evening",
               "in the afternoon")
MEASURE_WORDS = MEASURE_WORDS + CLOCK_WORDS
# session 23068 (ja07): the words of a grid's CO2 rate said as clean or dirty, as engine.words pads them; "clean energy" is not one
MEASURE_WORDS = MEASURE_WORDS + (" how clean ", " how dirty ", " cleaner than ", " dirtier than ", " cleanest ", " dirtiest ")
# chain 910 (session 23077, the ninth thirty's kc05): "how much cheaper was CAISO's day-ahead power in the hours it curtailed solar than in
# the other hours" names no price, cost or CO2 word and met no answer; cheaper and dearer are words of the price
PRICE_GAP_WORDS = (" cheaper ", " dearer ", " more expensive ", " less expensive ", " costlier ")
MEASURE_WORDS = MEASURE_WORDS + PRICE_GAP_WORDS
MATCH = [("curtail",), ("caiso", "california", "spp", "southwest power pool", "ercot", "texas"),      # SPP, ERCOT and Texas are taken and refused by name
         ("hour", " when ", " while ", "during", "whenever", " times ") + CLOCK_WORDS, MEASURE_WORDS, ("curtail",)]
# a count of hours is the curtailment-hours answer's question (with a price beside it, that answer refuses it by name, as before this one existed);
# a battery is the battery answers'; a delivered or retail price is nobody's here
# chain 910 (session 23038, the fourth thirty's fd06): until now AVOID held "how many hours" and "in how many", which kept every count away.
# "How many hours of 2025 had a negative day-ahead price at CAISO's SP15, and in how many of them was CAISO curtailing solar?" holds both and is
# this answer's figure, and engine.pick drops an answer for any one AVOID word whatever else the question holds: a word cannot be avoided
# "unless the price is below zero". So the two are narrowed to the forms in which the curtailment is what is counted, the curtailment-hours
# answer's own wording ("in how many hours", "how many hours did", "how many hours was", "how many hours were"); every other count word stays.
# A count that now reaches this answer is read in read_question: with a day-ahead price below zero it is answered, any other is refused by name.
# A plain count of curtailment hours holds no word of MEASURE_WORDS and never matched this answer
COUNT_WORDS = ("how many hours", "how many clock hours", "how many of the hours", "in how many", "number of hours", "number of clock hours",
               "count of hours", "count the hours", "count of clock hours", "count the clock hours", "share of hours", "share of the hours",
               "percent of hours", "percent of the hours", "fraction of hours", "fraction of the hours")      # what read_question takes for a count
AVOID = ("in how many hours", "how many hours did", "how many hours was", "how many hours were", "how many clock hours", "how many of the hours",
         "number of hours", "number of clock hours", "count of hours",
         "count the hours", "count of clock hours", "count the clock hours", "share of hours", "share of the hours", "percent of hours",
         "percent of the hours", "fraction of hours", "fraction of the hours", "forecast", "batter", "storage", "retail", "tariff", "delivered")
# chain 910 (session 23038): a part of the day is not applied by this answer; said here so that the pick does not rest on the engine's list of conditions
AVOID = AVOID + ("solar hours", "sunlight hours", "daylight hours", "daytime hours", "evening hours", "morning hours", "afternoon hours",
                 "nighttime hours", "midday hours")
# chain 910 (session 23109, the twelfth thirty's nd02): what the curtailed energy was worth is the curtailment value answer's (q_curtailment_value)
AVOID = AVOID + (" worth ", " value of ", " valued ", "dollar value")
PLACES = {"caiso", "california", "spp", "southwest power pool", "ercot", "texas", "los angeles", "san diego", "san francisco"}      # all but CAISO refused by name
COVERS = {"price", "cost", "pay", "load", "emission", "carbon intensit", "bill", "spend"}
TAKES_QUESTION = True
ANY_YEAR = True
CONDITIONS_READ = hours_answer.CONDITIONS_READ      # a threshold in MWh or MW, read as the curtailment-hours answer reads it
# the marginal table is read only when the question asks for a marginal rate, through its one reader (research_marginal)
TABLES = ["caiso_curtailment_intervals", "iso_hub_prices_history", "iso_dam_hub_prices", "carbon_intensity_hourly", research_marginal.TABLE]
READS = {"iso_hub_prices_history": ["CAISO"], "iso_dam_hub_prices": ["CAISO"]}
GRID = "CAISO"
HUB_NAMED = {" sp15 ": ("TH_SP15_GEN-APND", "SP15"), " np15 ": ("TH_NP15_GEN-APND", "NP15")}      # one hub named for the price: that hub's price alone
PRICE_FLOOR = 0.99      # the share of the period's hours that must hold a price at both hubs
# chain 910 (session 23053): the real-time price. The history table's rows for CAISO's real-time market are the warehouse's 15-minute means
# of CAISO's 5-minute dispatch prices (connectors/iso_prices.py: PRC_INTVL_LMP, three 5-minute prices to a quarter hour), not CAISO's
# fifteen-minute market price. An hour is the plain mean of its four quarter hours and is counted only when it holds all four
RT_MARKET, RT_VARIABLE = "caiso_rtm", "lmp_rtm_15m_mean"
QUARTERS = ("00:00Z", "15:00Z", "30:00Z", "45:00Z")      # the four 15-minute values of a clock hour, by the end of their ts_utc
RT_WORDS = re.compile(r" (real time|realtime|rtm|rt) ")
DA_WORDS = re.compile(r" (day ahead|dayahead|dam) ")
FIVE_MINUTE = re.compile(r" (5 minute|five minute|5 min|five min|rtd) ")
FIFTEEN_MINUTE = re.compile(r" (15 minute|fifteen minute|15 min|fifteen min|fmm) ")
RT_HELD = ("the warehouse holds CAISO's real-time price as 15-minute means of its 5-minute dispatch prices (iso_hub_prices_history, market "
           "caiso_rtm, variable lmp_rtm_15m_mean)")
RT_COLUMN = "caiso_rtm lmp_rtm_15m_mean: the plain mean of the hour's four 15-minute values"      # the file's price_market column
RATE_FLOOR = flat_load.FLOOR      # 0.95: the flat-load answer's floor for the same rate series, used when the rate is under 99 percent
CSV_NAME = "erw_2026_research_curtailment_hours_price_co2.csv"
MONTHS = hours_answer.MONTHS
THRESHOLD = re.compile(rf"\b(?:more than|above|over|greater than|larger than|bigger than|exceed(?:ed|ing|s)?|in excess of|at least|no less than)\s+"
                       rf"{hours_answer.NUM}\s*{hours_answer.UNIT}\b|\b{hours_answer.NUM}\s*{hours_answer.UNIT}\s+or (?:more|larger|greater|above)\b")
BELOW = re.compile(rf"\b(?:less than|below|under|smaller than|at most|no more than|fewer than)\s+{hours_answer.NUM}\s*{hours_answer.UNIT}\b")
SIZE = re.compile(r"(\d+(?:\.\d+)?)\s*(?:-\s*)?(mwh|mw|megawatt[ -]hours?|megawatts?|gwh|gw|gigawatt[ -]hours?|gigawatts?)\b")
LOAD_WORDS = (" load", "data center", "datacenter", "data centre", "electrolyz", "electrolys", " facility", " plant ", " factory", " consumer",
              " customer", " buyer", " user", " miner", " mining", " campus")
# a place inside California: CAISO's record is one figure for its whole system ("the hours where CAISO curtailed" names no place)
INSIDE = (" county", " counties", " zone ", " zones ", " zonal ", " node ", " nodes ", " nodal ", " pnode", " zp26 ", " substation",
          " northern california ", " southern california ", " central california ", " central valley ", " bay area ", " los angeles ", " san diego ",
          " san francisco ", " sacramento ", " kern ", " imperial ", " riverside ", " fresno ", " where in ", " where on ", " which part", " which area",
          " which region", " which place", " by place", " by location", " by area", " by region", " local area")
HELD_WORDS = ("curtailment is held for CAISO by hour (caiso_curtailment_intervals) and for the Southwest Power Pool by day, by balancing authority area "
              "(spp_curtailment_daily)")
BY_HOUR = ("hour of the day", "hours of the day", "hour of day", "hours of day", "time of day", "times of day", "which hour", "what hour")
CLOCK_HOUR = re.compile(r"\b\d{1,2}\s*(?:a\.?\s?m\.?|p\.?\s?m\.?)(?![a-z])|\bnoon\b|\bmidnight\b|\bmidday\b|\bhour (?:starting|beginning|ending)\b|\b\d{1,2}:\d\d\b|"
                        r"o'?clock")
USD_WORDS = ("paid", " pay", "cost", "dollar", " bill", "spend", "price", " usd ") + PRICE_GAP_WORDS      # session 23077: cheaper, dearer
# session 23068 (the eighth thirty's ja07): "how clean was the grid in those hours" asks for the CO2 rate
CO2_WORDS = (" tons", "tonnes", "co2", "carbon", "emission", " how clean ", " how dirty ", " cleaner than ", " dirtier than ", " cleanest ",
             " dirtiest ")
# session 23038: a price below zero, as the question may word it; zero written as a figure in dollars ("below $0") is read the same
BELOW_ZERO = re.compile(r" negative | below zero | under zero | less than zero ")
ZERO_DOLLARS = re.compile(r"\b(?:below|under|less than|lower than)\s+(?:(?:usd|us\$|\$)\s*0(?:\.0+)?(?![\d.])|0(?:\.0+)?\s*(?:usd\b|us\$|\$|dollars?\b)|"
                          r"0(?:\.0+)?(?![\d.])(?!\s*(?:mwh|mw|gwh|gw|megawatt|gigawatt|percent|%|hours?|cents?)))")
# a price level named in dollars: only zero is read, so that any other level is refused by name and not counted as if it were zero
PRICE_LEVEL = re.compile(r"\b(?:below|under|less than|lower than|cheaper than|at most|no more than|above|over|more than|higher than|greater than|at least|"
                         r"exceed(?:ed|ing|s)?|in excess of)\s+(?:minus\s+|negative\s+)?(?:(?:usd|us\$|\$)\s*-?\d+(?:\.\d+)?|"
                         r"-?\d+(?:\.\d+)?\s*(?:usd\b|us\$|\$|dollars?\b|cents?\b))")
AT_OR_BELOW = re.compile(r" at or below zero | at or under zero | zero or below | zero or less | zero or lower | zero or under | zero or negative | "
                         r"negative or zero | not positive | non positive | nonpositive | at most zero | no more than zero | no higher than zero | "
                         r"not above zero ")
WHY_WORDS = re.compile(r" why | what caused | what causes | what drove | what drives | cause of | causes of | reason for | reasons for | explain")
HOW_FAR = re.compile(r" how negative | how low | how far below | how far under | how deep | most negative | average negative | mean negative | "
                     r"median negative | negative (?:day ahead )?prices? (?:averaged?|mean) ")
COUNT_ASKED = re.compile(r" how many | number of | count of | count the | share of | percent of | percentage of | fraction of | what share | what percent ")
HOURS_EXAMPLE = "In how many hours of 2025 was CAISO curtailing solar, and how many MWh did it curtail in those hours?"
BELOW_EXAMPLE = "How many hours of 2025 had a negative day-ahead price at CAISO's SP15, and in how many of them was CAISO curtailing solar?"
MARGINAL_HERE = ("In an hour with curtailed wind or solar the true marginal rate is near zero wherever a load can reach the curtailed energy, and AVERT's "
                 "fossil-only rate does not see it, so the marginal tons of the curtailment hours are an upper reading.")


def _words(question):
    return " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", (question or "").lower())).strip() + " "


def read_question(question):
    """What the question asks, or NoData naming what this answer does not give. Returns a dict: fuels (["solar"], ["wind"] or both), threshold
    (the question's own words for it, or ""), period (("year", Y) or ("last12", None)), mw (a load's MW, or None), asked (["price"], ["co2"] or
    both), by_hour (the hours of the day are asked), marginal (a marginal rate is asked)."""
    t = re.sub(r"(?<=\d),(?=\d)", "", (question or "").lower())
    w = _words(t)
    if " ercot " in w or " texas " in w:
        raise NoData("the question names ERCOT, and no curtailment table is held for it (ERCOT publishes no figure of the wind or solar it curtailed "
                     f"that the warehouse holds); {HELD_WORDS}; this answer reads CAISO's hours")
    if " spp " in w or " southwest power pool " in w:
        raise NoData("the question names the Southwest Power Pool, whose curtailment table (spp_curtailment_daily) is daily, by balancing authority "
                     "area: it holds no hour to set beside an hourly price or CO2 rate; this answer reads CAISO's hours, and the Southwest Power "
                     "Pool's curtailed MWh by year or month are the yearly curtailment answer's (\"How much wind and solar did the Southwest Power "
                     "Pool curtail in 2025, in MWh?\")")
    inside = next((k.strip() for k in INSIDE if k in w), None)
    hubs = [v for k, v in HUB_NAMED.items() if k in w]
    if inside or len(hubs) > 1:
        raise NoData(f"the question names a place inside California ({inside or 'SP15 and NP15, one against the other'}); CAISO's curtailment record "
                     "is one figure for its whole system (the table holds one entity, caiso:ISO) and does not say where on the grid a curtailment "
                     "was, so this answer gives CAISO as a whole and no county, zone or node. Its price is the plain mean of SP15 and NP15, or one "
                     "of the two hubs when the question names one for the price")
    # session 23053: the real-time price is read when the question says real-time (until then every such question was refused by name: "reads
    # no real-time price"). What is held is the warehouse's 15-minute mean of CAISO's 5-minute dispatch prices, so a five-minute price, the
    # fifteen-minute market's own price and a "spot" price, which names neither market, stay refused by name, each with what is held
    five = FIVE_MINUTE.search(w)
    if five:
        raise NoData(f"the question asks for five-minute prices ({five.group(1)}); {RT_HELD}, not the five-minute values themselves, and this "
                     "answer gives no five-minute figure. Asked for the real-time price, it gives the mean of those 15-minute values over each "
                     "clock hour, in the curtailment hours beside the other hours")
    fifteen = FIFTEEN_MINUTE.search(w)
    if fifteen:
        raise NoData(f"the question asks for a 15-minute price ({fifteen.group(1)}); CAISO's fifteen-minute market price is not held: {RT_HELD}, "
                     "which are not that market's prices. Asked for the real-time price, this answer gives the mean of those values over each "
                     "clock hour, in the curtailment hours beside the other hours")
    if " spot " in w:
        raise NoData("the question asks for spot prices, which names neither of CAISO's markets; this answer sets the curtailment hours beside "
                     "CAISO's day-ahead hourly price, or beside its real-time price when the question says real-time")
    rt = bool(RT_WORDS.search(w))
    if rt and DA_WORDS.search(w):
        raise NoData("the question asks for both the day-ahead and the real-time price; this answer reads one market's price at a time, each "
                     "over the hours that hold that price, and does not set the two side by side: asked once for each market, it gives each "
                     "price in the curtailment hours beside the other hours")
    # session 23038: a price below zero is counted (until then it was refused by name); what is asked beside it and not given is refused here
    below_zero = bool(BELOW_ZERO.search(w) or ZERO_DOLLARS.search(t))
    at_or = AT_OR_BELOW.search(w)
    if rt and (below_zero or at_or):      # session 23053: the count by price is not built for the real-time price
        raise NoData("the question asks for the hours with a real-time price below zero; this answer counts hours by their price only at the "
                     "day-ahead price (the hours with a day-ahead price below zero, and how many of them were curtailment hours), and gives the "
                     "mean real-time price of the curtailment hours beside the other hours")
    level = next((m.group(0) for m in PRICE_LEVEL.finditer(t) if not ZERO_DOLLARS.fullmatch(m.group(0))), None)
    gives = ("this answer counts the hours with a day-ahead price below zero, how many of them were curtailment hours, and the share of the "
             "curtailment hours that had a price below zero")
    if at_or:
        raise NoData(f"the question asks for prices at or below zero ({at_or.group(0).strip()}); {gives}, and gives the count of hours at exactly "
                     "zero beside them (a price of exactly zero is not below zero)")
    if below_zero or any(k in w for k in COUNT_WORDS):
        if level:
            raise NoData(f"the question names a price level other than zero ({level}); this answer counts hours by their price only below zero, "
                         "and gives the mean day-ahead price of the curtailment hours beside the other hours")
    if below_zero:
        if "price" not in w and " lmp" not in w:
            raise NoData("the question says negative or below zero and names no price; this answer counts the hours with a day-ahead price below "
                         "zero beside the curtailment hours")
        if WHY_WORDS.search(w):
            raise NoData(f"the question asks why prices were below zero; {gives}, in the same hours, and gives no cause: nothing in the tables says "
                         "that a curtailment set a price or a price a curtailment")
        if HOW_FAR.search(w):
            raise NoData(f"the question asks how far below zero prices were; {gives}, and not the level of the prices below zero")
    elif any(k in w for k in COUNT_WORDS):
        clock = CLOCK_HOUR.search(t)
        part = clock.group(0).strip() if clock else next((k.strip() for k in CLOCK_WORDS + BY_HOUR if k in w), None)
        if part:
            raise NoData(f"the question asks for a count of hours by the time of day ({part}); the curtailment-hours answer counts the hours of a "
                         "year, a month or a year so far and applies no part of the day, and this answer gives the 24 hours of the day in its file "
                         "and leads with those that hold the most curtailed MWh (\"At which hours of the day did CAISO curtail the most solar in "
                         "2025?\"); neither counts the hours of one part of the day")
        raise NoData("the question asks for a count of hours and names no price below zero; the count of the hours with curtailment is the "
                     f"curtailment-hours answer's (\"{HOURS_EXAMPLE}\"), and this answer counts hours by their price only below zero (\"{BELOW_EXAMPLE}\"); "
                     "asked without a count, it gives the mean day-ahead price and the mean CO2 rate of the curtailment hours beside the other hours")
    # session 23053: the market's name may stand between the word and the price ("the highest real-time price"), now that it is read
    stat = re.search(r" (median|percentile|quartile) | (lowest|highest|minimum|maximum|cheapest|dearest) (?:day ahead |real time |realtime |rtm |rt |"
                     r"hourly |energy |average |mean )*(?:price|rate|co2|carbon|cost) ", w)
    if stat:
        raise NoData(f"the question asks for a {stat.group(1) or stat.group(2)} figure; this answer gives means over the curtailment hours and over the "
                     "other hours")
    for keys, why in hours_answer.NOT_GIVEN[:1]:      # a reason for the curtailment: every reason is counted together, as in that answer
        if any(k in w for k in keys):
            raise NoData(why)
    # session 23038: "had a day-ahead price below zero" holds the words " a day " and was refused as hours a day; the price's own name is not that
    if any(k in w.replace(" a day ahead ", " a dayahead ") for k in hours_answer.NOT_GIVEN[1][0]):
        raise NoData("the question asks for a run of hours or for hours a day; this answer compares the clock hours with curtailment and the other "
                     "hours of a year or of the last twelve whole months, and gives the 24 hours of the day")
    if any(k in w for k in (" worth ", " value of ", " of generation ", " of output ", " of production ", " lost revenue ")):
        raise NoData("the question asks what the curtailed energy was worth, or for a share of output; this answer gives the day-ahead price and the "
                     "CO2 rate of the hours with curtailment, not a value of the energy curtailed")
    clock = CLOCK_HOUR.search(t)
    if clock:
        raise NoData(f"the question names an hour of the day ({clock.group(0).strip()}); this answer gives the 24 hours of the day in its file and "
                     "leads with the hours that hold the most curtailed MWh, and does not answer for one named hour")
    if BELOW.search(t):
        raise NoData("the question asks for the hours below a threshold; this answer counts the hours with curtailment above zero, or above a "
                     "threshold in MWh or MW")
    m = THRESHOLD.search(t)
    threshold = m.group(0) if m else ""
    rest = t.replace(threshold, " ") if threshold else t
    sizes = [(float(v) * (1000 if u.startswith("g") else 1), u) for v, u in SIZE.findall(rest)]
    energy = [s for s in sizes if s[1].endswith("h") or "hour" in s[1]]
    power = sorted({s[0] for s in sizes if s not in energy})
    if energy:
        raise NoData("the question names an amount of energy this answer does not read (a threshold is read after \"more than\" or \"at least\"; a load "
                     "is read in MW)")
    if len(power) > 1:
        raise NoData("the question names more than one size in MW; this answer reads one load, and one threshold after \"more than\" or \"at least\"")
    mw = None
    if power:
        if not any(k in w for k in LOAD_WORDS):
            raise NoData(f"the question names {power[0]:,.0f} MW and no load: this answer reads a load's MW (\"a 50 MW load\"), or a threshold on the "
                         "curtailment after \"more than\" or \"at least\"")
        if power[0] <= 0:
            raise NoData("the question names a load of zero MW")
        mw = power[0]
    rest = SIZE.sub(" ", rest)
    q = _words(rest)
    span = flat_load.SPAN_NOT_READ.search(q)
    if span:
        raise NoData(f"the question names a span this answer does not read ({span.group(1)}); it reads a calendar year named, or the last twelve "
                     "whole months")
    mon = "|".join(MONTHS)
    if re.search(rf"\b(?:{mon})\b", re.sub(r"\bmay\b(?! (?:19|20)\d\d)", " ", q)):
        raise NoData("the question names a month; this answer reads a calendar year named, or the last twelve whole months")
    years = sorted({int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b", q)})
    months_back = re.search(r"\b(?:last|past|previous|trailing|latest) (\w+) months\b", q)
    if months_back and months_back.group(1) not in ("twelve", "12"):
        raise NoData(f"the question asks for the last {months_back.group(1)} months; this answer reads a calendar year named, or the last twelve whole "
                     "months")
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one calendar year, or the last twelve whole months")
    if years and months_back:
        raise NoData("the question names a year and the last twelve months; this answer reads one or the other")
    solar, wind = " solar " in w or "photovoltaic" in w, " wind " in w
    fuels = ["solar"] if solar and not wind else ["wind"] if wind and not solar else ["solar", "wind"]
    padded = " " + re.sub(r"[^a-z0-9$]+", " ", t) + " "
    asked = [k for k, keys in (("price", USD_WORDS), ("co2", CO2_WORDS)) if any(x in padded for x in keys) or (k == "price" and "$" in padded)]
    by_hour = any(k in w for k in BY_HOUR)
    if hubs and "price" not in asked:
        asked = ["price"] + asked      # a hub is named: its price is asked
    marginal = research_marginal.asked(question)
    if below_zero:      # session 23038: the hours below zero are counted, and nothing else is given of them
        gives = "this answer counts the hours with a day-ahead price below zero and how many of them were curtailment hours"
        if mw:
            raise NoData(f"the question names a load of {mw:,.0f} MW in the hours with a price below zero; {gives}, and gives no bill for those hours "
                         "(a load's day-ahead dollars and tons are given for the curtailment hours, asked without the price below zero)")
        if by_hour:
            raise NoData(f"the question asks at which hours of the day prices were below zero; {gives} over a year or the last twelve whole months, "
                         "and leads with no hour of the day")
        if "co2" in asked or marginal:
            raise NoData(f"the question asks for CO2 in the hours with a price below zero; {gives}, and gives no CO2 rate for those hours (the mean "
                         "CO2 rate is given for the curtailment hours beside the other hours, asked without the price below zero)")
        if not COUNT_ASKED.search(w):      # "how often was the price negative" stays refused, as before session 23038: the count is given when asked
            raise NoData("the question asks about prices below zero and does not ask how many hours; asked as a count of hours "
                         f"(\"{BELOW_EXAMPLE}\"), {gives}. Asked without the price below zero, this answer gives the mean day-ahead price and the "
                         "mean CO2 rate of the curtailment hours beside the other hours")
        asked = ["price"]
    # a question about the hours of the day that names neither a price nor CO2 is answered with the hours alone (the paragraph holds the rest)
    return {"fuels": fuels, "threshold": threshold, "period": ("year", years[0]) if years else ("last12", None), "mw": mw,
            "asked": asked or ([] if by_hour else ["price", "co2"]), "by_hour": by_hour, "marginal": marginal,
            "hub": hubs[0] if hubs else None, "below_zero": below_zero,
            "gap": any(x in padded for x in PRICE_GAP_WORDS),      # session 23077: "how much cheaper" asks the gap between the two prices

            "market": "rt" if rt else "da"}      # session 23053: the price read, CAISO's real-time price when the question says real-time


def _what(fuels):
    return "wind or solar" if len(fuels) == 2 else fuels[0]


def _hours_question(period_words, rq):
    """The question put to the curtailment-hours answer: the same fuels and the same threshold, in that answer's own wording."""
    of = f"{rq['threshold']} of " if rq["threshold"] else ""
    return f"In how many hours{' ' + period_words if period_words else ''} was CAISO curtailing {of}{_what(rq['fuels'])}?"


def _month_name(y, m):
    return f"{MONTHS[m - 1].title()} {y}"


def _ask_hours(in_dir, period_words, rq, memo):
    """The curtailment-hours answer's (rows, meta) for a period in its own words; asked once (each asking reads the table)."""
    if period_words not in memo:
        memo[period_words] = hours_answer.compute(in_dir, _hours_question(period_words, rq))
    return memo[period_words]


def _curtailment(in_dir, rq, start, end, memo):
    """(the curtailment-hours answer's rows for the Pacific standard time span [start, end), its meta): that answer asked once for each calendar
    year the span touches (a whole year, or a year so far, and where neither is held whole the months themselves), its rows kept for the span.
    It refuses a period whose Pacific days are not all held, and so does this."""
    rows, meta = [], None
    for y in range(start.year, (end - dt.timedelta(hours=1)).year + 1):
        a, b = max(start, dt.datetime(y, 1, 1)), min(end, dt.datetime(y + 1, 1, 1))
        whole_year = (a, b) == (dt.datetime(y, 1, 1), dt.datetime(y + 1, 1, 1))
        got = None
        for words in ([f"of {y}"] if whole_year else [f"of {y}", f"of {y} so far"]):
            try:
                r, m = _ask_hours(in_dir, words, rq, memo)
            except NoData as exc:
                if whole_year and "is not held for every day" in str(exc):      # a year named, or a whole year of the twelve months
                    raise NoData(str(exc).split("; of ")[0] + "; this answer reads a calendar year held whole, or, with no year named, the last "
                                 "twelve whole months") from None
                if whole_year:
                    raise
                continue
            if dt.datetime.strptime(m["start"], "%Y-%m-%d") <= a and dt.datetime.strptime(m["end"], "%Y-%m-%d") >= b:
                got = (r, m)
                break
        if got is None:      # neither the year nor the year so far covers the part asked: its months, one by one
            r, m = [], None
            mo = a
            while mo < b:
                try:
                    r1, m = _ask_hours(in_dir, f"of {_month_name(mo.year, mo.month)}", rq, memo)
                except NoData as exc:
                    if "lists no interval" not in str(exc):
                        raise
                    r1 = []
                r += r1
                mo = hours_answer.month_span(mo.year, mo.month)[1]
            got = (r, m)
        lo, hi = a.strftime("%Y-%m-%d %H:00"), b.strftime("%Y-%m-%d %H:00")
        rows += [x for x in got[0] if lo <= x["hour_pst"] < hi]
        meta = got[1] or meta
    return rows, meta


def _hubs(rq):
    """The hubs the price is read at: CAISO's two main hubs as the flat-load answer lists them, or the one the question names."""
    return [h for h in flat_load.HUBS[GRID] if rq["hub"] is None or h[1] == rq["hub"][0]]


def _prices(in_dir, a, b, rq):
    """({hour: the day-ahead price}, the newest read of the rows by table, hub-hours by table). With no hub named, the flat-load answer's own
    figure (the plain mean of SP15 and NP15, an hour kept when both hold it); with one named, that hub's rows through the same reader."""
    if rq["hub"] is None:
        price, reads, counts = flat_load._prices(GRID, in_dir, a, b)
        return price.to_dict(), reads, counts
    (market, node), = _hubs(rq)
    d = flat_load._hub_rows(GRID, market, node, in_dir, a.strftime("%Y-%m-%dT%H:%M:%SZ"), b.strftime("%Y-%m-%dT%H:%M:%SZ"))
    reads = {t: g["retrieved_at"].max() for t, g in d.groupby("table")}
    counts = {t: len(g) for t, g in d.groupby("table")}
    return d.set_index("ts_utc")["value"].astype(float).to_dict(), reads, counts


def _rt_rows(node, in_dir, lo=None, hi=None, cols=("ts_utc", "value", "retrieved_at")):
    """Session 23053. One hub's real-time rows of the history table (market caiso_rtm, variable lmp_rtm_15m_mean): one row a quarter hour,
    its ts_utc the quarter hour's start. A row repeated for the same quarter hour is read once, the first as the table lists them."""
    def keep(c):
        k = (c["market"] == RT_MARKET) & (c["variable"] == RT_VARIABLE) & (c["node"] == node) & (c["value"] != "")
        if lo is not None:
            k = k & (c["ts_utc"] >= lo) & (c["ts_utc"] < hi)
        return k
    d = read_table(TABLES[1], in_dir, usecols=["variable", "ts_utc", "value", "market", "node", "retrieved_at"], keep=keep)
    d = d[d["ts_utc"].str[14:].isin(QUARTERS)]
    return d.drop_duplicates("ts_utc", keep="first")[list(cols)]


def _rt_prices(in_dir, a, b, rq):
    """Session 23053. ({hour: the real-time price}, the newest read of the rows by table, hub-quarter-hours by table, the hours of the span
    that hold a 15-minute value at a hub read and are not counted). An hour's price at a hub is the plain mean of its four 15-minute values;
    an hour that does not hold all four is not counted and nothing is filled. With no hub named, the plain mean of the hour at SP15 and at
    NP15, an hour kept when both hubs hold all four; with one named, that hub alone."""
    lo, hi = a.strftime("%Y-%m-%dT%H:%M:%SZ"), b.strftime("%Y-%m-%dT%H:%M:%SZ")
    per_hub, read, n_rows, some = [], "", 0, set()
    for _, node in _hubs(rq):
        d = _rt_rows(node, in_dir, lo, hi)
        if len(d):
            read = max(read, d["retrieved_at"].max())
        n_rows += len(d)
        g = d["value"].astype(float).groupby(d["ts_utc"].str[:13] + ":00:00Z")
        size = g.size()
        some |= set(size.index)
        per_hub.append(g.mean()[size == len(QUARTERS)])      # the hours that hold all four quarter hours at this hub
    p = pd.concat(per_hub, axis=1).dropna().mean(axis=1)      # an hour every hub read holds whole
    return p.to_dict(), {TABLES[1]: read}, {TABLES[1]: n_rows}, len(some - set(p.index))


def _latest_end(in_dir, rq, memo):
    """The start of the month after the latest whole month (Pacific standard time) that the curtailment record, both hubs' prices and the rate
    all hold: the end of the last twelve whole months."""
    try:
        r, m = hours_answer.compute(in_dir, _hours_question("so far this year", rq))      # the latest year the table holds, to its latest whole month
        memo[f"of {m['start'][:4]} so far"] = (r, m)
    except NoData:
        r, m = _ask_hours(in_dir, "", rq, memo)      # no whole month of that year: the latest whole year held
    ends = [pd.Timestamp(m["end"])]
    newest = []      # (the newest row's ts_utc, the minutes the row spans)
    rt = rq.get("market") == "rt"      # session 23053: the real-time rows are a quarter hour each
    for market, node in _hubs(rq):
        d = _rt_rows(node, in_dir, cols=("ts_utc",)) if rt else flat_load._hub_rows(GRID, market, node, in_dir, cols=("ts_utc",))
        if d.empty:
            raise NoData(f"no {'real-time' if rt else 'day-ahead'} price is held for {node}")
        newest.append((d["ts_utc"].max(), 15 if rt else 60))
    d = flat_load._rate_rows(GRID, in_dir)
    if d.empty:
        raise NoData(f"no hourly CO2 rate is held for CAISO ({flat_load.BA[GRID]})")
    newest.append((d["ts_utc"].max(), 60))
    for ts, minutes in newest:      # the newest hour held, on Pacific standard time: the month it closes, or the month before the one it is in
        pst = pd.Timestamp(ts).tz_localize(None) - pd.Timedelta(hours=8)
        ends.append((pst + pd.Timedelta(minutes=minutes)).to_period("M").to_timestamp())
    return min(ends).to_pydatetime()


def compute(in_dir=None, question=None):
    rq = read_question(question)
    what = _what(rq["fuels"])
    if rq["marginal"]:      # before any large table is read: the marginal table is on the machine with every month and local hour, or its
        research_marginal.profile(GRID, in_dir)      # one reader refuses, naming the table
    hub_words = f"the {rq['hub'][1]} hub ({rq['hub'][0]})" if rq["hub"] else "the plain mean of the SP15 and NP15 hubs"
    rt = rq["market"] == "rt"      # session 23053: CAISO's real-time price in place of the day-ahead price, when the question says real-time
    pw = "real-time" if rt else "day-ahead"
    memo = {}
    if rq["period"][0] == "year":
        y = rq["period"][1]
        start, end = dt.datetime(y, 1, 1), dt.datetime(y + 1, 1, 1)
        label, said = str(y), "the year named, on Pacific standard time"
    else:
        end = _latest_end(in_dir, rq, memo)
        start = (pd.Timestamp(end) - pd.DateOffset(months=12)).to_pydatetime()
        last = end - dt.timedelta(days=1)
        label = f"the twelve months from {_month_name(start.year, start.month)} to {_month_name(last.year, last.month)}"
        said = "no year was named: the twelve whole months to the latest whole month that the curtailment record, both hubs' prices and the rate all hold"
    crows, cmeta = _curtailment(in_dir, rq, start, end, memo)
    thr = (cmeta or {}).get("thr")
    a, b = pd.Timestamp(start, tz="UTC") + pd.Timedelta(hours=8), pd.Timestamp(end, tz="UTC") + pd.Timedelta(hours=8)
    total = int((b - a) / pd.Timedelta(hours=1))
    incomplete = None      # session 23053: with the real-time price, the hours that hold some and not all of their four 15-minute values
    if rt:
        price, preads, pcounts, incomplete = _rt_prices(in_dir, a, b, rq)
    else:
        price, preads, pcounts = _prices(in_dir, a, b, rq)
    rate, cread = flat_load._rates(GRID, in_dir, a, b)
    rate = rate.to_dict()
    if rt and len(price) < PRICE_FLOOR * total:
        raise NoData(f"CAISO's real-time price at {'the ' + rq['hub'][1] + ' hub' if rq['hub'] else 'both SP15 and NP15'} is held with all four "
                     f"15-minute values for {len(price):,} of the {total:,} hours of {label}, under 99 percent ({incomplete:,} more hours hold some "
                     "of the four and are not counted); the period is not answered and no hour is filled")
    if len(price) < PRICE_FLOOR * total:
        raise NoData(f"CAISO's day-ahead price at {'the ' + rq['hub'][1] + ' hub' if rq['hub'] else 'both SP15 and NP15'} is held for {len(price):,} of "
                     f"the {total:,} hours of {label}, under 99 percent; the period is not answered and no hour is filled")
    if len(rate) < RATE_FLOOR * total:
        raise NoData(f"the grid's hourly CO2 rate for CAISO (carbon_intensity_hourly, {flat_load.BA[GRID]}) is held for {len(rate):,} of the {total:,} "
                     f"hours of {label}, under 95 percent; the period is not answered and no hour is filled")
    floor_used = len(rate) < 0.99 * total
    joint = sorted(h for h in price if h in rate)
    if len(joint) < (RATE_FLOOR if floor_used else 0.99) * total:
        raise NoData(f"a {pw} price and a CO2 rate are held together in {len(joint):,} of the {total:,} hours of {label}, under "
                     f"{'95' if floor_used else '99'} percent; the period is not answered and no hour is filled")
    counted = {r["hour_utc"]: float(r["mwh"]) for r in crows if int(r["counted"])}
    below = {r["hour_utc"]: float(r["mwh"]) for r in crows if not int(r["counted"])}      # curtailment at or under the threshold named
    if not counted:
        raise NoData(f"no clock hour of {label} had {what} curtailment {thr['words'] if thr else 'above zero'}: there are no curtailment hours to "
                     "set beside the others")
    marginal, mread = (None, "")
    if rq["marginal"]:
        marginal, mread = research_marginal.rates(GRID, joint, in_dir)
        marginal = marginal.to_dict()
    by = {k: {"curtailment_hours": 0, "curtailed_mwh": 0.0, "price_sum_curtailment": 0.0, "rate_sum_curtailment": 0.0, "marginal_sum_curtailment": 0.0,
              "other_hours": 0, "curtailed_mwh_other_hours": 0.0, "price_sum_other": 0.0, "rate_sum_other": 0.0, "marginal_sum_other": 0.0,
              "curtailment_hours_not_compared": 0, "curtailed_mwh_not_compared": 0.0, "read": "",
              # session 23038: the hours by their price, counted only when the question asks about a price below zero
              "below": 0, "below_curtailment": 0, "zero": 0, "zero_curtailment": 0, "below_not_compared": 0,
              "below_curtailment_not_compared": 0} for k in range(24)}

    def hour_of_day(h):
        return (int(h[11:13]) - 8) % 24      # the UTC hour on Pacific standard time
    for h in joint:
        x = by[hour_of_day(h)]
        side = "curtailment" if h in counted else "other"
        x[f"{side}_hours"] += 1
        if side == "curtailment":
            x["curtailed_mwh"] += counted[h]
        else:
            x["curtailed_mwh_other_hours"] += below.get(h, 0.0)
        x[f"price_sum_{side}"] += float(price[h])
        x[f"rate_sum_{side}"] += float(rate[h])
        if marginal is not None:
            x[f"marginal_sum_{side}"] += float(marginal[h])
        if rq["below_zero"]:      # a price of exactly zero is not below zero: it is counted apart
            p = float(price[h])
            if p < 0:
                x["below"] += 1
                x["below_curtailment"] += side == "curtailment"
            elif p == 0:
                x["zero"] += 1
                x["zero_curtailment"] += side == "curtailment"
    held = set(joint)
    if rq["below_zero"]:      # the hours that hold a price and no rate are not compared; their count below zero is given apart
        for h, p in price.items():
            if h not in held and float(p) < 0:
                x = by[hour_of_day(h)]
                x["below_not_compared"] += 1
                x["below_curtailment_not_compared"] += h in counted
    for h, v in counted.items():
        if h not in held:
            x = by[hour_of_day(h)]
            x["curtailment_hours_not_compared"] += 1
            x["curtailed_mwh_not_compared"] += v
    for r in crows:
        x = by[hour_of_day(r["hour_utc"])]
        x["read"] = max(x["read"], str(r["read"]))
    if not sum(x["curtailment_hours"] for x in by.values()) or not sum(x["other_hours"] for x in by.values()):
        raise NoData(f"the hours of {label} that hold a price and a rate are all on one side (with curtailment, or without): there is nothing to compare")
    ptables = sorted(t for t, n in pcounts.items() if n)

    def mean(s, n):
        return round(s / n, 6) if n else None
    rows = []
    for k in range(24):
        x = by[k]
        row = {"hour_of_day_pst": k, "hours_compared": x["curtailment_hours"] + x["other_hours"],
               "curtailment_hours": x["curtailment_hours"], "curtailed_mwh": round(x["curtailed_mwh"], 6),
               "price_mean_curtailment": mean(x["price_sum_curtailment"], x["curtailment_hours"]),
               "rate_mean_curtailment": mean(x["rate_sum_curtailment"], x["curtailment_hours"]),
               "other_hours": x["other_hours"], "price_mean_other": mean(x["price_sum_other"], x["other_hours"]),
               "rate_mean_other": mean(x["rate_sum_other"], x["other_hours"]),
               "price_sum_curtailment": round(x["price_sum_curtailment"], 6), "rate_sum_curtailment": round(x["rate_sum_curtailment"], 6),
               "price_sum_other": round(x["price_sum_other"], 6), "rate_sum_other": round(x["rate_sum_other"], 6)}
        if marginal is not None:
            row.update({"marginal_sum_curtailment": round(x["marginal_sum_curtailment"], 6), "marginal_sum_other": round(x["marginal_sum_other"], 6)})
        if rq["below_zero"]:      # of the hours compared, by their price; and of the hours with a price and no rate (not compared)
            row.update({"price_below_zero_hours": int(x["below"]), "price_below_zero_curtailment_hours": int(x["below_curtailment"]),
                        "price_zero_hours": int(x["zero"]), "price_zero_curtailment_hours": int(x["zero_curtailment"]),
                        "price_below_zero_hours_not_compared": int(x["below_not_compared"]),
                        "price_below_zero_curtailment_hours_not_compared": int(x["below_curtailment_not_compared"])})
        row.update({"curtailed_mwh_other_hours": round(x["curtailed_mwh_other_hours"], 6),
                    "curtailment_hours_not_compared": x["curtailment_hours_not_compared"],
                    "curtailed_mwh_not_compared": round(x["curtailed_mwh_not_compared"], 6),
                    "mw": rq["mw"], "threshold_mwh": thr["mwh"] if thr else 0.0, "at_least": thr["at_least"] if thr else 0,
                    "hours_in_period": total, "hours_with_price": len(price), "hours_with_rate": len(rate),
                    "table": TABLES[0], "read": x["read"], "price_at": rq["hub"][1] if rq["hub"] else "mean of SP15 and NP15",
                    "price_table": "; ".join(ptables), "price_read": max(preads[t] for t in ptables), "rate_table": TABLES[3], "rate_read": cread})
        if marginal is not None:
            row.update({"marginal_table": research_marginal.TABLE, "marginal_read": mread})
        if rt:      # session 23053: the price's market, and the hours of the period with some and not all of their four 15-minute values
            row.update({"price_market": RT_COLUMN, "hours_price_incomplete": incomplete})
        rows.append(row)
    lines = [table_line(TABLES[0], in_dir)]
    for t in ptables:
        lines.append({**table_line(t, in_dir), "read": preads[t][:10]})
    lines.append({**table_line(TABLES[3], in_dir), "read": cread[:10]})
    if marginal is not None:
        lines.append({**table_line(research_marginal.TABLE, in_dir), "read": mread[:10]})
    of = f"{thr['words']} of " if thr else ""
    price_words = f"mean day-ahead price ({hub_words})"
    if rt:      # session 23053
        price_words = (f"mean real-time price ({hub_words}; each hour the plain mean of its four 15-minute values, which are the warehouse's "
                       "means of CAISO's 5-minute dispatch prices)")
    asks = (f"In the clock hours of {label} in which CAISO curtailed {of}{what}, against the other hours: how many hours, the {price_words} "
            f"and the grid's average CO2 rate, on Pacific standard time, over the hours that hold all three. ({said})")
    if rq["mw"]:
        asks += (f" And what a {fmt(rq['mw'], 0)} MW load taken only in those hours {'comes to at that real-time price' if rt else 'paid for day-ahead energy'} "
                 "and the CO2 it carried, beside the same MW in every hour compared.")
    if rq["by_hour"]:
        asks += " Led by the hours of the day with the most curtailed MWh."
    if marginal is not None:
        asks += " With EPA AVERT's marginal rate beside the average rate."
    if rq["below_zero"]:
        asks = (f"In how many of the clock hours of {label} was CAISO's day-ahead price ({hub_words}) below zero, in how many of those hours was "
                f"CAISO curtailing {of}{what}, and what share of the curtailment hours had a price below zero: on Pacific standard time, over the "
                f"hours that hold the price, the grid's CO2 rate and the curtailment record. A price of exactly zero is not below zero. ({said})")
    return rows, {"tables": lines, "asks": asks, "what": what, "label": label, "said": said, "thr": thr, "asked": rq["asked"],
                  "by_hour": rq["by_hour"], "floor_used": floor_used, "basis": sorted({b_ for r in crows for b_ in str(r["basis"]).split("+")}),
                  "price_tables": ptables, "hub": rq["hub"], "hub_words": hub_words, "below_zero": rq["below_zero"],
                  "gap": rq.get("gap", False),      # session 23077: the gap between the two prices said when cheaper or dearer is asked
                  "market": rq["market"],      # session 23053: "rt" when the price is CAISO's real-time price, else "da"
                  "first": joint[0], "last": joint[-1]}      # session 23047: the first and last hour compared, for the caution on CAISO's rate


def _num(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return None if v != v else v


def numbers(rows):
    def total(col, only=None):
        return sum(_num(r.get(col)) or 0.0 for r in rows if only is None or int(r["hour_of_day_pst"]) in only)
    r0 = rows[0]
    hc, ho = int(total("curtailment_hours")), int(total("other_hours"))
    if not hc or not ho:
        raise NoData("the hours compared are all on one side (with curtailment, or without): there is nothing to compare")
    n = {"hours_period": int(float(r0["hours_in_period"])), "hours_compared": hc + ho, "hours_with_price": int(float(r0["hours_with_price"])),
         "hours_with_rate": int(float(r0["hours_with_rate"])), "threshold_mwh": float(r0["threshold_mwh"]),
         "curtailment_hours": hc, "other_hours": ho, "curtailed_mwh": round(total("curtailed_mwh"), 6),
         "curtailment_hours_not_compared": int(total("curtailment_hours_not_compared")),
         "curtailed_mwh_not_compared": round(total("curtailed_mwh_not_compared"), 6),
         "curtailed_mwh_other_hours": round(total("curtailed_mwh_other_hours"), 6)}
    n["share_compared_pct"] = round(n["hours_compared"] / n["hours_period"] * 100, 6)
    n["share_curtailment_hours_pct"] = round(hc / (hc + ho) * 100, 6)
    if "hours_price_incomplete" in r0:      # session 23053: the real-time price. hours_with_price counts the hours that hold all four 15-minute values
        n["hours_price_incomplete"] = int(float(r0["hours_price_incomplete"]))      # some of the four and not all: not counted
        n["hours_price_not_counted"] = n["hours_period"] - n["hours_with_price"]      # those, and the hours with no value at all
    pc, po, rc, ro = total("price_sum_curtailment"), total("price_sum_other"), total("rate_sum_curtailment"), total("rate_sum_other")
    n.update({"price_curtailment_usd_mwh": round(pc / hc, 4), "price_other_usd_mwh": round(po / ho, 4),
              "price_apart_usd_mwh": round(pc / hc - po / ho, 4), "price_all_usd_mwh": round((pc + po) / (hc + ho), 4),
              "rate_curtailment_kg_mwh": round(rc / hc, 4), "rate_other_kg_mwh": round(ro / ho, 4),
              "rate_apart_kg_mwh": round(rc / hc - ro / ho, 4), "rate_all_kg_mwh": round((rc + ro) / (hc + ho), 4)})
    has_marginal = "marginal_sum_curtailment" in r0
    if has_marginal:
        mc, mo = total("marginal_sum_curtailment"), total("marginal_sum_other")
        n.update({"marginal_curtailment_kg_mwh": round(mc / hc, 4), "marginal_other_kg_mwh": round(mo / ho, 4),
                  "marginal_all_kg_mwh": round((mc + mo) / (hc + ho), 4)})
    # the hours of the day with the most curtailed MWh: every curtailment hour of the period, compared or not; a tie by the earlier hour
    mwh = {int(r["hour_of_day_pst"]): (_num(r["curtailed_mwh"]) or 0.0) + (_num(r["curtailed_mwh_not_compared"]) or 0.0) for r in rows}
    top = sorted((k for k in mwh if mwh[k] > 0), key=lambda k: (-mwh[k], k))[:3]
    n["curtailed_mwh_all"] = round(sum(mwh.values()), 6)
    for i, k in enumerate(top):
        n[f"top_hour_{i + 1}"] = k
    n["top_hours_mwh"] = round(sum(mwh[k] for k in top), 6)
    n["top_hours_share_pct"] = round(n["top_hours_mwh"] / n["curtailed_mwh_all"] * 100, 6)
    th = int(total("curtailment_hours", top))
    n["top_hours_curtailment_hours"] = th
    if th:
        n["top_hours_price_curtailment_usd_mwh"] = round(total("price_sum_curtailment", top) / th, 4)
        n["top_hours_rate_curtailment_kg_mwh"] = round(total("rate_sum_curtailment", top) / th, 4)
    mw = _num(r0.get("mw"))
    if mw:
        n.update({"mw": mw, "load_curtailment_mwh": round(mw * hc, 3), "load_curtailment_usd": round(mw * pc, 2),
                  "load_curtailment_t": round(mw * rc / 1000, 3), "load_all_mwh": round(mw * (hc + ho), 3), "load_all_usd": round(mw * (pc + po), 2),
                  "load_all_t": round(mw * (rc + ro) / 1000, 3)})
        if has_marginal:
            n.update({"load_curtailment_t_marginal": round(mw * mc / 1000, 3), "load_all_t_marginal": round(mw * (mc + mo) / 1000, 3)})
    if "price_below_zero_hours" in r0:      # session 23038: the hours compared by their price, when the question asked about a price below zero
        nb, nbc = int(total("price_below_zero_hours")), int(total("price_below_zero_curtailment_hours"))
        nbn, nbcn = int(total("price_below_zero_hours_not_compared")), int(total("price_below_zero_curtailment_hours_not_compared"))
        n.update({"price_below_zero_hours": nb, "price_below_zero_curtailment_hours": nbc, "price_below_zero_other_hours": nb - nbc,
                  "price_below_zero_share_pct": round(nb / (hc + ho) * 100, 6),
                  "price_below_zero_share_of_curtailment_hours_pct": round(nbc / hc * 100, 6),
                  "price_below_zero_share_of_other_hours_pct": round((nb - nbc) / ho * 100, 6),
                  "price_zero_hours": int(total("price_zero_hours")), "price_zero_curtailment_hours": int(total("price_zero_curtailment_hours")),
                  # the hours that hold a price and no rate are not compared: their count, and the counts over every hour with a price
                  "hours_with_price_not_compared": n["hours_with_price"] - (hc + ho),
                  "price_below_zero_hours_not_compared": nbn, "price_below_zero_curtailment_hours_not_compared": nbcn,
                  "price_below_zero_hours_with_price": nb + nbn, "price_below_zero_curtailment_hours_with_price": nbc + nbcn})
        if nb:
            n["curtailment_share_of_price_below_zero_pct"] = round(nbc / nb * 100, 6)
    return n


def _usd(v):
    return f"USD {fmt(v / 1e6, 2)} million" if abs(v) >= 1e6 else f"USD {fmt(v, 0)}"


def _clock(k):
    return f"{int(k):02d}:00"


def _below_words(n, what, of, hub):
    """Session 23038: the paragraph's sentences on the hours with a day-ahead price below zero, every figure from numbers()."""
    nb, nbc, hc, ho = n["price_below_zero_hours"], n["price_below_zero_curtailment_hours"], n["curtailment_hours"], n["other_hours"]
    at = (f"at the {hub[1]} hub" if hub else "on the plain mean of the SP15 and NP15 hubs (an hour in which one hub alone was below zero is counted "
          "only if the mean was)")
    s = (f"A price below zero: {fmt(nb, 0)} of the {fmt(n['hours_compared'], 0)} hours compared ({fmt(n['price_below_zero_share_pct'], 1)}%) had a "
         f"day-ahead price below zero {at}. ")
    if nb:
        s += (f"CAISO was curtailing {of}{what} in {fmt(nbc, 0)} of them ({fmt(n['curtailment_share_of_price_below_zero_pct'], 1)}%) and in "
              f"{fmt(n['price_below_zero_other_hours'], 0)} it was not. ")
    s += (f"The other way round: of the {fmt(hc, 0)} curtailment hours compared, {fmt(nbc, 0)} had a price below zero "
          f"({fmt(n['price_below_zero_share_of_curtailment_hours_pct'], 1)}%); of the {fmt(ho, 0)} other hours, "
          f"{fmt(n['price_below_zero_other_hours'], 0)} ({fmt(n['price_below_zero_share_of_other_hours_pct'], 1)}%). "
          f"A price of exactly zero is not below zero: {fmt(n['price_zero_hours'], 0)} of the hours compared were at exactly zero "
          f"({fmt(n['price_zero_curtailment_hours'], 0)} of them curtailment hours) and are in none of these counts. ")
    if n["hours_with_price_not_compared"]:
        s += (f"{fmt(n['hours_with_price_not_compared'], 0)} hours of the period hold a price and no CO2 rate and are not compared: "
              f"{fmt(n['price_below_zero_hours_not_compared'], 0)} of them had a price below zero, "
              f"{fmt(n['price_below_zero_curtailment_hours_not_compared'], 0)} of those in curtailment hours, so that over every hour of the period "
              f"with a price ({fmt(n['hours_with_price'], 0)}) {fmt(n['price_below_zero_hours_with_price'], 0)} were below zero and "
              f"{fmt(n['price_below_zero_curtailment_hours_with_price'], 0)} of those were curtailment hours. ")
    else:
        s += "Every hour of the period that holds a price is compared. "
    return s + "The file's 24 rows hold these counts by hour of the day. "


def card(rows, meta, n):
    what, label, thr = meta["what"], meta["label"], meta.get("thr")
    has_usd, has_t = "price" in meta["asked"], "co2" in meta["asked"]
    has_marginal = "marginal_curtailment_kg_mwh" in n
    mw = n.get("mw")
    of = f"{thr['words']} of " if thr else ""
    top = [n[k] for k in ("top_hour_1", "top_hour_2", "top_hour_3") if k in n]
    tops = " and ".join([", ".join(_clock(k) for k in top[:-1]), _clock(top[-1])]) if len(top) > 1 else _clock(top[0])
    hub = meta.get("hub")
    at_hub = f" at {hub[1]}" if hub else ""
    rt = meta.get("market") == "rt"      # session 23053: the price is CAISO's real-time price, each hour the mean of its four 15-minute values
    pw, pw_cap = ("real-time", "Real-time") if rt else ("day-ahead", "Day-ahead")
    below = bool(meta.get("below_zero")) and "price_below_zero_hours" in n      # session 23038: the hours by their price are what was asked
    if below:
        where = at_hub or ", the mean of SP15 and NP15,"
        if n["price_below_zero_hours"]:
            sub = (f"In {label} CAISO's day-ahead price{where} was below zero in {fmt(n['price_below_zero_hours'], 0)} of the hours compared "
                   f"(Pacific standard time), and CAISO was curtailing {of}{what} in {fmt(n['price_below_zero_curtailment_hours'], 0)} of them "
                   f"({fmt(n['curtailment_share_of_price_below_zero_pct'], 1)}%)")
        else:
            sub = (f"In {label} CAISO's day-ahead price{where} was below zero in none of the {fmt(n['hours_compared'], 0)} hours compared (Pacific "
                   f"standard time); CAISO was curtailing {of}{what} in {fmt(n['curtailment_hours'], 0)} of those hours")
    elif meta["by_hour"]:
        sub = (f"In {label} CAISO curtailed the most {of}{what} in the hour{'s' if len(top) > 1 else ''} of the day beginning {tops} (Pacific standard "
               f"time): {fmt(n['top_hours_share_pct'], 1)}% of the {fmt(n['curtailed_mwh_all'], 0)} MWh curtailed")
        if "top_hours_price_curtailment_usd_mwh" in n and (has_usd or has_t):
            sub += ("; in the curtailment hours at those hours of the day "
                    + " and ".join(x for x in ((f"the {pw} price{at_hub} averaged USD {fmt(n['top_hours_price_curtailment_usd_mwh'], 2)} per MWh"
                                                if has_usd else ""),
                                               (f"the grid's average CO2 rate {'was ' if not has_usd else ''}{fmt(n['top_hours_rate_curtailment_kg_mwh'], 1)} kg per MWh"
                                                if has_t else "")) if x))
    elif mw:
        def paid(key_usd, key_t, key_m):
            return " and ".join(x for x in ((_usd(n[key_usd]) if has_usd else ""),
                                            (f"{fmt(n[key_t], 0)} t of CO2" + (f" ({fmt(n[key_m], 0)} t at EPA AVERT's marginal rate)" if has_marginal else "")
                                             if has_t else "")) if x)
        at = " and ".join(x for x in ((f"at {pw} prices{at_hub}" if has_usd else ""), ("at the grid's average CO2 rate" if has_t else "")) if x)
        sub = (f"A {fmt(mw, 0)} MW load taken only in the hours CAISO curtailed {of}{what} in {label}, {at}: "
               f"{paid('load_curtailment_usd', 'load_curtailment_t', 'load_curtailment_t_marginal')}; the same {fmt(mw, 0)} MW in every hour compared: "
               + paid("load_all_usd", "load_all_t", "load_all_t_marginal"))
    else:
        parts = []
        if has_usd:
            # the gap of the two means as the card shows them, so that a reader who subtracts gets the same figure
            gap = round(round(n["price_other_usd_mwh"], 2) - round(n["price_curtailment_usd_mwh"], 2), 2)
            parts.append(f"the {pw} price{at_hub} averaged USD {fmt(n['price_curtailment_usd_mwh'], 2)} per MWh, against USD "
                         f"{fmt(n['price_other_usd_mwh'], 2)} in the other hours"
                         # session 23077 (kc05): "how much cheaper" is answered in the same sentence, the gap of the two means
                         + (f": USD {fmt(abs(gap), 2)} per MWh {'cheaper' if gap > 0 else 'dearer' if gap < 0 else 'no different'} in the curtailment hours"
                            if meta.get("gap") else ""))
        if has_t:
            parts.append(f"the grid's average CO2 rate {'was ' if not has_usd else ''}{fmt(n['rate_curtailment_kg_mwh'], 1)} kg per MWh, against "
                         f"{fmt(n['rate_other_kg_mwh'], 1)}" + ("" if has_usd else " in the other hours")
                         + (f" (EPA AVERT's marginal rate: {fmt(n['marginal_curtailment_kg_mwh'], 1)} against {fmt(n['marginal_other_kg_mwh'], 1)})"
                            if has_marginal else ""))
        count = f"{fmt(n['curtailment_hours'], 0)} " if len(parts) == 1 else ""
        sub = (f"In the {count}hours of {label} in which CAISO curtailed {of}{what} (Pacific standard time), " + ", and ".join(parts))
    basis = meta.get("basis", [])
    src = " and ".join(x for b, x in (("PT5M", "every five-minute interval CAISO's Production and curtailments workbook lists with a curtailment, in MW, "
                                               "each counted as MW x 5/60 MWh"),
                                      ("PT1H", "the hourly MWh by fuel of CAISO's Daily Renewable Report")) if b in basis) or "CAISO's curtailment rows"
    rule = thr["words"] if thr else "above zero"
    hub_said = meta.get("hub_words") or "the plain mean of the SP15 and NP15 hubs"
    beside = f"CAISO's day-ahead hourly price, {hub_said} (" + ", ".join(meta.get("price_tables") or TABLES[1:2]) + "; CAISO's rows only)"
    formed = ""
    held = f"a price at {'the hub' if hub else 'both hubs'} is held in {fmt(n['hours_with_price'], 0)}"
    if rt:      # session 23053: what the real-time price is, how an hour is formed, and how many hours were counted of how many in the period
        beside = (f"CAISO's real-time price for the hour, {hub_said} ({TABLES[1]}, market {RT_MARKET}, variable {RT_VARIABLE}; CAISO's rows only)")
        formed = ("The real-time price is CAISO's 5-minute real-time dispatch price as the warehouse holds it, in 15-minute means (each the mean of "
                  "three 5-minute prices): the means are the warehouse's own, and they are not CAISO's fifteen-minute market price. An hour's price "
                  f"is the plain mean of its four 15-minute values; an hour that does not hold all four at {'the hub' if hub else 'each of the two hubs'} "
                  "is not counted. ")
        held = (f"a real-time price with all four 15-minute values at {'the hub' if hub else 'both hubs'} is held in {fmt(n['hours_with_price'], 0)} of "
                f"the period's {fmt(n['hours_period'], 0)} hours")
        if n["hours_price_not_counted"]:
            held += (f" (hours not counted: {fmt(n['hours_price_not_counted'], 0)}, of which {fmt(n['hours_price_incomplete'], 0)} hold some of the "
                     "15-minute values they need and not all; none is filled)")
    why = (f"CAISO's own curtailment record as the warehouse holds it (caiso_curtailment_intervals), {label} ({meta['said']}), read as the "
           f"curtailment-hours answer reads it: {src}, summed into clock hours of Pacific standard time (UTC-8 all year, no daylight saving shift). An "
           f"hour is a curtailment hour when its {what} curtailment is {rule}; every Pacific day of the period is held, and an hour with no row had none. "
           f"Each hour is set beside {beside}, and the grid's average CO2 rate in the hour "
           "(carbon_intensity_hourly, eia930:CISO, intensity_demand: EIA-930's CO2 of the electricity consumed over demand, kg per MWh). " + formed
           + "Each mean is the plain mean over hours, what a load of the same MW in each of those hours meets. Only hours that "
           f"hold all three are compared: {fmt(n['hours_compared'], 0)} of the period's {fmt(n['hours_period'], 0)} hours "
           f"({fmt(n['share_compared_pct'], 1)}%); {held} and a rate in "
           f"{fmt(n['hours_with_rate'], 0)}. ")
    if meta.get("floor_used"):
        why += ("The rate is held in under 99 percent of the period's hours, so the period is answered under the 95 percent floor the flat-load answer "
                "uses for the same series, not under the 99 percent rule; the price meets 99 percent. ")
    why += (f"Of the hours compared, {fmt(n['curtailment_hours'], 0)} were curtailment hours ({fmt(n['share_curtailment_hours_pct'], 1)}%, "
            f"{fmt(n['curtailed_mwh'], 0)} MWh curtailed in them) and {fmt(n['other_hours'], 0)} were not")
    if thr:
        why += f" (the others include hours with curtailment at or under the threshold, {fmt(n['curtailed_mwh_other_hours'], 0)} MWh in all)"
    why += (f"; {fmt(n['curtailment_hours_not_compared'], 0)} more curtailment hours ({fmt(n['curtailed_mwh_not_compared'], 0)} MWh) lack a price or a "
            "rate and are in neither mean. No hour is filled. ")
    # session 23047 (find C910-F9): the rate decides which hours are compared on every card of this answer, so the paragraph says the caution on
    # every one; the first sentence points to it when it gives a CO2 figure
    why += cc.caution(meta.get("first"), meta.get("last"))
    if "CO2" in sub:
        sub += ". " + cc.SHORT
    if below:
        why += _below_words(n, what, of, hub)
    why += (f"{pw_cap} price: USD {fmt(n['price_curtailment_usd_mwh'], 2)} per MWh in the curtailment hours and USD {fmt(n['price_other_usd_mwh'], 2)} in "
            f"the others, USD {fmt(abs(n['price_apart_usd_mwh']), 2)} apart (USD {fmt(n['price_all_usd_mwh'], 2)} over every hour compared). "
            f"CO2 at the grid's average rate in each hour (EIA-930, consumed): {fmt(n['rate_curtailment_kg_mwh'], 1)} kg per MWh in the curtailment hours "
            f"and {fmt(n['rate_other_kg_mwh'], 1)} in the others, {fmt(abs(n['rate_apart_kg_mwh']), 1)} apart ({fmt(n['rate_all_kg_mwh'], 1)} over every "
            "hour compared). ")
    if has_marginal:
        why += (f"EPA AVERT's marginal rate beside it: {fmt(n['marginal_curtailment_kg_mwh'], 1)} kg per MWh in the curtailment hours and "
                f"{fmt(n['marginal_other_kg_mwh'], 1)} in the others ({research_marginal.WORDS}). ")
    if mw:
        why += (f"A {fmt(mw, 0)} MW load taken only in the curtailment hours takes {fmt(n['load_curtailment_mwh'], 0)} MWh: {_usd(n['load_curtailment_usd'])} "
                f"of {'energy at that real-time price' if rt else 'day-ahead energy'} and {fmt(n['load_curtailment_t'], 0)} t of CO2 at the average rate"
                + (f" ({fmt(n['load_curtailment_t_marginal'], 0)} t at the marginal rate)" if has_marginal else "")
                + f". The same {fmt(mw, 0)} MW in every hour compared takes {fmt(n['load_all_mwh'], 0)} MWh: {_usd(n['load_all_usd'])} and "
                f"{fmt(n['load_all_t'], 0)} t" + (f" ({fmt(n['load_all_t_marginal'], 0)} t at the marginal rate)" if has_marginal else "")
                + ". These are the figures of the hours compared, not of the whole period. ")
    why += (f"By hour of the day (the file's 24 rows, each with its curtailed MWh, its curtailment hours and their mean price and rate): the most MWh "
            f"were curtailed in the hour{'s' if len(top) > 1 else ''} beginning {tops}, {fmt(n['top_hours_mwh'], 0)} of the "
            f"{fmt(n['curtailed_mwh_all'], 0)} MWh curtailed in the period's curtailment hours ({fmt(n['top_hours_share_pct'], 1)}%)")
    if "top_hours_price_curtailment_usd_mwh" in n:
        why += (f"; the {fmt(n['top_hours_curtailment_hours'], 0)} curtailment hours compared at those hours of the day averaged USD "
                f"{fmt(n['top_hours_price_curtailment_usd_mwh'], 2)} per MWh and {fmt(n['top_hours_rate_curtailment_kg_mwh'], 1)} kg per MWh")
    price_is = (f"The price is day-ahead energy at {'the ' + hub[1] + ' hub' if hub else 'the mean of the two hubs'}, not a node's and not a delivered "
                "price: no real-time price, and no "
                "transmission, capacity, delivery or ancillary charge. ")
    if rt:      # session 23053: energy only, and the hub's price, not a bill
        price_is = (f"The price is real-time energy only, at {'the ' + hub[1] + ' hub' if hub else 'the mean of the two hubs'}, not a node's and not a "
                    "delivered price: no day-ahead price, no fifteen-minute market price, and no transmission, capacity, delivery or ancillary charge. ")
        # the main session took out a sentence on what CAISO's settlement charges a load (session 23053's builder flagged it: no table holds it)
    why += (". What this does not say: a load that runs in curtailment hours is not shown to use the energy that was curtailed. CAISO publishes one "
            "figure for its whole system, nothing says where on the grid a curtailment was, and these are the price and the rate of those hours and no "
            f"more. {price_is}The rate is the grid's average in the hour, not the marginal plant's: the tons are "
            "what the grid's average MWh carried in those hours, not what adding a load would add. ")
    if below:
        why += ("Nor does it say that a curtailment set a price below zero, or a price below zero a curtailment: the two are counted in the same "
                "clock hours and no cause is shown. ")
    if has_marginal:
        why += research_marginal.CAVEAT + " " + MARGINAL_HERE + " "
    if not thr:
        why += ("An hour counts as a curtailment hour however little was curtailed in it; the count depends on how small an amount the source lists, "
                "and CAISO's source changed on 1 January 2026 (its five-minute workbooks before, its daily report's hourly figures after). A threshold "
                "can be named (\"more than 500 MWh\").")
    x = [_clock(k) for k in range(24)]
    ordered = sorted(rows, key=lambda r: int(r["hour_of_day_pst"]))
    if below:
        with_c = [int(_num(r["price_below_zero_curtailment_hours"]) or 0) for r in ordered]
        series = [{"name": f"Hours with a price below zero, with {what} curtailment", "type": "bar", "unit": "hours", "values": with_c},
                  {"name": "Hours with a price below zero, without", "type": "bar", "unit": "hours",
                   "values": [int(_num(r["price_below_zero_hours"]) or 0) - c for r, c in zip(ordered, with_c)]}]
        y_label, dec = "Hours of the period", 0
    elif meta["by_hour"]:
        series = [{"name": f"MWh of {what} curtailed in the period's curtailment hours", "type": "bar", "unit": "MWh",
                   "values": [round((_num(r["curtailed_mwh"]) or 0.0) + (_num(r["curtailed_mwh_not_compared"]) or 0.0), 0) for r in ordered]}]
        y_label, dec = "MWh", 0
    elif has_usd or not has_t:
        series = [{"name": f"{pw_cap} price, curtailment hours", "type": "bar", "unit": "USD/MWh",
                   "values": [None if _num(r["price_mean_curtailment"]) is None else round(_num(r["price_mean_curtailment"]), 2) for r in ordered]},
                  {"name": f"{pw_cap} price, other hours", "type": "bar", "unit": "USD/MWh",
                   "values": [None if _num(r["price_mean_other"]) is None else round(_num(r["price_mean_other"]), 2) for r in ordered]}]
        y_label, dec = "USD per MWh", 2
    else:
        series = [{"name": "Grid's average CO2 rate, curtailment hours", "type": "bar", "unit": "kg/MWh",
                   "values": [None if _num(r["rate_mean_curtailment"]) is None else round(_num(r["rate_mean_curtailment"]), 1) for r in ordered]},
                  {"name": "Grid's average CO2 rate, other hours", "type": "bar", "unit": "kg/MWh",
                   "values": [None if _num(r["rate_mean_other"]) is None else round(_num(r["rate_mean_other"]), 1) for r in ordered]}]
        y_label, dec = "kg CO2 per MWh", 1
    chart = {"kind": "bars_free", "x": x, "x_label": f"Hour of the day beginning, Pacific standard time (UTC-8), {label}", "series": series,
             "y_left_label": y_label, "decimals": dec}
    outs = [callout(f"{pw_cap} price, {hub[1] if hub else 'the mean of SP15 and NP15'}", "curtailment hours", f"USD {fmt(n['price_curtailment_usd_mwh'], 2)}", "other hours",
                    f"USD {fmt(n['price_other_usd_mwh'], 2)}", "per MWh"),
            callout("CO2 at the grid's average rate", "curtailment hours", f"{fmt(n['rate_curtailment_kg_mwh'], 1)} kg", "other hours",
                    f"{fmt(n['rate_other_kg_mwh'], 1)} kg", "per MWh"),
            callout("Hours compared", "with curtailment", fmt(n["curtailment_hours"], 0), "without", fmt(n["other_hours"], 0), "")]
    if below:      # the counts asked lead; the mean price of the two groups of hours stays beside them
        outs = [callout(f"Hours with a day-ahead price below zero, {hub[1] if hub else 'the mean of SP15 and NP15'}", "of the hours compared",
                        fmt(n["price_below_zero_hours"], 0), f"of them with {what} curtailment", fmt(n["price_below_zero_curtailment_hours"], 0), ""),
                callout("Share of the hours with a price below zero", "curtailment hours", f"{fmt(n['price_below_zero_share_of_curtailment_hours_pct'], 1)}%",
                        "other hours", f"{fmt(n['price_below_zero_share_of_other_hours_pct'], 1)}%", ""), outs[2], outs[0]]
    if mw:
        outs.append(callout(f"A {fmt(mw, 0)} MW load, {pw} energy", "curtailment hours only", _usd(n["load_curtailment_usd"]), "every hour compared",
                            _usd(n["load_all_usd"]), ""))
        outs.append(callout(f"A {fmt(mw, 0)} MW load, CO2 at the average rate", "curtailment hours only", f"{fmt(n['load_curtailment_t'], 0)} t",
                            "every hour compared", f"{fmt(n['load_all_t'], 0)} t", ""))
    return {"title": TITLE_RT if rt else TITLE, "subtitle": sub, "why": why, "chart": chart, "callouts": outs}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, curtailment_hours_price_co2). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)      # one row for each hour of the day, Pacific standard time (UTC-8)
hc, ho = int(d["curtailment_hours"].sum()), int(d["other_hours"].sum())
pc, po = d["price_sum_curtailment"].sum(), d["price_sum_other"].sum()      # USD per MWh summed over the hours
rc, ro = d["rate_sum_curtailment"].sum(), d["rate_sum_other"].sum()        # kg CO2 per MWh summed over the hours
period = int(d["hours_in_period"].iloc[0])
print("hours_period=%%d" %% period)
print("hours_compared=%%d" %% (hc + ho))
print("hours_with_price=%%d" %% d["hours_with_price"].iloc[0])
print("hours_with_rate=%%d" %% d["hours_with_rate"].iloc[0])
print("threshold_mwh=%%.6f" %% d["threshold_mwh"].iloc[0])
print("curtailment_hours=%%d" %% hc)
print("other_hours=%%d" %% ho)
print("curtailed_mwh=%%.6f" %% d["curtailed_mwh"].sum())
print("curtailment_hours_not_compared=%%d" %% d["curtailment_hours_not_compared"].sum())
print("curtailed_mwh_not_compared=%%.6f" %% d["curtailed_mwh_not_compared"].sum())
print("curtailed_mwh_other_hours=%%.6f" %% d["curtailed_mwh_other_hours"].sum())
print("share_compared_pct=%%.6f" %% ((hc + ho) / period * 100))
print("share_curtailment_hours_pct=%%.6f" %% (hc / (hc + ho) * 100))
print("price_curtailment_usd_mwh=%%.4f" %% (pc / hc))
print("price_other_usd_mwh=%%.4f" %% (po / ho))
print("price_apart_usd_mwh=%%.4f" %% (pc / hc - po / ho))
print("price_all_usd_mwh=%%.4f" %% ((pc + po) / (hc + ho)))
print("rate_curtailment_kg_mwh=%%.4f" %% (rc / hc))
print("rate_other_kg_mwh=%%.4f" %% (ro / ho))
print("rate_apart_kg_mwh=%%.4f" %% (rc / hc - ro / ho))
print("rate_all_kg_mwh=%%.4f" %% ((rc + ro) / (hc + ho)))
marginal = "marginal_sum_curtailment" in d.columns
if marginal:
    mc, mo = d["marginal_sum_curtailment"].sum(), d["marginal_sum_other"].sum()
    print("marginal_curtailment_kg_mwh=%%.4f" %% (mc / hc))
    print("marginal_other_kg_mwh=%%.4f" %% (mo / ho))
    print("marginal_all_kg_mwh=%%.4f" %% ((mc + mo) / (hc + ho)))
# the hours of the day with the most curtailed MWh (every curtailment hour of the period; a tie by the earlier hour)
d["mwh_all"] = d["curtailed_mwh"] + d["curtailed_mwh_not_compared"]
top = d[d["mwh_all"] > 0].sort_values(["mwh_all", "hour_of_day_pst"], ascending=[False, True]).head(3)
print("curtailed_mwh_all=%%.6f" %% d["mwh_all"].sum())
for i, k in enumerate(top["hour_of_day_pst"]):
    print("top_hour_%%d=%%d" %% (i + 1, k))
print("top_hours_mwh=%%.6f" %% top["mwh_all"].sum())
print("top_hours_share_pct=%%.6f" %% (top["mwh_all"].sum() / d["mwh_all"].sum() * 100))
th = int(top["curtailment_hours"].sum())
print("top_hours_curtailment_hours=%%d" %% th)
if th:
    print("top_hours_price_curtailment_usd_mwh=%%.4f" %% (top["price_sum_curtailment"].sum() / th))
    print("top_hours_rate_curtailment_kg_mwh=%%.4f" %% (top["rate_sum_curtailment"].sum() / th))
mw = d["mw"].iloc[0]
if pd.notna(mw) and float(mw) > 0:      # a load of a stated MW: in the curtailment hours, and in every hour compared
    mw = float(mw)
    print("mw=%%.6f" %% mw)
    print("load_curtailment_mwh=%%.3f" %% (mw * hc))
    print("load_curtailment_usd=%%.2f" %% (mw * pc))
    print("load_curtailment_t=%%.3f" %% (mw * rc / 1000))
    print("load_all_mwh=%%.3f" %% (mw * (hc + ho)))
    print("load_all_usd=%%.2f" %% (mw * (pc + po)))
    print("load_all_t=%%.3f" %% (mw * (rc + ro) / 1000))
    if marginal:
        print("load_curtailment_t_marginal=%%.3f" %% (mw * mc / 1000))
        print("load_all_t_marginal=%%.3f" %% (mw * (mc + mo) / 1000))
if "price_below_zero_hours" in d.columns:      # the hours by their day-ahead price, when the question asked about a price below zero
    nb, nbc = int(d["price_below_zero_hours"].sum()), int(d["price_below_zero_curtailment_hours"].sum())
    nbn, nbcn = int(d["price_below_zero_hours_not_compared"].sum()), int(d["price_below_zero_curtailment_hours_not_compared"].sum())
    print("price_below_zero_hours=%%d" %% nb)
    print("price_below_zero_curtailment_hours=%%d" %% nbc)
    print("price_below_zero_other_hours=%%d" %% (nb - nbc))
    print("price_below_zero_share_pct=%%.6f" %% (nb / (hc + ho) * 100))
    print("price_below_zero_share_of_curtailment_hours_pct=%%.6f" %% (nbc / hc * 100))
    print("price_below_zero_share_of_other_hours_pct=%%.6f" %% ((nb - nbc) / ho * 100))
    print("price_zero_hours=%%d" %% d["price_zero_hours"].sum())      # a price of exactly zero is not below zero
    print("price_zero_curtailment_hours=%%d" %% d["price_zero_curtailment_hours"].sum())
    print("hours_with_price_not_compared=%%d" %% (d["hours_with_price"].iloc[0] - (hc + ho)))      # a price and no CO2 rate
    print("price_below_zero_hours_not_compared=%%d" %% nbn)
    print("price_below_zero_curtailment_hours_not_compared=%%d" %% nbcn)
    print("price_below_zero_hours_with_price=%%d" %% (nb + nbn))      # over every hour of the period that holds a price
    print("price_below_zero_curtailment_hours_with_price=%%d" %% (nbc + nbcn))
    if nb:
        print("curtailment_share_of_price_below_zero_pct=%%.6f" %% (nbc / nb * 100))
if "hours_price_incomplete" in d.columns:      # the price is CAISO's real-time price (price_market): an hour is the mean of its four 15-minute values
    print("hours_price_incomplete=%%d" %% d["hours_price_incomplete"].iloc[0])      # hours with some of the four and not all: not counted
    print("hours_price_not_counted=%%d" %% (period - d["hours_with_price"].iloc[0]))      # those, and the hours with no value
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, curtailment_hours_price_co2: reproduces the card's numbers from its CSV",
        "* one row for each hour of the day, Pacific standard time (UTC-8); sums are over the hours compared",
        "* the marginal columns are in the file only when the question asked for a marginal rate; mw is empty when no load was named",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring hour_of_day_pst hours_compared curtailment_hours curtailed_mwh other_hours, replace force",
        "destring price_sum_curtailment rate_sum_curtailment price_sum_other rate_sum_other, replace force",
        "destring curtailed_mwh_other_hours curtailment_hours_not_compared curtailed_mwh_not_compared, replace force",
        "destring mw threshold_mwh at_least hours_in_period hours_with_price hours_with_rate, replace force",
        "generate double mwh_all = curtailed_mwh + curtailed_mwh_not_compared",
        "quietly summarize curtailment_hours",
        "scalar hc = r(sum)",
        "quietly summarize other_hours",
        "scalar ho = r(sum)",
        "quietly summarize price_sum_curtailment",
        "scalar pc = r(sum)",
        "quietly summarize price_sum_other",
        "scalar po = r(sum)",
        "quietly summarize rate_sum_curtailment",
        "scalar rc = r(sum)",
        "quietly summarize rate_sum_other",
        "scalar ro = r(sum)",
        'display "hours_period=" hours_in_period[1]',
        'display "hours_compared=" hc + ho',
        'display "curtailment_hours=" hc',
        'display "other_hours=" ho',
        "quietly summarize curtailed_mwh",
        'display "curtailed_mwh=" %16.6f r(sum)',
        "quietly summarize curtailment_hours_not_compared",
        'display "curtailment_hours_not_compared=" r(sum)',
        'display "share_compared_pct=" %12.6f (hc + ho) / hours_in_period[1] * 100',
        'display "share_curtailment_hours_pct=" %12.6f hc / (hc + ho) * 100',
        'display "price_curtailment_usd_mwh=" %12.4f pc / hc',
        'display "price_other_usd_mwh=" %12.4f po / ho',
        'display "price_apart_usd_mwh=" %12.4f pc / hc - po / ho',
        'display "price_all_usd_mwh=" %12.4f (pc + po) / (hc + ho)',
        'display "rate_curtailment_kg_mwh=" %12.4f rc / hc',
        'display "rate_other_kg_mwh=" %12.4f ro / ho',
        'display "rate_apart_kg_mwh=" %12.4f rc / hc - ro / ho',
        'display "rate_all_kg_mwh=" %12.4f (rc + ro) / (hc + ho)',
        "* a load of a stated MW: in the curtailment hours, and in every hour compared (missing when no load was named)",
        'display "load_curtailment_mwh=" %16.3f mw[1] * hc',
        'display "load_curtailment_usd=" %16.2f mw[1] * pc',
        'display "load_curtailment_t=" %16.3f mw[1] * rc / 1000',
        'display "load_all_mwh=" %16.3f mw[1] * (hc + ho)',
        'display "load_all_usd=" %16.2f mw[1] * (pc + po)',
        'display "load_all_t=" %16.3f mw[1] * (rc + ro) / 1000',
        "* the hours of the day with the most curtailed MWh (every curtailment hour of the period; a tie by the earlier hour)",
        "quietly summarize mwh_all",
        "scalar mwh_total = r(sum)",
        'display "curtailed_mwh_all=" %16.6f mwh_total',
        "gsort -mwh_all hour_of_day_pst",
        "list hour_of_day_pst mwh_all curtailment_hours in 1/3, noobs",
        "quietly summarize mwh_all in 1/3",
        'display "top_hours_mwh=" %16.6f r(sum)',
        'display "top_hours_share_pct=" %12.6f r(sum) / mwh_total * 100',
        "quietly summarize curtailment_hours in 1/3",
        "scalar th = r(sum)",
        "quietly summarize price_sum_curtailment in 1/3",
        'display "top_hours_price_curtailment_usd_mwh=" %12.4f r(sum) / th',
        "quietly summarize rate_sum_curtailment in 1/3",
        'display "top_hours_rate_curtailment_kg_mwh=" %12.4f r(sum) / th',
        "* the marginal rate, when the file holds its columns",
        "capture confirm variable marginal_sum_curtailment",
        ["if _rc == 0 {",
         "    destring marginal_sum_curtailment marginal_sum_other, replace force",
         "    quietly summarize marginal_sum_curtailment",
         "    scalar mc = r(sum)",
         "    quietly summarize marginal_sum_other",
         "    scalar mo = r(sum)",
         '    display "marginal_curtailment_kg_mwh=" %12.4f mc / hc',
         '    display "marginal_other_kg_mwh=" %12.4f mo / ho',
         '    display "marginal_all_kg_mwh=" %12.4f (mc + mo) / (hc + ho)',
         '    display "load_curtailment_t_marginal=" %16.3f mw[1] * mc / 1000',
         '    display "load_all_t_marginal=" %16.3f mw[1] * (mc + mo) / 1000',
         "}"],
        "* the hours by their day-ahead price, when the file holds their columns (the question asked about a price below zero)",
        "* a price of exactly zero is not below zero; the hours with a price and no CO2 rate are not compared and are counted apart",
        "capture confirm variable price_below_zero_hours",
        ["if _rc == 0 {",
         "    destring price_below_zero_hours price_below_zero_curtailment_hours price_zero_hours price_zero_curtailment_hours, replace force",
         "    destring price_below_zero_hours_not_compared price_below_zero_curtailment_hours_not_compared, replace force",
         "    quietly summarize price_below_zero_hours",
         "    scalar nb = r(sum)",
         "    quietly summarize price_below_zero_curtailment_hours",
         "    scalar nbc = r(sum)",
         "    quietly summarize price_below_zero_hours_not_compared",
         "    scalar nbn = r(sum)",
         "    quietly summarize price_below_zero_curtailment_hours_not_compared",
         "    scalar nbcn = r(sum)",
         '    display "price_below_zero_hours=" nb',
         '    display "price_below_zero_curtailment_hours=" nbc',
         '    display "price_below_zero_other_hours=" nb - nbc',
         '    display "price_below_zero_share_pct=" %12.6f nb / (hc + ho) * 100',
         '    display "curtailment_share_of_price_below_zero_pct=" %12.6f nbc / nb * 100',
         '    display "price_below_zero_share_of_curtailment_hours_pct=" %12.6f nbc / hc * 100',
         '    display "price_below_zero_share_of_other_hours_pct=" %12.6f (nb - nbc) / ho * 100',
         "    quietly summarize price_zero_hours",
         '    display "price_zero_hours=" r(sum)',
         "    quietly summarize price_zero_curtailment_hours",
         '    display "price_zero_curtailment_hours=" r(sum)',
         '    display "hours_with_price_not_compared=" hours_with_price[1] - (hc + ho)',
         '    display "price_below_zero_hours_not_compared=" nbn',
         '    display "price_below_zero_curtailment_hours_not_compared=" nbcn',
         '    display "price_below_zero_hours_with_price=" nb + nbn',
         '    display "price_below_zero_curtailment_hours_with_price=" nbc + nbcn',
         "}"],
        "* the real-time price, when the file holds its columns (the question asked for the real-time price; price_market says how an hour is formed)",
        "* the price sums above are then sums of the hours' real-time prices; an hour without all four 15-minute values is not counted",
        "capture confirm variable hours_price_incomplete",
        ["if _rc == 0 {",
         "    destring hours_price_incomplete, replace force",
         '    display "hours_price_incomplete=" hours_price_incomplete[1]',
         '    display "hours_price_not_counted=" hours_in_period[1] - hours_with_price[1]',
         "}"],
    ])


SOURCE_PATH = os.path.abspath(__file__)
