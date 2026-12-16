"""Chain 920, Part AJ, route 2: the headline figures of q661 to q680 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAJ.json).

Written from questions_aj.md and the tables' shapes and parts (runs/c920/explore_aj.py and runs/c920/explore_aj_i.out, read after
the questions were committed) before route 1's code (runs/c920/body_aj.py) was written, as rounds Y19 to Y33 asked:
- Each figure is defined on its own; every series is matched to the header's own name for it; no total row is summed with its parts.
- A superlative is taken over the whole table; part of a year is set only against the same part of other years.
- The first year held is named as such; a stock is not set beside a flow.
- Every part column of a table was listed whole before a figure was defined, and the months each year holds before a span of years.
- Since round Y32: a count that leaves out rows without a year, a place or a cost says how many it leaves out.
- Since round Y33: a gap in dollars across years is also given as a ratio (q668: the evening median over the midday median).
Usage: python count_csv_aj.py   Writes count_check_aj.txt beside it; exit 1 if any figure differs or is missing from route 1.
"""
import collections, csv, datetime, json, os, statistics, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
ET, PT = ZoneInfo("America/New_York"), ZoneInfo("America/Los_Angeles")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def utc(s):
    return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)


def december_days(hourly, tz):
    """Sum each local December 2025 day of an hourly series {ts_utc: value}; return {date: (sum, hours)}."""
    d = collections.defaultdict(lambda: [0.0, 0])
    for ts, v in hourly.items():
        loc = utc(ts).astimezone(tz)
        if loc.year == 2025 and loc.month == 12:
            k = loc.date(); d[k][0] += v; d[k][1] += 1
    return d


def xmas(q, d):
    """Christmas Day 2025 against the ordinary weekdays (Monday to Friday) of 1 to 19 December 2025, whole local days only."""
    x = d[datetime.date(2025, 12, 25)]
    wk = [v[0] for k, v in d.items() if k.day <= 19 and k.weekday() < 5 and v[1] == 24]
    put(q, "xmas_mwh", x[0]); put(q, "xmas_hours", x[1]); put(q, "weekdays_n", len(wk))
    put(q, "weekday_mean_mwh", statistics.mean(wk)); put(q, "xmas_pct_below_weekday", 100 * (1 - x[0] / statistics.mean(wk)))
    others = {k: v[0] for k, v in d.items() if v[1] == 24 and k != datetime.date(2025, 12, 25)}
    put(q, "lowest_other_whole_day", str(min(others, key=others.get))); put(q, "lowest_other_whole_day_mwh", min(others.values()))


