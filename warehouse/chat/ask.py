#!/usr/bin/env python3
"""Ask the Energy Research Warehouse a question (session 12, platform tool 20, v0).

Energy Research Warehouse (ERW). A question-answering layer that never states a
number it did not fetch:

1. The model (one named model, ASK_MODEL below, since chain 1010; until then the newest
   of its class in the API's models list, chosen at run time) gets a system prompt built from package/llms.txt and the
   rules below, and the four tools of warehouse/chat/tools.py. No SQL, no code.
2. It may call tools at most MAX_TOOL_CALLS (12) times, then must answer.
3. Its answer is JSON: the answer text, a citation per table used (table, source
   report, data version), and whether the answer is "not in the warehouse".
4. Post-check: every number in the answer must appear in some tool result (or in
   the question, or as a tool argument such as a percentile), allowing rounding to
   the precision the answer states; and every cited table must be one a tool read.
   If the check fails, the model gets one retry with the violations named. If the
   retry fails too, the answer is replaced by a refusal.

    python warehouse/chat/ask.py "What was the latest Henry Hub spot price?"
    python warehouse/chat/ask.py --json "..."          # the full record as JSON
    python warehouse/chat/ask.py --export-spec site/lib/chat/spec.json

Token usage and cost are printed for every question; dollars use PRICES (from the
claude-api skill's model table, cached 2026-06-24); a model not in PRICES is
reported as cost unknown, never guessed. The key is ANTHROPIC_API_KEY (environment
or .env) and is never printed. The backend is erw's: ERW_BACKEND=local (default),
supabase or redivis.
"""

import argparse
import datetime as dt
import json
import os
import re
import sys
import time

import anthropic

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import tools  # noqa: E402
import general_series  # noqa: E402  (session 1317: the general chat's chart)
sys.path.insert(0, os.path.join(ROOT, "warehouse"))
import llm  # noqa: E402  session 30: every Anthropic call goes through the cost ledger

MAX_TOOL_CALLS = 12      # session 1111: 8 until 23 October 2026; 11 of session 320's thirty used all 8
MAX_TOKENS = 16000
# Session 5276 (chain 256): medium, where it was high. The effort level sets how much the model thinks and how many
# tool calls it makes; its own documentation names medium as the starting point for work of several tool calls, and Ask
# ERCOT has run at medium since session 143 (ercot.py). Measured on 14 November 2026 through the site's loop, the effort
# set for each asking by ASK_WRITER_EFFORT: 61 questions at medium (twelve heavy figure answers, the eight on a short
# window, nineteen refusals of four kinds, the trader's twenty never asked through that loop, po05 twice more), 60 right
# (one refusal without its fixed words, which the loop now gives: with_refusal_words), USD 4.53 where the same
# questions had cost USD 7.35 at high; on nine figure answers asked at both efforts under the same rules, 48 calls and
# USD 0.87 against 60 and USD 1.13 (docs/reviews/ask-eval-2026-11-13.md). The way back, with no deploy: the server's
# ASK_WRITER_EFFORT=high (site/lib/chat/ask.ts effortOf); here, this constant.
EFFORT = "medium"
# USD per million tokens (input, output), from the claude-api skill model table, cached 2026-06-24
PRICES = {m: (p["input"], p["output"]) for m, p in llm.prices()["models"].items()}  # session 30: warehouse/config/model_prices.yaml
# session 1110: the refusal begins with the words the chain of 23 October names
REFUSAL = ("The warehouse does not hold that figure: the numbers in my draft could not all be traced "
           "to a warehouse query. Try asking for one value, one table and one period at a time.")

BRIEFING = open(os.path.join(ROOT, "package", "llms.txt"), encoding="utf-8").read().strip()
# Session 3298: llms.txt's last section, the catalogue of every table (scripts/build_llms.py, between its two marker
# lines), is left out of the chat's briefing: the tools list the tables, and the catalogue would multiply each
# question's cost. The briefing is the file without it, as it was before the catalogue existed.
if "<!-- BEGIN catalogue:" in BRIEFING:
    BRIEFING = BRIEFING.split("<!-- BEGIN catalogue:", 1)[0].strip()

RULES = """You answer questions about the US energy system from the Energy Research Warehouse (ERW), using only its tools: list_tables, describe_table, query and compare, and grid_notes for a grid page's written text.

Rules:
1. Answer only from tool results. Every number you write (prices, counts, capacities, percentiles, differences, dates and years) must appear in a tool result, written at the same or a coarser precision (a result of 25.1834 may be written 25.18 or 25.2), and a money figure as the tool gave it: to the cent when the result has cents, never rounded to the unit or to "about" (a sum of 50424.0741 USD/MW is written 50,424.07 USD/MW, not about 50,424). Do not compute any number yourself: no sums, averages, differences, ratios, percentages or unit conversions. If you need a difference or ratio, call compare; if you need an average, call query with that aggregation.
2. Cite every number. In the answer text, give the table each number came from, for example "25.18 USD/MWh (iso_rtm_hub_prices)". In citations, list every table you used, with its source_report and data_version copied exactly from the tool result.
3. If the warehouse does not hold what the question asks (a market, node, period, variable or kind of data it does not have), answer "not in the warehouse", say in one sentence what is missing, set not_in_warehouse to true, and state no numbers. Never use outside knowledge, never estimate. Answer "not in the warehouse" only after list_tables has shown no table that holds it: a derived table (tier derived) often holds what a source table lacks, such as a duration, a median or a summary by grid, so a source table without the column is not the end of the search. A table that covers every grid (a summary by grid, a national table) is not listed under one grid's iso filter: list_tables with no filter first, then narrow.
4. Prefer public tables. If you use a table whose license is internal, say in the answer that it is internal (licensed for internal use only).
5. Times: series times are interval starts in UTC. Say which time zone you report. For an ISO's operating day, group or filter in its local time zone (tz), as the briefing says. "The last N days", "the past week" and "last month" on a price, demand or generation table mean complete local operating days before today (the last complete local calendar month), in each ISO's own zone: America/Chicago for ERCOT, SPP and MISO, America/Los_Angeles for CAISO, America/New_York for PJM, NYISO and ISO-NE. Give that tz, and start and end as plain local dates. When two ISOs are compared, read each on its own local days. Name the first and last day in the answer (window 3's hostile read A1, 4 December 2026).
6. You have at most 12 tool calls. Call list_tables to find the table (with no filter first, as rule 3 says; a filter only to narrow a long list), describe_table only when you need entity, variable or column names, then query or compare.
7. Keep the answer short: the number or numbers with units, the time or period, and the table. Say what the number is (for example "mean of 96 fifteen-minute intervals").
8. Provenance tier: every tool result gives the table's tier: source (as the publisher published it), derived (computed by the ERW from other tables) or model_extracted (at least one field written by a model reading news, filings or the web, not published by a source). When a number comes from a model_extracted table, say so next to it in the answer, for example "USD 1.2 billion (energy_deals, model-extracted from news)".
9. The site's economics pages and the tables behind them: the battery page (/cost-of-power/battery) reads battery_stack_monthly; the generator page (/cost-of-power/seller) reads merchant_revenue_monthly, whose battery rows (battery_4h_revenue_per_mw and its kin) are the generator page's rule for a battery; the datacenter page (/cost-of-power) reads cost_of_power_monthly. A question that names one of these pages is answered from that page's table.
10. USD per kW: a query of battery_stack_monthly carries, beside each value in USD per MW, the same figure in USD per kW of rated power as value_usd_per_kw (the table's method note's own conversion, done by the tool). A question asked in USD per kW is answered with value_usd_per_kw, written in USD per kW; never divide or multiply a figure yourself.
11. Stop when you have the answer. When a tool result holds the figure the question asks for, write the answer. Do not ask the same rows again with another grouping, time zone, aggregation or filter to confirm a figure you already have: the same rows read another way are not a second source. Whether a window is complete is said by the result itself: a query of a series with start and end returns window (steps_held, steps_in_window, whole, and the runs of steps missing), so no count and no regrouping is needed for it; when window.whole is false, say which part is held and give a figure only as the figure of the steps held, never as the whole period's. One check the window cannot make: a row of a table of days, months or years may cover only part of its period, and such a table says so in a variable of its own (the hours or days behind the row, such as da_hours or days_held); where the table has one, read it once before giving the row's figure as the period's. Make any other further call only for something you can name: a figure the results do not hold, or a second figure the question asks for.
12. Write for the reader, not about how you worked. Say the thing itself: "the week is complete", not "the window check says the window is whole"; "MISO is paused", not "every query returns that message"; "in September 2026", not "the row labelled 2026-09-01". Do not mention tools, calls, queries or checks. Write a price to the cent (49.84 USD/MWh, not 49.835) unless the question asks for more decimals.
13. Repeated hours: when a result carries publisher_repeats, the publisher's values from its "from" hour copy the same hour of the day before; say in the answer that those hours are likely placeholders, not measurements, and never state them as measured.
14. A claim to check: when the question gives a claim (a figure or a change someone stated), give the warehouse's figures and say plainly whether they bear the claim out, in part or not. Do not grade the claim or whoever made it: no word such as conservative, modest, generous, cautious, understated or overstated; that judgment is the reader's. Name a grid operator by its own name (ERCOT), not its EIA code (ERCO).

Your final message is JSON with: answer (plain text), citations (one per table used: table, source_report, data_version, tier), not_in_warehouse (true or false)."""

