"""Chain 920, Part AN, route 1: answer the twenty questions of questions_an.md (q741 to q760) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q741.csv to q760.csv,
their .py and .do files, and answersAN.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_an.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(741, 761)]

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

    def et_day(ts):
        return pd.to_datetime(ts, utc=True).dt.tz_convert(ET).dt.strftime("%Y-%m-%d")

    def wd(y):
        return [f"{y}-12-{k:02d}" for k in range(2, 21) if _dt.date(y, 12, k).weekday() < 5]

    def inter(T, since, until=None):
        parts = []
        for ch in read(T, usecols=["ba", "x_diba", "ts_utc", "value"], chunks=True):
            ch = ch[ch.ts_utc >= since]
            if until:
                ch = ch[ch.ts_utc < until]
            parts.append(ch)
        g = pd.concat(parts)
        g["a"] = g.ba.str.upper(); g["b"] = g.x_diba
        return g

    def pairs_on(g, days):
        g = g[g.a < g.b].copy()
        g["day"] = et_day(g.ts_utc)
        g = g[g.day.isin(days)]
        g["pair"] = g.a + "-" + g.b
        s = g.groupby(["pair", "day"]).value.agg(["sum", "size"])
        g["absv"] = g.value.abs()
        s["abs"] = g.groupby(["pair", "day"]).absv.sum()
        return s

    # ================= NA. Trade across the wires at the holidays
    # ---------------- q741: the pair that sent the most on Christmas Day 2023
    T = "eia930_ba_interchange_hourly_2023"
    W = wd(2023); days = W + ["2023-12-25"]
    s = pairs_on(inter(T, "2023-12-01"), days)
    cnt = s["size"].unstack()
    whole = cnt.index[(cnt.reindex(columns=days) == 24).all(axis=1)]
    net = s["sum"].unstack().loc[whole]
    xmas = net["2023-12-25"].abs(); ordin = net[W].abs().mean(axis=1)
    rows = [row(T, p, "christmas_net_mwh", "2023-12-25T05:00:00Z", xmas[p], "xmas", p) for p in whole] + \
           [row(T, p, "ordinary_weekday_net_mwh", "2023-12-02T05:00:00Z", ordin[p], "ordinary", p) for p in whole]
    f = answer("q741", "On Christmas Day 2023, which pair of neighbouring grids sent the most power between them, and is it the same pair as on an ordinary December weekday?", "", [], rows, [T],
               "EIA-930 hourly interchange, each pair read from the report of the grid whose code sorts first; the day's net flow between the two, "
               "in MWh, on EIA's Eastern days. Ordinary weekdays: the weekdays of 2 to 20 December 2023. Pairs with all 24 hours on every day "
               "used; the pairs include those with Canada's and Mexico's grids.")
    set_("q741", f, "pairs", len(whole)); set_("q741", f, "pairs_left_out", int(len(cnt) - len(whole))); set_("q741", f, "weekdays", len(W))
    t = xmas.idxmax(); o = ordin.idxmax()
    set_("q741", f, "top_xmas", t); set_("q741", f, "top_xmas_mwh", float(xmas[t])); set_("q741", f, "top_xmas_ordinary_mwh", float(ordin[t]))
    set_("q741", f, "top_ordinary", o); set_("q741", f, "top_ordinary_mwh", float(ordin[o]))
    A["q741"]["sentence"] = (f"On Christmas Day 2023 the most power between two neighbouring grids flowed between {t}: {f['top_xmas_mwh']:,.0f} MWh net, "
                             f"against {f['top_xmas_ordinary_mwh']:,.0f} on an ordinary December weekday; on ordinary weekdays the top pair was {o} "
                             f"({f['top_ordinary_mwh']:,.0f} MWh).")

    # ---------------- q742: trade on New Year's Day against December weekdays, the winters of 2018-19 and 2023-24
    rows = []; Ts = []
    f = answer("q742", "Is the power traded between grids on New Year's Day higher or lower than on December weekdays, and has that changed from 2018 to 2024?", "", [], [], [],
               "Answered in part: the interchange tables begin in July 2018, so New Year's Day 2018 is not held. The winters compared are December "
               "2018's weekdays (2 to 20 December) against New Year's Day 2019, and December 2023's against New Year's Day 2024. The power traded is "
               "the sum over the pairs (each read from the grid whose code sorts first) of each hour's flow in either direction, MWh, on Eastern days; "
               "pairs with all 24 hours on every day compared.")
    for tag, Td, Tn, y in (("2018", "eia930_ba_interchange_hourly_2018", "eia930_ba_interchange_hourly_2019", 2018),
                           ("2023", "eia930_ba_interchange_hourly_2023", "eia930_ba_interchange_hourly_2024", 2023)):
        Wy = wd(y); nyd = f"{y + 1}-01-01"
        s = pd.concat([pairs_on(inter(Td, f"{y}-12-01"), Wy), pairs_on(inter(Tn, f"{y + 1}-01-01", f"{y + 1}-01-03"), [nyd])])
        cnt = s["size"].unstack().reindex(columns=Wy + [nyd])
        whole = cnt.index[(cnt == 24).all(axis=1)]
        ab = s["abs"].unstack().loc[whole]
        ordinary = float(ab[Wy].sum(axis=0).mean()); ny = float(ab[nyd].sum())
        set_("q742", f, f"pairs_{tag}", len(whole)); set_("q742", f, f"ordinary_mwh_{tag}", ordinary); set_("q742", f, f"nyd_mwh_{tag}", ny)
        set_("q742", f, f"ratio_{tag}", ny / ordinary)
        rows += [row(Td, "all_pairs", "traded_mwh_ordinary_weekday", f"{y}-12-02T05:00:00Z", ordinary, f"ordinary{tag}", f"December {y} weekdays"),
                 row(Tn, "all_pairs", "traded_mwh_new_years_day", f"{y + 1}-01-01T05:00:00Z", ny, f"nyd{tag}", nyd)]
        Ts += [Td, Tn]
    CSVROWS["q742"] = rows; A["q742"]["tables"] = Ts
    A["q742"]["sentence"] = (f"Lower: on New Year's Day 2024 the grids traded {f['nyd_mwh_2023'] / 1e6:.2f} million MWh, {100 * (1 - f['ratio_2023']):.0f}% less than on "
                             f"an ordinary December 2023 weekday; in the winter of 2018-19 New Year's Day was {100 * (1 - f['ratio_2018']):.0f}% below.")

    # ---------------- q743: Winter Storm Elliott, each grid's net imports against its ordinary December
    T = "eia930_ba_interchange_hourly_2022"
    storm = ["2022-12-23", "2022-12-24", "2022-12-25"]; W = wd(2022)
    g = inter(T, "2022-12-01"); g["day"] = et_day(g.ts_utc); g = g[g.day.isin(W + storm)]
    c = g.groupby(["a", "b", "day"]).size().unstack().reindex(columns=W + storm)
    okp = (c == 24).all(axis=1).groupby(level="a").all()
    ok = okp.index[okp]
    s = g[g.a.isin(ok)].groupby(["a", "day"]).value.sum().unstack()
    imp_s = -s[storm].mean(axis=1); imp_o = -s[W].mean(axis=1); sw = imp_s - imp_o
    rows = [row(T, a, "net_import_mwh_storm_day", "2022-12-23T05:00:00Z", imp_s[a], "storm", a) for a in ok] + \
           [row(T, a, "net_import_mwh_ordinary_weekday", "2022-12-02T05:00:00Z", imp_o[a], "ordinary", a) for a in ok]
    f = answer("q743", "In Winter Storm Elliott (23 to 25 December 2022), which grid's net imports swung furthest from its ordinary December?", "", [], rows, [T],
               "Each grid's net imports: minus the sum of its own interchange reports (positive: it sends power), a day's MWh on Eastern days, the mean of "
               "23 to 25 December 2022 against the mean of 2 to 20 December's weekdays. Grids with every pair whole (24 hours) on every day used.")
    set_("q743", f, "bas", len(ok)); set_("q743", f, "bas_left_out", int(len(okp) - len(ok)))
    t = sw.abs().idxmax(); up = sw.idxmax(); dn = sw.idxmin()
    set_("q743", f, "top", t); set_("q743", f, "top_swing_mwh", float(sw[t])); set_("q743", f, "top_storm_import_mwh", float(imp_s[t])); set_("q743", f, "top_ordinary_import_mwh", float(imp_o[t]))
    set_("q743", f, "top_more_imports", up); set_("q743", f, "top_more_imports_mwh", float(sw[up])); set_("q743", f, "top_less_imports", dn); set_("q743", f, "top_less_imports_mwh", float(sw[dn]))
    def flow(v):
        return f"imported {v:,.0f} MWh a day net" if v >= 0 else f"exported {-v:,.0f} MWh a day net"
    A["q743"]["sentence"] = (f"{t} swung furthest: in Elliott's three days it {flow(f['top_storm_import_mwh'])}, against having {flow(f['top_ordinary_import_mwh'])} on "
                             f"December's weekdays (a swing of {abs(f['top_swing_mwh']):,.0f} MWh a day toward exports); the furthest toward imports was {up}, "
                             f"{f['top_more_imports_mwh']:,.0f} MWh a day more.")

    # ---------------- q744: this December, the share of hours each grid took power from its neighbours
    T = "eia930_ba_interchange_hourly_2026"
    g = inter(T, "2026-12-01T05:00:00Z", "2026-12-14T05:00:00Z")
    npairs = g.groupby("a").b.nunique()
    h = g.groupby(["a", "ts_utc"]).value.agg(["sum", "size"]).reset_index()
    h = h[h["size"] == h.a.map(npairs)]
    held = h.groupby("a").size(); keep = held.index[held >= 0.9 * 312]
    share = h[h.a.isin(keep)].assign(imp=lambda d: d["sum"] < 0).groupby("a").imp.mean() * 100
    rows = [row(T, a, "share_of_hours_importing_pct", "2026-12-01T05:00:00Z", share[a], "share", a) for a in share.index]
    f = answer("q744", "So far this December, which grid has taken power from its neighbours in the largest share of its hours?", "", [], rows, [T],
               "Eastern days 1 to 13 December 2026 (312 hours; the table ends early on 14 December). An hour counts for a grid when every pair it "
               "reported in the window is present; grids with at least 90% of the hours held. Importing: the sum of its own reports below zero.")
    set_("q744", f, "hours_in_window", 312); set_("q744", f, "bas", int(len(share))); set_("q744", f, "bas_left_out", int(len(npairs) - len(share)))
    set_("q744", f, "bas_importing_every_hour", int((share == 100).sum())); set_("q744", f, "bas_exporting_every_hour", int((share == 0).sum()))
    for a in ["CISO", "ERCO", "MISO", "PJM", "SWPP", "NYIS", "ISNE"]:
        if a in share.index:
            set_("q744", f, f"import_share_pct_{a}", float(share[a]))
    A["q744"]["sentence"] = (f"{f['bas_importing_every_hour']} of {f['bas']} grids took power from their neighbours in every hour of 1 to 13 December 2026; of the big "
                             f"grids, California's imported in {f.get('import_share_pct_CISO', float('nan')):.0f}% of hours, New England's in "
                             f"{f.get('import_share_pct_ISNE', float('nan')):.0f}%, Texas's in {f.get('import_share_pct_ERCO', float('nan')):.0f}%.")

    # ================= NB. Pieces of the grid
    def subba(T, since, until=None):
        parts = []
        for ch in read(T, usecols=["entity", "ts_utc", "value", "node"], chunks=True):
            ch = ch[ch.ts_utc >= since]
            if until:
                ch = ch[ch.ts_utc < until]
            parts.append(ch)
        return pd.concat(parts)

    # ---------------- q745: Christmas Day 2020
    T = "eia930_subba_demand_hourly_2020"; W = wd(2020); days = W + ["2020-12-25"]
    g = subba(T, "2020-11-30"); g["day"] = et_day(g.ts_utc); g = g[g.day.isin(days)]
    a = g.groupby(["entity", "day"]).value.agg(["sum", "size"])
    cnt = a["size"].unstack().reindex(columns=days); whole = cnt.index[(cnt == 24).all(axis=1)]
    e = a["sum"].unstack().loc[whole]; base = e[W].mean(axis=1); drop = 1 - e["2020-12-25"] / base
    rows = [row(T, x, "christmas_drop_pct", "2020-12-25T05:00:00Z", 100 * drop[x], "drop", x) for x in whole]
    f = answer("q745", "On Christmas Day 2020, the first Christmas of the pandemic, which piece of a big grid fell furthest below its December weekdays?", "", [], rows, [T],
               "EIA-930 demand by sub-region, Eastern days; Christmas Day's energy against the mean of 2 to 20 December 2020's weekdays (as q722 for 2024). "
               "Sub-regions with all 24 hours on every day used. 'Big': a mean of at least 1,000 MW on those weekdays.")
    set_("q745", f, "subbas", len(whole)); set_("q745", f, "subbas_left_out", int(len(cnt) - len(whole)))
    t = drop.idxmax(); set_("q745", f, "top", t); set_("q745", f, "top_drop_pct", float(100 * drop[t]))
    big = base[base / 24 >= 1000].index; tb = drop[big].idxmax()
    set_("q745", f, "big_subbas", len(big)); set_("q745", f, "top_big", tb); set_("q745", f, "top_big_drop_pct", float(100 * drop[tb]))
    set_("q745", f, "median_drop_pct", float(100 * drop.median()))
    nm5 = g.groupby("entity").node.first()
    A["q745"]["sentence"] = (f"{nm5[t]} ({t.split(':', 1)[1]}): {f['top_drop_pct']:.0f}% below its December weekdays on Christmas Day 2020; {'it is also the furthest of the big sub-regions' if tb == t else f'of the big sub-regions, {nm5[tb]}, ' + format(f['top_big_drop_pct'], '.0f') + '%'}; "
                             f"the median drop was {f['median_drop_pct']:.1f}%.")

    # ---------------- q746: New Year's Eve 2023, 6 pm to midnight Eastern, against the other Sundays
    sund = ["2023-12-03", "2023-12-10", "2023-12-17"]; nye = "2023-12-31"
    g = pd.concat([subba("eia930_subba_demand_hourly_2023", "2023-12-03"), subba("eia930_subba_demand_hourly_2024", "2024-01-01", "2024-01-01T06")])
    t_ = pd.to_datetime(g.ts_utc, utc=True).dt.tz_convert(ET)
    g["day"] = t_.dt.strftime("%Y-%m-%d"); g = g[g.day.isin(sund + [nye]) & (t_.dt.hour >= 18)]
    a = g.groupby(["entity", "day"]).value.agg(["sum", "size"])
    cnt = a["size"].unstack().reindex(columns=sund + [nye]); whole = cnt.index[(cnt == 6).all(axis=1)]
    e = a["sum"].unstack().loc[whole]; base = e[sund].mean(axis=1); base = base[base > 0]
    ch = 100 * (e.loc[base.index, nye] / base - 1)
    rows = [row("eia930_subba_demand_hourly_2023", x, "nye_evening_vs_sundays_pct", "2023-12-31T23:00:00Z", ch[x], "change", x) for x in ch.index]
    f = answer("q746", "Which piece of a big grid ran furthest above or below its other December Thursdays on New Year's Eve 2023, from 6 pm to midnight?", "", [], rows,
               ["eia930_subba_demand_hourly_2023", "eia930_subba_demand_hourly_2024"],
               "Answered in part: 31 December 2023 was a Sunday, so its evening is set against the other Sundays of December before Christmas (3, 10 and 17 "
               "December), not Thursdays. Hours 6 pm to midnight Eastern; the last five fall on 1 January in UTC and are read from the 2024 table. "
               "Sub-regions with all six hours on every evening used; 'big': a mean of at least 1,000 MW on the Sunday evenings.")
    set_("q746", f, "subbas", len(whole)); set_("q746", f, "subbas_left_out", int(len(cnt) - len(whole)))
    up = ch.idxmax(); dn = ch.idxmin()
    set_("q746", f, "top_above", up); set_("q746", f, "top_above_pct", float(ch[up])); set_("q746", f, "top_below", dn); set_("q746", f, "top_below_pct", float(ch[dn]))
    big = base[base / 6 >= 1000].index
    set_("q746", f, "big_subbas", len(big)); set_("q746", f, "big_above", int((ch[big] > 0).sum())); set_("q746", f, "median_pct", float(ch.median()))
    nm6 = g.groupby("entity").node.first()
    A["q746"]["sentence"] = (f"New Year's Eve 2023 was a Sunday: against the other December Sundays' evenings, {nm6[up]} ({up.split(':', 1)[1]}) ran {f['top_above_pct']:+.0f}% and {nm6[dn]} ({dn.split(':', 1)[1]}) "
                             f"{f['top_below_pct']:+.0f}%; the median sub-region {f['median_pct']:+.1f}%.")

    # ---------------- q747: pieces that peak in winter, 2021 and 2022
    f = answer("q747", "Which pieces of the big grids peak in winter rather than in summer, in 2021 and in 2022?", "", [], [], [],
               "Each sub-region's highest hour in January, February and December (winter) against June to September (summer), UTC months of the "
               "year named; sub-regions with at least 90% of the hours of each season held.")
    rows = []; wps = {}
    for y in (2021, 2022):
        T = f"eia930_subba_demand_hourly_{y}"
        g = subba(T, f"{y}-01-01"); m = g.ts_utc.str[5:7].astype(int)
        g["season"] = None; g.loc[m.isin([1, 2, 12]), "season"] = "w"; g.loc[m.isin([6, 7, 8, 9]), "season"] = "s"
        g = g[g.season.notna()]
        a = g.groupby(["entity", "season"]).value.agg(["max", "size"])
        n = a["size"].unstack(); mx = a["max"].unstack()
        ok = n.index[(n.get("w", 0) >= 0.9 * 90 * 24) & (n.get("s", 0) >= 0.9 * 122 * 24)]
        set_("q747", f, f"subbas_{y}", len(ok)); set_("q747", f, f"subbas_left_out_{y}", int(len(n) - len(ok)))
        r = (mx.loc[ok, "w"] / mx.loc[ok, "s"]); wp = r[mx.loc[ok, "w"] > mx.loc[ok, "s"]]
        wps[y] = set(wp.index); set_("q747", f, f"winter_peaking_{y}", len(wp))
        if len(wp):
            set_("q747", f, f"top_{y}", wp.idxmax()); set_("q747", f, f"top_ratio_{y}", float(wp.max()))
        rows += [row(T, x, "winter_over_summer_peak", f"{y}-01-01T00:00:00Z", r[x], f"r{y}", x) for x in ok]
    set_("q747", f, "winter_peaking_both", len(wps[2021] & wps[2022]))
    CSVROWS["q747"] = rows; A["q747"]["tables"] = ["eia930_subba_demand_hourly_2021", "eia930_subba_demand_hourly_2022"]
    A["q747"]["sentence"] = (f"{f['winter_peaking_2021']} of {f['subbas_2021']} sub-regions peaked in winter in 2021 and {f['winter_peaking_2022']} of {f['subbas_2022']} "
                             f"in 2022; {f['winter_peaking_both']} did in both.")

    # ---------------- q748: this December's highest hour against the autumn's
    T = "eia930_subba_demand_hourly"
    g = subba(T, "2026-09-16")
    dec = g[(g.ts_utc >= "2026-12-01T05:00:00Z") & (g.ts_utc < "2026-12-14T05:00:00Z")]
    aut = g[(g.ts_utc >= "2026-09-16T00:00:00Z") & (g.ts_utc < "2026-12-01T05:00:00Z")]
    dm = dec.groupby("entity").value.agg(["max", "size"]); am = aut.groupby("entity").value.agg(["max", "size"])
    allE = g.entity.unique()
    ok = [x for x in allE if x in dm.index and x in am.index and dm.loc[x, "size"] >= 0.9 * 312 and am.loc[x, "size"] >= 0.9 * 1829 and am.loc[x, "max"] > 0]
    rr = (dm.loc[ok, "max"] / am.loc[ok, "max"])
    rows = [row(T, x, "december_max_over_autumn_max", "2026-12-01T05:00:00Z", rr[x], "ratio", x) for x in ok]
    f = answer("q748", "What is the highest hour of demand so far this December in any piece of a big grid, against its highest hour of last summer?", "", [], rows, [T],
               "Answered in part: the table holds the last 90 days only (from 16 September 2026), so December's highest hour (Eastern days 1 to 13 "
               "December) is set against each sub-region's highest from 16 September to 30 November, not last summer. Sub-regions with at least "
               "90% of each window's hours.")
    set_("q748", f, "subbas", len(ok)); set_("q748", f, "subbas_left_out", int(len(allE) - len(ok)))
    t = dm.loc[ok, "max"].idxmax(); set_("q748", f, "top_mw", t); set_("q748", f, "top_mw_dec", float(dm.loc[t, "max"])); set_("q748", f, "top_mw_autumn", float(am.loc[t, "max"]))
    tr = rr.idxmax(); set_("q748", f, "top_ratio", tr); set_("q748", f, "top_ratio_value", float(rr[tr])); set_("q748", f, "above_autumn", int((rr > 1).sum()))
    nm8 = g.groupby("entity").node.first()
    A["q748"]["sentence"] = (f"{nm8[t]} ({t.split(':', 1)[1]}): {f['top_mw_dec']:,.0f} MW, the highest December hour of any sub-region (its autumn high {f['top_mw_autumn']:,.0f} MW); "
                             f"{f['above_autumn']} of {f['subbas']} have already passed their autumn highs.")

    # ================= NC. Cold
    # ---------------- q749: hours below freezing, 25 December to 1 January
    st = read("noaa_region_stations", usecols=["variable", "value", "node", "x_region", "x_lst_offset"])
    st = st[st.variable == "station_weight"]
    w = st.groupby(["x_region", "node"]).value.sum(); off = st.groupby("node").x_lst_offset.first().astype(float).astype(int)
    regs = sorted(st.x_region.unique())
    f = answer("q749", "How many hours below freezing did each grid region have from Christmas to New Year's Day, in 2021, 2022 and 2023?", "", [], [], [],
               "Each station's own local standard days, 25 December to 1 January (192 hours, the last day read from the next year's table); a "
               "region's figure is its stations' hours below 32 F weighted by the station weights of noaa_region_stations, as q724; stations with "
               "all 192 hours used.")
    set_("q749", f, "regions", len(regs)); rows = []; Ts = []
    for y in (2021, 2022, 2023):
        parts = []
        for Tn, lo, hi in ((f"noaa_region_station_hourly_{y}", f"{y}-12-24", None), (f"noaa_region_station_hourly_{y + 1}", None, f"{y + 1}-01-02T12")):
            Ts.append(Tn)
            for ch in read(Tn, usecols=["entity", "ts_utc", "value"], chunks=True):
                if lo:
                    ch = ch[ch.ts_utc >= lo]
                if hi:
                    ch = ch[ch.ts_utc < hi]
                parts.append(ch)
        h = pd.concat(parts); h["st"] = h.entity.str[5:]; h = h[h.st.isin(off.index)]
        loc = pd.to_datetime(h.ts_utc, utc=True) + pd.to_timedelta(h.st.map(off), unit="h")
        dd = loc.dt.strftime("%Y-%m-%d")
        h = h[dd.isin([f"{y}-12-{k}" for k in range(25, 32)] + [f"{y + 1}-01-01"])]
        a = h.groupby("st").value.agg(n="size", cold=lambda v: (v < 32).sum())
        good = a[a.n == 192]
        held = []
        for g_ in regs:
            ww = w[g_]; ww = ww[ww.index.isin(good.index)]
            if len(ww):
                v = float((ww * good.loc[ww.index, "cold"]).sum() / ww.sum())
                set_("q749", f, f"hours_below_32_{g_}_{y}", v); held.append((g_, v))
                rows.append(row(f"noaa_region_station_hourly_{y}", g_, "weighted_hours_below_32f", f"{y}-12-25T00:00:00Z", v, f"y{y}", g_))
        set_("q749", f, f"regions_{y}", len(held)); set_("q749", f, f"coldest_{y}", max(held, key=lambda x: x[1])[0])
        set_("q749", f, f"none_below_{y}", sum(1 for _, v in held if v == 0))
    CSVROWS["q749"] = rows; A["q749"]["tables"] = sorted(set(Ts)) + ["noaa_region_stations"]
    A["q749"]["sentence"] = (f"From Christmas to New Year's Day the most hours below freezing were in {f['coldest_2021']} (2021), {f['coldest_2022']} (2022) and "
                             f"{f['coldest_2023']} (2023), weighted by its stations.")

    # ---------------- q750: the day-ahead forecast on the coldest days
    fc = read("weather_forecast_issued_hourly", usecols=["entity", "variable", "ts_utc", "value"])
    fc = fc[fc.variable == "temperature_f_lead1d"].copy(); fc["s"] = fc.entity.str.split(":").str[1].str[1:]
    parts = []
    for ch in read("noaa_station_weather_hourly", usecols=["variable", "ts_utc", "value", "node"], chunks=True):
        parts.append(ch[(ch.variable == "temperature_f") & (ch.ts_utc >= "2026-11-27")])
    ob = pd.concat(parts).rename(columns={"node": "s", "value": "obs"})
    days = [f"2026-11-{k}" for k in range(27, 31)] + [f"2026-12-{k:02d}" for k in range(1, 7)]
    ob = ob[ob.ts_utc.str[:10].isin(days)]; ob["day"] = ob.ts_utc.str[:10]
    m = ob.merge(fc[["s", "ts_utc", "value"]], on=["s", "ts_utc"], how="left"); m["err"] = (m.value - m.obs).abs()
    sts = sorted(fc.s.unique()); held = sorted(set(sts) & set(m.dropna(subset=["err"]).s))
    f = answer("q750", "How far off was the forecast temperature a day ahead on the coldest days held, against ordinary days?", "", [], [],
               ["weather_forecast_issued_hourly", "noaa_station_weather_hourly"],
               "Answered in part: the forecast table begins on 26 November 2026 and the measured hours end on 7 December 2026. The days compared are the "
               "whole UTC days of 27 November to 6 December; a station's 'coldest days' are its three coldest of them by measured mean, set against "
               "its other days; a day counts with at least 20 measured hours and 20 forecast hours. The error is the absolute difference between the "
               "day-ahead forecast (lead 1 day) and the measured temperature, F, each hour.")
    set_("q750", f, "stations", len(held)); set_("q750", f, "stations_left_out", ",".join(sorted(set(sts) - set(held))))
    ce = []; oe = []; rows = []
    for s_ in held:
        x = m[m.s == s_]
        nobs = x.groupby("day").obs.size(); nerr = x.dropna(subset=["err"]).groupby("day").err.size()
        full = [d for d in days if nobs.get(d, 0) >= 20 and nerr.get(d, 0) >= 20]
        if len(full) < 6:
            continue
        mean_d = x.groupby("day").obs.mean()
        c3 = sorted(full, key=lambda d: mean_d[d])[:3]
        e_c = x[x.day.isin(c3)].err.dropna(); e_o = x[x.day.isin([d for d in full if d not in c3])].err.dropna()
        ce += list(e_c); oe += list(e_o)
        set_("q750", f, f"mae_cold_{s_}", float(e_c.mean())); set_("q750", f, f"mae_other_{s_}", float(e_o.mean()))
        rows += [row("weather_forecast_issued_hourly", s_, "mae_f_coldest_3_days", "2026-11-27T00:00:00Z", e_c.mean(), "cold", s_),
                 row("weather_forecast_issued_hourly", s_, "mae_f_other_days", "2026-11-27T00:00:00Z", e_o.mean(), "other", s_)]
    set_("q750", f, "mae_cold_all", float(pd.Series(ce).mean())); set_("q750", f, "mae_other_all", float(pd.Series(oe).mean()))
    set_("q750", f, "hours_cold", len(ce)); set_("q750", f, "hours_other", len(oe))
    CSVROWS["q750"] = rows
    A["q750"]["sentence"] = (f"On each airport's three coldest days of 27 November to 6 December 2026 the day-ahead forecast was off by {f['mae_cold_all']:.1f} F an hour "
                             f"on average, against {f['mae_other_all']:.1f} F on the other days ({f['stations']} airports).")

    # ---------------- q751: the coldest station on Christmas Eve 2022
    T = "noaa_station_weather_hourly"
    parts = []
    for ch in read(T, usecols=["variable", "ts_utc", "value", "node", "ba"], chunks=True):
        parts.append(ch[(ch.variable == "temperature_f") & (ch.ts_utc >= "2022-12-24") & (ch.ts_utc < "2022-12-26")])
    g = pd.concat(parts)
    off = {"erco": -6, "swpp": -6, "miso": -6, "pjm": -5, "nyis": -5, "isne": -5, "ciso": -8}
    g["day"] = (pd.to_datetime(g.ts_utc, utc=True) + pd.to_timedelta(g.ba.map(off), unit="h")).dt.strftime("%Y-%m-%d")
    g = g[g.day == "2022-12-24"]
    lo = g.groupby("node").value.min(); bam = g.groupby("node").ba.first()
    rows = [row(T, s_, "lowest_temperature_f", "2022-12-24T06:00:00Z", lo[s_], "low", s_) for s_ in lo.index]
    f = answer("q751", "Which weather station among those the grids are measured by recorded the lowest temperature on 24 December 2022, and in which grid?", "", [], rows,
               [T, "noaa_grid_weather_stations"],
               "The lowest measured hourly temperature of 24 December 2022 at each airport station with hours held that day, in the station's grid's "
               "standard time (Central for ERCOT, SPP and MISO; Eastern for PJM, NYISO and ISO-NE; Pacific for CAISO).")
    set_("q751", f, "stations", int(len(lo))); t = lo.idxmin()
    set_("q751", f, "coldest", t); set_("q751", f, "coldest_f", float(lo[t])); set_("q751", f, "coldest_ba", bam[t])
    set_("q751", f, "warmest_low", lo.idxmax()); set_("q751", f, "warmest_low_f", float(lo.max())); set_("q751", f, "below_0f", int((lo < 0).sum()))
    A["q751"]["sentence"] = (f"{t} ({f['coldest_ba'].upper()}): {f['coldest_f']:.1f} F on Christmas Eve 2022, the lowest of {f['stations']} stations; "
                             f"{f['below_0f']} fell below 0 F.")

    # ================= ND. Prices by the hour and the place
    # ---------------- q752: the evening shoulder, December against July
    T = "shoulder_hours_monthly"
    s = read(T, usecols=["entity", "variable", "ts_utc", "value", "freq"])
    s = s[s.variable.isin(["shoulder_hours", "evening_peak_mw"]) & (s.freq == "P1M") & s.ts_utc.str[:7].isin(["2024-07", "2024-12", "2025-07", "2025-12"])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable}_{r.ts_utc[:7]}", r.entity) for r in s.itertuples()]
    f = answer("q752", "How did December's price in the hours between peak and off-peak compare with July's, and how many such hours does December hold?", "", [], rows, [T],
               "Answered in part: the table holds the evening 'shoulder' of net load (the hours, as docs/methods/shoulder_hours.md defines them, and the "
               "evening peak, MW), for ERCOT and California, not prices; the price in those hours is not given. iso:caiso is EIA-930's California "
               "to November 2025; iso:caiso_own is CAISO's own supply from June 2025, never mixed with it.")
    for r in s.itertuples():
        set_("q752", f, f"{r.variable}_{r.entity.split(':')[1]}_{r.ts_utc[:7]}", float(r.value))
    A["q752"]["sentence"] = (f"Answered in part (the table holds hours, not prices): ERCOT's evening shoulder ran {f.get('shoulder_hours_ercot_2025-12', float('nan')):.1f} hours "
                             f"in December 2025 against {f.get('shoulder_hours_ercot_2025-07', float('nan')):.1f} in July 2025.")

    # ---------------- q753: refused as asked
    T = "price_years_by_window"
    pw = read(T, usecols=["x_window", "x_window_kind"])
    f = answer("q753", "In which window of the day did power cost most in winter, against summer?", "", [], [], [T],
               "Refused as asked: the table's windows are spans of years (a year, the last 12 months, all years, all years less an event), not windows of "
               "the day, and it holds no price by time of day.")
    set_("q753", f, "refused", "the windows are spans of years, not times of day")
    print("q753 window kinds:", sorted(pw.x_window_kind.unique()))
    assert not any(k in str(w_).lower() for w_ in pw.x_window.unique() for k in ("hour", "peak", "evening", "morning", "night"))
    A["q753"]["sentence"] = "Refused as asked: the table's windows are spans of years, not windows of the day; it holds no price by time of day."

    # ---------------- q754: ERCOT nodes below the hub in December 2025
    T = "node_basis_daily"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "x_class"], chunks=True):
        parts.append(ch[(ch.variable == "dam_basis") & (ch.ts_utc.str[:7] == "2025-12")])
    g = pd.concat(parts); g = g[~g.x_class.isin(["hub", "zone"])]
    a = g.groupby("entity").value.agg(["sum", "size"]); pts = a[a["size"] == 31]
    pl = read("ercot_node_places", usecols=["x_station", "x_county"]); cmap = dict(zip(pl.x_station.str.upper(), pl.x_county))
    below = pts[pts["sum"] < 0].index
    cty = pd.Series([cmap.get(e.split(":", 1)[1].split("_")[0].upper()) for e in below], index=below)
    rows = [row(T, e, "december_2025_mean_dam_basis", "2025-12-01T00:00:00Z", pts.loc[e, "sum"] / 31, "below", cty[e] or "") for e in below]
    f = answer("q754", "How many ERCOT nodes averaged below the hub across December 2025, and in which counties are most of them?", "", [], rows, [T, "ercot_node_places"],
               "Day-ahead: each settlement point's mean daily basis against HB_HUBAVG over the 31 operating days of December 2025 (all held), hubs and "
               "load zones left out. A point's county: its station (the name before the first underscore) in ercot_node_places; points not matched are "
               "counted apart.")
    set_("q754", f, "points", int(len(pts))); set_("q754", f, "points_left_out", int(len(a) - len(pts))); set_("q754", f, "below_hub", int(len(below)))
    set_("q754", f, "below_no_county", int(cty.isna().sum()))
    vc = cty.dropna().value_counts(); top = max(vc.index, key=lambda c: (vc[c], c))
    set_("q754", f, "top_county", top); set_("q754", f, "top_county_points", int(vc[top])); set_("q754", f, "counties", int(len(vc)))
    A["q754"]["sentence"] = (f"{f['below_hub']} of {f['points']} ERCOT points averaged below the hub in the day-ahead market across December 2025; "
                             f"{top.title()} County had the most of those with a county, {f['top_county_points']}.")

    # ================= NE. Counted at the year's end
    # ---------------- q755: coal mines closed in the last ten years
    T = "msha_coal_mines"
    mm = read(T, usecols=["geo", "status_date", "x_mine_status"])
    yr = pd.to_numeric(mm.status_date.astype(str).str[:4], errors="coerce"); last = int(yr.max())
    cl = mm[mm.x_mine_status.isin(["Abandoned", "Abandoned and Sealed"])].assign(y=yr)
    rec = cl[cl.y >= last - 9].groupby("geo").size()
    rows = [row(T, g_, "mines_closed_last_ten_years", f"{last - 9}-01-01T00:00:00Z", rec[g_], "closed", g_) for g_ in rec.index]
    f = answer("q755", "Which state had the most coal mines close in the last ten years held?", "", [], rows, [T],
               "MSHA's current status: Abandoned or Abandoned and Sealed, with the current status date in the ten years to the newest status date's "
               "year. A mine reopened and closed again counts by its current status date only.")
    set_("q755", f, "latest_status_year", last); set_("q755", f, "closed_no_date", int(cl.y.isna().sum()))
    set_("q755", f, "closed_ten_years", int(rec.sum())); top = max(rec.index, key=lambda g_: (rec[g_], g_))
    set_("q755", f, "top_state", top); set_("q755", f, "top_state_count", int(rec[top])); set_("q755", f, "states", int(len(rec)))
    A["q755"]["sentence"] = (f"{top[3:]}: {f['top_state_count']} coal mines closed from {last - 9} to {last}, the most of {f['states']} states; "
                             f"{f['closed_ten_years']} in all.")

    # ---------------- q756: metro areas' growth, 2020 to 2025
    T = "census_metro_population"
    cp = read(T, usecols=["entity", "variable", "value", "node"])
    cp = cp[cp.entity.str.count(":") == 2]
    pv = cp.pivot(index="entity", columns="variable", values="value"); nm = cp.groupby("entity").node.first()
    gp = pv.population_2025 - pv.population_base_2020; gpc = 100 * (pv.population_2025 / pv.population_base_2020 - 1)
    rows = [row(T, e, "growth_pct_2020_2025", "2025-07-01T00:00:00Z", gpc[e], "pct", nm[e]) for e in pv.index]
    f = answer("q756", "Which metro area grew fastest in people in the latest year held, and by how many?", "", [], rows, [T],
               "Answered in part: the table holds the estimates base of 1 April 2020 and the estimate of 1 July 2025 only, so growth is over those five "
               "years and a quarter, not one year. Whole metropolitan areas (387).")
    set_("q756", f, "metros", int(len(pv))); t = gpc.idxmax(); p = gp.idxmax()
    set_("q756", f, "fastest", nm[t]); set_("q756", f, "fastest_pct", float(gpc[t])); set_("q756", f, "fastest_people", float(gp[t]))
    set_("q756", f, "most_people", nm[p]); set_("q756", f, "most_people_n", float(gp[p])); set_("q756", f, "shrank", int((gp < 0).sum()))
    A["q756"]["sentence"] = (f"{nm[t]}: {f['fastest_pct']:.1f}% more people in July 2025 than in April 2020 ({f['fastest_people']:,.0f}); the most people added, "
                             f"{nm[p]}, {f['most_people_n']:,.0f}.")

    # ---------------- q757: distribution circuits by state, 2025
    T = "eia861_distribution_systems"
    ds = read(T, usecols=["variable", "ts_utc", "value", "x_utility_number", "x_state"])
    ds = ds[(ds.ts_utc.str[:4] == "2025") & (ds.variable == "distribution_circuits")]
    c = ds.groupby("x_state").value.sum(); u = ds.groupby("x_state").x_utility_number.nunique()
    rows = [row(T, s_, "distribution_circuits", "2025-01-01T00:00:00Z", c[s_], "circ", s_) for s_ in c.index]
    f = answer("q757", "Which state has the most electricity distribution systems listed, and how many utilities run them?", "", [], rows, [T],
               "EIA-861, 2025: distribution circuits by state, summed over the utilities that report them, and the count of those utilities. A "
               "utility serving several states is counted in each.")
    set_("q757", f, "states", int(len(c))); t = c.idxmax()
    set_("q757", f, "top_state", t); set_("q757", f, "top_circuits", float(c[t])); set_("q757", f, "top_utilities", int(u[t]))
    mu = u.idxmax(); set_("q757", f, "most_utilities_state", mu); set_("q757", f, "most_utilities", int(u[mu])); set_("q757", f, "circuits_all", float(c.sum()))
    tied = sorted(u[u == u.max()].index)
    A["q757"]["sentence"] = (f"{t}: {f['top_circuits']:,.0f} distribution circuits in 2025, run by {f['top_utilities']} utilities; the most utilities reporting circuits: "
                             f"{' and '.join(tied)}, {f['most_utilities']} each.")

    # ---------------- q758: storage in the queues at the newest snapshot
    T = "iso_queue_snapshot_summary"
    q = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    p3 = q.entity.str.split(":")
    q = q[(p3.str.len() == 3) & p3.str[2].isin(["storage", "solar_storage", "wind_storage"]) & q.variable.isin(["active_mw", "active_count"])]
    q = q.sort_values("ts_utc").groupby(["entity", "variable"]).tail(1)
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "latest", r.ts_utc[:10]) for r in q.itertuples()]
    f = answer("q758", "How much storage was waiting in each grid operator's queue at the newest snapshot, against a year before?", "", [], rows, [T],
               "Answered in part: the table holds two snapshots a week apart (19 and 26 October 2026), not one a year before; the newest for each grid "
               "is given. Storage alone and storage paired with solar or wind are kept apart.")
    for r in q.itertuples():
        g_, fu = r.entity.split(":")[1:]
        set_("q758", f, f"{r.variable}_{g_}_{fu}", float(r.value)); set_("q758", f, f"snapshot_{g_}", r.ts_utc[:10])
    A["q758"]["sentence"] = ("At the newest snapshot: " + "; ".join(f"{g_.upper()} {f[f'active_mw_{g_}_storage'] / 1000:.1f} GW of storage alone"
                                                                    for g_ in ("ercot", "caiso", "spp") if f"active_mw_{g_}_storage" in f) + ".")

    # ---------------- q759: Luxembourg's December against June
    T = "ilr_luxembourg_electricity"
    lx = read(T, usecols=["entity", "variable", "ts_utc", "value", "freq"])
    lx = lx[(lx.variable == "withdrawal") & (lx.freq == "P1M")]
    mo = lx.groupby(lx.ts_utc.str[:7]).value.agg(["sum", "size"])
    yrs = [y for y in range(2017, 2027) if mo["size"].get(f"{y}-12", 0) == 3 and mo["size"].get(f"{y}-06", 0) == 3]
    rows = [row(T, "ilr:lu:three_classes", "withdrawal", f"{y}-{mm_}-01T00:00:00Z", mo.loc[f"{y}-{mm_}", "sum"], f"m{mm_}", str(y)) for y in yrs for mm_ in ("06", "12")]
    f = answer("q759", "How much more electricity does Luxembourg use in December than in June?", "", [], rows, [T],
               "ILR's monthly withdrawals from the grid, the sum of its three customer classes (industrial over 2 GWh a year, professional, "
               "residential), MWh; each year with both months held.")
    set_("q759", f, "years", len(yrs)); rs = []
    for y in yrs:
        dd, jj = float(mo.loc[f"{y}-12", "sum"]), float(mo.loc[f"{y}-06", "sum"])
        set_("q759", f, f"dec_mwh_{y}", dd); set_("q759", f, f"jun_mwh_{y}", jj); set_("q759", f, f"ratio_{y}", dd / jj); rs.append(dd / jj)
    set_("q759", f, "ratio_mean", sum(rs) / len(rs))
    ly = yrs[-1]
    def rel(x):
        return "about the same" if abs(x - 1) < 0.005 else (f"{100 * (x - 1):.1f}% more" if x > 1 else f"{100 * (1 - x):.1f}% less")
    A["q759"]["sentence"] = (f"Not more: in {ly} Luxembourg drew {rel(f[f'ratio_{ly}'])} electricity from the grid in December as in June, and {rel(f['ratio_mean'])} "
                             f"on average over {len(yrs)} years ({yrs[0]} to {ly}).")

    # ---------------- q760: refused as asked
    T = "attention_index_weekly"
    at = read(T, usecols=["entity", "variable", "ts_utc"])
    p3 = at.entity.str.split(":")
    sec = at[(p3.str.len() == 3) & (p3.str[2] == "all") & ~p3.str[1].isin(["energy", "corpus"]) & (at.variable == "attention_index")]
    wk = sorted(sec.ts_utc.str[:10].unique())
    f = answer("q760", "Which energy stories drew the most attention in the weeks of December held?", "", [], [], [T],
               "Refused as asked: the sectors' weekly attention index (attention:<sector>:all) is held from October 2026 only, so no December week of "
               "any sector is held.")
    set_("q760", f, "sector_weeks", len(wk)); set_("q760", f, "first_sector_week", wk[0]); set_("q760", f, "last_sector_week", wk[-1])
    A["q760"]["sentence"] = (f"Refused as asked: the sectors' attention index begins in the week of {wk[0]}; no December week of any sector is held.")

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_an.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAN.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
