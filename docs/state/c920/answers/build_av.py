"""Chain 920, Part AV, route 1: answer the twenty questions of questions_av.md (q901 to q920) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q901.csv to q920.csv,
their .py and .do files, and answersAV.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_av.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(901, 921)]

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
REGIONS = {"CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX", "US48", "CAN", "MEX"}
R13 = {"CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX"}
CANADA = {"AESO", "BCHA", "HQT", "IESO", "MHEB", "NBSO", "SPC"}
MEXICO = {"CEN", "CFE"}


def main():
    import datetime
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def chunks(T, cols, keep):
        return pd.concat([keep(ch) for ch in read(T, usecols=cols, chunks=True)])

    def pc(a, b):
        return float(100 * (a / b - 1))

    def local(s, hours):
        return (pd.to_datetime(s.str[:13], format="%Y-%m-%dT%H") + pd.Timedelta(hours=hours)).dt.strftime("%Y-%m-%dT%H")

    def decm(s, last):
        return s.str[:4].isin(YRS) & (s.str[5:10] >= "12-01") & (s.str[5:10] <= last)

    # ================= AV1. California this December
    # ---------------- q901
    T = "caiso_wind_solar_forecast"
    w = read(T, usecols=["entity", "variable", "ts_utc", "value"]); w = w[w.variable.str.startswith("solar_") & w.value.notna()].copy()
    w["lc"] = local(w.ts_utc, -8); w = w[decm(w.lc, "12-15")]
    pv = w.pivot_table(index="lc", columns=["entity", "variable"], values="value", aggfunc="last").dropna()
    pv["a"] = sum(pv[(z, "solar_actual_mw")] for z in ("caiso:NP15", "caiso:SP15", "caiso:ZP26"))
    pv["fc"] = sum(pv[(z, "solar_forecast_dam_mw")] for z in ("caiso:NP15", "caiso:SP15", "caiso:ZP26"))
    s = pd.DataFrame({"a": pv["a"].values, "fc": pv["fc"].values, "t": pv.index}); s["y"] = s.t.str[:4]; s["k"] = s.t.str[4:]
    keep = set(s[s.y == "2026"].k) & set(s[s.y == "2025"].k); s = s[s.k.isin(keep)].sort_values("t")
    rows = []
    f = answer("q901", "How far off was CAISO's day-ahead forecast of solar power in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "CAISO's day-ahead solar forecast against its actual solar output, its three zones (NP15, SP15, ZP26) summed, the Pacific hours of 1 to 15 "
               "December held in both years with all six series. The miss is the sum of each hour's absolute difference over the actual energy; the bias "
               "the forecast's total over the actual's.")
    for y in YRS:
        z = s[s.y == y]
        set_("q901", f, f"actual_mwh_{y}", float(z.a.sum())); set_("q901", f, f"forecast_mwh_{y}", float(z.fc.sum()))
        set_("q901", f, f"abs_miss_pct_{y}", float(100 * (z.fc - z.a).abs().sum() / z.a.sum())); set_("q901", f, f"bias_pct_{y}", float(100 * (z.fc.sum() - z.a.sum()) / z.a.sum()))
        z = z.assign(m=(z.fc - z.a).abs()); i = z.sort_values(["m", "k"]).iloc[-1]
        set_("q901", f, f"largest_miss_mw_{y}", float(i.fc - i.a)); set_("q901", f, f"largest_miss_hour_{y}", i.t)
        for d_, g in z.groupby(z.t.str[:10]):
            rows.append(row(T, "caiso:NP15+SP15+ZP26", "solar_forecast_dam_mw less solar_actual_mw, day", d_ + "T08:00:00Z", float((g.fc - g.a).sum()), "day (MWh)", y))
    set_("q901", f, "hours", int(len(keep))); set_("q901", f, "actual_change_pct", pc(f["actual_mwh_2026"], f["actual_mwh_2025"]))
    A["q901"]["sentence"] = (f"CAISO's day-ahead forecast of solar power for 1 to 15 December 2026 ran {f['bias_pct_2026']:.0f}% above what the sun gave, against "
                             f"{f['bias_pct_2025']:.0f}% on the same days of 2025; hour by hour it missed by {f['abs_miss_pct_2026']:.0f}% of the actual energy, "
                             f"against {f['abs_miss_pct_2025']:.0f}%.")

    # ---------------- q902
    T = "caiso_fuel_supply"
    c = read(T, usecols=["variable", "ts_utc", "value"]); c = c[c.value.notna()].copy(); c["lc"] = local(c.ts_utc, -8); c = c[decm(c.lc, "12-15")]
    c["k"] = c.variable.str[:-3]
    pv = c.pivot_table(index="lc", columns="k", values="value", aggfunc="last").dropna()
    pv["y"] = pv.index.str[:4]; pv["kk"] = pv.index.str[4:]
    keep = set(pv[pv.y == "2026"].kk) & set(pv[pv.y == "2025"].kk); pv = pv[pv.kk.isin(keep)]
    ks = sorted(c.k.unique())
    rows = []
    f = answer("q902", "What share of California's power came from gas, and what share from imports, in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "CAISO's supply by fuel (Today's Outlook, hourly MW as MWh), the Pacific hours of 1 to 15 December held in both years; a share of the sum of "
               "its supply columns other than batteries, which charge as well as discharge and are given apart.")
    for y in YRS:
        z = pv[pv.y == y]; tot = float(sum(z[k].sum() for k in ks if k != "batteries"))
        set_("q902", f, f"supply_mwh_{y}", tot)
        for k in ks:
            set_("q902", f, f"{k}_mwh_{y}", float(z[k].sum()))
            if k != "batteries":
                set_("q902", f, f"{k}_share_pct_{y}", float(100 * z[k].sum() / tot))
            rows.append(row(T, "caiso:ISO", f"{k}_mw, sum", f"{y}-12-01T08:00:00Z", float(z[k].sum()), "1 to 15 December (MWh)", f"{k} {y}"))
    set_("q902", f, "hours", int(len(keep))); set_("q902", f, "fuels", len(ks))
    set_("q902", f, "gas_share_change_pts", f["natural_gas_share_pct_2026"] - f["natural_gas_share_pct_2025"])
    set_("q902", f, "imports_share_change_pts", f["imports_share_pct_2026"] - f["imports_share_pct_2025"])
    set_("q902", f, "top_share_2026", max((k for k in ks if k != "batteries"), key=lambda k: (f[f"{k}_share_pct_2026"], k)))
    for y in YRS:   # round Y46: each day's wind and imports, the hours held in both years
        z = pv[pv.y == y]
        for d_, g in z.groupby(z.index.str[:10]):
            for k in ("wind", "imports"):
                set_("q902", f, f"{k}_day_mwh_{d_}", float(g[k].sum()))
                rows.append(row(T, "caiso:ISO", f"{k}_mw, sum", d_ + "T08:00:00Z", float(g[k].sum()), "day (MWh)", f"{k} {y}"))
        set_("q902", f, f"imports_hours_below_zero_{y}", int((z.imports < 0).sum()))
    set_("q902", f, "wind_ratio", f["wind_mwh_2026"] / f["wind_mwh_2025"]); set_("q902", f, "imports_ratio", f["imports_mwh_2026"] / f["imports_mwh_2025"])
    A["q902"]["sentence"] = (f"California brought in {f['imports_share_pct_2026']:.0f}% of its power from outside from 1 to 15 December 2026, against "
                             f"{f['imports_share_pct_2025']:.0f}% on the same days of 2025, and made {f['natural_gas_share_pct_2026']:.0f}% from gas, against "
                             f"{f['natural_gas_share_pct_2025']:.0f}%; imports fell from {f['imports_mwh_2025'] / 1e6:.1f} to {f['imports_mwh_2026'] / 1e6:.1f} "
                             f"million MWh.")

    # ---------------- q903
    T = "caiso_area_load_hourly"
    al = read(T, usecols=["entity", "ts_utc", "value"]); al = al[al.value.notna()].copy(); al["lc"] = local(al.ts_utc, -8); al = al[decm(al.lc, "12-11")]
    al["a"] = al.entity.str[6:]; al["y"] = al.lc.str[:4]; al["k"] = al.lc.str[4:]
    rows = []
    f = answer("q903", "Which of California's utility areas used the most more power at its December peak this year than last?",
               "", [], rows, [T],
               "CAISO's load by utility area (its transmission access charge areas) and for the system, hourly MW, the highest hour of 1 to 11 December "
               "(Pacific) in each year, over the hours held in both.")
    for a_, g in al.groupby("a"):
        p_ = g.pivot_table(index="k", columns="y", values="value", aggfunc="last").dropna()
        for y in YRS:
            pk = max(p_.index, key=lambda t: (p_.loc[t, y], t))
            set_("q903", f, f"{a_}_peak_mw_{y}", float(p_.loc[pk, y])); set_("q903", f, f"{a_}_peak_hour_{y}", y + pk); set_("q903", f, f"{a_}_mean_mw_{y}", float(p_[y].mean()))
            rows.append(row(T, f"caiso:{a_}", "load", f"{y}{pk}:00:00Z", float(p_.loc[pk, y]), "peak hour (Pacific)", f"{a_} {y}"))
        set_("q903", f, f"{a_}_hours", int(len(p_))); set_("q903", f, f"{a_}_peak_change_pct", pc(f[f"{a_}_peak_mw_2026"], f[f"{a_}_peak_mw_2025"]))
    ar_ = sorted(a_ for a_ in al.a.unique() if a_ != "system")
    set_("q903", f, "top_rise_area", max(ar_, key=lambda a_: (f[f"{a_}_peak_change_pct"], a_))); set_("q903", f, "areas", len(ar_))
    A["q903"]["sentence"] = (f"San Diego Gas & Electric's area peaked at {f['SDGE-TAC_peak_mw_2026']:,.0f} MW from 1 to 11 December 2026, "
                             f"{f['SDGE-TAC_peak_change_pct']:.0f}% above the {f['SDGE-TAC_peak_mw_2025']:,.0f} MW of the same days of 2025, the largest rise of "
                             f"CAISO's five areas; Southern California Edison's rose {f['SCE-TAC_peak_change_pct']:.0f}%, PG&E's fell "
                             f"{abs(f['PGE-TAC_peak_change_pct']):.0f}%, and the system's peak rose {f['system_peak_change_pct']:.1f}%.")
    assert f["top_rise_area"] == "SDGE-TAC" and f["PGE-TAC_peak_change_pct"] < 0

    # ---------------- q904
    T = "caiso_dam_cleared_energy"; T2 = "caiso_area_load_hourly"
    da = read(T, usecols=["ts_utc", "value"]); da = da[da.value.notna()].copy(); da["lc"] = local(da.ts_utc, -8); da = da[decm(da.lc, "12-12")].drop_duplicates("lc", keep="last").set_index("lc").value
    ld = read(T2, usecols=["entity", "ts_utc", "value"]); ld = ld[(ld.entity == "caiso:system") & ld.value.notna()].copy(); ld["lc"] = local(ld.ts_utc, -8)
    ld = ld[decm(ld.lc, "12-12")].drop_duplicates("lc", keep="last").set_index("lc").value
    rows = []
    f = answer("q904", "How much of California's power was bought a day ahead in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T, T2],
               "In part: CAISO's day-ahead cleared load (ISO_TOT_LOAD_MW, hourly MW) for 1 to 12 December (Pacific) of each year, and its share of the "
               "system's load as caiso_area_load_hourly gives it, over the hours both tables hold.")
    for y in YRS:
        z = da[da.index.str[:4] == y]
        set_("q904", f, f"dam_hours_{y}", int(len(z))); set_("q904", f, f"dam_mean_mw_{y}", float(z.mean()))
        hb = [t for t in z.index if t in ld.index]
        set_("q904", f, f"both_hours_{y}", len(hb)); set_("q904", f, f"dam_share_of_load_pct_{y}", float(100 * z[hb].sum() / ld[hb].sum()))
        rows.append(row(T, "caiso:system", "dam_cleared_energy, mean", f"{y}-12-01T08:00:00Z", float(z.mean()), "1 to 12 December (MW)", y))
    set_("q904", f, "dam_change_pct", pc(f["dam_mean_mw_2026"], f["dam_mean_mw_2025"]))
    A["q904"]["sentence"] = (f"In part (the system's load from a second table): CAISO's day-ahead market cleared {f['dam_mean_mw_2026']:,.0f} MW an hour on average "
                             f"from 1 to 12 December 2026, {abs(f['dam_change_pct']):.1f}% less than in 2025, and {f['dam_share_of_load_pct_2026']:.1f}% of the load "
                             f"that came, against {f['dam_share_of_load_pct_2025']:.1f}%.")

    # ---------------- q905
    T = "caiso_reliability_daily"
    rd = read(T, usecols=["variable", "ts_utc", "value"]); rd = rd[(rd.variable == "battery_share_pct") & rd.value.notna()].copy(); rd["d"] = rd.ts_utc.str[:10]
    rd = rd.drop_duplicates("d", keep="last").set_index("d").value.sort_index()
    rows = []
    f = answer("q905", "On how many days of 2026 did California's batteries meet more than a fifth of the evening peak, and since when?",
               "", [], rows, [T],
               "CAISO's batteries' share of the evening peak (the ERW's caiso_reliability_daily, from CAISO's own battery output), each day held from "
               "24 August 2025 to 13 December 2026; a day counts when the share is above 20%.")
    ds = list(rd.index)
    set_("q905", f, "first_day", ds[0]); set_("q905", f, "last_day", ds[-1]); set_("q905", f, "days", len(ds))
    for y in YRS:
        z = rd[rd.index.str[:4] == y]; set_("q905", f, f"days_over_20_{y}", int((z > 20).sum())); set_("q905", f, f"days_{y}", int(len(z)))
    ov = rd[rd > 20]
    set_("q905", f, "first_over_20", ov.index[0] if len(ov) else ""); set_("q905", f, "last_over_20", ov.index[-1] if len(ov) else "")
    top = max(ds, key=lambda d_: (rd[d_], d_)); set_("q905", f, "max_share_pct", float(rd[top])); set_("q905", f, "max_share_day", top)
    set_("q905", f, "median_share_2026", float(rd[rd.index.str[:4] == "2026"].median()))
    for m_, g in rd.groupby(rd.index.str[:7]):
        set_("q905", f, f"over_20_{m_}", int((g > 20).sum())); set_("q905", f, f"days_{m_}", int(len(g)))
        rows.append(row(T, "caiso:ISO", "battery_share_pct > 20, days", m_ + "-01T00:00:00Z", int((g > 20).sum()), "month", f"of {len(g)} days"))
    A["q905"]["sentence"] = (f"California's batteries met more than a fifth of the evening peak on {f['days_over_20_2026']} of the {f['days_2026']} days of 2026 held "
                             f"(to 13 December), against {f['days_over_20_2025']} of {f['days_2025']} days from 24 August 2025, when the record begins; their "
                             f"highest share was {f['max_share_pct']:.1f}%, on 29 March 2026.")
    assert top == "2026-03-29"

    # ================= AV2. The wider grid this December
    # ---------------- q906
    T = "ercot_wind_solar_hsl_daily"
    h = read(T, usecols=["variable", "ts_utc", "value"]); h = h[h.value.notna()].copy(); h["d"] = h.ts_utc.str[:10]
    hp = h.pivot_table(index="d", columns="variable", values="value", aggfunc="last").dropna()
    rows = []
    f = answer("q906", "How far below what it could give did Texas's wind run in the first half of December 2026, against October and November?",
               "", [], rows, [T],
               "The ERW's estimate from ERCOT's figures: each hour's output below the High Sustained Limit the resources reported, summed over the days "
               "held, as a share of the limit's energy; not curtailment (it includes ramping and every other reason). History from September 2026.")
    for nm, (a, b) in (("dec", ("2026-12-01", "2026-12-15")), ("nov", ("2026-11-01", "2026-11-30")), ("oct", ("2026-10-01", "2026-10-31"))):
        z = hp[(hp.index >= a) & (hp.index <= b)]
        set_("q906", f, f"{nm}_days", int(len(z)))
        for fu in ("wind", "solar"):
            set_("q906", f, f"{nm}_{fu}_below_mwh", float(z[f"{fu}_below_hsl_mwh"].sum())); set_("q906", f, f"{nm}_{fu}_below_pct", float(100 * z[f"{fu}_below_hsl_mwh"].sum() / z[f"{fu}_hsl_mwh"].sum()))
            set_("q906", f, f"{nm}_{fu}_gen_mwh", float(z[f"{fu}_generation_mwh"].sum()))
            rows.append(row(T, "ercot:system", f"{fu}_below_hsl_mwh", a + "T00:00:00Z", float(z[f"{fu}_below_hsl_mwh"].sum()), f"{len(z)} days", nm))
    set_("q906", f, "last_day", h.d.max())
    A["q906"]["sentence"] = (f"From 1 to 15 December 2026 Texas's wind ran {f['dec_wind_below_pct']:.1f}% below the limit its turbines reported they could sustain, "
                             f"against {f['nov_wind_below_pct']:.1f}% in the November days held and {f['oct_wind_below_pct']:.1f}% in October; solar ran "
                             f"{f['dec_solar_below_pct']:.1f}% below, against {f['nov_solar_below_pct']:.1f}% and {f['oct_solar_below_pct']:.1f}% (the ERW's "
                             f"estimate, not curtailment).")

    # ---------------- q907
    T = "constraints_binding_hourly"
    cb = chunks(T, ["entity", "ts_utc", "market", "x_monitored"], lambda ch: ch[ch.ts_utc.str[5:7].isin(["11", "12"]) & ch.ts_utc.str[:4].isin(YRS)])
    cb["lc"] = None
    cb.loc[cb.market == "caiso_dam", "lc"] = local(cb.loc[cb.market == "caiso_dam", "ts_utc"], -8)
    cb.loc[cb.market != "caiso_dam", "lc"] = local(cb.loc[cb.market != "caiso_dam", "ts_utc"], -6)
    cb = cb[decm(cb.lc.astype(str), "12-15")].copy(); cb["y"] = cb.lc.str[:4]
    rows = []
    f = answer("q907", "Which transmission limit bound for the most hours in the first half of December 2026, in California's market and in SPP's?",
               "", [], rows, [T],
               "The limits that bound in each day-ahead market (each limit with its contingency, as the operator names it), counted by hours bound, "
               "1 to 15 December of each year, Pacific hours for CAISO and Central for SPP. CAISO prints no monitored element for its rows.")
    for mk in ("caiso_dam", "spp_dam"):
        z = cb[cb.market == mk]; n = z.groupby(["entity", "y"]).size()
        for y in YRS:
            set_("q907", f, f"{mk}_limit_hours_{y}", int(n[n.index.get_level_values(1) == y].sum())); set_("q907", f, f"{mk}_limits_{y}", int((n.index.get_level_values(1) == y).sum()))
        e26 = [e for (e, y) in n.index if y == "2026"]; top = max(e26, key=lambda e: (n[(e, "2026")], e))
        set_("q907", f, f"{mk}_top", top); set_("q907", f, f"{mk}_top_monitored", str(z[z.entity == top].x_monitored.fillna("").iloc[-1]))
        set_("q907", f, f"{mk}_top_hours_2026", int(n[(top, "2026")])); set_("q907", f, f"{mk}_top_hours_2025", int(n.get((top, "2025"), 0)))
        set_("q907", f, f"{mk}_limit_hours_change_pct", pc(f[f"{mk}_limit_hours_2026"], f[f"{mk}_limit_hours_2025"]))
        for (e, y), v_ in n[n.index.get_level_values(0) == top].items():
            rows.append(row(T, e, "hours bound", f"{y}-12-01T00:00:00Z", int(v_), "1 to 15 December", f"{mk} {y}"))
    A["q907"]["sentence"] = (f"In SPP's day-ahead market the Sooner phase-shifter limit bound in {f['spp_dam_top_hours_2026']} of the 360 hours of 1 to 15 December 2026, "
                             f"against {f['spp_dam_top_hours_2025']} in 2025; in California's, the limit CAISO names 7690-CONTRL-INYOKN_EXP_NG bound in {f['caiso_dam_top_hours_2026']}, "
                             f"against {f['caiso_dam_top_hours_2025']}. SPP's limits bound {abs(f['spp_dam_limit_hours_change_pct']):.0f}% fewer hours in all, "
                             f"CAISO's {f['caiso_dam_limit_hours_change_pct']:.0f}% more.")
    assert f["spp_dam_top"].startswith("spp:SOONER") and "INYOKN" in f["caiso_dam_top"]

    # ---------------- q908
    T = "price_congestion_hourly"
    pcg = chunks(T, ["entity", "variable", "ts_utc", "value", "market"], lambda ch: ch[(ch.variable == "lmp_dam") & ch.value.notna() & ch.ts_utc.str[:4].isin(YRS) & ch.ts_utc.str[5:7].isin(["11", "12"])])
    pcg["lc"] = None
    pcg.loc[pcg.market == "caiso_dam", "lc"] = local(pcg.loc[pcg.market == "caiso_dam", "ts_utc"], -8)
    pcg.loc[pcg.market != "caiso_dam", "lc"] = local(pcg.loc[pcg.market != "caiso_dam", "ts_utc"], -6)
    pcg = pcg[decm(pcg.lc.astype(str), "12-15")].copy(); pcg["e"] = pcg.entity.str.split(":").str[1]; pcg["y"] = pcg.lc.str[:4]; pcg["k"] = pcg.lc.str[4:]
    rows = []
    f = answer("q908", "For how many hours did power sell below zero at SPP's and California's main price points in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "Day-ahead prices (wholesale, USD a MWh) at CAISO's seven price points and SPP's two hubs, the hours below zero, 1 to 15 December of each "
               "year (Pacific hours for CAISO, Central for SPP), over the hours held in both.")
    es = sorted(pcg.e.unique())
    for e in es:
        p_ = pcg[pcg.e == e].pivot_table(index="k", columns="y", values="value", aggfunc="last").dropna()
        for y in YRS:
            set_("q908", f, f"{e}_neg_hours_{y}", int((p_[y] < 0).sum())); set_("q908", f, f"{e}_min_{y}", float(p_[y].min())); set_("q908", f, f"{e}_mean_{y}", float(p_[y].mean()))
            rows.append(row(T, f"{e}", "lmp_dam < 0, hours", f"{y}-12-01T00:00:00Z", int((p_[y] < 0).sum()), "1 to 15 December", y))
        set_("q908", f, f"{e}_hours", int(len(p_)))
    set_("q908", f, "top_neg_2026", max(es, key=lambda e: (f[f"{e}_neg_hours_2026"], e)))
    A["q908"]["sentence"] = (f"SPP's south hub priced power below zero a day ahead in {f['SPPSOUTH_HUB_neg_hours_2026']} of the 360 hours of 1 to 15 December 2026, "
                             f"against {f['SPPSOUTH_HUB_neg_hours_2025']} in 2025, and its north hub in {f['SPPNORTH_HUB_neg_hours_2026']}, against "
                             f"{f['SPPNORTH_HUB_neg_hours_2025']}; in California only the Valley Electric point went below zero for long, "
                             f"{f['DLAP_VEA-APND_neg_hours_2026']} hours against none.")
    assert f["top_neg_2026"] == "SPPSOUTH_HUB" and f["DLAP_VEA-APND_neg_hours_2025"] == 0

    # ---------------- q909
    T = "eia930_region_hourly"
    rh = chunks(T, ["entity", "variable", "ts_utc", "value"], lambda ch: ch[(ch.variable == "demand_mw") & ch.value.notna() & decm(ch.ts_utc, "12-14")])
    rh["e"] = rh.entity.str[7:]; rh["t"] = rh.ts_utc.str[:13]; rh = rh.drop_duplicates(["e", "t"], keep="last"); rh["y"] = rh.t.str[:4]; rh["k"] = rh.t.str[4:]
    rows = []
    f = answer("q909", "Which region's use of electricity rose the most in the first half of December 2026, against the same days of 2025?",
               "", [], rows, [T],
               "EIA-930's demand by region (MWh over the hours, UTC), 1 to 14 December of each year, over the hours held in both. Five of the 13 regions "
               "(the Carolinas, the Midwest, the Northwest, the Southeast, the Southwest) have no demand rows in these days.")
    allr = sorted(rh.e.unique()); rs = []
    for e in allr:
        g = rh[rh.e == e]
        set_("q909", f, f"{e}_hours_held_2025", int((g.y == "2025").sum())); set_("q909", f, f"{e}_hours_held_2026", int((g.y == "2026").sum()))
        p_ = g.pivot_table(index="k", columns="y", values="value", aggfunc="last")
        if set(YRS) <= set(p_.columns) and len(p_.dropna()):
            rs.append(e); p_ = p_.dropna()
            for y in YRS:
                set_("q909", f, f"{e}_mwh_{y}", float(p_[y].sum())); rows.append(row(T, f"eia930:{e}", "demand_mw, sum", f"{y}-12-01T00:00:00Z", float(p_[y].sum()), "1 to 14 December (MWh)", y))
            set_("q909", f, f"{e}_hours", int(len(p_))); set_("q909", f, f"{e}_change_pct", pc(f[f"{e}_mwh_2026"], f[f"{e}_mwh_2025"]))
    set_("q909", f, "regions_without_both", ",".join(e for e in allr if e not in rs)); set_("q909", f, "regions_absent", ",".join(sorted(R13 - set(allr))))
    set_("q909", f, "top_rise", max(rs, key=lambda e: (f[f"{e}_change_pct"], e))); set_("q909", f, "top_fall", min(rs, key=lambda e: (f[f"{e}_change_pct"], e)))
    set_("q909", f, "regions", len(rs)); set_("q909", f, "all_change_pct", pc(sum(f[f"{e}_mwh_2026"] for e in rs), sum(f[f"{e}_mwh_2025"] for e in rs)))
    A["q909"]["sentence"] = (f"In part (eight of EIA's 13 regions hold demand in these days): Florida used {f['FLA_change_pct']:.1f}% more electricity from 1 to 14 "
                             f"December 2026 than on the same days of 2025, the largest rise, and Texas {f['TEX_change_pct']:.1f}% more; Tennessee used "
                             f"{abs(f['TEN_change_pct']):.0f}% less and New York {abs(f['NY_change_pct']):.0f}% less; the eight together {abs(f['all_change_pct']):.1f}% less.")
    assert f["top_rise"] == "FLA" and f["top_fall"] == "TEN" and f["regions_absent"] == "CAR,MIDW,NW,SE,SW"

    # ---------------- q910
    T = "eia930_daily_total_interchange"
    ti = read(T, usecols=["entity", "ts_utc", "value"]); ti["e"] = ti.entity.str[7:]
    ti = ti[~ti.e.isin(REGIONS) & ti.value.notna() & decm(ti.ts_utc, "12-14")].copy(); ti["y"] = ti.ts_utc.str[:4]; ti["k"] = ti.ts_utc.str[4:10]
    tot = {}
    for e, g in ti.groupby("e"):
        p_ = g.pivot_table(index="k", columns="y", values="value", aggfunc="last")
        if not set(YRS) <= set(p_.columns):
            continue
        p_ = p_.dropna()
        if len(p_) < 14:
            continue
        for y in YRS:
            tot[(e, y)] = float(p_[y].sum())
    rows = []
    f = answer("q910", "Which grid sent the most power to its neighbours in the first half of December 2026, and which took the most?",
               "", [], rows, [T],
               "EIA-930's daily net interchange of each balancing authority with all its neighbours (MWh, positive when it exports), 1 to 14 December "
               "of each year, the authorities holding all 14 days in both years; EIA's regions left out.")
    bas = sorted({e for e, _ in tot}); set_("q910", f, "bas", len(bas))
    ex = max(bas, key=lambda e: (tot[(e, "2026")], e)); im = min(bas, key=lambda e: (tot[(e, "2026")], e))
    set_("q910", f, "top_exporter", ex); set_("q910", f, "top_exporter_mwh_2026", tot[(ex, "2026")]); set_("q910", f, "top_exporter_mwh_2025", tot[(ex, "2025")])
    set_("q910", f, "top_importer", im); set_("q910", f, "top_importer_mwh_2026", tot[(im, "2026")]); set_("q910", f, "top_importer_mwh_2025", tot[(im, "2025")])
    set_("q910", f, "top_exporter_2025", max(bas, key=lambda e: (tot[(e, "2025")], e))); set_("q910", f, "top_importer_2025", min(bas, key=lambda e: (tot[(e, "2025")], e)))
    for e in ("ERCO", "CISO", "PJM", "MISO", "SWPP", "NYIS", "ISNE"):
        if (e, "2026") in tot:
            set_("q910", f, f"{e}_mwh_2026", tot[(e, "2026")]); set_("q910", f, f"{e}_mwh_2025", tot[(e, "2025")])
    for (e, y), v_ in sorted(tot.items()):
        rows.append(row(T, f"eia930:{e}", "total_interchange_mwh, sum", f"{y}-12-01T00:00:00Z", v_, "1 to 14 December", y))
    A["q910"]["sentence"] = (f"Arizona's Salt River Project sent its neighbours {f['top_exporter_mwh_2026'] / 1e6:.2f} million MWh more than it took from 1 to 14 "
                             f"December 2026, the most of {f['bas']} balancing authorities (against {f['top_exporter_mwh_2025'] / 1e6:.2f} million in 2025, when "
                             f"Bonneville led); Puget Sound Energy took the most, {-f['top_importer_mwh_2026'] / 1e6:.2f} million MWh net.")
    assert ex == "SRP" and im == "PSEI" and f["top_exporter_2025"] == "BPAT"

    # ---------------- q911
    T = "eia930_all_interchange"
    ai = read(T, usecols=["entity", "ts_utc", "value"]); ab = ai.entity.str[7:].str.split("-", expand=True); ai["a"] = ab[0]; ai["b"] = ab[1]
    ai = ai[~ai.a.isin(REGIONS) & ai.value.notna() & (ai.b.isin(CANADA) | ai.b.isin(MEXICO)) & (ai.ts_utc.str[:10] >= "2026-09-13") & (ai.ts_utc.str[:10] <= "2026-12-14")].copy()
    ai["c"] = ai.b.map(lambda x: "canada" if x in CANADA else "mexico")
    rows = []
    f = answer("q911", "How much power did the lower 48 take from Canada and from Mexico from mid-September to mid-December 2026, and how much did it send back?",
               "", [], rows, [T],
               "In part: eia930_all_interchange begins 13 September 2026. The US balancing authorities' own hourly reports of interchange with Canadian "
               "and Mexican neighbours (MW as MWh, positive when the US side exports), 13 September to the last hour held; EIA's region rows left out.")
    for c_ in ("canada", "mexico"):
        z = ai[ai.c == c_]
        im_ = float(-z.value[z.value < 0].sum()); ex_ = float(z.value[z.value > 0].sum())
        set_("q911", f, f"{c_}_import_mwh", im_); set_("q911", f, f"{c_}_export_mwh", ex_); set_("q911", f, f"{c_}_net_import_mwh", im_ - ex_)
        pr = z.groupby(z.a + "-" + z.b).value.sum(); set_("q911", f, f"{c_}_pairs", int(len(pr)))
        top = min(pr.index, key=lambda p: (pr[p], p)); set_("q911", f, f"{c_}_top_import_pair", top); set_("q911", f, f"{c_}_top_import_pair_net_mwh", float(-pr[top]))
        for p, v_ in pr.items():
            rows.append(row(T, f"eia930:{p}", "interchange_mw, sum", "2026-09-13T00:00:00Z", float(v_), "13 September to the last hour (MWh)", c_))
    hh = ai.ts_utc.str[:13]; set_("q911", f, "hours", int(hh.nunique())); set_("q911", f, "first_hour", hh.min()); set_("q911", f, "last_hour", hh.max())
    A["q911"]["sentence"] = (f"In part (the record begins 13 September 2026): from then to 13 December the lower 48 took {f['canada_import_mwh'] / 1e6:.1f} million MWh "
                             f"from Canada and sent back {f['canada_export_mwh'] / 1e6:.1f} million; the most came into MISO from Manitoba, "
                             f"{f['canada_top_import_pair_net_mwh'] / 1e6:.1f} million net. With Mexico the flow ran the other way: "
                             f"{f['mexico_export_mwh'] / 1e3:,.0f} thousand MWh sent, {f['mexico_import_mwh'] / 1e3:,.0f} thousand taken.")
    assert f["canada_top_import_pair"] == "MISO-MHEB"

    # ---------------- q912
    T = "eia930_ba_interchange_hourly_2026"
    bi = read(T, usecols=["entity", "ts_utc", "value"]); ab = bi.entity.str[7:].str.split("-", expand=True); bi["a"] = ab[0]; bi["b"] = ab[1]
    bi = bi[~bi.a.isin(REGIONS) & ~bi.b.isin(REGIONS) & bi.value.notna() & (bi.a <= bi.b) & (bi.ts_utc.str[:10] <= "2026-12-14")].copy()
    bi["p"] = bi.a + "-" + bi.b; bi["abs"] = bi.value.abs()
    g = bi.groupby("p").agg(gross=("abs", "sum"), net=("value", "sum"), n=("value", "size"))
    rk = sorted(g.index, key=lambda p: (-g.loc[p, "gross"], p))
    rows = []
    f = answer("q912", "Which two neighbouring grids traded the most power in 2026 so far?",
               "", [], rows, [T],
               "In part: EIA-930's hourly interchange between balancing authorities, 1 January to 14 December 2026; each pair once, from the report of "
               "the authority first in alphabetical order (positive when it sends power), as the sum of each hour's flow either way (MWh); EIA's regions "
               "left out.")
    top = rk[0]
    set_("q912", f, "top_pair", top); set_("q912", f, "top_gross_mwh", float(g.loc[top, "gross"])); set_("q912", f, "top_net_mwh", float(g.loc[top, "net"])); set_("q912", f, "top_hours", int(g.loc[top, "n"]))
    for i, p in enumerate(rk[:5]):
        set_("q912", f, f"rank{i + 1}_pair", p); set_("q912", f, f"rank{i + 1}_gross_mwh", float(g.loc[p, "gross"])); set_("q912", f, f"rank{i + 1}_net_mwh", float(g.loc[p, "net"]))
    set_("q912", f, "pairs", int(len(g)))
    for p in rk[:20]:
        rows.append(row(T, f"eia930:{p}", "interchange_mw, sum of absolute", "2026-01-01T00:00:00Z", float(g.loc[p, "gross"]), "2026 to 14 December (MWh)", f"net {g.loc[p, 'net']:.0f}"))
    A["q912"]["sentence"] = (f"In part (each pair as one side reports it): Arizona Public Service and the Salt River Project traded the most power of any two "
                             f"neighbouring grids from January to 14 December 2026, {f['top_gross_mwh'] / 1e6:.1f} million MWh, all of it flowing to Arizona "
                             f"Public Service; MISO and PJM came next, {f['rank2_gross_mwh'] / 1e6:.1f} million, almost all into MISO.")
    assert top == "AZPS-SRP" and f["rank2_pair"] == "MISO-PJM" and f["top_net_mwh"] == -f["top_gross_mwh"]

    # ---------------- q913
    T = "spp_dam_cleared_energy"
    sd = read(T, usecols=["entity", "ts_utc", "value"]); sd = sd[(sd.entity == "spp:SPP") & sd.value.notna()].copy(); sd["lc"] = local(sd.ts_utc, -6)
    sd = sd[decm(sd.lc, "12-12")].drop_duplicates("lc", keep="last"); sd["y"] = sd.lc.str[:4]; sd["k"] = sd.lc.str[4:]
    p_ = sd.pivot_table(index="k", columns="y", values="value", aggfunc="last").dropna()
    rows = []
    f = answer("q913", "Did SPP buy more power a day ahead in the first half of December 2026 than in the same days of 2025?",
               "", [], rows, [T],
               "SPP's day-ahead cleared demand for its footprint (hourly MW), 1 to 12 December (Central) of each year, the hours held in both.")
    for y in YRS:
        set_("q913", f, f"mean_mw_{y}", float(p_[y].mean())); set_("q913", f, f"peak_mw_{y}", float(p_[y].max()))
        rows.append(row(T, "spp:SPP", "dam_cleared_energy, mean", f"{y}-12-01T06:00:00Z", float(p_[y].mean()), "1 to 12 December (MW)", y))
    set_("q913", f, "hours", int(len(p_))); set_("q913", f, "change_pct", pc(f["mean_mw_2026"], f["mean_mw_2025"]))
    A["q913"]["sentence"] = (f"No: SPP's day-ahead market cleared {f['mean_mw_2026']:,.0f} MW an hour on average from 1 to 12 December 2026, "
                             f"{abs(f['change_pct']):.1f}% less than the {f['mean_mw_2025']:,.0f} MW of the same days of 2025; its highest hour was much the same, "
                             f"{f['peak_mw_2026']:,.0f} MW against {f['peak_mw_2025']:,.0f}.")

    # ================= AV3. Oil and fuel before the holidays
    # ---------------- q914
    T = "eia_regional_retail_fuel_prices"
    rp = read(T, usecols=["entity", "ts_utc", "value", "node"]); rp = rp[rp.entity.str.startswith("eia:EMD_EPD2D_") & rp.value.notna()].copy(); rp["d"] = rp.ts_utc.str[:10]
    last = rp.d.max(); prev = (datetime.date.fromisoformat(last) - datetime.timedelta(days=364)).isoformat()
    nm = rp.drop_duplicates("entity", keep="last").set_index("entity").node
    V = rp.drop_duplicates(["entity", "d"], keep="last").set_index(["entity", "d"]).value
    es = sorted(e for e in nm.index if (e, last) in V.index and (e, prev) in V.index)
    rows = []
    f = answer("q914", "Where in the country did diesel at the pump get dearer or cheaper the most in the year to early December 2026?",
               "", [], rows, [T],
               "EIA's weekly retail price of on-highway diesel (USD a gallon, all types, including taxes) for the US, its fuel regions (PADDs) and "
               "California, the places held for both the week of 14 December 2026 and the week of 15 December 2025.")
    set_("q914", f, "last_week", last); set_("q914", f, "year_before_week", prev)
    for e in es:
        set_("q914", f, f"{nm[e]}_now", float(V[(e, last)])); set_("q914", f, f"{nm[e]}_before", float(V[(e, prev)])); set_("q914", f, f"{nm[e]}_change_usd", float(V[(e, last)] - V[(e, prev)]))
        for d_ in (prev, last):
            rows.append(row(T, e, "retail_price", d_ + "T00:00:00Z", float(V[(e, d_)]), "week", nm[e]))
    set_("q914", f, "places", len(es))
    set_("q914", f, "top_rise", nm[max(es, key=lambda e: (V[(e, last)] - V[(e, prev)], e))]); set_("q914", f, "top_fall", nm[min(es, key=lambda e: (V[(e, last)] - V[(e, prev)], e))])
    set_("q914", f, "dearest_now", nm[max(es, key=lambda e: (V[(e, last)], e))]); set_("q914", f, "cheapest_now", nm[min(es, key=lambda e: (V[(e, last)], e))])
    for e in es:    # round Y46: every week from January 2025, the US and California
        if nm[e] in ("U.S.", "CALIFORNIA"):
            for (ee, d_), v_ in V[V.index.get_level_values(0) == e].items():
                if d_ >= "2025-01-01":
                    set_("q914", f, f"{nm[e]}_week_{d_}", float(v_))
                    if d_ not in (prev, last):
                        rows.append(row(T, e, "retail_price", d_ + "T00:00:00Z", float(v_), "week", nm[e]))
    A["q914"]["sentence"] = (f"Diesel at the pump cost ${f['U.S._now']:.2f} a gallon across the US in the week of 14 December 2026, ${f['U.S._change_usd']:.2f} more "
                             f"than a year before (${f['U.S._before']:.2f}); it rose in every fuel region, most in California, by "
                             f"${f['CALIFORNIA_change_usd']:.2f} to ${f['CALIFORNIA_now']:.2f}, and least in the Midwest (PADD 2), by ${f['PADD 2_change_usd']:.2f}.")
    assert len(es) == 11 and all(f[f"{nm[e]}_change_usd"] > 0 for e in es) and f["top_rise"] == "CALIFORNIA" and f["top_fall"] == "PADD 2"

    # ---------------- q915
    T = "cftc_cot_positions"
    cf = read(T, usecols=["entity", "variable", "ts_utc", "value"]); cf = cf[(cf.entity == "cftc:067651") & cf.value.notna()].copy(); cf["d"] = cf.ts_utc.str[:10]
    V = cf.drop_duplicates(["variable", "d"], keep="last").set_index(["variable", "d"]).value
    ws = sorted(cf.d.unique()); last = ws[-1]; yb = max(d_ for d_ in ws if d_ <= (datetime.date.fromisoformat(last) - datetime.timedelta(days=364)).isoformat())
    rows = []
    f = answer("q915", "Are the funds that trade crude oil futures betting on a higher or a lower price going into 2027, against a year before and every December held?",
               "", [], rows, [T],
               "The CFTC's Commitments of Traders for NYMEX light sweet crude oil (WTI, code 067651): managed money's long, short and net positions "
               "(contracts), the latest week held against the same week a year before and the first report of each December from 2015.")
    set_("q915", f, "last_week", last); set_("q915", f, "year_before_week", yb)
    for k in ("managed_money_net", "managed_money_long", "managed_money_short", "open_interest"):
        set_("q915", f, f"{k}_now", float(V[(k, last)])); set_("q915", f, f"{k}_year_before", float(V[(k, yb)]))
    set_("q915", f, "net_share_oi_now_pct", float(100 * V[("managed_money_net", last)] / V[("open_interest", last)]))
    fi = {}
    for d_ in ws:
        if d_[5:7] == "12" and d_[:4] not in fi:
            fi[d_[:4]] = d_
    for y, d_ in fi.items():
        set_("q915", f, f"dec_first_net_{y}", float(V[("managed_money_net", d_)]))
        rows.append(row(T, "cftc:067651", "managed_money_net", d_ + "T00:00:00Z", float(V[("managed_money_net", d_)]), "first report of December", y))
    set_("q915", f, "dec_years", len(fi)); set_("q915", f, "dec_rank_2026_lowest", sorted(fi, key=lambda y: V[("managed_money_net", fi[y])]).index("2026") + 1)
    A["q915"]["sentence"] = (f"Barely higher: funds held {f['managed_money_net_now']:,.0f} more contracts betting on a higher WTI crude price than a lower one on "
                             f"1 December 2026 ({f['net_share_oi_now_pct']:.1f}% of open contracts), against {abs(f['managed_money_net_year_before']):,.0f} more on a "
                             f"lower price a year before; of the 12 Decembers from 2015 only 2025 began with less.")
    assert f["dec_rank_2026_lowest"] == 2 and min(fi, key=lambda y: V[("managed_money_net", fi[y])]) == "2025"

    # ---------------- q916
    T = "eia_petroleum_stocks_weekly"
    sp = read(T, usecols=["entity", "ts_utc", "value"]); sp = sp[(sp.entity == "eia:WCSSTUS1") & sp.value.notna()].copy(); sp["d"] = sp.ts_utc.str[:10]
    V = sp.drop_duplicates("d", keep="last").set_index("d").value.sort_index()
    last = V.index[-1]; yb = max(d_ for d_ in V.index if d_ <= (datetime.date.fromisoformat(last) - datetime.timedelta(days=364)).isoformat())
    rows = []
    f = answer("q916", "How much crude oil does the Strategic Petroleum Reserve hold in December 2026, against a year before and the most it ever held?",
               "", [], rows, [T],
               "EIA's weekly ending stocks of crude oil in the Strategic Petroleum Reserve (thousand barrels), held from 20 August 1982: the latest week, the "
               "same week a year before, and the most of any week.")
    set_("q916", f, "last_week", last); set_("q916", f, "now_kbbl", float(V[last])); set_("q916", f, "year_before_week", yb); set_("q916", f, "year_before_kbbl", float(V[yb]))
    set_("q916", f, "change_kbbl", float(V[last] - V[yb]))
    top = max(V.index, key=lambda d_: (V[d_], d_)); set_("q916", f, "max_kbbl", float(V[top])); set_("q916", f, "max_week", top); set_("q916", f, "now_share_of_max_pct", float(100 * V[last] / V[top]))
    z = V[V.index >= "2015-01-01"]; low = min(z.index, key=lambda d_: (z[d_], d_)); set_("q916", f, "min_since_2015_kbbl", float(z[low])); set_("q916", f, "min_since_2015_week", low)
    lower = V[(V.index < last) & (V < V[last])]
    set_("q916", f, "first_week", V.index[0]); set_("q916", f, "last_week_lower_before", lower.index[-1] if len(lower) else "")
    set_("q916", f, "last_week_lower_before_kbbl", float(lower.iloc[-1]) if len(lower) else -1.0)
    for y in range(1982, 2026):   # round Y46: the reserve at the last week held of each year
        z = V[V.index.str[:4] == str(y)]; set_("q916", f, f"year_end_kbbl_{y}", float(z.iloc[-1])); set_("q916", f, f"year_end_week_{y}", z.index[-1])
        rows.append(row(T, "eia:WCSSTUS1", "stocks", z.index[-1] + "T00:00:00Z", float(z.iloc[-1]), "year end", str(y)))
    for m_ in range(1, 13):       # and at the last week held of each month of 2026
        z = V[V.index.str[:7] == f"2026-{m_:02d}"]
        if len(z):
            set_("q916", f, f"month_end_kbbl_2026-{m_:02d}", float(z.iloc[-1])); set_("q916", f, f"month_end_week_2026-{m_:02d}", z.index[-1])
            rows.append(row(T, "eia:WCSSTUS1", "stocks", z.index[-1] + "T00:00:00Z", float(z.iloc[-1]), "month end", f"2026-{m_:02d}"))
    set_("q916", f, "fall_2026_03_to_09_kbbl", f["month_end_kbbl_2026-03"] - f["month_end_kbbl_2026-09"])
    zz = V[V.index >= yb]; set_("q916", f, "weeks_falling_in_year", int((zz.diff() < 0).sum()))
    for d_, v_ in V[V.index >= "2019-01-01"].items():
        rows.append(row(T, "eia:WCSSTUS1", "stocks", d_ + "T00:00:00Z", float(v_), "week", ""))
    for d_ in (V.index[0], top):
        rows.append(row(T, "eia:WCSSTUS1", "stocks", d_ + "T00:00:00Z", float(V[d_]), "week", "first week held" if d_ == V.index[0] else "the most"))
    A["q916"]["sentence"] = (f"The Strategic Petroleum Reserve held {f['now_kbbl'] / 1e3:.1f} million barrels of crude oil in the week to 4 December 2026, "
                             f"{abs(f['change_kbbl']) / 1e3:.1f} million fewer than a year before and less than in any week since EIA's weekly record begins in "
                             f"August 1982 ({V.iloc[0] / 1e3:.1f} million then); it is {f['now_share_of_max_pct']:.0f}% of the most it held, "
                             f"{f['max_kbbl'] / 1e3:.1f} million in 2010.")
    assert f["last_week_lower_before"] == "" and V.iloc[0] > V[last]

    # ---------------- q917
    T = "eia_petroleum_supply_weekly"
    rows = []
    f = answer("q917", "How much jet fuel did the country use in Thanksgiving week 2026, against the Thanksgiving weeks before?",
               "", [], rows, [T],
               "Refused as asked: eia_petroleum_supply_weekly holds no jet fuel supplied; its 30 series are crude oil, refinery inputs and use, stocks and trade.")
    set_("q917", f, "refused", "eia_petroleum_supply_weekly holds no jet fuel supplied")
    A["q917"]["sentence"] = "Refused as asked: the table holds no jet fuel supplied (its series are crude oil, refinery inputs and use, stocks and trade)."
    A["q917"]["refused"] = True

    # ---------------- q918
    T = "eia_gas_storage_weekly"
    gs = read(T, usecols=["entity", "ts_utc", "value"]); gs = gs[(gs.entity == "eia:NW2_EPG0_SWO_R48_BCF") & gs.value.notna()].copy(); gs["d"] = gs.ts_utc.str[:10]
    V = gs.drop_duplicates("d", keep="last").set_index("d").value.sort_index(); ws = list(V.index)
    rows = []
    f = answer("q918", "How fast did the country draw natural gas from storage in the last weeks of November 2026, against the same weeks of the years held?",
               "", [], rows, [T],
               "EIA's weekly working gas in underground storage, lower 48 (billion cubic feet): the fall over the last two weeks ending in November of each "
               "year, 2010 to 2026 (a negative fall is a net injection).")
    ys = []
    for y in range(2010, 2027):
        nov = [d_ for d_ in ws if d_[:7] == f"{y}-11"]
        if len(nov) < 2:
            continue
        l2 = nov[-1]; f2 = ws[ws.index(nov[-2]) - 1]
        set_("q918", f, f"draw_bcf_{y}", float(V[f2] - V[l2])); set_("q918", f, f"end_nov_bcf_{y}", float(V[l2])); set_("q918", f, f"week_{y}", l2); ys.append(str(y))
        rows.append(row(T, "eia:NW2_EPG0_SWO_R48_BCF", "working_gas, fall over two weeks", l2 + "T00:00:00Z", float(V[f2] - V[l2]), "two weeks to the last November week", str(y)))
    set_("q918", f, "years", len(ys)); set_("q918", f, "rank_2026_largest_draw", sorted(ys, key=lambda y: -f[f"draw_bcf_{y}"]).index("2026") + 1)
    set_("q918", f, "median_draw_2010_2025", float(pd.Series([f[f"draw_bcf_{y}"] for y in ys if y != "2026"]).median()))
    A["q918"]["sentence"] = (f"In the two weeks to 27 November 2026 the lower 48 drew {f['draw_bcf_2026']:.0f} billion cubic feet of gas from storage, close to the "
                             f"median of the same weeks from 2010 to 2025 ({f['median_draw_2010_2025']:.1f}) and 9th of 17 years; it left {f['end_nov_bcf_2026']:,.0f} "
                             f"billion in storage, against {f['end_nov_bcf_2025']:,.0f} a year before.")
    assert f["rank_2026_largest_draw"] == 9

    # ================= AV4. The year and the next
    # ---------------- q919
    T = "eia_steo_forecasts"
    rows = []
    f = answer("q919", "How much more electricity does EIA expect the US to use in 2027 than in 2026, and in which sector most?",
               "", [], rows, [T],
               "Refused as asked: eia_steo_forecasts holds prices, ratios and an index from EIA's Short-Term Energy Outlook, no quantity of electricity sold.")
    set_("q919", f, "refused", "eia_steo_forecasts holds prices, ratios and an index, no quantity of electricity sold")
    A["q919"]["sentence"] = "Refused as asked: the table holds the outlook's prices, ratios and an index, no quantity of electricity sold."
    A["q919"]["refused"] = True

    # ---------------- q920
    T = "eia_fuel_spot_prices"
    fs = read(T, usecols=["entity", "ts_utc", "value"]); fs = fs[fs.entity.isin(["eia:wti_cushing", "eia:brent"]) & fs.value.notna()].copy(); fs["d"] = fs.ts_utc.str[:10]; fs["k"] = fs.entity.str[4:]
    last = fs[fs.k == "wti_cushing"].d.max()
    rows = []
    f = answer("q920", "What did propane and other fuels cost at wholesale in early December 2026, against a year before?",
               "", [], rows, [T],
               "In part: the table holds Brent, WTI and Henry Hub, no propane (Henry Hub was q868). EIA's daily spot prices of WTI at Cushing and Brent "
               "(USD a barrel, wholesale), the trading days from 1 December to the last day held, each year.")
    set_("q920", f, "last_day", last)
    for k in ("wti_cushing", "brent"):
        for y in YRS:
            z = fs[(fs.k == k) & (fs.d.str[:4] == y) & (fs.d.str[5:] >= "12-01") & (fs.d.str[5:] <= last[5:])]
            set_("q920", f, f"{k}_mean_{y}", float(z.value.mean())); set_("q920", f, f"{k}_days_{y}", int(len(z)))
            for _, r in z.iterrows():
                rows.append(row(T, r.entity, "spot_price", r.ts_utc, r.value, "trading day", f"{k} {y}"))
        set_("q920", f, f"{k}_change_pct", pc(f[f"{k}_mean_2026"], f[f"{k}_mean_2025"]))
    A["q920"]["sentence"] = (f"In part (no propane): crude oil cost ${f['wti_cushing_mean_2026']:.2f} a barrel at wholesale (WTI at Cushing) over the trading days of 1 to "
                             f"8 December 2026, {f['wti_cushing_change_pct']:.0f}% more than the ${f['wti_cushing_mean_2025']:.2f} of the same days of 2025; Brent "
                             f"rose {f['brent_change_pct']:.0f}%, to ${f['brent_mean_2026']:.2f}.")
    assert last == "2026-12-08"
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_av.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAV.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
