"""Research answer: of the projects that have left a grid's interconnection queue, the share that reached operation and the share that withdrew, by count and by MW.

Chain 910 (session 23012, the thirty's l06, which no written answer took). Berkeley Lab's Queued Up data file as the
warehouse holds it (lbnl_interconnection_queue, the 2026 edition: the queues as they stood at the end of 2025), one row a
request. Only the rows of the region asked are read: ERCOT, CAISO, the Southwest Power Pool, or Berkeley Lab's non-ISO West
or Southeast; the file's rows for ISO-NE, MISO, NYISO and PJM are never read. A request has left the queue when its status
is operating (Berkeley Lab's "operational") or withdrawn; a request still active or suspended, or of unknown status, is in
neither share and is counted beside them. The shares are of the requests that left: by count, and by MW (capacity_mw as
the file gives it). A fuel if named (Berkeley Lab's own types: Solar, Wind with Offshore Wind, Gas, Battery, Nuclear): a
hybrid is counted under each technology it names, with that technology's own MW where the file splits it and the whole
project's where it does not, said on the card. A year if the question says the projects entered the queue in it (q_year);
a request with no queue date is then in no year. A share of the projects that left is not the chance that a project
entering the queue today is built.
"""

import os
import re

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "queue_outcomes"
TITLE = "WHAT BECAME OF THE PROJECTS THAT LEFT A GRID'S INTERCONNECTION QUEUE"
ASKS = ("Of the projects that have left the interconnection queue of ERCOT, CAISO, the Southwest Power Pool, or the non-ISO West or Southeast, "
        "what share reached operation and what share withdrew, by count and by MW (a fuel and a year of entry if named)?")
EXAMPLE = "Of the projects that have left ERCOT's interconnection queue, what share reached operation and what share withdrew?"
MATCH = [("queue",), ("interconnect", "project", "request"),
         ("share", "percent", "fraction", "proportion", " rate", "what part", "how many of",
          # chain 910 (session 23058, the seventh thirty's ia04): "how much was built and how much was withdrawn" asks for both outcomes with no
          # share word, and the queue card gave the withdrawn alone; the words of both outcomes asked together
          "and how much was withdrawn", "and how much withdrew",
          "and how many were withdrawn", "and how many withdrew", "and how much was built", "and how many were built", " built against ",
          " completed against ", " built versus ", " completed versus ", " built or withdrawn", " completed or withdrawn", " built or withdrew",
          " withdrawn and how much was built", " withdrawn and how many were built", "and how many built", "and how much built",
          "and how many completed", "and how much completed", "and how many withdrawn"),
         ("left", "exited", "still active", "still waiting", "still in the queue", "remain", "no longer active", "no longer in", "withdr", "reached operation", "operational", "operating", "built", "completed",
          "in service", "came online", "dropped out", "cancel")]
AVOID = ("how long", "median", "months", "duration", "wait time", "waiting time", " the wait", "delay", "price", "cost", "fee", "forecast",
         "data center", "large load", "signed", "agreement", " ia ", "sgia", "lgia", "facilities study", "feasibility",
         "chance", "probab", "likel", " odds", " will ")      # a share of what left is not a chance, and the card says so
PLACES = {"ercot", "texas", "caiso", "california", "spp", "southwest power pool", "west", "southeast"}
COVERS = {"wait"}      # "still waiting in the queue" is standing in it, as the queue card reads it; how long a wait is goes elsewhere (AVOID)
TAKES_QUESTION = True
ANY_YEAR = True      # a year of entry to the queue
TABLES = ["lbnl_interconnection_queue"]
READS = {"lbnl_interconnection_queue": ["Berkeley Lab"]}      # Berkeley Lab's file; of its regions only the five below are read
GRIDS = {"ERCOT": (" ercot ", " texas "), "CAISO": (" caiso ", " california "), "SPP": (" spp ", " southwest power pool "),
         "West": (" west ", " western "), "Southeast": (" southeast ", " southeastern ")}
