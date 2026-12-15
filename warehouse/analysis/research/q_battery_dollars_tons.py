"""Research answer: a modeled battery in ERCOT and in CAISO, one against the other or one alone: dollars and tons of CO2.

Chain 910 (session 23030, the fourth thirty's fb01, fb02, fb03 and fd05). Modeled, not measured, per MW of rated power: the
battery tab's own model (battery_stack_monthly, docs/methods/battery_stack.md), one price-taking battery at ERCOT's hub
average (HB_HUBAVG) or CAISO's SP15 hub, energy and ancillary services co-optimized hour by hour, round trip 86 percent, one
cycle a day. The dollars are the table's revenue (variable <strategy>_<N>h_revenue_total_usd_per_mw) summed over the battery
tab's last twelve months, found by the page's own rule (warehouse/derived/battery_dispatch_export.py, last_twelve); when two
grids are asked and their last twelve months differ, both are read over the latest twelve months both hold, and the card
says so. The tons are the battery tab's own figure, computed the battery tab's own way: this answer calls
warehouse/derived/battery_carbon.py (build_case, day_kg, read_intensity) for the one duration, the one strategy and the
default step asked, on the same rows of the table, so the months of the dollars and of the tons are the same and the run is
refused unless it reproduces the table's revenue month by month. In each hour the tons are the MWh discharged times the rate
less the MWh charged times the rate, the charge still stored at a day's end left out of that day; positive is CO2 avoided,
negative is CO2 added. The rate is the grid's average in each hour (carbon_intensity_hourly, intensity_demand: EIA-930's CO2
of the electricity consumed over demand; ERCO, CISO) and, when the question asks for it, EPA AVERT's marginal rate for the
hour's month and local standard hour (epa_avert_marginal_co2_hourly, the 2023 fossil fleet), given to the same dispatch over
the same days as warehouse/derived/battery_carbon_marginal.py gives it. A day on which the battery moves energy in an hour
with no rate is left out of the tons whole and named; nothing is scaled up or filled. The question names the duration (2, 4
or 8 hours; 4 when none is named) and the strategy (perfect foresight, an upper bound, or the day-ahead schedule; perfect
foresight when none is named). Not answered, by name: SPP and NYISO (a review table that is not public), another duration,
another period, another step of efficiency or cycles, a battery of a stated size, a real battery or a fleet, a forecast. An
average rate is not what a battery changes on the grid; capacity payments, the battery's costs and the effect of a fleet on
prices are not in the model.
"""

import calendar
import os
import re
import sys
import threading
import time

import pandas as pd

import ci_caution as cc
import research_marginal as rm
from research_common import HOUR_OF_DAY, ROOT, NoData, callout, do_file, fmt, header_retrieved, in_dir_of, read_table, table_line

NAME = "battery_dollars_tons"
TITLE = "A MODELED BATTERY ON TWO GRIDS: DOLLARS AND TONS OF CO2"
ASKS = ("What did a modeled 2-, 4- or 8-hour battery earn per MW in ERCOT and in CAISO over the battery tab's last twelve months (the ERW's battery "
        "revenue model), and how many tons of CO2 did its dispatch avoid or add at the grid's average rate in each hour (and, when the marginal rate "
        "is asked for, at EPA AVERT's marginal rate)?")
EXAMPLE = ("What did a modeled 4-hour battery earn per MW in ERCOT against CAISO over the last twelve months, and how many tons of CO2 did it avoid "
           "or add at the average rate?")
# five groups: a battery; a CO2 word beside it; a grid; what is asked of the CO2 (an amount or a direction); and a word that places the
# question in the battery tab's model (a duration, per MW, a rate, the months, the dispatch, the revenue). Five, because a question about
# dollars and tons in Texas also holds the four groups of battery_half_revenue_texas, which has no CO2 word in its AVOID and refused such a
# question as a place it does not cover; a battery question with no CO2 word never comes here
MATCH = [("batter",), ("co2", "carbon", " ton ", " tons", "tonne", "emission", " emit"),
         ("ercot", "texas", "caiso", "california", " spp ", "southwest power pool", " grid"),
         ("avoid", " add", " emit", "displac", "reduc", " cut", " save", "how much", "how many", " sign", "larger", "smaller", "bigger", "greater",
          " more ", " less ", "higher", "lower", "cleaner", "dirtier", " ton ", " tons", "tonne"),
         ("model", "hour", " mw ", " rate", "month", "dispatch", " earn", "revenue", "dollar", "foresight", "day-ahead", "day ahead")]
# what a battery's making, a paired plant, a home battery or a price of carbon would ask for is another question
AVOID = ("manufactur", "embodied", "lifecycle", "life cycle", "life-cycle", "supply chain", "mining", "recycl", "paired", "hybrid", "co-located",
         "colocated", "curtail", "data center", "datacenter", "flat load", "electric vehicle", "home battery", "rooftop", "allowance",
         "carbon credit", "carbon tax", "carbon price", "price of carbon", "social cost", "offset", "queue", "interconnection") + HOUR_OF_DAY
PLACES = {"ercot", "texas", "caiso", "california", "spp", "southwest power pool"}      # SPP is read here to be refused by name
COVERS = {"emission", "carbon intensit", "revenue", "earn", "price", "4-hour", "4 hour", "four-hour", "four hour", "8-hour", "8 hour"}
TAKES_QUESTION = True
ANY_YEAR = ANY_MONTH = ANY_DAY = SPANS = True      # a year, a month, a day or a span named is refused here, by name (period_not_read)
CONDITIONS_READ = (r"summers?", r"winters?", r"springs?", r"autumns?")      # refused by name too
CI_TABLE, CI_VARIABLE = "carbon_intensity_hourly", "intensity_demand"
TABLES = ["battery_stack_monthly", CI_TABLE, rm.TABLE, "ercot_as_prices", "caiso_as_prices", "iso_rtm_hub_prices", "iso_dam_hub_prices",
          "ercot_all_hub_prices_history", "iso_hub_prices_history"]
# the mixed price tables: the battery model's reader keeps one market and one hub (price_board.read_table), ERCOT's or CAISO's
READS = {"iso_rtm_hub_prices": ["CAISO", "ERCOT"], "iso_dam_hub_prices": ["CAISO", "ERCOT"], "iso_hub_prices_history": ["CAISO"]}
GRIDS = {"ercot": ("ercot:HB_HUBAVG", "ERCOT", "ERCOT's hub average (HB_HUBAVG)", "eia930:ERCO"),
         "caiso": ("caiso:TH_SP15_GEN-APND", "CAISO", "CAISO's SP15 hub (TH_SP15_GEN-APND)", "eia930:CISO")}
