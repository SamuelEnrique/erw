"""Research answer: the waits for a grid connection that public documents state for a large load, grid by grid.

Chain 910 (session 23037, 14 December 2026: the fourth thirty's fc08 and the fifth's gc07). The ERW's table of large-load
statements whose source document is public (large_load_public, docs/methods/large_load_public.md: facts with a link and no
quoted text, public by the owner's ruling of 14 October 2026). Read: the rows of one grid, ERCOT, CAISO or the Southwest
Power Pool, that state a duration (row_kind wait), that the table marks as a load's wait (wait_counted yes) and that are
about large loads, not every distribution project (load_scope). Each statement is listed as its document writes it
(duration_as_stated) with who stated it, the document's date, the ERW's reading of it (wait_basis: measured, expected, a
general statement, or what happened with no duration written) and the ERW's stage class; the card counts the statements,
their documents and their entities, and combines no durations: no sum, no mean, no median, no range and no ranking,
because the entities count differently and a document often states a total and its parts (the table's header).

What it is not: a figure measured by the ERW, a wait tied to a load's size, a count or the MW of the loads waiting, or a
forecast of how long a load asked about today would wait. Each of those is refused by name. The rows of the grids held
for a license (PJM, NYISO, MISO, ISO-NE) are never read, and neither are the rows the table places on more than one grid
or on none of the seven. Texas is read as ERCOT's grid and California as CAISO's; a question naming any other state or
city is refused by the engine as a place before this answer is asked (and here too, should it arrive), because the
answer is by grid and a count by state inside a held grid would give that grid's count.
"""

import os
import re

import engine_places as ep
from research_common import NoData, callout, do_file, read_table, table_line

NAME = "large_load_waits_stated"
TITLE = "THE WAITS FOR A GRID CONNECTION THAT PUBLIC DOCUMENTS STATE FOR A LARGE LOAD"
ASKS = ("What waits for a grid connection do public filings state for large loads in ERCOT, in CAISO or in the Southwest Power Pool (each "
        "statement listed as written and counted; no durations are combined)?")
EXAMPLE = "What waits for a grid connection do public filings state for large loads in ERCOT?"
# four groups, so that a large load's wait comes here and not to the answers of the generators' queue: the thing (a load, a data center),
# that it is a large one (large, a size in MW, a data center), a word of waiting, and a word of the connection
MATCH = [("load", "data center", "datacenter", "data centre", "data-center", "datacentre"),
         ("large", " mw ", "-mw ", "megawatt", "gigawatt", " gw ", "-gw ", "data center", "datacenter", "data centre", "data-center", "datacentre",
          "hyperscale", "big load"),
         ("wait", "how long", "how soon", "how quickly", "how fast", "delay", "timeline", "lead time", "time to connect", "time to interconnect",
          "time to energiz", "take to", "takes to", "took to", "how many months", "how many years"),
         ("connect", "energiz", "energis", "hooked up", "hook up")]
# a generator's or a battery's connection is the queue answers' question, whatever load stands beside it
AVOID = ("solar", " wind ", "battery", "batteries", "storage", "generator", "generation project", "power plant", "nuclear", "gas plant", "price")
# the three grids' own names and no other place (the main session's word of 14 December 2026, 22:57 UTC): a state or a city outside ERCOT,
# CAISO and SPP is refused by the engine as a place before this answer is asked, as tests/test_session15210_research.py pins for Virginia
PLACES = {"ercot", "texas", "caiso", "california", "spp", "southwest power pool"}
COVERS = {"wait", "how long", "delay", "load"}
TAKES_QUESTION = True
ANY_YEAR = True       # a year, a month or a span named is refused by name in compute (the table dates a statement by its document)
ANY_MONTH = True
SPANS = True
# a size put on the load is refused by name in compute, not passed on as a condition the engine found
CONDITIONS_READ = (r"(?:larger|bigger|greater|smaller) than [\d ,.]*(?:mw|megawatts?|gw|gigawatts?)", r"at least [\d ,.]*(?:mw|megawatts?|gw|gigawatts?)",
                   r"\d[\d,]* (?:mw|megawatts?) or (?:more|larger)", r"(?:largest|biggest|smallest) (?:\w+ ){0,2}loads?")
