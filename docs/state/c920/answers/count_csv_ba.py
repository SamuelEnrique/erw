"""Chain 920, Part BA, route 2: the headline figures of q1001 to q1020 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBA.json).

Written from questions_ba.md and the tables' shapes (runs/c920/shapes_ba1.txt to shapes_ba3.txt and runs/c920/probe_ba1_*.txt and
probe_ba2_*.txt, read after the questions were committed) before route 1's code was written. Each question's span is the one it
names, against the same span of 2025 and, where the table holds them, of every year held. Monthly rates are weighted by each
month's days; a monthly average (a price, a heat content, a quality) is the simple mean of the months. Rounding is left to the sentences.
Refused as asked, by name:
- q1006: eia_crude_imports_detail_monthly holds imports by country of origin, port and grade, not by company. The ports are given
  instead (the port rows alone, so no barrel is counted twice at port, state and PADD).
- q1014: ba_supply_monthly holds each grid's trade and demand, not its generation by fuel.
Answered in part, by name:
- q1002: the simple mean of each month's residential price (no volumes held to weight it), the states holding all of January to
  July in both years.
- q1004: federal onshore and offshore (Native American land left out), as ONRR reports production.
- q1007: the Gulf of America's federal leases (BOEM's OGOR-A), January to June, the newest month held.
- q1010: the simple mean of EIA's monthly weighted averages.
- q1012: crude oil and "total petroleum products" as EIA reports them by country of destination.
- q1013: stocks at the end of July held by the electric power sector (all sectors beside).
- q1015: EIA-860M's list of retired generators of August 2026, by the month each retired; nameplate capacity.
- q1016: ERCOT's large-load reports give the capacity approved to energize and the observed peak, not what is switched on; both given.
- q1018: the EU27 total ends in August 2026, so January to August; inland consumption observed, in MWh (bcm at 10.55 MWh each).
- q1019: the table holds four countries (Bulgaria, Greece, Hungary, Romania); each compared over the calendar days it holds in
  both years (Romania's 2026 lacks some).
- q1020: DUKES table 5.11 as of the list held; capacity as given.

Usage: python count_csv_ba.py [--only q1001,q1002,...]   Writes count_check_ba.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_ba_cache.json).
"""
import calendar, collections, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_ba_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
YRS = ("2025", "2026")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def pct(a, b):
    return 100 * (a / b - 1)


def days(ym):
    return calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1]


def ytd(monthly, last_mm, years=None):
    """monthly: {ym: value}; the sum over months 01..last_mm of each year that holds all of them."""
    out = {}
    for y in sorted({k[:4] for k in monthly}):
        ks = [f"{y}-{m:02d}" for m in range(1, int(last_mm) + 1)]
        if all(k in monthly for k in ks) and (years is None or y in years):
            out[y] = sum(monthly[k] for k in ks)
    return out


def ytd_rate(monthly, last_mm):
    """monthly rates {ym: per day}; the day-weighted mean over months 01..last_mm of each year that holds all of them."""
    out = {}
    for y in sorted({k[:4] for k in monthly}):
        ks = [f"{y}-{m:02d}" for m in range(1, int(last_mm) + 1)]
        if all(k in monthly for k in ks):
            out[y] = sum(monthly[k] * days(k) for k in ks) / sum(days(k) for k in ks)
    return out


def ranks(d, y, high=True):
    """the rank of year y in d, 1 the highest (or the lowest), and the year holding rank 1."""
    order = sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))
    return order.index(y) + 1, order[0]


def series_years(q, d, key):
    for y in sorted(d):
        put(q, f"{key}_{y}", d[y])
    put(q, "first_year", min(d)); put(q, "years", len(d))


PADD = {"1": "East Coast", "2": "Midwest", "3": "Gulf Coast", "4": "Rocky Mountains", "5": "West Coast"}


def jul_ytd(ent_var, table, last_mm, rate=False, cond=None):
    """{year: sum (or day-weighted mean when rate)} over months 01..last_mm of the rows of one entity and variable."""
    m = {}
    for r in rows(table):
        if (r["entity"], r["variable"]) == ent_var and r["value"] and (cond is None or cond(r)):
            m[r["ts_utc"][:7]] = float(r["value"])
    return (ytd_rate(m, last_mm) if rate else ytd(m, last_mm)), m