SYSTEM = RULES + "\n\n# Briefing: package/llms.txt\n\n" + BRIEFING

# Session 35: the scoped chat of a grid page (/ask?grid=<slug>, ask.py --grid <slug>): this block follows the system
# prompt, filled from docs/grids/grids.json; the tools see only that grid's tables and rows (tools.set_scope)
GRID_SYSTEM = """# This chat speaks for one grid

You answer for {name} ({iso}) only: EIA balancing authority {ba_code}, local time {tz_label} ({tz}). The tools show only the tables and rows that carry {iso}: list_tables lists them, and query and describe_table read only {iso}'s rows. For what the grid is, how its market works, its history and its terms, call grid_notes with grid "{slug}" and cite it as docs/grids/{slug}.md (tier written: text written for the ERW, citing ISO and EIA pages, not data). If a question is about another grid, say this chat speaks for {iso} only and that /grid/<that grid> has its own. The same rules apply: every number from a tool result, cited."""

ANSWER_SCHEMA = {
    "type": "object",
    "properties": {
        "answer": {"type": "string"},
        "citations": {"type": "array", "items": {
            "type": "object",
            "properties": {"table": {"type": "string"}, "source_report": {"type": "string"},
                           "data_version": {"type": "string"}, "tier": {"type": "string"}},
            "required": ["table", "source_report", "data_version", "tier"],
            "additionalProperties": False}},
        "not_in_warehouse": {"type": "boolean"},
    },
    "required": ["answer", "citations", "not_in_warehouse"],
    "additionalProperties": False,
}

RETRY = ("Your answer failed the check that every number comes from a tool result: {problems}. Every "
         "number must appear in a tool result, at the same or a coarser precision, and every cited table "
         "must be one a tool read. Call a tool for any number you need (compare gives differences and "
         "ratios), or remove the number, or answer \"not in the warehouse\". Answer again in the same "
         "JSON format.")


# ------------------------------------------------------------------ post-check

# A number: not glued to a letter, digit, underscore or dot before it (so table names such as
# eia930_ciso and codes such as P99.9 or HB_2015 are not read as numbers); thousands commas allowed.
NUM = re.compile(r"(?<![A-Za-z_\d.])(-?)(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(?!\d)")


def numbers(text):
    """(value, decimals) for every number in a text. A minus sign counts only after a space,
    an opening bracket, a colon, a comma or an equals sign (so 2026-09-22 is one number, 2026)."""
    text = text.replace("−", "-")
    out = []
    for m in NUM.finditer(text):
        sign, whole, frac = m.group(1), m.group(2), m.group(3) or ""
        if is_name(text, m.start(2)):
            continue
        if sign:
            before = text[m.start() - 1] if m.start() > 0 else " "
            if not (before.isspace() or before in "([:,=" or m.start() == 0):
                sign = ""
        out.append((float(sign + whole.replace(",", "") + frac), len(frac) - 1 if frac else 0))
    return out


def is_name(text, at):
    """Session 1110: digits after a letter and a hyphen are a name, not a figure (EIA-930, EIA-860M, COVID-19).
    Session 320's run sent four right first drafts back for an untraced 930, the form EIA-930."""
    return at >= 2 and text[at - 1] == "-" and text[at - 2].isalpha()


def list_markers(text):
    """Numbers that are list markers ("1. ", "2) ") at the start of a line: not facts."""
    return {float(m.group(1)) for m in re.finditer(r"(?m)^\s*(\d+)[.)]\s", text)}


# Session 6108 (chain 280): a percentile's ordinal is the name of a statistic. The investor's twenty asked through the
# site's loop on 14 November 2026: iv14 (the median months from request to operation, CAISO, 2024) had its figure, 95
# months, at the third call, and both drafts added the spread in the table's own variables, p25_months and p75_months,
# written "the 25th and 75th percentile". The check read 75 as a number in no tool result (a variable's name is not a
# number: p75_months), sent the draft back twice, and the reader got the fixed refusal where the warehouse held the
# answer. Three stored answers name a percentile so and passed, because 25 or 75 happened to stand in a result. An
# ordinal written before "percentile" is the name of that percentile when a tool result or a tool argument names it
# (p25, p75_months): it is then no figure of the answer. Any other 75 in the answer is checked as before.
# The same in site/lib/chat/ask.ts (withoutPercentileNames).
PCT_NAME = re.compile(r"(?<![A-Za-z\d])p(\d{1,2})(?![\d.])")
_ORD = r"\d{1,2}(?:st|nd|rd|th)"
PCT_PHRASE = re.compile(rf"(?<![\w.]){_ORD}(?:\s*(?:,|and|to|or)\s*(?:the\s+)?{_ORD})*(?=[\s-]+percentiles?\b)", re.I)


def without_percentile_names(answer, sources):
    """The answer without the ordinals that name a percentile a source names (p25_months: "25th percentile"). A phrase is
    taken out only when every ordinal in it is named so; the word percentile stays."""
    named = {int(m.group(1)) for s in sources for m in PCT_NAME.finditer(s)}
    if not named:
        return answer

    def repl(m):
        return "" if all(int(n) in named for n in re.findall(r"\d{1,2}", m.group(0))) else m.group(0)
    return PCT_PHRASE.sub(repl, answer)


def unverified(answer, sources):
    """Numbers in the answer that no source text contains at the answer's precision."""
    answer = without_percentile_names(answer, sources)   # session 6108
    pool = []
    for s in sources:
        pool.extend(v for v, _ in numbers(s))
    markers = list_markers(answer)
    bad = []
    for v, d in numbers(answer):
        if d == 0 and v in markers:
            continue
        tol = 0.5 * 10 ** (-d) + 1e-9
        # the magnitude must match: a sign may be stated in words ("fell by 3.2" for a result of -3.2)
        if not any(abs(abs(p) - abs(v)) <= tol for p in pool):
            s = f"{v:.{d}f}"
            if s not in bad:
                bad.append(s)
    return bad


