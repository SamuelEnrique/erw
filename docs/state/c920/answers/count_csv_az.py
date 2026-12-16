"""Chain 920, Part AZ, route 2: the headline figures of q981 to q1000 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAZ.json).

Written from questions_az.md and the tables' shapes (runs/c920/shapes_az1.txt to shapes_az3.txt and runs/c920/probe_az1.txt to
probe_az4.txt, read after the questions were committed) before route 1's code was written. Each question's span is the one it
names, against the same span of 2025 and, where the table holds them, of every year held. Monthly rates are weighted by each
month's days. Rounding is left to the sentences.
Refused as asked, by name:
- q987: rrc_lease_production_monthly holds the leases of one county, Martin County; no other Texas county is held. Martin County's
  oil, January to July, is given instead.
Answered in part, by name:
- q982: the table holds wildfires of 1,000 acres or more (the smallest held is 1,000), by the day each was discovered; acres are the
  final acres where given, else the incident size.
- q984: NOAA's storm events end on 1 July 2026, so January to June. A tornado that crosses a county line is one row in each county:
  the count is of NOAA's tornado records (segments), not of tornadoes.
- q986: EIA's basin estimates in its Short-Term Energy Outlook (marketed gas, billion cubic feet a day), five basins and the rest
  of the lower 48.
- q988: revenue on federal land and offshore, the commodities oil, gas, natural gas liquids and oil and gas before production;
  royalties, rents, bonuses and other revenue together, as ONRR reports them (Native American land left out).
- q990: the table holds two oil pipelines, Enbridge's Mainline and Keystone, each taken at the border: Keystone at Haskett
  (Manitoba), the Mainline after Gretna (Manitoba), every crude stream carried there; cubic metres a day, and barrels at 6.28981 a
  cubic metre.
- q991: Eurostat's imports of crude oil into the EU27 (tonnes) from countries outside the EU; aggregates and "not specified" left
  out. The EU27 total ends in June 2026 (some members report to September), so January to June.
- q995: the table holds Singapore's monthly generation, not its use (use is held by year to 2024 only); generation is given.
- q997: the US Wind Turbine Database lists turbines by project year as it confirms them; 2025's count may still grow.
- q998: Eurostat's monthly net production from the sun (RA400), the 27 EU members that hold all of January to August in both years.
- q1000: the simple mean of EIA's monthly utilization of operable capacity; gross inputs (thousand barrels a day) beside.

Usage: python count_csv_az.py [--only q981,q982,...]   Writes count_check_az.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_az_cache.json).
"""
import calendar, collections, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_az_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
YRS = ("2025", "2026")
EU27 = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL",
        "PL", "PT", "RO", "SE", "SI", "SK")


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


# ---------------- AZ1. The air, the fires and the storms
def q981():
    m = {}
    for r in rows("scripps_co2_mlo_monthly"):
        if r["variable"] == "co2" and r["value"] and float(r["value"]) > 0:
            m[r["ts_utc"][:7]] = float(r["value"])
    s = {y: v / 9 for y, v in ytd(m, 9).items()}
    rise = {y: s[y] - s[str(int(y) - 1)] for y in s if str(int(y) - 1) in s}
    series_years("q981", s, "ppm_jan_sep")
    for y in rise:
        put("q981", f"rise_ppm_{y}", rise[y])
    put("q981", "rise_years", len(rise)); put("q981", "rise_first_year", min(rise))
    r_, top = ranks(rise, "2026"); put("q981", "rise_rank_2026", r_); put("q981", "rise_max_year", top); put("q981", "rise_max_ppm", rise[top])
    put("q981", "rise_2025_rank", ranks(rise, "2025")[0])
    put("q981", "sep_2026_ppm", m["2026-09"]); put("q981", "sep_2025_ppm", m["2025-09"]); put("q981", "last_month", max(m))
    put("q981", "mean_rise_2016_2025", sum(rise[str(y)] for y in range(2016, 2026)) / 10)
    put("q981", "last_year_smaller_rise", max((y for y in rise if y < "2026" and rise[y] < rise["2026"]), default=""))


