"""Chain 920, Part AE, route 1: answer the twenty questions of questions_ae.md (q561 to q580) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q561.csv to q580.csv,
their .py and .do files, and answersAE.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_ae.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(561, 581)]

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


MONTH = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
EU27 = {"AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PL",
        "PT", "RO", "SE", "SI", "SK"}
GEO = {"MK": "North Macedonia", "NO": "Norway", "FI": "Finland", "RO": "Romania", "IE": "Ireland", "BG": "Bulgaria", "NL": "the Netherlands",
       "FR": "France", "LT": "Lithuania", "EE": "Estonia", "SE": "Sweden", "DE": "Germany", "MT": "Malta", "DK": "Denmark", "ES": "Spain"}
STNAME = {"WY": "Wyoming", "WV": "West Virginia", "IL": "Illinois", "AR": "Arkansas", "TX": "Texas", "PA": "Pennsylvania"}


def main():
    import collections
    import pandas as pd

    def num(s):
        return pd.to_numeric(s, errors="coerce")

    def drop_(q, *ks):
        for k in ks:
            A[q]["figures"].pop(k, None)

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    # ================= FA. The plants in winter
    # ---------------- q561: California's curtailed solar and wind
    T = "caiso_curtailment_intervals"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "freq"], chunks=True):
        parts.append(ch[(ch.freq == "P1D") & ch.variable.isin(["curtailed_solar_day_mwh", "curtailed_wind_day_mwh"])])
    cu = pd.concat(parts); assert set(cu.unit) == {"MWh"}
    newest = cu.ts_utc.max()[:10]; md = newest[5:]
    rows = []; spec = []
    for y in ("2026", "2021"):
        s = cu[(cu.ts_utc.str[:4] == y) & (cu.ts_utc.str[5:10] <= md)]
        for fu in ("solar", "wind"):
            sf = s[s.variable == f"curtailed_{fu}_day_mwh"]
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{fu}_{y}", r.ts_utc[:10]) for r in sf.itertuples()]
            spec.append(["sum", f"{fu}_mwh_span_{y}", f"{fu}_{y}"])
        spec += [["count", f"days_span_{y}", f"solar_{y}"]]
    for y in range(2019, 2026):
        s = cu[cu.ts_utc.str[:4] == str(y)]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"y{y}", r.ts_utc[:10]) for r in s.itertuples()]
        spec.append(["sum", f"total_mwh_year_{y}", f"y{y}"])
    for y in (2019, 2020, 2022, 2023, 2024, 2025):   # added 10:52 UTC for round Y29's posts: each year's span to the newest day of 2026
        s = cu[(cu.ts_utc.str[:4] == str(y)) & (cu.ts_utc.str[5:10] <= md)]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"span{y}", r.ts_utc[:10]) for r in s.itertuples()]
        spec.append(["sum", f"total_mwh_span_{y}", f"span{y}"])
    f = answer("q561", "How much solar and wind power did California's grid turn away in 2026, against five years ago?", "", spec, rows, [T],
               f"CAISO, wind and solar curtailment, its day rows (MWh a Pacific day, every day held, zero included; they equal the sums of the five-minute "
               f"rows to 2025 and of the hourly rows by reason from 2026, which are not added again): 1 January to {newest[8:].lstrip('0')} "
               f"{MONTH[int(newest[5:7])]} 2026, the newest day held, against the same days of 2021; whole years 2019 to 2025; and the same days of each year 2019 to 2025. Curtailment is what "
               f"the grid turned down, for congestion or oversupply; the table does not say which plants.")
    for y in ("2026", "2021"):
        set_("q561", f, f"total_mwh_span_{y}", f[f"solar_mwh_span_{y}"] + f[f"wind_mwh_span_{y}"])
    set_("q561", f, "ratio_26_21", f["total_mwh_span_2026"] / f["total_mwh_span_2021"])
    set_("q561", f, "solar_share_2026_pct", 100 * f["solar_mwh_span_2026"] / f["total_mwh_span_2026"])
    set_("q561", f, "newest_day", float(newest.replace("-", "")))
    A["q561"]["sentence"] = (f"California's grid turned away {f['total_mwh_span_2026'] / 1e6:.1f} million MWh of solar and wind power from 1 January to "
                             f"{newest[8:].lstrip('0')} {MONTH[int(newest[5:7])]} 2026, {f['ratio_26_21']:.1f} times the "
                             f"{f['total_mwh_span_2021'] / 1e6:.1f} million of the same days of 2021; {f['solar_share_2026_pct']:.0f}% of it was solar.")

    # ---------------- q562: the state whose mines fed the most power plants
    T = "eia_coal_receipts_annual"
    JOIN = {"PAA": "PA", "PAB": "PA", "KYE": "KY", "KYW": "KY", "WVN": "WV", "WVS": "WV"}
    cr = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_rank", "x_mine_state", "x_plant_state"])
    cr = cr[(cr.x_rank == "All") & (cr.variable == "quantity") & cr.ts_utc.str[:4].isin(["2025", "2015"]) & cr.value.notna()]
    cr = cr.assign(ms=cr.x_mine_state.map(lambda s: JOIN.get(s, s)), y=cr.ts_utc.str[:4])
    rows = []; spec = []
    for y in ("2025", "2015"):
        s = cr[cr.y == y]
        g = s.groupby("ms").value.sum().sort_values(ascending=False)
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"all_{y}", r.ms) for r in s.itertuples()]
        top = s[s.ms == g.index[0]]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"top_{y}", r.x_plant_state) for r in top.itertuples()]
        sec = s[s.ms == g.index[1]]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"sec_{y}", r.x_plant_state) for r in sec.itertuples()]
        spec += [["sum", f"all_tons_{y}", f"all_{y}"], ["sum", f"top_tons_{y}", f"top_{y}"], ["sum", f"second_tons_{y}", f"sec_{y}"],
                 ["share", f"top_share_pct_{y}", f"top_tons_{y}", f"all_tons_{y}"]]
    f = answer("q562", "Which state's mines sent the most coal to American power plants in 2025, and to how many states?", "", spec, rows, [T],
               "EIA-923, coal receipts at power plants, each mine to each plant: the rows of rank All (EIA's sum of the ranks beside it; the rank rows are "
               "not added), short tons, by the state of the mine, 2025 (the newest year) and 2015. EIA splits Pennsylvania, Kentucky and West Virginia "
               "into two codes each; they are joined. Receipts at the plants EIA surveys; coal for other uses and for export is not in the table.")
    for y in ("2025", "2015"):
        s = cr[cr.y == y]; g = s.groupby("ms").value.sum().sort_values(ascending=False)
        for k_, v_ in ((f"top_mine_state_{y}", g.index[0]), (f"second_mine_state_{y}", g.index[1]),
                       (f"top_plant_states_{y}", float(s[(s.ms == g.index[0]) & (s.value > 0)].x_plant_state.nunique())), (f"mine_states_{y}", float(len(g)))):
            set_("q562", f, k_, v_)
    assert f["top_mine_state_2025"] == "WY"
    A["q562"]["sentence"] = (f"Wyoming's mines sent {f['top_tons_2025'] / 1e6:.0f} million tons of coal to power plants in {f['top_plant_states_2025']:.0f} states in "
                             f"2025: {f['top_share_pct_2025']:.0f}% of all the coal the plants received, against {f['top_share_pct_2015']:.0f}% in 2015. "
                             f"{STNAME[f['second_mine_state_2025']]} came next, with {f['second_tons_2025'] / 1e6:.0f} million.")

    # ---------------- q563: the Texas grid's four official peaks (refused in part: winter is not in the measure)
    T = "ercot_4cp_intervals"
    cp = read(T)
    cp = cp.assign(yr=cp.x_year.astype(str), hr=cp.x_interval_local.str[11:13], mo=cp.x_month.astype(str).str[5:7])
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "all", r.x_interval_local) for r in cp.itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "h1617", r.x_interval_local) for r in cp[cp.hr.isin(["16", "17"])].itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "hlt16", r.x_interval_local) for r in cp[cp.hr < "16"].itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "out", r.x_interval_local) for r in cp[~cp.mo.isin(["06", "07", "08", "09"])].itertuples()]
    spec = [["count", "intervals", "all"], ["count", "start_16_or_17", "h1617"], ["count", "start_before_16", "hlt16"]]
    for y in ("2025", "2018"):
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"y{y}", r.x_interval_local) for r in cp[cp.yr == y].itertuples()]
        spec += [["max", f"max_mw_{y}", f"y{y}"], ["argmax", f"max_interval_{y}", f"y{y}"]]
    spec.append(["pct", "max_change_pct", "max_mw_2025", "max_mw_2018"])
    f = answer("q563", "When did the Texas grid set its four official peaks this year: which months and hours, and did any come in winter?", "", spec, rows, [T],
               "Refused in part: ERCOT takes its four coincident peaks from the summer months, June to September, so no winter peak can be among them, and "
               "2026's are not held (ERCOT names them after the summer; 2021 is not held either). Held: the 28 intervals of 2018, 2019, 2020 and 2022 to "
               "2025, ERCOT's load in each (MW, the Total row of its calculation) and the Central time each began.")
    set_("q563", f, "years", float(cp.yr.nunique())); set_("q563", f, "months_outside_jun_sep", float((~cp.mo.isin(["06", "07", "08", "09"])).sum()))
    A["q563"]["sentence"] = (f"Refused in part: ERCOT takes its four peaks from June to September only, and 2026's are not held. Held: {f['start_16_or_17']:.0f} of "
                             f"the {f['intervals']:.0f} peak intervals of the seven years held began between 4 and 6 pm; 2025's highest, "
                             f"{f['max_mw_2025'] / 1000:.1f} GW, came on {f['max_interval_2025'][:10]}, {f['max_change_pct']:.0f}% above 2018's.")

    # ---------------- q564: dams that make no power
    T = "ornl_npd_potential"
    nd = read(T, usecols=["entity_id", "name", "geo", "capacity_mw", "potential_mwh_year"])
    nd = nd.assign(mw=num(nd.capacity_mw), mwh=num(nd.potential_mwh_year), g=nd.geo.fillna(""))
    rows = [row(T, r.entity_id, "capacity_mw", "2012-01-01T00:00:00Z", r.mw, "all", r.name) for r in nd.itertuples()]
    rows += [row(T, r.entity_id, "potential_mwh_year", "2012-01-01T00:00:00Z", r.mwh, "mwh", r.name) for r in nd[nd.mwh.notna()].itertuples()]
    top10 = nd.sort_values("mw", ascending=False).head(10)
    rows += [row(T, r.entity_id, "capacity_mw", "2012-01-01T00:00:00Z", r.mw, "top10", r.name) for r in top10.itertuples()]
    rows += [row(T, r.entity_id, "capacity_mw", "2012-01-01T00:00:00Z", r.mw, "over100", r.name) for r in nd[nd.mw > 100].itertuples()]
    rows += [row(T, r.entity_id, "capacity_mw", "2012-01-01T00:00:00Z", r.mw, "border", r.name) for r in nd[nd.g == ""].itertuples()]
    spec = [["count", "dams", "all"], ["sum", "total_mw", "all"], ["sum", "mwh_year", "mwh"], ["max", "top_mw", "all"], ["argmax", "top_name", "all"],
            ["sum", "top10_mw", "top10"], ["share", "top10_share_pct", "top10_mw", "total_mw"], ["count", "dams_over_100mw", "over100"],
            ["count", "border_dams", "border"], ["sum", "border_mw", "border"]]
    f = answer("q564", "How much power could America get from the dams it already has that make none?", "", spec, rows, [T],
               "Oak Ridge National Laboratory, the 2012 national assessment of hydropower potential at existing dams that make no power, every dam with more "
               "than 1 MW of potential: ORNL's potential capacity (MW) and yearly energy (MWh). Estimates from flows and heads not measured at the dams "
               "(ORNL's caution); a potential, not a plan. Dams on a state border (geo empty) are not given to a state.")
    bys = nd[nd.g != ""].groupby(nd.g.str[3:]).mw.sum()
    set_("q564", f, "top_state", bys.idxmax()); set_("q564", f, "top_state_mw", float(bys.max()))
    set_("q564", f, "mwh_year_blank", float(nd.mwh.isna().sum()))
    A["q564"]["sentence"] = (f"By Oak Ridge's 2012 estimate, the {f['dams']:.0f} American dams that make no power could hold {f['total_mw'] / 1000:.1f} GW of turbines "
                             f"and make {f['mwh_year'] / 1e6:.0f} million MWh a year; the ten largest, most of them locks on the Ohio River, hold "
                             f"{f['top10_share_pct']:.0f}% of it.")

    # ---------------- q565: the CO2 behind an extra unit of power used
    T = "epa_avert_co2_rates_annual"
    av = read(T); av = av[av.variable == "co2_rate_avoided_uniform_ee"]
    rg = av[(av.ts_utc.str[:4] == "2023") & (av.entity != "avert:national")]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "reg", r.entity.split(":")[1]) for r in rg.itertuples()]
    for y in ("2023", "2017"):
        s = av[(av.entity == "avert:national") & (av.ts_utc.str[:4] == y)]
        rows.append(row(T, s.entity.iloc[0], s.variable.iloc[0], s.ts_utc.iloc[0], s.value.iloc[0], f"nat{y}", "national"))
    spec = [["max", "top_kg_mwh", "reg"], ["argmax", "top_region", "reg"], ["min", "low_kg_mwh", "reg"], ["argmin", "low_region", "reg"], ["count", "regions", "reg"],
            ["val", "national_2023", "nat2023"], ["val", "national_2017", "nat2017"], ["ratio", "top_over_low", "top_kg_mwh", "low_kg_mwh"]]
    f = answer("q565", "Which part of the country's grid gives off the most carbon dioxide for each extra unit of power used?", "", spec, rows, [T],
               "EPA AVERT v4.3, the CO2 avoided by a uniform cut in demand (co2_rate_avoided_uniform_ee: EPA's rate for a change spread evenly over every "
               "hour, kg a retail MWh, adjusted for line losses), each of AVERT's 14 regions, 2023 (the newest year); EPA's national weighted average kept "
               "apart. A marginal rate, from a 0.5% change in each region's demand: for quick estimates, not emissions accounting (EPA). It is not the "
               "average rate of all the region's power.")
    RN = {"rocky_mountains": "the Rocky Mountains", "california": "California"}
    A["q565"]["sentence"] = (f"In 2023 each extra MWh used in the Rocky Mountains region gave off about {f['top_kg_mwh']:.0f} kg of CO2 by EPA's estimate, the most "
                             f"of its {f['regions']:.0f} regions and {f['top_over_low']:.1f} times California's {f['low_kg_mwh']:.0f} kg, the least; the national "
                             f"average was {f['national_2023']:.0f} kg, against {f['national_2017']:.0f} in 2017.")
    assert f["top_region"] == "rocky_mountains" and f["low_region"] == "california"

    # ================= FB. Abroad in winter
    # ---------------- q566: Northern Ireland's wind, winter against summer
    T = "dfe_ni_electricity_monthly"
    ni = read(T)
    ni = ni[ni.ts_utc.str[:4].isin(["2025", "2018"]) & (((ni.entity == "dfe_ni:gb-nir:wind") & (ni.variable == "renewable_generation"))
            | ((ni.entity == "dfe_ni:gb-nir:total") & ni.variable.isin(["renewable_generation", "non_renewable_generation"])))]
    rows = []; spec = []
    for r in ni.itertuples():
        k = "w" if r.entity.endswith(":wind") else "t"; y = r.ts_utc[:4]; m = int(r.ts_utc[5:7])
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}_{y}_year", r.ts_utc[:7]))
        if y == "2025" and m in (1, 2, 12):
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}_winter", r.ts_utc[:7]))
        if y == "2025" and m in (6, 7, 8):
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}_summer", r.ts_utc[:7]))
    for p, w_, t_ in (("winter", "w_winter", "t_winter"), ("summer", "w_summer", "t_summer"), ("year", "w_2025_year", "t_2025_year")):
        spec += [["sum", f"wind_mwh_{p}_2025", w_], ["sum", f"_t_{p}", t_], ["share", f"wind_share_pct_{p}_2025", f"wind_mwh_{p}_2025", f"_t_{p}"]]
    spec += [["sum", "_w18", "w_2018_year"], ["sum", "_t18", "t_2018_year"], ["share", "wind_share_pct_year_2018", "_w18", "_t18"],
             ["ratio", "winter_over_summer_mwh", "wind_mwh_winter_2025", "wind_mwh_summer_2025"]]
    f = answer("q566", "How much of Northern Ireland's electricity comes from wind in winter, against summer?", "", spec, rows, [T],
               "Department for the Economy (Northern Ireland), wind's renewable generation against all generation (the total's renewable and non-renewable "
               "generation; the fuels' own rows are its parts and not added), MWh, 2025: winter is January, February and December 2025, summer June to "
               "August; and the years 2025 and 2018 (the first held). A share of what Northern Ireland made, not of what it used: it trades power with "
               "Ireland and Great Britain.")
    A["q566"]["sentence"] = (f"Wind made {f['wind_share_pct_winter_2025']:.0f}% of Northern Ireland's electricity in the winter months of 2025 (January, February, "
                             f"December), against {f['wind_share_pct_summer_2025']:.0f}% from June to August, and in winter its turbines made "
                             f"{f['winter_over_summer_mwh']:.1f} times their summer output; {f['wind_share_pct_year_2025']:.0f}% over the year, against {f['wind_share_pct_year_2018']:.0f}% in 2018.")

    # ---------------- q567: homes' electricity prices (refused as asked); held: the share used for heating
    T = "eurostat_household_electricity_annual"
    he = read(T); he = he[(he.ts_utc.str[:4] == "2024") & he.variable.isin(["total", "space_heating"])]
    pv = he.pivot_table(index="x_geo_code", columns="variable", values="value", aggfunc="sum")
    ok = pv[(pv.total > 0) & pv.space_heating.notna()]
    rows = []; spec = []
    for g in ok.index:
        if g == "EU27_2020":
            continue
        s = he[he.x_geo_code == g]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable}_{g}", g) for r in s.itertuples()]
    s = he[he.x_geo_code == "EU27_2020"]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"eu_{r.variable}", "EU27") for r in s.itertuples()]
    spec = [["sum", "_eu_h", "eu_space_heating"], ["sum", "_eu_t", "eu_total"], ["share", "eu27_heating_pct", "_eu_h", "_eu_t"]]
    f = answer("q567", "Which European country's homes pay the most for electricity, and which the least?", "", spec, rows, [T],
               "Refused as asked: Eurostat's table held here gives homes' electricity by end use (MWh), not its price. Held: the share of homes' electricity "
               "used to heat space, 2024 (the newest year), each area that splits it (36 of Eurostat's areas, members and neighbours; the EU27 kept apart). "
               "A share of electricity only: homes heated by gas or oil use little electricity for heat.")
    sh = (100 * ok.space_heating / ok.total).drop("EU27_2020")
    for k_, v_ in (("top_heating_geo", sh.idxmax()), ("top_heating_pct", float(sh.max())), ("low_heating_geo", sh.idxmin()), ("low_heating_pct", float(sh.min())),
                   ("areas", float(len(sh)))):
        set_("q567", f, k_, v_)
    A["q567"]["sentence"] = (f"Refused as asked: prices are not held. Held: in 2024 homes in {GEO[f['top_heating_geo']]} used {f['top_heating_pct']:.0f}% of their "
                             f"electricity to heat their rooms, the most of {f['areas']:.0f} areas, and in {GEO[f['low_heating_geo']]} "
                             f"{f['low_heating_pct']:.1f}%; across the EU, {f['eu27_heating_pct']:.0f}%.")

    # ---------------- q568: Europe's public charging points
    T = "eurostat_ev_recharging_power_annual"
    ev = read(T); ev = ev[ev.x_power.isin(["TOTAL", "DC"]) & ev.x_geo_code.isin(EU27) & ev.ts_utc.str[:4].isin(["2021", "2025"])]
    rows = []; spec = []
    for pw in ("TOTAL", "DC"):
        s = ev[ev.x_power == pw]; yrs = s.groupby("x_geo_code").ts_utc.apply(lambda t: set(t.str[:4]))
        both = [g for g, ys in yrs.items() if {"2021", "2025"} <= ys]
        k = pw.lower()
        for y in ("2025", "2021"):
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}{y}", r.x_geo_code) for r in s[s.x_geo_code.isin(both) & (s.ts_utc.str[:4] == y)].itertuples()]
            spec.append(["sum", f"{k}_points_{y}", f"{k}{y}"])
        spec += [["ratio", f"{k}_ratio", f"{k}_points_2025", f"{k}_points_2021"], ["count", f"{k}_members", f"{k}2025"]]
    t25 = ev[(ev.x_power == "TOTAL") & (ev.ts_utc.str[:4] == "2025")]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "t25all", r.x_geo_code) for r in t25.itertuples()]
    spec += [["max", "top_member_points_2025", "t25all"], ["argmax", "top_member_2025", "t25all"]]
    f = answer("q568", "How fast is public charging for electric cars growing in Europe?", "", spec, rows, [T],
               "Eurostat (road_if_rchevpow), public recharging points, all powers (TOTAL) and direct current (DC, the fast ones), the EU members that give "
               "the code in both 2021 and 2025, summed; 2025 is the newest year. Points, not plugs used or power delivered; members that report one year "
               "only are left out of the sums.")
    A["q568"]["sentence"] = (f"The EU's public charging points for electric cars multiplied {f['total_ratio']:.1f} times from 2021 to 2025, to "
                             f"{f['total_points_2025'] / 1000:,.0f} thousand in the {f['total_members']:.0f} members that report both years; fast (DC) points "
                             f"{f['dc_ratio']:.1f} times. {GEO[f['top_member_2025']].capitalize() if f['top_member_2025'] != 'NL' else 'The Netherlands'} has the most, "
                             f"{f['top_member_points_2025'] / 1000:,.0f} thousand.")

    # ---------------- q569: Kazakhstan's coal (refused as asked); held: amounts only (corrected 10:22 UTC: the plant classes sum to the output)
    T = "stat_kz_kazakhstan_electricity_annual"
    kz = read(T); kz = kz.assign(k=kz.entity.str.split(":").str[2], y=kz.ts_utc.str[:4])
    rows = []; spec = []
    for y in ("2025", "2022"):
        s = kz[kz.y == y]
        for k, role in (("output", "out"), ("tpp_main", "cl"), ("tpp_secondary", "cl"), ("chpp_main", "cl"), ("chpp_secondary", "cl"), ("wind", "ws"), ("solar", "ws"), ("hydro", "hy")):
            r = s[s.k == k].iloc[0]
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{role}{y}", k))
        spec += [["sum", f"output_mwh_{y}", f"out{y}"], ["sum", f"classes_mwh_{y}", f"cl{y}"], ["sum", f"wind_solar_mwh_{y}", f"ws{y}"], ["sum", f"hydro_mwh_{y}", f"hy{y}"]]
    spec += [["pct", "output_change_pct", "output_mwh_2025", "output_mwh_2022"], ["ratio", "wind_solar_ratio", "wind_solar_mwh_2025", "wind_solar_mwh_2022"]]
    f = answer("q569", "How much of Kazakhstan's electricity comes from coal, against ten years ago?", "", spec, rows, [T],
               "Refused as asked: the Bureau of National Statistics' balance held here splits the electricity made by class of plant (electricity plants "
               "and combined heat and power plants, each of main and secondary activity), not by fuel, so coal is not held; and its first year is 2022. "
               "Held, as amounts: the output (the four classes sum to it) and the electricity column's primary production of hydro, wind and solar, MWh, "
               "2025 against 2022. The table does not say whether those primary rows are inside the output, so no share is given. Corrected at 10:22 UTC "
               "before route 1 was committed: a first draft took the four classes as thermal plants and gave a share of 100%.")
    assert abs(f["classes_mwh_2025"] - f["output_mwh_2025"]) < 1000
    A["q569"]["sentence"] = (f"Refused as asked: the table splits plants by kind, not fuel, and begins in 2022. Held: Kazakhstan made "
                             f"{f['output_mwh_2025'] / 1e6:.1f} TWh of electricity in 2025, {f['output_change_pct']:.0f}% more than in 2022; its wind and solar "
                             f"production was {f['wind_solar_mwh_2025'] / 1e6:.1f} TWh, {f['wind_solar_ratio']:.1f} times 2022's.")

    # ---------------- q570: Peru's oil
    T = "bcrp_peru_hydrocarbons_monthly"
    pe = read(T); pe = pe[(pe.entity == "bcrp_pe:crude_oil") & pe.value.notna()]; assert set(pe.unit) == {"kbbl"}
    pe = pe.assign(y=pe.ts_utc.str[:4], m=pe.ts_utc.str[5:7].astype(int))
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"y{r.y}", r.ts_utc[:7]) for r in pe[pe.y.isin(["2025", "2015"])].itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"ja{r.y}", r.ts_utc[:7]) for r in pe[pe.y.isin(["2026", "2025"]) & (pe.m <= 8)].itertuples()]
    spec = [["sum", "crude_kbbl_2025", "y2025"], ["sum", "crude_kbbl_2015", "y2015"], ["pct", "change_25_15_pct", "crude_kbbl_2025", "crude_kbbl_2015"],
            ["sum", "ja_2026_kbbl", "ja2026"], ["sum", "ja_2025_kbbl", "ja2025"], ["pct", "ja_change_pct", "ja_2026_kbbl", "ja_2025_kbbl"]]
    f = answer("q570", "Does Peru produce more or less oil than ten years ago?", "", spec, rows, [T],
               "Banco Central de Reserva del Peru (BCRPData, from INEI and MINEM), crude oil produced, thousand barrels a month; natural gas liquids are "
               "another series and not added. Whole years 2000 (the first held) to 2025; January to August 2026 against the same months of 2025.")
    full = pe[pe.y <= "2025"].groupby("y").value.sum()
    for k_, v_ in (("peak_year", float(full.idxmax())), ("peak_kbbl", float(full.max())), ("low_year", float(full.idxmin())), ("low_kbbl", float(full.min()))):
        set_("q570", f, k_, v_)
    assert f["crude_kbbl_2025"] < f["peak_kbbl"] / 2
    A["q570"]["sentence"] = (f"Peru produced {f['crude_kbbl_2025'] / 1000:.1f} million barrels of crude oil in 2025, {abs(f['change_25_15_pct']):.0f}% less than in 2015 "
                             f"and under half the {f['peak_kbbl'] / 1000:.1f} million of {f['peak_year']:.0f}; from January to August 2026, "
                             f"{abs(f['ja_change_pct']):.0f}% {'more' if f['ja_change_pct'] > 0 else 'less'} than a year before.")

    # ================= FC. The grid
    # ---------------- q571: SPP's queue by kind
    T = "spp_interconnection_queue"
    sq = read(T); sq = sq[sq.status == "active"]
    def kind(ft):
        l_ = str(ft).lower()
        return "battery" if l_.startswith("battery") else "hybrid" if l_.startswith("hybrid") else "solar" if l_.startswith("solar") else "wind" if l_.startswith("wind") else "thermal" if l_.startswith("thermal") else "other"
    sq = sq.assign(mw=num(sq.capacity_mw).fillna(0.0), k=sq.fuel_technology.map(kind))
    rows = [row(T, r.entity_id, "capacity_mw", "2026-12-07T00:00:00Z", r.mw, r.k, r.fuel_technology) for r in sq.itertuples()]
    rows += [row(T, r.entity_id, "capacity_mw", "2026-12-07T00:00:00Z", r.mw, "all", r.fuel_technology) for r in sq.itertuples()]
    spec = [["sum", "all_mw", "all"], ["count", "positions", "all"]]
    for k in ("battery", "hybrid", "solar", "wind", "thermal"):
        spec += [["sum", f"{k}_mw", k], ["share", f"{k}_share_pct", f"{k}_mw", "all_mw"], ["count", f"{k}_positions", k]]
    assert (sq.k == "other").sum() == 0
    sq = sq.assign(sx=sq.state.fillna("").replace("", "none"))   # added 10:52 UTC for round Y29's posts: each state's MW by kind
    for (sx, k), g_ in sq.groupby(["sx", "k"]):
        rows += [row(T, r.entity_id, "capacity_mw", "2026-12-07T00:00:00Z", r.mw, f"st_{k}_{sx}", r.state) for r in g_.itertuples()]
        spec.append(["sum", f"state_{k}_mw_{sx}", f"st_{k}_{sx}"])
    for sx, g_ in sq.groupby("sx"):
        rows += [row(T, r.entity_id, "capacity_mw", "2026-12-07T00:00:00Z", r.mw, f"st_all_{sx}", r.state) for r in g_.itertuples()]
        spec.append(["sum", f"state_all_mw_{sx}", f"st_all_{sx}"])
    f = answer("q571", "What is waiting to connect to the grid of the central plains (the Southwest Power Pool): batteries, solar, wind or gas?", "", spec, rows, [T],
               "SPP's interconnection queue as the ERW last read it (7 December 2026), active positions only (withdrawn, completed, suspended and the 34 "
               "with no status left out), MW by the ISO's own fuel and technology words: battery, hybrid (solar or wind with storage, mostly), solar, wind, "
               "thermal (gas in all but one coal and two diesel positions); and by the state the ISO gives (four positions, 160 MW together, name none). A position is a request, not a plant.")
    for k_ in ("other_mw", "other_share_pct", "other_positions"):
        set_("q571", f, k_, 0.0)
    A["q571"]["sentence"] = (f"Of the {f['all_mw'] / 1000:.0f} GW waiting to connect to the Southwest Power Pool's grid, batteries are {f['battery_mw'] / 1000:.0f} GW "
                             f"({f['battery_share_pct']:.0f}%), solar {f['solar_mw'] / 1000:.0f} GW, solar and other hybrids with storage {f['hybrid_mw'] / 1000:.0f} GW, "
                             f"gas and other fuels {f['thermal_mw'] / 1000:.0f} GW and wind {f['wind_mw'] / 1000:.0f} GW.")

    # ---------------- q572: Belgium's nuclear (corrected 10:22 UTC: January to March only; most hours of May, June, August, September 2026 blank)
    T = "energy_charts_belgium_hourly"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"], chunks=True):
        parts.append(ch[ch.entity.isin(["energy_charts:be:nuclear", "energy_charts:be:load"]) & ch.value.notna()])
    bn = pd.concat(parts); assert set(bn.unit) == {"MW"}
    bn = bn.assign(y=bn.ts_utc.str[:4], m=bn.ts_utc.str[5:7].astype(int))
    rows = []; spec = []
    for y in ("2026", "2021"):
        s = bn[(bn.y == y) & (bn.m <= 3)]
        for e_, k in (("energy_charts:be:nuclear", "n"), ("energy_charts:be:load", "l")):
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}{y}", "") for r in s[s.entity == e_].itertuples()]
        spec += [["sum", f"nuclear_mwh_q1_{y}", f"n{y}"], ["sum", f"load_mwh_q1_{y}", f"l{y}"], ["share", f"nuclear_share_q1_pct_{y}", f"nuclear_mwh_q1_{y}", f"load_mwh_q1_{y}"],
                 ["count", f"nuclear_hours_q1_{y}", f"n{y}"], ["count", f"load_hours_q1_{y}", f"l{y}"]]
    for y in ("2025", "2021"):
        s = bn[bn.y == y]
        for e_, k in (("energy_charts:be:nuclear", "N"), ("energy_charts:be:load", "L")):
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}{y}", "") for r in s[s.entity == e_].itertuples()]
        spec += [["sum", f"nuclear_mwh_year_{y}", f"N{y}"], ["sum", f"_load_year_{y}", f"L{y}"], ["share", f"nuclear_share_year_pct_{y}", f"nuclear_mwh_year_{y}", f"_load_year_{y}"]]
    spec.append(["pct", "q1_change_pct", "nuclear_mwh_q1_2026", "nuclear_mwh_q1_2021"])
    f = answer("q572", "How much of Belgium's electricity came from its nuclear plants this year, against five years ago?", "", spec, rows, [T],
               "Energy-Charts (Fraunhofer ISE), Belgium's public net nuclear production against its load, the hour's mean MW summed (MWh), January to March "
               "2026 against January to March 2021, and the whole years 2025 and 2021. Only January to March of 2026 is used: Energy-Charts gives no "
               "nuclear figure in most hours of May, June, August and September 2026 and a zero in most of April and July, and a blank cannot be read as "
               "zero. A share of load (what was used), not of production: Belgium trades power with its neighbours. Corrected at 10:22 UTC before route 1 "
               "was committed: a first draft ran to October and read the blanks as zero.")
    n26 = bn[(bn.entity == "energy_charts:be:nuclear") & (bn.y == "2026")]
    for m in range(4, 11):
        sm = n26[n26.m == m]
        set_("q572", f, f"nuclear_hours_2026_{m:02d}", float(len(sm))); set_("q572", f, f"nuclear_zero_hours_2026_{m:02d}", float((sm.value == 0).sum()))
    A["q572"]["sentence"] = (f"Belgium's nuclear plants made {f['nuclear_share_q1_pct_2026']:.0f}% of the electricity it used from January to March 2026, against "
                             f"{f['nuclear_share_q1_pct_2021']:.0f}% in the same months of 2021; over 2025, {f['nuclear_share_year_pct_2025']:.0f}%, against "
                             f"{f['nuclear_share_year_pct_2021']:.0f}% in 2021.")

    # ---------------- q573: Moldova's own power
    T = "statbank_moldova_electricity_monthly"
    mo = read(T); mo = mo[mo.ts_utc.str[:4].isin(["2025", "2015"])]
    rows = []; spec = []
    for y in ("2025", "2015"):
        for v, k in (("production", "p"), ("gross_inland_consumption", "g"), ("imports", "i"), ("acquired_from_other_sources", "o")):
            s = mo[(mo.variable == v) & (mo.ts_utc.str[:4] == y)]; assert len(s) == 12
            rows += [row(T, r.entity, v, r.ts_utc, r.value, f"{k}{y}", r.ts_utc[:7]) for r in s.itertuples()]
        spec += [["sum", f"production_mwh_{y}", f"p{y}"], ["sum", f"gross_inland_mwh_{y}", f"g{y}"], ["share", f"production_share_pct_{y}", f"production_mwh_{y}", f"gross_inland_mwh_{y}"],
                 ["sum", f"_i{y}", f"i{y}"], ["share", f"imports_share_pct_{y}", f"_i{y}", f"gross_inland_mwh_{y}"],
                 ["sum", f"_o{y}", f"o{y}"], ["share", f"other_sources_share_pct_{y}", f"_o{y}", f"gross_inland_mwh_{y}"]]
    f = answer("q573", "How much of the electricity Moldova uses does it make itself?", "", spec, rows, [T],
               "National Bureau of Statistics of Moldova (StatBank ENE010100), production against gross inland consumption, with imports and the bureau's "
               "own line 'acquired from other sources' kept apart from imports (the table does not say from where), MWh, 2025 and 2015 (the first year "
               "held). Production is not called gross or net by the bureau; it runs 10 to 15% over Eurostat's net figure.")
    assert f["other_sources_share_pct_2015"] > 70 and f["imports_share_pct_2025"] > 70 and f["imports_share_pct_2015"] < 1 and f["other_sources_share_pct_2025"] < 1
    A["q573"]["careful"] += (" The bureau's lines moved: in 2015 nearly all the power Moldova did not make came under 'acquired from other sources' and none under "
                             "imports; in 2025 it came under imports and almost none under other sources. The table does not say why or from where; do not read "
                             "the move as a change in where the power came from.")
    A["q573"]["sentence"] = (f"Moldova made {f['production_share_pct_2025']:.0f}% of the electricity it used in 2025, against {f['production_share_pct_2015']:.0f}% in "
                             f"2015; the rest came in from outside, under the statistics bureau's line for imports in 2025 and its line for other sources in 2015.")

    # ---------------- q574: Canada's wind and solar capacity
    T = "statcan_generating_capacity_annual"
    cc = read(T); cc = cc[(cc.entity == "statcan_cap:ca:all") & cc.ts_utc.str[:4].isin(["2025", "2015"])
                          & cc.variable.isin(["capacity_wind_power_turbine", "capacity_solar_power", "capacity_total"])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable.split('_')[1]}{r.ts_utc[:4]}", r.ts_utc[:4]) for r in cc.itertuples()]
    spec = []
    for y in ("2025", "2015"):
        spec += [["sum", f"wind_mw_{y}", f"wind{y}"], ["sum", f"solar_mw_{y}", f"solar{y}"], ["sum", f"total_mw_{y}", f"total{y}"]]
    f = answer("q574", "How much wind and solar capacity has Canada built, against ten years ago?", "", spec, rows, [T],
               "Statistics Canada 25-10-0022-01, installed generating capacity, all classes of producer, Canada, MW: wind power turbines, solar power and "
               "the total, 2025 and 2015. Capacity installed, not power made.")
    for y in ("2025", "2015"):
        set_("q574", f, f"wind_solar_share_pct_{y}", 100 * (f[f"wind_mw_{y}"] + f[f"solar_mw_{y}"]) / f[f"total_mw_{y}"])
    set_("q574", f, "wind_solar_ratio", (f["wind_mw_2025"] + f["solar_mw_2025"]) / (f["wind_mw_2015"] + f["solar_mw_2015"]))
    A["q574"]["sentence"] = (f"Canada had {(f['wind_mw_2025'] + f['solar_mw_2025']) / 1000:.1f} GW of wind and solar capacity in 2025 ({f['wind_mw_2025'] / 1000:.1f} GW "
                             f"wind, {f['solar_mw_2025'] / 1000:.1f} GW solar), {f['wind_solar_ratio']:.1f} times 2015's; "
                             f"{f['wind_solar_share_pct_2025']:.0f}% of its capacity, against {f['wind_solar_share_pct_2015']:.0f}%.")

    # ---------------- q575: the utility that sold the most (refused in part: the country's total)
    T = "eia861m_utility_sales_monthly"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "node", "x_utility_number", "x_state", "x_ownership"], chunks=True):
        parts.append(ch[(ch.variable == "total_sales") & (ch.ts_utc.str[:4] == "2025") & (ch.x_ownership != "Behind the Meter")])
    um = pd.concat(parts); g = um.groupby("x_utility_number").value.sum().sort_values(ascending=False)
    rows = []; spec = []
    for i, k in ((0, "top"), (1, "second"), (2, "third")):
        s = um[um.x_utility_number == g.index[i]]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, k, r.node) for r in s.itertuples()]
        spec += [["sum", f"{k}_mwh", k]]
    f = answer("q575", "Which American utility sold the most electricity in 2025, and how much of the country's total?", "", spec, rows, [T],
               "Refused in part: the country's total is not in the table held (EIA's state and US totals, and its estimate for utilities outside the monthly "
               "sample, are not taken). Held: EIA-861M, each sampled utility's total retail sales, MWh, the twelve months of 2025, summed over its states; "
               "every ownership but 'Behind the Meter' (owners of panels at customers' premises). The monthly form gives a utility's bundled sales: power "
               "it delivers for others to sell is not counted.")
    for i, k in ((0, "top"), (1, "second"), (2, "third")):
        s = um[um.x_utility_number == g.index[i]]
        set_("q575", f, f"{k}_utility", s.node.iloc[0]); set_("q575", f, f"{k}_states", float(s.x_state.nunique()))
    set_("q575", f, "top_months", float(um[um.x_utility_number == g.index[0]].ts_utc.str[:7].nunique())); set_("q575", f, "utilities", float(len(g)))
    A["q575"]["sentence"] = (f"Refused in part: the country's total is not held. Held: {f['top_utility']} sold {f['top_mwh'] / 1e6:.0f} million MWh in 2025, the most "
                             f"of the utilities EIA samples each month, ahead of {f['second_utility']} ({f['second_mwh'] / 1e6:.0f} million) and {f['third_utility']} "
                             f"({f['third_mwh'] / 1e6:.0f} million).")

    # ================= FD. Fuel and money
    # ---------------- q576: the crude stream Europe buys most of
    T = "eurostat_crude_imports_by_field_monthly"
    ec = read(T, usecols=["entity", "variable", "ts_utc", "value", "node", "x_crudeoil"])
    ec = ec[(ec.variable == "volume") & ec.ts_utc.str[:4].isin(["2025", "2021"]) & ec.value.notna()]
    rows = []; spec = []
    for y in ("2025", "2021"):
        s = ec[ec.ts_utc.str[:4] == y]
        nm_ = s[(s.x_crudeoil != "TOTAL") & ~s.x_crudeoil.str.endswith("_MSC") & ~s.x_crudeoil.str.endswith("_OTH")]
        g = nm_.groupby("x_crudeoil").value.sum().sort_values(ascending=False)
        for c, role in ((g.index[0], f"top{y}"), (g.index[1], f"sec{y}")):
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, role, r.node) for r in nm_[nm_.x_crudeoil == c].itertuples()]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"tot{y}", "TOTAL") for r in s[s.x_crudeoil == "TOTAL"].itertuples()]
        un = s[s.x_crudeoil.str.endswith("_MSC") | s.x_crudeoil.str.endswith("_OTH")]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"un{y}", r.x_crudeoil) for r in un.itertuples()]
        spec += [["sum", f"top_kbbl_{y}", f"top{y}"], ["sum", f"second_kbbl_{y}", f"sec{y}"], ["sum", f"total_kbbl_{y}", f"tot{y}"],
                 ["share", f"top_share_pct_{y}", f"top_kbbl_{y}", f"total_kbbl_{y}"], ["sum", f"_un{y}", f"un{y}"], ["share", f"unnamed_share_pct_{y}", f"_un{y}", f"total_kbbl_{y}"]]
    spec.append(["count", "months_2025", "tot2025"])
    # corrected 10:41 UTC (round Y29's precheck): the table holds eleven months of 2021, October missing
    m21 = set(ec[(ec.ts_utc.str[:4] == "2021") & (ec.x_crudeoil == "TOTAL")].ts_utc.str[5:7]); assert len(m21) == 11 and "10" not in m21
    s = ec[(ec.ts_utc.str[:4] == "2025") & ec.ts_utc.str[5:7].isin(m21)]
    nm_ = s[(s.x_crudeoil != "TOTAL") & ~s.x_crudeoil.str.endswith("_MSC") & ~s.x_crudeoil.str.endswith("_OTH")]
    t25 = nm_.groupby("x_crudeoil").value.sum().sort_values(ascending=False).index[0]
    t25w = ec[(ec.ts_utc.str[:4] == "2025") & (ec.x_crudeoil != "TOTAL") & ~ec.x_crudeoil.str.endswith("_MSC") & ~ec.x_crudeoil.str.endswith("_OTH")].groupby("x_crudeoil").value.sum().idxmax()
    assert t25 == t25w
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "top2025m", r.node) for r in nm_[nm_.x_crudeoil == t25].itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "tot2025m", "TOTAL") for r in s[s.x_crudeoil == "TOTAL"].itertuples()]
    spec += [["count", "months_2021", "tot2021"], ["sum", "top_kbbl_2025_months_of_2021", "top2025m"], ["sum", "total_kbbl_2025_months_of_2021", "tot2025m"],
             ["share", "top_share_pct_2025_months_of_2021", "top_kbbl_2025_months_of_2021", "total_kbbl_2025_months_of_2021"]]
    f = answer("q576", "Which oil field sends the most crude oil to the European Union?", "", spec, rows, [T],
               "Eurostat (nrg_ti_coifpm), crude oil imported into the EU by stream, thousand barrels, the twelve months of 2025 and the eleven of 2021 the table holds "
               "(October 2021 is missing), with 2025's top stream also over those same eleven months: the named "
               "streams ranked; TOTAL is their whole; codes ending _MSC (a country's miscellaneous streams) and _OTH (a region's other) gather streams not "
               "named, are not ranked, and their share is given. A stream is a blend sold under one name, often from many fields; the table does not say "
               "by what route it travels. Corrected at 10:41 UTC: a first draft called 2021's eleven months the year.")
    for y in ("2025", "2021"):
        s = ec[ec.ts_utc.str[:4] == y]
        nm_ = s[(s.x_crudeoil != "TOTAL") & ~s.x_crudeoil.str.endswith("_MSC") & ~s.x_crudeoil.str.endswith("_OTH")]
        g = nm_.groupby("x_crudeoil").value.sum().sort_values(ascending=False)
        set_("q576", f, f"top_stream_{y}", g.index[0]); set_("q576", f, f"second_stream_{y}", g.index[1])
        set_("q576", f, f"top_name_{y}", nm_[nm_.x_crudeoil == g.index[0]].node.iloc[0])
    A["q576"]["sentence"] = (f"The crude oil stream the EU bought most of in 2025 was Kazakhstan's CPC Blend, {f['top_kbbl_2025'] / 1000:.0f} million barrels "
                             f"({f['top_share_pct_2025']:.0f}% of its crude imports), ahead of America's West Texas Intermediate ({f['second_kbbl_2025'] / 1000:.0f} "
                             f"million); in the eleven months of 2021 the table holds (October is missing) it was Russia's Urals, with {f['top_kbbl_2021'] / 1000:.0f} "
                             f"million ({f['top_share_pct_2021']:.0f}%), against CPC Blend's {f['top_kbbl_2025_months_of_2021'] / 1000:.0f} million over the same months of 2025.")
    assert f["top_stream_2025"] == "KZ_CPC_BLN" and f["second_stream_2025"] == "US_TXA_WTI" and f["top_stream_2021"] == "RU_URL"

    # ---------------- q577: what Texas pays to keep power in reserve
    T = "ercot_as_prices_daily"
    asd = read(T); asd = asd[asd.variable == "mcpc_dam_mean"]
    newest = asd.ts_utc.max()[:10]; md = newest[5:]
    rows = []; spec = []
    for sv in ("RRS", "REGUP", "REGDN", "NSPIN", "ECRS"):
        for y in ("2026", "2023"):
            s = asd[(asd.entity == f"ercot:{sv}") & (asd.ts_utc.str[:4] == y) & (asd.ts_utc.str[5:10] <= md)]
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{sv}{y}", r.ts_utc[:10]) for r in s.itertuples()]
            spec += [["mean", f"{sv.lower()}_mean_{y}", f"{sv}{y}"], ["count", f"{sv.lower()}_days_{y}", f"{sv}{y}"]]
        if sv != "ECRS":
            spec.append(["pct", f"{sv.lower()}_change_pct", f"{sv.lower()}_mean_2026", f"{sv.lower()}_mean_2023"])
    for sv in ("RRS", "REGUP"):   # added 10:52 UTC for round Y29's posts: the same days of each year 2018 to 2025 (2021 holds February's storm)
        for y in ("2018", "2019", "2020", "2021", "2022", "2024", "2025"):
            s = asd[(asd.entity == f"ercot:{sv}") & (asd.ts_utc.str[:4] == y) & (asd.ts_utc.str[5:10] <= md)]
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{sv}{y}", r.ts_utc[:10]) for r in s.itertuples()]
            spec += [["mean", f"{sv.lower()}_mean_{y}", f"{sv}{y}"], ["count", f"{sv.lower()}_days_{y}", f"{sv}{y}"]]
    f = answer("q577", "Did Texas pay more or less in 2026 to keep power in reserve than in 2023?", "", spec, rows, [T],
               f"ERCOT's reserve (ancillary service) prices, the day-ahead clearing price for capacity, the day's mean of its hours (USD a MW-hour, the ERW's "
               f"daily summary), the mean of the days, each service, 1 January to {newest[8:].lstrip('0')} {MONTH[int(newest[5:7])]} 2026 (the newest day "
               f"held) against the same days of 2023; for the responsive reserve and regulation up, the same days of each year from 2018 (2021 holds February's storm). ECRS began in June 2023: its 2023 figure covers its own days and is not compared. Prices, not the "
               f"amounts bought or the cost in all.")
    set_("q577", f, "newest_day", float(newest.replace("-", "")))
    A["q577"]["sentence"] = (f"From January to {MONTH[int(newest[5:7])]} 2026, Texas paid on average ${f['rrs_mean_2026']:.2f} a MW-hour for its main reserve "
                             f"(responsive reserve), {abs(f['rrs_change_pct']):.0f}% {'more' if f['rrs_change_pct'] > 0 else 'less'} than the ${f['rrs_mean_2023']:.2f} "
                             f"of the same days of 2023; regulation up {abs(f['regup_change_pct']):.0f}% {'more' if f['regup_change_pct'] > 0 else 'less'}.")

    # ---------------- q578: Canada's energy sent abroad
    T = "statcan_energy_balance_annual"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "geo", "x_fuel"], chunks=True):
        parts.append(ch[(ch.geo == "CA") & (ch.x_fuel == "Primary energy") & ch.variable.isin(["production", "exports", "imports"]) & ch.ts_utc.str[:4].isin(["2024", "2014"])])
    eb = pd.concat(parts)
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable}{r.ts_utc[:4]}", r.ts_utc[:4]) for r in eb.itertuples()]
    spec = []
    for y in ("2024", "2014"):
        spec += [["val", f"production_mwh_{y}", f"production{y}"], ["val", f"exports_mwh_{y}", f"exports{y}"], ["val", f"imports_mwh_{y}", f"imports{y}"],
                 ["share", f"export_share_pct_{y}", f"exports_mwh_{y}", f"production_mwh_{y}"]]
    f = answer("q578", "How much of the energy Canada produces does it send abroad?", "", spec, rows, [T],
               "Statistics Canada 25-10-0029-01, supply and demand of primary and secondary energy, the fuel 'Primary energy' (crude oil, natural gas, coal, "
               "NGLs and primary electricity), Canada: exports against production, terajoules written as MWh, 2024 (the newest year) and 2014. Secondary "
               "energy (refined products, electricity from fuels) is another line and not added. Canada also imports energy (given beside it).")
    A["q578"]["sentence"] = (f"Canada sent abroad {f['export_share_pct_2024']:.0f}% of the primary energy it produced in 2024 (oil, gas, coal and primary "
                             f"electricity), against {f['export_share_pct_2014']:.0f}% in 2014; it imported a further {f['imports_mwh_2024'] / f['production_mwh_2024'] * 100:.0f}% "
                             f"of its production's worth.")

    # ---------------- q579: the EU member most reliant on one supplier
    T = "eurostat_import_concentration_annual"
    io = read(T); io = io[(io.x_siec == "TOTAL") & io.ts_utc.str[:4].isin(["2024", "2021"])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"m{r.ts_utc[:4]}", r.x_geo_code) for r in io.itertuples()]
    spec = []
    for y in ("2024", "2021"):
        spec += [["max", f"top_index_{y}", f"m{y}"], ["argmax", f"top_geo_{y}", f"m{y}"], ["min", f"low_index_{y}", f"m{y}"], ["argmin", f"low_geo_{y}", f"m{y}"],
                 ["count", f"members_{y}", f"m{y}"]]
    f = answer("q579", "Which country of the European Union leans most on a single supplier for its energy?", "", spec, rows, [T],
               "Eurostat (nrg_ind_ioc), the import origin concentration index of all fuels together (TOTAL): 0 when imports come from many origins, 1 when "
               "from one; each of the 27 members, 2024 (the newest year) and 2021. A measure of how concentrated a member's imports are, not of how much it "
               "imports or which country supplies it.")
    A["q579"]["sentence"] = (f"Ireland's energy imports were the most concentrated of the EU's 27 members in 2024 (Eurostat's index {f['top_index_2024']:.2f}, where 1 "
                             f"is a single supplier), ahead of Bulgaria and Estonia; in 2021 Lithuania's were ({f['top_index_2021']:.2f}).")
    assert f["top_geo_2024"] == "IE" and f["top_geo_2021"] == "LT"
    s24 = io[io.ts_utc.str[:4] == "2024"].sort_values("value", ascending=False).x_geo_code.tolist()
    assert s24[1:3] == ["BG", "EE"], s24[:3]

    # ---------------- q580: large loads asked of the Texas grid (refused as asked)
    T = "large_load_public"
    ll = read(T); ll = ll[ll.parties == "ERCOT"]
    mw = ll[ll.row_kind == "mw"]
    rq = mw[mw.status == "1 request or inquiry"].sort_values("event_date")
    rows = [row(T, r.event_id, "mw", f"{r.event_date}T00:00:00Z", float(r.mw), "mwst", r.document_title) for r in mw.itertuples()]
    rows += [row(T, r.event_id, "mw", f"{r.event_date}T00:00:00Z", float(r.mw), "rq", r.document_title) for r in rq.itertuples()]
    spec = [["count", "ercot_mw_statements", "mwst"], ["count", "request_stage_statements", "rq"]]
    f = answer("q580", "How much power have data centres and other very large users asked the Texas grid for, against a year ago?", "", spec, rows, [T],
               "Refused as asked: the table holds statements of figures from public documents and says not to sum them (they count requests, studies, "
               "letters, contracts and forecasts differently), and none states what was asked at two dates a year apart. Held: ERCOT's own statements in "
               "it, counted and not summed; the newest at the request stage.")
    set_("q580", f, "ercot_statements", float(len(ll))); set_("q580", f, "newest_request_date", rq.event_date.iloc[-1]); set_("q580", f, "newest_request_mw", float(rq.mw.iloc[-1]))
    A["q580"]["sentence"] = (f"Refused as asked: no figure of what was asked is held at two dates a year apart, and the table's statements may not be added. Held: "
                             f"{f['ercot_statements']:.0f} of ERCOT's own statements, {f['request_stage_statements']:.0f} of them at the request stage, the newest "
                             f"dated {f['newest_request_date']}.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_ae.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAE.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
