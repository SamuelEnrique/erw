"""Chain 920, Part AY, route 2: the headline figures of q961 to q980 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAY.json).

Written from questions_ay.md and the tables' shapes (runs/c920/shapes_ay1.txt, shapes_ay2.txt and runs/c920/probe_ay.py, read after
the questions were committed) before route 1's code was written. Each question's span is the one it names, against the same span
of 2025 and, where the table holds them, of every year held. Monthly rates in thousand barrels a day are weighted by each month's days.
Refused as asked, by name:
- q970: eia_refinery_weekly holds refinery inputs (crude, gasoline blending components, ethanol), no gasoline produced.
- q975: emi_nz_generation_demand_monthly holds New Zealand's generation and demand in total and by island, no source.
- q976: destatis_de_electricity_monthly holds July 2026 alone; nothing of 2025.
Answered in part, by name:
- q961: imports by country of origin (EIA's monthly series MCRIM<country>2), January to September of each year from 1973.
- q962: EIA's average cost of fossil fuel delivered to power plants, the simple mean of the monthly figures (the table holds no
  quantities to weight them), USD per MMBtu; the table begins in 2019.
- q963: exports of propane (EIA product EPLLPA), January to July, to countries (the U.S. total series beside, for a check).
- q964: crude oil including lease condensate (EIA product 57), countries only (x_area country); January to June, the newest month held.
- q965: marketed production by state (EIA's N9050<state>); the federal offshore Gulf is not a state and is left out.
- q968: crude oil moved by rail between the five PADD regions of the US (receipts), not imports by rail from Canada.
- q969: January to September, the months every stream holds in 2026; first purchase prices, landed and free-on-board costs and
  refiners' acquisition costs are each a stream's own measure, named by EIA.
- q971: EIA's daily estimate of the US nuclear fleet's capacity out of service, 1 to 16 December of each year from 2007.
- q972: the table holds the industrial and commercial sectors only (EIA's TNICBUS and TNCCBUS, total energy consumed by the sector);
  homes and transport are not in it.
- q973: Alberta internal load, hours in Mountain Standard Time (UTC less 7 hours), 1 January to 22 October, the whole days held.
- q974: the Bonneville Power Administration's balancing authority, hydro generation each hour (MW, so MWh), UTC days.
- q980: BCRP's national total (bcrp_pe:total) for Peru; the 24 regions beside it, their sum checked against it.
- q977: Energy-Charts' public net production of Austria, Switzerland and Czechia (the three central European countries it holds),
  hourly MW, UTC days to 21 October.

Usage: python count_csv_ay.py [--only q961,q962,...]   Writes count_check_ay.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_ay_cache.json).
"""
import calendar, collections, csv, datetime, json, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_ay_cache.json"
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


def shift(ts, hours):
    t = datetime.datetime.strptime(ts[:16], "%Y-%m-%dT%H:%M") + datetime.timedelta(hours=hours)
    return t.strftime("%Y-%m-%dT%H:%M")


def ytd(monthly, last_mm, years=None):
    """monthly: {ym: value}; the sum over months 01..last_mm of each year that holds all of them."""
    out = {}
    for y in sorted({k[:4] for k in monthly}):
        ks = [f"{y}-{m:02d}" for m in range(1, int(last_mm) + 1)]
        if all(k in monthly for k in ks) and (years is None or y in years):
            out[y] = sum(monthly[k] for k in ks)
    return out


# ---------------- AY1. Fuel bought and sold
def q961():
    ca = {}; us = {}
    for r in rows("eia_crude_imports_by_country"):
        if r["value"] and r["entity"] in ("eia:MCRIMUSCA2", "eia:MCRIMUS2"):
            ym = r["ts_utc"][:7]; v = float(r["value"]) * days(ym)
            (ca if r["entity"].endswith("CA2") else us)[ym] = v
    c = ytd(ca, 9); u = ytd(us, 9); ys = sorted(set(c) & set(u))
    sh = {y: 100 * c[y] / u[y] for y in ys}
    put("q961", "first_year", ys[0]); put("q961", "years", len(ys))
    for y in ys:
        put("q961", f"canada_share_pct_{y}", sh[y])
    for y in YRS:
        put("q961", f"canada_kbbl_d_{y}", c[y] / sum(days(f"{y}-{m:02d}") for m in range(1, 10))); put("q961", f"total_kbbl_d_{y}", u[y] / sum(days(f"{y}-{m:02d}") for m in range(1, 10)))
    put("q961", "record_year", max(ys, key=lambda y: (sh[y], y))); put("q961", "rank_2026", sorted(ys, key=lambda y: -sh[y]).index("2026") + 1)
    put("q961", "share_change_pt", sh["2026"] - sh["2025"])