TABLES = ["large_load_public"]
# the table is public as a whole (license_status holds no line for it, and READS is for a table with a held publisher's rows), so no
# publisher is named here. The grids read are READ_GRIDS: every other grid's row is dropped as the table is read, and the card's source
# line names the entities of the rows it read (compute writes them into the table's line)
READS = {}
READ_GRIDS = ("ercot", "caiso", "spp")      # the table's own words for them, in its column grid; no other grid's row is read
GRID_WORDS = {"ercot": ("ercot", "texas"), "caiso": ("caiso", "california iso", "california"), "spp": ("spp", "southwest power pool")}
GRID_NAME = {"ercot": "ERCOT", "caiso": "CAISO", "spp": "the Southwest Power Pool"}
GRID_S = {"ercot": "ERCOT's grid", "caiso": "CAISO's grid", "spp": "the Southwest Power Pool's grid"}
READ_AS = {"ercot": "Texas is read as ERCOT's grid: a statement by a Texas utility that is not on ERCOT's grid is not counted here. ",
           "caiso": "California is read as CAISO's grid: a statement by a California utility that is not on CAISO's grid is not counted here. ",
           "spp": ""}
# names of the grids held for a license, and of places the engine reads as theirs: refused before this answer by the engine, and here too
HELD_WORDS = tuple(sorted(set(ep.HELD) | {"pjm", "iso ne", "new york iso", "midcontinent iso"}, key=len, reverse=True))
CSV_NAME = "erw_2026_research_large_load_waits_stated.csv"
HELD_GRID_NAMES = {"pjm": "PJM", "miso": "MISO", "nyiso": "NYISO", "isone": "ISO-NE", "iso ne": "ISO-NE", "ny": "NY", "nyc": "NYC",
                   "new york iso": "the New York ISO", "midcontinent iso": "the Midcontinent ISO"}
# the table's word for the ERW's reading of a statement, its key in numbers(), its words in a list of statements, its words after a count
BASIS = (("measured", "measured", "measured", "measured"), ("expected", "expected", "expected", "expected"),
         ("general statement", "general_statement", "a general statement", "general"),
         ("what happened, no duration written", "no_duration_written", "what happened, with no duration written", "with no duration written"))
STAGES = ("1 request or inquiry", "2 study or engineering", "3 financial commitment", "4 signed service agreement", "5 under construction or energized", "none")
MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
LISTED_MAX = 4        # where no statement is measured, the first sentence lists them all when they are this few
OTHER_ANSWER = ("How much of the large load ERCOT has approved to energize was drawing power at its joint peak, in the latest report and a year "
                "before?")      # large_loads_texas_peak_share's own question (its EXAMPLE)
TAKES = f'The question this answer takes: "{EXAMPLE}"'

SIZE = re.compile(r"(?<![a-z0-9])\d[\d ,.]*(?:mw|megawatts?|gw|gigawatts?|mva|kw|kilowatts?)(?![a-z0-9])")
SIZE_WORDS = (" by size ", " its size ", " of that size ", " this size ", " load s size ", " size of the load ", " per mw ", " per megawatt ", " by mw ",
              " smaller load", " larger load", " bigger load", " largest ", " biggest ", " smallest ", " gigawatt scale ", " depending on size ")
_NOT_A_THING = r"(?!waits?\b|statements?\b|filings?\b|documents?\b|figures?\b|durations?\b|months?\b|years?\b|days?\b|weeks?\b)"
COUNT = re.compile(r"\bhow many (?:" + _NOT_A_THING + r"[a-z0-9]+ ){0,3}(?:loads?|data cent(?:er|re)s?|datacenters?|customers?|projects?|requests?|"
                   r"applications?|mw|megawatts?|gw|gigawatts?)\b|"
                   r"\bhow much (?:" + _NOT_A_THING + r"[a-z0-9]+ ){0,3}(?:load|mw|megawatts?|gw|gigawatts?|capacity|demand)\b|"
                   r"\bnumber of (?:" + _NOT_A_THING + r"[a-z0-9]+ ){0,3}(?:loads?|data cent(?:er|re)s?|datacenters?|customers?|projects?|requests?|applications?)\b|"
                   r"\bhow many (?:are|were|is|sit|stand) (?:still )?(?:waiting|queued|in (?:the|its|that) queue)\b|"
                   r"\bhow big\b|\badd up\b|\btotal (?:mw|megawatts?|gw|gigawatts?|load|demand|capacity)\b|"
                   r"\b(?:size|length) of (?:[a-z]+ ){0,4}(?:queue|backlog|pipeline)\b")