WORDS = {"ERCOT": "ERCOT", "CAISO": "CAISO", "SPP": "the Southwest Power Pool", "West": "the West outside the ISOs", "Southeast": "the Southeast"}
FUEL_TYPES = {"battery": ("Battery",), "solar": ("Solar",), "wind": ("Wind", "Offshore Wind"), "gas": ("Gas",), "nuclear": ("Nuclear",)}
ASKED_FUEL = {"battery": (" batter", " storage"), "solar": (" solar",), "wind": (" wind",), "gas": (" gas ", " natural gas"), "nuclear": (" nuclear",)}
STATUSES = ("operating", "withdrawn", "active", "suspended", "unknown")
ENTRY = r"(?:entered|entering|enter|joined|joining|filed|submitted|applied|queued|requested|requesting)"
EXIT = r"\b(?:left|leaving|leave|exit\w*|withdr\w*|operat\w*|built|online|completed|by|until|before|after)\b"
CSV_NAME = "erw_2026_research_queue_outcomes.csv"
FILE_END = "2025"      # the file stands at the end of this year (Berkeley Lab's Queued Up, 2026 edition), as every sentence of the card says
AS_OF = re.compile(r"\b(?:by|at|as of|as at|through|to|until|up to) (?:the )?(?:end|close) of ((?:19|20)\d\d)\b|\b(?:as of|as at) ((?:19|20)\d\d)\b")


def read_question(question):
    """(grid, fuel or None, year of entry or None)."""
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    grids = [g for g, words in GRIDS.items() if any(w in q for w in words)]
    if len(grids) != 1:
        raise NoData("the question names no grid this answer reads (ERCOT, CAISO, the Southwest Power Pool, the West or the Southeast), or more than one")
    other = [w for w in ("hydro", "geothermal", "coal", "biomass", "hydrogen", " oil ", "offshore", "pumped", "diesel") if w in q]
    if other:
        raise NoData(f"the question names {other[0].strip()}; this answer reads battery, solar, wind, gas and nuclear projects, or all")
    fuels = [f for f, words in ASKED_FUEL.items() if any(w in q for w in words)]
    if len(fuels) > 1:
        raise NoData("the question names more than one fuel; this answer reads one, or all")
    # chain 910 (session 23015): "what share of the MW withdrawn from CAISO's queue was solar" asks what part of what left is one
    # fuel; it was given, of the solar projects that left, the share that withdrew. The fuel as what the share is is refused
    is_fuel = re.search(r" (?:is|was|are|were|came from|comes from|made up of) (?:in )?(?:the )?(batter\w*|storage|solar|wind|natural gas|gas|nuclear) ", q)
    if is_fuel:
        raise NoData(f"the question asks what share of what left a queue is {is_fuel.group(1)}; this answer gives, of one fuel's projects that left "
                     "(or of all), the share that reached operation and the share that withdrew, not one fuel's part of what left")
    # chain 910 (session 23032, the fourth thirty's fb08): "entered in 2021 ... had reached operation by the end of 2025" names the day
    # the file stands at, not a second year of entry; it was refused as two years. The file's own end is read as that and no more; a
    # question that asks how the projects stood at the end of another year is refused by that name
    as_of = [m.group(1) or m.group(2) for m in AS_OF.finditer(q)]
    other_day = [y for y in as_of if y != FILE_END]
    if other_day:
        raise NoData(f"the question asks how the projects stood at the end of {other_day[0]}; this answer reads Berkeley Lab's file as it stands, the queues "
                     f"at the end of {FILE_END}, and holds no earlier edition")
    q_years = AS_OF.sub(" ", q) if as_of else q
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q_years)))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads the projects of every year of entry, or of one")
    year = None
    if years:
        y = years[0]
        said = [m for m in re.finditer(rf"\b{ENTRY}\b([a-z0-9 ]{{0,60}}?)\b{y}\b", q) if not re.search(EXIT, m.group(1))]
        said += list(re.finditer(rf"\b{y} (?:cohort|class|vintage|entrants|entries)\b", q))
        if not said:
            raise NoData(f"the question names {y} without saying the projects entered the queue in it; this answer reads the file as it stands (the queues "
                         f"at the end of 2025), for every year of entry or for one (\"that entered the queue in {y}\"), not the year a project left "
                         "and not the queue as of a year")
        year = int(y)
    return grids[0], (fuels[0] if fuels else None), year


