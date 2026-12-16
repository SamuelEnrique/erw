"""Chain 920, Part V, route 1: answer the twenty questions of questions_v.md (q381 to q400) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q381.csv to q400.csv,
their .py and .do files, and answersV.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_v.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(381, 401)]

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
NAME = {"AK": "Alaska", "AL": "Alabama", "AR": "Arkansas", "AZ": "Arizona", "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DC": "DC", "DE": "Delaware",
        "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "IA": "Iowa", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana",
        "MA": "Massachusetts", "MD": "Maryland", "ME": "Maine", "MI": "Michigan", "MN": "Minnesota", "MO": "Missouri", "MS": "Mississippi", "MT": "Montana",
        "NC": "North Carolina", "ND": "North Dakota", "NE": "Nebraska", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NV": "Nevada", "NY": "New York",
        "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee",
        "TX": "Texas", "UT": "Utah", "VA": "Virginia", "VT": "Vermont", "WA": "Washington", "WI": "Wisconsin", "WV": "West Virginia", "WY": "Wyoming"}
MWH_PER_TBTU = 1e12 / 3412.14 / 1000


def main():
    import datetime
    import pandas as pd
    mm12 = lambda y: [f"{y}-{mm:02d}" for mm in range(1, 13)]

    # ================= DA. The sky, the cold and the dry
    # ---------------- q381: strong geomagnetic storms
    T1 = "gfz_kp_index_3h"
    kp = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    kp = kp.assign(d=kp.ts_utc.str[:10], y=kp.ts_utc.str[:4])
    k7 = kp[kp.value >= 7.0 - 1e-9].sort_values(["d", "value"]).drop_duplicates("d", keep="last")
    rows = []; spec = []
    for r in k7.itertuples():
        rows.append(row(T1, r.entity, "kp", r.ts_utc, r.value, f"d{r.y}", f"{r.d}; the day's highest Kp"))
    yk = sorted(set(k7.y))
    for y in yk:
        spec += [["count", f"days_kp7_{y}", f"d{y}"]]
    f = answer("q381", "Were there more strong storms on the sun hitting the Earth this year than in the years before, the kind that bring the northern lights far south?", "", spec, rows, [T1],
               f"GFZ Potsdam, the planetary Kp index, every three hours from 1932 to {kp.ts_utc.max()[:10]}: days (UTC) with at least one three-hour Kp of 7 or more (a strong storm on NOAA's "
               "scale, G3 and up), by year. The index measures the disturbance of the Earth's magnetic field; where the northern lights were seen is not in the table, nor any effect on the grid.")
    g = A["q381"]["figures"]
    dy = {int(y): f[f"days_kp7_{y}"] for y in yk}
    for y in ("1991", "2005", "2024", "2025", "2026"):
        g.setdefault(f"days_kp7_{y}", 0)
    g["max_days_2006_2023"] = max([dy.get(y, 0) for y in range(2006, 2024)])
    k9 = kp[kp.value >= 8.667 - 1e-9]
    g.update({"days_by_year": dy, "days_kp_9minus_since_2006": sorted(set(k9[k9.y >= "2006"].d)), "held_to": kp.ts_utc.max(), "max_years": [y for y in sorted(dy) if dy[y] == max(dy.values())]})
    A["q381"]["sentence"] = (f"Yes: 2024 had {dy[2024]} days with a strong storm (Kp 7 or more), the most since 2005 ({dy[2005]}); 2025 had {dy[2025]}, and 2026 {dy.get(2026, 0)} to {kp.ts_utc.max()[:10]}. "
                             f"From 2006 to 2023 no year had more than {g['max_days_2006_2023']}. The most held: {max(dy.values())} days, in {' and '.join(str(y) for y in g['max_years'])}. The strongest, Kp 9-, came on "
                             f"{', '.join(g['days_kp_9minus_since_2006'])}.")

    # ---------------- q382: deaths in cold and in heat
    T2 = "noaa_ncei_storm_events"
    se = read(T2, usecols=["event_id", "event_date", "event_type", "x_state", "x_deaths_direct", "x_deaths_indirect"])
    COLD = {"winter_storm", "heavy_snow", "blizzard", "ice_storm", "extreme_cold_wind_chill", "cold_wind_chill"}
    HEAT = {"heat", "excessive_heat"}
    se = se[se.event_type.isin(COLD | HEAT)].copy()
    se["dd"] = se.x_deaths_direct.fillna(0); se["di"] = se.x_deaths_indirect.fillna(0); se["m"] = se.event_date.str[:7]
    se = se[(se.dd + se.di) > 0]
    rows = []
    for r in se.itertuples():
        k = "cold" if r.event_type in COLD else "heat"
        lab = f"{r.x_state}; {r.event_type}"
        if "2015" <= r.m[:4] <= "2025":
            rows.append(row(T2, r.event_id, "deaths_direct_and_indirect", r.event_date, r.dd + r.di, f"{k}_all", lab))
            if r.dd > 0:
                rows.append(row(T2, r.event_id, "deaths_direct", r.event_date, r.dd, f"{k}_dir", lab))
        if k == "cold" and "2025-12" <= r.m <= "2026-02":
            rows.append(row(T2, r.event_id, "deaths_direct_and_indirect", r.event_date, r.dd + r.di, "cold_w", lab))
        if k == "heat" and "2025-06" <= r.m <= "2025-08":
            rows.append(row(T2, r.event_id, "deaths_direct_and_indirect", r.event_date, r.dd + r.di, "heat_s", lab))
    spec = [["sum", "cold_2015_2025", "cold_all"], ["sum", "heat_2015_2025", "heat_all"], ["sum", "cold_direct_2015_2025", "cold_dir"], ["sum", "heat_direct_2015_2025", "heat_dir"],
            ["sum", "cold_winter_2025_26", "cold_w"], ["sum", "heat_summer_2025", "heat_s"], ["ratio", "heat_over_cold_2015_2025", "heat_2015_2025", "cold_2015_2025"]]
    f = answer("q382", "How many Americans died in winter storms and extreme cold last winter, against those who died in the summer's heat?", "", spec, rows, [T2],
               f"NOAA NCEI Storm Events, 2015 to {se.event_date.max()[:10] if len(se) else ''}: deaths the National Weather Service recorded against each event, direct and indirect, cold "
               "(winter storm, heavy snow, blizzard, ice storm, cold or extreme cold and wind chill) against heat (heat, excessive heat), by the month the event began (UTC). The Storm Events "
               "record counts deaths the Weather Service ties to an event; health agencies' counts of deaths from cold and heat are larger and are not in the tables.")
    g = A["q382"]["figures"]
    by = se.assign(k=se.event_type.map(lambda t: "cold" if t in COLD else "heat"), y=se.event_date.str[:4]).groupby(["k", "y"]).apply(lambda x: float((x.dd + x.di).sum()))
    g.update({"by_year": {f"{k}_{y}": v for (k, y), v in by.items()}})
    A["q382"]["sentence"] = (f"Last winter (December 2025 to February 2026) the Weather Service recorded {f['cold_winter_2025_26']:.0f} deaths in winter storms and cold; the summer before (June to August 2025), "
                             f"{f['heat_summer_2025']:.0f} in heat. Over 2015 to 2025, heat {f['heat_2015_2025']:,.0f} against cold {f['cold_2015_2025']:,.0f}, about {f['heat_over_cold_2015_2025']:.0f} times as many.")

    # ---------------- q383: drought going into winter
    T3 = "usdm_drought_state_weekly"
    dr = read(T3, usecols=["entity", "variable", "ts_utc", "value"])
    dr = dr[dr.variable == "d1"].assign(d=dr.ts_utc.str[:10])
    new = dr.d.max(); old = (datetime.date.fromisoformat(new) - datetime.timedelta(days=364)).isoformat()
    rows = []; spec = []
    for lab, dt in (("new", new), ("year_before", old)):
        for r in dr[dr.d == dt].itertuples():
            s_ = r.entity.split(":")[1]
            rows.append(row(T3, r.entity, "d1", r.ts_utc, r.value, f"all_{lab}", s_))
            rows.append(row(T3, r.entity, "d1", r.ts_utc, r.value, f"st_{s_}_{lab}", s_))
            if r.value >= 50:
                rows.append(row(T3, r.entity, "d1", r.ts_utc, r.value, f"half_{lab}", s_))
            if r.value > 0:
                rows.append(row(T3, r.entity, "d1", r.ts_utc, r.value, f"any_{lab}", s_))
        spec += [["count", f"states_half_{lab}", f"half_{lab}"], ["count", f"states_any_{lab}", f"any_{lab}"], ["mean", f"mean_state_pct_{lab}", f"all_{lab}"],
                 ["count", f"n_states_{lab}", f"all_{lab}"]]
    f = answer("q383", "How much of the country is in drought going into this winter, against last December?", "", spec, rows, [T3],
               f"U.S. Drought Monitor, the share of each state's area in moderate drought or worse (D1 to D4), the 48 states the table holds, the newest map ({new}) against the same week a year "
               f"before ({old}). Refused in part: the newest map held is {new}, so this December is not answered, and no table holds the states' areas, so the share of the whole country is not "
               "given: the count of states and the plain average of the states' shares are.")
    g = A["q383"]["figures"]; g.update({"newest_map": new, "map_year_before": old})
    shn = {r_["label"]: float(r_["value"]) for r_ in rows if r_["role"] == "all_new"}
    sho = {r_["label"]: float(r_["value"]) for r_ in rows if r_["role"] == "all_year_before"}
    up = sorted((s_ for s_ in shn if s_ in sho), key=lambda s_: -(shn[s_] - sho[s_]))
    g.update({"most_worse": {s_: [sho[s_], shn[s_]] for s_ in up[:5]}, "most_better": {s_: [sho[s_], shn[s_]] for s_ in up[-5:]}})
    A["q383"]["sentence"] = (f"On the newest map, {new}, {f['states_half_new']:.0f} of the 48 states had half or more of their area in drought, against {f['states_half_year_before']:.0f} a year before; "
                             f"{f['states_any_new']:.0f} had some drought, against {f['states_any_year_before']:.0f}. The worst turn: {NAME[up[0]]} ({sho[up[0]]:.0f}% to {shn[up[0]]:.0f}%).")

    # ---------------- q384: Britain's Christmas Day
    T4 = "elexon_gb_demand_daily"
    el = read(T4, usecols=["entity", "variable", "ts_utc", "value"]).assign(d=lambda x: x.ts_utc.str[:10])
    rows = []; spec = []
    for y in ("2022", "2023", "2024", "2025"):
        for r in el[el.d.str.startswith(f"{y}-12")].itertuples():
            dd = int(r.d[8:10])
            if dd <= 20:
                rows.append(row(T4, r.entity, "indo_daily", r.ts_utc, r.value, f"base{y}", r.d))
            if dd == 25:
                rows.append(row(T4, r.entity, "indo_daily", r.ts_utc, r.value, f"x{y}", r.d))
        spec += [["mean", f"dec_1_20_{y}_mean", f"base{y}"], ["val", f"xmas_{y}", f"x{y}"], ["pct", f"xmas_vs_dec_{y}", f"xmas_{y}", f"dec_1_20_{y}_mean"], ["count", f"n_base_days_{y}", f"base{y}"]]
    f = answer("q384", "Does Britain use less electricity on Christmas Day than on an ordinary December day, and by how much?", "", spec, rows, [T4],
               "Elexon (BMRS), Great Britain's initial national demand out-turn, each day (MWh, the transmission system's view: rooftop and other embedded generation is not seen), "
               "Christmas Day against the mean of 1 to 20 December of the same year, every day of the week. Northern Ireland is not in it.")
    g = A["q384"]["figures"]
    g.update({"xmas_2025": f["xmas_2025"], "dec_1_20_2025_mean": f["dec_1_20_2025_mean"], "xmas_vs_dec": f["xmas_vs_dec_2025"], "n_base_days": f["n_base_days_2025"]})
    A["q384"]["sentence"] = (f"Yes, by about a fifth: on Christmas Day 2025 Great Britain's grid served {f['xmas_2025'] / 1e3:,.0f} GWh, {abs(f['xmas_vs_dec_2025']):.0f}% less than on an average day of 1 to 20 December "
                             f"({f['dec_1_20_2025_mean'] / 1e3:,.0f} GWh). In 2024 {f['xmas_vs_dec_2024']:+.0f}%, in 2023 {f['xmas_vs_dec_2023']:+.0f}%, in 2022 {f['xmas_vs_dec_2022']:+.0f}%.")

    # ================= DB. Fuel for the winter
    # ---------------- q385: coal in the power plants' yards
    T5 = "eia_power_fuel_stocks_monthly"
    cs = read(T5, usecols=["entity", "variable", "ts_utc", "value"])
    cs = cs[cs.entity == "eia_power_stocks:US:98:COL"].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates("m").set_index("m")
    last = cs.index.max(); five = f"{int(last[:4]) - 5}{last[4:]}"
    rows = []
    for k_, m_ in (("newest", last), ("five", five), ("o25", "2025-10"), ("o20", "2020-10")):
        r = cs.loc[m_]; rows.append(row(T5, r.entity, "stocks", r.ts_utc, r.value, k_, m_))
    for m_ in cs.index:
        if m_[5:] == "10":
            r = cs.loc[m_]; rows.append(row(T5, r.entity, "stocks", r.ts_utc, r.value, "octs", m_))
    spec = [["val", "tons_newest", "newest"], ["val", "tons_five_years_before", "five"], ["pct", "newest_vs_five", "tons_newest", "tons_five_years_before"],
            ["val", "tons_oct_2025", "o25"], ["val", "tons_oct_2020", "o20"], ["max", "oct_max", "octs"], ["argmax", "oct_max_at", "octs"], ["min", "oct_min", "octs"], ["argmin", "oct_min_at", "octs"]]
    f = answer("q385", "How many days could the country's coal power plants keep running on the coal in their yards going into this winter, against five years ago?", "", spec, rows, [T5],
               f"EIA, electric power sector coal stocks at the month's end (short tons; waste coal not counted), the US, to {last}. Refused in part: days of burn are not answered, because the "
               "tables give the coal burned in heat units and the stocks in tons, and no table gives the coal's heat content a ton for the same plants.")
    g = A["q385"]["figures"]; g.update({"newest_month": last, "five_years_before_month": five})
    A["q385"]["sentence"] = (f"Days are not held, tons are: {f['tons_newest'] / 1e6:.0f} million tons of coal stood in the power plants' yards at the end of {MON[int(last[5:]) - 1]} {last[:4]}, "
                             f"{f['newest_vs_five']:+.0f}% on {five[:4]}; at the end of October 2025, {f['tons_oct_2025'] / 1e6:.0f} million against {f['tons_oct_2020'] / 1e6:.0f} million in October 2020. "
                             f"The fewest at an October's end: {f['oct_min'] / 1e6:.0f} million in {f['oct_min_at'][:4]}.")

    # ---------------- q386, q387: proved reserves over the year's production
    for q, T_, res, prod, unit, word in (("q386", "eia_crude_reserves_annual", "eia_crude_reserves:R01:NUS", "eia_crude_reserves:R10:NUS", "kbbl", "oil"),
                                         ("q387", "eia_gas_reserves_annual", "eia_gas_reserves:R11:NUS", "eia_gas_reserves:R20:NUS", "bcf", "natural gas")):
        rv = read(T_, usecols=["entity", "variable", "ts_utc", "value"])
        R = rv[(rv.entity == res) & (rv.variable == "proved_reserves")].drop_duplicates("ts_utc")
        Pd = rv[(rv.entity == prod) & (rv.variable == "production")].drop_duplicates("ts_utc")
        yrs = sorted(set(R.ts_utc.str[:4]) & set(Pd.ts_utc.str[:4]))
        rows = []; spec = []
        for y in yrs:
            a_ = R[R.ts_utc.str.startswith(y)].iloc[0]; b_ = Pd[Pd.ts_utc.str.startswith(y)].iloc[0]
            rows.append(row(T_, a_.entity, "proved_reserves", a_.ts_utc, a_.value, f"r{y}", y))
            rows.append(row(T_, b_.entity, "production", b_.ts_utc, b_.value, f"p{y}", y))
            spec += [["val", f"reserves_{y}", f"r{y}"], ["val", f"production_{y}", f"p{y}"], ["ratio", f"years_{y}", f"reserves_{y}", f"production_{y}"]]
            if y > yrs[0]:
                rows.append(row(T_, b_.entity, "production", b_.ts_utc, b_.value, "p_after", y))
        spec += [["sum", "production_after_first", "p_after"], ["ratio", "after_over_first_reserves", "production_after_first", f"reserves_{yrs[0]}"]]
        qtext = ("How many years of oil does America have left in the ground, at the rate it pumps now?" if q == "q386" else
                 "And of natural gas: how many years would the proved reserves last at today's rate?")
        f = answer(q, qtext, "", spec, rows, [T_],
                   f"EIA, US proved reserves of {'crude oil and lease condensate' if q == 'q386' else 'dry natural gas'} at the year's end, against the year's production from those reserves, "
                   f"{yrs[0]} to {yrs[-1]} ({yrs[-1]} is the newest year the table holds). Proved reserves are what can be produced at that year's prices and technology; they grow as fields "
                   "are found and prices rise, so the years are not a countdown.")
        g = A[q]["figures"]
        ry = {int(y): f[f"years_{y}"] for y in yrs}
        g.update({"years_newest": ry[int(yrs[-1])], "years_first": ry[int(yrs[0])], "years_min": min(ry.values()), "years_max": max(ry.values()),
                  "year_min": min(ry, key=ry.get), "year_max": max(ry, key=ry.get), "reserves_newest": f[f"reserves_{yrs[-1]}"], "reserves_first": f[f"reserves_{yrs[0]}"],
                  "newest_year": yrs[-1], "first_year": yrs[0], "cumulative_production": sum(f[f"production_{y}"] for y in yrs)})
        lead_ = ("and it has been about that for decades" if g["years_min"] >= 0.75 * g["years_newest"] and g["years_max"] <= 1.4 * g["years_newest"]
                 else f"the most of any year held, up from {g['years_first']:.0f} in {yrs[0]}" if g["years_max"] == g["years_newest"] else "")
        A[q]["sentence"] = (f"About {g['years_newest']:.0f} years, {lead_}: at the end of {yrs[-1]}, proved {word} reserves were {g['years_newest']:.1f} years of that year's production; "
                            f"in {yrs[0]}, {g['years_first']:.1f}. The fewest years: {g['years_min']:.1f} ({g['year_min']}); the most {g['years_max']:.1f} ({g['year_max']}). "
                            f"From {int(yrs[0]) + 1} to {yrs[-1]} the country produced {f['after_over_first_reserves']:.1f} times the reserves it held at the end of {yrs[0]}.")

    # ---------------- q388: refineries
    T8 = "eia_refinery_capacity_annual"
    rc = read(T8, usecols=["entity", "variable", "ts_utc", "value"])
    Nn = rc[rc.entity == "eia_refinery_capacity:8_NA_8O0_NUS_C"].drop_duplicates("ts_utc").assign(y=lambda x: x.ts_utc.str[:4]).set_index("y")
    Kk = rc[rc.entity == "eia_refinery_capacity:8_NA_8D0_NUS_4"].drop_duplicates("ts_utc").assign(y=lambda x: x.ts_utc.str[:4]).set_index("y")
    rows = []; spec = []
    for y in sorted(set(Nn.index) & set(Kk.index)):
        a_ = Nn.loc[y]; b_ = Kk.loc[y]
        rows.append(row(T8, a_.entity, "refineries", a_.ts_utc, a_.value, f"n{y}", y))
        rows.append(row(T8, b_.entity, "capacity_per_calendar_day", b_.ts_utc, b_.value, f"k{y}", y))
        rows.append(row(T8, a_.entity, "refineries", a_.ts_utc, a_.value, "n_all", y))
    for y in ("1982", "2026"):
        spec += [["val", f"refineries_{y}", f"n{y}"], ["val", f"kbd_{y}", f"k{y}"]]
    spec += [["ratio", "kbd_per_refinery_2026", "kbd_2026", "refineries_2026"], ["ratio", "kbd_per_refinery_1982", "kbd_1982", "refineries_1982"],
             ["pct", "refineries_change", "refineries_2026", "refineries_1982"], ["pct", "kbd_change", "kbd_2026", "kbd_1982"], ["min", "refineries_min", "n_all"], ["argmin", "refineries_min_at", "n_all"]]
    f = answer("q388", "How many oil refineries does the country have now, and can they make more fuel than when there were more of them?", "", spec, rows, [T8],
               "EIA, refinery capacity report: operable refineries in the US (Puerto Rico and the Virgin Islands included where EIA counts them) and their operable atmospheric crude oil "
               "distillation capacity, barrels a calendar day, as of 1 January of each year from 1982 to 2026. Capacity is what the refineries can run, not what they ran.")
    A["q388"]["sentence"] = (f"{f['refineries_2026']:.0f} on 1 January 2026, against {f['refineries_1982']:.0f} in 1982 ({f['refineries_change']:+.0f}%); yet together they can run {f['kbd_2026'] / 1e3:.1f} million barrels "
                             f"of crude a day, against {f['kbd_1982'] / 1e3:.1f} million ({f['kbd_change']:+.0f}%). The average refinery is {f['kbd_per_refinery_2026'] / f['kbd_per_refinery_1982']:.1f} times the size it was.")

    # ---------------- q389: landfill gas
    T9 = "epa_lmop_landfill_projects"
    lm = read(T9, usecols=["entity_id", "name", "state", "lmop_status", "project_type_category", "capacity_mw", "lfg_energy_project_type"])
    lm = lm[lm.lmop_status == "Operational"].assign(pid=lambda x: x.entity_id.str.split(":").str[2]).drop_duplicates("pid")
    rows = []
    for r in lm.itertuples():
        mw = float(r.capacity_mw) if r.capacity_mw == r.capacity_mw else 0.0
        rows.append(row(T9, r.entity_id, "project", "", 1, "op", f"{r.name}; {r.state}; {r.project_type_category}"))
        if r.project_type_category == "Electricity":
            rows.append(row(T9, r.entity_id, "capacity_mw", "", mw, "el", f"{r.name}; {r.state}"))
        elif r.project_type_category == "Renewable Natural Gas":
            rows.append(row(T9, r.entity_id, "project", "", 1, "rng", f"{r.name}; {r.state}"))
        elif r.project_type_category == "Direct":
            rows.append(row(T9, r.entity_id, "project", "", 1, "direct", f"{r.name}; {r.state}"))
    spec = [["count", "operational_projects", "op"], ["count", "electricity_projects", "el"], ["count", "rng_projects", "rng"], ["count", "direct_projects", "direct"], ["sum", "electricity_mw", "el"]]
    f = answer("q389", "How many landfills turn their gas into electricity, and how much do they make?", "", spec, rows, [T9],
               "EPA Landfill Methane Outreach Program, its database as of September 2024: projects EPA lists as operational, each project id once (a project fed by several landfills counted "
               "once), by kind (electricity; renewable natural gas, cleaned and sent into pipelines or used as vehicle fuel; direct use of the gas). Rated capacity of the electricity projects, MW. "
               "Refused in part: what they make in a year is not answered, because the table gives rated capacity, not output, and the homes it could serve are not counted.")
    A["q389"]["sentence"] = (f"{f['electricity_projects']:.0f} of the {f['operational_projects']:.0f} landfill gas projects EPA lists as operational make electricity, {f['electricity_mw']:,.0f} MW of rated capacity together; "
                             f"{f['rng_projects']:.0f} clean the gas into pipeline gas or vehicle fuel, and {f['direct_projects']:.0f} burn it directly.")

    # ================= DC. Shops, offices and the new loads
    # ---------------- q390: electricity a building
    T10 = "eia_cbecs_commercial_buildings"
    cb = read(T10, usecols=["entity", "variable", "ts_utc", "value", "x_table", "node"])
    cb = cb[(cb.x_table == "C1") & cb.variable.isin(["buildings", "consumption_electricity_site"])]
    rows = []; spec = []
    KEYS = (("mall", "cbecs:principal_building_activity_mercantile_enclosed_and_strip_malls"), ("office", "cbecs:principal_building_activity_office"),
            ("retail", "cbecs:principal_building_activity_mercantile_retail_other_than_mall"), ("all", "cbecs:all"),
            ("food_sales", "cbecs:principal_building_activity_food_sales"), ("inpatient", "cbecs:principal_building_activity_health_care_inpatient"),
            ("warehouse", "cbecs:principal_building_activity_warehouse_and_storage"), ("education", "cbecs:principal_building_activity_education"))
    for k_, e_ in KEYS:
        for r in cb[cb.entity == e_].itertuples():
            rows.append(row(T10, r.entity, r.variable, r.ts_utc, r.value, f"{'b' if r.variable == 'buildings' else 'e'}_{k_}", r.node))
        spec += [["val", f"tbtu_{k_}", f"e_{k_}"], ["val", f"buildings_{k_}", f"b_{k_}"], ["ratio", f"tbtu_per_building_{k_}", f"tbtu_{k_}", f"buildings_{k_}"],
                 ["scale", f"mwh_per_building_{k_}", f"tbtu_per_building_{k_}", MWH_PER_TBTU]]
    T0 = "eia_retail_sales_monthly"
    rs = read(T0, usecols=["entity", "variable", "ts_utc", "value"])
    for m_ in mm12("2018"):
        for kind, role in (("retail_sales", "hs"), ("customers", "hc")):
            x = rs[(rs.entity == f"eia:{kind}:US:RES") & rs.ts_utc.str.startswith(m_)].iloc[0]
            rows.append(row(T0, x.entity, kind, x.ts_utc, x.value, role, m_))
    spec += [["sum", "home_mwh_2018", "hs"], ["mean", "homes_2018", "hc"], ["ratio", "mwh_per_home_2018", "home_mwh_2018", "homes_2018"],
             ["ratio", "mall_over_office", "mwh_per_building_mall", "mwh_per_building_office"], ["ratio", "mall_over_home", "mwh_per_building_mall", "mwh_per_home_2018"],
             ["ratio", "office_over_home", "mwh_per_building_office", "mwh_per_home_2018"]]
    f = answer("q390", "Does a shop use more electricity for each square foot than an office does?", "", spec, rows, [T10, T0],
               "EIA, Commercial Buildings Energy Consumption Survey 2018 (the newest held): electricity used at the building (site), trillion Btu, over the number of buildings, by the building's "
               "main activity, turned into MWh a building (3,412.14 Btu a kWh); against the average American home's electricity bought in 2018 (EIA-861M). Refused in part: the table holds "
               "no floor area, so electricity for each square foot is not answered; a building's size differs by kind, and that is not held either.")
    A["q390"]["sentence"] = (f"Per square foot is not held; per building, yes: an enclosed or strip mall building used about {f['mwh_per_building_mall']:,.0f} MWh of electricity in 2018, {f['mall_over_office']:.1f} times "
                             f"an office building ({f['mwh_per_building_office']:,.0f}) and about {f['mall_over_home']:.0f} times a home ({f['mwh_per_home_2018']:.1f}). A store outside a mall: "
                             f"{f['mwh_per_building_retail']:,.0f} MWh. A building's size is not in the table.")

    # ---------------- q391: Texas's large loads
    T11, T12 = "ercot_large_load_status", "ercot_zone_load_hourly"
    ll = read(T11, usecols=["entity", "variable", "ts_utc", "value", "x_month_as_written", "x_document"])
    rows = []; spec = []
    for v in ("approved_to_energize_mw", "observed_nonsimultaneous_peak_mw", "observed_simultaneous_peak_mw", "new_submissions_mw", "new_submissions_count"):
        x = ll[ll.variable == v].sort_values(["ts_utc", "value"]).iloc[-1]
        rows.append(row(T11, x.entity, v, x.ts_utc, x.value, f"n_{v}", f"report of {x.ts_utc[:10]}; {x.x_document}"))
        spec += [["val", f"{v}_newest", f"n_{v}"]]
    for v, k_ in (("approved_to_energize_mw", "ap"), ("observed_simultaneous_peak_mw", "sim")):
        xs_ = ll[ll.variable == v].sort_values("ts_utc").drop_duplicates("ts_utc", keep="last")
        for x in xs_.itertuples():
            rows.append(row(T11, x.entity, v, x.ts_utc, x.value, f"{k_}_all", x.ts_utc[:10]))
        f0 = xs_.iloc[0]
        rows.append(row(T11, f0.entity, v, f0.ts_utc, f0.value, f"{k_}_first", f0.ts_utc[:10]))
        spec += [["val", f"{v}_first", f"{k_}_first"], ["count", f"{v}_reports", f"{k_}_all"]]
    spec += [["pct", "approved_change", "approved_to_energize_mw_newest", "approved_to_energize_mw_first"],
             ["pct", "simultaneous_change", "observed_simultaneous_peak_mw_newest", "observed_simultaneous_peak_mw_first"]]
    zl = read(T12, usecols=["entity", "variable", "ts_utc", "value"])
    zl = zl[zl.entity == "ercot:system"]
    pk = zl.loc[zl.value.idxmax()]
    rows.append(row(T12, pk.entity, "load", pk.ts_utc, pk.value, "peak", f"the highest hour held, {pk.ts_utc}"))
    spec += [["val", "ercot_record_mw", "peak"], ["share", "submissions_over_record", "new_submissions_mw_newest", "ercot_record_mw"],
             ["share", "approved_over_record", "approved_to_energize_mw_newest", "ercot_record_mw"]]
    f = answer("q391", "How much power have the big new users, data centres among them, asked Texas's grid for, against the most Texas has ever used at once?", "", spec, rows, [T11, T12],
               f"ERCOT, Large Load Interconnection Status Updates ({ll.ts_utc.min()[:10]} to {ll.ts_utc.max()[:10]}): MW approved to energize, the observed peaks of the approved loads, and the new "
               "submissions as the March 2026 report to TAC gives them (one report only); against ERCOT's highest hour of system load held (2015 on). A request is not a built facility, "
               "and the table does not say which loads are data centres.")
    g = A["q391"]["figures"]; g["record_hour"] = pk.ts_utc
    A["q391"]["sentence"] = (f"In its March 2026 report ERCOT counted {f['new_submissions_count_newest']:.0f} new requests for {f['new_submissions_mw_newest'] / 1e3:,.0f} GW, {f['submissions_over_record'] / 100:.1f} times ERCOT's highest hour since 2015 "
                             f"({f['ercot_record_mw'] / 1e3:.1f} GW, {pk.ts_utc[:10]}). Approved to switch on by June 2026: {f['approved_to_energize_mw_newest'] / 1e3:.1f} GW; actually drawn at their peak: "
                             f"{f['observed_nonsimultaneous_peak_mw_newest'] / 1e3:.1f} GW.")

    # ---------------- q392: hosting jobs
    T13 = "census_cbp_hosting_annual"
    cp = read(T13, usecols=["entity", "variable", "ts_utc", "value", "x_naics_vintage"])
    cp = cp[cp.variable == "employment"].assign(st=lambda x: x.entity.str.split(":").str[1].str.upper(), y=lambda x: x.ts_utc.str[:4])
    ny = cp.y.max()
    rows = []; spec = []
    for y in ("2012", ny):
        for r in cp[(cp.y == y) & cp.st.isin(STATES)].itertuples():
            rows.append(row(T13, r.entity, "employment", r.ts_utc, r.value, f"all{y}", r.st))
            if y == ny:
                rows.append(row(T13, r.entity, "employment", r.ts_utc, r.value, f"s_{r.st}", r.st))
    spec += [["sum", f"jobs_states_{ny}", f"all{ny}"], ["sum", "jobs_states_2012", "all2012"], ["argmax", "top_state", f"all{ny}"]]
    for s_ in STATES:
        if any(x["role"] == f"s_{s_}" for x in rows):
            spec += [["val", f"jobs_{s_}_newest", f"s_{s_}"]]
    f = answer("q392", "How many people work in data centres and hosting in each state, and where are the most?", "", spec, rows, [T13],
               f"Census Bureau, County Business Patterns, NAICS 518210 (data processing, hosting and related services; from 2022 the industry's newer definition), employees in the pay period "
               f"including 12 March, the states and DC, 2012 and {ny} (the newest held). The industry is wider than data centres: payment processing, web hosting and other data work are in it, "
               "and a data centre run by a firm in another industry is counted there. Refused in part: jobs at data centres alone are not held.")
    g = A["q392"]["figures"]
    g["jobs_states_newest"] = f[f"jobs_states_{ny}"]; g["newest_year"] = ny
    jb = {s_: f[f"jobs_{s_}_newest"] for s_ in STATES if f"jobs_{s_}_newest" in f}; rk = sorted(jb, key=lambda s_: -jb[s_])
    g.update({"rank": ",".join(rk), "top5": {s_: jb[s_] for s_ in rk[:5]}})
    A["q392"]["sentence"] = (f"About {g['jobs_states_newest'] / 1e3:,.0f} thousand people worked in data processing and hosting in {ny}, against {f['jobs_states_2012'] / 1e3:,.0f} thousand in 2012; the most in California "
                             f"({jb['CA']:,.0f}), then {NAME[rk[1]]} ({jb[rk[1]]:,.0f}) and {NAME[rk[2]]} ({jb[rk[2]]:,.0f}); Virginia, home of the most data centres, {rk.index('VA') + 1}th ({jb['VA']:,.0f}). "
                             "The count is of the industry, which is wider than data centres.")

    # ---------------- q393: California's carbon price
    T14 = "carb_auction_allowance_prices"
    cr = read(T14, usecols=["entity", "variable", "ts_utc", "value", "node"])
    cr = cr[(cr.entity == "carb:current_auction") & (cr.variable == "settlement_price")].sort_values("ts_utc")
    rows = []
    for i_, r in enumerate(cr.itertuples()):
        rows.append(row(T14, r.entity, "settlement_price", r.ts_utc, r.value, "all", f"{r.node}; {r.ts_utc[:7]}"))
        if i_ == 0:
            rows.append(row(T14, r.entity, "settlement_price", r.ts_utc, r.value, "first", f"{r.node}; {r.ts_utc[:7]}"))
        if i_ == len(cr) - 1:
            rows.append(row(T14, r.entity, "settlement_price", r.ts_utc, r.value, "newest", f"{r.node}; {r.ts_utc[:7]}"))
        if r.ts_utc[:4] == "2025":
            rows.append(row(T14, r.entity, "settlement_price", r.ts_utc, r.value, "y2025", f"{r.node}; {r.ts_utc[:7]}"))
    spec = [["val", "usd_first", "first"], ["val", "usd_newest", "newest"], ["max", "usd_max", "all"], ["argmax", "usd_max_at", "all"], ["min", "usd_min", "all"], ["argmin", "usd_min_at", "all"],
            ["mean", "usd_2025_mean", "y2025"], ["count", "n_auctions", "all"]]
    f = answer("q393", "What does it cost to put a ton of carbon dioxide into the air in California this year, against when the market began?", "", spec, rows, [T14],
               f"California Air Resources Board, cap-and-trade auctions (joint with Quebec from 2014): the settlement price of the current vintage's allowances, dollars a metric ton of CO2, "
               f"each quarterly auction from {cr.ts_utc.min()[:7]} to {cr.ts_utc.max()[:7]}, in dollars of each auction (not adjusted for inflation). The price at auction, not what a firm "
               "pays on the secondary market.")
    A["q393"]["sentence"] = (f"${f['usd_newest']:.2f} a ton at the newest auction ({cr.iloc[-1].node}, {cr.ts_utc.max()[:7]}), against ${f['usd_first']:.2f} at the first in {cr.ts_utc.min()[:7]}; "
                             f"the highest was ${f['usd_max']:.2f} ({f['usd_max_at']}). Not adjusted for inflation.")

    # ---------------- q394: chargers, Europe against America
    T15, T16 = "eurostat_ev_recharging_annual", "afdc_station_counts_annual"
    eu = read(T15, usecols=["entity", "variable", "ts_utc", "value"])
    eu = eu[eu.variable == "recharging_points"].assign(gc=lambda x: x.entity.str.split(":").str[1], y=lambda x: x.ts_utc.str[:4])
    af = read(T16, usecols=["entity", "variable", "ts_utc", "value"])
    af = af[(af.entity == "afdc_st:US") & (af.variable == "ev_ports")].assign(y=lambda x: x.ts_utc.str[:4]).drop_duplicates("y")
    rows = []
    for r in eu[eu.y == "2024"].itertuples():
        rows.append(row(T15, r.entity, "recharging_points", r.ts_utc, r.value, "eu2024", r.gc))
    for r in eu[eu.y == "2025"].itertuples():
        rows.append(row(T15, r.entity, "recharging_points", r.ts_utc, r.value, f"eu25_{r.gc}", r.gc))
    for y in ("2024", "2025"):
        r = af[af.y == y].iloc[0]; rows.append(row(T16, r.entity, "ev_ports", r.ts_utc, r.value, f"us{y}", y))
    spec = [["val", "nl_2025", "eu25_NL"], ["val", "fr_2025", "eu25_FR"], ["val", "us_ports_2025", "us2025"], ["val", "us_ports_2024", "us2024"], ["sum", "europe_reporting_2024", "eu2024"],
            ["count", "n_reporting_2024", "eu2024"], ["share", "nl_over_us_2025", "nl_2025", "us_ports_2025"], ["ratio", "europe_over_us_2024", "europe_reporting_2024", "us_ports_2024"]]
    f = answer("q394", "Does Europe have more public chargers for electric cars than America?", "", spec, rows, [T15, T16],
               "Eurostat (road_if_rchev), recharging points open to the public, each country as it reports (countries report from different years; the UK is not in it); against the "
               "Department of Energy's Alternative Fuels Data Center, the US's charging ports at the year's end, public and private non-residential. The two count differently: a point and a "
               "port are near enough, but AFDC counts some private chargers Eurostat would not. Refused in part: chargers for each car are not given, because the tables hold no count of "
               "Europe's electric cars.")
    A["q394"]["sentence"] = (f"Yes: the {f['n_reporting_2024']:.0f} European countries that report it had {f['europe_reporting_2024'] / 1e3:,.0f} thousand public charging points in 2024, {f['europe_over_us_2024']:.1f} times "
                             f"America's {f['us_ports_2024'] / 1e3:,.0f} thousand ports. In 2025 the Netherlands alone had {f['nl_2025']:,.0f}, {f['nl_over_us_2025']:.0f}% as many as the whole US ({f['us_ports_2025']:,.0f}).")

    # ================= DD. Wires, water, land and minerals
    # ---------------- q395: transmission lines
    T17 = "hifld_transmission_lines"
    hl = read(T17, usecols=["entity_id", "x_volt_class", "x_length_km", "x_status"])
    rows = []
    for r in hl.itertuples():
        km = float(r.x_length_km) if r.x_length_km == r.x_length_km else 0.0
        rows.append(row(T17, r.entity_id, "length_km", "", km, "all", f"{r.x_volt_class}; {r.x_status}"))
        rows.append(row(T17, r.entity_id, "length_km", "", km, f"v_{str(r.x_volt_class).split()[0].replace('-', '_')}", r.x_volt_class))
        if r.x_volt_class in ("500", "735 AND ABOVE"):
            rows.append(row(T17, r.entity_id, "length_km", "", km, "hv", r.x_volt_class))
    spec = [["sum", "km_all", "all"], ["count", "n_lines", "all"], ["sum", "km_500_and_up", "hv"], ["scale", "miles_all", "km_all", 1 / 1.609344], ["scale", "miles_500_and_up", "km_500_and_up", 1 / 1.609344]]
    for k_ in sorted(set(x["role"] for x in rows if x["role"].startswith("v_"))):
        spec += [["sum", f"km_{k_[2:]}", k_]]
    f = answer("q395", "How many miles of high-voltage power lines cross the country, and how many of them carry the highest voltages?", "", spec, rows, [T17],
               "HIFLD (the Department of Homeland Security's open infrastructure data), electric transmission lines: the lines the dataset holds, 220 kV and up, by voltage class, length "
               "computed on a sphere from each line's path (km; miles at 1.609344 km). Lines below 220 kV, the far larger lower-voltage network, are not in it. Refused in part: no table "
               "holds the country's roads, so that comparison is not made.")
    A["q395"]["sentence"] = (f"About {f['miles_all'] / 1e3:,.0f} thousand miles of lines at 220 kV and up ({f['n_lines']:,.0f} lines), and {f['miles_500_and_up'] / 1e3:,.0f} thousand miles of them at 500 kV or more, "
                             f"the highest voltages. Lines below 220 kV are not in the table.")

    # ---------------- q396: hydro plants' age
    T18 = "ornl_eha_hydropower_plants"
    hp = read(T18, usecols=["entity_id", "name", "geo", "capacity_mw", "hy_first_year", "psh_first_year"])
    hp = hp.assign(fy=hp.hy_first_year.fillna(hp.psh_first_year))
    rows = []
    for r in hp[hp.fy.notna()].itertuples():
        mw = float(r.capacity_mw) if r.capacity_mw == r.capacity_mw else 0.0
        rows.append(row(T18, r.entity_id, "first_year", "", int(r.fy), "fy", f"{r.name}; {r.geo}"))
        rows.append(row(T18, r.entity_id, "capacity_mw", "", mw, "mw_all", f"{r.name}; {r.geo}"))
        if int(r.fy) >= 2000:
            rows.append(row(T18, r.entity_id, "first_year", "", int(r.fy), "since2000", f"{r.name}; {r.geo}"))
            rows.append(row(T18, r.entity_id, "capacity_mw", "", mw, "mw2000", f"{r.name}; {r.geo}"))
    spec = [["mean", "mean_first_year", "fy"], ["count", "plants_dated", "fy"], ["count", "plants_since_2000", "since2000"], ["sum", "mw_since_2000", "mw2000"], ["sum", "mw_dated", "mw_all"],
            ["share", "mw_share_since_2000", "mw_since_2000", "mw_dated"], ["share", "plants_share_since_2000", "plants_since_2000", "plants_dated"]]
    f = answer("q396", "How old is the average American hydroelectric dam, and how many were built this century?", "", spec, rows, [T18],
               "Oak Ridge National Laboratory, Existing Hydropower Assets 2026: each plant in operation by the year its first unit came online (conventional hydro, else pumped storage); "
               f"{int(hp.fy.isna().sum())} plants without a year are left out. The year a plant's first unit came online, not the year its dam was built: a dam may be older than its plant, "
               "and many plants were refitted since.")
    g = A["q396"]["figures"]; g["mean_age_in_2026"] = 2026 - f["mean_first_year"]; g["median_first_year"] = float(hp.fy.dropna().median())
    A["q396"]["sentence"] = (f"About {g['mean_age_in_2026']:.0f} years: the average plant's first unit came online in {f['mean_first_year']:.0f}. Of {f['plants_dated']:,.0f} plants, {f['plants_since_2000']:.0f} came online "
                             f"from 2000 on ({f['plants_share_since_2000']:.0f}%), with {f['mw_share_since_2000']:.1f}% of the capacity ({f['mw_since_2000']:,.0f} MW of {f['mw_dated']:,.0f}).")

    # ---------------- q397: minerals from abroad
    T19 = "usgs_mcs_critical_minerals"
    mc = read(T19, usecols=["entity", "variable", "ts_utc", "value", "geo", "x_commodity", "x_detail"])
    mc = mc[(mc.variable == "net_import_reliance") & (mc.geo == "US")]
    nym = mc.ts_utc.str[:4].max()
    rows = []
    for r in mc[mc.ts_utc.str.startswith(nym)].itertuples():
        rows.append(row(T19, r.entity, "net_import_reliance", r.ts_utc, r.value, "all", r.x_commodity))
        rows.append(row(T19, r.entity, "net_import_reliance", r.ts_utc, r.value, "c_" + r.x_commodity.split()[0].lower(), r.x_commodity))
        if r.value >= 100:
            rows.append(row(T19, r.entity, "net_import_reliance", r.ts_utc, r.value, "full", r.x_commodity))
    spec = [["val", "nir_graphite", "c_graphite"], ["val", "nir_cobalt", "c_cobalt"], ["val", "nir_nickel", "c_nickel"], ["val", "nir_manganese", "c_manganese"],
            ["count", "n_minerals_newest", "all"], ["count", "n_at_100", "full"]]
    f = answer("q397", "How much of the lithium, graphite and other minerals that batteries need does America get from abroad?", "", spec, rows, [T19],
               f"USGS, Mineral Commodity Summaries 2026, net import reliance as a share of apparent US consumption, {nym} (the newest year), each mineral for which the table gives a figure "
               f"({len(mc[mc.ts_utc.str.startswith(nym)])} minerals). Refused in part: lithium has no figure in the table (USGS withholds it), so it is not answered.")
    g = A["q397"]["figures"]; g["minerals_at_100"] = sorted(x["label"] for x in rows if x["role"] == "full")
    A["q397"]["sentence"] = (f"All of its natural graphite and manganese, {f['nir_cobalt']:.0f}% of its cobalt and {f['nir_nickel']:.0f}% of its nickel, net of what it sells abroad, in {nym}; "
                             f"{f['n_at_100']:.0f} of the {f['n_minerals_newest']:.0f} minerals with a figure came wholly from abroad. Lithium's figure is withheld.")

    # ---------------- q398: land under solar farms
    T20 = "uspvdb_solar_facilities"
    pv = read(T20, usecols=["entity_id", "name", "state", "area_m2", "capacity_ac_mw", "project_year", "site_type"])
    rows = []
    for r in pv.itertuples():
        a_ = float(r.area_m2) if r.area_m2 == r.area_m2 else 0.0
        rows.append(row(T20, r.entity_id, "area_m2", "", a_, "all", f"{r.name}; {r.state}; {r.site_type}"))
        rows.append(row(T20, r.entity_id, "area_m2", "", a_, f"s_{r.state}", r.name))
        rows.append(row(T20, r.entity_id, "capacity_ac_mw", "", float(r.capacity_ac_mw) if r.capacity_ac_mw == r.capacity_ac_mw else 0.0, "mw", r.name))
    spec = [["sum", "m2_all", "all"], ["count", "n_facilities", "all"], ["sum", "mw_ac", "mw"], ["scale", "km2_all", "m2_all", 1e-6], ["scale", "sq_miles_all", "m2_all", 1 / 2589988.110336],
            ["ratio", "m2_per_mw", "m2_all", "mw_ac"]]
    for s_ in ("TX", "CA", "FL"):
        spec += [["sum", f"m2_{s_}", f"s_{s_}"], ["scale", f"km2_{s_}", f"m2_{s_}", 1e-6]]
    f = answer("q398", "How much land do America's solar farms cover?", "", spec, rows, [T20],
               f"USGS and Berkeley Lab, U.S. Large-Scale Solar Photovoltaic Database: the area inside each facility's drawn outline, square meters (square miles at 2,589,988.11 m2), "
               f"every facility listed (1 MW or more, through {int(pv.project_year.max())}). Rooftop panels are not in it. Refused in part: no table holds a state's area or the country's farmland, "
               "so those comparisons are not made.")
    A["q398"]["sentence"] = (f"About {f['sq_miles_all']:,.0f} square miles ({f['km2_all']:,.0f} km2) inside the outlines of {f['n_facilities']:,.0f} solar farms; Texas {f['km2_TX']:,.0f} km2, California {f['km2_CA']:,.0f}. "
                             f"Each MW of capacity takes about {f['m2_per_mw'] / 4046.8564224:.1f} acres.")

    # ================= DE. Next door and across the sea
    # ---------------- q399: Ontario's nuclear share
    T21 = "ieso_generation_fuel_hourly"
    io = read(T21, usecols=["entity", "variable", "ts_utc", "value"])
    io = io[io.variable.str.startswith("generation_")].assign(y=lambda x: x.ts_utc.str[:4])
    ag = io[io.y.isin([str(y) for y in range(2020, 2026)])].groupby(["y", "variable"]).value.sum()
    rows = []; spec = []
    for (y, v), val in ag.items():
        rows.append(row(T21, "ieso:ontario", v, f"{y}-01-01T00:00:00Z", val, f"all{y}", f"{v}, {y}, the hours summed"))
        if v == "generation_nuclear":
            rows.append(row(T21, "ieso:ontario", v, f"{y}-01-01T00:00:00Z", val, f"nuc{y}", f"{v}, {y}"))
        if v == "generation_gas":
            rows.append(row(T21, "ieso:ontario", v, f"{y}-01-01T00:00:00Z", val, f"gas{y}", f"{v}, {y}"))
    for y in range(2020, 2026):
        spec += [["sum", f"total_{y}", f"all{y}"], ["sum", f"nuclear_{y}", f"nuc{y}"], ["share", f"nuclear_share_{y}", f"nuclear_{y}", f"total_{y}"],
                 ["sum", f"gas_{y}", f"gas{y}"], ["share", f"gas_share_{y}", f"gas_{y}", f"total_{y}"]]
    f = answer("q399", "How much of Ontario's electricity came from nuclear plants this year?", "", spec, rows, [T21],
               "IESO, Ontario's generation output by fuel, every hour (MWh), summed over calendar years in UTC hours, 2020 to 2025 (2025 the newest full year); the generators the IESO "
               "dispatches, not the small ones on local wires.")
    A["q399"]["sentence"] = (f"{f['nuclear_share_2025']:.0f}% in 2025, still the largest part, but down from {f['nuclear_share_2020']:.0f}% in 2020, while gas rose from {f['gas_share_2020']:.0f}% to {f['gas_share_2025']:.0f}%.")

    # ---------------- q400: Scotland against England
    T22 = "desnz_uk_nations_electricity_annual"
    dn = read(T22, usecols=["entity", "variable", "ts_utc", "value"])
    dn = dn[dn.ts_utc.str.startswith("2025")]
    RN = ("wind", "hydro", "solar", "bioenergy", "wave_tidal")
    rows = []; spec = []
    for n in ("scotland", "england"):
        for r in dn.itertuples():
            p_ = r.entity.split(":")
            if p_[1] != n:
                continue
            it = p_[2]
            if any(it == f"{b}_{fu}" for b in ("mpp", "other") for fu in RN):
                rows.append(row(T22, r.entity, r.variable, r.ts_utc, r.value, f"ren_{n}", it))
            if it in ("mpp_wind", "other_wind"):
                rows.append(row(T22, r.entity, r.variable, r.ts_utc, r.value, f"wind_{n}", it))
            if it == "generated_total":
                rows.append(row(T22, r.entity, r.variable, r.ts_utc, r.value, f"gen_{n}", it))
            if it == "consumption_total":
                rows.append(row(T22, r.entity, r.variable, r.ts_utc, r.value, f"con_{n}", it))
            if it == "transfer_to_england" and n == "scotland":
                rows.append(row(T22, r.entity, r.variable, r.ts_utc, r.value, "tr_sc_en", it))
        spec += [["sum", f"renewable_{n}_2025", f"ren_{n}"], ["val", f"generated_{n}_2025", f"gen_{n}"], ["share", f"renewable_share_{n}_2025", f"renewable_{n}_2025", f"generated_{n}_2025"],
                 ["sum", f"wind_{n}_2025", f"wind_{n}"], ["val", f"consumption_{n}_2025", f"con_{n}"]]
    spec += [["share", "scotland_wind_over_consumption_2025", "wind_scotland_2025", "consumption_scotland_2025"], ["val", "scotland_transfer_to_england_2025", "tr_sc_en"],
             ["share", "transfer_share_of_generation", "scotland_transfer_to_england_2025", "generated_scotland_2025"]]
    f = answer("q400", "Does Scotland get more of its electricity from wind and other renewables than England does?", "", spec, rows, [T22],
               "DESNZ, electricity generation and supply in Scotland, Wales, Northern Ireland and England, 2026 edition, 2025: generation by fuel of the major power producers and of the "
               "other generators, by name (never a total row): renewables are wind, hydro (not pumped storage), solar, bioenergy, and wave and tidal; over all generation, storage output "
               "included. Generation in a nation, not what its homes used; the nations do not sum exactly to the UK.")
    A["q400"]["sentence"] = (f"Yes: {f['renewable_share_scotland_2025']:.0f}% of the electricity made in Scotland in 2025 came from renewables, against {f['renewable_share_england_2025']:.0f}% in England. "
                             f"Scotland's wind alone made {f['wind_scotland_2025'] / 1e6:.1f} TWh, {f['scotland_wind_over_consumption_2025']:.0f}% of all the electricity Scotland used; "
                             f"{f['scotland_transfer_to_england_2025'] / 1e6:.1f} TWh went south to England.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_v.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersV.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
