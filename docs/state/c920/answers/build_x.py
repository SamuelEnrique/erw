"""Chain 920, Part X, route 1: answer the twenty questions of questions_x.md (q421 to q440) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q421.csv to q440.csv,
their .py and .do files, and answersX.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_x.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(421, 441)]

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
    import pandas as pd

    def day(d):
        return f"{int(d[8:10])} {MON[int(d[5:7]) - 1]} {d[:4]}"

    # ================= DK. Winter, where the heat is electric
    # ---------------- q421: France, a December evening against a July evening
    T1 = "rte_eco2mix_france_halfhourly"
    fr = read(T1, usecols=["entity", "variable", "ts_utc", "value", "x_local_date", "x_local_hour"])
    fr = fr[(fr.variable == "consumption") & fr.x_local_date.str[5:7].isin(["07", "12"])]
    rows = []; spec = []
    EVE = ("18:00", "18:30", "19:00", "19:30")
    for (y, m), x in fr.groupby([fr.x_local_date.str[:4], fr.x_local_date.str[5:7]]):
        nm = "dec" if m == "12" else "jul"
        for r in x.itertuples():
            rows.append(row(T1, r.entity, "consumption", r.ts_utc, r.value, f"day_{nm}_{y}", f"{r.x_local_date} {r.x_local_hour} local"))
            if r.x_local_hour in EVE:
                rows.append(row(T1, r.entity, "consumption", r.ts_utc, r.value, f"eve_{nm}_{y}", f"{r.x_local_date} {r.x_local_hour} local, an evening half hour"))
        spec += [["mean", f"eve_{nm}_{y}", f"eve_{nm}_{y}"], ["max", f"max_{nm}_{y}", f"day_{nm}_{y}"], ["mean", f"mean_{nm}_{y}", f"day_{nm}_{y}"]]
    spec += [["ratio", "eve_ratio_2025", "eve_dec_2025", "eve_jul_2025"], ["pct", "eve_dec_over_jul_2025", "eve_dec_2025", "eve_jul_2025"]]
    f = answer("q421", "How much more electricity does France use on a cold December evening than on a summer evening?", "", spec, rows, [T1],
               "RTE eco2mix, France's consumption every half hour (MW), by RTE's local date and time: the mean of the four half hours from 18:00 to 19:30 of every day of December, "
               "against the same of July, each year held (December 2020 to 2025, July 2020 to 2026; the table ends 31 August 2026); and each month's highest half hour. "
               "A mean over every evening of the month, cold or mild, not the coldest evening alone; temperature is not in the table.")
    A["q421"]["sentence"] = (f"About half as much again: on December evenings of 2025 (18:00 to 19:30) France used {f['eve_dec_2025'] / 1e3:.1f} GW on average, against {f['eve_jul_2025'] / 1e3:.1f} GW "
                             f"on July 2025 evenings, {f['eve_dec_over_jul_2025']:+.0f}%. The highest half hour of December 2025 was {f['max_dec_2025'] / 1e3:.1f} GW, of July 2025 {f['max_jul_2025'] / 1e3:.1f} GW.")

    # ---------------- q422: Norway, January against July
    T2 = "ssb_norway_electricity_monthly"
    no = read(T2, usecols=["entity", "variable", "ts_utc", "value"])
    no = no[no.variable == "gross_electricity_consumption"]
    rows = []; spec = []
    have = set(no.ts_utc.str[:7])
    for r in no.itertuples():
        rows.append(row(T2, r.entity, "gross_electricity_consumption", r.ts_utc, r.value, "all", r.ts_utc[:7]))
        y, m = r.ts_utc[:4], r.ts_utc[5:7]
        if m in ("01", "07") and f"{y}-01" in have and f"{y}-07" in have:
            rows.append(row(T2, r.entity, "gross_electricity_consumption", r.ts_utc, r.value, f"{'jan' if m == '01' else 'jul'}{y}", r.ts_utc[:7]))
    ys = sorted({r.ts_utc[:4] for r in no.itertuples() if f"{r.ts_utc[:4]}-01" in have and f"{r.ts_utc[:4]}-07" in have})
    for y in ys:
        spec += [["val", f"jan_{y}", f"jan{y}"], ["val", f"jul_{y}", f"jul{y}"], ["ratio", f"ratio_{y}", f"jan_{y}", f"jul_{y}"]]
    spec += [["max", "max_month_mwh", "all"], ["argmax", "max_month", "all"]]
    f = answer("q422", "How much more electricity does Norway use in January than in July?", "", spec, rows, [T2],
               f"Statistics Norway (SSB), table 14091, gross electricity consumption a month (MWh), January against July, each year with both ({ys[0]} to {ys[-1]}). "
               "Gross consumption includes the power-intensive industry, the grid's losses and pumping, which change little through the year.")
    g = A["q422"]["figures"]
    rr = [f[f"ratio_{y}"] for y in ys]
    g["ratio_min"] = min(rr); g["ratio_max"] = max(rr)
    A["q422"]["sentence"] = (f"About {f['ratio_2026']:.1f} times as much: Norway used {f['jan_2026'] / 1e6:.1f} TWh in January 2026 and {f['jul_2026'] / 1e6:.1f} TWh in July 2026. "
                             f"In every year from {ys[0]}, January used {g['ratio_min']:.1f} to {g['ratio_max']:.1f} times July.")

    # ---------------- q423: Ontario, winter against summer
    T3 = "ieso_ontario_demand_hourly"
    on = read(T3, usecols=["entity", "variable", "ts_utc", "value"])
    on = on[on.variable == "ontario_demand"].assign(t=lambda x: pd.to_datetime(x.ts_utc.str[:19]) - pd.Timedelta(hours=5))
    S3 = {"winter_2025": lambda t: (t.dt.year == 2025) & t.dt.month.isin([1, 2]), "summer_2025": lambda t: (t.dt.year == 2025) & t.dt.month.isin([6, 7, 8]),
          "winter_2526": lambda t: ((t.dt.year == 2025) & (t.dt.month == 12)) | ((t.dt.year == 2026) & t.dt.month.isin([1, 2])),
          "summer_2026": lambda t: (t.dt.year == 2026) & t.dt.month.isin([6, 7, 8])}
    rows = []; spec = []
    for s_, fn in S3.items():
        for r in on[fn(on.t)].itertuples():
            rows.append(row(T3, r.entity, "ontario_demand", r.ts_utc, r.value, s_, f"{r.t:%Y-%m-%d %H:00} EST"))
        spec += [["max", f"peak_{s_}", s_], ["count", f"hours_{s_}", s_]]
    f = answer("q423", "Does Ontario use the most power on a winter evening or on a summer afternoon?", "", spec, rows, [T3],
               "IESO, Ontario demand (Ontario's own consumers, not exports) an hour, MW; the highest hour of each winter (January and February 2025; December 2025 to February 2026) "
               "and each summer (June to August 2025 and 2026); hours in Eastern Standard Time, as IESO reports them. The table begins on 1 January 2025.")
    g = A["q423"]["figures"]
    for s_, fn in S3.items():
        x = on[fn(on.t)]; tm = x.loc[x.value.idxmax(), "t"]
        g[f"peak_hour_est_{s_}"] = int(tm.hour); g[f"peak_day_{s_}"] = f"{tm:%Y-%m-%d}"
    A["q423"]["sentence"] = (f"On a summer afternoon: Ontario's highest hour of summer 2026 was {f['peak_summer_2026'] / 1e3:.1f} GW ({g['peak_day_summer_2026']}, {g['peak_hour_est_summer_2026']}:00 EST) "
                             f"and of summer 2025 {f['peak_summer_2025'] / 1e3:.1f} GW, against {f['peak_winter_2526'] / 1e3:.1f} GW last winter ({g['peak_day_winter_2526']}, {g['peak_hour_est_winter_2526']}:00) "
                             f"and {f['peak_winter_2025'] / 1e3:.1f} GW in January and February 2025.")

    # ---------------- q424: New Zealand, December against June
    T4 = "emi_nz_generation_demand_monthly"
    nz = read(T4, usecols=["entity", "variable", "ts_utc", "value"])
    nz = nz[(nz.entity == "emi:nz") & (nz.variable == "demand")]
    rows = []; spec = []
    for r in nz.itertuples():
        y, m = r.ts_utc[:4], r.ts_utc[5:7]
        if (m in ("06", "12") and "2015" <= y <= "2025") or r.ts_utc[:7] == "2026-06":
            rows.append(row(T4, r.entity, "demand", r.ts_utc, r.value, f"{'dec' if m == '12' else 'jun'}{y}", r.ts_utc[:7]))
        if y == "2025":
            rows.append(row(T4, r.entity, "demand", r.ts_utc, r.value, "m2025", r.ts_utc[:7]))
    for y in range(2015, 2026):
        spec += [["val", f"dec_{y}", f"dec{y}"], ["val", f"jun_{y}", f"jun{y}"], ["scale", f"dec_day_{y}", f"dec_{y}", 1 / 31], ["scale", f"jun_day_{y}", f"jun_{y}", 1 / 30]]
    spec += [["val", "jun_2026", "jun2026"], ["pct", "dec_over_jun_day_2025", "dec_day_2025", "jun_day_2025"], ["max", "max_month_mwh_2025", "m2025"]]
    f = answer("q424", "In New Zealand, where Christmas falls in summer, does December use less power than June?", "", spec, rows, [T4],
               "The Electricity Authority's EMI, New Zealand's grid demand a month (MWh), December against June, 2015 to 2025, and per day (December 31 days, June 30). "
               "Grid demand: power taken from the national grid, not power made and used behind a meter.")
    g = A["q424"]["figures"]
    m25 = nz[nz.ts_utc.str.startswith("2025")]
    g["max_month_2025"] = int(m25.loc[m25.value.idxmax(), "ts_utc"][5:7])
    lower = [y for y in range(2015, 2026) if f[f"dec_day_{y}"] < f[f"jun_day_{y}"]]
    g["years_dec_lower"] = len(lower)
    A["q424"]["sentence"] = (f"Yes: in December 2025 New Zealand's grid served {f['dec_day_2025'] / 1e3:,.0f} GWh a day, {f['dec_over_jun_day_2025']:+.0f}% on June 2025's {f['jun_day_2025'] / 1e3:,.0f} GWh a day; "
                             f"December was below June, a day for a day, in {len(lower)} of the 11 years 2015 to 2025. Its busiest month of 2025 was {MON[g['max_month_2025'] - 1]}.")

    # ================= DL. Sun and wind, too much and too little
    # ---------------- q425: California's curtailment
    T5 = "caiso_curtailment_daily"
    cu = read(T5, usecols=["entity", "variable", "ts_utc", "value"])
    newest = cu.ts_utc.str[:10].max()
    rows = []; spec = []
    for r in cu[cu.variable.isin(["curtailed_solar_mwh", "curtailed_wind_mwh"])].itertuples():
        y = r.ts_utc[:4]
        rows.append(row(T5, r.entity, r.variable, r.ts_utc, r.value, f"c{y}", r.variable))
        if r.ts_utc[5:10] <= newest[5:]:
            rows.append(row(T5, r.entity, r.variable, r.ts_utc, r.value, f"c{y}_ytd", f"{r.variable}; 1 January to {newest[5:]}"))
        if r.variable == "curtailed_solar_mwh" and y == "2025":
            rows.append(row(T5, r.entity, r.variable, r.ts_utc, r.value, "s2025", "solar"))
    for r in cu[cu.variable.isin(["solar_generation_mwh", "wind_generation_mwh"]) & cu.ts_utc.str.startswith("2025")].itertuples():
        rows.append(row(T5, r.entity, r.variable, r.ts_utc, r.value, "g2025", r.variable))
    for r in cu[cu.ts_utc.str.startswith("2026") & cu.variable.str.endswith(("_local_mwh", "_system_mwh"))].itertuples():
        rows.append(row(T5, r.entity, r.variable, r.ts_utc, r.value, "loc2026" if "_local_" in r.variable else "sys2026", f"{r.variable}: a part of the total, never added to it"))
    for r in cu[cu.variable.isin(["curtailed_solar_mwh", "curtailed_wind_mwh"]) & cu.ts_utc.str[:7].isin(["2025-04", "2025-05", "2026-04", "2026-05"])].itertuples():
        rows.append(row(T5, r.entity, r.variable, r.ts_utc, r.value, f"m{r.ts_utc[:4]}_{r.ts_utc[5:7]}", r.variable))
    for y in range(2015, 2026):
        spec += [["sum", f"mwh_{y}", f"c{y}"]]
    spec += [["sum", "mwh_2026_ytd", "c2026_ytd"], ["sum", "mwh_2025_ytd", "c2025_ytd"], ["pct", "change_ytd", "mwh_2026_ytd", "mwh_2025_ytd"],
             ["sum", "solar_2025", "s2025"], ["share", "solar_share_2025", "solar_2025", "mwh_2025"], ["sum", "gen_2025", "g2025"],
             ["sum", "local_2026", "loc2026"], ["sum", "system_2026", "sys2026"], ["sum", "mwh_2025_04", "m2025_04"], ["sum", "mwh_2025_05", "m2025_05"],
             ["sum", "mwh_2026_04", "m2026_04"], ["sum", "mwh_2026_05", "m2026_05"]]
    f = answer("q425", "How much solar and wind power did California throw away this year, against last year?", "", spec, rows, [T5],
               f"CAISO's production and curtailment data, daily: curtailed solar and curtailed wind (MWh; their local and system parts, a lower level, are not added), each full year 2015 to 2025, "
               f"and 2026 to {newest} against the same days of 2025. The share of output: curtailed over curtailed plus the solar and wind delivered, 2025. CAISO's area, not all of California.")
    g = A["q425"]["figures"]
    g["share_of_output_2025"] = f["mwh_2025"] / (f["gen_2025"] + f["mwh_2025"]) * 100
    g["local_share_2026"] = f["local_2026"] / (f["local_2026"] + f["system_2026"]) * 100
    A["q425"]["sentence"] = (f"Half as much again: from 1 January to {day(newest)} CAISO's grid curtailed {f['mwh_2026_ytd'] / 1e6:.1f} TWh of solar and wind, {f['change_ytd']:+.0f}% on the same days of 2025 "
                             f"({f['mwh_2025_ytd'] / 1e6:.1f} TWh); in all of 2025, {f['mwh_2025'] / 1e6:.1f} TWh, {g['share_of_output_2025']:.1f}% of what solar and wind could have delivered, "
                             f"{f['solar_share_2025']:.0f}% of it solar. In 2015 it was {f['mwh_2015'] / 1e6:.2f} TWh.")

    # ---------------- q426: the country with the most sun: refused
    T6 = "owid_ember_electricity_annual"
    ow = read(T6, usecols=["entity", "variable", "ts_utc", "value", "node"])
    ow = ow[(ow.variable == "electricity_demand") & ow.ts_utc.str.startswith("2025")]
    rows = [row(T6, r.entity, "electricity_demand", r.ts_utc, r.value, "d2025", r.node) for r in ow.itertuples()]
    spec = [["count", "entities_2025", "d2025"]]
    f = answer("q426", "Which country makes the largest share of its electricity from the sun?", "", spec, rows, [T6],
               "Refused: the ERW's copy of Our World in Data's energy dataset takes only Ember's demand and the power sector's emissions; generation by source, and so the sun's share, is "
               "not taken. The rows are the demand of the countries and regions held in 2025, given only to show what the table holds.")
    A["q426"]["sentence"] = (f"Refused: the table holds each country's demand and its power sector's emissions ({f['entities_2025']:.0f} countries and regions in 2025), not its generation from the sun.")

    # ---------------- q427: Portugal on renewables alone
    T7 = "energy_charts_portugal_power"
    pt = read(T7, usecols=["entity", "variable", "ts_utc", "value"])
    RN = ["biomass", "hydro_run_of_river", "hydro_water_reservoir", "wind_onshore", "wind_offshore", "solar"]
    pt = pt[pt.variable.isin(RN + ["load"])].assign(d=lambda x: x.ts_utc.str[:10])
    ld = pt[pt.variable == "load"].groupby("d").value.agg(["sum", "count"])
    rn = pt[pt.variable.isin(RN)].groupby("d").value.agg(["sum", "count"])
    full = ld[ld["count"] == 24].index
    last = max(full)
    rows = []; spec = []
    for d in full:
        y = d[:4]; L_ = float(ld.loc[d, "sum"]); R_ = float(rn.loc[d, "sum"]) if d in rn.index else 0.0; nr = int(rn.loc[d, "count"]) if d in rn.index else 0
        ts = f"{d}T00:00:00Z"
        rows.append(row(T7, "energy_charts:PT", "load", ts, L_, f"l{y}", f"{d} (UTC day), load, 24 hours summed (MW an hour = MWh)"))
        rows.append(row(T7, "energy_charts:PT", "renewables", ts, R_, f"r{y}", f"{d} (UTC day), {', '.join(RN)}, {nr} type-hours summed"))
        if R_ >= L_:
            rows.append(row(T7, "energy_charts:PT", "renewables", ts, R_, f"ok{y}", f"{d}: renewables at or above the load"))
            if y == "2025" and d[5:] <= last[5:]:
                rows.append(row(T7, "energy_charts:PT", "renewables", ts, R_, "oks2025", f"{d}: renewables at or above the load, 1 January to {last[5:]}"))
            rows.append(row(T7, "energy_charts:PT", "renewables", ts, R_, "okall", d))
    for y in range(2020, 2027):
        spec += [["count", f"days_{y}", f"ok{y}"], ["count", f"full_days_{y}", f"l{y}"], ["sum", f"ren_{y}", f"r{y}"], ["sum", f"load_{y}", f"l{y}"], ["share", f"share_{y}", f"ren_{y}", f"load_{y}"]]
    spec += [["count", "days_2025_same", "oks2025"], ["count", "days_all", "okall"]]
    f = answer("q427", "On how many days this year did Portugal make all the electricity it used from renewables?", "", spec, rows, [T7],
               f"Energy-Charts (Fraunhofer ISE), Portugal's public net production by type and load an hour (MW): a day counts when the day's renewable production (biomass, run-of-river and "
               f"reservoir hydro, onshore and offshore wind, solar; not pumped storage, not 'others') summed to at least the day's load; UTC days with all 24 hours of load only, 2020 to {last}. "
               "Over a day, not every hour: on such a day Portugal may still import or burn gas at some hours and export at others.")
    A["q427"]["sentence"] = (f"On {f['days_2026']:.0f} day{'' if f['days_2026'] == 1 else 's'} of 2026 to {day(last)}, Portugal's renewables made at least as much power over the day as it used, against {f['days_2025_same']:.0f} on the same days of 2025 "
                             f"({f['days_2025']:.0f} in all of 2025, {f['days_2020']:.0f} in 2020). Over all of 2025 renewables made {f['share_2025']:.0f}% of the power used.")

    # ---------------- q428: Denmark, hours of wind above all its use
    T8 = "energinet_dk_production_hourly"
    dk = read(T8, usecols=["entity", "variable", "ts_utc", "value"])
    WV = ["offshore_wind_ge100mw", "offshore_wind_lt100mw", "onshore_wind_ge50kw", "onshore_wind_lt50kw"]
    w_ = dk[dk.variable.isin(WV)].groupby("ts_utc").value.agg(["sum", "count"])
    c_ = dk[dk.variable == "gross_consumption"].groupby("ts_utc").value.agg(["sum", "count"])
    hrs = c_[c_["count"] == 2].index
    lastt = max(hrs)
    rows = []; spec = []
    for y in ("2025", "2026"):
        hy = [t for t in hrs if t[:4] == y]
        W_ = float(w_.loc[hy, "sum"].sum()); C_ = float(c_.loc[hy, "sum"].sum())
        rows.append(row(T8, "energinet:DK1+DK2", "wind", f"{y}-01-01T00:00:00Z", W_, f"w{y}", f"{y}, wind (four sizes, DK1 and DK2), {len(hy)} hours summed"))
        rows.append(row(T8, "energinet:DK1+DK2", "gross_consumption", f"{y}-01-01T00:00:00Z", C_, f"c{y}", f"{y}, gross consumption (DK1 and DK2), {len(hy)} hours summed"))
        spec += [["sum", f"wsum_{y}", f"w{y}"], ["sum", f"csum_{y}", f"c{y}"], ["share", f"wind_share_{y}", f"wsum_{y}", f"csum_{y}"], ["count", f"hours_{y}", f"ok{y}"]]
    for t in hrs:
        W1 = float(w_.loc[t, "sum"]) if t in w_.index else 0.0; C1 = float(c_.loc[t, "sum"])
        if W1 >= C1:
            rows.append(row(T8, "energinet:DK1+DK2", "wind", t, W1, f"ok{t[:4]}", f"wind {W1:.1f} MWh against gross consumption {C1:.1f} MWh, the hour"))
            rows.append(row(T8, "energinet:DK1+DK2", "gross_consumption", t, C1, f"use{t[:4]}", "gross consumption, an hour counted"))
            if t[:4] == "2025" and t[5:] <= lastt[5:]:
                rows.append(row(T8, "energinet:DK1+DK2", "wind", t, W1, "oks2025", f"an hour counted, 1 January to {lastt[5:13]}"))
    spec += [["count", "hours_2025_same", "oks2025"]]
    f = answer("q428", "In how many hours of this year did Denmark's wind make more electricity than all of Denmark used?", "", spec, rows, [T8],
               f"Energinet, production and consumption settlement an hour (MWh), Denmark's two price areas together: the hours in which onshore and offshore wind (all four sizes) made at "
               f"least the gross consumption, 2025 and 2026 to {lastt[:13]} UTC (the table begins with 2025; earlier years are refused). Settlement data, revised for up to two years.")
    g = A["q428"]["figures"]
    for y in ("2025", "2026"):
        g[f"n_hours_{y}"] = sum(1 for t in hrs if t[:4] == y)
    g["most_wind_over_use_pct"] = max(float(w_.loc[t, "sum"]) / float(c_.loc[t, "sum"]) for t in hrs if t in w_.index) * 100
    A["q428"]["sentence"] = (f"In {f['hours_2026']:.0f} hours of 2026 to 13 October, Denmark's wind made at least as much as the whole country used, against {f['hours_2025_same']:.0f} in the same hours of 2025 "
                             f"({f['hours_2025']:.0f} in all of 2025, {f['hours_2025'] / g['n_hours_2025'] * 100:.1f}% of its hours). Over 2025 wind made {f['wind_share_2025']:.0f}% of what Denmark used. Earlier years are not held.")

    # ================= DM. Building and connecting
    # ---------------- q429: the largest coal mine
    T9 = "eia_coal_mine_production_annual"
    cm = read(T9, usecols=["entity", "variable", "ts_utc", "value", "node", "x_msha_id", "x_state", "x_operator"])
    cm = cm[(cm.variable == "production") & cm.ts_utc.str[:4].isin(["2014", "2024"])].assign(y=lambda x: x.ts_utc.str[:4])
    rows = []; spec = []
    for y in ("2024", "2014"):
        x = cm[cm.y == y]
        bym = x.groupby("x_msha_id").value.sum().sort_values(ascending=False)
        top, second = bym.index[0], bym.index[1]
        for r in x.itertuples():
            rows.append(row(T9, r.entity, "production", r.ts_utc, r.value, f"all{y}", f"{r.node} ({r.x_state})"))
            if r.x_msha_id == top:
                rows.append(row(T9, r.entity, "production", r.ts_utc, r.value, f"top{y}", f"{r.node} ({r.x_state}), {r.x_operator}"))
            if r.x_msha_id == second:
                rows.append(row(T9, r.entity, "production", r.ts_utc, r.value, f"sec{y}", f"{r.node} ({r.x_state})"))
            if r.x_msha_id in set(bym.index[:10]):
                rows.append(row(T9, r.entity, "production", r.ts_utc, r.value, f"ten{y}", f"{r.node} ({r.x_state})"))
        spec += [["sum", f"tons_total_{y}", f"all{y}"], ["sum", f"tons_top_{y}", f"top{y}"], ["share", f"share_top_{y}", f"tons_top_{y}", f"tons_total_{y}"],
                 ["sum", f"tons_second_{y}", f"sec{y}"], ["sum", f"ten_{y}", f"ten{y}"], ["share", f"share_top10_{y}", f"ten_{y}", f"tons_total_{y}"]]
    f = answer("q429", "How much of America's coal comes from its single largest mine?", "", spec, rows, [T9],
               "EIA, coal production by mine (short tons), 2024 (the newest year held) and 2014: each mine's rows (by rank and type) summed by its MSHA id; the country's total is every mine's "
               "production that year (preparation plants report none).")
    g = A["q429"]["figures"]
    for y in ("2024", "2014"):
        x = cm[cm.y == y]; bym = x.groupby("x_msha_id").value.sum()
        g[f"mines_producing_{y}"] = int((bym > 0).sum())
        t_ = x[x.x_msha_id == bym.idxmax()].iloc[0]; g[f"top_name_{y}"] = f"{t_.node} ({t_.x_state[:2]})".replace(" Mine (", " (")
    A["q429"]["sentence"] = (f"About one ton in nine: in 2024 the {g['top_name_2024']} mine dug {f['tons_top_2024'] / 1e6:.1f} million tons, {f['share_top_2024']:.1f}% of the country's "
                             f"{f['tons_total_2024'] / 1e6:.0f} million; the ten largest mines dug {f['share_top10_2024']:.0f}%, of {g['mines_producing_2024']} that produced. "
                             f"In 2014 the largest, {g['top_name_2014']}, dug {f['tons_top_2014'] / 1e6:.0f} million tons, {f['share_top_2014']:.1f}%.")

    # ---------------- q430: what a wind farm costs to build
    T10 = "lbnl_wind_costs"
    wc = read(T10, usecols=["entity", "variable", "ts_utc", "value", "node"])
    wc = wc[wc.entity.isin(["lbnl_wind_cost:capex:us", "lbnl_wind_cost:lcoe:us"])]
    rows = []; spec = []
    for r in wc.itertuples():
        k = r.entity.split(":")[1]; y = r.ts_utc[:4]
        rows.append(row(T10, r.entity, k, r.ts_utc, r.value, f"{k}{y}", r.node))
        if k == "capex":
            rows.append(row(T10, r.entity, k, r.ts_utc, r.value, "capall", r.node))
    for y in range(2012, 2026):
        spec += [["val", f"capex_{y}", f"capex{y}"], ["val", f"lcoe_{y}", f"lcoe{y}"]]
    spec += [["min", "capex_min", "capall"], ["pct", "capex_change_10y", "capex_2025", "capex_2015"], ["pct", "capex_change_from_2022", "capex_2025", "capex_2022"],
             ["pct", "lcoe_change_10y", "lcoe_2025", "lcoe_2015"]]
    f = answer("q430", "What does it cost to build a wind farm now, for each kilowatt, against ten years ago?", "", spec, rows, [T10],
               "Berkeley Lab, Land-Based Wind Energy Technology Data (2026 edition): the capacity-weighted average installed cost of US wind projects (USD/kW) and their levelized cost "
               "(USD/MWh), by year of commercial operation, in 2025 dollars; 2025 against 2015. A sample of projects, not all of them.")
    g = A["q430"]["figures"]
    cx = wc[wc.entity == "lbnl_wind_cost:capex:us"]
    g["capex_min_year"] = int(cx.loc[cx.value.idxmin(), "ts_utc"][:4]); g["capex_first_year"] = int(cx.ts_utc.str[:4].min())
    A["q430"]["sentence"] = (f"About the same as ten years ago, after a dip: wind projects that came online in 2025 cost ${f['capex_2025']:,.0f} a kilowatt to build (2025 dollars), against ${f['capex_2015']:,.0f} in 2015 "
                             f"({f['capex_change_10y']:+.0f}%) and ${f['capex_2022']:,.0f} in 2022, {'the lowest of every year held from ' + str(g['capex_first_year']) if g['capex_min_year'] == 2022 else 'not the lowest'} ({f['capex_change_from_2022']:+.0f}% since).")

    # ---------------- q431: the wait to connect
    T11 = "interconnection_durations_summary"
    du = read(T11, usecols=["entity", "variable", "ts_utc", "value"])
    du = du[du.entity == "lbnl_durations:us"]
    rows = []; spec = []
    for r in du[du.variable.isin(["median_months", "projects", "median_months_5y"])].itertuples():
        y = r.ts_utc[:4]
        rows.append(row(T11, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable}{y}", f"projects that began operating in {y}"))
        if r.variable == "median_months":
            rows.append(row(T11, r.entity, r.variable, r.ts_utc, r.value, "medall", y))
    for y in range(2000, 2026):
        spec += [["val", f"median_months_{y}", f"median_months{y}"], ["val", f"projects_{y}", f"projects{y}"]]
    spec += [["val", "median_5y_2025", "median_months_5y2025"], ["val", "median_5y_2015", "median_months_5y2015"], ["max", "median_max", "medall"], ["argmax", "median_max_year", "medall"],
             ["scale", "years_2025", "median_months_2025", 1 / 12], ["scale", "years_2008", "median_months_2008", 1 / 12], ["scale", "years_2015", "median_months_2015", 1 / 12]]
    f = answer("q431", "How long does a new power plant wait from asking to connect to the grid to switching on, and is the wait getting longer?", "", spec, rows, [T11],
               "The ERW's summary of Berkeley Lab's Queued Up data: the median months from an interconnection request to commercial operation, US, by the year the project began operating "
               "(1999 to 2025), and the five-year rolling median. Only projects that finished are counted: those still waiting, or withdrawn, are not.")
    A["q431"]["sentence"] = (f"Longer every few years: the plants that switched on in 2025 had waited a median {f['median_months_2025']:.0f} months ({f['years_2025']:.1f} years) from asking to connect, "
                             f"against {f['median_months_2015']:.0f} months in 2015 and {f['median_months_2008']:.0f} in 2008. Over five years the median rose from {f['median_5y_2015']:.0f} months (2011 to 2015) "
                             f"to {f['median_5y_2025']:.0f} (2021 to 2025).")

    # ================= DN. Gas, oil and money
    # ---------------- q432: where the LNG goes
    T12 = "eia_gas_trade_country_monthly"
    EU = {"Belgium", "Croatia", "Finland", "France", "Germany", "Greece", "Italy", "Lithuania", "Malta", "Netherlands", "Poland", "Portugal",
          "Spain", "Turkiye", "United Kingdom"}
    AS = {"Bangladesh", "China", "India", "Indonesia", "Japan", "Malaysia", "Pakistan", "Philippines", "Singapore", "South Korea", "Taiwan", "Thailand",
          "Israel", "Jordan", "Kuwait", "United Arab Emirates", "Bahrain"}
    gt = read(T12, usecols=["entity", "variable", "ts_utc", "value", "node"])
    gt = gt[(gt.variable == "volume") & gt.ts_utc.str[:4].isin(["2025", "2026"])]
    rows = []; spec = []; byc = {}
    for r in gt.itertuples():
        m = r.ts_utc[:7]; ks = [m[:4]] + ([m[:4] + "_jul"] if m[5:] <= "07" else [])
        if r.entity == "eia_gas_trade:NGM_EPG0_EVE_NUS-Z00_MMCF":
            for k in ks:
                rows.append(row(T12, r.entity, "volume", r.ts_utc, r.value, f"tot{k}", "all LNG exports by vessel (EIA's total series)"))
            continue
        if "Exports by Vessel" in r.node and " to " in r.node and "from Canada" not in r.node and "Re-Export" not in r.node:
            c = r.node.split(" to ", 1)[1].split("(")[0].strip()
            gp = "eu" if c in EU else ("asia" if c in AS else "other")
            for k in ks:
                rows.append(row(T12, r.entity, "volume", r.ts_utc, r.value, f"{gp}{k}", c))
                rows.append(row(T12, r.entity, "volume", r.ts_utc, r.value, f"all{k}", c))
            if m[:4] == "2025":
                byc[c] = byc.get(c, 0.0) + float(r.value)
    for k in ("2025", "2025_jul", "2026_jul"):
        for gp in ("eu", "asia", "other", "all"):
            spec += [["sum", f"mmcf_{gp}_{k}", f"{gp}{k}"]]
        spec += [["share", f"share_eu_{k}", f"mmcf_eu_{k}", f"mmcf_all_{k}"], ["share", f"share_asia_{k}", f"mmcf_asia_{k}", f"mmcf_all_{k}"], ["sum", f"mmcf_total_series_{k}", f"tot{k}"]]
    top = max(byc, key=byc.get)
    for r in gt.itertuples():
        if r.ts_utc[:4] == "2025" and "Exports by Vessel" in r.node and r.node.split(" to ", 1)[-1].split("(")[0].strip() == top and "Re-Export" not in r.node:
            rows.append(row(T12, r.entity, "volume", r.ts_utc, r.value, "topc", top))
    spec += [["sum", "mmcf_top_country_2025", "topc"]]
    f = answer("q432", "Where does America's liquefied natural gas go: how much to Europe, and how much to Asia?", "", spec, rows, [T12],
               "EIA, US LNG exports by vessel by country of destination (MMcf), 2025 and January to July of 2025 and 2026 (the newest month held); re-exports of foreign LNG and trucks are not "
               "counted. Europe here is the European countries named, Turkiye and the UK among them; Asia includes the Middle East. A cargo's first destination, not where the gas is burned.")
    g = A["q432"]["figures"]; g["top_country_2025"] = top
    A["q432"]["sentence"] = (f"Mostly to Europe: in 2025, {f['share_eu_2025']:.0f}% of the LNG America shipped went to European countries and {f['share_asia_2025']:.0f}% to Asia and the Middle East; "
                             f"from January to July 2026, {f['share_eu_2026_jul']:.0f}% and {f['share_asia_2026_jul']:.0f}%. The largest single buyer in 2025 was {'the ' if top in ('Netherlands', 'United Kingdom', 'United Arab Emirates') else ''}{top} "
                             f"({f['mmcf_top_country_2025'] / f['mmcf_all_2025'] * 100:.0f}%).")
    g["share_top_country_2025"] = f["mmcf_top_country_2025"] / f["mmcf_all_2025"] * 100

    # ---------------- q433: Europe's gas from Russia
    T13 = "eurostat_gas_import_origin_annual"
    eo = read(T13, usecols=["entity", "variable", "ts_utc", "value", "x_geo_code", "x_partner"])
    eo = eo[eo.x_partner == "RU"]
    rows = []; spec = []
    for r in eo.itertuples():
        y = r.ts_utc[:4]
        rows.append(row(T13, r.entity, "import_dependency_by_origin", r.ts_utc, r.value, f"a{y}", r.x_geo_code))
        if r.value >= 50:
            rows.append(row(T13, r.entity, "import_dependency_by_origin", r.ts_utc, r.value, f"ge{y}", r.x_geo_code))
        if y == "2020" and r.x_geo_code in ("DE", "IT", "FR", "PL", "NL"):
            rows.append(row(T13, r.entity, "import_dependency_by_origin", r.ts_utc, r.value, f"ru{r.x_geo_code}", r.x_geo_code))
    for y in ("2015", "2020"):
        spec += [["count", f"areas_{y}", f"a{y}"], ["count", f"areas_ge50_{y}", f"ge{y}"]]
    for gg in ("DE", "IT", "FR", "PL", "NL"):
        spec += [["val", f"ru_{gg}_2020", f"ru{gg}"]]
    f = answer("q433", "How much of Europe's imported gas came from Russia in the newest year held, against 2021?", "", spec, rows, [T13],
               "Eurostat nrg_ind_idogas, natural gas import dependency by country of origin (percent), Russia, each country reported, 2015 and 2020. Refused in part: Eurostat's table "
               "ends with 2020 (its last update was 29 September 2022), so 2021 and every year since the war are not held; nor is a figure for Europe as a whole.")
    A["q433"]["sentence"] = (f"Not answered for 2021 or since: the table ends with 2020. In 2020, {f['areas_ge50_2020']:.0f} of the {f['areas_2020']:.0f} European countries reported depended on Russia "
                             f"for half or more of their gas imports; Germany {f['ru_DE_2020']:.0f}%, Poland {f['ru_PL_2020']:.0f}%, Italy {f['ru_IT_2020']:.0f}%, France {f['ru_FR_2020']:.0f}%.")

    # ---------------- q434: Cushing
    T14 = "eia_crude_tank_farm_stocks_monthly"
    ck = read(T14, usecols=["entity", "variable", "ts_utc", "value"])
    ck = ck[(ck.entity == "eia_crude_tank_farm_stocks:MCRST_YCUOK_1") & (ck.ts_utc.str[5:7] == "07")]
    rows = [row(T14, r.entity, "ending_stocks", r.ts_utc, r.value, "jul", r.ts_utc[:7]) for r in ck.itertuples()]
    rows += [row(T14, r.entity, "ending_stocks", r.ts_utc, r.value, f"j{r.ts_utc[:4]}", r.ts_utc[:7]) for r in ck.itertuples() if r.ts_utc[:4] in ("2025", "2026")]
    rows += [row(T14, r.entity, "ending_stocks", r.ts_utc, r.value, "jul2026r", "July 2026") for r in ck.itertuples() if r.ts_utc[:4] == "2026"]
    spec = [["val", "kbbl_jul_2026", "j2026"], ["val", "kbbl_jul_2025", "j2025"], ["count", "julys", "jul"], ["max", "kbbl_jul_max", "jul"], ["min", "kbbl_jul_min", "jul"],
            ["argmax", "jul_max_month", "jul"], ["argmin", "jul_min_month", "jul"]]
    f = answer("q434", "How much oil is held in the tanks at Cushing, Oklahoma, going into this winter, against the years before?", "", spec, rows, [T14],
               f"EIA, Cushing, Oklahoma, ending stocks of crude oil (thousand barrels) at the end of July, each year held ({ck.ts_utc.min()[:4]} to 2026); July 2026 is the newest month held, so "
               "'going into this winter' is answered with the end of July.")
    g = A["q434"]["figures"]
    g["rank_low_2026"] = 1 + int((ck.value < f["kbbl_jul_2026"]).sum())
    A["q434"]["sentence"] = (f"Low: at the end of July 2026, the newest month held, Cushing held {f['kbbl_jul_2026'] / 1e3:.1f} million barrels, against {f['kbbl_jul_2025'] / 1e3:.1f} million a year before; "
                             f"of the {f['julys']:.0f} Julys held, {g['rank_low_2026'] - 1} ended lower. The most at a July's end was {f['kbbl_jul_max'] / 1e3:.1f} million.")

    # ---------------- q435: the money managers' bets
    T15 = "cftc_cot_positions"
    ct = read(T15, usecols=["entity", "variable", "ts_utc", "value", "node"])
    rows = []; spec = []
    for code, nm in (("cftc:067651", "wti"), ("cftc:06765T", "brent")):
        x = ct[ct.entity == code]
        nd = x.ts_utc.str[:10].max(); yb = (datetime.date.fromisoformat(nd) - datetime.timedelta(days=364)).isoformat()
        for r in x.itertuples():
            d = r.ts_utc[:10]
            if r.variable == "managed_money_net":
                rows.append(row(T15, r.entity, r.variable, r.ts_utc, r.value, f"{nm}all", r.node))
                if d == nd:
                    rows.append(row(T15, r.entity, r.variable, r.ts_utc, r.value, f"{nm}n", r.node))
                if d == yb:
                    rows.append(row(T15, r.entity, r.variable, r.ts_utc, r.value, f"{nm}y", r.node))
            elif d == nd and r.variable in ("managed_money_long", "managed_money_short"):
                rows.append(row(T15, r.entity, r.variable, r.ts_utc, r.value, f"{nm}{r.variable[14:]}", r.node))
        spec += [["val", f"{nm}_net_newest", f"{nm}n"], ["val", f"{nm}_net_year_before", f"{nm}y"], ["val", f"{nm}_long_newest", f"{nm}long"], ["val", f"{nm}_short_newest", f"{nm}short"],
                 ["count", f"{nm}_weeks", f"{nm}all"], ["max", f"{nm}_net_max", f"{nm}all"], ["min", f"{nm}_net_min", f"{nm}all"]]
    nd = ct.ts_utc.str[:10].max()
    f = answer("q435", "Are the money managers betting on the price of oil to rise or to fall, and how does that compare with a year ago?", "", spec, rows, [T15],
               f"CFTC Commitments of Traders, disaggregated, futures only: managed money's long, short and net (long less short) contracts in NYMEX WTI and Brent last day, the report of {nd} "
               "against the report 52 weeks before, and every week held from 2015. Positions, not a forecast; the CFTC does not say why.")
    g = A["q435"]["figures"]
    for code, nm in (("cftc:067651", "wti"), ("cftc:06765T", "brent")):
        s_ = ct[(ct.entity == code) & (ct.variable == "managed_money_net")].value
        g[f"{nm}_rank_low"] = 1 + int((s_ < f[f"{nm}_net_newest"]).sum())
    A["q435"]["sentence"] = (f"Barely either way in WTI: on {day(nd)} money managers held a net {f['wti_net_newest']:+,.0f} contracts in NYMEX WTI ({f['wti_long_newest']:,.0f} long, {f['wti_short_newest']:,.0f} short), "
                             f"against {f['wti_net_year_before']:+,.0f} a year before; {g['wti_rank_low'] - 1} of the {f['wti_weeks']:.0f} weeks held since 2015 were lower. In Brent last day, net {f['brent_net_newest']:+,.0f}.")

    # ================= DO. Rules, alerts and forecasts
    # ---------------- q436: the forecasts on holidays
    T16 = "eia930_forecast_error_daily"
    fe = read(T16, usecols=["entity", "variable", "ts_utc", "value", "x_level"])
    fe = fe[fe.x_level == "region"]

    def thanks(y):
        d0 = datetime.date(y, 11, 1)
        return (d0 + datetime.timedelta(days=(3 - d0.weekday()) % 7 + 21)).isoformat()
    hol = {}
    for y in range(2018, 2027):
        hol[f"{y}-01-01"] = "newyear"; hol[f"{y}-07-04"] = "july4"; hol[f"{y}-12-25"] = "christmas"; hol[thanks(y)] = "thanksgiving"
    rows = []
    for r in fe.itertuples():
        d = r.ts_utc[:10]; h = hol.get(d)
        rows.append(row(T16, r.entity, "demand_forecast_ape_pct", r.ts_utc, r.value, "holiday" if h else "other", h or ""))
        if h:
            rows.append(row(T16, r.entity, "demand_forecast_ape_pct", r.ts_utc, r.value, h, h))
    spec = []
    for k in ("holiday", "other", "newyear", "july4", "thanksgiving", "christmas"):
        spec += [["mean", f"ape_{k}", k], ["count", f"n_{k}", k]]
    spec += [["pct", "holiday_worse_pct", "ape_holiday", "ape_other"], ["pct", "christmas_worse_pct", "ape_christmas", "ape_other"]]
    f = answer("q436", "Do the grid operators guess the next day's demand worse on holidays than on ordinary days?", "", spec, rows, [T16],
               "The ERW's forecast-error table from EIA-930: each of the 13 US regions' day-ahead demand forecast against the demand that came, the mean absolute miss over the day's hours "
               "as a percent; New Year's Day, the Fourth of July, Thanksgiving and Christmas Day (July 2018 to 14 December 2026) against every other day. Each region-day counts once.")
    A["q436"]["sentence"] = (f"Yes, somewhat: on the four big holidays the regions' next-day forecasts missed demand by {f['ape_holiday']:.1f}% on average, against {f['ape_other']:.1f}% on other days "
                             f"({f['holiday_worse_pct']:+.0f}%); on Christmas Day {f['ape_christmas']:.1f}%, on Thanksgiving {f['ape_thanksgiving']:.1f}%.")

    # ---------------- q437: the LCFS credit
    T17 = "carb_lcfs_credit_prices"
    lc = read(T17, usecols=["entity", "variable", "ts_utc", "value"])
    lc = lc[lc.variable == "credit_price_weekly_avg"]
    nd = lc.ts_utc.str[:10].max()
    rows = [row(T17, r.entity, r.variable, r.ts_utc, r.value, "all", r.ts_utc[:10]) for r in lc.itertuples()]
    rows += [row(T17, r.entity, r.variable, r.ts_utc, r.value, "new", r.ts_utc[:10]) for r in lc.itertuples() if r.ts_utc[:10] == nd]
    rows += [row(T17, r.entity, r.variable, r.ts_utc, r.value, "y2025", r.ts_utc[:10]) for r in lc.itertuples() if r.ts_utc[:4] == "2025"]
    spec = [["val", "usd_newest", "new"], ["max", "usd_max", "all"], ["argmax", "usd_max_week", "all"], ["count", "weeks", "all"], ["mean", "usd_2025_mean", "y2025"],
            ["pct", "below_max_pct", "usd_newest", "usd_max"]]
    f = answer("q437", "What is a California low-carbon fuel credit worth now, against its highest?", "", spec, rows, [T17],
               f"California Air Resources Board, LCFS credit price, the volume-weighted average of each week's credit transfers (USD a credit, one credit a ton of CO2), weekly from 2019 to {nd}. "
               "What a credit adds to a gallon is not in the table.")
    A["q437"]["sentence"] = (f"Well under half its highest: in the week of {day(nd)} a credit traded at ${f['usd_newest']:.0f} on average, against ${f['usd_max']:.0f} in the week of {day(f['usd_max_week'])}, the most of "
                             f"every week held from 2019; 2025 averaged ${f['usd_2025_mean']:.0f}.")

    # ---------------- q438: California's Flex Alerts
    T18 = "flex_alert_effects"
    fl = read(T18, usecols=["entity", "variable", "ts_utc", "value"])
    rows = []; spec = []
    for r in fl[fl.variable == "alert_hours"].itertuples():
        rows.append(row(T18, r.entity, "alert_hours", r.ts_utc, r.value, f"d{r.ts_utc[:4]}", r.ts_utc[:10]))
    for r in fl[fl.variable.isin(["year_reduction_mwh", "year_reduction_pct"])].itertuples():
        rows.append(row(T18, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable}{r.ts_utc[:4]}", r.ts_utc[:4]))
    for y in range(2018, 2025):
        spec += [["count", f"alert_days_{y}", f"d{y}"], ["val", f"year_reduction_mwh_{y}", f"year_reduction_mwh{y}"], ["val", f"year_reduction_pct_{y}", f"year_reduction_pct{y}"]]
    f = answer("q438", "How many times did California ask people to cut their power use this year, and how much did they cut?", "", spec, rows, [T18],
               "The ERW's Flex Alert scorecard (derived from CAISO's grid emergencies list and EIA-930 demand, with a weather model): alert days a year, 2018 to 2024, and the estimated "
               "reduction over each year's alert hours (predicted less actual demand; positive is a cut). Refused in part: no Flex Alert is listed after 24 July 2024 to the table's window "
               "end, so 'this year' has none; and the scorecard's own method finds the estimate turns on the model chosen.")
    A["q438"]["sentence"] = (f"None this year: the last Flex Alert held was on 24 July 2024. California called {f['alert_days_2020']:.0f} alert days in 2020 and {f['alert_days_2022']:.0f} in 2022; "
                             f"the ERW's scorecard finds no clear cut, its estimate for 2022's alert hours {f['year_reduction_mwh_2022'] / 1e3:+.1f} GWh (positive would be a cut), and it turns on the model chosen.")

    # ---------------- q439: ERCOT's notices
    T19 = "ercot_grid_notices"
    en = read(T19, usecols=["event_id", "event_date", "event_type", "x_counts", "source"])
    rows = []; spec = []
    for r in en.itertuples():
        y = r.event_date[:4]
        if r.x_counts == "yes":
            rows.append(row(T19, r.event_id, r.event_type, r.event_date, 1.0, f"c{y}", f"{r.event_type}; {r.source}"))
        if r.event_type == "conservation_appeal":
            rows.append(row(T19, r.event_id, r.event_type, r.event_date, 1.0, f"a{y}", r.source))
    have_ = {r_["role"] for r_ in rows}
    for y in range(2019, 2027):
        spec += [["count", f"counted_{y}", f"c{y}"]] if f"c{y}" in have_ else []
        spec += [["count", f"appeals_{y}", f"a{y}"]] if f"a{y}" in have_ else []
    f = answer("q439", "How many emergency notices did the Texas grid post this year, against the year of the 2021 winter storm?", "", spec, rows, [T19],
               "The ERW's table of ERCOT's grid notices (from ERCOT's news releases, and since May 2026 also the control room's operations messages): the notices the table marks as counting "
               "(grid conditions, not updates or statements), and the conservation appeals, each year 2019 to 2026 (to 15 October 2026). The control room's messages, held for 2026 only, add "
               "to 2026's count; the years are not fully alike.")
    g = A["q439"]["figures"]
    for y in range(2019, 2027):
        for k, rl in (("counted", "c"), ("appeals", "a")):
            if f"{rl}{y}" not in have_:
                g[f"{k}_{y}"] = 0
    f = g
    A["q439"]["sentence"] = (f"No conservation appeal in 2025 or 2026 so far, against {f['appeals_2021']:.0f} in 2021, {f['appeals_2022']:.0f} in 2022 and {f['appeals_2023']:.0f} in 2023. Counting every grid "
                             f"notice the table marks, 2026 has {f['counted_2026']:.0f} to 15 October and 2021 had {f['counted_2021']:.0f}; 2026's include the control room's messages, held only since May.")

    # ---------------- q440: the government's outlook to 2050
    T20 = "eia_aeo_electricity"
    ae = read(T20, usecols=["entity", "variable", "ts_utc", "value", "node", "x_scenario", "x_scenario_name"])
    ae = ae[ae.entity.str.startswith("eia_aeo_2026:cnsm_NA_elep_NA_tel_NA_usa_blnkwh:") & ae.ts_utc.str[:4].isin(["2025", "2050"])]
    rows = []; spec = []
    cases = sorted(ae.x_scenario.unique())
    for r in ae.itertuples():
        rows.append(row(T20, r.entity, "value", r.ts_utc, r.value, f"{r.x_scenario}{r.ts_utc[:4]}", f"{r.node}; {r.x_scenario_name}"))
    for c in cases:
        spec += [["val", f"mwh_2025_{c}", f"{c}2025"], ["val", f"mwh_2050_{c}", f"{c}2050"], ["pct", f"change_{c}", f"mwh_2050_{c}", f"mwh_2025_{c}"]]
    f = answer("q440", "How much more electricity does the government's outlook expect the country to use in 2050 than now?", "", spec, rows, [T20],
               "EIA, Annual Energy Outlook 2026, table 8, total electricity use (billion kWh, held as MWh), 2050 against 2025, in each of its 11 cases. AEO2026 names no reference case, "
               "so no single figure is the government's expectation; these are projections, not data.")
    g = A["q440"]["figures"]
    ch = {c: f[f"change_{c}"] for c in cases}
    g["change_max"] = max(ch.values()); g["change_min"] = min(ch.values())
    g["case_max"] = ae[ae.x_scenario == max(ch, key=ch.get)].x_scenario_name.iloc[0]; g["case_min"] = ae[ae.x_scenario == min(ch, key=ch.get)].x_scenario_name.iloc[0]
    A["q440"]["sentence"] = (f"Not double: in EIA's 2026 outlook, the country's electricity use in 2050 is {g['change_min']:.0f}% to {g['change_max']:.0f}% above 2025's {f['mwh_2025_cb2026'] / 1e9:.1f} trillion kWh, "
                             f"across its 11 cases (the most in '{g['case_max']}', the least in '{g['case_min']}'). EIA names no reference case.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_x.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersX.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
