"""Chain 920, Part AU, route 1: answer the twenty questions of questions_au.md (q881 to q900) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q881.csv to q900.csv,
their .py and .do files, and answersAU.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_au.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(881, 901)]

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


YRS = ("2025", "2026")


def main():
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def chunks(T, cols, keep):
        return pd.concat([keep(ch) for ch in read(T, usecols=cols, chunks=True)])

    def pc(a, b):
        return float(100 * (a / b - 1))

    def local(s, hours):
        """ts_utc strings moved by hours (negative: a local clock), as 'YYYY-MM-DDTHH:MM'."""
        return (pd.to_datetime(s.str[:16], format="%Y-%m-%dT%H:%M") + pd.Timedelta(hours=hours)).dt.strftime("%Y-%m-%dT%H:%M")

    # ================= AU1. Christmas week, as forecast
    # ---------------- q881
    T = "weather_forecast_issued_hourly"
    w = read(T, usecols=["entity", "variable", "ts_utc", "value", "vintage"])
    w = w[w.variable.isin(["temperature_f_lead5d", "temperature_f_lead1d"]) & w.value.notna() & (w.ts_utc.str[:10] >= "2026-12-01") & (w.ts_utc.str[:10] <= "2026-12-16")].copy()
    w["c"] = w.entity.str[4:]; w["t"] = w.ts_utc.str[:13]; w["lead"] = w.variable.str[-2]
    w = w.sort_values("vintage").drop_duplicates(["c", "t", "lead"], keep="last")
    pv = w.pivot_table(index=["c", "t"], columns="lead", values="value", aggfunc="last").dropna().reset_index()
    pv["d"] = pv["1"] - pv["5"]; pv["ad"] = pv.d.abs()
    rows = []
    f = answer("q881", "How much did the forecast temperature for a December day in the grid's cities change between the earliest forecast held and the latest?",
               "", [], rows, [T],
               "In part: the National Weather Service's issues are kept from 26 November 2026 only, at one airport for each of seven grids. The change from "
               "the forecast made five days ahead to the one made a day ahead, for the same hour, forecast hours of 1 to 16 December 2026 (UTC), the latest "
               "issue of each lead.")
    for c_, g in pv.groupby("c"):
        set_("q881", f, f"{c_}_hours", int(len(g))); set_("q881", f, f"{c_}_mean_abs_change_f", float(g.ad.mean()))
        set_("q881", f, f"{c_}_mean_change_f", float(g.d.mean())); set_("q881", f, f"{c_}_over_5f", int((g.ad > 5).sum()))
        rows.append(row(T, f"nws:{c_}", "temperature_f_lead1d less lead5d", "2026-12-01T00:00:00Z", float(g.ad.mean()), "airport", f"{c_} mean absolute change, F"))
    set_("q881", f, "cities", int(pv.c.nunique())); set_("q881", f, "mean_abs_change_f", float(pv.ad.mean())); set_("q881", f, "hours", int(len(pv)))
    set_("q881", f, "share_over_5f_pct", float(100 * (pv.ad > 5).mean()))
    big = pv.sort_values(["ad", "c", "t"]).iloc[-1]
    set_("q881", f, "largest_change_f", float(big.d)); set_("q881", f, "largest_city", big.c); set_("q881", f, "largest_hour", big.t)
    m = pv.groupby("c").ad.mean(); set_("q881", f, "most_changed_city", max(m.index, key=lambda c_: (m[c_], c_)))
    A["q881"]["sentence"] = (f"In part (forecasts are kept from 26 November 2026, at seven airports): for the hours of 1 to 16 December 2026, the forecast made a "
                             f"day ahead differed from the one made five days ahead by {f['mean_abs_change_f']:.1f}°F on average, and by more than 5°F in "
                             f"{f['share_over_5f_pct']:.0f}% of hours; Oklahoma City's forecasts moved most, by {f['KOKC_mean_abs_change_f']:.1f}°F, "
                             f"and once by {f['largest_change_f']:.1f}°F.")
    assert f["most_changed_city"] == "KOKC" and f["largest_city"] == "KOKC"

    # ---------------- q882
    T = "ercot_wind_solar_forecast"
    e = read(T, usecols=["entity", "variable", "ts_utc", "value"]); e = e[e.value.notna()].copy()
    e["t"] = e.ts_utc.str[:13]; e["ld"] = local(e.ts_utc, -6).str[:10]
    pv = e.pivot_table(index=["t", "ld"], columns="variable", values="value", aggfunc="last").reset_index()
    fu = pv[(pv.ld >= "2026-12-17")].dropna(subset=["wind_forecast_24h_mw", "solar_forecast_24h_mw"]).copy()
    ac = pv[(pv.ld >= "2026-12-01") & (pv.ld <= "2026-12-15")].dropna(subset=["wind_actual_mw", "solar_actual_mw"]).copy()
    fu["s"] = fu.wind_forecast_24h_mw + fu.solar_forecast_24h_mw; ac["s"] = ac.wind_actual_mw + ac.solar_actual_mw
    rows = []
    f = answer("q882", "How much wind and solar power does ERCOT's latest forecast expect in the days before Christmas, against the first half of December?",
               "", [], rows, [T],
               "ERCOT's forecast a day ahead (the newest posting a day before each hour), the hours held from 17 December 2026 (Central), wind and solar "
               "together, against their actual output of 1 to 15 December 2026.")
    set_("q882", f, "forecast_hours", int(len(fu))); set_("q882", f, "forecast_first_hour", fu.t.min()); set_("q882", f, "forecast_last_hour", fu.t.max())
    set_("q882", f, "forecast_mean_mw", float(fu.s.mean())); set_("q882", f, "forecast_min_mw", float(fu.s.min())); set_("q882", f, "forecast_max_mw", float(fu.s.max()))
    set_("q882", f, "forecast_wind_mean_mw", float(fu.wind_forecast_24h_mw.mean())); set_("q882", f, "forecast_solar_mean_mw", float(fu.solar_forecast_24h_mw.mean()))
    set_("q882", f, "forecast_min_hour", fu.sort_values(["s", "t"]).iloc[0].t)
    set_("q882", f, "actual_hours", int(len(ac))); set_("q882", f, "actual_mean_mw", float(ac.s.mean())); set_("q882", f, "actual_min_mw", float(ac.s.min()))
    set_("q882", f, "actual_max_mw", float(ac.s.max())); set_("q882", f, "actual_wind_mean_mw", float(ac.wind_actual_mw.mean()))
    set_("q882", f, "change_pct", pc(f["forecast_mean_mw"], f["actual_mean_mw"]))
    bo = ac.dropna(subset=["wind_forecast_24h_mw"])
    set_("q882", f, "dec_wind_hours_both", int(len(bo))); set_("q882", f, "dec_wind_mae_mw", float((bo.wind_forecast_24h_mw - bo.wind_actual_mw).abs().mean()))
    for _, r in fu.iterrows():
        rows.append(row(T, "ercot:SYSTEM", "wind_forecast_24h_mw + solar_forecast_24h_mw", r.t + ":00:00Z", r.s, "hour", "forecast"))
    A["q882"]["sentence"] = (f"ERCOT's day-ahead forecast for the {f['forecast_hours']} hours held from 17 December 2026 expects wind and solar to give "
                             f"{f['forecast_mean_mw']:,.0f} MW on average, {f['change_pct']:.0f}% more than the {f['actual_mean_mw']:,.0f} MW they gave from 1 to 15 "
                             f"December; the lowest forecast hour is {f['forecast_min_mw']:,.0f} MW.")

    # ---------------- q883
    T = "spp_mtlf_hourly"
    s = chunks(T, ["entity", "variable", "ts_utc", "value", "vintage"], lambda ch: ch[(ch.entity == "spp:SPP") & ch.value.notna() & (ch.ts_utc >= "2025-11-30")])
    s["t"] = s.ts_utc.str[:13]; s["ld"] = local(s.ts_utc, -6).str[:10]
    s = s.sort_values("vintage").drop_duplicates(["variable", "t"], keep="last")
    fc = s[(s.variable == "load_forecast_mtlf_mw") & (s.ld >= "2026-12-16") & (s.ld <= "2026-12-22")]
    ac = s[s.variable == "load_actual_mw"]
    rows = []
    f = answer("q883", "What peak demand does SPP forecast for the week before Christmas 2026, against the peaks of the first half of December?",
               "", [], rows, [T],
               "SPP's mid-term load forecast for its footprint, the latest issue for each hour of 16 to 22 December 2026 (Central), against its actual "
               "load of 1 to 15 December 2026, and of 16 to 22 and 1 to 15 December 2025.")
    top = fc.sort_values(["value", "t"]).iloc[-1]
    set_("q883", f, "forecast_hours", int(len(fc))); set_("q883", f, "forecast_peak_mw", float(top.value)); set_("q883", f, "forecast_peak_hour", top.t)
    set_("q883", f, "forecast_issue_of_peak", top.vintage); set_("q883", f, "forecast_last_hour", fc.t.max())
    for nm, (a, b) in (("dec26", ("2026-12-01", "2026-12-15")), ("xmas25", ("2025-12-16", "2025-12-22")), ("dec25", ("2025-12-01", "2025-12-15"))):
        z = ac[(ac.ld >= a) & (ac.ld <= b)]; tp = z.sort_values(["value", "t"]).iloc[-1]
        set_("q883", f, f"{nm}_hours", int(len(z))); set_("q883", f, f"{nm}_peak_mw", float(tp.value)); set_("q883", f, f"{nm}_peak_hour", tp.t)
        rows.append(row(T, "spp:SPP", "load_actual_mw", tp.ts_utc, tp.value, "peak hour", nm))
    set_("q883", f, "forecast_vs_dec26_pct", pc(f["forecast_peak_mw"], f["dec26_peak_mw"])); set_("q883", f, "forecast_vs_xmas25_pct", pc(f["forecast_peak_mw"], f["xmas25_peak_mw"]))
    for _, r in fc.iterrows():
        rows.append(row(T, "spp:SPP", "load_forecast_mtlf_mw", r.ts_utc, r.value, "hour", f"issued {r.vintage}"))
    A["q883"]["sentence"] = (f"SPP forecasts a peak of {f['forecast_peak_mw']:,.0f} MW for 16 to 22 December 2026, {abs(f['forecast_vs_dec26_pct']):.1f}% below the "
                             f"{f['dec26_peak_mw']:,.0f} MW it reached on 15 December and close to the {f['xmas25_peak_mw']:,.0f} MW of the same week of 2025.")
    assert f["forecast_peak_mw"] < f["dec26_peak_mw"]

    # ================= AU2. This December on the grid
    # ---------------- q884
    T = "caiso_tie_flows_5min"
    t = read(T, usecols=["entity", "ts_utc", "value"]); t = t[t.entity.str.contains("CISO") & t.value.notna()].copy()
    ab = t.entity.str[6:].str.split("-", expand=True); t["a"] = ab[0]; t["b"] = ab[1]
    t["into"] = t.value.where(t.b == "CISO", -t.value) / 12.0; t["o"] = t.a.where(t.b == "CISO", t.b)
    t["ld"] = local(t.ts_utc, -8).str[:10]
    t["s"] = None; t.loc[(t.ld >= "2026-12-01") & (t.ld <= "2026-12-14"), "s"] = "dec"; t.loc[(t.ld >= "2026-11-10") & (t.ld <= "2026-11-23"), "s"] = "nov"
    t = t[t.s.notna()]
    g = t.groupby(["s", "o"]).into.agg(["sum", "count"])
    rows = []
    f = answer("q884", "Which line into California carried the most power in from outside in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "In part: the table holds the Western Energy Imbalance Market's transfers on each tie (not metered flows), from 10 November 2026 only, so "
               "no December 2025. Transfers into CAISO (CISO) less those out of it, by neighbouring area, in MWh (MW over five minutes), 1 to 14 December "
               "2026 against 10 to 23 November 2026, Pacific days.")
    ps = sorted(t.o.unique())
    for s_ in ("dec", "nov"):
        set_("q884", f, f"{s_}_net_import_mwh", float(sum(g.loc[(s_, o), "sum"] for o in ps if (s_, o) in g.index)))
        val = {o: (float(g.loc[(s_, o), "sum"]) if (s_, o) in g.index else 0.0) for o in ps}
        set_("q884", f, f"{s_}_top_in", max(ps, key=lambda o: (val[o], o))); set_("q884", f, f"{s_}_top_out", min(ps, key=lambda o: (val[o], o)))
        for o in ps:
            set_("q884", f, f"{s_}_{o}_mwh", val[o]); set_("q884", f, f"{s_}_{o}_intervals", int(g.loc[(s_, o), "count"]) if (s_, o) in g.index else 0)
            rows.append(row(T, f"caiso:{o}/CISO", "transfer into CISO, MWh", "2026-12-01T08:00:00Z" if s_ == "dec" else "2026-11-10T08:00:00Z", val[o], "neighbour", s_))
    set_("q884", f, "partners", len(ps))
    A["q884"]["sentence"] = (f"In part (the market's transfers are kept from 10 November 2026): from 1 to 14 December 2026 the most energy came into California "
                             f"through the market from Nevada (NV Energy), {f['dec_NEVP_mwh']:,.0f} MWh, while the most went out to the Sacramento area (BANC), "
                             f"{-f['dec_BANC_mwh']:,.0f} MWh; net, California took in {f['dec_net_import_mwh']:,.0f} MWh, against {f['nov_net_import_mwh']:,.0f} "
                             f"MWh in the 14 days from 10 November.")
    assert f["dec_top_in"] == "NEVP" and f["dec_top_out"] == "BANC"

    # ---------------- q885
    T = "ercot_dam_cleared_energy"
    d = read(T, usecols=["entity", "ts_utc", "value"]); d = d[d.value.notna()].copy(); d["ld"] = local(d.ts_utc, -6).str[:10]; d["t"] = d.ts_utc.str[:13]
    rows = []
    f = answer("q885", "How much power did Texas's day-ahead market clear in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "In part: the table holds energy bought in ERCOT's day-ahead market from 23 September 2026 only, so no December 2025. 1 to 12 December 2026 "
               "against every November day held (9 to 30 November), Central days; the hourly mean in MW (MWh an hour).")
    for s_, (a, b) in (("dec", ("2026-12-01", "2026-12-12")), ("nov", ("2026-11-01", "2026-11-30"))):
        z = d[(d.ld >= a) & (d.ld <= b)]
        set_("q885", f, f"{s_}_first_day", z.ld.min()); set_("q885", f, f"{s_}_last_day", z.ld.max())
        set_("q885", f, f"{s_}_hours", int(len(z))); set_("q885", f, f"{s_}_mwh", float(z.value.sum())); set_("q885", f, f"{s_}_mean_mw", float(z.value.mean()))
        tp = z.sort_values(["value", "t"]).iloc[-1]; set_("q885", f, f"{s_}_peak_mwh", float(tp.value)); set_("q885", f, f"{s_}_peak_hour", tp.t)
        for ld, v_ in z.groupby("ld").value.sum().items():
            rows.append(row(T, "ercot:system", "dam_cleared_energy, day total", ld + "T06:00:00Z", float(v_), "day", s_))
    set_("q885", f, "change_pct", pc(f["dec_mean_mw"], f["nov_mean_mw"])); set_("q885", f, "first_hour", d.t.min()); set_("q885", f, "last_hour", d.t.max())
    A["q885"]["sentence"] = (f"In part (the table begins 23 September 2026): ERCOT's day-ahead market bought {f['dec_mwh'] / 1e6:.1f} million MWh from 1 to 12 "
                             f"December 2026, {f['dec_mean_mw']:,.0f} MWh an hour, {f['change_pct']:.1f}% more than the {f['nov_mean_mw']:,.0f} of 9 to 30 November.")

    # ---------------- q886
    T = "caiso_battery_storage"
    bs = chunks(T, ["variable", "ts_utc", "value"], lambda ch: ch[(ch.variable == "batteries_mw") & ch.value.notna()])
    bs["lcl"] = local(bs.ts_utc, -8); bs = bs[bs.lcl.str[:4].isin(YRS) & (bs.lcl.str[5:10] >= "12-01") & (bs.lcl.str[5:10] <= "12-15")].copy()
    bs["ld"] = bs.lcl.str[:10]; bs["y"] = bs.lcl.str[:4]
    mx = bs.sort_values(["value", "lcl"]).groupby("ld").tail(1).sort_values("ld")
    rows = []
    f = answer("q886", "At what hour of December's evenings did California's batteries give the most power, and how much, against last December?",
               "", [], rows, [T],
               "CAISO's batteries (Today's Outlook, five minutes, MW, discharge positive), each day's highest five minutes, 1 to 15 December of 2025 and "
               "2026, Pacific time.")
    for y in YRS:
        z = mx[mx.y == y]
        set_("q886", f, f"days_{y}", int(len(z))); set_("q886", f, f"mean_daily_max_mw_{y}", float(z.value.mean()))
        tp = z.sort_values(["value", "lcl"]).iloc[-1]; set_("q886", f, f"max_mw_{y}", float(tp.value)); set_("q886", f, f"max_time_{y}", tp.lcl)
        h = z.lcl.str[11:13].value_counts(); hh = max(h.index, key=lambda k: (h[k], k))
        set_("q886", f, f"commonest_hour_{y}", hh); set_("q886", f, f"commonest_hour_days_{y}", int(h[hh])); set_("q886", f, f"intervals_{y}", int((bs.y == y).sum()))
    set_("q886", f, "mean_daily_max_change_pct", pc(f["mean_daily_max_mw_2026"], f["mean_daily_max_mw_2025"]))
    for _, r in mx.iterrows():
        rows.append(row(T, "caiso:ISO", "batteries_mw", r.ts_utc, r.value, "day's highest five minutes", r.lcl))
    A["q886"]["sentence"] = (f"California's batteries gave the most power between 5 and 6 pm Pacific on most days of 1 to 15 December, both years; their daily "
                             f"high averaged {f['mean_daily_max_mw_2026']:,.0f} MW in 2026, {f['mean_daily_max_change_pct']:.0f}% above 2025's "
                             f"{f['mean_daily_max_mw_2025']:,.0f} MW, and reached {f['max_mw_2026']:,.0f} MW on 14 December.")
    assert f["commonest_hour_2026"] == "17" and f["commonest_hour_2025"] == "17" and f["max_time_2026"][:10] == "2026-12-14"

    # ---------------- q887
    T = "caiso_as_prices"
    a_ = read(T, usecols=["entity", "variable", "ts_utc", "value"]); a_ = a_[a_.value.notna()].copy()
    a_["lcl"] = local(a_.ts_utc, -8).str[:13]; a_ = a_[a_.lcl.str[:4].isin(YRS) & (a_.lcl.str[5:10] >= "12-01") & (a_.lcl.str[5:10] <= "12-15")].copy()
    a_["p"] = a_.variable.str[-2:]; a_["y"] = a_.lcl.str[:4]; a_["k"] = a_.lcl.str[4:]
    rows = []
    f = answer("q887", "What did California pay for reserves in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "CAISO's day-ahead clearing prices for regulation up (ru) and down (rd), spinning (sr) and non-spinning reserve (nr), USD per MW for an "
               "hour, 1 to 15 December of each year, Pacific hours held in both. Two regions: AS_CAISO_EXP, the system with the interties, which carries "
               "a price in every hour, and AS_CAISO (keys sys_), which cleared at $0 in nearly every hour of both years.")
    for reg, pre in (("caiso:AS_CAISO_EXP", ""), ("caiso:AS_CAISO", "sys_")):
        for p in ("nr", "rd", "ru", "sr"):
            z = a_[(a_.entity == reg) & (a_.p == p)].pivot_table(index="k", columns="y", values="value", aggfunc="last").dropna()
            for y in YRS:
                set_("q887", f, f"{pre}{p}_mean_{y}", float(z[y].mean())); set_("q887", f, f"{pre}{p}_max_{y}", float(z[y].max()))
            set_("q887", f, f"{pre}{p}_hours", int(len(z)))
            set_("q887", f, f"{pre}{p}_zero_hours_2025", int((z["2025"] == 0).sum())); set_("q887", f, f"{pre}{p}_zero_hours_2026", int((z["2026"] == 0).sum()))
            set_("q887", f, f"{pre}{p}_change_pct", pc(f[f"{pre}{p}_mean_2026"], f[f"{pre}{p}_mean_2025"]) if f[f"{pre}{p}_mean_2025"] > 0 else "no change: the 2025 mean is 0")
            for y in YRS:
                rows.append(row(T, reg, f"as_price_dam_{p}", f"{y}-12-01T08:00:00Z", f[f"{pre}{p}_mean_{y}"], "mean, 1 to 15 December", f"{reg} {p} {y}"))
    A["q887"]["sentence"] = (f"California's day-ahead price for regulation up (for the system with its interties) averaged ${f['ru_mean_2026']:.2f} per MW an hour "
                             f"from 1 to 15 December 2026, {f['ru_change_pct']:.0f}% above the ${f['ru_mean_2025']:.2f} of 2025; regulation down rose "
                             f"{f['rd_change_pct']:.0f}% to ${f['rd_mean_2026']:.2f}, and spinning reserve {f['sr_change_pct']:.0f}% to ${f['sr_mean_2026']:.2f}.")

    # ---------------- q888
    T = "caiso_curtailment_daily"
    cu = read(T, usecols=["variable", "ts_utc", "value", "source"]); cu = cu[cu.value.notna()].copy()
    src = {y: sorted(cu[(cu.variable == "curtailed_wind_mwh") & (cu.ts_utc.str[:10] == f"{y}-12-01")].source.unique())[0] for y in YRS}
    cu = cu[cu.ts_utc.str[:4].isin(YRS) & (cu.ts_utc.str[5:10] >= "12-01") & (cu.ts_utc.str[5:10] <= "12-14")].copy(); cu["y"] = cu.ts_utc.str[:4]
    rows = []
    f = answer("q888", "How much solar and wind power did California throw away in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "CAISO's curtailed wind and solar (MWh), 1 to 14 December of each year, Pacific days. The two years come from two CAISO publications: "
               "to 2025 its Production and curtailments workbook, from 2026 its Daily Renewable Report; the output figures of the two disagree "
               "(docs/methods/curtailment.md), so no share of output is given.")
    for y in YRS:
        for k in ("curtailed_solar_mwh", "curtailed_wind_mwh", "solar_generation_mwh", "wind_generation_mwh"):
            z = cu[(cu.variable == k) & (cu.y == y)]
            set_("q888", f, f"{k}_{y}", float(z.value.sum())); set_("q888", f, f"{k}_days_{y}", int(len(z)))
        set_("q888", f, f"curtailed_mwh_{y}", f[f"curtailed_solar_mwh_{y}"] + f[f"curtailed_wind_mwh_{y}"]); set_("q888", f, f"source_{y}", src[y])
    set_("q888", f, "change_pct", pc(f["curtailed_mwh_2026"], f["curtailed_mwh_2025"]))
    for _, r in cu[cu.variable.isin(["curtailed_solar_mwh", "curtailed_wind_mwh"])].sort_values(["ts_utc", "variable"]).iterrows():
        rows.append(row(T, "caiso:ISO", r.variable, r.ts_utc, r.value, "day", r.source))
    A["q888"]["sentence"] = (f"California's grid turned away {f['curtailed_mwh_2026']:,.0f} MWh of wind and solar power from 1 to 14 December 2026, about "
                             f"{f['curtailed_mwh_2026'] / f['curtailed_mwh_2025']:.1f} times the {f['curtailed_mwh_2025']:,.0f} MWh of the same days of 2025; "
                             f"wind's part rose from {f['curtailed_wind_mwh_2025']:,.0f} to {f['curtailed_wind_mwh_2026']:,.0f} MWh (CAISO's figures, from "
                             f"two of its publications).")

    # ---------------- q889
    T = "eia930_all_storage"
    st = read(T, usecols=["entity", "ts_utc", "value"]); st = st[(st.entity == "eia930:US48") & st.value.notna()].copy()
    st["d"] = st.ts_utc.str[:10]; st["h"] = st.ts_utc.str[11:13]
    full = st.groupby("d").h.nunique(); st = st[st.d.isin(full[full == 24].index)]
    rows = []
    f = answer("q889", "How much power did America's grid batteries give at the evening peak in early December 2026, against early September?",
               "", [], rows, [T],
               "EIA-930's battery net generation for the lower 48 (MW, hourly, UTC), each day's highest hour, 1 to 14 December 2026 against 1 to 14 "
               "September 2026 and 1 to 14 December 2025, days with all 24 hours.")
    for s_, (a, b) in (("dec26", ("2026-12-01", "2026-12-14")), ("sep26", ("2026-09-01", "2026-09-14")), ("dec25", ("2025-12-01", "2025-12-14"))):
        z = st[(st.d >= a) & (st.d <= b)]
        top = z.sort_values(["value", "h"]).groupby("d").tail(1).sort_values("d")
        set_("q889", f, f"{s_}_days", int(len(top))); set_("q889", f, f"{s_}_mean_daily_max_mw", float(top.value.mean())); set_("q889", f, f"{s_}_max_mw", float(top.value.max()))
        set_("q889", f, f"{s_}_max_day", top.sort_values(["value", "d"]).iloc[-1].d)
        hc = top.h.value_counts(); set_("q889", f, f"{s_}_commonest_hour_utc", max(hc.index, key=lambda k: (hc[k], k)))
        for _, r in top.iterrows():
            rows.append(row(T, "eia930:US48", "net_generation_battery_mw", r.ts_utc, r.value, "day's highest hour", s_))
    set_("q889", f, "dec_vs_sep_pct", pc(f["dec26_mean_daily_max_mw"], f["sep26_mean_daily_max_mw"]))
    set_("q889", f, "dec_vs_dec25_pct", pc(f["dec26_mean_daily_max_mw"], f["dec25_mean_daily_max_mw"]))
    A["q889"]["sentence"] = (f"At their highest hour of each day, the lower 48's grid batteries gave {f['dec26_mean_daily_max_mw']:,.0f} MW on average from 1 to 14 "
                             f"December 2026, {abs(f['dec_vs_sep_pct']):.0f}% less than the {f['sep26_mean_daily_max_mw']:,.0f} MW of early September but "
                             f"{f['dec_vs_dec25_pct']:.0f}% more than the {f['dec25_mean_daily_max_mw']:,.0f} MW of early December 2025.")

    # ---------------- q890
    T = "generation_outages_hourly"
    o = chunks(T, ["entity", "variable", "ts_utc", "value"],
               lambda ch: ch[ch.entity.isin(["caiso:ISO", "spp:SPP"]) & ch.value.notna() & ch.ts_utc.str[:4].isin(YRS) & (ch.ts_utc.str[5:10] >= "12-01") & (ch.ts_utc.str[5:10] <= "12-15")])
    o["mk"] = o.entity.str.split(":").str[0]; o["k"] = o.variable.str[10:]; o["y"] = o.ts_utc.str[:4]; o["hk"] = o.ts_utc.str[4:13]
    rows = []
    f = answer("q890", "How much power plant capacity was out of service in the first half of December 2026, against the same days of 2025, and of which fuel?",
               "", [], rows, [T],
               "In part: the table holds CAISO and SPP only. Capacity out (MW, hourly), 1 to 15 December of each year (UTC), the hours held in both: CAISO "
               "by forced and planned, SPP by fuel.")
    for mk in ("caiso", "spp"):
        z = o[o.mk == mk]
        ks = sorted(z.k.unique())
        for k in ks:
            p_ = z[z.k == k].pivot_table(index="hk", columns="y", values="value", aggfunc="last").dropna()
            if len(p_) == 0 or not set(YRS) <= set(p_.columns):
                continue
            for y in YRS:
                set_("q890", f, f"{mk}_{k}_mean_mw_{y}", float(p_[y].mean()))
                rows.append(row(T, f"{mk}", f"outage_mw_{k}", f"{y}-12-01T00:00:00Z", float(p_[y].mean()), "mean, 1 to 15 December", f"{mk} {k} {y}"))
            set_("q890", f, f"{mk}_{k}_hours", int(len(p_)))
        fu_ = [k for k in ks if k not in ("total", "forced", "planned") and f"{mk}_{k}_mean_mw_2026" in f]
        if fu_:
            set_("q890", f, f"{mk}_top_fuel_2026", max(fu_, key=lambda k: (f[f"{mk}_{k}_mean_mw_2026"], k)))
        if f"{mk}_total_mean_mw_2026" in f:
            set_("q890", f, f"{mk}_total_change_pct", pc(f[f"{mk}_total_mean_mw_2026"], f[f"{mk}_total_mean_mw_2025"]))
    A["q890"]["sentence"] = (f"In part (CAISO and SPP only): SPP had {f['spp_total_mean_mw_2026']:,.0f} MW of plant out of service on average from 1 to 15 "
                             f"December 2026, {f['spp_total_change_pct']:.0f}% more than the {f['spp_total_mean_mw_2025']:,.0f} MW of 2025, most of it gas "
                             f"({f['spp_gas_mean_mw_2026']:,.0f} MW); CAISO had {f['caiso_total_mean_mw_2026']:,.0f} MW out, against {f['caiso_total_mean_mw_2025']:,.0f}.")
    assert f["spp_top_fuel_2026"] == "gas"

    # ---------------- q891
    T = "eia_product_spot_prices"
    S = {"jet_gulf": "eia:EER_EPJK_PF4_RGC_DPG", "heating_oil_ny": "eia:EER_EPD2F_PF4_Y35NY_DPG"}
    sp = read(T, usecols=["entity", "ts_utc", "value"]); sp = sp[sp.entity.isin(S.values()) & sp.value.notna()].copy(); sp["d"] = sp.ts_utc.str[:10]
    last = sp.d.max()
    rows = []
    f = answer("q891", "What did jet fuel and heating oil cost at wholesale in the first days of December 2026, against the same days of 2025, as the holiday flights begin?",
               "", [], rows, [T],
               "EIA's daily wholesale spot prices (USD a gallon): kerosene-type jet fuel at the US Gulf Coast and No. 2 heating oil at New York Harbor, the "
               "trading days from 1 December to the last day held, each year.")
    set_("q891", f, "last_day", last)
    for k, e_ in S.items():
        for y in YRS:
            z = sp[(sp.entity == e_) & (sp.d.str[:4] == y) & (sp.d.str[5:] >= "12-01") & (sp.d.str[5:] <= last[5:])]
            set_("q891", f, f"{k}_mean_{y}", float(z.value.mean())); set_("q891", f, f"{k}_days_{y}", int(len(z)))
            for _, r in z.iterrows():
                rows.append(row(T, e_, "spot_price", r.ts_utc, r.value, "trading day", f"{k} {y}"))
        set_("q891", f, f"{k}_change_pct", pc(f[f"{k}_mean_2026"], f[f"{k}_mean_2025"]))
    A["q891"]["sentence"] = (f"Jet fuel cost ${f['jet_gulf_mean_2026']:.2f} a gallon at wholesale on the Gulf Coast in the first trading days of December 2026 (to "
                             f"8 December), {f['jet_gulf_change_pct']:.0f}% more than the ${f['jet_gulf_mean_2025']:.2f} of the same days of 2025; heating oil in "
                             f"New York Harbor rose {f['heating_oil_ny_change_pct']:.0f}%, to ${f['heating_oil_ny_mean_2026']:.2f}.")
    assert last == "2026-12-08"

    # ---------------- q892
    T = "eia_petroleum_trade_weekly"
    pt = read(T, usecols=["entity", "ts_utc", "value"]); pt = pt[pt.value.notna()].copy(); pt["k"] = pt.entity.str[4:]; pt["d"] = pt.ts_utc.str[:10]
    rows = []
    f = answer("q892", "How much crude oil did the US export each day in November 2026, against November 2025?",
               "", [], rows, [T],
               "EIA's weekly estimates (thousand barrels a day): crude oil exports, imports and net imports, the weeks ending in November of each year.")
    for k in ("WCREXUS2", "WCRIMUS2", "WCRNTUS2"):
        for y in YRS:
            z = pt[(pt.k == k) & (pt.d.str[:7] == f"{y}-11")]
            set_("q892", f, f"{k}_nov_mean_{y}", float(z.value.mean())); set_("q892", f, f"{k}_nov_weeks_{y}", int(len(z)))
            for _, r in z.iterrows():
                rows.append(row(T, r.entity, "flow", r.ts_utc, r.value, "week", f"{k} {y}"))
        set_("q892", f, f"{k}_change_pct", pc(f[f"{k}_nov_mean_2026"], f[f"{k}_nov_mean_2025"]))
    ex = pt[pt.k == "WCREXUS2"].sort_values("d")
    set_("q892", f, "last_week", ex.d.iloc[-1]); set_("q892", f, "last_week_exports", float(ex.value.iloc[-1]))
    t26 = ex[ex.d.str[:4] == "2026"].sort_values(["value", "d"]).iloc[-1]
    set_("q892", f, "max_week_2026", t26.d); set_("q892", f, "max_week_2026_exports", float(t26.value))
    te = ex.sort_values(["value", "d"]).iloc[-1]; set_("q892", f, "max_ever_exports", float(te.value)); set_("q892", f, "max_ever_week", te.d)
    A["q892"]["sentence"] = (f"The US exported {f['WCREXUS2_nov_mean_2026']:,.0f} thousand barrels of crude oil a day in the weeks of November 2026, "
                             f"{f['WCREXUS2_change_pct']:.1f}% more than the {f['WCREXUS2_nov_mean_2025']:,.0f} thousand of November 2025; the most in any week held "
                             f"was {f['max_ever_exports']:,.0f} thousand, in the week to 24 April 2026.")
    assert f["max_ever_week"] == "2026-04-24"

    # ================= AU3. 2026 in review
    # ---------------- q893
    T = "generation_mix_records"
    g = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_period", "x_side"])
    g = g[g.variable.str.startswith("year_") & g.value.notna() & g.x_period.astype(str).str.isdigit()].copy()
    g["i"] = g.entity.str[4:]; g["k"] = g.variable.str[5:]; g["p"] = g.x_period.astype(str)
    rows = []
    f = answer("q893", "Which records did America's grids set in 2026: the most solar, wind and battery power in an hour, and when?",
               "", [], rows, [T],
               "In part: the table holds each grid's yearly records of the wind and solar shares of an hour's power and of its cleanest hour (kg CO2 a "
               "MWh), not MW, and nothing of batteries. A 2026 record is one above every year 2019 to 2025 held (below, for the cleanest hour). For CAISO "
               "the 2026 rows come from CAISO's own data and earlier years mostly from EIA-930: the side is named for each.")
    n = 0
    for i in sorted(g.i.unique()):
        for k in ("wind_solar_share_max_pct", "solar_share_max_pct", "wind_share_max_pct", "cleanest_hour_kgco2_per_mwh"):
            z = g[(g.i == i) & (g.k == k)].set_index("p")
            if "2026" not in z.index:
                continue
            x, tt = float(z.loc["2026", "value"]), z.loc["2026", "ts_utc"][:13]
            pr = z[z.index.isin([str(y) for y in range(2019, 2026)])]
            set_("q893", f, f"{i}_{k}_years_before", int(len(pr))); set_("q893", f, f"{i}_{k}_2026_side", z.loc["2026", "x_side"])
            set_("q893", f, f"{i}_{k}_sides_before", ",".join(sorted(pr.x_side.unique())))
            if len(pr) == 0:
                set_("q893", f, f"{i}_{k}_2026", x); set_("q893", f, f"{i}_{k}_2026_hour", tt); continue
            best = float(pr.value.min()) if k.startswith("cleanest") else float(pr.value.max())
            rec = (x < best) if k.startswith("cleanest") else (x > best)
            set_("q893", f, f"{i}_{k}_2026", x); set_("q893", f, f"{i}_{k}_2026_hour", tt); set_("q893", f, f"{i}_{k}_best_before", best); set_("q893", f, f"{i}_{k}_record", bool(rec))
            n += bool(rec)
            rows.append(row(T, f"iso:{i}", f"year_{k}", z.loc["2026", "ts_utc"], x, "2026", f"best before {best}"))
    set_("q893", f, "records_2026", n); set_("q893", f, "isos", int(g.i.nunique()))
    A["q893"]["sentence"] = (f"In part (shares and carbon, not MW, and no batteries): {n} of the grids' yearly records were broken in 2026; Texas's wind and solar "
                             f"reached {f['ercot_wind_solar_share_max_pct_2026']:.1f}% of its power in one hour (14 March), above the "
                             f"{f['ercot_wind_solar_share_max_pct_best_before']:.1f}% of any year since 2019, and the Midwest's (MISO) "
                             f"{f['miso_wind_solar_share_max_pct_2026']:.1f}% on 18 October, above {f['miso_wind_solar_share_max_pct_best_before']:.1f}%.")

    # ---------------- q894
    T = "eia930_all_demand"
    dm = read(T, usecols=["entity", "variable", "ts_utc", "value"]); dm = dm[(dm.entity == "eia930:US48") & (dm.variable == "demand_mw") & dm.value.notna()].copy()
    dm["d"] = dm.ts_utc.str[:10]; dm["h"] = dm.ts_utc.str[11:13]
    dm = dm.drop_duplicates(["d", "h"], keep="last"); cnt = dm.groupby("d").h.nunique(); tot = dm[dm.d.isin(cnt[cnt == 24].index)].groupby("d").value.sum()
    rows = []
    f = answer("q894", "On which day of 2026 did the lower 48 use the most electricity, against the peak day of 2025?",
               "", [], rows, [T],
               "In part: eia930_all_demand begins 26 August 2026, so no 2025 and only the part of 2026 from 26 August. EIA-930's demand for the lower 48 "
               "(UTC days with all 24 hours, MWh), and its highest hour (MW).")
    top = max(tot.index, key=lambda d_: (tot[d_], d_))
    set_("q894", f, "days", int(len(tot))); set_("q894", f, "first_day", tot.index.min()); set_("q894", f, "last_day", tot.index.max())
    set_("q894", f, "top_day", top); set_("q894", f, "top_day_mwh", float(tot[top])); set_("q894", f, "median_day_mwh", float(tot.median()))
    hp = dm.sort_values(["value", "d", "h"]).iloc[-1]; set_("q894", f, "peak_hour", f"{hp.d}T{hp.h}"); set_("q894", f, "peak_hour_mw", float(hp.value))
    dd = tot[tot.index >= "2026-12-01"]; dt = max(dd.index, key=lambda d_: (dd[d_], d_)); set_("q894", f, "dec_top_day", dt); set_("q894", f, "dec_top_day_mwh", float(dd[dt]))
    for d_, v_ in tot.items():
        rows.append(row(T, "eia930:US48", "demand_mw, day total", d_ + "T00:00:00Z", float(v_), "day (MWh)", ""))
    A["q894"]["sentence"] = (f"In part (the table begins 26 August 2026): of the {f['days']} days held, the lower 48 used the most electricity on 3 September "
                             f"2026, {f['top_day_mwh'] / 1e6:.1f} million MWh, against a median day of {f['median_day_mwh'] / 1e6:.1f} million; the most in "
                             f"December so far was {f['dec_top_day_mwh'] / 1e6:.1f} million, on 15 December.")
    assert top == "2026-09-03" and dt == "2026-12-15"

    # ---------------- q895
    T = "iso_curtailment_monthly"
    im = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    im = im[im.variable.isin(["curtailed_solar_mwh", "curtailed_wind_mwh"]) & im.value.notna() & im.ts_utc.str[:4].isin(YRS)].copy()
    im["mk"] = im.entity.str.split(":").str[0]; im["fu"] = im.variable.str.split("_").str[1]; im["y"] = im.ts_utc.str[:4]; im["m"] = im.ts_utc.str[5:7]
    rows = []
    f = answer("q895", "Which grid threw away the most wind and solar power in 2026 so far, against the same months of 2025?",
               "", [], rows, [T],
               "In part: the table holds CAISO and SPP only. Curtailed wind and solar (MWh, each operator's own figure), the months held in both years "
               "(January to November).")
    for mk in ("caiso", "spp"):
        z = im[im.mk == mk]; ms = sorted(set(z[z.y == "2026"].m) & set(z[z.y == "2025"].m)); z = z[z.m.isin(ms)]
        for y in YRS:
            set_("q895", f, f"{mk}_mwh_{y}", float(z[z.y == y].value.sum()))
            for fu_ in ("solar", "wind"):
                set_("q895", f, f"{mk}_{fu_}_mwh_{y}", float(z[(z.y == y) & (z.fu == fu_)].value.sum()))
        set_("q895", f, f"{mk}_months", len(ms)); set_("q895", f, f"{mk}_change_pct", pc(f[f"{mk}_mwh_2026"], f[f"{mk}_mwh_2025"]))
        for _, r in z.sort_values(["ts_utc", "variable"]).iterrows():
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "month", mk))
    set_("q895", f, "top_2026", max(("caiso", "spp"), key=lambda mk: f[f"{mk}_mwh_2026"]))
    # Round Y45 kept Y40 (CAISO): its share of output, its reasons, each month, and each year's January to November since 2015
    cw = read(T, usecols=["entity", "variable", "ts_utc", "value"]); cw = cw[(cw.entity == "caiso:ISO") & cw.value.notna()].copy(); cw["ym"] = cw.ts_utc.str[:7]
    W = cw.drop_duplicates(["variable", "ym"], keep="last").set_index(["variable", "ym"]).value
    has = lambda k, ym: (k, ym) in W.index
    mm = [f"{k:02d}" for k in range(1, 12)]
    both = [m_ for m_ in mm if all(has("share_curtailed_mwh", f"{y}-{m_}") and has("share_output_mwh", f"{y}-{m_}") for y in YRS)]
    set_("q895", f, "caiso_share_months", len(both)); set_("q895", f, "caiso_share_months_missing", ",".join(m_ for m_ in mm if m_ not in both))
    for y in YRS:
        c_ = float(sum(W[("share_curtailed_mwh", f"{y}-{m_}")] for m_ in both)); o_ = float(sum(W[("share_output_mwh", f"{y}-{m_}")] for m_ in both))
        set_("q895", f, f"caiso_share_curtailed_mwh_{y}", c_); set_("q895", f, f"caiso_share_output_mwh_{y}", o_); set_("q895", f, f"caiso_share_pct_{y}", 100 * c_ / (c_ + o_))
        lo = float(sum(W.get((f"curtailed_{fu_}_local_mwh", f"{y}-{m_}"), 0.0) for fu_ in ("solar", "wind") for m_ in mm))
        sy = float(sum(W.get((f"curtailed_{fu_}_system_mwh", f"{y}-{m_}"), 0.0) for fu_ in ("solar", "wind") for m_ in mm))
        set_("q895", f, f"caiso_local_mwh_{y}", lo); set_("q895", f, f"caiso_system_mwh_{y}", sy); set_("q895", f, f"caiso_local_share_pct_{y}", 100 * lo / (lo + sy))
        for m_ in mm:
            set_("q895", f, f"caiso_month_mwh_{y}-{m_}", float(sum(W.get((f"curtailed_{fu_}_mwh", f"{y}-{m_}"), 0.0) for fu_ in ("solar", "wind"))))
    set_("q895", f, "caiso_output_change_pct", pc(f["caiso_share_output_mwh_2026"], f["caiso_share_output_mwh_2025"]))
    yl = []
    for y in range(2015, 2027):
        ms_ = [f"{y}-{m_}" for m_ in mm]
        if all(has("curtailed_solar_mwh", x_) and has("curtailed_wind_mwh", x_) for x_ in ms_):
            v_ = float(sum(W[(f"curtailed_{fu_}_mwh", x_)] for fu_ in ("solar", "wind") for x_ in ms_)); set_("q895", f, f"caiso_jan_nov_mwh_{y}", v_); yl.append(str(y))
            rows.append(row(T, "caiso:ISO", "curtailed_solar_mwh + curtailed_wind_mwh, January to November", f"{y}-01-01T00:00:00Z", v_, "year", str(y)))
    set_("q895", f, "caiso_jan_nov_years", ",".join(yl))
    set_("q895", f, "caiso_jan_nov_top_year", max(yl, key=lambda y: (f[f"caiso_jan_nov_mwh_{y}"], y)))
    set_("q895", f, "caiso_jan_nov_rank_2026", sorted(yl, key=lambda y: -f[f"caiso_jan_nov_mwh_{y}"]).index("2026") + 1)
    assert f["caiso_share_months_missing"] == "11" and f["caiso_jan_nov_rank_2026"] == 1
    A["q895"]["sentence"] = (f"In part (CAISO and SPP only): SPP turned away {f['spp_mwh_2026'] / 1e6:.1f} million MWh of wind and solar from January to November "
                             f"2026, {abs(f['spp_change_pct']):.0f}% less than in 2025, almost all of it wind; California turned away "
                             f"{f['caiso_mwh_2026'] / 1e6:.1f} million MWh, {f['caiso_change_pct']:.0f}% more than the {f['caiso_mwh_2025'] / 1e6:.1f} million of 2025.")
    assert f["top_2026"] == "spp" and f["caiso_months"] == 11

    # ---------------- q896
    T = "price_congestion_monthly"
    pcm = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    pcm = pcm[pcm.value.notna() & pcm.ts_utc.str[:4].isin(YRS) & (pcm.ts_utc.str[5:7] <= "11")].copy(); pcm["y"] = pcm.ts_utc.str[:4]; pcm["m"] = pcm.ts_utc.str[5:7]
    wv = pcm.pivot_table(index=["entity", "y", "m"], columns="variable", values="value", aggfunc="last").reset_index()
    rows = []
    f = answer("q896", "In which grid did congestion add the most to power prices in 2026 so far, against the same months of 2025?",
               "", [], rows, [T],
               "In part: nine places only, CAISO's seven price points and SPP's two hubs. The congestion part of the day-ahead price (USD a MWh), the mean "
               "over the hours held, January to November of each year (the months held in both).")
    m = {}
    for e_ in sorted(wv.entity.unique()):
        z = wv[wv.entity == e_]; ms = sorted(set(z[z.y == "2026"].m) & set(z[z.y == "2025"].m)); z = z[z.m.isin(ms)]
        nm = e_.split(":")[1]
        for y in YRS:
            zy = z[z.y == y]; h = zy.hours_held.sum()
            m[(e_, y)] = float((zy.congestion_mean * zy.hours_held).sum() / h)
            set_("q896", f, f"{nm}_congestion_{y}", m[(e_, y)]); set_("q896", f, f"{nm}_lmp_{y}", float((zy.lmp_mean * zy.hours_held).sum() / h))
            rows.append(row(T, e_, "congestion_mean, hour-weighted", f"{y}-01-01T00:00:00Z", m[(e_, y)], "January to November", f"{nm} {y}"))
        set_("q896", f, f"{nm}_months", len(ms))
    es = sorted(wv.entity.unique()); set_("q896", f, "places", len(es))
    set_("q896", f, "top_2026", max(es, key=lambda e_: (m[(e_, "2026")], e_)).split(":")[1]); set_("q896", f, "top_2025", max(es, key=lambda e_: (m[(e_, "2025")], e_)).split(":")[1])
    set_("q896", f, "lowest_2026", min(es, key=lambda e_: (m[(e_, "2026")], e_)).split(":")[1])
    A["q896"]["sentence"] = (f"In part (nine places): congestion added most to the day-ahead price at SPP's north hub from January to November 2026, "
                             f"${f['SPPNORTH_HUB_congestion_2026']:.2f} a MWh, where in 2025 it had taken ${-f['SPPNORTH_HUB_congestion_2025']:.2f} off; in 2025 "
                             f"the most had been at PG&E's load point in California, ${f['DLAP_PGAE-APND_congestion_2025']:.2f}.")
    assert f["top_2026"] == "SPPNORTH_HUB" and f["top_2025"] == "DLAP_PGAE-APND"

    # ================= AU4. 2027 ahead
    # ---------------- q897
    T = "ercot_cdr_reserve_margins"
    cd = read(T, usecols=["entity", "variable", "ts_utc", "value", "node", "x_report"])
    rows = []
    f = answer("q897", "What reserve margin does ERCOT's latest report expect for summer 2027, against summer 2026?",
               "", [], rows, [T],
               "In part: the table holds one report, ERCOT's Capacity, Demand and Reserves report of December 2025, not a later one. The reserve margin (percent) for each season's peak "
               "load hour and peak net load hour, with its capacity and load (MW).")
    set_("q897", f, "report", sorted(cd.x_report.dropna().astype(str).unique())[-1])
    z = cd[cd.variable.isin(["reserve_margin", "total_capacity", "firm_peak_load", "total_seasonal_load"]) & cd.value.notna()].copy()
    z["e"] = z.entity.str.split(":", n=1).str[1]
    z = z[z.e.isin(["summer:peak_load", "summer:peak_net_load", "winter:peak_load", "winter:peak_net_load"])]
    for _, r in z.iterrows():
        set_("q897", f, f"{r.e.replace(':', '_')}_{r.node.split(',')[0].replace(' ', '_').replace('/', '_')}_{r.variable}", float(r.value))
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, r.node, r.e))
    assert f["report"] == "CapacityDemandandReservesReport_December2025.xlsx"
    A["q897"]["sentence"] = (f"ERCOT's Capacity, Demand and Reserves report of December 2025 (the one the table holds) gives Texas a reserve margin of {f['summer_peak_load_Summer_2027_reserve_margin']:.1f}% "
                             f"at the summer 2027 peak, against {f['summer_peak_load_Summer_2026_reserve_margin']:.1f}% for summer 2026, and below zero from summer "
                             f"2028 ({f['summer_peak_load_Summer_2028_reserve_margin']:.1f}%), as the report counts the load and the plants it holds.")

    # ---------------- q898
    T = "ferc714_forecast_growth"
    fg = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_report_year"])
    fg = fg[fg.value.notna() & fg.variable.isin(["summer_peak_revision_1y_mw", "summer_peak_revision_1y_pct"]) & (fg.ts_utc.str[:4] == "2027")].copy()
    fg["ry"] = fg.x_report_year.astype(str)
    rows = []
    f = answer("q898", "How fast do America's utilities expect their peak demand to grow from 2026 to 2027, and which expect the most?",
               "", [], rows, [T],
               "In part: the table holds how each planning area revised its forecast between FERC Form 714 filings, not the growth it expects, and names "
               "areas by FERC id only. The revision of each area's summer peak forecast for 2027 (MW, percent) in the latest report year held against the "
               "one before.")
    ry = max(fg.ry); set_("q898", f, "report_year", ry)
    mw = fg[(fg.ry == ry) & (fg.variable == "summer_peak_revision_1y_mw")].set_index("entity").value
    pc_ = fg[(fg.ry == ry) & (fg.variable == "summer_peak_revision_1y_pct")].set_index("entity").value
    set_("q898", f, "areas", int(len(mw))); set_("q898", f, "sum_revision_mw", float(mw.sum())); set_("q898", f, "areas_raised", int((mw > 0).sum())); set_("q898", f, "areas_lowered", int((mw < 0).sum()))
    top = max(mw.index, key=lambda e_: (mw[e_], e_)); set_("q898", f, "top_area", top); set_("q898", f, "top_area_mw", float(mw[top]))
    if top in pc_.index:
        set_("q898", f, "top_area_pct", float(pc_[top]))
    set_("q898", f, "median_revision_pct", float(pc_[pc_.index.isin(mw.index)].median()))
    prev = str(int(ry) - 1); mp = fg[(fg.ry == prev) & (fg.variable == "summer_peak_revision_1y_mw")].value
    set_("q898", f, "sum_revision_mw_prev_report", float(mp.sum())); set_("q898", f, "areas_prev_report", int(len(mp)))
    for e_, v_ in mw.items():
        rows.append(row(T, e_, "summer_peak_revision_1y_mw", "2027-01-01T00:00:00Z", float(v_), "planning area", f"report year {ry}"))
    assert f["sum_revision_mw"] < 0 < f["sum_revision_mw_prev_report"]
    A["q898"]["sentence"] = (f"In part (the table holds revisions, not growth): in their {ry} filings the {f['areas']} planning areas in the table together lowered their summer 2027 "
                             f"peak forecasts by {-f['sum_revision_mw']:,.0f} MW in all, after raising them by {f['sum_revision_mw_prev_report']:,.0f} MW in the "
                             f"filings of a year before; {f['areas_raised']} raised and {f['areas_lowered']} lowered theirs.")

    # ---------------- q899
    T = "carb_lcfs_credit_prices"
    lc = read(T, usecols=["variable", "ts_utc", "value"]); lc = lc[(lc.variable == "credit_price_weekly_avg") & lc.value.notna()].copy(); lc["d"] = lc.ts_utc.str[:10]
    rows = []
    f = answer("q899", "What did a California low-carbon fuel credit sell for in November 2026, against a year before?",
               "", [], rows, [T],
               "The California Air Resources Board's weekly average price of a Low Carbon Fuel Standard credit (USD a tonne of CO2), the weeks of "
               "November held (two in 2026, to 9 November) against those of November 2025.")
    for y in YRS:
        z = lc[lc.d.str[:7] == f"{y}-11"]
        set_("q899", f, f"nov_mean_{y}", float(z.value.mean())); set_("q899", f, f"nov_weeks_{y}", int(len(z)))
    set_("q899", f, "change_pct", pc(f["nov_mean_2026"], f["nov_mean_2025"]))
    lt_ = lc.sort_values("d").iloc[-1]; set_("q899", f, "last_week", lt_.d); set_("q899", f, "last_price", float(lt_.value))
    y26 = lc[lc.d.str[:4] == "2026"]; set_("q899", f, "max_2026", float(y26.value.max())); set_("q899", f, "min_2026", float(y26.value.min()))
    me = lc.sort_values(["value", "d"]).iloc[-1]; set_("q899", f, "max_ever", float(me.value)); set_("q899", f, "max_ever_week", me.d)
    for _, r in lc[lc.d >= "2025-01-01"].iterrows():
        rows.append(row(T, "carb:lcfs_credit", "credit_price_weekly_avg", r.ts_utc, r.value, "week", ""))
    A["q899"]["sentence"] = (f"A California low-carbon fuel credit sold for ${f['nov_mean_2026']:.2f} on average in the weeks of November 2026 held, "
                             f"{f['change_pct']:.0f}% more than the ${f['nov_mean_2025']:.2f} of November 2025, and ${f['last_price']:.2f} in the week of "
                             f"9 November, the highest of 2026; the most ever held was ${f['max_ever']:.2f}, in February 2020.")
    assert f["last_price"] == f["max_2026"]

    # ---------------- q900
    T = "ercot_as_prices_monthly"
    ap = read(T, usecols=["entity", "variable", "ts_utc", "value"]); ap = ap[(ap.variable == "mcpc_dam_mean") & ap.value.notna() & (ap.ts_utc.str[5:7] == "10")].copy()
    ap["p"] = ap.entity.str[6:]; ap["y"] = ap.ts_utc.str[:4]
    rows = []
    f = answer("q900", "What did ERCOT pay for each kind of reserve in October 2026, against every October held?",
               "", [], rows, [T],
               "The ERW's monthly summary of ERCOT's day-ahead reserve prices: the mean clearing price of each product (USD per MW for an hour) in each "
               "October held, 2018 to 2026 (ECRS from 2023).")
    for p in sorted(ap.p.unique()):
        z = ap[ap.p == p].set_index("y").value
        for y, v_ in z.items():
            set_("q900", f, f"{p}_{y}", float(v_))
        set_("q900", f, f"{p}_years", int(len(z))); set_("q900", f, f"{p}_top_year", max(z.index, key=lambda y: (z[y], y)))
        if "2026" in z.index:
            set_("q900", f, f"{p}_rank_2026", int(sorted(z.index, key=lambda y: -z[y]).index("2026") + 1))
    for _, r in ap.sort_values(["p", "y"]).iterrows():
        rows.append(row(T, r.entity, "mcpc_dam_mean", r.ts_utc, r.value, "October", r.p))
    A["q900"]["sentence"] = (f"In October 2026 ERCOT's day-ahead market paid ${f['RRS_2026']:.2f} per MW an hour on average for responsive reserve, the least of the "
                             f"9 Octobers held and against ${f['RRS_2021']:.2f} in 2021; regulation up fell to ${f['REGUP_2026']:.2f}, also the least, from "
                             f"${f['REGUP_2021']:.2f}.")
    assert f["RRS_rank_2026"] == 9 and f["REGUP_rank_2026"] == 9

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_au.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAU.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
