"""Chain 920, Part S, route 2: recount the headline figures of q321 to q340 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersS.json).

Written separately from build_s.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Eastern days are taken with the standard library's zoneinfo (America/New_York), so summer days are UTC minus 4 hours.
Usage: python count_csv_s.py   Writes count_check_s.txt beside it; exit 1 if any figure differs.
"""
import csv, datetime as dt, json, os, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
STATES = sorted("AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA RI SC SD TN TX UT VA VT WA WI WV WY".split())
ETZ = ZoneInfo("America/New_York")
MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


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


def ndays(m):
    y, k = int(m[:4]), int(m[5:])
    a = dt.date(y, k, 1); b = dt.date(y + (k == 12), k % 12 + 1, 1)
    return (b - a).days


def eday(ts):
    t = dt.datetime.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=dt.timezone.utc)
    return t.astimezone(ETZ).strftime("%Y-%m-%d")


def wd(d):
    return dt.date(int(d[:4]), int(d[5:7]), int(d[8:10])).weekday()


def main():
    # ---------------- daily demand of the lower 48
    D = {}
    for r in rows("eia930_daily_demand"):
        if r["entity"] == "eia930:US48" and r["variable"] == "demand_mwh":
            D.setdefault(r["ts_utc"][:10], float(r["value"]))
    last_day = max(D)
    # q321
    d26 = sorted(d for d in D if d[:4] == "2026")
    J = {}
    for a, b in zip(d26[:-1], d26[1:]):
        if (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days == 1:
            J[(a, b)] = D[b] - D[a]
    up = max(J, key=J.get); dn = min(J, key=J.get)
    put("q321", "up", J[up]); put("q321", "up_from", up[0]); put("q321", "up_to", up[1]); put("q321", "up_pct", (D[up[1]] / D[up[0]] - 1) * 100)
    put("q321", "dn_pct", (D[dn[1]] / D[dn[0]] - 1) * 100); put("q321", "dn_to", dn[1])
    put("q321", "mean_abs_change", sum(abs(v) for v in J.values()) / len(J)); put("q321", "n_pairs", len(J))
    # q322
    W = {}; S = {}; full = []
    for y in range(2019, 2027):
        ds = [d for d in D if d[:7] in (f"{y - 1}-12", f"{y}-01", f"{y}-02")]
        W[y] = max(ds, key=D.get)
        if all(f"{y - 1}-12-{k:02d}" in D for k in range(1, 32)):
            full.append(y)
        ss = [d for d in D if d[:7] in (f"{y}-06", f"{y}-07", f"{y}-08")]
        if ss:
            S[y] = max(D[d] for d in ss)
    rk = sorted(full, key=lambda y: -D[W[y]])
    put("q322", "wmax_2026", D[W[2026]]); put("q322", "wmax_at_2026", W[2026]); put("q322", "w2026_rank", rk.index(2026) + 1)
    put("q322", "wmax_2025", D[W[2025]]); put("q322", "smax_2025", S[2025]); put("q322", "n_winters_full", len(full))
    # q340
    for y in (2019, 2020, 2025):
        a = [D[d] for d in D if d[:4] == str(y) and wd(d) < 5]; b = [D[d] for d in D if d[:4] == str(y) and wd(d) >= 5]
        put("q340", f"gap_{y}", (sum(b) / len(b)) / (sum(a) / len(a)) * 100 - 100)

    # ---------------- q323: the sun against coal, by Eastern day
    lo = dt.datetime(2025, 1, 1, tzinfo=ETZ).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    hi = dt.datetime.fromisoformat(last_day).replace(tzinfo=ETZ).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    seen = set(); cnt = {}; tot = {}; regs = set()
    with open(f"{OUT}/eia930_region_fuel_hourly.csv", encoding="utf-8", newline="") as f:
        rd = csv.reader(l for l in f if not l.startswith("#"))
        h = next(rd); ie, iv, it, ival = h.index("entity"), h.index("variable"), h.index("ts_utc"), h.index("value")
        for r in rd:
            v = r[iv]
            if v not in ("net_generation_solar_mw", "net_generation_coal_mw"):
                continue
            t = r[it]
            if not (lo <= t < hi):
                continue
            k = (r[ie], v, t)
            if k in seen:
                continue
            seen.add(k); regs.add(r[ie])
            d = eday(t)
            cnt[(r[ie], d, v)] = cnt.get((r[ie], d, v), 0) + 1
            if r[ival] != "":
                tot[(r[ie], d, v)] = tot.get((r[ie], d, v), 0.0) + float(r[ival])
    days = sorted(set(d for (_, d, _) in cnt))
    fulld = [d for d in days if all(cnt.get((e, d, "net_generation_solar_mw"), 0) == 24 and cnt.get((e, d, "net_generation_coal_mw"), 0) == 24 for e in regs)]
    for y in ("2025", "2026"):
        dy = [d for d in fulld if d[:4] == y]
        sun = {d: sum(tot.get((e, d, "net_generation_solar_mw"), 0.0) for e in regs) for d in dy}
        coal = {d: sum(tot.get((e, d, "net_generation_coal_mw"), 0.0) for e in regs) for d in dy}
        put("q323", f"n_days_{y}", len(dy)); put("q323", f"n_sun_wins_{y}", sum(1 for d in dy if sun[d] > coal[d]))
        put("q323", f"sun_over_coal_{y}", sum(sun.values()) / sum(coal.values()))

    # ---------------- q324 and q325: oil (EIA International, product supplied)
    O5 = {}; OC = {}; NC = {}
    for r in rows("eia_world_oil_gas_annual"):
        p = r["entity"].split(":")
        if p[2] == "5" and r["variable"] == "consumption" and r["unit"] == "kbbl/d" and r["value"] != "":
            y = r["ts_utc"][:4]
            if p[1] == "USA":
                O5.setdefault(y, float(r["value"]))
            if r["x_area"] == "country":
                if (p[1], y) not in OC:
                    OC[(p[1], y)] = float(r["value"]); NC[y] = NC.get(y, 0) + 1
    pk = max(O5, key=O5.get); yl = max(O5)
    put("q324", "peak", O5[pk]); put("q324", "peak_year", pk); put("q324", "last", O5[yl]); put("q324", "last_vs_peak", (O5[yl] / O5[pk] - 1) * 100)
    PS = {}
    for r in rows("eia_product_supplied_monthly"):
        if r["entity"] in ("eia_product_supplied:MTTUPUS1", "eia_product_supplied:MAPUPUS1"):
            PS.setdefault((r["entity"][-8:], r["ts_utc"][:7]), float(r["value"]))
    k_ = int(max(m for (e, m) in PS if e == "MTTUPUS1")[5:])
    ytd = {y: sum(PS[("MTTUPUS1", f"{y}-{i:02d}")] for i in range(1, k_ + 1)) / sum(ndays(f"{y}-{i:02d}") for i in range(1, k_ + 1)) for y in range(2017, 2027)}
    put("q324", "ytd_kbd_2026", ytd[2026]); put("q324", "ytd_rank_2026", 1 + sum(1 for y in range(2017, 2026) if ytd[y] > ytd[2026])); put("q324", "ytd_2026_vs_2025", (ytd[2026] / ytd[2025] - 1) * 100)
    yf = [y for y in range(2017, 2026) if all(("MAPUPUS1", m) in PS for m in mon(y))]
    rate = {i: sum(PS[("MAPUPUS1", f"{y}-{i:02d}")] for y in yf) / sum(ndays(f"{y}-{i:02d}") for y in yf) for i in range(1, 13)}
    top = max(rate, key=rate.get)
    put("q325", "kbd_m12", rate[12]); put("q325", f"kbd_m{top:02d}", rate[top]); put("q325", "top_month", MON[top - 1]); put("q325", "low_month", MON[min(rate, key=rate.get) - 1])
    put("q325", "dec_vs_top_pct", (rate[12] / rate[top] - 1) * 100)
    # q335
    yo = max(y for y in NC if ("CHN", y) in OC and ("USA", y) in OC and NC[y] > 150)
    wtot = sum(v for (c, y), v in OC.items() if y == yo)
    put("q335", "usa_share", OC[("USA", yo)] / wtot * 100); put("q335", f"usa_over_chn_{yo}", OC[("USA", yo)] / OC[("CHN", yo)])
    put("q335", "usa_over_chn_2005", OC[("USA", "2005")] / OC[("CHN", "2005")]); put("q335", "chn_rank", 1 + sum(1 for (c, y), v in OC.items() if y == yo and v > OC[("CHN", yo)]))

    # ---------------- q326 to q328: reliability (EIA-861)
    RL = {}; META = {}
    for r in rows("eia861_utility_reliability"):
        if r["value"] != "":
            RL.setdefault(r["ts_utc"][:4], {}).setdefault(r["entity"], {}).setdefault(r["variable"], float(r["value"]))
            META.setdefault((r["ts_utc"][:4], r["entity"]), (r["x_state"], r["x_ownership"]))
    yr = max(RL)
    U = [(META[(yr, e)][0], META[(yr, e)][1], v) for e, v in RL[yr].items() if META[(yr, e)][0] in STATES and v.get("ieee_customers", 0) > 0]

    def wm(L, k):
        L = [x for x in L if k in x[2]]
        return sum(x[2][k] * x[2]["ieee_customers"] for x in L) / sum(x[2]["ieee_customers"] for x in L)
    B_ = [x for x in U if "ieee_saidi_with_med" in x[2] and "ieee_saidi_without_med" in x[2]]
    a = wm(B_, "ieee_saidi_with_med"); b = wm(B_, "ieee_saidi_without_med")
    put("q326", "saidi_with_h", a / 60); put("q326", "storm_share_pct", (1 - b / a) * 100)
    maj = 0
    for s in STATES:
        L = [x for x in B_ if x[0] == s]
        if L and sum(x[2]["ieee_customers"] for x in L) > 0:
            a1 = wm(L, "ieee_saidi_with_med"); a2 = wm(L, "ieee_saidi_without_med")
            maj += (1 - a2 / a1) * 100 > 50 if a1 > 0 else 0
    put("q326", "n_states_storm_majority", maj)
    F_ = [x for x in U if "ieee_saifi_with_med" in x[2]]
    st = {s: wm([x for x in F_ if x[0] == s], "ieee_saifi_with_med") for s in STATES if any(x[0] == s for x in F_)}
    put("q327", "saifi_us", wm(F_, "ieee_saifi_with_med")); put("q327", "n_over_2", sum(1 for v in st.values() if v > 2)); put("q327", "n_under_1", sum(1 for v in st.values() if v < 1))
    put("q327", "n_states", len(st))
    OW = {"Investor Owned": "iou", "Cooperative": "coop"}
    O_ = [x for x in U if x[1] in OW and "ieee_saidi_with_med" in x[2]]
    for o, k in OW.items():
        put("q328", f"saidi_with_h_{k}", wm([x for x in O_ if x[1] == o], "ieee_saidi_with_med") / 60)
    both = [s for s in STATES if any(x[0] == s and x[1] == "Cooperative" for x in O_) and any(x[0] == s and x[1] == "Investor Owned" for x in O_)]
    put("q328", "n_states_both", len(both))
    put("q328", "n_states_coop_longer", sum(1 for s in both if wm([x for x in O_ if x[0] == s and x[1] == "Cooperative"], "ieee_saidi_with_med") > wm([x for x in O_ if x[0] == s and x[1] == "Investor Owned"], "ieee_saidi_with_med")))

    # ---------------- q329 and q330: utilities' homes (EIA-861, 2025)
    E = {}
    for r in rows("eia861_utility_sales"):
        if r["ts_utc"].startswith("2025") and r["variable"].startswith("residential_") and r["value"] != "":
            e = E.setdefault(r["entity"], {"u": r["x_utility_number"], "st": r["x_state"], "part": r["x_part"], "svc": r["x_service_type"]})
            e.setdefault(r["variable"], float(r["value"]))
    comp = {}
    for e in E.values():
        if e["svc"] in ("Bundled", "Energy") and e.get("residential_customers", 0) > 0:
            comp[e["u"]] = comp.get(e["u"], 0.0) + e["residential_customers"]
    put("q329", "n_companies", len(comp)); put("q329", "n_under_1000", sum(1 for v in comp.values() if v < 1000)); put("q329", "homes", sum(comp.values()))
    US_ = {}
    for e in E.values():
        if e["svc"] == "Bundled" and e["part"] == "A" and e.get("residential_sales", 0) > 0 and e.get("residential_customers", 0) > 0:
            x = US_.setdefault((e["u"], e["st"]), [0.0, 0.0]); x[0] += e["residential_sales"]; x[1] += e["residential_customers"]
    big = {k: v for k, v in US_.items() if v[1] >= 10000}
    per = sorted(v[0] / v[1] for v in big.values())
    put("q330", "n", len(big)); put("q330", "top_over_bottom", per[-1] / per[0]); put("q330", "mwh_home_all", sum(v[0] for v in big.values()) / sum(v[1] for v in big.values()))

    # ---------------- q331 and q337: retail sales and price (EIA-861M)
    sal = {}
    for r in rows("eia_retail_sales_monthly"):
        p = r["entity"].split(":")
        if len(p) == 4 and r["value"] != "" and p[1] == "retail_sales":
            sal.setdefault((p[2], p[3], r["ts_utc"][:7]), float(r["value"]))
    kk = int(max(m for (s, c, m) in sal if s == "US" and c == "IND" and m[:4] == "2026")[5:])
    ms = lambda y: [f"{y}-{i:02d}" for i in range(1, kk + 1)]
    ist = [s for s in STATES + ["US"] if all((s, "IND", m) in sal for y in (2025, 2026) for m in ms(y))]
    pc = {}; df = {}
    for s in ist:
        a = sum(sal[(s, "IND", m)] for m in ms(2025)); b = sum(sal[(s, "IND", m)] for m in ms(2026))
        pc[s] = (b / a - 1) * 100; df[s] = b - a
    put("q331", "pct_US", pc["US"]); put("q331", "diff_US", df["US"]); put("q331", "n_up", sum(1 for s in ist if s != "US" and pc[s] > 0))
    put("q331", "pct_res", (sum(sal[("US", "RES", m)] for m in ms(2026)) / sum(sal[("US", "RES", m)] for m in ms(2025)) - 1) * 100)
    put("q331", "rank_by_mwh", ",".join(sorted([s for s in ist if s != "US"], key=lambda s: -df[s])))
    EP = {}
    for r in rows("eia_retail_electricity_prices"):
        if r["entity"] == "eia:retail_price:US:RES" and r["value"] != "":
            EP.setdefault(r["ts_utc"][:7], float(r["value"]))
    k2 = int(max(m for m in EP if m[:4] == "2026" and ("US", "RES", m) in sal)[5:])

    def cents(mm):
        return sum(sal[("US", "RES", m)] * EP[m] for m in mm) / sum(sal[("US", "RES", m)] for m in mm) / 10
    yp = [y for y in range(2001, 2026) if all(m in EP and ("US", "RES", m) in sal for m in mon(y))]
    C = {y: cents(mon(y)) for y in yp}
    m26 = [f"2026-{i:02d}" for i in range(1, k2 + 1)]; m25 = [f"2025-{i:02d}" for i in range(1, k2 + 1)]
    C[2026] = cents(m26); r26 = (C[2026] / cents(m25) - 1) * 100
    rise = {y: (C[y] / C[y - 1] - 1) * 100 for y in yp if y - 1 in C}
    put("q337", "cents_2026", C[2026]); put("q337", "rise_2026_pct", r26); put("q337", "rank_2026_pct", 1 + sum(1 for v in rise.values() if v > r26))
    put("q337", "top_rise_year", max(rise, key=rise.get))
    # q339
    ma = sorted(m for m in EP if m >= "2001-01")
    ch = {}
    for a, b in zip(ma[:-1], ma[1:]):
        ch.setdefault(int(b[5:]), []).append((EP[b] / EP[a] - 1) * 100)
    md = {i: med(v) for i, v in ch.items()}
    put("q339", "jan_median", md[1]); put("q339", "n_jan_up", sum(1 for v in ch[1] if v > 0)); put("q339", "n_jan", len(ch[1]))
    put("q339", "jan_rank", sorted(md, key=lambda i: -md[i]).index(1) + 1)

    # ---------------- q332 and q333: natural gas (EIA)
    G = {}
    for r in rows("eia_gas_consumption_state_monthly"):
        if r["entity"].endswith(":NUS") and r["value"] != "":
            G.setdefault((r["variable"], r["ts_utc"][:7]), float(r["value"]))
    gy = max(int(m[:4]) for (v, m) in G if v == "consumption_total" and all(("consumption_total", x) in G for x in mon(m[:4])))
    tt = {v: sum(G[(v, m)] for m in mon(gy)) for v in ("consumption_total", "consumption_residential", "consumption_commercial", "consumption_industrial", "consumption_electric_power")}
    rest = tt["consumption_total"] - tt["consumption_residential"] - tt["consumption_commercial"] - tt["consumption_industrial"] - tt["consumption_electric_power"]
    put("q332", "rest", rest); put("q332", "rest_share", rest / tt["consumption_total"] * 100); put("q332", "rest_vs_res", rest / tt["consumption_residential"] * 100)
    sw = {}
    for y in range(2002, gy + 1):
        w = [f"{y - 1}-12", f"{y}-01", f"{y}-02"]; s = [f"{y}-06", f"{y}-07", f"{y}-08"]
        if all(("consumption_total", m) in G for m in w + s):
            sw[y] = sum(G[("consumption_total", m)] for m in s) / sum(G[("consumption_total", m)] for m in w)
    put("q333", f"s_over_w_{gy}", sw[gy]); put("q333", "s_over_w_2010", sw[2010]); put("q333", "max_ratio_year", max(sw, key=sw.get)); put("q333", "n_summer_more", sum(1 for v in sw.values() if v > 1))

    # ---------------- q334 and q336: electricity by country (EIA International)
    GE = {}; CO = {}
    for r in rows("eia_world_electricity_annual"):
        if r["x_area"] != "country" or r["value"] == "":
            continue
        p = r["entity"].split(":"); y = r["ts_utc"][:4]
        if r["variable"] == "generation" and y == "2024" and p[2] in ("2", "27"):
            GE.setdefault((p[1], p[2]), float(r["value"]))
        if r["variable"] == "consumption" and p[2] == "2":
            CO.setdefault((p[1], y), float(r["value"]))
    bigc = [c for (c, p), v in GE.items() if p == "2" and v >= 10e6]
    sh = {c: GE[(c, "27")] / GE[(c, "2")] * 100 for c in bigc if GE.get((c, "27"), 0) > 0}
    rk = sorted(sh, key=lambda c: -sh[c])
    put("q334", "nuc_share_FRA", sh["FRA"]); put("q334", "fra_rank", rk.index("FRA") + 1); put("q334", "usa_rank", rk.index("USA") + 1); put("q334", "n_with_nuclear", len(rk))
    yc = max(y for (c, y) in CO if all((x, y) in CO for x in ("USA", "CHN", "IND")))
    for c in ("CHN", "IND", "USA"):
        put("q336", f"pct_{c}", (CO[(c, yc)] / CO[(c, "2015")] - 1) * 100)
    put("q336", "chn_grow_over_usa", (CO[("CHN", yc)] - CO[("CHN", "2015")]) / (CO[("USA", yc)] - CO[("USA", "2015")]))

    # ---------------- q338: idle capacity (EIA-860M)
    mw = {}
    for r in rows("eia860m_operating_generators"):
        mw[r["eia_status"]] = mw.get(r["eia_status"], 0.0) + (float(r["nameplate_mw"]) if r["nameplate_mw"] != "" else 0.0)
    idle = sum(mw.get(s, 0.0) for s in ("SB", "OA", "OS"))
    put("q338", "mw_idle", idle); put("q338", "idle_share_pct", idle / sum(mw.values()) * 100); put("q338", "mw_SB", mw["SB"])

    # compare
    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersS.json"), encoding="utf-8"))["answers"]}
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
    open(os.path.join(HERE, "count_check_s.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
