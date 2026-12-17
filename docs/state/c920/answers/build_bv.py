"""Chain 920, Part BV, route 1: answer the twenty questions of questions_bv.md (q1421 to q1440) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1421.csv to q1440.csv,
their .py and .do files, and answersBV.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bv.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1421, 1441)]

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
    for l_ in open("C:/Users/Shared/Documents/erw-w3/docs/state/c920/questions_bv.md", encoding="utf-8"):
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
    PROV = {"ab": "Alberta", "bc": "British Columbia", "mb": "Manitoba", "nb": "New Brunswick", "nl": "Newfoundland and Labrador", "ns": "Nova Scotia",
            "on": "Ontario", "pe": "Prince Edward Island", "qc": "Quebec", "sk": "Saskatchewan", "ca": "Canada"}
    RGN = {"CAL": "California", "CAR": "the Carolinas", "CENT": "the Central plains", "FLA": "Florida", "MIDA": "the Mid-Atlantic", "MIDW": "the Midwest",
           "NE": "New England", "NW": "the Northwest", "NY": "New York", "SE": "the Southeast", "SW": "the Southwest", "TEN": "Tennessee", "TEX": "Texas", "US48": "the lower 48"}
    REG13 = ["CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX"]
    PROV10 = ["ab", "bc", "mb", "nb", "nl", "ns", "on", "pe", "qc", "sk"]
    UKREG = ["east_midlands", "east_of_england", "london", "north_east", "north_west", "northern_ireland", "scotland", "south_east", "south_west", "wales",
             "west_midlands", "yorkshire_humber"]
    UKN = {"east_midlands": "the East Midlands", "east_of_england": "the East of England", "london": "London", "north_east": "the North East",
           "north_west": "the North West", "northern_ireland": "Northern Ireland", "scotland": "Scotland", "south_east": "the South East", "south_west": "the South West",
           "wales": "Wales", "west_midlands": "the West Midlands", "yorkshire_humber": "Yorkshire and the Humber", "uk": "the UK"}
    GRIDS9 = ["caiso", "ercot", "iso_ne", "miso", "nyiso", "pjm", "southeast", "spp", "west"]
    GN = {"caiso": "California's ISO", "ercot": "ERCOT", "iso_ne": "ISO New England", "miso": "MISO", "nyiso": "New York's ISO", "pjm": "PJM",
          "southeast": "the Southeast", "spp": "SPP", "west": "the West outside California"}
    N2C = {v: k for k, v in NAMES.items()}; N2C["District of Columbia"] = "DC"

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

    # ================= BV1. Europe's energy, the newest year
    T = "eurostat_electricity_trade_annual"
    d = read(T, usecols=["variable", "ts_utc", "value", "x_geo_code", "x_partner"]); d = S(d, ["variable", "ts_utc", "x_geo_code", "x_partner"]); d["v"] = num(d.value)
    d = d[(d.x_partner == "TOTAL") & d.v.notna()]
    IMP = {(g_, t[:4]): float(v) for g_, t, v in zip(d[d.variable == "imports"].x_geo_code, d[d.variable == "imports"].ts_utc, d[d.variable == "imports"].v)}
    EXP = {(g_, t[:4]): float(v) for g_, t, v in zip(d[d.variable == "exports"].x_geo_code, d[d.variable == "exports"].ts_utc, d[d.variable == "exports"].v)}
    NET = {k: IMP[k] - EXP[k] for k in IMP if k in EXP}
    YY = [str(y) for y in range(2010, 2025)]
    rows = []
    for (g_, y) in sorted(NET):
        if g_ in EU or g_ == "EU27_2020":
            rows += [row(T, f"eurostat_elec_trade:{g_}:TOTAL", "imports", f"{y}-01-01T00:00:00Z", IMP[(g_, y)], f"{EUN[g_]}: electricity imports, {y} (MWh)", f"{g_} {y}"),
                     row(T, f"eurostat_elec_trade:{g_}:TOTAL", "exports", f"{y}-01-01T00:00:00Z", EXP[(g_, y)], f"{EUN[g_]}: electricity exports, {y} (MWh)", f"{g_} {y}")]
    f = answer("q1421", QT["q1421"], "", [], rows, [T],
               "Eurostat's electricity imports and exports with all partners together (partner TOTAL), by the reporting country, a year; a country counts when its "
               "imports exceed its exports. Eurostat counts physical flows at the borders as each country reports them, so one country's imports need not match its "
               "neighbour's exports; trade passing through a country counts both ways.")
    eucnt("q1421", f, NET, YY, lambda v: v > 0, ("2014", "2024"))
    n24 = {c: NET[(c, "2024")] for c in EU if (c, "2024") in NET}
    set_("q1421", f, "top_importer_2024", fmax(n24)); set_("q1421", f, "top_importer_mwh_2024", n24[fmax(n24)])
    set_("q1421", f, "top_exporter_2024", fmin(n24)); set_("q1421", f, "top_exporter_mwh_2024", n24[fmin(n24)])
    for y in ("2014", "2024"):
        if ("EU27_2020", y) in NET:
            set_("q1421", f, f"eu27_net_mwh_{y}", NET[("EU27_2020", y)])
    A["q1421"]["sentence"] = (f"In 2024, {f['count_2024']} of the 27 EU countries bought more electricity from abroad than they sold, {'the same as in 2014' if f['count_2014'] == f['count_2024'] else 'against ' + str(f['count_2014']) + ' in 2014'}; "
                              f"{EUN[f['top_importer_2024']]} was the largest net buyer ({f['top_importer_mwh_2024'] / 1e6:.1f} TWh) and "
                              f"{EUN[f['top_exporter_2024']]} the largest net seller ({-f['top_exporter_mwh_2024'] / 1e6:.1f} TWh).")

    T = "eurostat_fossil_share_annual"
    FS = eurd(T, [], lambda x: x.x_geo_code != "")
    YY = [str(y) for y in range(1990, 2025)]
    f = answer("q1422", QT["q1422"], "", [], eurows(T, "eurostat_fossil_share:{g}", "fossil_share_gross_available_energy", FS,
                                                    [(g_, y) for g_ in EU + ["EU27_2020"] for y in YY], "percent", "fossil fuels' share of gross available energy"), [T],
               "Eurostat's share of fossil fuels in gross available energy (nrg_ind_ffgae), the energy a country has to use before any is turned into electricity, "
               "imports in and exports out; nuclear and renewables make up most of the rest. A country counts under 50%.")
    eucnt("q1422", f, FS, YY, lambda v: v < 50, ("1994", "2014", "2024"))
    for y in ("1994", "2014", "2024"):
        set_("q1422", f, f"eu27_share_{y}", FS[("EU27_2020", y)])
    d24 = {c: FS[(c, "2024")] for c in EU if (c, "2024") in FS}
    set_("q1422", f, "lowest_2024", fmin(d24)); set_("q1422", f, "lowest_share_2024", d24[fmin(d24)])
    set_("q1422", f, "highest_2024", fmax(d24)); set_("q1422", f, "highest_share_2024", d24[fmax(d24)])
    A["q1422"]["sentence"] = (f"Fossil fuels were less than half of the energy available in {f['count_2024']} of the 27 EU countries in 2024 "
                              f"({nms(f['list_2024'], EUN)}), against {f['count_2014']} in 2014 and {f['count_1994']} in 1994 ({nms(f['list_1994'], EUN)}); "
                              f"across the EU the share was {f['eu27_share_2024']:.1f}%, against {f['eu27_share_2014']:.1f}% in 2014 and "
                              f"{f['eu27_share_1994']:.1f}% in 1994.")

    T = "eurostat_hard_coal_imports_annual"
    d = read(T, usecols=["ts_utc", "value", "x_geo_code", "x_partner"]); d = S(d, ["ts_utc", "x_geo_code", "x_partner"]); d["v"] = num(d.value)
    d = d[d.v.notna()]
    CP = {(g_, p, t[:4]): float(v) for g_, p, t, v in zip(d.x_geo_code, d.x_partner, d.ts_utc, d.v)}
    CH = {(g_, t[:4]) for g_, p, t in zip(d.x_geo_code, d.x_partner, d.ts_utc) if p == "TOTAL"}
    YY = [str(y) for y in range(2010, 2025)]

    def cp(g_, p, y):
        return CP.get((g_, p, y), 0.0)

    rows = [row(T, f"eurostat_coal_imp:{g_}:{p}", "imports", f"{y}-01-01T00:00:00Z", CP[(g_, p, y)], f"{EUN[g_]}: hard coal imports from {p}, {y} (t)", f"{g_} {p} {y}")
            for (g_, p, y) in sorted(CP) if (g_ in EU or g_ == "EU27_2020") and p in ("TOTAL", "US", "RU") and y in YY]
    SH = {(c, y): 100 * cp(c, "US", y) / cp(c, "TOTAL", y) for (c, y) in CH if cp(c, "TOTAL", y) > 0}
    f = answer("q1423", QT["q1423"], "", [], [r for r in rows if r["entity"].split(":")[2] in ("TOTAL", "US")], [T],
               "Eurostat's hard coal imports by partner (nrg_ti_sff), tonnes; the share from the United States of imports from all partners, among countries whose "
               "imports are above zero; Eurostat writes no row where nothing came, read here as none. A country counts at a tenth or more. Eurostat records the partner "
               "as each country reports it (origin or consignment), so coal shipped through another port may be counted there.")
    eucnt("q1423", f, SH, YY, lambda v: v >= 10, ("2014", "2024"))
    for y in ("2014", "2021", "2024"):
        set_("q1423", f, f"eu27_share_{y}", 100 * cp("EU27_2020", "US", y) / cp("EU27_2020", "TOTAL", y))
        set_("q1423", f, f"eu27_us_t_{y}", cp("EU27_2020", "US", y)); set_("q1423", f, f"eu27_total_t_{y}", cp("EU27_2020", "TOTAL", y))
    A["q1423"]["sentence"] = (f"American coal was a tenth or more of hard coal imports in {f['count_2024']} EU countries in 2024, against {f['count_2014']} in 2014; "
                              f"across the EU it was {f['eu27_share_2024']:.1f}% of imports ({f['eu27_us_t_2024'] / 1e6:.1f} of {f['eu27_total_t_2024'] / 1e6:.1f} "
                              f"million tonnes), against {f['eu27_share_2014']:.1f}% in 2014 and {f['eu27_share_2021']:.1f}% in 2021.")

    RU = {(c, y): cp(c, "RU", y) for (c, y) in CH}
    f = answer("q1424", QT["q1424"], "", [], [r for r in rows if r["entity"].split(":")[2] in ("TOTAL", "RU")], [T],
               "Eurostat's hard coal imports from Russia (partner RU), tonnes, among countries reporting any hard coal imports that year (a row for all partners); "
               "a country counts with any tonnes from Russia. Eurostat records the partner as each country reports it (origin or consignment).")
    eucnt("q1424", f, RU, YY, lambda v: v > 0, ("2021", "2022", "2023", "2024"))
    for y in ("2021", "2022", "2023", "2024"):
        set_("q1424", f, f"eu27_ru_t_{y}", cp("EU27_2020", "RU", y)); set_("q1424", f, f"eu27_ru_share_{y}", 100 * cp("EU27_2020", "RU", y) / cp("EU27_2020", "TOTAL", y))
    A["q1424"]["sentence"] = (f"Hard coal from Russia reached {f['count_2024']} EU countries in 2024 ({nms(f['list_2024'], EUN)}), against {f['count_2021']} in 2021 and "
                              f"{f['count_2023']} in 2023; the EU took {f['eu27_ru_t_2024'] / 1e6:.2f} million tonnes from Russia, {f['eu27_ru_share_2024']:.1f}% "
                              f"of its hard coal imports, against {f['eu27_ru_t_2021'] / 1e6:.1f} million tonnes ({f['eu27_ru_share_2021']:.1f}%) in 2021.")

    T = "eurostat_electricity_capacity_annual"
    d = read(T, usecols=["variable", "ts_utc", "value", "x_geo_code", "x_siec"]); d = S(d, ["variable", "ts_utc", "x_geo_code", "x_siec"]); d["v"] = num(d.value)
    d = d[(d.variable == "net_capacity_total") & d.x_siec.isin(["RA420", "CF"]) & d.v.notna()]
    SOL = {(g_, t[:4]): float(v) for g_, t, v, s_ in zip(d.x_geo_code, d.ts_utc, d.v, d.x_siec) if s_ == "RA420"}
    CF = {(g_, t[:4]): float(v) for g_, t, v, s_ in zip(d.x_geo_code, d.ts_utc, d.v, d.x_siec) if s_ == "CF"}
    YY = [str(y) for y in range(2010, 2025)]
    # Each country's solar rows are written for the years the sentence and the posts use only, 2019, 2023 and 2024 (chain 900, 17 December 2026: a run of
    # Belgium's and of Germany's matched an internal table's series); every year's count still reads every country from the table, and list_<year> names
    # the countries counted, so the rows can be recounted without them. The EU's total is written for every year.
    rows = (eurows(T, "eurostat_epc:{g}:RA420", "net_capacity_total", SOL, [(g_, y) for g_ in EU + ["EU27_2020"] for y in YY if g_ == "EU27_2020" or y in ("2019", "2023", "2024")],
                   "MW", "solar photovoltaic capacity")
            + eurows(T, "eurostat_epc:{g}:CF", "net_capacity_total", CF, [(g_, y) for g_ in EU + ["EU27_2020"] for y in YY], "MW", "combustible fuels capacity"))
    f = answer("q1425", QT["q1425"], "", [], rows, [T],
               "Eurostat's net maximum capacity (nrg_inf_epc), all operators: solar photovoltaic (RA420) against combustible fuels (CF: plants burning coal, gas, oil, "
               "biomass or waste). Capacity is what a plant can make at full output; solar panels make that only in full sun, so more solar capacity does not mean "
               "more solar electricity. Each country's solar capacity is listed for 2019, 2023 and 2024 only (the EU's for every year); each year's count reads every "
               "country from the same table, and list_<year> names the countries counted.")
    DF = {k: SOL[k] - CF[k] for k in SOL if k in CF}
    eucnt("q1425", f, DF, YY, lambda v: v > 0, YY)
    for y in ("2019", "2024"):
        set_("q1425", f, f"eu27_solar_mw_{y}", SOL[("EU27_2020", y)]); set_("q1425", f, f"eu27_cf_mw_{y}", CF[("EU27_2020", y)])
    A["q1425"]["sentence"] = (f"In 2024 solar panels had more capacity than fuel-burning power plants in {f['count_2024']} of the 27 EU countries "
                              f"({nms(f['list_2024'], EUN)}), against {f['count_2019']} in 2019 ({nms(f['list_2019'], EUN)}); across the EU solar reached "
                              f"{f['eu27_solar_mw_2024'] / 1000:.0f} GW against {f['eu27_cf_mw_2024'] / 1000:.0f} GW of fuel-burning plants, from "
                              f"{f['eu27_solar_mw_2019'] / 1000:.0f} GW against {f['eu27_cf_mw_2019'] / 1000:.0f} GW in 2019.")

    T = "eurostat_electrification_rate_annual"
    ER = eurd(T, ["x_nrg_bal"], lambda x: x.x_nrg_bal == "FC_E")
    YY = [str(y) for y in range(1990, 2024)]
    f = answer("q1426", QT["q1426"], "", [], eurows(T, "eurostat_electrification:{g}:FC_E", "electrification_rate", ER,
                                                    [(g_, y) for g_ in EU + ["EU27_2020"] for y in YY], "percent", "electricity's share of final energy consumption"), [T],
               "Eurostat's rate of electrification (nrg_ind_re), electricity's share of final energy consumption (FC_E): the energy homes, businesses, industry and "
               "transport use, not the fuel burned to make electricity. A country counts at 25% or more. 2023 is Eurostat's newest year in this table.")
    eucnt("q1426", f, ER, YY, lambda v: v >= 25, ("2013", "2023"))
    for y in ("1993", "2013", "2023"):
        set_("q1426", f, f"eu27_rate_{y}", ER[("EU27_2020", y)])
    d23 = {c: ER[(c, "2023")] for c in EU if (c, "2023") in ER}
    set_("q1426", f, "highest_2023", fmax(d23)); set_("q1426", f, "highest_rate_2023", d23[fmax(d23)])
    set_("q1426", f, "lowest_2023", fmin(d23)); set_("q1426", f, "lowest_rate_2023", d23[fmin(d23)])
    A["q1426"]["sentence"] = (f"Electricity was a quarter or more of the energy end users consumed in {f['count_2023']} of the 27 EU countries in 2023, against "
                              f"{f['count_2013']} in 2013; across the EU it was {f['eu27_rate_2023']:.1f}%, against {f['eu27_rate_2013']:.1f}% in 2013, from "
                              f"{EUN[f['highest_2023']]}'s {f['highest_rate_2023']:.1f}% to {EUN[f['lowest_2023']]}'s {f['lowest_rate_2023']:.1f}%.")

    T = "eurostat_industry_electricity_annual"
    IE = eurd(T, ["x_nace_r2"], lambda x: x.x_nace_r2 == "TOTAL")
    held = [c for c in EU if (c, "2019") in IE and (c, "2024") in IE]
    f = answer("q1427", QT["q1427"], "", [], eurows(T, "eurostat_industry_electricity:{g}:TOTAL", "electricity_consumption", IE,
                                                    [(g_, y) for g_ in EU for y in ("2019", "2024")], "MWh", "industry's electricity consumption"), [T],
               "Eurostat's energy consumption in industry by activity (nrg_d_indq_n), electricity, all activities (TOTAL), MWh; countries reporting both 2019 and "
               "2024. Only 11 of the 27 report both, and the table holds no EU total for this line, so the 11 are summed; the count says nothing of the EU as a whole.")
    hit = sorted(c for c in held if IE[(c, "2024")] < IE[(c, "2019")])
    set_("q1427", f, "held", len(held)); set_("q1427", f, "count_lower", len(hit)); set_("q1427", f, "list_lower", " ".join(hit))
    ch_ = {c: pc(IE[(c, "2024")], IE[(c, "2019")]) for c in held}
    set_("q1427", f, "largest_fall", fmin(ch_)); set_("q1427", f, "largest_fall_pct", ch_[fmin(ch_)])
    for y in ("2019", "2024"):
        set_("q1427", f, f"held_sum_mwh_{y}", sum(IE[(c, y)] for c in held))
    set_("q1427", f, "held_sum_change_pct", pc(f["held_sum_mwh_2024"], f["held_sum_mwh_2019"]))
    A["q1427"]["careful"] += f" The 11: {lst_(EUN[c] for c in held)}."
    A["q1427"]["sentence"] = (f"Industry used less electricity in 2024 than in 2019 in {f['count_lower']} of the {f['held']} EU countries reporting both years "
                              f"({nms(f['list_lower'], EUN)}); together the {f['held']} used {-f['held_sum_change_pct']:.1f}% less, and "
                              f"{EUN[f['largest_fall']]}'s industry {-f['largest_fall_pct']:.0f}% less.")

    # ================= BV2. America's states, the newest year
    T = "eia_state_source_disposition_annual"
    d = read(T, usecols=SER); d = S(d, ["entity", "variable", "ts_utc"]); d["v"] = num(d.value); d = d[d.v.notna()]
    d["s"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    W = d.pivot_table(index=["s", "y"], columns="variable", values="v", aggfunc="first")
    parts = ["total_elect_indust", "direct_use", "total_international_exports", "estimated_losses", "net_interstate_trade", "unaccounted"]
    x = d[(d.variable == "net_interstate_trade") & d.s.isin(ST51)]
    NIT = {(s_, y): float(v) for s_, y, v in zip(x.s, x.y, x.v)}
    rows = [row(T, f"eia_state_disposition:{s_}", "net_interstate_trade", f"{y}-01-01T00:00:00Z", v, f"{NAMES[s_]}: net interstate trade, {y} (MWh; negative is a net inflow)",
                f"{s_} {y}") for (s_, y), v in sorted(NIT.items())]
    f = answer("q1428", QT["q1428"], "", [], rows, [T],
               "EIA's state electricity profiles, supply and disposition: net interstate trade, the electricity a state sends to other states less what it takes "
               "from them, as EIA derives it (what is left of the state's supply after its sales, direct use, exports abroad and losses). Negative is a state "
               "taking in more than it sends out. The 50 states and DC. EIA's lines add to its total disposition in every state from 2007; before 2007 they do "
               "not, and the 2004 count rests on EIA's net figure as given.")
    tested = {"before_2007": 0, "from_2007": 0}; off = {"before_2007": 0, "from_2007": 0}
    for (s_, y), r in W.iterrows():
        if s_ in ST51 and pd.notna(r.get("total_disposition")):
            e = "from_2007" if y >= "2007" else "before_2007"
            tested[e] += 1
            tot = float(r["total_disposition"])
            off[e] += abs(sum(float(r[p]) if p in r.index and pd.notna(r[p]) else 0.0 for p in parts) - tot) > 1e-6 * max(1.0, tot) + 1
    for e in ("before_2007", "from_2007"):
        set_("q1428", f, f"identity_tested_{e}", tested[e]); set_("q1428", f, f"identity_off_{e}", off[e])
    counts_("q1428", f, NIT, [str(y) for y in range(1990, 2025)], 0, high=False)
    n24 = {s_: NIT[(s_, "2024")] for s_ in ST51 if (s_, "2024") in NIT}
    set_("q1428", f, "top_taker_2024", fmin(n24)); set_("q1428", f, "top_taker_mwh_2024", n24[fmin(n24)])
    set_("q1428", f, "top_sender_2024", fmax(n24)); set_("q1428", f, "top_sender_mwh_2024", n24[fmax(n24)])
    A["q1428"]["sentence"] = (f"{f['count_2024']} of the 50 states and DC took in more electricity from other states than they sent out in 2024, against "
                              f"{f['count_2014']} in 2014 and {f['count_2004']} in 2004; {NAMES[f['top_taker_2024']]} took in the most, "
                              f"{-f['top_taker_mwh_2024'] / 1e6:.1f} TWh net, and {NAMES[f['top_sender_2024']]} sent out the most, {f['top_sender_mwh_2024'] / 1e6:.1f} TWh.")

    T = "eia_seds_industrial_annual"
    d = read(T, usecols=SER + ["x_series"]); d = S(d, ["entity", "ts_utc", "x_series"]); d["v"] = num(d.value)
    d = d[(d.x_series == "TEICD") & d.v.notna()]
    PR = {(e.split(":")[2], t[:4]): float(v) for e, t, v in zip(d.entity, d.ts_utc, d.v)}
    rows = [row(T, f"eia_seds_ind:TEICD:{s_}", "price", f"{y}-01-01T00:00:00Z", v, f"{NAMES.get(s_, 'the US')}: industry's average price of energy, {y} (USD a million Btu)",
                f"{s_} {y}") for (s_, y), v in sorted(PR.items()) if y in ("2014", "2022", "2024")]
    f = answer("q1429", QT["q1429"], "", [], rows, [T],
               "EIA's State Energy Data System, the industrial sector's average price of all the energy it buys (TEICD), dollars a million Btu, nominal, not adjusted "
               "for inflation. A state's average moves with its mix of fuels (gas, electricity, oil, coal) as well as their prices.")
    for base in ("2014", "2022"):
        held = [s_ for s_ in ST51 if (s_, base) in PR and (s_, "2024") in PR]
        hit = sorted(s_ for s_ in held if PR[(s_, "2024")] > PR[(s_, base)])
        set_("q1429", f, f"held_vs_{base}", len(held)); set_("q1429", f, f"count_higher_vs_{base}", len(hit)); set_("q1429", f, f"list_higher_vs_{base}", " ".join(hit))
    for y in ("2014", "2022", "2024"):
        set_("q1429", f, f"us_price_{y}", PR[("US", y)])
    d24 = {s_: PR[(s_, "2024")] for s_ in ST51 if (s_, "2024") in PR}
    set_("q1429", f, "highest_2024", fmax(d24)); set_("q1429", f, "highest_price_2024", d24[fmax(d24)])
    set_("q1429", f, "lowest_2024", fmin(d24)); set_("q1429", f, "lowest_price_2024", d24[fmin(d24)])
    A["q1429"]["sentence"] = (f"Industry paid more a million Btu for its energy in 2024 than in 2014 in {f['count_higher_vs_2014']} of the 50 states and DC, but more "
                              f"than in 2022 in only {f['count_higher_vs_2022']} ({nms(f['list_higher_vs_2022'])}); the US average was ${f['us_price_2024']:.2f}, "
                              f"against ${f['us_price_2014']:.2f} in 2014 and ${f['us_price_2022']:.2f} in 2022, in dollars of each year.")

    T = "eia_coal_prices_annual"
    d = read(T, usecols=SER); d = S(d, ["entity", "ts_utc"]); d["v"] = num(d.value); d = d[d.v.notna()]
    d["a"] = d.entity.str.split(":").str[1]; d["m"] = d.entity.str.split(":").str[2]
    d = d[(d.m == "TOT") & (d.a.isin(ST51) | (d.a == "US"))]
    CPR = {(a_, t[:4]): float(v) for a_, t, v in zip(d.a, d.ts_utc, d.v)}
    rows = [row(T, f"eia_coal_price:{a_}:TOT", "price", f"{y}-01-01T00:00:00Z", v, f"{NAMES.get(a_, 'the US')}: coal's average sales price, {y} (USD a short ton)", f"{a_} {y}")
            for (a_, y), v in sorted(CPR.items())]
    f = answer("q1430", QT["q1430"], "", [], rows, [T],
               "EIA's average sales price of coal at the mine, by producing state, open market and captive sales together (TOT), dollars a short ton, nominal; "
               "states with a price in both 2014 and 2024 (EIA withholds some). A state's price moves with the kinds of coal it mines and how it sells them, not only "
               "with the market.")
    held = [s_ for s_ in ST51 if (s_, "2014") in CPR and (s_, "2024") in CPR]
    hit = sorted(s_ for s_ in held if CPR[(s_, "2024")] > CPR[(s_, "2014")])
    set_("q1430", f, "held", len(held)); set_("q1430", f, "count_higher", len(hit)); set_("q1430", f, "list_higher", " ".join(hit))
    set_("q1430", f, "held_2024", sum(1 for s_ in ST51 if (s_, "2024") in CPR))
    for y in [str(y) for y in range(2001, 2025)]:
        if ("US", y) in CPR:
            set_("q1430", f, f"us_price_{y}", CPR[("US", y)])
    ch_ = {s_: pc(CPR[(s_, "2024")], CPR[(s_, "2014")]) for s_ in held}
    set_("q1430", f, "largest_rise", fmax(ch_)); set_("q1430", f, "largest_rise_pct", ch_[fmax(ch_)])
    set_("q1430", f, "largest_fall", fmin(ch_)); set_("q1430", f, "largest_fall_pct", ch_[fmin(ch_)])
    A["q1430"]["sentence"] = (f"Coal sold at the mine for more in 2024 than in 2014 in {f['count_higher']} of the {f['held']} coal-producing states with a price for both "
                              f"years; the US average was ${f['us_price_2024']:.2f} a short ton against ${f['us_price_2014']:.2f}, and "
                              f"{NAMES[f['largest_rise']]}'s rose most, by {f['largest_rise_pct']:.0f}%.")

    T = "eia_state_to_state_capacity"
    G = read(T, usecols=["entity", "ts_utc", "value", "x_state_from", "x_state_to"]); G = S(G, ["entity", "ts_utc", "x_state_from", "x_state_to"]); G["v"] = num(G.value)
    G = G[G.v.notna()].copy(); G["y"] = G.ts_utc.str[:4]
    G["a"] = G.x_state_from.map(N2C); G["b"] = G.x_state_to.map(N2C)
    I = G[G.a.isin(ST51) & G.b.isin(ST51) & (G.x_state_from != G.x_state_to)]
    INTO = I.groupby(["b", "y"]).v.sum()
    rows = [row(T, e, "capacity", f"{y}-01-01T00:00:00Z", v, f"{a_} to {b_}, {y} (bcf/d)", f"{N2C[b_]} {y}")
            for e, a_, b_, y, v in zip(I.entity, I.x_state_from, I.x_state_to, I.y, I.v) if y in ("2015", "2025")]
    f = answer("q1431", QT["q1431"], "", [], rows, [T],
               "EIA's state-to-state capacity of natural gas pipelines, each pipeline's capacity where it crosses a state border, billion cubic feet a day, summed by "
               "the receiving state; borders between two US states (DC among them) only, Canada, Mexico and the Gulf left out. Capacity is what the pipes can carry, "
               "not what flowed; gas passing through a state is counted at each border it crosses, so the total over all borders is not the country's capacity.")
    st = sorted(s_ for s_ in set(I.b) if (s_, "2015") in INTO.index or (s_, "2025") in INTO.index)
    gv = lambda s_, y: float(INTO[(s_, y)]) if (s_, y) in INTO.index else 0.0
    hit = sorted(s_ for s_ in st if gv(s_, "2025") > gv(s_, "2015"))
    set_("q1431", f, "held", len(st)); set_("q1431", f, "count_more", len(hit)); set_("q1431", f, "list_more", " ".join(hit))
    set_("q1431", f, "count_less", sum(1 for s_ in st if gv(s_, "2025") < gv(s_, "2015")))
    for y in ("2015", "2025"):
        set_("q1431", f, f"all_bcfd_{y}", float(I[I.y == y].v.sum()))
    ch_ = {s_: gv(s_, "2025") - gv(s_, "2015") for s_ in st}
    set_("q1431", f, "largest_gain", fmax(ch_)); set_("q1431", f, "largest_gain_bcfd", ch_[fmax(ch_)])
    A["q1431"]["sentence"] = (f"Pipelines could carry more natural gas in from neighbouring states in 2025 than in 2015 into {f['count_more']} of the "
                              f"{f['held']} states with a border crossing, and less into {f['count_less']}; {NAMES[f['largest_gain']]} gained the most, "
                              f"{f['largest_gain_bcfd']:.1f} billion cubic feet a day.")

    M = G[(G.x_state_to == "Mexico") & (G.v > 0)]
    MC = M.groupby("y").v.agg(["size", "sum"])
    rows = [row(T, e, "capacity", f"{y}-01-01T00:00:00Z", v, f"{a_} to Mexico, {y} (bcf/d)", f"{a_} {y}") for e, a_, y, v in zip(M.entity, M.x_state_from, M.y, M.v)]
    f = answer("q1432", QT["q1432"], "", [], rows, [T],
               "EIA's state-to-state capacity of natural gas pipelines, the crossings whose receiving end is Mexico with capacity above zero, billion cubic feet a day. "
               "Capacity is what the pipes can carry, not what flowed; EIA's issue of January 2026 gives each year's capacity to 2025.")
    for y, r in MC.iterrows():
        set_("q1432", f, f"crossings_{y}", int(r["size"])); set_("q1432", f, f"bcfd_{y}", float(r["sum"]))
    set_("q1432", f, "first_year", min(MC.index))
    set_("q1432", f, "from_2025", " ".join(sorted(set(M[M.y == "2025"].x_state_from)))); set_("q1432", f, "from_2015", " ".join(sorted(set(M[M.y == "2015"].x_state_from))))
    A["q1432"]["sentence"] = (f"Pipelines could carry natural gas from the US into Mexico at {f['crossings_2025']} border crossings in 2025, against "
                              f"{f['crossings_2015']} in 2015, with room for {f['bcfd_2025']:.1f} billion cubic feet a day against {f['bcfd_2015']:.1f} billion; "
                              f"all of them from {lst_(f['from_2025'].split())}.")

    T = "eia861_short_form"
    d = read(T, usecols=["ts_utc", "x_utility_number", "x_time_based_programs"]); d = S(d, ["ts_utc", "x_utility_number", "x_time_based_programs"]); d["y"] = d.ts_utc.str[:4]
    U = d.groupby("y").x_utility_number.nunique(); TB = d[d.x_time_based_programs == "Y"].groupby("y").x_utility_number.nunique()
    rows = [row(T, "eia861_sf:all", "utilities", f"{y}-01-01T00:00:00Z", int(U[y]), f"short-form utilities, {y}", y) for y in U.index] + \
           [row(T, "eia861_sf:time_based", "utilities", f"{y}-01-01T00:00:00Z", int(TB.get(y, 0)), f"short-form utilities offering time-based programs, {y}", y) for y in U.index]
    f = answer("q1433", QT["q1433"], "", [], rows, [T],
               "EIA's Form 861 short form, filed by the smaller utilities (most of them cooperatives and city utilities): utilities, by EIA's number, marking "
               "time-based programs (such as time-of-use or peak-time rates) as offered, against all short-form utilities that year. EIA gives no short-form file "
               "for 2019; the larger utilities file the long form and are not here.")
    for y in U.index:
        set_("q1433", f, f"utilities_{y}", int(U[y])); set_("q1433", f, f"time_based_{y}", int(TB.get(y, 0)))
        set_("q1433", f, f"share_{y}", 100 * int(TB.get(y, 0)) / int(U[y]))
    A["q1433"]["sentence"] = (f"{f['time_based_2025']} of the {f['utilities_2025']:,} small utilities filing EIA's short form offered a time-based rate in 2025 "
                              f"({f['share_2025']:.1f}%), against {f['time_based_2015']} of {f['utilities_2015']:,} in 2015 ({f['share_2015']:.1f}%).")

    T = "interconnection_agreements_by_grid"
    d = read(T, usecols=SER); d = S(d, ["entity", "variable", "ts_utc"]); d["v"] = num(d.value); d = d[d.v.notna()]
    d["g"] = d.entity.str.split(":").str[1]; d["fu"] = d.entity.str.split(":").str[2].fillna("")
    f = answer("q1434", QT["q1434"],
               "Refused: the table (interconnection_agreements_by_grid) gives the megawatts signed in each year of agreement only for a grid as a whole, never for a "
               "fuel; by fuel it holds only the megawatts signed in all years together at the end of 2025, so no year's batteries can be set against that year's solar.",
               [], [], [T], "", status="refused")
    CUM = d[(d.variable == "mw_signed") & (d.fu != "")].groupby(["g", "fu"]).v.sum()
    if len(d[(d.variable == "mw_signed_in_year") & (d.fu != "")]):
        set_("q1434", f, "fuel_rows_in_year", True)
    cg = lambda g_, fu: float(CUM[(g_, fu)]) if (g_, fu) in CUM.index else 0.0
    gh = [k for k in GRIDS9 if k in set(CUM.index.get_level_values(0))]
    hit = sorted(k for k in gh if cg(k, "battery") > cg(k, "solar"))
    set_("q1434", f, "grids_held", len(gh)); set_("q1434", f, "count_battery_over_solar_cum", len(hit)); set_("q1434", f, "list_battery_over_solar_cum", " ".join(hit))
    set_("q1434", f, "us_battery_mw_cum", cg("us", "battery")); set_("q1434", f, "us_solar_mw_cum", cg("us", "solar"))
    set_("q1434", f, "us_solar_battery_mw_cum", cg("us", "solar_battery"))
    YR = {t[:4]: float(v) for t, v in zip(d[(d.variable == "mw_signed_in_year") & (d.g == "us") & (d.fu == "")].ts_utc, d[(d.variable == "mw_signed_in_year") & (d.g == "us") & (d.fu == "")].v)}
    for y in ("2020", "2025"):
        set_("q1434", f, f"us_mw_signed_in_year_{y}", YR[y])
    CSVROWS["q1434"] = [row(T, f"interconnection_agreements:{g_}:{fu}", "mw_signed", "2025-01-01T00:00:00Z", cg(g_, fu), f"{g_}: {fu}, MW signed by the end of 2025",
                            f"{g_} {fu}") for g_ in GRIDS9 + ["us"] for fu in ("battery", "solar", "solar_battery") if (g_, fu) in CUM.index]
    A["q1434"]["sentence"] += (f" What it holds instead: by the end of 2025 batteries alone had signed more megawatts in all than solar alone in "
                               f"{f['count_battery_over_solar_cum']} of the {f['grids_held']} grids ({lst_(GN[k] for k in hit)}); across the US "
                               f"{f['us_battery_mw_cum'] / 1000:.1f} GW of batteries against {f['us_solar_mw_cum'] / 1000:.1f} GW of solar, and "
                               f"{f['us_solar_battery_mw_cum'] / 1000:.1f} GW of solar with batteries.")

    # ================= BV3. Neighbours
    T = "desnz_regional_renewable_capacity_annual"
    d = read(T, usecols=SER); d = S(d, ["entity", "ts_utc"]); d["v"] = num(d.value); d = d[d.v.notna()]
    d["r"] = d.entity.str.split(":").str[1]; d["t"] = d.entity.str.split(":").str[2]
    d = d[d.t == "total"]
    UK = {(r_, t[:4]): float(v) for r_, t, v in zip(d.r, d.ts_utc, d.v)}
    rows = [row(T, f"desnz_rc:{r_}:total", "capacity", f"{y}-01-01T00:00:00Z", UK[(r_, y)], f"{UKN[r_]}: renewable capacity at the end of {y} (MW)", f"{r_} {y}")
            for r_ in UKREG + ["uk"] for y in ("2015", "2025") if (r_, y) in UK]
    f = answer("q1435", QT["q1435"], "", [], rows, [T],
               "DESNZ's Regional Renewable Statistics, renewable capacity at 31 December, all technologies, the nine English regions, Scotland, Wales and Northern "
               "Ireland. Offshore wind farms are counted in the region DESNZ assigns them to, so a coastal region's figure includes turbines at sea.")
    held = [r_ for r_ in UKREG if (r_, "2015") in UK and (r_, "2025") in UK]
    rat = {r_: UK[(r_, "2025")] / UK[(r_, "2015")] for r_ in held}
    hit = sorted(r_ for r_ in held if rat[r_] >= 2)
    set_("q1435", f, "held", len(held)); set_("q1435", f, "count_doubled", len(hit)); set_("q1435", f, "list_doubled", " ".join(hit))
    set_("q1435", f, "highest_ratio", fmax(rat)); set_("q1435", f, "highest_ratio_x", rat[fmax(rat)])
    set_("q1435", f, "lowest_ratio", fmin(rat)); set_("q1435", f, "lowest_ratio_x", rat[fmin(rat)])
    for y in ("2015", "2025"):
        set_("q1435", f, f"uk_mw_{y}", UK[("uk", y)]); set_("q1435", f, f"scotland_mw_{y}", UK[("scotland", y)])
    A["q1435"]["sentence"] = (f"Renewable capacity at least doubled from the end of 2015 to the end of 2025 in {f['count_doubled']} of the UK's {f['held']} regions "
                              f"and nations, most in {UKN[f['highest_ratio']]} ({f['highest_ratio_x']:.1f} times) and least in {UKN[f['lowest_ratio']]} "
                              f"({f['lowest_ratio_x']:.1f} times); the UK's grew from {f['uk_mw_2015'] / 1000:.1f} GW to {f['uk_mw_2025'] / 1000:.1f} GW.")

    T = "statcan_energy_balance_annual"
    d = read(T, usecols=SER); d = S(d, ["entity", "variable", "ts_utc"]); d["v"] = num(d.value)
    d = d[(d.variable == "residential") & d.entity.str.endswith(":natural_gas") & d.v.notna()]
    CN = {(e.split(":")[1], t[:4]): float(v) for e, t, v in zip(d.entity, d.ts_utc, d.v)}
    rows = [row(T, f"statcan_eb:{p}:natural_gas", "residential", f"{y}-01-01T00:00:00Z", CN[(p, y)], f"{PROV[p]}: homes' natural gas, {y} (MWh)", f"{p} {y}")
            for p in PROV10 + ["ca"] for y in ("2014", "2024") if (p, y) in CN]
    f = answer("q1436", QT["q1436"], "", [], rows, [T],
               "Statistics Canada's supply and demand of energy (table 25-10-0029-01), natural gas used by households (the residential line), MWh (StatCan's "
               "terajoules converted); the ten provinces with figures for both 2014 and 2024 (StatCan suppresses some for confidentiality). Homes' gas use moves with "
               "the winter's cold.")
    held = [p for p in PROV10 if (p, "2014") in CN and (p, "2024") in CN]
    hit = sorted(p for p in held if CN[(p, "2024")] < CN[(p, "2014")])
    set_("q1436", f, "held", len(held)); set_("q1436", f, "count_lower", len(hit)); set_("q1436", f, "list_lower", " ".join(hit))
    set_("q1436", f, "not_held", " ".join(p for p in PROV10 if p not in held))
    for y in ("2014", "2024"):
        set_("q1436", f, f"canada_mwh_{y}", CN[("ca", y)])
    set_("q1436", f, "canada_change_pct", pc(CN[("ca", "2024")], CN[("ca", "2014")]))
    A["q1436"]["sentence"] = (f"Homes used less natural gas in 2024 than in 2014 in {f['count_lower']} of the {f['held']} provinces with figures for both years "
                              f"({nms(f['list_lower'], PROV)}); across Canada homes used {-f['canada_change_pct']:.1f}% less.")

    # ================= BV4. The grid this autumn and this December
    T = "region_weather_hourly"
    parts_ = []
    for chk in read(T, usecols=SER, chunks=True):
        parts_.append(chk[chk.ts_utc.str[5:7] == "10"])
    d = pd.concat(parts_); d = S(d, ["entity", "ts_utc"]); d["v"] = num(d.value); d = d[d.v.notna()]
    d["g"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    OC = d.groupby(["g", "y"]).v.agg(["sum", "size"])
    OM = {k: float(r["sum"] / r["size"]) for k, r in OC.iterrows() if r["size"] >= 0.9 * 744}
    rows = [row(T, f"eia930:{g_}", "temperature_f", f"{y}-10-01T00:00:00Z", v, f"{RGN[g_]}: mean temperature over October's held hours, {y} (F)", f"{g_} {y}")
            for (g_, y), v in sorted(OM.items())]
    f = answer("q1437", QT["q1437"], "", [], rows, [T],
               "The ERW's hourly temperature of each EIA region, its weather stations weighted by county population, October by UTC hour; an hour is written only "
               "when every station of the region reports, so a region's October is held only with 90% of its 744 hours or more. October 2026 is held for only 5 of "
               "the 13 regions; the other 8 are not counted either way.")
    hit = []; w25 = []
    for g_ in REG13:
        if (g_, "2026") not in OM:
            continue
        past = [OM[(g_, str(y))] for y in range(2018, 2026) if (g_, str(y)) in OM]
        set_("q1437", f, f"oct_mean_2026_{g_}", OM[(g_, "2026")]); set_("q1437", f, f"past_octobers_{g_}", len(past))
        if past and OM[(g_, "2026")] > max(past):
            hit.append(g_)
        if (g_, "2025") in OM and OM[(g_, "2026")] > OM[(g_, "2025")]:
            w25.append(g_)
    set_("q1437", f, "held", sum(1 for g_ in REG13 if (g_, "2026") in OM)); set_("q1437", f, "count_warmest", len(hit)); set_("q1437", f, "list_warmest", " ".join(hit))
    set_("q1437", f, "count_warmer_than_2025", len(w25))
    set_("q1437", f, "hours_2026_min", int(min(OC.loc[(g_, "2026"), "size"] for g_ in REG13 if (g_, "2026") in OC.index)))
    A["q1437"]["sentence"] = (f"October 2026 was warmer than every October from 2018 in {f['count_warmest']} of the {f['held']} regions whose temperature record holds "
                              f"the month ({nms(f['list_warmest'], RGN)}), and warmer than October 2025 in {f['count_warmer_than_2025']}; the other "
                              f"{13 - f['held']} regions' records of October 2026 have too many gaps to count.")

    T = "eia930_daily_demand"
    d = read(T, usecols=SER); d = S(d, ["entity", "ts_utc"]); d["v"] = num(d.value); d["g"] = d.entity.str.split(":").str[1]
    d = d[d.g.isin(REG13 + ["US48"]) & (d.ts_utc.str[5:7] == "12") & (d.ts_utc.str[8:10] <= "14") & d.v.notna()].copy(); d["y"] = d.ts_utc.str[:4]
    DD = d.groupby(["g", "y"]).v.agg(["sum", "size"])
    OK = {k: float(r["sum"]) for k, r in DD.iterrows() if r["size"] == 14}
    rows = [row(T, f"eia930:{g_}", "demand_mwh", f"{y}-12-01T00:00:00Z", v, f"{RGN[g_]}: demand 1 to 14 December {y} (MWh)", f"{g_} {y}") for (g_, y), v in sorted(OK.items())]
    f = answer("q1438", QT["q1438"], "", [], rows, [T],
               "EIA-930's daily demand of each of its 13 regions and the lower 48, MWh, EIA's Eastern days 1 to 14 December; a year counts only with all 14 days. "
               "December's demand moves with the cold: a mild or a cold fortnight decides most of the change, not a trend.")
    for b in ("2025", "2019"):
        held = [g_ for g_ in REG13 if (g_, "2026") in OK and (g_, b) in OK]
        hit = sorted(g_ for g_ in held if OK[(g_, "2026")] > OK[(g_, b)])
        set_("q1438", f, f"held_vs_{b}", len(held)); set_("q1438", f, f"count_higher_vs_{b}", len(hit)); set_("q1438", f, f"list_higher_vs_{b}", " ".join(hit))
        set_("q1438", f, f"us48_change_pct_vs_{b}", pc(OK[("US48", "2026")], OK[("US48", b)]))
    for y in [str(y) for y in range(2019, 2027)]:
        if ("US48", y) in OK:
            set_("q1438", f, f"us48_mwh_{y}", OK[("US48", y)])
    ch_ = {g_: pc(OK[(g_, "2026")], OK[(g_, "2025")]) for g_ in REG13 if (g_, "2026") in OK and (g_, "2025") in OK}
    set_("q1438", f, "largest_rise", fmax(ch_)); set_("q1438", f, "largest_rise_pct", ch_[fmax(ch_)])
    set_("q1438", f, "largest_fall", fmin(ch_)); set_("q1438", f, "largest_fall_pct", ch_[fmin(ch_)])
    A["q1438"]["sentence"] = (f"From 1 to 14 December 2026 the grid's customers used more electricity than in the same days of 2025 in {f['count_higher_vs_2025']} of "
                              f"EIA's 13 regions ({nms(f['list_higher_vs_2025'], RGN)}), but more than in 2019 in {f['count_higher_vs_2019']}; the lower 48 used "
                              f"{-f['us48_change_pct_vs_2025']:.1f}% less than in 2025 and {f['us48_change_pct_vs_2019']:.1f}% more than in 2019.")

    T = "eia930_forecast_error_daily"
    d = read(T, usecols=["entity", "ts_utc", "value", "x_level"]); d = S(d, ["entity", "ts_utc", "x_level"]); d["v"] = num(d.value); d["g"] = d.entity.str.split(":").str[1]
    d = d[(d.x_level == "region") & d.g.isin(REG13) & (d.ts_utc.str[5:7] == "12") & (d.ts_utc.str[8:10] <= "14") & d.v.notna()].copy(); d["y"] = d.ts_utc.str[:4]
    rows = [row(T, e, "demand_forecast_ape_pct", t, v, f"{RGN[g_]}: day-ahead forecast's mean absolute miss, {t[:10]} (percent)", f"{g_} {t[:10]}")
            for e, g_, t, v in zip(d.entity, d.g, d.ts_utc, d.v) if t[:4] in ("2025", "2026")]
    f = answer("q1439", QT["q1439"], "", [], rows, [T],
               "The ERW's measure of each EIA region's day-ahead demand forecast (EIA-930's forecast against the demand that came): the mean over the day's hours of "
               "the absolute miss over the demand, percent, local days 1 to 14 December. A region counts with any day at 5% or more. The balancing authorities make "
               "the forecasts; a region's figure sums theirs.")
    MX = d.groupby(["g", "y"]).v.agg(["max", "size"]); BIG = d[d.v >= 5].groupby("y").size()
    for y in [str(y) for y in range(2018, 2027)]:
        g = [x_ for x_ in REG13 if (x_, y) in MX.index]
        hit = sorted(x_ for x_ in g if MX.loc[(x_, y), "max"] >= 5)
        set_("q1439", f, f"held_{y}", len(g)); set_("q1439", f, f"count_{y}", len(hit)); set_("q1439", f, f"days_5pct_{y}", int(BIG.get(y, 0)))
        set_("q1439", f, f"region_days_{y}", int(sum(MX.loc[(x_, y), "size"] for x_ in g)))
        if y in ("2025", "2026"):
            set_("q1439", f, f"list_{y}", " ".join(hit))
    m26 = {x_: float(MX.loc[(x_, "2026"), "max"]) for x_ in REG13 if (x_, "2026") in MX.index}
    set_("q1439", f, "worst_2026", fmax(m26)); set_("q1439", f, "worst_pct_2026", m26[fmax(m26)])
    A["q1439"]["sentence"] = (f"The day-ahead forecast of electricity demand missed by 5% or more on at least one day from 1 to 14 December 2026 in {f['count_2026']} of "
                              f"EIA's 13 regions, as many as in 2025 ({f['count_2025']}); such days numbered {f['days_5pct_2026']} across the regions against "
                              f"{f['days_5pct_2025']} in 2025, and the worst was {RGN[f['worst_2026']]}'s, {f['worst_pct_2026']:.1f}%.")

    T = "eia930_region_fuel_hourly"
    parts_ = []
    for chk in read(T, usecols=SER, chunks=True):
        parts_.append(chk[(chk.ts_utc.str[5:7] == "12") & (chk.ts_utc.str[8:10] <= "15") & chk.variable.isin(["net_generation_wind_mw", "net_generation_coal_mw"])])
    d = pd.concat(parts_); d = S(d, ["entity", "variable", "ts_utc"]); d["v"] = num(d.value); d = d[d.v.notna()].copy()
    d["g"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    WS = d[d.variable == "net_generation_wind_mw"].groupby(["g", "y"]).v.sum(); CS = d[d.variable == "net_generation_coal_mw"].groupby(["g", "y"]).v.sum()
    WH = d[d.variable == "net_generation_wind_mw"].groupby(["g", "y"]).ts_utc.nunique()
    wv = lambda g_, y: float(WS[(g_, y)]) if (g_, y) in WS.index else 0.0
    cv = lambda g_, y: float(CS[(g_, y)]) if (g_, y) in CS.index else 0.0
    hv = lambda g_, y: int(WH[(g_, y)]) if (g_, y) in WH.index else 0
    rows = []
    for g_ in REG13:
        for y in [str(y) for y in range(2019, 2027)]:
            rows += [row(T, f"eia930:{g_}", "net_generation_wind_mw", f"{y}-12-01T00:00:00Z", wv(g_, y), f"{RGN[g_]}: wind, 1 to 15 December {y} (MWh)", f"{g_} {y}"),
                     row(T, f"eia930:{g_}", "net_generation_coal_mw", f"{y}-12-01T00:00:00Z", cv(g_, y), f"{RGN[g_]}: coal, 1 to 15 December {y} (MWh)", f"{g_} {y}")]
    f = answer("q1440", QT["q1440"], "", [], rows, [T],
               "EIA-930's net generation of each of EIA's 13 regions by source, hourly, summed over the UTC hours of 1 to 15 December (MWh); a region is held with wind "
               "reported in 90% of the 360 hours or more (in 2026, 11 regions; the two others report too few hours); a source with no row in an hour counts as none. "
               "Wind in any fortnight is weather.")
    for y in [str(y) for y in range(2019, 2027)]:
        g = [x_ for x_ in REG13 if hv(x_, y) >= 0.9 * 360]
        hit = sorted(x_ for x_ in g if wv(x_, y) > cv(x_, y))
        set_("q1440", f, f"held_{y}", len(g)); set_("q1440", f, f"count_{y}", len(hit))
        set_("q1440", f, f"l48_wind_mwh_{y}", sum(wv(x_, y) for x_ in REG13)); set_("q1440", f, f"l48_coal_mwh_{y}", sum(cv(x_, y) for x_ in REG13))
        if y in ("2019", "2025", "2026"):
            set_("q1440", f, f"list_{y}", " ".join(hit))
    set_("q1440", f, "hours_2026_min", min(hv(x_, "2026") for x_ in REG13))
    for y in ("2019", "2025", "2026"):
        for x_ in REG13:
            set_("q1440", f, f"hours_{y}_{x_}", hv(x_, y))
    HP = d.pivot_table(index="ts_utc", columns=["variable", "g"], values="v", aggfunc="first")
    for y in [str(y) for y in range(2019, 2027)]:
        hy = HP[HP.index.str[:4] == y]
        cols = [(vv, x_) for vv in ("net_generation_wind_mw", "net_generation_coal_mw") for x_ in REG13]
        if all(c_ in hy.columns for c_ in cols):
            full = hy[cols].dropna()
        else:
            full = hy.iloc[0:0]
        set_("q1440", f, f"full_hours_{y}", int(len(full)))
        if len(full):
            set_("q1440", f, f"full_wind_gw_{y}", float(full["net_generation_wind_mw"].sum().sum()) / len(full) / 1000)
            set_("q1440", f, f"full_coal_gw_{y}", float(full["net_generation_coal_mw"].sum().sum()) / len(full) / 1000)
    A["q1440"]["careful"] += (f" The lower 48's sums (l48_ figures) are not like for like between years: in 2026 the Carolinas report {f['hours_2026_CAR']} of the 360 hours and "
                              f"the Northwest {f['hours_2026_NW']}, in 2025 Texas {f['hours_2025_TEX']} and California {f['hours_2025_CAL']}. Over the hours in which all "
                              f"13 regions report ({f['full_hours_2026']} in 2026, {f['full_hours_2019']} in 2019), wind averaged {f['full_wind_gw_2026']:.1f} GW "
                              f"against coal's {f['full_coal_gw_2026']:.1f} GW in 2026, and {f['full_wind_gw_2019']:.1f} against {f['full_coal_gw_2019']:.1f} GW in 2019.")
    A["q1440"]["sentence"] = (f"From 1 to 15 December 2026 the wind made more electricity than coal in {f['count_2026']} of the {f['held_2026']} regions held "
                              f"({nms(f['list_2026'], RGN)}), against {f['count_2019']} of {f['held_2019']} in 2019. Across the lower 48 only {f['full_hours_2026']} "
                              f"hours of 2026 have every region reporting: in them wind averaged {f['full_wind_gw_2026']:.1f} GW against coal's "
                              f"{f['full_coal_gw_2026']:.1f} GW, where over the 360 hours of 2019 it was {f['full_wind_gw_2019']:.1f} against {f['full_coal_gw_2019']:.1f} GW.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bv.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBV.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
