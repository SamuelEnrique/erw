"""Chain 920, Part AM, route 2: the headline figures of q721 to q740 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAM.json).

Written from questions_am.md and the tables' shapes and parts (runs/c920/shapes_am1.txt and shapes_am2.txt, read after the
questions were committed) before route 1's code (runs/c920/body_am.py) was written, as rounds Y19 to Y36 asked:
- Each figure is defined on its own; every series is matched to the header's own name for it; no total row is summed with its parts.
- A superlative is taken over the whole table; part of a year is set only against the same part of other years.
- Every part column of a table was listed whole before a figure was defined, and the months each year holds before a span of years.
- Since round Y32: a count that leaves out rows without a year, a place or a cost says how many it leaves out.
- Since round Y33: a gap in dollars across years is also given as a ratio.
- Since round Y34: a rise in what a fleet does is set beside how much the fleet grew.
- Since Part AK's landing row: no answer row whose figures equal a held table's.
Refused as asked, by name, where the table does not hold what the question asks:
- q731 and q732: the backtest tables hold the ERW's forecasts and their bands only, not what happened, so no error is measured.
Answered in part:
- q721: a share of demand is held for the seven ISO grids only; elsewhere the net imports in MWh. December 2025 is thin for every
  balancing area, so last December is December 2024, set against July 2025.
- q724: the regions' weather is weighted by the station weights of noaa_region_stations (the table that places each station).
- q728: the table holds the share of capacity out and the count of long outages, not the capacity out in long outages.
- q729: the table does not mark a restart; a grid's capacity change and its reactors' rises in rating are given.
- q736: a hybrid's capacity is not split between its parts; hybrids are counted apart.
- q739: the short form gives each small utility's revenue and sales for all its customers, not homes alone.
- q740: the utilities' own rows only; the state-level sheets of 2023 on are not in the table.

Usage: python count_csv_am.py [--only q721,q725,...]   Writes count_check_am.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last full run's cache (runs/c920/count_am_cache.json).
"""
import collections, csv, datetime, json, os, statistics, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_am_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
ET = ZoneInfo("America/New_York")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def utc(s):
    return datetime.datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=datetime.timezone.utc)


def local_date(s, tz):
    return utc(s).astimezone(tz).date().isoformat()


# ---- MA ------------------------------------------------------------------------------------------------------------------------
def q721():
    # The seven ISO grids' share of demand met by net imports from their neighbours (the pairs' sum), December 2024 against July 2025;
    # every balancing area's net imports from its neighbours in MWh, the same months. November and December 2025 are thin months
    # for every balancing area (about ten days held of each), so the newest whole December is 2024's.
    thin_all = collections.Counter(); n_all = collections.Counter()
    sh = {}; mwh = {}; thin = {}
    for r in rows("ba_supply_monthly"):
        m = r["ts_utc"][:7]
        if r["variable"] == "thin_month" and m in ("2025-11", "2025-12"):
            n_all[m] += 1; thin_all[m] += float(r["value"]) == 1.0
        if m not in ("2024-12", "2025-07") or "-" in r["entity"].split(":")[1]: continue
        b = r["entity"].split(":")[1]
        if r["variable"] == "net_import_pairs_share_pct": sh[(b, m)] = float(r["value"])
        elif r["variable"] == "net_import_pairs_mwh": mwh[(b, m)] = float(r["value"])
        elif r["variable"] == "thin_month": thin[(b, m)] = float(r["value"])
    for m in ("2025-11", "2025-12"):
        put("q721", f"thin_bas_{m}", thin_all[m]); put("q721", f"bas_{m}", n_all[m])
    for m in ("2024-12", "2025-07"):
        isos = sorted(b for b, m2 in sh if m2 == m)
        put("q721", f"isos_{m}", ",".join(isos))
        for b in isos:
            put("q721", f"share_pct_{b}_{m}", sh[(b, m)])
        t = max(isos, key=lambda b: sh[(b, m)]); put("q721", f"top_iso_{m}", t)
        bas = [b for b, m2 in mwh if m2 == m and thin.get((b, m)) == 0.0]
        put("q721", f"bas_whole_{m}", len(bas)); put("q721", f"bas_thin_{m}", sum(1 for b, m2 in thin if m2 == m and thin[(b, m2)] == 1.0))
        tb = max(bas, key=lambda b: mwh[(b, m)]); put("q721", f"top_ba_mwh_{m}", tb); put("q721", f"top_ba_net_import_mwh_{m}", mwh[(tb, m)])