def q982():
    n = collections.Counter(); a = collections.Counter(); big = {}; st = collections.defaultdict(collections.Counter)
    for r in rows("wfigs_wildfires"):
        d = r["event_date"][:10]
        if d[5:] <= "10-21":
            ac = float(r["x_final_acres"] or r["x_incident_size_acres"] or 0)
            y = d[:4]; n[y] += 1; a[y] += ac; st[y][r["x_state"]] += ac
            if ac > big.get(y, (0, ""))[0]:
                big[y] = (ac, f"{r['x_name']} ({r['x_state']}, {d})")
    for y in sorted(a):
        put("q982", f"fires_{y}", n[y]); put("q982", f"acres_{y}", a[y])
    put("q982", "first_year", min(a)); put("q982", "years", len(a))
    put("q982", "acres_rank_2026", ranks(a, "2026")[0]); put("q982", "acres_max_year", ranks(a, "2026")[1])
    put("q982", "fires_rank_2026", ranks(n, "2026")[0])
    put("q982", "acres_change_pct", pct(a["2026"], a["2025"]))
    put("q982", "mean_acres_2015_2025", sum(a[str(y)] for y in range(2015, 2026)) / 11)
    put("q982", "largest_2026", big["2026"][1]); put("q982", "largest_2026_acres", big["2026"][0])
    top = max(st["2026"], key=lambda k: (st["2026"][k], k)); put("q982", "top_state_2026", top); put("q982", "top_state_2026_acres", st["2026"][top])


def q983():
    D = collections.defaultdict(dict)
    for r in rows("fema_disaster_declarations"):
        d = r["event_date"][:10]
        if d[5:] <= "10-17":
            D[d[:4]][r["x_disaster_number"]] = (r["event_type"], r["x_incident_type"])
    n = {y: len(D[y]) for y in D}
    for y in sorted(n):
        put("q983", f"declarations_{y}", n[y])
    put("q983", "first_year", min(n)); put("q983", "years", len(n))
    put("q983", "rank_2026", ranks(n, "2026")[0]); put("q983", "max_year", ranks(n, "2026")[1])
    put("q983", "change_pct", pct(n["2026"], n["2025"])); put("q983", "mean_2015_2025", sum(n[str(y)] for y in range(2015, 2026)) / 11)
    for y in YRS:
        t = collections.Counter(v[0] for v in D[y].values()); i = collections.Counter(v[1] for v in D[y].values())
        for k, v in t.items():
            put("q983", f"type_{k}_{y}", v)
        top = max(i, key=lambda k: (i[k], k)); put("q983", f"top_incident_{y}", top); put("q983", f"top_incident_n_{y}", i[top])


def q984():
    n = collections.Counter(); dth = collections.Counter(); strong = collections.Counter()
    for r in rows("noaa_ncei_storm_events"):
        if r["event_type"] == "tornado" and r["event_date"][5:7] <= "06":
            y = r["event_date"][:4]; n[y] += 1
            dth[y] += int(r["x_deaths_direct"] or 0)
            if r["x_tor_f_scale"] in ("EF3", "EF4", "EF5", "F3", "F4", "F5"):
                strong[y] += 1
    for y in sorted(n):
        put("q984", f"records_{y}", n[y]); put("q984", f"deaths_direct_{y}", dth[y]); put("q984", f"ef3_plus_{y}", strong[y])
    put("q984", "first_year", min(n)); put("q984", "years", len(n))
    put("q984", "rank_2026", ranks(n, "2026")[0]); put("q984", "max_year", ranks(n, "2026")[1])
    put("q984", "change_pct", pct(n["2026"], n["2025"])); put("q984", "mean_2015_2025", sum(n[str(y)] for y in range(2015, 2026)) / 11)


