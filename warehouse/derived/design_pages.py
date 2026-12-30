#!/usr/bin/env python3
"""Energy Research Warehouse (ERW), session 49201 (chain 1011): the data files of the three design pages, rebuilt each day.

    /design/front  /design/grid  /design/board      (site/app/design; in review)

    python warehouse/derived/design_pages.py                 both sets; the data machine's daily run starts each as its own
                                                             step (dm_design_board, dm_design_week), with --held-check
        --only board|week   one set only
        --tables DIR     the warehouse's tables (default warehouse/output)
        --data DIR       page files read from this folder first where it holds them, else from site/data (a build by hand)
        --today DAY      the run's day, YYYY-MM-DD (default: today, UTC)
        --stage DIR      where the files are built before any is replaced (default runs/design_pages_stage)
        --check          build and check, replace nothing
        --held-check     after replacing, run warehouse/held_public.py on the files; a find puts the old files back

Two sets, each replaced whole or not at all:

    the week    site/data/design985/home.json and site/data/design1001/{week,front,yardstick,count,board,grid,both}.json
                the last whole week, Sunday to Saturday, that every input holds to its last Eastern hour
    the board   site/data/design1001/{board_all,board_open}.json, from the board's own file of the same run

Everything is built in the stage folder first and checked there. A missing input, a held series, a week that is not whole or a
held grid's name in a price file stops that set: its old files stay as they are, the reason is the last line printed, and the
exit is 1 (warehouse/soft_step.sh records it; the run goes on). The week never moves backwards. In the three days after a
Saturday the week before may still be the newest one held: that is said, and is no failure; after that it is one.

Reads only: the tables (eia930_all_interchange, eia930_all_demand, eia930_all_generation, eia930_daily_interchange,
eia930_daily_demand, eia860m_operating_generators, eia860m_retired_generators_all), warehouse/metadata/coverage.csv and the page
files the same run has just built (site/data/regions, predict, board.json, site/public/board/s, datacenter and each tool's own
file). No network request, so no publisher is asked, paused or not; no model call; nothing is written to warehouse/output, so
no data lock. Nothing is typed, filled or estimated: an hour not held is null.

The builders are those of chain 1001 (docs/state/c1001/tools, kept there as they were) and of chain 985's home file
(docs/state/c985/tools/design_home_data.mjs), with every read of the live set or the archive replaced by the table itself:
    home, week   the pair rule of warehouse/derived/grid_network.py on eia930_all_interchange, added up to EIA's regions
    front        warehouse/derived/design_pages_front.mjs (node)        count   warehouse/derived/design_pages_count.mjs (node)
    yardstick    yardstick.py and yardstick_now.py                      both    both_sides.py
    grid         grid_data.py                                           board   board_data.py, board_all.py
"""
import argparse
import base64
import csv
import datetime as dt
import json
import math
import os
import pathlib
import re
import shutil
import struct
import subprocess
import sys
import traceback
from calendar import monthrange
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parents[2]
SITE = ROOT / "site"
DATA = SITE / "data"
HOME = "design985/home.json"
WEEK_SET = [HOME] + [f"design1001/{n}.json" for n in ("week", "front", "yardstick", "count", "board", "grid", "both")]
BOARD_SET = ["design1001/board_all.json", "design1001/board_open.json"]
CODES = "CAL CAR CENT FLA MIDA MIDW NE NW NY SE SW TEN TEX".split()
SRC = ["nuclear", "wind", "hydro", "coal", "natural_gas", "solar", "storage", "other"]
# EIA's regions and its country totals, which repeat their authorities' interchange (warehouse/derived/grid_network.py)
NOT_BA = {"CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NY", "NW", "SE", "SW", "TEN", "TEX", "US48", "CAN", "MEX"}
HELD = {"NYISO": "nyiso", "ISO-NE": "isone", "PJM": "pjm", "MISO": "miso"}
HELD_WORD = re.compile(r"nyiso|iso-ne|isone|pjm|miso(?!n)", re.I)
OPEN_GRIDS = {"ercot", "caiso", "spp"}
NY = ZoneInfo("America/New_York")
UTC = dt.timezone.utc
GRACE_DAYS = 3
TABLES_READ = ["eia930_all_interchange", "eia930_all_demand", "eia930_all_generation", "eia930_daily_interchange", "eia930_daily_demand",
               "eia860m_operating_generators", "eia860m_retired_generators_all"]


class Refuse(Exception):
    """A set that cannot be built whole: its old files stay."""


def iso(t):
    return t.strftime("%Y-%m-%dT%H:00:00Z")


def when(s):
    return dt.datetime.strptime(s[:13], "%Y-%m-%dT%H").replace(tzinfo=UTC)


def js_round(x):
    """Math.round, which the earlier builders used: a half goes up."""
    return math.floor(x + 0.5)


def num(v):
    return int(v) if float(v).is_integer() else v