def subba_dip(year, weekdays):
    """Each sub-region's Christmas Day (Eastern day) energy against the mean of the ordinary weekdays given, every day whole."""
    h = collections.defaultdict(float); n = collections.Counter(); name = {}
    keep = set(weekdays) | {f"{year}-12-25"}
    for r in rows(f"eia930_subba_demand_hourly_{year}"):
        if r["ts_utc"] < f"{year}-11-30": continue
        d = local_date(r["ts_utc"], ET)
        if d not in keep: continue
        h[(r["entity"], d)] += float(r["value"]); n[(r["entity"], d)] += 1; name[r["entity"]] = r["node"]
    ents = sorted(name)
    whole = [e for e in ents if all(n[(e, d)] == 24 for d in keep)]
    out = {}
    for e in whole:
        o = sum(h[(e, d)] for d in weekdays) / len(weekdays)
        if o > 0:
            out[e] = (1 - h[(e, f"{year}-12-25")] / o, o / 24, name[e])
    return out, len(ents) - len(whole)


def weekdays_dec(year):
    return [f"{year}-12-{k:02d}" for k in range(2, 21) if datetime.date(year, 12, k).weekday() < 5]


def q722():
    wd = weekdays_dec(2024)
    put("q722", "weekdays", len(wd))
    out, left = subba_dip(2024, wd)
    put("q722", "subbas", len(out)); put("q722", "subbas_left_out", left)
    t = max(out, key=lambda e: out[e][0]); put("q722", "top", t); put("q722", "top_drop_pct", 100 * out[t][0]); put("q722", "top_mean_mw", out[t][1])
    big = [e for e in out if out[e][1] >= 1000]
    tb = max(big, key=lambda e: out[e][0]); put("q722", "big_subbas", len(big)); put("q722", "top_big", tb); put("q722", "top_big_drop_pct", 100 * out[tb][0])
    put("q722", "median_drop_pct", 100 * statistics.median(v[0] for v in out.values()))
    put("q722", "rose", sum(1 for v in out.values() if v[0] < 0))


def q723():
    a, _ = subba_dip(2019, weekdays_dec(2019)); b, _ = subba_dip(2024, weekdays_dec(2024))
    both = sorted(set(a) & set(b)); put("q723", "subbas_both", len(both))
    put("q723", "median_drop_pct_2019", 100 * statistics.median(a[e][0] for e in both))
    put("q723", "median_drop_pct_2024", 100 * statistics.median(b[e][0] for e in both))
    put("q723", "deeper_2024", sum(1 for e in both if b[e][0] > a[e][0]))


