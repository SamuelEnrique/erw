"""Chain 920, Part AN, route 2: the headline figures of q741 to q760 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAN.json).

Written from questions_an.md and the tables' shapes and parts (runs/c920/shapes_an1.txt, shapes_an2.txt and vars_an1.out, read
after the questions were committed) before route 1's code was written, as rounds Y19 to Y37 asked:
- Each figure is defined on its own; every series is matched to the header's own name for it; no total row is summed with its parts.
- A superlative is taken over the whole table; part of a year is set only against the same part of other years.
- Every part column of a table was listed whole before a figure was defined, and the months each year holds before a span of years.
- Since round Y32: a count that leaves out rows without a year, a place or a cost says how many it leaves out.
- Since Part AK's landing row: no answer row whose figures equal a held table's.
Days of the EIA-930 tables are EIA's Eastern days. "Ordinary December weekdays" are the weekdays of 2 to 20 December (as q722).
The interchange tables keep each side's report as its own row (positive: the reporting grid sends power to its neighbour); a pair
is read from the report of the grid whose code sorts first, and a grid's own total from its own reports.
Refused as asked, by name, where the table does not hold what the question asks:
- q753: price_years_by_window's windows are spans of years (a year, the last 12 months, all years less an event), not windows of
  the day; no price by time of day is held in it.
- q760: the sectors' attention index begins in October 2026 (attention:<sector>:all); no December week of a sector is held.
Answered in part:
- q742: the interchange tables begin in July 2018, so New Year's Day 2018 is not held; the winters compared are December 2018's
  weekdays against New Year's Day 2019, and December 2023's against New Year's Day 2024.
- q746: 31 December 2023 was a Sunday, so the evening is set against the other Sundays of December 2023 before Christmas
  (3, 10 and 17 December), not Thursdays; hours 6 pm to midnight Eastern, the last five of them read from the 2024 table.
- q748: the sub-region table holds the last 90 days only (from 16 September 2026); December's highest hour is set against each
  sub-region's highest from 16 September to 30 November, not last summer.
- q749: the hours of 25 December to 1 January, each station's own local standard days, weighted as q724.
- q750: the forecast table begins on 26 November 2026 and the measured hours end on 7 December 2026: the days compared are the
  whole UTC days of 27 November to 6 December, and "the coldest days" each station's three coldest of them.
- q752: shoulder_hours_monthly holds the evening shoulder of net load (hours, MW), not prices: December's shoulder hours against
  July's are given, and the price is not.
- q756: the table holds the estimates base of 1 April 2020 and the estimate of 1 July 2025 only; growth over those five years.
- q758: the queue table holds two snapshots a week apart (19 and 26 October 2026), not one a year before.

Usage: python count_csv_an.py [--only q741,q745,...]   Writes count_check_an.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last full run's cache (runs/c920/count_an_cache.json).
"""
import collections, csv, datetime, json, os, statistics, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_an_cache.json"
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


def weekdays_dec(year):
    return [f"{year}-12-{k:02d}" for k in range(2, 21) if datetime.date(year, 12, k).weekday() < 5]


# ---- NA: trade across the wires ----------------------------------------------------------------------------------------------
def pair_days(tables, days, since):
    """Each unordered pair's hourly flows (the first-sorting grid's report) on the Eastern days given: {(pair, day): [mw, ...]}."""
    keep = set(days); out = collections.defaultdict(list)
    for t in tables:
        for r in rows(t):
            if r["ts_utc"] < since:
                continue
            a = r["ba"].upper(); b = r["x_diba"].upper()
            if a > b:
                continue
            d = local_date(r["ts_utc"], ET)
            if d in keep:
                out[((a, b), d)].append(float(r["value"]))
    return out


