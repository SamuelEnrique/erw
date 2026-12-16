"""Chain 920, Part AC, route 2: the headline figures of q521 to q540 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAC.json).

Written from questions_ac.md and the tables' shapes (runs/c920/shapes_ac1.txt, shapes_ac2.txt and the looks that followed,
read after the questions were committed) before route 1's code (runs/c920/body_ac.py) was written, as rounds Y19 to Y26 asked:
each figure is defined on its own; every series is matched to the header's own name for it (round Y26); no total row is summed
with its parts; a superlative is taken over the whole table; part of a year is set only against the same part of other years;
the first year held is named as such; a rise is counted by place before it is said.
Usage: python count_csv_ac.py   Writes count_check_ac.txt beside it; exit 1 if any figure differs or is missing from route 1.
"""
import collections, csv, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
REG = ["east_midlands", "east_of_england", "london", "north_east", "north_west", "south_east", "south_west", "west_midlands", "yorkshire_humber", "scotland", "wales"]


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def main():
    # q521: a home's gas in each region of Great Britain: domestic consumption (MWh, weather corrected) over domestic meters, the
    # eleven regions (England's nine, Scotland, Wales; not the London halves, not the totals), gas year 2024 (mid-May 2024 to mid-May
    # 2025) and 2015; Great Britain's own row beside them
    d = {}
    for r in rows("desnz_gb_regional_gas_consumption_annual"):
        a, item = r["entity"].split(":")[1:]
        if item in ("consumption_domestic", "meters_domestic") and r["ts_utc"][:4] in ("2024", "2015"):
            d[(a, item, r["ts_utc"][:4])] = float(r["value"])
    # amended before route 1 (first run): from 2015 DESNZ gives Scotland and Great Britain only with the unallocated consumption
    # (and its meters) included, as the table's header says; those rows are taken for them, under the plain names
    ALIAS = {"scotland": "scotland_inc_unallocated", "great_britain": "great_britain_inc_unallocated"}
    for y in ("2024", "2015"):
        per = {a: 1000 * d[(ALIAS.get(a, a), "consumption_domestic", y)] / d[(ALIAS.get(a, a), "meters_domestic", y)] for a in REG + ["great_britain"]}
        for a, v in per.items():
            put("q521", f"kwh_per_home_{a}_{y}", v)
        top = max(REG, key=per.get); low = min(REG, key=per.get)
        put("q521", f"top_kwh_{y}", per[top]); put("q521", f"low_kwh_{y}", per[low])
        print("q521", y, "top", top, "low", low)

    # q522: homes' electricity (EIA retail sales, the US, residential, MWh) and homes' gas (EIA, the US, residential, MMcf), each month
    # of 2025: the month of the most, and against May 2025. EIA gives no monthly total of homes' energy of every kind
    el = {}; gs = {}
    for r in rows("eia_retail_sales_monthly"):
        if r["entity"] == "eia:retail_sales:US:RES" and r["ts_utc"][:4] == "2025" and r["value"] != "":
            el[int(r["ts_utc"][5:7])] = float(r["value"])
    for r in rows("eia_gas_consumption_state_monthly"):
        if r["entity"] == "eia_gas_consumption:VRS:NUS" and r["ts_utc"][:4] == "2025" and r["value"] != "":
            gs[int(r["ts_utc"][5:7])] = float(r["value"])
    assert len(el) == 12 and len(gs) == 12
    for nm, s in (("elec", el), ("gas", gs)):
        mx = max(s, key=s.get)
        put("q522", f"{nm}_max_month", float(mx)); put("q522", f"{nm}_max", s[mx]); put("q522", f"{nm}_may", s[5]); put("q522", f"{nm}_max_over_may", s[mx] / s[5])
        put("q522", f"{nm}_min_month", float(min(s, key=s.get)))

    # q523: salt caverns' share of working gas in underground storage (the US), July 2026 (the newest month) and July 2016, and of
    # the gas drawn in January 2026 and over 2025
    st = {}
    for r in rows("eia_gas_storage_type_monthly"):
        if r["value"] != "":
            st[(r["variable"], r["ts_utc"][:7])] = float(r["value"])
    for m in ("2026-07", "2016-07"):
        put("q523", f"salt_wg_{m}", st[("salt_working_gas", m)]); put("q523", f"all_wg_{m}", st[("all_working_gas", m)])
        put("q523", f"salt_wg_share_pct_{m}", 100 * st[("salt_working_gas", m)] / st[("all_working_gas", m)])
    put("q523", "salt_wd_share_pct_2026-01", 100 * st[("salt_withdrawals", "2026-01")] / st[("all_withdrawals", "2026-01")])
    sw = sum(st[("salt_withdrawals", f"2025-{m:02d}")] for m in range(1, 13)); aw = sum(st[("all_withdrawals", f"2025-{m:02d}")] for m in range(1, 13))
    put("q523", "salt_wd_share_pct_2025", 100 * sw / aw)
    sb = st[("salt_base_gas", "2026-07")]; put("q523", "salt_total_2026-07", st[("salt_total", "2026-07")]); put("q523", "salt_base_2026-07", sb)
    # added after round Y27 kept q523 (16 December 2026, 10:00 UTC), written before route 1's rows for it: every whole year's
    # withdrawals, salt and all, 1994 (the first year held) to 2025, and salt's share of working gas at each month end of 2025
    for y in range(1994, 2026):
        ms = [f"{y}-{m:02d}" for m in range(1, 13)]
        assert all(("salt_withdrawals", m) in st and ("all_withdrawals", m) in st for m in ms), y
        sy = sum(st[("salt_withdrawals", m)] for m in ms); ay = sum(st[("all_withdrawals", m)] for m in ms)
        put("q523", f"salt_wd_{y}", sy); put("q523", f"all_wd_{y}", ay); put("q523", f"salt_wd_share_pct_{y}", 100 * sy / ay)
    sh25 = []
    for m in [f"2025-{k:02d}" for k in range(1, 13)]:
        put("q523", f"salt_wg_{m}", st[("salt_working_gas", m)]); put("q523", f"all_wg_{m}", st[("all_working_gas", m)])
        sh25.append(100 * st[("salt_working_gas", m)] / st[("all_working_gas", m)]); put("q523", f"salt_wg_share_pct_{m}", sh25[-1])
    mx = max(st[("salt_working_gas", f"2025-{k:02d}")] for k in range(1, 13))
    put("q523", "salt_wg_max_2025", mx); put("q523", "salt_wd_over_max_2025", sw / mx)
    put("q523", "salt_wg_share_min_2025", min(sh25)); put("q523", "salt_wg_share_max_2025", max(sh25)); put("q523", "salt_wg_share_mean_2025", sum(sh25) / 12)

    # q524: the EU's gas use (EU27_2020, inland consumption observed, MWh): January 2026 against July 2025, and the winter's three
    # months (December 2025 to February 2026) against the summer's (June to August 2025)
    eu = {}
    for r in rows("eurostat_gas_balance_monthly"):
        if r["entity"] == "eurostat_gas_balance:EU27_2020" and r["variable"] == "inland_consumption_observed" and r["value"] != "":
            eu[r["ts_utc"][:7]] = float(r["value"])
    put("q524", "jan_2026", eu["2026-01"]); put("q524", "jul_2025", eu["2025-07"]); put("q524", "jan_over_jul", eu["2026-01"] / eu["2025-07"])
    w = eu["2025-12"] + eu["2026-01"] + eu["2026-02"]; s_ = eu["2025-06"] + eu["2025-07"] + eu["2025-08"]
    put("q524", "winter_2025_26", w); put("q524", "summer_2025", s_); put("q524", "winter_over_summer", w / s_)
    mx = max(eu, key=eu.get); put("q524", "max_month_value", eu[mx]); print("q524 most", mx)

    # q525: Switzerland, the winter half (October to March) of 2024-25 (final) and 2025-26 (SFOE's provisional months) and the summer
    # half of 2025 (April to September): national generation, national consumption, imports, exports (MWh)
    ch = {}
    for r in rows("bfe_switzerland_electricity_monthly"):
        if r["value"] != "":
            ch[(r["variable"], r["ts_utc"][:7])] = float(r["value"])
    HALF = {"w2425": [f"2024-{m:02d}" for m in (10, 11, 12)] + [f"2025-{m:02d}" for m in (1, 2, 3)],
            "w2526": [f"2025-{m:02d}" for m in (10, 11, 12)] + [f"2026-{m:02d}" for m in (1, 2, 3)],
            "s2025": [f"2025-{m:02d}" for m in range(4, 10)]}
    for h, ms in HALF.items():
        for v in ("national_generation", "national_consumption", "imports", "exports"):
            put("q525", f"{v}_{h}", sum(ch[(v, m)] for m in ms))
        put("q525", f"gen_over_cons_pct_{h}", 100 * sum(ch[("national_generation", m)] for m in ms) / sum(ch[("national_consumption", m)] for m in ms))
        put("q525", f"net_imports_{h}", sum(ch[("imports", m)] - ch[("exports", m)] for m in ms))

    # q526: Ireland's wind (Eurostat, net production RA300) over total net production, winter (January, February, December 2025) and
    # summer (June to August 2025), and the whole of 2025
    ie = {}
    for r in rows("eurostat_electricity_monthly"):
        if r["entity"] == "eurostat_elec:IE" and r["variable"] in ("net_production:RA300", "net_production:TOTAL") and r["value"] != "":
            ie[(r["variable"].split(":")[1], r["ts_utc"][:7])] = float(r["value"])
    for nm, ms in (("winter", ["2025-01", "2025-02", "2025-12"]), ("summer", ["2025-06", "2025-07", "2025-08"]), ("year", [f"2025-{m:02d}" for m in range(1, 13)])):
        wv = sum(ie[("RA300", m)] for m in ms); tv = sum(ie[("TOTAL", m)] for m in ms)
        put("q526", f"wind_{nm}", wv); put("q526", f"total_{nm}", tv); put("q526", f"wind_share_pct_{nm}", 100 * wv / tv)
    mm = {m: ie[("RA300", m)] / ie[("TOTAL", m)] for (k, m) in ie if k == "RA300" and ("TOTAL", m) in ie and m[:4] == "2025"}
    put("q526", "best_month_share_pct", 100 * max(mm.values())); put("q526", "worst_month_share_pct", 100 * min(mm.values()))
    print("q526 best", max(mm, key=mm.get), "worst", min(mm, key=mm.get))

    # q527: the EU's hard coal imports (EU27_2020) by partner, 2024 (the newest year held) and 2021: the total (partner TOTAL), and
    # the shares of Russia, the US, Australia, Colombia, South Africa and Kazakhstan
    ci = {}
    for r in rows("eurostat_hard_coal_imports_annual"):
        if r["entity"].startswith("eurostat_coal_imp:EU27_2020:") and r["ts_utc"][:4] in ("2024", "2021") and r["value"] != "":
            ci[(r["entity"].split(":")[2], r["ts_utc"][:4])] = float(r["value"])
    AGG = {"TOTAL", "AFR_OTH", "AME_OTH", "ASI_NME_OTH", "ASI_OTH", "EUR_OTH", "EX_SU_OTH", "NSP"}
    for y in ("2024", "2021"):
        put("q527", f"total_t_{y}", ci[("TOTAL", y)])
        for p in ("RU", "US", "AU", "CO", "ZA", "KZ"):
            put("q527", f"share_pct_{p}_{y}", 100 * ci.get((p, y), 0.0) / ci[("TOTAL", y)])
        top = max((p for (p, yy) in ci if yy == y and p not in AGG), key=lambda p: ci[(p, y)])
        put("q527", f"top_share_pct_{y}", 100 * ci[(top, y)] / ci[("TOTAL", y)]); print("q527 top", y, top)

    # q528: Singapore: refused as to the fuels (not held). Held: electricity consumption by user, 2024 (the newest year of M890841),
    # households' share; generation of 2025 (the twelve months of M890831)
    sg = {}; gm = 0.0; gn = 0
    for r in rows("singstat_singapore_electricity"):
        if r["variable"].startswith("m890841_") and r["value"] != "":
            sg[(r["variable"][8:], r["ts_utc"][:4])] = float(r["value"])
        if r["variable"] == "m890831_electricity_generation" and r["ts_utc"][:4] == "2025":
            gm += float(r["value"]); gn += 1
    assert gn == 12
    yl = max(y for (k, y) in sg if k == "electricity_consumption")
    put("q528", "latest_year", float(yl)); put("q528", "consumption", sg[("electricity_consumption", yl)]); put("q528", "generation_2025", gm)
    for k in ("households", "commerce_and_service_related", "industrial_related", "transport_related", "others"):
        if (k, yl) in sg:
            put("q528", f"share_pct_{k}", 100 * sg[(k, yl)] / sg[("electricity_consumption", yl)])

    # q529: Estonia: production, imports, exports, a full year 2025 and 2018; its own use taken as production + imports - exports
    ee = collections.defaultdict(float)
    for r in rows("statee_estonia_electricity_monthly"):
        if r["ts_utc"][:4] in ("2025", "2018") and r["value"] != "":
            ee[(r["variable"], r["ts_utc"][:4])] += float(r["value"])
    for y in ("2025", "2018"):
        p, i, x = ee[("total_electricity_production", y)], ee[("imports_of_electricity", y)], ee[("exports_of_electricity", y)]
        put("q529", f"production_{y}", p); put("q529", f"imports_{y}", i); put("q529", f"exports_{y}", x)
        put("q529", f"own_share_pct_{y}", 100 * p / (p + i - x))

    # q530: Canada's crude oil production (Statistics Canada, statcan_oil:ca, crude_oil_production, m3): January to July 2026 and
    # 2016 (the first year held), and the full years 2016 and 2025
    cc = collections.defaultdict(float); cn = collections.Counter()
    for r in rows("statcan_oil_gas_supply_monthly"):
        if r["entity"] == "statcan_oil:ca" and r["variable"] == "crude_oil_production" and r["value"] != "":
            y, m = r["ts_utc"][:4], int(r["ts_utc"][5:7])
            cc[(y, "year")] += float(r["value"]); cn[y] += 1
            if m <= 7:
                cc[(y, "jj")] += float(r["value"])
    put("q530", "m3_jj_2026", cc[("2026", "jj")]); put("q530", "m3_jj_2016", cc[("2016", "jj")])
    assert cn["2016"] == 12 and cn["2025"] == 12
    put("q530", "m3_2025", cc[("2025", "year")]); put("q530", "m3_2016", cc[("2016", "year")])

    # q531: refused as asked (the cost to build is not held). Held: Berkeley Lab's utility-scale PV projects: the median levelized
    # cost without credits and the median power purchase price (2024 USD a MWh), projects that began in 2024 and in 2014
    lc = collections.defaultdict(list); pp = collections.defaultdict(list)
    for r in rows("lbnl_solar_projects"):
        if r["technology"] == "PV" and r["cod_year"] in ("2024", "2014"):
            if r["lcoe_no_credits_2024_usd_mwh"] != "":
                lc[r["cod_year"]].append(float(r["lcoe_no_credits_2024_usd_mwh"]))
            if r["ppa_2024_usd_mwh"] != "":
                pp[r["cod_year"]].append(float(r["ppa_2024_usd_mwh"]))
    for y in ("2024", "2014"):
        put("q531", f"lcoe_median_{y}", statistics.median(lc[y])); put("q531", f"lcoe_n_{y}", float(len(lc[y])))
        if pp[y]:
            put("q531", f"ppa_median_{y}", statistics.median(pp[y])); put("q531", f"ppa_n_{y}", float(len(pp[y])))
    # added after round Y27 kept q531 (16 December 2026, 10:00 UTC), written before route 1's rows for it: the median for every
    # year projects began, 2010 (the first with ten projects) to 2024
    la = collections.defaultdict(list)
    for r in rows("lbnl_solar_projects"):
        if r["technology"] == "PV" and r["lcoe_no_credits_2024_usd_mwh"] != "" and r["cod_year"][:4].isdigit() and 2010 <= int(r["cod_year"][:4]) <= 2024:
            la[r["cod_year"][:4]].append(float(r["lcoe_no_credits_2024_usd_mwh"]))
    assert sorted(la) == [str(y) for y in range(2010, 2025)]
    for y in sorted(la):
        put("q531", f"lcoe_median_{y}", statistics.median(la[y])); put("q531", f"lcoe_n_{y}", float(len(la[y])))
    put("q531", "lcoe_low_year", float(min(la, key=lambda y: statistics.median(la[y]))))

    # q532: refused in part: EIA-860's owner file lists only generators owned jointly or by others than the operator. Held: those
    # generators, their owners' rows and the MW the rows give
    # amended before route 1 (first run): the owner file gives no MW (capacity_mw is empty), only each owner's fraction; counted
    # instead: generators, owners' rows and owners, generators in operation (x_eia_status OP), the owner named on the most rows, and
    # the operating generators in which no owner carries the operator's own name
    gens = set(); opg = set(); own = collections.Counter(); n_ = 0; selfown = set()
    for r in rows("eia860_generator_owners"):
        g = (r["x_plant_code"], r["x_generator_id"]); gens.add(g); n_ += 1; own[r["name"]] += 1
        if r["x_eia_status"] == "OP":
            opg.add(g)
            if r["name"].strip().lower() == r["operator"].strip().lower():
                selfown.add(g)
    put("q532", "generators", float(len(gens))); put("q532", "owner_rows", float(n_)); put("q532", "owners", float(len(own)))
    put("q532", "generators_operating", float(len(opg))); put("q532", "operating_no_operator_owner", float(len(opg - selfown)))
    top = max(own, key=own.get); put("q532", "top_owner_rows", float(own[top])); print("q532 top", top, own.most_common(4))

    # q533: ERCOT's transmission projects (TPIT): by ERCOT's status; new circuit miles of projects not yet in service and not
    # cancelled (status future or planned), and of those 345 kV and above. The cost is not held
    tp = collections.Counter(); mi = 0.0; mi345 = 0.0; n345 = 0
    for r in rows("ercot_transmission_projects"):
        tp[r["status"]] += 1
        if r["status"] in ("future", "planned"):
            m = float(r["x_new_circuit_miles"] or 0); mi += m
            try:
                kv = float(r["x_kv"])
            except ValueError:
                kv = 0.0
            if kv >= 345:
                mi345 += m; n345 += 1
    for k, v in tp.items():
        put("q533", f"phases_{k or 'blank'}", float(v))
    put("q533", "new_miles_not_in_service", mi); put("q533", "new_miles_345kv", mi345); put("q533", "phases_345kv", float(n345))

    # q534: Britain's major power producers' stations operational at 31 May 2026 (DUKES 5.11): count, MW, MW by technology, the largest
    ps = []; bt = collections.defaultdict(float)
    for r in rows("desnz_uk_power_stations"):
        c = float(r["capacity_mw"] or 0); ps.append((c, r["name"], r["technology"])); bt[r["technology"]] += c
    put("q534", "stations", float(len(ps))); put("q534", "mw", sum(c for c, _, _ in ps))
    for k, v in bt.items():
        put("q534", f"mw_{k.lower().replace(' ', '_')}", v)
    ps.sort(reverse=True); put("q534", "largest_mw", ps[0][0]); print("q534 largest", ps[:3])

    # q535: shale's share of the country's dry gas proved reserves (bcf), 2021 (the last year of the shale series) and 2011
    sh = {}; tot = {}
    for r in rows("eia_shale_gas_reserves_annual"):
        if r["entity"] == "eia_shale_gas_reserves:RES_EPG0_R5301_NUS_BCF" and r["variable"] == "proved_reserves":
            sh[r["ts_utc"][:4]] = float(r["value"])
    for r in rows("eia_gas_reserves_annual"):
        if r["entity"].endswith(":NUS") and r["variable"] == "proved_reserves":
            tot[r["ts_utc"][:4]] = tot.get(r["ts_utc"][:4], []) + [(r["entity"], float(r["value"]))]
    for y in ("2021", "2011"):
        assert len(tot[y]) == 1, tot[y]
        put("q535", f"shale_bcf_{y}", sh[y]); put("q535", f"total_bcf_{y}", tot[y][0][1]); put("q535", f"shale_share_pct_{y}", 100 * sh[y] / tot[y][0][1])
    put("q535", "shale_bcf_2007", sh["2007"])

    # q536: domestic coal shipments of 2024 (EIA, the four quarters, every origin, destination and mode) by consuming sector
    cs = collections.defaultdict(float)
    for r in rows("eia_coal_distribution_quarterly"):
        cs[r["x_consumer_type"]] += float(r["value"])
    t_ = sum(cs.values()); put("q536", "total_tons", t_)
    for k, v in cs.items():
        put("q536", f"share_pct_{k.lower().replace(' ', '_').replace('/', '_')}", 100 * v / t_); put("q536", f"tons_{k.lower().replace(' ', '_').replace('/', '_')}", v)

    # q537: refused as to a gas plant (not in the table). Held: NLR's 2025 ATB levelized cost, moderate scenario, R&D case, 30-year
    # recovery, the default class of each: utility-scale PV, PV with a battery, land-based wind and nuclear, 2030 and 2025 (USD/MWh)
    at = collections.defaultdict(list)
    for r in rows("nlr_atb_electricity_costs"):
        if r["variable"] == "lcoe" and r["x_scenario"] == "Moderate" and r["x_case"] == "R&D" and r["x_crp_years"] == "30" and r["x_default"] in ("True", "true", "1", "TRUE") \
                and r["ts_utc"][:4] in ("2025", "2030") and r["x_technology"] in ("UtilityPV", "Utility-Scale PV-Plus-Battery", "LandbasedWind", "Nuclear"):
            at[(r["x_technology"], r["ts_utc"][:4])].append(float(r["value"]))
    for (k, y), v in at.items():
        assert len(v) == 1, (k, y, v)
        put("q537", f"lcoe_{k.replace('-', '_').replace(' ', '_').lower()}_{y}", v[0])

    # q538: BOEM's renewable energy leases and grants on the Outer Continental Shelf: by BOEM's status, and the active wind leases
    bs = collections.Counter(); aw_ = 0
    for r in rows("boem_renewable_leases"):
        bs[r["boem_status"]] += 1
        if r["boem_status"] == "Active" and "Wind" in r["resource_type"]:
            aw_ += 1
    for k, v in bs.items():
        put("q538", f"status_{k.lower() or 'blank'}", float(v))
    put("q538", "all", float(sum(bs.values()))); put("q538", "active_wind", float(aw_))

    # q539: refused as asked (where Europe's nuclear fuel comes from is not held). Held: uranium enrichment capacity by country, 2024
    # (the newest year), the EU and the countries with any; fresh fuel production of the EU
    en = {}; ff = {}
    for r in rows("eurostat_nuclear_fuel_cycle_annual"):
        if r["ts_utc"][:4] == "2024" and r["value"] != "":
            g = r["entity"].split(":")[1]
            if r["variable"] == "enrichment_capacity":
                en[g] = float(r["value"])
            if r["variable"] == "fresh_fuel_production":
                ff[g] = float(r["value"])
    for g, v in en.items():
        if v > 0:
            put("q539", f"enrichment_swu_{g}", v)
    if "EU27_2020" in ff:
        put("q539", "fresh_fuel_t_EU27_2020", ff["EU27_2020"])

    # q540: manufacturing's fuel use by industry, 2022 (MECS, the US, three-digit NAICS, fuel_total, TBtu): the largest, its share of
    # the sum of the three-digit industries
    mf = {}
    for r in rows("eia_mecs_manufacturing"):
        e = r["entity"]
        if e.startswith("mecs:us_") and len(e.split("_")[1]) == 3 and r["variable"] == "fuel_total" and r["value"] != "":
            mf[e.split("_")[1]] = float(r["value"])
    # amended before route 1: the table's own all-manufacturing row (mecs:us_total) is the denominator said; the sum of the
    # three-digit industries is kept beside it, not said
    tot_ = [float(r["value"]) for r in rows("eia_mecs_manufacturing") if r["entity"] == "mecs:us_total" and r["variable"] == "fuel_total"]
    assert len(tot_) == 1
    put("q540", "all_manufacturing_tbtu", tot_[0])
    s3 = sum(mf.values()); top = max(mf, key=mf.get)
    put("q540", "top_share_of_all_pct", 100 * mf[top] / tot_[0])
    put("q540", "sum_3digit_tbtu", s3); put("q540", "top_tbtu", mf[top]); put("q540", "top_share_pct", 100 * mf[top] / s3)
    for k in ("324", "325", "322", "331", "311"):
        put("q540", f"tbtu_{k}", mf.get(k, 0.0))
    print("q540 top", top, sorted(mf.items(), key=lambda kv: -kv[1])[:5])

    p = os.path.join(HERE, "answersAC.json")
    r1 = {a_["id"]: a_ for a_ in json.load(open(p, encoding="utf-8"))["answers"]} if os.path.exists(p) else {}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            ok_ = e_ is not None and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_ac.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l) if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
