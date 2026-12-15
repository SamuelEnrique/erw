"""Chain 920, Part F, route 2: recount the headline figures of q61 to q80 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersF.json).

Written separately from build_f.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Usage: python count_csv_f.py   Writes count_check_f.txt beside it; exit 1 if any figure differs.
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


def weekday(day):
    return dt.date.fromisoformat(day).weekday()  # Monday 0


def main():
    # q61: New Year's Day
    us = {r["ts_utc"][:10]: float(r["value"]) for r in rows("eia930_daily_demand") if r["entity"] == "eia930:US48" and r["variable"] == "demand_mwh"}
    put("q61", "nyd26_mwh", us["2026-01-01"])
    put("q61", "thu26_mean_mwh", mean([v for d, v in us.items() if d.startswith("2026-01") and d != "2026-01-01" and weekday(d) == 3]))
    jan = sorted((v, d) for d, v in us.items() if d.startswith("2026-01"))
    put("q61", "nyd26_rank_in_jan", [d for v, d in jan].index("2026-01-01") + 1)
    put("q61", "nyd25_mwh", us["2025-01-01"])
    put("q61", "wed25_mean_mwh", mean([v for d, v in us.items() if d.startswith("2025-01") and d != "2025-01-01" and weekday(d) == 2]))

    # q62: New York around midnight
    ny = {}
    for r in rows("eia930_ba_demand_hourly"):
        if r["entity"] == "eia930:NYIS" and r["variable"] == "demand_mw" and "2025-11-30" <= r["ts_utc"] < "2026-01-03" and r["value"] != "":
            ny[local(r["ts_utc"], NY)] = float(r["value"])
    get = lambda y, m, d, h: [v for k, v in ny.items() if (k.year, k.month, k.day, k.hour) == (y, m, d, h)][0]
    put("q62", "nye_23_mw", get(2025, 12, 31, 23)); put("q62", "nye_00_mw", get(2026, 1, 1, 0))
    put("q62", "dec_23_mean_mw", mean([v for k, v in ny.items() if k.month == 12 and k.year == 2025 and 1 <= k.day <= 19 and k.hour == 23]))
    put("q62", "dec_00_mean_mw", mean([v for k, v in ny.items() if k.month == 12 and k.year == 2025 and 2 <= k.day <= 20 and k.hour == 0]))

    # q63, q64, q78: ERCOT by day
    E = {}
    for r in rows("ercot_hub_prices_daily"):
        if r["entity"] in ("ercot:HB_HUBAVG", "ercot:HB_WEST"):
            E[(r["entity"], r["variable"], r["ts_utc"][:10])] = float(r["value"])
    H = "ercot:HB_HUBAVG"
    wk = [f"2026-01-{d:02d}" for d in range(5, 17) if weekday(f"2026-01-{d:02d}") < 5]
    for mk in ("da", "rt"):
        put("q63", f"nyd_{mk}", E[(H, f"{mk}_mean", "2026-01-01")])
        put("q63", f"wk_{mk}_mean", mean([E[(H, f"{mk}_mean", d)] for d in wk]))
    for ent, nm in ((H, "hubavg"), ("ercot:HB_WEST", "west")):
        for y in ("2025", "2026"):
            put("q64", f"{nm}_{y}_h", sum(v for (e, var, d), v in E.items() if e == ent and var == "rt_hours_below_zero" and d.startswith(y) and d[5:] <= "12-13"))
    for mk in ("rt", "da"):
        for y in ("2025", "2026"):
            xs = [(v, d) for (e, var, d), v in E.items() if e == H and var == f"{mk}_max" and d.startswith(y)]
            put("q78", f"{mk}_{y}_max", max(xs)[0])
            put("q78", f"{mk}_{y}_day", max(xs)[1])

    # q66, q67, q70: homes
    Pm, Sm, Cm = {}, {}, {}
    for r in rows("eia_retail_electricity_prices"):
        if r["entity"].endswith(":RES") and r["value"] != "":
            Pm[(r["entity"].split(":")[2], r["ts_utc"][:7])] = float(r["value"])
    for r in rows("eia_retail_sales_monthly"):
        if r["entity"].endswith(":RES") and r["value"] != "":
            (Sm if r["variable"] == "retail_sales" else Cm if r["variable"] == "customers" else {})[(r["entity"].split(":")[2], r["ts_utc"][:7])] = float(r["value"])
    m26 = [f"2026-{m:02d}" for m in range(1, 10)]; m25 = [f"2025-{m:02d}" for m in range(1, 13)]
    sts = sorted({s for s, _ in Sm if len(s) == 2 and s not in ("US", "PR")})
    ok = [s for s in sts if all((s, m) in Sm and (s, m) in Cm for m in m26)]
    for s in ("US", "LA", "TN", "HI", "CA"):
        put("q66", f"{s}_mwh_per_home", sum(Sm[(s, m)] for m in m26) / mean([Cm[(s, m)] for m in m26]))
    for s in ("US", "TX", "CA", "NC"):
        put("q67", f"{s}_c26", Cm[(s, "2026-09")]); put("q67", f"{s}_c25", Cm[(s, "2025-09")])
    put("q67", "states_sum_added", sum(Cm[(s, "2026-09")] - Cm[(s, "2025-09")] for s in ok))
    put("q67", "n_fell", sum(1 for s in ok if Cm[(s, "2026-09")] < Cm[(s, "2025-09")]))
    bills = {}
    for s in [x for x in sts if all((x, m) in Pm and (x, m) in Sm and (x, m) in Cm for m in m25)] + ["US"]:
        bills[s] = {m: Pm[(s, m)] * Sm[(s, m)] / Cm[(s, m)] for m in m25}
    put("q70", "US_peak_usd", max(bills["US"].values())); put("q70", "US_low_usd", min(bills["US"].values()))
    put("q70", "US_peak_month", max(bills["US"], key=bills["US"].get))
    st50 = [s for s in bills if s not in ("US", "DC")]
    pk = {s: max(bills[s], key=bills[s].get)[5:7] for s in st50}
    put("q70", "n_winter_peak", sum(1 for s in st50 if pk[s] in ("12", "01", "02")))
    put("q70", "n_summer_peak", sum(1 for s in st50 if pk[s] in ("06", "07", "08", "09")))
    put("q70", "n_other_peak", sum(1 for s in st50 if pk[s] not in ("12", "01", "02", "06", "07", "08", "09")))
    put("q70", "n_states", len(st50))
    for s_ in bills:
        sm = max(v for m, v in bills[s_].items() if m[5:7] in ("06", "07", "08", "09")); wm = max(v for m, v in bills[s_].items() if m[5:7] in ("12", "01", "02"))
        put("q70", f"{s_}_summer_over_winter_pct", (sm / wm - 1) * 100)
    put("q70", "OH_peak_usd", max(bills["OH"].values())); put("q70", "OH_low_usd", min(bills["OH"].values()))

    # q68, q69: gas for homes
    gp = {r["ts_utc"][:7]: float(r["value"]) for r in rows("eia_gas_prices_state_monthly") if r["entity"] == "eia_gas_price:PRS:NUS" and r["value"] != ""}
    gc = {r["ts_utc"][:7]: float(r["value"]) for r in rows("eia_gas_consumption_state_monthly") if r["entity"] == "eia_gas_consumption:VRS:NUS" and r["value"] != ""}
    last = min(max(gp), max(gc)); mm = int(last[5:7])
    for y in ("2025", "2026"):
        ms = [f"{y}-{m:02d}" for m in range(1, mm + 1)]
        put("q68", f"price{y[2:]}_usd_mcf", sum(gp[m] * gc[m] for m in ms) / sum(gc[m] for m in ms))
    for y in range(2001, 2027):
        ms = [f"{y}-{m:02d}" for m in range(1, mm + 1)]
        if all(m in gp and m in gc for m in ms):
            put("q68", f"price{str(y)[2:]}_usd_mcf", sum(gp[m] * gc[m] for m in ms) / sum(gc[m] for m in ms))
    pys = {k: v for k, v in R2["q68"].items() if k.startswith("price") and k.endswith("_usd_mcf")}
    put("q68", "rank_2026", sorted(pys.values(), reverse=True).index(pys["price26_usd_mcf"]) + 1); put("q68", "n_years", len(pys))
    put("q68", "months_2026_above_2025", sum(1 for m in range(1, mm + 1) if gp[f"2026-{m:02d}"] > gp[f"2025-{m:02d}"]))
    put("q69", "jan26", gc["2026-01"]); put("q69", "jul26", gc["2026-07"])

    # q71, q72, q73: the national mix
    G = {}
    for r in rows("state_generation_mix_monthly"):
        if r["entity"] == "eia:US" and r["value"] != "":
            G[(r["variable"], r["ts_utc"][:7])] = float(r["value"])
    tot = lambda m: sum(v for (var, mo), v in G.items() if mo == m)
    for y in ("2025", "2026"):
        ms = [f"{y}-{m:02d}" for m in range(1, 10)]
        put("q71", f"gas{y[2:]}_pct", sum(G[("net_generation_natural_gas_mwh", m)] for m in ms) / sum(tot(m) for m in ms) * 100)
        put("q73", f"nuc{y[2:]}", sum(G[("net_generation_nuclear_mwh", m)] for m in ms))
        cs = {m: G[("net_generation_coal_mwh", m)] / tot(m) * 100 for m in ms}
        for m in ms:
            put("q72", f"coal_share_{m.replace('-', '')}", cs[m])
        put("q72", f"max_month_{y}", max(cs, key=cs.get)); put("q72", f"min_month_{y}", min(cs, key=cs.get))

    # q74 to q77: EIA-860M
    gen = [r for r in rows("eia860m_operating_generators") if r["operating_year"] in ("2025", "2026") and r["operating_month"] != "" and int(float(r["operating_month"])) <= 10]
    cap = lambda r: float(r["capacity_mw"])
    for y in ("2025", "2026"):
        put("q74", f"sol{y[2:]}_mw", sum(cap(r) for r in gen if r["technology_group"] == "solar" and r["operating_year"] == y))
        gas = [r for r in gen if r["technology_group"] == "natural_gas" and r["operating_year"] == y]
        put("q77", f"gas{y[2:]}_units", len(gas)); put("q77", f"gas{y[2:]}_mw", sum(cap(r) for r in gas))
        put("q77", f"gas{y[2:]}_plants", len({r["plant_id"] for r in gas}))
    bat = [r for r in gen if r["technology_group"] == "storage" and r["operating_year"] == "2026"]
    bst = {}
    for r in bat:
        bst[r["state"]] = bst.get(r["state"], 0) + cap(r)
    put("q75", "us_mw", sum(bst.values())); put("q75", "TX_mw", bst["TX"]); put("q75", "first", max(bst, key=bst.get))
    a6 = [r for r in gen if r["operating_year"] == "2026"]
    put("q76", "tx_mw", sum(cap(r) for r in a6 if r["state"] == "TX")); put("q76", "other_mw", sum(cap(r) for r in a6 if r["state"] != "TX"))
    pop = [r for r in rows("census_county_population") if r["variable"] == "population_estimate"]
    py = max(r["ts_utc"] for r in pop)
    put("q76", "pop_tx", sum(float(r["value"]) for r in pop if r["ts_utc"] == py and r["geo"] == "US-TX"))
    put("q76", "pop_other", sum(float(r["value"]) for r in pop if r["ts_utc"] == py and r["geo"] not in ("US-TX", "US-PR")))
    pl = {}
    for r in gen:
        if r["technology_group"] == "natural_gas" and r["operating_year"] == "2026":
            pl[r["plant_id"]] = pl.get(r["plant_id"], 0) + cap(r)
    put("q77", "top_plant_mw", max(pl.values()))

    # q79: Texas wind by Central day
    hrs = {}
    for r in rows("eia930_region_fuel_hourly"):
        if r["entity"] != "eia930:TEX" or not ("2025-01-01T06:00:00Z" <= r["ts_utc"] < "2026-12-14T06:00:00Z") or r["value"] == "":
            continue
        hrs.setdefault(r["ts_utc"], {})[r["variable"]] = float(r["value"])
    nvar = max(len(v) for v in hrs.values())
    day_h = {}
    for t, v in hrs.items():
        if len(v) == nvar:
            day_h.setdefault(local(t, CH).strftime("%Y-%m-%d"), []).append(t)
    okd = {d for d, ts in day_h.items() if len(ts) >= 23}
    wind, allg = {}, {}
    for t, v in hrs.items():
        d = local(t, CH).strftime("%Y-%m-%d")
        if d not in okd:
            continue
        for var, x in v.items():
            if var == "net_generation_storage_mw" and x < 0:
                continue
            allg[d] = allg.get(d, 0) + x
            if var == "net_generation_wind_mw":
                wind[d] = wind.get(d, 0) + x
    sh = {d: wind[d] / allg[d] * 100 for d in allg}
    s26 = {d: v for d, v in sh.items() if d.startswith("2026")}
    put("q79", "best_2026_day", max(s26, key=s26.get)); put("q79", "best26_pct", max(s26.values()))
    put("q79", "low_2026_day", min(s26, key=s26.get)); put("q79", "low26_pct", min(s26.values()))
    put("q79", "year_2026_pct", sum(wind[d] for d in s26) / sum(allg[d] for d in s26) * 100)
    put("q79", "days_2026", len(s26))

    # q80: CAISO's cleanest hour
    mix = {}
    for t in ("caiso_fuel_supply_history", "caiso_fuel_supply"):
        for r in rows(t):
            if "2025-01-01T08:00:00Z" <= r["ts_utc"] < "2026-12-14T08:00:00Z" and r["value"] != "":
                mix.setdefault(r["ts_utc"], {})[r["variable"]] = float(r["value"])
    nv = max(len(v) for v in mix.values())
    CLEAN = ("solar_mw", "wind_mw", "geothermal_mw", "large_hydro_mw", "small_hydro_mw", "nuclear_mw")
    best = {}; cover = {"2025": 0, "2026": 0}
    for t, v in mix.items():
        if len(v) < nv:
            continue
        y = str(local(t, LA).year)
        clean = sum(v[c] for c in CLEAN); gen_ = sum(x for k, x in v.items() if k not in ("imports_mw", "batteries_mw")); use = sum(v.values())
        s = clean / gen_ * 100
        if s > best.get(y, (-1, ""))[0]:
            best[y] = (s, t)
        cover[y] += clean >= use
    put("q80", "share_2026_pct", best["2026"][0]); put("q80", "best_2026_hour", best["2026"][1]); put("q80", "share_2025_pct", best["2025"][0])
    put("q80", "hours_2026_clean_covers_use", cover["2026"]); put("q80", "hours_2025_clean_covers_use", cover["2025"])

    # compare
    r1 = {a["id"]: a["figures"] for a in json.load(open(os.path.join(HERE, "answersF.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n = 0
    for q in sorted(R2):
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
    open(os.path.join(HERE, "count_check_f.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
