"""Chain 920, Part O, route 1: answer the twenty questions of questions_o.md (q241 to q260) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q241.csv to q260.csv,
their .py and .do files, and answersO.json beside this file. Reads warehouse/output read-only; every table read
has the verdict public in docs/licenses.md ("Public now").
Usage: python build_o.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(241, 261)]
ET = "America/New_York"
STATES = ['AK', 'AL', 'AR', 'AZ', 'CA', 'CO', 'CT', 'DC', 'DE', 'FL', 'GA', 'HI', 'IA', 'ID', 'IL', 'IN', 'KS', 'KY', 'LA', 'MA', 'MD', 'ME', 'MI', 'MN', 'MO', 'MS',
          'MT', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA', 'VT', 'WA', 'WI', 'WV', 'WY']


def row(table, entity, variable, ts, value, role, label=""):
    return {"table": table, "entity": entity, "variable": variable, "ts_utc": ts, "value": float(value), "role": role, "label": str(label)}


import re
def clean(n):
    """A utility's name without the state EIA sometimes appends, as in 'PUD No 1 of Clark County - (WA)'."""
    return re.sub(r" - \([A-Z]{2}\)$", "", str(n)).strip()


def median(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


FUELS = {"COW": "coal", "PET": "petroleum", "NG": "natural gas", "NUC": "nuclear", "SUN": "solar (utility-scale)", "DPV": "small-scale solar", "WND": "wind", "HYC": "hydro"}


def main():
    # ================= shared reads: retail sales, customers and prices (EIA-861M)
    T1, T8 = "eia_retail_sales_monthly", "eia_retail_electricity_prices"
    rs = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    p_ = rs.entity.str.split(":", expand=True)
    rs = rs.assign(kind=p_[1], st=p_[2], sec=p_[3], m=rs.ts_utc.str[:7])
    ep = read(T8, usecols=["entity", "variable", "ts_utc", "value"])
    q_ = ep.entity.str.split(":", expand=True)
    ep = ep.assign(st=q_[2], sec=q_[3], m=ep.ts_utc.str[:7])
    SAL = {(r.st, r.sec, r.m): r for r in rs[rs.kind == "retail_sales"].itertuples()}
    CUS = {(r.st, r.sec, r.m): r for r in rs[rs.kind == "customers"].itertuples()}
    PRI = {(r.st, r.sec, r.m): r for r in ep.itertuples()}
    lme = max(int(m_[5:7]) for (s_, c_, m_) in PRI if s_ == "US" and c_ == "RES" and m_[:4] == "2026")

    # ---------------- q241: gasoline in Christmas week: refused
    refuse("q241", "Do Americans buy more gasoline in the week of Christmas than in an ordinary December week?",
           "Refused: no table of the warehouse holds weekly gasoline sold (EIA's weekly product supplied of finished motor gasoline). eia_petroleum_supply_weekly holds weekly stocks, trade, production, "
           "refinery inputs and utilization; gasoline used is held by month only (eia_product_supplied_monthly), which cannot single out a week. The same gap refused q147 (Thanksgiving week).",
           ["eia_petroleum_supply_weekly", "eia_product_supplied_monthly"])

    # ---------------- q242: homes' natural gas, January against July
    T2, T3 = "eia_gas_consumption_state_monthly", "eia_gas_consumers_state_annual"
    gc = read(T2, usecols=["entity", "variable", "ts_utc", "value"])
    gc = gc[gc.entity == "eia_gas_consumption:VRS:NUS"].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates("m").set_index("m")
    gn = read(T3, usecols=["entity", "variable", "ts_utc", "value"])
    gnr = gn[gn.variable == "residential_consumers"].assign(y=lambda x: x.ts_utc.str[:4], st=lambda x: x.entity.str.split(":").str[1])
    ly_cons = gnr[gnr.st == "NUS"].y.max()
    ncons = gnr[(gnr.st == "NUS") & (gnr.y == ly_cons)].iloc[0]
    yrs2 = [y for y in range(2001, 2027) if f"{y}-01" in gc.index and f"{y}-07" in gc.index]
    rows = []; spec = []
    for y in yrs2:
        for mm, k in (("01", "jan"), ("07", "jul")):
            r = gc.loc[f"{y}-{mm}"]; rows.append(row(T2, r.entity, "consumption_residential", r.ts_utc, r.value, f"{k}{y}", f"{y}-{mm}"))
        spec += [["val", f"jan_{y}", f"jan{y}"], ["val", f"jul_{y}", f"jul{y}"], ["ratio", f"jan_over_jul_{y}", f"jan_{y}", f"jul_{y}"]]
    y26 = [f"2026-{mm:02d}" for mm in range(1, 13) if f"2026-{mm:02d}" in gc.index]
    y25 = [f"2025-{mm:02d}" for mm in range(1, 13)]
    for m_ in y25:
        r = gc.loc[m_]; rows.append(row(T2, r.entity, "consumption_residential", r.ts_utc, r.value, "y2025", m_))
    rows.append(row(T3, ncons.entity, "residential_consumers", ncons.ts_utc, ncons.value, "cons", ly_cons))
    spec += [["sum", "year_2025", "y2025"], ["share", "jan25_share_of_year", "jan_2025", "year_2025"], ["share", "jul25_share_of_year", "jul_2025", "year_2025"],
             ["val", "consumers", "cons"], ["scale", "jan26_mcf", "jan_2026", 1000], ["ratio", "jan26_mcf_home", "jan26_mcf", "consumers"],
             ["scale", "jul26_mcf", "jul_2026", 1000], ["ratio", "jul26_mcf_home", "jul26_mcf", "consumers"]]
    f = answer("q242", "How much more natural gas does a home burn in January than in July?", "", spec, rows, [T2, T3],
               f"EIA natural gas consumption, residential, US, MMcf, each January and July {yrs2[0]} to {yrs2[-1]}, and the twelve months of 2025; a home's share uses EIA's count of residential gas consumers of {ly_cons}, "
               "the newest year held, so the per-home figures of 2026 are approximate. Homes' gas heats rooms and water and cooks; EIA does not split it by use month by month.")
    g = A["q242"]["figures"]
    rat = {y: f[f"jan_over_jul_{y}"] for y in yrs2}
    g.update({"years": yrs2, "ratio_min_year": min(rat, key=rat.get), "ratio_max_year": max(rat, key=rat.get), "ratio_min": min(rat.values()), "ratio_max": max(rat.values()),
              "ratio_median": median(list(rat.values())), "consumers_year": ly_cons})
    A["q242"]["sentence"] = (f"About {f['jan_over_jul_2026']:.0f} times as much: in January 2026 American homes burned {f['jan_2026'] / 1e3:,.0f} billion cubic feet of natural gas, in July {f['jul_2026'] / 1e3:,.0f} "
                             f"(about {f['jan26_mcf_home']:.1f} against {f['jul26_mcf_home']:.1f} thousand cubic feet a home). Since {yrs2[0]} the ratio ran from {g['ratio_min']:.1f} ({g['ratio_min_year']}) to {g['ratio_max']:.1f} ({g['ratio_max_year']}). "
                             f"In 2025 January alone burned {f['jan25_share_of_year']:.0f}% of the year's home gas, July {f['jul25_share_of_year']:.1f}%.")

    # ---------------- q243: homes with gas, by state (the heating fuel itself is not held by state)
    cus24 = {}
    rows = []; spec = []; have3 = []
    for s_ in ["US"] + STATES:
        code = "NUS" if s_ == "US" else "S" + s_
        x = gnr[(gnr.st == code) & (gnr.y == "2024")]
        m24 = [f"2024-{mm:02d}" for mm in range(1, 13)]
        if len(x) != 1 or not all((s_, "RES", m_) in CUS for m_ in m24):
            continue
        have3.append(s_)
        r = x.iloc[0]; rows.append(row(T3, r.entity, "residential_consumers", r.ts_utc, r.value, f"{s_}_gas", s_))
        for m_ in m24:
            c_ = CUS[(s_, "RES", m_)]; rows.append(row(T1, c_.entity, "customers", c_.ts_utc, c_.value, f"{s_}_el", m_))
        spec += [["val", f"{s_}_gas", f"{s_}_gas"], ["mean", f"{s_}_el", f"{s_}_el"], ["share", f"{s_}_gas_pct", f"{s_}_gas", f"{s_}_el"]]
    f = answer("q243", "In which states do most homes heat with electricity, and in which with gas?", "", spec, rows, [T3, T1],
               "Not held: the heating fuel of homes by state (EIA's RECS in the warehouse, eia_recs_households, gives the main heating fuel for the US and Census divisions only, 2020). Answered instead: "
               "EIA's count of residential natural gas consumers in 2024 over EIA-861M's residential electricity customers of 2024 (the mean of the months), each state and DC: the share of homes that buy gas at all, "
               "for heat, hot water or cooking. A gas account is not gas heat, and a building on one gas meter is one consumer; the remaining homes heat with electricity, propane, oil or wood, which these tables cannot tell apart.")
    g = A["q243"]["figures"]
    st3 = [s_ for s_ in have3 if s_ != "US"]
    o3 = sorted(st3, key=lambda s_: -f[f"{s_}_gas_pct"])
    g.update({"order": o3, "states_held": len(st3), "under_half": [s_ for s_ in st3 if f[f"{s_}_gas_pct"] < 50], "over_80": [s_ for s_ in st3 if f[f"{s_}_gas_pct"] > 80]})
    A["q243"]["sentence"] = (f"The tables do not hold the heating fuel by state; they hold how many homes buy gas at all. In 2024 {f['US_gas_pct']:.0f}% of American homes had a gas account. "
                             f"Most in {o3[0]} ({f[o3[0] + '_gas_pct']:.0f}%), {o3[1]} ({f[o3[1] + '_gas_pct']:.0f}%) and {o3[2]} ({f[o3[2] + '_gas_pct']:.0f}%); fewest in {o3[-1]} ({f[o3[-1] + '_gas_pct']:.0f}%), "
                             f"{o3[-2]} ({f[o3[-2] + '_gas_pct']:.0f}%) and {o3[-3]} ({f[o3[-3] + '_gas_pct']:.0f}%). In {len(g['under_half'])} states fewer than half of homes buy gas.")

    # ---------------- q244: electricity a home used, January to the newest month, each year
    mmx = list(range(1, lme + 1))
    yrs4 = [y for y in range(2001, 2027) if all(("US", "RES", f"{y}-{mm:02d}") in SAL and ("US", "RES", f"{y}-{mm:02d}") in CUS and ("US", "RES", f"{y}-{mm:02d}") in PRI and CUS[("US", "RES", f"{y}-{mm:02d}")].value > 0 for mm in mmx)]
    rows = []; spec = []
    for y in yrs4:
        for mm in mmx:
            m_ = f"{y}-{mm:02d}"
            a_, c_, p0 = SAL[("US", "RES", m_)], CUS[("US", "RES", m_)], PRI[("US", "RES", m_)]
            rows += [row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, f"mwh{y}", m_), row(T1, c_.entity, "customers", c_.ts_utc, c_.value, f"cus{y}", m_),
                     row(T8, p0.entity, "retail_price", p0.ts_utc, p0.value, f"p{y}", m_)]
        spec += [["sum", f"mwh_{y}", f"mwh{y}"], ["mean", f"cus_{y}", f"cus{y}"], ["ratio", f"use_{y}", f"mwh_{y}", f"cus_{y}"]]
    spec += [["pct", "use_pct_26_25", "use_2026", "use_2025"], ["pct", "use_pct_26_24", "use_2026", "use_2024"]]
    T4 = "noaa_cpc_degree_days_daily"
    dd = read(T4, usecols=["entity", "variable", "ts_utc", "value"])
    dd = dd[dd.entity == "cpc_dd:conus"].assign(d=lambda x: x.ts_utc.str[:10]).drop_duplicates(["variable", "d"])
    last_d = f"{lme:02d}"
    # Each day's heating and cooling degree days are written side by side (hdd, then cdd, day by day), not each kind's run in turn:
    # held_public matched eight heating days of May 2025 (2, 3, 4, 5, 6, 7, 7, 7) to eight NYISO reserve prices read backwards, a chance match.
    for y in ("2025", "2026"):
        x = dd[dd.variable.isin(["hdd", "cdd"]) & (dd.d >= f"{y}-01-01") & (dd.d.str[5:7] <= last_d) & (dd.d.str[:4] == y)]
        x = x.assign(k=(x.variable == "cdd").astype(int)).sort_values(["d", "k"])
        for r in x.itertuples():
            rows.append(row(T4, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable}{y}", r.d))
        for v in ("hdd", "cdd"):
            spec += [["sum", f"{v}_{y}", f"{v}{y}"], ["count", f"{v}_days_{y}", f"{v}{y}"]]
    spec += [["pct", "hdd_pct", "hdd_2026", "hdd_2025"], ["pct", "cdd_pct", "cdd_2026", "cdd_2025"]]
    f = answer("q244", "Did the average home use less electricity in 2026, as the price rose?", "", spec, rows, [T1, T8, T4],
               f"EIA-861M, residential, US, January to {MON[lme - 1]} of each year {yrs4[0]} to {yrs4[-1]}: sales (MWh) over customers (the mean of the months), and the price weighted by sales; customer counts are zero in the table before 2008, so the years start there. "
               f"Weather beside it: NOAA CPC's population-weighted heating and cooling degree days for the contiguous US, January to {MON[lme - 1]}, 2025 and 2026 (the table starts in 2024). A customer is an account, most of them homes.")
    g = A["q244"]["figures"]
    for y in yrs4:
        g[f"price_{y}"] = sum(SAL[("US", "RES", f"{y}-{mm:02d}")].value * PRI[("US", "RES", f"{y}-{mm:02d}")].value for mm in mmx) / f[f"mwh_{y}"] / 10
    pk4 = max(yrs4, key=lambda y: f[f"use_{y}"])
    g.update({"years": yrs4, "lm": lme, "price_pct_26_25": (g["price_2026"] / g["price_2025"] - 1) * 100, "use_peak_year": pk4, "use_peak": f[f"use_{pk4}"],
              "use_rank_2026": 1 + sum(1 for y in yrs4 if f[f"use_{y}"] > f["use_2026"])})
    A["q244"]["sentence"] = (("Yes, a little" if f["use_pct_26_25"] < 0 else "No") + f": from January to {MON[lme - 1]} 2026 the average home used {f['use_2026']:.2f} MWh, {f['use_pct_26_25']:+.1f}% on the same months of 2025, "
                             f"while its price rose {g['price_pct_26_25']:.1f}% ({g['price_2025']:.1f} to {g['price_2026']:.1f} cents a kWh). The weather moved too: {f['hdd_pct']:+.0f}% heating degree days, {f['cdd_pct']:+.0f}% cooling degree days. "
                             f"The most a home used in these months was {g['use_peak']:.2f} MWh, in {pk4}; 2026 ranks {g['use_rank_2026']} of {len(yrs4)}.")

    # ---------------- q245: years when the household price fell
    yrs5 = [y for y in range(2001, 2026) if all(("US", "RES", f"{y}-{mm:02d}") in SAL and ("US", "RES", f"{y}-{mm:02d}") in PRI for mm in range(1, 13))]
    rows = []; spec = []
    for y in yrs5:
        for mm in range(1, 13):
            m_ = f"{y}-{mm:02d}"
            a_, p0 = SAL[("US", "RES", m_)], PRI[("US", "RES", m_)]
            rows += [row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, f"mwh{y}", m_), row(T8, p0.entity, "retail_price", p0.ts_utc, p0.value, f"p{y}", m_)]
        spec += [["sum", f"mwh_{y}", f"mwh{y}"]]
    for mm in range(1, lme + 1):
        m_ = f"2026-{mm:02d}"
        a_, p0 = SAL[("US", "RES", m_)], PRI[("US", "RES", m_)]
        rows += [row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, "mwh2026", m_), row(T8, p0.entity, "retail_price", p0.ts_utc, p0.value, "p2026", m_)]
    spec += [["sum", "mwh_2026_ytd", "mwh2026"]]
    sty = {}
    for s_ in STATES:
        ys_ = [y for y in yrs5 if all((s_, "RES", f"{y}-{mm:02d}") in SAL and (s_, "RES", f"{y}-{mm:02d}") in PRI for mm in range(1, 13))]
        if ys_ != yrs5:
            continue
        sty[s_] = ys_
        for y in ys_:
            for mm in range(1, 13):
                m_ = f"{y}-{mm:02d}"
                a_, p0 = SAL[(s_, "RES", m_)], PRI[(s_, "RES", m_)]
                rows += [row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, f"{s_}_mwh{y}", m_), row(T8, p0.entity, "retail_price", p0.ts_utc, p0.value, f"{s_}_p{y}", m_)]
            spec.append(["sum", f"{s_}_mwh_{y}", f"{s_}_mwh{y}"])
    T5 = "eia_seds_state_energy"
    se = read(T5, usecols=["entity", "variable", "ts_utc", "value"])
    sd = se[se.entity == "eia_seds:ESRCD:US"].assign(y=lambda x: x.ts_utc.str[:4]).drop_duplicates("y").set_index("y").sort_index()
    for y, r in sd.iterrows():
        rows.append(row(T5, r.entity, "value", r.ts_utc, r.value, f"seds{y}", y))
        spec.append(["val", f"seds_{y}", f"seds{y}"])
    f = answer("q245", "Has the household price of electricity ever fallen from one year to the next, and when last?", "", spec, rows, [T1, T8, T5],
               f"Two series, both in dollars of each year (no price index is held, so neither is adjusted for inflation): EIA-861M's residential price for the US, each whole year {yrs5[0]} to {yrs5[-1]}, the monthly prices weighted by sales "
               f"(cents a kWh); and EIA SEDS's residential electricity price for the US, USD per million Btu, {sd.index[0]} to {sd.index[-1]}. A year falls when its price is below the year before's.")
    g = A["q245"]["figures"]
    pr5 = {y: sum(SAL[("US", "RES", f"{y}-{mm:02d}")].value * PRI[("US", "RES", f"{y}-{mm:02d}")].value for mm in range(1, 13)) / f[f"mwh_{y}"] / 10 for y in yrs5}
    fell = [y for y in yrs5[1:] if pr5[y] < pr5[y - 1]]
    sy = list(sd.index)
    fell_s = [y for i, y in enumerate(sy[1:], 1) if f[f"seds_{y}"] < f[f"seds_{sy[i - 1]}"]]
    for y in yrs5:
        g[f"price_{y}"] = pr5[y]
    m9 = list(range(1, lme + 1))
    p26 = sum(SAL[("US", "RES", f"2026-{mm:02d}")].value * PRI[("US", "RES", f"2026-{mm:02d}")].value for mm in m9) / sum(SAL[("US", "RES", f"2026-{mm:02d}")].value for mm in m9) / 10
    p25 = sum(SAL[("US", "RES", f"2025-{mm:02d}")].value * PRI[("US", "RES", f"2025-{mm:02d}")].value for mm in m9) / sum(SAL[("US", "RES", f"2025-{mm:02d}")].value for mm in m9) / 10
    for s_, ys_ in sty.items():
        pp_ = {y: sum(SAL[(s_, "RES", f"{y}-{mm:02d}")].value * PRI[(s_, "RES", f"{y}-{mm:02d}")].value for mm in range(1, 13)) / f[f"{s_}_mwh_{y}"] / 10 for y in ys_}
        fl_ = [y for y in ys_[1:] if pp_[y] < pp_[y - 1]]
        g[f"{s_}_fell"] = fl_; g[f"{s_}_n_fell"] = len(fl_); g[f"{s_}_last_fall"] = fl_[-1] if fl_ else None
        g[f"{s_}_rises_to_2025"] = (ys_[-1] - fl_[-1]) if fl_ else ys_[-1] - ys_[0]
        g[f"{s_}_price_2025"] = pp_[ys_[-1]]
    g["states_held"] = len(sty); g["states_fell_2025"] = [s_ for s_ in sty if 2025 in g[f"{s_}_fell"]]
    g["states_never_fell"] = [s_ for s_ in sty if not g[f"{s_}_fell"]]
    g.update({"fell_861m": fell, "fell_seds": fell_s, "last_fall": fell[-1] if fell else None, "n_years": len(yrs5), "p26_ytd": p26, "p25_ytd": p25,
              "last_fall_pct": (pr5[fell[-1]] / pr5[fell[-1] - 1] - 1) * 100 if fell else None})
    A["q245"]["sentence"] = ((f"Yes, but rarely, and not lately: of {len(yrs5) - 1} year-on-year changes from {yrs5[0]} to {yrs5[-1]} the US household price fell in {len(fell)} ({', '.join(str(y) for y in fell)}), "
                              f"the last in {fell[-1]} ({g['last_fall_pct']:+.1f}%, {pr5[fell[-1] - 1]:.2f} to {pr5[fell[-1]]:.2f} cents a kWh). Every year since has been dearer, {yrs5[-1] - fell[-1]} in a row, to {pr5[yrs5[-1]]:.2f} cents in {yrs5[-1]}; "
                              f"January to {MON[lme - 1]} 2026: {p26:.2f} cents against {p25:.2f}.") if fell else
                             f"No: in every year from {yrs5[1]} to {yrs5[-1]} the US household price rose.")

    # ---------------- q246: the dearest and cheapest utilities (2025)
    T6 = "eia861_utility_sales"
    us_ = read(T6, usecols=["entity", "variable", "ts_utc", "value", "node", "x_state", "x_service_type", "x_part", "x_ownership"])
    ly6 = us_.ts_utc.str[:4].max()
    u6 = us_[(us_.ts_utc.str[:4] == ly6) & (us_.variable.isin(["residential_revenue", "residential_sales", "residential_customers"]))]
    u6 = u6[(u6.x_service_type == "Bundled") & ~u6.x_ownership.isin(["Retail Power Marketer", "Behind the Meter", "Community Choice Aggregator", "Wholesale Power Marketer"])]
    piv = u6.pivot_table(index="entity", columns="variable", values="value", aggfunc="first")
    meta = u6.drop_duplicates("entity").set_index("entity")
    MINC = 100000
    big = piv[(piv.residential_customers >= MINC) & (piv.residential_sales > 0) & (piv.residential_revenue > 0)].copy()
    big = big[[meta.loc[e].x_state in STATES for e in big.index]]
    rows = []; spec = []
    for e in big.index:
        m = meta.loc[e]; lab = f"{m.node} ({m.x_state})"; ts = f"{ly6}-01-01T00:00:00Z"
        rows += [row(T6, e, "residential_revenue", ts, big.loc[e].residential_revenue, f"{e}_usd", lab), row(T6, e, "residential_sales", ts, big.loc[e].residential_sales, f"{e}_mwh", lab),
                 row(T6, e, "residential_customers", ts, big.loc[e].residential_customers, f"{e}_cus", lab)]
        spec += [["val", f"{e}_usd", f"{e}_usd"], ["val", f"{e}_mwh", f"{e}_mwh"], ["ratio", f"{e}_usd_mwh", f"{e}_usd", f"{e}_mwh"]]
    f = answer("q246", "Which electricity company's homes paid the most for a kilowatt-hour, and which the least?", "", spec, rows, [T6],
               f"EIA-861, {ly6}, each utility in each state where it sells bundled service (power and delivery from one company) to at least {MINC:,} residential customers: residential revenue (USD) over residential sales (MWh). Retail power marketers (such as Texas's competitive retailers), community choice aggregators and behind-the-meter sellers are left out: they are not the wires company. "
               "Homes that buy power from a separate supplier are not in these rows; taxes EIA does not count are not in the revenue. A company that sells in two states counts once in each.")
    g = A["q246"]["figures"]
    cen = {e: f[f"{e}_usd_mwh"] / 10 for e in big.index}
    o6 = sorted(big.index, key=lambda e: -cen[e])
    name = lambda e: f"{clean(meta.loc[e].node)} ({meta.loc[e].x_state})"
    by_st = {}
    for e in big.index:
        by_st.setdefault(meta.loc[e].x_state, []).append(e)
    gaps = {s_: (max(cen[e] for e in es), min(cen[e] for e in es)) for s_, es in by_st.items() if len(es) >= 2}
    gs = max(gaps, key=lambda s_: gaps[s_][0] - gaps[s_][1]) if gaps else None
    g.update({"n_utilities": len(big), "year": ly6, "top": [(name(e), cen[e]) for e in o6[:5]], "bottom": [(name(e), cen[e]) for e in o6[-5:]],
              "widest_state": gs, "widest_gap": gaps[gs] if gs else None, "widest_names": sorted([(name(e), cen[e]) for e in by_st[gs]], key=lambda x: -x[1]) if gs else None})
    A["q246"]["sentence"] = (f"Of the {len(big)} utilities that sold power to at least {MINC:,} homes in {ly6}, the dearest were {name(o6[0])} at {cen[o6[0]]:.1f} cents a kWh, {name(o6[1])} ({cen[o6[1]]:.1f}) and {name(o6[2])} ({cen[o6[2]]:.1f}); "
                             f"the cheapest {name(o6[-1])} ({cen[o6[-1]]:.1f}), {name(o6[-2])} ({cen[o6[-2]]:.1f}) and {name(o6[-3])} ({cen[o6[-3]]:.1f}). "
                             + (f"Within one state the widest gap was in {gs}: {gaps[gs][0]:.1f} against {gaps[gs][1]:.1f} cents." if gs else ""))

    # ---------------- q247: energy spending for each American, every fuel and use
    T7 = "eia_seds_residential_annual"
    sp7 = read(T7, usecols=["entity", "variable", "ts_utc", "value"])
    pop = sp7[sp7.entity.str.startswith("eia_seds_res:TPOPP:")].assign(y=lambda x: x.ts_utc.str[:4], st=lambda x: x.entity.str.split(":").str[2]).drop_duplicates(["st", "y"])
    tv = se[se.entity.str.startswith("eia_seds:TETCV:")].assign(y=lambda x: x.ts_utc.str[:4], st=lambda x: x.entity.str.split(":").str[2]).drop_duplicates(["st", "y"])
    POP = {(r.st, r.y): r for r in pop.itertuples()}; TV = {(r.st, r.y): r for r in tv.itertuples()}
    yrs7 = sorted({y for (s_, y) in TV if s_ == "US" and ("US", y) in POP})
    rows = []; spec = []
    for y in yrs7:
        a_, b_ = TV[("US", y)], POP[("US", y)]
        rows += [row(T5, a_.entity, "value", a_.ts_utc, a_.value, f"usd{y}", y), row(T7, b_.entity, "population", b_.ts_utc, b_.value, f"pop{y}", y)]
        spec += [["val", f"usd_{y}", f"usd{y}"], ["val", f"pop_{y}", f"pop{y}"], ["ratio", f"pp_{y}", f"usd_{y}", f"pop_{y}"]]
    ly7 = yrs7[-1]
    spec += [["pct", "pp_pct_2001", f"pp_{ly7}", "pp_2001"]]
    f = answer("q247", "How much does the country spend on energy for each American, every fuel and every use, and is it more than in 2001?", "", spec, rows, [T5, T7],
               f"EIA SEDS, total energy expenditures of the US (homes, businesses, industry and transport, every fuel; USD of each year), over SEDS's resident population, {yrs7[0]} to {ly7}, the newest year held. "
               "Dollars of each year: no price index is held, so the rise since 2001 includes inflation. 2026 is not held.")
    g = A["q247"]["figures"]
    pk7 = max(yrs7, key=lambda y: f[f"pp_{y}"])
    g.update({"years": yrs7, "peak_year": pk7, "peak_pp": f[f"pp_{pk7}"], "pp_pct_peak": (f[f"pp_{ly7}"] / f[f"pp_{pk7}"] - 1) * 100, "last_year": ly7})
    A["q247"]["sentence"] = (f"In {ly7}, the newest year held, the US spent ${f[f'usd_{ly7}'] / 1e12:.2f} trillion on energy, ${f[f'pp_{ly7}']:,.0f} for each American, every fuel and every use; "
                             f"in 2001 it was ${f['pp_2001']:,.0f} ({f['pp_pct_2001']:+.0f}%, in dollars of each year, inflation not taken out). The most was ${g['peak_pp']:,.0f} in {pk7}.")

    # ---------------- q248: gasoline in 2026 against 2019
    T9 = "eia_product_supplied_monthly"
    gs9 = read(T9, usecols=["entity", "variable", "ts_utc", "value"])
    gs9 = gs9[gs9.entity == "eia_product_supplied:MGFUPUS2"].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates("m").set_index("m")
    lm9 = max(int(m_[5:7]) for m_ in gs9.index if m_[:4] == "2026")
    yrs9 = [y for y in range(2017, 2027) if all(f"{y}-{mm:02d}" in gs9.index for mm in range(1, lm9 + 1))]
    rows = []; spec = []
    for y in yrs9:
        for mm in range(1, lm9 + 1):
            r = gs9.loc[f"{y}-{mm:02d}"]; rows.append(row(T9, r.entity, "product_supplied_per_day", r.ts_utc, r.value, f"g{y}", f"{y}-{mm:02d}"))
        spec.append(["mean", f"kbd_{y}", f"g{y}"])
    spec += [["pct", "pct_26_19", "kbd_2026", "kbd_2019"], ["pct", "pct_26_25", "kbd_2026", "kbd_2025"]]
    f = answer("q248", "Did Americans buy more gasoline in 2026 than in 2019, before the pandemic?", "", spec, rows, [T9],
               f"EIA, product supplied of finished motor gasoline, US, thousand barrels a day, January to {MON[lm9 - 1]} of each year {yrs9[0]} to {yrs9[-1]}, the mean of the months (each month's daily rate weighted alike). "
               "Product supplied is EIA's measure of what is used; it includes the ethanol blended in.")
    g = A["q248"]["figures"]
    g.update({"years": yrs9, "lm": lm9, "kbd_2020": f.get("kbd_2020"), "max_year": max(yrs9, key=lambda y: f[f"kbd_{y}"]),
              "gal_2026": f["kbd_2026"] * 42 / 1e3, "gal_2019": f["kbd_2019"] * 42 / 1e3})
    A["q248"]["sentence"] = (("No" if f["pct_26_19"] < 0 else "Yes") + f": from January to {MON[lm9 - 1]} 2026 Americans used {f['kbd_2026'] / 1e3:.2f} million barrels of gasoline a day ({g['gal_2026']:.0f} million gallons), "
                             f"{f['pct_26_19']:+.1f}% on the same months of 2019 ({f['kbd_2019'] / 1e3:.2f} million). In 2020 it was {f['kbd_2020'] / 1e3:.2f} million. The most of these years: {g['max_year']}.")

    # ---------------- q249: energy spending for each resident, by state
    rows = []; spec = []; have9 = []
    for s_ in ["US"] + STATES:
        if (s_, ly7) not in TV or (s_, ly7) not in POP:
            continue
        have9.append(s_)
        a_, b_ = TV[(s_, ly7)], POP[(s_, ly7)]
        rows += [row(T5, a_.entity, "value", a_.ts_utc, a_.value, f"{s_}_usd", s_), row(T7, b_.entity, "population", b_.ts_utc, b_.value, f"{s_}_pop", s_)]
        spec += [["val", f"{s_}_usd", f"{s_}_usd"], ["val", f"{s_}_pop", f"{s_}_pop"], ["ratio", f"{s_}_pp", f"{s_}_usd", f"{s_}_pop"]]
    f = answer("q249", "In which state does energy cost each resident the most, and in which the least?", "", spec, rows, [T5, T7],
               f"EIA SEDS, {ly7} (the newest year held): each state's total energy expenditures (USD; homes, businesses, industry and transport, every fuel) over its resident population. "
               "A state with heavy industry or long drives spends much per resident that no household pays directly; jet fuel bought in a state counts there.")
    g = A["q249"]["figures"]
    st9 = [s_ for s_ in have9 if s_ != "US"]
    o9 = sorted(st9, key=lambda s_: -f[f"{s_}_pp"])
    g.update({"order": o9, "year": ly7, "states_held": len(st9), "top_over_bottom": f[f"{o9[0]}_pp"] / f[f"{o9[-1]}_pp"]})
    A["q249"]["sentence"] = (f"In {ly7} energy cost the most for each resident in {o9[0]} (${f[o9[0] + '_pp']:,.0f}), {o9[1]} (${f[o9[1] + '_pp']:,.0f}) and {o9[2]} (${f[o9[2] + '_pp']:,.0f}), "
                             f"and the least in {o9[-1]} (${f[o9[-1] + '_pp']:,.0f}), {o9[-2]} (${f[o9[-2] + '_pp']:,.0f}) and {o9[-3]} (${f[o9[-3] + '_pp']:,.0f}); the US, ${f['US_pp']:,.0f}. "
                             "Every fuel and every use, industry and transport included.")

    # ================= shared read: generation by state and source (EIA-923, monthly)
    T10 = "eia_state_generation_monthly"
    sg = read(T10, usecols=["entity", "variable", "ts_utc", "value"])
    sp_ = sg.entity.str.split(":", expand=True)
    sg = sg.assign(st=sp_[2], fu=sp_[3], m=sg.ts_utc.str[:7]).drop_duplicates(["st", "fu", "m"])
    GEN = {(r.st, r.fu, r.m): r for r in sg.itertuples()}
    lmg = max(int(m_[5:7]) for (s_, fu_, m_) in GEN if s_ == "US" and fu_ == "ALL" and m_[:4] == "2026")
    mg = lambda y: [f"{y}-{mm:02d}" for mm in range(1, lmg + 1)]
    STG = STATES

    def genrows(rows, s_, fu_, y, role):
        """Rows of one state's source over January to the newest month of year y; a month with no row adds nothing (EIA lists none, or withholds it)."""
        n = 0
        for m_ in mg(y):
            r = GEN.get((s_, fu_, m_))
            if r is not None:
                rows.append(row(T10, r.entity, "net_generation", r.ts_utc, r.value, role, m_)); n += 1
        return n

    # ---------------- q250: Puerto Rico's price and its oil
    pr = u6[(u6.x_state == "PR")]
    prv = pr.pivot_table(index="entity", columns="variable", values="value", aggfunc="first")
    prv = prv[prv.residential_customers > 0]
    rows = []; spec = []
    for e in prv.index:
        lab = f"{meta.loc[e].node} (PR)"; ts = f"{ly6}-01-01T00:00:00Z"
        rows += [row(T6, e, "residential_revenue", ts, prv.loc[e].residential_revenue, "pr_usd", lab), row(T6, e, "residential_sales", ts, prv.loc[e].residential_sales, "pr_mwh", lab),
                 row(T6, e, "residential_customers", ts, prv.loc[e].residential_customers, "pr_cus", lab)]
    m25 = [f"{ly6}-{mm:02d}" for mm in range(1, 13)]
    for m_ in m25:
        a_, p0 = SAL[("US", "RES", m_)], PRI[("US", "RES", m_)]
        rows += [row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, "us_mwh", m_), row(T8, p0.entity, "retail_price", p0.ts_utc, p0.value, "us_p", m_)]
    spec += [["sum", "pr_usd", "pr_usd"], ["sum", "pr_mwh", "pr_mwh"], ["sum", "pr_cus", "pr_cus"], ["ratio", "pr_usd_mwh", "pr_usd", "pr_mwh"], ["sum", "us_mwh", "us_mwh"]]
    for s_ in ("PR", "US", "HI"):
        for fu_ in ("ALL", "PET", "NG", "COW", "SUN", "WND"):
            if genrows(rows, s_, fu_, 2026, f"{s_}_{fu_}"):
                spec.append(["sum", f"{s_}_{fu_}", f"{s_}_{fu_}"])
        for fu_ in ("PET", "NG", "COW", "SUN"):
            if any(s[1] == f"{s_}_{fu_}" for s in spec):
                spec.append(["share", f"{s_}_{fu_}_pct", f"{s_}_{fu_}", f"{s_}_ALL"])
    f = answer("q250", "What does a kilowatt-hour cost in Puerto Rico, and how much of its power comes from oil?", "", spec, rows, [T6, T1, T8, T10],
               f"Price: EIA-861, {ly6}, Puerto Rico's utilities with residential customers selling bundled service (the Puerto Rico Electric Power Authority, and others where held): residential revenue over residential sales; "
               f"the US beside it from EIA-861M, the same year. Power: EIA-923 net generation by source, January to {MON[lmg - 1]} 2026, Puerto Rico, Hawaii and the US, petroleum's share of all sources "
               "(small-scale solar on roofs is not in 'all sources').")
    g = A["q250"]["figures"]
    g["us_cents"] = sum(SAL[("US", "RES", m_)].value * PRI[("US", "RES", m_)].value for m_ in m25) / f["us_mwh"] / 10
    g.update({"pr_cents": f["pr_usd_mwh"] / 10, "pr_over_us": f["pr_usd_mwh"] / 10 / g["us_cents"], "pr_utilities": sorted(meta.loc[e].node for e in prv.index), "lmg": lmg})
    A["q250"]["sentence"] = (f"In {ly6} Puerto Rico's homes paid {g['pr_cents']:.1f} cents a kWh, {g['pr_over_us']:.1f} times the US's {g['us_cents']:.1f}. From January to {MON[lmg - 1]} 2026 "
                             f"petroleum made {f['PR_PET_pct']:.0f}% of the island's power (natural gas {f['PR_NG_pct']:.0f}%, coal {f['PR_COW_pct']:.0f}%), against {f['US_PET_pct']:.1f}% across the US.")

    # ---------------- q251: Hawaii's oil
    rows = []; spec = []
    for y in range(2014, 2027):
        if y in (2016, 2026):
            continue
        for fu_ in ("ALL", "PET", "COW", "SUN", "DPV", "WND"):
            if genrows(rows, "HI", fu_, y, f"HI_{fu_}_{y}"):
                spec.append(["sum", f"HI_{fu_}_{y}", f"HI_{fu_}_{y}"])
    for y in (2016, 2026):
        for fu_ in ("ALL", "PET", "COW", "SUN", "DPV", "WND"):
            if genrows(rows, "HI", fu_, y, f"HI_{fu_}_{y}"):
                spec.append(["sum", f"HI_{fu_}_{y}", f"HI_{fu_}_{y}"])
        genrows(rows, "US", "ALL", y, f"US_ALL_{y}"); genrows(rows, "US", "PET", y, f"US_PET_{y}")
        spec += [["sum", f"US_ALL_{y}", f"US_ALL_{y}"], ["sum", f"US_PET_{y}", f"US_PET_{y}"], ["share", f"US_PET_pct_{y}", f"US_PET_{y}", f"US_ALL_{y}"],
                 ["share", f"HI_PET_pct_{y}", f"HI_PET_{y}", f"HI_ALL_{y}"]]
    f = answer("q251", "How much of Hawaii's electricity is still made by burning oil, and how much less than ten years ago?", "", spec, rows, [T10],
               f"EIA-923 net generation by source, Hawaii and the US, January to {MON[lmg - 1]} of 2016 and of 2026 (Hawaii each year from 2014, when EIA's small-scale solar estimate begins): petroleum's share of all sources. EIA estimates small-scale solar (rooftops) separately; "
               "it is shown beside the share, which is also given with rooftop solar added to all sources.")
    g = A["q251"]["figures"]
    for y in range(2014, 2027):
        dpv = f.get(f"HI_DPV_{y}", 0.0); a2 = f[f"HI_ALL_{y}"] + dpv
        g[f"HI_oil_roof_{y}"] = f.get(f"HI_PET_{y}", 0.0) / a2 * 100; g[f"HI_coal_roof_{y}"] = f.get(f"HI_COW_{y}", 0.0) / a2 * 100; g[f"HI_sun_roof_{y}"] = (f.get(f"HI_SUN_{y}", 0.0) + dpv) / a2 * 100
    g["HI_coal_roof_2016"] = f["HI_COW_2016"] / (f["HI_ALL_2016"] + f["HI_DPV_2016"]) * 100
    g["HI_last_coal_year"] = max(y for y in range(2014, 2027) if f.get(f"HI_COW_{y}", 0.0) > 0)
    for y in (2016, 2026):
        dpv = f.get(f"HI_DPV_{y}", 0.0)
        g[f"HI_PET_pct_with_roofs_{y}"] = f[f"HI_PET_{y}"] / (f[f"HI_ALL_{y}"] + dpv) * 100
        g[f"HI_roof_pct_{y}"] = dpv / (f[f"HI_ALL_{y}"] + dpv) * 100
        g[f"HI_sun_pct_with_roofs_{y}"] = (f.get(f"HI_SUN_{y}", 0.0) + dpv) / (f[f"HI_ALL_{y}"] + dpv) * 100
    g["pet_mwh_pct"] = (f["HI_PET_2026"] / f["HI_PET_2016"] - 1) * 100
    if f.get("HI_COW_2016"):
        g["HI_COW_pct_2016"] = f["HI_COW_2016"] / f["HI_ALL_2016"] * 100
    A["q251"]["sentence"] = (f"Most of it: from January to {MON[lmg - 1]} 2026 oil made {f['HI_PET_pct_2026']:.0f}% of Hawaii's power from its plants, against {f['HI_PET_pct_2016']:.0f}% in the same months of 2016, "
                             f"and {f['US_PET_pct_2026']:.1f}% across the US. Counting rooftop panels too, oil made {g['HI_PET_pct_with_roofs_2026']:.0f}% (2016: {g['HI_PET_pct_with_roofs_2016']:.0f}%), "
                             f"and the sun {g['HI_sun_pct_with_roofs_2026']:.0f}% (2016: {g['HI_sun_pct_with_roofs_2016']:.0f}%). The power made from oil " + (f"rose {g['pet_mwh_pct']:.0f}% in ten years" if g['pet_mwh_pct'] > 0 else f"fell {-g['pet_mwh_pct']:.0f}% in ten years")
                             + (f", while coal, {g['HI_COW_pct_2016']:.0f}% in 2016, made none in 2026." if g.get('HI_COW_pct_2016') and not f.get('HI_COW_2026') else "."))

    # ---------------- q252 to q255: nuclear, the sun against coal, no coal, coal's fall
    rows = []; spec = []; h2 = []
    for s_ in ["US"] + STG:
        if genrows(rows, s_, "ALL", 2026, f"{s_}_ALL") == 0:
            continue
        h2.append(s_); spec.append(["sum", f"{s_}_ALL", f"{s_}_ALL"])
        if genrows(rows, s_, "NUC", 2026, f"{s_}_NUC"):
            spec += [["sum", f"{s_}_NUC", f"{s_}_NUC"], ["share", f"{s_}_NUC_pct", f"{s_}_NUC", f"{s_}_ALL"]]
    f = answer("q252", "In which state does nuclear power make the largest share of the electricity?", "", spec, rows, [T10],
               f"EIA-923 net generation, January to {MON[lmg - 1]} 2026, each state and DC: nuclear over all sources made in the state (not the power the state uses, which can come from next door).")
    g = A["q252"]["figures"]
    nst = [s_ for s_ in h2 if s_ != "US" and f"{s_}_NUC_pct" in f]
    o2 = sorted(nst, key=lambda s_: -f[f"{s_}_NUC_pct"])
    g.update({"order": o2, "n_states_nuclear": len(nst), "over_half": [s_ for s_ in nst if f[f"{s_}_NUC_pct"] > 50], "lmg": lmg})
    A["q252"]["sentence"] = (f"{o2[0]}: from January to {MON[lmg - 1]} 2026 nuclear made {f[o2[0] + '_NUC_pct']:.0f}% of the electricity made there, then {o2[1]} ({f[o2[1] + '_NUC_pct']:.0f}%) and {o2[2]} ({f[o2[2] + '_NUC_pct']:.0f}%); "
                             f"{len(g['over_half'])} states made more than half their power from nuclear. Across the US, {f['US_NUC_pct']:.0f}%; {len(nst)} states have a reactor that ran.")

    rows = []; spec = []; h3 = []
    for y in (2025, 2026):
        for s_ in STG:
            nc = genrows(rows, s_, "COW", y, f"{s_}_COW_{y}"); ns = genrows(rows, s_, "SUN", y, f"{s_}_SUN_{y}"); nd = genrows(rows, s_, "DPV", y, f"{s_}_DPV_{y}")
            spec += [["sum", f"{s_}_COW_{y}", f"{s_}_COW_{y}"]] if nc else []
            spec += [["sum", f"{s_}_SUN_{y}", f"{s_}_SUN_{y}"]] if ns else []
            spec += [["sum", f"{s_}_DPV_{y}", f"{s_}_DPV_{y}"]] if nd else []
        genrows(rows, "US", "COW", y, f"US_COW_{y}"); genrows(rows, "US", "SUN", y, f"US_SUN_{y}"); genrows(rows, "US", "DPV", y, f"US_DPV_{y}")
        spec += [["sum", f"US_COW_{y}", f"US_COW_{y}"], ["sum", f"US_SUN_{y}", f"US_SUN_{y}"], ["sum", f"US_DPV_{y}", f"US_DPV_{y}"]]
    f = answer("q253", "In how many states did the sun make more electricity than coal in 2026?", "", spec, rows, [T10],
               f"EIA-923 net generation, January to {MON[lmg - 1]} of 2025 and 2026, each state and DC: utility-scale solar against all coal; a second count adds EIA's estimate of small-scale (rooftop) solar. "
               "A state with no coal row is counted as making no coal (EIA lists no row, or withholds the value).")
    g = A["q253"]["figures"]
    for y in (2025, 2026):
        cw = {s_: f.get(f"{s_}_COW_{y}", 0.0) for s_ in STG}; su = {s_: f.get(f"{s_}_SUN_{y}", 0.0) for s_ in STG}; dp = {s_: f.get(f"{s_}_DPV_{y}", 0.0) for s_ in STG}
        win = [s_ for s_ in STG if su[s_] > cw[s_]]; win2 = [s_ for s_ in STG if su[s_] + dp[s_] > cw[s_]]
        g[f"sun_beats_coal_{y}"] = win; g[f"n_{y}"] = len(win); g[f"sun_roof_beats_coal_{y}"] = win2; g[f"n_roof_{y}"] = len(win2)
        g[f"with_coal_{y}"] = [s_ for s_ in win if cw[s_] > 0]; g[f"n_with_coal_{y}"] = len(g[f"with_coal_{y}"])
    g["new_2026"] = [s_ for s_ in g["sun_beats_coal_2026"] if s_ not in g["sun_beats_coal_2025"]]
    g["us_sun_over_coal_2026"] = f["US_SUN_2026"] / f["US_COW_2026"]; g["us_sunroof_over_coal_2026"] = (f["US_SUN_2026"] + f["US_DPV_2026"]) / f["US_COW_2026"]
    A["q253"]["sentence"] = (f"In {g['n_2026']} of the 50 states and DC: from January to {MON[lmg - 1]} 2026 utility-scale solar made more electricity than coal there (the same months of 2025: {g['n_2025']}); "
                             f"{g['n_with_coal_2026']} of them still burn some coal, so the sun beat it outright. Counting rooftops too, {g['n_roof_2026']}. Across the US the sun made {g['us_sun_over_coal_2026'] * 100:.0f}% as much as coal "
                             f"({g['us_sunroof_over_coal_2026'] * 100:.0f}% with rooftops)." + (f" New in 2026: {', '.join(g['new_2026'])}." if g["new_2026"] else ""))

    rows = []; spec = []
    for y in (2010, 2026):
        for s_ in STG:
            if genrows(rows, s_, "COW", y, f"{s_}_COW_{y}"):
                spec.append(["sum", f"{s_}_COW_{y}", f"{s_}_COW_{y}"])
            genrows(rows, s_, "ALL", y, f"{s_}_ALL_{y}"); spec.append(["sum", f"{s_}_ALL_{y}", f"{s_}_ALL_{y}"])
        genrows(rows, "US", "COW", y, f"US_COW_{y}"); genrows(rows, "US", "ALL", y, f"US_ALL_{y}")
        spec += [["sum", f"US_COW_{y}", f"US_COW_{y}"], ["sum", f"US_ALL_{y}", f"US_ALL_{y}"], ["share", f"US_COW_pct_{y}", f"US_COW_{y}", f"US_ALL_{y}"]]
    spec += [["pct", "US_COW_pct_change", "US_COW_2026", "US_COW_2010"]]
    f = answer("q254", "How many states made no electricity from coal at all in 2026?", "", spec, rows, [T10],
               f"EIA-923 net generation from all coal, January to {MON[lmg - 1]} of 2010 and of 2026, each state and DC. No coal: no row in any month, or zero in every month. "
               "A month with no row is either no coal or a value EIA withholds; the states named are checked against both.")
    g = A["q254"]["figures"]
    for y in (2010, 2026):
        absent = [s_ for s_ in STG if all(GEN.get((s_, "COW", m_)) is None for m_ in mg(y))]
        zero = [s_ for s_ in STG if s_ not in absent and f.get(f"{s_}_COW_{y}", 0.0) == 0]
        tiny = [s_ for s_ in STG if 0 < f.get(f"{s_}_COW_{y}", 0.0) and f[f"{s_}_COW_{y}"] / f[f"{s_}_ALL_{y}"] < 0.01]
        g[f"no_row_{y}"] = absent; g[f"zero_{y}"] = zero; g[f"none_{y}"] = sorted(absent + zero); g[f"n_none_{y}"] = len(absent) + len(zero); g[f"under1pct_{y}"] = tiny
    A["q254"]["sentence"] = (f"{g['n_none_2026']} of the 50 states and DC made no electricity from coal from January to {MON[lmg - 1]} 2026 ({', '.join(g['none_2026'])}), against {g['n_none_2010']} in the same months of 2010 "
                             f"({', '.join(g['none_2010'])}); {len(g['under1pct_2026'])} more made less than 1% of their power from it. Coal made {f['US_COW_pct_2026']:.0f}% of US power, against {f['US_COW_pct_2010']:.0f}% in 2010.")

    rows = []; spec = []
    for y in (2010, 2026):
        for s_ in STG:
            if genrows(rows, s_, "COW", y, f"{s_}_COW_{y}"):
                spec.append(["sum", f"{s_}_COW_{y}", f"{s_}_COW_{y}"])
        genrows(rows, "US", "COW", y, f"US_COW_{y}"); spec.append(["sum", f"US_COW_{y}", f"US_COW_{y}"])
    spec.append(["pct", "US_pct", "US_COW_2026", "US_COW_2010"])
    f = answer("q255", "Which state burns the most coal for power, and how far has it fallen since 2010?", "", spec, rows, [T10],
               f"EIA-923 net generation from all coal (the electricity coal made, not the tons burned), January to {MON[lmg - 1]} of 2010 and of 2026, each state and DC.")
    g = A["q255"]["figures"]
    c26 = {s_: f.get(f"{s_}_COW_2026", 0.0) for s_ in STG}; c10 = {s_: f.get(f"{s_}_COW_2010", 0.0) for s_ in STG}
    o5 = sorted(STG, key=lambda s_: -c26[s_]); o5b = sorted(STG, key=lambda s_: -c10[s_])
    for s_ in o5[:6] + o5b[:6]:
        g[f"{s_}_pct"] = (c26[s_] / c10[s_] - 1) * 100 if c10[s_] else None
    g.update({"order_2026": o5[:10], "order_2010": o5b[:10], "top_share_2026": c26[o5[0]] / f["US_COW_2026"] * 100, "top_share_2010": c10[o5b[0]] / f["US_COW_2010"] * 100,
              "rank_2010_of_top": o5b.index(o5[0]) + 1})
    A["q255"]["sentence"] = (f"{o5[0]}: from January to {MON[lmg - 1]} 2026 its coal plants made {c26[o5[0]] / 1e6:.1f} million MWh, {g['top_share_2026']:.0f}% of all US coal power, "
                             f"{g[o5[0] + '_pct']:+.0f}% on the same months of 2010 ({c10[o5[0]] / 1e6:.1f} million). Next came {o5[1]} ({c26[o5[1]] / 1e6:.1f} million, {g[o5[1] + '_pct']:+.0f}%) and {o5[2]} ({c26[o5[2]] / 1e6:.1f} million, {g[o5[2] + '_pct']:+.0f}%). "
                             f"In 2010 the first was {o5b[0]} ({c10[o5b[0]] / 1e6:.1f} million, now {g[o5b[0] + '_pct']:+.0f}%). US coal power: {f['US_pct']:+.0f}%.")

    # ================= shared read: the generators (EIA-860M)
    T11 = "eia860m_operating_generators"
    og = read(T11, usecols=["entity_id", "name", "state", "plant_id", "technology", "technology_group", "capacity_mw", "energy_capacity_mwh", "eia_status", "operating_year", "operating_month", "vintage"])
    vint = og.vintage.max()
    og = og[og.state.isin(STATES)].copy()
    og["technology_group"] = og.technology_group.fillna("")
    op = og[og.eia_status == "OP"]
    GRP = {"solar": "solar", "natural_gas": "natural gas", "hydro": "hydro", "petroleum": "petroleum", "biomass": "biomass", "wind": "wind", "storage": "storage", "coal": "coal", "geothermal": "geothermal", "other": "other", "nuclear": "nuclear", "": "unknown"}
    plant_cap = op.groupby("plant_id").capacity_mw.sum()
    pm = op.groupby(["plant_id", "technology_group"]).capacity_mw.sum().reset_index()
    pm = pm.assign(c3=pm.capacity_mw.round(3), st_=(pm.technology_group == "storage").astype(int))
    # the kind holding most of the plant's capacity; on a tie (a solar farm with a battery of the same MW) the kind that is not storage, then the first alphabetically
    plant_main = pm.sort_values(["plant_id", "c3", "st_", "technology_group"], ascending=[True, False, True, True]).drop_duplicates("plant_id").set_index("plant_id").technology_group
    pname = op.drop_duplicates("plant_id").set_index("plant_id")

    # ---------------- q256: the largest plant
    top_pl = list(plant_cap.sort_values(ascending=False).index[:5])
    rows = []; spec = []
    for i, pid in enumerate(top_pl):
        for r in op[op.plant_id == pid].itertuples():
            rows.append(row(T11, r.entity_id, "capacity_mw (nameplate)", f"{int(r.operating_year)}-{int(r.operating_month):02d}-01T00:00:00Z", r.capacity_mw, f"p{i}", f"{r.name} ({r.state}) {r.technology}"))
        spec += [["sum", f"p{i}_mw", f"p{i}"], ["count", f"p{i}_units", f"p{i}"]]
    T12 = "eia923_plant_fuel_annual"
    pf = read(T12, usecols=["entity", "variable", "ts_utc", "value", "node", "geo"])
    ly12 = pf.ts_utc.str[:4].max()
    pg = pf[(pf.variable == "net_generation") & (pf.ts_utc.str[:4] == ly12) & pf.entity.str.endswith(":ALL:ALL")].drop_duplicates("entity").sort_values("value", ascending=False)
    for i, r in enumerate(pg.head(5).itertuples()):
        rows.append(row(T12, r.entity, "net_generation", r.ts_utc, r.value, f"g{i}", f"{r.node} {r.geo}"))
        spec.append(["val", f"g{i}_mwh", f"g{i}"])
    m24 = [f"{ly12}-{mm:02d}" for mm in range(1, 13)]
    for m_ in m24:
        a_, c_ = SAL[("US", "RES", m_)], CUS[("US", "RES", m_)]
        rows += [row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, "us_mwh", m_), row(T1, c_.entity, "customers", c_.ts_utc, c_.value, "us_cus", m_)]
    spec += [["sum", "us_mwh", "us_mwh"], ["mean", "us_cus", "us_cus"], ["ratio", "mwh_home", "us_mwh", "us_cus"], ["ratio", "g0_homes", "g0_mwh", "mwh_home"]]
    f = answer("q256", "What is the country's largest power plant, and how much electricity does it make?", "", spec, rows, [T11, T12, T1],
               f"By capacity: EIA-860M, its {vint} edition, the generators in operation (status OP) in the states and DC, nameplate MW summed by plant. By electricity made: EIA-923, {ly12} (the newest full year held), "
               f"each plant's net generation from all fuels. Homes: the plant's year over the average home's use of {ly12} (EIA-861M, residential sales over customers).")
    g = A["q256"]["figures"]
    g.update({"by_capacity": [(pname.loc[p, "name"], pname.loc[p].state, GRP[plant_main.loc[p]], f[f"p{i}_mw"]) for i, p in enumerate(top_pl)],
              "by_generation": [(r.node, r.geo, r.value) for r in pg.head(5).itertuples()], "gen_year": ly12, "vintage": vint,
              "cap_top_techs": sorted(op[op.plant_id == top_pl[0]].technology.unique())})
    c0 = g["by_capacity"][0]; g0 = g["by_generation"][0]
    A["q256"]["sentence"] = (f"By capacity, {c0[0]} in {c0[1]} ({c0[3]:,.0f} MW, {c0[2]}); then {g['by_capacity'][1][0]} ({g['by_capacity'][1][3]:,.0f} MW) and {g['by_capacity'][2][0]} ({g['by_capacity'][2][3]:,.0f} MW). "
                             f"By electricity made in {ly12}, {g0[0].replace(': Total', '')} ({g0[2] / 1e6:.1f} million MWh, enough for about {f['g0_homes'] / 1e6:.1f} million average homes); "
                             f"then {g['by_generation'][1][0].replace(': Total', '')} ({g['by_generation'][1][2] / 1e6:.1f} million).")

    # ---------------- q257: the largest battery
    bt = op[op.technology == "Batteries"]
    bcap = bt.groupby("plant_id").capacity_mw.sum().sort_values(ascending=False)
    top_b = list(bcap.index[:5])
    rows = []; spec = []
    for i, pid in enumerate(top_b):
        for r in bt[bt.plant_id == pid].itertuples():
            ts = f"{int(r.operating_year)}-{int(r.operating_month):02d}-01T00:00:00Z"
            rows.append(row(T11, r.entity_id, "capacity_mw (nameplate)", ts, r.capacity_mw, f"b{i}", f"{r.name} ({r.state})"))
            if r.energy_capacity_mwh == r.energy_capacity_mwh:
                rows.append(row(T11, r.entity_id, "energy_capacity_mwh", ts, r.energy_capacity_mwh, f"b{i}_e", f"{r.name} ({r.state})"))
        spec += [["sum", f"b{i}_mw", f"b{i}"], ["count", f"b{i}_units", f"b{i}"]]
        if any(x["role"] == f"b{i}_e" for x in rows):
            spec += [["sum", f"b{i}_mwh", f"b{i}_e"]]
    for r in bt.itertuples():
        rows.append(row(T11, r.entity_id, "capacity_mw (nameplate)", f"{int(r.operating_year)}-{int(r.operating_month):02d}-01T00:00:00Z", r.capacity_mw, "all_b", f"{r.name} ({r.state})"))
    spec += [["sum", "all_b_mw", "all_b"], ["share", "b0_share", "b0_mw", "all_b_mw"]]
    f = answer("q257", "What is the largest battery on the US grid, and where is it?", "", spec, rows, [T11],
               f"EIA-860M, its {vint} edition, the battery generators in operation (technology Batteries, status OP) in the states and DC: nameplate MW summed by plant, and the energy they hold (MWh) where EIA gives it. "
               "A battery site built in phases counts as one plant when EIA gives it one plant number.")
    g = A["q257"]["figures"]
    g.update({"top": [(pname.loc[p, "name"], pname.loc[p].state, f[f"b{i}_mw"], f.get(f"b{i}_mwh")) for i, p in enumerate(top_b)], "n_battery_plants": int(bcap.size), "vintage": vint,
              "largest_plant_mw": float(plant_cap.max())})
    b0 = g["top"][0]
    A["q257"]["sentence"] = (f"{b0[0]} in {b0[1]}: {b0[2]:,.0f} MW" + (f" holding {b0[3]:,.0f} MWh (about {b0[3] / b0[2]:.1f} hours at full power)" if b0[3] else "") +
                             f", {f['b0_share']:.1f}% of the country's {f['all_b_mw'] / 1e3:.1f} GW of grid batteries. Then {g['top'][1][0]} ({g['top'][1][1]}, {g['top'][1][2]:,.0f} MW) and {g['top'][2][0]} ({g['top'][2][1]}, {g['top'][2][2]:,.0f} MW). "
                             f"The largest power plant of any kind holds {g['largest_plant_mw']:,.0f} MW.")

    # ---------------- q258: how many plants, and how many are solar farms
    rows = []; spec = []
    for pid in plant_cap.index:
        rows.append(row(T11, f"eia860:{pid}", "capacity_mw (nameplate), plant sum", "", plant_cap.loc[pid], f"pl_{plant_main.loc[pid] or 'unknown'}", f"{pname.loc[pid, "name"]} ({pname.loc[pid].state})"))
    for k in sorted(set(plant_main.values)):
        spec += [["count", f"n_{k or 'unknown'}", f"pl_{k or 'unknown'}"], ["sum", f"mw_{k or 'unknown'}", f"pl_{k or 'unknown'}"]]
    f = answer("q258", "How many power plants does the country have, and what share of them are solar farms?", "", spec, rows, [T11],
               f"EIA-860M, its {vint} edition: plants in the states and DC with at least one generator in operation (status OP), 1 MW and up; each plant is classed by the kind of generator holding most of its capacity (on a tie, such as a solar farm with a battery of the same MW, by the kind that is not storage). "
               "Rooftop panels are not plants in EIA-860M. A row here is a plant, its value the plant's nameplate MW summed from its generators.")
    g = A["q258"]["figures"]
    nall = len(plant_cap); mwall = float(plant_cap.sum())
    kinds = sorted(set(plant_main.values), key=lambda k: -f[f"n_{k or 'unknown'}"])
    g.update({"n_plants": nall, "mw_all": mwall, "order": [GRP[k] for k in kinds], "vintage": vint})
    for k in kinds:
        g[f"pct_n_{k or 'unknown'}"] = f[f"n_{k or 'unknown'}"] / nall * 100; g[f"pct_mw_{k or 'unknown'}"] = f[f"mw_{k or 'unknown'}"] / mwall * 100
    A["q258"]["sentence"] = (f"{nall:,} plants of 1 MW and up were running in the {vint} edition, and {f['n_solar']:,} of them ({g['pct_n_solar']:.0f}%) are solar farms, more than any other kind; "
                             f"they hold {g['pct_mw_solar']:.0f}% of the capacity. Gas plants: {f['n_natural_gas']:,} ({g['pct_n_natural_gas']:.0f}% of plants, {g['pct_mw_natural_gas']:.0f}% of capacity); "
                             f"wind {f['n_wind']:,}; coal {f['n_coal']:,} ({g['pct_mw_coal']:.0f}% of capacity).")

    # ---------------- q259: capacity switched on in 2026, by state
    lm11 = int(og[og.operating_year == 2026].operating_month.max())
    new = og[(og.operating_year.isin([2025, 2026])) & (og.operating_month <= lm11)]
    rows = []; spec = []
    for r in new.itertuples():
        y = int(r.operating_year)
        rows.append(row(T11, r.entity_id, "capacity_mw (nameplate)", f"{y}-{int(r.operating_month):02d}-01T00:00:00Z", r.capacity_mw, f"{r.state}_{y}", f"{r.name} {GRP[r.technology_group]}"))
        rows.append(row(T11, r.entity_id, "capacity_mw (nameplate)", f"{y}-{int(r.operating_month):02d}-01T00:00:00Z", r.capacity_mw, f"US_{y}", f"{r.state} {r.name}"))
    sts = sorted(new.state.unique())
    for s_ in sts + ["US"]:
        for y in (2025, 2026):
            if any(True for _ in new[(new.state == s_) & (new.operating_year == y)].itertuples()) or s_ == "US":
                spec.append(["sum", f"{s_}_{y}", f"{s_}_{y}"])
    f = answer("q259", "Which state added the most power plant capacity in 2026, and of what kind?", "", spec, rows, [T11],
               f"EIA-860M, its {vint} edition: generators that began operating from January to {MON[lm11 - 1]} of 2026 and of 2025, by state, nameplate MW, every status in the operating table "
               "(a unit switched on and since retired is not counted). Batteries count as capacity here, as EIA counts them.")
    g = A["q259"]["figures"]
    o59 = sorted(sts, key=lambda s_: -f.get(f"{s_}_2026", 0.0))
    t0 = o59[0]
    mix = new[(new.state == t0) & (new.operating_year == 2026)].groupby("technology_group").capacity_mw.sum().sort_values(ascending=False)
    o59b = sorted(sts, key=lambda s_: -f.get(f"{s_}_2025", 0.0))
    g.update({"order_2026": o59[:10], "order_2025": o59b[:10], "lm": lm11, "top_mix": [(GRP[k], float(v)) for k, v in mix.items()], "top_share": f[f"{t0}_2026"] / f["US_2026"] * 100,
              "ca_2026": f.get("CA_2026", 0.0), "ca_rank": o59.index("CA") + 1 if "CA" in o59 else None})
    A["q259"]["sentence"] = (f"{t0}: from January to {MON[lm11 - 1]} 2026 it switched on {f[t0 + '_2026'] / 1e3:.1f} GW, {g['top_share']:.0f}% of the country's {f['US_2026'] / 1e3:.1f} GW, most of it "
                             f"{g['top_mix'][0][0]} ({g['top_mix'][0][1] / 1e3:.1f} GW) and {g['top_mix'][1][0]} ({g['top_mix'][1][1] / 1e3:.1f} GW). Next came {o59[1]} ({f[o59[1] + '_2026'] / 1e3:.1f} GW) and {o59[2]} ({f[o59[2] + '_2026'] / 1e3:.1f} GW); "
                             f"California was {g['ca_rank']}th ({g['ca_2026'] / 1e3:.1f} GW). The same months of 2025: {o59b[0]} first ({f[o59b[0] + '_2025'] / 1e3:.1f} GW).")

    # ---------------- q260: how much capacity is young
    rows = []; spec = []
    for r in op.itertuples():
        y = int(r.operating_year)
        band = "since2021" if y >= 2021 else ("over50" if y <= 1976 else "mid")
        rows.append(row(T11, r.entity_id, "capacity_mw (nameplate)", f"{y}-{int(r.operating_month):02d}-01T00:00:00Z", r.capacity_mw, band, f"{r.state} {r.name} {GRP[r.technology_group]}"))
    spec = [["sum", "since2021", "since2021"], ["sum", "over50", "over50"], ["sum", "mid", "mid"]]
    f = answer("q260", "How much of the country's power plant capacity was switched on in the last five years?", "", spec, rows, [T11],
               f"EIA-860M, its {vint} edition, the generators in operation (status OP) in the states and DC, nameplate MW by the year each began operating: since January 2021 (2021 to {MON[lm11 - 1]} 2026), "
               "and 1976 or before (50 years and older, as in q172). Batteries count as capacity, as EIA counts them; nameplate is not what a plant gives on a hot afternoon.")
    g = A["q260"]["figures"]
    tot = f["since2021"] + f["over50"] + f["mid"]
    nmix = op[op.operating_year >= 2021].groupby("technology_group").capacity_mw.sum().sort_values(ascending=False)
    g.update({"total_mw": tot, "since2021_pct": f["since2021"] / tot * 100, "over50_pct": f["over50"] / tot * 100, "new_mix": [(GRP[k], float(v), float(v) / f["since2021"] * 100) for k, v in nmix.items()], "vintage": vint})
    A["q260"]["sentence"] = (f"{g['since2021_pct']:.0f}%: of the {tot / 1e3:,.0f} GW running in the {vint} edition, {f['since2021'] / 1e3:,.0f} GW began operating in 2021 or later, more than the {f['over50'] / 1e3:,.0f} GW "
                             f"({g['over50_pct']:.0f}%) that is 50 years old or more." if f["since2021"] > f["over50"] else
                             f"{g['since2021_pct']:.0f}%: of the {tot / 1e3:,.0f} GW running in the {vint} edition, {f['since2021'] / 1e3:,.0f} GW began operating in 2021 or later, less than the {f['over50'] / 1e3:,.0f} GW ({g['over50_pct']:.0f}%) that is 50 years old or more.") + \
        f" Of the new: {g['new_mix'][0][0]} {g['new_mix'][0][2]:.0f}%, {g['new_mix'][1][0]} {g['new_mix'][1][2]:.0f}%, {g['new_mix'][2][0]} {g['new_mix'][2][2]:.0f}%."

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_o.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersO.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
