"""Chain 920, Part BH, route 1: answer the twenty questions of questions_bh.md (q1141 to q1160) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1141.csv to q1160.csv,
their .py and .do files, and answersBH.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bh.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1141, 1161)]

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

    import calendar
    def S(d, cols):
        """the columns as strings, missing as ''."""
        for c in cols:
            d[c] = d[c].astype(str).replace("nan", "")
        return d

    def num(s):
        return pd.to_numeric(s, errors="coerce")

    def first_max(dct):
        """the key with the highest value, ties to the earliest key, as route 2 takes them."""
        return sorted(dct, key=lambda k: (-dct[k], k))[0]

    def first_min(dct):
        return sorted(dct, key=lambda k: (dct[k], k))[0]

    MONTH = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    SER = ["entity", "variable", "ts_utc", "value"]

    # ================= BH1. Winter at home
    # ---------------- q1141
    T = "eia_heating_fuel_prices_weekly"
    d = S(read(T, usecols=SER + ["geo", "node"]), ["geo", "node", "ts_utc"])
    d0 = d[d.variable == "residential_price"]
    dw = d[d.node.str.startswith("U.S. No. 2 Heating Oil Wholesale")]
    d = d[(d.variable == "residential_price") & d.ts_utc.str[:10].isin(["2026-10-19", "2025-10-20"])].copy()
    d["fuel"] = d.node.map(lambda s: "oil" if "Heating Oil" in s else "propane" if "Propane" in s else "")
    d = d[d.fuel != ""]
    rows = []
    f = answer("q1141", "In the newest week held (to 19 October 2026), in which states did homes pay the most and the least for heating oil and for propane, and how wide is each gap?", "", [], rows, [T],
               "EIA's weekly heating oil and propane prices, the residential price in dollars a gallon, the week of 19 October 2026 (the newest held); EIA surveys heating oil in 21 states "
               "and propane in 38, mostly those that heat with them. Regions (PADDs) are left out of the states; the US price is EIA's own.")
    for fuel in ("oil", "propane"):
        st = d[(d.fuel == fuel) & d.geo.str.startswith("US-") & (d.ts_utc.str[:10] == "2026-10-19")]
        p = {g[3:]: float(v) for g, v in zip(st.geo, st.value)}
        hi, lo = first_max(p), first_min(p)
        for k, v in (("states", len(p)), ("max_state", hi), ("max", p[hi]), ("min_state", lo), ("min", p[lo]), ("gap", p[hi] - p[lo]), ("ratio", p[hi] / p[lo])):
            set_("q1141", f, f"{fuel}_{k}", v)
        for s in p:
            set_("q1141", f, f"{fuel}_{s}", p[s])
            rows.append(row(T, "eia_heating_price", f"residential_price, {fuel}", "2026-10-19T00:00:00Z", p[s], f"residential {fuel} price, the week of 19 October 2026 (USD a gallon)", s))
        us = d[(d.fuel == fuel) & d.node.str.startswith("U.S.")]
        for _, r in us.iterrows():
            set_("q1141", f, f"{fuel}_us_{r.ts_utc[:4]}", float(r.value))
            rows.append(row(T, r.entity, f"residential_price, {fuel}", r.ts_utc, r.value, f"US residential {fuel} price (USD a gallon)", r.ts_utc[:10]))
    h = d0[d0.node.str.startswith("U.S. Weekly No. 2 Heating Oil Residential")]
    hist = {t[:10]: float(v) for t, v in zip(h.ts_utc, h.value)}
    o = sorted(hist, key=lambda k: (-hist[k], k)); prev = [k for k in o if k < "2026-01-01"][0]
    set_("q1141", f, "oil_us_weeks", len(hist)); set_("q1141", f, "oil_us_first_week", min(hist)); set_("q1141", f, "oil_us_rank_2026_10_19", o.index("2026-10-19") + 1)
    set_("q1141", f, "oil_us_most_before_2026_week", prev); set_("q1141", f, "oil_us_most_before_2026", hist[prev]); set_("q1141", f, "oil_us_change_pct", pc(hist["2026-10-19"], hist["2025-10-20"]))
    for k in sorted(hist):
        rows.append(row(T, "eia_heating_price:US", "residential_price, heating oil", k + "T00:00:00Z", hist[k], "US residential heating oil price, every week held (USD a gallon)", k))
    for k in sorted(hist):
        set_("q1141", f, f"oil_us_w_{k}", hist[k])
    oct3 = {k[:4]: k for k in sorted(hist) if k[5:7] == "10" and 16 <= int(k[8:]) <= 22}
    for y in sorted(oct3):
        set_("q1141", f, f"oil_us_oct3_{y}", hist[oct3[y]]); set_("q1141", f, f"oil_us_oct3_week_{y}", oct3[y])
    set_("q1141", f, "oil_us_oct3_years", len(oct3))
    wh = {t[:10]: float(v) for t, v in zip(dw.ts_utc, dw.value)}
    for k in ("2025-10-20", "2026-10-19"):
        rows.append(row(T, "eia_heating_price:US", "wholesale_price, heating oil", k + "T00:00:00Z", wh[k], "US wholesale heating oil price (USD a gallon)", k))
    set_("q1141", f, "oil_wholesale_us_2026", wh["2026-10-19"]); set_("q1141", f, "oil_wholesale_us_2025", wh["2025-10-20"])
    set_("q1141", f, "oil_wholesale_change_pct", pc(wh["2026-10-19"], wh["2025-10-20"]))
    A["q1141"]["sentence"] = (f"In the week of 19 October 2026 heating oil cost homes the most in {f['oil_max_state']} (${f['oil_max']:.2f} a gallon) and the least in {f['oil_min_state']} "
                              f"(${f['oil_min']:.2f}), a gap of {f['oil_gap'] * 100:.0f} cents; propane ran from ${f['propane_max']:.2f} in {f['propane_max_state']} to ${f['propane_min']:.2f} in "
                              f"{f['propane_min_state']}, {f['propane_ratio']:.1f} times as much. The US averages were ${f['oil_us_2026']:.2f} for heating oil (${f['oil_us_2025']:.2f} a year before) "
                              f"and ${f['propane_us_2026']:.2f} for propane (${f['propane_us_2025']:.2f}).")
    assert (f["oil_max_state"], f["propane_max_state"], f["propane_min_state"]) == ("DE", "FL", "ND")

    # ---------------- q1142
    T = "nve_norway_reservoirs_weekly"
    d = S(read(T, usecols=SER + ["x_iso_week"]), ["x_iso_week"])
    d = d[(d.entity == "nve:no:no") & (d.variable == "filling_share")].copy()
    d["y"] = d.x_iso_week.str[:4]; d["w"] = d.x_iso_week.str[6:].astype(int)
    last = int(d[d.y == "2026"].w.max())
    rows = []
    f = answer("q1142", "In which week of the year are Norway's hydropower lakes usually fullest (1995 to 2025), and was 2026's highest filling to mid-October lower than every year's held?", "", [], rows, [T],
               f"NVE's reservoir statistics, the filling of all Norway's reservoirs in percent of their capacity, by ISO week, 1995 to week {last} of 2026 (the week to 18 October 2026, the newest held). "
               "Each year is compared with 2026 over the same weeks, 1 to the newest, and at the newest week itself.")
    set_("q1142", f, "last_week_2026", last); set_("q1142", f, "years", int(d.y.nunique()))
    pw = {}; upto = {}; atw = {}
    for y, g in d.groupby("y"):
        s = dict(zip(g.w, g.value.astype(float)))
        if y < "2026":
            w = max(sorted(s), key=lambda k: s[k]); pw[y] = w
            set_("q1142", f, f"peak_{y}", s[w]); set_("q1142", f, f"peak_week_{y}", int(w))
            rows.append(row(T, "nve:no:no", "filling_share, the year's highest", f"{y}-01-01T00:00:00Z", s[w], "the year's highest weekly filling (%)", f"{y} week {w}"))
        upto[y] = max(v for k, v in s.items() if k <= last)
        if last in s:
            atw[y] = s[last]
            rows.append(row(T, "nve:no:no", "filling_share", g[g.w == last].ts_utc.iloc[0], s[last], f"filling in week {last} (%)", y))
        rows.append(row(T, "nve:no:no", "filling_share, highest to the newest week", f"{y}-01-01T00:00:00Z", upto[y], f"the highest weekly filling in weeks 1 to {last} (%)", y))
    cnt = pd.Series(list(pw.values())).value_counts()
    usual = sorted(cnt.index, key=lambda w: (-cnt[w], w))[0]
    set_("q1142", f, "usual_peak_week", int(usual)); set_("q1142", f, "usual_peak_week_years", int(cnt[usual]))
    ws = sorted(pw.values()); set_("q1142", f, "median_peak_week", int(ws[len(ws) // 2]))
    s26 = d[d.y == "2026"].set_index("w").value.astype(float)
    set_("q1142", f, "max_2026_to_last", upto["2026"]); set_("q1142", f, "max_week_2026", int(max(sorted(s26.index), key=lambda k: s26[k])))
    o = sorted(upto, key=lambda y: (upto[y], y))
    set_("q1142", f, "rank_low_max_to_last_2026", o.index("2026") + 1); set_("q1142", f, "lowest_max_to_last_year", o[0])
    set_("q1142", f, "second_lowest_max_to_last_year", o[1]); set_("q1142", f, "second_lowest_max_to_last", upto[o[1]])
    oa = sorted(atw, key=lambda y: (atw[y], y))
    set_("q1142", f, "at_last_week_2026", atw["2026"]); set_("q1142", f, "rank_low_at_last_week_2026", oa.index("2026") + 1)
    set_("q1142", f, "median_at_last_week_1995_2025", float(pd.Series([v for y, v in atw.items() if y < "2026"]).median()))
    set_("q1142", f, "years_at_last_week", len(atw)); set_("q1142", f, "at_last_week_2025", atw["2025"])
    for y in ("2025", "2026"):
        for w, v in sorted(dict(zip(d[d.y == y].w, d[d.y == y].value.astype(float))).items()):
            set_("q1142", f, f"fill_{y}_w{int(w):02d}", float(v))
        for r in d[d.y == y].sort_values("w").itertuples():
            rows.append(row(T, "nve:no:no", "filling_share, week by week", r.ts_utc, float(r.value), f"filling in {y}, week by week (%)", f"{y} week {int(r.w):02d}"))
    hb = d[(d.y >= "1995") & (d.y <= "2025") & (d.w <= 52)].copy(); hb["v"] = hb.value.astype(float)
    for w, g in hb.groupby("w"):
        set_("q1142", f, f"median_w{int(w):02d}", float(g.v.median())); set_("q1142", f, f"median_w{int(w):02d}_years", int(len(g)))
        set_("q1142", f, f"min_w{int(w):02d}", float(g.v.min())); set_("q1142", f, f"max_w{int(w):02d}", float(g.v.max()))
        rows.append(row(T, "nve:no:no", "filling_share, median of 1995 to 2025", "2025-01-01T00:00:00Z", float(g.v.median()), "the median filling of the week, 1995 to 2025 (%)", f"week {int(w):02d}"))
    for y in sorted(upto):
        set_("q1142", f, f"max_to_last_{y}", float(upto[y]))
    rf = {y: float(g.value.astype(float).max()) for y, g in d[(d.w >= 14) & (d.w <= last)].groupby("y")}
    o = sorted(rf, key=lambda y: (rf[y], y))
    for y in o:
        set_("q1142", f, f"refill_max_{y}", rf[y])
        rows.append(row(T, "nve:no:no", "filling_share, highest from week 14 to the newest week", f"{y}-01-01T00:00:00Z", rf[y], f"the highest weekly filling in weeks 14 to {last} (%)", y))
    set_("q1142", f, "refill_rank_low_2026", o.index("2026") + 1); set_("q1142", f, "refill_lowest_year", o[0]); set_("q1142", f, "refill_second_lowest_year", o[1])
    set_("q1142", f, "refill_median_1995_2025", float(pd.Series([v for y, v in rf.items() if y < "2026"]).median()))
    set_("q1142", f, "low_week_2026", int(min(sorted(s26.index), key=lambda k: s26[k]))); set_("q1142", f, "low_2026", float(s26.min()))
    A["q1142"]["sentence"] = (f"Norway's hydropower lakes are usually fullest in October (week {f['median_peak_week']} at the median of 1995 to 2025). In 2026 they never filled: their highest "
                              f"to mid-October was {f['max_2026_to_last']:.1f}%, in week {f['max_week_2026']}, the lowest of the {f['years']} years held over the same weeks ({f['second_lowest_max_to_last_year']} next, "
                              f"{f['second_lowest_max_to_last']:.1f}%). In week {last} they stood at {f['at_last_week_2026']:.1f}%, against a median {f['median_at_last_week_1995_2025']:.1f}% and "
                              f"{f['at_last_week_2025']:.1f}% in 2025.")
    assert f["lowest_max_to_last_year"] == "2026" and f["max_week_2026"] == 1

    # ---------------- q1143
    T = "noaa_ncei_billion_disasters"
    d = S(read(T), ["event_date", "event_type", "x_name"])
    d = d[d.event_type.isin(["winter_storm", "freeze"])].copy()
    d["c"] = num(d.x_cost_cpi_adjusted_usd).astype(float); d["mm"] = d.event_date.str[5:7]; d["dead"] = num(d.x_deaths).fillna(0)
    rows = [row(T, "noaa_billion:" + r.event_date, "cost_cpi_adjusted_usd", r.event_date + "T00:00:00Z", r.c, r.event_type, r.x_name) for r in d.itertuples()]
    f = answer("q1143", "In which months of the year have winter storms and freezes cost America a billion dollars or more, from 1980 to October 2024, and what did they cost in all?", "", [], rows, [T],
               "NOAA NCEI's billion-dollar weather and climate disasters, the events NCEI types winter storm or freeze, 1980 to the newest held (October 2024); costs in dollars "
               "adjusted for prices (CPI), as NCEI gives them; each event counted in the month it began. A winter storm in March or a spring freeze in April is counted where it fell.")
    set_("q1143", f, "events", int(len(d))); set_("q1143", f, "cost_usd", float(d.c.sum())); set_("q1143", f, "deaths", int(d.dead.sum()))
    gm = d.groupby("mm").agg(n=("c", "size"), c=("c", "sum"))
    for k, r in gm.iterrows():
        set_("q1143", f, f"events_m{k}", int(r.n)); set_("q1143", f, f"cost_m{k}", float(r.c))
    w = gm.loc[[k for k in ("12", "01", "02") if k in gm.index]]
    set_("q1143", f, "dec_feb_events", int(w.n.sum())); set_("q1143", f, "dec_feb_cost", float(w.c.sum()))
    set_("q1143", f, "top_month_events", first_max(gm.n.to_dict())); set_("q1143", f, "top_month_cost", first_max(gm.c.to_dict()))
    b = d.loc[d.c.idxmax()]; set_("q1143", f, "biggest_cost", float(b.c)); set_("q1143", f, "biggest_name", b.x_name)
    A["q1143"]["sentence"] = (f"{f['events']} winter storms and freezes cost America a billion dollars or more from 1980 to 2024, ${f['cost_usd'] / 1e9:.0f} billion in all (in today's prices) "
                              f"and {f['deaths']:,} lives. {f['dec_feb_events']} began in December, January or February. January had the most ({f['events_m01']}); February cost the most "
                              f"(${f['cost_m02'] / 1e9:.1f} billion, ${f['biggest_cost'] / 1e9:.1f} billion of it the storm of February 2021); December {f['events_m12']}, ${f['cost_m12'] / 1e9:.1f} billion.")

    # ---------------- q1144
    T = "eia_gas_balance_annual"
    d = S(read(T, usecols=SER + ["geo", "node"]), ["geo", "node"])
    d = d[(d.geo == "US") & (d.variable == "total_consumption") & d.node.str.startswith("U.S.")]
    c = {t[:4]: float(v) for t, v in zip(d.ts_utc, d.value)}
    rows = [row(T, r.entity, "total_consumption", r.ts_utc, r.value, "US total consumption (MMcf)", r.ts_utc[:4]) for r in d.itertuples()]
    f = answer("q1144", "How much natural gas did America's homes burn in 2025, against its power plants, and in which year did power plants first burn more than homes?", "", [], rows, [T],
               "EIA's natural gas supply and disposition by state, annual, million cubic feet. Answered in part: the table holds total consumption, not consumption by sector, so homes "
               "against power plants are refused by name; the total is given.")
    set_("q1144", f, "consumption_mmcf_2025", c["2025"]); set_("q1144", f, "consumption_mmcf_2024", c["2024"]); set_("q1144", f, "change_pct", pc(c["2025"], c["2024"]))
    set_("q1144", f, "rank_2025", sorted(c, key=lambda y: (-c[y], y)).index("2025") + 1); set_("q1144", f, "first_year", min(c)); set_("q1144", f, "years", len(c))
    set_("q1144", f, "consumption_mmcf_first", c[min(c)]); set_("q1144", f, "refused_in_part", "the table holds no consumption by sector")
    A["q1144"]["sentence"] = (f"Answered in part: the table holds no sector, so homes against power plants cannot be said from it. In all, America burned {f['consumption_mmcf_2025'] / 1e6:.2f} trillion "
                              f"cubic feet of natural gas in 2025, {f['change_pct']:+.1f}% on 2024 and the most of the {f['years']} years held ({f['first_year']} on).")

    # ---------------- q1145
    T = "irs_soi_energy_credits_annual"
    d = read(T, usecols=SER); d = d[d.entity == "irs_soi:US"]
    v = {(r.variable, r.ts_utc[:4]): float(r.value) for r in d.itertuples()}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, r.variable, r.ts_utc[:4]) for r in d.itertuples()]
    f = answer("q1145", "Which energy tax credit took the most money on America's tax returns in 2023, the clean energy credit for homes or the home improvement credit, against 2022?", "", [], rows, [T],
               "IRS Statistics of Income, historic table 2, the national row: returns claiming the residential energy credit and its amount, 2015 to 2022; for tax year 2023, when the credit "
               "was split, the residential clean energy credit (solar panels, batteries, heat pumps for water, geothermal) and the energy efficient home improvement credit (insulation, windows, "
               "heat pumps, audits). Dollars as filed, not adjusted for prices.")
    ce, hi = "residential_clean_energy_credit", "energy_efficient_home_improvement_credit"
    for k in (ce, hi):
        set_("q1145", f, f"{k}_amount_2023", v[(k + "_amount", "2023")]); set_("q1145", f, f"{k}_returns_2023", v[(k + "_returns", "2023")])
        set_("q1145", f, f"{k}_per_return_2023", v[(k + "_amount", "2023")] / v[(k + "_returns", "2023")])
    t23 = v[(ce + "_amount", "2023")] + v[(hi + "_amount", "2023")]
    set_("q1145", f, "total_amount_2023", t23)
    for y in range(2015, 2023):
        set_("q1145", f, f"residential_energy_credit_amount_{y}", v[("residential_energy_credit_amount", str(y))])
        set_("q1145", f, f"residential_energy_credit_returns_{y}", v[("residential_energy_credit_returns", str(y))])
    set_("q1145", f, "change_2023_vs_2022_pct", pc(t23, v[("residential_energy_credit_amount", "2022")])); set_("q1145", f, "clean_energy_share_2023_pct", 100 * v[(ce + "_amount", "2023")] / t23)
    A["q1145"]["sentence"] = (f"The clean energy credit for homes: ${f[ce + '_amount_2023'] / 1e9:.2f} billion on {f[ce + '_returns_2023'] / 1e6:.2f} million returns in 2023 (${f[ce + '_per_return_2023']:,.0f} each), "
                              f"against ${f[hi + '_amount_2023'] / 1e9:.2f} billion on {f[hi + '_returns_2023'] / 1e6:.2f} million for home improvements (${f[hi + '_per_return_2023']:,.0f} each). "
                              f"Together, ${f['total_amount_2023'] / 1e9:.1f} billion, {f['change_2023_vs_2022_pct']:+.0f}% on 2022's one credit (${f['residential_energy_credit_amount_2022'] / 1e9:.1f} billion).")

    # ================= BH2. Fuels, contracts and charging
    # ---------------- q1146
    T = "eurostat_ev_recharging_power_annual"
    d = S(read(T, usecols=SER + ["x_geo_code", "x_power"]), ["x_geo_code", "x_power"]); d["y"] = d.ts_utc.str[:4]
    pv = d.pivot_table(index=["x_geo_code", "x_power"], columns="y", values="value", aggfunc="sum")
    rows = [row(T, r.entity, "recharging_points", r.ts_utc, r.value, r.x_power, r.x_geo_code) for r in d[d.x_power.isin(["TOTAL", "DC_KW_GE350"])].itertuples()]
    f = answer("q1146", "Which European countries added the most public charging power for electric cars in 2025, and which the most since 2019?", "", [], rows, [T],
               "Eurostat's recharging points by power (road_if_rchevpow), annual. Answered in part: Eurostat counts points, not their power, so 'charging power' is answered as points, "
               "all of them and those of 350 kW or more apart. Added = the end of 2025 less the end of 2024, for countries holding both; Germany is held to 2024 only.")
    for kind in ("TOTAL", "DC_KW_GE350"):
        z = pv.xs(kind, level="x_power")
        z = z[z["2025"].notna() & z["2024"].notna()]
        add = (z["2025"] - z["2024"]).to_dict()
        o = sorted(add, key=lambda g: (-add[g], g))
        set_("q1146", f, f"{kind}_countries_2024_2025", len(add))
        for i, g in enumerate(o[:5]):
            set_("q1146", f, f"{kind}_add_2025_rank{i + 1}", g); set_("q1146", f, f"{kind}_add_2025_{g}", float(add[g]))
        set_("q1146", f, f"{kind}_fell_2025", ";".join(sorted(g for g in add if add[g] < 0)))
    z = pv.xs("TOTAL", level="x_power")
    s19 = (z["2025"] - z["2019"]).dropna().to_dict()
    o = sorted(s19, key=lambda g: (-s19[g], g))
    set_("q1146", f, "since_2019_countries", len(s19)); set_("q1146", f, "since_2019_rank1", o[0]); set_("q1146", f, "since_2019_add_rank1", float(s19[o[0]]))
    for g in o:
        set_("q1146", f, f"since_2019_add_{g}", float(s19[g]))
    set_("q1146", f, "de_last_year", max(k for k in z.columns if pd.notna(z.loc["DE", k]))); set_("q1146", f, "de_total_2024", float(z.loc["DE", "2024"]))
    set_("q1146", f, "fr_total_2025", float(z.loc["FR", "2025"])); set_("q1146", f, "nl_total_2025", float(z.loc["NL", "2025"]))
    set_("q1146", f, "refused_in_part", "Eurostat counts recharging points, not power")
    A["q1146"]["sentence"] = (f"Answered in points, which Eurostat counts, not power: France added the most public charging points in 2025 ({f['TOTAL_add_2025_FR']:+,.0f}, to {f['fr_total_2025']:,.0f}), "
                              f"then the Netherlands ({f['TOTAL_add_2025_NL']:+,.0f}) and Italy ({f['TOTAL_add_2025_IT']:+,.0f}); of the {f['since_2019_countries']} countries held since 2019 the Netherlands "
                              f"added the most ({f['since_2019_add_NL']:+,.0f}). Sweden added the most of 350 kW or more ({f['DC_KW_GE350_add_2025_SE']:+,.0f}). Germany is held to 2024 only.")

    # ---------------- q1147
    T = "eia_uranium_marketing_annual"
    d = read(T, usecols=SER)
    v = {}
    for r in d.itertuples():
        v.setdefault(r.variable, {})[r.ts_utc[:4]] = float(r.value)
    keep = ("purchased_total", "purchased_foreign_origin", "purchased_us_origin", "price_purchased_total", "uranium_loaded")
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, r.variable, r.ts_utc[:4]) for r in d[d.variable.isin(keep)].itertuples()]
    f = answer("q1147", "From which countries did America's reactor owners buy their uranium in 2025, and how much from Russia against 2015?", "", [], rows, [T],
               "EIA's Uranium Marketing Annual Report, US civilian reactor owners and operators: uranium purchased (pounds of U3O8 equivalent) by US or foreign origin, its price, and the "
               "uranium loaded into reactors. Answered in part: the table holds foreign against US origin, not the countries of origin, so Russia is refused by name.")
    for k in keep:
        for y in ("2015", "2024", "2025"):
            set_("q1147", f, f"{k}_{y}", v[k][y])
    set_("q1147", f, "foreign_origin_share_2025_pct", 100 * v["purchased_foreign_origin"]["2025"] / v["purchased_total"]["2025"])
    set_("q1147", f, "foreign_origin_share_2015_pct", 100 * v["purchased_foreign_origin"]["2015"] / v["purchased_total"]["2015"])
    L, Pt, Pr = v["uranium_loaded"], v["purchased_total"], v["price_purchased_total"]
    set_("q1147", f, "loaded_rank_low_2025", sorted(L, key=lambda y: (L[y], y)).index("2025") + 1); set_("q1147", f, "loaded_years", len(L)); set_("q1147", f, "loaded_first_year", min(L))
    set_("q1147", f, "purchased_rank_low_2025", sorted(Pt, key=lambda y: (Pt[y], y)).index("2025") + 1); set_("q1147", f, "purchased_years", len(Pt))
    set_("q1147", f, "price_rank_high_2025", sorted(Pr, key=lambda y: (-Pr[y], y)).index("2025") + 1); set_("q1147", f, "countries_held", "no")
    set_("q1147", f, "refused_in_part", "the countries of origin are not held")
    assert f["price_rank_high_2025"] == 1 and f["loaded_rank_low_2025"] == 1
    A["q1147"]["sentence"] = (f"Answered in part: the table holds origin as US or foreign, not by country, so Russia cannot be named. Of the {f['purchased_total_2025'] / 1e6:.1f} million pounds "
                              f"America's reactor owners bought in 2025, {f['foreign_origin_share_2025_pct']:.0f}% was of foreign origin ({f['foreign_origin_share_2015_pct']:.0f}% in 2015), at "
                              f"${f['price_purchased_total_2025']:.2f} a pound, the dearest of the {f['purchased_years']} years held. They loaded {f['uranium_loaded_2025'] / 1e6:.1f} million pounds into reactors, "
                              f"the least of the {f['loaded_years']} years held ({f['loaded_first_year']} on).")

    # ---------------- q1148
    T = "eia_drilling_monthly"
    d = read(T, usecols=SER)
    f = answer("q1148", "How many oil and gas wells were drilled in America in February 2026, against February of each year held?",
               "Refused: the table holds rigs at work (rotary and well service rigs), not wells drilled, and no public table of the warehouse holds wells drilled by month. Rigs were asked in q352.",
               [], [], [T], "", status="refused")
    set_("q1148", f, "variables_held", ";".join(sorted(d.variable.unique()))); set_("q1148", f, "last_month", d.ts_utc.str[:7].max()); set_("q1148", f, "wells_held", "no")

    # ---------------- q1149
    T = "epa_rfs_fuel_annual"
    d = S(read(T, usecols=SER + ["x_fuel_category"]), ["x_fuel_category"])
    d = d[d.variable == "batch_volume"].copy(); d["y"] = d.ts_utc.str[:4]; d["gas"] = d.x_fuel_category.str.contains("Natural Gas")
    gas = d[d.gas].groupby("y").value.sum(); allf = d.groupby("y").value.sum()
    rows = [row(T, r.entity, "batch_volume", r.ts_utc, r.value, "renewable natural gas, gallons" if r.gas else "other renewable fuel, gallons", r.x_fuel_category) for r in d.itertuples()]
    f = answer("q1149", "How much renewable natural gas went into America's fuel in 2025, against 2015, and how much of all renewable fuel was it?", "", [], rows, [T],
               "EPA's Renewable Fuel Standard (EMTS), the volume of each fuel category's batches by RIN year, gallons; renewable natural gas (compressed, liquefied, and the RNG category "
               "EPA opened in 2024) in ethanol-equivalent gallons (77,000 Btu each), as EPA counts it. 2026 is the year to date. Renewable natural gas used as vehicle fuel only.")
    for y in ("2015", "2020", "2024", "2025", "2026"):
        set_("q1149", f, f"gas_gal_{y}", float(gas[y])); set_("q1149", f, f"all_gal_{y}", float(allf[y]))
    set_("q1149", f, "times_2025_vs_2015", float(gas["2025"] / gas["2015"])); set_("q1149", f, "share_2025_pct", float(100 * gas["2025"] / allf["2025"]))
    set_("q1149", f, "share_2015_pct", float(100 * gas["2015"] / allf["2015"])); set_("q1149", f, "change_2025_vs_2024_pct", pc(gas["2025"], gas["2024"]))
    set_("q1149", f, "max_year_gas", first_max({y: float(v) for y, v in gas.items() if y < "2026"}))
    A["q1149"]["sentence"] = (f"{f['gas_gal_2025'] / 1e9:.2f} billion gallon-equivalents of renewable natural gas went into America's vehicle fuel in 2025, {f['times_2025_vs_2015']:.1f} times 2015's "
                              f"{f['gas_gal_2015'] / 1e6:.0f} million and the most of any year; it was {f['share_2025_pct']:.1f}% of all renewable fuel, against {f['share_2015_pct']:.1f}% in 2015.")

    # ---------------- q1150
    T = "lbnl_ppa_prices"
    d = S(read(T), ["event_date", "x_technology", "x_region"]); d["p"] = num(d.price).astype(float)
    newest = {t: d[d.x_technology == t].event_date.max() for t in ("wind", "solar")}
    d = d[d.event_date >= "2023-01-01"]
    rows = [row(T, r.event_id, "price", r.event_date + "T00:00:00Z", r.p, r.x_technology, r.x_region) for r in d.itertuples()]
    f = answer("q1150", "In which region of America did wind contracts, and solar contracts, sign at the lowest price in the newest years held (2023 to June 2025)?", "", [], rows, [T],
               "LBNL's power purchase agreements, the price levelized over each contract's term, executed from 1 January 2023 to the newest held (wind March 2025, solar June 2025); wind "
               "in 2025 dollars and solar in 2024 dollars, as LBNL gives them; regions as LBNL names them. Few contracts a region: a mean is given only for regions with three or more.")
    g = d.groupby(["x_technology", "x_region"]).p
    for (t, reg), s in g:
        k = reg.replace(" ", "_").replace("(", "").replace(")", "")
        set_("q1150", f, f"{t}_{k}_n", int(len(s))); set_("q1150", f, f"{t}_{k}_mean", float(s.mean())); set_("q1150", f, f"{t}_{k}_min", float(s.min()))
    for t in ("wind", "solar"):
        z = d[d.x_technology == t]
        set_("q1150", f, f"{t}_contracts", int(len(z)))
        mins = z.groupby("x_region").p.min().to_dict(); set_("q1150", f, f"{t}_lowest_contract_region", first_min(mins)); set_("q1150", f, f"{t}_lowest_contract", float(min(mins.values())))
        gg = z.groupby("x_region").p; means = {k: float(s.mean()) for k, s in gg if len(s) >= 3}
        set_("q1150", f, f"{t}_lowest_mean_region_3plus", first_min(means)); set_("q1150", f, f"{t}_lowest_mean_3plus", min(means.values()))
        set_("q1150", f, f"{t}_newest", newest[t])
    A["q1150"]["sentence"] = (f"In the West outside the grid operators' markets: of the {f['solar_contracts']} solar contracts signed from 2023, the {f['solar_West_non-ISO_n']} there averaged "
                              f"${f['solar_West_non-ISO_mean']:.0f} a MWh (the lowest ${f['solar_lowest_contract']:.0f}), against ${f['solar_NYISO_mean']:.0f} in New York ({f['solar_NYISO_n']}); the cheapest of the "
                              f"{f['wind_contracts']} wind contracts was there too (${f['wind_lowest_contract']:.0f}), though New York's {f['wind_NYISO_n']} averaged ${f['wind_NYISO_mean']:.0f}.")

    # ================= BH3. Storms, platforms, plants and grids
    # ---------------- q1151
    T = "nhc_hurdat2_track_points"
    d = S(read(T, usecols=["event_date", "event_type", "x_storm_id", "x_storm_name", "x_basin", "x_time_utc"]), ["event_date", "event_type", "x_storm_id", "x_storm_name", "x_basin", "x_time_utc"])
    d = d[(d.x_basin == "atlantic") & (d.x_storm_id.str[-4:] >= "2000") & (d.x_storm_id.str[-4:] <= "2025")]
    name = dict(zip(d.x_storm_id, d.x_storm_name))
    t = d[d.event_type.isin(["tropical_storm", "hurricane", "subtropical_storm"])].copy()
    t["t"] = pd.to_datetime(t.event_date + t.x_time_utc.str.zfill(4), format="%Y-%m-%d%H%M")
    gd = t.groupby("x_storm_id").t.agg(["min", "max"]); dur = ((gd["max"] - gd["min"]).dt.total_seconds() / 86400).to_dict()
    o = sorted(dur, key=lambda s: (-dur[s], s))
    rows = [row(T, "nhc:" + s, "days at tropical storm strength or more", f"{s[-4:]}-01-01T00:00:00Z", dur[s], "storm duration (days)", name[s]) for s in o]
    f = answer("q1151", "Which Atlantic storms from 2000 to 2025 lasted the longest, and how long did 2025's longest last?", "", [], rows, [T],
               "NOAA's HURDAT2 best tracks, Atlantic basin, storms numbered 2000 to 2025: a storm's days run from its first to its last six-hourly fix at tropical or subtropical storm "
               "strength or more (winds of 34 knots or more), so its days as a depression, a low or an extratropical storm are left out.")
    set_("q1151", f, "storms", len(dur))
    for i, s in enumerate(o[:5]):
        set_("q1151", f, f"rank{i + 1}", s); set_("q1151", f, f"rank{i + 1}_name", name[s]); set_("q1151", f, f"rank{i + 1}_days", dur[s])
    y25 = [s for s in o if s.endswith("2025")]
    set_("q1151", f, "storms_2025", len(y25)); set_("q1151", f, "longest_2025", y25[0]); set_("q1151", f, "longest_2025_name", name[y25[0]]); set_("q1151", f, "longest_2025_days", dur[y25[0]])
    set_("q1151", f, "rank_of_2025_longest", o.index(y25[0]) + 1); set_("q1151", f, "mean_days", float(sum(dur.values()) / len(dur)))
    A["q1151"]["sentence"] = (f"Nadine (2012) lasted the longest of the {f['storms']} Atlantic storms from 2000 to 2025: {f['rank1_days']:.2f} days at tropical storm strength or more; Kyle (2002) "
                              f"{f['rank2_days']:.2f}, Ivan (2004) {f['rank3_days']:.1f}. 2025's longest, Erin, lasted {f['longest_2025_days']:.2f} days ({f['rank_of_2025_longest']}{'nd' if f['rank_of_2025_longest'] % 10 == 2 else 'th'} longest); "
                              f"the average storm lasted {f['mean_days']:.1f}.")

    # ---------------- q1152
    T = "bsee_offshore_incidents"
    d = S(read(T, usecols=["event_date"]), ["event_date"]); d["mm"] = d.event_date.str[5:7]; d["y"] = d.event_date.str[:4]
    ys = sorted(d.y.unique()); m = d.groupby("mm").size(); yc = d.groupby("y").size()
    rows = [row(T, "bsee:incidents", "incidents", f"2018-{k}-01T00:00:00Z", v, "incidents begun in the month of the year, 2018 and 2020 to 2024", k) for k, v in m.items()]
    f = answer("q1152", "In which months of the year did America's offshore oil and gas platforms report the most incidents, 2018 to 2024, and how quiet is December?", "", [], rows, [T],
               "BSEE's offshore incident statistics, every incident reported (fires, injuries, lifting, gas releases, collisions and others), by the month of the year it happened. "
               "The table holds 2018 and 2020 to 2024 (2019 is not held); per day divides by the days of that month over the six years.")
    set_("q1152", f, "incidents", int(len(d))); set_("q1152", f, "years", ";".join(ys))
    dd = {}
    for k, v in m.items():
        n = sum(calendar.monthrange(int(y), int(k))[1] for y in ys); dd[k] = v / n
        set_("q1152", f, f"m{k}", int(v)); set_("q1152", f, f"per_day_m{k}", float(dd[k]))
    set_("q1152", f, "fewest_month", first_min(m.to_dict())); set_("q1152", f, "most_month", first_max(m.to_dict()))
    set_("q1152", f, "fewest_per_day_month", first_min(dd)); set_("q1152", f, "most_per_day_month", first_max(dd))
    for k, v in yc.items():
        set_("q1152", f, f"y{k}", int(v))
    A["q1152"]["sentence"] = (f"December is the quietest month on America's offshore platforms: {f['m12']} incidents in the six years held (2018, 2020 to 2024), {f['per_day_m12']:.2f} a day, against "
                              f"{f['per_day_m02']:.2f} a day in February, the busiest; the yearly count doubled, from {f['y2018']} in 2018 to {f['y2024']:,} in 2024.")
    assert (f["fewest_per_day_month"], f["most_per_day_month"]) == ("12", "02")

    # ---------------- q1153
    T = "nrc_rop_findings"
    d = S(read(T, usecols=["event_date", "parties", "status"]), ["event_date", "parties", "status"])
    d = d[(d.event_date.str[:4] >= "2015") & (d.event_date.str[:4] <= "2024")]
    c = d.groupby("parties").size().to_dict(); ag = d[~d.status.isin(["green", ""])].groupby("parties").size().to_dict()
    rows = [row(T, "nrc_rop:" + p, "findings", "2015-01-01T00:00:00Z", n, "findings issued 2015 to 2024", p) for p, n in c.items()]
    rows += [row(T, "nrc_rop:" + p, "findings more serious than green", "2015-01-01T00:00:00Z", n, "findings more serious than green, 2015 to 2024", p) for p, n in ag.items()]
    f = answer("q1153", "Which of America's nuclear plants had the most inspection findings from 2015 to 2024, and how many of them were more serious than green?", "", [], rows, [T],
               "The NRC's Reactor Oversight Process findings and violations, issued 2015 to 2024, by site as the NRC names it; green is the least serious; white, yellow, red and "
               "'greater than green' are counted as more serious. A site may hold several reactors, and the count says nothing of a finding's weight beyond its colour.")
    o = sorted(c, key=lambda s: (-c[s], s))
    set_("q1153", f, "findings", int(len(d))); set_("q1153", f, "sites", len(c))
    for i, s in enumerate(o[:5]):
        set_("q1153", f, f"rank{i + 1}", s); set_("q1153", f, f"rank{i + 1}_n", int(c[s])); set_("q1153", f, f"rank{i + 1}_above_green", int(ag.get(s, 0)))
    og = sorted(ag, key=lambda s: (-ag[s], s))
    set_("q1153", f, "above_green", int(sum(ag.values()))); set_("q1153", f, "above_green_top", og[0]); set_("q1153", f, "above_green_top_n", int(ag[og[0]]))
    for k, v in d.groupby("status").size().items():
        set_("q1153", f, f"status_{k.replace(' ', '_') or 'blank'}", int(v))
    A["q1153"]["sentence"] = (f"Grand Gulf in Mississippi had the most inspection findings of America's {f['sites']} nuclear sites from 2015 to 2024, {f['rank1_n']}, {f['rank1_above_green']} of them more serious "
                              f"than green; River Bend {f['rank2_n']}, Comanche Peak {f['rank3_n']}. Of all {f['findings']:,} findings, {f['above_green']} were more serious than green; Davis-Besse had the most "
                              f"of those ({f['above_green_top_n']}).")

    # ---------------- q1154
    T = "grid_all_alerts"
    d = S(read(T, usecols=["event_date", "x_input_table", "x_grid"]), ["event_date", "x_input_table", "x_grid"])
    d = d[d.event_date.str[5:7].isin(["12", "01", "02"])].copy(); d["day"] = d.event_date.str[:10]
    d["key"] = d.x_input_table.where(d.x_input_table != "doe_oe417_events", "oe417:" + d.x_grid.replace("", "none"))
    rows = [row(T, "alerts:" + r.key, "winter day with an alert", r.day + "T00:00:00Z", 1, "a winter day with an entry", r.key) for r in d.drop_duplicates(["key", "day"]).itertuples()]
    f = answer("q1154", "Which of America's grids have called alerts in December, January and February, and on how many winter days since 1998?", "", [], rows, [T],
               "The ERW's table of grid alerts, which joins CAISO's grid emergencies history (1998 on), ERCOT's grid notices (2011 on) and DOE's OE-417 electric emergency and disturbance "
               "reports (by NERC region; those include weather damage, vandalism and other disturbances, not only calls on supply). A day is counted once a source; winter is December "
               "to February, a winter named by the year of its January.")
    for k, g in d.groupby("key"):
        set_("q1154", f, f"days_{k}", int(g.day.nunique()))
    for k, g in d.groupby("x_input_table"):
        set_("q1154", f, f"days_table:{k}", int(g.day.nunique()))
    set_("q1154", f, "days_all", int(d.groupby("x_input_table").day.unique().explode().nunique()))
    for t_ in ("caiso_grid_emergencies", "ercot_grid_notices"):
        z = d[d.x_input_table == t_].day
        set_("q1154", f, f"last_{t_}", z.max()); set_("q1154", f, f"first_{t_}", z.min())
        set_("q1154", f, f"winters_{t_}", int(z.map(lambda x: int(x[:4]) + (1 if x[5:7] == "12" else 0)).nunique()))
    A["q1154"]["sentence"] = (f"California's grid operator called winter notices on {f['days_caiso_grid_emergencies']} December to February days in {f['winters_caiso_grid_emergencies']} winters since 1998, the last "
                              f"on {f['last_caiso_grid_emergencies']}; Texas's on {f['days_ercot_grid_notices']} days in {f['winters_ercot_grid_notices']} winters since 2011, the last on {f['last_ercot_grid_notices']}. "
                              f"DOE's emergency and disturbance reports name the West (WECC) on {f['days_oe417:WECC']} winter days, the Southeast (SERC) on {f['days_oe417:SERC']}.")

    # ---------------- q1155
    T = "eia930_demand_growth"
    d = read(T, usecols=SER)
    a = {(r.entity.split(":")[1], r.ts_utc[:4]): float(r.value) for r in d[(d.variable == "avg_demand_mw") & d.ts_utc.str[:4].isin(["2019", "2025"])].itertuples()}
    gr = {r.entity.split(":")[1]: float(r.value) for r in d[(d.variable == "avg_demand_growth_since_2019_pct") & (d.ts_utc.str[:4] == "2025")].itertuples()}
    rows = [row(T, "eia930:" + e, "avg_demand_mw", f"{y}-01-01T00:00:00Z", v, "average demand in the year (MW)", f"{e} {y}") for (e, y), v in a.items()]
    f = answer("q1155", "How many of America's grids used more electricity in 2025 than in 2019, and which grew the most over the six years?", "", [], rows, [T],
               "The ERW's demand growth table, built from EIA-930's hourly demand of each balancing authority: the average demand of the year (MW), 2019 against 2025, for the seven grid "
               "operators' areas (CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM, SPP) and the lower 48 in all. Average demand is energy over the year's hours.")
    g = {e: pc(a[(e, "2025")], a[(e, "2019")]) for (e, y) in a if y == "2025" and (e, "2019") in a}
    isos = {e: v for e, v in g.items() if e != "US48"}
    set_("q1155", f, "grids", len(isos)); set_("q1155", f, "grids_grown", sum(1 for v in isos.values() if v > 0))
    set_("q1155", f, "top", first_max(isos)); set_("q1155", f, "bottom", first_min(isos))
    for e in g:
        set_("q1155", f, f"growth_{e}", g[e]); set_("q1155", f, f"avg_mw_2019_{e}", a[(e, "2019")]); set_("q1155", f, f"avg_mw_2025_{e}", a[(e, "2025")]); set_("q1155", f, f"table_growth_{e}", gr[e])
    ya = {(r.entity.split(":")[1], r.ts_utc[:4]): float(r.value) for r in d[d.variable == "avg_demand_mw"].itertuples()}
    for (e, y), v in sorted(ya.items()):
        set_("q1155", f, f"avg_mw_y{y}_{e}", v)
        if y not in ("2019", "2025"):
            rows.append(row(T, "eia930:" + e, "avg_demand_mw", f"{y}-01-01T00:00:00Z", v, "average demand in the year (MW)", f"{e} {y}"))
        p = str(int(y) - 1)
        if (e, p) in ya:
            set_("q1155", f, f"yoy_{y}_{e}", pc(v, ya[(e, p)]))
    for e in sorted({e for e, _ in ya}):
        set_("q1155", f, f"years_grown_{e}", sum(1 for (e2, y), v in ya.items() if e2 == e and (e, str(int(y) - 1)) in ya and v > ya[(e, str(int(y) - 1))]))
    A["q1155"]["sentence"] = (f"{f['grids_grown']} of the {f['grids']} grid operators' areas used more electricity in 2025 than in 2019. Texas's grew the most, {f['growth_ERCO']:+.1f}% (an average "
                              f"{f['avg_mw_2025_ERCO'] / 1e3:.1f} GW from {f['avg_mw_2019_ERCO'] / 1e3:.1f}), then the central plains' (SPP, {f['growth_SWPP']:+.1f}%); New York's ({f['growth_NYIS']:+.1f}%) and New England's "
                              f"({f['growth_ISNE']:+.1f}%) used less. The lower 48: {f['growth_US48']:+.1f}%.")

    # ================= BH4. Islands and small countries
    # ---------------- q1156
    T = "hagstova_faroe_electricity_annual"
    d = read(T, usecols=SER); d = d[d.variable == "sales"].copy(); d["k"] = d.entity.str.split(":").str[-1]; d["y"] = d.ts_utc.str[:4]
    s = d.pivot_table(index="k", columns="y", values="value", aggfunc="sum")
    rows = [row(T, r.entity, "sales", r.ts_utc, r.value, "electricity sold (MWh)", r.k) for r in d[d.y.isin(["2015", "2025"])].itertuples()]
    rows += [row(T, r.entity, "sales", r.ts_utc, r.value, "electricity sold, fish farming and homes (MWh)", r.k) for r in d[d.k.isin(["fisheries_aquaculture", "households"])].itertuples()]
    f = answer("q1156", "Who used the Faroe Islands' electricity in 2025, homes, fishing and industry or others, against 2015?", "", [], rows, [T],
               "Statistics Faroe Islands (Hagstova), electricity sold by consumer group, MWh, annual (UO03030); 'fisheries and aquaculture' is Hagstova's group of agriculture, "
               "fish industry, aquaculture and resource companies.")
    for k in s.index:
        for y in ("2015", "2025"):
            set_("q1156", f, f"{k}_{y}", float(s.loc[k, y]))
    fi, ho, tt = s.loc["fisheries_aquaculture"], s.loc["households"], s.loc["total_sales"]
    set_("q1156", f, "fish_share_2025_pct", float(100 * fi["2025"] / tt["2025"])); set_("q1156", f, "homes_share_2025_pct", float(100 * ho["2025"] / tt["2025"]))
    set_("q1156", f, "fish_times_2015", float(fi["2025"] / fi["2015"]))
    over = sorted(y for y in ho.dropna().index if pd.notna(fi.get(y)) and fi[y] > ho[y])
    set_("q1156", f, "first_year_fish_over_homes", over[0] if over else ""); set_("q1156", f, "years_fish_over_homes", len(over))
    assert over == [str(y) for y in range(int(over[0]), 2026)], over
    set_("q1156", f, "top_group_2025", first_max({k: float(s.loc[k, "2025"]) for k in s.index if k != "total_sales"})); set_("q1156", f, "fish_first_year", fi.dropna().index.min())
    A["q1156"]["sentence"] = (f"Fish farms and fish plants: in 2025 they bought {f['fish_share_2025_pct']:.0f}% of the Faroe Islands' electricity ({f['fisheries_aquaculture_2025'] / 1e3:.1f} GWh), "
                              f"{f['fish_times_2015']:.1f} times 2015's, against {f['homes_share_2025_pct']:.0f}% for homes ({f['households_2025'] / 1e3:.1f} GWh). They have used more than homes every year since "
                              f"{f['first_year_fish_over_homes']}.")
    assert f["top_group_2025"] == "fisheries_aquaculture"

    # ---------------- q1157
    T = "asub_aland_electricity_annual"
    d = read(T, usecols=SER); d["k"] = d.entity.str.split(":").str[-1]; d["y"] = d.ts_utc.str[:4]
    v = d.pivot_table(index="k", columns="y", values="value", aggfunc="sum")
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, r.variable + " (MWh)", f"{r.k} {r.y}") for r in d.itertuples()]
    f = answer("q1157", "How much of the Åland Islands' electricity came by cable from Sweden or Finland in 2025, against 2000?", "", [], rows, [T],
               "Statistics and Research Åland (ÅSUB), electricity supply by origin, MWh, annual: imports from Sweden and from Finland by cable, and the islands' own wind, solar, bioenergy "
               "and oil generation; physical flows, not trade.")
    for y in ("2000", "2025"):
        imp = float(v.loc["import_sweden", y] + v.loc["import_finland", y])
        set_("q1157", f, f"imports_{y}", imp); set_("q1157", f, f"supply_{y}", float(v.loc["total", y])); set_("q1157", f, f"import_share_{y}_pct", 100 * imp / float(v.loc["total", y]))
        set_("q1157", f, f"sweden_{y}", float(v.loc["import_sweden", y])); set_("q1157", f, f"finland_{y}", float(v.loc["import_finland", y])); set_("q1157", f, f"wind_{y}", float(v.loc["wind", y]))
        set_("q1157", f, f"wind_share_{y}_pct", float(100 * v.loc["wind", y] / v.loc["total", y]))
    sh = (100 * (v.loc["import_sweden"] + v.loc["import_finland"]) / v.loc["total"]).dropna().to_dict()
    set_("q1157", f, "lowest_import_share_year", first_min(sh)); set_("q1157", f, "lowest_import_share_pct", float(min(sh.values())))
    A["q1157"]["sentence"] = (f"{f['import_share_2025_pct']:.0f}% of the Åland Islands' electricity came by cable in 2025, almost all from Sweden ({f['sweden_2025'] / 1e3:.1f} of {f['imports_2025'] / 1e3:.1f} GWh), "
                              f"the least of any year held, against {f['import_share_2000_pct']:.0f}% in 2000; their own wind made {f['wind_share_2025_pct']:.0f}% ({f['wind_share_2000_pct']:.0f}% in 2000).")
    assert f["lowest_import_share_year"] == "2025"

    # ---------------- q1158
    T = "statec_lu_electricity_trade_annual"
    d = read(T, usecols=SER); d["k"] = d.entity.str.split(":").str[-1]; d["y"] = d.ts_utc.str[:4]
    v = d.pivot_table(index="k", columns="y", values="value", aggfunc="sum")
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, r.variable + " (MWh)", f"{r.k} {r.y}") for r in d[d.k.isin(["l01", "l02", "sl01", "sl02", "sl03"])].itertuples()]
    f = answer("q1158", "From which countries did Luxembourg bring its electricity in 2024, and how did Germany's share change since 1990?", "", [], rows, [T],
               "STATEC, Luxembourg's electricity imports and exports by country, MWh, annual, to 2024 (the newest held); imports from Belgium, France and Germany, and the total.")
    for k, n in (("l01", "imports"), ("sl01", "belgium"), ("sl02", "france"), ("sl03", "germany")):
        set_("q1158", f, f"{n}_2024", float(v.loc[k, "2024"])); set_("q1158", f, f"{n}_1990", float(v.loc[k, "1990"]))
    de = (100 * v.loc["sl03"] / v.loc["l01"]).dropna().to_dict()
    set_("q1158", f, "germany_share_2024_pct", float(de["2024"])); set_("q1158", f, "germany_share_1990_pct", float(de["1990"]))
    set_("q1158", f, "germany_share_lowest_year", first_min(de)); set_("q1158", f, "germany_share_lowest_pct", float(min(de.values())))
    set_("q1158", f, "france_share_2024_pct", float(100 * v.loc["sl02", "2024"] / v.loc["l01", "2024"])); set_("q1158", f, "france_share_2023_pct", float(100 * v.loc["sl02", "2023"] / v.loc["l01", "2023"]))
    set_("q1158", f, "france_times_2023", float(v.loc["sl02", "2024"] / v.loc["sl02", "2023"])); set_("q1158", f, "exports_2024", float(v.loc["l02", "2024"]))
    A["q1158"]["sentence"] = (f"Mostly from Germany: {f['germany_share_2024_pct']:.0f}% of the {f['imports_2024'] / 1e6:.2f} TWh Luxembourg brought in in 2024, against {f['germany_share_1990_pct']:.0f}% in 1990; "
                              f"Belgium {f['belgium_2024'] / 1e6:.2f} TWh. France's part jumped to {f['france_share_2024_pct']:.0f}% from {f['france_share_2023_pct']:.1f}% in 2023 ({f['france_times_2023']:.1f} times).")

    # ---------------- q1159
    T = "stat_tj_tajikistan_electricity_annual"
    d = read(T, usecols=SER)
    o = {r.ts_utc[:4]: float(r.value) for r in d[d.entity == "tajstat:tj:output"].itertuples()}
    h = {r.ts_utc[:4]: float(r.value) for r in d[d.entity == "tajstat:tj:hydro"].itertuples()}
    rows = [row(T, "tajstat:tj:output", "generation", f"{y}-01-01T00:00:00Z", x, "electricity made (MWh)", y) for y, x in o.items()]
    f = answer("q1159", "How much electricity did Tajikistan make in 2025, against 1991, and in which year the least?", "", [], rows, [T],
               "Tajikistan's statistics agency, the electricity balance (analytical table 11), output in billion kWh (held as MWh), 1991 to 2025; rounded by the agency to 0.1 billion kWh.")
    set_("q1159", f, "output_2025", o["2025"]); set_("q1159", f, "output_1991", o["1991"]); set_("q1159", f, "change_pct", pc(o["2025"], o["1991"]))
    set_("q1159", f, "least_year", first_min(o)); set_("q1159", f, "least", min(o.values())); set_("q1159", f, "most_year", first_max(o)); set_("q1159", f, "years", len(o))
    set_("q1159", f, "hydro_share_2025_pct", 100 * h["2025"] / o["2025"]); set_("q1159", f, "output_2024", o["2024"]); set_("q1159", f, "change_2025_vs_2024_pct", pc(o["2025"], o["2024"]))
    A["q1159"]["sentence"] = (f"Tajikistan made {f['output_2025'] / 1e6:.1f} TWh of electricity in 2025, the most of the {f['years']} years held and {f['change_pct']:+.0f}% on 1991 ({f['output_1991'] / 1e6:.1f}); "
                              f"the least was {f['least'] / 1e6:.1f} TWh in {f['least_year']}. Water made {f['hydro_share_2025_pct']:.0f}% of it.")

    # ---------------- q1160
    T = "eurostat_data_centre_electricity_annual"
    d = S(read(T, usecols=SER + ["x_geo_code"]), ["x_geo_code"]); d["y"] = d.ts_utc.str[:4]
    v = d.pivot_table(index="x_geo_code", columns="y", values="value", aggfunc="sum")
    rows = [row(T, r.entity, "electricity_consumption", r.ts_utc, r.value, "data centres' electricity (MWh)", f"{r.x_geo_code} {r.y}") for r in d.itertuples()]
    f = answer("q1160", "Which European countries' data centres used the most electricity in 2024, and how much did each grow since 2020?", "", [], rows, [T],
               "Eurostat's electricity consumed by data centres (isoc_env_ict_nrg), annual, MWh from Eurostat's GWh; few countries report before 2022 (5 in 2020), and some print zero "
               "where nothing was measured: a zero is named, not counted as use. Growth since 2020 only where both years are held above zero.")
    p = v["2024"].dropna(); p = p[p > 0].to_dict()
    o = sorted(p, key=lambda g: (-p[g], g))
    set_("q1160", f, "countries_2024_positive", len(p)); set_("q1160", f, "zeros_2024", int((v["2024"] == 0).sum()))
    for i, g in enumerate(o[:6]):
        set_("q1160", f, f"rank{i + 1}", g); set_("q1160", f, f"rank{i + 1}_mwh", float(p[g]))
    both = v[(v["2020"] > 0) & (v["2024"] > 0)]
    for g in both.index:
        set_("q1160", f, f"growth_2020_2024_{g}_pct", pc(both.loc[g, "2024"], both.loc[g, "2020"]))
    set_("q1160", f, "countries_with_2020", int((v["2020"] > 0).sum())); set_("q1160", f, "de_2022", float(v.loc["DE", "2022"]))
    set_("q1160", f, "de_growth_2022_2024_pct", pc(v.loc["DE", "2024"], v.loc["DE", "2022"])); set_("q1160", f, "ie_2020", float(v.loc["IE", "2020"]))
    A["q1160"]["sentence"] = (f"Germany's data centres used the most electricity of the {f['countries_2024_positive']} European countries reporting in 2024, {f['rank1_mwh'] / 1e6:.1f} TWh "
                              f"({f['de_growth_2022_2024_pct']:+.0f}% on 2022); Ireland's {f['rank2_mwh'] / 1e6:.1f} TWh, {f['growth_2020_2024_IE_pct']:+.0f}% on 2020, then the Netherlands "
                              f"({f['rank3_mwh'] / 1e6:.1f}) and France ({f['rank4_mwh'] / 1e6:.1f}). Only {f['countries_with_2020']} countries reported for 2020.")
    assert (f["rank1"], f["rank2"]) == ("DE", "IE")

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bh.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBH.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