COMBINE = re.compile(r"\b(median|mean|average|averages|averaged|typical|typically|usual|usually|normal|normally|range|longest|shortest|fastest|slowest|"
                     r"quickest|maximum|minimum|most common|rank|ranked|ranking|sum|summed|altogether|overall wait)\b")
FORECAST = re.compile(r"\b(will|forecast\w*|predict\w*|projected|projection\w*|in the future|going to|from now|next (?:year|decade|summer|winter|month)|"
                      r"by (?:19|20)\d\d)\b")
OWN = re.compile(r"\b(my|our)\b|\b(?:would|will|should|could|can|do|did) (?:i|we)\b")
PERIOD = re.compile(r"\bsince (?:[a-z]+ ){0,3}(?:19|20)\d\d\b|\b(?:19|20)\d\d\b|"
                    r"\b(?:january|february|march|april|june|july|august|september|october|november|december)\b|\bsince\b|"
                    r"\b(?:last|past|this|previous) (?:\d+ |two |three |four |five |six |seven |eight |nine |ten |twelve )?(?:years?|months?|quarters?)\b")


def norm(question):
    return " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())).strip() + " "


def _taken_out(q, words_):
    """(the words of `words_` found in q as whole words, the longest first; q with them blanked), so that "mexico" is not read inside "new mexico"."""
    found = []
    for wd in sorted(words_, key=len, reverse=True):
        if f" {wd} " in q:
            found.append(wd)
            q = q.replace(f" {wd} ", "  ")
    return found, q


def read_question(question):
    """The one grid the question names ("ercot", "caiso" or "spp"), or NoData naming why this answer does not take the question. No table is
    read here: every reason is the table's own rule (its header and docs/methods/large_load_public.md) or the header of ercot_large_load_status."""
    q = norm(question)
    held, rest = _taken_out(q, HELD_WORDS)
    if held:      # the engine refuses these before any answer; said here too, and never with a count
        raise NoData(f"the question names {HELD_GRID_NAMES.get(held[0], held[0].title())}, a grid held for a license or a place the ERW reads "
                     "as one: the rows of the grids held for a license are never read, shown or counted by this answer, so no count is given")
    grids = []
    for g, words_ in GRID_WORDS.items():
        found, rest = _taken_out(rest, words_)
        if found:
            grids.append(g)
    others, _ = _taken_out(rest, set(ep.PLACES_NAMED))
    if others:      # the engine refuses these as a place before this answer is asked (PLACES); said here too, first, and never with a count
        raise NoData(f"the question names {', '.join(o.title() for o in others)}; this answer is given by grid, for ERCOT (Texas is read as ERCOT's grid), "
                     "CAISO (California as CAISO's) or the Southwest Power Pool, and for no other state or city. No count by state is given: a state "
                     "inside a grid held for a license would give that grid's count (docs/methods/large_load_public.md), and the rows of the held grids "
                     "are never read. " + TAKES)
    size = SIZE.search(q) or next((w for w in SIZE_WORDS if w in q), None)
    if size:
        said = size.strip() if isinstance(size, str) else re.sub(r"(mw|gw|mva|kw)$", lambda m: m.group(1).upper(), size.group(0).strip())
        raise NoData(f"the question puts a size on the load ({said}), and no statement the table holds is tied to a load's size: a row of large_load_public "
                     "states megawatts or a duration (its header: mw, row_kind mw, or duration_as_stated, row_kind wait), so the wait of a load of a "
                     "stated size is not held, and no document's figure is given in its place. " + TAKES)
    if COUNT.search(q):
        ercot = "ercot" in grids or not grids
        raise NoData("the question asks how many large loads are waiting, or their MW, which is not this answer's figure and is not held as a figure: "
                     + ("ERCOT publishes its large-load queue by status as a picture of a chart, and the ERW does not read a number off a picture (the "
                        "header of ercot_large_load_status); " if ercot else "this answer counts statements, not loads; ")
                     + "the megawatts public documents state (large_load_public, row_kind mw) are not added across rows or entities (its header: DO NOT "
                     "SUM), so they give no total. Held: the MW of large load ERCOT has approved to energize, answered by large_loads_texas_peak_share "
                     f'("{OTHER_ANSWER}"); and the waits public documents state, listed by grid. ' + TAKES)
    comb = COMBINE.search(q)
    if comb:
        raise NoData(f"the question asks for one figure made of several waits (its word: {comb.group(1)}), and this answer combines no durations: no "
                     "sum, mean, median, range or ranking is made of the statements, "
                     "because the entities count differently and a document often states a total and its parts (the header of large_load_public: DO NOT "
                     "SUM across rows or entities). It lists each statement as written and counts them. " + TAKES)
    own = OWN.search(q)
    if own:
        raise NoData("the question asks how long a load of the asker's own would wait, and no statement held answers that: each is a figure a public "
                     "document states about its own loads or its own process, and none is the ERW's forecast for a load asked about today. " + TAKES)
    ahead = FORECAST.search(q)
    if ahead:
        raise NoData(f"the question asks about what is to come ({ahead.group(1)}); the ERW answers from what was published, not forecasts. A wait a document "
                     "expects is listed as that document's statement (its basis: expected) and is no forecast of the ERW's. " + TAKES)
    period = PERIOD.search(q)
    if period:
        raise NoData(f"the question names a period ({period.group(0).strip()}); this answer lists every statement held for a grid, each with its "
                     "document's date, and does not cut them to a period: the table dates a statement by its document (event_date), not by when the wait "
                     "ran. " + TAKES)
    if len(grids) > 1:
        raise NoData("this answer lists one grid's statements at a time, and the question names " + " and ".join(GRID_NAME[g] for g in grids)
                     + ": the statements of two grids are not set against each other, because they are not waits of one kind and are not combined. Ask "
                     "each grid alone. " + TAKES)
    if not grids:
        raise NoData("the question names no grid; this answer lists the waits public documents state for one grid at a time: ERCOT (or Texas), CAISO (or "
                     "California) or the Southwest Power Pool. The rows of the grids held for a license are never read. " + TAKES)
    return grids[0]


