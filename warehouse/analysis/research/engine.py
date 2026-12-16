#!/usr/bin/env python3
"""Research: a typed question answered from the warehouse, end to end (chain 825, part B).

Energy Research Warehouse (ERW).

    python warehouse/analysis/research/engine.py "How far has the evening premium in Texas fallen as batteries were added?"
    python warehouse/analysis/research/engine.py "..." --in-dir C:/Users/Shared/Documents/erw/warehouse/output --out-dir runs/x

The engine reads the question's words and picks the one answer module whose every group of words the question holds
(research_common.py says what a module declares). The module reads its tables and computes its rows; the card's sentence, chart
and figures are written from those rows; the rows go out as a CSV whose header names each table, its publisher, its
license and its read date, beside a Python file and a Stata do-file that print the card's numbers again from the CSV.
The engine runs the Python file and writes on the card whether every number matched; Stata is run when it is on the
machine, and the card says "not run here" when it is not.

A question no module answers, or one that asks for a grid the ERW holds only under a license it does not have, gets a
refusal card: what the warehouse holds that comes nearest, and what it does not hold. No model is called; nothing is
estimated or filled in.

Chain 910 (session 23014), side by side: a question that sets one of an answer's entities against another ("at ERCOT's
West hub, against the North hub") is asked once a side through the same path and given one card, with every side's
numbers under the side's prefix, the one difference (sides_apart) on the number the answer names, and one CSV, one
Python file and one do-file for all sides. A side that is refused refuses the whole. Only an answer that declares SIDES
and SIDE_NUMBER can be set side by side; any other question takes the path it took before.
"""

import argparse
import csv
import datetime as dt
import hashlib
import importlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import research_common as common  # noqa: E402

MODULES = [m for m in ("q_premium_batteries", "q_battery_half_revenue", "q_curtailment_rise", "q_large_loads_texas", "q_flat_load_spread",
                                   "q_gas_storage", "q_crude_states", "q_nuclear_outages", "q_carb_allowance", "q_datacenter_construction",
                                   "q_crude_stocks", "q_retail_fuel", "q_crude_imports", "q_generation_mix", "q_retail_power", "q_spot_price", "q_lng_exports", "q_peak_demand", "q_battery_capacity", "q_capacity_by_technology", "q_hub_price_year", "q_wind_solar_month", "q_interchange_year", "q_interconnection_time", "q_ercot_battery_month", "q_reserve_margin", "q_wind_solar_share", "q_ercot_hub_price", "q_spp_hub_year", "q_queue_mw", "q_curtailment_year", "q_nuclear_outage_day", "q_premium_years", "q_grid_notices", "q_battery_states", "q_crude_states_year", "q_nuclear_reactors_day",   # chain 840, part D2: the twenty's weakest subject, oil
                                   # chain 910 (14 December 2026): the thirty decision questions (thirty_c910.json); a name with no file is skipped
                                   "q_flat_load_dollars_tons", "q_battery_month_revenue", "q_ercot_as_price_year", "q_queue_outcomes",
                                   "q_caiso_curtailment_hours", "q_battery_fleet_years", "q_battery_spread_hubs", "q_spot_price_years",
                                   "q_premium_years_count", "q_interconnection_time_grids",
                                   # chain 910 (session 23015): the thirty's i03, a queue's MW by fuel as shares
                                   "q_queue_fuel_shares",
                                   # chain 910 (session 23022): the second thirty's d08, batteries by county
                                   "q_battery_counties",
                                   # chain 910 (session 23025): the third thirty's x07, a technology's capacity by state
                                   "q_capacity_states",
                                   # chain 910 (sessions 23028 to 23030): tons of CO2 beside dollars: connection waits by state and county;
                                   # CAISO's curtailment hours with their price and CO2 rate; a modeled battery's dollars and tons, grid against grid
                                   "q_interconnection_time_states", "q_curtailment_hours_price_co2", "q_battery_dollars_tons",
                                   "q_grid_co2_rate",      # session 23031: a grid's kg of CO2 per MWh, one grid against another
                                   # session 23037 (the fourth thirty's fc08): the waits public filings state for a large load, by grid
                                   "q_large_load_waits_stated",
                                   # session 23055 (the seventh thirty's ia03): the days a grid curtailed wind or solar, above an amount if named
                                   "q_curtailment_days",
                                   # session 23063 (the seventh thirty's ib01 and ib02): a modeled battery's revenue in one calendar year
                                   "q_battery_year_revenue",
                                   # session 23065 (the seventh thirty's ic03): a load in a daily window against the same load in every hour
                                   "q_window_against_flat", "q_curtailment_window", "q_demand_growth",
                                   # session 23078 (the ninth thirty's ka08): the year of a span with the most curtailment
                                   "q_curtailment_years",
                                   # session 23088 (the tenth thirty's lb07): how a 2-, 10- or 30-year Treasury yield moved over a whole year
                                   "q_treasury_yield_year",
                                   # session 23094 (the eleventh thirty's ma02): the hour of the day when CAISO curtailed most
                                   "q_curtailment_peak_hour",
                                   # session 23103 (the twelfth thirty's na04): the month of a year with the widest Texas evening premium
                                   "q_premium_month",
                                   # session 23104 (the twelfth thirty's ne03 and ne01): an ERCOT hub's prices by hour of the day
                                   "q_ercot_hub_hour",
                                   # session 23109 (the twelfth thirty's nd02): CAISO's curtailed energy valued at the day-ahead price
                                   "q_curtailment_value",
                                   # session 23110 (the twelfth thirty's nf05): ERCOT's load zones ranked by their mean price
                                   "q_ercot_zone_price",
                                   # session 23113 (the twelfth thirty's nd01): a CAISO hub's real-time price below zero and its mean
                                   "q_caiso_hub_rt",
                                   # session 23114 (the twelfth thirty's nb04): an ERCOT hub's implied heat rate against Henry Hub gas
                                   "q_implied_heat_rate",
                                   # session 23132 (the thirteenth thirty's od03): the metric tons of CO2 a grid's power plants emitted over a year
                                   "q_grid_co2_tons",
                                   # session 23133 (the thirteenth thirty's oc01): CAISO's battery fleet's highest hour over a year
                                   "q_caiso_battery_year",
                                   # session 23137 (the thirteenth thirty's of03): the transmission circuit miles ERCOT put into service in a year
                                   "q_ercot_transmission_miles",
                                   # session 23169 (the fifteenth thirty's qf02): the states ranked by their retail electricity price
                                   "q_retail_price_states",
                                   # session 23170 (the fifteenth thirty's qd01): the share of a grid's wind or solar output curtailed
                                   "q_curtailment_share",
                                   # session 23171 (the fifteenth thirty's qc01): the capacity EIA-860M lists as planned to retire in a year
                                   "q_planned_retirements")
           if os.path.exists(os.path.join(HERE, m + ".py"))]
import engine_places as ep  # noqa: E402
# grids whose prices or queues the ERW holds only under a license it does not have (license_status: NYISO, ISO-NE, MISO),
# with the places a person types for them (chain 825, row FV8)
HELD = ep.HELD
# subjects the warehouse does not hold as an answerable measure today, named in a refusal when the question asks for them
NOT_HELD = ep.NOT_HELD


def load(name):
    return importlib.import_module(name)


def words(q):
    return " " + re.sub(r"[^a-z0-9%-]+", " ", q.lower()) + " "


def _best(w):
    """The module pick() would choose for the words w, before any place, measure or period check."""
    best, best_n = None, 0
    for name in MODULES:
        m = load(name)
        if all(any(k in w for k in grp) for grp in m.MATCH) and len(m.MATCH) > best_n and not any(k in w for k in getattr(m, "AVOID", ())):
            best, best_n = m, len(m.MATCH)
    return best, best_n


CONDITION = re.compile(r"\b(excluding|exclusive of|except|other than|apart from|not counting|leaving out|weekdays?|weekends?|business days|"
                       r"on peak|on-peak|off peak|off-peak|peak hours|inflation|real terms|constant dollars|per customer|per household|"
                       r"per capita|average (?:residential |commercial |industrial )?customer|(?:larger|bigger|greater|smaller) than|"
                       r"at least \d[\d,]*|\d[\d,]* (?:mw|megawatts?) or (?:more|larger)|because of|due to|caused by|refuel\w*|"
                       # chain 910 (session 23018, the fourth twenty): hours of the day, a season, a count of days, a size of customer or
                       # project, a stage of the queue: each was dropped by an older card and the whole period or population given
                       r"(?:solar|sunlight|daylight|daytime|evening|morning|afternoon|nighttime|overnight|midday) hours?|"
                       r"summers?|winters?|springs?|autumns?|how many days|"
                       r"(?:largest|biggest|smallest) (?:\w+ ){0,2}(?:customers?|projects?|loads?|plants?|generators?|users?|buyers?)|"
                       r"financial security|security deposit|site control)\b")


# chain 910 (session 23090): a data center of a size named, asked in dollars or tons, that does not say when it draws its power (pick)
SIZED_DATA_CENTER = re.compile(r" \d[\d,.]* ?(?:mw|megawatts?)(?: [a-z]+){0,3}? (?:data ?cent(?:er|re)s?|datacent(?:er|re)s?) ")
MONEY_OR_TONS = re.compile(r" (?:paid|pay|pays|paying|cost|costs|costing|tons?|tonnes?|co2|carbon|emit\w*|emission\w*|dollars?|bill|spend|spent) ")
CONNECTION_ASKED = re.compile(r" (?:connect\w*|interconnect\w*|queues?|wait\w*|planned|proposed|approved|energiz\w*) ")
# session 23093: the refusal of session 23090 (DRAW_UNSAID) is gone; such a question is answered as flat, and the card says so


