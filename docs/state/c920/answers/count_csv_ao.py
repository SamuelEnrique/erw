"""Chain 920, Part AO, route 2: the headline figures of q761 to q780 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAO.json).

Written from questions_ao.md and the tables' shapes and parts (runs/c920/shapes_ao1.txt and shapes_ao2.txt, read after the
questions were committed) before route 1's code was written, as rounds Y19 to Y38 asked:
- Each figure is defined on its own; every series is matched to the header's own name for it; no total row is summed with its parts.
- A superlative is taken over the whole table; part of a year is set only against the same part of other years.
- Every part column of a table was listed whole before a figure was defined, and the months each year holds before a span of years.
- A count that leaves out rows without a year, a place or a figure says how many it leaves out.
Days of the EIA-930 tables are EIA's Eastern days unless a figure says UTC. "Ordinary December weekdays" are the weekdays of
2 to 20 December (as q722). The interchange tables keep each side's report as its own row (positive: the reporting grid sends
power to its neighbour); a pair is read from the report of the grid whose code sorts first, a grid's own total from its own reports.
Canada's grids in EIA-930: AESO, BCHA, HQT, IESO, MHEB, NBSO, SPC; Mexico's: CEN.
Refused as asked, by name, where the table does not hold what the question asks:
- q769 and q770: the ERW's forecast tables hold target days 27 November to 16 December 2026 only; no forecast of Christmas Day or
  of the last week of December is held. The figures are the last target day held and the count of target days.
- q772: flex_alert_model holds a summer demand model's coefficients (months June to October) and the alert days' estimated
  reduction, not a risk by month; December is in none of its terms. The figures are the months the model holds.
Answered in part:
- q765: eia930_all_interchange holds 13 September to 12 December 2026 only, so one December, in part: the lower 48's net imports
  from Canada (its own US48-CAN report, sign turned) a UTC day on average, October, November and 1 to 12 December 2026.
- q766: eia930_all_history holds July 2015 to June 2018: Decembers 2015, 2016 and 2017. No lower-48 series is in it: the sum of
  the balancing authorities that report demand in every hour the table holds of that December and of that summer (June to
  September; July to September in 2015, from its first hour held), UTC months.
- q767: the latest whole UTC day held is 10 December 2026 (the table holds 9 December 14:00 to 11 December 06:00 UTC).
- q768: the cross-check holds the seven ISOs and US48 for 2023 to 2025.
- q773: the friction index holds the weeks of 5 October to 2 November 2026; no December week is held.
- q776: the table gives the highest voltage of the open transmission projects in each node's county, not the voltage a node
  sits on.
- q778: the location field is written as found (a state, a country, a city, "not disclosed" or blank); the state is counted only
  where the field is a two-letter state code alone, and the most frequent location of any kind is given beside it.

Usage: python count_csv_ao.py [--only q761,q765,...]   Writes count_check_ao.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_ao_cache.json).
"""
import collections, csv, datetime, json, os, statistics, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_ao_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
ET = ZoneInfo("America/New_York")
CANADA = {"AESO", "BCHA", "HQT", "IESO", "MHEB", "NBSO", "SPC"}
MEXICO = {"CEN"}
STATES = {"AK", "AL", "AR", "AZ", "CA", "CO", "CT", "DC", "DE", "FL", "GA", "HI", "IA", "ID", "IL", "IN", "KS", "KY", "LA", "MA", "MD", "ME", "MI", "MN", "MO",
          "MS", "MT", "NC", "ND", "NE", "NH", "NJ", "NM", "NV", "NY", "OH", "OK", "OR", "PA", "RI", "SC", "SD", "TN", "TX", "UT", "VA", "VT", "WA", "WI", "WV", "WY"}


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


