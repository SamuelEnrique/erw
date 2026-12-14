"""Research answer: what share of the MW (or of the projects) active in a grid's interconnection queue is in projects that
name battery storage, solar, wind, gas or nuclear, in one queue or in up to three.

Chain 910 (session 23015; the thirty's i03, refused until now: "What share of the MW in ERCOT's and CAISO's interconnection
queues is battery storage, against solar and against gas?"). The figures are the queue card's own (q_queue_mw): for each
grid named, that card is asked once for every active project and once for each fuel, and a share here is one of its MW
figures divided by another. So the tables, the reading of a technology as a fuel, and the treatment of a project that
names two technologies are that card's and are not written a second time: ERCOT's and CAISO's own queue reports as the
warehouse holds them, Berkeley Lab's Queued Up file (the queues at the end of 2025) for the Southwest Power Pool and
Berkeley Lab's non-ISO West and Southeast.

What a share is here, and is not. The denominator is the MW of every active project of the queue, whatever its
technology. The numerator is the MW of the active projects whose technology names the fuel. In ERCOT's and CAISO's own
reports a project that names two technologies (solar with storage) is counted under each with the whole project's MW,
so the shares of two fuels overlap and the shares of all five can pass 100 percent: the card says how many such projects
each queue holds. Berkeley Lab gives each technology its own MW, used for its regions. The queues of two grids are read
from reports of different days and, for Berkeley Lab's regions, of a different kind: the card names each report and its
day. A request in the queue is not a plant.

Active projects only: what left a queue is the queue outcomes card's question (q_queue_outcomes).
"""

import os
import re

import q_queue_mw as queue
from research_common import NoData, callout, do_file, fmt, table_line

NAME = "queue_fuel_shares"
TITLE = "WHAT SHARE OF A GRID'S INTERCONNECTION QUEUE EACH FUEL HOLDS"
ASKS = ("What share of the MW, or of the projects, active in the interconnection queue of ERCOT, CAISO, the Southwest Power Pool, or the "
        "non-ISO West or Southeast is battery storage, solar, wind, gas or nuclear, in one queue or in up to three?")
EXAMPLE = "What share of the MW active in ERCOT's interconnection queue is battery storage, solar and gas?"
# four groups: the queue card (q_queue_mw, three groups) reads the same words and gives projects and MW, not a share
MATCH = [("queue",), ("share", "percent", "proportion", "fraction"),
         ("batter", "storage", "solar", "wind", " gas", "nuclear", "fuel", "technolog", "renewable", "clean", "fossil", "thermal", "carbon", "dispatchable"),
         ("interconnect", "project", "request", " mw ", "megawatt", " gw ", "gigawatt", "capacity", "active")]
AVOID = ("how long", "median", "months", "duration", "wait time", "waiting time", " the wait", "delay", "price", "cost", "fee", "forecast", "data center",
         "large load", "signed", "agreement", " ia ", "sgia", "lgia", "facilities study", "feasibility",
         # what left a queue, and a chance, are the queue outcomes card's words (q_queue_outcomes)
         " left", "exited", "no longer", "withdr", "reached operation", "operational", "operating", "built", "completed", "in service", "came online",
         "dropped out", "cancel", "chance", "probab", "likel", " odds", " will ")
PLACES = set(queue.PLACES)
COVERS = {"wait"}
TAKES_QUESTION = True
TABLES = list(queue.TABLES)
CSV_NAME = "erw_2026_research_queue_fuel_shares.csv"
FUEL_WORDS = {"battery": "battery storage", "solar": "solar", "wind": "wind", "gas": "gas", "nuclear": "nuclear"}
# the words by which this answer asks the queue card for one grid and one fuel; each is read back before it is used
GRID_ASK = {"ERCOT": "ercot", "CAISO": "caiso", "SPP": "spp", "West": "west", "Southeast": "southeast"}
FUEL_ASK = {"battery": "battery", "solar": "solar", "wind": "wind", "gas": "natural gas", "nuclear": "nuclear"}