def q962():
    v = collections.defaultdict(dict)
    for r in rows("eia_power_plant_fuel_costs"):
        if r["value"] and r["entity"] in ("eia:plant_fuel_cost:US:NG", "eia:plant_fuel_cost:US:COW") and r["variable"] == "cost_per_mmbtu":
            v[r["entity"].split(":")[-1]][r["ts_utc"][:7]] = float(r["value"])
    for fu in ("NG", "COW"):
        ys = sorted({k[:4] for k in v[fu] if all(f"{k[:4]}-{m:02d}" in v[fu] for m in range(1, 10))})
        for y in ys:
            put("q962", f"{fu}_usd_mmbtu_{y}", statistics.mean(v[fu][f"{y}-{m:02d}"] for m in range(1, 10)))
        put("q962", f"{fu}_change_pct", pct(R2["q962"][f"{fu}_usd_mmbtu_2026"], R2["q962"][f"{fu}_usd_mmbtu_2025"]))
        put("q962", f"{fu}_years", len(ys)); put("q962", f"{fu}_max_year", max(ys, key=lambda y: (R2["q962"][f"{fu}_usd_mmbtu_{y}"], y)))
        put("q962", f"{fu}_sep_2026", v[fu]["2026-09"]); put("q962", f"{fu}_sep_2025", v[fu]["2025-09"])
    put("q962", "gas_over_coal_2026", R2["q962"]["NG_usd_mmbtu_2026"] / R2["q962"]["COW_usd_mmbtu_2026"])


def q963():
    tot = collections.Counter(); by = collections.defaultdict(collections.Counter); nm = {}
    for r in rows("eia_petroleum_exports_by_destination"):
        if r["value"] and r["entity"].endswith(":EPLLPA") and r["variable"] == "exports" and r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "07":
            y = r["ts_utc"][:4]; x = float(r["value"])
            if r["entity"] == "eia_petroleum_exports:NUS-Z00:EPLLPA":
                tot[y] += x
            else:
                c = r["node"].split(",")[0]; by[y][c] += x
    for y in YRS:
        put("q963", f"total_kbbl_{y}", tot[y]); put("q963", f"countries_sum_kbbl_{y}", sum(by[y].values())); put("q963", f"countries_{y}", sum(1 for c in by[y] if by[y][c] > 0))
        top = max(by[y], key=lambda c: (by[y][c], c)); put("q963", f"top_country_{y}", top); put("q963", f"top_kbbl_{y}", by[y][top]); put("q963", f"top_share_pct_{y}", 100 * by[y][top] / tot[y])
        for c in ("JPN", "CHN", "KOR", "IND", "MEX", "CAN"):
            put("q963", f"{c}_kbbl_{y}", by[y][c])
    put("q963", "total_change_pct", pct(tot["2026"], tot["2025"]))
    put("q963", "CHN_change_pct", pct(by["2026"]["CHN"], by["2025"]["CHN"])); put("q963", "JPN_change_pct", pct(by["2026"]["JPN"], by["2025"]["JPN"]))
    ch = {c: by["2026"][c] - by["2025"][c] for c in set(by["2026"]) | set(by["2025"])}
    put("q963", "top_rise_country", max(ch, key=lambda c: (ch[c], c))); put("q963", "top_rise_kbbl", max(ch.values()))
    put("q963", "top_fall_country", min(ch, key=lambda c: (ch[c], c))); put("q963", "top_fall_kbbl", min(ch.values()))


