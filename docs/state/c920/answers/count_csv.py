"""Chain 920, Part B, route 2: recount each answer's headline figures from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answers.json).

Written separately from build.py: it reads the tables in warehouse/output directly, not the
answers' csv files. Usage: python count_csv.py [--out <warehouse/output>]
Writes count_check.txt beside it; exit 1 if any figure differs by more than its tolerance.
"""
import argparse, csv, datetime as dt, json, os, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
NY = ZoneInfo("America/New_York")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        it = (l for l in f if not l.startswith("#"))
        for r in csv.DictReader(it):
            yield r


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


R2 = {}


def put(qid, name, v):
    R2.setdefault(qid, {})[name] = v


def utc(s):
    return dt.datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=dt.timezone.utc)


def main():
    # ---- daily demand
    daily = {}
    for r in rows("eia930_daily_demand"):
        if r["variable"] == "demand_mwh" and num(r["value"]) is not None:
            daily[(r["entity"][7:], r["ts_utc"][:10])] = float(r["value"])
    us = lambda d: daily[("US48", d)]
    thu = ["2025-12-04", "2025-12-11", "2025-12-18"]; sun = ["2025-12-07", "2025-12-14", "2025-12-21"]
    x = us("2025-12-25"); tm = sum(us(d) for d in thu) / 3; sm = sum(us(d) for d in sun) / 3
    put("q01", "xmas_mwh", x); put("q01", "xmas_vs_thu_pct", (x / tm - 1) * 100); put("q01", "xmas_vs_sun_pct", (x / sm - 1) * 100)
    put("q03", "xmas_2025", us("2025-12-25")); put("q03", "xmas_2024", us("2024-12-25")); put("q03", "xmas_2022", us("2022-12-25"))
    put("q03", "2025_vs_2024_pct", (us("2025-12-25") / us("2024-12-25") - 1) * 100)
    regs = ["CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX"]
    for rg in regs:
        put("q10", f"{rg}_pct", (daily[(rg, "2025-12-25")] / (sum(daily[(rg, d)] for d in thu) / 3) - 1) * 100)

    def hours(dstr):
        d0 = dt.datetime.strptime(dstr, "%Y-%m-%d")
        a = d0.replace(tzinfo=NY); b = (d0 + dt.timedelta(days=1)).replace(tzinfo=NY)
        return round((b.astimezone(dt.timezone.utc) - a.astimezone(dt.timezone.utc)).total_seconds() / 3600)
    by_year = {}
    for (e, d), v in daily.items():
        if e == "US48":
            by_year.setdefault(int(d[:4]), []).append((v / hours(d), d))
    for y in range(2019, 2026):
        lst = sorted(by_year[y])
        put("q08", f"quietest_{y}", lst[0][1])
        nyd = f"{y}-01-01"
        key = [v for v, d in lst if d == nyd][0]
        put("q08", f"nyd_{y}_rank", 1 + sum(1 for v, d in lst if v < key))
    l25 = by_year[2025]; key = [v for v, d in l25 if d == "2025-12-25"][0]
    put("q09", "xmas2025_rank", 1 + sum(1 for v, d in l25 if v < key))
    l26 = by_year[2026]; key = [v for v, d in l26 if d == "2026-01-01"][0]
    put("q09", "nyd2026_rank", 1 + sum(1 for v, d in l26 if v < key)); put("q09", "days_2026", len(l26))
    for rg in ["US48"] + regs:
        s26 = s25 = 0.0
        d = dt.date(2026, 1, 1)
        while d <= dt.date(2026, 11, 30):
            a = daily.get((rg, d.isoformat())); b = daily.get((rg, d.replace(year=2025).isoformat()))
            if a is not None and b is not None:
                s26 += a; s25 += b
            d += dt.timedelta(days=1)
        put("q20", f"{rg}_pct", (s26 / s25 - 1) * 100)
        put("q21", f"{rg}_pct", (s26 / s25 - 1) * 100)

    # ---- hourly demand, every balancing authority
    tot = {}; erco = {}
    for r in rows("eia930_ba_demand_hourly"):
        if r["variable"] != "demand_mw":
            continue
        v = num(r["value"])
        if v is None:
            continue
        t = r["ts_utc"]
        tot[t] = tot.get(t, 0.0) + v
        if r["entity"] == "eia930:ERCO":
            erco[t] = v
    def et(t):
        return utc(t).astimezone(NY)
    xh = {t: v for t, v in tot.items() if et(t).strftime("%Y-%m-%d") == "2025-12-25"}
    pk = max(xh, key=xh.get)
    put("q02", "xmas_peak_hour", et(pk).strftime("%Y-%m-%d %H:00 ET")); put("q02", "xmas_peak_mw", xh[pk])
    for y in range(2019, 2027):
        ys = {t: v for t, v in tot.items() if t[:4] == str(y)}
        t = max(ys, key=ys.get); put("q38", f"peak_{y}", ys[t]); put("q38", f"peak_{y}_hour", t)
        es = {t: v for t, v in erco.items() if t[:4] == str(y)}
        put("q31", f"peak_{y}", max(es.values()))
    put("q31", "peak_2026_hour", max(((v, t) for t, v in erco.items() if t[:4] == "2026"))[1])
    a = utc("2025-12-31T23:00:00Z")  # placeholder, replaced below
    def at(local):
        return local.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    nye23 = tot[at(dt.datetime(2025, 12, 31, 23, tzinfo=NY))]; nye00 = tot[at(dt.datetime(2026, 1, 1, 0, tzinfo=NY))]
    put("q07", "nye_drop_pct", (nye00 / nye23 - 1) * 100)
    o23 = o00 = 0.0
    for d in [17, 18, 19, 20, 21, 22, 23, 26, 27, 28, 29, 30]:
        o23 += tot[at(dt.datetime(2025, 12, d, 23, tzinfo=NY))]; o00 += tot[at(dt.datetime(2025, 12, d + 1, 0, tzinfo=NY))]
    put("q07", "ord_drop_pct", (o00 / o23 - 1) * 100)

    # ---- ERCOT daily prices
    pr = {}
    for r in rows("ercot_hub_prices_daily"):
        v = num(r["value"])
        if v is not None:
            pr[(r["entity"], r["variable"], r["ts_utc"][:10])] = v
    hb = lambda var, d: pr[("ercot:HB_HUBAVG", var, d)]
    xm = hb("rt_mean", "2025-12-25"); tmn = sum(hb("rt_mean", d) for d in thu) / 3
    put("q04", "xmas_usd_mwh", xm); put("q04", "xmas_vs_thu_pct", (xm / tmn - 1) * 100)
    for y in (2025, 2026):
        vals = [v for (e, var, d), v in pr.items() if e == "ercot:HB_HUBAVG" and var == "rt_mean" and d[:4] == str(y) and int(d[5:7]) <= 11]
        put("q26", f"mean_{y}", sum(vals) / len(vals))
        for hub in ("HB_WEST", "HB_HOUSTON"):
            put("q27", f"{hub}_{y}", sum(v for (e, var, d), v in pr.items() if e == "ercot:" + hub and var == "rt_hours_below_zero" and d[:4] == str(y) and int(d[5:7]) <= 11))
    d26 = {d: v for (e, var, d), v in pr.items() if e == "ercot:HB_HUBAVG" and var == "rt_mean" and d[:4] == "2026"}
    m26 = {d: v for (e, var, d), v in pr.items() if e == "ercot:HB_HUBAVG" and var == "rt_max" and d[:4] == "2026"}
    put("q34", "dearest_day_2026", max(d26.values())); put("q34", "dearest_day_2026_date", max(d26, key=d26.get))
    put("q34", "dearest_interval_2026", max(m26.values())); put("q34", "dearest_interval_2026_date", max(m26, key=m26.get))
    put("q35", "cheapest_day_2026", min(d26.values())); put("q35", "cheapest_day_2026_date", min(d26, key=d26.get)); put("q35", "mean_day_2026", sum(d26.values()) / len(d26))

    # ---- region fuel (Q5, Q33) and region demand (Q33)
    want = {"2025-12-25", *thu}
    fuels = {f"net_generation_{x}_mw" for x in ["coal", "natural_gas", "nuclear", "wind", "solar", "hydro", "storage", "other"]}
    a5 = json.load(open(os.path.join(HERE, "answers.json"), encoding="utf-8"))
    regs5 = a5_note = [a for a in a5["answers"] if a["id"] == "q05"][0]["note"].split(": ")[1].split(", ")
    ws = {"x": 0.0, "t": 0.0}; al = {"x": 0.0, "t": 0.0}
    txs = {}
    for r in rows("eia930_region_fuel_hourly"):
        if r["ba"] == "tex" and r["variable"] == "net_generation_storage_mw":
            txs[r["ts_utc"]] = float(r["value"])
        if r["variable"] in fuels and r["ba"] in regs5:
            day = et(r["ts_utc"]).strftime("%Y-%m-%d")
            if day in want:
                k = "x" if day == "2025-12-25" else "t"
                v = float(r["value"])
                al[k] += v
                if r["variable"] in ("net_generation_wind_mw", "net_generation_solar_mw"):
                    ws[k] += v
    put("q05", "xmas_ws_share", ws["x"] / al["x"] * 100); put("q05", "thu_ws_share", ws["t"] / al["t"] * 100)
    t26 = {t: v for t, v in txs.items() if t[:4] == "2026"}; t25 = {t: v for t, v in txs.items() if t[:4] == "2025"}
    pk = max(t26, key=t26.get)
    put("q33", "tx_2026", t26[pk]); put("q33", "tx_2026_hour", pk); put("q33", "tx_2025", max(t25.values()))
    for r in rows("eia930_region_hourly"):
        if r["ba"] == "tex" and r["variable"] == "demand_mw" and r["ts_utc"] == pk:
            put("q33", "tx_share_of_demand", t26[pk] / float(r["value"]) * 100)
    ca = [float(r["value"]) for r in rows("caiso_battery_storage") if r["variable"] == "batteries_mw" and r["ts_utc"][:4] == "2026"]
    put("q33", "ca_2026", max(ca))

    # ---- CO2
    for r in rows("carbon_intensity_daily"):
        pass
    cd = {}
    for r in rows("carbon_intensity_daily"):
        if r["variable"] == "intensity_generation":
            cd[(r["entity"], r["ts_utc"][:10])] = float(r["value"])
    x = cd[("eia930:US48", "2025-12-25")]; tmn = sum(cd[("eia930:US48", d)] for d in thu) / 3
    put("q06", "xmas_kg_mwh", x); put("q06", "xmas_vs_thu_pct", (x / tmn - 1) * 100)
    c26 = {d: v for (e, d), v in cd.items() if e == "eia930:CISO" and d[:4] == "2026"}
    put("q36", "cleanest_2026", min(c26.values())); put("q36", "cleanest_2026_day", min(c26, key=c26.get)); put("q36", "mean_2026", sum(c26.values()) / len(c26))
    cmo = {}
    for r in rows("carbon_intensity_monthly"):
        if r["entity"] == "eia930:US48" and r["variable"] == "intensity_generation" and int(r["ts_utc"][5:7]) <= 10:
            cmo.setdefault(r["ts_utc"][:4], []).append(float(r["value"]))
    put("q23", "mean_2026", sum(cmo["2026"]) / len(cmo["2026"])); put("q23", "mean_2025", sum(cmo["2025"]) / len(cmo["2025"]))

    # ---- gasoline
    g = {}
    for r in rows("eia_retail_fuel_prices"):
        if r["entity"] == "eia:EMM_EPMR_PTE_NUS_DPG":
            g[r["ts_utc"][:10]] = float(r["value"])
    newest = max(g)
    put("q11", "now_usd_gal", g[newest]); put("q11", "xmas2025_usd_gal", g["2025-12-22"])
    for y in (2025, 2026):
        v = [p for d, p in g.items() if d[:4] == str(y) and d[5:] <= "12-08"]
        put("q29", f"mean_{y}", sum(v) / len(v))

    # ---- household prices, weighted by residential sales
    P = {}; S = {}
    for r in rows("eia_retail_electricity_prices"):
        e = r["entity"].split(":")
        if len(e) == 4 and e[3] == "RES" and r["ts_utc"][:4] in ("2025", "2026") and int(r["ts_utc"][5:7]) <= 9:
            P[(e[2], r["ts_utc"][:7])] = num(r["value"])
    for r in rows("eia_retail_sales_monthly"):
        e = r["entity"].split(":")
        if r["variable"] == "retail_sales" and len(e) == 4 and e[3] == "RES" and r["ts_utc"][:4] in ("2025", "2026") and int(r["ts_utc"][5:7]) <= 9:
            S[(e[2], r["ts_utc"][:7])] = num(r["value"])
    def wprice(st, y):
        pq = q = 0.0
        for mth in range(1, 10):
            k = (st, f"{y}-{mth:02d}")
            pq += P[k] * S[k]; q += S[k]
        return pq / q
    for st in ("DC", "HI", "NH", "CT", "US"):
        put("q13", f"{st}_pct", (wprice(st, 2026) / wprice(st, 2025) - 1) * 100)
    put("q14", "US_c26", wprice("US", 2026) / 10); put("q14", "US_c25", wprice("US", 2025) / 10)

    # ---- generation mix
    mix = {}
    for r in rows("state_generation_mix_monthly"):
        y = r["ts_utc"][:4]; mth = int(r["ts_utc"][5:7])
        fuel = r["variable"].replace("net_generation_", "").replace("_mwh", "")
        if fuel == "not_itemized" or mth > 9:
            continue
        k = (r["entity"][4:], y, fuel)
        mix[k] = mix.get(k, 0.0) + float(r["value"])
    def tot_(st, y):
        return sum(v for (s, yy, f), v in mix.items() if s == st and yy == y)
    for st in ("NV", "CA", "CO"):
        put("q15", f"{st}_sh26", mix[(st, "2026", "solar")] / tot_(st, "2026") * 100)
    put("q15", "CO_sh25", mix[("CO", "2025", "solar")] / tot_("CO", "2025") * 100)
    for st in ("US", "TX"):
        for y in ("2015", "2025", "2026"):
            put("q16", f"{st}_{y}_solar", mix[(st, y, "solar")]); put("q16", f"{st}_{y}_coal", mix[(st, y, "coal")])
    for fuel in ("solar", "natural_gas", "wind", "coal", "nuclear"):
        put("q40", f"{fuel}_added", mix[("US", "2026", fuel)] - mix[("US", "2025", fuel)])
    put("q19", "natural_gas_pct", (mix[("US", "2026", "natural_gas")] / mix[("US", "2025", "natural_gas")] - 1) * 100)
    put("q19", "2026_natural_gas_share", mix[("US", "2026", "natural_gas")] / tot_("US", "2026") * 100)
    put("q25", "coal_pct", (mix[("US", "2026", "coal")] / mix[("US", "2025", "coal")] - 1) * 100)
    put("q30", "nuclear_pct", (mix[("US", "2026", "nuclear")] / mix[("US", "2025", "nuclear")] - 1) * 100)

    # ---- batteries and plants
    sb = {}
    for r in rows("storage_buildout_monthly"):
        if r["entity"] == "us:total" and r["variable"] == "battery_operating_mw":
            sb[r["ts_utc"][:7]] = float(r["value"])
    nb = max(sb); y0 = int(nb[:4])
    put("q17", "fleet_now_mw", sb[nb]); put("q17", "added_last12_mw", sb[nb] - sb[f"{y0-1}{nb[4:]}"])
    add = {}; fleet = {"TX": 0.0, "CA": 0.0}; on26 = [0, 0.0]; inv = None
    for r in rows("eia860m_operating_generators"):
        inv = r["vintage"]
        lastm = int(inv[5:7])
        oy, om = num(r["operating_year"]), num(r["operating_month"])
        mw = num(r["nameplate_mw"]) or 0.0
        if oy == 2026 and om is not None and om <= lastm:
            on26[0] += 1; on26[1] += mw
        if r["technology_group"] == "storage":
            if r["state"] in fleet:
                fleet[r["state"]] += mw
            if oy == 2026 and om is not None and om <= lastm:
                add[r["state"]] = add.get(r["state"], 0.0) + mw
    put("q18", "add26_TX", add["TX"]); put("q18", "add26_CA", add["CA"]); put("q18", "fleet_TX", fleet["TX"]); put("q18", "fleet_CA", fleet["CA"])
    put("q28", "units_on26", on26[0]); put("q28", "mw_on26", on26[1])
    off = [0, 0.0]
    for r in rows("eia860m_retired_generators"):
        d = r["retirement_date"]
        if d[:4] == "2026" and int(d[5:7]) <= lastm:
            off[0] += 1; off[1] += num(r["nameplate_mw"]) or 0.0
    put("q28", "units_off26", off[0]); put("q28", "mw_off26", off[1])

    # ---- curtailment
    cu = {}
    for r in rows("iso_curtailment_monthly"):
        cu[(r["entity"], r["variable"], r["ts_utc"][:7])] = float(r["value"])
    def csum(e, vars_, y, last):
        return sum(v for (ee, var, m), v in cu.items() if ee == e and var in vars_ and m[:4] == str(y) and int(m[5:7]) <= last)
    c26 = csum("caiso:ISO", ("curtailed_solar_mwh", "curtailed_wind_mwh"), 2026, 11); c25 = csum("caiso:ISO", ("curtailed_solar_mwh", "curtailed_wind_mwh"), 2025, 11)
    put("q22", "ca2026", c26); put("q22", "ca_pct", (c26 / c25 - 1) * 100)
    put("q22", "ca_share26", csum("caiso:ISO", ("share_curtailed_mwh",), 2026, 10) / csum("caiso:ISO", ("share_output_mwh",), 2026, 10) * 100)

    # ---- records, weather, construction
    for r in rows("generation_mix_records"):
        if r["variable"] == "year_wind_solar_share_max_pct" and r["x_period"] in ("2025", "2026") and r["entity"] in ("iso:ercot", "iso:caiso"):
            put("q32", f"{r['entity'][4:]}_{r['x_period']}", float(r["value"]))
    for r in rows("noaa_climdiv_state_monthly"):
        if r["node"] == "Contiguous United States" and r["variable"] == "temp_avg" and r["ts_utc"][:7] == "2026-07":
            put("q37", "hottest_2026_f", float(r["value"])); put("q37", "above_normal_f", float(r["value"]) - float(r["x_mean_1901_2000"]))
    cs = {}
    for r in rows("census_c30_construction_monthly"):
        if r["entity"] == "census_c30:private:data_center" and r["variable"] == "value_put_in_place" and int(r["ts_utc"][5:7]) <= 8:
            cs[r["ts_utc"][:4]] = cs.get(r["ts_utc"][:4], 0.0) + float(r["value"])
    put("q39", "sum_2026", cs["2026"]); put("q39", "2026_vs_2025_pct", (cs["2026"] / cs["2025"] - 1) * 100)

    # ---- compare
    r1 = {a["id"]: a["figures"] for a in a5["answers"]}
    lines = []; bad = 0; n = 0
    for qid in sorted(R2):
        for k, v2 in R2[qid].items():
            v1 = r1[qid].get(k)
            if isinstance(v2, str) or isinstance(v1, str):
                ok = str(v1)[:len(str(v2))] == str(v2) or str(v2)[:len(str(v1))] == str(v1) or str(v1)[:10] == str(v2)[:10]
            else:
                ok = v1 is not None and abs(v1 - v2) <= 1e-6 * max(1.0, abs(v2))
            n += 1; bad += (not ok)
            lines.append(f"{'ok  ' if ok else 'DIFF'} {qid} {k}: route 1 {v1} | route 2 {v2}")
    lines.append(f"{n} figures recounted by the csv module alone, {bad} differ")
    open(os.path.join(HERE, "count_check.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines[-15:]))
    return 1 if bad else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default=OUT)
    OUT = ap.parse_args().out
    sys.exit(main())