# ---- OA: the grids' trade, the winters before ---------------------------------------------------------------------------
def q761():
    days = weekdays_dec(2019) + ["2019-12-25"]; keep = set(days)
    s = collections.defaultdict(float); n = collections.Counter(); prs = collections.defaultdict(set)
    for r in rows("eia930_ba_interchange_hourly_2019"):
        if r["ts_utc"] < "2019-12-01":
            continue
        d = local_date(r["ts_utc"], ET)
        if d not in keep:
            continue
        a = r["ba"].upper(); b = r["x_diba"].upper()
        s[(a, d)] += float(r["value"]); n[(a, b, d)] += 1; prs[a].add(b)
    ok = sorted(a for a in prs if all(n[(a, b, d)] == 24 for b in prs[a] for d in days))
    put("q761", "bas", len(ok)); put("q761", "bas_left_out", len(prs) - len(ok))
    imp_x = {a: -s[(a, "2019-12-25")] for a in ok}
    imp_o = {a: -statistics.mean(s[(a, d)] for d in weekdays_dec(2019)) for a in ok}
    t = max(ok, key=lambda a: imp_x[a])
    put("q761", "top_xmas_import", t); put("q761", "top_xmas_import_mwh", imp_x[t]); put("q761", "top_xmas_ordinary_mwh", imp_o[t])
    up = max(ok, key=lambda a: imp_x[a] - imp_o[a])
    put("q761", "top_rise", up); put("q761", "top_rise_mwh", imp_x[up] - imp_o[up])
    put("q761", "top_rise_xmas_mwh", imp_x[up]); put("q761", "top_rise_ordinary_mwh", imp_o[up])


def q762():
    flows = {}
    for y in (2020, 2021):
        f = collections.defaultdict(float); n = collections.Counter()
        for r in rows(f"eia930_ba_interchange_hourly_{y}"):
            if r["ts_utc"][:7] != f"{y}-12":
                continue
            a = r["ba"].upper(); b = r["x_diba"].upper()
            if a > b:
                continue
            f[(a, b)] += abs(float(r["value"])); n[(a, b)] += 1
        flows[y] = {p: v for p, v in f.items() if n[p] == 744}
        put("q762", f"pairs_whole_{y}", len(flows[y])); put("q762", f"pairs_left_out_{y}", len(f) - len(flows[y]))
    both = sorted(set(flows[2020]) & set(flows[2021]))
    put("q762", "pairs_both", len(both))
    for y in (2020, 2021):
        put("q762", f"traded_mwh_per_day_{y}", sum(flows[y][p] for p in both) / 31)
    put("q762", "change_pct", 100 * (R2["q762"]["traded_mwh_per_day_2021"] / R2["q762"]["traded_mwh_per_day_2020"] - 1))


def q763():
    ev = collections.defaultdict(dict); oth = collections.defaultdict(list); yr = {}
    for r in rows("interchange_event_pairs"):
        if r["x_level"] != "ba" or r["x_event"] not in ("uri_2021", "elliott_2022", "cold_2025", "cold_2026"):
            continue
        if r["x_role"] == "event":
            ev[r["x_event"]][r["entity"]] = float(r["value"])
        else:
            oth[(r["x_event"], r["entity"])].append(abs(float(r["value"])))
        yr[(r["x_event"], r["entity"], r["x_year"])] = abs(float(r["value"]))
    # for the charts (round Y39 kept q763): the five pairs that carried the most in Uri and in Elliott, beside their other years'
    # mean, and the top pair's figure each year held (the same calendar hours)
    for e in ("uri_2021", "elliott_2022"):
        for i, p in enumerate(sorted(ev[e], key=lambda p: -abs(ev[e][p]))[:5], 1):
            put("q763", f"rank{i}_{e}", p.split(":", 1)[1]); put("q763", f"rank{i}_mwh_{e}", abs(ev[e][p]))
            put("q763", f"rank{i}_other_mean_mwh_{e}", statistics.mean(oth[(e, p)]))
        t = max(ev[e], key=lambda p: abs(ev[e][p]))
        for (e2, p2, y), v in yr.items():
            if e2 == e and p2 == t:
                put("q763", f"top_year_{y}_mwh_{e}", v)
    for e in ("uri_2021", "elliott_2022", "cold_2025", "cold_2026"):
        t = max(ev[e], key=lambda p: abs(ev[e][p]))
        put("q763", f"top_{e}", t.split(":", 1)[1]); put("q763", f"top_mwh_{e}", abs(ev[e][t])); put("q763", f"pairs_{e}", len(ev[e]))
        if oth[(e, t)]:
            put("q763", f"top_other_years_mean_mwh_{e}", statistics.mean(oth[(e, t)])); put("q763", f"top_other_years_{e}", len(oth[(e, t)]))


