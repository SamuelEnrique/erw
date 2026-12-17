"""Chain 920, Part AM, route 1: answer the twenty questions of questions_am.md (q721 to q740) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q721.csv to q740.csv,
their .py and .do files, and answersAM.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_am.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(721, 741)]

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
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def day_of(ts, tz):
        return pd.to_datetime(ts, utc=True).dt.tz_convert(tz).dt.strftime("%Y-%m-%d")

    # ================= MA. Winter on the wires
    # ---------------- q721: leaning on the neighbours, last December against July
    T = "ba_supply_monthly"
    bs = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    bs["m"] = bs.ts_utc.str[:7]; bs["b"] = bs.entity.str.split(":").str[1]
    ba_rows = bs[~bs.b.str.contains("-")]
    th = ba_rows[(ba_rows.variable == "thin_month") & ba_rows.m.isin(["2025-11", "2025-12"])]
    M = ["2024-12", "2025-07"]
    sh = ba_rows[(ba_rows.variable == "net_import_pairs_share_pct") & ba_rows.m.isin(M)]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "sh" + r.m.replace("-", ""), r.b) for r in sh.itertuples()]
    spec = [["argmax", "top_iso_2024-12", "sh202412"], ["argmax", "top_iso_2025-07", "sh202507"],
            ["max", "top_iso_share_pct_2024-12", "sh202412"], ["max", "top_iso_share_pct_2025-07", "sh202507"]]
    f = answer("q721", "Which grid leaned most on its neighbours' power last December, and is that the same grid as in July?", "", spec, rows, [T],
               "Answered in part. A share of demand is held for the seven ISO grids only (CISO, ERCO, ISNE, MISO, NYIS, PJM, SWPP): their net "
               "imports from their neighbours (the sum over the pairs, EIA's Eastern days held) over their demand. Elsewhere the net imports "
               "are in MWh only. November and December 2025 are thin months for every balancing area in the table (about ten days held of "
               "each), so last December is December 2024, set against July 2025.")
    for m_ in ("2025-11", "2025-12"):
        t_ = th[th.m == m_]
        set_("q721", f, f"thin_bas_{m_}", int((t_.value == 1.0).sum())); set_("q721", f, f"bas_{m_}", len(t_))
    thin = ba_rows[ba_rows.variable == "thin_month"].set_index(["b", "m"]).value
    mwh = ba_rows[(ba_rows.variable == "net_import_pairs_mwh") & ba_rows.m.isin(M)]
    for m_ in M:
        s_ = sh[sh.m == m_].set_index("b").value.sort_index()
        set_("q721", f, f"isos_{m_}", ",".join(s_.index))
        for b_, v_ in s_.items():
            set_("q721", f, f"share_pct_{b_}_{m_}", float(v_))
        t_ = thin.xs(m_, level="m")
        w_ = mwh[(mwh.m == m_) & mwh.b.map(lambda b: t_.get(b) == 0.0)].set_index("b").value
        set_("q721", f, f"bas_whole_{m_}", len(w_)); set_("q721", f, f"bas_thin_{m_}", int((t_ == 1.0).sum()))
        set_("q721", f, f"top_ba_mwh_{m_}", w_.idxmax()); set_("q721", f, f"top_ba_net_import_mwh_{m_}", float(w_.max()))
    A["q721"]["sentence"] = (f"In December 2024 California's grid (CISO) leaned most on its neighbours of the seven ISO grids: "
                             f"{f['share_pct_CISO_2024-12']:.1f}% of its demand came in, net, from them; in July 2025 New York's (NYIS), "
                             f"{f['share_pct_NYIS_2025-07']:.1f}%, against California's {f['share_pct_CISO_2025-07']:.1f}%.")
    assert f["top_iso_2024-12"] == "CISO" and f["top_iso_2025-07"] == "NYIS"

    # ---------------- q722 and q723: Christmas Day in the grids' sub-regions
    def weekdays_dec(y):
        return [f"{y}-12-{k:02d}" for k in range(2, 21) if _dt.date(y, 12, k).weekday() < 5]

    def subba(y):
        T_ = f"eia930_subba_demand_hourly_{y}"
        t = read(T_, usecols=["entity", "ts_utc", "value", "node"])
        t = t[t.ts_utc >= f"{y}-11-30"].copy(); t["d"] = day_of(t.ts_utc, ET)
        wd = weekdays_dec(y); keep = wd + [f"{y}-12-25"]
        t = t[t.d.isin(keep)]
        g = t.groupby(["entity", "d"]).value.agg(["sum", "count"]).reset_index()
        whole = g.groupby("entity")["count"].agg(lambda c: len(c) == len(keep) and (c == 24).all())
        ents = sorted(t.entity.unique())
        g = g[g.entity.map(whole)]
        o = g[g.d.isin(wd)].groupby("entity")["sum"].mean(); x = g[g.d == f"{y}-12-25"].set_index("entity")["sum"]
        o = o[o > 0]
        names = t.groupby("entity").node.first()
        return T_, o, x.reindex(o.index), names, len(ents) - int(whole.sum()), len(wd)

    T, o24, x24, nm24, left, nwd = subba(2024)
    rows = []
    for e in o24.index:
        rows.append(row(T, e, "demand_mwh_eastern_day", "2024-12-25T05:00:00Z", x24[e], "x24", e))
        rows.append(row(T, e, "demand_mwh_mean_of_weekdays", "2024-12-02T05:00:00Z", o24[e], "o24", e))
    drop = (1 - x24 / o24)
    f = answer("q722", "Which piece of a big grid empties most on Christmas Day, against the same hours of an ordinary December weekday?", "",
               [["sum", "xmas_mwh_all", "x24"], ["sum", "weekday_mwh_all", "o24"], ["pct", "all_change_pct", "xmas_mwh_all", "weekday_mwh_all"]], rows, [T],
               "EIA-930's sub-regions of the balancing authorities: Christmas Day 2024 (the Eastern day, EIA's day) against the mean of the 15 "
               "weekdays of 2 to 20 December 2024, each day with all 24 hours held. A rise is a negative drop.")
    set_("q722", f, "weekdays", nwd); set_("q722", f, "subbas", len(o24)); set_("q722", f, "subbas_left_out", left)
    t_ = drop.idxmax(); set_("q722", f, "top", t_); set_("q722", f, "top_drop_pct", float(100 * drop[t_])); set_("q722", f, "top_mean_mw", float(o24[t_] / 24))
    big = o24[o24 / 24 >= 1000].index
    tb = drop[big].idxmax(); set_("q722", f, "big_subbas", len(big)); set_("q722", f, "top_big", tb); set_("q722", f, "top_big_drop_pct", float(100 * drop[tb]))
    set_("q722", f, "median_drop_pct", float(100 * drop.median())); set_("q722", f, "rose", int((drop < 0).sum()))
    set_("q722", f, "top_name", nm24[t_])
    srt = drop.sort_values(ascending=False)
    for i, (e, v) in enumerate(srt.head(5).items()):
        set_("q722", f, f"rank{i + 1}", e); set_("q722", f, f"rank{i + 1}_drop_pct", float(100 * v)); set_("q722", f, f"rank{i + 1}_name", nm24[e])
    A["q722"]["sentence"] = (f"On Christmas Day 2024 the sub-region {f['top_name']} used {f['top_drop_pct']:.0f}% less power than on an ordinary December weekday, "
                             f"the largest drop of {f['subbas']} sub-regions; the median drop was {f['median_drop_pct']:.0f}%, and {f['rose']} used more.")

    T19, o19, x19, nm19, left19, _ = subba(2019)
    both = sorted(set(o19.index) & set(o24.index))
    d19 = (1 - x19 / o19)[both]; d24 = drop[both]
    rows = [row(T19, e, "christmas_drop_share", "2019-12-25T05:00:00Z", d19[e], "d19", e) for e in both]
    rows += [row(T, e, "christmas_drop_share", "2024-12-25T05:00:00Z", d24[e], "d24", e) for e in both]
    f = answer("q723", "Has the Christmas dip in those pieces of the grid grown or shrunk since 2019?", "",
               [["count", "subbas_both", "d24"]], rows, [T19, T],
               "The same measure as q722 for 2019 and 2024, for the sub-regions whole in both years. The dip depends on the weather of the "
               "days compared as well as on the holiday; no weather is held here.")
    set_("q723", f, "median_drop_pct_2019", float(100 * d19.median())); set_("q723", f, "median_drop_pct_2024", float(100 * d24.median()))
    set_("q723", f, "deeper_2024", int((d24 > d19).sum()))
    A["q723"]["sentence"] = (f"Shrunk: in the {f['subbas_both']} sub-regions whole in both years, the median Christmas Day drop against December weekdays "
                             f"was {f['median_drop_pct_2019']:.1f}% in 2019 and {f['median_drop_pct_2024']:.1f}% in 2024; {f['deeper_2024']} had a deeper dip in 2024.")

    # ---------------- q724: New Year's Day in each region, 2025 against 2020
    S = read("noaa_region_stations", usecols=["variable", "value", "node", "x_region", "x_lst_offset"])
    S = S[S.variable == "station_weight"]
    W = S.groupby(["x_region", "node"]).value.sum(); OFF = S.groupby("node").x_lst_offset.first().astype(float).astype(int)
    regs = sorted(S.x_region.unique())
    rows = []
    for y in (2020, 2025):
        T_ = f"noaa_region_station_hourly_{y}"
        t = read(T_, usecols=["entity", "variable", "ts_utc", "value"])
        t = t[(t.variable == "temperature_f") & (t.ts_utc < f"{y}-01-02T12")].copy(); t["st"] = t.entity.str[5:]
        t = t[t.st.isin(OFF.index)]
        lst = pd.to_datetime(t.ts_utc, utc=True) + pd.to_timedelta(t.st.map(OFF), unit="h")
        t = t[lst.dt.strftime("%Y-%m-%d") == f"{y}-01-01"]
        g = t.groupby("st").value.agg(["mean", "count"]); g = g[g["count"] == 24]["mean"]
        for r_ in regs:
            w_ = W[r_]; w_ = w_[w_.index.isin(g.index)]
            if len(w_):
                rows.append(row(T_, f"region:{r_}", "temperature_f_lst_day_mean_weighted", f"{y}-01-01T00:00:00Z", float((w_ * g[w_.index]).sum() / w_.sum()), f"t{y}", r_))
    f = answer("q724", "How cold was New Year's Day 2025 in each grid region, against New Year's Day 2020?", "",
               [["argmin", "coldest_2025", "t2025"], ["argmax", "warmest_2025", "t2025"], ["count", "regions_both", "t2025"]], rows,
               ["noaa_region_station_hourly_2025", "noaa_region_station_hourly_2020", "noaa_region_stations"],
               "Answered with the ERW's region weather: each station's own local standard day of 1 January (its x_lst_offset), all 24 hours "
               "held, weighted by its counties' population weights in noaa_region_stations (the table that places each station in an EIA region), "
               "renormalized over the stations held.")
    set_("q724", f, "regions", len(regs))
    for r in rows:
        set_("q724", f, f"mean_f_{r['label']}_{r['ts_utc'][:4]}", r["value"])
    set_("q724", f, "colder_2025", sum(1 for g_ in regs if f.get(f"mean_f_{g_}_2025", 1e9) < f.get(f"mean_f_{g_}_2020", -1e9)))
    A["q724"]["sentence"] = (f"On New Year's Day 2025 the Midwest region was the coldest of {f['regions_both']}, {f['mean_f_MIDW_2025']:.1f} F (2020: "
                             f"{f['mean_f_MIDW_2020']:.1f} F), and Florida the warmest, {f['mean_f_FLA_2025']:.1f} F; {f['colder_2025']} regions were colder than in 2020.")

    # ================= MB. Heat for homes
    # ---------------- q725: wood pellets' price at home, January against July
    T = "eia_wood_pellets_monthly"
    wp = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    wp = wp[(wp.entity == "eia_wood_pellets:sales:US-TOTAL") & (wp.variable == "domestic_price")].copy(); wp["m"] = wp.ts_utc.str[:7]
    p = wp.set_index("m").value
    yrs = sorted({m[:4] for m in p.index if f"{m[:4]}-01" in p.index and f"{m[:4]}-07" in p.index})
    rows = [row(T, "eia_wood_pellets:sales:US-TOTAL", "domestic_price", f"{y}-01-01T00:00:00Z", p[f"{y}-01"], "jan", y) for y in yrs]
    rows += [row(T, "eia_wood_pellets:sales:US-TOTAL", "domestic_price", f"{y}-07-01T00:00:00Z", p[f"{y}-07"], "jul", y) for y in yrs]
    f = answer("q725", "Does the price of wood pellets for home heating rise in winter: January against July?", "",
               [["mean", "jan_mean", "jan"], ["mean", "jul_mean", "jul"], ["diff", "mean_jan_minus_jul", "jan_mean", "jul_mean"], ["count", "years_jan_jul", "jan"]], rows, [T],
               "EIA's densified biomass survey: the average domestic price of pellets sold in the US, USD a short ton, each month held "
               "(January 2016 to May 2026; a figure EIA withholds has no row). It is the sellers' price, not a household's delivered price.")
    set_("q725", f, "months_held", len(p)); set_("q725", f, "first_month", min(p.index)); set_("q725", f, "last_month", max(p.index))
    set_("q725", f, "years_jan_higher", int(sum(p[f"{y}-01"] > p[f"{y}-07"] for y in yrs)))
    for y in yrs:
        set_("q725", f, f"jan_{y}", float(p[f"{y}-01"])); set_("q725", f, f"jul_{y}", float(p[f"{y}-07"]))
    set_("q725", f, "jan_2026", float(p["2026-01"]))
    set_("q725", f, "winter_mean", float(p[[m for m in p.index if m[5:] in ("12", "01", "02")]].mean()))
    set_("q725", f, "summer_mean", float(p[[m for m in p.index if m[5:] in ("06", "07", "08")]].mean()))
    A["q725"]["sentence"] = (f"A little: January's price was above July's in {f['years_jan_higher']} of {f['years_jan_jul']} years, by ${f['mean_jan_minus_jul']:.2f} "
                             f"a ton on average; winter months averaged ${f['winter_mean']:.0f} a ton against ${f['summer_mean']:.0f} in summer.")

    # ---------------- q726 and q727: home gas bought from a supplier other than the utility
    T = "eia_gas_for_others_annual"
    go = read(T, usecols=["entity", "variable", "ts_utc", "value", "geo"])
    s24 = go[(go.variable == "residential_share") & (go.ts_utc.str[:4] == "2024") & (go.geo != "US")]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "s24", r.geo[3:]) for r in s24.itertuples()]
    f = answer("q726", "In which state do homes buy the largest share of their gas from a supplier other than their utility?", "",
               [["argmax", "top_state", "s24"], ["max", "top_share", "s24"], ["count", "states_2024", "s24"]], rows, [T],
               "EIA's share of the gas delivered to homes for the account of others (customer choice: bought from a marketer, carried by the "
               "utility), 2024, the newest year; EIA gives it in whole percents and only for the states with such a programme.")
    set_("q726", f, "states_over_half", int((s24.value > 0.5).sum()))
    A["q726"]["sentence"] = (f"Georgia: {100 * f['top_share']:.0f}% of the gas its homes used in 2024 was bought from a supplier other than the utility; "
                             f"{f['states_over_half']} of the {f['states_2024']} states with a figure were over half.")
    assert f["top_state"] == "GA"

    us = go[go.geo == "US"]
    sh = us[us.variable == "residential_share"]; vo = us[us.variable == "residential_for_others"]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "sh" + r.ts_utc[:4], "US") for r in sh[sh.ts_utc.str[:4].isin(["2014", "2024"])].itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "vo" + r.ts_utc[:4], "US") for r in vo[vo.ts_utc.str[:4].isin(["2014", "2024"])].itertuples()]
    f = answer("q727", "Across the country, has that share of home gas grown or shrunk in ten years?", "",
               [["val", "us_share_2014", "sh2014"], ["val", "us_share_2024", "sh2024"], ["val", "us_for_others_mmcf_2014", "vo2014"], ["val", "us_for_others_mmcf_2024", "vo2024"],
                ["pct", "for_others_change_pct", "us_for_others_mmcf_2024", "us_for_others_mmcf_2014"]], rows, [T],
               "EIA's US share (whole percents) and volume (MMcf) of home gas delivered for the account of others, 2014 and 2024.")
    set_("q727", f, "share_years", ",".join(sorted(sh.ts_utc.str[:4])))
    A["q727"]["sentence"] = (f"Shrunk: {100 * f['us_share_2014']:.0f}% of the country's home gas was bought from other suppliers in 2014 and "
                             f"{100 * f['us_share_2024']:.0f}% in 2024; the volume fell {-f['for_others_change_pct']:.0f}%.")

    # ================= MC. Reactors at the year's end
    T = "nuclear_fleet_status"
    nf = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_ba"])
    u = nf[(nf.entity == "nuclear_fleet:US") & nf.ts_utc.str[:4].isin(["2020", "2025"])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, r.variable + "_" + r.ts_utc[:4], "US") for r in u.itertuples()]
    spec = [["val", f"{v}_{y}", f"{v}_{y}"] for v in ("outage_share", "capacity_mw", "reactors") for y in ("2020", "2025")]
    f = answer("q728", "How much of the nuclear fleet's capacity was out in long outages in 2025, against 2020?", "", spec, rows, [T],
               "Answered in part: the fleet's share of capacity out over the year (outage_share) for the country; the table counts long "
               "outages (14 or more full-outage days in a row) by reactor, not the capacity out in them, so that share is not given.")
    A["q728"]["sentence"] = (f"In 2025 {100 * f['outage_share_2025']:.1f}% of the fleet's capacity was out over the year, against {100 * f['outage_share_2020']:.1f}% "
                             f"in 2020, with {f['reactors_2025']:.0f} reactors against {f['reactors_2020']:.0f}.")

    g = nf[nf.entity.str.startswith("nuclear_fleet:grid:") & (nf.variable == "capacity_mw") & nf.ts_utc.str[:4].isin(["2015", "2025"])].copy()
    g["grid"] = g.entity.str.split(":").str[2]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "c" + r.ts_utc[:4], r.grid) for r in g.itertuples()]
    f = answer("q729", "Which grid has gained the most nuclear capacity from uprates and restarts since 2015?", "",
               [["sum", "us_grids_2015_mw", "c2015"], ["sum", "us_grids_2025_mw", "c2025"]], rows, [T],
               "Answered in part: the table does not mark a restart. Each grid's capacity in 2025 against 2015 (new reactors and closures are "
               "in it), and each reactor's rises in rated capacity (its positive capacity_change_mw), 2015 to 2026, summed by its grid.")
    g["y"] = g.ts_utc.str[:4]; pv = g.pivot(index="grid", columns="y", values="value").fillna(0.0)
    ch = pv["2025"] - pv["2015"]
    set_("q729", f, "grids", len(pv)); set_("q729", f, "top_grid_net", ch.idxmax()); set_("q729", f, "top_grid_net_mw", float(ch.max()))
    set_("q729", f, "grids_lower_2025", int((ch < 0).sum()))
    cc = nf[(nf.variable == "capacity_change_mw") & nf.ts_utc.str[:4].astype(int).between(2015, 2026) & (nf.value > 0)]
    up = cc.groupby("x_ba").value.sum()
    set_("q729", f, "top_grid_rises", up.idxmax()); set_("q729", f, "top_grid_rises_mw", float(up.max())); set_("q729", f, "us_rises_mw", float(up.sum()))
    A["q729"]["sentence"] = (f"The SOCO grid gained the most nuclear capacity, {f['top_grid_net_mw']:,.0f} MW from 2015 to 2025 (new reactors are in it); by rises "
                             f"in existing reactors' ratings PJM led, {f['top_grid_rises_mw']:,.0f} MW of {f['us_rises_mw']:,.0f} MW in the country since 2015.")

    # ================= MD. Prices and forecasts
    T = "node_basis_summary"
    nb = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_market", "x_class", "x_stat"])
    nb = nb[(nb.x_market == "dam") & (nb.x_class == "all") & nb.ts_utc.str[:7].isin(["2025-12", "2026-07"])
            & nb.x_stat.isin(["basis_p10", "basis_p50", "basis_p90", "points", "days", "spread_4h_p50", "hub_spread_4h"])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.x_stat}_{r.ts_utc[:7]}", r.ts_utc[:7]) for r in nb.itertuples()]
    spec = [["val", f"{s_}_{m_}", f"{s_}_{m_}"] for s_ in ("basis_p10", "basis_p50", "basis_p90", "points", "days", "spread_4h_p50", "hub_spread_4h") for m_ in ("2025-12", "2026-07")]
    spec += [["diff", f"p90_minus_p10_{m_}", f"basis_p90_{m_}", f"basis_p10_{m_}"] for m_ in ("2025-12", "2026-07")]
    spec += [["ratio", "spread_dec_over_jul", "p90_minus_p10_2025-12", "p90_minus_p10_2026-07"]]
    f = answer("q730", "How far do Texas's settlement points stray from the hub's price in December, against July?", "", spec, rows, [T],
               "ERCOT's resource nodes in the day-ahead market: each node's mean daily basis to the hub average over the month, then the "
               "nodes' 10th, 50th and 90th percentiles; December 2025 and July 2026 (the table holds October 2025 to October 2026).")
    A["q730"]["sentence"] = (f"Further in December: the middle 80% of ERCOT's nodes ran from ${f['basis_p10_2025-12']:.2f} to ${f['basis_p90_2025-12']:.2f} a MWh off "
                             f"the hub in December 2025, a span of ${f['p90_minus_p10_2025-12']:.2f}, against ${f['p90_minus_p10_2026-07']:.2f} in July 2026 "
                             f"({f['spread_dec_over_jul']:.1f} times).")

    for q_, T_, what in (("q731", "predict_demand_backtest", "demand"), ("q732", "predict_price_backtest", "prices")):
        cols = read(T_, usecols=None, chunks=True)
        ch0 = next(iter(cols))
        f = answer(q_, {"q731": "How far off was the ERW's own forecast of demand on Thanksgiving and Christmas Day, against ordinary days?",
                        "q732": "Is the ERW's own price forecast further off in winter than in summer?"}[q_], "", [], [], [T_],
                   f"Refused as asked: the backtest table holds the ERW's forecasts and their bands (x_lo, x_hi), not the {what} that happened, so no error is measured from it.")   # as q701's refusal: its files are written, the sentence says refused
        set_(q_, f, "refused", f"the backtest holds the forecasts and their bands, not the {'demand' if q_ == 'q731' else 'prices'} that happened")
        assert "value" in ch0.columns and not any(c in ch0.columns for c in ("actual", "observed", "x_actual"))
        A[q_]["sentence"] = (f"Refused as asked: the table holds the ERW's forecasts of {what} and their bands only, not what happened, so how far off they "
                             f"were cannot be measured from it.")

    # ---------------- q733: California's most binding limit last December
    T = "constraints_binding_hourly"
    parts = []
    for ch in read(T, usecols=["entity", "ts_utc", "value", "x_constraint"], chunks=True):
        ch = ch[ch.entity.str.startswith("caiso:") & (ch.ts_utc >= "2025-12-01") & (ch.ts_utc < "2026-01-01T09")]
        if len(ch): parts.append(ch)
    c = pd.concat(parts); c = c[day_of(c.ts_utc, "America/Los_Angeles").str[:7] == "2025-12"]
    h = c.groupby(["x_constraint", "ts_utc"]).value.max().reset_index()
    n = h.groupby("x_constraint").size()
    top = sorted(n[n == n.max()].index)[-1]
    ht = h[h.x_constraint == top]
    rows = [row(T, "caiso:" + top, "shadow_price_dam_hour_max", r.ts_utc, r.value, "top", top) for r in ht.itertuples()]
    f = answer("q733", "Which of California's transmission limits bound for the most hours last December, and at what cost a MWh?", "",
               [["count", "top_hours", "top"], ["mean", "top_mean_usd", "top"]], rows, [T],
               "CAISO's day-ahead binding constraints, the hours of December 2025 (Pacific days). A constraint the operator lists under several "
               "causes in an hour is counted once, at the highest of its shadow prices that hour. A shadow price is the value of a MW more "
               "on the limit, not a cost anyone paid.")
    set_("q733", f, "constraints", int(n.size)); set_("q733", f, "top", top); set_("q733", f, "all_hours_any", int(h.ts_utc.nunique()))
    A["q733"]["sentence"] = (f"CAISO's limit {top.strip()} (El Cajon to Loscochs, 69 kV) bound in {f['top_hours']} of December 2025's 744 hours, at a mean "
                             f"shadow price of ${f['top_mean_usd']:.2f} a MWh; {f['constraints']} of CAISO's limits bound that month.")

    # ---------------- q734: energy per AI question, as published
    T = "ai_energy_published"
    ai = read(T)
    UNIT = {"Wh": 1, "kWh": 1e3, "MWh": 1e6, "TWh": 1e12}
    ai["wh"] = ai.x_value.astype(float) * ai.x_unit.map(UNIT)
    one = ai[ai.x_measures.isin(["energy per prompt", "energy per query", "energy per inference"])]
    k = ai[ai.x_measures.str.startswith("energy per 1,000 inferences")]
    rows = [row(T, r.event_id, "wh_per_query", r.event_date + "T00:00:00Z", r.wh, "one", r.event_id) for r in one.itertuples()]
    rows += [row(T, r.event_id, "wh_per_inference", r.event_date + "T00:00:00Z", r.wh / 1000, "k", r.event_id) for r in k.itertuples()]
    f = answer("q734", "How much energy does one question to an AI chatbot use, from the lowest published figure to the highest?", "",
               [["min", "lowest_wh", "one"], ["max", "highest_wh", "one"], ["argmax", "highest_id", "one"],
                ["count", "single_figures", "one"], ["count", "per1000_figures", "k"]], rows, [T],
               "The figures printed for the energy of one prompt, query or inference, as each publisher measured it (their bases differ: a "
               "median prompt, an average query, a study's own models); the study figures per 1,000 inferences are divided by 1,000 and kept apart.")
    for r in k.itertuples():
        set_("q734", f, f"wh_per_inference_{r.event_id}", float(r.wh / 1000))
    set_("q734", f, "lowest_ids", ",".join(sorted(one[one.wh == one.wh.min()].event_id)))   # two figures tie at the lowest
    A["q734"]["sentence"] = (f"The published figures for the energy of one prompt or query run from {f['lowest_wh']:.2f} Wh ({f['lowest_ids']}) to "
                             f"{f['highest_wh']:.2f} Wh ({f['highest_id']}), {f['single_figures']} figures in all, each on its publisher's own basis.")

    # ================= ME. What is being built
    T = "interconnection_durations"
    idur = read(T, usecols=["entity_id", "fuel", "operation_year", "months_to_operation"])
    idur = idur[idur.fuel.isin(["Battery", "Gas"])].copy(); oy = idur.operation_year.astype(int)
    idur["per"] = None; idur.loc[oy.between(2016, 2020), "per"] = "2016_2020"; idur.loc[oy.between(2021, 2025), "per"] = "2021_2025"
    idur = idur[idur.per.notna()]
    rows = [row(T, r.entity_id, "months_to_operation", f"{int(r.operation_year)}-01-01T00:00:00Z", r.months_to_operation, f"{r.fuel}_{r.per}", r.fuel) for r in idur.itertuples()]
    spec = []
    for fu in ("Battery", "Gas"):
        for pe in ("2016_2020", "2021_2025"):
            spec += [["count", f"n_{fu}_{pe}", f"{fu}_{pe}"]]
    f = answer("q735", "How long do batteries wait from asking to connect to switching on, against gas plants, and is the wait longer than five years ago?", "",
               spec, rows, [T],
               "Berkeley Lab's Queued Up: every completed project with a request date and an operation date, months between them, by the year "
               "it began operating (2016 to 2020 against 2021 to 2025). Batteries alone and gas alone; hybrids are left out.")
    for fu in ("Battery", "Gas"):
        for pe in ("2016_2020", "2021_2025"):
            set_("q735", f, f"median_months_{fu}_{pe}", float(idur[(idur.fuel == fu) & (idur.per == pe)].months_to_operation.astype(float).median()))
    A["q735"]["sentence"] = (f"Batteries that began running in 2021 to 2025 had waited a median {f['median_months_Battery_2021_2025']:.0f} months from asking to "
                             f"connect, against {f['median_months_Battery_2016_2020']:.0f} months for those of 2016 to 2020 ({f['n_Battery_2016_2020']} projects); "
                             f"gas plants {f['median_months_Gas_2021_2025']:.0f} against {f['median_months_Gas_2016_2020']:.0f}.")

    T = "caiso_interconnection_queue"
    cq = read(T, usecols=["entity_id", "capacity_mw", "status", "fuel_technology", "proposed_in_service_date"])
    act = cq[cq.status == "active"]
    nod = int(act.proposed_in_service_date.isna().sum() + (act.proposed_in_service_date.astype(str).str.strip() == "").sum())
    a7 = act[act.proposed_in_service_date.astype(str).str[:4] == "2027"].copy()
    a7["k"] = a7.fuel_technology.map(lambda ft: "storage" if ft == "Storage" else "solar" if ft == "Photovoltaic"
                                     else "hybrid_solar_storage" if ft in ("Photovoltaic + Storage", "Storage + Photovoltaic") else "other")
    rows = [row(T, r.entity_id, "capacity_mw", "2027-01-01T00:00:00Z", float(r.capacity_mw) if pd.notna(r.capacity_mw) else 0.0, r.k, r.fuel_technology) for r in a7.itertuples()]
    spec = []
    for k_ in ("storage", "solar", "hybrid_solar_storage", "other"):
        spec += [["sum", f"mw_{k_}", k_], ["count", f"n_{k_}", k_]]
    f = answer("q736", "How many GW of batteries does California's queue expect to switch on in 2027, against solar?", "", spec, rows, [T],
               "Answered in part: CAISO's active queue positions whose proposed in-service date falls in 2027, by CAISO's fuel words. A hybrid's "
               "capacity is not split between its solar and its storage, so hybrids are counted apart. A queue position is not a plant.")
    set_("q736", f, "active_no_date", nod)
    A["q736"]["sentence"] = (f"Batteries alone: {f['mw_storage'] / 1000:.1f} GW in {f['n_storage']} positions; solar alone {f['mw_solar'] / 1000:.1f} GW; "
                             f"solar with storage {f['mw_hybrid_solar_storage'] / 1000:.1f} GW in {f['n_hybrid_solar_storage']}, all proposed for 2027.")

    T = "ercot_node_planned_generation"
    ng = read(T)
    q_cols = [c_ for c_ in ng.columns if c_.startswith("x_queue_") and c_.endswith("_mw")]
    neg = int((ng[q_cols].astype(float) < 0).any(axis=1).sum())
    cty = ng.groupby("x_county")[["x_queue_storage_mw", "x_eia_storage_mw", "x_queue_gas_mw"]].agg(["min", "max"])
    for c_ in ("x_queue_storage_mw", "x_eia_storage_mw", "x_queue_gas_mw"):
        assert (cty[(c_, "min")] == cty[(c_, "max")]).all(), c_
    cty = ng.groupby("x_county")[["x_queue_storage_mw", "x_eia_storage_mw", "x_queue_gas_mw"]].first()
    rows = [row(T, "county:" + k_, "x_queue_storage_mw", "2026-10-23T00:00:00Z", v.x_queue_storage_mw, "q", k_) for k_, v in cty.iterrows()]
    rows += [row(T, "county:" + k_, "x_eia_storage_mw", "2026-10-23T00:00:00Z", v.x_eia_storage_mw, "e", k_) for k_, v in cty.iterrows()]
    f = answer("q737", "Which Texas county has the most batteries planned near ERCOT's price nodes?", "",
               [["argmax", "top_queue_county", "q"], ["max", "top_queue_storage_mw", "q"], ["argmax", "top_eia_county", "e"], ["max", "top_eia_storage_mw", "e"],
                ["count", "counties", "q"], ["sum", "queue_storage_mw_all", "q"]], rows, [T],
               "The counties of ERCOT's placed resource nodes (148): storage MW in ERCOT's active interconnection queue and in EIA-860M's "
               "planned generators, as the ERW's table gives each county once. A project in the queue is not a plant.")
    set_("q737", f, "node_rows_with_a_negative_mw", neg); set_("q737", f, "top_queue_county_gas_mw", float(cty.loc[f["top_queue_county"], "x_queue_gas_mw"]))
    A["q737"]["sentence"] = (f"Harris County: {f['top_queue_storage_mw'] / 1000:.1f} GW of storage in ERCOT's queue, the most of {f['counties']} counties; "
                             f"in EIA's planned list Brazoria County leads, {f['top_eia_storage_mw']:,.0f} MW.")

    T = "eia_aeo_emm_regions"
    ae = read(T, usecols=["entity", "ts_utc", "value", "x_region", "x_region_name"])
    sid = ae.entity.str.split(":").str[2]
    ae = ae[sid.str.startswith("cnsm_NA_elep_NA_elc_NA_") & sid.str.endswith("_blnkwh")]
    path = ae[ae.x_region.isin(["5-0", "5-1"])]   # round Y37 (Y26's run): the US and the Texas Reliability Entity region, every year held
    ae = ae[ae.ts_utc.str[:4].isin(["2025", "2030"])]
    rows = [row(T, r.entity, "total_sales_mwh", r.ts_utc, r.value, ("us" if r.x_region == "5-0" else "r") + r.ts_utc[:4], r.x_region_name) for r in ae.itertuples()]
    rows += [row(T, r.entity, "total_sales_mwh", r.ts_utc, r.value, ("uspath" if r.x_region == "5-0" else "trepath"), r.ts_utc[:4])
             for r in path.itertuples()]
    f = answer("q738", "Which region does the government's 2026 outlook expect to add the most electricity use by 2030?", "",
               [["val", "us_2025_mwh", "us2025"], ["val", "us_2030_mwh", "us2030"], ["pct", "us_growth_pct", "us_2030_mwh", "us_2025_mwh"], ["count", "regions", "r2025"]], rows, [T],
               "EIA's Annual Energy Outlook 2026, Table 54, the Counterfactual Baseline case (AEO2026 names no Reference case): electricity "
               "sales to customers by Electricity Market Module region, 2025 against 2030. A projection, not a forecast of record.")
    ae = ae.assign(y=ae.ts_utc.str[:4]); pv = ae[ae.x_region != "5-0"].pivot(index="x_region_name", columns="y", values="value")
    gr = pv["2030"] - pv["2025"]; pc = pv["2030"] / pv["2025"]
    set_("q738", f, "top_twh_region", gr.idxmax()); set_("q738", f, "top_twh", float(gr.max() / 1e6))
    set_("q738", f, "top_pct_region", pc.idxmax()); set_("q738", f, "top_pct", float(100 * (pc.max() - 1)))
    set_("q738", f, "us_2025_twh", f["us_2025_mwh"] / 1e6); set_("q738", f, "us_2030_twh", f["us_2030_mwh"] / 1e6)
    set_("q738", f, "regions_falling", int((gr < 0).sum()))
    for r in path.itertuples():
        set_("q738", f, ("us" if r.x_region == "5-0" else "tre") + f"_twh_{r.ts_utc[:4]}", float(r.value) / 1e6)
    code = ae[ae.x_region != "5-0"].drop_duplicates("x_region_name").set_index("x_region_name").x_region
    for name, v in gr.items():
        set_("q738", f, f"added_twh_{code[name]}", float(v) / 1e6)
    A["q738"]["sentence"] = (f"The Texas Reliability Entity region: {f['top_twh']:.0f} TWh more in 2030 than in 2025, the most of {f['regions']} regions; the fastest growth is "
                             f"the Southwest's, {f['top_pct']:.0f}%. The country: {f['us_2025_twh']:,.0f} to {f['us_2030_twh']:,.0f} TWh.")

    # ================= MF. Small and many
    T = "eia861_short_form"
    sf = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_state", "x_utility_number"])
    sf = sf[sf.ts_utc.str[:4] == "2025"]
    rv = sf[sf.variable == "total_revenue"].groupby("x_state").value.sum(); sl = sf[sf.variable == "total_sales"].groupby("x_state").value.sum()
    sts = sorted(st for st in rv.index if sl.get(st, 0) > 0)
    rows = [row(T, f"state:{st}", "total_revenue", "2025-01-01T00:00:00Z", rv[st], "rev_" + st, st) for st in sts]
    rows += [row(T, f"state:{st}", "total_sales", "2025-01-01T00:00:00Z", sl[st], "sal_" + st, st) for st in sts]
    spec = []
    for st in sts:
        spec += [["sum", f"rev_{st}", f"rev_{st}"], ["sum", f"sal_{st}", f"sal_{st}"], ["ratio", f"usd_mwh_{st}", f"rev_{st}", f"sal_{st}"], ["scale", f"cents_{st}", f"usd_mwh_{st}", 0.1]]
    f = answer("q739", "In which state do small utilities charge homes the most for a kWh?", "", spec, rows, [T],
               "Answered in part: EIA-861's short form gives each small utility's revenue and sales for all its customers, not homes alone. "
               "Revenue over sales by state, 2025, cents a kWh.")
    c_ = {st: f[f"cents_{st}"] for st in sts}
    t_ = max(c_, key=c_.get); lo = min(c_, key=c_.get)
    set_("q739", f, "states", len(sts)); set_("q739", f, "top_state", t_); set_("q739", f, "top_cents", c_[t_]); set_("q739", f, "low_state", lo); set_("q739", f, "low_cents", c_[lo])
    set_("q739", f, "top_utilities", int(sf[(sf.x_state == t_) & (sf.variable == "total_revenue")].x_utility_number.nunique()))
    set_("q739", f, "all_cents", float(100 * rv.sum() / (1000 * sl.sum())))
    A["q739"]["sentence"] = (f"Alaska: its {f['top_utilities']} small utilities took {f['top_cents']:.1f} cents a kWh on average in 2025, against "
                             f"{f['all_cents']:.1f} cents for small utilities in all; New York's the least, {f['low_cents']:.1f} cents.")

    T = "eia861_distributed_generation"
    dg = read(T, usecols=["variable", "ts_utc", "value", "x_state"])
    dg = dg[(dg.ts_utc.str[:4] == "2025") & dg.variable.str.endswith("_capacity_total")].copy()
    dg["k"] = dg.variable.str[:-len("_capacity_total")]
    cap = dg.groupby(["x_state", "k"]).value.sum()
    tot = cap.xs("total", level="k")
    rows = [row(T, f"state:{st}", "total_capacity_total", "2025-01-01T00:00:00Z", v, "tot", st) for st, v in tot.items()]
    f = answer("q740", "Which state has the most power from small generators that are not net metered, and of what kind?", "",
               [["argmax", "top_state", "tot"], ["max", "top_mw", "tot"], ["sum", "us_mw", "tot"], ["count", "states", "tot"]], rows, [T],
               "Answered in part: EIA-861's distributed generation not net metered, the utilities' own rows for 2025 (the state-level sheets "
               "of 2023 on are not in the table), capacity in MW by state and technology.")
    kinds = cap.xs(f["top_state"], level="x_state").drop("total")
    set_("q740", f, "top_state_kind", kinds.idxmax()); set_("q740", f, "top_state_kind_mw", float(kinds.max()))
    A["q740"]["sentence"] = (f"Texas: {f['top_mw']:,.0f} MW of small generators that are not net metered, as its utilities reported them for 2025, "
                             f"{f['top_state_kind_mw']:,.0f} MW of it solar; {f['us_mw']:,.0f} MW in the country.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_am.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAM.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
