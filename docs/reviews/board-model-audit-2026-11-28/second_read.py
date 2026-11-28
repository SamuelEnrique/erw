# Session 11411 (chain 770, part D): the second read of the price board's computed columns, on today's
# site/data/board.json and the page's own files. Standard library only. Never prints a held grid's value: held rows,
# files and lines are counted and named by id only.
#   python second_read.py
import collections
import datetime as dt
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "..", "..", "site")
B = json.load(open(os.path.join(SITE, "data", "board.json"), encoding="utf-8"))
BUILT = dt.date.fromisoformat(B["built"][:10])
HELD_PREFIX = ("nyiso", "isone", "miso", "pjm")
HELD_GRIDS = {"NYISO", "ISO-NE", "MISO", "PJM"}
POWER_GROUPS = {"power", "peak", "spark", "da_rt", "battery", "as", "hubspread"}
STALE = {"D": 10, "W": 17, "M": 132, "Q": 135}
ROWS = B["rows"]
OK = [r for r in ROWS if r.get("status") == "ok" and r.get("last")]


def day(s):
    return dt.date.fromisoformat(s[:10])


def limit(r):
    return 3 if r["freq"] == "D" and r["group"] in POWER_GROUPS else STALE[r["freq"]]


def held_row(r):
    g = (r.get("tags") or {}).get("grid", "")
    return r["id"].startswith(HELD_PREFIX) or g in HELD_GRIDS or any(f"-{p}-" in r["id"] for p in HELD_PREFIX)


print(f"board built {B['built']}; rows {len(ROWS)}; with a value {len(OK)}")
print("status:", dict(collections.Counter(r.get("status") for r in ROWS)))

# 1. The held grids: does any figure of theirs reach the file, a spark line, a series or hourly file
print("\n== 1. held grids in the public files (ids and counts only)")
FIG_KEYS = ("last", "moves", "range", "avg365", "avg7", "avg30", "lo30", "hi30", "spark", "ext", "inputs", "heat_ref", "curve")
held_with_fig = []
held_rows = [r for r in ROWS if held_row(r)]
for r in held_rows:
    figs = [k for k in FIG_KEYS if r.get(k) not in (None, {}, [])]
    if figs:
        held_with_fig.append((r["id"], r.get("status"), figs))
print(f"rows of a held grid: {len(held_rows)}; by status {dict(collections.Counter(r.get('status') for r in held_rows))}")
print(f"held rows carrying any figure: {len(held_with_fig)}")
for x in held_with_fig[:20]:
    print("   ", x)
print("week lines of a held grid:", sum(1 for w in B["week"] if w["grid"] in HELD_GRIDS))
print("spikes of a held grid:", sum(1 for s in B["spikes"] if s["grid"] in HELD_GRIDS))
sdir, hdir = os.path.join(SITE, "public", "board", "s"), os.path.join(SITE, "public", "board", "h")
sfiles, hfiles = os.listdir(sdir), os.listdir(hdir)
print("series files named for a held grid:", [f for f in sfiles if f.startswith(HELD_PREFIX) or any(f"-{p}-" in f for p in HELD_PREFIX)][:10])
print("hourly files named for a held grid:", [f for f in hfiles if f.startswith(HELD_PREFIX)][:10])
ok_ids = {r["id"] for r in OK}
orphans = [f[:-5] for f in sfiles if f[:-5] not in ok_ids]
print(f"series files with no row with a value: {len(orphans)} {orphans[:10]}")
hub_ids = {r.get("hourly") for r in OK if r.get("hourly")}
print(f"hourly files with no row drawing them: {[f for f in hfiles if f[:-5] not in hub_ids]}")
# a cross-grid spread whose one leg is a held grid
legs = [r["id"] for r in OK if r["group"] == "hubspread" and any(p in r["id"] for p in HELD_PREFIX)]
print("hub spreads with a held leg, with a value:", legs)
# the heat_ref at the file's top and in rows
print("rows with heat_ref:", sum(1 for r in ROWS if r.get("heat_ref") is not None), "; of them not ok:", sum(1 for r in ROWS if r.get("heat_ref") is not None and r.get("status") != "ok"))
# words in the file naming a held grid's figure (sources, notes)
for r in held_rows[:3]:
    print("   a held row's keys:", r["id"], sorted(k for k in r if k not in ("label",)))

# 2. Stale: one rule on every row?
print("\n== 2. stale marks")
by = collections.defaultdict(lambda: [0, 0])
stale_list = []
for r in OK:
    age = (BUILT - day(r["last"]["t"])).days
    st = age > limit(r)
    by[(r["group"], r["freq"], limit(r))][0] += 1
    by[(r["group"], r["freq"], limit(r))][1] += st
    if st and r["freq"] == "D":
        stale_list.append((r["group"], r["id"], r["last"]["t"], age))
