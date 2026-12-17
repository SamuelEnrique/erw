"""Chain 920, Part BN, route 1: answer the twenty questions of questions_bn.md (q1261 to q1280) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1261.csv to q1280.csv,
their .py and .do files, and answersBN.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bn.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1261, 1281)]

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

    def mdays(ym):
        return calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1]

    MONTH = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    SER = ["entity", "variable", "ts_utc", "value"]
    import datetime
    import statistics

    def order(dct, high=True):
        return sorted(dct, key=lambda k: (-dct[k], k) if high else (dct[k], k))

    # ================= BN1. The home and the bill
    # ---------------- q1261
    T = "eia861m_utility_sales_monthly"
    parts = []
    for c in read(T, usecols=SER + ["node", "x_utility_number"], chunks=True):
        c = c[c.variable.isin(["residential_revenue", "residential_sales", "residential_customers"])]
        parts.append(c[((c.ts_utc.str[:4] >= "2017") & (c.ts_utc.str[:4] <= "2026") & (c.ts_utc.str[5:7] <= "07"))])
    d = pd.concat(parts); d["u"] = d.x_utility_number.astype(str); d["y"] = d.ts_utc.str[:4]; d["m"] = d.ts_utc.str[5:7]; d["v"] = num(d.value)
    d = d[d.v.notna()]
    cu = d[(d.variable == "residential_customers") & (d.ts_utc.str[:7] == "2026-07")].groupby("u").v.sum()
    nm = dict(d[d.ts_utc.str[:7] == "2026-07"].groupby("u").node.last())
    rs = d[d.variable.isin(["residential_revenue", "residential_sales"])]
    s = rs.groupby(["u", "y", "variable"]).v.sum(); nmo = rs.groupby(["u", "y"]).m.nunique()
    big = [u for u in cu.index if cu[u] >= 1e6 and nmo.get((u, "2026"), 0) == 7 and nmo.get((u, "2019"), 0) == 7
           and s.get((u, "2026", "residential_sales"), 0) > 0 and s.get((u, "2019", "residential_sales"), 0) > 0]
    p26 = {u: float(s[(u, "2026", "residential_revenue")] / s[(u, "2026", "residential_sales")] / 10) for u in big}
    p19 = {u: float(s[(u, "2019", "residential_revenue")] / s[(u, "2019", "residential_sales")] / 10) for u in big}
    o = order(p26)
    rows = [row(T, f"eia861m:{u}", "residential_cents_per_kwh_jan_jul", f"{y}-01-01T00:00:00Z", (p26 if y == "2026" else p19)[u],
                f"{nm[u]}: residential revenue over residential sales, January to July (cents a kWh)", f"{u} {y}") for u in o for y in ("2019", "2026")]
    f = answer("q1261", "Of the American utilities serving a million homes or more, whose homes paid the most for a kilowatt-hour from January to July 2026, and how much more than in the same months of 2019?",
               "", [], rows, [T],
               "Form EIA-861M, each sampled utility's residential revenue over its residential sales, January to July, summed over its states: the average a home paid "
               "for a kilowatt-hour, every charge on the bill included, in dollars as paid. The utilities with a million residential customers or more in July 2026.")
    set_("q1261", f, "utilities", len(big))
    for i, u in enumerate(o[:3]):
        set_("q1261", f, f"rank{i + 1}", u); set_("q1261", f, f"rank{i + 1}_name", nm[u]); set_("q1261", f, f"rank{i + 1}_cents_2026", p26[u]); set_("q1261", f, f"rank{i + 1}_cents_2019", p19[u])
        set_("q1261", f, f"rank{i + 1}_change_pct", pc(p26[u], p19[u])); set_("q1261", f, f"rank{i + 1}_homes_2026_07", float(cu[u]))
    set_("q1261", f, "lowest", o[-1]); set_("q1261", f, "lowest_name", nm[o[-1]]); set_("q1261", f, "lowest_cents_2026", p26[o[-1]])
    s_all = rs.groupby(["y", "variable"]).v.sum()
    for y in map(str, range(2017, 2027)):
        usc = float(s_all[(y, "residential_revenue")] / s_all[(y, "residential_sales")] / 10)
        set_("q1261", f, f"us_cents_{y}", usc)
        rows.append(row(T, "eia861m:all", "residential_cents_per_kwh_jan_jul", f"{y}-01-01T00:00:00Z", usc, "every utility EIA-861M lists: residential revenue over residential sales, January to July (cents a kWh)", f"all {y}"))
        for i, u in enumerate(o[:2]):
            cy = float(s[(u, y, "residential_revenue")] / s[(u, y, "residential_sales")] / 10)
            set_("q1261", f, f"rank{i + 1}_cents_{y}", cy); set_("q1261", f, f"rank{i + 1}_times_us_{y}", cy / usc)
            if y not in ("2019", "2026"):
                rows.append(row(T, f"eia861m:{u}", "residential_cents_per_kwh_jan_jul", f"{y}-01-01T00:00:00Z", cy, f"{nm[u]}: residential revenue over residential sales, January to July (cents a kWh)", f"{u} {y}"))
    g = {u: pc(p26[u], p19[u]) for u in big}
    set_("q1261", f, "most_risen", first_max(g)); set_("q1261", f, "most_risen_name", nm[first_max(g)]); set_("q1261", f, "most_risen_pct", g[first_max(g)])
    A["q1261"]["sentence"] = (f"Of the {len(big)} American utilities serving a million homes or more, Consolidated Edison's homes in New York paid the most for a kilowatt-hour from January "
                              f"to July 2026: {p26[o[0]]:.1f} cents, {f['rank1_change_pct']:.0f}% more than in the same months of 2019 ({p19[o[0]]:.1f} cents). Pacific Gas & Electric's "
                              f"homes came next ({p26[o[1]]:.1f} cents, from {p19[o[1]]:.1f}), then the Long Island Power Authority's ({p26[o[2]]:.1f}). Union Electric's homes in "
                              f"Missouri paid the least, {p26[o[-1]]:.1f} cents; Puget Sound Energy's price rose the most, {g[first_max(g)]:.0f}%. Con Edison's homes paid "
                              f"{f['rank1_times_us_2026']:.2f} times the average of the utilities EIA-861M lists ({f['us_cents_2026']:.1f} cents), against {f['rank1_times_us_2019']:.2f} "
                              f"times in 2019.")
    assert nm[o[0]] == "Consolidated Edison Co-NY Inc" and nm[o[-1]] == "Union Electric Co - (MO)" and nm[first_max(g)] == "Puget Sound Energy Inc"

    # ---------------- q1262
    T = "eia861_net_metering"
    V = ["photovoltaic_installations_residential", "photovoltaic_energy_sold_back_mwh_residential", "battery_pv_paired_installations_residential"]
    parts = []
    for c in read(T, usecols=SER + ["x_state"], chunks=True):
        parts.append(c[c.variable.isin(V) & c.ts_utc.str[:4].isin(["2024", "2025"])])
    d = pd.concat(parts); d["v"] = num(d.value); d = d[d.v.notna()]; d["y"] = d.ts_utc.str[:4]; d["st"] = d.x_state.astype(str)
    s = d.groupby(["variable", "st", "y"]).v.sum()
    pv = s[V[0]]; st = sorted(set(pv.index.get_level_values(0)))
    add = {x: float(pv.get((x, "2025"), 0) - pv.get((x, "2024"), 0)) for x in st}; o = order(add)
    rows = [row(T, f"eia861_nm:{x}", V[0], f"{y}-01-01T00:00:00Z", pv.get((x, y), 0), f"{x}: homes' solar installations net metered (count)", f"{x} {y}") for x in o[:5] for y in ("2024", "2025")]
    f = answer("q1262", "Which state added the most homes sending power from their own solar panels back to the grid in 2025, against 2024?", "", [], rows, [T],
               "EIA-861's net metering table, residential photovoltaic installations by state, summed over the utilities reporting; EIA counts installations from 2021 "
               "(customers before), so 2024 and 2025 are counted alike. An installation is close to a home, not exactly one.")
    for i, x in enumerate(o[:3]):
        set_("q1262", f, f"rank{i + 1}", x); set_("q1262", f, f"rank{i + 1}_added", add[x]); set_("q1262", f, f"rank{i + 1}_2025", float(pv.get((x, "2025"), 0))); set_("q1262", f, f"rank{i + 1}_2024", float(pv.get((x, "2024"), 0)))
    for y in ("2024", "2025"):
        set_("q1262", f, f"us_{y}", float(sum(pv.get((x, y), 0) for x in st)))
        set_("q1262", f, f"us_sold_back_mwh_{y}", float(sum(s.get((V[1], x, y), 0) for x in st))); set_("q1262", f, f"us_with_battery_{y}", float(sum(s.get((V[2], x, y), 0) for x in st)))
        set_("q1262", f, f"ca_sold_back_mwh_{y}", float(s.get((V[1], "CA", y), 0))); set_("q1262", f, f"ca_{y}", float(pv.get(("CA", y), 0)))
    set_("q1262", f, "states", len(st)); set_("q1262", f, "us_added", f["us_2025"] - f["us_2024"]); set_("q1262", f, "states_fell", sum(1 for x in st if add[x] < 0))
    set_("q1262", f, "most_homes_2025", first_max({x: float(pv.get((x, "2025"), 0)) for x in st}))
    # after round Y64: the run of installations from 2021 (EIA counts installations from 2021) and capacity added in 2025
    V4 = ["photovoltaic_installations_residential", "photovoltaic_capacity_mw_residential"]
    parts = []
    for c in read(T, usecols=SER + ["x_state"], chunks=True):
        parts.append(c[c.variable.isin(V4) & (c.ts_utc.str[:4] >= "2021") & (c.ts_utc.str[:4] <= "2025")])
    e4 = pd.concat(parts); e4["v"] = num(e4.value); e4 = e4[e4.v.notna()]; e4["y"] = e4.ts_utc.str[:4]; e4["st"] = e4.x_state.astype(str)
    s4 = e4.groupby(["variable", "st", "y"]).v.sum()
    for x in ("CA", "PR", "FL"):
        for y in map(str, range(2021, 2026)):
            set_("q1262", f, f"installations_{x}_{y}", float(s4.get((V4[0], x, y), 0)))
            if y > "2021":
                set_("q1262", f, f"added_{x}_{y}", float(s4.get((V4[0], x, y), 0) - s4.get((V4[0], x, str(int(y) - 1)), 0)))
            if not (y in ("2024", "2025") and x in o[:5]):
                rows.append(row(T, f"eia861_nm:{x}", V4[0], f"{y}-01-01T00:00:00Z", s4.get((V4[0], x, y), 0), f"{x}: homes' solar installations net metered (count)", f"{x} {y}"))
    cst = sorted({x for (v_, x, y) in s4.index if v_ == V4[1] and y in ("2024", "2025")})
    ma = {x: float(s4.get((V4[1], x, "2025"), 0) - s4.get((V4[1], x, "2024"), 0)) for x in cst}; om = order(ma)
    for i, x in enumerate(om[:3]):
        set_("q1262", f, f"mw_rank{i + 1}", x); set_("q1262", f, f"mw_rank{i + 1}_added", ma[x])
    set_("q1262", f, "pr_mw_rank", om.index("PR") + 1); set_("q1262", f, "pr_mw_2024", float(s4[(V4[1], "PR", "2024")])); set_("q1262", f, "pr_mw_2025", float(s4[(V4[1], "PR", "2025")]))
    for x in om[:5]:
        for y in ("2024", "2025"):
            rows.append(row(T, f"eia861_nm:{x}", V4[1], f"{y}-01-01T00:00:00Z", s4.get((V4[1], x, y), 0), f"{x}: homes' solar capacity net metered (MW)", f"{x} {y}"))
    A["q1262"]["sentence"] = (f"California added the most homes sending power from their own solar panels back to the grid in 2025: {add['CA']:,.0f}, to {f['ca_2025'] / 1e6:.2f} million "
                              f"installations. Puerto Rico added {add['PR']:,.0f} and Florida {add['FL']:,.0f}. The country added {f['us_added']:,.0f}, to {f['us_2025'] / 1e6:.2f} million; "
                              f"installations paired with a battery rose from {f['us_with_battery_2024']:,.0f} to {f['us_with_battery_2025']:,.0f}.")
    assert o[:3] == ["CA", "PR", "FL"]

    # ---------------- q1263
    T = "eia_gas_prices_state_monthly"
    d = read(T, usecols=SER + ["node"]); d = d[(d.variable == "price_residential") & d.ts_utc.str[:4].isin(["2019", "2026"]) & (d.ts_utc.str[5:7] <= "07")].copy()
    d["v"] = num(d.value); d = d[d.v.notna()]; d["a"] = d.entity.str.split(":").str[2]; d["y"] = d.ts_utc.str[:4]; d["nm"] = d.node.str.split(" Price of").str[0]
    nmap = dict(zip(d.a, d.nm)); n_ = d.groupby(["a", "y"]).size(); mn = d.groupby(["a", "y"]).v.mean()
    full = [a for a in nmap if a != "NUS" and n_.get((a, "2026"), 0) == 7 and n_.get((a, "2019"), 0) == 7]
    m26 = {a: float(mn[(a, "2026")]) for a in full}; m19 = {a: float(mn[(a, "2019")]) for a in full}; o = order(m26)
    rows = [row(T, f"eia_gas_price:PRS:{a}", "price_residential_mean_jan_jul", f"{y}-01-01T00:00:00Z", mn[(a, y)], f"{nmap[a]}: homes' natural gas price, the mean of January to July (USD per Mcf)", f"{nmap[a]} {y}")
            for a in o + ["NUS"] for y in ("2019", "2026")]
    f = answer("q1263", "In which state did homes pay the most for natural gas from January to July 2026, and how much against the same months of 2019?", "", [], rows, [T],
               "EIA's price of natural gas delivered to residential consumers, dollars per thousand cubic feet, the plain mean of January to July (not weighted by use; "
               "summer months, when homes use little, are often dearest); the states with all seven months both years, since EIA withholds some.")
    for i, a in enumerate(o[:3]):
        set_("q1263", f, f"rank{i + 1}", nmap[a]); set_("q1263", f, f"rank{i + 1}_2026", m26[a]); set_("q1263", f, f"rank{i + 1}_2019", m19[a]); set_("q1263", f, f"rank{i + 1}_change_pct", pc(m26[a], m19[a]))
    set_("q1263", f, "lowest", nmap[o[-1]]); set_("q1263", f, "lowest_2026", m26[o[-1]]); set_("q1263", f, "states", len(full))
    set_("q1263", f, "us_2026", float(mn[("NUS", "2026")])); set_("q1263", f, "us_2019", float(mn[("NUS", "2019")])); set_("q1263", f, "us_change_pct", pc(mn[("NUS", "2026")], mn[("NUS", "2019")]))
    A["q1263"]["sentence"] = (f"Of the {len(full)} states with every month held, homes in Massachusetts paid the most for natural gas from January to July 2026: ${m26[o[0]]:.2f} per thousand "
                              f"cubic feet on average, {f['rank1_change_pct']:.0f}% more than in the same months of 2019 (${m19[o[0]]:.2f}). Georgia came next (${m26[o[1]]:.2f}), then "
                              f"Texas (${m26[o[2]]:.2f}, from ${m19[o[2]]:.2f}); Montana's homes paid the least (${m26[o[-1]]:.2f}). The country's average was ${f['us_2026']:.2f}, "
                              f"against ${f['us_2019']:.2f}.")
    assert [nmap[a] for a in o[:3]] == ["Massachusetts", "Georgia", "Texas"] and nmap[o[-1]] == "Montana"

    # ---------------- q1264
    T = "census_bps_state_annual"
    d = read(T, usecols=SER + ["node"]); d = d[d.variable.str.startswith("units_") & d.ts_utc.str[:4].isin(["2019", "2025"])].copy(); d["y"] = d.ts_utc.str[:4]
    u = d.groupby(["node", "y"]).value.sum(); st = sorted(set(d.node))
    ch = {x: float(u[(x, "2025")] - u[(x, "2019")]) for x in st}; o = order(ch)
    rows = [row(T, f"census_bps:{x}", "units_all", f"{y}-01-01T00:00:00Z", u[(x, y)], f"{x}: new housing units permitted, every building size", f"{x} {y}") for x in o[:5] + o[-5:] for y in ("2019", "2025")]
    f = answer("q1264", "Which state permitted the most more new homes in 2025 than in 2019, and which the most fewer?", "", [], rows, [T],
               "The Census Bureau's Building Permits Survey, new housing units permitted, every building size summed (one home to five or more), by state, 2019 and 2025. "
               "A permit is not a home built; the survey covers permit-issuing places.")
    for i, x in enumerate(o[:3]):
        set_("q1264", f, f"more{i + 1}", x); set_("q1264", f, f"more{i + 1}_units", ch[x]); set_("q1264", f, f"more{i + 1}_2025", float(u[(x, "2025")])); set_("q1264", f, f"more{i + 1}_2019", float(u[(x, "2019")]))
    for i, x in enumerate(o[::-1][:3]):
        set_("q1264", f, f"fewer{i + 1}", x); set_("q1264", f, f"fewer{i + 1}_units", ch[x]); set_("q1264", f, f"fewer{i + 1}_2025", float(u[(x, "2025")])); set_("q1264", f, f"fewer{i + 1}_2019", float(u[(x, "2019")]))
    set_("q1264", f, "us_2019", float(sum(u[(x, "2019")] for x in st))); set_("q1264", f, "us_2025", float(sum(u[(x, "2025")] for x in st))); set_("q1264", f, "areas", len(st))
    set_("q1264", f, "areas_fewer", sum(1 for x in st if ch[x] < 0))
    A["q1264"]["sentence"] = (f"Florida permitted the most more new homes in 2025 than in 2019: {ch['Florida']:,.0f} more, {u[('Florida', '2025')]:,.0f} in all. North Carolina "
                              f"(+{ch['North Carolina']:,.0f}) and Ohio (+{ch['Ohio']:,.0f}) came next. Washington permitted the most fewer, {-ch['Washington']:,.0f} "
                              f"({u[('Washington', '2025')]:,.0f} against {u[('Washington', '2019')]:,.0f}), then New Jersey and Minnesota; {f['areas_fewer']} of the {len(st) - 1} "
                              f"states and DC permitted fewer. The country permitted {f['us_2025']:,.0f}, against {f['us_2019']:,.0f}.")
    assert len(st) == 51 and "District of Columbia" in st
    assert o[:3] == ["Florida", "North Carolina", "Ohio"] and o[::-1][:3] == ["Washington", "New Jersey", "Minnesota"]

    # ---------------- q1265
    T = "eia861_utility_reliability"
    d = read(T, usecols=SER + ["node"]); d = d[d.variable.isin(["ieee_saidi_with_med", "ieee_customers"]) & d.ts_utc.str[:4].isin(["2015", "2025"])].copy()
    d["v"] = num(d.value); d = d[d.v.notna()]; d["y"] = d.ts_utc.str[:4]
    v = d.set_index(["entity", "variable", "y"]).v; nm = dict(zip(d.entity, d.node))
    big = [e for e in sorted(set(d.entity)) if v.get((e, "ieee_customers", "2025"), 0) >= 1e6 and (e, "ieee_saidi_with_med", "2015") in v.index and (e, "ieee_saidi_with_med", "2025") in v.index]
    ch = {e: float(v[(e, "ieee_saidi_with_med", "2025")] - v[(e, "ieee_saidi_with_med", "2015")]) for e in big}; o = order(ch)
    rows = [row(T, e, "ieee_saidi_with_med", f"{y}-01-01T00:00:00Z", v[(e, "ieee_saidi_with_med", y)], f"{nm[e]}: minutes without power a customer, major events included", f"{e} {y}") for e in o for y in ("2015", "2025")]
    f = answer("q1265", "Which large American utility's customers saw their yearly hours without power rise the most from 2015 to 2025?", "", [], rows, [T],
               "EIA-861 reliability, SAIDI by the IEEE standard with major event days included: the minutes a customer was without power in the year. Each utility's report "
               "for a state, with a million customers or more in 2025 and both years held. A year's figure moves with its storms.")
    for i, e in enumerate(o[:3]):
        set_("q1265", f, f"rank{i + 1}", e); set_("q1265", f, f"rank{i + 1}_name", nm[e]); set_("q1265", f, f"rank{i + 1}_min_2015", float(v[(e, "ieee_saidi_with_med", "2015")]))
        set_("q1265", f, f"rank{i + 1}_min_2025", float(v[(e, "ieee_saidi_with_med", "2025")])); set_("q1265", f, f"rank{i + 1}_customers_2025", float(v[(e, "ieee_customers", "2025")]))
    set_("q1265", f, "utilities", len(big)); set_("q1265", f, "rose", sum(1 for e in big if ch[e] > 0)); set_("q1265", f, "fell_most", o[-1]); set_("q1265", f, "fell_most_min", ch[o[-1]])
    A["q1265"]["sentence"] = (f"Of {len(big)} large American utilities, Union Electric's customers in Missouri saw their time without power rise the most: "
                              f"{f['rank1_min_2025'] / 60:.1f} hours in 2025, against {f['rank1_min_2015'] / 60:.1f} in 2015, major storms included. Southern California Edison's "
                              f"rose from {f['rank2_min_2015'] / 60:.1f} to {f['rank2_min_2025'] / 60:.1f} hours, Consumers Energy's in Michigan from {f['rank3_min_2015'] / 60:.1f} "
                              f"to {f['rank3_min_2025'] / 60:.1f}. {f['rose']} of the {len(big)} rose.")
    assert nm[o[0]] == "Union Electric Co - (MO)" and nm[o[1]] == "Southern California Edison Co"

    # ================= BN2. The drive and the holidays
    # ---------------- q1266
    T = "eia_regional_retail_fuel_prices"
    RG = {"NUS": "U.S.", "R1X": "New England", "R1Y": "Central Atlantic", "R1Z": "Lower Atlantic", "R20": "Midwest", "R30": "Gulf Coast", "R40": "Rocky Mountain", "R50": "West Coast", "SCA": "California"}
    d = read(T, usecols=SER); d = d[d.ts_utc.str[:10].isin(["2019-12-09", "2026-12-07"])].copy()
    k_ = d.entity.str.split(":").str[1].str.split("_"); d["a"] = k_.str[3]; d["fu"] = k_.str[1]; d["y"] = d.ts_utc.str[:4]
    p = d.set_index(["a", "fu", "y"]).value
    rows = [row(T, f"eia:{a}:{fu}", "retail_price", f"{y}-12-01T00:00:00Z", p[(a, fu, y)], f"{RG[a]}: {'diesel' if fu == 'EPD2D' else 'regular gasoline'}, the week of {'7 December 2026' if y == '2026' else '9 December 2019'} (USD a gallon)", f"{a} {fu} {y}")
            for a in RG for fu in ("EPD2D", "EPMR") for y in ("2019", "2026")]
    f = answer("q1266", "In the week of 7 December 2026, how much more did a gallon of diesel cost than a gallon of regular gasoline in each region, against the same week of 2019?", "", [], rows, [T],
               "EIA's weekly retail prices, on-highway diesel and regular gasoline, dollars a gallon, taxes included, the weeks of 7 December 2026 and 9 December 2019 "
               "(the same week of the year); the regions EIA gives both fuels for.")
    gap = {(a, y): float(p[(a, "EPD2D", y)] - p[(a, "EPMR", y)]) for a in RG for y in ("2019", "2026")}
    for a in RG:
        for y in ("2019", "2026"):
            set_("q1266", f, f"gap_{a}_{y}", gap[(a, y)]); set_("q1266", f, f"diesel_{a}_{y}", float(p[(a, "EPD2D", y)])); set_("q1266", f, f"gasoline_{a}_{y}", float(p[(a, "EPMR", y)]))
    g26 = {a: gap[(a, "2026")] for a in RG if a != "NUS"}
    set_("q1266", f, "widest_2026", first_max(g26)); set_("q1266", f, "narrowest_2026", first_min(g26)); set_("q1266", f, "regions_wider", sum(1 for a in g26 if gap[(a, "2026")] > gap[(a, "2019")]))
    A["q1266"]["sentence"] = (f"In the week of 7 December 2026 a gallon of diesel cost ${gap[('NUS', '2026')]:.2f} more than a gallon of regular gasoline across the country "
                              f"(${p[('NUS', 'EPD2D', '2026')]:.2f} against ${p[('NUS', 'EPMR', '2026')]:.2f}), against ${gap[('NUS', '2019')]:.2f} in the same week of 2019. "
                              f"The gap was widest in New England (${gap[('R1X', '2026')]:.2f}) and narrowest on the West Coast (${gap[('R50', '2026')]:.2f}); it widened in "
                              f"every one of the {len(g26)} regions.")
    assert first_max(g26) == "R1X" and first_min(g26) == "R50" and f["regions_wider"] == len(g26)

    # ---------------- q1267
    T = "afdc_ev_charging_state_annual"
    d = read(T, usecols=SER); d = d[d.variable.isin(["ev_dcfast_ports", "ev_ports"]) & d.ts_utc.str[:4].isin(["2024", "2025"])].copy()
    d["st"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]; v = d.set_index(["st", "variable", "y"]).value; st = sorted(set(d.st))
    add = {x: float(v[(x, "ev_dcfast_ports", "2025")] - v[(x, "ev_dcfast_ports", "2024")]) for x in st}; o = order(add)
    rows = [row(T, f"afdc_ev:{x}", "ev_dcfast_ports", f"{y}-01-01T00:00:00Z", v[(x, "ev_dcfast_ports", y)], f"{x}: public DC fast charging ports, the year's end", f"{x} {y}") for x in o[:5] for y in ("2024", "2025")]
    f = answer("q1267", "Which state added the most fast-charging ports for electric cars in 2025, against 2024?", "", [], rows, [T],
               "The Alternative Fuels Data Center's count of public charging ports by state, DC fast ports, near the end of each December. A port is one car charging at once.")
    for i, x in enumerate(o[:3]):
        set_("q1267", f, f"rank{i + 1}", x); set_("q1267", f, f"rank{i + 1}_added", add[x]); set_("q1267", f, f"rank{i + 1}_2025", float(v[(x, "ev_dcfast_ports", "2025")]))
    for y in ("2024", "2025"):
        set_("q1267", f, f"us_dcfast_{y}", float(sum(v[(x, "ev_dcfast_ports", y)] for x in st))); set_("q1267", f, f"us_ports_{y}", float(sum(v[(x, "ev_ports", y)] for x in st)))
    set_("q1267", f, "areas", len(st)); set_("q1267", f, "rank1_share_added", 100 * add[o[0]] / sum(add.values()))
    A["q1267"]["sentence"] = (f"California added the most fast-charging ports for electric cars in 2025: {add['ca']:,.0f}, {f['rank1_share_added']:.0f}% of the country's new ones, "
                              f"to {f['rank1_2025']:,.0f}. Texas added {add['tx']:,.0f} and Florida {add['fl']:,.0f}. The country had {f['us_dcfast_2025']:,.0f} fast ports at the end "
                              f"of 2025, against {f['us_dcfast_2024']:,.0f} a year before ({pc(f['us_dcfast_2025'], f['us_dcfast_2024']):.0f}% more).")
    assert o[:3] == ["ca", "tx", "fl"]

    # ---------------- q1268
    T = "afdc_vehicle_registrations_annual"
    d = read(T, usecols=SER); d = d[d.variable.isin(["registrations_ev", "registrations_phev", "registrations_gasoline"]) & d.ts_utc.str[:4].isin(["2020", "2025"])].copy()
    d["st"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]; v = d.set_index(["st", "variable", "y"]).value
    st = sorted(set(d.st) - {"US"})
    g = {x: pc(v[(x, "registrations_ev", "2025")], v[(x, "registrations_ev", "2020")]) for x in st if v[(x, "registrations_ev", "2020")] >= 1000}; o = order(g)
    rows = [row(T, f"afdc_reg:{x}", "registrations_ev", f"{y}-01-01T00:00:00Z", v[(x, "registrations_ev", y)], f"{x}: battery-electric vehicles registered (count)", f"{x} {y}") for x in ["US"] + o[:5] for y in ("2020", "2025")]
    f = answer("q1268", "How many electric cars were registered in America in 2025, against 2020, and in which state did their number grow fastest?", "", [], rows, [T],
               "The Alternative Fuels Data Center's vehicle registrations (Experian's counts, rounded to the hundred), battery-electric vehicles; plug-in hybrids beside. "
               "The fastest growth is among the states with 1,000 or more in 2020, so a tiny base is not ranked.")
    for k in ("ev", "phev", "gasoline"):
        for y in ("2020", "2025"):
            set_("q1268", f, f"us_{k}_{y}", float(v[("US", f"registrations_{k}", y)]))
    set_("q1268", f, "us_ev_change_pct", pc(v[("US", "registrations_ev", "2025")], v[("US", "registrations_ev", "2020")]))
    for i, x in enumerate(o[:3]):
        set_("q1268", f, f"fastest{i + 1}", x); set_("q1268", f, f"fastest{i + 1}_pct", g[x]); set_("q1268", f, f"fastest{i + 1}_2020", float(v[(x, "registrations_ev", "2020")])); set_("q1268", f, f"fastest{i + 1}_2025", float(v[(x, "registrations_ev", "2025")]))
    set_("q1268", f, "states_1000", len(g))
    ad = {x: float(v[(x, "registrations_ev", "2025")] - v[(x, "registrations_ev", "2020")]) for x in st}
    set_("q1268", f, "most_added", first_max(ad)); set_("q1268", f, "most_added_n", ad[first_max(ad)])
    A["q1268"]["sentence"] = (f"{f['us_ev_2025'] / 1e6:.2f} million battery-electric cars were registered in America in 2025, against {f['us_ev_2020'] / 1e6:.2f} million in 2020: "
                              f"{f['us_ev_change_pct']:.0f}% more, still {100 * f['us_ev_2025'] / f['us_gasoline_2025']:.1f}% as many as gasoline vehicles. Louisiana's number grew "
                              f"fastest, from {f['fastest1_2020']:,.0f} to {f['fastest1_2025']:,.0f}, then Michigan's and Arkansas's; California added the most, "
                              f"{ad['CA'] / 1e6:.2f} million.")
    assert o[:3] == ["LA", "MI", "AR"] and first_max(ad) == "CA"

    # ---------------- q1269
    T = "eia_petroleum_stocks_weekly"
    d = read(T, usecols=SER); d = d[d.entity == "eia:WGTSTUS1"].copy(); d["dt"] = pd.to_datetime(d.ts_utc.str[:10]); d = d[d.dt.dt.isocalendar().week == 49]
    d["y"] = d.dt.dt.year.astype(str); v = dict(zip(d.y, d.value.astype(float))); dt26 = d[d.y == "2026"].ts_utc.str[:10].iloc[0]
    o = order(v)
    rows = [row(T, "eia:WGTSTUS1", "stocks", r.ts_utc, r.value, "US total motor gasoline stocks, the week ending (thousand barrels)", r.y) for r in d.sort_values("y").itertuples()]
    f = answer("q1269", "How much gasoline did America hold in its tanks in the week of 4 December 2026, against the same week of each year held?", "", [], rows, [T],
               "EIA's weekly petroleum status, total motor gasoline stocks (finished gasoline and blending components), thousand barrels, the week ending in ISO week 49 "
               "of each year (4 December in 2026).")
    set_("q1269", f, "date_2026", dt26); set_("q1269", f, "kbbl_2026", v["2026"]); set_("q1269", f, "years", len(v)); set_("q1269", f, "first_year", min(v))
    set_("q1269", f, "rank_2026_high", o.index("2026") + 1); set_("q1269", f, "most_year", o[0]); set_("q1269", f, "most_kbbl", v[o[0]]); set_("q1269", f, "least_year", o[-1]); set_("q1269", f, "least_kbbl", v[o[-1]])
    for y in ("2019", "2025"):
        set_("q1269", f, f"kbbl_{y}", v[y])
    set_("q1269", f, "mean_2016_2025", float(sum(v[str(y)] for y in range(2016, 2026)) / 10))
    A["q1269"]["sentence"] = (f"America held {v['2026'] / 1000:.1f} million barrels of gasoline in the week of 4 December 2026, the {o.index('2026') + 1}th most of the {len(v)} years "
                              f"held for that week: {v['2025'] / 1000:.1f} million a year before, {v['2019'] / 1000:.1f} million in 2019, and the most {v[o[0]] / 1000:.1f} million in "
                              f"{o[0]}. The ten years before averaged {f['mean_2016_2025'] / 1000:.1f} million.")
    assert o.index("2026") + 1 == 8 and o[0] == "2020"

    # ---------------- q1270
    T = "afdc_station_counts_annual"
    FU = ("biodiesel", "cng", "e85", "hydrogen", "lng", "propane", "renewable_diesel")
    NMF = {"biodiesel": "biodiesel", "cng": "compressed natural gas", "e85": "E85 ethanol", "hydrogen": "hydrogen", "lng": "liquefied natural gas", "propane": "propane", "renewable_diesel": "renewable diesel"}
    d = read(T, usecols=SER); d = d[(d.entity == "afdc_st:US") & d.ts_utc.str[:4].isin(["2015", "2025"]) & d.variable.str.startswith("stations_")].copy()
    d["k"] = d.variable.str[9:]; d["y"] = d.ts_utc.str[:4]; v = d.set_index(["k", "y"]).value
    rows = [row(T, "afdc_st:US", f"stations_{k}", f"{y}-01-01T00:00:00Z", v[(k, y)], f"US public stations selling {NMF.get(k, k)}", f"{k} {y}") for k in FU for y in ("2015", "2025") if (k, y) in v.index]
    f = answer("q1270", "How many public stations sold fuels other than electricity to drivers in 2025, against 2015, and which fuel's stations grew the most?", "", [], rows, [T],
               "The Alternative Fuels Data Center's station counts, the US row, near the end of each December, every fuel but electricity; a station selling two fuels is "
               "counted under each. Gasoline and ordinary diesel stations are not in the count.")
    for k in FU:
        for y in ("2015", "2025"):
            set_("q1270", f, f"{k}_{y}", float(v.get((k, y), -1)))
    t = {y: float(sum(v.get((k, y), 0) for k in FU)) for y in ("2015", "2025")}
    set_("q1270", f, "nonelectric_2015", t["2015"]); set_("q1270", f, "nonelectric_2025", t["2025"]); set_("q1270", f, "nonelectric_change_pct", pc(t["2025"], t["2015"]))
    g = {k: float(v[(k, "2025")] - v[(k, "2015")]) for k in FU if (k, "2015") in v.index and (k, "2025") in v.index}
    set_("q1270", f, "most_grown", first_max(g)); set_("q1270", f, "most_grown_n", g[first_max(g)]); set_("q1270", f, "most_fallen", first_min(g)); set_("q1270", f, "most_fallen_n", g[first_min(g)])
    set_("q1270", f, "stations_total_2025", float(v[("total", "2025")])); set_("q1270", f, "stations_total_2015", float(v[("total", "2015")]))
    A["q1270"]["sentence"] = (f"{t['2025']:,.0f} public stations sold fuels other than electricity to drivers at the end of 2025, {f['nonelectric_change_pct']:.0f}% more than in 2015 "
                              f"({t['2015']:,.0f}), a station counted once for each fuel. E85 ethanol's grew the most, by {g['e85']:,.0f} to {v[('e85', '2025')]:,.0f}; renewable "
                              f"diesel went from none to {v[('renewable_diesel', '2025')]:,.0f}. Propane's fell the most, by {-g['propane']:,.0f}.")
    assert first_max(g) == "e85" and first_min(g) == "propane"

    # ================= BN3. Plants, power and work
    # ---------------- q1271
    T = "eia923_fuel_receipts"
    d = read(T); d = d[d.x_fuel_group == "Natural Gas"].copy()
    d["mm"] = num(d.x_quantity) * num(d.x_average_heat_content); d["fc"] = num(d.x_fuel_cost); d["st"] = d.x_plant_state.astype(str)
    pr_ = d[d.fc.notna()]; wh = d[d.fc.isna()]
    e = pr_.groupby("st").mm.sum(); c = (pr_.fc * pr_.mm).groupby(pr_.st).sum()
    pr = {x: float(c[x] / e[x] / 100) for x in e.index if e[x] > 0}; o = order(pr)
    rows = [row(T, f"eia923r:{x}", "gas_cost_usd_mmbtu_2025", "2025-01-01T00:00:00Z", pr[x], f"{x}: natural gas delivered to power plants in 2025, cost weighted by MMBtu (USD per MMBtu)", x) for x in o]
    f = answer("q1271", "In which state did power plants pay the most for the natural gas delivered to them in 2025, and in which the least?", "", [], rows, [T],
               "EIA-923 Schedule 2, every natural gas delivery of 2025 with a cost, weighted by its MMBtu, by the plant's state; EIA withholds the cost of non-regulated "
               "plants' deliveries, about half the gas, so a state's figure is mostly its regulated utilities'.")
    for i, x in enumerate(o[:3]):
        set_("q1271", f, f"high{i + 1}", x); set_("q1271", f, f"high{i + 1}_usd", pr[x]); set_("q1271", f, f"high{i + 1}_mmbtu", float(e[x]))
    for i, x in enumerate(o[::-1][:3]):
        set_("q1271", f, f"low{i + 1}", x); set_("q1271", f, f"low{i + 1}_usd", pr[x]); set_("q1271", f, f"low{i + 1}_mmbtu", float(e[x]))
    set_("q1271", f, "us_usd", float(c.sum() / e.sum() / 100)); set_("q1271", f, "states", len(pr)); set_("q1271", f, "withheld_share", float(100 * wh.mm.sum() / (wh.mm.sum() + e.sum())))
    A["q1271"]["sentence"] = (f"Power plants in Alaska paid the most for the natural gas delivered to them in 2025, ${pr['AK']:.2f} per MMBtu, then North Carolina's (${pr['NC']:.2f}) "
                              f"and Massachusetts's (${pr['MA']:.2f}); Montana's paid the least (${pr['MT']:.2f}), then Oregon's and New Mexico's. Across the {len(pr)} states the "
                              f"average was ${f['us_usd']:.2f}; EIA withholds the cost of {f['withheld_share']:.0f}% of the gas, the non-regulated plants'.")
    assert o[:3] == ["AK", "NC", "MA"] and o[::-1][:3] == ["MT", "OR", "NM"]

    # ---------------- q1272
    T = "doe_useer_employment"
    d = read(T); d = d[(d.geo == "US") & (d.x_industry == "total")].copy(); d["y"] = d.ts_utc.str[:4]
    v = d.set_index(["x_sector", "x_subsector", "y"]).value
    subs = sorted({(a, b) for a, b, _ in v.index if b not in ("total", "other")})
    g = {k: float(v[k + ("2025",)] - v[k + ("2024",)]) for k in subs if k + ("2024",) in v.index and k + ("2025",) in v.index}; o = order(g)
    rows = [row(T, f"useer2026:US:{a}:{b}:total", "employment", f"{y}-01-01T00:00:00Z", v[(a, b, y)], f"US workers in {b} ({a})", f"{a}:{b} {y}") for a, b in o[:5] + o[-3:] for y in ("2024", "2025")]
    f = answer("q1272", "Which kind of American energy job grew the most from 2024 to 2025?", "", [], rows, [T],
               "DOE's U.S. Energy and Employment Report 2026, the national survey estimate of workers by technology (sector and subsector totals), 2024 and 2025; "
               "a survey estimate, not a count, and a worker is placed in the technology they spend most of their time on.")
    for i, k in enumerate(o[:3]):
        set_("q1272", f, f"rank{i + 1}", ":".join(k)); set_("q1272", f, f"rank{i + 1}_added", g[k]); set_("q1272", f, f"rank{i + 1}_2025", float(v[k + ("2025",)])); set_("q1272", f, f"rank{i + 1}_2024", float(v[k + ("2024",)]))
    set_("q1272", f, "lost_most", ":".join(o[-1])); set_("q1272", f, "lost_most_n", g[o[-1]])
    for a in sorted({a for a, b, _ in v.index if b == "total"}):
        set_("q1272", f, f"sector_{a}_2024", float(v[(a, "total", "2024")])); set_("q1272", f, f"sector_{a}_2025", float(v[(a, "total", "2025")]))
    set_("q1272", f, "subsectors", len(g))
    A["q1272"]["sentence"] = (f"Building and keeping up the power lines added the most American energy jobs from 2024 to 2025: {g[o[0]]:,.0f} more workers in traditional transmission and "
                              f"distribution, {v[o[0] + ('2025',)] / 1e6:.2f} million in all. Heating and cooling equipment added {g[o[1]]:,.0f}. Motor vehicle parts lost the most, "
                              f"{-g[o[-1]]:,.0f}.")
    assert o[0] == ("td", "trad_transmission_and_distribution") and o[-1] == ("mvcp", "motor_vehicles_component_parts")

    # ---------------- q1273
    T = "eia860_wind_generators"
    d = read(T); cols = list(d.columns); d["h"] = num(d.x_turbine_hub_height_feet); d["oy"] = num(d.x_operating_year)
    hh = {y: d[(d.oy == int(y)) & d.h.notna() & (d.h != 0)].h for y in ("2010", "2025")}
    f = answer("q1273", "How much longer are the blades of America's wind turbines that entered service in 2025 than those of 2010, in EIA's list of October 2026?",
               "Refused: EIA-860's wind table, as the ERW holds it, gives each wind generator's hub height and turbine model, not its blade or rotor size, so how long the blades "
               f"are cannot be said from it. Hub heights rose: the generators that entered service in 2025 average {hh['2025'].mean():.0f} feet, against {hh['2010'].mean():.0f} "
               "feet for those of 2010.", [], [], [T], "", status="refused")
    set_("q1273", f, "blade_or_rotor_held", any("rotor" in c_ or "blade" in c_ for c_ in cols))
    for y in ("2010", "2025"):
        set_("q1273", f, f"hub_mean_ft_{y}", float(hh[y].mean())); set_("q1273", f, f"generators_{y}", int(len(hh[y])))

    # ---------------- q1274
    T = "uspvdb_solar_facilities"
    d = read(T); d["py"] = d.project_year.astype(str).str[:4]; d["mw"] = num(d.capacity_ac_mw); d = d[d.py.isin(["2015", "2025"]) & d.mw.notna()]
    rows = [row(T, "uspvdb:" + y, "capacity_ac_mw_mean", f"{y}-01-01T00:00:00Z", d[d.py == y].mw.mean(), f"large solar facilities whose project year is {y}: mean AC capacity (MW)", y) for y in ("2015", "2025")]
    f = answer("q1274", "How large was the average large solar farm that entered service in 2025, against one of 2015, in the US solar facilities database of October 2026?", "", [], rows, [T],
               "The US Large-Scale Solar Photovoltaic Database (USGS, Berkeley Lab), facilities of 1 MW and more, AC capacity, by the year each was completed; 2025's are "
               "those the database had mapped by its October 2026 release, so 2025 may be incomplete.")
    for y in ("2015", "2025"):
        x = d[d.py == y].mw
        set_("q1274", f, f"mean_mw_{y}", float(x.mean())); set_("q1274", f, f"median_mw_{y}", float(x.median())); set_("q1274", f, f"facilities_{y}", int(len(x))); set_("q1274", f, f"total_mw_{y}", float(x.sum()))
    set_("q1274", f, "mean_ratio", f["mean_mw_2025"] / f["mean_mw_2015"])
    A["q1274"]["sentence"] = (f"The average large solar farm completed in 2025 holds {f['mean_mw_2025']:.1f} MW, {f['mean_ratio']:.1f} times the {f['mean_mw_2015']:.1f} MW of one "
                              f"completed in 2015; the median barely moved ({f['median_mw_2025']:.1f} MW against {f['median_mw_2015']:.1f}), so a few very large farms carry the "
                              f"average. {f['facilities_2025']} were mapped for 2025, {f['total_mw_2025'] / 1000:.1f} GW, against {f['facilities_2015']} and "
                              f"{f['total_mw_2015'] / 1000:.1f} GW for 2015.")

    # ---------------- q1275
    T = "desnz_uk_plant_loads_annual"
    d = read(T, usecols=SER); d = d[(d.variable == "load_factor") & d.entity.isin(["desnz_pl:nuclear", "desnz_pl:ccgt"])].copy(); d["k"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    v = d.set_index(["k", "y"]).value; nu = {y: float(v[("nuclear", y)]) for y in d[d.k == "nuclear"].y}
    rows = [row(T, "desnz_pl:nuclear", "load_factor", f"{y}-01-01T00:00:00Z", nu[y], "UK nuclear stations' load factor (percent)", y) for y in sorted(nu)]
    rows += [row(T, "desnz_pl:ccgt", "load_factor", f"{y}-01-01T00:00:00Z", v[("ccgt", y)], "UK combined-cycle gas stations' load factor (percent)", f"ccgt {y}") for y in ("2015", "2024", "2025")]
    f = answer("q1275", "How hard did Britain's nuclear power stations run in 2025, against 2015?", "", [], rows, [T],
               "DESNZ, DUKES table 5.10, the load factor of nuclear stations: what they made over what they could have made running all year at their capacity; the "
               "UK's stations. The table does not say which station made less, or why.")
    for y in ("2015", "2024", "2025"):
        set_("q1275", f, f"nuclear_{y}", nu[y]); set_("q1275", f, f"ccgt_{y}", float(v[("ccgt", y)]))
    set_("q1275", f, "nuclear_best_year", first_max(nu)); set_("q1275", f, "nuclear_best", nu[first_max(nu)]); set_("q1275", f, "nuclear_least_year", first_min(nu)); set_("q1275", f, "nuclear_least", nu[first_min(nu)])
    set_("q1275", f, "nuclear_first_year", min(nu))
    A["q1275"]["sentence"] = (f"Britain's nuclear power stations ran at {nu['2025']:.1f}% of what they could have made in 2025, against {nu['2015']:.1f}% in 2015 and {nu['2024']:.1f}% "
                              f"in 2024. Their best year since {min(nu)} was {first_max(nu)} ({nu[first_max(nu)]:.1f}%), their worst {first_min(nu)} ({nu[first_min(nu)]:.1f}%).")

    # ================= BN4. Abroad
    # ---------------- q1276
    T = "dst_dk_electricity_supply_annual"
    d = read(T, usecols=SER); d = d[d.ts_utc.str[:4].isin(["2005", "2025"])].copy(); d["y"] = d.ts_utc.str[:4]; v = d.set_index(["variable", "y"]).value
    rows = [row(T, "dst_ene:dk", k, f"{y}-01-01T00:00:00Z", v[(k, y)], f"Denmark: {k} (MWh)", f"{k} {y}") for k in ("wind_power_supply", "electricity_production", "electricity_total_supply") for y in ("2005", "2025")]
    f = answer("q1276", "How much of Denmark's electricity came from wind in 2025, against 2005?", "", [], rows, [T],
               "Statistics Denmark (StatBank ENE2HA), wind power, electricity production and total supply (production plus imports), MWh (GWh times 1,000). Wind's "
               "share is given of what Denmark made and of all it had, imports included.")
    for y in ("2005", "2025"):
        set_("q1276", f, f"wind_{y}", float(v[("wind_power_supply", y)])); set_("q1276", f, f"production_{y}", float(v[("electricity_production", y)])); set_("q1276", f, f"supply_{y}", float(v[("electricity_total_supply", y)]))
        set_("q1276", f, f"wind_share_production_{y}", float(100 * v[("wind_power_supply", y)] / v[("electricity_production", y)]))
        set_("q1276", f, f"wind_share_supply_{y}", float(100 * v[("wind_power_supply", y)] / v[("electricity_total_supply", y)]))
        set_("q1276", f, f"solar_{y}", float(v.get(("solar_power_supply", y), 0.0)))
    A["q1276"]["sentence"] = (f"Wind made {f['wind_share_production_2025']:.1f}% of the electricity Denmark made in 2025, {f['wind_2025'] / 1e6:.1f} TWh of {f['production_2025'] / 1e6:.1f}, "
                              f"against {f['wind_share_production_2005']:.1f}% in 2005 ({f['wind_2005'] / 1e6:.1f} TWh of {f['production_2005'] / 1e6:.1f}). Denmark also brought in more: "
                              f"of all it had, imports included ({f['supply_2025'] / 1e6:.1f} TWh), wind was {f['wind_share_supply_2025']:.1f}%, against {f['wind_share_supply_2005']:.1f}%.")

    # ---------------- q1277
    T = "stat_kz_kazakhstan_electricity_annual"
    d = read(T, usecols=SER); d = d[(d.variable == "generation") & d.ts_utc.str[:4].isin(["2022", "2025"])].copy(); d["k"] = d.entity.str.split(":").str[2]; d["y"] = d.ts_utc.str[:4]
    v = d.set_index(["k", "y"]).value; ren = ("hydro", "wind", "solar", "biogas")
    rows = [row(T, f"statkz:kz:{k}", "generation", f"{y}-01-01T00:00:00Z", v[(k, y)], f"Kazakhstan: {k} generation (MWh)", f"{k} {y}") for k in ("output",) + ren for y in ("2022", "2025")]
    f = answer("q1277", "How much more electricity did Kazakhstan make in 2025 than in 2022, and from what?", "", [], rows, [T],
               "The Bureau of National Statistics' energy balance of Kazakhstan, electricity output and its renewable rows (hydro, wind, solar, biogas), MWh; the rest is "
               "output less those, mostly coal and gas plants. The balance's plant classes changed between 2024 and 2025, so they are not compared.")
    for k in ("output",) + ren:
        for y in ("2022", "2025"):
            set_("q1277", f, f"{k}_{y}", float(v[(k, y)]))
        set_("q1277", f, f"{k}_change", float(v[(k, "2025")] - v[(k, "2022")]))
    oth = {y: float(v[("output", y)] - sum(v[(k, y)] for k in ren)) for y in ("2022", "2025")}
    set_("q1277", f, "other_2022", oth["2022"]); set_("q1277", f, "other_2025", oth["2025"]); set_("q1277", f, "other_change", oth["2025"] - oth["2022"])
    set_("q1277", f, "output_change_pct", pc(v[("output", "2025")], v[("output", "2022")]))
    set_("q1277", f, "classes_sum_output_2022", float(v[("chpp_main", "2022")] + v[("chpp_secondary", "2022")] + v[("tpp_main", "2022")] + v[("tpp_secondary", "2022")]))
    A["q1277"]["sentence"] = (f"Kazakhstan made {f['output_change'] / 1e6:.1f} TWh more electricity in 2025 than in 2022 ({f['output_2025'] / 1e6:.1f} TWh against {f['output_2022'] / 1e6:.1f}, "
                              f"{f['output_change_pct']:.0f}% more). Wind added {f['wind_change'] / 1e6:.1f} TWh, water {f['hydro_change'] / 1e6:.1f} and the sun "
                              f"{f['solar_change'] / 1e6:.1f}; the rest, mostly coal and gas plants, added {f['other_change'] / 1e6:.1f} TWh.")

    # ---------------- q1278
    T = "imf_commodity_prices"
    d = read(T, usecols=SER); d = d[d.entity == "imf:PCPS:PCOALAU"].copy(); p = dict(zip(d.ts_utc.str[:7], d.value.astype(float)))
    rows = [row(T, "imf:PCPS:PCOALAU", "price", f"{m}-01T00:00:00Z", p[m], "Coal, Australia: the IMF's monthly average (USD a tonne)", m) for m in sorted(p)]
    f = answer("q1278", "What did a ton of Australian coal cost in November 2026, against November 2019?", "", [], rows, [T],
               "The IMF's primary commodity prices, coal, Australia (thermal coal, f.o.b. Newcastle), dollars a metric tonne, the month's average; dollars as paid.")
    for m in ("2019-11", "2025-11", "2026-11"):
        set_("q1278", f, f"usd_t_{m}", p[m])
    set_("q1278", f, "change_vs_2019_pct", pc(p["2026-11"], p["2019-11"])); set_("q1278", f, "change_vs_2025_pct", pc(p["2026-11"], p["2025-11"]))
    set_("q1278", f, "max_month", first_max(p)); set_("q1278", f, "max_usd_t", p[first_max(p)]); set_("q1278", f, "min_month", first_min(p)); set_("q1278", f, "min_usd_t", p[first_min(p)])
    A["q1278"]["sentence"] = (f"A tonne of Australian coal cost ${p['2026-11']:.2f} in November 2026, {f['change_vs_2019_pct']:.0f}% more than in November 2019 (${p['2019-11']:.2f}) and "
                              f"{f['change_vs_2025_pct']:.0f}% more than a year before (${p['2025-11']:.2f}). It peaked at ${p[first_max(p)]:.2f} in September 2022.")
    assert first_max(p) == "2022-09"

    # ---------------- q1279
    T = "aneel_siga_plants"
    d = read(T); d = d[(d.x_generation_type == "UFV") & (d.status == "operating")].copy(); d["mw"] = num(d.x_capacity_operating_mw); d = d[d.mw.notna() & (d.mw != 0)]
    c = d.groupby("geo").mw.sum(); n_ = d.groupby("geo").size(); cd = {k: float(x) for k, x in c.items()}; o = order(cd); tot = sum(cd.values())
    rows = [row(T, f"aneel:{s_}", "solar_operating_mw", "2026-10-24T00:00:00Z", cd[s_], f"{s_}: solar plants in operation, operating capacity (MW)", s_) for s_ in o]
    f = answer("q1279", "Which Brazilian state has the most solar capacity in ANEEL's register of October 2026, and how much of Brazil's solar is it?", "", [], rows, [T],
               "ANEEL's SIGA register of 24 October 2026, solar photovoltaic plants (UFV) in operation, operating capacity by each plant's main state; central generation "
               "only: rooftop and other small distributed solar is another ANEEL dataset and is not here.")
    for i, s_ in enumerate(o[:3]):
        set_("q1279", f, f"rank{i + 1}", s_); set_("q1279", f, f"rank{i + 1}_mw", cd[s_]); set_("q1279", f, f"rank{i + 1}_share", 100 * cd[s_] / tot); set_("q1279", f, f"rank{i + 1}_plants", int(n_[s_]))
    set_("q1279", f, "brazil_solar_mw", tot); set_("q1279", f, "brazil_solar_plants", int(n_.sum())); set_("q1279", f, "states", len(cd))
    A["q1279"]["sentence"] = (f"Minas Gerais holds the most solar capacity in ANEEL's register of October 2026: {cd['BR-MG'] / 1000:.1f} GW in operation, {f['rank1_share']:.0f}% of "
                              f"Brazil's {tot / 1000:.1f} GW of central solar. Bahia ({cd['BR-BA'] / 1000:.1f} GW) and Piauí ({cd['BR-PI'] / 1000:.1f} GW) come next. Rooftop solar "
                              f"is not in this register.")
    assert o[:3] == ["BR-MG", "BR-BA", "BR-PI"]

    # ---------------- q1280
    T = "cer_pipeline_throughput"
    GAS = ["transcanada_tc_canadian_mainline_pipeline", "westcoast_or_bc_pipeline_system", "foothills_system", "maritimes_northeast_pipeline_m_np_system", "alliance_pipeline"]
    PN = {"transcanada_tc_canadian_mainline_pipeline": "TC Energy's Canadian Mainline", "westcoast_or_bc_pipeline_system": "Westcoast (BC)", "foothills_system": "Foothills",
          "maritimes_northeast_pipeline_m_np_system": "Maritimes & Northeast", "alliance_pipeline": "Alliance"}
    parts = []
    for c_ in read(T, usecols=SER, chunks=True):
        c_ = c_[(c_.variable == "throughput") & c_.ts_utc.str[:4].isin(["2019", "2026"]) & (c_.ts_utc.str[5:7] <= "06")]
        parts.append(c_[c_.entity.str.split(":").str[1].isin(GAS)])
    d = pd.concat(parts); d["y"] = d.ts_utc.str[:4]; d["p"] = d.entity.str.split(":").str[1]
    m = d.groupby(["entity", "y"]).value.mean(); nd = d.groupby(["entity", "y"]).size()
    best = {}
    for (e_, y), x in m.items():
        if y == "2026":
            p_ = e_.split(":")[1]
            if p_ not in best or x > m[(best[p_], "2026")]:
                best[p_] = e_
    o = sorted(best, key=lambda p_: -m[(best[p_], "2026")])
    rows = [row(T, best[p_], "throughput_mean_jan_jun", f"{y}-01-01T00:00:00Z", m[(best[p_], y)], f"{PN[p_]}: its busiest key point, the mean day of January to June (cubic metres a day)", f"{p_} {y}") for p_ in o for y in ("2019", "2026") if (best[p_], y) in m.index]
    f = answer("q1280", "Which of Canada's natural gas pipelines carried the most from January to June 2026, and how much against the same months of 2019?", "", [], rows, [T],
               "The Canada Energy Regulator's pipeline throughput, the gas pipelines it regulates, each one's key point and direction with the most gas in January to "
               "June 2026, the mean day (cubic metres a day), against the same key point in January to June 2019. A pipeline's flow differs along its length.")
    for i, p_ in enumerate(o):
        e_ = best[p_]
        set_("q1280", f, f"rank{i + 1}", e_); set_("q1280", f, f"rank{i + 1}_m3d_2026", float(m[(e_, "2026")])); set_("q1280", f, f"rank{i + 1}_m3d_2019", float(m.get((e_, "2019"), -1)))
        set_("q1280", f, f"rank{i + 1}_days_2026", int(nd[(e_, "2026")]))
    set_("q1280", f, "pipelines", len(o))
    A["q1280"]["sentence"] = (f"TC Energy's Canadian Mainline carried the most natural gas of Canada's pipelines from January to June 2026: {f['rank1_m3d_2026'] / 1e6:.1f} million cubic "
                              f"metres a day eastward from the Prairies, {pc(f['rank1_m3d_2026'], f['rank1_m3d_2019']):.0f}% more than in the same months of 2019 "
                              f"({f['rank1_m3d_2019'] / 1e6:.1f} million). Foothills at Kingsgate carried {f['rank2_m3d_2026'] / 1e6:.1f} million a day south (from "
                              f"{f['rank2_m3d_2019'] / 1e6:.1f}), and Alliance {f['rank3_m3d_2026'] / 1e6:.1f} million.")
    assert o[:3] == ["transcanada_tc_canadian_mainline_pipeline", "foothills_system", "alliance_pipeline"]
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bn.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBN.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