# ---------------- BA1. Oil and gas at home
def q1001():
    w = collections.defaultdict(dict); nm = {}
    for r in rows("eia_gas_storage_state_monthly"):
        if r["variable"] == "working_gas" and r["value"] and r["ts_utc"][:7] in ("2025-07", "2026-07"):
            c = r["entity"].split(":")[2]; w[c][r["ts_utc"][:4]] = float(r["value"]); nm[c] = r["node"].split(" Natural Gas")[0]
    st = sorted(c for c in w if c.startswith("S") and len(w[c]) == 2)
    for c in st + ["NUS", "R48"]:
        for y in YRS:
            put("q1001", f"{c}_mmcf_{y}", w[c][y])
    ch = {c: w[c]["2026"] - w[c]["2025"] for c in st}
    t_ = max(ch, key=lambda c: (ch[c], c)); l_ = min(ch, key=lambda c: (ch[c], c))
    put("q1001", "states", len(st)); put("q1001", "top_add", nm[t_]); put("q1001", "top_add_mmcf", ch[t_]); put("q1001", "top_add_pct", pct(w[t_]["2026"], w[t_]["2025"]))
    put("q1001", "top_fall", nm[l_]); put("q1001", "top_fall_mmcf", ch[l_]); put("q1001", "states_up", sum(1 for c in st if ch[c] > 0))
    put("q1001", "us_change_pct", pct(w["NUS"]["2026"], w["NUS"]["2025"]))
    big = max(st, key=lambda c: (w[c]["2026"], c)); put("q1001", "largest_2026", nm[big]); put("q1001", "largest_2026_mmcf", w[big]["2026"])


def q1002():
    m = collections.defaultdict(dict)
    for r in rows("eia_gas_prices_state_monthly"):
        if r["variable"] == "price_residential" and r["value"] and r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "07":
            m[r["geo"]][r["ts_utc"][:7]] = float(r["value"])
    full = sorted(g for g in m if all(f"{y}-{k:02d}" in m[g] for y in YRS for k in range(1, 8)))
    mean = {g: {y: sum(m[g][f"{y}-{k:02d}"] for k in range(1, 8)) / 7 for y in YRS} for g in full}
    for g in full:
        for y in YRS:
            put("q1002", f"{g}_usd_mcf_{y}", mean[g][y])
    stt = [g for g in full if g != "US"]
    ch = {g: pct(mean[g]["2026"], mean[g]["2025"]) for g in stt}
    t_ = max(ch, key=lambda g: (ch[g], g)); l_ = min(ch, key=lambda g: (ch[g], g))
    put("q1002", "states_held", len(stt)); put("q1002", "states_left_out", ",".join(sorted(g for g in m if g not in full)))
    put("q1002", "top_rise", t_); put("q1002", "top_rise_pct", ch[t_]); put("q1002", "least_rise", l_); put("q1002", "least_rise_pct", ch[l_])
    put("q1002", "states_up", sum(1 for g in stt if ch[g] > 0)); put("q1002", "us_change_pct", pct(mean["US"]["2026"], mean["US"]["2025"]))
    hi = max(stt, key=lambda g: (mean[g]["2026"], g)); put("q1002", "dearest_2026", hi); put("q1002", "dearest_2026_usd_mcf", mean[hi]["2026"])


def q1003():
    s, m = jul_ytd(("eia_gas_trade:N9132MX2", "volume"), "eia_gas_trade_country_monthly", 7)
    series_years("q1003", s, "mmcf")
    for y in sorted(s):
        put("q1003", f"bcf_d_{y}", s[y] / sum(days(f"{y}-{k:02d}") for k in range(1, 8)) / 1e3)
    put("q1003", "rank_2026", ranks(s, "2026")[0]); put("q1003", "max_year", ranks(s, "2026")[1]); put("q1003", "change_pct", pct(s["2026"], s["2025"]))
    put("q1003", "times_2015", s["2026"] / s["2015"]); put("q1003", "jul_2026_mmcf", m["2026-07"])
    o = sorted(s, key=lambda y: (-s[y], y)); put("q1003", "second_year", o[1]); put("q1003", "years_rising_since_2015", sum(1 for y in range(2016, 2027) if s[str(y)] > s[str(y - 1)]))


