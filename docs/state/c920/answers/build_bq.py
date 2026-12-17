"""Chain 920, Part BQ, route 1: answer the twenty questions of questions_bq.md (q1321 to q1340) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1321.csv to q1340.csv,
their .py and .do files, and answersBQ.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bq.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1321, 1341)]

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


    import re as _re
    QT = {}
    for l_ in open("C:/Users/Shared/Documents/erw-w3/docs/state/c920/questions_bq.md", encoding="utf-8"):
        m_ = _re.match(r"^- \*\*(q\d+)\.\*\* (.+?) \(`[^`]+`\)$", l_.rstrip("\n"))
        if m_:
            QT[m_.group(1)] = m_.group(2)
    assert len(QT) == 20, len(QT)
    SN = {v: k for k, v in NAMES.items()}; SN["the District of Columbia"] = "DC"; SN["District of Columbia"] = "DC"; SN["Puerto Rico"] = "PR"
    SN.pop("the District of Columbia")

    def area_states(text):
        out = set()
        for p in _re.split(r"[;:,]", text or ""):
            p = p.strip().rstrip(".")
            if p in SN:
                out.add(SN[p])
        return out

    def cnt(q, f, per, years, line, high=True, strict=False):
        for y in years:
            st = sorted(s for (s, yy) in per if yy == y)
            if high:
                hit = sorted(s for s in st if (per[(s, y)] > line if strict else per[(s, y)] >= line))
            else:
                hit = sorted(s for s in st if per[(s, y)] < line)
            set_(q, f, f"held_{y}", len(st)); set_(q, f, f"count_{y}", len(hit)); set_(q, f, f"list_{y}", " ".join(hit))

    def nm(lst):
        xs = [NAMES[s] for s in lst.split()]
        return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

    # ================= BQ1. The home, state by state
    # ---------------- q1321
    T = "doe_lead_energy_burden"
    d = S(read(T, usecols=["entity", "variable", "value", "geo", "x_level"]), ["geo", "x_level"]); d = d[(d.x_level == "state") & d.geo.str.startswith("US-")].copy()
    d["st"] = d.geo.str[3:]; d["v"] = num(d.value)
    w = d.pivot_table(index="st", columns="variable", values="v", aggfunc="first")
    low = ["ami_0_30", "ami_30_60", "ami_60_80"]
    w["cost"] = sum(w[f"households:{b}"] * w[f"energy_cost_avg:{b}"] for b in low); w["inc"] = sum(w[f"households:{b}"] * w[f"income_avg:{b}"] for b in low)
    w["hh"] = sum(w[f"households:{b}"] for b in low); w["burden"] = 100 * w.cost / w.inc
    per = {(s, "2022"): float(w.burden[s]) for s in w.index}
    rows = [row(T, f"doe_lead:{s}", "energy_burden_below_80pct_ami", "2022-01-01T00:00:00Z", per[(s, "2022")], f"{NAMES.get(s, 'Puerto Rico')}: homes below 80% of the area's median income, energy cost over income (%)", f"{s} 2022")
            for s in sorted(w.index)]
    rows += [row(T, f"doe_lead:{s}", "energy_burden:ami_0_30", "2022-01-01T00:00:00Z", float(w["energy_burden:ami_0_30"][s]), f"{NAMES.get(s, 'Puerto Rico')}: homes below 30% of the area's median income, energy cost over income (%)", f"{s} 2022")
             for s in sorted(w.index)]
    f = answer("q1321", QT["q1321"], "", [], rows, [T],
               "DOE's Low-Income Energy Affordability Data (LEAD) for 2022, built from the Census Bureau's survey of 2018 to 2022 and modelled energy costs: what a home "
               "spends on electricity, gas and other fuels over its income. Low income is taken as below 80% of the area's median income (DOE's and HUD's line); the "
               "three brackets below it are combined as cost over income across their homes. Puerto Rico is shown apart.")
    s51 = [s for s in w.index if s in ST51]
    cnt("q1321", f, {k: v for k, v in per.items() if k[0] in ST51}, ["2022"], 10.0, strict=True)
    set_("q1321", f, "count_6_2022", sum(1 for s in s51 if per[(s, "2022")] > 6)); set_("q1321", f, "list_6_2022", " ".join(sorted(s for s in s51 if per[(s, "2022")] > 6)))
    set_("q1321", f, "count_poorest_2022", sum(1 for s in s51 if w["energy_burden:ami_0_30"][s] > 10))
    set_("q1321", f, "list_poorest_under10_2022", " ".join(sorted(s for s in s51 if w["energy_burden:ami_0_30"][s] <= 10)))
    m = {s: per[(s, "2022")] for s in s51}
    set_("q1321", f, "highest", first_max(m)); set_("q1321", f, "highest_pct", m[first_max(m)]); set_("q1321", f, "lowest", first_min(m)); set_("q1321", f, "lowest_pct", m[first_min(m)])
    set_("q1321", f, "us_low_pct", float(100 * w.cost[s51].sum() / w.inc[s51].sum())); set_("q1321", f, "us_low_households", float(w.hh[s51].sum()))
    set_("q1321", f, "pr_low_pct", per[("PR", "2022")])
    A["q1321"]["sentence"] = (f"In {f['count_2022']} of the 50 states and DC ({nm(f['list_2022'])}) homes below 80% of their area's median income spent more than a tenth of "
                              f"their income on energy in 2022; in {f['count_6_2022']} they spent more than 6%. Across the country the {f['us_low_households'] / 1e6:.1f} million such homes "
                              f"spent {f['us_low_pct']:.1f}%, from {f['lowest_pct']:.1f}% in {NAMES[f['lowest']]} to {f['highest_pct']:.1f}% in {NAMES[f['highest']]} (Puerto Rico "
                              f"{f['pr_low_pct']:.1f}%). The poorest, below 30% of the median, spent more than a tenth in {f['count_poorest_2022']} of the 51.")

    # ---------------- q1322
    T = "eia_recs_households"
    d = S(read(T, usecols=["geo", "x_heading"]), ["geo", "x_heading"])
    f = answer("q1322", QT["q1322"],
               "Refused: EIA's household energy survey as the ERW holds it (RECS 2020, tables CE4.1 and CE4.11) is national, broken down by region and division, "
               "income, housing type, main heating fuel and the like; no state is in it, so the states where most homes heat with electricity cannot be counted from it.",
               [], [], [T], "", status="refused")
    set_("q1322", f, "headings", " | ".join(sorted(set(d.x_heading)))); set_("q1322", f, "geos", " ".join(sorted(set(d.geo))))

    # ---------------- q1323
    T = "eia_gas_consumers_state_annual"
    d = read(T, usecols=SER); d["y"] = d.ts_utc.str[:4]; d["v"] = num(d.value); d["a"] = d.entity.str.split(":").str[1]
    d = d[(d.variable == "residential_consumers") & d.y.isin(["2014", "2024"]) & d.v.notna()]
    d["st"] = d.a.where(d.a == "NUS", d.a.str[1:]).replace({"NUS": "US"}); d = d[d.st.isin(ST51 + ["US"]) & d.a.str[0].isin(["S", "N"])]
    per = {(r.st, r.y): float(r.v) for r in d.itertuples()}
    rows = [row(T, f"eia_gas_consumers:{'NUS' if s == 'US' else 'S' + s}", "residential_consumers", f"{y}-01-01T00:00:00Z", per[(s, y)], f"{NAMES.get(s, 'the US')}: homes with natural gas service (residential consumers)", f"{s} {y}")
            for (s, y) in sorted(per)]
    f = answer("q1323", QT["q1323"], "", [], rows, [T],
               "EIA's count of residential natural gas consumers by state: accounts at a gas utility, one a home or a building with one meter, so an apartment block "
               "on one meter counts once. A count that falls can be homes leaving gas or accounts merged; it is not a count of homes heating with gas.")
    st = sorted(s for s in ST51 if (s, "2014") in per and (s, "2024") in per); fell = [s for s in st if per[(s, "2024")] < per[(s, "2014")]]
    set_("q1323", f, "held", len(st)); set_("q1323", f, "count_fell", len(fell)); set_("q1323", f, "list_fell", " ".join(fell))
    set_("q1323", f, "us_2014", per[("US", "2014")]); set_("q1323", f, "us_2024", per[("US", "2024")]); set_("q1323", f, "us_change_pct", pc(per[("US", "2024")], per[("US", "2014")]))
    ch = {s: pc(per[(s, "2024")], per[(s, "2014")]) for s in st}
    set_("q1323", f, "most_fell", first_min(ch)); set_("q1323", f, "most_fell_pct", ch[first_min(ch)]); set_("q1323", f, "most_rose", first_max(ch)); set_("q1323", f, "most_rose_pct", ch[first_max(ch)])
    for s in fell:
        set_("q1323", f, f"{s}_2014", per[(s, "2014")]); set_("q1323", f, f"{s}_2024", per[(s, "2024")])
    A["q1323"]["sentence"] = (f"Homes with natural gas service fell from 2014 to 2024 in {f['count_fell']} of the 50 states and DC ({nm(f['list_fell'])}); across the country they "
                              f"rose {f['us_change_pct']:.1f}%, from {f['us_2014'] / 1e6:.1f} million to {f['us_2024'] / 1e6:.1f} million. The most fell in "
                              f"{NAMES[f['most_fell']]} ({f['most_fell_pct']:.1f}%); the most rose in {NAMES[f['most_rose']]} (+{f['most_rose_pct']:.0f}%).")

    # ---------------- q1324
    T = "eia_meters_state_annual"
    d = read(T, usecols=["entity", "ts_utc"])
    f = answer("q1324", QT["q1324"],
               "Refused: EIA's meters by state as the ERW holds them count smart meters (advanced metering infrastructure) only to 2019; 2020 to 2024 hold all meters "
               "alone, so neither 2024's smart meters nor their share can be counted from it. (EIA-861's advanced meters by utility, eia861_advanced_meters, hold "
               "2025; q1186 asked them.)", [], [], [T], "", status="refused")
    set_("q1324", f, "smart_last_year", d[d.entity.str.contains(":advanced_meter_infrastructure:")].ts_utc.str[:4].max())
    set_("q1324", f, "all_last_year", d[d.entity.str.contains(":all_meters:")].ts_utc.str[:4].max())

    # ---------------- q1325
    T = "eia_seds_residential_annual"
    d = S(read(T, usecols=SER + ["x_series"]), ["x_series"]); d["y"] = d.ts_utc.str[:4]; d["v"] = num(d.value); d["st"] = d.entity.str.split(":").str[2]
    d = d[d.y.isin(["2004", "2024"]) & d.v.notna() & d.x_series.isin(["TERCB", "TPOPP"])]
    e = {(r.st, r.y): float(r.v) for r in d[d.x_series == "TERCB"].itertuples()}; pp_ = {(r.st, r.y): float(r.v) for r in d[d.x_series == "TPOPP"].itertuples()}
    rows = [row(T, f"eia_seds_res:TERCB:{s}", "consumption", f"{y}-01-01T00:00:00Z", e[(s, y)], f"{NAMES.get(s, 'the US')}: energy used by homes (TBtu)", f"{s} {y}") for (s, y) in sorted(e)]
    rows += [row(T, f"eia_seds_res:TPOPP:{s}", "population", f"{y}-01-01T00:00:00Z", pp_[(s, y)], f"{NAMES.get(s, 'the US')}: resident population", f"{s} {y}") for (s, y) in sorted(pp_)]
    f = answer("q1325", QT["q1325"], "", [], rows, [T],
               "EIA's State Energy Data System: all energy used in homes (electricity as delivered, natural gas, oil, propane and wood), trillion Btu, as the year's "
               "weather left it: a mild winter lowers it. Per person divides by SEDS's resident population.")
    st = sorted(s for s in ST51 if (s, "2004") in e and (s, "2024") in e); less = [s for s in st if e[(s, "2024")] < e[(s, "2004")]]
    set_("q1325", f, "held", len(st)); set_("q1325", f, "count_less", len(less)); set_("q1325", f, "list_more", " ".join(s for s in st if s not in less))
    pp = {s: (e[(s, "2024")] / pp_[(s, "2024")]) / (e[(s, "2004")] / pp_[(s, "2004")]) - 1 for s in st if (s, "2004") in pp_ and (s, "2024") in pp_}
    set_("q1325", f, "held_per_person", len(pp)); set_("q1325", f, "count_less_per_person", sum(1 for x in pp.values() if x < 0))
    set_("q1325", f, "list_more_per_person", " ".join(s for s in sorted(pp) if pp[s] >= 0))
    set_("q1325", f, "us_2004_tbtu", e[("US", "2004")]); set_("q1325", f, "us_2024_tbtu", e[("US", "2024")]); set_("q1325", f, "us_change_pct", pc(e[("US", "2024")], e[("US", "2004")]))
    set_("q1325", f, "us_per_person_change_pct", 100 * ((e[("US", "2024")] / pp_[("US", "2024")]) / (e[("US", "2004")] / pp_[("US", "2004")]) - 1))
    set_("q1325", f, "us_pop_change_pct", pc(pp_[("US", "2024")], pp_[("US", "2004")]))
    ch = {s: pc(e[(s, "2024")], e[(s, "2004")]) for s in st}
    set_("q1325", f, "most_fell", first_min(ch)); set_("q1325", f, "most_fell_pct", ch[first_min(ch)]); set_("q1325", f, "most_rose", first_max(ch)); set_("q1325", f, "most_rose_pct", ch[first_max(ch)])
    A["q1325"]["sentence"] = (f"Homes used less energy in 2024 than in 2004 in {f['count_less']} of the 50 states and DC, and less per person in all {f['count_less_per_person']}. "
                              f"Across the country homes used {abs(f['us_change_pct']):.0f}% less ({f['us_2024_tbtu']:,.0f} against {f['us_2004_tbtu']:,.0f} trillion Btu) while the "
                              f"people grew {f['us_pop_change_pct']:.0f}%: {abs(f['us_per_person_change_pct']):.0f}% less a person. The {51 - f['count_less']} where homes used more were "
                              f"{nm(f['list_more'])}.")

    # ---------------- q1326
    T = "eia861_utility_reliability"
    d = S(read(T, usecols=SER + ["x_state"]), ["x_state"]); d["y"] = d.ts_utc.str[:4]; d["v"] = num(d.value)
    d = d[d.y.isin(["2015", "2025"]) & d.variable.isin(["ieee_saidi_with_med", "ieee_customers"]) & d.v.notna()]
    w = d.pivot_table(index=["entity", "x_state", "y"], columns="variable", values="v", aggfunc="first").dropna()
    w = w[w.ieee_customers > 0].reset_index(); w["m"] = w.ieee_saidi_with_med * w.ieee_customers; w = w[w.x_state.isin(ST51)]
    g = w.groupby(["x_state", "y"]).agg(m=("m", "sum"), c=("ieee_customers", "sum"), n=("m", "size"))
    per = {k: float(r.m / r.c) for k, r in g.iterrows()}
    rows = [row(T, f"eia861_reliability:{s}", "ieee_saidi_with_med_weighted", f"{y}-01-01T00:00:00Z", per[(s, y)] / 60, f"{NAMES[s]}: hours without power per customer, major events counted (IEEE, customer-weighted)", f"{s} {y}")
            for (s, y) in sorted(per)]
    f = answer("q1326", QT["q1326"], "", [], rows, [T],
               "EIA-861's reliability: each utility's minutes without power per customer in the year (SAIDI), major event days counted, under the IEEE standard, "
               "weighted by the utility's customers. Utilities that report under another standard, or none (most small ones), are left out: about 114 million "
               "customers in 2015 and 131 million in 2025. One storm can carry a state's year.")
    cnt("q1326", f, per, ["2015", "2025"], 480.0, strict=True)
    for y in ("2015", "2025"):
        gy = g[g.index.get_level_values(1) == y]
        set_("q1326", f, f"us_hours_{y}", float(gy.m.sum() / gy.c.sum() / 60)); set_("q1326", f, f"customers_{y}", float(gy.c.sum())); set_("q1326", f, f"utilities_{y}", int(gy.n.sum()))
        set_("q1326", f, f"count_4h_{y}", sum(1 for k, x in per.items() if k[1] == y and x > 240))
        for s in sorted(k[0] for k in per if k[1] == y and per[k] > 480):
            set_("q1326", f, f"{s}_hours_{y}", per[(s, y)] / 60)
    m = {k[0]: x for k, x in per.items() if k[1] == "2025"}
    set_("q1326", f, "longest_2025", first_max(m)); set_("q1326", f, "longest_2025_hours", m[first_max(m)] / 60)
    d = S(read(T, usecols=SER + ["x_state"]), ["x_state"]); d["y"] = d.ts_utc.str[:4]; d["v"] = num(d.value)
    d = d[d.variable.isin(["ieee_saidi_with_med", "ieee_saidi_without_med", "ieee_customers"]) & d.v.notna() & d.x_state.isin(ST51)]
    w = d.pivot_table(index=["entity", "x_state", "y"], columns="variable", values="v", aggfunc="first").reset_index()
    w = w[w.ieee_customers > 0]
    for var, key in (("ieee_saidi_with_med", "with"), ("ieee_saidi_without_med", "without")):
        x = w[w[var].notna()].copy(); x["m"] = x[var] * x.ieee_customers
        gy = x.groupby("y").agg(m=("m", "sum"), c=("ieee_customers", "sum"))
        for y in [str(z) for z in range(2015, 2026)]:
            set_("q1326", f, f"run_{key}_{y}", float(gy.m[y] / gy.c[y] / 60))
        if key == "with":
            gs_ = x.groupby(["x_state", "y"]).agg(m=("m", "sum"), c=("ieee_customers", "sum"))
            for y in [str(z) for z in range(2015, 2026)]:
                hit = sorted(s_ for (s_, yy), r_ in gs_.iterrows() if yy == y and r_.m / r_.c > 480)
                set_("q1326", f, f"run_count8_{y}", len(hit)); set_("q1326", f, f"run_list8_{y}", " ".join(hit)); set_("q1326", f, f"run_customers_{y}", float(gy.c[y]))
            for (s_, yy), r_ in sorted(gs_.iterrows()):
                if yy not in ("2015", "2025"):
                    rows.append(row(T, f"eia861_reliability:{s_}", "ieee_saidi_with_med_weighted", f"{yy}-01-01T00:00:00Z", float(r_.m / r_.c / 60),
                                    f"{NAMES[s_]}: hours without power per customer, major events counted (IEEE, customer-weighted)", f"{s_} {yy}"))
            for y in [str(z) for z in range(2015, 2026)]:
                rows.append(row(T, "eia861_reliability:US", "ieee_saidi_with_med_weighted", f"{y}-01-01T00:00:00Z", float(gy.m[y] / gy.c[y] / 60), "The US: hours without power per customer, major events counted", f"US {y}"))
        else:
            for y in [str(z) for z in range(2015, 2026)]:
                rows.append(row(T, "eia861_reliability:US", "ieee_saidi_without_med_weighted", f"{y}-01-01T00:00:00Z", float(gy.m[y] / gy.c[y] / 60), "The US: hours without power per customer, major events left out", f"US {y}"))
    x = w[w.ieee_saidi_with_med.notna()].copy(); x["m"] = x.ieee_saidi_with_med * x.ieee_customers
    both = set(map(tuple, x[x.y == "2015"][["entity", "x_state"]].values)) & set(map(tuple, x[x.y == "2025"][["entity", "x_state"]].values))
    x = x[[(e_, s_) in both for e_, s_ in zip(x.entity, x.x_state)]]
    set_("q1326", f, "same_utilities", len(both))
    for y in ("2015", "2025"):
        xy = x[x.y == y]; set_("q1326", f, f"same_hours_{y}", float(xy.m.sum() / xy.ieee_customers.sum() / 60))
        gs_ = xy.groupby("x_state").agg(m=("m", "sum"), c=("ieee_customers", "sum")); set_("q1326", f, f"same_count8_{y}", int((gs_.m / gs_.c > 480).sum()))
    A["q1326"]["sentence"] = (f"In {f['count_2025']} states the average customer went without power for more than eight hours in 2025, major storms counted ({nm(f['list_2025'])}), "
                              f"against {f['count_2015']} in 2015 ({nm(f['list_2015'])}); but the count runs with the storms: {f['run_count8_2024']} states in 2024, when the "
                              f"average customer was out {f['run_with_2024']:.1f} hours, against {f['run_with_2025']:.1f} in 2025 and {f['run_with_2015']:.1f} in 2015. Leaving "
                              f"major event days out, the average stayed between {min(f[f'run_without_{y}'] for y in range(2015, 2026)):.1f} and "
                              f"{max(f[f'run_without_{y}'] for y in range(2015, 2026)):.1f} hours every year from 2015 to 2025. The longest of 2025 was "
                              f"{NAMES[f['longest_2025']]}'s, {f['longest_2025_hours']:.1f} hours.")

    # ---------------- q1327
    T = "doe_oe417_events"
    d = S(read(T, usecols=["event_date", "x_area_affected", "x_customers_affected"]), ["event_date", "x_area_affected"])
    d["y"] = d.event_date.str[:4]; d["c"] = num(d.x_customers_affected)
    allrows = d.y.value_counts()
    d = d[d.y.isin(["2016", "2025"]) & (d.c >= 50000)].copy()
    d["sts"] = d.x_area_affected.map(area_states)
    rows = [row(T, f"doe417:{r.event_date}:{i}", "customers_affected", f"{r.event_date}T00:00:00Z", r.c, f"An OE-417 event of 50,000 customers or more, in {' '.join(sorted(r.sts))}", f"{r.y}")
            for i, r in enumerate(d.sort_values(["event_date", "c"]).itertuples())]
    f = answer("q1327", QT["q1327"], "", [], rows, [T],
               "DOE's OE-417 electric emergency reports, which utilities and grid operators must file within hours of an event that cuts power to 50,000 customers or "
               "more for an hour, among other triggers. The customers are as the reporter first estimated them; several utilities can report one storm; an event "
               "is counted in every state its area names (counties are read for their state). Reports that give no count of customers are not counted.")
    for y in ("2016", "2025"):
        hit = set().union(*d[d.y == y].sts) if (d.y == y).any() else set()
        set_("q1327", f, f"count_{y}", len([s for s in hit if s in ST51])); set_("q1327", f, f"list_{y}", " ".join(sorted(s for s in hit if s in ST51)))
        set_("q1327", f, f"pr_{y}", "PR" in hit); set_("q1327", f, f"rows_{y}", int((d.y == y).sum()))
        set_("q1327", f, f"distinct_rows_{y}", int(len(d[d.y == y][["event_date", "x_area_affected", "c"]].drop_duplicates())))
    set_("q1327", f, "all_rows_2016", int(allrows.get("2016", 0))); set_("q1327", f, "all_rows_2025", int(allrows.get("2025", 0)))
    A["q1327"]["sentence"] = (f"Electric emergencies that cut power to 50,000 customers or more struck {f['count_2025']} states in 2025 (DC counted), against {f['count_2016']} in "
                              f"2016: {f['distinct_rows_2025']} such reports against {f['distinct_rows_2016']} (Puerto Rico had one in each year). Reports of every kind filed rose from "
                              f"{f['all_rows_2016']} to {f['all_rows_2025']}.")

    # ---------------- q1328
    T = "lbnl_tracking_the_sun"
    d = S(read(T, usecols=SER + ["geo", "x_segment"]), ["geo", "x_segment"]); d["y"] = d.ts_utc.str[:4]; d["v"] = num(d.value)
    d = d[(d.x_segment == "RES") & (d.variable == "price_median") & d.y.isin(["2014", "2024"]) & d.v.notna()]
    per = {(r.geo[3:], r.y): float(r.v) / 1000 for r in d.itertuples()}
    rows = [row(T, f"tts:{s.lower()}_res", "price_median", f"{y}-01-01T00:00:00Z", per[(s, y)], f"{NAMES[s]}: the median home solar system's installed price (USD a watt DC)", f"{s} {y}") for (s, y) in sorted(per)]
    f = answer("q1328", QT["q1328"], "", [], rows, [T],
               "LBNL's Tracking the Sun: the median installed price of home solar systems before any tax credit or rebate, dollars a watt of panels (DC) as paid, in "
               "the states whose agencies and utilities share prices with LBNL: 20 states in 2014, 11 in 2024. It is not every state, and the states change.")
    cnt("q1328", f, per, ["2014", "2024"], 4.0, high=False)
    for k, x in sorted(per.items()):
        set_("q1328", f, f"{k[0]}_{k[1]}", x)
    A["q1328"]["sentence"] = (f"Of the {f['held_2024']} states LBNL could price, a home solar system cost under $4 a watt to install in {f['count_2024']} in 2024 ({nm(f['list_2024'])}), "
                              f"against {f['count_2014']} of {f['held_2014']} in 2014. California's median was ${f['CA_2024']:.2f} a watt, against ${f['CA_2014']:.2f}, dollars "
                              f"as paid, before tax credits.")

    # ================= BQ2. Power and fuel, state by state
    # ---------------- q1329
    T = "eia_state_generation_monthly"
    parts = []
    for c in read(T, usecols=SER, chunks=True):
        c = c[c.ts_utc.str[:4].isin(["2019", "2026"]) & (c.ts_utc.str[5:7] <= "09")]
        a = c.entity.str.split(":"); c = c.assign(st=a.str[2], fu=a.str[3]); parts.append(c[c.st.isin(ST51 + ["US"]) & c.fu.isin(["ALL", "WND", "SUN"])])
    d = pd.concat(parts); d["v"] = num(d.value); d = d[d.v.notna()]; d["y"] = d.ts_utc.str[:4]
    g = d.groupby(["st", "fu", "y"]).v.agg(["sum", "size"])
    def gs(s, fu, y):
        return float(g["sum"].get((s, fu, y), 0.0))
    per = {(s, y): 100 * (gs(s, "WND", y) + gs(s, "SUN", y)) / gs(s, "ALL", y) for s in ST51 for y in ("2019", "2026") if g["size"].get((s, "ALL", y), 0) == 9}
    rows = [row(T, f"eia:generation:{s}:WND+SUN", "wind_solar_share_jan_sep", f"{y}-01-01T00:00:00Z", per[(s, y)], f"{NAMES[s]}: wind and utility-scale solar's share of net generation, January to September (%)", f"{s} {y}")
            for (s, y) in sorted(per)]
    f = answer("q1329", QT["q1329"], "", [], rows, [T],
               "EIA's net generation by state, January to September: wind plus utility-scale solar over all the state's generation (rooftop solar left out of both). "
               "A state's generation is what its plants made, not what its people used: a state that exports power, as Iowa and South Dakota do, has its share "
               "of its own plants' output.")
    cnt("q1329", f, per, ["2019", "2026"], 50.0, strict=True)
    for y in ("2019", "2026"):
        set_("q1329", f, f"us_share_{y}", 100 * (gs("US", "WND", y) + gs("US", "SUN", y)) / gs("US", "ALL", y))
        set_("q1329", f, f"count_25_{y}", sum(1 for k, x in per.items() if k[1] == y and x > 25))
        for s in sorted(k[0] for k, x in per.items() if k[1] == y and x > 50):
            set_("q1329", f, f"{s}_{y}", per[(s, y)])
    A["q1329"]["sentence"] = (f"Wind and solar made more than half the electricity from January to September 2026 in {f['count_2026']} states ({nm(f['list_2026'])}), against "
                              f"none in the same months of 2019; more than a quarter in {f['count_25_2026']}, against {f['count_25_2019']}. Across the country their share "
                              f"rose from {f['us_share_2019']:.1f}% to {f['us_share_2026']:.1f}%.")

    # ---------------- q1330
    T = "eia_power_co2_state_annual"
    d = read(T, usecols=SER); d["y"] = d.ts_utc.str[:4]; d["v"] = num(d.value); a = d.entity.str.split(":"); d["st"] = a.str[1]; d["fu"] = a.str[2]
    d = d[(d.fu == "ALL") & (d.variable == "co2") & d.y.isin(["2005", "2024"]) & d.v.notna()]
    per = {(r.st, r.y): float(r.v) for r in d.itertuples()}
    rows = [row(T, f"eia_power_co2:{s}:ALL", "co2", f"{y}-01-01T00:00:00Z", per[(s, y)] / 1e6, f"{NAMES.get(s, 'the US')}: CO2 from power plants (million tonnes)", f"{s} {y}") for (s, y) in sorted(per)]
    f = answer("q1330", QT["q1330"], "", [], rows, [T],
               "EIA's carbon dioxide from the electric power sector by state, all fuels, million metric tons. A state's figure is its plants' emissions, including power "
               "they send to other states; a state that buys more of its power from elsewhere lowers its own count without lowering what its homes cause.")
    st = sorted(s for s in ST51 if (s, "2005") in per and (s, "2024") in per); less = [s for s in st if per[(s, "2024")] < per[(s, "2005")]]
    set_("q1330", f, "held", len(st)); set_("q1330", f, "count_less", len(less)); set_("q1330", f, "list_more", " ".join(s for s in st if s not in less))
    half = [s for s in st if per[(s, "2024")] <= 0.5 * per[(s, "2005")]]
    set_("q1330", f, "count_half", len(half)); set_("q1330", f, "list_half", " ".join(half))
    set_("q1330", f, "us_2005_mt", per[("US", "2005")] / 1e6); set_("q1330", f, "us_2024_mt", per[("US", "2024")] / 1e6); set_("q1330", f, "us_change_pct", pc(per[("US", "2024")], per[("US", "2005")]))
    set_("q1330", f, "sum_states_change_pct", pc(sum(per[(s, "2024")] for s in st), sum(per[(s, "2005")] for s in st)))
    for s in st:
        if s not in less:
            set_("q1330", f, f"{s}_change_pct", pc(per[(s, "2024")], per[(s, "2005")]))
    A["q1330"]["sentence"] = (f"Power plants put out less carbon dioxide in 2024 than in 2005 in {f['count_less']} of the 50 states and DC; in {f['count_half']} they put out half "
                              f"or less. The {51 - f['count_less']} where they put out more were {nm(f['list_more'])}. Across the country power's CO2 fell "
                              f"{abs(f['us_change_pct']):.0f}%, from {f['us_2005_mt']:,.0f} to {f['us_2024_mt']:,.0f} million tonnes.")

    # ---------------- q1331
    T = "eia860_storage_generators"
    d = S(read(T, usecols=["capacity_mw", "x_state", "x_sheet", "x_eia_status", "x_technology", "x_operating_year", "x_retirement_year"]),
          ["x_state", "x_sheet", "x_eia_status", "x_technology"])
    d["mw"] = num(d.capacity_mw); d["oy"] = num(d.x_operating_year); d["ry"] = num(d.x_retirement_year); d = d[(d.x_technology == "Batteries") & d.mw.notna()]
    now = d[(d.x_sheet == "Operable") & (d.x_eia_status == "OP")].groupby("x_state").mw.sum()
    then = d[(d.oy <= 2020) & ((d.x_sheet == "Operable") | ((d.x_eia_status == "RE") & (d.ry > 2020)))].groupby("x_state").mw.sum()
    rows = [row(T, f"eia860_storage:{s}", "battery_mw_operating", "2026-10-01T00:00:00Z", float(now[s]), f"{NAMES[s]}: batteries operating, October 2026 (MW)", f"{s} 2026") for s in sorted(now.index) if s in ST51]
    rows += [row(T, f"eia860_storage:{s}", "battery_mw_end_2020", "2020-12-31T00:00:00Z", float(then[s]), f"{NAMES[s]}: batteries of the list operating at the end of 2020 (MW)", f"{s} 2020") for s in sorted(then.index) if s in ST51]
    f = answer("q1331", QT["q1331"], "", [], rows, [T],
               "EIA-860's batteries as listed in October 2026: nameplate MW of each battery operating. The end of 2020 is read from the same list: batteries that "
               "began operating by 2020 and are still listed as operable, or retired after 2020; a battery retired and dropped from EIA's list before then is not in "
               "it. Power (MW), not hours of storage; small home batteries are not in EIA-860.")
    for k, ser in (("2026", now), ("2020", then)):
        m = {s: float(ser[s]) for s in ser.index if s in ST51}
        hit = sorted(s for s in m if m[s] >= 1000)
        set_("q1331", f, f"count_{k}", len(hit)); set_("q1331", f, f"list_{k}", " ".join(hit)); set_("q1331", f, f"us_gw_{k}", sum(m.values()) / 1000)
        set_("q1331", f, f"states_any_{k}", sum(1 for s in m if m[s] > 0)); set_("q1331", f, f"count_100_{k}", sum(1 for s in m if m[s] >= 100))
        for s in hit:
            set_("q1331", f, f"{s}_mw_{k}", m[s])
    mm = sorted((float(now[s]) for s in now.index if s in ST51), reverse=True)
    set_("q1331", f, "top2_share_2026", 100 * sum(mm[:2]) / sum(mm))
    A["q1331"]["sentence"] = (f"{f['count_2026']} states had 1 GW or more of batteries in service in EIA's list of October 2026 ({nm(f['list_2026'])}), against none at the end of "
                              f"2020; {f['count_100_2026']} had 100 MW or more, against {f['count_100_2020']}. The country's batteries grew from {f['us_gw_2020']:.1f} GW to "
                              f"{f['us_gw_2026']:.1f} GW; California and Texas hold {f['top2_share_2026']:.0f}% of them.")

    # ---------------- q1332
    T = "uswtdb_wind_turbines"
    d = S(read(T, usecols=["state", "project_year"]), ["state"]); d["py"] = num(d.project_year)
    outside = int((~d.state.isin(ST51)).sum()); d = d[d.state.isin(ST51)]
    now = d.groupby("state").size(); then = d[(d.py >= 1) & (d.py <= 2010)].groupby("state").size()
    rows = [row(T, f"uswtdb:{s}", "turbines", "2026-10-21T00:00:00Z", float(now[s]), f"{NAMES[s]}: wind turbines standing, October 2026", f"{s} 2026") for s in sorted(now.index)]
    rows += [row(T, f"uswtdb:{s}", "turbines_project_year_to_2010", "2010-12-31T00:00:00Z", float(then[s]), f"{NAMES[s]}: of them, turbines of projects of 2010 or before", f"{s} 2010") for s in sorted(then.index)]
    f = answer("q1332", QT["q1332"], "", [], rows, [T],
               "The US Wind Turbine Database (USGS, LBNL and the American Clean Power Association), October 2026: turbines standing, onshore and offshore. "
               "The database drops a turbine when it is taken down, so the 2010 count is the turbines still standing from projects of 2010 or before, not all that "
               "stood in 2010; 840 turbines of unknown year are counted only now. Territories are left out.")
    for k, ser in (("2026", now), ("2010", then)):
        hit = sorted(s for s in ser.index if ser[s] >= 1000)
        set_("q1332", f, f"count_{k}", len(hit)); set_("q1332", f, f"list_{k}", " ".join(hit)); set_("q1332", f, f"turbines_{k}", int(ser.sum())); set_("q1332", f, f"states_any_{k}", len(ser))
        for s in hit:
            set_("q1332", f, f"{s}_{k}", int(ser[s]))
    set_("q1332", f, "unknown_year", int(((d.py < 1) | d.py.isna()).sum())); set_("q1332", f, "outside_states", outside)
    A["q1332"]["sentence"] = (f"{f['count_2026']} states have 1,000 wind turbines or more standing in the database of October 2026, against {f['count_2010']} counting only "
                              f"turbines of projects of 2010 or before ({nm(f['list_2010'])}). {f['turbines_2026']:,} turbines stand in {f['states_any_2026']} states (DC "
                              f"counted); Texas alone has {f['TX_2026']:,}.")

    # ---------------- q1333 and q1334
    def ytd_st(T, var, code):
        d = read(T, usecols=SER); d = d[(d.variable == var) & d.ts_utc.str[:4].isin(["2019", "2026"]) & (d.ts_utc.str[5:7] <= "07")].copy()
        d["v"] = num(d.value); d = d[d.v.notna()]; a = d.entity.str.split(":"); d["a"] = a.str[1]; d["c"] = a.str[2]; d = d[d.c.str.startswith(code)]
        st_ = d.a.str[0].eq("S") & d.a.str[1:].isin(ST51) & (d.c == code + d.a.str[1:])
        d["k"] = None; d.loc[st_, "k"] = d.a.str[1:]; d.loc[d.a == "NUS", "k"] = "US"; d.loc[d.a.str[0].eq("R"), "k"] = d.a
        d = d[d.k.notna()]; d["y"] = d.ts_utc.str[:4]
        g = d.groupby(["k", "y"]).v.agg(["sum", "size"])
        return {k: float(r["sum"]) for k, r in g.iterrows() if r["size"] == 7}

    def growth_(q, f, per, div, unit):
        st = sorted(s for s in ST51 if (s, "2019") in per and (s, "2026") in per); more = [s for s in st if per[(s, "2026")] > per[(s, "2019")]]
        set_(q, f, "held", len(st)); set_(q, f, "count_more", len(more)); set_(q, f, "list_more", " ".join(more)); set_(q, f, "list_less", " ".join(s for s in st if s not in more))
        for s in st:
            set_(q, f, f"{s}_change_pct", pc(per[(s, "2026")], per[(s, "2019")]))
        set_(q, f, f"us_2019_{unit}", per[("US", "2019")] / div); set_(q, f, f"us_2026_{unit}", per[("US", "2026")] / div); set_(q, f, "us_change_pct", pc(per[("US", "2026")], per[("US", "2019")]))
        gain = {s: per[(s, "2026")] - per[(s, "2019")] for s in st}
        set_(q, f, "most_added", first_max(gain)); set_(q, f, f"most_added_{unit}", gain[first_max(gain)] / div)
        for k in sorted({k[0] for k in per if k[0].startswith("R")}):
            if (k, "2019") in per and (k, "2026") in per:
                set_(q, f, f"{k}_change_pct", pc(per[(k, "2026")], per[(k, "2019")]))

    T = "eia_crude_production_state_monthly"
    per = ytd_st(T, "field_production", "MCRFP")
    rows = [row(T, f"eia_crude_production:{k}", "field_production_jan_jul", f"{y}-01-01T00:00:00Z", v / 1000, f"{NAMES.get(k, k if k != 'US' else 'the US')}: crude oil produced, January to July (million barrels)", f"{k} {y}")
            for (k, y), v in sorted(per.items())]
    f = answer("q1333", QT["q1333"], "", [], rows, [T],
               "EIA's crude oil field production by state, thousand barrels, January to July; federal offshore waters (the Gulf of America and the Pacific) are "
               "counted apart from any state. EIA revises its latest months, and its newest state figures are partly estimated.")
    growth_("q1333", f, per, 1000, "million_bbl")
    A["q1333"]["sentence"] = (f"Oil wells produced more crude from January to July 2026 than in the same months of 2019 in {f['count_more']} of the {f['held']} producing states "
                              f"({nm(f['list_more'])}); the country produced {f['us_change_pct']:.0f}% more ({f['us_2026_million_bbl']:,.0f} against "
                              f"{f['us_2019_million_bbl']:,.0f} million barrels), {f['most_added_million_bbl']:,.0f} million of the gain from {NAMES[f['most_added']]}.")
    T = "eia_gas_production_state_monthly"
    per = ytd_st(T, "marketed_production", "N9050")
    rows = [row(T, f"eia_gas_production:{k}", "marketed_production_jan_jul", f"{y}-01-01T00:00:00Z", v / 1e6, f"{NAMES.get(k, k if k != 'US' else 'the US')}: marketed natural gas, January to July (trillion cubic feet)", f"{k} {y}")
            for (k, y), v in sorted(per.items())]
    f = answer("q1334", QT["q1334"], "", [], rows, [T],
               "EIA's marketed natural gas production, million cubic feet, January to July. EIA's monthly table names 16 producing states; the rest are summed as "
               "'other states', and federal offshore waters apart, so the count is of the 16.")
    growth_("q1334", f, per, 1e6, "tcf")
    A["q1334"]["sentence"] = (f"Of the {f['held']} states EIA names monthly, wells produced more natural gas from January to July 2026 than in the same months of 2019 in "
                              f"{f['count_more']} ({nm(f['list_more'])}) and less in {f['held'] - f['count_more']}. The country produced {f['us_change_pct']:.0f}% more "
                              f"({f['us_2026_tcf']:.1f} against {f['us_2019_tcf']:.1f} trillion cubic feet).")

    # ---------------- q1335
    T = "eia_energy_efficiency_state_annual"
    d = read(T, usecols=["entity", "ts_utc"])
    f = answer("q1335", QT["q1335"],
               "Refused: EIA's efficiency programmes by state as the ERW holds them give the savings within the reporting year only to 2019; 2020 to 2024 hold the "
               "savings expected over the programmes' whole lives, which are not a year's savings and cannot be set against a year's sales.", [], [], [T], "", status="refused")
    set_("q1335", f, "reporting_year_last", d[d.entity.str.contains(":reporting_year:")].ts_utc.str[:4].max())
    set_("q1335", f, "life_cycle_last", d[d.entity.str.contains(":expected_life_cycle_of_programs:")].ts_utc.str[:4].max())

    # ---------------- q1336
    T = "afdc_station_counts_annual"
    d = read(T, usecols=SER); d["y"] = d.ts_utc.str[:4]; d["v"] = num(d.value); d["st"] = d.entity.str.split(":").str[1]
    d = d[(d.variable == "ev_locations") & d.y.isin(["2020", "2025"]) & d.v.notna()]
    per = {(r.st, r.y): float(r.v) for r in d.itertuples()}
    rows = [row(T, f"afdc_st:{s}", "ev_locations", f"{y}-01-01T00:00:00Z", v, f"{NAMES.get(s, 'the US')}: public charging locations for electric cars", f"{s} {y}") for (s, y), v in sorted(per.items())]
    f = answer("q1336", QT["q1336"], "", [], rows, [T],
               "The Department of Energy's Alternative Fuels Data Center: public charging locations (a site, however many plugs) by state at the year's end. "
               "Private and workplace chargers are not counted.")
    cnt("q1336", f, {k: v for k, v in per.items() if k[0] in ST51}, ["2020", "2025"], 1000.0)
    for y in ("2020", "2025"):
        sm = sum(v for k, v in per.items() if k[1] == y and k[0] in ST51)
        set_("q1336", f, f"us_{y}", per.get(("US", y), sm)); set_("q1336", f, f"sum_states_{y}", sm)
    set_("q1336", f, "count_500_2025", sum(1 for k, v in per.items() if k[1] == "2025" and k[0] in ST51 and v >= 500))
    A["q1336"]["sentence"] = (f"{f['count_2025']} states had 1,000 or more public charging locations for electric cars at the end of 2025, against {f['count_2020']} at the end "
                              f"of 2020; across the country they rose from {f['us_2020']:,.0f} to {f['us_2025']:,.0f}.")

    # ================= BQ3. The world at the year's end
    # ---------------- q1337
    T = "eia_world_electricity_annual"
    parts = []
    for c in read(T, usecols=SER + ["node", "x_area"], chunks=True):
        c = S(c, ["x_area"]); c = c[(c.x_area == "country") & (c.variable == "generation") & c.ts_utc.str[:4].isin(["2015", "2024"])]
        a = c.entity.str.split(":"); c = c.assign(iso=a.str[1], code=a.str[2]); parts.append(c[c.code.isin(["30", "116"])])
    d = pd.concat(parts); d["v"] = num(d.value); d = d[d.v.notna()]; d["y"] = d.ts_utc.str[:4]
    gg = {(r.iso, r.code, r.y): float(r.v) for r in d.itertuples()}; cn = {r.iso: str(r.node).split(", ")[0] for r in d.itertuples()}
    rows = [row(T, f"eia_intl:{i}:{c}", "generation", f"{y}-01-01T00:00:00Z", v / 1e6, f"{cn[i]}: {'solar' if c == '116' else 'coal'} generation (TWh)", f"{i} {y}")
            for (i, c, y), v in sorted(gg.items())]
    f = answer("q1337", QT["q1337"], "", [], rows, [T],
               "EIA's international electricity: net generation from solar and from coal by country, TWh, 2015 and 2024. Counted among the countries that made any "
               "power from coal; most countries burn none, and many small ones with no coal have some solar, shown apart. EIA's latest year is partly estimated.")
    for y in ("2015", "2024"):
        both = sorted({k[0] for k in gg if k[2] == y and (k[0], "30", y) in gg and (k[0], "116", y) in gg})
        coal = [c for c in both if gg[(c, "30", y)] > 0]; hit = [c for c in coal if gg[(c, "116", y)] > gg[(c, "30", y)]]
        set_("q1337", f, f"held_{y}", len(both)); set_("q1337", f, f"coal_countries_{y}", len(coal)); set_("q1337", f, f"count_{y}", len(hit)); set_("q1337", f, f"list_{y}", " ".join(hit))
        set_("q1337", f, f"no_coal_some_sun_{y}", sum(1 for c in both if gg[(c, "30", y)] == 0 and gg[(c, "116", y)] > 0))
        set_("q1337", f, f"world_solar_twh_{y}", sum(gg[(c, "116", y)] for c in both) / 1e6); set_("q1337", f, f"world_coal_twh_{y}", sum(gg[(c, "30", y)] for c in both) / 1e6)
    for c in f["list_2024"].split():
        set_("q1337", f, f"{c}_solar_twh_2024", gg[(c, "116", "2024")] / 1e6); set_("q1337", f, f"{c}_coal_twh_2024", gg[(c, "30", "2024")] / 1e6)
    A["q1337"]["sentence"] = (f"Of the {f['coal_countries_2024']} countries that made power from coal in 2024, the sun made more than coal in {f['count_2024']}, against "
                              f"{f['count_2015']} of {f['coal_countries_2015']} in 2015; among them Brazil, Spain, France, Italy, the Netherlands and the United Kingdom. Worldwide "
                              f"solar made {f['world_solar_twh_2024']:,.0f} TWh against coal's {f['world_coal_twh_2024']:,.0f} ({f['world_solar_twh_2015']:,.0f} against "
                              f"{f['world_coal_twh_2015']:,.0f} in 2015).")

    # ---------------- q1338
    T = "wb_electricity_access_annual"
    d = S(read(T, usecols=SER + ["node", "x_region"]), ["x_region", "node"]); d["y"] = d.ts_utc.str[:4]; d["v"] = num(d.value); d["c"] = d.entity.str.split(":").str[1]
    d = d[d.y.isin(["2000", "2024"]) & d.v.notna()]
    per = {(r.c, r.y): float(r.v) for r in d.itertuples()}; reg = dict(zip(d.c, d.x_region)); cn = dict(zip(d.c, d.node))
    rows = [row(T, f"wb:{c}", "access_to_electricity", f"{y}-01-01T00:00:00Z", v, f"{cn[c]}: share of people with electricity (%)", f"{c} {y}") for (c, y), v in sorted(per.items())]
    f = answer("q1338", QT["q1338"], "", [], rows, [T],
               "The World Bank's share of people with access to electricity (indicator EG.ELC.ACCS.ZS), from household surveys and models where no survey was "
               "taken; 215 economies in 2024, 211 in 2000.")
    cnt("q1338", f, per, ["2000", "2024"], 50.0, high=False)
    for y in ("2000", "2024"):
        set_("q1338", f, f"africa_{y}", sum(1 for c in f[f"list_{y}"].split() if reg[c] == "Sub-Saharan Africa"))
    both = sorted(c for (c, y) in per if y == "2000" and (c, "2024") in per)
    set_("q1338", f, "held_both", len(both)); set_("q1338", f, "left_list", " ".join(c for c in both if per[(c, "2000")] < 50 <= per[(c, "2024")]))
    lo = {c: v for (c, y), v in per.items() if y == "2024"}
    set_("q1338", f, "lowest_2024", first_min(lo)); set_("q1338", f, "lowest_2024_pct", min(lo.values()))
    set_("q1338", f, "under50_2024_no_2000", " ".join(c for c in f["list_2024"].split() if (c, "2000") not in per))
    set_("q1338", f, "count_100_2024", sum(1 for (c, y), v in per.items() if y == "2024" and v >= 100))
    A["q1338"]["sentence"] = (f"In {f['count_2024']} countries fewer than half the people had electricity in 2024, {f['africa_2024']} of them in Africa south of the Sahara, "
                              f"against {f['count_2000']} in 2000; {len(f['left_list'].split())} countries crossed the line, among them Bangladesh, Ethiopia, Kenya and "
                              f"Nigeria. The lowest share was {cn[f['lowest_2024']]}'s, {f['lowest_2024_pct']:.0f}%; it and two others of the 15 (Guinea-Bissau and "
                              f"Liberia) have no figure for 2000.")

    # ---------------- q1339
    T = "eurostat_nonhousehold_bands_annual"
    d = read(T, usecols=["variable"])
    f = answer("q1339", QT["q1339"],
               "Refused: Eurostat's non-household electricity bands as the ERW holds them are each band's share of businesses' consumption; no price is in the "
               "table, so no country's price can be set against 20 euro cents.", [], [], [T], "", status="refused")
    set_("q1339", f, "variables", " ".join(sorted(set(d.variable))))

    # ---------------- q1340
    T = "eurostat_ev_recharging_annual"
    d = S(read(T, usecols=SER + ["geo"]), ["geo"]); d["y"] = d.ts_utc.str[:4]; d["v"] = num(d.value)
    d = d[(d.variable == "recharging_points") & d.geo.isin(EU27) & d.v.notna()]
    per = {(r.geo, r.y): float(r.v) for r in d.itertuples()}
    rows = [row(T, f"eurostat_ev_recharging:{c}", "recharging_points", f"{y}-01-01T00:00:00Z", v, f"{c}: public recharging points", f"{c} {y}") for (c, y), v in sorted(per.items())]
    f = answer("q1340", QT["q1340"], "", [], rows, [T],
               "Eurostat's public recharging points by country at the year's end (a point charges one car at a time). Countries report late or not at all: 11 of "
               "the 27 gave 2020 and 24 gave 2025, so each year counts the countries held, and each country's latest year is shown beside.")
    cnt("q1340", f, per, ["2020", "2025"], 10000.0)
    for y in ("2020", "2025"):
        set_("q1340", f, f"missing_{y}", " ".join(c for c in EU27 if (c, y) not in per)); set_("q1340", f, f"sum_{y}", sum(v for k, v in per.items() if k[1] == y))
    last = {}
    for (c, y), v in per.items():
        if c not in last or y > last[c][0]:
            last[c] = (y, v)
    set_("q1340", f, "count_latest_held", sum(1 for c in last if last[c][1] >= 10000)); set_("q1340", f, "list_latest_held", " ".join(sorted(c for c in last if last[c][1] >= 10000)))
    for c in sorted(last):
        set_("q1340", f, f"{c}_latest_year", last[c][0]); set_("q1340", f, f"{c}_latest", last[c][1])
    set_("q1340", f, "held_countries", len(last))
    A["q1340"]["sentence"] = (f"Of the {f['held_2025']} EU countries that reported 2025, {f['count_2025']} had 10,000 or more public charging points for electric cars, against "
                              f"{f['count_2020']} of the {f['held_2020']} that reported 2020 (Germany and the Netherlands). Counting each country's latest year, "
                              f"{f['count_latest_held']} of {f['held_countries']} are over the line, Germany's {f['DE_latest']:,.0f} of 2024 among them; the Netherlands has the "
                              f"most, {f['NL_latest']:,.0f}.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bq.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBQ.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
