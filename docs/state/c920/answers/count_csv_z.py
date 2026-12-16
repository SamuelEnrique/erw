"""Chain 920, Part Z, route 2: the headline figures of q461 to q480 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersZ.json).

Written from questions_z.md and the tables' shapes (runs/c920/peek_z*.out, read after the questions were committed) before
route 1's code (runs/c920/body_z.py) was written, as rounds Y19 to Y23 asked: each figure here is defined on its own; every unit of
a headline is counted (every series, every year, every hour); no total row of a table is summed with its parts (a sum takes one
level); a superlative is taken over the whole table; part of a year is set only against the same part of other years; the first
year held is named as such. Route 1 is built afterwards to the same figure names.
Usage: python count_csv_z.py   Writes count_check_z.txt beside it; exit 1 if any figure differs or is missing from route 1.
"""
import collections, csv, datetime, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def num(x):
    """A number EIA prints, or 0.0 for a blank or 'na' (counted as nothing, not filled)"""
    try:
        return float(x)
    except ValueError:
        return 0.0


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def main():
    # q461: per degree is not held; the winter peak hour (December of the year before to February) of the seven ISOs, metered,
    # against the mean of 2019 to 2021, and the part of the change the weather explains, the newest winter (2026) and the one before
    for r in rows("eia930_demand_weather"):
        v_ = r["variable"]; y = r["ts_utc"][:4]
        if v_.startswith("winter_peak_") and y in ("2025", "2026") and r["value"] != "":
            put("q461", f"{r['ba']}_{v_[len('winter_peak_'):]}_{y}", float(r["value"]))

    # q462: oil burned for electricity in 2025 by month (petroleum liquids: DFO, RFO, JF, KER, WO), the country and New England
    # (balancing authority ISNE); the generation from it, and all net generation of the month
    OIL = {"DFO", "RFO", "JF", "KER", "WO"}
    FU = collections.defaultdict(float); GE = collections.defaultdict(float); AL = collections.defaultdict(float)
    for r in rows("eia923_plant_fuel_monthly"):
        m = int(r["ts_utc"][5:7]); fu = r["entity"].split(":")[3]
        if r["variable"] == "net_generation":
            AL[m] += float(r["value"])
            if fu in OIL:
                GE[("us", m)] += float(r["value"])
                if r["x_ba_code"] == "ISNE":
                    GE[("isne", m)] += float(r["value"])
        elif r["variable"] == "fuel_consumed_electric" and fu in OIL:
            FU[("us", m)] += float(r["value"])
            if r["x_ba_code"] == "ISNE":
                FU[("isne", m)] += float(r["value"])
    for a in ("us", "isne"):
        for m in range(1, 13):
            put("q462", f"tbtu_{a}_{m:02d}", FU[(a, m)]); put("q462", f"mwh_{a}_{m:02d}", GE[(a, m)])
        put("q462", f"tbtu_{a}_year", sum(FU[(a, m)] for m in range(1, 13)))
    for m in range(1, 13):
        put("q462", f"mwh_all_{m:02d}", AL[m])

    # q463: generators of the multifuel file, operating, whose first fuel is natural gas: count and MW; those that can switch
    # to oil; of those, the ones that switch in an hour; and New England's (CT, MA, ME, NH, RI, VT)
    NE = {"CT", "MA", "ME", "NH", "RI", "VT"}
    c = collections.Counter(); mw = collections.defaultdict(float)
    for r in rows("eia860_multifuel_generators"):
        if r["status"] != "operating" or r["x_energy_source_1"] != "NG":
            continue
        cap = float(r["capacity_mw"]) if r["capacity_mw"] else 0.0
        keys = ["gas"]
        if r["x_switch_between_oil_and_natural_gas"] == "Y":
            keys.append("switch")
            # added after the check before round Y24: the switchers that report air permit or oil storage limits
            if r["x_air_permit_limits"] == "Y":
                keys.append("switch_air")
            if r["x_storage_limits"] == "Y":
                keys.append("switch_storage")
            if r["x_air_permit_limits"] != "Y" and r["x_storage_limits"] != "Y":
                keys.append("switch_neither")
            if r["x_time_to_switch_from_gas_to_oil"] == "1H":
                keys.append("switch_1h")
        if r["x_switch_between_oil_and_natural_gas"] == "Y":
            # for the kept line's map: the switchers' MW by state
            keys.append(f"switch_st_{r['x_state']}")
        if r["x_state"] in NE:
            keys += [k + "_ne" for k in keys if not k.startswith("switch_st_")]
        for k in keys:
            c[k] += 1; mw[k] += cap
    for k in ("gas", "switch", "switch_1h", "gas_ne", "switch_ne", "switch_1h_ne", "switch_air", "switch_storage", "switch_neither"):
        put("q463", f"n_{k}", c[k]); put("q463", f"mw_{k}", mw[k])
    for k in [k for k in mw if k.startswith("switch_st_")]:
        put("q463", f"mw_{k}", mw[k])

    # q464: SPP's generation on outage (entity spp:SPP, outage_mw_total), the hourly mean and the most of an hour: winter
    # 2025-26 (December to February, UTC hours), summer 2026 (June to August), February 2021; and the coldest day of winter
    # 2025-26 in SPP's weather (iso:spp temperature_f, the day's mean), its outage mean over the UTC hours 06:00 to 05:00 (Central)
    OU = {}
    for r in rows("generation_outages_hourly"):
        if r["entity"] == "spp:SPP" and r["variable"] == "outage_mw_total":
            OU[r["ts_utc"]] = float(r["value"])
    def win(a, b):
        xs = [v for t, v in OU.items() if a <= t[:7] <= b]
        return statistics.fmean(xs), max(xs), len(xs)
    for nm, a, b in (("winter", "2025-12", "2026-02"), ("summer", "2026-06", "2026-08"), ("feb2021", "2021-02", "2021-02"), ("winter_before", "2024-12", "2025-02")):
        m_, x_, n_ = win(a, b)
        put("q464", f"mean_{nm}", m_); put("q464", f"max_{nm}", x_); put("q464", f"hours_{nm}", n_)
    TD = {r["ts_utc"][:10]: float(r["value"]) for r in rows("noaa_grid_weather_daily") if r["entity"] == "iso:spp" and r["variable"] == "temperature_f"
          and ("2025-12-01" <= r["ts_utc"][:10] <= "2026-02-28")}
    cd = min(TD, key=TD.get); put("q464", "coldest_temp", TD[cd])
    d0 = datetime.datetime.strptime(cd, "%Y-%m-%d") + datetime.timedelta(hours=6)
    hs = [OU[(d0 + datetime.timedelta(hours=h)).strftime("%Y-%m-%dT%H:00:00Z")] for h in range(24) if (d0 + datetime.timedelta(hours=h)).strftime("%Y-%m-%dT%H:00:00Z") in OU]
    put("q464", "coldest_mean", statistics.fmean(hs)); put("q464", "coldest_hours", len(hs))

    # q465: the Lower 48's battery output (eia930:US48 net_generation_battery_mw): discharging (the positive hours) and charging
    # (the negative), 1 January to 13 December (UTC hours) of 2025 and of 2026; ERCOT's; and the hours each reported charging
    # (a negative hour): ERCOT reported none until December 2025, so the two years are not alike
    D = collections.defaultdict(float); H = collections.Counter(); NG_ = collections.Counter()
    for r in rows("eia930_all_storage"):
        t = r["ts_utc"]; y = t[:4]
        if y not in ("2025", "2026") or t[5:10] > "12-13" or r["value"] == "":
            continue
        v = float(r["value"]); b = r["ba"]
        if b in ("us48", "erco"):
            D[(b, y, "dis")] += max(v, 0.0); D[(b, y, "chg")] += min(v, 0.0); H[(b, y)] += 1; NG_[(b, y)] += v < 0
    for (b, y, k), v in D.items():
        put("q465", f"{b}_{k}_{y}", v)
    for (b, y), n in H.items():
        put("q465", f"{b}_hours_{y}", n); put("q465", f"{b}_negative_hours_{y}", NG_[(b, y)])

    # q466: CAISO's day-ahead reserve prices in the expanded system region (caiso:AS_CAISO_EXP: the region AS_CAISO's own prices
    # are nearly all zero), the mean of the hours of 15 July to 14 December (UTC days) of each of 2023 to 2026 (the table begins 14
    # July 2023): regulation up and down, spinning and non-spinning
    S = collections.defaultdict(list)
    for r in rows("caiso_as_prices"):
        t = r["ts_utc"]
        if r["entity"] == "caiso:AS_CAISO_EXP" and "07-15" <= t[5:10] <= "12-14" and r["value"] != "":
            S[(r["variable"].split("_")[-1], t[:4])].append(float(r["value"]))
    for (s_, y), xs in S.items():
        put("q466", f"{s_}_{y}", statistics.fmean(xs)); put("q466", f"{s_}_hours_{y}", len(xs))

    # q467: SPP's day-ahead reserve prices (spp:SPP): the mean of the hours of 1 January to 3 October (UTC days), 2025 and 2026;
    # regulation up and down, spinning and supplemental (the table begins 1 September 2024: three years ago refused)
    S = collections.defaultdict(list)
    for r in rows("spp_as_prices"):
        t = r["ts_utc"]; s_ = r["variable"].split("_")[-1]
        if r["entity"] == "spp:SPP" and s_ in ("regup", "regdn", "spin", "supp") and t[:4] in ("2025", "2026") and t[5:10] <= "10-03" and r["value"] != "":
            S[(s_, t[:4])].append(float(r["value"]))
    for (s_, y), xs in S.items():
        put("q467", f"{s_}_{y}", statistics.fmean(xs)); put("q467", f"{s_}_hours_{y}", len(xs))

    # q468: ERCOT's battery fleet (ercot:esr_fleet), February to August 2026 (the table holds no other months): the market value
    # at the hub average a MW (revenue_market_hub_usd_per_mw) and the day-ahead awards a MW, summed over the months; each month's
    for r in rows("ercot_storage_rt_monthly"):
        if r["entity"] == "ercot:esr_fleet" and r["variable"] in ("revenue_market_hub_usd_per_mw", "revenue_da_usd_per_mw", "mw", "days_held"):
            put("q468", f"{r['variable']}_{r['ts_utc'][5:7]}", float(r["value"]))
    m_ = R2["q468"]
    put("q468", "market_hub_per_mw_sum", sum(v for k, v in m_.items() if k.startswith("revenue_market_hub_usd_per_mw_")))
    put("q468", "da_per_mw_sum", sum(v for k, v in m_.items() if k.startswith("revenue_da_usd_per_mw_")))
    put("q468", "months", sum(1 for k in m_ if k.startswith("mw_")))

    # q469: the queue (Berkeley Lab, through 2025), requests still active: capacity_mw by type_clean (Battery, Solar,
    # Solar+Battery, Wind, Gas, all); and battery MW in every request, counted from each part (mw_1 to mw_3 whose type is Battery)
    C = collections.defaultdict(float); N = collections.Counter(); BP = 0.0; SP = 0.0
    for r in rows("lbnl_interconnection_queue"):
        if r["status"] != "active":
            continue
        cap = float(r["capacity_mw"]) if r["capacity_mw"] else 0.0
        C["all"] += cap; N["all"] += 1
        if r["type_clean"] in ("Battery", "Solar", "Solar+Battery", "Wind", "Gas"):
            C[r["type_clean"]] += cap; N[r["type_clean"]] += 1
        for i in (1, 2, 3):
            if r[f"type_{i}"] == "Battery" and r[f"mw_{i}"]:
                BP += float(r[f"mw_{i}"])
            if r[f"type_{i}"] == "Solar" and r[f"mw_{i}"]:
                SP += float(r[f"mw_{i}"])
    for k in C:
        put("q469", f"mw_{k}", C[k]); put("q469", f"n_{k}", N[k])
    put("q469", "battery_parts_mw", BP); put("q469", "solar_parts_mw", SP)

    # q470: requests with an interconnection agreement dated in each year (ia_date), every status, 2015 to 2025: MW and count;
    # and the signed requests not yet operating (interconnection_agreements_signed): MW, count, and the MW of the largest fuel
    for r in rows("lbnl_interconnection_queue"):
        y = r["ia_date"][:4]
        if y and "2015" <= y <= "2025":
            R2.setdefault("q470", {}); put("q470", f"mw_{y}", R2["q470"].get(f"mw_{y}", 0.0) + (float(r["capacity_mw"]) if r["capacity_mw"] else 0.0))
            put("q470", f"n_{y}", R2["q470"].get(f"n_{y}", 0) + 1)
    F = collections.defaultdict(float); n_s = 0
    for r in rows("interconnection_agreements_signed"):
        F[r["fuel"]] += float(r["capacity_mw"]) if r["capacity_mw"] else 0.0; n_s += 1
    put("q470", "signed_mw", sum(F.values())); put("q470", "signed_n", n_s); put("q470", "signed_top_mw", max(F.values()))

    # q471: FERC-714 summer peak forecasts, each planning area's own forecast: in the newest filing (vintage 2026-06-01, report
    # year 2025) the areas that forecast both 2026 and 2030, their sums; in the filing five years before (2021-06-01) those that
    # forecast both 2021 and 2025
    FC = collections.defaultdict(dict)
    for r in rows("ferc714_planning_area_forecasts"):
        if r["variable"] == "summer_peak_forecast_mw" and r["vintage"][:10] in ("2026-06-01", "2021-06-01") and r["value"] != "":
            FC[(r["vintage"][:4], r["entity"])][r["ts_utc"][:4]] = float(r["value"])
    for v, a, b in (("2026", "2026", "2030"), ("2021", "2021", "2025")):
        ks = [k for k in FC if k[0] == v and a in FC[k] and b in FC[k]]
        put("q471", f"areas_{v}", len(ks)); put("q471", f"first_{v}", sum(FC[k][a] for k in ks)); put("q471", f"fifth_{v}", sum(FC[k][b] for k in ks))
        # added after the check before round Y24: each area's own growth, the median; the rise of ERCOT, PJM and MISO (ferc714:58,
        # 119 and 203) as a share of the summed rise
        # (an area whose first year's forecast is 0 has no growth and is left out of the median)
        put("q471", f"median_area_growth_{v}", statistics.median(FC[k][b] / FC[k][a] * 100 - 100 for k in ks if FC[k][a] > 0))
        big = [k for k in ks if k[1] in ("ferc714:58", "ferc714:119", "ferc714:203")]
        put("q471", f"big3_rise_{v}", sum(FC[k][b] - FC[k][a] for k in big)); put("q471", f"big3_n_{v}", len(big))
    # added after round Y24: the areas that forecast both years in both filings, each filing's growth over its own four years;
    # and those areas without ERCOT, PJM and MISO
    BO = {k[1] for k in FC if k[0] == "2026" and "2026" in FC[k] and "2030" in FC[k]} & {k[1] for k in FC if k[0] == "2021" and "2021" in FC[k] and "2025" in FC[k]}
    put("q471", "areas_both", len(BO))
    for v, a, b in (("2026", "2026", "2030"), ("2021", "2021", "2025")):
        put("q471", f"both_growth_{v}", sum(FC[(v, e)][b] for e in BO) / sum(FC[(v, e)][a] for e in BO) * 100 - 100)
        ex = [e for e in BO if e not in ("ferc714:58", "ferc714:119", "ferc714:203")]
        put("q471", f"both_ex3_growth_{v}", sum(FC[(v, e)][b] for e in ex) / sum(FC[(v, e)][a] for e in ex) * 100 - 100)
        # for the kept line's run chart: the 82 areas' summed forecast for each of the five years, first year 1 (an area that
        # skips a middle year is not filled: the year's sum is over the areas that give it, and their count is put)
        for k_ in range(5):
            yy = str(int(a) + k_)
            put("q471", f"both_sum_{v}_{k_ + 1}", sum(FC[(v, e)][yy] for e in BO if yy in FC[(v, e)]))
            put("q471", f"both_n_{v}_{k_ + 1}", sum(1 for e in BO if yy in FC[(v, e)]))

    # q472: Census QSS, data processing and hosting (NAICS 518) and the electric utilities (2211): total revenue, not seasonally
    # adjusted, the fourth quarter of 2024 (the newest held), of 2019 and of 2014
    for r in rows("census_qss_utilities_hosting_quarterly"):
        if r["variable"] == "total_revenue" and r["ts_utc"][:10] in ("2024-10-01", "2019-10-01", "2014-10-01") and r["entity"] in ("census_qss:518", "census_qss:2211"):
            put("q472", f"rev_{r['entity'].split(':')[1]}_{r['ts_utc'][:4]}", float(r["value"]))

    # q473: capital spending of the listed electric utilities (SIC 4911 and 4931 in equity_universe), the year to 31 December
    # (capex_12m_usd, the latest filing of each), 2025 and 2020, the companies that report both; and the five largest of 2025
    U = {r["entity_id"] for r in rows("equity_universe") if r["sic"] in ("4911", "4931")}
    CX = {}
    for r in rows("equity_fundamentals_quarterly"):
        if r["entity"] in U and r["variable"] == "capex_12m_usd" and r["ts_utc"][:10] in ("2025-12-31", "2020-12-31") and r["value"] != "":
            k = (r["entity"], r["ts_utc"][:4])
            if k not in CX or r["vintage"] > CX[k][0]:
                CX[k] = (r["vintage"], float(r["value"]))
    both = [e for e in U if (e, "2025") in CX and (e, "2020") in CX]
    put("q473", "companies_universe", len(U)); put("q473", "companies_both", len(both))
    put("q473", "capex_2025", sum(CX[(e, "2025")][1] for e in both)); put("q473", "capex_2020", sum(CX[(e, "2020")][1] for e in both))
    put("q473", "top5_2025", sum(sorted((CX[(e, "2025")][1] for e in both), reverse=True)[:5]))

    # q474: gas pipeline projects completed (status completed), by the year of event_date: count, capacity (MMcf a day, where
    # given), miles (where given), 2023, 2024 and 2025; and the tracker's 2026 so far (August 2026), not set against a whole year
    for r in rows("eia_gas_pipeline_projects"):
        y = r["event_date"][:4]
        if r["status"] == "completed" and y in ("2023", "2024", "2025", "2026"):
            q = R2.setdefault("q474", {})
            q[f"n_{y}"] = q.get(f"n_{y}", 0) + 1
            q[f"mmcfd_{y}"] = q.get(f"mmcfd_{y}", 0.0) + num(r["x_capacity_mmcfd"])
            q[f"miles_{y}"] = q.get(f"miles_{y}", 0.0) + num(r["x_miles"])

    # q475: the greenhouse gas inventory, direct emissions by economic sector (direct:total), 2005 and 2022 (the newest held)
    for r in rows("epa_ghg_inventory_annual"):
        if r["variable"] == "direct:total" and r["ts_utc"][:4] in ("2005", "2022"):
            put("q475", f"{r['entity'].split(':')[1]}_{r['ts_utc'][:4]}", float(r["value"]))

    # q476: energy CO2 by state, all sectors and fuels (<state>:TT:TO), 2005 and 2022; the states and DC (not US)
    ST = collections.defaultdict(dict)
    for r in rows("eia_co2_state_annual"):
        p_ = r["entity"].split(":")
        if p_[2] == "TT" and p_[3] == "TO" and p_[1] != "US" and r["ts_utc"][:4] in ("2005", "2022"):
            ST[p_[1]][r["ts_utc"][:4]] = float(r["value"])
    ch = {s_: d["2022"] / d["2005"] - 1 for s_, d in ST.items() if "2005" in d and "2022" in d}
    put("q476", "states", len(ch)); put("q476", "most_cut_pct", min(ch.values()) * 100); put("q476", "rose", sum(1 for v in ch.values() if v > 0))
    put("q476", "most_rise_pct", max(ch.values()) * 100); put("q476", "median_pct", statistics.median(ch.values()) * 100)
    put("q476", "all_2005", sum(ST[s_]["2005"] for s_ in ch)); put("q476", "all_2022", sum(ST[s_]["2022"] for s_ in ch))

    # q477: eGRID 2023 subregions, CO2 output rate (co2_rate, kg a MWh): the most and the least; all subregions' CO2 over their
    # generation
    RT = {}; CO = 0.0; GN = 0.0
    for r in rows("egrid_subregions_annual"):
        if r["variable"] == "co2_rate":
            RT[r["entity"]] = float(r["value"])
        elif r["variable"] == "co2_emissions":
            CO += float(r["value"])
        elif r["variable"] == "net_generation":
            GN += float(r["value"])
    put("q477", "rate_max", max(RT.values())); put("q477", "rate_min", min(RT.values())); put("q477", "subregions", len(RT))
    put("q477", "rate_all_kg_mwh", CO * 1000 / GN)

    # q478: solar generators operating at the end of 2025, by operating year: MW, and MW that track the sun (single or dual
    # axis Y), 2015, 2020 and 2025
    T = collections.defaultdict(float)
    for r in rows("eia860_solar_generators"):
        y = r["x_operating_year"]
        if r["status"] == "operating" and y in ("2015", "2020", "2025") and r["capacity_mw"]:
            T[("all", y)] += float(r["capacity_mw"])
            if r["x_single_axis_tracking"] == "Y" or r["x_dual_axis_tracking"] == "Y":
                T[("track", y)] += float(r["capacity_mw"])
    for (k, y), v in T.items():
        put("q478", f"mw_{k}_{y}", v)

    # q479: wind plants' capacity factor in 2025 by commercial operation year, repowered plants left out: the median of plants
    # built 2020 to 2024, 2010 to 2014, and before 2006 (LBNL's periods 1998-99 to 2004-05)
    G = collections.defaultdict(list)
    for r in rows("lbnl_wind_capacity_factors"):
        if r["x_repower"]:
            continue
        c_ = r["x_cod"]; y = int(c_[:4])
        g = "new" if 2020 <= y <= 2024 else "mid" if 2010 <= y <= 2014 else "old" if y < 2006 else None
        if g:
            G[g].append(float(r["value"]))
    for g, xs in G.items():
        put("q479", f"median_{g}", statistics.median(xs)); put("q479", f"plants_{g}", len(xs))

    # q480: interchange between pairs of balancing authorities (x_level ba), January to November: for each pair and direction,
    # the sum of the months that ran that way; the largest of 2026 and that pair's same direction in 2025. A month whose two
    # reports differ by more than a tenth of the larger is left out (FPL and SEC, May and June 2026: one side reported 430 million
    # MWh in a month); the months left out are counted
    DI = collections.defaultdict(float); LO = collections.Counter()
    for r in rows("interchange_pair_monthly"):
        if r["x_level"] != "ba" or r["ts_utc"][:4] not in ("2025", "2026") or r["ts_utc"][5:7] == "12" or r["value"] == "":
            continue
        v = float(r["value"]); a, b = r["x_a"], r["x_b"]
        if r["x_basis"] == "mean" and abs(float(r["x_gap_mwh"])) > 0.1 * max(abs(float(r["x_a_report_mwh"])), abs(float(r["x_b_report_mwh"]))):
            LO[r["ts_utc"][:4]] += 1
            continue
        if v > 0:
            DI[(a, b, r["ts_utc"][:4])] += v
        elif v < 0:
            DI[(b, a, r["ts_utc"][:4])] += -v
    top = max((k for k in DI if k[2] == "2026"), key=DI.get)
    put("q480", "top_mwh_2026", DI[top]); put("q480", "top_mwh_2025", DI.get((top[0], top[1], "2025"), 0.0))
    put("q480", "back_mwh_2026", DI.get((top[1], top[0], "2026"), 0.0))
    put("q480", "pairs_2026", len({tuple(sorted(k[:2])) for k in DI if k[2] == "2026"}))
    put("q480", "left_out_2026", LO["2026"]); put("q480", "left_out_2025", LO["2025"])
    print("q480 top", top, sorted(((v, k) for k, v in DI.items() if k[2] == "2026"), reverse=True)[:6])

    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersZ.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            ok_ = e_ is not None and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_z.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