def q1004():
    g = collections.Counter(); o = collections.Counter(); off = collections.Counter(); seen = collections.defaultdict(set)
    for r in rows("onrr_production_monthly"):
        if r["x_land_class"] == "Federal" and r["value"] and r["ts_utc"][5:7] <= "07":
            y = r["ts_utc"][:4]; v = float(r["value"]); seen[(y, r["entity"])].add(r["ts_utc"][:7])
            if r["entity"].endswith(":gas"):
                g[y] += v
                if ":offshore:" in r["entity"]:
                    off[y] += v
            elif r["entity"].endswith(":oil"):
                o[y] += v
    yy = [y for y in sorted(g) if all(len(seen[(y, e)]) == 7 for e in ("onrr_production:federal:offshore:gas", "onrr_production:federal:onshore:gas"))]
    G = {y: g[y] for y in yy}
    series_years("q1004", G, "gas_mcf")
    for y in yy:
        put("q1004", f"gas_offshore_mcf_{y}", off[y]); put("q1004", f"oil_bbl_{y}", o[y])
    put("q1004", "rank_2026", ranks(G, "2026")[0]); put("q1004", "max_year", ranks(G, "2026")[1]); put("q1004", "change_pct", pct(G["2026"], G["2025"]))
    put("q1004", "oil_change_pct", pct(o["2026"], o["2025"])); put("q1004", "oil_rank_2026", ranks({y: o[y] for y in yy}, "2026")[0])
    put("q1004", "bcf_d_2026", G["2026"] / 1e6 / sum(days(f"2026-{k:02d}") for k in range(1, 8)))


def q1005():
    s, m = jul_ytd(("eia_gas_heat_content:NGA_EPG0_VGTH_NUS_BTUCF", "heat_content"), "eia_gas_heat_content_monthly", 7)
    s = {y: v / 7 for y, v in s.items()}
    series_years("q1005", s, "btu_cf")
    put("q1005", "rank_2026", ranks(s, "2026")[0]); put("q1005", "max_year", ranks(s, "2026")[1]); put("q1005", "min_year", ranks(s, "2026", high=False)[1])
    put("q1005", "change_pct", pct(s["2026"], s["2025"])); put("q1005", "change_btu", s["2026"] - s["2025"])


def q1006():
    put("q1006", "refused", "eia_crude_imports_detail_monthly holds imports by country of origin, port and grade, not by company")
    p = collections.Counter(); oc = collections.Counter(); nm = {}
    for r in rows("eia_crude_imports_detail_monthly"):
        parts = r["entity"].split(":")
        if parts[2].startswith("PT_") and r["value"] and r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "07":
            y = r["ts_utc"][:4]; v = float(r["value"]); p[(y, parts[2])] += v; nm[parts[2]] = r["node"].split(" to ", 1)[1].split(" (Port)")[0]
            if y == "2026":
                oc[(parts[2], parts[1])] += v
    ports = sorted({k for _, k in p})
    for y in YRS:
        put("q1006", f"all_ports_kbbl_{y}", sum(p[(y, k)] for k in ports))
        t_ = max(ports, key=lambda k: (p[(y, k)], k)); put("q1006", f"top_port_{y}", nm[t_]); put("q1006", f"top_port_kbbl_{y}", p[(y, t_)])
    ch = {k: p[("2026", k)] - p[("2025", k)] for k in ports}
    a_ = max(ch, key=lambda k: (ch[k], k)); put("q1006", "top_add_port", nm[a_]); put("q1006", "top_add_kbbl", ch[a_])
    f_ = min(ch, key=lambda k: (ch[k], k)); put("q1006", "top_fall_port", nm[f_]); put("q1006", "top_fall_kbbl", ch[f_])
    t6 = max(ports, key=lambda k: (p[("2026", k)], k)); o6 = {c: v for (k, c), v in oc.items() if k == t6}
    c_ = max(o6, key=lambda c: (o6[c], c)); put("q1006", "top_port_top_origin_2026", c_.replace("CTY_", "")); put("q1006", "top_port_top_origin_kbbl_2026", o6[c_])
    put("q1006", "ports_2026", sum(1 for k in ports if p[("2026", k)] > 0))


