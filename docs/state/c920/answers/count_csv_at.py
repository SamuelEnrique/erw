"""Chain 920, Part AT, route 2: the headline figures of q861 to q880 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAT.json).

Written from questions_at.md and the tables' shapes and parts (runs/c920/shapes_at1.txt to shapes_at3.txt, parts_at.py's output,
read after the questions were committed) before route 1's code was written, as rounds Y19 to Y43 asked:
- Each figure is defined on its own; every series is matched to the header's own name for it; no total row is summed with its parts.
- A superlative is taken over the whole table; part of a year is set only against the same part of other years.
- Since round Y41: "this December" is set against the same calendar days of December 2025, and the last day held is named.
- Since round Y42: a share or a sum is taken only over the days or hours held in both years.
- Since round Y43: a price is named wholesale or retail; an extreme is given beside the typical; a ratio from a small base gives both amounts.
Days are UTC for the EIA-930 tables and the daily tables as dated; Pacific for CAISO's own.
Answered in part, each by name, where the table does not hold what the question asks:
- q861: caiso_reliability_daily holds no reserve margin: CAISO's grid notices (none since 8 October 2026), its daily peak demand and
  its evening peak (EIA-930's CISO), and the batteries' share of the evening peak (CAISO's own), 1 to 13 December, each year.
- q862: the table holds each balancing authority's net generation and total interchange: the share of demand (generation less
  interchange) met by net imports, the seven ISO grids, 1 to 14 December (UTC), the hours holding both, each year.
- q863: the seven ISO grids (x_level ba), the mean of each day's absolute percentage miss, 1 to 13 December, the days held in both years.
- q864: the 25 region pairs; power traded is the sum of |MW| over the hours held in both years, 1 to 13 December (UTC).
- q865: real-time basis only (day-ahead ends 20 October 2026): node less ERCOT's hub average, mean of 1 to 15 December 2026, every
  node; the typical node's beside the lowest.
- q866: NRC's daily power level of 95 reactors, 16 December 2026 against 16 December 2025.
- q867: the table holds only 11 to 13 December of 1 to 13 December 2025 (a gap from 5 November 2025): the same days of 2025 are
  refused by name and 2024 stands in. A pair's flow from the first BA to the second is its positive daily values; 1 to 13 December,
  the pairs of two balancing authorities (the table also holds pairs of regions, left out) holding every day in 2026 and 2024.
- q868: Henry Hub, the trading days of 1 to 8 December, each year from 1997 held.
- q869: the hub average (HB_HUBAVG), the median evening less midday price, each November 2015 to 2026.
- q870: ERCOT (iso:ercot), the ERW's evening shoulder hours (shoulder_hours), each November 2019 to 2026; CAISO's run (iso:caiso)
  ends in 2025 and its own-data series (iso:caiso_own) holds 2025 and 2026, given apart.
- q871: hours_bound summed over every limit, CAISO and SPP, each November 2014 to 2026.
- q872: the ERW's battery revenue stack, 4-hour battery, day-ahead strategy and perfect foresight, USD per MW of battery: CAISO's
  SP15 each November held; ERCOT's hub average ends October 2026, so each October held (answered in part for Texas).
- q873: the table holds carbon dioxide only, no MWh: tonnes given off by each region's plants (co2_emissions_generated), November 2026
  against November 2025, the hours held in both.
- q874: the attention index begins 5 October 2026: no 2025. The weekly count of stories in the corpus (stories_week) for the six weeks
  before Thanksgiving week, 2026 against 2025, and the energy index's weeks held.
- q875: EIA's STEO of 10 November 2026 (vintage 2026-11-10; the table keeps each release, October's too), monthly rows: the mean of the
  monthly Henry Hub price and residential retail electricity price, 2027 against 2026. (Mended after route 1: both routes first
  averaged the October and November releases together; batch44's check found 24 months a year.)
- q876: EIA-411's projected winter capacity margin of winter 2026/27 (dated October 2026) and summer 2027, each region.
- q877: new circuit miles of projects not cancelled, by the year of their in-service date (actual if done, else projected).
- q878: capacity (MMcf/d) of projects whose year in service is 2026 or 2027, not cancelled or denied.
- q879: the 10-year Treasury yield on the last day held and the last day held on or before the same date of 2025, and 31 December 2025.
- q880: the table holds 237 energy companies, not only utilities, with no sector column: capex_3m_usd for the quarter beginning
  1 July 2026 against 1 July 2025, the companies reporting both.

Usage: python count_csv_at.py [--only q861,q865,...]   Writes count_check_at.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_at_cache.json).
"""
import collections, csv, datetime, json, os, statistics, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_at_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
ISO7 = ["CISO", "ERCO", "ISNE", "MISO", "NYIS", "PJM", "SWPP"]
YRS = ("2025", "2026")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def pct(a, b):
    return 100 * (a / b - 1)


