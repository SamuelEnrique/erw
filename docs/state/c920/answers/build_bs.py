"""Chain 920, Part BS, route 1: answer the twenty questions of questions_bs.md (q1361 to q1380) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1361.csv to q1380.csv,
their .py and .do files, and answersBS.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bs.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1361, 1381)]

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
    for l_ in open("C:/Users/Shared/Documents/erw-w3/docs/state/c920/questions_bs.md", encoding="utf-8"):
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


    REG930 = ["CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX", "US48"]
    ST48 = [s for s in ST51 if s not in ("AK", "HI", "DC")]
    BA = {"AEC": "PowerSouth Energy Cooperative", "AECI": "Associated Electric Cooperative", "AVA": "Avista", "AZPS": "Arizona Public Service",
          "BANC": "the Balancing Authority of Northern California", "BPAT": "the Bonneville Power Administration", "CHPD": "Chelan County PUD",
          "CISO": "the California ISO", "CPLE": "Duke Energy Progress East", "CPLW": "Duke Energy Progress West", "DOPD": "Douglas County PUD",
          "DUK": "Duke Energy Carolinas", "EPE": "El Paso Electric", "ERCO": "ERCOT", "FMPP": "the Florida Municipal Power Pool", "FPC": "Duke Energy Florida",
          "FPL": "Florida Power and Light", "GCPD": "Grant County PUD", "GVL": "Gainesville Regional Utilities", "IID": "the Imperial Irrigation District",
          "IPCO": "Idaho Power", "ISNE": "ISO New England", "JEA": "JEA", "LDWP": "the Los Angeles Department of Water and Power", "LGEE": "LG&E and KU",
          "MISO": "MISO", "NEVP": "NV Energy (Nevada Power)", "NWMT": "NorthWestern Energy (Montana)", "NYIS": "the New York ISO", "PACE": "PacifiCorp East",
          "PACW": "PacifiCorp West", "PGE": "Portland General Electric", "PJM": "PJM", "PNM": "Public Service Company of New Mexico",
          "PSCO": "Public Service Company of Colorado", "PSEI": "Puget Sound Energy", "SC": "Santee Cooper", "SCEG": "Dominion Energy South Carolina",
          "SCL": "Seattle City Light", "SEC": "Seminole Electric Cooperative", "SOCO": "Southern Company", "SPA": "the Southwestern Power Administration",
          "SRP": "the Salt River Project", "SWPP": "the Southwest Power Pool", "TAL": "the City of Tallahassee", "TEC": "Tampa Electric",
          "TEPC": "Tucson Electric Power", "TIDC": "the Turlock Irrigation District", "TPWR": "Tacoma Power", "TVA": "the Tennessee Valley Authority",
          "WACM": "WAPA's Rocky Mountain region", "WALC": "WAPA's Desert Southwest region", "WAUW": "WAPA's Upper Great Plains West region",
          "HST": "the City of Homestead", "NSB": "New Smyrna Beach"}
    PADD = {"R10": "the East Coast", "R1X": "New England", "R1Y": "the Central Atlantic", "R1Z": "the Lower Atlantic", "R20": "the Midwest",
            "R30": "the Gulf Coast", "R40": "the Rocky Mountains", "R50": "the West Coast", "R5XCA": "the West Coast without California"}
    EU = ["AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE",
          "SI", "SK"]
    EUN = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "EE": "Estonia", "EL": "Greece",
           "ES": "Spain", "FI": "Finland", "FR": "France", "HR": "Croatia", "HU": "Hungary", "IE": "Ireland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg",
           "LV": "Latvia", "MT": "Malta", "NL": "the Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia"}

    def bn(lst):
        xs = [BA.get(b, b) for b in lst]
        return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

    def lst_(xs):
        xs = list(xs)
        return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

    def day_(x):
        return f"{int(x[8:10])} {MONTH[int(x[5:7]) - 1]} {x[:4]}"

    def mdays(ym):
        return [x.strftime("%Y-%m-%d") for x in pd.date_range(f"{ym}-01", periods=calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1])]

    # ================= BS1. What homes pay, against a year before
    T = "eia_retail_electricity_prices"
    d = read(T, usecols=SER); d = d[d.entity.str.endswith(":RES") & (d.variable == "retail_price")].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    d["s"] = d.entity.str.split(":").str[2]; d["ym"] = d.ts_utc.str[:7]
    RP = {(s, ym): v for s, ym, v in zip(d.s, d.ym, d.v)}

    # ---------------- q1361
    st = [s for s in ST51 if (s, "2026-09") in RP and (s, "2025-09") in RP]
    ch = {s: pc(RP[(s, "2026-09")], RP[(s, "2025-09")]) for s in st}
    rows = [row(T, f"eia:retail_price:{s}:RES", "retail_price", f"{y}-09-01T00:00:00Z", RP[(s, f"{y}-09")], f"{NAMES.get(s, 'the US')}: price to homes, September {y} (USD/MWh)", f"{s} {y}")
            for s in st + ["US"] for y in ("2025", "2026")]
    f = answer("q1361", QT["q1361"], "", [], rows, [T],
               "EIA's average price of electricity to homes (residential revenue over residential sales, every charge on the bill), September of each year, "
               "dollars as paid; September 2026 is preliminary. A single month moves with the weather and with when a utility's new rates begin.")
    hit = sorted(s for s in st if ch[s] >= 10); fell = sorted(s for s in st if ch[s] < 0)
    set_("q1361", f, "held", len(st)); set_("q1361", f, "count", len(hit)); set_("q1361", f, "list", " ".join(hit))
    set_("q1361", f, "count_fell", len(fell)); set_("q1361", f, "list_fell", " ".join(fell))
    set_("q1361", f, "us_2026", RP[("US", "2026-09")]); set_("q1361", f, "us_2025", RP[("US", "2025-09")]); set_("q1361", f, "us_pct", pc(RP[("US", "2026-09")], RP[("US", "2025-09")]))
    for s in order(ch)[:5]:
        set_("q1361", f, f"{s}_pct", ch[s])
    set_("q1361", f, "lowest", first_min(ch)); set_("q1361", f, "lowest_pct", ch[first_min(ch)])
    for y in range(2019, 2027):
        if all((s, f"{y}-09") in RP and (s, f"{y - 1}-09") in RP for s in ST51):
            set_("q1361", f, f"run_count_{y}", sum(1 for s in ST51 if pc(RP[(s, f"{y}-09")], RP[(s, f"{y - 1}-09")]) >= 10))
    for y in (2025, 2026):
        for m in range(1, 13):
            k, k0 = f"{y}-{m:02d}", f"{y - 1}-{m:02d}"
            if ("US", k) in RP and ("US", k0) in RP:
                set_("q1361", f, f"us_yoy_{k}", pc(RP[("US", k)], RP[("US", k0)]))
                CSVROWS["q1361"].append(row(T, "eia:retail_price:US:RES", "retail_price", f"{k}-01T00:00:00Z", RP[("US", k)], f"the US: price to homes, {MONTH[m - 1]} {y} (USD/MWh)", f"US {k}"))
                if y == 2025:
                    CSVROWS["q1361"].append(row(T, "eia:retail_price:US:RES", "retail_price", f"{k0}-01T00:00:00Z", RP[("US", k0)], f"the US: price to homes, {MONTH[m - 1]} {y - 1} (USD/MWh)", f"US {k0}"))
            if y == 2026 and m <= 9:
                set_("q1361", f, f"count10_{k}", sum(1 for s in ST51 if (s, k) in RP and (s, k0) in RP and pc(RP[(s, k)], RP[(s, k0)]) >= 10))
    T2 = "eia_retail_sales_monthly"
    sl = read(T2, usecols=SER); sl = sl[sl.entity.str.match(r"^eia:retail_sales:[A-Z]{2}:RES$")].copy(); sl["v"] = num(sl.value); sl = sl[sl.v.notna()]
    sl["s"] = sl.entity.str.split(":").str[2]; sl["ym"] = sl.ts_utc.str[:7]
    m_ = sl.merge(d[["s", "ym", "v"]].rename(columns={"v": "price"}), on=["s", "ym"])
    m_["y"] = (m_.ym.str[:4].astype(int) + (m_.ym.str[5:7].astype(int) >= 10)).astype(str)
    m_["rev"] = m_.price * m_.v
    g = m_.groupby(["s", "y"]).agg(rev=("rev", "sum"), mwh=("v", "sum"), n=("v", "size"))
    tw = {k: float(r_.rev / r_.mwh) for k, r_ in g.iterrows() if r_.n == 12}
    for y in ("2025", "2026"):
        y0 = str(int(y) - 1)
        st = [s for s in ST51 if (s, y) in tw and (s, y0) in tw]
        c = {s: pc(tw[(s, y)], tw[(s, y0)]) for s in st}
        set_("q1361", f, f"twelve_held_{y}", len(st)); set_("q1361", f, f"twelve_count10_{y}", sum(1 for s in st if c[s] >= 10))
        set_("q1361", f, f"twelve_list10_{y}", " ".join(sorted(s for s in st if c[s] >= 10))); set_("q1361", f, f"twelve_fell_{y}", " ".join(sorted(s for s in st if c[s] < 0)))
        set_("q1361", f, f"twelve_us_{y}", pc(tw[("US", y)], tw[("US", y0)]))
        if y == "2026":
            set_("q1361", f, "twelve_missing_2026", " ".join(s for s in ST51 if s not in st))
            for s in st:
                set_("q1361", f, f"twelve_{s}", c[s])
            CSVROWS["q1361"] += [row(T, f"eia:retail_price:{s}:RES", "retail_price_twelve_months", f"{yy}-09-01T00:00:00Z", tw[(s, yy)],
                                     f"{NAMES.get(s, 'the US')}: price to homes, October {int(yy) - 1} to September {yy}, weighted by sales (USD/MWh)", f"{s} twelve {yy}")
                                 for s in st + ["US"] for yy in ("2025", "2026")]
    if T2 not in A["q1361"]["tables"]:
        A["q1361"]["tables"].append(T2)
    A["q1361"]["sentence"] = (f"Homes paid a tenth or more for a kilowatt-hour in September 2026 than in September 2025 in {f['count']} of the {f['held']} states and DC "
                              f"({nm(f['list'])}, Hawaii the most, +{f['HI_pct']:.1f}%), and less in {f['count_fell']} ({nm(f['list_fell'])}); the country paid "
                              f"{f['us_2026'] / 10:.2f} cents against {f['us_2025'] / 10:.2f} (+{f['us_pct']:.1f}%). In September 2022 the count had been "
                              f"{f['run_count_2022']}.")

    # ---------------- q1362
    T = "eia_gas_prices_state_monthly"
    d = read(T, usecols=SER); d = d[(d.variable == "price_residential") & d.entity.str.contains(":PRS:")].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    d["code"] = d.entity.str.split(":").str[2]; d["y"] = d.ts_utc.str[:4]; d["m"] = d.ts_utc.str[5:7]
    d = d[d.y.isin(["2022", "2025", "2026"]) & (d.m <= "07")]
    g = d.groupby(["code", "y"]).v.agg(["mean", "size"])
    per = {("US" if c == "NUS" else c[1:], y): float(r["mean"]) for (c, y), r in g.iterrows() if r["size"] == 7}
    st = [s for s in ST51 if (s, "2026") in per and (s, "2022") in per]
    rows = [row(T, f"eia_gas_price:PRS:{'NUS' if s == 'US' else 'S' + s}", "price_residential_jan_jul_mean", f"{y}-01-01T00:00:00Z", per[(s, y)],
                f"{NAMES.get(s, 'the US')}: natural gas to homes, mean of January to July {y} (USD/Mcf)", f"{s} {y}") for s in st + ["US"] for y in ("2022", "2025", "2026")]
    f = answer("q1362", QT["q1362"], "", [], rows, [T],
               "EIA's price of natural gas delivered to homes by state, dollars a thousand cubic feet, as paid; the plain mean of the seven months January to "
               "July, because the table holds no volumes to weight them (EIA's own yearly price is weighted, and winter months weigh most). States with every "
               "month of both years; a month EIA withholds has no row.")
    hit = sorted(s for s in st if per[(s, "2026")] > per[(s, "2022")])
    set_("q1362", f, "held", len(st)); set_("q1362", f, "count", len(hit)); set_("q1362", f, "list", " ".join(hit))
    set_("q1362", f, "missing", " ".join(s for s in ST51 if s not in st))
    for y in ("2022", "2025", "2026"):
        set_("q1362", f, f"us_{y}", per[("US", y)])
    st25 = [s for s in ST51 if (s, "2026") in per and (s, "2025") in per]
    set_("q1362", f, "held_2025", len(st25)); set_("q1362", f, "count_above_2025", sum(1 for s in st25 if per[(s, "2026")] > per[(s, "2025")]))
    ch = {s: pc(per[(s, "2026")], per[(s, "2022")]) for s in st}
    set_("q1362", f, "most", first_max(ch)); set_("q1362", f, "most_pct", ch[first_max(ch)]); set_("q1362", f, "least", first_min(ch)); set_("q1362", f, "least_pct", ch[first_min(ch)])
    A["q1362"]["sentence"] = (f"Homes paid more for natural gas from January to July 2026 than in the same months of 2022 in {f['count']} of the {f['held']} states held "
                              f"in both years, by the plain mean of the months; the country {f['us_2026']:.2f} dollars a thousand cubic feet against {f['us_2022']:.2f} "
                              f"in 2022 and {f['us_2025']:.2f} in 2025. {NAMES[f['most']]} rose the most (+{f['most_pct']:.0f}%), {NAMES[f['least']]} fell the most "
                              f"({f['least_pct']:.0f}%).")

    # ---------------- q1363
    T = "eia_retail_electricity_prices"
    st = [s for s in ST51 if (s, "2026-09") in RP and (s, "2023-09") in RP]
    hit = sorted(s for s in st if RP[(s, "2026-09")] < RP[(s, "2023-09")])
    rows = [row(T, f"eia:retail_price:{s}:RES", "retail_price", f"{y}-09-01T00:00:00Z", RP[(s, f"{y}-09")], f"{NAMES.get(s, 'the US')}: price to homes, September {y} (USD/MWh)", f"{s} {y}")
            for s in st + ["US"] for y in ("2023", "2026")]
    f = answer("q1363", QT["q1363"], "", [], rows, [T],
               "EIA's average price of electricity to homes, September 2026 against September 2023, dollars as paid, not adjusted for inflation; September 2026 "
               "is preliminary.")
    set_("q1363", f, "held", len(st)); set_("q1363", f, "count", len(hit)); set_("q1363", f, "list", " ".join(hit))
    for s in hit:
        set_("q1363", f, f"{s}_2023", RP[(s, "2023-09")]); set_("q1363", f, f"{s}_2026", RP[(s, "2026-09")])
    set_("q1363", f, "us_2023", RP[("US", "2023-09")]); set_("q1363", f, "us_2026", RP[("US", "2026-09")])
    set_("q1363", f, "count_up_10", sum(1 for s in st if pc(RP[(s, "2026-09")], RP[(s, "2023-09")]) >= 10))
    A["q1363"]["sentence"] = (f"Homes paid less for a kilowatt-hour in September 2026 than in September 2023 in {f['count']} of the {f['held']} states and DC: "
                              + "; ".join(f"{NAMES[s]} {f[s + '_2026'] / 10:.2f} cents against {f[s + '_2023'] / 10:.2f}" for s in hit)
                              + f". In {f['count_up_10']} they paid a tenth or more; the country {f['us_2026'] / 10:.2f} cents against {f['us_2023'] / 10:.2f}.")

    # ---------------- q1364
    T = "eia_regional_retail_fuel_prices"
    d = read(T, usecols=SER + ["node"]); d = d[d.entity.str.startswith("eia:EMM_EPMR_PTE_")].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    d["k"] = d.entity.str.split("_").str[3]; d["day"] = d.ts_utc.str[:10]
    FU = {(k, x): v for k, x, v in zip(d.k, d.day, d.v)}; FN = dict(zip(d.k, d.node))
    a_, b_ = "2026-12-07", "2025-12-08"
    held = [k for k in PADD if (k, a_) in FU and (k, b_) in FU]
    hit = [k for k in held if FU[(k, a_)] < FU[(k, b_)]]
    rows = [row(T, f"eia:EMM_EPMR_PTE_{k}_DPG", "retail_price", f"{x}T00:00:00Z", FU[(k, x)], f"{PADD.get(k, 'the US')}: regular gasoline, the week of {day_(x)} (USD/gal)", f"{k} {x[:4]}")
            for k in held + ["NUS"] for x in (b_, a_)]
    f = answer("q1364", QT["q1364"], "", [], rows, [T],
               "EIA's weekly retail price of regular gasoline, all formulations, in its regional series (the Petroleum Administration for Defense Districts: the "
               "East Coast and its three parts, the Midwest, the Gulf Coast, the Rocky Mountains, the West Coast, and the West Coast without California), the "
               "survey Monday of 7 December 2026 against 8 December 2025, dollars a gallon as paid, taxes included.")
    set_("q1364", f, "held", len(held)); set_("q1364", f, "count", len(hit)); set_("q1364", f, "list", " ".join(hit))
    for k in held:
        set_("q1364", f, f"{k}_2026", FU[(k, a_)]); set_("q1364", f, f"{k}_2025", FU[(k, b_)])
    set_("q1364", f, "us_2026", FU[("NUS", a_)]); set_("q1364", f, "us_2025", FU[("NUS", b_)])
    other = sorted({k for (k, x) in FU if k not in PADD and k != "NUS" and (k, a_) in FU and (k, b_) in FU})
    set_("q1364", f, "areas_other", len(other)); set_("q1364", f, "areas_other_cheaper", sum(1 for k in other if FU[(k, a_)] < FU[(k, b_)]))
    set_("q1364", f, "newest_week", max(x for (k, x) in FU if k == "NUS"))
    A["q1364"]["sentence"] = (f"In none of EIA's {f['held']} regions was a gallon of regular gasoline cheaper in the week of 7 December 2026 than a year before: the "
                              f"country paid {f['us_2026']:.2f} dollars against {f['us_2025']:.2f} (+{pc(f['us_2026'], f['us_2025']):.0f}%), from "
                              f"{f['R30_2026']:.2f} on the Gulf Coast to {f['R50_2026']:.2f} on the West Coast; none of the {f['areas_other']} states and cities EIA "
                              f"also prices was cheaper either.")

    # ---------------- q1365
    rows = []; f = None
    for y, last in (("2026", "2026-12-07"), ("2025", "2025-12-08"), ("2024", "2024-12-09")):
        w = {x: FU[(k, x)] for (k, x) in FU if k == "NUS" and x[:4] == y and x <= last}
        rows += [row(T, "eia:EMM_EPMR_PTE_NUS_DPG", "retail_price", f"{x}T00:00:00Z", v, f"the US: regular gasoline, the week of {day_(x)} (USD/gal)", f"US {x}") for x, v in sorted(w.items())]
    f = answer("q1365", QT["q1365"], "", [], rows, [T],
               "EIA's weekly US price of regular gasoline, all formulations, dollars a gallon as paid, taxes included; the survey Mondays of 2026 to 7 December, "
               "of 2025 to 8 December and of 2024 to 9 December.")
    for y, last in (("2026", "2026-12-07"), ("2025", "2025-12-08"), ("2024", "2024-12-09")):
        w = {x: FU[(k, x)] for (k, x) in FU if k == "NUS" and x[:4] == y and x <= last}
        set_("q1365", f, f"weeks_{y}", len(w)); set_("q1365", f, f"count_{y}", sum(1 for v in w.values() if v < 3))
        set_("q1365", f, f"mean_{y}", sum(w.values()) / len(w)); set_("q1365", f, f"low_{y}", min(w.values())); set_("q1365", f, f"low_week_{y}", first_min(w))
        set_("q1365", f, f"high_{y}", max(w.values())); set_("q1365", f, f"high_week_{y}", first_max(w))
        set_("q1365", f, f"under3_weeks_{y}", " ".join(sorted(x for x, v in w.items() if v < 3)))
    assert all(x[5:7] in ("01", "02") for x in f["under3_weeks_2026"].split())
    A["q1365"]["sentence"] = (f"A gallon of regular gasoline cost Americans less than $3 in {f['count_2026']} of the {f['weeks_2026']} weeks of 2026 to 7 December, all "
                              f"of them in January and February (the lowest {f['low_2026']:.2f}, {day_(f['low_week_2026'])}), against {f['count_2025']} weeks of 2025; but "
                              f"the average week cost {f['mean_2026']:.2f} dollars against {f['mean_2025']:.2f}, with a high of {f['high_2026']:.2f} in the week of "
                              f"{day_(f['high_week_2026'])}.")

    # ================= BS2. The holidays and the winter on the grid
    T = "eia930_daily_demand"
    d = read(T, usecols=SER); d = d[d.variable == "demand_mwh"].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    d["b"] = d.entity.str[7:]; d["day"] = d.ts_utc.str[:10]
    DD = {(b, x): v for b, x, v in zip(d.b, d.day, d.v)}
    bas = sorted(set(d.b) - set(REG930))

    # ---------------- q1366
    rows = []
    res = {}
    for y in range(2019, 2026):
        ds = mdays(f"{y}-12")
        held = [b for b in bas if all((b, x) in DD for x in ds)]
        hit = [b for b in held if first_min({x: DD[(b, x)] for x in ds}) == f"{y}-12-25"]
        u = {x: DD[("US48", x)] for x in ds}
        res[y] = (held, hit, first_min(u), pc(u[f"{y}-12-25"], sum(u.values()) / len(u)))
        rows += [row(T, "eia930:US48", "demand_mwh", f"{x}T00:00:00Z", v, f"the lower 48: demand on {day_(x)} (MWh)", f"US48 {x}") for x, v in u.items()]
    f = answer("q1366", QT["q1366"], "", [], rows, [T],
               "EIA-930's daily demand of each balancing authority, MWh over the day; operators holding every day of December that year; EIA's regions and the lower "
               "48 are sums and are left out of the count, and the lower 48 is given beside. A day's total is the sum of the operator's hours, as EIA reports them.")
    for y, (held, hit, low, xp) in res.items():
        set_("q1366", f, f"held_{y}", len(held)); set_("q1366", f, f"count_{y}", len(hit)); set_("q1366", f, f"list_{y}", " ".join(hit))
        set_("q1366", f, f"us48_low_{y}", low); set_("q1366", f, f"us48_xmas_pct_{y}", xp)
    xm = [y for y in res if res[y][2] == f"{y}-12-25"]
    A["q1366"]["sentence"] = (f"Christmas Day was the lower 48's least-used day of December in {len(xm)} of the 7 years from 2019 to 2025 ({lst_(str(y) for y in xm)}); "
                              f"in 2025 the grid used {abs(f['us48_xmas_pct_2025']):.0f}% less than on an average December day. Operator by operator it was the "
                              f"quietest day of December at {f['count_2019']} of {f['held_2019']} in 2019, {f['count_2020']} in 2020, {f['count_2021']} in 2021, "
                              f"{f['count_2022']} in 2022 (on Christmas Day 2022 the lower 48 used {f['us48_xmas_pct_2022']:.0f}% more than on its average December "
                              f"day), {f['count_2023']} in 2023, {f['count_2024']} in 2024 and {f['count_2025']} of {f['held_2025']} in 2025.")

    # ---------------- q1367
    rows = []; res = {}
    for y, tg in (("2026", "2026-11-26"), ("2025", "2025-11-27")):
        ds = [x for x in mdays(f"{y}-11") if ("US48", x) in DD]
        held = [b for b in bas if all((b, x) in DD for x in ds)]
        hit = [b for b in held if first_min({x: DD[(b, x)] for x in ds}) == tg]
        u = {x: DD[("US48", x)] for x in ds}
        res[y] = (ds, held, hit, first_min(u), pc(u[tg], sum(u.values()) / len(u)))
        rows += [row(T, "eia930:US48", "demand_mwh", f"{x}T00:00:00Z", v, f"the lower 48: demand on {day_(x)} (MWh)", f"US48 {x}") for x, v in u.items()]
    f = answer("q1367", QT["q1367"], "", [], rows, [T],
               "EIA-930's daily demand of each balancing authority, MWh over the day; November's days the lower 48 holds (5 and 6 November 2026 are missing for "
               "every operator); operators holding every one of those days. Thanksgiving Day: 26 November 2026, 27 November 2025.")
    for y, (ds, held, hit, low, xp) in res.items():
        set_("q1367", f, f"days_{y}", len(ds)); set_("q1367", f, f"held_{y}", len(held)); set_("q1367", f, f"count_{y}", len(hit)); set_("q1367", f, f"list_{y}", " ".join(hit))
        set_("q1367", f, f"us48_low_{y}", low); set_("q1367", f, f"us48_tg_pct_{y}", xp)
    A["q1367"]["sentence"] = (f"Thanksgiving Day 2026 was the least-used day of November at {f['count_2026']} of the {f['held_2026']} grid operators held, against "
                              f"{f['count_2025']} of {f['held_2025']} in 2025 ({bn(f['list_2025'].split())}). The lower 48 used {f['us48_tg_pct_2026']:.1f}% more "
                              f"than its November average on Thanksgiving 2026, and {abs(f['us48_tg_pct_2025']):.1f}% less in 2025.")

    # ---------------- q1368
    win = mdays("2025-12") + mdays("2026-01") + mdays("2026-02"); summ = mdays("2025-06") + mdays("2025-07") + mdays("2025-08")
    held = [b for b in bas if all((b, x) in DD for x in win + summ)]
    rr = {}
    for b in held + ["US48"]:
        w = {x: DD[(b, x)] for x in win}; s = {x: DD[(b, x)] for x in summ}
        rr[b] = (first_max(w), w[first_max(w)], first_max(s), s[first_max(s)])
    hit = [b for b in held if rr[b][1] > rr[b][3]]
    rows = []
    for b in hit + ["US48"]:
        wd, wv, sd, sv = rr[b]
        rows += [row(T, f"eia930:{b}", "demand_mwh", f"{wd}T00:00:00Z", wv, f"{BA.get(b, 'the lower 48')}: busiest day, December 2025 to February 2026 (MWh)", f"{b} winter"),
                 row(T, f"eia930:{b}", "demand_mwh", f"{sd}T00:00:00Z", sv, f"{BA.get(b, 'the lower 48')}: busiest day, June to August 2025 (MWh)", f"{b} summer")]
    f = answer("q1368", QT["q1368"], "", [], rows, [T],
               "EIA-930's daily demand, MWh over the day: each operator's busiest day of December 2025 to February 2026 against its busiest of June to August 2025; "
               "operators holding every day of both. A day's total, not the peak hour.")
    for b in hit:
        set_("q1368", f, f"{b}_pct", pc(rr[b][1], rr[b][3])); set_("q1368", f, f"{b}_winter_day", rr[b][0])
    set_("q1368", f, "us48_pct", pc(rr["US48"][1], rr["US48"][3])); set_("q1368", f, "us48_winter_day", rr["US48"][0]); set_("q1368", f, "us48_summer_day", rr["US48"][2])
    set_("q1368", f, "held", len(held)); set_("q1368", f, "count", len(hit)); set_("q1368", f, "list", " ".join(hit))
    for y in range(2019, 2026):
        w_ = mdays(f"{y}-12") + mdays(f"{y + 1}-01") + mdays(f"{y + 1}-02"); s_ = mdays(f"{y}-06") + mdays(f"{y}-07") + mdays(f"{y}-08")
        hd = [b for b in bas if all((b, x) in DD for x in w_ + s_)]
        ws = {b: max(DD[(b, x)] for x in w_) for b in hd + ["US48"]}; ss = {b: max(DD[(b, x)] for x in s_) for b in hd + ["US48"]}
        lg = [b for b in hd if ss[b] >= 100000]
        set_("q1368", f, f"run_held_{y}", len(hd)); set_("q1368", f, f"run_count_{y}", sum(1 for b in hd if ws[b] > ss[b]))
        set_("q1368", f, f"run_big_held_{y}", len(lg)); set_("q1368", f, f"run_big_list_{y}", " ".join(b for b in lg if ws[b] > ss[b]))
        set_("q1368", f, f"run_us48_pct_{y}", pc(ws["US48"], ss["US48"]))
        CSVROWS["q1368"] += [row(T, f"eia930:{b}", "demand_mwh_season_max", f"{y}-12-01T00:00:00Z", v, f"{BA.get(b, b)}: busiest day, {k} {y}{' to ' + str(y + 1) if k == 'winter' else ''} (MWh)", f"{b} {k} {y}")
                             for b in lg for k, v in (("winter", ws[b]), ("summer", ss[b]))]
        CSVROWS["q1368"] += [row(T, "eia930:US48", "demand_mwh", f"{first_max({x: DD[('US48', x)] for x in w_})}T00:00:00Z", ws["US48"], f"the lower 48: busiest day, winter {y} to {y + 1} (MWh)", f"US48 winter {y}"),
                             row(T, "eia930:US48", "demand_mwh", f"{first_max({x: DD[('US48', x)] for x in s_})}T00:00:00Z", ss["US48"], f"the lower 48: busiest day, summer {y} (MWh)", f"US48 summer {y}")]
    big = [b for b in ("ERCO", "PJM", "MISO", "SWPP", "TVA", "SOCO", "DUK", "BPAT") if b in hit]
    A["q1368"]["sentence"] = (f"The busiest day of the winter of 2025 to 2026 was busier than the busiest day of the summer of 2025 at {f['count']} of the "
                              f"{f['held']} grid operators held, among them {bn(big)}; for the lower 48 as a whole winter's busiest day "
                              f"({day_(f['us48_winter_day'])}) was {abs(f['us48_pct']):.0f}% {'above' if f['us48_pct'] > 0 else 'below'} summer's "
                              f"({day_(f['us48_summer_day'])}).")

    # ================= BS3. Power cuts
    T = "eia861_utility_reliability"
    d = read(T, usecols=SER + ["node", "x_state"]); d = d[d.variable.isin(["ieee_saidi_with_med", "ieee_saifi_with_med", "ieee_customers"])].copy()
    d["v"] = num(d.value); d = d[d.v.notna()]; d["y"] = d.ts_utc.str[:4]
    w = d.pivot_table(index=["entity", "x_state", "y"], columns="variable", values="v", aggfunc="first").reset_index()
    nmap = d.drop_duplicates(["entity", "y"]).set_index(["entity", "y"]).node.to_dict()
    w["u"] = w.entity.str.split(":").str[1]

    # ---------------- q1369
    rows = []; res = {}
    for y in ("2024", "2025"):
        x = w[(w.y == y) & w.ieee_saidi_with_med.notna() & (w.ieee_customers > 0)].copy()
        x["m"] = x.ieee_saidi_with_med * x.ieee_customers
        g = x.groupby("u").agg(c=("ieee_customers", "sum"), m=("m", "sum"), e=("entity", "first"))
        g = g[g.c >= 100000]; g["h"] = g.m / g.c
        hit = g[g.h >= 1440].sort_values(["h"], ascending=False)
        res[y] = (g, hit)
        rows += [row(T, f"eia861_reliability:{u}", "ieee_saidi_with_med_weighted", f"{y}-01-01T00:00:00Z", r_.h, f"{nmap[(r_.e, y)]}: minutes without power a customer, {y}, storms counted",
                     f"{u} {y}") for u, r_ in hit.iterrows()]
    f = answer("q1369", QT["q1369"], "", [], rows, [T],
               "EIA-861's reliability reports under the IEEE standard: minutes a customer went without power in the year, major event days (large storms) counted, "
               "each utility's states weighted by its customers there; utilities with 100,000 customers or more under the standard; a full day is 1,440 minutes. "
               "Utilities that report under another standard or none are not counted. Puerto Rico's utility is among them.")
    for y, (g, hit) in res.items():
        set_("q1369", f, f"held_{y}", len(g)); set_("q1369", f, f"count_{y}", len(hit))
        set_("q1369", f, f"list_{y}", " | ".join(nmap[(r_.e, y)] for u, r_ in hit.iterrows()))
        set_("q1369", f, f"customers_hit_{y}", float(hit.c.sum()))
        for u, r_ in hit.head(8).iterrows():
            set_("q1369", f, f"{y}_{u}_hours", r_.h / 60)
        set_("q1369", f, f"count_12h_{y}", int((g.h >= 720).sum()))
    A["q1369"]["sentence"] = (f"At {f['count_2024']} of the {f['held_2024']} utilities with 100,000 customers or more, the average customer went without power for a full "
                              f"day or more in 2024, counting major storms ({f['customers_hit_2024'] / 1e6:.1f} million customers), against {f['count_2025']} of {f['held_2025']} in 2025.")

    # ---------------- q1370
    x = w[w.ieee_saifi_with_med.notna() & (w.ieee_customers > 0) & w.x_state.isin(ST51)].copy()
    x["n"] = x.ieee_saifi_with_med * x.ieee_customers
    g = x.groupby(["x_state", "y"]).agg(n=("n", "sum"), c=("ieee_customers", "sum")); g["r"] = g.n / g.c
    per = {k: float(v) for k, v in g.r.items()}
    rows = [row(T, f"eia861_reliability:state:{s}", "ieee_saifi_with_med_weighted", f"{y}-01-01T00:00:00Z", v, f"{NAMES[s]}: interruptions a customer, {y}, storms counted", f"{s} {y}")
            for (s, y), v in per.items() if y in ("2015", "2025")]
    f = answer("q1370", QT["q1370"], "", [], rows, [T],
               "EIA-861's reliability reports under the IEEE standard: interruptions a customer in the year (SAIFI), major event days counted, each utility "
               "weighted by its customers in the state; utilities under another standard or none are not counted (114 million customers in 2015, 131 million in 2025).")
    cnt("q1370", f, per, ["2015", "2025"], 2.0, strict=True)
    for y in range(2015, 2026):
        y = str(y)
        set_("q1370", f, f"run_count_{y}", sum(1 for (s, yy), v in per.items() if yy == y and v > 2))
        gy = g[g.index.get_level_values(1) == y]
        set_("q1370", f, f"run_us_{y}", float(gy.n.sum() / gy.c.sum()))
    A["q1370"]["sentence"] = (f"The average customer lost power more than twice in 2025, counting major storms, in {f['count_2025']} states ({nm(f['list_2025'])}), "
                              f"against {f['count_2015']} in 2015; the count was {f['run_count_2024']} in 2024. The country's average was "
                              f"{f['run_us_2025']:.2f} interruptions a customer in 2025, {f['run_us_2015']:.2f} in 2015.")

    # ================= BS4. The weather
    # ---------------- q1371
    T = "noaa_climdiv_state_monthly"
    d = read(T, usecols=SER + ["geo", "x_mean_1901_2000"]); d = d[d.variable == "temp_avg"].copy(); d["v"] = num(d.value); d["m0"] = num(d.x_mean_1901_2000)
    d = d[d.v.notna() & d.m0.notna()]; d["s"] = d.geo.str[3:].replace("", "US"); d["y"] = d.ts_utc.str[:4]; d["mm"] = d.ts_utc.str[5:7]
    d = d[d.mm <= "09"]; d["dev"] = d.v - d.m0
    g = d.groupby(["s", "y"]).dev.agg(["mean", "size"])
    dev = {k: float(r["mean"]) for k, r in g.iterrows() if r["size"] == 9}
    rows = [row(T, f"noaa_climdiv:{s}", "temp_avg_dev_jan_sep", f"{y}-01-01T00:00:00Z", dev[(s, y)], f"{NAMES.get(s, 'the contiguous US')}: January to September {y}, degrees F "
                f"above the 1901 to 2000 mean", f"{s} {y}") for s in ST48 + ["US"] for y in ("2019", "2025", "2026")]
    rows += [row(T, "noaa_climdiv:US", "temp_avg_dev_jan_sep", f"{y}-01-01T00:00:00Z", dev[("US", str(y))], f"the contiguous US: January to September {y}, degrees F above the "
                 f"1901 to 2000 mean", f"US run {y}") for y in range(2000, 2027) if y not in (2019, 2025, 2026)]
    f = answer("q1371", QT["q1371"], "", [], rows, [T],
               "NOAA's statewide average temperature each month (nClimDiv), less NOAA's 1901 to 2000 mean for that month, averaged over January to September; "
               "degrees Fahrenheit; the 48 contiguous states. The months of 2026 are NOAA's first estimates. The table starts in 2000.")
    for y in ("2019", "2025", "2026"):
        held = [s for s in ST48 if (s, y) in dev]
        hit = sorted(s for s in held if dev[(s, y)] > 0)
        set_("q1371", f, f"held_{y}", len(held)); set_("q1371", f, f"count_{y}", len(hit)); set_("q1371", f, f"list_{y}", " ".join(hit))
        set_("q1371", f, f"us_dev_{y}", dev[("US", y)])
    d26 = {s: dev[(s, "2026")] for s in ST48}
    set_("q1371", f, "warmest", first_max(d26)); set_("q1371", f, "warmest_dev", d26[first_max(d26)]); set_("q1371", f, "coolest", first_min(d26)); set_("q1371", f, "coolest_dev", d26[first_min(d26)])
    set_("q1371", f, "list_cooler", " ".join(sorted(s for s in ST48 if d26[s] <= 0)))
    for y in range(2000, 2027):
        if ("US", str(y)) in dev:
            set_("q1371", f, f"run_us_dev_{y}", dev[("US", str(y))])
    run = {y: f[f"run_us_dev_{y}"] for y in range(2000, 2027) if f"run_us_dev_{y}" in f}
    second = order({y: v for y, v in run.items() if y != 2026})[0]
    A["q1371"]["sentence"] = (f"Every one of the 48 contiguous states was warmer from January to September 2026 than its 20th-century average for those months, as in "
                              f"2025; in 2019, {f['count_2019']} were. The contiguous US ran {f['us_dev_2026']:.1f} degrees Fahrenheit above, the most of any year "
                              f"from 2000 (next {second}, {run[second]:.1f}); {NAMES[f['warmest']]} the most ({f['warmest_dev']:.1f}), {NAMES[f['coolest']]} the "
                              f"least ({f['coolest_dev']:.1f}).")

    # ---------------- q1372
    T = "noaa_cpc_degree_days_daily"
    d = read(T, usecols=SER); d = d[d.variable == "cdd"].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    d["s"] = d.entity.str.split(":").str[1]; d["day"] = d.ts_utc.str[:10]; d["y"] = d.day.str[:4]
    d = d[d.s.isin(ST48) & (d.day.str[5:] <= "10-21") & (d.day.str[5:] != "02-29")]
    g = d.groupby(["s", "y"]).v.agg(["sum", "size"])
    cd = {k: (float(r["sum"]), int(r["size"])) for k, r in g.iterrows()}
    rows = [row(T, f"cpc_dd:{s}", "cdd_jan1_oct21", f"{y}-01-01T00:00:00Z", cd[(s, y)][0], f"{NAMES[s]}: cooling degree days, 1 January to 21 October {y}", f"{s} {y}")
            for s in ST48 for y in ("2024", "2025", "2026") if (s, y) in cd]
    f = answer("q1372", QT["q1372"], "", [], rows, [T],
               "NOAA Climate Prediction Center's population-weighted cooling degree days by state (each day's mean temperature above 65 degrees F, summed), 1 "
               "January to 21 October, the newest day held; 29 February 2024 left out so each year counts 294 days; the 48 contiguous states.")
    for y in ("2024", "2025"):
        held = [s for s in ST48 if cd.get((s, "2026"), (0, 0))[1] == 294 and cd.get((s, y), (0, 0))[1] == 294]
        hit = sorted(s for s in held if cd[(s, "2026")][0] > cd[(s, y)][0])
        set_("q1372", f, f"held_vs_{y}", len(held)); set_("q1372", f, f"count_vs_{y}", len(hit)); set_("q1372", f, f"list_vs_{y}", " ".join(hit))
    for s in ("TX", "FL", "AZ", "NY", "OH"):
        for y in ("2024", "2025", "2026"):
            set_("q1372", f, f"{s}_{y}", cd[(s, y)][0])
    notm = sorted(s for s in ST48 if s not in f["list_vs_2025"].split())
    A["q1372"]["sentence"] = (f"Homes needed more cooling from 1 January to 21 October 2026 than in the same days of 2025 in {f['count_vs_2025']} of the 48 "
                              f"contiguous states (all but {nm(' '.join(notm))}), and than in 2024 in {f['count_vs_2024']}; Texas counted {f['TX_2026']:,.0f} "
                              f"cooling degree days against {f['TX_2025']:,.0f}.")

    # ================= BS5. Plants, reactors and cars
    # ---------------- q1373
    T = "uswtdb_wind_turbines"
    d = read(T, usecols=["entity_id", "state", "project_year", "turbine_capacity_kw", "offshore"])
    d["state"] = d.state.fillna("NA")  # pandas reads the database's state code NA (no state: federal waters) as missing
    d["project_year"] = num(d.project_year).map(lambda v: "" if pd.isna(v) else str(int(v))); d = d[d.project_year.isin(["2015", "2025"])].copy()
    d["kw"] = num(d.turbine_capacity_kw)
    ins = d[d.state.isin(ST51)]
    rows = []
    f = answer("q1373", QT["q1373"], "", [], [], [T],
               "The US Wind Turbine Database (USGS, Lawrence Berkeley National Laboratory and the American Clean Power Association), October 2026: each turbine's "
               "project year, by state. Turbines since taken down are not in it, so the count for 2015 is of turbines of that year still standing. Offshore "
               "turbines in federal waters carry no state and are counted apart.")
    for y in ("2015", "2025"):
        x = ins[ins.project_year == y]; c = x.groupby("state").size()
        set_("q1373", f, f"count_{y}", int(len(c))); set_("q1373", f, f"list_{y}", " ".join(sorted(c.index)))
        set_("q1373", f, f"turbines_{y}", int(c.sum())); set_("q1373", f, f"mw_{y}", float(x.kw.sum() / 1000))
        tops = sorted(c.index, key=lambda s: (-c[s], s))[:3]
        set_("q1373", f, f"top3_{y}", " ".join(tops))
        for s in tops:
            set_("q1373", f, f"{s}_turbines_{y}", int(c[s]))
        o = d[(d.project_year == y) & ~d.state.isin(ST51)].groupby(["state", "offshore"]).size()
        set_("q1373", f, f"not_state_{y}", " ".join(f"{a}/{int(b)}:{n}" for (a, b), n in sorted(o.items())))
        CSVROWS["q1373"] += [row(T, f"uswtdb:state:{s}", "turbines_project_year", f"{y}-01-01T00:00:00Z", int(c[s]), f"{NAMES[s]}: turbines of project year {y} standing in October 2026", f"{s} {y}") for s in sorted(c.index)]
    A["q1373"]["sentence"] = (f"New wind turbines entered service in {f['count_2025']} states in 2025 ({f['turbines_2025']:,} turbines, {f['mw_2025']:,.0f} MW, New "
                              f"Mexico the most with {f['NM_turbines_2025']}), and {f['not_state_2025'].split(':')[-1]} more stood offshore in federal waters; against {f['count_2015']} states and "
                              f"{f['turbines_2015']:,} turbines of 2015 still standing.")

    # ---------------- q1374
    T = "uspvdb_solar_facilities"
    d = read(T, usecols=["entity_id", "state", "project_year", "capacity_ac_mw"]); d["c"] = num(d.capacity_ac_mw); d["py"] = num(d.project_year)
    big = d[d.c >= 100]
    old = big[big.py <= 2019]
    cb = big.groupby("state").agg(n=("c", "size"), mw=("c", "sum"))
    f = answer("q1374", QT["q1374"], "", [], [row(T, f"uspvdb:state:{s}", "facilities_100mw", "2026-10-23T00:00:00Z", int(r_.n), f"{NAMES.get(s, s)}: solar facilities of 100 MW AC or more", s)
                                             for s, r_ in cb.iterrows()], [T],
               "The US Large-Scale Solar Photovoltaic Database (USGS and Lawrence Berkeley National Laboratory), October 2026: facilities of 100 MW AC or more by "
               "state, and those whose project year is 2019 or before. Facilities of 1 MW DC or more are in the database.")
    set_("q1374", f, "count_2026", int(len(cb))); set_("q1374", f, "list_2026", " ".join(sorted(cb.index)))
    set_("q1374", f, "count_2019", int(old.state.nunique())); set_("q1374", f, "list_2019", " ".join(sorted(set(old.state))))
    set_("q1374", f, "farms_2026", int(len(big))); set_("q1374", f, "farms_2019", int(len(old)))
    t3 = sorted(cb.index, key=lambda s: (-cb.n[s], s))[:3]
    for s in t3:
        set_("q1374", f, f"{s}_farms", int(cb.n[s])); set_("q1374", f, f"{s}_mw", float(cb.mw[s]))
    set_("q1374", f, "top3", " ".join(t3))
    A["q1374"]["sentence"] = (f"{f['count_2026']} states hold a solar farm of 100 MW or more in the database of October 2026 ({f['farms_2026']} farms, Texas "
                              f"{f['TX_farms']} and California {f['CA_farms']}), against {f['count_2019']} states with one in service by the end of 2019 "
                              f"({f['farms_2019']} farms).")

    # ---------------- q1375
    T = "nrc_reactor_status"
    d = read(T, usecols=SER); d = d[d.variable == "power_pct"].copy(); d["v"] = num(d.value); d = d[d.v.notna()]; d["day"] = d.ts_utc.str[:10]
    g = d.groupby("day").agg(z=("v", lambda s: int((s == 0).sum())), n=("v", "size"))
    rows = []; f = answer("q1375", QT["q1375"], "", [], [], [T],
                          "The NRC's daily power reactor status report: each reactor's power that morning as a percent of full; a reactor at 0% is shut down "
                          "(refuelling, maintenance or a trip). 1 January to 11 December of each year.")
    for y in ("2025", "2026"):
        x = g[(g.index.str[:4] == y) & (g.index.str[5:] <= "12-11")]
        set_("q1375", f, f"days_{y}", int(len(x))); set_("q1375", f, f"count_{y}", int((x.z >= 10).sum()))
        zz = dict(zip(x.index, x.z))
        set_("q1375", f, f"most_{y}", int(zz[first_max(zz)])); set_("q1375", f, f"most_day_{y}", first_max(zz))
        set_("q1375", f, f"mean_{y}", float(x.z.mean())); set_("q1375", f, f"reactors_{y}", int(x.n.max()))
        CSVROWS["q1375"] += [row(T, "nrc:all", "reactors_at_zero", f"{k}T00:00:00Z", int(v), f"reactors at 0% power on {day_(k)}", f"zero {k}") for k, v in zz.items()]
    A["q1375"]["sentence"] = (f"On {f['count_2026']} of the {f['days_2026']} days held from 1 January to 11 December 2026, 10 or more of America's "
                              f"{f['reactors_2026']} reactors stood at zero power, against {f['count_2025']} of {f['days_2025']} days in 2025; on average "
                              f"{f['mean_2026']:.1f} a day were down, and {f['most_2026']} at most ({day_(f['most_day_2026'])}).")

    # ---------------- q1376
    T = "afdc_vehicle_registrations_annual"
    d = read(T, usecols=SER); d = d[d.variable == "registrations_ev"].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    d["s"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    V = {(s, y): v for s, y, v in zip(d.s, d.y, d.v)}
    st = [s for s in ST51 if (s, "2020") in V and (s, "2025") in V and V[(s, "2020")] > 0]
    xx = {s: V[(s, "2025")] / V[(s, "2020")] for s in st}
    rows = [row(T, f"afdc_reg:{s}", "registrations_ev", f"{y}-01-01T00:00:00Z", V[(s, y)], f"{NAMES.get(s, 'the US')}: battery-electric cars registered, {y}", f"{s} {y}")
            for s in st + ["US"] for y in ("2020", "2025")]
    f = answer("q1376", QT["q1376"], "", [], rows, [T],
               "DOE's Alternative Fuels Data Center: light-duty vehicles registered by state and fuel, battery-electric (EV), counted by Experian at the year's end "
               "and rounded by the AFDC.")
    hit = sorted(s for s in st if xx[s] >= 3)
    set_("q1376", f, "held", len(st)); set_("q1376", f, "count", len(hit)); set_("q1376", f, "list", " ".join(hit))
    set_("q1376", f, "us_2020", V[("US", "2020")]); set_("q1376", f, "us_2025", V[("US", "2025")])
    set_("q1376", f, "most", first_max(xx)); set_("q1376", f, "most_x", xx[first_max(xx)]); set_("q1376", f, "least", first_min(xx)); set_("q1376", f, "least_x", xx[first_min(xx)])
    set_("q1376", f, "CA_2020", V[("CA", "2020")]); set_("q1376", f, "CA_2025", V[("CA", "2025")])
    A["q1376"]["sentence"] = (f"Battery-electric cars registered at least tripled from 2020 to 2025 in all {f['count']} of the {f['held']} states and DC: the country "
                              f"from {f['us_2020'] / 1e6:.2f} million to {f['us_2025'] / 1e6:.2f} million; {NAMES[f['most']]} {f['most_x']:.1f} times, "
                              f"{NAMES[f['least']]} {f['least_x']:.1f} times the least.")

    # ---------------- q1377
    T = "eia860m_operating_generators"
    d = read(T, usecols=["entity_id", "state", "operating_year", "technology_group", "capacity_mw"]); d["c"] = num(d.capacity_mw)
    d = d[(num(d.operating_year) == 2026) & d.c.notna() & d.state.isin(ST51)]
    g = d.groupby(["state", "technology_group"]).c.sum()
    lead = {}
    for s in sorted(set(d.state)):
        gs = g[s].to_dict(); lead[s] = first_max(gs)
    rows = [row(T, f"eia860m:state:{s}", f"mw_2026_{t}", "2026-10-01T00:00:00Z", float(v), f"{NAMES[s]}: {t} MW of generators with operating year 2026", f"{s} {t}") for (s, t), v in g.items()]
    f = answer("q1377", QT["q1377"], "", [], rows, [T],
               "EIA-860M's list of operating generators, October 2026: nameplate MW of generators whose operating year is 2026 (to October), by state and "
               "technology group; storage is batteries. The largest group by MW in each state.")
    for t in sorted(set(lead.values())):
        hs = sorted(s for s in lead if lead[s] == t)
        set_("q1377", f, f"count_{t}", len(hs)); set_("q1377", f, f"list_{t}", " ".join(hs))
    set_("q1377", f, "held", len(lead))
    for t, v in d.groupby("technology_group").c.sum().items():
        set_("q1377", f, f"us_{t}_mw", float(v))
    A["q1377"]["sentence"] = (f"Batteries were the largest part of the generators that began operating from January to October 2026 in {f['count_storage']} of the "
                              f"{f['held']} states with any ({nm(f['list_storage'])}); solar in {f['count_solar']}, wind in {f['count_wind']}, gas in "
                              f"{f['count_natural_gas']}. Across the country {f['us_solar_mw']:,.0f} MW of solar and {f['us_storage_mw']:,.0f} MW of batteries.")

    # ================= BS6. The world
    T = "owid_ember_electricity_annual"
    d = S(read(T, usecols=["variable"]), ["variable"])
    for q in ("q1378", "q1379"):
        f = answer(q, QT[q],
                   "Refused: Our World in Data's Ember table as the ERW holds it (owid_ember_electricity_annual) has two variables, electricity demand and "
                   "power-sector emissions; it holds no generation by source, so coal's or hydropower's share of a country's electricity cannot be counted from it.",
                   [], [], [T], "", status="refused")
        set_(q, f, "status", "refused: the Ember table as held (owid_ember_electricity_annual) holds demand and emissions only, no source")

    # ---------------- q1380
    T = "eurostat_household_electricity_annual"
    d = read(T, usecols=SER); d = d[d.variable == "total"].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    d["c"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    V = {(c, y): v for c, y, v in zip(d.c, d.y, d.v)}
    st = [c for c in EU if (c, "2010") in V and (c, "2024") in V]
    ch = {c: pc(V[(c, "2024")], V[(c, "2010")]) for c in st}
    rows = [row(T, f"eurostat_household_electricity:{c}", "total", f"{y}-01-01T00:00:00Z", V[(c, y)], f"{EUN.get(c, 'the EU')}: households' electricity (MWh)", f"{c} {y}")
            for c in st + ["EU27_2020"] for y in ("2010", "2024")]
    f = answer("q1380", QT["q1380"], "", [], rows, [T],
               "Eurostat's households' final consumption of electricity (nrg_d_hhq, all end uses), MWh; the EU's 27 countries; only the countries with a figure "
               "for both 2010 and 2024 are counted, and the EU's own total is not comparable across the two years in the table as held.")
    hit = sorted(c for c in st if V[(c, "2024")] < V[(c, "2010")])
    set_("q1380", f, "held", len(st)); set_("q1380", f, "count", len(hit)); set_("q1380", f, "list", " ".join(hit))
    set_("q1380", f, "missing", " ".join(c for c in EU if c not in st))
    set_("q1380", f, "eu_2010", V[("EU27_2020", "2010")] / 1e6); set_("q1380", f, "eu_2024", V[("EU27_2020", "2024")] / 1e6)
    set_("q1380", f, "most_fall", first_min(ch)); set_("q1380", f, "most_fall_pct", ch[first_min(ch)]); set_("q1380", f, "most_rise", first_max(ch)); set_("q1380", f, "most_rise_pct", ch[first_max(ch)])
    for c in ("DE", "FR", "IT", "ES"):
        if c in ch:
            set_("q1380", f, f"{c}_pct", ch[c])
    A["q1380"]["sentence"] = (f"Homes used less electricity in 2024 than in 2010 in {f['count']} of the {f['held']} EU countries the table holds for both years "
                              f"({lst_(EUN[c] for c in hit)}); the other {len(EU) - f['held']} have no figure for one of the two years. Germany's homes used "
                              f"{abs(f['DE_pct']):.1f}% less, France's {abs(f['FR_pct']):.1f}% less.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bs.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBS.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
