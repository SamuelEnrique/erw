"""Chain 920, Part G, route 1: answer the twenty questions of questions_g.md (q81 to q100) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q81.csv to q100.csv,
their .py and .do files, and answersG.json beside this file. Reads warehouse/output read-only; every table read
has the verdict public in docs/licenses.md.
Usage: python build_g.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(81, 101)]
CT, ET, PT = "America/Chicago", "America/New_York", "America/Los_Angeles"


def row(table, entity, variable, ts, value, role, label=""):
    return {"table": table, "entity": entity, "variable": variable, "ts_utc": ts, "value": float(value), "role": role, "label": str(label)}


def hourly(table, ents, variables, since="2024-12-01"):
    parts = []
    for ch in read(table, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        parts.append(ch[ch.entity.isin(ents) & ch.variable.isin(variables) & (ch.ts_utc >= since)])
    return pd.concat(parts)


def main():
    # ================= K. Winter days
    # ---------------- q81: Texas, 1 to 13 December, 2026 against 2025 (EIA's daily demand)
    T = "eia930_daily_demand"
    dd = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    dd = dd[dd.variable == "demand_mwh"]
    er = dd[dd.entity == "eia930:ERCO"].set_index("ts_utc").value.sort_index()
    last = er.index.max()[:10]
    rows = []
    for t, v in er.items():
        day = t[:10]
        for yy in ("2025", "2026"):
            if f"{yy}-12-01" <= day <= f"{yy}-12-13":
                rows.append(row(T, "eia930:ERCO", "demand_mwh", t, v, f"d{yy[2:]}", day))
    spec = [["sum", "dec26_mwh", "d26"], ["sum", "dec25_mwh", "d25"], ["count", "days26", "d26"], ["count", "days25", "d25"],
            ["pct", "dec_pct", "dec26_mwh", "dec25_mwh"], ["max", "max26_mwh", "d26"], ["argmax", "max26_day", "d26"], ["max", "max25_mwh", "d25"], ["argmax", "max25_day", "d25"]]
    f = answer("q81", "Did Texas use more electricity in the first two weeks of this December than in the same days of last December?", "", spec, rows, [T],
               f"ERCOT's balancing area in EIA-930, EIA's daily totals, 1 to 13 December of each year (the table's last day is {last}). The weather does most of any two weeks.")
    A["q81"]["sentence"] = (f"{'More' if f['dec_pct'] > 0 else 'Less'}: ERCOT's area used {f['dec26_mwh']/1e6:.2f} million MWh from 1 to 13 December 2026, {f['dec_pct']:+.1f}% on the same days of 2025 "
                            f"({f['dec25_mwh']/1e6:.2f} million). Its busiest day: {f['max26_day']} ({f['max26_mwh']/1e6:.2f} million MWh), against {f['max25_day']} in 2025 ({f['max25_mwh']/1e6:.2f} million).")

    # ---------------- hourly demand, ERCOT and Florida Power & Light
    T = "eia930_ba_demand_hourly"
    h = hourly(T, ["eia930:ERCO", "eia930:FPL"], ["demand_mw"])
    h["t"] = pd.to_datetime(h.ts_utc, utc=True)

    # ---------------- q82: Florida's busiest hour, winter against summer
    fp = h[h.entity == "eia930:FPL"].copy()
    fp["loc"] = fp.t.dt.tz_convert(ET); fp["day"] = fp["loc"].dt.strftime("%Y-%m-%d"); fp["hr"] = fp["loc"].dt.hour
    full = fp.groupby("day").size(); fp = fp[fp.day.isin(full[full >= 23].index)]
    pk = fp.loc[fp.groupby("day").value.idxmax()]
    rows = []
    for r in pk.itertuples():
        if "2025-12-01" <= r.day <= "2026-02-28":
            s = "w"
        elif "2026-06-01" <= r.day <= "2026-08-31":
            s = "s"
        else:
            continue
        part = "am" if r.hr < 12 else "pm"
        lab = f"{r.day} {r.hr:02d}:00"
        rows.append(row(T, "eia930:FPL", "demand_mw (day's busiest hour)", r.ts_utc, r.value, f"{s}_{part}", lab))
        rows.append(row(T, "eia930:FPL", "demand_mw (day's busiest hour)", r.ts_utc, r.value, f"{s}_all", lab))
    spec = [["count", "w_days", "w_all"], ["count", "w_am_days", "w_am"], ["count", "w_pm_days", "w_pm"], ["share", "w_am_share_pct", "w_am_days", "w_days"],
            ["max", "w_max_mw", "w_all"], ["argmax", "w_max_hour", "w_all"],
            ["count", "s_days", "s_all"], ["count", "s_am_days", "s_am"] if any(r["role"] == "s_am" for r in rows) else ["count", "s_pm_days2", "s_pm"],
            ["count", "s_pm_days", "s_pm"], ["max", "s_max_mw", "s_all"], ["argmax", "s_max_hour", "s_all"]]
    f = answer("q82", "In Florida, is the busiest hour of a winter day in the morning?", "", spec, rows, [T],
               "Florida Power & Light's balancing area (most of Florida's east coast and south), EIA-930. Each day's busiest hour, by its start in Eastern time; morning means before noon. Winter: 1 December 2025 to 28 February 2026; summer: June to August 2026. Days with fewer than 23 hours held are left out.")
    s_am = f.get("s_am_days", 0)
    A["q82"]["figures"]["s_am_days_all"] = s_am
    A["q82"]["sentence"] = (f"{'Mostly yes' if f['w_am_days'] * 2 > f['w_days'] else 'Not on most days'}: on {int(f['w_am_days'])} of {int(f['w_days'])} days of last winter (December to February) Florida Power & Light's busiest hour came before noon; "
                            f"in summer (June to August 2026) on {int(s_am)} of {int(f['s_days'])}. The winter's busiest hour, {f['w_max_mw']/1e3:.1f} GW at {f['w_max_hour']} Eastern, "
                            f"against the summer's {f['s_max_mw']/1e3:.1f} GW at {f['s_max_hour']}.")

    # ---------------- q84: hours over 80 GW in ERCOT
    ec = h[h.entity == "eia930:ERCO"].copy()
    ec["loc"] = ec.t.dt.tz_convert(CT); ec["y"] = ec["loc"].dt.year
    rows = []
    for r in ec[(ec.value > 80000) & ec.y.isin([2025, 2026])].itertuples():
        rows.append(row(T, "eia930:ERCO", "demand_mw", r.ts_utc, r.value, f"h{str(r.y)[2:]}", r.loc.strftime("%Y-%m-%d %H:00")))
    for y in (2025, 2026):
        x = ec[ec.y == y]
        m = x.loc[x.value.idxmax()]
        rows.append(row(T, "eia930:ERCO", "demand_mw", m.ts_utc, m.value, f"max{str(y)[2:]}", m["loc"].strftime("%Y-%m-%d %H:00")))
    eh = hourly(T, ["eia930:ERCO"], ["demand_mw"], since="2018-01-01")
    eh["y"] = pd.to_datetime(eh.ts_utc, utc=True).dt.tz_convert(CT).dt.year
    for y, x in eh[(eh.y >= 2019) & (eh.y <= 2025)].groupby("y"):
        m = x.loc[x.value.idxmax()]
        rows.append(row(T, "eia930:ERCO", "demand_mw (the year's busiest hour)", m.ts_utc, m.value, "ymax_before", str(y)))
    TN = "noaa_climdiv_state_monthly"
    nt = read(TN, usecols=["entity", "variable", "ts_utc", "value"])
    nt = nt[(nt.entity == "noaa_climdiv:041") & (nt.variable == "temp_avg") & nt.ts_utc.str[5:7].isin(["06", "07", "08"])]
    for r in nt.itertuples():
        if r.ts_utc[:4] in ("2023", "2025", "2026"):
            rows.append(row(TN, r.entity, "temp_avg (degF, Texas statewide)", r.ts_utc, r.value, f"t{r.ts_utc[2:4]}", r.ts_utc[:7]))
    spec = [["count", "hours26", "h26"], ["count", "hours25", "h25"], ["val", "max26_mw", "max26"], ["argmax", "max26_hour", "max26"], ["val", "max25_mw", "max25"], ["argmax", "max25_hour", "max25"],
            ["max", "max_2019_2025_mw", "ymax_before"], ["argmax", "max_2019_2025_year", "ymax_before"], ["diff", "above_old_max_mw", "max26_mw", "max_2019_2025_mw"],
            ["mean", "summer26_degF", "t26"], ["mean", "summer25_degF", "t25"], ["mean", "summer23_degF", "t23"],
            ["diff", "summer26_vs_25_degF", "summer26_degF", "summer25_degF"], ["diff", "summer26_vs_23_degF", "summer26_degF", "summer23_degF"]]
    f = answer("q84", "How many hours of 2026 did Texas's demand pass 80 GW, against 2025?", "", spec, rows, [T, TN],
               f"ERCOT's balancing area in EIA-930, hourly demand, Central time; 2026 to {ec.t.max().tz_convert(CT).strftime('%d %B')}, 2025 the whole year. The table's hours begin in July 2018; each year's busiest hour from 2019 to 2025 is set beside 2026's. Temperature: NOAA's statewide average for Texas, June to August; weather is not separated from growth.")
    A["q84"]["sentence"] = (f"{int(f['hours26'])} hours in 2026, against {int(f['hours25'])} in 2025. The year's busiest hour: {f['max26_mw']/1e3:.1f} GW at {f['max26_hour']} Central "
                            f"(2025: {f['max25_mw']/1e3:.1f} GW at {f['max25_hour']}), {f['above_old_max_mw']/1e3:.1f} GW above the busiest hour of any year from 2019 ({f['max_2019_2025_year']}, {f['max_2019_2025_mw']/1e3:.1f} GW). "
                            f"Texas's summer (June to August) averaged {f['summer26_degF']:.1f} degrees F, {f['summer26_vs_25_degF']:+.1f} on 2025 but {f['summer26_vs_23_degF']:+.1f} on 2023.")

    # ---------------- q83 and q85: the sun in Texas
    TS, TG = "eia930_ba_wind_solar_hourly", "eia930_ba_supply_hourly"
    sol = hourly(TS, ["eia930:ERCO"], ["net_generation_solar_mw"]).set_index("ts_utc").value
    gen = hourly(TG, ["eia930:ERCO"], ["net_generation_mw"]).set_index("ts_utc").value
    dem = ec.set_index("ts_utc").value
    J = pd.DataFrame({"sol": sol, "gen": gen, "dem": dem}).dropna()
    J["loc"] = pd.to_datetime(J.index, utc=True).tz_convert(CT); J["hr"] = J["loc"].dt.hour; J["day"] = J["loc"].dt.strftime("%Y-%m-%d")
    seas = {"w": ("2025-12-01", "2026-02-28"), "s": ("2026-06-01", "2026-08-31")}
    rows = []; spec = []; best = {}
    for k, (a, b) in seas.items():
        x = J[(J.day >= a) & (J.day <= b)]
        hr = int(x.groupby("hr").sol.mean().idxmax()); best[k] = hr
        for ts, r in x[x.hr == hr].iterrows():
            rows.append(row(TS, "eia930:ERCO", "net_generation_solar_mw", ts, r.sol, f"{k}_sol", r.day))
            rows.append(row(T, "eia930:ERCO", "demand_mw", ts, r.dem, f"{k}_dem", r.day))
        spec += [["mean", f"{k}_sol_mw", f"{k}_sol"], ["mean", f"{k}_dem_mw", f"{k}_dem"], ["share", f"{k}_share_pct", f"{k}_sol_mw", f"{k}_dem_mw"], ["count", f"{k}_days", f"{k}_sol"]]
    spec += [["ratio", "w_over_s", "w_sol_mw", "s_sol_mw"]]
    f = answer("q83", "On a winter day in Texas, how much of the power does the sun give at its best hour, against a summer day?", "", spec, rows, [TS, T],
               "ERCOT's balancing area in EIA-930: solar generation and demand each hour, Central time. Winter: 1 December 2025 to 28 February 2026; summer: June to August 2026. The best hour is the hour of the day with the most solar on average over the season; its share is the season's average solar at that hour over the average demand at that hour.")
    A["q83"]["figures"].update({"w_hour": best["w"], "s_hour": best["s"]})
    A["q83"]["sentence"] = (f"About {f['w_share_pct']:.0f}% at its best winter hour ({best['w']}:00 to {best['w']+1}:00 Central, {f['w_sol_mw']/1e3:.1f} GW on average from December to February), "
                            f"against {f['s_share_pct']:.0f}% at its best summer hour ({best['s']}:00, {f['s_sol_mw']/1e3:.1f} GW from June to August 2026): the winter sun gave {f['w_over_s']*100:.0f}% of the summer's.")

    J["share"] = J.sol / J.gen * 100
    rows = []; spec = []
    for y in ("2025", "2026"):
        x = J[J.day.str.startswith(y) & (J.gen > 0)]
        m = x.share.idxmax(); r = x.loc[m]
        lab = r["loc"].strftime("%Y-%m-%d %H:00")
        rows.append(row(TS, "eia930:ERCO", "net_generation_solar_mw", m, r.sol, f"sol{y[2:]}", lab))
        rows.append(row(TG, "eia930:ERCO", "net_generation_mw", m, r.gen, f"gen{y[2:]}", lab))
        spec += [["val", f"sol{y[2:]}_mw", f"sol{y[2:]}"], ["val", f"gen{y[2:]}_mw", f"gen{y[2:]}"], ["share", f"share{y[2:]}_pct", f"sol{y[2:]}_mw", f"gen{y[2:]}_mw"], ["argmax", f"hour{y[2:]}", f"sol{y[2:]}"]]
    f = answer("q85", "What was the largest share of Texas's power the sun supplied in a single hour this year, and when?", "", spec, rows, [TS, TG],
               "ERCOT's balancing area in EIA-930: solar generation over all net generation in the same hour, Central time; 2026 to 13 December. Generation, not demand: power sent to or from neighbours is left out.")
    A["q85"]["sentence"] = (f"{f['share26_pct']:.1f}%, in the hour from {f['hour26']} Central: {f['sol26_mw']/1e3:.1f} GW of {f['gen26_mw']/1e3:.1f} GW. "
                            f"2025's best hour: {f['share25_pct']:.1f}% ({f['hour25']}).")

    # ================= L. What others pay
    rp = read("eia_retail_electricity_prices", usecols=["entity", "variable", "ts_utc", "value"])
    rp["st"] = rp.entity.str.split(":").str[2]; rp["sec"] = rp.entity.str.split(":").str[3]
    sl = read("eia_retail_sales_monthly", usecols=["entity", "variable", "ts_utc", "value"])
    sl = sl[sl.variable == "retail_sales"].copy()
    sl["st"] = sl.entity.str.split(":").str[2]; sl["sec"] = sl.entity.str.split(":").str[3]
    P = rp.set_index(["st", "sec", "ts_utc"]).value; S = sl.set_index(["st", "sec", "ts_utc"]).value

    def weighted(st, sec, months, tag):
        out = []
        for m in months:
            k = (st, sec, m)
            if k not in P.index or k not in S.index or pd.isna(P[k]) or pd.isna(S[k]):
                return None
            out.append(row("eia_retail_electricity_prices", f"eia:retail_price:{st}:{sec}", "retail_price x sales", m, float(P[k]) * float(S[k]), f"{st}_{sec}_pq{tag}", st))
            out.append(row("eia_retail_sales_monthly", f"eia:retail_sales:{st}:{sec}", "retail_sales", m, float(S[k]), f"{st}_{sec}_q{tag}", st))
        return out

    def wspec(st, sec, tags):
        sp = []
        for tg in tags:
            sp += [["sum", f"{st}_{sec}_pq{tg}", f"{st}_{sec}_pq{tg}"], ["sum", f"{st}_{sec}_q{tg}", f"{st}_{sec}_q{tg}"], ["ratio", f"{st}_{sec}_p{tg}", f"{st}_{sec}_pq{tg}", f"{st}_{sec}_q{tg}"]]
        a, b = tags
        sp += [["pct", f"{st}_{sec}_pct", f"{st}_{sec}_p{b}", f"{st}_{sec}_p{a}"]]
        return sp

    m25 = [f"2025-{i:02d}-01T00:00:00Z" for i in range(1, 10)]; m26 = [f"2026-{i:02d}-01T00:00:00Z" for i in range(1, 10)]
    for qid, q, secs in (("q86", "Did businesses' electricity get dearer this year, as homes' did?", ["COM", "RES"]),
                         ("q87", "And factories?", ["IND", "COM", "RES"])):
        rows = []; spec = []
        for sec in secs:
            rows += weighted("US", sec, m25, "25") + weighted("US", sec, m26, "26")
            spec += wspec("US", sec, ["25", "26"])
        f = answer(qid, q, "", spec, rows, ["eia_retail_electricity_prices", "eia_retail_sales_monthly"],
                   "US average price by sector (the table holds USD/MWh; a tenth of it is cents a kWh), January to September of each year, each month weighted by the sector's sales that month; dollars of each year, not adjusted for inflation. Commercial: shops, offices, schools; industrial: factories and mines.")
    f86 = A["q86"]["figures"]; f87 = A["q87"]["figures"]
    A["q86"]["sentence"] = (f"Yes, a little less: businesses paid {f86['US_COM_p26']/10:.2f} cents a kWh from January to September 2026, {f86['US_COM_pct']:+.1f}% on the same months of 2025, "
                            f"against {f86['US_RES_pct']:+.1f}% for homes ({f86['US_RES_p26']/10:.2f} cents).")
    A["q87"]["sentence"] = (f"Factories paid {f87['US_IND_p26']/10:.2f} cents a kWh from January to September 2026, {f87['US_IND_pct']:+.1f}% on 2025; businesses {f87['US_COM_pct']:+.1f}%, homes {f87['US_RES_pct']:+.1f}%.")
    for qid, nm in (("q86", "US_COM"), ("q87", "US_IND")):
        pass

    # ---------------- q88: since 2020, the household price by state
    y20 = [f"2020-{i:02d}-01T00:00:00Z" for i in range(1, 13)]; y25 = [f"2025-{i:02d}-01T00:00:00Z" for i in range(1, 13)]
    sts = sorted(s for s in rp.st.unique() if isinstance(s, str) and len(s) == 2)
    rows = []; spec = []; ok = []
    for st in sts:
        a = weighted(st, "RES", y20, "20"); b = weighted(st, "RES", y25, "25")
        if a is None or b is None:
            continue
        ok.append(st); rows += a + b; spec += wspec(st, "RES", ["20", "25"])
    f = answer("q88", "Since 2020, in which state has the household price of electricity risen most, and where least?", "", spec, rows, ["eia_retail_electricity_prices", "eia_retail_sales_monthly"],
               "Household (residential) price (the table holds USD/MWh; a tenth of it is cents a kWh), the whole of 2020 against the whole of 2025, each month weighted by households' use that month; cents of each year, not adjusted for inflation (prices in general rose about a fifth over these years, a figure this warehouse does not hold). DC is counted with the states.")
    pc = {s: f[f"{s}_RES_pct"] for s in ok if s != "US"}
    od = sorted(pc, key=pc.get)
    A["q88"]["figures"].update({"most": od[-1], "second": od[-2], "third": od[-3], "least": od[0], "second_least": od[1], "n_places": len(pc),
                                "n_over_50": sum(1 for v in pc.values() if v > 50)})
    A["q88"]["sentence"] = (f"Most in {od[-1]} ({pc[od[-1]]:+.0f}%), then {od[-2]} ({pc[od[-2]]:+.0f}%) and {od[-3]} ({pc[od[-3]]:+.0f}%), 2025 against 2020; least in {od[0]} ({pc[od[0]]:+.0f}%) "
                            f"and {od[1]} ({pc[od[1]]:+.0f}%). The US: {f['US_RES_pct']:+.0f}%, from {f['US_RES_p20']/10:.2f} to {f['US_RES_p25']/10:.2f} cents a kWh, before inflation.")

    # ---------------- q89: refused
    refuse("q89", "Is gasoline dearer on the West Coast than in the rest of the country, and by how much this year?",
           "Refused from the table read: eia_retail_fuel_prices holds only three US-wide weekly series (regular gasoline, all grades, diesel). This refusal was wrong to say no regional price is held: eia_regional_retail_fuel_prices holds weekly prices by region, state and city, and Part H answers the question from it as q106 (found 15 December 2026, 14:31 UTC).",
           ["eia_retail_fuel_prices"])

    # ---------------- q90: heating oil and propane, October
    T = "eia_heating_fuel_prices_weekly"
    hf = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    rows = []; spec = []
    for code, nm in (("W_EPD2F_PRS_NUS_DPG", "oil"), ("W_EPLLPA_PRS_NUS_DPG", "propane")):
        x = hf[hf.entity == f"eia_heating_price:{code}"].sort_values("ts_utc")
        for r in x.itertuples():
            d = r.ts_utc[:10]
            for y in ("2025", "2026"):
                if f"{y}-10-01" <= d <= f"{y}-10-21":
                    rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{nm}{y[2:]}", d))
            if "2025-10-01" <= d <= "2026-03-31":
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{nm}_w", d))
            if d[5:7] == "10" and d[8:10] <= "21" and "2012" <= d[:4] <= "2024":
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{nm}{d[2:4]}", d))
        spec += [["mean", f"{nm}26", f"{nm}26"], ["mean", f"{nm}25", f"{nm}25"], ["pct", f"{nm}_pct", f"{nm}26", f"{nm}25"], ["count", f"{nm}26_weeks", f"{nm}26"],
                 ["mean", f"{nm}_winter", f"{nm}_w"], ["count", f"{nm}_winter_weeks", f"{nm}_w"]]
        spec += [["mean", f"{nm}{y:02d}", f"{nm}{y:02d}"] for y in range(12, 25)]
    f = answer("q90", "Did heating oil and propane get dearer this winter than last?", "", spec, rows, [T],
               "EIA's State Heating Oil and Propane Program, US residential price with delivery, dollars a gallon. EIA surveys it from October to March only; the table's last week is 19 October 2026, so 'this winter' is its first three weeks (5, 12 and 19 October 2026) against the same weeks of 2025 (6, 13 and 20 October). Last winter is October 2025 to March 2026.")
    octs = {y: f[f"oil{y % 100:02d}"] for y in range(2012, 2027)}
    od = sorted(octs, key=lambda y: -octs[y])
    A["q90"]["figures"].update({"oil_oct_rank_2026": od.index(2026) + 1, "oil_oct_next_year": str(od[1] if od[0] == 2026 else od[0]), "oil_oct_years": len(octs)})
    A["q90"]["sentence"] = (f"Heating oil yes, propane a little: in the first three weeks of October 2026 heating oil cost ${f['oil26']:.2f} a gallon, {f['oil_pct']:+.1f}% on the same weeks of 2025, "
                            f"and propane ${f['propane26']:.2f}, {f['propane_pct']:+.1f}%. Of the Octobers from 2012, heating oil's 2026 ranks {od.index(2026) + 1} (next {od[1] if od[0] == 2026 else od[0]}, ${octs[od[1] if od[0] == 2026 else od[0]]:.2f}). "
                            f"Last winter's average (October to March): heating oil ${f['oil_winter']:.2f}, propane ${f['propane_winter']:.2f}. EIA's survey after 19 October is not in the warehouse.")

    # ================= M. Building and closing
    T = "eia860m_operating_generators"
    g = read(T, usecols=["entity_id", "name", "state", "technology_group", "technology", "capacity_mw", "operating_year", "operating_month", "plant_id", "planned_retirement_date", "vintage"])
    vint = g.vintage.max()
    n = g[g.operating_year.isin([2020, 2025, 2026]) & (g.operating_month <= 10)].copy()
    n["ym"] = n.operating_year.astype(int).astype(str) + "-" + n.operating_month.astype(int).map("{:02d}".format)

    def grow(x, role, tab=T):
        return [row(tab, r.entity_id, "capacity_mw (nameplate)", r.ym + "-01T00:00:00Z", r.capacity_mw, role, f"{r.state} {r.name}") for r in x.itertuples()]

    rows = grow(n[(n.technology_group == "wind") & (n.operating_year == 2026)], "w26") + grow(n[(n.technology_group == "wind") & (n.operating_year == 2025)], "w25")
    spec = [["sum", "wind26_mw", "w26"], ["sum", "wind25_mw", "w25"], ["pct", "wind_pct", "wind26_mw", "wind25_mw"], ["count", "wind26_units", "w26"], ["count", "wind25_units", "w25"],
            ["max", "wind26_largest_mw", "w26"], ["argmax", "wind26_largest", "w26"]]
    f = answer("q91", "How much new wind was switched on in 2026, against 2025?", "", spec, rows, [T],
               f"EIA-860M ({vint} edition), wind generators that began operating January to October of each year, nameplate MW. A unit switched on and retired since is not counted. A wind farm is often listed as one or a few generators.")
    A["q91"]["sentence"] = (f"{f['wind26_mw']/1e3:.1f} GW from January to October 2026, against {f['wind25_mw']/1e3:.1f} GW in the same months of 2025 ({f['wind_pct']:+.0f}%). The largest: {f['wind26_largest']} ({f['wind26_largest_mw']:.0f} MW).")

    pr = g[g.planned_retirement_date.fillna("").str.startswith("2027")].copy()
    rows = [row(T, r.entity_id, "capacity_mw (nameplate), planned retirement " + str(r.planned_retirement_date)[:7], str(r.planned_retirement_date)[:7] + "-01T00:00:00Z",
                r.capacity_mw, f"r_{r.technology_group}", f"{r.state} {r.name}") for r in pr.itertuples()]
    rows += [dict(x, role="r_all") for x in rows]
    groups = sorted(pr.technology_group.unique())
    spec = [["sum", "all_mw", "r_all"], ["count", "all_units", "r_all"], ["max", "largest_mw", "r_all"], ["argmax", "largest", "r_all"]]
    for gg in groups:
        spec += [["sum", f"{gg}_mw", f"r_{gg}"], ["count", f"{gg}_units", f"r_{gg}"], ["share", f"{gg}_share_pct", f"{gg}_mw", "all_mw"]]
    TR = "eia860m_retired_generators"
    rt = read(TR, usecols=["entity_id", "name", "state", "technology_group", "capacity_mw", "retirement_date", "vintage"])
    rt26 = rt[rt.retirement_date.fillna("").str[:7].between("2026-01", "2026-10")]
    rows += [row(TR, r.entity_id, "capacity_mw (nameplate), retired " + str(r.retirement_date)[:7], str(r.retirement_date)[:7] + "-01T00:00:00Z", r.capacity_mw, "ret26", f"{r.state} {r.name}") for r in rt26.itertuples()]
    spec += [["sum", "ret26_mw", "ret26"]]
    f = answer("q92", "Which power plants are planned to close in 2027, and how much coal is among them?", "", spec, rows, [T, TR],
               f"EIA-860M ({vint} edition): operating generators with a planned retirement date in 2027, as their owners reported it to EIA; plans change and are often put off. Against: generators retired January to October 2026 (the Retired sheet).")
    coal = f.get("coal_mw", 0.0); gas = f.get("natural_gas_mw", 0.0)
    A["q92"]["figures"].update({"coal_mw_all": coal, "groups": ", ".join(groups)})
    A["q92"]["sentence"] = (f"{f['all_mw']/1e3:.1f} GW in {int(f['all_units'])} generators are planned to close in 2027, {coal/1e3:.1f} GW of it coal ({coal/f['all_mw']*100:.0f}%) and {gas/1e3:.1f} GW gas; "
                            f"the largest is {f['largest']} ({f['largest_mw']:.0f} MW). From January to October 2026, {f['ret26_mw']/1e3:.1f} GW closed.")

    TP = "eia860m_planned_generators"
    pl = read(TP, usecols=["entity_id", "name", "state", "technology_group", "capacity_mw", "status", "planned_operation_date", "vintage"])
    p27 = pl[pl.planned_operation_date.fillna("").str.startswith("2027")]
    rows = [row(TP, r.entity_id, f"capacity_mw (nameplate), {r.status}", str(r.planned_operation_date)[:7] + "-01T00:00:00Z", r.capacity_mw, f"p_{r.technology_group}", f"{r.state} {r.name}") for r in p27.itertuples()]
    rows += [dict(x, role="p_all") for x in rows]
    rows += [dict(x, role="p_uc") for x in rows if x["role"] == "p_all" and "under_construction" in x["variable"]]
    a26 = n[n.operating_year == 2026]
    rows += grow(a26, "a26")
    pg = sorted(p27.technology_group.unique())
    spec = [["sum", "all_mw", "p_all"], ["count", "all_units", "p_all"], ["sum", "uc_mw", "p_uc"], ["share", "uc_share_pct", "uc_mw", "all_mw"], ["sum", "added26_mw", "a26"]]
    for gg in pg:
        spec += [["sum", f"{gg}_mw", f"p_{gg}"], ["share", f"{gg}_share_pct", f"{gg}_mw", "all_mw"]]
    f = answer("q93", "How much new generating capacity is planned to switch on in 2027, and which source leads?", "", spec, rows, [TP, T],
               f"EIA-860M ({vint} edition), the Planned sheet: generators with a planned operation date in 2027, whatever their stage (from planned to nearly built), nameplate MW. Plans slip: what was planned for a year is rarely all built in it. Against: generators that began operating January to October 2026.")
    rk = sorted(pg, key=lambda x: -f[f"{x}_mw"])
    A["q93"]["figures"].update({"first": rk[0], "second": rk[1], "third": rk[2]})
    A["q93"]["sentence"] = (f"{f['all_mw']/1e3:.1f} GW is planned for 2027 ({f['uc_share_pct']:.0f}% of it under construction), against {f['added26_mw']/1e3:.1f} GW switched on from January to October 2026. "
                            f"{rk[0]} leads ({f[rk[0]+'_mw']/1e3:.1f} GW, {f[rk[0]+'_share_pct']:.0f}%), then {rk[1]} ({f[rk[1]+'_mw']/1e3:.1f} GW) and {rk[2]} ({f[rk[2]+'_mw']/1e3:.1f} GW).")

    rows = grow(n[n.operating_year == 2026], "u26") + grow(n[n.operating_year == 2025], "u25")
    lab = {r.entity_id: r.technology for r in n.itertuples()}
    for r in rows:
        r["label"] = r["label"] + " (" + str(lab[r["entity"]]) + ")"
    spec = [["max", "largest26_mw", "u26"], ["argmax", "largest26", "u26"], ["max", "largest25_mw", "u25"], ["argmax", "largest25", "u25"], ["count", "units26", "u26"]]
    f = answer("q94", "What was the largest single generator switched on in 2026, and what is it?", "", spec, rows, [T],
               f"EIA-860M ({vint} edition), generators that began operating January to October of each year, nameplate MW of each generator. A plant may have several generators, and EIA may list a whole wind or solar farm as one.")
    A["q94"]["sentence"] = (f"{f['largest26']}, {f['largest26_mw']:.0f} MW, the largest of {int(f['units26'])} generators switched on from January to October 2026; in 2025: {f['largest25']}, {f['largest25_mw']:.0f} MW.")

    rows = grow(n[(n.technology_group == "solar") & (n.operating_year == 2026)], "s26") + grow(n[(n.technology_group == "solar") & (n.operating_year == 2020)], "s20")
    spec = [["mean", "mean26_mw", "s26"], ["mean", "mean20_mw", "s20"], ["count", "units26", "s26"], ["count", "units20", "s20"], ["sum", "sum26_mw", "s26"], ["sum", "sum20_mw", "s20"],
            ["ratio", "size_ratio", "mean26_mw", "mean20_mw"]]
    big = lambda y: int(((n.technology_group == "solar") & (n.operating_year == y) & (n.capacity_mw >= 100)).sum())
    f = answer("q95", "Are new solar farms getting bigger?", "", spec, rows, [T],
               f"EIA-860M ({vint} edition), solar generators that began operating January to October of 2026 and of 2020, nameplate MW. EIA lists a solar farm as one or a few generators, so this is the size of a generator, near the size of a farm. Only farms of 1 MW and up are in the inventory.")
    s26 = n[(n.technology_group == "solar") & (n.operating_year == 2026)].capacity_mw; s20 = n[(n.technology_group == "solar") & (n.operating_year == 2020)].capacity_mw
    A["q95"]["figures"].update({"median26_mw": float(s26.median()), "median20_mw": float(s20.median()), "units26_100mw": big(2026), "units20_100mw": big(2020)})
    A["q95"]["sentence"] = (f"Yes: a solar generator switched on from January to October 2026 averaged {f['mean26_mw']:.0f} MW, {f['size_ratio']:.1f} times the {f['mean20_mw']:.0f} MW of 2020's; "
                            f"{big(2026)} of {int(f['units26'])} were 100 MW or more, against {big(2020)} of {int(f['units20'])} in 2020.")

    # ================= N. The year on the grid
    # ---------------- q96: CAISO, batteries against gas at 7 pm
    rows = []
    for TC in ("caiso_fuel_supply_history", "caiso_fuel_supply"):
        c = read(TC, usecols=["entity", "variable", "ts_utc", "value"])
        c = c[c.variable.isin(["batteries_mw", "natural_gas_mw"]) & (c.ts_utc >= "2025-01-01")]
        if TC == "caiso_fuel_supply_history":
            c = c[c.ts_utc < "2025-06-01T07:00:00Z"]
        pv = c.pivot_table(index="ts_utc", columns="variable", values="value", aggfunc="first").dropna()
        loc = pd.to_datetime(pv.index, utc=True).tz_convert(PT)
        pv = pv[(loc.hour == 19)]
        loc = pd.to_datetime(pv.index, utc=True).tz_convert(PT)
        for (ts, r), L in zip(pv.iterrows(), loc):
            d = L.strftime("%Y-%m-%d")
            if d[5:] > "12-13":
                continue
            y = d[2:4]
            rows.append(row(TC, "caiso:ISO", "batteries_mw", ts, r.batteries_mw, f"bat{y}", d))
            rows.append(row(TC, "caiso:ISO", "natural_gas_mw", ts, r.natural_gas_mw, f"gas{y}", d))
            if r.batteries_mw > r.natural_gas_mw:
                rows.append(row(TC, "caiso:ISO", "batteries_mw", ts, r.batteries_mw, f"win{y}", d))
    spec = [["count", "days26", "bat26"], ["count", "days25", "bat25"], ["count", "win26", "win26"], ["count", "win25", "win25"],
            ["mean", "bat26_mw", "bat26"], ["mean", "gas26_mw", "gas26"], ["mean", "bat25_mw", "bat25"], ["mean", "gas25_mw", "gas25"], ["max", "bat26_max_mw", "bat26"], ["argmax", "bat26_max_day", "bat26"]]
    f = answer("q96", "On how many days of 2026 did California's batteries give more power than its gas plants at the evening peak?", "", spec, rows, ["caiso_fuel_supply_history", "caiso_fuel_supply"],
               "CAISO's supply by fuel, the hour from 7 pm to 8 pm Pacific each day (the hour of the evening ramp after sunset), hourly averages of the five-minute figures; 1 January to 13 December of each year. Batteries' output is net of charging. Gas plants are those inside CAISO; imports are not counted as gas.")
    A["q96"]["sentence"] = (f"On {int(f['win26'])} of {int(f['days26'])} days from 1 January to 13 December 2026, against {int(f['win25'])} of {int(f['days25'])} in the same days of 2025. "
                            f"Between 7 and 8 pm batteries gave {f['bat26_mw']/1e3:.1f} GW on average in 2026 and gas plants {f['gas26_mw']/1e3:.1f} GW (2025: {f['bat25_mw']/1e3:.1f} and {f['gas25_mw']/1e3:.1f}).")

    # ---------------- q97: wind's best month against coal
    T = "state_generation_mix_monthly"
    m = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    m = m[m.entity == "eia:US"]
    W = m[m.variable == "net_generation_wind_mwh"].set_index("ts_utc").value; C = m[m.variable == "net_generation_coal_mwh"].set_index("ts_utc").value
    best = W.idxmax()
    rows = [row(T, "eia:US", "net_generation_wind_mwh", t, v, "wind", t[:7]) for t, v in W.items()]
    rows += [row(T, "eia:US", "net_generation_coal_mwh", best, C[best], "coal_best", best[:7]), row(T, "eia:US", "net_generation_wind_mwh", best, W[best], "wind_best", best[:7])]
    both = sorted(set(W.index) & set(C.index))
    rows += [row(T, "eia:US", "net_generation_wind_mwh", t, W[t], "wind_beat", t[:7]) for t in both if W[t] > C[t]]
    rows += [row(T, "eia:US", "net_generation_wind_mwh", t, W[t], "wind_beat_26", t[:7]) for t in both if W[t] > C[t] and t >= "2026"]
    rows += [row(T, "eia:US", "net_generation_wind_mwh", t, W[t], "m26", t[:7]) for t in both if t >= "2026"]
    spec = [["max", "wind_best_mwh", "wind"], ["argmax", "wind_best_month", "wind"], ["val", "coal_that_month_mwh", "coal_best"], ["val", "wind_that_month_mwh", "wind_best"],
            ["pct", "wind_vs_coal_pct", "wind_that_month_mwh", "coal_that_month_mwh"], ["count", "months_wind_beat", "wind_beat"]]
    if any(r["role"] == "wind_beat_26" for r in rows):
        spec += [["count", "months_wind_beat_26", "wind_beat_26"]]
    spec += [["count", "months_26", "m26"]]
    f = answer("q97", "How much did the country's wind farms make in their best month, against coal in that month?", "", spec, rows, [T],
               "US net generation by source, monthly, EIA; from January 2001 to September 2026, the newest month held.")
    wb = [r["label"] for r in rows if r["role"] == "wind_beat"]
    A["q97"]["figures"].update({"months_wind_beat_list": ", ".join(wb), "months_wind_beat_26_n": f.get("months_wind_beat_26", 0)})
    A["q97"]["sentence"] = (f"Its best month was {f['wind_best_month']}: {f['wind_best_mwh']/1e6:.1f} million MWh, against coal's {f['coal_that_month_mwh']/1e6:.1f} million that month ({f['wind_vs_coal_pct']:+.0f}%). "
                            f"Wind has beaten coal in {int(f['months_wind_beat'])} months since 2001" + (": " + ", ".join(wb) if wb else "") + ".")

    # ---------------- q98: the large grid areas' growth
    T = "eia930_daily_demand"
    ba = dd.copy(); ba["day"] = ba.ts_utc.str[:10]
    dmax = er.index.max()[:10][5:]
    sel = ba[(ba.day.str[5:] <= "12-13") & ba.day.str[:4].isin(["2025", "2026"])]
    REG = {"eia930:CAL", "eia930:CAR", "eia930:CENT", "eia930:FLA", "eia930:MIDA", "eia930:MIDW", "eia930:NE", "eia930:NW", "eia930:NY", "eia930:SE", "eia930:SW", "eia930:TEN", "eia930:TEX", "eia930:US48"}
    u48 = sel[sel.entity == "eia930:US48"]
    common = set(u48[u48.day.str.startswith("2025")].day.str[5:]) & set(u48[u48.day.str.startswith("2026")].day.str[5:])
    sel = sel[sel.day.str[5:].isin(common)]
    rows = []; spec = []; big_bas = []
    for e, x in sel.groupby("entity"):
        if e in REG:
            continue
        md = set(x[x.day.str.startswith("2025")].day.str[5:]) & set(x[x.day.str.startswith("2026")].day.str[5:]) & common
        y25 = x[x.day.str.startswith("2025") & x.day.str[5:].isin(md)]; y26 = x[x.day.str.startswith("2026") & x.day.str[5:].isin(md)]
        if len(md) < 340 or len(y25) != len(md) or len(y26) != len(md) or y25.value.sum() < 50e6:
            continue
        b = e.split(":")[1]; big_bas.append(b)
        rows += [row(T, e, "demand_mwh", r.ts_utc, r.value, f"{b}_26", r.day) for r in y26.itertuples()]
        rows += [row(T, e, "demand_mwh", r.ts_utc, r.value, f"{b}_25", r.day) for r in y25.itertuples()]
        spec += [["sum", f"{b}_26_mwh", f"{b}_26"], ["sum", f"{b}_25_mwh", f"{b}_25"], ["pct", f"{b}_pct", f"{b}_26_mwh", f"{b}_25_mwh"]]
    us = sel[sel.entity == "eia930:US48"]
    rows += [row(T, "eia930:US48", "demand_mwh", r.ts_utc, r.value, f"US48_{r.day[2:4]}", r.day) for r in us.itertuples()]
    spec += [["sum", "US48_26_mwh", "US48_26"], ["sum", "US48_25_mwh", "US48_25"], ["pct", "US48_pct", "US48_26_mwh", "US48_25_mwh"]]
    f = answer("q98", "Which grid area's demand grew most from 2025 to 2026, of the large ones?", "", spec, rows, [T],
               "EIA-930 balancing areas with at least 50 million MWh in the days counted of 2025; EIA's daily totals, 1 January to 13 December of each year, the same days in both years: 30 October, 5 and 6 November are missing from 2026 in the table and are left out of both. PJM covers 13 states and DC, Virginia among them; no Virginia-only figure is in EIA-930.")
    pc = {b: f[f"{b}_pct"] for b in big_bas}
    od = sorted(pc, key=pc.get, reverse=True)
    A["q98"]["figures"].update({"first": od[0], "second": od[1], "third": od[2], "last": od[-1], "n_areas": len(od), "areas": ", ".join(od)})
    A["q98"]["sentence"] = (f"Of the {len(od)} large areas, {od[0]} grew most ({pc[od[0]]:+.1f}%), then {od[1]} ({pc[od[1]]:+.1f}%) and {od[2]} ({pc[od[2]]:+.1f}%); PJM {pc.get('PJM', float('nan')):+.1f}%; "
                            f"the Lower 48 {f['US48_pct']:+.1f}%, 1 January to 13 December 2026 against the same days of 2025 ({len(common)} days, three missing from 2026 left out of both).")

    # ---------------- q99: ERCOT real-time above $1,000
    T = "ercot_hub_prices_daily"
    ep = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    ep = ep[(ep.entity == "ercot:HB_HUBAVG") & ep.variable.isin(["rt_max", "da_max"])]
    rows = []
    for r in ep.itertuples():
        d = r.ts_utc[:10]
        if d[:4] in ("2025", "2026") and d[5:] <= "12-13":
            k = r.variable[:2]; y = d[2:4]
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}{y}", d))
            if r.value > 1000:
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}{y}_k", d))
    spec = []
    for k in ("rt", "da"):
        for y in ("25", "26"):
            if any(r["role"] == f"{k}{y}_k" for r in rows):
                spec += [["count", f"{k}{y}_days", f"{k}{y}_k"]]
            spec += [["max", f"{k}{y}_max", f"{k}{y}"], ["argmax", f"{k}{y}_max_day", f"{k}{y}"], ["count", f"{k}{y}_n", f"{k}{y}"]]
    f = answer("q99", "How often this year did Texas's real-time price pass $1,000, against 2025?", "", spec, rows, [T],
               "ERCOT's hub average (of its four trading hubs), the day's highest real-time price (a 15-minute interval) and highest day-ahead hour, USD/MWh, 1 January to 13 December of each year. Counted by day: a day with any interval over $1,000.")
    A["q99"]["sentence"] = (f"On {int(f.get('rt26_days', 0))} days of 2026 to 13 December, against {int(f.get('rt25_days', 0))} in the same days of 2025. The dearest real-time interval: ${f['rt26_max']:,.0f} on {f['rt26_max_day']} "
                            f"(2025: ${f['rt25_max']:,.0f} on {f['rt25_max_day']}).")

    # ---------------- q100: the cleanest and dirtiest day
    T = "carbon_intensity_daily"
    ci = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    ci = ci[(ci.entity == "eia930:US48") & (ci.variable == "intensity_generation")]
    lastci = ci.ts_utc.max()[:10]
    rows = []
    for r in ci.itertuples():
        d = r.ts_utc[:10]
        if d[:4] == "2026" or (d[:4] == "2025" and d[5:] <= lastci[5:]):
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"c{d[2:4]}", d))
        if d[:4] == "2025":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "c25full", d))
    spec = [["min", "min26", "c26"], ["argmin", "min26_day", "c26"], ["max", "max26", "c26"], ["argmax", "max26_day", "c26"], ["mean", "mean26", "c26"],
            ["min", "min25", "c25full"], ["argmin", "min25_day", "c25full"], ["max", "max25", "c25full"], ["argmax", "max25_day", "c25full"], ["mean", "mean25_same", "c25"],
            ["ratio", "max_over_min26", "max26", "min26"], ["pct", "mean_pct", "mean26", "mean25_same"]]
    f = answer("q100", "What was the cleanest day of 2026 on the whole US grid, in CO2 for each unit of power, and the dirtiest?", "", spec, rows, [T],
               f"Lower 48, kg of CO2 for each MWh generated, each day, as the ERW's carbon intensity method computes it from EIA-930 generation by fuel; 2026 to {lastci}, the newest day held. The year's mean is set against the same days of 2025.")
    A["q100"]["sentence"] = (f"Cleanest: {f['min26_day']}, {f['min26']:.0f} kg of CO2 a MWh; dirtiest: {f['max26_day']}, {f['max26']:.0f} kg ({f['max_over_min26']:.2f} times as much). "
                            f"2025's cleanest day: {f['min25_day']} ({f['min25']:.0f} kg); dirtiest: {f['max25_day']} ({f['max25']:.0f} kg). The 2026 average, {f['mean26']:.0f} kg, is {f['mean_pct']:+.1f}% on the same days of 2025.")

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_g.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
                 f"# Careful: {a['careful']}"]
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
    out = {"built": pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%dT%H:%M:%SZ"), "tables": meta, "answers": [A[k] for k in IDS]}
    with open(os.path.join(HERE, "answersG.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


if __name__ == "__main__":
    main()