def compute(in_dir=None, question=None):
    grid = read_question(question)
    # the three grids first, before anything else: no row of another grid (a held grid's, "more than one", "none of the seven") is kept
    d = read_table("large_load_public", in_dir, keep=lambda c: c["grid"].isin(READ_GRIDS))
    d = d[(d["grid"] == grid) & (d["row_kind"] == "wait") & (d["wait_counted"] == "yes") & d["load_scope"].str.startswith("large loads")]
    if d.empty:
        raise NoData(f"the table holds no statement of a large load's wait for {GRID_NAME[grid]}")
    rows = [{"grid": r["grid"], "parties": r["parties"], "entity_type": r["entity_type"], "stage_class": r["stage_class"], "wait_basis": r["wait_basis"],
             "duration_as_stated": r["duration_as_stated"], "event_date": r["event_date"], "document_type": r["document_type"],
             "document_title": r["document_title"], "page": r["page"], "source_url": r["source_url"], "public_basis": r["public_basis"],
             "regulator": r["regulator"], "state": r["state"], "source_flag": r["source_flag"], "wait_counted": r["wait_counted"],
             "load_scope": r["load_scope"], "event_id": r["event_id"], "table": TABLES[0], "read": r["retrieved_at"]} for _, r in d.iterrows()]
    rows.sort(key=_order)
    line = table_line(TABLES[0], in_dir)
    # the publishers of the rows read are the entities whose documents they are: named one by one, so that the source line is the rows' own
    line["publisher"] = ("; ".join(sorted({r["parties"] for r in rows}))
                         + f" (each row's own document, at its link; only the rows of {GRID_S[grid]} are read)")
    return rows, {"tables": [line], "grid": grid,
                  "asks": (f"What waits for a grid connection do public documents state for a large load on {GRID_S[grid]} (each statement as written, "
                           "counted and not combined)?")}


