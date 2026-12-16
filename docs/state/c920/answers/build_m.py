"""Chain 920, Part M, route 1: answer the twenty questions of questions_m.md (q201 to q220) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q201.csv to q220.csv,
their .py and .do files, and answersM.json beside this file. Reads warehouse/output read-only; every table read
has the verdict public in docs/licenses.md ("Public now").
Usage: python build_m.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(201, 221)]
ET = "America/New_York"
STATES = ['AK', 'AL', 'AR', 'AZ', 'CA', 'CO', 'CT', 'DC', 'DE', 'FL', 'GA', 'HI', 'IA', 'ID', 'IL', 'IN', 'KS', 'KY', 'LA', 'MA', 'MD', 'ME', 'MI', 'MN', 'MO', 'MS',
          'MT', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA', 'VT', 'WA', 'WI', 'WV', 'WY']


def row(table, entity, variable, ts, value, role, label=""):
    return {"table": table, "entity": entity, "variable": variable, "ts_utc": ts, "value": float(value), "role": role, "label": str(label)}


def tg_day(y):
    """The fourth Thursday of November of year y (Thanksgiving)."""
    import datetime as _dt
    d = _dt.date(y, 11, 1)
    d += _dt.timedelta(days=(3 - d.weekday()) % 7)
    return d + _dt.timedelta(days=21)


def spearman(a, b):
    """Spearman's rank correlation of two equal lists, ties given their mean rank."""
    def rk(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
                j += 1
            for k in range(i, j + 1):
                r[o[k]] = (i + j) / 2 + 1
            i = j + 1
        return r
    ra, rb = rk(a), rk(b); n = len(a); ma, mb = sum(ra) / n, sum(rb) / n
    cov = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    return cov / (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5


def main():
    import datetime as _dt
    CT, ET = "America/Chicago", "America/New_York"

    # ================= AR. At home, and the holidays
    T1 = "eia_retail_sales_monthly"
    rs = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    p_ = rs.entity.str.split(":", expand=True)
    rs = rs.assign(kind=p_[1], st=p_[2], sec=p_[3], m=rs.ts_utc.str[:7])
    sal = rs[rs.kind == "retail_sales"]
    lm = int(sal[(sal.st == "US") & (sal.m.str[:4] == "2026")].m.max()[5:7])

    # ---------------- q201: December against November, homes
    us = sal[(sal.st == "US") & (sal.sec == "RES")].set_index("m")
    rows = []; spec = []; yrs = []
    for y in range(2001, 2026):
        n_, d_ = f"{y}-11", f"{y}-12"
        if n_ in us.index and d_ in us.index:
            yrs.append(y)
            for m_, role in ((n_, f"n{y}"), (d_, f"d{y}")):
                r = us.loc[m_]; rows.append(row(T1, r.entity, "retail_sales", r.ts_utc, r.value, role, m_))
            spec += [["val", f"nov_{y}", f"n{y}"], ["val", f"dec_{y}", f"d{y}"], ["pct", f"pct_{y}", f"dec_{y}", f"nov_{y}"],
                     ["scale", f"novd_{y}", f"nov_{y}", 1 / 30], ["scale", f"decd_{y}", f"dec_{y}", 1 / 31], ["pct", f"pctd_{y}", f"decd_{y}", f"novd_{y}"]]
    f = answer("q201", "Do American homes use more electricity in December than in November, when the lights go up?", "", spec, rows, [T1],
               f"EIA-861M retail sales of electricity to the residential sector, US, MWh, November and December of each year held ({yrs[0]} to {yrs[-1]}; December 2026 is not yet reported). "
               "The month's total and the total over its days (November 30, December 31). The table cannot single out lights: December also brings colder days, longer nights and more days at home.")
    up = [y for y in yrs if f[f"pct_{y}"] > 0]; upd = [y for y in yrs if f[f"pctd_{y}"] > 0]
    A["q201"]["figures"].update({"years_held": len(yrs), "first_year": yrs[0], "last_year": yrs[-1], "n_dec_more": len(up), "n_dec_more_per_day": len(upd),
                                 "mean_pct": sum(f[f"pct_{y}"] for y in yrs) / len(yrs), "min_pct": min(f[f"pct_{y}"] for y in yrs), "min_pct_year": min(yrs, key=lambda y: f[f"pct_{y}"]),
                                 "max_pct": max(f[f"pct_{y}"] for y in yrs), "max_pct_year": max(yrs, key=lambda y: f[f"pct_{y}"])})
    g = A["q201"]["figures"]; ly = yrs[-1]
    A["q201"]["sentence"] = (f"Yes, in {g['n_dec_more']} of the {len(yrs)} years held ({yrs[0]} to {ly}): in {ly} homes bought {f[f'dec_{ly}'] / 1e6:,.1f} million MWh in December against {f[f'nov_{ly}'] / 1e6:,.1f} million in November ({f[f'pct_{ly}']:+.0f}%; "
                             f"{f[f'pctd_{ly}']:+.0f}% a day). Over all the years December was on average {g['mean_pct']:.0f}% above November, from {g['min_pct']:+.0f}% ({g['min_pct_year']}) to {g['max_pct']:+.0f}% ({g['max_pct_year']}). "
                             "The table cannot say how much of that is lights rather than heat and longer nights.")

    # ---------------- q202: Thanksgiving in Texas against the Thursdays around it
    T2 = "ercot_hub_prices_daily"
    eh = read(T2, usecols=["entity", "variable", "ts_utc", "value"])
    eh = eh[(eh.entity == "ercot:HB_BUSAVG") & eh.variable.isin(["rt_mean", "da_mean"])].assign(d=lambda x: x.ts_utc.str[:10])
    xr = eh[eh.variable == "rt_mean"].drop_duplicates("d").set_index("d"); xd = eh[eh.variable == "da_mean"].drop_duplicates("d").set_index("d")
    rows = []; spec = []; ys = []
    for y in range(2015, 2027):
        t = tg_day(y); around = [t + _dt.timedelta(days=7 * k) for k in (-2, -1, 1, 2)]
        if str(t) in xr.index and all(str(a) in xr.index for a in around):
            ys.append(y)
            r = xr.loc[str(t)]; rows.append(row(T2, "ercot:HB_BUSAVG", "rt_mean", r.ts_utc, r.value, f"t{y}", str(t)))
            for a in around:
                r = xr.loc[str(a)]; rows.append(row(T2, "ercot:HB_BUSAVG", "rt_mean", r.ts_utc, r.value, f"a{y}", str(a)))
            spec += [["val", f"t_{y}", f"t{y}"], ["mean", f"a_{y}", f"a{y}"], ["pct", f"pct_{y}", f"t_{y}", f"a_{y}"]]
    t = tg_day(2026); five = [t + _dt.timedelta(days=7 * k) for k in (-2, -1, 0, 1, 2)]
    for a in five:
        r = xr.loc[str(a)]; rows.append(row(T2, "ercot:HB_BUSAVG", "rt_mean", r.ts_utc, r.value, "th26", str(a)))
        r = xd.loc[str(a)]; rows.append(row(T2, "ercot:HB_BUSAVG", "da_mean", r.ts_utc, r.value, "tda" if a == t else "ada", str(a)))
    spec += [["argmin", "cheapest_thursday_2026", "th26"], ["argmax", "dearest_thursday_2026", "th26"], ["val", "da_t_2026", "tda"], ["mean", "da_a_2026", "ada"], ["pct", "da_pct_2026", "da_t_2026", "da_a_2026"]]
    f = answer("q202", "In Texas, was wholesale power on Thanksgiving Day 2026 cheaper than on the Thursdays around it?", "", spec, rows, [T2],
               "ERCOT's bus average hub (HB_BUSAVG), the day's mean real-time price (and, for 2026, day-ahead), USD per MWh, as the warehouse's daily ERCOT hub table gives it: Thanksgiving (the fourth Thursday of November) against the mean of the two Thursdays "
               f"before and the two after, each year held ({ys[0]} to {ys[-1]}). A wholesale price: a home on a plan that follows it pays it plus delivery and fees. One day's price moves with the weather and the wind, not only with the holiday.")
    ch = [y for y in ys if f[f"pct_{y}"] < 0]
    A["q202"]["figures"].update({"years_held": len(ys), "n_cheaper": len(ch), "years_cheaper": ch, "thanksgiving_2026": str(t)})
    g = A["q202"]["figures"]
    A["q202"]["sentence"] = (f"{'Yes' if f['pct_2026'] < 0 else 'No'}: on Thanksgiving, {t:%d %B} 2026, real-time power at ERCOT's hub average cost ${f['t_2026']:.2f} per MWh, against ${f['a_2026']:.2f} on average on the two Thursdays before and the two after ({f['pct_2026']:+.0f}%); "
                             f"the cheapest of the five Thursdays was {f['cheapest_thursday_2026']}. Day-ahead: ${f['da_t_2026']:.2f} against ${f['da_a_2026']:.2f}. "
                             f"Thanksgiving was cheaper than its four Thursdays in {g['n_cheaper']} of the {g['years_held']} years held ({ys[0]} to {ys[-1]}).")

    # ---------------- q203: homes against businesses, share of sales
    rows = []; spec = []; yy = list(range(2001, 2027))
    usa = sal[(sal.st == "US") & sal.sec.isin(["RES", "COM", "IND", "ALL"]) & (sal.m.str[5:7].astype(int) <= lm) & (sal.m.str[:4].astype(int) >= 2001)]
    for r in usa.itertuples():
        rows.append(row(T1, r.entity, "retail_sales", r.ts_utc, r.value, f"{r.sec}{r.m[:4]}", r.m))
    for y in yy:
        spec += [["sum", f"{s_}_{y}", f"{s_}{y}"] for s_ in ("RES", "COM", "IND", "ALL")]
        spec += [["share", f"{s_}_share_{y}", f"{s_}_{y}", f"ALL_{y}"] for s_ in ("RES", "COM", "IND")]
    spec += [["pct", "RES_pct", "RES_2026", "RES_2001"], ["pct", "COM_pct", "COM_2026", "COM_2001"], ["pct", "IND_pct", "IND_2026", "IND_2001"], ["pct", "ALL_pct", "ALL_2026", "ALL_2001"]]
    f = answer("q203", "Do homes or businesses use more of the country's electricity, and has that changed?", "", spec, rows, [T1],
               f"EIA-861M retail sales of electricity, US, MWh, January to {MON[lm - 1]} of each year 2001 to 2026, by sector: residential (homes), commercial (businesses that are not factories, as EIA's sectors divide them), industrial; "
               "the shares are of all retail sales (which also hold transportation, and in early years 'other'). Power made and used on site is not a retail sale.")
    rlead = [y for y in yy if f[f"RES_share_{y}"] > f[f"COM_share_{y}"]]
    A["q203"]["figures"].update({"n_years_res_ahead_of_com": len(rlead), "years_res_ahead": rlead, "months": lm})
    A["q203"]["sentence"] = (f"Homes, narrowly: January to {MON[lm - 1]} 2026 homes bought {f['RES_share_2026']:.1f}% of the country's retail electricity, businesses (the commercial sector) {f['COM_share_2026']:.1f}%, industry {f['IND_share_2026']:.1f}%. "
                             f"In 2001: homes {f['RES_share_2001']:.1f}%, businesses {f['COM_share_2001']:.1f}%, industry {f['IND_share_2001']:.1f}%. Since 2001 homes' use rose {f['RES_pct']:.0f}%, businesses' {f['COM_pct']:.0f}%, industry's {f['IND_pct']:+.0f}%.")

    # ---------------- q204: electricity per person by state, 2025
    T3 = "census_county_population"
    pp = read(T3, usecols=["entity", "variable", "ts_utc", "value", "geo", "x_product"])
    pp = pp[(pp.variable == "population_estimate") & (pp.x_product == "vintage 2025") & (pp.ts_utc == "2025-07-01T00:00:00Z")]
    pp = pp.assign(st=pp.geo.str[3:])
    rows = []; spec = []; have = []
    s25 = sal[(sal.m.str[:4] == "2025") & sal.sec.isin(["ALL", "RES"]) & sal.st.isin(STATES)]
    for s_ in STATES:
        x = s25[s25.st == s_]
        if len(x[x.sec == "ALL"]) != 12 or len(x[x.sec == "RES"]) != 12 or not len(pp[pp.st == s_]):
            continue
        have.append(s_)
        rows += [row(T1, r.entity, "retail_sales", r.ts_utc, r.value, f"{s_}_{r.sec.lower()}", r.m) for r in x.itertuples()]
        rows += [row(T1, r.entity, "retail_sales", r.ts_utc, r.value, f"us_{r.sec.lower()}", f"{s_} {r.m}") for r in x.itertuples()]
        rows += [row(T3, r.entity, "population_estimate", r.ts_utc, r.value, f"{s_}_pop", s_) for r in pp[pp.st == s_].itertuples()]
        rows += [row(T3, r.entity, "population_estimate", r.ts_utc, r.value, "us_pop", s_) for r in pp[pp.st == s_].itertuples()]
        spec += [["sum", f"{s_}_all", f"{s_}_all"], ["sum", f"{s_}_res", f"{s_}_res"], ["sum", f"{s_}_pop", f"{s_}_pop"],
                 ["ratio", f"{s_}_mwh_pp", f"{s_}_all", f"{s_}_pop"], ["ratio", f"{s_}_res_mwh_pp", f"{s_}_res", f"{s_}_pop"]]
    spec += [["sum", "us_all", "us_all"], ["sum", "us_res", "us_res"], ["sum", "us_pop", "us_pop"], ["ratio", "us_mwh_pp", "us_all", "us_pop"], ["ratio", "us_res_mwh_pp", "us_res", "us_pop"]]
    f = answer("q204", "Which state uses the most electricity for each person who lives there, and which the least?", "", spec, rows, [T1, T3],
               "EIA-861M retail sales of electricity in 2025 by state, all sectors and homes alone, MWh; Census Bureau county population estimates (vintage 2025, 1 July 2025) summed to states. "
               "All sectors includes industry and the commercial sector, so a state with heavy industry and few people stands high; homes alone shows the household's use. The US figure is the sum of the states held and DC.")
    od = sorted(have, key=lambda s_: -f[f"{s_}_mwh_pp"]); odr = sorted(have, key=lambda s_: -f[f"{s_}_res_mwh_pp"])
    A["q204"]["figures"].update({"order": od, "order_res": odr, "top": od[0], "bottom": od[-1], "top_res": odr[0], "bottom_res": odr[-1], "ca_rank": od.index("CA") + 1, "ca_rank_res": odr.index("CA") + 1,
                                 "tx_rank": od.index("TX") + 1, "states_held": len(have), "top_over_ca": f[f"{od[0]}_mwh_pp"] / f["CA_mwh_pp"], "top_over_bottom": f[f"{od[0]}_mwh_pp"] / f[f"{od[-1]}_mwh_pp"]})
    g = A["q204"]["figures"]
    A["q204"]["sentence"] = (f"{od[0]} sold {f[f'{od[0]}_mwh_pp']:.1f} MWh of electricity for each resident in 2025, then {od[1]} ({f[f'{od[1]}_mwh_pp']:.1f}) and {od[2]} ({f[f'{od[2]}_mwh_pp']:.1f}); the least, {od[-1]} ({f[f'{od[-1]}_mwh_pp']:.1f}), "
                             f"{od[-2]} ({f[f'{od[-2]}_mwh_pp']:.1f}) and {od[-3]} ({f[f'{od[-3]}_mwh_pp']:.1f}). California ranks {g['ca_rank']} of {len(have)}; the US, {f['us_mwh_pp']:.1f}. "
                             f"Homes alone: {odr[0]} {f[f'{odr[0]}_res_mwh_pp']:.1f} MWh a person, {odr[-1]} {f[f'{odr[-1]}_res_mwh_pp']:.1f}, the US {f['us_res_mwh_pp']:.1f}.")

    # ================= AS. Gas and propane
    T4, T5 = "eia_gas_prices_state_monthly", "eia_gas_consumption_state_monthly"
    gp = read(T4, usecols=["entity", "variable", "ts_utc", "value"])
    gp = gp[gp.entity.str.endswith(":NUS")].assign(m=lambda x: x.ts_utc.str[:7])
    gc = read(T5, usecols=["entity", "variable", "ts_utc", "value"])
    gc = gc[gc.entity.str.endswith(":NUS")].assign(m=lambda x: x.ts_utc.str[:7])
    lmg = int(gp[(gp.entity == "eia_gas_price:PRS:NUS") & (gp.m.str[:4] == "2026")].m.max()[5:7])

    # ---------------- q205: homes' gas price against power plants' and factories'
    PE = {"PRS": "res", "PCS": "com", "PIN": "ind", "PEU": "pow"}
    rows = []; spec = []
    for code, k in PE.items():
        x = gp[(gp.entity == f"eia_gas_price:{code}:NUS") & (gp.m.str[:4].isin(["2025", "2026"]))]
        for r in x.itertuples():
            if r.m[:4] == "2026" and int(r.m[5:7]) <= lmg:
                rows.append(row(T4, r.entity, r.variable, r.ts_utc, r.value, f"{k}26", r.m))
                rows.append(row(T4, r.entity, r.variable, r.ts_utc, r.value, f"{k}_{r.m[5:7]}", r.m))
            if r.m[:4] == "2025":
                rows.append(row(T4, r.entity, r.variable, r.ts_utc, r.value, f"{k}25", r.m))
        spec += [["mean", f"{k}_2026", f"{k}26"], ["mean", f"{k}_2025", f"{k}25"]]
    spec += [["ratio", "res_over_pow_2026", "res_2026", "pow_2026"], ["ratio", "res_over_ind_2026", "res_2026", "ind_2026"], ["ratio", "res_over_pow_2025", "res_2025", "pow_2025"], ["ratio", "res_over_ind_2025", "res_2025", "ind_2025"]]
    for mm in range(1, lmg + 1):
        spec += [["val", f"res_{mm:02d}", f"res_{mm:02d}"], ["val", f"pow_{mm:02d}", f"pow_{mm:02d}"], ["ratio", f"ratio_{mm:02d}", f"res_{mm:02d}", f"pow_{mm:02d}"]]
    f = answer("q205", "How many times more do homes pay for natural gas than power plants do?", "", spec, rows, [T4],
               f"EIA natural gas prices, US, USD per thousand cubic feet, by who buys: homes (residential), businesses (commercial), factories (industrial) and power plants (electric power); the mean of the monthly prices, January to {MON[lmg - 1]} 2026 and all of 2025 "
               "(not weighted by volume: homes buy most of their gas in winter, when their price is lowest). A home's price carries the local pipes, meters and service to the door; a power plant buys in bulk off the main pipeline. "
               "Also, weighted by each sector's monthly consumption (EIA natural gas consumption, MMcf): homes' and power plants' average price over the months; and the city-gate price (PG1), gas delivered to local distribution, the mean of the months and weighted by homes' monthly consumption.")
    rr = [f[f"ratio_{mm:02d}"] for mm in range(1, lmg + 1)]
    vv = {k: gc[gc.entity == f"eia_gas_consumption:{c}:NUS"].drop_duplicates("m").set_index("m") for k, c in (("res", "VRS"), ("pow", "VEU"))}
    pp_ = {k: gp[gp.entity == f"eia_gas_price:{c}:NUS"].drop_duplicates("m").set_index("m") for k, c in (("res", "PRS"), ("pow", "PEU"), ("gate", "PG1"))}
    m26_ = [f"2026-{mm:02d}" for mm in range(1, lmg + 1)]
    for k in ("res", "pow"):
        rows += [row(T5, vv[k].loc[m_].entity, "consumption", vv[k].loc[m_].ts_utc, vv[k].loc[m_].value, f"{k}v_{m_[5:]}", m_) for m_ in m26_]
    rows += [row(T4, pp_["gate"].loc[m_].entity, "price_citygate", pp_["gate"].loc[m_].ts_utc, pp_["gate"].loc[m_].value, "gate26", m_) for m_ in m26_]
    A["q205"]["tables"] = [T4, T5]
    A["q205"]["spec"] = A["q205"]["spec"] + [["mean", "gate_2026", "gate26"]]
    f["gate_2026"] = sum(pp_["gate"].loc[m_].value for m_ in m26_) / len(m26_)
    for k in ("res", "pow"):
        f[f"{k}_w_2026"] = sum(pp_[k].loc[m_].value * vv[k].loc[m_].value for m_ in m26_) / sum(vv[k].loc[m_].value for m_ in m26_)
    f["gate_w_res_2026"] = sum(pp_["gate"].loc[m_].value * vv["res"].loc[m_].value for m_ in m26_) / sum(vv["res"].loc[m_].value for m_ in m26_)
    A["q205"]["figures"].update({"gate_2026": f["gate_2026"], "gate_w_res_2026": f["gate_w_res_2026"], "res_w_2026": f["res_w_2026"], "pow_w_2026": f["pow_w_2026"], "res_over_pow_w_2026": f["res_w_2026"] / f["pow_w_2026"],
                                 "res_jan_vol_share": vv["res"].loc[m26_[0]].value / sum(vv["res"].loc[m_].value for m_ in m26_) * 100,
                                 "res_last_vol_share": vv["res"].loc[m26_[-1]].value / sum(vv["res"].loc[m_].value for m_ in m26_) * 100})
    A["q205"]["figures"].update({"ratio_min_month": min(rr), "ratio_max_month": max(rr), "ratio_min_at": MON[rr.index(min(rr))], "ratio_max_at": MON[rr.index(max(rr))]})
    g = A["q205"]["figures"]
    A["q205"]["sentence"] = (f"About {f['res_over_pow_2026']:.1f} times: January to {MON[lmg - 1]} 2026 homes paid on average ${f['res_2026']:.2f} per thousand cubic feet, power plants ${f['pow_2026']:.2f} and factories ${f['ind_2026']:.2f} "
                             f"({f['res_over_ind_2026']:.1f} times). Month by month homes paid from {g['ratio_min_month']:.1f} times the power plants' price ({g['ratio_min_at']}) to {g['ratio_max_month']:.1f} times ({g['ratio_max_at']}). "
                             f"In 2025: {f['res_over_pow_2025']:.1f} times. Weighted by what each bought each month, January to {MON[lmg - 1]} 2026: homes ${f['res_w_2026']:.2f}, power plants ${f['pow_w_2026']:.2f} "
                             f"({f['res_w_2026'] / f['pow_w_2026']:.1f} times); gas at the city gates, before local delivery, averaged ${f['gate_2026']:.2f}, or ${f['gate_w_res_2026']:.2f} weighted like homes' purchases.")

    # ---------------- q206: where the gas goes
    VE = {"VRS": "res", "VCS": "com", "VIN": "ind", "VEU": "pow", "VC0": "tot"}
    rows = []; spec = []
    for code, k in VE.items():
        x = gc[gc.entity == f"eia_gas_consumption:{code}:NUS"]
        for r in x.itertuples():
            y = r.m[:4]
            if y in ("2001", "2025"):
                rows.append(row(T5, r.entity, r.variable, r.ts_utc, r.value, f"{k}{y[2:]}", r.m))
            if y == "2026" and int(r.m[5:7]) <= lmg:
                rows.append(row(T5, r.entity, r.variable, r.ts_utc, r.value, f"{k}26", r.m))
        spec += [["sum", f"{k}_{yy_}", f"{k}{yy_}"] for yy_ in ("01", "25", "26")]
    for yy_ in ("01", "25", "26"):
        spec += [["share", f"{k}_share_{yy_}", f"{k}_{yy_}", f"tot_{yy_}"] for k in ("res", "com", "ind", "pow")]
    spec += [["ratio", "pow_over_res_25", "pow_25", "res_25"], ["pct", "pow_pct_01_25", "pow_25", "pow_01"], ["pct", "res_pct_01_25", "res_25", "res_01"]]
    f = answer("q206", "Of the natural gas the country burns, how much goes to making electricity, against heating homes?", "", spec, rows, [T5],
               f"EIA natural gas consumption, US, million cubic feet, by sector: homes, businesses, factories (industrial) and power plants (electric power); shares of total consumption, which also holds the gas burned by the gas industry itself "
               f"(wells, processing, pipelines) and by vehicles. All of 2001, all of 2025, and January to {MON[lmg - 1]} 2026 (a winter-heavy part of the year). Homes use gas for cooking and hot water as well as heat.")
    A["q206"]["sentence"] = (f"Power plants took {f['pow_share_25']:.0f}% of the gas the US burned in 2025, homes {f['res_share_25']:.0f}%, factories {f['ind_share_25']:.0f}% and businesses {f['com_share_25']:.0f}%: "
                             f"{f['pow_over_res_25']:.1f} times as much for electricity as for homes. In 2001 power plants took {f['pow_share_01']:.0f}% and homes {f['res_share_01']:.0f}%; power plants' gas has grown {f['pow_pct_01_25']:.0f}% since. "
                             f"January to {MON[lmg - 1]} 2026, with the winter in it: power plants {f['pow_share_26']:.0f}%, homes {f['res_share_26']:.0f}%.")

    # ---------------- q207: propane abroad against propane at home
    T6, T7 = "eia_petroleum_exports_by_destination", "eia_product_supplied_monthly"
    ex = read(T6, usecols=["entity", "variable", "ts_utc", "value"])
    ex = ex[(ex.entity == "eia_petroleum_exports:NUS-Z00:EPLLPA") & (ex.variable == "exports")].assign(m=lambda x: x.ts_utc.str[:7])
    ps = read(T7, usecols=["entity", "variable", "ts_utc", "value"])
    pu = ps[(ps.entity == "eia_product_supplied:M_EPLLPA_VPP_NUS_MBBL") & (ps.variable == "product_supplied")].assign(m=lambda x: x.ts_utc.str[:7])
    lmp = min(int(ex[ex.m.str[:4] == "2026"].m.max()[5:7]), int(pu[pu.m.str[:4] == "2026"].m.max()[5:7]))
    rows = []; spec = []; py = []
    for y in range(2017, 2027):
        a_ = ex[(ex.m.str[:4] == str(y)) & (ex.m.str[5:7].astype(int) <= lmp)]; b_ = pu[(pu.m.str[:4] == str(y)) & (pu.m.str[5:7].astype(int) <= lmp)]
        if len(a_) != lmp or len(b_) != lmp:
            continue
        py.append(y)
        rows += [row(T6, r.entity, "exports", r.ts_utc, r.value, f"x{y}", r.m) for r in a_.itertuples()]
        rows += [row(T7, r.entity, "product_supplied", r.ts_utc, r.value, f"u{y}", r.m) for r in b_.itertuples()]
        spec += [["sum", f"exp_{y}", f"x{y}"], ["sum", f"use_{y}", f"u{y}"], ["ratio", f"ratio_{y}", f"exp_{y}", f"use_{y}"]]
    spec += [["pct", "exp_pct", "exp_2026", "exp_2017"], ["pct", "use_pct", "use_2026", "use_2017"]]
    f = answer("q207", "Does the US send more propane abroad than it burns at home?", "", spec, rows, [T6, T7],
               f"EIA monthly exports of propane and propylene to all countries (destination Z00, the world), and US product supplied (EIA's measure of use at home) of propane and propylene, thousand barrels, January to {MON[lmp - 1]} of each year 2017 to 2026. "
               "Product supplied counts what leaves primary stocks for use: heating, farms, industry and petrochemical plants.")
    more = [y for y in py if f[f"ratio_{y}"] > 1]
    A["q207"]["figures"].update({"years_held": py, "n_exports_more": len(more), "first_year_exports_more": more[0] if more else None, "months": lmp})
    A["q207"]["sentence"] = (f"Yes: January to {MON[lmp - 1]} 2026 the US exported {f['exp_2026'] / 1e3:,.0f} million barrels of propane and propylene and used {f['use_2026'] / 1e3:,.0f} million at home, {f['ratio_2026']:.1f} times as much abroad. "
                             f"In the same months of 2017: {f['exp_2017'] / 1e3:,.0f} million against {f['use_2017'] / 1e3:,.0f} million ({f['ratio_2017']:.1f} times). Exports grew {f['exp_pct']:.0f}% since 2017; use at home " + (f"changed {f['use_pct']:+.1f}%." if abs(f['use_pct']) >= 0.5 else f"was flat ({f['use_pct']:+.1f}%)."))

    # ---------------- q208: dollars homes spent on gas, against electricity
    T8 = "eia_retail_electricity_prices"
    ep = read(T8, usecols=["entity", "variable", "ts_utc", "value"])
    epu = ep[ep.entity == "eia:retail_price:US:RES"].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates("m").set_index("m")
    gpr = gp[gp.entity == "eia_gas_price:PRS:NUS"].drop_duplicates("m").set_index("m"); gvr = gc[gc.entity == "eia_gas_consumption:VRS:NUS"].drop_duplicates("m").set_index("m")
    rows = []; spend = {}; yrs8 = []
    for y in range(2001, 2027):
        ms = [f"{y}-{mm:02d}" for mm in range(1, lmg + 1)]
        if not all(m_ in gpr.index and m_ in gvr.index and m_ in us.index and m_ in epu.index for m_ in ms):
            continue
        yrs8.append(y); gd = ed = 0.0
        for m_ in ms:
            a_, b_, c_, d_ = gpr.loc[m_], gvr.loc[m_], us.loc[m_], epu.loc[m_]
            rows += [row(T4, a_.entity, a_.variable, a_.ts_utc, a_.value, f"gp{y}", m_), row(T5, b_.entity, b_.variable, b_.ts_utc, b_.value, f"gv{y}", m_),
                     row(T1, c_.entity, "retail_sales", c_.ts_utc, c_.value, f"ev{y}", m_), row(T8, d_.entity, "retail_price", d_.ts_utc, d_.value, f"ep{y}", m_)]
            gd += a_.value * b_.value * 1000; ed += c_.value * d_.value
        spend[y] = (gd, ed)
    spec = [["sum", f"gas_mmcf_{y}", f"gv{y}"] for y in yrs8] + [["sum", f"elec_mwh_{y}", f"ev{y}"] for y in yrs8]
    f = answer("q208", "How many dollars did American homes spend on natural gas this year?", "", spec, rows, [T4, T5, T1, T8],
               f"Each month, January to {MON[lmg - 1]}: EIA's US residential natural gas price (USD per thousand cubic feet) times homes' gas consumption (million cubic feet, times 1,000); "
               "set beside homes' electricity the same way (EIA-861M residential sales, MWh, times EIA's average residential price, USD per MWh). Before inflation; the price is EIA's average, so the products are estimates of the bill, taxes as EIA counts them.")
    g = A["q208"]["figures"]
    for y in yrs8:
        g[f"gas_usd_{y}"] = spend[y][0]; g[f"elec_usd_{y}"] = spend[y][1]
    gy = sorted(yrs8, key=lambda y: -spend[y][0])
    g.update({"gas_rank_2026": gy.index(2026) + 1, "years_held": len(yrs8), "gas_most_year": gy[0], "gas_pct_2025": (spend[2026][0] / spend[2025][0] - 1) * 100,
              "elec_over_gas_2026": spend[2026][1] / spend[2026][0], "gas_price_2026": spend[2026][0] / (g["gas_mmcf_2026"] * 1000),
              "gas_price_2025": spend[2025][0] / (g["gas_mmcf_2025"] * 1000), "vol_pct_2025": (g["gas_mmcf_2026"] / g["gas_mmcf_2025"] - 1) * 100})
    g["price_pct_2025"] = (g["gas_price_2026"] / g["gas_price_2025"] - 1) * 100
    A["q208"]["sentence"] = (f"About ${spend[2026][0] / 1e9:,.0f} billion from January to {MON[lmg - 1]} 2026, {g['gas_pct_2025']:+.0f}% on the same months of 2025, for {abs(g['vol_pct_2025']):.0f}% {'less' if g['vol_pct_2025'] < 0 else 'more'} gas at an average price {g['price_pct_2025']:+.0f}% (${g['gas_price_2026']:.2f} per thousand cubic feet); " + (f"the most of the {len(yrs8)} years held ({yrs8[0]} to 2026)." if gy[0] == 2026 else f"the most of the {len(yrs8)} years held was {gy[0]} (${spend[gy[0]][0] / 1e9:,.0f} billion), and 2026 ranks {g['gas_rank_2026']}.") + f" In the same months homes paid about ${spend[2026][1] / 1e9:,.0f} billion for electricity, {g['elec_over_gas_2026']:.1f} times their gas.")

    # ================= AT. Oil
    # ---------------- q209: WTI against Brent, by year
    T9 = "eia_fuel_spot_prices"
    sp = read(T9, usecols=["entity", "variable", "ts_utc", "value"])
    w_ = sp[sp.entity == "eia:wti_cushing"].assign(d=lambda x: x.ts_utc.str[:10]).drop_duplicates("d").set_index("d")
    b_ = sp[sp.entity == "eia:brent"].assign(d=lambda x: x.ts_utc.str[:10]).drop_duplicates("d").set_index("d")
    both = sorted(set(w_.index) & set(b_.index)); lastd = both[-1]
    rows = []; spec = []; yrs9 = []
    for y in range(1988, 2027):
        ds = [d for d in both if d[:4] == str(y)]
        if not ds:
            continue
        yrs9.append(y)
        for d in ds:
            a = w_.loc[d]; b = b_.loc[d]
            rows += [row(T9, "eia:wti_cushing", a.variable, a.ts_utc, a.value, f"w{y}", d), row(T9, "eia:brent", b.variable, b.ts_utc, b.value, f"b{y}", d)]
        spec += [["mean", f"wti_{y}", f"w{y}"], ["mean", f"brent_{y}", f"b{y}"], ["diff", f"gap_{y}", f"brent_{y}", f"wti_{y}"], ["count", f"days_{y}", f"w{y}"]]
    f = answer("q209", "How much cheaper was American crude oil than the world's benchmark (Brent) this year, and is that gap unusual?", "", spec, rows, [T9],
               f"EIA daily spot prices, USD a barrel: West Texas Intermediate at Cushing, Oklahoma (the US benchmark) and Brent (the North Sea benchmark), the mean over the days both are priced, each year {yrs9[0]} to {yrs9[-1]} "
               f"(2026 to {lastd}). The gap is Brent's mean less WTI's. The two crudes differ a little in quality and are priced at different places; the gap carries the cost of moving oil across the Atlantic.")
    gaps = {y: f[f"gap_{y}"] for y in yrs9}; full = [y for y in yrs9 if y < 2026]
    gs = sorted(gaps.values())
    A["q209"]["figures"].update({"last_day": lastd, "years_wti_dearer": [y for y in yrs9 if gaps[y] < 0], "n_years_wti_dearer": sum(1 for y in yrs9 if gaps[y] < 0),
                                 "widest_year": max(yrs9, key=lambda y: gaps[y]), "widest_gap": max(gaps.values()), "median_gap": (gs[len(gs) // 2] + gs[(len(gs) - 1) // 2]) / 2,
                                 "rank_2026_from_widest": sorted(yrs9, key=lambda y: -gaps[y]).index(2026) + 1, "n_years": len(yrs9),
                                 "mean_gap_2011_2019": sum(gaps[y] for y in range(2011, 2020)) / 9, "mean_gap_1988_2010": sum(gaps[y] for y in range(1988, 2011)) / 23})
    g = A["q209"]["figures"]
    A["q209"]["sentence"] = (f"In 2026, to {lastd}, a barrel of WTI averaged ${f['wti_2026']:.2f} and Brent ${f['brent_2026']:.2f}: American crude was ${f['gap_2026']:.2f} cheaper. 2025's gap was ${f['gap_2025']:.2f}. "
                             f"Over the {g['n_years']} years held the gap has ranged from WTI ${-min(gaps.values()):.2f} dearer to ${g['widest_gap']:.2f} cheaper ({g['widest_year']}); WTI was the dearer in {g['n_years_wti_dearer']} years. "
                             f"2026's gap is the {g['rank_2026_from_widest']}{'st' if g['rank_2026_from_widest'] == 1 else 'nd' if g['rank_2026_from_widest'] == 2 else 'rd' if g['rank_2026_from_widest'] == 3 else 'th'} widest of the {g['n_years']} years. "
                             f"From 1988 to 2010 WTI was on average ${-g['mean_gap_1988_2010']:.2f} dearer; from 2011 to 2019, ${g['mean_gap_2011_2019']:.2f} cheaper.")

    # ---------------- q210: jet fuel against 2019
    jf = ps[(ps.entity == "eia_product_supplied:MKJUPUS1") & (ps.variable == "product_supplied")].assign(m=lambda x: x.ts_utc.str[:7])
    lmj = int(jf[jf.m.str[:4] == "2026"].m.max()[5:7])
    rows = []; spec = []; jy = []
    for y in range(2017, 2027):
        x = jf[(jf.m.str[:4] == str(y)) & (jf.m.str[5:7].astype(int) <= lmj)]
        if len(x) != lmj:
            continue
        jy.append(y)
        rows += [row(T7, r.entity, "product_supplied", r.ts_utc, r.value, f"j{y}", r.m) for r in x.itertuples()]
        spec += [["sum", f"jet_{y}", f"j{y}"]]
    spec += [["pct", "pct_2019", "jet_2026", "jet_2019"], ["pct", "pct_2025", "jet_2026", "jet_2025"], ["pct", "pct_2020_2019", "jet_2020", "jet_2019"]]
    f = answer("q210", "Did Americans burn more jet fuel this year than in 2019, before the pandemic?", "", spec, rows, [T7],
               f"EIA product supplied of kerosene-type jet fuel, US, thousand barrels, January to {MON[lmj - 1]} of each year 2017 to 2026. Product supplied is fuel taken for use in the US, "
               "including fuel loaded on flights that leave the country; military and cargo flights burn it too.")
    top = max(jy, key=lambda y: f[f"jet_{y}"])
    A["q210"]["figures"].update({"most_year": top, "months": lmj, "per_day_2026": f["jet_2026"] / sum((_dt.date(2026, mm % 12 + 1, 1) if mm < 12 else _dt.date(2027, 1, 1)).toordinal() - _dt.date(2026, mm, 1).toordinal() for mm in range(1, lmj + 1))})
    A["q210"]["sentence"] = (f"{'Yes' if f['pct_2019'] > 0 else 'No'}, {'just' if abs(f['pct_2019']) < 2 else 'clearly'}: January to {MON[lmj - 1]} 2026 the US took {f['jet_2026'] / 1e3:,.0f} million barrels of jet fuel, "
                             f"{f['pct_2019']:+.1f}% on the same months of 2019 and {f['pct_2025']:+.1f}% on 2025. In 2020 it had fallen {abs(f['pct_2020_2019']):.0f}% below 2019. The most of the years held (from 2017): {top}.")

    # ---------------- q211: Texas's share of the oil the US pumps
    T10 = "eia_crude_production_state_monthly"
    cp = read(T10, usecols=["entity", "variable", "ts_utc", "value"])
    cp = cp[(cp.variable == "field_production") & (cp.entity != "eia_crude_production:SAK:MANFPAK")].assign(m=lambda x: x.ts_utc.str[:7], area=lambda x: x.entity.str.split(":").str[1])
    lmo = int(cp[(cp.area == "NUS") & (cp.m.str[:4] == "2026")].m.max()[5:7])
    rows = []; spec = []; areas = []
    for y in ("2001", "2026"):
        x = cp[(cp.m.str[:4] == y) & (cp.m.str[5:7].astype(int) <= lmo)]
        for a, xa in x.groupby("area"):
            if not (a in ("NUS", "R3FM", "R5F") or (a.startswith("S") and a[1:] in STATES)) or len(xa) != lmo:
                continue
            if y == "2026":
                areas.append(a)
            rows += [row(T10, r.entity, "field_production", r.ts_utc, r.value, f"{a}_{y[2:]}", r.m) for r in xa.itertuples()]
            spec += [["sum", f"{a}_{y[2:]}", f"{a}_{y[2:]}"], ["share", f"{a}_share_{y[2:]}", f"{a}_{y[2:]}", f"NUS_{y[2:]}"]] if a != "NUS" else [["sum", f"NUS_{y[2:]}", f"NUS_{y[2:]}"]]
    spec = [s for s in spec if s[1].startswith("NUS")] + [s for s in spec if not s[1].startswith("NUS")]
    f = answer("q211", "How much of the oil the US pumps comes from Texas?", "", spec, rows, [T10],
               f"EIA crude oil field production, thousand barrels, January to {MON[lmo - 1]} of 2001 and of 2026: Texas, each other state EIA reports, the federal offshore Gulf of Mexico (R3FM) and federal offshore Pacific (R5F), and the US total. "
               "A state's figure is oil from its land and its own waters; federal offshore waters are counted apart. Alaska is EIA's crude oil field production for the state (MCRFPAK), not its North Slope series.")
    od = sorted([a for a in areas if a != "NUS"], key=lambda a: -f[f"{a}_share_26"])
    A["q211"]["figures"].update({"order_2026": od, "texas_rank": od.index("STX") + 1, "n_areas": len(od), "top3_share": sum(f[f"{a}_share_26"] for a in od[:3])})
    nm = {a: a[1:] for a in od}; nm["R3FM"] = "the federal Gulf of Mexico"; nm["R5F"] = "the federal Pacific"
    A["q211"]["sentence"] = (f"{f['STX_share_26']:.0f}%: January to {MON[lmo - 1]} 2026 Texas pumped {f['STX_26'] / 1e3:,.0f} million of the country's {f['NUS_26'] / 1e3:,.0f} million barrels of crude. "
                             f"Next: {nm[od[1]]} ({f[f'{od[1]}_share_26']:.0f}%), {nm[od[2]]} ({f[f'{od[2]}_share_26']:.0f}%), {nm[od[3]]} ({f[f'{od[3]}_share_26']:.0f}%); Alaska {f['SAK_share_26']:.0f}%. "
                             f"In 2001 Texas's share was {f['STX_share_01']:.0f}%, the federal Gulf's {f['R3FM_share_01']:.0f}% and Alaska's {f['SAK_share_01']:.0f}%.")

    # ---------------- q212: dollars spent on imported crude, against 2022
    T11, T12 = "eia_crude_imports_detail_monthly", "eia_crude_stream_prices"
    ci = read(T11, usecols=["entity", "variable", "ts_utc", "value"])
    ci = ci[ci.entity.str.split(":").str[2] == "US"].assign(m=lambda x: x.ts_utc.str[:7])
    rc = read(T12, usecols=["entity", "variable", "ts_utc", "value"])
    rc = rc[(rc.entity == "eia:R1300____3") & (rc.variable == "refiner_acquisition_cost")].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates("m").set_index("m")
    lmi = int(ci[ci.m.str[:4] == "2026"].m.max()[5:7])
    rows = []; spec = []; ib = {}; iy = []
    for y in range(2019, 2027):
        ms = [f"{y}-{mm:02d}" for mm in range(1, lmi + 1)]
        if not all(m_ in rc.index and (ci.m == m_).any() for m_ in ms):
            continue
        iy.append(y); usd = 0.0
        for m_ in ms:
            xm = ci[ci.m == m_]
            rows += [row(T11, r.entity, "imports", r.ts_utc, r.value, f"i{y}", r.m) for r in xm.itertuples()]
            c_ = rc.loc[m_]; rows.append(row(T12, c_.entity, c_.variable, c_.ts_utc, c_.value, f"c{y}_{m_[5:]}", m_))
            usd += xm.value.sum() * 1000 * c_.value
        ib[y] = usd
        spec += [["sum", f"bbl_{y}", f"i{y}"]]
    f = answer("q212", "How many dollars did the US spend buying crude oil abroad this year, against 2022?", "", spec, rows, [T11, T12],
               f"Each month, January to {MON[lmi - 1]}: EIA's crude oil imports into the US from every country, all grades, thousand barrels (times 1,000), times EIA's average acquisition cost of imported crude to US refiners, USD a barrel. "
               "An estimate of the bill: the cost includes shipping to the refinery, and the barrels include oil for the strategic reserve and for re-export. Before inflation. The US also sells crude abroad; this counts only what it buys.")
    g = A["q212"]["figures"]
    for y in iy:
        g[f"usd_{y}"] = ib[y]; g[f"rac_mean_{y}"] = ib[y] / (g[f"bbl_{y}"] * 1000)
    g.update({"pct_vs_2022": (ib[2026] / ib[2022] - 1) * 100, "bbl_pct_vs_2022": (g["bbl_2026"] / g["bbl_2022"] - 1) * 100, "most_year": max(iy, key=lambda y: ib[y]), "months": lmi,
              "bbl_per_day_2026": g["bbl_2026"] / sum((_dt.date(2026, mm % 12 + 1, 1) if mm < 12 else _dt.date(2027, 1, 1)).toordinal() - _dt.date(2026, mm, 1).toordinal() for mm in range(1, lmi + 1))})
    A["q212"]["sentence"] = (f"About ${ib[2026] / 1e9:,.0f} billion from January to {MON[lmi - 1]} 2026, against ${ib[2022] / 1e9:,.0f} billion in the same months of 2022 ({g['pct_vs_2022']:+.0f}%). "
                             f"The barrels fell {abs(g['bbl_pct_vs_2022']):.0f}% ({g['bbl_2026'] / 1e3:,.0f} million against {g['bbl_2022'] / 1e3:,.0f} million) and the price paid from about ${g['rac_mean_2022']:.0f} to ${g['rac_mean_2026']:.0f} a barrel. "
                             f"The bill is smaller, not gone: {g['bbl_per_day_2026'] / 1e3:.1f} million barrels a day still came in.")

    # ================= AU. The machines
    T13, T14 = "eia860m_operating_generators", "eia860m_planned_generators"
    og = read(T13, usecols=["entity_id", "plant_id", "state", "name", "technology", "nameplate_mw", "operating_year", "operating_month", "vintage", "eia_status", "energy_capacity_mwh"])
    pg = read(T14, usecols=["entity_id", "plant_id", "state", "name", "technology", "nameplate_mw", "vintage", "eia_status"])
    vint = og.vintage.iloc[0]; vintp = pg.vintage.iloc[0]

    # ---------------- q213: offshore wind running and planned
    off = og[(og.technology == "Offshore Wind Turbine") & (og.eia_status == "OP")]
    onw = og[(og.technology == "Onshore Wind Turbine") & (og.eia_status == "OP")]
    pof = pg[pg.technology == "Offshore Wind Turbine"]
    rows = [row(T13, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, "off", f"{r.name}; {r.state}") for r in off.itertuples()]
    rows += [row(T13, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, "on", f"{r.state}") for r in onw.itertuples()]
    rows += [row(T14, r.entity_id, "nameplate_mw", vintp, r.nameplate_mw, "plan", f"{r.name}; {r.state}; status {r.eia_status}") for r in pof.itertuples()]
    rows += [row(T14, r.entity_id, "nameplate_mw", vintp, r.nameplate_mw, f"plan_{r.eia_status}", f"{r.name}; {r.state}") for r in pof.itertuples()]
    spec = [["sum", "off_mw", "off"], ["count", "off_n", "off"], ["sum", "on_mw", "on"], ["share", "off_share", "off_mw", "on_mw"], ["sum", "plan_mw", "plan"], ["count", "plan_n", "plan"]]
    spec += [["sum", f"plan_{s_}_mw", f"plan_{s_}"] for s_ in sorted(set(pof.eia_status))]
    f = answer("q213", "How much offshore wind is running in the US, and how much is planned?", "", spec, rows, [T13, T14],
               f"EIA-860M, the month's inventory of generators ({vint}): offshore wind turbines in operation (status OP), nameplate MW, against onshore wind in operation; and offshore wind generators in EIA's planned list ({vintp}), by status "
               "(U under construction, less than half done; V under construction, more than half done; others planned). The share is offshore as a percentage of onshore. A planned project can be delayed or cancelled.")
    plants = sorted(set(f"{r.name} ({r.state})" for r in off.itertuples())); pplants = sorted(set(f"{r.name} ({r.state})" for r in pof.itertuples()))
    A["q213"]["figures"].update({"plants_running": plants, "plants_planned": pplants, "states_running": sorted(set(off.state))})
    A["q213"]["sentence"] = (f"{f['off_mw']:,.0f} MW of offshore wind was running in EIA's {vint} inventory, at {len(plants)} wind farms ({', '.join(plants)}), against {f['on_mw'] / 1e3:,.0f} GW on land: offshore is {f['off_share']:.1f}% of it. "
                             f"Another {f['plan_mw']:,.0f} MW is in the planned list ({', '.join(pplants)}).")

    # ---------------- q214: pumped storage against batteries
    ph = og[(og.technology == "Hydroelectric Pumped Storage") & (og.eia_status == "OP")]
    bt = og[(og.technology == "Batteries") & (og.eia_status == "OP")]
    rows = [row(T13, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, "ph", f"{r.name}; {r.state}; {int(r.operating_year)}") for r in ph.itertuples()]
    rows += [row(T13, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, f"bt{int(r.operating_year)}", f"{r.name}; {r.state}") for r in bt.itertuples()]
    rows += [row(T13, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, "bt", f"{r.name}; {r.state}; {int(r.operating_year)}") for r in bt.itertuples()]
    rows += [row(T13, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, "bt15", f"{r.name}; {r.state}; {int(r.operating_year)}") for r in bt.itertuples() if r.operating_year >= 2015]
    rows += [row(T13, r.entity_id, "energy_capacity_mwh", vint, r.energy_capacity_mwh, "bt_mwh", f"{r.name}; {r.state}") for r in bt.itertuples() if r.energy_capacity_mwh == r.energy_capacity_mwh]
    by_ = sorted(set(int(y) for y in bt.operating_year))
    spec = [["sum", "ph_mw", "ph"], ["count", "ph_n", "ph"], ["sum", "bt_mw", "bt"], ["count", "bt_n", "bt"], ["sum", "bt15_mw", "bt15"], ["ratio", "bt_over_ph", "bt_mw", "ph_mw"],
            ["sum", "bt_mwh", "bt_mwh"], ["count", "bt_mwh_n", "bt_mwh"], ["ratio", "bt_hours", "bt_mwh", "bt_mw"]] + [["sum", f"bt_mw_{y}", f"bt{y}"] for y in by_]
    f = answer("q214", "Do the old \"water batteries\" (pumped storage) still hold more power than the new grid batteries?", "", spec, rows, [T13],
               f"EIA-860M ({vint}): generators in operation (status OP), nameplate MW, pumped-storage hydro against batteries; batteries by the year they began to run (only those still running are counted). "
               "MW is how fast each can give power back, not how much it holds: EIA gives batteries' energy (MWh) but holds no energy figure for pumped storage, whose reservoirs mostly hold many hours.")
    cum = 0.0; passed = None
    for y in by_:
        cum += f[f"bt_mw_{y}"]
        if passed is None and cum > f["ph_mw"]:
            passed = y
    A["q214"]["figures"].update({"year_batteries_passed": passed, "ph_oldest": int(ph.operating_year.min()), "ph_newest": int(ph.operating_year.max()), "bt15_share": f["bt15_mw"] / f["bt_mw"] * 100})
    g = A["q214"]["figures"]
    A["q214"]["sentence"] = (f"No, not in power: batteries in operation can give back {f['bt_mw'] / 1e3:,.1f} GW, {f['bt_over_ph']:.1f} times pumped storage's {f['ph_mw'] / 1e3:,.1f} GW ({f['ph_n']:.0f} units, built {g['ph_oldest']} to {g['ph_newest']}). "
                             f"Counting the batteries still running by the year they began, they passed pumped storage in {passed}. In stored energy the table cannot say: batteries hold {f['bt_mwh'] / 1e3:,.0f} GWh, about {f['bt_hours']:.1f} hours at full power, and no figure is held for the reservoirs.")

    # ---------------- q215: batteries' best hour, lower 48, 2026 against 2025
    T15 = "eia930_region_fuel_hourly"
    keep = []
    for chn in read(T15, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        a_ = chn[(chn.ts_utc >= "2025-01-01T06") & (chn.ts_utc < "2026-12-16")]
        if len(a_):
            keep.append(a_)
    rf = pd.concat(keep).drop_duplicates(["entity", "variable", "ts_utc"])
    nreg = rf.groupby("ts_utc").entity.nunique()
    full = set(nreg[nreg == 13].index)
    rf = rf[rf.ts_utc.isin(full)]
    stg = rf[rf.variable == "net_generation_storage_mw"].groupby("ts_utc").value.sum()
    tot = rf.groupby("ts_utc").value.sum()
    rows = []; spec = []; best = {}
    for y, lo, hi in ((2025, "2025-01-01T06", "2026-01-01T06"), (2026, "2026-01-01T06", "2027-01-01T06")):
        s_ = stg[(stg.index >= lo) & (stg.index < hi)]
        h = s_.idxmax(); best[y] = h
        x = rf[rf.ts_utc == h]
        rows += [row(T15, r.entity, r.variable, r.ts_utc, r.value, f"s{y}", r.entity[7:]) for r in x[x.variable == "net_generation_storage_mw"].itertuples()]
        rows += [row(T15, r.entity, r.variable, r.ts_utc, r.value, f"a{y}", f"{r.entity[7:]} {r.variable[15:-3]}") for r in x.itertuples()]
        spec += [["sum", f"stor_{y}", f"s{y}"], ["sum", f"all_{y}", f"a{y}"], ["share", f"share_{y}", f"stor_{y}", f"all_{y}"]]
    spec += [["pct", "stor_pct", "stor_2026", "stor_2025"]]
    f = answer("q215", "At the evening peak, how much of the lower 48's power came from batteries at their best hour of 2026?", "", spec, rows, [T15],
               "EIA-930 hourly net generation by source, its 13 regions of the lower 48, MW: the hour of each year (2025, and 2026 to the newest hour held) when storage's net output summed over the 13 regions was highest, taking only hours when all 13 regions are held; "
               "storage's share of that hour's net generation from all sources. Storage is almost all batteries; it is reported from July 2024. Power bought from Canada and Mexico is not net generation.")
    ct = {y: pd.Timestamp(best[y]).tz_convert(CT) for y in best}; et = {y: pd.Timestamp(best[y]).tz_convert(ET) for y in best}
    A["q215"]["figures"].update({"hour_2025": best[2025], "hour_2026": best[2026], "hour_2025_central": ct[2025].strftime("%Y-%m-%d %H:%M"), "hour_2026_central": ct[2026].strftime("%Y-%m-%d %H:%M"),
                                 "hours_held_2026": int(((stg.index >= "2026-01-01T06")).sum()), "last_hour": max(full)})
    A["q215"]["sentence"] = (f"{f['share_2026']:.1f}%: at their best hour of 2026, the hour from {ct[2026]:%H:%M} Central time on {ct[2026]:%d %B}, batteries gave the lower 48 {f['stor_2026'] / 1e3:,.1f} GW of the {f['all_2026'] / 1e3:,.0f} GW its plants made. "
                             f"Their best hour of 2025 ({ct[2025]:%H:%M} Central, {ct[2025]:%d %B}): {f['stor_2025'] / 1e3:,.1f} GW, {f['share_2025']:.1f}%. The best hour rose {f['stor_pct']:.0f}% in a year.")

    # ---------------- q216: the region that leans most on its neighbours, 2026
    T16, T17 = "eia930_daily_total_interchange", "eia930_daily_demand"
    REG = ["CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX"]
    ti = read(T16, usecols=["entity", "variable", "ts_utc", "value"]); dm = read(T17, usecols=["entity", "variable", "ts_utc", "value"])
    ti = ti[ti.entity.isin([f"eia930:{r_}" for r_ in REG]) & (ti.ts_utc >= "2026-01-01") & (ti.ts_utc < "2027-01-01")].drop_duplicates(["entity", "ts_utc"])
    dm = dm[dm.entity.isin([f"eia930:{r_}" for r_ in REG]) & (dm.variable == "demand_mwh") & (dm.ts_utc >= "2026-01-01") & (dm.ts_utc < "2027-01-01")].drop_duplicates(["entity", "ts_utc"])
    rows = []; spec = []
    for r_ in REG:
        a_ = ti[ti.entity == f"eia930:{r_}"]; b_ = dm[dm.entity == f"eia930:{r_}"]
        dd = sorted(set(a_.ts_utc) & set(b_.ts_utc))
        a_ = a_[a_.ts_utc.isin(dd)]; b_ = b_[b_.ts_utc.isin(dd)]
        rows += [row(T16, r.entity, r.variable, r.ts_utc, r.value, f"{r_}_ti", r.ts_utc[:10]) for r in a_.itertuples()]
        rows += [row(T17, r.entity, r.variable, r.ts_utc, r.value, f"{r_}_d", r.ts_utc[:10]) for r in b_.itertuples()]
        spec += [["sum", f"{r_}_ti", f"{r_}_ti"], ["sum", f"{r_}_d", f"{r_}_d"], ["share", f"{r_}_ti_share", f"{r_}_ti", f"{r_}_d"], ["count", f"{r_}_days", f"{r_}_d"]]
    f = answer("q216", "Which part of the grid leans most on power from its neighbours?", "", spec, rows, [T16, T17],
               "EIA-930, each of the 13 regions of the lower 48, 2026 to the newest day held: the region's total interchange (its net flow with all its neighbours, positive when it sends power out), MWh, set against its demand, MWh, "
               "over the days both are held. A negative share is power bought in, as a percentage of what the region used. Neighbours include Canada and Mexico.")
    od = sorted(REG, key=lambda r_: f[f"{r_}_ti_share"])
    A["q216"]["figures"].update({"order_most_importing": od, "most_importing": od[0], "most_exporting": od[-1], "n_importers": sum(1 for r_ in REG if f[f"{r_}_ti_share"] < 0),
                                 "last_day": max(ti.ts_utc)[:10]})
    NAME = {"CAL": "California", "CAR": "the Carolinas", "CENT": "the Central region (SPP)", "FLA": "Florida", "MIDA": "the Mid-Atlantic (PJM)", "MIDW": "the Midwest (MISO)", "NE": "New England",
            "NW": "the Northwest", "NY": "New York", "SE": "the Southeast", "SW": "the Southwest", "TEN": "Tennessee (TVA)", "TEX": "Texas (ERCOT)"}
    A["q216"]["figures"]["names"] = NAME
    A["q216"]["sentence"] = (f"{NAME[od[0]][0].upper() + NAME[od[0]][1:]}: in 2026, to {A['q216']['figures']['last_day']}, it bought in {-f[f'{od[0]}_ti_share']:.0f}% as much power as it used ({-f[f'{od[0]}_ti'] / 1e6:,.0f} million MWh). "
                             f"Then {NAME[od[1]]} ({-f[f'{od[1]}_ti_share']:.0f}%) and {NAME[od[2]]} ({-f[f'{od[2]}_ti_share']:.0f}%). The biggest net seller was {NAME[od[-1]]}, sending out {f[f'{od[-1]}_ti_share']:.0f}% on top of its own use; "
                             f"Texas, {f['TEX_ti_share']:+.1f}%. {A['q216']['figures']['n_importers']} of the 13 regions were net buyers.")

    # ================= AV. Across borders and across states
    # ---------------- q217: coal shipped abroad
    T18 = "eia_world_coal_annual"
    wc = read(T18, usecols=["entity", "variable", "ts_utc", "value"])
    wc = wc[wc.entity.isin(["eia_intl:USA:7", "eia_intl:USA:130"])].assign(y=lambda x: x.ts_utc.str[:4].astype(int))
    rows = []; spec = []; cy = []
    for y in range(2001, 2025):
        x = wc[(wc.y == y) & (wc.entity == "eia_intl:USA:7")]
        if set(x.variable) >= {"production", "exports", "consumption"}:
            cy.append(y)
            for v in ("production", "exports", "consumption"):
                r = x[x.variable == v].iloc[0]; rows.append(row(T18, r.entity, v, r.ts_utc, r.value, f"{v[:3]}{y}", y))
            spec += [["val", f"prod_{y}", f"pro{y}"], ["val", f"exp_{y}", f"exp{y}"], ["val", f"cons_{y}", f"con{y}"], ["share", f"exp_share_{y}", f"exp_{y}", f"prod_{y}"]]
    ly = cy[-1]
    r = wc[(wc.y == ly) & (wc.entity == "eia_intl:USA:130") & (wc.variable == "exports")].iloc[0]; rows.append(row(T18, r.entity, "exports", r.ts_utc, r.value, "met_exp", ly))
    spec += [["val", "met_exp", "met_exp"], ["share", "met_share_of_exp", "met_exp", f"exp_{ly}"], ["ratio", f"exp_over_cons_{ly}", f"exp_{ly}", f"cons_{ly}"], ["pct", "prod_pct", f"prod_{ly}", "prod_2001"]]
    f = answer("q217", "How much of the coal the US mines is shipped abroad?", "", spec, rows, [T18],
               f"EIA International Energy Statistics, the United States, coal of all kinds (product 7) and metallurgical coal (product 130, for steel), short tons, each year 2001 to {ly} (the newest year held): production, exports, and consumption "
               "(all US uses, power plants most of it). The share is exports over production; a year's exports can come in part from stocks.")
    hy = max(cy, key=lambda y: f[f"exp_share_{y}"])
    A["q217"]["figures"].update({"last_year": ly, "highest_share_year": hy, "highest_share": f[f"exp_share_{hy}"]})
    A["q217"]["sentence"] = (f"About {f[f'exp_share_{ly}']:.0f}%: in {ly}, the newest year held, the US mined {f[f'prod_{ly}'] / 1e6:,.0f} million short tons of coal and shipped {f[f'exp_{ly}'] / 1e6:,.0f} million abroad; "
                             f"it burned {f[f'cons_{ly}'] / 1e6:,.0f} million at home. {f['met_share_of_exp']:.0f}% of the exports were metallurgical coal, for steel. In 2001 the share was {f['exp_share_2001']:.0f}%; " + (f"{ly}'s is the highest of the years held ({cy[0]} to {ly}). " if hy == ly else f"the highest of the years held, {f[f'exp_share_{hy}']:.0f}% ({hy}). ") +
                             f"Mining fell {abs(f['prod_pct']):.0f}% since 2001.")

    # ---------------- q218: electricity trade with Mexico
    T19 = "eia930_daily_interchange"
    dx = read(T19, usecols=["entity", "variable", "ts_utc", "value"])
    dx = dx[dx.entity.isin(["eia930:US48-MEX", "eia930:US48-CAN"])].drop_duplicates(["entity", "ts_utc"]).assign(y=lambda x: x.ts_utc.str[:4])
    lastx = dx[dx.entity == "eia930:US48-MEX"].ts_utc.max()[:10]
    rows = []; spec = []; my = []
    for y in range(2019, 2027):
        x = dx[(dx.entity == "eia930:US48-MEX") & (dx.y == str(y))]
        if not len(x):
            continue
        my.append(y)
        rows += [row(T19, r.entity, r.variable, r.ts_utc, r.value, f"mx{y}", r.ts_utc[:10]) for r in x.itertuples()]
        rows += [row(T19, r.entity, r.variable, r.ts_utc, r.value, f"mxo{y}", r.ts_utc[:10]) for r in x.itertuples() if r.value > 0]
        spec += [["sum", f"mex_{y}", f"mx{y}"], ["count", f"days_{y}", f"mx{y}"]]
        spec += [["count", f"days_out_{y}", f"mxo{y}"]] if (x.value > 0).any() else []
    xc = dx[(dx.entity == "eia930:US48-CAN") & (dx.y == "2026")]
    rows += [row(T19, r.entity, r.variable, r.ts_utc, r.value, "can26", r.ts_utc[:10]) for r in xc.itertuples()]
    spec += [["sum", "can_2026", "can26"], ["count", "can_days_2026", "can26"]]
    f = answer("q218", "Does the US buy electricity from Mexico, or sell it, and how much?", "", spec, rows, [T19],
               f"EIA-930 daily interchange between the lower 48 and Mexico (US48-MEX, the sum of Texas's and California's ties) and between the lower 48 and Canada, MWh, positive when the US sends power out, each year from 2019 (2026 to {lastx}). "
               "EIA-930 covers only the ties its US balancing authorities report; a day not reported is absent.")
    g = A["q218"]["figures"]
    for y in my:
        g.setdefault(f"days_out_{y}", 0)
    sign = "sold" if f["mex_2026"] > 0 else "bought"
    A["q218"]["sentence"] = (f"In 2026, to {lastx}, the lower 48 {sign} on net {abs(f['mex_2026']) / 1e6:,.2f} million MWh {'to' if sign == 'sold' else 'from'} Mexico; it was a net seller on {g['days_out_2026']} of {f['days_2026']:.0f} days. "
                             f"Year by year: " + ", ".join(f"{y} {f[f'mex_{y}'] / 1e6:+.2f}" for y in my) + " million MWh (plus is sold). "
                             f"Across the Canadian border it {'bought' if f['can_2026'] < 0 else 'sold'} on net {abs(f['can_2026']) / 1e6:,.1f} million MWh in 2026, {abs(f['can_2026'] / f['mex_2026']):.0f} times the net flow with Mexico.")

    # ---------------- q219: household price rises against business growth, 2021 to 2026
    eps = ep[ep.entity.str.endswith(":RES")].assign(m=lambda x: x.ts_utc.str[:7], st=lambda x: x.entity.str.split(":").str[2])
    com = sal[sal.sec == "COM"]
    rows = []; spec = []; have = []
    for s_ in STATES + ["US"]:
        a_ = com[(com.st == s_) & com.m.str[:4].isin(["2021", "2026"]) & (com.m.str[5:7].astype(int) <= lm)]
        b_ = eps[(eps.st == s_) & eps.m.str[:4].isin(["2021", "2026"]) & (eps.m.str[5:7].astype(int) <= lm)].drop_duplicates("m")
        if len(a_) != 2 * lm or len(b_) != 2 * lm:
            continue
        have.append(s_)
        rows += [row(T1, r.entity, "retail_sales", r.ts_utc, r.value, f"{s_}_c{r.m[2:4]}", r.m) for r in a_.itertuples()]
        rows += [row(T8, r.entity, "retail_price", r.ts_utc, r.value, f"{s_}_p{r.m[2:4]}", r.m) for r in b_.itertuples()]
        spec += [["sum", f"{s_}_c21", f"{s_}_c21"], ["sum", f"{s_}_c26", f"{s_}_c26"], ["pct", f"{s_}_cpct", f"{s_}_c26", f"{s_}_c21"],
                 ["mean", f"{s_}_p21", f"{s_}_p21"], ["mean", f"{s_}_p26", f"{s_}_p26"], ["pct", f"{s_}_ppct", f"{s_}_p26", f"{s_}_p21"]]
    f = answer("q219", "Did household electricity get dearer faster in the states where businesses' use grew most?", "", spec, rows, [T1, T8],
               f"EIA-861M by state, January to {MON[lm - 1]} of 2021 and of 2026: retail sales to the commercial sector, MWh (the table does not single out any kind of business), and the average residential price, USD per MWh (the mean of the months, before inflation). "
               "The ten states whose business use grew most against the ten where it grew least, and the rank correlation across all states held. A correlation is not a cause: prices also follow fuel costs, storms, wires and state rules.")
    sts = [s_ for s_ in have if s_ != "US"]
    oc = sorted(sts, key=lambda s_: -f[f"{s_}_cpct"])
    top10, bot10 = oc[:10], oc[-10:]
    mt = sum(f[f"{s_}_ppct"] for s_ in top10) / 10; mb = sum(f[f"{s_}_ppct"] for s_ in bot10) / 10
    rho = spearman([f[f"{s_}_cpct"] for s_ in sts], [f[f"{s_}_ppct"] for s_ in sts])
    A["q219"]["figures"].update({"order_business_growth": oc, "top10": top10, "bottom10": bot10, "top10_mean_price_pct": mt, "bottom10_mean_price_pct": mb, "spearman": rho, "states_held": len(sts),
                                 "fastest_price": max(sts, key=lambda s_: f[f"{s_}_ppct"]), "fastest_price_pct": max(f[f"{s_}_ppct"] for s_ in sts),
                                 "mid_mean_price_pct": sum(f[f"{s_}_ppct"] for s_ in oc[10:-10]) / len(oc[10:-10]), "n_mid": len(oc[10:-10]),
                                 "top10_mean_p21": sum(f[f"{s_}_p21"] for s_ in top10) / 10, "bottom10_mean_p21": sum(f[f"{s_}_p21"] for s_ in bot10) / 10,
                                 "top10_mean_p26": sum(f[f"{s_}_p26"] for s_ in top10) / 10, "bottom10_mean_p26": sum(f[f"{s_}_p26"] for s_ in bot10) / 10,
                                 "va_rank_growth": oc.index("VA") + 1,
                                 "spearman_wo_ne_dc_hi_ak_ca": spearman([f[f"{s_}_cpct"] for s_ in sts if s_ not in ("CT", "ME", "MA", "NH", "RI", "VT", "DC", "HI", "AK", "CA")],
                                                                        [f[f"{s_}_ppct"] for s_ in sts if s_ not in ("CT", "ME", "MA", "NH", "RI", "VT", "DC", "HI", "AK", "CA")])})
    A["q219"]["sentence"] = ((("No, the other way" if rho < -0.2 else "Not clearly") if mt < mb else ("Yes" if rho > 0.2 else "Not clearly")) + f": from 2021 to 2026 (January to {MON[lm - 1]}) the household price rose on average {mt:.0f}% in the ten states where businesses' use grew most ({', '.join(top10)}) "
                             f"and {mb:.0f}% in the ten where it grew least ({', '.join(bot10)}). Across all {len(sts) - 1} states and DC the rank correlation of the two was {rho:+.2f}: the states where business grew most saw the smaller rises. The US household price rose {f['US_ppct']:.0f}%, business use {f['US_cpct']:.0f}%.")

    # ---------------- q220: windy states and the household price, 2025
    T20 = "eia_state_generation_monthly"
    gn = read(T20, usecols=["entity", "variable", "ts_utc", "value"])
    q_ = gn.entity.str.split(":", expand=True)
    gn = gn.assign(st=q_[2], src=q_[3], y=gn.ts_utc.str[:4])
    gn = gn[(gn.y == "2025") & gn.src.isin(["ALL", "WND"])]
    rows = []; spec = []; have = []
    for s_ in STATES:
        a_ = gn[(gn.st == s_) & (gn.src == "ALL")]; w_ = gn[(gn.st == s_) & (gn.src == "WND")]
        b_ = eps[(eps.st == s_) & (eps.m.str[:4] == "2025")].drop_duplicates("m")
        if len(a_) != 12 or len(b_) != 12:
            continue
        have.append(s_)
        rows += [row(T20, r.entity, "net_generation", r.ts_utc, r.value, f"{s_}_a", r.ts_utc[:7]) for r in a_.itertuples()]
        rows += [row(T20, r.entity, "net_generation", r.ts_utc, r.value, f"{s_}_w", r.ts_utc[:7]) for r in w_.itertuples()]
        rows += [row(T8, r.entity, "retail_price", r.ts_utc, r.value, f"{s_}_p", r.m) for r in b_.itertuples()]
        spec += [["sum", f"{s_}_a", f"{s_}_a"], ["mean", f"{s_}_p", f"{s_}_p"]]
        spec += [["sum", f"{s_}_w", f"{s_}_w"], ["share", f"{s_}_ws", f"{s_}_w", f"{s_}_a"]] if len(w_) else []
    f = answer("q220", "Do the states that make most of their power from wind pay less for it at home?", "", spec, rows, [T20, T8],
               "EIA-923 net generation by state, 2025: wind (WND) over all sources (ALL), made in the state, not necessarily used there; and EIA-861M average residential price by state, USD per MWh, the mean of 2025's months. "
               "The ten states with the largest wind share against those that made under 1% of their power from wind, and the rank correlation; again without Alaska and Hawaii, whose prices are set by their isolation. A correlation is not a cause.")
    for s_ in have:
        if f"{s_}_ws" not in f:
            f[f"{s_}_ws"] = 0.0; A["q220"]["figures"][f"{s_}_ws"] = 0.0
    ow = sorted(have, key=lambda s_: -f[f"{s_}_ws"])
    t10 = ow[:10]; b10 = [s_ for s_ in ow if f[f"{s_}_ws"] < 1]
    l48 = [s_ for s_ in have if s_ not in ("AK", "HI")]; ow48 = [s_ for s_ in ow if s_ in l48]
    A["q220"]["figures"].update({"order_wind": ow, "top10": t10, "bottom10": b10, "top10_mean_price": sum(f[f"{s_}_p"] for s_ in t10) / 10, "low_wind": b10, "n_low_wind": len(b10), "low_wind_mean_price": sum(f[f"{s_}_p"] for s_ in b10) / len(b10),
                                 "low_wind_l48": [s_ for s_ in b10 if s_ in l48], "low_wind_l48_mean_price": sum(f[f"{s_}_p"] for s_ in b10 if s_ in l48) / len([s_ for s_ in b10 if s_ in l48]),
                                 "top10_median_price": sorted(f[f"{s_}_p"] for s_ in t10)[4:6][0] / 2 + sorted(f[f"{s_}_p"] for s_ in t10)[4:6][1] / 2,
                                 "spearman": spearman([f[f"{s_}_ws"] for s_ in have], [f[f"{s_}_p"] for s_ in have]), "spearman_l48": spearman([f[f"{s_}_ws"] for s_ in l48], [f[f"{s_}_p"] for s_ in l48]),
                                 "states_held": len(have), "n_wind_over_third": sum(1 for s_ in have if f[f"{s_}_ws"] >= 100 / 3)})
    g = A["q220"]["figures"]
    A["q220"]["sentence"] = ((("On average yes, but loosely" if abs(g['spearman']) < 0.3 else "Yes") if g['top10_mean_price'] < g['low_wind_mean_price'] else "No") + f": in 2025 the ten states that made the largest share of their power from wind ({', '.join(t10)}; {t10[0]} {f[f'{t10[0]}_ws']:.0f}%) paid homes on average ${g['top10_mean_price']:.0f} per MWh, "
                             f"against ${g['low_wind_mean_price']:.0f} in the {len(b10)} that made under 1% from wind ({', '.join(b10)})" + ("" if len(g['low_wind_l48']) == len(b10) else f"; ${g['low_wind_l48_mean_price']:.0f} leaving out Alaska and Hawaii") + f". The rank correlation of wind share and household price was {g['spearman']:+.2f} "
                             f"({g['spearman_l48']:+.2f} without Alaska and Hawaii). The table cannot say wind is the cause: a home's price also follows fuel, wires and state rules.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_m.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersM.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