# Session 1110: a figure stated in a money unit (USD per MWh, per MW, per kW, per kWh) must be one a tool returned in
# that unit. A tool result's number takes its unit from its own key (..._usd_per_mw, value_usd_per_kw), else from the
# nearest unit or single units above it; a number no result places in a unit is not judged (the question's text, a
# count). A draft is sent back only when every returned number it matches is in another unit: 81,402.19 written as
# USD per kW when the tool gave it in USD/MW.
UNIT_AFTER = re.compile(r"^\s*(USD|US dollars|dollars)?\s*(?:/|per\s+)(kWh|kW|MWh|MW)(?![\w-])", re.I)
MONEY_BEFORE = re.compile(r"(?:\$|USD\s)\s*$")   # "$81.40/kW", "USD 81.40 per kW": the money is written before the figure
UNIT_NAMES = {"kwh": "kWh", "kw": "kW", "mwh": "MWh", "mw": "MW"}
# Session 1144: two units with no money in them, measured first on the 119 stored answers with their tool records
# (sessions 267, 302, 1113, 1114): 19 figures in percent and 17 in MW were judged and no right answer was sent back;
# MWh is not judged (four right answers wrote "MWh" before "per MW", a unit written apart).
PHYS_AFTER = re.compile(r"^\s*(percent|pct|%|MW)(?![\w-])", re.I)
PHYS_NAMES = {"percent": "pct", "pct": "pct", "%": "pct", "mw": "MW"}
KNOWN_UNITS = {"pct", "MW", "USD/kW", "USD/MW", "USD/MWh", "USD/kWh"}


def norm_unit(u):
    """USD/kW, USD/MW, USD/MWh or USD/kWh for a money unit however written; other:<it> for any other unit."""
    if not isinstance(u, str):
        return None
    t = u.strip().lower().replace(" per ", "/").replace(" ", "").replace("$", "usd")
    m = re.fullmatch(r"usd/(kwh|kw|mwh|mw)", t)
    if not m and t in PHYS_NAMES:
        return PHYS_NAMES[t]
    return f"USD/{UNIT_NAMES[m.group(1)]}" if m else f"other:{t}"


def key_unit(key):
    m = re.search(r"_usd_per_(kwh|kw|mwh|mw)$", key or "", re.I)
    return f"USD/{UNIT_NAMES[m.group(1).lower()]}" if m else None


def placed_numbers(sources):
    """(value, unit or None, or "mixed") for every number of every source that parses as JSON."""
    out = []

    def walk(x, unit, key):
        if isinstance(x, bool) or x is None:
            return
        if isinstance(x, (int, float)):
            out.append((float(x), key_unit(key) or unit))
        elif isinstance(x, dict):
            own = None
            if isinstance(x.get("unit"), str):
                own = norm_unit(x["unit"])
            elif isinstance(x.get("units"), list) and x["units"]:
                own = norm_unit(x["units"][0]) if len(x["units"]) == 1 else "mixed"
            for k, v in x.items():
                walk(v, own or unit, k)
        elif isinstance(x, list):
            for v in x:
                walk(v, unit, key)

    for s in sources:
        try:
            walk(json.loads(s), None, None)
        except (ValueError, TypeError):
            continue
    return out


def unit_mismatches(answer, sources):
    """Figures stated in a money unit that every matching tool number gives in another unit."""
    text = answer.replace("−", "-")
    placed = placed_numbers(sources)
    bad = []
    for m in NUM.finditer(text):
        if is_name(text, m.start(2)):
            continue
        u = UNIT_AFTER.match(text[m.end():m.end() + 40])
        p = PHYS_AFTER.match(text[m.end():m.end() + 12])
        if u and (u.group(1) or MONEY_BEFORE.search(text[max(0, m.start() - 5):m.start()])):
            said = f"USD/{UNIT_NAMES[u.group(2).lower()]}"
        elif p and not MONEY_BEFORE.search(text[max(0, m.start() - 5):m.start()]):
            said = PHYS_NAMES[p.group(1).lower()]   # session 1144: percent and MW
        else:
            continue   # no unit judged here (MWh, MWh per MW, USD per MW-month)
        whole, frac = m.group(2), m.group(3) or ""
        v, d = float(whole.replace(",", "") + frac), (len(frac) - 1 if frac else 0)
        tol = 0.5 * 10 ** (-d) + 1e-9
        hits = [unit for p, unit in placed if abs(abs(p) - abs(v)) <= tol]
        # session 1144: a percent or an MW figure is judged only against tool numbers in a unit the check knows
        if said in ("pct", "MW") and not all(h in KNOWN_UNITS for h in hits):
            continue
        if hits and all(h not in (None, "mixed") for h in hits) and said not in hits:
            gave = ", ".join(sorted({h.replace("other:", "") for h in hits}))
            s = f"{v:.{d}f} {said} (the tools gave it in {gave})"
            if s not in bad:
                bad.append(s)
    return bad


# ------------------------------------------------------------------ the loop

def why_refused(bad=(), units=(), uncited=(), no_cite=False, more=()):
    """Session 1111: why a draft was refused, in one sentence with no figure in it (the reader is told what failed,
    never the untraced number). The same words as site/lib/chat/ask.ts whyRefused."""
    parts = []
    if bad:
        parts.append("a figure in it was in no query result" if len(bad) == 1 else "figures in it were in no query result")
    if units:
        parts.append("a figure was stated in a unit no query gave it in" if len(units) == 1 else "figures were stated in a unit no query gave them in")
    if uncited:
        parts.append("it cited a table no query read")
    if no_cite:
        parts.append("it was empty or cited nothing")
    if more and not parts:
        parts.append("it failed this chat's own checks")
    if not parts:
        return ""
    body = parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]
    return f"Why: the draft was checked twice and {body}."


# Session 1146: the general chat's conversation, read lines and refusal's nearest tables, as the site's
# (site/lib/chat/history.ts, ask.ts readsOf, tools.ts nearestFor), so the CLI and the evaluation's own loop answer as
# the site does. The conversation's words are Ask ERCOT's (warehouse/chat/ercot.py HISTORY_HEAD, HISTORY_TURN).
GENERAL_HISTORY_HEAD = "The conversation so far, oldest first. The new question continues it."
GENERAL_HISTORY_TURN = "Earlier question {n}: {question}\nYour answer: {answer}\nQueries you ran: {queries}"
GENERAL_MAX_HISTORY, GENERAL_MAX_ANSWER = 3, 1500
READ_KEYS = ("entity", "variable", "start", "end", "aggregation", "group_by", "tz")


def clean_turns(raw):
    """As site/lib/chat/history.ts cleanTurns: the last three turns with a question and an answer, their reads as
    compact queries, their cited tables."""
    if not isinstance(raw, list):
        return []
    out = []
    for h in raw[-GENERAL_MAX_HISTORY:]:
        if not isinstance(h, dict):
            continue
        q, a = str(h.get("question") or "").strip()[:500], str(h.get("answer") or "").strip()[:GENERAL_MAX_ANSWER]
        if not q or not a:
            continue
        queries = []
        for x in (h.get("reads") if isinstance(h.get("reads"), list) else [])[:8]:
            if isinstance(x, dict) and isinstance(x.get("table"), str):
                j = json.dumps(x, sort_keys=True, separators=(",", ":"))
                if len(j) <= 1200:
                    queries.append(f"query {j}")
        tables = [str((c or {}).get("table") or "") for c in (h.get("citations") or []) if isinstance(c, dict)]
        out.append({"question": q, "answer": a, "queries": queries, "tables": [t for t in tables if re.fullmatch(r"[a-z][a-z0-9_]*", t)]})
    return out