# the tables behind the model's dispatch, by grid and strategy (battery_stack.MARKETS, price_board.TABLES, cost_of_power.prices_of)
PRICE_TABLES = {("ercot", "foresight"): ["ercot_as_prices", "iso_rtm_hub_prices", "ercot_all_hub_prices_history"],
                ("ercot", "dayahead"): ["ercot_as_prices", "iso_dam_hub_prices", "ercot_all_hub_prices_history"],
                ("caiso", "foresight"): ["caiso_as_prices", "iso_rtm_hub_prices", "iso_hub_prices_history"],
                ("caiso", "dayahead"): ["caiso_as_prices", "iso_dam_hub_prices", "iso_hub_prices_history"]}
STRATEGIES = {"foresight": ("with perfect foresight, an upper bound", "Perfect foresight: energy at the hourly mean of the real-time price and "
                            "ancillary services at day-ahead prices, all known in advance. No operator knows them, so the dollars are an upper bound."),
              "dayahead": ("on the day-ahead schedule", "The day-ahead schedule: energy and ancillary services at day-ahead prices, no real-time "
                           "trading; it assumes every offer clears at the day-ahead price.")}
METRICS = ["revenue_total_usd_per_mw", "revenue_energy_usd_per_mw", "revenue_ancillary_usd_per_mw", "days_held", "days_in_month", "days_left_out"]
COUNT = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12,
         "eighteen": 18, "twenty four": 24, "thirty six": 36}
MONTHS = "january|february|march|april|june|july|august|september|october|november|december"
RTE_PCT, CYCLES = 86, 1      # the default step of the battery tab, the only one this answer computes
CSV_NAME = "erw_2026_research_battery_dollars_tons.csv"
REVIEW = ("the battery model is public for ERCOT and CAISO only (battery_stack_monthly); SPP and NYISO are modeled in a review table "
          "(battery_stack_review_monthly) that is not public, and no CO2 figure is computed for them")
_NARROWED = threading.Lock()      # held while the builder's lists are narrowed to the one cell asked (_model)
ROW_KEYS = ("grid", "hub", "strategy", "duration_hours", "measure", "month", "value", "unit", "days", "days_solved", "days_in_month",
            "days_left_out", "kg_discharged_per_mw", "kg_charged_per_mw", "kg_left_per_mw", "mwh_charged_per_mw", "mwh_discharged_per_mw",
            "energy_usd_per_mw", "ancillary_usd_per_mw", "table", "read")


def _q(question):
    return " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9% ]+", " ", (question or "").lower())) + " "


def _n(word):
    return int(word) if word.isdigit() else COUNT[word]


def label(month):
    return pd.Period(month, "M").strftime("%B %Y")


def read_question(question):
    """{grids, duration, strategy, usd, rates, unsaid}: what the question's words ask of this answer, or NoData naming what it does not give."""
    q = _q(question)
    if " spp " in q or " southwest power pool " in q:
        raise NoData("the question names SPP: " + REVIEW)
    grids = [g for g, ws in (("ercot", (" ercot ", " texas ")), ("caiso", (" caiso ", " california "))) if any(w in q for w in ws)]
    unsaid = []
    if not grids:
        grids = ["ercot", "caiso"]
        unsaid.append("no grid was named: both, ERCOT and CAISO")
    other = re.search(r"\b(west hub|north hub|south hub|houston hub|panhandle|hb west|hb north|hb south|hb houston|np15|zp26|load zone|lz \w+|node|nodal|"
                      r"west texas|north texas|south texas)\b", q)
    if other:
        raise NoData(f"the question names {other.group(1)}; the battery model is held at ERCOT's hub average (HB_HUBAVG) and at CAISO's SP15 hub only, "
                     "not at another hub, a zone or a node")
    # a real battery or a fleet is not the model: the answers that read fleets (battery_fleet_years, ercot_battery_month) hold what is measured
    real = re.search(r"\b(fleets?|real(?! time)|real world|actual|actually|really|existing|installed|in operation|operating batteries|batteries operating|"
                     r"all batteries|every battery|esrs?|storage resources|portfolio)\b", q)
    if not real and re.search(r"\bbatteries\b", q) and " model" not in q:
        real = re.search(r"\bbatteries\b", q)
    if real:
        raise NoData(f"the question asks about batteries that operate (its words: \"{real.group(0).strip()}\"); this answer is of a modeled battery "
                     "(the battery tab's model: one price-taking MW at the hub's price), not of a real battery or a fleet. What real batteries charged "
                     "and discharged, and the CO2 of it, is not computed here; the fleet's size by year and ERCOT's storage by month are other answers")
    if re.search(r"\b(expected|projected|projection|outlook|in the future|going forward|by 20\d\d|forecast\w*|predict\w*)\b", q):
        raise NoData("the ERW answers from what was published, not forecasts: this answer reads the last twelve months the battery tab holds and "
                     "says nothing of a year to come")
    gas = re.search(r"\b(nox|so2|sox|methane|ch4|co2e|pm2 5|particulates?|greenhouse)\b", q)
    if gas:
        raise NoData(f"the question asks for {gas.group(1)}; only CO2 is held (EIA-930's CO2 of the electricity consumed), and no other gas is computed")
    if re.search(r"\b(per ton|per tonne|a ton|a tonne|abatement|per mwh|per kwh|per kw|a mwh|a kwh|kw month|kw year)\b", q):
        raise NoData("the dollars are held in USD per MW of rated power and the tons in t of CO2 per MW, over the twelve months; no ratio of the two "
                     "(dollars per ton) and no figure per MWh or per kW is computed: the revenue is not a cost of avoiding CO2")
    size = re.search(r"\b(\d[\d ]*?) ?(mw|megawatts?|gw|gigawatts?|mwh|gwh|kw|kwh)\b", q)
    if size and not (size.group(1).replace(" ", "") == "1" and size.group(2) in ("mw", "megawatt")):
        raise NoData(f"the question names a size ({size.group(1).strip()} {size.group(2)}); the model is of one price-taking MW and its figures are per "
                     "MW of rated power. They are not scaled here to a battery of a stated size: one that large would move prices, which the model "
                     "leaves out")
    if ("round trip" in q or "roundtrip" in q or "efficien" in q) and any(int(x) != RTE_PCT for x in re.findall(r"\b(\d{2,3}) ?(?:percent|pct|%)", q)):
        raise NoData(f"this answer gives the battery tab's default step only, round trip {RTE_PCT} percent and one cycle a day; the tab holds the "
                     "other steps of efficiency, and they are not computed here")
    cyc = re.search(r"\b(half a|half|one and a half|two|three|twice|multiple|several|unlimited|more than one|0 5|1 5|2|3) (?:full )?cycles?\b", q)
    if cyc:
        raise NoData(f"the question names {cyc.group(0).strip()}; this answer gives the battery tab's default step only, round trip {RTE_PCT} percent "
                     "and one cycle a day; the tab holds the other steps of the daily cycle limit, and they are not computed here")
    words = "|".join(sorted(COUNT, key=len, reverse=True))
    durs = sorted({_n(m) for m in re.findall(rf"\b(\d+|{words}) ?(?:hours?|hrs?|h)\b", q)})
    if len(durs) > 1:
        raise NoData("two durations are named; this answer reads one battery, of 2, 4 or 8 hours")
    if durs and durs[0] not in (2, 4, 8):
        raise NoData(f"a {durs[0]}-hour battery is not modeled; the table holds 2, 4 and 8 hours")
    fore = "foresight" in q or " perfect " in q
    da = " day ahead " in q or "dayahead" in q or " dam " in q or " schedule" in q
    if fore and da:
        raise NoData("two strategies are named; this answer reads one, perfect foresight or the day-ahead schedule")
    if not durs:
        unsaid.append("no duration was named: 4 hours")
    if not (fore or da):
        unsaid.append("no strategy was named: perfect foresight, the upper bound")
    usd = any(k in q for k in (" earn", "revenue", "income", " make ", " made ", "dollar", " usd ", "money")) or "$" in (question or "")
    marginal = rm.asked(question)
    average = (not marginal) or any(k in q for k in (" average ", " both rates ", " two rates ", " each rate "))
    return {"grids": grids, "duration": durs[0] if durs else 4, "strategy": "dayahead" if da else "foresight", "usd": usd,
            "rates": (["average"] if average else []) + (["marginal"] if marginal else []), "unsaid": unsaid}