def _order(r):
    """By the ERW's stage class, then its reading of the statement, then the document's date: never by the duration."""
    stage = STAGES.index(r["stage_class"]) if r["stage_class"] in STAGES else len(STAGES)
    basis = next((i for i, b in enumerate(BASIS) if b[0] == r["wait_basis"]), len(BASIS))
    return (stage, basis, str(r["event_date"]), str(r["parties"]), str(r["event_id"]))


def numbers(rows):
    """Counts only: the statements, by the ERW's reading of each; their documents and entities; the oldest and the newest document's day (text)."""
    n = {"statements": len(rows)}
    for value, key, _, _ in BASIS:
        n[key] = sum(1 for r in rows if r["wait_basis"] == value)
    other = len(rows) - sum(n[key] for _, key, _, _ in BASIS)
    if other:
        n["other_basis"] = other
    n["documents"] = len({r["source_url"] for r in rows})
    n["entities"] = len({r["parties"] for r in rows})
    days = sorted(str(r["event_date"]) for r in rows if str(r["event_date"]).strip())
    n["oldest_document"], n["newest_document"] = (days[0], days[-1]) if days else ("", "")
    return n


def day_words(d):
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", str(d).strip())
    return f"{int(m.group(3))} {MONTHS[int(m.group(2)) - 1]} {m.group(1)}" if m and 1 <= int(m.group(2)) <= 12 else str(d)


def stage_words(s):
    s = str(s).strip()
    return "not classed" if s in ("", "none") else re.sub(r"^\d+\s+", "", s)


def basis_words(b):
    return next((w for value, _, w, _ in BASIS if value == b), str(b))


def _and(items):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def listing(rows):
    """The statements in words, by stage class and basis, each figure as written with who stated it, in what kind of document and when.
    Figures of one entity in one document stand together. Nothing is added, averaged or put in order of length."""
    groups = []
    for r in sorted(rows, key=_order):
        head = (r["stage_class"], r["wait_basis"])
        who = (r["parties"], r["document_type"], r["event_date"], r.get("source_flag") or "")
        if not groups or groups[-1][0] != head:
            groups.append((head, []))
        docs = groups[-1][1]
        if not docs or docs[-1][0] != who:
            docs.append((who, []))
        docs[-1][1].append(str(r["duration_as_stated"]).strip() or "no figure written")
    out = []
    for (stage, basis), docs in groups:
        said = "; ".join(f"{_and(figs)} ({who[0]}, {who[1]} of {day_words(who[2])}{', ' + who[3] if who[3] else ''})" for who, figs in docs)
        out.append(f"stage class {stage_words(stage)}, {basis_words(basis)}: {said}")
    return ". ".join(s[0].upper() + s[1:] for s in out)