QUEUE = {"ERCOT": "ERCOT's interconnection queue", "CAISO": "CAISO's interconnection queue", "SPP": "the Southwest Power Pool's interconnection queue",
         "West": "the interconnection queues of the West outside the ISOs", "Southeast": "the interconnection queues of the Southeast"}


def left_words(grid, year):
    """ " that had left ERCOT's interconnection queue", or, with a year of entry, " that entered it in 2018 and had left"."""
    return f" that entered {QUEUE[grid]} in {year} and had left" if year is not None else f" that had left {QUEUE[grid]}"


# chain 910 (the second twenty, m14): a question that asks the share "of the MW" is led by the MW shares, not by the count's
BY_MW = re.compile(r"\b(mw|gw|megawatts?|gigawatts?|capacity)\b")


def compute(in_dir=None, question=None):
    grid, fuel, year = read_question(question)
    d = read_table(TABLES[0], in_dir, keep=lambda c: c["region"] == grid)      # this region's rows only; a held grid's rows are never read
    if d.empty:
        raise NoData(f"no rows of Berkeley Lab's region {grid}")
    rows, no_year = [], 0
    for _, r in d.iterrows():
        parts = [(str(r.get(f"type_{k}") or "").strip(), str(r.get(f"mw_{k}") or "").strip()) for k in (1, 2, 3)]
        types = [t for t, _ in parts if t and t.lower() != "nan"]
        split = [(t, float(m)) for t, m in parts if t and t.lower() != "nan" and m not in ("", "nan")]
        if fuel and not any(t in FUEL_TYPES[fuel] for t in types):
            continue
        status = r["status"].strip() or "unknown"
        if status not in STATUSES:
            raise NoData(f"Berkeley Lab's file carries a status this answer does not know ({status})")
        qy = str(r.get("q_year") or "").strip()
        qy = int(float(qy)) if qy and qy.lower() != "nan" else None
        if year is not None and qy != year:
            no_year += int(qy is None and status in ("operating", "withdrawn"))
            continue
        hybrid = int(len(types) > 1)
        unsplit = int(hybrid and len(split) < len(types))      # the file gives the hybrid's MW under one type
        mw = float(r["capacity_mw"] or 0) if (unsplit or not fuel) else sum(m for t, m in split if t in FUEL_TYPES[fuel])
        rows.append({"grid": grid, "queue_id": r["q_id"], "name": r["name"], "status": status, "technology": r["type_clean"], "mw": round(mw, 3),
                     "hybrid": hybrid, "unsplit": unsplit, "queue_date": r["q_date"], "queue_year": qy if qy is not None else "",
                     "ended_date": r["status_date"] if status in ("operating", "withdrawn") else "", "report": r["vintage"],
                     "table": TABLES[0], "read": r["retrieved_at"]})
    what = f"{fuel} " if fuel else ""
    entered = f" that entered the queue in {year}" if year is not None else ""
    left = [x for x in rows if x["status"] in ("operating", "withdrawn")]
    if not left:
        still = sum(x["status"] in ("active", "suspended") for x in rows)
        raise NoData(f"Berkeley Lab's file lists no {what}project of {WORDS[grid]}{entered} as operating or withdrawn"
                     + (f"; {still} are still active or suspended" if still else "") + " (the queues at the end of 2025)")
    order = {s: i for i, s in enumerate(STATUSES)}
    rows.sort(key=lambda x: (order[x["status"]], str(x["queue_date"]), str(x["queue_id"])))
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "grid": grid, "words": WORDS[grid], "fuel": fuel, "year": year, "no_year": no_year,
                  "by_mw": bool(BY_MW.search((question or "").lower())),
                  # chain 910 (session 23019, the second thirty's d05): asked of the projects that ENTERED in a year, not of those that left
                  "of_entered": year is not None and not re.search(r"\b(left|exited|no longer)\b", (question or "").lower()),
                  "asks": (f"Of the {what}projects{left_words(grid, year)} by the end of 2025 (Berkeley Lab's "
                           "Queued Up file, 2026 edition), what share reached operation and what share withdrew, by count and by MW?")}