for k in sorted(by):
    if by[k][1]:
        print(f"   group {k[0]:10s} freq {k[1]} limit {k[2]:3d}: {by[k][1]} of {by[k][0]} stale")
print(f"   daily rows stale: {len(stale_list)}")
for x in sorted(stale_list)[:60]:
    print("     ", x)
# the week table's means: their end and age, and whether the page marks them
print("   the week table's five means (no stale mark on the page): end and age by measure")
ends = collections.defaultdict(set)
for w in B["week"]:
    for k, m in w["means"].items():
        ends[k].add((m["end"], (BUILT - day(m["end"])).days))
    if w.get("vol"):
        ends["vol (marked past 3)"].add((w["vol"]["t"], (BUILT - day(w["vol"]["t"])).days))
    if w.get("max_spread"):
        ends["max_spread"].add((w["max_spread"]["end"], (BUILT - day(w["max_spread"]["end"])).days))
for k, v in ends.items():
    print(f"     {k}: {sorted(v)}")
# spark / heat rows and the week's heat rate
for rid in ("ercot-hb-hubavg-spark", "ercot-hb-hubavg-heat", "eia-henry-hub-spot", "caiso-th-sp15-gen-apnd-heat", "spp-sppnorth-hub-spark"):
    r = next((x for x in OK if x["id"] == rid), None)
    if r:
        age = (BUILT - day(r["last"]["t"])).days
        print(f"   {rid}: group {r['group']} latest {r['last']['t']} age {age} limit {limit(r)} stale {age > limit(r)}")

# 3. 7-day: calendar or observations
print("\n== 3. 7-day windows")
n7 = collections.Counter()
for r in OK:
    if r.get("avg7"):
        n7[(r["group"], r["avg7"]["n"])] += 1
print("   avg7 count of values by group:", sorted(n7.items()))
# the week's RT minus DA against the group's 7-day avg with its sign turned (the head's hover says they are equal)
print("   the week's RT minus DA (hover: equal to the group's 7-day avg, sign turned):")
for w in B["week"]:
    m = w["means"].get("da_rt_spread_mean_usd")
    r = next((x for x in OK if x["id"] == f"{w['hub']}-da-minus-rt"), None)
    if m and r and r.get("avg7"):
        print(f"     {w['hub']}: week {m['v']} to {m['end']}; group 7-day avg {r['avg7']['v']} (n {r['avg7']['n']}) to {r['last']['t']}; sum {round(m['v'] + r['avg7']['v'], 4)}")
# the week's day-ahead mean against the row's 7-day avg
print("   the week's day-ahead mean against the row's 7-day avg:")
for w in B["week"]:
    m = w["means"].get("da_mean_usd")
    r = next((x for x in OK if x["id"] == f"{w['hub']}-da"), None)
    if m and r and r.get("avg7"):
        print(f"     {w['hub']}: week {m['v']} to {m['end']}; row 7-day {r['avg7']['v']} (n {r['avg7']['n']}) to {r['last']['t']}; gap {round(m['v'] - r['avg7']['v'], 4)}")

# 4. The prior of a day's move
print("\n== 4. the day move's base")
gap = collections.Counter()
far = []
for r in OK:
    d = (r.get("moves") or {}).get("d")
    if r["freq"] == "D" and d:
        k = (day(r["last"]["t"]) - day(d["t"])).days
        gap[(r["group"] in POWER_GROUPS, k)] += 1
        if r["group"] in POWER_GROUPS and k > 1:
            far.append((r["id"], d["t"], r["last"]["t"], k))
print("   (power group, days back): rows", sorted(gap.items()))
print("   power rows whose 'Day' move is over more than one day:", far[:20])
wk = collections.Counter()
for r in OK:
    w = (r.get("moves") or {}).get("w")
    if r["freq"] == "D" and w:
        wk[(day(r["last"]["t"]) - day(w["t"])).days] += 1
print("   the week move's days back (daily rows):", sorted(wk.items()))

# 5. Units and the dollars' basis
print("\n== 5. units by group")
units = collections.defaultdict(collections.Counter)
for r in OK:
    units[r["group"]][r["unit"]] += 1
for g, c in units.items():
    print(f"   {g}: {dict(c)}")
cents = [(r["id"], r["unit"]) for r in OK if re.search(r"cent|kWh|¢", r["unit"], re.I)]
print("   cents or kWh units:", cents[:10])
nominal = [s for s in B["sources"] if re.search(r"real|constant|20\d\d dollars|chained", s, re.I)]
print("   sources naming real dollars:", nominal)

# 6. Source and time the hover says
print("\n== 6. each row's source")
src = collections.Counter()
for r in OK:
    if r["group"] in ("power", "peak", "battery", "da_rt") and r.get("source") is not None:
        src[(r["group"], r["tags"].get("grid"), B["sources"][r["source"]][:110])] += 1
for k, v in sorted(src.items()):
    print(f"   {v:4d} {k}")
