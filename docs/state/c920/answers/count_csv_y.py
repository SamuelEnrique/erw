"""Chain 920, Part Y, route 2: the headline figures of q441 to q460 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersY.json).

Written from questions_y.md and the tables' shapes (runs/c920/peek_y*.out, read after the questions were committed) before
route 1's code (runs/c920/body_y.py) was written, as rounds Y19 to Y22 asked: each figure here is defined on its own; every unit of
a headline is counted (every series, every year, every hour); no total row of a table is summed with its parts (a sum takes one
level); a superlative is taken over the whole table; part of a year is set only against the same part of other years; the first
year held is named as such. Route 1 is built afterwards to the same figure names.
Usage: python count_csv_y.py   Writes count_check_y.txt beside it; exit 1 if any figure differs or is missing from route 1.
"""
import collections, csv, datetime, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def main():
    # q441: AVERT's marginal CO2 rate of 2023 (the only year held), December, the hour starting 17:00 local standard time against
    # the hour starting 13:00 (ts_utc is the local standard hour: UTC-6 Texas, UTC-8 California); the mean over December's 31 days;
    # and, for each region, the year's mean over every hour
    OFF = {"avert:texas": 6, "avert:california": 8}
    H = collections.defaultdict(list); Y = collections.defaultdict(list)
    for r in rows("epa_avert_marginal_co2_hourly"):
        e = r["entity"]; t = datetime.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ") - datetime.timedelta(hours=OFF[e])
        if t.year != 2023:
            continue
        x = float(r["value"]); Y[e].append(x)
        if t.month == 12:
            H[(e, t.hour)].append(x)
    for e in OFF:
        k = e.split(":")[1]
        put("q441", f"dec_17_{k}", statistics.fmean(H[(e, 17)])); put("q441", f"dec_13_{k}", statistics.fmean(H[(e, 13)]))
        put("q441", f"dec_ratio_{k}", statistics.fmean(H[(e, 17)]) / statistics.fmean(H[(e, 13)]))
        put("q441", f"days_{k}", len(H[(e, 17)])); put("q441", f"year_mean_{k}", statistics.fmean(Y[e]))

    # q442: each EIA-930 sub-region's growth of average demand, 2025 on 2024 (avg_growth_pct; 2026 holds no growth row)
    G = {}
    for r in rows("subregion_demand_growth"):
        if r["variable"] == "avg_growth_pct" and r["ts_utc"][:4] == "2025":
            G[r["entity"]] = float(r["value"])
    v = sorted(G.values())
    put("q442", "subregions_2025", len(G)); put("q442", "max_2025", v[-1]); put("q442", "second_2025", v[-2]); put("q442", "min_2025", v[0])
    put("q442", "grew_2025", sum(1 for x in v if x > 0)); put("q442", "median_2025", statistics.median(v))
    put("q442", "over_10_2025", sum(1 for x in v if x >= 10))

    # q443: the table holds the US, Canada and Mexico only: wind (37) and solar (116) generation over all generation (2), 2024 and 2014
    W = {}
    for r in rows("eia_international_electricity_annual"):
        if r["variable"] == "generation" and r["ts_utc"][:4] in ("2014", "2024"):
            c, p = r["entity"].split(":")[1:3]
            if p in ("2", "37", "116") and r["value"] != "":
                W[(c, p, r["ts_utc"][:4])] = float(r["value"])
    for c in ("USA", "CAN", "MEX"):
        for y in ("2014", "2024"):
            if all((c, p, y) in W for p in ("2", "37", "116")):
                put("q443", f"ws_share_{c}_{y}", (W[(c, "37", y)] + W[(c, "116", y)]) / W[(c, "2", y)] * 100)
                put("q443", f"wind_share_{c}_{y}", W[(c, "37", y)] / W[(c, "2", y)] * 100)

    # q444: EIA's monthly capacity factor of coal (and of gas combined cycle), the plain mean of the twelve months, 2023 to 2025;
    # and the months of 2025 in which coal ran higher than in the same month of 2024
    CF = {}
    for r in rows("eia_capacity_factors_monthly"):
        if r["variable"] == "capacity_factor" and r["entity"] in ("eia_epa_cf:coal:all", "eia_epa_cf:natural_gas:combined_cycle"):
            CF[(r["entity"].split(":")[1], r["ts_utc"][:7])] = float(r["value"])
    for f_ in ("coal", "natural_gas"):
        for y in ("2023", "2024", "2025"):
            ms = [CF[(f_, f"{y}-{m:02d}")] for m in range(1, 13) if (f_, f"{y}-{m:02d}") in CF]
            put("q444", f"cf_{f_}_{y}", statistics.fmean(ms) * 100); put("q444", f"months_{f_}_{y}", len(ms))
    put("q444", "coal_months_higher_2025", sum(1 for m in range(1, 13) if CF[("coal", f"2025-{m:02d}")] > CF[("coal", f"2024-{m:02d}")]))
    put("q444", "coal_max_month_2025", max(CF[("coal", f"2025-{m:02d}")] for m in range(1, 13)) * 100)

    # q445: Treasury yields: the newest day held, the last day held on or before the same date one and five years earlier; the
    # highest and lowest of the 10-year since 2019 (the first year held)
    Yd = collections.defaultdict(dict)
    for r in rows("frb_treasury_yields"):
        Yd[r["entity"].split(":")[1]][r["ts_utc"][:10]] = float(r["value"])
    t10 = Yd["tcm_10y"]; last = max(t10)
    def on_or_before(d, s):
        return max(k for k in s if k <= d)
    y1 = on_or_before(str(int(last[:4]) - 1) + last[4:], t10); y5 = on_or_before(str(int(last[:4]) - 5) + last[4:], t10)
    for m in ("tcm_2y", "tcm_10y", "tcm_30y"):
        put("q445", f"{m}_now", Yd[m][last]); put("q445", f"{m}_1y", Yd[m][y1]); put("q445", f"{m}_5y", Yd[m][y5])
    put("q445", "tcm_10y_max", max(t10.values())); put("q445", "tcm_10y_min", min(t10.values()))
    put("q445", "tcm_10y_days_above_now", sum(1 for x in t10.values() if x > t10[last]))

    # q446: ERCOT's day-ahead price for each reserve service, January to October of each year: the mean of the monthly means
    # weighted by each month's hours with a price (mcpc_dam_hours)
    M = collections.defaultdict(dict)
    for r in rows("ercot_as_prices_monthly"):
        if r["variable"] in ("mcpc_dam_mean", "mcpc_dam_hours"):
            M[(r["entity"].split(":")[1], r["ts_utc"][:7])][r["variable"]] = float(r["value"])
    for s in ("REGUP", "REGDN", "RRS", "NSPIN", "ECRS"):
        for y in range(2018, 2027):
            ks = [(s, f"{y}-{m:02d}") for m in range(1, 11) if (s, f"{y}-{m:02d}") in M and "mcpc_dam_hours" in M[(s, f"{y}-{m:02d}")]]
            if len(ks) == 10:
                h = sum(M[k]["mcpc_dam_hours"] for k in ks)
                put("q446", f"{s}_{y}", sum(M[k]["mcpc_dam_mean"] * M[k]["mcpc_dam_hours"] for k in ks) / h)

    # q447: ERCOT's batteries (the fleet row, not the duration classes), day-ahead awards, January to September 2026; the table
    # begins in December 2025, so no earlier year is held
    B = collections.defaultdict(float)
    for r in rows("ercot_storage_dam_awards_monthly"):
        if r["entity"] == "ercot:esr_fleet" and "2026-01" <= r["ts_utc"][:7] <= "2026-09":
            B[r["variable"]] += float(r["value"]) if r["variable"] != "mw" else 0.0
            if r["variable"] == "mw" and r["ts_utc"][:7] == "2026-09":
                B["mw_sep"] = float(r["value"])
    for k in ("energy_sold_mwh", "energy_bought_mwh", "revenue_total_usd", "revenue_energy_usd", "revenue_ancillary_usd", "mw_sep"):
        put("q447", k, B[k])
    put("q447", "ancillary_share", B["revenue_ancillary_usd"] / B["revenue_total_usd"] * 100)

    # q448: ERCOT's CDR of December 2025 (the only report held): the planning reserve margin of each summer and winter, 2026 to 2030,
    # at the peak load hour and at the peak net load hour
    for r in rows("ercot_cdr_reserve_margins"):
        if r["variable"] == "reserve_margin":
            s, k = r["entity"].split(":")[1:3]
            put("q448", f"rm_{s}_{r['ts_utc'][:4]}_{k}", float(r["value"]))
        if r["variable"] in ("operational_storage", "planned_storage", "firm_peak_load") and r["entity"] == "ercot_cdr:summer:peak_load":
            put("q448", f"{r['variable']}_summer_{r['ts_utc'][:4]}", float(r["value"]))

    # q449: ERCOT's next-day forecast of system wind and solar, the hours that hold both forecast and actual: the sum of the
    # absolute misses over the sum of the actual output
    FC = collections.defaultdict(dict)
    for r in rows("ercot_wind_solar_forecast"):
        FC[r["ts_utc"]][r["variable"]] = float(r["value"])
    for s in ("solar", "wind"):
        hs = [t for t in FC if f"{s}_forecast_24h_mw" in FC[t] and f"{s}_actual_mw" in FC[t]]
        put("q449", f"{s}_hours", len(hs))
        put("q449", f"{s}_miss_pct", sum(abs(FC[t][f"{s}_forecast_24h_mw"] - FC[t][f"{s}_actual_mw"]) for t in hs) / sum(FC[t][f"{s}_actual_mw"] for t in hs) * 100)
        put("q449", f"{s}_bias_pct", sum(FC[t][f"{s}_forecast_24h_mw"] - FC[t][f"{s}_actual_mw"] for t in hs) / sum(FC[t][f"{s}_actual_mw"] for t in hs) * 100)

    # q450: ERCOT's real-time on-line reserve price adder (RTORPA): the hours whose mean was above zero, each year, counted over the
    # same span of every year as 2025 holds (1 January to the last hour held in 2025, the adder's last); and the reliability
    # deployment adder (RTRDPA), the hours above zero each year
    A = {}; RD = collections.Counter(); RDh = collections.Counter()
    for r in rows("ercot_rtm_price_adders"):
        if r["variable"] == "rtorpa_mean":
            A[r["ts_utc"]] = float(r["value"])
        elif r["variable"] == "rtrdpa_mean":
            RDh[r["ts_utc"][:4]] += 1
            if float(r["value"]) > 0:
                RD[r["ts_utc"][:4]] += 1
    end = max(t for t in A if t.startswith("2025"))[4:]
    put("q450", "last_rtorpa_hour_month", int(end[1:3])); put("q450", "last_rtorpa_hour_day", int(end[4:6]))
    for y in range(2015, 2026):
        hs = [t for t in A if t[:4] == str(y) and t[4:] <= end]
        put("q450", f"rtorpa_hours_{y}", sum(1 for t in hs if A[t] > 0)); put("q450", f"held_{y}", len(hs))
    for y in sorted(RDh):
        put("q450", f"rtrdpa_hours_{y}", RD[y]); put("q450", f"rtrdpa_held_{y}", RDh[y])

    # q451: SPP's wind curtailment (the spp:SPP area; SWPW counted apart), 1 January to the last day held of 2026, against the
    # same days of every year from 2015; full years 2015 to 2025; 2026's parts (economic, manual, redispatch), a lower level never
    # added to the total
    last = max(r["ts_utc"][:10] for r in rows("spp_curtailment_daily") if r["entity"] == "spp:SPP")
    put("q451", "last_day_month", int(last[5:7])); put("q451", "last_day_day", int(last[8:10]))
    Wy = collections.Counter(); Wf = collections.Counter(); P26 = collections.Counter(); Sy = collections.Counter(); SW = collections.Counter()
    for r in rows("spp_curtailment_daily"):
        d = r["ts_utc"][:10]; v_ = r["variable"]; x = float(r["value"])
        if r["entity"] == "spp:SWPW":
            if v_ in ("curtailed_wind_mwh", "curtailed_solar_mwh") and d[:4] == "2026":
                SW[v_] += x
            continue
        if v_ == "curtailed_wind_mwh":
            Wf[d[:4]] += x
            if d[5:] <= last[5:]:
                Wy[d[:4]] += x
        elif v_ == "curtailed_solar_mwh" and d[5:] <= last[5:]:
            Sy[d[:4]] += x
        elif v_.startswith("curtailed_wind_") and d[:4] == "2026":
            P26[v_] += x
    for y in range(2015, 2027):
        put("q451", f"wind_ytd_{y}", Wy[str(y)]); put("q451", f"solar_ytd_{y}", Sy[str(y)])
        if y < 2026:
            put("q451", f"wind_full_{y}", Wf[str(y)])
    for k in ("curtailed_wind_economic_mwh", "curtailed_wind_manual_mwh", "curtailed_wind_redispatch_mwh"):
        put("q451", f"{k}_2026", P26[k])
    put("q451", "swpw_wind_2026", SW["curtailed_wind_mwh"]); put("q451", "swpw_solar_2026", SW["curtailed_solar_mwh"])

    # q452: Berkeley Lab's PV+battery PPAs (2024 dollars): the median combined price, all and greenfield; where LBNL splits the
    # price, the median of the PV part and of the battery adder (per MWh of PV); and the median combined price by execution year
    PP = list(rows("lbnl_hybrid_ppa_prices"))
    put("q452", "ppas", len(PP)); put("q452", "median_all", statistics.median(float(r["price"]) for r in PP))
    g_ = [r for r in PP if r["x_kind"] == "greenfield"]
    put("q452", "greenfield", len(g_)); put("q452", "median_greenfield", statistics.median(float(r["price"]) for r in g_))
    sp = [r for r in PP if r["x_pv_usd_mwh"] != "" and r["x_bess_adder_usd_mwh_pv"] != ""]
    put("q452", "split", len(sp))
    put("q452", "median_pv_part", statistics.median(float(r["x_pv_usd_mwh"]) for r in sp))
    put("q452", "median_adder", statistics.median(float(r["x_bess_adder_usd_mwh_pv"]) for r in sp))
    put("q452", "median_price_split", statistics.median(float(r["price"]) for r in sp))
    BY = collections.defaultdict(list)
    for r in PP:
        BY[r["event_date"][:4]].append(float(r["price"]))
    for y, xs in BY.items():
        put("q452", f"n_{y}", len(xs)); put("q452", f"median_{y}", statistics.median(xs))

    # q453: Berkeley Lab's reported turbine orders end in July 2016: the orders held, and by year
    TO = list(rows("lbnl_wind_turbine_orders"))
    put("q453", "orders", len(TO)); put("q453", "median_price", statistics.median(float(r["price"]) for r in TO))
    BYo = collections.Counter(r["event_date"][:4] for r in TO)
    for y, n in BYo.items():
        put("q453", f"orders_{y}", n)

    # q454: EIA-860M inventory of 2026-10: the US owners of operating batteries, by MW; the top five's and top ten's share; the
    # number of owners
    OW = []
    for r in rows("storage_owners_monthly"):
        if r["ts_utc"][:7] != "2026-10":
            continue
        if r["variable"] == "us_operating_mw" and r["entity"].startswith("eia860:utility:"):
            OW.append(float(r["value"]))
        if r["variable"] in ("us_top5_share_pct", "us_top10_share_pct", "us_owners_operating", "us_owners_planned"):
            put("q454", r["variable"], float(r["value"]))
    OW.sort(reverse=True)
    put("q454", "owners_counted", len(OW)); put("q454", "mw_all", sum(OW))
    for i in range(5):
        put("q454", f"mw_rank{i + 1}", OW[i])
    put("q454", "top1_share", OW[0] / sum(OW) * 100); put("q454", "top5_share", sum(OW[:5]) / sum(OW) * 100)

    # q455: FERC-714 forecast revisions: for each filing (vintage), the planning areas' revision of the summer peak forecast of
    # the fifth year after the report year; the areas held, raised and lowered, and the median revision (percent)
    FR = collections.defaultdict(list)
    for r in rows("ferc714_forecast_growth"):
        if r["variable"] == "summer_peak_revision_1y_pct" and int(r["ts_utc"][:4]) == int(r["x_report_year"]) + 5:
            FR[r["x_report_year"]].append(float(r["value"]))
    for ry in sorted(FR):
        xs = FR[ry]
        put("q455", f"areas_{ry}", len(xs)); put("q455", f"raised_{ry}", sum(1 for x in xs if x > 0)); put("q455", f"lowered_{ry}", sum(1 for x in xs if x < 0))
        put("q455", f"median_{ry}", statistics.median(xs))

    # q456: EIA's quarterly uranium concentrate production (EIA's total row), each quarter held; facilities producing, each year
    for r in rows("eia_uranium_production_quarterly"):
        if r["entity"] == "eia_u3o8:total" and r["variable"] == "production":
            put("q456", f"lb_{r['ts_utc'][:7]}", float(r["value"]))
        if r["entity"] == "eia_uranium_facilities:total" and r["variable"] == "facilities_producing":
            put("q456", f"facilities_{r['ts_utc'][:7]}", float(r["value"]))

    # q457: the IMF's uranium price (USD a pound), the newest month, the same month a year before, the highest and lowest since
    # January 2019 (the first month held)
    UP = {r["ts_utc"][:7]: float(r["value"]) for r in rows("imf_commodity_prices") if r["entity"] == "imf:PCPS:PURAN"}
    nm = max(UP); pm = str(int(nm[:4]) - 1) + nm[4:]
    put("q457", "price_now", UP[nm]); put("q457", "price_1y", UP[pm]); put("q457", "price_max", max(UP.values())); put("q457", "price_min", min(UP.values()))
    put("q457", "price_2019_01", UP["2019-01"]); put("q457", "months_above_now", sum(1 for x in UP.values() if x > UP[nm]))

    # q458: EIA's International Energy Outlook 2023, reference case: net generation of the world and of the US, 2022 and 2050
    IG = {}
    for r in rows("eia_ieo_projections"):
        if r["variable"] == "generation" and r["node"] in ("Net generation : Total : Total World", "Net generation : Total : United States"):
            IG[(r["node"].rsplit(" : ", 1)[1], r["ts_utc"][:4])] = float(r["value"])
    for k in ("Total World", "United States"):
        kk = "world" if k == "Total World" else "us"
        put("q458", f"{kk}_2022", IG[(k, "2022")]); put("q458", f"{kk}_2050", IG[(k, "2050")])
        put("q458", f"{kk}_change", (IG[(k, "2050")] / IG[(k, "2022")] - 1) * 100)
    put("q458", "us_share_2022", IG[("United States", "2022")] / IG[("Total World", "2022")] * 100)
    put("q458", "us_share_2050", IG[("United States", "2050")] / IG[("Total World", "2050")] * 100)

    # q459: each grid's weighted daily mean temperature on Christmas Day, 2019 to 2025 (the first Christmas held is 2019); 2025's
    # rank among the seven, warmest first
    CT = collections.defaultdict(dict)
    for r in rows("noaa_grid_weather_daily"):
        if r["variable"] == "temperature_f" and r["ts_utc"][5:10] == "12-25":
            CT[r["entity"].split(":")[1]][int(r["ts_utc"][:4])] = float(r["value"])
    warmest = 0
    for g, d in CT.items():
        put("q459", f"{g}_2025", d[2025]); put("q459", f"{g}_mean_2019_2024", statistics.fmean(d[y] for y in range(2019, 2025)))
        rk = 1 + sum(1 for y in range(2019, 2025) if d[y] > d[2025]); put("q459", f"{g}_rank_2025", rk)
        warmest += rk == 1
    put("q459", "grids", len(CT)); put("q459", "grids_warmest_2025", warmest)

    # q460: Alberta's internal load, the highest hour of each season held: January and February 2025 (the table begins 1 January
    # 2025), summer 2025 (June to August), winter 2025-26 (December 2025 to February 2026), summer 2026
    AL = {r["ts_utc"]: float(r["value"]) for r in rows("aeso_alberta_load_hourly")}
    def pk(a, b):
        return max(v for t, v in AL.items() if a <= t[:7] <= b)
    put("q460", "peak_janfeb_2025", pk("2025-01", "2025-02")); put("q460", "peak_summer_2025", pk("2025-06", "2025-08"))
    put("q460", "peak_winter_2025_26", pk("2025-12", "2026-02")); put("q460", "peak_summer_2026", pk("2026-06", "2026-08"))
    put("q460", "peak_all", max(AL.values())); put("q460", "hours", len(AL))

    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersY.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            ok_ = e_ is not None and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_y.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