def period_not_read(question):
    """The words of the question that name a period other than the last twelve months (a year, a month, a season, another count of months,
    a figure by month or by day), or None. This answer holds one period: the battery tab's last twelve months."""
    q = _q(question)
    m = re.search(rf"\b((?:19|20)\d\d|{MONTHS}|may (?:19|20)\d\d|this month|this year|last year|past year|previous year|year to date|ytd|so far|"
                  r"calendar year|quarter|q[1-4]|weeks?|weekends?|weekdays?|yesterday|today|summers?|winters?|springs?|autumns?|last fall|this fall|"
                  r"each month|every month|by month|per month|monthly|which month|month by month|highest month|lowest month|each day|every day|"
                  r"(?<!cycle )(?<!cycles )per day|daily average|which day|since \w+|\w+ years)\b", q)      # "one cycle per day" is the model's own rule
    if m:
        return m.group(1)
    if re.search(r"\b(?:last|past|previous|latest|recent) month\b", q):
        return "one month alone"
    words = "|".join(sorted(COUNT, key=len, reverse=True))
    for n in re.findall(rf"\b(\d+|{words}) (?:whole |full |calendar |complete |consecutive )*months?\b", q):
        if _n(n) != 12:
            return f"{n} months"
    loose = re.search(r"\b(?:last|past|previous|trailing|latest|recent) (\w+) (?:whole |full |calendar |complete )*months\b", q)
    if loose and not re.fullmatch(rf"\d+|{words}", loose.group(1)):      # "the last few months": a count that cannot be read is not taken as twelve
        return f"the last {loose.group(1)} months"
    return None


def _derived():
    """The battery tab's own builder (warehouse/derived/battery_carbon.py) with the model's modules it imports. Loaded when an answer is
    computed, not when an answer is picked: the model needs scipy and pyarrow."""
    for p in (os.path.join(ROOT, "warehouse", "connectors"), os.path.join(ROOT, "warehouse", "derived")):
        if p not in sys.path:
            sys.path.insert(0, p)
    import battery_carbon as bc
    return bc


def _monthly(in_dir, grids, strat, dur):
    """The table's rows for the grids, the strategy and the duration asked, read as battery_month_revenue reads them: a row of any other entity
    (the table holds no held grid, and none would be kept) is never read."""
    entities = [GRIDS[g][0] for g in grids]
    d = read_table("battery_stack_monthly", in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at", "x_strategy", "x_duration_hours", "x_metric"],
                   keep=lambda c: c["entity"].isin(entities) & (c["x_strategy"] == strat)
                   & (c["x_duration_hours"].astype(str).str.replace(".0", "", regex=False) == str(dur)))
    if d.duplicated(["entity", "ts_utc", "x_metric"]).any():
        raise NoData("the table holds more than one row for a grid, a month and a metric; it is not read")
    return d


def _windows(bc, frame, grids, strat, dur):
    """({grid: the battery tab's last twelve months}, the months asked, the frame the model is given): by the page's own rule
    (battery_dispatch_export.last_twelve). Two grids whose last twelve months differ are read over the latest twelve both hold: the table's
    rows after the earlier grid's last month are put aside for that, and the rule is asked again."""
    def own(fr):
        out = {}
        for g in grids:
            l12 = bc.ex.last_twelve(bc.ex.months_of(fr, GRIDS[g][0], strat, dur))
            if not l12:
                raise NoData(f"the battery model holds no twelve months in a row for {GRIDS[g][1]}, {dur} hours, {strat}; no period is put together "
                             "from months apart")
            out[g] = l12
        return out
    page = own(frame)
    if len({tuple(v) for v in page.values()}) == 1:
        return page, page[grids[0]], frame
    end = min(v[-1] for v in page.values())
    cut = frame[frame["ts_utc"].str[:7] <= end]
    both = own(cut)
    if len({tuple(v) for v in both.values()}) != 1:
        raise NoData("the dollars and the tons of the grids asked cannot be read over the same twelve months ("
                     + "; ".join(f"{GRIDS[g][1]} {label(v[0])} to {label(v[-1])}" for g, v in both.items())
                     + "), and unlike periods are not set side by side; each grid can be asked alone")
    return page, both[grids[0]], cut


