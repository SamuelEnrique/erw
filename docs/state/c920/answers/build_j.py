"""Chain 920, Part J, route 1: answer the twenty questions of questions_j.md (q141 to q160) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q141.csv to q160.csv,
their .py and .do files, and answersJ.json beside this file. Reads warehouse/output read-only; every table read
has the verdict public in docs/licenses.md ("Public now").
Usage: python build_j.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(141, 161)]
ET = "America/New_York"
STATES = ['AK', 'AL', 'AR', 'AZ', 'CA', 'CO', 'CT', 'DC', 'DE', 'FL', 'GA', 'HI', 'IA', 'ID', 'IL', 'IN', 'KS', 'KY', 'LA', 'MA', 'MD', 'ME', 'MI', 'MN', 'MO', 'MS',
          'MT', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA', 'VT', 'WA', 'WI', 'WV', 'WY']


def row(table, entity, variable, ts, value, role, label=""):
    return {"table": table, "entity": entity, "variable": variable, "ts_utc": ts, "value": float(value), "role": role, "label": str(label)}


def main():
    # ================= AA. What the country keeps in store
    # ---------------- q141 to q143: weekly stocks (SPR, crude excluding SPR, distillate)
    T = "eia_petroleum_stocks_weekly"
    st = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    st["d"] = pd.to_datetime(st.ts_utc.str[:10])

    spr = st[st.entity == "eia:WCSSTUS1"].sort_values("d")
    last = spr.iloc[-1]
    e20 = spr[spr.d <= "2020-12-31"].iloc[-1]
    rows = [row(T, last.entity, "stocks", last.ts_utc, last.value, "now", last.ts_utc[:10]),
            row(T, e20.entity, "stocks", e20.ts_utc, e20.value, "end20", e20.ts_utc[:10])]
    rows += [row(T, r.entity, "stocks", r.ts_utc, r.value, "all", r.ts_utc[:10]) for r in spr.itertuples()]
    rows += [row(T, r.entity, "stocks", r.ts_utc, r.value, "since21", r.ts_utc[:10]) for r in spr.itertuples() if r.ts_utc >= "2021-01-01"]
    spec = [["val", "now", "now"], ["val", "end20", "end20"], ["pct", "pct20", "now", "end20"], ["max", "peak", "all"], ["argmax", "peak_week", "all"],
            ["share", "now_of_peak", "now", "peak"], ["min", "low", "since21"], ["argmin", "low_week", "since21"], ["pct", "since_low", "now", "low"]]
    f = answer("q141", "How much oil is in the country's emergency reserve now, against five years ago and against its fullest?", "", spec, rows, [T],
               f"EIA Weekly Petroleum Status Report, US crude oil in the Strategic Petroleum Reserve, thousand barrels at the end of each week, {spr.ts_utc.iloc[0][:10]} to {last.ts_utc[:10]}. "
               "A stock, not a flow: what is drawn and what is bought back both move it.")
    lower = spr[(spr.value <= last.value) & (spr.ts_utc < last.ts_utc)]
    lw = lower.ts_utc.max()[:10] if len(lower) else ""
    A["q141"]["figures"].update({"last_as_low_week": lw})
    tail_ = (f"It last held this little in the week of {lw}." if lw else f"It has not held less in any week since the first held, {spr.ts_utc.iloc[0][:10]}.") if f["now"] <= f["low"] else \
            (f"Its low since 2021 was {f['low'] / 1000:,.0f} million (week of {f['low_week']}).")
    A["q141"]["sentence"] = (f"In the week to {last.ts_utc[:10]} the reserve held {f['now'] / 1000:,.0f} million barrels, {f['pct20']:+.0f}% on the end of 2020 ({f['end20'] / 1000:,.0f} million) "
                             f"and {f['now_of_peak']:.0f}% of its fullest ({f['peak'] / 1000:,.0f} million, week of {f['peak_week']}). " + tail_)

    def five_years(ent, qid, question, what):
        s = st[st.entity == ent].sort_values("d")
        L = s.iloc[-1]
        rows_ = [row(T, L.entity, "stocks", L.ts_utc, L.value, "now", L.ts_utc[:10])]
        got = []
        for k in range(1, 6):
            tgt = L.d - pd.Timedelta(days=364 * k)
            near = s.iloc[(s.d - tgt).abs().argsort()[:1]].iloc[0]
            assert abs((near.d - tgt).days) <= 3, (ent, k)
            rows_.append(row(T, near.entity, "stocks", near.ts_utc, near.value, "five", near.ts_utc[:10]))
            if k == 1:
                rows_.append(row(T, near.entity, "stocks", near.ts_utc, near.value, "y1", near.ts_utc[:10]))
            got.append(near.ts_utc[:10])
        sp_ = [["val", "now", "now"], ["mean", "avg5", "five"], ["pct", "pct5", "now", "avg5"], ["min", "min5", "five"], ["max", "max5", "five"],
               ["val", "y1", "y1"], ["pct", "pct1", "now", "y1"]]
        ff = answer(qid, question, "", sp_, rows_, [T],
                    f"EIA Weekly Petroleum Status Report, US {what}, thousand barrels at the end of the week; the week to {L.ts_utc[:10]} against the same week of each of the five years before "
                    f"({', '.join(got)}: the week 364 days back each time). A stock, not a measure of use.")
        return ff, L.ts_utc[:10]

    f, wk = five_years("eia:WCESTUS1", "q142", "Is there more or less crude oil in the country's tanks than usual for December?", "crude oil stocks excluding the Strategic Petroleum Reserve")
    word = "More" if f["pct5"] > 0 else "Less"
    A["q142"]["sentence"] = (f"{word}: in the week to {wk} commercial tanks held {f['now'] / 1000:,.0f} million barrels of crude, {f['pct5']:+.1f}% on the same week's average of the five years before "
                             f"({f['avg5'] / 1000:,.0f} million; from {f['min5'] / 1000:,.0f} to {f['max5'] / 1000:,.0f}) and {f['pct1']:+.1f}% on a year before.")
    f, wk = five_years("eia:WDISTUS1", "q143", "Going into this winter, does the country hold more or less diesel and heating oil than usual?", "distillate fuel oil stocks (diesel and heating oil)")
    word = "More" if f["pct5"] > 0 else "Less"
    A["q143"]["sentence"] = (f"{word}: in the week to {wk} the US held {f['now'] / 1000:,.0f} million barrels of distillate (diesel and heating oil), {f['pct5']:+.1f}% on the same week's average of the five years before "
                             f"({f['avg5'] / 1000:,.0f} million; from {f['min5'] / 1000:,.0f} to {f['max5'] / 1000:,.0f}) and {f['pct1']:+.1f}% on a year before.")

    # ---------------- q144: refinery utilization, December weeks against summer weeks
    T = "eia_petroleum_supply_weekly"
    su = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    ut = su[su.entity == "eia:WPULEUS3"].sort_values("ts_utc")
    rows = []; spec = []
    yrs = list(range(2011, 2026))
    for y in yrs:
        for r in ut.itertuples():
            if r.ts_utc[:7] == f"{y}-12":
                rows.append(row(T, r.entity, "utilization", r.ts_utc, r.value, f"d{y}", r.ts_utc[:10]))
                rows.append(row(T, r.entity, "utilization", r.ts_utc, r.value, "dall", r.ts_utc[:10]))
            elif r.ts_utc[:4] == str(y) and r.ts_utc[5:7] in ("06", "07", "08"):
                rows.append(row(T, r.entity, "utilization", r.ts_utc, r.value, f"s{y}", r.ts_utc[:10]))
                rows.append(row(T, r.entity, "utilization", r.ts_utc, r.value, "sall", r.ts_utc[:10]))
        spec += [["mean", f"d{y}", f"d{y}"], ["mean", f"s{y}", f"s{y}"]]
    s26 = ut[(ut.ts_utc >= "2026-06-01") & (ut.ts_utc < "2026-09-01")]
    rows += [row(T, r.entity, "utilization", r.ts_utc, r.value, "s2026", r.ts_utc[:10]) for r in s26.itertuples()]
    L = ut.iloc[-1]
    rows.append(row(T, L.entity, "utilization", L.ts_utc, L.value, "now", L.ts_utc[:10]))
    spec += [["mean", "dall", "dall"], ["mean", "sall", "sall"], ["diff", "gap", "dall", "sall"], ["mean", "s2026", "s2026"], ["val", "now", "now"]]
    f = answer("q144", "Are the refineries running harder in December than in summer?", "", spec, rows, [T],
               f"EIA Weekly Petroleum Status Report, percent utilization of US refinery operable capacity, weekly; the weeks dated in December against those dated June to August, {yrs[0]} to {yrs[-1]}, and 2026's summer and latest week ({L.ts_utc[:10]}). "
               "Maintenance and storms move single years. Percent of capacity, not barrels.")
    hi = [y for y in yrs if f[f"d{y}"] > f[f"s{y}"]]
    A["q144"]["figures"].update({"years_dec_higher": len(hi), "years": len(yrs)}); A["q144"]["order"] = hi
    lead = "No, a little less hard" if f["gap"] < 0 else "Yes, a little harder"
    A["q144"]["sentence"] = (f"{lead}: from {yrs[0]} to {yrs[-1]} US refineries ran at {f['dall']:.1f}% of capacity in the December weeks against {f['sall']:.1f}% in summer ({f['gap']:+.1f} points); "
                             f"December was the higher in {len(hi)} of the {len(yrs)} years. In summer 2026 they ran at {f['s2026']:.1f}%, and {f['now']:.1f}% in the week to {L.ts_utc[:10]}.")

    # ---------------- q145: fuel ethanol production
    T = "eia_oxygenate_production_monthly"
    ox = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    et = ox[ox.entity == "eia_oxygenate_production:M_EPOOXE_YOP_NUS_2"].sort_values("ts_utc")
    lm = et.ts_utc.max(); m_last = int(lm[5:7])
    rows = []; spec = []
    eyrs = list(range(2011, 2027))
    for y in eyrs:
        for r in et.itertuples():
            if r.ts_utc[:4] == str(y) and int(r.ts_utc[5:7]) <= m_last:
                rows.append(row(T, r.entity, "oxygenate_plant_production_per_day", r.ts_utc, r.value, f"e{y}", r.ts_utc[:7]))
        spec += [["mean", f"e{y}", f"e{y}"]]
    spec += [["pct", "pct25", "e2026", "e2025"]]
    f = answer("q145", "Did the country make more ethanol for gasoline this year than last?", "", spec, rows, [T],
               f"EIA, US oxygenate plant production of fuel ethanol, thousand barrels a day, the mean of January to {MON[m_last - 1]} of each year from {eyrs[0]}; {lm[:7]} is the latest month held.")
    best = max(eyrs, key=lambda y: f[f"e{y}"])
    A["q145"]["figures"].update({"best_year": best}); A["q145"]["order"] = sorted(eyrs, key=lambda y: -f[f"e{y}"])
    word = "More" if f["pct25"] > 0 else "Less"
    A["q145"]["sentence"] = (f"{word}: from January to {MON[m_last - 1]} 2026 US plants made {f['e2026']:,.0f} thousand barrels of fuel ethanol a day, {f['pct25']:+.1f}% on the same months of 2025 ({f['e2025']:,.0f}). "
                             + (f"The most for those months of any year from {eyrs[0]}." if best == 2026 else f"The most for those months of any year from {eyrs[0]} was {best} ({f[f'e{best}']:,.0f})."))

    # ================= AB. The pump and the plane
    # ---------------- q146: jet fuel and diesel, Gulf Coast spot
    T = "eia_product_spot_prices"
    ps = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    K = {"eia:EER_EPJK_PF4_RGC_DPG": "jet", "eia:EER_EPD2DXL0_PF4_RGC_DPG": "dsl"}
    ps = ps[ps.entity.isin(K)]
    last = ps[ps.ts_utc >= "2026-01-01"].ts_utc.max(); md = last[5:10]
    rows = [row(T, r.entity, "spot_price", r.ts_utc, r.value, f"{K[r.entity]}{r.ts_utc[2:4]}", r.ts_utc[:10])
            for r in ps.itertuples() if r.ts_utc[:4] in ("2025", "2026") and r.ts_utc[5:10] <= md]
    spec = []
    for c in ("jet", "dsl"):
        spec += [["mean", f"{c}26", f"{c}26"], ["mean", f"{c}25", f"{c}25"], ["pct", f"{c}_pct", f"{c}26", f"{c}25"]]
    spec += [["max", "jet_max", "jet26"], ["argmax", "jet_max_day", "jet26"]]
    f = answer("q146", "Did jet fuel cost more this year than last?", "", spec, rows, [T],
               f"EIA daily spot prices, US Gulf Coast kerosene-type jet fuel and ultra-low-sulfur diesel, dollars a gallon, trading days of 1 January to {last[:10]} in 2026 and the same span of 2025. "
               "Wholesale prices at the coast, not what an airline pays under contract, and not a fare.")
    word = "More" if f["jet_pct"] > 0 else "Less"
    A["q146"]["sentence"] = (f"{word}: from January to {last[:10]} jet fuel on the Gulf Coast averaged ${f['jet26']:.2f} a gallon wholesale, {f['jet_pct']:+.1f}% on the same days of 2025 (${f['jet25']:.2f}); "
                             f"diesel {f['dsl_pct']:+.1f}% (${f['dsl26']:.2f}). Jet fuel's dearest day was {f['jet_max_day']} (${f['jet_max']:.2f}).")

    # ---------------- q147: refused
    refuse("q147", "Did Americans buy more gasoline in Thanksgiving week than in an ordinary week?",
           "Refused: no table of the warehouse holds weekly gasoline sold (EIA's weekly product supplied). eia_petroleum_supply_weekly holds weekly stocks, trade, production, refinery inputs and utilization; "
           "gasoline used is held by month only (eia_product_supplied_monthly), which cannot single out a week.",
           ["eia_petroleum_supply_weekly", "eia_product_supplied_monthly"])

    # ================= AC. How much we use, and when
    # ---------------- q148: the quietest day of 2026, and the quietest hour of the span held hourly
    T = "eia930_daily_demand"
    dd = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    dd = dd[(dd.entity == "eia930:US48") & (dd.variable == "demand_mwh") & (dd.ts_utc >= "2026-01-01")].sort_values("ts_utc")
    dlast = dd.ts_utc.max()
    dd = dd[dd.ts_utc < dlast]
    rows = [row(T, r.entity, f"demand_mwh / {B.hours_in_eastern_day(r.ts_utc[:10])} hours of the Eastern day (MW)", r.ts_utc, r.value / B.hours_in_eastern_day(r.ts_utc[:10]), "d26", r.ts_utc[:10]) for r in dd.itertuples()]
    T2 = "eia930_all_demand"
    hd = read(T2, usecols=["entity", "variable", "ts_utc", "value"])
    hd = hd[(hd.entity == "eia930:US48") & (hd.variable == "demand_mw")].sort_values("ts_utc")
    loc = pd.to_datetime(hd.ts_utc).dt.tz_convert(ET)
    rows += [row(T2, r.entity, "demand_mw", r.ts_utc, r.value, "h", f"{r.ts_utc[:13]} UTC ({l_.strftime('%Y-%m-%d %H:00')} Eastern)") for r, l_ in zip(hd.itertuples(), loc)]
    spec = [["min", "dmin", "d26"], ["argmin", "dmin_day", "d26"], ["max", "dmax", "d26"], ["argmax", "dmax_day", "d26"], ["ratio", "dratio", "dmax", "dmin"], ["count", "days", "d26"],
            ["min", "hmin", "h"], ["argmin", "hmin_at", "h"], ["max", "hmax", "h"], ["argmax", "hmax_at", "h"], ["ratio", "hratio", "hmax", "hmin"], ["count", "hours", "h"]]
    f = answer("q148", "What was the quietest hour of 2026 on the grid of the lower 48, and how little did it use?", "", spec, rows, [T, T2],
               f"EIA-930, demand of the lower 48 (EIA's US48): each Eastern day's MWh, 1 January to {dd.ts_utc.max()[:10]}, divided by the day's hours (23 on 8 March, 25 on 1 November, when the clocks change), so an average MW; and hourly MW from {hd.ts_utc.min()[:13]} to {hd.ts_utc.max()[:13]} UTC, "
               "the only span the warehouse holds the US48 hour by hour in 2026 (eia930_all_demand). The quietest hour of the whole year is not held: the regional hourly table lacks demand for five regions in 2026.")
    A["q148"]["sentence"] = (f"Of the days of 2026 to {dd.ts_utc.max()[:10]}, the lower 48 used least on {f['dmin_day']}, {f['dmin'] / 1000:,.0f} GW on average over the day, and most on {f['dmax_day']}, {f['dmax'] / 1000:,.0f} GW, "
                             f"{f['dratio']:.2f} times as much. Hour by hour, held only from {hd.ts_utc.min()[:10]}: the quietest hour was {f['hmin_at']}, {f['hmin'] / 1000:,.0f} GW; the busiest {f['hmax_at']}, {f['hmax'] / 1000:,.0f} GW.")

    # ---------------- q149, q151: retail sales, ten years and Virginia's businesses
    T = "eia_retail_sales_monthly"
    rs = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    rs = rs[rs.variable == "retail_sales"]
    lm = rs[rs.entity == "eia:retail_sales:US:ALL"].ts_utc.max(); m_last = int(lm[5:7])

    def span(ent, y):
        return rs[(rs.entity == ent) & (rs.ts_utc >= f"{y}-01-01") & (rs.ts_utc < f"{y}-{m_last + 1:02d}-01")] if m_last < 12 else rs[(rs.entity == ent) & (rs.ts_utc.str[:4] == str(y))]

    rows = []
    for y in (2016, 2025, 2026):
        rows += [row(T, r.entity, "retail_sales", r.ts_utc, r.value, f"u{y}", r.ts_utc[:7]) for r in span("eia:retail_sales:US:ALL", y).itertuples()]
        for sct in ("RES", "COM", "IND"):
            if y in (2016, 2026):
                rows += [row(T, r.entity, "retail_sales", r.ts_utc, r.value, f"{sct.lower()}{y}", r.ts_utc[:7]) for r in span(f"eia:retail_sales:US:{sct}", y).itertuples()]
    spec = [["sum", "u2016", "u2016"], ["sum", "u2025", "u2025"], ["sum", "u2026", "u2026"], ["pct", "pct16", "u2026", "u2016"], ["pct", "pct25", "u2026", "u2025"]]
    for sct in ("res", "com", "ind"):
        spec += [["sum", f"{sct}2016", f"{sct}2016"], ["sum", f"{sct}2026", f"{sct}2026"], ["pct", f"{sct}_pct", f"{sct}2026", f"{sct}2016"]]
    f = answer("q149", "Does the country use more electricity than ten years ago?", "", spec, rows, [T],
               f"EIA-861M, US retail sales of electricity, MWh (shown as billion kWh), January to {MON[m_last - 1]} of 2016, 2025 and 2026, all sectors and by sector. "
               "What utilities sell to customers: power a home or a business makes and uses itself (rooftop solar) is not in it.")
    A["q149"]["sentence"] = (f"Yes: from January to {MON[m_last - 1]} 2026 Americans bought {f['u2026'] / 1e6:,.0f} billion kWh of electricity, {f['pct16']:+.1f}% on the same months of 2016 ({f['u2016'] / 1e6:,.0f}) "
                             f"and {f['pct25']:+.1f}% on 2025. Against 2016, businesses bought {f['com_pct']:+.1f}%, homes {f['res_pct']:+.1f}%, industry {f['ind_pct']:+.1f}%.")

    rows = []
    for y in (2025, 2026):
        for ent, k in (("eia:retail_sales:VA:COM", "va"), ("eia:retail_sales:US:COM", "us"), ("eia:retail_sales:VA:RES", "vr"), ("eia:retail_sales:VA:ALL", "vall")):
            rows += [row(T, r.entity, "retail_sales", r.ts_utc, r.value, f"{k}{y}", r.ts_utc[:7]) for r in span(ent, y).itertuples()]
    spec = []
    for k in ("va", "us", "vr", "vall"):
        spec += [["sum", f"{k}26", f"{k}2026"], ["sum", f"{k}25", f"{k}2025"], ["pct", f"{k}_pct", f"{k}26", f"{k}25"]]
    spec += [["share", "va_share_us", "va26", "us26"], ["share", "com_share_va", "va26", "vall26"], ["diff", "va_add", "va26", "va25"], ["diff", "us_add", "us26", "us25"], ["share", "va_of_us_add", "va_add", "us_add"]]
    f = answer("q151", "Did Virginia's businesses (data centers among them) buy more electricity this year than last, against the country's?", "", spec, rows, [T],
               f"EIA-861M, commercial retail sales of electricity (EIA counts most data centers as commercial customers), Virginia and the US, MWh, January to {MON[m_last - 1]} of 2025 and 2026. "
               "The table does not single out data centers; a large one may buy as an industrial customer or from a supplier EIA counts elsewhere.")
    A["q151"]["sentence"] = (f"From January to {MON[m_last - 1]} 2026 Virginia's commercial customers bought {f['va26'] / 1e6:,.1f} billion kWh, {f['va_pct']:+.1f}% on 2025, against {f['us_pct']:+.1f}% for the US's. "
                             f"Virginia made {f['va_share_us']:.1f}% of the country's commercial sales and {f['va_of_us_add']:.0f}% of their growth; businesses bought {f['com_share_va']:.0f}% of Virginia's electricity "
                             f"(homes {f['vr_pct']:+.1f}%).")

    # ---------------- q150: the household price in winter and in summer
    T = "eia_retail_electricity_prices"
    rp = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    rp = rp[(rp.entity == "eia:retail_price:US:RES") & (rp.ts_utc.str[:4].isin(["2024", "2025"]))].sort_values("ts_utc")
    rows = []
    for r in rp.itertuples():
        y, m = r.ts_utc[:4], int(r.ts_utc[5:7])
        if y == "2025":
            rows.append(row(T, r.entity, "retail_price / 10 (USD/MWh to cents/kWh)", r.ts_utc, r.value / 10, "m25", r.ts_utc[:7]))
            if m in (6, 7, 8):
                rows.append(row(T, r.entity, "retail_price / 10 (USD/MWh to cents/kWh)", r.ts_utc, r.value / 10, "sum25", r.ts_utc[:7]))
            if m in (1, 2, 12):
                rows.append(row(T, r.entity, "retail_price / 10 (USD/MWh to cents/kWh)", r.ts_utc, r.value / 10, "win25", r.ts_utc[:7]))
        if y == "2024" and m in (6, 7, 8):
            rows.append(row(T, r.entity, "retail_price / 10 (USD/MWh to cents/kWh)", r.ts_utc, r.value / 10, "sum24", r.ts_utc[:7]))
        if y == "2024" and m in (1, 2, 12):
            rows.append(row(T, r.entity, "retail_price / 10 (USD/MWh to cents/kWh)", r.ts_utc, r.value / 10, "win24", r.ts_utc[:7]))
    spec = [["mean", "win25", "win25"], ["mean", "sum25", "sum25"], ["pct", "pct25", "sum25", "win25"], ["mean", "win24", "win24"], ["mean", "sum24", "sum24"], ["pct", "pct24", "sum24", "win24"],
            ["max", "mmax", "m25"], ["argmax", "mmax_m", "m25"], ["min", "mmin", "m25"], ["argmin", "mmin_m", "m25"]]
    f = answer("q150", "Does a household pay more for each kilowatt-hour in winter or in summer?", "", spec, rows, [T],
               "EIA-861M, US average residential retail price, cents a kWh (held in dollars a MWh), each month of 2024 and 2025; winter: January, February and December of the same year; summer: June to August; "
               "a plain mean of the months' prices. A month's price is its revenue over its sales, so fixed charges spread over fewer kWh raise it in mild months.")
    word = "In summer" if f["pct25"] > 0 else "In winter"
    A["q150"]["sentence"] = (f"{word}, a little: in 2025 a household paid {f['sum25']:.2f} cents a kWh in June to August against {f['win25']:.2f} in January, February and December ({f['pct25']:+.1f}%); "
                             f"in 2024 {f['sum24']:.2f} against {f['win24']:.2f} ({f['pct24']:+.1f}%). The dearest month of 2025 was {MON[int(f['mmax_m'][5:7]) - 1]} ({f['mmax']:.2f}), the cheapest {MON[int(f['mmin_m'][5:7]) - 1]} ({f['mmin']:.2f}).")

    # ================= AD. The plants
    # ---------------- q152: coal production, energy content, monthly
    T = "eia_primary_energy_monthly"
    pe = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    cl = pe[pe.entity == "eia:CLPRBUS"].sort_values("ts_utc")
    lm = cl.ts_utc.max(); m_last = int(lm[5:7])
    rows = []; spec = []
    cyrs = list(range(int(cl.ts_utc.min()[:4]), 2027))
    for r in cl.itertuples():
        if int(r.ts_utc[5:7]) <= m_last:
            rows.append(row(T, r.entity, "production", r.ts_utc, r.value, f"c{r.ts_utc[:4]}", r.ts_utc[:7]))
    for y in cyrs:
        spec += [["sum", f"c{y}", f"c{y}"]]
    spec += [["pct", "pct25", "c2026", "c2025"], ["pct", "pct08", "c2026", "c2008"]]
    f = answer("q152", "Did the country mine more coal this year than last, and against its peak?", "", spec, rows, [T],
               f"EIA Monthly Energy Review, US coal production, trillion Btu (energy content, not tons), January to {MON[m_last - 1]} of each year from {cyrs[0]}; {lm[:7]} is the latest month held.")
    best = max(cyrs, key=lambda y: f[f"c{y}"])
    rk = 1 + sum(1 for y in cyrs if f[f"c{y}"] < f["c2026"])
    low_y = min(cyrs, key=lambda y: f[f"c{y}"])
    A["q152"]["figures"].update({"best_year": best, "rank_from_low": rk, "years": len(cyrs), "low_year": low_y})
    word = "More" if f["pct25"] > 0 else "Less"
    A["q152"]["sentence"] = (f"{word} than last year, far less than at its peak: from January to {MON[m_last - 1]} 2026 US mines produced {f['c2026']:,.0f} trillion Btu of coal, {f['pct25']:+.1f}% on 2025 "
                             f"and {f['pct08']:+.0f}% on 2008. The most for those months was in {best} ({f[f'c{best}']:,.0f}); of the {len(cyrs)} years from {cyrs[0]}, 2026 ranks {rk} from the lowest" + (f", above only {low_y} ({f[f'c{low_y}']:,.0f})." if rk == 2 else "."))

    # ---------------- q153: geothermal by state, 2025
    T = "eia_state_generation_monthly"
    sg = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    sg = sg[sg.ts_utc.str[:4] == "2025"]
    sg["st"] = sg.entity.str.split(":").str[2]; sg["src"] = sg.entity.str.split(":").str[3]
    geo = sg[sg.src == "GEO"].groupby("st").value.sum()
    gst = [s_ for s_ in geo.index if s_ in STATES and geo[s_] > 0]
    rows = []
    for r in sg[(sg.src.isin(["GEO", "ALL"])) & (sg.st.isin(gst + ["US"]))].itertuples():
        rows.append(row(T, r.entity, "net_generation", r.ts_utc, r.value, f"{r.st}_{'g' if r.src == 'GEO' else 'a'}", r.ts_utc[:7]))
    spec = []
    for s_ in gst + ["US"]:
        spec += [["sum", f"{s_}_g", f"{s_}_g"], ["sum", f"{s_}_a", f"{s_}_a"], ["share", f"{s_}_sh", f"{s_}_g", f"{s_}_a"]]
    for s_ in gst:
        spec += [["share", f"{s_}_of_us", f"{s_}_g", "US_g"]]
    f = answer("q153", "Which states make electricity from the heat of the earth, and how much?", "", spec, rows, [T],
               "EIA-923, net generation by state, all sectors, 2025, geothermal against all sources, MWh; only states with geothermal generation reported in 2025. A month EIA withholds for a state has no row.")
    od = sorted(gst, key=lambda s_: -f[f"{s_}_g"]); A["q153"]["order"] = od
    A["q153"]["figures"].update({"states": len(gst)})
    A["q153"]["sentence"] = (f"{len(gst)} states: in 2025 geothermal plants made {f['US_g'] / 1e6:.1f} million MWh, {f['US_sh']:.1f}% of US electricity. "
                             f"{od[0]} made {f[f'{od[0]}_of_us']:.0f}% of it ({f[f'{od[0]}_sh']:.1f}% of {od[0]}'s power), {od[1]} {f[f'{od[1]}_of_us']:.0f}% ({f[f'{od[1]}_sh']:.1f}% of its power); "
                             f"then {', '.join(od[2:])}.")

    # ---------------- q154 to q156: EIA-860M operating generators
    T = "eia860m_operating_generators"
    og = read(T, usecols=["entity_id", "plant_id", "state", "name", "technology", "nameplate_mw", "operating_year", "operating_month", "energy_capacity_mwh", "vintage"])
    vint = og.vintage.iloc[0]
    rows = []; spec = []
    top = {}
    for y in (2026, 2025):
        g_ = og[og.operating_year == y].groupby("plant_id").agg(mw=("nameplate_mw", "sum"), name=("name", "first"), st=("state", "first")).sort_values("mw", ascending=False)
        top[y] = list(g_.index[:3] if y == 2026 else g_.index[:1])
        for k, pid in enumerate(top[y]):
            u = og[(og.operating_year == y) & (og.plant_id == pid)]
            rows += [row(T, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, f"p{y}_{k}", f"{r.name}; {r.state}; {r.technology}; {int(r.operating_year)}-{int(r.operating_month):02d}") for r in u.itertuples()]
            spec += [["sum", f"p{y}_{k}", f"p{y}_{k}"]]
    f = answer("q154", "What was the largest power plant switched on in 2026, and what did it burn?", "", spec, rows, [T],
               f"EIA-860M of {vint}, operating generators, nameplate MW of the units whose first operating year is 2026 (and 2025), summed by plant; a plant's older units are not counted. "
               "Months to October 2026 only. A plant is EIA's plant id.")
    desc = {}
    for y in (2026, 2025):
        for k, pid in enumerate(top[y]):
            u = og[(og.operating_year == y) & (og.plant_id == pid)]
            tech = u.groupby("technology").nameplate_mw.sum().sort_values(ascending=False)
            desc[(y, k)] = (u.name.iloc[0], u.state.iloc[0], tech.index[0], len(u))
            A["q154"]["figures"].update({f"p{y}_{k}_name": u.name.iloc[0], f"p{y}_{k}_state": u.state.iloc[0], f"p{y}_{k}_tech": tech.index[0], f"p{y}_{k}_units": len(u)})
    n0, s0, t0, _ = desc[(2026, 0)]
    A["q154"]["sentence"] = (f"{n0} ({s0}), {t0}: {f['p2026_0']:,.0f} MW switched on in 2026. Next: {desc[(2026, 1)][0]} ({desc[(2026, 1)][1]}, {desc[(2026, 1)][2]}, {f['p2026_1']:,.0f} MW) "
                             f"and {desc[(2026, 2)][0]} ({desc[(2026, 2)][1]}, {desc[(2026, 2)][2]}, {f['p2026_2']:,.0f} MW). In 2025 the largest was {desc[(2025, 0)][0]} ({desc[(2025, 0)][1]}, {desc[(2025, 0)][2]}, {f['p2025_0']:,.0f} MW).")

    b = og[(og.technology == "Batteries") & (og.energy_capacity_mwh > 0)]
    rows = []
    for y in (2021, 2026):
        u = b[b.operating_year == y]
        rows += [row(T, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, f"mw{y}", f"{r.name}; {r.state}") for r in u.itertuples()]
        rows += [row(T, r.entity_id, "energy_capacity_mwh", vint, r.energy_capacity_mwh, f"mwh{y}", f"{r.name}; {r.state}") for r in u.itertuples()]
    spec = [["sum", "mw2026", "mw2026"], ["sum", "mwh2026", "mwh2026"], ["ratio", "h2026", "mwh2026", "mw2026"], ["count", "n2026", "mw2026"],
            ["sum", "mw2021", "mw2021"], ["sum", "mwh2021", "mwh2021"], ["ratio", "h2021", "mwh2021", "mw2021"], ["count", "n2021", "mw2021"], ["ratio", "grow_mw", "mw2026", "mw2021"]]
    f = answer("q155", "For how many hours can the batteries built this year run, against those built five years ago?", "", spec, rows, [T],
               f"EIA-860M of {vint}, operating battery units with an energy capacity reported, first operating year 2026 (to October) and 2021; hours = MWh of energy capacity over MW of nameplate power, summed over the units. "
               "Units of 2021 that have since retired are not in the table.")
    A["q155"]["sentence"] = (f"About {f['h2026']:.1f} hours at full power, against {f['h2021']:.1f} for those of 2021: the {f['n2026']:.0f} battery units switched on in 2026 hold {f['mwh2026'] / 1000:,.1f} GWh "
                             f"for {f['mw2026'] / 1000:,.1f} GW; those of 2021, {f['mwh2021'] / 1000:,.1f} GWh for {f['mw2021'] / 1000:,.1f} GW. This year's are {f['grow_mw']:.1f} times as much power.")

    w = og[og.technology == "Onshore Wind Turbine"]
    ref = 2026
    rows = [row(T, r.entity_id, "age x nameplate_mw", vint, (ref - int(r.operating_year)) * r.nameplate_mw, "am", r.operating_year) for r in w.itertuples()]
    rows += [row(T, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, "mw", r.operating_year) for r in w.itertuples()]
    rows += [row(T, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, "old", r.operating_year) for r in w.itertuples() if int(r.operating_year) <= ref - 20]
    rows += [row(T, r.entity_id, "nameplate_mw", vint, r.nameplate_mw, "new", r.operating_year) for r in w.itertuples() if int(r.operating_year) >= ref - 5]
    rows += [row(T, r.entity_id, "operating_year", vint, r.operating_year, "year", f"{r.name}; {r.state}") for r in w.itertuples()]
    spec = [["sum", "am", "am"], ["sum", "mw", "mw"], ["ratio", "age", "am", "mw"], ["sum", "old", "old"], ["share", "old_sh", "old", "mw"], ["sum", "new", "new"], ["share", "new_sh", "new", "mw"],
            ["min", "oldest", "year"], ["argmin", "oldest_at", "year"], ["count", "units", "mw"]]
    f = answer("q156", "How old is the average wind farm still running?", "", spec, rows, [T],
               f"EIA-860M of {vint}, operating onshore wind generators: age = {ref} less the first operating year, weighted by nameplate MW. EIA counts a wind farm as one or a few generators; "
               "a farm whose turbines were replaced keeps its first year unless EIA records a new unit.")
    A["q156"]["sentence"] = (f"About {f['age']:.0f} years, weighted by size, against about 46 for coal (q132): {f['old_sh']:.0f}% of the onshore wind capacity running in {ref} began {ref - 20} or earlier, "
                             f"{f['new_sh']:.0f}% in {ref - 5} or later. The oldest still running dates from {f['oldest']:.0f} ({f['oldest_at']}).")

    # ================= AE. Neighbours
    # ---------------- q157: power to and from Canada, EIA-930 region pairs
    T = "eia930_region_pair_hourly"
    acc = {}
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        ch = ch[ch.entity.str.startswith("eia930:CAN-") & (ch.ts_utc >= "2025-01-01") & (ch.ts_utc < "2026-12-01")]
        if len(ch) == 0:
            continue
        ch = ch.assign(m=ch.ts_utc.str[:7], pos=ch.value.clip(lower=0), neg=(-ch.value).clip(lower=0))
        g_ = ch.groupby(["entity", "m"]).agg(pos=("pos", "sum"), neg=("neg", "sum"), n=("value", "size"))
        for (e_, m_), r in g_.iterrows():
            a = acc.setdefault((e_, m_), [0.0, 0.0, 0]); a[0] += r.pos; a[1] += r.neg; a[2] += int(r.n)
    rows = []
    for (e_, m_), (p_, n_, k_) in sorted(acc.items()):
        if m_[5:7] > "11":
            continue
        y = m_[:4]
        rows.append(row(T, e_, f"interchange_mw summed over the month's {k_} hours where positive (MWh, Canada to the US)", m_ + "-01T00:00:00Z", p_, f"s{y}", m_))
        rows.append(row(T, e_, f"minus interchange_mw summed over the month's {k_} hours where negative (MWh, the US to Canada)", m_ + "-01T00:00:00Z", n_, f"n{y}", m_))
    spec = [["sum", "s2026", "s2026"], ["sum", "n2026", "n2026"], ["diff", "net2026", "s2026", "n2026"], ["ratio", "ratio2026", "s2026", "n2026"],
            ["sum", "s2025", "s2025"], ["sum", "n2025", "n2025"], ["diff", "net2025", "s2025", "n2025"], ["pct", "net_pct", "net2026", "net2025"]]
    f = answer("q157", "Does the US buy electricity from Canada, and how much against what it sells back?", "", spec, rows, [T],
               "EIA-930, hourly interchange between Canada and the five US regions that touch it (Central, Midwest, New England, New York, Northwest), as the US balancing authorities report it, MWh, "
               "January to November of 2025 and 2026, hours where Canada sent power south and hours where it took power north summed apart. Mexico is not in it.")
    A["q157"]["sentence"] = (f"Yes, much more than it sells: from January to November 2026 Canada sent the US {f['s2026'] / 1e6:.1f} million MWh and took back {f['n2026'] / 1e6:.1f} million, "
                             f"a net {f['net2026'] / 1e6:.1f} million to the US ({f['net_pct']:+.0f}% on the same months of 2025, {f['net2025'] / 1e6:.1f} million).")

    # ---------------- q158: gas to Mexico by pipeline against LNG
    T = "eia_gas_trade_monthly"
    gt = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    K = {"eia:N9132MX2": "mx", "eia:N9133US2": "lng", "eia:N9132CN2": "cn"}
    gt = gt[gt.entity.isin(K)]
    lm = gt.ts_utc.max(); m_last = int(lm[5:7])
    rows = [row(T, r.entity, "export_volume", r.ts_utc, r.value, f"{K[r.entity]}{r.ts_utc[:4]}", r.ts_utc[:7])
            for r in gt.itertuples() if r.ts_utc[:4] in ("2016", "2025", "2026") and int(r.ts_utc[5:7]) <= m_last]
    spec = []
    for k in ("mx", "lng", "cn"):
        spec += [["sum", f"{k}26", f"{k}2026"], ["sum", f"{k}25", f"{k}2025"], ["sum", f"{k}16", f"{k}2016"], ["pct", f"{k}_pct", f"{k}26", f"{k}25"]]
    spec += [["ratio", "lng_over_mx", "lng26", "mx26"], ["ratio", "mx_grow16", "mx26", "mx16"], ["ratio", "lng_grow16", "lng26", "lng16"]]
    f = answer("q158", "How much natural gas does the US send to Mexico by pipeline, against what it ships by sea?", "", spec, rows, [T],
               f"EIA, US natural gas exports: by pipeline to Mexico and to Canada, and as LNG to all countries, million cubic feet, January to {MON[m_last - 1]} of 2016, 2025 and 2026.")
    A["q158"]["sentence"] = (f"From January to {MON[m_last - 1]} 2026 the US piped {f['mx26'] / 1e6:.2f} trillion cubic feet of gas to Mexico ({f['mx_pct']:+.1f}% on 2025) and shipped {f['lng26'] / 1e6:.2f} trillion as LNG, "
                             f"{f['lng_over_mx']:.1f} times as much. Since the same months of 2016 the pipeline flow to Mexico grew {f['mx_grow16']:.1f} times, LNG {f['lng_grow16']:.0f} times.")

    # ================= AF. Help and weather
    # ---------------- q159: heating degree days, contiguous US, the last two winters
    T = "noaa_cpc_degree_days_daily"
    dg = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    dg = dg[(dg.entity == "cpc_dd:conus") & (dg.variable == "hdd")]
    rows = []
    for r in dg.itertuples():
        d_ = r.ts_utc[:10]
        if "2024-12-01" <= d_ <= "2025-02-28":
            rows.append(row(T, r.entity, "hdd", r.ts_utc, r.value, "w25", d_))
        elif "2025-12-01" <= d_ <= "2026-02-28":
            rows.append(row(T, r.entity, "hdd", r.ts_utc, r.value, "w26", d_))
    spec = [["sum", "w25", "w25"], ["sum", "w26", "w26"], ["pct", "pct", "w26", "w25"], ["count", "d25", "w25"], ["count", "d26", "w26"],
            ["max", "cold26", "w26"], ["argmax", "cold26_day", "w26"], ["max", "cold25", "w25"], ["argmax", "cold25_day", "w25"]]
    f = answer("q159", "Was last winter colder than the one before, counted in heating degree days?", "", spec, rows, [T],
               "NOAA Climate Prediction Center, population-weighted heating degree days of the contiguous US, daily, December to February of 2024-25 and 2025-26. "
               "The table begins in January 2024, so no decade's average can be counted.")
    word = "Colder" if f["pct"] > 0 else "Milder"
    A["q159"]["sentence"] = (f"{word}: December 2025 to February 2026 counted {f['w26']:,.0f} heating degree days across the contiguous US, {f['pct']:+.1f}% on the winter before ({f['w25']:,.0f}). "
                             f"Its coldest day was {f['cold26_day']} ({f['cold26']:.0f}); the winter before, {f['cold25_day']} ({f['cold25']:.0f}). The table begins in 2024, so the decade's average cannot be counted.")

    # ---------------- q160: refused
    refuse("q160", "How many households got help with their heating bills last year?",
           "Refused: no table of the warehouse holds the Low Income Home Energy Assistance Program (LIHEAP) or any other count of households helped with energy bills; "
           "doe_lead_energy_burden holds energy costs and incomes by income group, not assistance.",
           ["doe_lead_energy_burden"])

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_j.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersJ.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
