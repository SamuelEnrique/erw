"""Chain 920, Part G, route 2: recount the headline figures of q81 to q100 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersG.json).

Written separately from build_g.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Usage: python count_csv_g.py   Writes count_check_g.txt beside it; exit 1 if any figure differs.
"""
import csv, datetime as dt, json, os, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
UTC = dt.timezone.utc
NY, CH, LA = ZoneInfo("America/New_York"), ZoneInfo("America/Chicago"), ZoneInfo("America/Los_Angeles")
R2 = {}


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def mean(v):
    return sum(v) / len(v)


def local(ts, tz):
    return dt.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC).astimezone(tz)


def main():
    # q81 and q98: EIA's daily demand
    daily = {}
    for r in rows("eia930_daily_demand"):
        if r["variable"] == "demand_mwh" and r["value"] != "":
            daily.setdefault(r["entity"], {})[r["ts_utc"][:10]] = float(r["value"])
    e = daily["eia930:ERCO"]
    d26 = {d: v for d, v in e.items() if "2026-12-01" <= d <= "2026-12-13"}; d25 = {d: v for d, v in e.items() if "2025-12-01" <= d <= "2025-12-13"}
    put("q81", "dec26_mwh", sum(d26.values())); put("q81", "dec25_mwh", sum(d25.values()))
    put("q81", "dec_pct", (sum(d26.values()) / sum(d25.values()) - 1) * 100); put("q81", "max26_day", max(d26, key=d26.get))

    REG = {"CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX", "US48"}
    u = daily["eia930:US48"]
    common = {d[5:] for d in u if d[:4] == "2025" and d[5:] <= "12-13"} & {d[5:] for d in u if d[:4] == "2026" and d[5:] <= "12-13"}
    pct = {}
    for ent, x in daily.items():
        b = ent.split(":")[1]
        if b in REG:
            continue
        md = {d[5:] for d in x if d[:4] == "2025"} & {d[5:] for d in x if d[:4] == "2026"} & common
        if len(md) < 340:
            continue
        s25 = sum(x[f"2025-{m}"] for m in md); s26 = sum(x[f"2026-{m}"] for m in md)
        if s25 < 50e6:
            continue
        pct[b] = (s26 / s25 - 1) * 100
    od = sorted(pct, key=pct.get, reverse=True)
    put("q98", "first", od[0]); put("q98", "n_areas", len(od)); put("q98", "CISO_pct", pct["CISO"]); put("q98", "PJM_pct", pct["PJM"])
    put("q98", "US48_pct", (sum(u[f"2026-{m}"] for m in common) / sum(u[f"2025-{m}"] for m in common) - 1) * 100)

    # hourly ERCOT and FPL
    dem = {"eia930:ERCO": {}, "eia930:FPL": {}}
    for r in rows("eia930_ba_demand_hourly"):
        if r["entity"] in dem and r["variable"] == "demand_mw" and r["ts_utc"] >= "2024-12-01" and r["value"] != "":
            dem[r["entity"]][r["ts_utc"]] = float(r["value"])
    # q82
    byday = {}
    for t, v in dem["eia930:FPL"].items():
        L = local(t, NY)
        byday.setdefault(L.strftime("%Y-%m-%d"), []).append((v, t, L.hour))
    cnt = {"w": [0, 0], "s": [0, 0]}; mx = {"w": (0, ""), "s": (0, "")}
    for d, hs in byday.items():
        if len(hs) < 23:
            continue
        s = "w" if "2025-12-01" <= d <= "2026-02-28" else "s" if "2026-06-01" <= d <= "2026-08-31" else None
        if not s:
            continue
        v, t, hr = max(hs, key=lambda z: (z[0], [-ord(c) for c in z[1]]))
        cnt[s][0] += 1; cnt[s][1] += hr < 12
        if v > mx[s][0]:
            mx[s] = (v, f"{d} {hr:02d}:00")
    put("q82", "w_days", cnt["w"][0]); put("q82", "w_am_days", cnt["w"][1]); put("q82", "s_days", cnt["s"][0]); put("q82", "s_am_days_all", cnt["s"][1])
    put("q82", "w_max_mw", mx["w"][0]); put("q82", "w_max_hour", mx["w"][1]); put("q82", "s_max_mw", mx["s"][0])
    # q84
    ec = dem["eia930:ERCO"]
    n80 = {2025: 0, 2026: 0}; top = {2025: 0, 2026: 0}
    for t, v in ec.items():
        y = local(t, CH).year
        if y in n80:
            n80[y] += v > 80000; top[y] = max(top[y], v)
    ymax = {}
    for r in rows("eia930_ba_demand_hourly"):
        if r["entity"] == "eia930:ERCO" and r["variable"] == "demand_mw" and r["value"] != "":
            y = local(r["ts_utc"], CH).year
            if 2019 <= y <= 2025:
                ymax[y] = max(ymax.get(y, 0), float(r["value"]))
    put("q84", "max_2019_2025_mw", max(ymax.values())); put("q84", "max_2019_2025_year", str(max(ymax, key=ymax.get)))
    tx = {}
    for r in rows("noaa_climdiv_state_monthly"):
        if r["entity"] == "noaa_climdiv:041" and r["variable"] == "temp_avg" and r["ts_utc"][5:7] in ("06", "07", "08"):
            tx.setdefault(r["ts_utc"][:4], []).append(float(r["value"]))
    put("q84", "summer26_degF", mean(tx["2026"])); put("q84", "summer26_vs_25_degF", mean(tx["2026"]) - mean(tx["2025"])); put("q84", "summer26_vs_23_degF", mean(tx["2026"]) - mean(tx["2023"]))
    put("q84", "hours26", n80[2026]); put("q84", "hours25", n80[2025]); put("q84", "max26_mw", top[2026]); put("q84", "max25_mw", top[2025])
    # q83, q85
    sol, gen = {}, {}
    for r in rows("eia930_ba_wind_solar_hourly"):
        if r["entity"] == "eia930:ERCO" and r["variable"] == "net_generation_solar_mw" and r["ts_utc"] >= "2024-12-01" and r["value"] != "":
            sol[r["ts_utc"]] = float(r["value"])
    for r in rows("eia930_ba_supply_hourly"):
        if r["entity"] == "eia930:ERCO" and r["variable"] == "net_generation_mw" and r["ts_utc"] >= "2024-12-01" and r["value"] != "":
            gen[r["ts_utc"]] = float(r["value"])
    both = [t for t in sol if t in gen and t in ec]
    for k, (a, b) in {"w": ("2025-12-01", "2026-02-28"), "s": ("2026-06-01", "2026-08-31")}.items():
        acc = {}
        for t in both:
            L = local(t, CH); d = L.strftime("%Y-%m-%d")
            if a <= d <= b:
                acc.setdefault(L.hour, []).append(t)
        hr = max(acc, key=lambda h: mean([sol[t] for t in acc[h]]))
        put("q83", f"{k}_hour", hr); put("q83", f"{k}_share_pct", mean([sol[t] for t in acc[hr]]) / mean([ec[t] for t in acc[hr]]) * 100)
    for y in ("2025", "2026"):
        c = [t for t in both if local(t, CH).strftime("%Y") == y and gen[t] > 0]
        t = max(c, key=lambda z: sol[z] / gen[z])
        put("q85", f"share{y[2:]}_pct", sol[t] / gen[t] * 100); put("q85", f"hour{y[2:]}", local(t, CH).strftime("%Y-%m-%d %H:00"))

    # q86 to q88: retail prices weighted by sales
    P, S = {}, {}
    for r in rows("eia_retail_electricity_prices"):
        if r["value"] != "":
            _, _, st, sec = r["entity"].split(":"); P[(st, sec, r["ts_utc"])] = float(r["value"])
    for r in rows("eia_retail_sales_monthly"):
        if r["variable"] == "retail_sales" and r["value"] != "":
            _, _, st, sec = r["entity"].split(":"); S[(st, sec, r["ts_utc"])] = float(r["value"])

    def w(st, sec, months):
        if not all((st, sec, m) in P and (st, sec, m) in S for m in months):
            return None
        return sum(P[(st, sec, m)] * S[(st, sec, m)] for m in months) / sum(S[(st, sec, m)] for m in months)

    m25 = [f"2025-{i:02d}-01T00:00:00Z" for i in range(1, 10)]; m26 = [f"2026-{i:02d}-01T00:00:00Z" for i in range(1, 10)]
    for sec in ("COM", "RES", "IND"):
        a, b = w("US", sec, m25), w("US", sec, m26)
        q = "q86" if sec in ("COM", "RES") else "q87"
        put(q, f"US_{sec}_pct", (b / a - 1) * 100); put(q, f"US_{sec}_p26", b)
    y20 = [f"2020-{i:02d}-01T00:00:00Z" for i in range(1, 13)]; y25 = [f"2025-{i:02d}-01T00:00:00Z" for i in range(1, 13)]
    pc = {}
    for st in sorted({k[0] for k in P}):
        if len(st) != 2 or st == "US":
            continue
        a, b = w(st, "RES", y20), w(st, "RES", y25)
        if a and b:
            pc[st] = (b / a - 1) * 100
    od = sorted(pc, key=pc.get)
    put("q88", "most", od[-1]); put("q88", "least", od[0]); put("q88", "n_places", len(pc)); put("q88", "DC_RES_pct", pc["DC"])
    put("q88", "US_RES_pct", (w("US", "RES", y25) / w("US", "RES", y20) - 1) * 100)

    # q90
    hf = {}
    for r in rows("eia_heating_fuel_prices_weekly"):
        for code, nm in (("W_EPD2F_PRS_NUS_DPG", "oil"), ("W_EPLLPA_PRS_NUS_DPG", "propane")):
            if r["entity"] == f"eia_heating_price:{code}" and r["value"] != "":
                hf.setdefault(nm, {})[r["ts_utc"][:10]] = float(r["value"])
    for nm, x in hf.items():
        a = mean([v for d, v in x.items() if "2025-10-01" <= d <= "2025-10-21"]); b = mean([v for d, v in x.items() if "2026-10-01" <= d <= "2026-10-21"])
        put("q90", f"{nm}26", b); put("q90", f"{nm}_pct", (b / a - 1) * 100)
        put("q90", f"{nm}_winter", mean([v for d, v in x.items() if "2025-10-01" <= d <= "2026-03-31"]))
        octs = {y: mean([v for d, v in x.items() if d[:4] == str(y) and d[5:7] == "10" and d[8:10] <= "21"]) for y in range(2012, 2027)}
        for y in range(2012, 2025):
            put("q90", f"{nm}{y % 100:02d}", octs[y])
        if nm == "oil":
            od = sorted(octs, key=lambda y: -octs[y])
            put("q90", "oil_oct_rank_2026", od.index(2026) + 1); put("q90", "oil_oct_next_year", str(od[1] if od[0] == 2026 else od[0]))

    # q91 to q95: EIA-860M
    op = list(rows("eia860m_operating_generators"))
    def began(r, years):
        return r["operating_year"] != "" and int(float(r["operating_year"])) in years and r["operating_month"] != "" and int(float(r["operating_month"])) <= 10
    for y in (2025, 2026):
        x = [r for r in op if began(r, {y}) and r["technology_group"] == "wind"]
        put("q91", f"wind{str(y)[2:]}_mw", sum(float(r["capacity_mw"]) for r in x))
        if y == 2026:
            put("q91", "wind26_largest_mw", max(float(r["capacity_mw"]) for r in x))
    r27 = [r for r in op if r["planned_retirement_date"].startswith("2027")]
    put("q92", "all_mw", sum(float(r["capacity_mw"]) for r in r27)); put("q92", "all_units", len(r27))
    put("q92", "coal_mw", sum(float(r["capacity_mw"]) for r in r27 if r["technology_group"] == "coal"))
    put("q92", "ret26_mw", sum(float(r["capacity_mw"]) for r in rows("eia860m_retired_generators") if "2026-01" <= r["retirement_date"][:7] <= "2026-10"))
    p27 = [r for r in rows("eia860m_planned_generators") if r["planned_operation_date"].startswith("2027")]
    allp = sum(float(r["capacity_mw"]) for r in p27)
    put("q93", "all_mw", allp); put("q93", "solar_mw", sum(float(r["capacity_mw"]) for r in p27 if r["technology_group"] == "solar"))
    put("q93", "uc_share_pct", sum(float(r["capacity_mw"]) for r in p27 if r["status"] == "under_construction") / allp * 100)
    put("q93", "added26_mw", sum(float(r["capacity_mw"]) for r in op if began(r, {2026})))
    put("q94", "largest26_mw", max(float(r["capacity_mw"]) for r in op if began(r, {2026})))
    put("q94", "largest25_mw", max(float(r["capacity_mw"]) for r in op if began(r, {2025})))
    put("q94", "units26", sum(1 for r in op if began(r, {2026})))
    for y in (2020, 2026):
        x = [float(r["capacity_mw"]) for r in op if began(r, {y}) and r["technology_group"] == "solar"]
        put("q95", f"mean{str(y)[2:]}_mw", mean(x)); put("q95", f"units{str(y)[2:]}_100mw", sum(1 for v in x if v >= 100))

    # q96: CAISO at 7 pm Pacific
    mix = {}
    for t in ("caiso_fuel_supply_history", "caiso_fuel_supply"):
        for r in rows(t):
            ts = r["ts_utc"]
            if r["variable"] in ("batteries_mw", "natural_gas_mw") and ts >= "2025-01-01" and r["value"] != "":
                if t == "caiso_fuel_supply_history" and ts >= "2025-06-01T07:00:00Z":
                    continue
                mix.setdefault(ts, {}).setdefault(r["variable"], float(r["value"]))
    win = {"25": 0, "26": 0}; days = {"25": 0, "26": 0}
    for ts, v in mix.items():
        if len(v) < 2:
            continue
        L = local(ts, LA)
        if L.hour != 19 or L.strftime("%m-%d") > "12-13" or L.year not in (2025, 2026):
            continue
        y = str(L.year)[2:]
        days[y] += 1; win[y] += v["batteries_mw"] > v["natural_gas_mw"]
    put("q96", "win26", win["26"]); put("q96", "days26", days["26"]); put("q96", "win25", win["25"]); put("q96", "days25", days["25"])

    # q97
    W, C = {}, {}
    for r in rows("state_generation_mix_monthly"):
        if r["entity"] == "eia:US" and r["value"] != "":
            if r["variable"] == "net_generation_wind_mwh":
                W[r["ts_utc"]] = float(r["value"])
            elif r["variable"] == "net_generation_coal_mwh":
                C[r["ts_utc"]] = float(r["value"])
    b = max(W, key=W.get)
    put("q97", "wind_best_month", b[:7]); put("q97", "wind_best_mwh", W[b]); put("q97", "coal_that_month_mwh", C[b])
    put("q97", "months_wind_beat", sum(1 for t in W if t in C and W[t] > C[t]))

    # q99
    mxp = {}
    for r in rows("ercot_hub_prices_daily"):
        if r["entity"] == "ercot:HB_HUBAVG" and r["variable"] == "rt_max" and r["value"] != "":
            d = r["ts_utc"][:10]
            if d[:4] in ("2025", "2026") and d[5:] <= "12-13":
                mxp.setdefault(d[:4], {})[d] = float(r["value"])
    put("q99", "rt26_days", sum(1 for v in mxp["2026"].values() if v > 1000)); put("q99", "rt25_days", sum(1 for v in mxp["2025"].values() if v > 1000))
    put("q99", "rt26_max", max(mxp["2026"].values())); put("q99", "rt26_max_day", max(mxp["2026"], key=mxp["2026"].get))

    # q100
    ci = {}
    for r in rows("carbon_intensity_daily"):
        if r["entity"] == "eia930:US48" and r["variable"] == "intensity_generation" and r["value"] != "":
            ci[r["ts_utc"][:10]] = float(r["value"])
    last = max(ci)
    c26 = {d: v for d, v in ci.items() if d[:4] == "2026"}; c25 = {d: v for d, v in ci.items() if d[:4] == "2025" and d[5:] <= last[5:]}
    put("q100", "min26_day", min(c26, key=c26.get)); put("q100", "max26_day", max(c26, key=c26.get)); put("q100", "min26", min(c26.values())); put("q100", "max26", max(c26.values()))
    put("q100", "mean_pct", (mean(list(c26.values())) / mean(list(c25.values())) - 1) * 100)

    # compare
    r1 = {a["id"]: a["figures"] for a in json.load(open(os.path.join(HERE, "answersG.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e = r1[q].get(k)
            n += 1
            if isinstance(v, str):
                ok = e == v
            else:
                ok = e is not None and not isinstance(e, str) and abs(float(e) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e!r}  {'equal' if ok else 'DIFFERS'}")
    out.append(f"{n} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_g.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
