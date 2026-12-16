"""Chain 920, Part AI, route 1: answer the twenty questions of questions_ai.md (q641 to q660) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q641.csv to q660.csv,
their .py and .do files, and answersAI.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_ai.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(641, 661)]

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
COUNTRY = {"DE": "Germany", "ES": "Spain", "FR": "France", "FI": "Finland", "SE": "Sweden", "PL": "Poland", "NL": "the Netherlands"}
REGION = {"south_east": "the South East", "south_west": "the South West", "east_of_england": "the East of England"}
MONTH = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def hl(h):
    return "midnight" if h == 0 else "noon" if h == 12 else f"{h % 12} {'am' if h < 12 else 'pm'}"


def main():
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    # ================= IA. Winter in America
    # ---------------- q641: jet fuel stocks (refused as asked: not held)
    T = "eia_petroleum_stocks_monthly"
    ps = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(ps.unit) == {"kbbl"}
    jul = ps[(ps.ts_utc.str[5:7] == "07") & ps.entity.isin(["eia_petroleum_stocks:MGTSTUS1", "eia_petroleum_stocks:MDISTUS1"])]
    rows = []
    for r in jul.itertuples():
        y = r.ts_utc[:4]; k = "g" if r.entity.endswith("MGTSTUS1") else "d"
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}jul", y))
        if y in ("2025", "2026"):
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}{y[2:]}", y))
    spec = [["val", "gasoline_kbbl_2026_07", "g26"], ["val", "gasoline_kbbl_2025_07", "g25"],
            ["pct", "gasoline_pct_on_2025", "gasoline_kbbl_2026_07", "gasoline_kbbl_2025_07"], ["rank", "gasoline_rank_july_2026", "gjul", "2026"],
            ["val", "distillate_kbbl_2026_07", "d26"], ["val", "distillate_kbbl_2025_07", "d25"]]
    f = answer("q641", "How much jet fuel do the country's tanks hold going into the holiday flights, against last year?", "", spec, rows, [T],
               "Refused as asked: EIA's monthly stocks table in the warehouse holds gasoline, distillate, propane and residual fuel oil, not jet fuel. "
               "Held: total gasoline (MGTSTUS1) and distillate (MDISTUS1) at the end of July 2026, the newest month held, against July 2025, and "
               "every July from 2001, the first held.")
    g = jul[jul.entity.str.endswith("MGTSTUS1")].assign(y=jul.ts_utc.str[:4]).set_index("y").value
    low = [y for y in g.index if y < "2026" and g[y] < g["2026"]]
    set_("q641", f, "newest_month", ps.ts_utc.str[:7].max()); set_("q641", f, "gasoline_lower_july_latest", max(low) if low else "none")
    set_("q641", f, "gasoline_first_july_held", min(g.index))
    A["q641"]["sentence"] = (f"Refused as asked: jet fuel is not in the stocks table. Held: at the end of July 2026, the newest month, the country's tanks held "
                             f"{f['gasoline_kbbl_2026_07'] / 1000:,.1f} million barrels of gasoline, {abs(f['gasoline_pct_on_2025']):.1f}% less than a year before "
                             f"and the least in any July since {f['gasoline_lower_july_latest']}.")

    # ---------------- q642: the coldest week's gas (answered in part: weekly use is not held)
    T = "gas_balance_weekly"
    gb = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    wk = gb[(gb.entity == "gas_storage:lower48") & (gb.variable == "net_change_bcf")].copy(); wk["d"] = wk.ts_utc.str[:10]
    assert set(wk.unit) == {"bcf"}
    w = wk[(wk.d >= "2025-12-01") & (wk.d <= "2026-02-28")]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "win", r.d) for r in w.itertuples()]
    cm = gb[(gb.entity == "gas_balance:US") & (gb.variable == "consumption") & gb.ts_utc.str[:7].isin(["2025-01", "2026-01"])]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "c" + r.ts_utc[:4], r.ts_utc[:7]) for r in cm.itertuples()]
    rec = wk.sort_values(["value", "d"]).iloc[0]
    rows.append(row(T, rec.entity, rec.variable, rec.ts_utc, rec.value, "rec", rec.d))
    spec = [["count", "winter_weeks", "win"], ["argmin", "largest_week", "win"], ["min", "largest_change_bcf", "win"],
            ["scale", "largest_withdrawal_bcf", "largest_change_bcf", -1], ["val", "consumption_mmcf_2025_01", "c2025"],
            ["val", "consumption_mmcf_2026_01", "c2026"], ["argmin", "record_week", "rec"], ["min", "record_change_bcf", "rec"],
            ["scale", "record_withdrawal_bcf", "record_change_bcf", -1]]
    f = answer("q642", "In the coldest week of last winter, how much more natural gas did the country use than in an ordinary week of that winter?", "",
               spec, rows, [T],
               "Answered in part: the warehouse holds no weekly use of gas. Held: the Lower 48's weekly net change in working gas in storage "
               "(EIA's Weekly Natural Gas Storage Report, the report's week, dated by its last day), 1 December 2025 to 28 February 2026: the largest "
               "withdrawal against the median week of that winter, and its place among every week held from 8 January 2010. A withdrawal is gas taken "
               "out of storage, not the gas burned. Monthly U.S. consumption beside it.")
    med = float((-w.value).median())
    set_("q642", f, "median_withdrawal_bcf", med); set_("q642", f, "largest_over_median", f["largest_withdrawal_bcf"] / med)
    set_("q642", f, "rank_since_2010", int(1 + (wk.value < -f["largest_withdrawal_bcf"]).sum()))
    set_("q642", f, "weeks_equal_since_2010", int((wk.value == -f["largest_withdrawal_bcf"]).sum())); set_("q642", f, "first_week_held", wk.d.min())
    A["q642"]["sentence"] = (f"Answered in part (weekly use is not held): in the week to 30 January 2026 the country drew {f['largest_withdrawal_bcf']:.0f} billion "
                             f"cubic feet of gas out of storage, {f['largest_over_median']:.1f} times the winter's median week ({f['median_withdrawal_bcf']:.0f}), "
                             f"equal to the largest withdrawal of any week held since 2010 (the week to 5 January 2018).")

    # ---------------- q643: gas paid by power plants (answered in part: 2025 only)
    T = "eia923_fuel_receipts"
    fr = read(T, usecols=["x_fuel_group", "x_quantity_unit", "x_month", "x_quantity", "x_average_heat_content", "x_fuel_cost"])
    ng = fr[fr.x_fuel_group == "Natural Gas"].copy(); assert set(ng.x_quantity_unit) == {"Mcf"}
    ng["h"] = ng.x_quantity.astype(float) * ng.x_average_heat_content.astype(float)
    cost = pd.to_numeric(ng.x_fuel_cost.astype(str).where(~ng.x_fuel_cost.astype(str).isin([".", "", "nan"])), errors="raise")
    ng["c"] = cost; kn = ng[ng.c.notna()]
    mon = (kn.h * kn.c).groupby(kn.x_month.astype(int)).sum() / kn.h.groupby(kn.x_month.astype(int)).sum() / 100
    rows = [row(T, "eia923_fuel_receipts:natural_gas", "usd_per_mmbtu_weighted", f"2025-{m:02d}-01T00:00:00Z", v, "m", m) for m, v in mon.items()]
    rows.append(row(T, "eia923_fuel_receipts:natural_gas", "usd_per_mmbtu_weighted", "2025-01-01T00:00:00Z", (kn.h * kn.c).sum() / kn.h.sum() / 100, "yr", 2025))
    spec = [["argmax", "dearest_label", "m"], ["max", "dearest_usd", "m"], ["argmin", "cheapest_label", "m"], ["min", "cheapest_usd", "m"],
            ["val", "usd_mmbtu_2025_year", "yr"]]
    f = answer("q643", "What did America's power plants pay for natural gas delivered last December, against the December before?", "", spec, rows, [T],
               "Answered in part: the warehouse's EIA-923 receipts table holds 2025 only, so December 2024 is not held. Held: each month of 2025, the cost "
               "of natural gas delivered to power plants weighted by its heat (Mcf times MMBtu per Mcf), USD per MMBtu (EIA's cents divided by 100). EIA "
               "withholds the cost of many receipts ('.'), about half the gas by heat, mostly at plants not regulated as utilities: they are counted and left "
               "out, so the price is that of the receipts with a cost. Rows: each month's weighted price, built from the receipts.")
    set_("q643", f, "dearest_month", int(f["dearest_label"])); set_("q643", f, "cheapest_month", int(f["cheapest_label"]))
    set_("q643", f, "usd_mmbtu_2025_12", float(mon[12])); set_("q643", f, "usd_mmbtu_2025_01", float(mon[1]))
    set_("q643", f, "receipts", int(len(ng))); set_("q643", f, "receipts_with_cost", int(len(kn)))
    set_("q643", f, "withheld_heat_share_pct", float(100 * ng[ng.c.isna()].h.sum() / ng.h.sum()))
    A["q643"]["sentence"] = (f"Answered in part (2025 only is held): power plants paid ${f['usd_mmbtu_2025_12']:.2f} per million Btu for gas delivered in December "
                             f"2025, against ${f['usd_mmbtu_2025_01']:.2f} in January, the dearest month, and ${f['usd_mmbtu_2025_year']:.2f} over the year; EIA "
                             f"withholds the cost of {f['withheld_heat_share_pct']:.0f}% of the gas.")

    # ---------------- q644: Texas's batteries, winter mornings and evenings
    T = "ercot_sced_esr_hourly"
    es = read(T, usecols=["ts_utc", "value", "unit"]); assert set(es.unit) == {"MWh"}
    tot = es.groupby("ts_utc").value.sum().reset_index()
    tot["lt"] = pd.to_datetime(tot.ts_utc, utc=True).dt.tz_convert("America/Chicago")
    tot["m"] = tot["lt"].dt.month; tot["h"] = tot["lt"].dt.hour; tot["d"] = tot["lt"].dt.date
    rows = []; spec = []; nds = {}
    for k, ms in (("feb", [2]), ("sum", [6, 7, 8])):
        s = tot[tot.m.isin(ms)]; nd = s.d.nunique()
        mean = s.groupby("h").value.sum() / nd
        for h, v in mean.items():
            rows.append(row(T, "ercot_sced_esr_hourly:all_resources", "net_output_mwh_mean_per_day", f"2026-{ms[0]:02d}-01T00:00:00Z", v, k, h))
            if 5 <= h <= 10:
                rows.append(row(T, "ercot_sced_esr_hourly:all_resources", "net_output_mwh_mean_per_day", f"2026-{ms[0]:02d}-01T00:00:00Z", v, k + "_m", h))
            if 17 <= h <= 22:
                rows.append(row(T, "ercot_sced_esr_hourly:all_resources", "net_output_mwh_mean_per_day", f"2026-{ms[0]:02d}-01T00:00:00Z", v, k + "_e", h))
        spec += [["argmax", f"{k}_top_label", k], ["max", f"{k}_top_mwh", k], ["argmax", f"{k}_morning_label", k + "_m"], ["max", f"{k}_morning_mwh", k + "_m"],
                 ["argmax", f"{k}_evening_label", k + "_e"], ["max", f"{k}_evening_mwh", k + "_e"]]
        nds[k] = int(nd)
    f = answer("q644", "On winter days, do Texas's grid batteries give the most power back in the morning or in the evening, against summer days?", "",
               spec, rows, [T],
               "ERCOT's 60-day SCED disclosure: every storage resource's telemetered net output (positive is discharge), summed over resources each "
               "hour and set on the Central clock; the mean for each hour of the day, MWh. Winter is February 2026, the one winter month held (the table "
               "begins on 1 February 2026); summer is June to 27 August 2026. Telemetry, not the settlement meter. Rows: each hour's mean, built from the "
               "table.")
    for k in ("feb", "sum"):
        set_("q644", f, f"{k}_days", nds[k])
        for p in ("top", "morning", "evening"):
            set_("q644", f, f"{k}_{p}_hour", int(f[f"{k}_{p}_label"]))
    A["q644"]["sentence"] = (f"In the evening, in both seasons, but winter adds a morning peak: in February 2026 Texas's batteries gave back most from "
                             f"{hl(f['feb_top_hour'])} ({f['feb_top_mwh']:,.0f} MWh in the hour on an average day), with a second peak from {hl(f['feb_morning_hour'])} "
                             f"({f['feb_morning_mwh']:,.0f} MWh); in June to August the top hour was from {hl(f['sum_top_hour'])} ({f['sum_top_mwh']:,.0f} MWh) "
                             f"and the morning's best only {f['sum_morning_mwh']:,.0f} MWh.")

    # ---------------- q645: Texas's solar, shortest day against longest (answered in part)
    T = "ercot_wind_solar_hsl_daily"
    hs = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); hs = hs[hs.variable == "solar_hsl_mwh"].sort_values("ts_utc")
    assert set(hs.unit) == {"MWh"}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "d", r.ts_utc[:10]) for r in hs.itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "f7", r.ts_utc[:10]) for r in hs.head(7).itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "l7", r.ts_utc[:10]) for r in hs.tail(7).itertuples()]
    spec = [["count", "days", "d"], ["mean", "first7_mean_mwh", "f7"], ["mean", "last7_mean_mwh", "l7"], ["argmax", "max_day", "d"], ["max", "max_mwh", "d"],
            ["argmin", "min_day", "d"], ["min", "min_mwh", "d"], ["pct", "last7_on_first7_pct", "last7_mean_mwh", "first7_mean_mwh"]]
    f = answer("q645", "How much solar power can Texas's grid count on, on the shortest day of the year against the longest?", "", spec, rows, [T],
               "Answered in part: the table holds ERCOT's daily solar High Sustained Limit (what the solar fleet could have produced) from 19 September "
               "to 13 December 2026 (77 days), so neither the longest day nor the shortest is held. Held: the first seven days against the last seven, "
               "and the highest and lowest day. Clouds move any one day; the fleet also grows.")
    set_("q645", f, "first_day", hs.ts_utc.str[:10].min()); set_("q645", f, "last_day", hs.ts_utc.str[:10].max())
    A["q645"]["sentence"] = (f"Answered in part (neither solstice is held): Texas's solar fleet could make {f['last7_mean_mwh'] / 1000:,.0f} GWh a day in the week to "
                             f"13 December, against {f['first7_mean_mwh'] / 1000:,.0f} GWh in the week from 19 September, {abs(f['last7_on_first7_pct']):.0f}% less.")

    # ---------------- q646: California's December midday dip (refused as asked)
    T = "caiso_outlook_demand"
    co = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); co = co[co.variable == "demand_mw"].copy(); assert set(co.unit) == {"MW"}
    co["d"] = pd.to_datetime(co.ts_utc, utc=True).dt.tz_convert("America/Los_Angeles").dt.date
    mx = co.loc[co.groupby("d").value.idxmax()]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "day", str(r.d)) for r in mx.itertuples()]
    spec = [["count", "days_with_rows", "day"], ["max", "max_demand_mw", "day"], ["argmax", "max_demand_day", "day"]]
    f = answer("q646", "On December days, how much less does California's grid have to supply at midday than at the evening peak, this year against 2020?", "",
               spec, rows, [T],
               "Refused as asked: the table holds CAISO's five-minute demand on the 39 Flex Alert days of 2018 to 2024 (June to October), none in "
               "December, and no net demand. Held: the days held and the highest demand on them. Rows: each day's highest interval.")
    set_("q646", f, "december_days", int(sum(1 for x in co.d.unique() if x.month == 12)))
    set_("q646", f, "months_held", ",".join(sorted({f"{x.month:02d}" for x in co.d.unique()})))
    set_("q646", f, "max_demand_ts", co.sort_values(["value", "ts_utc"], ascending=[False, True]).ts_utc.iloc[0])
    A["q646"]["sentence"] = (f"Refused as asked: the table holds California's demand only on {f['days_with_rows']:.0f} Flex Alert days, all from June to October, "
                             f"none in December. Held: the highest five-minute demand on them was {f['max_demand_mw']:,.0f} MW, on 6 September 2022.")

    # ================= IB. The grid's machinery
    # ---------------- q647: California's solar forecast, winter against summer
    T = "caiso_wind_solar_forecast"
    cf = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    cf = cf[cf.variable.isin(["solar_forecast_dam_mw", "solar_actual_mw"])]
    pv = cf.pivot_table(index=["entity", "ts_utc"], columns="variable", values="value", aggfunc="first").dropna()
    pv = pv[(pv.solar_forecast_dam_mw > 0) | (pv.solar_actual_mw > 0)].reset_index()
    pv["y"] = pv.ts_utc.str[:4].astype(int); pv["m"] = pv.ts_utc.str[5:7].astype(int)
    pv["s"] = None
    pv.loc[pv.m == 12, "s"] = "w" + pv.y.astype(str); pv.loc[pv.m.isin([1, 2]), "s"] = "w" + (pv.y - 1).astype(str)
    pv.loc[pv.m.isin([6, 7, 8]), "s"] = "s" + pv.y.astype(str)
    pv["ab"] = (pv.solar_forecast_dam_mw - pv.solar_actual_mw).abs()
    rows = []; spec = []
    for s in ("w2023", "w2024", "w2025", "s2024", "s2025", "s2026"):
        p = pv[pv.s == s]
        rows += [row(T, "caiso:SP15+NP15+ZP26", "solar_abs_error_mw_sum", p.ts_utc.min(), p.ab.sum(), f"ab_{s}", s),
                 row(T, "caiso:SP15+NP15+ZP26", "solar_actual_mw_sum", p.ts_utc.min(), p.solar_actual_mw.sum(), f"ac_{s}", s)]
        spec += [["val", f"ab_{s}", f"ab_{s}"], ["val", f"ac_{s}", f"ac_{s}"], ["share", f"error_pct_{s}", f"ab_{s}", f"ac_{s}"]]
    f = answer("q647", "How far off is California's next-day forecast of its solar power in winter, against summer?", "", spec, rows, [T],
               "CAISO's day-ahead solar forecast against actual solar output, hourly, by trading hub (SP15, NP15, ZP26), each hub-hour holding both "
               "and either above zero: the error is the sum of |forecast - actual| over the sum of actual. Winter is December to February, summer June "
               "to August, by the UTC month (a month's edge falls at night, when there is no sun). The table begins in June 2023, so summers 2024 to "
               "2026 and winters 2023-24 to 2025-26. Rows: each season's sums, built from the table.")
    set_("q647", f, "first_month_held", cf.ts_utc.str[:7].min())
    A["q647"]["sentence"] = (f"Further off in winter: CAISO's next-day solar forecast missed by {f['error_pct_w2025']:.1f}% of actual output in the winter of 2025-26 "
                             f"({f['error_pct_w2024']:.1f}% and {f['error_pct_w2023']:.1f}% the two winters before), against {f['error_pct_s2025']:.1f}% in the "
                             f"summer of 2025 and {f['error_pct_s2026']:.1f}% in 2026.")

    # ---------------- q648: December evening imports (answered in part)
    T = "caiso_tie_flows_5min"
    tf = read(T, usecols=["entity", "ts_utc", "value", "unit"]); assert set(tf.unit) == {"MW"}
    pr = tf.entity.str.split(":", n=1).str[1].str.split("-", expand=True); tf["a"] = pr[0]; tf["b"] = pr[1]
    tf = tf[(tf.a == "CISO") | (tf.b == "CISO")].copy()
    tf["lt"] = pd.to_datetime(tf.ts_utc, utc=True).dt.tz_convert("America/Los_Angeles")
    tf = tf[(tf["lt"].dt.year == 2026) & (tf["lt"].dt.month == 12)].copy()
    tf["v"] = tf.value.where(tf.b == "CISO", -tf.value); tf["partner"] = tf.a.where(tf.b == "CISO", tf.b); tf["h"] = tf["lt"].dt.hour
    per = tf.groupby("ts_utc").agg(v=("v", "sum"), h=("h", "first"))
    ev = per[(per.h >= 17) & (per.h < 21)].v.mean(); md = per[(per.h >= 10) & (per.h < 14)].v.mean()
    pm = tf[(tf.h >= 17) & (tf.h < 21)].groupby("partner").v.mean()
    rows = [row(T, "caiso:CISO_all_pairs", "transfer_mw_into_ciso_mean", "2026-12-01T00:00:00Z", ev, "ev", "17:00-21:00"),
            row(T, "caiso:CISO_all_pairs", "transfer_mw_into_ciso_mean", "2026-12-01T00:00:00Z", md, "md", "10:00-14:00")]
    rows += [row(T, f"caiso:{p}-CISO", "transfer_mw_into_ciso_mean", "2026-12-01T00:00:00Z", v, "p", p) for p, v in pm.items()]
    spec = [["val", "evening_mean_mw", "ev"], ["val", "midday_mean_mw", "md"], ["argmax", "top_partner", "p"], ["max", "top_partner_mw", "p"]]
    f = answer("q648", "On December evenings, how much of California's power comes in over its lines from other states?", "", spec, rows, [T],
               "Answered in part: the table holds the Western Energy Imbalance Market's five-minute transfers between balancing areas for the last 35 "
               "days, not California's load or its other imports, so no share. Held: the market's transfers into CAISO (every pair with CISO; A-B "
               "positive is A to B), summed over pairs each interval, December 2026 Pacific days held: the mean from 17:00 to 21:00 and from 10:00 to "
               "14:00, and the partner sending the most in the evening. A pair left out for a short day is missing from that day's sums. These are "
               "market transfers, not metered flows. Rows: the means, built from the table.")
    dd = sorted(set(tf["lt"].dt.date)); set_("q648", f, "december_days", len(dd)); set_("q648", f, "last_day", str(dd[-1]))
    A["q648"]["sentence"] = (f"Answered in part (California's load is not in the table): on December evenings, 5 to 9 pm, the western market moved a net "
                             f"{f['evening_mean_mw']:,.0f} MW into CAISO's area on average, most from Nevada's NV Energy ({f['top_partner_mw']:,.0f} MW); at midday "
                             f"the flow ran the other way, {abs(f['midday_mean_mw']):,.0f} MW out.")

    # ---------------- q649: rights to federal land (answered in part: no capacity)
    T = "blm_ca_renewable_rows"
    bl = read(T, usecols=["entity_id", "capacity_mw", "x_commodity", "x_disposition", "x_blm_acres"])
    bl["k"] = bl.x_commodity.str.lower().str.split(" ").str[0]
    rows = [row(T, r.entity_id, "blm_acres", "2026-10-23T00:00:00Z", 0.0 if pd.isna(r.x_blm_acres) else r.x_blm_acres, r.k, r.x_disposition) for r in bl.itertuples()]
    spec = [["count", "solar", "solar"], ["count", "wind", "wind"], ["sum", "solar_blm_acres", "solar"], ["sum", "wind_blm_acres", "wind"]]
    f = answer("q649", "How many solar and wind projects hold rights to federal land in California, and how many megawatts?", "", spec, rows, [T],
               "Answered in part: the Bureau of Land Management gives no capacity, so no megawatts. Held: California's renewable rights-of-way on public "
               "lands (verified and preliminary layers, retrieved 23 October 2026), counted by commodity (BLM's two spellings of solar joined) and "
               "disposition, with the acres of public land BLM names (a blank is counted as none). Wind's rows include 19 test sites.")
    set_("q649", f, "rows", int(len(bl))); set_("q649", f, "capacity_given", int(bl.capacity_mw.notna().sum()))
    for k in ("solar", "wind"):
        for dsp in ("Authorized", "Pending", "Closed"):
            set_("q649", f, f"{k}_{dsp.lower()}", int(((bl.k == k) & (bl.x_disposition == dsp)).sum()))
    A["q649"]["sentence"] = (f"Answered in part (BLM gives no megawatts): {f['solar']:.0f} solar and {f['wind']:.0f} wind rights-of-way on California's public lands; "
                             f"{f['solar_authorized']:.0f} solar authorized and {f['solar_pending']:.0f} pending, on {f['solar_blm_acres']:,.0f} acres of BLM land.")

    # ---------------- q650: the price of Texas's busiest hours
    T = "ercot_peak_premium_annual"
    pp = read(T, usecols=["entity", "variable", "ts_utc", "value"]); pp = pp[pp.entity == "ercot:HB_BUSAVG"]
    rows = []; spec = []
    # round Y33 (12:47): the readers' faults (the dollar gap not new; dollars across years) are answered by the ratio of the two medians
    for r in pp[pp.variable.isin(["peak_mean", "all_mean", "peak_minus_midday_median", "n_intervals", "peak_median", "midday_median"])].itertuples():
        y = r.ts_utc[:4]
        ro = {"peak_mean": "p", "all_mean": "a", "peak_minus_midday_median": "g", "n_intervals": "n", "peak_median": "pm", "midday_median": "md"}[r.variable]
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{ro}{y}", y))
        if ro == "g":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "gap", y))
    for y in ("2015", "2020", "2021", "2023", "2024", "2025", "2026"):
        spec += [["val", f"p{y}", f"p{y}"], ["val", f"a{y}", f"a{y}"], ["ratio", f"ratio_{y}", f"p{y}", f"a{y}"]]
    spec += [["val", f"gap_{y}", f"g{y}"] for y in ("2015", "2020", "2024", "2025", "2026")]
    for y in [str(k) for k in range(2015, 2027)]:
        spec += [["val", f"pm_{y}", f"pm{y}"], ["val", f"md_{y}", f"md{y}"], ["ratio", f"medratio_{y}", f"pm_{y}", f"md_{y}"]]
    spec += [["val", "peak_median_2026", "pm2026"], ["val", "midday_median_2026", "md2026"]]
    spec += [["argmax", "gap_max_year", "gap"], ["scale", "peak_mean_2026", "p2026", 1], ["scale", "all_mean_2026", "a2026", 1], ["val", "n_intervals_2026", "n2026"]]
    f = answer("q650", "How much more did power cost in Texas's busiest hours than in all hours this year, against earlier years?", "", spec, rows, [T],
               "The ERW's derived peak-premium table, from ERCOT's real-time prices at the bus-average hub, by ERCOT operating year (Central): the mean "
               "price in the peak block (16:00 to 21:00) over the mean of every interval, and the peak block's median less the midday block's (12:00 to "
               "16:00). 2026 runs to the last interval held (33,408 of the year's 35,040). A mean carries the year's spikes (2021's February storm).")
    assert round(f["gap_2015"], 2) == -0.14
    assert round(f["medratio_2026"], 3) == 1.684 and all(abs(f[f"medratio_{y}"] - 1) < 0.04 for y in range(2015, 2021))
    A["q650"]["sentence"] = (f"Texas's evening hours (4 to 9 pm) cost {f['ratio_2026']:.2f} times the year's average in 2026 (${f['peak_mean_2026']:.2f} against "
                             f"${f['all_mean_2026']:.2f} a MWh), about as in 2025; the typical evening price now sits ${f['gap_2026']:.2f} above midday's, "
                             f"against about nothing in 2015 (14 cents below).")

    # ================= IC. Canada and Europe
    # ---------------- q651: Canada's industries' own electricity
    T = "statcan_generation_class_annual"
    sc = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    sc = sc[sc.variable == "total_all_types_of_electricity_generation"]; assert set(sc.unit) == {"MWh"}
    rows = []; spec = []
    for r in sc[sc.entity.isin(["statcan_gc:ca:all", "statcan_gc:ca:industries", "statcan_gc:ab:all", "statcan_gc:ab:industries"])].itertuples():
        k = r.entity.split(":", 1)[1].replace(":", "_"); y = r.ts_utc[:4]
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}{y}", y))
    for y in ("2005", "2015", "2024", "2025"):
        spec += [["val", f"i{y}", f"ca_industries{y}"], ["val", f"t{y}", f"ca_all{y}"], ["share", f"industries_share_pct_{y}", f"i{y}", f"t{y}"]]
    spec += [["scale", "industries_mwh_2025", "i2025", 1], ["scale", "all_mwh_2025", "t2025", 1], ["val", "ab_industries_mwh_2025", "ab_industries2025"],
             ["val", "ab_industries_mwh_2005", "ab_industries2005"], ["val", "ab_all_mwh_2025", "ab_all2025"],
             ["share", "ab_share_of_industries_pct_2025", "ab_industries_mwh_2025", "industries_mwh_2025"],
             ["share", "ab_industries_share_of_ab_pct_2025", "ab_industries_mwh_2025", "ab_all_mwh_2025"]]
    f = answer("q651", "How much of Canada's electricity do factories, mines and other industries make for themselves, against the utilities?", "", spec, rows, [T],
               "Statistics Canada, table 25-10-0020-01: generation by class of producer (electric utilities, industries), all types, 2005 to 2025. "
               "Industries' generation over all classes. A figure StatCan suppresses has no row.")
    ca = sc.assign(k=sc.entity.str.split(":").str[1:].str.join(":"), y=sc.ts_utc.str[:4])
    piv = ca[ca.k.isin(["ca:all", "ca:industries"])].pivot(index="y", columns="k", values="value").dropna()
    shr = 100 * piv["ca:industries"] / piv["ca:all"]
    set_("q651", f, "highest_year", shr.idxmax()); set_("q651", f, "highest_pct", float(shr.max()))
    A["q651"]["sentence"] = (f"About a tenth: Canada's industries made {f['industries_mwh_2025'] / 1e6:,.1f} TWh of their own electricity in 2025, "
                             f"{f['industries_share_pct_2025']:.1f}% of all generation, the highest share of any year from 2005, the first held ({f['industries_share_pct_2005']:.1f}% then); "
                             f"Alberta's industry, oil sands among it, made {f['ab_share_of_industries_pct_2025']:.0f}% of that.")

    # ---------------- q652: Switzerland's nuclear on Wednesdays
    T = "bfe_ch_electricity_wednesdays"
    bf = read(T, usecols=["variable", "ts_utc", "value", "unit"]); assert set(bf.unit) == {"MWh"}
    bf["d"] = bf.ts_utc.str[:10]
    TYPES = ["run_of_river", "storage_hydro", "nuclear", "other", "thermal", "wind", "solar"]
    rows = []; spec = []; nw = {}
    for name, lo, hi in (("winter_2025_26", "2025-12-01", "2026-02-28"), ("summer_2025", "2025-06-01", "2025-08-31"),
                         ("winter_2024_25", "2024-12-01", "2025-02-28"), ("summer_2024", "2024-06-01", "2024-08-31")):
        s = bf[(bf.d >= lo) & (bf.d <= hi)]
        nu = s[s.variable == "nuclear"].value.sum(); ge = s[s.variable.isin(TYPES)].value.sum(); nw[name] = int(s.d.nunique())
        rows += [row(T, "bfe_weekly:ch", "nuclear_sum", lo + "T00:00:00Z", nu, f"nu_{name}", name),
                 row(T, "bfe_weekly:ch", "generation_by_type_sum", lo + "T00:00:00Z", ge, f"ge_{name}", name)]
        spec += [["val", f"nu_{name}", f"nu_{name}"], ["val", f"ge_{name}", f"ge_{name}"], ["share", f"nuclear_share_pct_{name}", f"nu_{name}", f"ge_{name}"]]
    f = answer("q652", "On winter Wednesdays, how much of Switzerland's electricity comes from its nuclear plants, against summer Wednesdays?", "", spec, rows, [T],
               "The Swiss Federal Office of Energy's weekly balance, each Wednesday: nuclear over the sum of the generation types held that day (through "
               "2024 run of river, storage hydro, nuclear and other; from 2025 run of river, storage hydro, nuclear, thermal, wind and solar), winter "
               "(December to February) against summer (June to August). A Wednesday is one day a week, not the whole week. The table does not say why a "
               "plant is out. Rows: each season's sums, built from the table.")
    for name, n in nw.items():
        set_("q652", f, f"wednesdays_{name}", n); set_("q652", f, f"nuclear_mwh_mean_{name}", f[f"nu_{name}"] / n)
    set_("q652", f, "last_day", bf.d.max())
    A["q652"]["sentence"] = (f"About a quarter: on the Wednesdays of last winter (December 2025 to February 2026) Switzerland's nuclear plants made "
                             f"{f['nuclear_share_pct_winter_2025_26']:.0f}% of its electricity, against {f['nuclear_share_pct_summer_2025']:.0f}% on summer "
                             f"Wednesdays in 2025; the winter before it was {f['nuclear_share_pct_winter_2024_25']:.0f}%.")

    # ---------------- q653: Austria's trade in electricity
    T = "statat_austria_electricity_annual"
    at = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    at = at[(at.entity == "statat_ele:at") & at.variable.isin(["imports", "exports"])]; assert set(at.unit) == {"MWh"}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, ("ex" if r.variable == "exports" else "im") + r.ts_utc[:4], r.ts_utc[:4]) for r in at.itertuples()]
    spec = []
    for y in ("2004", "2023", "2024"):
        spec += [["val", f"ex{y}", f"ex{y}"], ["val", f"im{y}", f"im{y}"], ["diff", f"net_exports_mwh_{y}", f"ex{y}", f"im{y}"]]
    spec += [["scale", "imports_mwh_2024", "im2024", 1], ["scale", "exports_mwh_2024", "ex2024", 1]]
    f = answer("q653", "Does Austria bring in more electricity than it sends out, and how has that changed in twenty years?", "", spec, rows, [T],
               "Statistics Austria's energy balance, sheet Electricity: exports less imports, each year 1970 to 2024 (2024 the newest). Physical "
               "trade across the border.")
    pv_ = at.assign(y=at.ts_utc.str[:4]).pivot(index="y", columns="variable", values="value"); net = pv_.exports - pv_.imports
    bef = [y for y in net.index if y < "2023" and net[y] > 0]
    set_("q653", f, "last_net_export_year_before_2023", max(bef) if bef else "none")
    assert max(bef) == "2000" and net.idxmax() == "2024" and net.index.min() == "1970", (max(bef), net.idxmax())
    set_("q653", f, "largest_net_export_year", net.idxmax()); set_("q653", f, "largest_net_export_mwh", float(net.max()))
    set_("q653", f, "largest_net_import_year", net.idxmin()); set_("q653", f, "largest_net_import_mwh", float(-net.min()))
    A["q653"]["sentence"] = (f"Not any more: in 2024 Austria sent out {f['net_exports_mwh_2024'] / 1e6:.1f} TWh more electricity than it brought in, the most in any "
                             f"year since 1970, after being a net buyer every year from 2001 to 2022 (it bought {abs(f['net_exports_mwh_2004']) / 1e6:.1f} TWh net "
                             f"in 2004 and {f['largest_net_import_mwh'] / 1e6:.1f} TWh in 2015).")

    # ---------------- q654: Germany's industry and the gas crisis
    T = "eurostat_industry_electricity_annual"
    ie = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_geo_code", "x_nace_r2"])
    de = ie[(ie.x_geo_code == "DE") & ie.x_nace_r2.isin(["TOTAL", "C20", "C2442"])]; assert set(de.unit) == {"MWh"}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.x_nace_r2}_{r.ts_utc[:4]}", r.ts_utc[:4]) for r in de.itertuples()]
    spec = [["val", f"total_mwh_{y}", f"TOTAL_{y}"] for y in ("2021", "2022", "2023", "2024")]
    spec += [["pct", "pct_2024_on_2021", "total_mwh_2024", "total_mwh_2021"], ["pct", "pct_2024_on_2023", "total_mwh_2024", "total_mwh_2023"],
             ["val", "c20_2021", "C20_2021"], ["val", "c20_2024", "C20_2024"], ["pct", "chem_pct_2024_on_2021", "c20_2024", "c20_2021"],
             ["val", "alu_2021", "C2442_2021"], ["val", "alu_2024", "C2442_2024"], ["pct", "alu_pct_2024_on_2021", "alu_2024", "alu_2021"]]
    f = answer("q654", "Did Germany's industry use less electricity after the gas crisis, and has it come back?", "", spec, rows, [T],
               "Eurostat, energy consumption in industry by activity (nrg_d_indq_n), electricity: Germany's TOTAL of the activities it lists, 2021 to "
               "2024 (2024 the newest). 2020 is held but set aside: its construction (F) is zero, a split not reported. Chemicals (C20) and aluminium "
               "(C2442) beside it. Use, not output: a fall can be less made or made with less.")
    set_("q654", f, "years_held", ",".join(sorted(de[de.x_nace_r2 == "TOTAL"].ts_utc.str[:4])))
    A["q654"]["sentence"] = (f"Less, and not back: German industry used {f['total_mwh_2024'] / 1e6:,.1f} TWh of electricity in 2024, {abs(f['pct_2024_on_2021']):.0f}% "
                             f"less than in 2021 and flat on 2023; aluminium used {abs(f['alu_pct_2024_on_2021']):.0f}% less and chemicals "
                             f"{abs(f['chem_pct_2024_on_2021']):.0f}% less.")

    # ---------------- q655: the EU's new wind capacity
    T = "eurostat_renewable_capacity_annual"
    rc = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_geo_code", "x_siec"])
    wc = rc[(rc.x_siec == "RA300") & (rc.variable == "net_capacity")].copy(); assert set(wc.unit) == {"MW"}
    wc["y"] = wc.ts_utc.str[:4].astype(int)
    p = wc.pivot(index="x_geo_code", columns="y", values="value")
    add = (p[2024] - p[2023]).loc[[c for c in EU27 if c in p.index]].dropna()
    eu = p.loc["EU27_2020"].dropna(); ea = eu.diff().dropna()
    rows = [row(T, f"eurostat_epcrw:{c}:RA300", "net_capacity_added", "2024-01-01T00:00:00Z", v, "add", c) for c, v in add.items()]
    rows += [row(T, "eurostat_epcrw:EU27_2020:RA300", "net_capacity_added", f"{y}-01-01T00:00:00Z", v, "eua", y) for y, v in ea.items()]
    rows.append(row(T, "eurostat_epcrw:EU27_2020:RA300", "net_capacity", "2024-01-01T00:00:00Z", eu[2024], "eu24", 2024))
    spec = [["argmax", "top_country_2024", "add"], ["max", "top_country_mw_2024", "add"], ["count", "members_with_both_years", "add"],
            ["argmax", "eu_best_year", "eua"], ["max", "eu_best_mw", "eua"], ["val", "eu_capacity_mw_2024", "eu24"]]
    f = answer("q655", "Which EU country added the most wind power capacity in the newest year held, and how do the EU's additions compare with its best year?",
               "", spec, rows, [T],
               "Eurostat, electricity production capacities for renewables (nrg_inf_epcrw), wind (RA300), net capacity at the year's end, MW, to 2024 "
               "(the newest): each member's end of 2024 less its end of 2023, and the EU27 aggregate's change each year from 1991. A net change: "
               "new turbines less those taken down. Rows: the changes, built from the table.")
    set_("q655", f, "eu_add_mw_2024", float(ea[2024]))
    A["q655"]["sentence"] = (f"Germany: its wind capacity grew by {f['top_country_mw_2024']:,.0f} MW in 2024, the most of any member, and the EU's by "
                             f"{f['eu_add_mw_2024'] / 1000:.1f} GW, close to its best year, {f['eu_best_year']} ({f['eu_best_mw'] / 1000:.1f} GW).")

    # ---------------- q656: France's nuclear output
    T = "eurostat_electricity_production_annual"
    ep = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_geo_code", "x_siec"])
    fr_ = ep[(ep.x_geo_code == "FR") & ep.x_siec.isin(["N900H", "TOTAL"])]; assert set(fr_.unit) == {"MWh"}
    rows = []
    for r in fr_.itertuples():
        y = r.ts_utc[:4]
        if r.x_siec == "N900H":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "n", y))
            if y in ("2019", "2022", "2024"):
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"n{y}", y))
        elif y == "2024":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "t2024", y))
    spec = [["val", f"nuclear_mwh_{y}", f"n{y}"] for y in ("2019", "2022", "2024")]
    spec += [["pct", "pct_2024_on_2022", "nuclear_mwh_2024", "nuclear_mwh_2022"], ["pct", "pct_2024_on_2019", "nuclear_mwh_2024", "nuclear_mwh_2019"],
             ["argmax", "highest_year", "n"], ["max", "highest_mwh", "n"], ["argmin", "lowest_since_1990_year", "n"], ["val", "total_2024", "t2024"],
             ["share", "share_pct_2024", "nuclear_mwh_2024", "total_2024"]]
    f = answer("q656", "How much electricity did France's nuclear plants make in the newest year held, against the low of 2022 and against 2019?", "",
               spec, rows, [T],
               "Eurostat, gross electricity production by fuel (nrg_bal_peh), nuclear heat (N900H), France, 1990 to 2024 (2024 the newest). Gross: "
               "before the plants' own use.")
    A["q656"]["sentence"] = (f"France's reactors made {f['nuclear_mwh_2024'] / 1e6:,.0f} TWh in 2024, {f['pct_2024_on_2022']:.0f}% more than in 2022, their lowest year "
                             f"since 1990 ({f['nuclear_mwh_2022'] / 1e6:,.0f} TWh), and {abs(f['pct_2024_on_2019']):.0f}% short of 2019; {f['share_pct_2024']:.0f}% of "
                             f"France's electricity.")

    # ---------------- q657: the UK region adding the most solar
    T = "desnz_regional_renewable_capacity_annual"
    REGS = ["east_midlands", "east_of_england", "london", "north_east", "north_west", "northern_ireland", "scotland", "south_east", "south_west", "wales",
            "west_midlands", "yorkshire_humber"]
    dr = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(dr.unit) == {"MW"}
    so = dr[dr.entity.str.endswith(":solar")].assign(g=lambda x: x.entity.str.split(":").str[1], y=lambda x: x.ts_utc.str[:4])
    sp = so.pivot(index="g", columns="y", values="value")
    ad = (sp["2025"] - sp["2024"]).loc[REGS]
    rows = [row(T, f"desnz_rc:{g_}:solar", "capacity_added", "2025-01-01T00:00:00Z", v, "add", g_) for g_, v in ad.items()]
    rows.append(row(T, "desnz_rc:uk:solar", "capacity_added", "2025-01-01T00:00:00Z", sp.loc["uk", "2025"] - sp.loc["uk", "2024"], "uk", "uk"))
    rows += [row(T, f"desnz_rc:{g_}:solar", "capacity", "2025-01-01T00:00:00Z", sp.loc[g_, "2025"], "cap25", g_) for g_ in REGS]
    spec = [["argmax", "top_region", "add"], ["max", "top_region_mw", "add"], ["val", "uk_add_mw", "uk"], ["share", "top_share_of_uk_pct", "top_region_mw", "uk_add_mw"],
            ["argmax", "largest_region_2025", "cap25"], ["max", "largest_region_mw_2025", "cap25"]]
    f = answer("q657", "Which region of the UK added the most solar capacity in the newest year held?", "", spec, rows, [T],
               "DESNZ, Regional Renewable Statistics: installed solar capacity at 31 December, MW, by region (England's nine, Scotland, Wales, Northern "
               "Ireland; 'other sites' not placed in a region left out), end of 2025 less end of 2024 (2025 the newest). Rows: the changes, built from "
               "the table, and each region's capacity at the end of 2025.")
    s2 = ad.sort_values(); set_("q657", f, "second_add_region", s2.index[-2]); set_("q657", f, "second_add_mw", float(s2.iloc[-2]))
    A["q657"]["sentence"] = (f"The South East: it added {f['top_region_mw']:,.0f} MW of solar in 2025, {f['top_share_of_uk_pct']:.0f}% of the UK's "
                             f"{f['uk_add_mw']:,.0f} MW, ahead of the South West ({f['second_add_mw']:,.0f} MW), which still holds the most ({f['largest_region_mw_2025']:,.0f} MW).")

    # ---------------- q658: Luxembourg's suppliers' renewable share
    T = "statec_lu_supplier_mix_annual"
    lu = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(lu.unit) == {"pct"}
    rows = []
    for r in lu[lu.entity.isin(["statec_mix:lu:l03", "statec_mix:lu:sl07", "statec_mix:lu:l01"])].itertuples():
        y = r.ts_utc[:4]; k = r.entity.split(":")[2]
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}_{y}", y))
        if k == "l03":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "r", y))
    spec = [["val", f"renewable_pct_{y}", f"l03_{y}"] for y in ("2009", "2014", "2024")]
    spec += [["argmax", "highest_year", "r"], ["max", "highest_pct", "r"], ["val", "hydro_pct_2024", "sl07_2024"], ["val", "fossil_pct_2024", "l01_2024"]]
    f = answer("q658", "How much of the electricity Luxembourg's suppliers sell comes from renewable sources, against ten years ago?", "", spec, rows, [T],
               "STATEC (LUSTAT DF_A4209): the mix of the electricity supplied to Luxembourg's end users by source, as suppliers disclose it, per cent, "
               "2009 to 2024 (2024 the newest). The suppliers' disclosed mix, largely bought with certificates of origin: not the generation in "
               "Luxembourg.")
    A["q658"]["sentence"] = (f"Two thirds: {f['renewable_pct_2024']:.1f}% of the electricity Luxembourg's suppliers sold in 2024 was renewable by their disclosed mix, "
                             f"against {f['renewable_pct_2014']:.1f}% in 2014 and {f['renewable_pct_2009']:.1f}% in 2009; hydro alone {f['hydro_pct_2024']:.1f}%.")

    # ================= ID. Far from home
    # ---------------- q659: Peru's month of the most electricity
    T = "bcrp_peru_electricity_monthly"
    pe = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); pe = pe[pe.entity == "bcrp_pe:total"].copy(); assert set(pe.unit) == {"MWh"}
    pe["ym"] = pe.ts_utc.str[:7]; pe["y"] = pe.ts_utc.str[:4]; pe["m"] = pe.ts_utc.str[5:7]
    rows = []
    for r in pe.itertuples():
        if r.y in ("2024", "2025"):
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"t{r.y}", r.ym))
        if r.y in ("2025", "2026") and r.m <= "06":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"h{r.y}", r.ym))
    spec = [["sum", "total_mwh_2025", "t2025"], ["sum", "total_mwh_2024", "t2024"], ["pct", "pct_2025_on_2024", "total_mwh_2025", "total_mwh_2024"],
            ["argmax", "top_month_2025", "t2025"], ["sum", "h1_2025", "h2025"], ["sum", "h1_2026", "h2026"], ["count", "months_2026", "h2026"],
            ["pct", "pct_h1_2026_on_2025", "h1_2026", "h1_2025"]]
    f = answer("q659", "In which month does Peru make the most electricity, and did 2025 make more than 2024?", "", spec, rows, [T],
               "Peru's central bank (BCRP), from the energy ministry: electricity production a month, the national total, 2005 to June 2026. The month "
               "with the most in each whole year 2005 to 2025. A longer month holds more days: December and March have 31.")
    tops = pe[pe.y <= "2025"].loc[lambda x: x.groupby("y").value.idxmax()].m.value_counts()
    set_("q659", f, "most_often_top_month", tops.index[0]); set_("q659", f, "most_often_top_count", int(tops.iloc[0])); set_("q659", f, "top_month_kinds", int(len(tops)))
    A["q659"]["sentence"] = (f"Most often December (the top month in {f['most_often_top_count']:.0f} of the 21 years from 2005, in Peru's summer); and yes, 2025 made "
                             f"{f['total_mwh_2025'] / 1e6:.1f} TWh, {f['pct_2025_on_2024']:.1f}% more than 2024, and January to June 2026 {f['pct_h1_2026_on_2025']:.1f}% "
                             f"more again.")

    # ---------------- q660: Åland's homes
    T = "asub_aland_electricity_sales_annual"
    ax = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(ax.unit) == {"MWh"}
    rows = []
    for r in ax[ax.entity.isin(["asub:ax:aland:households", "asub:ax:aland:total", "asub:ax:export:total"])].itertuples():
        y = r.ts_utc[:4]; k = {"asub:ax:aland:households": "hh", "asub:ax:aland:total": "tot", "asub:ax:export:total": "ex"}[r.entity]
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{k}{y}", y))
    spec = []
    for y in ("2005", "2015", "2025"):
        spec += [["val", f"hh{y}", f"hh{y}"], ["val", f"tot{y}", f"tot{y}"], ["share", f"households_share_pct_{y}", f"hh{y}", f"tot{y}"]]
    spec += [["scale", "total_mwh_2025", "tot2025", 1], ["scale", "households_mwh_2025", "hh2025", 1]]
    exy = sorted(ax[ax.entity == "asub:ax:export:total"].ts_utc.str[:4])
    spec += [["val", f"exports_mwh_{y}", f"ex{y}"] for y in exy]
    f = answer("q660", "On Åland, the Finnish islands, how much of the electricity sold goes to homes, against ten years ago?", "", spec, rows, [T],
               "Statistics and Research Åland (ASUB), table MI010: electricity sales by sector, the whole of Åland (both distributors), 1980 to 2025 "
               "(1980, 1985, 1990 and every year from 1994), GWh as given; the exports row beside it (held from 2018).")
    set_("q660", f, "export_years", ",".join(exy))
    A["q660"]["sentence"] = (f"Over two fifths, as ten years ago: homes bought {f['households_share_pct_2025']:.0f}% of the {f['total_mwh_2025'] / 1000:.0f} GWh sold on Åland in "
                             f"2025, against {f['households_share_pct_2015']:.0f}% in 2015; and the islands now sell power abroad, {f['exports_mwh_2025'] / 1000:.0f} GWh in "
                             f"2025, none before 2022.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_ai.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAI.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