def q964():
    v = collections.defaultdict(dict); nm = {}; last = "0"
    for r in rows("eia_world_oil_monthly"):
        if r["value"] and r["entity"].endswith(":57") and r["variable"] == "production":
            c = r["entity"].split(":")[1]
            if r["x_area"] == "country" or c == "WORL":
                v[c][r["ts_utc"][:7]] = float(r["value"]); nm[c] = r["node"].split(",")[0]
                last = max(last, r["ts_utc"][:7]) if c == "USA" else last
    put("q964", "last_month", last); mm = int(last[5:7])
    dd = {y: sum(days(f"{y}-{m:02d}") for m in range(1, mm + 1)) for y in YRS}
    avg = {}
    for c in v:
        if all(f"{y}-{m:02d}" in v[c] for y in YRS for m in range(1, mm + 1)):
            avg[c] = {y: sum(v[c][f"{y}-{m:02d}"] * days(f"{y}-{m:02d}") for m in range(1, mm + 1)) / dd[y] for y in YRS}
    cs = [c for c in avg if c != "WORL"]
    put("q964", "countries", len(cs))
    ch = {c: avg[c]["2026"] - avg[c]["2025"] for c in cs}
    order = sorted(cs, key=lambda c: (-ch[c], c))
    for i, c in enumerate(order[:5]):
        put("q964", f"rise{i + 1}_country", nm[c]); put("q964", f"rise{i + 1}_kbbl_d", ch[c]); put("q964", f"rise{i + 1}_2026_kbbl_d", avg[c]["2026"])
    for i, c in enumerate(order[::-1][:3]):
        put("q964", f"fall{i + 1}_country", nm[c]); put("q964", f"fall{i + 1}_kbbl_d", ch[c])
    for c in ("USA", "SAU", "RUS", "CAN", "GUY", "BRA", "WORL"):
        for y in YRS:
            put("q964", f"{c}_kbbl_d_{y}", avg[c][y])
    put("q964", "world_change_kbbl_d", avg["WORL"]["2026"] - avg["WORL"]["2025"])
    # Round Y49 (Y43): the fall month by month, the eight Gulf producers, and how it ranks in the whole record from 1973.
    w = v["WORL"]; ks = sorted(w); GULF = ("IRQ", "SAU", "KWT", "ARE", "QAT", "IRN", "OMN", "BHR")
    put("q964", "world_first_month", ks[0])
    for k in ks:
        if k >= "2025-01":
            put("q964", f"world_kbbl_d_{k}", w[k]); put("q964", f"gulf8_kbbl_d_{k}", sum(v[c][k] for c in GULF))
    for c in GULF:
        for k in ("2026-02", "2026-05", "2026-06"):
            put("q964", f"{c}_kbbl_d_{k}", v[c][k])
    tr = sorted((w[ks[i]] - w[ks[i - 3]], ks[i - 3], ks[i]) for i in range(3, len(ks)))
    put("q964", "fall3m_1_kbbl_d", tr[0][0]); put("q964", "fall3m_1_from", tr[0][1]); put("q964", "fall3m_1_to", tr[0][2])
    t2 = [t for t in tr if t[1][:4] != tr[0][1][:4]][0]
    put("q964", "fall3m_other_year_kbbl_d", t2[0]); put("q964", "fall3m_other_year_from", t2[1]); put("q964", "fall3m_other_year_to", t2[2])
    mo = sorted((w[ks[i]] - w[ks[i - 1]], ks[i]) for i in range(1, len(ks)))
    for i in range(2):
        put("q964", f"fall1m_{i + 1}_kbbl_d", mo[i][0]); put("q964", f"fall1m_{i + 1}_month", mo[i][1])
    put("q964", "may_2026_lowest_since", max(k for k in ks if k < "2026-05" and w[k] <= w["2026-05"]))
    g = {k: sum(v[c][k] for c in GULF) for k in ("2026-02", "2026-05")}
    put("q964", "gulf8_feb_may_change_kbbl_d", g["2026-05"] - g["2026-02"])
    put("q964", "rest_feb_may_change_kbbl_d", (w["2026-05"] - g["2026-05"]) - (w["2026-02"] - g["2026-02"]))

    def h1(y):
        ms = [f"{y}-{m:02d}" for m in range(1, 7)]
        return sum(w[m] * days(m) for m in ms) / sum(days(m) for m in ms) if all(m in w for m in ms) else None
    hc = {y: h1(str(y)) - h1(str(y - 1)) for y in range(1974, 2027) if h1(str(y)) is not None and h1(str(y - 1)) is not None}
    put("q964", "h1_years_compared", len(hc)); put("q964", "h1_rank_2026", sorted(hc, key=lambda y: hc[y]).index(2026) + 1)
    put("q964", "h1_larger_falls", ",".join(str(y) for y in sorted(hc) if hc[y] < hc[2026]))
    put("q964", "h1_change_2020_kbbl_d", hc[2020])