def card(rows, meta, n):
    grid = meta["grid"]
    k = n["statements"]
    if not k:
        raise NoData(f"the table holds no statement of a large load's wait for {GRID_NAME[grid]}")
    parts = ([f"{n[key]} {counted}{(' statement' if n[key] == 1 else ' statements') if counted == 'general' else ''}" for _, key, _, counted in BASIS if n[key]]
             + ([f"{n['other_basis']} of another reading"] if n.get("other_basis") else []))
    if len(parts) == 1:
        parts = [("all " if k > 1 else "") + parts[0].split(" ", 1)[1]]
    sub = (f"Public documents state {k} wait{'s' if k != 1 else ''} for a large load on {GRID_S[grid]} ({', '.join(parts)}), in {n['documents']} "
           f"document{'s' if n['documents'] != 1 else ''} of {n['entities']} entit{'ies' if n['entities'] != 1 else 'y'}, "
           + (f"dated {day_words(n['oldest_document'])} to {day_words(n['newest_document'])}" if n["oldest_document"] != n["newest_document"]
              else f"dated {day_words(n['newest_document'])}"))
    measured = [r for r in rows if r["wait_basis"] == "measured"]
    rest = [r for r in rows if r["wait_basis"] != "measured"]
    if measured:
        sub += ". As written, " + listing(measured)[0].lower() + listing(measured)[1:]
        others = ("The other statements, as written. " + listing(rest) + ". ") if rest else ""
    elif k <= LISTED_MAX:
        sub += ". None is measured. As written, " + listing(rest)[0].lower() + listing(rest)[1:]
        others = ""
    else:
        sub += ". None is measured"
        others = "The statements, as written. " + listing(rest) + ". "
    why = (others
           + "These are figures as public documents state them, not waits the ERW measured: the rows of large_load_public (docs/methods/"
           "large_load_public.md) that state a duration (row_kind wait), that the table marks as a load's wait (wait_counted yes) and that are about "
           f"large loads, not every distribution project (load_scope), on {GRID_S[grid]}. " + READ_AS[grid]
           + "The figure is each document's own (duration_as_stated); the basis (measured, expected, a general statement, or what happened with no "
           "duration written) and the stage class are the ERW's reading of the document, not its words. The statements are not added, averaged or "
           "ranked, and are listed by stage class and document date, not by length: the entities count differently and a document often states a total "
           "and its parts. A study step's weeks and a wait that ends with a load energized are different waits: the stage class says which kind a "
           "statement is, and the document, at the link and page in each row of the CSV, says from when to when. None of them says how long a load "
           "asked about today would wait, and none is tied to a load's size. "
           + ("How many loads are waiting is not held: ERCOT publishes its large-load queue by status as a picture of a chart, which the ERW does not "
              "read (the header of ercot_large_load_status). " if grid == "ercot" else "This answer counts statements, not loads waiting. ")
           + "The rows of the grids held for a license are never read, and the rows the table places on more than one grid or on none of the seven are "
           "not read here. A document later than the table's own read is not in it.")
    shown = [(words_, n[key]) for _, key, words_, _ in BASIS if n[key]] + ([("another reading", n["other_basis"])] if n.get("other_basis") else [])
    chart = {"kind": "bars_free", "x": [w for w, _ in shown], "x_label": f"The ERW's reading of each statement, {GRID_S[grid]}",
             "series": [{"name": "Statements of a large load's wait", "type": "bar", "unit": "statements", "values": [v for _, v in shown]}],
             "y_left_label": "statements", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Statements, by the ERW's reading", "measured", str(n["measured"]), "expected", str(n["expected"]), "statements"),
                         callout("Behind them", "documents", str(n["documents"]), "entities", str(n["entities"]), "")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, large_load_waits_stated). Python 3, pandas.

Each row is one statement of a wait, as a public document writes it (duration_as_stated), with who stated it, the
document's date, its title, page and link. The numbers are counts only: no duration is added, averaged or ranked.
"""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "@CSV@"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, keep_default_na=False, dtype=str)
known = {"measured": "measured", "expected": "expected", "general statement": "general_statement",
         "what happened, no duration written": "no_duration_written"}
print("statements=%d" % len(d))
for value, key in known.items():
    print("%s=%d" % (key, (d["wait_basis"] == value).sum()))
other = int((~d["wait_basis"].isin(list(known))).sum())
if other:
    print("other_basis=%d" % other)
print("documents=%d" % d["source_url"].nunique())
print("entities=%d" % d["parties"].nunique())
days = sorted(x for x in d["event_date"] if x.strip())
print("oldest_document=%s" % (days[0] if days else ""))
print("newest_document=%s" % (days[-1] if days else ""))
'''.replace("@CSV@", CSV_NAME)


def stata(nhead):
    return do_file([
        "* ERW Research, large_load_waits_stated: reproduces the card's counts from its CSV",
        "* Counts only: the statements are not added, averaged or ranked",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) bindquote(strict) clear',
        "destring page, replace force",
        'display "statements=" _N',
        'count if wait_basis == "measured"',
        'display "measured=" r(N)',
        'count if wait_basis == "expected"',
        'display "expected=" r(N)',
        'count if wait_basis == "general statement"',
        'display "general_statement=" r(N)',
        'count if wait_basis == "what happened, no duration written"',
        'display "no_duration_written=" r(N)',
        "egen long document = group(source_url)",
        "quietly summarize document",
        'display "documents=" r(max)',
        "egen long entity = group(parties)",
        "quietly summarize entity",
        'display "entities=" r(max)',
        'gen double day = date(event_date, "YMD")',
        "quietly summarize day",
        'display "oldest_document=" %tdCCYY-NN-DD r(min)',
        'display "newest_document=" %tdCCYY-NN-DD r(max)',
        "list stage_class wait_basis duration_as_stated parties event_date, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)
