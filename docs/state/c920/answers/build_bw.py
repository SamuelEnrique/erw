"""Chain 920, Part BW, route 1: answer the twenty questions of questions_bw.md (q1441 to q1460) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1441.csv to q1460.csv,
their .py and .do files, and answersBW.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bw.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1441, 1461)]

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
    for l_ in open("C:/Users/Shared/Documents/erw-w3/docs/state/c920/questions_bw.md", encoding="utf-8"):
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


    EU = ["AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE",
          "SI", "SK"]
    EUN = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "EE": "Estonia", "EL": "Greece",
           "ES": "Spain", "FI": "Finland", "FR": "France", "HR": "Croatia", "HU": "Hungary", "IE": "Ireland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg",
           "LV": "Latvia", "MT": "Malta", "NL": "the Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia",
           "EU27_2020": "the EU"}
    EGN = {"AKGD": "Alaska's grid", "AKMS": "Alaska's isolated systems", "AZNM": "Arizona and New Mexico", "CAMX": "California", "ERCT": "Texas (ERCOT)",
           "FRCC": "Florida", "HIMS": "Hawaii's smaller islands", "HIOA": "Oahu", "MROE": "eastern Wisconsin", "MROW": "the upper Midwest", "NEWE": "New England",
           "NWPP": "the Northwest", "NYCW": "New York City and Westchester", "NYLI": "Long Island", "NYUP": "upstate New York", "PRMS": "Puerto Rico",
           "RFCE": "the Mid-Atlantic coast", "RFCM": "Michigan", "RFCW": "the Ohio Valley", "RMPA": "the Rockies", "SPNO": "Kansas and western Missouri",
           "SPSO": "Oklahoma and the Texas Panhandle", "SRMV": "the lower Mississippi", "SRMW": "Illinois and eastern Missouri", "SRSO": "the Southeast",
           "SRTV": "the Tennessee Valley", "SRVC": "Virginia and the Carolinas"}

    def lst_(xs):
        xs = list(xs)
        return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

    def nms(lst, nm=None):
        nm = nm or NAMES
        return lst_(nm[s] for s in lst.split())

    def fmax(dct):
        return sorted(dct, key=lambda k: (-dct[k], k))[0]

    def fmin(dct):
        return sorted(dct, key=lambda k: (dct[k], k))[0]

    def eurd(T, cols, keep):
        """{(geo code, year): value} of the rows keep(df) selects."""
        d = read(T, usecols=["ts_utc", "value", "x_geo_code"] + cols); d = S(d, ["ts_utc", "x_geo_code"] + cols); d["v"] = num(d.value)
        d = d[keep(d) & d.v.notna()]
        return {(g_, t[:4]): float(v) for g_, t, v in zip(d.x_geo_code, d.ts_utc, d.v)}

    def eucnt(q, f, d, years, test, listy):
        for y in years:
            held = [c for c in EU if (c, y) in d]
            hit = sorted(c for c in held if test(d[(c, y)]))
            set_(q, f, f"held_{y}", len(held)); set_(q, f, f"count_{y}", len(hit))
            if y in listy:
                set_(q, f, f"list_{y}", " ".join(hit))

    def eurows(T, ent, var, d, keys, unit, what):
        return [row(T, ent.format(g=g_), var, f"{y}-01-01T00:00:00Z", d[(g_, y)], f"{EUN[g_]}: {what}, {y} ({unit})", f"{g_} {y}") for (g_, y) in keys if (g_, y) in d]

    # ================= BW1. Europe's suppliers and its fuel
    T = "eurostat_import_concentration_annual"
    GI = eurd(T, ["x_siec"], lambda x: x.x_siec == "G3000")
    YY = [str(y) for y in range(2015, 2025)]
    f = answer("q1441", QT["q1441"], "", [], eurows(T, "eurostat_ioc:{g}:G3000", "import_origin_concentration", GI, [(g_, y) for g_ in EU for y in YY], "index",
                                                    "natural gas import origin concentration"), [T],
               "Eurostat's import origin concentration index (nrg_ind_ioc), natural gas (G3000): 0 when imports are spread over many origins, 1 when they come from "
               "one, the origins as each country reports them. A country counts at 0.5 or more. 26 of the 27 countries hold a figure each year (Cyprus none). The "
               "index says how concentrated the origins are, not which they are.")
    eucnt("q1441", f, GI, YY, lambda v: v >= 0.5, ("2021", "2024"))
    for y in ("2021", "2024"):
        dy = {c: GI[(c, y)] for c in EU if (c, y) in GI}
        set_("q1441", f, f"lowest_{y}", fmin(dy)); set_("q1441", f, f"lowest_index_{y}", dy[fmin(dy)])
        set_("q1441", f, f"ones_{y}", " ".join(sorted(c for c in dy if dy[c] == 1)))
    for c in ("DE", "FR", "IT", "ES", "NL", "PL", "AT", "HU"):
        for y in ("2021", "2024"):
            if (c, y) in GI:
                set_("q1441", f, f"index_{c}_{y}", GI[(c, y)])
    A["q1441"]["sentence"] = (f"In {f['count_2024']} of the {f['held_2024']} EU countries holding a figure, natural gas imports were concentrated on few origins "
                              f"(an index of 0.5 or more) in 2024, against {f['count_2021']} in 2021; Germany's index fell from {f['index_DE_2021']:.2f} to "
                              f"{f['index_DE_2024']:.2f} and Hungary's from {f['index_HU_2021']:.2f} to {f['index_HU_2024']:.2f}, while "
                              f"{nms(f['ones_2024'], EUN)} took all their gas from one origin.")

    OI = eurd(T, ["x_siec"], lambda x: x.x_siec == "O4100_TOT")
    f = answer("q1442", QT["q1442"], "", [], eurows(T, "eurostat_ioc:{g}:O4100_TOT", "import_origin_concentration", OI, [(g_, y) for g_ in EU for y in YY],
                                                    "index", "crude oil import origin concentration"), [T],
               "Eurostat's import origin concentration index (nrg_ind_ioc), crude oil (O4100_TOT): 1 when every barrel imported came from one origin. Countries "
               "importing no crude oil hold no figure (21 of 27 hold one). A country counts at exactly 1.")
    eucnt("q1442", f, OI, YY, lambda v: v == 1, ("2015", "2021", "2024"))
    d24 = {c: OI[(c, "2024")] for c in EU if (c, "2024") in OI}
    set_("q1442", f, "lowest_2024", fmin(d24)); set_("q1442", f, "lowest_index_2024", d24[fmin(d24)])
    set_("q1442", f, "at_half_2024", len([c for c in d24 if d24[c] >= 0.5]))
    A["q1442"]["sentence"] = (f"In 2024 all crude oil imports came from a single origin in {f['count_2024']} of the {f['held_2024']} EU countries importing it "
                              f"({nms(f['list_2024'], EUN)}), against {f['count_2015']} in 2015 ({nms(f['list_2015'], EUN)}) and {f['count_2021']} in 2021 "
                              f"({nms(f['list_2021'], EUN)}); {f['at_half_2024']} were at 0.5 or more, and {EUN[f['lowest_2024']]}'s were the most spread "
                              f"({f['lowest_index_2024']:.2f}).")

    T = "eurostat_supply_diversity_annual"
    DI = eurd(T, [], lambda x: x.ts_utc != "")
    both = [c for c in EU if (c, "2014") in DI and (c, "2024") in DI]
    hit = sorted(c for c in both if DI[(c, "2024")] > DI[(c, "2014")])
    f = answer("q1443", QT["q1443"], "", [], eurows(T, "eurostat_supply_diversity:{g}", "supply_diversity_index", DI,
                                                    [(g_, y) for g_ in EU for y in ("1994", "2014", "2024")], "index", "diversity index of energy supply"), [T],
               "Eurostat's diversity index of energy supply (nrg_ind_di), as Eurostat gives it. The file gives the index without its method, and the ERW reads no "
               "direction into it: whether a higher index is a more or a less diverse supply is not in the table, so the question is refused as asked and the index's "
               "own rises and falls are given instead.", status="refused")
    set_("q1443", f, "held", len(both)); set_("q1443", f, "count", len(hit)); set_("q1443", f, "list", " ".join(hit))
    for y in ("1994", "2014", "2024"):
        dy = {c: DI[(c, y)] for c in EU if (c, y) in DI}
        set_("q1443", f, f"most_{y}", fmax(dy)); set_("q1443", f, f"most_index_{y}", dy[fmax(dy)])
        set_("q1443", f, f"least_{y}", fmin(dy)); set_("q1443", f, f"least_index_{y}", dy[fmin(dy)])
        set_("q1443", f, f"held_{y}", len(dy))
    A["q1443"]["sentence"] = (f"Refused as asked: Eurostat's file gives the diversity index without its method, so the tables cannot say whether a higher index means "
                              f"a more or a less diverse supply. Given instead: the index was higher in 2024 than in 2014 in {f['count']} of the 27 countries; in "
                              f"2024 it ran from {EUN[f['least_2024']]}'s {f['least_index_2024']:.4f} to {EUN[f['most_2024']]}'s {f['most_index_2024']:.4f}.")

    T = "eurostat_nuclear_fuel_cycle_annual"
    NF = eurd(T, ["variable"], lambda x: x.variable == "fresh_fuel_production")
    YN = [str(y) for y in range(2009, 2025)]
    f = answer("q1444", QT["q1444"], "", [], eurows(T, "eurostat_nuclear:{g}", "fresh_fuel_production", NF,
                                                    [(g_, y) for g_ in EU + ["EU27_2020"] for y in YN], "tonnes of heavy metal", "fresh nuclear fuel made"), [T],
               "Eurostat's nuclear energy facilities (nrg_inf_nuc), fresh fuel production in tonnes of heavy metal (Eurostat's unit THM), "
               "EU27_2020's own figure and the member states'. Zeros are written; a country counts above zero. MOX fuel is a separate line, not counted here.")
    for y in YN:
        if ("EU27_2020", y) in NF:
            set_("q1444", f, f"eu27_t_{y}", NF[("EU27_2020", y)])
        set_("q1444", f, f"makers_{y}", " ".join(sorted(c for c in EU if (c, y) in NF and NF[(c, y)] > 0)))
        set_("q1444", f, f"sum_t_{y}", float(sum(NF[(c, y)] for c in EU if (c, y) in NF)))
    for c in EU:
        for y in ("2014", "2024"):
            if (c, y) in NF and NF[(c, y)] > 0:
                set_("q1444", f, f"t_{c}_{y}", NF[(c, y)])
    A["q1444"]["sentence"] = (f"EU countries made {f['eu27_t_2024']:,.0f} tonnes of fresh nuclear fuel (heavy metal) in 2024, against {f['eu27_t_2014']:,.0f} in "
                              f"2014 and {f['eu27_t_2009']:,.0f} in 2009, in five countries ({nms(f['makers_2024'], EUN)}); France made {f['t_FR_2024']:,.0f} "
                              f"tonnes, as in 2014 ({f['t_FR_2014']:,.0f}), while Sweden's fell from {f['t_SE_2014']:,.0f} to {f['t_SE_2024']:,.0f}.")

    # ================= BW2. Britain
    T = "desnz_uk_capacity_by_connection_annual"
    d = read(T, usecols=SER); d = S(d, ["entity", "ts_utc"]); d["v"] = num(d.value); d = d[d.v.notna()]
    UC = {(e.split(":", 1)[1], t[:4]): float(v) for e, t, v in zip(d.entity, d.ts_utc, d.v)}
    rows = [row(T, f"desnz_conn:{k}", "installed_capacity", f"{y}-01-01T00:00:00Z", v, f"the UK, {k.split(':')[1]}, {k.split(':')[2]}, end of {y} (MW)", f"{k} {y}")
            for (k, y), v in sorted(UC.items()) if k.startswith("uk:") and y in ("2011", "2025")]
    f = answer("q1445", QT["q1445"], "", [], rows, [T],
               "DESNZ, DUKES table 5.12: installed capacity at 31 December by connection, the UK's own lines (transmission, distribution, all), MW; installed, not "
               "de-rated. Distribution means the local networks that also serve homes; transmission the high-voltage grid. The fuel with the most distribution "
               "capacity is read from the fuel lines, totals left out.")
    for y in ("2011", "2025"):
        for k in ("uk:distribution:solar", "uk:transmission:solar", "uk:all:solar", "uk:distribution:total", "uk:all:total"):
            if (k, y) in UC:
                set_("q1445", f, f"{k.replace(':', '_')}_{y}", UC[(k, y)])
        dist = {k.split(":")[2]: v for (k, yy), v in UC.items() if yy == y and k.startswith("uk:distribution:") and not k.endswith(":total")}
        set_("q1445", f, f"top_distribution_fuel_{y}", fmax(dist)); set_("q1445", f, f"top_distribution_mw_{y}", dist[fmax(dist)])
    A["q1445"]["sentence"] = (f"At the end of 2025, {f['uk_distribution_solar_2025'] / 1000:.1f} GW of the UK's {f['uk_all_solar_2025'] / 1000:.1f} GW of solar "
                              f"({100 * f['uk_distribution_solar_2025'] / f['uk_all_solar_2025']:.0f}%) was connected to the local distribution networks, and solar was "
                              f"the largest fuel on them, half of their {f['uk_distribution_total_2025'] / 1000:.1f} GW; in 2011 gas-fired combined-cycle plants led "
                              f"({f['top_distribution_mw_2011'] / 1000:.1f} GW of {f['uk_distribution_total_2011'] / 1000:.1f} GW), with solar at "
                              f"{f['uk_distribution_solar_2011'] / 1000:.1f} GW.")

    T = "desnz_uk_mpp_capacity_countries_annual"
    d = read(T, usecols=SER); d = S(d, ["entity", "variable", "ts_utc"]); d["v"] = num(d.value); d = d[(d.variable == "derated_capacity") & d.v.notna()]
    MP = {tuple(e.split(":")[1:]) + (t[:4],): float(v) for e, t, v in zip(d.entity, d.ts_utc, d.v)}
    C3 = ("england_wales", "scotland", "northern_ireland"); CN = {"england_wales": "England and Wales", "scotland": "Scotland", "northern_ireland": "Northern Ireland"}
    rows = [row(T, f"desnz_mppr:{c}:{it}", "derated_capacity", f"{y}-01-01T00:00:00Z", v, f"{CN[c]}, {it}, {y} (MW, de-rated)", f"{c} {it} {y}")
            for (c, it, y), v in sorted(MP.items()) if it in ("total", "coal_fired", "mixed_or_dual_fired")]
    f = answer("q1446", QT["q1446"], "", [], rows, [T],
               "DESNZ, DUKES table 5.8: the major power producers' de-rated capacity, as DESNZ gives it, at the end of "
               "each year, England and Wales together, Scotland and Northern Ireland. Smaller producers are not in the table. A country's last coal year is the last "
               "with the coal-fired line above zero; plants that can burn coal and another fuel are in the mixed or dual fired line.")
    for y in ("1999", "2015", "2025"):
        tot = sum(MP[(c, "total", y)] for c in C3)
        set_("q1446", f, f"scotland_share_{y}", 100 * MP[("scotland", "total", y)] / tot)
        for c in C3:
            set_("q1446", f, f"total_mw_{c}_{y}", MP[(c, "total", y)])
    for c in C3:
        ys = sorted(y for (cc, it, y), v in MP.items() if cc == c and it == "coal_fired" and v > 0)
        set_("q1446", f, f"last_coal_year_{c}", ys[-1] if ys else "none")
        if ys:
            set_("q1446", f, f"coal_mw_{c}_{ys[-1]}", MP[(c, "coal_fired", ys[-1])])
        ym = sorted(y for (cc, it, y), v in MP.items() if cc == c and it == "mixed_or_dual_fired" and v > 0)
        set_("q1446", f, f"last_mixed_year_{c}", ym[-1] if ym else "none")
    A["q1446"]["sentence"] = (f"Scotland held {f['scotland_share_2025']:.1f}% of the major power producers' de-rated capacity in 2025, against "
                              f"{f['scotland_share_1999']:.1f}% in 1999, as England and Wales fell from {f['total_mw_england_wales_1999'] / 1000:.1f} GW to "
                              f"{f['total_mw_england_wales_2025'] / 1000:.1f} GW; DESNZ's coal-fired line was last above zero in Northern Ireland in "
                              f"{f['last_coal_year_northern_ireland']}, in Scotland in {f['last_coal_year_scotland']} and in England and Wales in "
                              f"{f['last_coal_year_england_wales']} (plants burning coal with other fuels are a separate line, mixed or dual fired, last above zero "
                              f"in {f['last_mixed_year_northern_ireland']}, {f['last_mixed_year_scotland']} and {f['last_mixed_year_england_wales']}).")

    # ================= BW3. America's plants, emissions and utilities
    T = "egrid_subregions_annual"
    d = read(T, usecols=SER); d = S(d, ["entity", "variable"]); d["v"] = num(d.value); d = d[d.v.notna()]
    EG = {(e.split(":")[1], k): float(v) for e, k, v in zip(d.entity, d.variable, d.v)}
    RT = {s: v for (s, k), v in EG.items() if k == "co2_rate"}
    rows = [row(T, f"egrid:{s}", k, "2023-01-01T00:00:00Z", v, f"{EGN[s]} ({s}): {k}, 2023", s) for (s, k), v in sorted(EG.items())
            if k in ("co2_rate", "co2_emissions", "net_generation")]
    f = answer("q1447", QT["q1447"], "", [], rows, [T],
               "EPA's eGRID2023: each subregion's CO2 output emission rate, kg per MWh its plants generated (eGRID's pounds converted). A subregion's rate is of "
               "the plants inside it, not of the power its homes use, which flows across subregions. The national rate is the subregions' CO2 summed over their "
               "generation summed. 2023 is the table's only year. The plain names are the ERW's for eGRID's codes.")
    set_("q1447", f, "held", len(RT))
    set_("q1447", f, "highest", fmax(RT)); set_("q1447", f, "highest_rate", RT[fmax(RT)])
    set_("q1447", f, "lowest", fmin(RT)); set_("q1447", f, "lowest_rate", RT[fmin(RT)])
    set_("q1447", f, "count_above_500", len([s for s in RT if RT[s] > 500])); set_("q1447", f, "list_above_500", " ".join(sorted(s for s in RT if RT[s] > 500)))
    set_("q1447", f, "us_rate", sum(EG[(s, "co2_emissions")] for s in RT) * 1000 / sum(EG[(s, "net_generation")] for s in RT))
    for s in sorted(RT, key=lambda k: (-RT[k], k))[:5] + sorted(RT, key=lambda k: (RT[k], k))[:5]:
        set_("q1447", f, f"rate_{s}", RT[s])
    A["q1447"]["sentence"] = (f"In 2023 {EGN[f['highest']]}'s plants gave off the most CO2 per MWh of eGRID's {f['held']} subregions "
                              f"({f['highest_rate']:.0f} kg) and {EGN[f['lowest']]}'s the least ({f['lowest_rate']:.0f} kg), against "
                              f"{f['us_rate']:.0f} kg across them all; {f['count_above_500']} were above 500 kg "
                              f"({lst_(EGN[s] for s in f['list_above_500'].split())}).")

    subs = sorted({s for (s, k) in EG if k in ("share_coal", "share_wind")})
    WSS = {s: EG.get((s, "share_wind"), 0.0) + EG.get((s, "share_solar"), 0.0) for s in subs}
    CO = {s: EG.get((s, "share_coal"), 0.0) for s in subs}
    rows = [row(T, f"egrid:{s}", k, "2023-01-01T00:00:00Z", v, f"{EGN[s]} ({s}): {k}, 2023", s) for (s, k), v in sorted(EG.items())
            if k in ("share_wind", "share_solar", "share_coal", "net_generation")]
    f = answer("q1448", QT["q1448"], "", [], rows, [T],
               "EPA's eGRID2023 resource mix: each fuel's share of the subregion's net generation; a share eGRID leaves blank is zero here. A subregion counts when "
               "wind's and solar's shares together exceed coal's. Several subregions burn little or no coal, so the count is given again among the subregions where "
               "coal is above 5%. National shares weight each subregion by its generation.")
    hit = sorted(s for s in subs if WSS[s] > CO[s]); burn = [s for s in subs if CO[s] > 0.05]; hb = sorted(s for s in burn if WSS[s] > CO[s])
    set_("q1448", f, "held", len(subs)); set_("q1448", f, "count", len(hit)); set_("q1448", f, "list", " ".join(hit))
    set_("q1448", f, "held_coal_5pct", len(burn)); set_("q1448", f, "count_coal_5pct", len(hb)); set_("q1448", f, "list_coal_5pct", " ".join(hb))
    tg = sum(EG[(s, "net_generation")] for s in subs)
    set_("q1448", f, "us_wind_solar_share", sum(WSS[s] * EG[(s, "net_generation")] for s in subs) / tg)
    set_("q1448", f, "us_coal_share", sum(CO[s] * EG[(s, "net_generation")] for s in subs) / tg)
    A["q1448"]["sentence"] = (f"In 2023 wind and solar together made a larger share of electricity than coal in {f['count']} of eGRID's {f['held']} subregions, but "
                              f"in only {f['count_coal_5pct']} of the {f['held_coal_5pct']} where coal made more than 5% "
                              f"({lst_(EGN[s] for s in f['list_coal_5pct'].split())}); across them all wind and solar made "
                              f"{100 * f['us_wind_solar_share']:.1f}% against coal's {100 * f['us_coal_share']:.1f}%.")

    T = "epa_ghg_inventory_annual"
    d = read(T, usecols=SER); d = S(d, ["entity", "variable", "ts_utc"]); d["v"] = num(d.value); d = d[(d.variable == "distributed:total") & d.v.notna()]
    GH = {(e.split(":")[1], t[:4]): float(v) for e, t, v in zip(d.entity, d.ts_utc, d.v)}
    S5 = ("residential", "commercial", "industry", "transportation", "agriculture")
    SN5 = {"residential": "homes", "commercial": "businesses", "industry": "industry", "transportation": "transport", "agriculture": "farming"}
    rows = [row(T, f"epa_ghgi:{s}", "distributed:total", f"{y}-01-01T00:00:00Z", GH[(s, y)], f"{s}, emissions with electricity's distributed, {y} (tCO2e)", f"{s} {y}")
            for s in S5 for y in ("1990", "2005", "2022")]
    f = answer("q1449", QT["q1449"], "", [], rows, [T],
               "EPA's Inventory of U.S. Greenhouse Gas Emissions and Sinks 1990-2022, Table 2-12: each economic sector's emissions with the electric power industry's "
               "emissions given to the sectors that use its electricity (distributed:total), tonnes CO2-equivalent. U.S. territories are left out. 2022 is the "
               "inventory's newest year in the table.")
    ch = {s: GH[(s, "2022")] - GH[(s, "2005")] for s in S5}; pcs = {s: pc(GH[(s, "2022")], GH[(s, "2005")]) for s in S5}
    for s in S5:
        for y in ("1990", "2005", "2022"):
            set_("q1449", f, f"t_{s}_{y}", GH[(s, y)])
        set_("q1449", f, f"pct_{s}", pcs[s])
    set_("q1449", f, "most_fall_t", fmin(ch)); set_("q1449", f, "most_fall_pct", fmin(pcs))
    A["q1449"]["sentence"] = (f"With electricity's emissions given to its users, homes' greenhouse gas fell the most from 2005 to 2022 by share "
                              f"({-f['pct_residential']:.1f}%, to {f['t_residential_2022'] / 1e6:,.0f} million tonnes) and industry's the most in tonnes "
                              f"({(f['t_industry_2005'] - f['t_industry_2022']) / 1e6:,.0f} million, {-f['pct_industry']:.1f}%); businesses' fell "
                              f"{-f['pct_commercial']:.1f}%, transport's {-f['pct_transportation']:.1f}% and farming's {-f['pct_agriculture']:.1f}%.")

    T = "epa_ghgrp_facility_emissions"
    d = read(T, usecols=["variable", "ts_utc", "value", "x_basin"]); d = S(d, ["variable", "ts_utc", "x_basin"]); d["v"] = num(d.value)
    d = d[(d.variable == "emissions_onshore_production") & d.v.notna()]; d["y"] = d.ts_utc.str[:4]
    BS = d.groupby(["x_basin", "y"]).v.sum()
    BD = {k: float(v) for k, v in BS.items()}
    rows = [row(T, f"ghgrp:basin:{b}", "emissions_onshore_production", f"{y}-01-01T00:00:00Z", v, f"{b}: onshore production emissions summed over facilities, {y} (tCO2e)",
                f"{b} {y}") for (b, y), v in sorted(BD.items()) if y in ("2015", "2023")]
    f = answer("q1450", QT["q1450"], "", [], rows, [T],
               "EPA's Greenhouse Gas Reporting Program, the onshore oil and gas production segment: each reporting facility's emissions (one facility per operator "
               "and basin), summed by basin, tonnes CO2-equivalent. Only operators above EPA's reporting threshold report, so the sums are of reported emissions, not "
               "all emissions; 2023 is the newest year held.")
    for y in ("2015", "2023"):
        dy = {b: v for (b, yy), v in BD.items() if yy == y}
        od = sorted(dy, key=lambda k: (-dy[k], k))
        set_("q1450", f, f"top_{y}", od[0]); set_("q1450", f, f"top_t_{y}", dy[od[0]])
        set_("q1450", f, f"total_t_{y}", float(sum(dy.values()))); set_("q1450", f, f"basins_{y}", len(dy))
        set_("q1450", f, f"second_{y}", od[1]); set_("q1450", f, f"second_t_{y}", dy[od[1]])
    for b in ("430 - Permian Basin", "160 - Appalachian Basin", "395 - Williston Basin", "220 - Gulf Coast Basin (LA, TX)"):
        for y in ("2015", "2023"):
            set_("q1450", f, f"t_{b[:3]}_{y}", BD.get((b, y), 0.0))
    A["q1450"]["sentence"] = (f"The Permian Basin's onshore oil and gas production reported the most greenhouse gas in 2023, {f['t_430_2023'] / 1e6:.1f} million "
                              f"tonnes ({100 * f['t_430_2023'] / f['total_t_2023']:.0f}% of the {f['total_t_2023'] / 1e6:.1f} million reported), against "
                              f"{f['t_430_2015'] / 1e6:.1f} million in 2015, when the Williston Basin led with {f['t_395_2015'] / 1e6:.1f} million "
                              f"({f['t_395_2023'] / 1e6:.1f} million in 2023).")

    T = "eia861_operational_data"
    d = read(T, usecols=["variable", "ts_utc", "value", "x_state"]); d = S(d, ["variable", "ts_utc", "x_state"]); d["v"] = num(d.value)
    d = d[d.variable.isin(["winter_peak_demand", "summer_peak_demand", "energy_losses", "total_disposition"]) & d.v.notna()]; d["y"] = d.ts_utc.str[:4]
    OP = {k: float(v) for k, v in d.groupby(["x_state", "variable", "y"]).v.sum().items()}
    rows = [row(T, f"eia861_op:sum:{s}", k, f"{y}-01-01T00:00:00Z", OP[(s, k, y)], f"{NAMES[s]}: {k} summed over utilities, {y}", f"{s} {y}")
            for s in ST51 for k in ("winter_peak_demand", "summer_peak_demand") for y in ("2015", "2020", "2025") if (s, k, y) in OP]
    f = answer("q1451", QT["q1451"], "", [], rows, [T],
               "EIA-861 operational data: each utility's own winter and summer peak demand (MW), summed over the utilities of each state. Each utility peaks at "
               "its own hour, so a sum is not the state's peak at one moment, and a utility serving several states reports by state. A state counts when the "
               "winter sum is above the summer sum. 50 of the 51 hold figures in 2025.")
    for y in ("2015", "2020", "2025"):
        st = [s for s in ST51 if (s, "winter_peak_demand", y) in OP and (s, "summer_peak_demand", y) in OP]
        h_ = sorted(s for s in st if OP[(s, "winter_peak_demand", y)] > OP[(s, "summer_peak_demand", y)])
        set_("q1451", f, f"held_{y}", len(st)); set_("q1451", f, f"count_{y}", len(h_)); set_("q1451", f, f"list_{y}", " ".join(h_))
    for s in ("TX", "WA", "OR", "TN", "NC", "VA", "GA", "ID", "MT"):
        for y in ("2015", "2025"):
            if (s, "winter_peak_demand", y) in OP:
                set_("q1451", f, f"ratio_{s}_{y}", OP[(s, "winter_peak_demand", y)] / OP[(s, "summer_peak_demand", y)])
    A["q1451"]["sentence"] = (f"In {f['count_2025']} of the {f['held_2025']} states held, the utilities' winter peaks summed above their summer peaks in 2025, "
                              f"against {f['count_2015']} in 2015 and {f['count_2020']} in 2020; Washington's winter sum was {100 * (f['ratio_WA_2025'] - 1):.0f}% "
                              f"above its summer's, and Texas's {100 * (1 - f['ratio_TX_2025']):.0f}% below, against {100 * (1 - f['ratio_TX_2015']):.0f}% below "
                              f"in 2015.")

    rows = [row(T, f"eia861_op:sum:{s}", k, f"{y}-01-01T00:00:00Z", OP[(s, k, y)], f"{NAMES[s]}: {k} summed over utilities, {y} (MWh)", f"{s} {y}")
            for s in ST51 for k in ("energy_losses", "total_disposition") for y in ("2015", "2020", "2025") if (s, k, y) in OP]
    f = answer("q1452", QT["q1452"], "", [], rows, [T],
               "EIA-861 operational data: energy losses as the utilities report them, over their total disposition (retail sales, sales for resale, energy "
               "furnished or used without charge, and losses), summed over utilities. Electricity resold passes through more than one utility and counts at each, so "
               "the share is of what the utilities handled, not of what customers used. A state's share depends on which utilities report losses.")
    for y in ("2015", "2020", "2025"):
        L = sum(OP[(s, "energy_losses", y)] for s in ST51 if (s, "energy_losses", y) in OP)
        Tt = sum(OP[(s, "total_disposition", y)] for s in ST51 if (s, "total_disposition", y) in OP)
        set_("q1452", f, f"us_loss_pct_{y}", 100 * L / Tt); set_("q1452", f, f"us_losses_mwh_{y}", L)
    sh = {s: 100 * OP[(s, "energy_losses", "2025")] / OP[(s, "total_disposition", "2025")] for s in ST51
          if (s, "energy_losses", "2025") in OP and OP.get((s, "total_disposition", "2025"), 0) > 0}
    set_("q1452", f, "held_2025", len(sh))
    for i, s in enumerate(sorted(sh, key=lambda k: (-sh[k], k))[:3]):
        set_("q1452", f, f"top{i + 1}_2025", s); set_("q1452", f, f"top{i + 1}_pct_2025", sh[s])
    set_("q1452", f, "lowest_2025", fmin(sh)); set_("q1452", f, "lowest_pct_2025", sh[fmin(sh)])
    A["q1452"]["sentence"] = (f"America's utilities reported {f['us_loss_pct_2025']:.1f}% of the electricity they disposed of as lost in 2025 "
                              f"({f['us_losses_mwh_2025'] / 1e6:.0f} TWh), against {f['us_loss_pct_2015']:.1f}% in 2015; the shares ran from "
                              f"{NAMES[f['top1_2025']]}'s {f['top1_pct_2025']:.1f}% and {NAMES[f['top2_2025']]}'s {f['top2_pct_2025']:.1f}% to "
                              f"{NAMES[f['lowest_2025']]}'s {f['lowest_pct_2025']:.1f}%.")

    T = "census_qss_utilities_hosting_quarterly"
    d = read(T, usecols=SER); d = S(d, ["entity", "variable", "ts_utc"]); d["v"] = num(d.value); d = d[(d.variable == "total_revenue") & d.v.notna()]
    QS = {(e.split(":")[1], t[:7]): float(v) for e, t, v in zip(d.entity, d.ts_utc, d.v)}
    QN = {"518": "data processing and hosting", "2211": "electric power", "2212": "natural gas distribution", "22": "all utilities"}
    rows = [row(T, f"census_qss:{n}", "total_revenue", f"{q}-01T00:00:00Z", v, f"{QN.get(n, n)} ({n}): revenue, quarter from {q} (USD)", f"{n} {q}")
            for (n, q), v in sorted(QS.items()) if n in ("518", "2211") and q[:4] in ("2014", "2019", "2024")]
    f = answer("q1453", QT["q1453"], "", [], rows, [T],
               "The Census Bureau's Quarterly Services Survey, 2024 benchmark: total revenue, not seasonally adjusted, of data processing and hosting (NAICS 518) "
               "and electric power (NAICS 2211), USD a quarter, in current dollars. The "
               "benchmark ends with the quarter from October 2024; later quarters are in the current release, not here. Revenue is not electricity used.")
    for n in ("518", "2211", "2212", "22"):
        for q in ("2014-10", "2019-10", "2024-10"):
            if (n, q) in QS:
                set_("q1453", f, f"rev_{n}_{q}", QS[(n, q)])
    for y in ("2014", "2024"):
        for n in ("518", "2211"):
            qs = [f"{y}-{m}" for m in ("01", "04", "07", "10")]
            if all((n, q) in QS for q in qs):
                set_("q1453", f, f"year_{n}_{y}", float(sum(QS[(n, q)] for q in qs)))
    set_("q1453", f, "ratio_2024_10", QS[("518", "2024-10")] / QS[("2211", "2024-10")]); set_("q1453", f, "ratio_2014_10", QS[("518", "2014-10")] / QS[("2211", "2014-10")])
    ab = sorted(q for (n, q) in QS if n == "518" and ("2211", q) in QS and QS[("518", q)] > QS[("2211", q)])
    set_("q1453", f, "first_quarter_above", ab[0] if ab else "none"); set_("q1453", f, "quarters_above", len(ab))
    A["q1453"]["sentence"] = (f"America's data processing and hosting firms took in ${f['rev_518_2024-10'] / 1e9:.1f} billion in the last quarter of 2024, "
                              f"{100 * f['ratio_2024_10']:.0f}% of its electric power firms' ${f['rev_2211_2024-10'] / 1e9:.1f} billion, against "
                              f"${f['rev_518_2014-10'] / 1e9:.1f} billion ({100 * f['ratio_2014_10']:.0f}%) in the same quarter of 2014; over 2024 they took in "
                              f"${f['year_518_2024'] / 1e9:.0f} billion, against ${f['year_518_2014'] / 1e9:.0f} billion in 2014.")

    T = "eia923_plant_fuel_annual"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"]); d = S(d, ["entity", "variable", "ts_utc"]); d["v"] = num(d.value)
    d = d[(d.variable == "net_generation") & d.v.notna()].copy(); p_ = d.entity.str.split(":")
    d["plant"] = p_.str[1]; d["f2"] = p_.str[2]; d["ft"] = p_.str[3]; d["y"] = d.ts_utc.str[:4]
    ALLT = d[(d.f2 == "ALL") & (d.ft == "ALL")].groupby("y").v.sum()
    for q, sel, what in (("q1454", d.ft == "COL", "coal (fuel type COL)"), ("q1456", d.f2 == "DFO", "distillate fuel oil (DFO)")):
        g = d[sel].groupby(["plant", "y"]).v.sum(); g = g[g > 0]
        PY = g.groupby(level="y").agg(["size", "sum"])
        rows = [row(T, f"eia923:sum:{what.split(' (')[0]}", "net_generation", f"{y}-01-01T00:00:00Z", float(r_["sum"]),
                    f"plants making electricity from {what}: {int(r_['size'])} plants, net generation summed, {y} (MWh)", y) for y, r_ in PY.iterrows()]
        f = answer(q, QT[q], "", [], rows, [T],
                   f"EIA-923: each plant's net generation from {what}, summed over the plant's lines of that fuel; a plant counts when the sum is above zero. A "
                   "plant that burns the fuel only to start up or as a backup counts as well. 2024 is the newest year.")
        for y in [str(y) for y in range(2001, 2025)]:
            set_(q, f, f"plants_{y}", int(PY.loc[y, "size"]) if y in PY.index else 0); set_(q, f, f"mwh_{y}", float(PY.loc[y, "sum"]) if y in PY.index else 0.0)
        if q == "q1456":
            for y in ("2014", "2024"):
                set_(q, f, f"all_mwh_{y}", float(ALLT[y]))
    f = A["q1454"]["figures"]
    A["q1454"]["sentence"] = (f"{f['plants_2024']} American power plants made electricity from coal in 2024, against {f['plants_2014']} in 2014 and "
                              f"{f['plants_2004']} in 2004, and they made {f['mwh_2024'] / 1e6:.0f} TWh, against {f['mwh_2014'] / 1e6:,.0f} TWh in 2014 and "
                              f"{f['mwh_2004'] / 1e6:,.0f} TWh in 2004.")
    f = A["q1456"]["figures"]
    A["q1456"]["sentence"] = (f"{f['plants_2024']:,} American power plants made some electricity from distillate fuel oil in 2024, against {f['plants_2014']:,} "
                              f"in 2014, but together only {f['mwh_2024'] / 1e6:.1f} TWh ({100 * f['mwh_2024'] / f['all_mwh_2024']:.2f}% of all plants' net "
                              f"generation), against {f['mwh_2014'] / 1e6:.1f} TWh in 2014.")

    T = "epa_tri_energy_releases_annual"
    d = read(T, usecols=["variable", "ts_utc", "value", "x_chemical", "x_sector", "x_trifd"]); d = S(d, ["variable", "ts_utc", "x_chemical", "x_sector", "x_trifd"])
    d["v"] = num(d.value); d = d[d.x_chemical.str.contains("ercur") & (d.variable == "total_releases") & d.v.notna()]; d["y"] = d.ts_utc.str[:4]
    HG = d.groupby(["x_sector", "y"]).v.sum(); HS = d.groupby(["x_sector", "y"]).x_trifd.nunique(); HA = d.groupby("y").v.sum()
    rows = [row(T, f"tri:sum:{s.replace(' ', '_').lower()}", "total_releases", f"{y}-01-01T00:00:00Z", float(v),
                f"{s}: mercury and mercury compounds released, summed over {int(HS[(s, y)])} sites, {y} (lb)", f"{s} {y}") for (s, y), v in HG.items()]
    f = answer("q1455", QT["q1455"], "", [], rows, [T],
               "EPA's Toxics Release Inventory: total releases (to air, water and land, on site and off) of mercury and mercury compounds as the facilities report "
               "them, pounds, the Electric Utilities sector. Facilities below TRI's reporting thresholds do not report; the figures are the facilities' own "
               "estimates. 2023 is the newest year held.")
    for y in [str(y) for y in range(2015, 2024)]:
        set_("q1455", f, f"utility_lb_{y}", float(HG[("Electric Utilities", y)])); set_("q1455", f, f"utility_sites_{y}", int(HS[("Electric Utilities", y)]))
        set_("q1455", f, f"all_energy_lb_{y}", float(HA[y]))
    for s in ("Coal Mining", "Petroleum", "Natural Gas Processing", "Petroleum Bulk Terminals"):
        set_("q1455", f, f"lb_{s.replace(' ', '_').lower()}_2023", float(HG[(s, "2023")]))
    A["q1455"]["sentence"] = (f"America's electric utilities reported releasing {f['utility_lb_2023']:,.0f} pounds of mercury in 2023 from "
                              f"{f['utility_sites_2023']} sites, against {f['utility_lb_2015']:,.0f} pounds from {f['utility_sites_2015']} sites in 2015, "
                              f"{100 * (1 - f['utility_lb_2023'] / f['utility_lb_2015']):.0f}% less.")

    # ================= BW4. The grid this autumn and this December
    T = "eia930_daily_total_interchange"
    d = read(T, usecols=SER); d = S(d, ["entity", "ts_utc"]); d["v"] = num(d.value); d = d[d.entity.isin(["eia930:CISO", "eia930:ERCO"]) & d.v.notna()]
    TI = {(e.split(":")[1], t[:10]): float(v) for e, t, v in zip(d.entity, d.ts_utc, d.v)}
    rows = [row(T, f"eia930:CISO", "total_interchange_mwh", f"{k}T00:00:00Z", v, f"CAISO: net flow with its neighbours, {k} (MWh, + exports)", k)
            for (b, k), v in sorted(TI.items()) if b == "CISO" and k[5:7] == "12" and k[8:] <= "14"]
    f = answer("q1457", QT["q1457"], "", [], rows, [T],
               "EIA-930: CAISO's total interchange, its own reported net flow with all its neighbours over each day, positive when it exports; net imports are "
               "minus the sum. A year is summed only when all 14 days are held; 2026 lacks 6 December and 2023 lacks 9 and 10 December, so the mean a day is given "
               "for every year.")
    for y in range(2019, 2027):
        ds = [f"{y}-12-{k:02d}" for k in range(1, 15)]; held = [k for k in ds if ("CISO", k) in TI]
        set_("q1457", f, f"days_{y}", len(held)); set_("q1457", f, f"missing_{y}", " ".join(k[5:] for k in ds if ("CISO", k) not in TI))
        if held:
            set_("q1457", f, f"mean_import_mwh_{y}", -sum(TI[("CISO", k)] for k in held) / len(held))
        if len(held) == 14:
            set_("q1457", f, f"net_import_mwh_{y}", -sum(TI[("CISO", k)] for k in held))
            set_("q1457", f, f"import_days_{y}", len([k for k in held if TI[("CISO", k)] < 0]))
    MI = {y: f[f"mean_import_mwh_{y}"] for y in range(2019, 2027)}
    A["q1457"]["sentence"] = (f"From 1 to 14 December 2026 California's grid took in a net {f['mean_import_mwh_2026'] / 1000:,.1f} GWh a day from its neighbours "
                              f"(13 days held), against {f['mean_import_mwh_2025'] / 1000:,.1f} GWh in 2025 and {f['mean_import_mwh_2021'] / 1000:,.1f} GWh in 2021, "
                              f"the most from 2019; the least was {MI[2023] / 1000:,.1f} GWh in 2023.")

    rows = [row(T, f"eia930:ERCO", "total_interchange_mwh", f"{k}T00:00:00Z", v, f"ERCOT: net flow with its neighbours, {k} (MWh, + exports)", k)
            for (b, k), v in sorted(TI.items()) if b == "ERCO" and k[5:] <= "12-14"]
    f = answer("q1458", QT["q1458"], "", [], rows, [T],
               "EIA-930: ERCOT's total interchange, its own reported net flow with all its neighbours over each day, positive when it exports; 1 January to 14 "
               "December, the days held (some days of each year have no figure).")
    for y in range(2019, 2027):
        ds = [k for (b, k) in TI if b == "ERCO" and k[:4] == str(y) and k[5:] <= "12-14"]
        set_("q1458", f, f"days_{y}", len(ds)); set_("q1458", f, f"export_days_{y}", len([k for k in ds if TI[("ERCO", k)] > 0]))
        set_("q1458", f, f"net_export_mwh_{y}", float(sum(TI[("ERCO", k)] for k in ds)))
    A["q1458"]["sentence"] = (f"Texas's grid sent out more electricity than it took in on {f['export_days_2026']} of the {f['days_2026']} days held from 1 January "
                              f"to 14 December 2026, against {f['export_days_2025']} of {f['days_2025']} in 2025, {f['export_days_2024']} of {f['days_2024']} in 2024 "
                              f"(the most from 2019) and {f['export_days_2020']} of {f['days_2020']} in 2020 (the fewest).")

    T = "carbon_intensity_daily"
    d = read(T, usecols=SER); d = S(d, ["entity", "variable", "ts_utc"]); d["v"] = num(d.value)
    d = d[(d.entity == "eia930:US48") & (d.variable == "intensity_generation") & d.v.notna() & (d.ts_utc.str[5:7] == "11") & (d.ts_utc.str[8:10] <= "29")]
    rows = [row(T, "eia930:US48", "intensity_generation", t, v, f"the lower 48: CO2 per MWh generated, {t[:10]} (kg)", t[:10]) for t, v in zip(d.ts_utc, d.v)]
    f = answer("q1459", QT["q1459"], "", [], rows, [T],
               "The ERW's daily carbon intensity of the lower 48's generation: EIA-930's CO2 emissions generated over its net generation, kg per MWh; the plain "
               "mean of the days 1 to 29 November (29 days every year). 29 November 2026 is the "
               "table's newest day.")
    d["y"] = d.ts_utc.str[:4]
    for y, g in d.groupby("y"):
        set_("q1459", f, f"days_{y}", int(len(g))); set_("q1459", f, f"mean_kg_{y}", float(g.v.mean()))
        set_("q1459", f, f"min_kg_{y}", float(g.v.min())); set_("q1459", f, f"max_kg_{y}", float(g.v.max()))
    A["q1459"]["sentence"] = (f"From 1 to 29 November 2026 the lower 48's power plants gave off {f['mean_kg_2026']:.0f} kg of CO2 per MWh on average, against "
                              f"{f['mean_kg_2025']:.0f} kg in 2025, {f['mean_kg_2024']:.0f} kg in 2024 (the lowest) and {f['mean_kg_2018']:.0f} kg in 2018; its "
                              f"lowest day, {f['min_kg_2026']:.0f} kg, was the lowest November day held.")

    T = "caiso_battery_storage"
    d = read(T, usecols=SER); d = S(d, ["variable", "ts_utc"]); d["v"] = num(d.value); d = d[(d.variable == "batteries_mw") & d.v.notna()].copy()
    d["t"] = d.ts_utc.str[:16]
    d["pday"] = pd.to_datetime(d.ts_utc, utc=True).dt.tz_convert("America/Los_Angeles").dt.strftime("%Y-%m-%d")
    rows = []
    f = None
    SP = {"2025": ("2025-09-01T07:00", "2025-12-01T08:00"), "2026": ("2026-09-01T07:00", "2026-12-01T08:00")}
    out_ = {}
    for y, (a_, b_) in SP.items():
        g = d[(d.t >= a_) & (d.t < b_)]
        out_[y] = (len(g), float((g.v[g.v > 0] * 5 / 60).sum()), float((-g.v[g.v < 0] * 5 / 60).sum()), set(g.pday))
        for m_, gm in g.groupby(g.pday.str[:7]):
            rows += [row(T, "caiso:ISO", "batteries_mw", f"{m_}-01T00:00:00Z", float((gm.v[gm.v > 0] * 5 / 60).sum()),
                         f"California's batteries: energy discharged, {m_} Pacific (MWh, from 5-minute MW)", f"discharge {m_}"),
                     row(T, "caiso:ISO", "batteries_mw", f"{m_}-01T00:00:00Z", float((-gm.v[gm.v < 0] * 5 / 60).sum()),
                         f"California's batteries: energy taken to charge, {m_} Pacific (MWh, from 5-minute MW)", f"charge {m_}")]
    f = answer("q1460", QT["q1460"], "", [], rows, [T],
               "CAISO's Today's Outlook, Total batteries: MW every five minutes, positive when the batteries give power to the grid, negative when they charge; "
               "energy is MW times 5/60, summed. 1 September to 30 November, Pacific days. The table holds no interval for 2 November 2025 or 1 November 2026, the "
               "days of 25 hours, so each year's sum is over 90 days. The batteries give back less than they take, and the sums count net output at each moment.")
    for y, (n_, dis_, chg_, pd_) in out_.items():
        want = [(datetime.date(int(y), 9, 1) + datetime.timedelta(days=i)).isoformat() for i in range(91)]
        set_("q1460", f, f"missing_days_{y}", " ".join(k[5:] for k in want if k not in pd_))
        set_("q1460", f, f"intervals_{y}", n_); set_("q1460", f, f"discharge_mwh_{y}", dis_); set_("q1460", f, f"charge_mwh_{y}", chg_)
    set_("q1460", f, "expected_intervals", (91 * 24 + 1) * 12)
    A["q1460"]["sentence"] = (f"From 1 September to 30 November 2026 California's batteries gave {f['discharge_mwh_2026'] / 1e6:.2f} TWh to the grid, "
                              f"{pc(f['discharge_mwh_2026'], f['discharge_mwh_2025']):.0f}% more than the {f['discharge_mwh_2025'] / 1e6:.2f} TWh of the same "
                              f"months of 2025, and took {f['charge_mwh_2026'] / 1e6:.2f} TWh to charge (90 days held each year).")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bw.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBW.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