def dec(d, last):
    return d[:4] in YRS and "12-01" <= d[5:10] <= last


# ---------------- AT1
def q861():
    v = collections.defaultdict(list); notes = collections.Counter(); last = ""
    for r in rows("caiso_reliability_daily"):
        if r["variable"].startswith("notices_") and r["value"] != "":
            last = max(last, r["ts_utc"][:10])
            if dec(r["ts_utc"], "12-13"):
                notes[r["ts_utc"][:4]] += float(r["value"])
        elif r["value"] != "" and dec(r["ts_utc"], "12-13") and r["variable"] in ("peak_demand_mw", "evening_peak_mw", "battery_share_pct", "battery_mw_evening_peak"):
            v[(r["variable"], r["ts_utc"][:4])].append(float(r["value"]))
    put("q861", "last_notice_day", last)
    for y in YRS:
        put("q861", f"notices_{y}", notes[y])
        for k in ("peak_demand_mw", "evening_peak_mw", "battery_share_pct", "battery_mw_evening_peak"):
            put("q861", f"{k}_max_{y}", max(v[(k, y)])); put("q861", f"{k}_mean_{y}", statistics.mean(v[(k, y)])); put("q861", f"{k}_days_{y}", len(v[(k, y)]))
    put("q861", "peak_change_pct", pct(R2["q861"]["peak_demand_mw_max_2026"], R2["q861"]["peak_demand_mw_max_2025"]))


def q862():
    v = collections.defaultdict(dict)
    for r in rows("eia930_ba_supply_hourly"):
        b = r["entity"].split(":")[1]
        if b in ISO7 and r["value"] != "" and dec(r["ts_utc"], "12-14"):
            v[(b, r["ts_utc"])][r["variable"]] = float(r["value"])
    for b in ISO7:
        both = [k[1][4:] for k in v if k[0] == b and k[1][:4] == "2026" and len(v[k]) == 2 and len(v.get((b, "2025" + k[1][4:]), {})) == 2]
        for y in YRS:
            hs = [(b, y + t) for t in both]
            g = sum(v[k]["net_generation_mw"] for k in hs); ti = sum(v[k]["total_interchange_mw"] for k in hs)
            put("q862", f"{b}_hours_{y}", len(hs)); put("q862", f"{b}_gen_mwh_{y}", g); put("q862", f"{b}_interchange_mwh_{y}", ti)
            put("q862", f"{b}_import_share_pct_{y}", 100 * -ti / (g - ti))
    put("q862", "top_importer_2026", max(ISO7, key=lambda b: (R2["q862"][f"{b}_import_share_pct_2026"], b)))
    put("q862", "top_importer_2025", max(ISO7, key=lambda b: (R2["q862"][f"{b}_import_share_pct_2025"], b)))


