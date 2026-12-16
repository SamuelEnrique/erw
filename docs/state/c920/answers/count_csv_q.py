"""Chain 920, Part Q, route 2: recount the headline figures of q281 to q300 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersQ.json).

Written separately from build_q.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Dates are handled with the standard library's datetime.
Usage: python count_csv_q.py   Writes count_check_q.txt beside it; exit 1 if any figure differs.
"""
import csv, datetime as dt, json, os, sys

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


def med(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def mon(y):
    return [f"{y}-{m:02d}" for m in range(1, 13)]


def fl(x):
    return float(x) if x not in ("", None) else 0.0


def main():
    # ---------------- retail sales, customers, prices (EIA-861M); the price is USD/MWh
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
    m26 = [f"2026-{m:02d}" for m in range(1, lme + 1)]
    m20 = [f"2020-{m:02d}" for m in range(1, lme + 1)]

    # population, 1 July of the newest year: the sum of each state's counties
    pop = {}; py = max(r["ts_utc"][:4] for r in rows("census_county_population") if r["variable"] == "population_estimate")
    for r in rows("census_county_population"):
        if r["variable"] == "population_estimate" and r["ts_utc"][:4] == py and not r["entity"].startswith("census:county:72"):
            pop[r["geo"][3:]] = pop.get(r["geo"][3:], 0.0) + float(r["value"])

    # ---------------- the generator inventory (EIA-860M)
    op = list(rows("eia860m_operating_generators")); pl = list(rows("eia860m_planned_generators")); rt = list(rows("eia860m_retired_generators")); ra = list(rows("eia860m_retired_generators_all"))
    vint = op[0]["vintage"]
    mw = lambda L: sum(float(r["nameplate_mw"]) for r in L)
    dec = [r for r in op if r["planned_retirement_date"][:7] == "2026-12"]
    put("q281", "dec26_mw", mw(dec)); put("q281", "dec26_units", len(dec)); put("q281", "dec26_plants", len(set(r["plant_id"] for r in dec)))
    put("q281", "ret26_mw", mw([r for r in rt if r["retirement_date"][:4] == "2026"]))
    put("q281", "nov26_mw", mw([r for r in op if r["planned_retirement_date"][:7] == "2026-11"]))
    sh = {}
    for y in range(2012, 2026):
        x = [r for r in ra if r["retirement_date"][:4] == str(y)]
        d_ = mw([r for r in x if r["retirement_date"][5:7] == "12"]); t_ = mw(x)
        sh[y] = d_ / t_ * 100 if t_ else 0.0
        put("q281", f"dec_share_{y}", sh[y])
    put("q281", "dec_share_median", med(list(sh.values())))
    on = [r for r in op if r["operating_year"][:4] == "2026"]
    p26 = [r for r in pl if r["planned_operation_date"][:4] == "2026"]
    late = [r for r in p26 if r["planned_operation_date"][:7] <= vint]; left = [r for r in p26 if r["planned_operation_date"][:7] > vint]
    put("q282", "on_mw", mw(on)); put("q282", "on_units", len(on)); put("q282", "late_mw", mw(late)); put("q282", "late_units", len(late))
    put("q282", "left_mw", mw(left)); put("q282", "left_units", len(left)); put("q282", "left_uc_mw", mw([r for r in left if r["status"] == "under_construction"]))
    j27 = [r for r in pl if r["planned_operation_date"][:7] == "2027-01"]
    j26 = [r for r in op if r["operating_year"][:4] == "2026" and int(float(r["operating_month"])) == 1]
    put("q283", "j27_mw", mw(j27)); put("q283", "j27_units", len(j27)); put("q283", "j26_mw", mw(j26)); put("q283", "j26_units", len(j26))
    put("q283", "j27_uc_mw", mw([r for r in j27 if r["status"] == "under_construction"]))
    bt = [r for r in op if r["technology"] == "Batteries" and r["eia_status"] == "OP"]
    bs = {}
    for r in bt:
        bs[r["state"]] = bs.get(r["state"], 0.0) + float(r["nameplate_mw"])
    for s_ in ("AZ", "NM", "NV", "TX", "CA"):
        put("q285", f"mw_{s_}", bs[s_]); put("q285", f"pop_{s_}", pop[s_]); put("q285", f"mw_per_m_{s_}", bs[s_] / pop[s_])
    put("q285", "us_mw", sum(bs.values())); put("q285", "us_pop", sum(pop.values())); put("q285", "us_w_pp", sum(bs.values()) * 1e6 / sum(pop.values()))
    put("q285", "n_states_with", len([s_ for s_ in bs if s_ in pop]))

    # ---------------- q284: EIA's capacity factors
    cf = {}
    for r in rows("eia_capacity_factors_annual"):
        if r["variable"] == "capacity_factor":
            cf[(r["entity"].split(":", 1)[1], r["ts_utc"][:4])] = float(r["value"])
    ly = max(y for k, y in cf)
    for k in ("nuclear:all", "natural_gas:combined_cycle", "coal:all", "wind:all", "solar:photovoltaic", "natural_gas:gas_turbine", "hydroelectric:all"):
        put("q284", f"cf_{k.replace(':', '_')}_{ly}", cf[(k, ly)])

    # ---------------- q286: homes' accounts
    for st in ("US", "ID", "DC", "UT", "TX", "FL", "AK"):
        a0 = sum(cus[(st, "RES", m)] for m in m20) / len(m20); a1 = sum(cus[(st, "RES", m)] for m in m26) / len(m26)
        put("q286", f"grow_{st}", (a1 / a0 - 1) * 100); put("q286", f"add_{st}", a1 - a0)

    # ---------------- q287 to q289: EIA-861, 2025, residential
    U = {}
    for r in rows("eia861_utility_sales"):
        if r["ts_utc"][:4] == "2025" and r["variable"].startswith("residential_") and r["value"] != "":
            U.setdefault(r["entity"], {"u": r["x_utility_number"], "st": r["x_state"], "part": r["x_part"], "svc": r["x_service_type"], "own": r["x_ownership"]})[r["variable"]] = float(r["value"])
    homes = {}
    for e in U.values():
        if e["svc"] in ("Bundled", "Delivery") and e["own"] != "Retail Power Marketer" and "residential_customers" in e:
            homes[e["u"]] = homes.get(e["u"], 0.0) + e["residential_customers"]
    ush = sum(cus[("US", "RES", m)] for m in mon(2025)) / 12
    top = sorted(homes, key=lambda u: -homes[u])
    for u in top[:3]:
        put("q287", f"homes_{u}", homes[u]); put("q287", f"share_{u}", homes[u] / ush)
    put("q287", "us_homes", ush); put("q287", "top10_share", sum(homes[u] for u in top[:10]) / ush * 100); put("q287", "n_utilities", len(homes))
    en = [e for e in U.values() if e["svc"] == "Energy" and "residential_customers" in e]
    put("q288", "rpm_homes", sum(e["residential_customers"] for e in en if e["own"] == "Retail Power Marketer"))
    put("q288", "cca_homes", sum(e["residential_customers"] for e in en if e["own"] == "Community Choice Aggregator"))
    put("q288", "rep_homes", sum(e["residential_customers"] for e in U.values() if e["svc"] == "Bundled" and e["own"] == "Retail Power Marketer" and "residential_customers" in e))
    full = lambda e: "residential_sales" in e and "residential_revenue" in e
    num_c = num_u = den = 0.0; more = 0; n_ = 0
    for st in sorted(set(e["st"] for e in en if e["own"] == "Retail Power Marketer")):
        E = [e for e in en if e["st"] == st and e["own"] == "Retail Power Marketer" and full(e)]
        D = [e for e in U.values() if e["st"] == st and e["svc"] == "Delivery" and full(e)]
        B = [e for e in U.values() if e["st"] == st and e["svc"] == "Bundled" and e["own"] == "Investor Owned" and e["part"] == "A" and full(e)]
        es, ds, bs_ = (sum(e["residential_sales"] for e in L) for L in (E, D, B))
        if es <= 0 or ds <= 0 or bs_ <= 0:
            continue
        ch = (sum(e["residential_revenue"] for e in E) / es + sum(e["residential_revenue"] for e in D) / ds) / 10; ut = sum(e["residential_revenue"] for e in B) / bs_ / 10
        n_ += 1; more += ch > ut; num_c += es * ch; num_u += es * ut; den += es
    put("q288", "choice_cents_w", num_c / den); put("q288", "utility_cents_w", num_u / den)
    R2["q288"]["n_compared"] = n_; R2["q288"]["n_more"] = more
    bb = [e for e in U.values() if e["svc"] == "Bundled" and e["part"] == "A" and full(e) and e["residential_sales"] > 0]
    OWN = {"Investor Owned": "iou", "Cooperative": "coop", "Municipal": "muni"}
    for o, k in OWN.items():
        L = [e for e in bb if e["own"] == o]
        put("q289", f"usd_mwh_{k}", sum(e["residential_revenue"] for e in L) / sum(e["residential_sales"] for e in L))
    both = [s_ for s_ in STATES if any(e["st"] == s_ and e["own"] == "Investor Owned" for e in bb) and any(e["st"] == s_ and e["own"] == "Cooperative" for e in bb)]
    pr = lambda s_, o: sum(e["residential_revenue"] for e in bb if e["st"] == s_ and e["own"] == o) / sum(e["residential_sales"] for e in bb if e["st"] == s_ and e["own"] == o)
    put("q289", "n_both", len(both)); put("q289", "n_coop_cheaper", sum(1 for s_ in both if pr(s_, "Cooperative") < pr(s_, "Investor Owned")))

    # ---------------- q290: January 2026's gas and electricity bills
    gp, gv, gn = {}, {}, {}
    for r in rows("eia_gas_prices_state_monthly"):
        if r["entity"].startswith("eia_gas_price:PRS:") and r["ts_utc"][:7] == "2026-01" and r["value"] != "":
            gp[r["entity"].split(":")[2]] = float(r["value"])
    for r in rows("eia_gas_consumption_state_monthly"):
        if r["entity"].startswith("eia_gas_consumption:VRS:") and r["ts_utc"][:7] == "2026-01" and r["value"] != "":
            gv[r["entity"].split(":")[2]] = float(r["value"])
    ny = max(r["ts_utc"][:4] for r in rows("eia_gas_consumers_state_annual") if r["variable"] == "residential_consumers")
    for r in rows("eia_gas_consumers_state_annual"):
        if r["variable"] == "residential_consumers" and r["ts_utc"][:4] == ny and r["value"] != "":
            gn[r["entity"].split(":")[1]] = float(r["value"])
    gb, eb = {}, {}
    for st in STATES + ["US"]:
        a = "NUS" if st == "US" else "S" + st; k = (st, "RES", "2026-01")
        if a in gp and a in gv and a in gn and k in sal and k in cus and k in pri:
            gb[st] = gv[a] * 1000 * gp[a] / gn[a]; eb[st] = sal[k] / cus[k] * pri[k]
    put("q290", "gas_bill_US", gb["US"]); put("q290", "el_bill_US", eb["US"]); put("q290", "gas_bill_MA", gb["MA"]); put("q290", "el_bill_MA", eb["MA"])
    put("q290", "n_gas_more", sum(1 for s_ in gb if s_ != "US" and gb[s_] > eb[s_])); put("q290", "states", len(gb) - 1)
    put("q290", "gas_homes_share_pct", gn["NUS"] / cus[("US", "RES", "2026-01")] * 100); put("q290", "gap_US", gb["US"] - eb["US"])

    # ---------------- q291: homes' sales a year
    yt = {y: sum(sal[("US", "RES", m)] for m in mon(y)) for y in range(2001, 2026)}
    fell = [y for y in range(2002, 2026) if yt[y] < yt[y - 1]]
    put("q291", "years_fell", ",".join(map(str, fell))); put("q291", "n_fell", len(fell)); put("q291", "mwh_2025", yt[2025]); put("q291", "chg_2023", (yt[2023] / yt[2022] - 1) * 100)
    put("q291", "chg_2026p", (sum(sal[("US", "RES", m)] for m in m26) / sum(sal[("US", "RES", f"2025-{m[5:]}")] for m in m26) - 1) * 100)

    # ---------------- q292: weekly crude stocks
    W = {}
    for r in rows("eia_petroleum_stocks_weekly"):
        if r["entity"] in ("eia:WCESTUS1", "eia:WCSSTUS1", "eia:WCRSTUS1") and r["value"] != "":
            W.setdefault(r["ts_utc"], {})[r["entity"]] = float(r["value"])
    wk = sorted(t for t in W if len(W[t]) == 3)
    lw = wk[-1]; above = [t for t in wk if W[t]["eia:WCSSTUS1"] > W[t]["eia:WCESTUS1"]]
    put("q292", "com_last", W[lw]["eia:WCESTUS1"]); put("q292", "spr_last", W[lw]["eia:WCSSTUS1"]); put("q292", "tot_last", W[lw]["eia:WCRSTUS1"])
    put("q292", "com_over_spr", W[lw]["eia:WCESTUS1"] / W[lw]["eia:WCSSTUS1"]); put("q292", "last_week_spr_above", above[-1][:10]); put("q292", "weeks_spr_above", len(above)); put("q292", "weeks", len(wk))

    # ---------------- q293: regional gasoline
    RG = {"West_Coast": "eia:EMM_EPMR_PTE_R50_DPG", "Gulf_Coast": "eia:EMM_EPMR_PTE_R30_DPG", "California": "eia:EMM_EPMR_PTE_SCA_DPG", "US": "eia:EMM_EPMR_PTE_NUS_DPG"}
    pv = {}
    for r in rows("eia_regional_retail_fuel_prices"):
        for k, e in RG.items():
            if r["entity"] == e and r["ts_utc"][:4] in ("2025", "2026") and r["value"] != "":
                pv.setdefault((k, r["ts_utc"][:4]), {})[r["ts_utc"]] = float(r["value"])
    for (k, y), d_ in pv.items():
        put("q293", f"{k}_{y}", sum(d_.values()) / len(d_))
    for y in ("2025", "2026"):
        put("q293", f"gap_{y}", R2["q293"][f"West_Coast_{y}"] - R2["q293"][f"Gulf_Coast_{y}"])

    # ---------------- q294: marketed gas production
    gq = {}
    for r in rows("eia_gas_production_state_monthly"):
        if r["variable"] == "marketed_production" and r["ts_utc"][:4] == "2026" and r["value"] != "":
            gq.setdefault(r["entity"].split(":")[1], {})[r["ts_utc"][:7]] = float(r["value"])
    lmq = max(int(m[5:]) for m in gq["NUS"])
    for a in ("STX", "SPA", "SNM", "NUS"):
        assert len(gq[a]) == lmq, a
        put("q294", f"mmcf_{a}", sum(gq[a].values()))
    for a in ("STX", "SPA", "SNM"):
        put("q294", f"sh_{a}", R2["q294"][f"mmcf_{a}"] / R2["q294"]["mmcf_NUS"])

    # ---------------- q295 and q296: net generation by state
    G = {}
    for r in rows("eia_state_generation_monthly"):
        p = r["entity"].split(":")
        if p[3] in ("HYC", "ALL") and r["value"] != "":
            G.setdefault((p[2], p[3]), {})[r["ts_utc"][:7]] = float(r["value"])
    hy = G[("US", "HYC")]
    yrs = [y for y in range(2001, 2026) if all(m in hy for m in mon(y))]
    av = {m: sum(hy[f"{y}-{m:02d}"] for y in yrs) / len(yrs) for m in range(1, 13)}
    put("q295", "avg_05", av[5]); put("q295", "avg_10", av[10]); put("q295", "avg_06", av[6])
    put("q295", "month_most", ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"][max(av, key=av.get) - 1])
    for st in ("TX", "US", "CA", "FL"):
        put("q296", f"g2025_{st}", sum(G[(st, "ALL")][m] for m in mon(2025)))
    put("q296", "sh2025_TX", R2["q296"]["g2025_TX"] / R2["q296"]["g2025_US"]); put("q296", "sh2025_CA", R2["q296"]["g2025_CA"] / R2["q296"]["g2025_US"])
    m26g = [m for m in m26 if m in G[("US", "ALL")]]
    put("q296", "sh2026_TX", sum(G[("TX", "ALL")][m] for m in m26g) / sum(G[("US", "ALL")][m] for m in m26g))
    put("q296", "popsh_TX", pop["TX"] / sum(pop.values()))

    # ---------------- q297: business against home, 2025
    w = lambda st, sec: sum(sal[(st, sec, m)] * pri[(st, sec, m)] for m in mon(2025)) / sum(sal[(st, sec, m)] for m in mon(2025)) / 10
    ok = [st for st in STATES if all((st, sec, m) in sal and (st, sec, m) in pri for sec in ("RES", "COM") for m in mon(2025))]
    put("q297", "n_com_more", sum(1 for st in ok if w(st, "COM") > w(st, "RES"))); put("q297", "n_states", len(ok))
    for sec in ("RES", "COM"):
        put("q297", f"mwh_acct_{sec}_US", sum(sal[("US", sec, m)] for m in mon(2025)) / (sum(cus[("US", sec, m)] for m in mon(2025)) / 12))
    put("q297", "use_com_over_res", R2["q297"]["mwh_acct_COM_US"] / R2["q297"]["mwh_acct_RES_US"])
    put("q297", "cents_RES_US", w("US", "RES")); put("q297", "cents_COM_US", w("US", "COM")); put("q297", "cents_COM_MA", w("MA", "COM")); put("q297", "cents_RES_MA", w("MA", "RES"))

    # ---------------- q298: CO2 of a home's electricity
    rate = {}
    for r in rows("eia_power_co2_state_annual"):
        p = r["entity"].split(":")
        if r["variable"] == "co2_rate" and p[2] == "ALL" and r["value"] != "":
            rate[(p[1], r["ts_utc"][:4])] = float(r["value"])
    cy = max(y for s_, y in rate)
    for st in ("US", "WV", "KY", "VT", "NH", "CA"):
        use = sum(sal[(st, "RES", m)] for m in mon(int(cy))) / (sum(cus[(st, "RES", m)] for m in mon(int(cy))) / 12)
        put("q298", f"t_home_{st}", rate[(st, cy)] * use / 1000)

    # ---------------- q299 and q300: the lower 48's days
    D = {}
    for r in rows("eia930_daily_demand"):
        if r["entity"] == "eia930:US48" and r["variable"] == "demand_mwh" and r["value"] != "":
            D.setdefault(r["ts_utc"][:10], float(r["value"]))
    for y in (2025, 2026):
        put("q299", f"max_{y}", max(v for d, v in D.items() if d[:4] == str(y)))
    put("q299", "day_2026", max((d for d in D if d[:4] == "2026"), key=D.get))
    put("q299", "prev_record", max(v for d, v in D.items() if d[:4] < "2026"))
    vs_n, vs_o = [], []
    for y in range(2019, 2027):
        d1 = dt.date(y, 1, 2)
        while d1.weekday() >= 5:
            d1 += dt.timedelta(days=1)
        mons = [dt.date(y, 1, d) for d in range(1, 32) if dt.date(y, 1, d).weekday() == 0]
        ow = [dt.date(y, 1, d).isoformat() for d in range(8, 32) if dt.date(y, 1, d).weekday() < 5 and dt.date(y, 1, d) != mons[2]]
        o = sum(D[d] for d in ow) / len(ow)
        a = (D[d1.isoformat()] / D[f"{y}-01-01"] - 1) * 100; b = (D[d1.isoformat()] / o - 1) * 100
        vs_n.append(a); vs_o.append(b)
        if y == 2026:
            put("q300", "fw_vs_nyd_2026", a); put("q300", "fw_vs_ow_2026", b); put("q300", "fw_2026", D[d1.isoformat()])
    put("q300", "median_fw_vs_nyd", med(vs_n)); put("q300", "median_fw_vs_ow", med(vs_o))

    # compare
    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersQ.json"), encoding="utf-8"))["answers"]}
    r1["q288"]["figures"]["n_compared"] = len(r1["q288"]["figures"]["states_compared"].split(","))
    r1["q288"]["figures"]["n_more"] = len([s_ for s_ in r1["q288"]["figures"]["states_more"].split(",") if s_])
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1[q]["figures"].get(k)
            n_ += 1
            if isinstance(v, (str, list)) or isinstance(e_, (str, list)) or v is None:
                ok_ = (str(e_)[:10] == str(v)[:10]) if k.startswith(("day_", "last_week")) else (str(e_) == str(v))
            else:
                ok_ = e_ is not None and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_q.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