# Session 5256 (chain 238), as site/lib/chat/refused.ts refusedRead: a tool's error that refuses the table itself (not in
# the live set, held for a license, MISO's pause), told from any other tool error. An answer's citation of a table refused
# and never read is a citation of a table no tool read: list_tables naming it does not make it the source of an answer.
REFUSED_READ = re.compile(r"is not in this site's live set|license needed|MISO is paused")


def refused_read(error):
    return isinstance(error, str) and bool(REFUSED_READ.search(error))


def tables_named(name, args):
    """As refused.ts tablesNamed: the tables a call names (a query's or a description's own, a compare's two)."""
    a = args if isinstance(args, dict) else {}
    one = lambda x: [x["table"]] if isinstance(x, dict) and isinstance(x.get("table"), str) else []  # noqa: E731
    return one(a) if name in ("query", "describe_table") else one(a.get("a")) + one(a.get("b")) if name == "compare" else []


def refused_whole(error, tables):
    """As refused.ts refusedWhole: the table a tool's error refuses whole, among those the call named (not in the live
    set, or held whole for a license). None for any other error: MISO's pause and a held grid refuse rows, not the table."""
    if not isinstance(error, str):
        return None
    return next((t for t in tables if error.startswith(f"table {t} is not in this site's live set") or error.startswith(f"table {t} is license needed")), None)


def refused_again_note(table, words):
    """As refused.ts refusedAgainNote: what a later call that names a table already refused whole is answered with."""
    return f"table {table} was already refused for this question and no call can read it: do not ask it again. {words}"


# Session 5276 (chain 256), as site/lib/chat/refused.ts: a refusal's fixed words, by the loop. Rule 3 asks for the words
# "not in the warehouse"; a held table's refusal says "license needed" and MISO's "paused". Two of the 135 refusals for
# want of a figure in the stored runs carried none of the three (oi09 of 13 November 2026, gp02 of 14 November), each
# right in substance. A refusal of the general chat that carries none is given the first, before the model's own words.
REFUSAL_WORDS = ("not in the warehouse", "license needed", "paused")
REFUSAL_FIRST = "Not in the warehouse."


def with_refusal_words(answer):
    """A refusal's text with its fixed words: as it is when it carries one of REFUSAL_WORDS, else REFUSAL_FIRST before it."""
    low = (answer or "").lower()
    return answer if any(w in low for w in REFUSAL_WORDS) else f"{REFUSAL_FIRST} {(answer or '').strip()}".strip()


# Session 6106 (chain 280): a refusal states no figure, and a held table is said to be held. The whole platform set asked
# once more on 14 November 2026 (134 questions, docs/reviews/ask-eval-2026-11-13.md) had two answers not right:
#
#   pw13  asked ERCOT's peak demand of the summer of 2028, the chat refused rightly ("Not in the warehouse. It holds no
#         forecast") and went on: "The only peak figure I found is a past one: ERCOT's 2025 peak demand was 83,597 MW".
#         The figure was fetched and cited, and rule 3 says a refusal states no numbers: a reader of a refusal must not
#         be left with a figure that answers another question. Of the 124 refusals in the stored runs of the site's
#         loop it is the only one that states a figure. A draft that refuses and states a figure is sent back once, as a
#         draft with an untraced number is (refusal_figures; a number the question itself holds is the asker's).
#   pj08  asked the MW active in ISO New England's queue, the chat was refused ISO-NE's own table (license needed), said
#         so in its own words ("is held because it needs a license") and answered from Berkeley Lab's public table. The
#         license file allows that table; the hold's fixed words were missing. An answer written after a table was
#         refused as license needed, and that does not carry the words, is given them by the loop (with_hold_words),
#         nothing of the model's changed: as a refusal is given its words (session 5276).
#
# For the general chat only, as with_refusal_words. The same in site/lib/chat/refused.ts (refusalFigures, withHoldWords).
REFUSAL_FIGURE = ("a refusal that states a figure ({figures}): rule 3 says a refusal states no numbers. Remove it, or, if a tool result holds "
                  "what the question asks for, answer the question with not_in_warehouse false")
HOLD_WORDS = "license needed"


def refusal_figures(answer, question=""):
    """The figures a refusal states, as written: a number with decimals, or a whole number of 1,000 or more that is not
    a year (1900 to 2100), as the evaluation's grader tells a figure in a refusal (eval_s267.py grade). A number the
    question holds, a name's digits (EIA-930) and a list marker are not figures of the answer."""
    text = (answer or "").replace("−", "-")
    asked = {abs(v) for v, _ in numbers(question or "")}
    marks = list_markers(text)
    out = []
    for m in NUM.finditer(text):
        whole, frac = m.group(2), m.group(3) or ""
        if is_name(text, m.start(2)):
            continue
        v = float(whole.replace(",", "") + frac)
        if v in asked or v in marks:
            continue
        if frac or (v >= 1000 and not 1900 <= v <= 2100):
            s = whole + frac
            if s not in out:
                out.append(s)
    return out


def held_tables(refused_words):
    """The tables a tool refused as license needed, from the loop's record of the tables refused whole and the words."""
    return sorted(t for t, w in (refused_words or {}).items() if isinstance(w, str) and w.startswith(f"table {t} is {HOLD_WORDS}"))


def with_hold_words(answer, held):
    """An answer written after a table was refused as license needed: as it is when it carries the words, else a fixed
    sentence that names the table before it."""
    # session 6166 (chain 282): only a held table the answer itself names. Asked about wildfires (questions_unlisted.yaml,
    # ul12), the chat touched news_index on its way, and its refusal opened "news_index: license needed, so no figure of
    # it is given here": true, and beside the point. The cases the sentence was made for name the table (pj08, l02)
    low = (answer or "").lower()
    held = [t for t in held if t.lower() in low]
    if not held or HOLD_WORDS in low:
        return answer
    return f"{', '.join(held)}: {HOLD_WORDS}, so no figure of {'it' if len(held) == 1 else 'them'} is given here. {(answer or '').strip()}".strip()


# Session 6109 (chain 280): an answer that stops in the middle of a sentence. The lab's twenty asked through the site's loop
# on 14 November 2026: l02 (the largest power purchase agreement of 2026) was refused energy_deals, a table held for a
# license, and the answer that reached the reader was "This is not in the warehouse. The energy_deals table, which holds
# power purchase agreements, is held for a license (": the model closed the answer's string where it meant to quote the
# hold's words. One of the 888 stored answers ends so. Two mends, in both loops:
#   the draft   a draft whose answer ends on an opening bracket, a comma, a colon or a semicolon is sent back once, as a
#               draft with an untraced number is (cut_short)
#   the words   a refusal written after a table was refused as license needed is given the hold's words too, as an answer
#               is since session 6106 (with_hold_words): "not in the warehouse" alone says the warehouse lacks what it holds
# The same in site/lib/chat/refused.ts (cutShort, CUT_SHORT).
CUT_SHORT = ("an answer that stops in the middle of a sentence: write the whole answer again, as plain sentences, with no double "
             "quotation marks inside it")


