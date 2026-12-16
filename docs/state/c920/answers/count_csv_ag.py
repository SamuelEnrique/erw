"""Chain 920, Part AG, route 2: the headline figures of q601 to q620 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAG.json).

Written from questions_ag.md and the tables' shapes and parts (runs/c920/shapes_ag1.txt to shapes_ag4.txt, parts_ag_a.out to
parts_ag_e.out, read after the questions were committed) before route 1's code (runs/c920/body_ag.py) was written, as rounds Y19 to
Y30 asked: each figure is defined on its own; every series is matched to the header's own name for it; no total row is summed with
its parts; a superlative is taken over the whole table; part of a year is set only against the same part of other years; the first
year held is named as such; a stock is not set beside a flow. Every part column of a table was listed whole before a figure was
defined, and the parts each figure leaves out are named beside it. Since round Y29: the months each year holds were listed before a
span of years was compared. Since round Y30: where a share falls while its parts grow, both are counted.
Usage: python count_csv_ag.py   Writes count_check_ag.txt beside it; exit 1 if any figure differs or is missing from route 1.
"""
import calendar, collections, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def series(table, keep=lambda r: True, key=lambda r: (r["entity"], r["variable"])):
    d = {}
    for r in rows(table):
        if keep(r):
            d[(key(r), r["ts_utc"][:4])] = float(r["value"])
    return d