def main():
    # q661: New York City (NYISO zone J, eia930_subba:NYIS:ZONJ), Eastern days of December 2025.
    nyc = {r["ts_utc"]: float(r["value"]) for r in rows("eia930_subba_demand_hourly_2025") if r["entity"] == "eia930_subba:NYIS:ZONJ"}
    xmas("q661", december_days(nyc, ET))

    # q662 (refused as asked): the Texas region's temperature (eia930:TEX) is written only for an hour every station holds; the hours
    # of February 2021 held, and of December 2025 to February 2026, are counted against the hours in them.
    tx = collections.Counter()
    for r in rows("region_weather_hourly"):
        if r["entity"] == "eia930:TEX":
            m = r["ts_utc"][:7]
            if m == "2021-02" or "2025-12" <= m <= "2026-02":
                tx["feb2021" if m == "2021-02" else "winter2526"] += 1
    put("q662", "hours_held_feb2021", tx["feb2021"]); put("q662", "hours_in_feb2021", 28 * 24)
    put("q662", "hours_held_winter2526", tx["winter2526"]); put("q662", "hours_in_winter2526", (31 + 31 + 28) * 24)

    # q663: California (eia930:CISO) peak demand of each year 2022 to 2026 and its day; the notices CAISO issued each year (caiso:ISO
    # notices_*, a count a day); the batteries' share of the evening peak on 2026's peak day.
    pk = collections.defaultdict(dict); no = collections.Counter(); bs = {}
    for r in rows("caiso_reliability_daily"):
        y = r["ts_utc"][:4]
        if r["entity"] == "eia930:CISO" and r["variable"] == "peak_demand_mw":
            pk[y][r["ts_utc"][:10]] = float(r["value"])
        elif r["entity"] == "caiso:ISO" and r["variable"].startswith("notices_") and y >= "2022":
            no[(y, r["variable"][8:])] += float(r["value"])
        elif r["entity"] == "caiso:ISO" and r["variable"] in ("battery_share_pct", "battery_mw_evening_peak"):
            bs[(r["variable"], r["ts_utc"][:10])] = float(r["value"])
    for y in ("2022", "2023", "2024", "2025", "2026"):
        d = max(pk[y], key=pk[y].get); put("q663", f"peak_mw_{y}", pk[y][d]); put("q663", f"peak_day_{y}", d)
    put("q663", "peak_2026_pct_below_2022", 100 * (1 - max(pk["2026"].values()) / max(pk["2022"].values())))
    put("q663", "peak_newest_day", max(pk["2026"]))
    for y in ("2022", "2026"):
        put("q663", f"notices_{y}", ",".join(f"{k[1]}={int(v)}" for k, v in sorted(no.items()) if k[0] == y))
    for y in ("2022", "2023", "2024", "2025", "2026"):
        # since round Y34: the energy emergency alerts (stages 1 to 3, not the watch) each year
        put("q663", f"eea_alerts_{y}", sum(no[(y, k)] for k in ("eea1", "eea2", "eea3"))); put("q663", f"eea3_{y}", no[(y, "eea3")])
    d26 = max(pk["2026"], key=pk["2026"].get)
    put("q663", "battery_share_pct_peak_day_2026", bs[("battery_share_pct", d26)]); put("q663", "battery_mw_peak_day_2026", bs[("battery_mw_evening_peak", d26)])

    # q664: the seven grids' yearly stress figures, 2025 against 2026 (2026 to the end of October: months_held); California's net load
    # minimum each year and its hour.
    gs = collections.defaultdict(dict); at = {}
    for r in rows("grid_stress_yearly"):
        gs[(r["entity"], r["variable"])][r["ts_utc"][:4]] = float(r["value"])
        if r["entity"] == "iso:caiso" and r["variable"] == "net_load_min_mw":
            at[r["ts_utc"][:4]] = r["x_at"]
    grids = sorted({e for e, v in gs})
    for g in grids:
        for v in ("peak_demand_mw", "evening_ramp_3h_max_mw", "months_held"):
            for y in ("2025", "2026"):
                if y in gs[(g, v)]:
                    put("q664", f"{g[4:]}_{v}_{y}", gs[(g, v)][y])
    put("q664", "grids_without_2026", ",".join(g[4:] for g in grids if "2026" not in gs[(g, "peak_demand_mw")]))
    nl = gs[("iso:caiso", "net_load_min_mw")]
    for y in sorted(nl):
        put("q664", f"caiso_net_load_min_mw_{y}", nl[y])
    put("q664", "caiso_net_load_min_at_2026", at["2026"]); put("q664", "caiso_first_year_below_zero", min(y for y in nl if nl[y] < 0))
    put("q664", "caiso_ws_share_at_min_2026", gs[("iso:caiso", "net_load_min_wind_solar_share_pct")]["2026"])
    put("q664", "caiso_first_year_held", min(nl))
    up = [g[4:] for g in grids if "2026" in gs[(g, "peak_demand_mw")] and gs[(g, "peak_demand_mw")]["2026"] > gs[(g, "peak_demand_mw")]["2025"]]
    put("q664", "grids_peak_up", ",".join(up))

    # q665: operating batteries (status operating) by ISO, nameplate MW and EIA's energy MWh; the snapshot's vintage.
    mw = collections.Counter(); mwh = collections.Counter(); vint = set(); oy = collections.Counter()
    for r in rows("storage_capacity"):
        vint.add(r["vintage"])
        if r["status"] == "operating":
            k = r["iso"] or "none"
            mw[k] += float(r["capacity_mw"] or 0); mwh[k] += float(r["energy_capacity_mwh"] or 0)
            if k in ("ERCOT", "CAISO"):
                oy[(k, int(r["operating_year"][:4]))] += float(r["capacity_mw"] or 0)
    # since round Y34: the batteries in service in October 2026, by the year each started: cumulative MW, ERCOT and CAISO, 2019 to 2026
    cum = {}
    for k in ("ERCOT", "CAISO"):
        for y in range(2019, 2027):
            cum[(k, y)] = sum(v for (k2, y2), v in oy.items() if k2 == k and y2 <= y)
            put("q665", f"cum_mw_{k}_{y}", cum[(k, y)])
    put("q665", "ercot_passes_caiso_year", min(y for y in range(2019, 2027) if cum[("ERCOT", y)] > cum[("CAISO", y)]))
    put("q665", "vintage", ",".join(sorted(vint)))
    for k in mw:
        put("q665", f"mw_{k}", mw[k]); put("q665", f"mwh_{k}", mwh[k])
    isos = [k for k in mw if k != "none"]
    put("q665", "top_mw_iso", max(isos, key=mw.get)); put("q665", "top_mwh_iso", max(isos, key=mwh.get))
    put("q665", "us_mw", sum(mw.values())); put("q665", "us_mwh", sum(mwh.values()))
    put("q665", "hours_ERCOT", mwh["ERCOT"] / mw["ERCOT"]); put("q665", "hours_CAISO", mwh["CAISO"] / mw["CAISO"])
    for k in mw:  # since round Y34: every grid's hours at full power
        if k not in ("ERCOT", "CAISO") and mw[k] > 0:
            put("q665", f"hours_{k}", mwh[k] / mw[k])

    # q666: California's batteries (caiso:ISO): mean MWh discharged a day, December 2025 to February 2026 against June to August 2026;
    # the most common hour of the day's top discharge in each season; December 2025 against December 2026 (1 to 13 December).
    dc = collections.defaultdict(dict)
    for r in rows("storage_daily_cycle"):
        if r["entity"] == "caiso:ISO":
            dc[r["variable"]][r["ts_utc"][:10]] = float(r["value"])
    dis = dc["mwh_discharged"]
    win = [v for d, v in dis.items() if "2025-12" <= d[:7] <= "2026-02"]; sm = [v for d, v in dis.items() if "2026-06" <= d[:7] <= "2026-08"]
    put("q666", "winter_days", len(win)); put("q666", "summer_days", len(sm))
    put("q666", "winter_mean_mwh", statistics.mean(win)); put("q666", "summer_mean_mwh", statistics.mean(sm))
    ph = dc["peak_discharge_hour"]
    put("q666", "winter_mode_hour", statistics.mode([v for d, v in ph.items() if "2025-12" <= d[:7] <= "2026-02"]))
    put("q666", "summer_mode_hour", statistics.mode([v for d, v in ph.items() if "2026-06" <= d[:7] <= "2026-08"]))
    d25 = [v for d, v in dis.items() if "2025-12-01" <= d <= "2025-12-13"]; d26 = [v for d, v in dis.items() if "2026-12-01" <= d <= "2026-12-13"]
    put("q666", "dec_days_2025", len(d25)); put("q666", "dec_days_2026", len(d26))
    put("q666", "dec_pct_2026_on_2025", 100 * (statistics.mean(d26) / statistics.mean(d25) - 1))
    put("q666", "newest_day", max(dis))

    # q667: ERCOT load zones: the mean day-ahead price (spp_dam) of 2026 (to the newest hour held) and of 2025 over the same hours of the
    # year; the real-time (spp_rtm) means of the four zones that have them; against Houston.
    zd = collections.defaultdict(lambda: [0.0, 0]); last = ""; zf = collections.defaultdict(lambda: [0.0, 0])
    for r in rows("ercot_zone_prices_history"):
        if r["year"] == "2026":
            last = max(last, r["ts_utc"])
        # since round Y34: the real-time mean of West Texas and Houston in every year held, by the table's own year column
        if r["variable"] == "spp_rtm" and r["entity"] in ("ercot:LZ_WEST", "ercot:LZ_HOUSTON"):
            k = (r["year"], r["entity"][6:]); zf[k][0] += float(r["value"]); zf[k][1] += 1
    for y in sorted({k[0] for k in zf}):
        w, h = zf[(y, "LZ_WEST")], zf[(y, "LZ_HOUSTON")]
        put("q667", f"rtm_year_LZ_WEST_{y}", w[0] / w[1]); put("q667", f"rtm_year_LZ_HOUSTON_{y}", h[0] / h[1])
        put("q667", f"rtm_year_west_pct_over_houston_{y}", 100 * ((w[0] / w[1]) / (h[0] / h[1]) - 1))
    for r in rows("ercot_zone_prices_history"):
        y = r["year"]
        # 2025 over the same span as 2026: intervals stamped in 2025 up to 2026's newest month, day and time (UTC)
        if (y == "2025" and r["ts_utc"][:4] == "2025" and r["ts_utc"][5:] <= last[5:]) or (y == "2026" and r["ts_utc"][:4] == "2026"):
            k = (y, r["entity"][6:], r["variable"]); zd[k][0] += float(r["value"]); zd[k][1] += 1
    put("q667", "last_interval_2026", last)
    for (y, z, v), (s, n) in sorted(zd.items()):
        put("q667", f"{v}_{z}_{y}", s / n)
    dam26 = {z: s / n for (y, z, v), (s, n) in zd.items() if y == "2026" and v == "spp_dam"}
    put("q667", "dam_top_zone_2026", max(dam26, key=dam26.get)); put("q667", "dam_zones", len(dam26))
    put("q667", "dam_top_pct_over_houston_2026", 100 * (max(dam26.values()) / dam26["LZ_HOUSTON"] - 1))
    rt = {(y, z): s / n for (y, z, v), (s, n) in zd.items() if v == "spp_rtm"}
    put("q667", "rtm_west_pct_over_houston_2025", 100 * (rt[("2025", "LZ_WEST")] / rt[("2025", "LZ_HOUSTON")] - 1))
    put("q667", "rtm_west_pct_over_houston_2026", 100 * (rt[("2026", "LZ_WEST")] / rt[("2026", "LZ_HOUSTON")] - 1))

    # q668: ERCOT's hub average, each month of 2026: the evening (16:00 to 21:00 Central) median over the midday (12:00 to 16:00) median,
    # and the dollar gap; December partial.
    pm = collections.defaultdict(dict); pa = collections.defaultdict(dict)
    for r in rows("ercot_peak_premium_monthly"):
        if r["entity"] == "ercot:HB_BUSAVG" and r["ts_utc"][:4] == "2026":
            pm[r["variable"]][r["ts_utc"][:7]] = float(r["value"])
        if r["entity"] == "ercot:HB_BUSAVG" and r["variable"] in ("midday_median", "peak_median", "midday_q1"):
            pa[r["variable"]][r["ts_utc"][:7]] = float(r["value"])
    # since round Y34: every February's midday and evening medians; the lowest midday median of every month held
    for m in sorted(pa["midday_median"]):
        if m[5:] == "02":
            put("q668", f"feb_md_{m[:4]}", pa["midday_median"][m]); put("q668", f"feb_pm_{m[:4]}", pa["peak_median"][m])
    lo = sorted(pa["midday_median"], key=pa["midday_median"].get)
    put("q668", "months_held_all", len(lo)); put("q668", "first_month_held", min(lo))
    put("q668", "midday_low_month_all", lo[0]); put("q668", "midday_second_low_month_all", lo[1]); put("q668", "midday_third_low_month_all", lo[2])
    put("q668", "midday_q1_2026_02", pa["midday_q1"]["2026-02"])
    rat = {m: pm["peak_median"][m] / pm["midday_median"][m] for m in pm["peak_median"]}
    for m in sorted(rat):
        put("q668", f"ratio_{m}", rat[m])
    put("q668", "top_ratio_month", max(rat, key=rat.get)); put("q668", "top_gap_month", max(pm["peak_minus_midday_median"], key=pm["peak_minus_midday_median"].get))
    put("q668", "midday_median_2026_02", pm["midday_median"]["2026-02"]); put("q668", "peak_median_2026_02", pm["peak_median"]["2026-02"])
    put("q668", "gap_2026_11", pm["peak_minus_midday_median"]["2026-11"]); put("q668", "n_intervals_2026_12", pm["n_intervals"]["2026-12"])
    put("q668", "midday_low_month", min(pm["midday_median"], key=pm["midday_median"].get))

    # q669 (refused as asked): the months the monthly table holds.
    put("q669", "months_held", ",".join(sorted({r["ts_utc"][:7] for r in rows("ercot_wind_solar_hsl_monthly")})))

    # q670: CAISO's day-ahead cleared load (caiso:system), Pacific days of December 2025.
    ca = {r["ts_utc"]: float(r["value"]) for r in rows("caiso_dam_cleared_energy") if r["entity"] == "caiso:system"}
    xmas("q670", december_days(ca, PT))

    # q671: California's total system power: imports (Northwest and Southwest) over total_system_power, 2025 (the newest year) and 2015.
    ce = collections.defaultdict(float)
    for r in rows("cec_total_system_generation_annual"):
        ce[(r["ts_utc"][:4], r["variable"], r["entity"].split(":")[1])] += float(r["value"])
    tot = lambda y, v: sum(x for k, x in ce.items() if k[0] == y and k[1] == v)
    for y in ("2015", "2025"):
        put("q671", f"imports_share_pct_{y}", 100 * tot(y, "imports") / tot(y, "total_system_power"))
        put("q671", f"imports_mwh_{y}", tot(y, "imports")); put("q671", f"total_mwh_{y}", tot(y, "total_system_power"))
        put("q671", f"nw_mwh_{y}", ce[(y, "imports", "northwest")]); put("q671", f"sw_mwh_{y}", ce[(y, "imports", "southwest")])
    put("q671", "newest_year", max(k[0] for k in ce))

    # q672 (partly refused: two grids held, CAISO and SPP): 2026's mean congestion share by pricing point (mean of the months).
    pc = collections.defaultdict(list)
    for r in rows("price_congestion_monthly"):
        if r["ts_utc"][:4] == "2026" and r["variable"] == "congestion_share_pct":
            pc[r["entity"]].append(float(r["value"]))
    for e, v in pc.items():
        put("q672", f"share_{e.split(':')[1]}", statistics.mean(v))
    put("q672", "points", len(pc)); put("q672", "widest_point", max(pc, key=lambda e: abs(statistics.mean(pc[e]))))

    # q673: 2026's flows between the EIA's regions (x_level region): the sum of the absolute daily net flow by pair; the largest.
    ip = collections.defaultdict(float); ipn = collections.defaultdict(float); ba = collections.defaultdict(float)
    for r in rows("interchange_pair_daily"):
        if r["ts_utc"][:4] == "2026":
            if r["x_level"] == "region":
                ip[r["entity"]] += abs(float(r["value"])); ipn[r["entity"]] += float(r["value"])
            else:
                ba[r["entity"]] += abs(float(r["value"]))
    top = max(ip, key=ip.get); put("q673", "top_pair", top); put("q673", "top_abs_mwh", ip[top]); put("q673", "top_net_mwh", ipn[top])
    s2 = sorted(ip, key=ip.get)[-2]; put("q673", "second_pair", s2); put("q673", "second_abs_mwh", ip[s2])
    put("q673", "ba_top_pair", max(ba, key=ba.get)); put("q673", "ba_top_abs_mwh", max(ba.values()))

    # q674 (partly refused: customers are not in the table): utilities (distinct numbers) each data year; 2025 by ownership.
    ut = collections.defaultdict(set); own = collections.defaultdict(set)
    for r in rows("eia861_utility_data"):
        ut[r["x_year"]].add(r["x_utility_number"])
        if r["x_year"] == "2025":
            own[r["x_ownership"]].add(r["x_utility_number"])
    for y in sorted(ut):
        put("q674", f"utilities_{y}", len(ut[y]))
    for o in own:
        put("q674", f"own_{o.replace(' ', '_')}", len(own[o]))

    # q675: SPP's day-ahead cleared load (spp:SPP only; spp:SWPW, the western expansion, from April 2026, is apart), by Central month.
    sp = collections.defaultdict(float); spn = collections.Counter()
    for r in rows("spp_dam_cleared_energy"):
        if r["entity"] == "spp:SPP":
            m = r["ts_utc"][:7]; sp[m] += float(r["value"]); spn[m] += 1
    m26 = {m: v for m, v in sp.items() if m[:4] == "2026" and spn[m] >= 24 * 28}
    put("q675", "top_month_2026", max(m26, key=m26.get)); put("q675", "top_month_mwh", max(m26.values()))
    put("q675", "low_month_2026", min(m26, key=m26.get)); put("q675", "low_month_mwh", min(m26.values()))
    put("q675", "whole_months_2026", len(m26)); put("q675", "first_month", min(sp))

    # q676: refinery utilization (EIA's percent of operable capacity, as a ratio), the five PADDs and the US, mean of 2026's months.
    ru = collections.defaultdict(list)
    for r in rows("eia_refinery_utilization_monthly"):
        if r["variable"] == "utilization" and r["ts_utc"][:4] == "2026" and ("PADD" in r["node"] or r["node"].startswith("U.S.")):
            ru[r["node"].split(" Percent")[0]].append(float(r["value"]))
    for k, v in ru.items():
        put("q676", f"util_{k.replace(' ', '_').replace('(', '').replace(')', '').replace('.', '')}", statistics.mean(v))
    pad = {k: statistics.mean(v) for k, v in ru.items() if "PADD" in k}
    put("q676", "top_padd", max(pad, key=pad.get)); put("q676", "months_2026", max(len(v) for v in ru.values()))

    # q677: average demand growth on the year before, 2025 (the newest whole year), every area in the table but the Lower 48.
    dg = {}; av = {}
    for r in rows("eia930_demand_growth"):
        if r["ts_utc"][:4] == "2025":
            if r["variable"] == "avg_demand_growth_yoy_pct":
                dg[r["entity"]] = float(r["value"])
            elif r["variable"] == "avg_demand_mw":
                av[r["entity"]] = float(r["value"])
    put("q677", "areas", len([e for e in dg if e != "eia930:US48"]))
    big = {e: v for e, v in dg.items() if e != "eia930:US48" and av.get(e, 0) >= 10000}
    put("q677", "top_large", max(big, key=big.get)); put("q677", "top_large_pct", max(big.values())); put("q677", "large_n", len(big))
    put("q677", "us48_pct", dg["eia930:US48"]); put("q677", "top_any", max((e for e in dg if e != "eia930:US48"), key=dg.get))

    # q678 (partly refused: the table holds the seven grids, not the country): December 2025, each grid's local hour of most solar.
    gm = collections.defaultdict(dict)
    for r in rows("generation_mix_hourly_profile"):
        if r["ts_utc"][:7] == "2025-12" and (r["variable"].startswith("avg_solar_mw_h") or r["variable"] == "solar_share_pct"):
            gm[r["entity"]][r["variable"]] = float(r["value"])
    for e, v in gm.items():
        hs = {k: x for k, x in v.items() if k.startswith("avg_solar_mw_h")}
        h = max(hs, key=hs.get); put("q678", f"{e[4:]}_top_hour", int(h[-2:])); put("q678", f"{e[4:]}_top_mw", hs[h])
        put("q678", f"{e[4:]}_share_pct", v.get("solar_share_pct", -1))
    put("q678", "grids_dec2025", len(gm))

    # q679: Panama's gross generation, each year held; the most, and the hydro share in 2021 (the newest year).
    pa = collections.defaultdict(dict)
    for r in rows("sne_panama_electricity_annual"):
        pa[r["variable"]][r["ts_utc"][:4]] = float(r["value"])
    g = pa["generation_gross_total"]
    put("q679", "newest_year", max(g)); put("q679", "top_year", max(g, key=g.get)); put("q679", "total_mwh_2021", g["2021"])
    put("q679", "hydro_share_pct_2021", 100 * pa["generation_gross_hydro"]["2021"] / g["2021"]); put("q679", "pct_2021_on_2020", 100 * (g["2021"] / g["2020"] - 1))

    # q680 (partly refused: England and Wales are one line): the major power producers' de-rated capacity, 2025 (the newest year).
    uk = {}
    for r in rows("desnz_uk_mpp_capacity_countries_annual"):
        if r["ts_utc"][:4] == "2025" and r["entity"].endswith(":total") and r["variable"] in ("derated_capacity", "capacity_share"):
            uk[(r["entity"].split(":")[1], r["variable"])] = float(r["value"])
    for (c, v), x in uk.items():
        put("q680", f"{c}_{v}", x)

    p = os.path.join(HERE, "answersAJ.json")
    r1 = {a_["id"]: a_ for a_ in json.load(open(p, encoding="utf-8"))["answers"]} if os.path.exists(p) else {}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            if isinstance(v, str):
                ok_ = e_ == v
            else:
                ok_ = e_ is not None and not isinstance(e_, str) and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_aj.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
