"""Chain 920, Part BC, route 1: answer the twenty questions of questions_bc.md (q1041 to q1060) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1041.csv to q1060.csv,
their .py and .do files, and answersBC.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bc.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1041, 1061)]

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
EU27 = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL",
        "PL", "PT", "RO", "SE", "SI", "SK")


def main():
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def pc(a, b):
        return float(100 * (a / b - 1))

    def rank(d, y, high=True):
        order = sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))
        return order.index(y) + 1, order[0]

    def years_(q, f, d, key):
        for y in sorted(d):
            set_(q, f, f"{key}_{y}", d[y])
        set_(q, f, "first_year", min(d)); set_(q, f, "years", len(d))

    def ym9(d, mm):
        """d: Series indexed by YYYY-MM; the sum over months 01..mm of each year holding all of them."""
        out = {}
        for y in sorted({k[:4] for k in d.index}):
            ks = [f"{y}-{m:02d}" for m in range(1, mm + 1)]
            if all(k in d.index for k in ks):
                out[y] = float(sum(d[k] for k in ks))
        return out

    def ext(s, high=True):
        """the key with the highest (lowest) value, ties to the later (earlier) key, as route 2 takes them."""
        return max(s.index, key=lambda k: (s[k], k)) if high else min(s.index, key=lambda k: (s[k], k))

    # ================= BC1
    # ---------------- q1041
    T = "bpa_ba_hourly"
    d = read(T, usecols=["variable", "ts_utc", "value"])
    d = d[d.variable.isin(["wind_generation", "load"]) & d.value.notna() & (d.ts_utc.str[5:10] <= "10-22")].drop_duplicates(["variable", "ts_utc"], keep="last")
    d["y"] = d.ts_utc.str[:4]; d["k"] = d.ts_utc.str[5:]
    w = d[d.variable == "wind_generation"]; ld = d[d.variable == "load"]
    s = {y: float(v) for y, v in w.groupby("y").value.sum().items()}
    rows = []
    f = answer("q1041", "How much electricity did the Northwest's federal grid (Bonneville) take from the wind from 1 January to 22 October 2026, against the same span of each year held?", "", [], rows, [T],
               "BPA's balancing authority's wind, the sum of its hourly means (MWh) over the UTC hours from 1 January to 22 October of each year from 2020; the share of the load over the hours holding both.")
    years_("q1041", f, s, "wind_mwh")
    for y in sorted(s):
        wy = w[w.y == y]; set_("q1041", f, f"hours_{y}", int(len(wy)))
        j = wy.merge(ld[ld.y == y][["k", "value"]], on="k", suffixes=("", "_l"))
        set_("q1041", f, f"share_of_load_pct_{y}", float(100 * j.value.sum() / j.value_l.sum()))
        rows.append(row(T, "bpa:bpat", "wind_generation, sum", f"{y}-01-01T00:00:00Z", s[y], "1 January to 22 October (MWh)", y))
    set_("q1041", f, "rank_2026", rank(s, "2026")[0]); set_("q1041", f, "max_year", rank(s, "2026")[1]); set_("q1041", f, "min_year", rank(s, "2026", high=False)[1])
    set_("q1041", f, "change_pct", pc(s["2026"], s["2025"])); set_("q1041", f, "max_hour_mw_2026", float(w[w.y == "2026"].value.max()))
    A["q1041"]["sentence"] = (f"Bonneville's grid took {f['wind_mwh_2026'] / 1e6:.2f} TWh from the wind from 1 January to 22 October 2026, {f['change_pct']:.1f}% more than in 2025 "
                              f"and the {f['rank_2026']}th most of the {f['years']} years held (the most in {f['max_year']}, the least in {f['min_year']}); "
                              f"{f['share_of_load_pct_2026']:.1f}% of its load.")

    # ---------------- q1042
    T = "caiso_battery_storage"
    d = read(T, usecols=["variable", "ts_utc", "value"]); d = d[d.variable == "batteries_mw"]
    first = d.ts_utc.min()
    d = d[d.value.notna() & (d.ts_utc.str[:10] <= "2026-12-13")].copy(); d["y"] = d.ts_utc.str[:4]
    rows = []
    f = answer("q1042", "What was the most power California's batteries gave to the grid at one moment from 1 January to 13 December 2026, and when, against the most in 2025?", "", [], rows, [T, "caiso_fuel_supply_history", "caiso_fuel_supply"],
               "CAISO's Total batteries, five-minute values (MW, positive a discharge), held from 24 August 2025, so 2025's most at one moment is from that day; the most charging beside. "
               "Each year's highest hour (the mean of the hour's five-minute values) from CAISO's supply by fuel, held from June 2018, so 2025's highest hour is the whole year's.")
    for y in sorted(d.y.unique()):
        z = d[d.y == y].sort_values("ts_utc")
        hi = z.loc[z.value == z.value.max()].iloc[0]; lo = z.loc[z.value == z.value.min()].iloc[0]
        set_("q1042", f, f"max_mw_{y}", float(hi.value)); set_("q1042", f, f"max_ts_{y}", hi.ts_utc)
        set_("q1042", f, f"charge_max_mw_{y}", float(-lo.value)); set_("q1042", f, f"charge_max_ts_{y}", lo.ts_utc)
        rows.append(row(T, "caiso:ISO", "batteries_mw", hi.ts_utc, float(hi.value), "the most discharge (MW)", y))
        rows.append(row(T, "caiso:ISO", "batteries_mw", lo.ts_utc, float(lo.value), "the most charging (MW, negative)", y))
    set_("q1042", f, "first_ts_2025", first); set_("q1042", f, "change_pct", pc(f["max_mw_2026"], f["max_mw_2025"]))
    # extended for round Y53: each year's highest hour from CAISO's fuel supply (hourly means), June 2018 on
    hs = pd.concat([read(t_, usecols=["variable", "ts_utc", "value"]) for t_ in ("caiso_fuel_supply_history", "caiso_fuel_supply")])
    hs = hs[(hs.variable == "batteries_mw") & hs.value.notna() & (hs.ts_utc.str[:10] <= "2026-12-13")].copy(); hs["y"] = hs.ts_utc.str[:4]
    hs = hs.sort_values("ts_utc").sort_values("value", ascending=False, kind="mergesort").drop_duplicates("y", keep="first").set_index("y")
    hb = {y: float(hs.value[y]) for y in sorted(hs.index)}
    for y in sorted(hb):
        set_("q1042", f, f"hr_max_mw_{y}", hb[y]); set_("q1042", f, f"hr_max_ts_{y}", hs.ts_utc[y])
        rows.append(row("caiso_fuel_supply_history" if y < "2025" or hs.ts_utc[y] < "2025-06-01T07" else "caiso_fuel_supply", "caiso:ISO", "batteries_mw", hs.ts_utc[y], hb[y], "the year's highest hour (MW)", y))
    # extended for Y46's day chart: every five-minute value of 18 August 2026, California time
    dy = read(T, usecols=["variable", "ts_utc", "value"])
    dy = dy[(dy.variable == "batteries_mw") & dy.value.notna() & (dy.ts_utc >= "2026-08-18T07:00:00Z") & (dy.ts_utc <= "2026-08-19T06:55:00Z")].drop_duplicates("ts_utc", keep="last").sort_values("ts_utc")
    for r_ in dy.itertuples():
        set_("q1042", f, f"day5_{r_.ts_utc}", float(r_.value))
        rows.append(row(T, "caiso:ISO", "batteries_mw", r_.ts_utc, float(r_.value), "18 August 2026, every five minutes (MW)", r_.ts_utc[11:16]))
    set_("q1042", f, "day5_count", int(len(dy)))
    set_("q1042", f, "hr_years", len(hb)); set_("q1042", f, "hr_change_pct", pc(hb["2026"], hb["2025"])); set_("q1042", f, "hr_x_2019", hb["2026"] / hb["2019"])
    A["q1042"]["sentence"] = (f"California's batteries gave the grid {f['max_mw_2026']:,.0f} MW at their most in 2026 (to 13 December), at {f['max_ts_2026'][:16]} UTC, "
                              f"{f['change_pct']:.1f}% more than their most from 24 August 2025, when the table begins ({f['max_mw_2025']:,.0f} MW).")

    # ---------------- q1043
    T = "eia930_forecast_error_daily"
    d = read(T, usecols=["entity", "ts_utc", "value", "x_level", "x_peak_miss_pct", "x_bias_mw"])
    d = d[(d.x_level == "region") & d.value.notna()].copy(); d["dd"] = d.ts_utc.str[:10]; d["g"] = d.entity.str.split(":").str[1]
    m = d[(d.dd >= "2025-01-01") & (d.dd <= "2026-12-11") & (d.dd.str[5:] <= "12-11")].copy(); m["y"] = m.dd.str[:4]
    b = d[(d.dd.str[:4] == "2026") & (d.dd <= "2026-12-11")].copy()
    b = b.sort_values(["dd", "g"]).sort_values("value", ascending=False, kind="mergesort")
    rows = []
    f = answer("q1043", "On which day from 1 January to 11 December 2026 was the lower 48's next-day forecast of its electricity use furthest off, and by how much?", "", [], rows, [T],
               "In part: the lower 48 is not held as one; the thirteen EIA regions, each day's mean over its hours of the day-ahead forecast's absolute miss over the demand (percent).")
    for i, r in enumerate(b.head(5).itertuples()):
        set_("q1043", f, f"top{i + 1}_region", r.g); set_("q1043", f, f"top{i + 1}_day", r.dd); set_("q1043", f, f"top{i + 1}_ape_pct", float(r.value))
        set_("q1043", f, f"top{i + 1}_peak_miss_pct", float(r.x_peak_miss_pct)); set_("q1043", f, f"top{i + 1}_bias_mw", float(r.x_bias_mw))
        rows.append(row(T, r.entity, "demand_forecast_ape_pct", r.ts_utc, float(r.value), "the furthest-off days (percent)", f"{r.g} {r.dd}"))
    g_ = m.groupby(["g", "y"]).value.agg(["mean", "count"])
    regs = sorted(m.g.unique()); mean = {}
    for (g, y), v in g_.iterrows():
        mean[(g, y)] = float(v["mean"]); set_("q1043", f, f"{g}_mean_ape_{y}", float(v["mean"])); set_("q1043", f, f"{g}_days_{y}", int(v["count"]))
        if y == "2026":
            rows.append(row(T, f"eia930:{g}", "demand_forecast_ape_pct, mean", "2026-01-01T00:00:00Z", float(v["mean"]), "2026's mean (percent)", g))
    set_("q1043", f, "worst_mean_region_2026", max(regs, key=lambda g: (mean.get((g, "2026"), -1), g)))
    set_("q1043", f, "best_mean_region_2026", min(regs, key=lambda g: (mean.get((g, "2026"), 1e9), g)))
    set_("q1043", f, "regions", len(regs)); set_("q1043", f, "region_days_2026", int(len(b)))
    assert all(f[f"top{i}_day"][:7] == "2026-01" for i in (1, 2, 3))
    A["q1043"]["sentence"] = (f"In part (by region): the furthest-off day of 2026 was {f['top1_day']} in the {f['top1_region']} region, where the day-ahead forecast missed the use by "
                              f"{f['top1_ape_pct']:.1f}% on average over the day's hours (it forecast {f['top1_bias_mw']:,.0f} MW too much); its three worst days were all in January.")

    # ---------------- q1044
    T = "eia_nuclear_outages_daily"
    d = read(T, usecols=["variable", "ts_utc", "value"])
    d = d[d.value.notna() & (d.ts_utc.str[:10] <= "2026-12-15")].copy(); d["dd"] = d.ts_utc.str[:10]
    o = d[d.variable == "outage"].drop_duplicates("dd", keep="last").set_index("dd").value.astype(float)
    c = d[d.variable == "capacity"].drop_duplicates("dd", keep="last").set_index("dd").value.astype(float)
    sh = d[d.variable == "outage_share"].drop_duplicates("dd", keep="last").set_index("dd").value.astype(float)
    o = o[o.index.str[5:] <= "12-15"]
    rows = []
    f = answer("q1044", "On which day from 1 January to 15 December 2026 was the most of America's nuclear capacity out of service, and how much, against the most on any day of 2025?", "", [], rows, [T],
               "EIA's daily US nuclear outages (MW) and their share of the fleet's capacity, each year's days from 1 January to 15 December, from 2007.")
    for y in ("2024", "2025", "2026"):
        z = o[o.index.str[:4] == y]; k = ext(z); k2 = ext(z, high=False)
        set_("q1044", f, f"max_mw_{y}", float(z[k])); set_("q1044", f, f"max_day_{y}", k); set_("q1044", f, f"max_share_pct_{y}", float(100 * sh[k]))
        set_("q1044", f, f"capacity_mw_on_max_{y}", float(c[k])); set_("q1044", f, f"mean_mw_{y}", float(z.mean())); set_("q1044", f, f"days_{y}", int(len(z)))
        set_("q1044", f, f"min_mw_{y}", float(z[k2])); set_("q1044", f, f"min_day_{y}", k2)
        rows.append(row(T, "eia_nuclear_outages:US", "outage", f"{k}T00:00:00Z", float(z[k]), "the year's most out (MW)", y))
    mx = {y: float(v) for y, v in o.groupby(o.index.str[:4]).max().items()}
    set_("q1044", f, "years", len(mx)); set_("q1044", f, "max_rank_2026", rank(mx, "2026")[0]); set_("q1044", f, "max_year", rank(mx, "2026")[1])
    set_("q1044", f, "change_max_pct", pc(f["max_mw_2026"], f["max_mw_2025"]))
    A["q1044"]["sentence"] = (f"The most of America's nuclear capacity out in 2026 (to 15 December) was {f['max_mw_2026']:,.0f} MW on {f['max_day_2026']}, {f['max_share_pct_2026']:.1f}% of the fleet, "
                              f"{abs(f['change_max_pct']):.1f}% less than 2025's most ({f['max_mw_2025']:,.0f} MW on {f['max_day_2025']}).")

    # ---------------- q1045
    T = "constraints_binding_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value", "market"])
    d = d[(d.variable == "hours_bound") & d.value.notna() & d.ts_utc.str[:4].isin(YRS) & (d.ts_utc.str[5:7] <= "11")].copy(); d["y"] = d.ts_utc.str[:4]
    g_ = d.groupby(["market", "y"]).agg(h=("value", "sum"), n=("entity", "nunique"))
    rows = []
    f = answer("q1045", "Which grid's transmission limits bound for the most hours from January to November 2026, against the same months of 2025?", "", [], rows, [T],
               "In part: CAISO's and SPP's day-ahead constraints only; the hours each constraint bound, summed over the constraints (constraint-hours), each operator's local months January to November.")
    mk = sorted(d.market.unique())
    for g in mk:
        for y in YRS:
            set_("q1045", f, f"{g}_constraint_hours_{y}", float(g_.loc[(g, y), "h"])); set_("q1045", f, f"{g}_constraints_{y}", int(g_.loc[(g, y), "n"]))
            rows.append(row(T, g, "hours_bound, sum", f"{y}-01-01T00:00:00Z", float(g_.loc[(g, y), "h"]), "January to November (constraint-hours)", f"{g} {y}"))
        set_("q1045", f, f"{g}_change_pct", pc(f[f"{g}_constraint_hours_2026"], f[f"{g}_constraint_hours_2025"]))
    set_("q1045", f, "most_2026", max(mk, key=lambda g: (f[f"{g}_constraint_hours_2026"], g)))
    assert f["most_2026"] == "spp_dam"
    A["q1045"]["sentence"] = (f"In part (CAISO and SPP): SPP's limits bound for {f['spp_dam_constraint_hours_2026']:,.0f} constraint-hours from January to November 2026, "
                              f"{abs(f['spp_dam_change_pct']):.1f}% fewer than in 2025, against CAISO's {f['caiso_dam_constraint_hours_2026']:,.0f} ({f['caiso_dam_change_pct']:.1f}%).")

    # ---------------- q1046
    T5, T6 = "eia930_subba_demand_hourly_2025", "eia930_subba_demand_hourly_2026"
    a = read(T5, usecols=["entity", "variable", "ts_utc", "value"]); a = a[(a.variable == "demand_mw") & a.value.notna() & (a.ts_utc.str[:4] == "2025")]
    p25 = a.groupby("entity").value.max()
    b = read(T6, usecols=["entity", "variable", "ts_utc", "value", "node"]); b = b[(b.variable == "demand_mw") & b.value.notna() & (b.ts_utc.str[:10] <= "2026-11-26")]
    nm = b.drop_duplicates("entity", keep="last").set_index("entity").node
    bb = b.sort_values("ts_utc").sort_values("value", ascending=False, kind="mergesort").drop_duplicates("entity", keep="first").set_index("entity")
    both = sorted(e for e in bb.index if e in p25.index and p25[e] > 0)
    up = {e: float(100 * (bb.value[e] / p25[e] - 1)) for e in both}
    new = [e for e in both if bb.value[e] > p25[e]]
    rows = []
    f = answer("q1046", "Which cities' areas used more electricity in one hour from 1 January to 27 November 2026 than in any hour of 2025, and by how much?", "", [], rows, [T5, T6],
               "In part: the sub-regions EIA-930 lists (zones of the larger grids, not cities); each one's highest hourly demand (MW) from 1 January to 26 November 2026 against its highest of 2025.")
    set_("q1046", f, "areas_compared", len(both)); set_("q1046", f, "new_peaks", len(new)); set_("q1046", f, "spikes_over_50pct", sum(1 for e in both if up[e] > 50))
    for i, e in enumerate(sorted(new, key=lambda e: (-up[e], e))[:6]):
        set_("q1046", f, f"top{i + 1}", e); set_("q1046", f, f"top{i + 1}_name", nm[e]); set_("q1046", f, f"top{i + 1}_mw_2026", float(bb.value[e])); set_("q1046", f, f"top{i + 1}_mw_2025", float(p25[e]))
        set_("q1046", f, f"top{i + 1}_pct", up[e]); set_("q1046", f, f"top{i + 1}_ts", bb.ts_utc[e])
        rows.append(row(T6, e, "demand_mw", bb.ts_utc[e], float(bb.value[e]), "2026's highest hour (MW)", e.split(":", 1)[1]))
        rows.append(row(T5, e, "demand_mw, max", "2025-01-01T00:00:00Z", float(p25[e]), "2025's highest hour (MW)", e.split(":", 1)[1]))
    for i, e in enumerate(sorted(new, key=lambda e: (-(bb.value[e] - p25[e]), e))[:3]):
        set_("q1046", f, f"mw{i + 1}", e); set_("q1046", f, f"mw{i + 1}_add", float(bb.value[e] - p25[e])); set_("q1046", f, f"mw{i + 1}_name", nm[e])
    assert f["top1"] == "eia930_subba:CISO:SDGE"
    A["q1046"]["sentence"] = (f"In part (EIA's sub-regions, not cities): {f['new_peaks']} of {f['areas_compared']} areas set a new highest hour from 1 January to 26 November 2026; "
                              f"San Diego Gas and Electric's rose most, to {f['top1_mw_2026']:,.0f} MW on {f['top1_ts'][:10]}, {f['top1_pct']:.1f}% above its highest of 2025.")

    # ================= BC2
    # ---------------- q1047
    T = "eia_power_plant_fuel_costs"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    rows = []
    f = answer("q1047", "What did America's power plants pay for oil from January to September 2026, against the same months of 2025?", "", [], rows, [T],
               "Refused as asked: EIA's fuel costs held are natural gas's and coal's, not oil's. Their US costs are given, the simple mean of January to September (dollars per million Btu).")
    set_("q1047", f, "refused", "eia_power_plant_fuel_costs holds natural gas and coal, not oil")
    set_("q1047", f, "fuels_held", ",".join(sorted(d.entity.str.split(":").str[3].unique())))
    for fu in ("NG", "COW"):
        z = d[(d.entity == f"eia:plant_fuel_cost:US:{fu}") & (d.variable == "cost_per_mmbtu") & d.value.notna()].copy(); z["ym"] = z.ts_utc.str[:7]
        z = z.drop_duplicates("ym", keep="last").set_index("ym").value.astype(float)
        y9 = {y: v / 9 for y, v in ym9(z, 9).items()}
        set_("q1047", f, f"{fu}_usd_mmbtu_2026", y9["2026"]); set_("q1047", f, f"{fu}_usd_mmbtu_2025", y9["2025"]); set_("q1047", f, f"{fu}_change_pct", pc(y9["2026"], y9["2025"]))
        for y in YRS:
            rows.append(row(T, f"eia:plant_fuel_cost:US:{fu}", "cost_per_mmbtu, mean", f"{y}-01-01T00:00:00Z", y9[y], "January to September (USD/MMBtu)", f"{fu} {y}"))
    A["q1047"]["sentence"] = (f"Refused as asked: the table holds gas and coal, not oil. Power plants paid ${f['NG_usd_mmbtu_2026']:.2f} per million Btu for gas from January to September 2026, "
                              f"{f['NG_change_pct']:.1f}% more than a year before, and ${f['COW_usd_mmbtu_2026']:.2f} for coal ({f['COW_change_pct']:+.1f}%).")
    A["q1047"]["refused"] = True

    # ---------------- q1048
    T = "eia_steo_forecasts"
    d = read(T, usecols=["entity", "ts_utc", "value", "vintage"])
    d = d[(d.vintage.str[:10] == "2026-11-10") & d.entity.str.endswith("EPSHR_US") & d.value.notna()].copy()
    d["k"] = d.entity.str.split(":").str[1]; d["ym"] = d.ts_utc.str[:7]; d = d.drop_duplicates(["k", "ym"], keep="last"); d["y"] = d.ym.str[:4]
    rows = []
    f = answer("q1048", "How much crude oil does EIA's newest Short-Term Energy Outlook expect the US to produce in 2027, against 2026?", "", [], rows, [T],
               "Refused as asked: the Outlook's series held are electricity prices and the shares of US generation, not crude oil production. The shares are given, "
               "the release of 10 November 2026, the simple mean of each year's twelve months (a ratio).")
    set_("q1048", f, "refused", "eia_steo_forecasts holds electricity prices and the shares of generation, not crude oil production")
    g_ = d.groupby(["k", "y"]).value.agg(["mean", "count"])
    for (k, y), v in g_.iterrows():
        if y in ("2025", "2026", "2027") and v["count"] == 12:
            set_("q1048", f, f"{k}_{y}", float(v["mean"]))
            rows.append(row(T, f"eia_steo:{k}", "value, mean", f"{y}-01-01T00:00:00Z", float(v["mean"]), "the year's mean share", f"{k} {y}"))
    set_("q1048", f, "release", "2026-11-10")
    A["q1048"]["sentence"] = (f"Refused as asked: the table holds no crude oil production. EIA's Outlook of 10 November 2026 expects the sun to make {100 * f['SOEPSHR_US_2027']:.1f}% of US power in 2027, "
                              f"against {100 * f['SOEPSHR_US_2026']:.1f}% in 2026, and coal {100 * f['CLEPSHR_US_2027']:.1f}% against {100 * f['CLEPSHR_US_2026']:.1f}%.")
    A["q1048"]["refused"] = True

    # ---------------- q1049
    T = "blm_oil_gas_statistics_annual"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value", "node", "x_fiscal_year"]); d = d[d.value.notna()].copy(); d["fy"] = d.x_fiscal_year.astype(int).astype(str)
    ac = d[d.variable == "acres_under_lease"]; le = d[d.variable == "leases_in_effect"]
    a = {y: float(v) for y, v in ac.groupby("fy").value.sum().items()}
    rows = []
    f = answer("q1049", "How many acres of federal land were under oil and gas lease in the newest fiscal year held, against 2000?", "", [], rows, [T],
               "In part: BLM's fiscal years 2001 to 2025 (2000 is not held), federal leases only (Indian leases are not included), acres under lease on the year's last day, summed over the states.")
    years_("q1049", f, a, "acres")
    for y, v in le.groupby("fy").value.sum().items():
        set_("q1049", f, f"leases_{y}", float(v))
    for y in sorted(a):
        rows.append(row(T, "blm_oil_gas:US", "acres_under_lease, sum", f"{int(y) - 1}-10-01T00:00:00Z", a[y], "acres under lease, all states", y))
    n = max(a); set_("q1049", f, "newest_fy", n); set_("q1049", f, "first_fy", min(a))
    set_("q1049", f, "rank_newest", rank(a, n)[0]); set_("q1049", f, "max_fy", rank(a, n)[1]); set_("q1049", f, "min_fy", rank(a, n, high=False)[1])
    set_("q1049", f, "change_vs_first_pct", pc(a[n], a[min(a)])); set_("q1049", f, "change_vs_prev_pct", pc(a[n], a[str(int(n) - 1)]))
    st = ac[ac.fy == n].groupby("node").value.sum()
    for i, k in enumerate(sorted(st.index, key=lambda k: (-st[k], k))[:3]):
        set_("q1049", f, f"top{i + 1}_state", k); set_("q1049", f, f"top{i + 1}_acres", float(st[k]))
    A["q1049"]["sentence"] = (f"In part (from fiscal 2001): {f['acres_2025'] / 1e6:.1f} million acres of federal land were under oil and gas lease at the end of fiscal 2025, the fewest of the "
                              f"{f['years']} years held and {abs(f['change_vs_first_pct']):.1f}% fewer than in 2001; the most were in {f['max_fy']}.")

    # ================= BC3
    # ---------------- q1050
    T = "aeso_alberta_load_hourly"
    d = read(T, usecols=["variable", "ts_utc", "value"])
    d = d[(d.variable == "ail_demand") & d.value.notna() & (d.ts_utc.str[5:10] <= "10-22")].drop_duplicates("ts_utc", keep="last").copy(); d["y"] = d.ts_utc.str[:4]; d["k"] = d.ts_utc.str[5:]
    h = {y: d[d.y == y].set_index("k").value.astype(float) for y in YRS}
    bo = sorted(set(h["2025"].index) & set(h["2026"].index))
    s = {y: float(h[y][bo].sum()) for y in YRS}
    rows = []
    f = answer("q1050", "How much electricity did Alberta use from 1 January to 22 October 2026, against the same span of 2025?", "", [], rows, [T],
               "The AESO's Alberta internal load, the sum of its hourly values (MWh) over the UTC hours from 1 January to 22 October held in both years.")
    set_("q1050", f, "hours", len(bo)); set_("q1050", f, "mwh_2025", s["2025"]); set_("q1050", f, "mwh_2026", s["2026"]); set_("q1050", f, "change_pct", pc(s["2026"], s["2025"]))
    set_("q1050", f, "mean_mw_2026", s["2026"] / len(bo)); set_("q1050", f, "mean_mw_2025", s["2025"] / len(bo))
    for y in YRS:
        k = ext(h[y]); set_("q1050", f, f"peak_mw_{y}", float(h[y][k])); set_("q1050", f, f"peak_ts_{y}", f"{y}-{k}")
        rows.append(row(T, "aeso:alberta", "ail_demand, sum", f"{y}-01-01T00:00:00Z", s[y], "1 January to 22 October (MWh)", y))
    A["q1050"]["sentence"] = (f"Alberta used {f['mwh_2026'] / 1e6:.1f} TWh from 1 January to 22 October 2026, {f['change_pct']:.1f}% more than in the same hours of 2025, "
                              f"an average of {f['mean_mw_2026']:,.0f} MW.")

    # ---------------- q1051
    T = "elexon_gb_demand_daily"
    d = read(T, usecols=["ts_utc", "value"])
    d = d[d.value.notna() & d.ts_utc.str[:4].isin(YRS) & (d.ts_utc.str[5:10] <= "10-22")].copy(); d["dd"] = d.ts_utc.str[:10]
    d = d.drop_duplicates("dd", keep="last").set_index("dd").value.astype(float)
    bo = sorted(set(k[5:] for k in d.index if k[:4] == "2025") & set(k[5:] for k in d.index if k[:4] == "2026"))
    rows = []
    f = answer("q1051", "What was Britain's quietest day for electricity from 1 January to 22 October 2026, and how much did it use, against the quietest day of the same span of 2025?", "", [], rows, [T],
               "Elexon's initial national demand outturn (INDO), summed over each settlement day (MWh); it leaves out embedded generation the transmission system does not see.")
    set_("q1051", f, "days_both", len(bo))
    for y in YRS:
        z = d[d.index.str[:4] == y]; k = ext(z, high=False); k2 = ext(z)
        set_("q1051", f, f"min_mwh_{y}", float(z[k])); set_("q1051", f, f"min_day_{y}", k); set_("q1051", f, f"days_{y}", int(len(z)))
        set_("q1051", f, f"max_mwh_{y}", float(z[k2])); set_("q1051", f, f"max_day_{y}", k2)
        set_("q1051", f, f"sum_both_mwh_{y}", float(sum(d[f"{y}-{m}"] for m in bo)))
        rows.append(row(T, "elexon:GB", "indo_daily", f"{k}T00:00:00Z", float(z[k]), "the quietest day (MWh)", y))
    set_("q1051", f, "min_change_pct", pc(f["min_mwh_2026"], f["min_mwh_2025"])); set_("q1051", f, "sum_change_pct", pc(f["sum_both_mwh_2026"], f["sum_both_mwh_2025"]))
    A["q1051"]["sentence"] = (f"Britain's quietest day of 2026 to 22 October was {f['min_day_2026']}, when its transmission grid carried {f['min_mwh_2026'] / 1e3:,.0f} GWh, "
                              f"{f['min_change_pct']:.1f}% more than 2025's quietest ({f['min_day_2025']}).")

    def share_ec(q, T, last_md, years, num, den, key, qn, careful, sent):
        d = read(T, usecols=["entity", "variable", "ts_utc", "value", "freq"])
        d = d[d.value.notna() & d.ts_utc.str[:4].isin(years) & (d.ts_utc.str[5:10] <= last_md)].copy(); d["y"] = d.ts_utc.str[:4]
        d["w"] = d.value * d.freq.map(lambda x: 0.25 if x == "PT15M" else 1.0)
        s = {y: float(v) for y, v in d[num(d)].groupby("y").w.sum().items()}; l = {y: float(v) for y, v in d[den(d)].groupby("y").w.sum().items()}
        rows = []
        f = answer(q, qn, "", [], rows, [T], careful)
        for y in sorted(s):
            set_(q, f, f"{key}_mwh_{y}", s[y]); set_(q, f, f"load_mwh_{y}", l[y]); set_(q, f, f"share_pct_{y}", 100 * s[y] / l[y])
            rows.append(row(T, "energy_charts", f"{key}, sum", f"{y}-01-01T00:00:00Z", s[y], f"{key} (MWh)", y))
            rows.append(row(T, "energy_charts", "load, sum", f"{y}-01-01T00:00:00Z", l[y], "load (MWh)", y))
        sh = {y: 100 * s[y] / l[y] for y in s}
        set_(q, f, "first_year", min(s)); set_(q, f, "years", len(s)); set_(q, f, "rank_2026", rank(sh, "2026")[0]); set_(q, f, "max_year", rank(sh, "2026")[1])
        set_(q, f, "change_pct", pc(s["2026"], s["2025"]))
        A[q]["sentence"] = sent(f)
        return f, d

    Y7 = tuple(str(y) for y in range(2020, 2027))
    # ---------------- q1052
    share_ec("q1052", "energy_charts_portugal_power", "10-21", Y7, lambda d: d.variable == "solar", lambda d: d.variable == "load", "solar",
             "How much of Portugal's electricity came from the sun from 1 January to 21 October 2026, against the same span of 2025?",
             "Energy-Charts' public net power from the sun and the load in Portugal, hourly means summed (MWh) over the UTC hours from 1 January to 21 October of each year from 2020.",
             lambda f: (f"The sun made {f['share_pct_2026']:.1f}% of Portugal's electricity use from 1 January to 21 October 2026, the most of the {f['years']} years held, against "
                        f"{f['share_pct_2025']:.1f}% in 2025; its output rose {f['change_pct']:.1f}%."))
    # ---------------- q1053
    share_ec("q1053", "energy_charts_italy_power", "10-21", Y7, lambda d: d.variable == "cross_border_electricity_trading", lambda d: d.variable == "load", "net_imports",
             "How much electricity did Italy bring in from abroad from 1 January to 21 October 2026, against the same span of 2025?",
             "Energy-Charts' cross-border trading for Italy (net imports positive) and its load, summed (MWh, a quarter-hour value a quarter of an hour) over the UTC times "
             "from 1 January to 21 October of each year from 2020.",
             lambda f: (f"Italy brought in {f['net_imports_mwh_2026'] / 1e6:.1f} TWh more than it sent abroad from 1 January to 21 October 2026, {f['change_pct']:.1f}% more than in 2025: "
                        f"{f['share_pct_2026']:.1f}% of its use."))
    # ---------------- q1054
    T = "energy_charts_belgium_hourly"
    f, d = share_ec("q1054", T, "10-22", Y7, lambda d: d.entity.isin(["energy_charts:be:wind_onshore", "energy_charts:be:wind_offshore"]), lambda d: d.entity == "energy_charts:be:load", "wind",
                    "How much of Belgium's electricity came from the wind from 1 January to 22 October 2026, against the same span of 2025?",
                    "Energy-Charts' public net power from onshore and offshore wind and the load in Belgium, hourly means summed (MWh) over the UTC hours from 1 January to 22 October of each year from 2020.",
                    lambda f: (f"The wind made {f['share_pct_2026']:.1f}% of Belgium's electricity use from 1 January to 22 October 2026, against {f['share_pct_2025']:.1f}% in 2025; "
                               f"its output rose {f['change_pct']:.1f}%."))
    of = d[d.entity == "energy_charts:be:wind_offshore"].groupby("y").value.sum()
    set_("q1054", f, "offshore_mwh_2025", float(of["2025"])); set_("q1054", f, "offshore_mwh_2026", float(of["2026"]))

    # ---------------- q1055
    T = "energinet_dk_production_hourly"
    SOL = ("solar_power_lt10kw", "solar_power_ge10lt40kw", "solar_power_ge40kw", "solar_power_self_con")
    d = read(T, usecols=["variable", "ts_utc", "value"])
    d = d[d.value.notna() & d.ts_utc.str[:4].isin(YRS) & (d.ts_utc.str[5:10] <= "10-12")].copy(); d["y"] = d.ts_utc.str[:4]
    so = d[d.variable.isin(SOL)].groupby("y").value.sum(); gc = d[d.variable == "gross_consumption"].groupby("y").value.sum()
    wi = d[d.variable.str.startswith(("offshore_wind", "onshore_wind"))].groupby("y").value.sum()
    rows = []
    f = answer("q1055", "How much of Denmark's electricity came from the sun from 1 January to 12 October 2026, against the same span of 2025?", "", [], rows, [T],
               "Energinet's settlement data for DK1 and DK2: the sun's four measures and gross consumption (MWh) over the UTC hours from 1 January to 12 October.")
    for y in YRS:
        set_("q1055", f, f"solar_mwh_{y}", float(so[y])); set_("q1055", f, f"consumption_mwh_{y}", float(gc[y])); set_("q1055", f, f"share_pct_{y}", float(100 * so[y] / gc[y])); set_("q1055", f, f"wind_mwh_{y}", float(wi[y]))
        rows.append(row(T, "energinet:DK", "solar, sum", f"{y}-01-01T00:00:00Z", float(so[y]), "the sun (MWh)", y))
        rows.append(row(T, "energinet:DK", "gross_consumption, sum", f"{y}-01-01T00:00:00Z", float(gc[y]), "gross consumption (MWh)", y))
    set_("q1055", f, "change_pct", pc(f["solar_mwh_2026"], f["solar_mwh_2025"]))
    A["q1055"]["sentence"] = (f"The sun made {f['share_pct_2026']:.1f}% of Denmark's electricity use from 1 January to 12 October 2026, against {f['share_pct_2025']:.1f}% in 2025; "
                              f"its output rose {f['change_pct']:.1f}%.")

    # ---------------- q1056
    T = "energy_charts_central_europe"
    Y4 = ("2023", "2024", "2025", "2026")
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[d.value.notna() & d.ts_utc.str[:4].isin(Y4) & (d.ts_utc.str[5:10] <= "10-22")].copy(); d["y"] = d.ts_utc.str[:4]; d["c"] = d.entity.str.split(":").str[1]
    wn = d[d.entity.str.endswith(":wind_onshore") & (d.variable == "public_net_power")].groupby(["c", "y"]).value.sum()
    lo = d[d.variable == "load"].groupby(["c", "y"]).value.sum()
    cs = sorted(wn.index.get_level_values(0).unique())
    rows = []
    f = answer("q1056", "In which central European country did power from the wind grow the most from 1 January to 22 October 2026, against the same span of 2025?", "", [], rows, [T],
               "Energy-Charts' onshore wind for Austria, Switzerland and Czechia, hourly means summed (MWh) over the UTC hours from 1 January to 22 October, 2023 to 2026; the share of the load beside.")
    for c in cs:
        for y in Y4:
            v = float(wn.get((c, y), 0.0)); set_("q1056", f, f"{c}_wind_mwh_{y}", v)
            if lo.get((c, y), 0):
                set_("q1056", f, f"{c}_share_pct_{y}", 100 * v / float(lo[(c, y)]))
            rows.append(row(T, f"energy_charts:{c}:wind_onshore", "public_net_power, sum", f"{y}-01-01T00:00:00Z", v, "wind, 1 January to 22 October (MWh)", f"{c} {y}"))
        set_("q1056", f, f"{c}_change_pct", pc(f[f"{c}_wind_mwh_2026"], f[f"{c}_wind_mwh_2025"])); set_("q1056", f, f"{c}_change_mwh", f[f"{c}_wind_mwh_2026"] - f[f"{c}_wind_mwh_2025"])
    set_("q1056", f, "top_pct", max(cs, key=lambda c: (f[f"{c}_change_pct"], c))); set_("q1056", f, "top_mwh", max(cs, key=lambda c: (f[f"{c}_change_mwh"], c)))
    set_("q1056", f, "countries", ",".join(cs))
    assert f["top_pct"] == "cz" and f["top_mwh"] == "at"
    A["q1056"]["sentence"] = (f"Of Austria, Switzerland and Czechia, Czechia's wind grew the most from 1 January to 22 October 2026, {f['cz_change_pct']:.1f}% on 2025, "
                              f"but Austria's added the most energy ({f['at_change_mwh'] / 1e3:,.0f} GWh, {f['at_change_pct']:.1f}%).")

    # ---------------- q1057
    T = "eurostat_gas_imports_monthly"
    AGG = ("TOTAL", "EUR_OTH", "NSP", "AME_OTH", "ASI_NME_OTH")
    d = read(T, usecols=["ts_utc", "value", "x_geo_code", "x_siec", "x_partner"], )
    d = d[(d.x_geo_code == "EU27_2020") & (d.x_siec == "G3000") & d.value.notna()].copy(); d["ym"] = d.ts_utc.str[:7]
    d = d.drop_duplicates(["x_partner", "ym"], keep="last")
    last = d[d.x_partner == "TOTAL"].ym.max(); mm = int(last[5:7])
    z = {}
    for p, g in d.groupby("x_partner"):
        s_ = g.set_index("ym").value.astype(float)
        z[p] = ym9(s_, mm) if p in AGG else {y: float(s_[(s_.index.str[:4] == y) & (s_.index.str[5:7].astype(int) <= mm)].sum()) for y in YRS}
    tot = z["TOTAL"]
    rows = []
    f = answer("q1057", "Which country sent the European Union the most more natural gas from January to September 2026 than in the same months of 2025?", "", [], rows, [T],
               "In part: Eurostat's EU27 imports of natural gas by partner end in August 2026, so January to August (TWh, gross calorific value); partners outside the EU only.")
    set_("q1057", f, "last_month", last)
    set_("q1057", f, "total_twh_2025", tot["2025"] / 1e6); set_("q1057", f, "total_twh_2026", tot["2026"] / 1e6); set_("q1057", f, "total_change_pct", pc(tot["2026"], tot["2025"]))
    ex = [p for p in z if p not in AGG and p not in EU27]
    ch = {p: z[p].get("2026", 0) - z[p].get("2025", 0) for p in ex}
    for i, p in enumerate(sorted(ex, key=lambda p: (-ch[p], p))[:3]):
        set_("q1057", f, f"add{i + 1}", p); set_("q1057", f, f"add{i + 1}_twh", ch[p] / 1e6); set_("q1057", f, f"add{i + 1}_twh_2026", z[p].get("2026", 0) / 1e6); set_("q1057", f, f"add{i + 1}_twh_2025", z[p].get("2025", 0) / 1e6)
    for i, p in enumerate(sorted(ex, key=lambda p: (ch[p], p))[:3]):
        set_("q1057", f, f"fall{i + 1}", p); set_("q1057", f, f"fall{i + 1}_twh", ch[p] / 1e6); set_("q1057", f, f"fall{i + 1}_twh_2026", z[p].get("2026", 0) / 1e6)
    for i, p in enumerate(sorted(ex, key=lambda p: (-z[p].get("2026", 0), p))[:3]):
        set_("q1057", f, f"big{i + 1}", p); set_("q1057", f, f"big{i + 1}_twh_2026", z[p].get("2026", 0) / 1e6); set_("q1057", f, f"big{i + 1}_share_pct_2026", 100 * z[p].get("2026", 0) / tot["2026"])
    for p in ("TOTAL", "NO", "US", "QA", "RU"):
        for y in YRS:
            rows.append(row(T, f"eurostat_gas_imports:EU27_2020:G3000:{p}", "imports, sum", f"{y}-01-01T00:00:00Z", z[p].get(y, 0), "January to August (MWh)", f"{p} {y}"))
    assert f["add1"] == "NO" and f["fall1"] == "QA" and last == "2026-08"
    A["q1057"]["sentence"] = (f"In part (January to August, the months held): Norway sent the EU {f['add1_twh']:.1f} TWh more gas than a year before, the most of any partner, "
                              f"while the EU's imports fell {abs(f['total_change_pct']):.1f}%; Qatar sent {abs(f['fall1_twh']):.1f} TWh less.")

    # ---------------- q1058
    T = "eia_international_electricity_annual"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.variable == "generation") & d.value.notna()].copy(); d["y"] = d.ts_utc.str[:4]
    d = d.drop_duplicates(["entity", "y"], keep="last").set_index(["entity", "y"]).value.astype(float)
    rows = []
    f = answer("q1058", "How much electricity did India make from coal in 2024, the newest year held, against 2014?", "", [], rows, [T],
               "Refused as asked: EIA's international electricity held is the US's, Canada's and Mexico's, not India's. Their generation from coal (MWh) and its share of all generation are given.")
    set_("q1058", f, "refused", "eia_international_electricity_annual holds the US, Canada and Mexico, not India")
    for c in ("USA", "CAN", "MEX"):
        for y in ("2014", "2024"):
            co = d[(f"eia_intl:{c}:30", y)]; al = d[(f"eia_intl:{c}:2", y)]
            set_("q1058", f, f"{c}_coal_mwh_{y}", float(co)); set_("q1058", f, f"{c}_coal_share_pct_{y}", float(100 * co / al))
            rows.append(row(T, f"eia_intl:{c}:30", "generation", f"{y}-01-01T00:00:00Z", float(co), "generation from coal (MWh)", f"{c} {y}"))
        set_("q1058", f, f"{c}_coal_change_pct", pc(f[f"{c}_coal_mwh_2024"], f[f"{c}_coal_mwh_2014"]))
    A["q1058"]["sentence"] = (f"Refused as asked: the table holds the US, Canada and Mexico, not India. The US made {abs(f['USA_coal_change_pct']):.1f}% less power from coal in 2024 than in 2014, "
                              f"{f['USA_coal_share_pct_2024']:.1f}% of its generation against {f['USA_coal_share_pct_2014']:.1f}%.")
    A["q1058"]["refused"] = True

    # ---------------- q1059
    T = "dst_dk_electricity_supply_annual"
    d = read(T, usecols=["variable", "ts_utc", "value"]); d = d[d.value.notna()].copy(); d["y"] = d.ts_utc.str[:4]
    v = d.drop_duplicates(["variable", "y"], keep="last").set_index(["variable", "y"]).value.astype(float)
    g = lambda k, y: float(v.get((k, y), 0.0))
    rows = []
    f = answer("q1059", "How much of Denmark's electricity came from coal in 2025, against 1990?", "", [], rows, [T],
               "Refused as asked: Statistics Denmark's supply held is production, imports, wind, hydro and the sun, not coal. Production other than wind, hydro and the sun "
               "(coal, gas, oil, biomass and waste together) is given, with its share of production.")
    set_("q1059", f, "refused", "dst_dk_electricity_supply_annual holds production, imports, wind, hydro and the sun, not coal")
    for y in ("1990", "2025"):
        p = g("electricity_production", y); rest = p - sum(g(k, y) for k in ("wind_power_supply", "hydro_power_supply", "solar_power_supply"))
        set_("q1059", f, f"production_mwh_{y}", p); set_("q1059", f, f"other_than_wind_hydro_sun_mwh_{y}", rest); set_("q1059", f, f"other_share_pct_{y}", 100 * rest / p)
        set_("q1059", f, f"wind_mwh_{y}", g("wind_power_supply", y)); set_("q1059", f, f"solar_mwh_{y}", g("solar_power_supply", y))
        set_("q1059", f, f"wind_sun_share_pct_{y}", 100 * (g("wind_power_supply", y) + g("solar_power_supply", y)) / p)
        for k in ("electricity_production", "wind_power_supply", "hydro_power_supply", "solar_power_supply"):
            rows.append(row(T, "dst_ene:dk", k, f"{y}-01-01T00:00:00Z", g(k, y), k, y))
    A["q1059"]["sentence"] = (f"Refused as asked: the table holds no coal. Power other than wind, hydro and the sun made {f['other_share_pct_2025']:.1f}% of Denmark's production in 2025, "
                              f"against {f['other_share_pct_1990']:.1f}% in 1990; the wind and the sun made {f['wind_sun_share_pct_2025']:.1f}%.")
    A["q1059"]["refused"] = True

    # ================= BC4
    # ---------------- q1060
    T = "eia930_region_pair_hourly"
    d = read(T, usecols=["entity", "ts_utc", "value"])
    d = d[d.value.notna() & d.ts_utc.str[:4].isin(YRS) & (d.ts_utc.str[5:10] <= "12-14")].copy(); d["y"] = d.ts_utc.str[:4]; d["p"] = d.entity.str.split(":").str[1]; d["a"] = d.value.abs()
    g_ = d.groupby(["p", "y"]).agg(a=("a", "sum"), n=("value", "sum"), h=("value", "count"))
    prs = sorted(d.p.unique()); us = [p for p in prs if "CAN" not in p and "MEX" not in p]
    A_ = lambda p, y: float(g_.loc[(p, y), "a"]) if (p, y) in g_.index else 0.0
    rows = []
    f = answer("q1060", "Which pair of US regions traded the most electricity with each other from 1 January to 14 December 2026, against the same span of 2025?", "", [], rows, [T],
               "The ERW's EIA-930 region pairs: the hourly flow between each pair, its absolute value summed (MWh) over the UTC hours from 1 January to 14 December; "
               "pairs with Canada or Mexico are left out of the ranking.")
    for p in prs:
        for y in YRS:
            set_("q1060", f, f"{p}_abs_mwh_{y}", A_(p, y)); set_("q1060", f, f"{p}_net_mwh_{y}", float(g_.loc[(p, y), "n"]) if (p, y) in g_.index else 0.0)
            set_("q1060", f, f"{p}_hours_{y}", int(g_.loc[(p, y), "h"]) if (p, y) in g_.index else 0)
    o = sorted(us, key=lambda p: (-A_(p, "2026"), p))
    for i, p in enumerate(o[:3]):
        set_("q1060", f, f"top{i + 1}", p); set_("q1060", f, f"top{i + 1}_twh_2026", A_(p, "2026") / 1e6); set_("q1060", f, f"top{i + 1}_change_pct", pc(A_(p, "2026"), A_(p, "2025")))
    gr = sorted(us, key=lambda p: (-(A_(p, "2026") - A_(p, "2025")), p))
    set_("q1060", f, "grew_most", gr[0]); set_("q1060", f, "grew_most_twh", (A_(gr[0], "2026") - A_(gr[0], "2025")) / 1e6)
    set_("q1060", f, "us_pairs", len(us)); set_("q1060", f, "rank_2025_of_top1", sorted(us, key=lambda p: (-A_(p, "2025"), p)).index(o[0]) + 1)
    for p in us:
        for y in YRS:
            rows.append(row(T, f"eia930:{p}", "interchange_mw, absolute sum", f"{y}-01-01T00:00:00Z", A_(p, y), "1 January to 14 December (MWh)", f"{p} {y}"))
    assert f["top1"] == "CAL-SW" and f["top2"] == "CAL-NW"
    A["q1060"]["sentence"] = (f"California and the Southwest traded the most power of any pair of US regions from 1 January to 14 December 2026, {f['top1_twh_2026']:.1f} TWh, "
                              f"{abs(f['top1_change_pct']):.1f}% less than in 2025; California and the Northwest, second, traded {f['top2_change_pct']:.1f}% more.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bc.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBC.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
