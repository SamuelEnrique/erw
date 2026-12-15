"""Chain 910 (session 23028): the interconnection_time_states card's numbers by another route.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_interconnection_time_states.py <card.json>

The csv, datetime and statistics modules only: no pandas and no code shared with the answer. What was asked (states or
the counties of one state, the places named, the fuel, the years of operation, the order) is read from the card's own
line "This card answers". The table's file is streamed; only the rows of CAISO, ERCOT, SPP, West and Southeast are kept;
each project's months are recomputed from its two dates (days over 30.4375) and set beside the table's own
months_to_operation; the projects are grouped by state (a code that is a US state's) or by county (names matched
without case, punctuation or spaces); a group needs 10 projects (a state) or 5 (a county) to be ranked; the median is
statistics.median and the quartiles statistics.quantiles(method="inclusive"), the linear rule. Every number of the card
is printed beside the one found here.
"""
import csv
import datetime as dt
import json
import re
import statistics
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
PATH = r"C:\Users\lossa\Documents\erw\runs\c910\in\interconnection_durations.csv"
READ = ("CAISO", "ERCOT", "SPP", "West", "Southeast")
US = {"Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR", "California": "CA", "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE",
      "Florida": "FL", "Georgia": "GA", "Hawaii": "HI", "Idaho": "ID", "Illinois": "IL", "Indiana": "IN", "Iowa": "IA", "Kansas": "KS", "Kentucky": "KY",
      "Louisiana": "LA", "Maine": "ME", "Maryland": "MD", "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN", "Mississippi": "MS", "Missouri": "MO",
      "Montana": "MT", "Nebraska": "NE", "Nevada": "NV", "New Hampshire": "NH", "New Jersey": "NJ", "New Mexico": "NM", "New York": "NY",
      "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH", "Oklahoma": "OK", "Oregon": "OR", "Pennsylvania": "PA", "Rhode Island": "RI",
      "South Carolina": "SC", "South Dakota": "SD", "Tennessee": "TN", "Texas": "TX", "Utah": "UT", "Vermont": "VT", "Virginia": "VA", "Washington": "WA",
      "West Virginia": "WV", "Wisconsin": "WI", "Wyoming": "WY", "the District of Columbia": "DC", "Puerto Rico": "PR"}

with open(sys.argv[1], encoding="utf-8") as f:
    card = json.load(f)
n, ans = card["numbers"], card["answers"]
print("card answers:", ans)
when = re.search(r"that reached operation in (\d{4})(?: to (\d{4}))?", ans)
y0, y1 = int(when.group(1)), int(when.group(2) or when.group(1))
m = re.match(r"(?:In which (?:states|counties of [A-Za-z ]+?) did|How long did) (solar |wind |gas |battery )?projects", ans)
fuel = (m.group(1) or "").strip().title() or None
state, county, named, order = None, None, [], "longest"
a = re.match(r"In which counties of ([A-Za-z ]+?) did ", ans)
b = re.match(r"How long did (?:\w+ )?projects in (.+?) County, ([A-Za-z ]+?), that reached", ans)
c = re.search(r"to operation in (.+?), and where do", ans)
if a:
    state = US[a.group(1)]
elif b:
    county, state = b.group(1), US[b.group(2)]
elif c:
    named = [US[x] for x in c.group(1).split(" against ")]
if not b and not c:
    order = re.search(r" take (longest|shortest) from ", ans).group(1)
floor = 5 if state else 10
print(f"read from that line: {'counties of ' + state if state else 'states'} | named {county or named or 'none (a ranking)'} | fuel {fuel} | "
      f"years of operation {y0} to {y1} | order {order} | floor {floor}")


def key_of(name):
    return "".join(ch for ch in name.lower() if ch.isalnum())