def q724():
    # Each region's New Year's Day mean temperature: each station's own local standard day (x_lst_offset), all 24 hours held,
    # weighted by the station weights of its counties in noaa_region_stations, renormalized over the stations held.
    w = collections.defaultdict(float); off = {}
    for r in rows("noaa_region_stations"):
        if r["variable"] == "station_weight":
            w[(r["x_region"], r["node"])] += float(r["value"]); off[r["node"]] = int(float(r["x_lst_offset"]))
    regs = sorted({g for g, _ in w}); put("q724", "regions", len(regs))
    for y in (2020, 2025):
        h = collections.defaultdict(list)
        for r in rows(f"noaa_region_station_hourly_{y}"):
            if r["ts_utc"] >= f"{y}-01-02T12": continue   # the rows run station by station, not hour by hour
            st = r["entity"][5:]
            if st not in off: continue
            t = utc(r["ts_utc"]) + datetime.timedelta(hours=off[st])
            if t.date().isoformat() == f"{y}-01-01": h[st].append(float(r["value"]))
        for g in regs:
            sts = [(s, wt) for (g2, s), wt in w.items() if g2 == g and len(h.get(s, [])) == 24]
            if sts:
                tw = sum(wt for _, wt in sts)
                put("q724", f"mean_f_{g}_{y}", sum(wt * sum(h[s]) / 24 for s, wt in sts) / tw)
    m = R2["q724"]
    both = [g for g in regs if f"mean_f_{g}_2020" in m and f"mean_f_{g}_2025" in m]
    put("q724", "regions_both", len(both))
    put("q724", "coldest_2025", min(both, key=lambda g: m[f"mean_f_{g}_2025"]))
    put("q724", "warmest_2025", max(both, key=lambda g: m[f"mean_f_{g}_2025"]))
    put("q724", "colder_2025", sum(1 for g in both if m[f"mean_f_{g}_2025"] < m[f"mean_f_{g}_2020"]))


# ---- MB ------------------------------------------------------------------------------------------------------------------------
def q725():
    p = {}
    for r in rows("eia_wood_pellets_monthly"):
        if r["entity"] == "eia_wood_pellets:sales:US-TOTAL" and r["variable"] == "domestic_price":
            p[r["ts_utc"][:7]] = float(r["value"])
    ys = sorted({m[:4] for m in p})
    put("q725", "months_held", len(p)); put("q725", "first_month", min(p)); put("q725", "last_month", max(p))
    pairs = [y for y in ys if f"{y}-01" in p and f"{y}-07" in p]
    put("q725", "years_jan_jul", len(pairs))
    put("q725", "years_jan_higher", sum(1 for y in pairs if p[f"{y}-01"] > p[f"{y}-07"]))
    put("q725", "mean_jan_minus_jul", sum(p[f"{y}-01"] - p[f"{y}-07"] for y in pairs) / len(pairs))
    for y in pairs:
        put("q725", f"jan_{y}", p[f"{y}-01"]); put("q725", f"jul_{y}", p[f"{y}-07"])
    put("q725", "jan_2026", p["2026-01"])
    winter = [v for m, v in p.items() if m[5:] in ("12", "01", "02")]; summer = [v for m, v in p.items() if m[5:] in ("06", "07", "08")]
    put("q725", "winter_mean", sum(winter) / len(winter)); put("q725", "summer_mean", sum(summer) / len(summer))


def q726():
    s = {}
    for r in rows("eia_gas_for_others_annual"):
        if r["variable"] == "residential_share" and r["ts_utc"][:4] == "2024" and r["geo"] != "US":
            s[r["geo"][3:]] = float(r["value"])
    put("q726", "states_2024", len(s))
    t = max(s, key=s.get); put("q726", "top_state", t); put("q726", "top_share", s[t])
    put("q726", "states_over_half", sum(1 for v in s.values() if v > 0.5))


def q727():
    s = {}; v = {}
    for r in rows("eia_gas_for_others_annual"):
        if r["geo"] == "US" and r["variable"] == "residential_share": s[r["ts_utc"][:4]] = float(r["value"])
        if r["geo"] == "US" and r["variable"] == "residential_for_others": v[r["ts_utc"][:4]] = float(r["value"])
    put("q727", "share_years", ",".join(sorted(s)))
    for y in ("2014", "2024"):
        if y in s: put("q727", f"us_share_{y}", s[y])
        if y in v: put("q727", f"us_for_others_mmcf_{y}", v[y])


