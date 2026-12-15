"""Chain 920, Part L, route 2: recount the headline figures of q181 to q200 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersL.json).

Written separately from build_l.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Usage: python count_csv_l.py   Writes count_check_l.txt beside it; exit 1 if any figure differs.
"""
import csv, json, os, sys
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
STATES = set("AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA RI SC SD TN TX UT VA VT WA WI WV WY".split())
CT, ET = ZoneInfo("America/Chicago"), ZoneInfo("America/New_York")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def mean(v):
    return sum(v) / len(v)


def local(ts, tz):
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(tz)


def num(x):
    return float(x) if x not in ("", None) else None


def main():
    # q181: the run of cheaper weeks of regular gasoline
    reg = {}
    for r in rows("eia_retail_fuel_prices"):
        if r["entity"] == "eia:EMM_EPMR_PTE_NUS_DPG" and r["value"] != "":
            reg[r["ts_utc"][:10]] = float(r["value"])
    wk = sorted(reg)
    runs = []; k = 0
    for i in range(1, len(wk)):
        k = k + 1 if reg[wk[i]] < reg[wk[i - 1]] else 0
        runs.append((k, i))
    cur = runs[-1][0]
    best = max(r[0] for r in runs); bi = min(i for kk, i in runs if kk == best)
    put("q181", "weeks_falling", cur); put("q181", "start", reg[wk[len(wk) - 1 - cur]]); put("q181", "now", reg[wk[-1]])
    put("q181", "longest_run", best); put("q181", "longest_run_from", wk[bi - best]); put("q181", "longest_run_to", wk[bi])

    # q183: homes' electricity against the country's gasoline, in dollars
    sales, price, gasq = {}, {}, {}
    for r in rows("eia_retail_sales_monthly"):
        if r["entity"] == "eia:retail_sales:US:RES" and r["value"] != "":
            sales[r["ts_utc"][:7]] = float(r["value"])
    for r in rows("eia_retail_electricity_prices"):
        if r["entity"] == "eia:retail_price:US:RES" and r["value"] != "":
            price[r["ts_utc"][:7]] = float(r["value"])
    for r in rows("eia_product_supplied_monthly"):
        if r["entity"] == "eia_product_supplied:MGFUPUS1" and r["variable"] == "product_supplied" and r["value"] != "":
            gasq[r["ts_utc"][:7]] = float(r["value"])
    lmg = int(max(gasq)[5:7])
    for y in ("2017", "2026"):
        e_ = g_ = 0.0
        for m in range(1, lmg + 1):
            ym = f"{y}-{m:02d}"
            e_ += sales[ym] * price[ym]
            g_ += gasq[ym] * 1000 * 42 * mean([v for d, v in reg.items() if d[:7] == ym])
        put("q183", f"elec_usd_{y}", e_); put("q183", f"gas_usd_{y}", g_)
    # the extension after round Y10: every year from 2017, volume and price
    ye = {}
    for y in range(2017, 2027):
        ms = [f"{y}-{m:02d}" for m in range(1, lmg + 1)]
        ye[y] = (sum(sales[m] * price[m] for m in ms), sum(gasq[m] * 42000 * mean([v for d, v in reg.items() if d[:7] == m]) for m in ms),
                 sum(sales[m] for m in ms), sum(gasq[m] for m in ms))
        put("q183", f"elec_usd_{y}", ye[y][0]); put("q183", f"gas_usd_{y}", ye[y][1]); put("q183", f"kwh_{y}", ye[y][2]); put("q183", f"gal_{y}", ye[y][3])
    put("q183", "elec_rose_years", sum(1 for y in range(2018, 2027) if ye[y][0] > ye[y - 1][0]))
    put("q183", "elec_most_year", max(ye, key=lambda y: ye[y][0])); put("q183", "gas_most_year", max(ye, key=lambda y: ye[y][1]))
    put("q183", "kwh_pct", (ye[2026][2] / ye[2017][2] - 1) * 100); put("q183", "gal_pct", (ye[2026][3] / ye[2017][3] - 1) * 100)
    put("q183", "elec_price_pct", (ye[2026][0] / ye[2026][2] / (ye[2017][0] / ye[2017][2]) - 1) * 100)
    put("q183", "gas_price_pct", (ye[2026][1] / ye[2026][3] / (ye[2017][1] / ye[2017][3]) - 1) * 100)
    eb = {}
    for y in sorted({m[:4] for m in sales}):
        ms = [f"{y}-{k:02d}" for k in range(1, lmg + 1)]
        if all(m in sales and m in price for m in ms):
            eb[int(y)] = sum(sales[m] * price[m] for m in ms)
    put("q183", "elec_first_year", min(eb)); put("q183", "elec_years_held", len(eb))
    put("q183", "elec_rank_2026", 1 + sum(1 for v in eb.values() if v > eb[2026]))
    put("q183", "elec_rose_years_all", sum(1 for y in eb if y - 1 in eb and eb[y] > eb[y - 1]))
    put("q183", "n_elec_faster_from", sum(1 for y in range(2017, 2026) if ye[2026][0] / ye[y][0] > ye[2026][1] / ye[y][1]))

    # q184: businesses' electricity by state, 2021 against 2026
    com = {}
    for r in rows("eia_retail_sales_monthly"):
        p = r["entity"].split(":")
        if len(p) == 4 and p[1] == "retail_sales" and p[3] == "COM" and r["ts_utc"][:4] in ("2021", "2026") and r["value"] != "":
            com.setdefault(p[2], {})[r["ts_utc"][:7]] = float(r["value"])
    lm = max(int(m[5:7]) for m in com["US"] if m[:4] == "2026")
    tot = {}
    for s_, d_ in com.items():
        a = [d_.get(f"2021-{m:02d}") for m in range(1, lm + 1)]; b = [d_.get(f"2026-{m:02d}") for m in range(1, lm + 1)]
        if None in a or None in b:
            continue
        tot[s_] = (sum(a), sum(b))
    for s_ in ("VA", "NE", "US", "TX"):
        put("q184", f"{s_}_pct", (tot[s_][1] / tot[s_][0] - 1) * 100); put("q184", f"{s_}_add", tot[s_][1] - tot[s_][0])
    sts = [s_ for s_ in tot if s_ in STATES]
    us_add = tot["US"][1] - tot["US"][0]
    put("q184", "va_share_of_added", (tot["VA"][1] - tot["VA"][0]) / us_add * 100)
    put("q184", "n_over_20pct", sum(1 for s_ in sts if (tot[s_][1] / tot[s_][0] - 1) * 100 >= 20)); put("q184", "states_held", len(sts))

    # q186: propane stocks, the same week of each year
    pp = {}
    for r in rows("eia_petroleum_stocks_weekly"):
        if r["entity"] == "eia:WPRSTUS1" and r["value"] != "":
            pp[r["ts_utc"][:10]] = float(r["value"])
    last = max(pp); d0 = date.fromisoformat(last); first = date.fromisoformat(min(pp))
    same = {}
    for kk in range(1, 60):
        tgt = d0 - timedelta(days=364 * kk)
        if tgt < first - timedelta(days=3):
            break
        near = min(pp, key=lambda x: abs((date.fromisoformat(x) - tgt).days))
        if abs((date.fromisoformat(near) - tgt).days) <= 3:
            same[kk] = pp[near]
    put("q186", "now", pp[last]); put("q186", "y2025", same[1]); put("q186", "pct_last_year", (pp[last] / same[1] - 1) * 100)
    put("q186", "rank", 1 + sum(1 for v in same.values() if v > pp[last])); put("q186", "years", len(same))
    put("q186", "five_mean", mean([same[kk] for kk in range(1, 6)]))

    # q187: natural gas consumed, by month
    ng = {}
    for r in rows("eia_primary_energy_monthly"):
        if r["entity"] == "eia:NNTCBUS" and r["variable"] == "consumption" and r["value"] != "":
            ng[r["ts_utc"][:7]] = float(r["value"])
    m26 = max((m for m in ng if m[:4] == "2026"), key=ng.get)
    put("q187", "max26", ng[m26]); put("q187", "max26_m", m26); put("q187", "max_m", max(ng, key=ng.get)); put("q187", "months", len(ng))
    put("q187", "rank_2026_best", 1 + sum(1 for v in ng.values() if v > ng[m26]))

    # q188, q198: EIA's US48 daily demand
    dd = {}
    for r in rows("eia930_daily_demand"):
        if r["entity"] == "eia930:US48" and r["value"] != "":
            dd.setdefault(r["ts_utc"][:10], float(r["value"]))
    by = {}
    for d_, v in dd.items():
        if d_[:4] == "2025":
            by.setdefault(date.fromisoformat(d_).weekday(), []).append(v)
    wkday = mean([v for w in range(5) for v in by[w]])
    put("q188", "Sun", mean(by[6])); put("q188", "Sat", mean(by[5])); put("q188", "wkday", wkday); put("q188", "sun_vs_wkday", (mean(by[6]) / wkday - 1) * 100)
    NM = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    put("q188", "quietest", NM[min(by, key=lambda w: mean(by[w]))]); put("q188", "busiest", NM[max(by, key=lambda w: mean(by[w]))])
    nd = int(max(dd)[8:10])
    y25 = [dd[f"2025-12-{k_:02d}"] for k_ in range(1, nd + 1)]; y26 = [dd[f"2026-12-{k_:02d}"] for k_ in range(1, nd + 1)]
    put("q198", "y25", sum(y25)); put("q198", "y26", sum(y26)); put("q198", "pct", (sum(y26) / sum(y25) - 1) * 100)

    # q189, q191, q192: EIA-923 by state
    gen = {}
    for r in rows("eia_state_generation_monthly"):
        p = r["entity"].split(":")
        if r["value"] != "":
            gen[(p[2], p[3], r["ts_utc"][:7])] = float(r["value"])
    HRS = [24 * x for x in (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)]
    KIND = {"NUC": lambda t: t == "Nuclear", "WND": lambda t: t in ("Onshore Wind Turbine", "Offshore Wind Turbine"), "SUN": lambda t: t.startswith("Solar"),
            "COW": lambda t: t in ("Conventional Steam Coal", "Coal Integrated Gasification Combined Cycle"), "NG": lambda t: t.startswith("Natural Gas")}
    cap = {k_: 0.0 for k_ in KIND}
    for tb, ret in (("eia860m_operating_generators", False), ("eia860m_retired_generators", True)):
        for r in rows(tb):
            if not ret and r["eia_status"] not in ("OP", "SB"):
                continue
            k_ = next((k_ for k_, fn in KIND.items() if fn(r["technology"])), None)
            if k_ is None or r["net_summer_mw"] == "" or r["operating_year"] == "" or r["operating_month"] == "":
                continue
            oy, om = int(float(r["operating_year"])), int(float(r["operating_month"]))
            if oy > 2025:
                continue
            m0 = om if oy == 2025 else 1; m1 = 12
            if ret:
                if r["retirement_date"][:4] != "2025":
                    continue
                m1 = int(r["retirement_date"][5:7])
            if m1 < m0:
                continue
            cap[k_] += float(r["net_summer_mw"]) * sum(HRS[m0 - 1:m1])
    for k_ in KIND:
        g_ = sum(gen.get(("US", k_, f"2025-{m:02d}"), 0.0) for m in range(1, 13))
        put("q189", f"{k_}_cf", g_ / cap[k_] * 100); put("q189", f"{k_}_cap_mwh", cap[k_])
    sh = {}
    for s_ in STATES | {"US"}:
        a = [gen.get((s_, "ALL", f"2025-{m:02d}")) for m in range(1, 13)]
        if None in a:
            continue
        n_ = sum(gen.get((s_, "NUC", f"2025-{m:02d}"), 0.0) for m in range(1, 13))
        sh[s_] = n_ / sum(a) * 100
    for s_ in ("NH", "SC", "IL", "US"):
        put("q191", f"{s_}_s", sh[s_])
    st_ = [s_ for s_ in sh if s_ != "US"]
    put("q191", "n_half", sum(1 for s_ in st_ if sh[s_] >= 50)); put("q191", "states_with_nuclear", sum(1 for s_ in st_ if sh[s_] > 0)); put("q191", "states_held", len(st_))
    lm2 = max(int(m[5:7]) for (s_, src, m) in gen if s_ == "US" and src == "SUN" and m[:4] == "2026")
    for y in ("2016", "2026"):
        dpv = sum(gen.get(("US", "DPV", f"{y}-{m:02d}"), 0.0) for m in range(1, lm2 + 1))
        sun = sum(gen.get(("US", "SUN", f"{y}-{m:02d}"), 0.0) for m in range(1, lm2 + 1))
        put("q192", f"roof_{y}", dpv / (dpv + sun) * 100); put("q192", f"DPV_{y}", dpv)

    # q190: the largest plant (operating units, nameplate)
    pl = {}
    for r in rows("eia860m_operating_generators"):
        if r["eia_status"] == "OP" and r["nameplate_mw"] != "":
            pl[r["plant_id"]] = pl.get(r["plant_id"], 0.0) + float(r["nameplate_mw"])
    top = sorted(pl, key=lambda p: -pl[p])
    put("q190", "p1", pl[top[0]]); put("q190", "p2", pl[top[1]]); put("q190", "p3", pl[top[2]])

    # q193: Texas's batteries by Central hour, 2026
    tb = {}
    for r in rows("eia930_region_fuel_hourly"):
        if r["entity"] == "eia930:TEX" and r["variable"] == "net_generation_storage_mw" and "2026-01-01T06" <= r["ts_utc"] < "2026-12-15T06" and r["value"] != "":
            tb.setdefault(r["ts_utc"], float(r["value"]))
    hb = {}
    for ts, v in tb.items():
        hb.setdefault(local(ts, CT).hour, []).append(v)
    hm = {h: mean(v) for h, v in hb.items()}
    put("q193", "m10", hm[10]); put("q193", "m20", hm[20]); put("q193", "most_charging_hour", min(hm, key=hm.get)); put("q193", "most_giving_hour", max(hm, key=hm.get))

    # q194, q196: weekly supply
    sup = {}
    for r in rows("eia_petroleum_supply_weekly"):
        if r["entity"] in ("eia:WCRIMUS2", "eia:WCRRIUS2", "eia:WCRNTUS2", "eia:WCREXUS2") and r["value"] != "":
            sup.setdefault(r["entity"], {}).setdefault(r["ts_utc"][:4], []).append(float(r["value"]))
    for y in ("2016", "2026"):
        run = mean(sup["eia:WCRRIUS2"][y])
        put("q194", f"imp_share{y[2:]}", mean(sup["eia:WCRIMUS2"][y]) / run * 100); put("q194", f"net_share{y[2:]}", mean(sup["eia:WCRNTUS2"][y]) / run * 100)
    ex = {y: mean(v) for y, v in sup["eia:WCREXUS2"].items()}
    put("q196", "y2026", ex["2026"]); put("q196", "y2023", ex["2023"]); put("q196", "rank_2026", 1 + sum(1 for v in ex.values() if v > ex["2026"])); put("q196", "best_year", max(ex, key=ex.get))

    # q197: net generation of the 13 regions by Eastern clock hour, before and after 1 November 2026
    ng_h = {}
    for r in rows("eia930_region_hourly"):
        if r["variable"] == "net_generation_mw" and "2026-10-18T04" <= r["ts_utc"] < "2026-11-16T05" and r["value"] != "":
            ng_h.setdefault(r["ts_utc"], {}).setdefault(r["entity"], float(r["value"]))
    bef, aft = {}, {}
    for ts, d_ in ng_h.items():
        if len(d_) != 13:
            continue
        lt = local(ts, ET); dy = lt.strftime("%Y-%m-%d")
        if "2026-10-18" <= dy <= "2026-10-31":
            bef.setdefault(lt.hour, []).append(sum(d_.values()))
        elif "2026-11-02" <= dy <= "2026-11-15":
            aft.setdefault(lt.hour, []).append(sum(d_.values()))
    B = {h: mean(v) for h, v in bef.items()}; A_ = {h: mean(v) for h, v in aft.items()}
    put("q197", "B19", B[19]); put("q197", "A19", A_[19]); put("q197", "B17", B[17]); put("q197", "A17", A_[17])
    put("q197", "evening_peak_before", max(range(15, 24), key=B.get)); put("q197", "evening_peak_after", max(range(15, 24), key=A_.get))

    # q199: nuclear planned
    pn = [r for r in rows("eia860m_planned_generators") if r["technology"] == "Nuclear"]
    put("q199", "n_planned", len(pn)); put("q199", "mw_planned", sum(float(r["nameplate_mw"]) for r in pn))
    put("q199", "earliest", min(r["planned_operation_date"] for r in pn)[:7])

    # q200: Henry Hub, the same days of December
    hh = {}
    for r in rows("eia_fuel_spot_prices"):
        if r["entity"] == "eia:henry_hub" and r["value"] != "":
            hh[r["ts_utc"][:10]] = float(r["value"])
    last = max(hh)
    d26 = [v for d_, v in hh.items() if "2026-12-01" <= d_ <= last]
    d25 = [v for d_, v in hh.items() if "2025-12-01" <= d_ <= "2025" + last[4:]]
    put("q200", "d26", mean(d26)); put("q200", "d25", mean(d25)); put("q200", "m25", mean([v for d_, v in hh.items() if d_[:7] == "2025-12"]))

    # compare
    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersL.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1[q]["figures"].get(k)
            n_ += 1
            if isinstance(v, str):
                ok = e_ == v
            else:
                ok = e_ is not None and not isinstance(e_, str) and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_l.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
