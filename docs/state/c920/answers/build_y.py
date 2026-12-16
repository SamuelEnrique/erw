"""Chain 920, Part Y, route 1: answer the twenty questions of questions_y.md (q441 to q460) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q441.csv to q460.csv,
their .py and .do files, and answersY.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_y.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(441, 461)]

def _verdicts():
    """Each table's ERW verdict: the last column of docs/licenses.md's table headed | Table | Publishers | Verdict today |."""
    import re
    v, on = {}, False
    for l in open(os.path.join(HERE, "..", "..", "..", "licenses.md"), encoding="utf-8"):
        if l.startswith("| Table | Publishers | Verdict today |"):
            assert l.rstrip().endswith("| ERW verdict |"), l
            on = True
            continue
        if on and not l.startswith("|"):
            break
        m = re.match(r"\| `([a-z0-9_]+)` \|", l) if on else None
        if m:
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            assert len(c) == 9 and m.group(1) not in v, l[:80]
            v[m.group(1)] = c[-1]
    assert len(v) > 100, len(v)
    return v


VERDICT = _verdicts()


def read(table, usecols=None, chunks=False):
    """B.read, for a table whose ERW verdict is public; any other table stops the build."""
    if VERDICT.get(table) != "public":
        raise SystemExit(f"refused: the ERW verdict of {table} in docs/licenses.md is {VERDICT.get(table, 'not listed')!r}, not public")
    return B.read(table, usecols=usecols, chunks=chunks)

ET = "America/New_York"
STATES = ['AK', 'AL', 'AR', 'AZ', 'CA', 'CO', 'CT', 'DC', 'DE', 'FL', 'GA', 'HI', 'IA', 'ID', 'IL', 'IN', 'KS', 'KY', 'LA', 'MA', 'MD', 'ME', 'MI', 'MN', 'MO', 'MS',
          'MT', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA', 'VT', 'WA', 'WI', 'WV', 'WY']


def row(table, entity, variable, ts, value, role, label=""):
    return {"table": table, "entity": entity, "variable": variable, "ts_utc": ts, "value": float(value), "role": role, "label": str(label)}


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def main():
    import datetime
    import statistics
    import pandas as pd

    def day(d):
        return f"{int(d[8:10])} {MON[int(d[5:7]) - 1]} {d[:4]}"

    # ================= DP. At home, at the turn of the year
    # ---------------- q441: the Christmas lights at five against one in the afternoon
    T1 = "epa_avert_marginal_co2_hourly"
    av = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    OFF = {"avert:texas": 6, "avert:california": 8}
    av = av.assign(t=pd.to_datetime(av.ts_utc.str[:19]) - pd.to_timedelta(av.entity.map(OFF), unit="h"))
    av = av[av.t.dt.year == 2023]
    rows = []; spec = []
    for r in av.itertuples():
        k = r.entity.split(":")[1]
        rows.append(row(T1, r.entity, r.variable, r.ts_utc, r.value, f"year_{k}", f"{r.t:%Y-%m-%d %H:00} local standard time"))
        if r.t.month == 12 and r.t.hour in (13, 17):
            rows.append(row(T1, r.entity, r.variable, r.ts_utc, r.value, f"dec{r.t.hour}_{k}", f"{r.t:%Y-%m-%d %H:00} local standard time"))
    for k in ("texas", "california"):
        spec += [["mean", f"dec_17_{k}", f"dec17_{k}"], ["mean", f"dec_13_{k}", f"dec13_{k}"], ["ratio", f"dec_ratio_{k}", f"dec_17_{k}", f"dec_13_{k}"],
                 ["count", f"days_{k}", f"dec17_{k}"], ["mean", f"year_mean_{k}", f"year_{k}"]]
    f = answer("q441", "When the Christmas lights go on at five in the evening, how much CO2 comes with each extra kilowatt-hour, against the same kilowatt-hour at one in the afternoon?", "", spec, rows, [T1],
               "EPA AVERT v4.3, the marginal CO2 rate of each hour of 2023 (the only year held), Texas and California only, kg of CO2 for each MWh of fossil generation an extra "
               "load calls for, as the ERW computes it from AVERT's regional data files: the mean over December's 31 days of the hour starting 17:00 local standard time, against the hour "
               "starting 13:00. A rate at the fossil plants' output, not at the home's meter (the grid's losses are not added), and of 2023's fleet, not today's. The rest of the country is not held.")
    A["q441"]["sentence"] = (f"A little more, in the two regions held: in December 2023 an extra kilowatt-hour at five in the evening came with {f['dec_17_texas']:.0f} g of CO2 in Texas, against "
                             f"{f['dec_13_texas']:.0f} g at one in the afternoon ({(f['dec_ratio_texas'] - 1) * 100:+.0f}%), and {f['dec_17_california']:.0f} g against {f['dec_13_california']:.0f} g "
                             f"in California ({(f['dec_ratio_california'] - 1) * 100:+.0f}%). Only 2023, and only Texas and California, are held.")

    # ---------------- q442: the part of the country that grew most
    T2 = "subregion_demand_growth"
    sg = read(T2, usecols=["entity", "variable", "ts_utc", "value", "node"])
    sg = sg[(sg.variable == "avg_growth_pct") & sg.ts_utc.str.startswith("2025")]
    rows = [row(T2, r.entity, "avg_growth_pct", r.ts_utc, r.value, "g2025", r.node) for r in sg.itertuples()]
    spec = [["count", "subregions_2025", "g2025"], ["max", "max_2025", "g2025"], ["argmax", "top_2025", "g2025"], ["min", "min_2025", "g2025"], ["argmin", "bottom_2025", "g2025"]]
    f = answer("q442", "Which part of the country used the most more electricity this year than last?", "", spec, rows, [T2],
               "The ERW's derived table of EIA-930's sub-regions (the parts of a grid that EIA reports, from 2019): the growth of each sub-region's average demand, 2025 on 2024, "
               "where at least 95 percent of each year's hours are held. 2026 is not yet a whole year and holds no growth. Sub-regions are reported only inside some grids "
               "(PJM, SPP, NYISO, ISO-NE, PNM, ERCOT, MISO, CAISO and others); the rest of the country has none.")
    g = A["q442"]["figures"]
    v = sorted(sg.value)
    g["second_2025"] = v[-2]; g["grew_2025"] = sum(1 for x in v if x > 0); g["median_2025"] = statistics.median(v); g["over_10_2025"] = sum(1 for x in v if x >= 10)
    A["q442"]["sentence"] = (f"Refused for 2026, which is not yet whole. In 2025, of the {f['subregions_2025']:.0f} sub-regions held, {f['top_2025']} grew most: its average demand rose "
                             f"{f['max_2025']:.1f}% on 2024; the next was {g['second_2025']:.1f}%. {g['grew_2025']} of {f['subregions_2025']:.0f} grew; the median grew {g['median_2025']:.1f}%.")

    # ---------------- q443: wind and sun together, the US, Canada and Mexico
    T3 = "eia_international_electricity_annual"
    ie = read(T3, usecols=["entity", "variable", "ts_utc", "value", "node"])
    ie = ie[(ie.variable == "generation") & ie.ts_utc.str[:4].isin(["2014", "2024"]) & ie.value.notna()]
    rows = []; spec = []
    for r in ie.itertuples():
        c, p = r.entity.split(":")[1:3]; y = r.ts_utc[:4]
        if p == "2":
            rows.append(row(T3, r.entity, "generation", r.ts_utc, r.value, f"tot_{c}_{y}", r.node))
        elif p in ("37", "116"):
            rows.append(row(T3, r.entity, "generation", r.ts_utc, r.value, f"ws_{c}_{y}", r.node))
            if p == "37":
                rows.append(row(T3, r.entity, "generation", r.ts_utc, r.value, f"wind_{c}_{y}", r.node))
    have = {x["role"] for x in rows}
    for c in ("USA", "CAN", "MEX"):
        for y in ("2014", "2024"):
            if {f"tot_{c}_{y}", f"wind_{c}_{y}"} <= have and len([x for x in rows if x["role"] == f"ws_{c}_{y}"]) == 2:
                spec += [["val", f"tot_{c}_{y}", f"tot_{c}_{y}"], ["sum", f"ws_{c}_{y}", f"ws_{c}_{y}"], ["sum", f"wind_{c}_{y}", f"wind_{c}_{y}"],
                         ["share", f"ws_share_{c}_{y}", f"ws_{c}_{y}", f"tot_{c}_{y}"], ["share", f"wind_share_{c}_{y}", f"wind_{c}_{y}", f"tot_{c}_{y}"]]
    f = answer("q443", "Which country makes the largest share of its electricity from wind and sun together, and where is the US?", "", spec, rows, [T3],
               "Refused for the world: the ERW's copy of EIA's International Energy Statistics holds only the US, Canada and Mexico. For those three: wind (EIA product 37) and solar "
               "(product 116) generation over all generation (product 2), 2024 (the newest year held) and 2014, billion kWh as EIA gives them.")
    A["q443"]["sentence"] = (f"Refused for the world: the table holds only the US, Canada and Mexico. Of the three, the US made the largest share from wind and sun in 2024, "
                             f"{f['ws_share_USA_2024']:.1f}% (against {f['ws_share_USA_2014']:.1f}% in 2014), Mexico {f['ws_share_MEX_2024']:.1f}% and Canada {f['ws_share_CAN_2024']:.1f}%.")

    # ---------------- q444: coal plants, harder or not
    T4 = "eia_capacity_factors_monthly"
    cf = read(T4, usecols=["entity", "variable", "ts_utc", "value", "node"])
    cf = cf[(cf.variable == "capacity_factor") & cf.entity.isin(["eia_epa_cf:coal:all", "eia_epa_cf:natural_gas:combined_cycle"])]
    rows = []; spec = []
    for r in cf.itertuples():
        f_ = r.entity.split(":")[1]
        rows.append(row(T4, r.entity, "capacity_factor", r.ts_utc, r.value, f"cf_{f_}_{r.ts_utc[:4]}", f"{r.node}, {r.ts_utc[:7]}"))
    for f_ in ("coal", "natural_gas"):
        for y in ("2023", "2024", "2025"):
            spec += [["mean", f"cfr_{f_}_{y}", f"cf_{f_}_{y}"], ["scale", f"cf_{f_}_{y}", f"cfr_{f_}_{y}", 100], ["count", f"months_{f_}_{y}", f"cf_{f_}_{y}"]]
    spec += [["max", "coal_max_r_2025", "cf_coal_2025"], ["scale", "coal_max_month_2025", "coal_max_r_2025", 100], ["argmax", "coal_max_month_label", "cf_coal_2025"]]
    f = answer("q444", "Did the country's coal power plants run harder this year than last?", "", spec, rows, [T4],
               "Refused for 2026: EIA's Electric Power Annual tables 4.8.A and 4.8.B, as held, run from January 2023 to December 2025. The capacity factor a month of the country's coal plants "
               "(and, beside them, gas combined-cycle plants), as EIA computes it on time-adjusted capacity; a year's figure here is the plain mean of its twelve months.")
    g = A["q444"]["figures"]
    cc = {r.ts_utc[:7]: r.value for r in cf.itertuples() if r.entity == "eia_epa_cf:coal:all"}
    g["coal_months_higher_2025"] = sum(1 for m in range(1, 13) if cc[f"2025-{m:02d}"] > cc[f"2024-{m:02d}"])
    A["q444"]["sentence"] = (f"Refused for 2026, not yet held. In 2025 they did: the country's coal plants ran at {f['cf_coal_2025']:.1f}% of their capacity on average, against "
                             f"{f['cf_coal_2024']:.1f}% in 2024 and {f['cf_coal_2023']:.1f}% in 2023 (the first year held), higher in {g['coal_months_higher_2025']} of 12 months than a year before. "
                             f"Gas combined-cycle plants ran at {f['cf_natural_gas_2025']:.1f}%, against {f['cf_natural_gas_2024']:.1f}%.")

    # ---------------- q445: what the government pays to borrow
    T5 = "frb_treasury_yields"
    ty = read(T5, usecols=["entity", "variable", "ts_utc", "value"])
    ty = ty.assign(d=ty.ts_utc.str[:10])
    t10 = ty[ty.entity == "frb:tcm_10y"]
    last = t10.d.max()
    y1 = t10[t10.d <= str(int(last[:4]) - 1) + last[4:]].d.max(); y5 = t10[t10.d <= str(int(last[:4]) - 5) + last[4:]].d.max()
    rows = []; spec = []
    for r in t10.itertuples():
        rows.append(row(T5, r.entity, "yield", r.ts_utc, r.value, "t10", r.d))
    for r in ty[ty.d.isin([last, y1, y5])].itertuples():
        m = r.entity.split(":")[1]; w = {last: "now", y1: "1y", y5: "5y"}[r.d]
        rows.append(row(T5, r.entity, "yield", r.ts_utc, r.value, f"{m}_{w}", r.d))
    for m in ("tcm_2y", "tcm_10y", "tcm_30y"):
        spec += [["val", f"{m}_now", f"{m}_now"], ["val", f"{m}_1y", f"{m}_1y"], ["val", f"{m}_5y", f"{m}_5y"]]
    spec += [["max", "tcm_10y_max", "t10"], ["argmax", "tcm_10y_max_day", "t10"], ["min", "tcm_10y_min", "t10"], ["argmin", "tcm_10y_min_day", "t10"]]
    f = answer("q445", "What does the government pay to borrow for ten years now, against a year ago and five years ago?", "", spec, rows, [T5],
               f"The Federal Reserve's H.15: the market yield on US Treasury securities at constant maturity (2, 10 and 30 years), percent a year, on the newest business day held ({day(last)}), "
               f"and on the last business day held on or before the same date one year ({day(y1)}) and five years ({day(y5)}) earlier. The table begins in January 2019. A market yield, "
               "not a mortgage rate and not any project's cost of borrowing.")
    g = A["q445"]["figures"]
    g["tcm_10y_days_above_now"] = int((t10.value > f["tcm_10y_now"]).sum()); g["day_now"] = last; g["day_1y"] = y1; g["day_5y"] = y5
    A["q445"]["sentence"] = (f"{f['tcm_10y_now']:.2f}% a year on {day(last)}, against {f['tcm_10y_1y']:.2f}% a year before and {f['tcm_10y_5y']:.2f}% five years before. "
                             f"Since January 2019 (the first month held) the ten-year yield was higher on only {g['tcm_10y_days_above_now']} business days; its highest was {f['tcm_10y_max']:.2f}% "
                             f"({f['tcm_10y_max_day']}).")

    # ================= DQ. Texas's batteries and reserves
    # ---------------- q446: what Texas pays to keep power in reserve
    T6 = "ercot_as_prices_monthly"
    ap = read(T6, usecols=["entity", "variable", "ts_utc", "value"])
    ap = ap[ap.variable.isin(["mcpc_dam_mean", "mcpc_dam_hours"]) & (ap.ts_utc.str[5:7] <= "10")]
    pv = ap.pivot_table(index=["entity", "ts_utc"], columns="variable", values="value", aggfunc="last").reset_index()
    rows = []; spec = []; g6 = {}
    NAME = {"REGUP": "regulation up", "REGDN": "regulation down", "RRS": "responsive reserve", "NSPIN": "non-spinning reserve", "ECRS": "ERCOT contingency reserve"}
    for s in NAME:
        for y in range(2018, 2027):
            x = pv[(pv.entity == f"ercot:{s}") & (pv.ts_utc.str[:4] == str(y))].dropna(subset=["mcpc_dam_hours", "mcpc_dam_mean"])
            if len(x) == 10:
                for r in x.itertuples():
                    rows.append(row(T6, r.entity, "mcpc_dam_mean", r.ts_utc, r.mcpc_dam_mean, f"{s}_{y}", f"{r.ts_utc[:7]}, a month's mean; weight {r.mcpc_dam_hours:.0f} hours"))
                spec += [["mean", f"plain_{s}_{y}", f"{s}_{y}"]]
                g6[f"{s}_{y}"] = (x.mcpc_dam_mean * x.mcpc_dam_hours).sum() / x.mcpc_dam_hours.sum()
    f = answer("q446", "What does Texas pay to keep power in reserve now, against the years before the batteries came?", "", spec, rows, [T6],
               "The ERW's monthly roll-up of ERCOT's day-ahead market clearing prices for capacity (USD for each MW held in reserve for an hour), each reserve service: January to October "
               "of each year (the table ends with October 2026), the monthly means weighted by each month's hours with a price. ECRS began in June 2023. The table does not say why prices "
               "moved; batteries are not in it.")
    A["q446"]["figures"].update(g6)
    g = A["q446"]["figures"]
    A["q446"]["sentence"] = (f"Far less: from January to October 2026 ERCOT paid ${g['RRS_2026']:.2f} a MW an hour for responsive reserve, the largest service, against ${g['RRS_2023']:.2f} in the "
                             f"same months of 2023 ({(g['RRS_2026'] / g['RRS_2023'] - 1) * 100:+.0f}%) and ${g['RRS_2019']:.2f} in 2019; regulation up ${g['REGUP_2026']:.2f} against "
                             f"${g['REGUP_2023']:.2f}. The table does not say why.")

    # ---------------- q447: Texas's batteries a day ahead
    T7 = "ercot_storage_dam_awards_monthly"
    sa = read(T7, usecols=["entity", "variable", "ts_utc", "value"])
    sa = sa[(sa.entity == "ercot:esr_fleet") & (sa.ts_utc.str[:7] >= "2026-01") & (sa.ts_utc.str[:7] <= "2026-09")]
    rows = []; spec = []
    for k in ("energy_sold_mwh", "energy_bought_mwh", "revenue_total_usd", "revenue_energy_usd", "revenue_ancillary_usd"):
        for r in sa[sa.variable == k].itertuples():
            rows.append(row(T7, r.entity, k, r.ts_utc, r.value, k, r.ts_utc[:7]))
        spec += [["sum", k, k]]
    for r in sa[(sa.variable == "mw") & sa.ts_utc.str.startswith("2026-09")].itertuples():
        rows.append(row(T7, r.entity, "mw", r.ts_utc, r.value, "mw_sep", r.ts_utc[:7]))
    spec += [["val", "mw_sep", "mw_sep"], ["share", "ancillary_share", "revenue_ancillary_usd", "revenue_total_usd"]]
    f = answer("q447", "How much energy did Texas's batteries sell a day ahead this year, against last year?", "", spec, rows, [T7],
               "Refused against last year: the ERW's table of ERCOT's storage awards begins in December 2025. ERCOT's Energy Storage Resources, the whole fleet, day-ahead awards only, "
               "January to September 2026 (the newest month held): energy sold and bought (MWh), and the value of the awards (USD), energy and reserves. Day-ahead awards are not what "
               "the batteries earned: real-time settlement and contracts are not in the table.")
    A["q447"]["sentence"] = (f"Refused against last year (the table begins in December 2025). From January to September 2026, Texas's batteries were awarded {f['energy_sold_mwh'] / 1e6:.2f} billion kWh "
                             f"of sales a day ahead, and {f['energy_bought_mwh'] / 1e6:.2f} billion kWh of purchases to charge; {f['ancillary_share']:.0f}% of the awards' ${f['revenue_total_usd'] / 1e6:.0f} million "
                             f"was for holding power in reserve, the rest for energy.")

    # ---------------- q448: Texas's spare power in the summers ahead
    T8 = "ercot_cdr_reserve_margins"
    cd = read(T8, usecols=["entity", "variable", "ts_utc", "value", "node"])
    rows = []; spec = []
    for r in cd[cd.variable == "reserve_margin"].itertuples():
        s, k = r.entity.split(":")[1:3]; nm = f"rm_{s}_{r.ts_utc[:4]}_{k}"
        rows.append(row(T8, r.entity, "reserve_margin", r.ts_utc, r.value, nm, r.node)); spec += [["val", nm, nm]]
    for r in cd[cd.variable.isin(["operational_storage", "planned_storage", "firm_peak_load"]) & (cd.entity == "ercot_cdr:summer:peak_load")].itertuples():
        nm = f"{r.variable}_summer_{r.ts_utc[:4]}"
        rows.append(row(T8, r.entity, r.variable, r.ts_utc, r.value, nm, r.node)); spec += [["val", nm, nm]]
    f = answer("q448", "How much spare power does the Texas grid expect to have in the summers ahead, in its newest report against the one before?", "", spec, rows, [T8],
               "Refused against the report before: the ERW holds one Capacity, Demand and Reserves report, ERCOT's of December 2025 (posted 19 December 2025). Its planning reserve margin "
               "(ERCOT's: total capacity less firm peak load, over firm peak load) of each season, 2026 to 2030, at the peak load hour and at the peak net load hour; and, for summer, "
               "the firm peak load and the storage counted. ERCOT counts planned plants only once they meet its criteria (signed agreements and more), so later years count less of what "
               "will be built; and its load forecast includes large loads that have not yet connected. A planning figure, not a forecast of shortage.")
    A["q448"]["sentence"] = (f"Refused against the report before: one report is held, ERCOT's of December 2025. In it the planning reserve margin at the summer peak falls from {f['rm_summer_2026_peak_load']:.1f}% "
                             f"in 2026 to {f['rm_summer_2027_peak_load']:.1f}% in 2027 and {f['rm_summer_2028_peak_load']:.1f}% in 2028, and {f['rm_summer_2030_peak_load']:.1f}% in 2030, as the firm peak load it "
                             f"plans for rises from {f['firm_peak_load_summer_2026'] / 1e3:.1f} GW to {f['firm_peak_load_summer_2030'] / 1e3:.1f} GW. It counts only plants that meet its criteria.")

    # ---------------- q449: Texas's forecast of its solar and wind
    T9 = "ercot_wind_solar_forecast"
    wf = read(T9, usecols=["entity", "variable", "ts_utc", "value"]).drop_duplicates(["ts_utc", "variable"], keep="last")
    wp = wf.pivot(index="ts_utc", columns="variable", values="value")
    rows = []; spec = []; g9 = {}
    for s in ("solar", "wind"):
        x = wp.dropna(subset=[f"{s}_forecast_24h_mw", f"{s}_actual_mw"])
        for t, r in x.iterrows():
            rows.append(row(T9, "ercot:SYSTEM", f"{s}_actual_mw", t, r[f"{s}_actual_mw"], f"{s}_act", "an hour with both"))
            rows.append(row(T9, "ercot:SYSTEM", f"{s}_forecast_24h_mw", t, r[f"{s}_forecast_24h_mw"], f"{s}_fc", "an hour with both"))
        spec += [["count", f"{s}_hours", f"{s}_act"], ["sum", f"{s}_actual_sum", f"{s}_act"], ["sum", f"{s}_fc_sum", f"{s}_fc"]]
        g9[f"{s}_miss_pct"] = (x[f"{s}_forecast_24h_mw"] - x[f"{s}_actual_mw"]).abs().sum() / x[f"{s}_actual_mw"].sum() * 100
        g9[f"{s}_bias_pct"] = (x[f"{s}_forecast_24h_mw"] - x[f"{s}_actual_mw"]).sum() / x[f"{s}_actual_mw"].sum() * 100
        g9[f"{s}_first"] = str(x.index.min()); g9[f"{s}_last"] = str(x.index.max())
    f = answer("q449", "How far off was Texas's next-day forecast of its solar and wind power this year, against two years ago?", "", spec, rows, [T9],
               "Refused against two years ago, and for the whole year: the ERW's table of ERCOT's forecasts holds hours from 27 September 2026 only. ERCOT's system-wide forecast of wind "
               "and of solar output made a day ahead, against the actual output, MW an hour, over the hours that hold both: the sum of the hours' misses, without sign, over the sum of "
               "the output.")
    A["q449"]["figures"].update(g9)
    g = A["q449"]["figures"]
    A["q449"]["sentence"] = (f"Refused against two years ago, and for the year: only hours from 27 September 2026 are held. Over the {f['solar_hours']:.0f} hours held, the day-ahead forecast missed "
                             f"solar output by {g['solar_miss_pct']:.1f}% of what was made and wind by {g['wind_miss_pct']:.1f}%, on the high side on balance (solar {g['solar_bias_pct']:+.1f}%, "
                             f"wind {g['wind_bias_pct']:+.1f}%).")

    # ---------------- q450: Texas's scarcity charge
    T10 = "ercot_rtm_price_adders"
    ad = read(T10, usecols=["entity", "variable", "ts_utc", "value"])
    ad = ad[ad.variable.isin(["rtorpa_mean", "rtrdpa_mean"])]
    orp = ad[ad.variable == "rtorpa_mean"]
    end = orp[orp.ts_utc.str.startswith("2025")].ts_utc.max()[4:]
    rows = []; spec = []
    for y in range(2015, 2026):
        x = orp[(orp.ts_utc.str[:4] == str(y)) & (orp.ts_utc.str[4:] <= end)]
        for r in x[x.value > 0].itertuples():
            rows.append(row(T10, r.entity, "rtorpa_mean", r.ts_utc, r.value, f"pos_{y}", "an hour with an adder above zero"))
        rows.append(row(T10, "ercot:system", "rtorpa_mean hours held", f"{y}-01-01T00:00:00Z", len(x), f"held_{y}", f"{len(x)} hours held, 1 January to {end[1:6]} (UTC), counted"))
        spec += [["count", f"rtorpa_hours_{y}", f"pos_{y}"], ["val", f"held_{y}", f"held_{y}"]]
    rd = ad[ad.variable == "rtrdpa_mean"]
    for y in sorted(set(rd.ts_utc.str[:4])):
        x = rd[rd.ts_utc.str[:4] == y]
        for r in x.itertuples():
            rows.append(row(T10, r.entity, "rtrdpa_mean", r.ts_utc, r.value, f"rd_{y}", "an hour held"))
            if r.value > 0:
                rows.append(row(T10, r.entity, "rtrdpa_mean", r.ts_utc, r.value, f"rdpos_{y}", "an hour above zero"))
        spec += [["count", f"rtrdpa_held_{y}", f"rd_{y}"], ["count", f"rtrdpa_hours_{y}", f"rdpos_{y}"]]
    f = answer("q450", "How often did the Texas grid add a scarcity charge to its price this year, against the years before?", "", spec, rows, [T10],
               f"ERCOT's real-time reserve price adders (USD/MWh), an hour's time-weighted mean. The on-line reserve price adder (RTORPA, the scarcity adder of the operating reserve demand "
               f"curve): the hours above zero from 1 January to {end[1:6]} (UTC) of each year from 2015, the same span as 2025 holds; the table holds no RTORPA after that hour of 2025, "
               "when ERCOT's market changed (real-time co-optimisation). The reliability deployment price adder (RTRDPA), held from December 2025: hours above zero. Two different adders; "
               "they are not added together.")
    g = A["q450"]["figures"]
    g["last_rtorpa_hour_month"] = int(end[1:3]); g["last_rtorpa_hour_day"] = int(end[4:6])
    A["q450"]["sentence"] = (f"Rarely, then not at all: the scarcity adder was above zero in {f['rtorpa_hours_2025']:.0f} hours of 2025 (to {g['last_rtorpa_hour_day']} December, UTC), against "
                             f"{f['rtorpa_hours_2024']:.0f} in the same span of 2024 and {f['rtorpa_hours_2023']:.0f} of 2023; it ends there, with the market's change. Another adder, for "
                             f"reliability deployments, was above zero in {f['rtrdpa_hours_2026']:.0f} hours of 2026.")

    # ================= DR. Wind, sun and batteries, built and bought
    # ---------------- q451: the Southwest Power Pool's wind turned away
    T11 = "spp_curtailment_daily"
    sp = read(T11, usecols=["entity", "variable", "ts_utc", "value"])
    last = sp[sp.entity == "spp:SPP"].ts_utc.max()[:10]
    rows = []; spec = []; g11 = {}
    for r in sp.itertuples():
        d = r.ts_utc[:10]; y = int(d[:4])
        if r.entity == "spp:SWPW":
            if d[:4] == "2026" and r.variable in ("curtailed_wind_mwh", "curtailed_solar_mwh"):
                rows.append(row(T11, r.entity, r.variable, r.ts_utc, r.value, f"swpw_{r.variable.split('_')[1]}_2026", d))
            continue
        if r.variable == "curtailed_wind_mwh" and y >= 2015:
            if y < 2026:
                rows.append(row(T11, r.entity, r.variable, r.ts_utc, r.value, f"wf{y}", d))
            if d[5:] <= last[5:]:
                rows.append(row(T11, r.entity, r.variable, r.ts_utc, r.value, f"wy{y}", d))
        elif r.variable == "curtailed_solar_mwh" and y >= 2015 and d[5:] <= last[5:]:
            rows.append(row(T11, r.entity, r.variable, r.ts_utc, r.value, f"sy{y}", d))
        elif r.variable in ("curtailed_wind_economic_mwh", "curtailed_wind_manual_mwh", "curtailed_wind_redispatch_mwh") and y == 2026:
            rows.append(row(T11, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable}_2026", f"{d}: a part of the total, never added to it"))
    have = {x["role"] for x in rows}
    for y in range(2015, 2027):
        for nm, rl in ((f"wind_ytd_{y}", f"wy{y}"), (f"solar_ytd_{y}", f"sy{y}")) + (((f"wind_full_{y}", f"wf{y}"),) if y < 2026 else ()):
            if rl in have:
                spec += [["sum", nm, rl]]
            else:
                g11[nm] = 0.0
    for k in ("curtailed_wind_economic_mwh_2026", "curtailed_wind_manual_mwh_2026", "curtailed_wind_redispatch_mwh_2026", "swpw_wind_2026", "swpw_solar_2026"):
        spec += [["sum", k, k]] if k in have else []
    spec += [["pct", "wind_change_ytd", "wind_ytd_2026", "wind_ytd_2025"]]
    f = answer("q451", "How much wind power did the grid of the central plains (the Southwest Power Pool) turn away this year, against last year?", "", spec, rows, [T11],
               f"SPP's wind and solar curtailment reports, MWh a day by Central date, the SPP balancing area (spp:SPP; SPP's western area, SWPW, is counted apart): 1 January to "
               f"{day(last)} of each year from 2015 (the first full year held), and each full year 2015 to 2025. 2026's parts, economic, manual and redispatch, as SPP marks them, are a "
               "lower level of the total and are never added to it.")
    A["q451"]["figures"].update(g11)
    g = A["q451"]["figures"]
    g["last_day_month"] = int(last[5:7]); g["last_day_day"] = int(last[8:10])
    A["q451"]["sentence"] = (f"About as much as last year: SPP curtailed {f['wind_ytd_2026'] / 1e6:.2f} billion kWh of wind from 1 January to {day(last)}, against {f['wind_ytd_2025'] / 1e6:.2f} "
                             f"billion on the same days of 2025 ({f['wind_change_ytd']:+.1f}%) and {f['wind_ytd_2024'] / 1e6:.2f} billion in 2024; in 2015, the first full year held, "
                             f"{f['wind_ytd_2015'] / 1e6:.2f} billion. Most of 2026's was marked redispatch ({f['curtailed_wind_redispatch_mwh_2026'] / 1e6:.2f} billion kWh).")

    # ---------------- q452: solar with a battery on a long contract
    T12 = "lbnl_hybrid_ppa_prices"
    hp = read(T12, usecols=["event_id", "event_date", "price", "x_kind", "x_pv_usd_mwh", "x_bess_adder_usd_mwh_pv", "x_plant", "x_state"])
    rows = []; spec = []
    for r in hp.itertuples():
        lab = f"{r.x_plant} ({r.x_state}), {r.x_kind}, executed {r.event_date}"
        rows.append(row(T12, r.event_id, "price", r.event_date, r.price, "all", lab))
        rows.append(row(T12, r.event_id, "price", r.event_date, r.price, f"y{r.event_date[:4]}", lab))
        if r.x_kind == "greenfield":
            rows.append(row(T12, r.event_id, "price", r.event_date, r.price, "green", lab))
        if pd.notna(r.x_pv_usd_mwh) and pd.notna(r.x_bess_adder_usd_mwh_pv) and str(r.x_pv_usd_mwh) != "" and str(r.x_bess_adder_usd_mwh_pv) != "":
            rows.append(row(T12, r.event_id, "x_pv_usd_mwh", r.event_date, r.x_pv_usd_mwh, "pvpart", lab))
            rows.append(row(T12, r.event_id, "x_bess_adder_usd_mwh_pv", r.event_date, r.x_bess_adder_usd_mwh_pv, "adder", lab))
            rows.append(row(T12, r.event_id, "price", r.event_date, r.price, "splitprice", lab))
    spec = [["count", "ppas", "all"], ["count", "greenfield", "green"], ["count", "split", "pvpart"]]
    ys = sorted({x["role"][1:] for x in rows if x["role"].startswith("y")})
    spec += [["count", f"n_{y}", f"y{y}"] for y in ys]
    f = answer("q452", "What does solar power with a battery cost on a long contract, against solar alone?", "", spec, rows, [T12],
               "Berkeley Lab, Utility-Scale Solar (2025 Data Update), PV plus battery hybrid PPAs, one row a contract, in 2024 dollars per MWh of PV output: the median combined price; "
               "where LBNL splits a contract's price, the median of its PV part and of its battery adder (per MWh of PV). Most contracts are in the West (California, Hawaii, Nevada); "
               "few are recent (4 executed in 2025). A median of a few contracts, not a market price.")
    g = A["q452"]["figures"]
    med = lambda rl: statistics.median(x["value"] for x in rows if x["role"] == rl)
    g["median_all"] = med("all"); g["median_greenfield"] = med("green"); g["median_pv_part"] = med("pvpart"); g["median_adder"] = med("adder"); g["median_price_split"] = med("splitprice")
    for y in ys:
        g[f"median_{y}"] = med(f"y{y}")
    A["q452"]["sentence"] = (f"About ${g['median_all']:.0f} a MWh of solar output (2024 dollars), the median of {f['ppas']:.0f} contracts. Where Berkeley Lab splits the price "
                             f"({f['split']:.0f} contracts), the solar part's median was ${g['median_pv_part']:.0f} and the battery added ${g['median_adder']:.0f}. "
                             f"The {f['n_2025']:.0f} contracts of 2025 had a median of ${g['median_2025']:.0f}.")

    # ---------------- q453: wind turbine orders
    T13 = "lbnl_wind_turbine_orders"
    wo = read(T13, usecols=["event_id", "event_date", "price"])
    rows = []
    for r in wo.itertuples():
        rows.append(row(T13, r.event_id, "price", r.event_date, r.price, "all", r.event_date))
        rows.append(row(T13, r.event_id, "price", r.event_date, r.price, f"o{r.event_date[:4]}", r.event_date))
    oy = sorted({r.event_date[:4] for r in wo.itertuples()})
    spec = [["count", "orders", "all"]] + [["count", f"orders_{y}", f"o{y}"] for y in oy]
    f = answer("q453", "Are more wind turbines being ordered now than a few years ago?", "", spec, rows, [T13],
               "Refused for now: Berkeley Lab's list of reported US wind turbine orders, as held, runs from February 1997 to July 2016, and is a list of orders whose price was reported "
               "(USD/kW, 2025 dollars), not of every order placed. Given only to show what the table holds.")
    g = A["q453"]["figures"]
    g["median_price"] = statistics.median(wo.price)
    A["q453"]["sentence"] = (f"Refused: the table lists {f['orders']:.0f} reported orders with a price, the last of them in July 2016; it cannot say how many turbines are ordered now.")

    # ---------------- q454: who owns the batteries
    T14 = "storage_owners_monthly"
    so = read(T14, usecols=["entity", "variable", "ts_utc", "value", "x_owner"])
    so = so[so.ts_utc.str.startswith("2026-10")]
    rows = []; spec = []
    for r in so[(so.variable == "us_operating_mw") & so.entity.str.startswith("eia860:utility:")].itertuples():
        rows.append(row(T14, r.entity, "us_operating_mw", r.ts_utc, r.value, "own", r.x_owner))
    for k in ("us_top5_share_pct", "us_top10_share_pct", "us_owners_operating", "us_owners_planned"):
        for r in so[so.variable == k].itertuples():
            rows.append(row(T14, r.entity, k, r.ts_utc, r.value, k, k)); spec += [["val", k, k]]
    spec += [["count", "owners_counted", "own"], ["sum", "mw_all", "own"], ["max", "mw_rank1", "own"], ["argmax", "owner_rank1", "own"], ["share", "top1_share", "mw_rank1", "mw_all"]]
    f = answer("q454", "Which companies own the most grid batteries in the US?", "", spec, rows, [T14],
               "The ERW's table of battery owners, from EIA-860M's inventory of October 2026: each reporting company's operating battery capacity in the US (nameplate MW), as EIA "
               "names the company. The company that reports a battery to EIA is its operator or owner as EIA records it; a project's investors are not in the table.")
    g = A["q454"]["figures"]
    own = sorted(((x["value"], x["label"]) for x in rows if x["role"] == "own"), reverse=True)
    for i in range(5):
        g[f"mw_rank{i + 1}"] = own[i][0]; g[f"owner_rank{i + 1}"] = own[i][1]
    g["top5_share"] = sum(v_ for v_, _ in own[:5]) / f["mw_all"] * 100
    A["q454"]["sentence"] = (f"No company owns much of it: in October 2026 the largest, {g['owner_rank1']}, reported {g['mw_rank1'] / 1e3:.2f} GW, {f['top1_share']:.1f}% of the "
                             f"{f['mw_all'] / 1e3:.1f} GW operating; the five largest held {g['top5_share']:.0f}%, and {f['owners_counted']:.0f} companies reported batteries.")

    # ================= DS. The long view, and the fuel
    # ---------------- q455: the utilities' own forecasts
    T15 = "ferc714_forecast_growth"
    fg = read(T15, usecols=["entity", "variable", "ts_utc", "value", "x_report_year"])
    fg = fg[(fg.variable == "summer_peak_revision_1y_pct") & (fg.ts_utc.str[:4].astype(int) == fg.x_report_year.astype(int) + 5)]
    rows = []; spec = []; g15 = {}
    for ry, x in fg.groupby(fg.x_report_year.astype(int)):
        for r in x.itertuples():
            rows.append(row(T15, r.entity, "summer_peak_revision_1y_pct", r.ts_utc, r.value, f"r{ry}", f"filing of report year {ry}, forecast of {r.ts_utc[:4]}"))
        spec += [["count", f"areas_{ry}", f"r{ry}"]]
        g15[f"raised_{ry}"] = int((x.value > 0).sum()); g15[f"lowered_{ry}"] = int((x.value < 0).sum()); g15[f"median_{ry}"] = statistics.median(x.value)
    f = answer("q455", "How fast do the utilities themselves expect their busiest hour to grow over the next ten years, in their newest filings against five years earlier?", "", spec, rows, [T15],
               "Refused for the growth itself: the ERW's table holds how each planning area's FERC-714 forecast moved from one filing to the next, not the forecasts' growth. What it can say: "
               "for each filing (by report year), the planning areas' revision of their summer peak forecast for the fifth year ahead, against the same year in their filing before (percent): "
               "how many raised it, how many lowered it, and the median. Planning areas differ in size; a count is not a weight.")
    A["q455"]["figures"].update(g15)
    g = A["q455"]["figures"]
    A["q455"]["sentence"] = (f"Refused for the growth itself; the table holds revisions. In the filings of report year 2025, {g['raised_2025']} of {f['areas_2025']:.0f} planning areas raised their summer peak "
                             f"forecast for five years ahead and {g['lowered_2025']} lowered it; in those of 2020, {g['raised_2020']} raised it and {g['lowered_2020']} lowered it.")

    # ---------------- q456: America's uranium mines
    T16 = "eia_uranium_production_quarterly"
    ur = read(T16, usecols=["entity", "variable", "ts_utc", "value"])
    rows = []; spec = []
    for r in ur[(ur.entity == "eia_u3o8:total") & (ur.variable == "production")].itertuples():
        nm = f"lb_{r.ts_utc[:7]}"; rows.append(row(T16, r.entity, "production", r.ts_utc, r.value, nm, f"quarter beginning {r.ts_utc[:7]}")); spec += [["val", nm, nm]]
    for r in ur[(ur.entity == "eia_uranium_facilities:total") & (ur.variable == "facilities_producing")].itertuples():
        nm = f"facilities_{r.ts_utc[:7]}"; rows.append(row(T16, r.entity, "facilities_producing", r.ts_utc, r.value, nm, r.ts_utc[:7])); spec += [["val", nm, nm]]
    spec += [["pct", "change_q2", "lb_2026-04", "lb_2025-04"]]
    f = answer("q456", "How much uranium did America's mines produce this year, against last year and the most held?", "", spec, rows, [T16],
               "Refused for the most held: EIA's Domestic Uranium Production Report, as held, gives production (pounds of U3O8 concentrate) for the five quarters from April 2025 to June "
               "2026 only; earlier production is not in the table. The number of facilities producing is held a year from 2000 (and for the second quarter of 2026).")
    A["q456"]["sentence"] = (f"Refused for the most held: production is held only from April 2025. In the first half of 2026 the mines produced {(f['lb_2026-01'] + f['lb_2026-04']) / 1e6:.2f} "
                             f"million pounds of uranium concentrate; in the second quarter {f['lb_2026-04'] / 1e6:.2f} million, against {f['lb_2025-04'] / 1e6:.2f} million a year before "
                             f"({f['change_q2']:+.0f}%).")
    A["q456"]["figures"]["half_2026"] = f["lb_2026-01"] + f["lb_2026-04"]

    # ---------------- q457: the price of uranium
    T17 = "imf_commodity_prices"
    ip = read(T17, usecols=["entity", "variable", "ts_utc", "value"])
    ip = ip[ip.entity == "imf:PCPS:PURAN"]
    nm_ = ip.ts_utc.max()[:7]; pm_ = str(int(nm_[:4]) - 1) + nm_[4:]
    rows = [row(T17, r.entity, "price", r.ts_utc, r.value, "all", r.ts_utc[:7]) for r in ip.itertuples()]
    rows += [row(T17, r.entity, "price", r.ts_utc, r.value, {nm_: "now", pm_: "y1", "2019-01": "first"}[r.ts_utc[:7]], r.ts_utc[:7]) for r in ip.itertuples() if r.ts_utc[:7] in (nm_, pm_, "2019-01")]
    spec = [["val", "price_now", "now"], ["val", "price_1y", "y1"], ["val", "price_2019_01", "first"], ["max", "price_max", "all"], ["argmax", "price_max_month", "all"],
            ["min", "price_min", "all"], ["pct", "change_1y", "price_now", "price_1y"]]
    f = answer("q457", "What does a pound of uranium cost now, against a year ago and its highest?", "", spec, rows, [T17],
               f"The IMF's primary commodity prices: uranium, USD a pound, the month's average price; {MON[int(nm_[5:]) - 1]} {nm_[:4]} (the newest month held) against the same month a year "
               "before, and the highest and lowest since January 2019 (the first month held).")
    g = A["q457"]["figures"]
    g["months_above_now"] = int((ip.value > f["price_now"]).sum())
    A["q457"]["sentence"] = (f"${f['price_now']:.2f} a pound in {MON[int(nm_[5:]) - 1]} {nm_[:4]}, against ${f['price_1y']:.2f} a year before ({f['change_1y']:+.0f}%). Since January 2019, the first month "
                             f"held, it was higher in {g['months_above_now']} months; its highest was ${f['price_max']:.2f} ({f['price_max_month']}).")

    # ---------------- q458: the world's outlook
    T18 = "eia_ieo_projections"
    io = read(T18, usecols=["entity", "variable", "ts_utc", "value", "node"])
    io = io[(io.variable == "generation") & io.node.isin(["Net generation : Total : Total World", "Net generation : Total : United States"]) & io.ts_utc.str[:4].isin(["2022", "2050"])]
    rows = []; spec = []
    for r in io.itertuples():
        k = "world" if r.node.endswith("Total World") else "us"; nm = f"{k}_{r.ts_utc[:4]}"
        rows.append(row(T18, r.entity, "generation", r.ts_utc, r.value, nm, r.node)); spec += [["val", nm, nm]]
    spec += [["pct", "world_change", "world_2050", "world_2022"], ["pct", "us_change", "us_2050", "us_2022"], ["share", "us_share_2022", "us_2022", "world_2022"],
             ["share", "us_share_2050", "us_2050", "world_2050"]]
    f = answer("q458", "How much more electricity does the government's world outlook show the world using in 2050, against the US?", "", spec, rows, [T18],
               "EIA's International Energy Outlook 2023 (the newest held), reference case: net electricity generation of the world and of the United States, 2022 (EIA's last historical year in "
               "it) and 2050 (a projection). Generation, not use; the outlook is of 2023 and is not comparable year for year with AEO2026 (q440).")
    A["q458"]["sentence"] = (f"In EIA's world outlook of 2023 (reference case), the world's generation is {f['world_change']:+.0f}% "
                             f"in 2050 on 2022, the US's {f['us_change']:+.0f}%; the US share falls from {f['us_share_2022']:.0f}% to {f['us_share_2050']:.0f}%. Projections, not data.")

    # ================= DT. Winter weather and the cold
    # ---------------- q459: Christmas Day's temperature
    T19 = "noaa_grid_weather_daily"
    nw = read(T19, usecols=["entity", "variable", "ts_utc", "value"])
    nw = nw[(nw.variable == "temperature_f") & (nw.ts_utc.str[5:10] == "12-25")]
    rows = []; spec = []; g19 = {}
    for r in nw.itertuples():
        gr = r.entity.split(":")[1]; y = int(r.ts_utc[:4])
        rows.append(row(T19, r.entity, "temperature_f", r.ts_utc, r.value, f"{gr}_{y}", f"Christmas Day {y}"))
        if y < 2025:
            rows.append(row(T19, r.entity, "temperature_f", r.ts_utc, r.value, f"{gr}_before", f"Christmas Day {y}"))
    grids = sorted(set(nw.entity.str.split(":").str[1]))
    warm = 0
    for gr in grids:
        spec += [["val", f"{gr}_2025", f"{gr}_2025"], ["mean", f"{gr}_mean_2019_2024", f"{gr}_before"]]
        x0 = nw[nw.entity == f"iso:{gr}"]; x = pd.Series(x0.value.values, index=x0.ts_utc.str[:4].values)
        rk = 1 + int((x[[str(y) for y in range(2019, 2025)]] > x["2025"]).sum()); g19[f"{gr}_rank_2025"] = rk; warm += rk == 1
    g19["grids"] = len(grids); g19["grids_warmest_2025"] = warm
    f = answer("q459", "Was last Christmas Day warmer or colder than the Christmases before, where the grid's weather is measured?", "", spec, rows, [T19],
               "NOAA's hourly airport observations, as the ERW weights five stations a grid into each grid's daily mean temperature (degrees F), seven grids (CAISO, ERCOT, ISO-NE, MISO, "
               "NYISO, PJM, SPP): Christmas Day 2025 against Christmas Day 2019 to 2024 (2019 is the first held). Seven Christmases are too few for a trend. Snow is not in the table.")
    A["q459"]["figures"].update(g19)
    g = A["q459"]["figures"]
    g["warmer_than_mean_2025"] = sum(1 for gr in grids if f[f"{gr}_2025"] > f[f"{gr}_mean_2019_2024"])
    GN = {"caiso": "California", "ercot": "Texas", "isone": "New England", "miso": "MISO", "nyiso": "New York", "pjm": "PJM", "spp": "SPP"}
    cold = [GN[gr] for gr in grids if f[f"{gr}_2025"] <= f[f"{gr}_mean_2019_2024"]]
    top = [GN[gr] for gr in grids if g[f"{gr}_rank_2025"] == 1]
    A["q459"]["sentence"] = (f"Warmer than the mean of 2019 to 2024 in {g['warmer_than_mean_2025']} of the {g['grids']} grids, and the warmest of the seven Christmases held in "
                             f"{g['grids_warmest_2025']} ({', '.join(top)}: {f['spp_2025']:.0f} F against a mean of {f['spp_mean_2019_2024']:.0f} F); Texas {f['ercot_2025']:.0f} F against "
                             f"{f['ercot_mean_2019_2024']:.0f} F. Colder than the mean: {', '.join(cold)}.")
    assert top == ["SPP"], top

    # ---------------- q460: Alberta's winter peak
    T20 = "aeso_alberta_load_hourly"
    al = read(T20, usecols=["entity", "variable", "ts_utc", "value"])
    al = al.assign(m=al.ts_utc.str[:7])
    SEA = {"peak_janfeb_2025": ("2025-01", "2025-02"), "peak_summer_2025": ("2025-06", "2025-08"), "peak_winter_2025_26": ("2025-12", "2026-02"), "peak_summer_2026": ("2026-06", "2026-08")}
    rows = [row(T20, r.entity, "ail_demand", r.ts_utc, r.value, "all", r.ts_utc) for r in al.itertuples()]
    spec = [["count", "hours", "all"], ["max", "peak_all", "all"], ["argmax", "peak_all_hour", "all"]]
    for nm, (a, b) in SEA.items():
        for r in al[(al.m >= a) & (al.m <= b)].itertuples():
            rows.append(row(T20, r.entity, "ail_demand", r.ts_utc, r.value, nm, r.ts_utc))
        spec += [["max", nm, nm], ["argmax", f"{nm}_hour", nm]]
    f = answer("q460", "Did Alberta use more electricity in its busiest hour last winter than ever before?", "", spec, rows, [T20],
               "Refused for 'ever': the AESO's Alberta internal load, as held, begins on 1 January 2025. The highest hour (MW) of January and February 2025, summer 2025 (June to August), "
               "winter 2025-26 (December 2025 to February 2026) and summer 2026; hours in UTC as stored.")
    tl = pd.Timestamp(f["peak_winter_2025_26_hour"][:19]) - pd.Timedelta(hours=7)
    A["q460"]["figures"]["peak_local"] = f"{tl.hour}:00 MST on {tl.day} {MON[tl.month - 1]} {tl.year}"
    A["q460"]["sentence"] = (f"Refused for 'ever': the table begins in January 2025. Last winter's busiest hour, {f['peak_winter_2025_26'] / 1e3:.2f} GW (the hour starting {A['q460']['figures']['peak_local']} in Alberta), was the highest held, "
                             f"against {f['peak_janfeb_2025'] / 1e3:.2f} GW in January and February 2025 and {f['peak_summer_2026'] / 1e3:.2f} GW in summer 2026.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_y.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersY.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