# chain 910 (session 23076): "spend" (or "spent", "spending") followed within three words by a queue or a unit of time is time spent
SPEND_TIME = re.compile(r" (?:spend|spends|spent|spending)(?= (?:[a-z0-9]+ ){0,3}?(?:in (?:the |an? |its |their )?(?:interconnection )?queues?|"
                        r"waiting|months?|years?|weeks?|days?) )")


def pick(question):
    """(module or None, why): the module whose every MATCH group the question holds; the most groups wins. Chain 825
    (the laptop's rows FV7 and FV8): a held grid's place, PJM's and the subjects not held are read first, before any
    module, and a module is refused when the question names a place or a measure it does not cover."""
    question = common.places_written_whole(common.dates_written_whole(question))      # chain 840 (BW72, BW73)
    w = words(question)
    wh = w.replace(" new york harbor ", " harbor ")      # chain 840 (D2): New York Harbor is EIA's product spot market, not NYISO
    keys = {k for k in HELD if f" {k} " in wh}
    held = sorted({HELD[k] for k in keys})
    # chain 840 (window 2's row BW42): a state's name is not a grid's. When every held word the question names is a state,
    # and the written answer it would take reads EIA's own figures for states (its PLACES hold those states: retail prices,
    # EIA-860M capacity, generation by state, crude by state), the question is not refused as the held grid's
    if held and keys <= ep.ALL_STATES:
        m_, _ = _best(w)
        if m_ is not None and keys <= set(getattr(m_, "PLACES", ())):
            held = []
    if held:
        return None, ("held", held)
    nothing = sorted({v for k, v in NOT_HELD.items() if f" {k} " in w or (k.endswith("*") and f" {k[:-1]}" in w)}
                     | {v for rx, v in ep.NOT_HELD_RE if rx.search(w)})      # chain 910 (session 23035): figures no table holds, named by a phrase
    # chain 840 (part D2, the twenty's o10): a year after this one is a forecast, refused before any model is asked
    this_year = dt.datetime.now(dt.timezone.utc).year
    ahead = any(int(y) > this_year for y in re.findall(r"\b((?:19|20)\d\d)\b", question))
    if ahead:
        nothing = sorted(set(nothing) | {"the ERW answers from what was published, not forecasts"})
    # chain 840 (D2, the third twenty's q05): a question about what will be, or about next season or year, is a forecast too
    if re.search(r"\b(will|going to|expected to)\b.*\b(be|cost|reach|rise|fall|average|look)\b|\bnext (week|month|summer|winter|spring|fall|autumn|year|quarter)\b",
                 question, re.I):
        nothing = sorted(set(nothing) | {"the ERW answers from what was published, not forecasts"})
    # chain 840 (D2, window 2's row BW22): a question that asks what to do is refused before any model is asked; the ERW
    # gives the figures with no lean, and the refusal names the questions it answers
    if re.search(r"\b(should (i|we|you|they|a developer|an investor)|is it (better|worth|wise|smart)|would you (recommend|advise|suggest)|"
                 r"do you (recommend|advise|suggest)|(which|what) (is|would be) (the )?(better|best|smarter|safer) (choice|option|bet|place|grid|market|investment)|"
                 r"worth (investing|building|buying)|ought (i|we) to)\b", question, re.I):
        nothing = sorted(set(nothing) | {"the ERW gives figures, not advice, and does not say which option is better; it can give the figures of each"})
    # chain 840 (window 2's row BW32): a year to come is not refused when the only reason is the year and the answer is a
    # figure a report already published for that year (PUBLISHED_AHEAD: ERCOT's planning reserve margin for summer 2027)
    # Session 23108 (the twelfth thirty's nf04, "How many MW of firm resources did ERCOT's latest capacity report count against its summer 2026
    # peak forecast?"): the word "forecast" is the same reason, and the same exception: a report's own published forecast is what it printed
    forecast_word = re.search(r"\bforecast\w*\b", question, re.I) is not None and not re.search(r"\bpredict\w*\b", question, re.I)
    if (ahead or forecast_word) and nothing == ["the ERW answers from what was published, not forecasts"] and not re.search(
            r"\b(will|going to|expected to)\b|\bnext (week|month|summer|winter|spring|fall|autumn|year|quarter)\b", question, re.I):
        m_, _ = _best(w)
        if m_ is not None and getattr(m_, "PUBLISHED_AHEAD", False):
            nothing = []
    if nothing:
        return None, ("none", nothing)
    # chain 910 (session 23090, the tenth thirty's lc02, "Would a 300 MW data center have emitted fewer tons of CO2 in CAISO or in ERCOT in
    # 2025 ... and what would its power have cost in each?", refused as a place of the large-load answer): a data center of a size named,
    # asked in dollars or tons, is the flat-load answer's when the question says when it draws its power (session 23040 pinned that it
    # comes there only then). When the question does not say, it is refused by name, with the words that would bring it there
    # Only a question the flat-load answer could take once the draw is said: none of its AVOID words ("delivered", "retail"), no place it
    # does not cover (the sixth thirty's g07, "a 100 MW data center ... delivered power in Phoenix", is not given this reason)
    # Session 23093 (the owner's ruling of 15 December 2026): such a question is no longer refused. It is read as a load that draws the same
    # MW in every hour, as if it said "flat", and the flat-load card says so in its first sentence with how to ask for another draw
    # (q_flat_load_dollars_tons.draw_unsaid). The word is added for the flat-load answer's own match alone; no other answer reads it
    flat = load("q_flat_load_dollars_tons")
    draw_flat = bool(SIZED_DATA_CENTER.search(w) and MONEY_OR_TONS.search(w) and not CONNECTION_ASKED.search(w)
                     and not any(k in w for k in flat.MATCH[0]) and not any(k in w for k in flat.AVOID)
                     and not {p for p in ep.PLACES_NAMED if f" {p} " in w} - set(flat.PLACES))
    best, best_n = None, 0
    for name in MODULES:
        m = load(name)
        wq = w + "flat " if (draw_flat and m is flat) else w      # session 23093: w ends with a space, as engine.words pads it
        # chain 840 (part D2): a module's AVOID words keep it from a question it would misread ("nuclear generation outages")
        if all(any(k in wq for k in grp) for grp in m.MATCH) and len(m.MATCH) > best_n and not any(k in w for k in getattr(m, "AVOID", ())):
            best, best_n = m, len(m.MATCH)
    if best is None:
        return None, ("none", [])
    named = sorted({p for p in ep.PLACES_NAMED if f" {p} " in w
                    and not any(p != c and f" {p} " in f" {c} " and f" {c} " in w for c in best.PLACES)}      # chain 840: "mexico" inside "new mexico"
                   - set(best.PLACES))
    if named:
        return None, ("place", [best.ASKS, ", ".join(named)])
    # chain 910 (session 23076, the ninth thirty's ka01): "how many months did they spend in the queue" spends time, not money; "how
    # much did they spend" with no time named is still money
    wm = w if (" how much " in w and " how much time " not in w) else SPEND_TIME.sub(" ", w)
    asked = sorted({m for m in ep.MEASURES if f" {m}" in wm} - set(best.COVERS))
    if asked:
        return None, ("measure", [best.ASKS, ", ".join(asked)])
    # chain 840 (the sixty questions, i02, i08, s09): a written answer covers its own span ("this year", "the latest
    # week", "the last year"); a question that names a year, a month or a day asks for another, and goes to the general
    # path. A module may also name words its figure needs (NEEDS): "what did a battery earn" is not "which hours earn half"
    years = getattr(best, "YEARS", set())      # the years a module's own span is (the nuclear year: this year)
    # session 23085: for an answer that reads a summer, "June to August 2025" is the summer of 2025 (research_common.summer_span)
    qp = common.summer_span(question) if hasattr(best, "summer_asked") else question
    period = [m.group(0) for m in PERIOD.finditer(qp) if m.group(0) not in years
              and not (getattr(best, "ANY_YEAR", False) and re.fullmatch(r"(19|20)\d{2}", m.group(0)))      # chain 840 (D2): a module that reads the year
              and not (getattr(best, "ANY_MONTH", False) and (re.fullmatch(r"[a-z]+", m.group(0).lower())
                                                               or re.fullmatch(r"may (19|20)\d\d", m.group(0).lower())      # chain 840 (BW33): May with its year
                                                               or m.group(0) in MONTH_YEARS(qp)))      # or a named month and its year (a year alone is not)
              and not (getattr(best, "ANY_DAY", False) and re.fullmatch(r"\d{1,2}(st|nd|rd|th)? (of )?[a-z]{3}", m.group(0).lower()))      # or a named day
              and not (getattr(best, "ANY_DAY", False) and m.group(0) in ISO_YEARS(qp))]      # chain 840 (BW71): or a day written 2026-07-04
    if period:
        return None, ("period", [best.ASKS, period[0]])
    # chain 840 (D2): "since 2020" or "over the last five years" asks for a span to now; an answer that reads one year,
    # one month or one day would answer it with the first year alone ("Flex Alerts since 2020" was given 2020's)
    # session 23086: "over the last five whole years" is a span as "over the last five years" is (it was given one year's figure)
    span = re.search(r"\bsince (?:the (?:start|beginning|end) of )?(?:(?:19|20)\d\d|january|february|march|april|may|june|july|august|september|october|"
                     r"november|december)\b|\b(?:in|over|during) the (?:last|past) (?:\d+|two|three|four|five|six|seven|eight|nine|ten) "
                     r"(?:whole |full |calendar )?years?\b", w)
    if span and not getattr(best, "SPANS", False):
        return None, ("period", [best.ASKS, span.group(0).strip()])
    # chain 840 (window 2's row BW58): a condition put on a card's own question (a part left out, some days or hours, prices
    # in real terms, a figure per customer, a size, a cause) is not applied by the card, so the question is not given the
    # card's figure as if it were; a card that reads a condition names it in CONDITIONS_READ
    # chain 910 (session 23049): an answer's own list of conditions it does not apply (NOT_APPLIED), refused in the words the engine's own
    # list is refused in. An answer that names them itself does not rest on the engine's list, which a branch may hold in an older form
    mine = [k for k in getattr(best, "NOT_APPLIED", ()) if k in w]
    if mine:
        return None, ("measure", [best.ASKS, f"a condition the answer does not apply ({mine[0].strip()})"])
    read = [c for c in getattr(best, "CONDITIONS_READ", ()) if re.search(c, w)]      # a card's own conditions, matched on the question
    cond = [m.group(0) for m in CONDITION.finditer(w) if not any(re.search(c, w) and m.group(0) in re.search(c, w).group(0) for c in read)]
    if cond:
        return None, ("measure", [best.ASKS, f"a condition the answer does not apply ({cond[0].strip()})"])
    needs = getattr(best, "NEEDS", ())
    if needs and not any(k in w for k in needs):
        return None, ("measure", [best.ASKS, "a figure other than the one it gives"])
    return best, ("matched", [g[0] for g in best.MATCH])


