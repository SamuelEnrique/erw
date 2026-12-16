"""Chain 920, Part R, route 1: answer the twenty questions of questions_r.md (q301 to q320) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q301.csv to q320.csv,
their .py and .do files, and answersR.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_r.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(301, 321)]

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


CT = "America/Chicago"
MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
NE6 = ["CT", "MA", "ME", "NH", "RI", "VT"]


def median(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def eday(ts):
    return pd.to_datetime(ts, utc=True).dt.tz_convert(ET).dt.strftime("%Y-%m-%d")


def main():
    mm12 = lambda y: [f"{y}-{mm:02d}" for mm in range(1, 13)]
    # ================= shared reads: retail sales and customers (EIA-861M)
    T1 = "eia_retail_sales_monthly"
    rs = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    p_ = rs.entity.str.split(":", expand=True)
    rs = rs.assign(kind=p_[1], st=p_[2], sec=p_[3], m=rs.ts_utc.str[:7])
    SAL = {(r.st, r.sec, r.m): r for r in rs[rs.kind == "retail_sales"].itertuples()}
    CUS = {(r.st, r.sec, r.m): r for r in rs[rs.kind == "customers"].itertuples()}

    # ================= BM. The darkest days, and the year's weather
    T10 = "eia930_daily_demand"
    d0 = read(T10, usecols=["entity", "variable", "ts_utc", "value"])
    du = d0[(d0.entity == "eia930:US48") & (d0.variable == "demand_mwh")].assign(d=lambda x: x.ts_utc.str[:10]).drop_duplicates("d").set_index("d").sort_index()
    last_day = du.index.max()

    # ---------------- q301: the shortest day against the longest
    rows = []; spec = []; ys = []; wk = {}
    for y in range(2019, 2026):
        wj = [f"{y}-06-{k:02d}" for k in range(15, 22)]; wd = [f"{y}-12-{k:02d}" for k in range(15, 22)]
        if not all(d_ in du.index for d_ in wj + wd):
            continue
        ys.append(y)
        for d_ in wj:
            rows.append(row(T10, "eia930:US48", "demand_mwh", du.loc[d_].ts_utc, du.loc[d_].value, f"wj{y}", d_))
        for d_ in wd:
            rows.append(row(T10, "eia930:US48", "demand_mwh", du.loc[d_].ts_utc, du.loc[d_].value, f"wd{y}", d_))
        rows.append(row(T10, "eia930:US48", "demand_mwh", du.loc[wj[-1]].ts_utc, du.loc[wj[-1]].value, f"j{y}", wj[-1]))
        rows.append(row(T10, "eia930:US48", "demand_mwh", du.loc[wd[-1]].ts_utc, du.loc[wd[-1]].value, f"d{y}", wd[-1]))
        spec += [["mean", f"wj_{y}", f"wj{y}"], ["mean", f"wd_{y}", f"wd{y}"], ["pct", f"w_pct_{y}", f"wd_{y}", f"wj_{y}"],
                 ["val", f"j_{y}", f"j{y}"], ["val", f"d_{y}", f"d{y}"], ["pct", f"d_pct_{y}", f"d_{y}", f"j_{y}"]]
        wk[y] = (pd.Timestamp(wj[-1]).day_name(), pd.Timestamp(wd[-1]).day_name())
    ly = ys[-1]
    for d_ in du.index[du.index.str[:4] == str(ly)]:
        rows.append(row(T10, "eia930:US48", "demand_mwh", du.loc[d_].ts_utc, du.loc[d_].value, f"yr{ly}", d_))
    spec += [["mean", f"yr_{ly}", f"yr{ly}"], ["max", f"yrmax_{ly}", f"yr{ly}"], ["argmax", f"yrmax_day_{ly}", f"yr{ly}"], ["pct", f"wd_vs_yr_{ly}", f"wd_{ly}", f"yr_{ly}"]]
    f = answer("q301", "How much electricity does the country use on the shortest day of the year, against the longest?", "", spec, rows, [T10],
               "EIA-930 daily demand of the lower 48 states (US48, Eastern-time days), MWh. The shortest and longest days are taken as 21 December and 21 June; because a single day falls on a "
               "different weekday each year, the week ending on each (15 to 21 June, 15 to 21 December) is the comparison that holds. Years 2019 to 2025; December 2026 is not yet held. "
               "Demand follows heat and cold more than daylight: the lights are a small part of it.")
    g = A["q301"]["figures"]
    for y in ys:
        g[f"weekday_jun21_{y}"], g[f"weekday_dec21_{y}"] = wk[y]
    g["n_years_dec_week_less"] = sum(1 for y in ys if f[f"w_pct_{y}"] < 0); g["n_years"] = len(ys)
    g["median_w_pct"] = median([f[f"w_pct_{y}"] for y in ys])
    A["q301"]["sentence"] = (f"Less, not more: in the week to 21 December {ly} the lower 48 used {f[f'wd_{ly}'] / 1e6:.2f} million MWh a day, {f[f'w_pct_{ly}']:+.1f}% on the week to 21 June "
                             f"({f[f'wj_{ly}'] / 1e6:.2f} million). The December week used less in {g['n_years_dec_week_less']} of the {len(ys)} years {ys[0]} to {ly} "
                             f"(median {g['median_w_pct']:+.1f}%). On the days themselves in {ly}: 21 December ({wk[ly][1]}) {f[f'd_{ly}'] / 1e6:.2f} million, 21 June ({wk[ly][0]}) {f[f'j_{ly}'] / 1e6:.2f} million.")

    # ---------------- q302: the sun on last winter's coldest days, and what made up for it
    T12, T13 = "noaa_cpc_degree_days_daily", "eia930_region_fuel_hourly"
    cd = read(T12, usecols=["entity", "variable", "ts_utc", "value"])
    cd = cd.assign(d=lambda x: x.ts_utc.str[:10])
    cw = cd[(cd.entity == "cpc_dd:conus") & (cd.variable == "hdd") & (cd.d >= "2025-12-01") & (cd.d <= "2026-02-28")].drop_duplicates("d").sort_values("d")
    assert len(cw) == 90, len(cw)
    top = cw.value.max()
    cold = sorted(cw[cw.value >= top - 1].d)
    first = pd.Timestamp(cold[0])
    before = [(first - pd.Timedelta(days=k)).strftime("%Y-%m-%d") for k in range(7, 0, -1)]
    print("q302 coldest days", cold, "before", before[0], before[-1])
    lo = pd.Timestamp(before[0], tz=ET).tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ")
    hi = (pd.Timestamp(cold[-1], tz=ET) + pd.Timedelta(days=1)).tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ")
    parts = []
    for ch in read(T13, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        parts.append(ch[(ch.ts_utc >= lo) & (ch.ts_utc < hi)])
    rf = pd.concat(parts).drop_duplicates(["entity", "variable", "ts_utc"])
    rf["day"] = eday(rf.ts_utc)
    fuels = sorted(rf.variable.unique())
    days = before + cold
    cnt = rf.groupby(["entity", "day"]).size().unstack()
    keep = [e for e in cnt.index if all(cnt.loc[e].get(d_, 0) == 24 * len(fuels) for d_ in days)]
    drop = sorted(set(cnt.index) - set(keep))
    print("q302 fuels", fuels, "regions kept", len(keep), "dropped", drop)
    ds = rf[rf.entity.isin(keep)].groupby(["entity", "variable", "day"]).value.sum().reset_index()
    rows = []; spec = []
    for r in ds.itertuples():
        k = "c" if r.day in cold else "b"
        fu = r.variable.replace("net_generation_", "").replace("_mw", "")
        rows.append(row(T13, r.entity, "day_sum_" + r.variable.replace("_mw", "_mwh"), r.day + "T00:00:00Z", r.value, f"{fu}_{k}", r.day))
    for d_ in days:
        x = cw[cw.d == d_].iloc[0]
        rows.append(row(T12, x.entity, "hdd", x.ts_utc, x.value, "hdd_c" if d_ in cold else "hdd_b", d_))
    FU = [v.replace("net_generation_", "").replace("_mw", "") for v in fuels]
    for fu in FU:
        spec += [["sum", f"{fu}_b_sum", f"{fu}_b"], ["sum", f"{fu}_c_sum", f"{fu}_c"], ["scale", f"{fu}_b_day", f"{fu}_b_sum", 1 / len(before)], ["scale", f"{fu}_c_day", f"{fu}_c_sum", 1 / len(cold)],
                 ["diff", f"{fu}_chg_day", f"{fu}_c_day", f"{fu}_b_day"], ["pct", f"{fu}_pct", f"{fu}_c_day", f"{fu}_b_day"]]
    spec += [["mean", "hdd_cold", "hdd_c"], ["mean", "hdd_before", "hdd_b"]]
    f = answer("q302", "On last winter's coldest days, how much less power did the sun give the lower 48 than in the week before, and what made up for it?", "", spec, rows, [T12, T13],
               f"NOAA CPC heating degree days of the contiguous US pick the coldest days of December 2025 to February 2026 (those within one degree day of the most: {', '.join(cold)}); the week before is the seven days "
               f"before them. EIA-930 hourly net generation by source, summed over Eastern-time days, for the regions with every hour of every one of these days ({len(keep)} of {cnt.shape[0]}; "
               f"left out: {', '.join(d_.split(':')[1] for d_ in drop) or 'none'}). MWh a day on average. 'Storage' is the batteries' net output, negative while they charge.")
    g = A["q302"]["figures"]
    tot_b = sum(f[f"{fu}_b_day"] for fu in FU); tot_c = sum(f[f"{fu}_c_day"] for fu in FU)
    g.update({"cold_days": ",".join(cold), "before_days": ",".join(before), "regions_kept": ",".join(keep), "regions_dropped": ",".join(drop),
              "all_b_day": tot_b, "all_c_day": tot_c, "all_pct": (tot_c / tot_b - 1) * 100})
    up = sorted(FU, key=lambda fu: -f[f"{fu}_chg_day"])
    g["rank_by_change"] = ",".join(up)
    A["q302"]["sentence"] = (f"On {cold[0]} to {cold[-1]}, last winter's coldest days, the lower 48's solar plants made {f['solar_c_day'] / 1e3:,.0f} thousand MWh a day, {f['solar_pct']:+.0f}% on the week before "
                             f"({f['solar_b_day'] / 1e3:,.0f} thousand), while all power rose {g['all_pct']:+.0f}%. Gas made {f['natural_gas_chg_day'] / 1e3:+,.0f} thousand MWh a day more ({f['natural_gas_pct']:+.0f}%), "
                             f"coal {f['coal_chg_day'] / 1e3:+,.0f} thousand ({f['coal_pct']:+.0f}%), wind {f['wind_chg_day'] / 1e3:+,.0f} thousand ({f['wind_pct']:+.0f}%).")

    # ---------------- q303: days near the year's busiest
    rows = []; spec = []; nh = {}
    for y in ("2025", "2026"):
        x = du[du.index.str[:4] == y]
        mx = float(x.value.max())
        for d_, r in x.iterrows():
            rows.append(row(T10, "eia930:US48", "demand_mwh", r.ts_utc, r.value, f"d{y}", d_))
            if r.value >= 0.9 * mx:
                rows.append(row(T10, "eia930:US48", "demand_mwh", r.ts_utc, r.value, f"hi{y}", d_))
        spec += [["max", f"max_{y}", f"d{y}"], ["argmax", f"max_day_{y}", f"d{y}"], ["mean", f"mean_{y}", f"d{y}"], ["count", f"days_{y}", f"d{y}"],
                 ["count", f"hi_days_{y}", f"hi{y}"], ["share", f"mean_share_{y}", f"mean_{y}", f"max_{y}"], ["share", f"hi_share_{y}", f"hi_days_{y}", f"days_{y}"]]
    f = answer("q303", "For how many hours of 2026 did the lower 48 use more than 90% of its busiest hour?", "", spec, rows, [T10],
               f"Asked by the hour, answered by the day: the warehouse holds the lower 48's demand hour by hour in 2026 only from 26 August (eia930_all_demand), and the regional hourly table lacks demand "
               f"for five regions in 2026 (as q148 found), so the hours of the whole year are not held. EIA-930 daily demand of the lower 48 (US48, Eastern-time days), MWh: the days within 90% of the year's busiest day. "
               f"2026 to {last_day}; 2025 whole.")
    g = A["q303"]["figures"]
    hi26 = sorted(r["label"] for r in rows if r["role"] == "hi2026")
    g["hi_months_2026"] = {MON[int(m_) - 1]: sum(1 for d_ in hi26 if d_[5:7] == m_) for m_ in sorted(set(d_[5:7] for d_ in hi26))}
    A["q303"]["sentence"] = (f"Counted by the day: on {f['hi_days_2026']} of the {f['days_2026']} days of 2026 to {last_day} the lower 48 used more than 90% of the year's busiest day "
                             f"({f['max_day_2026']}, {f['max_2026'] / 1e6:.2f} million MWh), against {f['hi_days_2025']} of {f['days_2025']} in 2025. The average day used {f['mean_share_2026']:.0f}% of the busiest. "
                             "The hours of the whole year are not held.")

    # ---------------- q304: summer heat in cooling degree days
    rows = []; spec = []
    cc = cd[(cd.entity == "cpc_dd:conus") & (cd.variable == "cdd")].drop_duplicates("d")
    ddmax = cc.d.max()
    yrs = sorted(set(cc.d.str[:4]))
    for y in yrs:
        s_ = cc[(cc.d >= f"{y}-06-01") & (cc.d <= f"{y}-08-31")]
        if len(s_) != 92:
            continue
        for r in s_.itertuples():
            rows.append(row(T12, r.entity, "cdd", r.ts_utc, r.value, f"s{y}", r.d))
        t_ = cc[(cc.d >= f"{y}-01-01") & (cc.d.str[5:] <= ddmax[5:]) & (cc.d.str[:4] == y)]
        for r in t_.itertuples():
            rows.append(row(T12, r.entity, "cdd", r.ts_utc, r.value, f"t{y}", r.d))
        spec += [["sum", f"summer_{y}", f"s{y}"], ["count", f"summer_days_{y}", f"s{y}"], ["sum", f"ytd_{y}", f"t{y}"], ["count", f"ytd_days_{y}", f"t{y}"]]
    sy = sorted(set(r["role"][1:] for r in rows if r["role"][0] == "s"))
    for y in sy[:-1]:
        spec += [["pct", f"summer_pct_{sy[-1]}_{y}", f"summer_{sy[-1]}", f"summer_{y}"], ["pct", f"ytd_pct_{sy[-1]}_{y}", f"ytd_{sy[-1]}", f"ytd_{y}"]]
    f = answer("q304", "Was summer 2026 hotter than summer 2025, counted in cooling degree days, and than the summers before?", "", spec, rows, [T12],
               f"NOAA CPC daily cooling degree days of the contiguous US (population-weighted, base 65 degrees F). Summer is June to August. The table begins on 1 January 2024 and ends on {ddmax}, "
               "so only the summers of 2024, 2025 and 2026 can be set side by side; 'the summers before' 2024 are not held. The year to date runs 1 January to the table's last day in each year.")
    g = A["q304"]["figures"]
    g["summers"] = ",".join(sy); g["hottest_summer"] = max(sy, key=lambda y: f[f"summer_{y}"])
    A["q304"]["sentence"] = (f"Cooler: summer {sy[-1]} counted {f[f'summer_{sy[-1]}']:,.0f} cooling degree days across the contiguous US, {f[f'summer_pct_{sy[-1]}_{sy[-2]}']:+.1f}% on {sy[-2]} "
                             f"({f[f'summer_{sy[-2]}']:,.0f}) and {f[f'summer_pct_{sy[-1]}_{sy[0]}']:+.1f}% on {sy[0]} ({f[f'summer_{sy[0]}']:,.0f}). The hottest of the three was {g['hottest_summer']}. "
                             "Summers before 2024 are not held." if f[f"summer_pct_{sy[-1]}_{sy[-2]}"] < 0 else
                             f"Hotter: summer {sy[-1]} counted {f[f'summer_{sy[-1]}']:,.0f} cooling degree days across the contiguous US, {f[f'summer_pct_{sy[-1]}_{sy[-2]}']:+.1f}% on {sy[-2]} "
                             f"({f[f'summer_{sy[-2]}']:,.0f}) and {f[f'summer_pct_{sy[-1]}_{sy[0]}']:+.1f}% on {sy[0]} ({f[f'summer_{sy[0]}']:,.0f}). The hottest of the three was {g['hottest_summer']}. "
                             "Summers before 2024 are not held.")

    # ---------------- q305: New England's oil, by month (the hourly table holds no oil)
    T20 = "eia_state_generation_monthly"
    sg = read(T20, usecols=["entity", "variable", "ts_utc", "value"])
    sp = sg.entity.str.split(":", expand=True)
    sg = sg.assign(st=sp[2], fu=sp[3], m=sg.ts_utc.str[:7]).drop_duplicates(["st", "fu", "m"])
    rows = []; spec = []
    ne = sg[sg.st.isin(NE6) & sg.fu.isin(["PET", "ALL", "NG"]) & (sg.m >= "2024-01")]
    mons = sorted(m_ for m_ in set(ne.m) if all(((ne.st == s_) & (ne.fu == "ALL") & (ne.m == m_)).any() for s_ in NE6))
    for r in ne[ne.m.isin(mons)].itertuples():
        rows.append(row(T20, r.entity, "net_generation", r.ts_utc, r.value, f"{r.fu}_{r.m}", r.st))
    for m_ in mons:
        spec += [["sum", f"all_{m_}", f"ALL_{m_}"]]
        if any(x["role"] == f"PET_{m_}" for x in rows):
            spec += [["sum", f"pet_{m_}", f"PET_{m_}"], ["share", f"pet_share_{m_}", f"pet_{m_}", f"all_{m_}"]]
        if any(x["role"] == f"NG_{m_}" for x in rows):
            spec += [["sum", f"ng_{m_}", f"NG_{m_}"], ["share", f"ng_share_{m_}", f"ng_{m_}", f"all_{m_}"]]
    f = answer("q305", "On last winter's coldest days, how much of New England's power came from burning oil?", "", spec, rows, [T20, T13],
               "Asked by the day, answered by the month: EIA-930's hourly generation by source in the warehouse (eia930_region_fuel_hourly) holds coal, gas, nuclear, hydro, wind, solar, storage "
               "and 'other', and no oil column, so oil on a single day is not held. EIA's monthly net generation by state (EIA-923), the six New England states summed (CT, MA, ME, NH, RI, VT): "
               "oil ('PET', petroleum liquids and coke) over all sources. Power made in the six states, not what they use: they also buy from New York and Canada. Months with every state reported.")
    g = A["q305"]["figures"]
    ps_ = {m_: f[f"pet_share_{m_}"] for m_ in mons if f"pet_share_{m_}" in f}
    top3 = sorted(ps_, key=lambda m_: -ps_[m_])[:3]
    oth = [ps_[m_] for m_ in ps_ if m_[:4] == "2025"]
    g.update({"months": f"{mons[0]} to {mons[-1]}", "top_months": ",".join(top3), "median_share_2025": median(oth), "max_month": top3[0]})
    A["q305"]["sentence"] = (f"By the month: in January 2026, last winter's coldest month, oil made {f['pet_share_2026-01']:.1f}% of the electricity made in New England's six states "
                             f"({f['pet_2026-01'] / 1e3:,.0f} thousand MWh), against a median month of 2025 of {g['median_share_2025']:.2f}%; gas made {f['ng_share_2026-01']:.0f}%. "
                             f"The months with most oil since {mons[0][:4]}: {', '.join(f'{m_} ({ps_[m_]:.1f}%)' for m_ in top3)}. A single day is not held.")

    # ================= BN. Gas and electricity at home
    T4, T5, T6 = "eia_gas_prices_state_monthly", "eia_gas_consumption_state_monthly", "eia_gas_consumers_state_annual"
    gn = read(T6, usecols=["entity", "variable", "ts_utc", "value"]).assign(y=lambda x: x.ts_utc.str[:4])
    gn = gn[gn.variable == "residential_consumers"].assign(st=lambda x: x.entity.str.split(":").str[1].str[1:]).drop_duplicates(["entity", "y"])
    gn.loc[gn.entity == "eia_gas_consumers:NUS", "st"] = "US"
    ny = gn.y.max()

    # ---------------- q306: homes connecting to gas
    rows = []; spec = []
    y0 = str(int(ny) - 10)
    for r in gn[(gn.st == "US") & (gn.y >= "2004")].itertuples():
        rows.append(row(T6, r.entity, "residential_consumers", r.ts_utc, r.value, f"us_{r.y}", r.y))
    for r in gn[gn.st.isin(STATES) & gn.y.isin([y0, ny])].itertuples():
        rows.append(row(T6, r.entity, "residential_consumers", r.ts_utc, r.value, f"{r.st}_{r.y}", r.st))
    usy = sorted(set(r["label"] for r in rows if r["role"].startswith("us_")))
    for y in usy:
        spec += [["val", f"us_{y}", f"us_{y}"]]
    spec += [["pct", "us_pct_10y", f"us_{ny}", f"us_{y0}"], ["diff", "us_add_10y", f"us_{ny}", f"us_{y0}"], ["pct", "us_pct_1y", f"us_{ny}", f"us_{int(ny) - 1}"]]
    sts = [s_ for s_ in STATES if any(r["role"] == f"{s_}_{ny}" for r in rows) and any(r["role"] == f"{s_}_{y0}" for r in rows)]
    for s_ in sts:
        spec += [["val", f"{s_}_{y0}", f"{s_}_{y0}"], ["val", f"{s_}_{ny}", f"{s_}_{ny}"], ["pct", f"pct_{s_}", f"{s_}_{ny}", f"{s_}_{y0}"]]
    f = answer("q306", "Are more American homes connecting to natural gas each year, or fewer, and in which states did their number fall?", "", spec, rows, [T6],
               f"EIA, number of natural gas consumers, residential, by state, each year to {ny} (the newest held). A consumer is a gas account, not a person; the count does not say what the gas is used for "
               f"(heating, cooking or water). States compared {y0} and {ny}.")
    g = A["q306"]["figures"]
    fell = sorted([s_ for s_ in sts if f[f"pct_{s_}"] < 0], key=lambda s_: f[f"pct_{s_}"])
    grew = sorted(sts, key=lambda s_: -f[f"pct_{s_}"])
    down_years = [y for a, y in zip(usy, usy[1:]) if f[f"us_{y}"] < f[f"us_{a}"]]
    g.update({"states_fell": ",".join(fell), "n_fell": len(fell), "n_states": len(sts), "top_growth": ",".join(grew[:5]), "us_down_years": ",".join(down_years), "years": f"{usy[0]} to {usy[-1]}"})
    A["q306"]["sentence"] = (f"More: {f[f'us_{ny}'] / 1e6:.1f} million homes bought gas in {ny}, {f['us_pct_10y']:+.1f}% on {y0} ({f['us_add_10y'] / 1e6:+.1f} million) and {f['us_pct_1y']:+.1f}% on {int(ny) - 1}; "
                             + (f"the count fell in {len(down_years)} of the years {usy[1]} to {ny} ({', '.join(down_years)}). " if down_years else f"the count rose in every year from {usy[1]} to {ny}. ")
                             + (f"It fell in {len(fell)} of {len(sts)} states from {y0}: " + ", ".join(f"{s_} {f[f'pct_{s_}']:+.1f}%" for s_ in fell[:6]) + ". " if fell else f"It fell in no state from {y0}. ")
                             + f"Fastest growth: {grew[0]} {f[f'pct_{grew[0]}']:+.0f}%, {grew[1]} {f[f'pct_{grew[1]}']:+.0f}%.")

    # ---------------- q307: gas each home with gas burns in a year
    gc = read(T5, usecols=["entity", "variable", "ts_utc", "value"]).assign(m=lambda x: x.ts_utc.str[:7])
    gc = gc.assign(st=gc.entity.str.split(":").str[2].str[1:]).drop_duplicates(["entity", "m"])
    gc.loc[gc.entity.str.endswith(":NUS"), "st"] = "US"
    rows = []; spec = []
    vr = gc[(gc.variable == "consumption_residential") & (gc.m.str[:4] == ny)]
    ok = []
    for s_ in STATES + ["US"]:
        x = vr[vr.st == s_]; n_ = gn[(gn.st == s_) & (gn.y == ny)]
        if len(x) != 12 or len(n_) != 1:
            continue
        ok.append(s_)
        for r in x.itertuples():
            rows.append(row(T5, r.entity, "consumption_residential", r.ts_utc, r.value, f"v_{s_}", r.m))
        n0 = n_.iloc[0]
        rows.append(row(T6, n0.entity, "residential_consumers", n0.ts_utc, n0.value, f"n_{s_}", ny))
        spec += [["sum", f"mmcf_{s_}", f"v_{s_}"], ["val", f"n_{s_}", f"n_{s_}"], ["ratio", f"mmcf_per_{s_}", f"mmcf_{s_}", f"n_{s_}"], ["scale", f"mcf_per_{s_}", f"mmcf_per_{s_}", 1000]]
    f = answer("q307", "In which state does a home with gas burn the most gas in a year, and in which the least?", "", spec, rows, [T5, T6],
               f"EIA, natural gas delivered to residential consumers by state, the twelve months of {ny}, over the number of residential gas consumers of {ny}: thousand cubic feet (Mcf) a year for each. "
               "A consumer is an account; an apartment block on one meter counts once, which raises a state's figure. Heating, cooking and water heating together.")
    g = A["q307"]["figures"]
    rk = sorted([s_ for s_ in ok if s_ != "US"], key=lambda s_: -f[f"mcf_per_{s_}"])
    g.update({"rank": ",".join(rk), "n_states": len(rk), "ratio_top_bottom": f[f"mcf_per_{rk[0]}"] / f[f"mcf_per_{rk[-1]}"]})
    A["q307"]["sentence"] = (f"In {ny} a home with gas in {rk[0]} burned {f[f'mcf_per_{rk[0]}']:.0f} thousand cubic feet, the most, then {rk[1]} ({f[f'mcf_per_{rk[1]}']:.0f}) and {rk[2]} ({f[f'mcf_per_{rk[2]}']:.0f}); "
                             f"{rk[-1]} the least ({f[f'mcf_per_{rk[-1]}']:.0f}), then {rk[-2]} ({f[f'mcf_per_{rk[-2]}']:.0f}). The US: {f['mcf_per_US']:.0f}.")

    # ---------------- q308: businesses against homes, the price of gas
    gp = read(T4, usecols=["entity", "variable", "ts_utc", "value"]).assign(m=lambda x: x.ts_utc.str[:7])
    gp = gp.assign(st=gp.entity.str.split(":").str[2].str[1:]).drop_duplicates(["entity", "m"])
    gp.loc[gp.entity.str.endswith(":NUS"), "st"] = "US"
    py_ = "2025"
    rows = []; spec = []; okp = []
    for s_ in STATES + ["US"]:
        have = True
        for sec in ("residential", "commercial"):
            a_ = gp[(gp.st == s_) & (gp.variable == f"price_{sec}") & (gp.m.str[:4] == py_)]
            b_ = gc[(gc.st == s_) & (gc.variable == f"consumption_{sec}") & (gc.m.str[:4] == py_)]
            if len(a_) != 12 or len(b_) != 12:
                have = False
        if not have:
            continue
        okp.append(s_)
        for sec, k in (("residential", "r"), ("commercial", "c")):
            for r in gp[(gp.st == s_) & (gp.variable == f"price_{sec}") & (gp.m.str[:4] == py_)].itertuples():
                rows.append(row(T4, r.entity, f"price_{sec}", r.ts_utc, r.value, f"p{k}_{s_}", r.m))
            for r in gc[(gc.st == s_) & (gc.variable == f"consumption_{sec}") & (gc.m.str[:4] == py_)].itertuples():
                rows.append(row(T5, r.entity, f"consumption_{sec}", r.ts_utc, r.value, f"v{k}_{s_}", r.m))
        spec += [["mean", f"pr_mean_{s_}", f"pr_{s_}"], ["mean", f"pc_mean_{s_}", f"pc_{s_}"]]
    f = answer("q308", "Do businesses pay less than homes for natural gas, and in how many states?", "", spec, rows, [T4, T5],
               f"EIA, natural gas prices delivered to residential and commercial consumers by state, USD per thousand cubic feet, each month of {py_}; the year's price of each is weighted by that sector's "
               "own monthly volumes (figures 'wr' and 'wc'), since homes buy most of their gas in winter. Commercial is shops, offices, schools and hospitals; factories are industrial and not counted. "
               "A state whose price is withheld in any month is left out.")
    g = A["q308"]["figures"]
    by = {}
    for r in rows:
        by.setdefault(r["role"], {})[r["label"]] = r["value"]
    w_ = {}
    for s_ in okp:
        for k in ("r", "c"):
            p, v = by[f"p{k}_{s_}"], by[f"v{k}_{s_}"]
            w_[(s_, k)] = sum(p[m_] * v[m_] for m_ in p) / sum(v[m_] for m_ in p)
    st8 = [s_ for s_ in okp if s_ != "US"]
    less = [s_ for s_ in st8 if w_[(s_, "c")] < w_[(s_, "r")]]
    gap = {s_: (w_[(s_, "c")] / w_[(s_, "r")] - 1) * 100 for s_ in st8}
    g.update({"wr": {s_: w_[(s_, "r")] for s_ in okp}, "wc": {s_: w_[(s_, "c")] for s_ in okp}, "n_states": len(st8), "n_business_less": len(less),
              "states_business_more": ",".join(s_ for s_ in st8 if s_ not in less), "us_gap_pct": (w_[("US", "c")] / w_[("US", "r")] - 1) * 100,
              "median_gap_pct": median(list(gap.values())), "biggest_gap": min(gap, key=gap.get)})
    more = [s_ for s_ in st8 if s_ not in less]
    A["q308"]["sentence"] = (f"Yes: in {py_} businesses paid ${w_[('US', 'c')]:.2f} per thousand cubic feet of gas and homes ${w_[('US', 'r')]:.2f} ({g['us_gap_pct']:+.0f}%), each weighted by its own months. "
                             + (f"Businesses paid less in {len(less)} of the {len(st8)} states held (median {g['median_gap_pct']:+.0f}%); more in {', '.join(more)}." if more else
                                f"Businesses paid less in every one of the {len(st8)} states held (median {g['median_gap_pct']:+.0f}%)."))

    # ---------------- q309: the co-op home's bill against its price
    T19 = "eia861_utility_sales"
    us_ = read(T19, usecols=["entity", "variable", "ts_utc", "value", "node", "x_utility_number", "x_state", "x_part", "x_service_type", "x_ownership"])
    u25 = us_[us_.ts_utc.str.startswith("2025") & us_.variable.str.startswith("residential_")].copy()
    W = u25.pivot_table(index=["entity", "node", "x_utility_number", "x_state", "x_part", "x_service_type", "x_ownership"], columns="variable", values="value", aggfunc="first").reset_index()
    OWN = {"Investor Owned": "iou", "Cooperative": "coop"}
    bb = W[(W.x_service_type == "Bundled") & (W.x_part == "A") & W.x_ownership.isin(OWN) & W.residential_sales.notna() & W.residential_revenue.notna()
           & W.residential_customers.notna() & (W.residential_sales > 0) & (W.residential_customers > 0)]
    rows = []; spec = []
    for r in bb.itertuples():
        k = OWN[r.x_ownership]
        for v in ("residential_sales", "residential_revenue", "residential_customers"):
            rows.append(row(T19, r.entity, v, "2025-01-01T00:00:00Z", getattr(r, v), f"{v[12]}_{k}", f"{r.node}; {r.x_state}"))
            rows.append(row(T19, r.entity, v, "2025-01-01T00:00:00Z", getattr(r, v), f"{v[12]}_{k}_{r.x_state}", r.node))
    both = sorted(s_ for s_ in STATES if all(((bb.x_state == s_) & (bb.x_ownership == o)).any() for o in OWN))
    for k in OWN.values():
        for sfx in [""] + [f"_{s_}" for s_ in both]:
            spec += [["sum", f"s_{k}{sfx}", f"s_{k}{sfx}"], ["sum", f"r_{k}{sfx}", f"r_{k}{sfx}"], ["sum", f"c_{k}{sfx}", f"c_{k}{sfx}"],
                     ["ratio", f"usd_mwh_{k}{sfx}", f"r_{k}{sfx}", f"s_{k}{sfx}"], ["ratio", f"usd_cust_{k}{sfx}", f"r_{k}{sfx}", f"c_{k}{sfx}"],
                     ["scale", f"bill_month_{k}{sfx}", f"usd_cust_{k}{sfx}", 1 / 12], ["ratio", f"mwh_cust_{k}{sfx}", f"s_{k}{sfx}", f"c_{k}{sfx}"]]
    f = answer("q309", "Do homes of a co-op pay bigger electricity bills than other homes, although their kilowatt-hour is cheaper?", "", spec, rows, [T19],
               "EIA-861, 2025, residential, bundled service, co-ops against investor-owned utilities. The bill is a year's revenue over the number of residential customers, divided by 12: the average "
               "month, every charge included. Price is revenue over sales. The national figures mix states; the comparison that holds is within each state with both, given beside.")
    g = A["q309"]["figures"]
    cheap = [s_ for s_ in both if f[f"usd_mwh_coop_{s_}"] < f[f"usd_mwh_iou_{s_}"]]
    bigger = [s_ for s_ in both if f[f"bill_month_coop_{s_}"] > f[f"bill_month_iou_{s_}"]]
    both_ = [s_ for s_ in cheap if s_ in bigger]
    g.update({"states_both": ",".join(both), "n_both": len(both), "n_coop_cheaper_kwh": len(cheap), "n_coop_bigger_bill": len(bigger), "n_cheaper_and_bigger": len(both_),
              "states_cheaper_and_bigger": ",".join(both_), "use_ratio_us": f["mwh_cust_coop"] / f["mwh_cust_iou"]})
    A["q309"]["sentence"] = (f"Often, yes: in 2025 a co-op home paid {f['usd_mwh_coop'] / 10:.1f} cents a kWh against {f['usd_mwh_iou'] / 10:.1f} for an investor-owned utility's home, but used "
                             f"{f['mwh_cust_coop']:.1f} MWh in the year against {f['mwh_cust_iou']:.1f}, so its average month came to ${f['bill_month_coop']:.0f} against ${f['bill_month_iou']:.0f}. "
                             f"State by state, of the {len(both)} states with both, co-op homes had the cheaper kWh in {len(cheap)} and the bigger bill in {len(bigger)}; both at once in {len(both_)}.")

    # ================= BO. The plants of the years ahead
    T14, T15 = "eia860m_planned_generators", "eia860m_operating_generators"
    pl = read(T14); og = read(T15)
    vint = og.vintage.iloc[0]

    # ---------------- q310: gas plants, built and planned
    rows = []; spec = []
    ng_on = og[(og.energy_source == "NG") & og.operating_year.between(2021, 2026)]
    ng_pl = pl[(pl.energy_source == "NG") & pl.planned_operation_date.fillna("").str[:4].isin(["2027", "2028", "2029", "2030"])]
    for r in ng_on.itertuples():
        rows.append(row(T15, r.entity_id, "nameplate_mw", f"{int(r.operating_year)}-{int(r.operating_month):02d}-01T00:00:00Z", r.nameplate_mw, f"on{int(r.operating_year)}", f"{r.name}; {r.state}; {r.technology}"))
    for r in ng_pl.itertuples():
        y = r.planned_operation_date[:4]
        rows.append(row(T14, r.entity_id, "nameplate_mw", r.planned_operation_date[:7] + "-01T00:00:00Z", r.nameplate_mw, f"pl{y}", f"{r.name}; {r.state}; {r.technology}; {r.status}"))
        if r.status == "under_construction":
            rows.append(row(T14, r.entity_id, "nameplate_mw", r.planned_operation_date[:7] + "-01T00:00:00Z", r.nameplate_mw, f"uc{y}", f"{r.name}; {r.state}; {r.technology}"))
    for y in range(2021, 2027):
        spec += [["sum", f"on_{y}", f"on{y}"]]
    for y in range(2027, 2031):
        spec += [["sum", f"pl_{y}", f"pl{y}"], ["count", f"pl_units_{y}", f"pl{y}"]]
        if any(r["role"] == f"uc{y}" for r in rows):
            spec += [["sum", f"uc_{y}", f"uc{y}"]]
    f = answer("q310", "Is the country building new gas power plants again: how much gas capacity is planned for 2027 to 2030, against what switched on from 2021 to 2026?", "", spec, rows, [T15, T14],
               f"EIA-860M, vintage {vint}: units whose energy source is natural gas, nameplate MW. Switched on: units of the operating list that began in 2021 to 2026 (2026 to {vint}); units since retired are "
               "not in that list. Planned: units not yet running whose planned start, as the owner reported it, falls in 2027 to 2030, with those under construction. Plans slip and are dropped, and "
               "projects not yet reported to EIA are not in the list, so the later years are a floor of what may come and a ceiling of what is firm.")
    g = A["q310"]["figures"]
    on6 = sum(f[f"on_{y}"] for y in range(2021, 2027)); pl4 = sum(f[f"pl_{y}"] for y in range(2027, 2031))
    g.update({"on_2021_2026": on6, "pl_2027_2030": pl4, "uc_2027_2030": sum(f.get(f"uc_{y}", 0.0) for y in range(2027, 2031)),
              "pl_by_tech": {k: float(v) for k, v in ng_pl.groupby("technology").nameplate_mw.sum().sort_values(ascending=False).items()},
              "pl_by_state": {k: float(v) for k, v in ng_pl.groupby("state").nameplate_mw.sum().sort_values(ascending=False).head(6).items()}})
    pls = ", ".join("%d %.1f" % (y, f["pl_%d" % y] / 1e3) for y in range(2027, 2031))
    ons = ", ".join("%d %.1f" % (y, f["on_%d" % y] / 1e3) for y in range(2021, 2027))
    A["q310"]["sentence"] = (f"Owners have {pl4 / 1e3:.1f} GW of gas units planned for 2027 to 2030 ({pls} GW), {g['uc_2027_2030'] / 1e3:.1f} GW of it under construction, "
                             f"against {on6 / 1e3:.1f} GW switched on from 2021 to 2026 ({ons} GW; 2026 to {vint}).")

    # ---------------- q311: each state's power plant CO2 since 2010
    T21 = "eia_power_co2_state_annual"
    co = read(T21, usecols=["entity", "variable", "ts_utc", "value"]).assign(y=lambda x: x.ts_utc.str[:4])
    co = co[(co.variable == "co2") & co.entity.str.endswith(":ALL")].assign(st=lambda x: x.entity.str.split(":").str[1]).drop_duplicates(["entity", "y"])
    yl = co.y.max()
    rows = []; spec = []
    for r in co[co.y.isin(["2010", yl]) & co.st.isin(STATES + ["US"])].itertuples():
        rows.append(row(T21, r.entity, "co2", r.ts_utc, r.value, f"{r.st}_{r.y}", r.st))
    ok3 = [s_ for s_ in STATES + ["US"] if any(x["role"] == f"{s_}_2010" for x in rows) and any(x["role"] == f"{s_}_{yl}" for x in rows)]
    for s_ in ok3:
        spec += [["val", f"t_{s_}_2010", f"{s_}_2010"], ["val", f"t_{s_}_{yl}", f"{s_}_{yl}"], ["pct", f"pct_{s_}", f"t_{s_}_{yl}", f"t_{s_}_2010"], ["diff", f"chg_{s_}", f"t_{s_}_{yl}", f"t_{s_}_2010"]]
    f = answer("q311", "Which state's power plants cut their CO2 the most since 2010, and did any put out more?", "", spec, rows, [T21],
               f"EIA, CO2 from the electric power sector by state (every fuel), metric tons, 2010 against {yl}, the newest year held. A state's own plants: power it buys from a neighbour is counted where it is made, "
               "so a state that closed plants and imports more looks cleaner than its use is.")
    g = A["q311"]["figures"]
    s3 = [s_ for s_ in ok3 if s_ != "US"]
    rp = sorted(s3, key=lambda s_: f[f"pct_{s_}"]); ra = sorted(s3, key=lambda s_: f[f"chg_{s_}"])
    up = [s_ for s_ in s3 if f[f"pct_{s_}"] > 0]
    g.update({"rank_pct": ",".join(rp), "rank_tons": ",".join(ra), "states_up": ",".join(sorted(up, key=lambda s_: -f[f"pct_{s_}"])), "n_up": len(up), "n_states": len(s3)})
    A["q311"]["sentence"] = (f"From 2010 to {yl} the country's power plants cut their CO2 by {-f['pct_US']:.0f}% ({-f['chg_US'] / 1e6:,.0f} million tons)."
                             f" By share, {rp[0]} cut most ({f[f'pct_{rp[0]}']:+.0f}%), "
                             f"then {rp[1]} ({f[f'pct_{rp[1]}']:+.0f}%) and {rp[2]} ({f[f'pct_{rp[2]}']:+.0f}%); by tons, {ra[0]} ({f[f'chg_{ra[0]}'] / 1e6:+,.0f} million). "
                             + (f"{len(up)} put out more: " + ", ".join(f"{s_} {f[f'pct_{s_}']:+.0f}%" for s_ in sorted(up, key=lambda s_: -f[f'pct_{s_}'])[:5]) + "." if up else "None put out more."))

    # ---------------- q312: Texas's batteries against its coal, hour by hour
    parts = []
    for ch in read(T13, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        parts.append(ch[(ch.entity == "eia930:TEX") & ch.variable.isin(["net_generation_storage_mw", "net_generation_coal_mw"]) & (ch.ts_utc >= "2025-01-01T06:00:00Z")])
    tx = pd.concat(parts).drop_duplicates(["variable", "ts_utc"])
    tx["y"] = pd.to_datetime(tx.ts_utc, utc=True).dt.tz_convert(CT).dt.strftime("%Y")
    pv = tx.pivot(index="ts_utc", columns="variable", values="value").dropna()
    yy = pd.to_datetime(pd.Series(pv.index), utc=True).dt.tz_convert(CT).dt.strftime("%Y").values
    pv["y"] = yy
    rows = []; spec = []
    for y in ("2025", "2026"):
        x = pv[pv.y == y]
        for ts, r in x.iterrows():
            rows.append(row(T13, "eia930:TEX", "net_generation_storage_mw", ts, r.net_generation_storage_mw, f"st{y}", ts))
            rows.append(row(T13, "eia930:TEX", "net_generation_coal_mw", ts, r.net_generation_coal_mw, f"co{y}", ts))
            if r.net_generation_storage_mw > r.net_generation_coal_mw:
                rows.append(row(T13, "eia930:TEX", "net_generation_storage_mw", ts, r.net_generation_storage_mw, f"win{y}", ts))
        spec += [["count", f"hours_{y}", f"st{y}"], ["count", f"win_{y}", f"win{y}"], ["share", f"win_share_{y}", f"win_{y}", f"hours_{y}"],
                 ["mean", f"coal_mean_{y}", f"co{y}"], ["min", f"coal_min_{y}", f"co{y}"], ["max", f"st_max_{y}", f"st{y}"], ["argmax", f"st_max_at_{y}", f"st{y}"]]
    f = answer("q312", "For how many hours of 2026 did Texas's grid batteries give more power than its coal plants?", "", spec, rows, [T13],
               f"EIA-930 hourly net generation of EIA's Texas region (ERCOT's area), batteries ('storage', net of charging) against coal, MW, Central-time years; hours with both reported. "
               f"2026 to {pv.index.max()[:13]} UTC.")
    g = A["q312"]["figures"]
    w26 = [r["label"] for r in rows if r["role"] == "win2026"]
    g["win_months_2026"] = {MON[int(m_) - 1]: sum(1 for t in w26 if pd.Timestamp(t).tz_convert(CT).strftime("%m") == m_) for m_ in sorted(set(pd.Timestamp(t).tz_convert(CT).strftime("%m") for t in w26))}
    A["q312"]["sentence"] = (f"For {f['win_2026']:,} of the {f['hours_2026']:,} hours of 2026 held ({f['win_share_2026']:.1f}%), Texas's batteries gave more power than its coal plants, against {f['win_2025']:,} "
                             f"of {f['hours_2025']:,} in 2025. Coal still averaged {f['coal_mean_2026'] / 1e3:.1f} GW an hour; the batteries' best hour was {f['st_max_2026'] / 1e3:.1f} GW.")

    # ================= BP. Trains, and the world
    # ---------------- q313: trains, subways and trams
    rows = []; spec = []
    yt = "2025"
    tst = []
    for s_ in STATES + ["US"]:
        ks = [(s_, "TRA", m_) for m_ in mm12(yt)]
        if all(k in SAL for k in ks):
            tst.append(s_)
            for k in ks:
                r = SAL[k]; rows.append(row(T1, r.entity, "retail_sales", r.ts_utc, r.value, f"tra_{s_}", k[2]))
            spec += [["sum", f"tra_{s_}", f"tra_{s_}"]]
    for sec in ("ALL", "RES"):
        for m_ in mm12(yt):
            r = SAL[("US", sec, m_)]; rows.append(row(T1, r.entity, "retail_sales", r.ts_utc, r.value, f"us_{sec}", m_))
        spec += [["sum", f"us_{sec}", f"us_{sec}"]]
    spec += [["share", "tra_share_us", "tra_US", "us_ALL"], ["share", "tra_vs_res", "tra_US", "us_RES"]]
    f = answer("q313", "How much electricity do the country's trains, subways and trams buy, and in which states?", "", spec, rows, [T1],
               f"EIA-861M, retail sales to the transportation sector (electrified rail: subways, commuter and light rail, trams), MWh, {yt}, by state. Electric cars charged at home or at a business are "
               "counted in those sectors, not here. A state with no sales row in any month is left out.")
    g = A["q313"]["figures"]
    rk = sorted([s_ for s_ in tst if s_ != "US" and f[f"tra_{s_}"] > 0], key=lambda s_: -f[f"tra_{s_}"])
    g.update({"rank": ",".join(rk), "n_states_with": len(rk), "top_share": f[f"tra_{rk[0]}"] / f["tra_US"] * 100})
    A["q313"]["sentence"] = (f"Very little: in {yt} trains, subways and trams bought {f['tra_US'] / 1e6:.1f} million MWh, {f['tra_share_us']:.2f}% of all electricity sold ({f['tra_vs_res']:.1f}% of what homes bought). "
                             f"{rk[0]} bought {g['top_share']:.0f}% of it ({f[f'tra_{rk[0]}'] / 1e6:.1f} million MWh), then {rk[1]} and {rk[2]}; {len(rk)} states and DC counted any.")

    # ---------------- q314 and q316: wind and sun abroad
    T22 = "eia_world_electricity_annual"
    we = read(T22, usecols=["entity", "variable", "ts_utc", "value", "node", "x_area"])
    we = we[(we.variable == "generation")].assign(y=lambda x: x.ts_utc.str[:4], c=lambda x: x.entity.str.split(":").str[1], p=lambda x: x.entity.str.split(":").str[2]).drop_duplicates(["entity", "y"])
    yw = "2024"
    cw_ = we[(we.x_area == "country") & (we.y == yw) & we.p.isin(["2", "37"])]
    tot = cw_[cw_.p == "2"].set_index("c")
    big = sorted(c for c in tot.index if tot.loc[c].value >= 10e6)
    rows = []; spec = []
    for r in cw_[cw_.c.isin(big)].itertuples():
        rows.append(row(T22, r.entity, "generation", r.ts_utc, r.value, f"{'all' if r.p == '2' else 'wind'}_{r.c}", r.node))
    wb = [c for c in big if any(x["role"] == f"wind_{c}" for x in rows)]
    for c in wb:
        spec += [["val", f"all_{c}", f"all_{c}"], ["val", f"wind_{c}", f"wind_{c}"], ["share", f"wind_share_{c}", f"wind_{c}", f"all_{c}"]]
    f = answer("q314", "Which country gets the largest share of its electricity from the wind, and where does the US rank?", "", spec, rows, [T22],
               f"EIA International Energy Statistics, {yw} (the newest year held), net generation by country: wind over all electricity. Countries that made at least 10 million MWh in {yw} "
               f"({len(big)}), so that a small island's few turbines do not lead. Made in the country, not used there.")
    g = A["q314"]["figures"]
    nm = {r.c: r.node.split(",")[0] for r in cw_[cw_.p == "2"].itertuples()}
    rk = sorted(wb, key=lambda c: -f[f"wind_share_{c}"])
    g.update({"rank": ",".join(rk), "names": {c: nm[c] for c in rk[:10]}, "us_rank": rk.index("USA") + 1, "n": len(rk),
              "rank_by_mwh": ",".join(sorted(wb, key=lambda c: -f[f"wind_{c}"])[:5])})
    top5 = ", ".join(f"{nm[c]} {f[f'wind_share_{c}']:.0f}%" for c in rk[:5])
    A["q314"]["sentence"] = (f"In {yw}, of the {len(rk)} countries that made at least 10 million MWh, {nm[rk[0]]} got the largest share of its electricity from the wind: {top5}. "
                             f"Germany {f['wind_share_DEU']:.0f}%. The US ranked {g['us_rank']} with {f['wind_share_USA']:.1f}%, though it made the second most wind power of any country after {nm[g['rank_by_mwh'].split(',')[0]]}."
                             if g["rank_by_mwh"].split(",")[1] == "USA" else
                             f"In {yw}, of the {len(rk)} countries that made at least 10 million MWh, {nm[rk[0]]} got the largest share of its electricity from the wind: {top5}. "
                             f"Germany {f['wind_share_DEU']:.0f}%. The US ranked {g['us_rank']} with {f['wind_share_USA']:.1f}%.")

    rows = []; spec = []
    sol = we[(we.x_area == "country") & we.c.isin(["CHN", "USA"]) & we.p.isin(["116", "2"]) & we.y.isin(["2015", yw])]
    for r in sol.itertuples():
        rows.append(row(T22, r.entity, "generation", r.ts_utc, r.value, f"{'sun' if r.p == '116' else 'all'}_{r.c}_{r.y}", r.node))
    for y in ("2015", yw):
        for c in ("CHN", "USA"):
            spec += [["val", f"sun_{c}_{y}", f"sun_{c}_{y}"], ["val", f"all_{c}_{y}", f"all_{c}_{y}"], ["share", f"sun_share_{c}_{y}", f"sun_{c}_{y}", f"all_{c}_{y}"]]
        spec += [["ratio", f"chn_over_usa_{y}", f"sun_CHN_{y}", f"sun_USA_{y}"]]
    f = answer("q316", "Does China make more electricity from the sun than the US, and by how much?", "", spec, rows, [T22],
               f"EIA International Energy Statistics, net generation from solar (EIA's product 116), China against the United States, 2015 and {yw}, the newest year held. EIA's solar includes rooftops "
               "where the country reports them; the two countries' coverage of small panels may differ.")
    A["q316"]["sentence"] = (f"Yes, by far: in {yw} China made {f[f'sun_CHN_{yw}'] / 1e6:,.0f} million MWh from the sun, {f[f'chn_over_usa_{yw}']:.1f} times the US's {f[f'sun_USA_{yw}'] / 1e6:,.0f} million "
                             f"({f[f'sun_share_CHN_{yw}']:.1f}% of China's electricity, {f[f'sun_share_USA_{yw}']:.1f}% of the US's). In 2015 it was {f['chn_over_usa_2015']:.1f} times.")

    # ---------------- q315: natural gas production by country
    T23 = "eia_world_oil_gas_annual"
    wg = read(T23, usecols=["entity", "variable", "ts_utc", "value", "node", "x_area"])
    wg = wg[(wg.variable == "production") & wg.entity.str.endswith(":26")].assign(y=lambda x: x.ts_utc.str[:4], c=lambda x: x.entity.str.split(":").str[1]).drop_duplicates(["entity", "y"])
    world = wg[wg.node.str.startswith("World,")]
    yg = max(y for y in sorted(set(wg.y)) if ((wg.c == "USA") & (wg.y == y)).any() and ((wg.c == "RUS") & (wg.y == y)).any() and (world.y == y).any())
    rows = []; spec = []
    for r in wg[(wg.x_area == "country") & (wg.y.isin([yg, "2005"]))].itertuples():
        rows.append(row(T23, r.entity, "production", r.ts_utc, r.value, f"g_{r.c}_{r.y}", r.node))
    for r in world[world.y.isin([yg, "2005"])].itertuples():
        rows.append(row(T23, r.entity, "production", r.ts_utc, r.value, f"w_{r.y}", r.node))
    for y in (yg, "2005"):
        spec += [["val", f"usa_{y}", f"g_USA_{y}"], ["val", f"rus_{y}", f"g_RUS_{y}"], ["val", f"world_{y}", f"w_{y}"], ["ratio", f"usa_over_rus_{y}", f"usa_{y}", f"rus_{y}"],
                 ["share", f"usa_share_{y}", f"usa_{y}", f"world_{y}"], ["share", f"rus_share_{y}", f"rus_{y}", f"world_{y}"]]
    f = answer("q315", "Does the US produce more natural gas than any other country, and how much more than Russia?", "", spec, rows, [T23],
               f"EIA International Energy Statistics, dry natural gas production by country, billion cubic feet, {yg} (the newest year with the US, Russia and the world held) and 2005.")
    g = A["q315"]["figures"]
    cy = sorted(set(r["role"][2:-5] for r in rows if r["role"].startswith("g_") and r["role"].endswith(yg)), key=lambda c: -next(x["value"] for x in rows if x["role"] == f"g_{c}_{yg}"))
    nm2 = {r["role"][2:-5]: r["label"].split(",")[0] for r in rows if r["role"].startswith("g_")}
    g.update({"rank": ",".join(cy[:6]), "names": {c: nm2[c] for c in cy[:6]}, "rank_2005": ",".join(sorted(set(r["role"][2:-5] for r in rows if r["role"].startswith("g_") and r["role"].endswith("2005")),
                                                                                                       key=lambda c: -next(x["value"] for x in rows if x["role"] == f"g_{c}_2005"))[:3])})
    A["q315"]["sentence"] = (f"Yes: in {yg} the US produced {f[f'usa_{yg}'] / 1e3:,.1f} trillion cubic feet of dry natural gas, {f[f'usa_share_{yg}']:.0f}% of the world's and {f[f'usa_over_rus_{yg}']:.2f} times Russia's "
                             f"({f[f'rus_{yg}'] / 1e3:,.1f} trillion, {f[f'rus_share_{yg}']:.0f}%); next came {nm2[cy[2]]} and {nm2[cy[3]]}. In 2005 Russia produced more ({f['usa_over_rus_2005']:.2f}).")

    # ================= BQ. The year's end, at home and on the road
    # ---------------- q317: hours without power, by large utility
    T24 = "eia861_utility_reliability"
    rl = read(T24, usecols=["entity", "variable", "ts_utc", "value", "node", "x_state"])
    yr_ = rl.ts_utc.str[:4].max()
    rl = rl[rl.ts_utc.str.startswith(yr_) & rl.variable.isin(["ieee_customers", "ieee_saidi_with_med", "ieee_saidi_without_med"])]
    pv = rl.pivot_table(index=["entity", "node", "x_state"], columns="variable", values="value", aggfunc="first").reset_index()
    lg = pv[(pv.ieee_customers >= 500000) & pv.ieee_saidi_with_med.notna()]
    rows = []; spec = []
    for r in lg.itertuples():
        rows.append(row(T24, r.entity, "ieee_saidi_with_med", f"{yr_}-01-01T00:00:00Z", r.ieee_saidi_with_med, "saidi", f"{r.node}; {r.x_state}"))
        rows.append(row(T24, r.entity, "ieee_customers", f"{yr_}-01-01T00:00:00Z", r.ieee_customers, "cust", f"{r.node}; {r.x_state}"))
        if pd.notna(r.ieee_saidi_without_med):
            rows.append(row(T24, r.entity, "ieee_saidi_without_med", f"{yr_}-01-01T00:00:00Z", r.ieee_saidi_without_med, "saidi_wo", f"{r.node}; {r.x_state}"))
    spec = [["max", "saidi_max", "saidi"], ["argmax", "saidi_max_at", "saidi"], ["min", "saidi_min", "saidi"], ["argmin", "saidi_min_at", "saidi"], ["count", "n_large", "saidi"],
            ["max", "saidi_wo_max", "saidi_wo"], ["argmax", "saidi_wo_max_at", "saidi_wo"]]
    f = answer("q317", "Which large utility's customers spent the most hours without power in 2025?", "", spec, rows, [T24],
               f"EIA-861, reliability, {yr_}: SAIDI by the IEEE standard, the average customer's minutes without power in the year, with major event days (big storms) and without. A large utility here "
               "is a utility's service in one state with at least 500,000 customers; a utility serving several states counts each apart. Only utilities that report by the IEEE standard are in it.")
    g = A["q317"]["figures"]
    srt = sorted([r for r in rows if r["role"] == "saidi"], key=lambda r: -r["value"])
    g["top5"] = {r["label"]: r["value"] / 60 for r in srt[:5]}; g["bottom3"] = {r["label"]: r["value"] / 60 for r in srt[-3:]}
    g["median_hours"] = median([r["value"] for r in srt]) / 60
    nm_ = lambda r: r["label"].split("; ")[0] + " (" + r["label"].split("; ")[-1] + ")"
    s50 = [r for r in srt if r["label"].split("; ")[-1] in STATES]
    A["q317"]["sentence"] = (f"In {yr_}, of the {f['n_large']} large utilities' services (500,000 customers or more in a state or territory), the customers of {nm_(srt[0])} were without power the longest: "
                             f"{srt[0]['value'] / 60:.1f} hours on average, storms included. In the states: {nm_(s50[0])} {s50[0]['value'] / 60:.1f} hours, {nm_(s50[1])} {s50[1]['value'] / 60:.1f}, "
                             f"{nm_(s50[2])} {s50[2]['value'] / 60:.1f}. The median was {g['median_hours']:.1f} hours; the least, {nm_(srt[-1])}, {srt[-1]['value'] / 60:.1f}.")

    # ---------------- q318: homes buying less than in 2010
    rows = []; spec = []; okr = []
    for s_ in STATES + ["US"]:
        k10 = [(s_, "RES", m_) for m_ in mm12(2010)]; k25 = [(s_, "RES", m_) for m_ in mm12(2025)]
        if not all(k in SAL and k in CUS for k in k10 + k25):
            continue
        okr.append(s_)
        for y, ks in (("2010", k10), ("2025", k25)):
            for k in ks:
                a, b = SAL[k], CUS[k]
                rows.append(row(T1, a.entity, "retail_sales", a.ts_utc, a.value, f"s_{s_}_{y}", k[2]))
                rows.append(row(T1, b.entity, "customers", b.ts_utc, b.value, f"c_{s_}_{y}", k[2]))
            spec += [["sum", f"mwh_{s_}_{y}", f"s_{s_}_{y}"], ["mean", f"acc_{s_}_{y}", f"c_{s_}_{y}"], ["ratio", f"per_{s_}_{y}", f"mwh_{s_}_{y}", f"acc_{s_}_{y}"]]
        spec += [["pct", f"pct_{s_}", f"mwh_{s_}_2025", f"mwh_{s_}_2010"], ["pct", f"per_pct_{s_}", f"per_{s_}_2025", f"per_{s_}_2010"]]
        k15 = [(s_, "RES", m_) for m_ in mm12(2015)]
        if s_ != "US" and all(k in SAL and k in CUS for k in k15):
            for k in k15:
                a, b = SAL[k], CUS[k]
                rows.append(row(T1, a.entity, "retail_sales", a.ts_utc, a.value, f"s_{s_}_2015", k[2]))
                rows.append(row(T1, b.entity, "customers", b.ts_utc, b.value, f"c_{s_}_2015", k[2]))
            spec += [["sum", f"mwh_{s_}_2015", f"s_{s_}_2015"], ["mean", f"acc_{s_}_2015", f"c_{s_}_2015"], ["ratio", f"per_{s_}_2015", f"mwh_{s_}_2015", f"acc_{s_}_2015"],
                     ["pct", f"per_pct15_{s_}", f"per_{s_}_2025", f"per_{s_}_2015"]]
    # the US each year from the first with every month held: use a home, and the year's bill a home (the price weighted by each month's sales)
    T8 = "eia_retail_electricity_prices"
    ep = read(T8, usecols=["entity", "variable", "ts_utc", "value"])
    ep = ep[ep.entity == "eia:retail_price:US:RES"].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates("m").set_index("m")
    yus = [y for y in range(2001, 2026) if all(("US", "RES", m_) in SAL and ("US", "RES", m_) in CUS and CUS[("US", "RES", m_)].value > 0 and m_ in ep.index for m_ in mm12(y))]
    for y in yus:
        if y in (2010, 2025):
            continue
        for m_ in mm12(y):
            a, b = SAL[("US", "RES", m_)], CUS[("US", "RES", m_)]
            rows.append(row(T1, a.entity, "retail_sales", a.ts_utc, a.value, f"s_US_{y}", m_))
            rows.append(row(T1, b.entity, "customers", b.ts_utc, b.value, f"c_US_{y}", m_))
        spec += [["sum", f"mwh_US_{y}", f"s_US_{y}"], ["mean", f"acc_US_{y}", f"c_US_{y}"], ["ratio", f"per_US_{y}", f"mwh_US_{y}", f"acc_US_{y}"]]
    for y in yus:
        for m_ in mm12(y):
            e0 = ep.loc[m_]; rows.append(row(T8, "eia:retail_price:US:RES", "retail_price", e0.ts_utc, e0.value, f"p_US_{y}", m_))
    f = answer("q318", "In how many states do homes buy less electricity than in 2010?", "", spec, rows, [T1],
               "EIA-861M, residential retail sales and accounts by state, the twelve months of 2010 against 2025, and 2015 by state; the US each year with every month held, with the year's bill a home "
               "(each month's sales times its price, over the year's average accounts) and the price weighted by sales (figures cents_US_ and bill_US_). The total moves with the number of homes and with the weather of each year "
               "(2010 had a hot summer and a cold winter in much of the country); each home's use is the total over the year's average number of accounts.")
    g = A["q318"]["figures"]
    byr = {}
    for x in rows:
        byr.setdefault(x["role"], {})[x["label"]] = x["value"]
    for y in yus:
        sv, pv_ = byr[f"s_US_{y}"], byr[f"p_US_{y}"]
        g[f"cents_US_{y}"] = sum(sv[m_] * pv_[m_] for m_ in sv) / sum(sv.values()) / 10
        g[f"bill_US_{y}"] = sum(sv[m_] * pv_[m_] for m_ in sv) / f[f"acc_US_{y}"]
    g["years_us"] = f"{yus[0]} to {yus[-1]}"
    g["per_min_year"] = min(yus, key=lambda y: f[f"per_US_{y}"]); g["per_max_year"] = max(yus, key=lambda y: f[f"per_US_{y}"])
    p15 = [s_ for s_ in STATES if f"per_pct15_{s_}" in f]
    g["n_less_per_home_2015"] = sum(1 for s_ in p15 if f[f"per_pct15_{s_}"] < 0); g["n_states_2015"] = len(p15)
    s8 = [s_ for s_ in okr if s_ != "US"]
    less = sorted([s_ for s_ in s8 if f[f"pct_{s_}"] < 0], key=lambda s_: f[f"pct_{s_}"])
    lessp = [s_ for s_ in s8 if f[f"per_pct_{s_}"] < 0]
    g.update({"states_less": ",".join(less), "n_less": len(less), "n_states": len(s8), "n_less_per_home": len(lessp), "states_more_per_home": ",".join(s_ for s_ in s8 if s_ not in lessp)})
    A["q318"]["sentence"] = (f"In {len(less)} of {len(s8)} (states and DC), homes bought less electricity in 2025 than in 2010" + (f", most in {less[0]} ({f[f'pct_{less[0]}']:+.0f}%)" if less else "")
                             + f"; the US {f['pct_US']:+.0f}%. Each home used less in {len(lessp)}: the US {f['per_pct_US']:+.0f}% ({f['per_US_2010']:.1f} MWh a home in 2010, {f['per_US_2025']:.1f} in 2025).")

    # ---------------- q319: jet fuel by month
    T25 = "eia_product_supplied_monthly"
    jf = read(T25, usecols=["entity", "variable", "ts_utc", "value"])
    jf = jf[jf.entity == "eia_product_supplied:MKJUPUS2"].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates("m").set_index("m").sort_index()
    rows = []; spec = []; yj = []
    for y in range(2017, 2026):
        ks = mm12(y)
        if not all(k in jf.index for k in ks):
            continue
        yj.append(y)
        for k in ks:
            rows.append(row(T25, "eia_product_supplied:MKJUPUS2", "product_supplied_per_day", jf.loc[k].ts_utc, jf.loc[k].value, f"y{y}", k))
            rows.append(row(T25, "eia_product_supplied:MKJUPUS2", "product_supplied_per_day", jf.loc[k].ts_utc, jf.loc[k].value, f"m{y}_{k[5:]}", k))
        spec += [["mean", f"avg_{y}", f"y{y}"], ["max", f"max_{y}", f"y{y}"], ["argmax", f"max_m_{y}", f"y{y}"], ["val", f"dec_{y}", f"m{y}_12"], ["val", f"jul_{y}", f"m{y}_07"],
                 ["pct", f"dec_vs_avg_{y}", f"dec_{y}", f"avg_{y}"], ["pct", f"dec_vs_jul_{y}", f"dec_{y}", f"jul_{y}"]]
    f = answer("q319", "Do American planes burn more jet fuel in December, the month of holiday flights, than in an ordinary month?", "", spec, rows, [T25],
               "EIA, US product supplied of kerosene-type jet fuel, thousand barrels a day, by month (product supplied is the fuel that leaves the country's refineries, terminals and imports for use: "
               "a measure of use, airlines' and the military's together). Each complete year from 2017; 2020 and 2021 were the pandemic's.")
    g = A["q319"]["figures"]
    rk_ = {}
    for y in yj:
        mv = sorted(mm12(y), key=lambda k: -jf.loc[k].value)
        rk_[y] = mv.index(f"{y}-12") + 1
    g.update({"dec_rank": rk_, "peak_months": {y: f[f"max_m_{y}"] for y in yj}, "n_years_dec_above_avg": sum(1 for y in yj if f[f"dec_vs_avg_{y}"] > 0), "n_years": len(yj)})
    ly2 = yj[-1]
    A["q319"]["sentence"] = (f"A little more than an average month, less than summer: in {ly2} planes used {f[f'dec_{ly2}']:,.0f} thousand barrels of jet fuel a day in December, {f[f'dec_vs_avg_{ly2}']:+.1f}% on the year's "
                             f"average month and {f[f'dec_vs_jul_{ly2}']:+.1f}% on July; December ranked {rk_[ly2]} of 12 and the busiest month was {f[f'max_m_{ly2}']}. December beat the year's average in "
                             f"{g['n_years_dec_above_avg']} of the {len(yj)} years {yj[0]} to {ly2}." if f[f"dec_vs_avg_{ly2}"] > 0 and f[f"dec_vs_jul_{ly2}"] < 0 else
                             f"In {ly2} planes used {f[f'dec_{ly2}']:,.0f} thousand barrels of jet fuel a day in December, {f[f'dec_vs_avg_{ly2}']:+.1f}% on the year's average month and "
                             f"{f[f'dec_vs_jul_{ly2}']:+.1f}% on July; December ranked {rk_[ly2]} of 12 and the busiest month was {f[f'max_m_{ly2}']}. December beat the year's average in "
                             f"{g['n_years_dec_above_avg']} of the {len(yj)} years {yj[0]} to {ly2}.")

    # ---------------- q320: rooftop panels against what homes use
    rows = []; spec = []; okd = []
    for s_ in STATES + ["US"]:
        x = sg[(sg.st == s_) & (sg.fu == "DPV") & (sg.m.str[:4] == "2025")]
        ks = [(s_, "RES", m_) for m_ in mm12(2025)]
        if len(x) != 12 or not all(k in SAL for k in ks):
            continue
        okd.append(s_)
        for r in x.itertuples():
            rows.append(row(T20, r.entity, "net_generation", r.ts_utc, r.value, f"dpv_{s_}", r.m))
        for k in ks:
            a = SAL[k]; rows.append(row(T1, a.entity, "retail_sales", a.ts_utc, a.value, f"res_{s_}", k[2]))
        spec += [["sum", f"dpv_{s_}", f"dpv_{s_}"], ["sum", f"res_{s_}", f"res_{s_}"], ["share", f"share_{s_}", f"dpv_{s_}", f"res_{s_}"]]
    f = answer("q320", "How much of what American homes use do their own rooftop panels make, state by state?", "", spec, rows, [T20, T1],
               "EIA's estimate of small-scale solar generation by state (EIA-923's 'DPV': panels under 1 MW, on homes and on businesses' roofs together; the table does not part them), 2025, against "
               "electricity sold to homes by the state's utilities and suppliers in 2025. Panels on homes alone would be a smaller share; and power a home makes and uses itself is not in the sales, "
               "so this is a share of homes' purchases, not of all they use.")
    g = A["q320"]["figures"]
    rk = sorted([s_ for s_ in okd if s_ != "US"], key=lambda s_: -f[f"share_{s_}"])
    g.update({"rank": ",".join(rk), "n_states": len(rk), "n_over_10": sum(1 for s_ in rk if f[f"share_{s_}"] >= 10)})
    A["q320"]["sentence"] = (f"In 2025 small rooftop panels made {f['dpv_US'] / 1e6:,.0f} million MWh, as much as {f['share_US']:.1f}% of what the country's homes bought; {rk[0]} {f[f'share_{rk[0]}']:.0f}%, "
                             f"{rk[1]} {f[f'share_{rk[1]}']:.0f}%, {rk[2]} {f[f'share_{rk[2]}']:.0f}%. In {g['n_over_10']} (states and DC) it passed 10%. The panels include businesses' roofs.")

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_r.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersR.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
