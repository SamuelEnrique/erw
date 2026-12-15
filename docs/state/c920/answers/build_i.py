"""Chain 920, Part I, route 1: answer the twenty questions of questions_i.md (q121 to q140) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q121.csv to q140.csv,
their .py and .do files, and answersI.json beside this file. Reads warehouse/output read-only; every table read
has the verdict public in docs/licenses.md ("Public now").
Usage: python build_i.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(121, 141)]
ET = "America/New_York"
STATES = ['AK', 'AL', 'AR', 'AZ', 'CA', 'CO', 'CT', 'DC', 'DE', 'FL', 'GA', 'HI', 'IA', 'ID', 'IL', 'IN', 'KS', 'KY', 'LA', 'MA', 'MD', 'ME', 'MI', 'MN', 'MO', 'MS',
          'MT', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA', 'VT', 'WA', 'WI', 'WV', 'WY']


def row(table, entity, variable, ts, value, role, label=""):
    return {"table": table, "entity": entity, "variable": variable, "ts_utc": ts, "value": float(value), "role": role, "label": str(label)}


def main():
    # ================= U. Prices at the turn of the year
    # ---------------- q121 and q122: crude oil and Henry Hub, daily spot prices, 2026 against the same days of 2025
    T = "eia_fuel_spot_prices"
    sp = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    last = sp[sp.ts_utc >= "2026-01-01"].ts_utc.max()
    md = last[5:10]
    rows = {"q121": [], "q122": []}
    KEY = {"eia:wti_cushing": ("q121", "wti"), "eia:brent": ("q121", "brent"), "eia:henry_hub": ("q122", "hh")}
    for r in sp.itertuples():
        y, d = r.ts_utc[:4], r.ts_utc[5:10]
        if y not in ("2025", "2026") or d > md:
            continue
        k = KEY[r.entity]
        rows[k[0]].append(row(T, r.entity, "spot_price", r.ts_utc, r.value, f"{k[1]}{y[2:]}", r.ts_utc[:10]))
    spec = []
    for c in ("wti", "brent"):
        spec += [["mean", f"{c}26", f"{c}26"], ["mean", f"{c}25", f"{c}25"], ["pct", f"{c}_pct", f"{c}26", f"{c}25"], ["count", f"{c}_days26", f"{c}26"], ["count", f"{c}_days25", f"{c}25"]]
    spec += [["max", "wti_max26", "wti26"], ["argmax", "wti_max26_day", "wti26"], ["min", "wti_min26", "wti26"], ["argmin", "wti_min26_day", "wti26"]]
    f = answer("q121", "What did a barrel of crude oil cost in 2026, against 2025?", "", spec, rows["q121"], [T],
               f"EIA daily spot prices, WTI at Cushing and Brent, dollars a barrel, trading days of 1 January to {last[:10]} in 2026 and in the same span of 2025; a mean of trading days. Not adjusted for inflation.")
    word = "Cheaper, not dearer" if f["wti_pct"] < 0 else "Dearer"
    A["q121"]["sentence"] = (f"{word}: from January to {last[:10]} a barrel of WTI crude averaged ${f['wti26']:.2f}, {f['wti_pct']:+.1f}% on the same days of 2025 (${f['wti25']:.2f}); Brent ${f['brent26']:.2f} ({f['brent_pct']:+.1f}%). "
                             f"WTI's dearest day was {f['wti_max26_day']} (${f['wti_max26']:.2f}), its cheapest {f['wti_min26_day']} (${f['wti_min26']:.2f}).")
    spec = [["mean", "hh26", "hh26"], ["mean", "hh25", "hh25"], ["pct", "hh_pct", "hh26", "hh25"], ["max", "hh_max26", "hh26"], ["argmax", "hh_max26_day", "hh26"],
            ["min", "hh_min26", "hh26"], ["argmin", "hh_min26_day", "hh26"], ["max", "hh_max25", "hh25"], ["argmax", "hh_max25_day", "hh25"], ["count", "hh_days26", "hh26"]]
    f = answer("q122", "What did natural gas cost at the main US trading hub in 2026, against 2025, and what was its dearest day?", "", spec, rows["q122"], [T],
               f"EIA daily spot price, Henry Hub natural gas, dollars a million Btu, trading days of 1 January to {last[:10]} in 2026 and in the same span of 2025. A wholesale price, not what homes pay. Not adjusted for inflation.")
    A["q122"]["sentence"] = (f"From January to {last[:10]} gas at Henry Hub averaged ${f['hh26']:.2f} a million Btu, {f['hh_pct']:+.1f}% on the same days of 2025 (${f['hh25']:.2f}). "
                             f"Its dearest day was {f['hh_max26_day']} (${f['hh_max26']:.2f}); in 2025, {f['hh_max25_day']} (${f['hh_max25']:.2f}).")

    # ---------------- q123: gasoline in the Christmas weeks against the summer, every whole year held
    T = "eia_retail_fuel_prices"
    gp = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    gp = gp[gp.entity == "eia:EMM_EPMR_PTE_NUS_DPG"]
    y0 = int(gp.ts_utc.min()[:4])
    rows = []; spec = []; yrs = []
    for y in range(y0, 2026):
        xs = gp[(gp.ts_utc >= f"{y}-12-15") & (gp.ts_utc <= f"{y}-12-31T23")]
        ss = gp[(gp.ts_utc >= f"{y}-06-01") & (gp.ts_utc <= f"{y}-08-31T23")]
        if len(xs) < 2 or len(ss) < 12:
            continue
        yrs.append(y)
        rows += [row(T, r.entity, "retail_price", r.ts_utc, r.value, f"x{y}", r.ts_utc[:10]) for r in xs.itertuples()]
        rows += [row(T, r.entity, "retail_price", r.ts_utc, r.value, f"s{y}", r.ts_utc[:10]) for r in ss.itertuples()]
        spec += [["mean", f"x{y}", f"x{y}"], ["mean", f"s{y}", f"s{y}"], ["pct", f"d{y}", f"x{y}", f"s{y}"]]
    f = answer("q123", "Is gasoline cheaper at Christmas than in summer, year after year?", "", spec, rows, [T],
               f"EIA weekly retail price of regular gasoline, US average, dollars a gallon: the weeks dated 15 to 31 December against the weeks of June to August of the same year, {yrs[0]} to {yrs[-1]}. Not adjusted for inflation.")
    cheaper = [y for y in yrs if f[f"d{y}"] < 0]
    A["q123"]["figures"].update({"years": len(yrs), "years_cheaper": len(cheaper), "first_year": yrs[0], "last_year": yrs[-1],
                                 "dearer_years": " ".join(str(y) for y in yrs if f[f"d{y}"] >= 0), "median_d": float(pd.Series([f[f"d{y}"] for y in yrs]).median())})
    g_ = A["q123"]["figures"]
    A["q123"]["sentence"] = (f"Usually: in {g_['years_cheaper']} of the {g_['years']} years from {yrs[0]} to {yrs[-1]}, regular gasoline cost less in the second half of December than in the summer months; the median gap was {g_['median_d']:+.1f}%. "
                             f"In 2025, ${f['x2025']:.2f} at Christmas against ${f['s2025']:.2f} in summer ({f['d2025']:+.1f}%). Dearer at Christmas: {g_['dearer_years'] or 'none'}.")

    # ---------------- q124: the household price of electricity by state, January to the latest month of 2026, weighted by sales
    T, T2 = "eia_retail_electricity_prices", "eia_retail_sales_monthly"
    rp = read(T, usecols=["entity", "variable", "ts_utc", "value"]); rp = rp[rp.entity.str.endswith(":RES")].copy(); rp["st"] = rp.entity.str.split(":").str[2]
    sl = read(T2, usecols=["entity", "variable", "ts_utc", "value"]); sl = sl[(sl.variable == "retail_sales") & sl.entity.str.endswith(":RES")].copy(); sl["st"] = sl.entity.str.split(":").str[2]
    lastm = min(rp[rp.st == "US"].ts_utc.max(), sl[sl.st == "US"].ts_utc.max())
    months = sorted(m for m in rp[(rp.st == "US") & (rp.ts_utc >= "2026-01-01")].ts_utc.unique() if m <= lastm)
    P = rp.pivot_table(index="ts_utc", columns="st", values="value", aggfunc="first"); S = sl.pivot_table(index="ts_utc", columns="st", values="value", aggfunc="first")
    rows = []; spec = []; held = []; miss = []
    for st in STATES + ["US"]:
        if st not in P.columns or st not in S.columns or any(pd.isna(P.loc[m, st]) or pd.isna(S.loc[m, st]) for m in months):
            miss.append(st); continue
        held.append(st)
        for m in months:
            rows += [row(T, f"eia:retail_price:{st}:RES", "retail_price x sales", m, float(P.loc[m, st]) * float(S.loc[m, st]), f"{st}_pq", st),
                     row(T2, f"eia:retail_sales:{st}:RES", "retail_sales", m, S.loc[m, st], f"{st}_q", st)]
        spec += [["sum", f"{st}_pq", f"{st}_pq"], ["sum", f"{st}_q", f"{st}_q"], ["ratio", f"{st}_p", f"{st}_pq", f"{st}_q"], ["scale", f"{st}_cents", f"{st}_p", 0.1]]
    f = answer("q124", "In which state is a kilowatt-hour dearest for a household this year, and in which cheapest, and by how much?", "", spec, rows, [T, T2],
               f"EIA-861M, average residential price (held in USD a MWh, shown in cents a kWh), January to {lastm[:7]} 2026, each month weighted by residential sales. Not reported for every month: {', '.join(miss) or 'none'}. Not adjusted for inflation.")
    c = {st: f[f"{st}_cents"] for st in held if st != "US"}
    od = sorted(c, key=lambda k: -c[k])
    A["q124"]["order"] = od; A["q124"]["missing"] = miss
    A["q124"]["figures"].update({"dearest": od[0], "cheapest": od[-1], "dearest_over_cheapest": c[od[0]] / c[od[-1]], "n_states": len(c)})
    A["q124"]["sentence"] = (f"From January to {MON[int(lastm[5:7]) - 1]} 2026 a household kWh cost most in {od[0]} ({c[od[0]]:.1f} cents), then {od[1]} ({c[od[1]]:.1f}) and {od[2]} ({c[od[2]]:.1f}); least in {od[-1]} ({c[od[-1]]:.1f}), "
                             f"{od[-2]} ({c[od[-2]]:.1f}) and {od[-3]} ({c[od[-3]]:.1f}). {od[0]} paid {c[od[0]] / c[od[-1]]:.1f} times {od[-1]}'s price; the US average was {f['US_cents']:.1f}.")

    # ================= V. How much we use
    # ---------------- q125 and q126: gasoline and propane supplied
    T = "eia_product_supplied_monthly"
    ps = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    g = ps[ps.entity == "eia_product_supplied:MGFUPUS2"]
    lm = g.ts_utc.max(); mm = lm[5:7]
    rows = [row(T, r.entity, "product_supplied", r.ts_utc, r.value, f"g{r.ts_utc[2:4]}", r.ts_utc[:7]) for r in g.itertuples() if r.ts_utc[:4] in ("2019", "2024", "2025", "2026") and r.ts_utc[5:7] <= mm]
    spec = [["mean", f"g{y}", f"g{y}"] for y in ("19", "24", "25", "26")] + [["pct", "g26_vs25", "g26", "g25"], ["pct", "g26_vs19", "g26", "g19"], ["count", "months26", "g26"]]
    f = answer("q125", "Did Americans buy more gasoline in 2026 than in 2025?", "", spec, rows, [T],
               f"EIA, product supplied of finished motor gasoline, US, thousand barrels a day, the months of January to {lm[:7]} of each year, a mean of months. Product supplied is EIA's measure of what is used.")
    A["q125"]["sentence"] = (f"From January to {lm[:7]} the US used {f['g26']:,.0f} thousand barrels of gasoline a day, {f['g26_vs25']:+.1f}% on the same months of 2025 and {f['g26_vs19']:+.1f}% on 2019, before the pandemic.")
    p_ = ps[ps.entity == "eia_product_supplied:MPRUPUS2"]
    pl = p_.ts_utc.max(); y1 = int(pl[:4])
    rows = []
    for r in p_.itertuples():
        y, m = int(r.ts_utc[:4]), int(r.ts_utc[5:7])
        if y1 - 4 <= y <= y1 and m in (12, 1, 2):
            rows.append(row(T, r.entity, "product_supplied", r.ts_utc, r.value, "winter", r.ts_utc[:7]))
        if y1 - 4 <= y <= y1 and m in (6, 7, 8):
            rows.append(row(T, r.entity, "product_supplied", r.ts_utc, r.value, "summer", r.ts_utc[:7]))
    spec = [["mean", "winter", "winter"], ["mean", "summer", "summer"], ["ratio", "winter_over_summer", "winter", "summer"], ["count", "n_winter", "winter"], ["count", "n_summer", "summer"],
            ["max", "max_month", "winter"], ["argmax", "max_month_label", "winter"]]
    f = answer("q126", "How much more propane does the country burn in winter than in summer?", "", spec, rows, [T],
               f"EIA, product supplied of propane and propylene, US, thousand barrels a day, {y1 - 4} to {y1}: December, January and February against June, July and August. The series held ends with {pl[:7]}: EIA's later months are not in this table. Propylene, a petrochemical feedstock, is in the figure.")
    A["q126"]["sentence"] = (f"About {f['winter_over_summer']:.1f} times as much: from {y1 - 4} to {y1} the US used {f['winter']:,.0f} thousand barrels of propane and propylene a day in the winter months, against {f['summer']:,.0f} in summer. "
                             f"The busiest month was {f['max_month_label']} ({f['max_month']:,.0f}). The series held ends in {pl[:7]}.")

    # ---------------- q127: the busiest day of last winter against the median winter day, lower 48
    T = "eia930_daily_demand"
    dd = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    dd = dd[(dd.entity == "eia930:US48") & (dd.variable == "demand_mwh") & (dd.ts_utc >= "2025-12-01") & (dd.ts_utc < "2026-03-01")].sort_values("value")
    assert len(dd) == 90, len(dd)
    med = dd.iloc[44:46]   # 90 days: the median is the mean of the 45th and 46th
    rows = [row(T, r.entity, "demand_mwh", r.ts_utc, r.value, "day", r.ts_utc[:10]) for r in dd.itertuples()] + [row(T, r.entity, "demand_mwh", r.ts_utc, r.value, "mid", r.ts_utc[:10]) for r in med.itertuples()]
    spec = [["max", "max_mwh", "day"], ["argmax", "max_day", "day"], ["mean", "median_mwh", "mid"], ["pct", "max_vs_median_pct", "max_mwh", "median_mwh"], ["min", "min_mwh", "day"], ["argmin", "min_day", "day"], ["count", "days", "day"]]
    f = answer("q127", "How much more electricity did the country use on the busiest day of last winter than on an ordinary winter day?", "", spec, rows, [T],
               "EIA-930, daily demand of the lower 48 states (EIA's US48), MWh, the 90 days of 1 December 2025 to 28 February 2026; the ordinary day is the median of the 90 (the mean of the 45th and 46th). EIA's days are its own (local time of each area).")
    A["q127"]["sentence"] = (f"{f['max_vs_median_pct']:.0f}% more: the lower 48's busiest day of last winter, {f['max_day']}, used {f['max_mwh']/1e6:.1f} million MWh, against {f['median_mwh']/1e6:.1f} million on the median winter day. "
                             f"The quietest was {f['min_day']} ({f['min_mwh']/1e6:.1f} million).")

    # ---------------- q128: a home's electricity, month by month, 2025
    T = "eia_retail_sales_monthly"
    rs = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    rs = rs[rs.entity.isin(["eia:retail_sales:US:RES", "eia:customers:US:RES"]) & (rs.ts_utc >= "2025-01-01") & (rs.ts_utc < "2026-01-01")]
    rows = []; spec = []
    for r in rs.itertuples():
        m = r.ts_utc[5:7]
        if r.variable == "retail_sales":
            rows.append(row(T, r.entity, "retail_sales x 1000 (MWh to kWh)", r.ts_utc, r.value * 1000, f"kwh{m}", r.ts_utc[:7]))
        else:
            rows.append(row(T, r.entity, "customers", r.ts_utc, r.value, f"cust{m}", r.ts_utc[:7]))
    for m in [f"{i:02d}" for i in range(1, 13)]:
        spec += [["val", f"kwh{m}", f"kwh{m}"], ["val", f"cust{m}", f"cust{m}"], ["ratio", f"per{m}", f"kwh{m}", f"cust{m}"]]
    spec += [["ratio", "jul_over_dec", "per07", "per12"]]
    f = answer("q128", "Does the average home use more electricity in December or in July?", "", spec, rows, [T],
               "EIA-861M, residential retail sales (held in MWh, shown in kWh) divided by residential customers, US, each month of 2025. A month's sales follow meter reads, so they lag the weather a little.")
    per = {m: f[f"per{m}"] for m in [f"{i:02d}" for i in range(1, 13)]}
    od = sorted(per, key=lambda k: -per[k])
    A["q128"]["figures"].update({"top_month": od[0], "low_month": od[-1]}); A["q128"]["order"] = od
    big, small = ("July", "December") if per["07"] > per["12"] else ("December", "July")
    A["q128"]["sentence"] = (f"{big}: in 2025 the average US home used {per['07']:,.0f} kWh in July against {per['12']:,.0f} in December. "
                             f"The most was {MON[int(od[0]) - 1]} ({per[od[0]]:,.0f}), the least {MON[int(od[-1]) - 1]} ({per[od[-1]]:,.0f}); January used {per['01']:,.0f}.")

    # ================= W. Homes
    # ---------------- q129: heating against air conditioning, RECS 2020
    T = "eia_recs_households"
    rc = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_table"])
    rc = rc[rc.entity == "recs:all"]
    rows = []
    for r in rc.itertuples():
        if r.x_table == "CE4.11" and r.variable.endswith("_space_heating"):
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "heat", r.variable[len("expenditure_"):-len("_space_heating")]))
        if r.x_table == "CE4.11" and r.variable == "expenditure_electricity_air_conditioning":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "ac", "electricity"))
        if r.x_table == "CE4.11" and r.variable == "expenditure_total":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "tot", "all"))
        if r.x_table == "CE4.1" and r.variable == "housing_units":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "hu", "homes"))
    spec = [["sum", "heat_usd", "heat"], ["val", "ac_usd", "ac"], ["val", "tot_usd", "tot"], ["val", "homes", "hu"], ["ratio", "heat_over_ac", "heat_usd", "ac_usd"],
            ["ratio", "heat_per_home", "heat_usd", "homes"], ["ratio", "ac_per_home", "ac_usd", "homes"], ["share", "heat_share", "heat_usd", "tot_usd"], ["share", "ac_share", "ac_usd", "tot_usd"], ["count", "heat_fuels", "heat"]]
    f = answer("q129", "What does the average household spend on heating, against air conditioning?", "", spec, rows, [T],
               "EIA, Residential Energy Consumption Survey 2020 (tables CE4.11 and CE4.1), all US homes: spending on space heating with electricity, natural gas, fuel oil and kerosene, and propane, against spending on electricity for air conditioning, per housing unit. Wood is not in the tables. A survey of 2020, in 2020 dollars.")
    A["q129"]["sentence"] = (f"Heating, by far: in EIA's 2020 survey American homes spent ${f['heat_usd']/1e9:.1f} billion heating (electricity, gas, fuel oil and propane), {f['heat_over_ac']:.1f} times the ${f['ac_usd']/1e9:.1f} billion they spent on air conditioning; "
                             f"about ${f['heat_per_home']:,.0f} a home against ${f['ac_per_home']:,.0f}. Heating was {f['heat_share']:.0f}% of home energy spending, cooling {f['ac_share']:.0f}%.")

    # ---------------- q130: home energy dollars, poorest and richest households, LEAD 2022
    T = "doe_lead_energy_burden"
    lb = read(T, usecols=["entity", "variable", "ts_utc", "value", "geo", "x_level"])
    lb = lb[(lb.x_level == "state") & lb.geo.str[3:].isin(STATES)]
    W = lb.pivot_table(index=["entity", "geo", "ts_utc"], columns="variable", values="value", aggfunc="first").reset_index()
    rows = []; spec = []
    for b in ("ami_0_30", "ami_30_60", "ami_60_80", "ami_80_100", "ami_100_150", "ami_150_up"):
        for _, r in W.iterrows():
            c_, i_, h_ = r.get(f"energy_cost_avg:{b}"), r.get(f"income_avg:{b}"), r.get(f"households:{b}")
            if pd.isna(c_) or pd.isna(i_) or pd.isna(h_):
                continue
            st = r["geo"][3:]
            rows += [row(T, r["entity"], f"energy_cost_avg:{b} x households:{b}", r["ts_utc"], c_ * h_, f"{b}_ch", st),
                     row(T, r["entity"], f"income_avg:{b} x households:{b}", r["ts_utc"], i_ * h_, f"{b}_ih", st),
                     row(T, r["entity"], f"households:{b}", r["ts_utc"], h_, f"{b}_h", st)]
            if b == "ami_0_30":
                rows += [row(T, r["entity"], f"energy_cost_avg:{b}", r["ts_utc"], c_, f"{st}_cost0", st), row(T, r["entity"], f"income_avg:{b}", r["ts_utc"], i_, f"{st}_inc0", st)]
                spec += [["val", f"{st}_cost0", f"{st}_cost0"], ["val", f"{st}_inc0", f"{st}_inc0"], ["share", f"{st}_burden0", f"{st}_cost0", f"{st}_inc0"]]
        spec += [["sum", f"{b}_ch", f"{b}_ch"], ["sum", f"{b}_ih", f"{b}_ih"], ["sum", f"{b}_h", f"{b}_h"], ["ratio", f"{b}_cost", f"{b}_ch", f"{b}_h"],
                 ["ratio", f"{b}_income", f"{b}_ih", f"{b}_h"], ["share", f"{b}_burden", f"{b}_ch", f"{b}_ih"], ["count", f"{b}_states", f"{b}_h"]]
    spec += [["ratio", "rich_over_poor_cost", "ami_150_up_cost", "ami_0_30_cost"], ["diff", "rich_minus_poor_cost", "ami_150_up_cost", "ami_0_30_cost"], ["ratio", "poor_over_rich_burden", "ami_0_30_burden", "ami_150_up_burden"]]
    f = answer("q130", "How many more dollars does the richest group of households spend on home energy than the poorest, and as a share of income?", "", spec, rows, [T],
               "DOE's Low-Income Energy Affordability Data (LEAD), 2022, state figures summed over the 50 states and DC, for each of LEAD's six brackets of income as a share of the area's median (under 30%, 30 to 60, 60 to 80, 80 to 100, 100 to 150, 150% and over). Average cost and income are each state's average times its households, summed, over the households; the burden is that cost over that income. Energy is electricity, gas and other home fuels.")
    A["q130"]["sentence"] = (f"Only ${f['rich_minus_poor_cost']:,.0f} more a year: in 2022 households at 150% of their area's median income and over spent ${f['ami_150_up_cost']:,.0f} on home energy, against ${f['ami_0_30_cost']:,.0f} for those under 30%. "
                             f"As a share of income, the poorest paid {f['ami_0_30_burden']:.1f}%, the richest {f['ami_150_up_burden']:.1f}%: {f['poor_over_rich_burden']:.0f} times as much.")
    bz = {st: f[f"{st}_burden0"] for st in STATES if f"{st}_burden0" in f}
    od = sorted(bz, key=lambda k: -bz[k]); A["q130"]["order"] = od
    A["q130"]["figures"].update({"burden0_top": od[0], "burden0_low": od[-1], "n_states_burden0": len(bz)})

    # ================= X. The power plants
    # ---------------- q131 and q132: coal and gas generators operating, EIA-860M
    T = "eia860m_operating_generators"
    og = read(T, usecols=["entity_id", "plant_id", "state", "technology", "nameplate_mw", "operating_year", "vintage", "name"])
    vint = og.vintage.max(); og = og[og.vintage == vint]
    ref = int(vint[:4])
    coal = og[og.technology == "Conventional Steam Coal"]
    GAS = ["Natural Gas Fired Combined Cycle", "Natural Gas Fired Combustion Turbine", "Natural Gas Steam Turbine", "Natural Gas Internal Combustion Engine"]
    gas = og[og.technology.isin(GAS)]
    rows = [row(T, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, "coal", f"{r.plant_id} {r.state}") for r in coal.itertuples()]
    spec = [["count", "coal_generators", "coal"], ["sum", "coal_mw", "coal"]]
    f = answer("q131", "How many coal power plants are still running in the US, and in how many states?", "", spec, rows, [T],
               f"EIA-860M of {vint}, operating generators whose technology is conventional steam coal; a plant is EIA's plant id; nameplate capacity. Units that burn coal only as a second fuel are not counted.")
    bys = coal.groupby("state").nameplate_mw.sum().sort_values(ascending=False)
    A["q131"]["figures"].update({"coal_plants": int(coal.plant_id.nunique()), "coal_states": int(coal.state.nunique()),
                                 "top_state": bys.index[0], "top_state_mw": float(bys.iloc[0]), "second_state": bys.index[1], "second_state_mw": float(bys.iloc[1])})
    g_ = A["q131"]["figures"]
    A["q131"]["sentence"] = (f"In EIA's list of {vint}, {g_['coal_plants']} coal power plants ({f['coal_generators']:.0f} coal units, {f['coal_mw']/1000:,.1f} GW) were still running, in {g_['coal_states']} states. "
                             f"The most coal capacity: {g_['top_state']} ({g_['top_state_mw']/1000:.1f} GW), then {g_['second_state']} ({g_['second_state_mw']/1000:.1f} GW).")
    rows = []
    for nm, d in (("coal", coal), ("gas", gas)):
        for r in d.itertuples():
            rows += [row(T, r.entity_id, "age x nameplate_mw", vint, (ref - int(r.operating_year)) * r.nameplate_mw, f"{nm}_am", r.operating_year),
                     row(T, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, f"{nm}_mw", r.operating_year),
                     row(T, r.entity_id, "operating_year", vint, r.operating_year, f"{nm}_year", f"{r.name}; {r.state}")]
    spec = [["sum", "coal_am", "coal_am"], ["sum", "coal_mw", "coal_mw"], ["ratio", "coal_age", "coal_am", "coal_mw"], ["sum", "gas_am", "gas_am"], ["sum", "gas_mw", "gas_mw"], ["ratio", "gas_age", "gas_am", "gas_mw"],
            ["min", "coal_oldest_year", "coal_year"], ["argmin", "coal_oldest", "coal_year"], ["max", "coal_newest_year", "coal_year"], ["argmax", "coal_newest", "coal_year"]]
    f = answer("q132", "How old is the average coal plant still running, against the average gas plant?", "", spec, rows, [T],
               f"EIA-860M of {vint}, operating generators: conventional steam coal, and natural gas combined cycle, combustion turbines, steam turbines and engines. Age is {ref} less the year the unit began operating, weighted by nameplate capacity.")
    A["q132"]["sentence"] = (f"About {f['coal_age']:.0f} years, against {f['gas_age']:.0f} for gas: weighted by size, the coal units still running in {vint[:4]} began operating {f['coal_age']:.0f} years ago on average, gas units {f['gas_age']:.0f}. "
                             f"The oldest coal unit dates from {f['coal_oldest_year']:.0f} ({f['coal_oldest']}); the newest from {f['coal_newest_year']:.0f} ({f['coal_newest']}).")

    # ---------------- q133 and q134: generation by state and source, EIA-923
    T = "eia_state_generation_monthly"
    sg = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    hy = sg[sg.entity == "eia:generation:US:HYC"]
    lm = hy.ts_utc.max(); mm = lm[5:7]
    hy = hy[hy.ts_utc.str[5:7] <= mm]
    cnt = hy.groupby(hy.ts_utc.str[:4]).size()
    yrs = [y for y in sorted(cnt.index) if cnt[y] == int(mm)]
    rows = [row(T, r.entity, "net_generation", r.ts_utc, r.value, f"h{r.ts_utc[:4]}", r.ts_utc[:7]) for r in hy.itertuples() if r.ts_utc[:4] in yrs]
    rows += [row(T, r.entity, "net_generation", r.ts_utc, r.value, "ten", r.ts_utc[:7]) for r in hy.itertuples() if "2016" <= r.ts_utc[:4] <= "2025"]
    spec = [["sum", f"h{y}", f"h{y}"] for y in yrs] + [["sum", "ten_sum", "ten"], ["scale", "ten_avg", "ten_sum", 0.1], ["pct", "h26_vs_avg", "h2026", "ten_avg"], ["pct", "h26_vs_25", "h2026", "h2025"]]
    f = answer("q133", "Did the country's dams make less electricity than usual this year?", "", spec, rows, [T],
               f"EIA-923, net generation from conventional hydroelectric plants, US, MWh, January to {lm[:7]} of each year from {yrs[0]}; 'usual' is the mean of the same months of 2016 to 2025. Pumped storage is not in it.")
    hv = {y: f[f"h{y}"] for y in yrs}
    rk = sorted(hv, key=lambda k: hv[k]).index("2026") + 1
    A["q133"]["figures"].update({"rank_low_2026": rk, "years": len(yrs), "lowest_year": min(hv, key=hv.get)})
    A["q133"]["sentence"] = (f"{'Less' if f['h26_vs_avg'] < 0 else 'More'}: from January to {lm[:7]} US dams made {f['h2026']/1e6:.1f} million MWh, {f['h26_vs_avg']:+.1f}% on the same months' average of 2016 to 2025 and {f['h26_vs_25']:+.1f}% on 2025. "
                             f"Of the {len(yrs)} years from {yrs[0]}, 2026 ranks {rk} from the lowest; the lowest was {A['q133']['figures']['lowest_year']}.")
    w = sg[(sg.ts_utc >= "2025-01-01") & (sg.ts_utc < "2026-01-01")].copy()
    w["st"] = w.entity.str.split(":").str[2]; w["src"] = w.entity.str.split(":").str[3]
    w = w[w.src.isin(["WND", "ALL"]) & w.st.isin(STATES + ["US"])]
    cnt = w.groupby(["st", "src"]).size()
    rows = [row(T, r.entity, "net_generation", r.ts_utc, r.value, f"{r.st}_{'w' if r.src == 'WND' else 'a'}", r.ts_utc[:7]) for r in w.itertuples()]
    spec = []
    for st in STATES + ["US"]:
        if cnt.get((st, "ALL"), 0) == 12:
            spec += [["sum", f"{st}_a", f"{st}_a"]]
            if cnt.get((st, "WND"), 0) == 12:
                spec += [["sum", f"{st}_w", f"{st}_w"], ["share", f"{st}_wind_pct", f"{st}_w", f"{st}_a"]]
    f = answer("q134", "Which state gets the largest share of its electricity from wind?", "", spec, rows, [T],
               "EIA-923, net generation by state, all sectors, the twelve months of 2025: wind against all sources. A state's generation is what its plants make, not what its people use: power crosses state lines.")
    ws = {st: f[f"{st}_wind_pct"] for st in STATES if f"{st}_wind_pct" in f}
    od = sorted(ws, key=lambda k: -ws[k]); A["q134"]["order"] = od
    A["q134"]["figures"].update({"top": od[0], "states_over_30": sum(1 for v in ws.values() if v > 30), "n_states": len(ws)})
    A["q134"]["sentence"] = (f"{od[0]}: in 2025 wind made {ws[od[0]]:.1f}% of the electricity generated in {od[0]}, then {od[1]} ({ws[od[1]]:.1f}%), {od[2]} ({ws[od[2]]:.0f}%) and {od[3]} ({ws[od[3]]:.0f}%); "
                             f"the US share was {f['US_wind_pct']:.1f}%. California: {ws.get('CA', float('nan')):.0f}%. Wind made over 30% in {A['q134']['figures']['states_over_30']} states.")

    # ================= Y. Clean and dirty
    # ---------------- q135: hours wind and sun made more than a third of the lower 48's power
    T = "eia930_region_fuel_hourly"
    acc = {}
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        ch = ch[(ch.ts_utc >= "2025-01-01T00:00:00Z")]
        if len(ch) == 0:
            continue
        ch = ch.assign(ws=ch.value.where(ch.variable.isin(["net_generation_wind_mw", "net_generation_solar_mw"]), 0.0), one=1)
        gsum = ch.groupby("ts_utc").agg(tot=("value", "sum"), ws=("ws", "sum"), n=("one", "sum"))
        for ts, tot, ws_, n in zip(gsum.index, gsum.tot, gsum.ws, gsum.n):
            a = acc.setdefault(ts, [0.0, 0.0, 0]); a[0] += tot; a[1] += ws_; a[2] += int(n)
    full = max(v[2] for v in acc.values())
    lastfull = max(ts for ts, v in acc.items() if v[2] == full and ts >= "2026")
    md = lastfull[5:]
    k25 = {ts[5:] for ts, v in acc.items() if ts[:4] == "2025" and v[2] == full and ts[5:] <= md}
    k26 = {ts[5:] for ts, v in acc.items() if ts[:4] == "2026" and v[2] == full}
    both = k25 & k26
    rows = []
    for ts, (tot, ws_, n) in sorted(acc.items()):
        y = ts[:4]
        if n != full or ts[5:] not in both or y not in ("2025", "2026"):
            continue
        sh = ws_ / tot
        rows.append(row(T, "eia930:lower48 (13 regions)", "hour held", ts, 1, f"all{y[2:]}", ts[:13]))
        if sh > 1 / 3:
            rows.append(row(T, "eia930:lower48 (13 regions)", "wind and solar share of net generation", ts, sh, f"hit{y[2:]}", ts[:13]))
        rows.append(row(T, "eia930:lower48 (13 regions)", "wind and solar share of net generation", ts, sh, f"sh{y[2:]}", ts[:13]))
    spec = [["count", "hours26", "hit26"], ["count", "hours25", "hit25"], ["count", "held26", "all26"], ["count", "held25", "all25"], ["ratio", "hours_ratio", "hours26", "hours25"],
            ["max", "max_share26", "sh26"], ["argmax", "max_share26_hour", "sh26"], ["max", "max_share25", "sh25"], ["mean", "mean_share26", "sh26"], ["mean", "mean_share25", "sh25"]]
    f = answer("q135", "For how many hours of 2026 did wind and sun make more than a third of the lower 48's power, against 2025?", "", spec, rows, [T],
               f"EIA-930, the 13 regions of the lower 48 states, hourly net generation by fuel: wind plus solar against all fuels (storage's net output included), UTC hours of 1 January to {lastfull[:13]}; only the calendar hours where every region reports every fuel ({full} rows an hour) in both 2025 and 2026, so both years count the same hours. Rooftop solar is not in EIA-930. The share is computed from the hourly rows here, a derived figure.")
    A["q135"]["sentence"] = (f"Of the {f['held26']:,.0f} hours of 2026 to {lastfull[:10]} held whole in both years, wind and sun made more than a third of the lower 48's power in {f['hours26']:,.0f}, against {f['hours25']:,.0f} in the same hours of 2025. "
                             f"Their best hour was {f['max_share26_hour']} UTC ({f['max_share26'] * 100:.0f}%); on average they made {f['mean_share26'] * 100:.0f}% (2025: {f['mean_share25'] * 100:.0f}%).")

    # ---------------- q136: CO2 from the lower 48's power plants, 2026 against 2025
    T = "eia930_all_emissions"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        parts.append(ch[(ch.entity == "eia930:US48") & (ch.variable == "co2_emissions_generated") & (ch.ts_utc >= "2025-01-01")])
    e = pd.concat(parts)
    le = e[e.ts_utc >= "2026"].ts_utc.max(); md = le[5:]
    e = e[e.ts_utc.str[5:] <= md]
    rows = [row(T, r.entity, "co2_emissions_generated", r.ts_utc, r.value, f"e{r.ts_utc[2:4]}", r.ts_utc[:13]) for r in e.itertuples()]
    spec = [["sum", "e26", "e26"], ["sum", "e25", "e25"], ["pct", "e_pct", "e26", "e25"], ["count", "hours26", "e26"], ["count", "hours25", "e25"]]
    f = answer("q136", "Did US power plants put out more CO2 in 2026 than in 2025?", "", spec, rows, [T],
               f"EIA-930's estimated CO2 emissions of generation, lower 48 (EIA's US48), tonnes, UTC hours of 1 January to {le[:13]} in each year. EIA's estimate from fuel and generation, not measured at the stack.")
    A["q136"]["sentence"] = (f"{'More' if f['e_pct'] > 0 else 'Less'}: from January to {le[:10]} the lower 48's power plants put out {f['e26']/1e6:,.0f} million tonnes of CO2, {f['e_pct']:+.1f}% on the same span of 2025 ({f['e25']/1e6:,.0f} million), by EIA's estimate.")

    # ================= Z. Money, markets and the world
    # ---------------- q137: net imports of oil and products
    T = "eia_net_imports_monthly"
    ni = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    K = {"eia_net_imports:MTTNTUS2": "t", "eia_net_imports:MCRNTUS2": "c", "eia_net_imports:MTPNTUS2": "p"}
    ni = ni[ni.entity.isin(K)]
    lm = ni.ts_utc.max()
    tt = ni[ni.entity == "eia_net_imports:MTTNTUS2"]
    cnt = tt.groupby(tt.ts_utc.str[:4]).size()
    yrs = [y for y in sorted(cnt.index) if cnt[y] == 12]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"t{r.ts_utc[:4]}", r.ts_utc[:7]) for r in tt.itertuples() if r.ts_utc[:4] in yrs]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{K[r.entity]}26", r.ts_utc[:7]) for r in ni.itertuples() if r.ts_utc[:4] == "2026"]
    spec = [["mean", f"t{y}", f"t{y}"] for y in yrs] + [["mean", "t26", "t26"], ["mean", "c26", "c26"], ["mean", "p26", "p26"], ["count", "months26", "t26"]]
    f = answer("q137", "Does the United States now sell more oil and fuel abroad than it buys?", "", spec, rows, [T],
               f"EIA, US net imports of crude oil and petroleum products (imports less exports), thousand barrels a day, a mean of months: each whole year from {yrs[0]}, and January to {lm[:7]}. A negative figure is a net export.")
    first = next((y for y in yrs if f[f"t{y}"] < 0), "")
    A["q137"]["figures"].update({"first_net_export_year": first})
    if f["t26"] < 0:
        A["q137"]["sentence"] = (f"Yes: from January to {lm[:7]} the US exported {-f['t26']:,.0f} thousand barrels a day more oil and fuel than it imported. "
                                 f"It still imports crude on balance ({f['c26']:,.0f} thousand barrels a day net) and exports more fuels than it buys ({-f['p26']:,.0f} net). The first whole year it sold more than it bought was {first}; in {yrs[0]} it bought {f['t' + yrs[0]]:,.0f} thousand a day more than it sold.")
    else:
        A["q137"]["sentence"] = f"No: from January to {lm[:7]} the US imported {f['t26']:,.0f} thousand barrels a day more than it exported."

    # ---------------- q138: refused
    refuse("q138", "Was wholesale power in the biggest eastern market (PJM) dearer this year than last?",
           "Refused: no public table of the warehouse holds PJM's energy prices. The one PJM table, pjm_rpm_capacity_prices, holds capacity prices and needs a paid license (its verdict is internal); the hub price tables cover CAISO, ERCOT, ISO-NE, MISO, NYISO and SPP, not PJM.",
           ["pjm_rpm_capacity_prices", "iso_rtm_hub_prices", "iso_dam_hub_prices"])

    # ---------------- q139: solar power for each person, by state, 2025
    T, T2 = "eia_state_generation_monthly", "census_county_population"
    so = sg[(sg.ts_utc >= "2025-01-01") & (sg.ts_utc < "2026-01-01")].copy()
    so["st"] = so.entity.str.split(":").str[2]; so["src"] = so.entity.str.split(":").str[3]
    so = so[so.src.isin(["SUN", "DPV"]) & so.st.isin(STATES)]
    p = read(T2, usecols=["entity", "variable", "ts_utc", "value", "geo", "x_product"])
    p = p[(p.variable == "population_estimate") & (p.x_product == "vintage 2025") & (p.ts_utc == "2025-07-01T00:00:00Z")]
    p["st"] = p.geo.str[3:]
    rows = []
    for r in so.itertuples():
        rows += [row(T, r.entity, "net_generation", r.ts_utc, r.value, f"{r.st}_sun", f"{r.st} {r.src}"), row(T, r.entity, "net_generation", r.ts_utc, r.value, "us_sun", f"{r.st} {r.src}")]
    for r in p[p.st.isin(STATES)].itertuples():
        rows += [row(T2, r.entity, "population_estimate", r.ts_utc, r.value, f"{r.st}_pop", r.st), row(T2, r.entity, "population_estimate", r.ts_utc, r.value, "us_pop", r.st)]
    spec = [["sum", "us_sun", "us_sun"], ["sum", "us_pop", "us_pop"], ["ratio", "us_mwh_pp", "us_sun", "us_pop"], ["scale", "us_kwh_pp", "us_mwh_pp", 1000]]
    have = set(so.st)
    for st in STATES:
        if st in have:
            spec += [["sum", f"{st}_sun", f"{st}_sun"], ["sum", f"{st}_pop", f"{st}_pop"], ["ratio", f"{st}_mwh_pp", f"{st}_sun", f"{st}_pop"], ["scale", f"{st}_kwh_pp", f"{st}_mwh_pp", 1000]]
    f = answer("q139", "Which state makes the most solar power for each person who lives there?", "", spec, rows, [T, T2],
               "EIA-923, net generation from solar in 2025 by state, utility-scale (SUN) and EIA's estimate of small-scale rooftop solar (DPV), MWh, shown in kWh; Census Bureau county population estimates (vintage 2025, 1 July 2025) summed to states.")
    pp = {st: f[f"{st}_kwh_pp"] for st in STATES if f"{st}_kwh_pp" in f}
    od = sorted(pp, key=lambda k: -pp[k]); A["q139"]["order"] = od
    A["q139"]["figures"].update({"top": od[0], "ca_rank": od.index("CA") + 1, "n_states": len(pp)})
    A["q139"]["sentence"] = (f"{od[0]}: in 2025 its solar plants and rooftops made {pp[od[0]]:,.0f} kWh for each resident, then {od[1]} ({pp[od[1]]:,.0f}) and {od[2]} ({pp[od[2]]:,.0f}). "
                             f"California ranked {od.index('CA') + 1} ({pp['CA']:,.0f}); the US, {f['us_kwh_pp']:,.0f} kWh a person.")

    # ---------------- q140: refused
    refuse("q140", "Does the average American use more electricity than the average person in China, and by how much?",
           "Refused: eia_world_electricity_annual holds each country's electricity consumption (to 2024), but no table of the warehouse holds the population of China or India (the world tables hold no population, and census_county_population is the US only). Totals alone are q116's answer.",
           ["eia_world_electricity_annual", "census_county_population"])

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_h.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
                 f"# Careful: {a['careful']}"]
        for t in a["tables"]:
            for hh in meta[t][:3]:
                lines.append(f"# {t}: {hh[2:]}")
        import csv as _csv, io
        buf = io.StringIO()
        w_ = _csv.DictWriter(buf, fieldnames=["table", "entity", "variable", "ts_utc", "value", "role", "label"], lineterminator="\n")
        w_.writeheader()
        for r in CSVROWS[qid]:
            w_.writerow({kk: (repr(float(r[kk])) if kk == "value" else r[kk]) for kk in w_.fieldnames})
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
    with open(os.path.join(HERE, "answersI.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