def share(a, b):
    return round(a / b * 100, 6) if b > 0 else None


def numbers(rows):
    op = [r for r in rows if r["status"] == "operating"]
    wd = [r for r in rows if r["status"] == "withdrawn"]
    still = [r for r in rows if r["status"] in ("active", "suspended", "unknown")]
    left = op + wd
    op_mw, wd_mw = round(sum(float(r["mw"]) for r in op), 6), round(sum(float(r["mw"]) for r in wd), 6)
    left_mw = round(op_mw + wd_mw, 6)
    return {"left": len(left), "operating": len(op), "withdrawn": len(wd),
            "operating_share_pct": share(len(op), len(left)), "withdrawn_share_pct": share(len(wd), len(left)),
            "left_mw": left_mw, "operating_mw": op_mw, "withdrawn_mw": wd_mw,
            "operating_mw_share_pct": share(op_mw, left_mw), "withdrawn_mw_share_pct": share(wd_mw, left_mw),
            "active": sum(r["status"] == "active" for r in rows), "suspended": sum(r["status"] == "suspended" for r in rows),
            "unknown": sum(r["status"] == "unknown" for r in rows), "still_mw": round(sum(float(r["mw"]) for r in still), 6),
            # session 23019: the same counts over every request of the rows, those still waiting among them
            "entered": len(rows), "operating_of_entered_pct": share(len(op), len(rows)), "withdrawn_of_entered_pct": share(len(wd), len(rows)),
            "still_of_entered_pct": share(len(still), len(rows)),
            # session 23021 (the fifth twenty's e13): the same three by MW
            "entered_mw": round(sum(float(r["mw"]) for r in rows), 6),
            "operating_mw_of_entered_pct": share(op_mw, sum(float(r["mw"]) for r in rows)),
            "withdrawn_mw_of_entered_pct": share(wd_mw, sum(float(r["mw"]) for r in rows)),
            "still_mw_of_entered_pct": share(sum(float(r["mw"]) for r in still), sum(float(r["mw"]) for r in rows)),
            "hybrids": sum(int(r["hybrid"]) for r in left), "unsplit": sum(int(r["unsplit"]) for r in left),
            "negative": sum(float(r["mw"]) < 0 for r in left)}


