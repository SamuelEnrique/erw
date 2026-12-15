"""Research answer: how long projects took from interconnection request to operation, by state or by county.

Chain 910 (session 23028, 14 December 2026: connection waits by place). The same table and the same figure as the
one-grid answer (interconnection_time: Berkeley Lab's Queued Up data file, 2026 edition, through 2025, as the warehouse
holds it in interconnection_durations; every project that reached operation with both dates; months from request to
operation), grouped by the state or the county the file gives for each project: the states ranked (two to ten asked,
five when none is named), one state or two or three states named with their place in that ranking, the counties of one
state ranked, or one county named with its place among its state's counties. Only the rows of the regions the one-grid
answer reads are read (CAISO, ERCOT, the Southwest Power Pool, Berkeley Lab's non-ISO West and Southeast), so a state's
figure is of its projects in those regions; the same fuel rule (solar, wind, gas or battery storage, or all) and the
same years of operation (a year named, else the five latest years of operation among the rows read). The median is of
the projects, not weighted by MW, and a place is given a median only with enough projects: at least 10 for a state, at
least 5 for a county; a place under the floor is counted and not ranked, and one named is refused with its count.

What it is not: it counts only projects that reached operation with both dates held, so it says nothing about projects
still waiting or withdrawn; a recent year's completions began long ago, so it is not the wait of a request made today;
and a difference between two places says how their finished projects differed, not why. A project to which the file
gives no state (or no county) is in no state's (or county's) figure; the card says how many. A county the file writes
two ways (Florida's St. Lucie and St Lucie) is one county: names are matched without case, punctuation or spaces.
"""

import os
import re

import pandas as pd

import q_interconnection_time as one
from engine_places import ALL_STATES, HELD
from q_generation_mix import CODES, place_name, states_in
from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "interconnection_time_states"
TITLE = "FROM INTERCONNECTION REQUEST TO OPERATION, BY STATE OR COUNTY"
ASKS = ("In which states, or in which counties of one state, did projects take longest or shortest from interconnection request to commercial "
        "operation, or how long did they take in one state or county named (their projects in CAISO, ERCOT, the Southwest Power Pool and the "
        "non-ISO West and Southeast; a fuel and a year of operation if named, else the five latest years)?")
EXAMPLE = "In which states did projects take longest from interconnection request to commercial operation?"
# the states this answer may be asked about: every state but those the engine refuses as a held grid's (New York, New England's six,
# Minnesota, Michigan, Wisconsin, Iowa). A state with no project in the regions read is refused by name in compute
STATES = set(ALL_STATES) - set(HELD)
# cities the engine reads as places that are also the names of counties (Dallas County, Texas; Miami County, Kansas): covered so that the
# county can be asked; the city named without the word county is refused in read_question, never given its state's figure
CITY_COUNTIES = ("houston", "dallas", "austin", "los angeles", "san francisco", "san diego", "denver", "miami")
PLACES = STATES | set(CITY_COUNTIES)
# "Texas" and "California" are ERCOT's and CAISO's names in the one-grid answers: alone they do not bring a question here
GRID_NAMES = {w for words in one.GRIDS.values() for w in words}
_BEFORE = ("which", "what", "the", "by", "each", "every", "per", "all", "across", "among", "between", "other", "top", "leading", "many", "us", "u s",
           "that", "one", "my", "a", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "2", "3", "4", "5", "6", "7", "8", "9", "10",
           "50", "fifty", "slowest", "fastest", "longest", "shortest", "quickest", "eleven", "twelve", "fifteen", "twenty", "thirty", "forty", "dozen")
# four groups, one more than the grid-against-grid answer, so that one state set against another comes here and not to the grids' card.
# The third group is what makes a question this answer's: the word state or county as a person asks by place ("which states", "by state",
# "the state of Texas", "Texas counties"; not "the United States", and not "the state of the queue"), or the name of a state that is no
# grid's name. The fourth is a word of the figure itself (request, operation, wait, take, time): "the longest interconnection queues" may
# mean the most projects or MW, and is not taken
MATCH = [("interconnect", "queue") + one.CONNECT_WORDS,      # session 23052: a developer's plain words for the same wait
         ("how long", "time", "months", "how many years", "years did", "years to", "years from", "median", "duration", "wait", "delay", " long", " short",
          " slow", " fast", " quick"),
         tuple(f" {b} state" for b in _BEFORE if b not in ("the", "a"))
         + (" the states ", " a state ", " the state with ", " the state where ", " the state that ", "state by state", " states ranked", " state s ",
            " county", " counties")
         + tuple(f" state of {s} " for s in sorted(STATES)) + tuple(f" {s} " for s in sorted(STATES - GRID_NAMES)),
         ("request", "operation", "operating", "online", "in service", "energiz", "complet", "wait", " take", " took", "duration", "time ", "delay", "months")]