# ---- the week -------------------------------------------------------------------------------------------------------------
def eastern_hours(first, last):
    """Every hour (UTC) of the Eastern days first to last."""
    a = dt.datetime(first.year, first.month, first.day, tzinfo=NY).astimezone(UTC)
    nxt = last + dt.timedelta(days=1)
    z = dt.datetime(nxt.year, nxt.month, nxt.day, tzinfo=NY).astimezone(UTC)
    return [iso(a + dt.timedelta(hours=i)) for i in range(int((z - a).total_seconds() // 3600))]


def calendar_week(run_day):
    """The newest Sunday to Saturday that ended before the run's day."""
    back = (run_day.weekday() - 5) % 7 or 7          # Monday is 0, Saturday 5
    last = run_day - dt.timedelta(days=back)
    return last - dt.timedelta(days=6), last


def last_whole_week(run_day, held_to):
    """The newest Sunday to Saturday whose last Eastern hour is held (held_to: the last hour every input holds, UTC)."""
    first, last = calendar_week(run_day)
    for _ in range(60):
        if when(eastern_hours(last, last)[-1]) <= held_to:
            return first, last
        first, last = first - dt.timedelta(days=7), last - dt.timedelta(days=7)
    raise Refuse(f"no whole week is held in the 60 before {run_day}: the inputs end at {iso(held_to)}")


def choose_week(run_day, held_to, shown_to=None, grace=GRACE_DAYS):
    """(the week to build, the newest calendar week, a note or None). Refuses an older week than the files show, and a
    newest week still not whole more than `grace` days after its Saturday."""
    newest, whole = calendar_week(run_day), last_whole_week(run_day, held_to)
    if shown_to is not None and whole[1] < shown_to:
        raise Refuse(f"the newest whole week the inputs hold ends {whole[1]}, before the week the files show (to {shown_to}): an older week is never drawn as new")
    if whole == newest:
        return whole, newest, None
    if (run_day - newest[1]).days > grace:
        raise Refuse(f"the week of {newest[0]} to {newest[1]} is not held whole {(run_day - newest[1]).days} days after its end (the inputs end at {iso(held_to)}): the old files stay")
    return whole, newest, f"the week of {newest[0]} to {newest[1]} is not whole yet (the inputs end at {iso(held_to)}): the week to {whole[1]} is built"


# ---- reading ----------------------------------------------------------------------------------------------------------------
class Files:
    """The page files: from the folder given with --data where it holds one, else from site/data."""

    def __init__(self, data=DATA, first=None):
        self.data, self.first = pathlib.Path(data), pathlib.Path(first) if first else None

    def path(self, rel):
        if self.first and (self.first / rel).exists():
            return self.first / rel
        return self.data / rel

    def read(self, rel):
        p = self.path(rel)
        if not p.exists():
            raise Refuse(f"missing input: {p}")
        return json.loads(p.read_text(encoding="utf-8"))


def table(tables, name):
    p = pathlib.Path(tables) / f"{name}.csv"
    if not p.exists():
        raise Refuse(f"missing input: the table {name} ({p})")
    return p


def scan_interchange(path, floor):
    """Each authority's own hourly report of each tie from `floor` on: {(a, b): {hour: MW a sent to b}}."""
    rep = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("eia930:"):
                continue
            q = line.split(",", 4)
            if q[2] < floor or q[3] == "":
                continue
            a, _, b = q[0][7:].upper().partition("-")
            if a in NOT_BA or b in NOT_BA:
                continue
            rep.setdefault((a, b), {})[q[2][:13] + ":00:00Z"] = float(q[3])
    return rep


def scan_series(path, entity, floor):
    """{variable: {hour: value}} of one entity of a series table, from `floor` on."""
    out, lead = {}, entity + ","
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith(lead):
                continue
            q = line.split(",", 4)
            if q[2] >= floor and q[3] != "":
                out.setdefault(q[1], {})[q[2][:13] + ":00:00Z"] = float(q[3])
    return out


def scan_daily_interchange(path, inside, days):
    """EIA's daily ties, Eastern days: every row of an authority in `inside` [day, ba, to, value], and every row of `days`
    [day, entity, ba, to, value]."""
    own, some = [], []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("eia930:"):
                continue
            q = line.split(",", 4)
            tail = q[4].rstrip("\r\n").rsplit(",", 3)
            if tail[3] != "Eastern" or q[3] == "":
                continue
            day, a, b = q[2][:10], tail[1].upper(), tail[2].upper()
            if a in inside:
                own.append((day, a, b, float(q[3])))
            if day in days:
                some.append((day, q[0], a, b, float(q[3])))
    return own, some


def scan_daily_demand(path, inside, days):
    """EIA's daily demand, Eastern days: the rows of the authorities in `inside` [day, ba, MWh], and the Lower 48's on `days`."""
    own, us = [], {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("eia930:"):
                continue
            q = line.split(",", 4)
            if q[1] != "demand_mwh" or q[3] == "":
                continue
            tail = q[4].rstrip("\r\n").rsplit(",", 2)
            if tail[2] != "Eastern":
                continue
            a = tail[1].upper()
            if a in inside:
                own.append((q[2][:10], a, float(q[3])))
            if q[0] == "eia930:US48" and q[2][:10] in days:
                us[q[2][:10]] = float(q[3])
    return own, us


# ---- the power that crossed between regions (design_home_data.mjs and week_eastern.mjs, from the table itself) ----------------
def region_links(rep, hours, region_of):
    """EIA's regions' ties over `hours`: each pair of authorities once, from the one whose code sorts first, in an hour it did
    not report from the other with the sign turned (docs/methods/grid_network.md); added up to regions, a pair with no report
    in an hour not counted as zero. Returns {"X-Y": {a, b, mw, members}} in the order the pairs come."""
    out = {}
    for a, b in sorted({(min(p), max(p)) for p in rep}):
        own, other = rep.get((a, b), {}), rep.get((b, a), {})
        mw = [round(own[h], 1) if h in own else (round(-other[h], 1) if h in other else None) for h in hours]
        if all(v is None for v in mw):
            continue
        for c in (a, b):
            if c not in region_of:
                raise Refuse(f"no EIA region for {c} (site/data/eia930_ba_names.json)")
        ra, rb = region_of[a], region_of[b]
        if ra == rb:
            continue
        x, y, s = (ra, rb, 1) if ra < rb else (rb, ra, -1)
        p = out.setdefault(f"{x}-{y}", {"a": x, "b": y, "mw": [None] * len(hours), "members": 0})
        p["members"] += 1
        for i, v in enumerate(mw):
            if v is not None:
                p["mw"][i] = (p["mw"][i] or 0) + s * v
    for p in out.values():
        p["mw"] = [None if v is None else js_round(v) for v in p["mw"]]
    return out


def placed(links, old):
    """Each link with the ends the map draws it between: those of the file as it stands (a border point is chosen by eye)."""
    was, at = {f"{l['a']}-{l['b']}": l for l in old["flows"]["links"]}, {r["id"]: [r["x"], r["y"]] for r in old["regions"]}
    out = []
    for k, p in links.items():
        if k in was:
            ends = {x: was[k][x] for x in ("abroad", "from", "to")}
        elif p["a"] in at and p["b"] in at:
            ends = {"abroad": False, "from": at[p["a"]], "to": at[p["b"]]}
        else:
            raise Refuse(f"no border point for {k}: a tie abroad the map has not drawn before")
        out.append({**p, **ends})
    return out


def newest_day(gen, dem):
    """The Lower 48's net generation by source over the newest whole Eastern standard day (05:00 to 04:00 UTC) whose total is held."""
    if not dem:
        raise Refuse("the Lower 48's demand is not in eia930_all_demand")
    end = when(max(dem))
    if end.hour < 4:
        end -= dt.timedelta(days=1)
    end = end.replace(hour=4)
    total = gen.get("net_generation_mw", {})
    for _ in range(4):
        hours = [iso(end - dt.timedelta(hours=23 - i)) for i in range(24)]
        if all(h in total for h in hours):
            by = {}
            for var, s in sorted(gen.items()):
                if any(h in s for h in hours):
                    by[re.sub(r"^net_generation_|_mw$", "", var)] = [num(s[h]) if h in s else None for h in hours]
            return {"date": hours[0][:10], "hours": hours, "by": by, "demand": [num(dem[h]) if h in dem else None for h in hours]}
        end -= dt.timedelta(days=1)
    raise Refuse(f"the Lower 48's generation holds no whole Eastern day in the four to {iso(end + dt.timedelta(days=4))}")


def price_years(files):
    """The hourly real-time price at each open grid's main place for the last twelve whole months its files hold."""
    index, out = files.read("datacenter/index.json"), {}
    for g in sorted(OPEN_GRIDS, key=["ercot", "caiso", "spp"].index):
        ys = sorted(int(m.group(1)) for p in files.path("datacenter").glob(f"{g}_*.json") if (m := re.fullmatch(rf"{g}_(\d{{4}})", p.stem)))
        if len(ys) < 2:
            raise Refuse(f"missing input: two years of site/data/datacenter/{g}_<year>.json")
        place = index["grids"][g]["main"]
        for y in (ys[-1], ys[-1] - 1):
            new, old = files.read(f"datacenter/{g}_{y}.json"), files.read(f"datacenter/{g}_{y - 1}.json")
            a, b = new["regions"][place]["rt"], old["regions"][place]["rt"]
            cum, was = [0], [0]                                   # the hour each month starts at, this year and the one before
            for m in range(1, 13):
                cum.append(cum[-1] + 24 * monthrange(y, m)[1])
                was.append(was[-1] + 24 * monthrange(y - 1, m)[1])
            whole = sum(1 for c in cum if c <= a["s"] + len(a["v"])) - 1
            if whole >= 1:
                break
        if a["s"] != 0 or whole < 1:
            raise Refuse(f"{g}: the year's file does not start on 1 January or holds no whole month")
        price = b["v"][was[whole] - b["s"]:was[12] - b["s"]] + a["v"][:cum[whole]] if whole < 12 else a["v"][:cum[12]]
        if len(price) != 8760:
            raise Refuse(f"{g}: the twelve months hold {len(price)} hours, not the 8,760 the page draws")
        out[g] = {"grid": index["grids"][g]["name"], "place": place, "clock": index["grids"][g]["std_name"], "table": None,
                  "from": f"{y}-01" if whole == 12 else f"{y - 1}-{whole + 1:02d}", "to": f"{y}-{whole:02d}", "start_month": whole % 12, "price": price, "built": new["built"]}
    return out


# ---- the yardstick and the two sides (yardstick.py, yardstick_now.py, both_sides.py) ---------------------------------------------
def yardstick(own_flow, own_load, inside, region_of, first, last):
    """California's net imports as a share of its demand: the same seven days of each earlier year, the last 365 days held, and the week itself."""
    out_of = [r for r in own_flow if r[2] not in inside]          # power moved inside California is not an import
    imports, used, full = {}, {}, {}
    for day, _, _, v in out_of:
        imports[day] = imports.get(day, 0) - v                    # EIA: positive is sent out
    for day, ba, v in own_load:
        used[day] = used.get(day, 0) + v
        full.setdefault(day, set()).add(ba)
    days = {dt.date.fromisoformat(d): (imports[d], used[d]) for d in imports if d in used and len(full[d]) == len(inside)}
    if not days:
        raise Refuse("eia930_daily_interchange and eia930_daily_demand hold no day with every California authority")
    share = lambda q: round(100 * sum(a for a, _ in q) / sum(b for _, b in q), 2)   # noqa: E731
    weeks = {}
    for y in range(min(days).year, last.year):
        try:
            z = last.replace(year=y)
        except ValueError:
            continue
        a = z - dt.timedelta(days=6)
        q = [days[d] for d in days if a <= d <= z]
        if len(q) == 7:
            by = {}
            for day, _, to, v in out_of:
                if str(a) <= day <= str(z):
                    k = region_of.get(to) or "none"
                    by[k] = by.get(k, 0) - v / 168 / 1000         # GW into California, the week's average
            weeks[str(y)] = {"from": str(a), "to": str(z), "share": share(q), "gw": round(sum(i for i, _ in q) / 168 / 1000, 2), "by": {k: round(v, 2) for k, v in sorted(by.items())}}
    top = max(days)
    year = {d: v for d, v in days.items() if top - dt.timedelta(days=364) <= d <= top}
    # the week itself, counted the same way; whole or not at all
    wk_load = [r for r in own_load if str(first) <= r[0] <= str(last)]
    wk_flow = [r for r in out_of if str(first) <= r[0] <= str(last)]
    per = {}
    for day, *_ in wk_flow:
        per[day] = per.get(day, 0) + 1
    doc = {"region": "CAL", "tables": ["eia930_daily_interchange", "eia930_daily_demand"], "same_week": weeks,
           "year": {"from": str(min(year)), "to": str(top), "days": len(year), "share": share(list(year.values()))}}
    if len(wk_load) != 7 * len(inside) or len(per) != 7 or len(set(per.values())) != 1:
        # the pages draw the week by California's own reports only where "this_week" is of their week, and else say the map's count
        # (site/app/design/front/facts.ts, `like`; grid/facts.ts, `own`): a week with a day missing is not counted at all
        return doc, f"the week is not whole in EIA's daily tables for California's own reports: {len(wk_load)} demand rows of {7 * len(inside)}, ties a day {dict(sorted(per.items()))}"
    by = {}
    for _, _, to, v in wk_flow:
        if region_of.get(to):
            by[region_of[to]] = by.get(region_of[to], 0) - v / 168 / 1000
    doc["this_week"] = {"from": str(first), "to": str(last), "share": round(-100 * sum(r[3] for r in wk_flow) / sum(r[2] for r in wk_load), 2),
                        "by": {k: round(v, 2) for k, v in sorted(by.items())}, "pairs": next(iter(per.values()))}
    return doc, None


def both_sides(rows, region_of, first, last):
    """What each side of a border between regions reports for the week, GW from a to b, where both hold all seven days of every tie they list."""
    ties, total = {}, {}
    for day, entity, a, b, v in rows:
        x, y = region_of.get(a), region_of.get(b)
        if not (str(first) <= day <= str(last)) or not x or not y or x == y:
            continue
        ties.setdefault((x, y), {}).setdefault(entity, set()).add(day)
        total[x, y] = total.get((x, y), 0) + v
    side = {k: total[k] / 168 / 1000 for k, t in ties.items() if all(len(d) == 7 for d in t.values())}
    out = {f"{a}-{b}": [round(v, 2), round(-side[b, a], 2)] for (a, b), v in sorted(side.items()) if a < b and (b, a) in side}
    if not out:
        raise Refuse("no border holds the whole week from both sides in eia930_daily_interchange")
    return {"from": str(first), "to": str(last), "table": "eia930_daily_interchange", "pairs": out}


# ---- the board (design_board_data.py, board_all.py) ------------------------------------------------------------------------------
WANT = [
    ("ercot-hb-hubavg-da", "Power, Texas", "ERCOT hub average, day-ahead"), ("caiso-th-sp15-gen-apnd-da", "Power, Southern California", "CAISO SP15, day-ahead"),
    ("spp-sppnorth-hub-da", "Power, northern Plains", "SPP North hub, day-ahead"), ("eia-henry-hub-spot", "Natural gas", "Henry Hub, spot"),
    ("eia-nw2-epg0-swo-r48-bcf", "Gas in storage", "Lower 48, weekly"), ("eia-wti-cushing-spot", "Oil, US", "WTI at Cushing, spot"), ("eia-brent-spot", "Oil, world", "Brent, spot"),
    ("eia-eer-epmru-pf4-rgc-dpg-spot", "Gasoline", "Gulf Coast, spot"), ("eia-eer-epd2dxl0-pf4-rgc-dpg-spot", "Diesel", "Gulf Coast, spot"), ("eia-eer-epjk-pf4-rgc-dpg-spot", "Jet fuel", "Gulf Coast, spot"),
    ("eia-eer-epllpa-pf4-y44mb-dpg-spot", "Propane", "Mont Belvieu, spot"), ("erw-crack-321-gulf-coast", "Refining margin", "3-2-1 crack spread, Gulf Coast"),
    ("carb-lcfs-avg", "California fuel credits", "low-carbon fuel standard, weekly"), ("fred-dgs10", "The cost of money", "US Treasury, 10-year"),
]
WATCH = """eia-wti-cushing-spot eia-brent-spot eia-henry-hub-spot eia-eer-epmru-pf4-y35ny-dpg-spot eia-eer-epd2dxl0-pf4-y35ny-dpg-spot eia-eer-epjk-pf4-rgc-dpg-spot eia-eer-epd2f-pf4-y35ny-dpg-spot eia-eer-epllpa-pf4-y44mb-dpg-spot""".split()
HUB = re.compile(r"^(ercot-(hb|lz)-\w+|caiso-th-\w+-gen-apnd|spp-spp(north|south)-hub)-da$")
STORE = "Working gas in storage", "Lower 48 states, weekly"
STATES = {"gasprices", "retailpower", "plantfuel", "heating"}


def held_row(r):
    """The held grid a board row belongs to, or None."""
    g = (r.get("tags") or {}).get("grid")
    return next((n for n, p in HELD.items() if g == n or re.search(rf"(^|-){p}(-|$)", r["id"]) or n in r["label"] or n in (r.get("at") or "")), None)


def board_fourteen(board):
    """The front page's fourteen prices, copied from the board's own file: nothing computed."""
    rows = {r["id"]: r for r in (board["rows"].values() if isinstance(board["rows"], dict) else board["rows"])}
    out = []
    for i, name, where in WANT:
        r = rows.get(i)
        if r is None or r["status"] != "ok":
            raise Refuse(f"the board's row {i} is {'missing' if r is None else r['status']}")
        if held_row(r):
            raise Refuse(f"the board's row {i} is a held grid's")
        s = r["spark"]
        t0 = dt.date.fromisoformat(s["t0"])
        out.append({"id": i, "name": name, "where": where, "unit": r["unit"], "freq": r["freq"], "last": r["last"], "moves": r["moves"], "range": r["range"],
                    "days": [(t0 + dt.timedelta(days=k)).isoformat() for k in s["d"]], "v": s["v"], "source": board["sources"][r["source"]] if isinstance(r["source"], int) else r["source"]})
    return {"_about": "Written by warehouse/derived/design_pages.py from site/data/board.json of the same run.", "built": board["built"], "rows": out}


def moved(pts, t, days):
    """The change in percent from the last price held `days` before t (or up to a week before that), as the board counts a move."""
    t1 = dt.date.fromisoformat(t) - dt.timedelta(days=days)
    old = max((d for d in pts if t1 - dt.timedelta(days=7) <= dt.date.fromisoformat(d) <= t1), default=None)
    return None if old is None or pts[old] <= 0 else round(100 * (pts[t] - pts[old]) / abs(pts[old]), 2)


def board_all(b, history):
    """Every price the board page shows (board_all.json) and what a reader's browser asks for when one is opened (board_open.json).
    history(id) is the row's history file (site/public/board/s/<id>.json). A row that is not "ok" is left out, and so is every row
    of a grid whose prices are held."""
    date, timedelta = dt.date, dt.timedelta
    out, gone, bases, years, hubs, five, line, autumn = [], {}, [], {}, {}, None, None, None
    for r in b["rows"]:
        if h := held_row(r):
            gone[h] = gone.get(h, 0) + 1
            continue
        if r["status"] != "ok" or r["group"] == "equities":
            continue
        basis = r.get("basis") or ""
        if basis not in bases:
            bases.append(basis)
        mv = {k: [m["pct"], m["ch"], m["t"]] for k in "wmy" if (m := (r.get("moves") or {}).get(k))}
        x = {"id": r["id"], "g": r["group"], "l": r["label"], "a": r.get("at") or "", "u": r["unit"], "f": r["freq"], "s": r["source"], "t": r["last"]["t"], "v": r["last"]["v"], "b": bases.index(basis), **mv}
        if (g := r.get("range")) and g.get("n", 0) and g["n"] > 3:
            x["lo"], x["hi"] = g["lo"], g["hi"]
        if r.get("avg365"):
            x["av"] = r["avg365"]["v"]
        if r.get("formula"):
            x["fx"] = r["formula"]
        if r.get("tags"):
            x["tg"] = r["tags"]
        sp, new, h = r.get("spark"), [], None
        if sp:
            t0 = date.fromisoformat(sp["t0"])
            pts = [((t0 + timedelta(days=d)).isoformat(), v) for d, v in zip(sp["d"], sp["v"])]
            h = history(r["id"])
            end = (date.fromisoformat(h["t0"]) + timedelta(days=h["d"][-1])).isoformat()
            new = [p for p in pts if p[0] > end]
            if new:
                x["nw"] = new
            if pts[-1] != (r["last"]["t"], r["last"]["v"]):
                raise Refuse(f"{r['id']}: the line ends at {pts[-1]}, the row says {r['last']}")
            if r["group"] not in STATES:
                x["sp"] = [sp["t0"], sp["d"], sp["v"]]
        out.append(x)
        whole = lambda: {(date.fromisoformat(h["t0"]) + timedelta(days=d)).isoformat(): v for d, v in zip(h["d"], h["v"])} | dict(new)   # noqa: E731
        if HUB.match(r["id"]) and h:
            hubs[r["id"]] = whole()
        if (r["label"], r.get("at")) == STORE and h:
            pts = whole()

            def usual(t, pts=pts):
                t = date.fromisoformat(t)
                same = [min(pts, key=lambda d, k=k: abs((date.fromisoformat(d) - t).days + round(365.25 * k))) for k in range(1, 6)]
                if any(abs((date.fromisoformat(d) - t).days + 365.25 * k) > 5 for k, d in enumerate(same, 1)):
                    raise Refuse(f"storage: not five years of the week of {t}: {same}")
                return sum(pts[d] for d in same) / 5
            line = [[t, pts[t], round(usual(t))] for t in sorted(pts)[-53:]]
            five = [line[-1][2], round(100 * (line[-1][1] / usual(line[-1][0]) - 1), 1)]
        if r["id"] in WATCH and h:   # a year of days, for the opening's chart
            pts = whole()
            first = (date.fromisoformat(r["last"]["t"]) - timedelta(days=365)).isoformat()
            years[r["id"]] = [[t, pts[t]] for t in sorted(pts) if t >= first]
            if r["id"] == "eia-henry-hub-spot":   # its last hundred days, and the price a year before each (the last one held, no more than five days back)
                ago = lambda t, pts=pts: next((pts[q] for k in range(6) if (q := (date.fromisoformat(t) - timedelta(days=365 + k)).isoformat()) in pts), None)   # noqa: E731
                autumn = [[t, pts[t], ago(t)] for t in sorted(pts) if t >= (date.fromisoformat(max(pts)) - timedelta(days=100)).isoformat()]

    def mean7(p, t, back):
        d = [(date.fromisoformat(t) - timedelta(days=back + k)).isoformat() for k in range(7)]
        return round(sum(p[q] for q in d) / 7, 4) if all(q in p for q in d) else None
    if missing := sorted(set(WATCH) - set(years)):
        raise Refuse(f"not on the board, or without a history file: {missing}")
    if five is None or autumn is None:
        raise Refuse("the board holds no gas in storage or no Henry Hub line")
    for z in (False, True):
        if not any(("-lz-" in i) == z for i in hubs):
            raise Refuse("the board holds no open grid's day-ahead " + ("load zones" if z else "hubs"))
    last = {z: min(max(p) for i, p in hubs.items() if ("-lz-" in i) == z) for z in (False, True)}   # the load zones come later than the hubs
    for x in out:
        if p := hubs.get(x["id"]):
            common = last["-lz-" in x["id"]]
            x["on"] = [common, p[common], mean7(p, common, 0), mean7(p, common, 364)]
            for k, d in (("w", 7), ("y", 365)):   # where the common day is the board's own newest, the two must agree
                if x["t"] == common and x.get(k) and x[k][0] is not None and abs((moved(p, common, d) or 0) - x[k][0]) > 0.06:
                    raise Refuse(f"{x['id']}: {k} is {x[k]} on the board and {moved(p, common, d)} here")
    used = sorted({x["s"] for x in out})
    for x in out:
        x["s"] = used.index(x["s"])
    titles = {g["id"]: g["title"] for g in b["groups"]}
    if any(HELD_WORD.search(json.dumps(x)) for x in out):
        raise Refuse("a held grid's name is still in a row of the board")
    doc = {"_about": "Written by warehouse/derived/design_pages.py from site/data/board.json and site/public/board/s of the same run.", "built": b["built"], "sources": [b["sources"][i] for i in used],
           "grids": gone, "groups": [[g, titles.get(g, g), sum(x["g"] == g for x in out)] for g in dict.fromkeys(x["g"] for x in out)], "watch": WATCH, "five": five, "store": line, "years": years, "autumn": autumn,
           "rows": [{k: v for k, v in x.items() if k != "nw"} for x in out]}
    opened = {"built": b["built"], "sources": doc["sources"], "bases": bases, "rows": {x["id"]: {k: v for k, v in x.items() if k not in ("id", "sp", "tg", "lo", "hi", "av", "on")} for x in out}}
    return doc, opened


# ---- the grid page (grid_data.py) --------------------------------------------------------------------------------------------------
def pack(v):
    q = [-32768 if x is None else round(x / 10) for x in v]
    if any(x is not None and abs(round(x / 10)) > 32767 for x in v):
        raise Refuse(f"a value of {max(abs(x) for x in v if x is not None):,.0f} MW does not fit sixteen bits: keep that series out of the packing")
    return base64.b64encode(struct.pack(f"<{len(q)}h", *q)).decode()


def rows_of(path):
    with open(path, encoding="utf-8") as f:
        yield from csv.DictReader(line for line in f if not line.startswith("#"))


def rated(tables):
    """What the Southwest's nuclear plants can make: the one plant, Palo Verde, as EIA-860M rates its units in winter."""
    units = [r for r in rows_of(table(tables, "eia860m_operating_generators")) if r["technology_group"] == "nuclear" and r["state"] in ("AZ", "NM", "NV")]
    if {r["name"] for r in units} != {"Palo Verde"}:
        raise Refuse(f"the Southwest's nuclear plants are no longer Palo Verde alone: {sorted({r['name'] for r in units})}")
    return {"plant": "Palo Verde", "mw": round(sum(float(r["net_winter_mw"]) for r in units)), "vintage": units[0]["vintage"], "source": "eia860m_operating_generators"}


def closed(tables, region_of):
    """The nuclear plants closed since 2019, by region, as EIA-860M's list of retired generators gives them."""
    out = {}
    for r in rows_of(table(tables, "eia860m_retired_generators_all")):
        if r["technology_group"] == "nuclear" and r["retirement_date"] >= "2019" and region_of.get(r["balancing_authority"]):
            p = out.setdefault(region_of[r["balancing_authority"]], {}).setdefault(r["name"].rstrip(" 0123456789"), {"mw": 0, "years": []})
            p["mw"] += round(float(r["net_summer_mw"]))
            p["years"] = sorted({*p["years"], r["retirement_date"][:4]})
    return out


def year_ago(rows, region_of, days):
    """Each pair of regions in the same seven days a year before, MW from a to b: [a's report, b's report], where both sides report."""
    side = {}
    for day, _, a, b, v in rows:
        x, y = region_of.get(a), region_of.get(b)
        if day in days and x and y and x != y:
            side[x, y] = side.get((x, y), 0) + v / 168
    return {f"{x}-{y}": [round(v), round(-side[y, x])] for (x, y), v in side.items() if x < y and (y, x) in side}


def grid(files, tables, week, home, gen, us_then, ago_rows, ago_days):
    H, index = week["hours"], files.read("regions/index.json")
    names = {r["id"]: r["name"] for r in home["regions"]}
    first = dt.datetime.fromisoformat(week["days"]["from"])
    out = {"_about": f"Written by warehouse/derived/design_pages.py from site/data/regions (built {index.get('built')}) and the table eia930_all_generation.",
           "days": week["days"], "sources": SRC, "regions": {}}
    for c in CODES:
        mix, dem = files.read(f"regions/mix/{c.lower()}.json"), files.read(f"regions/demand/{c.lower()}.json")
        h = mix["hourly"]
        t0 = when(h["hours"]["start"])
        at = {iso(t0 + dt.timedelta(hours=i)): i for i in range(h["hours"]["n"])}
        ix = [at.get(t) for t in H]
        blank = set(mix["sources_not_printed"])
        r = {"name": names[c], "tz": mix["tz"], "blank": sorted(blank), "week": {"use": pack([None if i is None else h["demand"][i] for i in ix]),
             **{s: pack([None if i is None else h[s][i] for i in ix]) for s in SRC if s not in blank}}}

        def total(months, mix=mix, blank=blank):
            e = {s: round(sum(mix["months"][k].get(f"{s}_mwh") or 0 for k in months) / 1000) for s in SRC if s not in blank}
            return {"months": len(months), "gwh": e}
        ys = sorted({k[:4] for k in mix["months"]})
        # a year in which the reports give the one nuclear plant more than it can make is not compared with anything
        cap = rated(tables) if c == "SW" else None
        hrs = lambda y, mix=mix: 24 * sum(monthrange(int(k[:4]), int(k[5:]))[1] for k in mix["months"] if k[:4] == y)   # noqa: E731
        bad = [y for y in ys if cap and y >= "2019" and total([k for k in mix["months"] if k[:4] == y])["gwh"]["nuclear"] * 1000 > cap["mw"] * hrs(y)]
        base = next(y for y in ys if y >= "2019" and y not in bad)
        if cap:
            nuc = [None if i is None else h["nuclear"][i] for i in ix]
            r["over"] = {**cap, "years": bad, "hours": sum(v is not None and v > cap["mw"] for v in nuc), "most": round(max(v for v in nuc if v is not None)), "gwh": {y: total([k for k in mix["months"] if k[:4] == y])["gwh"]["nuclear"] for y in bad}}
        r["years"] = {y: total([k for k in mix["months"] if k[:4] == y]) for y in ys if y >= "2019" and y not in bad}
        new = ys[-1]
        both = sorted(k[5:] for k in mix["months"] if k[:4] == new and f"{base}-{k[5:]}" in mix["months"])
        r["same"] = {"months": both, "then": total([f"{base}-{m}" for m in both])["gwh"], "now": total([f"{new}-{m}" for m in both])["gwh"], "year": new, "base": base}
        last = both[-1]
        r["day"] = {"month": f"{new}-{last}", **{k: {s: [None if v is None else round(v) for v in mix["months"][f"{y}-{last}"]["avg"][s]] for s in SRC + ["demand"] if s not in blank and mix["months"][f"{y}-{last}"]["avg"].get(s)} for k, y in (("then", base), ("now", new))}}
        peaks = {}
        for d, p, t in zip(dem["daily"]["days"], dem["daily"]["peak_mw"], dem["daily"]["peak_at"]):
            if p is not None and p > peaks.get(d[:4], [0])[0]:
                peaks[d[:4]] = [round(p), t, d]
        r["peaks"], r["held_to"] = peaks, max(d for d, p in zip(dem["daily"]["days"], dem["daily"]["peak_mw"]) if p is not None)
        # the week's average use against the same seven weekdays 52 weeks before, both by the region's own days and only where every hour is held
        day = {d: (m, n) for d, m, n in zip(dem["daily"]["days"], dem["daily"]["demand_mwh"], dem["daily"]["hours"])}
        seven = lambda back, day=day: [day.get((first + dt.timedelta(days=i - back)).strftime("%Y-%m-%d"), (None, 0)) for i in range(7)]   # noqa: E731
        r["heavy"] = [round(sum(m for m, _ in q) / 168) if all(m is not None and n == 24 for m, n in q) else None for q in (seven(0), seven(364))]
        g = dem["growth"]
        r["growth"] = {"since": g["base"], "through": g["ytd_through"], "pct": g["years"].get(new, {}).get(f"ytd_avg_demand_growth_since_{g['base']}_pct"), "gw": g["years"].get(new, {}).get("ytd_avg_demand_mw")}
        r["use"] = {y: round(v["ytd_avg_demand_mw"]) for y, v in g["years"].items() if v.get("ytd_avg_demand_mw")}   # each year's average use, January to the month the newest year holds

        # the power its batteries took to charge, a year's average over the months of `use` (grid_data.py, session 43509)
        def low(k, mix=mix):
            a = mix["months"][k]["avg"]
            ot = a.get("other") or [0] * 24
            band = [(p or 0) + (q or 0) for p, q in zip(a.get("storage") or [0] * 24, ot)]
            level = sum(band) / 24 if min(v or 0 for v in ot) < 0 else 0
            return monthrange(int(k[:4]), int(k[5:]))[1] * sum(max(0, level - v) for v in band) / 24
        r["charged"] = {y: round(sum(map(low, ks)) / sum(monthrange(int(k[:4]), int(k[5:]))[1] for k in ks)) for y in r["use"] if (ks := [k for k in mix["months"] if k[:4] == y and k <= f"{y}-{g['ytd_through'][5:]}"])}
        r["bas"] = [[b["code"], b["name"]] for b in index["bas"] if b["region"] == c and b.get("active") and not b.get("generation_only")]
        out["regions"][c] = r
    # the Lower 48, by the front page's own groups of EIA's sources
    group = {"nuclear": ["nuclear"], "wind": ["wind", "wind_with_battery"], "hydro": ["hydro"], "coal": ["coal"], "natural_gas": ["natural_gas"], "solar": ["solar", "solar_with_battery"], "storage": ["battery", "pumped_storage", "other_storage", "unknown_storage"]}
    hour = {}
    for var, s in gen.items():
        name = var.removeprefix("net_generation_").removesuffix("_mw")     # the total is net_generation_mw, so "mw"
        for t in H:
            if t in s:
                hour.setdefault(t, {})["total" if name == "mw" else name] = s[t]
    keys = {k for v in hour.values() for k in v}
    short = [k for ks in group.values() for k in ks if k not in keys]
    if "total" not in keys or short or len(hour) != len(H):
        raise Refuse(f"the Lower 48 is not whole in eia930_all_generation: sources missing {short}, hours {len(hour)} of {len(H)}")
    us = {s: [sum(hour[t].get(k) or 0 for k in ks) if t in hour else None for t in H] for s, ks in group.items()}
    us["other"] = [None if t not in hour or hour[t].get("total") is None else hour[t]["total"] - sum(us[s][i] for s in group) for i, t in enumerate(H)]
    if len(us_then) != 7:
        raise Refuse(f"the Lower 48 a year before: {len(us_then)} of 7 days held in eia930_daily_demand")
    out["us_ago"] = round(sum(us_then.values()) / 168)
    out["us"] = {s: pack(us[s]) for s in SRC}   # its use is the map's own line, in week.json
    tm = files.read("regions/trade_matrix.json")
    pairs = {}
    for x in tm["region_pairs"]:
        if x["year"] < 2019 or x["mean_mwh"] is None:
            continue
        a, b = (x["a_report_mwh"], x["hours_a"]), (x["b_report_mwh"], x["hours_b"])
        side = [v / n for v, n in (a, b) if v is not None and n]     # each side's own average over the hours it holds
        pairs.setdefault(f"{x['a']}-{x['b']}", {})[str(x["year"])] = [round(sum(side) / len(side)), x["months_held"], max(x["hours_a"] or 0, x["hours_b"] or 0), int(len(side) == 2 and abs(side[0] - side[1]) > max(300, max(abs(side[0]), abs(side[1])) / 3))]
    region_of = {b["code"]: b["region"] for b in index["bas"]}
    out["ago"] = year_ago(ago_rows, region_of, ago_days)
    # EIA-860M writes some operators' codes its own way
    out["closed"] = closed(tables, {**region_of, "NYIS": "NY", "ISNE": "NE", "MISO": "MIDW", "PJM": "MIDA", "CISO": "CAL"})
    out["pairs"], out["pairs_to"] = pairs, tm["upto"]
    return out


# ---- the last hour each input holds, the checks, and the run ----------------------------------------------------------------------
def page_ends(files):
    """The last hour held by each region's mix file (its demand) and forecast file (its actual): {file: hour}."""
    ends = {}
    for c in CODES:
        rel = f"regions/mix/{c.lower()}.json"
        h = files.read(rel)["hourly"]
        held = [i for i, v in enumerate(h["demand"]) if v is not None]
        if not held:
            raise Refuse(f"{rel} holds no hour of demand")
        ends[rel] = when(h["hours"]["start"]) + dt.timedelta(hours=held[-1])
        rel = f"predict/region-{c.lower()}.json"
        s = files.read(rel)["series"]["demand"]
        if s.get("held"):
            raise Refuse(f"{c}: demand is held ({s['held']}), so it is not shown")
        t, a = s["history_columns"].index("ts_utc"), s["history_columns"].index("actual")
        got = [x[t] for x in s["history"] if x[a] is not None]
        if not got:
            raise Refuse(f"{rel} holds no hour of demand")
        ends[rel] = when(max(got))
    return ends


def held_price_finds(docs):
    """Where a held grid's price could stand in the files: [file: what]. docs is {file name: parsed JSON}."""
    finds = []
    for name, d in docs.items():
        if name.endswith("home.json"):
            finds += [f"{name}: a year of prices for {g}" for g in d.get("years", {}) if g not in OPEN_GRIDS]
        elif "board" in name:
            rows = d["rows"].items() if isinstance(d["rows"], dict) else [(r["id"], r) for r in d["rows"]]
            finds += [f"{name}: row {i}" for i, r in rows if HELD_WORD.search(json.dumps([i, r.get("l"), r.get("a"), r.get("name"), r.get("where"), r.get("tg")]))]
            finds += [f"{name}: {k} holds {i}" for k in ("years", "watch") for i in d.get(k, []) if HELD_WORD.search(i)]
        elif name.endswith("front.json"):
            finds += [f"{name}: the index entry {k}" for k, v in d.get("index", {}).items() if HELD_WORD.search(json.dumps([v.get("what"), v.get("file"), v.get("figure")]))]
            finds += [f"{name}: hours below zero for {g}" for g in d.get("before", {}) if g not in OPEN_GRIDS]
    return finds


def check_week(stage):
    docs = {rel: json.loads((stage / rel).read_text(encoding="utf-8")) for rel in WEEK_SET}
    home, wk, front, yard, grid_, both = (docs[HOME], *(docs[f"design1001/{n}.json"] for n in ("week", "front", "yardstick", "grid", "both")))
    H, days = wk["hours"], wk["days"]
    faults = []
    if front["week"] != {"from": H[0], "to": H[-1]}:
        faults.append("front.json is of another week than week.json")
    if days["to"] != home["flows"]["hours"][-1][:10] or days["from"] != home["flows"]["hours"][0][:10]:
        faults.append("home.json is of another week than week.json")
    if grid_["days"] != days or (both["from"], both["to"]) != (days["from"], days["to"]) or yard["this_week"]["to"] > days["to"]:
        faults.append("grid.json, both.json or yardstick.json is of another week than week.json")
    if not any(w["to"][5:] == days["to"][5:] for w in yard["same_week"].values()):
        faults.append("yardstick.json holds no earlier year's count of these seven days")
    if any(v is None for v in wk["us_demand"]) or any(len(l["mw"]) != len(H) for l in wk["links"]):
        faults.append("week.json is not whole")
    for c in CODES:
        d = front["demand"].get(c)
        if not d or len(d) != len(H) or all(v is None for v in d):
            faults.append(f"front.json: {c}'s demand is not of the week's hours")
    faults += held_price_finds(docs)
    if faults:
        raise Refuse("; ".join(faults))


def check_board(stage):
    docs = {rel: json.loads((stage / rel).read_text(encoding="utf-8")) for rel in BOARD_SET}
    if faults := held_price_finds(docs):
        raise Refuse("; ".join(faults))


def node(args, cwd):
    exe = shutil.which("node")
    if not exe:
        raise Refuse("node is not on this machine's path")
    p = subprocess.run([exe, *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p.returncode != 0:
        name = next((pathlib.Path(x).name for x in args if x.endswith(".mjs") and "register" not in x), "node")
        said = [x for x in (p.stderr or p.stdout).strip().splitlines() if x.strip()]
        why = next((x for x in said if "Error" in x), said[-1] if said else "no output")
        raise Refuse(f"{name} exit {p.returncode}: {why.strip()[:400]}")
    return p.stdout


def put(stage, rel, doc, **kw):
    p = stage / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    if "indent" not in kw:
        kw["separators"] = (",", ":")
    p.write_text(json.dumps(doc, ensure_ascii=False, **kw) + "\n", encoding="utf-8", newline="\n")


def build_board(files, stage):
    board = files.read("board.json")
    hist = SITE / "public" / "board" / "s"

    def history(i):
        p = hist / f"{i}.json"
        if not p.exists():
            raise Refuse(f"missing input: {p}")
        return json.loads(p.read_text(encoding="utf-8"))
    doc, opened = board_all(board, history)
    put(stage, "design1001/board_all.json", doc, separators=(",", ":"))
    put(stage, "design1001/board_open.json", opened, separators=(",", ":"))
    check_board(stage)
    return f"the board of {board['built']}: {len(doc['rows'])} prices, held and left out {doc['grids']}"


def build_week(files, tables, stage, run_day, say=print, node_site=SITE):
    names = files.read("eia930_ba_names.json")["authorities"]
    region_of = {k.upper(): v.get("region_code") for k, v in names.items() if v.get("region_code")}
    inside = {k for k, v in region_of.items() if v == "CAL"}
    old_home = json.loads((DATA / HOME).read_text(encoding="utf-8"))            # the map and the places are drawn once and kept
    shown = DATA / "design1001/week.json"
    shown_to = dt.date.fromisoformat(json.loads(shown.read_text(encoding="utf-8"))["days"]["to"]) if shown.exists() else None
    floor = iso(dt.datetime(run_day.year, run_day.month, run_day.day, tzinfo=UTC) - dt.timedelta(days=75))
    rep = scan_interchange(table(tables, "eia930_all_interchange"), floor)
    dem = scan_series(table(tables, "eia930_all_demand"), "eia930:US48", floor).get("demand_mw", {})
    gen = scan_series(table(tables, "eia930_all_generation"), "eia930:US48", floor)
    if not rep or not dem or "net_generation_mw" not in gen:
        raise Refuse("eia930_all_interchange, eia930_all_demand or eia930_all_generation holds nothing of the last 75 days")
    ends = {"eia930_all_interchange": when(max(max(v) for v in rep.values())), "eia930_all_demand (the Lower 48)": when(max(dem)),
            "eia930_all_generation (the Lower 48)": when(max(gen["net_generation_mw"])), **page_ends(files)}
    tight = min(ends, key=ends.get)
    try:
        (first, last), newest, note = choose_week(run_day, ends[tight], shown_to)
    except Refuse as e:
        raise Refuse(f"{e} [the input that ends first: {tight}, at {iso(ends[tight])}]") from None
    if note:
        say(f"::notice::dm_design_pages: {note} [the input that ends first: {tight}]")
    # home.json: the seven UTC days; week.json: the same seven days on the Eastern clock
    utc = [iso(dt.datetime(first.year, first.month, first.day, tzinfo=UTC) + dt.timedelta(hours=i)) for i in range(168)]
    east = eastern_hours(first, last)
    span = sorted(set(utc) | set(east))
    links = region_links(rep, span, region_of)
    cut = lambda hours: {k: {**p, "mw": [p["mw"][span.index(h)] for h in hours]} for k, p in links.items()}   # noqa: E731
    built = dt.datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    src = dict(old_home["sources"])
    src["flows"] = {**src["flows"], "file": "warehouse/output/eia930_all_interchange.csv", "built": built}
    home = {"about": "The figures of chain 985's home page directions and of the front page that followed them. Written by warehouse/derived/design_pages.py; no figure is typed.",
            "built": built, "sources": src, "map": old_home["map"], "regions": old_home["regions"],
            "flows": {"hours": utc, "us_demand": [num(dem[h]) if h in dem else None for h in utc], "links": placed(cut(utc), old_home)},
            "day": newest_day(gen, dem), "years": price_years(files)}
    put(stage, HOME, home)
    us = [num(dem[h]) if h in dem else None for h in east]
    if any(v is None for v in us):
        raise Refuse(f"the Lower 48's demand is not held for {[h for h, v in zip(east, us) if v is None][:6]}")
    week = {"_about": "Written by warehouse/derived/design_pages.py from the tables eia930_all_interchange and eia930_all_demand, by the pair rule of the grid network (docs/methods/grid_network.md)",
            "days": {"from": str(first), "to": str(last)}, "network_built": built, "hours": east, "us_demand": us, "links": placed(cut(east), old_home)}
    put(stage, "design1001/week.json", week)
    # the daily tables, read once: the yardstick, the two sides, and the same seven days a year before
    ago_days = {(dt.datetime(first.year, first.month, first.day) + dt.timedelta(days=i)).replace(year=first.year - 1).strftime("%Y-%m-%d") for i in range(7)}
    us_days = {str(first + dt.timedelta(days=i - 364)) for i in range(7)}
    week_days = {str(first + dt.timedelta(days=i)) for i in range(7)}
    own_flow, some = scan_daily_interchange(table(tables, "eia930_daily_interchange"), inside, ago_days | week_days)
    own_load, us_then = scan_daily_demand(table(tables, "eia930_daily_demand"), inside, us_days)
    yard, gap = yardstick(own_flow, own_load, inside, region_of, first, last)
    if gap:
        # the count of an earlier week stays in the file under its own dates, so the pages, which ask for this week's by its last day, use none
        was = DATA / "design1001/yardstick.json"
        kept = json.loads(was.read_text(encoding="utf-8")).get("this_week") if was.exists() else None
        if not kept or kept.get("to") == str(last):
            raise Refuse(f"{gap}; and the file in place holds no earlier week's count to keep")
        yard["this_week"] = kept
        say(f"::notice::dm_design_pages: {gap}. yardstick.json keeps the count of the week to {kept['to']} under its own dates; the pages then give this week by the map's count and leave the comparison by California's own reports out")
    put(stage, "design1001/yardstick.json", yard, indent=1)
    put(stage, "design1001/both.json", both_sides(some, region_of, first, last), indent=1)
    put(stage, "design1001/grid.json", grid(files, tables, week, home, gen, us_then, some, ago_days), separators=(",", ":"))
    put(stage, "design1001/board.json", board_fourteen(files.read("board.json")))
    here = pathlib.Path(__file__).resolve().parent
    front = [str(here / "design_pages_front.mjs"), "--home", str(stage / HOME), "--week", str(stage / "design1001/week.json"), "--out", str(stage / "design1001/front.json")]
    if files.first:
        front += ["--main", str(files.first), "--predict", str(files.path("predict"))]
    node(front, ROOT)
    cov = ROOT / "warehouse" / "metadata" / "coverage.csv"
    if not cov.exists():
        raise Refuse(f"missing input: {cov}")
    node(["--import", "./scripts/tsx-register.mjs", str(here / "design_pages_count.mjs"), str(cov), str(stage / "design1001/count.json")], node_site)
    check_week(stage)
    return f"the week of {first} to {last} [the input that ends first: {tight}, at {iso(ends[tight])}]"


def replace(stage, rels, held_check=False, tables=None, say=print, data=DATA):
    """Put a whole set in place; with held_check, the old files come back if warehouse/held_public.py finds held data in the new."""
    keep = stage / "_before"
    for rel in rels:
        if not (stage / rel).exists():
            raise Refuse(f"{rel} was not built: nothing of its set is replaced")
    done = []
    try:
        for rel in rels:
            if (data / rel).exists():
                (keep / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(data / rel, keep / rel)
            (data / rel).parent.mkdir(parents=True, exist_ok=True)
            os.replace(stage / rel, data / rel)
            done.append(rel)
    except OSError as e:                                       # a file another program holds open: no half of a set stays
        for back in done:
            if (keep / back).exists():
                shutil.copyfile(keep / back, data / back)
        raise Refuse(f"{rel} could not be put in place ({type(e).__name__}: {e}); the {len(done)} already replaced were put back") from None
    if not held_check:
        return
    cmd = [sys.executable, str(ROOT / "warehouse" / "held_public.py"), "--only", ",".join(f"site/data/{r}" for r in rels)] + (["--tables", str(tables)] if tables else [])
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p.returncode != 0:
        for rel in rels:
            if (keep / rel).exists():
                shutil.copyfile(keep / rel, data / rel)
        raise Refuse(f"warehouse/held_public.py exit {p.returncode} on the new files, which were taken out again: {(p.stdout or p.stderr).strip().splitlines()[-1][:300] if (p.stdout or p.stderr).strip() else 'no output'}")
    say((p.stdout.strip().splitlines() or ["held_public: exit 0"])[-1])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tables", default=str(ROOT / "warehouse" / "output"))
    ap.add_argument("--data", default=None)
    ap.add_argument("--today", default=None)
    ap.add_argument("--stage", default=str(ROOT / "runs" / "design_pages_stage"))
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--held-check", action="store_true")
    ap.add_argument("--only", choices=["board", "week"], default=None, help="one set only (the daily run starts each as its own step)")
    ap.add_argument("--node-site", default=str(SITE), help="the site folder node counts the tables from (one with node_modules; a build by hand in a bare worktree)")
    a = ap.parse_args(argv)
    run_day = dt.date.fromisoformat(a.today) if a.today else dt.datetime.now(UTC).date()
    stage, files = pathlib.Path(a.stage), Files(DATA, a.data)
    if stage.exists():
        shutil.rmtree(stage)
    stage.mkdir(parents=True)
    failed = []
    for name, rels, build in (("the board", BOARD_SET, lambda: build_board(files, stage)), ("the week", WEEK_SET, lambda: build_week(files, a.tables, stage, run_day, node_site=a.node_site))):
        if a.only and a.only not in name:
            continue
        try:
            what = build()
            if not a.check:
                replace(stage, rels, a.held_check, a.tables)
            print(f"design_pages: {name} {'built and checked, nothing replaced' if a.check else 'replaced'}: {what}; {len(rels)} files", flush=True)
        except Refuse as e:
            failed.append(f"{name}: {e}")
        except (KeyError, IndexError, ValueError, TypeError, StopIteration, OSError) as e:      # an input of another shape than the builders know
            traceback.print_exc()
            failed.append(f"{name}: {type(e).__name__}: {e}")
    if failed:
        print("design_pages FAILED, the old files of each set named stay: " + " | ".join(failed))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
