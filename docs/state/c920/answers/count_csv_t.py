"""Chain 920, Part T, route 2: recount the headline figures of q341 to q360 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersT.json).

Written separately from build_t.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Usage: python count_csv_t.py   Writes count_check_t.txt beside it; exit 1 if any figure differs.
"""
import csv, json, os, sys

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


def mon(y):
    return [f"{y}-{m:02d}" for m in range(1, 13)]


def days(m):
    import calendar
    return calendar.monthrange(int(m[:4]), int(m[5:]))[1]


def main():
    sal, cus = {}, {}
    for r in rows("eia_retail_sales_monthly"):
        p = r["entity"].split(":")
        if len(p) == 4 and r["value"] != "" and p[3] == "RES":
            (sal if p[1] == "retail_sales" else cus if p[1] == "customers" else {}).setdefault((p[2], r["ts_utc"][:7]), float(r["value"]))
    homes = lambda s, y: sum(cus[(s, m)] for m in mon(y)) / 12

    # q341 Hoover and Lake Mead
    H = {}
    for r in rows("usbr_hydropower_monthly"):
        if r["entity"] == "usbr_plant:hoover" and r["variable"] == "net_generation":
            H.setdefault(r["ts_utc"][:7], float(r["value"]))
    yh = {y: sum(H[m] for m in mon(y)) for y in range(2014, 2026) if all(m in H for m in mon(y))}
    put("q341", "mwh_2014", yh[2014]); put("q341", f"mwh_{max(yh)}", yh[max(yh)]); put("q341", "min_year", min(yh, key=yh.get))
    L = {}
    for r in rows("usbr_mead_powell_daily"):
        if r["entity"] == "usbr_hydrodata:921" and r["variable"] == "pool_elevation":
            L.setdefault(r["ts_utc"], float(r["value"]))
    for y in ("2000", "2025"):
        v = [x for t, x in L.items() if t[:4] == y]
        put("q341", f"lake_{y}", sum(v) / len(v))
    # q342 Norway
    N = {}
    for r in rows("nve_norway_reservoirs_weekly"):
        if r["entity"] == "nve:no:no" and r["variable"] == "filling_share":
            N.setdefault(r["ts_utc"], (float(r["value"]), int(r["x_iso_week"].split("-W")[-1])))
    last = max(N); now, wk = N[last]
    same = [v for t, (v, w) in N.items() if w == wk]
    sv = sorted(same)
    put("q342", "now", now); put("q342", "mean_wk", sum(same) / len(same)); put("q342", "rank_from_lowest", 1 + sum(1 for v in same if v < now))
    put("q342", "median_wk", sv[len(sv) // 2] if len(sv) % 2 else (sv[len(sv) // 2 - 1] + sv[len(sv) // 2]) / 2)
    # q343 earthquakes
    Q = {}
    for r in rows("usgs_comcat_earthquakes_south_central"):
        if r["x_place_state"] in ("Oklahoma", "Texas") and "2010" <= r["event_date"][:4] <= "2025":
            k = (r["x_place_state"][:2].lower(), int(r["event_date"][:4])); Q[k] = Q.get(k, 0) + 1
    for k in (("te", 2025), ("te", 2010), ("ok", 2025), ("ok", 2010)):
        put("q343", f"{k[0]}_{k[1]}", Q[k])
    put("q343", "ok_peak_year", max(range(2010, 2026), key=lambda y: Q.get(("ok", y), 0))); put("q343", "te_peak_year", max(range(2010, 2026), key=lambda y: Q.get(("te", y), 0)))
    # q344 DOE-417 winter weather events, 50,000 customers or more
    W = {}
    for r in rows("doe_oe417_events"):
        if r["event_type"] in ("severe_weather", "weather_or_natural_disaster") and r["x_customers_affected"] != "" and float(r["x_customers_affected"]) >= 50000:
            m = r["event_date"][:7]; y = int(m[:4]) + (m[5:] == "12")
            if m[5:] in ("12", "01", "02") and 2017 <= y <= 2025:
                n, c = W.get(y, (0, 0.0)); W[y] = (n + 1, c + float(r["x_customers_affected"]))
    put("q344", "n_2025", W[2025][0]); put("q344", "cust_2025", W[2025][1]); put("q344", "n_2021", W[2021][0])
    # q345 CO2
    C = {}
    for r in rows("scripps_co2_mlo_monthly"):
        if r["variable"] == "co2":
            C.setdefault(r["ts_utc"][:7], float(r["value"]))
    lm = max(C); mo = lm[5:]
    put("q345", f"m_{lm[:4]}", C[lm]); put("q345", "m_1990", C[f"1990-{mo}"]); put("q345", "now_vs_1990", C[lm] - C[f"1990-{mo}"])
    yr = {y: sum(C[m] for m in mon(y)) / 12 for y in range(1959, int(lm[:4]) + 1) if all(m in C for m in mon(y))}
    put("q345", "rise_2024", yr[2024] - yr[2023])
    # q346 RECS
    R = {}
    for r in rows("eia_recs_households"):
        if r["variable"] == "housing_units":
            R.setdefault(r["entity"], float(r["value"]))
    put("q346", "wood", R["recs:main_heating_fuel_wood"]); put("q346", "all", R["recs:all"]); put("q346", "wood_share", R["recs:main_heating_fuel_wood"] / R["recs:all"] * 100)
    # q348 dynamic pricing
    E = {}
    for r in rows("eia861_dynamic_pricing"):
        if r["variable"] == "customers_enrolled_residential" and r["value"] != "":
            E[r["ts_utc"][:4]] = E.get(r["ts_utc"][:4], 0.0) + float(r["value"])
    put("q348", "enrolled_2025", E["2025"]); put("q348", "enrolled_2015", E["2015"]); put("q348", "share_2025", E["2025"] / homes("US", 2025) * 100)
    # q349 efficiency spending
    S = {}
    for r in rows("eia861_energy_efficiency"):
        if r["ts_utc"].startswith("2025") and r["variable"] in ("annual_customer_incentives_residential", "annual_other_costs_residential") and r["value"] != "":
            S["US"] = S.get("US", 0.0) + float(r["value"]); S[r["x_state"]] = S.get(r["x_state"], 0.0) + float(r["value"])
    put("q349", "usd", S["US"]); put("q349", "usd_home", S["US"] / homes("US", 2025)); put("q349", "usd_home_NJ", S["NJ"] / homes("NJ", 2025))
    # q350 permits
    U = {}
    for r in rows("census_bps_state_annual"):
        if r["variable"].startswith("units_") and "2016" <= r["ts_utc"][:4] <= "2025":
            s = r["entity"].split(":")[1].upper(); U[s] = U.get(s, 0.0) + float(r["value"])
    up = {s: U[s] / homes(s, 2015) * 100 for s in STATES}
    sp = {s: (sum(sal[(s, m)] for m in mon(2025)) / sum(sal[(s, m)] for m in mon(2015)) - 1) * 100 for s in STATES}
    ru = sorted(STATES, key=lambda s: -up[s]); rs_ = sorted(STATES, key=lambda s: -sp[s]); n = len(STATES)
    put("q350", "units_UT", U["UT"]); put("q350", "overlap_top10", sorted(set(ru[:10]) & set(rs_[:10])))
    put("q350", "spearman_rho", 1 - 6 * sum((ru.index(s) - rs_.index(s)) ** 2 for s in STATES) / (n * (n * n - 1)))
    # q351 uranium
    UR = {}
    for r in rows("eia_uranium_marketing_annual"):
        UR.setdefault((r["variable"], r["ts_utc"][:4]), float(r["value"]))
    put("q351", "total_2025", UR[("purchased_total", "2025")]); put("q351", "us_share_2025", UR[("purchased_us_origin", "2025")] / UR[("purchased_total", "2025")] * 100)
    # q352 rigs and oil
    RG, OI = {}, {}
    for r in rows("eia_drilling_monthly"):
        if r["entity"] == "eia_drilling:E_ERTRR0_XR0_NUS_C":
            RG.setdefault(r["ts_utc"][:7], float(r["value"]))
    for r in rows("eia_crude_production_state_monthly"):
        if r["entity"] == "eia_crude_production:NUS:MCRFPUS":
            OI.setdefault(r["ts_utc"][:7], float(r["value"]))
    m = min(max(RG), max(OI)); y = int(m[:4]); mp = f"{y - 1}-{m[5:]}"
    put("q352", f"rigs_{y}", RG[m]); put("q352", f"oil_{y}", OI[m]); put("q352", "rigs_vs_last", (RG[m] / RG[mp] - 1) * 100); put("q352", "oil_vs_last", (OI[m] / OI[mp] - 1) * 100)
    # q353 coal mines producing
    M = {}
    for r in rows("msha_coal_production_quarterly"):
        if r["variable"] == "coal_production" and r["value"] != "" and float(r["value"]) > 0:
            M.setdefault(r["ts_utc"][:4], {}); M[r["ts_utc"][:4]][r["entity"]] = M[r["ts_utc"][:4]].get(r["entity"], 0.0) + float(r["value"])
    put("q353", "mines_2025", len(M["2025"])); put("q353", "mines_2010", len(M["2010"])); put("q353", "tons_2025", sum(M["2025"].values()))
    # q355 GHGRP
    G = {}
    for r in rows("epa_ghgrp_power_co2"):
        if r["variable"] == "co2_non_biogenic":
            G.setdefault((r["ts_utc"][:4], r["entity"]), float(r["value"]))
    gy = max(y for y, e in G)
    v = [x for (y, e), x in G.items() if y == gy]
    put("q355", "top", max(v)); put("q355", "all", sum(v)); put("q355", "n", len(v))
    # q356 Ireland
    D = {}
    for r in rows("eurostat_data_centre_electricity_annual"):
        D.setdefault((r["entity"], r["ts_utc"][:4]), float(r["value"]))
    B = {}
    for r in rows("eurostat_electricity_consumption_annual"):
        B.setdefault((r["entity"], r["variable"], r["ts_utc"][:4]), float(r["value"]))
    dc = D[("eurostat_data_centres:IE", "2024")]
    put("q356", "dc_2024", dc); put("q356", "dc_share_2024", dc / B[("eurostat_electricity_consumption:IE", "final_consumption", "2024")] * 100)
    put("q356", "dc_vs_homes_2024", dc / B[("eurostat_electricity_consumption:IE", "households", "2024")] * 100)
    # q358 World Bank
    WB = {}; n2000 = 0
    for r in rows("wb_electricity_access_annual"):
        e = r["entity"]
        if e not in WB or r["ts_utc"] > WB[e][0]:
            WB[e] = (r["ts_utc"], float(r["value"]))
        if r["ts_utc"].startswith("2000") and float(r["value"]) < 50:
            n2000 += 1
    put("q358", "n", len(WB)); put("q358", "n_under50", sum(1 for t, v in WB.values() if v < 50)); put("q358", "n_under50_2000", n2000)
    # q359 gasoline a person
    GA, PO = {}, {}
    for r in rows("fhwa_motor_fuel_monthly"):
        if r["variable"] == "gasoline_volume":
            GA.setdefault((r["entity"].split(":")[1], r["ts_utc"][:7]), float(r["value"]))
    for r in rows("census_county_population"):
        if r["variable"] == "population_estimate" and r["ts_utc"].startswith("2025"):
            s = r["geo"][3:]; PO[s] = PO.get(s, 0.0) + float(r["value"])
    gs = [s for s in STATES if all((s, m) in GA for m in mon(2025))]
    gp = {s: sum(GA[(s, m)] for m in mon(2025)) / PO[s] for s in gs}
    put("q359", "gal_person_us", sum(sum(GA[(s, m)] for m in mon(2025)) for s in gs) / sum(PO[s] for s in gs)); put("q359", "gal_person_AL", gp["AL"])
    put("q359", "rank", ",".join(sorted(gs, key=lambda s: -gp[s])))
    # q360 buses
    T = {}; ag = set(); agb = set()
    yb = max(r["ts_utc"][:4] for r in rows("ntd_transit_energy_annual"))
    for r in rows("ntd_transit_energy_annual"):
        if r["x_mode"] == "MB" and r["ts_utc"].startswith(yb):
            ag.add(r["x_agency"])
            if r["value"] != "":
                T[r["variable"]] = T.get(r["variable"], 0.0) + float(r["value"])
                if r["variable"] == "electric_battery" and float(r["value"]) > 0:
                    agb.add(r["x_agency"])
    put("q360", "electric_battery", T["electric_battery"]); put("q360", "diesel", T["diesel"]); put("q360", "agencies_with_battery", len(agb)); put("q360", "agencies", len(ag))

    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersT.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1[q]["figures"].get(k)
            n_ += 1
            if isinstance(v, (str, list)) or isinstance(e_, (str, list)) or v is None:
                ok_ = str(e_) == str(v)
            else:
                ok_ = e_ is not None and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_t.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