def cut_short(answer):
    """Whether an answer stops in the middle of a sentence: its last character is an opening bracket, a comma, a colon or
    a semicolon. An empty answer is another check's."""
    t = (answer or "").rstrip()
    return bool(t) and t[-1] in "([{,:;"


# Session 6133 (chain 281), as site/lib/chat/refused.ts unlistedNamed and withUnlistedWords: the loop names a table of
# the record the chat cannot read. With the tools' words (session 6113) and the hint at the head of the list (session
# 6132) in place, two of three refusals about such tables still read "I found no table of forecast-tool parameters", or
# were answered from a neighbour table, where the ERW's record holds the table by that very name and this chat cannot
# read it. When a question's own words hold every word of the name of a table of the record that the list did not show,
# and the refusal does not name that table, the loop says what it is, before the model's own sentence.
def _stem(w):
    if len(w) > 4 and w.endswith("ies"):
        return w[:-3] + "y"
    if len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
        return w[:-1]
    return w


def unlisted_named(question, names):
    """The tables, among `names`, whose every word is a word of the question (plurals folded; a name of three words or
    more, so that a short name is not found by chance): those with the most words, at most two, in the names' order."""
    have = {_stem(w) for w in re.sub(r"[^a-z0-9]+", " ", (question or "").lower()).split()}
    found = []
    for t in sorted(names):
        words = [_stem(w) for w in t.split("_") if w]
        if len(words) >= 3 and all(w in have for w in words):
            found.append((len(words), t))
    most = max([n for n, _ in found] + [0])
    return [t for n, t in found if n == most][:2]


def with_unlisted_words(answer, tables, verdict_of):
    """A refusal with the unreadable tables it does not name said first: one sentence a table, by the license record's word."""
    low = (answer or "").lower()
    said = [f"Not in the warehouse this chat reads: {t} is a table of the ERW's record that it cannot read, because "
            + ("it is not loaded here" if verdict_of(t) == "public" else f"its license is not settled ({HOLD_WORDS})") + "."
            for t in tables if t.lower() not in low]
    return f"{' '.join(said)} {(answer or '').strip()}".strip() if said else answer


def unlisted_tables(results, verdicts):
    """The names of the record's tables that the answer's own list did not show: every name of `verdicts` that no
    list_tables result of the answer holds. Empty when the answer never listed the tables whole (no call with no
    filter): a filtered list leaves most tables out, and nothing can then be said of what the site does not list."""
    listed, whole = set(), False
    for r in results:
        if r.get("tool") != "list_tables" or r.get("is_error") or r.get("isError") or not isinstance(r.get("out"), dict):
            continue
        whole = whole or not (r.get("input") or {})
        listed |= {t.get("table") for t in r["out"].get("tables") or [] if isinstance(t, dict)}
    return sorted(set(verdicts) - listed) if whole else []


# Session 6136 (chain 281): the list says which table the question names and this site cannot read. The hint at the
# head of the list (session 6132) and the loop's sentence (session 6133) made the refusals right and plain; the cost
# stayed: of the first eight questions about the forecast tool's parameters asked through the site's loop, four took 8 to
# 12 tool calls looking in other tables, USD 0.15 a question. The model does not ask for a table by a name the list
# lacks. So the loop puts it into the list's own result, before the rows: the table's name and the tools' words for it
# (not_listed_words), exactly as a call that named the table would have been answered, and the table counts as refused
# whole from then on. As site/lib/chat/refused.ts withAskedAbout.
ASKED_ABOUT = ("an answer to a question about {tables}, which this site cannot read: figures of another table do not answer it. Answer with "
               "not_in_warehouse true, naming the table and why it cannot be read, and state no figure")


def unlisted_of(names, catalogued):
    """Session 6166 (chain 282), as refused.ts unlistedOf: the record's tables the catalogue does not list, whatever filter
    the model gave the list (ul05 of questions_unlisted.yaml listed CAISO's tables alone and took ten tool calls)."""
    have = set(catalogued)
    return sorted(n for n in names if n not in have)


def with_asked_about_names(out, question, unlisted, verdicts, words_of):
    """with_asked_about over the names the catalogue lacks, known from the tools and not from the list's rows."""
    named = unlisted_named(question, unlisted)
    if not named:
        return out, {}
    told = {t: words_of(t, (verdicts.get(t) or [None])[0]) for t in named}
    first = {k: out[k] for k in ("n_tables",) if k in out}
    rest = {k: v for k, v in out.items() if k != "n_tables"}
    return {**first, "asked_about_not_listed": [{"table": t, "cannot_be_read": w} for t, w in told.items()], **rest}, told


def with_asked_about(out, question, list_input, verdicts, words_of):
    """(the list's result with asked_about_not_listed before its rows, {table: the words said of it}). The result is
    as it was, and the dict empty, when the list was filtered or the question names no table the list lacks."""
    named = unlisted_named(question, unlisted_tables([{"tool": "list_tables", "input": list_input, "out": out, "is_error": False}], verdicts))
    if not named:
        return out, {}
    told = {t: words_of(t, (verdicts.get(t) or [None])[0]) for t in named}
    first = {k: out[k] for k in ("n_tables",) if k in out}
    rest = {k: v for k, v in out.items() if k != "n_tables"}
    return {**first, "asked_about_not_listed": [{"table": t, "cannot_be_read": w} for t, w in told.items()], **rest}, told


def reads_of(name, args):
    """As site/lib/chat/ask.ts readsOf: what one query or compare read, never a figure."""
    def one(a):
        if not isinstance(a, dict) or not isinstance(a.get("table"), str):
            return []
        r = {"table": a["table"]}
        r.update({k: a[k] for k in READ_KEYS if isinstance(a.get(k), str) and a[k]})
        return [r]
    if name == "query":
        return one(args)
    if name == "compare":
        return one((args or {}).get("a")) + one((args or {}).get("b"))
    return []


# Session 6136 (chain 281): the fresh read for three audiences. Sixty stored replies were read as a trader, a project
# developer and an AI lab's energy team would read them (20 each, 14 November 2026; docs/reviews/ask-eval-2026-11-13.md):
# every one right, and 16 gave a date as the tool writes it (2026-11-05), 6 spoke of a row's label ("the row labelled
# 2026-09-01"), 4 of the tools ("the compare tool's result"), 3 wrote a price past the cent. The date is the loop's to
# write, after every check has run on the text as the model wrote it: a day written 2026-11-05 becomes 5 November 2026.
# A time stamp (2026-10-27T04:15Z), a month (2026-11) and digits inside a name are left as they are. The other three are
# rule 12 of the prompt. For the general chat; Ask ERCOT writes its times by its own rule (session 168).
# As site/lib/chat/refused.ts plainDates.
MONTH_NAMES = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
ISO_DAY = re.compile(r"(?<![\w:/.-])(\d{4})-(\d{2})-(\d{2})(?![\w:-])")


def plain_dates(text):
    """A text with each day written 2026-11-05 written 5 November 2026. A date that is not one (month 13, day 0 or 32)
    is left as it is."""
    def repl(m):
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        return f"{d} {MONTH_NAMES[mo - 1]} {y}" if 1 <= mo <= 12 and 1 <= d <= 31 else m.group(0)
    return ISO_DAY.sub(repl, text or "")


def nodash(text):
    """An em dash becomes " - "; since session 2226 (chain 152) an en dash becomes "-" too (a span of years, "2015-2025"),
    as the site's nodash: the repository writes neither in any file, and a stored run holds every answer."""
    return text.replace(chr(0x2014), " - ").replace("  -  ", " - ").replace(chr(0x2013), "-")