def q1007():
    tot = collections.Counter(); per = collections.Counter(); nm = {}; mo = collections.defaultdict(set)
    for r in rows("boem_ogor_lease_production_monthly"):
        if r["variable"] == "oil_production" and r["value"] and r["ts_utc"][5:7] <= "06":
            y = r["ts_utc"][:4]; v = float(r["value"]); tot[y] += v; mo[y].add(r["ts_utc"][:7])
            if y in YRS:
                per[(y, r["entity"])] += v; nm[r["entity"]] = r["node"]
    assert all(len(mo[y]) == 6 for y in YRS)
    al = {y: tot[y] for y in tot if len(mo[y]) == 6}
    for y in sorted(al):
        put("q1007", f"jan_jun_kbbl_{y}", al[y])
    put("q1007", "years", len(al)); put("q1007", "first_year", min(al)); put("q1007", "rank_2026", ranks(al, "2026")[0])
    o = sorted(al, key=lambda y: (-al[y], y)); put("q1007", "second_year", o[1]); put("q1007", "second_kbbl", al[o[1]]); put("q1007", "change_vs_second_pct", pct(al["2026"], al[o[1]]))
    for y in YRS:
        put("q1007", f"total_kbbl_{y}", tot[y]); put("q1007", f"total_kbbl_d_{y}", tot[y] / sum(days(f"{y}-{k:02d}") for k in range(1, 7)))
        e = max((k for yy, k in per if yy == y), key=lambda k: (per[(y, k)], k))
        put("q1007", f"top_lease_{y}", e.split(":")[1]); put("q1007", f"top_lease_kbbl_{y}", per[(y, e)]); put("q1007", f"top_lease_share_pct_{y}", 100 * per[(y, e)] / tot[y])
        put("q1007", f"top_lease_operators_{y}", nm[e])
        put("q1007", f"leases_producing_{y}", sum(1 for (yy, k), v in per.items() if yy == y and v > 0))
        top10 = sorted((v for (yy, k), v in per.items() if yy == y), reverse=True)[:10]; put("q1007", f"top10_share_pct_{y}", 100 * sum(top10) / tot[y])
    put("q1007", "change_pct", pct(tot["2026"], tot["2025"]))


def q1008():
    s, m = jul_ytd(("eia_petroleum_snd:MTTUPUS2", "product_supplied_per_day"), "eia_petroleum_snd_monthly", 7, rate=True)
    series_years("q1008", s, "kbbl_d")
    put("q1008", "rank_2026", ranks(s, "2026")[0]); put("q1008", "max_year", ranks(s, "2026")[1]); put("q1008", "change_pct", pct(s["2026"], s["2025"]))
    for code, tag in (("MGFUPUS2", "gasoline"), ("MDIUPUS2", "distillate"), ("MKJUPUS2", "jet"), ("MNGUPUS2", "hgl")):
        z, _ = jul_ytd((f"eia_petroleum_snd:{code}", "product_supplied_per_day"), "eia_petroleum_snd_monthly", 7, rate=True)
        for y in YRS:
            put("q1008", f"{tag}_kbbl_d_{y}", z[y])
        put("q1008", f"{tag}_change_pct", pct(z["2026"], z["2025"]))