def card(rows, meta, n):
    fuel, year, grid = meta["fuel"], meta["year"], meta["grid"]
    what = f"{fuel} projects" if fuel else "projects"
    sub = (f"Of the {fmt(n['left'], 0)} {what}{left_words(grid, year)} by the end of 2025, {fmt(n['operating_share_pct'], 1)}% had reached operation and "
           f"{fmt(n['withdrawn_share_pct'], 1)}% had withdrawn (Berkeley Lab's Queued Up file)")
    if meta.get("of_entered") and not meta.get("by_mw"):      # session 23019 (d05): the shares of all that entered in the year
        waiting = "still active or suspended" + (" or of unknown status" if n["unknown"] else "")
        sub = (f"Of the {fmt(n['entered'], 0)} {what} that entered {QUEUE[grid]} in {year}, {fmt(n['operating_of_entered_pct'], 1)}% had reached "
               f"operation by the end of 2025, {fmt(n['withdrawn_of_entered_pct'], 1)}% had withdrawn and {fmt(n['still_of_entered_pct'], 1)}% were "
               f"{waiting} (Berkeley Lab's Queued Up file)")
    if meta.get("by_mw") and n["operating_mw_share_pct"] is not None:
        sub = (f"Of the {fmt(n['left_mw'], 0)} MW of {what}{left_words(grid, year)} by the end of 2025, {fmt(n['operating_mw_share_pct'], 1)}% "
               f"had reached operation and {fmt(n['withdrawn_mw_share_pct'], 1)}% had withdrawn, by MW; by count, "
               f"{fmt(n['operating_share_pct'], 1)}% and {fmt(n['withdrawn_share_pct'], 1)}% of {fmt(n['left'], 0)} projects (Berkeley Lab's Queued Up file)")
    if meta.get("of_entered") and meta.get("by_mw") and n["operating_mw_of_entered_pct"] is not None:      # session 23021 (e13)
        waiting = "still active or suspended" + (" or of unknown status" if n["unknown"] else "")
        sub = (f"Of the {fmt(n['entered_mw'], 0)} MW of {what} that entered {QUEUE[grid]} in {year}, {fmt(n['operating_mw_of_entered_pct'], 1)}% had "
               f"reached operation by the end of 2025, {fmt(n['withdrawn_mw_of_entered_pct'], 1)}% had withdrawn and "
               f"{fmt(n['still_mw_of_entered_pct'], 1)}% were {waiting}, by MW; by count, {fmt(n['operating_of_entered_pct'], 1)}%, "
               f"{fmt(n['withdrawn_of_entered_pct'], 1)}% and {fmt(n['still_of_entered_pct'], 1)}% of {fmt(n['entered'], 0)} projects "
               "(Berkeley Lab's Queued Up file)")
    by_mw = (f"by MW, {fmt(n['operating_mw'], 0)} MW operating ({fmt(n['operating_mw_share_pct'], 1)}%) and {fmt(n['withdrawn_mw'], 0)} MW withdrawn "
             f"({fmt(n['withdrawn_mw_share_pct'], 1)}%)" if n["operating_mw_share_pct"] is not None else "by MW no share is given (the MW that left is not above zero)")
    types = {"battery": "Berkeley Lab's type Battery (its Other Storage is not counted)", "solar": "Berkeley Lab's type Solar",
             "wind": "Berkeley Lab's types Wind and Offshore Wind", "gas": "Berkeley Lab's type Gas", "nuclear": "Berkeley Lab's type Nuclear"}
    hy = ""
    if fuel and n["hybrids"]:
        hy = (f" {fmt(n['hybrids'], 0)} of the projects that left are hybrids, counted here because they name {fuel}: their MW is the {fuel} part only"
              + (f", except {fmt(n['unsplit'], 0)} whose MW the file gives under one type and which are counted with the whole project's MW." if n["unsplit"] else "."))
    still = [f"{fmt(n['active'], 0)} still active", f"{fmt(n['suspended'], 0)} suspended"] + ([f"{fmt(n['unknown'], 0)} of unknown status"] if n["unknown"] else [])
    why = (f"Berkeley Lab's Queued Up data file, 2026 edition (lbnl_interconnection_queue: the queues as they stood at the end of 2025, not today's), its "
           f"region {grid}" + (f", {types[fuel]}" if fuel else "") + (f", the requests whose queue year (q_year) is {year}" if year is not None else "")
           + f": the requests whose status is operating (Berkeley Lab's \"operational\") or withdrawn have left the queue. By count, {fmt(n['operating'], 0)} "
           f"operating and {fmt(n['withdrawn'], 0)} withdrawn; {by_mw}, capacity_mw summed as the file gives it. The "
           f"{', '.join(still[:-1]) + ' and ' + still[-1]} ({fmt(n['still_mw'], 0)} MW together) are in neither share: they have not left." + hy
           + (f" {fmt(n['negative'], 0)} of the requests that left {'carries' if n['negative'] == 1 else 'carry'} a negative capacity in the file, summed "
              "as given." if n["negative"] else "")
           + (f" {fmt(meta['no_year'], 0)} requests of the region that left give no queue date and are in no year." if year is not None and meta.get("no_year") else "")
           + " A share of the projects that left is not the chance that a project entering the queue today is built: the requests still waiting may end "
           "otherwise, and earlier requests met other rules, costs and study queues. Left out: how long each took, what each cost, and why a "
           "request withdrew.")
    x = ["Reached operation", "Withdrew", "Still active", "Suspended"] + (["Unknown status"] if n["unknown"] else [])
    vals = [n["operating"], n["withdrawn"], n["active"], n["suspended"]] + ([n["unknown"]] if n["unknown"] else [])
    chart = {"kind": "bars_free", "x": x, "x_label": f"Status at the end of 2025, {what} of {QUEUE[grid]}" + (f" that entered in {year}" if year is not None else ""),
             "series": [{"name": "Projects", "type": "bar", "unit": "projects", "values": vals}], "y_left_label": "projects", "decimals": 0}
    label = f"{meta['words'][0].upper() + meta['words'][1:]}, {what} that left the queue"
    calls = [callout(label + ", by count", "reached operation", f"{fmt(n['operating'], 0)} ({fmt(n['operating_share_pct'], 1)}%)",
                     "withdrew", f"{fmt(n['withdrawn'], 0)} ({fmt(n['withdrawn_share_pct'], 1)}%)")]
    if n["operating_mw_share_pct"] is not None:
        calls.append(callout(label + ", by MW", "reached operation", f"{fmt(n['operating_mw'] / 1000, 1)} GW ({fmt(n['operating_mw_share_pct'], 1)}%)",
                             "withdrew", f"{fmt(n['withdrawn_mw'] / 1000, 1)} GW ({fmt(n['withdrawn_mw_share_pct'], 1)}%)"))
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart, "callouts": calls}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, queue_outcomes). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, keep_default_na=False, dtype=str)
d["mw"] = d["mw"].astype(float)
op = d[d["status"] == "operating"]      # Berkeley Lab's "operational"
wd = d[d["status"] == "withdrawn"]
left = pd.concat([op, wd])      # a request that has left the queue
still = d[d["status"].isin(["active", "suspended", "unknown"])]      # in neither share
print("left=%%d" %% len(left))
print("operating=%%d" %% len(op))
print("withdrawn=%%d" %% len(wd))
print("operating_share_pct=%%.6f" %% (len(op) / len(left) * 100))
print("withdrawn_share_pct=%%.6f" %% (len(wd) / len(left) * 100))
print("left_mw=%%.3f" %% left["mw"].sum())
print("operating_mw=%%.3f" %% op["mw"].sum())
print("withdrawn_mw=%%.3f" %% wd["mw"].sum())
if left["mw"].sum() > 0:
    print("operating_mw_share_pct=%%.6f" %% (op["mw"].sum() / left["mw"].sum() * 100))
    print("withdrawn_mw_share_pct=%%.6f" %% (wd["mw"].sum() / left["mw"].sum() * 100))
