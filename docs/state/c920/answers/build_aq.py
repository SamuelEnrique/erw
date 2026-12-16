"""Chain 920, Part AQ, route 1: answer the twenty questions of questions_aq.md (q801 to q820) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q801.csv to q820.csv,
their .py and .do files, and answersAQ.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_aq.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(801, 821)]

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


MONTH = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
EU27 = "AT BE BG CY CZ DE DK EE EL ES FI FR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split()
STATE = {"AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado", "CT": "Connecticut",
         "DE": "Delaware", "DC": "the District of Columbia", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois",
         "IN": "Indiana", "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland",
         "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota", "MS": "Mississippi", "MO": "Missouri", "MT": "Montana",
         "NE": "Nebraska", "NV": "Nevada", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York",
         "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania",
         "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah",
         "VT": "Vermont", "VA": "Virginia", "WA": "Washington", "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming", "PR": "Puerto Rico"}
MANUF = ["Aluminum Industry : Energy Use : Purchased Electricity",
         "Bulk Chemical : Energy Use : Heat and Power : Purchased Electricity",
         "Cement Industry : Energy Use : Purchased Electricity",
         "Metal-based Durables : Computers : Use : Purchased Electricity",
         "Metal-based Durables : Electrical Equipment : Use : Purchased Electricity",
         "Metal-based Durables : Fabricated Metal Products : Use : Purchased Electricity",
         "Metal-based Durables : Machinery : Use : Purchased Electricity",
         "Metal-based Durables : Transportation Equipment : Use : Purchased Electricity",
         "Food Industry : Energy Use : Purchased Electricity",
         "Glass Industry : Energy Use : Purchased Electricity",
         "Iron and Steel : Energy Use : Purchased Electricity",
         "Other Manufacturing : Light Chemicals : Use : Purchased Electricity",
         "Other Manufacturing : Miscellaneous Finished Goods : Use : Purchased Electricity",
         "Other Manufacturing : Other Primary Metals : Use : Purchased Electricity",
         "Other Manufacturing : Other Non-Metallic Minerals : Use : Purchased Electricity",
         "Other Manufacturing : Plastics : Use : Purchased Electricity",
         "Paper Industry : Energy Use : Purchased Electricity",
         "Refining Industry : Total Energy Use : Purchased Electricity"]


def main():
    import datetime as _dt
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def chunks(T, cols, keep):
        return pd.concat([keep(ch) for ch in read(T, usecols=cols, chunks=True)])

    def st(g):
        return STATE.get(g.replace("US-", ""), g)

    # ================= QA. Fuel for the winter
    # ---------------- q801
    T = "eia_petroleum_stocks_state_monthly"
    p = read(T, usecols=["entity", "ts_utc", "value", "geo", "x_area", "x_product"])
    p = p[(p.x_product == "EPD0") & p.value.notna()].copy(); p["m"] = p.ts_utc.str[:7]
    s = p[p.x_area.str.startswith("S") & p.geo.str.startswith("US-")]
    m = s.m.max(); y0 = f"{int(m[:4]) - 1}{m[4:]}"
    a = s[s.m == m].set_index("geo").value; b = s[s.m == y0].set_index("geo").value
    ix = a.index.intersection(b.index); d = (a[ix] - b[ix])
    rows = []
    f = answer("q801", "Going into this winter, which state's stocks of oil products fell the most against a year before?", "", [], rows, [T],
               "In part: the table holds no total of oil products. Distillate fuel oil (heating oil and diesel, EIA's EPD0) at refineries, bulk "
               "terminals and natural gas plants, thousand barrels at the month's end, by state: the newest month held against the same month a year before.")
    set_("q801", f, "month", m); set_("q801", f, "states_compared", int(len(ix)))
    t = min(ix, key=lambda g: (d[g], g))
    set_("q801", f, "top_fall_state", t); set_("q801", f, "top_fall_now_kbbl", float(a[t])); set_("q801", f, "top_fall_before_kbbl", float(b[t]))
    set_("q801", f, "top_fall_kbbl", float(d[t])); set_("q801", f, "top_fall_pct", float(100 * (a[t] / b[t] - 1)))
    pc = {g: 100 * (a[g] / b[g] - 1) for g in ix if b[g] > 0}
    tp = min(pc, key=lambda g: (pc[g], g)); set_("q801", f, "top_pct_state", tp); set_("q801", f, "top_pct", float(pc[tp]))
    set_("q801", f, "states_fell", int((d < 0).sum()))
    u = p[p.x_area == "NUS"].set_index("m").value
    set_("q801", f, "us_now_kbbl", float(u[m])); set_("q801", f, "us_before_kbbl", float(u[y0])); set_("q801", f, "us_pct", float(100 * (u[m] / u[y0] - 1)))
    for g in sorted(ix, key=lambda g: d[g])[:10]:
        rows.append(row(T, g, "distillate_stocks_kbbl", f"{m}-01T00:00:00Z", a[g], "now", st(g)))
        rows.append(row(T, g, "distillate_stocks_kbbl", f"{y0}-01T00:00:00Z", b[g], "year_before", st(g)))
    A["q801"]["sentence"] = (f"In part (distillate fuel oil, the heating oil and diesel EIA counts by state): at the end of {MONTH[int(m[5:]) - 1]} {m[:4]}, "
                             f"{st(t)}'s stocks were {-f['top_fall_kbbl']:,.0f} thousand barrels below a year before ({-f['top_fall_pct']:.1f}% less), the largest fall; "
                             f"in percent, {st(tp)}'s fell most ({-f['top_pct']:.1f}% less). The country's were {-f['us_pct']:.1f}% lower; {f['states_fell']} of "
                             f"{f['states_compared']} states fell.")

    # ---------------- q802
    T = "eurostat_gas_imports_monthly"
    g = read(T, usecols=["ts_utc", "value", "x_geo_code", "x_siec", "x_partner"])
    g = g[(g.x_geo_code == "EU27_2020") & (g.x_siec == "G3000") & g.value.notna()].copy(); g["m"] = g.ts_utc.str[:7]
    v = g.set_index(["x_partner", "m"]).value
    y = int(g[(g.x_partner == "TOTAL") & (g.m.str[5:] == "12")].m.str[:4].astype(int).max())
    rows = []
    f = answer("q802", "How much natural gas did the European Union import in the newest December held, against December 2020?", "", [], rows, [T],
               "Eurostat's imports of natural gas (G3000, LNG included) of the EU27_2020 aggregate, MWh (gross calorific value); the total sums the "
               "members' imports from every partner, other members included. In part: the aggregate holds no partner row for December 2019 or 2020, "
               "so December 2020 is compared as a total only and the partners against December 2021, the last before the war in Ukraine.")
    set_("q802", f, "newest_december", y)
    set_("q802", f, f"total_dec_{y}_mwh", float(v[("TOTAL", f"{y}-12")])); set_("q802", f, "total_dec_2020_mwh", float(v[("TOTAL", "2020-12")]))
    set_("q802", f, "total_change_pct", float(100 * (v[("TOTAL", f"{y}-12")] / v[("TOTAL", "2020-12")] - 1)))
    set_("q802", f, "total_dec_2021_mwh", float(v[("TOTAL", "2021-12")]))
    for pp in ("RU", "US", "NO"):
        for yy in (y, 2021):
            x = float(v.get((pp, f"{yy}-12"), 0.0))
            set_("q802", f, f"{pp.lower()}_dec_{yy}_mwh", x); set_("q802", f, f"{pp.lower()}_share_pct_{yy}", float(100 * x / v[("TOTAL", f"{yy}-12")]))
            rows.append(row(T, f"eurostat_gas_imports:EU27_2020:G3000:{pp}", "imports_mwh", f"{yy}-12-01T00:00:00Z", x, f"dec{yy}", pp))
    for yy in (2020, 2021, y):
        rows.append(row(T, "eurostat_gas_imports:EU27_2020:G3000:TOTAL", "imports_mwh", f"{yy}-12-01T00:00:00Z", v[("TOTAL", f"{yy}-12")], f"dec{yy}", "TOTAL"))
    set_("q802", f, "decembers_with_partners", ",".join(sorted(g[(g.x_partner == "RU") & (g.m.str[5:] == "12")].m.str[:4])))
    A["q802"]["sentence"] = (f"The EU's members imported {f[f'total_dec_{y}_mwh'] / 1e6:,.0f} TWh of gas in December {y}, {-f['total_change_pct']:.0f}% less than "
                             f"in December 2020 (the total counts imports between members too). Russia's share fell from {f['ru_share_pct_2021']:.1f}% in "
                             f"December 2021 to {f[f'ru_share_pct_{y}']:.1f}%; the United States' rose from {f['us_share_pct_2021']:.1f}% to "
                             f"{f[f'us_share_pct_{y}']:.1f}%; Norway's was {f[f'no_share_pct_{y}']:.1f}%.")

    # ---------------- q803
    T = "eia_coal_receipts_annual"
    c = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_plant_id"])
    c = c[(c.variable == "quantity") & (c.entity.str.split(":").str[4] == "TOT") & c.value.notna()].copy(); c["y"] = c.ts_utc.str[:4].astype(int)
    q = c.groupby("y").value.sum(); pl = c.groupby("y").x_plant_id.nunique(); n = int(q.index.max())
    rows = [row(T, "eia_coal_receipt:US", "receipts_short_tons", f"{yy}-01-01T00:00:00Z", q[yy], "year", str(yy)) for yy in q.index]
    f = answer("q803", "How much coal did America's power plants take in during the newest year held, against ten years before?", "", [], rows, [T],
               "EIA's coal receipts at power plants (Form EIA-923), short tons, the rank total (TOT) of each mine, plant, supplier, contract and "
               "transport key, summed by year; a value EIA withholds has no row, so this is the sum EIA gives.")
    set_("q803", f, "newest_year", n)
    for yy in (n, n - 10, 2008):
        set_("q803", f, f"short_tons_{yy}", float(q[yy])); set_("q803", f, f"plants_{yy}", int(pl[yy]))
    set_("q803", f, "change_pct_ten_years", float(100 * (q[n] / q[n - 10] - 1))); set_("q803", f, "top_year", int(max(q.index, key=lambda yy: (q[yy], yy))))
    A["q803"]["sentence"] = (f"America's power plants took in {f[f'short_tons_{n}'] / 1e6:.0f} million short tons of coal in {n}, {-f['change_pct_ten_years']:.0f}% "
                             f"less than the {f[f'short_tons_{n - 10}'] / 1e6:.0f} million of {n - 10}, from {f[f'plants_{n}']} plants against {f[f'plants_{n - 10}']}.")

    # ---------------- q804
    T = "eurostat_household_electricity_annual"
    h = read(T, usecols=["variable", "ts_utc", "value", "x_geo_code"])
    h = h[h.variable.isin(["total", "space_heating"]) & h.value.notna()].copy(); h["y"] = h.ts_utc.str[:4].astype(int)
    v = h.set_index(["x_geo_code", "variable", "y"]).value
    y = int(h[(h.x_geo_code == "EU27_2020") & (h.variable == "total")].y.max())
    cc = {gg: float(v[(gg, "total", y)]) for gg in EU27 if (gg, "total", y) in v.index}
    od = sorted(cc, key=lambda gg: (-cc[gg], gg)); eu = float(v[("EU27_2020", "total", y)])
    rows = [row(T, f"eurostat_household_electricity:{gg}", "household_electricity_mwh", f"{y}-01-01T00:00:00Z", cc[gg], "country", gg) for gg in od]
    rows.append(row(T, "eurostat_household_electricity:EU27_2020", "household_electricity_mwh", f"{y}-01-01T00:00:00Z", eu, "eu", "EU27_2020"))
    f = answer("q804", "In which EU country do homes use the most electricity, and how much against the EU as a whole?", "", [], rows, [T],
               "Eurostat's final electricity consumption of households (nrg_d_hhq, FC_OTH_HH_E), MWh, the newest year held for the EU27_2020 "
               "aggregate; the 27 members ranked; space heating is Eurostat's end use FC_OTH_HH_E_SH.")
    set_("q804", f, "year", y); set_("q804", f, "countries_held", len(cc)); set_("q804", f, "eu_mwh", eu)
    for i, k in enumerate(("top", "second", "third")):
        set_("q804", f, f"{k}_country", od[i]); set_("q804", f, f"{k}_mwh", cc[od[i]]); set_("q804", f, f"{k}_share_pct", 100 * cc[od[i]] / eu)
    set_("q804", f, "top_heating_share_pct", float(100 * v[(od[0], "space_heating", y)] / cc[od[0]]))
    set_("q804", f, "eu_heating_share_pct", float(100 * v[("EU27_2020", "space_heating", y)] / eu))
    A["q804"]["sentence"] = (f"In {y}, France's homes used the most electricity of the EU's 27 members, {f['top_mwh'] / 1e6:.0f} TWh, {f['top_share_pct']:.0f}% of the "
                             f"EU's {eu / 1e6:.0f} TWh, ahead of Germany's {f['second_mwh'] / 1e6:.0f} TWh; {f['top_heating_share_pct']:.0f}% of France's went "
                             f"to heating rooms, against {f['eu_heating_share_pct']:.0f}% across the EU.") if od[:2] == ["FR", "DE"] else "CHECK"

    # ---------------- q805
    T = "desnz_uk_electricity_quarterly"
    e = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    e = e[(e.variable == "supplied") & e.entity.isin(["desnz_et51:all_generating_companies:total_all_generating_companies",
                                                       "desnz_et51:all_generating_companies:net_imports"]) & e.value.notna()]
    qv = e.groupby(e.ts_utc.str[:7]).value.sum()

    def nd(yy, m0):
        a_ = _dt.date(yy, m0, 1); b_ = _dt.date(yy + (m0 == 10), (m0 + 2) % 12 + 1, 1)
        return (b_ - a_).days
    pct = {yy: (100 * (qv[f"{yy}-01"] / qv[f"{yy}-07"] - 1), 100 * ((qv[f"{yy}-01"] / nd(yy, 1)) / (qv[f"{yy}-07"] / nd(yy, 7)) - 1)) for yy in range(2016, 2026)}
    rows = []
    for yy in range(2016, 2026):
        rows.append(row(T, "desnz_et51:supplied_plus_net_imports", "supplied_mwh_per_day", f"{yy}-01-01T00:00:00Z", qv[f"{yy}-01"] / nd(yy, 1), "q1", str(yy)))
        rows.append(row(T, "desnz_et51:supplied_plus_net_imports", "supplied_mwh_per_day", f"{yy}-07-01T00:00:00Z", qv[f"{yy}-07"] / nd(yy, 7), "q3", str(yy)))
    f = answer("q805", "How much more electricity does Britain use in the winter quarter than in the summer quarter?", "", [], rows, [T],
               "In part: DESNZ's Energy Trends table 5.1c, electricity supplied by all generating companies plus net imports (MWh), not use; the "
               "winter quarter is January to March, the summer quarter July to September; per day beside the quarter's total.")
    set_("q805", f, "q1_2025_mwh", float(qv["2025-01"])); set_("q805", f, "q3_2025_mwh", float(qv["2025-07"]))
    set_("q805", f, "q1_2025_days", nd(2025, 1)); set_("q805", f, "q3_2025_days", nd(2025, 7))
    set_("q805", f, "winter_over_summer_pct_2025", float(pct[2025][0])); set_("q805", f, "winter_over_summer_per_day_pct_2025", float(pct[2025][1]))
    set_("q805", f, "mean_per_day_pct_2016_2025", float(sum(x[1] for x in pct.values()) / len(pct))); set_("q805", f, "per_day_pct_2016", float(pct[2016][1]))
    set_("q805", f, "q1_2026_mwh", float(qv["2026-01"]))
    A["q805"]["sentence"] = (f"In part (electricity supplied, imports included): Britain's January to March 2025 took {f['q1_2025_mwh'] / 1e6:.1f} TWh against "
                             f"{f['q3_2025_mwh'] / 1e6:.1f} TWh in July to September, {f['winter_over_summer_per_day_pct_2025']:.0f}% more a day; the mean of "
                             f"2016 to 2025 was {f['mean_per_day_pct_2016_2025']:.0f}% more a day.")

    # ================= QB. The grids at the year's turn
    # ---------------- q806
    T = "grid_stress_yearly"
    gs = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    gs = gs[gs.variable.isin(["peak_demand_mw", "evening_ramp_3h_max_share_of_peak_pct"]) & gs.value.notna()].copy()
    gs["g"] = gs.entity.str.split(":").str[1]; gs["y"] = gs.ts_utc.str[:4].astype(int)
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, r.variable, f"{r.g} {r.y}") for r in gs.itertuples()]
    f = answer("q806", "In which year were America's grids most stressed, by the ERW's measure, and where does 2026 stand?", "", [], rows, [T],
               "In part: the ERW measures stress several ways, not one. Here two, by grid (the seven ISOs): the year's highest demand "
               "(peak_demand_mw) and the steepest three-hour evening rise of net load as a share of the year's peak "
               "(evening_ramp_3h_max_share_of_peak_pct). 2019 on; 2026 is the year to date (SPP holds no 2026).")
    grids = sorted(gs.g.unique()); set_("q806", f, "grids", len(grids)); n26 = r26 = 0
    for gg in grids:
        for k, sname in (("peak_demand_mw", "peak"), ("evening_ramp_3h_max_share_of_peak_pct", "ramp")):
            ys = gs[(gs.g == gg) & (gs.variable == k)].set_index("y").value
            t = int(max(ys.index, key=lambda yy: (ys[yy], yy)))
            set_("q806", f, f"{gg}_{sname}_top_year", t); set_("q806", f, f"{gg}_{sname}_top", float(ys[t]))
            if 2026 in ys.index:
                set_("q806", f, f"{gg}_{sname}_2026", float(ys[2026]))
            n26 += (t == 2026) and sname == "peak"; r26 += (t == 2026) and sname == "ramp"
    set_("q806", f, "grids_peak_top_2026", int(n26)); set_("q806", f, "grids_ramp_top_2026", int(r26))
    A["q806"]["sentence"] = (f"In part (two of the ERW's measures): 2026 set the highest demand held in {n26} of the 7 grids, ERCOT {f['ercot_peak_2026']:,.0f} MW, "
                             f"MISO {f['miso_peak_2026']:,.0f} MW and PJM {f['pjm_peak_2026']:,.0f} MW, and the steepest evening rise, as a share of the peak, in {r26}.")

    # ---------------- q807
    T = "ercot_peak_premium_annual"
    pp_ = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    pp_ = pp_[(pp_.entity == "ercot:HB_HUBAVG") & pp_.variable.isin(["ytd_peak_mean", "ytd_all_mean", "peak_mean", "all_mean", "ytd_peak_median", "ytd_all_median", "ytd_n_scarcity"]) & pp_.value.notna()].copy()
    pp_["y"] = pp_.ts_utc.str[:4].astype(int); v = pp_.set_index(["variable", "y"]).value; ys = sorted(pp_.y.unique())
    ytd = {int(yy): float(v[("ytd_peak_mean", yy)] - v[("ytd_all_mean", yy)]) for yy in ys if ("ytd_peak_mean", yy) in v.index}
    full = {int(yy): float(v[("peak_mean", yy)] - v[("all_mean", yy)]) for yy in ys if yy < max(ys)}
    rows = [row(T, "ercot:HB_HUBAVG", "ytd_peak_mean_less_ytd_all_mean", f"{yy}-01-01T00:00:00Z", ytd[yy], "ytd_extra", str(yy)) for yy in sorted(ytd)]
    f = answer("q807", "Did the extra that Texas pays for power in its peak hours rise or fall in 2026?", "", [], rows, [T],
               "The ERW's peak premium table, ERCOT's hub average (HB_HUBAVG), real-time: the mean price of the peak block (16:00 to 21:00 local) "
               "less the mean of all intervals, USD/MWh, year to date (1 January to the local day and time of the last interval held, 23:45 Central on 14 December), "
               "so 2026 is set against the same span of every year from 2015.")
    for yy in (2026, 2025, 2024):
        set_("q807", f, f"ytd_extra_{yy}", ytd[yy])
    for k in ("ytd_peak_mean", "ytd_all_mean"):
        for yy in (2026, 2025):
            set_("q807", f, f"{k}_{yy}", float(v[(k, yy)]))
    t = max(ytd, key=lambda yy: (ytd[yy], yy)); set_("q807", f, "ytd_top_year", t); set_("q807", f, "ytd_top_extra", ytd[t])
    ft = max(full, key=lambda yy: (full[yy], yy)); set_("q807", f, "full_top_year", ft); set_("q807", f, "full_top_extra", full[ft])
    set_("q807", f, "full_extra_2025", full[2025])
    set_("q807", f, "ytd_rank_2026", sorted(ytd, key=lambda yy: -ytd[yy]).index(2026) + 1); set_("q807", f, "years", len(ytd))
    # round Y41 (Y30's charts): the premium by median, and the intervals at or above 1,000 USD/MWh, year to date, every year
    for yy in sorted(ytd):
        md = float(v[("ytd_peak_median", yy)] - v[("ytd_all_median", yy)]); ns = float(v[("ytd_n_scarcity", yy)])
        set_("q807", f, f"ytd_extra_{yy}", ytd[yy]); set_("q807", f, f"ytd_median_extra_{yy}", md); set_("q807", f, f"ytd_n_scarcity_{yy}", ns)
        rows.append(row(T, "ercot:HB_HUBAVG", "ytd_peak_median_less_ytd_all_median", f"{yy}-01-01T00:00:00Z", md, "ytd_median_extra", str(yy)))
        rows.append(row(T, "ercot:HB_HUBAVG", "ytd_n_scarcity", f"{yy}-01-01T00:00:00Z", ns, "ytd_n_scarcity", str(yy)))
    A["q807"]["sentence"] = (f"It fell: to mid-December 2026, power in ERCOT's peak hours (4 to 9 pm) averaged ${f['ytd_extra_2026']:.2f}/MWh more than the "
                             f"mean of all hours, against ${f['ytd_extra_2025']:.2f} in the same span of 2025 and ${f['ytd_extra_2024']:.2f} in 2024; the most was "
                             f"${f['ytd_top_extra']:.2f} in {f['ytd_top_year']}.")

    # ---------------- q808
    T = "interchange_pair_daily"
    ip = chunks(T, ["entity", "ts_utc", "value", "x_level"],
                lambda ch: ch[(ch.x_level == "ba") & (ch.ts_utc.str[5:7] == "12") & ch.ts_utc.str[:4].isin(["2025", "2026"])
                              & (ch.ts_utc.str[8:10].astype(int) <= 14) & ch.value.notna()])
    ip["y"] = ip.ts_utc.str[:4].astype(int)
    rows = []
    f = answer("q808", "Which pair of neighbouring grids sent the most power between them in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T], "The ERW's interchange between pairs of balancing authorities (x_level ba, EIA-930 as the two sides report it), "
               "MWh: a pair's flow is the sum of its daily net flows, 1 to 14 December (Eastern days); a negative flow runs from the second to the first.")
    for yy in (2026, 2025):
        x = ip[ip.y == yy]; set_("q808", f, f"days_{yy}", int(x.ts_utc.str[:10].nunique()))
        s_ = x.groupby("entity").value.sum(); od = sorted(s_.index, key=lambda e_: (-abs(s_[e_]), e_))
        for i in range(3):
            set_("q808", f, f"pair{i + 1}_{yy}", od[i].split(":")[1]); set_("q808", f, f"pair{i + 1}_{yy}_mwh", float(s_[od[i]]))
        for e_ in od[:8]:
            rows.append(row(T, e_, "interchange_mwh_1_14_december", f"{yy}-12-01T00:00:00Z", s_[e_], f"dec{yy}", e_.split(":")[1]))
    t = f["pair1_2026"]; set_("q808", f, "top2026_in_2025_mwh", float(ip[(ip.y == 2025) & (ip.entity == "eia930:" + t)].value.sum()))
    A["q808"]["sentence"] = (f"Arizona Public Service and the Salt River Project: in 1 to 14 December 2026, {abs(f['pair1_2026_mwh']) / 1e3:,.0f} thousand MWh "
                             f"net ran from SRP to APS, against {abs(f['top2026_in_2025_mwh']) / 1e3:,.0f} thousand in the same days of 2025, when it was also "
                             f"first; MISO to TVA was second in 2026 ({f['pair2_2026_mwh'] / 1e3:,.0f} thousand).") if t == "AZPS-SRP" and f["pair1_2026_mwh"] < 0 else "CHECK"

    # ---------------- q809
    T = "spp_mtlf_hourly"
    sp = chunks(T, ["entity", "variable", "ts_utc", "value", "vintage", "x_horizon_hours"],
                lambda ch: ch[(ch.entity == "spp:SPP") & ch.value.notna()])
    ac = sp[sp.variable == "load_actual_mw"].sort_values(["ts_utc", "vintage"]).drop_duplicates("ts_utc", keep="last").set_index("ts_utc").value
    fc = sp[(sp.variable == "load_forecast_mtlf_mw") & sp.x_horizon_hours.between(15, 38)].sort_values(["ts_utc", "vintage"]).drop_duplicates("ts_utc", keep="last").set_index("ts_utc").value
    ix = fc.index.intersection(ac.index); j = pd.DataFrame({"a": ac[ix], "f": fc[ix]}); j = j[j.a > 0]
    lt = pd.to_datetime(j.index, utc=True).tz_convert("America/Chicago"); j["mo"] = lt.month; j["yr"] = lt.year
    j["err"] = (j.f - j.a).abs() / j.a; j["bias"] = (j.f - j.a) / j.a
    rows = []
    f = answer("q809", "How far off is the central plains grid's own forecast of demand in its coldest hours, against its mildest?", "", [], rows, [T],
               "In part: the table holds no temperature. SPP's mid-term load forecast made the morning before (the file published at 09:00 "
               "Central, horizons 15 to 38 hours) against its actual load, the mean absolute error in percent: in each winter (December to "
               "February, Central) all hours and its 50 hours of highest load, against all hours of April, May and October.")
    for w in (2023, 2024, 2025):
        x = j[((j.mo == 12) & (j.yr == w)) | (j.mo.isin([1, 2]) & (j.yr == w + 1))]
        top = x.sort_values(["a", "f"], ascending=[False, True]).head(50)
        set_("q809", f, f"winter_{w}_hours", int(len(x))); set_("q809", f, f"winter_{w}_mape_pct", float(100 * x.err.mean()))
        set_("q809", f, f"winter_{w}_top50_mape_pct", float(100 * top.err.mean())); set_("q809", f, f"winter_{w}_top50_bias_pct", float(100 * top.bias.mean()))
        set_("q809", f, f"winter_{w}_top_load_mw", float(top.a.iloc[0]))
        rows.append(row(T, "spp:SPP", "mape_pct_winter_all_hours", f"{w}-12-01T00:00:00Z", 100 * x.err.mean(), "winter_all", f"{w}/{w + 1}"))
        rows.append(row(T, "spp:SPP", "mape_pct_winter_top50_hours", f"{w}-12-01T00:00:00Z", 100 * top.err.mean(), "winter_top50", f"{w}/{w + 1}"))
    for yy in (2024, 2025, 2026):
        x = j[j.mo.isin([4, 5, 10]) & (j.yr == yy)]
        set_("q809", f, f"mild_{yy}_hours", int(len(x))); set_("q809", f, f"mild_{yy}_mape_pct", float(100 * x.err.mean()))
        rows.append(row(T, "spp:SPP", "mape_pct_apr_may_oct", f"{yy}-04-01T00:00:00Z", 100 * x.err.mean(), "mild", str(yy)))
    A["q809"]["sentence"] = (f"In part (no temperature held): in winter 2025/26 SPP's forecast of the morning before was off by {f['winter_2025_top50_mape_pct']:.1f}% "
                             f"on average in its 50 heaviest hours and {f['winter_2025_mape_pct']:.1f}% over the whole winter, against {f['mild_2025_mape_pct']:.1f}% "
                             f"in April, May and October 2025.")

    # ---------------- q810
    T = "storage_capacity"
    sc = read(T, usecols=["capacity_mw", "status", "operating_year", "planned_year", "energy_capacity_mwh"])
    sc = sc[sc.capacity_mw.notna()].copy()
    sc["oy"] = sc.operating_year.astype("Int64").astype(str); sc["py"] = sc.planned_year.astype("Int64").astype(str)
    rows = []
    f = answer("q810", "How much battery capacity did America add in 2026, against 2025?", "", [], rows, [T],
               "In part: the ERW's battery table from EIA-860M as of October 2026, nameplate MW of battery generators by the year they began "
               "operating (operating, and retired since); 2026 is January to October. Planned and under construction for 2026 given apart.")
    for k in ("2024", "2025", "2026"):
        x = sc[sc.status.isin(["operating", "retired"]) & (sc.oy == k)]
        set_("q810", f, f"mw_{k}", float(x.capacity_mw.sum())); set_("q810", f, f"units_{k}", int(len(x)))
        if k != "2024":
            set_("q810", f, f"mwh_{k}", float(x.energy_capacity_mwh.sum()))
        rows.append(row(T, "storage_capacity:US", "battery_mw_began_operating", f"{k}-01-01T00:00:00Z", x.capacity_mw.sum(), "added", k))
    x = sc[sc.status.isin(["planned", "under_construction"]) & (sc.py == "2026")]
    set_("q810", f, "mw_rest_2026", float(x.capacity_mw.sum())); set_("q810", f, "units_rest_2026", int(len(x)))
    rows.append(row(T, "storage_capacity:US", "battery_mw_planned", "2026-01-01T00:00:00Z", x.capacity_mw.sum(), "planned", "2026 rest"))
    set_("q810", f, "change_2026_vs_2025_pct", float(100 * (f["mw_2026"] / f["mw_2025"] - 1)))
    A["q810"]["sentence"] = (f"In part (EIA-860M to October 2026): {f['mw_2026'] / 1e3:.1f} GW of batteries began operating in January to October 2026, against "
                             f"{f['mw_2025'] / 1e3:.1f} GW in all of 2025; another {f['mw_rest_2026'] / 1e3:.1f} GW was planned or being built for the rest of 2026.")

    # ================= QC. Homes and the bill
    # ---------------- q811
    T = "eia861m_utility_sales_monthly"
    m8 = chunks(T, ["variable", "ts_utc", "value", "x_state", "x_ownership"],
                lambda ch: ch[(ch.ts_utc.str[5:7] == "12") & (ch.x_ownership != "Behind the Meter") & ch.value.notna()
                              & ch.variable.isin(["residential_sales", "residential_customers"])])
    m8["y"] = m8.ts_utc.str[:4].astype(int); y = int(m8.y.max()); x = m8[m8.y == y]
    pv = x.pivot_table(index="x_state", columns="variable", values="value", aggfunc="sum")
    k = (1000 * pv.residential_sales / pv.residential_customers)
    kk = k[(pv.residential_customers > 0) & (k.index != "PR")]
    od = sorted(kk.index, key=lambda s_: (-kk[s_], s_))
    rows = [row(T, f"eia861m:{s_}", "residential_kwh_per_customer", f"{y}-12-01T00:00:00Z", kk[s_], "state", st(s_)) for s_ in od]
    f = answer("q811", "In which state did homes use the most electricity each in the newest December held, and which the least?", "", [], rows, [T],
               "In part: Form EIA-861M's monthly sample of utilities only (EIA's estimate for the utilities outside it is not in the table), "
               "residential sales over residential customers, kWh a customer for the month, sellers behind the meter left out (their "
               "customers also buy from a utility); the 50 states and DC ranked, Puerto Rico apart.")
    set_("q811", f, "pr_kwh", float(k["PR"])); set_("q811", f, "december", y); set_("q811", f, "states", int(len(kk)))
    set_("q811", f, "top_state", od[0]); set_("q811", f, "top_kwh", float(kk[od[0]])); set_("q811", f, "top_kwh_per_day", float(kk[od[0]] / 31))
    set_("q811", f, "second_state", od[1]); set_("q811", f, "second_kwh", float(kk[od[1]]))
    set_("q811", f, "bottom_state", od[-1]); set_("q811", f, "bottom_kwh", float(kk[od[-1]])); set_("q811", f, "bottom_kwh_per_day", float(kk[od[-1]] / 31))
    set_("q811", f, "median_kwh", float(kk.median())); set_("q811", f, "all_kwh", float(1000 * pv.residential_sales.sum() / pv.residential_customers.sum()))
    set_("q811", f, "top_ratio_to_bottom", float(kk[od[0]] / kk[od[-1]]))
    A["q811"]["sentence"] = (f"In December {y}, homes served by the utilities EIA samples each month used the most in {st(od[0])}, {f['top_kwh']:,.0f} kWh "
                             f"({f['top_kwh_per_day']:.0f} a day), and the least in {st(od[-1])}, {f['bottom_kwh']:,.0f} kWh ({f['bottom_kwh_per_day']:.0f} a day), "
                             f"about a quarter as much; the middle state used {f['median_kwh']:,.0f} kWh.")

    # ---------------- q812
    T = "eia861_distributed_generation"
    dg = read(T, usecols=["variable", "ts_utc", "value", "x_state"])
    dg = dg[(dg.variable == "pv_capacity_residential") & dg.value.notna()].copy(); dg["y"] = dg.ts_utc.str[:4].astype(int)
    y = int(dg.y.max()); kq = dg[dg.y == y].groupby("x_state").value.sum()
    t = max(kq.index, key=lambda s_: (kq[s_], s_))
    rows = [row(T, f"eia861_dg:{s_}", "pv_capacity_residential_mw", f"{y}-01-01T00:00:00Z", kq[s_], "state", st(s_)) for s_ in kq.sort_values(ascending=False).index[:10]]
    f = answer("q812", "In which state do the most homes have their own solar panels, as a share of homes?", "", [], rows, [T],
               "Refused as asked: eia861_distributed_generation holds distributed generation that is not net metered, by utility, and counts no "
               "homes; most home panels are net metered. What it holds: residential solar capacity outside net metering (pv_capacity_residential, "
               "MW, AC and DC as EIA gives them), by state, the newest year.")
    set_("q812", f, "year", y); set_("q812", f, "states", int(len(kq))); set_("q812", f, "top_state", t); set_("q812", f, "top_mw", float(kq[t]))
    set_("q812", f, "us_mw", float(kq.sum()))
    A["q812"]["sentence"] = (f"Refused as asked: the table counts no homes, and holds only panels outside net metering, where most home panels sit. Of the "
                             f"{f['us_mw']:,.0f} MW of such home solar it lists for {y}, {st(t)} holds {f['top_mw']:,.0f} MW.")

    # ---------------- q813
    T = "desnz_gb_regional_consumption_annual"
    rg = read(T, usecols=["entity", "ts_utc", "value"])
    rg = rg[rg.value.notna()].copy(); rg["a"] = rg.entity.str.split(":").str[1]; rg["it"] = rg.entity.str.split(":").str[2]; rg["y"] = rg.ts_utc.str[:4].astype(int)
    v = rg.set_index(["a", "it", "y"]).value; y0 = int(rg.y.min()); y1 = int(rg.y.max())
    reg = "east_midlands east_of_england london north_east north_west south_east south_west west_midlands yorkshire_humber wales".split()
    ch = {a_: float(100 * (v[(a_, "consumption_total", y1)] / v[(a_, "consumption_total", y0)] - 1)) for a_ in reg}
    od = sorted(ch, key=lambda a_: (ch[a_], a_))
    rows = [row(T, f"desnz_sub:{a_}:consumption_total", "consumption_change_pct", f"{y1}-01-01T00:00:00Z", ch[a_], "change_2005_2024", a_) for a_ in od]
    f = answer("q813", "Which region of Great Britain cut its electricity use the most since the earliest year held?", "", [], rows, [T],
               "DESNZ's subnational electricity consumption, all meters (consumption_total, MWh), 2005 (the earliest year held) against 2024. "
               "Scotland's and Great Britain's series include the unallocated consumption from 2015 and not before: the nine regions of England "
               "and Wales are compared from 2005; Scotland and Great Britain from 2015 only.")
    set_("q813", f, "first_year", y0); set_("q813", f, "last_year", y1)
    set_("q813", f, "top_cut_region", od[0]); set_("q813", f, "top_cut_pct", ch[od[0]])
    set_("q813", f, "top_cut_first_mwh", float(v[(od[0], "consumption_total", y0)])); set_("q813", f, "top_cut_last_mwh", float(v[(od[0], "consumption_total", y1)]))
    set_("q813", f, "least_cut_region", od[-1]); set_("q813", f, "least_cut_pct", ch[od[-1]])
    for a_ in ("great_britain_inc_unallocated", "scotland_inc_unallocated"):
        set_("q813", f, f"{a_}_pct_2015_{y1}", float(100 * (v[(a_, "consumption_total", y1)] / v[(a_, "consumption_total", 2015)] - 1)))
    ch15 = {a_: float(100 * (v[(a_, "consumption_total", y1)] / v[(a_, "consumption_total", 2015)] - 1)) for a_ in reg}
    set_("q813", f, f"top_cut_region_2015_{y1}", min(ch15, key=lambda a_: (ch15[a_], a_)))
    set_("q813", f, "england_pct", float(100 * (v[("england", "consumption_total", y1)] / v[("england", "consumption_total", y0)] - 1)))
    for a_ in (od[0], "england"):
        for yy in (y0, y1):
            set_("q813", f, f"{a_}_domestic_kwh_per_meter_{yy}", float(1000 * v[(a_, "consumption_domestic", yy)] / v[(a_, "meters_domestic", yy)]))
    A["q813"]["sentence"] = (f"The North East of England: its electricity use fell {-f['top_cut_pct']:.1f}% from {y0} to {y1}, the most of England's nine regions "
                             f"and Wales; London's fell least, {-f['least_cut_pct']:.1f}%. A North East home's meter took {f['north_east_domestic_kwh_per_meter_2024']:,.0f} kWh "
                             f"in {y1}, against {f['north_east_domestic_kwh_per_meter_2005']:,.0f} in {y0}.") if od[0] == "north_east" else "CHECK"

    # ---------------- q814
    T = "eia_aeo_industrial"
    ao = read(T, usecols=["ts_utc", "value", "node", "x_scenario"])
    ao = ao[ao.node.isin(MANUF) & ao.ts_utc.str[:4].isin(["2025", "2030", "2050"]) & ao.value.notna()].copy(); ao["y"] = ao.ts_utc.str[:4].astype(int)
    sm = ao.groupby(["x_scenario", "y"]).value.sum(); cnt = ao.groupby(["x_scenario", "y"]).node.nunique()
    cases = sorted(ao.x_scenario.unique()); gr = {c_: float(100 * (sm[(c_, 2030)] / sm[(c_, 2025)] - 1)) for c_ in cases}
    rows = [row(T, f"eia_aeo_2026:manufacturing_purchased_electricity:{c_}", "purchased_electricity_tbtu", f"{yy}-01-01T00:00:00Z", sm[(c_, yy)], c_, str(yy))
            for c_ in cases for yy in (2025, 2030, 2050)]
    f = answer("q814", "How much more electricity will American factories use by 2030 in EIA's 2026 outlook?", "", [], rows, [T],
               "In part: AEO2026 names no Reference case, so every case is given. Factories are the manufacturing industries: the purchased "
               "electricity series of each (18 series, trillion Btu; the bulk chemical hydrogen line and nonmanufacturing left out), 2030 against 2025.")
    set_("q814", f, "cases", len(cases)); set_("q814", f, "series", len(MANUF)); set_("q814", f, "series_all_held", bool((cnt == len(MANUF)).all()))
    lo = min(gr, key=lambda c_: (gr[c_], c_)); hi = max(gr, key=lambda c_: (gr[c_], c_))
    set_("q814", f, "low_case", lo); set_("q814", f, "low_pct", gr[lo]); set_("q814", f, "high_case", hi); set_("q814", f, "high_pct", gr[hi])
    set_("q814", f, "cb2026_2025_tbtu", float(sm[("cb2026", 2025)])); set_("q814", f, "cb2026_2030_tbtu", float(sm[("cb2026", 2030)])); set_("q814", f, "cb2026_pct", gr["cb2026"])
    set_("q814", f, "cb2026_2050_tbtu", float(sm[("cb2026", 2050)])); set_("q814", f, "higheldmd_pct", gr["higheldmd"])
    set_("q814", f, "cases_up", sum(1 for c_ in cases if gr[c_] > 0))
    A["q814"]["sentence"] = (f"Hardly any more: in EIA's 2026 outlook, factories' purchased electricity in 2030 runs from {f['low_pct']:.1f}% to "
                             f"+{f['high_pct']:.1f}% against 2025 across its {len(cases)} cases (no Reference case is named); it rises in only {f['cases_up']} of them.")

    # ================= QD. Plants and their year
    # ---------------- q815
    T = "eia860m_operating_generators"
    ge = read(T, usecols=["name", "state", "technology", "capacity_mw", "operating_year", "operating_month"])
    left = int((ge.operating_year.isna() | ge.capacity_mw.isna()).sum()); ge = ge[ge.operating_year.notna() & ge.capacity_mw.notna()].copy()
    ge["oy"] = ge.operating_year.astype(int); ge["om"] = ge.operating_month.fillna(0).astype(int)
    o = ge.sort_values(["oy", "om", "name"]).iloc[0]
    rows = [row(T, "eia860m:US", "generators_began_operating", f"{d_}-01-01T00:00:00Z", n_, "decade", f"{d_}s") for d_, n_ in (ge.oy // 10 * 10).value_counts().sort_index().items()]
    f = answer("q815", "What is the oldest generator still running in America, and how old is the typical one?", "", [], rows, [T],
               "EIA-860M's operating generators as of October 2026: the year and month each began operating; the typical one is the median "
               "year by generator and by nameplate MW.")
    set_("q815", f, "generators", int(len(ge))); set_("q815", f, "left_out", left)
    set_("q815", f, "oldest_year", int(o.oy)); set_("q815", f, "oldest_month", int(o.om)); set_("q815", f, "oldest_name", o["name"]); set_("q815", f, "oldest_state", o.state)
    set_("q815", f, "oldest_technology", o.technology); set_("q815", f, "oldest_mw", float(o.capacity_mw))
    set_("q815", f, "oldest_year_count", int((ge.oy == o.oy).sum())); set_("q815", f, "before_1920", int((ge.oy < 1920).sum()))
    set_("q815", f, "median_year", float(ge.oy.median()))
    s_ = ge.sort_values("oy", kind="mergesort"); cum = s_.capacity_mw.cumsum()
    set_("q815", f, "mw_median_year", int(s_.oy[cum >= s_.capacity_mw.sum() / 2].iloc[0]))
    set_("q815", f, "since_2015_pct_units", float(100 * (ge.oy >= 2015).mean())); set_("q815", f, "since_2015_pct_mw", float(100 * ge[ge.oy >= 2015].capacity_mw.sum() / ge.capacity_mw.sum()))
    A["q815"]["sentence"] = (f"The oldest generators EIA lists as running began in {f['oldest_year']}: {f['oldest_year_count']} of them, the first {o['name']} in "
                             f"{st(o.state)}, a {o.technology.lower()} unit of {f['oldest_mw']:.1f} MW. The typical generator began in {f['median_year']:.0f}; the "
                             f"typical MW, in {f['mw_median_year']}.")

    # ---------------- q816
    T = "eia_state_capacity_annual"
    sc2 = read(T, usecols=["entity", "ts_utc", "value"])
    pr = sc2.entity.str.split(":"); sc2 = sc2[(pr.str[2] == "TOT") & (pr.str[3] == "ALL") & sc2.value.notna()].copy()
    sc2["s"] = sc2.entity.str.split(":").str[1]; sc2["y"] = sc2.ts_utc.str[:4].astype(int)
    v = sc2.set_index(["s", "y"]).value; y1 = int(sc2.y.max()); y0 = y1 - 10
    sts = [s_ for s_ in sc2[sc2.y == y1].s if (s_, y0) in v.index and s_ != "US"]
    ch = {s_: float(v[(s_, y1)] - v[(s_, y0)]) for s_ in sts}
    t = max(ch, key=lambda s_: (ch[s_], s_)); b = min(ch, key=lambda s_: (ch[s_], s_))
    pc = {s_: float(100 * (v[(s_, y1)] / v[(s_, y0)] - 1)) for s_ in sts if v[(s_, y0)] >= 5000}; tp = max(pc, key=lambda s_: (pc[s_], s_))
    rows = [row(T, f"eia_state_capacity:{s_}:TOT:ALL", "net_summer_capacity_change_mw", f"{y1}-01-01T00:00:00Z", ch[s_], "change", st(s_))
            for s_ in sorted(ch, key=lambda s_: -ch[s_])[:10]]
    f = answer("q816", "Which state's generating capacity grew the most over the last ten years held?", "", [], rows, [T],
               "EIA's net summer capacity by state, all producers and all sources (TOT, ALL), MW: the newest year held against ten years before; "
               "the fastest growth in percent over the states with at least 5,000 MW in the first year.")
    set_("q816", f, "states_5gw_first_year", len(pc)); set_("q816", f, "first_year", y0); set_("q816", f, "last_year", y1); set_("q816", f, "states", len(sts))
    set_("q816", f, "top_state", t); set_("q816", f, "top_mw", ch[t]); set_("q816", f, "top_first_mw", float(v[(t, y0)])); set_("q816", f, "top_last_mw", float(v[(t, y1)]))
    set_("q816", f, "top_pct_state", tp); set_("q816", f, "top_pct", pc[tp]); set_("q816", f, "most_fall_state", b); set_("q816", f, "most_fall_mw", ch[b])
    us = float(v[("US", y1)] - v[("US", y0)]); set_("q816", f, "us_mw_change", us); set_("q816", f, "top_share_of_us_change_pct", 100 * ch[t] / us)
    set_("q816", f, "states_fell", sum(1 for s_ in sts if ch[s_] < 0))
    A["q816"]["sentence"] = (f"Texas: its capacity grew {ch[t] / 1e3:,.1f} GW from {y0} to {y1}, to {f['top_last_mw'] / 1e3:,.1f} GW, {f['top_share_of_us_change_pct']:.0f}% "
                             f"of the country's growth; {st(tp)} grew fastest in percent ({f['top_pct']:.0f}%), and {st(b)} lost the most "
                             f"({-f['most_fall_mw'] / 1e3:.1f} GW).") if t == "TX" else "CHECK"

    # ---------------- q817
    T = "eia_nuclear_outages_facility_daily"
    nu = chunks(T, ["variable", "ts_utc", "value"], lambda ch: ch[ch.variable.isin(["outage", "capacity"]) & ch.ts_utc.str[:4].isin(["2025", "2026"]) & ch.value.notna()])
    nu["d"] = nu.ts_utc.str[:10]
    o_ = nu[nu.variable == "outage"].groupby("d").value; c_ = nu[nu.variable == "capacity"].groupby("d").value.sum()
    os_ = o_.sum(); on = o_.size(); sh = (100 * os_ / c_)[c_ > 0]
    rows = [row(T, "eia_nuclear_outages:US", "outage_share_pct", f"{d_}T00:00:00Z", sh[d_], "day", d_) for d_ in sh.index if "2025-12-01" <= d_ <= "2026-01-31"]
    f = answer("q817", "On New Year's Day 2026, how much of the nuclear fleet's capacity was out, against the year's median day?", "", [], rows, [T],
               "EIA's daily nuclear outages by plant: the sum of the MW out over the sum of capacity, each day; New Year's Day 2026 against the "
               "median day of 2026 held (to 21 October) and of 2025.")
    set_("q817", f, "nyd_2026_pct", float(sh["2026-01-01"])); set_("q817", f, "nyd_2026_out_mw", float(os_["2026-01-01"])); set_("q817", f, "nyd_2026_cap_mw", float(c_["2026-01-01"]))
    set_("q817", f, "nyd_2026_plants", int(on["2026-01-01"]))
    for yy in ("2025", "2026"):
        x = sh[sh.index.str[:4] == yy]; set_("q817", f, f"days_{yy}", int(len(x))); set_("q817", f, f"median_pct_{yy}", float(x.median())); set_("q817", f, f"last_day_{yy}", max(x.index))
    set_("q817", f, "xmas_2025_pct", float(sh["2025-12-25"]))
    x = sh[sh.index.str[:4] == "2026"]; set_("q817", f, "nyd_rank_2026_from_low", sorted(x.index, key=lambda d_: (x[d_], d_)).index("2026-01-01") + 1)
    A["q817"]["sentence"] = (f"On New Year's Day 2026, {f['nyd_2026_pct']:.1f}% of America's nuclear capacity was out ({f['nyd_2026_out_mw']:,.0f} MW of "
                             f"{f['nyd_2026_cap_mw'] / 1e3:,.0f} GW), against {f['median_pct_2026']:.1f}% on the median day of 2026 to October and "
                             f"{f['median_pct_2025']:.1f}% in 2025; on Christmas Day 2025, {f['xmas_2025_pct']:.1f}%.")

    # ---------------- q818
    T = "caiso_outlook_demand"
    co = read(T, usecols=["ts_utc"]); ds = sorted(co.ts_utc.str[:10].unique())
    rows = [row(T, "caiso:ISO", "day_held", f"{d_}T00:00:00Z", 1, "day", d_) for d_ in ds]
    f = answer("q818", "At what hour did California's demand peak on the shortest day of 2025, against the longest day?", "", [], rows, [T],
               "Refused as asked: caiso_outlook_demand holds 56 days of 2018 to 2024, all from June to October; no day of 2025 and no shortest "
               "day. The figures are the days held.")
    set_("q818", f, "days", len(ds)); set_("q818", f, "first_day", ds[0]); set_("q818", f, "last_day", ds[-1]); set_("q818", f, "months", ",".join(sorted({d_[5:7] for d_ in ds})))
    A["q818"]["sentence"] = (f"Refused as asked: the table holds {len(ds)} days of CAISO's demand, {ds[0][:4]} to {ds[-1][:4]}, all from June to October; "
                             f"no day of 2025 and no shortest day.")

    # ---------------- q819
    T = "ercot_cdr_units"
    cd = read(T, usecols=["capacity_mw", "x_fuel", "x_winter_2026_2027"])
    w = cd[cd.x_winter_2026_2027.notna()].groupby("x_fuel").x_winter_2026_2027; ws = w.sum(); wn = w.size(); ins = cd[cd.capacity_mw.notna()].groupby("x_fuel").capacity_mw.sum()
    tot = float(ws.sum())
    rows = [row(T, f"ercot_cdr:{fu}", "winter_2026_2027_mw", "2026-12-01T00:00:00Z", ws[fu], "winter", fu) for fu in ws.sort_values(ascending=False).index]
    f = answer("q819", "In Texas's newest plan of capacity for the winter, how much comes from batteries, against gas?", "", [], rows, [T],
               "ERCOT's Capacity, Demand and Reserves report of December 2025 (the one held): each unit's capability counted for winter "
               "2026/27 (x_winter_2026_2027, MW), summed by ERCOT's fuel; installed capacity beside it.")
    set_("q819", f, "winter_total_mw", tot)
    for fu in ("STORAGE", "GAS"):
        set_("q819", f, f"{fu.lower()}_winter_mw", float(ws[fu])); set_("q819", f, f"{fu.lower()}_winter_share_pct", float(100 * ws[fu] / tot))
        set_("q819", f, f"{fu.lower()}_installed_mw", float(ins[fu])); set_("q819", f, f"{fu.lower()}_units", int(wn[fu]))
    # round Y41 (Y31's charts): installed and counted by fuel and ERCOT's status
    cs = read(T, usecols=["capacity_mw", "x_fuel", "status"] + [f"x_winter_{y}_{y + 1}" for y in range(2026, 2031)]); cs = cs[cs.x_fuel.isin(["STORAGE", "GAS"])]
    for fu in ("STORAGE", "GAS"):
        for y in range(2026, 2031):
            x_ = float(cs[cs.x_fuel == fu][f"x_winter_{y}_{y + 1}"].sum())
            set_("q819", f, f"{fu.lower()}_winter_{y}_{y + 1}_mw", x_)
            rows.append(row(T, f"ercot_cdr:{fu}", "winter_counted_mw", f"{y}-12-01T00:00:00Z", x_, "winter_by_season", f"{fu} {y}/{y + 1}"))
    wst = cs.groupby(["x_fuel", "status"]).x_winter_2026_2027.sum(); ist = cs.groupby(["x_fuel", "status"]).capacity_mw.sum()
    for fu in ("STORAGE", "GAS"):
        for stt in ("operating", "planned"):
            k_ = f"{fu.lower()}_{stt}"
            set_("q819", f, f"{k_}_installed_mw", float(ist[(fu, stt)])); set_("q819", f, f"{k_}_winter_mw", float(wst[(fu, stt)]))
            set_("q819", f, f"{k_}_counted_pct", float(100 * wst[(fu, stt)] / ist[(fu, stt)]))
            rows.append(row(T, f"ercot_cdr:{fu}:{stt}", "installed_mw", "2026-12-01T00:00:00Z", ist[(fu, stt)], "installed", f"{fu} {stt}"))
            rows.append(row(T, f"ercot_cdr:{fu}:{stt}", "winter_2026_2027_mw", "2026-12-01T00:00:00Z", wst[(fu, stt)], "winter_counted", f"{fu} {stt}"))
    set_("q819", f, "storage_counted_of_installed_pct", float(100 * ws["STORAGE"] / ins["STORAGE"])); set_("q819", f, "gas_counted_of_installed_pct", float(100 * ws["GAS"] / ins["GAS"]))
    A["q819"]["sentence"] = (f"ERCOT's December 2025 report counts {f['storage_winter_mw'] / 1e3:.1f} GW of batteries for winter 2026/27, {f['storage_winter_share_pct']:.0f}% "
                             f"of the {tot / 1e3:.0f} GW it counts, against {f['gas_winter_mw'] / 1e3:.1f} GW of gas, {f['gas_winter_share_pct']:.0f}%; it counts "
                             f"{f['storage_counted_of_installed_pct']:.0f}% of the batteries' installed MW and {f['gas_counted_of_installed_pct']:.0f}% of gas's.")

    # ---------------- q820
    T = "ercot_wind_solar_hsl_monthly"
    hs = read(T, usecols=["entity", "variable", "ts_utc", "value"]); hs = hs[(hs.entity == "ercot:system") & hs.value.notna()].copy(); hs["m"] = hs.ts_utc.str[:7]
    v = hs.set_index(["variable", "m"]).value; ms = sorted(hs.m.unique())
    rows = []
    f = answer("q820", "In which month of 2026 did Texas hold back the most wind and solar power it could have made?", "", [], rows, [T],
               "In part: the monthly table holds October and November 2026 only. ERCOT's wind and solar output below their high sustained limits "
               "(what the units could have made), MWh, and as a share of the limit, the whole system.")
    set_("q820", f, "months", ",".join(ms))
    for m in ms:
        for k in ("wind_below_hsl_mwh", "solar_below_hsl_mwh", "wind_below_hsl_share_pct", "solar_below_hsl_share_pct"):
            set_("q820", f, f"{k}_{m}", float(v[(k, m)]))
            rows.append(row(T, "ercot:system", k, f"{m}-01T00:00:00Z", v[(k, m)], k, m))
        set_("q820", f, f"both_below_mwh_{m}", float(v[("wind_below_hsl_mwh", m)] + v[("solar_below_hsl_mwh", m)]))
    t = max(ms, key=lambda m: (f[f"both_below_mwh_{m}"], m)); set_("q820", f, "top_month", t)
    A["q820"]["sentence"] = (f"In part (October and November 2026 held): October, {f['both_below_mwh_2026-10'] / 1e3:,.0f} thousand MWh of wind and solar below "
                             f"what the units could have made, against {f['both_below_mwh_2026-11'] / 1e3:,.0f} thousand in November; as a share, November's was "
                             f"higher (wind {f['wind_below_hsl_share_pct_2026-11']:.1f}%, solar {f['solar_below_hsl_share_pct_2026-11']:.1f}%).")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_aq.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAQ.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