# ---------------- AZ2. Oil, gas and money
def q985():
    m = collections.defaultdict(dict)
    for r in rows("eia_refinery_production_monthly"):
        if r["entity"] in ("eia_refinery_production:MGFRPUS1", "eia_refinery_production:MDIRPUS1") and r["value"]:
            m[r["entity"].split(":")[1]][r["ts_utc"][:7]] = float(r["value"])
    g = ytd(m["MGFRPUS1"], 7); dz = ytd(m["MDIRPUS1"], 7)
    series_years("q985", g, "gasoline_kbbl")
    for y in g:
        put("q985", f"gasoline_kbbl_d_{y}", g[y] / sum(days(f"{y}-{k:02d}") for k in range(1, 8)))
    for y in YRS:
        put("q985", f"distillate_kbbl_{y}", dz[y])
    put("q985", "rank_2026", ranks(g, "2026")[0]); put("q985", "max_year", ranks(g, "2026")[1])
    put("q985", "change_pct", pct(g["2026"], g["2025"])); put("q985", "distillate_change_pct", pct(dz["2026"], dz["2025"]))
    put("q985", "last_month", max(m["MGFRPUS1"]))


def q986():
    m = collections.defaultdict(dict); nm = {}
    for r in rows("eia_basin_production_monthly"):
        if r["value"]:
            m[r["entity"]][r["ts_utc"][:7]] = float(r["value"]); nm[r["entity"]] = r["node"]
    gas = {e: ytd_rate(m[e], 9) for e in m if e.startswith("eia:NGMP")}
    oil = {e: ytd_rate(m[e], 9) for e in m if e.startswith("eia:COPR")}
    for d, tag in ((gas, "gas_bcf_d"), (oil, "oil_kbbl_d")):
        for e in d:
            for y in YRS:
                put("q986", f"{e.split(':')[1]}_{tag}_{y}", d[e][y])
        for y in YRS:
            put("q986", f"total_{tag}_{y}", sum(d[e][y] for e in d))
        ch = {e: d[e]["2026"] - d[e]["2025"] for e in d}
        top = max(ch, key=lambda k: (ch[k], k)); low = min(ch, key=lambda k: (ch[k], k))
        put("q986", f"{tag}_top_add", nm[top]); put("q986", f"{tag}_top_add_amount", ch[top]); put("q986", f"{tag}_top_add_pct", pct(d[top]["2026"], d[top]["2025"]))
        put("q986", f"{tag}_least", nm[low]); put("q986", f"{tag}_least_amount", ch[low])
        put("q986", f"{tag}_total_change_pct", pct(sum(d[e]["2026"] for e in d), sum(d[e]["2025"] for e in d)))
    put("q986", "last_month", max(m["eia:NGMPHA"]))


def q987():
    tot = collections.Counter(); op = collections.defaultdict(collections.Counter); counties = set()
    for r in rows("rrc_lease_production_monthly"):
        counties.add(r["x_county"])
        if r["variable"] == "oil_bbl" and r["value"] and r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "07":
            y = r["ts_utc"][:4]; v = float(r["value"]); tot[y] += v; op[y][r["x_operator_name"]] += v
    put("q987", "refused", "rrc_lease_production_monthly holds the leases of Martin County alone")
    put("q987", "counties_held", ",".join(sorted(counties)))
    for y in YRS:
        put("q987", f"martin_oil_bbl_{y}", tot[y]); put("q987", f"martin_oil_bbl_d_{y}", tot[y] / sum(days(f"{y}-{k:02d}") for k in range(1, 8)))
        top = max(op[y], key=lambda k: (op[y][k], k)); put("q987", f"top_operator_{y}", top); put("q987", f"top_operator_bbl_{y}", op[y][top])
    put("q987", "change_pct", pct(tot["2026"], tot["2025"]))
    ch = {k: op["2026"][k] - op["2025"][k] for k in set(op["2026"]) | set(op["2025"])}
    a = max(ch, key=lambda k: (ch[k], k)); put("q987", "top_add_operator", a); put("q987", "top_add_bbl", ch[a])
    put("q987", "operators_2026", sum(1 for k in op["2026"] if op["2026"][k] > 0))