def _model(bc, grid, strat, dur, frame, in_dir, rates, log):
    """{rate: the builder's case for the one duration and the default step}: battery_carbon.build_case, prepared as its own main prepares
    it. build_case takes no duration and no step: it reads the lists battery_stack.DURATIONS, battery_scenario_steps.RTE_STEPS and
    CYCLE_STEPS when it is called, so they are narrowed to the one cell asked for the length of the call and put back after it (the
    way battery_scenario_steps.solve sets battery_stack.structure, and battery_carbon_marginal sets battery_carbon.read_intensity).
    The dispatch, the carbon rule and the check against battery_stack_monthly are the builder's own, unchanged."""
    bs, st, ip, pb = bc.bs, bc.st, bc.ip, bc.pb
    m = bs.MARKETS[grid]
    need = [bs.NAME, m["as_table"], pb.TABLES[(grid, bs.STRATEGIES[strat])][0], bc.CI_TABLE]
    missing = sorted({t for t in need if not os.path.exists(os.path.join(in_dir, t + ".csv"))})
    if missing:
        raise NoData("the battery's hours are computed from tables that are not on this machine: " + ", ".join(missing))
    out = {}
    _NARROWED.acquire()      # one narrowed call at a time in a process: a second thread would otherwise read or put back the first one's lists
    held = (ip.OUT_DIR, bs.DURATIONS, st.RTE_STEPS, st.CYCLE_STEPS)
    ip.OUT_DIR, bs.DURATIONS, st.RTE_STEPS, st.CYCLE_STEPS = in_dir, [dur], [bs.RTE], [float(CYCLES)]
    try:
        reserve = bs.as_prices(m["as_table"], m["products"])
        energy, src = bs.energy_prices(grid, bs.STRATEGIES[strat], log)
        if "not on this machine" in src:
            raise NoData(f"the battery's hours cannot be computed on this machine: {src}")
        for rate in rates:
            if rate == "average":
                ci = bc.read_intensity(in_dir, bc.BA[grid])
            else:      # the builder is given the other reader, as battery_carbon_marginal.py gives it: the same hours, the marginal rate
                import battery_carbon_marginal as bcm
                bcm._state["mer_dir"] = in_dir
                ci = bcm.read_marginal(in_dir, bc.BA[grid])
            try:
                got, _hours = bc.build_case(grid, strat, energy, reserve, frame, ci, log)
            except RuntimeError as exc:      # the default cell is not the table's: the dispatch would not be the page's, so no tons
                behind = "; ".join(f"{t} read {header_retrieved(t, in_dir) or 'on a day its header does not state'}"
                                   for t in PRICE_TABLES[(grid, strat)] if os.path.exists(os.path.join(in_dir, t + ".csv")))
                raise NoData(f"the battery model run on this machine's tables does not reproduce battery_stack_monthly month by month ({exc}); "
                             "no CO2 figure is given from a dispatch that is not the table's. The price tables behind the model on this machine: "
                             f"{behind}; a price table older than the monthly table's last month gives this") from None
            if dur not in got:
                raise NoData(f"the builder returned no case for {GRIDS[grid][1]}, {dur} hours, {strat}")
            out[rate] = got[dur]
    finally:
        ip.OUT_DIR, bs.DURATIONS, st.RTE_STEPS, st.CYCLE_STEPS = held
        _NARROWED.release()
    return out


def _rate_reads(bc, in_dir, grids, months):
    """{(grid, month): the newest retrieved_at of the grid's hourly rates in the local month}: the read day of the tons' rows."""
    spans = {}
    for g in grids:
        tz = bc.pb.TZ[g]
        for mo in months:
            a = pd.Timestamp(mo + "-01").tz_localize(tz)
            b = (pd.Timestamp(mo + "-01") + pd.offsets.MonthBegin(1)).tz_localize(tz)
            spans[(g, mo)] = (a.tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ"), b.tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ"))
    lo, hi = min(a for a, _ in spans.values()), max(b for _, b in spans.values())
    bas = [GRIDS[g][3] for g in grids]
    d = read_table(CI_TABLE, in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                   keep=lambda c: c["entity"].isin(bas) & (c["variable"] == CI_VARIABLE) & (c["value"] != "") & (c["ts_utc"] >= lo) & (c["ts_utc"] < hi))
    out = {}
    for (g, mo), (a, b) in spans.items():
        x = d[(d["entity"] == GRIDS[g][3]) & (d["ts_utc"] >= a) & (d["ts_utc"] < b)]
        out[(g, mo)] = x["retrieved_at"].max() if len(x) else ""
    return out


def _row(**kw):
    return {k: kw.get(k) for k in ROW_KEYS}