def q764():
    part = collections.defaultdict(set)
    for r in rows("ba_trade_partners"):
        if r["variable"] == "exchange_gross_mwh" and r["ts_utc"][:4] == "2025" and float(r["value"]) > 0:
            part[r["x_ba"]].add(r["x_partner"])
    put("q764", "bas", len(part))
    t = max(part, key=lambda a: (len(part[a]), a)); put("q764", "top", t); put("q764", "top_partners", len(part[t]))
    put("q764", "top_foreign", len(part[t] & (CANADA | MEXICO)))
    fo = {a: len(p & (CANADA | MEXICO)) for a, p in part.items()}
    tf = max(fo, key=lambda a: (fo[a], a)); put("q764", "most_foreign", tf); put("q764", "most_foreign_n", fo[tf])
    put("q764", "bas_with_foreign", sum(1 for v in fo.values() if v > 0))


def q765():
    s = collections.defaultdict(float); n = collections.Counter()
    for r in rows("eia930_all_interchange"):
        if r["entity"] == "eia930:US48-CAN":
            m = r["ts_utc"][:7]
            s[m] -= float(r["value"]); n[r["ts_utc"][:10]] += 1
    for m, label in (("2026-10", "oct"), ("2026-11", "nov"), ("2026-12", "dec")):
        days = [d for d in n if d[:7] == m and n[d] == 24]
        hrs = sum(n[d] for d in n if d[:7] == m)
        put("q765", f"whole_days_{label}", len(days)); put("q765", f"hours_{label}", hrs)
        put("q765", f"net_import_mwh_per_day_{label}", s[m] / (hrs / 24))
    put("q765", "last_day", max(n))


# ---- OB: demand and the ERW's own forecasts ------------------------------------------------------------------------------
def q766():
    per = collections.defaultdict(lambda: collections.defaultdict(float)); cnt = collections.defaultdict(collections.Counter)
    for r in rows("eia930_all_history"):
        if r["variable"] != "demand_mw":
            continue
        y = r["ts_utc"][:4]; m = int(r["ts_utc"][5:7])
        if m == 12:
            k = (y, "dec")
        elif 6 <= m <= 9:
            k = (y, "summer")
        else:
            continue
        per[k][(r["ts_utc"], r["ba"])] = float(r["value"]); cnt[k][r["ba"]] += 1
    for y in ("2015", "2016", "2017"):
        hd = len({ts for ts, _ in per[(y, "dec")]}); hs = len({ts for ts, _ in per[(y, "summer")]})   # the hours the table holds in each
        put("q766", f"dec_hours_held_{y}", hd); put("q766", f"summer_hours_held_{y}", hs)
        bas = sorted(b for b in cnt[(y, "dec")] if cnt[(y, "dec")][b] == hd and cnt[(y, "summer")].get(b, 0) == hs)
        allb = set(cnt[(y, "dec")]) | set(cnt[(y, "summer")])
        put("q766", f"bas_{y}", len(bas)); put("q766", f"bas_left_out_{y}", len(allb) - len(bas))
        keep = set(bas); pk = {}
        for sea in ("dec", "summer"):
            tot = collections.defaultdict(float)
            for (ts, b), v in per[(y, sea)].items():
                if b in keep:
                    tot[ts] += v
            t = max(tot, key=tot.get); pk[sea] = (t, tot[t])
        put("q766", f"dec_peak_mw_{y}", pk["dec"][1]); put("q766", f"dec_peak_hour_{y}", pk["dec"][0])
        put("q766", f"summer_peak_mw_{y}", pk["summer"][1]); put("q766", f"dec_over_summer_{y}", pk["dec"][1] / pk["summer"][1])
    m = R2["q766"]
    put("q766", "top_dec_ratio_year", max(("2015", "2016", "2017"), key=lambda y: m[f"dec_over_summer_{y}"]))


