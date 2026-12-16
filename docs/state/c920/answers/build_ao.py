"""Chain 920, Part AO, route 1: answer the twenty questions of questions_ao.md (q761 to q780) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q761.csv to q780.csv,
their .py and .do files, and answersAO.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_ao.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(761, 781)]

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
CANADA = {"AESO", "BCHA", "HQT", "IESO", "MHEB", "NBSO", "SPC"}
MEXICO = {"CEN"}


def main():
    import datetime as _dt
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def et_day(ts):
        return pd.to_datetime(ts, utc=True).dt.tz_convert(ET).dt.strftime("%Y-%m-%d")

    def wd(y):
        return [f"{y}-12-{k:02d}" for k in range(2, 21) if _dt.date(y, 12, k).weekday() < 5]

    def chunks(T, cols, keep):
        return pd.concat([keep(ch) for ch in read(T, usecols=cols, chunks=True)])

    # ================= OA. The grids' trade, the winters before
    # ---------------- q761: Christmas Day 2019, the grid that took in the most
    T = "eia930_ba_interchange_hourly_2019"
    W = wd(2019); days = W + ["2019-12-25"]
    g = chunks(T, ["ba", "x_diba", "ts_utc", "value"], lambda c: c[c.ts_utc >= "2019-12-01"])
    g["a"] = g.ba.str.upper(); g["b"] = g.x_diba.str.upper(); g["day"] = et_day(g.ts_utc); g = g[g.day.isin(days)]
    c = g.groupby(["a", "b", "day"]).size().unstack().reindex(columns=days)
    okp = (c == 24).all(axis=1).groupby(level="a").all(); ok = okp.index[okp]
    s = g[g.a.isin(ok)].groupby(["a", "day"]).value.sum().unstack()
    ix = -s["2019-12-25"]; io = -s[W].mean(axis=1)
    rows = [row(T, a, "net_import_mwh_christmas", "2019-12-25T05:00:00Z", ix[a], "xmas", a) for a in ok] + \
           [row(T, a, "net_import_mwh_ordinary_weekday", "2019-12-02T05:00:00Z", io[a], "ordinary", a) for a in ok]
    f = answer("q761", "On Christmas Day 2019, which grid took in the most power from its neighbours, against its ordinary December weekdays?", "", [], rows, [T],
               "Each grid's net imports: minus the sum of its own interchange reports (positive: it sends power), a day's MWh on EIA's Eastern days; "
               "Christmas Day 2019 (a Wednesday) against the mean of 2 to 20 December 2019's weekdays. Grids with every pair whole (24 hours) on every "
               "day used.")
    set_("q761", f, "bas", len(ok)); set_("q761", f, "bas_left_out", int(len(okp) - len(ok)))
    t = ix.idxmax(); set_("q761", f, "top_xmas_import", t); set_("q761", f, "top_xmas_import_mwh", float(ix[t])); set_("q761", f, "top_xmas_ordinary_mwh", float(io[t]))
    d = ix - io; up = d.idxmax()
    set_("q761", f, "top_rise", up); set_("q761", f, "top_rise_mwh", float(d[up])); set_("q761", f, "top_rise_xmas_mwh", float(ix[up])); set_("q761", f, "top_rise_ordinary_mwh", float(io[up]))
    A["q761"]["sentence"] = (f"{t} took in the most on Christmas Day 2019: {f['top_xmas_import_mwh']:,.0f} MWh net from its neighbours, against "
                             f"{f['top_xmas_ordinary_mwh']:,.0f} on an ordinary December weekday; the largest swing toward imports was {up}'s: it sent out "
                             f"{-f['top_rise_xmas_mwh']:,.0f} MWh net on Christmas Day against {-f['top_rise_ordinary_mwh']:,.0f} on its weekdays.")
    assert f["top_rise_xmas_mwh"] < 0 and f["top_rise_ordinary_mwh"] < 0 and f["top_xmas_import_mwh"] > 0

    # ---------------- q762: December 2020 against December 2021
    f = answer("q762", "In December 2020, the first winter of the pandemic, did the grids trade more or less power with each other than in December 2021?", "", [], [],
               ["eia930_ba_interchange_hourly_2020", "eia930_ba_interchange_hourly_2021"],
               "The power traded: each hour's flow in either direction, summed over the pairs (each read from the report of the grid whose code sorts "
               "first), UTC months; pairs with all 744 hours of December in both years.")
    fl = {}
    for y in (2020, 2021):
        T = f"eia930_ba_interchange_hourly_{y}"
        g = chunks(T, ["ba", "x_diba", "ts_utc", "value"], lambda c, y=y: c[c.ts_utc.str[:7] == f"{y}-12"])
        g["a"] = g.ba.str.upper(); g["b"] = g.x_diba.str.upper(); g = g[g.a < g.b]
        g["absv"] = g.value.abs()
        a = g.groupby(["a", "b"]).absv.agg(["sum", "size"])
        fl[y] = a[a["size"] == 744]["sum"]
        set_("q762", f, f"pairs_whole_{y}", int(len(fl[y]))); set_("q762", f, f"pairs_left_out_{y}", int(len(a) - len(fl[y])))
    both = fl[2020].index.intersection(fl[2021].index)
    set_("q762", f, "pairs_both", int(len(both)))
    rows = []
    for y in (2020, 2021):
        v = float(fl[y].loc[both].sum() / 31); set_("q762", f, f"traded_mwh_per_day_{y}", v)
        rows.append(row(f"eia930_ba_interchange_hourly_{y}", "all_pairs", "traded_mwh_per_day", f"{y}-12-01T00:00:00Z", v, f"y{y}", f"December {y}"))
    set_("q762", f, "change_pct", 100 * (f["traded_mwh_per_day_2021"] / f["traded_mwh_per_day_2020"] - 1))
    CSVROWS["q762"] = rows
    A["q762"]["sentence"] = (f"Less: in December 2020 the grids traded {f['traded_mwh_per_day_2020'] / 1e6:.2f} million MWh a day, and in December 2021 "
                             f"{f['traded_mwh_per_day_2021'] / 1e6:.2f} million, {f['change_pct']:.1f}% more ({f['pairs_both']} pairs whole in both).")

    # ---------------- q763: the winter events, the pair that carried the most
    T = "interchange_event_pairs"
    E = ["uri_2021", "elliott_2022", "cold_2025", "cold_2026"]
    ev = read(T, usecols=["entity", "value", "x_level", "x_event", "x_role", "ts_utc", "x_year"])
    ev = ev[(ev.x_level == "ba") & ev.x_event.isin(E)]
    f = answer("q763", "In the winter events the ERW lists, which pair of grids carried the most power between them?", "", [], [], [T],
               "The ERW's events of /events that fall in winter: Winter Storm Uri (2021), Elliott (2022) and the cold of 2025 and 2026. Each pair of "
               "balancing authorities' net interchange over the event's window, MWh, as interchange_pairs gives it (either direction); beside it, the "
               "same pair's mean over the same calendar hours of the other years held.")
    rows = []
    for e in E:
        x = ev[(ev.x_event == e) & (ev.x_role == "event")].set_index("entity").value
        t = x.abs().idxmax(); o = ev[(ev.x_event == e) & (ev.x_role != "event") & (ev.entity == t)].value.abs()
        set_("q763", f, f"top_{e}", t.split(":", 1)[1]); set_("q763", f, f"top_mwh_{e}", float(abs(x[t]))); set_("q763", f, f"pairs_{e}", int(len(x)))
        if len(o):
            set_("q763", f, f"top_other_years_mean_mwh_{e}", float(o.mean())); set_("q763", f, f"top_other_years_{e}", int(len(o)))
        rows.append(row(T, t, "interchange_mwh_event_window", ev[(ev.x_event == e) & (ev.entity == t) & (ev.x_role == "event")].ts_utc.iloc[0], abs(x[t]), e, e))
    for e in ("uri_2021", "elliott_2022"):
        x = ev[(ev.x_event == e) & (ev.x_role == "event")].set_index("entity").value.abs().sort_values(ascending=False, kind="stable")
        for i, p in enumerate(x.index[:5], 1):
            o = ev[(ev.x_event == e) & (ev.x_role != "event") & (ev.entity == p)].value.abs()
            set_("q763", f, f"rank{i}_{e}", p.split(":", 1)[1]); set_("q763", f, f"rank{i}_mwh_{e}", float(x[p]))
            set_("q763", f, f"rank{i}_other_mean_mwh_{e}", float(o.mean()))
            t0 = ev[(ev.x_event == e) & (ev.x_role == "event") & (ev.entity == p)].ts_utc.iloc[0]
            rows.append(row(T, p, "interchange_mwh_event_rank", t0, float(x[p]), f"{e}_rank", f"{e} rank {i}"))
            rows.append(row(T, p, "interchange_mwh_other_years_mean", t0, float(o.mean()), f"{e}_rank_other", f"{e} rank {i}"))
        t = x.index[0]
        for _, r in ev[(ev.x_event == e) & (ev.entity == t)].iterrows():
            set_("q763", f, f"top_year_{r.x_year}_mwh_{e}", float(abs(r.value)))
            rows.append(row(T, t, "interchange_mwh_window_by_year", r.ts_utc, abs(r.value), e, f"{e} {r.x_year}"))
    CSVROWS["q763"] = rows
    A["q763"]["sentence"] = (f"In Winter Storm Uri the pair MISO and PJM carried the most, {f['top_mwh_uri_2021'] / 1e6:.2f} million MWh over the event's window, "
                             f"against {f['top_other_years_mean_mwh_uri_2021'] / 1e6:.2f} million in the same hours of other years; in Elliott it was "
                             f"{f['top_elliott_2022']}, {f['top_mwh_elliott_2022'] / 1e6:.2f} million against {f['top_other_years_mean_mwh_elliott_2022'] / 1e6:.2f}.")
    assert f["top_uri_2021"] == "MISO-PJM"

    # ---------------- q764: the most trading partners
    T = "ba_trade_partners"
    tp = read(T, usecols=["variable", "ts_utc", "value", "x_ba", "x_partner"])
    tp = tp[(tp.variable == "exchange_gross_mwh") & (tp.ts_utc.str[:4] == "2025") & (tp.value > 0)]
    part = tp.groupby("x_ba").x_partner.apply(set)
    rows = [row(T, a, "trading_partners_2025", "2025-01-01T00:00:00Z", len(part[a]), "n", a) for a in part.index]
    f = answer("q764", "Which grid trades power with the most neighbours, and how many of its neighbours are across the border in Canada or Mexico?", "", [], rows, [T],
               "2025, the latest whole year: a partner counts when the gross exchange with it over the year is above zero. Canada's grids in EIA-930: "
               "AESO, BCHA, HQT, IESO, MHEB, NBSO and SPC; Mexico's: CEN.")
    n = part.apply(len); fo = part.apply(lambda p: len(p & (CANADA | MEXICO)))
    set_("q764", f, "bas", int(len(part)))
    t = max(n.index, key=lambda a: (n[a], a)); set_("q764", f, "top", t); set_("q764", f, "top_partners", int(n[t])); set_("q764", f, "top_foreign", int(fo[t]))
    tf = max(fo.index, key=lambda a: (fo[a], a)); set_("q764", f, "most_foreign", tf); set_("q764", f, "most_foreign_n", int(fo[tf]))
    set_("q764", f, "bas_with_foreign", int((fo > 0).sum()))
    A["q764"]["sentence"] = (f"{t}, the Bonneville Power Administration's grid, traded with {f['top_partners']} neighbours in 2025, {f['top_foreign']} of them in Canada; "
                             f"{f['bas_with_foreign']} US grids traded across a border, none with more than {f['most_foreign_n']} foreign neighbours ({tf}).")

    # ---------------- q765: power from Canada, the months held
    T = "eia930_all_interchange"
    ci = chunks(T, ["entity", "ts_utc", "value"], lambda c: c[c.entity == "eia930:US48-CAN"])
    ci["m"] = ci.ts_utc.str[:7]; ci["d"] = ci.ts_utc.str[:10]
    nd = ci.groupby("d").size()
    f = answer("q765", "In which December of the years held did the lower 48 states take the most power from Canada, net?", "", [], [], [T],
               "Answered in part: the table holds 13 September to 12 December 2026 only, so one December, in part. The lower 48's net imports from "
               "Canada: its own report of the US48-CAN pair, sign turned (EIA: positive when the reporting side sends), a UTC day's MWh on average "
               "over the hours held, October and November 2026 and 1 to 12 December 2026.")
    rows = []
    for m, lab in (("2026-10", "oct"), ("2026-11", "nov"), ("2026-12", "dec")):
        x = ci[ci.m == m]; hrs = len(x)
        v = float(-x.value.sum() / (hrs / 24))
        set_("q765", f, f"whole_days_{lab}", int((nd[nd.index.str[:7] == m] == 24).sum())); set_("q765", f, f"hours_{lab}", int(hrs))
        set_("q765", f, f"net_import_mwh_per_day_{lab}", v)
        rows.append(row(T, "eia930:US48-CAN", "net_import_mwh_per_day", f"{m}-01T00:00:00Z", v, lab, m))
    set_("q765", f, "last_day", ci.d.max())
    CSVROWS["q765"] = rows
    A["q765"]["sentence"] = (f"Answered in part (one December held, to the 12th): from 1 to 12 December 2026 the lower 48 took {f['net_import_mwh_per_day_dec']:,.0f} MWh "
                             f"a day net from Canada, against {f['net_import_mwh_per_day_nov']:,.0f} in November and {f['net_import_mwh_per_day_oct']:,.0f} in October.")

    # ================= OB. Demand and the ERW's own forecasts
    # ---------------- q766: the highest December hour, 2015 to 2017
    T = "eia930_all_history"
    h = chunks(T, ["variable", "ts_utc", "value", "ba"], lambda c: c[(c.variable == "demand_mw") & c.ts_utc.str[5:7].isin(["06", "07", "08", "09", "12"])])
    h["y"] = h.ts_utc.str[:4]; h["sea"] = h.ts_utc.str[5:7].map(lambda m: "dec" if m == "12" else "summer")
    f = answer("q766", "Which December had the highest single hour of demand in the lower 48 states, and how near did it come to that year's summer peak?", "", [], [], [T],
               "Answered in part: the table holds July 2015 to June 2018, so Decembers 2015, 2016 and 2017, and no lower-48 series: the sum of the "
               "balancing authorities that report demand in every hour the table holds of that December and of that summer (June to September; "
               "July to September in 2015, from its first hour held), UTC months. A grid left out of a year is counted.")
    rows = []
    for y in ("2015", "2016", "2017"):
        hy = h[h.y == y]; cnt = hy.groupby(["sea", "ba"]).size().unstack(0)
        hd = int(hy[hy.sea == "dec"].ts_utc.nunique()); hs = int(hy[hy.sea == "summer"].ts_utc.nunique())
        set_("q766", f, f"dec_hours_held_{y}", hd); set_("q766", f, f"summer_hours_held_{y}", hs)
        bas = [b for b in cnt.index if cnt.loc[b].get("dec") == hd and cnt.loc[b].get("summer") == hs]
        set_("q766", f, f"bas_{y}", len(bas)); set_("q766", f, f"bas_left_out_{y}", int(len(cnt) - len(bas)))
        tot = hy[hy.ba.isin(bas)].groupby(["sea", "ts_utc"]).value.sum()
        dk = tot["dec"].idxmax(); sk = tot["summer"].idxmax()
        set_("q766", f, f"dec_peak_mw_{y}", float(tot["dec"][dk])); set_("q766", f, f"dec_peak_hour_{y}", dk)
        set_("q766", f, f"summer_peak_mw_{y}", float(tot["summer"][sk])); set_("q766", f, f"dec_over_summer_{y}", float(tot["dec"][dk] / tot["summer"][sk]))
        rows += [row(T, "sum_of_bas", "december_peak_mw", dk, tot["dec"][dk], f"dec{y}", y), row(T, "sum_of_bas", "summer_peak_mw", sk, tot["summer"][sk], f"sum{y}", y)]
    set_("q766", f, "top_dec_ratio_year", max(("2015", "2016", "2017"), key=lambda y: f[f"dec_over_summer_{y}"]))
    CSVROWS["q766"] = rows
    ty = f["top_dec_ratio_year"]
    A["q766"]["sentence"] = (f"Answered in part (2015 to 2017 held): December {ty} came nearest its summer, its highest hour {f[f'dec_peak_mw_{ty}']:,.0f} MW, "
                             f"{100 * f[f'dec_over_summer_{ty}']:.0f}% of that summer's peak; " +
                             "; ".join(f"{y}: {100 * f[f'dec_over_summer_{y}']:.0f}%" for y in ("2015", "2016", "2017")) + ".")

    # ---------------- q767: the latest whole day's mix
    T = "eia930_generation_latest"
    gl = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    gl = gl[(gl.entity == "eia930:US48") & (gl.ts_utc.str[:10] == "2026-12-10")]
    v = gl.groupby("variable").value.sum(); tot = float(v["net_generation_mw"])
    rows = [row(T, "eia930:US48", k, "2026-12-10T00:00:00Z", v[k], "mix", k) for k in v.index]
    f = answer("q767", "In the latest day held, what share of the lower 48's power came from gas, from coal and from the wind?", "", [], rows, [T],
               "Answered in part: the table is a snapshot of 9 December 14:00 to 11 December 06:00 UTC; its one whole UTC day is 10 December 2026. "
               "EIA-930's US48 net generation by source, MWh, over that day's 24 hours.")
    set_("q767", f, "hours", int((gl.variable == "net_generation_mw").sum())); set_("q767", f, "total_mwh", tot)
    for k in ("natural_gas", "coal", "wind", "nuclear", "solar", "hydro"):
        set_("q767", f, f"share_pct_{k}", float(100 * v[f"net_generation_{k}_mw"] / tot))
    A["q767"]["sentence"] = (f"On 10 December 2026 (UTC), gas made {f['share_pct_natural_gas']:.1f}% of the lower 48's power, nuclear {f['share_pct_nuclear']:.1f}%, "
                             f"coal {f['share_pct_coal']:.1f}% and the wind {f['share_pct_wind']:.1f}%.")

    # ---------------- q768: the hourly figures against the annual totals
    T = "eia_annual_crosscheck_ba"
    cc = read(T, usecols=["entity", "variable", "ts_utc", "value"]); cc = cc[cc.variable == "gap_pct"]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "gap", r.ts_utc[:4]) for r in cc.itertuples()]
    f = answer("q768", "For which grids do EIA's hourly figures, added up over a year, differ most from their annual totals?", "", [], rows, [T],
               "Answered in part: the cross-check holds the seven ISOs and the lower 48 for 2023 to 2025. The gap: EIA-930's hourly net generation "
               "summed over the year less EIA-923's annual net generation of the plants coded to the grid, as a percent of EIA-923's; the ISOs "
               "compared (US48 given beside).")
    for r in cc.itertuples():
        set_("q768", f, f"gap_pct_{r.entity.split(':')[1]}_{r.ts_utc[:4]}", float(r.value))
    for y in ("2023", "2024", "2025"):
        x = cc[(cc.ts_utc.str[:4] == y) & (cc.entity != "eia930:US48")].set_index("entity").value
        if len(x):
            t = x.abs().idxmax(); set_("q768", f, f"top_{y}", t.split(":")[1]); set_("q768", f, f"top_gap_pct_{y}", float(x[t]))
    A["q768"]["sentence"] = (f"In 2025 Texas's ERCOT: its hourly figures summed to {abs(f['top_gap_pct_2025']):.1f}% less generation than its plants' annual totals; "
                             f"California's in 2023 and 2024 ({abs(f['top_gap_pct_2023']):.1f}% and {abs(f['top_gap_pct_2024']):.1f}% less); the lower 48 "
                             f"{abs(f['gap_pct_US48_2025']):.1f}% less in 2025.")
    assert f["top_2025"] == "ERCO" and f["top_gap_pct_2025"] < 0 and f["gap_pct_US48_2025"] < 0

    # ---------------- q769 and q770: refused as asked
    for q_, T_, what in (("q769", "predict_demand_forecasts", "demand"), ("q770", "predict_price_forecasts", "price")):
        p = read(T_, usecols=["x_target_day"])
        dd = sorted(p.x_target_day.unique())
        f = answer(q_, {"q769": "What does the ERW's own demand forecast expect for Christmas Day 2026, against the days around it?",
                        "q770": "What does the ERW's own price forecast expect for the last week of December 2026, against the first?"}[q_], "", [], [], [T_],
                   f"Refused as asked: the ERW's {what} forecasts held are for six target days, 27 November to 16 December 2026; no forecast of "
                   f"{'Christmas Day' if q_ == 'q769' else 'the last week of December'} is held.")
        set_(q_, f, "target_days", len(dd)); set_(q_, f, "last_target_day", dd[-1])
        A[q_]["sentence"] = (f"Refused as asked: the ERW's {what} forecasts held end with the target day {dd[-1]}; none is held for "
                             f"{'Christmas Day' if q_ == 'q769' else 'the last week of December'}.")

    # ================= OC. Cold and alerts
    # ---------------- q771: Christmas to New Year's Day, 2019 against 2024
    st = read("noaa_region_stations", usecols=["variable", "value", "node", "x_region", "x_lst_offset"])
    st = st[st.variable == "station_weight"]
    w = st.groupby(["x_region", "node"]).value.sum(); off = st.groupby("node").x_lst_offset.first().astype(float).astype(int)
    regs = sorted(st.x_region.unique())
    f = answer("q771", "Was the week from Christmas to New Year's Day warmer in 2024 than in 2019, region by region?", "", [], [], [],
               "Each station's own local standard days, 25 December to 1 January (192 hours, the last day read from the next year's table); a region's "
               "figure is its stations' mean temperature, F, weighted by the station weights of noaa_region_stations, as q724 and q749; stations with all "
               "192 hours used.")
    rows = []; Ts = ["noaa_region_stations"]
    for y in (2019, 2024):
        parts = []
        for Tn, lo, hi in ((f"noaa_region_station_hourly_{y}", f"{y}-12-24", None), (f"noaa_region_station_hourly_{y + 1}", None, f"{y + 1}-01-02T12")):
            Ts.append(Tn)
            for ch in read(Tn, usecols=["entity", "ts_utc", "value"], chunks=True):
                if lo:
                    ch = ch[ch.ts_utc >= lo]
                if hi:
                    ch = ch[ch.ts_utc < hi]
                parts.append(ch)
        hh = pd.concat(parts); hh["st"] = hh.entity.str[5:]; hh = hh[hh.st.isin(off.index)]
        dd = (pd.to_datetime(hh.ts_utc, utc=True) + pd.to_timedelta(hh.st.map(off), unit="h")).dt.strftime("%Y-%m-%d")
        hh = hh[dd.isin([f"{y}-12-{k}" for k in range(25, 32)] + [f"{y + 1}-01-01"])]
        a = hh.groupby("st").value.agg(["size", "mean"]); good = a[a["size"] == 192]
        for g_ in regs:
            ww = w[g_]; ww = ww[ww.index.isin(good.index)]
            if len(ww):
                v = float((ww * good.loc[ww.index, "mean"]).sum() / ww.sum())
                set_("q771", f, f"mean_f_{g_}_{y}", v)
                rows.append(row(f"noaa_region_station_hourly_{y}", g_, "weighted_mean_temperature_f", f"{y}-12-25T00:00:00Z", v, f"y{y}", g_))
    both = [g_ for g_ in regs if f"mean_f_{g_}_2019" in f and f"mean_f_{g_}_2024" in f]
    dif = pd.Series({g_: f[f"mean_f_{g_}_2024"] - f[f"mean_f_{g_}_2019"] for g_ in both})
    set_("q771", f, "regions", len(both)); set_("q771", f, "warmer_2024", int((dif > 0).sum()))
    set_("q771", f, "most_warmer", dif.idxmax()); set_("q771", f, "most_warmer_f", float(dif.max()))
    set_("q771", f, "most_colder", dif.idxmin()); set_("q771", f, "most_colder_f", float(dif.min()))
    CSVROWS["q771"] = rows; A["q771"]["tables"] = sorted(set(Ts))
    A["q771"]["sentence"] = (f"{f['warmer_2024']} of {f['regions']} regions were warmer from Christmas to New Year's Day 2024 than in 2019; the most, "
                             f"{f['most_warmer']}, by {f['most_warmer_f']:.1f} F; {f['most_colder']} was {-f['most_colder_f']:.1f} F colder.")
    assert f["most_colder_f"] < 0

    # ---------------- q772: refused as asked
    T = "flex_alert_model"
    fm = read(T, usecols=["variable"])
    ms = sorted({int(v.split("_month")[1]) for v in fm.variable if v.startswith("coef_h") and "_month" in v})
    f = answer("q772", "In which months does the ERW's model of California's Flex Alerts put the risk highest, and is December ever among them?", "", [], [], [T],
               "Refused as asked: the table holds a summer demand model's coefficients (with terms for June to October) and the alert days' estimated "
               "demand reduction; it gives no risk of an alert by month. December is in none of its terms.")
    set_("q772", f, "model_months", ",".join(str(x) for x in ms)); set_("q772", f, "december_in_model", 12 in ms)
    A["q772"]["sentence"] = "Refused as asked: the model estimates demand on summer alert days (terms for June to October) and gives no risk by month; December is in none of its terms."

    # ---------------- q773: friction in the energy news, the weeks held
    T = "friction_index_weekly"
    fr = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    fr = fr[(fr.entity == "attention:energy:all") & (fr.variable == "opposition_stories")]
    fr["wk"] = fr.ts_utc.str[:10]; s = fr.set_index("wk").value
    rows = [row(T, "attention:energy:all", "opposition_stories", r.ts_utc, r.value, "wk", r.wk) for r in fr.itertuples()]
    f = answer("q773", "Which week of the year drew the most stories about friction in the energy news, and was any in December?", "", [], rows, [T],
               "Answered in part: the friction index holds the five weeks of 5 October to 2 November 2026 only; no December week is held. The count is "
               "the week's energy stories, all places, that report opposition (a moratorium or ban, a lawsuit, a protest, a permit denied, a rate case "
               "and the like), as the ERW's classification gives them.")
    set_("q773", f, "weeks", int(len(s))); set_("q773", f, "first_week", s.index.min()); set_("q773", f, "last_week", s.index.max())
    set_("q773", f, "top_week", s.idxmax()); set_("q773", f, "top_week_stories", float(s.max())); set_("q773", f, "december_weeks", int((s.index.str[5:7] == "12").sum()))
    A["q773"]["sentence"] = (f"Answered in part (5 October to 2 November 2026 held, no December): the week of {f['top_week']} drew the most energy stories "
                             f"reporting opposition, {f['top_week_stories']:.0f}.")

    # ================= OD. Places, wires and companies
    # ---------------- q774: the most utilities' territories
    T = "utility_service_territories"
    ut = read(T, usecols=["x_state", "x_utility_number"])
    u = ut.groupby("x_state").x_utility_number.nunique()
    rows = [row(T, s_, "utilities_with_territory", "2025-01-01T00:00:00Z", u[s_], "n", s_) for s_ in u.index]
    f = answer("q774", "Which state is split among the most electric utilities' service territories?", "", [], rows, [T],
               "EIA-861, 2025: the utilities whose service territory lists at least one county of the state (a utility serving several states counts "
               "in each). EIA gives no share of a county.")
    o = sorted(u.index, key=lambda s_: (-u[s_], s_))
    set_("q774", f, "states", int(len(u))); set_("q774", f, "top_state", o[0]); set_("q774", f, "top_utilities", int(u[o[0]]))
    set_("q774", f, "second_state", o[1]); set_("q774", f, "second_utilities", int(u[o[1]])); set_("q774", f, "utilities", int(ut.x_utility_number.nunique()))
    A["q774"]["sentence"] = (f"Iowa: {f['top_utilities']} electric utilities serve parts of it, the most of any state; Minnesota {f['second_utilities']}.")
    assert o[0] == "IA" and o[1] == "MN"

    # ---------------- q775: ERCOT's wires companies
    T = "ercot_node_wires_utilities"
    nw = read(T, usecols=["entity_id", "x_delivery_only"])
    nw["x_delivery_only"] = nw.x_delivery_only.fillna("")
    ex = nw[nw.x_delivery_only != ""].x_delivery_only.str.split("; ").explode()
    vc = ex.value_counts()
    rows = [row(T, k, "nodes_in_its_counties", "2025-01-01T00:00:00Z", v, "n", k) for k, v in vc.items()]
    f = answer("q775", "Which wires company serves the most of ERCOT's price nodes?", "", [], rows, [T],
               "Counted by county: a node counts for each delivery-only company EIA-861 (2025) lists in the node's county; a company serving the county "
               "may not serve the node's site. 569 placed ERCOT resource nodes.")
    set_("q775", f, "nodes", int(len(nw))); set_("q775", f, "nodes_no_delivery_company", int((nw.x_delivery_only == "").sum())); set_("q775", f, "companies", int(len(vc)))
    t = max(vc.index, key=lambda k: (vc[k], k)); set_("q775", f, "top", t); set_("q775", f, "top_nodes", int(vc[t]))
    A["q775"]["sentence"] = (f"Oncor: {f['top_nodes']} of ERCOT's {f['nodes']} placed price nodes sit in a county Oncor Electric Delivery serves, the most of "
                             f"{f['companies']} delivery companies; {f['nodes_no_delivery_company']} are in counties with none.")

    # ---------------- q776: the voltage of the open projects in the nodes' counties
    T = "ercot_node_transmission"
    nt = read(T, usecols=["entity_id", "x_open_max_kv"])
    k = nt.x_open_max_kv.fillna("").astype(str).str.replace(r"\.0$", "", regex=True).replace("", "none")
    vc = k.value_counts()
    rows = [row(T, f"kv_{x}", "nodes", "2026-10-01T00:00:00Z", v, "n", x) for x, v in vc.items()]
    f = answer("q776", "How many of ERCOT's price nodes sit on the highest-voltage lines, against lower voltages?", "", [], rows, [T],
               "Answered in part: the table gives, for each placed node, the highest voltage of the open transmission projects (TPIT, October 2026) "
               "whose start or end county is the node's county, not the voltage the node itself sits on.")
    for x, v in vc.items():
        set_("q776", f, f"nodes_kv_{x}", int(v))
    set_("q776", f, "nodes", int(len(nt)))
    A["q776"]["sentence"] = (f"Answered in part: {f['nodes_kv_765']} of ERCOT's {f['nodes']} placed nodes are in counties where an open project reaches 765 kV, "
                             f"{f['nodes_kv_345']} where the highest is 345 kV, {f['nodes_kv_138'] + f['nodes_kv_69']} lower, {f['nodes_kv_none']} with none.")

    # ---------------- q777: the reactor below full power on the most days
    T = "nrc_reactor_status"
    nr = read(T, usecols=["entity", "ts_utc", "value", "node"])
    last = nr.groupby("entity").ts_utc.max().str[:10]; lastday = last.max(); cur = last[last == lastday].index
    a = nr.groupby("entity").agg(below=("value", lambda v: int((v < 100).sum())), zero=("value", lambda v: int((v == 0).sum())), held=("value", "size"), name=("node", "first"))
    ac = a.loc[cur]
    rows = [row(T, e, "days_below_full_power", "2020-01-01T00:00:00Z", ac.loc[e, "below"], "n", ac.loc[e, "name"]) for e in ac.index]
    f = answer("q777", "Which nuclear reactor ran below full power on the most days held?", "", [], rows, [T],
               "NRC's Power Reactor Status reports, 1 January 2020 to the latest day held; a day below full power is a report under 100%; reactors "
               "still reported on the latest day.")
    t = max(ac.index, key=lambda e: (ac.loc[e, "below"], e))
    set_("q777", f, "reactors", int(len(a))); set_("q777", f, "reactors_on_last_day", int(len(cur))); set_("q777", f, "last_day", lastday)
    set_("q777", f, "top", ac.loc[t, "name"]); set_("q777", f, "top_days_below", int(ac.loc[t, "below"])); set_("q777", f, "top_days_zero", int(ac.loc[t, "zero"]))
    set_("q777", f, "top_days_held", int(ac.loc[t, "held"])); set_("q777", f, "median_days_below", float(ac.below.median()))
    nr["day"] = nr.ts_utc.str[:10]; nr["year"] = nr.day.str[:4]
    w3 = nr[nr.entity == "nrc:waterford_3"]
    for y in range(2020, 2027):
        x = w3[w3.year == str(y)].value; on = x[x > 0]
        set_("q777", f, f"w3_days_{y}", int(len(x))); set_("q777", f, f"w3_below100_{y}", int((x < 100).sum())); set_("q777", f, f"w3_zero_{y}", int((x == 0).sum()))
        set_("q777", f, f"w3_at100_{y}", int((x == 100).sum())); set_("q777", f, f"w3_running_median_{y}", float(on.median()) if len(on) else 0.0)
        rows.append(row(T, "nrc:waterford_3", "days_below_full_power_year", f"{y}-01-01T00:00:00Z", int((x < 100).sum()), "n", f"Waterford 3 {y}"))
        rows.append(row(T, "nrc:waterford_3", "median_power_running_days_year", f"{y}-01-01T00:00:00Z", float(on.median()) if len(on) else 0.0, "percent", f"Waterford 3 {y}"))
        rows.append(row(T, "nrc:waterford_3", "days_at_full_power_year", f"{y}-01-01T00:00:00Z", int((x == 100).sum()), "n", f"Waterford 3 {y}"))
    set_("q777", f, "w3_last_day_at_100", w3[w3.value == 100].day.max())
    rr = w3[w3.year.isin(["2025", "2026"]) & (w3.value > 0)].value
    set_("q777", f, "w3_running_median_2025_2026", float(rr.median()))
    n25 = nr[(nr.year == "2025") & nr.entity.isin(cur)]
    med = n25[n25.value > 0].groupby("entity").value.median().reindex(cur).fillna(0.0)
    set_("q777", f, "reactors_running_median_below_100_2025", int(((med > 0) & (med < 100)).sum()))
    set_("q777", f, "reactors_no_running_day_2025", int((med == 0).sum()))
    b25 = n25.groupby("entity").value.apply(lambda v: int((v < 100).sum())).reindex(cur).fillna(0).astype(int)
    for i, e in enumerate(sorted(cur, key=lambda e: (-b25[e], e))[:5], 1):
        set_("q777", f, f"below100_2025_rank{i}", ac.loc[e, "name"]); set_("q777", f, f"below100_2025_rank{i}_days", int(b25[e]))
    set_("q777", f, "median_below100_2025", float(b25.median()))
    for e in cur:
        rows.append(row(T, e, "days_below_full_power_2025", "2025-01-01T00:00:00Z", int(b25[e]), "n2025", ac.loc[e, "name"]))
    A["q777"]["sentence"] = (f"{f['top']}: below full power on {f['top_days_below']:,} of {f['top_days_held']:,} days reported since 2020 ({f['top_days_zero']} of "
                             f"them at zero); the median reactor, {f['median_days_below']:.0f}.")

    # ---------------- q778: where the companies are
    T = "energy_companies"
    ec = read(T, usecols=["location", "sector"])
    ec["location"] = ec.location.fillna("").astype(str).str.strip()
    has = ec[(ec.location != "") & (ec.location != "not disclosed")]
    vc = has.location.value_counts()
    rows = [row(T, k, "companies", "2026-12-14T00:00:00Z", v, "n", k) for k, v in vc.items()]
    f = answer("q778", "Which state is home to the most of the energy companies the ERW lists, and of what kind are they?", "", [], rows, [T],
               "Answered in part: the location field is written as found (a state, a country, a city, 'not disclosed' or blank); a state is counted "
               "only where the field is a two-letter state code alone, and the most frequent location of any kind is given beside it. Most of the "
               "companies come from the deal tracker's deals, and their location is where a deal is.")
    set_("q778", f, "companies_without_location", int(len(ec) - len(has))); set_("q778", f, "locations", int(len(vc)))
    t = max(vc.index, key=lambda k: (vc[k], k)); set_("q778", f, "top_location", t); set_("q778", f, "top_location_n", int(vc[t]))
    sv = has[has.location == t].sector.value_counts(); s_ = max(sv.index, key=lambda k: (sv[k], k))
    set_("q778", f, "top_location_sector", s_); set_("q778", f, "top_location_sector_n", int(sv[s_]))
    stc = vc[vc.index.isin(STATES)]; ts_ = max(stc.index, key=lambda k: (stc[k], k))
    set_("q778", f, "top_state_code", ts_); set_("q778", f, "top_state_code_n", int(stc[ts_])); set_("q778", f, "state_codes", int(len(stc)))
    set_("q778", f, "companies_with_state_code", int(stc.sum()))
    A["q778"]["sentence"] = (f"Answered in part: of the {f['companies_with_state_code']} companies whose location is a state code alone, Texas has the most, "
                             f"{f['top_state_code_n']}; {f['companies_without_location']} of {len(ec)} have no location, and the most frequent location of any kind is "
                             f"{t} ({f['top_location_n']}).")

    # ---------------- q779: JEDI jobs per MW
    T = "nlr_jedi_multipliers"
    jd = read(T, usecols=["entity", "variable", "value"])
    p5 = jd.entity.str.split(":")
    jd = jd[(p5.str.len() == 5) & (p5.str[2] == "us") & (p5.str[4] == "total") & (jd.variable == "jobs") & p5.str[1].isin(["land_based_wind", "utility_pv", "natural_gas"])]
    rows = [row(T, r.entity, r.variable, "2017-01-01T00:00:00Z", r.value, "jobs", r.entity.split(":")[1]) for r in jd.itertuples()]
    f = answer("q779", "How many jobs does building a wind farm carry for each MW, against a solar farm, by the JEDI models' multipliers?", "", [], rows, [T],
               "JEDI's own models, the United States location: construction jobs are job-years over the build per MW (onsite, supply chain and "
               "induced, total); operations jobs are jobs a year per MW. The wind model's dollar year is 2017, the PV model's 2010; each model's own "
               "project (wind 100 MW, PV 100 MW DC) and multipliers (IMPLAN, 2014 to 2019 data).")
    for r in jd.itertuples():
        q5 = r.entity.split(":"); set_("q779", f, f"jobs_{q5[1]}_{q5[3]}", float(r.value))
    set_("q779", f, "wind_over_pv_construction", f["jobs_land_based_wind_construction"] / f["jobs_utility_pv_construction"])
    A["q779"]["sentence"] = (f"By JEDI's models, building a wind farm carries {f['jobs_land_based_wind_construction']:.1f} job-years a MW, a solar farm "
                             f"{f['jobs_utility_pv_construction']:.1f} ({f['wind_over_pv_construction']:.2f} times); running them, {f['jobs_land_based_wind_operations']:.2f} "
                             f"and {f['jobs_utility_pv_operations']:.2f} jobs a MW.")

    # ---------------- q780: the known data faults
    T = "known_data_faults"
    kf = read(T, usecols=["parties", "x_resolution"])
    vc = kf.parties.value_counts()
    rows = [row(T, k, "faults", "2026-11-16T00:00:00Z", v, "n", k) for k, v in vc.items()]
    f = answer("q780", "Which source has the most known data faults the ERW records?", "", [], rows, [T],
               "The ERW's register of faults found in its sources' data (30 faults, 16 November 2026), counted by publisher as the register names it; "
               "a fault is one the ERW found, not every fault a source has.")
    set_("q780", f, "faults", int(len(kf))); set_("q780", f, "publishers", int(len(vc)))
    t = max(vc.index, key=lambda k: (vc[k], k)); set_("q780", f, "top", t); set_("q780", f, "top_faults", int(vc[t]))
    set_("q780", f, "top_open", int(((kf.parties == t) & (kf.x_resolution == "open")).sum())); set_("q780", f, "top_fixed", int(((kf.parties == t) & (kf.x_resolution == "fixed")).sum()))
    A["q780"]["sentence"] = (f"EIA's hourly grid monitor (Form EIA-930): {f['top_faults']} of the {f['faults']} faults the ERW has recorded in its sources' data; "
                             f"{f['top_open']} still open, {f['top_fixed']} fixed.")

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_ao.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAO.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