def compute(in_dir=None, question=None):
    t0 = time.time()
    asked = read_question(question)
    grids, dur, strat, rates = asked["grids"], asked["duration"], asked["strategy"], asked["rates"]
    in_dir = os.path.abspath(in_dir_of(in_dir))
    period = period_not_read(question)
    frame = _monthly(in_dir, grids, strat, dur)
    if frame.empty:
        raise NoData(f"no rows of the battery revenue model for {', '.join(GRIDS[g][1] for g in grids)}, {dur} hours, {strat}")
    if period is None and "marginal" in rates:      # before the model and any large table: a machine without EPA's table refuses at once, by name
        for g in grids:
            rm.profile(GRIDS[g][1], in_dir)
    bc = _derived()
    if period is not None:      # refused by name, with the months that are held
        try:
            page, _months, _cut = _windows(bc, frame, grids, strat, dur)
            holds = ". Today those are " + "; ".join(f"{label(v[0])} to {label(v[-1])} for {GRIDS[g][1]}" for g, v in page.items())
        except NoData:
            holds = ""
        raise NoData(f"the question names a period this answer does not read ({period}); it reads one period only, the battery tab's last twelve "
                     f"months, because the battery's CO2 is computed for those months and no other{holds}")
    page, months, cut = _windows(bc, frame, grids, strat, dur)
    by = {}
    for e, ts, metric, v, got in zip(cut["entity"], cut["ts_utc"], cut["x_metric"], cut["value"], cut["retrieved_at"]):
        if metric in METRICS:
            by.setdefault((e, ts[:7]), {})[metric] = (float(v), got)
    log_lines = []
    cases, seconds = {}, {}
    for g in grids:
        t1 = time.time()
        cases[g] = _model(bc, g, strat, dur, cut, in_dir, rates, log_lines.append)
        seconds[g] = round(time.time() - t1, 1)
    t1 = time.time()
    reads = _rate_reads(bc, in_dir, grids, months)
    seconds["read days of the rates"] = round(time.time() - t1, 1)
    key = bc.st.cell_key(bc.bs.RTE, float(CYCLES))
    rows = []
    for g in grids:
        entity, name, _hub_words, _ba = GRIDS[g]
        first = cases[g][rates[0]]
        if first["months"] != months:
            raise NoData(f"the months of the dollars ({label(months[0])} to {label(months[-1])}) and of the tons ({label(first['months'][0])} to "
                         f"{label(first['months'][-1])}) are not the same for {name}; unlike periods are not set side by side")
        for i, mo in enumerate(months):
            b = by.get((entity, mo), {})
            if "revenue_total_usd_per_mw" not in b or abs(b["revenue_total_usd_per_mw"][0] - first["table"][i]) > 0.00006:
                raise NoData(f"the dollars read from battery_stack_monthly for {name}, {label(mo)}, are not the month the model was checked against; "
                             "no card is written from two readings that differ")
            dim = calendar.monthrange(int(mo[:4]), int(mo[5:7]))[1]
            rows.append(_row(grid=name, hub=entity.split(":", 1)[1], strategy=strat, duration_hours=dur, measure="usd", month=mo,
                             value=b["revenue_total_usd_per_mw"][0], unit="USD per MW of rated power in the month, energy and ancillary services",
                             days=int(b["days_held"][0]) if "days_held" in b else first["days"][i], days_solved=first["days"][i], days_in_month=dim,
                             energy_usd_per_mw=b["revenue_energy_usd_per_mw"][0] if "revenue_energy_usd_per_mw" in b else None,
                             ancillary_usd_per_mw=b["revenue_ancillary_usd_per_mw"][0] if "revenue_ancillary_usd_per_mw" in b else None,
                             table="battery_stack_monthly", read=max(v[1] for v in b.values())))
        for rate in rates:
            case = cases[g][rate]
            cl, s = case["cells"][key], case["summary"][key]
            if case["months"] != months or s["t_avoided_per_mw"] is None:
                raise NoData(f"the builder gave no CO2 figure for {name} over {label(months[0])} to {label(months[-1])}")
            out_days = s["days_out_list"]
            mread = rm.profile(name, in_dir)[1] if rate == "marginal" else ""
            for i, mo in enumerate(months):
                kd, kc, kl = cl["kg_discharged"][i], cl["kg_charged"][i], cl["kg_left"][i]
                rows.append(_row(grid=name, hub=entity.split(":", 1)[1], strategy=strat, duration_hours=dur, measure="co2_" + rate, month=mo,
                                 value=round((kd - kc + kl) / 1000, 7),
                                 unit=("t CO2 per MW of rated power in the month, avoided (+) or added (-), at "
                                       + ("the grid's average rate in each hour" if rate == "average" else "EPA AVERT's marginal rate for the hour")),
                                 days=int(cl["days_carbon"][i]), days_solved=case["days"][i], days_in_month=calendar.monthrange(int(mo[:4]), int(mo[5:7]))[1],
                                 days_left_out=" ".join(x for x in out_days if x[:7] == mo), kg_discharged_per_mw=kd, kg_charged_per_mw=kc,
                                 kg_left_per_mw=kl, mwh_charged_per_mw=cl["charged"][i], mwh_discharged_per_mw=cl["discharged"][i],
                                 table=CI_TABLE if rate == "average" else rm.TABLE, read=reads[(g, mo)] if rate == "average" else mread))
            # the rows' sum is the builder's own figure: the months it returns are rounded to a tenth of a gram, the figure to a tenth of a kg
            mine = sum(r["value"] for r in rows if r["grid"] == name and r["measure"] == "co2_" + rate)
            if abs(mine - s["t_avoided_per_mw"]) > 0.00011:
                raise NoData(f"the months' tons for {name} sum to {mine:.4f} and the builder's own figure is {s['t_avoided_per_mw']}; no card is written "
                             "from figures that differ")
    # the price tables behind the dispatch: those of the grids and the strategy asked that are on the machine (the model reads CAISO's hub
    # history when it is there, cost_of_power.prices_of, and the rolling table alone when it is not)
    # carbon_intensity_hourly is read at either rate: the marginal rate is given only in the hours the average is held, so the days are its days
    used = (["battery_stack_monthly", CI_TABLE] + ([rm.TABLE] if "marginal" in rates else [])
            + [t for t in TABLES if any(t in PRICE_TABLES[(g, strat)] for g in grids) and os.path.exists(os.path.join(in_dir, t + ".csv"))])
    lines = [table_line(t, in_dir) for t in used]
    names = [GRIDS[g][1] for g in grids]
    lines[0]["publisher"] = f"{'; '.join(names)} (prices; the revenue is modeled by the ERW)"
    for x in lines:
        if x["table"] == CI_TABLE:
            x["publisher"] = "EIA (EIA-930; the battery's hours are modeled by the ERW)"
    moved = [g for g in grids if page[g] != months]
    rate_words = {("average",): "at the grid's average rate in each hour", ("marginal",): "at EPA AVERT's marginal rate",
                  ("average", "marginal"): "at the grid's average rate in each hour and at EPA AVERT's marginal rate"}[tuple(rates)]
    hubs = " and at ".join(GRIDS[g][2] for g in grids)
    said = (" (" + "; ".join(asked["unsaid"]) + ")") if asked["unsaid"] else ""
    asks = ((f"What did a modeled {dur}-hour battery earn per MW of rated power at {hubs}, {STRATEGIES[strat][0]}, over the twelve months from "
             f"{label(months[0])} to {label(months[-1])}, and how many tons of CO2 did its modeled dispatch avoid or add {rate_words}?") if asked["usd"] else
            (f"How many tons of CO2 per MW of rated power did the modeled dispatch of a {dur}-hour battery at {hubs}, {STRATEGIES[strat][0]}, avoid or "
             f"add {rate_words}, over the twelve months from {label(months[0])} to {label(months[-1])}?")) + said
    asks += "".join(f" ({GRIDS[g][1]}'s own last twelve months on the battery tab are {label(page[g][0])} to {label(page[g][-1])}; set against "
                    "another grid it is read over the latest twelve months both hold.)" for g in moved)
    seconds["all"] = round(time.time() - t0, 1)
    return rows, {"tables": lines, "asks": asks, "grids": names, "hub_words": {GRIDS[g][1]: GRIDS[g][2] for g in grids}, "strategy": strat,
                  "duration": dur, "usd": asked["usd"], "rates": rates, "unsaid": asked["unsaid"], "months": months,
                  "page_months": {GRIDS[g][1]: page[g] for g in grids}, "moved": [GRIDS[g][1] for g in moved],
                  "model_log": [str(x).strip() for x in log_lines], "seconds": seconds}