def q965():
    v = collections.defaultdict(collections.Counter); nm = {}
    for r in rows("eia_gas_production_state_monthly"):
        if r["value"] and r["variable"] == "marketed_production" and r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "07":
            g = r["geo"]
            if g.startswith("US-") or r["entity"].endswith("N9050US"):
                k = g if g.startswith("US-") else "US"
                v[k][r["ts_utc"][:4]] += float(r["value"]); nm[k] = r["node"].split(" Natural Gas")[0]
    sts = [s for s in v if s != "US" and v[s]["2025"] > 0 and v[s]["2026"] > 0]
    put("q965", "states", len(sts))
    for y in YRS:
        put("q965", f"us_mmcf_{y}", v["US"][y]); put("q965", f"states_sum_mmcf_{y}", sum(v[s][y] for s in sts))
    put("q965", "us_change_pct", pct(v["US"]["2026"], v["US"]["2025"]))
    ch = {s: v[s]["2026"] - v[s]["2025"] for s in sts}
    order = sorted(sts, key=lambda s: (-ch[s], s))
    for i, s in enumerate(order[:3]):
        put("q965", f"rise{i + 1}_state", nm[s]); put("q965", f"rise{i + 1}_mmcf", ch[s]); put("q965", f"rise{i + 1}_pct", pct(v[s]["2026"], v[s]["2025"]))
    for i, s in enumerate(order[::-1][:2]):
        put("q965", f"fall{i + 1}_state", nm[s]); put("q965", f"fall{i + 1}_mmcf", ch[s])
    put("q965", "top_state_2026", nm[max(sts, key=lambda s: (v[s]["2026"], s))])
    for s in ("US-TX", "US-PA", "US-LA", "US-WV", "US-NM"):
        for y in YRS:
            put("q965", f"{s}_mmcf_{y}", v[s][y])


def q966():
    m = {}
    for r in rows("eia_ngl_production_monthly"):
        if r["value"] and r["entity"] == "eia_ngl_production:M_EPL2_FPF_NUS_MBBL":
            m[r["ts_utc"][:7]] = float(r["value"])
    s = ytd(m, 7); ys = sorted(s)
    put("q966", "first_year", ys[0]); put("q966", "years", len(ys))
    for y in ys:
        put("q966", f"kbbl_{y}", s[y])
    put("q966", "record_year", max(ys, key=lambda y: (s[y], y))); put("q966", "change_pct", pct(s["2026"], s["2025"]))
    put("q966", "kbbl_d_2026", s["2026"] / sum(days(f"2026-{k:02d}") for k in range(1, 8))); put("q966", "kbbl_d_2025", s["2025"] / sum(days(f"2025-{k:02d}") for k in range(1, 8)))
    put("q966", "kbbl_2016", s["2016"]); put("q966", "times_2016", s["2026"] / s["2016"])