def q767():
    v = collections.defaultdict(float); n = collections.Counter()
    for r in rows("eia930_generation_latest"):
        if r["entity"] == "eia930:US48" and r["ts_utc"][:10] == "2026-12-10":
            v[r["variable"]] += float(r["value"]); n[r["variable"]] += 1
    put("q767", "hours", n["net_generation_mw"])
    tot = v["net_generation_mw"]; put("q767", "total_mwh", tot)
    for f in ("natural_gas", "coal", "wind", "nuclear", "solar", "hydro"):
        put("q767", f"share_pct_{f}", 100 * v[f"net_generation_{f}_mw"] / tot)


def q768():
    for r in rows("eia_annual_crosscheck_ba"):
        if r["variable"] == "gap_pct":
            put("q768", f"gap_pct_{r['entity'].split(':')[1]}_{r['ts_utc'][:4]}", float(r["value"]))
    m = R2["q768"]
    for y in ("2023", "2024", "2025"):
        ks = [k for k in m if k.endswith("_" + y) and k.startswith("gap_pct_") and "US48" not in k]
        if ks:
            t = max(ks, key=lambda k: abs(m[k])); put("q768", f"top_{y}", t.split("_")[2]); put("q768", f"top_gap_pct_{y}", m[t])


def q769():
    d = set()
    for r in rows("predict_demand_forecasts"):
        d.add(r["x_target_day"])
    put("q769", "target_days", len(d)); put("q769", "last_target_day", max(d))


def q770():
    d = set()
    for r in rows("predict_price_forecasts"):
        d.add(r["x_target_day"])
    put("q770", "target_days", len(d)); put("q770", "last_target_day", max(d))


# ---- OC: cold and alerts -------------------------------------------------------------------------------------------------
def q771():
    w = collections.defaultdict(float); off = {}
    for r in rows("noaa_region_stations"):
        if r["variable"] == "station_weight":
            w[(r["x_region"], r["node"])] += float(r["value"]); off[r["node"]] = int(float(r["x_lst_offset"]))
    regs = sorted({g for g, _ in w})
    for y in (2019, 2024):
        days = {f"{y}-12-{k}" for k in range(25, 32)} | {f"{y + 1}-01-01"}
        sm = collections.defaultdict(float); n = collections.Counter()
        for tbl, lo, hi in ((f"noaa_region_station_hourly_{y}", f"{y}-12-24", None), (f"noaa_region_station_hourly_{y + 1}", None, f"{y + 1}-01-02T12")):
            for r in rows(tbl):
                if (lo and r["ts_utc"] < lo) or (hi and r["ts_utc"] >= hi):
                    continue
                st = r["entity"][5:]
                if st not in off:
                    continue
                d = (utc(r["ts_utc"]) + datetime.timedelta(hours=off[st])).date().isoformat()
                if d in days:
                    n[st] += 1; sm[st] += float(r["value"])
        for g in regs:
            sts = [(s, wt) for (g2, s), wt in w.items() if g2 == g and n.get(s, 0) == 192]
            if sts:
                tw = sum(wt for _, wt in sts)
                put("q771", f"mean_f_{g}_{y}", sum(wt * sm[s] / 192 for s, wt in sts) / tw)
    m = R2["q771"]
    both = [g for g in regs if f"mean_f_{g}_2019" in m and f"mean_f_{g}_2024" in m]
    d = {g: m[f"mean_f_{g}_2024"] - m[f"mean_f_{g}_2019"] for g in both}
    put("q771", "regions", len(both)); put("q771", "warmer_2024", sum(1 for v in d.values() if v > 0))
    t = max(d, key=d.get); c = min(d, key=d.get)
    put("q771", "most_warmer", t); put("q771", "most_warmer_f", d[t]); put("q771", "most_colder", c); put("q771", "most_colder_f", d[c])