def read_question(question):
    """(the grids in the order named, the fuels in the order named or all five, "mw" or "projects")."""
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    at = {g: min(q.find(w) for w in words if w in q) for g, (words, _) in queue.GRIDS.items() if any(w in q for w in words)}
    grids = sorted(at, key=at.get)
    if not 1 <= len(grids) <= 3:
        raise NoData("the question names no grid this answer reads (ERCOT, CAISO, the Southwest Power Pool, the West or the Southeast), or more than three")
    other = [w for w in ("hydro", "geothermal", "coal", "biomass", "hydrogen", " oil ", "offshore", "pumped") if w in q]
    if other:
        raise NoData(f"the question names {other[0].strip()}; this answer reads battery, solar, wind, gas and nuclear projects")
    group = re.search(r" (renewables?|clean|fossil|thermal|carbon free|zero carbon|dispatchable) ", q)
    if group:      # a group of fuels is not one of the report's technologies, and the answer does not draw the group's line
        raise NoData(f"the question names {group.group(1)}, a group of fuels; this answer reads the fuels by name (battery storage, solar, wind, gas, "
                     "nuclear) and does not add them into a group")
    # chain 910 (session 23017, the third twenty's k01 and k04): a pairing of two technologies, and a comparison with an earlier day
    pair = re.search(r" (paired with|paired|pairs|hybrids?|co located|colocated|combined with|together with|plus|with (?:battery |energy )?storage|"
                     r"with batter\w*|with solar|with wind) ", q)
    if pair:
        raise NoData(f"the question asks about projects \"{pair.group(1)}\"; this answer counts a project under each fuel it names and gives no "
                     "share for a pairing of two (its second paragraph says how many of a fuel's projects name another technology)")
    then = re.search(r" (a year ago|year ago|a year earlier|year earlier|the year before|last year|years ago|a month ago|changed|change|grown|growth|grew|risen|rose|fallen|fell|trend|over time|since|than it was|than before) ", q)
    if then:
        raise NoData(f"the question says \"{then.group(1)}\"; a queue is read as its report stands on one day, and this answer does not compare "
                     "it with an earlier day")
    fat = {f: min(q.find(w) for w in words if w in q) for f, words in queue.ASKED_FUEL.items() if any(w in q for w in words)}
    fuels = sorted(fat, key=fat.get) or list(FUEL_WORDS)
    gone = re.search(r" (withdr\w*|completed|operating|operational|in service|left|built) ", q)
    if gone:
        raise NoData(f"the question says \"{gone.group(1)}\"; this answer reads the projects active in a queue, and what left a queue is another answer's "
                     "question (the share that reached operation and the share that withdrew)")
    if re.search(r"\b(19|20)\d\d\b", q):
        raise NoData("the queue is read as its report stands, not as of a year named")
    mw = bool(re.search(r" (mw|megawatts?|gw|gigawatts?|capacity) ", q))
    count = bool(re.search(r" (projects?|requests?) ", q))
    return grids, fuels, ("projects" if count and not mw else "mw")


def _ask(in_dir, grid, fuel):
    """The queue card's rows and meta for one grid's active projects, all fuels or one; ([], None) when it lists none of the fuel."""
    text = f"{FUEL_ASK[fuel] + ' ' if fuel else ''}projects active in the {GRID_ASK[grid]} interconnection queue"
    if queue.read_question(text) != (grid, fuel, "active"):
        raise RuntimeError(f"the queue card read \"{text}\" as {queue.read_question(text)}")
    try:
        return queue.compute(in_dir, question=text)
    except NoData as exc:
        if fuel and str(exc).startswith("no active"):      # the queue lists no active project of this fuel: a share of zero, said
            return [], None
        raise


