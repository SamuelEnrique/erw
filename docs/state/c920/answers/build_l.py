"""Chain 920, Part L, route 1: answer the twenty questions of questions_l.md (q181 to q200) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q181.csv to q200.csv,
their .py and .do files, and answersL.json beside this file. Reads warehouse/output read-only; every table read
has the verdict public in docs/licenses.md ("Public now").
Usage: python build_l.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(181, 201)]
ET = "America/New_York"
STATES = ['AK', 'AL', 'AR', 'AZ', 'CA', 'CO', 'CT', 'DC', 'DE', 'FL', 'GA', 'HI', 'IA', 'ID', 'IL', 'IN', 'KS', 'KY', 'LA', 'MA', 'MD', 'ME', 'MI', 'MN', 'MO', 'MS',
          'MT', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA', 'VT', 'WA', 'WI', 'WV', 'WY']


def row(table, entity, variable, ts, value, role, label=""):
    return {"table": table, "entity": entity, "variable": variable, "ts_utc": ts, "value": float(value), "role": role, "label": str(label)}


def main():
    CT, ET = "America/Chicago", "America/New_York"

    # ================= AM. The pump and the bill
    # ---------------- q181: weeks in a row of cheaper regular gasoline
    T = "eia_retail_fuel_prices"
    fp = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    REG = "eia:EMM_EPMR_PTE_NUS_DPG"
    rg = fp[fp.entity == REG].sort_values("ts_utc").reset_index(drop=True)
    v = list(rg.value); d = [t[:10] for t in rg.ts_utc]
    run_end = {}
    k = 0
    for i in range(1, len(v)):
        k = k + 1 if v[i] < v[i - 1] else 0
        run_end[i] = k
    cur = run_end[len(v) - 1]
    best_i = max(run_end, key=lambda i: (run_end[i], -i))
    best = run_end[best_i]
    i0 = len(v) - 1 - cur
    rows = [row(T, REG, "retail_price", rg.ts_utc[i], v[i], "streak", d[i]) for i in range(i0 + 1, len(v))]
    rows += [row(T, REG, "retail_price", rg.ts_utc[i0], v[i0], "start", d[i0]), row(T, REG, "retail_price", rg.ts_utc[len(v) - 1], v[-1], "now", d[-1])]
    rows += [row(T, REG, "retail_price", rg.ts_utc[i], v[i], "best_run", d[i]) for i in range(best_i - best + 1, best_i + 1)]
    spec = [["val", "start", "start"], ["val", "now", "now"], ["diff", "fall", "now", "start"], ["pct", "fall_pct", "now", "start"], ["count", "streak_weeks", "streak"],
            ["count", "best_run_weeks", "best_run"]]
    f = answer("q181", "How many weeks in a row has a gallon of regular gasoline got cheaper, going into Christmas?", "", spec, rows, [T],
               f"EIA weekly retail price of regular gasoline, US average, dollars a gallon, every week held ({d[0]} to {d[-1]}). A week counts when its price is strictly below the week before. "
               "The csv rows of a run hold each week that fell (role streak or best_run); the week it fell from is role start. Before inflation.")
    A["q181"]["figures"].update({"weeks_falling": cur, "run_from": d[i0], "run_to": d[-1], "longest_run": best, "longest_run_from": d[best_i - best], "longest_run_to": d[best_i], "runs_this_long_or_longer": sum(1 for i in run_end if run_end[i] >= cur and (i + 1 not in run_end or run_end[i + 1] == 0)) if cur else 0})
    g = A["q181"]["figures"]
    A["q181"]["sentence"] = (f"{cur} weeks in a row to the week of {d[-1]}: from ${f['start']:.3f} in the week of {d[i0]} to ${f['now']:.3f} ({f['fall'] * 100:+.0f} cents, {f['fall_pct']:+.1f}%). "
                             f"The longest run of falls held is {best} weeks, {g['longest_run_from']} to {g['longest_run_to']}.")

    # ---------------- q182: refused
    refuse("q182", "How much more does a gallon of premium cost than a gallon of regular, and has the gap grown?",
           "Refused: no table of the warehouse holds the price of premium gasoline. eia_retail_fuel_prices holds three weekly US series only: regular (EMM_EPMR), all grades together (EMM_EPM0) and on-highway diesel (EMD_EPD2D); "
           "all grades cannot be split into premium and regular.",
           ["eia_retail_fuel_prices"])

    # ---------------- q183: homes' electricity against the country's gasoline, in dollars
    T2, T3, T4 = "eia_retail_sales_monthly", "eia_product_supplied_monthly", "eia_retail_electricity_prices"
    rs = read(T2, usecols=["entity", "variable", "ts_utc", "value"])
    p_ = rs.entity.str.split(":", expand=True)
    rs = rs.assign(kind=p_[1], st=p_[2], sec=p_[3], m=rs.ts_utc.str[:7])
    ep = read(T4, usecols=["entity", "variable", "ts_utc", "value"])
    ps = read(T3, usecols=["entity", "variable", "ts_utc", "value"])
    gas = ps[(ps.entity == "eia_product_supplied:MGFUPUS1") & (ps.variable == "product_supplied")].assign(m=lambda x: x.ts_utc.str[:7])
    lastg = gas.m.max(); lmg = int(lastg[5:7])
    sales = rs[(rs.st == "US") & (rs.sec == "RES") & (rs.kind == "retail_sales")]
    price = ep[ep.entity == "eia:retail_price:US:RES"].assign(m=lambda x: x.ts_utc.str[:7])
    rg_m = rg.assign(m=rg.ts_utc.str[:7])
    rows = []; spend = {}
    for y in ("2017", "2026"):
        ms = [f"{y}-{k:02d}" for k in range(1, lmg + 1)]
        e_d = g_d = 0.0
        for m in ms:
            s_ = sales[sales.m == m].iloc[0]; pr = price[price.m == m].iloc[0]; gq = gas[gas.m == m].iloc[0]
            wk = rg_m[rg_m.m == m]
            rows += [row(T2, s_.entity, "retail_sales", s_.ts_utc, s_.value, f"es{y[2:]}", m), row(T4, pr.entity, "retail_price", pr.ts_utc, pr.value, f"ep{y[2:]}", m),
                     row(T3, gq.entity, "product_supplied", gq.ts_utc, gq.value, f"gq{y[2:]}", m)]
            rows += [row(T, r.entity, "retail_price", r.ts_utc, r.value, f"gp{y[2:]}_{m}", r.ts_utc[:10]) for r in wk.itertuples()]
            e_d += s_.value * pr.value
            g_d += gq.value * 1000 * 42 * wk.value.mean()
        spend[y] = (e_d, g_d)
    spec = [["sum", "es17", "es17"], ["sum", "es26", "es26"], ["sum", "gq17", "gq17"], ["sum", "gq26", "gq26"]]
    f = answer("q183", "Does the country spend more on electricity at home than on gasoline?", "", spec, rows, [T2, T4, T3, T],
               f"Homes' electricity: EIA-861M residential retail sales (MWh) times the residential average price (USD/MWh), each month. Gasoline: EIA product supplied of finished motor gasoline "
               f"(thousand barrels in the month, 42 gallons a barrel) times the mean of that month's weekly US retail price of regular. January to {MON[lmg - 1]} of 2017 and 2026: "
               f"the gasoline table begins in January 2017 and ends with {lastg}. Gasoline is all gasoline the country used, cars of households and of businesses alike, priced at regular "
               "(the dearer grades are not held), so it is a floor for the money spent at the pump; electricity is homes only. Before inflation.")
    A["q183"]["figures"].update({"elec_usd_2017": spend["2017"][0], "gas_usd_2017": spend["2017"][1], "elec_usd_2026": spend["2026"][0], "gas_usd_2026": spend["2026"][1],
                                 "months": lmg})
    g = A["q183"]["figures"]
    A["q183"]["sentence"] = (f"January to {MON[lmg - 1]} 2026: homes paid ${g['elec_usd_2026'] / 1e9:,.0f} billion for electricity, and the country's gasoline cost about ${g['gas_usd_2026'] / 1e9:,.0f} billion at the price of regular. "
                             f"In 2017: ${g['elec_usd_2017'] / 1e9:,.0f} billion against ${g['gas_usd_2017'] / 1e9:,.0f} billion. Homes' electricity rose {(g['elec_usd_2026'] / g['elec_usd_2017'] - 1) * 100:.0f}%, gasoline {(g['gas_usd_2026'] / g['gas_usd_2017'] - 1) * 100:.0f}%.")

    # extended after round Y10 (its readers asked for price against volume, and the answer turns on the start year): every year from 2017
    yrows = []; yspec = []; ysp = {}
    for y in range(2017, 2027):
        e_d = g_d = 0.0
        for k in range(1, lmg + 1):
            m = f"{y}-{k:02d}"
            s_ = sales[sales.m == m].iloc[0]; pr = price[price.m == m].iloc[0]; gq = gas[gas.m == m].iloc[0]
            yrows += [row(T2, s_.entity, "retail_sales", s_.ts_utc, s_.value, f"kwh_{y}", m), row(T3, gq.entity, "product_supplied", gq.ts_utc, gq.value, f"gal_{y}", m),
                      row(T4, pr.entity, "retail_price", pr.ts_utc, pr.value, f"price_{y}", m)]
            if y not in (2017, 2026):   # the weekly gasoline prices of 2017 and 2026 are already in the file (gp17_, gp26_)
                yrows += [row(T, r.entity, "retail_price", r.ts_utc, r.value, f"gp_{m}", r.ts_utc[:10]) for r in rg_m[rg_m.m == m].itertuples()]
            e_d += s_.value * pr.value
            g_d += gq.value * 1000 * 42 * rg_m[rg_m.m == m].value.mean()
        ysp[y] = (e_d, g_d)
        yspec += [["sum", f"kwh_{y}", f"kwh_{y}"], ["sum", f"gal_{y}", f"gal_{y}"]]
    CSVROWS["q183"] = CSVROWS["q183"] + yrows
    A["q183"]["spec"] = A["q183"]["spec"] + yspec
    A["q183"]["figures"].update(B.compute(CSVROWS["q183"], A["q183"]["spec"]))
    g = A["q183"]["figures"]
    for y in range(2017, 2027):
        g[f"elec_usd_{y}"] = ysp[y][0]; g[f"gas_usd_{y}"] = ysp[y][1]
    g["elec_rose_years"] = sum(1 for y in range(2018, 2027) if ysp[y][0] > ysp[y - 1][0])
    g["elec_most_year"] = max(range(2017, 2027), key=lambda y: ysp[y][0]); g["gas_most_year"] = max(range(2017, 2027), key=lambda y: ysp[y][1])
    g["elec_faster_from"] = [y for y in range(2017, 2026) if ysp[2026][0] / ysp[y][0] > ysp[2026][1] / ysp[y][1]]
    g["n_elec_faster_from"] = len(g["elec_faster_from"])
    # homes' bill alone, every year the two electricity tables hold whole for these months (the gasoline table begins in 2017)
    ebill = {}; erows = []
    for y in sorted({m[:4] for m in sales.m}):
        ms = [f"{y}-{k:02d}" for k in range(1, lmg + 1)]
        ss = sales[sales.m.isin(ms)]; pp = price[price.m.isin(ms)]
        if len(ss) != lmg or len(pp) != lmg:
            continue
        ebill[int(y)] = sum(ss.set_index("m").value[m] * pp.set_index("m").value[m] for m in ms)
        if int(y) < 2017:
            erows += [row(T2, r.entity, "retail_sales", r.ts_utc, r.value, f"kwh_{y}", r.m) for r in ss.itertuples()]
            erows += [row(T4, r.entity, r.variable, r.ts_utc, r.value, f"price_{y}", r.m) for r in pp.itertuples()]
    CSVROWS["q183"] = CSVROWS["q183"] + erows
    g["elec_first_year"] = min(ebill); g["elec_years_held"] = len(ebill)
    g["elec_rank_2026"] = 1 + sum(1 for v in ebill.values() if v > ebill[2026])
    g["elec_rose_years_all"] = sum(1 for y in ebill if y - 1 in ebill and ebill[y] > ebill[y - 1])
    g["kwh_pct"] = (g["kwh_2026"] / g["kwh_2017"] - 1) * 100; g["gal_pct"] = (g["gal_2026"] / g["gal_2017"] - 1) * 100
    g["elec_price_pct"] = (ysp[2026][0] / g["kwh_2026"] / (ysp[2017][0] / g["kwh_2017"]) - 1) * 100
    g["gas_price_pct"] = (ysp[2026][1] / g["gal_2026"] / (ysp[2017][1] / g["gal_2017"]) - 1) * 100
    A["q183"]["careful"] += (" Extended after round Y10: the two sums for every year from 2017, and each split into volume (MWh; thousand barrels) and the average price paid "
                             "(the sum over the volume). Whether electricity or gasoline rose more depends on the start year: electricity from the years listed in elec_faster_from.")
    A["q183"]["sentence"] += (f" Homes' bill rose in {g['elec_rose_years']} of the 9 years from 2018; 2026 ranks {g['elec_rank_2026']} of the {g['elec_years_held']} years held from {g['elec_first_year']}, and it rose in {g['elec_rose_years_all']} of the {g['elec_years_held'] - 1} years since. Gasoline's bill peaked in {g['gas_most_year']} "
                              f"(${ysp[g['gas_most_year']][1] / 1e9:,.0f} billion). Since 2017 homes used {g['kwh_pct']:.0f}% more electricity, at an average price {g['elec_price_pct']:.0f}% higher; "
                              f"the country used {abs(g['gal_pct']):.0f}% {'less' if g['gal_pct'] < 0 else 'more'} gasoline, at a price {g['gas_price_pct']:.0f}% higher. "
                              f"Electricity rose more from {len(g['elec_faster_from'])} of the 9 start years 2017 to 2025 (not from " + " or ".join(str(y) for y in range(2017, 2026) if y not in g['elec_faster_from']) + ").")

    # ---------------- q184: businesses' electricity, 2021 against 2026, by state
    com = rs[(rs.sec == "COM") & (rs.kind == "retail_sales")]
    lm = int(com[com.m.str[:4] == "2026"].m.max()[5:7])
    rows = []; spec = []; have = []
    for s_ in STATES + ["US"]:
        x = com[(com.st == s_) & com.m.str[:4].isin(["2021", "2026"]) & (com.m.str[5:7].astype(int) <= lm)]
        if len(x) != 2 * lm:
            continue
        have.append(s_)
        rows += [row(T2, r.entity, "retail_sales", r.ts_utc, r.value, f"{s_}_{r.m[2:4]}", r.m) for r in x.itertuples()]
        spec += [["sum", f"{s_}_21", f"{s_}_21"], ["sum", f"{s_}_26", f"{s_}_26"], ["pct", f"{s_}_pct", f"{s_}_26", f"{s_}_21"], ["diff", f"{s_}_add", f"{s_}_26", f"{s_}_21"]]
    f = answer("q184", "In which states do businesses buy far more electricity than five years ago?", "", spec, rows, [T2],
               f"EIA-861M retail sales to the commercial sector (offices, shops, schools, data centers and the like), MWh, January to {MON[lm - 1]} of 2021 and of 2026, by state. "
               "A state's sales can move when a utility reclassifies a customer between sectors; the table does not single out data centers.")
    sts = [s_ for s_ in have if s_ != "US"]
    by_pct = sorted(sts, key=lambda s_: -f[f"{s_}_pct"]); by_add = sorted(sts, key=lambda s_: -f[f"{s_}_add"])
    add_all = sum(f[f"{s_}_add"] for s_ in sts)
    A["q184"]["figures"].update({"order_pct": by_pct, "order_add": by_add, "states_held": len(sts), "va_share_of_added": f["VA_add"] / f["US_add"] * 100,
                                 "top5_share_of_added": sum(f[f"{s_}_add"] for s_ in by_add[:5]) / f["US_add"] * 100, "n_over_20pct": sum(1 for s_ in sts if f[f"{s_}_pct"] >= 20)})
    g = A["q184"]["figures"]
    A["q184"]["sentence"] = (f"Fastest from 2021 to 2026 (January to {MON[lm - 1]}): " + ", ".join(f"{s_} {f[f'{s_}_pct']:+.0f}%" for s_ in by_pct[:5]) +
                             f"; the US {f['US_pct']:+.0f}%. Most added: " + ", ".join(f"{s_} {f[f'{s_}_add'] / 1e6:+.1f} million MWh" for s_ in by_add[:5]) +
                             f". Virginia took {g['va_share_of_added']:.0f}% of the country's added sales, the top five {g['top5_share_of_added']:.0f}%. {g['n_over_20pct']} states grew 20% or more.")

    # ================= AN. Winter so far
    # ---------------- q185: refused
    refuse("q185", "Was November 2026 colder or warmer than usual, counted in heating degree days?",
           "Refused: the warehouse's degree days (noaa_cpc_degree_days_daily, NOAA's Climate Prediction Center) end on 21 October 2026 (retrieved 23 October) and begin in January 2024. "
           "No day of November 2026 is held, and two earlier Novembers are no measure of usual. A fresh pull, which needs the owner's word, would bring November.",
           ["noaa_cpc_degree_days_daily"])

    # ---------------- q186: propane in the tanks, the same week of each year
    T5 = "eia_petroleum_stocks_weekly"
    st = read(T5, usecols=["entity", "variable", "ts_utc", "value"])
    pr = st[st.entity == "eia:WPRSTUS1"].sort_values("ts_utc").reset_index(drop=True)
    P = pr.iloc[-1]; pd_ = pd.to_datetime(pr.ts_utc.str[:10])
    rows = [row(T5, P.entity, "stocks", P.ts_utc, P.value, "now", P.ts_utc[:10])]
    yrs = []
    for k in range(1, 60):
        tgt = pd.Timestamp(P.ts_utc[:10]) - pd.Timedelta(days=364 * k)
        if tgt < pd_.iloc[0] - pd.Timedelta(days=3):
            break
        j = (pd_ - tgt).abs().idxmin()
        if abs((pd_[j] - tgt).days) > 3:
            continue
        r = pr.iloc[j]
        yrs.append(r.ts_utc[:4])
        rows.append(row(T5, r.entity, "stocks", r.ts_utc, r.value, f"y{r.ts_utc[:4]}", r.ts_utc[:10]))
        rows.append(row(T5, r.entity, "stocks", r.ts_utc, r.value, "past", r.ts_utc[:10]))
    y1 = str(int(P.ts_utc[:4]) - 1)
    spec = [["val", "now", "now"], ["val", f"y{y1}", f"y{y1}"], ["pct", "pct_last_year", "now", f"y{y1}"], ["max", "past_max", "past"], ["argmax", "past_max_wk", "past"],
            ["mean", "past_mean", "past"], ["count", "years", "past"]]
    p5 = [r for r in rows if r["role"] == "past"][:5]
    rows += [dict(r, role="five") for r in p5]
    spec += [["mean", "five_mean", "five"], ["pct", "pct_five", "now", "five_mean"]]
    f = answer("q186", "Does the country hold more or less propane than last year, going into winter?", "", spec, rows, [T5],
               f"EIA weekly ending stocks of propane and propylene, US, thousand barrels, the week to {P.ts_utc[:10]} and the week 364 days earlier in each year held (52 weeks back, the same weekday). "
               "Stocks at refineries, terminals and pipelines, and at gas plants; not the tanks in homes' yards.")
    rank = 1 + sum(1 for r in rows if r["role"] == "past" and r["value"] > f["now"])
    A["q186"]["figures"].update({"rank": rank, "first_year": min(yrs)})
    A["q186"]["sentence"] = (f"More: {f['now'] / 1000:.1f} million barrels in the week to {P.ts_utc[:10]}, {f['pct_last_year']:+.1f}% on the same week of {y1} and {f['pct_five']:+.0f}% on the five years before; "
                             f"rank {rank} of the {f['years'] + 1:.0f} same weeks held from {min(yrs)}." if f["now"] > f[f"y{y1}"] else
                             f"Less: {f['now'] / 1000:.1f} million barrels in the week to {P.ts_utc[:10]}, {f['pct_last_year']:+.1f}% on the same week of {y1} and {f['pct_five']:+.0f}% on the five years before; "
                             f"rank {rank} of the {f['years'] + 1:.0f} same weeks held from {min(yrs)}.")

    # ---------------- q187: natural gas burned, the biggest month
    T6 = "eia_primary_energy_monthly"
    pe = read(T6, usecols=["entity", "variable", "ts_utc", "value"])
    nc = pe[(pe.entity == "eia:NNTCBUS") & (pe.variable == "consumption")].sort_values("ts_utc")
    rows = [row(T6, r.entity, "consumption", r.ts_utc, r.value, "m", r.ts_utc[:7]) for r in nc.itertuples()]
    rows += [row(T6, r.entity, "consumption", r.ts_utc, r.value, f"m{r.ts_utc[:4]}", r.ts_utc[:7]) for r in nc.itertuples() if r.ts_utc[:4] in ("2025", "2026")]
    jan = nc[nc.ts_utc.str[5:7] == "01"]
    rows += [row(T6, r.entity, "consumption", r.ts_utc, r.value, "jan", r.ts_utc[:7]) for r in jan.itertuples() if r.ts_utc[:4] < "2026"]
    spec = [["max", "max", "m"], ["argmax", "max_m", "m"], ["count", "months", "m"], ["max", "max26", "m2026"], ["argmax", "max26_m", "m2026"], ["max", "max25", "m2025"],
            ["argmax", "max25_m", "m2025"], ["max", "jan_before", "jan"], ["argmax", "jan_before_m", "jan"], ["pct", "pct_on_prev_jan_record", "max26", "jan_before"]]
    f = answer("q187", "Did the country burn more natural gas in one month of 2026 than in any month before?", "", spec, rows, [T6],
               f"EIA Monthly Energy Review, US natural gas consumption (excluding supplemental gaseous fuels), trillion Btu, every month from {nc.ts_utc.iloc[0][:7]} to {nc.ts_utc.iloc[-1][:7]}. Energy content, not cubic feet.")
    rank = 1 + sum(1 for r in rows if r["role"] == "m" and r["value"] > f["max26"])
    A["q187"]["figures"].update({"rank_2026_best": rank})
    A["q187"]["sentence"] = (f"{'Yes' if rank == 1 else 'No'}: {f['max26_m']} used {f['max26']:,.0f} trillion Btu, " +
                             ("the most of any month held from 1973" if rank == 1 else f"rank {rank} of {f['months']:.0f} months (the most: {f['max_m']}, {f['max']:,.0f})") +
                             f"; the biggest January before it was {f['jan_before_m']} ({f['jan_before']:,.0f}, {f['pct_on_prev_jan_record']:+.1f}%). 2025's biggest month: {f['max25_m']} ({f['max25']:,.0f}).")

    # ---------------- q188: the day of the week, lower 48, 2025
    T7 = "eia930_daily_demand"
    dd = read(T7, usecols=["entity", "variable", "ts_utc", "value"])
    us = dd[(dd.entity == "eia930:US48") & (dd.ts_utc.str[:4] == "2025")].drop_duplicates("ts_utc").sort_values("ts_utc")
    wd = pd.to_datetime(us.ts_utc.str[:10]).dt.dayofweek
    NM = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    rows = [row(T7, r.entity, "demand_mwh", r.ts_utc, r.value, NM[w][:3], r.ts_utc[:10]) for r, w in zip(us.itertuples(), wd)]
    rows += [row(T7, r.entity, "demand_mwh", r.ts_utc, r.value, "wkday", r.ts_utc[:10]) for r, w in zip(us.itertuples(), wd) if w < 5]
    spec = [["mean", n[:3], n[:3]] for n in NM] + [["count", f"{n[:3]}_n", n[:3]] for n in NM] + [["mean", "wkday", "wkday"], ["pct", "sun_vs_wkday", "Sun", "wkday"],
                                                                                                ["pct", "sat_vs_wkday", "Sat", "wkday"], ["pct", "sun_vs_sat", "Sun", "Sat"]]
    f = answer("q188", "Which day of the week does the country use the least electricity, and how much less than a weekday?", "", spec, rows, [T7],
               f"EIA-930 daily demand of the lower 48 (US48), MWh, each day of 2025 as EIA counts it (the Eastern day), {len(us)} days; the mean of each day of the week. "
               "Holidays are left in (Christmas fell on a Thursday, the Fourth of July on a Friday).")
    lo = min(NM, key=lambda n: f[n[:3]]); hi = max(NM, key=lambda n: f[n[:3]])
    A["q188"]["figures"].update({"quietest": lo, "busiest": hi})
    A["q188"]["sentence"] = (f"{lo}: in 2025 the lower 48 used {f[lo[:3]] / 1e6:.2f} million MWh on an average {lo}, {f['sun_vs_wkday']:+.1f}% against the average weekday ({f['wkday'] / 1e6:.2f} million). "
                             f"Saturday {f['sat_vs_wkday']:+.1f}%; Sunday {f['sun_vs_sat']:+.1f}% on Saturday. The busiest day of the week: {hi} ({f[hi[:3]] / 1e6:.2f} million).")

    # ================= AO. The plants
    # ---------------- q189: capacity factor, 2025
    T8, T9, T10 = "eia_state_generation_monthly", "eia860m_operating_generators", "eia860m_retired_generators"
    gn = read(T8, usecols=["entity", "variable", "ts_utc", "value"])
    q_ = gn.entity.str.split(":", expand=True)
    gn = gn.assign(st=q_[2], src=q_[3], y=gn.ts_utc.str[:4], mm=gn.ts_utc.str[5:7])
    og = read(T9, usecols=["entity_id", "plant_id", "state", "name", "technology", "nameplate_mw", "net_summer_mw", "operating_year", "operating_month", "vintage", "eia_status"])
    rt = read(T10, usecols=["entity_id", "plant_id", "state", "name", "technology", "nameplate_mw", "net_summer_mw", "operating_year", "operating_month", "vintage", "eia_status", "retirement_date"])
    vint = og.vintage.iloc[0]
    KIND = {"NUC": lambda t: t == "Nuclear", "WND": lambda t: t in ("Onshore Wind Turbine", "Offshore Wind Turbine"),
            "SUN": lambda t: t.startswith("Solar"), "COW": lambda t: t in ("Conventional Steam Coal", "Coal Integrated Gasification Combined Cycle"),
            "NG": lambda t: t.startswith("Natural Gas")}
    HRS = [24 * x for x in (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)]
    live = og[og.eia_status.isin(["OP", "SB"])]
    rows = []; spec = []; cap_mwh = {}; miss = {}
    for k_, fn in KIND.items():
        g25 = gn[(gn.st == "US") & (gn.src == k_) & (gn.y == "2025")]
        rows += [row(T8, r.entity, "net_generation", r.ts_utc, r.value, f"{k_}_g", r.ts_utc[:7]) for r in g25.itertuples()]
        tot = 0.0; nm = 0
        for tb, df_, is_ret in ((T9, live, False), (T10, rt, True)):
            u = df_[df_.technology.fillna("").map(fn)]
            for r in u.itertuples():
                if pd.isna(r.net_summer_mw):
                    nm += 1
                    continue
                if pd.isna(r.operating_year) or pd.isna(r.operating_month):
                    nm += 1
                    continue
                oy, om = int(r.operating_year), int(r.operating_month)
                if oy > 2025:
                    continue
                m0 = om if oy == 2025 else 1
                m1 = 12
                if is_ret:
                    ry, rm = int(r.retirement_date[:4]), int(r.retirement_date[5:7])
                    if ry != 2025:
                        continue
                    m1 = rm
                if m1 < m0:
                    continue
                h = sum(HRS[m0 - 1:m1])
                tot += r.net_summer_mw * h
                rows.append(row(tb, r.entity_id, "net_summer_mw", vint if not is_ret else r.retirement_date, r.net_summer_mw, f"{k_}_cap", f"{r.name}; {r.state}; months {m0} to {m1} of 2025; {h} hours"))
        cap_mwh[k_] = tot; miss[k_] = nm
        spec += [["sum", f"{k_}_g", f"{k_}_g"]]
    f = answer("q189", "Of what the country's plants could make running flat out all year, how much did each kind make?", "", spec, rows, [T8, T9, T10],
               f"Made: EIA-923 net generation, US, all sectors, MWh, 2025 (nuclear NUC, wind WND, utility-scale solar SUN, coal COW, natural gas NG). Could make: EIA-860M of {vint}, each generator's net summer capacity (MW) "
               "times the hours of 2025 it stood, from its first month (or January) to December, or to its retirement month for a unit retired in 2025 (both months counted whole); "
               "generators operating (OP) or on standby (SB) are counted, those out of service (OS, OA) not. Net summer capacity is below what a plant gives on a cold day, so a ratio can run a little high. "
               "The label of each capacity row gives its months and hours.")
    cf = {k_: f[f"{k_}_g"] / cap_mwh[k_] * 100 for k_ in KIND}
    A["q189"]["figures"].update({f"{k_}_cap_mwh": cap_mwh[k_] for k_ in KIND})
    A["q189"]["figures"].update({f"{k_}_cf": cf[k_] for k_ in KIND})
    A["q189"]["figures"].update({f"{k_}_no_summer_mw": miss[k_] for k_ in KIND})
    NMK = {"NUC": "nuclear", "NG": "gas", "COW": "coal", "WND": "wind", "SUN": "utility solar"}
    A["q189"]["sentence"] = ("In 2025, of what they could have made running flat out all year: " + ", ".join(f"{NMK[k_]} {cf[k_]:.0f}%" for k_ in sorted(KIND, key=lambda k_: -cf[k_])) +
                             f". A gigawatt of nuclear made {cf['NUC'] / cf['SUN']:.1f} times what a gigawatt of utility solar made, and {cf['NUC'] / cf['WND']:.1f} times a gigawatt of wind.")

    # ---------------- q190: the largest power plant
    op = og[og.eia_status == "OP"]
    pl = op.groupby("plant_id").agg(mw=("nameplate_mw", "sum"), name=("name", "first"), state=("state", "first"),
                                    tech=("technology", lambda s: "; ".join(sorted(set(s.dropna().astype(str)))))).sort_values("mw", ascending=False)
    top = list(pl.index[:5])
    rows = []
    for i, pid in enumerate(top):
        u = op[op.plant_id == pid]
        rows += [row(T9, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, f"p{i + 1}", f"{r.name}; {r.state}; {r.technology}") for r in u.itertuples()]
    spec = [["sum", f"p{i + 1}", f"p{i + 1}"] for i in range(5)] + [["count", f"p{i + 1}_units", f"p{i + 1}"] for i in range(5)]
    f = answer("q190", "What is the largest power plant in the US, and what does it burn?", "", spec, rows, [T9],
               f"EIA-860M of {vint}, generators operating (OP), nameplate capacity (MW) summed by plant. Size is what a plant can give at once, not what it makes in a year.")
    A["q190"]["figures"].update({f"p{i + 1}_name": f"{pl.loc[pid, 'name']}; {pl.loc[pid, 'state']}; {pl.loc[pid, 'tech']}" for i, pid in enumerate(top)})
    g = A["q190"]["figures"]
    A["q190"]["sentence"] = (f"{pl.loc[top[0], 'name']} ({pl.loc[top[0], 'state']}), {pl.loc[top[0], 'tech']}: {f['p1']:,.0f} MW in {f['p1_units']:.0f} generators. "
                             "Next: " + "; ".join(f"{pl.loc[pid, 'name']} ({pl.loc[pid, 'state']}, {pl.loc[pid, 'tech']}) {f[f'p{i + 2}']:,.0f} MW" for i, pid in enumerate(top[1:4])) + ".")

    # ---------------- q191: nuclear's share by state, 2025
    rows = []; spec = []; have = []
    for s_ in STATES + ["US"]:
        a_ = gn[(gn.st == s_) & (gn.src == "ALL") & (gn.y == "2025")]
        n_ = gn[(gn.st == s_) & (gn.src == "NUC") & (gn.y == "2025")]
        if len(a_) != 12:
            continue
        have.append(s_)
        rows += [row(T8, r.entity, "net_generation", r.ts_utc, r.value, f"{s_}_a", r.ts_utc[:7]) for r in a_.itertuples()]
        rows += [row(T8, r.entity, "net_generation", r.ts_utc, r.value, f"{s_}_n", r.ts_utc[:7]) for r in n_.itertuples()]
        spec += [["sum", f"{s_}_a", f"{s_}_a"]]
        if len(n_):
            spec += [["sum", f"{s_}_n", f"{s_}_n"], ["share", f"{s_}_s", f"{s_}_n", f"{s_}_a"]]
    f = answer("q191", "Which states get the largest share of their electricity from nuclear plants?", "", spec, rows, [T8],
               "EIA-923 net generation, all sectors, by state, 2025: nuclear (NUC) over all sources (ALL). Made in the state, not used there. A state with no nuclear row made none.")
    sts = [s_ for s_ in have if s_ != "US"]
    for s_ in have:
        if f"{s_}_s" not in f:
            f[f"{s_}_n"] = 0.0; f[f"{s_}_s"] = 0.0
            A["q191"]["figures"].update({f"{s_}_n": 0.0, f"{s_}_s": 0.0})
    od = sorted(sts, key=lambda s_: -f[f"{s_}_s"])
    nz = [s_ for s_ in sts if f[f"{s_}_n"] > 0]
    A["q191"]["figures"].update({"order": od, "states_with_nuclear": len(nz), "states_held": len(sts), "n_half": sum(1 for s_ in sts if f[f"{s_}_s"] >= 50),
                                 "n_third": sum(1 for s_ in sts if f[f"{s_}_s"] >= 100 / 3)})
    g = A["q191"]["figures"]
    A["q191"]["sentence"] = (f"In 2025: " + ", ".join(f"{s_} {f[f'{s_}_s']:.1f}%" for s_ in od[:6]) + f". {g['n_half']} states made half or more of their power in nuclear plants, {g['n_third']} a third or more; "
                             f"{g['states_with_nuclear']} of the {len(sts)} held (states and DC) made any. Across the US, {f['US_s']:.1f}%.")

    # ---------------- q192: rooftop solar's share of solar
    usg = gn[(gn.st == "US") & gn.src.isin(["SUN", "DPV"])]
    lm2 = int(usg[usg.y == "2026"].mm.max())
    usg = usg[usg.mm.astype(int) <= lm2]
    yrs_ = sorted(usg[usg.src == "DPV"].y.unique())
    rows = [row(T8, r.entity, "net_generation", r.ts_utc, r.value, f"{r.src}_{r.y}", r.ts_utc[:7]) for r in usg.itertuples() if r.y in yrs_]
    for r in usg.itertuples():
        if r.y in yrs_:
            rows.append(row(T8, r.entity, "net_generation", r.ts_utc, r.value, f"ALL_{r.y}", r.ts_utc[:7]))
    spec = []
    for y in yrs_:
        spec += [["sum", f"DPV_{y}", f"DPV_{y}"], ["sum", f"SUN_{y}", f"SUN_{y}"], ["sum", f"ALL_{y}", f"ALL_{y}"], ["share", f"roof_{y}", f"DPV_{y}", f"ALL_{y}"]]
    f = answer("q192", "How much of the country's solar power comes from rooftops, and has that share grown or shrunk?", "", spec, rows, [T8],
               f"EIA-923 net generation, US, MWh, January to {MON[lm2 - 1]} of each year from {yrs_[0]}: small-scale solar (DPV, EIA's estimate for panels under 1 MW, on roofs mostly) against utility-scale solar (SUN). "
               "Share = small-scale over the two together.")
    hi_y = max(yrs_, key=lambda y: f[f"roof_{y}"])
    A["q192"]["figures"].update({"first_year": yrs_[0], "highest_year": hi_y})
    A["q192"]["sentence"] = (f"January to {MON[lm2 - 1]} 2026, rooftops (small-scale solar) made {f['roof_2026']:.0f}% of the country's solar power: {f['DPV_2026'] / 1e6:.0f} million MWh of {f['ALL_2026'] / 1e6:.0f} million. "
                             f"In 2016, {f['roof_2016']:.0f}%; the highest share held, {f[f'roof_{hi_y}']:.0f}% in {hi_y}. Rooftops made {f['DPV_2026'] / f['DPV_2016']:.1f} times their 2016 output, farms {f['SUN_2026'] / f['SUN_2016']:.1f} times.")

    # ---------------- q193: Texas's batteries by the hour, 2026
    T11 = "eia930_region_fuel_hourly"
    keep = []
    for ch in read(T11, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        a_ = ch[(ch.entity == "eia930:TEX") & (ch.variable == "net_generation_storage_mw") & (ch.ts_utc >= "2026-01-01T06") & (ch.ts_utc < "2026-12-15T06")]
        if len(a_):
            keep.append(a_)
    tb = pd.concat(keep).drop_duplicates(["ts_utc"]).sort_values("ts_utc")
    tb = tb.assign(h=pd.to_datetime(tb.ts_utc, utc=True).dt.tz_convert(CT).dt.hour)
    rows = [row(T11, r.entity, r.variable, r.ts_utc, r.value, f"h{r.h:02d}", r.ts_utc[:13]) for r in tb.itertuples()]
    spec = [["mean", f"m{h:02d}", f"h{h:02d}"] for h in range(24)] + [["count", "n00", "h00"]]
    f = answer("q193", "At what hour of the day do Texas's grid batteries charge, and at what hour do they give power back?", "", spec, rows, [T11],
               "EIA-930 hourly net generation from storage, EIA's Texas region (ERCOT), MW, 1 January to 14 December 2026 (Central time days), the mean of each hour of the day named by its start in Central time. "
               "Below zero the batteries take power (charge), above zero they give it.")
    lo = min(range(24), key=lambda h: f[f"m{h:02d}"]); hi = max(range(24), key=lambda h: f[f"m{h:02d}"])
    chg = [h for h in range(24) if f[f"m{h:02d}"] < 0]
    A["q193"]["figures"].update({"most_charging_hour": lo, "most_giving_hour": hi, "charging_hours": chg, "night_0_6_mean": sum(f[f"m{h:02d}"] for h in range(0, 6)) / 6})
    A["q193"]["sentence"] = (f"In 2026 Texas's batteries took the most power from {lo}:00 to {lo + 1}:00 Central ({-f[f'm{lo:02d}'] / 1000:.1f} GW on average) and gave the most from {hi}:00 to {hi + 1}:00 "
                             f"({f[f'm{hi:02d}'] / 1000:.1f} GW). They charged on average in the hours starting " + ", ".join(f"{h}:00" for h in chg) +
                             f"; from midnight to 6 am they " + ("took" if A['q193']['figures']['night_0_6_mean'] < 0 else "gave") + f" {abs(A['q193']['figures']['night_0_6_mean']):,.0f} MW on average.")

    # ================= AP. Oil and the world
    T12 = "eia_petroleum_supply_weekly"
    su = read(T12, usecols=["entity", "variable", "ts_utc", "value"])
    # ---------------- q194: imported crude against refinery input
    rows = [row(T12, r.entity, r.variable, r.ts_utc, r.value, f"{'imp' if r.entity == 'eia:WCRIMUS2' else ('net' if r.entity == 'eia:WCRNTUS2' else 'run')}{r.ts_utc[2:4]}", r.ts_utc[:10])
            for r in su.itertuples() if r.entity in ("eia:WCRIMUS2", "eia:WCRRIUS2", "eia:WCRNTUS2") and r.ts_utc[:4] in ("2016", "2026")]
    spec = []
    for y in ("16", "26"):
        spec += [["mean", f"imp{y}", f"imp{y}"], ["mean", f"run{y}", f"run{y}"], ["mean", f"net{y}", f"net{y}"], ["share", f"imp_share{y}", f"imp{y}", f"run{y}"],
                 ["share", f"net_share{y}", f"net{y}", f"run{y}"], ["count", f"n{y}", f"run{y}"]]
    last_s = su.ts_utc.max()[:10]
    f = answer("q194", "How much of the crude oil America's refineries run comes from abroad, against ten years ago?", "", spec, rows, [T12],
               f"EIA weekly estimates, thousand barrels a day, the plain mean of the weeks dated in 2016 and in 2026 (to {last_s}): imports of crude oil (WCRIMUS2) and net imports (WCRNTUS2) "
               "against refiners' net input of crude oil (WCRRIUS2). A share of imports over input, not the share of each barrel run: some imported crude is stored or sent on.")
    A["q194"]["sentence"] = (f"In 2026 the US imported {f['imp26'] / 1000:.1f} million barrels of crude a day, {f['imp_share26']:.0f}% of the {f['run26'] / 1000:.1f} million its refineries ran; net of crude exports, {f['net_share26']:.0f}%. "
                             f"In 2016: imports {f['imp_share16']:.0f}% of the {f['run16'] / 1000:.1f} million run, net {f['net_share16']:.0f}%.")

    # ---------------- q195: refused
    refuse("q195", "Does the US send more gasoline abroad than it buys from abroad?",
           "Refused: no table of the warehouse holds exports of gasoline. eia_petroleum_supply_weekly holds imports of finished motor gasoline (W_EPM0F_IM0_NUS-Z00_MBBLD) but exports only of all petroleum products together "
           "(WRPEXUS2), crude oil and distillate; eia_product_supplied_monthly holds use, not trade. The two sides of gasoline's trade cannot be set side by side. q137 answered the trade of all products.",
           ["eia_petroleum_supply_weekly", "eia_product_supplied_monthly"])

    # ---------------- q196: crude oil exports by year
    ex = su[su.entity == "eia:WCREXUS2"]
    rows = [row(T12, r.entity, r.variable, r.ts_utc, r.value, f"y{r.ts_utc[:4]}", r.ts_utc[:10]) for r in ex.itertuples()]
    yrs = sorted({r["role"][1:] for r in rows})
    spec = [["mean", f"y{y}", f"y{y}"] for y in yrs] + [["count", f"n{y}", f"y{y}"] for y in yrs] + [["pct", "pct25", "y2026", "y2025"], ["max", "wk_max", "y2026"], ["argmax", "wk_max_at", "y2026"]]
    f = answer("q196", "Did the US send more crude oil abroad in 2026 than in any year before?", "", spec, rows, [T12],
               f"EIA weekly estimates of US crude oil exports (WCREXUS2), thousand barrels a day, the plain mean of the weeks dated in each year from {yrs[0]} (the table's first year) to 2026 (to {last_s}). "
               "Weekly figures are EIA's estimates, later revised in its monthly data.")
    rank = 1 + sum(1 for y in yrs if f[f"y{y}"] > f["y2026"])
    best = max(yrs, key=lambda y: f[f"y{y}"])
    A["q196"]["figures"].update({"rank_2026": rank, "years": len(yrs), "best_year": best})
    A["q196"]["sentence"] = (f"{'Yes' if rank == 1 else 'No'}: {f['y2026'] / 1000:.2f} million barrels a day in 2026 (to {last_s}), {f['pct25']:+.1f}% on 2025; rank {rank} of the {len(yrs)} years from {yrs[0]}" +
                             ("" if rank == 1 else f" (the most: {best}, {f[f'y{best}'] / 1000:.2f} million)") + f". In {yrs[0]}: {f[f'y{yrs[0]}']:.0f} thousand barrels a day.")

    # ================= AQ. The clock and the calendar
    # ---------------- q197: the lower 48's hourly output around the clock change, 13 regions summed
    # demand_mw is held for 8 of the 13 regions in these weeks (checked: no hour has all 13), so the hour is measured by net generation,
    # which all 13 report: power made in the lower 48, which follows its use but for trade with Canada and Mexico
    T13 = "eia930_region_hourly"
    keep = []
    for ch in read(T13, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        a_ = ch[(ch.variable == "net_generation_mw") & (ch.ts_utc >= "2026-10-18T04") & (ch.ts_utc < "2026-11-16T05")]
        if len(a_):
            keep.append(a_)
    hd = pd.concat(keep).drop_duplicates(["entity", "ts_utc"])
    cnt = hd.groupby("ts_utc").entity.nunique()
    full = set(cnt[cnt == 13].index)
    hs = hd[hd.ts_utc.isin(full)].groupby("ts_utc").value.sum()
    tl = pd.to_datetime(pd.Series(hs.index), utc=True).dt.tz_convert(ET)
    loc = pd.DataFrame({"ts": list(hs.index), "v": list(hs.values), "day": tl.dt.strftime("%Y-%m-%d").values, "h": tl.dt.hour.values})
    bef = loc[(loc.day >= "2026-10-18") & (loc.day <= "2026-10-31")]
    aft = loc[(loc.day >= "2026-11-02") & (loc.day <= "2026-11-15")]
    rows = [row(T13, "eia930:13 regions", "net_generation_mw, summed over the 13 regions", r.ts, r.v, f"b{r.h:02d}", r.ts[:13]) for r in bef.itertuples()]
    rows += [row(T13, "eia930:13 regions", "net_generation_mw, summed over the 13 regions", r.ts, r.v, f"a{r.h:02d}", r.ts[:13]) for r in aft.itertuples()]
    spec = [["mean", f"B{h:02d}", f"b{h:02d}"] for h in range(24)] + [["mean", f"A{h:02d}", f"a{h:02d}"] for h in range(24)] + [["count", "nb17", "b17"], ["count", "na17", "a17"]]
    f = answer("q197", "When the clocks went back on 1 November, did the country's evening peak come an hour earlier?", "", spec, rows, [T13],
               "EIA-930 hourly net generation, EIA's 13 regions of the lower 48 summed, MW, only hours in which all 13 report; each hour named by its start in Eastern clock time. "
               "Net generation stands for use: the table's demand is held for 8 of the 13 regions in these weeks, and power made in the lower 48 differs from power used by its trade with Canada and Mexico. "
               f"Two weeks before the change (18 to 31 October 2026, {len(bef)} hours) and two after (2 to 15 November, {len(aft)} hours); 1 November is left out. "
               "The mean of each clock hour; the evening peak is the highest mean from 3 pm on. Weather also moved between the two fortnights.")
    eb = max(range(15, 24), key=lambda h: f[f"B{h:02d}"]); ea = max(range(15, 24), key=lambda h: f[f"A{h:02d}"])
    A["q197"]["figures"].update({"evening_peak_before": eb, "evening_peak_after": ea, "peak_before_mw": f[f"B{eb:02d}"], "peak_after_mw": f[f"A{ea:02d}"],
                                 "h17_change_pct": (f["A17"] / f["B17"] - 1) * 100, "h12_change_pct": (f["A12"] / f["B12"] - 1) * 100})
    g = A["q197"]["figures"]
    A["q197"]["sentence"] = (("Yes" if ea < eb else "No") + f": the lower 48's evening peak came at {eb}:00 to {eb + 1}:00 Eastern clock time in the fortnight before, at {ea}:00 to {ea + 1}:00 in the fortnight after "
                             f"({f[f'B{eb:02d}'] / 1000:,.0f} GW before, {f[f'A{ea:02d}'] / 1000:,.0f} GW after). From 5 to 6 pm output rose {g['h17_change_pct']:+.1f}%, from noon to 1 pm {g['h12_change_pct']:+.1f}%.")

    # ---------------- q198: the first two weeks of December, lower 48, EIA's daily demand
    lastd = dd[(dd.entity == "eia930:US48")].ts_utc.max()[:10]
    nd = int(lastd[8:10]) if lastd[:7] == "2026-12" else 0
    u48 = dd[dd.entity == "eia930:US48"].drop_duplicates("ts_utc")
    x25 = u48[(u48.ts_utc >= "2025-12-01") & (u48.ts_utc < f"2025-12-{nd + 1:02d}")]
    x26 = u48[(u48.ts_utc >= "2026-12-01") & (u48.ts_utc < f"2026-12-{nd + 1:02d}")]
    rows = [row(T7, r.entity, "demand_mwh", r.ts_utc, r.value, "y25", r.ts_utc[:10]) for r in x25.itertuples()]
    rows += [row(T7, r.entity, "demand_mwh", r.ts_utc, r.value, "y26", r.ts_utc[:10]) for r in x26.itertuples()]
    spec = [["sum", "y25", "y25"], ["sum", "y26", "y26"], ["pct", "pct", "y26", "y25"], ["count", "n25", "y25"], ["count", "n26", "y26"], ["max", "max25", "y25"], ["max", "max26", "y26"],
            ["argmax", "max25_at", "y25"], ["argmax", "max26_at", "y26"]]
    f = answer("q198", "Did the lower 48 use more electricity in the first two weeks of this December than in the same days of last December?", "", spec, rows, [T7],
               f"EIA-930 daily demand of the lower 48 (US48), MWh, each day as EIA counts it (the Eastern day), 1 to {nd} December of 2025 and 2026 ({lastd} is the newest day held). "
               "Weather made much of any difference; the table holds no temperature. 1 December 2025 was a Monday, 1 December 2026 a Tuesday.")
    A["q198"]["sentence"] = (f"{'Yes' if f['y26'] > f['y25'] else 'No'}: 1 to {nd} December 2026 the lower 48 used {f['y26'] / 1e6:,.1f} million MWh, against {f['y25'] / 1e6:,.1f} million on the same days of 2025 ({f['pct']:+.1f}%). "
                             f"The busiest day: {f['max26_at']} ({f['max26'] / 1e6:.1f} million MWh), against {f['max25_at']} ({f['max25'] / 1e6:.1f} million).")

    # ---------------- q199: nuclear planned, and nuclear returning
    T14 = "eia860m_planned_generators"
    pg = read(T14, usecols=["entity_id", "name", "state", "technology", "nameplate_mw", "eia_status", "eia_status_label", "planned_operation_date", "vintage"])
    pn = pg[pg.technology == "Nuclear"].sort_values("planned_operation_date")
    back = og[(og.technology == "Nuclear") & (og.eia_status != "OP")]
    rows = [row(T14, r.entity_id, "nameplate_mw", r.planned_operation_date, r.nameplate_mw, "planned", f"{r.name}; {r.state}; {r.eia_status} {r.eia_status_label}; planned {r.planned_operation_date[:7]}") for r in pn.itertuples()]
    rows += [row(T9, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, "not_running", f"{r.name}; {r.state}; status {r.eia_status}") for r in back.itertuples()]
    spec = [["count", "n_planned", "planned"], ["sum", "mw_planned", "planned"], ["count", "n_back", "not_running"], ["sum", "mw_back", "not_running"]]
    f = answer("q199", "Is any new nuclear reactor planned to switch on in the US?", "", spec, rows, [T14, T9],
               f"EIA-860M of {pg.vintage.iloc[0]}, planned generators whose technology is Nuclear, with EIA's status and planned month; and the nuclear units of the operating sheet whose status is not OP. "
               "EIA's status P: planned, regulatory approvals not begun; L: approvals pending, not under construction. A planned date is the owner's, not a promise.")
    first = pn.iloc[0] if len(pn) else None
    A["q199"]["figures"].update({"earliest": first.planned_operation_date[:7] if first is not None else "", "earliest_name": f"{first['name']}; {first.state}" if first is not None else "",
                                 "under_construction": int(pn.eia_status.isin(["U", "V", "TS"]).sum()), "not_running": [f"{r.name}; {r.eia_status}" for r in back.itertuples()]})
    g = A["q199"]["figures"]
    A["q199"]["sentence"] = (f"Planned, none under construction: {f['n_planned']:.0f} units, {f['mw_planned']:,.0f} MW, the first {first['name']}, {first.state} ({first.nameplate_mw:,.0f} MW; EIA status {first.eia_status}, {first.eia_status_label.lower().replace(". ", ", ")}), "
                             f"planned for {g['earliest']}; then " + "; ".join(f"{n_} ({grp.state.iloc[0]}), {len(grp)} units from {grp.planned_operation_date.min()[:7]}, status {', '.join(sorted(set(grp.eia_status)))}"
                                                                        for n_, grp in pn.iloc[1:].groupby("name")) + ". "
                             f"Not running but not retired: " + "; ".join(f"{r.name} ({r.state}, {r.eia_status})" for r in back.itertuples()) + ".")

    # ---------------- q200: Henry Hub, December against December
    T15 = "eia_fuel_spot_prices"
    sp = read(T15, usecols=["entity", "variable", "ts_utc", "value"])
    hh = sp[sp.entity == "eia:henry_hub"]
    last_hh = hh.ts_utc.max()[:10]
    hh = hh.assign(d=hh.ts_utc.str[:10])
    # route 2 found that comparing the full ts_utc with a bare date left out the newest day (8 December): compare dates
    dd26 = hh[(hh.d >= "2026-12-01") & (hh.d <= last_hh)]
    md = sorted(dd26.ts_utc.str[5:10])
    dd25 = hh[(hh.d >= "2025-12-01") & (hh.d <= f"2025-{md[-1]}")]
    full25 = hh[hh.ts_utc.str[:7] == "2025-12"]
    rows = [row(T15, r.entity, "spot_price", r.ts_utc, r.value, "d26", r.ts_utc[:10]) for r in dd26.itertuples()]
    rows += [row(T15, r.entity, "spot_price", r.ts_utc, r.value, "d25", r.ts_utc[:10]) for r in dd25.itertuples()]
    rows += [row(T15, r.entity, "spot_price", r.ts_utc, r.value, "m25", r.ts_utc[:10]) for r in full25.itertuples()]
    spec = [["mean", "d26", "d26"], ["mean", "d25", "d25"], ["pct", "pct", "d26", "d25"], ["count", "n26", "d26"], ["count", "n25", "d25"], ["max", "max26", "d26"], ["argmax", "max26_at", "d26"],
            ["mean", "m25", "m25"], ["max", "max_m25", "m25"]]
    f = answer("q200", "Is natural gas at the main trading hub dearer this December than last?", "", spec, rows, [T15],
               f"EIA daily Henry Hub natural gas spot price, USD per million Btu, the trading days of 1 to {int(md[-1][3:])} December 2026 and of the same span of 2025 (and all of December 2025). "
               "A wholesale price at one hub in Louisiana; homes pay a delivered price that follows it months later and in part.")
    A["q200"]["sentence"] = (f"{'Yes' if f['d26'] > f['d25'] else 'No'}: ${f['d26']:.2f} per million Btu on average over the {f['n26']:.0f} trading days of 1 to {int(md[-1][3:])} December 2026, "
                             f"against ${f['d25']:.2f} on the same days of 2025 ({f['pct']:+.0f}%). The dearest day so far: ${f['max26']:.2f} ({f['max26_at']}). December 2025 as a whole averaged ${f['m25']:.2f}.")

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_l.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersL.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
