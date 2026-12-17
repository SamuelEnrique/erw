"""Chain 920, Part F, route 1: answer the twenty questions of questions_f.md (q61 to q80) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q61.csv to q80.csv,
their .py and .do files, and answersF.json beside this file. Reads warehouse/output read-only; every table read
has the verdict public in docs/licenses.md.
Usage: python build_f.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
CT = "America/Chicago"


def row(table, entity, variable, ts, value, role, label=""):
    return {"table": table, "entity": entity, "variable": variable, "ts_utc": ts, "value": float(value), "role": role, "label": str(label)}


def wd(day):
    return pd.Timestamp(day).day_name()


def main():
    # ================= H. New Year
    T = "eia930_daily_demand"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    us = d[(d.entity == "eia930:US48") & (d.variable == "demand_mwh")].set_index("ts_utc").value.sort_index()
    rows = []
    for t, v in us.items():
        day = t[:10]
        if day == "2026-01-01":
            rows.append(row(T, "eia930:US48", "demand_mwh", t, v, "nyd26", day))
        elif day.startswith("2026-01") and wd(day) == "Thursday":
            rows.append(row(T, "eia930:US48", "demand_mwh", t, v, "thu26", day))
        if day.startswith("2026-01"):
            rows.append(row(T, "eia930:US48", "demand_mwh", t, v, "jan26", day))
        if day == "2025-01-01":
            rows.append(row(T, "eia930:US48", "demand_mwh", t, v, "nyd25", day))
        elif day.startswith("2025-01") and wd(day) == "Wednesday":
            rows.append(row(T, "eia930:US48", "demand_mwh", t, v, "wed25", day))
    spec = [["val", "nyd26_mwh", "nyd26"], ["mean", "thu26_mean_mwh", "thu26"], ["pct", "nyd26_vs_thu_pct", "nyd26_mwh", "thu26_mean_mwh"],
            ["rank", "nyd26_rank_in_jan", "jan26", "2026-01-01"], ["count", "jan26_days", "jan26"], ["argmin", "jan26_lowest_day", "jan26"],
            ["val", "nyd25_mwh", "nyd25"], ["mean", "wed25_mean_mwh", "wed25"], ["pct", "nyd25_vs_wed_pct", "nyd25_mwh", "wed25_mean_mwh"]]
    f = answer("q61", "Does the country use less electricity on New Year's Day than on an ordinary winter day?", "", spec, rows, [T],
               "Lower 48, EIA's Eastern days. New Year's Day 2026 was a Thursday and is set against the other Thursdays of January 2026 (8, 15, 22 and 29 January; the cold of late January raises the last two); New Year's Day 2025, a Wednesday, against the other Wednesdays of January 2025. The weather does much of any one day.")
    A["q61"]["sentence"] = (f"Yes: on New Year's Day 2026 the Lower 48 used {f['nyd26_mwh']/1e6:.2f} million MWh, {-f['nyd26_vs_thu_pct']:.0f}% less than on the other Thursdays of January "
                            f"({f['thu26_mean_mwh']/1e6:.2f} million); of the month's {int(f['jan26_days'])} days it ranked {int(f['nyd26_rank_in_jan'])} from the quietest. "
                            f"In 2025 New Year's Day used {-f['nyd25_vs_wed_pct']:.0f}% less than the other Wednesdays of January.")

    # ---------------- Q62: New York's grid around midnight on New Year's Eve
    T = "eia930_ba_demand_hourly"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        parts.append(ch[(ch.entity == "eia930:NYIS") & (ch.variable == "demand_mw") & (ch.ts_utc >= "2025-11-30") & (ch.ts_utc < "2026-01-03")])
    ny = pd.concat(parts).sort_values("ts_utc")
    ny["et"] = pd.to_datetime(ny.ts_utc, utc=True).dt.tz_convert("America/New_York")
    rows = []
    for r in ny.itertuples():
        et = r.et
        # the night of 31 December into 1 January, 20:00 to 02:00 Eastern, hour by hour (the hour that begins at the time named)
        if (et.date() == pd.Timestamp("2025-12-31").date() and et.hour >= 20) or (et.date() == pd.Timestamp("2026-01-01").date() and et.hour <= 2):
            rows.append(row(T, r.entity, "demand_mw", r.ts_utc, r.value, f"nye_{et:%H}", f"{et:%Y-%m-%d %H:00} Eastern"))
        # ordinary nights: 1 to 19 December 2025, the hour before midnight and the hour after it
        if pd.Timestamp("2025-12-01").date() <= et.date() <= pd.Timestamp("2025-12-19").date() and et.hour == 23:
            rows.append(row(T, r.entity, "demand_mw", r.ts_utc, r.value, "dec_23", f"{et:%Y-%m-%d %H:00} Eastern"))
        if pd.Timestamp("2025-12-02").date() <= et.date() <= pd.Timestamp("2025-12-20").date() and et.hour == 0:
            rows.append(row(T, r.entity, "demand_mw", r.ts_utc, r.value, "dec_00", f"{et:%Y-%m-%d %H:00} Eastern"))
    spec = [["val", f"nye_{h:02d}_mw", f"nye_{h:02d}"] for h in (20, 21, 22, 23, 0, 1, 2)]
    spec += [["pct", "nye_midnight_change_pct", "nye_00_mw", "nye_23_mw"], ["mean", "dec_23_mean_mw", "dec_23"], ["mean", "dec_00_mean_mw", "dec_00"],
             ["pct", "dec_midnight_change_pct", "dec_00_mean_mw", "dec_23_mean_mw"], ["count", "dec_nights", "dec_00"]]
    f = answer("q62", "What happens to the grid at midnight on New Year's Eve: does use rise, fall or stay flat over the hours around it?", "", spec, rows, [T],
               "New York's grid (NYISO, EIA's balancing area NYIS), the hour that begins at the time named, Eastern time. The country spans four time zones, so one grid is taken where midnight is one moment. Ordinary nights: 1 to 19 December 2025, the hour from 23:00 and the hour from midnight.")
    A["q62"]["sentence"] = (f"It keeps falling, as on any night: in New York's grid use went from {f['nye_23_mw']:,.0f} MW in the hour from 23:00 to {f['nye_00_mw']:,.0f} MW in the hour from midnight "
                            f"({f['nye_midnight_change_pct']:+.1f}%), against {f['dec_midnight_change_pct']:+.1f}% on an ordinary December night.")

    # ---------------- Q63, Q64, Q78: ERCOT's hub average, by day
    T = "ercot_hub_prices_daily"
    e = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    e = e[e.entity.isin(["ercot:HB_HUBAVG", "ercot:HB_WEST"])]
    hub = e[e.entity == "ercot:HB_HUBAVG"]
    rows = []
    for r in hub[hub.variable.isin(["da_mean", "rt_mean"])].itertuples():
        day = r.ts_utc[:10]
        mk = r.variable[:2]
        if day == "2026-01-01":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"nyd_{mk}", day))
        elif "2026-01-05" <= day <= "2026-01-16" and wd(day) not in ("Saturday", "Sunday"):
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"wk_{mk}", day))
    spec = [["val", "nyd_da", "nyd_da"], ["mean", "wk_da_mean", "wk_da"], ["pct", "nyd_vs_wk_da_pct", "nyd_da", "wk_da_mean"], ["count", "wk_days", "wk_da"],
            ["val", "nyd_rt", "nyd_rt"], ["mean", "wk_rt_mean", "wk_rt"], ["pct", "nyd_vs_wk_rt_pct", "nyd_rt", "wk_rt_mean"]]
    f = answer("q63", "In Texas, was power on New Year's Day 2026 cheaper or dearer than on an ordinary January day?", "", spec, rows, [T],
               "ERCOT's hub average (HB_HUBAVG), the day's mean price, day-ahead and real-time, USD/MWh, ERCOT's own days. Ordinary days: the weekdays of 5 to 16 January 2026, before the late-January cold. Wholesale, not a household's price.")
    A["q63"]["sentence"] = (f"Cheaper: on 1 January 2026 the day-ahead price at ERCOT's hub average was USD {f['nyd_da']:.2f}/MWh, {abs(f['nyd_vs_wk_da_pct']):.0f}% "
                            f"{'below' if f['nyd_vs_wk_da_pct'] < 0 else 'above'} the weekdays of 5 to 16 January (USD {f['wk_da_mean']:.2f}); real-time USD {f['nyd_rt']:.2f} against USD {f['wk_rt_mean']:.2f}.")

    rows = []
    for r in e[e.variable == "rt_hours_below_zero"].itertuples():
        day = r.ts_utc[:10]
        h = r.entity.split("_")[-1].lower()
        for y in ("2025", "2026"):
            if day.startswith(y) and day[5:] <= "12-13":
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{h}_{y}", day))
    spec = [["sum", "hubavg_2026_h", "hubavg_2026"], ["sum", "hubavg_2025_h", "hubavg_2025"], ["pct", "hubavg_pct", "hubavg_2026_h", "hubavg_2025_h"],
            ["sum", "west_2026_h", "west_2026"], ["sum", "west_2025_h", "west_2025"], ["pct", "west_pct", "west_2026_h", "west_2025_h"],
            ["count", "days_2026", "hubavg_2026"], ["count", "days_2025", "hubavg_2025"]]
    f = answer("q64", "How many hours in 2026 did Texas wholesale power cost less than nothing, against 2025?", "", spec, rows, [T],
               "ERCOT real-time prices, 15-minute intervals counted as quarter hours (ERW's method), 1 January to 13 December of each year, at the hub average (HB_HUBAVG) and at the West hub (HB_WEST), where the wind and the sun are. A price below zero is strict.")
    A["q64"]["sentence"] = (f"At ERCOT's hub average, {f['hubavg_2026_h']:,.0f} hours from 1 January to 13 December 2026, against {f['hubavg_2025_h']:,.0f} in the same days of 2025 ({f['hubavg_pct']:+.0f}%); "
                            f"at the West hub {f['west_2026_h']:,.0f} against {f['west_2025_h']:,.0f} ({f['west_pct']:+.0f}%).")

    refuse("q65", "And in California?",
           "Refused: CAISO's hourly hub prices are held only in iso_hub_prices_history, iso_rtm_hub_prices and iso_dam_hub_prices, whose verdict in docs/licenses.md is unsettled, not public; caiso_dam_alert_day_hub_prices is public but holds the alert days only.",
           ["iso_hub_prices_history", "iso_rtm_hub_prices", "iso_dam_hub_prices", "caiso_dam_alert_day_hub_prices"])

    rows = []
    for v in ("rt_max", "da_max"):
        for r in hub[hub.variable == v].itertuples():
            day = r.ts_utc[:10]
            for y in ("2025", "2026"):
                if day.startswith(y):
                    rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{v[:2]}_{y}", day))
    spec = [["max", "rt_2026_max", "rt_2026"], ["argmax", "rt_2026_day", "rt_2026"], ["max", "rt_2025_max", "rt_2025"], ["argmax", "rt_2025_day", "rt_2025"],
            ["max", "da_2026_max", "da_2026"], ["argmax", "da_2026_day", "da_2026"], ["max", "da_2025_max", "da_2025"], ["argmax", "da_2025_day", "da_2025"]]
    f = answer("q78", "What was Texas's single dearest hour of power in 2026, and what was going on?", "", spec, rows, [T],
               "ERCOT's hub average (HB_HUBAVG): the day's highest real-time 15-minute price and highest day-ahead hourly price, USD/MWh, 2026 to 13 December (real-time) and 14 December (day-ahead). What was going on is not in this table; the day's demand is given from EIA-930 where it is held.")
    A["q78"]["sentence"] = (f"The dearest real-time quarter hour of 2026 at ERCOT's hub average came on {B.dayname(f['rt_2026_day'])}: USD {f['rt_2026_max']:,.0f}/MWh "
                            f"(2025: USD {f['rt_2025_max']:,.0f}, {B.dayname(f['rt_2025_day'])}). The dearest day-ahead hour: USD {f['da_2026_max']:,.0f} on {B.dayname(f['da_2026_day'])}.")

    # ================= I. The household's winter
    rp = read("eia_retail_electricity_prices", usecols=["entity", "variable", "ts_utc", "value"])
    rp = rp[rp.entity.str.endswith(":RES")]
    sl = read("eia_retail_sales_monthly", usecols=["entity", "variable", "ts_utc", "value"])
    sl = sl[sl.entity.str.endswith(":RES")]
    P = rp.assign(st=rp.entity.str.split(":").str[2]).pivot(index="ts_utc", columns="st", values="value")
    S = sl[sl.variable == "retail_sales"].assign(st=lambda x: x.entity.str.split(":").str[2]).pivot(index="ts_utc", columns="st", values="value")
    C = sl[sl.variable == "customers"].assign(st=lambda x: x.entity.str.split(":").str[2]).pivot(index="ts_utc", columns="st", values="value")
    m26 = [f"2026-{m:02d}-01T00:00:00Z" for m in range(1, 10)]
    m25 = [f"2025-{m:02d}-01T00:00:00Z" for m in range(1, 13)]
    STATES = sorted(s for s in S.columns if len(s) == 2 and s not in ("US", "PR"))
    ok = [s for s in STATES if all(t in S.index and pd.notna(S.loc[t, s]) and pd.notna(C.loc[t, s]) for t in m26)]

    rows = []; spec = []
    for s in ok + ["US"]:
        for t in m26:
            rows.append(row("eia_retail_sales_monthly", f"eia:retail_sales:{s}:RES", "retail_sales", t, S.loc[t, s], f"{s}_mwh", s))
            rows.append(row("eia_retail_sales_monthly", f"eia:customers:{s}:RES", "customers", t, C.loc[t, s], f"{s}_cust", s))
        spec += [["sum", f"{s}_mwh", f"{s}_mwh"], ["mean", f"{s}_cust", f"{s}_cust"], ["ratio", f"{s}_mwh_per_home", f"{s}_mwh", f"{s}_cust"]]
    f = answer("q66", "Which state's homes use the most electricity each, and which the least?", "", spec, rows, ["eia_retail_sales_monthly"],
               "Electricity sold to homes, January to September 2026, over the average number of household accounts in those months: MWh a home in nine months. The states and DC with all nine months ("
               + ", ".join(x for x in STATES if x not in ok) + " lack a month of sales or accounts and are left out); an account is not always one home.")
    per = {s: f[f"{s}_mwh_per_home"] for s in ok}
    hi = sorted(per, key=lambda s: -per[s]); A["q66"]["figures"].update({"most": hi[0], "second": hi[1], "least": hi[-1], "second_least": hi[-2], "n_states": len(ok)})
    A["q66"]["sentence"] = (f"January to September 2026, a home in {hi[0]} used {per[hi[0]]:.1f} MWh and in {hi[1]} {per[hi[1]]:.1f}; in {hi[-1]} {per[hi[-1]]:.1f} and in {hi[-2]} {per[hi[-2]]:.1f}. "
                            f"The US home used {f['US_mwh_per_home']:.1f} MWh.")

    rows = []; spec = []
    for s in ok + ["US"]:
        for t, role in (("2026-09-01T00:00:00Z", f"{s}_c26"), ("2025-09-01T00:00:00Z", f"{s}_c25")):
            rows.append(row("eia_retail_sales_monthly", f"eia:customers:{s}:RES", "customers", t, C.loc[t, s], role, s))
        spec += [["val", f"{s}_c26", f"{s}_c26"], ["val", f"{s}_c25", f"{s}_c25"], ["pct", f"{s}_growth_pct", f"{s}_c26", f"{s}_c25"], ["diff", f"{s}_added", f"{s}_c26", f"{s}_c25"]]
    f = answer("q67", "Did the number of homes buying electricity grow this year, and where fastest?", "", spec, rows, ["eia_retail_sales_monthly"],
               "Household (residential) accounts, September 2026 against September 2025. An account is not always one home, and a utility's recount can move a state's figure.")
    g = {s: f[f"{s}_growth_pct"] for s in ok}; add = {s: f[f"{s}_added"] for s in ok}
    gs = sorted(g, key=lambda s: -g[s]); ad = sorted(add, key=lambda s: -add[s])
    fell = sorted(add, key=lambda s: add[s])
    A["q67"]["figures"].update({"fastest": gs[0], "second_fastest": gs[1], "third_fastest": gs[2], "most_added": ad[0], "second_most_added": ad[1], "n_fell": sum(1 for s in ok if g[s] < 0),
                                "states_sum_added": sum(add.values()), "most_lost": fell[0]})
    A["q67"]["sentence"] = (f"EIA's monthly count cannot say it: the US figure fell {-f['US_added']:,.0f} ({f['US_growth_pct']:+.2f}%) from September 2025 to September 2026, while the states' own figures add up to {sum(add.values()):+,.0f}; "
                            f"{sum(1 for s in ok if g[s] < 0)} states fell, {fell[0]} by {-add[fell[0]]:,.0f}. Where accounts rose most: {ad[0]} ({add[ad[0]]:+,.0f}) and {ad[1]} ({add[ad[1]]:+,.0f}); fastest {gs[0]} ({g[gs[0]]:+.1f}%).")

    gp = read("eia_gas_prices_state_monthly", usecols=["entity", "variable", "ts_utc", "value"])
    gc = read("eia_gas_consumption_state_monthly", usecols=["entity", "variable", "ts_utc", "value"])
    pr = gp[gp.entity == "eia_gas_price:PRS:NUS"].set_index("ts_utc").value
    cr = gc[gc.entity == "eia_gas_consumption:VRS:NUS"].set_index("ts_utc").value
    last = min(pr.index.max(), cr.index.max())
    mm = int(last[5:7])
    rows = []
    # every year the table holds whole for these months (round Y4: is 2026 the dearest?), 2025 and 2026 first as before
    yrs = [str(y) for y in range(int(pr.index.min()[:4]), 2027) if all(f"{y}-{m:02d}-01T00:00:00Z" in pr.index and f"{y}-{m:02d}-01T00:00:00Z" in cr.index for m in range(1, mm + 1))]
    for y in ["2025", "2026"] + [x for x in yrs if x not in ("2025", "2026")]:
        for m in range(1, mm + 1):
            t = f"{y}-{m:02d}-01T00:00:00Z"
            rows.append(row("eia_gas_prices_state_monthly x eia_gas_consumption_state_monthly", "NUS", "price_residential x consumption_residential (USD thousand)", t, pr[t] * cr[t], f"usd{y[2:]}", t[:7]))
            rows.append(row("eia_gas_consumption_state_monthly", "eia_gas_consumption:VRS:NUS", "consumption_residential", t, cr[t], f"mmcf{y[2:]}", t[:7]))
    spec = [["sum", "usd26", "usd26"], ["sum", "mmcf26", "mmcf26"], ["sum", "usd25", "usd25"], ["sum", "mmcf25", "mmcf25"],
            ["ratio", "price26_usd_mcf", "usd26", "mmcf26"], ["ratio", "price25_usd_mcf", "usd25", "mmcf25"], ["pct", "price_pct", "price26_usd_mcf", "price25_usd_mcf"]]
    for y in yrs:
        if y not in ("2025", "2026"):
            spec += [["sum", f"usd{y[2:]}", f"usd{y[2:]}"], ["sum", f"mmcf{y[2:]}", f"mmcf{y[2:]}"], ["ratio", f"price{y[2:]}_usd_mcf", f"usd{y[2:]}", f"mmcf{y[2:]}"]]
    f = answer("q68", "What did a home pay for natural gas this year against last?", "", spec, rows, ["eia_gas_prices_state_monthly", "eia_gas_consumption_state_monthly"],
               f"The US residential price of natural gas, USD per thousand cubic feet, January to {B.MONTHS[mm - 1] if hasattr(B, 'MONTHS') else mm} of each year, weighted by what homes burned each month. The price includes delivery. Dollars of each year.")
    A["q68"]["figures"]["last_month"] = last[:7]
    py = {y: f[f"price{y[2:]}_usd_mcf"] for y in yrs}
    ry = sorted(py, key=lambda y: -py[y])
    A["q68"]["figures"].update({"first_year": yrs[0], "n_years": len(yrs), "rank_2026": ry.index("2026") + 1, "second_year": ry[1], "second_usd_mcf": py[ry[1]],
                                "months_2026_above_2025": int(sum(1 for m in range(1, mm + 1) if pr[f"2026-{m:02d}-01T00:00:00Z"] > pr[f"2025-{m:02d}-01T00:00:00Z"]))})
    A["q68"]["sentence"] = (f"USD {f['price26_usd_mcf']:.2f} per thousand cubic feet from January to {pd.Timestamp(last):%B} 2026, against USD {f['price25_usd_mcf']:.2f} in the same months of 2025 ({f['price_pct']:+.1f}%), "
                            f"weighted by what homes burned; the highest of the {len(yrs)} years from {yrs[0]} (next {ry[1]}, USD {py[ry[1]]:.2f}), in dollars of each year.")

    rows = []
    for t in sorted(cr.index):
        if t[:7] in ("2026-01", "2025-07", "2026-07", "2025-01"):
            rows.append(row("eia_gas_consumption_state_monthly", "eia_gas_consumption:VRS:NUS", "consumption_residential", t, cr[t], "m" + t[:7].replace("-", ""), t[:7]))
    spec = [["val", "jan26", "m202601"], ["val", "jul26", "m202607"], ["ratio", "jan_over_jul26", "jan26", "jul26"],
            ["val", "jan25", "m202501"], ["val", "jul25", "m202507"], ["ratio", "jan_over_jul25", "jan25", "jul25"]]
    f = answer("q69", "How much more natural gas do homes burn in January than in July?", "", spec, rows, ["eia_gas_consumption_state_monthly"],
               "US residential natural gas consumption, million cubic feet a month. July is cooking, water heating and little else.")
    A["q69"]["sentence"] = (f"About {f['jan_over_jul26']:.1f} times as much: {f['jan26']/1e3:,.0f} billion cubic feet in January 2026 against {f['jul26']/1e3:,.0f} in July 2026 "
                            f"(2025: {f['jan_over_jul25']:.1f} times).")

    rows = []; spec = []
    # every state and DC with all twelve months of 2025 (round Y4: the 2026 filter of q66 had left out CO and NM, whose 2025 is whole)
    ok25 = [x for x in STATES if x in P.columns and all(t in P.index and pd.notna(P.loc[t, x]) and pd.notna(S.loc[t, x]) and pd.notna(C.loc[t, x]) for t in m25)]
    for s in ok25 + ["US"]:
        for t in m25:
            b = P.loc[t, s] * S.loc[t, s] / C.loc[t, s]
            rows.append(row("eia_retail_electricity_prices x eia_retail_sales_monthly", s, "bill (USD a home: price x sales / customers)", t, b, f"{s}_bill", t[:7]))
            sea = "sum" if t[5:7] in ("06", "07", "08", "09") else "win" if t[5:7] in ("01", "02", "12") else None
            if sea:   # the same bill again, by season, for the map's measure (round Y4)
                rows.append(row("eia_retail_electricity_prices x eia_retail_sales_monthly", s, "bill (USD a home: price x sales / customers)", t, b, f"{s}_{sea}", t[:7]))
        spec += [["argmax", f"{s}_peak_month", f"{s}_bill"], ["max", f"{s}_peak_usd", f"{s}_bill"], ["argmin", f"{s}_low_month", f"{s}_bill"], ["min", f"{s}_low_usd", f"{s}_bill"],
                 ["max", f"{s}_summer_max_usd", f"{s}_sum"], ["max", f"{s}_winter_max_usd", f"{s}_win"], ["pct", f"{s}_summer_over_winter_pct", f"{s}_summer_max_usd", f"{s}_winter_max_usd"]]
    f = answer("q70", "In which month of the year does a household's electricity bill peak, and is that the same in the North and the South?", "", spec, rows,
               ["eia_retail_electricity_prices", "eia_retail_sales_monthly"],
               "2025, the last whole year: each month's average home bill, EIA's price times the electricity homes bought, over the household accounts (as in q48). A month's sales follow meter readings, which lag the weather by up to a month.")
    sts = [k[:-11] for k in f if k.endswith("_peak_month") and not k.startswith("US") and k[:-11] != "DC"]
    win = [s for s in sts if f[f"{s}_peak_month"][5:7] in ("12", "01", "02")]
    summ = [s for s in sts if f[f"{s}_peak_month"][5:7] in ("06", "07", "08", "09")]
    oth = [s for s in sts if s not in win and s not in summ]
    A["q70"]["figures"].update({"n_states": len(sts), "n_winter_peak": len(win), "n_summer_peak": len(summ), "n_other_peak": len(oth), "winter_peak_states": ", ".join(sorted(win)),
                                "other_peak_states": ", ".join(f"{x} {f[x + '_peak_month']}" for x in sorted(oth))})
    A["q70"]["sentence"] = (f"The US bill peaked in {pd.Timestamp(f['US_peak_month'] + '-01'):%B} 2025 (USD {f['US_peak_usd']:.0f}) and was lowest in {pd.Timestamp(f['US_low_month'] + '-01'):%B} (USD {f['US_low_usd']:.0f}). "
                            f"Of the {len(sts)} states, {len(summ)} peaked in summer (June to September), {len(win)} in winter (December to February): " + ", ".join(sorted(win))
                            + "; " + "; ".join(f"{x} in {pd.Timestamp(f[x + '_peak_month'] + '-01'):%B}" for x in sorted(oth)) + f". DC peaked in {pd.Timestamp(f['DC_peak_month'] + '-01'):%B}.")

    # ================= J. The year's power system
    T = "state_generation_mix_monthly"
    mx = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    U = mx[mx.entity == "eia:US"]
    rows = []
    for r in U.itertuples():
        y, m = r.ts_utc[:4], int(r.ts_utc[5:7])
        if y in ("2025", "2026") and m <= 9:
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"all{y[2:]}", r.ts_utc[:7]))
            if r.variable == "net_generation_natural_gas_mwh":
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"gas{y[2:]}", r.ts_utc[:7]))
    spec = [["sum", "all26", "all26"], ["sum", "all25", "all25"], ["sum", "gas26", "gas26"], ["sum", "gas25", "gas25"],
            ["share", "gas26_pct", "gas26", "all26"], ["share", "gas25_pct", "gas25", "all25"], ["pct", "gas_mwh_pct", "gas26", "gas25"], ["pct", "all_mwh_pct", "all26", "all25"]]
    f = answer("q71", "What share of the country's electricity came from natural gas this year, against last?", "", spec, rows, [T],
               "US net generation, January to September of each year, every group the table holds in the total. Rooftop solar is not in it.")
    A["q71"]["sentence"] = (f"{f['gas26_pct']:.1f}% from January to September 2026, against {f['gas25_pct']:.1f}% in the same months of 2025: gas made {f['gas_mwh_pct']:.2f}% more, all generation {f['all_mwh_pct']:.2f}% more, so its share stood still.")

    rows = []; spec = []
    for y in ("2025", "2026"):
        for m in range(1, 10):
            t = f"{y}-{m:02d}-01T00:00:00Z"
            x = U[U.ts_utc == t]
            for r in x.itertuples():
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"all_{y}{m:02d}", t[:7]))
                if r.variable == "net_generation_coal_mwh":
                    rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"coal_{y}{m:02d}", t[:7]))
            spec += [["sum", f"all_{y}{m:02d}", f"all_{y}{m:02d}"], ["sum", f"coal_{y}{m:02d}", f"coal_{y}{m:02d}"], ["share", f"coal_share_{y}{m:02d}", f"coal_{y}{m:02d}", f"all_{y}{m:02d}"]]
    f = answer("q72", "Which month of 2026 had the most coal in the mix, and which the least?", "", spec, rows, [T],
               "US net generation, coal's share of all, each month January to September 2025 and 2026 (September 2026 is the newest month held).")
    sh26 = {m: f[f"coal_share_2026{m:02d}"] for m in range(1, 10)}; sh25 = {m: f[f"coal_share_2025{m:02d}"] for m in range(1, 10)}
    hi26 = max(sh26, key=sh26.get); lo26 = min(sh26, key=sh26.get); hi25 = max(sh25, key=sh25.get); lo25 = min(sh25, key=sh25.get)
    A["q72"]["figures"].update({"max_month_2026": f"2026-{hi26:02d}", "min_month_2026": f"2026-{lo26:02d}", "max_month_2025": f"2025-{hi25:02d}", "min_month_2025": f"2025-{lo25:02d}"})
    A["q72"]["sentence"] = (f"Most in {pd.Timestamp(2026, hi26, 1):%B} ({sh26[hi26]:.1f}%), least in {pd.Timestamp(2026, lo26, 1):%B} ({sh26[lo26]:.1f}%). "
                            f"In 2025: most in {pd.Timestamp(2025, hi25, 1):%B} ({sh25[hi25]:.1f}%), least in {pd.Timestamp(2025, lo25, 1):%B} ({sh25[lo25]:.1f}%).")

    rows = []
    for r in U[U.variable == "net_generation_nuclear_mwh"].itertuples():
        y, m = r.ts_utc[:4], int(r.ts_utc[5:7])
        if y in ("2024", "2025", "2026") and m <= 9:
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"nuc{y[2:]}", r.ts_utc[:7]))
    spec = [["sum", "nuc26", "nuc26"], ["sum", "nuc25", "nuc25"], ["sum", "nuc24", "nuc24"], ["pct", "nuc_pct", "nuc26", "nuc25"], ["pct", "nuc25_pct", "nuc25", "nuc24"]]
    f = answer("q73", "Did America's reactors make more or less electricity this year than last?", "", spec, rows, [T], "US nuclear net generation, January to September of each year.")
    A["q73"]["sentence"] = (f"{'More' if f['nuc_pct'] > 0 else 'Less'}: {f['nuc26']/1e6:.1f} million MWh from January to September 2026, {f['nuc_pct']:+.1f}% on the same months of 2025 (2025 on 2024: {f['nuc25_pct']:+.1f}%).")

    T = "eia860m_operating_generators"
    g = read(T, usecols=["entity_id", "name", "state", "technology_group", "technology", "capacity_mw", "energy_capacity_mwh", "operating_year", "operating_month", "plant_id", "vintage"])
    vint = g.vintage.max()
    n = g[g.operating_year.isin([2025, 2026]) & (g.operating_month <= 10)].copy()
    n["ym"] = n.operating_year.astype(int).astype(str) + "-" + n.operating_month.astype(int).map("{:02d}".format)

    def grow(x, role):
        return [row(T, r.entity_id, "capacity_mw (nameplate)", r.ym + "-01T00:00:00Z", r.capacity_mw, role, f"{r.state} {r.name}") for r in x.itertuples()]
    rows = grow(n[(n.technology_group == "solar") & (n.operating_year == 2026)], "sol26") + grow(n[(n.technology_group == "solar") & (n.operating_year == 2025)], "sol25")
    spec = [["sum", "sol26_mw", "sol26"], ["sum", "sol25_mw", "sol25"], ["pct", "sol_pct", "sol26_mw", "sol25_mw"], ["count", "sol26_units", "sol26"], ["count", "sol25_units", "sol25"]]
    f = answer("q74", "How much new solar was switched on in 2026, against 2025?", "", spec, rows, [T],
               f"EIA-860M, the generators operating in its {vint} edition, by the month each began: January to October of each year, nameplate MW. Utility-scale only (1 MW and up); rooftop panels are not in it. A unit switched on and retired since is not counted.")
    A["q74"]["sentence"] = (f"{f['sol26_mw']/1e3:.1f} GW from January to October 2026, against {f['sol25_mw']/1e3:.1f} GW in the same months of 2025 ({f['sol_pct']:+.0f}%).")

    b = n[(n.technology_group == "storage") & (n.operating_year == 2026)]
    sts = sorted(b.state.unique())
    rows = []; spec = [["sum", "us_mw", "all"]]
    for r in b.itertuples():
        rows.append(row(T, r.entity_id, "capacity_mw (nameplate)", r.ym + "-01T00:00:00Z", r.capacity_mw, f"{r.state}_mw", f"{r.state} {r.name}"))
        rows.append(row(T, r.entity_id, "capacity_mw (nameplate)", r.ym + "-01T00:00:00Z", r.capacity_mw, "all", f"{r.state} {r.name}"))
        if pd.notna(r.energy_capacity_mwh):
            rows.append(row(T, r.entity_id, "energy_capacity_mwh", r.ym + "-01T00:00:00Z", r.energy_capacity_mwh, f"{r.state}_mwh", f"{r.state} {r.name}"))
    for s in sts:
        spec += [["sum", f"{s}_mw", f"{s}_mw"], ["share", f"{s}_share_pct", f"{s}_mw", "us_mw"]]
        if (b[b.state == s].energy_capacity_mwh.notna()).any():
            spec += [["sum", f"{s}_mwh", f"{s}_mwh"]]
    f = answer("q75", "Which state switched on the most new batteries in 2026?", "", spec, rows, [T],
               f"EIA-860M ({vint} edition), battery storage units that began operating January to October 2026, nameplate MW, and stored energy (MWh) where EIA gives it.")
    rk = sorted(sts, key=lambda s: -f[f"{s}_mw"])
    A["q75"]["figures"].update({"first": rk[0], "second": rk[1], "third": rk[2]})
    A["q75"]["sentence"] = (f"{rk[0]}: {f[rk[0] + '_mw']/1e3:.1f} GW of the {f['us_mw']/1e3:.1f} GW switched on from January to October 2026 ({f[rk[0] + '_share_pct']:.0f}%), then {rk[1]} ({f[rk[1] + '_mw']/1e3:.1f} GW) and {rk[2]} ({f[rk[2] + '_mw']/1e3:.1f} GW).")

    a6 = n[n.operating_year == 2026]
    pop = read("census_county_population", usecols=["entity", "variable", "ts_utc", "value", "geo"])
    pop = pop[(pop.variable == "population_estimate") & (pop.ts_utc == pop[pop.variable == "population_estimate"].ts_utc.max())]
    rows = [row(T, r.entity_id, "capacity_mw (nameplate)", r.ym + "-01T00:00:00Z", r.capacity_mw, "tx" if r.state == "TX" else "other", f"{r.state} {r.name}") for r in a6.itertuples()]
    rows += [row("census_county_population", r.entity, r.variable, r.ts_utc, r.value, "pop_tx" if r.geo == "US-TX" else "pop_other", r.geo) for r in pop.itertuples() if r.geo != "US-PR"]
    spec = [["sum", "tx_mw", "tx"], ["sum", "other_mw", "other"], ["sum", "pop_tx", "pop_tx"], ["sum", "pop_other", "pop_other"]]
    f = answer("q76", "What share of all the new generating capacity switched on in 2026 was in Texas?", "", spec, rows, [T, "census_county_population"],
               f"EIA-860M ({vint} edition), every generator that began operating January to October 2026, nameplate MW, batteries included. Population: the Census county estimates for 1 July {pop.ts_utc.max()[:4]}, the 50 states and DC.")
    sh = f["tx_mw"] / (f["tx_mw"] + f["other_mw"]) * 100; ps = f["pop_tx"] / (f["pop_tx"] + f["pop_other"]) * 100
    A["q76"]["figures"].update({"tx_share_pct": sh, "tx_pop_share_pct": ps, "all_mw": f["tx_mw"] + f["other_mw"]})
    A["q76"]["sentence"] = (f"{sh:.0f}%: {f['tx_mw']/1e3:.1f} GW of the {(f['tx_mw'] + f['other_mw'])/1e3:.1f} GW switched on from January to October 2026, in a state with {ps:.0f}% of the country's people.")

    gg = n[n.technology_group == "natural_gas"]
    rows = []
    for r in gg.itertuples():
        rows.append(row(T, r.entity_id, "capacity_mw (nameplate)", r.ym + "-01T00:00:00Z", r.capacity_mw, f"gas{str(r.operating_year)[2:]}", f"{r.state} {r.name}"))
    by_plant = gg[gg.operating_year == 2026].groupby(["plant_id", "name", "state"]).capacity_mw.sum().sort_values(ascending=False)
    top = by_plant.index[0]
    for r in gg[(gg.operating_year == 2026) & (gg.plant_id == top[0])].itertuples():
        rows.append(row(T, r.entity_id, "capacity_mw (nameplate)", r.ym + "-01T00:00:00Z", r.capacity_mw, "top_plant", f"{r.state} {r.name}"))
    spec = [["count", "gas26_units", "gas26"], ["sum", "gas26_mw", "gas26"], ["count", "gas25_units", "gas25"], ["sum", "gas25_mw", "gas25"], ["sum", "top_plant_mw", "top_plant"], ["count", "top_plant_units", "top_plant"]]
    f = answer("q77", "How many new gas plants were switched on in 2026, and how large was the largest?", "", spec, rows, [T],
               f"EIA-860M ({vint} edition), natural gas generators that began operating January to October of each year, nameplate MW. A plant can have several generators; the largest plant is the one whose 2026 generators add up to most.")
    np26 = gg[gg.operating_year == 2026].plant_id.nunique(); np25 = gg[gg.operating_year == 2025].plant_id.nunique()
    A["q77"]["figures"].update({"gas26_plants": np26, "gas25_plants": np25, "top_plant": f"{top[1]} ({top[2]})"})
    A["q77"]["sentence"] = (f"{int(f['gas26_units'])} gas generators at {np26} plants, {f['gas26_mw']/1e3:.1f} GW, from January to October 2026 (2025: {int(f['gas25_units'])} at {np25} plants, {f['gas25_mw']/1e3:.1f} GW). "
                            f"The largest: {top[1]}, {top[2]}, {f['top_plant_mw']:,.0f} MW in {int(f['top_plant_units'])} units.")

    # ---------------- Q79: Texas wind share by Central day (EIA-930, region TEX)
    T = "eia930_region_fuel_hourly"
    rf = pd.read_pickle(os.path.join(B.HERE, "..", "..", "..", "..", "runs", "c920", "cache", "eia930_region_fuel_hourly.pkl")) if os.path.exists(os.path.join(B.HERE, "..", "..", "..", "..", "runs", "c920", "cache", "eia930_region_fuel_hourly.pkl")) else None
    if rf is None:
        parts = [ch[ch.ts_utc >= "2025-01-01"] for ch in read(T, usecols=["entity", "variable", "ts_utc", "value"], chunks=True)]
        rf = pd.concat(parts)
    tx = rf[(rf.entity == "eia930:TEX") & (rf.ts_utc >= "2025-01-01T06:00:00Z") & (rf.ts_utc < "2026-12-14T06:00:00Z")].copy()
    tx["day"] = pd.to_datetime(tx.ts_utc, utc=True).dt.tz_convert(CT).dt.strftime("%Y-%m-%d")
    pv = tx.pivot_table(index=["day", "ts_utc"], columns="variable", values="value", aggfunc="sum")
    full = pv.dropna().groupby("day").size(); okd = set(full[full >= 23].index)
    tx = tx[tx.day.isin(okd)]
    tx = tx[~((tx.variable == "net_generation_storage_mw") & (tx.value < 0))]  # batteries charging are not output
    al = tx.groupby("day").value.sum(); wi = tx[tx.variable == "net_generation_wind_mw"].groupby("day").value.sum()
    sh = (wi / al * 100)
    s26 = sh[sh.index.str.startswith("2026")]; s25 = sh[sh.index.str.startswith("2025")]
    b26, b25, lo26 = s26.idxmax(), s25.idxmax(), s26.idxmin()
    rows = []
    for dd in sh.index:
        y = dd[2:4]
        rows.append(row(T, "eia930:TEX", "net_generation_wind_mw (sum of the day's hours, MWh)", dd + "T06:00:00Z", wi[dd], f"wind{y}", dd))
        rows.append(row(T, "eia930:TEX", "net_generation, every fuel (sum of the day's hours, MWh; batteries only when giving power)", dd + "T06:00:00Z", al[dd], f"all{y}", dd))
        for tag, day in (("best26", b26), ("best25", b25), ("low26", lo26)):
            if dd == day:
                rows.append(row(T, "eia930:TEX", "net_generation_wind_mw (sum of the day's hours, MWh)", dd + "T06:00:00Z", wi[dd], f"{tag}_w", dd))
                rows.append(row(T, "eia930:TEX", "net_generation, every fuel (sum of the day's hours, MWh)", dd + "T06:00:00Z", al[dd], f"{tag}_a", dd))
    spec = [["sum", "wind26", "wind26"], ["sum", "all26", "all26"], ["share", "year_2026_pct", "wind26", "all26"], ["count", "days_2026", "wind26"],
            ["sum", "wind25", "wind25"], ["sum", "all25", "all25"], ["share", "year_2025_pct", "wind25", "all25"], ["count", "days_2025", "wind25"]]
    for tag in ("best26", "best25", "low26"):
        spec += [["val", f"{tag}_w", f"{tag}_w"], ["val", f"{tag}_a", f"{tag}_a"], ["share", f"{tag}_pct", f"{tag}_w", f"{tag}_a"]]
    f = answer("q79", "On which day of 2026 did wind supply the biggest share of Texas's power?", "", spec, rows, [T],
               "EIA-930, the Texas region (ERCOT), net generation by fuel, each Central-time day with 23 or more whole hours, 1 January 2025 to 13 December 2026; a row is the sum of the day's hours. Batteries count only when they give power. A share of generation, not of demand. The best and least days are found over every day's share; route 2 finds them again from the table.")
    A["q79"]["figures"].update({"best_2026_day": b26, "best_2025_day": b25, "low_2026_day": lo26})
    A["q79"]["sentence"] = (f"{B.dayname(b26)}: wind made {f['best26_pct']:.0f}% of Texas's power that day, against {f['year_2026_pct']:.0f}% over 2026 to 13 December "
                            f"(2025's best day: {B.dayname(b25)}, {f['best25_pct']:.0f}%). The least windy day of 2026, {B.dayname(lo26)}: {f['low26_pct']:.1f}%.")

    # ---------------- Q80: California's cleanest hour (CAISO's own fuel mix)
    parts = []
    for t in ("caiso_fuel_supply_history", "caiso_fuel_supply"):
        x = read(t, usecols=["entity", "variable", "ts_utc", "value"])
        parts.append(x[(x.ts_utc >= "2025-01-01T08:00:00Z") & (x.ts_utc < "2026-12-14T08:00:00Z")].assign(table=t))
    cf = pd.concat(parts).drop_duplicates(["variable", "ts_utc"], keep="last")
    pv = cf.pivot(index="ts_utc", columns="variable", values="value").dropna()
    CLEAN = ["solar_mw", "wind_mw", "geothermal_mw", "large_hydro_mw", "small_hydro_mw", "nuclear_mw"]
    INAREA = [c for c in pv.columns if c not in ("imports_mw", "batteries_mw")]
    pv["clean"] = pv[CLEAN].sum(axis=1); pv["gen"] = pv[INAREA].sum(axis=1); pv["use"] = pv[[c for c in pv.columns if c.endswith("_mw")]].sum(axis=1)
    pv["gshare"] = pv.clean / pv.gen * 100
    # "at least as much": clean >= use, with a millionth of a MW for the order of float additions (15 May 2026 00:00 UTC ties exactly)
    pv["ushare"] = (pv.clean - pv.use >= -1e-6).map({True: 100.0, False: 0.0})
    pv["pt"] = pd.to_datetime(pv.index, utc=True).tz_convert("America/Los_Angeles")
    tab = dict(zip(cf.ts_utc, cf.table))
    rows = []; spec = []
    for y in ("2025", "2026"):
        x = pv[pv.pt.dt.year == int(y)]
        best = x.gshare.idxmax()
        lab = f"{pv.loc[best, 'pt']:%Y-%m-%d %H:00} Pacific"
        for v in INAREA:
            rows.append(row(tab[best], "caiso:ISO", v, best, pv.loc[best, v], f"gen_{y}", lab))
            if v in CLEAN:
                rows.append(row(tab[best], "caiso:ISO", v, best, pv.loc[best, v], f"clean_{y}", lab))
        spec += [["sum", f"clean_{y}_mw", f"clean_{y}"], ["sum", f"gen_{y}_mw", f"gen_{y}"], ["share", f"share_{y}_pct", f"clean_{y}_mw", f"gen_{y}_mw"]]
    f = answer("q80", "What was the cleanest hour on California's grid in 2026, and how close did it come to all its power from sources that give off no CO2?", "", spec, rows,
               ["caiso_fuel_supply_history", "caiso_fuel_supply"],
               "CAISO's own hourly fuel mix (Today's Outlook), Pacific time, 2025 and 2026 to 13 December. No-CO2 sources: solar, wind, geothermal, large and small hydro, nuclear. The cleanest hour is the one with the highest share of the power made inside CAISO (imports and batteries left out: the source of imports is not given). A second measure counts the hours in which those sources alone made at least as much as CAISO's customers used (the sum of CAISO's mix, imports in and batteries charging out); the surplus went to charging batteries or out of the area. Biomass and biogas are not in the clean group.")
    x26 = pv[pv.pt.dt.year == 2026]; x25 = pv[pv.pt.dt.year == 2025]
    A["q80"]["figures"].update({"best_2026_hour": f"{x26.gshare.idxmax()}", "best_2025_hour": f"{x25.gshare.idxmax()}", "hours_2026": int(len(x26)), "hours_2025": int(len(x25)),
                                "hours_2026_clean_covers_use": int((x26.ushare >= 100).sum()), "hours_2025_clean_covers_use": int((x25.ushare >= 100).sum()),
                                "days_2026_clean_covers_use": int(x26[x26.ushare >= 100].pt.dt.date.nunique()), "days_2025_clean_covers_use": int(x25[x25.ushare >= 100].pt.dt.date.nunique())})
    bt = x26.pt[x26.gshare.idxmax()]
    A["q80"]["sentence"] = (f"At {bt:%H:00} on {bt.day} {bt:%B} 2026 (Pacific), {f['share_2026_pct']:.1f}% of the power made inside CAISO came from sources that give off no CO2 (2025's cleanest hour: {f['share_2025_pct']:.1f}%). "
                            f"In {int((x26.ushare >= 100).sum()):,} hours of 2026, on {int(x26[x26.ushare >= 100].pt.dt.date.nunique())} days, those sources alone made as much as CAISO's customers used (2025: {int((x25.ushare >= 100).sum()):,} hours).")

    write_all()


def write_all():
    meta = {}
    for qid in sorted(k for k in A if "q61" <= k <= "q80"):
        a = A[qid]
        for t in a["tables"]:
            if t not in meta:
                meta[t] = B.header(t) if os.path.exists(f"{B.OUT}/{t}.csv") else []
        if a["status"] == "refused":
            continue
        lines = [f"# Chain 920, question {qid}: {a['question']}",
                 "# Rows read by docs/state/c920/answers/build_f.py from the ERW tables below (data machine's warehouse/output, read-only, 15 December 2026)."]
        for t in a["tables"]:
            for hh in meta[t][:3]:
                lines.append(f"# {t}: {hh[2:]}")
        import csv as _csv, io
        buf = io.StringIO()
        w = _csv.DictWriter(buf, fieldnames=["table", "entity", "variable", "ts_utc", "value", "role", "label"], lineterminator="\n")
        w.writeheader()
        for r in CSVROWS[qid]:
            w.writerow({kk: (repr(float(r[kk])) if kk == "value" else r[kk]) for kk in w.fieldnames})
        with open(os.path.join(HERE, f"{qid}.csv"), "w", encoding="utf-8", newline="") as fh:
            fh.write("\n".join(lines) + "\n" + buf.getvalue())
        exp = {kk: (v if isinstance(v, str) else float(v)) for kk, v in B.compute(B.read_back(qid), a["spec"]).items()}
        for kk, v in exp.items():
            v0 = a["figures"][kk]
            assert (v == v0) if isinstance(v, str) else abs(v - float(v0)) <= 1e-6 * max(1, abs(v)), (qid, kk, v, v0)
        with open(os.path.join(HERE, f"{qid}.py"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(B.PY_TEMPLATE.format(qid=qid, question=a["question"], spec=json.dumps(a["spec"]), expected=json.dumps(exp, ensure_ascii=False), compute_body=B.compute_source()))
        with open(os.path.join(HERE, f"{qid}.do"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(B.do_file(qid, a["question"], a["spec"], exp, len(lines)))
    out = {"built": pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%dT%H:%M:%SZ"), "tables": meta,
           "answers": [A[k] for k in sorted(A) if "q61" <= k <= "q80"]}
    with open(os.path.join(HERE, "answersF.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in sorted(A):
        if "q61" <= k <= "q80":
            print(k, A[k]["status"], "|", A[k]["sentence"])


if __name__ == "__main__":
    main()