def q863():
    v = {}; d = {}
    for r in rows("eia930_forecast_error_daily"):
        b = r["entity"].split(":")[1]
        if b in ISO7 and r["x_level"] == "ba" and r["value"] != "" and dec(r["ts_utc"], "12-13"):
            d[(b, r["ts_utc"][:10])] = float(r["value"])
    for b in ISO7:
        both = [k[1][4:] for k in d if k[0] == b and k[1][:4] == "2026" and (b, "2025" + k[1][4:]) in d]
        for y in YRS:
            v[(b, y)] = [d[(b, y + t)] for t in both]
            put("q863", f"{b}_ape_{y}", statistics.mean(v[(b, y)])); put("q863", f"{b}_days_{y}", len(v[(b, y)]))
            put("q863", f"{b}_worst_day_ape_{y}", max(v[(b, y)]))
    put("q863", "worst_2026", max(ISO7, key=lambda b: (R2["q863"][f"{b}_ape_2026"], b)))
    put("q863", "worst_2025", max(ISO7, key=lambda b: (R2["q863"][f"{b}_ape_2025"], b)))
    put("q863", "best_2026", min(ISO7, key=lambda b: (R2["q863"][f"{b}_ape_2026"], b)))


def q864():
    v = {}
    for r in rows("eia930_region_pair_hourly"):
        if r["value"] != "" and dec(r["ts_utc"], "12-13"):
            v[(r["entity"].split(":")[1], r["ts_utc"])] = float(r["value"])
    ps = sorted({p for p, _ in v})
    tr = {}
    for p in ps:
        both = [t[4:] for (pp, t) in v if pp == p and t[:4] == "2026" and (p, "2025" + t[4:]) in v]
        for y in YRS:
            tr[(p, y)] = sum(abs(v[(p, y + t)]) for t in both)
            put("q864", f"{p}_traded_mwh_{y}", tr[(p, y)]); put("q864", f"{p}_net_mwh_{y}", sum(v[(p, y + t)] for t in both))
        put("q864", f"{p}_hours", len(both))
    put("q864", "pairs", len(ps))
    put("q864", "top_2026", max(ps, key=lambda p: (tr[(p, "2026")], p))); put("q864", "top_2025", max(ps, key=lambda p: (tr[(p, "2025")], p)))
    put("q864", "top_rise", max((p for p in ps if tr[(p, "2025")] > 0), key=lambda p: (tr[(p, "2026")] - tr[(p, "2025")], p)))


def q865():
    s = collections.defaultdict(float); n = collections.Counter(); cl = {}
    for r in rows("node_basis_daily"):
        if r["variable"] == "rtm_basis" and r["value"] != "" and "2026-12-01" <= r["ts_utc"][:10] <= "2026-12-15":
            s[r["entity"]] += float(r["value"]); n[r["entity"]] += 1; cl[r["entity"]] = r["x_class"]
    m = {e: s[e] / n[e] for e in s}
    es = sorted(m)
    lo = min(es, key=lambda e: (m[e], e)); hi = max(es, key=lambda e: (m[e], e))
    put("q865", "nodes", len(es)); put("q865", "lowest", lo); put("q865", "lowest_basis", m[lo]); put("q865", "lowest_class", cl[lo]); put("q865", "lowest_days", n[lo])
    put("q865", "highest", hi); put("q865", "highest_basis", m[hi]); put("q865", "median_basis", statistics.median(m.values()))
    for c in sorted(set(cl.values())):
        x = [m[e] for e in es if cl[e] == c]
        put("q865", f"{c}_nodes", len(x)); put("q865", f"{c}_median_basis", statistics.median(x))
    put("q865", "nodes_below_minus10", sum(m[e] < -10 for e in es))


def q866():
    v = {}
    for r in rows("nrc_reactor_status"):
        if r["ts_utc"][:10] in ("2025-12-16", "2026-12-16") and r["value"] != "":
            v[(r["node"], r["ts_utc"][:4])] = float(r["value"])
    for y in YRS:
        x = {k: p for (k, yy), p in v.items() if yy == y}
        put("q866", f"reactors_{y}", len(x)); put("q866", f"below_100_{y}", sum(p < 100 for p in x.values()))
        put("q866", f"at_0_{y}", sum(p == 0 for p in x.values())); put("q866", f"mean_power_pct_{y}", statistics.mean(x.values()))
    down = sorted(k for (k, y), p in v.items() if y == "2026" and p == 0)
    put("q866", "down_2026", "; ".join(down))
    put("q866", "down_both", "; ".join(k for k in down if v.get((k, "2025")) == 0))