def q772():
    ms = set()
    for r in rows("flex_alert_model"):
        v = r["variable"]
        if v.startswith("coef_h") and "_month" in v:
            ms.add(int(v.split("_month")[1]))
    put("q772", "model_months", ",".join(str(x) for x in sorted(ms))); put("q772", "december_in_model", 12 in ms)


def q773():
    st = {}
    for r in rows("friction_index_weekly"):
        if r["entity"] == "attention:energy:all" and r["variable"] == "opposition_stories":
            st[r["ts_utc"][:10]] = float(r["value"])
    put("q773", "weeks", len(st)); put("q773", "first_week", min(st)); put("q773", "last_week", max(st))
    t = max(st, key=st.get); put("q773", "top_week", t); put("q773", "top_week_stories", st[t])
    put("q773", "december_weeks", sum(1 for k in st if k[5:7] == "12"))


# ---- OD: places, wires and companies -------------------------------------------------------------------------------------
def q774():
    u = collections.defaultdict(set)
    for r in rows("utility_service_territories"):
        u[r["x_state"]].add(r["x_utility_number"])
    put("q774", "states", len(u))
    t = max(u, key=lambda s: (len(u[s]), s)); put("q774", "top_state", t); put("q774", "top_utilities", len(u[t]))
    o = sorted(u, key=lambda s: (-len(u[s]), s)); put("q774", "second_state", o[1]); put("q774", "second_utilities", len(u[o[1]]))
    put("q774", "utilities", len({x for s in u.values() for x in s}))


def q775():
    c = collections.Counter(); none_ = 0; n = 0
    for r in rows("ercot_node_wires_utilities"):
        n += 1
        if not r["x_delivery_only"]:
            none_ += 1
            continue
        for x in r["x_delivery_only"].split("; "):
            c[x] += 1
    put("q775", "nodes", n); put("q775", "nodes_no_delivery_company", none_); put("q775", "companies", len(c))
    t, k = max(c.items(), key=lambda x: (x[1], x[0])); put("q775", "top", t); put("q775", "top_nodes", k)


def q776():
    c = collections.Counter()
    for r in rows("ercot_node_transmission"):
        c[r["x_open_max_kv"] or "none"] += 1
    for k, v in c.items():
        put("q776", f"nodes_kv_{k}", v)
    put("q776", "nodes", sum(c.values()))


