"""Chain 920, Part AE, route 2: the headline figures of q561 to q580 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAE.json).

Written from questions_ae.md and the tables' shapes (runs/c920/shapes_ae1.txt to shapes_ae6.txt, read after the questions were
committed) before route 1's code (runs/c920/body_ae.py) was written, as rounds Y19 to Y28 asked: each figure is defined on its own;
every series is matched to the header's own name for it; no total row is summed with its parts; a superlative is taken over the
whole table; part of a year is set only against the same part of other years; the first year held is named as such; a stock is
not set beside a flow. Since round Y28: every part column of a table (sheet, status, reason, kind, rank, ownership) was listed
whole before a figure was defined, and the parts each figure leaves out are named beside it.
Usage: python count_csv_ae.py   Writes count_check_ae.txt beside it; exit 1 if any figure differs or is missing from route 1.
"""
import collections, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
EU27 = {"AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PL",
        "PT", "RO", "SE", "SI", "SK"}


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def main():
    # q561: CAISO's curtailed solar and wind, its day rows (curtailed_<fuel>_day_mwh: every day held, zero included; they equal the
    # sums of the five-minute rows to 2025 and the hourly rows by reason from 2026, so neither of those is added). 1 January to the
    # newest day held in 2026, against the same days of 2021; and each whole year 2019 to 2025.
    day = collections.defaultdict(float); newest = ""
    for r in rows("caiso_curtailment_intervals"):
        if r["freq"] == "P1D" and r["variable"] in ("curtailed_solar_day_mwh", "curtailed_wind_day_mwh"):
            day[(r["variable"].split("_")[1], r["ts_utc"][:10])] += float(r["value"])
            newest = max(newest, r["ts_utc"][:10])
    md = newest[5:]
    for y in ("2026", "2021"):
        for fu in ("solar", "wind"):
            put("q561", f"{fu}_mwh_span_{y}", sum(v for (f_, d), v in day.items() if f_ == fu and d[:4] == y and d[5:] <= md))
        put("q561", f"days_span_{y}", float(len({d for (f_, d) in day if f_ == "solar" and d[:4] == y and d[5:] <= md})))
        put("q561", f"total_mwh_span_{y}", R2["q561"][f"solar_mwh_span_{y}"] + R2["q561"][f"wind_mwh_span_{y}"])
    put("q561", "ratio_26_21", R2["q561"]["total_mwh_span_2026"] / R2["q561"]["total_mwh_span_2021"])
    put("q561", "solar_share_2026_pct", 100 * R2["q561"]["solar_mwh_span_2026"] / R2["q561"]["total_mwh_span_2026"])
    for y in range(2019, 2026):
        put("q561", f"total_mwh_year_{y}", sum(v for (f_, d), v in day.items() if d[:4] == str(y)))
    put("q561", "newest_day", float(newest.replace("-", "")))

    # q562: coal received at power plants by the state of the mine: rank "All" rows only (EIA's TOT, the sum of the ranks beside it;
    # the rank rows are not added), quantity (short tons). EIA's mine-state codes split three states (PAA and PAB, KYE and KYW, WVN
    # and WVS); they are joined to their state. 2025 (the newest year) and 2015. Receipts at the plants EIA-923 surveys only.
    JOIN = {"PAA": "PA", "PAB": "PA", "KYE": "KY", "KYW": "KY", "WVN": "WV", "WVS": "WV"}
    tons = collections.Counter(); dest = collections.defaultdict(set)
    for r in rows("eia_coal_receipts_annual"):
        if r["x_rank"] == "All" and r["variable"] == "quantity" and r["ts_utc"][:4] in ("2025", "2015"):
            s_ = JOIN.get(r["x_mine_state"], r["x_mine_state"]); y = r["ts_utc"][:4]
            tons[(s_, y)] += float(r["value"])
            if float(r["value"]) > 0:
                dest[(s_, y)].add(r["x_plant_state"])
    for y in ("2025", "2015"):
        st = {s_: v for (s_, y_), v in tons.items() if y_ == y}
        rank = sorted(st, key=st.get, reverse=True)
        put("q562", f"top_mine_state_{y}", rank[0]); put("q562", f"top_tons_{y}", st[rank[0]])
        put("q562", f"second_mine_state_{y}", rank[1]); put("q562", f"second_tons_{y}", st[rank[1]])
        put("q562", f"all_tons_{y}", sum(st.values())); put("q562", f"top_share_pct_{y}", 100 * st[rank[0]] / sum(st.values()))
        put("q562", f"top_plant_states_{y}", float(len(dest[(rank[0], y)])))
        put("q562", f"mine_states_{y}", float(len(st)))
    print("q562", sorted(((s_, y, round(v / 1e6, 1)) for (s_, y), v in tons.items() if y == "2025"), key=lambda x: -x[2])[:6])

    # q563: ERCOT's four coincident peaks (the summer months June to September, by ERCOT's definition: winter is not in the measure;
    # 2021 and 2026 are not held). Each year's largest of the four, and the hours of all 28 intervals held.
    cp = [(r["x_year"], r["x_month"], r["x_interval_local"], float(r["value"])) for r in rows("ercot_4cp_intervals")]
    put("q563", "intervals", float(len(cp))); put("q563", "years", float(len({c[0] for c in cp})))
    put("q563", "months_outside_jun_sep", float(sum(1 for c in cp if c[1][5:7] not in ("06", "07", "08", "09"))))
    put("q563", "start_16_or_17", float(sum(1 for c in cp if c[2][11:13] in ("16", "17"))))
    put("q563", "start_before_16", float(sum(1 for c in cp if c[2][11:13] < "16")))
    for y in ("2025", "2018"):
        top = max((c for c in cp if c[0] == y), key=lambda c: c[3])
        put("q563", f"max_mw_{y}", top[3]); put("q563", f"max_interval_{y}", top[2])
    put("q563", "max_change_pct", 100 * (R2["q563"]["max_mw_2025"] / R2["q563"]["max_mw_2018"] - 1))
    print("q563", sorted(cp))

    # q564: ORNL's potential at dams that make no power (the 2012 assessment; every row a dam over 1 MW). Dams on a border have an
    # empty geo and are not given to a state.
    nd = [(r["name"], r["geo"], float(r["capacity_mw"]), r["potential_mwh_year"]) for r in rows("ornl_npd_potential")]
    put("q564", "dams", float(len(nd))); put("q564", "total_mw", sum(d[2] for d in nd))
    put("q564", "mwh_year", sum(float(d[3]) for d in nd if d[3] != "")); put("q564", "mwh_year_blank", float(sum(1 for d in nd if d[3] == "")))
    srt = sorted(nd, key=lambda d: -d[2])
    put("q564", "top_name", srt[0][0]); put("q564", "top_mw", srt[0][2]); put("q564", "top10_mw", sum(d[2] for d in srt[:10]))
    put("q564", "top10_share_pct", 100 * R2["q564"]["top10_mw"] / R2["q564"]["total_mw"])
    put("q564", "dams_over_100mw", float(sum(1 for d in nd if d[2] > 100)))
    bys = collections.Counter()
    for d in nd:
        if d[1]:
            bys[d[1][3:]] += d[2]
    t_ = max(bys, key=bys.get); put("q564", "top_state", t_); put("q564", "top_state_mw", bys[t_])
    put("q564", "border_dams", float(sum(1 for d in nd if not d[1]))); put("q564", "border_mw", sum(d[2] for d in nd if not d[1]))
    print("q564", srt[:5], bys.most_common(4))

    # q565: EPA AVERT, the CO2 avoided by a uniform cut in demand (co2_rate_avoided_uniform_ee, kg a retail MWh: EPA's rate for a
    # change spread evenly over every hour), each region, 2023 (the newest year); the national (EPA's weighted average) kept apart.
    av = {}
    for r in rows("epa_avert_co2_rates_annual"):
        if r["variable"] == "co2_rate_avoided_uniform_ee":
            av[(r["entity"].split(":")[1], r["ts_utc"][:4])] = float(r["value"])
    reg = {k: v for (k, y), v in av.items() if y == "2023" and k != "national"}
    hi = max(reg, key=reg.get); lo = min(reg, key=reg.get)
    put("q565", "top_region", hi); put("q565", "top_kg_mwh", reg[hi]); put("q565", "low_region", lo); put("q565", "low_kg_mwh", reg[lo])
    put("q565", "regions", float(len(reg))); put("q565", "national_2023", av[("national", "2023")]); put("q565", "national_2017", av[("national", "2017")])
    put("q565", "top_over_low", reg[hi] / reg[lo])
    print("q565", sorted(reg.items(), key=lambda kv: -kv[1]))

    # q566: Northern Ireland's wind (renewable_generation of dfe_ni:gb-nir:wind) against all generation (renewable_generation plus
    # non_renewable_generation of dfe_ni:gb-nir:total; the fuels' own rows are their parts and are not added), 2025: winter January,
    # February, December; summer June to August; the year. Net imports are not generation and not counted.
    ni = collections.Counter()
    for r in rows("dfe_ni_electricity_monthly"):
        y, m = r["ts_utc"][:4], int(r["ts_utc"][5:7])
        if y not in ("2025", "2018"):
            continue
        if r["entity"] == "dfe_ni:gb-nir:wind" and r["variable"] == "renewable_generation":
            k = "w"
        elif r["entity"] == "dfe_ni:gb-nir:total" and r["variable"] in ("renewable_generation", "non_renewable_generation"):
            k = "t"
        else:
            continue
        ni[(k, y, "year")] += float(r["value"])
        if m in (1, 2, 12):
            ni[(k, y, "winter")] += float(r["value"])
        if m in (6, 7, 8):
            ni[(k, y, "summer")] += float(r["value"])
    for p in ("winter", "summer", "year"):
        put("q566", f"wind_share_pct_{p}_2025", 100 * ni[("w", "2025", p)] / ni[("t", "2025", p)])
        put("q566", f"wind_mwh_{p}_2025", ni[("w", "2025", p)])
    put("q566", "wind_share_pct_year_2018", 100 * ni[("w", "2018", "year")] / ni[("t", "2018", "year")])
    put("q566", "winter_over_summer_mwh", ni[("w", "2025", "winter")] / ni[("w", "2025", "summer")])

    # q567: refused as asked (Eurostat's table holds homes' electricity by end use, MWh: no price). Held: the share of homes'
    # electricity used to heat space, 2024, each area that splits it (the EU27 aggregate kept apart; areas reporting no split have no row).
    he = collections.defaultdict(dict)
    for r in rows("eurostat_household_electricity_annual"):
        if r["ts_utc"][:4] == "2024" and r["variable"] in ("total", "space_heating"):
            he[r["x_geo_code"]][r["variable"]] = float(r["value"])
    sh = {g: 100 * d["space_heating"] / d["total"] for g, d in he.items() if g != "EU27_2020" and d.get("total", 0) > 0 and "space_heating" in d}
    hi = max(sh, key=sh.get); lo = min(sh, key=sh.get)
    put("q567", "top_heating_geo", hi); put("q567", "top_heating_pct", sh[hi]); put("q567", "low_heating_geo", lo); put("q567", "low_heating_pct", sh[lo])
    put("q567", "areas", float(len(sh))); put("q567", "eu27_heating_pct", 100 * he["EU27_2020"]["space_heating"] / he["EU27_2020"]["total"])
    print("q567", sorted(((g, round(v, 1)) for g, v in sh.items()), key=lambda x: -x[1]))

    # q568: Europe's public recharging points (Eurostat road_if_rchevpow), the TOTAL power code and the DC code (direct current, the
    # fast ones), EU members only (Greece is EL), summed over the members that give the code in both 2021 and 2025; 2025 the newest.
    ev = {}
    for r in rows("eurostat_ev_recharging_power_annual"):
        if r["x_power"] in ("TOTAL", "DC") and r["x_geo_code"] in EU27 and r["ts_utc"][:4] in ("2021", "2025"):
            ev[(r["x_power"], r["x_geo_code"], r["ts_utc"][:4])] = float(r["value"])
    for pw in ("TOTAL", "DC"):
        both = {g for (p_, g, y) in ev if p_ == pw and (pw, g, "2021") in ev and (pw, g, "2025") in ev}
        a, b = sum(ev[(pw, g, "2025")] for g in both), sum(ev[(pw, g, "2021")] for g in both)
        k = pw.lower()
        put("q568", f"{k}_points_2025", a); put("q568", f"{k}_points_2021", b); put("q568", f"{k}_ratio", a / b); put("q568", f"{k}_members", float(len(both)))
    t25 = {g: v for (p_, g, y), v in ev.items() if p_ == "TOTAL" and y == "2025"}
    t_ = max(t25, key=t25.get); put("q568", "top_member_2025", t_); put("q568", "top_member_points_2025", t25[t_])
    print("q568", sorted(t25.items(), key=lambda kv: -kv[1])[:5])

    # q569: refused as asked (no fuel split: the balance gives plant classes, and coal is not one; 2022 is the first year held, so no
    # ten years). Held, amounts only: the transformation output (the four plant classes sum to it), and the electricity column's
    # primary production of hydro, wind and solar, 2025 against 2022. Corrected before route 1 was committed (16 December, 10:22 UTC):
    # the first definition took the plant classes as thermal, but they sum to the whole output, and the table does not say whether the
    # primary production rows are inside it, so no share of output is given.
    kz = collections.Counter()
    for r in rows("stat_kz_kazakhstan_electricity_annual"):
        kz[(r["entity"].split(":")[2], r["ts_utc"][:4])] += float(r["value"])
    for y in ("2025", "2022"):
        put("q569", f"output_mwh_{y}", kz[("output", y)]); put("q569", f"classes_mwh_{y}", sum(kz[(k, y)] for k in ("tpp_main", "tpp_secondary", "chpp_main", "chpp_secondary")))
        put("q569", f"wind_solar_mwh_{y}", kz[("wind", y)] + kz[("solar", y)]); put("q569", f"hydro_mwh_{y}", kz[("hydro", y)])
    put("q569", "output_change_pct", 100 * (kz[("output", "2025")] / kz[("output", "2022")] - 1))
    put("q569", "wind_solar_ratio", R2["q569"]["wind_solar_mwh_2025"] / R2["q569"]["wind_solar_mwh_2022"])

    # q570: Peru's crude oil (bcrp_pe:crude_oil, kbbl a month; natural gas liquids are another series, not added): whole years 2000
    # (the first held) to 2025; January to August 2026 against the same months of 2025.
    pe = collections.Counter(); pm = collections.Counter()
    for r in rows("bcrp_peru_hydrocarbons_monthly"):
        if r["entity"] == "bcrp_pe:crude_oil":
            pe[r["ts_utc"][:4]] += float(r["value"])
            if int(r["ts_utc"][5:7]) <= 8:
                pm[r["ts_utc"][:4]] += float(r["value"])
    full = {y: v for y, v in pe.items() if y <= "2025"}
    put("q570", "crude_kbbl_2025", pe["2025"]); put("q570", "crude_kbbl_2015", pe["2015"]); put("q570", "change_25_15_pct", 100 * (pe["2025"] / pe["2015"] - 1))
    pk = max(full, key=full.get); put("q570", "peak_year", float(pk)); put("q570", "peak_kbbl", full[pk])
    lw = min(full, key=full.get); put("q570", "low_year", float(lw)); put("q570", "low_kbbl", full[lw])
    put("q570", "ja_2026_kbbl", pm["2026"]); put("q570", "ja_2025_kbbl", pm["2025"]); put("q570", "ja_change_pct", 100 * (pm["2026"] / pm["2025"] - 1))
    print("q570", sorted((y, round(v)) for y, v in full.items()))

    # q571: SPP's queue, status active only (withdrawn, completed, suspended and blank left out), MW by kind of the ISO's own words:
    # battery (begins "Battery"), hybrid (begins "Hybrid": solar or wind with storage, mostly), solar (begins "Solar"), wind (begins
    # "wind", any case), thermal (begins "Thermal": gas in all but one coal and two diesel positions), other.
    sp = collections.Counter(); spn = collections.Counter()
    for r in rows("spp_interconnection_queue"):
        if r["status"] != "active":
            continue
        ft = r["fuel_technology"]; l_ = ft.lower()
        k = "battery" if l_.startswith("battery") else "hybrid" if l_.startswith("hybrid") else "solar" if l_.startswith("solar") else "wind" if l_.startswith("wind") else "thermal" if l_.startswith("thermal") else "other"
        sp[k] += float(r["capacity_mw"] or 0); spn[k] += 1
    tot = sum(sp.values())
    put("q571", "all_mw", tot); put("q571", "positions", float(sum(spn.values())))
    for k in ("battery", "hybrid", "solar", "wind", "thermal", "other"):
        put("q571", f"{k}_mw", sp[k]); put("q571", f"{k}_share_pct", 100 * sp[k] / tot); put("q571", f"{k}_positions", float(spn[k]))

    # q572: Belgium's nuclear (energy_charts:be:nuclear, public_net_power, MW an hour = MWh) against its load (energy_charts:be:load),
    # January to March (the months of 2026 whose every hour has a nuclear figure), 2026 against 2021; whole years 2025 and 2021; and,
    # month by month in 2026, the hours with a nuclear figure and with a zero. Corrected before route 1 was committed (16 December,
    # 10:22 UTC): Energy-Charts gives no nuclear figure in most hours of May, June, August and September 2026, so a span to October
    # would read blanks as zero.
    be = collections.Counter(); bh = collections.Counter(); bz = collections.Counter()
    for r in rows("energy_charts_belgium_hourly"):
        if r["entity"] not in ("energy_charts:be:nuclear", "energy_charts:be:load"):
            continue
        y = r["ts_utc"][:4]; m = int(r["ts_utc"][5:7]); k = "n" if r["entity"].endswith("nuclear") else "l"
        be[(k, y, "year")] += float(r["value"])
        if m <= 3:
            be[(k, y, "q1")] += float(r["value"]); bh[(k, y, "q1")] += 1
        if y == "2026" and k == "n":
            bh[("n", "2026", m)] += 1; bz[m] += float(r["value"]) == 0
    for y in ("2026", "2021"):
        put("q572", f"nuclear_mwh_q1_{y}", be[("n", y, "q1")]); put("q572", f"load_mwh_q1_{y}", be[("l", y, "q1")])
        put("q572", f"nuclear_share_q1_pct_{y}", 100 * be[("n", y, "q1")] / be[("l", y, "q1")])
        put("q572", f"nuclear_hours_q1_{y}", float(bh[("n", y, "q1")])); put("q572", f"load_hours_q1_{y}", float(bh[("l", y, "q1")]))
    for y in ("2025", "2021"):
        put("q572", f"nuclear_mwh_year_{y}", be[("n", y, "year")]); put("q572", f"nuclear_share_year_pct_{y}", 100 * be[("n", y, "year")] / be[("l", y, "year")])
    put("q572", "q1_change_pct", 100 * (be[("n", "2026", "q1")] / be[("n", "2021", "q1")] - 1))
    for m in range(4, 11):
        put("q572", f"nuclear_hours_2026_{m:02d}", float(bh[("n", "2026", m)])); put("q572", f"nuclear_zero_hours_2026_{m:02d}", float(bz[m]))

    # q573: Moldova's production against its gross inland consumption, MWh, 2025 and 2015 (the first year held), with imports and
    # "acquired from other sources" (the bureau's own line, kept apart from imports) beside it.
    mo = collections.Counter()
    for r in rows("statbank_moldova_electricity_monthly"):
        if r["ts_utc"][:4] in ("2025", "2015"):
            mo[(r["variable"], r["ts_utc"][:4])] += float(r["value"])
    for y in ("2025", "2015"):
        g = mo[("gross_inland_consumption", y)]
        put("q573", f"production_mwh_{y}", mo[("production", y)]); put("q573", f"gross_inland_mwh_{y}", g)
        put("q573", f"production_share_pct_{y}", 100 * mo[("production", y)] / g)
        put("q573", f"imports_share_pct_{y}", 100 * mo[("imports", y)] / g)
        put("q573", f"other_sources_share_pct_{y}", 100 * mo[("acquired_from_other_sources", y)] / g)

    # q574: Canada's installed capacity, all classes of producer (statcan_cap:ca:all), wind, solar and the total, MW, 2025 and 2015.
    cc = {}
    for r in rows("statcan_generating_capacity_annual"):
        if r["entity"] == "statcan_cap:ca:all" and r["ts_utc"][:4] in ("2025", "2015"):
            cc[(r["variable"], r["ts_utc"][:4])] = float(r["value"])
    for y in ("2025", "2015"):
        w, s_, t = cc[("capacity_wind_power_turbine", y)], cc.get(("capacity_solar_power", y), 0.0), cc[("capacity_total", y)]
        put("q574", f"wind_mw_{y}", w); put("q574", f"solar_mw_{y}", s_); put("q574", f"total_mw_{y}", t)
        put("q574", f"wind_solar_share_pct_{y}", 100 * (w + s_) / t)
    put("q574", "wind_solar_ratio", (R2["q574"]["wind_mw_2025"] + R2["q574"]["solar_mw_2025"]) / (R2["q574"]["wind_mw_2015"] + R2["q574"]["solar_mw_2015"]))

    # q575: EIA-861M, total sales of 2025 by utility number (summed over its states), every ownership but "Behind the Meter" (owners of
    # panels at customers' premises, not utilities). Refused in part: the country's total is not in the table (state and US totals
    # and EIA's estimate for utilities outside the sample are not taken), and the monthly form gives a utility's bundled sales only.
    us = collections.Counter(); nm = {}; ns = collections.defaultdict(set); mons = collections.defaultdict(set)
    for r in rows("eia861m_utility_sales_monthly"):
        if r["variable"] == "total_sales" and r["ts_utc"][:4] == "2025" and r["x_ownership"] != "Behind the Meter":
            u = r["x_utility_number"]; us[u] += float(r["value"]); nm[u] = r["node"]; ns[u].add(r["x_state"]); mons[u].add(r["ts_utc"][:7])
    rk = sorted(us, key=us.get, reverse=True)
    for i, k in ((0, "top"), (1, "second"), (2, "third")):
        put("q575", f"{k}_utility", nm[rk[i]]); put("q575", f"{k}_mwh", us[rk[i]]); put("q575", f"{k}_states", float(len(ns[rk[i]])))
    put("q575", "top_months", float(len(mons[rk[0]]))); put("q575", "utilities", float(len(us)))
    print("q575", [(nm[u], round(us[u] / 1e6, 1), sorted(ns[u])) for u in rk[:6]])

    # q576: crude oil into the EU by stream (Eurostat nrg_ti_coifpm, volume kbbl), 2025 and 2021: the named streams only; TOTAL is
    # their whole, and codes ending _MSC (a country's miscellaneous) or _OTH (a region's other) gather unnamed streams: they are not
    # ranked, and their share is given.
    cr = collections.Counter(); nmc = {}
    for r in rows("eurostat_crude_imports_by_field_monthly"):
        if r["variable"] == "volume" and r["ts_utc"][:4] in ("2025", "2021"):
            cr[(r["x_crudeoil"], r["ts_utc"][:4])] += float(r["value"]); nmc[r["x_crudeoil"]] = r["node"]
    for y in ("2025", "2021"):
        named = {c: v for (c, y_), v in cr.items() if y_ == y and c != "TOTAL" and not c.endswith("_MSC") and not c.endswith("_OTH")}
        rk = sorted(named, key=named.get, reverse=True); tt = cr[("TOTAL", y)]
        put("q576", f"top_stream_{y}", rk[0]); put("q576", f"top_name_{y}", nmc[rk[0]]); put("q576", f"top_kbbl_{y}", named[rk[0]])
        put("q576", f"top_share_pct_{y}", 100 * named[rk[0]] / tt); put("q576", f"second_stream_{y}", rk[1]); put("q576", f"second_kbbl_{y}", named[rk[1]])
        put("q576", f"total_kbbl_{y}", tt)
        put("q576", f"unnamed_share_pct_{y}", 100 * sum(v for (c, y_), v in cr.items() if y_ == y and (c.endswith("_MSC") or c.endswith("_OTH"))) / tt)
        print("q576", y, [(c, nmc[c], round(named[c])) for c in rk[:6]])
    put("q576", "months_2025", float(len({r["ts_utc"][:7] for r in rows("eurostat_crude_imports_by_field_monthly") if r["entity"] == "eurostat_crude_field:EU:TOTAL" and r["variable"] == "volume" and r["ts_utc"][:4] == "2025"})))
    # Corrected 16 December, 10:41 UTC (round Y29's precheck): the table holds eleven months of 2021 (October is missing), so 2021's
    # figures above are of those eleven months. Added: the months held in 2021, and 2025's top stream and TOTAL over the same eleven months.
    mo = collections.Counter(); m21 = set()
    for r in rows("eurostat_crude_imports_by_field_monthly"):
        if r["variable"] != "volume":
            continue
        if r["ts_utc"][:4] == "2021" and r["entity"] == "eurostat_crude_field:EU:TOTAL":
            m21.add(r["ts_utc"][5:7])
        if r["ts_utc"][:4] == "2025" and r["x_crudeoil"] in ("TOTAL", R2["q576"]["top_stream_2025"]):
            mo[(r["x_crudeoil"], r["ts_utc"][5:7])] += float(r["value"])
    put("q576", "months_2021", float(len(m21)))
    put("q576", "top_kbbl_2025_months_of_2021", sum(v for (c, m), v in mo.items() if c != "TOTAL" and m in m21))
    put("q576", "total_kbbl_2025_months_of_2021", sum(v for (c, m), v in mo.items() if c == "TOTAL" and m in m21))
    put("q576", "top_share_pct_2025_months_of_2021", 100 * R2["q576"]["top_kbbl_2025_months_of_2021"] / R2["q576"]["total_kbbl_2025_months_of_2021"])
    print("q576 months of 2021 held", sorted(m21))

    # q577: ERCOT's reserve prices (day-ahead clearing price for capacity, the day's mean, mcpc_dam_mean, USD a MW-hour), the mean of
    # the days, each service, 1 January to the newest day held in 2026 against the same days of 2023. ECRS began in June 2023: its
    # 2023 figure covers its own days only and is not set against 2026.
    asv = collections.defaultdict(list); newest = ""
    for r in rows("ercot_as_prices_daily"):
        if r["variable"] == "mcpc_dam_mean":
            asv[(r["entity"].split(":")[1], r["ts_utc"][:10])].append(float(r["value"]))
            newest = max(newest, r["ts_utc"][:10])
    md = newest[5:]
    for sv in ("RRS", "REGUP", "REGDN", "NSPIN", "ECRS"):
        for y in ("2026", "2023"):
            v = [x for (s_, d), l in asv.items() if s_ == sv and d[:4] == y and d[5:] <= md for x in l]
            put("q577", f"{sv.lower()}_mean_{y}", sum(v) / len(v)); put("q577", f"{sv.lower()}_days_{y}", float(len(v)))
        if sv != "ECRS":
            put("q577", f"{sv.lower()}_change_pct", 100 * (R2["q577"][f"{sv.lower()}_mean_2026"] / R2["q577"][f"{sv.lower()}_mean_2023"] - 1))
    put("q577", "newest_day", float(newest.replace("-", "")))

    # Added 16 December, 10:52 UTC, for the posts of round Y29's three kept findings (each figure a post draws must be an answer's):
    # q577: the responsive reserve and regulation up, the mean of 1 January to 30 October, each year 2018 to 2025 (2021 holds February's
    # storm); q561: 1 January to 3 December of each year 2019 to 2025; q571: each state's active MW by kind (the state the ISO gives;
    # four positions, 160 MW together, name none and are counted as "none").
    for sv in ("RRS", "REGUP"):
        for y in range(2018, 2026):
            if y == 2023:
                continue
            v = [x for (s_, d), l in asv.items() if s_ == sv and d[:4] == str(y) and d[5:] <= md for x in l]
            put("q577", f"{sv.lower()}_mean_{y}", sum(v) / len(v)); put("q577", f"{sv.lower()}_days_{y}", float(len(v)))
    md61 = "{:.0f}".format(R2["q561"]["newest_day"])[4:6] + "-" + "{:.0f}".format(R2["q561"]["newest_day"])[6:8]
    for y in range(2019, 2026):
        if y == 2021:
            continue
        put("q561", f"total_mwh_span_{y}", sum(v for (f_, d), v in day.items() if d[:4] == str(y) and d[5:] <= md61))
    st = collections.Counter()
    for r in rows("spp_interconnection_queue"):
        if r["status"] != "active":
            continue
        l_ = r["fuel_technology"].lower()
        k = "battery" if l_.startswith("battery") else "hybrid" if l_.startswith("hybrid") else "solar" if l_.startswith("solar") else "wind" if l_.startswith("wind") else "thermal" if l_.startswith("thermal") else "other"
        sx = r["state"] or "none"
        st[(sx, k)] += float(r["capacity_mw"] or 0); st[(sx, "all")] += float(r["capacity_mw"] or 0)
    for (sx, k), v in st.items():
        put("q571", f"state_{k}_mw_{sx}", v)

    # q578: Canada's primary energy (StatCan 25-10-0029-01, the fuel "Primary energy", Canada): exports against production, 2024 (the
    # newest year) and 2014. Secondary energy (refined products, electricity) is another line and not added.
    eb = {}
    for r in rows("statcan_energy_balance_annual"):
        if r["geo"] == "CA" and r["x_fuel"] == "Primary energy" and r["variable"] in ("production", "exports", "imports") and r["ts_utc"][:4] in ("2024", "2014"):
            eb[(r["variable"], r["ts_utc"][:4])] = float(r["value"])
    for y in ("2024", "2014"):
        put("q578", f"production_mwh_{y}", eb[("production", y)]); put("q578", f"exports_mwh_{y}", eb[("exports", y)])
        put("q578", f"export_share_pct_{y}", 100 * eb[("exports", y)] / eb[("production", y)]); put("q578", f"imports_mwh_{y}", eb[("imports", y)])

    # q579: Eurostat's import origin concentration index (0 spread over many origins, 1 one origin), the code TOTAL (all fuels), each of
    # the 27 members, 2024 (the newest year) and 2021; the most and least concentrated.
    io = {}
    for r in rows("eurostat_import_concentration_annual"):
        if r["x_siec"] == "TOTAL" and r["ts_utc"][:4] in ("2024", "2021"):
            io[(r["x_geo_code"], r["ts_utc"][:4])] = float(r["value"])
    for y in ("2024", "2021"):
        d = {g: v for (g, y_), v in io.items() if y_ == y}
        hi = max(d, key=d.get); lo = min(d, key=d.get)
        put("q579", f"top_geo_{y}", hi); put("q579", f"top_index_{y}", d[hi]); put("q579", f"low_geo_{y}", lo); put("q579", f"low_index_{y}", d[lo])
        put("q579", f"members_{y}", float(len(d)))
        print("q579", y, sorted(((g, round(v, 3)) for g, v in d.items()), key=lambda x: -x[1])[:6])

    # q580: refused as asked (the table says DO NOT SUM: its statements count different things, and no measure of what was asked is
    # stated at two dates a year apart). Held: ERCOT's own statements in it, counted, not summed; the newest at the request stage.
    ll = [r for r in rows("large_load_public") if r["parties"] == "ERCOT"]
    put("q580", "ercot_statements", float(len(ll))); put("q580", "ercot_mw_statements", float(sum(1 for r in ll if r["row_kind"] == "mw")))
    rq = sorted((r["event_date"], float(r["mw"])) for r in ll if r["row_kind"] == "mw" and r["status"] == "1 request or inquiry")
    put("q580", "request_stage_statements", float(len(rq))); put("q580", "newest_request_date", rq[-1][0]); put("q580", "newest_request_mw", rq[-1][1])
    print("q580", rq)

    p = os.path.join(HERE, "answersAE.json")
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
    open(os.path.join(HERE, "count_check_ae.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
