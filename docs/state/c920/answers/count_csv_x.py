"""Chain 920, Part X, route 2: the headline figures of q421 to q440 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersX.json).

Written from questions_x.md and the tables' shapes (runs/c920/peek_x*.out, read after the questions were committed) before
route 1's code (runs/c920/body_x.py) was written, as rounds Y19 to Y21 asked: each figure here is defined on its own; every unit of
a headline is counted (every series, every year, every hour); no total row of a table is summed with its parts (a sum takes one
level); a superlative is taken over the whole table; part of a year is set only against the same part of other years. Route 1 is
built afterwards to the same figure names.
Usage: python count_csv_x.py   Writes count_check_x.txt beside it; exit 1 if any figure differs or is missing from route 1.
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


def thanksgiving(y):
    d = datetime.date(y, 11, 1)
    first_thu = d + datetime.timedelta(days=(3 - d.weekday()) % 7)
    return first_thu + datetime.timedelta(days=21)


def main():
    # q421: France's consumption, the mean over the evening half hours 18:00 to 19:30 local (four half hours) of every day of
    # December and of July, each year; and each month's highest half hour
    EV = collections.defaultdict(list); MX = collections.defaultdict(float); DAY = collections.defaultdict(list)
    for r in rows("rte_eco2mix_france_halfhourly"):
        if r["variable"] != "consumption":
            continue
        d = r["x_local_date"]; m = d[5:7]
        if m not in ("07", "12"):
            continue
        v = float(r["value"]); k = (d[:4], m)
        DAY[k].append(v); MX[k] = max(MX[k], v)
        if r["x_local_hour"] in ("18:00", "18:30", "19:00", "19:30"):
            EV[k].append(v)
    for (y, m), vs in EV.items():
        nm = "dec" if m == "12" else "jul"
        put("q421", f"eve_{nm}_{y}", sum(vs) / len(vs)); put("q421", f"max_{nm}_{y}", MX[(y, m)]); put("q421", f"mean_{nm}_{y}", sum(DAY[(y, m)]) / len(DAY[(y, m)]))
    put("q421", "eve_ratio_2025", (sum(EV[("2025", "12")]) / len(EV[("2025", "12")])) / (sum(EV[("2025", "07")]) / len(EV[("2025", "07")])))

    # q422: Norway's gross consumption, January against July, each year with both
    N = {r["ts_utc"][:7]: float(r["value"]) for r in rows("ssb_norway_electricity_monthly") if r["variable"] == "gross_electricity_consumption"}
    for y in sorted({k[:4] for k in N}):
        if f"{y}-01" in N and f"{y}-07" in N:
            put("q422", f"jan_{y}", N[f"{y}-01"]); put("q422", f"jul_{y}", N[f"{y}-07"]); put("q422", f"ratio_{y}", N[f"{y}-01"] / N[f"{y}-07"])
    put("q422", "max_month_mwh", max(N.values()))

    # q423: Ontario's own demand, the highest hour of each season: winter 2025 (Jan, Feb 2025), summer 2025 (Jun to Aug),
    # winter 2025-26 (Dec 2025 to Feb 2026), summer 2026 (Jun to Aug); the hour in Eastern Standard Time (UTC-5)
    O = {}
    for r in rows("ieso_ontario_demand_hourly"):
        if r["variable"] == "ontario_demand":
            t = datetime.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ") - datetime.timedelta(hours=5)
            O[t] = float(r["value"])
    seasons = {"winter_2025": lambda t: t.year == 2025 and t.month in (1, 2), "summer_2025": lambda t: t.year == 2025 and t.month in (6, 7, 8),
               "winter_2526": lambda t: (t.year == 2025 and t.month == 12) or (t.year == 2026 and t.month in (1, 2)),
               "summer_2026": lambda t: t.year == 2026 and t.month in (6, 7, 8)}
    for s, f in seasons.items():
        ts_ = [t for t in O if f(t)]; tm = max(ts_, key=lambda t: O[t])
        put("q423", f"peak_{s}", O[tm]); put("q423", f"peak_hour_est_{s}", tm.hour); put("q423", f"hours_{s}", len(ts_))

    # q424: New Zealand's demand, December against June, and per day
    Z = {r["ts_utc"][:7]: float(r["value"]) for r in rows("emi_nz_generation_demand_monthly") if r["entity"] == "emi:nz" and r["variable"] == "demand"}
    for y in range(2015, 2026):
        put("q424", f"dec_{y}", Z[f"{y}-12"]); put("q424", f"jun_{y}", Z[f"{y}-06"])
        put("q424", f"dec_day_{y}", Z[f"{y}-12"] / 31); put("q424", f"jun_day_{y}", Z[f"{y}-06"] / 30)
    put("q424", "jun_2026", Z["2026-06"])
    put("q424", "max_month_2025", max(int(k[5:]) for k in Z if k[:4] == "2025" and Z[k] == max(Z[j] for j in Z if j[:4] == "2025")))

    # q425: California's curtailed solar and wind (the two totals; the local and system split is a lower level, not added), each
    # year; 2026 to its newest day against the same days of 2025; the generation of 2025 for the share
    C = collections.defaultdict(float); G = collections.defaultdict(float); days = set()
    newest = max(r["ts_utc"][:10] for r in rows("caiso_curtailment_daily"))
    for r in rows("caiso_curtailment_daily"):
        d = r["ts_utc"][:10]; v = r["variable"]
        if v in ("curtailed_solar_mwh", "curtailed_wind_mwh"):
            C[d[:4]] += float(r["value"])
            if d[5:] <= newest[5:]:
                C[d[:4] + "_ytd"] += float(r["value"])
            if v == "curtailed_solar_mwh":
                C[d[:4] + "_solar"] += float(r["value"])
        elif v in ("solar_generation_mwh", "wind_generation_mwh"):
            G[d[:4]] += float(r["value"])
    for y in range(2015, 2026):
        put("q425", f"mwh_{y}", C[str(y)])
    put("q425", "mwh_2026_ytd", C["2026_ytd"]); put("q425", "mwh_2025_ytd", C["2025_ytd"])
    put("q425", "solar_share_2025", C["2025_solar"] / C["2025"] * 100); put("q425", "share_of_output_2025", C["2025"] / (G["2025"] + C["2025"]) * 100)
    # q425, extended after round Y22 for the kept line: 2026's local (transmission) and system-wide parts, the lower level, apart from the
    # totals above (never added to them); and April and May of 2025 and 2026
    LS = collections.defaultdict(float); MM = collections.defaultdict(float)
    for r in rows("caiso_curtailment_daily"):
        v = r["variable"]; m = r["ts_utc"][:7]
        if m[:4] == "2026" and v.endswith(("_local_mwh", "_system_mwh")):
            LS["local" if "_local_" in v else "system"] += float(r["value"])
        if v in ("curtailed_solar_mwh", "curtailed_wind_mwh") and m in ("2025-04", "2025-05", "2026-04", "2026-05"):
            MM[m] += float(r["value"])
    put("q425", "local_2026", LS["local"]); put("q425", "system_2026", LS["system"]); put("q425", "local_share_2026", LS["local"] / (LS["local"] + LS["system"]) * 100)
    for m, v in MM.items():
        put("q425", f"mwh_{m[:4]}_{m[5:]}", v)

    # q426: the share from the sun is not in the table (demand and emissions only): the countries and regions held in 2025
    put("q426", "entities_2025", len({r["entity"] for r in rows("owid_ember_electricity_annual") if r["ts_utc"][:4] == "2025" and r["variable"] == "electricity_demand"}))

    # q427: Portugal, UTC days with all 24 hours of load, renewable production (biomass, run of river, reservoir hydro, onshore and
    # offshore wind, solar; not pumped storage, not 'others') at or above the load over the day
    RN = ("biomass", "hydro_run_of_river", "hydro_water_reservoir", "wind_onshore", "wind_offshore", "solar")
    L = collections.defaultdict(float); LN = collections.Counter(); RV = collections.defaultdict(float)
    for r in rows("energy_charts_portugal_power"):
        d = r["ts_utc"][:10]; v = r["variable"]
        if v == "load":
            L[d] += float(r["value"]); LN[d] += 1
        elif v in RN:
            RV[d] += float(r["value"])
    full = [d for d in L if LN[d] == 24]
    last = max(full)
    for y in range(2020, 2027):
        ds = [d for d in full if d[:4] == str(y)]
        put("q427", f"days_{y}", sum(1 for d in ds if RV[d] >= L[d])); put("q427", f"full_days_{y}", len(ds))
        put("q427", f"share_{y}", sum(RV[d] for d in ds) / sum(L[d] for d in ds) * 100)
    put("q427", "days_2025_same", sum(1 for d in full if d[:4] == "2025" and d[5:] <= last[5:] and RV[d] >= L[d]))
    put("q427", "days_all", sum(1 for d in full if RV[d] >= L[d]))

    # q428: Denmark, hours in which onshore and offshore wind (all four sizes, DK1 and DK2) made at least the gross consumption
    # of DK1 and DK2; only hours with consumption in both areas
    WV = ("offshore_wind_ge100mw", "offshore_wind_lt100mw", "onshore_wind_ge50kw", "onshore_wind_lt50kw")
    W = collections.defaultdict(float); GC = collections.defaultdict(float); GN = collections.Counter()
    for r in rows("energinet_dk_production_hourly"):
        v = r["variable"]; t = r["ts_utc"]
        if v in WV:
            W[t] += float(r["value"])
        elif v == "gross_consumption":
            GC[t] += float(r["value"]); GN[t] += 1
    hrs = [t for t in GC if GN[t] == 2]
    lastt = max(hrs)
    for y in ("2025", "2026"):
        hy = [t for t in hrs if t[:4] == y]
        put("q428", f"hours_{y}", sum(1 for t in hy if W[t] >= GC[t])); put("q428", f"n_hours_{y}", len(hy))
        put("q428", f"wind_share_{y}", sum(W[t] for t in hy) / sum(GC[t] for t in hy) * 100)
    put("q428", "hours_2025_same", sum(1 for t in hrs if t[:4] == "2025" and t[5:] <= lastt[5:] and W[t] >= GC[t]))
    put("q428", "most_wind_over_use_pct", max(W[t] / GC[t] for t in hrs) * 100)

    # q429: coal production by mine (MSHA id, every rank and type row of it summed), 2024 and 2014; the country's total is the sum
    # of every row of the year (preparation plants report 0)
    M = collections.defaultdict(float); T = collections.defaultdict(float)
    for r in rows("eia_coal_mine_production_annual"):
        if r["variable"] == "production" and r["ts_utc"][:4] in ("2024", "2014"):
            y = r["ts_utc"][:4]; M[(y, r["x_msha_id"])] += float(r["value"]); T[y] += float(r["value"])
    for y in ("2024", "2014"):
        ms = sorted((v for (yy, m), v in M.items() if yy == y), reverse=True)
        put("q429", f"tons_total_{y}", T[y]); put("q429", f"tons_top_{y}", ms[0]); put("q429", f"share_top_{y}", ms[0] / T[y] * 100)
        put("q429", f"tons_second_{y}", ms[1]); put("q429", f"share_top10_{y}", sum(ms[:10]) / T[y] * 100); put("q429", f"mines_producing_{y}", sum(1 for v in ms if v > 0))

    # q430: wind projects' installed cost (capex, US, USD/kW, 2025 dollars) and levelized cost, by year of commercial operation
    K = {(r["entity"].split(":")[1], r["ts_utc"][:4]): float(r["value"]) for r in rows("lbnl_wind_costs") if r["entity"] in ("lbnl_wind_cost:capex:us", "lbnl_wind_cost:lcoe:us")}
    for y in range(2012, 2026):
        put("q430", f"capex_{y}", K[("capex", str(y))]); put("q430", f"lcoe_{y}", K[("lcoe", str(y))])
    cy = [int(y) for k, y in K if k == "capex"]
    put("q430", "capex_min_year", min(cy, key=lambda y: K[("capex", str(y))])); put("q430", "capex_min", min(K[("capex", str(y))] for y in cy))

    # q431: the US median months from interconnection request to operation, by year of operation
    D = {(r["variable"], r["ts_utc"][:4]): float(r["value"]) for r in rows("interconnection_durations_summary") if r["entity"] == "lbnl_durations:us"}
    for y in range(2000, 2026):
        put("q431", f"median_months_{y}", D[("median_months", str(y))]); put("q431", f"projects_{y}", D[("projects", str(y))])
    put("q431", "median_5y_2025", D[("median_months_5y", "2025")]); put("q431", "median_5y_2015", D[("median_months_5y", "2015")])

    # q432: LNG exported by vessel, by country (not re-exports of foreign LNG, not trucks), 2025 and January to July of 2025 and 2026
    EU = {"Belgium", "Croatia", "Finland", "France", "Germany", "Greece", "Italy", "Lithuania", "Malta", "Netherlands", "Poland", "Portugal",
          "Spain", "Turkiye", "United Kingdom"}
    AS = {"Bangladesh", "China", "India", "Indonesia", "Japan", "Malaysia", "Pakistan", "Philippines", "Singapore", "South Korea", "Taiwan", "Thailand",
          "Israel", "Jordan", "Kuwait", "United Arab Emirates", "Bahrain"}
    V = collections.defaultdict(float); TOT = collections.defaultdict(float); BYC = collections.defaultdict(float)
    for r in rows("eia_gas_trade_country_monthly"):
        n_ = r["node"]
        if r["variable"] != "volume":
            continue
        m = r["ts_utc"][:7]
        keys = [m[:4]] + ([m[:4] + "_jul"] if m[5:] <= "07" else [])
        if r["entity"] == "eia_gas_trade:NGM_EPG0_EVE_NUS-Z00_MMCF":
            for k in keys:
                TOT[k] += float(r["value"])
            continue
        if "Exports by Vessel" in n_ and " to " in n_ and "from Canada" not in n_ and "Re-Export" not in n_:
            c = n_.split(" to ", 1)[1].split("(")[0].strip()
            g = "eu" if c in EU else ("asia" if c in AS else "other")
            for k in keys:
                V[(k, g)] += float(r["value"]); V[(k, "all")] += float(r["value"])
            if m[:4] == "2025":
                BYC[c] += float(r["value"])
    for k in ("2025", "2025_jul", "2026_jul"):
        for g in ("eu", "asia", "other", "all"):
            put("q432", f"mmcf_{g}_{k}", V[(k, g)])
        put("q432", f"share_eu_{k}", V[(k, "eu")] / V[(k, "all")] * 100); put("q432", f"share_asia_{k}", V[(k, "asia")] / V[(k, "all")] * 100)
        put("q432", f"mmcf_total_series_{k}", TOT[k])
    put("q432", "mmcf_top_country_2025", max(BYC.values()))

    # q433: Europe's gas from Russia: the table ends with 2020 and has no all-Europe figure; each area's dependency on Russia, 2020 and 2015
    E = {(r["x_geo_code"], r["ts_utc"][:4]): float(r["value"]) for r in rows("eurostat_gas_import_origin_annual") if r["x_partner"] == "RU"}
    for y in ("2015", "2020"):
        vs = [v for (g, yy), v in E.items() if yy == y]
        put("q433", f"areas_{y}", len(vs)); put("q433", f"areas_ge50_{y}", sum(1 for v in vs if v >= 50))
    for g in ("DE", "IT", "FR", "PL", "NL"):
        if (g, "2020") in E:
            put("q433", f"ru_{g}_2020", E[(g, "2020")])

    # q434: Cushing's crude stocks at the end of each July, 2026 against every July held
    CU = {r["ts_utc"][:4]: float(r["value"]) for r in rows("eia_crude_tank_farm_stocks_monthly") if r["entity"] == "eia_crude_tank_farm_stocks:MCRST_YCUOK_1" and r["ts_utc"][5:7] == "07"}
    put("q434", "kbbl_jul_2026", CU["2026"]); put("q434", "kbbl_jul_2025", CU["2025"]); put("q434", "julys", len(CU))
    put("q434", "rank_low_2026", 1 + sum(1 for v in CU.values() if v < CU["2026"]))
    put("q434", "kbbl_jul_max", max(CU.values())); put("q434", "kbbl_jul_min", min(CU.values()))

    # q435: managed money's net position in WTI (cftc:067651) and Brent last day (cftc:06765T), the newest report and the report
    # 52 weeks before; the newest WTI net ranked against every week held
    F = collections.defaultdict(dict)
    for r in rows("cftc_cot_positions"):
        F[(r["entity"], r["variable"])][r["ts_utc"][:10]] = float(r["value"])
    for code, nm in (("cftc:067651", "wti"), ("cftc:06765T", "brent")):
        s = F[(code, "managed_money_net")]; nd = max(s)
        yb = (datetime.date.fromisoformat(nd) - datetime.timedelta(days=364)).isoformat()
        put("q435", f"{nm}_net_newest", s[nd]); put("q435", f"{nm}_net_year_before", s[yb])
        put("q435", f"{nm}_long_newest", F[(code, "managed_money_long")][nd]); put("q435", f"{nm}_short_newest", F[(code, "managed_money_short")][nd])
        put("q435", f"{nm}_rank_low", 1 + sum(1 for v in s.values() if v < s[nd])); put("q435", f"{nm}_weeks", len(s))

    # q436: the regions' day-ahead forecast miss (mean absolute percent of each region-day), on New Year's Day, the Fourth of July,
    # Thanksgiving and Christmas Day, against every other day
    hol = {}
    for y in range(2018, 2027):
        hol[f"{y}-01-01"] = "newyear"; hol[f"{y}-07-04"] = "july4"; hol[f"{y}-12-25"] = "christmas"; hol[thanksgiving(y).isoformat()] = "thanksgiving"
    A = collections.defaultdict(list)
    for r in rows("eia930_forecast_error_daily"):
        if r["x_level"] != "region":
            continue
        d = r["ts_utc"][:10]; v = float(r["value"])
        h = hol.get(d)
        A["holiday" if h else "other"].append(v)
        if h:
            A[h].append(v)
    for k, vs in A.items():
        put("q436", f"ape_{k}", sum(vs) / len(vs)); put("q436", f"n_{k}", len(vs))

    # q437: the LCFS credit's weekly average price (all transfers), the newest week, the highest week held, and a year before
    LC = {r["ts_utc"][:10]: float(r["value"]) for r in rows("carb_lcfs_credit_prices") if r["variable"] == "credit_price_weekly_avg"}
    nd = max(LC)
    put("q437", "usd_newest", LC[nd]); put("q437", "usd_max", max(LC.values())); put("q437", "weeks", len(LC))
    put("q437", "usd_2025_mean", sum(v for d, v in LC.items() if d[:4] == "2025") / sum(1 for d in LC if d[:4] == "2025"))

    # q438: Flex Alert days a year, and the scorecard's estimated reduction over each year's alert hours
    FL = collections.Counter(r["ts_utc"][:4] for r in rows("flex_alert_effects") if r["variable"] == "alert_hours")
    for y in range(2018, 2025):
        put("q438", f"alert_days_{y}", FL[str(y)])
    YR = {(r["variable"], r["ts_utc"][:4]): float(r["value"]) for r in rows("flex_alert_effects") if r["variable"] in ("year_reduction_mwh", "year_reduction_pct")}
    for (v, y), x in YR.items():
        put("q438", f"{v}_{y}", x)

    # q439: ERCOT's grid notices that count (x_counts yes), and the conservation appeals, each year from 2019
    EC = collections.Counter(); EA = collections.Counter()
    for r in rows("ercot_grid_notices"):
        y = r["event_date"][:4]
        if r["x_counts"] == "yes":
            EC[y] += 1
        if r["event_type"] == "conservation_appeal":
            EA[y] += 1
    for y in range(2019, 2027):
        put("q439", f"counted_{y}", EC[str(y)]); put("q439", f"appeals_{y}", EA[str(y)])

    # q440: EIA AEO2026 total electricity use, 2025 and 2050, every case
    U = {}
    for r in rows("eia_aeo_electricity"):
        if r["entity"].startswith("eia_aeo_2026:cnsm_NA_elep_NA_tel_NA_usa_blnkwh:"):
            U[(r["entity"].rsplit(":", 1)[1], r["ts_utc"][:4])] = float(r["value"])
    cases = sorted({c for c, y in U})
    for c in cases:
        put("q440", f"mwh_2025_{c}", U[(c, "2025")]); put("q440", f"mwh_2050_{c}", U[(c, "2050")]); put("q440", f"change_{c}", (U[(c, "2050")] / U[(c, "2025")] - 1) * 100)
    put("q440", "change_max", max((U[(c, "2050")] / U[(c, "2025")] - 1) * 100 for c in cases))
    put("q440", "change_min", min((U[(c, "2050")] / U[(c, "2025")] - 1) * 100 for c in cases))

    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersX.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            ok_ = e_ is not None and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_x.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