def numbers(rows):
    grids = sorted({r["grid"] for r in rows})
    months = sorted({r["month"] for r in rows})
    n = {"grids": len(grids), "months": len(months), "first_month": months[0], "last_month": months[-1],
         "duration_hours": int(rows[0]["duration_hours"]), "strategy": rows[0]["strategy"]}
    usd, t, tm = {}, {}, {}
    for g in grids:
        k = g.lower()
        u = [r for r in rows if r["grid"] == g and r["measure"] == "usd"]
        usd[g] = n[k + "_usd_per_mw"] = round(sum(float(r["value"]) for r in u), 4)
        n[k + "_usd_energy_per_mw"] = round(sum(float(r["energy_usd_per_mw"] or 0) for r in u), 4)
        n[k + "_usd_ancillary_per_mw"] = round(sum(float(r["ancillary_usd_per_mw"] or 0) for r in u), 4)
        n[k + "_days_held"] = sum(int(r["days"]) for r in u)
        n[k + "_days_in_months"] = sum(int(r["days_in_month"]) for r in u)
        counted = False
        for measure, tag, keep in (("co2_average", "", t), ("co2_marginal", "_marginal", tm)):
            c = [r for r in rows if r["grid"] == g and r["measure"] == measure]
            if not c:
                continue
            kd, kc, kl = (sum(float(r[f]) for r in c) for f in ("kg_discharged_per_mw", "kg_charged_per_mw", "kg_left_per_mw"))
            keep[g] = n[f"{k}_t_avoided{tag}_per_mw"] = round((kd - kc + kl) / 1000, 4)      # positive: avoided; negative: added
            n[f"{k}_t_discharged{tag}_per_mw"] = round(kd / 1000, 4)
            n[f"{k}_t_charged{tag}_per_mw"] = round(kc / 1000, 4)
            n[f"{k}_t_left{tag}_per_mw"] = round(kl / 1000, 4)
            if not counted:      # the days and the energy are the dispatch's, the same at either rate
                counted = True
                n[k + "_days_carbon"] = sum(int(r["days"]) for r in c)
                n[k + "_days_solved"] = sum(int(r["days_solved"]) for r in c)
                n[k + "_days_out"] = n[k + "_days_solved"] - n[k + "_days_carbon"]
                n[k + "_mwh_charged_per_mw"] = round(sum(float(r["mwh_charged_per_mw"]) for r in c), 4)
                n[k + "_mwh_discharged_per_mw"] = round(sum(float(r["mwh_discharged_per_mw"]) for r in c), 4)
        if g in t and g in tm:
            n[k + "_t_marginal_less_average_per_mw"] = round(tm[g] - t[g], 4)
    if len(grids) > 1:
        n["highest_usd_grid"], n["lowest_usd_grid"] = max(usd, key=usd.get), min(usd, key=usd.get)
        n["usd_apart_per_mw"] = round(max(usd.values()) - min(usd.values()), 4)
        for keep, tag in ((t, ""), (tm, "_marginal")):
            if len(keep) > 1:
                n[f"highest_t{tag}_grid"], n[f"lowest_t{tag}_grid"] = max(keep, key=keep.get), min(keep, key=keep.get)
                n[f"t_apart{tag}_per_mw"] = round(max(keep.values()) - min(keep.values()), 4)
    return n


def _tons(v, rate):
    """The sign kept as it falls and said in words, the rate always attached."""
    at = "at the grid's average rate" if rate == "average" else "at EPA AVERT's marginal rate"
    if v > 0:
        return f"avoided {fmt(v, 1)} t of CO2 {at}"
    if v < 0:
        return f"added {fmt(-v, 1)} t of CO2 {at}"
    return f"neither avoided nor added CO2 {at} (0.0 t)"


def _list(parts):
    parts = [x for x in parts if x]
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]


