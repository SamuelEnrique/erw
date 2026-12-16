"""Chain 920, Part AP, route 1: answer the twenty questions of questions_ap.md (q781 to q800) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q781.csv to q800.csv,
their .py and .do files, and answersAP.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_ap.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(781, 801)]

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


def main():
    import datetime as _dt
    import re as _re
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def chunks(T, cols, keep):
        return pd.concat([keep(ch) for ch in read(T, usecols=cols, chunks=True)])

    def win(d, mo):
        return (d.dt.month == mo) & (d.dt.day >= 14) & (d.dt.day <= 28)

    # ================= PA. The shortest days
    # ---------------- q781: California's curtailment, December against April
    T = "caiso_curtailment_intervals"
    c = read(T, usecols=["variable", "ts_utc", "value"])
    c = c[c.variable.isin(["curtailed_solar_day_mwh", "curtailed_wind_day_mwh"]) & c.value.notna()].copy()
    c["y"] = c.ts_utc.str[:4].astype(int); c["m"] = c.ts_utc.str[5:7].astype(int)
    m = c.groupby(["y", "m"]).value.sum(); dd = c[c.variable == "curtailed_solar_day_mwh"].groupby(["y", "m"]).size()
    rows = []
    for y in range(2019, 2026):
        rows.append(row(T, "caiso:ISO", "curtailed_solar_wind_mwh_month", f"{y}-12-01T00:00:00Z", m[(y, 12)], "dec", str(y)))
        rows.append(row(T, "caiso:ISO", "curtailed_solar_wind_mwh_month", f"{y}-04-01T00:00:00Z", m[(y, 4)], "apr", str(y)))
    f = answer("q781", "How much solar and wind power does California throw away in December, against April?", "", [], rows, [T],
               "CAISO's daily curtailment of solar and of wind (curtailed_solar_day_mwh and curtailed_wind_day_mwh, every reason), MWh summed over "
               "the month; 2019 to 2025, every day of each month held.")
    for y in range(2019, 2026):
        set_("q781", f, f"dec_mwh_{y}", float(m[(y, 12)])); set_("q781", f, f"apr_mwh_{y}", float(m[(y, 4)]))
        set_("q781", f, f"dec_days_{y}", int(dd[(y, 12)])); set_("q781", f, f"apr_days_{y}", int(dd[(y, 4)]))
        set_("q781", f, f"dec_share_of_apr_pct_{y}", float(100 * m[(y, 12)] / m[(y, 4)]))
    set_("q781", f, "apr_mwh_2026", float(m[(2026, 4)]))
    A["q781"]["sentence"] = (f"California threw away {f['dec_mwh_2025'] / 1e3:,.1f} thousand MWh of solar and wind power in December 2025, "
                             f"{f['dec_share_of_apr_pct_2025']:.1f}% of April 2025's {f['apr_mwh_2025'] / 1e6:.2f} million; in 2019 December's was "
                             f"{f['dec_share_of_apr_pct_2019']:.0f}% of April's.")

    # ---------------- q782: the batteries' peak hour, shortest days against longest
    T = "storage_daily_cycle"
    s = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    s = s[s.entity.isin(["caiso:ISO", "eia930:ERCO"]) & s.variable.isin(["peak_discharge_hour", "mwh_discharged"]) & s.value.notna()].copy()
    s["d"] = pd.to_datetime(s.ts_utc.str[:10]); s["g"] = s.entity.str.split(":").str[1]
    rows = []
    f = answer("q782", "On the shortest days of the year, at what hour do California's batteries send out the most power, against the longest days?", "", [],
               rows, [T], "The ERW's daily battery cycle: each local day's hour of the most discharge (peak_discharge_hour) and its MWh discharged; "
               "14 to 28 December against 14 to 28 June. California is CAISO's own battery data (held from 2025); ERCOT beside it from EIA-930.")
    for g in ("ISO", "ERCO"):
        for w, mo, ys in (("dec", 12, (2024, 2025)), ("jun", 6, (2025, 2026))):
            for y in ys:
                x = s[(s.g == g) & win(s.d, mo) & (s.d.dt.year == y)]
                h = x[x.variable == "peak_discharge_hour"].value; e = x[x.variable == "mwh_discharged"].value
                set_("q782", f, f"{g}_{w}{y}_days", int(len(h)))
                if len(h):
                    cnt = h.value_counts()
                    set_("q782", f, f"{g}_{w}{y}_median_peak_hour", float(h.median()))
                    set_("q782", f, f"{g}_{w}{y}_mode_peak_hour", float(min(cnt.index, key=lambda v: (-cnt[v], v))))
                    rows.append(row(T, x.entity.iloc[0], "median_peak_discharge_hour", f"{y}-{mo:02d}-14T00:00:00Z", h.median(), f"{w}_{g}", str(y)))
                if len(e):
                    set_("q782", f, f"{g}_{w}{y}_mean_mwh_discharged", float(e.mean()))
                    rows.append(row(T, x.entity.iloc[0], "mean_mwh_discharged", f"{y}-{mo:02d}-14T00:00:00Z", e.mean(), f"{w}_{g}_mwh", str(y)))
    A["q782"]["sentence"] = (f"On the shortest days (14 to 28 December 2025) California's batteries sent out the most at {f['ISO_dec2025_median_peak_hour']:.0f}:00 "
                             f"local time on the median day, against {f['ISO_jun2026_median_peak_hour']:.0f}:00 on the longest days of 2026; a day's discharge, "
                             f"{f['ISO_dec2025_mean_mwh_discharged'] / 1e3:.1f} thousand MWh against {f['ISO_jun2026_mean_mwh_discharged'] / 1e3:.1f} thousand. "
                             f"ERCOT the same: {f['ERCO_dec2025_median_peak_hour']:.0f}:00 against {f['ERCO_jun2025_median_peak_hour']:.0f}:00.")

    # ---------------- q783: Texas's wind against its sun, shortest days against longest
    T = "ercot_wind_solar_output_hourly"
    e = read(T, usecols=["variable", "ts_utc", "value"]); e = e[e.value.notna()].copy()
    e["d"] = pd.to_datetime(e.ts_utc, utc=True).dt.tz_convert("America/Chicago")
    e["k"] = e.variable.map({"wind_generation_mw": "wind", "solar_generation_mw": "solar"})
    rows = []
    f = answer("q783", "In the weeks around the shortest day, how much more of Texas's power comes from the wind than from the sun, against the weeks around the longest day?",
               "", [], rows, [T], "ERCOT's hourly system-wide wind and solar output (MW, an hour each, so MWh), Central days 14 to 28 December against "
               "14 to 28 June, 2023 to 2025; the ratio of the wind's MWh to the sun's.")
    for y in (2023, 2024, 2025):
        for w, mo in (("dec", 12), ("jun", 6)):
            x = e[win(e.d, mo) & (e.d.dt.year == y)]
            ws, ss = x[x.k == "wind"].value.sum(), x[x.k == "solar"].value.sum()
            set_("q783", f, f"{w}{y}_wind_mwh", float(ws)); set_("q783", f, f"{w}{y}_solar_mwh", float(ss))
            set_("q783", f, f"{w}{y}_hours", int((x.k == "wind").sum())); set_("q783", f, f"{w}{y}_wind_over_solar", float(ws / ss))
            rows.append(row(T, "ercot:system", "wind_mwh_window", f"{y}-{mo:02d}-14T00:00:00Z", ws, f"{w}_wind", str(y)))
            rows.append(row(T, "ercot:system", "solar_mwh_window", f"{y}-{mo:02d}-14T00:00:00Z", ss, f"{w}_solar", str(y)))
    A["q783"]["sentence"] = (f"Around the shortest day of 2025 Texas's wind made {f['dec2025_wind_over_solar']:.1f} times what its sun made; around the "
                             f"longest day, {f['jun2025_wind_over_solar']:.1f} times. In December 2023 it was {f['dec2023_wind_over_solar']:.1f} times.")

    # ---------------- q784: the sun's smallest month
    T = "generation_mix_hourly_profile"
    g_ = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    g_ = g_[g_.variable.isin(["solar_mwh", "net_generation_mwh"]) & g_.value.notna()].copy(); g_["k"] = g_.ts_utc.str[:7]
    isos = g_[g_.variable == "net_generation_mwh"].groupby("k").entity.nunique()
    sm = g_.pivot_table(index="k", columns="variable", values="value", aggfunc="sum")
    whole = sorted(isos.index[isos == 7])
    yr = max(y for y in range(2019, 2027) if all(f"{y}-{m_:02d}" in whole for m_ in range(1, 13)))
    last12 = [f"{yr}-{m_:02d}" for m_ in range(1, 13)]
    sh = {k: float(100 * sm.loc[k, "solar_mwh"] / sm.loc[k, "net_generation_mwh"]) for k in last12}
    rows = [row(T, "iso:seven", "solar_share_pct", f"{k}-01T00:00:00Z", sh[k], "share", k) for k in last12]
    f = answer("q784", "In which month does the sun give the lower 48 states their smallest share of power, and how small is it?", "", [], rows, [T],
               "The ERW's mix profile holds the seven ISO grids, not the lower 48: their solar MWh over their net generation, month by month, over the "
               "complete days of each month, in the latest calendar year whose twelve months all hold the seven.")
    lo = min(last12, key=lambda k: (sh[k], k)); hi = max(last12, key=lambda k: (sh[k], k))
    set_("q784", f, "months_all_seven", int(len(whole))); set_("q784", f, "year", int(yr))
    set_("q784", f, "missing_since", ";".join(sorted(k for k in isos.index if k >= f"{yr + 1}-01" and isos[k] < 7)))
    set_("q784", f, "lowest_month", lo); set_("q784", f, "lowest_share_pct", sh[lo]); set_("q784", f, "highest_month", hi); set_("q784", f, "highest_share_pct", sh[hi])
    for k in last12:
        set_("q784", f, f"share_pct_{k}", sh[k])
    for y in range(2019, 2026):
        k = f"{y}-12"
        if k in isos.index and isos[k] == 7:
            set_("q784", f, f"dec_share_pct_{y}", float(100 * sm.loc[k, "solar_mwh"] / sm.loc[k, "net_generation_mwh"]))
            rows.append(row(T, "iso:seven", "solar_share_pct_december", f"{k}-01T00:00:00Z", f[f"dec_share_pct_{y}"], "december", str(y)))
    A["q784"]["sentence"] = (f"Answered in part (the seven ISO grids): in {yr}, the sun's smallest month was {MONTH[int(lo[5:]) - 1]}, {sh[lo]:.1f}% of their power, "
                             f"against {sh[hi]:.1f}% in {MONTH[int(hi[5:]) - 1]}; December {yr}, {sh[f'{yr}-12']:.1f}%, against {f['dec_share_pct_2019']:.1f}% in December 2019.")

    # ================= PB. Other people's Decembers
    # ---------------- q785: Brazil's homes, December against June
    T = "epe_brazil_consumption_monthly"
    b = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    b = b[(b.variable == "consumption") & (b.entity.str.split(":").str[4] == "residencial") & b.value.notna()]
    bm = b.groupby(b.ts_utc.str[:7]).value.sum()
    rows = []
    f = answer("q785", "In Brazil, where Christmas falls in summer, do homes use more electricity in December than in June?", "", [], rows, [T],
               "EPE's monthly consumption of the residential class (captive and free customers, every state), MWh; December against June of the same year, 2011 to 2025.")
    for y in range(2011, 2026):
        d_, j_ = bm[f"{y}-12"], bm[f"{y}-06"]
        set_("q785", f, f"dec_mwh_{y}", float(d_)); set_("q785", f, f"jun_mwh_{y}", float(j_)); set_("q785", f, f"dec_over_jun_pct_{y}", float(100 * (d_ / j_ - 1)))
        rows.append(row(T, "epe:br:residencial", "consumption", f"{y}-12-01T00:00:00Z", d_, "dec", str(y)))
        rows.append(row(T, "epe:br:residencial", "consumption", f"{y}-06-01T00:00:00Z", j_, "jun", str(y)))
    set_("q785", f, "years_dec_above_jun", int(sum(bm[f"{y}-12"] > bm[f"{y}-06"] for y in range(2011, 2026)))); set_("q785", f, "years", 15)
    set_("q785", f, "mean_dec_over_jun_pct", float(sum(100 * (bm[f"{y}-12"] / bm[f"{y}-06"] - 1) for y in range(2011, 2026)) / 15))
    A["q785"]["sentence"] = (f"Yes: Brazil's homes used {f['dec_over_jun_pct_2025']:.1f}% more electricity in December 2025 than in June 2025, and more in "
                             f"December than in June in all {f['years']} years from 2011 (on average {f['mean_dec_over_jun_pct']:.1f}% more).")

    # ---------------- q786: Ireland's months
    T = "cso_ireland_electricity_monthly"
    ir = read(T, usecols=["variable", "ts_utc", "value"]); ir = ir[(ir.variable == "net_electricity_output") & ir.value.notna()]
    im = dict(zip(ir.ts_utc.str[:7], ir.value))
    ys = [y for y in range(2015, 2026) if all(f"{y}-{k:02d}" in im for k in range(1, 13))]
    mean = {k: sum(im[f"{y}-{k:02d}"] for y in ys) / len(ys) for k in range(1, 13)}
    rows = [row(T, "cso:ie", "net_electricity_output_month_mean", f"2025-{k:02d}-01T00:00:00Z", mean[k], "mean", MONTH[k - 1]) for k in range(1, 13)]
    f = answer("q786", "In Ireland, which month uses the most electricity, and how far above the year's lightest month is December?", "", [], rows, [T],
               "CSO's net electricity output (not use: the table holds output), MWh a month, the mean of each calendar month over the whole years 2015 to 2025.")
    hi = max(mean, key=lambda k: (mean[k], -k)); lo = min(mean, key=lambda k: (mean[k], k))
    set_("q786", f, "years_first", int(ys[0])); set_("q786", f, "years_last", int(ys[-1])); set_("q786", f, "years", int(len(ys)))
    set_("q786", f, "highest_month", int(hi)); set_("q786", f, "highest_mwh", float(mean[hi])); set_("q786", f, "lowest_month", int(lo)); set_("q786", f, "lowest_mwh", float(mean[lo]))
    set_("q786", f, "dec_mwh", float(mean[12])); set_("q786", f, "dec_over_lowest_pct", float(100 * (mean[12] / mean[lo] - 1)))
    set_("q786", f, "dec_rank", int(sorted(mean, key=lambda k: -mean[k]).index(12) + 1))
    set_("q786", f, "dec_2025_mwh", float(im["2025-12"])); set_("q786", f, "jun_2025_mwh", float(im["2025-06"]))
    for k in range(1, 13):
        set_("q786", f, f"mean_mwh_m{k:02d}", float(mean[k]))
    A["q786"]["sentence"] = (f"Answered in part (output, not use): December is Ireland's month of the most electricity, {mean[12] / 1e6:.2f} TWh on average in "
                             f"2015 to 2025, {f['dec_over_lowest_pct']:.0f}% above {MONTH[lo - 1]}, the lightest.")

    # ---------------- q787: Belgium's week between Christmas and New Year
    T = "energy_charts_belgium_hourly"
    be = chunks(T, ["entity", "variable", "ts_utc", "value"], lambda c: c[(c.entity == "energy_charts:be:load") & (c.variable == "load") & c.value.notna()])
    be["d"] = pd.to_datetime(be.ts_utc, utc=True).dt.tz_convert("Europe/Brussels")
    be = be[(be.d.dt.month == 12) & ((be.d.dt.day <= 7) | (be.d.dt.day >= 25))].copy()
    be["w"] = (be.d.dt.day <= 7).map({True: "first", False: "xmas"}); be["y"] = be.d.dt.year
    gm = be.groupby(["y", "w"]).value.agg(["mean", "size"])
    rows = []
    f = answer("q787", "In Belgium, how much less electricity is used in the week between Christmas and New Year than in the first week of December?", "", [], rows, [T],
               "Energy-Charts' hourly load for Belgium, MW; the mean of 25 to 31 December against 1 to 7 December, Brussels days, 2020 to 2025.")
    drops = []
    for y in range(2020, 2026):
        a_, b_ = gm.loc[(y, "first"), "mean"], gm.loc[(y, "xmas"), "mean"]
        set_("q787", f, f"first_week_mw_{y}", float(a_)); set_("q787", f, f"xmas_week_mw_{y}", float(b_))
        set_("q787", f, f"hours_first_{y}", int(gm.loc[(y, "first"), "size"])); set_("q787", f, f"hours_xmas_{y}", int(gm.loc[(y, "xmas"), "size"]))
        set_("q787", f, f"drop_pct_{y}", float(100 * (1 - b_ / a_))); drops.append(float(100 * (1 - b_ / a_)))
        rows.append(row(T, "energy_charts:be:load", "load_mean_week", f"{y}-12-01T00:00:00Z", a_, "first", str(y)))
        rows.append(row(T, "energy_charts:be:load", "load_mean_week", f"{y}-12-25T00:00:00Z", b_, "xmas", str(y)))
    set_("q787", f, "mean_drop_pct", sum(drops) / len(drops)); set_("q787", f, "largest_drop_year", 2020 + max(range(6), key=lambda i: (drops[i], -i)))
    A["q787"]["sentence"] = (f"Belgium used {f['drop_pct_2025']:.1f}% less electricity in the week between Christmas and New Year 2025 than in the first week of "
                             f"December; {f['mean_drop_pct']:.1f}% less on average in 2020 to 2025, most in {f['largest_drop_year']} ({f['drop_pct_2023']:.1f}%).")

    # ---------------- q788: ERCOT's four coincident peaks
    T = "ercot_4cp_intervals"
    cp = read(T, usecols=["value", "x_year", "x_month", "x_interval_local", "ts_utc"])
    cp["mo"] = cp.x_month.astype(str).str[5:7].astype(int)
    rows = [row(T, "ercot:system", "cp4_load_mw", r.ts_utc, r.value, "cp", r.x_interval_local) for r in cp.itertuples()]
    f = answer("q788", "In Texas, which months hold the peaks that set big users' transmission bills, and has a winter month ever held one?", "", [], rows, [T],
               "ERCOT's Four Coincident Peak calculations: the interval of each month that ERCOT names, with its load; the years held, 2018 to 2025 less 2021.")
    mc = cp.mo.value_counts()
    set_("q788", f, "intervals", int(len(cp))); set_("q788", f, "years", int(cp.x_year.nunique()))
    for k in range(1, 13):
        set_("q788", f, f"intervals_month_{k:02d}", int(mc.get(k, 0)))
    set_("q788", f, "winter_intervals", int(sum(mc.get(k, 0) for k in (12, 1, 2))))
    t = cp.loc[cp.value.idxmax()]
    set_("q788", f, "highest_mw", float(t.value)); set_("q788", f, "highest_interval_local", t.x_interval_local)
    hr = cp.x_interval_local.str[11:13].value_counts()
    set_("q788", f, "intervals_hour_16", int(hr.get("16", 0))); set_("q788", f, "intervals_hour_17", int(hr.get("17", 0)))
    for r in cp[cp.x_year == 2025].itertuples():
        set_("q788", f, f"y2025_{str(r.x_month)[5:7]}_mw", float(r.value))
    A["q788"]["sentence"] = (f"All {f['intervals']} of the peaks held ({f['years']} years) fell in June to September, {f['intervals_month_06']} in each month; none in winter. "
                             f"The highest, {f['highest_mw']:,.0f} MW, was in the 15 minutes ending {t.x_interval_local[11:]} Central time on {t.x_interval_local[:10]}.")

    # ================= PC. Markets at the year's end
    # ---------------- q789: below the hub
    T = "node_basis_summary"
    nb = read(T, usecols=["ts_utc", "value", "x_market", "x_class", "x_stat"]); nb = nb[(nb.x_market == "dam") & nb.value.notna()].copy()
    nb["mo"] = nb.ts_utc.str[:7]
    v = {(r.x_class, r.x_stat, r.mo): float(r.value) for r in nb.itertuples()}
    months = sorted({k[2] for k in v if k[1] == "basis_p10"})
    allp = {mo: v[("all", "basis_p10", mo)] for mo in months if ("all", "basis_p10", mo) in v}
    rows = [row(T, "ercot:HB_HUBAVG", "dam_all_basis_p10", f"{mo}-01T00:00:00Z", allp[mo], "p10", mo) for mo in months]
    f = answer("q789", "Where in Texas did power sell furthest below the hub price over the latest year held?", "", [], rows, [T],
               "Answered in part: the table holds the spread of ERCOT's settlement points' basis to the hub average by month and class, not the points "
               "by name. The 10th percentile of the points' monthly mean daily basis (USD/MWh), day-ahead, October 2025 to October 2026.")
    lo = min(allp, key=lambda k: (allp[k], k))
    set_("q789", f, "months", int(len(months))); set_("q789", f, "first_month", months[0]); set_("q789", f, "last_month", months[-1])
    set_("q789", f, "all_p10_lowest_month", lo); set_("q789", f, "all_p10_lowest", allp[lo]); set_("q789", f, "all_p10_mean", sum(allp.values()) / len(allp))
    set_("q789", f, "all_p50_mean", sum(v[("all", "basis_p50", mo)] for mo in allp) / len(allp))
    cls = ["gas", "solar", "storage", "wind", "zone"]
    m10 = {}
    for c_ in cls:
        x = [v[(c_, "basis_p10", mo)] for mo in months if (c_, "basis_p10", mo) in v]
        m10[c_] = sum(x) / len(x); set_("q789", f, f"{c_}_p10_mean", m10[c_])
    set_("q789", f, "class_lowest_p10", min(cls, key=lambda c_: (m10[c_], c_))); set_("q789", f, "points_last_month", v[("all", "points", months[-1])])
    A["q789"]["sentence"] = (f"Answered in part (no point is named): over October 2025 to October 2026 the tenth of ERCOT's points furthest below the hub sat "
                             f"${-f['all_p10_mean']:.2f} a MWh or more below it in the average month, ${-allp[lo]:.2f} in {MONTH[int(lo[5:]) - 1]} {lo[:4]}; "
                             f"wind's points the furthest (${-m10['wind']:.2f}).")

    # ---------------- q790: Texas's cheapest day for reserves
    T = "ercot_as_prices_daily"
    HOL = {"2025-01-01", "2025-01-20", "2025-02-17", "2025-05-26", "2025-06-19", "2025-07-04", "2025-09-01", "2025-10-13", "2025-11-11",
           "2025-11-27", "2025-12-25", "2025-12-24", "2025-12-31"}
    a_ = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    a_ = a_[(a_.variable == "mcpc_dam_mean") & (a_.ts_utc.str[:4] == "2025") & a_.value.notna()].copy()
    a_["d"] = a_.ts_utc.str[:10]; a_["p"] = a_.entity.str.split(":").str[1]
    pv = a_.pivot_table(index="d", columns="p", values="value", aggfunc="first")
    P = ["ECRS", "NSPIN", "REGDN", "REGUP", "RRS"]
    full = pv[P].dropna().sum(axis=1)
    od = sorted(full.index, key=lambda d: (full[d], d)); lo = od[0]
    rows = [row(T, "ercot:all_five", "mcpc_dam_mean_sum", f"{d}T00:00:00Z", full[d], "cheapest", d) for d in od[:10]] + \
           [row(T, "ercot:all_five", "mcpc_dam_mean_sum", "2025-12-25T00:00:00Z", full["2025-12-25"], "christmas", "2025-12-25")]
    f = answer("q790", "On which day of 2025 was Texas's reserve power cheapest, and was it a holiday?", "", [], rows, [T],
               "ERCOT's day-ahead clearing prices for its five reserve products (USD/MW-hour), each day's mean over its hours, summed over the five; "
               "holidays: the federal holidays of 2025 with Christmas Eve and New Year's Eve.")
    set_("q790", f, "days_all_five", int(len(full))); set_("q790", f, "cheapest_day", lo); set_("q790", f, "cheapest_sum", float(full[lo]))
    set_("q790", f, "cheapest_is_holiday", lo in HOL); set_("q790", f, "cheapest_weekday", _dt.date.fromisoformat(lo).strftime("%A"))
    set_("q790", f, "christmas_rank", int(od.index("2025-12-25") + 1)); set_("q790", f, "christmas_sum", float(full["2025-12-25"]))
    set_("q790", f, "median_sum", float(full.median())); set_("q790", f, "holidays_in_cheapest_10", int(sum(1 for d in od[:10] if d in HOL)))
    for p in P:
        x = pv[p].dropna(); dp = min(x.index, key=lambda d: (x[d], d))
        set_("q790", f, f"{p}_cheapest_day", dp); set_("q790", f, f"{p}_cheapest", float(x[dp]))
    A["q790"]["sentence"] = (f"Sunday 5 January 2025, no holiday: the five reserves together cleared at ${f['cheapest_sum']:.2f} a MW-hour, against a median day's "
                             f"${f['median_sum']:.2f}; Christmas Day was the {f['christmas_rank']}th cheapest day (${f['christmas_sum']:.2f}), and no holiday was among the ten cheapest.")
    assert lo == "2025-01-05"

    # ---------------- q791: congestion in December 2025
    T = "price_congestion_monthly"
    pc = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    pc = pc[(pc.variable == "congestion_mean") & (pc.ts_utc.str[:4] == "2025") & pc.value.notna()].copy(); pc["mo"] = pc.ts_utc.str[:7]
    rows = []
    f = answer("q791", "In which grid did congestion add the most to the price of power in December 2025, against its average month?", "", [], rows, [T],
               "Answered in part: the table holds SPP's two hubs and CAISO's seven points. The day-ahead price's congestion part (USD/MWh), the mean "
               "of December 2025 against the mean of 2025's twelve months.")
    d_ = {}
    for e_, x in pc.groupby("entity"):
        x = dict(zip(x.mo, x.value))
        if "2025-12" in x and len(x) == 12:
            k = e_.split(":")[1]; mn = sum(x.values()) / 12
            set_("q791", f, f"dec_{k}", float(x["2025-12"])); set_("q791", f, f"year_mean_{k}", float(mn)); d_[e_] = x["2025-12"] - mn
            rows.append(row(T, e_, "congestion_mean", "2025-12-01T00:00:00Z", x["2025-12"], "dec", k))
            rows.append(row(T, e_, "congestion_mean_year", "2025-01-01T00:00:00Z", mn, "year", k))
    t = max(d_, key=lambda e_: (d_[e_], e_)); b_ = min(d_, key=lambda e_: (d_[e_], e_))
    set_("q791", f, "points", int(len(d_))); set_("q791", f, "top", t.split(":")[1]); set_("q791", f, "top_dec_minus_mean", float(d_[t]))
    set_("q791", f, "bottom", b_.split(":")[1]); set_("q791", f, "bottom_dec_minus_mean", float(d_[b_]))
    A["q791"]["sentence"] = (f"Answered in part (SPP and CAISO): at SPP's North hub congestion moved December 2025's price ${f['top_dec_minus_mean']:.2f} a MWh above its "
                             f"average month (from ${-f['year_mean_SPPNORTH_HUB']:.2f} below to about even); at PG&E's point, ${-f['bottom_dec_minus_mean']:.2f} below.")
    assert t == "spp:SPPNORTH_HUB" and b_ == "caiso:DLAP_PGAE-APND"

    # ---------------- q792: LNG export applications
    T = "doe_lng_export_applications"
    ln = read(T, usecols=["entity_id", "status", "x_section"]); ln["yy"] = ln.entity_id.str.split(":").str[1].str[:2]
    yc = ("20" + ln.yy).value_counts()
    rows = [row(T, "doe_lng:all", "applications_filed", f"{y}-01-01T00:00:00Z", n, "filed", y) for y, n in sorted(yc.items())]
    f = answer("q792", "How many applications to export liquefied natural gas did the Department of Energy receive in 2026, against 2025?", "", [], rows, [T],
               "DOE's Summary of LNG Export Applications as of 30 September 2026: one row an application; the year filed is the docket number's first two "
               "digits. 2026 is January to September at most.")
    set_("q792", f, "applications", int(len(ln)))
    for k in ("2024", "2025", "2026"):
        set_("q792", f, f"filed_{k}", int(yc.get(k, 0))); set_("q792", f, f"filed_{k}_lower48", int(((ln.yy == k[2:]) & (ln.x_section == "lower48")).sum()))
    top = max(yc.index, key=lambda k: (yc[k], k))
    set_("q792", f, "busiest_year", top); set_("q792", f, "busiest_year_count", int(yc[top]))
    set_("q792", f, "filed_2026_active", int(((ln.yy == "26") & (ln.status == "active")).sum())); set_("q792", f, "filed_2026_planned", int(((ln.yy == "26") & (ln.status == "planned")).sum()))
    A["q792"]["sentence"] = (f"{f['filed_2026']} applications filed in 2026 (to 30 September), against {f['filed_2025']} in 2025 and {f['filed_2024']} in 2024; "
                             f"{f['filed_2026_lower48']} of 2026's are long-term exports from the lower 48. The busiest year held is {top}, {f['busiest_year_count']}.")

    # ---------------- q793: the queues in 2025
    T = "interconnection_queue_summary"
    iq = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    p_ = iq.entity.str.split(":")
    iq = iq[(p_.str[2] == "all") & (p_.str[1] != "us") & iq.variable.isin(["mw_entered", "requests_entered"]) & iq.value.notna()].copy()
    iq["g"] = iq.entity.str.split(":").str[1]; iq["y"] = iq.ts_utc.str[:4]
    v = {(r.g, r.variable, r.y): float(r.value) for r in iq.itertuples()}
    gs = sorted(iq.g.unique())
    rows = [row(T, f"queue:{g}:all", "mw_entered", f"{y}-01-01T00:00:00Z", v.get((g, "mw_entered", y), 0.0), y, g) for g in gs for y in ("2024", "2025")]
    f = answer("q793", "Which grid operator's queue of projects waiting to connect grew the most over the latest year held?", "", [], rows, [T],
               "Answered in part: Berkeley Lab's Queued Up (2026 edition) as the ERW sums it gives the MW of requests entered each year, the newest 2025, "
               "not the change in a queue's size. Nine grids (the US total left out).")
    set_("q793", f, "grids", int(len(gs)))
    for g in gs:
        set_("q793", f, f"{g}_mw_2025", v.get((g, "mw_entered", "2025"), 0.0)); set_("q793", f, f"{g}_mw_2024", v.get((g, "mw_entered", "2024"), 0.0))
        set_("q793", f, f"{g}_requests_2025", v.get((g, "requests_entered", "2025"), 0.0))
    t = max(gs, key=lambda g: (v.get((g, "mw_entered", "2025"), 0.0), g))
    ch = {g: v.get((g, "mw_entered", "2025"), 0.0) - v.get((g, "mw_entered", "2024"), 0.0) for g in gs}
    c_ = max(gs, key=lambda g: (ch[g], g))
    set_("q793", f, "top", t); set_("q793", f, "top_mw_2025", v[(t, "mw_entered", "2025")]); set_("q793", f, "top_rise", c_); set_("q793", f, "top_rise_mw", ch[c_])
    set_("q793", f, "total_mw_2025", sum(v.get((g, "mw_entered", "2025"), 0.0) for g in gs)); set_("q793", f, "total_mw_2024", sum(v.get((g, "mw_entered", "2024"), 0.0) for g in gs))
    NM = {"miso": "MISO", "spp": "SPP", "pjm": "PJM", "ercot": "ERCOT", "caiso": "CAISO", "west": "the West outside CAISO", "southeast": "the Southeast",
          "nyiso": "New York", "isone": "New England"}
    A["q793"]["sentence"] = (f"Answered in part (requests entered, not the queue's size): {NM[t]} took the most in 2025, {f['top_mw_2025'] / 1e3:,.1f} GW; "
                             f"{NM[c_]} rose the most on 2024, by {f['top_rise_mw'] / 1e3:,.1f} GW. All nine: {f['total_mw_2025'] / 1e3:,.0f} GW, against {f['total_mw_2024'] / 1e3:,.0f} GW.")

    # ---------------- q794: refused as asked (costs, not earnings)
    T = "battery_sourced_ranges"
    br = read(T, usecols=["entity", "variable", "value", "x_case"])
    br = br[br.entity.str.startswith("nlr_atb_2025:utility_battery_4h:") & (br.variable == "capex") & br.value.notna()]
    cv = dict(zip(br.x_case, br.value))
    rows = [row(T, f"nlr_atb_2025:utility_battery_4h:{k}", "capex", "2025-01-01T00:00:00Z", cv[k], k, k) for k in ("low", "mid", "high")]
    f = answer("q794", "How far apart are the published estimates of what a battery earns in a year?", "", [], rows, [T],
               "The table holds NLR's 2025 ATB cases of a battery's costs and assumptions, not its earnings: the 4-hour utility battery's capital cost "
               "(USD/kW, 2023 dollars) in the Advanced, Moderate and Conservative cases.")
    for k in ("low", "mid", "high"):
        set_("q794", f, f"capex_4h_{k}", float(cv[k]))
    set_("q794", f, "high_over_low", float(cv["high"] / cv["low"]))
    A["q794"]["sentence"] = (f"Refused as asked: the ERW holds published cases of a battery's costs, not of what it earns. Its capital cost, for a 4-hour battery in 2025, "
                             f"runs from ${cv['low']:,.0f} to ${cv['high']:,.0f} a kW in NLR's cases ({f['high_over_low']:.2f} times).")

    # ================= PD. Maps, links and the ERW's own tools
    T = "eia_county_region"
    cr = read(T, usecols=["entity_id", "name", "x_state", "x_bas"])
    cr["b"] = cr.x_bas.fillna("").map(lambda s_: sorted(set(_re.findall(r"([A-Z0-9]+) \(", s_))))
    cr["bl"] = cr.x_bas.fillna("").map(lambda s_: _re.findall(r"([A-Z0-9]+) \(", s_))
    # ---------------- q795: the state split among the most grids
    sb = cr.groupby("x_state").b.agg(lambda x: set().union(*x))
    n_ = sb.map(len)
    rows = [row(T, f"state:{s_}", "balancing_authorities", "2025-01-01T00:00:00Z", n_[s_], "n", s_) for s_ in sb.index]
    f = answer("q795", "Which state is split among the most grids (balancing authorities)?", "", [], rows, [T, "ba_boundaries"],
               "A county is in a balancing authority when EIA-861 (2025) lists a utility of that authority in it; a state's authorities are those of all its "
               "counties. ba_boundaries is not needed for the count (its polygons are by authority).")
    od = sorted(sb.index, key=lambda k: (-n_[k], k))
    set_("q795", f, "states", int(len(sb))); set_("q795", f, "top", od[0]); set_("q795", f, "top_bas", int(n_[od[0]]))
    set_("q795", f, "second", od[1]); set_("q795", f, "second_bas", int(n_[od[1]])); set_("q795", f, "states_one_ba", int((n_ == 1).sum()))
    set_("q795", f, "median_bas", float(n_.median())); set_("q795", f, "counties_without_ba", int((cr.bl.map(len) == 0).sum()))
    A["q795"]["sentence"] = (f"Florida: its counties lie in {f['top_bas']} balancing authorities, then Washington, {f['second_bas']}; the median state, "
                             f"{f['median_bas']:.0f}, and {f['states_one_ba']} states lie in one alone.")
    assert od[0] == "FL" and od[1] == "WA"

    # ---------------- q796: the most-linked grid
    T = "grid_network_links"
    gl = read(T, usecols=["ba", "x_to_ba"])
    pr = {(min(a, b), max(a, b)) for a, b in zip(gl.ba.str.upper(), gl.x_to_ba.str.upper())}
    deg = pd.Series([x for p in pr for x in p]).value_counts()
    od = sorted(deg.index, key=lambda k: (-deg[k], k))
    rows = [row(T, f"eia930:{k}", "links", "2026-11-15T00:00:00Z", deg[k], "links", k) for k in od]
    f = answer("q796", "In the ERW's map of the grids, which grid has the most links to others, and how many?", "", [], rows, [T, "grid_network_nodes"],
               "The ERW's grid network: a link is a pair of balancing authorities with flows reported in the week held (15 to 22 November 2026); "
               "EIA's regions and country totals are not in it. grid_network_nodes adds nothing to the count.")
    set_("q796", f, "links", int(len(pr))); set_("q796", f, "grids", int(len(deg))); set_("q796", f, "top", od[0]); set_("q796", f, "top_links", int(deg[od[0]]))
    set_("q796", f, "second", od[1]); set_("q796", f, "second_links", int(deg[od[1]])); set_("q796", f, "grids_one_link", int((deg == 1).sum()))
    set_("q796", f, "median_links", float(deg.median()))
    A["q796"]["sentence"] = (f"Bonneville (BPAT): {f['top_links']} links to other grids, then California's ISO, {f['second_links']}; {f['links']} links among "
                             f"{f['grids']} grids, a median of {f['median_links']:.0f} each.")
    assert od[0] == "BPAT" and od[1] == "CISO"

    # ---------------- q797: refused as asked (no state)
    T = "resource_layer_features"
    rl = chunks(T, ["x_layer", "x_kind", "geo"], lambda c: c)
    lay = rl.x_layer.value_counts(); kd = rl.x_kind.value_counts()
    rows = [row(T, f"resource:{k}", "rows", "", lay[k], "layer", k) for k in lay.index]
    f = answer("q797", "Which state holds the most of the energy resources the ERW maps, and of which kind are most of them?", "", [], rows, [T],
               "The table carries no state: geo is US on every row. The rows of each layer and kind.")
    set_("q797", f, "rows", int(len(rl))); set_("q797", f, "geos", int(rl.geo.nunique())); set_("q797", f, "layers", int(len(lay)))
    for k in lay.index:
        set_("q797", f, f"layer_{k}", int(lay[k]))
    set_("q797", f, "grid_cells", int(kd["grid cell"])); set_("q797", f, "sites", int(kd["site"]))
    set_("q797", f, "top_layer", max(lay.index, key=lambda k: (lay[k], k)))
    A["q797"]["sentence"] = (f"Refused as asked: the ERW's resource map gives no state for its {f['rows']:,} cells, sites and areas. Of its {f['layers']} layers, "
                             f"{f['grid_cells']:,} rows are grid cells of the sun and the wind; {f['sites']:,} are sites.")

    # ---------------- q798: refused as asked (no links between stories)
    T = "attention_story_links"
    at = read(T, usecols=["event_date", "week", "sector", "opposition"])
    w = at.week.str[:10].value_counts(); tw = max(w.index, key=lambda k: (w[k], k))
    en = at[at.sector != "not_energy"]; sc = en.sector.value_counts(); ts = max(sc.index, key=lambda k: (sc[k], k))
    rows = [row(T, f"week:{k}", "stories", f"{k}T00:00:00Z", w[k], "week", k) for k in sorted(w.index)]
    f = answer("q798", "Which energy story of the autumn did the most other stories link to?", "", [], rows, [T],
               "The table links each story to its classification (sector, place, opposition, tone), not one story to another. The stories classified, "
               "their weeks and sectors.")
    set_("q798", f, "stories", int(len(at))); set_("q798", f, "top_week", tw); set_("q798", f, "top_week_stories", int(w[tw]))
    set_("q798", f, "energy_stories", int(len(en))); set_("q798", f, "top_sector", ts); set_("q798", f, "top_sector_stories", int(sc[ts]))
    set_("q798", f, "opposition_stories", int((at.opposition.astype(str).str.lower() == "true").sum()))
    set_("q798", f, "first", at.event_date.min()[:10]); set_("q798", f, "last", at.event_date.max()[:10])
    A["q798"]["sentence"] = (f"Refused as asked: the table links stories to their classification, not to each other. Of its {f['stories']:,} stories "
                             f"(5 October to 17 November 2026), {f['energy_stories']:,} are about energy; oil and LNG the most, {f['top_sector_stories']:,}.")

    # ---------------- q799: refused as asked (no temperature)
    T = "forecast_tool_parameters"
    fp = read(T, usecols=["variable", "value", "x_technology", "x_place"]); fp = fp[(fp.variable == "location_variation") & fp.value.notna()]
    v = sorted(zip(fp.value.astype(float), fp.x_technology, fp.x_place))
    hi, lo = max(v), min(v)
    rows = [row(T, f"forecast:eia_capex:{t_}:{p_}", "location_variation", "", x_, t_, p_) for x_, t_, p_ in (lo, hi)]
    f = answer("q799", "In the ERW's forecast tool, for which grid does the temperature move demand the most?", "", [], rows, [T],
               "The table holds capital costs, their location factors, JEDI's taxable shares and the gas plant's fuel defaults; no term ties demand to "
               "temperature. The highest and lowest of EIA's location factors for capital cost.")
    set_("q799", f, "location_factors", int(len(v)))
    set_("q799", f, "highest", hi[0]); set_("q799", f, "highest_technology", hi[1]); set_("q799", f, "highest_place", hi[2])
    set_("q799", f, "lowest", lo[0]); set_("q799", f, "lowest_technology", lo[1]); set_("q799", f, "lowest_place", lo[2])
    set_("q799", f, "places", int(fp.x_place.nunique())); set_("q799", f, "technologies", int(fp.x_technology.nunique()))
    A["q799"]["sentence"] = (f"Refused as asked: the forecast tool's parameters hold no temperature. Its location factors for building cost run from "
                             f"{lo[0]:.2f} (Houston) to {hi[0]:.2f} (New York City) times the national cost.")
    assert hi[2] == "ny_new_york" and lo[2] == "tx_houston"

    # ---------------- q800: the authority in the most counties, the county in the most authorities
    T = "eia_county_region"
    nb_ = pd.Series([x for b_ in cr.b for x in b_]).value_counts()
    od = sorted(nb_.index, key=lambda k: (-nb_[k], k))
    mx = int(cr.b.map(len).max()); tops = sorted(f"{r.name}, {r.x_state}" for r in cr.itertuples() if len(r.b) == mx)
    rows = [row(T, f"eia930:{k}", "counties", "2025-01-01T00:00:00Z", nb_[k], "counties", k) for k in od[:10]] + \
           [row(T, r.entity_id, "balancing_authorities", "2025-01-01T00:00:00Z", len(r.b), "county", f"{r.name}, {r.x_state}") for r in cr.itertuples() if len(r.b) == mx]
    f = answer("q800", "Which state's balancing authorities cover the most counties, and which county lies in the most?", "", [], rows, [T, "ba_boundaries"],
               "Read as: which balancing authority lies in the most counties, and which county in the most authorities. A county is in an authority when "
               "EIA-861 (2025) lists a utility of it there.")
    set_("q800", f, "top_ba", od[0]); set_("q800", f, "top_ba_counties", int(nb_[od[0]])); set_("q800", f, "second_ba", od[1]); set_("q800", f, "second_ba_counties", int(nb_[od[1]]))
    set_("q800", f, "most_bas_in_a_county", mx); set_("q800", f, "counties_with_most", int(len(tops))); set_("q800", f, "first_county_with_most", tops[0])
    set_("q800", f, "counties", int(len(cr))); set_("q800", f, "counties_shared", int((cr.b.map(len) > 1).sum()))
    A["q800"]["sentence"] = (f"MISO lies in the most counties, {f['top_ba_counties']}, then SPP, {f['second_ba_counties']}; the counties in the most authorities, "
                             f"{mx} each, are {' and '.join(tops)}. {f['counties_shared']:,} of {f['counties']:,} counties lie in more than one.")
    assert od[:2] == ["MISO", "SWPP"]
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_ap.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAP.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