# a question that names a grid (ERCOT, CAISO, the Southwest Power Pool) stays with the grid answers, whatever else it says
AVOID = ("price", " cost ", " costs ", " fee ", " fees ", "withdr", "how many projects", "number of projects", "how many states", "how many counties",
         "capacity in", "forecast", "entered", "stay in the queue", "stayed in the queue", "still waiting", "cancel", "rules", "share ", "percent", " mw",
         "megawatt", "gigawatt", " gw ", "maximum", "minimum", " pay ", " pays ", " paid ", " paying ", "ercot", "caiso", " spp ", "southwest power pool") + one.LOADS
# "cost" and "pay" are covered only so that the engine does not read Contra Costa County or Payette County as a measure; a question that asks
# a cost or what was paid is kept away by AVOID
COVERS = set(one.COVERS) | {"cost", "pay"}
TAKES_QUESTION = True
ANY_YEAR = True
SPANS = True      # session 23044: "since 2021" and "over the last five years" are read here (the card's own span) or refused by name here
TABLES = ["interconnection_durations"]
# the table is public and its one publisher is Berkeley Lab, so no publisher's rows are named here (READS is for a table that holds a held
# publisher's rows). The regions read are the one-grid answer's; every other region's rows are dropped as the table is read
READS = {}
READ_GRIDS = tuple(one.GRIDS)      # CAISO, ERCOT, SPP, West, Southeast
REGIONS = "CAISO, ERCOT, the Southwest Power Pool and Berkeley Lab's non-ISO West and Southeast"
NOT_READ = "PJM, MISO, NYISO or ISO-NE"
STATE_FLOOR, COUNTY_FLOOR = 10, 5
CSV_NAME = "erw_2026_research_interconnection_time_states.csv"
COUNT = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
SAID = {v: k for k, v in COUNT.items()}
US_CODES = set(CODES.values())
SHORTEST = ("shortest", "fastest", "quickest", "soonest", "least time", "fewest months", "lowest", "fast", "quick", "quickly")
LONGEST = ("longest", "slowest", "most time", "most months", "highest")
REGION_WORDS = ("west", "western", "southeast", "southeastern", "southwest", "southwestern", "northeast", "northeastern", "northwest", "northwestern",
                "midwest", "midwestern", "south", "southern", "north", "northern", "east", "eastern", "gulf coast", "sun belt", "great plains", "mid atlantic")
NOT_A_NAME = {"which", "what", "each", "every", "a", "the", "one", "any", "by", "per", "that", "this", "its", "their", "same", "single", "other", "another",
              "in", "of", "does", "do", "did", "is", "are", "has", "have", "with", "for", "at", "from", "to", "and", "or", "projects", "project", "solar",
              "wind", "gas", "battery", "storage", "against", "versus", "vs", "than", "my", "our", "s", "slowest", "fastest", "longest", "shortest",
              "quickest", "top", "leading", "ranked", "rank", "us", "level"}
SHOWN_MAX = 10      # places listed in the paragraph and drawn in the chart
# said on a card that names Texas or California, the two states whose names the one-grid answers read as a grid
GRID_STATE = {"TX": "Texas the state is not ERCOT the grid: the state's projects in the Southwest Power Pool are in its figure and ERCOT's projects to which "
                    "the file gives no state are not; the one-grid answer gives ERCOT's. ",
              "CA": "California the state is not CAISO the grid: the state's projects in the non-ISO West are in its figure and CAISO's projects in other "
                    "states are not; the one-grid answer gives CAISO's. "}


def norm(question):
    return " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())).strip() + " "