def q867():
    v = {}; held = collections.defaultdict(set)
    for r in rows("eia930_daily_interchange"):
        d = r["ts_utc"][:10]
        if r["value"] != "" and d[:4] in ("2024", "2025", "2026") and "12-01" <= d[5:10] <= "12-13":
            v[(r["entity"].split(":")[1], d)] = float(r["value"]); held[d[:4]].add(d)
    put("q867", "days_held_2025", len(held["2025"])); put("q867", "days_held_2024", len(held["2024"])); put("q867", "days_held_2026", len(held["2026"]))
    REG = {"CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX"}
    put("q867", "region_pairs", len({p for p, _ in v if REG & set(p.split("-"))}))
    ps0 = sorted({p for p, _ in v if not REG & set(p.split("-"))}); sent = {}; ps = []   # balancing authorities only, not regions
    for p in ps0:
        both = [d[4:] for (pp, d) in v if pp == p and d[:4] == "2026" and (p, "2024" + d[4:]) in v]
        if len(both) == 13:   # every day of 1 to 13 December held in 2026 and 2024
            ps.append(p)
            for y in ("2024", "2026"):
                sent[(p, y)] = sum(max(0.0, v[(p, y + d)]) for d in both)
    top = max(ps, key=lambda p: (sent[(p, "2026")], p))
    put("q867", "pairs", len(ps0)); put("q867", "pairs_whole", len(ps)); put("q867", "top_2026", top); put("q867", "top_sent_2026", sent[(top, "2026")]); put("q867", "top_sent_2024", sent[(top, "2024")])
    t24 = max(ps, key=lambda p: (sent[(p, "2024")], p)); put("q867", "top_2024", t24); put("q867", "top2024_sent_2024", sent[(t24, "2024")]); put("q867", "top2024_sent_2026", sent[(t24, "2026")])
    rise = max(ps, key=lambda p: (sent[(p, "2026")] - sent[(p, "2024")], p)); put("q867", "top_rise", rise)
    put("q867", "top_rise_2026", sent[(rise, "2026")]); put("q867", "top_rise_2024", sent[(rise, "2024")])


def q868():
    v = {}
    for r in rows("eia_fuel_spot_prices"):
        if r["entity"] == "eia:henry_hub" and r["value"] != "":
            v[r["ts_utc"][:10]] = float(r["value"])
    last = max(v); put("q868", "last_day", last)
    m = {}
    for y in sorted({d[:4] for d in v}):
        ds = [d for d in v if d[:4] == y and "12-01" <= d[5:] <= last[5:]]
        if ds:
            m[y] = statistics.mean(v[d] for d in ds); put("q868", f"mean_{y}", m[y]); put("q868", f"days_{y}", len(ds))
    put("q868", "change_pct", pct(m["2026"], m["2025"])); put("q868", "years", len(m))
    put("q868", "rank_2026_dearest", sorted(m, key=lambda y: -m[y]).index("2026") + 1)


# ---------------- AT2
def q869():
    v = {}
    for r in rows("ercot_peak_premium_monthly"):
        if r["entity"] == "ercot:HB_HUBAVG" and r["variable"] in ("peak_minus_midday_median", "peak_median", "midday_median") and r["value"] != "" and r["ts_utc"][5:7] in ("10", "11"):
            v[(r["variable"], r["ts_utc"][:7])] = float(r["value"])
    ys = sorted({m[:4] for _, m in v if m[5:] == "11"})
    for y in ys:
        for k in ("peak_minus_midday_median", "peak_median", "midday_median"):
            put("q869", f"{k}_{y}-11", v[(k, y + "-11")])
        put("q869", f"premium_{y}-10", v[("peak_minus_midday_median", y + "-10")])
    nov = {y: v[("peak_minus_midday_median", y + "-11")] for y in ys}
    put("q869", "years", len(ys)); put("q869", "rank_2026_largest", sorted(ys, key=lambda y: -nov[y]).index("2026") + 1)
    put("q869", "top_year", max(ys, key=lambda y: (nov[y], y))); put("q869", "nov_median_of_years", statistics.median(nov.values()))
    put("q869", "years_nov_above_oct", sum(nov[y] > v[("peak_minus_midday_median", y + "-10")] for y in ys))