# Chain 1010, AIE-13: Ask runs on one named model, the one its stored evaluation records name and the price table
# prices. A newer model in the API's list changes nothing until this line does (then: a row in
# warehouse/config/model_prices.yaml, an evaluation run, and --export-spec, which carries the name to the site).
ASK_MODEL = "claude-sonnet-5-5"


def pick_model(client):
    """ASK_MODEL, after a look that the API still lists it. The list chooses nothing."""
    if ASK_MODEL not in {m.id for m in client.models.list()}:
        raise RuntimeError(f"the models list does not hold {ASK_MODEL}: name the model to use in ASK_MODEL "
                           "(warehouse/chat/ask.py), price it, and export the spec")
    return ASK_MODEL


def api_key():
    k = os.environ.get("ANTHROPIC_API_KEY")
    if not k:
        from dotenv import dotenv_values
        k = dotenv_values(os.path.join(ROOT, ".env")).get("ANTHROPIC_API_KEY")
    if not k:
        raise SystemExit("ANTHROPIC_API_KEY is not set (environment or .env)")
    return k.strip()


def call_key(name, args):
    """Session 2222 (chain 152), as site/lib/chat/stages.ts callKey: a tool call as one string, its arguments with their
    keys in order, so two calls with the same key ask the same thing."""
    return f"{name} {json.dumps(args if args is not None else {}, sort_keys=True, separators=(',', ':'), default=str)}"


REPEAT_NOTE = "this exact call was already made for this question and its result is above: answer from it; do not call it again"

# Session 5272 (chain 256): a model call that ends at its output limit. The model's thinking counts toward MAX_TOKENS
# whether or not its text is returned, so a call can spend the whole limit thinking and write nothing. On 14 November
# 2026 three askings of the platform set ended so (gp01 once, po05 twice: at effort high and at medium, under eleven
# rules and under ten), each with its figure already in a tool result; the recorded response is one thinking block and no
# text. Both loops threw on it: the reader got an error and the question's cost was spent (USD 0.27 to 0.31). Now the
# cut-off reply is dropped, the model is told once, in these words, and its next call may only write; cut off again, the
# question ends in CUT_OFF_ANSWER, which states no figure. The same words in the site's loop (spec.json cut_off...).
CUT_OFF = ("Your last reply was cut off at the output limit before anything was written, so none of it was kept. Do not start "
           "over and do not call a tool: write the answer now, briefly, from the tool results above, in the same JSON format. "
           "If the results do not hold what the question asks, answer \"not in the warehouse\" and say what is missing.")
CUT_OFF_ANSWER = ("No answer was written: the model reached its output limit twice before writing one, so nothing is stated here. "
                  "Try asking for one value, one table and one period at a time.")
CUT_OFF_WHY = "Why: the reply was cut off at the model's output limit twice, before any answer was written."


def cost_usd(model, usage):
    """Session 30: at the prices of warehouse/config/model_prices.yaml, cache reads at their own price."""
    return llm.usd(model, {"input": usage["input"], "output": usage["output"], "cache_read": usage["cache_read"],
                           "cache_write": usage["cache_write"], "cache_write_1h": 0, "web_searches": 0})


