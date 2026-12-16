"""Chain 920, Part N, route 2: recount the headline figures of q221 to q240 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersN.json).

Written separately from build_n.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Usage: python count_csv_n.py   Writes count_check_n.txt beside it; exit 1 if any figure differs.
"""
import csv, json, os, sys
from datetime import date, datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
STATES = sorted("AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA RI SC SD TN TX UT VA VT WA WI WV WY".split())
SOUTH = "DE MD DC VA WV NC SC GA FL KY TN AL MS AR LA OK TX".split()
NENG = "CT ME MA NH RI VT".split()


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def mean(v):
    return sum(v) / len(v)


def med(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def eastern_day(ts):
    """The Eastern (America/New_York) calendar day of a UTC timestamp, US rules since 2007."""
    t = datetime.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)
    y = t.year
    mar = date(y, 3, 1); mar += timedelta(days=(6 - mar.weekday()) % 7 + 7)      # second Sunday of March
    nov = date(y, 11, 1); nov += timedelta(days=(6 - nov.weekday()) % 7)         # first Sunday of November
    start = datetime(mar.year, mar.month, mar.day, 7, tzinfo=timezone.utc)      # 2:00 EST = 7:00 UTC
    end = datetime(nov.year, nov.month, nov.day, 6, tzinfo=timezone.utc)        # 2:00 EDT = 6:00 UTC
    off = 4 if start <= t < end else 5
    return (t - timedelta(hours=off)).strftime("%Y-%m-%d")