# ---- MC ------------------------------------------------------------------------------------------------------------------------
def q728():
    for r in rows("nuclear_fleet_status"):
        if r["entity"] == "nuclear_fleet:US" and r["ts_utc"][:4] in ("2020", "2025") and r["variable"] in ("outage_share", "long_outages", "capacity_mw", "full_outage_days", "reactors"):
            put("q728", f"{r['variable']}_{r['ts_utc'][:4]}", float(r["value"]))


def q729():
    # The grid rows hold capacity_mw (no capacity_change_mw): each grid's capacity in 2025 against 2015 (new reactors and closures
    # in it); and each reactor's rises in rated capacity (its positive capacity_change_mw), 2015 to 2026, summed by its grid.
    # The table does not mark a restart, so restarts are not told apart.
    up = collections.Counter(); cap = {}
    for r in rows("nuclear_fleet_status"):
        y = int(r["ts_utc"][:4])
        if r["entity"].startswith("nuclear_fleet:grid:") and r["variable"] == "capacity_mw" and y in (2015, 2025):
            cap[(r["entity"].split(":")[2], y)] = float(r["value"])
        elif r["variable"] == "capacity_change_mw" and 2015 <= y <= 2026 and float(r["value"]) > 0:
            up[r["x_ba"]] += float(r["value"])
    g2 = sorted({g for g, _ in cap}); put("q729", "grids", len(g2))
    ch = {g: cap.get((g, 2025), 0.0) - cap.get((g, 2015), 0.0) for g in g2}
    t = max(ch, key=ch.get); put("q729", "top_grid_net", t); put("q729", "top_grid_net_mw", ch[t])
    put("q729", "grids_lower_2025", sum(1 for g in g2 if ch[g] < 0))
    u = max(up, key=up.get); put("q729", "top_grid_rises", u); put("q729", "top_grid_rises_mw", up[u])
    put("q729", "us_rises_mw", sum(up.values()))


# ---- MD ------------------------------------------------------------------------------------------------------------------------
def q730():
    for r in rows("node_basis_summary"):
        m = r["ts_utc"][:7]
        if r["x_market"] == "dam" and r["x_class"] == "all" and m in ("2025-12", "2026-07") and r["x_stat"] in ("basis_p10", "basis_p50", "basis_p90", "points", "days", "spread_4h_p50", "hub_spread_4h"):
            put("q730", f"{r['x_stat']}_{m}", float(r["value"]))
    m = R2["q730"]
    for k in ("2025-12", "2026-07"):
        put("q730", f"p90_minus_p10_{k}", m[f"basis_p90_{k}"] - m[f"basis_p10_{k}"])


def q731():
    put("q731", "refused", "the backtest holds the forecasts and their bands, not the demand that happened")


def q732():
    put("q732", "refused", "the backtest holds the forecasts and their bands, not the prices that happened")


def q733():
    # CAISO's day-ahead constraints, the hours of December 2025 (Pacific days); a constraint listed under several causes in an
    # hour counts once, at the highest of its shadow prices that hour.
    PT = ZoneInfo("America/Los_Angeles")
    hrs = collections.defaultdict(dict)
    for r in rows("constraints_binding_hourly"):
        if not r["entity"].startswith("caiso:"): continue
        if not ("2025-12-01" <= r["ts_utc"][:10] <= "2026-01-01"): continue
        if not local_date(r["ts_utc"], PT).startswith("2025-12"): continue
        c = r["x_constraint"]; v = float(r["value"])
        hrs[c][r["ts_utc"]] = max(v, hrs[c].get(r["ts_utc"], -1e18))
    put("q733", "constraints", len(hrs))
    t = max(hrs, key=lambda c: (len(hrs[c]), c)); put("q733", "top", t); put("q733", "top_hours", len(hrs[t]))
    put("q733", "top_mean_usd", sum(hrs[t].values()) / len(hrs[t]))
    put("q733", "all_hours_any", len({h for c in hrs for h in hrs[c]}))


