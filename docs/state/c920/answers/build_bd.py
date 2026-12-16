"""Chain 920, Part BD, route 1: answer the twenty questions of questions_bd.md (q1061 to q1080) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1061.csv to q1080.csv,
their .py and .do files, and answersBD.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bd.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1061, 1081)]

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

    def S(d, cols):
        """the columns as strings, missing as ''."""
        for c in cols:
            d[c] = d[c].astype(str).replace("nan", "")
        return d

    def num(s):
        return pd.to_numeric(s, errors="coerce")

    # ================= BD1
    # ---------------- q1061
    T = "caiso_grid_emergencies"
    d = S(read(T, usecols=["event_date", "event_type"]), ["event_date", "event_type"])
    d["day"] = d.event_date.str[:10]; d = d[d.day.str[5:] <= "10-07"].copy(); d["y"] = d.day.str[:4]
    ys = [str(y) for y in range(1999, 2027)]
    n = {y: int(d[d.y == y].day.nunique()) for y in ys}
    rows = []
    f = answer("q1061", "On how many days from 1 January to 7 October 2026 did California's grid operator issue an emergency notice of any kind, against the same span of each year held since 1998?", "", [], rows, [T],
               "CAISO's grid emergencies history: a Pacific day counts once when any notice of any type covers it, 1 January to 7 October of each year from 1999 "
               "(1998 is held from 30 May only). The table ends on 8 October 2026.")
    for y in ys:
        set_("q1061", f, f"days_{y}", n[y]); rows.append(row(T, "caiso", "days with a notice", f"{y}-01-01T00:00:00Z", n[y], "days with any notice, 1 January to 7 October", y))
    set_("q1061", f, "first_year", ys[0]); set_("q1061", f, "years", len(ys))
    k26 = d[d.y == "2026"].event_type.value_counts()
    set_("q1061", f, "kinds_2026", ",".join(f"{k}:{int(k26[k])}" for k in sorted(k26.index)))
    set_("q1061", f, "days_list_2026", ",".join(sorted(d[d.y == "2026"].day.unique())))
    set_("q1061", f, "rank_low_2026", rank(n, "2026", high=False)[0]); set_("q1061", f, "fewest_year", rank(n, "2026", high=False)[1])
    set_("q1061", f, "most_year", rank(n, "2026")[1]); set_("q1061", f, "years_fewer_than_2026", ",".join(y for y in ys if n[y] < n["2026"]))
    A["q1061"]["sentence"] = (f"California's grid operator issued a notice on {f['days_2026']} days from 1 January to 7 October 2026, all of them restricted maintenance operations, "
                              f"against {f['days_2025']} in 2025 and {f['days_' + f['most_year']]} in {f['most_year']}; only {f['years_fewer_than_2026'].replace(',', ' and ')} had fewer of the {f['years']} years from 1999.")

    # ---------------- q1062
    T = "usbr_crsp_reservoirs_daily"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.entity == "usbr_hydrodata:917") & (d.variable == "pool_elevation") & d.value.notna()].copy()
    d["day"] = d.ts_utc.str[:10]; d["y"] = d.day.str[:4]
    d = d.drop_duplicates("day", keep="last")
    nd = d.groupby("y").day.count()
    keep = [y for y in nd.index if (y >= "1965" and nd[y] >= 360) or y == "2026"]
    rows = []
    f = answer("q1062", "How low did Lake Powell fall at its lowest from 1 January to 21 October 2026, against each year's lowest since it first filled?", "", [], rows, [T],
               "Refused as asked: Reclamation's daily data held is Flaming Gorge, Blue Mesa, Morrow Point and Crystal, not Lake Powell. "
               "Flaming Gorge's lowest daily pool elevation (feet above sea level) is given for each year from 1965 holding at least 360 days, and 2026 to 21 October.")
    set_("q1062", f, "refused", "usbr_crsp_reservoirs_daily holds Flaming Gorge, Blue Mesa, Morrow Point and Crystal, not Lake Powell")
    lo = {}
    for y in keep:
        z = d[d.y == y]
        if y == "2026":
            z = z[z.day.str[5:] <= "10-21"]
        k = min(zip(z.value, z.day))
        lo[y] = (float(k[0]), k[1])
    for y in sorted(lo):
        set_("q1062", f, f"fg_min_ft_{y}", lo[y][0]); set_("q1062", f, f"fg_min_day_{y}", lo[y][1])
        rows.append(row(T, "usbr_hydrodata:917", "pool_elevation, lowest day", f"{lo[y][1]}T00:00:00Z", lo[y][0], "the year's lowest day (ft)", y))
    v = {y: lo[y][0] for y in lo}
    set_("q1062", f, "fg_years", len(v)); set_("q1062", f, "fg_first_year", min(v))
    set_("q1062", f, "fg_rank_low_2026", rank(v, "2026", high=False)[0]); set_("q1062", f, "fg_lowest_year", rank(v, "2026", high=False)[1])
    A["q1062"]["sentence"] = (f"Refused as asked: the table holds no Lake Powell. Flaming Gorge, upstream on the Green River, fell to {f['fg_min_ft_2026']:,.1f} ft on {f['fg_min_day_2026']}, "
                              f"{f['fg_min_ft_2025'] - f['fg_min_ft_2026']:.1f} ft below 2025's lowest, the {f['fg_rank_low_2026']}th lowest of {f['fg_years']} years (the lowest in {f['fg_lowest_year']}).")
    A["q1062"]["refused"] = True

    # ---------------- q1063
    T = "usgs_streamflow_daily"
    d = read(T, usecols=["entity", "ts_utc", "value", "node"])
    d = d[d.value.notna() & (d.ts_utc.str[5:10] <= "10-21")].copy(); d["y"] = d.ts_utc.str[:4]
    g = d.groupby(["entity", "y"]).value.agg(["mean", "count"])
    rows = []
    f = answer("q1063", "Which river gauge held ran furthest below its own usual flow from 1 January to 21 October 2026, against the same span of each year held?", "", [], rows, [T],
               "USGS daily mean discharge (ft3/s) at the gauges held below the dams: each gauge's mean over 1 January to 21 October 2026, against the mean of its 2015 to 2025 "
               "means over the same span (years holding at least 290 of the days); gauges with fewer than 290 days in 2026 or fewer than eight such years are left out.")
    res = {}; nm = d.drop_duplicates("entity", keep="last").set_index("entity").node
    for e in sorted(d.entity.unique()):
        ge = g.loc[e]
        if "2026" not in ge.index or ge.loc["2026", "count"] < 290:
            continue
        past = ge[(ge.index >= "2015") & (ge.index <= "2025") & (ge["count"] >= 290)]["mean"]
        if len(past) < 8:
            continue
        m26 = float(ge.loc["2026", "mean"]); usual = float(past.mean())
        res[e] = pc(m26, usual)
        set_("q1063", f, f"{e}_mean_cfs_2026", m26); set_("q1063", f, f"{e}_usual_cfs", usual); set_("q1063", f, f"{e}_vs_usual_pct", res[e]); set_("q1063", f, f"{e}_past_years", len(past))
        set_("q1063", f, f"{e}_days_2026", int(ge.loc["2026", "count"]))
        yr = {y: float(ge.loc[y, "mean"]) for y in ge.index if ge.loc[y, "count"] >= 290}
        set_("q1063", f, f"{e}_rank_low_2026", rank(yr, "2026", high=False)[0])
        rows.append(row(T, e, "discharge, mean", "2026-01-01T00:00:00Z", m26, "2026 mean, 1 January to 21 October (ft3/s)", nm[e]))
        rows.append(row(T, e, "discharge, mean of the years' means", "2015-01-01T00:00:00Z", usual, "usual, 2015 to 2025 (ft3/s)", nm[e]))
    set_("q1063", f, "gauges_compared", len(res))
    lo_ = min(res, key=lambda k: (res[k], k)); hi_ = max(res, key=lambda k: (res[k], k))
    set_("q1063", f, "lowest", lo_); set_("q1063", f, "lowest_name", nm[lo_]); set_("q1063", f, "lowest_pct", res[lo_])
    set_("q1063", f, "highest", hi_); set_("q1063", f, "highest_name", nm[hi_]); set_("q1063", f, "highest_pct", res[hi_])
    A["q1063"]["sentence"] = (f"Of the {f['gauges_compared']} gauges held that can be compared, the Colorado River at Lees Ferry, below Glen Canyon Dam, ran furthest below its usual flow "
                              f"from 1 January to 21 October 2026: {abs(f['lowest_pct']):.1f}% below its 2015 to 2025 mean.")

    # ---------------- q1064
    T = "usdm_drought_state_weekly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.variable == "d2") & d.value.notna()].copy(); d["day"] = d.ts_utc.str[:10]; d["s"] = d.entity.str.split(":").str[1]
    last = d.day.max(); prev = d[d.day <= f"{int(last[:4]) - 1}{last[4:]}"].day.max()
    z = d[d.day == last].drop_duplicates("s", keep="last").set_index("s").value.astype(float)
    zp = d[d.day == prev].drop_duplicates("s", keep="last").set_index("s").value.astype(float)
    rows = []
    f = answer("q1064", "Which state had the largest share of its land in severe drought or worse on 20 October 2026, and how much against a year before?", "", [], rows, [T],
               "The US Drought Monitor's state statistics: D2, the share of each state's area in severe drought or worse, on the newest map (20 October 2026) and on the map "
               "a year before (14 October 2025, the latest on or before 20 October 2025).")
    set_("q1064", f, "map_date", last); set_("q1064", f, "map_date_year_before", prev)
    o = sorted(z.index, key=lambda s: (-z[s], s))
    for i, s in enumerate(o[:5]):
        set_("q1064", f, f"top{i + 1}", s); set_("q1064", f, f"top{i + 1}_pct", float(z[s])); set_("q1064", f, f"top{i + 1}_pct_year_before", float(zp[s]) if s in zp.index else None)
    for s in o[:5]:
        rows.append(row(T, f"usdm:{s}", "d2", f"{last}T00:00:00Z", z[s], "share in D2 or worse (pct)", s))
        rows.append(row(T, f"usdm:{s}", "d2", f"{prev}T00:00:00Z", zp[s], "a year before (pct)", s))
    set_("q1064", f, "states", len(z)); set_("q1064", f, "states_over_half", int((z > 50).sum())); set_("q1064", f, "states_over_half_year_before", int((zp > 50).sum()))
    set_("q1064", f, "states_none", int((z == 0).sum()))
    ar = d[d.s == "AR"].drop_duplicates("day", keep="last").set_index("day").value.astype(float)
    for k in sorted(ar.index):
        if k >= "2025-01-01":
            set_("q1064", f, f"ar_d2_{k}", float(ar[k])); rows.append(row(T, "usdm:AR", "d2", f"{k}T00:00:00Z", ar[k], "Arkansas, each map from 2025 (pct)", k))
    m_ = ext(ar); set_("q1064", f, "ar_max_pct", float(ar[m_])); set_("q1064", f, "ar_max_date", m_); set_("q1064", f, "ar_first_map", ar.index.min())
    for y in sorted({k[:4] for k in ar.index}):
        set_("q1064", f, f"ar_max_pct_{y}", float(ar[ar.index.str[:4] == y].max()))
    A["q1064"]["sentence"] = (f"On 20 October 2026, {f['top1_pct']:.1f}% of Arkansas was in severe drought or worse, the most of any state, against {f['top1_pct_year_before']:.1f}% a year before; "
                              f"{f['states_over_half']} states had more than half their land so, against {f['states_over_half_year_before']} a year before.")

    # ---------------- q1065
    T = "carbon_intensity_hourly"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        parts.append(ch[(ch.variable == "intensity_generation") & ch.value.notna() & ch.ts_utc.str[:4].isin(YRS) & (ch.ts_utc.str[5:10] <= "12-11")])
    d = pd.concat(parts); d["b"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    g = d.groupby(["b", "y"]).value.agg(["mean", "count"])
    bas = sorted(b for b in d.b.unique() if all((b, y) in g.index and g.loc[(b, y), "count"] >= 0.9 * 8280 for y in YRS))
    rows = []
    f = answer("q1065", "Which American grid's power gave off the least carbon dioxide for each MWh from 1 January to 11 December 2026, and which the most, against the same span of 2025?", "", [], rows, [T],
               "The ERW's carbon intensity from EIA's emissions and generation (kgCO2/MWh generated): the mean of each grid's hourly values over the UTC hours from 1 January to "
               "11 December, for the grids holding nine in ten of the hours in both years. The table holds the hourly values only.")
    m = {(b, y): float(g.loc[(b, y), "mean"]) for b in bas for y in YRS}
    for b in bas:
        for y in YRS:
            set_("q1065", f, f"{b}_kg_mwh_{y}", m[(b, y)]); set_("q1065", f, f"{b}_hours_{y}", int(g.loc[(b, y), "count"]))
            rows.append(row(T, f"eia930:{b}", "intensity_generation, mean", f"{y}-01-01T00:00:00Z", m[(b, y)], "mean of the hours (kgCO2/MWh)", f"{b} {y}"))
    set_("q1065", f, "grids", len(bas))
    lo_ = min(bas, key=lambda b: (m[(b, "2026")], b)); hi_ = max(bas, key=lambda b: (m[(b, "2026")], b))
    set_("q1065", f, "least", lo_); set_("q1065", f, "most", hi_)
    set_("q1065", f, "least_change_pct", pc(m[(lo_, "2026")], m[(lo_, "2025")])); set_("q1065", f, "most_change_pct", pc(m[(hi_, "2026")], m[(hi_, "2025")]))
    ch_ = {b: pc(m[(b, "2026")], m[(b, "2025")]) for b in bas}
    fm = min(bas, key=lambda b: (ch_[b], b)); set_("q1065", f, "fell_most", fm); set_("q1065", f, "fell_most_pct", ch_[fm])
    set_("q1065", f, "fell_count", sum(1 for b in bas if ch_[b] < 0))
    A["q1065"]["sentence"] = (f"California's grid gave off the least carbon dioxide for each MWh of the {f['grids']} grids held from 1 January to 11 December 2026, {f['CISO_kg_mwh_2026']:.0f} kg, "
                              f"{abs(f['least_change_pct']):.1f}% less than in 2025; the Midwest's (MISO) the most, {f['MISO_kg_mwh_2026']:.0f} kg.")

    # ---------------- q1066
    T = "storage_buildout_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.variable == "battery_operating_mw") & d.value.notna()].copy(); d["m"] = d.ts_utc.str[:7]; d["k"] = d.entity.str.split(":").str[1]
    v = d.drop_duplicates(["k", "m"], keep="last").set_index(["k", "m"]).value.astype(float)
    rows = []
    f = answer("q1066", "Which state added the most battery power to its grid from January to October 2026, and how much?", "", [], rows, [T],
               "Refused as asked: the ERW's storage build-out (from EIA's generator inventory) is by grid operator, the rest of the US and the total, not by state. "
               "Each one's operating battery MW at the end of October 2026 less that at the end of December 2025, and the same for 2025 (October 2025 less December 2024).")
    set_("q1066", f, "refused", "storage_buildout_monthly holds the grids (ISOs), the rest of the US and the total, not states")
    set_("q1066", f, "last_month", d[d.k == "total"].m.max())
    ks = sorted(d.k.unique())
    for k in ks:
        set_("q1066", f, f"{k}_mw_2025_12", float(v[(k, "2025-12")])); set_("q1066", f, f"{k}_mw_2026_10", float(v[(k, "2026-10")]))
        set_("q1066", f, f"{k}_added_mw", float(v[(k, "2026-10")] - v[(k, "2025-12")])); set_("q1066", f, f"{k}_added_mw_2025", float(v[(k, "2025-10")] - v[(k, "2024-12")]))
        rows.append(row(T, d[d.k == k].entity.iloc[0], "battery_operating_mw, added", "2026-10-01T00:00:00Z", f[f"{k}_added_mw"], "added, January to October 2026 (MW)", k))
    gk = [k for k in ks if k != "total"]
    t = max(gk, key=lambda k: (f[f"{k}_added_mw"], k))
    set_("q1066", f, "most_added", t); set_("q1066", f, "most_added_share_pct", 100 * f[f"{t}_added_mw"] / f["total_added_mw"])
    A["q1066"]["sentence"] = (f"Refused as asked: the table is by grid, not state. Texas's grid (ERCOT) added the most battery power from January to October 2026, {f['ercot_added_mw']:,.0f} MW, "
                              f"{f['most_added_share_pct']:.1f}% of the {f['total_added_mw']:,.0f} MW the US added.")
    A["q1066"]["refused"] = True

    # ================= BD2
    # ---------------- q1067
    T = "uspvdb_solar_facilities"
    d = read(T, usecols=["entity_id", "project_name", "state", "capacity_ac_mw"])
    d["c"] = num(d.capacity_ac_mw); d = d[d.c.notna()].copy(); d = S(d, ["project_name", "state"])
    st = d.groupby("state").c.sum(); tot = float(d.c.sum())
    rows = []
    f = answer("q1067", "In the US solar facilities database of October 2026, which state holds the most large-scale solar capacity, and how many facilities are of 100 MW or more?", "", [], rows, [T],
               "USGS and LBNL's US Large-Scale Solar Photovoltaic Database (facilities in operation): the AC capacity (MW) summed by state, and the facilities of 100 MW AC or more.")
    o = sorted(st.index, key=lambda s: (-st[s], s))
    for i, s in enumerate(o[:3]):
        set_("q1067", f, f"top{i + 1}", s); set_("q1067", f, f"top{i + 1}_mw", float(st[s])); set_("q1067", f, f"top{i + 1}_share_pct", float(100 * st[s] / tot))
        rows.append(row(T, f"uspvdb:{s}", "capacity_ac_mw, sum", "2026-10-23T00:00:00Z", st[s], "AC capacity by state (MW)", s))
    set_("q1067", f, "facilities", int(len(d))); set_("q1067", f, "total_mw", tot); set_("q1067", f, "facilities_ge100", int((d.c >= 100).sum()))
    b_ = min(zip(-d.c, d.project_name, d.state))
    set_("q1067", f, "largest", b_[1]); set_("q1067", f, "largest_state", b_[2]); set_("q1067", f, "largest_mw", float(-b_[0]))
    rows.append(row(T, "uspvdb", "facilities of 100 MW or more", "2026-10-23T00:00:00Z", f["facilities_ge100"], "count", "100 MW or more"))
    A["q1067"]["sentence"] = (f"Texas holds the most large-scale solar of any state in the October 2026 database, {f['top1_mw'] / 1e3:.1f} GW, just ahead of California's {f['top2_mw'] / 1e3:.1f} GW; "
                              f"{f['facilities_ge100']} of the {f['facilities']:,} facilities are of 100 MW or more.")

    # ---------------- q1068
    T = "ornl_eha_hydropower_plants"
    d = read(T, usecols=["state", "hy_mw", "psh_mw"]); d = S(d, ["state"])
    d["h"] = num(d.hy_mw).fillna(0.0); d["p"] = num(d.psh_mw).fillna(0.0)
    hy = d.groupby("state").h.sum(); ps = d.groupby("state").p.sum(); th = float(hy.sum())
    rows = []
    f = answer("q1068", "In ORNL's list of hydropower plants of October 2026, which state holds the most hydropower capacity, and what share of the country's?", "", [], rows, [T],
               "ORNL's Existing Hydropower Assets plant database (FY2026): conventional hydropower capacity (hy_mw) summed by state; pumped storage (psh_mw) given apart.")
    o = sorted(hy.index, key=lambda s: (-hy[s], s))
    for i, s in enumerate(o[:3]):
        set_("q1068", f, f"top{i + 1}", s); set_("q1068", f, f"top{i + 1}_hy_mw", float(hy[s])); set_("q1068", f, f"top{i + 1}_share_pct", float(100 * hy[s] / th))
        rows.append(row(T, f"ornl_eha:{s}", "hy_mw, sum", "2026-10-23T00:00:00Z", hy[s], "conventional hydro by state (MW)", s))
    set_("q1068", f, "plants", int(len(d))); set_("q1068", f, "hy_mw", th); set_("q1068", f, "psh_mw", float(ps.sum()))
    p_ = max(ps.index, key=lambda s: (ps[s], s)); set_("q1068", f, "psh_top", p_); set_("q1068", f, "psh_top_mw", float(ps[p_]))
    A["q1068"]["sentence"] = (f"Washington holds {f['top1_share_pct']:.1f}% of America's conventional hydropower in ORNL's 2026 list, {f['top1_hy_mw'] / 1e3:.1f} GW, "
                              f"more than California and Oregon together ({(f['top2_hy_mw'] + f['top3_hy_mw']) / 1e3:.1f} GW).")

    # ---------------- q1069
    T = "hifld_transmission_lines"
    d = read(T, usecols=["operator", "x_voltage_kv", "x_length_km"])
    d["v"] = num(d.x_voltage_kv); d["L"] = num(d.x_length_km); d = d[(d.v >= 345) & d.L.notna()].copy()
    d["o"] = d.operator.astype(str).replace("nan", "").replace("", "(none)")
    km = d.groupby("o").L.sum(); tot = float(km.sum())
    rows = []
    f = answer("q1069", "In the federal map of transmission lines of November 2026, which owner holds the most miles of line of 345 kV or more?", "", [], rows, [T],
               "HIFLD's electric power transmission lines: the length (km on a sphere, given in miles) of lines of 345 kV or more, summed by HIFLD's owner as printed; "
               "an owner given as NOT AVAILABLE is left out of the ranking but counted in the total. HIFLD prints owners as each source wrote them: "
               "American Electric Power's names and Oncor's two spellings are also summed (mended after round Y54).")
    set_("q1069", f, "lines_ge345", int(len(d))); set_("q1069", f, "miles_ge345", tot / 1.609344)
    set_("q1069", f, "not_available_miles", float(km.get("NOT AVAILABLE", 0.0)) / 1.609344)
    o = sorted((k for k in km.index if k not in ("NOT AVAILABLE", "(none)")), key=lambda k: (-km[k], k))
    for i, k in enumerate(o[:5]):
        set_("q1069", f, f"top{i + 1}", k); set_("q1069", f, f"top{i + 1}_miles", float(km[k]) / 1.609344); set_("q1069", f, f"top{i + 1}_share_pct", float(100 * km[k] / tot))
        rows.append(row(T, "hifld", "x_length_km, sum, in miles", "2026-11-20T00:00:00Z", km[k] / 1.609344, "miles of 345 kV or more", k))
    aep = [k for k in km.index if k.upper().startswith("AEP") or k.upper().startswith("AMERICAN ELECTRIC POWER") or k in ("APPALACHIAN POWER CO", "INDIANA MICHIGAN POWER CO", "OHIO POWER CO", "PUBLIC SERVICE CO OF OKLAHOMA", "SOUTHWESTERN ELECTRIC POWER CO", "SOUTHWESTERN ELECTRIC POWER CO.", "KENTUCKY POWER CO")]
    set_("q1069", f, "aep_names", len(aep)); set_("q1069", f, "aep_group_miles", float(km[aep].sum()) / 1.609344)
    onc = [k for k in km.index if k.upper().startswith("ONCOR")]
    set_("q1069", f, "oncor_names", len(onc)); set_("q1069", f, "oncor_all_miles", float(km[onc].sum()) / 1.609344)
    rows.append(row(T, "hifld", "x_length_km, sum, in miles", "2026-11-20T00:00:00Z", f["aep_group_miles"], "miles of 345 kV or more", "American Electric Power's names together"))
    A["q1069"]["sentence"] = (f"Under one owner's name as printed, the Bonneville Power Administration holds the most line of 345 kV or more in the federal map, {f['top1_miles']:,.0f} miles "
                              f"of {f['miles_ge345']:,.0f}; but American Electric Power's companies, printed under {f['aep_names']} names, hold {f['aep_group_miles']:,.0f} together, and Oncor's two spellings {f['oncor_all_miles']:,.0f}.")

    # ---------------- q1070
    T = "boem_renewable_leases"
    d = S(read(T, usecols=["resource_type", "effective_year", "boem_status"]), ["resource_type", "effective_year", "boem_status"])
    d["effective_year"] = d.effective_year.str.replace(r"\.0$", "", regex=True)
    rows = []
    f = answer("q1070", "How many acres of ocean are under offshore wind lease in BOEM's list of October 2026, and off which state the most?", "", [], rows, [T],
               "Refused as asked: BOEM's lease and grant list held gives each lease's number, lessee, kind, effective year and status, not its acres or the state it lies off. "
               "The leases are counted by BOEM's status.")
    set_("q1070", f, "refused", "boem_renewable_leases holds each lease's number, lessee, kind, year and status, not its acres or the state it lies off")
    set_("q1070", f, "leases", int(len(d)))
    c = d.boem_status.value_counts(); w = d[d.resource_type == "Wind"].boem_status.value_counts()
    for k in sorted(c.index):
        set_("q1070", f, f"status_{k}", int(c[k])); rows.append(row(T, "boem", "leases", "2026-10-21T00:00:00Z", c[k], "leases by status", k))
    for k in sorted(w.index):
        set_("q1070", f, f"wind_status_{k}", int(w[k]))
    yy = d[d.effective_year != ""].effective_year
    set_("q1070", f, "newest_year", yy.max()); set_("q1070", f, "leases_newest_year", int((d.effective_year == yy.max()).sum()))
    A["q1070"]["sentence"] = (f"Refused as asked: the list holds no acres and no states. Of the {f['leases']} renewable energy leases and grants BOEM lists, {f['status_Active']} are active, "
                              f"{f['wind_status_Active']} of them for wind; {f['leases_newest_year']} took effect in {f['newest_year']}, the newest year listed.")
    A["q1070"]["refused"] = True

    # ---------------- q1071
    T = "eia_lng_liquefaction_projects"
    d = read(T, usecols=["name", "status", "x_baseload_bcfd"]); d = S(d, ["name", "status"])
    d["b"] = num(d.x_baseload_bcfd); d = d[d.b.notna()].copy(); d["st"] = d.status.replace("", "commissioning")
    op = d[d.status == "operating"].copy(); op["t"] = op.name.str.split(",").str[0]
    pr = op.groupby("t").b.sum(); tot = float(op.b.sum())
    rows = []
    f = answer("q1071", "In EIA's list of LNG export terminals of October 2026, which terminal can ship the most, and what share of America's capacity is it?", "", [], rows, [T],
               "EIA's US liquefaction capacity: the baseload capacity (bcf a day) of the operating trains, summed by terminal (the project's name before its comma).")
    o = sorted(pr.index, key=lambda k: (-pr[k], k))
    set_("q1071", f, "terminals_operating", len(pr))
    for i, k in enumerate(o[:3]):
        set_("q1071", f, f"top{i + 1}", k); set_("q1071", f, f"top{i + 1}_bcfd", float(pr[k])); set_("q1071", f, f"top{i + 1}_share_pct", float(100 * pr[k] / tot))
    for k in o:
        rows.append(row(T, "eia_lng", "x_baseload_bcfd, operating trains", "2026-10-23T00:00:00Z", pr[k], "baseload capacity (bcf a day)", k))
    set_("q1071", f, "operating_bcfd", tot); set_("q1071", f, "operating_rows", int(len(op)))
    bs = d.groupby("st").b.sum()
    for k in sorted(bs.index):
        set_("q1071", f, f"bcfd_{k}", float(bs[k]))
    A["q1071"]["sentence"] = (f"Sabine Pass can ship the most of America's {f['terminals_operating']} operating LNG terminals, {f['top1_bcfd']:.2f} bcf a day, "
                              f"{f['top1_share_pct']:.1f}% of the {f['operating_bcfd']:.2f} bcf a day in operation; {f['bcfd_under_construction']:.2f} bcf a day more is being built.")

    # ---------------- q1072
    T = "msha_coal_mines"
    d = S(read(T, usecols=["geo", "x_mine_status", "x_primary_sic", "x_employees", "x_mine_type"]), ["geo", "x_mine_status", "x_primary_sic", "x_mine_type"])
    d = d[d.x_primary_sic.str.contains("Coal", regex=False)].copy(); d["e"] = num(d.x_employees).fillna(0.0)
    a = d[d.x_mine_status.isin(["Active", "New Mine"])].copy(); a["s"] = a.geo.str.split("-").str[-1]
    n_ = a.groupby("s").size(); em = a.groupby("s").e.sum()
    rows = []
    f = answer("q1072", "How many coal mines are active in the Mine Safety and Health Administration's list of October 2026, and which state has the most?", "", [], rows, [T],
               "MSHA's mines list: mines whose primary industry is coal, active being MSHA's Active and New Mine, by the mine's state; the employees as MSHA gives them. "
               "The list holds preparation plants (Facility) beside mines: the mines alone (Underground and Surface) are counted apart.")
    set_("q1072", f, "active", int(len(a))); set_("q1072", f, "employees_active", float(a.e.sum()))
    k_ = d.x_mine_status.value_counts()
    for k in sorted(k_.index):
        set_("q1072", f, f"status_{k}", int(k_[k]))
    o = sorted(n_.index, key=lambda s: (-n_[s], s))
    for i, s in enumerate(o[:4]):
        set_("q1072", f, f"top{i + 1}", s); set_("q1072", f, f"top{i + 1}_mines", int(n_[s])); set_("q1072", f, f"top{i + 1}_employees", float(em[s]))
        rows.append(row(T, f"msha:{s}", "active coal mines", "2026-10-23T00:00:00Z", n_[s], "active coal mines", s))
    e_ = max(em.index, key=lambda s: (em[s], s)); set_("q1072", f, "most_employees", e_); set_("q1072", f, "most_employees_n", float(em[e_]))
    mt = a.x_mine_type.astype(str).value_counts()
    for k in sorted(mt.index):
        set_("q1072", f, f"active_type_{k}", int(mt[k]))
    mn = a[a.x_mine_type.isin(["Underground", "Surface"])].groupby("s").size()
    set_("q1072", f, "mines_active", int(mn.sum()))
    o = sorted(mn.index, key=lambda s: (-mn[s], s))
    for i, s in enumerate(o[:3]):
        set_("q1072", f, f"mines_top{i + 1}", s); set_("q1072", f, f"mines_top{i + 1}_n", int(mn[s]))
        rows.append(row(T, f"msha:{s}", "active coal mines, underground and surface", "2026-10-23T00:00:00Z", mn[s], "active mines, preparation plants left out", s))
    A["q1072"]["sentence"] = (f"MSHA lists {f['mines_active']} active coal mines in October 2026 (and {f['active_type_Facility']} preparation plants), {f['mines_top1_n']} of them in West Virginia, "
                              f"the most of any state; its mines and plants have {f['top1_employees']:,.0f} of the {f['employees_active']:,.0f} employees.")

    # ================= BD3
    # ---------------- q1073
    T = "wb_commodity_prices_monthly"
    d = read(T, usecols=["entity", "ts_utc", "value"]); d = d[d.value.notna()].copy()
    d["k"] = d.entity.str.split(":").str[1]; d["m"] = d.ts_utc.str[:7]
    d = d[d.k.isin(["natural_gas_us", "natural_gas_europe", "liquefied_natural_gas_japan"])]
    v = d.drop_duplicates(["k", "m"], keep="last").set_index(["k", "m"]).value.astype(float)
    rows = []
    f = answer("q1073", "In September 2026, how many times America's price did natural gas cost in Europe and in Japan, against September 2025?", "", [], rows, [T],
               "The World Bank's monthly commodity prices (USD/MMBtu): natural gas in the US (Henry Hub) and Europe (TTF), and liquefied natural gas in Japan.")
    set_("q1073", f, "last_month", d[d.k == "natural_gas_us"].m.max())
    for k in sorted(d.k.unique()):
        for mo in ("2025-09", "2026-09"):
            set_("q1073", f, f"{k}_{mo}", float(v[(k, mo)])); rows.append(row(T, f"wb_pink:{k}", "price", f"{mo}-01T00:00:00Z", v[(k, mo)], "USD/MMBtu", f"{k} {mo}"))
    for mo in ("2025-09", "2026-09"):
        set_("q1073", f, f"europe_x_us_{mo}", float(v[("natural_gas_europe", mo)] / v[("natural_gas_us", mo)]))
        set_("q1073", f, f"japan_x_us_{mo}", float(v[("liquefied_natural_gas_japan", mo)] / v[("natural_gas_us", mo)]))
    us = v.loc["natural_gas_us"]; eu = v.loc["natural_gas_europe"]
    r_ = {mo: float(eu[mo] / us[mo]) for mo in us.index if mo in eu.index and mo >= "2000"}
    mx = max(r_, key=lambda k: (r_[k], k)); set_("q1073", f, "europe_x_us_max_month", mx); set_("q1073", f, "europe_x_us_max", r_[mx])
    A["q1073"]["sentence"] = (f"In September 2026 natural gas cost {f['europe_x_us_2026-09']:.1f} times as much in Europe as in America, USD {f['natural_gas_europe_2026-09']:.2f} "
                              f"against {f['natural_gas_us_2026-09']:.2f} per MMBtu, up from {f['europe_x_us_2025-09']:.1f} times a year before; LNG in Japan cost {f['japan_x_us_2026-09']:.1f} times as much.")

    # ---------------- q1074
    T = "eia_lng_exports_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.variable == "export_volume") & d.value.notna() & d.entity.str.contains("_ENG_", regex=False)].copy()
    d["k"] = d.entity.str.split("_ENG_").str[1].str.split("-").str[0]; d["m"] = d.ts_utc.str[:7]; d["y"] = d.m.str[:4]
    rows = []
    f = answer("q1074", "To which country did America ship the most liquefied natural gas from January to September 2026, against the same months of 2025?", "", [], rows, [T],
               "Refused as asked: EIA's LNG exports held are by terminal (port of exit), not by country of destination. Each terminal's exports (MMcf) from January to "
               "September of 2025 and 2026 are given.")
    set_("q1074", f, "refused", "eia_lng_exports_monthly holds the export by terminal (port of exit), not by country of destination")
    ks = sorted(d.k.unique()); tt = {}
    for k in ks:
        for y in YRS:
            sv = float(d[(d.k == k) & (d.y == y) & (d.m.str[5:7] <= "09")].value.sum())
            set_("q1074", f, f"{k}_mmcf_{y}", sv); tt[y] = tt.get(y, 0.0) + sv
            rows.append(row(T, f"eia:{k}", "export_volume, sum", f"{y}-01-01T00:00:00Z", sv, "January to September (MMcf)", f"{k} {y}"))
    for y in YRS:
        set_("q1074", f, f"total_mmcf_{y}", tt[y])
    set_("q1074", f, "total_change_pct", pc(tt["2026"], tt["2025"]))
    o = sorted(ks, key=lambda k: (-f[f"{k}_mmcf_2026"], k))
    for i, k in enumerate(o[:3]):
        set_("q1074", f, f"top{i + 1}", k); set_("q1074", f, f"top{i + 1}_share_pct_2026", 100 * f[f"{k}_mmcf_2026"] / tt["2026"])
    set_("q1074", f, "terminals", len(ks)); set_("q1074", f, "last_month", d.m.max())
    A["q1074"]["sentence"] = (f"Refused as asked: the table holds no destinations. America's LNG exports from January to September 2026 were {f['total_change_pct']:.1f}% above 2025's; "
                              f"Sabine Pass shipped the most, {f['top1_share_pct_2026']:.1f}%, and Plaquemines nearly doubled.")
    A["q1074"]["refused"] = True

    # ---------------- q1075
    T = "eurostat_crude_imports_by_field_monthly"
    d = read(T, usecols=["variable", "ts_utc", "value", "node", "x_crudeoil"]); d = d[(d.variable == "volume") & d.value.notna()].copy()
    d["c"] = d.x_crudeoil.astype(str)
    d = d[(d.c.str.startswith("US_") & (d.c != "US_NA_OTH")) | (d.c == "TOTAL")].copy(); d["m"] = d.ts_utc.str[:7]; d["y"] = d.m.str[:4]
    last = d[d.c == "TOTAL"].m.max(); mm = int(last[5:7])
    d = d[d.y.isin(YRS) & (d.m.str[5:7].astype(int) <= mm)]
    rows = []
    f = answer("q1075", "How much crude oil did the European Union take from American oil fields from January to September 2026, against the same months of 2025?", "", [], rows, [T],
               "Eurostat's EU imports of crude oil by stream (thousand barrels): the American streams summed (US codes, North America - Other left out), against the EU total; "
               "the total is held to August 2026, so January to August.")
    set_("q1075", f, "last_month", last)
    us_ = d[d.c != "TOTAL"]; s = us_.groupby("y").value.sum(); t = d[d.c == "TOTAL"].groupby("y").value.sum()
    for y in YRS:
        set_("q1075", f, f"us_kbbl_{y}", float(s[y])); set_("q1075", f, f"total_kbbl_{y}", float(t[y])); set_("q1075", f, f"us_share_pct_{y}", float(100 * s[y] / t[y]))
        rows.append(row(T, "eurostat_crude_field:EU:US", "volume, sum of US streams", f"{y}-01-01T00:00:00Z", s[y], "January to August (kbbl)", y))
        rows.append(row(T, "eurostat_crude_field:EU:TOTAL", "volume", f"{y}-01-01T00:00:00Z", t[y], "EU total, January to August (kbbl)", y))
    set_("q1075", f, "us_change_pct", pc(s["2026"], s["2025"]))
    cs = us_.groupby(["c", "y"]).value.sum(); nm = us_.drop_duplicates("c", keep="last").set_index("c").node
    allc = sorted(set(cs.index.get_level_values(0)))
    g26 = lambda c, y: float(cs.get((c, y), 0.0))
    o = sorted(allc, key=lambda c: (-g26(c, "2026"), c))
    for i, c in enumerate(o[:3]):
        set_("q1075", f, f"top{i + 1}", c); set_("q1075", f, f"top{i + 1}_name", nm[c]); set_("q1075", f, f"top{i + 1}_kbbl_2026", g26(c, "2026")); set_("q1075", f, f"top{i + 1}_kbbl_2025", g26(c, "2025"))
    A["q1075"]["sentence"] = (f"The European Union took {f['us_kbbl_2026'] / 1e3:.0f} million barrels of crude from American fields from January to August 2026, {f['us_change_pct']:.1f}% more than in 2025, "
                              f"{f['us_share_pct_2026']:.1f}% of its imports; two thirds of it was West Texas Intermediate.")

    # ---------------- q1076
    T = "usgs_comcat_earthquakes_south_central"
    d = S(read(T, usecols=["event_date", "x_magnitude", "x_place", "x_place_state"]), ["event_date", "x_place", "x_place_state"])
    d = d[d.x_place_state.isin(["Texas", "Oklahoma"]) & (d.event_date.str[5:10] <= "10-21")].copy(); d["mg"] = num(d.x_magnitude); d["y"] = d.event_date.str[:4]
    rows = []
    f = answer("q1076", "What was the strongest earthquake in the oil fields of Texas and Oklahoma from 1 January to 21 October 2026, against each year's strongest since 2010?", "", [], rows, [T],
               "USGS ComCat earthquakes of magnitude 2.5 and up whose place names Texas or Oklahoma, 1 January to 21 October of each year (UTC); a tie goes to the earlier quake.")
    mx = {}
    for y in sorted(d.y.unique()):
        z = d[d.y == y].sort_values(["mg", "event_date"], ascending=[False, True]).iloc[0]
        mx[y] = (float(z.mg), z.event_date, z.x_place, z.x_place_state)
        n3 = int((d[d.y == y].mg >= 3).sum())
        set_("q1076", f, f"max_mag_{y}", mx[y][0]); set_("q1076", f, f"max_date_{y}", mx[y][1]); set_("q1076", f, f"count_{y}", int((d.y == y).sum())); set_("q1076", f, f"count_m3_{y}", n3)
        rows.append(row(T, "usgs_comcat", "x_magnitude, max", mx[y][1], mx[y][0], "the strongest, 1 January to 21 October", y))
    set_("q1076", f, "max_place_2026", mx["2026"][2]); set_("q1076", f, "max_state_2026", mx["2026"][3])
    v = {y: mx[y][0] for y in mx}
    set_("q1076", f, "years", len(v)); set_("q1076", f, "strongest_year", rank(v, "2026")[1]); set_("q1076", f, "rank_2026", rank(v, "2026")[0])
    n3d = {y: f[f"count_m3_{y}"] for y in mx if f[f"count_m3_{y}"] > 0}
    set_("q1076", f, "count_m3_max_year", rank(n3d, "2026")[1]); set_("q1076", f, "count_m3_rank_2026", rank(n3d, "2026")[0])
    A["q1076"]["sentence"] = (f"The strongest earthquake in Texas and Oklahoma from 1 January to 21 October 2026 was of magnitude {f['max_mag_2026']:.1f}, {f['max_place_2026']}, on {f['max_date_2026'][:10]}; "
                              f"as strong as 2025's strongest, and the {f['rank_2026']}th of {f['years']} years (the strongest in {f['strongest_year']}, magnitude {f['max_mag_' + f['strongest_year']]:.1f}).")

    # ================= BD4
    # ---------------- q1077
    T = "statcan_electricity_trade_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.entity == "statcan_trade:ca") & (d.variable == "deliveries_us") & d.value.notna()].copy(); d["m"] = d.ts_utc.str[:7]
    v = d.drop_duplicates("m", keep="last").set_index("m").value.astype(float)
    last = v.index.max(); s = ym9(v, int(last[5:7]))
    rows = []
    f = answer("q1077", "How much electricity did Canada sell to the US from January to July 2026, against the same months of each year held?", "", [], rows, [T],
               "Statistics Canada's electricity supply and disposition (table 25-10-0016): Canada's deliveries to the US (MWh), January to July of each year held.")
    set_("q1077", f, "last_month", last)
    years_("q1077", f, s, "mwh")
    for y in sorted(s):
        rows.append(row(T, "statcan_trade:ca", "deliveries_us, sum", f"{y}-01-01T00:00:00Z", s[y], "January to July (MWh)", y))
    set_("q1077", f, "rank_2026", rank(s, "2026")[0]); set_("q1077", f, "max_year", rank(s, "2026")[1]); set_("q1077", f, "min_year", rank(s, "2026", high=False)[1])
    set_("q1077", f, "change_pct", pc(s["2026"], s["2025"])); set_("q1077", f, "vs_max_pct", pc(s["2026"], s[f["max_year"]]))
    A["q1077"]["sentence"] = (f"Canada sold the US {f['mwh_2026'] / 1e6:.1f} TWh from January to July 2026, {f['change_pct']:.1f}% more than in 2025, "
                              f"yet {abs(f['vs_max_pct']):.1f}% below {f['max_year']}, the most of the {f['years']} years held ({f['min_year']} was the least).")

    # ---------------- q1078
    T = "statcan_petroleum_products_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_product"])
    d = d[d.entity.str.startswith("statcan_pp:ca:") & (d.variable == "products_supplied") & d.value.notna() & d.x_product.isin(["Distillate fuel oil", "Finished motor gasoline"])].copy()
    d["m"] = d.ts_utc.str[:7]
    rows = []
    f = answer("q1078", "How much diesel did Canadians buy from January to July 2026, against the same months of 2019?", "", [], rows, [T],
               "Statistics Canada's supply and disposition of refined petroleum products (25-10-0081): products supplied (m3) in Canada, January to July. Diesel is held "
               "only within distillate fuel oil (diesel and light heating oil together); motor gasoline is given beside it.")
    last = d[d.x_product == "Distillate fuel oil"].m.max(); mm = int(last[5:7]); set_("q1078", f, "last_month", last)
    for p_, key in (("Distillate fuel oil", "distillate"), ("Finished motor gasoline", "gasoline")):
        v = d[d.x_product == p_].drop_duplicates("m", keep="last").set_index("m").value.astype(float)
        s = ym9(v, mm)
        for y in sorted(s):
            set_("q1078", f, f"{key}_m3_{y}", s[y]); rows.append(row(T, f"statcan_pp:ca:{key}", "products_supplied, sum", f"{y}-01-01T00:00:00Z", s[y], f"{key}, January to July (m3)", y))
        set_("q1078", f, f"{key}_vs_2019_pct", pc(s["2026"], s["2019"])); set_("q1078", f, f"{key}_change_pct", pc(s["2026"], s["2025"]))
        set_("q1078", f, f"{key}_rank_2026", rank(s, "2026")[0]); set_("q1078", f, f"{key}_max_year", rank(s, "2026")[1])
    A["q1078"]["sentence"] = (f"Canadians took {f['distillate_m3_2026'] / 1e6:.2f} million m3 of distillate fuel (diesel and heating oil) from January to July 2026, the most of any year "
                              f"from 2019, {f['distillate_vs_2019_pct']:.1f}% above 2019; gasoline was just level with 2019.")

    # ---------------- q1079
    T = "statee_estonia_electricity_monthly"
    d = read(T, usecols=["variable", "ts_utc", "value"]); d = d[d.value.notna()].copy(); d["m"] = d.ts_utc.str[:7]
    v = d.drop_duplicates(["variable", "m"], keep="last").set_index(["variable", "m"]).value.astype(float)
    last = d[d.variable == "total_electricity_production"].m.max(); mm = int(last[5:7])
    s = {k: ym9(v.loc[k], mm) for k in sorted(d.variable.unique())}
    rows = []
    f = answer("q1079", "How much of Estonia's electricity came from oil shale from January to August 2026, against the same months of each year held?", "", [], rows, [T],
               "Refused as asked: Statistics Estonia's monthly table held gives total production, hydro, wind, the sun, imports and exports, not oil shale. Production other "
               "than hydro, wind and the sun (oil shale, with gas, biomass and waste) is given for January to August of each year held, with imports, exports and use.")
    set_("q1079", f, "refused", "statee_estonia_electricity_monthly holds total production, hydro, wind, the sun, imports and exports, not oil shale")
    set_("q1079", f, "last_month", last)
    P_ = s["total_electricity_production"]; oth = {}
    for y in sorted(P_):
        ren = sum(s[k].get(y, 0.0) for k in ("electricity_production_from_hydro_energy", "electricity_production_from_wind_energy", "electricity_production_from_solar_energy"))
        oth[y] = P_[y] - ren
        set_("q1079", f, f"production_mwh_{y}", P_[y]); set_("q1079", f, f"other_mwh_{y}", oth[y]); set_("q1079", f, f"other_share_pct_{y}", 100 * oth[y] / P_[y])
        im = s["imports_of_electricity"][y]; ex = s["exports_of_electricity"][y]
        set_("q1079", f, f"imports_mwh_{y}", im); set_("q1079", f, f"exports_mwh_{y}", ex); set_("q1079", f, f"use_mwh_{y}", P_[y] + im - ex)
        rows.append(row(T, "statee:ee", "production other than hydro, wind and the sun", f"{y}-01-01T00:00:00Z", oth[y], "January to August (MWh)", y))
    set_("q1079", f, "first_year", min(P_)); set_("q1079", f, "years", len(P_))
    set_("q1079", f, "other_rank_low_2026", rank(oth, "2026", high=False)[0]); set_("q1079", f, "other_min_year", rank(oth, "2026", high=False)[1]); set_("q1079", f, "other_max_year", rank(oth, "2026")[1])
    A["q1079"]["sentence"] = (f"Refused as asked: the table holds no oil shale. Estonia's power other than hydro, wind and the sun, mostly oil shale, made {f['other_mwh_2026'] / 1e6:.2f} TWh "
                              f"from January to August 2026, the least of the {f['years']} years held and {f['other_share_pct_2026']:.1f}% of its production; it imported more than it exported.")
    A["q1079"]["refused"] = True

    # ---------------- q1080
    T = "cso_ireland_electricity_monthly"
    d = read(T, usecols=["variable", "ts_utc", "value"]); d = d[(d.variable == "net_electricity_output") & d.value.notna()].copy(); d["m"] = d.ts_utc.str[:7]
    v = d.drop_duplicates("m", keep="last").set_index("m").value.astype(float)
    last = v.index.max(); s = ym9(v, int(last[5:7]))
    rows = []
    f = answer("q1080", "Did Ireland use more electricity from January to August 2026 than in the same months of any year held?", "", [], rows, [T],
               "Answered in part: the CSO's monthly table held gives net electricity output (MWh), not use. Net output from January to August of each year held (from 2007, "
               "when net output begins in the table).")
    set_("q1080", f, "last_month", last)
    years_("q1080", f, s, "net_output_mwh")
    for y in sorted(s):
        rows.append(row(T, "cso:ie", "net_electricity_output, sum", f"{y}-01-01T00:00:00Z", s[y], "January to August (MWh)", y))
    set_("q1080", f, "rank_2026", rank(s, "2026")[0]); set_("q1080", f, "max_year", rank(s, "2026")[1]); set_("q1080", f, "change_pct", pc(s["2026"], s["2025"]))
    set_("q1080", f, "vs_max_pct", pc(s["2026"], s[f["max_year"]]))
    assert f["rank_2026"] == 3
    A["q1080"]["sentence"] = (f"Answered in part (the table holds output, not use): Ireland's power stations put out {f['net_output_mwh_2026'] / 1e6:.2f} TWh from January to August 2026, "
                              f"{f['change_pct']:.1f}% more than in 2025, the {f['rank_2026']}rd most of {f['years']} years; {f['max_year']} was the most.")

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bd.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBD.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
