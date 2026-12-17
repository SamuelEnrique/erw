"""Chain 920, Part K, route 1: answer the twenty questions of questions_k.md (q161 to q180) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q161.csv to q180.csv,
their .py and .do files, and answersK.json beside this file. Reads warehouse/output read-only; every table read
has the verdict public in docs/licenses.md ("Public now").
Usage: python build_k.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(161, 181)]
ET = "America/New_York"
STATES = ['AK', 'AL', 'AR', 'AZ', 'CA', 'CO', 'CT', 'DC', 'DE', 'FL', 'GA', 'HI', 'IA', 'ID', 'IL', 'IN', 'KS', 'KY', 'LA', 'MA', 'MD', 'ME', 'MI', 'MN', 'MO', 'MS',
          'MT', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA', 'VT', 'WA', 'WI', 'WV', 'WY']


def row(table, entity, variable, ts, value, role, label=""):
    return {"table": table, "entity": entity, "variable": variable, "ts_utc": ts, "value": float(value), "role": role, "label": str(label)}


def main():
    CT = "America/Chicago"

    # ================= AG. The pump and the meter
    # ---------------- q161 to q164: weekly retail fuel prices (regular, diesel)
    T = "eia_retail_fuel_prices"
    fp = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    REG, DSL = "eia:EMM_EPMR_PTE_NUS_DPG", "eia:EMD_EPD2D_PTE_NUS_DPG"
    rg = fp[fp.entity == REG].sort_values("ts_utc")
    ds = fp[fp.entity == DSL].sort_values("ts_utc")
    rows = [row(T, r.entity, "retail_price", r.ts_utc, r.value, f"w{r.ts_utc[2:4]}", r.ts_utc[:10]) for r in rg.itertuples() if r.ts_utc[:4] in ("2025", "2026")]
    spec = []
    for y in ("25", "26"):
        spec += [["min", f"lo{y}", f"w{y}"], ["argmin", f"lo{y}_wk", f"w{y}"], ["max", f"hi{y}", f"w{y}"], ["argmax", f"hi{y}_wk", f"w{y}"],
                 ["diff", f"gap{y}", f"hi{y}", f"lo{y}"], ["pct", f"gap{y}_pct", f"hi{y}", f"lo{y}"], ["count", f"n{y}", f"w{y}"]]
    last26 = rg[rg.ts_utc < "2027"].ts_utc.max()[:10]
    f = answer("q161", "In which week of 2026 was a gallon of regular gasoline cheapest, in which dearest, and how far apart were they?", "", spec, rows, [T],
               f"EIA weekly retail price of regular gasoline, US average, dollars a gallon, the weeks dated in 2025 and in 2026 (to {last26}). Before inflation.")
    A["q161"]["sentence"] = (f"Cheapest in the week of {f['lo26_wk']} (${f['lo26']:.2f}), dearest in the week of {f['hi26_wk']} (${f['hi26']:.2f}): {f['gap26'] * 100:.0f} cents, {f['gap26_pct']:.0f}% apart, "
                             f"over {f['n26']:.0f} weeks to {last26}. In 2025: ${f['lo25']:.2f} ({f['lo25_wk']}) to ${f['hi25']:.2f} ({f['hi25_wk']}), {f['gap25'] * 100:.0f} cents ({f['gap25_pct']:.0f}%).")

    both = rg.merge(ds, on="ts_utc", suffixes=("_g", "_d"))
    cheaper = both[both.value_d < both.value_g]
    rows = []
    lw = cheaper.iloc[-1] if len(cheaper) else None
    if lw is not None:
        rows += [row(T, DSL, "retail_price", lw.ts_utc, lw.value_d, "d_last", lw.ts_utc[:10]), row(T, REG, "retail_price", lw.ts_utc, lw.value_g, "g_last", lw.ts_utc[:10])]
    rows += [row(T, DSL, "retail_price", r.ts_utc, r.value_d, "d_cheaper", r.ts_utc[:10]) for r in cheaper.itertuples()]
    rows += [row(T, DSL, "retail_price", r.ts_utc, r.value_d, "d_all", r.ts_utc[:10]) for r in both.itertuples()]
    rows += [row(T, DSL, "retail_price", r.ts_utc, r.value_d, "d26", r.ts_utc[:10]) for r in both.itertuples() if r.ts_utc[:4] == "2026"]
    rows += [row(T, REG, "retail_price", r.ts_utc, r.value_g, "g26", r.ts_utc[:10]) for r in both.itertuples() if r.ts_utc[:4] == "2026"]
    nw = both.iloc[-1]
    rows += [row(T, DSL, "retail_price", nw.ts_utc, nw.value_d, "d_now", nw.ts_utc[:10]), row(T, REG, "retail_price", nw.ts_utc, nw.value_g, "g_now", nw.ts_utc[:10])]
    spec = [["val", "d_last", "d_last"], ["val", "g_last", "g_last"], ["count", "n_cheaper", "d_cheaper"], ["count", "n_all", "d_all"], ["share", "cheaper_share", "n_cheaper", "n_all"],
            ["mean", "d26", "d26"], ["mean", "g26", "g26"], ["diff", "gap26", "d26", "g26"], ["val", "d_now", "d_now"], ["val", "g_now", "g_now"], ["diff", "gap_now", "d_now", "g_now"]]
    f = answer("q162", "When did a gallon of diesel last cost less than a gallon of regular gasoline?", "", spec, rows, [T],
               f"EIA weekly retail prices, US averages, diesel (on-highway) against regular gasoline, dollars a gallon, every week both are held ({both.ts_utc.iloc[0][:10]} to {nw.ts_utc[:10]}). "
               "A week counts when diesel is strictly below regular. Before inflation.")
    A["q162"]["figures"].update({"last_week": lw.ts_utc[:10] if lw is not None else "", "first_week": both.ts_utc.iloc[0][:10]})
    A["q162"]["sentence"] = (f"In the week of {lw.ts_utc[:10]}: diesel ${f['d_last']:.3f} against regular ${f['g_last']:.3f}. Diesel was cheaper in {f['n_cheaper']:.0f} of the {f['n_all']:.0f} weeks held since "
                             f"{both.ts_utc.iloc[0][:10]} ({f['cheaper_share']:.0f}%). In 2026 diesel averaged ${f['d26']:.2f} against ${f['g26']:.2f} ({f['gap26'] * 100:+.0f} cents); "
                             f"in the week of {nw.ts_utc[:10]}, ${f['d_now']:.2f} against ${f['g_now']:.2f}." if lw is not None else "Never in the weeks held.")

    # ---------------- q163: days of gasoline in the tanks
    T2, T3 = "eia_petroleum_stocks_weekly", "eia_product_supplied_monthly"
    st = read(T2, usecols=["entity", "variable", "ts_utc", "value"])
    gs = st[st.entity == "eia:WGTSTUS1"].sort_values("ts_utc")
    ps = read(T3, usecols=["entity", "variable", "ts_utc", "value"])
    ps = ps[ps.variable == "product_supplied_per_day"]
    gu = ps[ps.entity == "eia_product_supplied:MGFUPUS2"].sort_values("ts_utc")
    tu = ps[ps.entity == "eia_product_supplied:MTTUPUS2"].sort_values("ts_utc")
    lastm = gu.ts_utc.max()[:7]
    G = gs.iloc[-1]
    gd = pd.to_datetime(gs.ts_utc.str[:10])
    g19 = gs.iloc[(gd - (pd.Timestamp(G.ts_utc[:10]) - pd.Timedelta(days=364 * 7))).abs().argsort()[:1]].iloc[0]
    m12 = sorted(gu.ts_utc.str[:7].unique())[-12:]
    rows = [row(T2, G.entity, "stocks", G.ts_utc, G.value, "g_now", G.ts_utc[:10]), row(T2, g19.entity, "stocks", g19.ts_utc, g19.value, "g_19", g19.ts_utc[:10])]
    rows += [row(T3, r.entity, "product_supplied_per_day", r.ts_utc, r.value, "use12", r.ts_utc[:7]) for r in gu.itertuples() if r.ts_utc[:7] in m12]
    rows += [row(T3, r.entity, "product_supplied_per_day", r.ts_utc, r.value, "use19", r.ts_utc[:7]) for r in gu.itertuples() if "2018-12" <= r.ts_utc[:7] <= "2019-11"]
    spec = [["val", "g_now", "g_now"], ["mean", "use12", "use12"], ["ratio", "days_now", "g_now", "use12"],
            ["val", "g_19", "g_19"], ["mean", "use19", "use19"], ["ratio", "days_19", "g_19", "use19"], ["count", "m12", "use12"], ["count", "m19", "use19"]]
    f = answer("q163", "If the refineries stopped, how many days of gasoline does the country keep in its tanks?", "", spec, rows, [T2, T3],
               f"Stocks: EIA weekly, total motor gasoline (finished and blending components), thousand barrels, the week to {G.ts_utc[:10]} and the same week of 2019 ({g19.ts_utc[:10]}). "
               f"Use: EIA product supplied of finished motor gasoline, thousand barrels a day, the mean of the latest 12 months held ({m12[0]} to {m12[-1]}) and of December 2018 to November 2019. "
               "Days = stocks over a day's use; a stock in pipelines and terminals, not all of it ready at a pump.")
    A["q163"]["sentence"] = (f"About {f['days_now']:.0f} days: {f['g_now'] / 1000:,.0f} million barrels in the week to {G.ts_utc[:10]}, against {f['use12'] / 1000:.2f} million barrels a day used "
                             f"({m12[0]} to {m12[-1]}). In the same week of 2019: {f['days_19']:.0f} days ({f['g_19'] / 1000:,.0f} million barrels, {f['use19'] / 1000:.2f} million a day).")

    # ---------------- q164: the household kWh against the gallon since 2016
    T4 = "eia_retail_electricity_prices"
    ep = read(T4, usecols=["entity", "variable", "ts_utc", "value"])
    er = ep[ep.entity == "eia:retail_price:US:RES"]
    rows = [row(T4, r.entity, "retail_price", r.ts_utc, r.value, f"e{r.ts_utc[2:4]}", r.ts_utc[:7]) for r in er.itertuples()
            if r.ts_utc[:4] in ("2016", "2026") and int(r.ts_utc[5:7]) <= 9]
    rows += [row(T, r.entity, "retail_price", r.ts_utc, r.value, f"g{r.ts_utc[2:4]}", r.ts_utc[:10]) for r in rg.itertuples()
             if r.ts_utc[:4] in ("2016", "2026") and int(r.ts_utc[5:7]) <= 9]
    spec = [["mean", "e16", "e16"], ["mean", "e26", "e26"], ["pct", "e_pct", "e26", "e16"], ["count", "e16n", "e16"], ["count", "e26n", "e26"],
            ["mean", "g16", "g16"], ["mean", "g26", "g26"], ["pct", "g_pct", "g26", "g16"], ["count", "g16n", "g16"], ["count", "g26n", "g26"]]
    f = answer("q164", "Has a kilowatt-hour for homes risen faster than a gallon of gasoline since 2016?", "", spec, rows, [T4, T],
               "Electricity: EIA-861M average residential price, US, USD/MWh (shown as cents a kWh), the plain mean of January to September of 2016 and of 2026. "
               "Gasoline: EIA weekly retail regular, US average, the plain mean of the weeks dated January to September. Before inflation.")
    A["q164"]["sentence"] = (f"{'Yes' if f['e_pct'] > f['g_pct'] else 'No'}: from January to September, the household kilowatt-hour rose {f['e_pct']:.0f}% from 2016 to 2026 "
                             f"({f['e16'] / 10:.2f} to {f['e26'] / 10:.2f} cents), the gallon of regular {f['g_pct']:.0f}% (${f['g16']:.2f} to ${f['g26']:.2f}).")

    # ================= AH. Homes through the year
    T = "eia_retail_sales_monthly"
    rs = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    p_ = rs.entity.str.split(":", expand=True)
    rs = rs.assign(kind=p_[1], st=p_[2], sec=p_[3], m=rs.ts_utc.str[:7])
    res = rs[rs.sec == "RES"]
    W, S = ("2024-12", "2025-01", "2025-02"), ("2025-06", "2025-07", "2025-08")
    rows = []; spec = []; have = []
    for s_ in STATES + ["US"]:
        x = res[(res.st == s_) & res.m.isin(W + S)]
        if len(x) != 12:
            continue
        have.append(s_)
        for r in x.itertuples():
            k = ("ws" if r.m in W else "ss") if r.kind == "retail_sales" else ("wc" if r.m in W else "sc")
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{s_}_{k}", r.m))
        spec += [["sum", f"{s_}_ws", f"{s_}_ws"], ["mean", f"{s_}_wc", f"{s_}_wc"], ["ratio", f"{s_}_wpc", f"{s_}_ws", f"{s_}_wc"],
                 ["sum", f"{s_}_ss", f"{s_}_ss"], ["mean", f"{s_}_sc", f"{s_}_sc"], ["ratio", f"{s_}_spc", f"{s_}_ss", f"{s_}_sc"],
                 ["pct", f"{s_}_w_over_s", f"{s_}_wpc", f"{s_}_spc"]]
    f = answer("q165", "In which states do homes use more electricity in winter than in summer?", "", spec, rows, [T],
               "EIA-861M, residential retail sales (MWh) and residential customers, by state: December 2024 to February 2025 (winter) against June to August 2025 (summer); "
               "each season's sales over its mean customers, so a home's use, not the state's. Electricity only: a home heated by gas or oil uses that fuel in winter too.")
    win = sorted([s_ for s_ in have if s_ != "US" and f[f"{s_}_w_over_s"] > 0], key=lambda s_: -f[f"{s_}_w_over_s"])
    A["q165"]["figures"].update({"winter_states": win, "n_winter": len(win), "states_held": len([s_ for s_ in have if s_ != "US"])})
    top = ", ".join(f"{s_} {f[f'{s_}_w_over_s']:+.0f}%" for s_ in win[:5])
    A["q165"]["sentence"] = (f"In {len(win)} of the {len(have) - 1} held (states and DC), a home used more in December to February than in June to August: {top}. "
                             f"Across the US a home used {f['US_wpc'] * 1000:,.0f} kWh in the winter months against {f['US_spc'] * 1000:,.0f} in the summer ({f['US_w_over_s']:+.0f}%).")

    rows = []; spec = []; have = []
    for s_ in STATES + ["US"]:
        x = res[(res.st == s_) & res.m.str[:4].isin(["2015", "2025"])]
        if len(x) != 48:
            continue
        have.append(s_)
        for r in x.itertuples():
            k = ("s" if r.kind == "retail_sales" else "c") + r.m[2:4]
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{s_}_{k}", r.m))
        spec += [["sum", f"{s_}_s15", f"{s_}_s15"], ["mean", f"{s_}_c15", f"{s_}_c15"], ["ratio", f"{s_}_pc15", f"{s_}_s15", f"{s_}_c15"],
                 ["sum", f"{s_}_s25", f"{s_}_s25"], ["mean", f"{s_}_c25", f"{s_}_c25"], ["ratio", f"{s_}_pc25", f"{s_}_s25", f"{s_}_c25"],
                 ["pct", f"{s_}_pct", f"{s_}_pc25", f"{s_}_pc15"]]
    f = answer("q166", "In which states does the average home use less electricity than ten years ago?", "", spec, rows, [T],
               "EIA-861M, residential retail sales (MWh) over the year's mean residential customers, by state, 2015 against 2025, whole years. Weather differs between the two years.")
    less = sorted([s_ for s_ in have if s_ != "US" and f[f"{s_}_pct"] < 0], key=lambda s_: f[f"{s_}_pct"])
    A["q166"]["figures"].update({"less_states": less, "n_less": len(less)})
    A["q166"]["sentence"] = (f"In {len(less)} of the {len(have) - 1} held: " + ", ".join(f"{s_} {f[f'{s_}_pct']:+.0f}%" for s_ in less[:6]) +
                             f". Across the US a home used {f['US_pc25'] * 1000:,.0f} kWh in 2025 against {f['US_pc15'] * 1000:,.0f} in 2015 ({f['US_pct']:+.1f}%).")

    # ================= AI. The reserve, in days
    spr = st[st.entity == "eia:WCSSTUS1"].sort_values("ts_utc")
    N = spr.iloc[-1]
    e20 = spr[spr.ts_utc <= "2020-12-31"].iloc[-1]
    pk = spr.loc[spr.value.idxmax()]
    rows = [row(T2, N.entity, "stocks", N.ts_utc, N.value, "now", N.ts_utc[:10]), row(T2, e20.entity, "stocks", e20.ts_utc, e20.value, "end20", e20.ts_utc[:10]),
            row(T2, pk.entity, "stocks", pk.ts_utc, pk.value, "peak", pk.ts_utc[:10])]
    tm12 = sorted(tu.ts_utc.str[:7].unique())[-12:]
    rows += [row(T3, r.entity, "product_supplied_per_day", r.ts_utc, r.value, "use12", r.ts_utc[:7]) for r in tu.itertuples() if r.ts_utc[:7] in tm12]
    rows += [row(T3, r.entity, "product_supplied_per_day", r.ts_utc, r.value, "use20", r.ts_utc[:7]) for r in tu.itertuples() if r.ts_utc[:4] == "2020"]
    spec = [["val", "now", "now"], ["mean", "use12", "use12"], ["ratio", "days_now", "now", "use12"], ["val", "end20", "end20"], ["mean", "use20", "use20"],
            ["ratio", "days_20", "end20", "use20"], ["val", "peak", "peak"], ["ratio", "days_peak_at_today_use", "peak", "use12"]]
    f = answer("q167", "How many days of the country's oil use would the emergency reserve cover now, against its fullest?", "", spec, rows, [T2, T3],
               f"Reserve: EIA weekly, crude oil in the Strategic Petroleum Reserve, thousand barrels, the week to {N.ts_utc[:10]}, the end of 2020 and its fullest week ({pk.ts_utc[:10]}). "
               f"Use: EIA product supplied of crude oil and petroleum products, thousand barrels a day, the mean of {tm12[0]} to {tm12[-1]} and of 2020 (a year of the pandemic). "
               "The table of use begins in 2017, so the fullest week is set against today's use. Days of all oil use, not of imports; the reserve cannot be drawn all at once.")
    T10 = "eia_petroleum_supply_weekly"
    su = read(T10, usecols=["entity", "variable", "ts_utc", "value"])
    nrows = [row(T10, r.entity, r.variable, r.ts_utc, r.value, "net_all26" if r.entity == "eia:WTTNTUS2" else "net_crude26", r.ts_utc[:10])
             for r in su.itertuples() if r.entity in ("eia:WTTNTUS2", "eia:WCRNTUS2") and r.ts_utc[:4] == "2026"]
    nspec = [["mean", "net_all26", "net_all26"], ["count", "net_all26_weeks", "net_all26"], ["max", "net_all26_max", "net_all26"],
             ["mean", "net_crude26", "net_crude26"], ["ratio", "days_net_crude", "now", "net_crude26"]]
    CSVROWS["q167"] = CSVROWS["q167"] + nrows
    A["q167"]["spec"] = A["q167"]["spec"] + nspec
    A["q167"]["tables"] = A["q167"]["tables"] + [T10]
    A["q167"]["figures"].update(B.compute(CSVROWS["q167"], A["q167"]["spec"]))
    A["q167"]["careful"] += (" Added after round Y9: net imports from EIA's weekly supply estimates (eia:WTTNTUS2 crude oil and petroleum products, eia:WCRNTUS2 crude oil), thousand barrels a day, "
                             "the weeks dated in 2026; a negative figure is a net export.")
    A["q167"]["sentence"] = (f"About {f['days_now']:.0f} days: {f['now'] / 1000:,.0f} million barrels against {f['use12'] / 1000:.1f} million barrels a day used ({tm12[0]} to {tm12[-1]}). "
                             f"At the end of 2020 it held {f['days_20']:.0f} days of that year's use; at its fullest ({f['peak'] / 1000:,.0f} million) it would hold {f['days_peak_at_today_use']:.0f} days of today's. "
                             f"In 2026 the US exported more oil than it imported, {-A['q167']['figures']['net_all26'] / 1000:.1f} million barrels a day net, but imported {A['q167']['figures']['net_crude26'] / 1000:.1f} million of crude net: "
                             f"the reserve holds {A['q167']['figures']['days_net_crude']:.0f} days of that.")

    # ================= AJ. Who makes the power, and who uses it
    # ---------------- q168: a record month in 2026, by state (all sectors)
    al = rs[(rs.kind == "retail_sales") & (rs.sec == "ALL")]
    rows = []; spec = []; have = []
    for s_ in STATES + ["US"]:
        x = al[al.st == s_]
        if len(x) == 0:
            continue
        have.append(s_)
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{s_}_m", r.m) for r in x.itertuples()]
        spec += [["max", f"{s_}_max", f"{s_}_m"], ["argmax", f"{s_}_max_m", f"{s_}_m"], ["count", f"{s_}_n", f"{s_}_m"]]
    lastm = al.m.max()
    f = answer("q168", "In how many states was a month of 2026 the month of most electricity used ever?", "", spec, rows, [T],
               f"EIA-861M, retail sales of electricity, all sectors, MWh, each state's months from {al.m.min()} to {lastm}; 'ever' means since {al.m.min()[:4]}, the first month the table holds. "
               "A month's total, so a 31-day month weighs more than a 30-day one.")
    rec = sorted([s_ for s_ in have if s_ != "US" and f[f"{s_}_max_m"][:4] == "2026"])
    A["q168"]["figures"].update({"record_states": rec, "n_record": len(rec), "states_held": len(have) - 1})
    A["q168"]["sentence"] = (f"In {len(rec)} of the {len(have) - 1} held (January to {lastm}): " + ", ".join(f"{s_} ({f[f'{s_}_max_m']})" for s_ in rec) +
                             f". The US's own record month is {f['US_max_m']} ({f['US_max'] / 1e6:,.1f} million MWh).")

    # ---------------- q169: generation against retail sales, by state, 2025
    T5 = "eia_state_generation_monthly"
    gn = read(T5, usecols=["entity", "variable", "ts_utc", "value"])
    q_ = gn.entity.str.split(":", expand=True)
    gn = gn.assign(st=q_[2], src=q_[3], y=gn.ts_utc.str[:4], mm=gn.ts_utc.str[5:7])
    rows = []; spec = []; have = []
    for s_ in STATES + ["US"]:
        g_ = gn[(gn.st == s_) & (gn.src == "ALL") & (gn.y == "2025")]
        u_ = al[(al.st == s_) & (al.m.str[:4] == "2025")]
        if len(g_) != 12 or len(u_) != 12:
            continue
        have.append(s_)
        rows += [row(T5, r.entity, "net_generation", r.ts_utc, r.value, f"{s_}_g", r.ts_utc[:7]) for r in g_.itertuples()]
        rows += [row(T, r.entity, "retail_sales", r.ts_utc, r.value, f"{s_}_u", r.m) for r in u_.itertuples()]
        spec += [["sum", f"{s_}_g", f"{s_}_g"], ["sum", f"{s_}_u", f"{s_}_u"], ["ratio", f"{s_}_r", f"{s_}_g", f"{s_}_u"]]
    f = answer("q169", "Which states make more electricity than they use, and which use more than they make?", "", spec, rows, [T5, T],
               "Made: EIA-923 net generation, all sources and sectors, by state, 2025. Used: EIA-861M retail sales, all sectors, 2025. Ratio = made over sold. "
               "Retail sales leave out losses on the wires and power used where it is made, so a state near 1.1 makes about what it uses; the ratio is not a flow measured at the border.")
    od = sorted([s_ for s_ in have if s_ != "US"], key=lambda s_: -f[f"{s_}_r"])
    A["q169"]["figures"].update({"order": od})
    A["q169"]["sentence"] = ("Most made for each unit sold: " + ", ".join(f"{s_} {f[f'{s_}_r']:.1f}x" for s_ in od[:5]) + "; least: " +
                             ", ".join(f"{s_} {f[f'{s_}_r']:.2f}x" for s_ in od[-5:][::-1]) + f". The US: {f['US_r']:.2f}x (2025).")

    # ---------------- q170: gas and coal at noon against 7 pm, December 2025 (13 regions summed)
    T6 = "eia930_region_fuel_hourly"
    keep = []
    for ch in read(T6, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        a_ = ch[(ch.ts_utc >= "2025-12-01T06") & (ch.ts_utc < "2026-01-01T06")]
        b_ = ch[(ch.entity == "eia930:TEX") & (ch.variable == "net_generation_wind_mw") & (ch.ts_utc >= "2026-01-01T06") & (ch.ts_utc < "2026-12-15T06")]
        if len(a_):
            keep.append(("dec", a_))
        if len(b_):
            keep.append(("tex", b_))
    dec = pd.concat([x for k, x in keep if k == "dec"])
    tex = pd.concat([x for k, x in keep if k == "tex"])
    cnt = dec.groupby("ts_utc").entity.nunique()
    dec = dec[dec.ts_utc.isin(cnt[cnt == 13].index)]
    nh_full = int((cnt == 13).sum()); nh_all = int(len(cnt))
    dec = dec.assign(fos=dec.variable.isin(["net_generation_natural_gas_mw", "net_generation_coal_mw"]))
    hh = dec.assign(fv=dec.value.where(dec.fos, 0.0)).groupby("ts_utc").agg(fos=("fv", "sum"), all=("value", "sum"))
    hh.index = pd.to_datetime(hh.index, utc=True)
    loc = hh.index.tz_convert(CT).hour
    rows = []
    for (ts, r), h in zip(hh.iterrows(), loc):
        t_ = ts.strftime("%Y-%m-%dT%H:00:00Z")
        rows.append(row(T6, "eia930:13 regions", "net_generation_natural_gas_mw + net_generation_coal_mw, summed over the 13 regions", t_, r["fos"], f"f{h:02d}", t_[:13]))
        rows.append(row(T6, "eia930:13 regions", "net generation of every source, summed over the 13 regions", t_, r["all"], f"a{h:02d}", t_[:13]))
    spec = []
    for h in range(24):
        spec += [["sum", f"F{h:02d}", f"f{h:02d}"], ["sum", f"A{h:02d}", f"a{h:02d}"], ["share", f"s{h:02d}", f"F{h:02d}", f"A{h:02d}"]]
    spec += [["diff", "gap_19_12", "s19", "s12"], ["count", "days12", "f12"]]
    f = answer("q170", "On a December evening, how much more of the country's power comes from gas and coal than at noon?", "", spec, rows, [T6],
               f"EIA-930 hourly net generation by source, EIA's 13 regions of the lower 48 summed, December 2025 (Central time days), each hour named by its start in Central time; "
               f"{nh_full} of the month's {nh_all} hours have all 13 regions and are used. Share = gas and coal over all sources (storage counted as a source, by its sign).")
    lo_h = min(range(24), key=lambda h: f[f"s{h:02d}"]); hi_h = max(range(24), key=lambda h: f[f"s{h:02d}"])
    A["q170"]["figures"].update({"lowest_hour": lo_h, "highest_hour": hi_h})
    A["q170"]["sentence"] = (f"Gas and coal made {f['s12']:.0f}% of the lower 48's power from noon to 1 pm Central in December 2025, and {f['s19']:.0f}% from 7 to 8 pm ({f['gap_19_12']:+.0f} points). "
                             f"Their share was lowest from {lo_h}:00 to {lo_h + 1}:00 ({f[f's{lo_h:02d}']:.1f}%) and highest from {hi_h}:00 to {hi_h + 1}:00 ({f[f's{hi_h:02d}']:.1f}%).")

    # ---------------- q171 to q173: EIA-860M, reactors, old capacity, the oldest plant
    T7 = "eia860m_operating_generators"
    og = read(T7, usecols=["entity_id", "plant_id", "state", "name", "technology", "nameplate_mw", "operating_year", "operating_month", "vintage", "eia_status"])
    vint = og.vintage.iloc[0]
    st_counts = og.eia_status.value_counts().to_dict()
    og = og[og.eia_status == "OP"]
    REF = 2026
    nu = og[og.technology == "Nuclear"]
    rows = [row(T7, r.entity_id, "operating_year", vint, r.operating_year, "yr", f"{r.name}; {r.state}") for r in nu.itertuples()]
    rows += [row(T7, r.entity_id, "operating_year", vint, r.operating_year, "old", f"{r.name}; {r.state}") for r in nu.itertuples() if REF - r.operating_year >= 50]
    rows += [row(T7, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, "mw", f"{r.name}; {r.state}") for r in nu.itertuples()]
    rows += [row(T7, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, "mw_old", f"{r.name}; {r.state}") for r in nu.itertuples() if REF - r.operating_year >= 50]
    spec = [["count", "n", "yr"], ["count", "n_old", "old"], ["share", "old_share", "n_old", "n"], ["mean", "mean_year", "yr"], ["min", "oldest", "yr"], ["argmin", "oldest_at", "yr"],
            ["max", "newest", "yr"], ["argmax", "newest_at", "yr"], ["sum", "mw", "mw"], ["sum", "mw_old", "mw_old"], ["share", "mw_old_share", "mw_old", "mw"]]
    f = answer("q171", "How many of the country's nuclear reactors are older than 50 years?", "", spec, rows, [T7],
               f"EIA-860M of {vint}, generators whose technology is Nuclear and whose EIA status is OP (operating); the table's standby and out-of-service units are left out "
               f"(its statuses: {st_counts}). Age = {REF} less the first operating year (50 years or more: first operating in {REF - 50} or before). "
               "EIA counts each reactor's generator; a reactor's licence and upgrades are not in the table.")
    A["q171"]["sentence"] = (f"{f['n_old']:.0f} of the {f['n']:.0f} nuclear generating units running ({f['old_share']:.0f}%) first ran in {REF - 50} or before, {f['mw_old_share']:.0f}% of the nuclear capacity. "
                             f"The average first ran in {f['mean_year']:.0f}; the oldest in {f['oldest']:.0f} ({f['oldest_at']}), the newest in {f['newest']:.0f} ({f['newest_at']}).")

    rows = []; spec = []
    techs = og.groupby("technology").nameplate_mw.sum().sort_values(ascending=False)
    for tech in techs.index:
        if not tech:
            continue
        u = og[og.technology == tech]
        o = u[REF - u.operating_year >= 50]
        rows.append(row(T7, f"eia860m:{tech}", f"nameplate_mw summed over its {len(u)} generators", vint, u.nameplate_mw.sum(), "all", tech))
        if len(o):
            rows.append(row(T7, f"eia860m:{tech}", f"nameplate_mw summed over its {len(o)} generators first operating in {REF - 50} or before", vint, o.nameplate_mw.sum(), "old", tech))
            rows.append(row(T7, f"eia860m:{tech}", f"nameplate_mw summed over its {len(o)} generators first operating in {REF - 50} or before", vint, o.nameplate_mw.sum(), f"old_{tech}", tech))
            rows.append(row(T7, f"eia860m:{tech}", f"nameplate_mw summed over its {len(u)} generators", vint, u.nameplate_mw.sum(), f"all_{tech}", tech))
            spec += [["val", f"old_{tech}", f"old_{tech}"], ["val", f"all_{tech}", f"all_{tech}"], ["share", f"sh_{tech}", f"old_{tech}", f"all_{tech}"]]
    spec = [["sum", "all", "all"], ["sum", "old", "old"], ["share", "old_share", "old", "all"]] + spec
    f = answer("q172", "What share of the country's power plant capacity is more than 50 years old?", "", spec, rows, [T7],
               f"EIA-860M of {vint}, generators with EIA status OP (operating), nameplate MW, by technology; old = first operating in {REF - 50} or before. A unit rebuilt in place keeps its first year unless EIA records a new unit.")
    olds = sorted([t_ for t_ in techs.index if f"old_{t_}" in f], key=lambda t_: -f[f"old_{t_}"])
    A["q172"]["figures"].update({"old_order": olds})
    A["q172"]["sentence"] = (f"{f['old_share']:.0f}%: {f['old'] / 1000:,.0f} GW of the {f['all'] / 1000:,.0f} GW running first ran in {REF - 50} or before. Most of it: " +
                             ", ".join(f"{t_} {f[f'old_{t_}'] / 1000:,.0f} GW ({f[f'sh_{t_}']:.0f}% of its kind)" for t_ in olds[:4]) + ".")

    y0 = og.operating_year.min()
    first = og[og.operating_year <= y0 + 2].sort_values(["operating_year", "operating_month"])
    nonh = og[~og.technology.isin(["Conventional Hydroelectric", "Hydroelectric Pumped Storage"])]
    y1 = nonh.operating_year.min()
    first_nh = nonh[nonh.operating_year == y1]
    rows = [row(T7, r.entity_id, "operating_year", vint, r.operating_year, "first", f"{r.name}; {r.state}; {r.technology}; {r.nameplate_mw} MW") for r in first.itertuples()]
    rows += [row(T7, r.entity_id, "operating_year", vint, r.operating_year, "first_nh", f"{r.name}; {r.state}; {r.technology}; {r.nameplate_mw} MW") for r in first_nh.itertuples()]
    rows += [row(T7, r.entity_id, "operating_year", vint, r.operating_year, "pre1940", f"{r.name}; {r.state}; {r.technology}") for r in og.itertuples() if r.operating_year < 1940]
    spec = [["min", "oldest", "first"], ["argmin", "oldest_at", "first"], ["min", "oldest_nh", "first_nh"], ["argmin", "oldest_nh_at", "first_nh"], ["count", "n_pre1940", "pre1940"]]
    f = answer("q173", "What is the oldest power plant still running in the US, and what does it burn?", "", spec, rows, [T7],
               f"EIA-860M of {vint}, generators with EIA status OP (operating), the first operating year EIA records for each generator; the oldest, the oldest that is not water power, and the count first operating before 1940. "
               "A plant's oldest generator is not the plant's whole: many old plants have newer units too.")
    A["q173"]["sentence"] = (f"The oldest generator still running first ran in {f['oldest']:.0f}: {f['oldest_at']}. Not counting water power, the oldest first ran in {f['oldest_nh']:.0f}: {f['oldest_nh_at']}. "
                             f"{f['n_pre1940']:.0f} generators still running first ran before 1940.")

    # ---------------- q174: natural gas produced, January to August of each year
    T8 = "eia_primary_energy_monthly"
    pe = read(T8, usecols=["entity", "variable", "ts_utc", "value"])
    ng = pe[(pe.entity == "eia:NGPRBUS") & (pe.variable == "production")]
    lmm = int(ng.ts_utc.max()[5:7])
    rows = [row(T8, r.entity, "production", r.ts_utc, r.value, f"y{r.ts_utc[:4]}", r.ts_utc[:7]) for r in ng.itertuples() if int(r.ts_utc[5:7]) <= lmm]
    yrs = sorted({r["role"][1:] for r in rows})
    spec = [["sum", f"y{y}", f"y{y}"] for y in yrs] + [["pct", "pct25", "y2026", "y2025"], ["pct", "pct16", "y2026", "y2016"]]
    f = answer("q174", "Did the US produce more natural gas in 2026 than in any year before?", "", spec, rows, [T8],
               f"EIA Monthly Energy Review, US natural gas (dry) production, trillion Btu, January to {MON[lmm - 1]} of each year from {yrs[0]} ({ng.ts_utc.max()[:7]} is the latest month held). "
               "Energy content, not cubic feet.")
    rank = 1 + sum(1 for y in yrs if f[f"y{y}"] > f["y2026"])
    A["q174"]["figures"].update({"rank_2026": rank, "years": len(yrs)})
    best = max(yrs, key=lambda y: f[f"y{y}"])
    A["q174"]["sentence"] = (f"{'Yes' if rank == 1 else 'No'}: January to {MON[lmm - 1]} 2026 {f['y2026']:,.0f} trillion Btu, {f['pct25']:+.1f}% on 2025 and {f['pct16']:+.0f}% on 2016; "
                             f"rank {rank} of the {len(yrs)} years held" + ("" if rank == 1 else f" (the most: {best}, {f[f'y{best}']:,.0f})") + ".")

    # ---------------- q175, q176: nuclear against coal, wind and sun against nuclear (US, January to September)
    us = gn[(gn.st == "US") & gn.y.isin(["2025", "2026"])]
    lm = int(us[us.y == "2026"].mm.max())
    us = us[us.mm.astype(int) <= lm]
    rows = [row(T5, r.entity, "net_generation", r.ts_utc, r.value, f"{r.src}{r.y[2:]}", r.ts_utc[:7]) for r in us.itertuples() if r.src in ("NUC", "COW", "WND", "SUN", "DPV", "ALL")]
    rows += [row(T5, r.entity, "net_generation", r.ts_utc, r.value, f"{r.src}_{r.ts_utc[:7]}", r.ts_utc[:7]) for r in us.itertuples() if r.src in ("NUC", "COW") and r.y == "2026"]
    spec = []
    for y in ("25", "26"):
        spec += [["sum", f"NUC{y}", f"NUC{y}"], ["sum", f"COW{y}", f"COW{y}"], ["sum", f"WND{y}", f"WND{y}"], ["sum", f"SUN{y}", f"SUN{y}"], ["sum", f"DPV{y}", f"DPV{y}"], ["sum", f"ALL{y}", f"ALL{y}"],
                 ["pct", f"nuc_over_coal{y}", f"NUC{y}", f"COW{y}"]]
    for k in range(1, lm + 1):
        spec += [["val", f"NUC_2026-{k:02d}", f"NUC_2026-{k:02d}"], ["val", f"COW_2026-{k:02d}", f"COW_2026-{k:02d}"]]
    f = answer("q175", "Did nuclear power make more electricity than coal this year?", "", spec, rows, [T5],
               f"EIA-923 net generation, US, all sectors, MWh, January to {MON[lm - 1]} of 2025 and 2026; coal is EIA's 'all coal products' (COW).")
    nm = [k for k in range(1, lm + 1) if f[f"NUC_2026-{k:02d}"] > f[f"COW_2026-{k:02d}"]]
    A["q175"]["figures"].update({"months_nuclear_led": [MON[k - 1] for k in nm]})
    A["q175"]["sentence"] = (f"{'Yes' if f['NUC26'] > f['COW26'] else 'No'}: January to {MON[lm - 1]} 2026 nuclear {f['NUC26'] / 1e6:,.0f} million MWh, coal {f['COW26'] / 1e6:,.0f} million "
                             f"({f['nuc_over_coal26']:+.0f}%; in 2025 {f['nuc_over_coal25']:+.0f}%). Nuclear led in {len(nm)} of the {lm} months" + (f" ({', '.join(MON[k - 1] for k in nm)})." if 0 < len(nm) < lm else "."))
    spec = []
    for y in ("25", "26"):
        spec += [["sum", f"NUC{y}", f"NUC{y}"], ["sum", f"WND{y}", f"WND{y}"], ["sum", f"SUN{y}", f"SUN{y}"], ["sum", f"DPV{y}", f"DPV{y}"],
                 ["pct", f"ws_over_nuc{y}", f"WS{y}", f"NUC{y}"], ["pct", f"wsd_over_nuc{y}", f"WSD{y}", f"NUC{y}"]]
    rows2 = [dict(r) for r in rows if r["role"][:3] in ("NUC", "WND", "SUN", "DPV") and "_" not in r["role"]]
    for r in list(rows2):
        if r["role"][:3] in ("WND", "SUN"):
            rows2.append(dict(r, role="WS" + r["role"][3:]))
        if r["role"][:3] in ("WND", "SUN", "DPV"):
            rows2.append(dict(r, role="WSD" + r["role"][3:]))
    spec = [s for s in spec if s[0] != "pct"] + [["sum", "WS25", "WS25"], ["sum", "WS26", "WS26"], ["sum", "WSD25", "WSD25"], ["sum", "WSD26", "WSD26"]] + [s for s in spec if s[0] == "pct"]
    f = answer("q176", "Did wind and sun together make more electricity than nuclear this year?", "", spec, rows2, [T5],
               f"EIA-923 net generation, US, MWh, January to {MON[lm - 1]} of 2025 and 2026: wind, utility-scale solar (SUN) and small-scale solar on roofs (DPV, EIA's estimate) against nuclear.")
    yrows = []; yspec = []
    allus = gn[(gn.st == "US") & gn.src.isin(["NUC", "WND", "SUN"]) & (gn.mm.astype(int) <= lm)]
    yrs_ = sorted(allus.y.unique())
    for r in allus.itertuples():
        yrows.append(row(T5, r.entity, "net_generation", r.ts_utc, r.value, f"{'n' if r.src == 'NUC' else 'ws'}_{r.y}", r.ts_utc[:7]))
    for y in yrs_:
        yspec += [["sum", f"ws_{y}", f"ws_{y}"], ["sum", f"n_{y}", f"n_{y}"], ["ratio", f"r_{y}", f"ws_{y}", f"n_{y}"]]
    f2 = B.compute(yrows, yspec)
    above = [y for y in yrs_ if f2[f"r_{y}"] > 1]
    CSVROWS["q176"] = CSVROWS["q176"] + yrows
    A["q176"]["spec"] = A["q176"]["spec"] + yspec
    A["q176"]["figures"].update(f2)
    A["q176"]["figures"].update({"first_year": yrs_[0], "years_above": ",".join(above)})
    A["q176"]["sentence"] = (f"{'Yes' if f['WS26'] > f['NUC26'] else 'No'}: January to {MON[lm - 1]} 2026 wind and utility solar made {f['WS26'] / 1e6:,.0f} million MWh against nuclear's {f['NUC26'] / 1e6:,.0f} "
                             f"({f['ws_over_nuc26']:+.0f}%; 2025 {f['ws_over_nuc25']:+.0f}%). With rooftop solar: {f['WSD26'] / 1e6:,.0f} million ({f['wsd_over_nuc26']:+.0f}%). "
                             f"Of the years from {yrs_[0]}, January to {MON[lm - 1]}, wind and utility solar made more than nuclear in: {', '.join(above) or 'none'}.")

    # ================= AK. Texas by the hour
    T9 = "ercot_all_hub_prices_history"
    keep = []
    for ch in read(T9, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        a_ = ch[(ch.entity == "ercot:HB_HUBAVG") & (ch.variable == "spp_dam") &
                (((ch.ts_utc >= "2025-12-01T06") & (ch.ts_utc < "2026-01-01T06")) | ((ch.ts_utc >= "2026-12-01T06") & (ch.ts_utc < "2026-12-15T06")))]
        if len(a_):
            keep.append(a_)
    dp = pd.concat(keep).drop_duplicates(["ts_utc"]).sort_values("ts_utc")
    dp = dp.assign(h=pd.to_datetime(dp.ts_utc, utc=True).dt.tz_convert(CT).dt.hour, y=dp.ts_utc.str[:4])
    rows = [row(T9, r.entity, "spp_dam", r.ts_utc, r.value, f"d{r.y[2:]}_{r.h:02d}", r.ts_utc[:13]) for r in dp.itertuples()]
    spec = []
    for y in ("25", "26"):
        spec += [["mean", f"m{y}_{h:02d}", f"d{y}_{h:02d}"] for h in range(24)]
        spec += [["count", f"n{y}_00", f"d{y}_00"]]
    f = answer("q177", "If you could run a dishwasher at any hour in Texas, when is power cheapest in December?", "", spec, rows, [T9],
               "ERCOT day-ahead settlement point prices at the hub average (HB_HUBAVG), USD/MWh, each hour named by its start in Central time; December 2025 (31 days) and 1 to 14 December 2026. "
               "Wholesale prices, not what a retail plan charges; a time-of-use plan follows them only in part.")
    for y in ("25", "26"):
        lo = min(range(24), key=lambda h: f[f"m{y}_{h:02d}"]); hi = max(range(24), key=lambda h: f[f"m{y}_{h:02d}"])
        A["q177"]["figures"].update({f"cheapest_hour_{y}": lo, f"dearest_hour_{y}": hi})
    g = A["q177"]["figures"]
    c25, d25 = g["cheapest_hour_25"], g["dearest_hour_25"]
    A["q177"]["sentence"] = (f"In December 2025 the cheapest hour was {c25}:00 to {c25 + 1}:00 Central (${f[f'm25_{c25:02d}']:.0f} a MWh on average), "
                             f"the dearest {d25}:00 to {d25 + 1}:00 (${f[f'm25_{d25:02d}']:.0f}); 3 am cost ${f['m25_03']:.0f}, noon ${f['m25_12']:.0f}. "
                             f"In 1 to 14 December 2026: cheapest {g['cheapest_hour_26']}:00, dearest {g['dearest_hour_26']}:00.")

    # ---------------- q178: Texas's wind by the hour, 2026
    tex = tex.drop_duplicates(["ts_utc"]).sort_values("ts_utc")
    tex = tex.assign(h=pd.to_datetime(tex.ts_utc, utc=True).dt.tz_convert(CT).dt.hour)
    rows = [row(T6, r.entity, r.variable, r.ts_utc, r.value, f"h{r.h:02d}", r.ts_utc[:13]) for r in tex.itertuples()]
    spec = [["mean", f"m{h:02d}", f"h{h:02d}"] for h in range(24)] + [["count", "n00", "h00"]]
    f = answer("q178", "Does Texas's wind blow harder at night than in the day?", "", spec, rows, [T6],
               "EIA-930 hourly net generation from wind, EIA's Texas region (ERCOT), MW, 1 January to 14 December 2026 (Central time days), the mean of each hour of the day named by its start in Central time. "
               "Wind farms' output, which follows the wind where the farms stand.")
    lo = min(range(24), key=lambda h: f[f"m{h:02d}"]); hi = max(range(24), key=lambda h: f[f"m{h:02d}"])
    night = sum(f[f"m{h:02d}"] for h in range(0, 6)) / 6; day = sum(f[f"m{h:02d}"] for h in range(10, 16)) / 6
    A["q178"]["figures"].update({"lowest_hour": lo, "highest_hour": hi, "night_0_6": night, "day_10_16": day, "night_over_day_pct": (night / day - 1) * 100})
    A["q178"]["sentence"] = (f"Yes: in 2026 Texas's wind farms gave {night / 1000:.1f} GW on average from midnight to 6 am Central, against {day / 1000:.1f} GW from 10 am to 4 pm ({(night / day - 1) * 100:+.0f}%). "
                             f"Highest at {hi}:00 ({f[f'm{hi:02d}'] / 1000:.1f} GW), lowest at {lo}:00 ({f[f'm{lo:02d}'] / 1000:.1f} GW)." if night > day else
                             f"No: in 2026 Texas's wind farms gave {night / 1000:.1f} GW on average from midnight to 6 am Central, against {day / 1000:.1f} GW from 10 am to 4 pm.")

    # ================= AL. Odd ones out: oil and water by state, 2025
    for qid, src, question, what in (("q179", "PET", "Which states still make electricity by burning oil, and how much?", "petroleum liquids (PET)"),
                                     ("q180", "HYC", "In which states do dams make most of the electricity?", "conventional hydroelectric (HYC), not pumped storage")):
        rows = []; spec = []; have = []
        for s_ in STATES + ["US"]:
            a_ = gn[(gn.st == s_) & (gn.src == "ALL") & (gn.y == "2025")]
            p_ = gn[(gn.st == s_) & (gn.src == src) & (gn.y == "2025")]
            if len(a_) != 12:
                continue
            have.append(s_)
            rows += [row(T5, r.entity, "net_generation", r.ts_utc, r.value, f"{s_}_a", r.ts_utc[:7]) for r in a_.itertuples()]
            rows += [row(T5, r.entity, "net_generation", r.ts_utc, r.value, f"{s_}_p", r.ts_utc[:7]) for r in p_.itertuples()]
            if len(p_):
                spec += [["sum", f"{s_}_p", f"{s_}_p"], ["sum", f"{s_}_a", f"{s_}_a"], ["share", f"{s_}_sh", f"{s_}_p", f"{s_}_a"]]
        f = answer(qid, question, "", spec, rows, [T5],
                   f"EIA-923 net generation, all sectors, by state, 2025: {what} over all sources. A state with no {src} row for 2025 made none EIA reports. A share of what is made in the state, not of what it uses.")
        od = sorted([s_ for s_ in have if s_ != "US" and f"{s_}_sh" in f], key=lambda s_: -f[f"{s_}_sh"])
        A[qid]["figures"].update({"order": od, "n_with": len(od)})
        if qid == "q179":
            n1 = sum(1 for s_ in od if f[f"{s_}_sh"] >= 1)
            A[qid]["figures"]["n_over_1pct"] = n1
            A[qid]["sentence"] = (f"{len(od)} of the {len(have) - 1} held (states and DC) made some electricity from oil in 2025, but only {n1} more than 1% of their own: " + ", ".join(f"{s_} {f[f'{s_}_sh']:.1f}%" for s_ in od[:5]) +
                                  f". Across the US, {f['US_sh']:.2f}%. Hawaii alone made {f['HI_p'] / f['US_p'] * 100:.0f}% of the country's oil-fired power.")
        else:
            n50 = sum(1 for s_ in od if f[f"{s_}_sh"] >= 50)
            A[qid]["figures"]["n_over_half"] = n50
            A[qid]["sentence"] = ((f"In {n50} states" if n50 != 1 else f"In one state, {od[0]},") + " dams made half or more of the electricity made there in 2025. The most: " + ", ".join(f"{s_} {f[f'{s_}_sh']:.1f}%" for s_ in od[:6]) +
                                  f". Across the US, {f['US_sh']:.1f}%.")

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_k.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersK.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