def q734():
    one = []; per1000 = []
    for r in rows("ai_energy_published"):
        ms = r["x_measures"]; v = float(r["x_value"]); u = r["x_unit"]
        wh = v * {"Wh": 1, "kWh": 1e3, "MWh": 1e6, "TWh": 1e12}[u]
        if ms in ("energy per prompt", "energy per query", "energy per inference"):
            one.append((wh, r["event_id"]))
        elif ms.startswith("energy per 1,000 inferences"):
            per1000.append((wh / 1000, r["event_id"]))
    put("q734", "single_figures", len(one)); put("q734", "per1000_figures", len(per1000))
    lo = min(one); hi = max(one)
    put("q734", "lowest_wh", lo[0]); put("q734", "highest_wh", hi[0]); put("q734", "highest_id", hi[1])
    put("q734", "lowest_ids", ",".join(sorted(i for wh, i in one if wh == lo[0])))   # two figures tie at the lowest
    for wh, i in per1000:
        put("q734", f"wh_per_inference_{i}", wh)


# ---- ME ------------------------------------------------------------------------------------------------------------------------
def q735():
    m = collections.defaultdict(list)
    for r in rows("interconnection_durations"):
        if r["fuel"] not in ("Battery", "Gas"): continue
        y = int(r["operation_year"])
        per = "2021_2025" if 2021 <= y <= 2025 else "2016_2020" if 2016 <= y <= 2020 else None
        if per: m[(r["fuel"], per)].append(float(r["months_to_operation"]))
    for (f, p), v in m.items():
        put("q735", f"median_months_{f}_{p}", statistics.median(v)); put("q735", f"n_{f}_{p}", len(v))


def q736():
    mw = collections.Counter(); n = collections.Counter(); nod = 0
    for r in rows("caiso_interconnection_queue"):
        if r["status"] != "active": continue
        d = r["proposed_in_service_date"]
        if not d: nod += 1; continue
        if d[:4] != "2027": continue
        ft = r["fuel_technology"]
        k = "storage" if ft == "Storage" else "solar" if ft == "Photovoltaic" else "hybrid_solar_storage" if ft in ("Photovoltaic + Storage", "Storage + Photovoltaic") else "other"
        mw[k] += float(r["capacity_mw"] or 0); n[k] += 1
    put("q736", "active_no_date", nod)
    for k in ("storage", "solar", "hybrid_solar_storage", "other"):
        put("q736", f"mw_{k}", mw[k]); put("q736", f"n_{k}", n[k])


def q737():
    c = {}; neg = 0
    for r in rows("ercot_node_planned_generation"):
        k = r["x_county"]
        t = (float(r["x_queue_storage_mw"]), float(r["x_eia_storage_mw"]), float(r["x_queue_gas_mw"]))
        assert c.get(k, t) == t, k
        c[k] = t
        neg += any(float(r[x]) < 0 for x in r if x.startswith("x_queue_") and x.endswith("_mw"))
    put("q737", "counties", len(c)); put("q737", "node_rows_with_a_negative_mw", neg)
    q = max(c, key=lambda k: c[k][0]); e = max(c, key=lambda k: c[k][1])
    put("q737", "top_queue_county", q); put("q737", "top_queue_storage_mw", c[q][0]); put("q737", "top_queue_county_gas_mw", c[q][2])
    put("q737", "top_eia_county", e); put("q737", "top_eia_storage_mw", c[e][1])
    put("q737", "queue_storage_mw_all", sum(v[0] for v in c.values()))


