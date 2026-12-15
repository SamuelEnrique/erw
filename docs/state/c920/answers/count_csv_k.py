"""Chain 920, Part K, route 2: recount the headline figures of q161 to q180 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersK.json).

Written separately from build_k.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Usage: python count_csv_k.py   Writes count_check_k.txt beside it; exit 1 if any figure differs.
"""
import csv, json, os, sys
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
STATES = set("AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA RI SC SD TN TX UT VA VT WA WI WV WY".split())
CT = ZoneInfo("America/Chicago")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def mean(v):
    return sum(v) / len(v)


def central_hour(ts):
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(CT)


def main():
    # q161, q162, q164: weekly retail fuel prices
    reg, dsl = {}, {}
    for r in rows("eia_retail_fuel_prices"):
        if r["value"] == "":
            continue
        if r["entity"] == "eia:EMM_EPMR_PTE_NUS_DPG":
            reg[r["ts_utc"][:10]] = float(r["value"])
        elif r["entity"] == "eia:EMD_EPD2D_PTE_NUS_DPG":
            dsl[r["ts_utc"][:10]] = float(r["value"])
    w26 = {d: v for d, v in reg.items() if d[:4] == "2026"}
    lo = min(w26, key=w26.get); hi = max(w26, key=w26.get)
    put("q161", "lo26", w26[lo]); put("q161", "hi26", w26[hi]); put("q161", "lo26_wk", lo); put("q161", "hi26_wk", hi); put("q161", "n26", len(w26))
    common = sorted(set(reg) & set(dsl))
    under = [d for d in common if dsl[d] < reg[d]]
    put("q162", "last_week", under[-1]); put("q162", "n_cheaper", len(under)); put("q162", "n_all", len(common))
    put("q162", "d_now", dsl[common[-1]]); put("q162", "g_now", reg[common[-1]])
    g16 = [v for d, v in reg.items() if d[:4] == "2016" and int(d[5:7]) <= 9]
    g26 = [v for d, v in reg.items() if d[:4] == "2026" and int(d[5:7]) <= 9]
    e = {r["ts_utc"][:7]: float(r["value"]) for r in rows("eia_retail_electricity_prices") if r["entity"] == "eia:retail_price:US:RES" and r["value"] != ""}
    e16 = [e[f"2016-{m:02d}"] for m in range(1, 10)]; e26 = [e[f"2026-{m:02d}"] for m in range(1, 10)]
    put("q164", "e_pct", (mean(e26) / mean(e16) - 1) * 100); put("q164", "g_pct", (mean(g26) / mean(g16) - 1) * 100)

    # q163, q167: stocks against product supplied
    stk = {}
    for r in rows("eia_petroleum_stocks_weekly"):
        if r["entity"] in ("eia:WGTSTUS1", "eia:WCSSTUS1") and r["value"] != "":
            stk.setdefault(r["entity"], {})[r["ts_utc"][:10]] = float(r["value"])
    use = {}
    for r in rows("eia_product_supplied_monthly"):
        if r["variable"] == "product_supplied_per_day" and r["entity"] in ("eia_product_supplied:MGFUPUS2", "eia_product_supplied:MTTUPUS2") and r["value"] != "":
            use.setdefault(r["entity"], {})[r["ts_utc"][:7]] = float(r["value"])
    gs = stk["eia:WGTSTUS1"]; gl = max(gs)
    g7 = (date.fromisoformat(gl) - timedelta(days=364 * 7)).isoformat()
    gu = use["eia_product_supplied:MGFUPUS2"]; m12 = sorted(gu)[-12:]
    put("q163", "days_now", gs[gl] / mean([gu[m] for m in m12]))
    put("q163", "days_19", gs[g7] / mean([gu[m] for m in gu if "2018-12" <= m <= "2019-11"]))
    sp = stk["eia:WCSSTUS1"]; sl = max(sp)
    tu = use["eia_product_supplied:MTTUPUS2"]; t12 = sorted(tu)[-12:]
    u12 = mean([tu[m] for m in t12])
    put("q167", "days_now", sp[sl] / u12); put("q167", "days_peak_at_today_use", max(sp.values()) / u12)
    net = {}
    for r in rows("eia_petroleum_supply_weekly"):
        if r["entity"] in ("eia:WTTNTUS2", "eia:WCRNTUS2") and r["ts_utc"][:4] == "2026" and r["value"] != "":
            net.setdefault(r["entity"], []).append(float(r["value"]))
    put("q167", "net_all26", mean(net["eia:WTTNTUS2"])); put("q167", "net_all26_max", max(net["eia:WTTNTUS2"]))
    put("q167", "days_net_crude", sp[sl] / mean(net["eia:WCRNTUS2"]))
    e20 = max(d for d in sp if d <= "2020-12-31")
    put("q167", "days_20", sp[e20] / mean([tu[m] for m in tu if m[:4] == "2020"]))

    # q165, q166, q168: retail sales and customers by state
    rs = {}
    for r in rows("eia_retail_sales_monthly"):
        if r["value"] == "":
            continue
        _, kind, st, sec = r["entity"].split(":")
        rs[(kind, st, sec, r["ts_utc"][:7])] = float(r["value"])
    W, S = ("2024-12", "2025-01", "2025-02"), ("2025-06", "2025-07", "2025-08")

    def per_home(st, months):
        return sum(rs[("retail_sales", st, "RES", m)] for m in months) / mean([rs[("customers", st, "RES", m)] for m in months])
    win = 0
    for st in STATES:
        if per_home(st, W) > per_home(st, S):
            win += 1
    put("q165", "n_winter", win); put("q165", "US_w_over_s", (per_home("US", W) / per_home("US", S) - 1) * 100)
    put("q165", "ND_w_over_s", (per_home("ND", W) / per_home("ND", S) - 1) * 100)
    y15 = [f"2015-{m:02d}" for m in range(1, 13)]; y25 = [f"2025-{m:02d}" for m in range(1, 13)]
    less = sum(1 for st in STATES if per_home(st, y25) < per_home(st, y15))
    put("q166", "n_less", less); put("q166", "US_pct", (per_home("US", y25) / per_home("US", y15) - 1) * 100)
    put("q166", "DC_pct", (per_home("DC", y25) / per_home("DC", y15) - 1) * 100)
    rec = 0
    for st in STATES:
        ms = {m: v for (k, s_, sec, m), v in rs.items() if k == "retail_sales" and s_ == st and sec == "ALL"}
        if max(ms, key=ms.get)[:4] == "2026":
            rec += 1
    put("q168", "n_record", rec)

    # q169, q175, q176, q179, q180: generation by state and source
    gen = {}
    for r in rows("eia_state_generation_monthly"):
        if r["value"] == "":
            continue
        _, _, st, src = r["entity"].split(":")
        k = (st, src, r["ts_utc"][:7])
        assert k not in gen, k
        gen[k] = float(r["value"])

    def g(st, src, months):
        return sum(gen.get((st, src, m), 0.0) for m in months)
    sold = lambda st: sum(rs[("retail_sales", st, "ALL", m)] for m in y25)
    for st in ("WY", "DC", "US"):
        put("q169", f"{st}_r", g(st, "ALL", y25) / sold(st))
    lm = max(int(m[5:7]) for (s_, src, m) in gen if s_ == "US" and m[:4] == "2026")
    m26 = [f"2026-{m:02d}" for m in range(1, lm + 1)]; m25 = [f"2025-{m:02d}" for m in range(1, lm + 1)]
    put("q175", "NUC26", g("US", "NUC", m26)); put("q175", "COW26", g("US", "COW", m26))
    put("q175", "nuc_over_coal25", (g("US", "NUC", m25) / g("US", "COW", m25) - 1) * 100)
    put("q176", "WS26", g("US", "WND", m26) + g("US", "SUN", m26)); put("q176", "NUC26", g("US", "NUC", m26))
    put("q176", "ws_over_nuc25", ((g("US", "WND", m25) + g("US", "SUN", m25)) / g("US", "NUC", m25) - 1) * 100)
    above = []
    for y in sorted({m[:4] for (s_, src, m) in gen if s_ == "US" and src == "NUC"}):
        ms = [f"{y}-{m:02d}" for m in range(1, lm + 1)]
        r_ = (g("US", "WND", ms) + g("US", "SUN", ms)) / g("US", "NUC", ms)
        put("q176", f"r_{y}", r_)
        if r_ > 1:
            above.append(y)
    put("q176", "years_above", ",".join(above))
    pet = {st: g(st, "PET", y25) / g(st, "ALL", y25) * 100 for st in STATES if any((st, "PET", m) in gen for m in y25)}
    put("q179", "HI_sh", pet["HI"]); put("q179", "n_over_1pct", sum(1 for v in pet.values() if v >= 1)); put("q179", "n_with", len(pet))
    hyc = {st: g(st, "HYC", y25) / g(st, "ALL", y25) * 100 for st in STATES if any((st, "HYC", m) in gen for m in y25)}
    put("q180", "WA_sh", hyc["WA"]); put("q180", "VT_sh", hyc["VT"]); put("q180", "n_over_half", sum(1 for v in hyc.values() if v >= 50))

    # q170, q178: EIA-930 regions, by Central hour
    fos = ("net_generation_natural_gas_mw", "net_generation_coal_mw")
    hr = {}
    wind = {}
    for r in rows("eia930_region_fuel_hourly"):
        t = r["ts_utc"]
        if t[:4] not in ("2025", "2026") or r["value"] == "":
            continue
        lt = central_hour(t)
        if lt.year == 2025 and lt.month == 12:
            hr.setdefault(t, {})[(r["entity"], r["variable"])] = float(r["value"])
        if r["entity"] == "eia930:TEX" and r["variable"] == "net_generation_wind_mw" and lt.year == 2026 and lt.date() <= date(2026, 12, 14):
            wind.setdefault(lt.hour, {})[t] = float(r["value"])
    F = {}; A_ = {}
    for t, d in hr.items():
        if len({e for e, v in d}) != 13:
            continue
        h = central_hour(t).hour
        F[h] = F.get(h, 0.0) + sum(v for (e, var), v in d.items() if var in fos)
        A_[h] = A_.get(h, 0.0) + sum(d.values())
    put("q170", "s12", F[12] / A_[12] * 100); put("q170", "s19", F[19] / A_[19] * 100)
    wm = {h: mean(list(wind[h].values())) for h in wind}
    put("q178", "night_0_6", mean([wm[h] for h in range(6)])); put("q178", "day_10_16", mean([wm[h] for h in range(10, 16)]))
    put("q178", "highest_hour", max(wm, key=wm.get)); put("q178", "lowest_hour", min(wm, key=wm.get))

    # q171 to q173: EIA-860M
    gens = [r for r in rows("eia860m_operating_generators") if r["eia_status"] == "OP"]
    nu = [r for r in gens if r["technology"] == "Nuclear"]
    put("q171", "n", len(nu)); put("q171", "n_old", sum(1 for r in nu if float(r["operating_year"]) <= 1976))
    tot = sum(float(r["nameplate_mw"]) for r in gens if r["technology"] and r["nameplate_mw"] != "")
    old = sum(float(r["nameplate_mw"]) for r in gens if r["technology"] and r["nameplate_mw"] != "" and float(r["operating_year"]) <= 1976)
    put("q172", "old_share", old / tot * 100); put("q172", "all", tot)
    yrs = [float(r["operating_year"]) for r in gens]
    put("q173", "oldest", min(yrs)); put("q173", "n_pre1940", sum(1 for y in yrs if y < 1940))

    # q174: dry gas production, January to the latest month
    ng = {r["ts_utc"][:7]: float(r["value"]) for r in rows("eia_primary_energy_monthly") if r["entity"] == "eia:NGPRBUS" and r["variable"] == "production" and r["value"] != ""}
    lmm = int(max(ng)[5:7])
    by = {}
    for m, v in ng.items():
        if int(m[5:7]) <= lmm:
            by[m[:4]] = by.get(m[:4], 0.0) + v
    put("q174", "y2026", by["2026"]); put("q174", "rank_2026", 1 + sum(1 for y, v in by.items() if v > by["2026"])); put("q174", "years", len(by))

    # q177: ERCOT day-ahead at the hub average, by Central hour, December 2025
    pr = {}
    for r in rows("ercot_all_hub_prices_history"):
        if r["entity"] != "ercot:HB_HUBAVG" or r["variable"] != "spp_dam" or r["ts_utc"][:4] not in ("2025", "2026"):
            continue
        lt = central_hour(r["ts_utc"])
        if lt.year == 2025 and lt.month == 12:
            pr.setdefault(lt.hour, {}).setdefault(r["ts_utc"], float(r["value"]))
    pm = {h: mean(list(pr[h].values())) for h in pr}
    put("q177", "m25_14", pm[14]); put("q177", "m25_03", pm[3]); put("q177", "cheapest_hour_25", min(pm, key=pm.get)); put("q177", "dearest_hour_25", max(pm, key=pm.get))

    # compare
    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersK.json"), encoding="utf-8"))["answers"]}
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
    open(os.path.join(HERE, "count_check_k.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