def q777():
    b = collections.Counter(); z = collections.Counter(); n = collections.Counter(); nm = {}; last = {}
    for r in rows("nrc_reactor_status"):
        e = r["entity"]; v = float(r["value"]); n[e] += 1; nm[e] = r["node"]
        b[e] += v < 100; z[e] += v == 0; last[e] = max(last.get(e, ""), r["ts_utc"][:10])
    lastday = max(last.values())
    cur = [e for e in n if last[e] == lastday]
    put("q777", "reactors", len(n)); put("q777", "reactors_on_last_day", len(cur)); put("q777", "last_day", lastday)
    t = max(cur, key=lambda e: (b[e], e)); put("q777", "top", nm[t]); put("q777", "top_days_below", b[t]); put("q777", "top_days_zero", z[t]); put("q777", "top_days_held", n[t])
    put("q777", "median_days_below", statistics.median(b[e] for e in cur))
    # for the charts (round Y39 kept q777; the engineers asked for the level, not the count of days under 100%)
    wv = {}; byday = collections.defaultdict(dict)
    for r in rows("nrc_reactor_status"):
        byday[r["entity"]][r["ts_utc"][:10]] = float(r["value"])
    wv = byday["nrc:waterford_3"]
    for y in range(2020, 2027):
        x = [v for d, v in wv.items() if d[:4] == str(y)]; on = [v for v in x if v > 0]
        put("q777", f"w3_days_{y}", len(x)); put("q777", f"w3_below100_{y}", sum(v < 100 for v in x)); put("q777", f"w3_zero_{y}", sum(v == 0 for v in x))
        put("q777", f"w3_at100_{y}", sum(v == 100 for v in x)); put("q777", f"w3_running_median_{y}", statistics.median(on) if on else 0.0)
    put("q777", "w3_last_day_at_100", max(d for d, v in wv.items() if v == 100))
    put("q777", "w3_running_median_2025_2026", statistics.median(v for d, v in wv.items() if d[:4] in ("2025", "2026") and v > 0))
    meds = {e: statistics.median([v for d, v in byday[e].items() if d[:4] == "2025" and v > 0] or [0.0]) for e in cur}
    put("q777", "reactors_running_median_below_100_2025", sum(1 for e in cur if 0 < meds[e] < 100))
    put("q777", "reactors_no_running_day_2025", sum(1 for e in cur if meds[e] == 0))
    b25 = {e: sum(1 for d, v in byday[e].items() if d[:4] == "2025" and v < 100) for e in cur}
    for i, e in enumerate(sorted(cur, key=lambda e: (-b25[e], e))[:5], 1):
        put("q777", f"below100_2025_rank{i}", nm[e]); put("q777", f"below100_2025_rank{i}_days", b25[e])
    put("q777", "median_below100_2025", statistics.median(b25.values()))


def q778():
    c = collections.Counter(); blank = 0; sec = collections.defaultdict(collections.Counter)
    for r in rows("energy_companies"):
        loc = r["location"].strip()
        if not loc or loc == "not disclosed":
            blank += 1
            continue
        c[loc] += 1; sec[loc][r["sector"]] += 1
    put("q778", "companies_without_location", blank); put("q778", "locations", len(c))
    t, k = max(c.items(), key=lambda x: (x[1], x[0])); put("q778", "top_location", t); put("q778", "top_location_n", k)
    s, ks = max(sec[t].items(), key=lambda x: (x[1], x[0])); put("q778", "top_location_sector", s); put("q778", "top_location_sector_n", ks)
    st = {k: v for k, v in c.items() if k in STATES}
    ts_, kt = max(st.items(), key=lambda x: (x[1], x[0])); put("q778", "top_state_code", ts_); put("q778", "top_state_code_n", kt)
    put("q778", "state_codes", len(st)); put("q778", "companies_with_state_code", sum(st.values()))


def q779():
    for r in rows("nlr_jedi_multipliers"):
        p = r["entity"].split(":")
        if len(p) == 5 and p[2] == "us" and p[4] == "total" and r["variable"] == "jobs" and p[1] in ("land_based_wind", "utility_pv", "natural_gas"):
            put("q779", f"jobs_{p[1]}_{p[3]}", float(r["value"]))
    m = R2["q779"]
    put("q779", "wind_over_pv_construction", m["jobs_land_based_wind_construction"] / m["jobs_utility_pv_construction"])


def q780():
    c = collections.Counter(); op = collections.Counter()
    for r in rows("known_data_faults"):
        c[r["parties"]] += 1; op[(r["parties"], r["x_resolution"])] += 1
    put("q780", "faults", sum(c.values())); put("q780", "publishers", len(c))
    t, k = max(c.items(), key=lambda x: (x[1], x[0])); put("q780", "top", t); put("q780", "top_faults", k)
    put("q780", "top_open", op[(t, "open")]); put("q780", "top_fixed", op[(t, "fixed")])


ALL = {f"q{k}": globals()[f"q{k}"] for k in range(761, 781)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))   # after each question, so a failure keeps the ones before it

    p = os.path.join(HERE, "answersAO.json")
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
    open(os.path.join(HERE, "count_check_ao.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