def main():
    # ---------------- retail sales, customers, prices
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

    # q221
    m25 = [f"2025-{m:02d}" for m in range(1, 13)]
    bill, usd, mwh, nc = {}, {}, {}, {}
    for s in STATES:
        if all((s, "RES", m) in sal and (s, "RES", m) in cus and (s, "RES", m) in pri for m in m25):
            usd[s] = sum(sal[(s, "RES", m)] * pri[(s, "RES", m)] for m in m25); mwh[s] = sum(sal[(s, "RES", m)] for m in m25)
            nc[s] = mean([cus[(s, "RES", m)] for m in m25]); bill[s] = usd[s] / nc[s]
    for k, grp in (("south", SOUTH), ("neng", NENG)):
        put("q221", f"{k}_bill", sum(usd[s] for s in grp) / sum(nc[s] for s in grp))
        put("q221", f"{k}_cents", sum(usd[s] for s in grp) / sum(mwh[s] for s in grp) / 10)
        put("q221", f"{k}_mwh_home", sum(mwh[s] for s in grp) / sum(nc[s] for s in grp))
    ob = sorted(bill, key=lambda s: -bill[s])
    uu = sum(sal[("US", "RES", m)] * pri[("US", "RES", m)] for m in m25)
    put("q221", "US_bill", uu / mean([cus[("US", "RES", m)] for m in m25])); put("q221", "US_cents", uu / sum(sal[("US", "RES", m)] for m in m25) / 10)
    sx = {}
    for r in rows("eia_seds_residential_annual"):
        p = r["entity"].split(":")
        if r["ts_utc"][:4] == "2024" and p[1] in ("TERCV", "ESRCV", "NGRCV", "PARCV"):
            sx[(p[1], p[2])] = float(r["value"])
    for k, grp in (("south", SOUTH), ("neng", NENG)):
        h24 = sum(mean([cus[(s, "RES", f"2024-{m:02d}")] for m in range(1, 13)]) for s in grp)
        for code, kk in (("TERCV", "all"), ("ESRCV", "el"), ("PARCV", "oil")):
            put("q221", f"{k}_{kk}24_home", sum(sx[(code, s)] for s in grp) / h24)
    put("q221", "states_held", len(bill)); put("q221", "HI_bill", bill["HI"]); put("q221", "NM_bill", bill["NM"]); put("q221", "ma_bill_rank", ob.index("MA") + 1)

    # q224
    m26 = [f"2026-{m:02d}" for m in range(1, lme + 1)]
    w = {}
    for s in ["US"] + STATES:
        if all((s, c, m) in sal and (s, c, m) in pri for c in ("RES", "COM", "IND") for m in m26):
            for c in ("RES", "COM", "IND"):
                w[(s, c)] = sum(sal[(s, c, m)] * pri[(s, c, m)] for m in m26) / sum(sal[(s, c, m)] for m in m26)
    st4 = sorted({s for (s, c) in w if s != "US"})
    ri = {s: w[(s, "RES")] / w[(s, "IND")] for s in st4}
    put("q224", "US_RES_w", w[("US", "RES")]); put("q224", "US_IND_w", w[("US", "IND")]); put("q224", "US_COM_w", w[("US", "COM")])
    put("q224", "US_res_over_ind", w[("US", "RES")] / w[("US", "IND")]); put("q224", "states_held", len(st4)); put("q224", "n_over_2", sum(1 for s in st4 if ri[s] >= 2))
    o4 = sorted(st4, key=lambda s: -ri[s]); put("q224", "NY_res_over_ind", ri["NY"]); put("q224", "AK_res_over_ind", ri["AK"])
    put("q224", "US_res_over_ind_plain", mean([pri[("US", "RES", m)] for m in m26]) / mean([pri[("US", "IND", m)] for m in m26]))

    # q225
    hub = {r["ts_utc"][:10]: float(r["value"]) for r in rows("ercot_hub_prices_daily") if r["entity"] == "ercot:HB_BUSAVG" and r["variable"] == "rt_mean"}
    dem = {}
    for r in rows("eia930_daily_demand"):
        if r["entity"] in ("eia930:ERCO", "eia930:US48") and r["variable"] == "demand_mwh":
            dem[(r["entity"], r["ts_utc"][:10])] = float(r["value"])
    for y in (2024, 2025, 2026):
        d0 = date(y, 1, 1); d1 = date(y, lme + 1, 1) - timedelta(days=1) if lme < 12 else date(y, 12, 31)
        days = [(d0 + timedelta(days=i)).isoformat() for i in range((d1 - d0).days + 1)]
        wh = sum(hub[d] * dem[("eia930:ERCO", d)] for d in days) / sum(dem[("eia930:ERCO", d)] for d in days)
        hm = sum(pri[("TX", "RES", f"{y}-{m:02d}")] * sal[("TX", "RES", f"{y}-{m:02d}")] for m in range(1, lme + 1)) / sum(sal[("TX", "RES", f"{y}-{m:02d}")] for m in range(1, lme + 1))
        put("q225", f"whole_w_{y}", wh); put("q225", f"home_w_{y}", hm); put("q225", f"share_w_{y}", wh / hm * 100)
        put("q225", f"whole_plain_{y}", mean([hub[d] for d in days]))

    # gas tables
    gpr, gvo, hcn = {}, {}, {}
    for r in rows("eia_gas_prices_state_monthly"):
        if r["entity"].startswith("eia_gas_price:PRS:") and r["value"] != "":
            gpr[(r["entity"].split(":")[2], r["ts_utc"][:7])] = float(r["value"])
    for r in rows("eia_gas_consumption_state_monthly"):
        if r["entity"].startswith("eia_gas_consumption:VRS:") and r["value"] != "":
            gvo[(r["entity"].split(":")[2], r["ts_utc"][:7])] = float(r["value"])
    for r in rows("eia_gas_heat_content_monthly"):
        if r["value"] != "":
            hcn[(r["entity"].split("_")[-2], r["ts_utc"][:7])] = float(r["value"])
    lmg = max(int(m[5:]) for (c, m) in gpr if c == "NUS" and m[:4] == "2026")
    cd_ = {s: "S" + s for s in STATES}; cd_["US"] = "NUS"

    # q222
    pc = {}
    for s in ["US"] + STATES:
        c = cd_[s]; ms = [f"{y}-{m:02d}" for y in (2025, 2026) for m in range(1, lmg + 1)]
        if all((c, m) in gpr and (c, m) in gvo for m in ms):
            wp = {y: sum(gpr[(c, f"{y}-{m:02d}")] * gvo[(c, f"{y}-{m:02d}")] for m in range(1, lmg + 1)) / sum(gvo[(c, f"{y}-{m:02d}")] for m in range(1, lmg + 1)) for y in (2025, 2026)}
            pc[s] = (wp[2026] / wp[2025] - 1) * 100
            if s in ("US", "TX"):
                put("q222", f"{s}_w_2026", wp[2026])
    st2 = [s for s in pc if s != "US"]
    put("q222", "states_held", len(st2)); put("q222", "n_fell", sum(1 for s in st2 if pc[s] < 0)); put("q222", "US_w_pct", pc["US"])
    o2 = sorted(st2, key=lambda s: -pc[s]); put("q222", "TX_w_pct", pc["TX"]); put("q222", "NV_w_pct", pc["NV"])
    put("q222", "top_state_is_TX", "TX" if o2[0] == "TX" else o2[0])

    # q223
    ratio = {}
    for s in ["US"] + STATES:
        c = cd_[s]; ms = [f"2026-{m:02d}" for m in range(1, lmg + 1)]
        if all((c, m) in gpr and (c, m) in gvo and (c, m) in hcn and (s, "RES", m) in pri and (s, "RES", m) in sal for m in ms):
            gas = sum(gpr[(c, m)] * gvo[(c, m)] for m in ms) / sum(gvo[(c, m)] * hcn[(c, m)] / 1000 for m in ms)
            el = sum(pri[(s, "RES", m)] * sal[(s, "RES", m)] for m in ms) / sum(sal[(s, "RES", m)] * 3.412 for m in ms)
            ratio[s] = el / gas
            if s == "US":
                put("q223", "US_gas_mmbtu", gas); put("q223", "US_el_mmbtu", el)
    st3 = [s for s in ratio if s != "US"]
    put("q223", "US_el_over_gas", ratio["US"]); put("q223", "states_held", len(st3)); put("q223", "n_el_cheaper", sum(1 for s in st3 if ratio[s] < 1))
    put("q223", "AK_el_over_gas", ratio["AK"]); put("q223", "AR_el_over_gas", ratio["AR"])

    # q233
    lng = {r["ts_utc"][:7]: float(r["value"]) for r in rows("eia_gas_trade_monthly") if r["entity"] == "eia:N9133US2" and r["value"] != ""}
    for y in (2016, 2025):
        a = sum(lng[f"{y}-{m:02d}"] for m in range(1, 13)); b = sum(gvo[("NUS", f"{y}-{m:02d}")] for m in range(1, 13))
        put("q233", f"lng_{y}", a); put("q233", f"home_{y}", b); put("q233", f"lng_over_home_{y}", a / b)
    a = sum(lng[f"2026-{m:02d}"] for m in range(1, lmg + 1)); b = sum(gvo[("NUS", f"2026-{m:02d}")] for m in range(1, lmg + 1))
    put("q233", "lng_over_home_jan_2026", a / b)
    first = None
    for y in range(2016, 2026):
        if all(f"{y}-{m:02d}" in lng and ("NUS", f"{y}-{m:02d}") in gvo for m in range(1, 13)):
            if sum(lng[f"{y}-{m:02d}"] for m in range(1, 13)) > sum(gvo[("NUS", f"{y}-{m:02d}")] for m in range(1, 13)):
                first = first or y
    put("q233", "first_year_lng_more", first)

    # q226
    us48 = {d: v for (e, d), v in dem.items() if e == "eia930:US48"}
    nmore = 0; ny = 0
    for y in range(2019, 2026):
        days = [f"{y}-12-{d:02d}" for d in range(1, 26)]
        if all(d in us48 for d in days):
            ny += 1; nmore += us48[f"{y}-12-24"] > us48[f"{y}-12-25"]
    put("q226", "eve_2025", us48["2025-12-24"]); put("q226", "day_2025", us48["2025-12-25"]); put("q226", "n_eve_more", nmore)
    put("q226", "after_min_2025", min(us48[f"2025-12-{d:02d}"] for d in range(26, 32)))
    put("q226", "ord_med_2025", med([us48[f"2025-12-{d:02d}"] for d in range(1, 24)]))

    # q227
    hdd = {}
    for r in rows("noaa_cpc_degree_days_daily"):
        if r["entity"] == "cpc_dd:conus" and r["variable"] == "hdd" and "2025-12-01" <= r["ts_utc"][:10] <= "2026-02-28":
            hdd[r["ts_utc"][:10]] = float(r["value"])
    od = sorted(hdd, key=lambda d: (hdd[d], d))
    cold, mids = od[-1], [od[44], od[45]]
    put("q227", "cold_day", cold); put("q227", "hdd_cold", hdd[cold]); put("q227", "hdd_ord", mean([hdd[d] for d in mids]))
    want = {cold: "cold", mids[0]: "ord", mids[1]: "ord"}
    gen = {}
    for r in rows("eia930_region_fuel_hourly"):
        if not ("2025-12-31" <= r["ts_utc"][:10] <= "2026-03-01"):
            continue
        d = eastern_day(r["ts_utc"])
        if d in want and r["value"] != "":
            gen.setdefault((d, r["entity"]), {}).setdefault(r["variable"], []).append(float(r["value"]))
    regs = sorted({e for (d, e) in gen})
    nv = max(len(v) for v in gen.values())
    ok = [e for e in regs if all((d, e) in gen and len(gen[(d, e)]) == nv and all(len(x) == 24 for x in gen[(d, e)].values()) for d in want)]
    tot = {"cold": [0.0, 0.0, 0.0], "ord": [0.0, 0.0, 0.0]}
    for (d, e), vs in gen.items():
        if e in ok:
            t = tot[want[d]]
            t[0] += sum(vs.get("net_generation_coal_mw", [])); t[1] += sum(sum(x) for x in vs.values()); t[2] += sum(vs.get("net_generation_natural_gas_mw", []))
    put("q227", "coal_cold_pct", tot["cold"][0] / tot["cold"][1] * 100); put("q227", "coal_ord_pct", tot["ord"][0] / tot["ord"][1] * 100)
    put("q227", "coal_mwh_pct", (tot["cold"][0] / (tot["ord"][0] / 2) - 1) * 100); put("q227", "all_mwh_pct", (tot["cold"][1] / (tot["ord"][1] / 2) - 1) * 100)
    put("q227", "gas_cold_pct", tot["cold"][2] / tot["cold"][1] * 100)
    put("q227", "regions_left_out", [e.split(":")[1] for e in regs if e not in ok])

    # q228, q230
    sg = {}
    for r in rows("state_generation_mix_monthly"):
        if r["value"] != "":
            sg.setdefault((r["entity"].split(":")[1], r["ts_utc"][:7]), {})[r["variable"]] = float(r["value"])
    W, S = ["2025-12", "2026-01", "2026-02"], ["2025-06", "2025-07", "2025-08"]
    sh = {}
    for s in ["US"] + STATES:
        if all("net_generation_natural_gas_mwh" in sg.get((s, m), {}) for m in W + S):
            sh[s] = tuple(sum(sg[(s, m)]["net_generation_natural_gas_mwh"] for m in MM) / sum(sum(sg[(s, m)].values()) for m in MM) * 100 for MM in (W, S))
    st8 = [s for s in sh if s != "US"]
    put("q228", "RI_gas_w_pct", sh["RI"][0]); put("q228", "US_gas_w_pct", sh["US"][0]); put("q228", "US_gas_s_pct", sh["US"][1])
    put("q228", "n_winter_more", sum(1 for s in st8 if sh[s][0] - sh[s][1] > 0)); put("q228", "n_over_half_winter", sum(1 for s in st8 if sh[s][0] > 50)); put("q228", "states_held", len(st8))
    put("q228", "UT_pts", sh["UT"][0] - sh["UT"][1])
    sol = lambda m: sg[("US", m)]["net_generation_solar_mwh"]
    put("q230", "sol_2025_12", sol("2025-12")); put("q230", "sol_2020_12", sol("2020-12")); put("q230", "dec25_over_dec20", sol("2025-12") / sol("2020-12"))
    put("q230", "dec25_over_jun25", sol("2025-12") / sol("2025-06")); put("q230", "sol_over_coal_dec25", sol("2025-12") / sg[("US", "2025-12")]["net_generation_coal_mwh"])

    # q229
    ci = {r["ts_utc"][:7]: float(r["value"]) for r in rows("carbon_intensity_monthly") if r["entity"] == "eia930:US48" and r["variable"] == "intensity_generation"}
    nw = 0
    for y in range(2019, 2026):
        wv = mean([ci[f"{y}-{m:02d}"] for m in (1, 2, 12)]); sv = mean([ci[f"{y}-{m:02d}"] for m in (6, 7, 8)])
        nw += wv > sv
        if y == 2025:
            put("q229", "winter_2025", wv); put("q229", "summer_2025", sv)
    put("q229", "n_winter_dirtier", nw); put("q229", "max_2025", max(ci[f"2025-{m:02d}"] for m in range(1, 13))); put("q229", "min_2025", min(ci[f"2025-{m:02d}"] for m in range(1, 13)))

    # q231
    gas = {r["ts_utc"][:7]: float(r["value"]) for r in rows("eia_product_supplied_monthly") if r["entity"] == "eia_product_supplied:MGFUPUS2"}
    pj = {y: (gas[f"{y}-01"] / gas[f"{y}-07"] - 1) * 100 for y in range(2017, 2027) if f"{y}-01" in gas and f"{y}-07" in gas}
    put("q231", "jan_2026", gas["2026-01"]); put("q231", "jul_2026", gas["2026-07"]); put("q231", "mean_pct", mean(list(pj.values()))); put("q231", "min_pct", min(pj.values())); put("q231", "max_pct", max(pj.values()))

    # q232
    im = {}
    for r in rows("eia_crude_imports_by_country"):
        if r["value"] != "":
            im[(r["entity"][4:], r["ts_utc"][:7])] = float(r["value"])
    nmc = max(int(m[5:]) for (e, m) in im if e == "MCRIMUS2" and m[:4] == "2026")
    def shr(code, y):
        return sum(im.get((code, f"{y}-{m:02d}"), 0) for m in range(1, nmc + 1)) / sum(im[("MCRIMUS2", f"{y}-{m:02d}")] for m in range(1, nmc + 1)) * 100
    put("q232", "canada_pct_2026", shr("MCRIMUSCA2", 2026)); put("q232", "gulf_pct_2026", shr("MCRIMUSPG2", 2026)); put("q232", "gulf_pct_2001", shr("MCRIMUSPG2", 2001))
    put("q232", "mexico_pct_2026", shr("MCRIMUSMX2", 2026)); put("q232", "saudi_pct_2026", shr("MCRIMUSSA2", 2026)); put("q232", "canada_pct_2001", shr("MCRIMUSCA2", 2001))
    put("q232", "canada_over_gulf_first", next(y for y in range(2001, 2027) if shr("MCRIMUSCA2", y) > shr("MCRIMUSPG2", y)))
    put("q232", "canada_over_half_first", next(y for y in range(2001, 2027) if shr("MCRIMUSCA2", y) > 50)); put("q232", "canada_pct_2019", shr("MCRIMUSCA2", 2019)); put("q232", "gulf_pct_2014", shr("MCRIMUSPG2", 2014))
    put("q232", "total_kbd_2026", mean([im[("MCRIMUS2", f"2026-{m:02d}")] for m in range(1, nmc + 1)]))

    # q234
    wc = {}
    for r in rows("eia_world_coal_annual"):
        if r["variable"] == "production" and r["entity"] in ("eia_intl:USA:7", "eia_intl:WORL:7", "eia_intl:CHN:7") and r["value"] != "":
            wc[(r["entity"].split(":")[1], r["ts_utc"][:4])] = float(r["value"])
    ly = max(y for (c, y) in wc if c == "USA")
    put("q234", f"us_pct_{ly}", wc[("USA", ly)] / wc[("WORL", ly)] * 100); put("q234", "us_pct_2008", wc[("USA", "2008")] / wc[("WORL", "2008")] * 100)
    put("q234", f"china_pct_{ly}", wc[("CHN", ly)] / wc[("WORL", ly)] * 100)
    yy = [y for (c, y) in wc if c == "USA" and ("WORL", y) in wc]
    put("q234", "us_pct_peak_year", max(yy, key=lambda y: wc[("USA", y)] / wc[("WORL", y)])); put("q234", "us_tons_pct_since_2008", (wc[("USA", ly)] / wc[("USA", "2008")] - 1) * 100)

    # q235, q238
    pop = {r["ts_utc"][:4]: float(r["value"]) for r in rows("eia_seds_residential_annual") if r["entity"] == "eia_seds_res:TPOPP:US"}
    pp = {}
    for y in range(2001, 2026):
        if str(y) in pop and all(("US", "ALL", f"{y}-{m:02d}") in sal for m in range(1, 13)):
            pp[y] = (sum(sal[("US", "ALL", f"{y}-{m:02d}")] for m in range(1, 13)) / pop[str(y)], sum(sal[("US", "RES", f"{y}-{m:02d}")] for m in range(1, 13)) / pop[str(y)])
    l5 = max(pp)
    put("q235", f"all_pp_{l5}", pp[l5][0]); put("q235", "all_pp_2001", pp[2001][0]); put("q235", "all_pp_pct", (pp[l5][0] / pp[2001][0] - 1) * 100)
    put("q235", "res_pp_pct", (pp[l5][1] / pp[2001][1] - 1) * 100); put("q235", "peak_year_all", max(pp, key=lambda y: pp[y][0]))
    co2 = {r["ts_utc"][:4]: float(r["value"]) for r in rows("eia_power_co2_state_annual") if r["entity"] == "eia_power_co2:US:ALL" and r["variable"] == "co2"}
    tpp = {y: co2[y] / pop[y] for y in co2 if y in pop}
    l8 = max(tpp)
    put("q238", f"t_pp_{l8}", tpp[l8]); put("q238", "t_pp_1990", tpp["1990"]); put("q238", "peak_year", max(tpp, key=lambda y: tpp[y])); put("q238", "peak_t_pp", max(tpp.values()))

    # q236
    ev, ports = {}, {}
    yv = max(r["ts_utc"] for r in rows("afdc_vehicle_registrations_annual") if r["variable"] == "registrations_ev")
    for r in rows("afdc_vehicle_registrations_annual"):
        if r["variable"] == "registrations_ev" and r["ts_utc"] == yv:
            ev[r["geo"][3:]] = float(r["value"])
    yc = max(r["ts_utc"] for r in rows("afdc_ev_charging_state_annual") if r["variable"] == "ev_ports")
    for r in rows("afdc_ev_charging_state_annual"):
        if r["variable"] == "ev_ports" and r["ts_utc"] == yc:
            ports[r["geo"][3:]] = float(r["value"])
    both = [s for s in STATES if s in ev and s in ports]
    rr = {s: ev[s] / ports[s] for s in both}
    put("q236", "us_ev_per_port", sum(ev[s] for s in both) / sum(ports[s] for s in both)); put("q236", "NJ_ev_per_port", rr["NJ"]); put("q236", "WY_ev_per_port", rr["WY"])
    put("q236", "ca_rank", sorted(both, key=lambda s: -rr[s]).index("CA") + 1); put("q236", "states_held", len(both))

    # q237
    di = {}
    for r in rows("eia_state_source_disposition_annual"):
        if r["entity"] == "eia_state_disposition:US" and r["value"] != "":
            di[(r["variable"], r["ts_utc"][:4])] = float(r["value"])
    yrs = sorted(y for (v, y) in di if v == "estimated_losses")
    lp = {y: di[("estimated_losses", y)] / di[("total_disposition", y)] * 100 for y in yrs}
    put("q237", f"loss_pct_{yrs[-1]}", lp[yrs[-1]]); put("q237", f"direct_pct_{yrs[-1]}", di[("direct_use", yrs[-1])] / di[("total_disposition", yrs[-1])] * 100)
    put("q237", "loss_max", max(lp.values())); put("q237", "loss_min", min(lp.values())); put("q237", "loss_max_year", max(lp, key=lambda y: lp[y]))

    # q240
    mw = {}; yrs40 = {}
    for r in rows("eia860m_operating_generators"):
        if r["technology_group"] == "solar" and r["operating_year"] in ("2023", "2024", "2025"):
            m = int(float(r["operating_month"])); mw[m] = mw.get(m, 0) + float(r["capacity_mw"])
            yrs40[(r["operating_year"], m)] = yrs40.get((r["operating_year"], m), 0) + float(r["capacity_mw"])
    tot = sum(mw.values())
    put("q240", "all3_mw", tot); put("q240", "m12_mw", mw[12]); put("q240", "m12_pct", mw[12] / tot * 100); put("q240", "m11_pct", mw[11] / tot * 100)
    for y in ("2023", "2024", "2025"):
        put("q240", f"dec_pct_{y}", yrs40[(y, 12)] / sum(v for (yy_, m), v in yrs40.items() if yy_ == y) * 100)

    # compare
    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersN.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1[q]["figures"].get(k)
            if k == "top_state_is_TX":
                e_ = r1[q]["figures"]["order"][0]
            n_ += 1
            if isinstance(v, (str, list)) or isinstance(e_, (str, list)) or v is None:
                ok = (str(e_) == str(v))
            else:
                ok = e_ is not None and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_n.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