def read_question(question):
    """What the question asks, as a dict: mode ("states" or "counties"), the states named (codes, in the question's order), how many places
    to rank, the order (longest or shortest first), the fuel and the year of operation (None, a year, or a span of two)."""
    q = norm(question)
    now = re.search(r"\b(today|now|currently|at present|right now|these days|this year|will)\b", q)
    if now:      # as the grid-against-grid answer: the wait of a request made now is not held
        raise NoData(f"the question asks about {now.group(1)}; the table holds the projects that finished, to the end of 2025, and how long a request made "
                     "today waits is not held (ask how long the projects that reached operation took)")
    if " mean " in q:
        raise NoData("the question asks for a mean; this answer gives the median of the projects' months, and no mean")
    judged = re.search(r" (best|worst|better|worse|easiest|hardest|friendliest|most attractive|ideal) ", q)
    if judged:      # neutral words only: longest and shortest
        raise NoData(f"the question asks which place is {judged.group(1)}; this answer ranks the places by their projects' median months, the longest or the "
                     "shortest first, and does not say which is better")
    fuels = sorted({v for k, v in one.FUELS.items() if f" {k} " in q or f" {k}s " in q})
    other = [w for w in ("hydro", "geothermal", "coal", "nuclear", "biomass", "hydrogen", " oil ", "offshore") if w in q]
    if other:
        raise NoData(f"the question names {other[0].strip()}; this answer reads solar, wind, gas and battery projects, or all")
    if len(fuels) > 1:
        raise NoData("the question names more than one fuel; this answer reads one, or all")
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    rng = re.search(r"\b((?:19|20)\d\d) to ((?:19|20)\d\d)\b", q)
    # chain 910 (session 23044, the sixth thirty's ha05): "among projects finished since 2021" names the card's own span when 2021 is the
    # first of the five latest years; the engine refused every "since" before the answer was tried (SPANS, below). Another span is refused
    # by name, here or in compute
    since = re.search(r"\bsince (?:the (?:start|beginning) of )?((?:19|20)\d\d)\b", q)
    lastn = re.search(r"\b(?:in|over|during) the (?:last|past) (\d+|two|three|four|five|six|seven|eight|nine|ten) years?\b", q)
    if lastn and lastn.group(1) not in ("5", "five"):
        raise NoData(f"the question asks for {lastn.group(0).strip()}; this answer reads one year of operation, or the five latest years in the file")
    if re.search(r"\bsince (?:the (?:start|beginning|end) of )?(?:january|february|march|april|may|june|july|august|september|october|november|december)\b", q) \
            or re.search(r"\bsince the end of (?:19|20)\d\d\b", q):
        raise NoData("the question names a span from a month or from a year's end; this answer reads one year of operation, or the five latest years in the file")
    if since and len(years) == 1:
        year = (int(since.group(1)), None)      # to the file's last year: read in compute, where that year is known
    elif len(years) == 2 and rng:      # the card's own span, "2021 to 2025", is read in compute (the one-grid answer's rule)
        year = (int(rng.group(1)), int(rng.group(2)))
    elif len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one year of operation, or the five latest")
    else:
        year = int(years[0]) if years else None
    names = states_in(q)
    names.sort(key=lambda s: q.find(f" {s} "))
    codes = [CODES[s] for s in names]
    rest = q
    for s in sorted(CODES, key=len, reverse=True):      # "west virginia" and "north carolina" are states, not regions
        rest = rest.replace(f" {s} ", "  ")
    rest = rest.replace(" southwest power pool ", "  ")
    region = [w for w in REGION_WORDS if f" {w} " in rest]
    if region:
        raise NoData(f"the question names a region ({region[0]}); this answer groups the projects by state or by county over all the regions it reads together, "
                     "and the one-grid answer reads Berkeley Lab's non-ISO West or Southeast as a whole")
    counties = " county " in q or " counties " in q
    for city in CITY_COUNTIES:
        if q.count(f" {city} ") != len(re.findall(rf"(?<= ){city} (?:[a-z]+ )?county(?= )", q)):      # "Dallas County", "Miami-Dade County"
            raise NoData(f"the question names {city.title()}; this answer reads a state, or a county named with the word county and its state")
    m = re.search(r" (\d{1,2}|" + "|".join(COUNT) + r") (?:(?!years )[a-z]+ ){0,2}(?:states|counties) ", q) or re.search(r" top (\d{1,2}|" + "|".join(COUNT) + r") ", q)
    k = (int(m.group(1)) if m.group(1).isdigit() else COUNT[m.group(1)]) if m else 5
    more = re.search(r" (eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|dozen) "
                     r"(?:[a-z]+ ){0,2}(?:states|counties) ", q)
    if more:
        raise NoData(f"the question asks for {more.group(1)} {'counties' if counties else 'states'}; this answer ranks two to ten")
    if not 2 <= k <= 10:
        raise NoData(f"the question asks for {k} {'counties' if counties else 'states'}; this answer ranks two to ten")
    short, long_ = any(f" {w} " in q for w in SHORTEST), any(f" {w} " in q for w in LONGEST)
    order = "shortest" if short and not long_ else "longest"
    if counties and len(codes) not in (1, 2):      # two: one may be a county's name ("Washington County, Arkansas"), settled in compute
        raise NoData(ONE_STATE + ("no state" if not codes else f"{len(codes)} states"))
    if not counties and len(codes) > 3:
        raise NoData(f"the question names {len(codes)} states; this answer sets two or three side by side, or ranks the states")
    return {"mode": "counties" if counties else "states", "states": codes, "state_names": names, "k": k, "order": order, "extreme": short or long_,
            "rank_asked": " rank" in q, "fuel": fuels[0] if fuels else None, "year": year, "q": q}


ONE_STATE = "this answer reads the counties of one state at a time, and the question names "


def ckey(county):
    """A county's name without case, punctuation or spaces: the file writes Florida's St. Lucie two ways, and they are one county."""
    return re.sub(r"[^a-z0-9]+", "", str(county).lower())


def one_state(ask, d):
    """The one state whose counties are read. Two state names are one state when the other is a county of it, named as a county
    ("Texas County, Oklahoma"; "Washington County, Arkansas")."""
    names, q = ask["state_names"], ask["q"]
    if len(names) == 1:
        return CODES[names[0]]
    for a, b in ((names[0], names[1]), (names[1], names[0])):
        if (q.count(f" {a} county ") and q.count(f" {a} county ") == q.count(f" {a} ") and f" {b} county " not in q and f" {b} counties " not in q
                and ((d["state"] == CODES[b]) & (d["county"].map(ckey) == ckey(a))).any()):
            return CODES[b]
    raise NoData(ONE_STATE + f"{len(names)} states")


