"""Chain 920, Part BO, route 1: answer the twenty questions of questions_bo.md (q1281 to q1300) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1281.csv to q1300.csv,
their .py and .do files, and answersBO.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bo.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1281, 1301)]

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
    NAMES = {"AK": "Alaska", "AL": "Alabama", "AR": "Arkansas", "AZ": "Arizona", "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DC": "the District of Columbia",
             "DE": "Delaware", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "IA": "Iowa", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "KS": "Kansas", "KY": "Kentucky",
             "LA": "Louisiana", "MA": "Massachusetts", "MD": "Maryland", "ME": "Maine", "MI": "Michigan", "MN": "Minnesota", "MO": "Missouri", "MS": "Mississippi",
             "MT": "Montana", "NC": "North Carolina", "ND": "North Dakota", "NE": "Nebraska", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NV": "Nevada",
             "NY": "New York", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota",
             "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VA": "Virginia", "VT": "Vermont", "WA": "Washington", "WI": "Wisconsin", "WV": "West Virginia", "WY": "Wyoming"}

    # ================= BO1. The home in winter
    # ---------------- q1281
    T = "eia_retail_sales_monthly"
    d = read(T, usecols=SER); p_ = d.entity.str.split(":")
    d["st"] = p_.str[2]; d["sec"] = p_.str[3]; d["y"] = d.ts_utc.str[:4]; d["m"] = d.ts_utc.str[5:7]; d["v"] = num(d.value)
    d = d[(d.sec == "RES") & d.st.isin(ST51 + ["US"]) & d.y.isin(["2019", "2026"]) & (d.m <= "09") & d.v.notna()]
    sl = d[d.variable == "retail_sales"].groupby(["st", "y"]).v.agg(["sum", "size"]); sl = sl[sl["size"] == 9]["sum"]
    cu = d[d.variable == "customers"].groupby(["st", "y"]).v.agg(["mean", "size"])
    per = {k: float(1000 * sl[k] / cu.loc[k, "mean"]) for k in sl.index if k in cu.index and cu.loc[k, "size"] == 9}
    st = [x for x in ST51 if (x, "2019") in per and (x, "2026") in per]
    ch = {x: per[(x, "2026")] - per[(x, "2019")] for x in st}; g = {x: pc(per[(x, "2026")], per[(x, "2019")]) for x in st}; o = order(ch)
    rows = [row(T, f"eia:res_kwh_per_home:{x}", "kwh_per_home_jan_sep", f"{y}-01-01T00:00:00Z", per[(x, y)], f"{NAMES.get(x, 'the US')}: homes' electricity, January to September, over the mean customers (kWh a home)", f"{x} {y}")
            for x in st + ["US"] for y in ("2019", "2026")]
    f = answer("q1281", "In how many states did the average home use more electricity from January to September 2026 than in the same months of 2019, and where did use per home rise the most?",
               "", [], rows, [T],
               "EIA's retail sales of electricity to the residential sector by state, January to September, over the mean of the nine months' residential customers: "
               "kilowatt-hours a home. Weather moves it: a hot summer or a cold winter raises it. A change in how a state's utilities count customers moves it too.")
    set_("q1281", f, "states_short", " ".join(x for x in ST51 if x not in st)); set_("q1281", f, "states", len(st)); set_("q1281", f, "states_more", sum(1 for x in st if ch[x] > 0))
    for i, x in enumerate(o[:3]):
        set_("q1281", f, f"rise{i + 1}", x); set_("q1281", f, f"rise{i + 1}_kwh", ch[x]); set_("q1281", f, f"rise{i + 1}_pct", g[x]); set_("q1281", f, f"rise{i + 1}_2026", per[(x, "2026")]); set_("q1281", f, f"rise{i + 1}_2019", per[(x, "2019")])
    set_("q1281", f, "fall1", o[-1]); set_("q1281", f, "fall1_kwh", ch[o[-1]]); set_("q1281", f, "fall1_pct", g[o[-1]])
    set_("q1281", f, "most_pct", first_max(g)); set_("q1281", f, "most_pct_value", g[first_max(g)])
    set_("q1281", f, "us_2019", per[("US", "2019")]); set_("q1281", f, "us_2026", per[("US", "2026")]); set_("q1281", f, "us_change_pct", pc(per[("US", "2026")], per[("US", "2019")]))
    set_("q1281", f, "oh_2019", per[("OH", "2019")]); set_("q1281", f, "oh_2026", per[("OH", "2026")])
    A["q1281"]["sentence"] = (f"In {f['states_more']} of the {len(st)} states with every month held (DC counted as one; Colorado and New Mexico lack a month of 2026) the average home used more electricity from January to September 2026 than in the same months of 2019. "
                              f"Utah's rose the most, {ch['UT']:,.0f} kWh ({g['UT']:.0f}%), to {per[('UT', '2026')]:,.0f}; then Arizona's and New Hampshire's. Across the country the "
                              f"average home used {per[('US', '2026')]:,.0f} kWh, {f['us_change_pct']:.0f}% more than in 2019 ({per[('US', '2019')]:,.0f}). The District of Columbia's fell "
                              f"the most, {-g['DC']:.0f}%.")
    assert o[:3] == ["UT", "AZ", "NH"] and o[-1] == "DC" and f["states_short"] == "CO NM"

    # ---------------- q1282
    T = "eia_retail_electricity_prices"
    d = read(T, usecols=SER); p_ = d.entity.str.split(":"); d["st"] = p_.str[2]; d["sec"] = p_.str[3]; d["v"] = num(d.value)
    YS = [str(x) for x in range(2019, 2027)]
    d = d[(d.sec == "RES") & (d.ts_utc.str[5:7] == "09") & d.ts_utc.str[:4].isin(YS) & d.v.notna()]
    p = {(r.st, r.ts_utc[:4]): r.v / 10 for r in d.itertuples()}
    rows = [row(T, f"eia:retail_price:{x}:RES", "retail_price_cents", f"{y}-09-01T00:00:00Z", p[(x, y)], f"{NAMES.get(x, 'the US')}: homes' average price, September (cents a kWh)", f"{x} {y}")
            for x in ST51 + ["US"] for y in YS if (x, y) in p]
    f = answer("q1282", "In how many states did a kilowatt-hour cost homes 20 cents or more in September 2026, against September 2019?", "", [], rows, [T],
               "EIA's average retail price of electricity to the residential sector by state (revenue over sales: every charge on the bill), cents a kWh, in dollars as "
               "paid; September 2026 is preliminary. The 50 states and DC.")
    for y in YS:
        hi = sorted(x for x in ST51 if p.get((x, y), 0) >= 20)
        set_("q1282", f, f"states_20c_{y}", len(hi)); set_("q1282", f, f"states_20c_list_{y}", " ".join(hi)); set_("q1282", f, f"us_{y}", p[("US", y)])
        set_("q1282", f, f"states_held_{y}", sum(1 for x in ST51 if (x, y) in p))
    dd = {x: p[(x, "2026")] for x in ST51 if (x, "2026") in p}
    set_("q1282", f, "dearest_2026", first_max(dd)); set_("q1282", f, "dearest_2026_c", dd[first_max(dd)]); set_("q1282", f, "cheapest_2026", first_min(dd)); set_("q1282", f, "cheapest_2026_c", dd[first_min(dd)])
    set_("q1282", f, "oh_2026", p[("OH", "2026")]); set_("q1282", f, "oh_2019", p[("OH", "2019")]); set_("q1282", f, "us_change_pct", pc(p[("US", "2026")], p[("US", "2019")]))
    A["q1282"]["sentence"] = (f"In {f['states_20c_2026']} states (DC counted as one) a kilowatt-hour cost homes 20 cents or more in September 2026, against {f['states_20c_2019']} in "
                              f"September 2019. The new ones are DC, Maryland, Maine, Michigan, New Jersey, New York, Pennsylvania and Vermont. Across the country homes paid "
                              f"{p[('US', '2026')]:.2f} cents, {f['us_change_pct']:.0f}% more than in 2019 ({p[('US', '2019')]:.2f}); Hawaii the most ({dd['HI']:.2f}), Nevada the least "
                              f"({dd['NV']:.2f}).")
    assert f["states_20c_list_2026"] == "AK CA CT DC HI MA MD ME MI NH NJ NY PA RI VT" and f["states_20c_list_2019"] == "AK CA CT HI MA NH RI"

    # ---------------- q1283
    T = "eia_heating_fuel_prices_weekly"; T2 = "eia_retail_fuel_prices"
    h = read(T, usecols=SER); h = h[h.entity == "eia_heating_price:W_EPD2F_PRS_NUS_DPG"]; hd = dict(zip(h.ts_utc.str[:10], num(h.value)))
    z = read(T2, usecols=SER); z = z[z.entity == "eia:EMD_EPD2D_PTE_NUS_DPG"]; zd = dict(zip(z.ts_utc.str[:10], num(z.value)))
    wk = sorted(k for k in hd if datetime.date.fromisoformat(k).isocalendar()[1] == 43 and k in zd and pd.notna(hd[k]) and pd.notna(zd[k]))
    rows = []
    for k in wk:
        rows.append(row(T, "eia_heating_price:W_EPD2F_PRS_NUS_DPG", "residential_price", f"{k}T00:00:00Z", hd[k], "US homes' No. 2 heating oil, the week (USD a gallon)", f"heating_oil {k[:4]}"))
        rows.append(row(T2, "eia:EMD_EPD2D_PTE_NUS_DPG", "retail_price", f"{k}T00:00:00Z", zd[k], "US on-highway diesel at the pump, the week (USD a gallon)", f"diesel {k[:4]}"))
    f = answer("q1283", "In the week of 19 October 2026, did a gallon of heating oil cost homes more or less than a gallon of diesel cost drivers, and how has that gap moved since 2012?",
               "", [], rows, [T, T2],
               "EIA's weekly residential No. 2 heating oil price (the US, the states EIA surveys in the heating season) and its weekly retail on-highway diesel price (the "
               "US), the Monday of the same week of each year (19 October in 2026); dollars a gallon as paid, taxes included. Heating oil is close to diesel, but "
               "untaxed for the road and sold by delivery.")
    gap = {k[:4]: float(hd[k] - zd[k]) for k in wk}
    for k in wk:
        y = k[:4]
        set_("q1283", f, f"heating_oil_{y}", float(hd[k])); set_("q1283", f, f"diesel_{y}", float(zd[k])); set_("q1283", f, f"gap_{y}", gap[y]); set_("q1283", f, f"date_{y}", k)
    set_("q1283", f, "years", len(gap)); set_("q1283", f, "first_year", min(gap)); set_("q1283", f, "years_heating_dearer", sum(1 for y in gap if gap[y] > 0))
    set_("q1283", f, "widest_year", first_max(gap)); set_("q1283", f, "widest_gap", gap[first_max(gap)]); set_("q1283", f, "narrowest_year", first_min(gap)); set_("q1283", f, "narrowest_gap", gap[first_min(gap)])
    set_("q1283", f, "rank_2026_high", order(gap).index("2026") + 1)
    ho = {k[:4]: float(hd[k]) for k in wk}
    set_("q1283", f, "heating_oil_rank_2026_high", order(ho).index("2026") + 1); set_("q1283", f, "heating_oil_change_vs_2025_pct", pc(ho["2026"], ho["2025"]))
    new = max(k for k in zd if pd.notna(zd[k])); wk_ = datetime.date.fromisoformat(new).isocalendar()[1]; set_("q1283", f, "diesel_newest_date", new)
    dn = {}
    for k in sorted(zd):
        dd = datetime.date.fromisoformat(k)
        if dd.isocalendar()[1] == wk_ and dd.year >= 2012 and pd.notna(zd[k]):
            dn[str(dd.year)] = float(zd[k]); set_("q1283", f, f"diesel_newest_week_{dd.year}", float(zd[k])); set_("q1283", f, f"diesel_newest_week_date_{dd.year}", k)
            rows.append(row(T2, "eia:EMD_EPD2D_PTE_NUS_DPG", "retail_price", f"{k}T00:00:00Z", float(zd[k]), "US on-highway diesel at the pump, the newest week held and the same week of each year (USD a gallon)", f"diesel_newest {dd.year}"))
    set_("q1283", f, "diesel_newest_rank_2026_high", order(dn).index("2026") + 1); set_("q1283", f, "diesel_newest_vs_2025_pct", pc(dn["2026"], dn["2025"]))
    set_("q1283", f, "diesel_newest_vs_oct19_pct", pc(float(zd[new]), float(zd["2026-10-19"])))
    set_("q1283", f, "heating_oil_change_vs_2019_pct", pc(ho["2026"], ho["2019"])); set_("q1283", f, "diesel_change_vs_2025_pct", pc(f["diesel_2026"], f["diesel_2025"]))
    A["q1283"]["sentence"] = (f"In the week of 19 October 2026 a gallon of heating oil cost homes ${ho['2026']:.2f}, {-gap['2026'] * 100:.0f} cents less than a gallon of diesel cost "
                              f"drivers (${f['diesel_2026']:.2f}). Heating oil cost less than diesel in that week of {f['years'] - f['years_heating_dearer']} of the {f['years']} years "
                              f"from 2012; only in 2022 did it cost more (by {gap['2022'] * 100:.0f} cents). Both were the dearest of the 15 years for that week: heating oil was "
                              f"{f['heating_oil_change_vs_2025_pct']:.0f}% above the same week of 2025 (${ho['2025']:.2f}).")
    assert f["heating_oil_rank_2026_high"] == 1 and f["years_heating_dearer"] == 1 and first_max(gap) == "2022"
    dz_rank = order({k[:4]: float(zd[k]) for k in wk}).index("2026") + 1
    set_("q1283", f, "diesel_rank_2026_high", dz_rank)
    assert dz_rank == 1

    # ---------------- q1284
    T = "eia_sector_energy_consumption_monthly"
    d = read(T, usecols=SER); ents = sorted(set(d.entity))
    f = answer("q1284", "How much energy did American homes use from January to August 2026, against the same months of each year from 2015?",
               "Refused: the ERW's copy of EIA's Monthly Energy Review consumption by sector holds 14 series, all of the commercial and industrial sectors (coal, gas, "
               "petroleum, renewables, electricity sold, losses and totals); the residential sector's series are not in it, so what homes used cannot be said from it.",
               [], [], [T], "", status="refused")
    set_("q1284", f, "entities", len(ents)); set_("q1284", f, "residential_held", any(e.startswith(("eia:TER", "eia:TNR", "eia:ESR")) for e in ents))

    # ---------------- q1285
    T = "eia_gas_consumption_state_monthly"
    d = read(T, usecols=SER); d = d[d.entity == "eia_gas_consumption:VRS:NUS"].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    mm = dict(zip(d.ts_utc.str[:7], d.v)); t = {}
    for y in sorted({k[:4] for k in mm}):
        ks = [f"{y}-{m:02d}" for m in range(1, 8)]
        if all(k in mm for k in ks):
            t[y] = float(sum(mm[k] for k in ks))
    rows = [row(T, "eia_gas_consumption:VRS:NUS", "consumption_residential_jan_jul", f"{y}-01-01T00:00:00Z", t[y], "US homes' natural gas, January to July (MMcf)", y) for y in sorted(t)]
    f = answer("q1285", "How much natural gas did American homes burn from January to July 2026, against the same months of each year from 2001?", "", [], rows, [T],
               "EIA's natural gas delivered to residential consumers, the US, million cubic feet, January to July of each year; the coldest months are most of it, so a "
               "mild or a cold winter moves it more than anything else. 2026's months are preliminary.")
    set_("q1285", f, "bcf_2026", t["2026"] / 1000); set_("q1285", f, "bcf_2019", t["2019"] / 1000); set_("q1285", f, "bcf_2025", t["2025"] / 1000)
    set_("q1285", f, "years", len(t)); set_("q1285", f, "first_year", min(t))
    o = order(t); set_("q1285", f, "rank_2026_high", o.index("2026") + 1); set_("q1285", f, "most_year", o[0]); set_("q1285", f, "most_bcf", t[o[0]] / 1000)
    set_("q1285", f, "least_year", o[-1]); set_("q1285", f, "least_bcf", t[o[-1]] / 1000)
    set_("q1285", f, "change_vs_2019_pct", pc(t["2026"], t["2019"])); set_("q1285", f, "change_vs_2025_pct", pc(t["2026"], t["2025"]))
    set_("q1285", f, "mean_2016_2025_bcf", sum(t[str(y)] for y in range(2016, 2026)) / 10 / 1000)
    A["q1285"]["sentence"] = (f"American homes burned {t['2026'] / 1e6:.2f} trillion cubic feet of natural gas from January to July 2026, {-f['change_vs_2025_pct']:.0f}% less than in the same "
                              f"months of 2025 ({t['2025'] / 1e6:.2f}) and {-f['change_vs_2019_pct']:.0f}% less than in 2019 ({t['2019'] / 1e6:.2f}): the sixth least of the "
                              f"{len(t)} years from 2001. The most was {t[o[0]] / 1e6:.2f} trillion, in {o[0]}; the least {t[o[-1]] / 1e6:.2f}, in {o[-1]}.")
    assert o.index("2026") + 1 == 21 and len(t) == 26

    # ================= BO2. The season, the car and the weather
    # ---------------- q1286
    T = "eia861m_utility_sales_monthly"
    parts = []
    for c in read(T, usecols=SER + ["node", "x_utility_number"], chunks=True):
        parts.append(c[(c.ts_utc.str[:7] == "2026-07") & c.variable.isin(["residential_sales", "residential_customers"])])
    d = pd.concat(parts); d["u"] = d.x_utility_number.astype(str); d["v"] = num(d.value); d = d[d.v.notna()]
    s = d.groupby(["u", "variable"]).v.sum(); nm = dict(d.groupby("u").node.last())
    big = [u for u in sorted(set(d.u)) if s.get((u, "residential_customers"), 0) >= 500000 and s.get((u, "residential_sales"), 0) > 0]
    k = {u: float(1000 * s[(u, "residential_sales")] / s[(u, "residential_customers")]) for u in big}; o = order(k)
    rows = [row(T, f"eia861m:{u}", "kwh_per_home_2026_07", "2026-07-01T00:00:00Z", k[u], f"{nm[u]}: residential sales over residential customers, July 2026 (kWh a home)", u) for u in o]
    f = answer("q1286", "Of the American utilities serving 500,000 homes or more, whose homes used the most electricity each in July 2026, and whose the least?", "", [], rows, [T],
               "Form EIA-861M, July 2026, each utility's residential sales over its residential customers, summed over its states (kWh a home in the month); the "
               "utilities with 500,000 residential customers or more. July 2026 is preliminary. Heat, home size and whether homes cool with electricity move it.")
    set_("q1286", f, "utilities", len(big))
    for i, u in enumerate(o[:3]):
        set_("q1286", f, f"most{i + 1}", u); set_("q1286", f, f"most{i + 1}_name", nm[u]); set_("q1286", f, f"most{i + 1}_kwh", k[u]); set_("q1286", f, f"most{i + 1}_homes", float(s[(u, "residential_customers")]))
    for i, u in enumerate(o[::-1][:3]):
        set_("q1286", f, f"least{i + 1}", u); set_("q1286", f, f"least{i + 1}_name", nm[u]); set_("q1286", f, f"least{i + 1}_kwh", k[u]); set_("q1286", f, f"least{i + 1}_homes", float(s[(u, "residential_customers")]))
    set_("q1286", f, "ratio_most_least", k[o[0]] / k[o[-1]])
    A["q1286"]["sentence"] = (f"Of {len(big)} American utilities serving 500,000 homes or more, Salt River Project's homes in Arizona used the most electricity each in July 2026: "
                              f"{k[o[0]]:,.0f} kWh, then Nevada Power's ({k[o[1]]:,.0f}) and Entergy Louisiana's ({k[o[2]]:,.0f}). Central Maine Power's homes used the least, "
                              f"{k[o[-1]]:,.0f} kWh, {f['ratio_most_least']:.1f} times less; then the Los Angeles Department of Water and Power's ({k[o[-2]]:,.0f}).")
    assert nm[o[0]] == "Salt River Project" and nm[o[-1]] == "Central Maine Power Co"

    # ---------------- q1287
    T = "noaa_climdiv_state_monthly"
    d = read(T, usecols=SER + ["node"]); d = d[(d.variable == "temp_avg") & (d.ts_utc.str[5:7] <= "09")].copy(); d["v"] = num(d.value); d = d[d.v.notna()]; d["y"] = d.ts_utc.str[:4]
    gm = d.groupby(["entity", "y"]).v.agg(["mean", "size"]); gm = gm[gm["size"] == 9]["mean"]; nm = dict(zip(d.entity, d.node))
    rk = {}; warm = []
    for e in sorted(nm):
        yy = {y: float(gm[(e, y)]) for (e2, y) in gm.index if e2 == e}
        if "2026" not in yy:
            continue
        rk[e] = order(yy).index("2026") + 1
        if e != "noaa_climdiv:110" and rk[e] == 1:
            warm.append(nm[e])
    us = {y: float(gm[("noaa_climdiv:110", y)]) for (e2, y) in gm.index if e2 == "noaa_climdiv:110"}
    rows = [row(T, "noaa_climdiv:110", "temp_avg_jan_sep", f"{y}-01-01T00:00:00Z", us[y], "Contiguous United States: mean temperature, January to September (degrees F)", f"US {y}") for y in sorted(us)]
    rows += [row(T, e, "rank_2026_jan_sep", "2026-01-01T00:00:00Z", rk[e], f"{nm[e]}: 2026's rank among the years held, January to September (1 the warmest)", nm[e]) for e in sorted(rk) if e != "noaa_climdiv:110"]
    f = answer("q1287", "In how many states were January to September 2026 warmer than the same months of every year held?", "", [], rows, [T],
               "NOAA's statewide average temperatures (climate divisional data), the plain mean of the nine months, the 48 contiguous states and the contiguous US; the "
               "table holds the years from 2000, so 'every year held' is 27 years, not NOAA's record from 1895.")
    set_("q1287", f, "states", sum(1 for e in rk if e != "noaa_climdiv:110")); set_("q1287", f, "states_warmest", len(warm)); set_("q1287", f, "states_warmest_list", "; ".join(sorted(warm)))
    set_("q1287", f, "states_top3", sum(1 for e in rk if e != "noaa_climdiv:110" and rk[e] <= 3)); set_("q1287", f, "us_rank_2026", rk["noaa_climdiv:110"])
    set_("q1287", f, "us_2026_f", us["2026"]); set_("q1287", f, "us_warmest_year", first_max(us)); set_("q1287", f, "us_warmest_f", us[first_max(us)]); set_("q1287", f, "years", len(us)); set_("q1287", f, "first_year", min(us))
    set_("q1287", f, "oh_rank_2026", rk[[e for e in nm if nm[e] == "Ohio"][0]])
    us2 = order(us)[1]
    set_("q1287", f, "us_second_year", us2); set_("q1287", f, "us_second_f", us[us2])
    A["q1287"]["sentence"] = (f"In {len(warm)} of the 48 contiguous states January to September 2026 were warmer than the same months of every year from 2000, and in "
                              f"{f['states_top3']} they were among the three warmest. Across the lower 48 they averaged {us['2026']:.1f} degrees F, the warmest of the {len(us)} years "
                              f"held ({us2}: {us[us2]:.1f}). Texas, California, Arizona and Colorado are among the {len(warm)}; Ohio's ranked {f['oh_rank_2026']}th.")
    assert first_max(us) == "2026" and "Texas" in warm and "California" in warm and "Arizona" in warm and "Colorado" in warm

    # ---------------- q1288
    T = "eia930_subba_demand_hourly"
    TZ = {"ISNE": "America/New_York", "NYIS": "America/New_York", "PJM": "America/New_York", "MISO": "America/Chicago", "ERCO": "America/Chicago", "SWPP": "America/Chicago",
          "SWPW": "America/Denver", "PNM": "America/Denver", "BHBA": "America/Denver", "CISO": "America/Los_Angeles"}
    d = read(T, usecols=SER + ["node"]); d["v"] = num(d.value); d = d[d.v.notna()].copy(); d["par"] = d.entity.str.split(":").str[1]
    d["t"] = pd.to_datetime(d.ts_utc, utc=True)
    parts = []
    for par, tz in TZ.items():
        x = d[d.par == par].copy(); lt = x.t.dt.tz_convert(tz)
        x["h"] = lt.dt.hour; x["mo"] = lt.dt.month; x["dy"] = lt.dt.day; x["yr"] = lt.dt.year
        parts.append(x[(x.h == 18) & (x.yr == 2026) & x.mo.isin([11, 12]) & (x.dy <= 14)])
    x = pd.concat(parts); nm = dict(zip(x.entity, x.node))
    cnt = x.groupby(["entity", "mo"]).v.size(); mn = x.groupby(["entity", "mo"]).v.mean()
    ok = [e for e in sorted(nm) if cnt.get((e, 11), 0) == 14 and cnt.get((e, 12), 0) == 14]
    nov = {e: float(mn[(e, 11)]) for e in ok}; dec = {e: float(mn[(e, 12)]) for e in ok}
    mw = {e: dec[e] - nov[e] for e in ok}; pp = {e: pc(dec[e], nov[e]) for e in ok if nov[e] >= 100}; o = order(mw)
    rows = [row(T, e, "demand_6pm_mean", f"2026-{m}-01T00:00:00Z", (nov if m == "11" else dec)[e], f"{nm[e]}: demand at 6 pm local, the mean of days 1 to 14 (MW)", f"{e} {m}") for e in o[:10] for m in ("11", "12")]
    f = answer("q1288", "Which city's area used the most more electricity at 6 pm on 1 to 14 December 2026 than at 6 pm on 1 to 14 November 2026?", "", [], rows, [T],
               "EIA-930's hourly demand by balancing-authority subregion, the hour beginning 6 pm in each parent grid's own time (Eastern for ISO New England, New York "
               "and PJM; Central for MISO, ERCOT and SPP; Mountain for SPP West, PNM and Black Hills; Pacific for California), the mean of 1 to 14 December against 1 to "
               "14 November 2026; the subregions with all 28 hours. A subregion is a utility's or a zone's area, not a city's; MISO's eastern zones keep Eastern time, "
               "so their hour is 7 pm there. Clocks went back on 1 November.")
    set_("q1288", f, "areas", len(ok)); set_("q1288", f, "areas_more", sum(1 for e in ok if mw[e] > 0))
    for i, e in enumerate(o[:3]):
        set_("q1288", f, f"mw{i + 1}", e); set_("q1288", f, f"mw{i + 1}_name", nm[e]); set_("q1288", f, f"mw{i + 1}_added", mw[e]); set_("q1288", f, f"mw{i + 1}_nov", nov[e]); set_("q1288", f, f"mw{i + 1}_dec", dec[e])
    for i, e in enumerate(order(pp)[:3]):
        set_("q1288", f, f"pct{i + 1}", e); set_("q1288", f, f"pct{i + 1}_name", nm[e]); set_("q1288", f, f"pct{i + 1}_pct", pp[e])
    set_("q1288", f, "sum_nov", sum(nov.values())); set_("q1288", f, "sum_dec", sum(dec.values()))
    A["q1288"]["sentence"] = (f"Pacific Gas and Electric's area in California used the most more electricity at 6 pm on 1 to 14 December 2026 than on 1 to 14 November: {mw[o[0]]:,.0f} MW "
                              f"more on average ({dec[o[0]]:,.0f} against {nov[o[0]]:,.0f}), then two of MISO's zones. {f['areas_more']} of the {len(ok)} subregions held used more. "
                              f"In percent, Tri-State's area in New Mexico rose the most, {f['pct1_pct']:.0f}%.")
    assert o[0] == "eia930_subba:CISO:PGAE" and f["pct1"] == "eia930_subba:PNM:TSGT"

    # ---------------- q1289
    T = "afdc_vehicle_registrations_annual"
    d = read(T, usecols=SER); d = d[(d.entity == "afdc_reg:US") & d.variable.isin(["registrations_hev", "registrations_ev", "registrations_phev"])]
    v = {(r.variable[14:], r.ts_utc[:4]): float(r.value) for r in d.itertuples()}
    rows = [row(T, "afdc_reg:US", f"registrations_{k}", f"{y}-01-01T00:00:00Z", v[(k, y)], f"US vehicles registered: {k}", f"{k} {y}") for k in ("hev", "ev", "phev") for y in sorted({yy for kk, yy in v if kk == k})]
    f = answer("q1289", "How many hybrid cars (not plug-in) were registered in America in 2025, against 2020, and against battery-electric cars?", "", [], rows, [T],
               "The Alternative Fuels Data Center's vehicle registrations (Experian's counts, rounded to the hundred), the US row: hybrid electric vehicles (not plug-in), "
               "battery-electric and plug-in hybrid; light-duty vehicles in operation, not sales.")
    for k in ("hev", "ev", "phev"):
        for y in ("2020", "2024", "2025"):
            set_("q1289", f, f"{k}_{y}", v[(k, y)])
    set_("q1289", f, "hev_change_pct", pc(v[("hev", "2025")], v[("hev", "2020")])); set_("q1289", f, "hev_over_ev_2025", v[("hev", "2025")] / v[("ev", "2025")])
    set_("q1289", f, "hev_over_ev_2020", v[("hev", "2020")] / v[("ev", "2020")])
    set_("q1289", f, "hev_added", v[("hev", "2025")] - v[("hev", "2020")]); set_("q1289", f, "ev_added", v[("ev", "2025")] - v[("ev", "2020")])
    set_("q1289", f, "hev_added_2025", v[("hev", "2025")] - v[("hev", "2024")]); set_("q1289", f, "ev_added_2025", v[("ev", "2025")] - v[("ev", "2024")])
    A["q1289"]["sentence"] = (f"{v[('hev', '2025')] / 1e6:.1f} million hybrid cars that do not plug in were registered in America in 2025, against {v[('hev', '2020')] / 1e6:.1f} million in "
                              f"2020 ({f['hev_change_pct']:.0f}% more), and {f['hev_over_ev_2025']:.1f} times the {v[('ev', '2025')] / 1e6:.1f} million battery-electric cars. "
                              f"The count of hybrids rose by {f['hev_added_2025'] / 1e6:.1f} million in 2025 alone, battery-electric cars by {f['ev_added_2025'] / 1e6:.1f} million.")

    # ---------------- q1290
    T = "generator_pipeline_by_grid"
    d = read(T); d = d[(d.ts_utc.str[:7] == "2026-09") & (d.x_planned_year.astype(str).str[:4] == "2027") & (d.entity.str.count(":") == 5)].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    mw = d[d.variable == "planned_mw"].groupby("x_ba").v.sum(); n_ = d[d.variable == "planned_count"].groupby("x_ba").v.sum()
    src = d[d.variable == "planned_mw"].groupby(["x_ba", "x_energy_source"]).v.sum()
    mwd = {b: float(x) for b, x in mw.items()}; o = order(mwd)
    rows = [row(T, f"eia860m_pipeline:{b}", "planned_mw_2027", "2026-09-01T00:00:00Z", mwd[b], f"{b}: generators planned to start in 2027, every status (MW)", b) for b in o[:10]]
    rows += [row(T, f"eia860m_pipeline:{b}:{s_}", "planned_mw_2027", "2026-09-01T00:00:00Z", float(src[(b, s_)]), f"{b}, {s_}: planned to start in 2027 (MW)", f"{b} {s_}") for b in o[:3] for s_ in sorted({ss for bb, ss in src.index if bb == b})]
    f = answer("q1290", "Which American grid has the most power plants planned to start running in 2027, in EIA's list of September 2026, and of which kind?", "", [], rows, [T],
               "EIA-860M's planned generators (the September 2026 file), MW planned to start in 2027 by balancing authority and energy source, every status from planned "
               "to under construction; a plan, not a promise: many slip or are cancelled. MWH is battery storage, SUN solar, NG natural gas.")
    for i, b in enumerate(o[:3]):
        set_("q1290", f, f"rank{i + 1}", b); set_("q1290", f, f"rank{i + 1}_mw", mwd[b]); set_("q1290", f, f"rank{i + 1}_count", float(n_[b]))
        ss = {s_: float(src[(b, s_)]) for bb, s_ in src.index if bb == b}
        for j, s_ in enumerate(order(ss)[:3]):
            set_("q1290", f, f"rank{i + 1}_src{j + 1}", s_); set_("q1290", f, f"rank{i + 1}_src{j + 1}_mw", ss[s_])
    set_("q1290", f, "us_mw", float(mw.sum())); set_("q1290", f, "us_count", float(n_.sum())); set_("q1290", f, "grids", len(mwd)); set_("q1290", f, "rank1_share", 100 * mwd[o[0]] / float(mw.sum()))
    A["q1290"]["sentence"] = (f"Texas's grid (ERCOT) has the most power plants planned to start running in 2027 in EIA's list of September 2026: {mwd['ERCO'] / 1000:.1f} GW in "
                              f"{f['rank1_count']:.0f} generators, {f['rank1_share']:.0f}% of the country's {f['us_mw'] / 1000:.1f} GW. Most is solar ({f['rank1_src1_mw'] / 1000:.1f} GW) "
                              f"and batteries ({f['rank1_src2_mw'] / 1000:.1f} GW); gas is {f['rank1_src3_mw'] / 1000:.1f} GW. MISO follows ({mwd['MISO'] / 1000:.1f} GW), then "
                              f"California's grid ({mwd['CISO'] / 1000:.1f} GW).")
    assert o[:3] == ["ERCO", "MISO", "CISO"] and f["rank1_src1"] == "SUN" and f["rank1_src2"] == "MWH" and f["rank1_src3"] == "NG"

    # ================= BO3. Plants, fuel and money
    # ---------------- q1291
    T = "eia_crude_imports_by_country"
    d = read(T, usecols=SER); d = d[d.entity.isin(["eia:MCRIMUSMX2", "eia:MCRIMUS2"])].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    def jsrate(ser):
        out = {}
        for y in sorted({k[:4] for k in ser}):
            ks = [f"{y}-{m:02d}" for m in range(1, 10)]
            if all(k in ser for k in ks):
                out[y] = float(sum(ser[k] * mdays(k) for k in ks) / sum(mdays(k) for k in ks))
        return out
    mx = jsrate(dict(zip(d[d.entity == "eia:MCRIMUSMX2"].ts_utc.str[:7], d[d.entity == "eia:MCRIMUSMX2"].v)))
    al = jsrate(dict(zip(d[d.entity == "eia:MCRIMUS2"].ts_utc.str[:7], d[d.entity == "eia:MCRIMUS2"].v)))
    rows = [row(T, "eia:MCRIMUSMX2", "imports_jan_sep_kbd", f"{y}-01-01T00:00:00Z", mx[y], "US crude oil imports from Mexico, January to September (thousand barrels a day)", y) for y in sorted(mx)]
    f = answer("q1291", "How much crude oil did the US import from Mexico from January to September 2026, against the same months of each year held?", "", [], rows, [T],
               "EIA's US crude oil imports by country of origin, thousand barrels a day, the day-weighted mean of January to September of each year from 1973; 2026's "
               "months are preliminary.")
    set_("q1291", f, "kbd_2026", mx["2026"]); set_("q1291", f, "kbd_2019", mx["2019"]); set_("q1291", f, "kbd_2025", mx["2025"]); set_("q1291", f, "years", len(mx)); set_("q1291", f, "first_year", min(mx))
    ol = order(mx, False); set_("q1291", f, "rank_2026_low", ol.index("2026") + 1); set_("q1291", f, "least_year", ol[0])
    set_("q1291", f, "most_year", first_max(mx)); set_("q1291", f, "most_kbd", mx[first_max(mx)])
    set_("q1291", f, "share_2026", 100 * mx["2026"] / al["2026"]); set_("q1291", f, "share_2019", 100 * mx["2019"] / al["2019"]); set_("q1291", f, "change_vs_2019_pct", pc(mx["2026"], mx["2019"]))
    A["q1291"]["sentence"] = (f"The US imported {mx['2026']:.0f} thousand barrels a day of crude oil from Mexico from January to September 2026, {-f['change_vs_2019_pct']:.0f}% less than in the "
                              f"same months of 2019 ({mx['2019']:.0f} thousand) and the {ol.index('2026') + 1}th least of the {len(mx)} years from 1973: {f['share_2026']:.1f}% of all crude "
                              f"imports, against {f['share_2019']:.1f}%. The most was {mx[first_max(mx)]:,.0f} thousand a day, in {first_max(mx)}.")
    assert ol.index("2026") + 1 == 6 and first_max(mx) == "2006"

    # ---------------- q1292
    T = "eia_basin_production_monthly"
    d = read(T, usecols=SER + ["node"]); d = d[d.variable == "crude_production"].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    t = {}; nm = {}
    for e, x in d.groupby("entity"):
        t[e] = jsrate(dict(zip(x.ts_utc.str[:7], x.v))); nm[e] = x.node.iloc[0].replace("Crude Oil Production: ", "")
    ch = {e: t[e]["2026"] - t[e]["2025"] for e in t}; o = order(ch, False)
    rows = [row(T, e, "crude_jan_sep_kbd", f"{y}-01-01T00:00:00Z", t[e][y], f"{nm[e]}: crude oil production, January to September (thousand barrels a day)", f"{nm[e]} {y}") for e in o for y in ("2025", "2026")]
    f = answer("q1292", "Which American basin's oil output fell the most from January to September 2026, against the same months of 2025?", "", [], rows, [T],
               "EIA's crude oil production by region (the Drilling Productivity Report's regions, now in the Short-Term Energy Outlook), thousand barrels a day, the "
               "day-weighted mean of January to September; the newest months are EIA's estimates. 'Rest of Lower 48' is every field outside the six named.")
    for i, e in enumerate(o):
        set_("q1292", f, f"rank{i + 1}", nm[e]); set_("q1292", f, f"rank{i + 1}_kbd_change", ch[e]); set_("q1292", f, f"rank{i + 1}_pct", pc(t[e]["2026"], t[e]["2025"]))
        set_("q1292", f, f"rank{i + 1}_kbd_2026", t[e]["2026"]); set_("q1292", f, f"rank{i + 1}_kbd_2025", t[e]["2025"])
    set_("q1292", f, "total_2026", sum(t[e]["2026"] for e in t)); set_("q1292", f, "total_2025", sum(t[e]["2025"] for e in t)); set_("q1292", f, "basins", len(t))
    A["q1292"]["sentence"] = (f"Of the named basins, Eagle Ford's oil output fell the most from January to September 2026: {-f['rank2_kbd_change']:.0f} thousand barrels a day less than in "
                              f"the same months of 2025 ({-f['rank2_pct']:.1f}%), to {f['rank2_kbd_2026']:,.0f} thousand; the fields outside the named basins fell by "
                              f"{-f['rank1_kbd_change']:.0f} thousand together. Bakken fell {-f['rank3_kbd_change']:.0f} thousand. The Permian rose {f['rank6_kbd_change']:.0f} thousand, "
                              f"to {f['rank6_kbd_2026']:,.0f}, and the lower 48 as EIA splits it by {f['total_2026'] - f['total_2025']:.0f} thousand in all.")
    assert [nm[e] for e in o][:3] == ["Rest of Lower 48 States", "Eagle Ford", "Bakken"] and nm[o[-1]] == "Permian"

    # ---------------- q1293
    T = "eia_gas_trade_monthly"
    d = read(T, usecols=SER); d = d[d.entity.isin(["eia:N9102CN2", "eia:N9132CN2"])].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    def jsum(ser, mm_):
        out = {}
        for y in sorted({k[:4] for k in ser}):
            ks = [f"{y}-{m:02d}" for m in range(1, mm_ + 1)]
            if all(k in ser for k in ks):
                out[y] = float(sum(ser[k] for k in ks))
        return out
    imp = jsum(dict(zip(d[d.entity == "eia:N9102CN2"].ts_utc.str[:7], d[d.entity == "eia:N9102CN2"].v)), 9)
    exp = jsum(dict(zip(d[d.entity == "eia:N9132CN2"].ts_utc.str[:7], d[d.entity == "eia:N9132CN2"].v)), 9)
    rows = [row(T, e, k_, f"{y}-01-01T00:00:00Z", dd_[y], lab, f"{k_} {y}") for e, k_, dd_, lab in (("eia:N9102CN2", "imports_jan_sep", imp, "US natural gas pipeline imports from Canada, January to September (MMcf)"),
                                                                                                ("eia:N9132CN2", "exports_jan_sep", exp, "US natural gas pipeline exports to Canada, January to September (MMcf)")) for y in sorted(dd_)]
    f = answer("q1293", "How much natural gas did the US take from Canada by pipeline from January to September 2026, against what it sent to Canada, and against the same months of 2019?",
               "", [], rows, [T],
               "EIA's US natural gas pipeline imports from Canada and exports to Canada, million cubic feet, January to September; 2026's months are preliminary. Much of "
               "what crosses comes back the other way at another point, so the net is the measure of what Canada supplies.")
    for y in ("2019", "2025", "2026"):
        set_("q1293", f, f"imports_bcf_{y}", imp[y] / 1000); set_("q1293", f, f"exports_bcf_{y}", exp[y] / 1000); set_("q1293", f, f"net_bcf_{y}", (imp[y] - exp[y]) / 1000)
    set_("q1293", f, "imports_change_pct", pc(imp["2026"], imp["2019"])); set_("q1293", f, "exports_change_pct", pc(exp["2026"], exp["2019"]))
    set_("q1293", f, "net_change_pct", pc(imp["2026"] - exp["2026"], imp["2019"] - exp["2019"])); set_("q1293", f, "years", len(imp))
    set_("q1293", f, "net_most_year", first_max({y: imp[y] - exp[y] for y in imp}))
    A["q1293"]["sentence"] = (f"The US took {imp['2026'] / 1e6:.2f} trillion cubic feet of natural gas from Canada by pipeline from January to September 2026 and sent "
                              f"{exp['2026'] / 1e6:.2f} trillion back: {(imp['2026'] - exp['2026']) / 1e6:.2f} trillion net, {f['net_change_pct']:.0f}% more than in the same months of 2019 "
                              f"({(imp['2019'] - exp['2019']) / 1e6:.2f}) but {-pc(imp['2026'] - exp['2026'], imp['2025'] - exp['2025']):.0f}% less than in 2025 "
                              f"({(imp['2025'] - exp['2025']) / 1e6:.2f}). What it sent to Canada rose {f['exports_change_pct']:.0f}% on 2019.")

    # ---------------- q1294
    T = "carb_auction_allowance_prices"
    d = read(T, usecols=SER + ["node"]); d = d[(d.entity == "carb:current_auction") & (d.ts_utc.str[5:7] == "11") & (d.ts_utc.str[:4] >= "2019")].copy(); d["v"] = num(d.value)
    p = {r.ts_utc[:4]: float(r.v) for r in d[d.variable == "settlement_price"].itertuples()}
    so = {r.ts_utc[:4]: float(r.v) for r in d[d.variable == "allowances_sold"].itertuples()}; of = {r.ts_utc[:4]: float(r.v) for r in d[d.variable == "allowances_offered"].itertuples()}
    rows = [row(T, "carb:current_auction", "settlement_price", f"{y}-11-01T00:00:00Z", p[y], "California-Quebec joint auction, current vintage: settlement price (USD a tonne of CO2)", y) for y in sorted(p)]
    f = answer("q1294", "What did a California carbon allowance sell for at the November 2026 auction, against the November auction of each year from 2019?", "", [], rows, [T],
               "CARB's quarterly cap-and-trade auctions (joint with Quebec), the current-vintage settlement price, dollars a tonne of CO2 as paid; one allowance is a tonne.")
    for y in sorted(p):
        set_("q1294", f, f"price_{y}", p[y]); set_("q1294", f, f"sold_share_{y}", 100 * so[y] / of[y])
    set_("q1294", f, "change_vs_2019_pct", pc(p["2026"], p["2019"])); set_("q1294", f, "change_vs_2025_pct", pc(p["2026"], p["2025"]))
    set_("q1294", f, "highest_year", first_max(p)); set_("q1294", f, "highest", p[first_max(p)]); set_("q1294", f, "auctions", len(p))
    A["q1294"]["sentence"] = (f"A California carbon allowance sold for ${p['2026']:.2f} a tonne at the November 2026 auction, {f['change_vs_2025_pct']:.0f}% more than in November 2025 "
                              f"(${p['2025']:.2f}) and {f['change_vs_2019_pct']:.0f}% more than in November 2019 (${p['2019']:.2f}). The highest November of the eight was 2023's "
                              f"${p['2023']:.2f}; every allowance offered sold in each.")
    assert first_max(p) == "2023" and all(so[y] == of[y] for y in p)

    # ---------------- q1295
    T = "statcan_oil_gas_supply_monthly"
    d = read(T, usecols=SER); d = d[(d.entity == "statcan_oil:ca") & d.variable.isin(["exports", "export_to_the_united_states", "crude_oil_production"])].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    sr = {k: dict(zip(x.ts_utc.str[:7], x.v)) for k, x in d.groupby("variable")}
    e = jsum(sr["exports"], 7); u = jsum(sr["export_to_the_united_states"], 7); prd = jsum(sr["crude_oil_production"], 7)
    rows = [row(T, "statcan_oil:ca", "exports_jan_jul", f"{y}-01-01T00:00:00Z", e[y], "Canada: crude oil exports, January to July (cubic metres)", y) for y in sorted(e)]
    f = answer("q1295", "How much crude oil did Canada export from January to August 2026, against the same months of 2019?",
               "", [], rows, [T],
               "Statistics Canada, table 25-10-0063-01 (crude oil and equivalent supply and disposition), Canada, exports, cubic metres; the table holds 2026 to July, "
               "so the months are January to July. A cubic metre is about 6.3 barrels (a conversion, not the table's).")
    for y in ("2019", "2025", "2026"):
        set_("q1295", f, f"exports_m3_{y}", e[y]); set_("q1295", f, f"to_us_share_{y}", 100 * u[y] / e[y]); set_("q1295", f, f"export_share_of_production_{y}", 100 * e[y] / prd[y])
        set_("q1295", f, f"exports_m3_per_day_{y}", e[y] / sum(mdays(f"{y}-{m:02d}") for m in range(1, 8)))
    set_("q1295", f, "change_vs_2019_pct", pc(e["2026"], e["2019"])); set_("q1295", f, "change_vs_2025_pct", pc(e["2026"], e["2025"]))
    set_("q1295", f, "years", len(e)); set_("q1295", f, "rank_2026_high", order(e).index("2026") + 1)
    set_("q1295", f, "refused_in_part", "August 2026: the table holds Canada's crude oil to July 2026")
    A["q1295"]["sentence"] = (f"Answered in part (the table holds 2026 to July): Canada exported {e['2026'] / 1e6:.1f} million cubic metres of crude oil from January to July 2026, "
                              f"{f['change_vs_2019_pct']:.0f}% more than in the same months of 2019 ({e['2019'] / 1e6:.1f} million) and the most of the {len(e)} years held; "
                              f"{f['export_share_of_production_2026']:.0f}% of what it produced. The United States took {f['to_us_share_2026']:.1f}% of it, against "
                              f"{f['to_us_share_2019']:.1f}% in 2019.")
    assert order(e)[0] == "2026"

    # ================= BO4. Grids at home and abroad
    # ---------------- q1296
    T = "ba_supply_monthly"
    d = read(T, usecols=SER + ["x_to_ba"]); d = d[d.x_to_ba.isna() & d.variable.isin(["demand_all_days_mwh", "balance_all_days_mwh"])].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    pv = d.pivot_table(index=["entity", d.ts_utc.str[:7]], columns="variable", values="v", aggfunc="first").dropna()
    g = {}
    for e in sorted(set(pv.index.get_level_values(0))):
        x = pv.loc[e]; gen = dict(zip(x.index, x["demand_all_days_mwh"] - x["balance_all_days_mwh"]))
        t = jsum(gen, 9)
        if "2019" in t and "2026" in t:
            g[e] = t
    ch = {e: g[e]["2026"] - g[e]["2019"] for e in g}; pp = {e: pc(g[e]["2026"], g[e]["2019"]) for e in g}; o = order(ch)
    rows = [row(T, e, "own_generation_jan_sep", f"{y}-01-01T00:00:00Z", g[e][y], f"{e[7:]}: demand less net imports, all days, January to September (MWh)", f"{e} {y}") for e in o for y in ("2019", "2026")]
    f = answer("q1296", "Which American grid's own generation grew the most from January to September 2026, against the same months of 2019?", "", [], rows, [T],
               "EIA-930 as the ERW balances it for the seven grids it balances (ERCOT, PJM, MISO, SPP, ISO New England, California and New York): demand on all days "
               "less net imports on all days, January to September; what the grid made for itself, its own use included. The other grids are not balanced in the table.")
    for i, e in enumerate(o):
        set_("q1296", f, f"rank{i + 1}", e); set_("q1296", f, f"rank{i + 1}_twh_change", ch[e] / 1e6); set_("q1296", f, f"rank{i + 1}_pct", pp[e])
        set_("q1296", f, f"rank{i + 1}_twh_2026", g[e]["2026"] / 1e6); set_("q1296", f, f"rank{i + 1}_twh_2019", g[e]["2019"] / 1e6)
    set_("q1296", f, "grids", len(g)); set_("q1296", f, "fastest_pct", first_max(pp)); set_("q1296", f, "fastest_pct_value", pp[first_max(pp)])
    A["q1296"]["sentence"] = (f"Of the seven grids the table balances, Texas's (ERCOT) made the most more electricity for itself from January to September 2026 than in the same months of "
                              f"2019: {ch[o[0]] / 1e6:.1f} TWh more, {pp[o[0]]:.0f}% ({g[o[0]]['2026'] / 1e6:.1f} TWh against {g[o[0]]['2019'] / 1e6:.1f}). PJM added "
                              f"{ch[o[1]] / 1e6:.1f} TWh ({pp[o[1]]:.0f}%) and MISO {ch[o[2]] / 1e6:.1f} ({pp[o[2]]:.0f}%); New York's grid the least, {ch[o[-1]] / 1e6:.1f} TWh.")
    assert o[:3] == ["eia930:ERCO", "eia930:PJM", "eia930:MISO"] and o[-1] == "eia930:NYIS"

    # ---------------- q1297
    T = "smard_germany_monthly"
    d = read(T, usecols=SER); d["v"] = num(d.value)
    f = answer("q1297", "How much electricity did Germany import, net, from January to September 2026, against the same months of each year held?",
               "", [], [], [T], "", status="refused")
    sr = {k: dict(zip(x.ts_utc.str[:7], x.v)) for k, x in d.groupby("variable")}
    load = jsum(sr["grid_load"], 9); gen = {}
    for k, ser in sr.items():
        if k.startswith("generation_"):
            for ym, x in ser.items():
                gen[ym] = gen.get(ym, 0) + x
    gg = jsum(gen, 9)
    set_("q1297", f, "trade_held", any("import" in k or "export" in k for k in sr))
    for y in ("2019", "2026"):
        set_("q1297", f, f"load_twh_{y}", load[y] / 1e6); set_("q1297", f, f"generation_twh_{y}", gg[y] / 1e6)
    A["q1297"]["sentence"] = (f"Refused: SMARD's monthly file, as the ERW holds it, gives Germany's generation by source and its grid load, not what crossed its borders, so net imports "
                              f"cannot be said from it. Load less generation is not the same thing (pumped storage, the grid's own use and losses sit in it), so it is not given "
                              f"as an answer; the two are {f['load_twh_2026']:.1f} TWh of load and {f['generation_twh_2026']:.1f} TWh generated from January to September 2026.")

    # ---------------- q1298
    T = "ree_spain_balance_monthly"
    d = read(T, usecols=SER); d = d[d.variable == "cross_border_exchange_balance"].copy(); d["v"] = num(d.value)
    t = jsum(dict(zip(d.ts_utc.str[:7], d.v)), 9); ne = {y: -t[y] for y in t}
    rows = [row(T, "ree:ES", "net_exports_jan_sep", f"{y}-01-01T00:00:00Z", ne[y], "Spain: electricity sent abroad less brought in, January to September (MWh)", y) for y in sorted(ne)]
    f = answer("q1298", "How much electricity did Spain send to its neighbours, net, from January to September 2026, against the same months of each year from 2020?", "", [], rows, [T],
               "Red Eléctrica's national balance, the cross-border exchange balance (France, Portugal, Morocco and Andorra together; positive is net imports), "
               "January to September; net exports are its negative. 2026's months are provisional.")
    for y in sorted(ne):
        set_("q1298", f, f"net_exports_twh_{y}", ne[y] / 1e6)
    set_("q1298", f, "most_year", first_max(ne)); set_("q1298", f, "years", len(ne)); set_("q1298", f, "years_exporting", sum(1 for y in ne if ne[y] > 0))
    set_("q1298", f, "rank_2026_high", order(ne).index("2026") + 1)
    A["q1298"]["sentence"] = (f"Spain sent {ne['2026'] / 1e6:.1f} TWh more electricity to its neighbours than it brought in from January to September 2026, the second most of the "
                              f"{len(ne)} years from 2020 after 2022 ({ne['2022'] / 1e6:.1f} TWh). In 2020 and 2021 it brought in more than it sent ({-ne['2020'] / 1e6:.1f} and "
                              f"{-ne['2021'] / 1e6:.1f} TWh net); in 2025 it sent {ne['2025'] / 1e6:.1f} TWh.")
    assert first_max(ne) == "2022" and order(ne).index("2026") + 1 == 2

    # ---------------- q1299
    T = "eurostat_electricity_monthly"
    parts = []
    for c in read(T, usecols=SER + ["x_geo_code", "x_flag"], chunks=True):
        parts.append(c[(c.variable == "net_production:N9000") & c.x_geo_code.isin(EU27) & c.ts_utc.str[:4].isin(["2025", "2026"]) & (c.ts_utc.str[5:7] <= "08")])
    d = pd.concat(parts); d["v"] = num(d.value); d = d[d.v.notna()]
    cnt = d.groupby(["x_geo_code", d.ts_utc.str[:4]]).v.agg(["sum", "size"])
    nuc = {}
    for gco in EU27:
        if cnt.get("size", pd.Series(dtype=float)).get((gco, "2025"), 0) == 8 and cnt["size"].get((gco, "2026"), 0) == 8:
            a, b = float(cnt.loc[(gco, "2025"), "sum"]), float(cnt.loc[(gco, "2026"), "sum"])
            if a > 0 or b > 0:
                nuc[gco] = (a, b)
    ch = {gco: nuc[gco][1] - nuc[gco][0] for gco in nuc}; o = order(ch)
    rows = [row(T, f"eurostat_elec:{gco}", "nuclear_jan_aug", f"{y}-01-01T00:00:00Z", nuc[gco][i], f"{gco}: net electricity from nuclear, January to August (MWh)", f"{gco} {y}") for gco in o for i, y in enumerate(("2025", "2026"))]
    f = answer("q1299", "Which European Union country made the most more electricity from nuclear from January to August 2026, against the same months of 2025?", "", [], rows, [T],
               "Eurostat's monthly electricity statistics (nrg_cb_pem), net production from nuclear fuels and other fuels not elsewhere classified, January to August; "
               "the EU countries with nuclear and all sixteen months held. Some countries' 2026 months are not yet in Eurostat's file.")
    for i, gco in enumerate(o[:3]):
        set_("q1299", f, f"rank{i + 1}", gco); set_("q1299", f, f"rank{i + 1}_twh_change", ch[gco] / 1e6); set_("q1299", f, f"rank{i + 1}_twh_2026", nuc[gco][1] / 1e6); set_("q1299", f, f"rank{i + 1}_twh_2025", nuc[gco][0] / 1e6)
        set_("q1299", f, f"rank{i + 1}_pct", pc(nuc[gco][1], nuc[gco][0]))
    set_("q1299", f, "fall1", o[-1]); set_("q1299", f, "fall1_twh_change", ch[o[-1]] / 1e6)
    set_("q1299", f, "countries", len(nuc)); set_("q1299", f, "eu_twh_2026", sum(x[1] for x in nuc.values()) / 1e6); set_("q1299", f, "eu_twh_2025", sum(x[0] for x in nuc.values()) / 1e6)
    set_("q1299", f, "flagged_2026", int(((d.ts_utc.str[:4] == "2026") & d.x_geo_code.isin(list(nuc)) & d.x_flag.notna() & (d.x_flag.astype(str) != "")).sum()))
    A["q1299"]["sentence"] = (f"Of the {len(nuc)} EU countries with nuclear and every month held, France made the most more electricity from nuclear from January to August 2026: "
                              f"{ch['FR'] / 1e6:.1f} TWh more than in the same months of 2025 ({nuc['FR'][1] / 1e6:.1f} TWh against {nuc['FR'][0] / 1e6:.1f}). Finland added "
                              f"{ch['FI'] / 1e6:.1f} TWh ({f['rank2_pct']:.0f}%); Sweden made {-ch['SE'] / 1e6:.1f} TWh less. Belgium, Czechia, the Netherlands, Romania and Slovenia "
                              f"have no August 2026 in Eurostat's file yet and are left out.")
    assert sorted(nuc) == ["BG", "ES", "FI", "FR", "HU", "SE", "SK"]
    assert o[:2] == ["FR", "FI"] and o[-1] == "SE"

    # ---------------- q1300
    T = "ieso_generation_fuel_hourly"
    parts = []
    for c in read(T, usecols=SER, chunks=True):
        c = c[c.variable.str.startswith("generation_")].copy(); c["v"] = num(c.value); c = c[c.v.notna()]
        lt = pd.to_datetime(c.ts_utc, utc=True).dt.tz_convert("America/Toronto")
        c["yr"] = lt.dt.year.astype(str); c["md"] = lt.dt.month * 100 + lt.dt.day
        parts.append(c[c.md <= 1022][["variable", "yr", "v"]])
    d = pd.concat(parts); s = d.groupby(["yr", "variable"]).v.sum(); tot = d.groupby("yr").v.sum()
    yrs = [y for y in sorted(tot.index) if y >= "2020"]
    w = {y: float(100 * s[(y, "generation_wind")] / tot[y]) for y in yrs}
    rows = [row(T, "ieso:ontario", "wind_share_jan1_oct22", f"{y}-01-01T00:00:00Z", w[y], "Ontario: wind's share of generator output, 1 January to 22 October (percent)", y) for y in yrs]
    f = answer("q1300", "How much of Ontario's electricity came from wind from 1 January to 22 October 2026, against the same days of each year from 2020?", "", [], rows, [T],
               "IESO's hourly output of the generators it dispatches, by fuel, 1 January to 22 October in Ontario's time; wind over the sum of every fuel. Generators "
               "embedded in local distribution systems, much of Ontario's rooftop and small solar, are not in it.")
    for y in yrs:
        set_("q1300", f, f"wind_share_{y}", w[y]); set_("q1300", f, f"wind_twh_{y}", float(s[(y, "generation_wind")]) / 1e6); set_("q1300", f, f"total_twh_{y}", float(tot[y]) / 1e6)
        set_("q1300", f, f"gas_share_{y}", float(100 * s[(y, "generation_gas")] / tot[y])); set_("q1300", f, f"nuclear_share_{y}", float(100 * s[(y, "generation_nuclear")] / tot[y]))
    set_("q1300", f, "years", len(yrs)); set_("q1300", f, "most_year", first_max(w)); set_("q1300", f, "least_year", first_min(w)); set_("q1300", f, "rank_2026_high", order(w).index("2026") + 1)
    A["q1300"]["sentence"] = (f"Wind made {w['2026']:.1f}% of Ontario's electricity from 1 January to 22 October 2026 ({f['wind_twh_2026']:.1f} TWh of {f['total_twh_2026']:.1f}), against "
                              f"{w['2025']:.1f}% in the same days of 2025 and {w['2020']:.1f}% in 2020; its most was {w['2022']:.1f}% in 2022. Gas's share grew from "
                              f"{f['gas_share_2020']:.1f}% in 2020 to {f['gas_share_2026']:.1f}%, while nuclear's fell from {f['nuclear_share_2020']:.1f}% to {f['nuclear_share_2026']:.1f}%.")
    assert first_max(w) == "2022"
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bo.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBO.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