def q741():
    days = weekdays_dec(2023) + ["2023-12-25"]
    h = pair_days(["eia930_ba_interchange_hourly_2023"], days, "2023-12-01")
    pairs = sorted({p for p, _ in h})
    whole = [p for p in pairs if all(len(h.get((p, d), [])) == 24 for d in days)]
    put("q741", "pairs", len(whole)); put("q741", "pairs_left_out", len(pairs) - len(whole))
    xmas = {p: abs(sum(h[(p, "2023-12-25")])) for p in whole}
    ordin = {p: statistics.mean(abs(sum(h[(p, d)])) for d in weekdays_dec(2023)) for p in whole}
    t = max(xmas, key=xmas.get); o = max(ordin, key=ordin.get)
    put("q741", "top_xmas", "-".join(t)); put("q741", "top_xmas_mwh", xmas[t]); put("q741", "top_xmas_ordinary_mwh", ordin[t])
    put("q741", "top_ordinary", "-".join(o)); put("q741", "top_ordinary_mwh", ordin[o])
    put("q741", "weekdays", len(weekdays_dec(2023)))


def q742():
    for tag, dec_t, nyd_t, y in (("2018", "eia930_ba_interchange_hourly_2018", "eia930_ba_interchange_hourly_2019", 2018),
                                 ("2023", "eia930_ba_interchange_hourly_2023", "eia930_ba_interchange_hourly_2024", 2023)):
        wd = weekdays_dec(y); nyd = f"{y + 1}-01-01"
        h = pair_days([dec_t], wd, f"{y}-12-01")
        h2 = pair_days([nyd_t], [nyd], f"{y + 1}-01-01")
        h.update(h2)
        pairs = sorted({p for p, _ in h})
        whole = [p for p in pairs if all(len(h.get((p, d), [])) == 24 for d in wd + [nyd])]
        put("q742", f"pairs_{tag}", len(whole))
        ordinary = statistics.mean(sum(sum(abs(v) for v in h[(p, d)]) for p in whole) for d in wd)
        ny = sum(sum(abs(v) for v in h[(p, nyd)]) for p in whole)
        put("q742", f"ordinary_mwh_{tag}", ordinary); put("q742", f"nyd_mwh_{tag}", ny); put("q742", f"ratio_{tag}", ny / ordinary)


def ba_net(table, days, since):
    """Each grid's own reports summed: {(ba, day): net export MWh} for the grids whose every pair is whole on every day."""
    keep = set(days); s = collections.defaultdict(float); n = collections.Counter(); prs = collections.defaultdict(set)
    for r in rows(table):
        if r["ts_utc"] < since:
            continue
        d = local_date(r["ts_utc"], ET)
        if d not in keep:
            continue
        a = r["ba"].upper(); b = r["x_diba"].upper()
        s[(a, d)] += float(r["value"]); n[(a, b, d)] += 1; prs[a].add(b)
    ok = {a for a in prs if all(n[(a, b, d)] == 24 for b in prs[a] for d in days)}
    return {k: v for k, v in s.items() if k[0] in ok}, len(prs) - len(ok)


def q743():
    storm = ["2022-12-23", "2022-12-24", "2022-12-25"]; wd = weekdays_dec(2022)
    s, left = ba_net("eia930_ba_interchange_hourly_2022", wd + storm, "2022-12-01")
    bas = sorted({a for a, _ in s}); put("q743", "bas", len(bas)); put("q743", "bas_left_out", left)
    imp_storm = {a: -statistics.mean(s[(a, d)] for d in storm) for a in bas}
    imp_ord = {a: -statistics.mean(s[(a, d)] for d in wd) for a in bas}
    sw = {a: imp_storm[a] - imp_ord[a] for a in bas}
    t = max(bas, key=lambda a: abs(sw[a]))
    put("q743", "top", t); put("q743", "top_swing_mwh", sw[t]); put("q743", "top_storm_import_mwh", imp_storm[t]); put("q743", "top_ordinary_import_mwh", imp_ord[t])
    up = max(bas, key=lambda a: sw[a]); dn = min(bas, key=lambda a: sw[a])
    put("q743", "top_more_imports", up); put("q743", "top_more_imports_mwh", sw[up])
    put("q743", "top_less_imports", dn); put("q743", "top_less_imports_mwh", sw[dn])


