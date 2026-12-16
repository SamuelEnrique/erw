"""Research answer: how many projects, and how many MW, stand in a grid's interconnection queue: active (or withdrawn, or
completed), all fuels or one.

Chain 840 (part D2, the sixty's d02, i05 and c04, refused until now). For ERCOT and CAISO, the operator's own current queue
report as the warehouse holds it (ercot_interconnection_queue: ERCOT's Generation Interconnection Status report;
caiso_interconnection_queue: CAISO's queue report; both read through gridstatus, the report's date said). For the
Southwest Power Pool and Berkeley Lab's non-ISO West and Southeast, Berkeley Lab's Queued Up data file (lbnl_interconnection_queue,
the 2026 edition, the queues as they stood at the end of 2025), which the card says. The status is the one asked (active
when none is), the fuel the one named (all when none is). A project listed with two technologies (solar with storage) is
counted under each it names, and its MW is the whole project's as the report gives it: the card says how many such
hybrids are in the count. Berkeley Lab gives each technology's own MW, which is used for its regions.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "queue_mw"
TITLE = "WHAT STANDS IN A GRID'S INTERCONNECTION QUEUE"
ASKS = ("How many projects, and how many MW, are active (or withdrawn, or completed) in the interconnection queue of ERCOT, CAISO, "
        "the Southwest Power Pool, or the non-ISO West or Southeast, all fuels or one?")
MATCH = [("queue",), ("interconnection", "active", "withdrawn", "withdraw", "pending", "projects", "requests", "completed"),
         ("mw", "megawatt", "gw", "gigawatt", "capacity", "how many", "how much")]
AVOID = ("how long", "median", "months", "duration", "wait time", "waiting time", " the wait", "delay", "price", "cost", "fee", "forecast", "data center", "large load")
PLACES = {"ercot", "texas", "caiso", "california", "spp", "southwest power pool", "west", "southeast"}
COVERS = {"wait"}      # chain 840 (D2, t01): "waiting in the queue" is standing in it; how long a wait is goes elsewhere (AVOID)
TAKES_QUESTION = True
TABLES = ["ercot_interconnection_queue", "caiso_interconnection_queue", "lbnl_interconnection_queue"]
GRIDS = {"ERCOT": ((" ercot ", " texas "), "ercot_interconnection_queue"), "CAISO": ((" caiso ", " california "), "caiso_interconnection_queue"),
         "SPP": ((" spp ", " southwest power pool "), "lbnl_interconnection_queue"), "West": ((" west ", " western "), "lbnl_interconnection_queue"),
         "Southeast": ((" southeast ", " southeastern "), "lbnl_interconnection_queue")}
WORDS = {"ERCOT": "ERCOT", "CAISO": "CAISO", "SPP": "the Southwest Power Pool", "West": "the West outside the ISOs", "Southeast": "the Southeast"}
# chain 840 (window 2's rows BW43 and BW44): "steam turbine" is not a fuel. ERCOT's report names the fuel before the
# technology ("Gas - Steam Turbine ...", "Nuclear - Steam Turbine ..."), so its gas is the word gas; CAISO's table names
# the technology only, and a steam turbine there may be geothermal, solar thermal or gas: it is not counted as gas, and
# the card says how many such projects were left out. Nuclear is read by its own word
FUELS = {"battery": ("batter", "storage"), "solar": ("solar", "photovoltaic"), "wind": ("wind",), "gas": ("gas", "combined cycle", "combustion turbine",
                                                                                                      "reciprocating"),
         "nuclear": ("nuclear",)}
ASKED_FUEL = {"battery": (" batter", " storage"), "solar": (" solar",), "wind": (" wind",), "gas": (" gas ", " natural gas"), "nuclear": (" nuclear",)}
CSV_NAME = "erw_2026_research_queue_mw.csv"


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    grids = [g for g, (words, _) in GRIDS.items() if any(w in q for w in words)]
    if len(grids) > 1:
        # chain 910 (session 23042, the fifth thirty's gd03): two grids named were told "no grid this answer reads, or more than one".
        # The refusal now says which, and why the queues are not set or added together (session 23014's reason, in the reader's words)
        raise NoData(f"the question names more than one grid ({', '.join(WORDS[g] for g in grids)}); each grid's queue is read from a different "
                     "report of a different day (ERCOT's and CAISO's own reports, Berkeley Lab's yearly file for the others), so this answer "
                     "does not add them or set one against another: ask for one grid at a time")
    if not grids:
        raise NoData("the question names no grid this answer reads (ERCOT, CAISO, the Southwest Power Pool, the West or the Southeast)")
    fuels = [f for f, words in ASKED_FUEL.items() if any(w in q for w in words)]
    other = [w for w in ("hydro", "geothermal", "coal", "biomass", "hydrogen", " oil ", "offshore", "pumped") if w in q]
    if other:      # chain 840 (window 2's row BW62): a fuel the card does not read is not answered with every fuel's projects
        raise NoData(f"the question names {other[0].strip()}; this answer reads battery, solar, wind, gas and nuclear projects, or all")
    if len(fuels) > 1:
        # chain 910 (session 23070): two fuels each asked in their own words ("how many MW of solar and how many MW of storage") are split
        # into two questions before this answer is asked (engine._sides_listed); "solar and storage" in one breath may be hybrids, and stays
        raise NoData(f"the question names more than one fuel ({', '.join(fuels)}); this answer reads one, or all, and gives two side by side "
                     "when each is asked in its own words (\"how many MW of solar and how many MW of storage\")")
    # chain 910 (session 23013; found by the side-by-side build): "what share of the MW in ERCOT's queue is battery storage" was
    # given the projects and the MW, not a share. A share is refused by name; the answer does not divide one figure by another
    part = re.search(r"\b(share|percent|percentage|proportion|fraction|ratio)\b", q)
    if part:
        raise NoData(f"the question asks for a {part.group(1)}; this answer gives the projects and the MW of one fuel, or of all fuels, in one queue, "
                     "and does not divide one by the other")
    # chain 910 (session 23017, the third twenty's k04): "compared with a year ago" was given the report as it stands, with no comparison
    then = re.search(r" (a year ago|year ago|a year earlier|year earlier|the year before|last year|years ago|a month ago|changed|change|grown|growth|grew|risen|rose|fallen|fell|trend|over time|since|than it was|than before) ", q)
    if then:
        raise NoData(f"the question says \"{then.group(1)}\"; the queue is read as its report stands on one day, and this answer does not compare "
                     "it with an earlier day")
    # chain 910 (session 23058, the seventh thirty's ia04): "of the solar capacity that has left CAISO's queue, how much was built and how much
    # was withdrawn" was given the withdrawn alone, and "how many solar projects in CAISO's queue were built" the active ones. "Built" and
    # the like name the completed; both outcomes named together are refused by name: what left a queue is the queue outcomes answer's
    built = any(w in q for w in (" completed ", " operating ", " operational ", " in service ", " built ", " came online ", " commercial operation "))
    if " withdr" in q and built:
        raise NoData("the question asks for both the completed and the withdrawn; this answer gives one status of a queue, and what became of the "
                     "projects that left a queue (the share that reached operation and the share that withdrew) is asked as such")
    if " active " in q and (" withdr" in q or built):
        raise NoData(f"the question names two statuses of a queue (active and {'withdrawn' if ' withdr' in q else 'completed'}); this answer gives "
                     "the projects and the MW of one status at a time")
    status = "withdrawn" if " withdr" in q else "completed" if built else "active"
    if re.search(r"\b(19|20)\d\d\b", q):
        raise NoData("the queue is read as its report stands, not as of a year named")
    return grids[0], (fuels[0] if fuels else None), status


def poss(words):
    """The possessive: "ERCOT's", "the West outside the ISOs'" (chain 840)."""
    return words + ("'" if words.endswith("s") else "'s")


def has(text, fuel):
    t = (text or "").lower()
    if fuel == "gas" and "nuclear" in t:
        return False
    return any(w in t for w in FUELS[fuel])


def compute(in_dir=None, question=None):
    grid, fuel, status = read_question(question)
    table = GRIDS[grid][1]
    d = read_table(table, in_dir)
    switched = None
    if table != "lbnl_interconnection_queue" and status not in set(d["status"]):
        # chain 840 (D2, the third twenty's t06): ERCOT's report as held carries no withdrawn projects at all; that is not zero
        switched = f"{grid}'s own queue report as held lists no {status} projects at all, so Berkeley Lab's file is read instead"
        table = "lbnl_interconnection_queue"
        d = read_table(table, in_dir)
    rows = []
    if table == "lbnl_interconnection_queue":
        d = d[d["region"] == grid]
        want = {"active": ("active",), "withdrawn": ("withdrawn",), "completed": ("operating",)}[status]
        d = d[d["status"].isin(want)]
        for _, r in d.iterrows():
            parts = [(str(r.get(f"type_{k}") or ""), r.get(f"mw_{k}")) for k in (1, 2, 3)]
            # chain 840 (window 2's row BW55): a hybrid's types are read whether or not the file gives each its MW. Where it
            # does not (SPP's file gives the whole MW under the first type), the project is counted with its whole MW, as the
            # card does for ERCOT's own report, and marked, so the card can say how many such hybrids its count holds
            types = [t for t, _ in parts if t and t.lower() != "nan"]
            parts = [(t, float(m)) for t, m in parts if t and t.lower() != "nan" and str(m).strip() not in ("", "nan")]
            unsplit = int(len(types) > 1 and len(parts) < len(types))
            if fuel and not any(has(t, fuel) for t in types):
                continue
            mw = (float(r["capacity_mw"] or 0) if (unsplit or not fuel) else sum(m for t, m in parts if has(t, fuel)))
            rows.append({"grid": grid, "queue_id": r["q_id"], "name": r["name"], "status": status, "technology": r["type_clean"], "mw": round(mw, 3),
                         "hybrid": int(len(types) > 1), "unsplit": unsplit, "queue_date": r["q_date"], "report": r["vintage"], "table": table,
                         "read": r["retrieved_at"]})
        report = "Berkeley Lab's Queued Up data file, 2026 edition (the queues at the end of 2025)"
    else:
        d = d[d["status"] == status]
        steam = d[d["fuel_technology"].fillna("").str.lower().str.contains("steam turbine")
                  & ~d["fuel_technology"].fillna("").str.lower().str.contains("gas|nuclear|coal|fuel oil|water|hydrogen")]
        steam_left = (len(steam), round(float(pd.to_numeric(steam["capacity_mw"], errors="coerce").fillna(0).sum()), 3)) if fuel == "gas" and len(steam) else None
        for _, r in d.iterrows():
            tech = str(r["fuel_technology"] or "")
            if fuel and not has(tech, fuel):
                continue
            rows.append({"grid": grid, "queue_id": r["queue_id"], "name": r["name"], "status": status, "technology": tech,
                         "mw": round(float(r["capacity_mw"] or 0), 3), "hybrid": int("+" in tech), "queue_date": r["queue_date"],
                         "report": r["vintage"], "table": table, "read": r["retrieved_at"]})
        report = f"{grid}'s own queue report, the latest read"      # chain 840 (BW71): the day read is in the sentence, not in the line typed back
    if not rows:
        raise NoData(f"no {status} {fuel + ' ' if fuel else ''}projects are listed in {poss(WORDS[grid])} queue")
    what = f"{fuel} " if fuel else ""
    return rows, {"tables": [table_line(table, in_dir)], "grid": grid, "words": WORDS[grid], "fuel": fuel, "status": status, "report": report,
                  "lbnl": table == "lbnl_interconnection_queue", "switched": switched,
                  "steam_left": steam_left if table != "lbnl_interconnection_queue" else None,
                  "asks": f"How many {what}projects, and how many MW, are {status} in {poss(WORDS[grid])} interconnection queue ({report})?"}


def numbers(rows):
    return {"projects": len(rows), "mw": round(sum(r["mw"] for r in rows), 6), "hybrids": sum(r["hybrid"] for r in rows),
            "unsplit": sum(r.get("unsplit") or 0 for r in rows), "mw_unsplit": round(sum(r["mw"] for r in rows if r.get("unsplit")), 6),
            "mw_single": round(sum(r["mw"] for r in rows if not r["hybrid"]), 6), "largest_mw": max(r["mw"] for r in rows)}


def card(rows, meta, n):
    one = n["projects"] == 1      # session 23070: "1 battery project ... was active", not "1 battery projects ... were"
    what = (f"{meta['fuel']} " if meta["fuel"] else "") + ("project" if one else "projects")
    verb = {"active": "was active in" if one else "were active in", "withdrawn": "had withdrawn from", "completed": "had completed"}[meta["status"]]
    sub = (f"{fmt(n['projects'], 0)} {what}, {fmt(n['mw'] / 1000, 1)} GW in all, {verb} {poss(meta['words'])} interconnection queue"
           + (" by the end of 2025, as Berkeley Lab's data file gives it" if meta["lbnl"] else f", in {meta['grid']}'s queue report read on {rows[0]['report']}"))
    if meta["status"] == "completed" and not meta["lbnl"]:
        sub = sub.replace("had completed " + poss(meta["words"]) + " interconnection queue", "were listed as completed in " + poss(meta["words"]) + " interconnection queue")
    hy = ""
    if meta["fuel"] and n["hybrids"]:
        hy = (f" {fmt(n['hybrids'], 0)} of them are hybrids, " + (("whose MW here is the {0} part only, as Berkeley Lab gives it.".format(meta["fuel"])
              if not n.get("unsplit") else f"of which {fmt(n['unsplit'], 0)} are counted with their whole MW ({fmt(n['mw_unsplit'] / 1000, 1)} GW): "
              f"Berkeley Lab's file gives their MW under one type, not split between {meta['fuel']} and the rest.") if meta["lbnl"]
              else f"whose MW is the whole project's, as the report gives it; the {fmt(n['projects'] - n['hybrids'], 0)} single-technology projects hold "
                   f"{fmt(n['mw_single'] / 1000, 1)} GW."))
    why = (f"{meta['report']}: the requests listed as {meta['status']}" + (f" whose technology names {meta['fuel']}" if meta["fuel"] else "")
           + ", their capacity summed as the report gives it." + hy + " A request in the queue is not a plant: many withdraw before they are built."
           + (f" {meta['switched'][0].upper() + meta['switched'][1:]}." if meta.get("switched") else "")
           + (f" {meta['grid']}'s table gives each project's technology, not its fuel: {fmt(meta['steam_left'][0], 0)} steam-turbine projects "
              f"({fmt(meta['steam_left'][1], 1)} MW) are not counted here, since geothermal, solar thermal and gas plants all use one." if meta.get("steam_left") else ""))
    by = {}
    for r in rows:
        y = str(r["queue_date"])[:4] if str(r["queue_date"])[:2] in ("19", "20") else "date not given"
        by[y] = by.get(y, 0.0) + r["mw"]
    ys = sorted(by)
    chart = {"kind": "bars_free", "x": ys, "x_label": f"Year the request entered the queue, {meta['words']}",
             "series": [{"name": "MW", "type": "bar", "unit": "MW", "values": [round(by[y], 0) for y in ys]}], "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{meta['words'][0].upper() + meta['words'][1:]}, {meta['status']}", "projects", fmt(n["projects"], 0), "GW", fmt(n["mw"] / 1000, 1))]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, queue_mw). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
print("projects=%%d" %% len(d))
print("mw=%%.3f" %% d["mw"].sum())
print("hybrids=%%d" %% d["hybrid"].sum())
print("mw_single=%%.3f" %% d.loc[d["hybrid"] == 0, "mw"].sum())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, queue_mw: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring mw hybrid, replace force",
        'display "projects=" _N',
        "egen t = total(mw)",
        'display "mw=" %14.3f t[1]',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's row BW53, p08: the queue stage is not in the card's count)
AVOID = tuple(globals().get("AVOID", ())) + ("signed", "agreement", " ia ", "sgia", "lgia", "facilities study", "feasibility")


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = "How many projects, and how many MW, are active in ERCOT's interconnection queue?"


# chain 910 (session 23014): side by side (engine.side_by_side). The fuels are this answer's interchangeable entities, each
# by the words ASKED_FUEL reads; the grids are not (their queues come from different reports of different days). The one
# number the fuels are compared on is the MW when the question asks for MW or capacity, the count of projects when it asks
# for projects alone, and no card when it asks for both. A project that names two technologies is counted under each fuel
# it names, as in the single answer, so the sides of a grid with hybrids overlap: each side's own paragraph says how many
SIDES = (("battery storage", "batteries", "battery", "storage"), ("solar",), ("wind",), ("gas", "natural gas"), ("nuclear",))


def SIDE_NUMBER(question, meta, n):      # noqa: N802
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    mw = bool(re.search(r" (mw|megawatts?|gw|gigawatts?|capacity|how much) ", q))
    count = bool(re.search(r" (projects?|requests?) ", q))
    if mw and count:
        raise NoData("the question asks for both the projects and their MW; side by side sets one figure against the other")
    where = ({"active": "active in", "withdrawn": "withdrawn from", "completed": "listed as completed in"}[meta["status"]]
             + f" {poss(meta['words'])} interconnection queue ({meta['report']})")
    return ("projects", f"Projects {where}", "projects", 0) if count else ("mw", f"MW {where}", "MW", 0)


# chain 910 (session 23151, the fourteenth thirty's pd03, a storage developer's "How many battery storage requests were still active in SPP's
# interconnection queue at the end of 2025, and how many MW?", refused for naming 2025). Berkeley Lab's file, which this answer reads for SPP,
# the West and the Southeast, gives the queues as they stood at the end of a year (its vintage says which: "through 2025"). "At the end of"
# that year (by, as of, year-end, 31 December) is the file's own day, and is read; any other year's end is refused, saying which year the
# file gives. ERCOT's and CAISO's own reports stand on the day they were read, and a year's end is refused for them by name. Any other year
# named stays refused as before
ANY_YEAR = True
YEAR_END = re.compile(r"(?:\b(?:at|by|as of|as at|on|until|through|to)\s+)?(?:the\s+)?\b(?:end|close) of (?:the year )?((?:19|20)\d\d)\b|"
                      r"(?:\b(?:at|by|as of|on)\s+)?\byear[- ]end(?: of)? ((?:19|20)\d\d)\b|\b((?:19|20)\d\d) year[- ]end\b|"
                      r"(?:\b(?:on|as of|at|by)\s+)?\b(?:31 december|december 31,?) ((?:19|20)\d\d)\b", re.IGNORECASE)
_compute_151 = compute


def compute(in_dir=None, question=None):      # noqa: F811
    m = YEAR_END.search(question or "")
    if not m:
        return _compute_151(in_dir, question)
    year = next(g for g in m.groups() if g)
    rest = YEAR_END.sub(" ", question, count=1)
    grid, _fuel, status = read_question(rest)
    if GRIDS[grid][1] != "lbnl_interconnection_queue" and status != "withdrawn":      # withdrawn may be read from Berkeley Lab's file (BW, t06)
        raise NoData(f"the question asks for the queue at the end of {year}; {poss(WORDS[grid])} queue is read from its own report as it stands on "
                     f"the day read, and the queue as it stood at the end of {year} is not held")
    rows, meta = _compute_151(in_dir, rest)
    if not meta["lbnl"]:
        raise NoData(f"the question asks for the queue at the end of {year}; {poss(meta['words'])} queue is read from its own report as it stands on "
                     f"the day read ({rows[0]['report']}), and the queue as it stood at the end of {year} is not held")
    held = sorted({mm.group(1) for r in rows for mm in [re.search(r"through ((?:19|20)\d\d)", str(r["report"]))] if mm})
    if held != [year]:
        raise NoData(f"the question asks for the queue at the end of {year}; Berkeley Lab's file as held gives the queues at the end of "
                     f"{' and '.join(held) or 'a year it does not name'}")
    meta["year_end"] = year
    return rows, meta


# chain 910 (session 23165, the fifteenth thirty's qb02 and qd04: a lender's "Of the solar projects that entered ERCOT's interconnection queue
# in 2021, how many had withdrawn by the end of 2025, and how many MW?" and a venture investor's "How many battery projects entered ERCOT's
# interconnection queue in 2023, and how many MW did they request?", both refused for naming a year). A year of entry named ("entered ... in
# 2021", joined, filed, submitted) is read from Berkeley Lab's file for every grid, ERCOT's and CAISO's included, since their own reports as
# held list no withdrawn requests: the requests whose queue year (Berkeley Lab's q_year, as the queue outcomes answer reads it) is that year,
# of the fuel named, every status, each status's count and MW as the file stood at the end of its year ("by the end of 2025", that year, is
# read; any other year's end is refused by name). A status named leads the card. Requests dated in the year by their queue date but given no
# q_year by Berkeley Lab are not counted, and the card says how many
ENTRY_165 = re.compile(r"\b(?:entered|entering|joined|joining|filed|submitted|applied|queued)\b[^.?;]{0,80}?\b(?:in|during) ((?:19|20)\d\d)\b",
                       re.IGNORECASE)
STATUS_WORDS_165 = {"operating": "reached operation", "withdrawn": "had withdrawn", "active": "were still active", "suspended": "were suspended"}
_compute_165 = compute


def _says_165(status, k):
    return STATUS_WORDS_165[status].replace("were ", "was ") if k == 1 else STATUS_WORDS_165[status]


_numbers_165 = numbers
_card_165 = card


def compute(in_dir=None, question=None):      # noqa: F811
    m = ENTRY_165.search(question or "")
    if not m:
        return _compute_165(in_dir, question)
    year = m.group(1)
    rest = question[:m.start(1)] + " " + question[m.end(1):]
    end = YEAR_END.search(rest)
    end_year = None
    if end:
        end_year = next(g for g in end.groups() if g)
        rest = YEAR_END.sub(" ", rest, count=1)
    low = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", rest.lower())) + " "
    built = any(w in low for w in (" completed ", " operating ", " operational ", " in service ", " built ", " came online ", " commercial operation "))
    named = "withdrawn" if " withdr" in low else "operating" if built else "active" if " still active " in low or " remain active " in low else None
    grid, fuel, _status = read_question(re.sub(r"\b(?:19|20)\d\d\b", " ", rest))
    d = read_table("lbnl_interconnection_queue", in_dir)
    file_years = sorted({mm.group(1) for v in d["vintage"].dropna().unique() for mm in [re.search(r"through ((?:19|20)\d\d)", str(v))] if mm})
    if len(file_years) != 1:
        raise NoData("Berkeley Lab's file as held does not say the one year it stands at the end of")
    fy = file_years[0]
    if end_year and end_year != fy:
        raise NoData(f"the question asks for the queue at the end of {end_year}; Berkeley Lab's file as held gives the queues at the end of {fy}, "
                     "and a request's status at an earlier year's end is not held for every request")
    if year > fy:
        raise NoData(f"the question names projects that entered the queue in {year}; Berkeley Lab's file as held runs to the end of {fy}")
    d = d[d["region"] == grid]
    qy = d["q_year"].fillna("").astype(str).str.replace(r"\.0$", "", regex=True).str.strip()
    rows, undated = [], 0
    for (_, r), y in zip(d.iterrows(), qy):
        parts = [(str(r.get(f"type_{k}") or ""), r.get(f"mw_{k}")) for k in (1, 2, 3)]
        types = [t for t, _ in parts if t and t.lower() != "nan"]
        parts = [(t, float(mw)) for t, mw in parts if t and t.lower() != "nan" and str(mw).strip() not in ("", "nan")]
        unsplit = int(len(types) > 1 and len(parts) < len(types))
        if fuel and not any(has(t, fuel) for t in types):
            continue
        if y != year:
            if not y and str(r.get("q_date") or "")[:4] == year:
                undated += 1
            continue
        mw = float(r["capacity_mw"] or 0) if (unsplit or not fuel) else sum(x for t, x in parts if has(t, fuel))
        st = r["status"] if r["status"] in STATUS_WORDS_165 else "other"
        rows.append({"grid": grid, "queue_id": r["q_id"], "name": r["name"], "status": st, "technology": r["type_clean"], "mw": round(mw, 3),
                     "hybrid": int(len(types) > 1), "unsplit": unsplit, "queue_date": r["q_date"], "queue_year": year, "cohort": 1,
                     "report": r["vintage"], "table": "lbnl_interconnection_queue", "read": r["retrieved_at"]})
    if not rows:
        raise NoData(f"no {fuel + ' ' if fuel else ''}requests in {poss(WORDS[grid])} queue have the queue year {year} in Berkeley Lab's file")
    what = f"{fuel} " if fuel else ""
    return rows, {"tables": [table_line("lbnl_interconnection_queue", in_dir)], "grid": grid, "words": WORDS[grid], "fuel": fuel,
                  "status": named or "all", "named": named, "entry_year": year, "file_year": fy, "undated": undated, "lbnl": True, "switched": None,
                  "steam_left": None, "report": f"Berkeley Lab's Queued Up data file, {rows[0]['report']}",
                  "asks": f"Of the {what}requests that entered {poss(WORDS[grid])} interconnection queue in {year}, how many, and how many MW, had "
                          f"withdrawn, reached operation, or were still active or suspended at the end of {fy} (Berkeley Lab's data file)?"}


def numbers(rows):      # noqa: F811
    out = _numbers_165(rows)
    if rows and rows[0].get("cohort"):
        for s in ("operating", "withdrawn", "active", "suspended", "other"):
            g = [r for r in rows if r["status"] == s]
            out[f"{s}_projects"] = len(g)
            out[f"{s}_mw"] = round(sum(r["mw"] for r in g), 6)
    return out


def card(rows, meta, n):      # noqa: F811
    if not meta.get("entry_year"):
        return _card_165(rows, meta, n)
    y, fy, words = meta["entry_year"], meta["file_year"], poss(meta["words"])
    what = (f"{meta['fuel']} " if meta["fuel"] else "") + ("request" if n["projects"] == 1 else "requests")

    def part(s):
        return f"{fmt(n[s + '_projects'], 0)} {_says_165(s, n[s + '_projects'])} ({fmt(n[s + '_mw'], 0)} MW)"
    order = ["withdrawn", "operating", "active", "suspended"]
    if meta["named"]:
        order.remove(meta["named"])
        lead = (f"Of the {fmt(n['projects'], 0)} {what} that entered {words} interconnection queue in {y}, {fmt(n[meta['named'] + '_projects'], 0)} "
                f"{_says_165(meta['named'], n[meta['named'] + '_projects'])} by the end of {fy}, {fmt(n[meta['named'] + '_mw'], 0)} MW of the {fmt(n['mw'], 0)} MW requested")
        sub = lead + "; " + ", ".join(part(s) for s in order) + ", as Berkeley Lab's data file gives it"
    else:
        sub = (f"{fmt(n['projects'], 0)} {what} entered {words} interconnection queue in {y}, {fmt(n['mw'], 0)} MW requested "
               f"({fmt(n['mw'] / 1000, 1)} GW). By the end of {fy}, as Berkeley Lab's data file gives it, " + ", ".join(part(s) for s in order))
    if n["other_projects"]:
        sub += f"; {fmt(n['other_projects'], 0)} of another status ({fmt(n['other_mw'], 0)} MW)"
    hy = ""
    if meta["fuel"] and n["hybrids"] and n["unsplit"] == n["hybrids"]:
        hy = (f" {fmt(n['hybrids'], 0)} of them are hybrids, each counted with its whole MW ({fmt(n['mw_unsplit'], 0)} MW in all): Berkeley Lab's "
              f"file does not split their MW between {meta['fuel']} and the rest.")
    elif meta["fuel"] and n["hybrids"]:
        hy = (f" {fmt(n['hybrids'], 0)} of them are hybrids, whose MW here is the {meta['fuel']} part where Berkeley Lab splits it"
              + (f" and the whole project's for {fmt(n['unsplit'], 0)} it does not split ({fmt(n['mw_unsplit'], 0)} MW)." if n["unsplit"] else "."))
    why = (f"{meta['report']}: the requests of region {meta['grid']} whose queue year (Berkeley Lab's q_year) is {y}"
           + (f", whose technology names {meta['fuel']}" if meta["fuel"] else "") + ", every status, their capacity summed as the file gives it. "
           + f"Berkeley Lab's file is read for {meta['grid']} because the operator's own report as held lists no withdrawn requests." * (meta["grid"] in ("ERCOT", "CAISO"))
           + hy + (f" Berkeley Lab gives no queue year to {fmt(meta['undated'], 0)} further {meta['fuel'] + ' ' if meta['fuel'] else ''}request"
                   f"{'' if meta['undated'] == 1 else 's'} whose queue date is in {y}; {'it is' if meta['undated'] == 1 else 'they are'} not counted."
                   if meta["undated"] else "")
           + " A request is not a plant: the MW is what was asked for, not what was built.")
    st = ["withdrawn", "operating", "active", "suspended"] + (["other"] if n["other_projects"] else [])
    chart = {"kind": "bars_free", "x": st, "x_label": f"Status at the end of {fy}, requests that entered {words} queue in {y}",
             "series": [{"name": "MW", "type": "bar", "unit": "MW", "values": [round(n[s + "_mw"], 0) for s in st]}], "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{meta['words'][0].upper() + meta['words'][1:]}, entered in {y}", "requests", fmt(n["projects"], 0), "MW",
                                 fmt(n["mw"], 0))]}


PY = PY + '''if "cohort" in d.columns:      # session 23165: the requests that entered in one year, by their status at the file's year end
    for s in ("operating", "withdrawn", "active", "suspended", "other"):
        g = d[d["status"] == s]
        print("%s_projects=%d" % (s, len(g)))
        print("%s_mw=%.3f" % (s, g["mw"].sum()))
'''


# chain 910 (session 23183, the sixteenth thirty's rd03, a venture investor's "How many GW of solar requests sat active in CAISO's interconnection
# queue at the end of 2025, against storage requests?", refused: CAISO's own report stands on the day read). Berkeley Lab's file holds ERCOT's
# and CAISO's queues too, as they stood at the end of the year it names; a year's end asked of either is read from it when it is that year,
# and the card says that the grid's own report, as held, stands on the day it was read. Any other year's end stays refused as before
_compute_183 = compute


def compute(in_dir=None, question=None):      # noqa: F811
    m = YEAR_END.search(question or "")
    if not m or ENTRY_165.search(question or ""):
        return _compute_183(in_dir, question)
    grid, _fuel, status = read_question(YEAR_END.sub(" ", question, count=1))
    if grid not in ("ERCOT", "CAISO") or status == "withdrawn":
        return _compute_183(in_dir, question)
    keep = GRIDS[grid]
    GRIDS[grid] = (keep[0], "lbnl_interconnection_queue")
    try:
        rows, meta = _compute_183(in_dir, question)
    finally:
        GRIDS[grid] = keep
    year = next(g for g in m.groups() if g)
    meta["switched"] = (f"{grid}'s own queue report, as held, stands on the day it was read, so {poss(grid)} queue at the end of {year} is read "
                        "from Berkeley Lab's file, which gives it as it stood then")
    return rows, meta
# session 23183: "how many GW of solar requests" asks for GW; the requests are what the GW belongs to, not a count asked beside it. Side by
# side, "MW (or GW) of ... requests (projects)" is read as the MW alone; a count asked in its own words ("how many requests") stays a count
_side_number_183 = SIDE_NUMBER
_MW_OF_183 = re.compile(r"\b(mw|megawatts?|gw|gigawatts?) of ((?:[a-z]+ ){0,3}?)(?:projects?|requests?)\b", re.IGNORECASE)


def SIDE_NUMBER(question, meta, n):      # noqa: F811, N802
    return _side_number_183(_MW_OF_183.sub(r"\1 of \2capacity", question or ""), meta, n)


# chain 910 (session 23197, the seventeenth thirty's sd01, a venture investor's "In 2022, how many storage requests joined CAISO's queue,
# totaling how many MW?", refused as a queue "as of a year named"). A year of entry said before the word of entry ("in 2022, how many ...
# joined") is the same year of entry as "joined ... in 2022" (session 23165): the year is moved after the word and the question read so. A
# year said before with no word of entry after it is left as it was
ENTRY_BEFORE_197 = re.compile(r"\b(?:in|during) ((?:19|20)\d\d)\b(?=[^.?;]{0,80}?\b(entered|entering|joined|joining|filed|submitted|applied|queued)\b)",
                              re.IGNORECASE)
_compute_197 = compute


def compute(in_dir=None, question=None):      # noqa: F811
    q = question or ""
    m = ENTRY_BEFORE_197.search(q)
    if m and not ENTRY_165.search(q):
        verb = re.search(rf"\b{m.group(2)}\b", q[m.end():])
        at = m.end() + verb.end()
        q = q[:m.start()] + q[m.end():at] + f" in {m.group(1)}" + q[at:]
    return _compute_197(in_dir, q)
