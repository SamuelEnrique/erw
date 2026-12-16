"""Chain 920, Part P, route 2: recount the headline figures of q261 to q280 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersP.json).

Written separately from build_p.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Times are converted with the standard library's zoneinfo. q273 is refused by both routes and has no figures.
Usage: python count_csv_p.py   Writes count_check_p.txt beside it; exit 1 if any figure differs.
"""
import csv, datetime as dt, json, os, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
STATES = sorted("AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA RI SC SD TN TX UT VA VT WA WI WV WY".split())
ETZ, CTZ = ZoneInfo("America/New_York"), ZoneInfo("America/Chicago")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def raw(table):
    """csv.reader rows of a large table: the header row first."""
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.reader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def local_day(ts, tz):
    return dt.datetime.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=dt.timezone.utc).astimezone(tz).strftime("%Y-%m-%d")


def med(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def mon(y):
    return [f"{y}-{m:02d}" for m in range(1, 13)]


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

    def cents(st, sec, months):
        return sum(sal[(st, sec, m)] * pri[(st, sec, m)] for m in months) / sum(sal[(st, sec, m)] for m in months) / 10

    # ---------------- q261, q262: daily demand of the lower 48
    dem = {}
    for r in rows("eia930_daily_demand"):
        if r["entity"] == "eia930:US48" and r["variable"] == "demand_mwh" and r["value"] != "":
            dem.setdefault(r["ts_utc"][:10], float(r["value"]))
    more = []
    for y in range(2019, 2026):
        d0 = dt.date(y, 1, 1)
        days = [(d0 + dt.timedelta(days=i)).isoformat() for i in range((dt.date(y + 1, 1, 1) - d0).days)]
        v = [dem[d] for d in days]
        wk = [sum(v[i:i + 7]) / 7 for i in range(len(v) - 6)]
        ix = days.index(f"{y}-12-25"); iq = wk.index(min(wk))
        put("q261", f"quiet_from_{y}", days[iq]); put("q261", f"xmas_rank_{y}", 1 + sum(1 for w in wk if w < wk[ix]))
        put("q261", f"xmas_week_{y}", wk[ix]); put("q261", f"quiet_week_{y}", wk[iq]); put("q261", f"year_{y}", sum(v) / len(v))
        put("q262", f"nye_vs_eve_{y}", (dem[f"{y}-12-31"] / dem[f"{y}-12-24"] - 1) * 100)
        if dem[f"{y}-12-31"] > dem[f"{y}-12-24"]:
            more.append(str(y))
    put("q261", "xmas_vs_year_2025", (R2["q261"]["xmas_week_2025"] / R2["q261"]["year_2025"] - 1) * 100)
    put("q262", "nye_2025", dem["2025-12-31"]); put("q262", "eve_2025", dem["2025-12-24"]); put("q262", "years_nye_more", ",".join(more))

    # ---------------- q263: weekly storage, lower 48
    st_ = {}
    for r in rows("eia_gas_storage_weekly"):
        if r["entity"] == "eia:NW2_EPG0_SWO_R48_BCF" and r["value"] != "":
            st_.setdefault(r["ts_utc"][:10], float(r["value"]))
    ws = sorted(st_)
    chg = [(ws[i], st_[ws[i]] - st_[ws[i - 1]]) for i in range(1, len(ws))
           if (dt.date.fromisoformat(ws[i]) - dt.date.fromisoformat(ws[i - 1])).days == 7]
    rec = min(c for d, c in chg)
    put("q263", "record_change", rec); put("q263", "record_weeks", ",".join(d for d, c in chg if c == rec))
    put("q263", "winter_median", med([c for d, c in chg if d[5:7] in ("12", "01", "02")]))
    first = [d for d, c in chg if c == rec][0]
    put("q263", "rec_after", st_[first]); put("q263", "rec_before", st_[ws[ws.index(first) - 1]])

    # ---------------- q264: the windiest day of 2026 (every region, every hour)
    it = raw("eia930_region_fuel_hourly"); h = next(it); ie, iv, it_, ix_ = h.index("entity"), h.index("variable"), h.index("ts_utc"), h.index("value")
    seen = set(); hours = {}; wind = {}; alld = {}
    for r in it:
        if r[it_] < "2026-01-01T05:00:00Z" or not r[iv].startswith("net_generation_") or r[ix_] == "":
            continue
        k = (r[ie], r[iv], r[it_])
        if k in seen:
            continue
        seen.add(k)
        d = local_day(r[it_], ETZ)
        hours.setdefault((d, r[ie]), set()).add(r[it_])
        alld[d] = alld.get(d, 0.0) + float(r[ix_])
        if r[iv] == "net_generation_wind_mw":
            wind[d] = wind.get(d, 0.0) + float(r[ix_])
    regs = sorted(set(e for (d, e) in hours))

    def nh(d):
        a = dt.datetime.fromisoformat(d).replace(tzinfo=ETZ); b = (dt.datetime.fromisoformat(d) + dt.timedelta(days=1)).replace(tzinfo=ETZ)
        return int((b - a).total_seconds() // 3600)
    full = sorted(d for d in alld if all(len(hours.get((d, e), ())) == nh(d) for e in regs))
    sh = {d: wind.get(d, 0.0) / alld[d] * 100 for d in full}
    put("q264", "days", len(full)); put("q264", "windiest_day", max(sh, key=sh.get)); put("q264", "max_share_pct", max(sh.values()))
    put("q264", "least_day", min(sh, key=sh.get)); put("q264", "median_share_pct", med(list(sh.values())))
    put("q264", "year_share_pct", sum(wind.get(d, 0.0) for d in full) / sum(alld[d] for d in full) * 100)

    # ---------------- q265: Texas hub, day-ahead, dearest hour against cheapest
    it = raw("ercot_all_hub_prices_history"); h = next(it); ie, iv, it_, ix_ = h.index("entity"), h.index("variable"), h.index("ts_utc"), h.index("value")
    hp = {}
    for r in it:
        if r[ie] != "ercot:HB_HUBAVG" or r[iv] != "spp_dam":
            continue
        t = r[it_]
        if ("2025-07-01T05" <= t < "2025-08-01T05") or ("2025-12-01T06" <= t < "2026-01-01T06") or ("2026-12-01T06" <= t < "2026-12-15T06"):
            hp.setdefault(t, float(r[ix_]))
    byd = {}
    for t, v in hp.items():
        byd.setdefault(local_day(t, CTZ), []).append(v)
    for k, pre in (("jul25", "2025-07"), ("dec25", "2025-12"), ("dec26", "2026-12")):
        ds = sorted(d for d in byd if d[:7] == pre)
        gap = {d: max(byd[d]) - min(byd[d]) for d in ds}
        put("q265", f"{k}_gap", sum(gap.values()) / len(ds)); put("q265", f"{k}_hi", sum(max(byd[d]) for d in ds) / len(ds))
        put("q265", f"{k}_lo", sum(min(byd[d]) for d in ds) / len(ds)); put("q265", f"{k}_widest", max(gap, key=gap.get)); put("q265", f"{k}_days", len(ds))

    # ---------------- q266: states above 20 cents
    for y, ms in [(y, mon(y)) for y in range(2020, 2026)] + [(2026, m26)]:
        ov = [s for s in STATES if all((s, "RES", m) in sal and (s, "RES", m) in pri for m in ms) and cents(s, "RES", ms) > 20]
        put("q266", f"n_over20_{y}", len(ov))
        if y in (2020, 2025):
            put("q266", f"over20_{y}", ",".join(ov))

    # ---------------- q267: monthly bills over $200
    bill = {}
    for ms in (mon(2025), m26):
        for s in STATES + ["US"]:
            for m in ms:
                if (s, "RES", m) in sal and (s, "RES", m) in pri and cus.get((s, "RES", m), 0) > 0:
                    bill[(s, m)] = sal[(s, "RES", m)] / cus[(s, "RES", m)] * pri[(s, "RES", m)]
    o25 = sorted(set(s for (s, m) in bill if s != "US" and m[:4] == "2025" and bill[(s, m)] > 200))
    top = max(((s, m) for (s, m) in bill if s != "US" and m[:4] == "2025"), key=lambda k: bill[k])
    put("q267", "states_over200_2025", ",".join(o25)); put("q267", "months_over200_2025", sum(1 for (s, m) in bill if s != "US" and m[:4] == "2025" and bill[(s, m)] > 200))
    put("q267", "top_2025", f"{top[0]} {top[1]}"); put("q267", "top_bill_2025", bill[top])
    put("q267", "us_max_bill_2025", max(bill[("US", m)] for m in mon(2025)))
    put("q267", "n_states_over200_2026", len(set(s for (s, m) in bill if s != "US" and m[:4] == "2026" and bill[(s, m)] > 200)))

    # ---------------- q268, q270, q274: SEDS residential
    sd = {}
    for r in rows("eia_seds_residential_annual"):
        p = r["entity"].split(":")
        if r["value"] != "":
            sd.setdefault((p[1], p[2], r["ts_utc"][:4]), float(r["value"]))
    ly = max(y for (c, s, y) in sd if c == "ESRCV" and s == "US")
    el = {s: sd[("ESRCV", s, ly)] / sd[("TERCV", s, ly)] * 100 for s in STATES + ["US"] if ("ESRCV", s, ly) in sd and ("TERCV", s, ly) in sd}
    put("q268", "el_share_US", el["US"]); put("q268", "ng_share_US", sd[("NGRCV", "US", ly)] / sd[("TERCV", "US", ly)] * 100)
    put("q268", "pa_share_US", sd[("PARCV", "US", ly)] / sd[("TERCV", "US", ly)] * 100)
    s8 = [s for s in STATES if s in el]
    put("q268", "lowest", min(s8, key=el.get)); put("q268", "highest", max(s8, key=el.get)); put("q268", "n_over_half", sum(1 for s in s8 if el[s] > 50))
    yrs = sorted(set(y for (c, s, y) in sd if c == "NGRCV" and s == "US"))
    cnt = {y: [s for s in STATES if ("NGRCV", s, y) in sd and ("ESRCV", s, y) in sd and sd[("NGRCV", s, y)] > sd[("ESRCV", s, y)]] for y in yrs}
    put("q270", f"n_{ly}", len(cnt[ly])); put("q270", "peak_year", int(max(yrs, key=lambda y: len(cnt[y]))))
    put("q270", "closest_last", max((s for s in STATES if ("NGRCV", s, ly) in sd), key=lambda s: sd[("NGRCV", s, ly)] / sd[("ESRCV", s, ly)]))

    # ---------------- q269: homes against businesses
    for sec in ("RES", "COM", "IND"):
        put("q269", f"pct_{sec}_25_20", (cents("US", sec, mon(2025)) / cents("US", sec, mon(2020)) - 1) * 100)
        put("q269", f"pct_{sec}_26_20", (cents("US", sec, m26) / cents("US", sec, [f"2020-{m:02d}" for m in range(1, lme + 1)]) - 1) * 100)
    put("q269", "price_RES_2025", cents("US", "RES", mon(2025))); put("q269", "price_RES_2020", cents("US", "RES", mon(2020)))
    nmore = [s for s in STATES if all((s, c, m) in sal and (s, c, m) in pri for c in ("RES", "COM") for m in mon(2020) + mon(2025))
             and cents(s, "RES", mon(2025)) / cents(s, "RES", mon(2020)) > cents(s, "COM", mon(2025)) / cents(s, "COM", mon(2020))]
    put("q269", "n_states_res_faster", len(nmore))

    # ---------------- q271: gasoline for each American (census population, the 50 states and DC)
    gas = {}
    for r in rows("eia_product_supplied_monthly"):
        if r["entity"] == "eia_product_supplied:MGFUPUS1" and r["value"] != "":
            gas.setdefault(r["ts_utc"][:7], float(r["value"]))
    pop, seenc = {}, set()
    for r in rows("census_county_population"):
        if r["variable"] == "population_estimate" and not r["entity"].startswith("census:county:72") and r["value"] != "":
            k = (r["entity"], r["ts_utc"][:4])
            if k not in seenc:
                seenc.add(k); pop[k[1]] = pop.get(k[1], 0.0) + float(r["value"])
    gpp = {y: sum(gas[m] for m in mon(y)) * 42000 / pop[str(y)] for y in range(2018, 2026) if str(y) in pop and all(m in gas for m in mon(y))}
    for y, v in gpp.items():
        put("q271", f"gal_pp_{y}", v)
    put("q271", "peak_year", max(gpp, key=gpp.get))

    # ---------------- q272: net imports, weighted by days
    ni = {}
    for r in rows("eia_net_imports_monthly"):
        if r["entity"] in ("eia_net_imports:MCRNTUS2", "eia_net_imports:MTTNTUS2") and r["value"] != "":
            ni.setdefault((r["entity"][-8:-1], r["ts_utc"][:7]), float(r["value"]))

    def dim(m):
        y, mm = int(m[:4]), int(m[5:])
        return ((dt.date(y + (mm == 12), mm % 12 + 1, 1)) - dt.date(y, mm, 1)).days
    lm = max(int(m[5:]) for (k, m) in ni if k == "MCRNTUS" and m[:4] == "2026")
    for k, nm in (("MCRNTUS", "cr"), ("MTTNTUS", "tt")):
        for y, ms in ((2015, mon(2015)), (2025, mon(2025)), (2026, [f"2026-{m:02d}" for m in range(1, lm + 1)])):
            put("q272", f"net_{nm}_{y}", sum(ni[(k, m)] * dim(m) for m in ms) / sum(dim(m) for m in ms))

    # ---------------- q274: homes' gas for each American
    gc = {}
    for r in rows("eia_gas_consumption_state_monthly"):
        p = r["entity"].split(":")
        if r["value"] != "":
            gc.setdefault((p[1], p[2], r["ts_utc"][:7]), float(r["value"]))
    cpp = {y: sum(gc[("VRS", "NUS", m)] for m in mon(y)) * 1e6 / sd[("TPOPP", "US", str(y))] for y in range(2001, 2026)
           if all(("VRS", "NUS", m) in gc for m in mon(y)) and ("TPOPP", "US", str(y)) in sd}
    y1 = max(cpp)
    put("q274", "cf_pp_2001", cpp[2001]); put("q274", f"cf_pp_{y1}", cpp[y1]); put("q274", "cf_pp_pct", (cpp[y1] / cpp[2001] - 1) * 100)
    put("q274", "peak_year", max(cpp, key=cpp.get)); put("q274", "low_year", min(cpp, key=cpp.get))

    # ---------------- q275: power plants' gas by state
    ve = {}
    for s in STATES:
        if all(("VEU", "S" + s, m) in gc for m in mon(2010) + mon(2025)):
            ve[s] = (sum(gc[("VEU", "S" + s, m)] for m in mon(2010)), sum(gc[("VEU", "S" + s, m)] for m in mon(2025)))
    rk = sorted(ve, key=lambda s: -ve[s][1])
    put("q275", "first", rk[0]); put("q275", "second", rk[1]); put("q275", f"{rk[0]}_2025", ve[rk[0]][1]); put("q275", f"{rk[0]}_pct", (ve[rk[0]][1] / ve[rk[0]][0] - 1) * 100)
    us = [sum(gc[("VEU", "NUS", m)] for m in mon(y)) for y in (2010, 2025)]
    put("q275", "US_pct", (us[1] / us[0] - 1) * 100); put("q275", "n_fell", sum(1 for s in ve if ve[s][1] < ve[s][0]))
    put("q275", "most_added", max(ve, key=lambda s: ve[s][1] - ve[s][0]))

    # ---------------- q276, q280: each state's electricity by fuel, 2025
    FU = ["COW", "NG", "NUC", "HYC", "WND", "SUN", "PET", "BIO", "GEO", "OOG", "OTH", "HPS"]
    gen, seeng = {}, set()
    for r in rows("eia_state_generation_monthly"):
        p = r["entity"].split(":")
        if r["ts_utc"][:4] == "2025" and r["value"] != "" and (p[2], p[3], r["ts_utc"][:7]) not in seeng:
            seeng.add((p[2], p[3], r["ts_utc"][:7])); gen[(p[2], p[3])] = gen.get((p[2], p[3]), 0.0) + float(r["value"])
    shr = {(s, fu): gen[(s, fu)] / gen[(s, "ALL")] * 100 for s in STATES + ["US"] for fu in FU if (s, fu) in gen and (s, "ALL") in gen}
    ng = sorted((s for s in STATES if (s, "NG") in shr), key=lambda s: -shr[(s, "NG")])
    put("q276", "first", ng[0]); put("q276", "TX_rank", 1 + ng.index("TX")); put("q276", "n_over80", sum(1 for s in ng if shr[(s, "NG")] > 80))
    put("q276", f"NG_share_{ng[0]}", shr[(ng[0], "NG")]); put("q276", "NG_share_US", shr[("US", "NG")])
    maj = {}
    for s in STATES:
        if (s, "ALL") in gen:
            fu = max((f for f in FU if (s, f) in shr), key=lambda f: shr[(s, f)])
            if shr[(s, fu)] > 50:
                maj.setdefault(fu, []).append(s)
    put("q280", "n_majority", sum(len(v) for v in maj.values()))
    for fu, ss in maj.items():
        put("q280", f"majority_{fu}", ",".join(sorted(ss)))
    put("q280", "us_lead", max((f for f in FU if ("US", f) in shr), key=lambda f: shr[("US", f)]))

    # ---------------- q277 to q279: the generator inventory (EIA-860M)
    pl = list(rows("eia860m_planned_generators")); op = list(rows("eia860m_operating_generators")); rt = list(rows("eia860m_retired_generators"))
    p27 = [r for r in pl if r["planned_operation_date"].startswith("2027")]
    byp = {}
    for r in p27:
        byp[r["plant_id"]] = byp.get(r["plant_id"], 0.0) + float(r["nameplate_mw"])
    tp = max(byp, key=byp.get)
    put("q277", f"mw27_{tp}", byp[tp]); put("q277", "units27", len(p27)); put("q277", "plants27", len(byp))
    a26 = [r for r in op if r["operating_year"][:4] == "2026"]
    by6 = {}
    for r in a26:
        by6[r["plant_id"]] = by6.get(r["plant_id"], 0.0) + float(r["nameplate_mw"])
    t6 = max(by6, key=by6.get)
    put("q277", f"mw26_{t6}", by6[t6])
    r26 = [r for r in rt if r["retirement_date"][:4] == "2026"]
    old = [r for r in r26 if 2026 - int(r["operating_year"][:4]) >= 50]
    run_old = [r for r in op if r["eia_status"] == "OP" and 2026 - int(r["operating_year"][:4]) >= 50]
    put("q278", "units_old", len(old)); put("q278", "mw_old", sum(float(r["nameplate_mw"]) for r in old)); put("q278", "plants_old", len(set(r["plant_id"] for r in old)))
    put("q278", "mw_all", sum(float(r["nameplate_mw"]) for r in r26)); put("q278", "units_run_old", len(run_old)); put("q278", "mw_run_old", sum(float(r["nameplate_mw"]) for r in run_old))
    put("q278", "plants_run_old", len(set(r["plant_id"] for r in run_old)))
    pb = [r for r in pl if r["technology"] == "Batteries" and r["planned_operation_date"].startswith("2027")]
    put("q279", "mw27", sum(float(r["nameplate_mw"]) for r in pb)); put("q279", "units27", len(pb))
    put("q279", "mw_run", sum(float(r["nameplate_mw"]) for r in op if r["technology"] == "Batteries" and r["eia_status"] == "OP"))
    put("q279", "mw_added26", sum(float(r["nameplate_mw"]) for r in op if r["technology"] == "Batteries" and r["operating_year"][:4] == "2026"))
    put("q279", "uc_mw27", sum(float(r["nameplate_mw"]) for r in pb if r["eia_status"] in ("U", "V", "TS")))
    bs = {}
    for r in pb:
        bs[r["state"]] = bs.get(r["state"], 0.0) + float(r["nameplate_mw"])
    put("q279", "top_state", max(bs, key=bs.get))

    # compare
    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersP.json"), encoding="utf-8"))["answers"]}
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
    open(os.path.join(HERE, "count_check_p.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