def q967():
    m = {}
    for r in rows("eia_oxygenate_production_monthly"):
        if r["value"] and r["entity"] == "eia_oxygenate_production:M_EPOOXE_YOP_NUS_1":
            m[r["ts_utc"][:7]] = float(r["value"])
    s = ytd(m, 7); ys = sorted(s)
    put("q967", "first_year", ys[0]); put("q967", "years", len(ys))
    for y in ys:
        put("q967", f"kbbl_{y}", s[y])
    put("q967", "record_year", max(ys, key=lambda y: (s[y], y))); put("q967", "change_pct", pct(s["2026"], s["2025"]))
    put("q967", "rank_2026", sorted(ys, key=lambda y: -s[y]).index("2026") + 1)
    put("q967", "kbbl_d_2026", s["2026"] / sum(days(f"2026-{k:02d}") for k in range(1, 8)))


def q968():
    m = collections.Counter(); seen = collections.defaultdict(set)
    for r in rows("eia_padd_rail_barge_movements_monthly"):
        if r["value"] and re.match(r"eia_padd_movements:ESM_EPC0_RAIL_R\d0-R\d0_MBBL$", r["entity"]):
            m[r["ts_utc"][:7]] += float(r["value"]); seen[r["ts_utc"][:7]].add(r["entity"])
    s = ytd(m, 7); ys = sorted(s)
    put("q968", "first_year", ys[0]); put("q968", "years", len(ys))
    for y in ys:
        put("q968", f"kbbl_{y}", s[y])
    put("q968", "peak_year", max(ys, key=lambda y: (s[y], y))); put("q968", "low_year", min(ys, key=lambda y: (s[y], y)))
    put("q968", "change_pct", pct(s["2026"], s["2025"])); put("q968", "share_of_peak_pct", 100 * s["2026"] / max(s.values()))
    put("q968", "kbbl_d_2026", s["2026"] / sum(days(f"2026-{k:02d}") for k in range(1, 8)))
    rr = collections.Counter()
    for r in rows("eia_padd_rail_barge_movements_monthly"):
        if r["value"] and re.match(r"eia_padd_movements:ESM_EPC0_RAIL_R\d0-R\d0_MBBL$", r["entity"]) and r["ts_utc"][:4] == "2026" and r["ts_utc"][5:7] <= "07":
            rr[r["node"]] += float(r["value"])
    top = max(rr, key=lambda k: (rr[k], k)); put("q968", "top_route_2026", top); put("q968", "top_route_kbbl_2026", rr[top])


def q969():
    v = collections.defaultdict(dict); nm = {}
    for r in rows("eia_crude_stream_prices"):
        if r["value"]:
            v[(r["entity"], r["variable"])][r["ts_utc"][:7]] = float(r["value"]); nm[(r["entity"], r["variable"])] = r["node"]
    avg = {}
    for k, s in v.items():
        if all(f"{y}-{m:02d}" in s for y in YRS for m in range(1, 10)):
            avg[k] = {y: statistics.mean(s[f"{y}-{m:02d}"] for m in range(1, 10)) for y in YRS}
    put("q969", "streams", len(avg))
    ch = {k: pct(avg[k]["2026"], avg[k]["2025"]) for k in avg}
    lo = min(ch, key=lambda k: (ch[k], k)); hi = max(ch, key=lambda k: (ch[k], k))
    put("q969", "least_rise_stream", f"{nm[lo]} ({lo[1]})"); put("q969", "least_rise_pct", ch[lo])
    put("q969", "most_rise_stream", f"{nm[hi]} ({hi[1]})"); put("q969", "most_rise_pct", ch[hi])
    put("q969", "streams_fell", sum(1 for k in ch if ch[k] < 0))
    for e, var, tag in (("eia:F003048623", "first_purchase_price", "wti"), ("eia:R0000____3", "refiner_acquisition_cost", "rac"), ("eia:ICA2440008", "landed_cost", "bow_river"),
                        ("eia:F005071__3", "first_purchase_price", "ans")):
        for y in YRS:
            put("q969", f"{tag}_usd_{y}", avg[(e, var)][y])
        put("q969", f"{tag}_change_pct", ch[(e, var)])
    w = v[("eia:F003048623", "first_purchase_price")]
    put("q969", "wti_sep_2026", w["2026-09"]); put("q969", "wti_sep_2025", w["2025-09"])
    put("q969", "wti_max_month", max(w, key=lambda k: (w[k], k))); put("q969", "wti_max_usd", max(w.values())); put("q969", "wti_first_month", min(w))


