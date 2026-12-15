"""Chain 920, Part E, route 1: answer the twenty questions of questions_20.md (q41 to q60) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q41.csv to q60.csv,
their .py and .do files, and answers20.json beside this file. Reads warehouse/output read-only.
Usage: python build20.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS


def row(table, entity, variable, ts, value, role, label=""):
    return {"table": table, "entity": entity, "variable": variable, "ts_utc": ts, "value": float(value), "role": role, "label": str(label)}


def daily_us48():
    d = read("eia930_daily_demand", usecols=["entity", "variable", "ts_utc", "value"])
    us = d[(d.entity == "eia930:US48") & (d.variable == "demand_mwh")].copy()
    return us.set_index("ts_utc").value.sort_index()


def ba_hourly():
    parts = []
    for ch in read("eia930_ba_demand_hourly", usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        parts.append(ch[(ch.variable == "demand_mw") & (ch.ts_utc >= "2025-06-01")][["entity", "ts_utc", "value"]])
    return pd.concat(parts)


BA_NAMES = {"CPLE": "Duke Energy Progress East (the eastern Carolinas)", "BPAT": "the Bonneville Power Administration (the Northwest)",
            "FPC": "Duke Energy Florida", "SC": "Santee Cooper (South Carolina)", "PSCO": "Public Service Company of Colorado",
            "JEA": "JEA (Jacksonville)", "PSEI": "Puget Sound Energy", "SCL": "Seattle City Light", "AECI": "Associated Electric Cooperative (Missouri)"}


def main():
    T = "eia930_daily_demand"
    us = daily_us48()

    # ---------------- Q41
    q = "When this winter's first hard cold came, how much more electricity did the country use than on a mild autumn day?"
    rows = [row(T, "eia930:US48", "demand_mwh", "2026-01-27T00:00:00Z", us["2026-01-27T00:00:00Z"], "cold", "2026-01-27"),
            row(T, "eia930:US48", "demand_mwh", "2026-07-02T00:00:00Z", us["2026-07-02T00:00:00Z"], "summer", "2026-07-02")]
    for t in us.index:
        if t.startswith("2025-10"):
            rows.append(row(T, "eia930:US48", "demand_mwh", t, us[t], "oct25", t[:10]))
        if "2026-11-01" <= t[:10] <= "2026-12-13":
            rows.append(row(T, "eia930:US48", "demand_mwh", t, us[t], "w26", t[:10]))
        if "2025-11-01" <= t[:10] <= "2025-12-13":
            rows.append(row(T, "eia930:US48", "demand_mwh", t, us[t], "w25", t[:10]))
        if "2025-12-01" <= t[:10] <= "2026-02-28":
            rows.append(row(T, "eia930:US48", "demand_mwh", t, us[t], "winter2526", t[:10]))
    spec = [["val", "cold_mwh", "cold"], ["val", "summer_peak_day_mwh", "summer"], ["mean", "oct25_mean_mwh", "oct25"],
            ["max", "winter2526_max_mwh", "winter2526"], ["argmax", "winter2526_max_day", "winter2526"],
            ["pct", "cold_vs_oct_pct", "cold_mwh", "oct25_mean_mwh"], ["share", "cold_share_of_summer_pct", "cold_mwh", "summer_peak_day_mwh"],
            ["max", "w26_max_mwh", "w26"], ["argmax", "w26_max_day", "w26"], ["max", "w25_max_mwh", "w25"], ["argmax", "w25_max_day", "w25"],
            ["pct", "w26_vs_w25_max_pct", "w26_max_mwh", "w25_max_mwh"]]
    f = answer("q41", q, "", spec, rows, [T],
               "The premise fails for 2026: no hard cold had come by 13 December, so the answer uses last winter's coldest day. 'A mild autumn day' is the average day of October 2025. Days are EIA's Eastern days, faulty hours included as EIA sums them.")
    assert f["winter2526_max_day"] == "2026-01-27"
    A["q41"]["sentence"] = (f"Not yet this winter: the busiest day since 1 November 2026 was {B.dayname(f['w26_max_day'])} ({f['w26_max_mwh']/1e6:.2f} million MWh), "
                            f"{-f['w26_vs_w25_max_pct']:.0f}% below the busiest of the same weeks of 2025. Last winter's hardest cold, 27 January 2026, used {f['cold_mwh']/1e6:.2f} million MWh, "
                            f"{f['cold_vs_oct_pct']:.0f}% more than an average October day ({f['oct25_mean_mwh']/1e6:.2f} million) and {f['cold_share_of_summer_pct']:.0f}% of the summer's busiest day (2 July 2026).")

    # ---------------- Q42, Q43 (hourly, the 53 balancing authorities that report every hour)
    h = ba_hourly()
    h["t"] = pd.to_datetime(h.ts_utc, utc=True)
    g = h.groupby("ts_utc").agg(mw=("value", "sum"), n=("entity", "size")).reset_index()
    N = int(g.n.mode()[0])
    g = g[g.n == N].copy()
    g["et"] = pd.to_datetime(g.ts_utc, utc=True).dt.tz_convert("America/New_York")
    g["day"] = g.et.dt.strftime("%Y-%m-%d"); g["hr"] = g.et.dt.hour
    full = g.groupby("day").size(); okd = set(full[full >= 23].index)
    g = g[g.day.isin(okd)]
    pk = g.loc[g.groupby("day").mw.idxmax()]
    rows = []
    for r in pk.itertuples():
        if "2025-12-01" <= r.day <= "2026-02-28":
            role = "w_morning" if 5 <= r.hr <= 11 else ("w_evening" if 16 <= r.hr <= 23 else "w_other")
        elif "2026-06-01" <= r.day <= "2026-08-31":
            role = "s_5to6pm" if r.hr in (17, 18) else "s_other"
        else:
            continue
        rows.append(row("eia930_ba_demand_hourly", f"sum of {N} balancing authorities", "demand_mw (the day's busiest hour)", r.ts_utc, r.mw, role,
                        r.et.strftime("%Y-%m-%d %H:00 ET")))
    roles = {r["role"] for r in rows}
    spec = [["count", f"n_{x}", x] for x in sorted(roles)] + [["max", "w_morning_max_mw", "w_morning"], ["argmax", "w_morning_max_hour", "w_morning"],
                                                              ["max", "w_evening_max_mw", "w_evening"], ["argmax", "w_evening_max_hour", "w_evening"]]
    f = answer("q42", q := "On a winter day, is the busiest hour on the grid in the morning or in the evening?", "", spec, rows, ["eia930_ba_demand_hourly"],
               f"Winter is December 2025 to February 2026, summer June to August 2026, each day's busiest hour of the sum of the {N} balancing authorities that report every hour, in Eastern time (the West's clock is three hours behind). Days with a missing hour are left out.")
    nw = f.get("n_w_morning", 0) + f.get("n_w_evening", 0) + f.get("n_w_other", 0)
    ns = f.get("n_s_5to6pm", 0) + f.get("n_s_other", 0)
    A["q42"]["figures"].update({"n_winter_days": nw, "n_summer_days": ns})
    A["q42"]["sentence"] = (f"More often in the evening, but the biggest in the morning: on {f['n_w_morning']:.0f} of {nw} winter days the country's busiest hour began between 5 and 11 in the morning, Eastern time, and on {f['n_w_evening']:.0f} in the evening; "
                            f"the winter's busiest hour of all was at {f['w_morning_max_hour'][11:16]} on {f['w_morning_max_hour'][:10]} ({f['w_morning_max_mw']/1e3:.0f} GW). "
                            f"In summer it was at 5 or 6 pm on {f['n_s_5to6pm']:.0f} of {ns} days.")

    # Q43
    rows = []; spec = []; kept = []
    for e, x in h.groupby("entity"):
        x = x.sort_values("ts_utc").reset_index(drop=True)
        nb = (x.value.shift(1) + x.value.shift(-1)) / 2
        x = x[~(x.value > 1.2 * nb)]  # a lone hour more than 20% above both neighbours' mean is a reporting fault
        w = x[(x.ts_utc >= "2025-12-01") & (x.ts_utc < "2026-03-01")]; s = x[(x.ts_utc >= "2026-06-01") & (x.ts_utc < "2026-10-01")]
        if len(w) < 2000 or len(s) < 2800:
            continue
        ba = e.split(":")[1]; kept.append(ba)
        wi = w.value.idxmax(); si = s.value.idxmax()
        rows.append(row("eia930_ba_demand_hourly", e, "demand_mw", x.loc[wi, "ts_utc"], x.loc[wi, "value"], f"{ba}_w", ba))
        rows.append(row("eia930_ba_demand_hourly", e, "demand_mw", x.loc[si, "ts_utc"], x.loc[si, "value"], f"{ba}_s", ba))
        if ba == "CPLE":
            dd = x[(x.ts_utc >= "2025-06-01") & (x.ts_utc < "2026-10-01")].copy()
            dd["day"] = pd.to_datetime(dd.ts_utc, utc=True).dt.tz_convert("America/New_York").dt.strftime("%Y-%m-%d")
            for day, xs in dd.groupby("day"):
                j = xs.value.idxmax()
                rows.append(row("eia930_ba_demand_hourly", e, "demand_mw (the day's busiest hour, Eastern day)", xs.loc[j, "ts_utc"], xs.loc[j, "value"], "CPLE_daily", day))
        spec += [["val", f"{ba}_winter_max_mw", f"{ba}_w"], ["val", f"{ba}_summer_max_mw", f"{ba}_s"], ["pct", f"{ba}_winter_vs_summer_pct", f"{ba}_winter_max_mw", f"{ba}_summer_max_mw"]]
    f = answer("q43", "Is there a part of the country where a cold day now uses more electricity than the hottest summer day?", "", spec, rows, ["eia930_ba_demand_hourly"],
               "Each grid area (balancing authority) with nearly every hour held: its busiest hour of December 2025 to February 2026 against its busiest of June to September 2026. A lone hour more than 20% above the mean of the hours either side is left out as a reporting fault (Public Service Company of Colorado's 10,642 MW at 20:00 UTC on 13 February 2026, between hours near 5,100, was one); the busiest hours named were looked at beside their neighbours. The table does not say why an area peaks in winter.")
    over = sorted([b for b in kept if f[f"{b}_winter_vs_summer_pct"] > 0], key=lambda b: -f[f"{b}_winter_max_mw"])
    A["q43"]["figures"].update({"n_areas": len(kept), "n_winter_higher": len(over)})
    big = [b for b in over if b in BA_NAMES][:4]
    A["q43"]["sentence"] = (f"Yes, in {len(over)} of the {len(kept)} grid areas: last winter's busiest hour beat this summer's in " +
                            "; ".join(f"{BA_NAMES[b]} ({f[f'{b}_winter_max_mw']/1e3:.1f} GW against {f[f'{b}_summer_max_mw']/1e3:.1f} GW, {f[f'{b}_winter_vs_summer_pct']:+.0f}%)" for b in big) +
                            ", among others.")

    # ---------------- Q44 gas in storage
    s = read("eia_gas_storage_weekly", usecols=["entity", "variable", "ts_utc", "value"])
    s = s[s.entity == "eia:NW2_EPG0_SWO_R48_BCF"].set_index("ts_utc").value
    wk = {"2026": "2026-11-27", "2025": "2025-11-28", "2024": "2024-11-29", "2023": "2023-11-24", "2022": "2022-11-25", "2021": "2021-11-26"}
    rows = [row("eia_gas_storage_weekly", "eia:NW2_EPG0_SWO_R48_BCF", "working_gas", f"{d}T00:00:00Z", s[f"{d}T00:00:00Z"], "now" if y == "2026" else ("last" if y == "2025" else "prior"), d)
            for y, d in wk.items()]
    rows += [dict(r, role="five") for r in rows if r["role"] in ("last", "prior")]
    spec = [["val", "now_bcf", "now"], ["val", "last_bcf", "last"], ["mean", "five_year_mean_bcf", "five"],
            ["pct", "vs_last_pct", "now_bcf", "last_bcf"], ["pct", "vs_five_pct", "now_bcf", "five_year_mean_bcf"]]
    f = answer("q44", "Going into this winter, does the country have more or less natural gas in storage than last year?", "", spec, rows, ["eia_gas_storage_weekly"],
               "Working gas in the lower 48, the week ending 27 November 2026 (the newest week held; the table was read on 5 December), against the week ending nearest the same date in each of the five years 2021 to 2025, as EIA's own five-year average is built.")
    A["q44"]["sentence"] = (f"About the same: {f['now_bcf']:,.0f} billion cubic feet in the week ending 27 November 2026, {f['vs_last_pct']:+.1f}% on a year before ({f['last_bcf']:,.0f}) "
                            f"and {f['vs_five_pct']:+.1f}% on the five-year average ({f['five_year_mean_bcf']:,.0f}).")

    # ---------------- Q45, Q51 spot prices
    p = read("eia_fuel_spot_prices", usecols=["entity", "variable", "ts_utc", "value"])
    def span(e, a, b, role):
        x = p[(p.entity == e) & (p.ts_utc >= a) & (p.ts_utc <= b)]
        return [row("eia_fuel_spot_prices", e, "spot_price", r.ts_utc, r.value, role, r.ts_utc[:10]) for r in x.itertuples()]
    rows = span("eia:henry_hub", "2026-12-01", "2026-12-08T23", "dec26") + span("eia:henry_hub", "2025-12-01", "2025-12-08T23", "dec25") \
        + span("eia:henry_hub", "2026-01-01", "2026-12-08T23", "y26") + span("eia:henry_hub", "2025-01-01", "2025-12-08T23", "y25")
    spec = [["mean", "dec26_usd", "dec26"], ["mean", "dec25_usd", "dec25"], ["pct", "dec_pct", "dec26_usd", "dec25_usd"],
            ["mean", "y26_usd", "y26"], ["mean", "y25_usd", "y25"], ["max", "y26_max_usd", "y26"], ["argmax", "y26_max_day", "y26"]]
    f = answer("q45", "What does natural gas cost at the wholesale hub now, against a year ago?", "", spec, rows, ["eia_fuel_spot_prices"],
               "Henry Hub spot, USD per million Btu, trading days; the newest day held is 8 December 2026. A household's gas bill also carries pipes and delivery, and moves later and less.")
    A["q45"]["sentence"] = (f"Much less: USD {f['dec26_usd']:.2f} per million Btu on average from 1 to 8 December 2026, {-f['dec_pct']:.0f}% below the same days of 2025 (USD {f['dec25_usd']:.2f}). "
                            f"The year's dearest day was {B.dayname(f['y26_max_day'])}, in the cold (USD {f['y26_max_usd']:.2f}).")

    rows = []
    for e in ("eia:wti_cushing", "eia:brent"):
        k = e.split(":")[1]
        for y in range(2019, 2027):
            rows += span(e, f"{y}-01-01", f"{y}-12-08T23", f"{k}_{y}")
    spec = []
    for k in ("wti_cushing", "brent"):
        spec += [["mean", f"{k}_{y}_usd", f"{k}_{y}"] for y in range(2019, 2027)]
        spec += [["pct", f"{k}_26_vs_25_pct", f"{k}_2026_usd", f"{k}_2025_usd"], ["max", f"{k}_2026_max", f"{k}_2026"], ["argmax", f"{k}_2026_max_day", f"{k}_2026"]]
    f = answer("q51", "What did a barrel of crude oil cost on average this year, against last year?", "", spec, rows, ["eia_fuel_spot_prices"],
               "Spot prices, USD a barrel, 1 January to 8 December of each year (the newest day held). Dollars of each year, not adjusted for inflation.")
    A["q51"]["sentence"] = (f"Much more: West Texas crude averaged USD {f['wti_cushing_2026_usd']:.2f} a barrel from 1 January to 8 December 2026, {f['wti_cushing_26_vs_25_pct']:+.0f}% on the same days of 2025 "
                            f"(USD {f['wti_cushing_2025_usd']:.2f}); Brent USD {f['brent_2026_usd']:.2f} ({f['brent_26_vs_25_pct']:+.0f}%). Both peaked on {B.dayname(f['wti_cushing_2026_max_day'])} "
                            f"(USD {f['wti_cushing_2026_max']:.2f} and {f['brent_2026_max']:.2f}).")

    # ---------------- Q46, Q47, Q59, Q60 monthly generation by state
    gm = read("state_generation_mix_monthly", usecols=["entity", "variable", "ts_utc", "value"])
    def gen(ent, var, months, role):
        x = gm[(gm.entity == ent) & (gm.variable == var) & (gm.ts_utc.str[:7].isin(months))]
        assert len(x) == len(months), (ent, var, months, len(x))
        return [row("state_generation_mix_monthly", ent, var, r.ts_utc, r.value, role, r.ts_utc[:7]) for r in x.itertuples()]
    rows = gen("eia:US", "net_generation_solar_mwh", ["2025-12"], "dec") + gen("eia:US", "net_generation_solar_mwh", ["2025-06"], "jun") \
        + gen("eia:US", "net_generation_solar_mwh", ["2026-06"], "jun26")
    spec = [["val", "dec25_mwh", "dec"], ["val", "jun25_mwh", "jun"], ["share", "dec_share_of_jun_pct", "dec25_mwh", "jun25_mwh"], ["val", "jun26_mwh", "jun26"]]
    f = answer("q46", "How much less electricity does the sun make in December than in June?", "", spec, rows, ["state_generation_mix_monthly"],
               "Solar power stations and the larger plants EIA counts monthly; rooftop panels are not in this table. December 2025 is the newest December held. More panels were added between June and December, so the season's own fall is a little larger than shown.")
    A["q46"]["sentence"] = (f"Less than half as much: US solar plants made {f['dec25_mwh']/1e6:.1f} million MWh in December 2025, {f['dec_share_of_jun_pct']:.0f}% of the "
                            f"{f['jun25_mwh']/1e6:.1f} million of June 2025. Not useless: December's sun still made more than in June 2022's or any earlier June.")
    jun_hist = gm[(gm.entity == "eia:US") & (gm.variable == "net_generation_solar_mwh") & (gm.ts_utc.str[5:7] == "06")].sort_values("ts_utc")
    rows += [row("state_generation_mix_monthly", "eia:US", "net_generation_solar_mwh", r.ts_utc, r.value, "junes", r.ts_utc[:7]) for r in jun_hist.itertuples()]
    A["q46"]["spec"] = spec + [["rank", "dec25_rank_among_junes", "junes_dec", "2025-12"]]
    rows += [dict(r, role="junes_dec") for r in rows if r["role"] in ("junes", "dec")]
    CSVROWS["q46"] = rows
    A["q46"]["figures"] = B.compute(rows, A["q46"]["spec"])
    later = [r["label"] for r in rows if r["role"] == "junes" and r["value"] < A["q46"]["figures"]["dec25_mwh"]]
    A["q46"]["figures"]["junes_below_dec25"] = ", ".join(later)
    A["q46"]["sentence"] = (f"Less than half as much: US solar plants made {A['q46']['figures']['dec25_mwh']/1e6:.1f} million MWh in December 2025, {A['q46']['figures']['dec_share_of_jun_pct']:.0f}% of the "
                            f"{A['q46']['figures']['jun25_mwh']/1e6:.1f} million of June 2025. Not useless: December 2025's sun made more than every June up to {later[-1][:4]}.")

    wm = ["2025-12", "2026-01", "2026-02"]; sm = ["2026-07", "2026-08"]
    rows = gen("eia:US", "net_generation_wind_mwh", wm, "wind_w") + gen("eia:US", "net_generation_wind_mwh", sm, "wind_s") \
        + gen("eia:US", "net_generation_solar_mwh", wm, "sun_w") + gen("eia:US", "net_generation_solar_mwh", sm, "sun_s") \
        + gen("eia:US", "net_generation_wind_mwh", [f"2026-{m:02d}" for m in range(1, 10)], "wind26")
    allm = [f"2025-{m:02d}" for m in range(1, 13)] + [f"2026-{m:02d}" for m in range(1, 10)]
    rows += gen("eia:US", "net_generation_solar_mwh", allm, "sun_monthly") + gen("eia:US", "net_generation_wind_mwh", allm, "wind_monthly")
    spec = [["mean", "wind_winter_month_mwh", "wind_w"], ["mean", "wind_summer_month_mwh", "wind_s"], ["pct", "wind_w_vs_s_pct", "wind_winter_month_mwh", "wind_summer_month_mwh"],
            ["mean", "sun_winter_month_mwh", "sun_w"], ["mean", "sun_summer_month_mwh", "sun_s"], ["pct", "sun_w_vs_s_pct", "sun_winter_month_mwh", "sun_summer_month_mwh"],
            ["max", "wind26_max_mwh", "wind26"], ["argmax", "wind26_max_month", "wind26"]]
    f = answer("q47", "Does the wind make more electricity in winter than in summer?", "", spec, rows, ["state_generation_mix_monthly"],
               "December 2025 to February 2026 against July and August 2026, a month's average. More turbines turned between winter and summer, which narrows the gap shown.")
    A["q47"]["sentence"] = (f"Yes: US wind made {f['wind_winter_month_mwh']/1e6:.1f} million MWh a month from December 2025 to February 2026, {f['wind_w_vs_s_pct']:+.0f}% on July and August 2026 "
                            f"({f['wind_summer_month_mwh']/1e6:.1f} million), while the sun made {-f['sun_w_vs_s_pct']:.0f}% less in winter. The windiest month of 2026 was March ({f['wind26_max_mwh']/1e6:.1f} million).")
    assert f["wind26_max_month"] == "2026-03"

    m26 = [f"2026-{m:02d}" for m in range(1, 10)]; m25 = [f"2025-{m:02d}" for m in range(1, 10)]; m24 = [f"2024-{m:02d}" for m in range(1, 10)]
    rows = gen("eia:US", "net_generation_hydro_mwh", m26, "h26") + gen("eia:US", "net_generation_hydro_mwh", m25, "h25") + gen("eia:US", "net_generation_hydro_mwh", m24, "h24")
    spec = [["sum", "hydro26_mwh", "h26"], ["sum", "hydro25_mwh", "h25"], ["sum", "hydro24_mwh", "h24"], ["pct", "hydro_26_vs_25_pct", "hydro26_mwh", "hydro25_mwh"],
            ["pct", "hydro_25_vs_24_pct", "hydro25_mwh", "hydro24_mwh"]]
    f = answer("q59", "Did the dams make more or less electricity this year than last?", "", spec, rows, ["state_generation_mix_monthly"],
               "January to September of each year, US conventional hydroelectric plants as EIA's monthly survey counts them (pumped storage is not in the group).")
    A["q59"]["sentence"] = (f"A little more: US dams made {f['hydro26_mwh']/1e6:.1f} million MWh from January to September 2026, {f['hydro_26_vs_25_pct']:+.1f}% on the same months of 2025 "
                            f"({f['hydro25_mwh']/1e6:.1f} million), after {f['hydro_25_vs_24_pct']:+.1f}% the year before.")

    groups = sorted(gm.variable.unique())
    CF = ["net_generation_nuclear_mwh", "net_generation_hydro_mwh", "net_generation_wind_mwh", "net_generation_solar_mwh"]
    x = gm[gm.ts_utc.str[:7].isin(m26)]
    rows = []; spec = []; ok = []
    for st, xs in x.groupby("entity"):
        code = st.split(":")[1]
        if len(xs[xs.variable.isin(CF)]) < 4 * 9 * 0 + 1:
            continue
        if xs.ts_utc.str[:7].nunique() != 9:
            continue
        ok.append(code)
        for r in xs.itertuples():
            rows.append(row("state_generation_mix_monthly", st, r.variable, r.ts_utc, r.value, f"{code}_all", code))
            if r.variable in CF:
                rows.append(row("state_generation_mix_monthly", st, r.variable, r.ts_utc, r.value, f"{code}_cf", code))
        spec += [["sum", f"{code}_cf_mwh", f"{code}_cf"], ["sum", f"{code}_all_mwh", f"{code}_all"], ["share", f"{code}_cf_pct", f"{code}_cf_mwh", f"{code}_all_mwh"]]
    f = answer("q60", "Did carbon-free power (nuclear, water, wind and sun) make more than half the electricity anywhere in the country this year?", "", spec, rows, ["state_generation_mix_monthly"],
               "January to September 2026, electricity made in each of the 50 states (Puerto Rico and DC left out of the count) (not used there: a state that exports power counts it as its own). Carbon-free here is nuclear, conventional hydro, wind and solar, as the question names them; wood, waste and geothermal are left out. A state's total is the sum of every group the table holds.")
    sts = [c for c in ok if c not in ("US", "DC", "PR")]
    half = sorted([c for c in sts if f[f"{c}_cf_pct"] > 50], key=lambda c: -f[f"{c}_cf_pct"])
    A["q60"]["figures"].update({"n_states": len(sts), "n_states_over_half": len(half), "states_over_half": ", ".join(half)})
    A["q60"]["sentence"] = (f"Yes, in {len(half)} of {len(sts)} states, January to September 2026, led by " +
                            ", ".join(f"{c} ({f[f'{c}_cf_pct']:.0f}%)" for c in half[:4]) +
                            f"; across the country nuclear, water, wind and sun made {f['US_cf_pct']:.0f}%.")

    # ---------------- Q48, Q49 household bills and prices
    rp = read("eia_retail_electricity_prices", usecols=["entity", "variable", "ts_utc", "value"])
    rp = rp[rp.entity.str.endswith(":RES")]
    sl = read("eia_retail_sales_monthly", usecols=["entity", "variable", "ts_utc", "value"])
    sl = sl[sl.entity.str.endswith(":RES")]
    P = rp.assign(st=rp.entity.str.split(":").str[2]).pivot(index="ts_utc", columns="st", values="value")
    S = sl[sl.variable == "retail_sales"].assign(st=lambda d: d.entity.str.split(":").str[2]).pivot(index="ts_utc", columns="st", values="value")
    C = sl[sl.variable == "customers"].assign(st=lambda d: d.entity.str.split(":").str[2]).pivot(index="ts_utc", columns="st", values="value")
    rows = []
    for yy, ms in (("26", m26), ("25", m25)):
        for m in ms:
            t = f"{m}-01T00:00:00Z"
            rows.append(row("eia_retail_electricity_prices", "eia:retail_price:US:RES", "retail_price x retail_sales (USD)", t, P.loc[t, "US"] * S.loc[t, "US"], f"usd{yy}", m))
            rows.append(row("eia_retail_sales_monthly", "eia:customers:US:RES", "customers", t, C.loc[t, "US"], f"cust{yy}", m))
            rows.append(row("eia_retail_sales_monthly", "eia:retail_sales:US:RES", "retail_sales", t, S.loc[t, "US"], f"mwh{yy}", m))
            rows.append(row("eia_retail_electricity_prices", "eia:retail_price:OH:RES", "retail_price x retail_sales (USD)", t, P.loc[t, "OH"] * S.loc[t, "OH"], f"oh_usd{yy}", m))
            rows.append(row("eia_retail_sales_monthly", "eia:customers:OH:RES", "customers", t, C.loc[t, "OH"], f"oh_cust{yy}", m))
    spec = [["sum", "usd26", "usd26"], ["sum", "cust26", "cust26"], ["sum", "mwh26", "mwh26"], ["sum", "usd25", "usd25"], ["sum", "cust25", "cust25"], ["sum", "mwh25", "mwh25"],
            ["ratio", "bill26_usd_month", "usd26", "cust26"], ["ratio", "bill25_usd_month", "usd25", "cust25"], ["pct", "bill_pct", "bill26_usd_month", "bill25_usd_month"],
            ["ratio", "mwh_per_home26", "mwh26", "cust26"], ["ratio", "mwh_per_home25", "mwh25", "cust25"], ["pct", "use_pct", "mwh_per_home26", "mwh_per_home25"],
            ["diff", "bill_usd_more", "bill26_usd_month", "bill25_usd_month"],
            ["ratio", "price26_usd_mwh", "usd26", "mwh26"], ["ratio", "price25_usd_mwh", "usd25", "mwh25"], ["pct", "price_pct", "price26_usd_mwh", "price25_usd_mwh"],
            ["sum", "oh_usd26", "oh_usd26"], ["sum", "oh_cust26", "oh_cust26"], ["sum", "oh_usd25", "oh_usd25"], ["sum", "oh_cust25", "oh_cust25"],
            ["ratio", "oh_bill26_usd_month", "oh_usd26", "oh_cust26"], ["ratio", "oh_bill25_usd_month", "oh_usd25", "oh_cust25"], ["pct", "oh_bill_pct", "oh_bill26_usd_month", "oh_bill25_usd_month"]]
    f = answer("q48", "What does a household's electricity bill come to in a month, in dollars, against a year ago?", "", spec, rows, ["eia_retail_electricity_prices", "eia_retail_sales_monthly"],
               "The average US residential bill, January to September of each year: EIA's average price times the electricity homes bought, over the number of household accounts, month by month. Dollars of each year, not adjusted for inflation. Taxes and fees outside the price are not in it.")
    A["q48"]["sentence"] = (f"About USD {f['bill26_usd_month']:.0f} a month from January to September 2026, USD {f['bill_usd_more']:.2f} more than in the same months of 2025 "
                            f"({f['bill_pct']:+.1f}%): the price of each unit rose {f['price_pct']:.1f}% and each home used {f['use_pct']:.1f}% more.")

    STATES = sorted([s for s in P.columns if len(s) == 2 and s not in ("US",)])
    rows = []; spec = []; ok = []
    for st in STATES:
        ts = [f"{m}-01T00:00:00Z" for m in m26]
        if any(t not in P.index or pd.isna(P.loc[t, st]) or t not in S.index or pd.isna(S.loc[t, st]) for t in ts):
            continue
        ok.append(st)
        for t in ts:
            rows.append(row("eia_retail_electricity_prices", f"eia:retail_price:{st}:RES", "retail_price x retail_sales (USD)", t, P.loc[t, st] * S.loc[t, st], f"{st}_usd", st))
            rows.append(row("eia_retail_sales_monthly", f"eia:retail_sales:{st}:RES", "retail_sales", t, S.loc[t, st], f"{st}_mwh", st))
        spec += [["sum", f"{st}_usd", f"{st}_usd"], ["sum", f"{st}_mwh", f"{st}_mwh"], ["ratio", f"{st}_usd_mwh", f"{st}_usd", f"{st}_mwh"]]
    f = answer("q49", "Where in the country is a unit of household electricity cheapest, and where dearest, and how far apart are they?", "", spec, rows,
               ["eia_retail_electricity_prices", "eia_retail_sales_monthly"],
               "January to September 2026, each state's residential price weighted by its homes' monthly use; the District of Columbia is counted beside the states. Colorado and New Mexico are left out where a 2026 month is not yet reported. Dollars of each year.")
    pr = {st: f[f"{st}_usd_mwh"] for st in ok}
    lo = sorted(pr, key=pr.get); cont = [s for s in lo if s not in ("HI", "AK")]
    A["q49"]["figures"].update({"cheapest": lo[0], "dearest": lo[-1], "n_held": len(ok), "dearest_mainland": cont[-1]})
    A["q49"]["sentence"] = (f"Cheapest in {lo[0]} ({pr[lo[0]]/10:.1f} cents a kilowatt-hour) and {lo[1]} ({pr[lo[1]]/10:.1f}), dearest in {lo[-1]} ({pr[lo[-1]]/10:.1f}), "
                            f"{pr[lo[-1]]/pr[lo[0]]:.1f} times as much; on the mainland the dearest was {cont[-1]} ({pr[cont[-1]]/10:.1f}), {pr[cont[-1]]/pr[lo[0]]:.1f} times the cheapest. January to September 2026.")

    # ---------------- Q50 diesel
    r = read("eia_retail_fuel_prices", usecols=["entity", "variable", "ts_utc", "value"])
    rows = []
    for e, k in (("eia:EMD_EPD2D_PTE_NUS_DPG", "dsl"), ("eia:EMM_EPMR_PTE_NUS_DPG", "gas")):
        x = r[r.entity == e].sort_values("ts_utc")
        for y in range(1995, 2027):
            xy = x[x.ts_utc.str.startswith(str(y))].head(49)
            if len(xy) < 49:
                continue
            rows += [row("eia_retail_fuel_prices", e, "retail_price", q.ts_utc, q.value, f"{k}_{y}", str(y)) for q in xy.itertuples()]
    yrs = sorted({int(rw["label"]) for rw in rows if rw["role"].startswith("dsl_")})
    spec = [["mean", f"dsl_{y}", f"dsl_{y}"] for y in yrs] + [["mean", "gas_2026", "gas_2026"], ["mean", "gas_2025", "gas_2025"],
            ["pct", "dsl_pct", "dsl_2026", "dsl_2025"], ["pct", "gas_pct", "gas_2026", "gas_2025"]]
    f = answer("q50", "Did diesel get dearer or cheaper this year, and did it move as gasoline did?", "", spec, rows, ["eia_retail_fuel_prices"],
               f"US on-highway diesel and regular gasoline, the first 49 weekly prices of each year (2026: 5 January to 7 December), years {yrs[0]} to 2026. Dollars of each year, not adjusted for inflation: in today's dollars 2008 and 2022 cost more.")
    rank = sorted(yrs, key=lambda y: -f[f"dsl_{y}"])
    A["q50"]["figures"].update({"dsl_rank_2026": rank.index(2026) + 1, "dsl_first_year": yrs[0], "dsl_second": rank[1]})
    A["q50"]["sentence"] = (f"Dearer, and faster than gasoline: diesel averaged USD {f['dsl_2026']:.2f} a gallon in the first 49 weeks of 2026, {f['dsl_pct']:+.0f}% on 2025 (USD {f['dsl_2025']:.2f}), "
                            f"the highest of the {len(yrs)} years held ({rank[1]}: USD {f[f'dsl_{rank[1]}']:.2f}); gasoline rose {f['gas_pct']:.0f}%.")
    assert rank[0] == 2026, rank[:3]

    # ---------------- Q52 charging
    a = read("afdc_station_counts_annual", usecols=["entity", "variable", "ts_utc", "value"])
    rows = []
    for v in ("ev_ports", "ev_ports_dc_fast", "ev_locations"):
        for y in (2024, 2025):
            xs = a[(a.variable == v) & (a.ts_utc == f"{y}-01-01T00:00:00Z")]
            rows += [row("afdc_station_counts_annual", q.entity, v, q.ts_utc, q.value, f"{v}_{y}", q.entity.split(":")[1]) for q in xs.itertuples()]
    spec = []
    for v in ("ev_ports", "ev_ports_dc_fast", "ev_locations"):
        spec += [["sum", f"{v}_2024", f"{v}_2024"], ["sum", f"{v}_2025", f"{v}_2025"], ["pct", f"{v}_pct", f"{v}_2025", f"{v}_2024"]]
    f = answer("q52", "Are there more public places to charge an electric car than a year ago?", "", spec, rows, ["afdc_station_counts_annual"],
               "The newest count held is for 2025 (the Department of Energy's yearly station counts, read on 24 October 2026); no 2026 count is held, so 'a year ago' here is 2024 to 2025. Public and private ports as the counts give them, the 50 states and DC.")
    A["q52"]["sentence"] = (f"Yes, in the newest year held: {f['ev_ports_2025']:,.0f} charging ports in 2025, {f['ev_ports_pct']:+.0f}% on 2024, and fast chargers {f['ev_ports_dc_fast_pct']:+.0f}% "
                            f"({f['ev_ports_dc_fast_2025']:,.0f}). No 2026 count is held yet.")

    # ---------------- Q53 nuclear
    n = read("eia_nuclear_outages_daily", usecols=["entity", "variable", "ts_utc", "value"])
    gd = read("eia_nuclear_outages_generator_daily", usecols=["entity", "variable", "ts_utc", "value"])
    o = gd[gd.variable == "outage_share"]
    cnt = o.groupby("ts_utc").agg(off=("value", lambda s: int((s >= 0.999).sum())), units=("value", "size"))
    rows = []
    for y in ("2025", "2026"):
        for t in sorted(cnt.index):
            if t.startswith(y) and t[5:10] <= "12-14":
                rows.append(row("eia_nuclear_outages_generator_daily", "count of reactors with outage_share >= 0.999", "reactors_fully_out", t, cnt.loc[t, "off"], f"off{y}", t[:10]))
                rows.append(row("eia_nuclear_outages_generator_daily", "count of reactors reported", "reactors", t, cnt.loc[t, "units"], f"units{y}", t[:10]))
        xs = n[(n.ts_utc.str.startswith(y)) & (n.ts_utc.str[5:10] <= "12-14") & (n.variable == "outage_share")]
        rows += [row("eia_nuclear_outages_daily", q.entity, q.variable, q.ts_utc, q.value * 100, f"share{y}", q.ts_utc[:10]) for q in xs.itertuples()]
    spec = [["mean", "off2026", "off2026"], ["mean", "off2025", "off2025"], ["mean", "units2026", "units2026"], ["max", "off2026_max", "off2026"],
            ["argmax", "off2026_max_day", "off2026"], ["min", "off2026_min", "off2026"], ["mean", "share2026_pct", "share2026"], ["mean", "share2025_pct", "share2025"]]
    f = answer("q53", "On a typical day this year, how many of the country's nuclear reactors were switched off?", "", spec, rows,
               ["eia_nuclear_outages_daily", "eia_nuclear_outages_generator_daily"],
               "1 January to 14 December of each year. A reactor counts as switched off when EIA's estimate puts all of its capacity out; more run below full power. Most outages are planned refuelling, done in spring and autumn when demand is low.")
    A["q53"]["sentence"] = (f"About {f['off2026']:.0f} of {f['units2026']:.0f} on an average day of 2026 ({f['off2025']:.1f} in 2025), and {f['share2026_pct']:.0f}% of the fleet's capacity was out, "
                            f"most of it for refuelling: as many as {f['off2026_max']:.0f} on {B.dayname(f['off2026_max_day'])}, and never fewer than {f['off2026_min']:.0f}.")

    # ---------------- Q54 LNG
    l = read("eia_lng_exports_monthly", usecols=["entity", "variable", "ts_utc", "value"])
    l = l[(l.variable == "export_volume") & l.entity.str.contains("_ENG_")]
    rows = []
    for y in range(2016, 2027):
        xs = l[l.ts_utc.str.startswith(str(y)) & (l.ts_utc.str[5:7] <= "09")]
        rows += [row("eia_lng_exports_monthly", q.entity, q.variable, q.ts_utc, q.value, f"lng{y}", q.ts_utc[:7]) for q in xs.itertuples()]
    spec = [["sum", f"lng{y}_mmcf", f"lng{y}"] for y in range(2016, 2027)] + [["pct", "lng_pct", "lng2026_mmcf", "lng2025_mmcf"]]
    f = answer("q54", "Did the US send more natural gas abroad by ship this year than last?", "", spec, rows, ["eia_lng_exports_monthly"],
               "Liquefied natural gas exported from the lower 48 terminals, January to September of each year (September 2026 the newest month held), million cubic feet as gas.")
    up = all(f[f"lng{y}_mmcf"] > f[f"lng{y-1}_mmcf"] for y in range(2017, 2027))
    A["q54"]["figures"]["rose_every_year"] = str(up)
    A["q54"]["sentence"] = (f"Yes, a fifth more: {f['lng2026_mmcf']/1e6:.2f} trillion cubic feet from January to September 2026, {f['lng_pct']:+.0f}% on the same months of 2025 "
                            f"({f['lng2025_mmcf']/1e6:.2f}), the most of any year" + (", and more every year from 2017 on." if up else "."))

    # ---------------- Q55 crude
    c = read("eia_crude_production_state_monthly", usecols=["entity", "variable", "ts_utc", "value"])
    c = c[(c.entity == "eia_crude_production:NUS:MCRFPUS") & (c.variable == "field_production_per_day")]
    rows = []
    for y in range(2015, 2027):
        xs = c[c.ts_utc.str.startswith(str(y)) & (c.ts_utc.str[5:7] <= "07")]
        rows += [row("eia_crude_production_state_monthly", q.entity, q.variable, q.ts_utc, q.value, f"c{y}", q.ts_utc[:7]) for q in xs.itertuples()]
    allm = c[c.ts_utc >= "2015"]
    rows += [row("eia_crude_production_state_monthly", q.entity, q.variable, q.ts_utc, q.value, "allmonths", q.ts_utc[:7]) for q in allm.itertuples()]
    spec = [["mean", f"c{y}_kbd", f"c{y}"] for y in range(2015, 2027)] + [["pct", "c_pct", "c2026_kbd", "c2025_kbd"], ["max", "best_month_kbd", "allmonths"], ["argmax", "best_month", "allmonths"]]
    f = answer("q55", "Is the US pumping more oil than ever?", "", spec, rows, ["eia_crude_production_state_monthly"],
               "Crude oil field production, thousand barrels a day, January to July of each year (July 2026 the newest month held; the table was read on 21 October).")
    A["q55"]["sentence"] = (f"Yes: {f['c2026_kbd']/1e3:.2f} million barrels a day from January to July 2026, {f['c_pct']:+.1f}% on the same months of 2025 and the most of any year; "
                            f"the best single month was {pd.Timestamp(f['best_month']):%B %Y} ({f['best_month_kbd']/1e3:.2f} million).")

    # ---------------- Q56 refused for the country
    refuse("q56", "On the sunniest day of the year, how much of the country's electricity did the sun supply at its best hour?",
           "Refused for the whole country: the hourly table of generation by region (eia930_region_fuel_hourly) holds all 13 regions of the lower 48 for only part of 2026's hours, "
           "and most hours of March to May, the months when the sun's share peaks, are missing for one region or more; a national best hour would be the best of the hours held, not of the year. "
           "Single grids are answered in q32 (California 87.7% wind and sun, Texas 78.3%).", ["eia930_region_fuel_hourly", "generation_mix_records"])

    # ---------------- Q57 conservation requests
    al = read("grid_all_alerts")
    k = al.x_kind.fillna("")
    m = ((al.x_grid == "ercot") & k.str.contains("Conservation", case=False)) | ((al.x_grid == "caiso") & k.str.contains("Flex Alert", case=False))
    rows = []
    for q in al[m].itertuples():
        rows.append(row("grid_all_alerts", q.event_id, "conservation request", q.event_date + "T00:00:00Z", 1, f"{q.x_grid}_{q.event_date[:4]}", q.x_kind[:120].replace(",", ";")))
    years = range(2019, 2027)
    for gname in ("ercot", "caiso"):
        for y in years:
            rows.append(row("grid_all_alerts", "(none: a zero row so every year has a row)", "conservation request", f"{y}-01-01T00:00:00Z", 0, f"{gname}_{y}", "zero"))
    days = {}
    for q in al[m].itertuples():
        days.setdefault((q.x_grid, q.event_date), 0)
        days[(q.x_grid, q.event_date)] += 1
    for (gname, d), nn in sorted(days.items()):
        rows.append(row("grid_all_alerts", f"{gname}: notices on {d}", "conservation request notices that day", d + "T00:00:00Z", nn, f"{gname}_{d[:4]}_days", d))
    spec = [["sum", f"{gname}_{y}", f"{gname}_{y}"] for gname in ("ercot", "caiso") for y in years]
    spec += [["count", f"{gname}_{y}_days", f"{gname}_{y}_days"] for gname, y in sorted({(g, d[:4]) for g, d in days}) if int(y) >= 2019]
    last = al[m & (al.x_grid == "ercot")].event_date.max()
    f = answer("q57", "Did any grid ask people to save electricity this year, and how often against last year?", "", spec, rows, ["grid_all_alerts"],
               "Texas (ERCOT's conservation appeals and requests) and California (CAISO's Flex Alerts), the two grids whose notices the table holds in full; the table's newest notice is of 15 October 2026. A notice and its revision count as two.",
               note=f"newest ERCOT conservation request: {last}")
    A["q57"]["figures"]["ercot_last_request"] = last
    A["q57"]["sentence"] = (f"Not in Texas or California: neither grid asked people to save power in 2025 or 2026 (to 15 October). Texas last asked on {B.dayname(last)}; "
                            f"in 2023 it asked {f['ercot_2023']:.0f} times, in 2022 {f['ercot_2022']:.0f}.")

    # ---------------- Q58 refused
    refuse("q58", "Were there more big power outages reported this year than last?",
           "Refused for 2026: the table of outages reported to the Department of Energy (doe_oe417_events, form DOE-417) is read from DOE's yearly summaries and ends on 30 December 2025; "
           "no 2026 report is held. For the years held it counts 622 events in 2024 and 426 in 2025, counts that also move with who must report what.", ["doe_oe417_events"])

    write_all()


def write_all():
    meta = {}
    for qid in sorted(k for k in A if k >= "q41"):
        a = A[qid]
        for t in a["tables"]:
            if t not in meta:
                meta[t] = B.header(t)
        if a["status"] == "refused":
            continue
        lines = [f"# Chain 920, question {qid}: {a['question']}",
                 "# Rows read by docs/state/c920/answers/build20.py from the ERW tables below (data machine's warehouse/output, read-only, 15 December 2026)."]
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
           "answers": [A[k] for k in sorted(A) if k >= "q41" and A[k] is not None]}
    with open(os.path.join(HERE, "answers20.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in sorted(A):
        if k >= "q41":
            print(k, A[k]["status"], "|", A[k]["sentence"])


if __name__ == "__main__":
    main()
