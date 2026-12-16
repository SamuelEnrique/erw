"""Chain 920, Part AI, route 2: the headline figures of q641 to q660 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAI.json).

Written from questions_ai.md and the tables' shapes and parts (runs/c920/shapes_ai1.txt, shapes_ai2.txt, shapes_ai_big.txt,
parts_ai_a.out to parts_ai_g.out, read after the questions were committed) before route 1's code (runs/c920/body_ai.py) was written,
as rounds Y19 to Y32 asked:
- Each figure is defined on its own.
- Every series is matched to the header's own name for it.
- No total row is summed with its parts.
- A superlative is taken over the whole table.
- Part of a year is set only against the same part of other years.
- The first year held is named as such.
- A stock is not set beside a flow.
- Every part column of a table was listed whole before a figure was defined.
- The months each year holds were listed before a span of years was compared.
- Since round Y32: a count that leaves out rows without a year, a place or a cost says how many it leaves out (q643: receipts
  whose cost EIA withholds; q648: pairs left out for a short day).
Usage: python count_csv_ai.py   Writes count_check_ai.txt beside it; exit 1 if any figure differs or is missing from route 1.
"""
import collections, csv, datetime, json, os, statistics, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
EU27 = "AT BE BG CY CZ DE DK EE EL ES FI FR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split()
CT, PT = ZoneInfo("America/Chicago"), ZoneInfo("America/Los_Angeles")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def utc(s):
    return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)


