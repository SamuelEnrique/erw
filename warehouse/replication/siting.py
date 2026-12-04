#!/usr/bin/env python3
"""Where can a large load go: the All grids tab's figures, computed a second time outside the site (session 712).

Energy Research Warehouse (ERW). docs/methods/siting.md, "The replication". Standard library only. For three hub and
zone rows and three ERCOT nodes, under each of the four profiles at its defaults, this computes every figure of the tab
from its sources and prints it beside the page's own:

    the live set, with the anon key only     ercot_4cp_intervals (the four peaks), interconnection_durations (the months
                                             to connect, session 718), eia930_demand_growth (demand growth), carbon_intensity_hourly
                                             (the carbon over the hours run), ercot_large_load_status (approved MW)
    the tab's own files, in the repository   the hourly hub and zone prices (site/data/datacenter: the history is not in
                                             the live set), the node basis, eGRID's subregions, EIA-861's utilities and
                                             the Commission's rate (site/data/siting, site/data/datacenter): tables held
                                             out of the live set for its size or their terms

    python warehouse/replication/siting.py --repo . [--page http://localhost:3000] [--tables DIR]

Session 735 (chain 062): with --tables, a folder holding the warehouse's own CSVs (node_basis_daily.csv and
eia930_subba_demand_hourly_<year>.csv, as warehouse/output or runs/archive_restore hold them), it also computes the node
list's basis spread (724) for the three nodes, and each named zone's demand growth (728), from the tables' rows. The
second card (734, site/data/findings/siting_flexible.json) is set beside the replication's own all-in figures at
HB_HUBAVG, flat and flexible.

SUPABASE_URL and SUPABASE_ANON_KEY are read from the environment (the anon key: what any reader of the site may use).
With --page, the page's addresses are read with the internal cookie (INTERNAL_COSTS_TOKEN in the environment: the tab is
in review) and each figure is set beside the page's data-raw; without it, the figures are printed alone. Exit 0 when every
figure set beside the page equals it (to 1e-9 relative), 1 when one differs or a read fails, 2 on bad input.
"""

import argparse
import calendar
import html
import json
import math
import os
import re
import sys
import urllib.parse
import urllib.request

ROWS = ["ercot:HB_HUBAVG", "caiso:TH_SP15_GEN-APND", "nyiso:N.Y.C."]
NODES = 3
NODE_HUB = "HB_HUBAVG"
NEAR, NODE_NEAR = 0.95, 0.9
PROFILES = {
    "datacenter": {"lf": 0.9, "curtail": "none", "strike": None},
    "flexible": {"lf": 0.9, "curtail": "peaks_strike", "strike": 1000},
    "electrolyzer": {"lf": 0.55, "curtail": "below_strike", "strike": None},
    "industry": {"lf": 0.8, "curtail": "interruptible", "strike": None},
}
NO_CAPACITY = {"ercot", "caiso", "spp"}


def js_round(x):
    """JavaScript's Math.round (half up), not Python's (half to even)."""
    return math.floor(x + 0.5)


# ---------------------------------------------------------------------------------------------------------------------
# the hours, as lib/datacenter.ts counts them (standard time, every day 24)
# ---------------------------------------------------------------------------------------------------------------------

def leap(y):
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def month_starts(y):
    out = [0]
    for m in range(12):
        out.append(out[-1] + 24 * calendar.monthrange(y, m + 1)[1])
    return out


def expand(f, region, buy):
    out = [None] * f["hours"]
    s = f["regions"].get(region, {}).get(buy)
    if s:
        for i, v in enumerate(s["v"]):
            out[s["s"] + i] = v
    return out


def months_of_year(y, p, w):
    st, out = month_starts(y), []
    for m in range(12):
        r = {"m": f"{y}-{m + 1:02d}", "due": st[m + 1] - st[m], "held": 0, "flat": 0.0, "cost": 0.0, "energy": 0.0, "down": 0}
        for i in range(st[m], st[m + 1]):
            v = p[i]
            if v is None:
                continue
            r["held"] += 1
            r["flat"] += v
            r["cost"] += v * w[i]
            r["energy"] += w[i]
            if w[i] == 0:
                r["down"] += 1
        r["complete"] = r["held"] >= NEAR * r["due"]
        if r["held"]:
            out.append(r)
    return out


def consecutive(files):
    by = {f["year"]: f for f in files}
    ys = sorted(by)
    return [by.get(y, {"year": y, "hours": 8784 if leap(y) else 8760, "regions": {}}) for y in range(ys[0], ys[-1] + 1)] if ys else []