def q970():
    vs = sorted({r["node"] for r in rows("eia_refinery_weekly") if r["node"].startswith("U.S.")})
    put("q970", "refused", "eia_refinery_weekly holds refinery inputs, no gasoline produced"); put("q970", "us_series", len(vs))


# ---------------- AY2. Power at home
def q971():
    v = collections.defaultdict(dict)
    for r in rows("eia_nuclear_outages_daily"):
        if r["value"]:
            v[r["variable"]][r["ts_utc"][:10]] = float(r["value"])
    last = max(v["outage"]); put("q971", "last_day", last)
    ys = sorted({d[:4] for d in v["outage"]})
    mo = {}; sh = {}; cap = {}
    for y in ys:
        ds = [f"{y}-12-{d:02d}" for d in range(1, 17)]
        if all(d in v["outage"] and d in v["capacity"] and d in v["outage_share"] for d in ds):
            mo[y] = statistics.mean(v["outage"][d] for d in ds); sh[y] = 100 * statistics.mean(v["outage_share"][d] for d in ds); cap[y] = statistics.mean(v["capacity"][d] for d in ds)
    yy = sorted(mo); put("q971", "years", len(yy)); put("q971", "first_year", yy[0])
    for y in yy:
        put("q971", f"outage_mw_{y}", mo[y]); put("q971", f"outage_pct_{y}", sh[y]); put("q971", f"capacity_mw_{y}", cap[y])
    put("q971", "rank_low_2026", sorted(yy, key=lambda y: mo[y]).index("2026") + 1)
    put("q971", "lowest_year", min(yy, key=lambda y: (mo[y], y))); put("q971", "highest_year", max(yy, key=lambda y: (mo[y], y)))
    put("q971", "mean_other_years_mw", statistics.mean(mo[y] for y in yy if y != "2026"))
    put("q971", "max_day_2026", max((d for d in v["outage"] if d.startswith("2026-12") and d <= "2026-12-16"), key=lambda d: (v["outage"][d], d)))
    put("q971", "max_day_2026_mw", v["outage"][R2["q971"]["max_day_2026"]])
    put("q971", "min_day_2026_mw", min(v["outage"][d] for d in v["outage"] if "2026-12-01" <= d <= "2026-12-16"))


def q972():
    m = collections.defaultdict(dict)
    for r in rows("eia_sector_energy_consumption_monthly"):
        if r["value"]:
            m[r["entity"]][r["ts_utc"][:7]] = float(r["value"])
    for e, tag in (("eia:TNICBUS", "industrial"), ("eia:TNCCBUS", "commercial"), ("eia:TEICBUS", "industrial_end_use"), ("eia:TECCBUS", "commercial_end_use"),
                   ("eia:ESICBUS", "industrial_electricity"), ("eia:ESCCBUS", "commercial_electricity")):
        s = ytd(m[e], 8, YRS)
        for y in YRS:
            put("q972", f"{tag}_tbtu_{y}", s[y])
        put("q972", f"{tag}_change_pct", pct(s["2026"], s["2025"]))
    put("q972", "last_month", max(m["eia:TNICBUS"]))
    put("q972", "more", "industrial" if R2["q972"]["industrial_tbtu_2026"] - R2["q972"]["industrial_tbtu_2025"] > R2["q972"]["commercial_tbtu_2026"] - R2["q972"]["commercial_tbtu_2025"] else "commercial")


def q973():
    v = {}
    for r in rows("aeso_alberta_load_hourly"):
        if r["variable"] == "ail_demand" and r["value"]:
            lt = shift(r["ts_utc"], -7)
            if lt[:4] in YRS and lt[5:10] <= "10-22":
                v[lt[:13]] = float(r["value"])
    for y in YRS:
        ks = [k for k in v if k[:4] == y]; top = max(ks, key=lambda k: (v[k], k))
        put("q973", f"peak_mw_{y}", v[top]); put("q973", f"peak_hour_mst_{y}", top); put("q973", f"hours_{y}", len(ks)); put("q973", f"mean_mw_{y}", statistics.mean(v[k] for k in ks))
        put("q973", f"energy_mwh_{y}", sum(v[k] for k in ks))
    put("q973", "peak_change_pct", pct(R2["q973"]["peak_mw_2026"], R2["q973"]["peak_mw_2025"])); put("q973", "mean_change_pct", pct(R2["q973"]["mean_mw_2026"], R2["q973"]["mean_mw_2025"]))


