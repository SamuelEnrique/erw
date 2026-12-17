"""Chain 920, Part BU, route 1: answer the twenty questions of questions_bu.md (q1401 to q1420) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1401.csv to q1420.csv,
their .py and .do files, and answersBU.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bu.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1401, 1421)]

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
    for l_ in open("C:/Users/Shared/Documents/erw-w3/docs/state/c920/questions_bu.md", encoding="utf-8"):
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


    ST48 = [s for s in ST51 if s not in ("AK", "HI", "DC")]
    Y15 = [str(y) for y in range(2015, 2027)]
    EU = ["AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE",
          "SI", "SK"]
    EUN = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "EE": "Estonia", "EL": "Greece",
           "ES": "Spain", "FI": "Finland", "FR": "France", "HR": "Croatia", "HU": "Hungary", "IE": "Ireland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg",
           "LV": "Latvia", "MT": "Malta", "NL": "the Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia"}
    PROV = {"ab": "Alberta", "bc": "British Columbia", "mb": "Manitoba", "nb": "New Brunswick", "nl": "Newfoundland and Labrador", "ns": "Nova Scotia",
            "nt": "the Northwest Territories", "nu": "Nunavut", "on": "Ontario", "pe": "Prince Edward Island", "qc": "Quebec", "sk": "Saskatchewan", "yt": "Yukon",
            "ca": "Canada"}
    ZONE = {"COAST": "the Coast", "EAST": "the East", "FWEST": "the Far West", "NCENT": "North Central", "NORTH": "the North", "SCENT": "South Central",
            "SOUTH": "the South", "WEST": "the West", "system": "ERCOT as a whole"}
    RGN = {"CAL": "California", "CAR": "the Carolinas", "CENT": "the Central plains", "FLA": "Florida", "MIDA": "the Mid-Atlantic", "MIDW": "the Midwest",
           "NE": "New England", "NW": "the Northwest", "NY": "New York", "SE": "the Southeast", "SW": "the Southwest", "TEN": "Tennessee", "TEX": "Texas",
           "CAN": "Canada", "MEX": "Mexico"}
    WB = {"crude_oil_average": "crude oil (average)", "crude_oil_brent": "Brent crude", "crude_oil_dubai": "Dubai crude", "crude_oil_wti": "WTI crude",
          "coal_australian": "Australian coal", "coal_south_african": "South African coal", "natural_gas_europe": "natural gas in Europe",
          "natural_gas_us": "natural gas in the US", "liquefied_natural_gas_japan": "LNG in Japan"}

    def lst_(xs):
        xs = list(xs)
        return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

    def nms(lst):
        return lst_(NAMES[s] for s in lst.split())

    def mdays(ym):
        return calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1]

    def dwm(monthly, y, mm):
        ks = [f"{y}-{m:02d}" for m in range(1, mm + 1)]
        if not all(k in monthly for k in ks):
            return None
        return sum(monthly[k] * mdays(k) for k in ks) / sum(mdays(k) for k in ks)

    # ================= BU1. The year's weather and the land
    T = "usdm_drought_state_weekly"
    d = read(T, usecols=SER); d = S(d, ["entity", "variable", "ts_utc"]); d["v"] = num(d.value)
    d = d[(d.variable == "d1") & d.v.notna()].copy(); d["s"] = d.entity.str.split(":").str[1]; d["day"] = d.ts_utc.str[:10]
    MAP = {}
    for y in Y15:
        ds = sorted(set(d[d.day.str[:4] == y].day))
        t0 = pd.Timestamp(f"{y}-10-20")
        MAP[y] = sorted(ds, key=lambda x: (abs((pd.Timestamp(x) - t0).days), x))[0]
    sel = d[d.day.isin(MAP.values()) & d.s.isin(ST48)]
    rows = [row(T, e, "d1", t, float(v), f"{NAMES[s]}: percent of the area in moderate drought or worse, map of {t[:10]}", f"{s} {t[:4]}")
            for e, s, t, v in zip(sel.entity, sel.s, sel.ts_utc, sel.v)]
    f = answer("q1401", QT["q1401"], "", [], rows, [T],
               "The U.S. Drought Monitor's category D1 and worse (moderate drought or worse), percent of each of the 48 contiguous states' area, on the map nearest "
               "20 October of each year (a tie to the earlier map). A tenth of a state's land is the line; the Monitor maps conditions, not causes.")
    for y in Y15:
        m = MAP[y]; x = sel[sel.day == m]
        hit = sorted(set(x[x.v >= 10].s))
        set_("q1401", f, f"map_{y}", m); set_("q1401", f, f"held_{y}", int(x.s.nunique())); set_("q1401", f, f"count_{y}", len(hit))
        if y in ("2025", "2026"):
            set_("q1401", f, f"list_{y}", " ".join(hit))
    hi = max(Y15, key=lambda y: (f[f"count_{y}"], y))
    A["q1401"]["sentence"] = (f"On the Drought Monitor's map of 20 October 2026, a tenth or more of the land was in drought (moderate or worse) in "
                              f"{f['count_2026']} of the 48 contiguous states, against {f['count_2025']} on the map of {int(f['map_2025'][8:])} October 2025; "
                              f"from 2015 the count ran {', '.join(str(f[f'count_{y}']) for y in Y15[:-1])} and {f['count_2026']}, the most in {hi}.")

    T = "wfigs_wildfires"
    d = read(T, usecols=["event_date", "x_state", "x_final_acres", "x_incident_size_acres", "x_name"])
    d = S(d, ["event_date", "x_state", "x_name"]); d["a"] = num(d.x_final_acres).fillna(num(d.x_incident_size_acres)); d["s"] = d.x_state.str[3:]
    d["day"] = d.event_date.str[:10]; d["y"] = d.day.str[:4]
    d = d[(d.a >= 10000) & d.s.isin(ST51) & (d.day.str[5:] <= "10-21")].copy()
    rows = [row(T, f"wfigs:{s}:{n}", "acres", f"{dy}T00:00:00Z", float(a), f"{NAMES[s]}: {n}, discovered {dy} (acres)", f"{s} {dy[:4]}")
            for s, n, dy, a in zip(d.s, d.x_name, d.day, d.a)]
    f = answer("q1402", QT["q1402"], "", [], rows, [T],
               "WFIGS's fires of 1,000 acres or more (the National Interagency Fire Center's incident locations): final acres, or the incident's size where no final "
               "acres are given; the state of origin; discovered 1 January to 21 October. 2026's fires may still be counted larger.")
    for y in Y15:
        x = d[d.y == y]
        set_("q1402", f, f"count_{y}", int(x.s.nunique())); set_("q1402", f, f"fires_{y}", int(len(x)))
    set_("q1402", f, "list_2026", " ".join(sorted(set(d[d.y == "2026"].s)))); set_("q1402", f, "list_2025", " ".join(sorted(set(d[d.y == "2025"].s))))
    A["q1402"]["sentence"] = (f"A wildfire of 10,000 acres or more started in {f['count_2026']} states from 1 January to 21 October 2026 ({f['fires_2026']} fires), "
                              f"against {f['count_2025']} in the same days of 2025; from 2015 the count ran {', '.join(str(f[f'count_{y}']) for y in Y15[:-1])} "
                              f"and {f['count_2026']}.")
    assert max(Y15, key=lambda y: (f[f"count_{y}"], y)) == "2026"

    T = "fema_disaster_declarations"
    d = read(T, usecols=["event_type", "event_date", "x_state", "x_disaster_number", "x_incident_type"])
    d = S(d, ["event_type", "event_date", "x_state", "x_disaster_number", "x_incident_type"]); d["day"] = d.event_date.str[:10]; d["y"] = d.day.str[:4]
    d = d[(d.event_type == "major_disaster") & (d.day.str[5:] <= "10-17")].copy()
    st = d[d.x_state.isin(ST51)]
    g = st.drop_duplicates(["x_disaster_number"])
    rows = [row(T, f"fema:{n}", "major_disaster", f"{dy}T00:00:00Z", 1.0, f"{NAMES[s]}: major disaster {n} ({it}), declared {dy}", f"{s} {dy[:4]}")
            for s, n, dy, it in zip(g.x_state, g.x_disaster_number, g.day, g.x_incident_type)]
    f = answer("q1403", QT["q1403"], "", [], rows, [T],
               "FEMA's declarations of type major disaster (OpenFEMA), by the declaration date, 1 January to 17 October; the 50 states and DC; territories and "
               "tribal declarations counted apart. A declaration follows a governor's request and FEMA's review; it is not a measure of the damage.")
    for y in Y15:
        set_("q1403", f, f"count_{y}", int(st[st.y == y].x_state.nunique())); set_("q1403", f, f"declarations_{y}", int(st[st.y == y].x_disaster_number.nunique()))
        set_("q1403", f, f"territories_{y}", int(d[(d.y == y) & ~d.x_state.isin(ST51)].x_state.nunique()))
    s26 = set(st[st.y == "2026"].x_state)
    set_("q1403", f, "list_2026", " ".join(sorted(s26))); set_("q1403", f, "none_2026", " ".join(s for s in ST51 if s not in s26))
    A["q1403"]["sentence"] = (f"The federal government declared a major disaster in {f['count_2026']} states from 1 January to 17 October 2026 "
                              f"({f['declarations_2026']} declarations), against {f['count_2025']} in the same days of 2025; from 2015 the count ran "
                              f"{', '.join(str(f[f'count_{y}']) for y in Y15[:-1])} and {f['count_2026']}.")

    T = "usgs_comcat_earthquakes_south_central"
    d = read(T, usecols=["event_id", "event_date", "x_magnitude", "x_place_state"])
    d = S(d, ["event_id", "event_date", "x_place_state"]); d["m"] = num(d.x_magnitude)
    d = d[(d.m >= 3.0) & d.x_place_state.isin(["Texas", "Oklahoma"])].copy(); d["y"] = d.event_date.str[:4]
    rows = [row(T, e, "magnitude", f"{dt[:10]}T00:00:00Z", float(m), f"{s}: earthquake {e}, magnitude {m}", f"{s} {dt[:4]}")
            for e, dt, m, s in zip(d.event_id, d.event_date, d.m, d.x_place_state)]
    f = answer("q1404", QT["q1404"], "", [], rows, [T],
               "USGS's earthquake catalogue (ComCat), magnitude 3.0 or more, by the state USGS names in the place, by the UTC year; 2026 to 22 October. "
               "The catalogue's networks and magnitude types differ over the years; the table gives no cause.")
    g = d.groupby(["x_place_state", "y"]).size()
    ys = [str(y) for y in range(2010, 2027)]
    for y in ys:
        set_("q1404", f, f"tx_{y}", int(g.get(("Texas", y), 0))); set_("q1404", f, f"ok_{y}", int(g.get(("Oklahoma", y), 0)))
    set_("q1404", f, "count_tx_more_2010_2025", sum(1 for y in ys[:-1] if f[f"tx_{y}"] > f[f"ok_{y}"]))
    set_("q1404", f, "years_tx_more", " ".join(y for y in ys if f[f"tx_{y}"] > f[f"ok_{y}"]))
    oky = max(ys, key=lambda y: (f[f"ok_{y}"], y))
    A["q1404"]["sentence"] = (f"Texas recorded more earthquakes of magnitude 3 or more than Oklahoma in {f['count_tx_more_2010_2025']} of the 16 years from 2010 "
                              f"to 2025, every year from 2020, and again in 2026 to 22 October: {f['tx_2026']} against {f['ok_2026']}. Oklahoma's most was "
                              f"{f[f'ok_{oky}']} in {oky}; Texas had {f['tx_2010']} in 2010.")
    assert f["years_tx_more"] == "2020 2021 2022 2023 2024 2025 2026"

    T = "usgs_streamflow_daily"
    d = read(T, usecols=SER + ["x_plant"]); d = S(d, ["entity", "ts_utc", "x_plant"]); d["v"] = num(d.value)
    d = d[d.v.notna() & (d.ts_utc.str[5:10] <= "10-21")].copy(); d["y"] = d.ts_utc.str[:4]
    g = d.groupby(["x_plant", "y"]).v.agg(["mean", "size"])
    rows = [row(T, f"usgs_gauge:{p}", "discharge_mean", f"{y}-01-01T00:00:00Z", float(r["mean"]), f"below {p}: mean flow 1 January to 21 October {y} (ft3/s)", f"{p} {y}")
            for (p, y), r in g.iterrows()]
    f = answer("q1405", QT["q1405"], "", [], rows, [T],
               "USGS's daily mean discharge at 8 gauges below large hydropower dams, averaged over the days held from 1 January to 21 October; each gauge's 2026 "
               "against the median of its 2015 to 2025 averages. The flow below a dam is what the dam releases, set by its operators and the water above it.")
    hit = []; held = []; none26 = []
    for p in sorted(set(d.x_plant)):
        if (p, "2026") not in g.index:
            none26.append(p); continue
        held.append(p); k = p.replace(" ", "_")
        med = float(pd.Series([g.loc[(p, y), "mean"] for y in Y15[:-1] if (p, y) in g.index]).median()); v26 = float(g.loc[(p, "2026"), "mean"])
        set_("q1405", f, f"{k}_2026", v26); set_("q1405", f, f"{k}_median", med); set_("q1405", f, f"{k}_pct", pc(v26, med))
        set_("q1405", f, f"{k}_days_2026", int(g.loc[(p, "2026"), "size"]))
        if v26 < med:
            hit.append(p)
    set_("q1405", f, "held", len(held)); set_("q1405", f, "count", len(hit)); set_("q1405", f, "list", "; ".join(sorted(hit))); set_("q1405", f, "no_2026", "; ".join(sorted(none26)))
    short = [p for p in held if f[f"{p.replace(' ', '_')}_days_2026"] < 200]
    A["q1405"]["careful"] += (" The gauges hold different numbers of days of 2026: " + "; ".join(f"{p} {f[p.replace(' ', '_') + '_days_2026']}" for p in held)
                              + f" of the 294 days to 21 October. {lst_(short)}'s 2026 mean is of fewer days than its earlier years' and is not a like comparison.")
    A["q1405"]["sentence"] = (f"Below {f['count']} of the {f['held']} large hydropower dams whose gauges hold 2026 ({lst_(sorted(hit))}), the river ran lower from "
                              f"1 January to 21 October 2026 than its median of the same days of 2015 to 2025; the gauges below {lst_(none26)} hold no day of 2026.")

    T = "noaa_uscrn_solar_monthly"
    d = read(T, usecols=SER + ["node"]); d = S(d, ["entity", "ts_utc", "node"]); d["v"] = num(d.value); d = d[d.v.notna()].copy()
    rows = [row(T, e, "solar_radiation", t, float(v), f"{n}: average daily solar radiation, {t[:7]} (MJ/m2-day)", f"{n} {t[:7]}")
            for e, t, v, n in zip(d.entity, d.ts_utc, d.v, d.node) if t[:4] in ("2025", "2026") and t[5:7] <= "09"]
    f = answer("q1406", QT["q1406"], "", [], rows, [T],
               "NOAA's U.S. Climate Reference Network: the month's average daily global solar radiation at 8 stations near California's and Texas's solar "
               "fleets, January to September weighted by days; stations holding all nine months in both years. Sunshine at a station is not a solar farm's output.")
    hit = []; held = []
    for n_ in sorted(set(d.node)):
        x = d[d.node == n_]; mm = {t[:7]: float(v) for t, v in zip(x.ts_utc, x.v)}
        a, b = dwm(mm, "2025", 9), dwm(mm, "2026", 9)
        if a is None or b is None:
            continue
        held.append(n_); k = n_.replace(" ", "_")
        set_("q1406", f, f"{k}_2025", a); set_("q1406", f, f"{k}_2026", b)
        if b > a:
            hit.append(n_)
    set_("q1406", f, "held", len(held)); set_("q1406", f, "count", len(hit)); set_("q1406", f, "list", "; ".join(sorted(hit)))
    set_("q1406", f, "missing", "; ".join(sorted(set(d.node) - set(held))))
    A["q1406"]["sentence"] = (f"At {f['count']} of the {f['held']} NOAA reference stations near California's and Texas's solar farms that hold every month, the "
                              f"sunshine from January to September 2026 was above that of the same months of 2025 ({f['list']}); {f['missing']} lack months.")

    # ================= BU2. Texas's grid
    T = "ercot_zone_load_hourly"
    parts = []
    for ch in read(T, usecols=SER, chunks=True):
        parts.append(ch[["entity", "ts_utc", "value"]])
    d = pd.concat(parts); d = S(d, ["entity", "ts_utc"]); d["v"] = num(d.value); d = d[d.v.notna()].copy()
    d["tl"] = pd.to_datetime(d.ts_utc, utc=True).dt.tz_convert("America/Chicago"); d["y"] = d.tl.dt.strftime("%Y")
    d = d[~((d.y == "2026") & (d.tl.dt.month == 12))]
    d["z"] = d.entity.str.split(":").str[1]
    g = d.groupby(["z", "y"]).v.max()
    rows = [row(T, f"ercot:{z}", "load_max", f"{y}-01-01T00:00:00Z", float(v), f"{ZONE[z]}: the highest hour of {y}" + (" to 30 November" if y == "2026" else "") + " (MW)", f"{z} {y}")
            for (z, y), v in g.items()]
    f = answer("q1407", QT["q1407"], "", [], rows, [T],
               "ERCOT's hourly native load by weather zone and its own total (MW over the hour); the highest hour of 1 January to 30 November 2026 (Central time) "
               "against the highest hour of each whole year 2015 to 2025. A zone's highest hour is not ERCOT's.")
    zones = sorted(z for z in set(d.z) if z != "system"); hit = []
    for z in zones + ["system"]:
        prev = {y: float(g[(z, y)]) for y in Y15[:-1] if (z, y) in g.index}
        py = max(prev, key=lambda y: (prev[y], y))
        set_("q1407", f, f"{z}_2026", float(g[(z, "2026")])); set_("q1407", f, f"{z}_prev_max", prev[py]); set_("q1407", f, f"{z}_prev_year", py)
        if z != "system" and g[(z, "2026")] > prev[py]:
            hit.append(z)
    set_("q1407", f, "zones", len(zones)); set_("q1407", f, "count", len(hit)); set_("q1407", f, "list", " ".join(hit))
    set_("q1407", f, "system_record", bool(f["system_2026"] > f["system_prev_max"]))
    A["q1407"]["sentence"] = (f"In {f['count']} of ERCOT's {f['zones']} weather zones ({lst_(ZONE[z] for z in hit)}), the busiest hour of January to November 2026 "
                              f"was the highest of any year from 2015; ERCOT's own busiest hour, {f['system_2026']:,.0f} MW, passed {f['system_prev_year']}'s "
                              f"{f['system_prev_max']:,.0f} MW.")
    assert f["system_record"] is True

    # ================= BU3. Oil and gas
    T = "boem_ogor_lease_production_monthly"
    parts = []
    for ch in read(T, usecols=SER, chunks=True):
        parts.append(ch[ch.variable == "oil_production"][["ts_utc", "value"]])
    d = pd.concat(parts); d["v"] = num(d.value); d = d[d.v.notna()].copy(); d["ym"] = d.ts_utc.astype(str).str[:7]
    g = d.groupby("ym").v.sum()
    PD = {k: float(v) / mdays(k) for k, v in g.items()}
    rows = [row(T, "boem:gulf", "oil_kbd", f"{k}-01T00:00:00Z", v, f"federal Gulf leases: oil, {k} (thousand barrels a day)", k) for k, v in sorted(PD.items())]
    f = answer("q1408", QT["q1408"], "", [], rows, [T],
               "BOEM's oil production by federal offshore lease in the Gulf (OGOR-A), summed over leases each month and divided by the month's days (thousand "
               "barrels a day); January to June 2026 against every month from 1996. Leases report late, and BOEM's figures for recent months can rise.")
    ms = [f"2026-{m:02d}" for m in range(1, 7)]
    pk = max((k for k in PD if k < "2026-01"), key=lambda k: (PD[k], k))
    for k in ms:
        set_("q1408", f, f"kbd_{k}", PD[k])
    set_("q1408", f, "prev_max_kbd", PD[pk]); set_("q1408", f, "prev_max_month", pk)
    set_("q1408", f, "count", sum(1 for k in ms if PD[k] > PD[pk])); set_("q1408", f, "list", " ".join(k for k in ms if PD[k] > PD[pk]))
    H1 = {}
    for y in range(1996, 2027):
        ks = [f"{y}-{m:02d}" for m in range(1, 7)]
        if all(k in g.index for k in ks):
            H1[str(y)] = float(sum(g[k] for k in ks) / sum(mdays(k) for k in ks))
            set_("q1408", f, f"kbd_h1_{y}", H1[str(y)])
    set_("q1408", f, "h1_years", len(H1)); set_("q1408", f, "h1_rank_2026", 1 + sum(1 for y in H1 if H1[y] > H1["2026"]))
    set_("q1408", f, "h1_second", max((y for y in H1 if y != "2026"), key=lambda y: (H1[y], y)))
    sec = f["h1_second"]; assert f["h1_rank_2026"] == 1
    A["q1408"]["sentence"] = (f"In none of the months from January to June 2026 did federal leases in the Gulf produce more oil than in their best month before, "
                              f"{MONTH[int(pk[5:]) - 1]} {pk[:4]} at {PD[pk]:,.0f} thousand barrels a day; the first half of 2026 averaged "
                              f"{f['kbd_h1_2026']:,.0f}, the most of any first half from 1996 (next {sec} at {H1[sec]:,.0f}), against {f['kbd_h1_2025']:,.0f} in 2025.")
    assert f["count"] == 0

    T = "onrr_revenue_monthly"
    d = read(T, usecols=["ts_utc", "value", "geo", "x_land_class", "x_land_category", "x_revenue_type", "x_commodity"])
    d = S(d, ["ts_utc", "geo", "x_land_class", "x_land_category", "x_revenue_type", "x_commodity"]); d["v"] = num(d.value)
    d = d[(d.x_land_class == "Federal") & (d.x_land_category == "Onshore") & (d.x_revenue_type == "Royalties")
          & d.x_commodity.isin(["Oil", "Gas", "Natural gas liquids"]) & d.geo.str.startswith("US-") & d.v.notna()].copy()
    d["ym"] = d.ts_utc.str[:7]; d["s"] = d.geo.str[3:]
    d["sp"] = ""; d.loc[(d.ym >= "2025-09") & (d.ym <= "2026-08"), "sp"] = "a"; d.loc[(d.ym >= "2024-09") & (d.ym <= "2025-08"), "sp"] = "b"
    g = d[d.sp != ""].groupby(["s", "sp"]).v.sum()
    rows = [row(T, f"onrr:{s}", "royalties_oil_gas_onshore", "2026-08-01T00:00:00Z" if sp == "a" else "2025-08-01T00:00:00Z", float(v),
                f"{NAMES[s]}: federal onshore royalties on oil, gas and gas liquids, twelve months to August {'2026' if sp == 'a' else '2025'} (USD)", f"{s} {sp}")
            for (s, sp), v in g.items()]
    f = answer("q1409", QT["q1409"], "", [], rows, [T],
               "ONRR's revenue: federal land, onshore, royalties, on oil, gas and natural gas liquids, by state, September 2025 to August 2026 against September "
               "2024 to August 2025; states with royalties above zero in the earlier twelve months. Dollars as collected; ONRR revises months.")
    held = sorted(s for s in set(g.index.get_level_values(0)) if (s, "b") in g.index and g[(s, "b")] > 0)
    hit = sorted(s for s in held if g.get((s, "a"), 0.0) < g[(s, "b")])
    set_("q1409", f, "held", len(held)); set_("q1409", f, "count", len(hit)); set_("q1409", f, "list", " ".join(hit))
    for s in held:
        set_("q1409", f, f"{s}_a", float(g.get((s, "a"), 0.0))); set_("q1409", f, f"{s}_b", float(g[(s, "b")]))
    set_("q1409", f, "total_a", float(sum(f[f"{s}_a"] for s in held))); set_("q1409", f, "total_b", float(sum(f[f"{s}_b"] for s in held)))
    A["q1409"]["sentence"] = (f"Federal onshore royalties on oil and gas fell in {f['count']} of the {f['held']} states that paid any, in the twelve months to "
                              f"August 2026 against the twelve before, while the total rose {pc(f['total_a'], f['total_b']):.1f}%, to ${f['total_a'] / 1e9:.2f} "
                              f"billion; New Mexico paid ${f['NM_a'] / 1e9:.2f} billion of it.")

    T = "eia_world_oil_monthly"
    parts = []
    for ch in read(T, usecols=SER + ["x_area", "node"], chunks=True):
        parts.append(ch[(ch.x_area == "country") & ch.entity.str.endswith((":57", ":54"))])
    W = pd.concat(parts); W = S(W, ["entity", "variable", "ts_utc", "node"]); W["v"] = num(W.value); W = W[W.v.notna()].copy()
    W["c"] = W.entity.str.split(":").str[1]; W["p"] = W.entity.str.split(":").str[2]; W["ym"] = W.ts_utc.str[:7]
    CN = {c: n.split(",")[0] for c, n in zip(W.c, W.node)}
    CN = {c: ("the " + n if n in ("United Kingdom", "United States", "Netherlands", "United Arab Emirates") else n) for c, n in CN.items()}

    def wsel(p, var):
        x = W[(W.p == p) & (W.variable == var)]
        out = {}
        for c, ym, v in zip(x.c, x.ym, x.v):
            out.setdefault(c, {})[ym] = float(v)
        return out
    P = wsel("57", "production")
    held = sorted(c for c in P if dwm(P[c], "2025", 6) is not None and dwm(P[c], "2025", 6) >= 100 and dwm(P[c], "2026", 6) is not None)
    rows = [row(T, f"eia_intl:{c}:57", "production", f"{y}-01-01T00:00:00Z", dwm(P[c], y, 6), f"{CN[c]}: crude oil produced, January to June {y} (thousand barrels a day)", f"{c} {y}")
            for c in held for y in ("2025", "2026")]
    f = answer("q1410", QT["q1410"], "", [], rows, [T],
               "EIA's international statistics: crude oil including lease condensate (product 57), thousand barrels a day, January to June weighted by days (the "
               "table's countries end at June 2026); countries producing 100 or more in 2025. EIA estimates many countries' months.")
    hit = sorted(c for c in held if dwm(P[c], "2026", 6) > dwm(P[c], "2025", 6))
    set_("q1410", f, "held", len(held)); set_("q1410", f, "count", len(hit)); set_("q1410", f, "list", " ".join(hit))
    for c in held:
        set_("q1410", f, f"{c}_2025", dwm(P[c], "2025", 6)); set_("q1410", f, f"{c}_2026", dwm(P[c], "2026", 6))
    both = [c for c in P if dwm(P[c], "2025", 6) is not None and dwm(P[c], "2026", 6) is not None]
    set_("q1410", f, "world_2025", float(sum(dwm(P[c], "2025", 6) for c in both))); set_("q1410", f, "world_2026", float(sum(dwm(P[c], "2026", 6) for c in both)))
    A["q1410"]["sentence"] = (f"Of the {f['held']} countries that produced 100,000 barrels a day of crude oil or more in the first half of 2025, {f['count']} "
                              f"produced more in the first half of 2026; all countries together made {f['world_2026'] / 1000:.1f} million barrels a day, against "
                              f"{f['world_2025'] / 1000:.1f} million. The US made {f['USA_2026'] / 1000:.2f} million, against {f['USA_2025'] / 1000:.2f}.")

    C = wsel("54", "consumption")
    held = sorted(c for c in C if dwm(C[c], "2025", 7) is not None and dwm(C[c], "2025", 7) >= 500 and dwm(C[c], "2026", 7) is not None)
    rows = [row(T, f"eia_intl:{c}:54", "consumption", f"{y}-01-01T00:00:00Z", dwm(C[c], y, 7), f"{CN[c]}: petroleum used, January to July {y} (thousand barrels a day)", f"{c} {y}")
            for c in held for y in ("2025", "2026")]
    f = answer("q1411", QT["q1411"], "", [], rows, [T],
               "EIA's international statistics: petroleum consumption (product 54), thousand barrels a day, January to July weighted by days; EIA gives monthly "
               "consumption to July 2026 for a few countries only, and only those using 500 or more in 2025 are counted. China and India are not among them.")
    hit = sorted(c for c in held if dwm(C[c], "2026", 7) < dwm(C[c], "2025", 7))
    set_("q1411", f, "held", len(held)); set_("q1411", f, "count", len(hit)); set_("q1411", f, "list", " ".join(hit))
    for c in held:
        set_("q1411", f, f"{c}_2025", dwm(C[c], "2025", 7)); set_("q1411", f, f"{c}_2026", dwm(C[c], "2026", 7))
    A["q1411"]["sentence"] = (f"Of the {f['held']} countries whose monthly oil use EIA gives to July 2026 and that used 500,000 barrels a day or more, "
                              f"{f['count']} used less from January to July 2026 than in the same months of 2025 ({lst_(CN[c] for c in hit)}); the US used "
                              f"{f['USA_2026'] / 1000:.2f} million barrels a day, against {f['USA_2025'] / 1000:.2f}.")

    T = "wb_commodity_prices_monthly"
    d = read(T, usecols=SER); d = S(d, ["entity", "ts_utc"]); d["v"] = num(d.value); d["k"] = d.entity.str.split(":").str[1]
    d = d[d.k.isin(list(WB)) & d.ts_utc.str[:7].isin(["2022-09", "2025-09", "2026-09"]) & d.v.notna()]
    PR = {(k, t[:4]): float(v) for k, t, v in zip(d.k, d.ts_utc, d.v)}
    rows = [row(T, f"wb_pink:{k}", "price", f"{y}-09-01T00:00:00Z", PR[(k, y)], f"{WB[k]}, September {y}", f"{k} {y}") for k in WB for y in ("2022", "2025", "2026")]
    f = answer("q1412", QT["q1412"], "", [], rows, [T],
               "The World Bank's Pink Sheet, nominal dollars: crude oil (average, Brent, Dubai, WTI, a barrel), coal (Australian, South African, a tonne), natural "
               "gas (Europe, US) and LNG (Japan), a million Btu; September 2026 against September 2025 and September 2022.")
    for k in WB:
        for y in ("2022", "2025", "2026"):
            set_("q1412", f, f"{k}_{y}", PR[(k, y)])
    set_("q1412", f, "count_lower_2025", sum(1 for k in WB if PR[(k, "2026")] < PR[(k, "2025")]))
    set_("q1412", f, "count_lower_2022", sum(1 for k in WB if PR[(k, "2026")] < PR[(k, "2022")]))
    set_("q1412", f, "higher_2025", " ".join(k for k in WB if PR[(k, "2026")] >= PR[(k, "2025")]))
    d = read(T, usecols=SER); d = S(d, ["entity", "ts_utc"]); d["v"] = num(d.value); d["k"] = d.entity.str.split(":").str[1]; d["ym"] = d.ts_utc.str[:7]
    d = d[d.k.isin(list(WB)) & d.ym.str[:4].isin(["2025", "2026"]) & d.v.notna()]
    CSVROWS["q1412"] = CSVROWS["q1412"] + [row(T, f"wb_pink:{k}", "price", f"{ym}-01T00:00:00Z", float(v), f"{WB[k]}, {ym}", f"{k} {ym}") for k, ym, v in zip(d.k, d.ym, d.v)]
    d = d[(d.ym.str[5:] >= "03") & (d.ym.str[5:] <= "09")]
    g = d.groupby(["k", d.ym.str[:4]]).v.agg(["mean", "size"])
    for k in WB:
        for y in ("2025", "2026"):
            assert g.loc[(k, y), "size"] == 7, (k, y)
            set_("q1412", f, f"{k}_mar_sep_{y}", float(g.loc[(k, y), "mean"]))
    set_("q1412", f, "count_lower_mar_sep", sum(1 for k in WB if g.loc[(k, "2026"), "mean"] < g.loc[(k, "2025"), "mean"]))
    set_("q1412", f, "brent_wti_gap_2026_09", PR[("crude_oil_brent", "2026")] - PR[("crude_oil_wti", "2026")])
    low = [k for k in WB if PR[(k, "2026")] < PR[(k, "2025")]]
    A["q1412"]["sentence"] = (f"Of the World Bank's nine energy prices, {f['count_lower_2025']} was lower in September 2026 than a year before "
                              f"({lst_(WB[k] for k in low)}); the other eight were dearer, Brent at ${PR[('crude_oil_brent', '2026')]:.2f} a barrel against "
                              f"${PR[('crude_oil_brent', '2025')]:.2f}. Against September 2022, {f['count_lower_2022']} of the nine were lower.")
    assert f["count_lower_2025"] == 1

    T = "eia_gas_trade_country_monthly"
    G = read(T, usecols=["variable", "ts_utc", "value", "node"]); G = S(G, ["variable", "ts_utc", "node"]); G["v"] = num(G.value)
    G = G[(G.variable == "volume") & G.v.notna()].copy(); G["ym"] = G.ts_utc.str[:7]
    pre = "Liquefied U.S. Natural Gas Exports by Vessel to "
    G["named"] = G.node.str.startswith(pre); G["tot"] = G.node == "Liquefied U.S. Natural Gas Exports by Vessel (MMcf)"
    f = answer("q1413", QT["q1413"],
               "Refused: the table (eia_gas_trade_country_monthly) holds EIA's series of LNG exports by vessel for 32 countries only; China, South Korea, Spain, "
               "France and Germany are not among them, and the 32 hold only part of the vessel total, so no count of the countries America shipped LNG to can be "
               "made from it.", [], [], [T], "", status="refused")
    set_("q1413", f, "series_held", int(G[G.named].node.nunique()))
    for y in ("2016", "2021", "2026"):
        x = G[(G.ym >= f"{int(y) - 1}-08") & (G.ym <= f"{y}-07")]
        set_("q1413", f, f"share_named_{y}", float(100 * x[x.named].v.sum() / x[x.tot].v.sum()))
    A["q1413"]["sentence"] += f" Over the twelve months to July 2026 they held {f['share_named_2026']:.0f}% of it."

    x = G[G.node == "U.S. Natural Gas Pipeline Exports to Mexico (MMcf)"]
    MX = {ym: float(v) / mdays(ym) for ym, v in zip(x.ym, x.v)}
    rows = [row(T, "eia_gas_trade:pipeline_mexico", "volume_per_day", f"{k}-01T00:00:00Z", v, f"US pipeline gas exports to Mexico, {k} (MMcf a day)", k) for k, v in sorted(MX.items())]
    f = answer("q1414", QT["q1414"], "", [], rows, [T],
               "EIA's US natural gas pipeline exports to Mexico, the month's volume over its days (million cubic feet a day), so a long month does not win by its "
               "length; each month of January to July 2026 against every month before it, from January 1973. EIA's latest months are estimates.")
    ms = [f"2026-{m:02d}" for m in range(1, 8)]
    hit = [k for k in ms if MX[k] > max(v for kk, v in MX.items() if kk < k)]
    for k in ms:
        set_("q1414", f, f"mmcfd_{k}", MX[k])
    set_("q1414", f, "count", len(hit)); set_("q1414", f, "list", " ".join(hit))
    set_("q1414", f, "prev_max_2025", max(v for kk, v in MX.items() if kk < "2026-01")); set_("q1414", f, "max_2026", max(MX[k] for k in ms))
    set_("q1414", f, "first_month", min(MX))
    A["q1414"]["sentence"] = (f"America sent Mexico more natural gas by pipeline than in any month before in {f['count']} of the months from January to July 2026 "
                              f"({lst_(MONTH[int(k[5:]) - 1] for k in hit)}), {f['max_2026'] / 1000:.2f} billion cubic feet a day, against "
                              f"{f['prev_max_2025'] / 1000:.2f} billion at best before 2026.")

    T = "eurostat_crude_imports_monthly"
    parts = []
    for ch in read(T, usecols=["ts_utc", "value", "x_geo_code", "x_partner"], chunks=True):
        parts.append(ch[ch.x_geo_code.isin(EU + ["EU27_2020"]) & ch.x_partner.isin(["TOTAL", "US", "RU"])])
    E = pd.concat(parts); E = S(E, ["ts_utc", "x_geo_code", "x_partner"]); E["v"] = num(E.value)
    E2 = E[E.v.notna() & (E.ts_utc.str[5:7] <= "06")].copy(); E2["y"] = E2.ts_utc.str[:4]
    E = E[E.x_geo_code != "EU27_2020"]
    E = E[E.v.notna() & (E.ts_utc.str[5:7] <= "06") & E.ts_utc.str[:4].isin(["2019", "2021", "2025", "2026"])].copy(); E["y"] = E.ts_utc.str[:4]
    ET = E[E.x_partner == "TOTAL"].groupby(["x_geo_code", "y"]).v.agg(["sum", "size"])
    EP = E[E.x_partner != "TOTAL"].groupby(["x_geo_code", "x_partner", "y"]).v.sum()
    rows = [row(T, f"eurostat_crude_imp:{g_}:{p}", "imports", f"{y}-01-01T00:00:00Z", float(v), f"{EUN[g_]}: crude oil from {p}, January to June {y} (t)", f"{g_} {p} {y}")
            for (g_, p, y), v in EP.items()] + [row(T, f"eurostat_crude_imp:{g_}:TOTAL", "imports", f"{y}-01-01T00:00:00Z", float(r["sum"]),
                                                    f"{EUN[g_]}: crude oil from all partners, January to June {y} (t)", f"{g_} TOTAL {y}") for (g_, y), r in ET.iterrows()]
    f = answer("q1415", QT["q1415"], "", [], rows, [T],
               "Eurostat's crude oil imports by partner (thousand tonnes, written in tonnes), January to June (each country's newest month runs from June to "
               "September 2026, so June is the last all give); the 27 EU countries holding all six months; a partner is where the crude came from as Eurostat "
               "records it. 2026's months are partly provisional.")
    for y in ("2019", "2026"):
        held = sorted(g_ for g_ in EU if (g_, y) in ET.index and ET.loc[(g_, y), "size"] == 6 and ET.loc[(g_, y), "sum"] > 0)
        sh = {g_: float(100 * EP.get((g_, "US", y), 0.0) / ET.loc[(g_, y), "sum"]) for g_ in held}
        hit = sorted(g_ for g_ in held if sh[g_] >= 10)
        set_("q1415", f, f"held_{y}", len(held)); set_("q1415", f, f"count_{y}", len(hit)); set_("q1415", f, f"list_{y}", " ".join(hit))
        for g_ in held:
            set_("q1415", f, f"{g_}_{y}", sh[g_])
    set_("q1415", f, "missing_2026", " ".join(g_ for g_ in EU if not ((g_, "2026") in ET.index and ET.loc[(g_, "2026"), "size"] == 6)))
    x = E2[(E2.x_geo_code == "EU27_2020")]
    for y in [str(z) for z in range(2016, 2027)]:
        us = x[(x.x_partner == "US") & (x.y == y)]; to = x[(x.x_partner == "TOTAL") & (x.y == y)]
        if len(us) == 6 and len(to) == 6:
            set_("q1415", f, f"EU27_run_{y}", float(100 * us.v.sum() / to.v.sum()))
    x2 = x
    x = x[x.y.isin(["2019", "2026"])]
    for y in ("2019", "2026"):
        us = x[(x.x_partner == "US") & (x.y == y)]; to = x[(x.x_partner == "TOTAL") & (x.y == y)]
        assert len(us) == 6 and len(to) == 6, y
        set_("q1415", f, f"EU27_us_t_{y}", float(us.v.sum())); set_("q1415", f, f"EU27_total_t_{y}", float(to.v.sum())); set_("q1415", f, f"EU27_{y}", float(100 * us.v.sum() / to.v.sum()))
        for g_ in ("DE", "FR", "IE"):
            set_("q1415", f, f"{g_}_us_t_{y}", float(EP.get((g_, "US", y), 0.0))); set_("q1415", f, f"{g_}_total_t_{y}", float(ET.loc[(g_, y), "sum"]))
    CSVROWS["q1415"] = CSVROWS["q1415"] + [row(T, f"eurostat_crude_imp:EU27_2020:{p_}", "imports", f"{t_[:7]}-01T00:00:00Z", float(v_), f"the EU (27): crude oil from {p_}, {t_[:7]} (t)", f"EU27 {p_} {t_[:7]}")
                                           for p_, t_, v_ in zip(x2.x_partner, x2.ts_utc, x2.v)]
    A["q1415"]["sentence"] = (f"Crude oil from the United States made up a tenth or more of what {f['count_2026']} EU countries imported from January to June 2026 "
                              f"({lst_(EUN[g_] for g_ in f['list_2026'].split())}), against {f['count_2019']} in the same months of 2019 "
                              f"({lst_(EUN[g_] for g_ in f['list_2019'].split())}).")

    f = answer("q1416", QT["q1416"], "", [], rows, [T],
               "The same table: crude oil whose partner is Russia, January to June; the EU countries holding all six months of their total imports. The EU's "
               "embargo on Russian seaborne crude began in December 2022; pipeline crude was exempted.")
    for y in ("2021", "2026"):
        held = sorted(g_ for g_ in EU if (g_, y) in ET.index and ET.loc[(g_, y), "size"] == 6)
        hit = sorted(g_ for g_ in held if EP.get((g_, "RU", y), 0.0) > 0)
        set_("q1416", f, f"held_{y}", len(held)); set_("q1416", f, f"count_{y}", len(hit)); set_("q1416", f, f"list_{y}", " ".join(hit))
        set_("q1416", f, f"ru_t_{y}", float(sum(EP.get((g_, "RU", y), 0.0) for g_ in held)))
    A["q1416"]["sentence"] = (f"Crude oil from Russia reached {f['count_2026']} EU countries from January to June 2026 ({lst_(EUN[g_] for g_ in f['list_2026'].split())}), "
                              f"against {f['count_2021']} in the same months of 2021; {f['ru_t_2026'] / 1e6:.1f} million tonnes against {f['ru_t_2021'] / 1e6:.1f} million.")

    # ================= BU4. Canada's power
    T = "statcan_electricity_trade_monthly"
    d = read(T, usecols=SER); d = S(d, ["entity", "variable", "ts_utc"]); d["v"] = num(d.value)
    d = d[(d.variable == "deliveries_us") & d.v.notna() & d.ts_utc.str[:4].isin(["2025", "2026"]) & (d.ts_utc.str[5:7] <= "07")].copy()
    d["p"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    g = d.groupby(["p", "y"]).v.agg(["sum", "size"])
    rows = [row(T, f"statcan_trade:{p}", "deliveries_us", f"{y}-01-01T00:00:00Z", float(r["sum"]), f"{PROV[p]}: electricity delivered to the US, January to July {y} (MWh)", f"{p} {y}")
            for (p, y), r in g.iterrows()]
    f = answer("q1417", QT["q1417"], "", [], rows, [T],
               "Statistics Canada, table 25-10-0016-01: each province's deliveries of electricity to the United States (MWh), January to July; provinces with "
               "deliveries in 2025 and all seven months in both years. Canada's total is its trade with the United States.")
    held = sorted(p for p in set(d.p) if p != "ca" and (p, "2025") in g.index and (p, "2026") in g.index and g.loc[(p, "2025"), "sum"] > 0
                  and g.loc[(p, "2025"), "size"] == 7 and g.loc[(p, "2026"), "size"] == 7)
    hit = sorted(p for p in held if g.loc[(p, "2026"), "sum"] < g.loc[(p, "2025"), "sum"])
    set_("q1417", f, "held", len(held)); set_("q1417", f, "count", len(hit)); set_("q1417", f, "list", " ".join(hit))
    for p in held + ["ca"]:
        set_("q1417", f, f"{p}_2025", float(g.loc[(p, "2025"), "sum"])); set_("q1417", f, f"{p}_2026", float(g.loc[(p, "2026"), "sum"]))
    A["q1417"]["sentence"] = (f"{f['count']} of the {f['held']} Canadian provinces that sell electricity to the US sent it less from January to July 2026 than in "
                              f"the same months of 2025 ({lst_(PROV[p] for p in hit)}); Canada as a whole sent {f['ca_2026'] / 1e6:.1f} TWh, against "
                              f"{f['ca_2025'] / 1e6:.1f} ({pc(f['ca_2026'], f['ca_2025']):+.1f}%).")

    T = "statcan_electricity_generation_monthly"
    d = read(T, usecols=SER); d = S(d, ["entity", "ts_utc"]); d["v"] = num(d.value)
    d = d[d.entity.str.endswith(":all:hydraulic_turbine") & d.v.notna() & d.ts_utc.str[:4].isin(["2025", "2026"]) & (d.ts_utc.str[5:7] <= "07")].copy()
    d["p"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    g = d.groupby(["p", "y"]).v.agg(["sum", "size"])
    rows = [row(T, f"statcan_gen:{p}:all:hydraulic_turbine", "generation", f"{y}-01-01T00:00:00Z", float(r["sum"]), f"{PROV[p]}: hydropower, January to July {y} (MWh)", f"{p} {y}")
            for (p, y), r in g.iterrows()]
    f = answer("q1418", QT["q1418"], "", [], rows, [T],
               "Statistics Canada, table 25-10-0015-01: generation by hydraulic turbine, all classes of producer (MWh), January to July; provinces with hydropower "
               "in 2025 and all seven months in both years. Water in the reservoirs, not demand, sets most of a hydro province's output.")
    held = sorted(p for p in set(d.p) if p != "ca" and (p, "2025") in g.index and (p, "2026") in g.index and g.loc[(p, "2025"), "sum"] > 0
                  and g.loc[(p, "2025"), "size"] == 7 and g.loc[(p, "2026"), "size"] == 7)
    hit = sorted(p for p in held if g.loc[(p, "2026"), "sum"] < g.loc[(p, "2025"), "sum"])
    set_("q1418", f, "held", len(held)); set_("q1418", f, "count", len(hit)); set_("q1418", f, "list", " ".join(hit))
    for p in held + ["ca"]:
        set_("q1418", f, f"{p}_2025", float(g.loc[(p, "2025"), "sum"])); set_("q1418", f, f"{p}_2026", float(g.loc[(p, "2026"), "sum"]))
    A["q1418"]["sentence"] = (f"Hydropower made less electricity from January to July 2026 than in the same months of 2025 in {f['count']} of the {f['held']} "
                              f"Canadian provinces and territories that have it ({lst_(PROV[p] for p in hit)}); Canada's dams made {f['ca_2026'] / 1e6:.1f} TWh, "
                              f"against {f['ca_2025'] / 1e6:.1f} ({pc(f['ca_2026'], f['ca_2025']):+.1f}%).")

    # ================= BU5. The wires
    T = "interchange_pair_monthly"
    d = read(T, usecols=["entity", "ts_utc", "value", "x_level"]); d = S(d, ["entity", "ts_utc", "x_level"]); d["v"] = num(d.value)
    d = d[(d.x_level == "region") & d.v.notna() & d.ts_utc.str[:4].isin(["2019", "2026"]) & (d.ts_utc.str[5:7] <= "11")].copy()
    d["pr"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    g = d.groupby(["pr", "y"]).v.agg(["sum", "size"])
    rows = [row(T, f"eia930:{pr}", "interchange_mwh", f"{y}-01-01T00:00:00Z", float(r["sum"]),
                f"{RGN[pr.split('-')[0]]} to {RGN[pr.split('-')[1]]}, net, January to November {y} (MWh; below zero the other way)", f"{pr} {y}")
            for (pr, y), r in g.iterrows()]
    f = answer("q1419", QT["q1419"], "", [], rows, [T],
               "The ERW's monthly interchange between EIA's region pairs (from EIA-930's reports of each side), the net flow from the first region to the second "
               "summed over January to November; pairs holding all eleven months in both years. A pair's net is what is left after flows both ways.")
    pairs = sorted(pr for pr in set(d.pr) if (pr, "2019") in g.index and (pr, "2026") in g.index and g.loc[(pr, "2019"), "size"] == 11
                   and g.loc[(pr, "2026"), "size"] == 11 and g.loc[(pr, "2019"), "sum"] != 0 and g.loc[(pr, "2026"), "sum"] != 0)
    hit = sorted(pr for pr in pairs if (g.loc[(pr, "2019"), "sum"] > 0) != (g.loc[(pr, "2026"), "sum"] > 0))
    set_("q1419", f, "held", len(pairs)); set_("q1419", f, "count", len(hit)); set_("q1419", f, "list", " ".join(hit))
    for pr in pairs:
        set_("q1419", f, f"{pr}_2019", float(g.loc[(pr, "2019"), "sum"])); set_("q1419", f, f"{pr}_2026", float(g.loc[(pr, "2026"), "sum"]))

    def flow(pr, y):
        a_, b_ = pr.split("-"); v = f[f"{pr}_{y}"]
        return f"{RGN[a_]} to {RGN[b_]}" if v > 0 else f"{RGN[b_]} to {RGN[a_]}"
    A["q1419"]["sentence"] = (f"Between {f['count']} of the {f['held']} pairs of neighbouring regions held, electricity flowed the other way, net, from January "
                              f"to November 2026 than in the same months of 2019: " + "; ".join(f"{flow(pr, '2026')} ({abs(f[pr + '_2026']) / 1e3:,.0f} GWh), where in 2019 it ran {flow(pr, '2019')} ({abs(f[pr + '_2019']) / 1e3:,.0f} GWh)" for pr in hit) + ".")
    A["q1419"]["careful"] += (" A net near zero turns on a few months: New England's net to Canada over the eleven months of 2026 is small beside the "
                              "flows of single months, which ran both ways.")

    T = "hifld_transmission_lines"
    d = read(T, usecols=["entity_id", "status", "x_voltage_kv", "x_volt_class", "x_type", "x_length_km", "operator"])
    d = S(d, ["entity_id", "status", "x_volt_class", "x_type", "operator"]); d["kv"] = num(d.x_voltage_kv); d["km"] = num(d.x_length_km).fillna(0.0)
    d = d[d.kv >= 765].copy()
    dc = d[(d.x_volt_class == "DC") | d.x_type.str.startswith("DC")]; d = d[~d.entity_id.isin(dc.entity_id)].copy()
    d["st"] = d.status.replace("", "other")
    rows = [row(T, e, "length_km", "2026-11-20T00:00:00Z", float(k), f"{o}: {kv:.0f} kV line, {st} (km)", st) for e, k, o, kv, st in zip(d.entity_id, d.km, d.operator, d.kv, d.st)]
    f = answer("q1420", QT["q1420"], "", [], rows, [T],
               "HIFLD's electric power transmission lines of November 2026: AC lines of 765 kV or more (a line HIFLD marks DC left out), by HIFLD's status; "
               "length on a sphere. HIFLD's layer is a federal compilation and can lag a utility's own list of lines being built.")
    for st in ("under_construction", "operating", "other"):
        x = d[d.st == st]
        set_("q1420", f, f"count_{st}", int(len(x))); set_("q1420", f, f"km_{st}", float(x.km.sum()))
    set_("q1420", f, "dc_left_out", int(len(dc)))
    A["q1420"]["sentence"] = (f"The federal map of transmission lines of November 2026 shows no line of 765 kV under construction, against {f['count_operating']} "
                              f"in service ({f['km_operating']:,.0f} km of line) and {f['count_other']} with no status ({f['km_other']:.0f} km).")
    assert f["count_under_construction"] == 0
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bu.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBU.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
