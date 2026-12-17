"""Chain 920, Part Z, route 1: answer the twenty questions of questions_z.md (q461 to q480) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q461.csv to q480.csv,
their .py and .do files, and answersZ.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_z.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(461, 481)]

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
    import collections
    import datetime
    import statistics
    import pandas as pd

    def day(d):
        return f"{int(d[8:10])} {MON[int(d[5:7]) - 1]} {d[:4]}"

    def s_(x):
        """a column read as text: 2015.0 becomes 2015, a blank becomes ''"""
        return x.map(lambda v: "" if pd.isna(v) else (str(int(v)) if isinstance(v, float) and v == int(v) else str(v)))

    # ================= DU. Winter and the cold
    # ---------------- q461: each degree colder
    T1 = "eia930_demand_weather"
    dw = read(T1, usecols=["entity", "variable", "ts_utc", "value", "ba"])
    dw = dw[dw.variable.str.startswith("winter_peak_") & dw.ts_utc.str[:4].isin(["2025", "2026"]) & dw.value.notna()]
    rows = []; spec = []
    for r in dw.itertuples():
        k = f"{r.ba}_{r.variable[len('winter_peak_'):]}_{r.ts_utc[:4]}"
        rows.append(row(T1, r.entity, r.variable, r.ts_utc, r.value, k, f"{r.ba}, the winter ending in {r.ts_utc[:4]}"))
        spec.append(["val", k, k])
    f = answer("q461", "How much more electricity does the country use for each degree colder on a winter day?", "", spec, rows, [T1],
               "Refused as asked: no table held gives the electricity a degree colder calls for. Held instead: the ERW's derived table of the seven ISOs' demand with the weather "
               "taken out (EIA-930 hourly demand and NOAA's airport weather): the winter peak hour (December of the year before to February), metered, against the mean of 2019 to "
               "2021, and the part of the change the fit puts on the weather. The newest winter is 2025-26 (the row of 2026); ISO-NE holds no row of 2026.")
    BA = {"ciso": "California", "erco": "Texas", "miso": "MISO", "nyis": "New York", "pjm": "PJM", "swpp": "SPP", "isne": "New England"}
    w26 = [b for b in BA if f"{b}_growth_pct_2026" in f]
    A["q461"]["sentence"] = ("Refused as asked: no table held gives the power a degree colder calls for. What is held: last winter's busiest hour against the mean of 2019 to 2021 in "
                             + "; ".join(f"{BA[b]} {f[f'{b}_growth_pct_2026']:+.0f}% (weather {f[f'{b}_weather_pct_2026']:+.0f} points)" for b in w26) + ".")

    # ---------------- q462: oil in the cold
    T2 = "eia923_plant_fuel_monthly"
    OIL = {"DFO", "RFO", "JF", "KER", "WO"}
    ef = read(T2, usecols=["entity", "variable", "ts_utc", "value", "x_ba_code"])
    ef = ef.assign(fu=ef.entity.str.split(":").str[3], m=ef.ts_utc.str[5:7].astype(int))
    oil = ef[ef.fu.isin(OIL) & ef.variable.isin(["net_generation", "fuel_consumed_electric"])]
    rows = []; spec = []
    for r in oil.itertuples():
        k = "mwh" if r.variable == "net_generation" else "tbtu"
        rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, f"{k}_us_{r.m:02d}", f"{r.fu}, {r.x_ba_code}"))
        if r.x_ba_code == "ISNE":
            rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, f"{k}_isne_{r.m:02d}", f"{r.fu}, ISNE"))
    have = {x["role"] for x in rows}
    for a in ("us", "isne"):
        for m in range(1, 13):
            for k in ("tbtu", "mwh"):
                if f"{k}_{a}_{m:02d}" in have:
                    spec.append(["sum", f"{k}_{a}_{m:02d}", f"{k}_{a}_{m:02d}"])
    f = answer("q462", "How much oil do power plants burn in the coldest month, against summer?", "", spec, rows, [T2],
               "EIA-923, each plant's monthly fuel burned for electricity (TBtu) and net generation (MWh), 2025 (the only year held): petroleum liquids (distillate, residual, jet "
               "fuel, kerosene, waste oil; petroleum coke left out), the country and the plants of ISO New England's balancing authority. The coldest month is not measured here: "
               "January is named as the month. All net generation of each month (every fuel) is summed for the share.")
    g = A["q462"]["figures"]
    for a in ("us", "isne"):
        for m in range(1, 13):
            for k in ("tbtu", "mwh"):
                g.setdefault(f"{k}_{a}_{m:02d}", 0.0)
        g[f"tbtu_{a}_year"] = sum(g[f"tbtu_{a}_{m:02d}"] for m in range(1, 13))
    ng = ef[ef.variable == "net_generation"].groupby("m").value.sum()
    for m in range(1, 13):
        g[f"mwh_all_{m:02d}"] = float(ng[m])
    A["q462"]["sentence"] = (f"In January 2025 the country's power plants burned {g['tbtu_us_01']:.1f} trillion Btu of oil for electricity, against {g['tbtu_us_07']:.1f} in July; "
                             f"in New England {g['tbtu_isne_01']:.2f} against {g['tbtu_isne_07']:.2f}. Oil made {g['mwh_us_01'] / g['mwh_all_01'] * 100:.1f}% of the country's January generation.")

    # ---------------- q463: gas plants that can burn oil
    T3 = "eia860_multifuel_generators"
    mf = read(T3, usecols=["entity_id", "name", "status", "capacity_mw", "x_energy_source_1", "x_switch_between_oil_and_natural_gas", "x_time_to_switch_from_gas_to_oil", "x_state",
                           "x_air_permit_limits", "x_storage_limits"])
    mf = mf[(mf.status == "operating") & (mf.x_energy_source_1 == "NG")]
    rows = []
    NE = {"CT", "MA", "ME", "NH", "RI", "VT"}
    for r in mf.itertuples():
        cap = 0.0 if pd.isna(r.capacity_mw) else r.capacity_mw
        ks = ["gas"]
        if r.x_switch_between_oil_and_natural_gas == "Y":
            ks.append("switch")
            if r.x_air_permit_limits == "Y":
                ks.append("switch_air")
            if r.x_storage_limits == "Y":
                ks.append("switch_storage")
            if r.x_air_permit_limits != "Y" and r.x_storage_limits != "Y":
                ks.append("switch_neither")
            if r.x_time_to_switch_from_gas_to_oil == "1H":
                ks.append("switch_1h")
        if r.x_switch_between_oil_and_natural_gas == "Y":
            ks.append(f"switch_st_{r.x_state}")
        if r.x_state in NE:
            ks += [k + "_ne" for k in ks if k in ("gas", "switch", "switch_1h")]
        for k in ks:
            rows.append(row(T3, r.entity_id, "capacity_mw", "", cap, k, f"{r.name}, {r.x_state}"))
    spec = []
    for k in ("gas", "switch", "switch_1h", "gas_ne", "switch_ne", "switch_1h_ne", "switch_air", "switch_storage", "switch_neither"):
        spec += [["count", f"n_{k}", k], ["sum", f"mw_{k}", k]]
    for k in sorted({x["role"] for x in rows if x["role"].startswith("switch_st_")}):
        spec.append(["sum", f"mw_{k}", k])
    spec += [["share", "switch_share", "mw_switch", "mw_gas"], ["share", "switch_1h_share", "mw_switch_1h", "mw_gas"]]
    f = answer("q463", "How many of the country's gas power plants can switch to oil when gas runs short?", "", spec, rows, [T3],
               "EIA-860, data year 2025, the multifuel schedule: operating generators whose first fuel is natural gas, their nameplate MW, those that report they can switch between "
               "oil and gas, and of those the ones that switch from gas to oil within an hour; New England's (CT, MA, ME, NH, RI, VT). Refused in part: the schedule holds only "
               "generators that report more than one fuel, so it is not set against every gas plant. 'Can switch' is the owner's report; the oil on site (storage limits) and air "
               "permits can stop it.")
    assert f["mw_switch_ne"] == f["mw_gas_ne"]
    A["q463"]["sentence"] = (f"Of the {f['mw_gas'] / 1e3:,.0f} GW of gas generators in EIA's multifuel schedule, {f['mw_switch'] / 1e3:,.0f} GW ({f['switch_share']:.0f}%) report they can switch "
                             f"to oil, {f['mw_switch_1h'] / 1e3:,.0f} GW within an hour; in New England all {f['mw_gas_ne'] / 1e3:.1f} GW of them can. Of the switchers, {f['mw_switch_air'] / 1e3:,.0f} GW report "
                             f"air permit limits and {f['mw_switch_storage'] / 1e3:,.0f} GW limits on the oil they can store. Set against every gas plant: refused.")

    # ---------------- q464: plants out of service in the cold
    T4 = "generation_outages_hourly"
    go = read(T4, usecols=["entity", "variable", "ts_utc", "value"])
    go = go[(go.entity == "spp:SPP") & (go.variable == "outage_mw_total")].assign(m=lambda x: x.ts_utc.str[:7])
    WIN = {"winter": ("2025-12", "2026-02"), "summer": ("2026-06", "2026-08"), "feb2021": ("2021-02", "2021-02"), "winter_before": ("2024-12", "2025-02")}
    rows = []; spec = []
    for nm, (a, b) in WIN.items():
        for r in go[(go.m >= a) & (go.m <= b)].itertuples():
            rows.append(row(T4, r.entity, r.variable, r.ts_utc, r.value, nm, r.ts_utc))
        spec += [["mean", f"mean_{nm}", nm], ["max", f"max_{nm}", nm], ["count", f"hours_{nm}", nm], ["argmax", f"max_{nm}_hour", nm]]
    T4b = "noaa_grid_weather_daily"
    wt = read(T4b, usecols=["entity", "variable", "ts_utc", "value"])
    wt = wt[(wt.entity == "iso:spp") & (wt.variable == "temperature_f") & (wt.ts_utc.str[:10] >= "2025-12-01") & (wt.ts_utc.str[:10] <= "2026-02-28")]
    c_ = wt.loc[wt.value.idxmin()]; cd = c_.ts_utc[:10]
    rows.append(row(T4b, c_.entity, "temperature_f", c_.ts_utc, c_.value, "coldest", f"SPP's coldest day of winter 2025-26, {cd}"))
    d0 = pd.Timestamp(cd) + pd.Timedelta(hours=6)
    hrs = {(d0 + pd.Timedelta(hours=h)).strftime("%Y-%m-%dT%H:00:00Z") for h in range(24)}
    for r in go[go.ts_utc.isin(hrs)].itertuples():
        rows.append(row(T4, r.entity, r.variable, r.ts_utc, r.value, "coldest_day", f"{r.ts_utc}, Central day {cd}"))
    spec += [["val", "coldest_temp", "coldest"], ["mean", "coldest_mean", "coldest_day"], ["count", "coldest_hours", "coldest_day"],
             ["pct", "winter_on_summer", "mean_winter", "mean_summer"]]
    f = answer("q464", "How much power plant capacity was out of service in the coldest hour of last winter, against a summer peak?", "", spec, rows, [T4, T4b],
               "SPP's generation on outage (MW, every fuel, the SPP balancing area as SPP prints it; its western area SWPW, reported from 2026, is not added), hourly: winter 2025-26 "
               "(December to February, UTC hours) against summer 2026 (June to August), winter 2024-25 and February 2021. The coldest day is SPP's lowest daily mean temperature of "
               "winter 2025-26 in NOAA's airport weather (five stations, weighted, degrees F); its outage is the mean of the 24 hours of the Central day. Refused in part: the coldest "
               "hour and the summer's busiest hour are not held (temperature is daily, and demand is not read here); CAISO's outages are a different measure and are not added.")
    g = A["q464"]["figures"]; g["coldest_day"] = cd
    assert f["mean_winter"] > f["mean_summer"] and f["max_winter"] > f["max_summer"]
    A["q464"]["sentence"] = (f"In SPP, more plant capacity was out of service in winter than in summer: {f['mean_winter'] / 1e3:.1f} GW on average from December 2025 to February 2026, "
                             f"against {f['mean_summer'] / 1e3:.1f} GW in summer 2026 ({f['winter_on_summer']:+.0f}%); the most in one hour {f['max_winter'] / 1e3:.1f} GW against {f['max_summer'] / 1e3:.1f} GW. "
                             f"In February 2021 it averaged {f['mean_feb2021'] / 1e3:.1f} GW. On the coldest day of last winter ({day(cd)}, {f['coldest_temp']:.0f} F) it was {f['coldest_mean'] / 1e3:.1f} GW.")

    # ================= DV. Batteries and reserves
    # ---------------- q465: the batteries' output
    T5 = "eia930_all_storage"
    bs = read(T5, usecols=["entity", "variable", "ts_utc", "value", "ba"])
    bs = bs[bs.ba.isin(["us48", "erco"]) & bs.ts_utc.str[:4].isin(["2025", "2026"]) & (bs.ts_utc.str[5:10] <= "12-13") & bs.value.notna()]
    rows = []; spec = []
    for r in bs.itertuples():
        y = r.ts_utc[:4]
        rows.append(row(T5, r.entity, r.variable, r.ts_utc, r.value, f"{r.ba}_{y}", r.ts_utc))
        if r.value > 0:
            rows.append(row(T5, r.entity, r.variable, r.ts_utc, r.value, f"{r.ba}_dis_{y}", r.ts_utc))
        elif r.value < 0:
            rows.append(row(T5, r.entity, r.variable, r.ts_utc, r.value, f"{r.ba}_chg_{y}", r.ts_utc))
    have = {x["role"] for x in rows}
    for b in ("us48", "erco"):
        for y in ("2025", "2026"):
            spec.append(["count", f"{b}_hours_{y}", f"{b}_{y}"])
            spec.append(["sum", f"{b}_dis_{y}", f"{b}_dis_{y}"])
            if f"{b}_chg_{y}" in have:
                spec += [["sum", f"{b}_chg_{y}", f"{b}_chg_{y}"], ["count", f"{b}_negative_hours_{y}", f"{b}_chg_{y}"]]
    f = answer("q465", "How much electricity did the country's grid batteries give back this year, against last year?", "", spec, rows, [T5],
               "EIA-930, hourly battery net generation (MW, positive while discharging, negative while charging where the balancing authority reports charging), the Lower 48 and ERCOT, "
               "1 January to 13 December (UTC hours) of 2025 and 2026. Refused against last year: ERCOT reported no charging hour until December 2025, and the Lower 48 had fewer "
               "charging hours in 2025, so the two years' positive hours are not alike. 2026's discharge and charging are given; the table begins in November 2024.")
    g = A["q465"]["figures"]
    for b in ("us48", "erco"):
        for y in ("2025", "2026"):
            g.setdefault(f"{b}_chg_{y}", 0.0); g.setdefault(f"{b}_negative_hours_{y}", 0)
    A["q465"]["sentence"] = (f"Refused against last year: Texas's grid began reporting its batteries' charging only in December 2025, so 2025 and 2026 are not alike. From 1 January "
                             f"to 13 December 2026 the Lower 48's batteries gave {f['us48_dis_2026'] / 1e6:.1f} billion kWh and took {-g['us48_chg_2026'] / 1e6:.1f} billion; "
                             f"Texas's gave {f['erco_dis_2026'] / 1e6:.1f} billion.")

    # ---------------- q466: California's reserve prices
    T6 = "caiso_as_prices"
    ca = read(T6, usecols=["entity", "variable", "ts_utc", "value"])
    ca = ca[(ca.entity == "caiso:AS_CAISO_EXP") & (ca.ts_utc.str[5:10] >= "07-15") & (ca.ts_utc.str[5:10] <= "12-14") & ca.value.notna()]
    rows = []; spec = []
    for (v_, y), x in ca.groupby([ca.variable.str.split("_").str[-1], ca.ts_utc.str[:4]]):
        for r in x.itertuples():
            rows.append(row(T6, r.entity, r.variable, r.ts_utc, r.value, f"{v_}_{y}", r.ts_utc))
        spec += [["mean", f"{v_}_{y}", f"{v_}_{y}"], ["count", f"{v_}_hours_{y}", f"{v_}_{y}"]]
    spec += [["pct", "ru_2026_on_2023", "ru_2026", "ru_2023"], ["pct", "sr_2026_on_2023", "sr_2026", "sr_2023"]]
    f = answer("q466", "What does California pay to keep power in reserve now, against three years ago?", "", spec, rows, [T6],
               "CAISO's day-ahead ancillary service prices (USD for a MW held for an hour), the expanded system region AS_CAISO_EXP (the internal region AS_CAISO's prices are "
               "nearly all zero), the mean of the hours of 15 July to 14 December (UTC days) of 2023 (the table begins on 14 July 2023), 2024, 2025 and 2026: regulation up (ru) "
               "and down (rd), spinning (sr) and non-spinning (nr) reserve. Prices, not what CAISO paid in all (the quantities are not read).")
    assert f["ru_2023"] > f["ru_2026"] > f["ru_2025"] and f["sr_2023"] > f["sr_2026"] > f["sr_2025"]
    A["q466"]["sentence"] = (f"Less than three years ago, though more than last year: from 15 July to 14 December 2026, CAISO's day-ahead price for regulation up averaged ${f['ru_2026']:.2f} "
                             f"a MW an hour, against ${f['ru_2023']:.2f} in 2023 and ${f['ru_2025']:.2f} in 2025; spinning reserve ${f['sr_2026']:.2f} against ${f['sr_2023']:.2f} and ${f['sr_2025']:.2f}.")

    # ---------------- q467: SPP's reserve prices
    T7 = "spp_as_prices"
    sp = read(T7, usecols=["entity", "variable", "ts_utc", "value"])
    sp = sp.assign(sv=sp.variable.str.split("_").str[-1])
    sp = sp[(sp.entity == "spp:SPP") & sp.sv.isin(["regup", "regdn", "spin", "supp"]) & sp.ts_utc.str[:4].isin(["2025", "2026"]) & (sp.ts_utc.str[5:10] <= "10-03") & sp.value.notna()]
    rows = []; spec = []
    for (v_, y), x in sp.groupby(["sv", sp.ts_utc.str[:4]]):
        for r in x.itertuples():
            rows.append(row(T7, r.entity, r.variable, r.ts_utc, r.value, f"{v_}_{y}", r.ts_utc))
        spec += [["mean", f"{v_}_{y}", f"{v_}_{y}"], ["count", f"{v_}_hours_{y}", f"{v_}_{y}"]]
    spec += [["pct", "regup_change", "regup_2026", "regup_2025"], ["pct", "spin_change", "spin_2026", "spin_2025"]]
    f = answer("q467", "And the grid of the central plains (the Southwest Power Pool)?", "", spec, rows, [T7],
               "SPP's day-ahead operating reserve clearing prices (USD for a MW held for an hour), the SPP system rows, the mean of the hours of 1 January to 3 October (UTC days) of "
               "2025 and 2026: regulation up and down, spinning and supplemental reserve. Refused against three years ago: the table begins on 1 September 2024 and ends on 3 October 2026.")
    A["q467"]["sentence"] = (f"Refused against three years ago (the table begins in September 2024). From 1 January to 3 October, SPP's regulation up averaged ${f['regup_2026']:.2f} a MW an hour "
                             f"in 2026 against ${f['regup_2025']:.2f} in 2025 ({f['regup_change']:+.0f}%), spinning reserve ${f['spin_2026']:.2f} against ${f['spin_2025']:.2f} ({f['spin_change']:+.0f}%).")

    # ---------------- q468: a battery's market value in Texas
    T8 = "ercot_storage_rt_monthly"
    er = read(T8, usecols=["entity", "variable", "ts_utc", "value"])
    er = er[(er.entity == "ercot:esr_fleet") & er.variable.isin(["revenue_market_hub_usd_per_mw", "revenue_da_usd_per_mw", "mw", "days_held"])]
    rows = []; spec = []
    for r in er.itertuples():
        k = f"{r.variable}_{r.ts_utc[5:7]}"
        rows.append(row(T8, r.entity, r.variable, r.ts_utc, r.value, k, r.ts_utc[:7]))
        rows.append(row(T8, r.entity, r.variable, r.ts_utc, r.value, f"all_{r.variable}", r.ts_utc[:7]))
        spec.append(["val", k, k])
    spec += [["sum", "market_hub_per_mw_sum", "all_revenue_market_hub_usd_per_mw"], ["sum", "da_per_mw_sum", "all_revenue_da_usd_per_mw"], ["count", "months", "all_mw"],
             ["max", "market_hub_month_max", "all_revenue_market_hub_usd_per_mw"], ["argmax", "market_hub_month_max_label", "all_revenue_market_hub_usd_per_mw"]]
    f = answer("q468", "What did a megawatt of battery earn in Texas's real-time market this year, against two years ago?", "", spec, rows, [T8],
               "The ERW's derived table of ERCOT's storage disclosures (60 days old when published): the battery fleet's market value at the hub average price, a MW of the month's "
               "highest day-ahead capacity, February to August 2026 (August to the 27th; no other month is held), and the day-ahead awards at their own prices. Not what any "
               "battery earned: real-time energy is valued at the hub, not at each battery's node, and contracts, tolls and settlement charges are left out. Refused against two years ago: not held.")
    A["q468"]["sentence"] = (f"Refused against two years ago: only February to August 2026 is held. In those seven months Texas's battery fleet's market value at the hub price came to "
                             f"${f['market_hub_per_mw_sum']:,.0f} a MW, the most in April (${f['revenue_market_hub_usd_per_mw_04']:,.0f}); a rough measure, not what any battery earned.")

    # ================= DW. Building and connecting
    # ---------------- q469: what waits in the queue
    T9 = "lbnl_interconnection_queue"
    lq = read(T9, usecols=["entity_id", "status", "capacity_mw", "type_clean", "type_1", "type_2", "type_3", "mw_1", "mw_2", "mw_3", "ia_date", "region"])
    ac = lq[lq.status == "active"]
    rows = []; bp = 0.0
    for r in ac.itertuples():
        cap = 0.0 if pd.isna(r.capacity_mw) else r.capacity_mw
        rows.append(row(T9, r.entity_id, "capacity_mw", "", cap, "all", f"{r.type_clean}, {r.region}"))
        if r.type_clean in ("Battery", "Solar", "Solar+Battery", "Wind", "Gas"):
            rows.append(row(T9, r.entity_id, "capacity_mw", "", cap, r.type_clean, f"{r.type_clean}, {r.region}"))
        for i in (1, 2, 3):
            if getattr(r, f"type_{i}") in ("Battery", "Solar") and not pd.isna(getattr(r, f"mw_{i}")):
                rows.append(row(T9, r.entity_id, f"mw_{i}", "", getattr(r, f"mw_{i}"), getattr(r, f"type_{i}").lower() + "_parts", f"part {i} of a {r.type_clean} request"))
    spec = [["sum", "battery_parts_mw", "battery_parts"], ["sum", "solar_parts_mw", "solar_parts"], ["share", "battery_on_solar_parts", "battery_parts_mw", "solar_parts_mw"]]
    for k in ("all", "Battery", "Solar", "Solar+Battery", "Wind", "Gas"):
        spec += [["sum", f"mw_{k}", k], ["count", f"n_{k}", k]]
    f = answer("q469", "How much battery capacity is waiting to connect to the grid, against solar?", "", spec, rows, [T9],
               "Berkeley Lab's Queued Up data file, 2026 edition (requests through 2025): requests still active, their capacity (MW) by Berkeley Lab's type; and the battery MW of "
               "every active request, counted from each of its parts (a solar and battery request's battery part counts), beside the solar parts counted the same way. A request in the "
               "queue is not a plant: most are withdrawn.")
    assert f["battery_parts_mw"] < f["solar_parts_mw"]
    A["q469"]["sentence"] = (f"Less than solar, but not by much: counting each part of every request, {f['battery_parts_mw'] / 1e3:,.0f} GW of batteries were waiting to connect at the end of 2025, "
                             f"against {f['solar_parts_mw'] / 1e3:,.0f} GW of solar ({f['battery_on_solar_parts']:.0f}% as much); batteries on their own {f['mw_Battery'] / 1e3:,.0f} GW, solar on its own {f['mw_Solar'] / 1e3:,.0f} GW.")

    # ---------------- q470: agreements signed
    rows = []
    lq = lq.assign(iy=lq.ia_date.astype(str).str[:4])
    for r in lq[(lq.iy >= "2015") & (lq.iy <= "2025") & lq.iy.str.isdigit()].itertuples():
        rows.append(row(T9, r.entity_id, "capacity_mw", "", 0.0 if pd.isna(r.capacity_mw) else r.capacity_mw, f"y{r.iy}", f"agreement dated {r.ia_date}, {r.status}"))
    T10 = "interconnection_agreements_signed"
    ia = read(T10, usecols=["entity_id", "capacity_mw", "fuel"])
    for r in ia.itertuples():
        rows.append(row(T10, r.entity_id, "capacity_mw", "", 0.0 if pd.isna(r.capacity_mw) else r.capacity_mw, "signed", r.fuel))
    fu = ia.assign(c=ia.capacity_mw.fillna(0)).groupby("fuel").c.sum()
    for fl, v in fu.items():
        rows.append(row(T10, "", "capacity_mw", "", v, "signed_fuel", fl))
    spec = [["sum", "signed_mw", "signed"], ["count", "signed_n", "signed"], ["max", "signed_top_mw", "signed_fuel"], ["argmax", "signed_top_fuel", "signed_fuel"]]
    for y in range(2015, 2026):
        spec += [["sum", f"mw_{y}", f"y{y}"], ["count", f"n_{y}", f"y{y}"]]
    spec += [["ratio", "mw_2025_on_2020", "mw_2025", "mw_2020"]]
    f = answer("q470", "How much capacity signed agreements to connect to the grid in the newest year held, against five years before?", "", spec, rows, [T9, T10],
               "Berkeley Lab's Queued Up, 2026 edition: requests of every status (active, operating, withdrawn, suspended) whose interconnection agreement is dated, by the year "
               "of the date, 2015 to 2025; 4,833 of 38,201 requests give a date, so the counts are a floor. And the ERW's table of signed requests not yet operating (2,522): their "
               "capacity and the largest fuel.")
    assert 2.4 <= f["mw_2025_on_2020"] < 2.6
    A["q470"]["sentence"] = (f"About two and a half times as much: requests whose agreement to connect was dated in 2025 came to {f['mw_2025'] / 1e3:,.0f} GW ({f['n_2025']:.0f} requests), against "
                             f"{f['mw_2020'] / 1e3:,.0f} GW in 2020, where a date is given. Signed but not yet running: {f['signed_mw'] / 1e3:,.0f} GW, {f['signed_top_fuel']} the most.")

    # ---------------- q471: the utilities' own forecasts
    T11 = "ferc714_planning_area_forecasts"
    fp = read(T11, usecols=["entity", "variable", "ts_utc", "value", "vintage"])
    fp = fp[(fp.variable == "summer_peak_forecast_mw") & fp.vintage.str[:10].isin(["2026-06-01", "2021-06-01"]) & fp.value.notna()]
    rows = []; spec = []; g71 = {}
    for v, a, b in (("2026", "2026", "2030"), ("2021", "2021", "2025")):
        x = fp[fp.vintage.str[:4] == v]
        ok = set(x[x.ts_utc.str[:4] == a].entity) & set(x[x.ts_utc.str[:4] == b].entity)
        for r in x[x.entity.isin(ok) & x.ts_utc.str[:4].isin([a, b])].itertuples():
            k = "first" if r.ts_utc[:4] == a else "fifth"
            rows.append(row(T11, r.entity, r.variable, r.ts_utc, r.value, f"{k}_{v}", f"filed {r.vintage[:10]}, forecast for {r.ts_utc[:4]}"))
        spec += [["count", f"areas_{v}", f"first_{v}"], ["sum", f"first_{v}", f"first_{v}"], ["sum", f"fifth_{v}", f"fifth_{v}"], ["pct", f"growth_{v}", f"fifth_{v}", f"first_{v}"]]
        xa = x[x.entity.isin(ok)]
        wa = xa[xa.ts_utc.str[:4].isin([a, b])].assign(yr=xa.ts_utc.str[:4]).pivot(index="entity", columns="yr", values="value")
        g71[f"median_area_growth_{v}"] = float(((wa[b] / wa[a]) * 100 - 100)[wa[a] > 0].median())
        b3 = wa.loc[[e for e in ("ferc714:58", "ferc714:119", "ferc714:203") if e in wa.index]]
        g71[f"big3_rise_{v}"] = float((b3[b] - b3[a]).sum()); g71[f"big3_n_{v}"] = len(b3)
    f = answer("q471", "How much do the utilities themselves forecast their summer peak to grow by 2030?", "", spec, rows, [T11],
               "FERC Form 714, Part 3, Schedule 2, as PUDL publishes it: each planning area's own ten-year forecast of its summer peak (MW). The newest filing (due 1 June 2026, report "
               "year 2025): the areas that forecast both 2026 and 2030; the filing five years before (due 1 June 2021): those that forecast both 2021 and 2025. Each area's own peak is "
               "summed: areas peak at different hours, so the sum is not the country's peak.")
    assert f["growth_2026"] > 3 * f["growth_2021"]
    g = A["q471"]["figures"]; g.update(g71); rows71 = []
    # added after round Y24: the areas that forecast both years in both filings; and those without ERCOT, PJM and MISO
    BO = None
    W = {}
    for v, a, b in (("2026", "2026", "2030"), ("2021", "2021", "2025")):
        x = fp[fp.vintage.str[:4] == v]
        W[v] = x[x.ts_utc.str[:4].isin([a, b])].assign(yr=x.ts_utc.str[:4]).pivot_table(index="entity", columns="yr", values="value", aggfunc="first")[[a, b]].dropna()
        BO = set(W[v].index) if BO is None else BO & set(W[v].index)
    g["areas_both"] = len(BO)
    for v, a, b in (("2026", "2026", "2030"), ("2021", "2021", "2025")):
        w = W[v].loc[sorted(BO)]
        g[f"both_growth_{v}"] = float(w[b].sum() / w[a].sum() * 100 - 100)
        w3 = w.drop([e for e in ("ferc714:58", "ferc714:119", "ferc714:203") if e in w.index])
        g[f"both_ex3_growth_{v}"] = float(w3[b].sum() / w3[a].sum() * 100 - 100)
        xb = fp[(fp.vintage.str[:4] == v) & fp.entity.isin(BO)]
        for k_ in range(5):
            yy = str(int(a) + k_); xy = xb[xb.ts_utc.str[:4] == yy]
            g[f"both_sum_{v}_{k_ + 1}"] = float(xy.value.sum()); g[f"both_n_{v}_{k_ + 1}"] = int(len(xy))
            for r in xy.itertuples():
                rows71.append(row(T11, r.entity, r.variable, r.ts_utc, r.value, f"bo{v}_{k_ + 1}", f"filed {r.vintage[:10]}, forecast for {yy}, an area in both filings"))
    g["big3_share_2026"] = g["big3_rise_2026"] / (f["fifth_2026"] - f["first_2026"]) * 100
    rows.extend(rows71)  # the chart's rows, written to q471.csv with the rest (no figure of the spec reads them)
    A["q471"]["sentence"] = (f"Much more than five years ago: in their 2025 filings, {f['areas_2026']:.0f} planning areas forecast their summer peaks to grow {f['growth_2026']:.0f}% from 2026 to 2030 "
                             f"(summed, {f['first_2026'] / 1e3:,.0f} GW to {f['fifth_2026'] / 1e3:,.0f} GW); in their 2020 filings, {f['areas_2021']:.0f} areas forecast {f['growth_2021']:.1f}% from 2021 to 2025. "
                             f"ERCOT, PJM and MISO make {g['big3_share_2026']:.0f}% of the new rise; the median area forecasts {g['median_area_growth_2026']:.1f}%, against {g['median_area_growth_2021']:.1f}%.")

    # ---------------- q472: the hosting firms' revenue
    T12 = "census_qss_utilities_hosting_quarterly"
    qs = read(T12, usecols=["entity", "variable", "ts_utc", "value", "node"])
    qs = qs[(qs.variable == "total_revenue") & qs.ts_utc.str[:10].isin(["2024-10-01", "2019-10-01", "2014-10-01"]) & qs.entity.isin(["census_qss:518", "census_qss:2211"])]
    rows = []; spec = []
    for r in qs.itertuples():
        k = f"rev_{r.entity.split(':')[1]}_{r.ts_utc[:4]}"
        rows.append(row(T12, r.entity, r.variable, r.ts_utc, r.value, k, r.node)); spec.append(["val", k, k])
    spec += [["pct", "hosting_change_5y", "rev_518_2024", "rev_518_2019"], ["ratio", "hosting_on_2014", "rev_518_2024", "rev_518_2014"], ["share", "hosting_of_electric", "rev_518_2024", "rev_2211_2024"]]
    f = answer("q472", "How much do the firms that host data and computers take in a quarter now, against five years ago?", "", spec, rows, [T12],
               "The Census Bureau's Quarterly Services Survey, 2024 benchmark: total revenue (USD, not seasonally adjusted) of data processing, hosting and related services "
               "(NAICS 518) and of electric power generation, transmission and distribution (2211), the fourth quarter of 2024 (the newest held), 2019 and 2014. Quarters after 2024 "
               "are not held. Revenue of the firms, not their electricity use.")
    A["q472"]["sentence"] = (f"Data processing and hosting firms took in ${f['rev_518_2024'] / 1e9:.1f} billion in the last quarter of 2024, against ${f['rev_518_2019'] / 1e9:.1f} "
                             f"billion five years before ({f['hosting_change_5y']:+.0f}%) and ${f['rev_518_2014'] / 1e9:.1f} billion in 2014; the electric utilities took in ${f['rev_2211_2024'] / 1e9:.1f} billion.")

    # ---------------- q473: the utilities' building
    T13 = "equity_universe"; T13b = "equity_fundamentals_quarterly"
    eu = read(T13, usecols=["entity_id", "name", "sic"])
    U = set(eu[s_(eu.sic).isin(["4911", "4931"])].entity_id)
    nm_ = dict(zip(eu.entity_id, eu.name))
    eq = read(T13b, usecols=["entity", "variable", "ts_utc", "value", "vintage"])
    eq = eq[eq.entity.isin(U) & (eq.variable == "capex_12m_usd") & eq.ts_utc.str[:10].isin(["2025-12-31", "2020-12-31"]) & eq.value.notna()]
    eq = eq.sort_values("vintage").groupby(["entity", eq.ts_utc.str[:4]]).tail(1)
    both = set(eq[eq.ts_utc.str[:4] == "2025"].entity) & set(eq[eq.ts_utc.str[:4] == "2020"].entity)
    rows = [row(T13, e, "sic", "", 0, "universe", nm_[e]) for e in sorted(U)]
    for r in eq[eq.entity.isin(both)].itertuples():
        rows.append(row(T13b, r.entity, r.variable, r.ts_utc, r.value, f"c{r.ts_utc[:4]}", f"{nm_[r.entity]}, filed {r.vintage[:10]}"))
    spec = [["count", "companies_universe", "universe"], ["count", "companies_both", "c2025"], ["sum", "capex_2025", "c2025"], ["sum", "capex_2020", "c2020"],
            ["pct", "capex_change", "capex_2025", "capex_2020"], ["max", "capex_top_2025", "c2025"], ["argmax", "capex_top_2025_label", "c2025"]]
    f = answer("q473", "How much do the largest listed utilities spend on building in a year now, against five years ago?", "", spec, rows, [T13, T13b],
               "SEC EDGAR, the ERW's universe of exchange-listed energy companies: those with SIC 4911 (electric services) or 4931 (electric and other services combined), their capital "
               "spending (payments to acquire property, plant and equipment) for the year to 31 December 2025 and 2020, the latest filing of each; only the companies that report both "
               "years. SIC 4911 holds independent producers beside regulated utilities; a company whose year ends on another day is left out.")
    g = A["q473"]["figures"]
    g["top5_2025"] = float(eq[eq.entity.isin(both) & (eq.ts_utc.str[:4] == "2025")].value.nlargest(5).sum())
    g["entergy_2020"] = float(eq[(eq.entity == "sec:0000065984") & (eq.ts_utc.str[:4] == "2020")].value.iloc[0])
    A["q473"]["careful"] = A["q473"]["careful"] + (f" Checked before round Y24: Entergy's 2020 figure in its latest filing (${g['entergy_2020'] / 1e9:.2f} billion) is tagged as payments to "
                                                     "acquire productive assets, not property, plant and equipment, so the latest filing of each year can mix two concepts; the sum is not fit to post.")
    A["q473"]["sentence"] = (f"The {f['companies_both']:.0f} listed electric companies that report both years spent ${f['capex_2025'] / 1e9:.0f} billion on plant and equipment in 2025, "
                             f"against ${f['capex_2020'] / 1e9:.0f} billion in 2020 ({f['capex_change']:+.0f}%); the five largest ${g['top5_2025'] / 1e9:.0f} billion.")

    # ---------------- q474: new gas pipelines
    T14 = "eia_gas_pipeline_projects"
    gp = read(T14, usecols=["event_id", "event_date", "status", "x_project_name", "x_capacity_mmcfd", "x_miles"])
    gp = gp[(gp.status == "completed") & gp.event_date.astype(str).str[:4].isin(["2023", "2024", "2025", "2026"])]
    rows = []; spec = []
    for r in gp.itertuples():
        y = str(r.event_date)[:4]
        cap = pd.to_numeric(r.x_capacity_mmcfd, errors="coerce"); mi = pd.to_numeric(r.x_miles, errors="coerce")
        rows.append(row(T14, r.event_id, "x_capacity_mmcfd", r.event_date, 0.0 if pd.isna(cap) else cap, f"cap{y}", r.x_project_name))
        rows.append(row(T14, r.event_id, "x_miles", r.event_date, 0.0 if pd.isna(mi) else mi, f"mi{y}", r.x_project_name))
    for y in ("2023", "2024", "2025", "2026"):
        spec += [["count", f"n_{y}", f"cap{y}"], ["sum", f"mmcfd_{y}", f"cap{y}"], ["sum", f"miles_{y}", f"mi{y}"]]
    spec += [["pct", "mmcfd_2025_on_2024", "mmcfd_2025", "mmcfd_2024"]]
    f = answer("q474", "How much new gas pipeline capacity came into service this year, against last year?", "", spec, rows, [T14],
               "EIA's natural gas pipeline projects tracker (August 2026): projects marked completed, by the year of their completion date (else their year in service), 2023 to 2026: "
               "count, capacity (million cubic feet a day, where given) and miles (where given). 2026 is to the tracker's August and is not set against a whole year. Capacity of "
               "expansions and new lines alike: a project's capacity is not all new pipe.")
    A["q474"]["sentence"] = (f"2026 is not yet whole in the tracker. In 2025, {f['n_2025']:.0f} completed projects added {f['mmcfd_2025'] / 1e3:.1f} billion cubic feet a day, against {f['n_2024']:.0f} "
                             f"projects and {f['mmcfd_2024'] / 1e3:.1f} billion in 2024 ({f['mmcfd_2025_on_2024']:+.0f}%); by August 2026, {f['n_2026']:.0f} projects and {f['mmcfd_2026'] / 1e3:.1f} billion.")

    # ================= DX. Cleaner, or not
    # ---------------- q475: transport or power
    T15 = "epa_ghg_inventory_annual"
    gh = read(T15, usecols=["entity", "variable", "ts_utc", "value"])
    gh = gh[(gh.variable == "direct:total") & gh.ts_utc.str[:4].isin(["2005", "2022"])]
    rows = []; spec = []
    for r in gh.itertuples():
        k = f"{r.entity.split(':')[1]}_{r.ts_utc[:4]}"
        rows.append(row(T15, r.entity, r.variable, r.ts_utc, r.value, k, r.entity)); spec.append(["val", k, k])
        if r.entity != "epa_ghgi:u_s_territories":
            rows.append(row(T15, r.entity, r.variable, r.ts_utc, r.value, f"all_{r.ts_utc[:4]}", r.entity.split(":")[1]))
    spec += [["argmax", "largest_2022", "all_2022"], ["argmax", "largest_2005", "all_2005"],
             ["pct", "power_change", "electric_power_industry_2022", "electric_power_industry_2005"], ["pct", "transport_change", "transportation_2022", "transportation_2005"]]
    f = answer("q475", "Which part of the economy puts out the most greenhouse gas now, transport or power, against 2005?", "", spec, rows, [T15],
               "EPA's Inventory of U.S. Greenhouse Gas Emissions and Sinks, 1990 to 2022 (April 2024), Table 2-10: direct emissions by economic sector (tCO2e), 2005 and 2022 (the "
               "newest held). Direct: power's emissions stay with power, not with the homes and firms that use the electricity. 2023 to 2026 are not held.")
    assert f["largest_2022"] == "transportation" and f["largest_2005"] == "electric_power_industry", (f["largest_2022"], f["largest_2005"])
    A["q475"]["sentence"] = (f"Transport: in 2022 it put out {f['transportation_2022'] / 1e9:.2f} billion tons of greenhouse gas, against {f['electric_power_industry_2022'] / 1e9:.2f} billion from power "
                             f"plants. In 2005 power was the largest ({f['electric_power_industry_2005'] / 1e9:.2f} billion against {f['transportation_2005'] / 1e9:.2f}); power has since fallen "
                             f"{-f['power_change']:.0f}%, transport {-f['transport_change']:.0f}%.")

    # ---------------- q476: the states' energy CO2
    T16 = "eia_co2_state_annual"
    cs = read(T16, usecols=["entity", "variable", "ts_utc", "value", "geo"])
    p_ = cs.entity.str.split(":")
    cs = cs[(p_.str[2] == "TT") & (p_.str[3] == "TO") & (p_.str[1] != "US") & cs.ts_utc.str[:4].isin(["2005", "2022"])].assign(st=lambda x: x.entity.str.split(":").str[1])
    wide = cs.assign(yr=cs.ts_utc.str[:4]).pivot(index="st", columns="yr", values="value").dropna()
    ch = (wide["2022"] / wide["2005"] - 1) * 100
    rows = []
    for st_, v in ch.items():
        rows.append(row(T16, f"eia_co2:{st_}:TT:TO", "co2 change 2005 to 2022 (pct)", "", v, "ch", st_))
    for r in cs[cs.st.isin(wide.index)].itertuples():
        rows.append(row(T16, r.entity, "co2", r.ts_utc, r.value, f"y{r.ts_utc[:4]}", r.st))
    spec = [["count", "states", "ch"], ["min", "most_cut_pct", "ch"], ["argmin", "most_cut_state", "ch"], ["max", "most_rise_pct", "ch"], ["argmax", "most_rise_state", "ch"],
            ["sum", "all_2005", "y2005"], ["sum", "all_2022", "y2022"], ["pct", "all_change", "all_2022", "all_2005"]]
    f = answer("q476", "Which state cut its CO2 from energy the most since 2005, and did any rise?", "", spec, rows, [T16],
               "EIA's state energy-related CO2 emissions (tCO2), all sectors and all fuels, the 50 states and DC, 2005 and 2022 (the newest held). Emissions where the fuel is burned: "
               "a state that imports its power has its power plants' CO2 counted where they stand.")
    g = A["q476"]["figures"]
    g["rose"] = int((ch > 0).sum()); g["median_pct"] = float(ch.median())
    rose = sorted(ch[ch > 0].index)
    A["q476"]["sentence"] = (f"{f['most_cut_state']} cut most: {-f['most_cut_pct']:.0f}% from 2005 to 2022. {g['rose']} of the {f['states']:.0f} rose ({', '.join(rose)}), {f['most_rise_state']} most "
                             f"({f['most_rise_pct']:+.0f}%); the median state {g['median_pct']:+.0f}%, all together {f['all_change']:+.0f}%.")

    # ---------------- q477: the cleanest and dirtiest parts of the grid
    T17 = "egrid_subregions_annual"
    eg = read(T17, usecols=["entity", "variable", "ts_utc", "value", "node"])
    rows = []
    for r in eg[eg.variable.isin(["co2_rate", "co2_emissions", "net_generation"])].itertuples():
        rows.append(row(T17, r.entity, r.variable, r.ts_utc, r.value, r.variable, f"{r.node} ({r.entity.split(':')[1]})"))
    spec = [["max", "rate_max", "co2_rate"], ["argmax", "rate_max_label", "co2_rate"], ["min", "rate_min", "co2_rate"], ["argmin", "rate_min_label", "co2_rate"],
            ["count", "subregions", "co2_rate"], ["sum", "co2_all", "co2_emissions"], ["sum", "gen_all", "net_generation"], ["ratio", "rate_all_t_mwh", "co2_all", "gen_all"],
            ["scale", "rate_all_kg_mwh", "rate_all_t_mwh", 1000], ["ratio", "max_on_min", "rate_max", "rate_min"]]
    f = answer("q477", "Which part of the country's grid gives off the most CO2 for each kilowatt-hour, and which the least?", "", spec, rows, [T17],
               "EPA's eGRID2023 (the newest held), its 27 subregions: the CO2 output emission rate (kg a MWh of net generation, the plants of the subregion), the most and the least; "
               "and all subregions' CO2 over their generation. A rate of the plants in a subregion, not of the power used there (trade between subregions is not counted).")
    g = A["q477"]["figures"]
    ml = eg[(eg.variable == "co2_rate") & ~eg.entity.isin(["egrid:AKGD", "egrid:AKMS", "egrid:HIMS", "egrid:HIOA", "egrid:PRMS"])]
    mx = ml.loc[ml.value.idxmax()]; g["rate_max_lower48"] = float(mx.value); g["rate_max_lower48_label"] = f"{mx.node} ({mx.entity.split(':')[1]})"
    A["q477"]["sentence"] = (f"In 2023, {f['rate_max_label']} gave off {f['rate_max']:.0f} g of CO2 for each kWh its plants made, the most of {f['subregions']:.0f} subregions, and "
                             f"{f['rate_min_label']} {f['rate_min']:.0f} g, the least: {f['max_on_min']:.1f} times less. In the Lower 48 the most was {g['rate_max_lower48_label']}, {g['rate_max_lower48']:.0f} g; "
                             f"the country's plants together {f['rate_all_kg_mwh']:.0f} g.")

    # ================= DY. Machines
    # ---------------- q478: panels that follow the sun
    T18 = "eia860_solar_generators"
    so = read(T18, usecols=["entity_id", "name", "status", "capacity_mw", "x_operating_year", "x_single_axis_tracking", "x_dual_axis_tracking"])
    so = so.assign(oy=s_(so.x_operating_year))
    so = so[(so.status == "operating") & so.oy.isin(["2015", "2020", "2025"]) & so.capacity_mw.notna()]
    rows = []
    for r in so.itertuples():
        rows.append(row(T18, r.entity_id, "capacity_mw", "", r.capacity_mw, f"all_{r.oy}", r.name))
        if r.x_single_axis_tracking == "Y" or r.x_dual_axis_tracking == "Y":
            rows.append(row(T18, r.entity_id, "capacity_mw", "", r.capacity_mw, f"track_{r.oy}", r.name))
    spec = []
    for y in ("2015", "2020", "2025"):
        spec += [["sum", f"mw_all_{y}", f"all_{y}"], ["sum", f"mw_track_{y}", f"track_{y}"], ["share", f"track_share_{y}", f"mw_track_{y}", f"mw_all_{y}"]]
    f = answer("q478", "How much of the country's new solar follows the sun across the sky, against ten years ago?", "", spec, rows, [T18],
               "EIA-860, data year 2025, the solar schedule: generators operating at the end of 2025, by the year they began operating (2015, 2020, 2025), their nameplate MW (AC), "
               "and the MW that report single-axis or dual-axis tracking. Generators that began in 2015 and have since retired are not in the operating sheet. Utility-scale only (1 MW and up).")
    assert f["track_share_2025"] >= 85
    A["q478"]["sentence"] = (f"Nearly all of it: {f['track_share_2025']:.0f}% of the solar capacity that began operating in 2025 tracks the sun, against {f['track_share_2015']:.0f}% of 2015's "
                             f"and {f['track_share_2020']:.0f}% of 2020's.")

    # ---------------- q479: new wind farms against old
    T19 = "lbnl_wind_capacity_factors"
    wc = read(T19, usecols=["entity", "variable", "ts_utc", "value", "x_cod", "x_repower"])
    wc = wc[wc.x_repower.isna()].assign(y=s_(wc.x_cod).str[:4].astype(int))
    rows = []
    for r in wc.itertuples():
        gname = "new" if 2020 <= r.y <= 2024 else "mid" if 2010 <= r.y <= 2014 else "old" if r.y < 2006 else None
        if gname:
            rows.append(row(T19, r.entity, r.variable, r.ts_utc, r.value, gname, f"built {r.x_cod}"))
    spec = [["count", "plants_new", "new"], ["count", "plants_mid", "mid"], ["count", "plants_old", "old"]]
    f = answer("q479", "Do new wind farms run harder than old ones?", "", spec, rows, [T19],
               "Berkeley Lab's Land-Based Wind data update, 2026 edition: each plant's capacity factor in calendar year 2025 (its output over what it would make at full power all "
               "year), by commercial operation year; the 123 repowered plants are left out. The median of the plants built 2020 to 2024, 2010 to 2014, and 1998 to 2005. Where a plant "
               "stands and how much it is curtailed differ too: the age alone is not the cause.")
    g = A["q479"]["figures"]
    for gname in ("new", "mid", "old"):
        g[f"median_{gname}"] = float(statistics.median([x["value"] for x in rows if x["role"] == gname]))
    assert g["median_new"] > g["median_mid"] > g["median_old"]
    A["q479"]["sentence"] = (f"Yes: in 2025 the median wind farm built from 2020 to 2024 ran at {g['median_new'] * 100:.0f}% of its full power over the year, against {g['median_mid'] * 100:.0f}% "
                             f"for those built 2010 to 2014 and {g['median_old'] * 100:.0f}% for those built before 2006.")

    # ---------------- q480: the neighbours that trade most
    T20 = "interchange_pair_monthly"
    ip = read(T20, usecols=["entity", "variable", "ts_utc", "value", "x_level", "x_a", "x_b", "x_basis", "x_a_report_mwh", "x_b_report_mwh", "x_gap_mwh"])
    ip = ip[(ip.x_level == "ba") & ip.ts_utc.str[:4].isin(["2025", "2026"]) & (ip.ts_utc.str[5:7] != "12") & ip.value.notna()]
    bad = (ip.x_basis == "mean") & (pd.to_numeric(ip.x_gap_mwh).abs() > 0.1 * pd.concat([pd.to_numeric(ip.x_a_report_mwh).abs(), pd.to_numeric(ip.x_b_report_mwh).abs()], axis=1).max(axis=1))
    g80 = {"left_out_2026": int((bad & (ip.ts_utc.str[:4] == "2026")).sum()), "left_out_2025": int((bad & (ip.ts_utc.str[:4] == "2025")).sum())}
    ip = ip[~bad]
    ip = ip.assign(fr=ip.x_a.where(ip.value > 0, ip.x_b), to=ip.x_b.where(ip.value > 0, ip.x_a), y=ip.ts_utc.str[:4], mwh=ip.value.abs())
    ip = ip[ip.value != 0]
    tot = ip.groupby(["fr", "to", "y"]).mwh.sum()
    t26 = tot.xs("2026", level="y")
    top = t26.idxmax()
    rows = []
    for r in ip[((ip.fr == top[0]) & (ip.to == top[1])) | ((ip.fr == top[1]) & (ip.to == top[0]))].itertuples():
        k = ("top" if (r.fr, r.to) == top else "back") + f"_{r.y}"
        rows.append(row(T20, r.entity, r.variable, r.ts_utc, r.mwh, k, f"{r.fr} to {r.to}, {r.ts_utc[:7]}"))
    spec = [["sum", "top_mwh_2026", "top_2026"], ["sum", "top_mwh_2025", "top_2025"], ["pct", "top_change", "top_mwh_2026", "top_mwh_2025"]]
    if any(x["role"] == "back_2026" for x in rows):
        spec.append(["sum", "back_mwh_2026", "back_2026"])
    f = answer("q480", "Which two neighbouring grids sent each other the most power this year?", "", spec, rows, [T20],
               "The ERW's derived table of EIA-930 interchange between pairs of balancing authorities, by Eastern month (MWh, the mean of the two sides' reports where both report): "
               "January to November of 2025 and 2026 (December 2026 is not whole); for each pair and direction, the sum of the months that ran that way. A month whose two reports "
               "differ by more than a tenth of the larger is left out and counted (one side of FPL and SEC reported 430 million MWh in May 2026). Monthly sums net the hours within a month.")
    g = A["q480"]["figures"]; g.update(g80)
    g.setdefault("back_mwh_2026", 0.0)
    g["pairs_2026"] = len({tuple(sorted(k[:2])) for k in tot.index if k[2] == "2026"})
    g["top_from"], g["top_to"] = top
    second = t26.drop(top).max(); g["second_mwh_2026"] = float(second); g["second_pair"] = " to ".join(t26.drop(top).idxmax())
    A["q480"]["sentence"] = (f"{top[0]} to {top[1]}: {f['top_mwh_2026'] / 1e6:.1f} billion kWh from January to November 2026, the most of {g['pairs_2026']} pairs, against "
                             f"{f['top_mwh_2025'] / 1e6:.1f} billion in the same months of 2025; next, {g['second_pair']} with {second / 1e6:.1f} billion.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_z.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersZ.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