def q870():
    v = {}
    for r in rows("shoulder_hours_monthly"):
        if r["entity"] in ("iso:caiso", "iso:caiso_own", "iso:ercot") and r["variable"] in ("shoulder_hours", "days_held", "shoulder_start_hour", "evening_peak_mw") and r["value"] != "" and r["ts_utc"][5:7] == "11":
            v[(r["entity"].split(":")[1], r["variable"], r["ts_utc"][:4])] = float(r["value"])
    for iso in ("caiso", "caiso_own", "ercot"):
        ys = sorted({y for i, k, y in v if i == iso and k == "shoulder_hours"})
        for y in ys:
            for k in ("shoulder_hours", "days_held", "shoulder_start_hour", "evening_peak_mw"):
                if (iso, k, y) in v:
                    put("q870", f"{iso}_{k}_{y}", v[(iso, k, y)])
        put("q870", f"{iso}_years", len(ys))
        put("q870", f"{iso}_top_year", max(ys, key=lambda y: (v[(iso, "shoulder_hours", y)], y)))
        if "2026" in ys:
            put("q870", f"{iso}_rank_2026", sorted(ys, key=lambda y: -v[(iso, "shoulder_hours", y)]).index("2026") + 1)


def q871():
    v = collections.defaultdict(float); n = collections.Counter()
    for r in rows("constraints_binding_monthly"):
        if r["variable"] == "hours_bound" and r["value"] != "" and r["ts_utc"][5:7] == "11":
            k = (r["entity"].split(":")[0], r["ts_utc"][:4]); v[k] += float(r["value"]); n[k] += 1
    for mk in ("caiso", "spp"):
        ys = sorted({y for m, y in v if m == mk})
        for y in ys:
            put("q871", f"{mk}_hours_bound_{y}", v[(mk, y)]); put("q871", f"{mk}_limits_{y}", n[(mk, y)])
        put("q871", f"{mk}_years", len(ys)); put("q871", f"{mk}_top_year", max(ys, key=lambda y: (v[(mk, y)], y)))
        put("q871", f"{mk}_rank_2026", sorted(ys, key=lambda y: -v[(mk, y)]).index("2026") + 1)
        put("q871", f"{mk}_change_pct", pct(v[(mk, "2026")], v[(mk, "2025")]))


def q872():
    v = {}; MO = {"ercot": "10", "caiso": "11"}   # ERCOT's stack ends October 2026
    for r in rows("battery_stack_monthly"):
        if r["x_duration_hours"] == "4" and r["variable"] in ("dayahead_4h_revenue_total_usd_per_mw", "foresight_4h_revenue_total_usd_per_mw") and r["value"] != "" and r["ts_utc"][5:7] == MO[r["entity"].split(":")[0]]:
            v[(r["entity"].split(":")[0], r["variable"].split("_")[0], r["ts_utc"][:4])] = float(r["value"])
    for mk in ("ercot", "caiso"):
        for st in ("dayahead", "foresight"):
            ys = sorted({y for m, s, y in v if m == mk and s == st})
            for y in ys:
                put("q872", f"{mk}_{st}_{y}", v[(mk, st, y)])
            put("q872", f"{mk}_{st}_years", len(ys)); put("q872", f"{mk}_{st}_rank_2026", sorted(ys, key=lambda y: -v[(mk, st, y)]).index("2026") + 1)
            put("q872", f"{mk}_{st}_top_year", max(ys, key=lambda y: (v[(mk, st, y)], y)))
    # round Y44: the day-ahead total's parts, ERCOT's Octobers (energy, ancillary services), and the days held
    w = {}
    for r in rows("battery_stack_monthly"):
        if r["entity"] == "ercot:HB_HUBAVG" and r["ts_utc"][5:7] == "10" and r["value"] != "" and r["variable"] in (
                "dayahead_4h_revenue_energy_usd_per_mw", "dayahead_4h_revenue_ancillary_usd_per_mw", "dayahead_4h_days_held"):
            w[(r["variable"].split("_4h_")[1], r["ts_utc"][:4])] = float(r["value"])
    for (k, y), x in sorted(w.items()):
        put("q872", f"ercot_dayahead_{k.replace('revenue_', '').replace('_usd_per_mw', '')}_{y}", x)
    oc = {y: v[("ercot", "dayahead", y)] for y in {y for m_, s_, y in v if m_ == "ercot" and s_ == "dayahead"}}
    put("q872", "ercot_dayahead_median_2018_2025", statistics.median(oc[y] for y in oc if "2018" <= y <= "2025"))
    put("q872", "ercot_dayahead_min_2018_2023", min(oc[y] for y in oc if "2018" <= y <= "2023"))