def compute(in_dir=None, question=None):
    grids, fuels, lead = read_question(question)
    rows, per, tables = [], {}, []
    for g in grids:
        every, meta = _ask(in_dir, g, None)
        per[g] = {"words": meta["words"], "report": meta["report"], "lbnl": meta["lbnl"], "day": str(every[0]["report"]), "none": [], "steam_left": None}
        for x in meta["tables"]:
            if x["table"] not in [t["table"] for t in tables]:
                tables.append(x)
        sets = [("all", every)]
        for f in fuels:
            part, m = _ask(in_dir, g, f)
            if not part:
                per[g]["none"].append(f)
                continue
            if m["lbnl"] != meta["lbnl"]:
                raise NoData(f"the queue card read {g}'s {f} projects from another report than its projects of every fuel")
            if f == "gas" and m.get("steam_left"):
                per[g]["steam_left"] = m["steam_left"]
            sets.append((f, part))
        for label, part in sets:
            for r in part:
                rows.append({"grid": g, "counted_as": label, "queue_id": r["queue_id"], "name": r["name"], "technology": r["technology"],
                             "mw": r["mw"], "hybrid": r["hybrid"], "unsplit": r.get("unsplit") or 0, "queue_date": r["queue_date"],
                             "report": r["report"], "table": r["table"], "read": r["read"]})
    names = [FUEL_WORDS[f] for f in fuels]
    return rows, {"tables": tables, "grids": grids, "fuels": fuels, "lead": lead, "per": per,
                  "asks": (f"What share of the {'projects' if lead == 'projects' else 'MW'} active in the interconnection "
                           + ("queue of " if len(grids) == 1 else "queues of ") + _list([per[g]["words"] for g in grids])
                           + " is in projects that name " + _list(names).replace(" and ", " or ")
                           + " (each queue as its report stands; a project that names two technologies is counted under each)?")}


def numbers(rows):
    n, grids = {}, []
    for r in rows:
        if r["grid"] not in grids:
            grids.append(r["grid"])
    for g in grids:
        k = g.lower()
        every = [r for r in rows if r["grid"] == g and r["counted_as"] == "all"]
        all_mw = round(sum(float(r["mw"]) for r in every), 6)
        if not every or all_mw <= 0:
            raise NoData(f"{g}'s queue as held lists no active MW above zero, so no share is given")
        n[f"{k}_all_projects"], n[f"{k}_all_mw"] = len(every), all_mw
        n[f"{k}_all_hybrids"] = sum(int(r["hybrid"]) for r in every)
        fuels = []
        for r in rows:
            if r["grid"] == g and r["counted_as"] != "all" and r["counted_as"] not in fuels:
                fuels.append(r["counted_as"])
        for f in fuels:
            part = [r for r in rows if r["grid"] == g and r["counted_as"] == f]
            mw = round(sum(float(r["mw"]) for r in part), 6)
            n[f"{k}_{f}_projects"], n[f"{k}_{f}_mw"] = len(part), mw
            n[f"{k}_{f}_mw_share_pct"] = round(mw / all_mw * 100, 6)
            n[f"{k}_{f}_projects_share_pct"] = round(len(part) / len(every) * 100, 6)
            n[f"{k}_{f}_hybrids"] = sum(int(r["hybrid"]) for r in part)
            n[f"{k}_{f}_unsplit"] = sum(int(r["unsplit"]) for r in part)
            # the projects that name this fuel alone: the share that no other fuel's share overlaps
            single = round(sum(float(r["mw"]) for r in part if not int(r["hybrid"])), 6)
            n[f"{k}_{f}_single_mw"], n[f"{k}_{f}_single_mw_share_pct"] = single, round(single / all_mw * 100, 6)
    return n


def _list(parts):
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]