def q1009():
    m = collections.defaultdict(dict)
    for r in rows("eia_padd_crude_pipeline_flows"):
        if r["variable"] == "pipeline_receipts" and r["value"]:
            m[r["entity"]][r["ts_utc"][:7]] = float(r["value"])
    def label(e):
        """EIA's code names the receiving district first: MCRMPP2P31 is the Midwest's (PADD 2) receipts from the Gulf Coast (PADD 3)."""
        c = e.split(":")[1]
        if c.startswith("MCRMP_R"):
            a, b = c[7:].split("_")[0].split("-R")
            return f"{PADD[b[0]]} to {PADD[a[0]]}"
        return f"{PADD[c[8]]} to {PADD[c[6]]}"
    out = {}
    for e in m:
        z = ytd(m[e], 9)
        if "2025" in z and "2026" in z:
            out[e] = z
    for e in sorted(out):
        for y in YRS:
            put("q1009", f"{label(e)}_kbbl_{y}", out[e][y])
    ch = {e: out[e]["2026"] - out[e]["2025"] for e in out}
    t_ = max(ch, key=lambda e: (ch[e], e)); l_ = min(ch, key=lambda e: (ch[e], e))
    put("q1009", "routes", len(out)); put("q1009", "top_add", label(t_)); put("q1009", "top_add_kbbl", ch[t_]); put("q1009", "top_add_pct", pct(out[t_]["2026"], out[t_]["2025"]))
    put("q1009", "top_add_kbbl_d", ch[t_] / 273); put("q1009", "top_fall", label(l_)); put("q1009", "top_fall_kbbl", ch[l_])
    big = max(out, key=lambda e: (out[e]["2026"], e)); put("q1009", "largest_2026", label(big)); put("q1009", "largest_2026_kbbl_d", out[big]["2026"] / 273)


def q1010():
    a, _ = jul_ytd(("eia_crude_quality:MCRAPUS2", "api_gravity"), "eia_crude_quality_monthly", 7)
    s, _ = jul_ytd(("eia_crude_quality:MCRS1US2", "sulfur_content"), "eia_crude_quality_monthly", 7)
    a = {y: v / 7 for y, v in a.items()}; s = {y: v / 7 for y, v in s.items()}
    series_years("q1010", a, "api")
    for y in sorted(s):
        put("q1010", f"sulfur_pct_{y}", s[y])
    put("q1010", "api_rank_2026", ranks(a, "2026")[0]); put("q1010", "api_max_year", ranks(a, "2026")[1]); put("q1010", "api_min_year", ranks(a, "2026", high=False)[1])
    put("q1010", "sulfur_rank_low_2026", ranks(s, "2026", high=False)[0]); put("q1010", "sulfur_min_year", ranks(s, "2026", high=False)[1]); put("q1010", "sulfur_max_year", ranks(s, "2026")[1])
    put("q1010", "api_change", a["2026"] - a["2025"]); put("q1010", "sulfur_change", s["2026"] - s["2025"])


def q1011():
    out = {}
    for code in ("MCRRIP12", "MCRRIP22", "MCRRIP32", "MCRRIP42", "MCRRIP52", "MCRRIUS2"):
        z, _ = jul_ytd((f"eia_refinery_inputs:{code}", "net_input_per_day"), "eia_refinery_inputs_monthly", 7, rate=True)
        out[code] = z
        for y in YRS:
            put("q1011", f"{code}_kbbl_d_{y}", z[y])
    pad = [c for c in out if c != "MCRRIUS2"]
    ch = {c: out[c]["2026"] - out[c]["2025"] for c in pad}
    t_ = max(ch, key=lambda c: (ch[c], c)); l_ = min(ch, key=lambda c: (ch[c], c))
    put("q1011", "top_add", PADD[t_[6]]); put("q1011", "top_add_kbbl_d", ch[t_]); put("q1011", "top_add_pct", pct(out[t_]["2026"], out[t_]["2025"]))
    put("q1011", "top_fall", PADD[l_[6]]); put("q1011", "top_fall_kbbl_d", ch[l_]); put("q1011", "us_change_kbbl_d", out["MCRRIUS2"]["2026"] - out["MCRRIUS2"]["2025"])
    put("q1011", "us_rank_2026", ranks(out["MCRRIUS2"], "2026")[0]); put("q1011", "us_first_year", min(out["MCRRIUS2"]))