def card(rows, meta, n):
    grids, rates, dur, strat = meta["grids"], meta["rates"], meta["duration"], meta["strategy"]
    months = meta["months"]
    tag = {"average": "", "marginal": "_marginal"}

    def tons(g, rate):
        return n[f"{g.lower()}_t_avoided{tag[rate]}_per_mw"]

    def part(g, with_usd):
        k = g.lower()
        said = [f"it earned USD {fmt(n[k + '_usd_per_mw'], 0)}"] if with_usd else []
        said += [("its modeled dispatch " if i == 0 else "") + _tons(tons(g, r), r) for i, r in enumerate(rates)]
        return f"in {g} " + _list(said)
    lead = (f"A modeled {dur}-hour battery, per MW of rated power, {STRATEGIES[strat][0]}, over the twelve months from {label(months[0])} to "
            f"{label(months[-1])}: ")
    sub = lead + "; ".join(part(g, meta["usd"]) for g in grids)
    why = ("Modeled, not measured: the battery tab's own model (battery_stack_monthly; docs/methods/battery_stack.md) and its own CO2 figure "
           "(warehouse/derived/battery_carbon.py, called for this one case; docs/methods/battery_carbon.md), per MW of rated power. One price-taking "
           f"battery at {' and at '.join(meta['hub_words'][g] for g in grids)}, energy and ancillary services co-optimized hour by hour, round trip "
           f"{RTE_PCT} percent (so charging cost and losses are in it), each local day from empty, at most one full cycle a day, reserves paid their "
           f"capacity price and never deployed. {STRATEGIES[strat][1]} ")
    why += ("The dollars are the table's revenue (variable " + f"{strat}_{dur}h_revenue_total_usd_per_mw" + "), energy and ancillary services as the "
            "table gives them, summed over the twelve months: "
            + "; ".join(f"{g} USD {fmt(n[g.lower() + '_usd_per_mw'], 0)} per MW (energy {fmt(n[g.lower() + '_usd_energy_per_mw'], 0)}, ancillary "
                        f"services {fmt(n[g.lower() + '_usd_ancillary_per_mw'], 0)})" for g in grids) + ". ")
    why += (f"The months of the dollars and of the tons are the same twelve, {label(months[0])} to {label(months[-1])}: the tons are computed on the "
            "rows the dollars are read from, and the run is refused unless it reproduces the table's revenue month by month. ")
    for g in meta.get("moved", []):
        own = meta["page_months"][g]
        why += (f"{g}'s own last twelve months on the battery tab are {label(own[0])} to {label(own[-1])}; set against another grid it is read here "
                "over the latest twelve months both grids hold, so its figures are not the tab's own for that grid. ")
    for g in grids:
        k = g.lower()
        short = [r for r in rows if r["grid"] == g and r["measure"] == "usd" and int(r["days"]) < int(r["days_in_month"])]
        outs = [d for r in rows if r["grid"] == g and r["measure"] == "co2_" + rates[0] for d in str(r["days_left_out"] or "").split()]
        why += (f"{g}: the model solved {fmt(n[k + '_days_held'], 0)} of the {fmt(n[k + '_days_in_months'], 0)} days"
                + (" (" + "; ".join(f"{label(r['month'])} is held for {int(r['days'])} of its {int(r['days_in_month'])} days" for r in short)
                   + "; a month's revenue is the sum over its solved days and is not scaled up)" if short else "")
                + f", and the tons run over {fmt(n[k + '_days_carbon'], 0)} of the {fmt(n[k + '_days_solved'], 0)} solved days")
        if outs:
            why += (f": on {len(outs)} days ({', '.join(outs[:6])}{', and ' + str(len(outs) - 6) + ' more, each named in the CSV' if len(outs) > 6 else ''}) "
                    "the battery charges or discharges in an hour for which carbon_intensity_hourly holds no rate, and such a day is left out of the "
                    "tons whole, its charge and its discharge together; nothing is scaled up for it, so the tons rest on fewer days than the dollars")
        why += (f". Over the days counted it charged {fmt(n[k + '_mwh_charged_per_mw'], 0)} MWh per MW and discharged "
                f"{fmt(n[k + '_mwh_discharged_per_mw'], 0)} MWh per MW")
        for r in rates:
            why += (f"; {'at the average rate' if r == 'average' else 'at the marginal rate'} the charging carried "
                    f"{fmt(n[f'{k}_t_charged{tag[r]}_per_mw'], 1)} t and the discharging {fmt(n[f'{k}_t_discharged{tag[r]}_per_mw'], 1)} t "
                    f"({fmt(n[f'{k}_t_left{tag[r]}_per_mw'], 1)} t of charge still stored at a day's end is left out of that day)")
        why += ". "
    why += ("In each hour the tons are the MWh discharged times the rate less the MWh charged times the rate; a positive sum is CO2 avoided and a "
            "negative sum is CO2 added, at the rate named and no other. ")
    if "average" in rates:
        why += ("The average rate is EIA-930's CO2 of the electricity consumed over demand in the balancing authority in each hour "
                "(carbon_intensity_hourly, intensity_demand; "
                + ", ".join(f"{GRIDS[g.lower()][3].split(':')[1]} for {g}" for g in grids) + "). An average rate is not what a battery changes on the "
                "grid: charging and discharging move the plants at the margin, so these tons are the grid's average MWh in the hours the battery "
                "moved, not the change in emissions it causes. ")
        if cc.applies(grids):      # session 23047 (find C910-F9): CAISO's tons at the average rate are read from a rate under a caution
            sub += ". " + cc.SHORT
            why += cc.caution(months[0], months[-1])
    if "marginal" in rates:
        why += (f"The marginal rate of an hour is {rm.WORDS}, given to the same dispatch over the same days (warehouse/derived/battery_carbon_marginal.py). "
                f"{rm.CAVEAT} ")
        if "average" in rates:
            why += ("The marginal figure less the average figure: "
                    + "; ".join(f"{g} {fmt(n[g.lower() + '_t_marginal_less_average_per_mw'], 1)} t per MW" for g in grids) + ". ")
    if len(grids) > 1:
        why += (f"Between the grids: the dollars are USD {fmt(n['usd_apart_per_mw'], 0)} per MW apart ({n['highest_usd_grid']} the higher)"
                + "".join(f"; the tons {'at the average rate' if r == 'average' else 'at the marginal rate'} are "
                          f"{fmt(n['t_apart' + tag[r] + '_per_mw'], 1)} t per MW apart ({n['highest_t' + tag[r] + '_grid']} the higher)" for r in rates)
                + ". A difference is a difference: neither figure says which grid a battery belongs on. ")
    if meta["unsaid"]:
        why += "; ".join(meta["unsaid"]).capitalize() + ". "
    why += ("Left out: capacity or resource adequacy payments, the battery's capital and operating costs, degradation and outages, the battery's own "
            "node (the hub's price is used), the effect of a fleet of batteries on prices and on the grid's emissions, and every step of efficiency "
            "and cycles but the default. SPP and NYISO are modeled in a review table that is not public and are not read.")
    series = []
    for g in grids:
        for r in rates:
            vals = {x["month"]: x["value"] for x in rows if x["grid"] == g and x["measure"] == "co2_" + r}
            series.append({"name": f"{g}, t of CO2 per MW avoided (+) or added (-) at the {'average' if r == 'average' else 'marginal'} rate",
                           "type": "bar", "unit": "t/MW", "values": [round(float(vals[m]), 2) for m in months]})
    chart = {"kind": "bars_free", "x": months, "x_label": f"Month, modeled {dur}-hour battery {STRATEGIES[strat][0]}", "series": series,
             "y_left_label": "t of CO2 per MW in the month", "decimals": 2}
    outs = []
    first = rates[0]
    at = "the grid's average rate" if first == "average" else "EPA AVERT's marginal rate"

    def signed(g, rate):
        v = tons(g, rate)
        return f"{fmt(abs(v), 1)} t {'avoided' if v > 0 else 'added' if v < 0 else 'neither avoided nor added'}"
    if len(grids) > 1:
        a, b = grids[0], grids[1]
        outs.append(callout("Modeled revenue over the twelve months", a, f"USD {fmt(n[a.lower() + '_usd_per_mw'], 0)}", b,
                            f"USD {fmt(n[b.lower() + '_usd_per_mw'], 0)}", "per MW"))
        for r in rates:
            outs.append(callout("Modeled CO2 at " + ("the grid's average rate" if r == "average" else "EPA AVERT's marginal rate"), a, signed(a, r), b,
                                signed(b, r), "per MW"))
    else:
        g = grids[0]
        outs.append(callout(f"A modeled {dur}-hour battery, {g}, twelve months", "revenue", f"USD {fmt(n[g.lower() + '_usd_per_mw'], 0)}",
                            "CO2 at " + at, signed(g, first), "per MW"))
        if len(rates) > 1:
            outs.append(callout("Modeled CO2 at each rate", "the grid's average rate", signed(g, "average"), "EPA AVERT's marginal rate",
                                signed(g, "marginal"), "per MW"))
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart, "callouts": outs}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, battery_dollars_tons). Python 3, pandas.