def card(rows, meta, n):
    grids, fuels, lead, per = meta["grids"], meta["fuels"], meta["lead"], meta["per"]
    clauses, paras, x, vals, calls = [], [], [], [], []
    for g in grids:
        k, p = g.lower(), per[g]
        held = [f for f in fuels if f"{k}_{f}_mw" in n]
        where = (f"{queue.poss(p['words'])} interconnection queue (" + ("Berkeley Lab's file, the queue at the end of 2025" if p["lbnl"]
                                                                           else f"its report read on {p['day']}") + ")")
        if not held:
            raise NoData(f"{queue.poss(p['words'])} queue as held lists no active project of the fuels asked")
        # the first fuel carries the verb ("battery storage hold 35.4% (152.3 GW), solar 32.8% (141.0 GW) and gas 20.5% (88.1 GW)")
        if lead == "projects":
            shares = [f"{FUEL_WORDS[f]}{' are' if i == 0 else ''} {fmt(n[f'{k}_{f}_projects_share_pct'], 1)}% ({fmt(n[f'{k}_{f}_projects'], 0)})"
                      for i, f in enumerate(held)]
            head = f"of the {fmt(n[f'{k}_all_projects'], 0)} projects active in {where}, those that name "
        else:
            shares = [f"{FUEL_WORDS[f]}{' hold' if i == 0 else ''} {fmt(n[f'{k}_{f}_mw_share_pct'], 1)}% ({fmt(n[f'{k}_{f}_mw'] / 1000, 1)} GW)"
                      for i, f in enumerate(held)]
            head = f"of the {fmt(n[f'{k}_all_mw'] / 1000, 1)} GW active in {where}, projects that name "
        none = (f"; it lists no active {_list([FUEL_WORDS[f] for f in p['none']])} project" if p["none"] else "")
        clauses.append(head + _list(shares) + none)
        both = [f"{FUEL_WORDS[f]} {fmt(n[f'{k}_{f}_projects'], 0)} projects, {fmt(n[f'{k}_{f}_mw'], 0)} MW ({fmt(n[f'{k}_{f}_mw_share_pct'], 1)}% of the MW, "
                f"{fmt(n[f'{k}_{f}_projects_share_pct'], 1)}% of the projects"
                + (f"; {fmt(n[f'{k}_{f}_hybrids'], 0)} of them hybrids"
                   + (f", {fmt(n[f'{k}_{f}_unsplit'], 0)} of which the file gives one MW figure under one type and which are counted with the whole "
                      "project's MW" if n[f"{k}_{f}_unsplit"] else "")
                   + f", and the projects that name {FUEL_WORDS[f]} alone hold {fmt(n[f'{k}_{f}_single_mw'], 0)} MW, "
                   f"{fmt(n[f'{k}_{f}_single_mw_share_pct'], 1)}% of the queue's MW" if n[f"{k}_{f}_hybrids"] else "")
                + ")" for f in held]
        hy = n[f"{k}_all_hybrids"]
        how = ("none of them names more than one technology, so the fuels' shares do not overlap" if not hy
               else f"{fmt(hy, 0)} of them name more than one technology; where Berkeley Lab gives each technology of a hybrid its own MW, that part is "
                    "what is counted under a fuel, and where it gives one figure the whole project's MW is counted under each fuel it names" if p["lbnl"]
               else f"{fmt(hy, 0)} of them name more than one technology, and such a project is counted under each fuel it names with the whole project's MW, "
                    "as the report gives it, so two fuels' shares overlap by those projects")
        paras.append(f"{p['words'][0].upper() + p['words'][1:]}: {p['report']}" + (f" ({p['day']})" if not p["lbnl"] else "") + f", {fmt(n[f'{k}_all_projects'], 0)} "
                     f"active projects of every technology, {fmt(n[f'{k}_all_mw'], 0)} MW; {how}. "
                     + "; ".join(both) + "."
                     + (f" {g}'s table gives each project's technology, not its fuel: {fmt(p['steam_left'][0], 0)} steam-turbine projects "
                        f"({fmt(p['steam_left'][1], 1)} MW) are not counted as gas, since geothermal, solar thermal and gas plants all use one."
                        if p["steam_left"] else ""))
        for f in held:
            x.append(f"{g}: {FUEL_WORDS[f]}")
            vals.append(round(n[f"{k}_{f}_projects_share_pct" if lead == "projects" else f"{k}_{f}_mw_share_pct"], 1))
        f0 = held[0]
        calls.append(callout(f"{p['words'][0].upper() + p['words'][1:]}, {FUEL_WORDS[f0]}", "share of the MW", f"{fmt(n[f'{k}_{f0}_mw_share_pct'], 1)}%",
                             "share of the projects", f"{fmt(n[f'{k}_{f0}_projects_share_pct'], 1)}%"))
    # an operator's own report gives a hybrid one MW figure: where a queue holds hybrids, the first sentence says how many
    bits = [f"in {queue.poss(per[g]['words'])}, {fmt(n[f'{g.lower()}_all_hybrids'], 0)} of {fmt(n[f'{g.lower()}_all_projects'], 0)} projects name two "
            "technologies and each is counted with its whole MW under every fuel it names" for g in grids
            if n[f"{g.lower()}_all_hybrids"] and not per[g]["lbnl"] and (lead == "mw" or len(fuels) > 1)]
    for g in grids:      # Berkeley Lab's regions: only the hybrids whose MW the file does not split are counted whole
        whole = [(f, n[f"{g.lower()}_{f}_unsplit"]) for f in fuels if n.get(f"{g.lower()}_{f}_unsplit")]
        if per[g]["lbnl"] and whole and (lead == "mw" or len(fuels) > 1):
            bits.append(f"in {queue.poss(per[g]['words'])}, the hybrids whose MW Berkeley Lab's file does not split are counted with their whole MW under "
                        "every fuel they name: " + _list([f"{fmt(c, 0)} of the {FUEL_WORDS[f]} projects" for f, c in whole]))
    sub = "; ".join(clauses)
    sub = sub[0].upper() + sub[1:] + (" (" + "; ".join(bits) + ")" if bits else "")
    kinds, days = {per[g]["lbnl"] for g in grids}, {per[g]["day"] for g in grids}
    beside = ("reports of different kinds (an operator's own report; Berkeley Lab's file of the end of 2025)" if len(kinds) > 1
              else "Berkeley Lab's one file" if kinds == {True} else "each operator's own report, of different days" if len(days) > 1
              else "each operator's own report")
    why = (" ".join(paras) + " The denominator is every active project of the queue, whatever its technology. A request in the queue is not a plant: many "
           "withdraw before they are built, and a share of the queue is not a share of what will be built."
           + (f" The queues are read from {beside}: they are set beside each other, not added." if len(grids) > 1 else "")
           + " Left out: the projects that have left a queue, and every technology other than the fuels named.")
    chart = {"kind": "bars_free", "x": x, "x_label": "Grid and fuel (active projects that name the fuel)",
             "series": [{"name": "Share of the projects" if lead == "projects" else "Share of the MW", "type": "bar", "unit": "%", "values": vals}],
             "y_left_label": "% of the queue's active " + ("projects" if lead == "projects" else "MW"), "decimals": 1}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart, "callouts": calls}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, queue_fuel_shares). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
