"""Chain 920, Part R, route 2: recount the headline figures of q301 to q320 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersR.json).

Written separately from build_r.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Eastern and Central days are taken as UTC minus 5 and 6 hours, which holds in the winter weeks and year boundaries used here.
Usage: python count_csv_r.py   Writes count_check_r.txt beside it; exit 1 if any figure differs.
"""
import csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
STATES = sorted("AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA RI SC SD TN TX UT VA VT WA WI WV WY".split())
NE6 = ["CT", "MA", "ME", "NH", "RI", "VT"]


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


def shift_day(ts, hours):
    """The local day of a UTC hour, for a fixed offset of minus `hours`."""
    import datetime as dt
    t = dt.datetime.strptime(ts[:13], "%Y-%m-%dT%H") - dt.timedelta(hours=hours)
    return t.strftime("%Y-%m-%d")


def main():
    # ---------------- retail sales and accounts (EIA-861M)
    sal, cus = {}, {}
    for r in rows("eia_retail_sales_monthly"):
        p = r["entity"].split(":")
        if len(p) == 4 and r["value"] != "":
            if p[1] == "retail_sales":
                sal.setdefault((p[2], p[3], r["ts_utc"][:7]), float(r["value"]))
            elif p[1] == "customers":
                cus.setdefault((p[2], p[3], r["ts_utc"][:7]), float(r["value"]))

    # ---------------- q301, q303: daily demand of the lower 48
    D = {}
    for r in rows("eia930_daily_demand"):
        if r["entity"] == "eia930:US48" and r["variable"] == "demand_mwh":
            D.setdefault(r["ts_utc"][:10], float(r["value"]))
    pc = []
    for y in range(2019, 2026):
        wj = [f"{y}-06-{k:02d}" for k in range(15, 22)]; wd = [f"{y}-12-{k:02d}" for k in range(15, 22)]
        if not all(d in D for d in wj + wd):
            continue
        a = sum(D[d] for d in wj) / 7; b = sum(D[d] for d in wd) / 7
        pc.append((b / a - 1) * 100)
        if y == 2025:
            put("q301", "wj_2025", a); put("q301", "wd_2025", b); put("q301", "w_pct_2025", (b / a - 1) * 100)
            put("q301", "j_2025", D["2025-06-21"]); put("q301", "d_2025", D["2025-12-21"])
    put("q301", "n_years_dec_week_less", sum(1 for x in pc if x < 0)); put("q301", "median_w_pct", med(pc))
    for y in ("2025", "2026"):
        v = [D[d] for d in sorted(D) if d[:4] == y]
        mx = max(v)
        put("q303", f"max_{y}", mx); put("q303", f"days_{y}", len(v)); put("q303", f"hi_days_{y}", sum(1 for x in v if x >= 0.9 * mx))
        put("q303", f"mean_share_{y}", sum(v) / len(v) / mx * 100)
    put("q303", "max_day_2026", max((d for d in D if d[:4] == "2026"), key=D.get))

    # ---------------- q302, q304: degree days
    hdd, cdd = {}, {}
    for r in rows("noaa_cpc_degree_days_daily"):
        if r["entity"] == "cpc_dd:conus":
            (hdd if r["variable"] == "hdd" else cdd).setdefault(r["ts_utc"][:10], float(r["value"]))
    win = {d: v for d, v in hdd.items() if "2025-12-01" <= d <= "2026-02-28"}
    top = max(win.values())
    cold = sorted(d for d, v in win.items() if v >= top - 1)
    import datetime as dt
    f0 = dt.date.fromisoformat(cold[0])
    before = [(f0 - dt.timedelta(days=k)).isoformat() for k in range(7, 0, -1)]
    put("q302", "cold_days", ",".join(cold)); put("q302", "hdd_cold", sum(hdd[d] for d in cold) / len(cold))
    for y in ("2024", "2025", "2026"):
        s = [cdd[d] for d in cdd if f"{y}-06-01" <= d <= f"{y}-08-31"]
        if len(s) == 92:
            put("q304", f"summer_{y}", sum(s))
    put("q304", "summer_pct_2026_2025", (R2["q304"]["summer_2026"] / R2["q304"]["summer_2025"] - 1) * 100)

    # ---------------- q302 and q312: the hourly generation by source
    days = set(before + cold)
    seen = set(); cnt = {}; sm = {}; tex = {}
    for r in rows("eia930_region_fuel_hourly"):
        ts = r["ts_utc"]
        if "2026-01-17T05" <= ts[:13] < "2026-01-28T05":
            k = (r["entity"], r["variable"], ts)
            if k not in seen:
                seen.add(k)
                d = shift_day(ts, 5)
                if d in days:
                    cnt[(r["entity"], d)] = cnt.get((r["entity"], d), 0) + 1
                    sm[(r["entity"], r["variable"], d)] = sm.get((r["entity"], r["variable"], d), 0.0) + fl(r["value"])
        if r["entity"] == "eia930:TEX" and r["variable"] in ("net_generation_storage_mw", "net_generation_coal_mw") and ts >= "2025-01-01T06:00:00Z":
            tex.setdefault((r["variable"], ts), r["value"])
    fuels = sorted(set(k[1] for k in sm))
    regs = sorted(set(k[0] for k in cnt))
    keep = [e for e in regs if all(cnt.get((e, d), 0) == 24 * len(fuels) for d in days)]
    put("q302", "regions_kept", ",".join(keep))
    tb = tc = 0.0
    for v in fuels:
        fu = v.replace("net_generation_", "").replace("_mw", "")
        b = sum(sm.get((e, v, d), 0.0) for e in keep for d in before) / len(before)
        c = sum(sm.get((e, v, d), 0.0) for e in keep for d in cold) / len(cold)
        tb += b; tc += c
        put("q302", f"{fu}_b_day", b); put("q302", f"{fu}_c_day", c); put("q302", f"{fu}_chg_day", c - b)
    put("q302", "all_pct", (tc / tb - 1) * 100)
    for y in (2025, 2026):
        lo, hi = f"{y}-01-01T06:00:00Z", f"{y + 1}-01-01T06:00:00Z"
        hrs = [ts for (v, ts) in tex if v == "net_generation_storage_mw" and lo <= ts < hi and tex[(v, ts)] != "" and tex.get(("net_generation_coal_mw", ts), "") != ""]
        st = [float(tex[("net_generation_storage_mw", t)]) for t in hrs]; co = [float(tex[("net_generation_coal_mw", t)]) for t in hrs]
        put("q312", f"hours_{y}", len(hrs)); put("q312", f"win_{y}", sum(1 for a, b in zip(st, co) if a > b))
        put("q312", f"coal_mean_{y}", sum(co) / len(co)); put("q312", f"st_max_{y}", max(st))

    # ---------------- q305, q320: monthly generation by state
    sg = {}
    for r in rows("eia_state_generation_monthly"):
        p = r["entity"].split(":")
        sg.setdefault((p[2], p[3], r["ts_utc"][:7]), fl(r["value"]))
    mons = sorted(m for m in set(k[2] for k in sg) if m >= "2024-01" and all((s, "ALL", m) in sg for s in NE6))
    sh = {}
    for m in mons:
        a = sum(sg[(s, "ALL", m)] for s in NE6)
        pet = [sg[(s, "PET", m)] for s in NE6 if (s, "PET", m) in sg]
        if pet:
            sh[m] = sum(pet) / a * 100
        if m == "2026-01":
            put("q305", "pet_2026-01", sum(pet)); put("q305", "pet_share_2026-01", sh[m])
            put("q305", "ng_share_2026-01", sum(sg[(s, "NG", m)] for s in NE6 if (s, "NG", m) in sg) / a * 100)
    put("q305", "median_share_2025", med([v for m, v in sh.items() if m[:4] == "2025"]))
    put("q305", "max_month", max(sh, key=sh.get))
    shr = {}
    for s in STATES + ["US"]:
        if all((s, "DPV", m) in sg for m in mon(2025)) and all((s, "RES", m) in sal for m in mon(2025)):
            d = sum(sg[(s, "DPV", m)] for m in mon(2025)); h = sum(sal[(s, "RES", m)] for m in mon(2025))
            shr[s] = d / h * 100
            if s == "US":
                put("q320", "dpv_US", d)
    put("q320", "share_US", shr["US"]); put("q320", "n_over_10", sum(1 for s, v in shr.items() if s != "US" and v >= 10))
    put("q320", "rank", ",".join(sorted([s for s in shr if s != "US"], key=lambda s: -shr[s])))

    # ---------------- q306 to q308: gas consumers, consumption, prices
    gn = {}
    for r in rows("eia_gas_consumers_state_annual"):
        if r["variable"] == "residential_consumers" and r["value"] != "":
            a = r["entity"].split(":")[1]
            gn.setdefault(("US" if a == "NUS" else a[1:], r["ts_utc"][:4]), float(r["value"]))
    ny = max(y for (s, y) in gn); y0 = str(int(ny) - 10)
    put("q306", f"us_{ny}", gn[("US", ny)]); put("q306", "us_pct_10y", (gn[("US", ny)] / gn[("US", y0)] - 1) * 100)
    put("q306", "us_pct_1y", (gn[("US", ny)] / gn[("US", str(int(ny) - 1))] - 1) * 100)
    pct = {s: (gn[(s, ny)] / gn[(s, y0)] - 1) * 100 for s in STATES if (s, ny) in gn and (s, y0) in gn}
    put("q306", "n_fell", sum(1 for v in pct.values() if v < 0)); put("q306", "states_fell", ",".join(sorted([s for s in pct if pct[s] < 0], key=pct.get)))
    gc, gp = {}, {}
    for r in rows("eia_gas_consumption_state_monthly"):
        a = r["entity"].split(":")[2]
        if r["value"] != "":
            gc.setdefault((r["variable"], "US" if a == "NUS" else a[1:], r["ts_utc"][:7]), float(r["value"]))
    for r in rows("eia_gas_prices_state_monthly"):
        a = r["entity"].split(":")[2]
        if r["value"] != "":
            gp.setdefault((r["variable"], "US" if a == "NUS" else a[1:], r["ts_utc"][:7]), float(r["value"]))
    per = {}
    for s in STATES + ["US"]:
        v = [gc.get(("consumption_residential", s, m)) for m in mon(ny)]
        if None not in v and (s, ny) in gn:
            per[s] = sum(v) * 1000 / gn[(s, ny)]
    put("q307", "mcf_per_US", per["US"]); put("q307", "rank", ",".join(sorted([s for s in per if s != "US"], key=lambda s: -per[s])))
    w = {}
    for s in STATES + ["US"]:
        ok = all(("price_" + sec, s, m) in gp and ("consumption_" + sec, s, m) in gc for sec in ("residential", "commercial") for m in mon(2025))
        if ok:
            for sec in ("residential", "commercial"):
                w[(s, sec)] = sum(gp[("price_" + sec, s, m)] * gc[("consumption_" + sec, s, m)] for m in mon(2025)) / sum(gc[("consumption_" + sec, s, m)] for m in mon(2025))
    st8 = sorted(set(s for (s, sec) in w if s != "US"))
    put("q308", "n_states", len(st8)); put("q308", "n_business_less", sum(1 for s in st8 if w[(s, "commercial")] < w[(s, "residential")]))
    put("q308", "us_gap_pct", (w[("US", "commercial")] / w[("US", "residential")] - 1) * 100)

    # ---------------- q309: co-op and investor-owned homes (EIA-861, 2025)
    U = {}
    for r in rows("eia861_utility_sales"):
        if r["ts_utc"][:4] == "2025" and r["variable"] in ("residential_sales", "residential_revenue", "residential_customers") and r["value"] != "":
            k = (r["entity"], r["node"], r["x_utility_number"], r["x_state"], r["x_part"], r["x_service_type"], r["x_ownership"])
            U.setdefault(k, {}).setdefault(r["variable"], float(r["value"]))
    OWN = {"Investor Owned": "iou", "Cooperative": "coop"}
    T = {}
    for k, v in U.items():
        if k[5] == "Bundled" and k[4] == "A" and k[6] in OWN and len(v) == 3 and v["residential_sales"] > 0 and v["residential_customers"] > 0:
            for sfx in ("", "_" + k[3]):
                t = T.setdefault(OWN[k[6]] + sfx, [0.0, 0.0, 0.0])
                t[0] += v["residential_sales"]; t[1] += v["residential_revenue"]; t[2] += v["residential_customers"]
    for o in ("coop", "iou"):
        put("q309", f"usd_mwh_{o}", T[o][1] / T[o][0]); put("q309", f"bill_month_{o}", T[o][1] / T[o][2] / 12); put("q309", f"mwh_cust_{o}", T[o][0] / T[o][2])
    both = [s for s in STATES if "coop_" + s in T and "iou_" + s in T]
    cheap = [s for s in both if T["coop_" + s][1] / T["coop_" + s][0] < T["iou_" + s][1] / T["iou_" + s][0]]
    big = [s for s in both if T["coop_" + s][1] / T["coop_" + s][2] > T["iou_" + s][1] / T["iou_" + s][2]]
    put("q309", "n_both", len(both)); put("q309", "n_coop_cheaper_kwh", len(cheap)); put("q309", "n_coop_bigger_bill", len(big)); put("q309", "n_cheaper_and_bigger", len([s for s in cheap if s in big]))

    # ---------------- q310: gas units (EIA-860M)
    op = list(rows("eia860m_operating_generators")); pl = list(rows("eia860m_planned_generators"))
    on = [r for r in op if r["energy_source"] == "NG" and r["operating_year"] != "" and 2021 <= int(float(r["operating_year"])) <= 2026]
    pn = [r for r in pl if r["energy_source"] == "NG" and r["planned_operation_date"][:4] in ("2027", "2028", "2029", "2030")]
    put("q310", "on_2021_2026", sum(float(r["nameplate_mw"]) for r in on)); put("q310", "pl_2027_2030", sum(float(r["nameplate_mw"]) for r in pn))
    put("q310", "uc_2027_2030", sum(float(r["nameplate_mw"]) for r in pn if r["status"] == "under_construction"))

    # ---------------- q311: CO2 by state
    co = {}
    for r in rows("eia_power_co2_state_annual"):
        if r["variable"] == "co2" and r["entity"].endswith(":ALL") and r["value"] != "":
            co.setdefault((r["entity"].split(":")[1], r["ts_utc"][:4]), float(r["value"]))
    yl = max(y for s, y in co)
    put("q311", "pct_US", (co[("US", yl)] / co[("US", "2010")] - 1) * 100); put("q311", "chg_US", co[("US", yl)] - co[("US", "2010")])
    p3 = {s: (co[(s, yl)] / co[(s, "2010")] - 1) * 100 for s in STATES if (s, yl) in co and (s, "2010") in co}
    put("q311", "n_up", sum(1 for v in p3.values() if v > 0)); put("q311", "rank_pct", ",".join(sorted(p3, key=p3.get)))

    # ---------------- q313, q318: retail sales by sector
    tra = {s: sum(sal[(s, "TRA", m)] for m in mon(2025)) for s in STATES + ["US"] if all((s, "TRA", m) in sal for m in mon(2025))}
    put("q313", "tra_US", tra["US"]); put("q313", "tra_share_us", tra["US"] / sum(sal[("US", "ALL", m)] for m in mon(2025)) * 100)
    put("q313", "n_states_with", sum(1 for s, v in tra.items() if s != "US" and v > 0))
    pc, pp = {}, {}
    for s in STATES + ["US"]:
        ks = [(s, "RES", m) for m in mon(2010) + mon(2025)]
        if all(k in sal and k in cus for k in ks):
            a = sum(sal[(s, "RES", m)] for m in mon(2010)); b = sum(sal[(s, "RES", m)] for m in mon(2025))
            ca = sum(cus[(s, "RES", m)] for m in mon(2010)) / 12; cb = sum(cus[(s, "RES", m)] for m in mon(2025)) / 12
            pc[s] = (b / a - 1) * 100; pp[s] = (b / cb / (a / ca) - 1) * 100
    put("q318", "pct_US", pc["US"]); put("q318", "per_pct_US", pp["US"])
    put("q318", "n_less", sum(1 for s in pc if s != "US" and pc[s] < 0)); put("q318", "n_less_per_home", sum(1 for s in pp if s != "US" and pp[s] < 0))

    # ---------------- q314, q316: electricity abroad (EIA international)
    G = {}
    for r in rows("eia_world_electricity_annual"):
        if r["variable"] == "generation" and r["x_area"] == "country" and r["value"] != "":
            p = r["entity"].split(":")
            G.setdefault((p[1], p[2], r["ts_utc"][:4]), float(r["value"]))
    big = [c for (c, p, y) in G if p == "2" and y == "2024" and G[(c, p, y)] >= 10e6]
    ws = {c: G[(c, "37", "2024")] / G[(c, "2", "2024")] * 100 for c in big if (c, "37", "2024") in G}
    rk = sorted(ws, key=lambda c: -ws[c])
    put("q314", "wind_share_DNK", ws["DNK"]); put("q314", "wind_share_USA", ws["USA"]); put("q314", "us_rank", rk.index("USA") + 1); put("q314", "n", len(rk))
    for y in ("2015", "2024"):
        put("q316", f"chn_over_usa_{y}", G[("CHN", "116", y)] / G[("USA", "116", y)])
    put("q316", "sun_CHN_2024", G[("CHN", "116", "2024")]); put("q316", "sun_USA_2024", G[("USA", "116", "2024")])

    # ---------------- q315: natural gas abroad
    P_ = {}; W_ = {}
    for r in rows("eia_world_oil_gas_annual"):
        if r["variable"] == "production" and r["entity"].endswith(":26") and r["value"] != "":
            c = r["entity"].split(":")[1]
            if r["x_area"] == "country":
                P_.setdefault((c, r["ts_utc"][:4]), float(r["value"]))
            if r["node"].startswith("World,"):
                W_.setdefault(r["ts_utc"][:4], float(r["value"]))
    put("q315", "usa_2024", P_[("USA", "2024")]); put("q315", "rus_2024", P_[("RUS", "2024")]); put("q315", "usa_over_rus_2024", P_[("USA", "2024")] / P_[("RUS", "2024")])
    put("q315", "usa_share_2024", P_[("USA", "2024")] / W_["2024"] * 100); put("q315", "usa_over_rus_2005", P_[("USA", "2005")] / P_[("RUS", "2005")])

    # ---------------- q317: reliability (EIA-861)
    RL = {}
    for r in rows("eia861_utility_reliability"):
        if r["value"] != "":
            RL.setdefault(r["ts_utc"][:4], {}).setdefault(r["entity"], {}).setdefault(r["variable"], float(r["value"]))
    yr = max(RL)
    L = [v for v in RL[yr].values() if v.get("ieee_customers", 0) >= 500000 and "ieee_saidi_with_med" in v]
    s_ = [v["ieee_saidi_with_med"] for v in L]
    put("q317", "n_large", len(L)); put("q317", "saidi_max", max(s_)); put("q317", "median_hours", med(s_) / 60)

    # ---------------- q319: jet fuel
    J = {}
    for r in rows("eia_product_supplied_monthly"):
        if r["entity"] == "eia_product_supplied:MKJUPUS2":
            J.setdefault(r["ts_utc"][:7], float(r["value"]))
    n_ = 0; ys = 0
    for y in range(2017, 2026):
        if all(m in J for m in mon(y)):
            ys += 1
            a = sum(J[m] for m in mon(y)) / 12
            n_ += J[f"{y}-12"] > a
            if y == 2025:
                put("q319", "dec_2025", J["2025-12"]); put("q319", "dec_vs_avg_2025", (J["2025-12"] / a - 1) * 100); put("q319", "dec_vs_jul_2025", (J["2025-12"] / J["2025-07"] - 1) * 100)
    put("q319", "n_years_dec_above_avg", n_); put("q319", "n_years", ys)

    # compare
    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersR.json"), encoding="utf-8"))["answers"]}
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
    open(os.path.join(HERE, "count_check_r.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