kept, spellings, date_diff = [], Counter(), 0
with open(PATH, encoding="utf-8", newline="") as f:
    pos = f.tell()
    line = f.readline()
    while line.startswith("#"):
        pos = f.tell()
        line = f.readline()
    f.seek(pos)
    for r in csv.DictReader(f):
        if r["grid"] not in READ:
            continue
        st, co = r["state"].strip(), r["county"].strip()
        if state and st == state and co:
            spellings[co] += 1      # the state's counties as spelt, over every year, to name a county written two ways
        if not (y0 <= int(r["operation_year"]) <= y1) or (fuel and r["fuel"] != fuel) or (state and st != state):
            continue
        days = (dt.date.fromisoformat(r["operation_date"][:10]) - dt.date.fromisoformat(r["request_date"][:10])).days
        if abs(days / 30.4375 - float(r["months_to_operation"])) > 0.06:      # the table rounds to one decimal
            date_diff += 1
        kept.append((st, co, r["grid"], float(r["months_to_operation"]), float(r["capacity_mw"]) if r["capacity_mw"].strip() else 0.0))
print("projects whose months differ from their own two dates by more than the table's rounding:", date_diff)
name_of = {}
for sp, _ in sorted(spellings.items(), key=lambda x: (-x[1], x[0])):
    name_of.setdefault(key_of(sp), sp)
groups, no_place = {}, Counter()
for st, co, grid, months, mw in kept:
    place = (name_of.get(key_of(co), "") if co else "") if state else (st if st in US.values() else "")
    if not place:
        no_place[grid] += 1
    else:
        groups.setdefault(place, []).append((months, mw))
ranked = sorted(((p, statistics.median([x for x, _ in v]), len(v), sum(w for _, w in v)) for p, v in groups.items() if len(v) >= floor),
                key=lambda x: (-x[1] if order == "longest" else x[1], x[0]))
under = sorted((p, len(v)) for p, v in groups.items() if len(v) < floor)
mine = {"projects": len(kept), "mw": sum(x[4] for x in kept), "all_median_months": statistics.median([x[3] for x in kept]), "floor": floor,
        "places": len(groups), "places_ranked": len(ranked), "under_floor_places": len(under), "under_floor_projects": sum(k for _, k in under),
        "no_place_projects": sum(no_place.values())}
for grid, k in no_place.items():
    mine[f"no_place_{grid.lower()}_projects"] = k
for i, (p, med, k, mw) in enumerate(ranked, 1):
    mine[f"rank_{i}_place"], mine[f"rank_{i}_median_months"], mine[f"rank_{i}_projects"], mine[f"rank_{i}_mw"] = p, med, k, mw
if not state:
    for p, k in under:
        mine[f"under_{p.lower()}_projects"] = k
meds = {}
for p in ([name_of.get(key_of(county), county)] if county else named):
    v = sorted(x for x, _ in groups.get(p, []))
    slug = "county" if county else p.lower()
    q = statistics.quantiles(v, n=4, method="inclusive")
    meds[p] = statistics.median(v)
    mine.update({f"{slug}_projects": len(v), f"{slug}_median_months": meds[p], f"{slug}_p25_months": q[0], f"{slug}_p75_months": q[2],
                 f"{slug}_mw": sum(w for _, w in groups[p]), f"{slug}_rank": [i for i, x in enumerate(ranked, 1) if x[0] == p][0]})
if len(meds) > 1:
    mine["longest_median_place"], mine["shortest_median_place"] = max(meds, key=meds.get), min(meds, key=meds.get)
    mine["medians_apart_months"] = max(meds.values()) - min(meds.values())
ok = date_diff == 0
for k in sorted(set(n) | set(mine)):
    if k == "top_n":      # how many places the question asked for: a parameter, not a figure of the table
        continue
    theirs, own = n.get(k), mine.get(k)
    if isinstance(theirs, str) or isinstance(own, str):
        same = theirs == own
        print(f"{k}: by hand {own} | card {theirs} | {'MATCH' if same else 'DIFFER'}")
    else:
        same = theirs is not None and own is not None and abs(float(own) - float(theirs)) < 1e-6
        print(f"{k}: by hand {own if own is None else format(float(own), '.6f')} | card {theirs if theirs is None else format(float(theirs), '.6f')} | "
              f"{'MATCH' if same else 'DIFFER'}")
    ok = ok and same
print("the card's sentence:", card["subtitle"])
print("ALL MATCH" if ok else "NOT ALL MATCH")
sys.exit(0 if ok else 1)