def county_asked(q, known, state_words):
    """The county the question names, or None when it asks which counties; a name the state's rows do not hold is NoData. `known` is
    {a spelling the file uses: the one name the card gives the county}."""
    for name in sorted(known, key=len, reverse=True):
        low = norm(name)
        if f"{low}county " in q or f" county of{low}" in q:
            return known[name]
    m = re.search(r" ((?:[a-z]+ ){1,3})county ", q)
    if m:
        run = []
        for w in reversed(m.group(1).split()):      # the words just before "county", back to the first that is not a name
            if w in NOT_A_NAME or w in state_words:
                break
            run.insert(0, w)
        if run:
            raise NoData(f"the file holds no completed project, in the regions this answer reads, in a county the question's words name ({' '.join(run).title()} "
                         "County) in the state named")
    return None


def _median(values):
    return float(pd.Series(values, dtype=float).median())


def ranking(rows, floor, order="longest"):
    """([(place, median months, projects, MW)] of the places with at least `floor` projects, in the order asked, a tie by the place's name;
    [(place, projects)] of the places under the floor, by name). A project with no place is in neither."""
    by = {}
    for r in rows:
        if r["place"]:
            by.setdefault(r["place"], []).append(r)
    ranked = [(p, _median([r["months"] for r in rs]), len(rs), sum(r["mw"] for r in rs if r["mw"] is not None)) for p, rs in by.items() if len(rs) >= floor]
    ranked.sort(key=lambda x: (-x[1] if order == "longest" else x[1], x[0]))
    return ranked, sorted((p, len(rs)) for p, rs in by.items() if len(rs) < floor)


def slug(place):
    return re.sub(r"[^a-z0-9]+", "_", str(place).lower()).strip("_")