print("entered=%%d" %% len(d))
print("operating_of_entered_pct=%%.6f" %% (len(op) / len(d) * 100))
print("withdrawn_of_entered_pct=%%.6f" %% (len(wd) / len(d) * 100))
print("still_of_entered_pct=%%.6f" %% (len(still) / len(d) * 100))
print("entered_mw=%%.3f" %% d["mw"].sum())
if d["mw"].sum() > 0:
    print("operating_mw_of_entered_pct=%%.6f" %% (op["mw"].sum() / d["mw"].sum() * 100))
    print("withdrawn_mw_of_entered_pct=%%.6f" %% (wd["mw"].sum() / d["mw"].sum() * 100))
    print("still_mw_of_entered_pct=%%.6f" %% (still["mw"].sum() / d["mw"].sum() * 100))
print("active=%%d" %% (d["status"] == "active").sum())
print("suspended=%%d" %% (d["status"] == "suspended").sum())
print("unknown=%%d" %% (d["status"] == "unknown").sum())
print("still_mw=%%.3f" %% still["mw"].sum())
print("hybrids=%%d" %% left["hybrid"].astype(int).sum())
print("unsplit=%%d" %% left["unsplit"].astype(int).sum())
print("negative=%%d" %% (left["mw"] < 0).sum())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, queue_outcomes: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring mw hybrid unsplit queue_year, replace force",
        '* a request has left the queue when it is operating (Berkeley Lab\'s "operational") or withdrawn',
        'generate byte left = inlist(status, "operating", "withdrawn")',
        'count if status == "operating"',
        "scalar n_op = r(N)",
        'count if status == "withdrawn"',
        "scalar n_wd = r(N)",
        'display "left=" n_op + n_wd',
        'display "operating=" n_op',
        'display "withdrawn=" n_wd',
        'display "operating_share_pct=" %12.6f n_op / (n_op + n_wd) * 100',
        'display "withdrawn_share_pct=" %12.6f n_wd / (n_op + n_wd) * 100',
        'summarize mw if status == "operating"',
        "scalar mw_op = r(sum)",
        'summarize mw if status == "withdrawn"',
        "scalar mw_wd = r(sum)",
        'display "left_mw=" %16.3f mw_op + mw_wd',
        'display "operating_mw=" %16.3f mw_op',
        'display "withdrawn_mw=" %16.3f mw_wd',
        'display "operating_mw_share_pct=" %12.6f mw_op / (mw_op + mw_wd) * 100',
        'display "withdrawn_mw_share_pct=" %12.6f mw_wd / (mw_op + mw_wd) * 100',
        'count if status == "active"',
        'display "active=" r(N)',
        'count if status == "suspended"',
        'display "suspended=" r(N)',
        "summarize mw if left == 0",
        'display "still_mw=" %16.3f r(sum)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23117, the twelfth thirty's nb03, a private credit lender's "Of the projects that entered SPP's interconnection queue in
