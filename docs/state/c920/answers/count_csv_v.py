"""Chain 920, Part V, route 2: the headline figures of q381 to q400 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersV.json).

Written from questions_v.md before route 1's code (runs/c920/body_v.py) was written, as round Y19 asked: each figure here is
defined on its own, every unit of a headline is counted (every year, every state, every fuel), and no total row of a table is
ever summed with its parts. Route 1 is built afterwards to the same figure names.
Usage: python count_csv_v.py   Writes count_check_v.txt beside it; exit 1 if any figure differs or is missing from route 1.
"""
import csv, datetime, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
STATES = sorted("AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA RI SC SD TN TX UT VA VT WA WI WV WY".split())


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def num(x):
    return float(x) if x not in ("", None) else 0.0


def main():
    # q381: days (UTC) with at least one three-hour Kp of 7 or more (7o and up; 7- is 6.667)
    days = {}
    for r in rows("gfz_kp_index_3h"):
        if float(r["value"]) >= 7.0 - 1e-9:
            days.setdefault(r["ts_utc"][:4], set()).add(r["ts_utc"][:10])
    for y in ("1991", "2005", "2024", "2025", "2026"):
        put("q381", f"days_kp7_{y}", len(days.get(y, ())))
    put("q381", "max_days_2006_2023", max(len(days.get(str(y), ())) for y in range(2006, 2024)))

    # q382: deaths (direct plus indirect) by kind; cold = winter storm, heavy snow, blizzard, ice storm, (extreme) cold/wind chill; heat = heat, excessive heat
    COLD = {"winter_storm", "heavy_snow", "blizzard", "ice_storm", "extreme_cold_wind_chill", "cold_wind_chill"}
    HEAT = {"heat", "excessive_heat"}
    d = {"cold_2015_2025": 0.0, "heat_2015_2025": 0.0, "cold_winter_2025_26": 0.0, "heat_summer_2025": 0.0, "cold_direct_2015_2025": 0.0, "heat_direct_2015_2025": 0.0}
    for r in rows("noaa_ncei_storm_events"):
        t = r["event_type"]; m = r["event_date"][:7]
        if t not in COLD and t not in HEAT:
            continue
        dd = num(r["x_deaths_direct"]); di = num(r["x_deaths_indirect"])
        k = "cold" if t in COLD else "heat"
        if "2015" <= m[:4] <= "2025":
            d[f"{k}_2015_2025"] += dd + di; d[f"{k}_direct_2015_2025"] += dd
        if k == "cold" and "2025-12" <= m <= "2026-02":
            d["cold_winter_2025_26"] += dd + di
        if k == "heat" and "2025-06" <= m <= "2025-08":
            d["heat_summer_2025"] += dd + di
    for k, v in d.items():
        put("q382", k, v)

    # q383: share of each state's area in moderate drought or worse (d1); the newest map against the same week a year earlier
    D1 = {}
    for r in rows("usdm_drought_state_weekly"):
        if r["variable"] == "d1":
            D1.setdefault(r["ts_utc"][:10], {})[r["entity"].split(":")[1]] = float(r["value"])
    new = max(D1)
    old = (datetime.date.fromisoformat(new) - datetime.timedelta(days=364)).isoformat()
    for lab, dt in (("new", new), ("year_before", old)):
        v = D1[dt]
        put("q383", f"states_half_{lab}", sum(1 for x in v.values() if x >= 50))
        put("q383", f"states_any_{lab}", sum(1 for x in v.values() if x > 0))
        put("q383", f"mean_state_pct_{lab}", sum(v.values()) / len(v))

    # q384: Great Britain's demand on Christmas Day 2025 against 1 to 20 December 2025, every day
    G = {r["ts_utc"][:10]: float(r["value"]) for r in rows("elexon_gb_demand_daily")}
    base = [G[f"2025-12-{dd:02d}"] for dd in range(1, 21) if f"2025-12-{dd:02d}" in G]
    put("q384", "xmas_2025", G["2025-12-25"]); put("q384", "dec_1_20_2025_mean", sum(base) / len(base)); put("q384", "n_base_days", len(base))
    put("q384", "xmas_vs_dec", (G["2025-12-25"] / (sum(base) / len(base)) - 1) * 100)

    # q385: coal at the electric power sector's plants, the US, month's end
    C = {r["ts_utc"][:7]: float(r["value"]) for r in rows("eia_power_fuel_stocks_monthly") if r["entity"] == "eia_power_stocks:US:98:COL"}
    last = max(C); five = f"{int(last[:4]) - 5}{last[4:]}"
    put("q385", "tons_newest", C[last]); put("q385", "tons_five_years_before", C[five]); put("q385", "newest_vs_five", (C[last] / C[five] - 1) * 100)
    put("q385", "tons_oct_2025", C["2025-10"]); put("q385", "tons_oct_2020", C["2020-10"])

    # q386, q387: proved reserves over the year's production, the US
    for q, t, res, prod in (("q386", "eia_crude_reserves_annual", "eia_crude_reserves:R01:NUS", "eia_crude_reserves:R10:NUS"),
                            ("q387", "eia_gas_reserves_annual", "eia_gas_reserves:R11:NUS", "eia_gas_reserves:R20:NUS")):
        R = {}; Pd = {}
        for r in rows(t):
            if r["entity"] == res and r["variable"] == "proved_reserves":
                R[r["ts_utc"][:4]] = float(r["value"])
            elif r["entity"] == prod and r["variable"] == "production":
                Pd[r["ts_utc"][:4]] = float(r["value"])
        yrs = sorted(set(R) & set(Pd))
        ratio = {y: R[y] / Pd[y] for y in yrs}
        put(q, "years_newest", ratio[yrs[-1]]); put(q, "years_first", ratio[yrs[0]])
        put(q, "years_min", min(ratio.values())); put(q, "years_max", max(ratio.values()))
        put(q, "reserves_newest", R[yrs[-1]]); put(q, "reserves_first", R[yrs[0]])
        put(q, "after_over_first_reserves", sum(Pd[y] for y in yrs[1:]) / R[yrs[0]])

    # q388: operable refineries and their crude distillation capacity (barrels per calendar day), the US
    N = {}; K = {}
    for r in rows("eia_refinery_capacity_annual"):
        if r["entity"] == "eia_refinery_capacity:8_NA_8O0_NUS_C":
            N[r["ts_utc"][:4]] = float(r["value"])
        elif r["entity"] == "eia_refinery_capacity:8_NA_8D0_NUS_4":
            K[r["ts_utc"][:4]] = float(r["value"])
    put("q388", "refineries_1982", N["1982"]); put("q388", "refineries_2026", N["2026"])
    put("q388", "kbd_1982", K["1982"]); put("q388", "kbd_2026", K["2026"]); put("q388", "kbd_per_refinery_2026", K["2026"] / N["2026"])

    # q389: landfill gas projects EPA lists as operational, each project id once
    proj = {}
    for r in rows("epa_lmop_landfill_projects"):
        if r["lmop_status"] == "Operational":
            proj.setdefault(r["entity_id"].split(":")[2], (r["project_type_category"], num(r["capacity_mw"])))
    put("q389", "operational_projects", len(proj))
    put("q389", "electricity_projects", sum(1 for t, _ in proj.values() if t == "Electricity"))
    put("q389", "rng_projects", sum(1 for t, _ in proj.values() if t == "Renewable Natural Gas"))
    put("q389", "electricity_mw", sum(m for t, m in proj.values() if t == "Electricity"))

    # q390: electricity used at the site per building, CBECS 2018 (TBtu over buildings), MWh a building
    CB = {}
    for r in rows("eia_cbecs_commercial_buildings"):
        if r["variable"] in ("buildings", "consumption_electricity_site") and r["x_table"] == "C1":
            CB[(r["entity"], r["variable"])] = float(r["value"])
    for k, e in (("mall", "cbecs:principal_building_activity_mercantile_enclosed_and_strip_malls"), ("office", "cbecs:principal_building_activity_office"),
                 ("retail", "cbecs:principal_building_activity_mercantile_retail_other_than_mall"), ("all", "cbecs:all")):
        put("q390", f"mwh_per_building_{k}", CB[(e, "consumption_electricity_site")] * 1e12 / 3412.14 / 1000 / CB[(e, "buildings")])

    # q391: ERCOT's large loads and its record hour
    L = {}
    for r in rows("ercot_large_load_status"):
        L.setdefault(r["variable"], []).append((r["ts_utc"], float(r["value"])))
    for v in ("approved_to_energize_mw", "observed_nonsimultaneous_peak_mw", "observed_simultaneous_peak_mw", "new_submissions_mw"):
        put("q391", f"{v}_newest", max(L[v])[1])
    for v in ("approved_to_energize_mw", "observed_simultaneous_peak_mw"):
        put("q391", f"{v}_first", min(L[v])[1]); put("q391", f"{v}_reports", len({d for d, _ in L[v]}))
    put("q391", "simultaneous_change", (max(L["observed_simultaneous_peak_mw"])[1] / min(L["observed_simultaneous_peak_mw"])[1] - 1) * 100)
    pk = max(float(r["value"]) for r in rows("ercot_zone_load_hourly") if r["entity"] == "ercot:system")
    put("q391", "ercot_record_mw", pk)

    # q392: employment in NAICS 518210, every state summed, and Virginia, California
    E = {}
    for r in rows("census_cbp_hosting_annual"):
        if r["variable"] == "employment":
            E[(r["entity"].split(":")[1].upper(), r["ts_utc"][:4])] = float(r["value"])
    ny = max(y for _, y in E)
    put("q392", "jobs_states_newest", sum(v for (s, y), v in E.items() if y == ny and s in STATES))
    put("q392", "jobs_VA_newest", E[("VA", ny)]); put("q392", "jobs_CA_newest", E[("CA", ny)])
    put("q392", "jobs_states_2012", sum(v for (s, y), v in E.items() if y == "2012" and s in STATES))

    # q393: California's current-vintage auction settlement price, first and newest, and the highest
    PR = sorted((r["ts_utc"], float(r["value"])) for r in rows("carb_auction_allowance_prices") if r["entity"] == "carb:current_auction" and r["variable"] == "settlement_price")
    put("q393", "usd_first", PR[0][1]); put("q393", "usd_newest", PR[-1][1]); put("q393", "usd_max", max(v for _, v in PR))

    # q394: recharging points (Eurostat) and AFDC's charging ports, 2024 and 2025
    EU = {}
    for r in rows("eurostat_ev_recharging_annual"):
        if r["variable"] == "recharging_points":
            EU[(r["entity"].split(":")[1], r["ts_utc"][:4])] = float(r["value"])
    US = {r["ts_utc"][:4]: float(r["value"]) for r in rows("afdc_station_counts_annual") if r["entity"] == "afdc_st:US" and r["variable"] == "ev_ports"}
    put("q394", "nl_2025", EU[("NL", "2025")]); put("q394", "us_ports_2025", US["2025"]); put("q394", "us_ports_2024", US["2024"])
    put("q394", "europe_reporting_2024", sum(v for (g, y), v in EU.items() if y == "2024")); put("q394", "n_reporting_2024", sum(1 for (g, y) in EU if y == "2024"))

    # q395: HIFLD lines' length, km, every voltage class
    KM = {}
    for r in rows("hifld_transmission_lines"):
        KM[r["x_volt_class"]] = KM.get(r["x_volt_class"], 0.0) + num(r["x_length_km"])
    put("q395", "km_all", sum(KM.values())); put("q395", "km_500_and_up", KM.get("500", 0.0) + KM.get("735 AND ABOVE", 0.0))

    # q396: hydropower plants by the year the first unit came online (conventional, else pumped storage)
    FY = []; MW = []
    for r in rows("ornl_eha_hydropower_plants"):
        fy = r["hy_first_year"] or r["psh_first_year"]
        if fy:
            FY.append(int(float(fy))); MW.append((int(float(fy)), float(r["capacity_mw"] or 0)))
    put("q396", "mean_first_year", sum(FY) / len(FY)); put("q396", "plants_since_2000", sum(1 for y in FY if y >= 2000))
    put("q396", "mw_since_2000", sum(m for y, m in MW if y >= 2000)); put("q396", "plants_dated", len(FY))

    # q397: net import reliance, the US, the newest year, each mineral the table gives
    NI = {}
    for r in rows("usgs_mcs_critical_minerals"):
        if r["variable"] == "net_import_reliance" and r["geo"] == "US":
            NI.setdefault(r["ts_utc"][:4], {})[r["x_commodity"]] = float(r["value"])
    ny = max(NI)
    for k, c in (("graphite", "Graphite (Natural)"), ("cobalt", "Cobalt"), ("nickel", "Nickel"), ("manganese", "Manganese")):
        put("q397", f"nir_{k}", NI[ny][c])
    put("q397", "n_minerals_newest", len(NI[ny])); put("q397", "n_at_100", sum(1 for v in NI[ny].values() if v >= 100))

    # q398: the area inside the solar facilities' outlines, km2, all and Texas
    A = {}
    for r in rows("uspvdb_solar_facilities"):
        A[r["state"]] = A.get(r["state"], 0.0) + num(r["area_m2"])
    put("q398", "km2_all", sum(A.values()) / 1e6); put("q398", "km2_TX", A["TX"] / 1e6); put("q398", "km2_CA", A["CA"] / 1e6)

    # q399: Ontario's nuclear share of the generation the IESO reports, calendar years (UTC hours), 2020 and 2025
    O = {}
    for r in rows("ieso_generation_fuel_hourly"):
        if r["variable"].startswith("generation_") and r["ts_utc"][:4] in ("2020", "2025"):
            k = (r["ts_utc"][:4], r["variable"] == "generation_nuclear")
            O[k] = O.get(k, 0.0) + float(r["value"])
    for y in ("2020", "2025"):
        put("q399", f"nuclear_share_{y}", O[(y, True)] / (O[(y, True)] + O[(y, False)]) * 100)

    # q400: Scotland's and England's renewables over all generation, 2025: wind, hydro (not pumped storage), solar, bioenergy, wave and tidal,
    # major producers' and other generators' rows by name; never a total row in the sum
    RN = ("wind", "hydro", "solar", "bioenergy", "wave_tidal")
    S = {}
    for r in rows("desnz_uk_nations_electricity_annual"):
        if r["ts_utc"][:4] == "2025":
            S[r["entity"]] = float(r["value"])
    for n in ("scotland", "england"):
        ren = sum(S.get(f"desnz:{n}:{b}_{f}", 0.0) for b in ("mpp", "other") for f in RN)
        put("q400", f"renewable_share_{n}_2025", ren / S[f"desnz:{n}:generated_total"] * 100)
    wind_sc = S["desnz:scotland:mpp_wind"] + S["desnz:scotland:other_wind"]
    put("q400", "scotland_wind_over_consumption_2025", wind_sc / S["desnz:scotland:consumption_total"] * 100)
    put("q400", "scotland_transfer_to_england_2025", S["desnz:scotland:transfer_to_england"])

    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersV.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            ok_ = e_ is not None and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_v.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