def q988():
    t = collections.Counter(); ty = collections.defaultdict(collections.Counter); cm = collections.defaultdict(collections.Counter); off = collections.defaultdict(collections.Counter)
    keep = ("Oil", "Gas", "Natural gas liquids", "Oil & gas (pre-production)")
    bm = collections.Counter(); bs = collections.defaultdict(collections.Counter)
    for r in rows("onrr_revenue_monthly"):
        if r["x_land_class"] == "Federal" and r["x_commodity"] in keep and r["value"] and r["ts_utc"][5:7] <= "08":
            y = r["ts_utc"][:4]; v = float(r["value"])
            t[y] += v; ty[y][r["x_revenue_type"]] += v; cm[y][r["x_commodity"]] += v; off[y][r["x_land_category"]] += v
            if r["x_revenue_type"] == "Bonus" and y in YRS:
                bm[r["ts_utc"][:7]] += v; bs[y][r["x_state"] or r["x_offshore_region"]] += v
    yy = [y for y in sorted(t) if y <= "2026"]
    for y in yy:
        put("q988", f"usd_{y}", t[y])
    put("q988", "first_year", yy[0]); put("q988", "years", len(yy))
    put("q988", "change_pct", pct(t["2026"], t["2025"])); put("q988", "rank_2026", ranks({y: t[y] for y in yy}, "2026")[0]); put("q988", "max_year", ranks({y: t[y] for y in yy}, "2026")[1])
    for y in YRS:
        for k, v in ty[y].items():
            put("q988", f"type_{k}_{y}", v)
        for k, v in cm[y].items():
            put("q988", f"commodity_{k}_{y}", v)
        for k, v in off[y].items():
            put("q988", f"land_{k}_{y}", v)
    # Round Y50's batch: the bonuses by month and by state or offshore region
    for k in sorted(bm):
        put("q988", f"bonus_{k}", bm[k])
    for y in YRS:
        top = max(bs[y], key=lambda k: (bs[y][k], k)); put("q988", f"bonus_top_place_{y}", top); put("q988", f"bonus_top_place_usd_{y}", bs[y][top])
    put("q988", "royalties_change_pct", pct(ty["2026"]["Royalties"], ty["2025"]["Royalties"]))
    # Round Y50's kept finding (Y44): every month since 2003, revenue without bonuses, July 2026's bonuses by county, royalties by commodity
    mo = collections.Counter(); jc = collections.Counter(); rc = collections.defaultdict(collections.Counter)
    for r in rows("onrr_revenue_monthly"):
        if r["x_land_class"] == "Federal" and r["x_commodity"] in keep and r["value"]:
            ym = r["ts_utc"][:7]; v = float(r["value"])
            mo[ym] += v
            if ym == "2026-07" and r["x_revenue_type"] == "Bonus":
                jc[(r["x_state"], r["x_county"])] += v
            if r["x_revenue_type"] == "Royalties" and ym[:4] in YRS and ym[5:7] <= "08":
                rc[ym[:4]][r["x_commodity"]] += v
    for k in sorted(mo):
        if k >= "2025-01":
            put("q988", f"month_usd_{k}", mo[k])
    order = sorted(mo, key=lambda k: (-mo[k], k))
    put("q988", "months_compared", len(mo)); put("q988", "first_month", min(mo)); put("q988", "month_rank_2026_07", order.index("2026-07") + 1)
    put("q988", "month_max", order[0]); put("q988", "month_second", order[1]); put("q988", "month_second_usd", mo[order[1]])
    put("q988", "months_2003_2025_median_usd", sorted(v for k, v in mo.items() if k < "2026")[len([k for k in mo if k < "2026"]) // 2])
    put("q988", "jul_2026_times_jul_2025", mo["2026-07"] / mo["2025-07"])
    nb = {y: t[y] - ty[y]["Bonus"] for y in yy}
    for y in yy:
        put("q988", f"nobonus_usd_{y}", nb[y]); put("q988", f"bonus_jan_aug_usd_{y}", ty[y]["Bonus"])
    put("q988", "nobonus_rank_2026", ranks(nb, "2026")[0]); o2 = sorted(nb, key=lambda y: (-nb[y], y)); put("q988", "nobonus_second_year", o2[1]); put("q988", "nobonus_second_usd", nb[o2[1]])
    put("q988", "nobonus_change_pct", pct(nb["2026"], nb["2025"]))
    put("q988", "bonus_jan_aug_rank_2026", ranks({y: ty[y]["Bonus"] for y in yy}, "2026")[0])
    for (st, co), v in sorted(jc.items(), key=lambda t_: -t_[1])[:4]:
        put("q988", f"jul_2026_bonus_{st}_{co}", v)
    put("q988", "jul_2026_bonus_lea_eddy", jc[("New Mexico", "Lea")] + jc[("New Mexico", "Eddy")])
    for y in YRS:
        for k, v in rc[y].items():
            put("q988", f"royalties_{k}_{y}", v)
    put("q988", "royalties_oil_change_pct", pct(rc["2026"]["Oil"], rc["2025"]["Oil"])); put("q988", "royalties_gas_change_pct", pct(rc["2026"]["Gas"], rc["2025"]["Gas"]))


def q989():
    m = {}
    for r in rows("statcan_oil_gas_supply_monthly"):
        if r["entity"] == "statcan_gas:ca" and r["variable"] == "marketable_production" and r["value"]:
            m[r["ts_utc"][:7]] = float(r["value"])
    s = ytd(m, 8); series_years("q989", s, "m3")
    put("q989", "rank_2026", ranks(s, "2026")[0]); put("q989", "max_year", ranks(s, "2026")[1]); put("q989", "change_pct", pct(s["2026"], s["2025"]))
    put("q989", "bcf_d_2026", s["2026"] * 35.3147 / 1e9 / sum(days(f"2026-{k:02d}") for k in range(1, 9)))
    put("q989", "bcf_d_2025", s["2025"] * 35.3147 / 1e9 / sum(days(f"2025-{k:02d}") for k in range(1, 9)))


def q990():
    m = collections.defaultdict(collections.Counter)
    for r in rows("cer_pipeline_throughput"):
        e = r["entity"]
        if r["variable"] == "throughput" and r["value"] and (e.startswith("cer_pipe:keystone_pipeline:international_boundary") or e.startswith("cer_pipe:enbridge_canadian_mainline_system:ex_gretna:")):
            m[e.split(":")[1]][r["ts_utc"][:7]] += float(r["value"])
    for p in m:
        s = ytd_rate(dict(m[p]), 6)
        for y in YRS:
            put("q990", f"{p}_m3_d_{y}", s[y]); put("q990", f"{p}_bbl_d_{y}", s[y] * 6.28981)
        put("q990", f"{p}_change_pct", pct(s["2026"], s["2025"])); put("q990", f"{p}_change_bbl_d", (s["2026"] - s["2025"]) * 6.28981)
    put("q990", "lines_held", ",".join(sorted(m)))
    put("q990", "top_add", max(m, key=lambda p: (R2["q990"][f"{p}_change_bbl_d"], p)))


def q991():
    m = collections.defaultdict(collections.Counter); nm = {}; tot = collections.Counter(); months = collections.defaultdict(set)
    for r in rows("eurostat_crude_imports_monthly"):
        if r["x_geo_code"] == "EU27_2020" and r["value"] and r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "06":
            p = r["x_partner"]; y = r["ts_utc"][:4]; v = float(r["value"])
            if p == "TOTAL":
                tot[y] += v; months[y].add(r["ts_utc"][:7])
            elif "_" not in p and p not in EU27 and p != "NSP":
                m[p][y] += v; nm[p] = r["x_partner_name"]
    assert all(len(months[y]) == 6 for y in YRS)
    put("q991", "last_month", max(months["2026"]))
    for y in YRS:
        put("q991", f"total_t_{y}", tot[y]); put("q991", f"non_eu_sum_t_{y}", sum(m[p][y] for p in m))
        top = max(m, key=lambda p: (m[p][y], p)); put("q991", f"top_supplier_{y}", nm[top]); put("q991", f"top_supplier_t_{y}", m[top][y])
    ch = {p: m[p]["2026"] - m[p]["2025"] for p in m}
    order = sorted(ch, key=lambda p: (-ch[p], p))
    for i, p in enumerate(order[:3]):
        put("q991", f"rise{i + 1}", nm[p]); put("q991", f"rise{i + 1}_t", ch[p]); put("q991", f"rise{i + 1}_t_2026", m[p]["2026"])
    for i, p in enumerate(order[::-1][:3]):
        put("q991", f"fall{i + 1}", nm[p]); put("q991", f"fall{i + 1}_t", ch[p])
    for p in ("US", "NO", "KZ", "LY", "IQ", "SA", "NG", "RU", "GY", "BR"):
        for y in YRS:
            put("q991", f"{p}_t_{y}", m[p][y])
    put("q991", "total_change_pct", pct(tot["2026"], tot["2025"]))
    # Round Y50's batch: the US and Norway each half-year, 2023 to the first half of 2026
    hh = collections.defaultdict(collections.Counter)
    for r in rows("eurostat_crude_imports_monthly"):
        if r["x_geo_code"] == "EU27_2020" and r["x_partner"] in ("US", "NO") and r["value"] and "2023" <= r["ts_utc"][:4] <= "2026":
            hh[r["x_partner"]][r["ts_utc"][:4] + ("H1" if r["ts_utc"][5:7] <= "06" else "H2")] += float(r["value"])
    for p in hh:
        for k, v in hh[p].items():
            if k != "2026H2":
                put("q991", f"{p}_t_{k}", v)


# ---------------- AZ3. Power around the world
def q992():
    m = collections.defaultdict(dict)
    for r in rows("smard_germany_monthly"):
        if r["value"]:
            m[r["variable"]][r["ts_utc"][:7]] = float(r["value"])
    lig = ytd(m["generation_lignite"], 9); hc = ytd(m["generation_hard_coal"], 9)
    gen = {}
    for y in lig:
        gen[y] = sum(ytd(m[v], 9).get(y, 0.0) for v in m if v.startswith("generation_") and v != "generation_hydro_pumped_storage")
    series_years("q992", lig, "lignite_mwh")
    for y in lig:
        put("q992", f"lignite_share_pct_{y}", 100 * lig[y] / gen[y])
    for y in YRS:
        put("q992", f"hard_coal_mwh_{y}", hc[y]); put("q992", f"generation_mwh_{y}", gen[y])
    put("q992", "rank_low_2026", ranks(lig, "2026", high=False)[0]); put("q992", "min_year", ranks(lig, "2026", high=False)[1])
    put("q992", "change_pct", pct(lig["2026"], lig["2025"])); put("q992", "hard_coal_change_pct", pct(hc["2026"], hc["2025"]))
    put("q992", "times_2015", lig["2015"] / lig["2026"])


def q993():
    m = {}
    for r in rows("scb_sweden_electricity_monthly"):
        if r["variable"] == "nuclear_power" and r["value"]:
            m[r["ts_utc"][:7]] = float(r["value"])
    s = ytd(m, 8); series_years("q993", s, "nuclear_mwh")
    put("q993", "rank_2026", ranks(s, "2026")[0]); put("q993", "max_year", ranks(s, "2026")[1]); put("q993", "rank_low_2026", ranks(s, "2026", high=False)[0])
    put("q993", "change_pct", pct(s["2026"], s["2025"]))
    put("q993", "last_higher_year", max((y for y in s if y < "2026" and s[y] > s["2026"]), default=""))


def q994():
    m = collections.defaultdict(dict)
    for r in rows("censtatd_hk_electricity"):
        if r["entity"] == "censtatd:915-91201" and r["variable"].startswith("consumption_") and r["value"]:
            m[r["variable"]][r["ts_utc"][:7]] = float(r["value"])
    s = ytd(m["consumption_total"], 8); series_years("q994", s, "use_mwh")
    put("q994", "rank_2026", ranks(s, "2026")[0]); put("q994", "max_year", ranks(s, "2026")[1]); put("q994", "change_pct", pct(s["2026"], s["2025"]))
    for v in ("consumption_commercial", "consumption_domestic", "consumption_industrial"):
        z = ytd(m[v], 8, YRS)
        for y in YRS:
            put("q994", f"{v}_mwh_{y}", z[y])
        put("q994", f"{v}_change_pct", pct(z["2026"], z["2025"]))


def q995():
    m = {}
    for r in rows("singstat_singapore_electricity"):
        if r["variable"] == "m890831_electricity_generation" and r["value"]:
            m[r["ts_utc"][:7]] = float(r["value"])
    s = ytd(m, 6); series_years("q995", s, "generation_mwh")
    put("q995", "rank_2026", ranks(s, "2026")[0]); put("q995", "max_year", ranks(s, "2026")[1]); put("q995", "change_pct", pct(s["2026"], s["2025"]))
    put("q995", "change_pct_vs_2019", pct(s["2026"], s["2019"]))


def q996():
    m = collections.defaultdict(dict)
    for r in rows("frb_utility_output_monthly"):
        if r["variable"] == "production" and r["entity"] in ("frb_g17:G2211A2", "frb_g17:G2211", "frb_g17:G2212") and r["value"]:
            m[r["entity"].split(":")[1]][r["ts_utc"][:7]] = float(r["value"])
    s = {y: v / 9 for y, v in ytd(m["G2211A2"], 9).items()}
    series_years("q996", s, "index")
    put("q996", "rank_2026", ranks(s, "2026")[0]); put("q996", "max_year", ranks(s, "2026")[1]); put("q996", "change_pct", pct(s["2026"], s["2025"]))
    for k in ("G2211", "G2212"):
        z = {y: v / 9 for y, v in ytd(m[k], 9).items()}
        for y in YRS:
            put("q996", f"{k}_index_{y}", z[y])
        put("q996", f"{k}_rank_2026", ranks(z, "2026")[0]); put("q996", f"{k}_change_pct", pct(z["2026"], z["2025"]))


def q997():
    n = collections.Counter(); mw = collections.Counter(); nocap = collections.Counter(); st = collections.Counter(); off = collections.Counter()
    for r in rows("uswtdb_wind_turbines"):
        y = r["project_year"]
        if not y or not ("2000" <= y <= "2026"):
            continue
        n[y] += 1
        if r["turbine_capacity_kw"]:
            mw[y] += float(r["turbine_capacity_kw"]) / 1e3
        else:
            nocap[y] += 1
        if y == "2025":
            st[r["state"]] += 1
            if r["offshore"] in ("1", "1.0", "True", "true"):
                off[y] += 1
    for y in sorted(n):
        put("q997", f"turbines_{y}", n[y]); put("q997", f"mw_{y}", mw[y]); put("q997", f"no_capacity_{y}", nocap[y])
    full = {y: n[y] for y in n if y <= "2025"}
    put("q997", "rank_2025", ranks(full, "2025")[0]); put("q997", "max_year", ranks(full, "2025")[1])
    put("q997", "change_pct_vs_2024", pct(n["2025"], n["2024"]))
    put("q997", "last_year_fewer_than_2025", max((y for y in full if y < "2025" and full[y] < full["2025"]), default=""))
    top = max(st, key=lambda k: (st[k], k)); put("q997", "top_state_2025", top); put("q997", "top_state_2025_turbines", st[top]); put("q997", "offshore_2025", off["2025"])
    put("q997", "mean_mw_per_turbine_2025", mw["2025"] / (n["2025"] - nocap["2025"]))


def q998():
    m = collections.defaultdict(lambda: collections.defaultdict(dict))
    for r in rows("eurostat_electricity_monthly"):
        if r["variable"] in ("net_production:RA400", "net_production:TOTAL") and r["value"] and r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "08":
            m[r["entity"].split(":")[1]][r["variable"]][r["ts_utc"][:7]] = float(r["value"])
    s = {}; t = {}
    for c in list(EU27) + ["EU27_2020"]:
        a = ytd(m[c]["net_production:RA400"], 8, YRS); b = ytd(m[c]["net_production:TOTAL"], 8, YRS)
        if len(a) == 2 and len(b) == 2:
            s[c] = a; t[c] = b
    cs = [c for c in s if c != "EU27_2020"]
    put("q998", "countries", len(cs))
    for c in s:
        for y in YRS:
            put("q998", f"{c}_solar_mwh_{y}", s[c][y]); put("q998", f"{c}_solar_share_pct_{y}", 100 * s[c][y] / t[c][y])
    ch = {c: s[c]["2026"] - s[c]["2025"] for c in cs}; cp = {c: pct(s[c]["2026"], s[c]["2025"]) for c in cs if s[c]["2025"] > 0}
    a = max(ch, key=lambda c: (ch[c], c)); put("q998", "top_add", a); put("q998", "top_add_mwh", ch[a]); put("q998", "top_add_pct", cp[a])
    b = max(cp, key=lambda c: (cp[c], c)); put("q998", "top_pct", b); put("q998", "top_pct_value", cp[b])
    f_ = [c for c in cs if ch[c] < 0]; put("q998", "fell", ",".join(sorted(f_)))
    if "EU27_2020" in s:
        put("q998", "eu_change_pct", pct(s["EU27_2020"]["2026"], s["EU27_2020"]["2025"]))
    put("q998", "sum_change_pct", pct(sum(s[c]["2026"] for c in cs), sum(s[c]["2025"] for c in cs)))
    hs = max(cs, key=lambda c: (100 * s[c]["2026"] / t[c]["2026"], c)); put("q998", "top_share_2026", hs)


def q999():
    m = collections.defaultdict(dict)
    for r in rows("statcan_electricity_generation_monthly"):
        if r["entity"] in ("statcan_gen:ca:all:nuclear_steam_turbine", "statcan_gen:ca:all:total_all_types_of_electricity_generation") and r["value"]:
            m[r["entity"].split(":")[3]][r["ts_utc"][:7]] = float(r["value"])
    s = ytd(m["nuclear_steam_turbine"], 7); tt = ytd(m["total_all_types_of_electricity_generation"], 7)
    series_years("q999", s, "nuclear_mwh")
    for y in s:
        put("q999", f"nuclear_share_pct_{y}", 100 * s[y] / tt[y])
    put("q999", "rank_2026", ranks(s, "2026")[0]); put("q999", "max_year", ranks(s, "2026")[1]); put("q999", "change_pct", pct(s["2026"], s["2025"]))
    put("q999", "rank_low_2026", ranks(s, "2026", high=False)[0])


def q1000():
    u = {}; gi = {}
    for r in rows("eia_refinery_utilization_monthly"):
        if r["entity"] == "eia_refinery_utilization:MOPUEUS2" and r["value"]:
            u[r["ts_utc"][:7]] = float(r["value"])
        elif r["entity"] == "eia_refinery_utilization:MGIRIUS2" and r["value"]:
            gi[r["ts_utc"][:7]] = float(r["value"])
    s = {y: 100 * v / 7 for y, v in ytd(u, 7).items()}; g = ytd_rate(gi, 7)
    series_years("q1000", s, "utilization_pct")
    for y in YRS:
        put("q1000", f"gross_input_kbbl_d_{y}", g[y])
    put("q1000", "rank_2026", ranks(s, "2026")[0]); put("q1000", "max_year", ranks(s, "2026")[1])
    put("q1000", "change_pt", s["2026"] - s["2025"]); put("q1000", "gross_input_rank_2026", ranks(g, "2026")[0])
    put("q1000", "last_higher_year", max((y for y in s if y < "2026" and s[y] > s["2026"]), default=""))
    put("q1000", "jul_2026_pct", 100 * u["2026-07"])


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(981, 1001)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersAZ.json")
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
    open(os.path.join(HERE, "count_check_az.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