def main():
    # q601 (refused as asked: the table holds the plan's 960 hours of September and October 2026 only, so neither 2023 nor a whole
    # 2026 is held). What is held: each product's mean planned MW over the hours held, and the first and last hour.
    a = collections.defaultdict(list); ts = []
    for r in rows("ercot_as_quantities"):
        a[r["entity"].split(":")[1]].append(float(r["value"])); ts.append(r["ts_utc"])
    for k, v in a.items():
        put("q601", f"mean_mw_{k.lower()}", sum(v) / len(v))
    put("q601", "hours_rrs", float(len(a["RRS"]))); put("q601", "first_hour", min(ts)); put("q601", "last_hour", max(ts))

    # q602: DESNZ's de-rated capacity, all companies (desnz_cap:all:total, derated_capacity: wind, solar and small hydro already scaled
    # by DESNZ's factors), against the UK's maximum load (desnz_pl:uk max_load) and DESNZ's own share max_demand_share_of_capacity
    # (the load over the major power producers' de-rated capacity). Installed capacity is not in the table: no share of it is given.
    dc = series("desnz_uk_derated_capacity_annual", keep=lambda r: r["variable"] == "derated_capacity")
    for y in ("2010", "2015", "2025"):
        put("q602", f"derated_all_mw_{y}", dc[(("desnz_cap:all:total", "derated_capacity"), y)])
    tot = {y: v for (k, y), v in dc.items() if k[0] == "desnz_cap:all:total"}
    yb = max(tot, key=tot.get); put("q602", "derated_all_max_year", yb); put("q602", "derated_all_max_mw", tot[yb])
    put("q602", "derated_renewables_mw_2025", dc[(("desnz_cap:all:total_renewables", "derated_capacity"), "2025")])
    put("q602", "derated_fossil_mw_2025", dc[(("desnz_cap:all:total_fossil_fuels", "derated_capacity"), "2025")])
    put("q602", "derated_mpp_mw_2025", dc[(("desnz_cap:mpp:total", "derated_capacity"), "2025")])
    pl = series("desnz_uk_plant_loads_annual")
    put("q602", "uk_max_load_mw_2025", pl[(("desnz_pl:uk", "max_load"), "2025")])
    put("q602", "derated_all_over_max_load_2025", dc[(("desnz_cap:all:total", "derated_capacity"), "2025")] / pl[(("desnz_pl:uk", "max_load"), "2025")])
    sh = {y: v for (k, y), v in pl.items() if k == ("desnz_pl:uk", "max_demand_share_of_capacity")}
    put("q602", "max_demand_share_pct_2025", sh["2025"]); ys = max(sh, key=sh.get)
    put("q602", "max_demand_share_max_year", ys); put("q602", "max_demand_share_years", float(len(sh)))
    put("q602", "max_demand_share_first_year", min(sh))
    # Added for round Y31 (route 2 first): the latest year before 2025 whose share was at least 2025's, and that year's share.
    hs = max(y for y in sh if y < "2025" and sh[y] >= sh["2025"]); put("q602", "share_highest_since_year", hs); put("q602", "share_that_year", sh[hs])

    # q603: grid_peak_vs_capacity, 2025 (the one year held): peak_to_capacity, each of the seven grids; the highest and lowest.
    g = {}; xat = {}
    for r in rows("grid_peak_vs_capacity"):
        gr = r["entity"].split(":")[1]
        g[(gr, r["variable"])] = float(r["value"])
        if r["variable"] == "peak_demand_mw":
            xat[gr] = r["x_at"]
    grids = sorted({k[0] for k in g})
    for gr in grids:
        put("q603", f"peak_to_capacity_{gr}", g[(gr, "peak_to_capacity")])
    hi = max(grids, key=lambda z: g[(z, "peak_to_capacity")]); lo = min(grids, key=lambda z: g[(z, "peak_to_capacity")])
    put("q603", "highest_grid", hi); put("q603", "lowest_grid", lo)
    put("q603", "peak_mw_pjm", g[("pjm", "peak_demand_mw")]); put("q603", "capacity_mw_pjm", g[("pjm", "capacity_mw")])
    put("q603", "peak_hour_pjm", xat["pjm"]); put("q603", "capacity_over_peak_pct_caiso", g[("caiso", "capacity_over_peak_pct")])

    # q604: DESNZ's plant load factor of the major power producers' CCGT stations (desnz_pl:ccgt load_factor), 2025 against 2015 and
    # 2010; its highest and lowest years over all held.
    cc = {y: v for (k, y), v in pl.items() if k == ("desnz_pl:ccgt", "load_factor")}
    for y in ("2010", "2015", "2025"):
        put("q604", f"ccgt_lf_{y}", cc[y])
    put("q604", "ccgt_first_year", min(cc)); put("q604", "ccgt_max_year", max(cc, key=cc.get)); put("q604", "ccgt_max", max(cc.values()))
    put("q604", "ccgt_min_year", min(cc, key=cc.get)); put("q604", "ccgt_min", min(cc.values()))
    put("q604", "nuclear_lf_2025", pl[(("desnz_pl:nuclear", "load_factor"), "2025")])
    put("q604", "all_plant_lf_2025", pl[(("desnz_pl:all_plant", "load_factor"), "2025")])

    # q605: ERCOT's CDR (December 2025 report), units with status planned (every x_cdr_status beginning PLAN), installed MW by fuel
    # group: gas (GAS), solar (SOLAR-O, SOLAR-W, SOLAR-FW), storage (STORAGE), wind (WIND-O, WIND-C, WIND-P), diesel (DIESEL).
    # Every planned unit's in-service date falls in 2025 to 2029 but one storage unit's, which has none (counted, named).
    grp = {"GAS": "gas", "STORAGE": "storage", "DIESEL": "diesel"}
    pm = collections.Counter(); n = 0; yrs = []; op = collections.Counter(); nodate = 0
    for r in rows("ercot_cdr_units"):
        f_ = r["x_fuel"]; gname = grp.get(f_) or ("solar" if f_.startswith("SOLAR") else "wind" if f_.startswith("WIND") else f_.lower())
        if r["status"] == "planned":
            pm[gname] += float(r["capacity_mw"] or 0); n += 1
            if r["status_date"]:
                yrs.append(r["status_date"][:4])
            else:
                nodate += 1
        elif r["status"] == "operating":
            op[gname] += float(r["capacity_mw"] or 0)
    for k, v in pm.items():
        put("q605", f"planned_mw_{k}", v)
    put("q605", "planned_mw_total", sum(pm.values())); put("q605", "planned_units", float(n)); put("q605", "planned_no_date", float(nodate))
    put("q605", "planned_first_year", min(yrs)); put("q605", "planned_last_year", max(yrs))
    put("q605", "storage_share_pct", 100 * pm["storage"] / sum(pm.values()))
    put("q605", "operating_mw_total", sum(op.values())); put("q605", "operating_mw_gas", op["gas"]); put("q605", "operating_mw_storage", op["storage"])

    # q606: EIA's 24 uranium mills and in-situ recovery plants; EIA's status, the year 2025 and the second quarter of 2026 (the newest
    # quarter filled; the third and fourth are empty in the table).
    u = list(rows("eia_uranium_facilities"))
    put("q606", "facilities", float(len(u)))
    put("q606", "operating_2025", float(sum(r["x_status_2025"] == "operating" for r in u)))
    put("q606", "operating_2026q2", float(sum(r["x_status_second_quarter_2026"] == "operating" for r in u)))
    put("q606", "mills", float(sum(r["x_kind"] == "mill" for r in u)))
    put("q606", "mills_operating_2026q2", float(sum(r["x_kind"] == "mill" and r["x_status_second_quarter_2026"] == "operating" for r in u)))
    put("q606", "isr_operating_capacity_lb_2026q2", sum(float(r["x_capacity"]) for r in u if r["x_kind"] == "isr" and r["x_status_second_quarter_2026"] == "operating"))
    put("q606", "standby_2026q2", float(sum(r["x_status_second_quarter_2026"] == "standby" for r in u)))

    # q607: EIA's net summer capacity, all producers and all sources (<state>:TOT:ALL), 2015 against 2024 (the newest year held); the
    # 50 states and DC, not the US line.
    sc = {}
    for r in rows("eia_state_capacity_annual"):
        p_ = r["entity"].split(":")
        if p_[2] == "TOT" and p_[3] == "ALL" and r["ts_utc"][:4] in ("2015", "2024"):
            sc[(p_[1], r["ts_utc"][:4])] = float(r["value"])
    st = sorted({k[0] for k in sc if k[0] != "US"})
    gro = {s: sc[(s, "2024")] - sc[(s, "2015")] for s in st}; pct = {s: 100 * (sc[(s, "2024")] / sc[(s, "2015")] - 1) for s in st}
    b = max(gro, key=gro.get); put("q607", "most_mw_state", b); put("q607", "most_mw", gro[b]); put("q607", "most_mw_pct", pct[b])
    bp = max(pct, key=pct.get); put("q607", "most_pct_state", bp); put("q607", "most_pct", pct[bp])
    # DC is not a state and its base was small (amended before route 1): the fastest of the 50 states beside it.
    bs = max((s for s in st if s != "DC"), key=pct.get); put("q607", "most_pct_state_ex_dc", bs); put("q607", "most_pct_ex_dc", pct[bs])
    put("q607", "dc_mw_2015", sc[("DC", "2015")]); put("q607", "dc_mw_2024", sc[("DC", "2024")])
    put("q607", "tx_mw_2015", sc[("TX", "2015")]); put("q607", "tx_mw_2024", sc[("TX", "2024")])
    put("q607", "us_mw_2015", sc[("US", "2015")]); put("q607", "us_mw_2024", sc[("US", "2024")])
    put("q607", "tx_share_of_us_growth_pct", 100 * gro["TX"] / (sc[("US", "2024")] - sc[("US", "2015")]))
    put("q607", "states_fell", float(sum(v < 0 for v in gro.values()))); put("q607", "areas", float(len(st)))

    # q608: EIA-861 operational data, every utility's energy_losses summed, against retail_sales plus losses (what left the utilities
    # toward customers) and against total_disposition (which counts sales for resale, so energy passed between utilities twice).
    # Fewer utilities report losses in 2025 than in 2015 (amended before route 1): the share is also taken over only the utility and
    # state rows that report energy_losses, their own retail_sales beside their losses.
    s8 = collections.defaultdict(float); nl = collections.Counter(); per = collections.defaultdict(dict)
    for r in rows("eia861_operational_data"):
        y = r["ts_utc"][:4]
        if y in ("2015", "2025") and r["variable"] in ("energy_losses", "retail_sales", "total_disposition"):
            s8[(y, r["variable"])] += float(r["value"]); per[(y, r["entity"])][r["variable"]] = float(r["value"])
            if r["variable"] == "energy_losses":
                nl[y] += 1
    for y in ("2015", "2025"):
        lo_ = sum(d["energy_losses"] for (yy, e), d in per.items() if yy == y and "energy_losses" in d)
        rt_ = sum(d.get("retail_sales", 0.0) for (yy, e), d in per.items() if yy == y and "energy_losses" in d)
        put("q608", f"losses_share_reporting_pct_{y}", 100 * lo_ / (rt_ + lo_))
    for y in ("2015", "2025"):
        put("q608", f"losses_mwh_{y}", s8[(y, "energy_losses")]); put("q608", f"retail_mwh_{y}", s8[(y, "retail_sales")])
        put("q608", f"losses_share_pct_{y}", 100 * s8[(y, "energy_losses")] / (s8[(y, "retail_sales")] + s8[(y, "energy_losses")]))
        put("q608", f"losses_of_disposition_pct_{y}", 100 * s8[(y, "energy_losses")] / s8[(y, "total_disposition")])
        put("q608", f"utilities_with_losses_{y}", float(nl[y]))

    # q609: EIA's U.S. refinery and blender net input of crude oil (MCRRIUS1, thousand barrels a month), January to July (2026 holds
    # January to July only), per day of those months, 2026 against 2019 and 2025; the most a day in any month held (MCRRIUS2).
    m1 = {}; m2 = {}
    for r in rows("eia_refinery_inputs_monthly"):
        if r["entity"] == "eia_refinery_inputs:MCRRIUS1":
            m1[r["ts_utc"][:7]] = float(r["value"])
        elif r["entity"] == "eia_refinery_inputs:MCRRIUS2":
            m2[r["ts_utc"][:7]] = float(r["value"])
    put("q609", "months_2026", float(sum(k.startswith("2026") for k in m1)))
    for y in ("2019", "2025", "2026"):
        ms = [f"{y}-{i:02d}" for i in range(1, 8)]; days = sum(calendar.monthrange(int(y), i)[1] for i in range(1, 8))
        put("q609", f"kbd_jan_jul_{y}", sum(m1[m] for m in ms) / days)
    put("q609", "pct_2026_on_2019", 100 * (R2["q609"]["kbd_jan_jul_2026"] / R2["q609"]["kbd_jan_jul_2019"] - 1))
    put("q609", "pct_2026_on_2025", 100 * (R2["q609"]["kbd_jan_jul_2026"] / R2["q609"]["kbd_jan_jul_2025"] - 1))
    mb = max(m2, key=m2.get); put("q609", "max_month", mb); put("q609", "max_kbd", m2[mb]); put("q609", "kbd_2026_07", m2["2026-07"])
    put("q609", "first_month", min(m2))

    # q610: DESNZ's regional renewable generation (desnz_re:<region>:total), 2025: Scotland, Wales, Northern Ireland and England's nine
    # regions; not the england and uk lines, nor other_sites (generation not allotted to a region).
    rg = series("desnz_regional_renewables_annual", keep=lambda r: r["entity"].endswith(":total"), key=lambda r: r["entity"].split(":")[1])
    regs = [k for (k, y) in rg if y == "2025" and k not in ("england", "uk", "other_sites")]
    r25 = {k: rg[(k, "2025")] for k in regs}; srt = sorted(r25, key=r25.get, reverse=True)
    put("q610", "top_region", srt[0]); put("q610", "top_mwh_2025", r25[srt[0]]); put("q610", "second_region", srt[1]); put("q610", "second_mwh_2025", r25[srt[1]])
    put("q610", "uk_mwh_2025", rg[("uk", "2025")]); put("q610", "top_share_pct", 100 * r25[srt[0]] / rg[("uk", "2025")])
    put("q610", "regions", float(len(regs))); put("q610", "scotland_mwh_2015", rg[("scotland", "2015")])
    sco = series("desnz_regional_renewables_annual", keep=lambda r: r["entity"].startswith("desnz_re:scotland:") and r["ts_utc"][:4] == "2025")
    put("q610", "scotland_onshore_wind_mwh_2025", sco[(("desnz_re:scotland:onshore_wind", "generation"), "2025")])

    # q611: Statbel's gross production, natural gas (statbel_gep:be:natural_gas:natural_gas) over the total line; 2025 against 2018,
    # the first year held (ten years before is not held).
    be = series("statbel_be_electricity_production_annual", key=lambda r: r["entity"].replace("statbel_gep:be:", ""))
    put("q611", "first_year", min(y for (k, y) in be))
    for y in ("2018", "2025"):
        put("q611", f"gas_mwh_{y}", be[("natural_gas:natural_gas", y)]); put("q611", f"total_mwh_{y}", be[("total", y)])
        put("q611", f"gas_share_pct_{y}", 100 * be[("natural_gas:natural_gas", y)] / be[("total", y)])
    put("q611", "nuclear_mwh_2025", be[("nuclear_energy:nuclear_energy", "2025")]); put("q611", "solar_mwh_2025", be[("renewables_and_biofuels:solar_photovoltaic", "2025")])

    # q612: Statistics Denmark's electricity_imports over electricity_total_supply (production plus imports). Exports are not in the
    # table, so Denmark's use is not held: the share is of supply, not of use.
    dk = series("dst_dk_electricity_supply_annual", key=lambda r: r["variable"])
    shr = {y: 100 * dk[("electricity_imports", y)] / dk[("electricity_total_supply", y)] for (k, y) in dk if k == "electricity_imports"}
    for y in ("2015", "2025"):
        put("q612", f"imports_share_supply_pct_{y}", shr[y]); put("q612", f"imports_mwh_{y}", dk[("electricity_imports", y)])
        put("q612", f"production_mwh_{y}", dk[("electricity_production", y)])
    put("q612", "max_share_year", max(shr, key=shr.get))

    # q613: SORS's 2024 balance (the one year held), gross_production: thermal plants (sors:rs:thermal; the table does not name their
    # fuel), with and without the combined heat and power plants (sors:rs:chp), over the total.
    rs = series("sors_serbia_electricity_annual", key=lambda r: (r["entity"].split(":")[2], r["variable"]))
    t_ = rs[(("total", "gross_production"), "2024")]
    put("q613", "gross_mwh_2024", t_); put("q613", "thermal_share_pct_2024", 100 * rs[(("thermal", "gross_production"), "2024")] / t_)
    put("q613", "thermal_chp_share_pct_2024", 100 * (rs[(("thermal", "gross_production"), "2024")] + rs[(("chp", "gross_production"), "2024")]) / t_)
    put("q613", "hydro_share_pct_2024", 100 * rs[(("hydro", "gross_production"), "2024")] / t_)
    put("q613", "imports_mwh_2024", rs[(("total", "imports"), "2024")]); put("q613", "exports_mwh_2024", rs[(("total", "exports"), "2024")])

    # q614: ASUB's Åland, wind generation over the supply total (production on the islands plus imports from Sweden and Finland).
    ax = series("asub_aland_electricity_annual", key=lambda r: r["entity"].split(":")[2])
    wsh = {y: 100 * ax[("wind", y)] / ax[("total", y)] for (k, y) in ax if k == "wind"}
    for y in ("2005", "2015", "2025"):
        put("q614", f"wind_share_pct_{y}", wsh[y])
    put("q614", "wind_mwh_2025", ax[("wind", "2025")]); put("q614", "supply_mwh_2025", ax[("total", "2025")])
    put("q614", "max_share_year", max(wsh, key=wsh.get)); put("q614", "import_sweden_mwh_2025", ax[("import_sweden", "2025")])

    # q615: CZSO's 2024 gross production by region (czso_regions:<CZ-nn>:total), the 14 regions, not Czechia's line.
    cz = {}; nm = {}
    for r in rows("czso_cz_regional_electricity_annual"):
        p_ = r["entity"].split(":")
        if r["variable"] == "gross_production":
            cz[(p_[1], p_[2])] = float(r["value"])
            if p_[2] == "total":
                nm[p_[1]] = r["x_region"]
    reg = {k[0]: v for k, v in cz.items() if k[1] == "total" and k[0] != "CZ"}; o_ = sorted(reg, key=reg.get, reverse=True)
    put("q615", "regions", float(len(reg)))
    for i, k in enumerate(o_[:3]):
        put("q615", f"rank{i + 1}_region", nm[k]); put("q615", f"rank{i + 1}_mwh", reg[k])
    put("q615", "cz_mwh_2024", cz[("CZ", "total")]); put("q615", "top_share_pct", 100 * reg[o_[0]] / cz[("CZ", "total")])
    put("q615", "top_steam_mwh", cz[(o_[0], "steam")])

    # q616: Tajikistan's exports over its output (tajstat:tj:output), 2025 against 2015; imports beside.
    tj = series("stat_tj_tajikistan_electricity_annual", key=lambda r: r["entity"].split(":")[2])
    for y in ("2015", "2025"):
        put("q616", f"exports_share_pct_{y}", 100 * tj[("exports", y)] / tj[("output", y)])
    put("q616", "exports_mwh_2025", tj[("exports", "2025")]); put("q616", "imports_mwh_2025", tj[("imports", "2025")])
    put("q616", "output_mwh_2025", tj[("output", "2025")])
    ex = {y: v for (k, y), v in tj.items() if k == "exports"}; put("q616", "max_exports_year", max(ex, key=ex.get))

    # q617: NCSI's Oman, production and distribution totals (ncsi:om:total), 2025 against 2023, the first year held; solar by source.
    om = series("ncsi_oman_electricity_annual", key=lambda r: (r["entity"].split(":")[2], r["variable"]))
    for v_ in ("production", "distribution", "connections"):
        put("q617", f"{v_}_pct_2025_on_2023", 100 * (om[(("total", v_), "2025")] / om[(("total", v_), "2023")] - 1))
    put("q617", "production_mwh_2025", om[(("total", "production"), "2025")])
    put("q617", "solar_mwh_2023", om[(("solar", "production_by_source"), "2023")]); put("q617", "solar_mwh_2025", om[(("solar", "production_by_source"), "2025")])
    put("q617", "gas_share_pct_2025", 100 * om[(("gas", "production_by_source"), "2025")] / om[(("total", "production_by_source"), "2025")])

    # q618: Statistics Mauritius, generation_bagasse over generation_total; 2025 against 2022, the first year the sources are held.
    mu = series("statsmu_mauritius_electricity_annual", key=lambda r: r["variable"])
    for y in ("2022", "2025"):
        put("q618", f"bagasse_share_pct_{y}", 100 * mu[("generation_bagasse", y)] / mu[("generation_total", y)])
    put("q618", "bagasse_mwh_2025", mu[("generation_bagasse", "2025")]); put("q618", "renewable_share_pct_2025", mu[("renewable_share", "2025")])
    put("q618", "coal_share_pct_2025", 100 * mu[("generation_coal", "2025")] / mu[("generation_total", "2025")])
    put("q618", "oil_share_pct_2025", 100 * mu[("generation_fuel_oil_diesel", "2025")] / mu[("generation_total", "2025")])

    # q619: EDF SEI, oil = diesel plus oil_turbines, over each territory's supply total (Corsica's includes its links), 2024 (the
    # newest year held), the nine territories; Réunion against 2018 too.
    ed = series("edf_sei_islands_electricity_annual", key=lambda r: tuple(r["entity"].split(":")[1:]))
    ter = sorted({k[0] for (k, y) in ed})
    def oil(t, y):
        return 100 * (ed.get(((t, "diesel"), y), 0.0) + ed.get(((t, "oil_turbines"), y), 0.0)) / ed[((t, "total"), y)]
    for t in ter:
        put("q619", f"oil_share_pct_2024_{t}", oil(t, "2024"))
    put("q619", "territories_all_oil_2024", float(sum(oil(t, "2024") >= 99.95 for t in ter)))
    put("q619", "reunion_oil_share_pct_2018", oil("reunion", "2018"))
    put("q619", "reunion_bio_share_pct_2018", 100 * ed[(("reunion", "bioenergy"), "2018")] / ed[(("reunion", "total"), "2018")])
    put("q619", "reunion_bio_share_pct_2024", 100 * ed[(("reunion", "bioenergy"), "2024")] / ed[(("reunion", "total"), "2024")])
    put("q619", "reunion_coal_mwh_2018", ed[(("reunion", "coal"), "2018")]); put("q619", "reunion_coal_mwh_2024", ed[(("reunion", "coal"), "2024")])

    # q620 (refused as asked: Fiji's table holds Energy Fiji Limited's units produced and sold, no split by source). What is held:
    # the units produced, 2024 against 2011, the first year held.
    fj = series("fbos_fiji_electricity_annual", keep=lambda r: r["variable"] == "generation", key=lambda r: r["entity"])
    put("q620", "generation_mwh_2024", fj[("fbos:fj:efl", "2024")]); put("q620", "generation_mwh_2011", fj[("fbos:fj:efl", "2011")])
    put("q620", "pct_2024_on_2011", 100 * (fj[("fbos:fj:efl", "2024")] / fj[("fbos:fj:efl", "2011")] - 1))

    p = os.path.join(HERE, "answersAG.json")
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
    open(os.path.join(HERE, "count_check_ag.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