def q873():
    v = {}
    for r in rows("eia930_more_emissions"):
        if r["variable"] == "co2_emissions_generated" and r["value"] != "" and r["ts_utc"][5:7] == "11" and r["ts_utc"][:4] in YRS:
            v[(r["entity"].split(":")[1], r["ts_utc"])] = float(r["value"])
    es = sorted({e for e, _ in v}); ch = {}
    for e in es:
        both = [t[4:] for (ee, t) in v if ee == e and t[:4] == "2026" and (e, "2025" + t[4:]) in v]
        a, b = sum(v[(e, "2026" + t)] for t in both), sum(v[(e, "2025" + t)] for t in both)
        put("q873", f"{e}_t_2026", a); put("q873", f"{e}_t_2025", b); put("q873", f"{e}_hours", len(both))
        if b > 0:
            ch[e] = pct(a, b); put("q873", f"{e}_change_pct", ch[e])
    regions = [e for e in ("CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX") if e in es]
    put("q873", "regions", len(regions))
    put("q873", "top_region_2026", max(regions, key=lambda e: (R2["q873"][f"{e}_t_2026"], e)))
    put("q873", "top_rise_region", max((e for e in regions if e in ch), key=lambda e: (ch[e], e)))
    put("q873", "top_fall_region", min((e for e in regions if e in ch), key=lambda e: (ch[e], e)))


def q874():
    w = {}; ix = {}
    for r in rows("attention_index_weekly"):
        if r["entity"] == "attention:corpus:all" and r["variable"] == "stories_week" and r["value"] != "":
            w[r["ts_utc"][:10]] = float(r["value"])
        if r["entity"].startswith("attention:energy") and r["variable"] == "attention_index" and r["value"] != "":
            ix[(r["entity"], r["ts_utc"][:10])] = float(r["value"])
    # Thanksgiving: 27 November 2025, 26 November 2026; its week begins Monday 24 November 2025, 23 November 2026
    for y, tw in (("2025", "2025-11-24"), ("2026", "2026-11-23")):
        t0 = datetime.date.fromisoformat(tw)
        wk = [(t0 - datetime.timedelta(days=7 * i)).isoformat() for i in range(1, 7)]
        put("q874", f"weeks_held_{y}", sum(d in w for d in wk)); put("q874", f"stories_6wk_{y}", sum(w.get(d, 0.0) for d in wk))
    put("q874", "stories_change_pct", pct(R2["q874"]["stories_6wk_2026"], R2["q874"]["stories_6wk_2025"]))
    es = sorted({e for e, _ in ix}); put("q874", "energy_entities", len(es))
    us = "attention:energy:US" if "attention:energy:US" in es else es[0]
    ds = sorted(d for e, d in ix if e == us)
    put("q874", "index_entity", us); put("q874", "index_first_week", ds[0]); put("q874", "index_last_week", ds[-1])
    put("q874", "index_first", ix[(us, ds[0])]); put("q874", "index_last", ix[(us, ds[-1])])


