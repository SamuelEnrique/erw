"""Chain 920, Part I, route 2: recount the headline figures of q121 to q140 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersI.json).

Written separately from build_i.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Usage: python count_csv_i.py   Writes count_check_i.txt beside it; exit 1 if any figure differs.
"""
import csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
STATES = set("AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA RI SC SD TN TX UT VA VT WA WI WV WY".split())


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def mean(v):
    return sum(v) / len(v)


def main():
    # q121, q122: spot prices, 1 January to the latest 2026 day, and the same span of 2025
    sp = {}
    for r in rows("eia_fuel_spot_prices"):
        if r["value"] != "":
            sp.setdefault(r["entity"], {})[r["ts_utc"][:10]] = float(r["value"])
    last = max(d for e in sp.values() for d in e if d >= "2026")
    md = last[5:]
    for e, k, q in (("eia:wti_cushing", "wti", "q121"), ("eia:brent", "brent", "q121"), ("eia:henry_hub", "hh", "q122")):
        for y in ("2025", "2026"):
            v = [x for d, x in sp[e].items() if d[:4] == y and d[5:] <= md]
            put(q, f"{k}{y[2:]}", mean(v))
        put(q, f"{k}_pct", (R2[q][f"{k}26"] / R2[q][f"{k}25"] - 1) * 100)
    d26 = {d: x for d, x in sp["eia:wti_cushing"].items() if d[:4] == "2026"}
    put("q121", "wti_max26", max(d26.values())); put("q121", "wti_max26_day", max(d26, key=d26.get))
    h26 = {d: x for d, x in sp["eia:henry_hub"].items() if d[:4] == "2026"}
    put("q122", "hh_max26", max(h26.values())); put("q122", "hh_max26_day", max(h26, key=h26.get))

    # q123: gasoline, 15 to 31 December against June to August
    gp = {r["ts_utc"][:10]: float(r["value"]) for r in rows("eia_retail_fuel_prices") if r["entity"] == "eia:EMM_EPMR_PTE_NUS_DPG" and r["value"] != ""}
    yrs = []; gaps = []
    for y in range(int(min(gp)[:4]), 2026):
        xs = [v for d, v in gp.items() if f"{y}-12-15" <= d <= f"{y}-12-31"]
        ss = [v for d, v in gp.items() if f"{y}-06-01" <= d <= f"{y}-08-31"]
        if len(xs) < 2 or len(ss) < 12:
            continue
        yrs.append(y); gaps.append((mean(xs) / mean(ss) - 1) * 100)
    put("q123", "years", len(yrs)); put("q123", "years_cheaper", sum(1 for g in gaps if g < 0)); put("q123", "d2025", gaps[yrs.index(2025)])

    # q124: residential price weighted by residential sales, January to the latest month of 2026
    pr = {}; sa = {}
    for r in rows("eia_retail_electricity_prices"):
        if r["entity"].endswith(":RES") and r["ts_utc"] >= "2026" and r["value"] != "":
            pr[(r["entity"].split(":")[2], r["ts_utc"])] = float(r["value"])
    for r in rows("eia_retail_sales_monthly"):
        if r["variable"] == "retail_sales" and r["entity"].endswith(":RES") and r["ts_utc"] >= "2026" and r["value"] != "":
            sa[(r["entity"].split(":")[2], r["ts_utc"])] = float(r["value"])
    lastm = min(max(m for s, m in pr if s == "US"), max(m for s, m in sa if s == "US"))
    months = sorted({m for s, m in pr if s == "US" and m <= lastm})
    cents = {}
    for st in STATES | {"US"}:
        if all((st, m) in pr and (st, m) in sa for m in months):
            cents[st] = sum(pr[(st, m)] * sa[(st, m)] for m in months) / sum(sa[(st, m)] for m in months) / 10
    for st in ("HI", "ND", "CA", "US"):
        put("q124", f"{st}_cents", cents[st])
    c = {k: v for k, v in cents.items() if k != "US"}
    put("q124", "dearest", max(c, key=c.get)); put("q124", "cheapest", min(c, key=c.get))

    # q125, q126: product supplied
    g = {}; pp = {}
    for r in rows("eia_product_supplied_monthly"):
        if r["value"] == "":
            continue
        if r["entity"] == "eia_product_supplied:MGFUPUS2":
            g[r["ts_utc"][:7]] = float(r["value"])
        if r["entity"] == "eia_product_supplied:MPRUPUS2":
            pp[r["ts_utc"][:7]] = float(r["value"])
    mm = max(g)[5:]
    for y in ("2019", "2025", "2026"):
        put("q125", f"g{y[2:]}", mean([v for m, v in g.items() if m[:4] == y and m[5:] <= mm]))
    put("q125", "g26_vs25", (R2["q125"]["g26"] / R2["q125"]["g25"] - 1) * 100)
    y1 = int(max(pp)[:4])
    win = [v for m, v in pp.items() if y1 - 4 <= int(m[:4]) <= y1 and m[5:] in ("12", "01", "02")]
    sm = [v for m, v in pp.items() if y1 - 4 <= int(m[:4]) <= y1 and m[5:] in ("06", "07", "08")]
    put("q126", "winter", mean(win)); put("q126", "summer", mean(sm)); put("q126", "winter_over_summer", mean(win) / mean(sm))

    # q127: lower 48 daily demand, December 2025 to February 2026
    dd = {r["ts_utc"][:10]: float(r["value"]) for r in rows("eia930_daily_demand")
          if r["entity"] == "eia930:US48" and r["variable"] == "demand_mwh" and "2025-12-01" <= r["ts_utc"][:10] < "2026-03-01"}
    v = sorted(dd.values())
    put("q127", "days", len(v)); put("q127", "max_mwh", v[-1]); put("q127", "max_day", max(dd, key=dd.get)); put("q127", "median_mwh", (v[44] + v[45]) / 2)
    put("q127", "min_day", min(dd, key=dd.get)); put("q127", "max_vs_median_pct", (v[-1] / ((v[44] + v[45]) / 2) - 1) * 100)

    # q128: kWh a home, by month of 2025
    s = {}; cu = {}
    for r in rows("eia_retail_sales_monthly"):
        if r["ts_utc"][:4] == "2025":
            if r["entity"] == "eia:retail_sales:US:RES":
                s[r["ts_utc"][5:7]] = float(r["value"]) * 1000
            if r["entity"] == "eia:customers:US:RES":
                cu[r["ts_utc"][5:7]] = float(r["value"])
    for m in ("01", "04", "07", "12"):
        put("q128", f"per{m}", s[m] / cu[m])

    # q129: RECS 2020 spending
    heat = 0.0; ac = hu = tot = None
    for r in rows("eia_recs_households"):
        if r["entity"] != "recs:all":
            continue
        if r["x_table"] == "CE4.11" and r["variable"].endswith("_space_heating"):
            heat += float(r["value"])
        if r["x_table"] == "CE4.11" and r["variable"] == "expenditure_electricity_air_conditioning":
            ac = float(r["value"])
        if r["x_table"] == "CE4.11" and r["variable"] == "expenditure_total":
            tot = float(r["value"])
        if r["x_table"] == "CE4.1" and r["variable"] == "housing_units":
            hu = float(r["value"])
    put("q129", "heat_usd", heat); put("q129", "ac_usd", ac); put("q129", "heat_over_ac", heat / ac); put("q129", "heat_per_home", heat / hu); put("q129", "heat_share", heat / tot * 100)

    # q130: LEAD 2022, states
    L = {}
    for r in rows("doe_lead_energy_burden"):
        if r["x_level"] == "state" and r["geo"][3:] in STATES and r["value"] != "":
            L.setdefault(r["entity"], {})[r["variable"]] = float(r["value"])
    for b in ("ami_0_30", "ami_150_up"):
        ch = ih = h = 0.0
        for e, d in L.items():
            if all(f"{m}:{b}" in d for m in ("energy_cost_avg", "income_avg", "households")):
                ch += d[f"energy_cost_avg:{b}"] * d[f"households:{b}"]; ih += d[f"income_avg:{b}"] * d[f"households:{b}"]; h += d[f"households:{b}"]
        put("q130", f"{b}_cost", ch / h); put("q130", f"{b}_burden", ch / ih * 100)

    # q131, q132: EIA-860M, the latest vintage
    gen = [r for r in rows("eia860m_operating_generators")]
    vint = max(r["vintage"] for r in gen)
    gen = [r for r in gen if r["vintage"] == vint]
    coal = [r for r in gen if r["technology"] == "Conventional Steam Coal"]
    GAS = {"Natural Gas Fired Combined Cycle", "Natural Gas Fired Combustion Turbine", "Natural Gas Steam Turbine", "Natural Gas Internal Combustion Engine"}
    gas = [r for r in gen if r["technology"] in GAS]
    put("q131", "coal_generators", len(coal)); put("q131", "coal_mw", sum(float(r["nameplate_mw"]) for r in coal))
    put("q131", "coal_plants", len({r["plant_id"] for r in coal})); put("q131", "coal_states", len({r["state"] for r in coal}))
    ref = int(vint[:4])
    for nm, d in (("coal", coal), ("gas", gas)):
        put("q132", f"{nm}_age", sum((ref - int(float(r["operating_year"]))) * float(r["nameplate_mw"]) for r in d) / sum(float(r["nameplate_mw"]) for r in d))
    put("q132", "coal_oldest_year", min(float(r["operating_year"]) for r in coal))

    # q133, q134, q139: EIA-923 by state
    hy = {}; w = {}; a = {}; sun = {}
    for r in rows("eia_state_generation_monthly"):
        e = r["entity"].split(":"); st, src = e[2], e[3]; ts = r["ts_utc"]
        if r["value"] == "":
            continue
        v = float(r["value"])
        if st == "US" and src == "HYC":
            hy[ts[:7]] = v
        if ts[:4] == "2025":
            if src == "WND":
                w[st] = w.get(st, 0.0) + v
            if src == "ALL":
                a[st] = a.get(st, 0.0) + v
            if src in ("SUN", "DPV") and st in STATES:
                sun[st] = sun.get(st, 0.0) + v
    mm = max(hy)[5:]
    tot = {}
    for m, v in hy.items():
        if m[5:] <= mm:
            tot[m[:4]] = tot.get(m[:4], 0.0) + v
    avg = sum(tot[str(y)] for y in range(2016, 2026)) / 10
    put("q133", "h2026", tot["2026"]); put("q133", "ten_avg", avg); put("q133", "h26_vs_avg", (tot["2026"] / avg - 1) * 100)
    for st in ("IA", "SD", "CA", "US"):
        put("q134", f"{st}_wind_pct", w[st] / a[st] * 100)
    pop = {}
    for r in rows("census_county_population"):
        if r["variable"] == "population_estimate" and r["x_product"] == "vintage 2025" and r["ts_utc"] == "2025-07-01T00:00:00Z" and r["geo"][3:] in STATES:
            pop[r["geo"][3:]] = pop.get(r["geo"][3:], 0.0) + float(r["value"])
    for st in ("NV", "NM", "CA"):
        put("q139", f"{st}_kwh_pp", sun[st] / pop[st] * 1000)
    put("q139", "us_kwh_pp", sum(sun.values()) / sum(pop.values()) * 1000)

    # q135: hours over a third, wind and sun, the 13 regions; hours whole in both years
    acc = {}
    for r in rows("eia930_region_fuel_hourly"):
        ts = r["ts_utc"]
        if ts < "2025-01-01" or r["value"] == "":
            continue
        x = acc.setdefault(ts, [0.0, 0.0, 0]); v = float(r["value"])
        x[0] += v; x[2] += 1
        if r["variable"] in ("net_generation_wind_mw", "net_generation_solar_mw"):
            x[1] += v
    full = max(x[2] for x in acc.values())
    lastfull = max(ts for ts, x in acc.items() if x[2] == full and ts >= "2026")
    k25 = {ts[5:] for ts, x in acc.items() if ts[:4] == "2025" and x[2] == full and ts[5:] <= lastfull[5:]}
    k26 = {ts[5:] for ts, x in acc.items() if ts[:4] == "2026" and x[2] == full}
    both = k25 & k26
    for y in ("2025", "2026"):
        sh = [acc[f"{y}-{k}"][1] / acc[f"{y}-{k}"][0] for k in both]
        put("q135", f"hours{y[2:]}", sum(1 for s_ in sh if s_ > 1 / 3)); put("q135", f"mean_share{y[2:]}", mean(sh))
    put("q135", "held26", len(both))

    # q136: CO2 of generation, US48
    e = {}
    for r in rows("eia930_all_emissions"):
        if r["entity"] == "eia930:US48" and r["variable"] == "co2_emissions_generated" and r["ts_utc"] >= "2025" and r["value"] != "":
            e[r["ts_utc"]] = float(r["value"])
    le = max(t for t in e if t >= "2026")
    for y in ("2025", "2026"):
        put("q136", f"e{y[2:]}", sum(v for t, v in e.items() if t[:4] == y and t[5:] <= le[5:]))
    put("q136", "e_pct", (R2["q136"]["e26"] / R2["q136"]["e25"] - 1) * 100)

    # q137: net imports
    ni = {}
    for r in rows("eia_net_imports_monthly"):
        if r["entity"] in ("eia_net_imports:MTTNTUS2", "eia_net_imports:MCRNTUS2", "eia_net_imports:MTPNTUS2") and r["value"] != "":
            ni.setdefault(r["entity"], {})[r["ts_utc"][:7]] = float(r["value"])
    t = ni["eia_net_imports:MTTNTUS2"]
    put("q137", "t26", mean([v for m, v in t.items() if m[:4] == "2026"]))
    put("q137", "c26", mean([v for m, v in ni["eia_net_imports:MCRNTUS2"].items() if m[:4] == "2026"]))
    put("q137", "t2010", mean([v for m, v in t.items() if m[:4] == "2010"]))
    whole = sorted(y for y in {m[:4] for m in t} if sum(1 for m in t if m[:4] == y) == 12)
    put("q137", "first_net_export_year", next(y for y in whole if mean([v for m, v in t.items() if m[:4] == y]) < 0))

    # compare
    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersI.json"), encoding="utf-8"))["answers"]}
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
    open(os.path.join(HERE, "count_check_i.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