def compute(in_dir=None, question=None):
    ask = read_question(question)
    fuel, year, q = ask["fuel"], ask["year"], ask["q"]
    d = read_table("interconnection_durations", in_dir, keep=lambda c: c["grid"].isin(READ_GRIDS))      # no other region's row is read
    if d.empty:
        raise NoData("no project rows in the regions this answer reads")
    oy = d["operation_year"].astype(int)
    first, last = int(oy.min()), int(oy.max())
    if isinstance(year, tuple):
        if year[1] is None and year[0] != last - 4:      # session 23044: "since 2019" is not the card's span
            raise NoData(f"this answer reads one year of operation, or the five latest years in the file ({last - 4} to {last}), not every year since {year[0]}")
        if year[1] is not None and year != (last - 4, last):
            raise NoData(f"this answer reads one year of operation, or the five latest years in the file ({last - 4} to {last}), not {year[0]} to {year[1]}")
        year = None
    if year and not first <= year <= last:
        raise NoData(f"the file holds years of operation from {first} to {last}, not {year}")
    span = (year, year) if year else (last - 4, last)
    when = f"in {span[0]}" if span[0] == span[1] else f"in {span[0]} to {span[1]}"
    kind = "the year named" if year else "no year was named: the five latest years of operation among the rows read"
    what = f"{fuel.lower()} projects" if fuel else "projects"
    d = d.assign(state=d["state"].fillna("").astype(str).str.strip(), county=d["county"].fillna("").astype(str).str.strip())
    g = d[oy.between(*span)]
    if fuel:
        g = g[g["fuel"] == fuel]
    mode = ask["mode"]
    codes = [one_state(ask, d)] if mode == "counties" else ask["states"]
    for c in codes:      # a state named with no project in the regions read, in any year, is refused by name
        if not (d["state"] == c).any():
            raise NoData(f"Berkeley Lab's file holds no completed project in {place_name(c)} in the regions this answer reads ({REGIONS}); a state's projects "
                         f"in {NOT_READ} are not read")
    asked, floor = [], STATE_FLOOR
    if mode == "counties":
        code, floor = codes[0], COUNTY_FLOOR
        where = place_name(code)
        spelt = d.loc[(d["state"] == code) & (d["county"] != ""), "county"].value_counts()      # the state's counties as the file spells them, any year
        best = {}
        for name, k_ in sorted(spelt.items(), key=lambda x: (-x[1], x[0])):      # a county written two ways takes its most frequent spelling
            best.setdefault(ckey(name), name)
        known = {name: best[ckey(name)] for name in spelt.index}
        county = county_asked(q, known, set(norm(where).split()))
        g = g[g["state"] == code]
        place = g["county"].map(lambda c: known.get(c, ""))
        if county:
            have = int((place == county).sum())
            if have < floor:
                raise NoData(f"{county} County, {where}: {have} of the {what} that reached operation {when} in the regions read, under the {floor} this answer "
                             "asks before it gives a county's median")
            asked = [county]
    else:
        place = g["state"].where(g["state"].isin(US_CODES), "")
        under = [(c, int((place == c).sum())) for c in codes]
        under = [f"{place_name(c)} {have}" for c, have in under if have < floor]
        if under:
            raise NoData(f"this answer gives a state's median only with at least {floor} {what} that reached operation {when} in the regions it reads "
                         f"({REGIONS}); under that: {', '.join(under)}")
        asked = list(codes)
    if ask["extreme"] and len(asked) == 1 and not ask["rank_asked"]:
        raise NoData("the question names one place and asks its longest or shortest; this answer gives a place's median and its rank, or ranks the places, "
                     "not the longest or shortest a single project took")
    order = "longest" if asked else ask["order"]
    rows = [{"entity": r["entity_id"], "name": r["name"], "grid": r["grid"], "state": r["state"], "county": r["county"], "place": p, "fuel": r["fuel"],
             "mw": float(r["capacity_mw"]) if str(r["capacity_mw"]).strip() else None, "request_date": r["request_date"],
             "operation_date": r["operation_date"], "operation_year": int(r["operation_year"]), "months": float(r["months_to_operation"]),
             "mode": mode, "asked": ";".join(asked), "top_n": ask["k"], "order": order, "floor": floor, "table": TABLES[0], "read": r["retrieved_at"]}
            for (_, r), p in zip(g.iterrows(), place)]
    rows.sort(key=lambda r: (r["place"] == "", r["place"], r["entity"]))
    if not rows:
        raise NoData(f"no {what} reached operation {when} in " + (f"{place_name(codes[0])}, in the regions read" if mode == "counties" else "the regions read"))
    ranked, _ = ranking(rows, floor, order)
    things = f"counties of {place_name(codes[0])}" if mode == "counties" else "states"
    if not asked and len(ranked) < 2:
        hint = ""
        if fuel:      # the nearest that is held: the same places with no fuel named
            all_fuels = d[oy.between(*span)]
            if mode == "counties":
                all_fuels = all_fuels[all_fuels["state"] == codes[0]]
                counts = all_fuels[all_fuels["county"] != ""].groupby(all_fuels["county"].map(ckey)).size()
            else:
                counts = all_fuels[all_fuels["state"].isin(US_CODES)].groupby("state").size()
            if int((counts >= floor).sum()) >= 2:
                hint = f"; with no fuel named, {int((counts >= floor).sum())} {things} do"
        some = ": " + ", ".join(f"{p if mode == 'counties' else place_name(p)} ({k_})" for p, _, k_, _ in ranked) if ranked else ""
        places = len({r["place"] for r in rows if r["place"]})
        raise NoData(f"of the {places} {things} with a {what[:-1]} that reached operation {when} in the regions read ({len(rows)} projects), {len(ranked)} "
                     f"{'has' if len(ranked) == 1 else 'have'} at least {floor}, the fewest this answer gives a median for{some}, and a ranking needs two{hint}")
    names = [place_name(c) for c in codes]
    if mode == "counties" and asked:
        asks = (f"How long did {what} in {asked[0]} County, {names[0]}, that reached operation {when} take from interconnection request to operation, and "
                f"where does the county stand among the state's counties with at least {floor} such projects?")
    elif mode == "counties":
        asks = (f"In which counties of {names[0]} did {what} that reached operation {when} take {order} from interconnection request to operation "
                f"(the {SAID.get(ask['k'], ask['k'])} {order}, of the counties with at least {floor} such projects)?")
    elif asked:
        asks = (f"How long did {what} that reached operation {when} take from interconnection request to operation in " + " against ".join(names)
                + f", and where {'does it' if len(names) == 1 else 'do they'} stand among the states with at least {floor} such projects?")
    else:
        asks = (f"In which states did {what} that reached operation {when} take {order} from interconnection request to operation "
                f"(the {SAID.get(ask['k'], ask['k'])} {order}, of the states with at least {floor} such projects)?")
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "mode": mode, "asked": asked, "state": names[0] if mode == "counties" else None,
                  "grid_states": [c for c in codes if c in GRID_STATE],
                  "fuel": fuel, "when": when, "kind": kind, "what": what, "order": order, "k": ask["k"], "floor": floor,
                  "asks": asks + f" (their projects in {REGIONS}; {kind})"}


