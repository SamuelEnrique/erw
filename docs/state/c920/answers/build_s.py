"""Chain 920, Part S, route 1: answer the twenty questions of questions_s.md (q321 to q340) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q321.csv to q340.csv,
their .py and .do files, and answersS.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_s.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(321, 341)]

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


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def median(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def eday(ts):
    return pd.to_datetime(ts, utc=True).dt.tz_convert(ET).dt.strftime("%Y-%m-%d")


def ndays(m_):
    return pd.Period(m_, "M").days_in_month


def main():
    mm12 = lambda y: [f"{y}-{mm:02d}" for mm in range(1, 13)]
    # ================= shared reads
    T1 = "eia_retail_sales_monthly"
    rs = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    p_ = rs.entity.str.split(":", expand=True)
    rs = rs.assign(kind=p_[1], st=p_[2], sec=p_[3], m=rs.ts_utc.str[:7])
    SAL = {(r.st, r.sec, r.m): r for r in rs[rs.kind == "retail_sales"].itertuples()}
    T10 = "eia930_daily_demand"
    d0 = read(T10, usecols=["entity", "variable", "ts_utc", "value"])
    du = d0[(d0.entity == "eia930:US48") & (d0.variable == "demand_mwh")].assign(d=lambda x: x.ts_utc.str[:10]).drop_duplicates("d").set_index("d").sort_index()
    last_day = du.index.max()

    # ================= BR. The year's jumps and records
    # ---------------- q321: the biggest jump from one day to the next in 2026
    rows = []; spec = []
    d26 = [d_ for d_ in du.index if d_[:4] == "2026"]
    pairs = [(a, b) for a, b in zip(d26[:-1], d26[1:]) if (pd.Timestamp(b) - pd.Timestamp(a)).days == 1]
    jump = {(a, b): du.loc[b].value - du.loc[a].value for a, b in pairs}
    ja, jb = max(jump, key=jump.get); da, db = min(jump, key=jump.get)
    for d_ in d26:
        rows.append(row(T10, "eia930:US48", "demand_mwh", du.loc[d_].ts_utc, du.loc[d_].value, "day", d_))
    for k, d_ in (("up_a", ja), ("up_b", jb), ("dn_a", da), ("dn_b", db)):
        rows.append(row(T10, "eia930:US48", "demand_mwh", du.loc[d_].ts_utc, du.loc[d_].value, k, d_))
    spec = [["mean", "mean_day", "day"], ["count", "n_days", "day"], ["val", "up_a", "up_a"], ["val", "up_b", "up_b"], ["diff", "up", "up_b", "up_a"], ["pct", "up_pct", "up_b", "up_a"],
            ["val", "dn_a", "dn_a"], ["val", "dn_b", "dn_b"], ["diff", "dn", "dn_b", "dn_a"], ["pct", "dn_pct", "dn_b", "dn_a"], ["max", "max_day", "day"], ["argmax", "max_day_at", "day"]]
    f = answer("q321", "What was the biggest jump in the lower 48's electricity use from one day to the next in 2026, and when was it?", "", spec, rows, [T10],
               f"EIA-930 daily demand of the lower 48 states (US48, Eastern-time days), MWh, 1 January to {last_day} 2026; only pairs of days held one after the other. The tables give the jump, not "
               "its cause: a cold front, a heat wave or the end of a weekend or holiday all move it, and the weekday of each day is given beside.")
    g = A["q321"]["figures"]
    ab = [abs(v) for v in jump.values()]
    g.update({"up_from": ja, "up_to": jb, "up_from_weekday": pd.Timestamp(ja).day_name(), "up_to_weekday": pd.Timestamp(jb).day_name(),
              "dn_from": da, "dn_to": db, "dn_from_weekday": pd.Timestamp(da).day_name(), "dn_to_weekday": pd.Timestamp(db).day_name(),
              "mean_abs_change": sum(ab) / len(ab), "median_abs_change": median(ab), "n_pairs": len(pairs),
              "top5_jumps": {f"{a} to {b}": jump[(a, b)] for a, b in sorted(jump, key=lambda k: -jump[k])[:5]}})
    g["up_over_mean_abs"] = f["up"] / g["mean_abs_change"]
    A["q321"]["sentence"] = (f"From {g['up_from_weekday']} {ja} to {g['up_to_weekday']} {jb}: the lower 48 used {f['up'] / 1e6:.2f} million MWh more ({f['up_pct']:+.1f}%), "
                             f"{g['up_over_mean_abs']:.1f} times the average change from one day to the next ({g['mean_abs_change'] / 1e6:.2f} million). "
                             f"The biggest fall was from {g['dn_from_weekday']} {da} to {g['dn_to_weekday']} {db} ({f['dn_pct']:+.1f}%).")

    # ---------------- q322: last winter's busiest day against every winter held
    rows = []; spec = []; wins = []
    for y in range(2019, 2027):
        ds = [d_ for d_ in du.index if (d_[:7] in (f"{y - 1}-12", f"{y}-01", f"{y}-02"))]
        full = all(f"{y - 1}-12-{k:02d}" in du.index for k in range(1, 32))
        for d_ in ds:
            rows.append(row(T10, "eia930:US48", "demand_mwh", du.loc[d_].ts_utc, du.loc[d_].value, f"w{y}", d_))
        spec += [["max", f"wmax_{y}", f"w{y}"], ["argmax", f"wmax_at_{y}", f"w{y}"], ["count", f"wn_{y}", f"w{y}"]]
        wins.append((y, full))
    for y in range(2019, 2027):
        ds = [d_ for d_ in du.index if d_[:7] in (f"{y}-06", f"{y}-07", f"{y}-08")]
        for d_ in ds:
            rows.append(row(T10, "eia930:US48", "demand_mwh", du.loc[d_].ts_utc, du.loc[d_].value, f"s{y}", d_))
        spec += [["max", f"smax_{y}", f"s{y}"], ["argmax", f"smax_at_{y}", f"s{y}"]]
    spec += [["pct", "w2026_vs_s2025", "wmax_2026", "smax_2025"], ["pct", "w2026_vs_w2025", "wmax_2026", "wmax_2025"]]
    f = answer("q322", "Was last winter's busiest day the busiest winter day the lower 48 has had?", "", spec, rows, [T10],
               "EIA-930 daily demand of the lower 48 states (US48, Eastern-time days), MWh. A winter is December to February and is named by its January (winter 2026: December 2025 to "
               "February 2026). The table begins on 1 January 2019, so winter 2019 lacks its December. Summers are June to August. Weather drives each winter's peak more than any trend.")
    g = A["q322"]["figures"]
    ws = [y for y, full in wins if full]
    rk = sorted(ws, key=lambda y: -f[f"wmax_{y}"])
    g.update({"winters_full": ",".join(map(str, ws)), "rank_winters": ",".join(map(str, rk)), "w2026_rank": rk.index(2026) + 1,
              "w2026_day_weekday": pd.Timestamp(f["wmax_at_2026"]).day_name(), "n_winters_full": len(ws),
              "w2026_over_s2025_any": f["wmax_2026"] > f["smax_2025"]})
    A["q322"]["sentence"] = ((f"Yes: " if rk[0] == 2026 else f"No: ") + f"last winter's busiest day, {g['w2026_day_weekday']} {f['wmax_at_2026']}, used {f['wmax_2026'] / 1e6:.2f} million MWh, "
                             f"rank {g['w2026_rank']} of the {len(ws)} full winters held (2020 to 2026)" + (f"; the busiest was winter {rk[0]} ({f[f'wmax_{rk[0]}'] / 1e6:.2f} million, {f[f'wmax_at_{rk[0]}']})" if rk[0] != 2026 else "")
                             + f". It was {f['w2026_vs_w2025']:+.1f}% on winter 2025's busiest day and {f['w2026_vs_s2025']:+.1f}% on summer 2025's ({f['smax_2025'] / 1e6:.2f} million).")

    # ---------------- q323: days the sun beat coal across the lower 48
    T13 = "eia930_region_fuel_hourly"
    lo = pd.Timestamp("2025-01-01", tz=ET).tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ")
    hi = (pd.Timestamp(last_day, tz=ET)).tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ")
    parts = []
    for ch in read(T13, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        parts.append(ch[(ch.ts_utc >= lo) & (ch.ts_utc < hi) & ch.variable.isin(["net_generation_solar_mw", "net_generation_coal_mw"])])
    rf = pd.concat(parts).drop_duplicates(["entity", "variable", "ts_utc"])
    rf["day"] = eday(rf.ts_utc)
    cnt = rf.groupby(["entity", "day", "variable"]).size().unstack(fill_value=0)
    okd = cnt[(cnt.get("net_generation_solar_mw", 0) == 24) & (cnt.get("net_generation_coal_mw", 0) == 24)].reset_index()[["entity", "day"]]
    nreg = rf.entity.nunique()
    cnt_r = okd.groupby("day").size()
    fulldays = sorted(d_ for d_, n_ in cnt_r.items() if n_ == nreg)
    ds = rf[rf.day.isin(fulldays)].groupby(["entity", "variable", "day"]).value.sum().reset_index()
    rows = []; spec = []
    for r in ds.itertuples():
        fu = "sun" if "solar" in r.variable else "coal"
        rows.append(row(T13, r.entity, "day_sum_" + r.variable.replace("_mw", "_mwh"), r.day + "T00:00:00Z", r.value, f"{fu}{r.day[:4]}", f"{r.day}; {r.entity}"))
    for y in ("2025", "2026"):
        spec += [["sum", f"sun_{y}", f"sun{y}"], ["sum", f"coal_{y}", f"coal{y}"], ["ratio", f"sun_over_coal_{y}", f"sun_{y}", f"coal_{y}"]]
    f = answer("q323", "On how many days of 2026 did the sun make more electricity than coal across the lower 48, against 2025?", "", spec, rows, [T13],
               f"EIA-930 hourly generation by fuel, the {nreg} regions of the lower 48, summed by Eastern-time day; a day counts only when every region holds all 24 hours of both solar and coal "
               f"({len(fulldays)} days of 1 January 2025 to {last_day} 2026). EIA-930's solar is utility-scale: rooftop panels are not in it, so the sun's count is a floor.")
    g = A["q323"]["figures"]
    tot = {}
    for x in rows:
        d_ = x["label"].split("; ")[0]; k = "sun" if x["role"].startswith("sun") else "coal"
        tot.setdefault(d_, {"sun": 0.0, "coal": 0.0})[k] += x["value"]
    for y in ("2025", "2026"):
        dy = [d_ for d_ in tot if d_[:4] == y]
        win = sorted(d_ for d_ in dy if tot[d_]["sun"] > tot[d_]["coal"])
        g[f"n_days_{y}"] = len(dy); g[f"n_sun_wins_{y}"] = len(win)
        g[f"first_win_{y}"] = win[0] if win else ""; g[f"last_win_{y}"] = win[-1] if win else ""
        g[f"wins_by_month_{y}"] = {m_: sum(1 for d_ in win if d_[:7] == m_) for m_ in sorted(set(d_[:7] for d_ in dy))}
    g["best_day_sun_over_coal"] = max(tot, key=lambda d_: tot[d_]["sun"] / tot[d_]["coal"]); g["best_ratio"] = tot[g["best_day_sun_over_coal"]]["sun"] / tot[g["best_day_sun_over_coal"]]["coal"]
    nn = lambda n_: "none" if n_ == 0 else f"{n_}"
    A["q323"]["sentence"] = (f"On {nn(g['n_sun_wins_2026'])} of the {g['n_days_2026']} days of 2026 held to {last_day} the sun made more electricity than coal across the lower 48, and on {nn(g['n_sun_wins_2025'])} of the {g['n_days_2025']} days of 2025 held, counting only big solar farms. "
                             f"Over the days held, the sun made {f['sun_over_coal_2026'] * 100:.0f}% of coal's output in 2026, {f['sun_over_coal_2025'] * 100:.0f}% in 2025; its best day, {g['best_day_sun_over_coal']}, {g['best_ratio'] * 100:.0f}%.")

    # ---------------- q324: the country's oil use against every year held
    T14, T15 = "eia_world_oil_gas_annual", "eia_product_supplied_monthly"
    wo = read(T14, usecols=["entity", "variable", "ts_utc", "value", "node", "unit", "x_area"])
    wo = wo.assign(y=wo.ts_utc.str[:4], c=wo.entity.str.split(":").str[1], p=wo.entity.str.split(":").str[2])
    uo = wo[(wo.c == "USA") & (wo.p == "5") & (wo.variable == "consumption") & (wo.unit == "kbbl/d")].drop_duplicates("y").set_index("y").sort_index()
    rows = []; spec = []
    for y, r in uo.iterrows():
        rows.append(row(T14, r.entity, "consumption", r.ts_utc, r.value, "yr", y))
    spec = [["max", "peak", "yr"], ["argmax", "peak_year", "yr"], ["min", "low", "yr"], ["argmin", "low_year", "yr"]]
    ylast = uo.index.max()
    rows.append(row(T14, uo.loc[ylast].entity, "consumption", uo.loc[ylast].ts_utc, uo.loc[ylast].value, "last", ylast))
    spec += [["val", "last", "last"], ["pct", "last_vs_peak", "last", "peak"]]
    ps = read(T15, usecols=["entity", "variable", "ts_utc", "value"])
    ps = ps.assign(m=ps.ts_utc.str[:7]).drop_duplicates(["entity", "m"])
    tt = ps[ps.entity == "eia_product_supplied:MTTUPUS1"].set_index("m").sort_index()
    lm = tt.index.max(); k_ = int(lm[5:])
    for y in range(2017, 2027):
        for mi in range(1, k_ + 1):
            m_ = f"{y}-{mi:02d}"
            rows.append(row(T15, "eia_product_supplied:MTTUPUS1", "product_supplied", tt.loc[m_].ts_utc, tt.loc[m_].value, f"ytd{y}", m_))
        spec += [["sum", f"ytd_kbbl_{y}", f"ytd{y}"], ["scale", f"ytd_kbd_{y}", f"ytd_kbbl_{y}", 1 / sum(ndays(f"{y}-{mi:02d}") for mi in range(1, k_ + 1))]]
    for y in range(2017, 2026):
        spec += [["pct", f"ytd_2026_vs_{y}", "ytd_kbd_2026", f"ytd_kbd_{y}"]]
    f = answer("q324", "Did Americans burn more oil in 2026 than in any year before?", "", spec, rows, [T14, T15],
               f"Years: EIA International Energy Statistics, the US's consumption of petroleum and other liquids (product 5), thousand barrels a day, {uo.index.min()} to {ylast}. 2026: EIA's "
               f"product supplied of crude oil and petroleum products (MTTUPUS1), January to {MON[k_ - 1]} of each year 2017 to 2026, thousand barrels over the days of those months. "
               "Product supplied is EIA's measure of use; the two series are close but not the same, so 2026 is set only against the same months of earlier years in the second.")
    g = A["q324"]["figures"]
    ytd = {y: f[f"ytd_kbd_{y}"] for y in range(2017, 2027)}
    g.update({"ytd_rank_2026": 1 + sum(1 for y in range(2017, 2026) if ytd[y] > ytd[2026]), "ytd_best_year": max(ytd, key=ytd.get), "ytd_months": f"January to {MON[k_ - 1]}",
              "first_year": uo.index.min(), "last_year": ylast})
    A["q324"]["sentence"] = (f"No: the most was {f['peak_year']}, {f['peak']:,.0f} thousand barrels a day; {ylast} was {f['last']:,.0f} ({f['last_vs_peak']:+.1f}%). "
                             f"From January to {MON[k_ - 1]} 2026 the country used {ytd[2026]:,.0f} thousand barrels a day, rank {g['ytd_rank_2026']} of those months in 2017 to 2026 "
                             f"({f['ytd_2026_vs_2025']:+.2f}% on 2025, {f['ytd_2026_vs_2019']:+.1f}% on 2019); the most of those months was {g['ytd_best_year']}.")

    # ---------------- q325: asphalt in December against summer
    ap = ps[ps.entity == "eia_product_supplied:MAPUPUS1"].set_index("m").sort_index()
    rows = []; spec = []
    yfull = [y for y in range(2017, 2026) if all(m_ in ap.index for m_ in mm12(y))]
    for y in yfull:
        for m_ in mm12(y):
            rows.append(row(T15, "eia_product_supplied:MAPUPUS1", "product_supplied", ap.loc[m_].ts_utc, ap.loc[m_].value, f"m{m_[5:]}", m_))
    for mi in range(1, 13):
        spec += [["sum", f"kbbl_m{mi:02d}", f"m{mi:02d}"]]
    f = answer("q325", "Does road work stop in winter: how much less asphalt does the country use in December than in summer?", "", spec, rows, [T15],
               f"EIA product supplied of asphalt and road oil (MAPUPUS1), thousand barrels a month, {yfull[0]} to {yfull[-1]}; each calendar month's total over those years, divided by its days, "
               "gives its average day. Product supplied is what leaves the refineries and terminals, not what is laid that day.")
    g = A["q325"]["figures"]
    dd = {mi: sum(ndays(f"{y}-{mi:02d}") for y in yfull) for mi in range(1, 13)}
    rate = {mi: f[f"kbbl_m{mi:02d}"] / dd[mi] for mi in range(1, 13)}
    top = max(rate, key=rate.get); low = min(rate, key=rate.get)
    g.update({f"kbd_m{mi:02d}": rate[mi] for mi in range(1, 13)})
    g.update({"top_month": MON[top - 1], "low_month": MON[low - 1], "dec_vs_top_pct": (rate[12] / rate[top] - 1) * 100, "jan_vs_top_pct": (rate[1] / rate[top] - 1) * 100,
              "years": f"{yfull[0]} to {yfull[-1]}"})
    yr12 = {}
    for y in yfull:
        dec = ap.loc[f"{y}-12"].value / 31; mx = max(ap.loc[m_].value / ndays(m_) for m_ in mm12(y))
        yr12[y] = (dec / mx - 1) * 100
    g["dec_vs_year_top_by_year"] = yr12
    A["q325"]["sentence"] = (f"Mostly, yes: from {yfull[0]} to {yfull[-1]} the country used {rate[12]:.0f} thousand barrels of asphalt and road oil a day in December, {g['dec_vs_top_pct']:+.0f}% "
                             f"on {MON[top - 1]}, the busiest month ({rate[top]:.0f}); the least was {MON[low - 1]} ({rate[low]:.0f}, {g['jan_vs_top_pct'] if low == 1 else (rate[low] / rate[top] - 1) * 100:+.0f}%).")

    # ================= BS. When the power goes out
    T24 = "eia861_utility_reliability"
    rl = read(T24, usecols=["entity", "variable", "ts_utc", "value", "node", "x_state", "x_ownership"])
    yr_ = rl.ts_utc.str[:4].max()
    rl = rl[rl.ts_utc.str.startswith(yr_) & rl.variable.isin(["ieee_customers", "ieee_saidi_with_med", "ieee_saidi_without_med", "ieee_saifi_with_med", "ieee_saifi_without_med"])]
    pv = rl.pivot_table(index=["entity", "node", "x_state", "x_ownership"], columns="variable", values="value", aggfunc="first").reset_index()
    pv = pv[pv.x_state.isin(STATES) & (pv.ieee_customers > 0)]

    def wmean(df, v):
        d_ = df[df[v].notna()]
        return (d_[v] * d_.ieee_customers).sum() / d_.ieee_customers.sum(), d_.ieee_customers.sum(), len(d_)

    # ---------------- q326: how much of the time without power comes from big storms
    both = pv[pv.ieee_saidi_with_med.notna() & pv.ieee_saidi_without_med.notna()]
    rows = []
    for r in both.itertuples():
        for v in ("ieee_customers", "ieee_saidi_with_med", "ieee_saidi_without_med"):
            rows.append(row(T24, r.entity, v, f"{yr_}-01-01T00:00:00Z", getattr(r, v), {"ieee_customers": "cust", "ieee_saidi_with_med": "with", "ieee_saidi_without_med": "wo"}[v], f"{r.node}; {r.x_state}"))
    spec = [["sum", "customers", "cust"], ["count", "n_utilities", "cust"]]
    f = answer("q326", "Of the hours a home spends without power in a year, how many come from big storms?", "", spec, rows, [T24],
               f"EIA-861 reliability, {yr_}, the IEEE standard: SAIDI, a customer's minutes without power in the year, with major event days and without. A major event day is a day of "
               "outages far above the utility's usual (by the IEEE 2.5-beta rule): mostly big storms, but the rule counts any such day. Each utility's service in a state is weighted by its customers; "
               "only utilities that report both figures are in it. All customers, not homes alone.")
    g = A["q326"]["figures"]
    w_, cu, n_ = wmean(both, "ieee_saidi_with_med"); wo_, _, _ = wmean(both, "ieee_saidi_without_med")
    g.update({"saidi_with_h": w_ / 60, "saidi_without_h": wo_ / 60, "storm_h": (w_ - wo_) / 60, "storm_share_pct": (1 - wo_ / w_) * 100})
    sts = {}
    for s_ in STATES:
        b_ = both[both.x_state == s_]
        if b_.ieee_customers.sum() > 0:
            a1, _, _ = wmean(b_, "ieee_saidi_with_med"); a2, _, _ = wmean(b_, "ieee_saidi_without_med")
            sts[s_] = (a1 / 60, a2 / 60, (1 - a2 / a1) * 100 if a1 > 0 else 0.0)
    g["by_state_with_without_share"] = sts
    rk = sorted(sts, key=lambda s_: -sts[s_][2])
    g["top_states_storm_share"] = rk[:5]; g["low_states_storm_share"] = rk[-5:]
    g["n_states_storm_majority"] = sum(1 for s_ in sts if sts[s_][2] > 50)
    A["q326"]["sentence"] = (f"In {yr_} the average customer was without power for {g['saidi_with_h']:.1f} hours; {g['storm_h']:.1f} of them ({g['storm_share_pct']:.0f}%) fell on major event days, "
                             f"mostly big storms, and {g['saidi_without_h']:.1f} on ordinary days. Major event days were more than half the hours in {g['n_states_storm_majority']} of {len(sts)} states; "
                             f"the largest share {rk[0]} ({sts[rk[0]][2]:.0f}%).")

    # ---------------- q327: how many times the power goes out, by state
    sf = pv[pv.ieee_saifi_with_med.notna()]
    rows = []
    for r in sf.itertuples():
        rows.append(row(T24, r.entity, "ieee_saifi_with_med", f"{yr_}-01-01T00:00:00Z", r.ieee_saifi_with_med, f"saifi_{r.x_state}", r.node))
        rows.append(row(T24, r.entity, "ieee_customers", f"{yr_}-01-01T00:00:00Z", r.ieee_customers, f"cust_{r.x_state}", r.node))
    spec = [["count", f"n_{s_}", f"cust_{s_}"] for s_ in STATES if (sf.x_state == s_).any()]
    f = answer("q327", "How many times a year does the average customer's power go out, state by state?", "", spec, rows, [T24],
               f"EIA-861 reliability, {yr_}, the IEEE standard: SAIFI, the number of sustained outages (more than five minutes) the average customer had in the year, major event days included. "
               "Each utility's service in a state is weighted by its customers; utilities that do not report by the IEEE standard are not in it. All customers, not homes alone.")
    g = A["q327"]["figures"]
    st_ = {}
    for s_ in STATES:
        b_ = sf[sf.x_state == s_]
        if len(b_):
            st_[s_] = wmean(b_, "ieee_saifi_with_med")[0]
    usf = wmean(sf, "ieee_saifi_with_med")[0]
    rk = sorted(st_, key=lambda s_: -st_[s_])
    g.update({"saifi_by_state": st_, "saifi_us": usf, "rank": ",".join(rk), "n_states": len(st_), "n_over_2": sum(1 for s_ in st_ if st_[s_] > 2), "n_under_1": sum(1 for s_ in st_ if st_[s_] < 1)})
    A["q327"]["sentence"] = (f"In {yr_} the average customer's power went out {usf:.1f} times; most in {rk[0]} ({st_[rk[0]]:.1f}), {rk[1]} ({st_[rk[1]]:.1f}) and {rk[2]} ({st_[rk[2]]:.1f}), "
                             f"least in {rk[-1]} ({st_[rk[-1]]:.1f}) and {rk[-2]} ({st_[rk[-2]]:.1f}). In {g['n_over_2']} states it was more than twice, in {g['n_under_1']} less than once.")

    # ---------------- q328: co-op homes' hours without power against investor-owned utilities'
    OWN = {"Investor Owned": "iou", "Cooperative": "coop"}
    ow = pv[pv.x_ownership.isin(OWN) & pv.ieee_saidi_with_med.notna()]
    rows = []
    for r in ow.itertuples():
        k = OWN[r.x_ownership]
        rows.append(row(T24, r.entity, "ieee_saidi_with_med", f"{yr_}-01-01T00:00:00Z", r.ieee_saidi_with_med, f"saidi_{k}", f"{r.node}; {r.x_state}"))
        rows.append(row(T24, r.entity, "ieee_customers", f"{yr_}-01-01T00:00:00Z", r.ieee_customers, f"cust_{k}", f"{r.node}; {r.x_state}"))
        if pd.notna(r.ieee_saidi_without_med):
            rows.append(row(T24, r.entity, "ieee_saidi_without_med", f"{yr_}-01-01T00:00:00Z", r.ieee_saidi_without_med, f"wo_{k}", f"{r.node}; {r.x_state}"))
    spec = [["count", "n_coop", "cust_coop"], ["count", "n_iou", "cust_iou"], ["sum", "cust_coop", "cust_coop"], ["sum", "cust_iou", "cust_iou"]]
    rla = read(T24, usecols=["entity", "variable", "ts_utc", "value", "node", "x_state", "x_ownership"])
    rla = rla[rla.variable.isin(["ieee_customers", "ieee_saidi_with_med", "ieee_saidi_without_med"]) & rla.x_ownership.isin(OWN) & rla.x_state.isin(STATES)]
    pva = rla.assign(y=rla.ts_utc.str[:4]).pivot_table(index=["entity", "node", "x_state", "x_ownership", "y"], columns="variable", values="value", aggfunc="first").reset_index()
    pva = pva[pva.ieee_customers > 0]
    YRS28 = sorted(pva.y.unique())
    for r in pva.itertuples():
        k = OWN[r.x_ownership]
        for v in ("ieee_customers", "ieee_saidi_with_med", "ieee_saidi_without_med"):
            if pd.notna(getattr(r, v)):
                rows.append(row(T24, r.entity, v, f"{r.y}-01-01T00:00:00Z", getattr(r, v), f"yr_{v[5:]}_{k}_{r.y}", f"{r.node}; {r.x_state}"))
    f = answer("q328", "Do homes of a co-op spend longer without power than homes of investor-owned utilities?", "", spec, rows, [T24],
               f"EIA-861 reliability, {yr_}, the IEEE standard: SAIDI with and without major event days, co-ops against investor-owned utilities, each utility's service in a state weighted "
               "by its customers. All customers, not homes alone; co-ops serve mostly homes and farms. The national figures mix states; the comparison that holds is within each state with both.")
    g = A["q328"]["figures"]
    for k in OWN.values():
        d_ = ow[ow.x_ownership.map(OWN) == k]
        g[f"saidi_with_h_{k}"] = wmean(d_, "ieee_saidi_with_med")[0] / 60
        g[f"saidi_without_h_{k}"] = wmean(d_[d_.ieee_saidi_without_med.notna()], "ieee_saidi_without_med")[0] / 60
    bs = {}
    for s_ in STATES:
        a = ow[(ow.x_state == s_) & (ow.x_ownership == "Cooperative")]; b = ow[(ow.x_state == s_) & (ow.x_ownership == "Investor Owned")]
        if len(a) and len(b):
            bs[s_] = (wmean(a, "ieee_saidi_with_med")[0] / 60, wmean(b, "ieee_saidi_with_med")[0] / 60)
    g["by_state_coop_iou_h"] = bs; g["n_states_both"] = len(bs); g["n_states_coop_longer"] = sum(1 for s_ in bs if bs[s_][0] > bs[s_][1])
    g["median_state_gap_h"] = median([bs[s_][0] - bs[s_][1] for s_ in bs])
    bo = {}
    for s_ in STATES:
        a_ = ow[(ow.x_state == s_) & (ow.x_ownership == "Cooperative") & ow.ieee_saidi_without_med.notna()]
        b_ = ow[(ow.x_state == s_) & (ow.x_ownership == "Investor Owned") & ow.ieee_saidi_without_med.notna()]
        if len(a_) and len(b_):
            bo[s_] = (wmean(a_, "ieee_saidi_without_med")[0] / 60, wmean(b_, "ieee_saidi_without_med")[0] / 60)
    g["by_state_coop_iou_ordinary_h"] = bo; g["n_states_both_ordinary"] = len(bo); g["n_states_coop_longer_ordinary"] = sum(1 for s_ in bo if bo[s_][0] > bo[s_][1])
    by_y = {}
    for y in YRS28:
        for o, k in OWN.items():
            d_ = pva[(pva.y == y) & (pva.x_ownership == o)]
            w1 = d_[d_.ieee_saidi_with_med.notna()]; w2 = d_[d_.ieee_saidi_without_med.notna()]
            by_y[f"{k}_{y}"] = ((w1.ieee_saidi_with_med * w1.ieee_customers).sum() / w1.ieee_customers.sum() / 60,
                                (w2.ieee_saidi_without_med * w2.ieee_customers).sum() / w2.ieee_customers.sum() / 60)
    g["by_year_with_without_h"] = by_y; g["years"] = ",".join(YRS28)
    g["n_years_coop_longer_ordinary"] = sum(1 for y in YRS28 if by_y[f"coop_{y}"][1] > by_y[f"iou_{y}"][1])
    g["n_years_coop_longer_with"] = sum(1 for y in YRS28 if by_y[f"coop_{y}"][0] > by_y[f"iou_{y}"][0])
    A["q328"]["sentence"] = (f"Yes, mostly: in {yr_} a co-op customer was without power {g['saidi_with_h_coop']:.1f} hours on average, an investor-owned utility's {g['saidi_with_h_iou']:.1f} "
                             f"({g['saidi_without_h_coop']:.1f} against {g['saidi_without_h_iou']:.1f} without major event days). Within the {len(bs)} states with both, co-op customers waited longer in "
                             f"{g['n_states_coop_longer']}; the middle state's gap {g['median_state_gap_h']:+.1f} hours.")

    # ================= BT. Who sells the power, and who buys it
    T19 = "eia861_utility_sales"
    us_ = read(T19, usecols=["entity", "variable", "ts_utc", "value", "node", "x_utility_number", "x_state", "x_part", "x_service_type", "x_ownership"])
    u25 = us_[us_.ts_utc.str.startswith("2025") & us_.variable.str.startswith("residential_")].copy()
    W = u25.pivot_table(index=["entity", "node", "x_utility_number", "x_state", "x_part", "x_service_type", "x_ownership"], columns="variable", values="value", aggfunc="first").reset_index()

    # ---------------- q329: how many companies sell to homes, and how small
    sel = W[W.x_service_type.isin(["Bundled", "Energy"]) & (W.residential_customers > 0)]
    rows = []
    for r in sel.itertuples():
        rows.append(row(T19, r.entity, "residential_customers", "2025-01-01T00:00:00Z", r.residential_customers, "cust", f"{r.node}; {r.x_state}; {r.x_service_type}; {r.x_ownership}; {r.x_utility_number}"))
    spec = [["sum", "homes", "cust"], ["count", "n_rows", "cust"]]
    f = answer("q329", "How many different companies sell electricity to American homes, and how many of them serve fewer than 1,000 homes?", "", spec, rows, [T19],
               "EIA-861, 2025, residential customers of every seller of electricity to homes: utilities on full (bundled) service and retail suppliers (energy only). A company is a utility number; "
               "one serving several states is counted once, its homes added up. EIA's imputed rows are not held, so small utilities whose figures EIA estimated are missing and the count is a floor. Delivery-only service is left out, since it sells no power, so a home with a supplier is counted once. A customer is an account.")
    g = A["q329"]["figures"]
    byu = {}
    for r in sel.itertuples():
        b_ = byu.setdefault(r.x_utility_number, {"homes": 0.0, "own": r.x_ownership, "name": r.node, "states": set()})
        b_["homes"] += r.residential_customers; b_["states"].add(r.x_state)
    hm = sorted(byu.values(), key=lambda b_: -b_["homes"])
    small = [b_ for b_ in hm if b_["homes"] < 1000]
    own_n = {}
    for b_ in hm:
        own_n[b_["own"]] = own_n.get(b_["own"], 0) + 1
    g.update({"n_companies": len(hm), "n_under_1000": len(small), "homes_in_under_1000": sum(b_["homes"] for b_ in small),
              "n_by_ownership": own_n, "largest": hm[0]["name"], "largest_homes": hm[0]["homes"], "top10_share_pct": sum(b_["homes"] for b_ in hm[:10]) / f["homes"] * 100,
              "smallest_homes": hm[-1]["homes"], "n_under_1000_by_ownership": {o: sum(1 for b_ in small if b_["own"] == o) for o in own_n}})
    A["q329"]["sentence"] = (f"At least {len(hm):,} companies sold electricity to American homes in 2025 (EIA's imputed small utilities are not held), and {len(small):,} of those held served fewer than 1,000 homes; together those had "
                             f"{g['homes_in_under_1000']:,.0f} of the {f['homes'] / 1e6:.0f} million home accounts. The largest, {hm[0]['name']}, had {hm[0]['homes'] / 1e6:.1f} million; the ten largest "
                             f"{g['top10_share_pct']:.0f}%.")

    # ---------------- q330: which utility's homes use the most
    bu0 = W[(W.x_service_type == "Bundled") & (W.x_part == "A") & (W.residential_sales > 0) & (W.residential_customers > 0)]
    big_ = bu0.groupby(["x_utility_number", "x_state"]).residential_customers.sum()
    big_ = set(big_[big_ >= 10000].index)
    bu = bu0[[(r.x_utility_number, r.x_state) in big_ for r in bu0.itertuples()]]
    rows = []; spec = []
    for r in bu.itertuples():
        rows.append(row(T19, r.entity, "residential_sales", "2025-01-01T00:00:00Z", r.residential_sales, f"s_{r.x_utility_number}_{r.x_state}", f"{r.node}; {r.x_state}; {r.x_ownership}"))
        rows.append(row(T19, r.entity, "residential_customers", "2025-01-01T00:00:00Z", r.residential_customers, f"c_{r.x_utility_number}_{r.x_state}", f"{r.node}; {r.x_state}; {r.x_ownership}"))
        rows.append(row(T19, r.entity, "residential_sales", "2025-01-01T00:00:00Z", r.residential_sales, "s_all", f"{r.node}; {r.x_state}"))
        rows.append(row(T19, r.entity, "residential_customers", "2025-01-01T00:00:00Z", r.residential_customers, "c_all", f"{r.node}; {r.x_state}"))
    for k in sorted(set(f"{u}_{s_}" for u, s_ in big_)):
        spec += [["sum", f"s_{k}", f"s_{k}"], ["sum", f"c_{k}", f"c_{k}"], ["ratio", f"mwh_home_{k}", f"s_{k}", f"c_{k}"]]
    spec += [["sum", "s_all", "s_all"], ["sum", "c_all", "c_all"], ["ratio", "mwh_home_all", "s_all", "c_all"]]
    f = answer("q330", "Which utility's homes use the most electricity each, and which the least?", "", spec, rows, [T19],
               "EIA-861, 2025, residential, full (bundled) service: each utility's home sales over its home accounts, in each state it serves (its balancing areas added up), among those with at least 10,000 homes. "
               "Bought from the utility: rooftop panels' own power is not in it. A home is an account.")
    g = A["q330"]["figures"]
    import re
    nm = {f"{r.x_utility_number}_{r.x_state}": re.sub(r"\s*-?\s*\([A-Z]{2}\)\s*$", "", r.node).strip() + f" ({r.x_state})" for r in bu.itertuples()}
    rk = sorted(nm, key=lambda k: -f[f"mwh_home_{k}"])
    g.update({"n": len(rk), "top5": {nm[k]: f[f"mwh_home_{k}"] for k in rk[:5]}, "bottom5": {nm[k]: f[f"mwh_home_{k}"] for k in rk[-5:]},
              "top_over_bottom": f[f"mwh_home_{rk[0]}"] / f[f"mwh_home_{rk[-1]}"]})
    A["q330"]["sentence"] = (f"Of the {len(rk)} utilities' services with at least 10,000 homes in 2025, the homes of {nm[rk[0]]} bought the most electricity each, {f[f'mwh_home_{rk[0]}']:.1f} MWh in the year, "
                             f"then {nm[rk[1]]} ({f[f'mwh_home_{rk[1]}']:.1f}); the least {nm[rk[-1]]} ({f[f'mwh_home_{rk[-1]}']:.1f}), {g['top_over_bottom']:.1f} times less. All of them: {f['mwh_home_all']:.1f}.")

    # ---------------- q331: factories' electricity, 2026 against 2025
    lm26 = max(m_ for (s_, sec, m_) in SAL if s_ == "US" and sec == "IND" and m_[:4] == "2026")
    kk = int(lm26[5:])
    rows = []; spec = []
    ist = [s_ for s_ in STATES + ["US"] if all((s_, "IND", f"{y}-{mi:02d}") in SAL for y in (2025, 2026) for mi in range(1, kk + 1))]
    for s_ in ist:
        for y in (2025, 2026):
            for mi in range(1, kk + 1):
                r = SAL[(s_, "IND", f"{y}-{mi:02d}")]
                rows.append(row(T1, r.entity, "retail_sales", r.ts_utc, r.value, f"i_{s_}_{y}", f"{y}-{mi:02d}"))
            spec += [["sum", f"i_{s_}_{y}", f"i_{s_}_{y}"]]
        spec += [["pct", f"pct_{s_}", f"i_{s_}_2026", f"i_{s_}_2025"], ["diff", f"diff_{s_}", f"i_{s_}_2026", f"i_{s_}_2025"]]
    for sec in ("RES", "COM"):
        for y in (2025, 2026):
            for mi in range(1, kk + 1):
                r = SAL[("US", sec, f"{y}-{mi:02d}")]
                rows.append(row(T1, r.entity, "retail_sales", r.ts_utc, r.value, f"{sec.lower()}_{y}", f"{y}-{mi:02d}"))
            spec += [["sum", f"{sec.lower()}_{y}", f"{sec.lower()}_{y}"]]
        spec += [["pct", f"pct_{sec.lower()}", f"{sec.lower()}_2026", f"{sec.lower()}_2025"]]
    f = answer("q331", "Did American factories buy more electricity in 2026 than in 2025, and in which states most?", "", spec, rows, [T1],
               f"EIA-861M, retail sales to the industrial sector (factories, mines, and some large data centers that utilities bill as industrial), MWh, January to {MON[kk - 1]} of 2025 and 2026, by state. "
               "Power a factory makes itself is not counted. The tables do not say which plants are new.")
    g = A["q331"]["figures"]
    s8 = [s_ for s_ in ist if s_ != "US"]
    rk = sorted(s8, key=lambda s_: -f[f"diff_{s_}"]); rp = sorted(s8, key=lambda s_: -f[f"pct_{s_}"])
    g.update({"rank_by_mwh": ",".join(rk), "rank_by_pct": ",".join(rp), "n_states": len(s8), "n_up": sum(1 for s_ in s8 if f[f"pct_{s_}"] > 0), "months": f"January to {MON[kk - 1]}"})
    A["q331"]["sentence"] = (f"Yes, a little: from January to {MON[kk - 1]} 2026 factories bought {f['pct_US']:.1f}% more electricity than in the same months of 2025 ({f['diff_US'] / 1e6:+.1f} million MWh), "
                             f"against {f['pct_res']:+.1f}% for homes and {f['pct_com']:+.1f}% for businesses. Most in {rk[0]} ({f[f'diff_{rk[0]}'] / 1e6:+.1f} million MWh, {f[f'pct_{rk[0]}']:+.0f}%) and {rk[1]} "
                             f"({f[f'diff_{rk[1]}'] / 1e6:+.1f} million); more in {g['n_up']} of {len(s8)} states.") if f["pct_US"] > 0 else (
                             f"No: from January to {MON[kk - 1]} 2026 factories bought {f['pct_US']:+.1f}% on the same months of 2025, against {f['pct_res']:+.1f}% for homes and {f['pct_com']:+.1f}% for businesses; "
                             f"more in {g['n_up']} of {len(s8)} states, most in {rk[0]} ({f[f'diff_{rk[0]}'] / 1e6:+.1f} million MWh).")

    # ---------------- q332 and q333: natural gas, the pipelines and the seasons
    T12 = "eia_gas_consumption_state_monthly"
    gc = read(T12, usecols=["entity", "variable", "ts_utc", "value"])
    gc = gc[gc.entity.str.endswith(":NUS")].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates(["variable", "m"])
    G = {(r.variable, r.m): r for r in gc.itertuples()}
    gy = max(int(m_[:4]) for (v, m_) in G if v == "consumption_total" and all(("consumption_total", f"{m_[:4]}-{mi:02d}") in G for mi in range(1, 13)))
    rows = []; spec = []
    VS = ["consumption_total", "consumption_residential", "consumption_commercial", "consumption_industrial", "consumption_electric_power"]
    for v in VS:
        for m_ in mm12(gy):
            r = G[(v, m_)]
            rows.append(row(T12, r.entity, v, r.ts_utc, r.value, v.replace("consumption_", ""), m_))
        spec += [["sum", v.replace("consumption_", ""), v.replace("consumption_", "")]]
    spec += [["diff", "a", "total", "residential"], ["diff", "b", "a", "commercial"], ["diff", "c", "b", "industrial"], ["diff", "rest", "c", "electric_power"],
             ["share", "rest_share", "rest", "total"], ["share", "rest_vs_res", "rest", "residential"]]
    f = answer("q332", "How much natural gas do the pipelines burn just to move the country's gas?", "", spec, rows, [T12],
               f"Refused as asked: no table of the warehouse holds the gas the pipelines burn apart. eia_gas_consumption_state_monthly holds the country's total and four sectors (homes, businesses, "
               f"industry, power plants); what is left of the total after the four, given here for {gy}, is the gas burned in the fields (lease fuel), in processing plants, by the pipelines and "
               "distribution systems, and as vehicle fuel, together. MMcf.")
    g = A["q332"]["figures"]; g["year"] = gy; g["refused_part"] = "the pipelines' own gas, apart from the fields', the plants' and vehicles'"
    A["q332"]["sentence"] = (f"Refused for the pipelines alone: the warehouse does not hold them apart. What it holds: in {gy} the gas burned in the fields, in processing plants, by the pipelines and as "
                             f"vehicle fuel came together to {f['rest'] / 1e6:.2f} trillion cubic feet, {f['rest_share']:.1f}% of all the gas the country used and {f['rest_vs_res']:.0f}% of what homes burned "
                             f"({f['residential'] / 1e6:.2f} trillion).")
    A["q332"]["note"] = "Refused in part: the pipelines' own gas is not held apart; the figures are the remainder of the total after the four sectors."

    rows = []; spec = []; yrs = []
    for y in range(2002, gy + 1):
        wm = [f"{y - 1}-12", f"{y}-01", f"{y}-02"]; sm = [f"{y}-06", f"{y}-07", f"{y}-08"]
        if not all(("consumption_total", m_) in G for m_ in wm + sm):
            continue
        yrs.append(y)
        for k, ms in (("w", wm), ("s", sm)):
            for m_ in ms:
                r = G[("consumption_total", m_)]
                rows.append(row(T12, r.entity, "consumption_total", r.ts_utc, r.value, f"{k}{y}", m_))
            spec += [["sum", f"{k}_{y}", f"{k}{y}"]]
        for m_ in sm:
            r = G[("consumption_electric_power", m_)]
            rows.append(row(T12, r.entity, "consumption_electric_power", r.ts_utc, r.value, f"ep{y}", m_))
        spec += [["sum", f"ep_{y}", f"ep{y}"], ["ratio", f"s_over_w_{y}", f"s_{y}", f"w_{y}"], ["share", f"ep_share_s_{y}", f"ep_{y}", f"s_{y}"]]
    f = answer("q333", "Does the country now burn more natural gas in summer than in winter, and has that changed since 2010?", "", spec, rows, [T12],
               f"EIA natural gas consumption, the US total, MMcf: winter is December to February (named by its January), summer June to August, {yrs[0]} to {yrs[-1]}. The power plants' part of "
               "summer is given beside. Winter months have 90 or 91 days, summer 92.")
    g = A["q333"]["figures"]
    sw = {y: f[f"s_over_w_{y}"] for y in yrs}
    g.update({"years": f"{yrs[0]} to {yrs[-1]}", "max_ratio_year": max(sw, key=sw.get), "n_summer_more": sum(1 for y in yrs if sw[y] > 1), "summers_more": [y for y in yrs if sw[y] > 1]})
    A["q333"]["sentence"] = (("Not yet" if sw[yrs[-1]] < 1 else "Yes") + f": in {yrs[-1]} summer burned {sw[yrs[-1]] * 100:.0f}% of the gas of winter, against {sw[2010] * 100:.0f}% in 2010 and {sw[yrs[0]] * 100:.0f}% in {yrs[0]}; "
                             f"the power plants took {f[f'ep_share_s_{yrs[-1]}']:.0f}% of summer's gas in {yrs[-1]}, {f['ep_share_s_2010']:.0f}% in 2010. The closest year was {g['max_ratio_year']} ({sw[g['max_ratio_year']] * 100:.0f}%).")

    # ================= BU. The world at the turn of the year
    T22 = "eia_world_electricity_annual"
    we = read(T22, usecols=["entity", "variable", "ts_utc", "value", "node", "x_area"])
    we = we.assign(y=lambda x: x.ts_utc.str[:4], c=lambda x: x.entity.str.split(":").str[1], p=lambda x: x.entity.str.split(":").str[2])
    yw = "2024"
    # ---------------- q334: nuclear's share by country
    gen = we[(we.variable == "generation") & (we.x_area == "country") & (we.y == yw) & we.p.isin(["2", "27"])].drop_duplicates(["entity", "y"])
    tot = gen[gen.p == "2"].set_index("c")
    big = sorted(c for c in tot.index if tot.loc[c].value >= 10e6)
    rows = []; spec = []
    for r in gen[gen.c.isin(big)].itertuples():
        rows.append(row(T22, r.entity, "generation", r.ts_utc, r.value, f"{'all' if r.p == '2' else 'nuc'}_{r.c}", r.node))
    nb = [c for c in big if any(x["role"] == f"nuc_{c}" for x in rows)]
    for c in nb:
        spec += [["val", f"all_{c}", f"all_{c}"], ["val", f"nuc_{c}", f"nuc_{c}"], ["share", f"nuc_share_{c}", f"nuc_{c}", f"all_{c}"]]
    f = answer("q334", "Which country gets the largest share of its electricity from nuclear plants, and is it still France?", "", spec, rows, [T22],
               f"EIA International Energy Statistics, {yw} (the newest year held), net generation by country: nuclear over all electricity. Countries that made at least 10 million MWh in {yw}; "
               "a country with no nuclear row is left out of the ranking. Made in the country, not used there.")
    g = A["q334"]["figures"]
    nm = {r.c: r.node.split(",")[0] for r in gen[gen.p == "2"].itertuples()}
    rk = sorted([c for c in nb if f[f"nuc_{c}"] > 0], key=lambda c: -f[f"nuc_share_{c}"])
    g.update({"rank": ",".join(rk), "names": {c: nm[c] for c in rk[:10]}, "fra_rank": rk.index("FRA") + 1, "usa_rank": rk.index("USA") + 1, "n_with_nuclear": len(rk),
              "rank_by_mwh": ",".join(sorted(rk, key=lambda c: -f[f"nuc_{c}"])[:5])})
    A["q334"]["sentence"] = ((f"Yes: " if rk[0] == "FRA" else "No: ") + f"in {yw} {nm[rk[0]]} got {f[f'nuc_share_{rk[0]}']:.0f}% of its electricity from nuclear plants, then {nm[rk[1]]} "
                             f"{f[f'nuc_share_{rk[1]}']:.0f}% and {nm[rk[2]]} {f[f'nuc_share_{rk[2]}']:.0f}%" + ("" if rk[0] == "FRA" else f"; France {f['nuc_share_FRA']:.0f}% (rank {g['fra_rank']})")
                             + f". The US got {f['nuc_share_USA']:.0f}% (rank {g['usa_rank']} of {len(rk)}) but made the most nuclear power of any country.")

    # ---------------- q335: who burns the most oil
    oc = wo[(wo.p == "5") & (wo.variable == "consumption") & (wo.unit == "kbbl/d") & (wo.x_area == "country")].drop_duplicates(["entity", "y"])
    yo = max(y for y in oc.y.unique() if ((oc.y == y) & (oc.c == "CHN")).any() and ((oc.y == y) & (oc.c == "USA")).any() and ((oc.y == y).sum() > 150))
    rows = []; spec = []
    for r in oc[oc.y == yo].itertuples():
        rows.append(row(T14, r.entity, "consumption", r.ts_utc, r.value, "all", r.c))
    for c in ("USA", "CHN"):
        for y in ("2005", "2015", yo):
            r = oc[(oc.c == c) & (oc.y == y)].iloc[0]
            rows.append(row(T14, r.entity, "consumption", r.ts_utc, r.value, f"{c}_{y}", y))
            spec += [["val", f"{c}_{y}", f"{c}_{y}"]]
    for y in ("2005", "2015", yo):
        spec += [["ratio", f"usa_over_chn_{y}", f"USA_{y}", f"CHN_{y}"]]
    spec += [["max", "top", "all"], ["argmax", "top_at", "all"], ["sum", "world_countries", "all"], ["share", "usa_share", f"USA_{yo}", "world_countries"]]
    f = answer("q335", "Does the US burn more oil than any other country, and how close is China?", "", spec, rows, [T14],
               f"EIA International Energy Statistics, consumption of petroleum and other liquids (product 5), thousand barrels a day, by country, {yo} (the newest year held for both), with 2005 "
               "and 2015 beside. The world here is the sum of the countries held. No table of the warehouse holds population by country, so oil for each person is not given.")
    g = A["q335"]["figures"]
    allc = {x["label"]: x["value"] for x in rows if x["role"] == "all"}
    rk = sorted(allc, key=lambda c: -allc[c])
    g.update({"rank": ",".join(rk[:10]), "year": yo, "chn_rank": rk.index("CHN") + 1})
    A["q335"]["sentence"] = ((f"Yes: " if rk[0] == "USA" else "No: ") + f"in {yo} the US burned {f[f'USA_{yo}']:,.0f} thousand barrels of oil a day, {f['usa_share']:.0f}% of the world's, "
                             f"{f[f'usa_over_chn_{yo}']:.2f} times China's {f[f'CHN_{yo}']:,.0f}. In 2005 it was {f['usa_over_chn_2005']:.1f} times China's; in 2015 {f['usa_over_chn_2015']:.1f}.")

    # ---------------- q336: whose electricity use grew most since 2015
    co = we[(we.variable == "consumption") & (we.p == "2") & (we.x_area == "country")].drop_duplicates(["entity", "y"])
    yc = max(y for y in co.y.unique() if all(((co.y == y) & (co.c == c)).any() for c in ("USA", "CHN", "IND")))
    rows = []; spec = []
    for c in ("USA", "CHN", "IND"):
        for y in ("2015", yc):
            r = co[(co.c == c) & (co.y == y)].iloc[0]
            rows.append(row(T22, r.entity, "consumption", r.ts_utc, r.value, f"{c}_{y}", y))
            spec += [["val", f"{c}_{y}", f"{c}_{y}"]]
        spec += [["diff", f"grow_{c}", f"{c}_{yc}", f"{c}_2015"], ["pct", f"pct_{c}", f"{c}_{yc}", f"{c}_2015"]]
    spec += [["ratio", "chn_grow_over_usa", "grow_CHN", "grow_USA"], ["ratio", "ind_grow_over_usa", "grow_IND", "grow_USA"]]
    f = answer("q336", "Whose electricity use has grown most since 2015: the US, China or India?", "", spec, rows, [T22],
               f"EIA International Energy Statistics, electricity consumption (product 2), MWh, 2015 and {yc} (the newest year held for all three). Consumption is what is used in the country: "
               "generation and imports, less exports and losses.")
    A["q336"]["sentence"] = (f"China, by far: from 2015 to {yc} China's electricity use grew {f['grow_CHN'] / 1e6:,.0f} million MWh ({f['pct_CHN']:+.0f}%), India's {f['grow_IND'] / 1e6:,.0f} million ({f['pct_IND']:+.0f}%) "
                             f"and the US's {f['grow_USA'] / 1e6:,.0f} million ({f['pct_USA']:+.0f}%). China's growth was {f['chn_grow_over_usa']:.0f} times the US's.")

    # ================= BV. Prices and plants at the turn of the year
    T8 = "eia_retail_electricity_prices"
    ep = read(T8, usecols=["entity", "variable", "ts_utc", "value"])
    ep = ep[ep.entity == "eia:retail_price:US:RES"].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates("m").set_index("m").sort_index()
    # ---------------- q337: 2026's rise against every year
    rows = []; spec = []
    lm = max(m_ for m_ in ep.index if m_[:4] == "2026" and ("US", "RES", m_) in SAL)
    kk = int(lm[5:])
    yp = [y for y in range(2001, 2026) if all(m_ in ep.index and ("US", "RES", m_) in SAL for m_ in mm12(y))]
    for y in yp + [2026]:
        ms = mm12(y) if y != 2026 else [f"2026-{mi:02d}" for mi in range(1, kk + 1)]
        for m_ in ms:
            s0 = SAL[("US", "RES", m_)]; e0 = ep.loc[m_]
            rows.append(row(T1, s0.entity, "retail_sales", s0.ts_utc, s0.value, f"s{y}", m_))
            rows.append(row(T8, "eia:retail_price:US:RES", "retail_price", e0.ts_utc, e0.value, f"p{y}", m_))
        if y in (2025,):
            for m_ in [f"2025-{mi:02d}" for mi in range(1, kk + 1)]:
                s0 = SAL[("US", "RES", m_)]; e0 = ep.loc[m_]
                rows.append(row(T1, s0.entity, "retail_sales", s0.ts_utc, s0.value, "s2025ytd", m_))
                rows.append(row(T8, "eia:retail_price:US:RES", "retail_price", e0.ts_utc, e0.value, "p2025ytd", m_))
    epa = read(T8, usecols=["entity", "variable", "ts_utc", "value"])
    epa = epa[epa.entity.str.endswith(":RES")].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates(["entity", "m"])
    EPS = {(r.entity.split(":")[2], r.m): r for r in epa.itertuples()}
    for y in range(2001, 2027):
        for m_ in [f"{y}-{mi:02d}" for mi in range(1, kk + 1)]:
            if ("US", "RES", m_) in SAL and ("US", m_) in EPS:
                s0 = SAL[("US", "RES", m_)]; e0 = EPS[("US", m_)]
                rows.append(row(T1, s0.entity, "retail_sales", s0.ts_utc, s0.value, f"s9_{y}", m_))
                rows.append(row(T8, e0.entity, "retail_price", e0.ts_utc, e0.value, f"p9_{y}", m_))
    st9 = [s_ for s_ in STATES if all((s_, "RES", f"{y}-{mi:02d}") in SAL and (s_, f"{y}-{mi:02d}") in EPS for y in (2025, 2026) for mi in range(1, kk + 1))]
    for s_ in st9:
        for y in (2025, 2026):
            for mi in range(1, kk + 1):
                m_ = f"{y}-{mi:02d}"; s0 = SAL[(s_, "RES", m_)]; e0 = EPS[(s_, m_)]
                rows.append(row(T1, s0.entity, "retail_sales", s0.ts_utc, s0.value, f"st_s_{s_}_{y}", m_))
                rows.append(row(T8, e0.entity, "retail_price", e0.ts_utc, e0.value, f"st_p_{s_}_{y}", m_))
    spec = [["count", "n_years", "s2001"]]
    f = answer("q337", "Is 2026's rise in what homes pay for a kilowatt-hour the largest of any year held?", "", spec, rows, [T1, T8],
               f"EIA-861M, the US residential price, cents a kWh: each year's months weighted by their sales, {yp[0]} to {yp[-1]}; 2026 is January to {MON[kk - 1]}, set against the same months of 2025. "
               "Dollars of each year, not adjusted for inflation; a year's rise in percent.")
    g = A["q337"]["figures"]
    by = {}
    for x in rows:
        by.setdefault(x["role"], {})[x["label"]] = x["value"]
    cents = {}
    for y in yp + [2026]:
        sv, pv_ = by[f"s{y}"], by[f"p{y}"]
        cents[y] = sum(sv[m_] * pv_[m_] for m_ in sv) / sum(sv.values()) / 10
    sv, pv_ = by["s2025ytd"], by["p2025ytd"]
    c25y = sum(sv[m_] * pv_[m_] for m_ in sv) / sum(sv.values()) / 10
    rise = {y: (cents[y] / cents[y - 1] - 1) * 100 for y in yp if y - 1 in cents}
    rise_c = {y: cents[y] - cents[y - 1] for y in yp if y - 1 in cents}
    r26 = (cents[2026] / c25y - 1) * 100; r26c = cents[2026] - c25y
    rk = sorted(rise, key=lambda y: -rise[y])
    g.update({f"cents_{y}": cents[y] for y in cents}); g.update({"cents_2025_same_months": c25y, "rise_2026_pct": r26, "rise_2026_cents": r26c,
              "rise_pct_by_year": rise, "rise_cents_by_year": rise_c, "top_rise_year": rk[0], "top_rise_pct": rise[rk[0]], "rank_2026_pct": 1 + sum(1 for y in rise if rise[y] > r26),
              "rank_2026_cents": 1 + sum(1 for y in rise_c if rise_c[y] > r26c), "months_2026": f"January to {MON[kk - 1]}"})
    def wc(sr, pr):
        return sum(by[sr][m_] * by[pr][m_] for m_ in by[sr]) / sum(by[sr].values()) / 10
    c9 = {y: wc(f"s9_{y}", f"p9_{y}") for y in range(2001, 2027) if f"s9_{y}" in by and len(by[f"s9_{y}"]) == kk}
    r9 = {y: (c9[y] / c9[y - 1] - 1) * 100 for y in c9 if y - 1 in c9}
    d9 = {y: c9[y] - c9[y - 1] for y in r9}
    stc = {s_: (wc(f"st_s_{s_}_2026", f"st_p_{s_}_2026") / wc(f"st_s_{s_}_2025", f"st_p_{s_}_2025") - 1) * 100 for s_ in st9}
    g.update({"cents_jansep": c9, "rise_jansep_pct": r9, "rise_jansep_cents": d9, "rank_2026_jansep_pct": 1 + sum(1 for y in r9 if r9[y] > r9[2026]),
              "rank_2026_jansep_cents": 1 + sum(1 for y in d9 if d9[y] > d9[2026]), "top_jansep_years": ",".join(str(y) for y in sorted(r9, key=lambda y: -r9[y])[:5]),
              "state_change_pct": stc, "n_states_held": len(st9), "states_missing": ",".join(s_ for s_ in STATES if s_ not in st9),
              "n_states_rose": sum(1 for v in stc.values() if v > 0), "n_states_over_10": sum(1 for v in stc.values() if v > 10), "median_state_pct": median(list(stc.values()))})
    A["q337"]["sentence"] = ((f"No: " if g["rank_2026_pct"] > 1 else "Yes: ") + f"from January to {MON[kk - 1]} 2026 homes paid {cents[2026]:.2f} cents a kWh, {r26:+.1f}% on the same months of 2025; "
                             f"the largest rise of a year held was {rk[0]} ({rise[rk[0]]:+.1f}%), then {rk[1]} ({rise[rk[1]]:+.1f}%). 2026 ranks {g['rank_2026_pct']} of {len(rise) + 1} in percent "
                             f"and {g['rank_2026_cents']} in cents ({r26c:+.2f}).")

    # ---------------- q338: capacity standing idle
    T30 = "eia860m_operating_generators"
    og = read(T30, usecols=["entity_id", "name", "state", "technology_group", "eia_status", "nameplate_mw", "net_summer_mw", "vintage"])
    rows = []
    for r in og.itertuples():
        rows.append(row(T30, r.entity_id, "nameplate_mw", f"{r.vintage}-01T00:00:00Z", r.nameplate_mw, f"{r.eia_status}", f"{r.name}; {r.state}; {r.technology_group}"))
    spec = [["sum", f"mw_{s_}", s_] for s_ in sorted(og.eia_status.unique())] + [["count", f"n_{s_}", s_] for s_ in sorted(og.eia_status.unique())]
    vin = og.vintage.iloc[0]
    f = answer("q338", "How much of the country's power plant capacity stands idle, on standby or out of service?", "", spec, rows, [T30],
               f"EIA-860M, the operating sheet of {vin}: each unit's nameplate capacity, MW, by its status: OP operating, SB standby or backup (ready, not normally used), OA out of service "
               "but expected back within the next calendar year, OS out of service and not expected back within it. Nameplate is the rating, not what a unit makes; a unit on standby may run "
               "on the coldest and hottest days.")
    g = A["q338"]["figures"]
    tot = sum(f[f"mw_{s_}"] for s_ in og.eia_status.unique())
    idle = sum(f.get(f"mw_{s_}", 0) for s_ in ("SB", "OA", "OS"))
    bt = og[og.eia_status.isin(["SB", "OA", "OS"])].groupby("technology_group").nameplate_mw.sum().sort_values(ascending=False)
    g.update({"mw_total": tot, "mw_idle": idle, "idle_share_pct": idle / tot * 100, "idle_by_technology": bt.to_dict(), "vintage": vin,
              "sb_by_technology": og[og.eia_status == "SB"].groupby("technology_group").nameplate_mw.sum().sort_values(ascending=False).to_dict()})
    A["q338"]["sentence"] = (f"About {idle / 1e3:.0f} GW, {idle / tot * 100:.1f}% of the {tot / 1e3:,.0f} GW on the operating sheet of {vin}: {f.get('mw_SB', 0) / 1e3:.1f} GW on standby, "
                             f"{f.get('mw_OA', 0) / 1e3:.1f} GW out of service but due back within a year, {f.get('mw_OS', 0) / 1e3:.1f} GW out of service and not. The largest idle kind: {bt.index[0].replace('_', ' ')} "
                             f"({bt.iloc[0] / 1e3:.1f} GW).")

    # ---------------- q339: does the price jump in January
    rows = []; spec = []
    ms_all = [m_ for m_ in ep.index if m_ >= "2001-01"]
    for m_ in ms_all:
        e0 = ep.loc[m_]
        rows.append(row(T8, "eia:retail_price:US:RES", "retail_price", e0.ts_utc, e0.value, f"m{m_[5:]}", m_))
    spec = [["count", f"n_m{mi:02d}", f"m{mi:02d}"] for mi in range(1, 13)]
    f = answer("q339", "Does the price homes pay for a kilowatt-hour jump in January, when new rates start?", "", spec, rows, [T8],
               f"EIA-861M, the US residential price, cents a kWh, each month from January 2001 to {ms_all[-1]}: the change from each month to the next, in percent. The national price moves with "
               "the season as well as with rates: summer's price is higher where rates rise with use, and the mix of states shifts with the weather. A utility's new rate may start in any month.")
    g = A["q339"]["figures"]
    ch = {}
    for a_, b_ in zip(ms_all[:-1], ms_all[1:]):
        ch.setdefault(int(b_[5:]), []).append((b_[:4], (ep.loc[b_].value / ep.loc[a_].value - 1) * 100))
    med = {mi: median([v for _, v in ch[mi]]) for mi in ch}
    rk = sorted(med, key=lambda mi: -med[mi])
    g.update({"median_change_by_month": {MON[mi - 1]: med[mi] for mi in med}, "jan_median": med[1], "jan_rank": rk.index(1) + 1,
              "jan_changes": {y: v for y, v in ch[1]}, "n_jan_up": sum(1 for _, v in ch[1] if v > 0), "n_jan": len(ch[1]),
              "top_month": MON[rk[0] - 1], "top_median": med[rk[0]]})
    A["q339"]["sentence"] = (("No" if med[1] <= 0 else "A little") + f": from December to January the national household price rose in only {g['n_jan_up']} of {g['n_jan']} years; the middle year's change was {med[1]:+.1f}%. "
                             f"Of the twelve month-to-month steps, January's ranks {g['jan_rank']}; the largest is into {MON[rk[0] - 1]} ({med[rk[0]]:+.1f}%). The national price moves with the season more than with new rates.")

    # ---------------- q340: weekdays against weekends, 2019 to 2025
    rows = []; spec = []
    yrs = [y for y in range(2019, 2026)]
    for y in yrs:
        for d_ in [d_ for d_ in du.index if d_[:4] == str(y)]:
            wd = pd.Timestamp(d_).dayofweek
            rows.append(row(T10, "eia930:US48", "demand_mwh", du.loc[d_].ts_utc, du.loc[d_].value, f"{'we' if wd >= 5 else 'wk'}{y}", d_))
        spec += [["mean", f"wk_{y}", f"wk{y}"], ["mean", f"we_{y}", f"we{y}"], ["pct", f"gap_{y}", f"we_{y}", f"wk_{y}"]]
    f = answer("q340", "Has working from home narrowed the gap between weekdays and weekends on the grid since 2019?", "", spec, rows, [T10],
               "EIA-930 daily demand of the lower 48 (US48, Eastern-time days), MWh: the average Saturday and Sunday against the average Monday to Friday, each year 2019 to 2025. "
               "Holidays are left in. The tables do not say who works where: weather, factories and data centers that run all week move the gap too.")
    g = A["q340"]["figures"]
    g["gap_by_year"] = {y: f[f"gap_{y}"] for y in yrs}
    A["q340"]["sentence"] = (f"Yes, slightly: in 2019 an average weekend day used {-f['gap_2019']:.1f}% less electricity than an average weekday across the lower 48; in 2020 {-f['gap_2020']:.1f}%, "
                             f"in 2025 {-f['gap_2025']:.1f}%." if f["gap_2025"] > f["gap_2019"] else
                             f"No: in 2019 an average weekend day used {-f['gap_2019']:.1f}% less electricity than an average weekday across the lower 48; in 2020 {-f['gap_2020']:.1f}%, in 2025 {-f['gap_2025']:.1f}%.")

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_s.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersS.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
