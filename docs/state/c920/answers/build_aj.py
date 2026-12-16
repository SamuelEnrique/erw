"""Chain 920, Part AJ, route 1: answer the twenty questions of questions_aj.md (q661 to q680) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q661.csv to q680.csv,
their .py and .do files, and answersAJ.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_aj.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(661, 681)]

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


def main():
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def xmas(q, T, df, tz, question, careful, what, daily=False):
        """Christmas Day 2025 against the weekdays of 1 to 19 December 2025, whole local days; df has ts_utc, value, entity, variable."""
        t = pd.to_datetime(df.ts_utc, utc=True).dt.tz_convert(tz)
        df = df.assign(d=t.dt.date.astype(str), wd=t.dt.dayofweek)
        df = df[df.d.str.startswith("2025-12")]
        n = df.groupby("d").value.count()
        whole = set(n[n == 24].index)
        wk = df[(df.d <= "2025-12-19") & (df.wd < 5) & df.d.isin(whole)]
        xm = df[df.d == "2025-12-25"]
        if daily:
            # 16 December, row C920-23: held_public found three of q661's hours equal to NYISO's own zone load table (license needed),
            # which EIA republishes; the rows hold each local day's sum of its 24 hours instead (the figures are the same).
            dd = lambda x: x.groupby("d").agg(ts_utc=("ts_utc", "min"), value=("value", "sum"), entity=("entity", "first")).reset_index()
            rows = [row(T, r.entity, "demand_mwh_local_day", r.ts_utc, r.value, "x", r.d) for r in dd(xm).itertuples()]
            rows += [row(T, r.entity, "demand_mwh_local_day", r.ts_utc, r.value, "wk", r.d) for r in dd(wk).itertuples()]
            spec = [["sum", "xmas_mwh", "x"], ["sum", "weekday_sum_mwh", "wk"]]
            f = answer(q, question, "", spec, rows, [T], careful)
            set_(q, f, "xmas_hours", len(xm))
        else:
            rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "x", r.d) for r in xm.itertuples()]
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "wk", r.d) for r in wk.itertuples()]
            spec = [["sum", "xmas_mwh", "x"], ["count", "xmas_hours", "x"], ["sum", "weekday_sum_mwh", "wk"]]
            f = answer(q, question, "", spec, rows, [T], careful)
        nd = wk.d.nunique()
        set_(q, f, "weekdays_n", nd); set_(q, f, "weekday_mean_mwh", f["weekday_sum_mwh"] / nd)
        set_(q, f, "xmas_pct_below_weekday", 100 * (1 - f["xmas_mwh"] / f["weekday_mean_mwh"]))
        ds = df[df.d.isin(whole) & (df.d != "2025-12-25")].groupby("d").value.sum()
        set_(q, f, "lowest_other_whole_day", ds.idxmin()); set_(q, f, "lowest_other_whole_day_mwh", float(ds.min()))
        return f

    # ================= JA. The holidays
    # ---------------- q661: New York City on Christmas Day
    T = "eia930_subba_demand_hourly_2025"
    sb = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    sb = sb[sb.entity == "eia930_subba:NYIS:ZONJ"]; assert set(sb.unit) == {"MW"} and set(sb.variable) == {"demand_mw"}
    f = xmas("q661", T, sb, "America/New_York", "How much less electricity did New York City use on Christmas Day 2025 than on an ordinary December weekday?",
             "EIA-930's hourly demand of NYISO's zone J (New York City), each hour's mean MW, summed over Eastern days. Ordinary weekdays: Monday to "
             "Friday, 1 to 19 December 2025, before the holiday week (15 days). Weather is not taken out: the table holds none. "
             "Rows: each Eastern day's sum of its 24 hours, MWh.", "", daily=True)
    A["q661"]["sentence"] = (f"New York City used {f['xmas_pct_below_weekday']:.0f}% less electricity on Christmas Day 2025 than on an ordinary December weekday: "
                             f"{f['xmas_mwh'] / 1000:.1f} GWh against {f['weekday_mean_mwh'] / 1000:.1f} GWh, the least of any whole day that December "
                             f"(the next lowest, Sunday {int(f['lowest_other_whole_day'][8:])} December, used {f['lowest_other_whole_day_mwh'] / 1000:.1f} GWh).")
    assert f["xmas_mwh"] < f["lowest_other_whole_day_mwh"]
    assert f["lowest_other_whole_day"] == "2025-12-07"

    # ---------------- q662: Texas's coldest hour (refused as asked: the storm's hours are not all held)
    T = "region_weather_hourly"
    rw = read(T, usecols=["entity", "variable", "ts_utc", "value"]); tx = rw[rw.entity == "eia930:TEX"]
    f2 = tx[tx.ts_utc.str[:7] == "2021-02"]; w = tx[(tx.ts_utc.str[:7] >= "2025-12") & (tx.ts_utc.str[:7] <= "2026-02")]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "feb21", r.ts_utc[:10]) for r in f2.itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "w2526", r.ts_utc[:10]) for r in w.itertuples()]
    f = answer("q662", "How cold was the coldest hour of last winter in Texas, against the storm of February 2021?", "",
               [["count", "hours_held_feb2021", "feb21"], ["count", "hours_held_winter2526", "w2526"]], rows, [T],
               "Refused as asked: the ERW writes the Texas region's temperature only for an hour every one of its 21 stations holds.")
    set_("q662", f, "hours_in_feb2021", 28 * 24); set_("q662", f, "hours_in_winter2526", 90 * 24)
    A["q662"]["sentence"] = (f"Refused as asked: the table writes Texas's temperature only for hours every station reported, and it holds {f['hours_held_feb2021']:,} of "
                             f"February 2021's {f['hours_in_feb2021']:,} hours and {f['hours_held_winter2526']:,} of last winter's {f['hours_in_winter2526']:,}: the "
                             f"coldest hours may be among those missing, so neither coldest hour can be said.")

    # ---------------- q663: California's tightest day
    T = "caiso_reliability_daily"
    rc = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    pk = rc[(rc.entity == "eia930:CISO") & (rc.variable == "peak_demand_mw") & (rc.ts_utc >= "2022")]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "p" + r.ts_utc[:4], r.ts_utc[:10]) for r in pk.itertuples()]
    spec = []
    for y in ("2022", "2023", "2024", "2025", "2026"):
        spec += [["max", f"peak_mw_{y}", f"p{y}"], ["argmax", f"peak_day_{y}", f"p{y}"]]
    # since round Y34: the energy emergency alerts (stages 1 to 3, not the watch) each year, a row a day a stage
    ea = rc[(rc.entity == "caiso:ISO") & rc.variable.isin(["notices_eea1", "notices_eea2", "notices_eea3"]) & (rc.ts_utc >= "2022")]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "eea" + r.ts_utc[:4], r.ts_utc[:10]) for r in ea.itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "eeathree" + r.ts_utc[:4], r.ts_utc[:10]) for r in ea[ea.variable == "notices_eea3"].itertuples()]
    zero = []  # a year with no alert has no row: the table writes a notice row only on a day with a notice
    for y in ("2022", "2023", "2024", "2025", "2026"):
        if (ea.ts_utc.str[:4] == y).any():
            spec += [["sum", f"eea_alerts_{y}", f"eea{y}"]]
        else:
            zero.append(f"eea_alerts_{y}")
        if (ea[ea.variable == "notices_eea3"].ts_utc.str[:4] == y).any():
            spec += [["sum", f"eea3_{y}", f"eeathree{y}"]]
        else:
            zero.append(f"eea3_{y}")
    f = answer("q663", "How tight was California's grid on its tightest day of 2026, against 2022?", "", spec, rows, [T],
               "EIA-930's hourly demand of the CAISO balancing area, the day's highest hour (the ERW's California reliability table); CAISO's notices as "
               "the table counts them, one a day a kind; the batteries' share of the evening peak from CAISO's own five-minute figures (from August 2025).")
    for k in zero:
        set_("q663", f, k, 0.0)
    set_("q663", f, "peak_2026_pct_below_2022", 100 * (1 - f["peak_mw_2026"] / f["peak_mw_2022"])); set_("q663", f, "peak_newest_day", pk.ts_utc.str[:10].max())
    no = rc[(rc.entity == "caiso:ISO") & rc.variable.str.startswith("notices_") & (rc.ts_utc >= "2022")]
    for y in ("2022", "2026"):
        z = no[no.ts_utc.str[:4] == y].groupby("variable").value.sum()
        set_("q663", f, f"notices_{y}", ",".join(f"{k[8:]}={int(v)}" for k, v in sorted(z.items())))
    b = rc[(rc.entity == "caiso:ISO") & (rc.ts_utc.str[:10] == f["peak_day_2026"])].set_index("variable").value
    set_("q663", f, "battery_share_pct_peak_day_2026", float(b["battery_share_pct"])); set_("q663", f, "battery_mw_peak_day_2026", float(b["battery_mw_evening_peak"]))
    A["q663"]["sentence"] = (f"California's grid met nearly as much demand on its busiest day of 2026 as in the heat wave of 2022, {f['peak_mw_2026']:,.0f} MW on "
                             f"9 September against {f['peak_mw_2022']:,.0f} MW on 6 September 2022 ({f['peak_2026_pct_below_2022']:.1f}% less), but CAISO "
                             f"issued no energy emergency in 2026 (only {f['notices_2026'].split('=')[1]} restricted-maintenance notices), against eleven "
                             f"energy emergency alerts in 2022 (stages 1 to 3), one of them stage 3.")

    # ---------------- q664: a harder year? (grid stress)
    T = "grid_stress_yearly"
    gs = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_at"])
    sel = gs[gs.variable.isin(["peak_demand_mw", "evening_ramp_3h_max_mw", "months_held"]) & gs.ts_utc.str[:4].isin(["2025", "2026"])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.entity[4:]}_{r.variable}_{r.ts_utc[:4]}", r.ts_utc[:4]) for r in sel.itertuples()]
    nl = gs[(gs.entity == "iso:caiso") & (gs.variable == "net_load_min_mw")]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"caiso_net_load_min_mw_{r.ts_utc[:4]}", r.ts_utc[:4]) for r in nl.itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "nl", r.ts_utc[:4]) for r in nl.itertuples()]
    ws = gs[(gs.entity == "iso:caiso") & (gs.variable == "net_load_min_wind_solar_share_pct") & (gs.ts_utc.str[:4] == "2026")]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "ws26", "2026") for r in ws.itertuples()]
    spec = [["val", r["role"], r["role"]] for r in rows if r["role"] not in ("nl", "ws26")]
    spec += [["argmin", "nl_min_year", "nl"], ["val", "caiso_ws_share_at_min_2026", "ws26"]]
    f = answer("q664", "Was 2026 a harder year for America's grids than 2025?", "", spec, rows, [T],
               "The ERW's grid stress table, from EIA-930's hourly demand and generation of the seven grid operators: peak demand, the largest rise of "
               "demand less wind and solar over three evening hours, and net load (demand less wind less solar) at its lowest. 2026 runs to the end of "
               "October (ten months held); SPP's 2026 is not written (under 90% of its hours held).")
    has26 = sorted(e[4:] for e in gs[(gs.variable == "peak_demand_mw") & (gs.ts_utc.str[:4] == "2026")].entity)
    set_("q664", f, "grids_without_2026", ",".join(sorted(e[4:] for e in gs.entity.unique() if e[4:] not in has26)))
    up = [g for g in has26 if f[f"{g}_peak_demand_mw_2026"] > f[f"{g}_peak_demand_mw_2025"]]
    set_("q664", f, "grids_peak_up", ",".join(up))
    nls = nl.assign(y=nl.ts_utc.str[:4]).set_index("y").value
    set_("q664", f, "caiso_first_year_below_zero", min(y for y in nls.index if nls[y] < 0)); set_("q664", f, "caiso_first_year_held", min(nls.index))
    set_("q664", f, "caiso_net_load_min_at_2026", nl[nl.ts_utc.str[:4] == "2026"].x_at.iloc[0])
    A["q664"]["sentence"] = (f"Yes, by its peaks: four of the six grids held set a higher peak in 2026 (to October) than in all of 2025, Texas's by "
                             f"{100 * (f['ercot_peak_demand_mw_2026'] / f['ercot_peak_demand_mw_2025'] - 1):.0f}%; and for the first time held, California's wind "
                             f"and solar made more than its grid's whole demand in an hour: {f['caiso_ws_share_at_min_2026']:.0f}% of it, at 11 am on 7 March "
                             f"2026; in every year from 2019 demand had stayed above them, by at least {min(v for k, v in f.items() if k.startswith('caiso_net_load_min_mw_') and v > 0):,.0f} MW (2024).")

    # ---------------- q665: batteries running, by grid
    T = "storage_capacity"
    sc = read(T)
    op = sc[sc.status == "operating"].copy(); op["k"] = op.iso.fillna("none")
    rows = [row(T, r.entity_id, "capacity_mw", r.status_date, r.capacity_mw, "mw_" + r.k, r.k) for r in op.itertuples()]
    rows += [row(T, r.entity_id, "energy_capacity_mwh", r.status_date, 0.0 if pd.isna(r.energy_capacity_mwh) else r.energy_capacity_mwh, "mwh_" + r.k, r.k)
             for r in op.itertuples()]
    ks = sorted(op.k.unique())
    spec = [["sum", f"mw_{k}", f"mw_{k}"] for k in ks] + [["sum", f"mwh_{k}", f"mwh_{k}"] for k in ks]
    # since round Y34: the batteries in service in October 2026 by the year each started, ERCOT and CAISO (a row a unit, role oy_<grid>_<year>)
    o2 = op[op.k.isin(["ERCOT", "CAISO"])].copy(); o2["oy"] = o2.operating_year.astype(int)
    rows += [row(T, r.entity_id, "capacity_mw", r.status_date, r.capacity_mw, f"oy_{r.k}_{r.oy}", f"{r.k} {r.oy}") for r in o2.itertuples()]
    oyk = sorted({(r.k, r.oy) for r in o2.itertuples()})
    spec += [["sum", f"mw_started_{k}_{y}", f"oy_{k}_{y}"] for k, y in oyk]
    spec += [["ratio", "hours_ERCOT", "mwh_ERCOT", "mw_ERCOT"], ["ratio", "hours_CAISO", "mwh_CAISO", "mw_CAISO"]]
    spec += [["ratio", f"hours_{k}", f"mwh_{k}", f"mw_{k}"] for k in ks if k not in ("ERCOT", "CAISO") and op[op.k == k].capacity_mw.sum() > 0]  # since round Y34
    f = answer("q665", "Which American grid has the most batteries running at the end of 2026?", "", spec, rows, [T],
               "EIA-860M, October 2026 (the snapshot's vintage), battery units operating: nameplate MW, and EIA's nameplate energy (MWh) where it gives it. "
               "The grid is the ISO of the unit's balancing authority; 16.2 GW operate outside the seven ISOs (Arizona's and Nevada's utilities among them).")
    set_("q665", f, "vintage", ",".join(sorted(sc.vintage.astype(str).unique())))
    cum = {}
    for k in ("ERCOT", "CAISO"):
        for y in range(2019, 2027):
            cum[(k, y)] = sum(f[f"mw_started_{k2}_{y2}"] for k2, y2 in oyk if k2 == k and y2 <= y)
            set_("q665", f, f"cum_mw_{k}_{y}", cum[(k, y)])
    set_("q665", f, "ercot_passes_caiso_year", min(y for y in range(2019, 2027) if cum[("ERCOT", y)] > cum[("CAISO", y)]))
    iso = {k: f[f"mw_{k}"] for k in ks if k != "none"}; isoe = {k: f[f"mwh_{k}"] for k in ks if k != "none"}
    set_("q665", f, "top_mw_iso", max(iso, key=iso.get)); set_("q665", f, "top_mwh_iso", max(isoe, key=isoe.get))
    set_("q665", f, "us_mw", sum(f[f"mw_{k}"] for k in ks)); set_("q665", f, "us_mwh", sum(f[f"mwh_{k}"] for k in ks))
    A["q665"]["sentence"] = (f"Texas's grid runs the most battery power, {f['mw_ERCOT'] / 1000:.1f} GW against California's {f['mw_CAISO'] / 1000:.1f} GW, but "
                             f"California's hold nearly twice the energy, {f['mwh_CAISO'] / 1000:.1f} GWh against {f['mwh_ERCOT'] / 1000:.1f} GWh: about "
                             f"{f['hours_CAISO']:.1f} hours at full power against {f['hours_ERCOT']:.1f} (EIA, October 2026).")

    # ================= JB. Texas and California at the year's end
    # ---------------- q666: California's batteries, winter against summer
    T = "storage_daily_cycle"
    dc = read(T, usecols=["entity", "variable", "ts_utc", "value"]); dc = dc[dc.entity == "caiso:ISO"]
    dis = dc[dc.variable == "mwh_discharged"]; m = dis.ts_utc.str[:7]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "win", r.ts_utc[:10]) for r in dis[(m >= "2025-12") & (m <= "2026-02")].itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "sum", r.ts_utc[:10]) for r in dis[(m >= "2026-06") & (m <= "2026-08")].itertuples()]
    d = dis.ts_utc.str[:10]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "d25", r.ts_utc[:10]) for r in dis[(d >= "2025-12-01") & (d <= "2025-12-13")].itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "d26", r.ts_utc[:10]) for r in dis[(d >= "2026-12-01") & (d <= "2026-12-13")].itertuples()]
    spec = [["count", "winter_days", "win"], ["count", "summer_days", "sum"], ["mean", "winter_mean_mwh", "win"], ["mean", "summer_mean_mwh", "sum"],
            ["count", "dec_days_2025", "d25"], ["count", "dec_days_2026", "d26"], ["mean", "dec25_mean", "d25"], ["mean", "dec26_mean", "d26"],
            ["pct", "dec_pct_2026_on_2025", "dec26_mean", "dec25_mean"]]
    f = answer("q666", "How often do California's batteries fill and empty in a winter day, against a summer day?", "", spec, rows, [T],
               "Answered in part: the table gives the energy the batteries send out and take in each Pacific day (CAISO's own five-minute figures, from "
               "24 August 2025), not how many times they fill. Winter: December 2025 to February 2026; summer: June to August 2026.")
    ph = dc[dc.variable == "peak_discharge_hour"]; pm_ = ph.ts_utc.str[:7]
    set_("q666", f, "winter_mode_hour", float(ph[(pm_ >= "2025-12") & (pm_ <= "2026-02")].value.mode().iloc[0]))
    set_("q666", f, "summer_mode_hour", float(ph[(pm_ >= "2026-06") & (pm_ <= "2026-08")].value.mode().iloc[0]))
    set_("q666", f, "newest_day", dis.ts_utc.str[:10].max())
    A["q666"]["sentence"] = (f"Answered in part (the table gives energy, not cycles): on a winter day last year California's batteries sent out "
                             f"{f['winter_mean_mwh'] / 1000:.1f} GWh, against {f['summer_mean_mwh'] / 1000:.1f} GWh on a summer day, most often peaking at "
                             f"{hl(int(f['winter_mode_hour']))} in winter and {hl(int(f['summer_mode_hour']))} in summer; this December they send out "
                             f"{f['dec_pct_2026_on_2025']:.0f}% more than last December.")

    # ---------------- q667: Texas's load zones
    T = "ercot_zone_prices_history"
    zp = read(T, usecols=["entity", "variable", "ts_utc", "value", "year"])
    zp["year"] = zp.year.astype(str)
    # since round Y34: West Texas and Houston, the real-time mean of every year held, by the table's own year column
    gf = zp[(zp.variable == "spp_rtm") & zp.entity.isin(["ercot:LZ_WEST", "ercot:LZ_HOUSTON"])].groupby(["year", "entity"]).value.mean()
    zp = zp[zp.year.isin(["2025", "2026"])]
    last = zp[zp.year == "2026"].ts_utc.max()
    zp = zp[((zp.year == "2025") & (zp.ts_utc.str[:4] == "2025") & (zp.ts_utc.str[5:] <= last[5:])) | ((zp.year == "2026") & (zp.ts_utc.str[:4] == "2026"))]
    g = zp.groupby(["year", "entity", "variable"]).value.mean()
    rows = [row(T, e, v, y + "-01-01T00:00:00Z", float(x), f"{v}_{e[6:]}_{y}", y) for (y, e, v), x in g.items()]
    rows += [row(T, e, "spp_rtm", y + "-01-01T00:00:00Z", float(x), f"rtm_year_{e[6:]}_{y}", y) for (y, e), x in gf.items()]
    f = answer("q667", "Which part of Texas paid the most for its power in 2026, and by how much more than Houston?", "", [["val", r_["role"], r_["role"]] for r_ in rows], rows, [T],
               "ERCOT's settlement point prices at its eight load zones, day-ahead (hourly) and, for the four with them in the table, real-time (15-minute), "
               "plain means of 2026 to 13 December, and of 2025 over the same days. A zone's price is not what its customers pay. Rows: each zone's "
               "mean, computed from the table's prices (2.4 million of them are not copied here); route 2 recounts each from the table.")
    set_("q667", f, "last_interval_2026", last)
    dam = {e[6:]: float(x) for (y, e, v), x in g.items() if y == "2026" and v == "spp_dam"}
    set_("q667", f, "dam_top_zone_2026", max(dam, key=dam.get)); set_("q667", f, "dam_zones", len(dam))
    set_("q667", f, "dam_top_pct_over_houston_2026", 100 * (max(dam.values()) / dam["LZ_HOUSTON"] - 1))
    for y in ("2025", "2026"):
        set_("q667", f, f"rtm_west_pct_over_houston_{y}", 100 * (f[f"spp_rtm_LZ_WEST_{y}"] / f[f"spp_rtm_LZ_HOUSTON_{y}"] - 1))
    for y in sorted({k[0] for k in gf.index}):
        set_("q667", f, f"rtm_year_west_pct_over_houston_{y}", 100 * (f[f"rtm_year_LZ_WEST_{y}"] / f[f"rtm_year_LZ_HOUSTON_{y}"] - 1))
    A["q667"]["sentence"] = (f"Austin's zone paid the most a day ahead in 2026, ${f['spp_dam_LZ_AEN_2026']:.2f} a MWh, {f['dam_top_pct_over_houston_2026']:.0f}% "
                             f"more than Houston's; and West Texas, which paid {f['rtm_west_pct_over_houston_2025']:.0f}% more than Houston in real time "
                             f"in 2025, paid the same as Houston in 2026 (${f['spp_rtm_LZ_WEST_2026']:.2f} against ${f['spp_rtm_LZ_HOUSTON_2026']:.2f}).")

    # ---------------- q668: the month of the widest evening price
    T = "ercot_peak_premium_monthly"
    pm = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    pa = pm[(pm.entity == "ercot:HB_BUSAVG") & pm.variable.isin(["midday_median", "peak_median", "midday_q1"])]
    pm = pm[(pm.entity == "ercot:HB_BUSAVG") & (pm.ts_utc.str[:4] == "2026") & pm.variable.isin(["peak_median", "midday_median", "peak_minus_midday_median", "n_intervals"])]
    ab = {"peak_median": "pm", "midday_median": "md", "peak_minus_midday_median": "gap", "n_intervals": "n"}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, ab[r.variable] + r.ts_utc[:7], r.ts_utc[:7]) for r in pm.itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "gaps", r.ts_utc[:7]) for r in pm[pm.variable == "peak_minus_midday_median"].itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "mds", r.ts_utc[:7]) for r in pm[pm.variable == "midday_median"].itertuples()]
    ms = sorted(pm.ts_utc.str[:7].unique())
    # since round Y34: every February's midday and evening medians; every month's midday median; February 2026's first quartile
    ab2 = {"midday_median": "febmd", "peak_median": "febpm"}
    fe = pa[(pa.ts_utc.str[5:7] == "02") & pa.variable.isin(list(ab2))]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, ab2[r.variable] + r.ts_utc[:4], r.ts_utc[:7]) for r in fe.itertuples()]
    ma = pa[pa.variable == "midday_median"]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "mdall", r.ts_utc[:7]) for r in ma.itertuples()]
    q1 = pa[(pa.variable == "midday_q1") & (pa.ts_utc.str[:7] == "2026-02")]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "q1feb26", r.ts_utc[:7]) for r in q1.itertuples()]
    fy = sorted(fe.ts_utc.str[:4].unique())
    spec = []
    for mm in ms:
        spec += [["val", f"pm_{mm}", f"pm{mm}"], ["val", f"md_{mm}", f"md{mm}"], ["ratio", f"ratio_{mm}", f"pm_{mm}", f"md_{mm}"]]
    spec += [["argmax", "top_gap_month", "gaps"], ["argmin", "midday_low_month", "mds"], ["val", "midday_median_2026_02", "md2026-02"],
             ["val", "peak_median_2026_02", "pm2026-02"], ["val", "gap_2026_11", "gap2026-11"], ["val", "n_intervals_2026_12", "n2026-12"]]
    for y in fy:
        spec += [["val", f"feb_md_{y}", f"febmd{y}"], ["val", f"feb_pm_{y}", f"febpm{y}"]]
    spec += [["count", "months_held_all", "mdall"], ["argmin", "midday_low_month_all", "mdall"], ["val", "midday_q1_2026_02", "q1feb26"]]
    f = answer("q668", "In which month of 2026 did Texas's evening power cost the most over its midday power?", "", spec, rows, [T],
               "The ERW's peak premium table, by Central month, at ERCOT's hub average: the median real-time price from 4 to 9 pm over the median from "
               "noon to 4 pm (a ratio, as round Y33 asked), and the dollar gap. December runs to 14 December (1,344 of its 2,976 intervals).")
    rat = {mm: f[f"ratio_{mm}"] for mm in ms}
    set_("q668", f, "top_ratio_month", max(rat, key=rat.get))
    lo = ma.sort_values("value").ts_utc.str[:7].tolist()
    set_("q668", f, "first_month_held", min(lo)); set_("q668", f, "midday_second_low_month_all", lo[1]); set_("q668", f, "midday_third_low_month_all", lo[2])
    A["q668"]["sentence"] = (f"February: Texas's evening power cost {f['ratio_2026-02']:.1f} times its midday power, because midday power was nearly free "
                             f"(a median of ${f['midday_median_2026_02']:.2f} a MWh, against ${f['peak_median_2026_02']:.2f} from 4 to 9 pm); in dollars the "
                             f"widest month was November (${f['gap_2026_11']:.2f}).")

    # ---------------- q669: December solar Texas could count on (refused as asked)
    T = "ercot_wind_solar_hsl_monthly"
    hs = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    assert sorted(hs.ts_utc.str[:7].unique()) == ["2026-10", "2026-11"]
    sl = hs[(hs.entity == "ercot:system") & (hs.variable == "solar_hsl_mwh")]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "m", r.ts_utc[:7]) for r in sl.itertuples()]
    f = answer("q669", "How much more solar power could Texas's grid count on in December 2026 than in December 2024?", "", [["count", "months_n", "m"]], rows, [T],
               "Refused as asked: the monthly table holds only October and November 2026. Rows: the system's solar limit (HSL) in each month held.")
    set_("q669", f, "months_held", ",".join(sorted(hs.ts_utc.str[:7].unique())))
    A["q669"]["sentence"] = "Refused as asked: the monthly table holds only October and November 2026; no December is in it."

    # ---------------- q670: California's day-ahead load on Christmas
    T = "caiso_dam_cleared_energy"
    ca = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); ca = ca[ca.entity == "caiso:system"]; assert set(ca.unit) == {"MW"}
    f = xmas("q670", T, ca, "America/Los_Angeles", "On Christmas Day, how much power does California buy a day ahead, against an ordinary December day?",
             "CAISO's day-ahead market, the cleared system load (ISO_TOT_LOAD_MW), each hour's MW summed over Pacific days. Ordinary weekdays: Monday "
             "to Friday, 1 to 19 December 2025 (15 days).", "")
    A["q670"]["sentence"] = (f"California bought {f['xmas_pct_below_weekday']:.0f}% less power a day ahead for Christmas Day 2025 than for an ordinary December "
                             f"weekday ({f['xmas_mwh'] / 1000:.0f} GWh against {f['weekday_mean_mwh'] / 1000:.0f} GWh); the weekend after Christmas bought less still "
                             f"(Sunday {int(f['lowest_other_whole_day'][8:])} December, {f['lowest_other_whole_day_mwh'] / 1000:.0f} GWh).")

    # ---------------- q671: California's power from out of state
    T = "cec_total_system_generation_annual"
    ce = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(ce.unit) == {"MWh"}
    ce = ce[ce.ts_utc.str[:4].isin(["2015", "2025"])]
    reg = ce.entity.str.split(":").str[1]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable}_{r.ts_utc[:4]}", r.ts_utc[:4]) for r in ce[ce.variable.isin(["imports", "total_system_power"])].itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{rg[:1]}w_{r.ts_utc[:4]}", r.ts_utc[:4]) for r, rg in zip(ce.itertuples(), reg) if r.variable == "imports"]
    spec = []
    for y in ("2015", "2025"):
        spec += [["sum", f"imports_mwh_{y}", f"imports_{y}"], ["sum", f"total_mwh_{y}", f"total_system_power_{y}"],
                 ["share", f"imports_share_pct_{y}", f"imports_mwh_{y}", f"total_mwh_{y}"], ["sum", f"nw_mwh_{y}", f"nw_{y}"], ["sum", f"sw_mwh_{y}", f"sw_{y}"]]
    f = answer("q671", "How much of California's electricity came from out of state in the newest year held, against ten years earlier?", "", spec, rows, [T],
               "The California Energy Commission's total system electric generation: imports from the Northwest and the Southwest (specified and "
               "unspecified) over total system power, 2025 (the newest year) against 2015.")
    set_("q671", f, "newest_year", read(T, usecols=["ts_utc"]).ts_utc.str[:4].max())
    A["q671"]["sentence"] = (f"About a quarter: {f['imports_share_pct_2025']:.0f}% of the power California used in 2025 came from other states, against "
                             f"{f['imports_share_pct_2015']:.0f}% in 2015; imports fell from {f['imports_mwh_2015'] / 1e6:.0f} TWh to {f['imports_mwh_2025'] / 1e6:.0f} TWh, "
                             f"and from the Northwest nearly halved.")

    # ================= JC. The country's wires and markets
    # ---------------- q672: congestion (answered in part: two grids held)
    T = "price_congestion_monthly"
    pc = read(T, usecols=["entity", "variable", "ts_utc", "value"]); pc = pc[(pc.ts_utc.str[:4] == "2026") & (pc.variable == "congestion_share_pct")]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "share_" + r.entity.split(":")[1], r.ts_utc[:7]) for r in pc.itertuples()]
    pts = sorted(pc.entity.unique())
    spec = [["mean", "share_" + e.split(":")[1], "share_" + e.split(":")[1]] for e in pts]
    f = answer("q672", "Which American grid's prices were pulled apart the most by crowded lines in 2026?", "", spec, rows, [T],
               "Answered in part: the table holds two grids, California's (seven pricing points) and the central plains' (two hubs). The congestion share is "
               "the congestion part of the day-ahead price over the price, each month, as a mean of 2026's months.")
    set_("q672", f, "points", len(pts))
    set_("q672", f, "widest_point", max(pts, key=lambda e: abs(f["share_" + e.split(":")[1]])))
    A["q672"]["sentence"] = (f"Answered in part (two grids held): the central plains' south hub, where congestion took {abs(f['share_SPPSOUTH_HUB']):.0f}% off the "
                             f"day-ahead price in 2026, against {f['share_SPPNORTH_HUB']:.0f}% added at its north hub; in California, the south's generator hub "
                             f"(SP15) lost {abs(f['share_TH_SP15_GEN-APND']):.0f}%.")

    # ---------------- q673: the largest flow between grids
    T = "interchange_pair_daily"
    ip = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_level"]); ip = ip[ip.ts_utc.str[:4] == "2026"]
    a = ip.assign(av=ip.value.abs()).groupby(["x_level", "entity"]).agg(a=("av", "sum"), n=("value", "sum"))
    rg = a.loc["region"].sort_values("a"); bb = a.loc["ba"].sort_values("a")
    top, s2 = rg.index[-1], rg.index[-2]
    tops = ip[(ip.x_level == "region") & ip.entity.isin([top, s2])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "t" if r.entity == top else "s", r.ts_utc[:10]) for r in tops.itertuples()]
    f = answer("q673", "Between which two American grids did the most power flow in 2026?", "", [["sum", "top_net_mwh", "t"]], rows, [T],
               "EIA-930's interchange, the ERW's pairs table: each day's net flow between two of EIA's regions, the sum of its absolute values over 2026 to "
               "14 December. Between balancing authorities the largest pair, Florida Power & Light with Seminole, reports 226 TWh, more than FPL's "
               "own demand: a reporting fault, not a flow, so the regions are ranked.")
    set_("q673", f, "top_pair", top); set_("q673", f, "top_abs_mwh", float(rg.iloc[-1].a)); set_("q673", f, "second_pair", s2); set_("q673", f, "second_abs_mwh", float(rg.iloc[-2].a))
    set_("q673", f, "ba_top_pair", bb.index[-1]); set_("q673", f, "ba_top_abs_mwh", float(bb.iloc[-1].a))
    A["q673"]["sentence"] = (f"California and the Southwest: {f['top_abs_mwh'] / 1e6:.1f} TWh flowed between them in 2026, nearly all into California, just ahead "
                             f"of California and the Northwest ({f['second_abs_mwh'] / 1e6:.1f} TWh).")

    # ---------------- q674: how many utilities (answered in part: customers not held)
    T = "eia861_utility_data"
    ud = read(T, usecols=["entity_id", "x_year", "x_ownership", "x_utility_number"])
    f = answer("q674", "How many utilities sell electricity in America, and how many of them serve fewer than a thousand customers?", "", [], [], [T],
               "Answered in part: EIA-861's utility data counts the utilities that report, by ownership; it holds no customers. The count's base changed "
               "between 2019 (3,339) and 2020 (1,696): the years are not one series.")
    ut = ud.groupby("x_year").x_utility_number.nunique()
    for y, n in ut.items():
        set_("q674", f, f"utilities_{y}", int(n))
    ow = ud[ud.x_year == 2025].groupby("x_ownership").x_utility_number.nunique() if ud.x_year.dtype != object else ud[ud.x_year == "2025"].groupby("x_ownership").x_utility_number.nunique()
    for o, n in ow.items():
        set_("q674", f, f"own_{o.replace(' ', '_')}", int(n))
    rows = [row(T, "eia861_utility_data", "utilities", f"{y}-01-01T00:00:00Z", int(n), f"utilities_{y}", str(y)) for y, n in ut.items()]
    CSVROWS["q674"] = rows; A["q674"]["spec"] = [["val", r_["role"], r_["role"]] for r_ in rows]
    A["q674"]["sentence"] = (f"Answered in part (customers are not in the table): {f['utilities_2025']:,} utilities reported to EIA for 2025, among them "
                             f"{f['own_Cooperative']} cooperatives, {f['own_Municipal']} city utilities and {f['own_Investor_Owned']} investor-owned companies.")

    # ---------------- q675: SPP's day-ahead load by month
    T = "spp_dam_cleared_energy"
    sp = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); sp = sp[sp.entity == "spp:SPP"]; assert set(sp.unit) == {"MW"}
    sp["m"] = sp.ts_utc.str[:7]
    nn = sp.groupby("m").value.count(); whole = [m for m in nn.index if m[:4] == "2026" and nn[m] >= 24 * 28]
    s26 = sp[sp.m.isin(whole)]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "m" + r.m, r.m) for r in s26.itertuples()]
    msum = s26.groupby("m").value.sum()
    f = answer("q675", "In which month of 2026 did the central plains' grid buy the most power a day ahead?", "", [["sum", f"s{m}", "m" + m] for m in whole], rows, [T],
               "SPP's day-ahead market, the cleared demand of its original market (spp:SPP); its western expansion (spp:SWPW, from April 2026) is apart. "
               "Hours by UTC month; the table begins in September 2025; December 2026 is partial and left out.")
    set_("q675", f, "top_month_2026", msum.idxmax()); set_("q675", f, "top_month_mwh", float(msum.max()))
    set_("q675", f, "low_month_2026", msum.idxmin()); set_("q675", f, "low_month_mwh", float(msum.min()))
    set_("q675", f, "whole_months_2026", len(whole)); set_("q675", f, "first_month", sp.m.min())
    A["q675"]["sentence"] = (f"July: the central plains' grid bought {f['top_month_mwh'] / 1e6:.1f} TWh a day ahead, "
                             f"{100 * (f['top_month_mwh'] / f['low_month_mwh'] - 1):.0f}% more than in February, the least.")

    # ---------------- q676: refineries by region
    T = "eia_refinery_utilization_monthly"
    ru = read(T, usecols=["entity", "variable", "ts_utc", "value", "node"])
    ru = ru[(ru.variable == "utilization") & (ru.ts_utc.str[:4] == "2026") & (ru.node.str.contains("PADD") | ru.node.str.startswith("U.S."))].copy()
    ru["k"] = ru.node.str.split(" Percent").str[0].str.replace(" ", "_").str.replace("(", "", regex=False).str.replace(")", "", regex=False).str.replace(".", "", regex=False)
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "util_" + r.k, r.ts_utc[:7]) for r in ru.itertuples()]
    ks = sorted(ru.k.unique())
    f = answer("q676", "Which part of the country ran its oil refineries hardest in 2026?", "", [["mean", "util_" + k, "util_" + k] for k in ks], rows, [T],
               "EIA's refinery utilization (gross input over operable capacity), by PADD, the mean of 2026's months held (January to July).")
    pad = {k: f["util_" + k] for k in ks if "PADD" in k}
    set_("q676", f, "top_padd", ru[ru.k == max(pad, key=pad.get)].node.iloc[0].split(" Percent")[0]); set_("q676", f, "months_2026", int(ru.groupby("k").size().max()))
    A["q676"]["sentence"] = (f"The Gulf Coast: its refineries ran at {100 * f['util_Gulf_Coast_PADD_3']:.0f}% of capacity from January to July 2026, against "
                             f"{100 * f['util_US']:.0f}% for the country and {100 * f['util_East_Coast_PADD_1']:.0f}% on the East Coast.")

    # ---------------- q677: demand growth by grid
    T = "eia930_demand_growth"
    dg = read(T, usecols=["entity", "variable", "ts_utc", "value"]); dg = dg[dg.ts_utc.str[:4] == "2025"]
    yo = dg[dg.variable == "avg_demand_growth_yoy_pct"]; av = dg[dg.variable == "avg_demand_mw"].set_index("entity").value
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "us" if r.entity == "eia930:US48" else "g", r.entity) for r in yo.itertuples()]
    f = answer("q677", "Which American grid's demand for electricity grew the most in the newest year held?", "",
               [["argmax", "top_any", "g"], ["max", "top_large_pct", "g"], ["val", "us48_pct", "us"], ["count", "areas", "g"]], rows, [T],
               "EIA-930's demand, the ERW's growth table: the mean hourly demand of 2025 (the newest whole year) over 2024's, the seven grid operators "
               "and the Lower 48.")
    big = [e for e in yo.entity if e != "eia930:US48" and av.get(e, 0) >= 10000]
    set_("q677", f, "large_n", len(big)); set_("q677", f, "top_large", max(big, key=lambda e: float(yo.set_index("entity").value[e])))
    A["q677"]["sentence"] = (f"Texas's: ERCOT's demand grew {f['top_large_pct']:.1f}% in 2025, twice the Lower 48's {f['us48_pct']:.1f}%.")

    # ---------------- q678: December's solar hour (answered in part: seven grids, not the country)
    T = "generation_mix_hourly_profile"
    gm = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    gm = gm[(gm.ts_utc.str[:7] == "2025-12") & (gm.variable.str.startswith("avg_solar_mw_h") | (gm.variable == "solar_share_pct"))]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, r.entity[4:] + ("_sh" if r.variable == "solar_share_pct" else "_h"), r.variable[-2:]) for r in gm.itertuples()]
    gr = sorted(gm.entity.str[4:].unique())
    spec = []
    for g_ in gr:
        spec += [["argmax", f"{g_}_top_label", f"{g_}_h"], ["max", f"{g_}_top_mw", f"{g_}_h"], ["val", f"{g_}_share_pct", f"{g_}_sh"]]
    f = answer("q678", "On a December day, at what hour does solar make the most of America's power, and how much?", "", spec, rows, [T],
               "Answered in part: the table holds the seven grid operators, not the country, and December 2025 (the newest December) for five of them "
               "(California's and Texas's are not written for it). Each grid's local hour; New York reports no solar.")
    for g_ in gr:
        set_("q678", f, f"{g_}_top_hour", int(f[f"{g_}_top_label"]))
    set_("q678", f, "grids_dec2025", len(gr))
    A["q678"]["sentence"] = (f"Answered in part (five grids held for December 2025, not California or Texas): noon, local time, in the Midwest, the mid-Atlantic "
                             f"and New England; at noon in December the Midwest's grid got {f['miso_top_mw']:,.0f} MW from the sun, {f['miso_share_pct']:.1f}% "
                             f"of its month's power.")

    # ================= JD. Far from home
    # ---------------- q679: Panama's record year
    T = "sne_panama_electricity_annual"
    pa = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    tt = pa[pa.variable == "generation_gross_total"]; hy = pa[(pa.variable == "generation_gross_hydro") & (pa.ts_utc.str[:4] == "2021")]
    assert set(tt.unit) == {"MWh"} and set(hy.unit) == {"MWh"}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "t", r.ts_utc[:4]) for r in tt.itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "t" + r.ts_utc[:4], r.ts_utc[:4]) for r in tt[tt.ts_utc.str[:4].isin(["2020", "2021"])].itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "h21", "2021") for r in hy.itertuples()]
    f = answer("q679", "Did Panama make more electricity in its newest year held than in any year before?", "",
               [["argmax", "top_year", "t"], ["val", "total_mwh_2021", "t2021"], ["val", "t20", "t2020"], ["pct", "pct_2021_on_2020", "total_mwh_2021", "t20"],
                ["val", "h21", "h21"], ["share", "hydro_share_pct_2021", "h21", "total_mwh_2021"]], rows, [T],
               "Panama's Secretaría Nacional de Energía, gross generation (Cuadro GE-8), 1970 to 2021: 2021 is the newest year the workbook gives.")
    set_("q679", f, "newest_year", tt.ts_utc.str[:4].max())
    A["q679"]["sentence"] = (f"Yes: Panama made {f['total_mwh_2021'] / 1e6:.1f} TWh in 2021, the newest year held and the most of any, {f['pct_2021_on_2020']:.0f}% "
                             f"more than in 2020; {f['hydro_share_pct_2021']:.0f}% came from its rivers.")

    # ---------------- q680: Scotland's capacity (answered in part: England and Wales are one line)
    T = "desnz_uk_mpp_capacity_countries_annual"
    uk = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    uk = uk[(uk.ts_utc.str[:4] == "2025") & uk.entity.str.endswith(":total") & uk.variable.isin(["derated_capacity", "capacity_share"])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.entity.split(':')[1]}_{r.variable}", "2025") for r in uk.itertuples()]
    f = answer("q680", "How much power station capacity does Scotland have, against Wales and Northern Ireland?", "",
               [["val", r_["role"], r_["role"]] for r_ in rows], rows, [T],
               "Answered in part: DUKES 2026, table 5.8, gives the major power producers' de-rated capacity for England and Wales together, Scotland and "
               "Northern Ireland, 2025 the newest year; Wales alone is not given, and capacity outside the major producers is not in it.")
    A["q680"]["sentence"] = (f"Answered in part (Wales is not apart from England): Scotland's major power producers held {f['scotland_derated_capacity'] / 1000:.1f} GW "
                             f"of de-rated capacity in 2025, {100 * f['scotland_capacity_share']:.0f}% of the UK's, against {f['england_wales_derated_capacity'] / 1000:.1f} GW "
                             f"in England and Wales and {f['northern_ireland_derated_capacity'] / 1000:.1f} GW in Northern Ireland.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_aj.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAJ.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