def numbers(rows):
    r0 = rows[0]
    mode, order, floor, k = r0["mode"], r0["order"], int(r0["floor"]), int(r0["top_n"])
    asked = [a for a in str(r0["asked"] or "").split(";") if a]
    ranked, under = ranking(rows, floor, order)
    n = {"projects": len(rows), "mw": round(sum(r["mw"] for r in rows if r["mw"] is not None), 6),
         "all_median_months": round(_median([r["months"] for r in rows]), 6), "floor": floor, "top_n": k,
         "places": len(ranked) + len(under), "places_ranked": len(ranked), "under_floor_places": len(under),
         "under_floor_projects": sum(c for _, c in under), "no_place_projects": sum(1 for r in rows if not r["place"])}
    for grid in sorted({r["grid"] for r in rows if not r["place"]}):
        n[f"no_place_{grid.lower()}_projects"] = sum(1 for r in rows if not r["place"] and r["grid"] == grid)
    for i, (p, med, c, mw) in enumerate(ranked, 1):
        n[f"rank_{i}_place"], n[f"rank_{i}_median_months"], n[f"rank_{i}_projects"], n[f"rank_{i}_mw"] = p, round(med, 6), c, round(mw, 6)
    if mode == "states":
        for p, c in under:
            n[f"under_{slug(p)}_projects"] = c
    med = {}
    for a in asked:
        key = "county" if mode == "counties" else slug(a)
        m = pd.Series([r["months"] for r in rows if r["place"] == a], dtype=float)
        med[a] = float(m.median())
        n[f"{key}_projects"] = int(len(m))
        n[f"{key}_median_months"] = round(med[a], 6)
        n[f"{key}_p25_months"] = round(float(m.quantile(0.25)), 6)
        n[f"{key}_p75_months"] = round(float(m.quantile(0.75)), 6)
        n[f"{key}_mw"] = round(sum(r["mw"] for r in rows if r["place"] == a and r["mw"] is not None), 6)
        at = [i for i, x in enumerate(ranked, 1) if x[0] == a]
        if at:
            n[f"{key}_rank"] = at[0]
    if len(asked) > 1:
        n["longest_median_place"], n["shortest_median_place"] = max(med, key=med.get), min(med, key=med.get)
        n["medians_apart_months"] = round(max(med.values()) - min(med.values()), 6)
    return n


def ordinal(k):
    return f"{k}{'th' if 10 <= k % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(k % 10, 'th')}"


def nth(k, of):
    """A place's rank among `of` ranked, the longest first, in words: the longest, the 2nd longest, the shortest."""
    return "the longest" if k == 1 else "the shortest" if k == of else f"the {ordinal(k)} longest"


def mo(v):
    """Months as the card prints them: one decimal, or two where the figure has a second (the median of an even number of projects, 64.05),
    so that a half is never rounded up for one place and down for another."""
    return fmt(v, 1) if abs(v * 10 - round(v * 10)) < 1e-6 else fmt(v, 2)