def q744():
    lo, hi = "2026-12-01T05:00:00Z", "2026-12-14T05:00:00Z"   # Eastern days 1 to 13 December 2026
    s = collections.defaultdict(float); n = collections.Counter(); prs = collections.defaultdict(set)
    for r in rows("eia930_ba_interchange_hourly_2026"):
        if not (lo <= r["ts_utc"] < hi):
            continue
        a = r["ba"].upper(); b = r["x_diba"].upper()
        s[(a, r["ts_utc"])] += float(r["value"]); n[(a, r["ts_utc"])] += 1; prs[a].add(b)
    hours = 13 * 24; put("q744", "hours_in_window", hours)
    share = {}; held_n = {}
    for a in prs:
        held = [ts for (a2, ts) in n if a2 == a and n[(a2, ts)] == len(prs[a])]
        if len(held) >= 0.9 * hours:
            share[a] = 100 * sum(1 for ts in held if s[(a, ts)] < 0) / len(held); held_n[a] = len(held)
    put("q744", "bas", len(share)); put("q744", "bas_left_out", len(prs) - len(share))
    put("q744", "bas_importing_every_hour", sum(1 for v in share.values() if v == 100))
    put("q744", "bas_exporting_every_hour", sum(1 for v in share.values() if v == 0))
    big = ["CISO", "ERCO", "MISO", "PJM", "SWPP", "NYIS", "ISNE"]
    for a in big:
        if a in share:
            put("q744", f"import_share_pct_{a}", share[a])


# ---- NB: pieces of the grid ---------------------------------------------------------------------------------------------------
def subba_days(year, days, since, hours_et=None, more=None):
    keep = set(days); h = collections.defaultdict(float); n = collections.Counter(); name = {}
    tables = [(f"eia930_subba_demand_hourly_{year}", None)] + ([more] if more else [])
    for r in (row for t, cut in tables for row in rows(t) if cut is None or row["ts_utc"] < cut):
        if r["ts_utc"] < since:
            continue
        t = utc(r["ts_utc"]).astimezone(ET)
        d = t.date().isoformat()
        if d not in keep or (hours_et is not None and t.hour not in hours_et):
            continue
        h[(r["entity"], d)] += float(r["value"]); n[(r["entity"], d)] += 1; name[r["entity"]] = r["node"]
    return h, n, name


def q745():
    wd = weekdays_dec(2020); days = wd + ["2020-12-25"]
    h, n, name = subba_days(2020, days, "2020-11-30")
    whole = [e for e in name if all(n[(e, d)] == 24 for d in days)]
    put("q745", "subbas", len(whole)); put("q745", "subbas_left_out", len(name) - len(whole))
    drop = {e: 1 - h[(e, "2020-12-25")] / (sum(h[(e, d)] for d in wd) / len(wd)) for e in whole}
    t = max(drop, key=drop.get); put("q745", "top", t); put("q745", "top_drop_pct", 100 * drop[t])
    big = [e for e in whole if sum(h[(e, d)] for d in wd) / len(wd) / 24 >= 1000]
    tb = max(big, key=drop.get); put("q745", "big_subbas", len(big)); put("q745", "top_big", tb); put("q745", "top_big_drop_pct", 100 * drop[tb])
    put("q745", "median_drop_pct", 100 * statistics.median(drop.values()))