def prev(m, k):
    y, mo = int(m[:4]), int(m[5:7]) - k
    while mo <= 0:
        y, mo = y - 1, mo + 12
    return f"{y}-{mo:02d}"


def last_twelve(ms):
    by = {r["m"]: r for r in ms}
    for r in reversed(ms):
        if not r["complete"]:
            continue
        tw = [by.get(prev(r["m"], k)) for k in range(12)]
        if all(t and t["complete"] for t in tw):
            return list(reversed(tw))
    return None


def flat_twelve(files, region, buy):
    ms = []
    for f in consecutive(files):
        p = expand(f, region, buy)
        ms += months_of_year(f["year"], p, [0 if v is None else 1 for v in p])
    l12 = last_twelve(ms)
    if not l12:
        return None
    held = sum(r["held"] for r in l12)
    return {"per": sum(r["flat"] for r in l12) / held, "from": l12[0]["m"], "to": l12[11]["m"], "months": [r["m"] for r in l12]}


def hour_of(ts, behind):
    """The year and hour, in standard time, of an instant: app/cost-of-power/model.ts's steps."""
    y, mo, d = int(ts[:4]), int(ts[5:7]), int(ts[8:10])
    h, mi = int(ts[11:13]), int(ts[14:16])
    import datetime as dt
    t = dt.datetime(y, mo, d, h, mi, tzinfo=dt.timezone.utc) - dt.timedelta(hours=behind)
    return t.year, int((t - dt.datetime(t.year, 1, 1, tzinfo=dt.timezone.utc)).total_seconds() // 3600)


def rule_weight(curtail, v, peak, strike, at_or_below):
    if v is None:
        return 0
    if curtail == "peaks_strike":
        return 0 if peak or (strike is not None and v >= strike) else 1
    if curtail == "below_strike":
        if strike is None:
            return 1
        return 1 if (v <= strike if at_or_below else v < strike) else 0
    return 1


def profile_twelve(files, region, prof, behind, cp, grid):
    flat = flat_twelve(files, region, "da")
    if not flat:
        return None
    p = PROFILES[prof]
    y0, y1 = int(flat["from"][:4]), int(flat["to"][:4])
    years = []
    for f in sorted((f for f in files if y0 <= f["year"] <= y1), key=lambda f: f["year"]):
        pr, st = expand(f, region, "da"), month_starts(f["year"])
        win = [False] * len(pr)
        for m in range(12):
            lab = f"{f['year']}-{m + 1:02d}"
            if flat["from"] <= lab <= flat["to"]:
                for i in range(st[m], st[m + 1]):
                    win[i] = pr[i] is not None
        years.append((f, pr, win))
    prices = [v for _, pr, win in years for i, v in enumerate(pr) if win[i]]
    strike, at_or_below = p["strike"], False
    if p["curtail"] == "below_strike" and strike is None:
        strike = sorted(prices)[min(len(prices), max(1, js_round(p["lf"] * len(prices)))) - 1]
        at_or_below = True
    peaks = {}
    if p["curtail"] == "peaks_strike" and grid == "ercot":
        for sm in cp["summers"]:
            for iv in sm["intervals"]:
                y, i = hour_of(iv["ts"], behind)
                peaks.setdefault(y, set()).add(i)
    run = lost = held = 0
    cost = 0.0
    weights = []
    for f, pr, win in years:
        w = [rule_weight(p["curtail"], v, i in peaks.get(f["year"], ()), strike, at_or_below) for i, v in enumerate(pr)]
        weights.append((f["year"], w, win))
        for r in months_of_year(f["year"], pr, w):
            if flat["from"] <= r["m"] <= flat["to"]:
                held += r["held"]
                lost += r["down"]
                run += r["energy"]
                cost += r["cost"]
    return {"per": cost / run if run else None, "run": run, "lost": lost, "held": held, "strike": strike, "at_or_below": at_or_below, "weights": weights, "flat": flat}


# ---------------------------------------------------------------------------------------------------------------------
# the reads
# ---------------------------------------------------------------------------------------------------------------------

LIVE_REQUESTS = [0]   # session 1020: every request to the live set, counted (a chain session's ceiling is in requests)


def rest(base, key, table, params):
    q = urllib.parse.urlencode(params)
    out, start = [], 0
    while True:
        req = urllib.request.Request(f"{base}/{table}?{q}", headers={"apikey": key, "Authorization": f"Bearer {key}", "Range": f"{start}-{start + 999}"})
        LIVE_REQUESTS[0] += 1
        with urllib.request.urlopen(req, timeout=120) as r:
            page = json.load(r)
        out += page
        if len(page) < 1000:
            return out
        start += 1000


def read_json(repo, *p):
    with open(os.path.join(repo, "site", "data", *p), encoding="utf-8") as f:
        return json.load(f)


def page_keys(base, token, path):
    req = urllib.request.Request(f"{base}/internal/unlock", data=urllib.parse.urlencode({"token": token}).encode(), method="POST",
                                 headers={"Content-Type": "application/x-www-form-urlencoded", "Origin": base, "User-Agent": "erw-replication"})
    opener = urllib.request.build_opener(NoRedirect)
    try:
        r = opener.open(req, timeout=60)
        cookies = r.headers.get_all("Set-Cookie") or []
    except urllib.error.HTTPError as e:
        cookies = e.headers.get_all("Set-Cookie") or []
    cookie = "; ".join(c.split(";")[0] for c in cookies)
    with urllib.request.urlopen(urllib.request.Request(f"{base}{path}", headers={"Cookie": cookie, "User-Agent": "erw-replication"}), timeout=300) as r:
        text = r.read().decode("utf-8")
    return {html.unescape(k): float(v) for k, v in re.findall(r'data-check="([^"]*)" data-raw="([^"]*)"', text)}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


# ---------------------------------------------------------------------------------------------------------------------
# the figures
# ---------------------------------------------------------------------------------------------------------------------

def pkey(prof):
    p = PROFILES[prof]
    lf = ("%g" % p["lf"])
    return f"profile={prof}&lf={lf}&strike={'row' if p['strike'] is None else p['strike']}"


def table_rows(path):
    """A warehouse CSV's rows as dicts, its '#' header skipped (standard library only)."""
    import csv
    with open(path, encoding="utf-8", newline="") as f:
        yield from csv.DictReader(line for line in f if not line.startswith("#"))


def quantile(xs, q):
    """The linear-interpolation quantile pandas uses by default."""
    xs = sorted(xs)
    pos = (len(xs) - 1) * q
    lo = math.floor(pos)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (pos - lo)


SUBBA_ROW = {"nyiso:N.Y.C.": "NYIS:ZONJ", "nyiso:NORTH": "NYIS:ZOND", "isone:.Z.SEMASS": "ISNE:4006"}


def reserve_figures(repo, rows):
    """Session 1027: ERCOT's summer reserve margin at the peak load hour (rows of ts_utc and value), the first summer after
    headroom.json's build day, for the hub table's ERCOT rows (the node list has no headroom column). None held: none."""
    as_of = (read_json(repo, "siting", "headroom.json").get("reserve") or {}).get("as_of")
    nxt = sorted((r for r in rows if as_of and r["ts_utc"][:10] > as_of and r["value"] not in ("", None)), key=lambda r: r["ts_utc"])
    # session 1042 (chain 072): rounded to six decimals, as the builder writes it (siting_page.reserve_margins); unrounded,
    # the comparison failed on a difference below a millionth
    return {f"allgrids|reservemargin|{rid}": round(float(nxt[0]["value"]), 6) for rid in ROWS if rid.startswith("ercot:")} if nxt else {}


PANEL_NODE = "7RNCHSLR_ALL"   # session 1048: the node whose panel the replication reads (check-values reads it too)


def project_figures(places_rows, project_rows, node=PANEL_NODE):
    """Session 1048 (chain 072): the transmission project phases of the node's county by ERCOT's status, counted a
    second time from the two tables' rows: the node's county from ercot_node_places, a phase counted once when either
    end's county is that county (case aside). A node the table does not place: none."""
    county = next((r["x_county"] for r in places_rows if r["entity_id"] == f"ercot_node:{node}" and r.get("x_county")), None)
    if not county:
        return {}
    n = {"future": 0, "planned": 0, "completed": 0}
    for r in project_rows:
        if county.upper() in ((r.get("x_county_start") or "").upper(), (r.get("x_county_end") or "").upper()) and r["status"] in n:
            n[r["status"]] += 1
    return {f"allgrids|nodeprojects|ercot:{node}|{k}": float(v) for k, v in n.items()}


def planned_figures(places_rows, planned_rows, vintage, node=PANEL_NODE):
    """Session 1069 (chain 073): ERCOT's planned generators in the node's county, nameplate MW by EIA's status, due in
    the twelve months after the vintage month ("YYYY-MM"), counted a second time from the two tables' rows (state TX,
    balancing authority ERCO), each rounded to one decimal as the tab's file writes it. A node not placed: none."""
    county = next((r["x_county"] for r in places_rows if r["entity_id"] == f"ercot_node:{node}" and r.get("x_county")), None)
    if not county:
        return {}
    y, m = int(vintage[:4]), int(vintage[5:7])
    first = f"{y + (m // 12)}-{m % 12 + 1:02d}"
    last = f"{y + 1}-{m:02d}"
    mw = {"construction": 0.0, "approved": 0.0, "other": 0.0}
    for r in planned_rows:
        if r.get("state") != "TX" or r.get("balancing_authority") != "ERCO" or (r.get("county") or "").upper() != county.upper():
            continue
        if not first <= (r.get("planned_operation_date") or "")[:7] <= last:
            continue
        st = r.get("eia_status")
        k = "construction" if st in ("U", "V", "TS") else "approved" if st == "T" else "other"
        mw[k] += float(r["nameplate_mw"]) if r.get("nameplate_mw") not in ("", None) else 0.0
    return {f"allgrids|nodeplanned|ercot:{node}|{k}": round(v, 1) for k, v in mw.items()}


SIGNED_OF = {"ercot": "ercot", "caiso": "caiso", "nyiso": "nyiso"}   # the replication's rows' grids, Berkeley Lab's names


def signed_figures(rows, row_ids=None):
    """Session 2923 (chain 153): each row's grid's MW with a signed interconnection agreement and no operation date, from
    interconnection_agreements_by_grid's rows (the grid's own entity, its newest ts_utc), rounded to one decimal as the
    tab's file writes it."""
    rows = [r for r in rows if r["variable"] == "mw_signed" and r["entity"].count(":") == 1]
    at = max((r["ts_utc"] for r in rows), default=None)
    by = {r["entity"].split(":")[1]: float(r["value"]) for r in rows if r["ts_utc"] == at and r["value"] not in ("", None)}
    out = {}
    for rid in row_ids or ROWS:
        g = SIGNED_OF.get(rid.split(":")[0])
        if g in by:
            out[f"allgrids|signed|{rid}"] = round(by[g], 1)
    return out


def wires_figures(delivery_rows, utility, row_ids=("ercot:HB_HOUSTON",)):
    """Session 2923: a county row's delivery-only company's industrial delivery revenue per MWh, from
    eia861_delivery_only's rows (the newest year, the company the tab's file names among the county's utilities)."""
    out = {}
    for rid in row_ids:
        cu = (utility.get("county") or {}).get(rid) or {}
        nums = {u["number"] for u in cu.get("utilities", [])}
        rows = [r for r in delivery_rows if r.get("x_utility_number") in nums and r.get("x_state") == cu.get("state") and r.get("x_ba_code") == cu.get("ba")
                and r["variable"] in ("industrial_sales", "industrial_revenue") and r["value"] not in ("", None)]
        if not rows:
            continue
        y = max(r["ts_utc"][:4] for r in rows)
        by = {}
        for r in rows:
            if r["ts_utc"][:4] == y:
                by.setdefault(r["x_utility_number"], {})[r["variable"]] = by.get(r["x_utility_number"], {}).get(r["variable"], 0.0) + float(r["value"])
        best = sorted(((v["industrial_sales"], n) for n, v in by.items() if v.get("industrial_sales", 0) > 0 and v.get("industrial_revenue", 0) > 0), key=lambda t: (-t[0], t[1]))
        if best:
            n = best[0][1]
            out[f"allgrids|wiresrev|{rid}"] = by[n]["industrial_revenue"] / by[n]["industrial_sales"]
    return out


QUEUE_GRIDS = ("ercot", "caiso")   # the replication's rows' grids whose queues are public (nyiso's is held)


def queue_figures(rows, row_ids=None):
    """Session 2958 (chain 157): each row's grid's active queue MW at its snapshot, summed again from
    iso_queue_snapshot_summary's fuel rows, rounded to one decimal as the tab's file writes it."""
    by = {}
    for r in rows:
        if r["variable"] == "active_mw" and r["entity"].count(":") == 2 and r["value"] not in ("", None):
            by[r["x_grid"]] = by.get(r["x_grid"], 0.0) + float(r["value"])
    return {f"allgrids|queue|{rid}": round(by[rid.split(":")[0]], 1) for rid in (row_ids or ROWS) if rid.split(":")[0] in QUEUE_GRIDS and rid.split(":")[0] in by}


def table_figures(repo, tables, chosen):
    """Session 735: the node spread and the zone growth from the warehouse's own tables (--tables)."""
    out = {}
    lp, tp = os.path.join(tables, "ercot_node_places.csv"), os.path.join(tables, "ercot_transmission_projects.csv")
    if os.path.exists(lp) and os.path.exists(tp):   # session 1048
        out.update(project_figures(list(table_rows(lp)), list(table_rows(tp))))
    gp = os.path.join(tables, "eia860m_planned_generators.csv")
    if os.path.exists(lp) and os.path.exists(gp):   # session 1069: the vintage the tab's file names
        vintage = (read_json(repo, "siting", "nodes.json").get("planned") or {}).get("vintage")
        if vintage:
            out.update(planned_figures(list(table_rows(lp)), list(table_rows(gp)), vintage))
    # session 2923: generation with a signed agreement, and Harris County's wires company, from the tables' own CSVs
    sp = os.path.join(tables, "interconnection_agreements_by_grid.csv")
    if os.path.exists(sp):
        out.update(signed_figures(list(table_rows(sp))))
    qp = os.path.join(tables, "iso_queue_snapshot_summary.csv")
    if os.path.exists(qp):
        out.update(queue_figures(list(table_rows(qp))))
    dp = os.path.join(tables, "eia861_delivery_only.csv")
    if os.path.exists(dp):
        out.update(wires_figures(list(table_rows(dp)), read_json(repo, "siting", "utility.json")))
    # session 1027: ERCOT's reserve margin from the table's own CSV, where the live set does not hold it yet
    rpath = os.path.join(tables, "ercot_cdr_reserve_margins.csv")
    if os.path.exists(rpath):
        out.update(reserve_figures(repo, [r for r in table_rows(rpath) if r["entity"] == "ercot_cdr:summer:peak_load" and r["variable"] == "reserve_margin"]))
    nodes = read_json(repo, "siting", "nodes.json")
    want = {f"ercot:{n}" for n in chosen}
    days, swing, store, monthly = {}, {}, {}, {}
    for r in table_rows(os.path.join(tables, "node_basis_daily.csv")):
        # session 781: every storage node's swing, for the third card (siting_battery_swing)
        if r["variable"] == "dam_spread_4h" and r.get("x_class") == "storage" and nodes["pct_from"] <= r["ts_utc"][:7] <= nodes["pct_to"] and r["value"] not in ("", None):
            store.setdefault(r["entity"], []).append(float(r["value"]))
        if r["entity"] in want and nodes["pct_from"] <= r["ts_utc"][:7] <= nodes["pct_to"] and r["value"] not in ("", None):
            if r["variable"] == "dam_basis":
                days.setdefault(r["entity"], []).append(float(r["value"]))
            elif r["variable"] == "dam_spread_4h":
                swing.setdefault(r["entity"], []).append(float(r["value"]))
    # session 799 (chain 065): each month's mean daily basis of the first two nodes, and B less A, as 794's panel draws them
    for r in table_rows(os.path.join(tables, "node_basis_daily.csv")) if len(chosen) >= 2 else []:
        if r["variable"] == "dam_basis" and r["entity"] in (f"ercot:{chosen[0]}", f"ercot:{chosen[1]}") and r["value"] not in ("", None):
            monthly.setdefault((r["entity"], r["ts_utc"][:7]), []).append(float(r["value"]))
    for (e, m), xs in monthly.items():
        out[f"allgrids|nodemonth|{e}|{m}"] = round(sum(xs) / len(xs), 4)
    if len(chosen) >= 2:
        a, b = f"ercot:{chosen[0]}", f"ercot:{chosen[1]}"
        if a in days and b in days:
            sp = lambda e: round(quantile(days[e], 0.9), 4) - round(quantile(days[e], 0.1), 4)
            out[f"allgrids|nodediff|{a}|{b}|spread"] = sp(b) - sp(a)
    # session 746: the intraday swing's mean, rounded as the tab's file writes it
    for e, xs in swing.items():
        out[f"allgrids|nodeswing|{e}"] = round(sum(xs) / len(xs), 4)
    # session 781: the third card: storage nodes holding 90 percent of the most days any node holds, their mean swing
    if store:
        held = max(n["swing"][3] for n in nodes["nodes"] if n.get("swing"))
        means = sorted(round(sum(xs) / len(xs), 4) for xs in store.values() if len(xs) >= 0.9 * held)
        k = len(means)
        out["card|siting_battery_swing|nodes"] = float(k)
        out["card|siting_battery_swing|widest"] = means[-1]
        out["card|siting_battery_swing|narrowest"] = means[0]
        out["card|siting_battery_swing|median"] = means[(k - 1) // 2] if k % 2 else (means[k // 2 - 1] + means[k // 2]) / 2
    for e, xs in days.items():
        # the tab's file rounds each percentile to four decimals; the list draws the 90th less the 10th
        out[f"allgrids|nodespread|{e}"] = round(quantile(xs, 0.9), 4) - round(quantile(xs, 0.1), 4)
    yrs = sorted(int(n[len("eia930_subba_demand_hourly_"):-4]) for n in os.listdir(tables)
                 if n.startswith("eia930_subba_demand_hourly_") and n[len("eia930_subba_demand_hourly_"):-4].isdigit())
    if len(yrs) >= 2:
        means = {}
        for y in yrs[-2:]:
            s = {}
            for r in table_rows(os.path.join(tables, f"eia930_subba_demand_hourly_{y}.csv")):
                sub = r["entity"].split(":", 1)[1] if r["entity"].startswith("eia930_subba:") else None
                if sub in SUBBA_ROW.values() and r["variable"] == "demand_mw" and r["value"] not in ("", None):
                    a = s.setdefault(sub, [0.0, 0])
                    a[0] += float(r["value"])
                    a[1] += 1
            means[y] = {k: v[0] / v[1] for k, v in s.items() if v[1]}
        p, y = yrs[-2], yrs[-1]
        for row, sub in SUBBA_ROW.items():
            if sub in means[y] and sub in means[p]:
                out[f"allgrids|zonegrowth|{row}"] = round(100 * (means[y][sub] / means[p][sub] - 1), 4)
    return out


def figures(repo, base, key):
    index = read_json(repo, "datacenter", "index.json")
    nodes = read_json(repo, "siting", "nodes.json")
    carbon = read_json(repo, "siting", "carbon.json")
    utility = read_json(repo, "siting", "utility.json")
    delivery = read_json(repo, "datacenter", "texas_delivery.json")
    years = {}

    def files(grid):
        if grid not in years:
            years[grid] = [read_json(repo, "datacenter", f"{grid}_{y}.json") for y in index["grids"][grid]["years"]]
        return years[grid]
    # the live set, the anon key
    cp_rows = rest(base, key, "series", {"select": "ts_utc,value", "table_name": "eq.ercot_4cp_intervals", "entity": "eq.ercot:system", "variable": "eq.cp4_load_mw", "order": "ts_utc"})
    summers = {}
    for r in cp_rows:
        summers.setdefault(int(r["ts_utc"][:4]), []).append({"ts": r["ts_utc"][:19] + "Z"})
    cp = {"summers": [{"year": y, "intervals": v} for y, v in sorted(summers.items())]}
    rates = sorted((r for r in delivery["matrix"] if r["quantity"] == "postage_stamp_rate" and r["status"] == "approved" and r["matrix"] != "B"), key=lambda r: r["year"])
    rate = rates[-1]["value"]
    out = {}
    held_nodes = [n for n in sorted(nodes["nodes"], key=lambda n: n["id"]) if n.get("dam_basis")][:40]

    def node_energy(hub, n):
        s = days = due = 0
        for m in hub["months"]:
            due += calendar.monthrange(int(m[:4]), int(m[5:7]))[1]
            b = n.get("dam_basis", {}).get(m)
            if b:
                s += b[0] * b[1]
                days += b[1]
        return (s / days, days, due) if days >= NODE_NEAR * due else None
    hub_flat = flat_twelve(files("ercot"), NODE_HUB, "da")
    chosen = [n for n in held_nodes if node_energy(hub_flat, n)][:NODES]
    for prof in PROFILES:
        k = pkey(prof)
        for rid in ROWS + [f"ercot:{n['id']}" for n in chosen]:
            grid, region = rid.split(":", 1)
            if grid not in index["grids"]:   # a grid held for a license (index.json's blank): no price of it is in the files
                continue
            node = grid == "ercot" and not region.startswith(("HB_", "LZ_"))
            behind = index["grids"][grid]["std_hours_behind_utc"]
            reg = NODE_HUB if node else region
            t = profile_twelve(files(grid), reg, prof, behind, cp, grid)
            basis = None
            if node:
                ne = node_energy(t["flat"], next(n for n in nodes["nodes"] if n["id"] == region))
                basis = ne[0]
                out[f"allgrids|basis|{rid}"] = basis
            energy = (t["per"] if prof != "datacenter" else t["flat"]["per"]) + (basis or 0)
            out[f"allgrids|energy|{rid}|da" + ("" if prof == "datacenter" else f"|{k}")] = energy
            if prof != "datacenter":
                out[f"allgrids|lost|{rid}|{k}"] = t["lost"]
            if grid == "ercot":
                summer = [s for s in cp["summers"] if len(s["intervals"]) == 4][-1]
                hours = t["run"] * 8760 / t["held"]
                by = {f["year"]: f for f in files("ercot")}

                def at(ts, curtail):
                    y, i = hour_of(ts, behind)
                    v = expand(by[y], reg, "da")[i] if y in by else None
                    if v is None:
                        return None
                    return rule_weight(curtail, v, True, t["strike"] if curtail == PROFILES[prof]["curtail"] else None, t["at_or_below"])
                own = [at(iv["ts"], PROFILES[prof]["curtail"]) for iv in summer["intervals"]]
                share = sum(own) / 4 if None not in own else None
                tx = rate * 1000 * share / hours if share is not None else None
                if not node:
                    out[f"allgrids|tx|{rid}|{k}"] = tx
                    out[f"allgrids|tx|{rid}|firm|{k}"] = rate * 1000 / hours
                if tx is not None:
                    out[f"allgrids|allin|{rid}|{k}"] = energy + tx
            if prof == "electrolyzer" and not node:
                out.setdefault("_carbonh", []).append((rid, grid, t))
    # the grid-level figures of the three rows
    # session 718: the months to connect from the data machine's interconnection_durations (in the live set), as the
    # tab's file is built since that session: each request's months to one decimal, the newest three whole years
    dur = rest(base, key, "entities", {"select": "extra", "table_name": "eq.interconnection_durations"})
    years = [int(e["extra"]["operation_year"]) for e in dur if (e.get("extra") or {}).get("operation_year")]
    last = max(years)
    names = {"ercot": "ercot", "caiso": "caiso", "nyiso": "nyiso"}
    for rid in ROWS:
        grid = rid.split(":")[0]
        months = sorted(float(e["extra"]["months_to_operation"]) for e in dur
                        if (e.get("extra") or {}).get("grid", "").lower() == names[grid] and e["extra"].get("operation_year")
                        and last - 2 <= int(e["extra"]["operation_year"]) <= last and e["extra"].get("months_to_operation") not in (None, ""))
        if len(months) >= 5:
            n = len(months)
            # the tab's file writes the median to two decimals (warehouse/derived/siting_page.py, connect_from_durations)
            out[f"allgrids|connect|{rid}"] = round(months[n // 2] if n % 2 else (months[n // 2 - 1] + months[n // 2]) / 2, 2)
    for rid in ROWS:
        grid = rid.split(":")[0]
        sub = {"ercot": "ERCT", "caiso": "CAMX", "nyiso": "NYCW"}[grid]
        a = carbon["areas"][sub]
        out[f"allgrids|carbon|{rid}"] = a["co2_tons"] * 2000 / a["gen_mwh"] * 0.45359237
        # session 718: a row whose name is a place reads its county's largest seller inside the grid; else the state's
        cu = (utility.get("county") or {}).get(rid)
        u = cu["top"] if cu else utility["by"][{"ercot": "TX|ERCO", "caiso": "CA|CISO", "nyiso": "NY|NYIS"}[grid]]
        if u:
            out[f"allgrids|utilrev|{rid}"] = u["revenue_usd"] / u["sales_mwh"]
    # the carbon over the electrolyzer's hours, from the live set's hourly intensity
    for rid, grid, t in out.pop("_carbonh", []):
        ba = {"ercot": "ERCO", "caiso": "CISO", "nyiso": "NYIS"}[grid]
        rows = rest(base, key, "series", {"select": "ts_utc,value", "table_name": "eq.carbon_intensity_hourly", "entity": f"eq.eia930:{ba}", "variable": "eq.intensity_demand",
                                          "ts_utc": f"gte.{t['flat']['from']}-01", "order": "ts_utc"})
        behind = index["grids"][grid]["std_hours_behind_utc"]
        hourly = {}
        for r in rows:
            y, i = hour_of(r["ts_utc"][:19], behind)
            hourly[(y, i)] = round(float(r["value"]), 1)
        s = e = hours = of = 0
        for y, w, win in t["weights"]:
            for i, wi in enumerate(w):
                if not win[i] or wi <= 0:
                    continue
                of += 1
                v = hourly.get((y, i))
                if v is None:
                    continue
                s += v * wi
                e += wi
                hours += 1
        if of and hours >= 0.9 * of and e:
            out[f"allgrids|carbonh|{rid}|{pkey('electrolyzer')}"] = s / e
    # session 735: the second card's HB_HUBAVG figures, the replication's own all-in, flat and flexible
    out["card|siting_flexible|hub_flat"] = out.get(f"allgrids|allin|ercot:HB_HUBAVG|{pkey('datacenter')}")
    out["card|siting_flexible|hub_flex"] = out.get(f"allgrids|allin|ercot:HB_HUBAVG|{pkey('flexible')}")
    # session 1027: ERCOT's planning reserve margin, its first summer after the tab file's build day, from the live set
    if (read_json(repo, "siting", "headroom.json").get("reserve") or {}).get("as_of"):
        out.update(reserve_figures(repo, rest(base, key, "series", {"select": "ts_utc,value", "table_name": "eq.ercot_cdr_reserve_margins",
                                                                     "entity": "eq.ercot_cdr:summer:peak_load", "variable": "eq.reserve_margin", "order": "ts_utc"})))
    out["_chosen"] = [n["id"] for n in chosen]
    return out


PAGES = ["/cost-of-power?view=allgrids", "/cost-of-power?view=allgrids&a=ercot%3A7RNCHSLR_ALL&b=ercot%3AA4_DGR1_RN", "/cost-of-power?view=allgrids&profile=flexible", "/cost-of-power?view=allgrids&profile=electrolyzer",
         "/cost-of-power?view=allgrids&profile=industry", "/cost-of-power?view=allgrids&rows=nodes", "/cost-of-power?view=allgrids&rows=nodes&profile=flexible",
         "/cost-of-power?view=allgrids&rows=nodes&profile=electrolyzer", "/cost-of-power?view=allgrids&rows=nodes&profile=industry",
         # session 1048: a placed node's panel (its county's transmission projects)
         "/cost-of-power?view=allgrids&rows=nodes&node=ercot%3A" + PANEL_NODE]


def main(argv=None):
    ap = argparse.ArgumentParser(description="The All grids tab's figures, a second time")
    ap.add_argument("--repo", default=".", help="the repository's checkout (its site/data files)")
    ap.add_argument("--page", help="a build of the site to set the figures beside (e.g. http://localhost:3000)")
    ap.add_argument("--tables", help="session 735: a folder of the warehouse's CSVs (node_basis_daily, eia930_subba_demand_hourly_<year>)")
    a = ap.parse_args(argv)
    url, key = os.environ.get("SUPABASE_URL", "").rstrip("/"), os.environ.get("SUPABASE_ANON_KEY", "")
    if not url or not key:
        print("SUPABASE_URL and SUPABASE_ANON_KEY are needed (the anon key)", file=sys.stderr)
        return 2
    base = url if url.endswith("/rest/v1") else f"{url}/rest/v1"
    try:
        got = figures(a.repo, base, key)
        chosen = got.pop("_chosen", [])
        if a.tables:
            got.update(table_figures(a.repo, a.tables, chosen))
    except Exception as e:
        print(f"FAILED: {type(e).__name__}: {e}", file=sys.stderr)
        return 1
    page = {}
    if a.page:
        token = os.environ.get("INTERNAL_COSTS_TOKEN", "")
        for p in PAGES:
            page.update(page_keys(a.page.rstrip("/"), token, p))
    # session 735: the second card's figures, from its file
    try:
        card = read_json(a.repo, "findings", "siting_flexible.json")["numbers"]
        page["card|siting_flexible|hub_flat"], page["card|siting_flexible|hub_flex"] = card["hub_flat"], card["hub_flex"]
    except (OSError, KeyError):
        pass
    try:   # session 781: the third card's figures, from its file
        b = read_json(a.repo, "findings", "siting_battery_swing.json")["numbers"]
        page.update({"card|siting_battery_swing|nodes": float(b["nodes"]), "card|siting_battery_swing|widest": b["widest"],
                     "card|siting_battery_swing|narrowest": b["narrowest"], "card|siting_battery_swing|median": b["median"]})
    except (OSError, KeyError):
        pass
    bad = 0
    print(f"{'key':<100} {'replication':>16} {'page':>16}  equal")
    for k, v in sorted(got.items()):
        pv = page.get(k)
        if v is None:
            eq = "no figure" if pv is None else "NO"
        elif pv is None:
            eq = "not on the page" if a.page else ""
        else:
            eq = "yes" if math.isclose(v, pv, rel_tol=1e-9, abs_tol=1e-9) else "NO"
        bad += eq == "NO"
        print(f"{k:<100} {'' if v is None else f'{v:.6f}':>16} {'' if pv is None else f'{pv:.6f}':>16}  {eq}")
    n = sum(1 for k in got if k in page)
    print(f"{len(got)} figures computed; {n} set beside the page; {bad} differ")
    print(f"{LIVE_REQUESTS[0]} requests to the live set")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