One row a grid, a measure and a month. measure usd: value is the model's revenue, USD per MW. measure co2_average and co2_marginal: the
battery's kg of CO2 discharged, charged and left stored at each day's end, per MW; t avoided = (discharged - charged + left) / 1000,
positive avoided, negative added.
"""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "@CSV@"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, dtype={"month": str})
months = sorted(d["month"].unique())
print("grids=%d" % d["grid"].nunique())
print("months=%d" % len(months))
print("first_month=%s" % months[0])
print("last_month=%s" % months[-1])
print("duration_hours=%d" % d["duration_hours"].iloc[0])
print("strategy=%s" % d["strategy"].iloc[0])
usd, t, tm = {}, {}, {}
for g in sorted(d["grid"].unique()):
    x = d[d["grid"] == g]
    k = g.lower()
    u = x[x["measure"] == "usd"]
    usd[g] = u["value"].sum()
    print("%s_usd_per_mw=%.4f" % (k, usd[g]))
    print("%s_usd_energy_per_mw=%.4f" % (k, u["energy_usd_per_mw"].fillna(0).sum()))
    print("%s_usd_ancillary_per_mw=%.4f" % (k, u["ancillary_usd_per_mw"].fillna(0).sum()))
    print("%s_days_held=%d" % (k, u["days"].sum()))
    print("%s_days_in_months=%d" % (k, u["days_in_month"].sum()))
    counted = False
    for measure, tag, keep in (("co2_average", "", t), ("co2_marginal", "_marginal", tm)):
        c = x[x["measure"] == measure]
        if not len(c):
            continue
        kd, kc, kl = c["kg_discharged_per_mw"].sum(), c["kg_charged_per_mw"].sum(), c["kg_left_per_mw"].sum()
        keep[g] = (kd - kc + kl) / 1000
        print("%s_t_avoided%s_per_mw=%.4f" % (k, tag, keep[g]))
        print("%s_t_discharged%s_per_mw=%.4f" % (k, tag, kd / 1000))
        print("%s_t_charged%s_per_mw=%.4f" % (k, tag, kc / 1000))
        print("%s_t_left%s_per_mw=%.4f" % (k, tag, kl / 1000))
        if not counted:
            counted = True
            print("%s_days_carbon=%d" % (k, c["days"].sum()))
            print("%s_days_solved=%d" % (k, c["days_solved"].sum()))
            print("%s_days_out=%d" % (k, c["days_solved"].sum() - c["days"].sum()))
            print("%s_mwh_charged_per_mw=%.4f" % (k, c["mwh_charged_per_mw"].sum()))
            print("%s_mwh_discharged_per_mw=%.4f" % (k, c["mwh_discharged_per_mw"].sum()))
    if g in t and g in tm:
        print("%s_t_marginal_less_average_per_mw=%.4f" % (k, round(tm[g], 4) - round(t[g], 4)))
if len(usd) > 1:
    usd = {g: round(v, 4) for g, v in usd.items()}
    print("highest_usd_grid=%s" % max(usd, key=usd.get))
    print("lowest_usd_grid=%s" % min(usd, key=usd.get))
    print("usd_apart_per_mw=%.4f" % (max(usd.values()) - min(usd.values())))
    for keep, tag in ((t, ""), (tm, "_marginal")):
        if len(keep) > 1:
            keep = {g: round(v, 4) for g, v in keep.items()}
            print("highest_t%s_grid=%s" % (tag, max(keep, key=keep.get)))
            print("lowest_t%s_grid=%s" % (tag, min(keep, key=keep.get)))
            print("t_apart%s_per_mw=%.4f" % (tag, max(keep.values()) - min(keep.values())))
'''.replace("@CSV@", CSV_NAME)


def stata(nhead):
    return do_file([
        "* ERW Research, battery_dollars_tons: reproduces the card's numbers from its CSV",
        "* measure usd: value is the model's revenue, USD per MW; measure co2_average and co2_marginal: kg of CO2 discharged, charged and left",
        "* t avoided = (discharged - charged + left) / 1000: positive avoided, negative added; a rate the question did not ask for prints as missing",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring duration_hours value days days_solved days_in_month kg_discharged_per_mw kg_charged_per_mw kg_left_per_mw mwh_charged_per_mw mwh_discharged_per_mw energy_usd_per_mw ancillary_usd_per_mw, replace force",
        'gen double usd = value if measure == "usd"',
        'gen double days_held = days if measure == "usd"',
        'gen double days_in_months = days_in_month if measure == "usd"',
        'gen double t_average = (kg_discharged_per_mw - kg_charged_per_mw + kg_left_per_mw) / 1000 if measure == "co2_average"',
        'gen double t_marginal = (kg_discharged_per_mw - kg_charged_per_mw + kg_left_per_mw) / 1000 if measure == "co2_marginal"',
        'gen double days_carbon = days if measure == "co2_average"',
        'replace days_carbon = days if measure == "co2_marginal" & days_carbon == .',
        "bysort grid month (measure): gen byte first_co2 = measure != \"usd\" & (_n == 1 | measure[_n - 1] == \"usd\")",
        "replace days_carbon = . if first_co2 == 0",
        "gen double solved = days_solved if first_co2 == 1",
        "collapse (sum) usd days_held days_in_months t_average t_marginal days_carbon solved (count) n_avg = t_average n_mar = t_marginal, by(grid)",
        "replace t_average = . if n_avg == 0",
        "replace t_marginal = . if n_mar == 0",
        "gen double days_out = solved - days_carbon",
        "gen double t_marginal_less_average = t_marginal - t_average",
        "format usd %15.4f",
        "format t_average t_marginal t_marginal_less_average %12.4f",
        "list grid usd days_held days_in_months t_average t_marginal t_marginal_less_average days_carbon solved days_out, noobs",
        "quietly summarize usd",
        'display "usd_apart_per_mw=" %15.4f r(max) - r(min)',
        "quietly summarize t_average",
        'display "t_apart_per_mw=" %12.4f r(max) - r(min)',
        "quietly summarize t_marginal",
        'display "t_apart_marginal_per_mw=" %12.4f r(max) - r(min)',
    ])


SOURCE_PATH = os.path.abspath(__file__)