class Asker:
    # Session 92: what a profile of the loop may replace (warehouse/chat/ercot.py is the first). The defaults are the
    # general chat's, unchanged: the same schema, tools and effort, no extra check, nothing added to the record.
    schema = ANSWER_SCHEMA
    effort = EFFORT
    retry = RETRY

    def tool_list(self):
        return tools.TOOLS

    def opening(self, question, today, context=None, history=None):
        """The first message. `context` is the view a reader opened the chat from (a profile's), `history` the
        conversation so far (session 1146: the general chat's too, as the site's); with none, as it always was."""
        now = f"Today is {today} (UTC).\n\nQuestion: {question}"
        past = clean_turns(history)
        if not past:
            return now
        parts = [GENERAL_HISTORY_HEAD] + [GENERAL_HISTORY_TURN.format(n=i + 1, question=t["question"], answer=t["answer"], queries="; ".join(t["queries"]) or "none")
                                          for i, t in enumerate(past)]
        return "\n\n".join(parts) + "\n\n" + now

    def tag(self, name, args, out, n):
        """Called with every tool result before the model sees it; a profile may mark it (a result id)."""
        return out

    def extra_problems(self, draft, results):
        """Further reasons to send a draft back, as text for the retry message."""
        return []

    def extra_sources(self, context, history=None):
        """Texts whose numbers count as given, beside the question and the tool results (session 1146: an earlier
        answer's, checked when it was written)."""
        return [x for t in clean_turns(history) for x in [t["answer"], *t["queries"]]]

    def known_tables(self, history):
        """Tables an earlier answer of the conversation read and cited: citing one again is not citing a table unread."""
        return {x for t in clean_turns(history) for x in t["tables"]}

    def finish(self, record, results):
        """Called once with the final record; a profile adds to it (the series behind a chart). Session 1317: the general
        chat's (and a grid's) answer carries the series it rests on, as the site's (general_series.py)."""
        if record.get("status") != "answered":
            return
        calls = [r for r in results if r["tool"] in ("query", "compare") and not r.get("is_error")
                 and not (isinstance(r.get("out"), dict) and r["out"].get("held"))]
        series = general_series.answer_series(calls, [c.get("table") for c in record.get("citations") or [] if isinstance(c, dict)])
        if series:
            record["series"] = series

    def source_texts(self, name, args, out):
        """Further texts of one tool call whose numbers count as fetched (a profile spells out the names it asked by)."""
        return []

    def __init__(self, model=None, client=None, grid=None, record_tools=False):
        self.record_tools = record_tools   # session 1111: an evaluation's record holds every tool call and its result
        self.client = client or llm.client(os.environ.get("ERW_STEP") or ("chat_grid" if grid else "chat"), api_key=api_key())
        self.model = model or pick_model(self.client)
        self.grid = grid
        tools.set_scope(grid)  # session 35: None lifts any scope
        self.system = [{"type": "text", "text": SYSTEM, "cache_control": {"type": "ephemeral"}}]
        if grid:
            g = tools.GRIDS[grid]
            self.system.append({"type": "text", "text": GRID_SYSTEM.format(ba_code=g["entity"].split(":")[1], **g)})

    def _create(self, messages, allow_tools):
        return self.client.messages.create(
            model=self.model, max_tokens=MAX_TOKENS,
            system=self.system,
            tools=self.tool_list(),
            tool_choice={"type": "auto"} if allow_tools else {"type": "none"},
            output_config={"effort": self.effort, "format": {"type": "json_schema", "schema": self.schema}},
            # session 30 (B2): automatic caching of the growing conversation (tool results), after the system's own
            cache_control={"type": "ephemeral"},
            messages=messages)

    def ask(self, question, today=None, context=None, history=None, on_event=None):
        """`history` (session 121): the conversation so far, a list of earlier records of this method, oldest first; a
        profile puts it in the first message. `on_event` is called with each thing a reader could be shown before the
        answer: {"type": "reading", "tool": ..., "table": ...} as each tool call starts."""
        t0 = time.time()
        today = today or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
        if history:
            first, given = self.opening(question, today, context, history), self.extra_sources(context, history)
        else:  # as before session 121, argument for argument
            first, given = self.opening(question, today, context), self.extra_sources(context)
        messages = [{"role": "user", "content": first}]
        usage = {"input": 0, "output": 0, "cache_write": 0, "cache_read": 0, "requests": 0}
        calls, sources, tables_read = [], [question] + given, set(self.known_tables(history) if history else ())
        unlisted = None   # session 6166: the record's tables the catalogue does not list, known at the first list
        asked_about = []   # session 6136: the tables the list told the model the question names and this site cannot read
        refused_tables, read_ok = set(), set()   # session 5256: the tables a tool refused to read, and those a call did read
        refused_whole_words = {}                 # session 5256: a table refused whole for this question, with the refusal's words
        seconds_first = None
        results = []  # session 92: every tool result, in order, for a profile's checks and its record
        # session 2222 (chain 152): the calls made so far by their key, and whether the next model call may read. The site's
        # loop has held this for Ask ERCOT since session 143 and for every chat since session 2222: a call already made for
        # this question, with the same arguments, is answered with a note and read again from nothing (g03 and g06 of
        # session 320's thirty asked the same sum six and seven times over, spending the limit of 12); it still counts
        # toward the limit, and a turn that only repeated calls has nothing new to read, so the next call must write
        ran, force_write = set(), False
        record = {"question": question, "grid": self.grid, "model": self.model, "today": today, "retried": False,
                  "first_violations": [], "request_ids": []}
        final, attempts, cut_off = None, 0, 0
        while True:
            resp = self._create(messages, allow_tools=len(calls) < MAX_TOOL_CALLS and not force_write)
            u = resp.usage
            usage["input"] += u.input_tokens
            usage["output"] += u.output_tokens
            usage["cache_write"] += u.cache_creation_input_tokens or 0
            usage["cache_read"] += u.cache_read_input_tokens or 0
            usage["requests"] += 1
            record["request_ids"].append(resp._request_id)
            messages.append({"role": "assistant", "content": resp.content})
            if seconds_first is None:
                # session 121: the model's first reply is the first thing a reader can be shown: what it went to read,
                # or the answer itself when it needed no tool
                seconds_first = round(time.time() - t0, 1)
            if resp.stop_reason == "tool_use":
                answers = []
                fresh, blocks = 0, 0
                for b in resp.content:
                    if b.type != "tool_use":
                        continue
                    blocks += 1
                    key = call_key(b.name, b.input)
                    if len(calls) >= MAX_TOOL_CALLS:
                        out, err = {"error": f"tool call limit ({MAX_TOOL_CALLS}) reached; answer now"}, True
                    elif any(t in refused_whole_words for t in tables_named(b.name, b.input)):
                        # session 5256: a table refused whole is not asked again, whatever the call: a note, counted, no record
                        ran.add(key)
                        again = next(t for t in tables_named(b.name, b.input) if t in refused_whole_words)
                        out, err = {"note": refused_again_note(again, refused_whole_words[again])}, False
                        calls.append({"tool": b.name, "input": b.input, "is_error": False, "result_chars": 0, "repeat": True})
                    elif key in ran:
                        # session 2222: nothing is read; the note is no source and no record, and the call is counted
                        out, err = {"note": REPEAT_NOTE}, False
                        calls.append({"tool": b.name, "input": b.input, "is_error": False, "result_chars": 0, "repeat": True})
                    else:
                        ran.add(key)
                        fresh += 1
                        if on_event:
                            on_event({"type": "reading", "tool": b.name, "table": b.input.get("table") if isinstance(b.input, dict) else None})
                        out, err = tools.run(b.name, b.input)
                        if type(self) is Asker and b.name == "list_tables" and not err and isinstance(out, dict) and tools.live_only():
                            # session 6136: the list itself says, first, which table of the record the question names and
                            # this site cannot read, in the tools' own words for it; the table counts as refused whole
                            unlisted = unlisted_of(tools.verdicts(), tools.catalogued_names())   # session 6166: whatever the list's filter
                            out, told = with_asked_about_names(out, question, unlisted, tools.verdicts(), tools.not_listed_words)
                            for t, words in told.items():
                                refused_whole_words.setdefault(t, words)
                                refused_tables.add(t)
                                if t not in asked_about:
                                    asked_about.append(t)
                        out = self.tag(b.name, b.input, out, len(calls) + 1)
                        results.append({"tool": b.name, "input": b.input, "out": out, "is_error": err})
                        text = json.dumps(out, default=str)
                        calls.append({"tool": b.name, "input": b.input, "is_error": err,
                                      "result_chars": len(text)})
                        sources += [text, json.dumps(b.input)] + self.source_texts(b.name, b.input, out)
                        for key in ("table",):
                            if isinstance(out, dict) and out.get(key):
                                tables_read.add(out[key])
                        # session 5256: the tables this call named, refused (not in the live set, held, paused) or read
                        named = tables_named(b.name, b.input)
                        if err and refused_read(out.get("error") if isinstance(out, dict) else None):
                            refused_tables.update(named)
                        whole = refused_whole(out.get("error") if isinstance(out, dict) else None, named) if err else None
                        if whole:
                            refused_whole_words[whole] = out["error"]
                        if not err:
                            read_ok.update(named)
                        if isinstance(out, dict):
                            for sub in ("a", "b"):
                                if isinstance(out.get(sub), dict) and out[sub].get("table"):
                                    tables_read.add(out[sub]["table"])
                            if b.name == "list_tables":
                                tables_read.update(r["table"] for r in out.get("tables", []))
                    answers.append({"type": "tool_result", "tool_use_id": b.id,
                                    "content": json.dumps(out, default=str), "is_error": err})
                messages.append({"role": "user", "content": answers})
                if blocks and fresh == 0:
                    force_write = True
                continue
            if resp.stop_reason == "refusal":
                final = {"answer": REFUSAL, "citations": [], "not_in_warehouse": False}
                record["status"] = "model_refusal"
                break
            if resp.stop_reason == "max_tokens":
                # session 5272: a reply cut off at the output limit (CUT_OFF, above). It is not kept: a thinking block cut
                # short is no turn of the conversation. Once, the model is told so and the next call may only write; a
                # second cut-off ends the question in words that say what happened, with no figure and no error
                messages.pop()
                cut_off += 1
                record["cut_off"] = cut_off
                if cut_off == 1:
                    messages.append({"role": "user", "content": CUT_OFF})
                    force_write = True
                    continue
                final = {"answer": CUT_OFF_ANSWER, "citations": [], "not_in_warehouse": False}
                record["status"] = "refused_unverified"
                record["why"] = CUT_OFF_WHY
                break
            if resp.stop_reason != "end_turn":
                raise RuntimeError(f"stop_reason {resp.stop_reason} (request {resp._request_id})")
            text = "".join(b.text for b in resp.content if b.type == "text")
            try:
                draft = json.loads(text)
            except json.JSONDecodeError:
                raise RuntimeError(f"final message is not JSON: {text[:200]}")
            bad = unverified(draft["answer"], sources)
            units = unit_mismatches(draft["answer"], sources)   # session 1110
            cited = [c["table"] for c in draft.get("citations", [])]
            # session 5256: an answer's citation of a table refused and never read is of a table no tool read; a refusal
            # may still name what it was refused
            uncited_tables = [t for t in cited if t not in tables_read
                              or (not draft.get("not_in_warehouse") and t in refused_tables and t not in read_ok)]
            # session 35: an answer that is empty, or cites nothing, is not an answer (the grid check's CAISO question
            # came back empty and uncited after eight tool calls, and passed); "not in the warehouse" needs no citation
            no_cite = not draft.get("not_in_warehouse") and (not cited or not draft["answer"].strip())
            more = self.extra_problems(draft, results)
            if draft.get("not_in_warehouse") and type(self) is Asker:
                # session 6106: a refusal states no figure (the question's own numbers are the asker's)
                figures = refusal_figures(draft["answer"], question)
                if figures:
                    more = list(more) + [REFUSAL_FIGURE.format(figures=", ".join(figures))]
            if type(self) is Asker and cut_short(draft["answer"]):
                more = list(more) + [CUT_SHORT]   # session 6109
            if type(self) is Asker and not draft.get("not_in_warehouse") and asked_about:
                # session 6136: an answer to a question about a table this site cannot read is not one
                more = list(more) + [ASKED_ABOUT.format(tables=" and ".join(asked_about))]
            if not bad and not units and not uncited_tables and not no_cite and not more:
                final = draft
                record["status"] = "not_in_warehouse" if draft.get("not_in_warehouse") else "answered"
                if draft.get("not_in_warehouse") and type(self) is Asker:
                    # session 5276: its fixed words, by the loop; session 6109: the hold's first, when a table was refused for a license
                    final = dict(draft, answer=with_refusal_words(with_hold_words(draft["answer"], held_tables(refused_whole_words))))
                    if tools.live_only():
                        # session 6133: a table of the record the question names and the list did not show is said to be one
                        named = unlisted_named(question, unlisted if unlisted is not None else unlisted_tables(results, tools.verdicts()))
                        final = dict(final, answer=with_unlisted_words(final["answer"], named, tools.verdict_of))
                elif type(self) is Asker:
                    # session 6106: an answer written after a table was refused as license needed says so in the fixed words
                    final = dict(draft, answer=with_hold_words(draft["answer"], held_tables(refused_whole_words)))
                break
            attempts += 1
            if attempts == 1:
                record["retried"] = True
                record["first_violations"] = bad + [f"unit: {u}" for u in units] + [f"cited table not read: {t}" for t in uncited_tables] \
                    + (["empty or uncited answer"] if no_cite else []) + more
                record["first_answer"] = draft["answer"]
                problems = []
                if bad:
                    problems.append("numbers in no tool result: " + ", ".join(bad))
                if units:
                    problems.append("numbers stated in a unit no tool result gives them in: " + ", ".join(units))
                if uncited_tables:
                    problems.append("cited tables no tool read: " + ", ".join(uncited_tables))
                if no_cite:
                    problems.append("an empty answer, or no citations")
                problems += more
                messages.append({"role": "user", "content": self.retry.format(problems="; ".join(problems))})
                force_write = False  # session 2222: the retry may read again, as the site's
                continue
            why = why_refused(bad, units, uncited_tables, no_cite, more)
            final = {"answer": (REFUSAL + " " + why).strip(), "citations": [], "not_in_warehouse": False}
            record["status"] = "refused_unverified"
            record["why"] = why
            record["second_violations"] = bad + [f"unit: {u}" for u in units] + [f"cited table not read: {t}" for t in uncited_tables] + more
            record["second_answer"] = draft["answer"]
            break
        # session 28: each citation's tier is the warehouse's, whatever the model copied
        for c in final.get("citations", []):
            c["tier"] = tools.provenance(c["table"]).get("tier") or c.get("tier") or ""
        record.update(final)
        # the ERW writes no em dashes in any file (CLAUDE.md): model text is normalised, as in
        # warehouse/news/score.py; the numbers and every other character are unchanged
        for k in ("answer", "first_answer", "second_answer"):
            if isinstance(record.get(k), str):
                record[k] = nodash(record[k])
        if type(self) is Asker and isinstance(record.get("answer"), str):
            record["answer"] = plain_dates(record["answer"])   # session 6136: a date in words, after every check has run
        if self.record_tools:
            record["trace"] = results
        # session 1146: what each query read, and on a refusal the tables it looked at with what each holds, as the site
        reads = []
        for r in results:
            if not r.get("is_error") and not (isinstance(r.get("out"), dict) and r["out"].get("held")):
                for x in reads_of(r["tool"], r["input"]):
                    if x not in reads:
                        reads.append(x)
        if reads:
            record["reads"] = reads
        if record.get("status") in ("not_in_warehouse", "refused_unverified") and type(self) is Asker:
            looked = list(dict.fromkeys([x["table"] for x in reads] + [r["input"].get("table") for r in results if r["tool"] == "describe_table" and isinstance(r.get("input"), dict)]))
            near = tools.nearest_for([t for t in looked if t])
            if near:
                record["nearest"] = near
        record.update({"tool_calls": len(calls), "calls": calls, "usage": usage,
                       "cost_usd": cost_usd(self.model, usage), "seconds": round(time.time() - t0, 1), "seconds_first": seconds_first})
        self.finish(record, results)
        return record