def q746():
    sundays = ["2023-12-03", "2023-12-10", "2023-12-17"]; nye = "2023-12-31"
    # 7 pm to midnight Eastern on 31 December are 00:00 to 04:00 UTC on 1 January: they are in the 2024 table
    h, n, name = subba_days(2023, sundays + [nye], "2023-12-03", hours_et=set(range(18, 24)), more=("eia930_subba_demand_hourly_2024", "2024-01-01T06"))
    whole = [e for e in name if all(n[(e, d)] == 6 for d in sundays + [nye])]
    put("q746", "subbas", len(whole)); put("q746", "subbas_left_out", len(name) - len(whole))
    ch = {e: 100 * (h[(e, nye)] / (sum(h[(e, d)] for d in sundays) / 3) - 1) for e in whole if sum(h[(e, d)] for d in sundays) > 0}
    up = max(ch, key=ch.get); dn = min(ch, key=ch.get)
    put("q746", "top_above", up); put("q746", "top_above_pct", ch[up]); put("q746", "top_below", dn); put("q746", "top_below_pct", ch[dn])
    big = [e for e in ch if sum(h[(e, d)] for d in sundays) / 3 / 6 >= 1000]
    put("q746", "big_subbas", len(big))
    put("q746", "big_above", sum(1 for e in big if ch[e] > 0))
    put("q746", "median_pct", statistics.median(ch.values()))


def q747():
    wps = {}
    for y in (2021, 2022):
        win = collections.defaultdict(float); summ = collections.defaultdict(float); nw = collections.Counter(); ns = collections.Counter()
        for r in rows(f"eia930_subba_demand_hourly_{y}"):
            m = int(r["ts_utc"][5:7]); v = float(r["value"]); e = r["entity"]
            if m in (1, 2, 12):
                nw[e] += 1; win[e] = max(win[e], v)
            elif m in (6, 7, 8, 9):
                ns[e] += 1; summ[e] = max(summ[e], v)
        hw = (31 + 28 + 31) * 24; hs = (30 + 31 + 31 + 30) * 24
        ok = [e for e in set(nw) | set(ns) if nw[e] >= 0.9 * hw and ns[e] >= 0.9 * hs]
        put("q747", f"subbas_{y}", len(ok)); put("q747", f"subbas_left_out_{y}", len(set(nw) | set(ns)) - len(ok))
        wp = sorted(e for e in ok if win[e] > summ[e]); put("q747", f"winter_peaking_{y}", len(wp)); wps[y] = set(wp)
        if wp:
            t = max(wp, key=lambda e: win[e] / summ[e]); put("q747", f"top_{y}", t); put("q747", f"top_ratio_{y}", win[t] / summ[t])
    put("q747", "winter_peaking_both", len(wps[2021] & wps[2022]))


def q748():
    dec_lo, dec_hi = "2026-12-01T05:00:00Z", "2026-12-14T05:00:00Z"
    aut_lo, aut_hi = "2026-09-16T00:00:00Z", "2026-12-01T05:00:00Z"
    dm = collections.defaultdict(float); am = collections.defaultdict(float); nd = collections.Counter(); na = collections.Counter(); name = {}
    for r in rows("eia930_subba_demand_hourly"):
        e = r["entity"]; v = float(r["value"]); ts = r["ts_utc"]; name[e] = r["node"]
        if dec_lo <= ts < dec_hi:
            nd[e] += 1; dm[e] = max(dm[e], v)
        elif aut_lo <= ts < aut_hi:
            na[e] += 1; am[e] = max(am[e], v)
    ok = [e for e in name if nd[e] >= 0.9 * 13 * 24 and na[e] >= 0.9 * 1829 and am[e] > 0]
    put("q748", "subbas", len(ok)); put("q748", "subbas_left_out", len(name) - len(ok))
    t = max(ok, key=lambda e: dm[e]); put("q748", "top_mw", t); put("q748", "top_mw_dec", dm[t]); put("q748", "top_mw_autumn", am[t])
    rr = {e: dm[e] / am[e] for e in ok}; tr = max(rr, key=rr.get)
    put("q748", "top_ratio", tr); put("q748", "top_ratio_value", rr[tr]); put("q748", "above_autumn", sum(1 for v in rr.values() if v > 1))


