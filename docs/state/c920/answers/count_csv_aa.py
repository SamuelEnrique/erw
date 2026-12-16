"""Chain 920, Part AA, route 2: the headline figures of q481 to q500 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAA.json).

Written from questions_aa.md and the tables' shapes (runs/c920/shapes_aa1.txt to shapes_aa3.txt, read after the questions were
committed) before route 1's code (runs/c920/body_aa.py) was written, as rounds Y19 to Y24 asked: each figure here is defined on
its own; every unit of a headline is counted (every series, every year, every hour); no total row of a table is summed with its
parts (a sum takes one level); a superlative is taken over the whole table; part of a year is set only against the same part of
other years; the first year held is named as such. Route 1 is built afterwards to the same figure names.
Usage: python count_csv_aa.py   Writes count_check_aa.txt beside it; exit 1 if any figure differs or is missing from route 1.
"""
import collections, csv, datetime, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def series(table, entity, variable=None):
    """{ts_utc[:7]: value} of one entity (and variable), blanks left out."""
    d = {}
    for r in rows(table):
        if r["entity"] == entity and (variable is None or r["variable"] == variable) and r["value"] != "":
            d[r["ts_utc"][:7]] = float(r["value"])
    return d


def main():
    # q481: the day-ahead demand forecast's miss, Christmas Day against the other days of 1 to 24 December, for each of EIA's 13
    # regions of the lower 48 (x_level region) and each December 2018 to 2025. The table holds no lower-48 row, and an hour with all
    # 13 regions unscreened is rare (found at the first two runs, before route 1 was written), so each region is taken alone. A day
    # is the Eastern day (05:00 UTC to 04:00 UTC the next day); its miss is the sum of the unscreened hours' absolute misses
    # (x_screened 0) over the sum of those hours' demand, percent; a day with fewer than 24 such hours is left out, and a December
    # with fewer than 20 ordinary days. Counted: the region-Decembers held, those whose Christmas missed by more than their median
    # ordinary day, and the medians over all region-Decembers of the Christmas miss and of the ordinary days' median miss.
    ab = collections.defaultdict(float); dm = collections.defaultdict(float); nh = collections.Counter()
    for r in rows("eia930_forecast_error_hourly"):
        if r["x_level"] != "region" or r["x_screened"] != "0" or r["value"] == "":
            continue
        if r["ts_utc"][5:7] != "12":
            continue
        t = datetime.datetime.strptime(r["ts_utc"][:13], "%Y-%m-%dT%H") - datetime.timedelta(hours=5)
        if t.month != 12 or t.day > 25:
            continue
        k = (r["entity"], t.date()); ab[k] += abs(float(r["value"])); dm[k] += float(r["x_demand_mw"]); nh[k] += 1

    def med(v):
        v = sorted(v); return (v[len(v) // 2] + v[(len(v) - 1) // 2]) / 2
    xs, ms_ = [], []
    for e in sorted({k[0] for k in ab}):
        for y in range(2018, 2026):
            days = [k for k in ab if k[0] == e and k[1].year == y and nh[k] == 24 and dm[k] > 0]
            x = [k for k in days if k[1].day == 25]
            o = [100 * ab[k] / dm[k] for k in days if k[1].day <= 24]
            if not x or len(o) < 20:
                continue
            xs.append(100 * ab[x[0]] / dm[x[0]]); ms_.append(med(o))
    put("q481", "region_decembers", float(len(xs))); put("q481", "xmas_worse", float(sum(a_ > b_ for a_, b_ in zip(xs, ms_))))
    put("q481", "xmas_miss_median_pct", med(xs)); put("q481", "ordinary_miss_median_pct", med(ms_))

    # q482: the reserve held for this winter is not in the tables (no grid's 2026-27 winter assessment); held: CAISO's own
    # summer 2026 assessment, and EIA-411's last release (November 2016), whose winter figures for 2026 are projections
    for r in rows("iso_reserve_margin_reports"):
        put("q482", "caiso_" + r["variable"], float(r["value"]))
    for r in rows("eia411_capacity_margins_annual"):
        if r["entity"] == "eia411:contiguous_u_s" and r["variable"] == "winter_capacity_margin" and r["ts_utc"][:4] in ("2015", "2026"):
            put("q482", "eia411_us_winter_margin_" + r["ts_utc"][:4], float(r["value"]))

    # q483: underground gas storage, the US: working gas capacity and total capacity (MMcf) and the fields, July 2026 (the newest
    # month) against July 2016; working capacity's highest month held
    for name, ent in (("working", "eia_gas_storage_capacity:NGA_EPG0_SACW0_NUS_MMCF"), ("total", "eia_gas_storage_capacity:N5290US2"),
                      ("fields", "eia_gas_storage_capacity:NA1394_NUS_8")):
        s = series("eia_gas_storage_capacity_monthly", ent)
        put("q483", f"{name}_2026_07", s["2026-07"]); put("q483", f"{name}_2016_07", s["2016-07"])
        if name == "working":
            put("q483", "working_max", max(s.values()))

    # q484: the Permian's crude (STEO's basin series, kbbl/d) over the US field production of crude (kbbl/d), the months both
    # hold of 2026 and the same months of 2016; percent
    pm = series("eia_basin_production_monthly", "eia:COPRPM", "crude_production")
    us = series("eia_petroleum_snd_monthly", "eia_petroleum_snd:MCRFPUS2", "field_production_per_day")
    for y in ("2026", "2016"):
        ms = [m for m in sorted(us) if m[:4] == "2026" and m in pm]
        ms = [y + m[4:] for m in ms]
        put("q484", f"months_{y}", len(ms))
        put("q484", f"permian_kbd_{y}", sum(pm[m] for m in ms) / len(ms)); put("q484", f"us_kbd_{y}", sum(us[m] for m in ms) / len(ms))
        put("q484", f"share_pct_{y}", 100 * sum(pm[m] for m in ms) / sum(us[m] for m in ms))

    # q484, extended for round Y25's kept finding (Y5) before route 1 was extended: the same months (January to July) of each year
    # 2015 (the basin series' first) to 2026, the Permian's mean and the US mean, and the share; and each state's mean of the same
    # months, 2016 and 2026 (EIA's crude by state, kbbl/d; states only: no region, no federal offshore area, and Alaska's North
    # Slope, which is within Alaska, not added); a state missing a month in either year is left out and counted
    ms7 = [m[5:] for m in us if m[:4] == "2026" and m in pm]
    for y in range(2015, 2027):
        mm = [f"{y}-{m}" for m in ms7]
        put("q484", f"yr_share_pct_{y}", 100 * sum(pm[m] for m in mm) / sum(us[m] for m in mm))
        put("q484", f"yr_permian_kbd_{y}", sum(pm[m] for m in mm) / len(mm))
    sd = collections.defaultdict(dict)
    for r in rows("eia_crude_production_state_monthly"):
        e = r["entity"].split(":")
        if r["variable"] != "field_production_per_day" or r["value"] == "" or not (e[1].startswith("S") and len(e[1]) == 3) or e[2] == "MANFPAK":
            continue
        if r["ts_utc"][:4] in ("2016", "2026") and r["ts_utc"][5:7] in ms7:
            sd[e[1][1:]][r["ts_utc"][:7]] = float(r["value"])
    left = 0
    for st_, d in sd.items():
        n16 = sum(1 for m in d if m[:4] == "2016"); n26 = sum(1 for m in d if m[:4] == "2026")
        if n16 != len(ms7) or n26 != len(ms7):
            left += 1
            continue
        a16 = sum(v for m, v in d.items() if m[:4] == "2016") / n16; a26 = sum(v for m, v in d.items() if m[:4] == "2026") / n26
        put("q484", f"st_kbd_2016_{st_}", a16); put("q484", f"st_kbd_2026_{st_}", a26)
    put("q484", "states_left_out", float(left))

    # q485: crude oil from federal and Native American land and water (ONRR, every oil series, bbl) over US field production
    # (kbbl, times 1,000), 2025 and 2015; the federal offshore part apart
    on = collections.defaultdict(float); off = collections.defaultdict(float)
    for r in rows("onrr_production_monthly"):
        if r["entity"].endswith(":oil") and r["value"] != "":
            on[r["ts_utc"][:4]] += float(r["value"])
            if ":offshore:" in r["entity"]:
                off[r["ts_utc"][:4]] += float(r["value"])
    usb = collections.defaultdict(float); usn = collections.Counter()
    for r in rows("eia_petroleum_snd_monthly"):
        if r["entity"] == "eia_petroleum_snd:MCRFPUS1" and r["variable"] == "field_production" and r["value"] != "":
            usb[r["ts_utc"][:4]] += 1000 * float(r["value"]); usn[r["ts_utc"][:4]] += 1
    for y in ("2025", "2015"):
        assert usn[y] == 12, (y, usn[y])
        put("q485", f"onrr_oil_bbl_{y}", on[y]); put("q485", f"us_oil_bbl_{y}", usb[y]); put("q485", f"share_pct_{y}", 100 * on[y] / usb[y])
        put("q485", f"offshore_share_pct_{y}", 100 * off[y] / usb[y])

    # q486: gas plant liquids' field production (kbbl/d) beside crude's (kbbl/d), the year's mean of months, 2025 and 2015 (crude
    # is held from 2015 only, in eia_petroleum_snd_monthly; found at the first run, before route 1 was written); liquids' share of
    # the two together, percent; the liquids alone in 2010
    ngl = series("eia_ngl_production_monthly", "eia_ngl_production:M_EPL2_FPF_NUS_MBBLD", "field_production_per_day")
    put("q486", "ngl_kbd_2010", sum(ngl[m] for m in ngl if m[:4] == "2010") / 12)
    for y in ("2025", "2015"):
        a = [ngl[m] for m in ngl if m[:4] == y]; c = [us[m] for m in us if m[:4] == y]
        assert len(a) == 12 and len(c) == 12, y
        put("q486", f"ngl_kbd_{y}", sum(a) / 12); put("q486", f"crude_kbd_{y}", sum(c) / 12)
        put("q486", f"ngl_share_pct_{y}", 100 * sum(a) / (sum(a) + sum(c)))

    # q487: coal produced by state (every coal rank, every mine type: the state's TOT:ALL row), 2024 (the newest year) and 2001;
    # the US is the sum of the states (an 'US' row, if any, is not added); the largest state and its share
    st = collections.defaultdict(float); us_row = {}
    for r in rows("eia_coal_production_annual"):
        e = r["entity"].split(":")
        if r["entity"] == "eia_coal_production:US:TOT:ALL" and r["variable"] == "production":
            us_row[r["ts_utc"][:4]] = float(r["value"])   # EIA's own US row, beside the sum of the states (amended before route 1)
        if r["variable"] == "production" and e[2] == "TOT" and e[3] == "ALL" and len(e[1]) == 2 and e[1] != "US" and r["geo"].startswith("US-"):
            st[(e[1], r["ts_utc"][:4])] += float(r["value"])
    for y in ("2024", "2001"):
        tot = sum(v for k, v in st.items() if k[1] == y)
        top = max((k for k in st if k[1] == y), key=st.get)
        put("q487", f"us_tons_{y}", tot); put("q487", f"wy_tons_{y}", st[("WY", y)]); put("q487", f"wy_share_pct_{y}", 100 * st[("WY", y)] / tot)
        put("q487", f"wv_tons_{y}", st[("WV", y)]); put("q487", f"ky_tons_{y}", st[("KY", y)])
        put("q487", f"top_is_wy_{y}", 1.0 if top[0] == "WY" else 0.0)
        put("q487", f"us_row_tons_{y}", us_row[y])

    # q488: the crude US refineries run: API gravity and sulfur (EIA's weighted averages), the mean of the months, 2025, 2015, 2008
    for name, ent in (("api", "eia_crude_quality:MCRAPUS2"), ("sulfur", "eia_crude_quality:MCRS1US2")):
        s = series("eia_crude_quality_monthly", ent)
        for y in ("2025", "2015", "2008"):
            v = [s[m] for m in s if m[:4] == y]
            assert len(v) == 12, (name, y)
            put("q488", f"{name}_{y}", sum(v) / 12)

    # q489: oil from the Gulf's federal leases (BOEM OGOR-A, every lease, kbbl), each year 1996 to 2025; 2025, 2015, the most and
    # its year; and over US field production
    g = collections.defaultdict(float)
    for r in rows("boem_ogor_lease_production_monthly"):
        if r["variable"] == "oil_production" and r["value"] != "":
            g[r["ts_utc"][:4]] += float(r["value"])
    full = {y: v for y, v in g.items() if "1996" <= y <= "2025"}
    top = max(full, key=full.get)
    put("q489", "gulf_kbbl_2025", g["2025"]); put("q489", "gulf_kbbl_2015", g["2015"]); put("q489", "gulf_kbbl_max", full[top]); put("q489", "gulf_max_year", float(top))
    put("q489", "gulf_share_pct_2025", 100 * 1000 * g["2025"] / usb["2025"]); put("q489", "gulf_share_pct_2015", 100 * 1000 * g["2015"] / usb["2015"])

    # q490: the EU's (EU27_2020) crude imports by partner, tonnes, 2025 and 2021; the largest partner each year and Russia's and
    # the United States' shares; Eurostat's own aggregates of partners are not counted as partners, and TOTAL is the whole
    AGG = {"TOTAL", "EU27_2020", "EU28", "EA19", "EA20", "AFR_OTH", "AME_LAT", "AME_OTH", "ASI_NME", "ASI_NME_OTH", "ASI_OTH", "CN_X_HK",
           "EUR_OTH", "EXT_EU27_2020", "EXT_EU28", "INTRA_EU27_2020", "INTRA_EU28", "NSP", "OPEC", "NOPEC", "EUR_OTH_X_EU", "OCE_OTH", "NAFTA",
           "AFR_N_OTH", "AFR_S_OTH", "ME_OTH", "OTH", "UNK"}
    P = collections.defaultdict(float)
    for r in rows("eurostat_crude_imports_monthly"):
        if r["x_geo_code"] == "EU27_2020" and r["ts_utc"][:4] in ("2025", "2021") and r["value"] != "":
            P[(r["x_partner"], r["ts_utc"][:4])] += float(r["value"])
    for y in ("2025", "2021"):
        tot = P[("TOTAL", y)]
        cand = {k[0]: v for k, v in P.items() if k[1] == y and k[0] not in AGG and not k[0].startswith(("EXT_", "INTRA_", "EU", "EA"))}
        top = max(cand, key=cand.get)
        put("q490", f"total_t_{y}", tot); put("q490", f"ru_share_pct_{y}", 100 * P[("RU", y)] / tot); put("q490", f"us_share_pct_{y}", 100 * P[("US", y)] / tot)
        put("q490", f"no_share_pct_{y}", 100 * P[("NO", y)] / tot); put("q490", f"top_share_pct_{y}", 100 * cand[top] / tot)
        print("q490", y, top, sorted(((v, k) for k, v in cand.items()), reverse=True)[:6])

    # q491: the EU's (EU27_2020) import dependency, all products (SIEC TOTAL), percent: 2024 (the newest), 2022, 2014, the most held
    s = series("eurostat_import_dependency_annual", "eurostat_import_dependency:EU27_2020:TOTAL")
    for y in ("2024", "2022", "2014"):
        put("q491", f"eu_{y}", s[y + "-01"])
    put("q491", "eu_max", max(s.values()))

    # q492: CO2 for each MWh: the UK's electricity supplied (DUKES 5.14, all fuels), 2025 and 2015; the lower 48's generation (ERW's
    # carbon intensity, US48, intensity_generation), the mean of 2025's twelve months
    s = series("desnz_uk_co2_intensity_annual", "desnz_ci:all_fuels")
    put("q492", "uk_2025", s["2025-01"]); put("q492", "uk_2015", s["2015-01"])
    u = series("carbon_intensity_monthly", "eia930:US48", "intensity_generation")
    v = [u[m] for m in u if m[:4] == "2025"]
    assert len(v) == 12
    put("q492", "us48_2025_mean_of_months", sum(v) / 12)

    # q493: Canada's generation (all classes), hydraulic turbines and the total of all types, January to July 2026 against the same
    # months of 2025, and of 2024; hydro's share
    hy = series("statcan_electricity_generation_monthly", "statcan_gen:ca:all:hydraulic_turbine")
    tt = series("statcan_electricity_generation_monthly", "statcan_gen:ca:all:total_all_types_of_electricity_generation")
    for y in ("2026", "2025", "2024"):
        ms = [f"{y}-{m:02d}" for m in range(1, 8)]
        put("q493", f"hydro_mwh_{y}", sum(hy[m] for m in ms)); put("q493", f"total_mwh_{y}", sum(tt[m] for m in ms))
        put("q493", f"hydro_share_pct_{y}", 100 * sum(hy[m] for m in ms) / sum(tt[m] for m in ms))

    # q494: the table holds the initial renewals only (to 60 years; found at the first run, before route 1 was written): the renewal
    # to 80 years is not held, so it is refused as asked. Held: renewals by status (a row is a plant's application); the units an
    # issued renewal covers (each "(Unit n)" in x_extended_operation, else one); issued renewals whose note says the plant has
    # permanently shut down; the units the NRC lists as operating
    c = collections.Counter(); units = 0; shut = 0
    for r in rows("nrc_license_actions"):
        if r["event_type"] != "license_renewal":
            continue
        c[r["status"]] += 1
        if r["status"] == "issued":
            units += max(1, r["x_extended_operation"].count("(Unit"))
            shut += "permanently shut" in r["x_note"]
    for k, v in c.items():
        put("q494", f"renewals_{k}", float(v))
    put("q494", "units_renewed", float(units)); put("q494", "renewed_plants_shut", float(shut))
    put("q494", "operating_units", float(sum(1 for r in rows("nrc_power_reactors") if r["status"] == "operating")))

    # q495: the advanced reactor applications under review (NRC): how many, and of what kind; ten years ago is not held
    c = collections.Counter(r["event_type"] for r in rows("nrc_new_reactor_applications"))
    put("q495", "applications", float(sum(c.values())))
    for k, v in c.items():
        put("q495", f"kind_{k}", float(v))

    # q496: ORNL's hydropower pipeline (31 December 2025): projects and MW by type (HY conventional, PSH pumped storage), and those
    # under construction
    n = collections.Counter(); mw = collections.defaultdict(float)
    for r in rows("ornl_hydropower_pipeline"):
        k = r["project_type"]; n[k] += 1; mw[k] += float(r["capacity_mw"] or 0)
        if r["status"] == "under_construction":
            n["uc"] += 1; mw["uc"] += float(r["capacity_mw"] or 0)
    for k in n:
        put("q496", f"n_{k}", float(n[k])); put("q496", f"mw_{k}", mw[k])

    # q497: homes (residential customers, EIA-861, observed rows) by part: A bundled by a utility, B energy only (a supplier that
    # is not the wires utility), D bundled by a Texas retail provider, C delivery only (the same homes as B, not added); 2025 and
    # 2015; a supplier's homes are B plus D, over A plus B plus D
    pc = collections.defaultdict(float)
    for r in rows("eia861_utility_sales"):
        if r["variable"] == "residential_customers" and r["ts_utc"][:4] in ("2025", "2015") and r["value"] != "":
            pc[(r["x_part"], r["ts_utc"][:4])] += float(r["value"])
    for y in ("2025", "2015"):
        for p_ in "ABCD":
            put("q497", f"part_{p_}_{y}", pc[(p_, y)])
        put("q497", f"supplier_share_pct_{y}", 100 * (pc[("B", y)] + pc[("D", y)]) / (pc[("A", y)] + pc[("B", y)] + pc[("D", y)]))

    # q498: utilities' efficiency programs, every state's 'reporting_year' rows of all sectors (TOT): energy savings (MWh) and
    # costs (incentives plus all other, USD), the newest year held and the first; the states holding a figure each year
    sv = collections.defaultdict(float); co = collections.defaultdict(float); ns = collections.Counter()
    for r in rows("eia_energy_efficiency_state_annual"):
        e = r["entity"].split(":")
        if e[2] != "reporting_year" or e[3] != "TOT" or r["value"] == "":
            continue
        y = r["ts_utc"][:4]
        if r["variable"] == "energy_savings":
            sv[y] += float(r["value"]); ns[y] += 1
        elif r["variable"] in ("customer_incentive", "all_other_costs"):
            co[y] += float(r["value"])
    # the reporting-year rows end with 2019 (found at the first run, before route 1 was written): 2019 and 2013, the first held
    for y in ("2019", "2013"):
        put("q498", f"savings_mwh_{y}", sv[y]); put("q498", f"cost_usd_{y}", co[y]); put("q498", f"states_{y}", float(ns[y]))
    put("q498", "savings_max_year", float(max(sv, key=sv.get))); put("q498", "savings_max", max(sv.values()))

    # q499: investor-owned utilities' plants: fuel expense, USD a MWh (EPA table 8.4), by plant type, 2025 and 2015
    for r in rows("eia_power_costs_annual"):
        if r["variable"] == "fuel_expense" and r["ts_utc"][:4] in ("2025", "2015"):
            put("q499", r["entity"].split(":")[-1] + "_" + r["ts_utc"][:4], float(r["value"]))

    # q500: the country's primary energy consumption (MER TETCBUS, TBtu): January to August of each year held from 1973; 2026, its
    # rank, the most and its year, and 2025
    s = series("eia_primary_energy_monthly", "eia:TETCBUS", "consumption")
    yrs = collections.defaultdict(float); cnt = collections.Counter()
    for m, v in s.items():
        if int(m[5:7]) <= 8:
            yrs[m[:4]] += v; cnt[m[:4]] += 1
    yrs = {y: v for y, v in yrs.items() if cnt[y] == 8}
    top = max(yrs, key=yrs.get)
    put("q500", "jan_aug_2026", yrs["2026"]); put("q500", "jan_aug_2025", yrs["2025"]); put("q500", "jan_aug_max", yrs[top])
    put("q500", "jan_aug_max_year", float(top)); put("q500", "rank_2026", float(1 + sum(v > yrs["2026"] for v in yrs.values())))
    put("q500", "years_held", float(len(yrs)))

    p = os.path.join(HERE, "answersAA.json")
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
    open(os.path.join(HERE, "count_check_aa.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" not in l or not r1)[:20000] if not r1 else "\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