PERIOD = re.compile(r"\b(19|20)\d{2}\b|\b(january|february|march|april|june|july|august|september|october|november|december)\b|\bmay (?:19|20)\d\d\b|"
                    r"\b\d{1,2}(st|nd|rd|th)? (of )?(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)", re.I)


def ISO_YEARS(question):      # noqa: N802  chain 840 (window 2's row BW71): the years of days written as the cards write them (2026-07-04)
    return set(re.findall(r"\b((?:19|20)\d{2})-\d{2}-\d{2}\b", question or ""))


def MONTH_YEARS(question):      # noqa: N802  chain 840 (D2): the years that follow a month's name ("September 2026")
    return set(re.findall(r"\b(?:january|february|march|april|may|june|july|august|september|october|november|december)\s+((?:19|20)\d{2})\b",
                          question or "", re.I))


def refusal(question, why, in_dir=None):
    kind, what = why
    offered = [load(n) for n in MODULES]
    if kind == "held":
        head = (f"The warehouse cannot answer this honestly: it names {', '.join(what)}, whose data the ERW holds only under a license it does not "
                "have (the publisher's terms ask for written permission, and none is recorded), so no figure of it is shown.")
    elif kind == "place":
        head = (f"The warehouse cannot answer this as it is asked: it names {what[1]}, and the nearest answer it holds covers other places "
                f"(\"{what[0]}\"). A card about another place would be right and still not the answer.")
    elif kind == "measure":
        head = (f"The warehouse cannot answer this as it is asked: it asks for {what[1]}, which the nearest answer it holds does not give "
                f"(\"{what[0]}\").")
    elif kind == "period":
        head = (f"The warehouse cannot answer this as it is asked: it names {what[1]}, and the nearest answer it holds covers its own span "
                f"(\"{what[0]}\").")
    else:
        head = "The warehouse holds no table that answers this question as it is asked."
        if what:
            head += " Not held: " + "; ".join(what) + "."
    # chain 840 (window 2's row BW60): each offered question is one its card answers as typed (EXAMPLE where ASKS lists choices)
    near = " The questions it answers today: " + " ".join(f"({i + 1}) {getattr(m, 'EXAMPLE', m.ASKS)}" for i, m in enumerate(offered))
    return {"id": "research_refusal", "card_id": "research_refusal__" + hashlib.sha1(question.encode()).hexdigest()[:8], "title": "NOT ANSWERED",
            "kind": "visual", "subtitle": "Not answered from the warehouse", "params": {"question": question}, "inputs_words": {"question": question},
            "chart": {"kind": "none", "x": [], "x_label": "", "series": []}, "callouts": [], "why": "", "footnote": "", "numbers": {},
            "refusal": head + near, "source_line": "", "tables": [], "computed_at": common.now_iso(), "method": common.METHOD_URL, "question": question}


def method_words(mod):
    """The module's method paragraph (its docstring after the first line), as one line."""
    parts = (mod.__doc__ or "").split("\n\n")
    return re.sub(r"\s+", " ", parts[1]).strip() if len(parts) > 1 else ""


def csv_text(rows, header):
    import pandas as pd
    buf = io.StringIO()
    for ln in header:
        buf.write("# " + ln + "\n")
    pd.DataFrame(rows).to_csv(buf, index=False, lineterminator="\n")
    return buf.getvalue()


def close(a, b):
    try:
        a, b = float(a), float(b)
    except (TypeError, ValueError):
        return str(a) == str(b)
    return abs(a - b) <= max(1e-3, 1e-6 * abs(b))


def run_python(py_path, csv_path, n):
    """Run the card's Python file on its CSV; [(key, card value, file value, matched)]."""
    py = sys.executable
    got = subprocess.run([py, py_path, csv_path], capture_output=True, text=True, timeout=600)
    if got.returncode:
        return [("python", None, got.stderr.strip()[-300:], False)]
    out = []
    for line in got.stdout.splitlines():
        k, _, v = line.partition("=")
        if k in n:
            out.append((k, n[k], v, close(v, n[k])))
    return out


def run_stata(do_path, folder):
    exe = next((shutil.which(x) for x in ("stata-mp", "stata-se", "stata", "StataMP-64", "StataSE-64", "Stata-64") if shutil.which(x)), None)
    if not exe:
        return "not run here (no Stata on this machine)"
    got = subprocess.run([exe, "-b", "do", os.path.basename(do_path)], cwd=folder, capture_output=True, text=True, timeout=900)
    return f"run here (exit {got.returncode}; its log is {os.path.basename(do_path)[:-3]}.log)"


ROWS_SHOWN = 400     # rows carried in a card; the CSV carries every row

# chain 840 (part B): the general path, on unless RESEARCH_GENERAL=off. Each question it plans costs model calls,
# recorded in the site's cost ledger; the data machine keeps its own tally of the day's spend on typed questions
# (runs/research_general_spend.csv) and asks nothing once RESEARCH_GENERAL_DAILY_USD (default USD 1.00) is spent.
SPEND = os.path.join(os.path.abspath(os.path.join(HERE, "..", "..", "..")), "runs", "research_general_spend.csv")


def general_on():
    return os.environ.get("RESEARCH_GENERAL", "on") != "off"


def general_left(today=None):
    """The dollars left today for the general path's model calls (a day is a UTC day)."""
    cap = float(os.environ.get("RESEARCH_GENERAL_DAILY_USD", "1.00"))
    today = today or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    spent = 0.0
    if os.path.exists(SPEND):
        with open(SPEND, encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) >= 3 and parts[0].startswith(today):
                    try:
                        spent += float(parts[2])
                    except ValueError:
                        pass
    return round(cap - spent, 4)


def spend_line(card):
    g = card.get("general") or {}
    if g.get("cost_usd") is None:
        return
    os.makedirs(os.path.dirname(SPEND), exist_ok=True)
    with open(SPEND, "a", encoding="utf-8", newline="\n") as f:
        f.write(f"{dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')},{g.get('question_id') or ''},{float(g['cost_usd']):.6f},{g.get('kind')}\n")


def answer(question, in_dir=None, out_dir=None, checks=True, log=print):
    """The card for a typed question: {card fields}, with its files written into out_dir. A refusal card when the
    warehouse cannot answer it."""
    question = re.sub(r"\s+", " ", (question or "")).strip()
    typed = question
    question = common.places_written_whole(common.dates_written_whole(question))      # chain 840 (BW72, BW73): dates and states written whole
    mod, why = pick(question)
    if mod is None and general_on() and (why[0] in ("place", "measure", "period") or (why[0] == "none" and not why[1])):
        # chain 840 (part B): no written answer takes it, and it names no held grid and no subject not held: the one
        # planner plans it, and the card is shown only if the warehouse's own copy reproduces every number
        log(f"research: no written answer takes it ({why[0]}); the general path")
        import general
        card = general.answer(typed, in_dir, out_dir, step=os.environ.get("RESEARCH_GENERAL_STEP", "site_ask"), left=general_left(), log=log)
        spend_line(card)
        return card
    if mod is None:
        log(f"research: not answered ({why[0]}: {why[1]})")
        return refusal(typed, why, in_dir)
    log(f"research: {mod.NAME} picked (its words: {', '.join(why[1])})")
    notes = []
    for t in mod.TABLES:      # a held publisher's rows are never read for an answer
        ok, why_ = common.may_read(t, getattr(mod, "READS", {}).get(t, []))
        if not ok:
            return refusal(typed, ("none", [why_]), in_dir)
        if why_:
            notes.append(why_)
    # chain 910 (session 23014): a question that sets one side against another (two or three of the answer's SIDES) is asked
    # once a side and given one card; any other question takes the path below, as before
    named = sides_named(question, mod)
    if named:
        return side_by_side(typed, mod, named, notes, in_dir, out_dir, checks, log)
    return _one(question, typed, mod, notes, in_dir, out_dir, checks, log)


