"""Chain 920, Part AB, route 2: the headline figures of q501 to q520 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAB.json).

Written from questions_ab.md and the tables' shapes (runs/c920/shapes_ab1.txt to shapes_ab4.txt, read after the questions were
committed) before route 1's code (runs/c920/body_ab.py) was written, as rounds Y19 to Y25 asked: each figure here is defined on
its own; every unit of a headline is counted (every series, every year, every state); no total row of a table is summed with its
parts (a sum takes one level); a superlative is taken over the whole table; part of a year is set only against the same part of
other years; the first year held is named as such; a rise is counted by place before it is said (round Y25).
Usage: python count_csv_ab.py   Writes count_check_ab.txt beside it; exit 1 if any figure differs or is missing from route 1.
"""
import collections, csv, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
COAL = {"BIT", "SUB", "LIG", "RC", "WC", "ANT", "SGC"}


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def main():
    # q501: homes on net metering with solar (EIA-861, every utility in every state, residential): photovoltaic customers in 2020
    # (the variable ends there) and photovoltaic installations from 2021 (EIA's new heading); 2025 the newest; by state in 2025
    pv = collections.defaultdict(float); st25 = collections.defaultdict(float)
    for r in rows("eia861_net_metering"):
        y = r["ts_utc"][:4]
        if r["value"] == "":
            continue
        if (r["variable"] == "photovoltaic_customers_residential" and y <= "2020") or (r["variable"] == "photovoltaic_installations_residential" and y >= "2021"):
            pv[y] += float(r["value"])
            if y == "2025":
                st25[r["x_state"]] += float(r["value"])
    for y in ("2015", "2020", "2021", "2025"):
        put("q501", f"pv_homes_{y}", pv[y])
    top = max(st25, key=st25.get)
    put("q501", "top_state_homes_2025", st25[top]); put("q501", "ca_homes_2025", st25["CA"]); put("q501", "states_2025", float(sum(1 for v in st25.values() if v > 0)))
    print("q501 top", top, sorted(st25.items(), key=lambda kv: -kv[1])[:5])

    # q502: working gas in underground storage by state at the end of November 2025 (the month's row), and the state's working
    # capacity that month; the US rows beside them; the states only (no region)
    wg = {}; wc = {}
    for r in rows("eia_gas_storage_state_monthly"):
        e = r["entity"].split(":")
        if e[1] == "SAO" and r["ts_utc"][:7] == "2025-11" and r["value"] != "" and (len(e[2]) == 3 and e[2][0] == "S" or e[2] == "NUS"):
            wg[e[2]] = float(r["value"])
    for r in rows("eia_gas_storage_capacity_monthly"):
        if r["variable"] == "working_capacity" and r["ts_utc"][:7] == "2025-11" and r["value"] != "" and r["entity"].startswith("eia_gas_storage_capacity:NGA_EPG0_SACW0_"):
            wc[r["entity"].split("_")[-2]] = float(r["value"])
    sts = [k for k in wg if k != "NUS"]
    top = max(sts, key=wg.get); topc = max((k for k in wc if k != "NUS"), key=wc.get)
    put("q502", "us_working_gas", wg["NUS"]); put("q502", "us_working_capacity", wc["NUS"]); put("q502", "us_full_pct", 100 * wg["NUS"] / wc["NUS"])
    put("q502", "top_working_gas", wg[top]); put("q502", "top_capacity", wc[top]); put("q502", "top_full_pct", 100 * wg[top] / wc[top])
    put("q502", "top_share_pct", 100 * wg[top] / wg["NUS"]); put("q502", "states_held", float(len(sts)))
    put("q502", "sum_states_working_gas", sum(wg[k] for k in sts))
    print("q502 top gas", top, "top capacity", topc, sorted(((wg[k], k) for k in sts), reverse=True)[:5])

    # q503: natural gas used as vehicle fuel, the US, 2024 (2025 may be partial: the header says so) and 2014; against all gas
    # delivered to consumers the same year
    g = {}
    for r in rows("eia_gas_other_uses_state_annual"):
        if r["entity"] in ("eia_gas_other_uses:VDV:NUS", "eia_gas_other_uses:VGT:NUS") and r["value"] != "":
            g[(r["entity"].split(":")[1], r["ts_utc"][:4])] = float(r["value"])
    for y in ("2024", "2014"):
        put("q503", f"vehicle_mmcf_{y}", g[("VDV", y)]); put("q503", f"delivered_mmcf_{y}", g[("VGT", y)])
        put("q503", f"vehicle_share_pct_{y}", 100 * g[("VDV", y)] / g[("VGT", y)])

    # q504: Finland's nuclear power over its total generation, each full year 2015 to 2025, from the months
    fi = collections.defaultdict(float); fn = collections.Counter()
    for r in rows("statfi_finland_electricity_monthly"):
        if r["variable"] in ("nuclear_power", "total_electricity_generation", "total_electricity_consumption", "net_imports_of_electricity") and r["value"] != "":
            fi[(r["variable"], r["ts_utc"][:4])] += float(r["value"]); fn[(r["variable"], r["ts_utc"][:4])] += 1
    for y in range(2015, 2026):
        y = str(y)
        assert fn[("nuclear_power", y)] == 12 and fn[("total_electricity_generation", y)] == 12, y
        put("q504", f"nuclear_share_pct_{y}", 100 * fi[("nuclear_power", y)] / fi[("total_electricity_generation", y)])
        put("q504", f"nuclear_mwh_{y}", fi[("nuclear_power", y)])
        put("q504", f"net_imports_mwh_{y}", fi[("net_imports_of_electricity", y)])

    # q505: Canada's natural gas pipeline exports to the US (CER, cer_gas_trade:CA), each full year 2010 to 2025, Mcf
    ex = collections.defaultdict(float); en = collections.Counter()
    for r in rows("cer_gas_trade"):
        if r["entity"] == "cer_gas_trade:CA" and r["variable"] == "exports" and r["value"] != "":
            ex[r["ts_utc"][:4]] += float(r["value"]); en[r["ts_utc"][:4]] += 1
    full = {y: v for y, v in ex.items() if en[y] == 12}
    put("q505", "exports_mcf_2025", full["2025"]); put("q505", "exports_mcf_2015", full["2015"]); put("q505", "exports_mcf_max", max(full.values()))
    put("q505", "exports_max_year", float(max(full, key=full.get))); put("q505", "years_held", float(len(full)))
    put("q505", "exports_mcf_min", min(full.values())); put("q505", "exports_min_year", float(min(full, key=full.get)))

    # q506: Sweden's electricity trade with every partner (Eurostat, partner TOTAL), 2024 (the newest) and 2014; its own supply
    # (SCB): generation is the sum of supply less imports, the months of the full year
    se = {}
    for r in rows("eurostat_electricity_trade_annual"):
        if r["entity"] == "eurostat_elec_trade:SE:TOTAL" and r["ts_utc"][:4] in ("2024", "2014") and r["value"] != "":
            se[(r["variable"], r["ts_utc"][:4])] = float(r["value"])
    sc = collections.defaultdict(float); scn = collections.Counter()
    for r in rows("scb_sweden_electricity_monthly"):
        if r["variable"] in ("sum_of_supply", "import") and r["ts_utc"][:4] in ("2024", "2014") and r["value"] != "":
            sc[(r["variable"], r["ts_utc"][:4])] += float(r["value"]); scn[(r["variable"], r["ts_utc"][:4])] += 1
    for y in ("2024", "2014"):
        assert scn[("sum_of_supply", y)] == 12 and scn[("import", y)] == 12, y
        gen = sc[("sum_of_supply", y)] - sc[("import", y)]
        put("q506", f"exports_mwh_{y}", se[("exports", y)]); put("q506", f"imports_mwh_{y}", se[("imports", y)])
        put("q506", f"net_exports_mwh_{y}", se[("exports", y)] - se[("imports", y)]); put("q506", f"generation_mwh_{y}", gen)
        put("q506", f"net_exports_share_pct_{y}", 100 * (se[("exports", y)] - se[("imports", y)]) / gen)

    # q507: Kenya's installed capacity (EPRA, total installed: interconnected, captive and off-grid), geothermal over the total,
    # as at 30 June 2024, 2025 and 2026; generation is not held
    ke = {}
    for r in rows("epra_kenya_electricity_annual"):
        if r["variable"] in ("capacity_total_installed_geothermal", "capacity_total_installed_total", "capacity_total_installed_hydro"):
            ke[(r["variable"], r["ts_utc"][:4])] = float(r["value"])
    for y, fy in (("2023", "2024"), ("2024", "2025"), ("2025", "2026")):
        put("q507", f"geo_mw_{fy}", ke[("capacity_total_installed_geothermal", y)]); put("q507", f"total_mw_{fy}", ke[("capacity_total_installed_total", y)])
        put("q507", f"geo_share_pct_{fy}", 100 * ke[("capacity_total_installed_geothermal", y)] / ke[("capacity_total_installed_total", y)])
        put("q507", f"hydro_mw_{fy}", ke[("capacity_total_installed_hydro", y)])

    # q508: the UK's interconnector flows (DUKES 5.13): the UK total's imports, exports and net imports, 2025 and 2015; each
    # link's net imports in 2025 (the links abroad only: the two transfers within the UK are not added)
    uk = {}; pair = {}
    for r in rows("desnz_uk_interconnector_flows_annual"):
        y = r["ts_utc"][:4]
        if r["entity"] == "desnz_ic:uk_total" and r["variable"] in ("imports", "exports", "net_imports") and y in ("2025", "2015"):
            uk[(r["variable"], y)] = float(r["value"])
        elif r["variable"] == "net_imports" and y == "2025" and r["entity"] != "desnz_ic:uk_total":
            pair[r["entity"].split(":")[1]] = float(r["value"])
    for y in ("2025", "2015"):
        for v in ("imports", "exports", "net_imports"):
            put("q508", f"{v}_mwh_{y}", uk[(v, y)])
    for k, v in pair.items():
        put("q508", f"net_imports_mwh_2025_{k}", v)
    print("q508 links", sorted(pair.items(), key=lambda kv: -kv[1]))
    # extended for Y7 (kept in round Y26), before route 1's extension: France's net imports every year held; the UK's imports and
    # exports every year; each link's imports in 2025
    for r in rows("desnz_uk_interconnector_flows_annual"):
        y = r["ts_utc"][:4]
        if r["entity"] == "desnz_ic:france" and r["variable"] == "net_imports":
            put("q508", f"fr_net_{y}", float(r["value"]))
        elif r["entity"] == "desnz_ic:uk_total" and r["variable"] in ("imports", "exports"):
            put("q508", f"uk_{r['variable']}_{y}", float(r["value"]))
        elif r["variable"] == "imports" and y == "2025" and r["entity"] != "desnz_ic:uk_total":
            put("q508", f"imports_2025_{r['entity'].split(':')[1]}", float(r["value"]))

    # q509: the Netherlands' net production from wind (onshore and offshore: net_wind) and sun (net_solar), over all net production,
    # January to July (the newest month held is July 2026) of 2026 and 2021, and the full years 2025 and 2020
    nl = collections.defaultdict(float); nn = collections.Counter()
    for r in rows("cbs_netherlands_electricity_monthly"):
        if r["variable"] in ("net_wind", "net_solar", "net_production", "net_natural_gas") and r["value"] != "":
            y, m = r["ts_utc"][:4], int(r["ts_utc"][5:7])
            nl[(r["variable"], y, "year")] += float(r["value"]); nn[(r["variable"], y)] += 1
            if m <= 7:
                nl[(r["variable"], y, "jj")] += float(r["value"])
    for y, part in (("2026", "jj"), ("2021", "jj"), ("2025", "year"), ("2020", "year")):
        if part == "year":
            assert nn[("net_production", y)] == 12, y
        tot = nl[("net_production", y, part)]
        put("q509", f"wind_sun_share_pct_{y}_{part}", 100 * (nl[("net_wind", y, part)] + nl[("net_solar", y, part)]) / tot)
        put("q509", f"wind_share_pct_{y}_{part}", 100 * nl[("net_wind", y, part)] / tot); put("q509", f"solar_share_pct_{y}_{part}", 100 * nl[("net_solar", y, part)] / tot)
        put("q509", f"gas_share_pct_{y}_{part}", 100 * nl[("net_natural_gas", y, part)] / tot)

    # q510: operating cooling systems (EIA-860, 2025), by their first cooling type code; by water type (saline among them); the
    # plants with any once-through system (ON, OC, OS)
    ct = collections.Counter(); wt = collections.Counter(); once = set(); plants = set()
    for r in rows("eia860_cooling_systems"):
        if r["status"] != "operating":
            continue
        ct[r["x_cooling_type_1"]] += 1; wt[r["x_water_type_code"]] += 1; plants.add(r["x_plant_code"])
        if r["x_cooling_type_1"] in ("ON", "OC", "OS"):
            once.add(r["x_plant_code"])
    for k, v in ct.items():
        put("q510", f"systems_type_{k or 'blank'}", float(v))
    for k, v in wt.items():
        put("q510", f"systems_water_{k or 'blank'}", float(v))
    put("q510", "systems", float(sum(ct.values()))); put("q510", "plants", float(len(plants))); put("q510", "plants_once_through", float(len(once)))

    # q511: operating boilers whose first fuel is coal (EIA-860 boilers, 2025), and their plants; the plants holding any operating
    # sulfur dioxide control (emission control equipment with an SO2 control id, operating); coal boilers at plants with none
    cb = collections.Counter()
    for r in rows("eia860_boilers"):
        if r["status"] == "operating" and r["x_primary_fuel_1"] in COAL:
            cb[r["x_plant_code"]] += 1
    so2 = {r["x_plant_code"] for r in rows("eia860_emission_controls") if r["status"] == "operating" and r["x_so2_control_id"] != ""}
    put("q511", "coal_boilers", float(sum(cb.values()))); put("q511", "coal_plants", float(len(cb)))
    put("q511", "coal_plants_with_so2", float(sum(1 for p in cb if p in so2))); put("q511", "coal_boilers_no_so2_plant", float(sum(v for p, v in cb.items() if p not in so2)))
    put("q511", "coal_plants_no_so2", float(sum(1 for p in cb if p not in so2)))

    # q512: WAPA's power rate by project and its total energy sold, fiscal years 2025 (October 2024 to September 2025) and 2008;
    # a home's average retail price (EIA, the US, residential) as the mean of the same twelve months
    wr = {}
    for r in rows("wapa_energy_sales_annual"):
        if r["ts_utc"][:4] in ("2024", "2007") and r["value"] != "":
            wr[(r["entity"].split(":")[1], r["variable"], r["ts_utc"][:4])] = float(r["value"])
    for (p_, v, y), val in wr.items():
        put("q512", f"{v}_{p_}_fy{int(y) + 1}", val)
    hp = [float(r["value"]) for r in rows("eia_retail_electricity_prices") if r["entity"] == "eia:retail_price:US:RES" and "2024-10" <= r["ts_utc"][:7] <= "2025-09" and r["value"] != ""]
    assert len(hp) == 12
    put("q512", "home_price_fy2025", sum(hp) / 12)

    # q513: every hydropower and pumped storage unit in ORNL's EHA database (2026): the median first year, capacity-weighted share
    # first in service before 1960, and the units with a refurbished year given
    fy = []; capb = 0.0; capt = 0.0; ref = 0
    for r in rows("ornl_eha_hydropower_units"):
        try:
            y = int(float(r["first_year"]))
        except ValueError:
            continue
        cap = float(r["capacity_mw"] or 0)
        fy.append(y); capt += cap; capb += cap if y < 1960 else 0.0
        ref += r["refurbished_year"] not in ("", "Unknown")
    put("q513", "units_dated", float(len(fy))); put("q513", "median_first_year", float(statistics.median(fy)))
    put("q513", "cap_before_1960_pct", 100 * capb / capt); put("q513", "units_refurbished", float(ref))
    put("q513", "units_before_1960", float(sum(1 for y in fy if y < 1960)))

    # q514: ethanol plants in EIA's 1 January 2026 list: how many, their capacity (million gallons a year), by state
    n = collections.Counter(); capg = collections.defaultdict(float)
    for r in rows("eia_biofuel_plants"):
        if r["x_year"] == "2026" and r["x_fuel"] == "ethanol":
            s_ = r["geo"][3:]; n[s_] += 1; capg[s_] += float(r["x_capacity_mmgal_per_year"] or 0)
    top = max(capg, key=capg.get)
    put("q514", "plants", float(sum(n.values()))); put("q514", "capacity_mmgal", sum(capg.values())); put("q514", "states", float(len(n)))
    put("q514", "top_plants", float(n[top])); put("q514", "top_capacity_mmgal", capg[top]); put("q514", "top_share_pct", 100 * capg[top] / sum(capg.values()))
    put("q514", "ia_plants", float(n["IA"])); put("q514", "ne_plants", float(n["NE"]))
    print("q514 top", top, sorted(capg.items(), key=lambda kv: -kv[1])[:5])

    # q515: the average price of US coal exports (EIA, every rank, every country, every district: the TOT:TOT:TOT row), USD a short
    # ton, 2025, 2015, and the most of the years held
    cp = {r["ts_utc"][:4]: float(r["value"]) for r in rows("eia_coal_trade_price_annual") if r["entity"] == "eia_coal_trade:Exports:TOT:TOT:TOT"}
    put("q515", "price_2025", cp["2025"]); put("q515", "price_2015", cp["2015"]); put("q515", "price_max", max(cp.values()))
    put("q515", "price_max_year", float(max(cp, key=cp.get))); put("q515", "years_held", float(len(cp)))

    # q516: the GRIP program's projects (DOE, the first two rounds): federal dollars of the projects not withdrawn; the projects of
    # one state, by state; the projects of more than one state, counted apart
    fed = 0.0; one = collections.defaultdict(float); multi = 0; nproj = 0
    for r in rows("doe_grip_selections"):
        if r["status"] == "withdrawn":
            continue
        v = float(r["x_federal_usd"] or 0); fed += v; nproj += 1
        sts = [x for x in r["x_states"].replace(";", ",").split(",") if x.strip()]
        if len(sts) == 1:
            one[sts[0].strip()] += v
        else:
            multi += 1
    top = max(one, key=one.get)
    put("q516", "federal_usd", fed); put("q516", "projects", float(nproj)); put("q516", "projects_multistate", float(multi))
    put("q516", "top_state_usd", one[top]); put("q516", "states_single", float(len(one)))
    print("q516 top", top, sorted(one.items(), key=lambda kv: -kv[1])[:5])

    # q517: LNG peak-shaving storage, the US: withdrawals and additions (MMcf), 2024 (the newest) and 2014; the US underground
    # storage withdrawals of 2024 summed from the months
    ln = {}
    for r in rows("eia_lng_storage_annual"):
        if r["geo"] == "US" and r["ts_utc"][:4] in ("2024", "2014") and r["value"] != "":
            ln[(r["variable"], r["ts_utc"][:4])] = float(r["value"])
    uw = 0.0; un = 0
    for r in rows("eia_gas_storage_state_monthly"):
        if r["entity"] == "eia_gas_storage:SAW:NUS" and r["ts_utc"][:4] == "2024" and r["value"] != "":
            uw += float(r["value"]); un += 1
    assert un == 12
    for y in ("2024", "2014"):
        put("q517", f"lng_withdrawals_mmcf_{y}", ln[("withdrawals", y)]); put("q517", f"lng_additions_mmcf_{y}", ln[("additions", y)])
    put("q517", "underground_withdrawals_mmcf_2024", uw); put("q517", "lng_share_pct_2024", 100 * ln[("withdrawals", "2024")] / (ln[("withdrawals", "2024")] + uw))

    # q518: crude oil by pipeline from PADD 2 (the Midwest) to PADD 3 (the Gulf Coast). Amended before route 1 (first run): the
    # table's header names eia:MCRMPP3P21 the Gulf Coast's receipts from the Midwest, the flow asked; eia:MCRMPP2P31, counted at
    # first, is the other way (the Midwest's receipts from the Gulf Coast) and is kept beside it. kbbl: each full year 2015 and 2025,
    # January to September 2026 against the same months of 2025, and the most of the full years held
    for ent, tag in (("eia:MCRMPP3P21", "south"), ("eia:MCRMPP2P31", "north")):
        pf = collections.defaultdict(float); pn = collections.Counter(); pj = collections.defaultdict(float)
        for r in rows("eia_padd_crude_pipeline_flows"):
            if r["entity"] == ent and r["value"] != "":
                y = r["ts_utc"][:4]; pf[y] += float(r["value"]); pn[y] += 1
                if int(r["ts_utc"][5:7]) <= 9:
                    pj[y] += float(r["value"])
        for y in ("2025", "2015"):
            assert pn[y] == 12, (ent, y)
            put("q518", f"{tag}_kbbl_{y}", pf[y]); put("q518", f"{tag}_kbd_{y}", pf[y] / 365)
        put("q518", f"{tag}_kbbl_jan_sep_2026", pj["2026"]); put("q518", f"{tag}_kbbl_jan_sep_2025", pj["2025"])
        fullp = {y: v for y, v in pf.items() if pn[y] == 12}
        put("q518", f"{tag}_kbbl_max", max(fullp.values())); put("q518", f"{tag}_max_year", float(max(fullp, key=fullp.get)))
        put("q518", f"{tag}_first_year", float(min(fullp)))
        print("q518", tag, {y: round(v / 1000) for y, v in sorted(fullp.items())})

    # q519: the construction firms that build power lines and plants (NAICS 2371) are not held: refused as asked. Held: employment
    # in NAICS 238 (specialty trade contractors, electricians among them) and 2362 (nonresidential building), the states summed,
    # 2023 (the newest) and 2018
    em = collections.defaultdict(float)
    for r in rows("census_cbp_construction_annual"):
        if r["variable"] == "employment" and r["ts_utc"][:4] in ("2023", "2018") and r["value"] != "":
            em[(r["entity"].split(":")[0], r["ts_utc"][:4])] += float(r["value"])
    for k, v in em.items():
        put("q519", f"{k[0]}_{k[1]}", v)

    # q520: drilling permits approved (APDs) on federal onshore land, the states summed, each fiscal year 2001 to 2025
    ap = collections.defaultdict(float)
    for r in rows("blm_oil_gas_statistics_annual"):
        if r["variable"] == "apds_approved" and r["value"] != "":
            ap[int(r["ts_utc"][:4]) + 1] += float(r["value"])
    put("q520", "apds_fy2025", ap[2025]); put("q520", "apds_fy2024", ap[2024]); put("q520", "apds_fy2015", ap[2015])
    put("q520", "apds_max", max(ap.values())); put("q520", "apds_max_fy", float(max(ap, key=ap.get)))
    put("q520", "apds_min", min(ap.values())); put("q520", "apds_min_fy", float(min(ap, key=ap.get))); put("q520", "years_held", float(len(ap)))
    # amended before route 1 (first run): the rise counted by state (round Y25's rule), fiscal 2025 against 2024
    bs = collections.defaultdict(float)
    for r in rows("blm_oil_gas_statistics_annual"):
        if r["variable"] == "apds_approved" and r["value"] != "" and r["ts_utc"][:4] in ("2023", "2024"):
            bs[(r["entity"].split(":")[1], int(r["ts_utc"][:4]) + 1)] += float(r["value"])
    for st_ in ("nm", "wy", "ut", "nd", "co"):
        put("q520", f"apds_{st_}_fy2025", bs[(st_, 2025)]); put("q520", f"apds_{st_}_fy2024", bs[(st_, 2024)])
    put("q520", "states_rose", float(sum(1 for (st_, y), v in bs.items() if y == 2025 and v > bs[(st_, 2024)])))
    put("q520", "states_fell", float(sum(1 for (st_, y), v in bs.items() if y == 2025 and v < bs[(st_, 2024)])))
    # extended for Y6 (kept in round Y26), before route 1's extension: permits and wells spud, the states summed, every fiscal year;
    # every state's permits in fiscal 2024 and 2025 (the map)
    sp_ = collections.defaultdict(float); stp = collections.defaultdict(float)
    for r in rows("blm_oil_gas_statistics_annual"):
        fy_ = int(r["ts_utc"][:4]) + 1
        if r["variable"] == "wells_spud" and r["value"] != "":
            sp_[fy_] += float(r["value"])
        if r["variable"] == "apds_approved" and r["value"] != "" and fy_ in (2024, 2025):
            stp[(r["entity"].split(":")[1], fy_)] = float(r["value"])
    for y in sorted(ap):
        put("q520", f"yr_apds_fy{y}", ap[y]); put("q520", f"yr_spud_fy{y}", sp_[y])
    for (st_, y), v in stp.items():
        put("q520", f"st_apds_{st_}_fy{y}", v)

    p = os.path.join(HERE, "answersAB.json")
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
    open(os.path.join(HERE, "count_check_ab.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l) if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