# ---------------- AT3
def q875():
    v = collections.defaultdict(list)
    for r in rows("eia_steo_forecasts"):
        if r["entity"] in ("eia_steo:NGHHUUS", "eia_steo:ESRCU_US", "eia_steo:NGEPSHR_US", "eia_steo:SOEPSHR_US") and r["value"] != "" and r["ts_utc"][:4] in ("2025", "2026", "2027") \
                and r["vintage"] == "2026-11-10T00:00:00Z" and r["freq"] == "P1M":
            v[(r["entity"].split(":")[1], r["ts_utc"][:4])].append(float(r["value"]))
    for k in ("NGHHUUS", "ESRCU_US", "NGEPSHR_US", "SOEPSHR_US"):
        for y in ("2025", "2026", "2027"):
            put("q875", f"{k}_{y}", statistics.mean(v[(k, y)])); put("q875", f"{k}_{y}_months", len(v[(k, y)]))
        put("q875", f"{k}_change_pct_2027", pct(R2["q875"][f"{k}_2027"], R2["q875"][f"{k}_2026"]))


def q876():
    v = {}
    for r in rows("eia411_capacity_margins_annual"):
        if r["value"] != "" and r["ts_utc"][:7] in ("2026-10", "2027-06", "2025-10", "2026-06") and r["variable"] in ("winter_capacity_margin", "summer_capacity_margin"):
            v[(r["entity"].split(":")[1], r["variable"], r["ts_utc"][:7])] = float(r["value"])
    es = sorted({e for e, _, _ in v if e != "contiguous_u_s"})
    for e in es + ["contiguous_u_s"]:
        for k, m in (("winter_capacity_margin", "2026-10"), ("summer_capacity_margin", "2027-06"), ("winter_capacity_margin", "2025-10")):
            if (e, k, m) in v:
                put("q876", f"{e}_{k}_{m}", v[(e, k, m)])
    w = [e for e in es if (e, "winter_capacity_margin", "2026-10") in v]; s = [e for e in es if (e, "summer_capacity_margin", "2027-06") in v]
    put("q876", "regions_winter", len(w)); put("q876", "regions_summer", len(s))
    put("q876", "thinnest_winter_2026", min(w, key=lambda e: (v[(e, "winter_capacity_margin", "2026-10")], e)))
    put("q876", "thinnest_summer_2027", min(s, key=lambda e: (v[(e, "summer_capacity_margin", "2027-06")], e)))


def q877():
    v = collections.defaultdict(float); n = collections.Counter()
    for r in rows("ercot_transmission_projects"):
        if r["status"] == "cancelled":
            continue
        y = r["event_date"][:4]; mi = float(r["x_new_circuit_miles"] or 0); up = float(r["x_upgraded_circuit_miles"] or 0)
        v[("new", y)] += mi; v[("up", y)] += up; n[y] += 1
        if r["x_kv"] in ("345", "765"):
            v[("new_ehv", y)] += mi
    for y in ("2025", "2026", "2027", "2028"):
        put("q877", f"new_miles_{y}", v[("new", y)]); put("q877", f"upgraded_miles_{y}", v[("up", y)]); put("q877", f"projects_{y}", n[y])
        put("q877", f"new_miles_345_765kv_{y}", v[("new_ehv", y)])
    put("q877", "new_change_pct_2027", pct(v[("new", "2027")], v[("new", "2026")]))