# ---- NC: cold ---------------------------------------------------------------------------------------------------------------
def q749():
    w = collections.defaultdict(float); off = {}
    for r in rows("noaa_region_stations"):
        if r["variable"] == "station_weight":
            w[(r["x_region"], r["node"])] += float(r["value"]); off[r["node"]] = int(float(r["x_lst_offset"]))
    regs = sorted({g for g, _ in w}); put("q749", "regions", len(regs))
    days = {y: {f"{y}-12-{k}" for k in range(25, 32)} | {f"{y + 1}-01-01"} for y in (2021, 2022, 2023)}
    for y in (2021, 2022, 2023):
        cold = collections.Counter(); n = collections.Counter()
        for tbl, cut in ((f"noaa_region_station_hourly_{y}", None), (f"noaa_region_station_hourly_{y + 1}", f"{y + 1}-01-02T12")):
            for r in rows(tbl):
                if cut is None and r["ts_utc"] < f"{y}-12-24":
                    continue
                if cut is not None and r["ts_utc"] >= cut:
                    continue
                st = r["entity"][5:]
                if st not in off:
                    continue
                d = (utc(r["ts_utc"]) + datetime.timedelta(hours=off[st])).date().isoformat()
                if d in days[y]:
                    n[st] += 1; cold[st] += float(r["value"]) < 32
        for g in regs:
            sts = [(s, wt) for (g2, s), wt in w.items() if g2 == g and n.get(s, 0) == 192]
            if sts:
                tw = sum(wt for _, wt in sts)
                put("q749", f"hours_below_32_{g}_{y}", sum(wt * cold[s] for s, wt in sts) / tw)
    m = R2["q749"]
    for y in (2021, 2022, 2023):
        held = [g for g in regs if f"hours_below_32_{g}_{y}" in m]
        put("q749", f"regions_{y}", len(held))
        put("q749", f"coldest_{y}", max(held, key=lambda g: m[f"hours_below_32_{g}_{y}"]))
        put("q749", f"none_below_{y}", sum(1 for g in held if m[f"hours_below_32_{g}_{y}"] == 0))


def q750():
    fc = {}
    for r in rows("weather_forecast_issued_hourly"):
        if r["variable"] == "temperature_f_lead1d":
            fc[(r["entity"].split(":")[1][1:], r["ts_utc"])] = float(r["value"])   # nws:KDFW -> DFW
    ob = {}
    for r in rows("noaa_station_weather_hourly"):
        if r["variable"] == "temperature_f" and r["ts_utc"] >= "2026-11-27":
            ob[(r["node"], r["ts_utc"])] = float(r["value"])
    days = [f"2026-11-{k}" for k in range(27, 31)] + [f"2026-12-{k:02d}" for k in range(1, 7)]
    sts = sorted({s for s, _ in fc})
    held = [s for s in sts if any((s, ts) in ob for (s2, ts) in fc if s2 == s)]
    put("q750", "stations", len(held)); put("q750", "stations_left_out", ",".join(sorted(set(sts) - set(held))))
    cold_err = []; other_err = []
    for s in held:
        obs_day = collections.defaultdict(list); err_day = collections.defaultdict(list)
        for (s2, ts), v in ob.items():
            if s2 == s and ts[:10] in days:
                obs_day[ts[:10]].append(v)
                if (s, ts) in fc:
                    err_day[ts[:10]].append(abs(fc[(s, ts)] - v))
        full = [d for d in days if len(obs_day[d]) >= 20 and len(err_day[d]) >= 20]
        if len(full) < 6:
            continue
        cold3 = sorted(full, key=lambda d: statistics.mean(obs_day[d]))[:3]
        for d in full:
            (cold_err if d in cold3 else other_err).extend(err_day[d])
        put("q750", f"mae_cold_{s}", statistics.mean(e for d in cold3 for e in err_day[d]))
        put("q750", f"mae_other_{s}", statistics.mean(e for d in full if d not in cold3 for e in err_day[d]))
    put("q750", "mae_cold_all", statistics.mean(cold_err)); put("q750", "mae_other_all", statistics.mean(other_err))
    put("q750", "hours_cold", len(cold_err)); put("q750", "hours_other", len(other_err))


