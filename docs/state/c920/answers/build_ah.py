"""Chain 920, Part AH, route 1: answer the twenty questions of questions_ah.md (q621 to q640) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q621.csv to q640.csv,
their .py and .do files, and answersAH.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_ah.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(621, 641)]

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


EU27 = "AT BE BG CY CZ DE DK EE EL ES FI FR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split()
COUNTRY = {"MT": "Malta", "SE": "Sweden", "PL": "Poland", "CY": "Cyprus", "NL": "the Netherlands"}
REGION = {"south_east": "the South East", "north_east": "the North East", "east_of_england": "the East of England", "london": "London"}
GRID = {"ercot": "Texas's grid (ERCOT)", "caiso": "California's grid (CAISO)", "miso": "the Midcontinent grid (MISO)", "pjm": "PJM",
        "nyiso": "New York's grid (NYISO)"}


def main():
    import datetime
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    # ================= HA. At home in America
    # ---------------- q621: the nuclear plant out longest in 2026
    T = "eia_nuclear_outages_facility_daily"
    nu = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "node"])
    yrs_pal = nu[(nu.variable == "outage")].assign(y=nu.ts_utc.str[:4]).groupby("entity").y.unique()
    n6 = nu[nu.ts_utc.str[:4] == "2026"].copy(); n6["d"] = n6.ts_utc.str[:10]
    cap = n6[n6.variable == "capacity"].set_index(["entity", "d"]).value
    out = n6[n6.variable == "outage"].set_index(["entity", "d"]).value
    j = pd.DataFrame({"out": out, "cap": cap}).dropna().reset_index()
    j["full"] = j.out >= j.cap - 0.5
    runs = {}
    for e, g in j.sort_values("d").groupby("entity"):
        best = (0, None, None); cur = 0; start = None; prev = None
        for d, full in zip(g.d, g.full):
            dt = datetime.date.fromisoformat(d)
            if full:
                cur = cur + 1 if (prev is not None and (dt - prev).days == 1) else 1
                start = d if cur == 1 else start
                if cur > best[0]:
                    best = (cur, start, d)
                prev = dt
            else:
                prev = None; cur = 0
        runs[e] = best
    order = sorted(runs, key=lambda e: -runs[e][0]); top, sec = order[0], order[1]
    nm = n6.drop_duplicates("entity").set_index("entity").node
    rows = []
    for e, ro in ((top, "top"), (sec, "sec")):
        n_, a_, b_ = runs[e]
        s = n6[(n6.entity == e) & (n6.variable == "outage") & (n6.d >= a_) & (n6.d <= b_)]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"run_{ro}", nm[e]) for r in s.itertuples()]
        c = n6[(n6.entity == e) & (n6.variable == "capacity") & (n6.d == b_)].iloc[0]
        rows.append(row(T, c.entity, c.variable, c.ts_utc, c.value, f"cap_{ro}", nm[e]))
    spec = [["count", "longest_days", "run_top"], ["argmax", "longest_plant", "run_top"], ["val", "longest_plant_capacity_mw", "cap_top"],
            ["count", "second_days", "run_sec"], ["argmax", "second_plant", "run_sec"], ["val", "second_capacity_mw", "cap_sec"]]
    f = answer("q621", "Which American nuclear plant was out of service the longest this year?", "", spec, rows, [T],
               "EIA's daily status of nuclear outages, from the NRC's reactor reports: each plant's longest run of consecutive days in 2026, to "
               "21 October (the newest day held), on which its outage equals its capacity (within 0.5 MW), that is the whole plant out. Palisades "
               "(Michigan) closed in May 2022 and returned to EIA's list on 9 September 2025 as wholly out, its restart pending; it is named with "
               "that history, and the longest run of a plant in service is given beside it. A plant with several reactors is out whole only when "
               "every reactor is.")
    set_("q621", f, "longest_from", runs[top][1]); set_("q621", f, "longest_to", runs[top][2])
    set_("q621", f, "second_from", runs[sec][1]); set_("q621", f, "second_to", runs[sec][2])
    set_("q621", f, "newest_day", max(n6.d)); set_("q621", f, "plants_2026", int(n6.entity.nunique()))
    set_("q621", f, "longest_plant_years_held", " ".join(sorted(yrs_pal[top])))
    A["q621"]["sentence"] = (f"Palisades in Michigan, listed as wholly out on every one of the {f['longest_days']:.0f} days held this year to 21 October: it left "
                             f"EIA's list in May 2022 and came back, wholly out, in September 2025. Of the plants in service, Fermi (Michigan, {f['second_capacity_mw']:,.0f} MW) "
                             f"was out longest, {f['second_days']:.0f} days in a row from 23 March to 11 May.")

    # ---------------- q622: diesel against gasoline at the refineries, winter and summer
    T = "eia_refinery_production_monthly"
    rp = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    rp = rp[(rp.variable == "net_production_per_day") & rp.entity.isin(["eia_refinery_production:MDIRPUS2", "eia_refinery_production:MGFRPUS2"])]
    assert set(rp.unit) == {"kbbl/d"}
    rp = rp.assign(m=rp.ts_utc.str[:7], k=rp.entity.str[-8:])
    rows = []
    for ms, ro in ((("2025-12", "2026-01", "2026-02"), "w"), (("2025-06", "2025-07", "2025-08"), "s")):
        for r in rp[rp.m.isin(ms)].itertuples():
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{ro}_{'d' if r.k == 'MDIRPUS2' else 'g'}", r.m))
    for r in rp[rp.k == "MDIRPUS2"].itertuples():
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "d_all", r.m))
    spec = [["sum", "w_d", "w_d"], ["sum", "w_g", "w_g"], ["ratio", "winter_ratio", "w_d", "w_g"], ["mean", "winter_distillate_kbd", "w_d"],
            ["sum", "s_d", "s_d"], ["sum", "s_g", "s_g"], ["ratio", "summer_ratio", "s_d", "s_g"], ["mean", "summer_distillate_kbd", "s_d"],
            ["argmax", "max_distillate_month", "d_all"], ["max", "max_distillate_kbd", "d_all"]]
    f = answer("q622", "Do America's refineries make more diesel, against gasoline, in winter than in summer?", "", spec, rows, [T],
               "EIA's US refinery and blender net production, thousand barrels a day: distillate fuel oil (diesel and heating oil) over finished "
               "motor gasoline. Winter is December 2025 to February 2026, the newest held; summer June to August 2025. Gasoline blended at terminals "
               "outside the refineries' count is not in it. The ratio's highest month over all months held (2005-01 to 2026-07) is given beside.")
    w = rp.pivot(index="m", columns="k", values="value").dropna(); rr = w.MDIRPUS2 / w.MGFRPUS2
    set_("q622", f, "max_ratio_month", rr.idxmax()); set_("q622", f, "max_ratio", float(rr.max()))
    set_("q622", f, "first_month", min(rp.m)); set_("q622", f, "last_month", max(rp.m))
    A["q622"]["sentence"] = (f"Slightly: last winter America's refineries made {f['winter_ratio']:.2f} barrels of diesel and heating oil for each barrel of "
                             f"gasoline, against {f['summer_ratio']:.2f} in the summer before; the swing is small beside April 2020, when gasoline "
                             f"output fell and the ratio reached {f['max_ratio']:.2f}, the most held since 2005.")

    # ---------------- q623: the oldest plants (refused as asked: no year of operation)
    T = "eia860_plants_annual"
    pp = read(T, usecols=["entity_id", "x_state", "capacity_mw"])
    cnt = pp.groupby("x_state").size()
    rows = [row(T, "eia860_plants_annual:count", "plants", "2025-01-01T00:00:00Z", v, "n", st) for st, v in cnt.items()]
    spec = [["sum", "plants_2025", "n"], ["argmax", "most_plants_state", "n"], ["max", "most_plants_n", "n"]]
    f = answer("q623", "How many of America's power plants are more than fifty years old, and what do they burn?", "", spec, rows, [T],
               "Refused as asked: the EIA-860 plant table holds each plant's place, operator, grid and connection, not the year it began operating "
               "or its fuel (those are on the generator schedule, not in this table). Held: the plants of 2025 counted by state (rows built from "
               "the table's count of plants in each state).")
    A["q623"]["sentence"] = (f"Refused as asked: the plant table holds no year a plant began operating and no fuel. Held: EIA lists {f['plants_2025']:,.0f} "
                             f"power plants in 2025, the most in California ({f['most_plants_n']:,.0f}).")

    # ---------------- q624: the industry that uses the most energy, by state
    T = "eia_seds_industrial_annual"
    sd = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "geo", "x_series"])
    sd = sd[sd.x_series.isin(["TEICB", "NGICV", "TEICV"]) & sd.ts_utc.str[:4].isin(["2014", "2024"])]
    rows = []
    for r in sd[(sd.x_series == "TEICB") & (sd.ts_utc.str[:4] == "2024")].itertuples():
        assert r.unit == "TBtu"
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "us24" if r.geo == "US" else "st24", r.geo))
    top_ = sd[(sd.x_series == "TEICB") & (sd.ts_utc.str[:4] == "2024") & (sd.geo != "US")].sort_values("value").geo.iloc[-1]
    sec_ = sd[(sd.x_series == "TEICB") & (sd.ts_utc.str[:4] == "2024") & (sd.geo != "US")].sort_values("value").geo.iloc[-2]
    for (s_, g_, y_), ro in {("TEICB", top_, "2014"): "t14", ("TEICB", top_, "2024"): "t24", ("TEICB", sec_, "2024"): "s24",
                             ("NGICV", top_, "2024"): "tng", ("TEICV", top_, "2024"): "tall", ("NGICV", "US", "2024"): "ung", ("TEICV", "US", "2024"): "uall"}.items():
        r = sd[(sd.x_series == s_) & (sd.geo == g_) & (sd.ts_utc.str[:4] == y_)].iloc[0]
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, ro, g_))
    spec = [["argmax", "top_state", "st24"], ["val", "top_tbtu_2024", "t24"], ["val", "us_tbtu_2024", "us24"],
            ["share", "top_share_of_us_pct", "top_tbtu_2024", "us_tbtu_2024"], ["val", "top_tbtu_2014", "t14"],
            ["val", "second_tbtu_2024", "s24"], ["argmax", "second_state", "s24"], ["val", "tng", "tng"], ["val", "tall", "tall"],
            ["share", "top_gas_spend_share_pct_2024", "tng", "tall"], ["val", "ung", "ung"], ["val", "uall", "uall"],
            ["share", "us_gas_spend_share_pct_2024", "ung", "uall"]]
    f = answer("q624", "Which state's industry uses the most energy, and how much of it is natural gas?", "", spec, rows, [T],
               "EIA's State Energy Data System, total energy consumed by the industrial sector (TEICB, trillion Btu, feedstocks included), 2024, the "
               "newest year; the nation's row is not a state. Natural gas consumed by industry is not in the table, only its cost: the share of each "
               "industrial energy dollar spent on natural gas (NGICV over TEICV, nominal dollars) is given instead, which is not a share of energy.")
    A["q624"]["sentence"] = (f"Texas: its industry used {f['top_tbtu_2024']:,.0f} trillion Btu in 2024, {f['top_share_of_us_pct']:.0f}% of all American industry's "
                             f"energy and more than twice Louisiana's ({f['second_tbtu_2024']:,.0f}). How much was natural gas is not held; natural gas "
                             f"took {f['top_gas_spend_share_pct_2024']:.0f}% of the Texan industry's energy spending, against {f['us_gas_spend_share_pct_2024']:.0f}% nationally.")

    # ---------------- q625: industry's electricity by 2050 in the government's outlook
    T = "eia_aeo_industrial"
    keep_ = {
        "Aluminum Industry : Energy Use : Purchased Electricity", "Bulk Chemical : Energy Use : Heat and Power : Purchased Electricity",
        "Cement Industry : Energy Use : Purchased Electricity", "Food Industry : Energy Use : Purchased Electricity",
        "Glass Industry : Energy Use : Purchased Electricity", "Iron and Steel : Energy Use : Purchased Electricity",
        "Metal-based Durables : Computers : Use : Purchased Electricity",
        "Metal-based Durables : Electrical Equipment : Use : Purchased Electricity",
        "Metal-based Durables : Fabricated Metal Products : Use : Purchased Electricity",
        "Metal-based Durables : Machinery : Use : Purchased Electricity",
        "Metal-based Durables : Transportation Equipment : Use : Purchased Electricity",
        "Nonmanufacturing : Energy Use : Agriculture : Purchased Electricity",
        "Nonmanufacturing : Energy Use : Construction : Purchased Electricity",
        "Nonmanufacturing : Energy Use : Mining : Purchased Electricity excluding Oil Shale",
        "Nonmanufacturing : Energy Use : Mining : Purchased Electricity for Oil Shale",
        "Other Manufacturing : Light Chemicals : Use : Purchased Electricity",
        "Other Manufacturing : Miscellaneous Finished Goods : Use : Purchased Electricity",
        "Other Manufacturing : Other Non-Metallic Minerals : Use : Purchased Electricity",
        "Other Manufacturing : Other Primary Metals : Use : Purchased Electricity",
        "Other Manufacturing : Plastics : Use : Purchased Electricity",
        "Other Manufacturing : Wood Products : Use : Purchased Electricity", "Paper Industry : Energy Use : Purchased Electricity",
        "Refining Industry : Total Energy Use : Purchased Electricity"}
    ae = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "node", "x_scenario"])
    ae = ae[ae.node.isin(keep_) & ae.ts_utc.str[:4].isin(["2025", "2050"])]; assert set(ae.unit) == {"TBtu"}
    rows = []
    for r in ae.itertuples():
        y = r.ts_utc[:4]
        if r.x_scenario == "cb2026":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"cb{y}", r.node))
        if y == "2050":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "all50", r.x_scenario))
    spec = [["count", "rows_summed", "cb2025"], ["sum", "cb_2025_tbtu", "cb2025"], ["sum", "cb_2050_tbtu", "cb2050"],
            ["pct", "cb_pct_2050_on_2025", "cb_2050_tbtu", "cb_2025_tbtu"]]
    f = answer("q625", "How much more electricity does the government's outlook expect America's industry to use by 2050?", "", spec, rows, [T],
               "EIA's Annual Energy Outlook 2026, purchased electricity of every industry in its industrial tables, trillion Btu, summed over the 23 "
               "rows that do not overlap (bulk chemicals' heat and power row, not its hydrogen part; refining's total row, not its refinery-only "
               "part). Electricity a plant makes for itself is not purchased and not in it. AEO2026 names no Reference case: the Counterfactual "
               "Baseline case is counted, with the lowest and highest 2050 sums of its 11 cases beside it. A projection, not a measurement.")
    c50 = ae[ae.ts_utc.str[:4] == "2050"].groupby("x_scenario").value.sum()
    set_("q625", f, "low_case", c50.idxmin()); set_("q625", f, "low_2050_tbtu", float(c50.min()))
    set_("q625", f, "high_case", c50.idxmax()); set_("q625", f, "high_2050_tbtu", float(c50.max()))
    cb = ae[ae.x_scenario == "cb2026"].pivot_table(index="node", columns=ae.ts_utc.str[:4], values="value", aggfunc="sum")
    gr = cb["2050"] - cb["2025"]
    set_("q625", f, "most_growth_row", gr.idxmax()); set_("q625", f, "most_growth_tbtu", float(gr.max()))
    A["q625"]["sentence"] = (f"About {f['cb_pct_2050_on_2025']:.0f}% more: in EIA's baseline case American industry buys {f['cb_2050_tbtu']:,.0f} trillion Btu of "
                             f"electricity in 2050 against {f['cb_2025_tbtu']:,.0f} in 2025 (from {f['low_2050_tbtu']:,.0f} to {f['high_2050_tbtu']:,.0f} across "
                             f"its eleven cases), and bulk chemicals add the most.")

    # ================= HB. The grid's machinery
    # ---------------- q626: the Northwest's federal grid's exports
    T = "bpa_ba_hourly"
    bp = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(bp.unit) == {"MW"}
    bp = bp.assign(m=bp.ts_utc.str[:7])
    rows = []
    for y in ("2020", "2021", "2022", "2023", "2024", "2025", "2026"):
        for r in bp[(bp.m == f"{y}-09") & (bp.variable == "net_interchange")].itertuples():
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"s{y}", y))
    for y in ("2025", "2026"):
        for r in bp[(bp.m == f"{y}-09") & (bp.variable == "hydro_generation")].itertuples():
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"h{y}", y))
    for r in bp[(bp.m == "2026-10") & (bp.variable == "net_interchange")].itertuples():
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "o26", "2026-10"))
    spec = [["mean", f"sep_{y}_mw", f"s{y}"] for y in ("2020", "2021", "2022", "2023", "2024", "2025", "2026")]
    spec += [["pct", "sep_pct_2026_on_2025", "sep_2026_mw", "sep_2025_mw"], ["mean", "sep_hydro_2026_mw", "h2026"], ["mean", "sep_hydro_2025_mw", "h2025"],
             ["count", "oct_2026_hours", "o26"], ["mean", "oct_2026_mw", "o26"]]
    f = answer("q626", "How much power did the Northwest's federal grid send to its neighbours this November, against last November?", "", spec, rows, [T],
               "BPA's balancing authority, net interchange (positive an export), the mean MW over the month's hours. November 2026 is not held: the "
               "table ends on 23 October 2026, so September, the newest whole month, is set against each September held (from 2020), with October "
               "2026's 535 hours beside. BPA's area includes some loads and plants that are not BPA's, and leaves out Seattle's and Tacoma's.")
    set_("q626", f, "newest_day", max(bp.ts_utc.str[:10]))
    sep = {y: f[f"sep_{y}_mw"] for y in ("2020", "2021", "2022", "2023", "2024", "2025", "2026")}
    set_("q626", f, "sep_lowest_year", min(sep, key=sep.get))
    A["q626"]["sentence"] = (f"November is not held yet. This September the Northwest's federal grid sent its neighbours {f['sep_2026_mw']:,.0f} MW on average, "
                             f"{-f['sep_pct_2026_on_2025']:.0f}% less than last September ({f['sep_2025_mw']:,.0f} MW) and the least of any September since 2020; "
                             f"in October, to the 23rd, {f['oct_2026_mw']:,.0f} MW.")

    # ---------------- q627: the hour California throws away the most solar
    T = "caiso_curtailment_profile"
    cp = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    rows = []
    for r in cp[cp.variable.str.startswith("curtailed_solar_mwh_h")].itertuples():
        y = r.ts_utc[:4]
        if y in ("2019", "2026"):
            assert r.unit == "MWh"; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"h{y}", r.variable[-3:]))
            if r.variable[-3:] in ("h14", "h15") and y == "2026":
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "h1415", r.variable[-3:]))
    tot = cp[cp.variable == "curtailed_solar_mwh"]
    for r in tot.itertuples():
        y = r.ts_utc[:4]
        if y == "2026":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "t26", r.ts_utc[:7]))
        if y == "2025":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "t25", r.ts_utc[:7]))
            if r.ts_utc[5:7] != "12":
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "t25p", r.ts_utc[:7]))
    spec = [["sum", "solar_mwh_2026", "t26"], ["count", "months_2026", "t26"], ["sum", "solar_mwh_2025", "t25"],
            ["sum", "solar_mwh_2025_jan_nov", "t25p"], ["pct", "pct_2026_on_2025_jan_nov", "solar_mwh_2026", "solar_mwh_2025_jan_nov"],
            ["sum", "h2026_all", "h2026"], ["sum", "h1415", "h1415"], ["share", "h14_h15_share_pct_2026", "h1415", "h2026_all"]]
    f = answer("q627", "At what hour of the day does California throw away the most solar power?", "", spec, rows, [T],
               "CAISO's wind and solar curtailment by local hour (Pacific, the hour beginning), summed over each year's months; 2026 holds January to "
               "November, set against the same eleven months of 2025. The whole system: the data does not say where a curtailment was.")
    for y in ("2019", "2026"):
        hs = cp[cp.variable.str.startswith("curtailed_solar_mwh_h") & (cp.ts_utc.str[:4] == y)].groupby("variable").value.sum()
        set_("q627", f, f"top_hour_{y}", hs.idxmax()[-3:]); set_("q627", f, f"top_hour_share_pct_{y}", float(100 * hs.max() / hs.sum()))
    A["q627"]["sentence"] = (f"Between 2 and 3 in the afternoon: this year {f['top_hour_share_pct_2026']:.0f}% of California's discarded solar went in that hour, "
                             f"and {f['h14_h15_share_pct_2026']:.0f}% between 2 and 4; in 2019 the worst hour was noon. In all, {f['solar_mwh_2026'] / 1e6:.1f} TWh "
                             f"of solar was turned away from January to November, {f['pct_2026_on_2025_jan_nov']:.0f}% more than in those months of 2025.")

    # ---------------- q628: crude oil in tanks (refused as asked: products only)
    T = "eia_petroleum_stocks_state_monthly"
    ps = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_area", "x_product"])
    ps = ps[(ps.x_product == "EPD0") & ps.ts_utc.str[:7].isin(["2025-12", "2026-07"])]; assert set(ps.unit) == {"kbbl"}
    rows = []; spec = []
    for m in ("2025-12", "2026-07"):
        s = ps[ps.ts_utc.str[:7] == m]
        for r in s.itertuples():
            if r.x_area.startswith("S") and len(r.x_area) == 3:
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"st{m}", r.x_area))
            elif r.x_area == "NUS":
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"us{m}", "NUS"))
        spec += [["argmax", f"top_state_{m}", f"st{m}"], ["max", f"top_kbbl_{m}", f"st{m}"], ["val", f"us_kbbl_{m}", f"us{m}"],
                 ["share", f"top_share_pct_{m}", f"top_kbbl_{m}", f"us_kbbl_{m}"]]
    f = answer("q628", "Which state holds the most crude oil in its tanks?", "", spec, rows, [T],
               "Refused as asked: the table holds petroleum products (distillate, gasoline, propane, jet fuel, residual oil) at refineries, bulk "
               "terminals and natural gas plants by state; crude oil is not in it. Held: distillate fuel oil (diesel and heating oil) by state at the "
               "month's end, July 2026 (the newest month) and December 2025; stocks in pipelines and at retail are not in it.")
    A["q628"]["sentence"] = (f"Refused as asked: crude oil is not in the table. Held: Texas holds the most diesel and heating oil, {f['top_kbbl_2026-07'] / 1000:.1f} "
                             f"million barrels at the end of July 2026, {f['top_share_pct_2026-07']:.0f}% of the country's stocks at refineries and terminals.")

    # ---------------- q629: interconnection agreements signed in 2025, by grid
    T = "interconnection_agreements_by_grid"
    ia = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    ia = ia.assign(g=ia.entity.str.split(":", n=1).str[1], y=ia.ts_utc.str[:4])
    rows = []
    for r in ia[(ia.variable == "mw_signed_in_year") & (ia.y == "2025") & ~ia.g.str.contains(":")].itertuples():
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "us25" if r.g == "us" else "g25", r.g))
    for (g_, v_, y_), ro in {("ercot", "projects_signed_in_year", "2025"): "ep", ("ercot", "mw_signed_in_year", "2024"): "e24",
                             ("caiso", "mw_signed_in_year", "2025"): "c25", ("miso", "mw_signed_in_year", "2025"): "m25",
                             ("ercot", "mw_signed_in_year", "2025"): "e25"}.items():
        r = ia[(ia.g == g_) & (ia.variable == v_) & (ia.y == y_)].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, ro, g_))
    spec = [["argmax", "top_grid", "g25"], ["max", "top_mw_2025", "g25"], ["val", "us_mw_2025", "us25"], ["share", "top_share_us_pct", "top_mw_2025", "us_mw_2025"],
            ["val", "top_projects_2025", "ep"], ["val", "top_mw_2024", "e24"], ["val", "caiso_mw_2025", "c25"], ["val", "miso_mw_2025", "m25"]]
    for g_ in ("ercot", "pjm", "nyiso"):
        for r in ia[(ia.g == g_) & (ia.variable == "mw_signed_in_year")].itertuples():
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"d_{g_}", r.y))
        r = ia[(ia.g == g_) & (ia.variable == "mw_signed")].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"a_{g_}", g_))
        spec += [["sum", f"{g_}_dated", f"d_{g_}"], ["val", f"{g_}_all", f"a_{g_}"], ["share", f"{g_}_dated_share_pct", f"{g_}_dated", f"{g_}_all"]]
    f = answer("q629", "Which grid signed the most agreements to connect new power plants this year?", "", spec, rows, [T],
               "Berkeley Lab's Queued Up (2026 edition, through 2025): the megawatts of generation and storage whose interconnection agreement was "
               "signed in 2025, by grid (the seven ISOs, the non-ISO West and Southeast); 2026 is not held. Not every grid's agreements carry a year: "
               "97% of ERCOT's signed megawatts do, 5% of PJM's (none after 2022), so PJM's 2025 is not counted and the ranking is of what is dated. "
               "Signing is not building.")
    set_("q629", f, "pjm_last_year_dated", max(ia[(ia.g == "pjm") & (ia.variable == "mw_signed_in_year")].y))
    A["q629"]["sentence"] = (f"Texas's grid: ERCOT signed agreements for {f['top_mw_2025'] / 1000:.1f} GW of new plants and batteries in 2025 ({f['top_projects_2025']:.0f} "
                             f"projects), {f['top_share_us_pct']:.0f}% of all the dated agreements in the US and nearly twice its 2024; California's grid came next "
                             f"with {f['caiso_mw_2025'] / 1000:.1f} GW. PJM's agreements mostly carry no year, so it cannot be ranked.")

    # ---------------- q630: leaning on other states' plants (refused as asked: gas pipelines)
    T = "eia_state_to_state_capacity"
    s2 = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_state_from", "x_state_to"])
    s2 = s2[(s2.ts_utc.str[:4] == "2025") & (s2.x_state_from != s2.x_state_to)]; assert set(s2.unit) == {"bcf/d"}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "in", r.x_state_to) for r in s2.itertuples()]
    by_ = s2.groupby("x_state_to").value.sum(); top_ = by_.idxmax()
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "top", r.x_state_to) for r in s2[s2.x_state_to == top_].itertuples()]
    spec = [["sum", "top_bcfd_in", "top"], ["argmax", "top_state_in", "top"]]
    f = answer("q630", "Which state leans most on power plants that stand in other states?", "", spec, rows, [T],
               "Refused as asked: the table holds natural gas pipelines' capacity at state borders (EIA's state-to-state capacity, 2026-01 issue), "
               "not power plants or electricity. Held: the pipeline capacity entering each state from another state or from abroad, 2025, billion "
               "cubic feet a day, and the state with the most. Capacity is what the pipes can carry, not what they carried.")
    A["q630"]["sentence"] = (f"Refused as asked: the table holds gas pipelines, not power plants. Held: Louisiana has the most gas pipeline capacity coming "
                             f"in from elsewhere, {f['top_bcfd_in']:.1f} billion cubic feet a day in 2025.")

    # ================= HC. Britain and Europe
    # ---------------- q631: electricity a home, by region of Britain
    T = "desnz_gb_regional_consumption_annual"
    gc = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    gc = gc.assign(a=gc.entity.str.split(":").str[1], it=gc.entity.str.split(":").str[2], y=gc.ts_utc.str[:4])
    regs = ["east_midlands", "east_of_england", "london", "north_east", "north_west", "south_east", "south_west", "west_midlands",
            "yorkshire_humber", "wales", "scotland_inc_unallocated"]
    rows = []; spec = []
    for a_ in regs + ["great_britain_inc_unallocated", "great_britain"]:
        for y in (("2005",) if a_ == "great_britain" else ("2024",)):
            for it, ro in (("consumption_domestic", "c"), ("meters_domestic", "m")):
                r = gc[(gc.a == a_) & (gc.it == it) & (gc.y == y)].iloc[0]
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{ro}_{a_}_{y}", a_))
            spec += [["val", f"c_{a_}_{y}", f"c_{a_}_{y}"], ["val", f"m_{a_}_{y}", f"m_{a_}_{y}"],
                     ["ratio", f"mwh_{a_}_{y}", f"c_{a_}_{y}", f"m_{a_}_{y}"], ["scale", f"kwh_{a_}_{y}", f"mwh_{a_}_{y}", 1000]]
    spec += [["scale", "gb_kwh_2024", "kwh_great_britain_inc_unallocated_2024", 1], ["scale", "gb_kwh_2005", "kwh_great_britain_2005", 1],
             ["pct", "gb_pct_2024_on_2005", "gb_kwh_2024", "gb_kwh_2005"], ["scale", "gb_meters_2024", "m_great_britain_inc_unallocated_2024", 1],
             ["scale", "scotland_kwh", "kwh_scotland_inc_unallocated_2024", 1], ["scale", "london_kwh", "kwh_london_2024", 1]]
    f = answer("q631", "Which part of Britain uses the most electricity for each home?", "", spec, rows, [T],
               "DESNZ's subnational statistics: domestic electricity consumption over domestic meters, 2024 (the newest year), for the nine English "
               "regions, Wales and Scotland (Scotland's and Great Britain's rows include the unallocated consumption, as DESNZ gives them from "
               "2015). A meter is not quite a home: a home with two meters (Economy 7) counts twice. Northern Ireland is not in it.")
    per = {a_: f[f"kwh_{a_}_2024"] for a_ in regs}
    hi, lo = max(per, key=per.get), min(per, key=per.get)
    set_("q631", f, "highest_region", hi); set_("q631", f, "highest_kwh", per[hi]); set_("q631", f, "lowest_region", lo); set_("q631", f, "lowest_kwh", per[lo])
    A["q631"]["sentence"] = (f"The South East: {f['highest_kwh']:,.0f} kWh a home meter in 2024, against {f['lowest_kwh']:,.0f} in the North East, the least. "
                             f"Across Great Britain a home meter used {f['gb_kwh_2024']:,.0f} kWh, {-f['gb_pct_2024_on_2005']:.0f}% less than in 2005.")

    # ---------------- q632: the UK's capacity on local networks
    T = "desnz_uk_capacity_by_connection_annual"
    cn = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(cn.unit) == {"MW"}
    rows = []; spec = []
    for y in ("2011", "2025"):
        for e, ro in (("desnz_conn:uk:distribution:total", "dist"), ("desnz_conn:uk:all:total", "all"), ("desnz_conn:uk:transmission:total", "trans")):
            r = cn[(cn.entity == e) & (cn.ts_utc.str[:4] == y)].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{ro}{y}", y))
        spec += [["val", f"dist_mw_{y}", f"dist{y}"], ["val", f"all_mw_{y}", f"all{y}"], ["val", f"trans_mw_{y}", f"trans{y}"],
                 ["share", f"dist_share_pct_{y}", f"dist_mw_{y}", f"all_mw_{y}"]]
    r = cn[(cn.entity == "desnz_conn:uk:distribution:solar") & (cn.ts_utc.str[:4] == "2025")].iloc[0]
    rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "dsol", "2025"))
    spec += [["val", "dist_solar_mw_2025", "dsol"], ["share", "dist_solar_share_pct_2025", "dist_solar_mw_2025", "dist_mw_2025"]]
    f = answer("q632", "How much of the UK's power plant capacity is connected to local networks rather than the national grid?", "", spec, rows, [T],
               "DUKES table 5.12: the UK's installed capacity at the end of each year (not de-rated) by connection, the distribution networks against "
               "the transmission grid, 2025 against 2011 (the first year held). Rooftop solar and other small plants are in the distribution figure as "
               "DESNZ estimates them. Installed megawatts are not output: solar's are many, its hours of sun few.")
    A["q632"]["sentence"] = (f"Nearly two in five of the UK's power plant megawatts, {f['dist_share_pct_2025']:.0f}% at the end of 2025, plug into local networks, "
                             f"against {f['dist_share_pct_2011']:.0f}% in 2011; half of them are solar panels, while the national grid's own capacity fell from "
                             f"{f['trans_mw_2011'] / 1000:.1f} GW to {f['trans_mw_2025'] / 1000:.1f} GW.")

    # ---------------- q633: the UK's renewables, the newest quarter
    T = "desnz_uk_renewables_quarterly"
    rq = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    rq = rq[(rq.entity == "desnz_et61:total") & (rq.variable == "generated")]; assert set(rq.unit) == {"MWh"}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "all", r.ts_utc[:7]) for r in rq.itertuples()]
    for m, ro in (("2026-04", "q26"), ("2025-04", "q25")):
        r = rq[rq.ts_utc.str[:7] == m].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, ro, m))
    spec = [["val", "q2_2026_mwh", "q26"], ["val", "q2_2025_mwh", "q25"], ["pct", "pct_q2_2026_on_2025", "q2_2026_mwh", "q2_2025_mwh"],
            ["argmax", "max_quarter", "all"], ["max", "max_quarter_mwh", "all"]]
    f = answer("q633", "How much of the UK's electricity came from renewables in the newest quarter held, against the same quarter a year earlier?", "",
               spec, rows, [T],
               "Answered as far as the table reaches: Energy Trends table 6.1 holds renewable generation only, not all generation, so no share is "
               "given. DESNZ's renewable total, April to June 2026 (the newest quarter held) against April to June 2025; the highest quarter held "
               "(from 2010). DESNZ's estimates where no actual figure exists.")
    set_("q633", f, "newest_quarter", max(rq.ts_utc.str[:7]))
    A["q633"]["sentence"] = (f"How much of all of it is not in the table, which holds renewables only. UK renewables made {f['q2_2026_mwh'] / 1e6:.1f} TWh from April "
                             f"to June 2026, {f['pct_q2_2026_on_2025']:+.0f}% on a year before; the quarter before, January to March 2026, was the most held "
                             f"({f['max_quarter_mwh'] / 1e6:.1f} TWh).")

    # ---------------- q634: what Europe's factories pay (refused as asked: no prices)
    T = "eurostat_nonhousehold_bands_annual"
    nb = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    rows = []
    for y in ("2021", "2025"):
        r = nb[(nb.entity == "eurostat_nonhh_bands:DE:MWH_GE150000") & (nb.ts_utc.str[:4] == y)].iloc[0]
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"de{y}", y))
    spec = [["val", "de_ge150000_2021", "de2021"], ["val", "de_ge150000_2025", "de2025"]]
    f = answer("q634", "What do Europe's mid-sized factories pay for electricity now, against before the gas crisis?", "", spec, rows, [T],
               "Refused as asked: Eurostat's table nrg_pc_205_v holds each consumption band's share of non-household electricity consumption, not "
               "prices. Held: the share used in Germany by the largest band (150,000 MWh a year and over), 2025 against 2021.")
    A["q634"]["sentence"] = (f"Refused as asked: the table holds how much each size of business uses, not what it pays. Held: Germany's largest users took "
                             f"{f['de_ge150000_2025']:.1f}% of its business electricity in 2025, against {f['de_ge150000_2021']:.1f}% in 2021.")

    # ---------------- q635: fossil fuels' share, the EU's members
    T = "eurostat_fossil_share_annual"
    fs = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_geo_code"])
    fs = fs[fs.ts_utc.str[:4] == "2024"]; assert set(fs.unit) == {"pct"}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "eu", r.x_geo_code) for r in fs.itertuples() if r.x_geo_code in EU27]
    for c_, ro in (("EU27_2020", "eu27"), ("PL", "pl")):
        r = fs[fs.x_geo_code == c_].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, ro, c_))
    spec = [["count", "members_held", "eu"], ["argmax", "highest", "eu"], ["max", "highest_pct", "eu"], ["argmin", "lowest", "eu"],
            ["min", "lowest_pct", "eu"], ["val", "eu27_pct", "eu27"], ["val", "pl_pct", "pl"]]
    f = answer("q635", "In which EU country does fossil fuel make the largest share of electricity?", "", spec, rows, [T],
               "Answered as far as the table reaches: Eurostat's nrg_ind_ffgae is fossil fuels' share of gross available energy, all energy (heat, "
               "transport, industry and power), not electricity. The 27 members, 2024 (the newest year).")
    A["q635"]["sentence"] = (f"For electricity alone the table cannot say; for all energy, Malta: fossil fuels were {f['highest_pct']:.0f}% of the energy it had "
                             f"available in 2024, against {f['eu27_pct']:.0f}% for the EU and {f['lowest_pct']:.0f}% in Sweden, the least.")

    # ---------------- q636: Poland's coal (refused as asked: Poland not held)
    T = "energy_charts_central_europe"
    ec = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "geo"])
    ec = ec[(ec.geo == "CZ") & (ec.variable == "public_net_power") & ec.ts_utc.str[:4].isin(["2023", "2025"])]; assert set(ec.unit) == {"MW"}
    ec = ec.assign(t=ec.entity.str.split(":").str[2], y=ec.ts_utc.str[:4])
    ec = ec[ec.t != "hydro_pumped_storage_consumption"]
    sums = ec.groupby(["y", "t"]).value.sum().reset_index()
    rows = []
    for r in sums.itertuples():
        e_ = f"energy_charts:cz:{r.t}"
        rows.append(row(T, e_, "public_net_power", f"{r.y}-01-01T00:00:00Z", r.value, f"all{r.y}", r.t))
        if r.t in ("fossil_brown_coal_lignite", "fossil_hard_coal"):
            rows.append(row(T, e_, "public_net_power", f"{r.y}-01-01T00:00:00Z", r.value, f"coal{r.y}", r.t))
        if r.t == "nuclear" and r.y == "2025":
            rows.append(row(T, e_, "public_net_power", f"{r.y}-01-01T00:00:00Z", r.value, "nuc2025", r.t))
    spec = []
    for y in ("2023", "2025"):
        spec += [["sum", f"c{y}", f"coal{y}"], ["sum", f"a{y}", f"all{y}"], ["share", f"cz_coal_share_pct_{y}", f"c{y}", f"a{y}"],
                 ["scale", f"cz_coal_twh_{y}", f"c{y}", 1e-6], ["scale", f"cz_all_twh_{y}", f"a{y}", 1e-6]]
    spec += [["val", "n2025", "nuc2025"], ["share", "cz_nuclear_share_pct_2025", "n2025", "a2025"]]
    f = answer("q636", "How much of Poland's electricity came from coal this year, against five years ago?", "", spec, rows, [T],
               "Refused as asked: Energy-Charts' table in the ERW holds Austria, Switzerland and Czechia, not Poland, and begins at the end of 2022. "
               "Held: Czechia's coal (lignite and hard coal) as a share of its public net production (every production type; pumped storage's "
               "consumption left out), 2025 against 2023, the first whole year held. Each row of the csv is a type's hourly MW summed over the "
               "year (MWh), from the table's hours; an hour Energy-Charts gave in part is not in the table. Plants of industry that do not feed the "
               "public grid are not in it.")
    A["q636"]["sentence"] = (f"Refused as asked: Poland is not in the table. Held: in Czechia coal made {f['cz_coal_share_pct_2025']:.0f}% of public electricity in "
                             f"2025, against {f['cz_coal_share_pct_2023']:.0f}% in 2023, and nuclear {f['cz_nuclear_share_pct_2025']:.0f}%.")

    # ---------------- q637: Spain's homes heated with electricity (refused as asked)
    T = "ine_es_dwellings_electricity_2021"
    es = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); es = es[es.entity == "ine_viv:es"]
    rows = []
    for v, ro in (("dwellings_total", "tot"), ("dwellings_empty", "emp"), ("median_annual_consumption", "med")):
        r = es[es.variable == v].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, ro, v))
    spec = [["val", "dwellings", "tot"], ["val", "empty", "emp"], ["share", "empty_pct", "empty", "dwellings"], ["val", "median_mwh", "med"]]
    f = answer("q637", "How many of Spain's homes heat with electricity?", "", spec, rows, [T],
               "Refused as asked: INE's 2021 census table sorts dwellings by their yearly electricity use, not by how they are heated. Held: Spain's "
               "dwellings, those INE counts as empty from their electricity use, and the median yearly use (MWh).")
    A["q637"]["sentence"] = (f"Refused as asked: the census table does not say how homes are heated. Held: of Spain's {f['dwellings'] / 1e6:.1f} million dwellings in "
                             f"2021, {f['empty_pct']:.0f}% used so little electricity that INE counts them empty; the median home used {f['median_mwh'] * 1000:,.0f} kWh a year.")

    # ================= HD. Far from home
    # ---------------- q638: Liechtenstein's own electricity
    T = "asli_liechtenstein_electricity_annual"
    li = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(li.unit) == {"MWh"}
    li = li.assign(y=li.ts_utc.str[:4])
    rows = []; spec = []
    for y in sorted(li.y.unique()):
        for v in ("generation", "consumption"):
            r = li[(li.y == y) & (li.variable == v)].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{v[:3]}{y}", y))
        spec += [["val", f"g{y}", f"gen{y}"], ["val", f"c{y}", f"con{y}"], ["share", f"own_share_pct_{y}", f"g{y}", f"c{y}"]]
    r = li[(li.y == "2025") & (li.variable == "imports")].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "imp2025", "2025"))
    spec += [["val", "imp", "imp2025"], ["share", "imports_share_pct_2025", "imp", "c2025"], ["scale", "production_mwh_2025", "g2025", 1],
             ["scale", "consumption_mwh_2025", "c2025", 1], ["scale", "production_mwh_2015", "g2015", 1]]
    f = answer("q638", "How much of Liechtenstein's electricity does it make itself?", "", spec, rows, [T],
               "Liechtenstein's statistics office, Energie 2025, table 5: own production over consumption (production plus imports less exports), "
               "each year from 1985 (the first held). Solar is counted by the new method from 2022, as the table gives it.")
    sh = {y: f[f"own_share_pct_{y}"] for y in sorted(li.y.unique())}
    set_("q638", f, "highest_year", max(sh, key=sh.get)); set_("q638", f, "highest_pct", max(sh.values()))
    A["q638"]["sentence"] = (f"A third: Liechtenstein made {f['own_share_pct_2025']:.0f}% of the electricity it used in 2025, nearly twice the {f['own_share_pct_2015']:.0f}% "
                             f"of 2015, and imported the rest; its own production almost doubled in those ten years.")

    # ---------------- q639: Curacao's wind (refused as asked)
    T = "cbs_curacao_electricity_annual"
    cw = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(cw.unit) == {"MWh"}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"p{r.ts_utc[:4]}", r.ts_utc[:4]) for r in cw.itertuples()]
    spec = [["val", "production_mwh_2022", "p2022"], ["val", "production_mwh_2024", "p2024"], ["pct", "pct_2024_on_2022", "production_mwh_2024", "production_mwh_2022"]]
    f = answer("q639", "How much of Curaçao's electricity comes from wind?", "", spec, rows, [T],
               "Refused as asked: CBS Curaçao's table holds Aqualectra's production only, with no split by source. Held: production 2024 against "
               "2022, the first year held.")
    A["q639"]["sentence"] = (f"Refused as asked: the table has no split by source. Held: Aqualectra produced {f['production_mwh_2024'] / 1000:,.0f} GWh in 2024, "
                             f"{f['pct_2024_on_2022']:+.0f}% on 2022.")

    # ---------------- q640: Suriname's dam
    T = "abs_suriname_electricity_annual"
    sr = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    rows = []; spec = []
    for y in ("2019", "2020", "2021", "2022", "2023"):
        for e, v, ro in (("abs_sr:staatsolie:afobaka_hydro", "generation", "afo"), ("abs_sr:ebs", "net_generation", "ebs")):
            r = sr[(sr.entity == e) & (sr.variable == v) & (sr.ts_utc.str[:4] == y)].iloc[0]; assert r.unit == "MWh"
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{ro}{y}", y))
        spec += [["val", f"a{y}", f"afo{y}"], ["val", f"e{y}", f"ebs{y}"], ["share", f"sh{y}", f"a{y}", f"e{y}"]]
    r = sr[(sr.entity == "abs_sr:staatsolie:tout_lui_faut_thermal") & (sr.ts_utc.str[:4] == "2023")].iloc[0]
    rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "th2023", "2023"))
    spec += [["scale", "afobaka_mwh_2023", "a2023", 1], ["scale", "ebs_net_mwh_2023", "e2023", 1], ["scale", "afobaka_share_pct_2023", "sh2023", 1],
             ["scale", "afobaka_share_pct_2019", "sh2019", 1], ["val", "thermal_mwh_2023", "th2023"]]
    f = answer("q640", "How much of Suriname's electricity comes from its dam?", "", spec, rows, [T],
               "Suriname's statistics office (ABS), Environment Statistics, December 2024: the Afobaka dam's generation (Staatsolie's figure, table "
               "7.9) over the national utility EBS's net generation (table 7.8), 2019 to 2023 (2023 the newest year). Two tables of one publication: "
               "the dam's figure may not be net of its own use. Power made outside EBS's system (mines, the interior) is not in it.")
    shs = {y: f[f"sh{y}"] for y in ("2019", "2020", "2021", "2022", "2023")}
    set_("q640", f, "highest_year", max(shs, key=shs.get)); set_("q640", f, "highest_pct", max(shs.values()))
    A["q640"]["sentence"] = (f"About two thirds: the Afobaka dam made {f['afobaka_mwh_2023'] / 1000:,.0f} GWh in 2023, {f['afobaka_share_pct_2023']:.0f}% of the national "
                             f"grid's {f['ebs_net_mwh_2023'] / 1000:,.0f} GWh, up from {f['afobaka_share_pct_2019']:.0f}% in 2019 (the most, {f['highest_pct']:.0f}%, in 2022).")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_ah.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAH.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
