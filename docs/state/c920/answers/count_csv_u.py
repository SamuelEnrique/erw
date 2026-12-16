"""Chain 920, Part U, route 2: recount the headline figures of q361 to q380 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersU.json).

Written separately from build_u.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Usage: python count_csv_u.py   Writes count_check_u.txt beside it; exit 1 if any figure differs.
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


def mean(v):
    return sum(v) / len(v)


def main():
    cus = {}
    for r in rows("eia_retail_sales_monthly"):
        p = r["entity"].split(":")
        if len(p) == 4 and p[1] == "customers" and p[2] == "US" and p[3] == "RES" and r["value"] != "":
            cus.setdefault(r["ts_utc"][:7], float(r["value"]))
    homes = lambda y: mean([cus[m] for m in mon(y)])

    # q361
    D, J = [], []
    seen = set()
    for r in rows("noaa_uscrn_solar_monthly"):
        k = (r["entity"], r["ts_utc"])
        if r["variable"] != "solar_radiation" or k in seen:
            continue
        seen.add(k)
        if r["ts_utc"][5:7] == "12":
            D.append(float(r["value"]))
        elif r["ts_utc"][5:7] == "06":
            J.append(float(r["value"]))
    put("q361", "dec", mean(D)); put("q361", "jun", mean(J)); put("q361", "dec_vs_jun", (mean(D) / mean(J) - 1) * 100)
    # q362
    n = {}; c80 = [0, 0.0]
    for r in rows("noaa_ncei_billion_disasters"):
        y = r["event_date"][:4]; n[y] = n.get(y, 0) + 1
        if "1980" <= y <= "1989":
            c80[0] += 1; c80[1] += float(r["x_cost_cpi_adjusted_usd"])
    put("q362", "n_2024", n["2024"]); put("q362", "n_1980s", c80[0]); put("q362", "usd_1980s", c80[1])
    # q363
    seen = {}
    for r in rows("fema_disaster_declarations"):
        if r["x_incident_type"] in ("Winter Storm", "Severe Ice Storm", "Snowstorm"):
            d = r["x_disaster_number"]
            if d not in seen or r["event_date"] < seen[d]:
                seen[d] = r["event_date"]
    for y in ("2021", "2025", "2026"):
        put("q363", f"n_{y}", sum(1 for v in seen.values() if v[:4] == y))
    # q364
    A = {}
    for r in rows("wfigs_wildfires"):
        if r["x_incident_size_acres"] != "":
            A[r["event_date"][:4]] = A.get(r["event_date"][:4], 0.0) + float(r["x_incident_size_acres"])
    put("q364", "acres_2025", A["2025"]); put("q364", "acres_2020", A["2020"])
    # q365
    O = {}
    for r in rows("noaa_cpc_oni_monthly"):
        if r["variable"] == "oni_anomaly":
            O.setdefault(r["ts_utc"], (float(r["value"]), r["x_season"]))
    last = max(O); v, s = O[last]
    same = [x for x, ss in O.values() if ss == s]
    put("q365", "now", v); put("q365", "n_same_season", len(same)); put("q365", "rank_from_lowest", 1 + sum(1 for x in same if x < v)); put("q365", "max_all", max(x for x, _ in O.values()))
    # q366
    st = {}
    for r in rows("nhc_hurdat2_track_points"):
        if r["x_basin"] == "atlantic":
            k = st.setdefault(r["x_storm_id"], set()); k.add(r["event_type"])
    put("q366", "hu_2025", sum(1 for sid, t in st.items() if sid[-4:] == "2025" and "hurricane" in t))
    put("q366", "named_2025", sum(1 for sid, t in st.items() if sid[-4:] == "2025" and t & {"tropical_storm", "hurricane", "subtropical_storm"}))
    # q367
    nr = {}; ng = {}
    for r in rows("nrc_rop_findings"):
        y = r["event_date"][:4]; nr[y] = nr.get(y, 0) + 1
        if r["status"] != "green":
            ng[y] = ng.get(y, 0) + 1
    put("q367", "n_2024", nr["2024"]); put("q367", "n_2014", nr["2014"]); put("q367", "above_green_2024", ng["2024"])
    # q368
    act = [r for r in rows("nrc_advanced_reactor_preapplicants") if r["x_active"] == "yes"]
    put("q368", "active", len(act)); put("q368", "micro", sum(1 for r in act if r["x_microreactor"] == "yes"))
    # q369
    W = {r["ts_utc"][:4]: float(r["value"]) for r in rows("eia_gas_wells_annual") if r["entity"] == "eia_gas_wells:XDG:NUS"}
    G = {r["ts_utc"][:4]: float(r["value"]) for r in rows("eia_gas_balance_annual") if r["entity"] == "eia_gas_balance:FPD:NUS" and r["variable"] == "dry_production"}
    put("q369", "wells_2020", W["2020"]); put("q369", "wells_vs_2010", (W["2020"] / W["2010"] - 1) * 100); put("q369", "per_well_vs_2010", (G["2020"] / W["2020"] / (G["2010"] / W["2010"]) - 1) * 100)
    # q370
    U = {}; Y = {}; last_m = ""
    for r in rows("onrr_revenue_monthly"):
        if r["x_land_class"] != "Federal":
            continue
        y = r["ts_utc"][:4]; U[y] = U.get(y, 0.0) + float(r["value"]); last_m = max(last_m, r["ts_utc"][:7])
        Y.setdefault(r["ts_utc"][:7], 0.0); Y[r["ts_utc"][:7]] += float(r["value"])
    k = int(last_m[5:])
    put("q370", "usd_2025", U["2025"]); put("q370", "usd_2024", U["2024"])
    put("q370", "ytd_2026", sum(Y[f"2026-{m:02d}"] for m in range(1, k + 1))); put("q370", "ytd_2025", sum(Y[f"2025-{m:02d}"] for m in range(1, k + 1)))
    # q371
    I = {}
    for r in rows("bsee_offshore_incidents"):
        y = r["x_year"]; I.setdefault(y, [0, 0, 0.0]); I[y][0] += 1; I[y][1] += r["x_fire"] == "Y"; I[y][2] += float(r["x_injuries"] or 0)
    put("q371", "n_2024", I["2024"][0]); put("q371", "fires_2024", I["2024"][1]); put("q371", "injuries_2024", I["2024"][2]); put("q371", "n_2018", I["2018"][0])
    # q372, q373
    cnt = {}; tot = 0; H = {}
    for r in rows("uswtdb_wind_turbines"):
        tot += 1; cnt[r["state"]] = cnt.get(r["state"], 0) + 1
        if r["total_height_m"] != "" and r["project_year"] != "":
            H.setdefault(int(float(r["project_year"])), []).append(float(r["total_height_m"]))
    put("q372", "n", tot); put("q372", "n_TX", cnt["TX"]); put("q372", "n_IA", cnt["IA"])
    put("q373", "height_2025", mean(H[2025])); put("q373", "height_2005", mean(H[2005])); put("q373", "n_2025", len(H[2025]))
    # q374
    P = {}
    for r in rows("lbnl_tracking_the_sun"):
        e = r["entity"]
        if e.endswith("_res") and not e.endswith("_non_res") and r["variable"] in ("price_median", "systems_priced") and r["ts_utc"][:4] in ("2010", "2023") and r["value"] != "":
            P[(e[4:6].upper(), r["variable"], r["ts_utc"][:4])] = float(r["value"])
    put("q374", "usd_kw_2010_CA", P[("CA", "price_median", "2010")]); put("q374", "usd_kw_2023_CA", P[("CA", "price_median", "2023")])
    ch = sorted((P[(s_, "price_median", "2023")] / P[(s_, "price_median", "2010")] - 1) * 100 for s_ in {k[0] for k in P}
                if all((s_, v, y) in P for v in ("price_median", "systems_priced") for y in ("2010", "2023")) and P[(s_, "systems_priced", "2010")] >= 100 and P[(s_, "systems_priced", "2023")] >= 100)
    put("q374", "n_states", len(ch)); put("q374", "median_change_pct", ch[len(ch) // 2] if len(ch) % 2 else (ch[len(ch) // 2 - 1] + ch[len(ch) // 2]) / 2)
    put("q374", "change_min", ch[0]); put("q374", "change_max", ch[-1])
    # q375
    E = {}
    for r in rows("eia861_demand_response"):
        if r["variable"] in ("customers_enrolled_residential", "potential_peak_savings_residential", "actual_peak_savings_residential", "customer_incentives_residential") and r["ts_utc"][:4] in ("2015", "2025") and r["value"] != "":
            k_ = (r["variable"], r["ts_utc"][:4]); E[k_] = E.get(k_, 0.0) + float(r["value"])
    put("q375", "enrolled_2025", E[("customers_enrolled_residential", "2025")]); put("q375", "actual_mw_2025", E[("actual_peak_savings_residential", "2025")])
    put("q375", "share_2025", E[("customers_enrolled_residential", "2025")] / homes(2025) * 100)
    # q376
    M = {}
    for r in rows("eia_meters_state_annual"):
        p = r["entity"].split(":")
        if p[3] == "RES" and p[1] in STATES and p[2] in ("advanced_meter_infrastructure", "all_meters") and r["ts_utc"][:4] in ("2013", "2019"):
            k_ = (p[2], r["ts_utc"][:4]); M[k_] = M.get(k_, 0.0) + float(r["value"])
    put("q376", "ami_2019", M[("advanced_meter_infrastructure", "2019")]); put("q376", "share_2019", M[("advanced_meter_infrastructure", "2019")] / M[("all_meters", "2019")] * 100)
    put("q376", "share_2013", M[("advanced_meter_infrastructure", "2013")] / M[("all_meters", "2013")] * 100)
    # q377
    T = {(r["variable"], r["ts_utc"][:4]): float(r["value"]) for r in rows("irs_soi_energy_credits_annual") if r["entity"] == "irs_soi:US"}
    put("q377", "residential_clean_energy_credit_amount_2023", T[("residential_clean_energy_credit_amount", "2023")])
    put("q377", "energy_efficient_home_improvement_credit_returns_2023", T[("energy_efficient_home_improvement_credit_returns", "2023")])
    ST = {}
    for r in rows("irs_soi_energy_credits_annual"):
        if r["ts_utc"][:4] == "2023":
            ST[(r["entity"].split(":")[1], r["variable"])] = float(r["value"])
    hm = {}
    for r in rows("eia_retail_sales_monthly"):
        p = r["entity"].split(":")
        if len(p) == 4 and p[1] == "customers" and p[3] == "RES" and r["ts_utc"][:4] == "2023" and r["value"] != "":
            hm.setdefault((p[2], r["ts_utc"][:7]), float(r["value"]))
    homes23 = lambda s_: mean([hm[(s_, m)] for m in mon(2023)])
    for s_ in ("HI", "ND", "NH"):
        put("q377", f"usd_home_{s_}", (ST[(s_, "residential_clean_energy_credit_amount")] + ST[(s_, "energy_efficient_home_improvement_credit_amount")]) / homes23(s_))
        put("q377", f"hi100_{s_}", ST[(s_, "energy_efficient_home_improvement_credit_returns")] / homes23(s_) * 100)
    put("q377", "usd_home_US_2023", (ST[("US", "residential_clean_energy_credit_amount")] + ST[("US", "energy_efficient_home_improvement_credit_amount")]) / homes23("US"))
    # q378
    B = {}
    for r in rows("wb_commodity_prices_monthly"):
        B[(r["entity"], r["ts_utc"][:7])] = float(r["value"])
    last = max(m for e, m in B); k = int(last[5:])
    for s_ in ("crude_oil_average", "natural_gas_us", "natural_gas_europe"):
        a = mean([B[(f"wb_pink:{s_}", f"2026-{m:02d}")] for m in range(1, k + 1)]); b = mean([B[(f"wb_pink:{s_}", f"2025-{m:02d}")] for m in range(1, k + 1)])
        put("q378", f"{s_}_vs_2025", (a / b - 1) * 100)
    # q379
    C = {r["ts_utc"][:4]: float(r["value"]) for r in rows("desnz_uk_fuel_used_generation_annual") if r["entity"] == "desnz_fuel:all:coal" and r["variable"] == "fuel_used"}
    tot12 = sum(float(r["value"]) for r in rows("desnz_uk_fuel_used_generation_annual") if r["entity"] == "desnz_fuel:all:total" and r["variable"] == "fuel_used" and r["ts_utc"][:4] == "2012")
    put("q379", "coal_2025", C["2025"]); put("q379", "coal_share_2012", C["2012"] / tot12 * 100); put("q379", "coal_max", max(C.values()))
    # q380
    de = {}; dews = {}
    for r in rows("smard_germany_monthly"):
        if r["variable"].startswith("generation_") and r["ts_utc"][:4] == "2026" and int(r["ts_utc"][5:7]) <= 9:
            de[0] = de.get(0, 0.0) + float(r["value"])
            if r["variable"] in ("generation_wind_onshore", "generation_wind_offshore", "generation_photovoltaics"):
                dews[0] = dews.get(0, 0.0) + float(r["value"])
    us = {}
    for r in rows("eia_state_generation_monthly"):
        c = r["entity"].split(":")[-1] if r["entity"].startswith("eia:generation:US:") else None
        if c in ("ALL", "WND", "SUN", "DPV") and r["ts_utc"][:4] == "2026" and int(r["ts_utc"][5:7]) <= 9:
            us[c] = us.get(c, 0.0) + float(r["value"])
    put("q380", "de_share_2026", dews[0] / de[0] * 100); put("q380", "us_share_2026", (us["WND"] + us["SUN"] + us["DPV"]) / (us["ALL"] + us["DPV"]) * 100)

    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersU.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1[q]["figures"].get(k)
            n_ += 1
            ok_ = e_ is not None and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_u.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