def q974():
    v = collections.defaultdict(collections.Counter); n = collections.Counter()
    for r in rows("bpa_ba_hourly"):
        if r["value"] and r["ts_utc"][5:10] <= "10-22":
            y = r["ts_utc"][:4]; v[y][r["variable"]] += float(r["value"])
            if r["variable"] == "hydro_generation":
                n[y] += 1
    ys = sorted(y for y in v if n[y] > 0)
    for y in ys:
        put("q974", f"hydro_mwh_{y}", v[y]["hydro_generation"]); put("q974", f"hours_{y}", n[y])
    for y in YRS:
        for k in ("load", "wind_generation", "nuclear_generation", "net_interchange"):
            put("q974", f"{k}_mwh_{y}", v[y][k])
    put("q974", "hydro_change_pct", pct(v["2026"]["hydro_generation"], v["2025"]["hydro_generation"]))
    put("q974", "lowest_year", min(ys, key=lambda y: (v[y]["hydro_generation"], y))); put("q974", "years", len(ys))
    put("q974", "net_export_change_pct", pct(v["2026"]["net_interchange"], v["2025"]["net_interchange"]))


# ---------------- AY3. Power abroad
def q975():
    vs = sorted({r["variable"] for r in rows("emi_nz_generation_demand_monthly")})
    put("q975", "refused", "emi_nz_generation_demand_monthly holds no source"); put("q975", "variables", ",".join(vs))


def q976():
    ms = sorted({r["ts_utc"][:7] for r in rows("destatis_de_electricity_monthly")})
    put("q976", "refused", "destatis_de_electricity_monthly holds July 2026 alone"); put("q976", "months", ",".join(ms))


def q977():
    v = collections.defaultdict(collections.Counter); tot = collections.defaultdict(collections.Counter)
    for r in rows("energy_charts_central_europe"):
        d = r["ts_utc"][:10]
        if r["value"] and r["variable"] == "public_net_power" and d[:4] in YRS and d[5:] <= "10-21":
            c, t = r["entity"].split(":")[1:3]; x = float(r["value"])
            if t == "solar":
                v[c][d[:4]] += x
            if "consumption" not in t:
                tot[c][d[:4]] += x
    for c in sorted(v):
        for y in YRS:
            put("q977", f"{c}_solar_mwh_{y}", v[c][y]); put("q977", f"{c}_solar_share_pct_{y}", 100 * v[c][y] / tot[c][y])
        put("q977", f"{c}_change_pct", pct(v[c]["2026"], v[c]["2025"]))
    top = max(v, key=lambda c: (pct(v[c]["2026"], v[c]["2025"]), c)); put("q977", "top_country", top)
    put("q977", "top_add_country", max(v, key=lambda c: (v[c]["2026"] - v[c]["2025"], c)))