# 2018, how many withdrew and how many reached operation?", taken by the queue card and refused for naming 2018): both outcomes asked as
# counts ("how many withdrew and how many reached operation") are this answer's, and a count asked of the projects that entered in a year is
# given as counts first, each with its share beside
MATCH = MATCH[:2] + [tuple(MATCH[2]) + ("and how many reached", "and how many have reached", "withdrew and how many", "withdrawn and how many",
                                        "how many withdrew and", "how many reached operation and", "how many were built and",
                                        "how many were completed and")] + MATCH[3:]
COUNTS_ASKED = re.compile(r"\bhow many\b(?! mw\b| megawatts?\b| gw\b)", re.I)
_card_117 = card


def card(rows, meta, n):      # noqa: F811
    out = _card_117(rows, meta, n)
    q = meta.get("question_text") or ""
    if not (meta.get("of_entered") and not meta.get("by_mw") and COUNTS_ASKED.search(q)):
        return out
    fuel, year, grid = meta["fuel"], meta["year"], meta["grid"]
    what = f"{fuel} projects" if fuel else "projects"
    still = n["entered"] - n["operating"] - n["withdrawn"]
    waiting = "still active or suspended" + (" or of unknown status" if n["unknown"] else "")
    wd = f"{fmt(n['withdrawn'], 0)} had withdrawn ({fmt(n['withdrawn_of_entered_pct'], 1)}%)"
    op = f"{fmt(n['operating'], 0)} had reached operation ({fmt(n['operating_of_entered_pct'], 1)}%)"
    ql = q.lower()
    w_at = ql.find("withdr")
    o_at = min([i for i in (ql.find(x) for x in ("operat", "built", "complet", "online", "service")) if i >= 0] or [len(ql)])
    first, second = (op, wd) if 0 <= o_at < (w_at if w_at >= 0 else len(ql)) else (wd, op)      # the outcome the question names first
    out["subtitle"] = (f"Of the {fmt(n['entered'], 0)} {what} that entered {QUEUE[grid]} in {year}, by the end of 2025, {first}, {second} and "
                       f"{fmt(still, 0)} {'was' if still == 1 else 'were'} {waiting} ({fmt(n['still_of_entered_pct'], 1)}%) (Berkeley Lab's Queued Up file)")
    return out


_compute_117 = compute