def q1012():
    c = collections.Counter(); w = collections.Counter(); mo = collections.defaultdict(set)
    for r in rows("eia_petroleum_exports_by_destination"):
        if r["variable"] == "exports" and r["value"] and r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "07":
            dst, prod = r["entity"].split(":")[1:3]
            if prod not in ("EPC0", "EPP0"):
                continue
            y = r["ts_utc"][:4]; v = float(r["value"])
            if dst == "NUS-Z00":
                w[(y, prod)] += v; mo[y].add(r["ts_utc"][:7])
            else:
                c[(y, r["node"].split(",")[0])] += v
    assert all(len(mo[y]) == 7 for y in YRS)
    for y in YRS:
        put("q1012", f"world_crude_kbbl_{y}", w[(y, "EPC0")]); put("q1012", f"world_products_kbbl_{y}", w[(y, "EPP0")])
    dsts = sorted({d for _, d in c})
    ch = {d: c[("2026", d)] - c[("2025", d)] for d in dsts}
    o = sorted(dsts, key=lambda d: (-ch[d], d))
    for i, d in enumerate(o[:3]):
        put("q1012", f"rise{i + 1}", d); put("q1012", f"rise{i + 1}_kbbl", ch[d]); put("q1012", f"rise{i + 1}_kbbl_2026", c[("2026", d)])
    for i, d in enumerate(o[::-1][:3]):
        put("q1012", f"fall{i + 1}", d); put("q1012", f"fall{i + 1}_kbbl", ch[d])
    for y in YRS:
        t_ = max(dsts, key=lambda d: (c[(y, d)], d)); put("q1012", f"top_dest_{y}", t_); put("q1012", f"top_dest_kbbl_{y}", c[(y, t_)])
    put("q1012", "world_change_pct", pct(w[("2026", "EPC0")] + w[("2026", "EPP0")], w[("2025", "EPC0")] + w[("2025", "EPP0")]))


# ---------------- BA2. Power in America
def q1013():
    for sec in ("98", "99"):
        m = {}
        for r in rows("eia_power_fuel_stocks_monthly"):
            if r["entity"] == f"eia_power_stocks:US:{sec}:COL" and r["value"] and r["ts_utc"][5:7] == "07":
                m[r["ts_utc"][:4]] = float(r["value"])
        tag = "power" if sec == "98" else "all"
        for y in sorted(m):
            put("q1013", f"{tag}_tons_{y}", m[y])
        put("q1013", f"{tag}_years", len(m)); put("q1013", f"{tag}_first_year", min(m))
        put("q1013", f"{tag}_rank_low_2026", ranks(m, "2026", high=False)[0]); put("q1013", f"{tag}_min_year", ranks(m, "2026", high=False)[1])
        put("q1013", f"{tag}_max_year", ranks(m, "2026")[1]); put("q1013", f"{tag}_change_pct", pct(m["2026"], m["2025"]))


def q1014():
    v = set()
    for r in rows("ba_supply_monthly"):
        v.add(r["variable"])
    put("q1014", "refused", "ba_supply_monthly holds each grid's trade and demand, not its generation by fuel")
    put("q1014", "variables_held", ",".join(sorted(v)))


def q1015():
    mw = collections.Counter(); n = collections.Counter(); g = collections.Counter(); ns = collections.Counter(); nsg = collections.Counter()
    for r in rows("eia860m_retired_generators_all"):
        y = (r["status_date"] or "")[:4]
        if not y:
            continue
        v = float(r["nameplate_mw"] or 0); mw[y] += v; n[y] += 1
        w = float(r["net_summer_mw"] or 0); ns[y] += w
        if "2005" <= y <= "2025":
            nsg[(y, r["technology_group"])] += w
        if y in YRS:
            g[(y, r["technology_group"])] += v
    yy = [y for y in sorted(mw) if y <= "2025"]
    for y in yy:
        put("q1015", f"mw_{y}", mw[y]); put("q1015", f"generators_{y}", n[y])
    put("q1015", "first_year", yy[0]); put("q1015", "years", len(yy))
    M = {y: mw[y] for y in yy}; put("q1015", "rank_2025", ranks(M, "2025")[0]); put("q1015", "max_year", ranks(M, "2025")[1]); put("q1015", "min_year", ranks(M, "2025", high=False)[1])
    put("q1015", "change_pct_vs_2024", pct(mw["2025"], mw["2024"]))
    put("q1015", "last_smaller_year", max(y for y in yy if y < "2025" and mw[y] < mw["2025"]))
    put("q1015", "max_mw", max(mw[y] for y in yy))
    # round Y51: net summer capacity, as EIA usually counts retirements, each year and by fuel from 2005
    for y in yy:
        put("q1015", f"ns_mw_{y}", ns[y])
    N = {y: ns[y] for y in yy}
    put("q1015", "ns_last_smaller_year", max(y for y in yy if y < "2025" and ns[y] < ns["2025"])); put("q1015", "ns_change_pct_vs_2024", pct(ns["2025"], ns["2024"]))
    put("q1015", "ns_max_year", ranks(N, "2025")[1]); put("q1015", "ns_max_mw", max(N.values())); put("q1015", "ns_mw_2026_so_far", ns["2026"])
    for (y, k), v in sorted(nsg.items()):
        put("q1015", f"ns_{k}_mw_{y}", v)
    for (y, k), v in sorted(g.items()):
        put("q1015", f"{k}_mw_{y}", v)
    t_ = max((k for y, k in g if y == "2025"), key=lambda k: (g[("2025", k)], k)); put("q1015", "top_group_2025", t_); put("q1015", "top_group_2025_mw", g[("2025", t_)])
    put("q1015", "mw_2026_so_far", mw["2026"]); put("q1015", "generators_2026_so_far", n["2026"])