def q978():
    m = collections.defaultdict(dict)
    for r in rows("bfe_switzerland_electricity_monthly"):
        if r["value"]:
            m[r["variable"]][r["ts_utc"][:7]] = float(r["value"])
    imp = ytd(m["imports"], 8); exp_ = ytd(m["exports"], 8); use = ytd(m["national_consumption"], 8); nuc = ytd(m["nuclear_generation"], 8)
    sto = ytd(m["storage_hydro_generation"], 8); ror = ytd(m["run_of_river_generation"], 8); sol = ytd(m["solar_generation"], 8)
    ys = sorted(set(imp) & set(exp_)); net = {y: imp[y] - exp_[y] for y in ys}
    put("q978", "first_year", ys[0]); put("q978", "years", len(ys))
    for y in ys:
        put("q978", f"net_import_mwh_{y}", net[y])
    for y in YRS:
        put("q978", f"imports_mwh_{y}", imp[y]); put("q978", f"exports_mwh_{y}", exp_[y]); put("q978", f"use_mwh_{y}", use[y]); put("q978", f"nuclear_mwh_{y}", nuc[y])
        put("q978", f"hydro_mwh_{y}", sto[y] + ror[y]); put("q978", f"solar_mwh_{y}", sol[y])
    put("q978", "net_export_years", sum(1 for y in ys if net[y] < 0)); put("q978", "most_net_export_year", min(ys, key=lambda y: (net[y], y)))
    put("q978", "rank_net_export_2026", sorted(ys, key=lambda y: net[y]).index("2026") + 1)
    for y in YRS:
        put("q978", f"net_import_months_{y}", ",".join(f"{y}-{k:02d}" for k in range(1, 9) if m["imports"][f"{y}-{k:02d}"] > m["exports"][f"{y}-{k:02d}"]))


def q979():
    v = collections.defaultdict(collections.Counter)
    for r in rows("dfe_ni_electricity_monthly"):
        if r["value"] and r["ts_utc"][5:7] <= "06":
            v[r["ts_utc"][:4]][(r["entity"].split(":")[-1], r["variable"])] += float(r["value"])
    ys = sorted(y for y in v if ("wind", "renewable_generation") in v[y])
    for y in ys:
        gen = v[y][("total", "renewable_generation")] + v[y][("total", "non_renewable_generation")]
        put("q979", f"wind_share_pct_{y}", 100 * v[y][("wind", "renewable_generation")] / gen); put("q979", f"wind_mwh_{y}", v[y][("wind", "renewable_generation")])
        put("q979", f"generation_mwh_{y}", gen); put("q979", f"renewable_share_pct_{y}", 100 * v[y][("total", "renewable_generation")] / gen)
        put("q979", f"net_imports_mwh_{y}", v[y][("total", "net_imports")])
    put("q979", "first_year", ys[0]); put("q979", "wind_change_pct", pct(R2["q979"]["wind_mwh_2026"], R2["q979"]["wind_mwh_2025"]))
    put("q979", "wind_share_max_year", max(ys, key=lambda y: (R2["q979"][f"wind_share_pct_{y}"], y))); put("q979", "wind_share_min_year", min(ys, key=lambda y: (R2["q979"][f"wind_share_pct_{y}"], y)))


def q980():
    m = collections.defaultdict(collections.Counter); reg = collections.defaultdict(collections.Counter)
    for r in rows("bcrp_peru_electricity_monthly"):
        if r["value"] and r["variable"] == "production":
            if r["entity"] == "bcrp_pe:total":
                m[r["ts_utc"][:4]][r["ts_utc"][5:7]] += float(r["value"])
            elif r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "06":
                reg[r["entity"]][r["ts_utc"][:4]] += float(r["value"])
    ys = sorted(y for y in m if all(f"{k:02d}" in m[y] for k in range(1, 7)))
    s = {y: sum(m[y][f"{k:02d}"] for k in range(1, 7)) for y in ys}
    put("q980", "first_year", ys[0]); put("q980", "years", len(ys))
    for y in ys:
        put("q980", f"mwh_{y}", s[y])
    put("q980", "change_pct", pct(s["2026"], s["2025"])); put("q980", "record_year", max(ys, key=lambda y: (s[y], y)))
    put("q980", "regions", len(reg)); put("q980", "regions_sum_mwh_2026", sum(reg[e]["2026"] for e in reg))
    top = max(reg, key=lambda e: (reg[e]["2026"], e)); put("q980", "top_region", top); put("q980", "top_region_share_pct", 100 * reg[top]["2026"] / s["2026"])
    ch = {e: reg[e]["2026"] - reg[e]["2025"] for e in reg}; put("q980", "top_rise_region", max(ch, key=lambda e: (ch[e], e))); put("q980", "top_rise_mwh", max(ch.values()))


ALL = {f"q{k}": globals()[f"q{k}"] for k in range(961, 981)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersAY.json")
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
    open(os.path.join(HERE, "count_check_ay.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