def card(rows, meta, n):
    mode, asked, what, when, floor, order = meta["mode"], meta["asked"], meta["what"], meta["when"], meta["floor"], meta["order"]
    county = mode == "counties"
    shown = (lambda p: p if p.lower().endswith((" county", " parish")) else f"{p} County") if county else place_name      # noqa: E731
    short = (lambda p: p) if county else place_name      # noqa: E731
    ranked = [(n[f"rank_{i}_place"], n[f"rank_{i}_median_months"], n[f"rank_{i}_projects"], n[f"rank_{i}_mw"]) for i in range(1, n["places_ranked"] + 1)]
    group = f"counties of {meta['state']}" if county else "states"
    such = f"with at least {floor} such projects"
    if asked:
        keys = ["county"] if county else [slug(a) for a in asked]
        if any(f"{k}_rank" not in n for k in keys):
            raise NoData(f"a place named has fewer than {floor} {what} that reached operation {when} in the regions read")
        if len(asked) == 1:
            k0 = keys[0]
            where = f"{asked[0]} County, {meta['state']}," if county else place_name(asked[0])
            stands = (f"the only {'county of ' + meta['state'] if county else 'state'} {such}" if n["places_ranked"] == 1 else
                      f"{nth(n[k0 + '_rank'], n['places_ranked'])} of the {fmt(n['places_ranked'], 0)} {group} {such}")
            sub = (f"The {fmt(n[k0 + '_projects'], 0)} {what} in {where} that reached commercial operation {when} in the regions read took a median "
                   f"{mo(n[k0 + '_median_months'])} months ({fmt(n[k0 + '_median_months'] / 12, 1)} years) from interconnection request to operation, "
                   + stands)
        else:
            each = [f"{mo(n[k_ + '_median_months'])} months in {place_name(a)} ({fmt(n[k_ + '_projects'], 0)} projects)" for a, k_ in zip(asked, keys)]
            ranks = [ordinal(n[k_ + "_rank"]) for k_ in keys]
            sub = (f"{what[0].upper() + what[1:]} that reached commercial operation {when} in the regions read took a median " + ", ".join(each[:-1]) + " and "
                   + each[-1] + " from interconnection request to operation, the " + ", ".join(ranks[:-1]) + " and " + ranks[-1]
                   + f" longest of the {fmt(n['places_ranked'], 0)} states {such}")
        lead = ("Half of the projects took between: " + "; ".join(
            f"{shown(a)} {mo(n[k_ + '_p25_months'])} and {mo(n[k_ + '_p75_months'])} months ({fmt(n[k_ + '_mw'], 0)} MW in all)" for a, k_ in zip(asked, keys)) + ". "
            + (f"The medians are {mo(n['medians_apart_months'])} months apart. " if len(asked) > 1 else ""))
    else:
        top = ranked[:n["top_n"]]
        if len(top) < 2:
            raise NoData(f"fewer than two {group} have at least {floor} {what} that reached operation {when} in the regions read")
        p, med, c, _ = top[0]
        sub = (f"Of the {fmt(n['places_ranked'], 0)} {group} with at least {floor} {what} that reached commercial operation {when} in the regions read, they took "
               f"{order} from interconnection request to operation in {shown(p)}, a median {mo(med)} months ({fmt(c, 0)} projects); then "
               + ", ".join(f"{short(p2)} {mo(med2)} months ({fmt(c2, 0)})" for p2, med2, c2, _ in top[1:]))
        if n["places_ranked"] < n["top_n"]:
            sub += f"; {SAID.get(n['top_n'], n['top_n'])} were asked and {fmt(n['places_ranked'], 0)} reach the floor of {floor} projects"
        lead = ""
    listed = ranked[:SHOWN_MAX]
    first = "longest" if order == "longest" else "shortest"
    every = (f"{'All ' if len(listed) == len(ranked) else 'The first ' + str(len(listed)) + ' of the '}{fmt(n['places_ranked'], 0)} ranked, {first} first: "
             + "; ".join(f"{short(p)} {mo(med)} months ({fmt(c, 0)} projects, {fmt(mw, 0)} MW)" for p, med, c, mw in listed)
             + ("; the rest are in the CSV" if len(listed) < len(ranked) else "") + ". ")
    if county:
        left = (f"Not ranked, under {floor} projects: {fmt(n['under_floor_places'], 0)} other {'county' if n['under_floor_places'] == 1 else 'counties'} holding "
                f"{fmt(n['under_floor_projects'], 0)} such project{'' if n['under_floor_projects'] == 1 else 's'} in all. " if n["under_floor_places"] else "")
        none = (f"Of the state's projects, {fmt(n['no_place_projects'], 0)} carried no county in the file and stand in no county's figure. "
                if n["no_place_projects"] else "")
        spelt = {}
        for r in rows:
            if r["place"]:
                spelt.setdefault(r["place"], set()).add(r["county"])
        twice = ["; ".join(sorted(v)) for _, v in sorted(spelt.items()) if len(v) > 1]
        none += (f"A county the file writes two ways is one county here ({', '.join(twice)}). " if twice else "")
        scope = (f"The state's {fmt(n['projects'], 0)} such projects together took a median {mo(n['all_median_months'])} months; a project to which the file "
                 "gives no state is not among them. ")
    else:
        names = sorted((place_name(k_[6:-9].upper()), v) for k_, v in n.items() if k_.startswith("under_") and k_.endswith("_projects") and k_ != "under_floor_projects")
        left = (f"Not ranked, under {floor} projects: " + ", ".join(f"{p} {fmt(c, 0)}" for p, c in names) + ". " if names else "")
        by_grid = ", ".join(f"{one_grid} {fmt(n[f'no_place_{one_grid.lower()}_projects'], 0)}" for one_grid in READ_GRIDS if f"no_place_{one_grid.lower()}_projects" in n)
        none = (f"Of the {fmt(n['projects'], 0)} projects, {fmt(n['no_place_projects'], 0)} carried no US state in the file ({by_grid}) and stand in no state's "
                "figure. " if n["no_place_projects"] else "")
        scope = ""
    why = (lead + f"Berkeley Lab's Queued Up data file (2026 edition, through 2025), the {what} of the regions this answer reads ({REGIONS}) that reached "
           f"operation {when} ({meta['kind']}){', fuel ' + meta['fuel'] + ' as the file names it' if meta['fuel'] else ''}"
           + (f", in {meta['state']}" if county else "") + f": the months from request to operation of each, grouped by the {'county' if county else 'state'} "
           f"the file gives, and each group's median, not weighted by MW. A {'county' if county else 'state'} is given a median only with at least {floor} such "
           f"projects. " + every + left + none + scope + "".join(GRID_STATE[c] for c in meta.get("grid_states", ()))
           + f"A state's figure is of its projects in the regions read: its projects in {NOT_READ} are not read. Only projects that reached operation with both "
           "dates held are counted, so this says nothing about projects still waiting or withdrawn; a recent year's completions began long ago, and this is not "
           "the wait of a request made today. A difference between two places says how their finished projects differed, not why.")
    chart = {"kind": "bars_free", "x": [f"{short(p)} ({c})" for p, _, c, _ in listed],
             "x_label": f"{'County, ' + meta['state'] if county else 'State'} (projects), {what} that reached operation {when}, {first} first",
             "series": [{"name": "Median months from request to operation", "type": "bar", "unit": "months", "values": [round(med, 2) for _, med, _, _ in listed]}],
             "y_left_label": "months", "decimals": 0}
    a, b = ranked[0], ranked[-1]
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Median months, request to operation", shown(a[0]), mo(a[1]), shown(b[0]), mo(b[1]), "months"),
                         callout("Projects counted", shown(a[0]), fmt(a[2], 0), shown(b[0]), fmt(b[2], 0), "")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, interconnection_time_states). Python 3, pandas.