def main():
    # q641 (refused as asked: jet fuel is not in the table, which holds gasoline, distillate, propane and residual fuel oil).
    # What is held: total gasoline (MGTSTUS1) and distillate (MDISTUS1) at the end of July 2026, the newest month, against July 2025;
    # the latest earlier July with less gasoline than July 2026 ("none" if no July held from 2001 had less).
    st = collections.defaultdict(dict); newest = ""
    for r in rows("eia_petroleum_stocks_monthly"):
        newest = max(newest, r["ts_utc"][:7])
        e = r["entity"].split(":", 1)[1]
        if e in ("MGTSTUS1", "MDISTUS1") and r["ts_utc"][5:7] == "07":
            st[e][int(r["ts_utc"][:4])] = float(r["value"])
    put("q641", "newest_month", newest)
    g = st["MGTSTUS1"]; d = st["MDISTUS1"]
    put("q641", "gasoline_kbbl_2026_07", g[2026]); put("q641", "gasoline_kbbl_2025_07", g[2025])
    put("q641", "gasoline_pct_on_2025", 100 * (g[2026] / g[2025] - 1))
    lower = [y for y in g if y < 2026 and g[y] < g[2026]]
    put("q641", "gasoline_lower_july_latest", str(max(lower)) if lower else "none")
    put("q641", "gasoline_first_july_held", str(min(g)))
    put("q641", "distillate_kbbl_2026_07", d[2026]); put("q641", "distillate_kbbl_2025_07", d[2025])

    # q642 (answered in part: weekly use is not held). The Lower 48's weekly net change in working gas, the weeks dated 1 December
    # 2025 to 28 February 2026 (the report's week); the largest withdrawal against the median week of that winter; its rank among
    # every week held from 2010. Beside it, monthly U.S. consumption, January 2026 against January 2025 (MMcf).
    wk = {}
    for r in rows("gas_balance_weekly"):
        if r["entity"] == "gas_storage:lower48" and r["variable"] == "net_change_bcf":
            wk[r["ts_utc"][:10]] = float(r["value"])
        elif r["entity"] == "gas_balance:US" and r["variable"] == "consumption" and r["ts_utc"][:7] in ("2025-01", "2026-01"):
            put("q642", f"consumption_mmcf_{r['ts_utc'][:7].replace('-', '_')}", float(r["value"]))
    win = {k: v for k, v in wk.items() if "2025-12-01" <= k <= "2026-02-28"}
    big = min(win, key=win.get)
    put("q642", "winter_weeks", len(win)); put("q642", "largest_week", big); put("q642", "largest_withdrawal_bcf", -win[big])
    med = statistics.median(-v for v in win.values())
    put("q642", "median_withdrawal_bcf", med); put("q642", "largest_over_median", -win[big] / med)
    put("q642", "rank_since_2010", 1 + sum(1 for v in wk.values() if v < win[big]))
    put("q642", "weeks_equal_since_2010", sum(1 for v in wk.values() if v == win[big]))
    rec = min(wk, key=wk.get); put("q642", "record_week", rec); put("q642", "record_withdrawal_bcf", -wk[rec])
    put("q642", "first_week_held", min(wk))

    # q643 (answered in part: the table holds 2025 only, so December 2024 is not held). Natural gas delivered to power plants in
    # 2025: the cost weighted by heat (Mcf times MMBtu per Mcf), USD per MMBtu, by month; receipts whose cost EIA withholds ('.')
    # are counted and left out.
    num = collections.Counter(); den = collections.Counter(); nwith = 0; nall = 0; hid = 0.0; allh = 0.0
    for r in rows("eia923_fuel_receipts"):
        if r["x_fuel_group"] != "Natural Gas":
            continue
        h = float(r["x_quantity"]) * float(r["x_average_heat_content"]); m = int(r["x_month"])
        nall += 1; allh += h
        c = r["x_fuel_cost"]
        if c in (".", ""):
            hid += h
            continue
        nwith += 1; num[m] += h * float(c); den[m] += h
    av = {m: num[m] / den[m] / 100 for m in den}
    put("q643", "receipts", nall); put("q643", "receipts_with_cost", nwith); put("q643", "withheld_heat_share_pct", 100 * hid / allh)
    put("q643", "usd_mmbtu_2025_12", av[12]); put("q643", "usd_mmbtu_2025_01", av[1])
    put("q643", "usd_mmbtu_2025_year", sum(num.values()) / sum(den.values()) / 100)
    put("q643", "dearest_month", max(av, key=av.get)); put("q643", "dearest_usd", max(av.values()))
    put("q643", "cheapest_month", min(av, key=av.get)); put("q643", "cheapest_usd", min(av.values()))

    # q644: ERCOT's storage resources' net output (positive is discharge), summed over resources each hour, by Central clock hour:
    # February 2026 (the winter month held; the table begins 1 February) against June to August 2026 (to 27 August), MWh per day.
    tot = collections.Counter()
    for r in rows("ercot_sced_esr_hourly"):
        tot[r["ts_utc"]] += float(r["value"])
    by = {"feb": collections.Counter(), "sum": collections.Counter()}; days = {"feb": set(), "sum": set()}
    for ts, v in tot.items():
        lt = utc(ts).astimezone(CT)
        k = "feb" if lt.month == 2 else "sum" if lt.month in (6, 7, 8) else None
        if k:
            by[k][lt.hour] += v; days[k].add(lt.date())
    for k in ("feb", "sum"):
        mean = {h: by[k][h] / len(days[k]) for h in range(24)}
        put("q644", f"{k}_days", len(days[k]))
        top = max(mean, key=mean.get); put("q644", f"{k}_top_hour", top); put("q644", f"{k}_top_mwh", mean[top])
        mo = max(range(5, 11), key=lambda h: mean[h]); put("q644", f"{k}_morning_hour", mo); put("q644", f"{k}_morning_mwh", mean[mo])
        ev = max(range(17, 23), key=lambda h: mean[h]); put("q644", f"{k}_evening_hour", ev); put("q644", f"{k}_evening_mwh", mean[ev])

    # q645 (answered in part: the table holds 2026-09-19 to 2026-12-13, so neither the shortest day nor the longest is held).
    # Texas's solar High Sustained Limit, MWh a day: the first seven days held against the last seven, and the highest and lowest day.
    hs = {r["ts_utc"][:10]: float(r["value"]) for r in rows("ercot_wind_solar_hsl_daily") if r["variable"] == "solar_hsl_mwh"}
    ds = sorted(hs)
    put("q645", "days", len(ds)); put("q645", "first_day", ds[0]); put("q645", "last_day", ds[-1])
    put("q645", "first7_mean_mwh", sum(hs[x] for x in ds[:7]) / 7); put("q645", "last7_mean_mwh", sum(hs[x] for x in ds[-7:]) / 7)
    put("q645", "max_day", max(hs, key=hs.get)); put("q645", "max_mwh", max(hs.values()))
    put("q645", "min_day", min(hs, key=hs.get)); put("q645", "min_mwh", min(hs.values()))

    # q646 (refused as asked: the table holds CAISO's demand on 39 Flex Alert days of 2018 to 2024, none in December). What is held:
    # the days and months held and the highest five-minute demand.
    dm = {}
    for r in rows("caiso_outlook_demand"):
        if r["variable"] == "demand_mw":
            dm[r["ts_utc"]] = float(r["value"])
    dd = {utc(k).astimezone(PT).date() for k in dm}
    put("q646", "days_with_rows", len(dd)); put("q646", "december_days", sum(1 for x in dd if x.month == 12))
    put("q646", "months_held", ",".join(sorted({f"{x.month:02d}" for x in dd})))
    mx = max(dm, key=dm.get); put("q646", "max_demand_mw", dm[mx]); put("q646", "max_demand_ts", mx)

    # q647: CAISO's day-ahead solar forecast against actual solar, each hub-hour holding both and either above zero: the error,
    # the sum of |forecast - actual| over the sum of actual, in winter (December to February, by the UTC month) and in summer
    # (June to August). Winters 2023-24 to 2025-26; summers 2024 to 2026 (the table begins in 2023).
    fa = collections.defaultdict(dict)
    for r in rows("caiso_wind_solar_forecast"):
        if r["variable"] in ("solar_forecast_dam_mw", "solar_actual_mw"):
            fa[(r["entity"], r["ts_utc"])][r["variable"]] = float(r["value"])
    ab = collections.Counter(); ac = collections.Counter(); first = "9"
    for (e, ts), v in fa.items():
        first = min(first, ts[:7])
        if len(v) < 2 or (v["solar_forecast_dam_mw"] <= 0 and v["solar_actual_mw"] <= 0):
            continue
        y, m = int(ts[:4]), int(ts[5:7])
        s = f"w{y}" if m == 12 else f"w{y - 1}" if m in (1, 2) else f"s{y}" if m in (6, 7, 8) else None
        if s:
            ab[s] += abs(v["solar_forecast_dam_mw"] - v["solar_actual_mw"]); ac[s] += v["solar_actual_mw"]
    put("q647", "first_month_held", first)
    for s in ("w2023", "w2024", "w2025", "s2024", "s2025", "s2026"):
        put("q647", f"error_pct_{s}", 100 * ab[s] / ac[s])

    # q648 (answered in part: California's load is not in the table, so no share). The Western market's transfers into CAISO
    # (pairs with CISO; A-B positive is A to B), summed over pairs each interval, December 2026 Pacific days held: the mean from
    # 17:00 to 21:00 and from 10:00 to 14:00, MW, and the partner sending the most in the evening. A pair left out for a short
    # day is missing from that day's sums.
    into = collections.Counter(); part = collections.defaultdict(collections.Counter); dset = set()
    for r in rows("caiso_tie_flows_5min"):
        a, b = r["entity"].split(":", 1)[1].split("-")
        if "CISO" not in (a, b):
            continue
        lt = utc(r["ts_utc"]).astimezone(PT)
        if lt.year != 2026 or lt.month != 12:
            continue
        v = float(r["value"]) if b == "CISO" else -float(r["value"])
        into[r["ts_utc"]] += v; dset.add(lt.date())
        if 17 <= lt.hour < 21:
            part[a if b == "CISO" else b][r["ts_utc"]] += v
    ev = [v for k, v in into.items() if 17 <= utc(k).astimezone(PT).hour < 21]
    md = [v for k, v in into.items() if 10 <= utc(k).astimezone(PT).hour < 14]
    put("q648", "december_days", len(dset)); put("q648", "last_day", str(max(dset)))
    put("q648", "evening_mean_mw", sum(ev) / len(ev)); put("q648", "midday_mean_mw", sum(md) / len(md))
    pm = {p: sum(c.values()) / len(c) for p, c in part.items()}
    top = max(pm, key=pm.get); put("q648", "top_partner", top); put("q648", "top_partner_mw", pm[top])

    # q649 (answered in part: BLM gives no capacity). California's renewable rights-of-way on public lands: counts by commodity
    # (BLM's two spellings of solar joined) and disposition, and the acres of public land BLM names.
    bl = list(rows("blm_ca_renewable_rows"))
    sol = [r for r in bl if r["x_commodity"].lower().startswith("solar")]
    win_ = [r for r in bl if r["x_commodity"].lower().startswith("wind")]
    put("q649", "rows", len(bl)); put("q649", "solar", len(sol)); put("q649", "wind", len(win_))
    for k, grp in (("solar", sol), ("wind", win_)):
        for dsp in ("Authorized", "Pending", "Closed"):
            put("q649", f"{k}_{dsp.lower()}", sum(1 for r in grp if r["x_disposition"] == dsp))
        put("q649", f"{k}_blm_acres", sum(float(r["x_blm_acres"]) for r in grp if r["x_blm_acres"]))
    put("q649", "capacity_given", sum(1 for r in bl if r["capacity_mw"]))

    # q650: ERCOT's bus-average hub, the mean price in the peak block (16:00 to 21:00 Central) over the mean of all intervals, each
    # operating year 2015 to 2026 (2026 to the last interval held); and the peak block's median less the midday block's median.
    pp = collections.defaultdict(dict)
    for r in rows("ercot_peak_premium_annual"):
        if r["entity"] == "ercot:HB_BUSAVG":
            pp[r["variable"]][r["ts_utc"][:4]] = float(r["value"])
    rat = {y: pp["peak_mean"][y] / pp["all_mean"][y] for y in pp["all_mean"]}
    for y in ("2015", "2020", "2021", "2023", "2024", "2025", "2026"):
        put("q650", f"ratio_{y}", rat[y])
    for y in ("2015", "2020", "2024", "2025", "2026"):
        put("q650", f"gap_{y}", pp["peak_minus_midday_median"][y])
    put("q650", "peak_mean_2026", pp["peak_mean"]["2026"]); put("q650", "all_mean_2026", pp["all_mean"]["2026"])
    put("q650", "n_intervals_2026", pp["n_intervals"]["2026"])
    gm = max(pp["peak_minus_midday_median"], key=pp["peak_minus_midday_median"].get); put("q650", "gap_max_year", gm)
    # round Y33: the evening median over the midday median, each year 2015 to 2026
    for y in range(2015, 2027):
        put("q650", f"pm_{y}", pp["peak_median"][str(y)]); put("q650", f"md_{y}", pp["midday_median"][str(y)])
        put("q650", f"medratio_{y}", pp["peak_median"][str(y)] / pp["midday_median"][str(y)])
    put("q650", "peak_median_2026", pp["peak_median"]["2026"]); put("q650", "midday_median_2026", pp["midday_median"]["2026"])

    # q651: Canada's generation by class of producer: industries over all classes, Canada, each year; Alberta's industries.
    sc = {}
    for r in rows("statcan_generation_class_annual"):
        if r["variable"] == "total_all_types_of_electricity_generation":
            sc[(r["entity"].split(":", 1)[1], r["ts_utc"][:4])] = float(r["value"])
    sh = {y: 100 * sc[("ca:industries", y)] / sc[("ca:all", y)] for (e, y) in sc if e == "ca:industries" and ("ca:all", y) in sc}
    for y in ("2005", "2015", "2024", "2025"):
        put("q651", f"industries_share_pct_{y}", sh[y])
    put("q651", "highest_year", max(sh, key=sh.get)); put("q651", "highest_pct", max(sh.values()))
    put("q651", "industries_mwh_2025", sc[("ca:industries", "2025")]); put("q651", "all_mwh_2025", sc[("ca:all", "2025")])
    put("q651", "ab_industries_mwh_2025", sc[("ab:industries", "2025")]); put("q651", "ab_industries_mwh_2005", sc[("ab:industries", "2005")])
    put("q651", "ab_share_of_industries_pct_2025", 100 * sc[("ab:industries", "2025")] / sc[("ca:industries", "2025")])
    put("q651", "ab_industries_share_of_ab_pct_2025", 100 * sc[("ab:industries", "2025")] / sc[("ab:all", "2025")])

    # q652: Switzerland's Wednesdays: nuclear over the sum of the generation types held that day (through 2024 run of river, storage
    # hydro, nuclear and other; from 2025 run of river, storage hydro, nuclear, thermal, wind and solar), winter (December to
    # February) against summer (June to August), and the mean nuclear MWh a Wednesday.
    bf = collections.defaultdict(dict)
    for r in rows("bfe_ch_electricity_wednesdays"):
        bf[r["ts_utc"][:10]][r["variable"]] = float(r["value"])
    types = ("run_of_river", "storage_hydro", "nuclear", "other", "thermal", "wind", "solar")
    for name, lo, hi in (("winter_2025_26", "2025-12-01", "2026-02-28"), ("summer_2025", "2025-06-01", "2025-08-31"),
                         ("winter_2024_25", "2024-12-01", "2025-02-28"), ("summer_2024", "2024-06-01", "2024-08-31")):
        sel = [d_ for d_ in bf if lo <= d_ <= hi]
        nu = sum(bf[d_]["nuclear"] for d_ in sel); gen = sum(bf[d_].get(t, 0.0) for d_ in sel for t in types)
        put("q652", f"nuclear_share_pct_{name}", 100 * nu / gen); put("q652", f"nuclear_mwh_mean_{name}", nu / len(sel))
        put("q652", f"wednesdays_{name}", len(sel))
    put("q652", "last_day", max(bf))

    # q653: Austria's exports less imports of electricity, each year 1970 to 2024 (MWh).
    at = collections.defaultdict(dict)
    for r in rows("statat_austria_electricity_annual"):
        if r["entity"] == "statat_ele:at" and r["variable"] in ("imports", "exports"):
            at[r["variable"]][int(r["ts_utc"][:4])] = float(r["value"])
    net = {y: at["exports"][y] - at["imports"][y] for y in at["imports"]}
    for y in (2004, 2023, 2024):
        put("q653", f"net_exports_mwh_{y}", net[y])
    put("q653", "imports_mwh_2024", at["imports"][2024]); put("q653", "exports_mwh_2024", at["exports"][2024])
    before = [y for y in net if y < 2023 and net[y] > 0]
    put("q653", "last_net_export_year_before_2023", str(max(before)) if before else "none")
    put("q653", "largest_net_export_year", str(max(net, key=net.get))); put("q653", "largest_net_export_mwh", max(net.values()))
    put("q653", "largest_net_import_year", str(min(net, key=net.get))); put("q653", "largest_net_import_mwh", -min(net.values()))

    # q654: Germany's industry (Eurostat's TOTAL of the activities it lists), electricity, 2021 to 2024; 2020 is set aside (its
    # construction, F, is zero, a split not reported). Chemicals (C20) and aluminium (C2442) beside it.
    de = collections.defaultdict(dict)
    for r in rows("eurostat_industry_electricity_annual"):
        if r["x_geo_code"] == "DE":
            de[r["x_nace_r2"]][r["ts_utc"][:4]] = float(r["value"])
    for y in ("2021", "2022", "2023", "2024"):
        put("q654", f"total_mwh_{y}", de["TOTAL"][y])
    put("q654", "pct_2024_on_2021", 100 * (de["TOTAL"]["2024"] / de["TOTAL"]["2021"] - 1))
    put("q654", "pct_2024_on_2023", 100 * (de["TOTAL"]["2024"] / de["TOTAL"]["2023"] - 1))
    put("q654", "chem_pct_2024_on_2021", 100 * (de["C20"]["2024"] / de["C20"]["2021"] - 1))
    put("q654", "alu_pct_2024_on_2021", 100 * (de["C2442"]["2024"] / de["C2442"]["2021"] - 1))
    put("q654", "years_held", ",".join(sorted(de["TOTAL"])))

    # q655: wind capacity (RA300, net_capacity, MW): each EU member's addition in 2024 (end 2024 less end 2023); the EU27 aggregate's
    # addition each year, its best year and 2024's.
    wc = collections.defaultdict(dict)
    for r in rows("eurostat_renewable_capacity_annual"):
        if r["x_siec"] == "RA300" and r["variable"] == "net_capacity":
            wc[r["x_geo_code"]][int(r["ts_utc"][:4])] = float(r["value"])
    add = {c: wc[c][2024] - wc[c][2023] for c in EU27 if 2024 in wc[c] and 2023 in wc[c]}
    tc = max(add, key=add.get); put("q655", "top_country_2024", tc); put("q655", "top_country_mw_2024", add[tc])
    put("q655", "members_with_both_years", len(add))
    eu = wc["EU27_2020"]; ea = {y: eu[y] - eu[y - 1] for y in eu if y - 1 in eu}
    put("q655", "eu_add_mw_2024", ea[2024]); by_ = max(ea, key=ea.get); put("q655", "eu_best_year", str(by_)); put("q655", "eu_best_mw", ea[by_])
    put("q655", "eu_capacity_mw_2024", eu[2024])

    # q656: France's gross electricity production from nuclear heat (N900H), MWh: 2024, 2022, 2019, and the highest year from 1990.
    fr = {}; frt = {}
    for r in rows("eurostat_electricity_production_annual"):
        if r["x_geo_code"] == "FR" and r["x_siec"] == "N900H":
            fr[int(r["ts_utc"][:4])] = float(r["value"])
        elif r["x_geo_code"] == "FR" and r["x_siec"] == "TOTAL":
            frt[int(r["ts_utc"][:4])] = float(r["value"])
    for y in (2019, 2022, 2024):
        put("q656", f"nuclear_mwh_{y}", fr[y])
    put("q656", "pct_2024_on_2022", 100 * (fr[2024] / fr[2022] - 1)); put("q656", "pct_2024_on_2019", 100 * (fr[2024] / fr[2019] - 1))
    hy = max(fr, key=fr.get); put("q656", "highest_year", str(hy)); put("q656", "highest_mwh", fr[hy])
    put("q656", "lowest_since_1990_year", str(min(fr, key=fr.get)))
    put("q656", "share_pct_2024", 100 * fr[2024] / frt[2024])

    # q657: solar capacity added in 2025 (end 2025 less end 2024, MW) in each of the UK's twelve regions (England's nine, Scotland,
    # Wales, Northern Ireland; England, the UK and "other sites" left out), the UK's own addition, and the largest region in 2025.
    regs = ["east_midlands", "east_of_england", "london", "north_east", "north_west", "northern_ireland", "scotland", "south_east",
            "south_west", "wales", "west_midlands", "yorkshire_humber"]
    so = collections.defaultdict(dict)
    for r in rows("desnz_regional_renewable_capacity_annual"):
        e = r["entity"].split(":")
        if e[2] == "solar":
            so[e[1]][r["ts_utc"][:4]] = float(r["value"])
    ad = {g_: so[g_]["2025"] - so[g_]["2024"] for g_ in regs}
    tg = max(ad, key=ad.get); put("q657", "top_region", tg); put("q657", "top_region_mw", ad[tg])
    put("q657", "uk_add_mw", so["uk"]["2025"] - so["uk"]["2024"]); put("q657", "top_share_of_uk_pct", 100 * ad[tg] / (so["uk"]["2025"] - so["uk"]["2024"]))
    lg = max(regs, key=lambda g_: so[g_]["2025"]); put("q657", "largest_region_2025", lg); put("q657", "largest_region_mw_2025", so[lg]["2025"])
    put("q657", "second_add_region", sorted(ad, key=ad.get)[-2]); put("q657", "second_add_mw", sorted(ad.values())[-2])

    # q658: the renewable share (l03) of the mix Luxembourg's suppliers disclose, 2024, 2014, 2009, and the highest year; hydro (sl07).
    lu = collections.defaultdict(dict)
    for r in rows("statec_lu_supplier_mix_annual"):
        lu[r["entity"].split(":")[2]][r["ts_utc"][:4]] = float(r["value"])
    for y in ("2009", "2014", "2024"):
        put("q658", f"renewable_pct_{y}", lu["l03"][y])
    hy = max(lu["l03"], key=lu["l03"].get); put("q658", "highest_year", hy); put("q658", "highest_pct", lu["l03"][hy])
    put("q658", "hydro_pct_2024", lu["sl07"]["2024"]); put("q658", "fossil_pct_2024", lu["l01"]["2024"])

    # q659: Peru's total production a month (bcrp_pe:total): each year 2005 to 2025, the month with the most; 2025 against 2024;
    # January to June 2026 against January to June 2025.
    pe = {}
    for r in rows("bcrp_peru_electricity_monthly"):
        if r["entity"] == "bcrp_pe:total":
            pe[r["ts_utc"][:7]] = float(r["value"])
    tops = collections.Counter()
    for y in range(2005, 2026):
        ms = {k: v for k, v in pe.items() if k[:4] == str(y)}
        tops[max(ms, key=ms.get)[5:7]] += 1
    put("q659", "most_often_top_month", tops.most_common(1)[0][0]); put("q659", "most_often_top_count", tops.most_common(1)[0][1])
    put("q659", "top_month_kinds", len(tops))
    t = {y: sum(v for k, v in pe.items() if k[:4] == y) for y in ("2024", "2025")}
    put("q659", "total_mwh_2025", t["2025"]); put("q659", "total_mwh_2024", t["2024"]); put("q659", "pct_2025_on_2024", 100 * (t["2025"] / t["2024"] - 1))
    h1 = {y: sum(v for k, v in pe.items() if k[:4] == y and k[5:7] <= "06") for y in ("2025", "2026")}
    put("q659", "months_2026", sum(1 for k in pe if k[:4] == "2026")); put("q659", "pct_h1_2026_on_2025", 100 * (h1["2026"] / h1["2025"] - 1))
    m25 = {k: v for k, v in pe.items() if k[:4] == "2025"}; put("q659", "top_month_2025", max(m25, key=m25.get))

    # q660: Åland's sales by sector (the whole of Åland, asub:ax:aland:*): households over the total, 2025, 2015 and 2005; and the
    # exports row, each year it is held.
    ax = collections.defaultdict(dict)
    for r in rows("asub_aland_electricity_sales_annual"):
        ax[r["entity"].split(":", 2)[2]][r["ts_utc"][:4]] = float(r["value"])
    for y in ("2005", "2015", "2025"):
        put("q660", f"households_share_pct_{y}", 100 * ax["aland:households"][y] / ax["aland:total"][y])
    put("q660", "total_mwh_2025", ax["aland:total"]["2025"]); put("q660", "households_mwh_2025", ax["aland:households"]["2025"])
    put("q660", "export_years", ",".join(sorted(ax["export:total"])))
    for y in sorted(ax["export:total"]):
        put("q660", f"exports_mwh_{y}", ax["export:total"][y])

    p = os.path.join(HERE, "answersAI.json")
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
    open(os.path.join(HERE, "count_check_ai.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
