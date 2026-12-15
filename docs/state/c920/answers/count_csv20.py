"""Chain 920, Part E, route 2: recount the headline figures of q41 to q60 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answers20.json).

Written separately from build20.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Usage: python count_csv20.py   Writes count_check20.txt beside it; exit 1 if any figure differs.
"""
import csv, datetime as dt, json, os, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
NY = ZoneInfo("America/New_York")
R2 = {}


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def mean(v):
    return sum(v) / len(v)


def main():
    # q41
    us = {r["ts_utc"][:10]: float(r["value"]) for r in rows("eia930_daily_demand") if r["entity"] == "eia930:US48" and r["variable"] == "demand_mwh"}
    put("q41", "cold_mwh", us["2026-01-27"])
    put("q41", "oct25_mean_mwh", mean([v for d, v in us.items() if d.startswith("2025-10")]))
    put("q41", "w26_max_mwh", max(v for d, v in us.items() if "2026-11-01" <= d <= "2026-12-13"))
    put("q41", "w25_max_mwh", max(v for d, v in us.items() if "2025-11-01" <= d <= "2025-12-13"))
    put("q41", "summer_peak_day_mwh", us["2026-07-02"])

    # q42, q43: hourly demand by balancing authority
    hour = {}; ba = {}
    for r in rows("eia930_ba_demand_hourly"):
        if r["variable"] != "demand_mw" or r["ts_utc"] < "2025-06-01" or r["value"] == "":
            continue
        t, v = r["ts_utc"], float(r["value"])
        s = hour.setdefault(t, [0.0, 0]); s[0] += v; s[1] += 1
        ba.setdefault(r["entity"], []).append((t, v))
    counts = {}
    for t, (v, n) in hour.items():
        counts[n] = counts.get(n, 0) + 1
    N = max(counts, key=counts.get)
    days = {}
    for t, (v, n) in hour.items():
        if n != N:
            continue
        et = dt.datetime.strptime(t[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=dt.timezone.utc).astimezone(NY)
        days.setdefault(et.strftime("%Y-%m-%d"), []).append((v, et.hour))
    wm = we = ss = sn = 0; wmax = 0.0
    for d, hv in days.items():
        if len(hv) < 23:
            continue
        v, hr = max(hv)
        if "2025-12-01" <= d <= "2026-02-28":
            if 5 <= hr <= 11:
                wm += 1; wmax = max(wmax, v)
            elif 16 <= hr <= 23:
                we += 1
        elif "2026-06-01" <= d <= "2026-08-31":
            sn += 1; ss += hr in (17, 18)
    put("q42", "n_w_morning", wm); put("q42", "n_w_evening", we); put("q42", "n_s_5to6pm", ss); put("q42", "n_summer_days", sn); put("q42", "w_morning_max_mw", wmax)
    nareas = nover = 0
    for e, sv in ba.items():
        sv.sort()
        keep = []
        for i, (t, v) in enumerate(sv):
            if 0 < i < len(sv) - 1 and v > 1.2 * (sv[i - 1][1] + sv[i + 1][1]) / 2:
                continue
            keep.append((t, v))
        w = [v for t, v in keep if "2025-12-01" <= t < "2026-03-01"]; s = [v for t, v in keep if "2026-06-01" <= t < "2026-10-01"]
        if len(w) < 2000 or len(s) < 2800:
            continue
        nareas += 1; nover += max(w) > max(s)
        code = e.split(":")[1]
        if code in ("CPLE", "FPC", "BPAT", "SC"):
            put("q43", f"{code}_winter_max_mw", max(w)); put("q43", f"{code}_summer_max_mw", max(s))
    put("q43", "n_areas", nareas); put("q43", "n_winter_higher", nover)

    # q44
    st = {r["ts_utc"][:10]: float(r["value"]) for r in rows("eia_gas_storage_weekly") if r["entity"] == "eia:NW2_EPG0_SWO_R48_BCF"}
    put("q44", "now_bcf", st["2026-11-27"]); put("q44", "last_bcf", st["2025-11-28"])
    put("q44", "five_year_mean_bcf", mean([st[d] for d in ("2021-11-26", "2022-11-25", "2023-11-24", "2024-11-29", "2025-11-28")]))

    # q45, q51
    sp = {}
    for r in rows("eia_fuel_spot_prices"):
        sp.setdefault(r["entity"], {})[r["ts_utc"][:10]] = float(r["value"])
    hh = sp["eia:henry_hub"]
    put("q45", "dec26_usd", mean([v for d, v in hh.items() if "2026-12-01" <= d <= "2026-12-08"]))
    put("q45", "dec25_usd", mean([v for d, v in hh.items() if "2025-12-01" <= d <= "2025-12-08"]))
    put("q45", "y26_max_usd", max(v for d, v in hh.items() if "2026-01-01" <= d <= "2026-12-08"))
    for k in ("wti_cushing", "brent"):
        x = sp[f"eia:{k}"]
        for y in (2025, 2026):
            put("q51", f"{k}_{y}_usd", mean([v for d, v in x.items() if f"{y}-01-01" <= d <= f"{y}-12-08"]))
        put("q51", f"{k}_2026_max", max(v for d, v in x.items() if "2026-01-01" <= d <= "2026-12-08"))

    # q46, q47, q59, q60
    gm = {}
    for r in rows("state_generation_mix_monthly"):
        gm.setdefault(r["entity"], {}).setdefault(r["variable"], {})[r["ts_utc"][:7]] = float(r["value"])
    U = gm["eia:US"]
    put("q46", "dec25_mwh", U["net_generation_solar_mwh"]["2025-12"]); put("q46", "jun25_mwh", U["net_generation_solar_mwh"]["2025-06"])
    put("q47", "wind_winter_month_mwh", mean([U["net_generation_wind_mwh"][m] for m in ("2025-12", "2026-01", "2026-02")]))
    put("q47", "wind_summer_month_mwh", mean([U["net_generation_wind_mwh"][m] for m in ("2026-07", "2026-08")]))
    put("q47", "wind26_max_mwh", max(U["net_generation_wind_mwh"][f"2026-{m:02d}"] for m in range(1, 10)))
    m26 = [f"2026-{m:02d}" for m in range(1, 10)]; m25 = [f"2025-{m:02d}" for m in range(1, 10)]
    put("q59", "hydro26_mwh", sum(U["net_generation_hydro_mwh"][m] for m in m26)); put("q59", "hydro25_mwh", sum(U["net_generation_hydro_mwh"][m] for m in m25))
    CF = ("net_generation_nuclear_mwh", "net_generation_hydro_mwh", "net_generation_wind_mwh", "net_generation_solar_mwh")
    over = 0; n = 0
    for e, vv in gm.items():
        code = e.split(":")[1]
        months = {m for var in vv.values() for m in var if m in m26}
        if len(months) != 9:
            continue
        tot = sum(v for var in vv.values() for m, v in var.items() if m in m26)
        cf = sum(v for k, var in vv.items() if k in CF for m, v in var.items() if m in m26)
        if code in ("WA", "US"):
            put("q60", f"{code}_cf_pct", cf / tot * 100)
        if code not in ("US", "DC", "PR"):
            n += 1; over += cf / tot > 0.5
    put("q60", "n_states", n); put("q60", "n_states_over_half", over)

    # q48, q49
    P = {}; S = {}; C = {}
    for r in rows("eia_retail_electricity_prices"):
        if r["entity"].endswith(":RES") and r["value"] != "":
            P[(r["entity"].split(":")[2], r["ts_utc"][:7])] = float(r["value"])
    for r in rows("eia_retail_sales_monthly"):
        if r["entity"].endswith(":RES") and r["value"] != "":
            (S if r["variable"] == "retail_sales" else C)[(r["entity"].split(":")[2], r["ts_utc"][:7])] = float(r["value"])
    for y, ms in (("26", m26), ("25", m25)):
        put("q48", f"bill{y}_usd_month", sum(P[("US", m)] * S[("US", m)] for m in ms) / sum(C[("US", m)] for m in ms))
        put("q48", f"oh_bill{y}_usd_month", sum(P[("OH", m)] * S[("OH", m)] for m in ms) / sum(C[("OH", m)] for m in ms))
    for code in ("ND", "HI", "CA"):
        put("q49", f"{code}_usd_mwh", sum(P[(code, m)] * S[(code, m)] for m in m26) / sum(S[(code, m)] for m in m26))

    # q50
    fu = {}
    for r in rows("eia_retail_fuel_prices"):
        fu.setdefault(r["entity"], []).append((r["ts_utc"], float(r["value"])))
    dsl = sorted(fu["eia:EMD_EPD2D_PTE_NUS_DPG"]); gas = sorted(fu["eia:EMM_EPMR_PTE_NUS_DPG"])
    for y in (2022, 2025, 2026):
        put("q50", f"dsl_{y}", mean([v for t, v in dsl if t.startswith(str(y))][:49]))
    put("q50", "gas_2026", mean([v for t, v in gas if t.startswith("2026")][:49])); put("q50", "gas_2025", mean([v for t, v in gas if t.startswith("2025")][:49]))

    # q52
    for v in ("ev_ports", "ev_ports_dc_fast"):
        for y in (2024, 2025):
            put("q52", f"{v}_{y}", sum(float(r["value"]) for r in rows("afdc_station_counts_annual") if r["variable"] == v and r["ts_utc"].startswith(f"{y}-01-01")))

    # q53
    off = {}
    for r in rows("eia_nuclear_outages_generator_daily"):
        if r["variable"] == "outage_share":
            d = r["ts_utc"][:10]; o = off.setdefault(d, [0, 0]); o[1] += 1; o[0] += float(r["value"]) >= 0.999
    for y in ("2025", "2026"):
        v = [o[0] for d, o in off.items() if d.startswith(y) and d[5:] <= "12-14"]
        put("q53", f"off{y}", mean(v))
    put("q53", "off2026_max", max(o[0] for d, o in off.items() if d.startswith("2026")))

    # q54
    tot = {}
    for r in rows("eia_lng_exports_monthly"):
        if r["variable"] == "export_volume" and "_ENG_" in r["entity"] and r["ts_utc"][5:7] <= "09":
            tot[r["ts_utc"][:4]] = tot.get(r["ts_utc"][:4], 0) + float(r["value"])
    put("q54", "lng2026_mmcf", tot["2026"]); put("q54", "lng2025_mmcf", tot["2025"])

    # q55
    cr = [(r["ts_utc"][:7], float(r["value"])) for r in rows("eia_crude_production_state_monthly")
          if r["entity"] == "eia_crude_production:NUS:MCRFPUS" and r["variable"] == "field_production_per_day"]
    for y in ("2025", "2026"):
        put("q55", f"c{y}_kbd", mean([v for m, v in cr if m.startswith(y) and m[5:] <= "07"]))
    put("q55", "best_month_kbd", max(v for m, v in cr))

    # q57
    for r in rows("grid_all_alerts"):
        k = (r["x_kind"] or "").lower()
        if (r["x_grid"] == "ercot" and "conservation" in k) or (r["x_grid"] == "caiso" and "flex alert" in k):
            if r["event_date"][:4] < "2019":
                continue
            key = f"{r['x_grid']}_{r['event_date'][:4]}"
            R2.setdefault("q57", {})[key] = R2.get("q57", {}).get(key, 0) + 1
    dd = {}
    for r in rows("grid_all_alerts"):
        k = (r["x_kind"] or "").lower()
        if ((r["x_grid"] == "ercot" and "conservation" in k) or (r["x_grid"] == "caiso" and "flex alert" in k)) and r["event_date"][:4] >= "2019":
            dd.setdefault(f"{r['x_grid']}_{r['event_date'][:4]}_days", set()).add(r["event_date"])
    for k2, v in dd.items():
        R2["q57"][k2] = len(v)
    for g in ("ercot", "caiso"):
        for y in ("2023", "2024", "2025", "2026"):
            R2["q57"].setdefault(f"{g}_{y}", 0)

    # compare
    r1 = {a["id"]: a["figures"] for a in json.load(open(os.path.join(HERE, "answers20.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n = 0
    for q in sorted(R2):
        for k, v in sorted(R2[q].items()):
            e = r1[q].get(k)
            n += 1
            ok = e is not None and abs(float(e) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e!r}  {'equal' if ok else 'DIFFERS'}")
    out.append(f"{n} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check20.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out[-12:]))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
