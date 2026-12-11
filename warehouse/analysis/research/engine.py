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
"""

import argparse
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

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import research_common as common  # noqa: E402

MODULES = [m for m in ("q_premium_batteries", "q_battery_half_revenue", "q_curtailment_rise", "q_large_loads_texas", "q_flat_load_spread",
                                   "q_gas_storage", "q_crude_states", "q_nuclear_outages", "q_carb_allowance", "q_datacenter_construction",
                                   "q_crude_stocks", "q_retail_fuel", "q_crude_imports", "q_generation_mix", "q_retail_power", "q_spot_price", "q_lng_exports", "q_peak_demand", "q_battery_capacity", "q_capacity_by_technology", "q_hub_price_year", "q_wind_solar_month", "q_interchange_year", "q_interconnection_time", "q_ercot_battery_month", "q_reserve_margin", "q_wind_solar_share", "q_ercot_hub_price", "q_spp_hub_year", "q_queue_mw", "q_curtailment_year", "q_nuclear_outage_day", "q_premium_years", "q_grid_notices", "q_battery_states", "q_crude_states_year", "q_nuclear_reactors_day")   # chain 840, part D2: the twenty's weakest subject, oil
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


def held_words(q):
    """words() for the held grids' places only (chain 890, row RT8; the red team's R2 and R4): letters joined by dots are
    one word ("N.Y.C." is nyc) and a hyphen between words is a space ("New-York" is new york). A module's own words are
    read with words(), unchanged."""
    q = re.sub(r"\b(?:[A-Za-z]\.){2,}", lambda m: m.group(0).replace(".", ""), q)
    return words(q).replace("-", " ")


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
                       r"at least \d[\d,]*|\d[\d,]* (?:mw|megawatts?) or (?:more|larger)|because of|due to|caused by|refuel\w*)\b")

# chain 890 (row RT9, the red team's R14 to R17): a part of a year or of a day that a written answer does not read (a
# season, a quarter, a half, the night) is a condition it does not apply, and the question goes to the general path. A
# written answer that names such a part in its own words (ERCOT's reserve margin by season, the evening premium) keeps its
# questions, and two names are not seasons: the V C Summer plant and EIA's net summer capacity
PART = re.compile(r"\b(?:(?<!v c )(?<!vc )summer(?! nuclear)(?! capacity)|winter|spring|autumn|q[1-4]|(?:first|second|third|fourth|1st|2nd|3rd|4th) quarter|"
                  r"(?:first|second|1st|2nd) half|at night|overnight|night ?time|nights|daytime|evenings?|mornings?)\b")


def own_words(m):
    """The words a written answer says of itself, for PART: its question, its match words, its seasons and conditions."""
    return " ".join(str(x) for x in (getattr(m, "ASKS", ""), getattr(m, "MATCH", ()), getattr(m, "SEASONS", ()),
                                     getattr(m, "CONDITIONS_READ", ()))).lower()


def pick(question):
    """(module or None, why): the module whose every MATCH group the question holds; the most groups wins. Chain 825
    (the laptop's rows FV7 and FV8): a held grid's place, PJM's and the subjects not held are read first, before any
    module, and a module is refused when the question names a place or a measure it does not cover."""
    question = common.places_written_whole(common.dates_written_whole(question))      # chain 840 (BW72, BW73)
    w = words(question)
    wh = w.replace(" new york harbor ", " harbor ")      # chain 840 (D2): New York Harbor is EIA's product spot market, not NYISO
    # chain 890 (RT8): the held words are read in words() and in held_words() ("N.Y.C.", "New-York"); the harbor is still EIA's
    wj = held_words(question).replace(" new york harbor ", " harbor ").replace(" ny harbor ", " harbor ")
    keys = {k for k in HELD if f" {k} " in wh or f" {k} " in wj}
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
    nothing = sorted({v for k, v in NOT_HELD.items() if f" {k} " in w or (k.endswith("*") and f" {k[:-1]}" in w)})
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
    if ahead and nothing == ["the ERW answers from what was published, not forecasts"] and not re.search(
            r"\b(will|going to|expected to)\b|\bnext (week|month|summer|winter|spring|fall|autumn|year|quarter)\b", question, re.I):
        m_, _ = _best(w)
        if m_ is not None and getattr(m_, "PUBLISHED_AHEAD", False):
            nothing = []
    if nothing:
        return None, ("none", nothing)
    best, best_n = None, 0
    for name in MODULES:
        m = load(name)
        # chain 840 (part D2): a module's AVOID words keep it from a question it would misread ("nuclear generation outages")
        if all(any(k in w for k in grp) for grp in m.MATCH) and len(m.MATCH) > best_n and not any(k in w for k in getattr(m, "AVOID", ())):
            best, best_n = m, len(m.MATCH)
    if best is None:
        return None, ("none", [])
    named = sorted({p for p in ep.PLACES_NAMED if f" {p} " in w
                    and not any(p != c and f" {p} " in f" {c} " and f" {c} " in w for c in best.PLACES)}      # chain 840: "mexico" inside "new mexico"
                   - set(best.PLACES))
    if named:
        return None, ("place", [best.ASKS, ", ".join(named)])
    asked = sorted({m for m in ep.MEASURES if f" {m}" in w} - set(best.COVERS))
    if asked:
        return None, ("measure", [best.ASKS, ", ".join(asked)])
    # chain 840 (the sixty questions, i02, i08, s09): a written answer covers its own span ("this year", "the latest
    # week", "the last year"); a question that names a year, a month or a day asks for another, and goes to the general
    # path. A module may also name words its figure needs (NEEDS): "what did a battery earn" is not "which hours earn half"
    years = getattr(best, "YEARS", set())      # the years a module's own span is (the nuclear year: this year)
    period = [m.group(0) for m in PERIOD.finditer(question) if m.group(0) not in years
              and not (getattr(best, "ANY_YEAR", False) and re.fullmatch(r"(19|20)\d{2}", m.group(0)))      # chain 840 (D2): a module that reads the year
              and not (getattr(best, "ANY_MONTH", False) and (re.fullmatch(r"[a-z]+", m.group(0).lower())
                                                               or re.fullmatch(r"may (19|20)\d\d", m.group(0).lower())      # chain 840 (BW33): May with its year
                                                               or m.group(0) in MONTH_YEARS(question)))      # or a named month and its year (a year alone is not)
              and not (getattr(best, "ANY_DAY", False) and re.fullmatch(r"\d{1,2}(st|nd|rd|th)? (of )?[a-z]{3}", m.group(0).lower()))      # or a named day
              and not (getattr(best, "ANY_DAY", False) and m.group(0) in ISO_YEARS(question))]      # chain 840 (BW71): or a day written 2026-07-04
    if period:
        return None, ("period", [best.ASKS, period[0]])
    # chain 840 (D2): "since 2020" or "over the last five years" asks for a span to now; an answer that reads one year,
    # one month or one day would answer it with the first year alone ("Flex Alerts since 2020" was given 2020's)
    span = re.search(r"\bsince (?:the (?:start|beginning|end) of )?(?:(?:19|20)\d\d|january|february|march|april|may|june|july|august|september|october|"
                     r"november|december)\b|\b(?:in|over|during) the (?:last|past) (?:\d+|two|three|four|five|six|seven|eight|nine|ten) years?\b", w)
    if span and not getattr(best, "SPANS", False):
        return None, ("period", [best.ASKS, span.group(0).strip()])
    # chain 840 (window 2's row BW58): a condition put on a card's own question (a part left out, some days or hours, prices
    # in real terms, a figure per customer, a size, a cause) is not applied by the card, so the question is not given the
    # card's figure as if it were; a card that reads a condition names it in CONDITIONS_READ
    read = [c for c in getattr(best, "CONDITIONS_READ", ()) if re.search(c, w)]      # a card's own conditions, matched on the question
    cond = [m.group(0) for m in CONDITION.finditer(w) if not any(re.search(c, w) and m.group(0) in re.search(c, w).group(0) for c in read)]
    if cond:
        return None, ("measure", [best.ASKS, f"a condition the answer does not apply ({cond[0].strip()})"])
    own = own_words(best)      # chain 890 (RT9): a part of the year or the day the card does not read
    part = [m.group(0) for m in PART.finditer(w) if m.group(0) not in own and m.group(0).rstrip("s") not in own]
    if part:
        return None, ("measure", [best.ASKS, f"a part of the year or of the day the answer does not read ({part[0]})"])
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
        if general_on() and str(exc).startswith("the question names more than one"):
            log("research: more than one period named; the general path")
            import general
            card = general.answer(typed, in_dir, out_dir, step=os.environ.get("RESEARCH_GENERAL_STEP", "site_ask"), left=general_left(), log=log)
            spend_line(card)
            return card
        return refusal(typed, ("none", [str(exc)]), in_dir)
    except Exception as exc:      # chain 840 (window 2's row BW59): a fault in a written answer is logged in full and refused
        log(f"research: {mod.NAME} FAILED on the question ({type(exc).__name__}: {exc}); refused, not answered")
        return refusal(typed, ("none", ["this written answer could not read the question as it is asked"]), in_dir)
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
        return refusal(typed, ("none", [str(exc)]), in_dir)
    except Exception as exc:      # chain 840 (BW59)
        log(f"research: {mod.NAME} FAILED on its card ({type(exc).__name__}: {exc}); refused, not answered")
        return refusal(typed, ("none", ["this written answer could not read the question as it is asked"]), in_dir)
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


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW Research: answer a typed question from the warehouse (chain 825)")
    ap.add_argument("question")
    ap.add_argument("--in-dir", help="the warehouse's output directory (default ERW_DATA_DIR or warehouse/output)")
    ap.add_argument("--out-dir", help="write the card and its files here")
    a = ap.parse_args(argv)
    card = answer(a.question, a.in_dir, a.out_dir)
    print(json.dumps({k: card.get(k) for k in ("id", "subtitle", "numbers", "refusal", "reproduced")}, indent=1, default=str))
    return 0 if card.get("id") != "research_refusal" else 4


if __name__ == "__main__":
    sys.exit(main())
