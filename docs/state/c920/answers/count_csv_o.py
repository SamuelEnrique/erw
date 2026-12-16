"""Chain 920, Part O, route 2: recount the headline figures of q242 to q260 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersO.json).

Written separately from build_o.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Usage: python count_csv_o.py   Writes count_check_o.txt beside it; exit 1 if any figure differs.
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


def main():
    # ---------------- retail sales, customers, prices (EIA-861M)
    sal, cus, pri = {}, {}, {}
    for r in rows("eia_retail_sales_monthly"):
        p = r["entity"].split(":")
        if len(p) == 4 and r["value"] != "":
            (sal if p[1] == "retail_sales" else cus if p[1] == "customers" else {})[(p[2], p[3], r["ts_utc"][:7])] = float(r["value"])
    for r in rows("eia_retail_electricity_prices"):
        p = r["entity"].split(":")
        if r["value"] != "":
            pri[(p[2], p[3], r["ts_utc"][:7])] = float(r["value"])
    lme = max(int(k[2][5:]) for k in pri if k[0] == "US" and k[1] == "RES" and k[2][:4] == "2026")

    def usd(st, months):
        return sum(sal[(st, "RES", m)] * pri[(st, "RES", m)] for m in months)

    # ---------------- q242: homes' gas, January against July
    gas = {}
    for r in rows("eia_gas_consumption_state_monthly"):
        if r["entity"] == "eia_gas_consumption:VRS:NUS" and r["value"] != "":
            gas.setdefault(r["ts_utc"][:7], float(r["value"]))
    gcons = {}
    for r in rows("eia_gas_consumers_state_annual"):
        if r["variable"] == "residential_consumers" and r["value"] != "":
            gcons.setdefault((r["entity"].split(":")[1], r["ts_utc"][:4]), float(r["value"]))
    lyc = max(y for (c, y) in gcons if c == "NUS")
    rat = {y: gas[f"{y}-01"] / gas[f"{y}-07"] for y in range(2001, 2027) if f"{y}-01" in gas and f"{y}-07" in gas}
    y25 = sum(gas[f"2025-{m:02d}"] for m in range(1, 13))
    put("q242", "jan_2026", gas["2026-01"]); put("q242", "jul_2026", gas["2026-07"]); put("q242", "jan_over_jul_2026", rat[2026])
    put("q242", "ratio_max", max(rat.values())); put("q242", "ratio_max_year", max(rat, key=rat.get)); put("q242", "ratio_min", min(rat.values()))
    put("q242", "jan25_share_of_year", gas["2025-01"] / y25 * 100); put("q242", "jan26_mcf_home", gas["2026-01"] * 1000 / gcons[("NUS", lyc)])

    # ---------------- q243: homes with a gas account, 2024
    m24 = [f"2024-{m:02d}" for m in range(1, 13)]
    pct = {}
    for st in ["US"] + STATES:
        code = "NUS" if st == "US" else "S" + st
        if (code, "2024") in gcons and all((st, "RES", m) in cus for m in m24):
            pct[st] = gcons[(code, "2024")] / (sum(cus[(st, "RES", m)] for m in m24) / 12) * 100
    st3 = [s for s in pct if s != "US"]
    put("q243", "US_gas_pct", pct["US"]); put("q243", "UT_gas_pct", pct["UT"]); put("q243", "FL_gas_pct", pct["FL"])
    put("q243", "order", sorted(st3, key=lambda s: -pct[s])); put("q243", "under_half", [s for s in st3 if pct[s] < 50])

    # ---------------- q244: a home's use, January to the newest month
    mm = range(1, lme + 1)
    use, price = {}, {}
    for y in range(2001, 2027):
        ms = [f"{y}-{m:02d}" for m in mm]
        if all(("US", "RES", m) in sal and ("US", "RES", m) in cus and ("US", "RES", m) in pri and cus[("US", "RES", m)] > 0 for m in ms):
            use[y] = sum(sal[("US", "RES", m)] for m in ms) / (sum(cus[("US", "RES", m)] for m in ms) / len(ms))
            price[y] = usd("US", ms) / sum(sal[("US", "RES", m)] for m in ms) / 10
    put("q244", "use_2026", use[2026]); put("q244", "use_2025", use[2025]); put("q244", "use_pct_26_25", (use[2026] / use[2025] - 1) * 100)
    put("q244", "price_2026", price[2026]); put("q244", "price_2025", price[2025]); put("q244", "use_peak_year", max(use, key=use.get))
    dd = {}
    for r in rows("noaa_cpc_degree_days_daily"):
        if r["entity"] == "cpc_dd:conus" and r["value"] != "":
            dd.setdefault((r["variable"], r["ts_utc"][:10]), float(r["value"]))
    for v in ("hdd", "cdd"):
        s = {y: sum(x for (vv, d), x in dd.items() if vv == v and d[:4] == y and int(d[5:7]) <= lme) for y in ("2025", "2026")}
        put("q244", f"{v}_pct", (s["2026"] / s["2025"] - 1) * 100)

    # ---------------- q245: years the household price fell
    pr5 = {}
    for y in range(2001, 2026):
        ms = [f"{y}-{m:02d}" for m in range(1, 13)]
        if all(("US", "RES", m) in sal and ("US", "RES", m) in pri for m in ms):
            pr5[y] = usd("US", ms) / sum(sal[("US", "RES", m)] for m in ms) / 10
    ys = sorted(pr5)
    put("q245", "fell_861m", [y for y in ys[1:] if pr5[y] < pr5[y - 1]]); put("q245", "price_2025", pr5[2025]); put("q245", "price_2018", pr5[2018]); put("q245", "price_2017", pr5[2017])
    se = {}
    for r in rows("eia_seds_state_energy"):
        if r["value"] != "":
            p = r["entity"].split(":")
            se.setdefault((p[1], p[2], r["ts_utc"][:4]), float(r["value"]))
    sy = sorted(y for (c, s, y) in se if c == "ESRCD" and s == "US")
    put("q245", "fell_seds", [y for i, y in enumerate(sy[1:], 1) if se[("ESRCD", "US", y)] < se[("ESRCD", "US", sy[i - 1])]])
    held = []
    for st in STATES:
        pp_ = {}
        for y in range(2001, 2026):
            ms = [f"{y}-{m:02d}" for m in range(1, 13)]
            if all((st, "RES", m) in sal and (st, "RES", m) in pri for m in ms):
                pp_[y] = usd(st, ms) / sum(sal[(st, "RES", m)] for m in ms) / 10
        if sorted(pp_) != ys:
            continue
        held.append(st)
        fl = [y for y in ys[1:] if pp_[y] < pp_[y - 1]]
        if st in ("MI", "OR", "RI", "CA", "HI", "OH", "TX"):
            put("q245", f"{st}_fell", fl); put("q245", f"{st}_rises_to_2025", (ys[-1] - fl[-1]) if fl else ys[-1] - ys[0]); put("q245", f"{st}_price_2025", pp_[2025])
    put("q245", "states_held", len(held))
    ms9 = [f"2026-{m:02d}" for m in mm]
    put("q245", "p26_ytd", usd("US", ms9) / sum(sal[("US", "RES", m)] for m in ms9) / 10)

    # ---------------- q246: utilities (EIA-861)
    u = {}; meta = {}; years = set()
    for r in rows("eia861_utility_sales"):
        years.add(r["ts_utc"][:4])
    ly6 = max(years)
    EXCL = {"Retail Power Marketer", "Behind the Meter", "Community Choice Aggregator", "Wholesale Power Marketer"}
    pr_rows = {}
    for r in rows("eia861_utility_sales"):
        if r["ts_utc"][:4] != ly6 or r["variable"] not in ("residential_revenue", "residential_sales", "residential_customers") or r["value"] == "":
            continue
        if r["x_service_type"] != "Bundled" or r["x_ownership"] in EXCL:
            continue
        u.setdefault(r["entity"], {}).setdefault(r["variable"], float(r["value"])); meta.setdefault(r["entity"], r["x_state"])
    big = {e: v for e, v in u.items() if v.get("residential_customers", 0) >= 100000 and v.get("residential_sales", 0) > 0 and v.get("residential_revenue", 0) > 0 and meta[e] in STATES}
    cen = {e: v["residential_revenue"] / v["residential_sales"] for e, v in big.items()}
    o6 = sorted(cen, key=lambda e: -cen[e])
    put("q246", "n_utilities", len(big))
    for e in o6[:3] + o6[-3:]:
        put("q246", f"{e}_usd_mwh", cen[e])
    byst = {}
    for e in big:
        byst.setdefault(meta[e], []).append(cen[e] / 10)
    gaps = {s: max(v) - min(v) for s, v in byst.items() if len(v) >= 2}
    put("q246", "widest_state", max(gaps, key=gaps.get))

    # ---------------- q250: Puerto Rico's price
    pr = {e: v for e, v in u.items() if meta[e] == "PR" and v.get("residential_customers", 0) > 0}
    m25 = [f"{ly6}-{m:02d}" for m in range(1, 13)]
    put("q250", "pr_cents", sum(v["residential_revenue"] for v in pr.values()) / sum(v["residential_sales"] for v in pr.values()) / 10)
    put("q250", "us_cents", usd("US", m25) / sum(sal[("US", "RES", m)] for m in m25) / 10)

    # ---------------- q247 and q249: energy spending for each resident (EIA SEDS)
    pop = {}
    for r in rows("eia_seds_residential_annual"):
        p = r["entity"].split(":")
        if p[1] == "TPOPP" and r["value"] != "":
            pop.setdefault((p[2], r["ts_utc"][:4]), float(r["value"]))
    yrs7 = sorted(y for (c, s, y) in se if c == "TETCV" and s == "US" and ("US", y) in pop)
    pp = {y: se[("TETCV", "US", y)] / pop[("US", y)] for y in yrs7}
    ly7 = yrs7[-1]
    put("q247", f"usd_{ly7}", se[("TETCV", "US", ly7)]); put("q247", f"pp_{ly7}", pp[ly7]); put("q247", "pp_2001", pp["2001"])
    put("q247", "pp_pct_2001", (pp[ly7] / pp["2001"] - 1) * 100); put("q247", "peak_year", max(pp, key=pp.get)); put("q247", "peak_pp", max(pp.values()))
    ps = {s: se[("TETCV", s, ly7)] / pop[(s, ly7)] for s in STATES if ("TETCV", s, ly7) in se and (s, ly7) in pop}
    o9 = sorted(ps, key=lambda s: -ps[s])
    put("q249", "order", o9); put("q249", "US_pp", pp[ly7])
    for s in o9[:3] + o9[-3:]:
        put("q249", f"{s}_pp", ps[s])

    # ---------------- q248: gasoline
    gs = {}
    for r in rows("eia_product_supplied_monthly"):
        if r["entity"] == "eia_product_supplied:MGFUPUS2" and r["value"] != "":
            gs.setdefault(r["ts_utc"][:7], float(r["value"]))
    lm9 = max(int(m[5:]) for m in gs if m[:4] == "2026")
    kbd = {y: sum(gs[f"{y}-{m:02d}"] for m in range(1, lm9 + 1)) / lm9 for y in range(2017, 2027) if all(f"{y}-{m:02d}" in gs for m in range(1, lm9 + 1))}
    put("q248", "kbd_2026", kbd[2026]); put("q248", "kbd_2019", kbd[2019]); put("q248", "kbd_2020", kbd[2020]); put("q248", "pct_26_19", (kbd[2026] / kbd[2019] - 1) * 100); put("q248", "max_year", max(kbd, key=kbd.get))

    # ---------------- generation by state (EIA-923)
    gen = {}
    for r in rows("eia_state_generation_monthly"):
        if r["value"] == "":
            continue
        p = r["entity"].split(":")
        gen.setdefault((p[2], p[3], r["ts_utc"][:7]), float(r["value"]))
    lmg = max(int(k[2][5:]) for k in gen if k[0] == "US" and k[1] == "ALL" and k[2][:4] == "2026")

    def G(s, f, y):
        return sum(gen.get((s, f, f"{y}-{m:02d}"), 0.0) for m in range(1, lmg + 1))

    def has(s, f, y):
        return any((s, f, f"{y}-{m:02d}") in gen for m in range(1, lmg + 1))

    for f_ in ("PET", "NG", "COW"):
        put("q250", f"PR_{f_}_pct", G("PR", f_, 2026) / G("PR", "ALL", 2026) * 100)
    put("q250", "US_PET_pct", G("US", "PET", 2026) / G("US", "ALL", 2026) * 100)
    for y in (2016, 2026):
        put("q251", f"HI_PET_pct_{y}", G("HI", "PET", y) / G("HI", "ALL", y) * 100)
        put("q251", f"HI_PET_pct_with_roofs_{y}", G("HI", "PET", y) / (G("HI", "ALL", y) + G("HI", "DPV", y)) * 100)
        put("q251", f"HI_sun_pct_with_roofs_{y}", (G("HI", "SUN", y) + G("HI", "DPV", y)) / (G("HI", "ALL", y) + G("HI", "DPV", y)) * 100)
    put("q251", "US_PET_pct_2026", G("US", "PET", 2026) / G("US", "ALL", 2026) * 100); put("q251", "pet_mwh_pct", (G("HI", "PET", 2026) / G("HI", "PET", 2016) - 1) * 100)
    put("q251", "HI_COW_pct_2016", G("HI", "COW", 2016) / G("HI", "ALL", 2016) * 100)
    for y in range(2014, 2027):
        a2 = G("HI", "ALL", y) + G("HI", "DPV", y)
        put("q251", f"HI_oil_roof_{y}", G("HI", "PET", y) / a2 * 100); put("q251", f"HI_sun_roof_{y}", (G("HI", "SUN", y) + G("HI", "DPV", y)) / a2 * 100); put("q251", f"HI_coal_roof_{y}", G("HI", "COW", y) / a2 * 100)
    put("q251", "HI_last_coal_year", max(y for y in range(2014, 2027) if G("HI", "COW", y) > 0))
    nuc = {s: G(s, "NUC", 2026) / G(s, "ALL", 2026) * 100 for s in STATES if has(s, "ALL", 2026) and has(s, "NUC", 2026)}
    put("q252", "order", sorted(nuc, key=lambda s: -nuc[s])); put("q252", "n_states_nuclear", len(nuc)); put("q252", "US_NUC_pct", G("US", "NUC", 2026) / G("US", "ALL", 2026) * 100)
    put("q252", "NH_NUC_pct", nuc["NH"])
    for y in (2025, 2026):
        win = [s for s in STATES if G(s, "SUN", y) > G(s, "COW", y)]
        put("q253", f"n_{y}", len(win)); put("q253", f"sun_beats_coal_{y}", win)
        put("q253", f"n_roof_{y}", len([s for s in STATES if G(s, "SUN", y) + G(s, "DPV", y) > G(s, "COW", y)]))
        put("q253", f"n_with_coal_{y}", len([s for s in win if G(s, "COW", y) > 0]))
    put("q253", "us_sun_over_coal_2026", G("US", "SUN", 2026) / G("US", "COW", 2026))
    for y in (2010, 2026):
        none = sorted(s for s in STATES if G(s, "COW", y) == 0)
        put("q254", f"none_{y}", none); put("q254", f"n_none_{y}", len(none))
        put("q254", f"US_COW_pct_{y}", G("US", "COW", y) / G("US", "ALL", y) * 100)
        put("q254", f"under1pct_{y}", [s for s in STATES if 0 < G(s, "COW", y) and G(s, "COW", y) / G(s, "ALL", y) < 0.01])
    c26 = {s: G(s, "COW", 2026) for s in STATES}; c10 = {s: G(s, "COW", 2010) for s in STATES}
    o5 = sorted(STATES, key=lambda s: -c26[s])
    put("q255", "order_2026", o5[:10]); put("q255", "US_pct", (G("US", "COW", 2026) / G("US", "COW", 2010) - 1) * 100)
    put("q255", f"{o5[0]}_pct", (c26[o5[0]] / c10[o5[0]] - 1) * 100); put("q255", "top_share_2026", c26[o5[0]] / G("US", "COW", 2026) * 100)

    # ---------------- generators (EIA-860M)
    og = [r for r in rows("eia860m_operating_generators") if r["state"] in STATES]
    op = [r for r in og if r["eia_status"] == "OP"]
    cap = {}; grp = {}
    for r in op:
        cap[r["plant_id"]] = cap.get(r["plant_id"], 0) + float(r["capacity_mw"])
        k = (r["plant_id"], r["technology_group"]); grp[k] = grp.get(k, 0) + float(r["capacity_mw"])
    main_g = {}
    for (p, t), v in grp.items():   # most capacity; on a tie the kind that is not storage, then the first alphabetically
        k_ = (-round(v, 3), t == "storage", t)
        if p not in main_g or k_ < main_g[p][0]:
            main_g[p] = (k_, t)
    main_g = {p: kt[1] for p, kt in main_g.items()}
    top = max(cap, key=cap.get)
    put("q256", "p0_mw", cap[top])
    ly12 = "0"; g12 = {}
    for r in rows("eia923_plant_fuel_annual"):
        if r["variable"] == "net_generation" and r["entity"].endswith(":ALL:ALL") and r["value"] != "":
            y = r["ts_utc"][:4]; g12.setdefault((r["entity"], y), float(r["value"])); ly12 = max(ly12, y)
    best = max((v for (e, y), v in g12.items() if y == ly12))
    m12 = [f"{ly12}-{m:02d}" for m in range(1, 13)]
    home = sum(sal[("US", "RES", m)] for m in m12) / (sum(cus[("US", "RES", m)] for m in m12) / 12)
    put("q256", "g0_mwh", best); put("q256", "mwh_home", home); put("q256", "g0_homes", best / home)
    bcap = {}; bmwh = {}
    for r in op:
        if r["technology"] == "Batteries":
            bcap[r["plant_id"]] = bcap.get(r["plant_id"], 0) + float(r["capacity_mw"])
            if r["energy_capacity_mwh"] not in ("", None):
                bmwh[r["plant_id"]] = bmwh.get(r["plant_id"], 0) + float(r["energy_capacity_mwh"])
    b0 = max(bcap, key=bcap.get)
    put("q257", "b0_mw", bcap[b0]); put("q257", "b0_mwh", bmwh.get(b0)); put("q257", "all_b_mw", sum(bcap.values())); put("q257", "n_battery_plants", len(bcap))
    n_by = {}; mw_by = {}
    for p, t in main_g.items():
        n_by[t] = n_by.get(t, 0) + 1; mw_by[t] = mw_by.get(t, 0) + cap[p]
    put("q258", "n_plants", len(cap)); put("q258", "n_solar", n_by["solar"]); put("q258", "n_natural_gas", n_by["natural_gas"]); put("q258", "n_coal", n_by["coal"]); put("q258", "n_wind", n_by["wind"])
    put("q258", "pct_mw_solar", mw_by["solar"] / sum(cap.values()) * 100); put("q258", "pct_mw_natural_gas", mw_by["natural_gas"] / sum(cap.values()) * 100)
    lm11 = max(int(float(r["operating_month"])) for r in og if r["operating_year"] in ("2026", "2026.0"))
    add = {}
    for r in og:
        y = r["operating_year"][:4]
        if y in ("2025", "2026") and int(float(r["operating_month"])) <= lm11:
            add[(r["state"], y)] = add.get((r["state"], y), 0) + float(r["capacity_mw"]); add[("US", y)] = add.get(("US", y), 0) + float(r["capacity_mw"])
    t0 = max((s for (s, y) in add if y == "2026" and s != "US"), key=lambda s: add[(s, "2026")])
    put("q259", f"{t0}_2026", add[(t0, "2026")]); put("q259", "US_2026", add[("US", "2026")]); put("q259", f"{t0}_2025", add[(t0, "2025")]); put("q259", "ca_2026", add[("CA", "2026")])
    put("q259", "top_share", add[(t0, "2026")] / add[("US", "2026")] * 100)
    young = sum(float(r["capacity_mw"]) for r in op if int(r["operating_year"][:4]) >= 2021)
    old = sum(float(r["capacity_mw"]) for r in op if int(r["operating_year"][:4]) <= 1976)
    tot = sum(float(r["capacity_mw"]) for r in op)
    put("q260", "since2021", young); put("q260", "over50", old); put("q260", "total_mw", tot); put("q260", "since2021_pct", young / tot * 100)

    # compare
    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersO.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1[q]["figures"].get(k)
            n_ += 1
            if isinstance(v, (str, list)) or isinstance(e_, (str, list)) or v is None:
                ok = (str(e_) == str(v))
            else:
                ok = e_ is not None and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_o.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