for g in d["grid"].drop_duplicates():
    k = g.lower()
    every = d[(d["grid"] == g) & (d["counted_as"] == "all")]
    print("%%s_all_projects=%%d" %% (k, len(every)))
    print("%%s_all_mw=%%.3f" %% (k, every["mw"].sum()))
    print("%%s_all_hybrids=%%d" %% (k, every["hybrid"].sum()))
    for f in d.loc[(d["grid"] == g) & (d["counted_as"] != "all"), "counted_as"].drop_duplicates():
        part = d[(d["grid"] == g) & (d["counted_as"] == f)]
        print("%%s_%%s_projects=%%d" %% (k, f, len(part)))
        print("%%s_%%s_mw=%%.3f" %% (k, f, part["mw"].sum()))
        print("%%s_%%s_mw_share_pct=%%.6f" %% (k, f, part["mw"].sum() / every["mw"].sum() * 100))
        print("%%s_%%s_projects_share_pct=%%.6f" %% (k, f, len(part) / len(every) * 100))
        print("%%s_%%s_hybrids=%%d" %% (k, f, part["hybrid"].sum()))
        print("%%s_%%s_unsplit=%%d" %% (k, f, part["unsplit"].sum()))
        single = part.loc[part["hybrid"] == 0, "mw"].sum()
        print("%%s_%%s_single_mw=%%.3f" %% (k, f, single))
        print("%%s_%%s_single_mw_share_pct=%%.6f" %% (k, f, single / every["mw"].sum() * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, queue_fuel_shares: reproduces the card's shares from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring mw hybrid, replace force",
        "gen projects = 1",
        "collapse (sum) mw projects hybrid, by(grid counted_as)",
        'gen all_mw_row = mw if counted_as == "all"',
        'gen all_projects_row = projects if counted_as == "all"',
        "bysort grid: egen all_mw = max(all_mw_row)",
        "bysort grid: egen all_projects = max(all_projects_row)",
        "gen mw_share_pct = mw / all_mw * 100",
        "gen projects_share_pct = projects / all_projects * 100",
        "format mw %14.3f",
        "format mw_share_pct projects_share_pct %12.6f",
        "list grid counted_as projects mw mw_share_pct projects_share_pct hybrid, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)