def q738():
    s = {}; nm = {}; path = {}
    for r in rows("eia_aeo_emm_regions"):
        sid = r["entity"].split(":")[2]   # Total Sales: cnsm_NA_elep_NA_elc_NA_<region code, NA for the US>_blnkwh
        if sid.startswith("cnsm_NA_elep_NA_elc_NA_") and sid.endswith("_blnkwh"):
            if r["x_region"] in ("5-0", "5-1"):   # round Y37 (Y26's run): the US and the Texas Reliability Entity region, every year held
                path[(r["x_region"], r["ts_utc"][:4])] = float(r["value"])
            if r["ts_utc"][:4] in ("2025", "2030"):
                g = r["x_region"]; s[(g, r["ts_utc"][:4])] = float(r["value"]); nm[g] = r["x_region_name"]
    for (g, y), v in path.items():
        put("q738", ("us" if g == "5-0" else "tre") + f"_twh_{y}", v / 1e6)
    regs = [g for g in nm if g != "5-0"]; put("q738", "regions", len(regs))
    gr = {g: s[(g, "2030")] - s[(g, "2025")] for g in regs}
    t = max(regs, key=gr.get); put("q738", "top_twh_region", nm[t]); put("q738", "top_twh", gr[t] / 1e6)
    p = max(regs, key=lambda g: s[(g, "2030")] / s[(g, "2025")]); put("q738", "top_pct_region", nm[p]); put("q738", "top_pct", 100 * (s[(p, "2030")] / s[(p, "2025")] - 1))
    put("q738", "us_2025_twh", s[("5-0", "2025")] / 1e6); put("q738", "us_2030_twh", s[("5-0", "2030")] / 1e6)
    put("q738", "regions_falling", sum(1 for g in regs if gr[g] < 0))
    for g in regs:   # round Y37 (Y26's bars): each region's TWh added, 2025 to 2030
        put("q738", f"added_twh_{g}", gr[g] / 1e6)


# ---- MF ------------------------------------------------------------------------------------------------------------------------
def q739():
    rev = collections.Counter(); sal = collections.Counter(); ut = collections.defaultdict(set)
    for r in rows("eia861_short_form"):
        if r["ts_utc"][:4] != "2025": continue
        st = r["x_state"]
        if r["variable"] == "total_revenue": rev[st] += float(r["value"]); ut[st].add(r["x_utility_number"])
        elif r["variable"] == "total_sales": sal[st] += float(r["value"])
    c = {st: 100 * rev[st] / (1000 * sal[st]) for st in rev if sal[st] > 0}   # cents a kWh: USD over MWh times 1,000 kWh
    put("q739", "states", len(c))
    t = max(c, key=c.get); lo = min(c, key=c.get)
    put("q739", "top_state", t); put("q739", "top_cents", c[t]); put("q739", "top_utilities", len(ut[t]))
    put("q739", "low_state", lo); put("q739", "low_cents", c[lo])
    put("q739", "all_cents", 100 * sum(rev.values()) / (1000 * sum(sal.values())))


def q740():
    cap = collections.defaultdict(collections.Counter)
    for r in rows("eia861_distributed_generation"):
        if r["ts_utc"][:4] != "2025": continue
        v = r["variable"]
        if v.endswith("_capacity_total"):
            cap[r["x_state"]][v[:-len("_capacity_total")]] += float(r["value"])
    put("q740", "states", len(cap))
    t = max(cap, key=lambda s: cap[s]["total"]); put("q740", "top_state", t); put("q740", "top_mw", cap[t]["total"])
    kinds = {k: v for k, v in cap[t].items() if k != "total"}
    k = max(kinds, key=kinds.get); put("q740", "top_state_kind", k); put("q740", "top_state_kind_mw", kinds[k])
    put("q740", "us_mw", sum(c["total"] for c in cap.values()))


ALL = {f"q{k}": globals()[f"q{k}"] for k in range(721, 741)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    for q in only:
        R2.pop(q, None)
        ALL[q]()
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersAM.json")
    r1 = {a_["id"]: a_ for a_ in json.load(open(p, encoding="utf-8"))["answers"]} if os.path.exists(p) else {}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            if isinstance(v, str):
                ok_ = e_ == v
            else:
                ok_ = e_ is not None and not isinstance(e_, str) and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_am.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