def compute(in_dir=None, question=None):      # noqa: F811
    rows, meta = _compute_117(in_dir, question)
    meta["question_text"] = question or ""
    return rows, meta


# chain 910 (session 23136, the thirteenth thirty's ob03, a private credit lender's "By MW, how much of the gas capacity that entered CAISO's
# interconnection queue in 2016 was eventually built?", given no answer: "how much of" asks a share with no share word). The card already
# reads the MW that entered in a year (session 23021, e13); only the words are added
MATCH = MATCH[:2] + [tuple(MATCH[2]) + ("how much of the", "how much of it", "what portion", "what part of the")] + MATCH[3:]
# a count of one is singular (ob03's cohort is one request, a hybrid): "of 1 project", "1 of the projects that left is a hybrid"
_card_136 = card


def card(rows, meta, n):      # noqa: F811
    out = _card_136(rows, meta, n)
    for k in ("subtitle", "why"):
        out[k] = re.sub(r"\bof 1 projects\b", "of 1 project", out[k])
        if n.get("hybrids") == 1 and meta.get("fuel"):
            out[k] = out[k].replace(f"1 of the projects that left are hybrids, counted here because they name {meta['fuel']}: their MW",
                                    f"1 of the projects that left is a hybrid, counted here because it names {meta['fuel']}: its MW")
    return out


# chain 910 (session 23195, the seventeenth thirty's sb02, an early-stage investor's "What fraction of the wind MW that sought ERCOT
# interconnection during 2020 had been withdrawn as of year-end 2025?", given to the wind and solar share answer, whose table is not on this
# machine): a question that names interconnection without the word "queue" asks of the same queue
MATCH = [tuple(MATCH[0]) + ("interconnection",)] + MATCH[1:]
# "as of year-end 2025" names the day the file stands at, as "by the end of 2025" does (session 23032): it is read as that, and another
# year's end is refused by name as before. When the withdrawn share alone is asked of the MW that entered in a year, it leads
AS_OF = re.compile(r"\b(?:by|at|as of|as at|through|to|until|up to) (?:the )?(?:(?:end|close) of|year ?end(?: of)?|end of the year) ((?:19|20)\d\d)\b|"
                   r"\b(?:as of|as at) ((?:19|20)\d\d)\b")
_card_195 = card


def card(rows, meta, n):      # noqa: F811
    out = _card_195(rows, meta, n)
    ql = (meta.get("question_text") or "").lower()
    if not (meta.get("of_entered") and meta.get("by_mw") and n.get("operating_mw_of_entered_pct") is not None and "withdr" in ql
            and not re.search(r"operat|built|complet|online|in service|reached", ql)):
        return out
    what = f"{meta['fuel']} projects" if meta["fuel"] else "projects"
    waiting = "still active or suspended" + (" or of unknown status" if n["unknown"] else "")
    out["subtitle"] = (f"Of the {fmt(n['entered_mw'], 0)} MW of {what} that entered {QUEUE[meta['grid']]} in {meta['year']}, "
                       f"{fmt(n['withdrawn_mw_of_entered_pct'], 1)}% had withdrawn by the end of 2025; {fmt(n['operating_mw_of_entered_pct'], 1)}% had "
                       f"reached operation and {fmt(n['still_mw_of_entered_pct'], 1)}% were {waiting}, by MW; by count, "
                       f"{fmt(n['withdrawn_of_entered_pct'], 1)}% had withdrawn, {fmt(n['operating_of_entered_pct'], 1)}% reached operation and "
                       f"{fmt(n['still_of_entered_pct'], 1)}% were still waiting, of {fmt(n['entered'], 0)} "
                       f"{'project' if n['entered'] == 1 else 'projects'} (Berkeley Lab's Queued Up file)")
    return out
# "the wind MW that sought ERCOT interconnection during 2020" says the projects entered the queue in 2020: "sought" and "seeking" join the
# words of entry
ENTRY = r"(?:entered|entering|enter|joined|joining|filed|submitted|applied|queued|requested|requesting|sought|seeking)"
