"""Chain 920, Part H, route 1: answer the twenty questions of questions_h.md (q101 to q120) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q101.csv to q120.csv,
their .py and .do files, and answersH.json beside this file. Reads warehouse/output read-only; every table read
has the verdict public in docs/licenses.md ("Public now").
Usage: python build_h.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(101, 121)]
ET = "America/New_York"
STATES = ['AK', 'AL', 'AR', 'AZ', 'CA', 'CO', 'CT', 'DC', 'DE', 'FL', 'GA', 'HI', 'IA', 'ID', 'IL', 'IN', 'KS', 'KY', 'LA', 'MA', 'MD', 'ME', 'MI', 'MN', 'MO', 'MS',
          'MT', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA', 'VT', 'WA', 'WI', 'WV', 'WY']


def row(table, entity, variable, ts, value, role, label=""):
    return {"table": table, "entity": entity, "variable": variable, "ts_utc": ts, "value": float(value), "role": role, "label": str(label)}


def main():
    # ================= O. Over the holidays
    # ---------------- q101: wind's share of US power on Christmas Day 2025, against the other December Thursdays (Eastern days)
    T = "eia930_region_fuel_hourly"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        parts.append(ch[(ch.ts_utc >= "2025-12-01T00:00:00Z") & (ch.ts_utc <= "2026-01-01T06:00:00Z")])
    g = pd.concat(parts)
    g["day"] = pd.to_datetime(g.ts_utc, utc=True).dt.tz_convert(ET).dt.strftime("%Y-%m-%d")
    days = {"2025-12-25": "x", "2025-12-04": "t", "2025-12-18": "t"}   # 11 December is dropped: Texas lacks 4 of its hours
    g = g[g.day.isin(days)]
    full = g.groupby(["day", "entity", "variable"]).size()
    assert full.min() == 24 and full.max() == 24 and len(full) == 3 * 13 * 8, (full.min(), full.max(), len(full))
    rows = []
    for r in g.itertuples():
        k = days[r.day]
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"all_{k}", r.day))
        if r.variable == "net_generation_wind_mw":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"wind_{k}", r.day))
    spec = [["sum", "wind_xmas_mwh", "wind_x"], ["sum", "all_xmas_mwh", "all_x"], ["share", "wind_xmas_pct", "wind_xmas_mwh", "all_xmas_mwh"],
            ["sum", "wind_thu_mwh", "wind_t"], ["sum", "all_thu_mwh", "all_t"], ["share", "wind_thu_pct", "wind_thu_mwh", "all_thu_mwh"],
            ["diff", "wind_pts", "wind_xmas_pct", "wind_thu_pct"], ["scale", "wind_thu_day_mwh", "wind_thu_mwh", 1 / 2], ["pct", "wind_mwh_pct", "wind_xmas_mwh", "wind_thu_day_mwh"]]
    f = answer("q101", "On Christmas Day 2025, how much of the country's electricity came from the wind, against an ordinary December day?", "", spec, rows, [T],
               "EIA-930, the 13 regions of the lower 48 states, net generation by fuel, hourly; days are Eastern days. Christmas 2025 was a Thursday, so it is set against the other Thursdays of December 2025, the frame of q01: 4 and 18 December (11 December is left out, since Texas lacks 4 of its hours that day). Storage's net generation (negative when charging) is in the total. The wind on any one day is weather.")
    A["q101"]["sentence"] = (f"On Christmas Day 2025 wind farms made {f['wind_xmas_pct']:.1f}% of the lower 48's electricity, against {f['wind_thu_pct']:.1f}% on the other December Thursdays; "
                             f"in energy, {f['wind_xmas_mwh']/1e6:.2f} million MWh against {f['wind_thu_day_mwh']/1e6:.2f} million on an average Thursday ({f['wind_mwh_pct']:+.0f}%).")

    # ---------------- q102: gas in storage, the last week of November, against the five years before
    T = "eia_gas_storage_weekly"
    s = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    s = s[s.entity == "eia:NW2_EPG0_SWO_R48_BCF"].sort_values("ts_utc")
    last = s.ts_utc.max()
    lt = pd.Timestamp(last)
    rows = [row(T, "eia:NW2_EPG0_SWO_R48_BCF", "working_gas", last, s[s.ts_utc == last].value.iloc[0], "now", last[:10])]
    for y in range(2021, 2026):
        want = lt.replace(year=y)
        s["gap"] = (pd.to_datetime(s.ts_utc) - want).abs()
        r = s.loc[s.gap.idxmin()]
        assert r.gap <= pd.Timedelta(days=3), (y, r.ts_utc)
        rows.append(row(T, r.entity, "working_gas", r.ts_utc, r.value, "five", r.ts_utc[:10]))
        if y == 2025:
            rows.append(row(T, r.entity, "working_gas", r.ts_utc, r.value, "last", r.ts_utc[:10]))
    spec = [["val", "now_bcf", "now"], ["mean", "five_avg_bcf", "five"], ["pct", "vs_five_pct", "now_bcf", "five_avg_bcf"], ["val", "last_bcf", "last"],
            ["pct", "vs_last_pct", "now_bcf", "last_bcf"], ["max", "five_max_bcf", "five"], ["argmax", "five_max_week", "five"], ["min", "five_min_bcf", "five"], ["argmin", "five_min_week", "five"]]
    f = answer("q102", "Is there more natural gas in storage going into this winter than in the winters before?", "", spec, rows, [T],
               f"EIA's Weekly Natural Gas Storage Report, working gas in underground storage, lower 48 states, billion cubic feet. The latest week held is {last[:10]}; each of 2021 to 2025 is the report nearest the same date. Storage alone says nothing of demand or output.")
    A["q102"]["sentence"] = (f"{'More' if f['vs_five_pct'] > 0 else 'Less'} than usual: the lower 48 held {f['now_bcf']:,.0f} billion cubic feet of working gas in the week of {last[:10]}, "
                             f"{f['vs_five_pct']:+.1f}% on the same week's average of 2021 to 2025 ({f['five_avg_bcf']:,.0f}) and {f['vs_last_pct']:+.1f}% on 2025 ({f['last_bcf']:,.0f}). "
                             f"The five years ran from {f['five_min_bcf']:,.0f} ({f['five_min_week'][:4]}) to {f['five_max_bcf']:,.0f} ({f['five_max_week'][:4]}).")

    # ---------------- q103: nuclear outages around Christmas against summer
    T = "eia_nuclear_outages_daily"
    n = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    n = n[(n.entity == "eia_nuclear_outages:US") & n.variable.isin(["outage", "capacity"])]
    rows = []
    for r in n.itertuples():
        d = r.ts_utc[:10]
        for tag, a0, b0 in (("hol24", "2024-12-20", "2025-01-05"), ("hol25", "2025-12-20", "2026-01-05"), ("sum25", "2025-07-01", "2025-08-31"), ("sum26", "2026-07-01", "2026-08-31"),
                            ("spr26", "2026-03-01", "2026-04-30")):
            if a0 <= d <= b0:
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable[:3]}_{tag}", d))
    spec = []
    for tag in ("hol24", "hol25", "sum25", "sum26", "spr26"):
        spec += [["mean", f"out_{tag}_mw", f"out_{tag}"], ["mean", f"cap_{tag}_mw", f"cap_{tag}"], ["share", f"out_{tag}_pct", f"out_{tag}_mw", f"cap_{tag}_mw"], ["count", f"days_{tag}", f"out_{tag}"]]
    f = answer("q103", "Are more of the country's nuclear reactors switched off in the weeks around Christmas than in summer?", "", spec, rows, [T],
               "EIA's daily US nuclear outages: capacity offline (planned and unplanned), MW, and the fleet's capacity. Christmas weeks are 20 December to 5 January; summer is July and August; spring, March and April, when refuelling usually runs. 2025's Christmas weeks run to 5 January 2026.")
    A["q103"]["sentence"] = (f"A little more: around Christmas 2025 an average {f['out_hol25_mw']/1000:.1f} GW of nuclear capacity was offline ({f['out_hol25_pct']:.1f}% of the fleet), "
                             f"against {f['out_sum25_mw']/1000:.1f} GW ({f['out_sum25_pct']:.1f}%) in July and August 2025 and {f['out_sum26_mw']/1000:.1f} GW ({f['out_sum26_pct']:.1f}%) in summer 2026. "
                             f"Spring, when reactors refuel, is when most are off: {f['out_spr26_pct']:.1f}% in March and April 2026.")

    # ---------------- q104: public chargers by state, 2025 against 2024
    T = "afdc_ev_charging_state_annual"
    c = read(T, usecols=["entity", "variable", "ts_utc", "value", "node"])
    c = c[(c.variable == "ev_ports") & c.ts_utc.isin(["2024-01-01T00:00:00Z", "2025-01-01T00:00:00Z"])]
    c["st"] = c.entity.str.split(":").str[1].str.upper()
    c = c[c.st.isin(STATES)]
    rows = []
    for r in c.itertuples():
        y = r.ts_utc[2:4]
        rows.append(row(T, r.entity, "ev_ports", r.ts_utc, r.value, f"p{y}", r.st))
        rows.append(row(T, r.entity, "ev_ports", r.ts_utc, r.value, f"{r.st}_p{y}", r.st))
    add = {st: c[(c.st == st) & c.ts_utc.str.startswith("2025")].value.sum() - c[(c.st == st) & c.ts_utc.str.startswith("2024")].value.sum() for st in STATES}
    top = sorted(add, key=lambda k: -add[k])[:3]
    spec = [["sum", "ports25", "p25"], ["sum", "ports24", "p24"], ["diff", "added", "ports25", "ports24"], ["pct", "ports_pct", "ports25", "ports24"], ["count", "places", "p25"]]
    for st in set(top + ["CA", "TX", "FL", "NY"]):
        spec += [["sum", f"{st}_25", f"{st}_p25"], ["sum", f"{st}_24", f"{st}_p24"], ["diff", f"{st}_added", f"{st}_25", f"{st}_24"], ["share", f"{st}_share25_pct", f"{st}_25", "ports25"]]
    spec += [["max", "most25", "p25"], ["argmax", "most25_state", "p25"]]
    f = answer("q104", "How many public chargers for electric cars does each state have, and which added the most this year?", "", spec, rows, [T],
               "AFDC (DOE), historical station counts: public EV charging ports (Level 1, Level 2 and DC fast) near the end of each year, 50 states and DC. The latest held is the end of 2025, so 'this year' is 2025 against 2024. Ports, not stations.")
    A["q104"]["top_added"] = top
    A["q104"]["sentence"] = (f"Not only California, though it leads: the US had {f['ports25']:,.0f} public charging ports at the end of 2025, {f['added']:,.0f} more than a year before ({f['ports_pct']:+.0f}%). "
                             f"California had {f['CA_25']:,.0f} ({f['CA_share25_pct']:.0f}%). Most added: {top[0]} (+{f[top[0] + '_added']:,.0f}), {top[1]} (+{f[top[1] + '_added']:,.0f}), {top[2]} (+{f[top[2] + '_added']:,.0f}).")

    # ---------------- q105: electric cars per thousand people, by state, 2025
    T = "afdc_vehicle_registrations_annual"; T2 = "census_county_population"
    v = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    yv = v[v.variable == "registrations_ev"].ts_utc.max()
    v = v[(v.variable == "registrations_ev") & (v.ts_utc == yv)]
    v["st"] = v.entity.str.split(":").str[1]
    v = v[v.st.isin(STATES)]
    p = read(T2, usecols=["entity", "variable", "ts_utc", "value", "geo", "x_product"])
    p = p[(p.variable == "population_estimate") & (p.x_product == "vintage 2025") & (p.ts_utc == "2025-07-01T00:00:00Z")]
    p["st"] = p.geo.str[3:]
    rows = []
    for r in v.itertuples():
        rows += [row(T, r.entity, "registrations_ev", r.ts_utc, r.value, f"{r.st}_ev", r.st), row(T, r.entity, "registrations_ev", r.ts_utc, r.value, "us_ev", r.st)]
    for r in p[p.st.isin(STATES)].itertuples():
        rows += [row(T2, r.entity, "population_estimate", r.ts_utc, r.value, f"{r.st}_pop", r.st), row(T2, r.entity, "population_estimate", r.ts_utc, r.value, "us_pop", r.st)]
    spec = [["sum", "us_ev", "us_ev"], ["sum", "us_pop", "us_pop"], ["ratio", "us_per_person", "us_ev", "us_pop"], ["scale", "us_per1000", "us_per_person", 1000]]
    for st in STATES:
        spec += [["sum", f"{st}_ev", f"{st}_ev"], ["sum", f"{st}_pop", f"{st}_pop"], ["ratio", f"{st}_pp", f"{st}_ev", f"{st}_pop"], ["scale", f"{st}_per1000", f"{st}_pp", 1000]]
    f = answer("q105", "How many electric cars are registered for every thousand people in each state?", "", spec, rows, [T, T2],
               f"AFDC (DOE, with Experian), light-duty battery electric vehicles registered in each state in {yv[:4]}, not counting plug-in hybrids; Census Bureau county population estimates (vintage 2025, 1 July 2025) summed to states.")
    per = {st: f[f"{st}_per1000"] for st in STATES}
    od = sorted(per, key=lambda k: -per[k])
    A["q105"]["order"] = od
    A["q105"]["sentence"] = (f"Not only California, but mostly: in {yv[:4]} the US had {f['us_per1000']:.1f} battery electric cars registered for every thousand people. California had {per['CA']:.1f}, "
                             f"then {od[1]} {per[od[1]]:.1f} and {od[2]} {per[od[2]]:.1f}; the fewest were in {od[-1]} ({per[od[-1]]:.1f}) and {od[-2]} ({per[od[-2]]:.1f}).")

    # ================= P. Fuel and the family budget
    # ---------------- q106: regular gasoline, West Coast against Gulf Coast, 2026
    T = "eia_regional_retail_fuel_prices"
    gp = read(T, usecols=["entity", "variable", "ts_utc", "value", "node"])
    lastw = gp.ts_utc.max()
    ents = {"eia:EMM_EPMR_PTE_R50_DPG": "west", "eia:EMM_EPMR_PTE_R30_DPG": "gulf", "eia:EMM_EPMR_PTE_NUS_DPG": "us", "eia:EMM_EPMR_PTE_SCA_DPG": "ca", "eia:EMM_EPMR_PTE_STX_DPG": "tx",
            "eia:EMM_EPMR_PTE_R5XCA_DPG": "west_x_ca"}
    rows = []
    for r in gp[gp.entity.isin(ents)].itertuples():
        if r.ts_utc >= "2026-01-01":
            rows.append(row(T, r.entity, "retail_price (regular gasoline)", r.ts_utc, r.value, ents[r.entity], r.ts_utc[:10]))
        if r.ts_utc >= "2025-01-01" and r.ts_utc < "2025-12-08":
            rows.append(row(T, r.entity, "retail_price (regular gasoline)", r.ts_utc, r.value, ents[r.entity] + "25", r.ts_utc[:10]))
    spec = []
    for k in ents.values():
        spec += [["mean", f"{k}", k], ["count", f"{k}_weeks", k], ["mean", f"{k}25", k + "25"]]
    spec += [["diff", "west_minus_gulf", "west", "gulf"], ["diff", "ca_minus_tx", "ca", "tx"], ["diff", "west_minus_us", "west", "us"], ["pct", "west_over_gulf_pct", "west", "gulf"],
             ["diff", "west_minus_gulf25", "west25", "gulf25"], ["max", "ca_max", "ca"], ["argmax", "ca_max_week", "ca"]]
    f = answer("q106", "How much more did a West Coast driver pay for a gallon of gasoline this year than a driver on the Gulf Coast?", "", spec, rows, [T],
               f"EIA's weekly retail gasoline prices, regular, all formulations, with taxes, dollars a gallon; West Coast is PADD 5 (with Alaska, Hawaii, Arizona and Nevada), Gulf Coast PADD 3. 2026 is the weeks from January to {lastw[:10]}; 2025 the same weeks. A plain average of weeks.")
    A["q106"]["sentence"] = (f"About ${f['west_minus_gulf']:.2f} a gallon more: from January to {lastw[:10]} regular gasoline averaged ${f['west']:.2f} on the West Coast against ${f['gulf']:.2f} on the Gulf Coast "
                             f"({f['west_over_gulf_pct']:+.0f}%) and ${f['us']:.2f} across the US. California averaged ${f['ca']:.2f}, ${f['ca_minus_tx']:.2f} more than Texas (${f['tx']:.2f}). In the same weeks of 2025 the West Coast's gap was ${f['west_minus_gulf25']:.2f}.")

    # ---------------- q107: jet fuel, December against the rest of the year
    T = "eia_product_supplied_monthly"
    j = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    j = j[j.entity == "eia_product_supplied:MKJUPUS2"]
    rows = []
    for r in j.itertuples():
        y, m = int(r.ts_utc[:4]), int(r.ts_utc[5:7])
        if 2022 <= y <= 2025:
            rows.append(row(T, r.entity, "product_supplied (kerosene-type jet fuel)", r.ts_utc, r.value, "dec" if m == 12 else "other", r.ts_utc[:7]))
            rows.append(row(T, r.entity, "product_supplied (kerosene-type jet fuel)", r.ts_utc, r.value, f"m{m:02d}", r.ts_utc[:7]))
    spec = [["mean", "dec_kbd", "dec"], ["mean", "other_kbd", "other"], ["pct", "dec_vs_other_pct", "dec_kbd", "other_kbd"], ["count", "decs", "dec"]]
    spec += [["mean", f"m{m:02d}_kbd", f"m{m:02d}"] for m in range(1, 13)]
    f = answer("q107", "Do Americans burn more jet fuel in December than in the rest of the year?", "", spec, rows, [T],
               "EIA, product supplied of kerosene-type jet fuel, US, thousand barrels a day, monthly; the four whole years 2022 to 2025 (the table ends in July 2026). Product supplied is what leaves primary supply, close to what is used; it includes military jet fuel.")
    mm = {m: f[f"m{m:02d}_kbd"] for m in range(1, 13)}
    om = sorted(mm, key=lambda k: -mm[k])
    MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    A["q107"]["month_order"] = om
    A["q107"]["sentence"] = (f"Only a little: from 2022 to 2025 the US used {f['dec_kbd']:,.0f} thousand barrels of jet fuel a day in December, {f['dec_vs_other_pct']:+.1f}% on the other months' average. "
                             f"December ranks {om.index(12) + 1} of 12; the busiest month is {MON[om[0] - 1]} ({mm[om[0]]:,.0f}), the quietest {MON[om[-1] - 1]} ({mm[om[-1]]:,.0f}).")

    # ---------------- q108: energy burden of low-income households, by state
    T = "doe_lead_energy_burden"
    lb = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_level", "x_bracket", "geo"])
    lb = lb[lb.x_level == "state"]
    A["q108_probe"] = sorted(lb.variable.unique())[:40]
    eb = lb[lb.variable.str.startswith("energy_burden:")]
    hh = lb[lb.variable.str.startswith("households:")]
    brs = sorted(eb.variable.str.split(":").str[1].unique())
    low = "ami_0_30" if "ami_0_30" in brs else brs[0]
    rows = []
    for r in eb[eb.variable == f"energy_burden:{low}"].itertuples():
        st = r.geo[3:]
        if st in STATES:
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{st}_low", st))
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "low_all", st))
    for r in hh[hh.variable == f"households:{low}"].itertuples():
        st = r.geo[3:]
        if st in STATES:
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "hh_low", st))
    for r in eb[eb.variable == "energy_burden:all"].itertuples() if "all" in brs else []:
        st = r.geo[3:]
        if st in STATES:
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "all_hh", st))
    spec = [["max", "low_max_pct", "low_all"], ["argmax", "low_max_state", "low_all"], ["min", "low_min_pct", "low_all"], ["argmin", "low_min_state", "low_all"], ["count", "states", "low_all"],
            ["mean", "low_mean_of_states", "low_all"], ["sum", "low_households", "hh_low"]]
    for st in ("CA", "TX", "OH", "ME", "NY", "FL"):
        spec.append(["val", f"{st}_low_pct", f"{st}_low"])
    if "all" in brs:
        spec += [["max", "all_max_pct", "all_hh"], ["argmax", "all_max_state", "all_hh"], ["mean", "all_mean_of_states", "all_hh"]]
    f = answer("q108", "In which states does energy take the largest share of a low-income household's income?", "", spec, rows, [T],
               f"DOE's Low-Income Energy Affordability Data (LEAD), 2022, state level: energy burden, the average share of income spent on electricity, gas and other home fuels, for households earning 0 to 30% of the area median income ({low}). Home energy only, not motor fuel. Modelled from Census surveys, not metered bills.")
    A["q108"]["sentence"] = (f"In the poorest households the burden is large everywhere: for households earning under 30% of their area's median income, home energy took an average {f['low_mean_of_states']:.0f}% of income across the states in 2022, "
                             f"from {f['low_min_pct']:.0f}% in {f['low_min_state']} to {f['low_max_pct']:.0f}% in {f['low_max_state']}.")

    # ---------------- q109: refused
    refuse("q109", "How many American homes heat with electricity, against gas?",
           "Refused: the warehouse's RECS table (eia_recs_households) holds only tables CE4.1 and CE4.11, the energy households used and spent by end use and income, not the count of homes by main heating fuel (RECS table HC6.1 is not held).",
           ["eia_recs_households"])

    # ================= Q. Keeping the lights on
    # ---------------- q110: hours without power, by state (SAIDI with major events), weighted by customers
    T = "eia861_utility_reliability"
    rl_all = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_state"])
    yr = rl_all.ts_utc.max()
    rl = rl_all[(rl_all.ts_utc == yr) & rl_all.variable.isin(["ieee_saidi_with_med", "ieee_customers"])]
    w = rl.pivot_table(index=["entity", "x_state"], columns="variable", values="value", aggfunc="first").dropna().reset_index()
    w = w[w.x_state.isin(STATES) & (w.ieee_customers > 0)]
    rows = []
    for r in w.itertuples():
        prod = r.ieee_saidi_with_med * r.ieee_customers
        rows += [row(T, r.entity, "ieee_saidi_with_med x ieee_customers", yr, prod, f"{r.x_state}_cm", r.x_state), row(T, r.entity, "ieee_customers", yr, r.ieee_customers, f"{r.x_state}_cu", r.x_state),
                 row(T, r.entity, "ieee_saidi_with_med x ieee_customers", yr, prod, "us_cm", r.x_state), row(T, r.entity, "ieee_customers", yr, r.ieee_customers, "us_cu", r.x_state)]
    spec = [["sum", "us_cm", "us_cm"], ["sum", "us_cu", "us_cu"], ["ratio", "us_min", "us_cm", "us_cu"], ["scale", "us_hours", "us_min", 1 / 60]]
    # every year held, with and without major event days, for the states and DC and for Ohio: each utility counted where it reports both figures
    for var, tag in (("ieee_saidi_with_med", "w"), ("ieee_saidi_without_med", "wo")):
        a = rl_all[rl_all.variable.isin([var, "ieee_customers"])]
        a = a.pivot_table(index=["entity", "x_state", "ts_utc"], columns="variable", values="value", aggfunc="first").dropna().reset_index()
        a = a[a.x_state.isin(STATES) & (a.ieee_customers > 0) & (a.ts_utc >= "2015-01-01")]
        for r in a.itertuples():
            y2 = r.ts_utc[2:4]; v = getattr(r, var)
            for g in ("us", "OH") if r.x_state == "OH" else ("us",):
                rows += [row(T, r.entity, f"{var} x ieee_customers", r.ts_utc, v * r.ieee_customers, f"{g}{y2}_{tag}_cm", r.x_state), row(T, r.entity, "ieee_customers", r.ts_utc, r.ieee_customers, f"{g}{y2}_{tag}_cu", r.x_state)]
            if tag == "wo" and r.ts_utc == yr:   # each state's ordinary year, without major event days, latest year
                rows += [row(T, r.entity, f"{var} x ieee_customers", r.ts_utc, v * r.ieee_customers, f"{r.x_state}_wo_cm", r.x_state), row(T, r.entity, "ieee_customers", r.ts_utc, r.ieee_customers, f"{r.x_state}_wo_cu", r.x_state)]
        if tag == "wo":
            for st in sorted(set(a[a.ts_utc == yr].x_state)):
                spec += [["sum", f"{st}_wo_cm", f"{st}_wo_cm"], ["sum", f"{st}_wo_cu", f"{st}_wo_cu"], ["ratio", f"{st}_wo_min", f"{st}_wo_cm", f"{st}_wo_cu"], ["scale", f"{st}_wo_hours", f"{st}_wo_min", 1 / 60]]
        for y2 in sorted({t[2:4] for t in a.ts_utc}):
            for g in ("us", "OH"):
                spec += [["sum", f"{g}{y2}_{tag}_cm", f"{g}{y2}_{tag}_cm"], ["sum", f"{g}{y2}_{tag}_cu", f"{g}{y2}_{tag}_cu"], ["ratio", f"{g}{y2}_{tag}_min", f"{g}{y2}_{tag}_cm", f"{g}{y2}_{tag}_cu"], ["scale", f"{g}{y2}_{tag}_hours", f"{g}{y2}_{tag}_min", 1 / 60]]
    for st in STATES:
        if f"{st}" in set(w.x_state):
            spec += [["sum", f"{st}_cm", f"{st}_cm"], ["sum", f"{st}_cu", f"{st}_cu"], ["ratio", f"{st}_min", f"{st}_cm", f"{st}_cu"], ["scale", f"{st}_hours", f"{st}_min", 1 / 60]]
    f = answer("q110", "How many hours without power did the average customer have in a year, state by state?", "", spec, rows, [T],
               f"EIA-861, reliability, {yr[:4]}: SAIDI with major event days (minutes without power per customer in the year, IEEE 1366), each utility's figure weighted by its customers; only utilities that report IEEE SAIDI. Major storms are in it. Also every year from 2015, with and without major event days (us<yy>_w_hours, us<yy>_wo_hours, OH<yy>_...): a utility counts in a year where it reports that figure and its customers.")
    hrs = {st: f[f"{st}_hours"] for st in STATES if f"{st}_hours" in f}
    oh = sorted(hrs, key=lambda k: -hrs[k])
    A["q110"]["order"] = oh
    A["q110"]["sentence"] = (f"In {yr[:4]} the average customer of a reporting utility was without power for {f['us_hours']:.1f} hours, storms included. The most: {oh[0]} ({hrs[oh[0]]:.0f} hours), {oh[1]} ({hrs[oh[1]]:.0f}) and {oh[2]} ({hrs[oh[2]]:.0f}); "
                             f"the least: {oh[-1]} ({hrs[oh[-1]]:.1f}) and {oh[-2]} ({hrs[oh[-2]]:.1f}).")

    # ---------------- q111: grid emergencies reported to DOE (OE-417), 2025 against 2024
    T = "doe_oe417_events"
    e = read(T, usecols=["event_id", "event_date", "event_type", "x_year"])
    rows = []
    for r in e.itertuples():
        y = str(r.x_year)
        if y in ("2023", "2024", "2025"):
            rows.append(row(T, r.event_id, "event (count 1)", str(r.event_date) + "T00:00:00Z", 1, f"y{y[2:]}", r.event_type))
            rows.append(row(T, r.event_id, "event (count 1)", str(r.event_date) + "T00:00:00Z", 1, f"y{y[2:]}_{r.event_type}", r.event_type))
    types = sorted(set(e[e.x_year.astype(str) == "2024"].event_type) & set(e[e.x_year.astype(str) == "2025"].event_type))   # types reported in both years
    spec = [["count", "n23", "y23"], ["count", "n24", "y24"], ["count", "n25", "y25"], ["pct", "n_pct", "n25", "n24"]]
    for t in types:
        spec += [["count", f"{t}_24", f"y24_{t}"], ["count", f"{t}_25", f"y25_{t}"]]
    f = answer("q111", "Were more grid emergencies reported this year than last?", "", spec, rows, [T],
               "DOE's OE-417 electric emergency incident and disturbance reports, annual summaries; one row a report. The latest whole year held is 2025, so 'this year' is 2025 against 2024. A report is not an outage: it includes attacks, fuel supply warnings and public appeals as well as loss of load.")
    A["q111"]["types"] = types
    A["q111"]["sentence"] = (f"No, fewer: utilities filed {f['n25']:.0f} emergency reports with DOE in 2025, against {f['n24']:.0f} in 2024 ({f['n_pct']:+.0f}%) and {f['n23']:.0f} in 2023. The latest year held is 2025.")

    # ---------------- q112: rooftop solar that feeds the grid (net metering), homes by state
    T = "eia_net_metering_state_annual"
    nm = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    yn = nm.ts_utc.max()
    nm = nm[(nm.variable == "customers") & (nm.entity.str.endswith(":all_technologies:RES") & nm.ts_utc.isin([yn, "2019-01-01T00:00:00Z"])
                                            | nm.entity.str.endswith(":photovoltaic:RES") & (nm.ts_utc == "2019-01-01T00:00:00Z"))]
    nm["st"] = nm.entity.str.split(":").str[1]
    nm = nm[nm.st.isin(STATES)]
    rows = []
    for r in nm.itertuples():
        y = r.ts_utc[2:4]
        if r.entity.endswith(":photovoltaic:RES"):
            rows.append(row(T, r.entity, "customers", r.ts_utc, r.value, "pv19", r.st))
            continue
        rows += [row(T, r.entity, "customers", r.ts_utc, r.value, f"us{y}", r.st), row(T, r.entity, "customers", r.ts_utc, r.value, f"{r.st}{y}", r.st)]
    y2 = yn[2:4]
    spec = [["sum", "us_now", f"us{y2}"], ["sum", "us_19", "us19"], ["pct", "us_pct", "us_now", "us_19"], ["max", "top_now", f"us{y2}"], ["argmax", "top_state", f"us{y2}"],
            ["sum", "pv19", "pv19"], ["share", "pv_share19_pct", "pv19", "us_19"]]
    for st in STATES:
        spec += [["sum", f"{st}_now", f"{st}{y2}"], ["share", f"{st}_share_pct", f"{st}_now", "us_now"]]
    f = answer("q112", "How many homes have solar panels on the roof that feed the grid, state by state?", "", spec, rows, [T],
               f"EIA, state electricity profiles, net metering: residential net-metering customers, all technologies, {yn[:4]} (the latest held) and 2019. EIA splits them by technology only to 2019, when photovoltaic systems were the share given as pv_share19_pct. Homes with panels that are not net-metered are not counted.")
    sh = {st: f[f"{st}_share_pct"] for st in STATES}
    os_ = sorted(sh, key=lambda k: -sh[k])
    A["q112"]["order"] = os_
    A["q112"]["sentence"] = (f"Mostly, but less each year: in {yn[:4]} {f['us_now']/1e6:.2f} million homes were net-metering customers, almost all with solar panels ({f['pv_share19_pct']:.1f}% in 2019, the last year split by technology), {f['us_pct']:+.0f}% on 2019. "
                             f"California had {f['CA_now']/1e6:.2f} million ({sh['CA']:.0f}%); next {os_[1]} ({f[os_[1] + '_now']:,.0f}) and {os_[2]} ({f[os_[2] + '_now']:,.0f}).")

    # ---------------- q113: smart meters, share of residential meters
    T = "eia861_advanced_meters"
    am = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_state"])
    ya = am.ts_utc.max()
    am = am[am.variable.isin(["number_ami_advanced_metering_infrastructure_residential", "total_numbers_of_meters_residential"]) & am.ts_utc.isin([ya, "2015-01-01T00:00:00Z", "2020-01-01T00:00:00Z"])]
    rows = []
    for r in am.itertuples():
        k = "ami" if r.variable.startswith("number_ami") else "tot"
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}{r.ts_utc[2:4]}", r.x_state))
    y3 = ya[2:4]
    spec = []
    for y in ("15", "20", y3):
        spec += [["sum", f"ami{y}", f"ami{y}"], ["sum", f"tot{y}", f"tot{y}"], ["share", f"ami{y}_pct", f"ami{y}", f"tot{y}"]]
    f = answer("q113", "What share of homes have a smart meter?", "", spec, rows, [T],
               f"EIA-861, advanced metering: residential meters that are AMI (two-way smart meters) against all residential meters, every reporting utility, {ya[:4]} (the latest held), 2020 and 2015. AMR meters, read by a passing van, are not counted as smart.")
    A["q113"]["sentence"] = (f"Most homes now: {f[f'ami{y3}_pct']:.0f}% of residential meters were smart (AMI) in {ya[:4]}, {f[f'ami{y3}']/1e6:.0f} million of {f[f'tot{y3}']/1e6:.0f} million, "
                             f"against {f['ami20_pct']:.0f}% in 2020 and {f['ami15_pct']:.0f}% in 2015.")

    # ================= R. Work and building
    # ---------------- q114: clean energy jobs against fossil fuel jobs (USEER 2026, 2025 figures)
    T = "doe_useer_employment"
    u = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    yu = u.ts_utc.max()
    u_st = u[(u.ts_utc == yu) & u.entity.str.startswith("useer2026:US-")]
    u = u[(u.ts_utc == yu) & u.entity.str.startswith("useer2026:US:")]
    U = "useer2026:US:"
    groups = {"solar": [U + "epg:solar:total"], "wind": [U + "epg:land_based_wind:total", U + "epg:offshore_wind:total"],
              "coal": [U + "epg:coal:total", U + "fuels:coal:total"],
              "gas": [U + "epg:nat_gas:total", U + "epg:advanced_natural_gas:total", U + "fuels:onshore_natural_gas:total", U + "fuels:offshore_natural_gas:total"],
              "oil": [U + "epg:oil_and_other_petroleum:total", U + "fuels:onshore_petroleum:total", U + "fuels:offshore_petroleum:total"],
              "ee": [U + "ee:total:total"], "batt": [U + "storage:battery:total"]}
    rows = []
    have = set(u.entity)
    A["q114_missing"] = [e for g_ in groups.values() for e in g_ if e not in have]
    for k, es in groups.items():
        for r in u[u.entity.isin(es)].itertuples():
            rows.append(row(T, r.entity, "employment", r.ts_utc, r.value, k, r.entity.split(":")[3]))
            if k in ("coal", "gas", "oil"):
                rows.append(row(T, r.entity, "employment", r.ts_utc, r.value, "fossil", k))
            if k in ("solar", "wind"):
                rows.append(row(T, r.entity, "employment", r.ts_utc, r.value, "sunwind", k))
    spec = [["sum", f"{k}_jobs", k] for k in groups] + [["sum", "fossil_jobs", "fossil"], ["sum", "sunwind_jobs", "sunwind"], ["ratio", "solar_over_coal", "solar_jobs", "coal_jobs"],
                                                         ["ratio", "sunwind_over_fossil", "sunwind_jobs", "fossil_jobs"]]
    # solar's construction jobs (the readers asked how many are installers)
    for r in u[u.entity == U + "epg:solar:construction"].itertuples():
        rows.append(row(T, r.entity, "employment", r.ts_utc, r.value, "solar_constr", "construction"))
    spec += [["sum", "solar_constr_jobs", "solar_constr"], ["share", "solar_constr_pct", "solar_constr_jobs", "solar_jobs"]]
    # each state: solar (electric power generation) against coal (coal electricity and coal fuels); the state tables name them so
    nocoal = []
    for st in STATES:
        ss = u_st[u_st.entity == f"useer2026:US-{st}:epg:solar:total"]
        cc = u_st[u_st.entity.isin([f"useer2026:US-{st}:epg:coal_electricity:total", f"useer2026:US-{st}:fuels:coal_fuels:total"])]
        for r in ss.itertuples():
            rows.append(row(T, r.entity, "employment", r.ts_utc, r.value, f"{st}_solar", st))
        for r in cc.itertuples():
            rows.append(row(T, r.entity, "employment", r.ts_utc, r.value, f"{st}_coal", st))
        if len(ss):
            spec.append(["sum", f"{st}_solar", f"{st}_solar"])
        if len(cc):
            spec.append(["sum", f"{st}_coal", f"{st}_coal"])
        if len(ss) and len(cc) and cc.value.sum() > 0:
            spec.append(["ratio", f"{st}_solar_per_coal", f"{st}_solar", f"{st}_coal"])
        elif len(ss):
            nocoal.append(st)
    A["q114_nocoal"] = nocoal
    f = answer("q114", "How many Americans work in clean energy, against fossil fuels?", "", spec, rows, [T],
               f"DOE's US Energy and Employment Report 2026 (USEER), {yu[:4]} employment, US. Fossil is coal, natural gas (with 'advanced' gas plants) and oil, each in fuels (onshore and offshore extraction, processing) and in electricity generation; solar and wind (land and offshore) are electricity generation only; 'other fossil fuel' is not counted in either. A worker is counted in the technology where most of their time goes. Energy efficiency is shown on its own.")
    ratios = {st: f[f"{st}_solar_per_coal"] for st in STATES if f"{st}_solar_per_coal" in f}
    A["q114"]["states_solar_more"] = sorted([st for st, v in ratios.items() if v > 1] + nocoal)
    A["q114"]["states_coal_more"] = sorted(st for st, v in ratios.items() if v < 1)
    A["q114"]["sentence"] = (f"Fossil fuels still employ more than the sun and wind: in {yu[:4]} coal, gas and oil employed {f['fossil_jobs']/1e6:.2f} million Americans, against {f['sunwind_jobs']/1e3:,.0f} thousand in solar and wind power. "
                             f"Solar alone ({f['solar_jobs']/1e3:,.0f} thousand) employed {f['solar_over_coal']:.1f} times as many as coal ({f['coal_jobs']/1e3:,.0f} thousand), and energy efficiency {f['ee_jobs']/1e6:.2f} million.")

    # ---------------- q115: construction spending on power, January to August 2026 against 2025
    T = "census_c30_construction_monthly"
    cs = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_column", "x_status"])
    ce = {"census_c30:private:electric": "pe", "census_c30:private:power_inc_gas_and_oil": "pp", "census_c30:public:power": "pu"}
    cs = cs[cs.entity.isin(ce) & (cs.variable == "value_put_in_place")]   # not seasonally adjusted; the table also holds value_put_in_place_saar
    lastc = cs.ts_utc.max()
    m_last = int(lastc[5:7])
    rows = []
    for r in cs.itertuples():
        y, m = r.ts_utc[:4], int(r.ts_utc[5:7])
        if y in ("2025", "2026") and m <= m_last:
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{ce[r.entity]}{y[2:]}", r.ts_utc[:7]))
    spec = []
    for k in ce.values():
        spec += [["sum", f"{k}26", f"{k}26"], ["sum", f"{k}25", f"{k}25"], ["pct", f"{k}_pct", f"{k}26", f"{k}25"]]
    f = answer("q115", "Is more money going into building power plants and power lines this year than last?", "", spec, rows, [T],
               f"Census Bureau, value of construction put in place (C30), monthly, USD, not seasonally adjusted, January to {lastc[:7]} of each year; the latest months are preliminary and are revised. Private 'electric' is power plants and lines; private 'power' adds oil and gas facilities; public 'power' is government-owned. Not adjusted for inflation.")
    A["q115"]["sentence"] = (f"{'Yes' if f['pe_pct'] > 0 else 'No'}: from January to {MON[m_last - 1]} 2026 private companies put ${f['pe26']/1e9:.1f} billion into building power plants and lines, {f['pe_pct']:+.1f}% on 2025 (${f['pe25']/1e9:.1f} billion); "
                             f"government-owned power, ${f['pu26']/1e9:.1f} billion, {f['pu_pct']:+.1f}%. Before inflation.")

    # ================= S. The world
    # ---------------- q116: US against China and India, electricity generated
    T = "eia_world_electricity_annual"
    we = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    yw = we[(we.entity == "eia_intl:USA:2") & (we.variable == "generation")].ts_utc.max()
    rows = []
    for e_, k in (("eia_intl:USA:2", "us"), ("eia_intl:CHN:2", "cn"), ("eia_intl:IND:2", "in"), ("eia_intl:WORL:2", "world")):
        for r in we[(we.entity == e_) & (we.variable == "generation") & we.ts_utc.isin([yw, "2010-01-01T00:00:00Z", "2000-01-01T00:00:00Z"])].itertuples():
            rows.append(row(T, r.entity, "generation", r.ts_utc, r.value, f"{k}{r.ts_utc[2:4]}", r.ts_utc[:4]))
    yy = yw[2:4]
    unit = B.header(T)
    spec = [["val", f"us{yy}", f"us{yy}"], ["val", f"cn{yy}", f"cn{yy}"], ["val", f"in{yy}", f"in{yy}"], ["ratio", "cn_over_us", f"cn{yy}", f"us{yy}"], ["ratio", "us_over_in", f"us{yy}", f"in{yy}"],
            ["val", "us00", "us00"], ["val", "cn00", "cn00"], ["ratio", "cn_over_us00", "cn00", "us00"], ["val", "us10", "us10"], ["val", "cn10", "cn10"]]
    if any(r["role"] == f"world{yy}" for r in rows):
        spec += [["val", f"world{yy}", f"world{yy}"], ["share", "us_share", f"us{yy}", f"world{yy}"], ["share", "cn_share", f"cn{yy}", f"world{yy}"]]
    f = answer("q116", "Does the United States make more electricity than China?", "", spec, rows, [T],
               f"EIA International Energy Statistics (bulk file), net electricity generation, {yw[:4]} (the latest year held), 2010 and 2000. Units as the table gives them (billion kWh).")
    A["q116"]["sentence"] = (f"No: in {yw[:4]} China generated {f['cn_over_us']:.1f} times as much electricity as the United States; in 2000 it made {f['cn_over_us00']:.2f} times as much. The US still made {f['us_over_in']:.1f} times India's.")

    # ---------------- q117: US share of the world's oil
    T = "eia_world_oil_monthly"
    wo = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    wo = wo[wo.entity.isin(["eia_intl:USA:53", "eia_intl:SAU:53", "eia_intl:RUS:53", "eia_intl:WORL:53", "eia_intl:USA:57", "eia_intl:SAU:57", "eia_intl:RUS:57", "eia_intl:WORL:57"]) & (wo.variable == "production")]
    lo = wo.ts_utc.max()
    rows = []
    k_ = {"eia_intl:USA:53": "us", "eia_intl:SAU:53": "sa", "eia_intl:RUS:53": "ru", "eia_intl:WORL:53": "world",
          "eia_intl:USA:57": "us_crude", "eia_intl:SAU:57": "sa_crude", "eia_intl:RUS:57": "ru_crude", "eia_intl:WORL:57": "world_crude"}
    # each whole year from 2005, total petroleum and other liquids: the United States, Saudi Arabia and Russia
    for r in wo.itertuples():
        if r.entity.endswith(":53") and "2005-01-01" <= r.ts_utc < "2026-01-01" and not r.entity.startswith("eia_intl:WORL"):
            rows.append(row(T, r.entity, "production (total petroleum and other liquids)", r.ts_utc, r.value, f"{k_[r.entity]}{r.ts_utc[:4]}", r.ts_utc[:7]))
    for r in wo.itertuples():
        if r.ts_utc >= "2026-01-01":
            rows.append(row(T, r.entity, "production (total petroleum and other liquids)" if r.entity.endswith(":53") else "production (crude oil including lease condensate)", r.ts_utc, r.value, k_[r.entity], r.ts_utc[:7]))
    spec = [["mean", k, k] for k in k_.values()] + [["share", "us_share", "us", "world"], ["share", "sa_share", "sa", "world"], ["share", "ru_share", "ru", "world"], ["ratio", "us_over_sa", "us", "sa"], ["count", "months", "us"],
            *[["mean", f"{c}{y}", f"{c}{y}"] for c in ("us", "sa", "ru") for y in range(2005, 2026)],
            ["share", "us_crude_share", "us_crude", "world_crude"], ["share", "sa_crude_share", "sa_crude", "world_crude"], ["share", "ru_crude_share", "ru_crude", "world_crude"], ["ratio", "us_over_sa_crude", "us_crude", "sa_crude"]]
    f = answer("q117", "What share of the world's oil does the United States produce?", "", spec, rows, [T],
               f"EIA International Energy Statistics, total petroleum and other liquids (crude, condensate, natural gas liquids, biofuels and refinery gain), thousand barrels a day, monthly, January to {lo[:7]} 2026.")
    A["q117"]["sentence"] = (f"About a quarter: from January to {lo[:7]} the United States produced {f['us_share']:.0f}% of the world's oil and other liquids ({f['us']/1000:.1f} million barrels a day), "
                             f"{f['us_over_sa']:.1f} times Saudi Arabia ({f['sa_share']:.0f}%) and more than Russia ({f['ru_share']:.0f}%). Crude oil alone: {f['us_crude_share']:.0f}% of the world's, "
                             f"{f['us_crude']/1000:.1f} million barrels a day, {f['us_over_sa_crude']:.1f} times Saudi Arabia ({f['sa_crude']/1000:.1f} million).")

    # ================= T. The year turning
    # ---------------- q118: EIA's forecast of the household price for 2027
    T = "eia_steo_forecasts"
    st_ = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_kind", "vintage", "freq"])
    st_ = st_[(st_.entity == "eia_steo:ESRCU_US") & (st_.freq == "P1M")]
    vint = st_.vintage.max()
    st_ = st_[st_.vintage == vint]   # one release: each release is kept in the table
    rows = []
    for r in st_.itertuples():
        y = r.ts_utc[:4]
        if y in ("2025", "2026", "2027"):
            rows.append(row(T, r.entity, f"value ({r.x_kind})", r.ts_utc, r.value, f"y{y[2:]}", r.ts_utc[:7]))
            if y == "2027":
                rows.append(row(T, r.entity, f"value ({r.x_kind})", r.ts_utc, r.value, f"{r.x_kind}27", r.ts_utc[:7]))
    spec = [["mean", "p25_usd", "y25"], ["mean", "p26_usd", "y26"], ["mean", "p27_usd", "y27"], ["scale", "p25", "p25_usd", 100], ["scale", "p26", "p26_usd", 100], ["scale", "p27", "p27_usd", 100],
            ["pct", "p27_pct", "p27", "p26"], ["pct", "p26_pct", "p26", "p25"], ["count", "fc27_months", "forecast27"], ["count", "months26", "y26"], ["count", "months27", "y27"]]
    f = answer("q118", "What does the government expect households to pay for electricity in 2027?", "", spec, rows, [T],
               f"EIA's Short-Term Energy Outlook, vintage {str(vint)[:10]}: US average residential electricity price, monthly, held as USD a kWh and shown in cents (history to the latest month, forecast after); the release's own monthly rows only. A plain average of the months of each year. A forecast, not a price.")
    A["q118"]["sentence"] = (f"Higher again: EIA's outlook of {str(vint)[:7]} has US households paying {f['p27']:.1f} cents a kWh on average in 2027, {f['p27_pct']:+.1f}% on 2026 ({f['p26']:.1f} cents), "
                             f"after {f['p26_pct']:+.1f}% from 2025 ({f['p25']:.1f}). A forecast, before inflation.")

    # ---------------- q119: the cleanest hour of the day, US48, 2026
    T = "carbon_intensity_hourly"
    ci = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        ci.append(ch[(ch.entity == "eia930:US48") & (ch.variable == "intensity_generation") & (ch.ts_utc >= "2026-01-01T05:00:00Z")])
    ci = pd.concat(ci)
    lci = ci.ts_utc.max()
    ci["hr"] = pd.to_datetime(ci.ts_utc, utc=True).dt.tz_convert(ET).dt.hour
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"h{r.hr:02d}", f"{r.hr:02d}:00 ET") for r in ci.itertuples()]
    spec = [["mean", f"h{h:02d}", f"h{h:02d}"] for h in range(24)] + [["count", "hours", "h00"]]
    f = answer("q119", "At what hour of the day was the US grid cleanest, on average, in 2026?", "", spec, rows, [T],
               f"ERW's carbon intensity of the lower 48's generation (EIA-930 generation by fuel times emission factors, method in docs/methods/emissions.md), kg CO2 a MWh, hourly, 1 January to {lci[:10]} 2026, by the hour beginning, Eastern time. An average day: the hours shift by season.")
    hh_ = {h: f[f"h{h:02d}"] for h in range(24)}
    oc = sorted(hh_, key=lambda k: hh_[k])
    A["q119"]["order"] = oc
    A["q119"]["sentence"] = (f"Midday, not night: in 2026 the lower 48's power was cleanest from {oc[0]}:00 to {oc[0] + 1}:00 Eastern ({hh_[oc[0]]:.0f} kg CO2 a MWh on average) "
                             f"and dirtiest from {oc[-1]}:00 to {oc[-1] + 1}:00 ({hh_[oc[-1]]:.0f}), {(hh_[oc[-1]] / hh_[oc[0]] - 1) * 100:.0f}% more. At 3 am it was {hh_[3]:.0f}.")

    # ---------------- q120: refused
    refuse("q120", "Did the country make more wood pellets for heating this year than last?",
           "Refused: eia_wood_pellets_monthly holds prices (domestic and export), the number of facilities, employees and feedstock cost, to May 2026; no tonnage produced or sold is in it.",
           ["eia_wood_pellets_monthly"])

    # ================= write
    for k in ("q108_probe", "q114_missing"):
        print(k, A.pop(k))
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
    with open(os.path.join(HERE, "answersH.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
