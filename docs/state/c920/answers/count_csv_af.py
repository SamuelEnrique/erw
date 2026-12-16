"""Chain 920, Part AF, route 2: the headline figures of q581 to q600 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAF.json).

Written from questions_af.md and the tables' shapes and parts (runs/c920/shapes_af1.txt to shapes_af4.txt, parts_af.out and the
parts of the large tables, read after the questions were committed) before route 1's code (runs/c920/body_af.py) was written, as
rounds Y19 to Y29 asked: each figure is defined on its own; every series is matched to the header's own name for it; no total row is
summed with its parts; a superlative is taken over the whole table; part of a year is set only against the same part of other years;
the first year held is named as such; a stock is not set beside a flow. Every part column of a table was listed whole before a
figure was defined, and the parts each figure leaves out are named beside it. Since round Y29: the months each year holds were
listed before a span of years was compared.
Usage: python count_csv_af.py   Writes count_check_af.txt beside it; exit 1 if any figure differs or is missing from route 1.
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
    # q581: Britain's gas, DESNZ's own line total_demand (never a sum of its parts), the winter quarter (January to March) against the
    # summer quarter (July to September) before it: 2026's first quarter against 2025's third, and each such pair from 2016. Homes
    # (the line domestic) the same way. Only 2026's second quarter is marked provisional; it is not used.
    g = {}
    for r in rows("desnz_uk_gas_quarterly"):
        if r["variable"] in ("total_demand", "domestic"):
            g[(r["variable"], r["ts_utc"][:7])] = float(r["value"])
    for y in range(2016, 2026):
        put("q581", f"ratio_q1_{y + 1}_q3_{y}", g[("total_demand", f"{y + 1}-01")] / g[("total_demand", f"{y}-07")])
    put("q581", "demand_mwh_2026q1", g[("total_demand", "2026-01")]); put("q581", "demand_mwh_2025q3", g[("total_demand", "2025-07")])
    put("q581", "domestic_mwh_2026q1", g[("domestic", "2026-01")]); put("q581", "domestic_mwh_2025q3", g[("domestic", "2025-07")])
    put("q581", "domestic_ratio_2026q1_2025q3", g[("domestic", "2026-01")] / g[("domestic", "2025-07")])

    # q582: the EU27's gas (G3000; its part G3200, LNG, is not added again) from countries outside the EU: the partners that are not
    # members, not TOTAL (which counts gas passing from one member to another) and not NSP (not specified, named beside). The table has
    # no temperatures: the largest month of December 2025 to February 2026 is taken, against the mean of June to August 2025.
    ex = collections.Counter(); nsp = collections.Counter(); tot = collections.Counter()
    for r in rows("eurostat_gas_imports_monthly"):
        if r["x_geo_code"] != "EU27_2020" or r["x_siec"] != "G3000":
            continue
        m = r["ts_utc"][:7]; p_ = r["x_partner"]
        if p_ == "TOTAL":
            tot[m] += float(r["value"])
        elif p_ == "NSP":
            nsp[m] += float(r["value"])
        elif p_ not in EU27:
            ex[m] += float(r["value"])
    win = ["2025-12", "2026-01", "2026-02"]; summ = ["2025-06", "2025-07", "2025-08"]
    top = max(win, key=lambda m: ex[m])
    put("q582", "top_winter_month", top); put("q582", "top_winter_mwh", ex[top])
    put("q582", "summer_mean_mwh", sum(ex[m] for m in summ) / 3); put("q582", "ratio_top_winter_summer_mean", ex[top] / (sum(ex[m] for m in summ) / 3))
    put("q582", "winter_mean_mwh", sum(ex[m] for m in win) / 3)
    put("q582", "nsp_mwh_top_month", nsp[top]); put("q582", "total_mwh_top_month", tot[top])
    for m in win + summ:
        put("q582", f"extra_eu_mwh_{m}", ex[m])

    # q583: the EU27's hard coal (C0100), gross inland deliveries calculated (GID_CAL), tonnes: last winter (December 2025 to February
    # 2026) against the first winter held whole (December 2016 to February 2017; the table starts in January 2016, so the winter ten
    # years earlier is not held whole). Every winter between.
    hc = {}
    for r in rows("eurostat_solid_fuels_monthly"):
        if r["x_geo_code"] == "EU27_2020" and r["x_siec"] == "C0100" and r["x_nrg_bal"] == "GID_CAL":
            hc[r["ts_utc"][:7]] = float(r["value"])
    for y in range(2016, 2026):
        ms = [f"{y}-12", f"{y + 1}-01", f"{y + 1}-02"]
        put("q583", f"winter_t_{y}_{y + 1}", sum(hc[m] for m in ms))
    put("q583", "change_pct_2025_26_vs_2016_17", 100 * (R2["q583"]["winter_t_2025_2026"] / R2["q583"]["winter_t_2016_2017"] - 1))

    # q584: the EU27's oil products (O4600), gross inland deliveries observed (GID_OBS), tonnes: the months 2026 holds (January to June)
    # against the same months of 2021 and of 2019. (Crude oil's GID_OBS is zero in every month: crude goes to the refineries, not to
    # users; the first dry run, 11:04 UTC, read it as 0 and it was dropped before route 1 was written.)
    oil = collections.defaultdict(dict)
    for r in rows("eurostat_oil_monthly"):
        if r["x_geo_code"] == "EU27_2020" and r["x_nrg_bal"] == "GID_OBS" and r["x_siec"] == "O4600":
            oil[r["x_siec"]][r["ts_utc"][:7]] = float(r["value"])
    mo26 = sorted(m[5:] for m in oil["O4600"] if m[:4] == "2026")
    put("q584", "months_2026", float(len(mo26))); put("q584", "last_month_2026", float(mo26[-1]))
    for y in ("2026", "2021", "2019"):
        put("q584", f"products_t_{y}", sum(oil["O4600"][f"{y}-{m}"] for m in mo26))
    for b in ("2021", "2019"):
        put("q584", f"products_change_pct_vs_{b}", 100 * (R2["q584"]["products_t_2026"] / R2["q584"][f"products_t_{b}"] - 1))

    # q585: refused as asked (the summary gives each application's status on 30 September 2026, not the day it was approved, so
    # approvals by year are not held). Held: the lower 48's applications by the status of their non-FTA part, counted, and their non-FTA
    # quantity (Bcf/d) summed.
    ln = [r for r in rows("doe_lng_export_applications") if r["x_section"] == "lower48"]
    ap = [r for r in ln if r["x_non_fta_status"] in ("Approved", "Approved (F)")]
    rv = [r for r in ln if r["x_non_fta_status"] == "Under DOE Review"]
    put("q585", "lower48_applications", float(len(ln)))
    put("q585", "non_fta_approved", float(len(ap))); put("q585", "non_fta_approved_bcfd", sum(float(r["x_non_fta_bcfd"] or 0) for r in ap))
    put("q585", "non_fta_under_review", float(len(rv))); put("q585", "non_fta_under_review_bcfd", sum(float(r["x_non_fta_bcfd"] or 0) for r in rv))
    put("q585", "as_of", ln[0]["x_as_of"])

    # q586: refused as asked (the table holds Ireland's electricity output, not what Ireland used; trade over the cables is not in it).
    # Held: net output, November 2025 (the newest November; 2026 holds January to August) against November 2020, and the whole years.
    ie = {r["ts_utc"][:7]: float(r["value"]) for r in rows("cso_ireland_electricity_monthly") if r["variable"] == "net_electricity_output"}
    put("q586", "nov_mwh_2025", ie["2025-11"]); put("q586", "nov_mwh_2020", ie["2020-11"])
    put("q586", "nov_change_pct", 100 * (ie["2025-11"] / ie["2020-11"] - 1))
    for y in ("2025", "2020"):
        put("q586", f"year_mwh_{y}", sum(v for m, v in ie.items() if m[:4] == y))

    # q587: Hong Kong's electricity used, C&SD's consumption_total a month (never its parts summed), 2025 (the newest whole year):
    # the mean of June to August against the mean of January, February and December; the largest and smallest month. Homes
    # (consumption_domestic) the same way.
    hk = collections.defaultdict(dict)
    for r in rows("censtatd_hk_electricity"):
        if r["variable"] in ("consumption_total", "consumption_domestic") and r["ts_utc"][:4] == "2025":
            hk[r["variable"]][r["ts_utc"][5:7]] = float(r["value"])
    for v_, k in (("consumption_total", "total"), ("consumption_domestic", "domestic")):
        d = hk[v_]
        s_ = sum(d[m] for m in ("06", "07", "08")) / 3; w_ = sum(d[m] for m in ("01", "02", "12")) / 3
        put("q587", f"{k}_summer_mean_mwh", s_); put("q587", f"{k}_winter_mean_mwh", w_); put("q587", f"{k}_ratio_summer_winter", s_ / w_)
    t_ = hk["consumption_total"]
    put("q587", "months_2025", float(len(t_)))
    put("q587", "top_month", max(t_, key=t_.get)); put("q587", "low_month", min(t_, key=t_.get))

    # q588: the Faroe Islands, SEV's generation: wind and hydro against the line Total (never the sources summed for it), 2025 (the
    # newest year) and 2015.
    fo = {(r["entity"].split(":")[2], r["ts_utc"][:4]): float(r["value"]) for r in rows("hagstova_faroe_electricity_annual") if r["variable"] == "generation"}
    for y in ("2025", "2015"):
        put("q588", f"total_mwh_{y}", fo[("total", y)])
        for s_ in ("wind", "hydro", "thermal"):
            put("q588", f"{s_}_share_pct_{y}", 100 * fo.get((s_, y), 0.0) / fo[("total", y)])
        put("q588", f"wind_hydro_share_pct_{y}", R2["q588"][f"wind_share_pct_{y}"] + R2["q588"][f"hydro_share_pct_{y}"])

    # q589: Luxembourg, 2024 (the newest year) and 2014: imports (L01) and exports (L02) from the trade table; net generation (L02 of
    # the generation table, STATEC DF_A4203, public in docs/licenses.md) from the second. Electricity put to use in Luxembourg =
    # net generation + imports - exports; the share brought in net = (imports - exports) / that.
    tr = {(r["entity"].split(":")[2], r["ts_utc"][:4]): float(r["value"]) for r in rows("statec_lu_electricity_trade_annual")}
    gn = {(r["entity"].split(":")[2], r["ts_utc"][:4]): float(r["value"]) for r in rows("statec_lu_electricity_generation_annual")}
    for y in ("2024", "2014"):
        im, ex_, ng = tr[("l01", y)], tr[("l02", y)], gn[("l02", y)]
        put("q589", f"imports_mwh_{y}", im); put("q589", f"exports_mwh_{y}", ex_); put("q589", f"net_generation_mwh_{y}", ng)
        put("q589", f"use_mwh_{y}", ng + im - ex_); put("q589", f"net_import_share_pct_{y}", 100 * (im - ex_) / (ng + im - ex_))

    # q590: Hungary, Romania, Greece and Bulgaria: the day rows of Solar and of Load (Energy-Charts' types), the days of December 2025
    # (the newest December) and of June 2025 on which a country holds both; solar's share of load, each country and the four together.
    se = collections.defaultdict(dict)
    for r in rows("energy_charts_southeast_europe_daily"):
        if r["x_type"] in ("Solar", "Load") and r["ts_utc"][:7] in ("2025-12", "2025-06"):
            se[(r["geo"], r["x_type"])][r["ts_utc"][:10]] = float(r["value"])
    for mo in ("2025-12", "2025-06"):
        S4 = L4 = 0.0
        for c in ("HU", "RO", "GR", "BG"):
            days = [d for d in se[(c, "Solar")] if d[:7] == mo and d in se[(c, "Load")]]
            s_ = sum(se[(c, "Solar")][d] for d in days); l_ = sum(se[(c, "Load")][d] for d in days)
            put("q590", f"{c.lower()}_share_pct_{mo[:4]}_{mo[5:]}", 100 * s_ / l_); put("q590", f"{c.lower()}_days_{mo[:4]}_{mo[5:]}", float(len(days)))
            S4 += s_; L4 += l_
        put("q590", f"four_share_pct_{mo[:4]}_{mo[5:]}", 100 * S4 / L4)

    # q591: Brazil, EPE's consumption (MWh), the 27 states, captive and free markets together, the sectors residencial and industrial
    # (the other six, commerce, rural, public lighting, public power, public service and own use, are named and not added): 2025 (the
    # newest year) against 2015 and against 2011 (the first year held).
    br = collections.Counter()
    for r in rows("epe_brazil_consumption_monthly"):
        if r["variable"] == "consumption":
            sec = r["entity"].split(":")[4]
            if sec in ("residencial", "industrial") and r["ts_utc"][:4] in ("2025", "2015", "2011"):
                br[(sec, r["ts_utc"][:4])] += float(r["value"])
    for sec in ("residencial", "industrial"):
        for y in ("2025", "2015", "2011"):
            put("q591", f"{sec}_mwh_{y}", br[(sec, y)])
        put("q591", f"{sec}_growth_pct_2015_2025", 100 * (br[(sec, "2025")] / br[(sec, "2015")] - 1))
        put("q591", f"{sec}_growth_pct_2011_2025", 100 * (br[(sec, "2025")] / br[(sec, "2011")] - 1))

    # q592: refused as asked (the table holds Panama's total gross generation a month, 1980 to 2021, with no split by source, so water's
    # share is not held). Held: the newest year's total and its months.
    pa = {r["ts_utc"][:7]: float(r["value"]) for r in rows("sne_panama_generation_monthly")}
    put("q592", "newest_month", max(pa)); put("q592", "total_mwh_2021", sum(v for m, v in pa.items() if m[:4] == "2021"))

    # q593: Botswana: generation (made in Botswana) against generation plus imports (the brief's distribution is not used: its
    # February 2026 is that month's generation printed again), 2025 (the newest whole year) and 2016 (the first year held), and the
    # months 2026 holds (January to June) against the same months of 2025.
    bw = {(r["variable"], r["ts_utc"][:7]): float(r["value"]) for r in rows("statsbots_botswana_electricity_monthly") if r["freq"] == "P1M"}
    mo26 = sorted(m[5:] for (v_, m) in bw if v_ == "generation" and m[:4] == "2026")
    put("q593", "months_2026", float(len(mo26)))
    for y, ms in (("2025", [f"{i:02d}" for i in range(1, 13)]), ("2016", [f"{i:02d}" for i in range(1, 13)]), ("2026h", mo26), ("2025h", mo26)):
        y4 = y[:4]
        gsum = sum(bw[("generation", f"{y4}-{m}")] for m in ms); isum = sum(bw[("imports", f"{y4}-{m}")] for m in ms)
        put("q593", f"generation_mwh_{y}", gsum); put("q593", f"imports_mwh_{y}", isum); put("q593", f"own_share_pct_{y}", 100 * gsum / (gsum + isum))

    # q594: Britain's grid-scale batteries (DESNZ's type battery_grid_scale; behind-the-meter batteries are not counted), power
    # capacity MW, 2020 and 2025 (the newest year); pumped storage beside it.
    us = {(r["entity"].split(":")[1], r["variable"], r["ts_utc"][:4]): float(r["value"]) for r in rows("desnz_uk_storage_annual")}
    for y in ("2025", "2020", "2024"):
        put("q594", f"battery_mw_{y}", us[("battery_grid_scale", "power_capacity", y)])
    put("q594", "pumped_mw_2025", us[("pumped_storage", "power_capacity", "2025")])
    put("q594", "battery_multiple_2020_2025", us[("battery_grid_scale", "power_capacity", "2025")] / us[("battery_grid_scale", "power_capacity", "2020")])

    # q595: solar photovoltaic (RA420; RA410 is solar thermal, not added), net capacity, all operators (TOTAL), MW: each member's 2024
    # (the newest year) less its 2023; the largest, and the EU27's own line.
    pv = {}
    for r in rows("eurostat_electricity_capacity_annual"):
        if r["x_siec"] == "RA420" and r["variable"] == "net_capacity_total" and r["ts_utc"][:4] in ("2024", "2023"):
            pv[(r["x_geo_code"], r["ts_utc"][:4])] = float(r["value"])
    ch = {g_: pv[(g_, "2024")] - pv[(g_, "2023")] for g_ in EU27 if (g_, "2024") in pv and (g_, "2023") in pv}
    od = sorted(ch, key=lambda g_: -ch[g_])
    put("q595", "members_held", float(len(ch)))
    for i in range(3):
        put("q595", f"rank{i + 1}_geo", od[i]); put("q595", f"rank{i + 1}_added_mw", ch[od[i]])
    put("q595", "eu27_added_mw", pv[("EU27_2020", "2024")] - pv[("EU27_2020", "2023")]); put("q595", "eu27_mw_2024", pv[("EU27_2020", "2024")])
    put("q595", "top_share_pct_of_eu27_added", 100 * ch[od[0]] / R2["q595"]["eu27_added_mw"])

    # q596: SPP's footprint (spp:SPP): for each hour, the forecast in the file published the day before at 09:00 central time (the
    # rows with x_horizon_hours 15 to 38, the next day's hours), against the actual load printed for that hour (the newest vintage if
    # printed more than once). Mean of the absolute error over the actual, winter (December 2025 to February 2026) against summer
    # (June to August 2025 and 2026).
    fc = {}; act = {}
    for r in rows("spp_mtlf_hourly"):
        if r["entity"] != "spp:SPP":
            continue
        t = r["ts_utc"]
        if t < "2025-06" or t >= "2026-09":
            continue
        if r["variable"] == "load_forecast_mtlf_mw":
            h = int(r["x_horizon_hours"])
            if 15 <= h <= 38:
                fc[t] = (r["vintage"], float(r["value"])) if t not in fc or r["vintage"] > fc[t][0] else fc[t]
        else:
            act[t] = (r["vintage"], float(r["value"])) if t not in act or r["vintage"] > act[t][0] else act[t]
    for k, ms in (("winter_2025_26", ("2025-12", "2026-01", "2026-02")), ("summer_2025", ("2025-06", "2025-07", "2025-08")), ("summer_2026", ("2026-06", "2026-07", "2026-08"))):
        hs = [t for t in fc if t[:7] in ms and t in act and act[t][1] > 0]
        put("q596", f"mape_pct_{k}", 100 * sum(abs(fc[t][1] - act[t][1]) / act[t][1] for t in hs) / len(hs)); put("q596", f"hours_{k}", float(len(hs)))

    # q597: CAISO's TAC areas (PGE, SCE, SDGE, MWD, VEA; caiso:system is their whole, not added): each area's largest hour, winter
    # (December 2025 to February 2026) and summer (June to September 2025).
    al = collections.defaultdict(float)
    for r in rows("caiso_area_load_hourly"):
        m = r["ts_utc"][:7]
        if m in ("2025-12", "2026-01", "2026-02"):
            k = (r["entity"].split(":")[1], "winter")
        elif m in ("2025-06", "2025-07", "2025-08", "2025-09"):
            k = (r["entity"].split(":")[1], "summer")
        else:
            continue
        al[k] = max(al[k], float(r["value"]))
    for a_ in ("PGE-TAC", "SCE-TAC", "SDGE-TAC", "MWD-TAC", "VEA-TAC", "system"):
        n = a_.split("-")[0].lower()
        put("q597", f"{n}_winter_peak_mw", al[(a_, "winter")]); put("q597", f"{n}_summer_peak_mw", al[(a_, "summer")])
        put("q597", f"{n}_winter_over_summer_pct", 100 * al[(a_, "winter")] / al[(a_, "summer")])
    ar = ("PGE-TAC", "SCE-TAC", "SDGE-TAC", "MWD-TAC", "VEA-TAC")
    put("q597", "top_winter_area", max(ar, key=lambda a_: al[(a_, "winter")])); put("q597", "top_summer_area", max(ar, key=lambda a_: al[(a_, "summer")]))

    # q598: the overall renewable share (REN), the 27 members, 2024 (the newest year every member holds; 2025 is partial and
    # provisional) and 2014; the highest, the lowest, and the largest rise. The EU27's own line beside it.
    rs = {}
    for r in rows("eurostat_renewable_shares_annual"):
        if r["x_nrg_bal"] == "REN" and r["ts_utc"][:4] in ("2024", "2014"):
            rs[(r["x_geo_code"], r["ts_utc"][:4])] = float(r["value"])
    m24 = {g_: rs[(g_, "2024")] for g_ in EU27 if (g_, "2024") in rs}
    rise = {g_: rs[(g_, "2024")] - rs[(g_, "2014")] for g_ in EU27 if (g_, "2024") in rs and (g_, "2014") in rs}
    put("q598", "members_2024", float(len(m24)))
    hi = max(m24, key=m24.get); lo = min(m24, key=m24.get); ri = max(rise, key=rise.get)
    put("q598", "top_geo", hi); put("q598", "top_pct", m24[hi]); put("q598", "low_geo", lo); put("q598", "low_pct", m24[lo])
    put("q598", "rise_geo", ri); put("q598", "rise_points", rise[ri]); put("q598", "rise_from_pct", rs[(ri, "2014")])
    put("q598", "eu27_pct_2024", rs[("EU27_2020", "2024")]); put("q598", "eu27_pct_2014", rs[("EU27_2020", "2014")])

    # q599: electricity's share of final energy consumption (FC_E), 2023 (the newest year), every country held (the aggregates, codes
    # beginning EU or EA, left out and the EU27's own line beside).
    el = {}
    for r in rows("eurostat_electrification_rate_annual"):
        if r["x_nrg_bal"] == "FC_E" and r["ts_utc"][:4] == "2023":
            el[r["x_geo_code"]] = float(r["value"])
    cn = {g_: v for g_, v in el.items() if not (g_.startswith("EU") or g_.startswith("EA"))}
    od = sorted(cn, key=lambda g_: -cn[g_])
    put("q599", "countries_2023", float(len(cn)))
    for i in range(3):
        put("q599", f"rank{i + 1}_geo", od[i]); put("q599", f"rank{i + 1}_pct", cn[od[i]])
    put("q599", "low_geo", od[-1]); put("q599", "low_pct", cn[od[-1]]); put("q599", "eu27_pct", el["EU27_2020"])

    # q600: ERCOT's hourly wind output (wind_generation_mw), each whole year held (2023 to 2025; 2026 is not held, its six rows are the
    # last hours of 2025 in central time): a lull is a run of consecutive hours below a tenth of that year's highest hour; the longest.
    wd = collections.defaultdict(dict)
    for r in rows("ercot_wind_solar_output_hourly"):
        if r["variable"] == "wind_generation_mw" and r["ts_utc"][:4] in ("2023", "2024", "2025"):
            wd[r["ts_utc"][:4]][r["ts_utc"]] = float(r["value"])
    import datetime
    for y in ("2023", "2024", "2025"):
        d = wd[y]; pk = max(d.values()); th = pk / 10
        best = (0, ""); run = 0; start = ""; prev = None
        for t in sorted(d):
            tt = datetime.datetime.strptime(t[:13], "%Y-%m-%dT%H")
            if d[t] < th:
                if run and prev is not None and tt - prev == datetime.timedelta(hours=1):
                    run += 1
                else:
                    run = 1; start = t
                if run > best[0]:
                    best = (run, start)
            else:
                run = 0
            prev = tt
        put("q600", f"peak_mw_{y}", pk); put("q600", f"lull_hours_{y}", float(best[0])); put("q600", f"lull_start_{y}", best[1][:13])
        put("q600", f"hours_below_{y}", float(sum(1 for v in d.values() if v < th)))

    p = os.path.join(HERE, "answersAF.json")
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
    open(os.path.join(HERE, "count_check_af.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
