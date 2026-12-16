"""Chain 920, Part W, route 2: the headline figures of q401 to q420 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersW.json).

Written from questions_w.md before route 1's code (runs/c920/body_w.py) was written, as rounds Y19 and Y20 asked: each figure here
is defined on its own; every unit of a headline is counted (every series, every year, every facility); no total row of a table is
summed with its parts (a sum takes one level); a superlative is taken over the whole table. Route 1 is built afterwards to the same
figure names.
Usage: python count_csv_w.py   Writes count_check_w.txt beside it; exit 1 if any figure differs or is missing from route 1.
"""
import collections, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


num = lambda x: float(x) if x not in ("", None) else 0.0


def main():
    # q401: storage in the four reservoirs above Lake Powell, the newest day, the same day a year before, and each one's most held
    S = {}
    for r in rows("usbr_crsp_reservoirs_daily"):
        if r["variable"] == "storage":
            S.setdefault(r["entity"].split(":")[1], {})[r["ts_utc"][:10]] = float(r["value"])
    for site, d in S.items():
        nd = max(d); yb = f"{int(nd[:4]) - 1}{nd[4:]}"
        put("q401", f"af_{site}_newest", d[nd]); put("q401", f"af_{site}_year_before", d[yb]); put("q401", f"af_{site}_max", max(d.values()))
    # q401, extended after round Y23 for the kept Blue Mesa line: Blue Mesa's (913) storage on the newest day's date (22 October) of
    # every year held; the years held, the least and its year; and Blue Mesa's total release, the mean a day over the 365 or 366 days
    # from 23 October to the newest day's date, the year to it and the year before
    bm = S["913"]; md = max(bm)[5:]
    BD = {int(k[:4]): v for k, v in bm.items() if k[5:] == md}
    for y, v in BD.items():
        put("q401", f"bm_{y}", v)
    put("q401", "bm_years", len(BD)); put("q401", "bm_first_year", min(BD)); put("q401", "bm_least_year", min(BD, key=BD.get))
    put("q401", "bm_years_more_than_newest", sum(1 for v in BD.values() if v > bm[max(bm)]))
    RL = collections.defaultdict(list); ny_ = int(max(bm)[:4])
    for r in rows("usbr_crsp_reservoirs_daily"):
        if r["entity"] == "usbr_hydrodata:913" and r["variable"] == "total_release":
            d_ = r["ts_utc"][:10]; ye = int(d_[:4]) if d_[5:] <= md else int(d_[:4]) + 1
            if ye in (ny_, ny_ - 1):
                RL[ye].append(float(r["value"]))
    for ye, xs in RL.items():
        put("q401", f"bm_release_mean_{ye}", sum(xs) / len(xs)); put("q401", f"bm_release_days_{ye}", len(xs))
    # q402: Alaska's generation by fuel, December and June of the newest year held; oil = distillate, waste oil and jet fuel
    A = collections.defaultdict(float)
    ny = max(r["ts_utc"][:4] for r in rows("aedg_alaska_generation_monthly"))
    for r in rows("aedg_alaska_generation_monthly"):
        m = r["ts_utc"][:7]
        if m in (f"{ny}-06", f"{ny}-12"):
            f_ = r["entity"].split(":")[3]
            k = "oil" if f_ in ("distillate_oil", "waste_oil", "jet_fuel") else f_
            A[(m[5:], k)] += float(r["value"])
    for mm in ("06", "12"):
        tot = sum(v for (m, k), v in A.items() if m == mm)
        put("q402", f"mwh_total_{mm}", tot)
        for k in ("natural_gas", "hydro", "oil", "coal", "wind"):
            put("q402", f"share_{k}_{mm}", A[(mm, k)] / tot * 100)
    # q403: Iceland's public power plants' generation, first and newest year held
    I = {(r["variable"], r["ts_utc"][:4]): float(r["value"]) for r in rows("hagstofa_iceland_power_annual")}
    ys = sorted(y for v, y in I if v == "generation")
    put("q403", "gen_first", I[("generation", ys[0])]); put("q403", "gen_newest", I[("generation", ys[-1])]); put("q403", "gen_times", I[("generation", ys[-1])] / I[("generation", ys[0])])
    # q404: each gauge's mean flow over 1 to 22 October, every year held; 2026's rank from the lowest, among years with all 22 days
    Q = {}
    for r in rows("usgs_streamflow_daily"):
        d = r["ts_utc"][:10]
        if "10-01" <= d[5:] <= "10-22":
            Q.setdefault(r["entity"].split(":")[1], {}).setdefault(d[:4], []).append(float(r["value"]))
    for g, ys_ in Q.items():
        full = {y: sum(v) / len(v) for y, v in ys_.items() if len(v) == 22}
        if "2026" in full:
            put("q404", f"cfs_{g}_2026", full["2026"]); put("q404", f"rank_low_{g}", 1 + sum(1 for y, v in full.items() if v < full["2026"]))
            put("q404", f"years_{g}", len(full))
    # q405: coal's price at the mine (all US sales) against the price delivered to the electric power sector, 2024 (the newest both hold)
    M = {r["ts_utc"][:4]: float(r["value"]) for r in rows("eia_coal_prices_annual") if r["entity"] == "eia_coal_price:US:TOT"}
    D = {r["ts_utc"][:4]: float(r["value"]) for r in rows("eia_coal_delivered_price_annual") if r["entity"] == "eia_coal_delivered:US:98"}
    put("q405", "mine_2024", M["2024"]); put("q405", "power_2024", D["2024"]); put("q405", "power_2025", D["2025"])
    put("q405", "mine_2015", M["2015"]); put("q405", "power_2015", D["2015"])
    # q406: LNG export capacity, baseload bcfd, by EIA's status; each train once
    L = collections.defaultdict(float); n = collections.Counter()
    for r in rows("eia_lng_liquefaction_projects"):
        st = r["status"] or "commissioning"
        L[st] += num(r["x_baseload_bcfd"]); n[st] += 1
    for st in ("operating", "commissioning", "under_construction", "planned"):
        put("q406", f"bcfd_{st}", L[st]); put("q406", f"n_{st}", n[st])
    # q407: crude oil received by rail from another PADD, every pair, each year
    R = collections.defaultdict(float)
    for r in rows("eia_padd_rail_barge_movements_monthly"):
        if r["variable"] == "rail_receipts" and "of Crude Oil" in r["node"]:
            R[r["ts_utc"][:4]] += float(r["value"])
    put("q407", "kbbl_2014", R["2014"]); put("q407", "kbbl_2025", R["2025"]); put("q407", "kbbl_max", max(R.values()))
    # q408: first purchase price, Texas and North Dakota, January to September means, 2026 against 2025
    F = {}
    for r in rows("eia_crude_first_purchase_prices"):
        F.setdefault(r["entity"], {})[r["ts_utc"][:7]] = float(r["value"])
    for st, e in (("TX", "eia:F003048__3"), ("ND", "eia:F002038__3")):
        for y in ("2025", "2026"):
            v = [F[e][f"{y}-{m:02d}"] for m in range(1, 10)]
            put("q408", f"usd_{st}_{y}_jan_sep", sum(v) / len(v))
    # q409: biodiesel and renewable diesel blended, every D code and category whose name says biodiesel or renewable diesel, 2015 and 2025
    B = collections.defaultdict(float)
    for r in rows("epa_rfs_fuel_annual"):
        c = r["x_fuel_category"]
        if r["variable"] == "batch_volume" and ("Biodiesel" in c or "Renewable Diesel" in c):
            k = "biodiesel" if "Biodiesel" in c else "renewable_diesel"
            B[(k, r["ts_utc"][:4])] += float(r["value"])
    for y in ("2015", "2025"):
        put("q409", f"gal_biodiesel_{y}", B[("biodiesel", y)]); put("q409", f"gal_renewable_diesel_{y}", B[("renewable_diesel", y)])
    # q410: the largest direct emitter, 2023, and the next
    E = sorted(((float(r["value"]), r["entity"]) for r in rows("epa_ghgrp_facility_emissions") if r["variable"] == "emissions_direct" and r["ts_utc"][:4] == "2023"), reverse=True)
    put("q410", "t_first_2023", E[0][0]); put("q410", "t_second_2023", E[1][0]); put("q410", "n_direct_2023", len(E))
    # q411: the reports held, by kind
    N = collections.Counter(r["event_type"] for r in rows("nrc_event_notifications"))
    put("q411", "n_reports", sum(N.values())); put("q411", "n_scram", N["reactor_scram"])
    # q412: projects in relicensing on 31 December 2025: pending, or a notice of intent submitted
    RL = [r for r in rows("ornl_hydropower_relicensing") if r["status"] in ("Pending Relicense", "Submitted NOI to Relicense")]
    put("q412", "n_in_relicensing", len(RL)); put("q412", "n_pending", sum(1 for r in RL if r["status"] == "Pending Relicense"))
    # q413: structures standing at each year's end (installed minus removed); the most, and at the newest
    inst = collections.Counter(); rem = collections.Counter()
    for r in rows("boem_offshore_platforms"):
        inst[int(r["x_install_date"][:4])] += 1
        if r["x_removal_date"]:
            rem[int(r["x_removal_date"][:4])] += 1
    st = {}; c = 0
    for y in range(min(inst), 2027):
        c += inst[y] - rem[y]; st[y] = c
    put("q413", "standing_max", max(st.values())); put("q413", "standing_2026", st[2026]); put("q413", "installed_2025", inst[2025]); put("q413", "removed_2025", rem[2025])
    # q414: electric utilities' total releases (forms in pounds; dioxins in grams left apart), 2015 and 2023
    T = collections.defaultdict(float); Fc = collections.defaultdict(set)
    for r in rows("epa_tri_energy_releases_annual"):
        if r["variable"] == "total_releases" and r["x_sector_code"] == "2211" and r["unit"] == "lb":
            T[r["ts_utc"][:4]] += float(r["value"]); Fc[r["ts_utc"][:4]].add(r["x_trifd"])
    for y in ("2015", "2023"):
        put("q414", f"lb_{y}", T[y]); put("q414", f"facilities_{y}", len(Fc[y]))
    # q415: PPA prices weighted by contract MW, by year signed, wind and solar
    W = collections.defaultdict(lambda: [0.0, 0.0, 0])
    for r in rows("lbnl_ppa_prices"):
        k = (r["x_technology"], r["event_date"][:4]); m = num(r["mw"])
        W[k][0] += float(r["price"]) * m; W[k][1] += m; W[k][2] += 1
    for t in ("wind", "solar"):
        for y in ("2015", "2021", "2024"):
            put("q415", f"usd_{t}_{y}", W[(t, y)][0] / W[(t, y)][1]); put("q415", f"n_{t}_{y}", W[(t, y)][2])
    # q416: the index of electric and gas utilities' output, and of all industry, September 2026 against September 2025
    G = {(r["entity"], r["ts_utc"][:7]): float(r["value"]) for r in rows("frb_utility_output_monthly") if r["variable"] == "production"}
    for k, e in (("utilities", "frb_g17:G2211A2"), ("all_industry", "frb_g17:B50001")):
        put("q416", f"change_{k}", (G[(e, "2026-09")] / G[(e, "2025-09")] - 1) * 100)
    # q417: the share of the fuel's energy turned into electricity (3.412 MMBtu a MWh over the heat rate), 2015 and 2025
    H = {(r["entity"].split(":")[1], r["ts_utc"][:4]): float(r["value"]) for r in rows("eia_heat_rates_annual")}
    for f_ in ("coal", "natural_gas", "nuclear"):
        for y in ("2015", "2025"):
            put("q417", f"pct_{f_}_{y}", 3.412142 / H[(f_, y)] * 100)
    # q418: Spain's solar photovoltaic over generation (renewable plus non-renewable, REE's two subtotals, not the parts), 2020 and 2025
    SP = collections.defaultdict(float)
    for r in rows("ree_spain_balance_monthly"):
        SP[(r["variable"], r["ts_utc"][:4])] += float(r["value"])
    for y in ("2020", "2025"):
        put("q418", f"pv_share_{y}", SP[("solar_photovoltaic", y)] / (SP[("renewable_generation", y)] + SP[("non_renewable_generation", y)]) * 100)
        put("q418", f"pv_mwh_{y}", SP[("solar_photovoltaic", y)])
    # q419: Brazil's national system (SIN): hydro over hydro, thermal, wind and solar, 2025 (UTC hours); the US's conventional hydro over all, 2025
    BR = collections.defaultdict(float)
    for r in rows("ons_brazil_balance_hourly"):
        if r["entity"] == "ons:SIN" and r["variable"] in ("hydro", "thermal", "wind", "solar") and r["ts_utc"][:4] == "2025":
            BR[r["variable"]] += float(r["value"])
    put("q419", "hydro_share_br_2025", BR["hydro"] / sum(BR.values()) * 100)
    US = collections.defaultdict(float)
    for r in rows("eia_state_generation_monthly"):
        if r["entity"] in ("eia:generation:US:HYC", "eia:generation:US:ALL") and r["ts_utc"][:4] == "2025" and r["variable"] == "net_generation":
            US[r["entity"]] += float(r["value"])
    put("q419", "hydro_share_us_2025", US["eia:generation:US:HYC"] / US["eia:generation:US:ALL"] * 100)
    # q420: energy CO2, all fuels, 2024 and 2005: the US, China, India, the EU-27
    C = {}
    for r in rows("eia_world_energy_co2_annual"):
        e = r["entity"].split(":")
        if e[2] == "4008" and r["variable"] == "emissions" and e[1] in ("USA", "CHN", "IND", "EU27"):
            C[(e[1], r["ts_utc"][:4])] = float(r["value"])
    for a in ("USA", "CHN", "IND", "EU27"):
        put("q420", f"t_{a}_2024", C[(a, "2024")]); put("q420", f"change_{a}_2005_2024", (C[(a, "2024")] / C[(a, "2005")] - 1) * 100)

    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersW.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            ok_ = e_ is not None and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_w.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