def q1016():
    m = collections.defaultdict(dict)
    for r in rows("ercot_large_load_status"):
        m[r["variable"]][r["ts_utc"][:10]] = float(r["value"])
    a = m["approved_to_energize_mw"]; p = m["observed_simultaneous_peak_mw"]
    d0, d1 = min(a), max(a)
    put("q1016", "first_report", d0); put("q1016", "last_report", d1); put("q1016", "reports", len(a))
    put("q1016", "approved_mw_first", a[d0]); put("q1016", "approved_mw_last", a[d1]); put("q1016", "approved_change_mw", a[d1] - a[d0])
    mx = max(a, key=lambda k: (a[k], k)); put("q1016", "approved_max_mw", a[mx]); put("q1016", "approved_max_report", mx)
    put("q1016", "peak_mw_first", p[min(p)]); put("q1016", "peak_mw_last", p[max(p)]); mp = max(p, key=lambda k: (p[k], k)); put("q1016", "peak_max_mw", p[mp]); put("q1016", "peak_max_report", mp)
    put("q1016", "peak_share_of_approved_last_pct", 100 * p[max(p)] / a[d1])
    for k, v in m["new_submissions_mw"].items():
        put("q1016", "new_submissions_mw", v); put("q1016", "new_submissions_report", k)
    for k, v in m["new_submissions_count"].items():
        put("q1016", "new_submissions_count", v)
    # round Y51: the non-simultaneous peak, the sum of each approved load's own highest hour, what ERCOT believes is operational
    o = m["observed_nonsimultaneous_peak_mw"]
    for k in sorted(a):
        put("q1016", f"approved_mw_{k}", a[k]); put("q1016", f"sim_mw_{k}", p[k]); put("q1016", f"nonsim_mw_{k}", o[k])
    put("q1016", "nonsim_mw_first", o[d0]); put("q1016", "nonsim_mw_last", o[d1]); put("q1016", "nonsim_change_mw", o[d1] - o[d0])
    mo = max(o, key=lambda k: (o[k], k)); put("q1016", "nonsim_max_mw", o[mo]); put("q1016", "nonsim_max_report", mo)
    put("q1016", "nonsim_share_first_pct", 100 * o[d0] / a[d0]); put("q1016", "nonsim_share_last_pct", 100 * o[d1] / a[d1])
    put("q1016", "approved_change_pct", pct(a[d1], a[d0])); put("q1016", "nonsim_change_pct", pct(o[d1], o[d0]))


# ---------------- BA3. Power and gas abroad
def q1017():
    out = {}
    for e in ("emi:nz", "emi:ni", "emi:si"):
        mm = {}
        for r in rows("emi_nz_generation_demand_monthly"):
            if r["entity"] == e and r["variable"] == "demand" and r["value"]:
                mm[r["ts_utc"][:7]] = float(r["value"])
        out[e] = ytd(mm, 9)
    s = out["emi:nz"]
    series_years("q1017", s, "demand_mwh")
    put("q1017", "rank_2026", ranks(s, "2026")[0]); put("q1017", "max_year", ranks(s, "2026")[1]); put("q1017", "change_pct", pct(s["2026"], s["2025"]))
    for e in ("emi:ni", "emi:si"):
        put("q1017", f"{e[4:]}_change_pct", pct(out[e]["2026"], out[e]["2025"]))
        for y in YRS:
            put("q1017", f"{e[4:]}_demand_mwh_{y}", out[e][y])