def export_spec(path):
    """The loop's definition for the site's server route (site/app/api/ask): the same
    system prompt, tools, answer schema, limits and prices, from this file only."""
    spec = {"_about": "Generated by warehouse/chat/ask.py --export-spec; do not edit by hand.",
            "system": SYSTEM, "grid_system": GRID_SYSTEM, "tools": tools.TOOLS, "answer_schema": ANSWER_SCHEMA,
            "model": ASK_MODEL,   # chain 1010, AIE-13: the one named model, for the site's loop too
            "max_tool_calls": MAX_TOOL_CALLS, "max_tokens": MAX_TOKENS, "effort": EFFORT,
            "prices": PRICES, "retry": RETRY, "refusal": REFUSAL,
            # session 5272: the words of a reply cut off at the output limit, once and twice
            "cut_off": CUT_OFF, "cut_off_answer": CUT_OFF_ANSWER, "cut_off_why": CUT_OFF_WHY,
            # session 30: the full price table (cache writes and reads) and its date, for the site's cost ledger
            "model_prices": llm.prices()["models"], "prices_as_of": llm.prices()["as_of"],
            "aggregations": tools.AGGREGATIONS, "time_groups": tools.TIME_GROUPS,
            "max_groups": tools.MAX_GROUPS, "digits": tools.DIGITS}
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(spec, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(f"wrote {path}")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Ask the ERW a question")
    ap.add_argument("question", nargs="?")
    ap.add_argument("--json", action="store_true", help="print the full record as JSON")
    ap.add_argument("--export-spec", metavar="PATH", help="write the loop definition for the site and exit")
    ap.add_argument("--grid", choices=sorted(tools.GRIDS), help="session 35: speak for one grid (its tables, rows and notes)")
    args = ap.parse_args(argv)
    if args.export_spec:
        export_spec(args.export_spec)
        return 0
    if not args.question:
        ap.error("a question is required")
    rec = Asker(grid=args.grid).ask(args.question)
    if args.json:
        print(json.dumps(rec, indent=2, default=str))
        return 0
    print(rec["answer"])
    for c in rec["citations"]:
        print(f"  [{c['table']}] source {c['source_report']}; {c['data_version']}"
              + (f"; tier {c['tier']}" if c.get("tier") else ""))
    u = rec["usage"]
    cost = "unknown (model not in PRICES)" if rec["cost_usd"] is None else f"USD {rec['cost_usd']:.4f}"
    print(f"\nstatus {rec['status']}; model {rec['model']}; tool calls {rec['tool_calls']}; "
          f"requests {u['requests']}; tokens in {u['input']} out {u['output']} cache write "
          f"{u['cache_write']} cache read {u['cache_read']}; cost {cost}; {rec['seconds']} s"
          + ("; retried after: " + ", ".join(rec["first_violations"]) if rec["retried"] else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