def q878():
    v = collections.defaultdict(float); n = collections.Counter()
    for r in rows("eia_gas_pipeline_projects"):
        if r["status"] in ("cancelled", "denied", "cancelled/on hold"):
            continue
        y = r["x_year_in_service"]
        try:
            c = float(r["x_capacity_mmcfd"])
        except ValueError:
            c = 0.0
        if y.isdigit() and "2005" <= y <= "2031":   # round Y44: every year in service, 2005 to 2031 (historical sheet to 2025, current from 2026)
            v["run_" + y] += c
        if y in ("2025", "2026", "2027", "2028"):
            v[y] += c; n[y] += 1
            v[y + "_" + r["status"].replace(" ", "_")] += c   # round Y44: capacity by EIA's status
            if "LNG" in r["x_demand_served"]:
                v[y + "_lng"] += c
    for y in ("2025", "2026", "2027", "2028"):
        put("q878", f"capacity_mmcfd_{y}", v[y]); put("q878", f"projects_{y}", n[y]); put("q878", f"lng_mmcfd_{y}", v[y + "_lng"])
    put("q878", "change_pct_2027", pct(v["2027"], v["2026"]))
    for k in sorted(k for k in v if k[:4] in ("2026", "2027") and k[5:] and k[5:] != "lng"):
        put("q878", f"capacity_mmcfd_{k}", v[k])
    for y in range(2005, 2032):
        put("q878", f"year_mmcfd_{y}", v[f"run_{y}"])
    put("q878", "most_before_2027_at_least_2027", max(y for y in range(2005, 2027) if v[f"run_{y}"] >= v["run_2027"]))


def q879():
    v = collections.defaultdict(dict)
    for r in rows("frb_treasury_yields"):
        if r["value"] != "":
            v[r["entity"].split(":")[1]][r["ts_utc"][:10]] = float(r["value"])
    t = v["tcm_10y"]; last = max(t); same = max(d for d in t if d <= "2025" + last[4:]); ye = max(d for d in t if d <= "2025-12-31")
    put("q879", "last_day", last); put("q879", "same_day_2025", same); put("q879", "year_end_2025_day", ye)
    for k in ("tcm_10y", "tcm_2y", "tcm_30y"):
        put("q879", f"{k}_last", v[k][last]); put("q879", f"{k}_same_2025", v[k][same]); put("q879", f"{k}_end_2025", v[k][ye])
    put("q879", "tcm_10y_change_pts", t[last] - t[same])
    put("q879", "tcm_10y_max_since_2019", max(t.values())); put("q879", "tcm_10y_max_day", max(t, key=lambda d: (t[d], d)))


def q880():
    v = {}; tk = {}
    for r in rows("equity_fundamentals_quarterly"):
        if r["variable"] == "capex_3m_usd" and r["value"] != "" and r["x_period_start"] in ("2025-07-01", "2026-07-01"):
            k = (r["entity"], r["x_period_start"][:4])
            if k not in v or r["vintage"] > v[k][1]:
                v[k] = (float(r["value"]), r["vintage"]); tk[r["entity"]] = r["x_ticker"]
    es = sorted(e for e in {e for e, _ in v} if (e, "2025") in v and (e, "2026") in v)
    a = sum(v[(e, "2026")][0] for e in es); b = sum(v[(e, "2025")][0] for e in es)
    put("q880", "companies", len(es)); put("q880", "capex_q3_2026_usd", a); put("q880", "capex_q3_2025_usd", b); put("q880", "change_pct", pct(a, b))
    top = max(es, key=lambda e: (v[(e, "2026")][0], e)); put("q880", "top_ticker", tk[top]); put("q880", "top_capex_2026", v[(top, "2026")][0]); put("q880", "top_capex_2025", v[(top, "2025")][0])
    put("q880", "companies_up", sum(v[(e, "2026")][0] > v[(e, "2025")][0] for e in es))
    rise = max(es, key=lambda e: (v[(e, "2026")][0] - v[(e, "2025")][0], e)); put("q880", "top_rise_ticker", tk[rise]); put("q880", "top_rise_usd", v[(rise, "2026")][0] - v[(rise, "2025")][0])


ALL = {f"q{k}": globals()[f"q{k}"] for k in range(861, 881)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))   # after each question, so a failure keeps the ones before it

    p = os.path.join(HERE, "answersAT.json")
    r1 = {a_["id"]: a_ for a_ in json.load(open(p, encoding="utf-8"))["answers"]} if os.path.exists(p) else {}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            if isinstance(v, (str, bool)):
                ok_ = e_ == v
            else:
                ok_ = e_ is not None and not isinstance(e_, (str, bool)) and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_at.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
