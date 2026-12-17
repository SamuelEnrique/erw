"""Chain 920, Part AK, route 1: answer the twenty questions of questions_ak.md (q681 to q700) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q681.csv to q700.csv,
their .py and .do files, and answersAK.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_ak.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(681, 701)]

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


def hl(h):
    return "midnight" if h == 0 else "noon" if h == 12 else f"{h % 12} {'am' if h < 12 else 'pm'}"


def mname(m):
    return f"{MONTH[int(m[5:7]) - 1]} {m[:4]}"


def main():
    import datetime
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def local(ts, tz):
        return pd.to_datetime(ts, utc=True).dt.tz_convert(tz)

    # ================= KA. Winter nights
    # ---------------- q681: the sub-region whose highest winter hour stood furthest above its December
    T5, T6 = "eia930_subba_demand_hourly_2025", "eia930_subba_demand_hourly_2026"
    d5 = read(T5, usecols=["entity", "variable", "ts_utc", "value"]); d5 = d5[(d5.ts_utc.str[:7] == "2025-12") & (d5.variable == "demand_mw")]
    d6 = read(T6, usecols=["entity", "variable", "ts_utc", "value", "node"]); d6 = d6[d6.ts_utc.str[:7].isin(["2026-01", "2026-02"]) & (d6.variable == "demand_mw")]
    dm = d5.groupby("entity").value.agg(["mean", "count"])
    pk = d6.sort_values("value", ascending=False).groupby("entity").head(1).set_index("entity")
    n6 = d6.groupby("entity").value.count()
    ok = [e for e in pk.index if e in dm.index and dm.loc[e, "count"] >= 0.9 * 744 and n6[e] >= 0.9 * 1416]
    rows = [row(T5, e, "demand_mw", "2025-12-01T00:00:00Z", float(dm.loc[e, "mean"]), f"dec_{e}", "December 2025 mean hour") for e in ok]
    rows += [row(T6, e, "demand_mw", pk.loc[e, "ts_utc"], float(pk.loc[e, "value"]), f"win_{e}", "highest hour of January and February 2026") for e in ok]
    f = answer("q681", "On the coldest night of last winter, which American city's use of electricity rose the most above its December average?", "",
               [["val", f"d_{e}", f"dec_{e}"] for e in ok] + [["val", f"w_{e}", f"win_{e}"] for e in ok], rows, [T5, T6],
               "Answered in part: the tables hold no temperature by city, so each of EIA-930's sub-regions (a utility's or an operator's zone, "
               "not a city) is taken at its own highest hour of January and February 2026, against its mean hour of December 2025. A "
               "sub-region is compared only when it holds at least 90% of the hours of both. Rows: each sub-region's December mean and its "
               "highest hour, computed from the tables (route 2 recounts each from them).")
    pct = {e: 100 * (f[f"w_{e}"] / f[f"d_{e}"] - 1) for e in ok}
    top = sorted(pct, key=pct.get, reverse=True)
    set_("q681", f, "subregions_compared", len(ok)); set_("q681", f, "subregions_left_out", len(set(pk.index) | set(dm.index)) - len(ok))
    for i, e in enumerate(top[:3]):
        set_("q681", f, f"top{i + 1}_entity", e); set_("q681", f, f"top{i + 1}_pct", pct[e])
        set_("q681", f, f"top{i + 1}_peak_mw", float(pk.loc[e, "value"])); set_("q681", f, f"top{i + 1}_peak_hour", pk.loc[e, "ts_utc"])
        set_("q681", f, f"top{i + 1}_dec_mean_mw", float(dm.loc[e, "mean"]))
    set_("q681", f, "top1_name", pk.loc[top[0], "node"]); set_("q681", f, "median_pct", float(pd.Series(pct).median()))
    A["q681"]["sentence"] = (f"Answered in part (no city's temperature is held): of {len(ok)} sub-regions, Valley Electric's small area on the "
                             f"California-Nevada line rose the most, its highest hour of January and February 2026 {f['top1_pct']:.0f}% above its "
                             f"December mean; the largest was Far West Texas, {f['top2_pct']:.0f}% above ({f['top2_peak_mw']:,.0f} MW against "
                             f"{f['top2_dec_mean_mw']:,.0f} MW), on the morning of 27 January 2026. The median sub-region rose {f['median_pct']:.0f}%.")
    assert top[0] == "eia930_subba:CISO:VEA" and top[1] == "eia930_subba:ERCO:WEST" and f["top2_peak_hour"][:10] == "2026-01-27"

    # ---------------- q682: each grid's coldest hour, last winter against the winter before
    T = "noaa_grid_weather_hourly"
    nw = read(T, usecols=["entity", "variable", "ts_utc", "value"]); nw = nw[nw.variable == "temperature_f"]
    nw = nw.assign(w=None)
    nw.loc[(nw.ts_utc >= "2025-12-01") & (nw.ts_utc < "2026-03-01"), "w"] = "w2526"
    nw.loc[(nw.ts_utc >= "2024-12-01") & (nw.ts_utc < "2025-03-01"), "w"] = "w2425"
    nw = nw[nw.w.notna()]
    mn = nw.sort_values(["value", "ts_utc"]).groupby(["entity", "w"]).head(1)
    cnt = nw.groupby(["entity", "w"]).value.count()
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"min_{r.entity[4:]}_{r.w}", r.ts_utc) for r in mn.itertuples()]
    f = answer("q682", "How cold was the coldest hour of last winter where each grid's weather is measured, against the winter before?", "",
               [["val", f"min_f_{r.entity[4:]}_{r.w}", f"min_{r.entity[4:]}_{r.w}"] for r in mn.itertuples()], rows, [T],
               "NOAA's hourly temperature at five airports a grid, weighted by their metropolitan areas' people (the ERW's grid weather table): "
               "December to February, 2025-26 against 2024-25, UTC months. A grid's hour is written only when all five stations hold it.")
    for r in mn.itertuples():
        set_("q682", f, f"min_hour_{r.entity[4:]}_{r.w}", r.ts_utc); set_("q682", f, f"hours_{r.entity[4:]}_{r.w}", int(cnt[(r.entity, r.w)]))
    grids = sorted(nw.entity.unique()); set_("q682", f, "grids", ",".join(grids))
    cg = min(grids, key=lambda e: f[f"min_f_{e[4:]}_w2526"]); set_("q682", f, "coldest_grid_w2526", cg)
    colder = [e[4:] for e in grids if f[f"min_f_{e[4:]}_w2526"] < f[f"min_f_{e[4:]}_w2425"]]
    A["q682"]["sentence"] = (f"Last winter's coldest hour was colder than the winter before's in {len(colder)} of the {len(grids)} grids: the Midwest's "
                             f"(MISO) fell to {f['min_f_miso_w2526']:.1f} F against {f['min_f_miso_w2425']:.1f} F, New England's to {f['min_f_isone_w2526']:.1f} F "
                             f"against {f['min_f_isone_w2425']:.1f} F and New York's to {f['min_f_nyiso_w2526']:.1f} F against {f['min_f_nyiso_w2425']:.1f} F; "
                             f"Texas's ({f['min_f_ercot_w2526']:.1f} F against {f['min_f_ercot_w2425']:.1f} F) and the central plains' "
                             f"({f['min_f_spp_w2526']:.1f} F against {f['min_f_spp_w2425']:.1f} F) were milder.")
    assert cg == "iso:miso" and sorted(colder) == ["caiso", "isone", "miso", "nyiso", "pjm"]

    # ---------------- q683: Texas's reserve prices in the coldest week of last winter
    ch = f["min_hour_ercot_w2526"]; chf = f["min_f_ercot_w2526"]
    cd = pd.Timestamp(ch).tz_convert("America/Chicago").date()
    wk = {str(cd + datetime.timedelta(days=i)) for i in range(-3, 4)}
    T = "ercot_as_prices"
    ap = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    ap = ap.assign(d=local(ap.ts_utc, "America/Chicago").dt.date.astype(str))
    ap = ap[(ap.d >= "2025-12-01") & (ap.d <= "2026-02-28")]
    sv = ["REGUP", "REGDN", "RRS", "NSPIN", "ECRS"]
    rows = []; spec = []
    for s in sv:
        x = ap[ap.entity == f"ercot:{s}"]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{s}_{'w' if r.d in wk else 'r'}", r.d) for r in x.itertuples()]
        spec += [["mean", f"{s}_week_mean", f"{s}_w"], ["mean", f"{s}_rest_mean", f"{s}_r"], ["ratio", f"{s}_ratio", f"{s}_week_mean", f"{s}_rest_mean"],
                 ["count", f"{s}_week_hours", f"{s}_w"]]
    f3 = answer("q683", "What did Texas's grid pay for reserve power in the coldest week of last winter, against an ordinary winter week?", "", spec, rows, [T, "noaa_grid_weather_hourly"],
                "ERCOT's day-ahead clearing prices for capacity, US dollars per MW held for an hour, each service's plain mean over the hours of "
                "the seven Central days around Texas's coldest hour of last winter (q682: 20.7 F, 6 am Central on 26 January 2026), against "
                "the other hours of 1 December 2025 to 28 February 2026. A mean is moved by a few dear hours.")
    set_("q683", f3, "coldest_hour", ch); set_("q683", f3, "coldest_f", chf); set_("q683", f3, "week_first_day", min(wk))
    A["q683"]["sentence"] = (f"In the week around last winter's coldest hour (23 to 29 January 2026), Texas's grid paid {f3['RRS_ratio']:.0f} times its "
                             f"ordinary winter price for responsive reserve (${f3['RRS_week_mean']:.2f} against ${f3['RRS_rest_mean']:.2f} a MW for each "
                             f"hour), {f3['ECRS_ratio']:.0f} times for contingency reserve and {f3['REGUP_ratio']:.0f} times for regulation up; the mean "
                             f"is moved by its dearest hours.")
    assert min(wk) == "2026-01-23"

    # ---------------- q684: Canada's sales to the US, winter against summer
    T = "statcan_electricity_trade_monthly"
    st = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    st = st[(st.entity == "statcan_trade:ca") & st.variable.isin(["deliveries_us", "receipts_us_purchased"])]
    st = st.assign(m=st.ts_utc.str[:7])
    rows = []; spec = []
    for v, ab in (("deliveries_us", "exp"), ("receipts_us_purchased", "imp")):
        x = st[st.variable == v]
        dec = x[(x.m >= "2016-01") & (x.m <= "2025-12")]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{ab}_w", r.m) for r in dec[dec.m.str[5:].isin(["12", "01", "02"])].itertuples()]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{ab}_s", r.m) for r in dec[dec.m.str[5:].isin(["06", "07", "08"])].itertuples()]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{ab}_w26", r.m) for r in x[x.m.isin(["2025-12", "2026-01", "2026-02"])].itertuples()]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{ab}_s25", r.m) for r in x[x.m.isin(["2025-06", "2025-07", "2025-08"])].itertuples()]
        spec += [["count", f"{ab}_winter_months", f"{ab}_w"], ["count", f"{ab}_summer_months", f"{ab}_s"], ["mean", f"{ab}_winter_mean", f"{ab}_w"],
                 ["mean", f"{ab}_summer_mean", f"{ab}_s"], ["ratio", f"{ab}_winter_over_summer", f"{ab}_winter_mean", f"{ab}_summer_mean"],
                 ["sum", f"{ab}_winter2526", f"{ab}_w26"], ["sum", f"{ab}_summer2025", f"{ab}_s25"]]
    # Round Y35 (kept, Y20): each winter held whole, named by the year of its January: deliveries, purchased receipts, the net.
    whole = []
    for y in range(2000, 2027):
        ks = [f"{y - 1}-12", f"{y}-01", f"{y}-02"]
        x = st[st.m.isin(ks)]
        if len(x) == 6:
            whole.append(y)
            for v, ab in (("deliveries_us", "exp"), ("receipts_us_purchased", "imp")):
                rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{ab}_w{y}", r.m) for r in x[x.variable == v].itertuples()]
                spec += [["sum", f"{ab}_w{y}", f"{ab}_w{y}"]]
            spec += [["diff", f"net_w{y}", f"exp_w{y}", f"imp_w{y}"]]
    f = answer("q684", "Does Canada sell the US more electricity in winter or in summer, and by how much?", "", spec, rows, [T],
               "Statistics Canada, table 25-10-0016-01: Canada's deliveries to the United States and its purchased receipts from it, MWh a month. "
               "Winter: December, January, February; summer: June, July, August; the mean month of 2016 to 2025, and the newest winter held.")
    set_("q684", f, "newest_month", st.m.max())
    set_("q684", f, "winters_held", len(whole)); set_("q684", f, "first_winter", whole[0])
    set_("q684", f, "least_net_winter", min(whole, key=lambda y: f[f"net_w{y}"]))
    A["q684"]["sentence"] = (f"In summer: from 2016 to 2025 Canada sold the US {f['exp_summer_mean'] / 1e6:.1f} TWh in a summer month against "
                             f"{f['exp_winter_mean'] / 1e6:.1f} TWh in a winter month ({100 * (1 - f['exp_winter_over_summer']):.0f}% less), and bought "
                             f"{100 * (f['imp_winter_over_summer'] - 1):.0f}% more from it in winter. Last winter broke the pattern: "
                             f"{f['exp_winter2526'] / 1e6:.1f} TWh sold from December to February against {f['exp_summer2025'] / 1e6:.1f} TWh in summer 2025.")

    # ---------------- q685: jet fuel before Christmas (refused as asked)
    T = "eia_refinery_weekly"
    rf = read(T, usecols=["entity", "variable", "ts_utc", "value", "node"])
    us = rf[(rf.entity == "eia_refinery:WCRRIUS2") & (rf.ts_utc.str[5:10] >= "12-01") & (rf.ts_utc.str[5:10] <= "12-24")]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "c" + r.ts_utc[:4], r.ts_utc[:10]) for r in us[us.ts_utc.str[:4].isin(["2024", "2025"])].itertuples()]
    f = answer("q685", "How much jet fuel did America's refineries make in the weeks before Christmas, against the same weeks a year earlier?", "",
               [["mean", "crude_in_dec_2024", "c2024"], ["mean", "crude_in_dec_2025", "c2025"], ["count", "weeks_dec_2024", "c2024"],
                ["count", "weeks_dec_2025", "c2025"], ["pct", "pct", "crude_in_dec_2025", "crude_in_dec_2024"]], rows, [T],
               "Refused as asked: EIA's weekly refinery table holds inputs, operable capacity and utilization (by PADD only), not what the "
               "refineries made. What is held instead: the U.S. refiners' net input of crude oil, thousand barrels a day, in the weeks ending "
               "1 to 24 December.")
    set_("q685", f, "variables_held", ",".join(sorted(rf.variable.unique()))); set_("q685", f, "us_series", us.node.iloc[0])
    A["q685"]["sentence"] = (f"Refused as asked: the table holds what refineries took in, not what they made. In the three weeks ending 1 to 24 December "
                             f"2025 they ran {f['crude_in_dec_2025'] / 1000:.1f} million barrels of crude a day, {f['pct']:.0f}% more than in the same weeks of 2024.")

    # ================= KB. Texas's batteries and wires
    # ---------------- q686: what Texas's batteries sold a day ahead (refused as asked: 2025 is not held)
    T = "ercot_dam_esr_awards"
    ea = read(T, usecols=["entity", "ts_utc", "x_energy_award_mw"])
    ea = ea.assign(d=local(ea.ts_utc, "America/Chicago").dt.date.astype(str))
    ea = ea.assign(m=ea.d.str[:7], a=pd.to_numeric(ea.x_energy_award_mw, errors="coerce"))
    days = ea.groupby("m").d.nunique()
    so = ea[ea.a > 0].groupby("m").a.sum(); bo = -ea[ea.a < 0].groupby("m").a.sum()
    rows = [row(T, "ercot:esr_fleet", "x_energy_award_mw", m + "-01T00:00:00Z", float(so.get(m, 0.0)), f"s{m}", m) for m in days.index]
    rows += [row(T, "ercot:esr_fleet", "x_energy_award_mw", m + "-01T00:00:00Z", float(bo.get(m, 0.0)), f"b{m}", m) for m in days.index]
    whole = [m for m in days.index if "2026-01" <= m <= "2026-08"]
    rows += [row(T, "ercot:esr_fleet", "x_energy_award_mw", m + "-01T00:00:00Z", float(so.get(m, 0.0)), "sw", m) for m in whole]
    spec = [["val", f"sold_mwh_{m}", f"s{m}"] for m in days.index] + [["val", f"bought_mwh_{m}", f"b{m}"] for m in days.index]
    spec += [["argmax", "top_sold_month", "sw"], ["sum", "sold_mwh_jan_aug_2026", "sw"]]
    f = answer("q686", "How much energy did Texas's batteries sell a day ahead in 2026, against 2025?", "", spec, rows, [T],
               "Refused as asked: ERCOT's 60-day disclosures of storage resources' day-ahead awards are held from 6 December 2025 to 2 September "
               "2026 only. What is held: each Central month's energy awards, sold (positive) and bought (negative), MWh. Rows: each month's sums, "
               "computed from the table's 2.1 million resource-hours (route 2 recounts them).")
    for m in days.index:
        set_("q686", f, f"days_{m}", int(days[m]))
    A["q686"]["sentence"] = (f"Refused as asked: the awards are held from 6 December 2025 only. Held: from January to August 2026 Texas's batteries sold "
                             f"{f['sold_mwh_jan_aug_2026'] / 1e6:.2f} TWh a day ahead, the most in August ({f['sold_mwh_2026-08'] / 1e3:,.0f} GWh, against "
                             f"{f['sold_mwh_2026-01'] / 1e3:,.0f} GWh in January); in each month they also bought energy back to charge.")
    assert f["top_sold_month"] == "2026-08"

    # ---------------- q687: the batteries' offer prices, winter against summer
    T = "ercot_storage_dam_offers_monthly"
    of = read(T, usecols=["entity", "variable", "ts_utc", "value"]); of = of.assign(m=of.ts_utc.str[:7])
    rows = []; spec = []
    for sea, ms in (("winter", ("2025-12", "2026-01", "2026-02")), ("summer", ("2026-06", "2026-07", "2026-08"))):
        x = of[of.m.isin(ms)]
        vs = ["energy_offer_mwh", "energy_sold_mwh", "days_held"] + [f"energy_offer_mwh_{st}" for st in ("le_0", "le_25", "le_50", "le_100", "le_250", "le_1000")]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{sea}_{r.variable}", r.m) for r in x[x.variable.isin(vs)].itertuples()]
        spec += [["sum", f"offer_mwh_{sea}", f"{sea}_energy_offer_mwh"], ["sum", f"sold_mwh_{sea}", f"{sea}_energy_sold_mwh"], ["sum", f"days_{sea}", f"{sea}_days_held"]]
        for st in ("le_0", "le_25", "le_50", "le_100", "le_250", "le_1000"):
            spec += [["sum", f"o_{st}_{sea}", f"{sea}_energy_offer_mwh_{st}"], ["ratio", f"share_{st}_{sea}", f"o_{st}_{sea}", f"offer_mwh_{sea}"]]
    f = answer("q687", "At what price do Texas's batteries offer their power a day ahead in winter, against summer?", "", spec, rows, [T],
               "The ERW's monthly table of ERCOT storage resources' day-ahead offers (from the 60-day disclosures): the energy offered for sale, "
               "MWh, and the part of it offered at or under each price ($ a MWh). Winter: 6 December 2025 to 28 February 2026; summer: June to "
               "August 2026. An offer is counted at any price, the market's cap included.")
    A["q687"]["sentence"] = (f"At high prices, in both seasons: only {100 * f['share_le_100_winter']:.0f}% of the energy Texas's batteries offered a day ahead "
                             f"last winter was offered at $100 a MWh or less ({100 * f['share_le_100_summer']:.0f}% in summer), and "
                             f"{100 * (1 - f['share_le_1000_winter']):.0f}% at more than $1,000 ({100 * (1 - f['share_le_1000_summer']):.0f}% in summer): "
                             f"most of their energy waits for a scarce hour.")

    # ---------------- q688: a Texas battery's best month of 2026
    T = "battery_stack_monthly"
    bs = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    bs = bs[(bs.entity == "ercot:HB_HUBAVG") & (bs.ts_utc.str[:4] == "2026")]; bs = bs.assign(m=bs.ts_utc.str[:7])
    ms = sorted(bs.m.unique())
    rows = []; spec = []
    for st in ("dayahead", "foresight"):
        tv = bs[bs.variable == f"{st}_2h_revenue_total_usd_per_mw"]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{st}_t", r.m) for r in tv.itertuples()]
        spec += [["argmax", f"{st}_top_month", f"{st}_t"], ["max", f"{st}_top_usd_per_mw", f"{st}_t"], ["sum", f"{st}_year_usd_per_mw", f"{st}_t"]]
    # Round Y35 (kept, Y21): January to October of each year held, day-ahead schedule, total, and the months held.
    ba = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    ba = ba[(ba.entity == "ercot:HB_HUBAVG") & (ba.variable == "dayahead_2h_revenue_total_usd_per_mw") & ba.ts_utc.str[5:7].between("01", "10")]
    jy = sorted(ba.ts_utc.str[:4].unique())
    for y in jy:
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"jo{y}", r.ts_utc[:7]) for r in ba[ba.ts_utc.str[:4] == y].itertuples()]
        spec += [["sum", f"dayahead_janoct_{y}", f"jo{y}"], ["count", f"dayahead_janoct_months_{y}", f"jo{y}"]]
    f = answer("q688", "In which month of 2026 did a Texas battery earn the most, and from what?", "", spec, rows, [T],
               "The ERW's battery revenue stack: a 2-hour battery at ERCOT's hub average, per MW of power, energy and ancillary services "
               "co-optimized; dayahead is the day-ahead schedule, foresight the upper bound with perfect foresight. Not what any battery earned.")
    for st in ("dayahead", "foresight"):
        top = f[f"{st}_top_month"]
        x = bs[bs.m == top].set_index("variable").value
        for part in ("energy", "ancillary", "regup", "regdn", "rrs", "ecrs", "nspin", "nonspin"):
            k = f"{st}_2h_revenue_{part}_usd_per_mw"
            if k in x.index:
                set_("q688", f, f"{st}_top_{part}", float(x[k]))
    set_("q688", f, "months_2026", len(ms)); set_("q688", f, "last_month", ms[-1])
    set_("q688", f, "last_month_days_held", float(bs[(bs.m == ms[-1]) & (bs.variable == "dayahead_2h_days_held")].value.iloc[0]))
    wy = [y for y in jy if f[f"dayahead_janoct_months_{y}"] == 10]
    set_("q688", f, "janoct_years", len(wy)); set_("q688", f, "janoct_least_year", min(wy, key=lambda y: f[f"dayahead_janoct_{y}"]))
    set_("q688", f, "janoct_most_year", max(wy, key=lambda y: f[f"dayahead_janoct_{y}"]))
    A["q688"]["sentence"] = (f"January: a 2-hour battery at ERCOT's hub average, run on the day-ahead schedule, would have earned ${f['dayahead_top_usd_per_mw']:,.0f} "
                             f"a MW in January 2026, {100 * f['dayahead_top_usd_per_mw'] / f['dayahead_year_usd_per_mw']:.0f}% of its January to October; "
                             f"${f['dayahead_top_ancillary']:,.0f} of it from reserves and ${f['dayahead_top_energy']:,.0f} from energy.")
    assert f["dayahead_top_month"] == "2026-01" and ms[-1] == "2026-10"

    # ---------------- q689: the line bound the most hours in 2026
    T = "constraints_binding_monthly"
    cb = read(T, usecols=["entity", "variable", "ts_utc", "value", "market", "x_constraint"])
    cb = cb[(cb.variable == "hours_bound") & (cb.ts_utc.str[:4] == "2026")]
    rows = []; spec = []
    for mk in sorted(cb.market.unique()):
        x = cb[cb.market == mk]
        pe = x.groupby("entity").value.sum(); pc = x.groupby("x_constraint").value.sum()
        te, tc = pe.idxmax(), pc.idxmax()
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{mk}_pair", r.ts_utc[:7]) for r in x[x.entity == te].itertuples()]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{mk}_con", r.ts_utc[:7]) for r in x[x.x_constraint == tc].itertuples()]
        spec += [["sum", f"{mk}_top_pair_hours", f"{mk}_pair"], ["sum", f"{mk}_top_constraint_hours", f"{mk}_con"]]
    f = answer("q689", "Which single power line held back the most power in 2026, counted in hours?", "", spec, rows, [T],
               "Answered for the two grids the table holds (CAISO and SPP, day-ahead): hours bound in 2026 by constraint and contingency (the "
               "table's entity), and by constraint alone (summed over its contingencies, so an hour can count twice). A constraint is a line, a "
               "transformer or a group of them. December 2026 is part of a month. Texas's grid is not in the table.")
    for mk in sorted(cb.market.unique()):
        x = cb[cb.market == mk]
        set_("q689", f, f"{mk}_top_pair", x.groupby("entity").value.sum().idxmax()); set_("q689", f, f"{mk}_top_constraint", x.groupby("x_constraint").value.sum().idxmax())
        set_("q689", f, f"{mk}_months", x.ts_utc.str[:7].nunique()); set_("q689", f, f"{mk}_last_month", x.ts_utc.str[:7].max())
    A["q689"]["sentence"] = (f"Answered for California's and the central plains' grids: in SPP the constraint SOONER_SONR_SONR_PHSHFT_PS (a phase "
                             f"shifter) bound {f['spp_dam_top_pair_hours']:,.0f} hours of the day-ahead market in 2026, and in California the export "
                             f"limit 7690-CONTRL-INYOKN_EXP_NG {f['caiso_dam_top_pair_hours']:,.0f} hours, most of the hours of the year to December.")

    # ---------------- q690: are the batteries where power is cheap?
    T = "ercot_storage_node_basis"
    nb = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    pv = nb[nb.variable.isin(["mean_node", "mean_hub"])].pivot(index="entity", columns="variable", values="value").dropna()
    dd = pv.mean_node - pv.mean_hub
    rows = [row(T, e, "mean_node_less_mean_hub", "2026-09-28T00:00:00Z", float(v), "d", e) for e, v in dd.items()]
    rows += [row(T, e, "mean_node_less_mean_hub", "2026-09-28T00:00:00Z", float(v), "neg" if v < 0 else "pos" if v > 0 else "zero", e) for e, v in dd.items()]
    f = answer("q690", "Are Texas's batteries built where power is cheaper than at the hub, or dearer?", "",
               [["count", "points", "d"], ["count", "below_hub", "neg"], ["count", "above_hub", "pos"], ["mean", "mean_diff", "d"], ["min", "min_diff", "d"],
                ["max", "max_diff", "d"]], rows, [T],
               "The ERW's storage basis table: each storage resource's settlement point, its mean real-time price against the hub average's over "
               "the same 15-minute intervals, 28 September to 15 December 2026 (the days of node prices held). Rows: each point's difference, "
               "mean_node less mean_hub, computed from the table.")
    set_("q690", f, "median_diff", float(dd.median()))
    A["q690"]["sentence"] = (f"Dearer, mostly: of {f['points']} storage settlement points, {f['above_hub']} averaged above the hub this autumn and "
                             f"{f['below_hub']} below it; the median point was ${f['median_diff']:.2f} a MWh dearer, from 28 September to 15 December 2026.")

    # ---------------- q691: Texas's day-ahead purchases (refused as asked: 2025 is not held)
    T = "ercot_dam_cleared_energy"
    dc = read(T, usecols=["entity", "variable", "ts_utc", "value"]); dc = dc.assign(d=local(dc.ts_utc, "America/Chicago").dt.date.astype(str))
    nn = dc.groupby("d").value.count(); wd = set(nn[nn == 24].index)
    rows = []; spec = []
    for mo in ("10", "11"):
        x = dc[dc.d.isin(wd) & (dc.d.str[:7] == f"2026-{mo}")]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"m{mo}", r.d) for r in x.itertuples()]
        spec += [["sum", f"s{mo}", f"m{mo}"]]
    f = answer("q691", "How much more power did Texas buy a day ahead in 2026 than in 2025?", "", spec, rows, [T],
               "Refused as asked: ERCOT lists only the last 31 days of its day-ahead purchases, and the ERW has kept them from 23 September 2026. "
               "What is held: the mean whole Central day of October and of November 2026, MWh.")
    for mo in ("10", "11"):
        n = len({d for d in wd if d[:7] == f"2026-{mo}"})
        set_("q691", f, f"days_2026_{int(mo)}", n); set_("q691", f, f"mean_day_mwh_2026_{int(mo)}", f[f"s{mo}"] / n)
    set_("q691", f, "first_hour", dc.ts_utc.min())
    A["q691"]["sentence"] = (f"Refused as asked: the purchases are held from 23 September 2026 only. Held: on a whole day of October 2026 Texas's grid bought "
                             f"{f['mean_day_mwh_2026_10'] / 1e3:,.0f} GWh a day ahead, and in November {f['mean_day_mwh_2026_11'] / 1e3:,.0f} GWh.")

    # ---------------- q692: the central plains' reserves
    T = "spp_as_quantities"
    sq = read(T, usecols=["entity", "variable", "ts_utc", "value"]); sq = sq[sq.entity == "spp:SPP"]
    t = local(sq.ts_utc, "America/Chicago"); sq = sq.assign(y=t.dt.year, md=t.dt.strftime("%m-%d"))
    sq = sq[sq.y.isin([2025, 2026]) & (sq.md <= "10-04")]
    agg = sq.groupby(["variable", "y"]).value.sum()
    ps = sorted({v[16:] for v, y in agg.index})
    rows = [row(T, "spp:SPP", v, f"{y}-01-01T00:00:00Z", float(x), f"{v[16:]}_{y}", f"{y}, 1 January to 4 October") for (v, y), x in agg.items()]
    rows += [row(T, "spp:SPP", v, f"{y}-01-01T00:00:00Z", float(x), f"all_{y}", f"{y}") for (v, y), x in agg.items()]
    spec = [["val", f"{p}_{y}", f"{p}_{y}"] for p in ps for y in (2025, 2026)] + [["sum", "total_2025", "all_2025"], ["sum", "total_2026", "all_2026"],
                                                                               ["pct", "total_pct", "total_2026", "total_2025"]]
    f = answer("q692", "How much reserve power did the central plains' grid buy in 2026, against 2025?", "", spec, rows, [T],
               "SPP's day-ahead market, the operating reserves cleared, MW for each hour, summed over the Central days of 1 January to 4 October "
               "(the newest day held) of each year, SPP's own region only (SWPW, in the files from 1 April 2026, apart). Rows: each product's sums.")
    set_("q692", f, "products", ",".join(ps))
    A["q692"]["sentence"] = (f"{f['total_pct']:.0f}% more: from 1 January to 4 October 2026 SPP cleared {f['total_2026'] / 1e6:.1f} million MW-hours of "
                             f"reserves a day ahead against {f['total_2025'] / 1e6:.1f} million in the same days of 2025, most of the rise in its uncertainty "
                             f"reserve ({f['uncup_2026'] / 1e6:.2f} million against {f['uncup_2025'] / 1e6:.2f} million).")

    # ================= KC. The country's grids
    # ---------------- q693: CO2 by grid, 2026 against 2025 (answered in part: tons, not per unit of power)
    T = "eia930_more_emissions"
    em = read(T, usecols=["entity", "variable", "ts_utc", "value", "ba"]); em = em[(em.variable == "co2_emissions_generated") & em.ts_utc.str[:4].isin(["2025", "2026"])]
    em = em.assign(y=em.ts_utc.str[:4], md=em.ts_utc.str[5:10])
    last = em[em.y == "2026"].md.max(); n = (datetime.date(2026, int(last[:2]), int(last[3:])) - datetime.date(2026, 1, 1)).days + 1
    want = {(datetime.date(2026, 1, 1) + datetime.timedelta(days=i)).strftime("%m-%d") for i in range(n)}
    reg = em.groupby("entity").ba.first().str.startswith("r_")
    dsum = em.groupby(["entity", "y", "md"]).value.sum()
    rows = []; spec = []; comp = []
    for e in sorted(reg.index):
        a6 = set(dsum.loc[e, "2026"].index) & want if (e, "2026") in dsum.index.droplevel(2) else set()
        a5 = set(dsum.loc[e, "2025"].index) if (e, "2025") in dsum.index.droplevel(2) else set()
        both = a6 & a5
        if len(both) >= 0.95 * n:
            comp.append(e)
            for y in ("2025", "2026"):
                rows.append(row(T, e, "co2_emissions_generated", f"{y}-01-01T00:00:00Z", float(dsum.loc[e, y].loc[sorted(both)].sum()), f"t_{e}_{y}", f"{y}, {len(both)} days"))
            spec += [["val", f"t_{e}_2025", f"t_{e}_2025"], ["val", f"t_{e}_2026", f"t_{e}_2026"], ["pct", f"pct_{e}", f"t_{e}_2026", f"t_{e}_2025"]]
    f = answer("q693", "Which American grid cut the CO2 of each unit of its power the most in 2026?", "", spec, rows, [T],
               "Answered in part: EIA-930's estimated CO2 generated (metric tons) is held, not the power each area made beside it, so the change is in "
               "tons, not per unit of power. EIA's 13 regions and 17 authorities, the calendar days both years hold from 1 January to 12 December "
               "(a day is written only with all 24 hours), 2026 against 2025; an area is compared only when it holds at least 95% of those days.")
    for e in comp:
        a6 = set(dsum.loc[e, "2026"].index) & want; a5 = set(dsum.loc[e, "2025"].index)
        set_("q693", f, f"days_{e}", len(a6 & a5))
    pc = {e: f[f"pct_{e}"] for e in comp}; rg = [e for e in comp if reg[e]]
    for k, v in (("last_day_2026", "2026-" + last), ("days_in_span", n), ("areas", len(reg)), ("areas_compared", len(comp)),
                 ("regions", ",".join(sorted(e for e in reg.index if reg[e]))), ("top_cut_region", min(rg, key=pc.get)), ("top_rise_region", max(rg, key=pc.get)),
                 ("top_cut_any", min(pc, key=pc.get)), ("top_rise_any", max(pc, key=pc.get)), ("regions_down", sum(1 for e in rg if pc[e] < 0)), ("regions_n", len(rg))):
        set_("q693", f, k, v)
    A["q693"]["sentence"] = (f"Answered in part (CO2 in tons, not per unit of power): California's power plants put out {-pc['eia930:CAL']:.0f}% less CO2 "
                             f"from 1 January to 12 December 2026 than in the same days of 2025, the most of EIA's {len(rg)} regions; the Northwest's "
                             f"fell {-pc['eia930:NW']:.0f}%, and the Carolinas' rose {pc['eia930:CAR']:.0f}%, the most. {f['regions_down']} of the "
                             f"{len(rg)} regions put out less.")
    assert f["top_cut_region"] == "eia930:CAL" and f["top_rise_region"] == "eia930:CAR"

    # ---------------- q694: the balancing areas' generation
    T = "eia_annual_generation_ba"
    ag = read(T, usecols=["entity", "variable", "ts_utc", "value"]); ag = ag[ag.variable == "net_generation_mwh"]; ag = ag.assign(y=ag.ts_utc.str[:4])
    g25 = ag[(ag.y == "2025") & (ag.entity != "eia923:none")].set_index("entity").value
    g24 = ag[ag.y == "2024"].set_index("entity").value
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "g25" if r.entity != "eia923:none" else "none25", r.entity) for r in ag[ag.y == "2025"].itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "all25", r.entity) for r in ag[ag.y == "2025"].itertuples()]
    f = answer("q694", "Which balancing area made the most electricity in the newest year held, and which grew the most?", "",
               [["argmax", "top_2025", "g25"], ["max", "top_2025_mwh", "g25"], ["count", "authorities_2025", "g25"], ["sum", "none_2025_mwh", "none25"],
                ["sum", "us_2025_mwh", "all25"]], rows, [T],
               "Form EIA-923's annual plant files summed by balancing authority (plants with no code apart), 2023 to 2025: 2025 is the newest year. "
               "Growth from 2024 in MWh, and in percent for authorities of at least 10 TWh in 2024.")
    gr = {e: float(g25[e] - g24[e]) for e in g25.index if e in g24.index}
    gp = {e: 100 * (float(g25[e]) / float(g24[e]) - 1) for e in gr if g24[e] >= 1e7}
    set_("q694", f, "top_growth_mwh", max(gr, key=gr.get)); set_("q694", f, "top_growth_mwh_value", max(gr.values()))
    set_("q694", f, "top_growth_pct", max(gp, key=gp.get)); set_("q694", f, "top_growth_pct_value", max(gp.values()))
    A["q694"]["sentence"] = (f"PJM's area made the most in 2025, {f['top_2025_mwh'] / 1e6:,.0f} TWh, a fifth of the country's; Texas's grid (ERCOT) grew "
                             f"the most, by {f['top_growth_mwh_value'] / 1e6:.1f} TWh over 2024, and Arizona Public Service's area the fastest of those over "
                             f"10 TWh, {f['top_growth_pct_value']:.0f}%.")
    assert f["top_2025"] == "eia923:PJM" and f["top_growth_mwh"] == "eia923:ERCO" and f["top_growth_pct"] == "eia923:AZPS"

    # ---------------- q695: California's alert days (answered in part)
    T = "caiso_dam_alert_day_hub_prices"; T2 = "caiso_grid_emergencies"
    ge = read(T2, usecols=["event_date"]); nd = set(ge.event_date.astype(str))
    hp = read(T, usecols=["entity", "variable", "ts_utc", "value"]); hp = hp[hp.entity == "caiso:TH_SP15_GEN-APND"]
    hp = hp.assign(d=local(hp.ts_utc, "America/Los_Angeles").dt.date.astype(str))
    dmn = hp.groupby("d").value.agg(["mean", "count"]); dmn = dmn[dmn["count"] >= 23]
    rows = [row(T, "caiso:TH_SP15_GEN-APND", "lmp_dam_day_mean", d + "T00:00:00Z", float(v), "a" if d in nd else "o", d) for d, v in dmn["mean"].items()]
    f = answer("q695", "On California's alert days, how much did power cost a day ahead, against the days before them?", "",
               [["count", "alert_days", "a"], ["count", "other_days", "o"], ["mean", "alert_mean", "a"], ["mean", "other_mean", "o"], ["ratio", "ratio", "alert_mean", "other_mean"]],
               rows, [T, T2],
               "Answered in part: the table holds CAISO's day-ahead price at SP15 on the days of CAISO's notices from July 2023 to August 2025 and on "
               "the Flex Alert scorecard's comparison days, not the days before each notice. A notice day: any notice in CAISO's Grid Emergencies "
               "History that Pacific day. Rows: each day's mean price, computed from the table's hours.")
    set_("q695", f, "days_short", int(hp.d.nunique() - len(dmn))); set_("q695", f, "first_day", hp.d.min()); set_("q695", f, "last_day", hp.d.max())
    A["q695"]["sentence"] = (f"Answered in part: on the {f['alert_days']} notice days the table holds from July 2023 to August 2025, power cost "
                             f"${f['alert_mean']:.2f} a MWh a day ahead in Southern California, against ${f['other_mean']:.2f} on its {f['other_days']} "
                             f"comparison days: no dearer.")

    # ---------------- q696: Texas's darkest, calmest hour (refused as asked: last winter is not held)
    T = "ercot_wind_solar_hsl_hourly"
    hs = read(T, usecols=["entity", "variable", "ts_utc", "value"]); hs = hs[hs.entity == "ercot:system"]
    w = hs[hs.variable == "wind_hsl_mw"].set_index("ts_utc").value; s = hs[hs.variable == "solar_hsl_mw"].set_index("ts_utc").value
    both = (w + s).dropna(); lo = both.idxmin()
    rows = [row(T, "ercot:system", "wind_plus_solar_hsl_mw", k, float(v), "b", k) for k, v in both.items()]
    rows += [row(T, "ercot:system", "wind_hsl_mw", lo, float(w[lo]), "wlo", lo), row(T, "ercot:system", "solar_hsl_mw", lo, float(s[lo]), "slo", lo)]
    f = answer("q696", "In the darkest, calmest hour of last winter, how much wind and solar power could Texas's grid count on?", "",
               [["count", "hours_both", "b"], ["argmin", "min_hour", "b"], ["min", "min_mw", "b"], ["mean", "mean_mw", "b"], ["val", "min_wind_mw", "wlo"],
                ["val", "min_solar_mw", "slo"]], rows, [T],
               "Refused as asked: ERCOT lists seven days of these postings and the ERW has kept them from 28 September 2026, so last winter is not "
               "held. What is held: the hour of least wind and solar High Sustained Limit together, system-wide, of the hours that hold both.")
    set_("q696", f, "first_hour", both.index.min()); set_("q696", f, "last_hour", both.index.max())
    A["q696"]["sentence"] = (f"Refused as asked: the table starts on 28 September 2026. Held: this autumn's darkest, calmest hour came at 7 am Central on "
                             f"31 October 2026, when Texas's wind and solar could sustain {f['min_mw']:,.0f} MW together, against {f['mean_mw']:,.0f} MW in "
                             f"the mean hour since 28 September.")
    assert lo == "2026-10-31T12:00:00Z"

    # ================= KD. Far from home
    # ---------------- q697: the province that sells the US the most
    T = "cer_electricity_trade"
    ce = read(T, usecols=["entity", "variable", "ts_utc", "value"]); ce = ce[(ce.ts_utc.str[:4] == "2025") & (ce.variable == "exports")]
    pr = ce[ce.entity.str.count(":") == 2]; pr = pr.assign(p=pr.entity.str.split(":").str[1]); cm = ce[ce.entity == "cer_trade:CA"]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"p_{r.p}", r.entity) for r in pr.itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "pall", r.entity) for r in pr.itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "ca", r.ts_utc[:7]) for r in cm.itertuples()]
    ps = sorted(pr.p.unique())
    f = answer("q697", "Which Canadian province sells the most electricity to the US?", "",
               [["sum", f"mwh_{p}", f"p_{p}"] for p in ps] + [["sum", "provinces_sum_mwh", "pall"], ["sum", "canada_monthly_2025_mwh", "ca"], ["count", "canada_months_2025", "ca"]],
               rows, [T],
               "The Canada Energy Regulator's electricity trade summary: each province's exports to each state in 2025 (the newest whole year), "
               "MWh, summed by province; Canada's monthly exports to the U.S. of 2025 beside them.")
    top = max(ps, key=lambda p: f[f"mwh_{p}"])
    set_("q697", f, "top_province", top); set_("q697", f, "top_mwh", f[f"mwh_{top}"]); set_("q697", f, "top_share", f[f"mwh_{top}"] / f["provinces_sum_mwh"])
    A["q697"]["sentence"] = (f"Ontario: it sold the US {f['top_mwh'] / 1e6:.1f} TWh in 2025, {100 * f['top_share']:.0f}% of Canada's {f['provinces_sum_mwh'] / 1e6:.1f} TWh, "
                             f"ahead of British Columbia ({f['mwh_BC'] / 1e6:.1f} TWh) and Quebec ({f['mwh_QC'] / 1e6:.1f} TWh).")
    assert sorted(ps, key=lambda p: -f[f"mwh_{p}"])[:3] == ["ON", "BC", "QC"]

    # ---------------- q698: Brazil's plants switched on in 2026
    T = "aneel_siga_plants"
    an = read(T, usecols=["entity_id", "status", "status_date", "capacity_mw", "x_generation_type"]); op = an[an.status == "operating"]
    und = int(op.status_date.isna().sum() + (op.status_date.astype(str) == "").sum())
    op = op[op.status_date.notna() & (op.status_date.astype(str) != "")]; op = op.assign(y=op.status_date.astype(str).str[:4])
    rows = []
    for y in ("2025", "2026"):
        x = op[op.y == y]
        rows += [row(T, r.entity_id, "capacity_mw", r.status_date, r.capacity_mw, f"all_{y}", r.x_generation_type) for r in x.itertuples()]
        rows += [row(T, r.entity_id, "capacity_mw", r.status_date, r.capacity_mw, f"sol_{y}", r.x_generation_type) for r in x[x.x_generation_type == "UFV"].itertuples()]
    f = answer("q698", "How many power plants did Brazil switch on in 2026, and how many of them were solar?", "",
               [["count", f"n_all_{y}", f"all_{y}"] for y in ("2025", "2026")] + [["sum", f"mw_all_{y}", f"all_{y}"] for y in ("2025", "2026")]
               + [["count", f"n_solar_{y}", f"sol_{y}"] for y in ("2025", "2026")] + [["sum", f"mw_solar_{y}", f"sol_{y}"] for y in ("2025", "2026")], rows, [T],
               "ANEEL's SIGA list of 1 October 2026: plants in operation by their date of entry into operation, so 2026 runs to the end of "
               "September; solar is ANEEL's UFV. Plants in operation with no date are not counted. Small plants on ANEEL's register are in it.")
    set_("q698", f, "operating_undated", und)
    A["q698"]["sentence"] = (f"{f['n_all_2026']} plants with {f['mw_all_2026'] / 1e3:.1f} GW from January to September 2026, {f['n_solar_2026']} of them solar "
                             f"with {f['mw_solar_2026'] / 1e3:.1f} GW, against {f['n_all_2025']} plants and {f['mw_all_2025'] / 1e3:.1f} GW in all of 2025 "
                             f"({f['n_solar_2025']} solar); {und} plants in operation carry no date.")

    # ---------------- q699: the UK's imports
    T = "desnz_uk_electricity_quarterly"
    dz = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_fuel", "x_provisional"])
    dz = dz[(dz.variable == "supplied") & dz.entity.str.startswith("desnz_et51:all_generating_companies:") & dz.x_fuel.isin(["Net imports", "Total all generating companies"])]; dz = dz.assign(q=dz.ts_utc.str[:7])
    q = dz[dz.x_fuel == "Net imports"].q.max(); q0 = f"{int(q[:4]) - 1}{q[4:]}"
    x = dz[dz.q.isin([q, q0])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, ("ni" if r.x_fuel == "Net imports" else "tot") + ("1" if r.q == q else "0"), r.q) for r in x.itertuples()]
    f = answer("q699", "How much electricity did the UK bring in from abroad in the newest quarter held, against a year earlier?", "",
               [["val", "net_imports", "ni1"], ["val", "net_imports_year_before", "ni0"], ["pct", "pct", "net_imports", "net_imports_year_before"],
                ["val", "total_supplied", "tot1"]], rows, [T],
               "DESNZ Energy Trends table 5.1, electricity supplied: net imports, and the total of all generating companies, the newest quarter "
               "held (April to June 2026, provisional) against the same quarter of 2025.")
    set_("q699", f, "quarter", q); set_("q699", f, "provisional", x[(x.q == q) & (x.x_fuel == "Net imports")].x_provisional.iloc[0])
    A["q699"]["sentence"] = (f"{f['net_imports'] / 1e6:.1f} TWh from April to June 2026, {f['pct']:.0f}% more than a year earlier "
                             f"({f['net_imports_year_before'] / 1e6:.1f} TWh), set against {f['total_supplied'] / 1e6:.1f} TWh supplied by the UK's own "
                             f"generators; the quarter's figures are provisional.")
    assert q == "2026-04"

    # ---------------- q700: Luxembourg's solar
    T = "statec_lu_power_capacity_annual"
    lu = read(T, usecols=["entity", "variable", "ts_utc", "value"]); lu = lu.assign(y=lu.ts_utc.str[:4])
    x = lu[((lu.entity == "statec_cap:lu:ssl03") & lu.y.isin(["2014", "2024"])) | ((lu.entity == "statec_cap:lu:l01") & (lu.y == "2024") & (lu.variable == "net_maximum_power"))]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.entity[14:]}_{r.variable}_{r.y}", r.y) for r in x.itertuples()]
    f = answer("q700", "How much solar capacity does Luxembourg have, against ten years ago?", "",
               [["val", "solar_mw_2014", "ssl03_net_maximum_power_2014"], ["val", "solar_mw_2024", "ssl03_net_maximum_power_2024"],
                ["val", "solar_stations_2014", "ssl03_power_stations_2014"], ["val", "solar_stations_2024", "ssl03_power_stations_2024"],
                ["val", "total_mw_2024", "l01_net_maximum_power_2024"]], rows, [T],
               "STATEC, LUSTAT DF_A4201: the net maximum power (MWe) and the number of Luxembourg's solar power stations, 2024 the newest year.")
    set_("q700", f, "newest_year", lu.y.max())
    A["q700"]["sentence"] = (f"{f['solar_mw_2024']:.0f} MW in 2024, five times the {f['solar_mw_2014']:.0f} MW of 2014, on {f['solar_stations_2024']:,.0f} "
                             f"stations against {f['solar_stations_2014']:,.0f}; a quarter of all the country's {f['total_mw_2024']:,.0f} MW.")
    assert lu.y.max() == "2024"
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_ak.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAK.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