def _one(question, typed, mod, notes, in_dir, out_dir, checks, log, keep=None, planner=True):
    """The picked answer's card for one question, its files written into out_dir: the single answer's path from compute on
    (chain 910, session 23014: taken out of answer() unchanged, so that side_by_side asks each side through it). `keep`, when
    given, receives the answer's meta, or the reason it refused; a side is never handed to the planner (planner=False)."""
    def no(reason):
        if keep is not None:
            keep["refused"] = reason
        return refusal(typed, ("none", [reason]), in_dir)
    # chain 840 (part D2): a written answer that reads its place, period and measure from the question (TAKES_QUESTION) is
    # handed the question, and says what it answered in meta["asks"]; every other answer is as before
    # chain 840 (part D2): a module that finds a row it needs not held (NoData: a week a year before, a country) refuses,
    # naming what is not held, instead of failing; no figure is filled
    try:
        rows, meta = mod.compute(in_dir, question=question) if getattr(mod, "TAKES_QUESTION", False) else mod.compute(in_dir)
    except common.NoData as exc:
        log(f"research: {mod.NAME} not answered ({exc})")
        # chain 840 (the fifth twenty's f01): a written answer that reads one year, month or day refuses a question naming
        # more than one; that is not a figure the warehouse lacks, so the one planner takes it, as it takes a period
        if planner and general_on() and str(exc).startswith("the question names more than one"):
            log("research: more than one period named; the general path")
            import general
            card = general.answer(typed, in_dir, out_dir, step=os.environ.get("RESEARCH_GENERAL_STEP", "site_ask"), left=general_left(), log=log)
            spend_line(card)
            return card
        return no(str(exc))
    except Exception as exc:      # chain 840 (window 2's row BW59): a fault in a written answer is logged in full and refused
        log(f"research: {mod.NAME} FAILED on the question ({type(exc).__name__}: {exc}); refused, not answered")
        return no("this written answer could not read the question as it is asked")
    for x in meta["tables"]:      # chain 825 (the laptop's row FV11): the publishers read, the rows' own newest read day
        reads = getattr(mod, "READS", {}).get(x["table"])
        if reads:
            x["publisher"] = "; ".join(reads)
            held_ = sorted(common.held_publishers(x["table"]) - set(reads))
            if held_:
                x["license"] = (f"public for the rows read ({', '.join(reads)}); the table also holds {', '.join(held_)} under a license the ERW "
                                "does not have, not read here")
        rr = sorted(str(r.get("read"))[:10] for r in rows if r.get("table") == x["table"] and r.get("read"))
        if rr:
            x["read"] = rr[-1]
    try:
        n = mod.numbers(rows)
        words_ = mod.card(rows, meta, n)
    except common.NoData as exc:
        log(f"research: {mod.NAME} not answered ({exc})")
        return no(str(exc))
    except Exception as exc:      # chain 840 (BW59)
        log(f"research: {mod.NAME} FAILED on its card ({type(exc).__name__}: {exc}); refused, not answered")
        return no("this written answer could not read the question as it is asked")
    if keep is not None:
        keep["meta"] = meta
    computed = common.now_iso()
    lines = meta["tables"]
    header = [f"Energy Research Warehouse (ERW): Research, {mod.TITLE}", f"The question as typed: {typed}",
              f"Computed {computed} by warehouse/analysis/research/{os.path.basename(mod.SOURCE_PATH)}; method {common.METHOD_PAGE}"]
    header += [f"Table {x['table']}: publisher {x['publisher']}; license {x['license']}; read {x['read'] or 'not stated in its header'}" for x in lines]
    header += [f"Rows read: {x}" for x in notes]
    header.append("Each row names its table and the day its figures were read (the retrieved_at of the rows behind it).")
    text = csv_text(rows, header)
    card = {"id": mod.NAME, "card_id": mod.NAME, "kind": "visual", "params": {"question": typed}, "inputs_words": {"question": typed},
            "numbers": n, "tables": mod.TABLES, "computed_at": computed, "method": common.METHOD_URL, "question": typed,
            "source_line": "Source: " + "; ".join(f"{x['publisher']}, ERW table {x['table']}, read {x['read']}" for x in lines) + ".",
            "footnote": ("Rows behind it: " + "; ".join(f"{x['table']} ({x['publisher']}; license {x['license']}; read {x['read']})" for x in lines)
                         + f". {len(rows)} rows in the CSV. " + "".join(f"Rows read: {x}. " for x in notes) + method_words(mod)).strip(),
            "csv_header": header, "csv_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(), **words_,
            "answers": meta.get("asks", mod.ASKS),      # chain 825 (row FV7): "This card answers", under "You asked"
            # the rows behind the number, each table with its publisher, license and read day, and the CSV itself, so
            # that the internal view shows the rows and offers the three files without a file on the deployed site
            "table_lines": lines, "rows": rows[:ROWS_SHOWN], "rows_count": len(rows), "csv_name": mod.CSV_NAME, "csv_text": text}
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        csv_path = os.path.join(out_dir, mod.CSV_NAME)
        with open(csv_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        py_path, do_path = os.path.join(out_dir, mod.NAME + ".py"), os.path.join(out_dir, mod.NAME + ".do")
        with open(py_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(mod.PY)
        with open(do_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(mod.stata(len(header)))
        card["downloads"] = {"csv": mod.CSV_NAME, "python": mod.NAME + ".py", "stata": mod.NAME + ".do"}
        card["python_file"], card["do_file"] = mod.PY, mod.stata(len(header))
        if checks:
            got = run_python(py_path, csv_path, n)
            card["reproduced"] = {"python": [{"key": k, "card": c, "file": v, "matched": ok} for k, c, v, ok in got],
                                  "python_all_matched": bool(got) and all(ok for *_, ok in got), "stata": run_stata(do_path, out_dir)}
            log(f"research: the Python file printed {len(got)} numbers, {'all matched' if card['reproduced']['python_all_matched'] else 'NOT all matched'}; "
                f"Stata {card['reproduced']['stata']}")
        with open(os.path.join(out_dir, mod.NAME + ".json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(card, f, indent=1, ensure_ascii=False, default=lambda x: round(float(x), 6))
            f.write("\n")
    return card


# chain 910 (session 23014): side by side. A decision question usually sets one place, hub, fuel or grid against another,
# and a written answer reads one at a time. An answer that can be set side by side declares
#     SIDES        its interchangeable entities, lower case: a word or phrase, or a tuple of the phrases that name one entity
#                  (("spp", "southwest power pool"), ("caiso", "california"))
#     SIDE_NUMBER  the one number of numbers() the sides are compared on: (key, label, unit) or (key, label, unit, decimals),
#                  or a function of (the one-side question, that side's meta, that side's numbers) returning it, where the right
#                  number depends on the question (a count of hours below zero, a mean); it raises NoData when the question
#                  does not say which. A unit holding "{}" is written round the value ("USD {} per MWh")
# and the engine asks that same answer once a side (sides_named, side_by_side). Nothing here reads a table or computes a
# figure of its own except the one difference: every other number is a side's own, with the side's prefix.
COMPARE = re.compile(r"(?<![a-z0-9])(?:against|versus|vs\.?|compared with|compared to|compares? with|compares? to)(?![a-z0-9])")
# session 23085 (the tenth thirty's lb05, "... over June to August 2025 compare with the same months of 2024?"): "the same months of" a
# later side are the months the part before names, so they are small words (SIDE_FILL) of that side, not words of its own; "compare
# with" (and "compares to") is a comparison word as "compared with" is
SAME_SPAN = re.compile(r"(?<![a-z0-9])same (?:months?|period|season|weeks?|days?|hours?|quarter) (?:of|in)(?![a-z0-9])")
# session 23036: "cheaper at A than at B". The size words of CONDITION (larger, bigger, greater, smaller than) are not here: "larger than
# 100 MW" is a condition on the projects counted, not one side set against another
THAN = re.compile(r"(?<![a-z0-9])than(?![a-z0-9])")
COMPARATIVE = re.compile(r"(?<![a-z0-9])(?:cheaper|dearer|costlier|pricier|higher|lower|more|less|fewer|longer|shorter|faster|slower|cleaner|dirtier)(?![a-z0-9])")
SHARED_STARTS = {"in", "on", "over", "during", "for", "since", "from", "per", "by"}      # "than in Ohio in 2025": the second "in" begins the shared words
# a part of the day, of the week or of the year after the last side is never shared, whatever the list of conditions (CONDITION) holds
TRAIL_OWN = re.compile(r"(?<![a-z0-9])(?:(?:solar|sunlight|daylight|daytime|evening|morning|afternoon|nighttime|overnight|midday|peak|off peak|on peak) hours?|"
                       r"summers?|winters?|springs?|autumns?|weekdays?|weekends?|overnight|at night)(?![a-z0-9])")
SIDE_FILL = {"the", "its", "their", "and", "or", "that", "those", "of", "s"}      # small words a later side may come with ("against its North hub")
MAX_SIDES = 3
SUBTITLE_MAX = 420
# session 23050: words that ask for the difference between the sides, not for each side's figure (with CHANGE, below, for one year against another)
DIFFERENCE = re.compile(r"(?<![a-z0-9])(?:how much (?:cheaper|dearer|costlier|pricier|higher|lower|more|less|longer|shorter|faster|slower|cleaner|dirtier)|"
                        r"how many (?:more|fewer)|by how much|by how many|how far apart|what (?:is|was) the (?:difference|gap)|the difference between|"
                        r"the gap between)(?![a-z0-9])")


def _side_groups(mod):
    return [(g,) if isinstance(g, str) else tuple(g) for g in (getattr(mod, "SIDES", None) or ())]


def sides_named(question, mod):
    """[(the side as typed, the one-side question)] for a question that sets two or three of the answer's SIDES against each
    other, or None. The pattern is exact: a comparison word (against, versus, vs, compared with, compared to); exactly one
    entity of SIDES before the first of them; after it one or two other entities and nothing else but comparison words,
    small words (SIDE_FILL) and words the part before already holds ("against the North hub": a later side cannot bring a
    year, a measure or a condition of its own). Each one-side question is the part before the comparison word with that one
    entity's words replaced by another side's. Words are matched whole, the longest phrase first.

    Session 23036: "than" after a comparative ("how much cheaper at A than at B") is a comparison word too, and the words after
    the last side ("in 2025, on average") are every side's: they are put after each one-side question, unless they could be the last
    side's own (a period where the part before the comparison word already holds one, or any condition)."""
    groups = _side_groups(mod)
    # session 23083 (the tenth thirty's lc08): an answer may set one year against another without entity sides of its own (the grid CO2
    # answer compares grids in one card, so its grids are not sides); every answer with SIDES is read as before
    if (not groups and not getattr(mod, "YEAR_SIDES", False)) or getattr(mod, "SIDE_NUMBER", None) is None:
        return None
    named = _sides_from(question, groups) if groups else None
    if named is None and groups:
        named = _sides_listed(question, groups)
    if named is None and groups:
        named = _sides_between(question, groups)
    if named is None and groups:
        named = _sides_or(question, groups)      # session 23097
    if named is None and getattr(mod, "YEAR_SIDES", False):
        # chain 910 (session 23024): one year set against another, for an answer that reads one year at a time. Tried only when the
        # answer's own entities give no sides, so an entity card is never turned into a year card
        years = sorted(set(re.findall(r"(?<![a-z0-9])((?:19|20)\d\d)(?![a-z0-9])", (question or "").lower())))
        if len(years) >= 2:
            named = _sides_from(question, [(y,) for y in years])
        if named is None and len(years) == 2:
            named = _year_change(question)
    return named


# chain 910 (session 23044, the sixth thirty's hb02): "by how much did the price change from 2024 to 2025" sets one year against another
# as "in 2025, against 2024" does. Read only with a word of change beside the two years, so that "the total from 2021 to 2025", a span
# of years, is not turned into its two ends
YEAR_SPAN = re.compile(r"(?<![a-z0-9])(?:from|between) ((?:19|20)\d\d) (?:to|and) ((?:19|20)\d\d)(?![a-z0-9])")
CHANGE = re.compile(r"(?<![a-z0-9])(?:change[ds]?|differ(?:ed|s)?|difference|r[io]se|risen|f[ae]ll|fallen|increase[ds]?|decrease[ds]?|grow|grew|grown|"
                    r"drop(?:ped|s)?|move[ds]?|go up|go down|went up|went down)(?![a-z0-9])")


def _year_change(question):
    """[(year, the one-year question)] for "... change from 2024 to 2025 ...", or None: the span is replaced by "in <year>" for each."""
    q = re.sub(r"\s+", " ", question or "").strip()
    low = q.lower()
    m = YEAR_SPAN.search(low)
    if len(low) != len(q) or not m or m.group(1) == m.group(2) or not CHANGE.search(low) or COMPARE.search(low) or THAN.search(low):
        return None
    return [(y, q[:m.start()] + "in " + y + q[m.end():]) for y in (m.group(1), m.group(2))]


# chain 910 (session 23070, the eighth thirty's ja03, "How many MW of solar and how many MW of storage are active in CAISO's interconnection
# queue?", refused as naming more than one fuel): the question asked again for a second side, its words repeated after "and". Read only
# when the words after "and" are the last words before the first side, begin with a question word, and nothing else in the question is a
# side; words between the first side and "and" ("how many solar projects and how many wind projects") must follow the second side too.
# Each side's question is the first with that side in it
LISTED_REPEAT = re.compile(r"^(?P<mid>(?: [a-z0-9]+)*?),? and (?P<again>(?:how many|how much|what)(?: [a-z0-9]+)*?) $")


def _sides_listed(question, groups):
    """[(the side as typed, the one-side question)] for "how many MW of A and how many MW of B ...", or None."""
    q = re.sub(r"\s+", " ", question or "").strip()
    low = q.lower()
    if len(low) != len(q):
        return None
    phrases = sorted(((p, i) for i, g in enumerate(groups) for p in g), key=lambda x: -len(x[0]))
    hits = []
    for p, i in phrases:
        for m in re.finditer(r"(?<![a-z0-9])" + re.escape(p) + r"(?![a-z0-9])", low):
            if not any(m.start() < b and a < m.end() for a, b, _ in hits):
                hits.append((m.start(), m.end(), i))
    hits.sort()
    if len(hits) != 2 or hits[0][2] == hits[1][2]:
        return None
    (a1, b1, _), (a2, b2, _) = hits
    m = LISTED_REPEAT.match(low[b1:a2])
    head = low[:a1]
    if not m or not (head.endswith(" " + m.group("again") + " ") or head == m.group("again") + " "):
        return None
    rest = q[b2:]
    if m.group("mid") and not (rest.lower() + " ").startswith(m.group("mid") + " "):
        return None
    return [(q[a1:b1], q[:a1] + q[a1:b1] + rest), (q[a2:b2], q[:a1] + q[a2:b2] + rest)]


# chain 910 (session 23084, the tenth thirty's ld05, "How wide was the gap between the average day-ahead prices at ERCOT's Houston and West
# hubs in 2025?", refused as naming more than one hub): two sides named next to each other after "the gap between" (or difference, spread)
# are set against each other. Read only when the two are of different groups, nothing but "and" and small words (SIDE_FILL) stands
# between them, and no other side is named. Each side's question is "What was" with the words after "between", that one side in place of
# the two: the words of the gap go, so that an answer which reads a gap of its own (the day-ahead mean less the real-time mean) does not
# read one; the card gives the larger less the smaller (DIFFERENCE)
BETWEEN = re.compile(r"(?<![a-z0-9])(?:the )?(?:gap|difference|spread) between (?:the )?")


def _sides_between(question, groups):
    """[(the side as typed, the one-side question)] for "the gap between ... A and B ...", or None."""
    q = re.sub(r"\s+", " ", question or "").strip()
    low = q.lower()
    m = BETWEEN.search(low)
    if len(low) != len(q) or not m or COMPARE.search(low):
        return None
    phrases = sorted(((p, i) for i, g in enumerate(groups) for p in g), key=lambda x: -len(x[0]))
    hits = []
    for p, i in phrases:
        for h in re.finditer(r"(?<![a-z0-9])" + re.escape(p) + r"(?![a-z0-9])", low):
            if not any(h.start() < b and a < h.end() for a, b, _ in hits):
                hits.append((h.start(), h.end(), i))
    hits.sort()
    if len(hits) != 2 or hits[0][2] == hits[1][2] or hits[0][0] < m.end():
        return None
    (a1, b1, _), (a2, b2, _) = hits
    between = re.findall(r"[a-z0-9]+", low[b1:a2])
    after = re.findall(r"[a-z0-9]+", low[b2:])[:1]      # "North hub and its West hub": the word after the second side may stand after the first
    if "and" not in between or any(w not in SIDE_FILL and w not in after for w in between):
        return None
    words, rest = q[m.end():a1], q[b2:].rstrip(" ?.")
    return [(q[a:b], "What was the " + words + q[a:b] + rest + "?") for a, b in ((a1, b1), (a2, b2))]


# chain 910 (session 23200, found while mending the seventeenth thirty's se01): "From March to May 2025, what was the spread between ERCOT's
# Houston and West hub real-time prices on average?" was set side by side with the words before "between" dropped, so each side read the
# latest month held (October 2026): a period said first was lost. The words before the question word ("From March to May 2025") now lead
# each side's question. A period or a year said between the question word and "between" ("what was, over 2025, the spread between") is not
# carried, so the question is not read side by side and the answer refuses or reads it whole
QUESTION_WORD_200 = re.compile(r"(?<![a-z0-9])(?:what|how|which|when|by how much|in which)(?![a-z0-9])")
PERIOD_WORD_200 = re.compile(r"(?<![a-z0-9])(?:(?:19|20)\d\d|january|february|march|april|may|june|july|august|september|october|november|"
                             r"december|summer|winter|spring|autumn|quarter|half)(?![a-z0-9])")
_sides_between_200 = _sides_between


def _sides_between(question, groups):      # noqa: F811
    got = _sides_between_200(question, groups)
    if not got:
        return got
    q = re.sub(r"\s+", " ", question or "").strip()
    low = q.lower()
    m = BETWEEN.search(low)
    w = QUESTION_WORD_200.search(low[:m.start()])
    lead = q[:w.start()].strip(" ,;:") if w else q[:m.start()].strip(" ,;:")
    middle = low[w.start():m.start()] if w else ""
    if PERIOD_WORD_200.search(middle):
        return None
    if not lead:
        return got
    return [(side, f"{lead}, {one[0].lower()}{one[1:]}") for side, one in got]


# chain 910 (session 23097, the eleventh thirty's md06, "Which curtailed more wind in 2025, SPP or CAISO, and by how many MWh?", refused as
# naming more than one grid): two or three sides named next to each other and joined by "or" ("SPP or CAISO", "in CAISO or in ERCOT",
# "ERCOT, CAISO or SPP") are set against each other, when the question asks which, or holds a comparative (more, less, longer, cheaper).
# Read only when the sides are of different groups, nothing but "or", commas and small words (SIDE_FILL, "in", "at", "on") stands between
# them, the last joint holds "or", and no other side is named. Each side's question is the question with the joined sides replaced by that
# one side
WHICH = re.compile(r"(?<![a-z0-9])which(?![a-z0-9])")
PERCENT_ASKED = re.compile(r"(?<![a-z0-9])(?:percent|per cent|percentage)(?![a-z0-9])|%")      # session 23100
OR_FILL = SIDE_FILL | {"in", "at", "on", "for"}


def _sides_or(question, groups):
    """[(the side as typed, the one-side question)] for "... A or B ...", or None."""
    q = re.sub(r"\s+", " ", question or "").strip()
    low = q.lower()
    if len(low) != len(q) or COMPARE.search(low) or THAN.search(low) or not (WHICH.search(low) or COMPARATIVE.search(low)):
        return None
    phrases = sorted(((p, i) for i, g in enumerate(groups) for p in g), key=lambda x: -len(x[0]))
    hits = []
    for p, i in phrases:
        for h in re.finditer(r"(?<![a-z0-9])" + re.escape(p) + r"(?![a-z0-9])", low):
            if not any(h.start() < b and a < h.end() for a, b, _ in hits):
                hits.append((h.start(), h.end(), i))
    hits.sort()
    if not 2 <= len(hits) <= MAX_SIDES or len({i for *_, i in hits}) != len(hits):
        return None
    joints = [low[hits[k][1]:hits[k + 1][0]] for k in range(len(hits) - 1)]
    for j in joints:
        if any(w not in OR_FILL for w in re.findall(r"[a-z0-9]+", j)) or not ("or" in re.findall(r"[a-z0-9]+", j) or j.strip() == ","):
            return None
    if "or" not in re.findall(r"[a-z0-9]+", joints[-1]):
        return None
    a0, z = hits[0][0], hits[-1][1]
    return [(q[a:b], q[:a0] + q[a:b] + q[z:]) for a, b, _ in hits]


def _sides_from(question, groups):
    """sides_named for one list of entity groups: the answer's SIDES, or the years the question names."""
    q = re.sub(r"\s+", " ", question or "").strip()
    low = q.lower()
    cut = COMPARE.search(low)
    if not cut:
        # chain 910 (session 23036, the fifth thirty's ga01): "how much cheaper was A than B" sets two sides against each other as
        # "A against B" does. Read only when a comparative stands before "than"; "more than 1,000 MWh" has no side after it and falls out below
        cut = THAN.search(low)
        if not cut or not COMPARATIVE.search(low[:cut.start()]):
            return None
    if len(low) != len(q):
        return None
    head, tail = q[:cut.start()], q[cut.start():]
    phrases = sorted(((p, i) for i, g in enumerate(groups) for p in g), key=lambda x: -len(x[0]))

    def found(text):
        hits = []
        for p, i in phrases:
            for m in re.finditer(r"(?<![a-z0-9])" + re.escape(p) + r"(?![a-z0-9])", text.lower()):
                if not any(m.start() < b and a < m.end() for a, b, _ in hits):
                    hits.append((m.start(), m.end(), i))
        return sorted(hits)
    hh, th = found(head), found(tail)
    if len({i for *_, i in hh}) != 1 or not th:
        return None
    others = []
    for a, b, i in th:
        if i == hh[0][2]:
            return None      # the first side named again after the comparison word
        if i not in [x for x, _ in others]:
            others.append((i, tail[a:b]))
    if len(others) + 1 > MAX_SIDES:
        return None
    held = set(re.findall(r"[a-z0-9]+", head.lower()))

    def strange(text):
        return [w for w in re.findall(r"[a-z0-9]+", SAME_SPAN.sub(" ", THAN.sub(" ", COMPARE.sub(" ", text)))) if w not in SIDE_FILL and w not in held]
    # session 23036: what follows the last side ("than at its North hub in 2025, on average") belongs to every side, not to the last
    # one: it is put after each one-side question. Not when it could be the last side's own: a period where the part before holds a
    # period ("in 2025 against the North hub in 2024"), a condition ("on weekdays", "in the evening hours"), or another comparison
    end = th[-1][1]
    trail = tail[end:]
    shared = ""
    if strange(trail.lower()):
        pos = 0
        for m in re.finditer(r"[a-z0-9]+", trail.lower()):      # the words the part before holds ("hub", "s") stay with the side;
            if m.group(0) in SHARED_STARTS or (m.group(0) not in SIDE_FILL and m.group(0) not in held):      # a preposition begins what is shared
                pos = m.start()
                break
        shared = trail[pos:].strip(" ?.,;:")
        low_s = " " + shared.lower() + " "
        if (COMPARE.search(low_s) or THAN.search(low_s) or (PERIOD.search(head) and PERIOD.search(shared)) or CONDITION.search(low_s)
                or TRAIL_OWN.search(low_s)):
            return None      # a condition after the last side ("against its North hub on weekdays") stays unsplit, as session 23014 pinned it
        tail = tail[:end]
    rest = tail.lower()
    for a, b, _ in reversed(th):
        rest = rest[:a] + " " + rest[b:]
    if strange(rest):
        return None

    def asked(words_):
        out = head
        for a, b, _ in reversed(hh):
            out = out[:a] + words_ + out[b:]
        return out.rstrip(" ,;:.") + (" " + shared if shared else "") + "?"
    first = head[hh[0][0]:hh[0][1]]
    return [(first, asked(first))] + [(typed_, asked(typed_)) for _, typed_ in others]


def sides(question, mod):
    """The one-side questions of a side-by-side question, or None (sides_named gives each with its side's name)."""
    named = sides_named(question, mod)
    return [q for _, q in named] if named else None


def _why_words(why):
    kind, what = why
    if kind == "held":
        return f"it names {', '.join(what)}, whose data the ERW holds only under a license it does not have"
    if kind == "place":
        return f"it names {what[1]}, a place this answer does not cover"
    if kind == "measure":
        return f"it asks for {what[1]}, which this answer does not give"
    if kind == "period":
        return f"it names {what[1]}, outside this answer's own span"
    return "; ".join(what) if what else "no written answer takes it"


def _side_number(mod, question, meta, n):
    """(key, label, unit, decimals): the one number a side is compared on, read from the answer's SIDE_NUMBER."""
    sn = mod.SIDE_NUMBER
    if callable(sn):
        sn = sn(question, meta, n)
    if not sn:
        raise common.NoData("this answer names no one figure to set the sides against each other on")
    key, label, unit = sn[0], sn[1], sn[2]
    v = n.get(key)
    try:
        ok = v is not None and not isinstance(v, (bool, str)) and float(v) == float(v)
    except (TypeError, ValueError):
        ok = False
    if not ok:
        raise common.NoData(f"its figure to be compared ({key}) is not held")
    return key, label, unit, (sn[3] if len(sn) > 3 else (0 if float(v).is_integer() and not isinstance(v, float) else 2))


def _said(v, unit, dec):
    x = common.fmt(v, dec)
    return unit.format(x) if "{}" in unit else f"{x} {unit}"


def _apart_said_182(v, unit, dec):
    """The sides' difference as said: two percents differ by percentage points (chain 910, session 23182); any other unit as _said."""
    if "%" in unit:
        return f"{common.fmt(v, dec)} percentage point{'s' if common.fmt(v, dec) != '1' else ''}"
    return _said(v, unit, dec)


SIDES_PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, @NAME@, side by side). Python 3, pandas.

The CSV holds every side's rows, its first column naming the side. For each side this file writes that side's rows,
without the side column, to a temporary CSV with no header lines, runs the answer's own Python text (ONE_SIDE, below)
on it in a Python process of its own, and prints each number with the side's prefix. It then prints sides_apart: the
largest less the smallest of @KEY@ across the sides.
"""
import csv
import io
import os
import subprocess
import sys
import tempfile

path = sys.argv[1] if len(sys.argv) > 1 else "@CSV@"
SIDES = @SIDES@      # the side as the CSV names it, and the prefix of its numbers
KEY = "@KEY@"
ONE_SIDE = @PY@

with open(path, encoding="utf-8", newline="") as f:
    text = f.read()
while text.startswith("#"):      # the header lines
    text = text.split("\\n", 1)[1]
records = list(csv.reader(io.StringIO(text, newline="")))
columns, records = records[0], records[1:]
at = columns.index("side")
values = {}
with tempfile.TemporaryDirectory() as tmp:
    script = os.path.join(tmp, "one_side.py")
    with open(script, "w", encoding="utf-8", newline="\\n") as f:
        f.write(ONE_SIDE)
    for side, prefix in SIDES:
        one = os.path.join(tmp, prefix + ".csv")
        with open(one, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\\n")
            w.writerow(columns[:at] + columns[at + 1:])
            w.writerows(r[:at] + r[at + 1:] for r in records if r[at] == side)
        got = subprocess.run([sys.executable, script, one], capture_output=True, text=True)
        if got.returncode:
            sys.exit("side %s: %s" % (side, got.stderr.strip()[-400:]))
        for line in got.stdout.splitlines():
            k, _, v = line.partition("=")
            print(prefix + "_" + line)
            if k == KEY:
                values[side] = float(v)
if len(values) != len(SIDES):
    sys.exit(KEY + " was not printed for every side")
print("sides_apart=%.6f" % (max(values.values()) - min(values.values())))
'''


def sides_python(mod, labels, slugs, key, pct=False):
    """The one Python file of a side-by-side card: the answer's own PY, run once a side on that side's rows."""
    py = mod.PY
    own = "r'''" + py + "'''" if "'''" not in py and "\\" not in py and not py.endswith("'") else repr(py)
    text = (SIDES_PY.replace("@NAME@", mod.NAME).replace("@CSV@", mod.CSV_NAME).replace("@KEY@", key)
            .replace("@SIDES@", repr(list(zip(labels, slugs)))).replace("@PY@", own))
    if pct:      # session 23100: the percent asked, the first side against the second
        text += ('first, second = values[SIDES[0][0]], values[SIDES[1][0]]\n'
                 'print("sides_pct=%.6f" % ((first - second) / second * 100))      # the first side named against the second, in percent\n')
    return text


def sides_stata(mod, labels, slugs, key, nhead):
    """The one do-file of a side-by-side card, to the owner's rules: for each side, the combined CSV is imported, that side
    kept, the side column dropped and the rows exported to a file of the side's own, which the answer's own commands
    (its stata(0), the CSV's name replaced) then read. Written, not run: no Stata on the machines that build it."""
    lines = [f"* ERW Research, {mod.NAME}, side by side: reproduces each side's numbers from the one CSV",
             "* For each side: the side's rows are kept and exported to a file of their own, then read by the answer's own commands",
             f"* sides_apart on the card is the largest less the smallest of {key} across the sides printed below",
             "clear all"]
    for lab, slug in zip(labels, slugs):
        one = f"{mod.CSV_NAME[:-4]}_{slug}.csv"
        lines += [f"* side: {lab}",
                  f'import delimited "{mod.CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
                  f'keep if side == "{lab}"',
                  "drop side",
                  f'export delimited using "{one}", replace',
                  f'display "side: {lab}"']
        lines += mod.stata(0).replace(mod.CSV_NAME, one).rstrip("\n").split("\n\n")
    return common.do_file(lines)


def side_by_side(typed, mod, named, notes, in_dir, out_dir, checks, log):
    """One card for a question that sets two or three sides against each other: the picked answer asked once a side through
    the single answer's own path (_one), the sides' numbers under their prefixes, the one difference on SIDE_NUMBER, one
    CSV with a first column `side`, one Python file and one do-file. A side that is refused refuses the whole: never a
    card with a side missing."""
    labels = [lab for lab, _ in named]
    # a side's prefix is its entity's first name in SIDES, so "the Southwest Power Pool" and "SPP" give the same numbers' names
    slugs = [re.sub(r"[^a-z0-9]+", "_", next((g[0] for g in _side_groups(mod) if lab.lower() in g), lab).lower()).strip("_") for lab in labels]
    by_year = all(re.fullmatch(r"(?:19|20)\d\d", lab) for lab in labels)      # session 23024: the sides are years
    if by_year:
        slugs = ["y" + lab for lab in labels]
    against = " against ".join(labels)
    log(f"research: side by side, {against}: {mod.NAME} is asked once a side")

    def no(reason):
        log(f"research: side by side not answered ({reason})")
        return refusal(typed, ("none", [reason]), in_dir)

    def missing(lab, reason):
        return no(f"the question sets {against} side by side, and the side {lab} is not answered ({reason}); a card with a side missing is not shown")
    if len(set(slugs)) != len(slugs) or not all(slugs):
        return no(f"the sides of the question ({against}) could not be told apart")
    cards, metas = [], []
    with tempfile.TemporaryDirectory() as tmp:
        for lab, slug, (_, q) in zip(labels, slugs, named):
            m2, why2 = pick(q)
            if m2 is None:
                return missing(lab, _why_words(why2))
            if m2.NAME != mod.NAME:
                return missing(lab, f"asked alone it is another answer's question, {m2.NAME}")
            keep = {}
            c = _one(q, q, mod, notes, in_dir, os.path.join(tmp, slug), False, log, keep=keep, planner=False)
            if c.get("id") == "research_refusal":
                return missing(lab, keep.get("refused") or "its answer refused")
            cards.append(c)
            metas.append(keep["meta"])
    try:
        sn = [_side_number(mod, q, meta, c["numbers"]) for (_, q), meta, c in zip(named, metas, cards)]
    except common.NoData as exc:
        return no(f"the question sets {against} side by side, and {exc}")
    if by_year:      # each side's label carries its own year: the same figure once the year is taken out of it
        sn = [(k, re.sub(r"(?<![0-9])" + lab + r"(?![0-9])", "the year", lab_), unit, d_) for (k, lab_, unit, d_), lab in zip(sn, labels)]
        # chain 910 (session 23100, the eleventh thirty's mb04): the years of one place; an answer that names its place (SIDE_PLACE) has it
        # beside the figure, so that the first sentence says where ("Mean real-time price over the year (ERCOT's Houston hub)")
        places = {mod.SIDE_PLACE(meta) for meta in metas} if hasattr(mod, "SIDE_PLACE") else set()
        if len(places) == 1:
            sn = [(k, f"{lab_} ({next(iter(places))})", unit, d_) for k, lab_, unit, d_ in sn]
    if len({(k, lab_, unit) for k, lab_, unit, _ in sn}) != 1:      # the same figure over the same period, or no card
        return no(f"the question sets {against} side by side, and the sides do not give the same figure over the same period ("
                  + "; ".join(f"{lab}: {x[1]}" for lab, x in zip(labels, sn)) + ")")
    key, label, unit, dec = sn[0]
    vals = [c["numbers"][key] for c in cards]
    hi, lo = max(range(len(vals)), key=lambda i: vals[i]), min(range(len(vals)), key=lambda i: vals[i])
    apart = vals[hi] - vals[lo]
    apart = round(apart, 6) if isinstance(apart, float) else apart
    # the difference is printed from the figures themselves; where it would then differ from the difference of the two
    # figures as printed (5,816 less 3,406 printed beside 2,409), every figure of the sentence takes one more decimal
    dec = next((d for d in range(dec, dec + 4) if abs(round(float(vals[hi]), d) - round(float(vals[lo]), d) - round(float(apart), d)) < 0.5 * 10 ** -d), dec)
    n = {f"{slug}_{k}": v for slug, c in zip(slugs, cards) for k, v in c["numbers"].items()}
    if len(n) != sum(len(c["numbers"]) for c in cards) or "sides_apart" in n:
        return no(f"the sides of the question ({against}) could not be told apart")
    n["sides_apart"] = apart
    # chain 910 (session 23100, the eleventh thirty's mb04, "How much higher or lower was Houston hub real-time power in ERCOT in 2025 than in
    # 2023, in percent?"): a percent asked of two sides is the first side named against the second, (first less second) over second, printed
    # by the Python file too; not when the second is zero
    pct = bool(PERCENT_ASKED.search(typed.lower())) and len(vals) == 2 and float(vals[1]) != 0
    # chain 910 (session 23182, the sixteenth thirty's rb03): a side figure that is itself a percent (a change in percent) is not set against
    # the other in percent again ("Florida was 38.6% above Georgia" of 9.4% and 6.8%); their difference is in percentage points
    if "%" in unit:
        pct = False
    if pct:
        n["sides_pct"] = round((float(vals[0]) - float(vals[1])) / float(vals[1]) * 100, 6)
    # the rows: each side's own CSV rows, as its own answer writes them, behind a first column naming the side
    body, columns, counts = [], None, []
    for lab, c in zip(labels, cards):
        own = c["csv_text"].split("\n", len(c["csv_header"]))[len(c["csv_header"])]
        recs = list(csv.reader(io.StringIO(own, newline="")))
        if columns is None:
            columns = recs[0]
        if recs[0] != columns or "side" in columns:
            return no(f"the question sets {against} side by side, and the sides' rows do not share their columns, so they are not put in one file")
        body += [[lab] + r for r in recs[1:]]
        counts.append(len(recs) - 1)
    lines = []
    for c in cards:      # the tables of all sides, each once, with the newest read day any side's rows carry
        for x in c["table_lines"]:
            had = next((y for y in lines if y["table"] == x["table"]), None)
            if had is None:
                lines.append(dict(x))
            elif (x.get("read") or "") > (had.get("read") or ""):
                had["read"] = x["read"]
    computed = common.now_iso()
    header = [f"Energy Research Warehouse (ERW): Research, {mod.TITLE}, side by side", f"The question as typed: {typed}",
              f"Computed {computed} by warehouse/analysis/research/{os.path.basename(mod.SOURCE_PATH)}, asked once a side by engine.py; method {common.METHOD_PAGE}"]
    header += [f"Table {x['table']}: publisher {x['publisher']}; license {x['license']}; read {x['read'] or 'not stated in its header'}" for x in lines]
    header += [f"Rows read: {x}" for x in notes]
    header.append("Each row names its table and the day its figures were read (the retrieved_at of the rows behind it).")
    header.append("Sides: " + "; ".join(f"{lab} ({k} rows, asked as: {q})" for lab, k, (_, q) in zip(labels, counts, named))
                  + ". The first column, side, names the side a row belongs to; each side's rows are those of its own answer.")
    buf = io.StringIO(newline="")
    for ln in header:
        buf.write("# " + ln + "\n")
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["side"] + columns)
    w.writerows(body)
    text = buf.getvalue()
    said = [_said(v, unit, dec) for v in vals]
    sub = "; ".join(c["subtitle"] for c in cards)
    if len(sub) > SUBTITLE_MAX:
        sub = f"{label}: " + "; ".join(f"{lab} {s}" for lab, s in zip(labels, said))
    # chain 910 (session 23050): a question that asks for the difference itself ("how much cheaper", "by how much", a change from one year
    # to another) is given it in the first sentence. Until then the first sentence gave each side's figure and only the paragraph their
    # difference (the fifth thirty's ga01 and the sixth's hb02). The figure is sides_apart, the one the Python file prints
    # session 23099 (the eleventh thirty's md02, "Which grid added more battery MW during 2025, ERCOT or CAISO?"): "which" with a comparative
    # asks which side is the larger, so the first sentence names it with the difference too
    if (DIFFERENCE.search(typed.lower()) or CHANGE.search(typed.lower())
            or (WHICH.search(typed.lower()) and COMPARATIVE.search(typed.lower()))):
        most, least = ("larger", "smaller") if len(cards) == 2 else ("largest", "smallest")
        diff = f"the {most} less the {least}: {_apart_said_182(apart, unit, dec)} ({labels[hi]} the {most})" if apart else "the sides are level"
        short = f"{label}: " + "; ".join(f"{lab} {s}" for lab, s in zip(labels, said))
        if sub == short or len(sub) + 4 + len(label) + len(diff) > SUBTITLE_MAX:      # the short sentence names the figure already
            sub = short + ". " + diff[0].upper() + diff[1:]
        else:
            sub += f". {label}, {diff}" if apart else f". {label}: {diff}"
    if "sides_pct" in n:      # session 23100: the percent asked, the first side named against the second
        p = n["sides_pct"]
        sub += (f"; {labels[0]} was {common.fmt(abs(p), 1)}% {'above' if p > 0 else 'below'} {labels[1]}" if round(p, 1)
                else f"; {labels[0]} was level with {labels[1]} to a tenth of a percent")
    if apart:
        first = (f"{label}: the largest, {labels[hi]} ({said[hi]}), less the smallest, {labels[lo]} ({said[lo]}), is {_apart_said_182(apart, unit, dec)}"
                 + ("".join(f"; {lab} gives {s}" for i, (lab, s) in enumerate(zip(labels, said)) if i not in (hi, lo)) + "."))
    else:
        first = f"{label}: every side gives {said[0]}, so the sides are level."
    why = (first + " Each side is its own answer, asked alone and computed over its own rows: the sides are not cut to the same hours or rows, "
           "and only this one figure is set against the others."
           + "".join(f"\n\n{lab}: {c['subtitle']}. {c['why']}" for lab, c in zip(labels, cards)))
    plain = re.sub(r"\s+", " ", unit.replace("{}", " ")).strip()
    chart = {"kind": "bars_free", "x": labels, "x_label": label,
             "series": [{"name": label, "type": "bar", "unit": plain, "values": [round(float(v), max(dec, 0)) for v in vals]}],
             "y_left_label": plain, "decimals": dec}
    each = ROWS_SHOWN // len(cards)
    rows = [{"side": lab, **r} for lab, c in zip(labels, cards) for r in c["rows"][:each]]
    py_text, do_text = sides_python(mod, labels, slugs, key, pct), sides_stata(mod, labels, slugs, key, len(header))
    card = {"id": mod.NAME, "card_id": mod.NAME, "kind": "visual", "params": {"question": typed}, "inputs_words": {"question": typed},
            "numbers": n, "tables": mod.TABLES, "computed_at": computed, "method": common.METHOD_URL, "question": typed,
            "source_line": "Source: " + "; ".join(f"{x['publisher']}, ERW table {x['table']}, read {x['read']}" for x in lines) + ".",
            "footnote": ("Rows behind it: " + "; ".join(f"{x['table']} ({x['publisher']}; license {x['license']}; read {x['read']})" for x in lines)
                         + f". {len(body)} rows in the CSV (" + ", ".join(f"{lab} {k}" for lab, k in zip(labels, counts)) + "). "
                         + "".join(f"Rows read: {x}. " for x in notes) + method_words(mod)).strip(),
            "csv_header": header, "csv_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
            "title": mod.TITLE + ", SIDE BY SIDE", "subtitle": sub, "why": why, "chart": chart,
            "callouts": [common.callout(label, labels[0], said[0], labels[i], said[i]) for i in range(1, len(cards))],
            "sides": labels, "side_number": {"key": key, "label": label, "unit": plain},
            "answers": f"Side by side, {against}: " + "; ".join(f"({lab}) {c['answers']}" for lab, c in zip(labels, cards)),
            "table_lines": lines, "rows": rows, "rows_count": len(body), "csv_name": mod.CSV_NAME, "csv_text": text}
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        csv_path = os.path.join(out_dir, mod.CSV_NAME)
        with open(csv_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        py_path, do_path = os.path.join(out_dir, mod.NAME + ".py"), os.path.join(out_dir, mod.NAME + ".do")
        with open(py_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(py_text)
        with open(do_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(do_text)
        card["downloads"] = {"csv": mod.CSV_NAME, "python": mod.NAME + ".py", "stata": mod.NAME + ".do"}
        card["python_file"], card["do_file"] = py_text, do_text
        if checks:
            got = run_python(py_path, csv_path, n)
            card["reproduced"] = {"python": [{"key": k, "card": c_, "file": v, "matched": ok} for k, c_, v, ok in got],
                                  "python_all_matched": bool(got) and all(ok for *_, ok in got), "stata": run_stata(do_path, out_dir)}
            log(f"research: the Python file printed {len(got)} numbers, {'all matched' if card['reproduced']['python_all_matched'] else 'NOT all matched'}; "
                f"Stata {card['reproduced']['stata']}")
        with open(os.path.join(out_dir, mod.NAME + ".json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(card, f, indent=1, ensure_ascii=False, default=lambda x: round(float(x), 6))
            f.write("\n")
    return card


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW Research: answer a typed question from the warehouse (chain 825)")
    ap.add_argument("question")
    ap.add_argument("--in-dir", help="the warehouse's output directory (default ERW_DATA_DIR or warehouse/output)")
    ap.add_argument("--out-dir", help="write the card and its files here")
    a = ap.parse_args(argv)
    card = answer(a.question, a.in_dir, a.out_dir)
    print(json.dumps({k: card.get(k) for k in ("id", "subtitle", "numbers", "refusal", "reproduced")}, indent=1, default=str))
    return 0 if card.get("id") != "research_refusal" else 4


# chain 910 (session 23206, the seventeenth thirty's refusals): "What will the Fed do with rates at its next meeting?" (sb05) and "Which
# Virginia county will approve the next big data center campus?" (sf05) were refused with no reason and, with the planner on, sent to it;
# "Which battery integrator gives the best warranty terms for a 10 MW site?" (sa05) was refused for its "10 MW" by the battery capacity
# answer. A question that asks what someone will do ("what, which, who, where, when or how ... will", not "will have") or about the next
# meeting, decision, auction, campus or the like is a forecast, named when no other reason is; one that asks who gives the best (or better)
# terms, warranty, deal, vendor or the like asks for advice, refused before any answer as pick's own advice rule is. Of the asked questions
# these words reach, every other was already refused, and keeps its reason
FORECAST_206 = re.compile(r"\b(what|which|who|where|when|how|whether)\b[^?]*\bwill\b(?!\s+have\b)|\bnext\s+(?:\w+\s+){0,2}(meeting|decision|"
                          r"auction|election|campus|project|announcement|deal|ruling|order|filing|rate case|hike|cut)\b", re.I)
ADVICE_206 = re.compile(r"\b(which|who|what)\b[^?]*\b(gives|offers|provides|has|makes|sells|writes)\s+the\s+(best|better|strongest|most generous)\b"
                        r"|\b(best|better)\s+(warranty|warranties|terms|deal|vendor|supplier|integrator|contractor|developer|installer|partner)\b", re.I)
FORECAST_REASON_206 = "the ERW answers from what was published, not forecasts"
ADVICE_REASON_206 = ("the ERW gives figures, not advice, and does not say which option is better; it can give the figures of each")
_pick_206 = pick


def pick(question):      # noqa: F811
    mod, why = _pick_206(question)
    if why and why[0] == "held":
        return mod, why
    q = common.places_written_whole(common.dates_written_whole(question or ""))
    if ADVICE_206.search(q):
        return None, ("none", sorted(set(why[1]) | {ADVICE_REASON_206}) if (mod is None and why[0] == "none") else [ADVICE_REASON_206])
    if mod is None and why[0] == "none" and not why[1] and FORECAST_206.search(q):
        return None, ("none", [FORECAST_REASON_206])
    return mod, why


if __name__ == "__main__":
    sys.exit(main())