def q1018():
    m = {}
    for r in rows("eurostat_gas_balance_monthly"):
        if r["x_geo_code"] == "EU27_2020" and r["variable"] == "inland_consumption_observed" and r["value"]:
            m[r["ts_utc"][:7]] = float(r["value"])
    last = max(m); mm = int(last[5:7]); put("q1018", "last_month", last)
    s = ytd(m, mm)
    series_years("q1018", s, "mwh")
    put("q1018", "rank_2026", ranks(s, "2026")[0]); put("q1018", "max_year", ranks(s, "2026")[1]); put("q1018", "min_year", ranks(s, "2026", high=False)[1])
    put("q1018", "change_pct", pct(s["2026"], s["2025"])); put("q1018", "change_pct_vs_2021", pct(s["2026"], s["2021"])); put("q1018", "bcm_2026", s["2026"] / 1e6 / 10.55)


def q1019():
    d = collections.defaultdict(dict)
    for r in rows("energy_charts_southeast_europe_daily"):
        if r["entity"].endswith(":solar") and r["variable"] == "public_net_energy" and r["value"] and r["ts_utc"][5:10] <= "10-22":
            d[r["entity"].split(":")[1]][r["ts_utc"][:10]] = float(r["value"])
    for c in sorted(d):
        # only the calendar days held in both years: Romania's 2026 lacks some days
        both = sorted({k[5:] for k in d[c] if k[:4] == "2025"} & {k[5:] for k in d[c] if k[:4] == "2026"})
        tot = collections.Counter()
        for y in YRS:
            tot[y] = sum(d[c][f"{y}-{md}"] for md in both)
            put("q1019", f"{c}_mwh_{y}", tot[y]); put("q1019", f"{c}_days_held_{y}", sum(1 for k in d[c] if k[:4] == y))
        put("q1019", f"{c}_days_compared", len(both))
        put("q1019", f"{c}_change_mwh", tot["2026"] - tot["2025"]); put("q1019", f"{c}_change_pct", pct(tot["2026"], tot["2025"]))
    cs = sorted(d); ch = {c: R2["q1019"][f"{c}_change_mwh"] for c in cs}
    t_ = max(ch, key=lambda c: (ch[c], c)); put("q1019", "countries", ",".join(cs)); put("q1019", "top_add", t_); put("q1019", "top_add_mwh", ch[t_])
    p_ = {c: R2["q1019"][f"{c}_change_pct"] for c in cs}; b_ = max(p_, key=lambda c: (p_[c], c)); put("q1019", "top_pct", b_); put("q1019", "top_pct_value", p_[b_])


def q1020():
    cap = collections.Counter(); n = collections.Counter(); tech = collections.Counter(); vin = set()
    for r in rows("desnz_uk_power_stations"):
        v = float(r["capacity_mw"] or 0); cap[r["primary_fuel"]] += v; n[r["primary_fuel"]] += 1; tech[r["technology"]] += v; vin.add(r["status_date"])
    for k in sorted(cap):
        put("q1020", f"fuel_{k}_mw", cap[k]); put("q1020", f"fuel_{k}_stations", n[k])
    for k in sorted(tech):
        put("q1020", f"technology_{k}_mw", tech[k])
    t_ = max(cap, key=lambda k: (cap[k], k)); put("q1020", "top_fuel", t_); put("q1020", "top_fuel_mw", cap[t_]); put("q1020", "total_mw", sum(cap.values()))
    put("q1020", "stations", sum(n.values())); put("q1020", "coal_stations", sum(v for k, v in n.items() if "coal" in k.lower())); put("q1020", "status_dates", ",".join(sorted(vin)))


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1001, 1021)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBA.json")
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
    open(os.path.join(HERE, "count_check_ba.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