def q751():
    off = {"erco": -6, "swpp": -6, "miso": -6, "pjm": -5, "nyis": -5, "isne": -5, "ciso": -8}   # standard time in December
    lo = {}; ba = {}
    for r in rows("noaa_station_weather_hourly"):
        if r["variable"] != "temperature_f" or not ("2022-12-24" <= r["ts_utc"] < "2022-12-26"):
            continue
        d = (utc(r["ts_utc"]) + datetime.timedelta(hours=off[r["ba"]])).date().isoformat()
        if d == "2022-12-24":
            v = float(r["value"]); s = r["node"]; ba[s] = r["ba"]
            lo[s] = min(lo.get(s, 999.0), v)
    put("q751", "stations", len(lo))
    t = min(lo, key=lo.get); put("q751", "coldest", t); put("q751", "coldest_f", lo[t]); put("q751", "coldest_ba", ba[t])
    put("q751", "warmest_low", max(lo, key=lo.get)); put("q751", "warmest_low_f", max(lo.values()))
    put("q751", "below_0f", sum(1 for v in lo.values() if v < 0))


# ---- ND: prices by the hour and the place --------------------------------------------------------------------------------------
def q752():
    for r in rows("shoulder_hours_monthly"):
        if r["variable"] in ("shoulder_hours", "evening_peak_mw") and r["freq"] == "P1M":
            ym = r["ts_utc"][:7]
            if ym in ("2024-07", "2024-12", "2025-07", "2025-12"):
                put("q752", f"{r['variable']}_{r['entity'].split(':')[1]}_{ym}", float(r["value"]))


def q753():
    pass   # refused as asked (see the docstring); no figure


def q754():
    st = {}
    for r in rows("ercot_node_places"):
        st[r["x_station"].upper()] = r["x_county"]
    s = collections.defaultdict(float); n = collections.Counter(); cls = {}
    for r in rows("node_basis_daily"):
        if r["variable"] == "dam_basis" and r["ts_utc"][:7] == "2025-12":
            s[r["entity"]] += float(r["value"]); n[r["entity"]] += 1; cls[r["entity"]] = r["x_class"]
    pts = [e for e in n if n[e] == 31 and cls[e] not in ("hub", "zone")]
    put("q754", "points", len(pts)); put("q754", "points_left_out", sum(1 for e in n if cls[e] not in ("hub", "zone")) - len(pts))
    below = [e for e in pts if s[e] < 0]; put("q754", "below_hub", len(below))
    cty = collections.Counter(); un = 0
    for e in below:
        c = st.get(e.split(":", 1)[1].split("_")[0].upper())
        if c:
            cty[c] += 1
        else:
            un += 1
    put("q754", "below_no_county", un)
    t, k = max(cty.items(), key=lambda x: (x[1], x[0])); put("q754", "top_county", t); put("q754", "top_county_points", k)
    put("q754", "counties", len(cty))


# ---- NE: counted at the year's end -------------------------------------------------------------------------------------------
def q755():
    yrs = []; recs = []
    for r in rows("msha_coal_mines"):
        if r["x_mine_status"] in ("Abandoned", "Abandoned and Sealed"):
            recs.append((r["geo"], r["status_date"][:4]))
        if r["status_date"][:4].isdigit():
            yrs.append(int(r["status_date"][:4]))
    last = max(yrs); put("q755", "latest_status_year", last)
    dated = [(g, int(y)) for g, y in recs if y.isdigit()]
    put("q755", "closed_no_date", len(recs) - len(dated))
    c = collections.Counter(g for g, y in dated if y >= last - 9)
    put("q755", "closed_ten_years", sum(c.values()))
    t, k = max(c.items(), key=lambda x: (x[1], x[0])); put("q755", "top_state", t); put("q755", "top_state_count", k)
    put("q755", "states", len(c))


