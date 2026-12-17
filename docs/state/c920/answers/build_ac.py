"""Chain 920, Part AC, route 1: answer the twenty questions of questions_ac.md (q521 to q540) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q521.csv to q540.csv,
their .py and .do files, and answersAC.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_ac.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(521, 541)]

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


REG = ["east_midlands", "east_of_england", "london", "north_east", "north_west", "south_east", "south_west", "west_midlands", "yorkshire_humber", "scotland", "wales"]
REGNAME = {"east_midlands": "the East Midlands", "east_of_england": "the East of England", "london": "London", "north_east": "the North East", "north_west": "the North West",
           "south_east": "the South East", "south_west": "the South West", "west_midlands": "the West Midlands", "yorkshire_humber": "Yorkshire and the Humber",
           "scotland": "Scotland", "wales": "Wales", "great_britain": "Great Britain"}
MON = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def main():
    import collections
    import statistics
    import pandas as pd

    def num(s):
        return pd.to_numeric(s, errors="coerce")

    def slug(s):
        return s.lower().replace(" ", "_").replace("/", "_")

    # ================= FA. Winter at home
    # ---------------- q521: a home's gas by region of Great Britain
    T = "desnz_gb_regional_gas_consumption_annual"
    g = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    g = g[g.ts_utc.str[:4].isin(["2024", "2015"]) & g.value.notna()]
    g = g.assign(area=g.entity.str.split(":").str[1], item=g.entity.str.split(":").str[2])
    ALIAS = {"scotland": "scotland_inc_unallocated", "great_britain": "great_britain_inc_unallocated"}
    rows = []; spec = []
    for y in ("2024", "2015"):
        for a in REG + ["great_britain"]:
            for item, k in (("consumption_domestic", "c"), ("meters_domestic", "m")):
                s = g[(g.area == ALIAS.get(a, a)) & (g.item == item) & (g.ts_utc.str[:4] == y)]
                assert len(s) == 1, (a, item, y, len(s))
                assert s.unit.iloc[0] == ("MWh" if k == "c" else "count")
                rows.append(row(T, s.entity.iloc[0], s.variable.iloc[0], s.ts_utc.iloc[0], s.value.iloc[0], f"{k}_{a}_{y}", REGNAME[a]))
                spec.append(["val", f"{k}_{a}_{y}", f"{k}_{a}_{y}"])
            spec += [["ratio", f"mwh_per_home_{a}_{y}", f"c_{a}_{y}", f"m_{a}_{y}"], ["scale", f"kwh_per_home_{a}_{y}", f"mwh_per_home_{a}_{y}", 1000]]
    f = answer("q521", "Where in Britain does a home burn the most gas?", "", spec, rows, [T],
               "DESNZ's subnational gas statistics, weather corrected, domestic consumption over domestic (consuming) meters: kWh a meter, which is close to a home but "
               "not the same (a flat with a meter counts once; a home on other heating has none). The eleven regions are England's nine, Scotland and Wales; from 2015 "
               "DESNZ gives Scotland and Great Britain only with the consumption it could not allocate included, so those rows are taken for them. DESNZ's gas year "
               "2024 runs from mid-May 2024 to mid-May 2025; 2015 from October 2014 to September 2015.")
    for y in ("2024", "2015"):
        per = {a: f[f"kwh_per_home_{a}_{y}"] for a in REG}
        top = max(per, key=per.get); low = min(per, key=per.get)
        f[f"top_kwh_{y}"] = per[top]; f[f"low_kwh_{y}"] = per[low]; A["q521"]["note"] += f"{y}: most {top}, least {low}. "
    assert max(REG, key=lambda a: f[f"kwh_per_home_{a}_2024"]) == "london" and min(REG, key=lambda a: f[f"kwh_per_home_{a}_2024"]) == "south_west"
    A["q521"]["sentence"] = (f"In DESNZ's gas year 2024 a home in London burned {f['kwh_per_home_london_2024']:,.0f} kWh of gas (weather corrected), the most of Britain's "
                             f"eleven regions, against {f['kwh_per_home_south_west_2024']:,.0f} kWh in the South West, the least, and {f['kwh_per_home_great_britain_2024']:,.0f} kWh "
                             f"for Great Britain, which was {f['kwh_per_home_great_britain_2015']:,.0f} kWh in 2015.")

    # ---------------- q522: the month American homes use the most energy
    T1, T2 = "eia_retail_sales_monthly", "eia_gas_consumption_state_monthly"
    parts = []
    for ch in read(T1, usecols=["entity", "variable", "ts_utc", "value", "unit"], chunks=True):
        parts.append(ch[(ch.entity == "eia:retail_sales:US:RES") & (ch.ts_utc.str[:4] == "2025") & ch.value.notna()])
    el = pd.concat(parts); assert len(el) == 12 and set(el.unit) == {"MWh"}
    gs = read(T2, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    gs = gs[(gs.entity == "eia_gas_consumption:VRS:NUS") & (gs.ts_utc.str[:4] == "2025") & gs.value.notna()]
    assert len(gs) == 12 and set(gs.unit) == {"MMcf"}
    rows = []
    for t, d, k in ((T1, el, "elec"), (T2, gs, "gas")):
        for r in d.itertuples():
            m = int(r.ts_utc[5:7])
            rows.append(row(t, r.entity, r.variable, r.ts_utc, r.value, k, str(m)))
            if m == 5:
                rows.append(row(t, r.entity, r.variable, r.ts_utc, r.value, f"{k}_may", "5"))
    spec = []
    for k in ("elec", "gas"):
        spec += [["sum", f"{k}_year", k], ["max", f"{k}_max", k], ["argmax", f"{k}_max_month_label", k], ["argmin", f"{k}_min_month_label", k], ["val", f"{k}_may", f"{k}_may"],
                 ["ratio", f"{k}_max_over_may", f"{k}_max", f"{k}_may"]]
    f = answer("q522", "In which month do American homes use the most energy, and how much more than in May?", "", spec, rows, [T1, T2],
               "Refused in part: EIA gives no monthly total of homes' energy of every kind in the tables held. Held instead, side by side and never added (different units): "
               "electricity sold to homes, the US, a month of 2025 (EIA-861M, MWh), and natural gas delivered to homes, the US, a month of 2025 (MMcf). Heating oil, propane "
               "and wood are not in them; a home's own solar output is not in the electricity sold.")
    for k in ("elec_max_month", "elec_min_month", "gas_max_month", "gas_min_month"):
        f[k] = float(f[k + "_label"]); A["q522"]["figures"][k] = f[k]
    assert f["elec_max_month"] == 7 and f["gas_max_month"] == 1
    A["q522"]["sentence"] = (f"Refused in part (no total of every fuel is held). In 2025 American homes used the most gas in January, {f['gas_max_over_may']:.1f} times as much as "
                             f"in May, and the most electricity in July, {f['elec_max_over_may']:.1f} times as much as in May.")

    # ---------------- q523: salt caverns' share of stored gas
    T = "eia_gas_storage_type_monthly"
    st = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    st = st[st.value.notna()]; assert set(st.unit) == {"MMcf"}
    st = st.assign(m=st.ts_utc.str[:7])
    rows = []
    want = [("salt_working_gas", "2026-07", "salt_wg_2026-07"), ("all_working_gas", "2026-07", "all_wg_2026-07"), ("salt_working_gas", "2016-07", "salt_wg_2016-07"),
            ("all_working_gas", "2016-07", "all_wg_2016-07"), ("salt_withdrawals", "2026-01", "salt_wd_2026-01"), ("all_withdrawals", "2026-01", "all_wd_2026-01"),
            ("salt_base_gas", "2026-07", "salt_base_2026-07"), ("salt_total", "2026-07", "salt_total_2026-07")]
    for v, m, role in want:
        s = st[(st.variable == v) & (st.m == m)]; assert len(s) == 1, (v, m)
        rows.append(row(T, s.entity.iloc[0], v, s.ts_utc.iloc[0], s.value.iloc[0], role, m))
    for v, role in (("salt_withdrawals", "salt_wd_2025"), ("all_withdrawals", "all_wd_2025")):
        s = st[(st.variable == v) & (st.m.str[:4] == "2025")]; assert len(s) == 12
        rows += [row(T, r.entity, v, r.ts_utc, r.value, role, r.m) for r in s.itertuples()]
    assert st.m.max() == "2026-07"
    spec = [["val", r_, r_] for _, _, r_ in want] + [["sum", "salt_wd_2025", "salt_wd_2025"], ["sum", "all_wd_2025", "all_wd_2025"]]
    spec += [["share", "salt_wg_share_pct_2026-07", "salt_wg_2026-07", "all_wg_2026-07"], ["share", "salt_wg_share_pct_2016-07", "salt_wg_2016-07", "all_wg_2016-07"],
             ["share", "salt_wd_share_pct_2026-01", "salt_wd_2026-01", "all_wd_2026-01"], ["share", "salt_wd_share_pct_2025", "salt_wd_2025", "all_wd_2025"]]
    # added after round Y27 kept q523 (16 December 2026): every whole year's withdrawals 1994 to 2024 (2025 is above), and the
    # working gas at each month end of 2025, for the finding's charts; route 2 was extended first
    for y in range(1994, 2025):
        for v, k in (("salt_withdrawals", "salt"), ("all_withdrawals", "all")):
            s_ = st[(st.variable == v) & (st.m.str[:4] == str(y))]; assert len(s_) == 12, (v, y)
            rows += [row(T, r.entity, v, r.ts_utc, r.value, f"{k}_wd_{y}", r.m) for r in s_.itertuples()]
            spec.append(["sum", f"{k}_wd_{y}", f"{k}_wd_{y}"])
        spec.append(["share", f"salt_wd_share_pct_{y}", f"salt_wd_{y}", f"all_wd_{y}"])
    for k_ in range(1, 13):
        m = f"2025-{k_:02d}"
        for v, k in (("salt_working_gas", "salt"), ("all_working_gas", "all")):
            s_ = st[(st.variable == v) & (st.m == m)]; assert len(s_) == 1, (v, m)
            rows.append(row(T, s_.entity.iloc[0], v, s_.ts_utc.iloc[0], s_.value.iloc[0], f"{k}_wg_{m}", m)); spec.append(["val", f"{k}_wg_{m}", f"{k}_wg_{m}"])
        spec.append(["share", f"salt_wg_share_pct_{m}", f"salt_wg_{m}", f"all_wg_{m}"])
    f = answer("q523", "How much of the gas stored for winter sits in salt caverns, which can be drawn fastest on the coldest days?", "", spec, rows, [T],
               "EIA, underground storage by type, the US, MMcf: working gas at the end of July 2026 (the newest month held) and July 2016, and the gas withdrawn in January "
               "2026 and over 2025. Salt against all fields; the table does not say how fast each can be drawn, so the question's premise is not tested here. "
               "Added after round Y27 kept the finding: every whole year's withdrawals from 1994 (the first year salt's are held) to 2025, and the working gas at each "
               "month end of 2025 (salt held 8% to 14% of it; it is not at its most in July).")
    sh25 = [f[f"salt_wg_share_pct_2025-{k_:02d}"] for k_ in range(1, 13)]
    mx_ = max(f[f"salt_wg_2025-{k_:02d}"] for k_ in range(1, 13))
    for k_, v_ in (("salt_wg_max_2025", mx_), ("salt_wd_over_max_2025", f["salt_wd_2025"] / mx_), ("salt_wg_share_min_2025", min(sh25)), ("salt_wg_share_max_2025", max(sh25)), ("salt_wg_share_mean_2025", sum(sh25) / 12)):
        f[k_] = v_; A["q523"]["figures"][k_] = v_
    A["q523"]["sentence"] = (f"Salt caverns held {f['salt_wg_share_pct_2026-07']:.1f}% of America's working gas in storage at the end of July 2026 "
                             f"({f['salt_wg_share_pct_2016-07']:.1f}% in July 2016) but gave {f['salt_wd_share_pct_2025']:.0f}% of all the gas drawn from storage in 2025.")

    # ---------------- q524: Europe's gas, winter against summer
    T = "eurostat_gas_balance_monthly"
    eu = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    eu = eu[(eu.entity == "eurostat_gas_balance:EU27_2020") & (eu.variable == "inland_consumption_observed") & eu.value.notna()]
    assert set(eu.unit) == {"MWh"} and eu.ts_utc.str[:7].is_unique
    eu = eu.assign(m=eu.ts_utc.str[:7])
    W = ["2025-12", "2026-01", "2026-02"]; S = ["2025-06", "2025-07", "2025-08"]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "all", r.m) for r in eu.itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "w" if r.m in W else "s", r.m) for r in eu[eu.m.isin(W + S)].itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, {"2026-01": "jan", "2025-07": "jul"}[r.m], r.m) for r in eu[eu.m.isin(["2026-01", "2025-07"])].itertuples()]
    spec = [["val", "jan_2026", "jan"], ["val", "jul_2025", "jul"], ["ratio", "jan_over_jul", "jan_2026", "jul_2025"], ["sum", "winter_2025_26", "w"],
            ["sum", "summer_2025", "s"], ["ratio", "winter_over_summer", "winter_2025_26", "summer_2025"], ["max", "max_month_value", "all"], ["argmax", "max_month", "all"],
            ["count", "months_held", "all"]]
    f = answer("q524", "How much more natural gas does Europe use in a winter month than in a summer month?", "", spec, rows, [T],
               "Eurostat nrg_cb_gasm, the EU of 27, inland consumption observed, MWh, a month. Winter is December 2025 to February 2026; summer June to August 2025. "
               "The table runs from January 2015; its most in a month was January 2017. Consumption includes the power stations', not homes' alone.")
    assert f["max_month"] == "2017-01"
    A["q524"]["sentence"] = (f"The EU used {f['winter_over_summer']:.1f} times as much natural gas over December 2025 to February 2026 as over June to August 2025, "
                             f"and {f['jan_over_jul']:.1f} times as much in January 2026 as in July 2025.")

    # ================= FB. Abroad in winter
    # ---------------- q525: Switzerland in winter
    T = "bfe_switzerland_electricity_monthly"
    ch = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_final"])
    ch = ch[ch.value.notna()]; assert set(ch.unit) == {"MWh"}
    ch = ch.assign(m=ch.ts_utc.str[:7])
    HALF = {"w2425": [f"2024-{m:02d}" for m in (10, 11, 12)] + [f"2025-{m:02d}" for m in (1, 2, 3)],
            "w2526": [f"2025-{m:02d}" for m in (10, 11, 12)] + [f"2026-{m:02d}" for m in (1, 2, 3)],
            "s2025": [f"2025-{m:02d}" for m in range(4, 10)]}
    rows = []; spec = []
    for h, ms in HALF.items():
        for v in ("national_generation", "national_consumption", "imports", "exports"):
            s = ch[(ch.variable == v) & ch.m.isin(ms)]; assert len(s) == 6, (v, h)
            rows += [row(T, r.entity, v, r.ts_utc, r.value, f"{v}_{h}", r.m) for r in s.itertuples()]
            spec.append(["sum", f"{v}_{h}", f"{v}_{h}"])
        spec += [["share", f"gen_over_cons_pct_{h}", f"national_generation_{h}", f"national_consumption_{h}"], ["diff", f"net_imports_{h}", f"imports_{h}", f"exports_{h}"]]
    prov = sorted(ch[(ch.x_final.astype(str) == "0") & ch.m.isin(HALF["w2526"])].m.unique())
    f = answer("q525", "Does Switzerland make enough electricity in winter, or does it buy from its neighbours?", "", spec, rows, [T],
               "SFOE's electricity balance, MWh: national generation (Landeserzeugung, pumped storage's output in it) against national consumption (Landesverbrauch, "
               "losses in it), and imports and exports, over the winter half (October to March) and the summer half (April to September). January to March 2026 are "
               f"SFOE's provisional months ({', '.join(prov)}); the winter 2025-26 may still be revised.")
    A["q525"]["sentence"] = (f"Over the winter of 2025-26 (October to March, the last three months provisional) Switzerland generated {f['gen_over_cons_pct_w2526']:.0f}% of the "
                             f"electricity it used and imported {f['net_imports_w2526'] / 1e6:.1f} TWh more than it exported, against {f['gen_over_cons_pct_w2425']:.0f}% the winter "
                             f"before and {f['gen_over_cons_pct_s2025']:.0f}% in the summer of 2025.")

    # ---------------- q526: Ireland's wind, winter against summer
    T = "eurostat_electricity_monthly"
    parts = []
    for c_ in read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"], chunks=True):
        parts.append(c_[(c_.entity == "eurostat_elec:IE") & c_.variable.isin(["net_production:RA300", "net_production:TOTAL"]) & (c_.ts_utc.str[:4] == "2025") & c_.value.notna()])
    ie = pd.concat(parts); assert len(ie) == 24 and set(ie.unit) == {"MWh"}
    ie = ie.assign(m=ie.ts_utc.str[:7], k=ie.variable.str.split(":").str[1])
    SEA = {"winter": ["2025-01", "2025-02", "2025-12"], "summer": ["2025-06", "2025-07", "2025-08"], "year": [f"2025-{m:02d}" for m in range(1, 13)]}
    rows = []; spec = []
    for nm, ms in SEA.items():
        for k, kk in (("RA300", "wind"), ("TOTAL", "total")):
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{kk}_{nm}", r.m) for r in ie[(ie.k == k) & ie.m.isin(ms)].itertuples()]
            spec.append(["sum", f"{kk}_{nm}", f"{kk}_{nm}"])
        spec.append(["share", f"wind_share_pct_{nm}", f"wind_{nm}", f"total_{nm}"])
    f = answer("q526", "How much of Ireland's electricity comes from wind in winter, against summer?", "", spec, rows, [T],
               "Eurostat nrg_cb_pem, Ireland, net production of wind (RA300) over total net production, MWh, 2025: winter January, February and December; summer June to "
               "August. Ireland's own output, not its use (it trades with Britain).")
    pv = ie.pivot(index="m", columns="k", values="value"); sh = 100 * pv.RA300 / pv.TOTAL
    f["best_month_share_pct"] = float(sh.max()); f["worst_month_share_pct"] = float(sh.min())
    A["q526"]["note"] = f"best month {sh.idxmax()}, worst {sh.idxmin()}"
    assert sh.idxmax() == "2025-02" and sh.idxmin() == "2025-05"
    A["q526"]["sentence"] = (f"Wind made {f['wind_share_pct_winter']:.0f}% of Ireland's electricity in the winter months of 2025 (January, February, December) against "
                             f"{f['wind_share_pct_summer']:.0f}% in June to August, and {f['wind_share_pct_year']:.0f}% over the year; February was the windiest month at "
                             f"{f['best_month_share_pct']:.0f}%, May the stillest at {f['worst_month_share_pct']:.0f}%.")

    # ---------------- q527: where the EU buys its coal
    T = "eurostat_hard_coal_imports_annual"
    ci = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_partner", "x_partner_name"])
    ci = ci[ci.entity.str.startswith("eurostat_coal_imp:EU27_2020:") & ci.ts_utc.str[:4].isin(["2024", "2021"]) & ci.value.notna()]
    assert set(ci.unit) == {"t"}
    AGG = {"TOTAL", "AFR_OTH", "AME_OTH", "ASI_NME_OTH", "ASI_OTH", "EUR_OTH", "EX_SU_OTH", "NSP"}
    ci = ci.assign(p=ci.entity.str.split(":").str[2], y=ci.ts_utc.str[:4])
    rows = []; spec = []
    for y in ("2024", "2021"):
        s = ci[(ci.p == "TOTAL") & (ci.y == y)]; assert len(s) == 1
        rows.append(row(T, s.entity.iloc[0], "imports", s.ts_utc.iloc[0], s.value.iloc[0], f"total_{y}", "TOTAL")); spec.append(["val", f"total_t_{y}", f"total_{y}"])
        for r in ci[(~ci.p.isin(AGG)) & (ci.y == y)].itertuples():
            rows.append(row(T, r.entity, "imports", r.ts_utc, r.value, f"partner_{y}", r.p))
        spec += [["max", f"top_t_{y}", f"partner_{y}"], ["argmax", f"top_partner_{y}", f"partner_{y}"], ["share", f"top_share_pct_{y}", f"top_t_{y}", f"total_t_{y}"]]
        for p in ("RU", "US", "AU", "CO", "ZA", "KZ"):
            s = ci[(ci.p == p) & (ci.y == y)]; assert len(s) == 1, (p, y)
            rows.append(row(T, s.entity.iloc[0], "imports", s.ts_utc.iloc[0], s.value.iloc[0], f"{p}_{y}", p))
            spec += [["val", f"{p}_t_{y}", f"{p}_{y}"], ["share", f"share_pct_{p}_{y}", f"{p}_t_{y}", f"total_t_{y}"]]
    spec.append(["pct", "total_change_pct", "total_t_2024", "total_t_2021"])
    f = answer("q527", "Where does Europe buy its coal now, against before the war in Ukraine?", "", spec, rows, [T],
               "Eurostat nrg_ti_sff, hard coal imports of the EU of 27 by partner, tonnes, 2024 (the newest year held) and 2021, the last full year before the war. "
               "TOTAL is Eurostat's own total; Eurostat's grouped partners (others of a continent, not specified) are not ranked. Imports from outside and inside the EU "
               "both count, as Eurostat reports them by member.")
    assert f["top_partner_2024"] == "AU" and f["top_partner_2021"] == "RU"
    A["q527"]["sentence"] = (f"In 2021 Russia sent {f['share_pct_RU_2021']:.0f}% of the hard coal the EU imported; in 2024 it sent {f['share_pct_RU_2024']:.1f}%, and Australia "
                             f"({f['share_pct_AU_2024']:.0f}%) and the United States ({f['share_pct_US_2024']:.0f}%) sent the most, while the EU's coal imports fell "
                             f"{-f['total_change_pct']:.0f}%.")

    # ---------------- q528: Singapore
    T = "singstat_singapore_electricity"
    sg = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    sg = sg[sg.value.notna()]; assert set(sg.unit) == {"MWh"}
    ann = sg[sg.variable.str.startswith("m890841_") & (sg.variable != "m890841_electricity_generation")]
    yl = ann[ann.variable == "m890841_electricity_consumption"].ts_utc.str[:4].max(); assert yl == "2024"
    rows = []
    s = ann[(ann.variable == "m890841_electricity_consumption") & (ann.ts_utc.str[:4] == yl)]
    rows.append(row(T, s.entity.iloc[0], s.variable.iloc[0], s.ts_utc.iloc[0], s.value.iloc[0], "cons", yl))
    spec = [["val", "consumption", "cons"]]
    for k in ("households", "commerce_and_service_related", "industrial_related", "transport_related", "others"):
        s = ann[(ann.variable == f"m890841_{k}") & (ann.ts_utc.str[:4] == yl)]; assert len(s) == 1
        rows.append(row(T, s.entity.iloc[0], s.variable.iloc[0], s.ts_utc.iloc[0], s.value.iloc[0], k, yl))
        spec += [["val", k, k], ["share", f"share_pct_{k}", k, "consumption"]]
    gm = sg[(sg.variable == "m890831_electricity_generation") & (sg.ts_utc.str[:4] == "2025")]; assert len(gm) == 12
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "gen25", r.ts_utc[:7]) for r in gm.itertuples()]
    spec += [["sum", "generation_2025", "gen25"]]
    f = answer("q528", "How does Singapore make its electricity?", "", spec, rows, [T],
               "Refused as asked: the fuels Singapore burns to make its electricity are not in the tables held (SingStat's two tables give generation and use, not fuel). "
               "Held instead: electricity generated in 2025 (the twelve months of M890831) and electricity consumed by user in 2024 (M890841, the newest year), MWh. "
               "Households, commerce and services, industry, transport and others are SingStat's own top rows; their parts are not added again.")
    f["latest_year"] = float(yl); A["q528"]["figures"]["latest_year"] = f["latest_year"]
    A["q528"]["sentence"] = (f"Refused as asked: Singapore's fuels are not held. Held: Singapore generated {f['generation_2025'] / 1e6:.1f} TWh in 2025, and in 2024 homes used "
                             f"{f['share_pct_households']:.0f}% of its electricity, against {f['share_pct_commerce_and_service_related']:.0f}% for commerce and services and "
                             f"{f['share_pct_industrial_related']:.0f}% for industry.")

    # ---------------- q529: Estonia
    T = "statee_estonia_electricity_monthly"
    ee = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    ee = ee[ee.ts_utc.str[:4].isin(["2025", "2018"]) & ee.value.notna()]; assert set(ee.unit) == {"MWh"}
    rows = []; spec = []
    for y in ("2025", "2018"):
        for v, k in (("total_electricity_production", "production"), ("imports_of_electricity", "imports"), ("exports_of_electricity", "exports")):
            s = ee[(ee.variable == v) & (ee.ts_utc.str[:4] == y)]; assert len(s) == 12, (v, y)
            rows += [row(T, r.entity, v, r.ts_utc, r.value, f"{k}_{y}", r.ts_utc[:7]) for r in s.itertuples()]
            spec.append(["sum", f"{k}_{y}", f"{k}_{y}"])
        spec += [["diff", f"net_imports_{y}", f"imports_{y}", f"exports_{y}"]]
    f = answer("q529", "Does Estonia still make most of its own electricity?", "", spec, rows, [T],
               "Statistics Estonia KE21, MWh, the twelve months of 2025 and of 2018: production, imports and exports. Estonia's own use is taken here as production plus "
               "imports less exports (losses and storage in it); the table gives no consumption line. 2018 is the last year before its oil shale plants cut output.")
    for y in ("2025", "2018"):
        f[f"own_share_pct_{y}"] = 100 * f[f"production_{y}"] / (f[f"production_{y}"] + f[f"net_imports_{y}"])
        A["q529"]["figures"][f"own_share_pct_{y}"] = f[f"own_share_pct_{y}"]
    A["q529"]["sentence"] = (f"In 2025 Estonia made {f['production_2025'] / 1e6:.1f} TWh of electricity, {f['own_share_pct_2025']:.0f}% of what it used, and bought the rest; "
                             f"in 2018 it made {f['production_2018'] / 1e6:.1f} TWh, {f['own_share_pct_2018']:.0f}% of its use, and sold the surplus.")

    # ---------------- q530: Canada's crude oil
    T = "statcan_oil_gas_supply_monthly"
    co = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_parent"])
    co = co[(co.entity == "statcan_oil:ca") & (co.variable == "crude_oil_production") & co.value.notna()]
    assert set(co.unit) == {"m3"} and (co.x_parent.fillna("") == "").all()
    co = co.assign(y=co.ts_utc.str[:4], mo=co.ts_utc.str[5:7].astype(int))
    rows = []
    for y in ("2016", "2025"):
        s = co[co.y == y]; assert len(s) == 12
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"y{y}", r.ts_utc[:7]) for r in s.itertuples()]
    for y in ("2016", "2026"):
        s = co[(co.y == y) & (co.mo <= 7)]; assert len(s) == 7
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"jj{y}", r.ts_utc[:7]) for r in s.itertuples()]
    assert co.ts_utc.max()[:7] == "2026-07" and co.y.min() == "2016"
    spec = [["sum", "m3_2025", "y2025"], ["sum", "m3_2016", "y2016"], ["pct", "change_25_16", "m3_2025", "m3_2016"], ["sum", "m3_jj_2026", "jj2026"],
            ["sum", "m3_jj_2016", "jj2016"], ["pct", "change_jj", "m3_jj_2026", "m3_jj_2016"], ["scale", "bpd_2025", "m3_2025", 6.2898 / 365]]
    f = answer("q530", "How much crude oil does Canada produce now, against ten years ago?", "", spec, rows, [T],
               "Statistics Canada 25-10-0063-01, Canada, crude oil production (its top line: field crude, the oil sands' bitumen and equivalent products), cubic metres. "
               "2016 is the first year held. Barrels a day are the cubic metres times 6.2898 (StatCan's own factor, as the header says) over 365.")
    A["q530"]["sentence"] = (f"Canada produced {f['m3_2025'] / 1e6:.0f} million cubic metres of crude oil in 2025 (about {f['bpd_2025'] / 1e6:.1f} million barrels a day), "
                             f"{f['change_25_16']:.0f}% more than in 2016, and January to July 2026 was {f['change_jj']:.0f}% above January to July 2016.")

    # ================= FC. The plants and the lines
    # ---------------- q531: a solar farm's cost
    T = "lbnl_solar_projects"
    lb = read(T)
    lb = lb[(lb.technology == "PV") & lb.cod_year.astype(str).str[:4].isin([str(y_) for y_ in range(2010, 2025)])]   # 2010 to 2024: widened after round Y27 kept q531
    lb = lb.assign(y=lb.cod_year.astype(str).str[:4], lc=num(lb.lcoe_no_credits_2024_usd_mwh), pp=num(lb.ppa_2024_usd_mwh))
    rows = []
    for r in lb[lb.lc.notna()].itertuples():
        rows.append(row(T, r.entity_id, "lcoe_no_credits_2024_usd_mwh", f"{r.y}-01-01T00:00:00Z", r.lc, f"lcoe_{r.y}", r.name))
    for r in lb[lb.pp.notna() & lb.y.isin(["2024", "2014"])].itertuples():
        rows.append(row(T, r.entity_id, "ppa_2024_usd_mwh", f"{r.y}-01-01T00:00:00Z", r.pp, f"ppa_{r.y}", r.name))
    spec = [["count", f"lcoe_n_{y}", f"lcoe_{y}"] for y in [str(y_) for y_ in range(2010, 2025)]] + [["count", f"ppa_n_{y}", f"ppa_{y}"] for y in ("2024", "2014")]
    f = answer("q531", "What does a large solar farm cost to build now, against ten years ago?", "", spec, rows, [T],
               "Refused as asked: the cost to build (dollars a watt) is not a column of the table held. Held instead: Berkeley Lab's estimate of each utility-scale PV "
               "project's levelized cost of energy without tax credits, and its power purchase price where one is known, both in 2024 dollars a MWh, by the year the "
               "project began operating (2024 and 2014; after round Y27 kept the finding, the median of every year from 2010, the first with ten projects, to 2024). "
               "Medians over projects (not weighted by size). Price contracts are known for few projects. A cost estimate is not a price paid; the table holds no "
               "financing column, so no cause of the rise since 2021 is given.")
    for y in ("2024", "2014"):
        f[f"lcoe_median_{y}"] = float(statistics.median(lb[(lb.y == y) & lb.lc.notna()].lc)); f[f"ppa_median_{y}"] = float(statistics.median(lb[(lb.y == y) & lb.pp.notna()].pp))
        for k in ("lcoe_median", "ppa_median"):
            A["q531"]["figures"][f"{k}_{y}"] = f[f"{k}_{y}"]
    for y in [str(y_) for y_ in range(2010, 2025)]:   # every year's median, for the finding's chart (after round Y27)
        A["q531"]["figures"][f"lcoe_median_{y}"] = float(statistics.median(lb[(lb.y == y) & lb.lc.notna()].lc))
    A["q531"]["figures"]["lcoe_low_year"] = float(min(range(2010, 2025), key=lambda y_: A["q531"]["figures"][f"lcoe_median_{y_}"]))
    A["q531"]["sentence"] = (f"Refused as asked: the cost to build is not held. Held: by Berkeley Lab's estimate, a utility-scale solar farm that began running in 2024 makes "
                             f"power for a median ${f['lcoe_median_2024']:.0f} a MWh before tax credits, against ${f['lcoe_median_2014']:.0f} for one that began in 2014 "
                             f"(both in 2024 dollars).")

    # ---------------- q532: who owns the plants
    T = "eia860_generator_owners"
    ow = read(T)
    ow = ow.assign(g=ow.x_plant_code.astype(str) + ":" + ow.x_generator_id.astype(str))
    assert ow.capacity_mw.isna().all()
    rows = [row(T, r.entity_id, "owner_row", "2025-01-01T00:00:00Z", 1, "owner_row", r.name) for r in ow.itertuples()]
    spec = [["count", "owner_rows", "owner_row"]]
    f = answer("q532", "Who owns America's power plants: the utilities that sell to homes, or other companies?", "", spec, rows, [T],
               "Refused in part: EIA-860's owner schedule lists only generators owned jointly or by a company other than the operator, and gives no MW for each share; "
               "it cannot say how much of America's capacity the local utility owns. Held: data year 2025, its generators, owners' rows and owners, and the operating "
               "generators in which no owner carries the operator's own name (a name match, so a utility written two ways would be missed).")
    op = ow[ow.x_eia_status == "OP"]
    selfown = set(op[op.name.astype(str).str.strip().str.lower() == op.operator.astype(str).str.strip().str.lower()].g)
    cnt = ow.name.value_counts()
    for k, v in (("generators", ow.g.nunique()), ("owners", ow.name.nunique()), ("generators_operating", op.g.nunique()),
                 ("operating_no_operator_owner", len(set(op.g) - selfown)), ("top_owner_rows", int(cnt.iloc[0]))):
        f[k] = float(v); A["q532"]["figures"][k] = float(v)
    A["q532"]["note"] = f"owner on the most rows: {cnt.index[0]}"
    A["q532"]["sentence"] = (f"Refused in part: EIA's owner list covers only generators owned jointly or by someone other than the operator, without MW. In it, "
                             f"{f['generators_operating']:,.0f} operating generators have outside or shared owners, {f['owners']:,.0f} owners in all, and in "
                             f"{f['operating_no_operator_owner']:,.0f} of them the operator owns no share under its own name.")

    # ---------------- q533: Texas's transmission projects
    T = "ercot_transmission_projects"
    tp = read(T)
    tp = tp.assign(st=tp.status.fillna(""), mi=num(tp.x_new_circuit_miles).fillna(0.0), kv=num(tp.x_kv).fillna(0.0))
    assert num(tp.x_new_circuit_miles).notna().sum() == tp.x_new_circuit_miles.notna().sum()
    rows = [row(T, r.event_id, "phase", r.event_date if isinstance(r.event_date, str) else "", 1, f"ph_{r.st or 'blank'}", r.x_title) for r in tp.itertuples()]
    live = tp[tp.st.isin(["future", "planned"])]
    rows += [row(T, r.event_id, "x_new_circuit_miles", r.event_date if isinstance(r.event_date, str) else "", r.mi, "miles", r.x_title) for r in live.itertuples()]
    rows += [row(T, r.event_id, "x_new_circuit_miles", r.event_date if isinstance(r.event_date, str) else "", r.mi, "miles345", r.x_title) for r in live[live.kv >= 345].itertuples()]
    spec = [["count", f"phases_{k}", f"ph_{k}"] for k in sorted(set(tp.st.replace("", "blank")))]
    spec += [["sum", "new_miles_not_in_service", "miles"], ["sum", "new_miles_345kv", "miles345"], ["count", "phases_345kv", "miles345"], ["count", "phases_live", "miles"],
             ["share", "miles_345_share_pct", "new_miles_345kv", "new_miles_not_in_service"]]
    f = answer("q533", "How many new high-voltage power line projects is Texas building, and what will they cost?", "", spec, rows, [T],
               "Refused in part: ERCOT's project tracker gives no cost. Held: every phase the owners report, by the ERW's status (future, planned, completed, cancelled; "
               "ERCOT's own words differ), and the new circuit miles of the phases not yet in service and not cancelled (future or planned), all voltages and 345 kV and "
               "above (345 and 765 kV). A phase is ERCOT's unit; one line may run over several phases. Conceptual phases are among the future ones.")
    A["q533"]["sentence"] = (f"Refused in part: ERCOT's tracker gives no cost. Held: Texas's transmission owners report {f['phases_live']:,.0f} project phases not yet in service, "
                             f"with {f['new_miles_not_in_service']:,.0f} miles of new circuit, {f['new_miles_345kv']:,.0f} of them at 345 kV or more.")

    # ---------------- q534: Britain's power stations
    T = "desnz_uk_power_stations"
    ps = read(T)
    ps = ps.assign(mw=num(ps.capacity_mw).fillna(0.0), tech=ps.technology.fillna(""))
    rows = [row(T, r.entity_id, "capacity_mw", "2026-05-31T00:00:00Z", r.mw, "all", r.name) for r in ps.itertuples()]
    rows += [row(T, r.entity_id, "capacity_mw", "2026-05-31T00:00:00Z", r.mw, f"t_{slug(r.tech)}", r.name) for r in ps.itertuples()]
    spec = [["count", "stations", "all"], ["sum", "mw", "all"], ["max", "largest_mw", "all"], ["argmax", "largest", "all"]]
    techs = sorted(set(slug(t) for t in ps.tech))
    spec += [["sum", f"mw_{t}", f"t_{t}"] for t in techs] + [["share", f"share_pct_{t}", f"mw_{t}", "mw"] for t in techs]
    f = answer("q534", "How many power stations does Britain have, and what fuels the largest?", "", spec, rows, [T],
               "DESNZ, DUKES 2026 table 5.11: the major power producers' stations in the United Kingdom operational at 31 May 2026, MW as DESNZ gives them. Small "
               "producers, rooftop solar and other generators outside the major producers are not in it, so the count is not every station. Fossil fuel is DESNZ's "
               "own heading (gas, with any oil and coal left).")
    assert f["largest"] == "Drax Power Station Biomass Units"
    A["q534"]["sentence"] = (f"Britain's major power producers ran {f['stations']:,.0f} stations at the end of May 2026 with {f['mw'] / 1000:.1f} GW; fossil fuel stations had "
                             f"{f['share_pct_fossil_fuel']:.0f}% of it and wind {f['share_pct_wind']:.0f}%, and the largest, Drax's units at {f['largest_mw']:,.0f} MW, "
                             f"burn biomass (DESNZ's word for their fuel).")

    # ---------------- q535: shale's share of gas reserves
    T1, T2 = "eia_shale_gas_reserves_annual", "eia_gas_reserves_annual"
    sh = read(T1, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    sh = sh[(sh.entity == "eia_shale_gas_reserves:RES_EPG0_R5301_NUS_BCF") & (sh.variable == "proved_reserves")]
    gr = read(T2, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    gr = gr[gr.entity.str.endswith(":NUS") & (gr.variable == "proved_reserves")]
    rows = []; spec = []
    for y in ("2021", "2011", "2007"):
        s = sh[sh.ts_utc.str[:4] == y]; assert len(s) == 1 and s.unit.iloc[0] == "bcf"
        rows.append(row(T1, s.entity.iloc[0], "proved_reserves", s.ts_utc.iloc[0], s.value.iloc[0], f"sh{y}", "shale")); spec.append(["val", f"shale_bcf_{y}", f"sh{y}"])
    for y in ("2021", "2011"):
        s = gr[gr.ts_utc.str[:4] == y]; assert len(s) == 1 and s.unit.iloc[0] == "bcf"
        rows.append(row(T2, s.entity.iloc[0], "proved_reserves", s.ts_utc.iloc[0], s.value.iloc[0], f"t{y}", "all dry gas"))
        spec += [["val", f"total_bcf_{y}", f"t{y}"], ["share", f"shale_share_pct_{y}", f"shale_bcf_{y}", f"total_bcf_{y}"]]
    assert sh.ts_utc.str[:4].max() == "2021"
    f = answer("q535", "How much of America's proved natural gas reserves is shale gas, against ten years ago?", "", spec, rows, [T1, T2],
               "EIA, proved reserves at the end of the year, bcf: shale gas (the shale series, 2007 to 2021, the last year EIA published in the table held) over all dry "
               f"natural gas (the US row, {gr.entity.iloc[0]}). Ten years before 2021 is 2011. Shale's series is wet or dry as EIA's shale table gives it; the two "
               "series come from the same EIA survey.")
    A["q535"]["sentence"] = (f"At the end of 2021, the last year the table holds, shale gas was {f['shale_share_pct_2021']:.0f}% of America's proved natural gas reserves, against "
                             f"{f['shale_share_pct_2011']:.0f}% at the end of 2011.")

    # ================= FD. Fuel and money
    # ---------------- q536: where America's coal goes
    T = "eia_coal_distribution_quarterly"
    cd = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_consumer_type"])
    assert set(cd.unit) == {"short_ton"} and cd.value.notna().all()
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"c_{slug(r.x_consumer_type)}", r.x_consumer_type) for r in cd.itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "all", r.x_consumer_type) for r in cd.itertuples()]
    cts = sorted(set(slug(x) for x in cd.x_consumer_type))
    spec = [["sum", "total_tons", "all"]] + [["sum", f"tons_{c}", f"c_{c}"] for c in cts] + [["share", f"share_pct_{c}", f"tons_{c}", "total_tons"] for c in cts]
    f = answer("q536", "How much of America's coal goes to steel mills and factories, against power plants?", "", spec, rows, [T],
               "EIA's Annual Coal Distribution Report, domestic shipments of 2024 by consuming sector, every origin, destination and mode, the four quarters, short tons. "
               "The flows are summed once (the table holds no US total row among them). Coke plants make coke for steel; exports are not domestic and not in it.")
    A["q536"]["sentence"] = (f"Of the coal shipped within America in 2024, power plants took {f['share_pct_electric_power_sector']:.0f}%, coke plants for steel "
                             f"{f['share_pct_coke_plant']:.0f}% and other factories {f['share_pct_industrial_plants_excluding_coke']:.0f}%.")

    # ---------------- q537: the lab's cost of a new solar farm against a new gas plant
    T = "nlr_atb_electricity_costs"
    at = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_technology", "x_scenario", "x_case", "x_crp_years", "x_default", "x_display_name"])
    assert not ((at.x_technology == "NaturalGas_FE") & (at.variable == "lcoe")).any()
    at = at[(at.variable == "lcoe") & (at.x_scenario == "Moderate") & (at.x_case == "R&D") & (at.x_crp_years.astype(str) == "30") & (at.x_default.astype(str) == "1")
            & at.ts_utc.str[:4].isin(["2025", "2030"]) & at.x_technology.isin(["UtilityPV", "Utility-Scale PV-Plus-Battery", "LandbasedWind", "Nuclear"])]
    rows = []; spec = []
    for r in at.itertuples():
        k = f"lcoe_{r.x_technology.replace('-', '_').replace(' ', '_').lower()}_{r.ts_utc[:4]}"
        rows.append(row(T, r.entity, "lcoe", r.ts_utc, r.value, k, r.x_display_name)); spec.append(["val", k, k])
    f = answer("q537", "By the national lab's estimate, what will power from a new solar farm cost against a new gas plant?", "", spec, rows, [T],
               "Refused as to the gas plant: the table holds the lab's costs for gas plants (capital, fuel) but no levelized cost for them, and none is made here. Held: NLR's "
               "2025 Annual Technology Baseline, levelized cost of energy, moderate scenario, R&D case (no tax credits), 30-year recovery, each technology's default class, "
               "2023 dollars a MWh, for plants coming online in 2025 and 2030. Nuclear has no 2025 value in the default view.")
    A["q537"]["sentence"] = (f"Refused as to gas: the lab's table gives no levelized cost for a gas plant. Held: by its 2025 baseline a new solar farm coming online in 2030 makes "
                             f"power for about ${f['lcoe_utilitypv_2030']:.0f} a MWh before tax credits (2023 dollars), land-based wind ${f['lcoe_landbasedwind_2030']:.0f}, solar "
                             f"with a battery ${f['lcoe_utility_scale_pv_plus_battery_2030']:.0f} and a large nuclear plant ${f['lcoe_nuclear_2030']:.0f}.")

    # ---------------- q538: offshore wind leases
    T = "boem_renewable_leases"
    bo = read(T)
    bo = bo.assign(bs=bo.boem_status.fillna(""), rt=bo.resource_type.fillna(""))
    rows = [row(T, r.entity_id, "lease", "", 1, f"s_{(r.bs or 'blank').lower()}", r.name) for r in bo.itertuples()]
    rows += [row(T, r.entity_id, "lease", "", 1, "all", r.name) for r in bo.itertuples()]
    rows += [row(T, r.entity_id, "lease", "", 1, "active_wind", r.name) for r in bo[(bo.bs == "Active") & bo.rt.str.contains("Wind")].itertuples()]
    spec = [["count", f"status_{k}", f"s_{k}"] for k in sorted(set((b or "blank").lower() for b in bo.bs))] + [["count", "all", "all"], ["count", "active_wind", "active_wind"]]
    f = answer("q538", "How many offshore wind leases has the government sold, and how many are still held?", "", spec, rows, [T],
               "BOEM, every renewable energy lease and grant on the Outer Continental Shelf (BOEM's own status word for each). Leases, not wind farms: a lease is a right "
               "to study and build; the table does not say which are built. A few rows are grants, and two are marine hydrokinetic, not wind.")
    A["q538"]["sentence"] = (f"Of the {f['all']:.0f} renewable energy leases and grants BOEM has given offshore, {f['status_active']:.0f} are active ({f['active_wind']:.0f} of "
                             f"them for wind) and {f['status_relinquished'] + f['status_cancelled'] + f['status_expired']:.0f} have been given up, cancelled or have run out.")

    # ---------------- q539: Europe's nuclear fuel
    T = "eurostat_nuclear_fuel_cycle_annual"
    nf = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    nf = nf[(nf.ts_utc.str[:4] == "2024") & nf.value.notna()]
    rows = []; spec = []
    for r in nf[(nf.variable == "enrichment_capacity") & (nf.value > 0)].itertuples():
        g_ = r.entity.split(":")[1]
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"en_{g_}", g_)); spec.append(["val", f"enrichment_swu_{g_}", f"en_{g_}"])
    s = nf[(nf.variable == "fresh_fuel_production") & (nf.entity == "eurostat_nuclear:EU27_2020")]; assert len(s) == 1
    rows.append(row(T, s.entity.iloc[0], s.variable.iloc[0], s.ts_utc.iloc[0], s.value.iloc[0], "ff_eu", "EU27_2020")); spec.append(["val", "fresh_fuel_t_EU27_2020", "ff_eu"])
    spec.append(["share", "fr_share_pct", "enrichment_swu_FR", "enrichment_swu_EU27_2020"])
    f = answer("q539", "Where does Europe's nuclear fuel come from?", "", spec, rows, [T],
               "Refused as asked: where Europe's uranium and enriched fuel are bought is not in the tables held. Held instead: Eurostat nrg_inf_nuc, 2024 (the newest year), "
               "uranium enrichment capacity by country (SWU, Eurostat's tSWU times 1,000) and the EU's fresh fuel production (tonnes). Capacity, not the fuel the EU's "
               "reactors use.")
    A["q539"]["sentence"] = (f"Refused as asked: where Europe buys its nuclear fuel is not held. Held: in 2024 the EU could enrich {f['enrichment_swu_EU27_2020'] / 1e6:.1f} million "
                             f"SWU of uranium a year, {f['fr_share_pct']:.0f}% of it in France, the rest in the Netherlands and Germany.")

    # ---------------- q540: the industry that uses the most energy
    T = "eia_mecs_manufacturing"
    me = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "node"])
    me = me[me.entity.str.startswith("mecs:us_") & (me.variable == "fuel_total") & me.value.notna()]; assert set(me.unit) == {"TBtu"}
    code = me.entity.str.split("_").str[1]
    three = me[(code.str.len() == 3) & code.str.isdigit()]
    tot = me[me.entity == "mecs:us_total"]; assert len(tot) == 1
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "three", r.entity.split("_")[1]) for r in three.itertuples()]
    rows.append(row(T, tot.entity.iloc[0], "fuel_total", tot.ts_utc.iloc[0], tot.value.iloc[0], "all", "All manufacturing"))
    for k in ("324", "325", "322", "331", "311"):
        s = three[three.entity == f"mecs:us_{k}"]; assert len(s) == 1
        rows.append(row(T, s.entity.iloc[0], "fuel_total", s.ts_utc.iloc[0], s.value.iloc[0], f"n{k}", s.node.iloc[0]))
    spec = [["sum", "sum_3digit_tbtu", "three"], ["max", "top_tbtu", "three"], ["argmax", "top_code", "three"], ["val", "all_manufacturing_tbtu", "all"],
            ["share", "top_share_pct", "top_tbtu", "sum_3digit_tbtu"], ["share", "top_share_of_all_pct", "top_tbtu", "all_manufacturing_tbtu"]]
    spec += [["val", f"tbtu_{k}", f"n{k}"] for k in ("324", "325", "322", "331", "311")] + [["share", f"share_of_all_pct_{k}", f"tbtu_{k}", "all_manufacturing_tbtu"] for k in ("324", "331")]
    f = answer("q540", "Which American industry uses the most energy?", "", spec, rows, [T],
               "EIA, 2022 Manufacturing Energy Consumption Survey (the newest held), Table 3.2, the US, fuel consumption for all purposes, TBtu, by three-digit NAICS "
               "industry, against EIA's own all-manufacturing row. Primary metals (331) is wider than steel. Table 3.2 counts energy used as fuel only: feedstock "
               "(nonfuel use, such as natural gas made into chemicals) is not in it, so chemicals' and refineries' whole use of energy is larger; some byproduct fuels are "
               "counted twice, as EIA's note to the table says (the header). Corrected 09:45 UTC: an earlier text said feedstock was counted.")
    assert f["top_code"] == "325"
    A["q540"]["sentence"] = (f"Chemical makers used {f['top_share_of_all_pct']:.0f}% of the fuel used by American manufacturing in 2022 ({f['top_tbtu']:,.0f} TBtu), the most of any "
                             f"industry; refineries' and coal products' plants used {f['share_of_all_pct_324']:.0f}%, and primary metals, steel among them, "
                             f"{f['share_of_all_pct_331']:.0f}%.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_ac.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAC.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