Each row is a completed project with its months from interconnection request to operation and its place (a state's code,
or a county of the one state read; empty when the file gives none). The columns mode, asked, top_n, order and floor say
what was asked: the places are ranked by their median months, in the order asked, among those with at least `floor`
projects; a place named is given its median, quartiles and its rank, the longest first.
"""
import re
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "@CSV@"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, keep_default_na=False, dtype=str)
d["months"] = d["months"].astype(float)
d["mw"] = pd.to_numeric(d["mw"], errors="coerce")
mode, order = d["mode"].iloc[0], d["order"].iloc[0]
floor, k = int(d["floor"].iloc[0]), int(d["top_n"].iloc[0])
asked = [a for a in d["asked"].iloc[0].split(";") if a]
print("projects=%d" % len(d))
print("mw=%.6f" % d["mw"].sum())
print("all_median_months=%.6f" % d["months"].median())
print("floor=%d" % floor)
print("top_n=%d" % k)
none = d[d["place"] == ""]
print("no_place_projects=%d" % len(none))
for grid, x in sorted(none.groupby("grid")):
    print("no_place_%s_projects=%d" % (grid.lower(), len(x)))
g = d[d["place"] != ""].groupby("place").agg(median=("months", "median"), projects=("months", "size"), mw=("mw", "sum")).reset_index()
under = g[g["projects"] < floor].sort_values("place")
ranked = g[g["projects"] >= floor].copy()
ranked["key"] = -ranked["median"] if order == "longest" else ranked["median"]
ranked = ranked.sort_values(["key", "place"]).reset_index(drop=True)      # in the order asked, a tie by the place's name
print("places=%d" % len(g))
print("places_ranked=%d" % len(ranked))
print("under_floor_places=%d" % len(under))
print("under_floor_projects=%d" % under["projects"].sum())
for i in range(len(ranked)):
    print("rank_%d_place=%s" % (i + 1, ranked["place"][i]))
    print("rank_%d_median_months=%.6f" % (i + 1, ranked["median"][i]))
    print("rank_%d_projects=%d" % (i + 1, ranked["projects"][i]))
    print("rank_%d_mw=%.6f" % (i + 1, ranked["mw"][i]))
if mode == "states":
    for p, c in zip(under["place"], under["projects"]):
        print("under_%s_projects=%d" % (re.sub(r"[^a-z0-9]+", "_", p.lower()).strip("_"), c))
med = {}
for a in asked:
    key = "county" if mode == "counties" else re.sub(r"[^a-z0-9]+", "_", a.lower()).strip("_")
    x = d[d["place"] == a]
    med[a] = x["months"].median()
    print("%s_projects=%d" % (key, len(x)))
    print("%s_median_months=%.6f" % (key, med[a]))
    print("%s_p25_months=%.6f" % (key, x["months"].quantile(0.25)))
    print("%s_p75_months=%.6f" % (key, x["months"].quantile(0.75)))
    print("%s_mw=%.6f" % (key, x["mw"].sum()))
    at = ranked.index[ranked["place"] == a]
    if len(at):
        print("%s_rank=%d" % (key, at[0] + 1))
if len(asked) > 1:
    print("longest_median_place=%s" % max(med, key=med.get))
    print("shortest_median_place=%s" % min(med, key=med.get))
    print("medians_apart_months=%.6f" % (max(med.values()) - min(med.values())))
'''.replace("@CSV@", CSV_NAME)


def stata(nhead):
    return do_file([
        "* ERW Research, interconnection_time_states: reproduces the card's ranking of places from its CSV",
        "* The list is the longest median first, whatever the card's order: the CSV's column named order says which the card used, and its column asked the places named",
        "* Stata's default percentile rule differs from the linear rule the card uses when a quartile falls between two projects; the median is the same",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring months mw top_n floor, replace force",
        'display "projects=" _N',
        "quietly summarize months, detail",
        'display "all_median_months=" %12.6f r(p50)',
        'count if place == ""',
        'display "no_place_projects=" r(N)',
        'drop if place == ""',
        "collapse (median) median_months = months (p25) p25_months = months (p75) p75_months = months (count) projects = months (sum) mw (first) floor top_n, by(place)",
        'display "places=" _N',
        "keep if projects >= floor",
        'display "places_ranked=" _N',
        "gsort -median_months place",
        "gen rank = _n",
        "format median_months p25_months p75_months %12.6f",
        "format mw %14.3f",
        "list rank place median_months projects mw p25_months p75_months, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)