def q756():
    a = collections.defaultdict(dict); nm = {}
    for r in rows("census_metro_population"):
        if r["entity"].count(":") == 2:
            a[r["entity"]][r["variable"]] = float(r["value"]); nm[r["entity"]] = r["node"]
    g = {e: (v["population_2025"] - v["population_base_2020"], 100 * (v["population_2025"] / v["population_base_2020"] - 1)) for e, v in a.items()}
    put("q756", "metros", len(g))
    t = max(g, key=lambda e: g[e][1]); put("q756", "fastest", nm[t]); put("q756", "fastest_pct", g[t][1]); put("q756", "fastest_people", g[t][0])
    p = max(g, key=lambda e: g[e][0]); put("q756", "most_people", nm[p]); put("q756", "most_people_n", g[p][0])
    put("q756", "shrank", sum(1 for v in g.values() if v[0] < 0))


def q757():
    circ = collections.Counter(); ut = collections.defaultdict(set)
    for r in rows("eia861_distribution_systems"):
        if r["ts_utc"][:4] == "2025" and r["variable"] == "distribution_circuits":
            circ[r["x_state"]] += float(r["value"]); ut[r["x_state"]].add(r["x_utility_number"])
    put("q757", "states", len(circ))
    t = max(circ, key=circ.get); put("q757", "top_state", t); put("q757", "top_circuits", circ[t]); put("q757", "top_utilities", len(ut[t]))
    u = max(ut, key=lambda s: len(ut[s])); put("q757", "most_utilities_state", u); put("q757", "most_utilities", len(ut[u]))
    put("q757", "circuits_all", sum(circ.values()))


def q758():
    best = {}
    for r in rows("iso_queue_snapshot_summary"):
        p = r["entity"].split(":")
        if len(p) == 3 and p[2] in ("storage", "solar_storage", "wind_storage") and r["variable"] in ("active_mw", "active_count"):
            k = (p[1], p[2], r["variable"])
            if k not in best or r["ts_utc"] > best[k][0]:
                best[k] = (r["ts_utc"], float(r["value"]))
    for (g, f, v), (ts, val) in best.items():
        put("q758", f"{v}_{g}_{f}", val); put("q758", f"snapshot_{g}", ts[:10])


def q759():
    m = collections.defaultdict(float); n = collections.Counter()
    for r in rows("ilr_luxembourg_electricity"):
        if r["variable"] == "withdrawal" and r["freq"] == "P1M":
            m[r["ts_utc"][:7]] += float(r["value"]); n[r["ts_utc"][:7]] += 1
    yrs = [y for y in range(2017, 2027) if n[f"{y}-12"] == 3 and n[f"{y}-06"] == 3]
    put("q759", "years", len(yrs))
    for y in yrs:
        put("q759", f"dec_mwh_{y}", m[f"{y}-12"]); put("q759", f"jun_mwh_{y}", m[f"{y}-06"]); put("q759", f"ratio_{y}", m[f"{y}-12"] / m[f"{y}-06"])
    put("q759", "ratio_mean", statistics.mean(m[f"{y}-12"] / m[f"{y}-06"] for y in yrs))


def q760():
    # Refused as asked: the sectors' weekly index (attention:<sector>:all) is held from October 2026 only, so no December week of
    # any sector is held; the figures are the first and last week held for a sector and the count of weeks.
    wk = set()
    for r in rows("attention_index_weekly"):
        p = r["entity"].split(":")
        if len(p) == 3 and p[2] == "all" and p[1] not in ("energy", "corpus") and r["variable"] == "attention_index":
            wk.add(r["ts_utc"][:10])
    put("q760", "sector_weeks", len(wk)); put("q760", "first_sector_week", min(wk)); put("q760", "last_sector_week", max(wk))


ALL = {f"q{k}": globals()[f"q{k}"] for k in range(741, 761)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))   # after each question, so a failure keeps the ones before it

    p = os.path.join(HERE, "answersAN.json")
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
    open(os.path.join(HERE, "count_check_an.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
