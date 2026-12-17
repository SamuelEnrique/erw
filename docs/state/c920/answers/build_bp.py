"""Chain 920, Part BP, route 1: answer the twenty questions of questions_bp.md (q1301 to q1320) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1301.csv to q1320.csv,
their .py and .do files, and answersBP.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bp.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1301, 1321)]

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

    ST51 = ["AK", "AL", "AR", "AZ", "CA", "CO", "CT", "DC", "DE", "FL", "GA", "HI", "IA", "ID", "IL", "IN", "KS", "KY", "LA", "MA", "MD", "ME", "MI", "MN",
            "MO", "MS", "MT", "NC", "ND", "NE", "NH", "NJ", "NM", "NV", "NY", "OH", "OK", "OR", "PA", "RI", "SC", "SD", "TN", "TX", "UT", "VA", "VT", "WA",
            "WI", "WV", "WY"]
    L48 = [s for s in ST51 if s not in ("AK", "HI", "DC")]
    NAMES = {"AK": "Alaska", "AL": "Alabama", "AR": "Arkansas", "AZ": "Arizona", "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DC": "the District of Columbia",
             "DE": "Delaware", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "IA": "Iowa", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "KS": "Kansas", "KY": "Kentucky",
             "LA": "Louisiana", "MA": "Massachusetts", "MD": "Maryland", "ME": "Maine", "MI": "Michigan", "MN": "Minnesota", "MO": "Missouri", "MS": "Mississippi",
             "MT": "Montana", "NC": "North Carolina", "ND": "North Dakota", "NE": "Nebraska", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NV": "Nevada",
             "NY": "New York", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota",
             "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VA": "Virginia", "VT": "Vermont", "WA": "Washington", "WI": "Wisconsin", "WV": "West Virginia", "WY": "Wyoming"}

    def counts_(q, f, per, years, line, high=True):
        for y in years:
            st = sorted(s for (s, yy) in per if yy == y)
            hit = sorted(s for s in st if (per[(s, y)] >= line if high else per[(s, y)] < line))
            set_(q, f, f"held_{y}", len(st)); set_(q, f, f"count_{y}", len(hit)); set_(q, f, f"list_{y}", " ".join(hit))

    def ymeans(df, key, months, agg="mean"):
        """df with columns key, ym, v: per (key, year) over months 01..months, years holding all of them."""
        df = df.copy(); df["y"] = df.ym.str[:4]; df = df[df.ym.str[5:7].astype(int) <= months]
        g = df.groupby([key, "y"]).v.agg([agg, "size"])
        return {k: float(r[agg]) for k, r in g.iterrows() if r["size"] == months}

    YS19 = [str(y) for y in range(2019, 2027)]

    # ================= BP1. The home's bills, state by state
    # ---------------- q1301
    T = "eia_gas_prices_state_monthly"
    d = read(T, usecols=SER); d = d[d.variable == "price_residential"].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    d["a"] = d.entity.str.split(":").str[2]
    d["st"] = d.a.where(d.a == "NUS", d.a.str[1:]).replace({"NUS": "US"})
    d = d[d.st.isin(ST51 + ["US"]) & (d.a.str[0].isin(["S", "N"]))]
    d["ym"] = d.ts_utc.str[:7]
    per = {k: v for k, v in ymeans(d, "st", 7).items() if k[1] in YS19}
    rows = [row(T, f"eia_gas_price:PRS:{'NUS' if s == 'US' else 'S' + s}", "price_residential_jan_jul", f"{y}-01-01T00:00:00Z", per[(s, y)],
                f"{NAMES.get(s, 'the US')}: homes' natural gas, the mean of January to July (USD per thousand cubic feet)", f"{s} {y}") for (s, y) in sorted(per)]
    f = answer("q1301", "In how many states did homes pay $20 or more for a thousand cubic feet of natural gas from January to July 2026, against the same months of 2019?", "", [], rows, [T],
               "EIA's price of natural gas delivered to residential consumers by state, dollars per thousand cubic feet as paid, the plain mean of January to July; "
               "only the states with all seven months are counted (36 in 2026, as many states lack a month of 2026 so far). Summer months, when homes burn little, "
               "are often the dearest, so the plain mean runs above what homes paid on average.")
    counts_("q1301", f, {k: v for k, v in per.items() if k[0] != "US"}, YS19, 20.0)
    for y in YS19:
        set_("q1301", f, f"us_{y}", per[("US", y)])
    set_("q1301", f, "us_change_pct", pc(per[("US", "2026")], per[("US", "2019")]))
    A["q1301"]["sentence"] = (f"Of the {f['held_2026']} states (DC counted) with every month of 2026 held, homes paid $20 or more for a thousand cubic feet of natural gas from January to "
                              f"July 2026 in {f['count_2026']}, against {f['count_2019']} of {f['held_2019']} in the same months of 2019 (Florida and Hawaii). Across the country homes "
                              f"paid ${per[('US', '2026')]:.2f}, {f['us_change_pct']:.0f}% more than in 2019 (${per[('US', '2019')]:.2f}), dollars as paid.")

    # ---------------- q1302
    T = "eia_retail_sales_monthly"; T2 = "eia_retail_electricity_prices"
    s_ = read(T, usecols=SER); p_ = s_.entity.str.split(":"); s_["st"] = p_.str[2]; s_["sec"] = p_.str[3]; s_["v"] = num(s_.value); s_["ym"] = s_.ts_utc.str[:7]
    s_ = s_[(s_.sec == "RES") & s_.st.isin(ST51 + ["US"]) & s_.v.notna() & (s_.ym.str[5:7] <= "09")]
    pr = read(T2, usecols=SER); q_ = pr.entity.str.split(":"); pr["st"] = q_.str[2]; pr["sec"] = q_.str[3]; pr["p"] = num(pr.value); pr["ym"] = pr.ts_utc.str[:7]
    pr = pr[(pr.sec == "RES") & pr.st.isin(ST51 + ["US"]) & pr.p.notna() & (pr.ym.str[5:7] <= "09")]
    sl = s_[s_.variable == "retail_sales"][["st", "ym", "v"]].rename(columns={"v": "mwh"})
    cu = s_[s_.variable == "customers"][["st", "ym", "v"]].rename(columns={"v": "cust"})
    m = sl.merge(cu, on=["st", "ym"]).merge(pr[["st", "ym", "p"]], on=["st", "ym"]); m["y"] = m.ym.str[:4]; m["usd"] = m.p * m.mwh
    g = m.groupby(["st", "y"]).agg(usd=("usd", "sum"), cust=("cust", "mean"), n=("usd", "size"))
    per = {k: float(r.usd / r.cust / 9) for k, r in g.iterrows() if r.n == 9 and k[1] in YS19}
    rows = [row(T, f"eia:bill:{s}:RES", "bill_usd_month_jan_sep", f"{y}-01-01T00:00:00Z", per[(s, y)], f"{NAMES.get(s, 'the US')}: the average home's electricity bill, January to September (USD a month)", f"{s} {y}")
            for (s, y) in sorted(per)]
    f = answer("q1302", "In how many of the 48 contiguous states was the average home's electricity bill $150 a month or more from January to September 2026, against the same months of 2019?",
               "", [], rows, [T, T2],
               "EIA's residential price (revenue over sales) times residential sales, January to September, over the mean of the nine months' residential customers, "
               "over nine: dollars a month as paid, every charge on the bill. The 48 contiguous states with every month of the three series (Colorado and New Mexico lack "
               "a month of 2026). Use per home moves with the weather and the price with the rates.")
    counts_("q1302", f, {k: v for k, v in per.items() if k[0] in L48}, YS19, 150.0)
    for y in YS19:
        set_("q1302", f, f"us_{y}", per[("US", y)])
    dd = {k[0]: v for k, v in per.items() if k[1] == "2026" and k[0] in ST51}
    set_("q1302", f, "most_2026", first_max(dd)); set_("q1302", f, "most_2026_usd", dd[first_max(dd)]); set_("q1302", f, "least_2026", first_min(dd)); set_("q1302", f, "least_2026_usd", dd[first_min(dd)])
    set_("q1302", f, "us_change_pct", pc(per[("US", "2026")], per[("US", "2019")]))
    # added after round Y66 (its faults): the country's use per home and price, and the count at two other lines
    us = m[(m.st == "US") & m.y.isin(["2019", "2025", "2026"])].groupby("y").agg(mwh=("mwh", "sum"), cust=("cust", "mean"), usd=("usd", "sum"))
    for y, r in us.iterrows():
        set_("q1302", f, f"us_use_kwh_month_{y}", float(r.mwh * 1000 / r.cust / 9)); set_("q1302", f, f"us_price_cents_{y}", float(r.usd / r.mwh / 10))
    for y in YS19:
        for line in (125, 175):
            set_("q1302", f, f"count{line}_{y}", sum(1 for (st_, yy), v in per.items() if yy == y and st_ in L48 and v >= line))
    A["q1302"]["sentence"] = (f"In {f['count_2026']} of the {f['held_2026']} contiguous states with every month held, the average home's electricity bill came to $150 a month or more from "
                              f"January to September 2026, against {f['count_2019']} of {f['held_2019']} in the same months of 2019 (Alabama and Connecticut). Across the country it came "
                              f"to ${per[('US', '2026')]:.0f} a month, {f['us_change_pct']:.0f}% more than in 2019 (${per[('US', '2019')]:.0f}), dollars as paid; the count was "
                              f"{f['count_2024']} in 2024 and {f['count_2025']} in 2025.")
    assert f["count_2026"] == 29 and f["held_2026"] == 46 and sorted(set(L48) - {k[0] for k in per if k[1] == "2026"}) == ["CO", "NM"]

    # ---------------- q1303
    T = "eia861m_utility_sales_monthly"
    parts = []
    for c in read(T, usecols=SER + ["node", "x_utility_number", "x_ownership"], chunks=True):
        parts.append(c[c.ts_utc.str[:4].isin(["2019", "2026"]) & (c.ts_utc.str[5:7] <= "07") & (c.x_ownership != "Behind the Meter")
                       & c.variable.isin(["residential_revenue", "residential_sales", "residential_customers"])])
    d = pd.concat(parts); d["v"] = num(d.value); d = d[d.v.notna()]; d["u"] = d.x_utility_number.astype(str); d["y"] = d.ts_utc.str[:4]; d["ym"] = d.ts_utc.str[:7]
    nm = dict(d.groupby("u").node.last())
    rv = d[d.variable == "residential_revenue"].groupby(["u", "y"]).v.sum(); sl = d[d.variable == "residential_sales"].groupby(["u", "y"]).v.sum()
    nmo = d[d.variable == "residential_revenue"].groupby(["u", "y"]).ym.nunique()
    hm = d[d.variable == "residential_customers"].groupby(["u", "y", "ym"]).v.sum().groupby(["u", "y"]).mean()
    rows = []; f = None
    res = {}
    for y in ("2019", "2026"):
        big = sorted(u for (u, yy) in hm.index if yy == y and nmo.get((u, y), 0) == 7 and hm[(u, y)] >= 100000 and sl.get((u, y), 0) > 0)
        c_ = {u: float(rv[(u, y)] / sl[(u, y)] / 10) for u in big}
        res[y] = (big, c_)
        rows += [row(T, f"eia861m:{u}", "residential_cents_jan_jul", f"{y}-01-01T00:00:00Z", c_[u], f"{nm[u]}: homes' revenue over sales, January to July (cents a kWh)", f"{u} {y}") for u in big]
    f = answer("q1303", "How many of America's utilities serving 100,000 homes or more charged homes 25 cents or more for a kilowatt-hour from January to July 2026, against the same months of 2019?",
               "", [], rows, [T],
               "Form EIA-861M, each utility's residential revenue over its residential sales, January to July, summed over its states (every charge on the bill, "
               "dollars as paid; 2026 preliminary); utilities with all seven months and 100,000 residential customers or more on average; behind-the-meter rows left out.")
    for y in ("2019", "2026"):
        big, c_ = res[y]; hi = order({u: c_[u] for u in big if c_[u] >= 25})
        set_("q1303", f, f"utilities_{y}", len(big)); set_("q1303", f, f"count_{y}", len(hi)); set_("q1303", f, f"list_{y}", "; ".join(f"{nm[u]} ({u})" for u in hi))
        set_("q1303", f, f"dearest_{y}", nm[first_max(c_)]); set_("q1303", f, f"dearest_{y}_c", c_[first_max(c_)])
    A["q1303"]["sentence"] = (f"{f['count_2026']} of the {f['utilities_2026']} American utilities serving 100,000 homes or more charged homes 25 cents or more for a kilowatt-hour from "
                              f"January to July 2026, against {f['count_2019']} of {f['utilities_2019']} in the same months of 2019 (Hawaiian Electric, United Illuminating and Con "
                              f"Edison). Hawaiian Electric charged the most both times: {f['dearest_2026_c']:.1f} cents, against {f['dearest_2019_c']:.1f}; dollars as paid.")
    assert f["count_2026"] == 19 and f["count_2019"] == 3

    # ---------------- q1304
    T = "eia_retail_electricity_prices"
    d = read(T, usecols=SER); q_ = d.entity.str.split(":"); d["st"] = q_.str[2]; d["sec"] = q_.str[3]; d["v"] = num(d.value)
    d = d[(d.sec == "COM") & (d.ts_utc.str[5:7] == "09") & d.ts_utc.str[:4].isin(YS19) & d.st.isin(ST51 + ["US"]) & d.v.notna()]
    p = {(r.st, r.ts_utc[:4]): r.v / 10 for r in d.itertuples()}
    rows = [row(T, f"eia:retail_price:{s}:COM", "retail_price_cents", f"{y}-09-01T00:00:00Z", p[(s, y)], f"{NAMES.get(s, 'the US')}: businesses' average price, September (cents a kWh)", f"{s} {y}")
            for (s, y) in sorted(p)]
    f = answer("q1304", "In how many states did businesses pay 15 cents or more for a kilowatt-hour in September 2026, against September 2019?", "", [], rows, [T],
               "EIA's average retail price of electricity to the commercial sector by state (revenue over sales: shops, offices, schools and the like, data centres "
               "among them), cents a kWh as paid, September of each year; September 2026 preliminary. DC counted as a state.")
    counts_("q1304", f, {k: v for k, v in p.items() if k[0] != "US"}, YS19, 15.0)
    for y in YS19:
        set_("q1304", f, f"us_{y}", p[("US", y)])
    A["q1304"]["sentence"] = (f"Businesses paid 15 cents or more for a kilowatt-hour in {f['count_2026'] - 1} states and DC in September 2026, against {f['count_2019']} states in September "
                              f"2019; the count rose by one a year from 2021. Across the country they paid {p[('US', '2026')]:.2f} cents, against {p[('US', '2019')]:.2f}.")
    assert "DC" in f["list_2026"].split() and "DC" not in f["list_2019"].split()

    # ---------------- q1305
    T = "eia_gas_consumption_state_monthly"
    d = read(T, usecols=SER); a_ = d.entity.str.split(":"); d["k"] = a_.str[1]; d["a"] = a_.str[2]; d["v"] = num(d.value)
    d = d[(d.k == "VRS") & d.v.notna()].copy()
    d["st"] = d.a.where(d.a != "NUS", "SUS").str[1:]; d = d[d.st.isin(ST51 + ["US"]) & d.a.str[0].isin(["S", "N"])]; d["ym"] = d.ts_utc.str[:7]
    t = {k: v for k, v in ymeans(d, "st", 7, agg="sum").items() if k[1] in ("2019", "2025", "2026")}
    st = sorted(s for s in ST51 if (s, "2019") in t and (s, "2026") in t)
    more = sorted(s for s in st if t[(s, "2026")] > t[(s, "2019")])
    rows = [row(T, f"eia_gas_consumption:VRS:{'NUS' if s == 'US' else 'S' + s}", "consumption_residential_jan_jul", f"{y}-01-01T00:00:00Z", t[(s, y)],
                f"{NAMES.get(s, 'the US')}: homes' natural gas, January to July (MMcf)", f"{s} {y}") for (s, y) in sorted(t)]
    f = answer("q1305", "In how many states did homes burn more natural gas from January to July 2026 than in the same months of 2019?", "", [], rows, [T],
               "EIA's natural gas delivered to residential consumers by state, million cubic feet, January to July; the states (DC counted) with all fourteen months. "
               "Winter weather moves it more than anything else; 2026's months are preliminary.")
    set_("q1305", f, "states", len(st)); set_("q1305", f, "count_more", len(more)); set_("q1305", f, "list_more", " ".join(more))
    ch = {s: pc(t[(s, "2026")], t[(s, "2019")]) for s in st if t[(s, "2019")] > 0}
    set_("q1305", f, "most_rise", first_max(ch)); set_("q1305", f, "most_rise_pct", ch[first_max(ch)]); set_("q1305", f, "most_fall", first_min(ch)); set_("q1305", f, "most_fall_pct", ch[first_min(ch)])
    set_("q1305", f, "us_change_pct", pc(t[("US", "2026")], t[("US", "2019")]))
    set_("q1305", f, "count_more_than_2025", sum(1 for s in st if (s, "2025") in t and t[(s, "2026")] > t[(s, "2025")]))
    A["q1305"]["sentence"] = (f"Homes burned more natural gas from January to July 2026 than in the same months of 2019 in {len(more)} of the {len(st)} states with every month held; "
                              f"across the country they burned {-f['us_change_pct']:.0f}% less. Alaska's homes burned {ch['AK']:.0f}% more, Arizona's {-ch['AZ']:.0f}% less.")

    # ================= BP2. The weather and the car
    # ---------------- q1306 and q1307
    T = "noaa_climdiv_state_monthly"
    d = read(T, usecols=SER + ["node", "x_mean_1901_2000"]); d = d[(d.ts_utc.str[:4] == "2026") & (d.ts_utc.str[5:7] <= "09")].copy()
    d["v"] = num(d.value); d["n"] = num(d.x_mean_1901_2000); d = d[d.v.notna() & d.n.notna()]
    g = d.groupby(["entity", "variable"]).agg(v=("v", "sum"), n=("n", "sum"), k=("v", "size"), node=("node", "last"))
    g = g[g.k == 9]
    tg = g.xs("temp_avg", level="variable"); pg = g.xs("precip", level="variable")
    dif = {r.node: float((r.v - r.n) / 9) for e, r in tg.iterrows() if e != "noaa_climdiv:110"}
    rows = [row(T, e, "temp_jan_sep_vs_1901_2000", "2026-01-01T00:00:00Z", float((r.v - r.n) / 9), f"{r.node}: January to September 2026 against the 1901 to 2000 mean (degrees F)", r.node)
            for e, r in tg.iterrows()]
    f = answer("q1306", "In how many of the 48 contiguous states were January to September 2026 warmer than NOAA's 20th-century average for those months, and by how much across the lower 48?",
               "", [], rows, [T],
               "NOAA's statewide average temperatures (climate divisional data), January to September 2026, each month against NOAA's 1901 to 2000 mean for that month "
               "and state, the plain mean of the nine differences; degrees Fahrenheit. The 48 contiguous states and the contiguous US.")
    warm = sorted(s for s in dif if dif[s] > 0)
    set_("q1306", f, "states", len(dif)); set_("q1306", f, "count_warmer", len(warm)); set_("q1306", f, "cooler", "; ".join(sorted(s for s in dif if dif[s] <= 0)))
    set_("q1306", f, "most", first_max(dif)); set_("q1306", f, "most_f", dif[first_max(dif)]); set_("q1306", f, "least", first_min(dif)); set_("q1306", f, "least_f", dif[first_min(dif)])
    us = tg.loc["noaa_climdiv:110"]
    set_("q1306", f, "us_f", float(us.v / 9)); set_("q1306", f, "us_normal_f", float(us.n / 9)); set_("q1306", f, "us_above_f", float((us.v - us.n) / 9))
    set_("q1306", f, "count_1f_or_more", sum(1 for s in dif if dif[s] >= 1)); set_("q1306", f, "count_2f_or_more", sum(1 for s in dif if dif[s] >= 2))
    A["q1306"]["sentence"] = (f"January to September 2026 were warmer than NOAA's 20th-century average for those months in all {len(dif)} contiguous states: across the lower 48 by "
                              f"{f['us_above_f']:.1f} degrees F ({f['us_f']:.1f} against {f['us_normal_f']:.1f}), and by 2 degrees or more in {f['count_2f_or_more']} states. Utah was "
                              f"furthest above, {dif['Utah']:.1f} degrees; New York the least, {dif['New York']:.1f}.")
    assert len(warm) == 48 and first_max(dif) == "Utah" and first_min(dif) == "New York"
    pp = {r.node: float(100 * (r.v / r.n - 1)) for e, r in pg.iterrows() if e != "noaa_climdiv:110"}
    rows = [row(T, e, "precip_jan_sep_vs_1901_2000_pct", "2026-01-01T00:00:00Z", float(100 * (r.v / r.n - 1)), f"{r.node}: January to September 2026 precipitation against the 1901 to 2000 mean (percent)", r.node)
            for e, r in pg.iterrows()]
    f = answer("q1307", "In how many of the 48 contiguous states were January to September 2026 drier than NOAA's 20th-century average for those months?", "", [], rows, [T],
               "NOAA's statewide precipitation (climate divisional data), the sum of January to September 2026 against the sum of NOAA's 1901 to 2000 means for those "
               "months; rain and melted snow, inches. The 48 contiguous states and the contiguous US.")
    dry = sorted(s for s in pp if pp[s] < 0)
    set_("q1307", f, "states", len(pp)); set_("q1307", f, "count_drier", len(dry)); set_("q1307", f, "list_drier", "; ".join(dry))
    set_("q1307", f, "driest", first_min(pp)); set_("q1307", f, "driest_pct", pp[first_min(pp)]); set_("q1307", f, "wettest", first_max(pp)); set_("q1307", f, "wettest_pct", pp[first_max(pp)])
    us = pg.loc["noaa_climdiv:110"]
    set_("q1307", f, "us_in", float(us.v)); set_("q1307", f, "us_normal_in", float(us.n)); set_("q1307", f, "us_pct", float(100 * (us.v / us.n - 1)))
    set_("q1307", f, "count_drier_20pct", sum(1 for s in pp if pp[s] <= -20))
    A["q1307"]["sentence"] = (f"January to September 2026 were drier than NOAA's 20th-century average for those months in {len(dry)} of the 48 contiguous states, and 20% drier or more in "
                              f"{f['count_drier_20pct']}. The lower 48 had {f['us_in']:.1f} inches against {f['us_normal_in']:.1f} ({f['us_pct']:.0f}%). Nevada was the driest against its "
                              f"average ({pp['Nevada']:.0f}%), Iowa the wettest (+{pp['Iowa']:.0f}%).")

    # ---------------- q1308
    T = "afdc_vehicle_registrations_annual"
    d = read(T, usecols=SER); d["st"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]; d["v"] = num(d.value); d = d[d.v.notna()]
    tot = d.groupby(["st", "y"]).v.sum(); ev = d[d.variable == "registrations_ev"].set_index(["st", "y"]).v
    sh = {k: float(100 * ev[k] / tot[k]) for k in ev.index if tot[k] > 0}
    ys = [str(y) for y in range(2016, 2026)]
    rows = [row(T, f"afdc_reg:{s}", "ev_share_pct", f"{y}-01-01T00:00:00Z", sh[(s, y)], f"{NAMES.get(s, 'the US')}: battery-electric vehicles over all registered (percent)", f"{s} {y}")
            for (s, y) in sorted(sh) if y >= "2019"]
    f = answer("q1308", "In how many states was at least one registered vehicle in fifty battery-electric in 2025, against 2020?", "", [], rows, [T],
               "The Alternative Fuels Data Center's light-duty vehicle registrations by state (Experian's counts, rounded to the hundred): battery-electric over the "
               "sum of the twelve fuel columns; vehicles in operation, not sales. DC counted as a state.")
    counts_("q1308", f, {k: v for k, v in sh.items() if k[0] in ST51}, ys, 2.0)
    for y in ys:
        set_("q1308", f, f"us_share_{y}", sh[("US", y)])
    dd = {k[0]: v for k, v in sh.items() if k[1] == "2025" and k[0] in ST51}
    set_("q1308", f, "most_2025", first_max(dd)); set_("q1308", f, "most_2025_pct", dd[first_max(dd)]); set_("q1308", f, "least_2025", first_min(dd)); set_("q1308", f, "least_2025_pct", dd[first_min(dd)])
    A["q1308"]["sentence"] = (f"At least one registered vehicle in fifty was battery-electric in {f['count_2025'] - 1} states and DC in 2025, against none in 2020; across the country "
                              f"{sh[('US', '2025')]:.1f}% were, against {sh[('US', '2020')]:.2f}%. California had the most, {dd['CA']:.1f}%; North Dakota the least, {dd['ND']:.2f}%.")
    assert "DC" in f["list_2025"].split() and f["count_2020"] == 0

    # ---------------- q1309
    T = 'nyiso_zone_load_hourly'
    f = answer('q1309', "At how many of New York City's busiest hours from 1 to 11 December of each year from 2019 did the city use more electricity than at its busiest hour of 1 to 11 December 2026?",
               "Refused: New York City's hourly load is held only in nyiso_zone_load_hourly, whose verdict in docs/licenses.md is unsettled, not public (NYISO's terms need written permission); the public tables of the warehouse hold New York's grid as a whole, not the city's zone.",
               [], [], [T], "", status="refused")

    # ---------------- q1310
    T = "ieso_ontario_demand_hourly"
    d = read(T, usecols=SER); d = d[d.variable == "ontario_demand"].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    lt = pd.to_datetime(d.ts_utc, utc=True).dt.tz_convert("America/Toronto")
    d["y"] = lt.dt.year.astype(str); d["md"] = lt.dt.month * 100 + lt.dt.day; d = d[d.md <= 1022]
    g = d.groupby("y").v.agg(["size", "max"]); over = d[d.v > 20000].groupby("y").size()
    rows = [row(T, "ieso:ontario", "hours_over_20000_jan1_oct22", f"{y}-01-01T00:00:00Z", float(over.get(y, 0)), "Ontario: hours above 20,000 MW, 1 January to 22 October", y) for y in g.index]
    f = answer("q1310", "For how many hours from 1 January to 22 October 2026 did Ontario use more than 20,000 MW, against the same days of 2025?", "", [], rows, [T],
               "IESO's hourly Ontario demand (what Ontario itself used, not the market demand that counts exports), 1 January to 22 October in Ontario's own time; the "
               "table holds 2025 and 2026 only.")
    for y in g.index:
        set_("q1310", f, f"hours_{y}", int(g.loc[y, "size"])); set_("q1310", f, f"hours_over_20000_{y}", int(over.get(y, 0))); set_("q1310", f, f"max_{y}", float(g.loc[y, "max"]))
    A["q1310"]["sentence"] = (f"Ontario used more than 20,000 MW for {f['hours_over_20000_2026']} hours from 1 January to 22 October 2026, against {f['hours_over_20000_2025']} in the same days "
                              f"of 2025; its busiest hour drew {f['max_2026']:,.0f} MW, against {f['max_2025']:,.0f}.")

    # ================= BP3. Plants, state by state
    # ---------------- q1311
    T = "eia_state_capacity_annual"
    FUELS = ["BAT", "COL", "HYC", "NG", "NUC", "OBM", "OOG", "OT", "PET", "SOL", "WND", "WOO", "HPS", "GEO"]
    d = read(T, usecols=SER); a_ = d.entity.str.split(":"); d["st"] = a_.str[1]; d["sec"] = a_.str[2]; d["fu"] = a_.str[3]; d["v"] = num(d.value); d["y"] = d.ts_utc.str[:4]
    d = d[(d.sec == "TOT") & d.fu.isin(FUELS) & d.y.isin(["2014", "2024"]) & d.st.isin(ST51) & d.v.notna()]
    rows = []; big = {}
    for (s, y), x in d.groupby(["st", "y"]):
        dd = dict(zip(x.fu, x.v.astype(float))); big[(s, y)] = first_max(dd)
        rows.append(row(T, f"eia_state_capacity:{s}:TOT:{big[(s, y)]}", "net_summer_capacity", f"{y}-01-01T00:00:00Z", dd[big[(s, y)]], f"{NAMES[s]}: its largest source of capacity, {big[(s, y)]} (MW)", f"{s} {y} {big[(s, y)]}"))
    f = answer("q1311", "In how many states was wind or solar the largest kind of generating capacity in 2024, against 2014?", "", [], rows, [T],
               "EIA's state electricity profiles, net summer capacity, all sectors, by energy source (the top-level sources: coal, gas, oil, nuclear, hydro, wind, "
               "solar, wood, batteries and the rest), 2014 and 2024; capacity is what plants can produce, not what they made.")
    for y in ("2014", "2024"):
        bb = {s: big[(s, y)] for (s, yy) in big if yy == y}; ws = sorted(s for s in bb if bb[s] in ("WND", "SOL"))
        set_("q1311", f, f"states_{y}", len(bb)); set_("q1311", f, f"count_{y}", len(ws)); set_("q1311", f, f"list_{y}", " ".join(f"{s}:{bb[s]}" for s in ws))
        set_("q1311", f, f"gas_largest_{y}", sum(1 for s in bb if bb[s] == "NG")); set_("q1311", f, f"coal_largest_{y}", sum(1 for s in bb if bb[s] == "COL"))
    A["q1311"]["sentence"] = (f"Wind was the largest kind of generating capacity in five states in 2024 (Iowa, Kansas, New Mexico, North Dakota and South Dakota) and solar in DC, against "
                              f"none in 2014. Gas was the largest in {f['gas_largest_2024']} states, against {f['gas_largest_2014']}; coal in {f['coal_largest_2024']}, against "
                              f"{f['coal_largest_2014']}.")
    assert f["list_2024"] == "DC:SOL IA:WND KS:WND ND:WND NM:WND SD:WND"

    # ---------------- q1312
    T = "generator_pipeline_by_grid"
    d = read(T); a_ = d.entity.str.split(":")
    d = d[(d.ts_utc.str[:7] == "2026-09") & (a_.str.len() == 6) & (a_.str[5] == "2027") & (d.variable == "planned_mw")].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    d["st"] = d.entity.str.split(":").str[2]; d["src"] = d.entity.str.split(":").str[3]
    g = d.groupby(["st", "src"]).v.sum()
    big = {}
    for s in sorted(set(g.index.get_level_values(0))):
        dd = {k: float(v) for k, v in g[s].items()}
        if sum(dd.values()) > 0:
            big[s] = first_max(dd)
    rows = [row(T, f"eia860m_pipeline:{s}:{big[s]}", "planned_mw_2027", "2026-09-01T00:00:00Z", float(g[(s, big[s])]), f"{s}: the largest kind planned to start in 2027, {big[s]} (MW)", s) for s in sorted(big)]
    f = answer("q1312", "In how many states are batteries the largest kind of capacity planned to start running in 2027, in EIA's list of September 2026?", "", [], rows, [T],
               "EIA-860M's planned generators (the September 2026 file), MW planned to start in 2027, by state and energy source, every status from planned to under "
               "construction; a plan, not a promise. MWH is battery storage, SUN solar, NG natural gas, WND wind.")
    bat = sorted(s for s in big if big[s] == "MWH")
    assert "PR" in big and big["PR"] != "MWH" and not any(x in big for x in ("DC", "NH", "RI"))
    set_("q1312", f, "states", len(big)); set_("q1312", f, "count_batteries", len(bat)); set_("q1312", f, "list_batteries", " ".join(bat))
    set_("q1312", f, "count_solar", sum(1 for s in big if big[s] == "SUN")); set_("q1312", f, "count_gas", sum(1 for s in big if big[s] == "NG")); set_("q1312", f, "count_wind", sum(1 for s in big if big[s] == "WND"))
    set_("q1312", f, "batteries_mw", float(d[d.src == "MWH"].v.sum())); set_("q1312", f, "all_mw", float(d.v.sum()))
    # added after round Y66 (its faults): Puerto Rico apart, the MW by EIA's status, and each place's battery MW as rows
    set_("q1312", f, "count_solar_states", sum(1 for s in big if big[s] == "SUN" and s != "PR")); set_("q1312", f, "pr_largest", big["PR"])
    set_("q1312", f, "other_largest", " ".join(f"{s}:{big[s]}" for s in sorted(big) if big[s] not in ("MWH", "SUN", "NG", "WND")))
    d["stt"] = d.entity.str.split(":").str[4]
    ast = d.groupby("stt").v.sum(); bst = d[d.src == "MWH"].groupby("stt").v.sum()
    for k in sorted(ast.index):
        set_("q1312", f, f"batteries_mw_status_{k}", float(bst.get(k, 0.0))); set_("q1312", f, f"all_mw_status_{k}", float(ast[k]))
    tot = d.groupby("st").v.sum()
    for s in sorted(big):
        rows.append(row(T, f"eia860m_pipeline:{s}:MWH", "planned_mw_2027_batteries", "2026-09-01T00:00:00Z", float(g.get((s, "MWH"), 0.0)),
                                      f"{s}: batteries planned to start in 2027 (MW)", f"{s} batteries"))
        rows.append(row(T, f"eia860m_pipeline:{s}:ALL", "planned_mw_2027_all", "2026-09-01T00:00:00Z", float(tot[s]),
                                      f"{s}: every kind planned to start in 2027 (MW)", f"{s} all"))
    A["q1312"]["sentence"] = (f"Batteries are the largest kind of capacity planned to start running in 2027 in {len(bat)} of the {len(big) - 1} states with any and Puerto Rico (none in Puerto Rico), in EIA's list of September "
                              f"2026: Arizona, California, Connecticut, Massachusetts, Minnesota, Montana, New Jersey and West Virginia. Solar leads in {f['count_solar_states']} states and Puerto "
                              f"Rico, wind in {f['count_wind']}, gas in {f['count_gas']}, hydro in Alaska and other solid biomass in Hawaii. Batteries are "
                              f"{f['batteries_mw'] / 1000:.1f} GW of the {f['all_mw'] / 1000:.1f} GW planned; "
                              f"{(f['batteries_mw_status_U'] + f['batteries_mw_status_V']) / 1000:.1f} GW of them were under construction.")
    assert f["other_largest"] == "AK:WAT HI:OBS" and f["pr_largest"] == "SUN"

    # ---------------- q1313
    T = "eia_net_metering_state_annual"
    d = read(T, usecols=SER); a_ = d.entity.str.split(":"); d["st"] = a_.str[1]; d["tech"] = a_.str[2]; d["sec"] = a_.str[3]; d["v"] = num(d.value); d["y"] = d.ts_utc.str[:4]
    d = d[(d.sec == "RES") & (d.variable == "capacity") & d.v.notna()]
    cap = {(r.st, r.y): float(r.v) for r in d[d.tech == "all_technologies"].itertuples()}; pv = {(r.st, r.y): float(r.v) for r in d[d.tech == "photovoltaic"].itertuples()}
    ys = [str(y) for y in range(2019, 2025)]
    rows = [row(T, f"eia_net_metering:{s}:all_technologies:RES", "capacity", f"{y}-01-01T00:00:00Z", cap[(s, y)], f"{NAMES.get(s, 'the US')}: homes' net-metered capacity, all technologies (MW)", f"{s} {y}")
            for (s, y) in sorted(cap) if y in ys]
    f = answer("q1313", "In how many states did homes have more than 1 GW of net-metered solar in 2024, against 2019?", "", [], rows, [T],
               "EIA's state electricity profiles, net metering, residential capacity (MW), all technologies: the table splits technologies only to 2019, when "
               "photovoltaic was 99.0% of homes' net-metered capacity nationally, so the count is of all technologies, nearly all solar. Homes whose panels never send "
               "power back are not in it.")
    counts_("q1313", f, {k: v for k, v in cap.items() if k[0] in ST51}, ys, 1000.0)
    for y in ys:
        set_("q1313", f, f"us_{y}_mw", cap[("US", y)])
    set_("q1313", f, "us_pv_share_2019", 100 * pv[("US", "2019")] / cap[("US", "2019")]); set_("q1313", f, "pv_last_year", max(k[1] for k in pv))
    dd = {k[0]: v for k, v in cap.items() if k[1] == "2024" and k[0] in ST51}
    set_("q1313", f, "most_2024", first_max(dd)); set_("q1313", f, "most_2024_mw", dd[first_max(dd)])
    A["q1313"]["sentence"] = (f"Homes had more than 1 GW of net-metered capacity, nearly all of it solar, in {f['count_2024']} states in 2024 (Arizona, California, Florida, Massachusetts, "
                              f"New Jersey, Nevada, New York and Texas), against {f['count_2019']} in 2019 (Arizona and California). The country's homes had {cap[('US', '2024')] / 1000:.1f} GW, "
                              f"against {cap[('US', '2019')] / 1000:.1f}; California {dd['CA'] / 1000:.1f} GW.")

    # ---------------- q1314
    T = "eia_coal_production_annual"
    d = read(T, usecols=SER); a_ = d.entity.str.split(":"); d["st"] = a_.str[1]; d["v"] = num(d.value); d["y"] = d.ts_utc.str[:4]
    d = d[(a_.str[2] == "TOT") & (a_.str[3] == "ALL") & (d.variable == "production") & d.v.notna()]
    p = {(r.st, r.y): float(r.v) for r in d.itertuples()}
    rows = [row(T, f"eia_coal_production:{s}:TOT:ALL", "production", f"{y}-01-01T00:00:00Z", p[(s, y)], f"{NAMES.get(s, 'the US')}: coal mined (short tons)", f"{s} {y}")
            for (s, y) in sorted(p) if y in ("2001", "2024") and (s in ST51 or s == "US")]
    f = answer("q1314", "In how many states was coal mined in 2024, against 2001, and which states stopped?", "", [], rows, [T],
               "EIA's coal production by state, all coal and all mining (surface and underground), short tons, 2001 and 2024.")
    for y in ("2001", "2024"):
        st = sorted(s for (s, yy) in p if yy == y and s in ST51 and p[(s, y)] > 0)
        set_("q1314", f, f"count_{y}", len(st)); set_("q1314", f, f"list_{y}", " ".join(st))
    stopped = sorted(s for (s, yy) in p if yy == "2001" and s in ST51 and p[(s, "2001")] > 0 and p.get((s, "2024"), 0) == 0)
    set_("q1314", f, "stopped", " ".join(stopped)); set_("q1314", f, "us_2001", p[("US", "2001")]); set_("q1314", f, "us_2024", p[("US", "2024")]); set_("q1314", f, "us_change_pct", pc(p[("US", "2024")], p[("US", "2001")]))
    A["q1314"]["sentence"] = (f"Coal was mined in {f['count_2024']} states in 2024, against {f['count_2001']} in 2001: Arkansas, Arizona, Kansas, Tennessee and Washington stopped. "
                              f"America mined {p[('US', '2024')] / 1e6:.0f} million short tons, {-f['us_change_pct']:.0f}% less than in 2001 ({p[('US', '2001')] / 1e6:,.0f} million).")
    assert stopped == ["AR", "AZ", "KS", "TN", "WA"]

    # ================= BP4. Prices and the world at the year's end
    # ---------------- q1315
    T = 'iso_dam_hub_prices'
    f = answer('q1315', 'At how many of the grid hubs held did day-ahead power average more than $50 a MWh from 1 to 14 December 2026, against 1 to 14 November 2026?',
               'Refused: the day-ahead hub prices of December 2026 for California, Texas and the Southwest Power Pool are held together in iso_dam_hub_prices, whose verdict in docs/licenses.md is unsettled, not public.',
               [], [], [T], "", status="refused")

    # ---------------- q1316
    T = 'scarcity_hours_by_grid'
    f = answer('q1316', "Which grid's prices spent the most hours in scarcity from January to November 2026, against the same months of 2024 and 2025?",
               "Refused: the ERW's count of scarcity hours, scarcity_hours_by_grid, has the verdict unsettled in docs/licenses.md, not public, as it is built from hub prices that need written permission to publish.",
               [], [], [T], "", status="refused")

    # ---------------- q1317 and q1318
    T = "owid_ember_electricity_annual"
    d = read(T, usecols=SER)
    f = answer("q1317", "In how many countries did the sun make more electricity than coal in 2025, against 2019?",
               "Refused: Ember's electricity data as the ERW holds it (from Our World in Data) carries each country's demand and the emissions of its power only; "
               "electricity by source, the sun's and coal's, is not in it, so the count cannot be made from it.", [], [], [T], "", status="refused")
    set_("q1317", f, "variables", " ".join(sorted(set(d.variable))))
    T = "eurostat_household_electricity_annual"
    d = read(T, usecols=SER)
    f = answer("q1318", "In how many European Union countries did homes pay 30 euro cents or more for a kilowatt-hour in 2024, against 2019?",
               "Refused: Eurostat's households' electricity as the ERW holds it (nrg_d_hhq) is what homes used, by purpose (heating, cooling, water, cooking, lighting "
               "and appliances), not what they paid; no price is in it.", [], [], [T], "", status="refused")
    set_("q1318", f, "variables", " ".join(sorted(set(d.variable))))

    # ---------------- q1319 and q1320
    T = "eurostat_electricity_monthly"
    parts = []
    for c in read(T, usecols=SER + ["x_geo_code"], chunks=True):
        parts.append(c[c.variable.isin(["net_production:RA300", "net_production:RA400", "flow:IMP", "flow:EXP"]) & c.x_geo_code.isin(EU27)
                       & c.ts_utc.str[:4].isin(["2019", "2026"]) & (c.ts_utc.str[5:7] <= "08")])
    d = pd.concat(parts); d["v"] = num(d.value); d = d[d.v.notna()]; d["y"] = d.ts_utc.str[:4]
    g = d.groupby(["x_geo_code", "y", "variable"]).v.agg(["sum", "size"])

    def full(gco, y, var):
        return g["size"].get((gco, y, var), 0) == 8

    rows = [row(T, f"eurostat_elec:{gco}", var, f"{y}-01-01T00:00:00Z", float(g.loc[(gco, y, var), "sum"]), f"{gco}: {var}, January to August (MWh)", f"{gco} {y} {var}")
            for (gco, y, var) in g.index if var.startswith("net_production") and full(gco, y, var)]
    f = answer("q1319", "In how many European Union countries did the sun make more electricity than the wind from January to August 2026, against the same months of 2019?", "", [], rows, [T],
               "Eurostat's monthly electricity statistics (nrg_cb_pem), net production from the sun (RA400) and from the wind (RA300), January to August; the EU countries "
               "with all sixteen months of both. Nine countries lack a month of 2026 in Eurostat's file so far and are left out of 2026's count.")
    for y in ("2019", "2026"):
        ok = sorted(gco for gco in EU27 if full(gco, y, "net_production:RA300") and full(gco, y, "net_production:RA400"))
        sun = sorted(gco for gco in ok if g.loc[(gco, y, "net_production:RA400"), "sum"] > g.loc[(gco, y, "net_production:RA300"), "sum"])
        set_("q1319", f, f"held_{y}", len(ok)); set_("q1319", f, f"count_{y}", len(sun)); set_("q1319", f, f"list_{y}", " ".join(sun))
        set_("q1319", f, f"eu_solar_twh_{y}", float(sum(g.loc[(gco, y, "net_production:RA400"), "sum"] for gco in ok)) / 1e6)
        set_("q1319", f, f"eu_wind_twh_{y}", float(sum(g.loc[(gco, y, "net_production:RA300"), "sum"] for gco in ok)) / 1e6)
    A["q1319"]["sentence"] = (f"The sun made more electricity than the wind from January to August 2026 in {f['count_2026']} of the {f['held_2026']} EU countries with every month held "
                              f"(Austria, Bulgaria, Estonia, Spain, Hungary, Italy, Latvia, Malta and Slovakia), against {f['count_2019']} of {f['held_2019']} in the same months of 2019. "
                              f"In those {f['held_2026']} the sun made {f['eu_solar_twh_2026']:.0f} TWh and the wind {f['eu_wind_twh_2026']:.0f}.")
    rows = [row(T, f"eurostat_elec:{gco}", var, f"{y}-01-01T00:00:00Z", float(g.loc[(gco, y, var), "sum"]), f"{gco}: {var}, January to August (MWh)", f"{gco} {y} {var}")
            for (gco, y, var) in g.index if var.startswith("flow") and full(gco, y, var)]
    f = answer("q1320", "In how many European Union countries were electricity imports larger than exports from January to August 2026, against the same months of 2019?", "", [], rows, [T],
               "Eurostat's monthly electricity statistics, imports and exports (trade with every neighbour, EU or not), January to August; the EU countries with all "
               "sixteen months of both. Nine countries lack a month of 2026 in Eurostat's file so far and are left out of 2026's count.")
    for y in ("2019", "2026"):
        ok = sorted(gco for gco in EU27 if full(gco, y, "flow:IMP") and full(gco, y, "flow:EXP"))
        net = {gco: float(g.loc[(gco, y, "flow:IMP"), "sum"] - g.loc[(gco, y, "flow:EXP"), "sum"]) / 1e6 for gco in ok}
        imp = sorted(gco for gco in ok if net[gco] > 0)
        set_("q1320", f, f"held_{y}", len(ok)); set_("q1320", f, f"count_{y}", len(imp)); set_("q1320", f, f"list_{y}", " ".join(imp))
        set_("q1320", f, f"most_net_importer_{y}", first_max(net)); set_("q1320", f, f"most_net_importer_{y}_twh", net[first_max(net)])
        set_("q1320", f, f"most_net_exporter_{y}", first_min(net)); set_("q1320", f, f"most_net_exporter_{y}_twh", net[first_min(net)])
    A["q1320"]["sentence"] = (f"Electricity imports were larger than exports from January to August 2026 in {f['count_2026']} of the {f['held_2026']} EU countries with every month held, "
                              f"against {f['count_2019']} of {f['held_2019']} in 2019. Italy brought in the most net ({f['most_net_importer_2026_twh']:.1f} TWh) and France sent out the "
                              f"most ({-f['most_net_exporter_2026_twh']:.1f} TWh), both times.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bp.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBP.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
