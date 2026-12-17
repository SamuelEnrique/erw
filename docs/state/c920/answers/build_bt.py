"""Chain 920, Part BT, route 1: answer the twenty questions of questions_bt.md (q1381 to q1400) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1381.csv to q1400.csv,
their .py and .do files, and answersBT.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bt.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1381, 1401)]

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
    for l_ in open("C:/Users/Shared/Documents/erw-w3/docs/state/c920/questions_bt.md", encoding="utf-8"):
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
    RGN = {"CAL": "California", "CAR": "the Carolinas", "CENT": "the Central plains", "FLA": "Florida", "MIDA": "the Mid-Atlantic", "MIDW": "the Midwest",
           "NE": "New England", "NW": "the Northwest", "NY": "New York", "SE": "the Southeast", "SW": "the Southwest", "TEN": "Tennessee", "TEX": "Texas"}
    ST48 = [s for s in ST51 if s not in ("AK", "HI", "DC")]
    BA = {"AVA": "Avista", "AZPS": "Arizona Public Service", "CISO": "the California ISO", "CPLE": "Duke Energy Progress East", "CPLW": "Duke Energy Progress West",
          "FMPP": "the Florida Municipal Power Pool", "FPC": "Duke Energy Florida", "IPCO": "Idaho Power", "ISNE": "ISO New England", "JEA": "JEA",
          "LDWP": "the Los Angeles Department of Water and Power", "NEVP": "NV Energy", "NYIS": "the New York ISO", "PACW": "PacifiCorp West",
          "PGE": "Portland General Electric", "PSCO": "Public Service Company of Colorado", "PSEI": "Puget Sound Energy", "SCL": "Seattle City Light",
          "TPWR": "Tacoma Power", "TVA": "the Tennessee Valley Authority", "WAUW": "WAPA's Upper Great Plains West region", "PJM": "PJM", "SOCO": "Southern Company",
          "ERCO": "ERCOT", "MISO": "MISO", "DUK": "Duke Energy Carolinas", "FPL": "Florida Power and Light"}
    EU = ["AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE",
          "SI", "SK"]
    EUN = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "EE": "Estonia", "EL": "Greece",
           "ES": "Spain", "FI": "Finland", "FR": "France", "HR": "Croatia", "HU": "Hungary", "IE": "Ireland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg",
           "LV": "Latvia", "MT": "Malta", "NL": "the Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia"}
    LNG = {"YCAM": "Cameron", "YCCPL": "Corpus Christi", "YCPT": "Cove Point", "YCRP": "Calcasieu Pass", "YELBA": "Elba Island", "YFPT": "Freeport",
           "YGPT": "Golden Pass", "YPLAQ": "Plaquemines", "YSPL": "Sabine Pass"}

    def lst_(xs):
        xs = list(xs)
        return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

    def day_(x):
        return f"{int(x[8:10])} {MONTH[int(x[5:7]) - 1]} {x[:4]}"

    def nms(lst):
        return lst_(NAMES[s] for s in lst.split())

    def wdays(y):
        return [x.strftime("%Y-%m-%d") for x in pd.date_range(f"{y}-12-01", f"{y + 1}-02-28" if not calendar.isleap(y + 1) else f"{y + 1}-02-29")]

    # ================= BT1. Winter on the grid and in the weather
    T = "noaa_ncei_storm_events"
    d = S(read(T, usecols=["event_type", "x_begin_local", "x_geo"]), ["event_type", "x_begin_local", "x_geo"])
    d = d[d.event_type.isin(["winter_storm", "ice_storm", "blizzard"]) & (d.x_begin_local.str[5:7] == "01")].copy()
    d["s"] = d.x_geo.str[3:]; d["y"] = d.x_begin_local.str[:4]
    d = d[d.s.isin(ST51)]
    g = d.groupby(["y", "s"]).size()
    rows = [row(T, f"noaa_storm:state:{s}", "winter_events_january", f"{y}-01-01T00:00:00Z", int(n), f"{NAMES[s]}: winter storms, ice storms and blizzards begun in January {y}", f"{s} {y}")
            for (y, s), n in g.items() if "2015" <= y <= "2026"]
    f = answer("q1381", QT["q1381"], "", [], rows, [T],
               "NOAA NCEI's Storm Events database: events of the types winter storm, ice storm and blizzard, by the month of the local begin time NCEI gives; "
               "the 50 states and DC (marine zones, lakes and territories left out). A state counts once however many events it had. 2026's months are "
               "NCEI's newest and may still be added to.")
    for y in [str(x) for x in range(2015, 2027)]:
        set_("q1381", f, f"count_{y}", int(d[d.y == y].s.nunique())); set_("q1381", f, f"events_{y}", int((d.y == y).sum()))
    s26, s25 = set(d[d.y == "2026"].s), set(d[d.y == "2025"].s)
    set_("q1381", f, "list_2026", " ".join(sorted(s26))); set_("q1381", f, "list_2025", " ".join(sorted(s25))); set_("q1381", f, "only_2026", " ".join(sorted(s26 - s25)))
    A["q1381"]["sentence"] = (f"NOAA recorded a winter storm, an ice storm or a blizzard in {f['count_2026']} states (DC counted) in January 2026, against "
                              f"{f['count_2025']} in January 2025; {f['events_2026']:,} such events against {f['events_2025']:,}, the most of any January "
                              f"from 2015. The most states in a January held: {max(f[f'count_{y}'] for y in range(2015, 2027))} (2022).")
    assert max(range(2015, 2027), key=lambda y: (f[f"events_{y}"], y)) == 2026 and max(range(2015, 2027), key=lambda y: (f[f"count_{y}"], -y)) == 2022

    T = "noaa_climdiv_state_monthly"
    d = read(T, usecols=["variable", "ts_utc", "value", "geo", "x_mean_1901_2000"])
    d = S(d, ["variable", "ts_utc", "geo"]); d["v"] = num(d.value); d["m"] = num(d.x_mean_1901_2000)
    d = d[(d.variable == "temp_avg") & (d.ts_utc.str[5:7] == "01") & d.v.notna() & d.m.notna()].copy()
    d["s"] = d.geo.str[3:].replace("", "US"); d["y"] = d.ts_utc.str[:4]; d["dev"] = d.v - d.m
    TD = {(s, y): float(v) for s, y, v in zip(d.s, d.y, d.dev)}
    rows = [row(T, f"noaa_climdiv:{s}", "temp_avg", f"{y}-01-01T00:00:00Z", float(v), f"{NAMES.get(s, 'the contiguous US')}: January {y}, mean temperature (F)", f"{s} {y}")
            for s, y, v in zip(d.s, d.y, d.v) if s in ST48 + ["US"]] + \
           [row(T, f"noaa_climdiv:{s}", "x_mean_1901_2000", f"{y}-01-01T00:00:00Z", float(m), f"{NAMES.get(s, 'the contiguous US')}: January's 1901 to 2000 mean (F)", f"{s} {y} mean")
            for s, y, m in zip(d.s, d.y, d.m) if s in ST48 + ["US"] and y in ("2025", "2026")]
    f = answer("q1382", QT["q1382"], "", [], rows, [T],
               "NOAA's Climate Divisional Database: each state's statewide mean temperature for January less NOAA's 1901 to 2000 mean of January as the table "
               "gives it; the 48 contiguous states; a state is colder than the average when the difference is below zero. 2026 is NOAA's preliminary value.")
    for y in [str(x) for x in range(2000, 2027)]:
        held = [s for s in ST48 if (s, y) in TD]
        set_("q1382", f, f"held_{y}", len(held)); set_("q1382", f, f"count_{y}", sum(1 for s in held if TD[(s, y)] < 0))
        if ("US", y) in TD:
            set_("q1382", f, f"us_dev_{y}", TD[("US", y)])
    for y in ("2025", "2026"):
        set_("q1382", f, f"list_{y}", " ".join(s for s in ST48 if (s, y) in TD and TD[(s, y)] < 0))
    dd = {s: TD[(s, "2026")] for s in ST48 if (s, "2026") in TD}
    set_("q1382", f, "coldest", first_min(dd)); set_("q1382", f, "coldest_dev", dd[first_min(dd)])
    A["q1382"]["sentence"] = (f"January 2026 was colder than the 20th-century average January in {f['count_2026']} of the 48 contiguous states "
                              f"({NAMES[f['coldest']]} the furthest below, by {abs(f['coldest_dev']):.1f} F), against {f['count_2025']} in January 2025; "
                              f"the contiguous US as a whole was {f['us_dev_2026']:.1f} F warmer than the average January.")

    T = "ercot_all_hub_prices_history"
    parts = []
    for ch in read(T, usecols=["entity", "ts_utc", "value", "market"], chunks=True):
        parts.append(ch[(ch.entity == "ercot:HB_HUBAVG") & (ch.market == "ercot_rtm")][["ts_utc", "value"]])
    d = pd.concat(parts); d["v"] = num(d.value); d = d[d.v.notna()].copy()
    d["day"] = pd.to_datetime(d.ts_utc, utc=True).dt.tz_convert("America/Chicago").dt.strftime("%Y-%m-%d")
    g = d.groupby("day").v.agg(["sum", "size"])
    DM = {k: float(r["sum"] / r["size"]) for k, r in g.iterrows()}
    rows = []
    for y in range(2015, 2026):
        rows += [row(T, "ercot:HB_HUBAVG", "spp_rtm_day_mean", f"{x}T00:00:00Z", DM[x], f"ERCOT hub average, real time, mean of {x} (Central time) (USD/MWh)", f"day {x}")
                 for x in wdays(y) if x in DM]
    f = answer("q1383", QT["q1383"], "", [], rows, [T],
               "ERCOT's real-time settlement point price at the hub average (HB_HUBAVG), every 15-minute interval held averaged over the day in Central time; "
               "winter is December to February. A day's mean is not what a buyer paid over a contract, and the hub is not any one place.")
    for y in range(2015, 2026):
        ds = [x for x in wdays(y) if x in DM]
        sel = g.loc[ds]
        set_("q1383", f, f"held_{y}", len(ds)); set_("q1383", f, f"count_{y}", sum(1 for x in ds if DM[x] >= 100))
        set_("q1383", f, f"mean_{y}", float(sel["sum"].sum() / sel["size"].sum()))
        mx = first_max({x: DM[x] for x in ds}); set_("q1383", f, f"max_{y}", DM[mx]); set_("q1383", f, f"max_day_{y}", mx)
    set_("q1383", f, "list_2025", " ".join(x for x in wdays(2025) if x in DM and DM[x] >= 100))
    DEC = [x for x in (f"2026-12-{i:02d}" for i in range(1, 32)) if x in DM and int(g.loc[x, "size"]) == 96]
    CSVROWS["q1383"] = CSVROWS["q1383"] + [row(T, "ercot:HB_HUBAVG", "spp_rtm_day_mean", f"{x}T00:00:00Z", DM[x], f"ERCOT hub average, real time, mean of {x} (Central time) (USD/MWh)", f"day {x}") for x in DEC]
    set_("q1383", f, "held_dec2026", len(DEC)); set_("q1383", f, "last_dec2026", DEC[-1]); set_("q1383", f, "count_dec2026", sum(1 for x in DEC if DM[x] >= 100))
    set_("q1383", f, "mean_dec2026", float(g.loc[DEC, "sum"].sum() / g.loc[DEC, "size"].sum()))
    mx = first_max({x: DM[x] for x in DEC}); set_("q1383", f, "max_dec2026", DM[mx]); set_("q1383", f, "max_day_dec2026", mx)
    A["q1383"]["sentence"] = (f"Power on ERCOT's hub average cost $100 a megawatt-hour or more, over the day in the real-time market, on {f['count_2025']} days of "
                              f"the winter of 2025 to 2026 (1 December and 24 to 28 January), the most of any winter held but 2020 to 2021's {f['count_2020']}; "
                              f"{f['count_2015']}, {f['count_2016']}, {f['count_2017']}, {f['count_2018']} and {f['count_2019']} in the winters "
                              f"from 2015 to 2016 to 2019 to 2020. Its dearest day was {day_(f['max_day_2025'])} at ${f['max_2025']:,.0f}.")
    assert f["list_2025"] == "2025-12-01 2026-01-24 2026-01-25 2026-01-26 2026-01-27 2026-01-28"
    assert sorted(range(2015, 2026), key=lambda y: -f[f"count_{y}"])[:2] == [2020, 2025]

    T = "eia930_daily_total_interchange"
    d = read(T, usecols=SER); d = S(d, ["entity", "ts_utc"]); d["v"] = num(d.value); d = d[d.v.notna()].copy()
    d["b"] = d.entity.str.split(":").str[1]; d = d[~d.b.isin(REG930)]; d["day"] = d.ts_utc.str[:10]
    IX = {(b, x): float(v) for b, x, v in zip(d.b, d.day, d.v)}
    bas = sorted(set(d.b))
    rows = []; tots = {}
    for y in range(2019, 2026):
        w = wdays(y)
        held = [b for b in bas if all((b, x) in IX for x in w)]
        tots[y] = {b: sum(IX[(b, x)] for x in w) for b in held}
        rows += [row(T, f"eia930:{b}", "total_interchange_mwh_winter", f"{y}-12-01T00:00:00Z", v, f"{BA.get(b, b)}: net flow to its neighbours, winter {y} to {y + 1} (MWh, + sent)", f"{b} {y}")
                 for b, v in tots[y].items()]
    f = answer("q1384", QT["q1384"], "", [], rows, [T],
               "EIA-930's daily total interchange of each balancing authority, its own reported net flow with all its neighbours (positive when it sends more "
               "than it takes), summed over December to February; EIA's regions and the lower 48 left out; only operators that report every day of the "
               "winter are counted, so the number held moves from winter to winter.")
    for y in range(2019, 2026):
        hit = sorted(b for b, v in tots[y].items() if v < 0)
        set_("q1384", f, f"held_{y}", len(tots[y])); set_("q1384", f, f"count_{y}", len(hit)); set_("q1384", f, f"list_{y}", " ".join(hit))
    for b in ("ERCO", "PJM", "MISO", "SWPP", "ISNE", "NYIS", "CISO", "TVA", "SOCO", "DUK", "BPAT", "FPL"):
        if b in tots[2025]:
            set_("q1384", f, f"{b}_gwh", tots[2025][b] / 1000)
    A["q1384"]["sentence"] = (f"{f['count_2025']} of the {f['held_2025']} grid operators that reported every day of the winter of 2025 to 2026 took more "
                              f"electricity from their neighbours than they sent them, against {f['count_2019']} of {f['held_2019']} in the winter of 2019 to 2020. "
                              f"The California ISO took {abs(f['CISO_gwh']):,.0f} GWh net; PJM sent {f['PJM_gwh']:,.0f} GWh.")

    T = "eia930_region_fuel_hourly"
    parts = []
    for ch in read(T, usecols=SER, chunks=True):
        ch = ch[(ch.variable == "net_generation_coal_mw") & (ch.ts_utc.str[:7].isin(["2025-01", "2026-01"]))]
        parts.append(ch)
    d = pd.concat(parts); d["v"] = num(d.value); d = d[d.v.notna()].copy()
    d["r"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    g = d.groupby(["r", "y"]).v.agg(["sum", "size"])
    CG = {k: float(r["sum"]) for k, r in g.iterrows()}; CH = {k: int(r["size"]) for k, r in g.iterrows()}
    regs = sorted({r for r, _ in CG if r != "US48"})
    held = [x for x in regs if (x, "2025") in CG and (x, "2026") in CG]
    rows = [row(T, f"eia930:{x}", "net_generation_coal_mwh_month", f"{y}-01-01T00:00:00Z", CG[(x, y)], f"{RGN[x]}: coal, January {y} (MWh)", f"{x} {y}") for x in held for y in ("2025", "2026")]
    f = answer("q1385", QT["q1385"], "", [], rows, [T],
               "EIA-930's hourly net generation from coal in EIA's 13 regions of the lower 48, summed over January's hours (MWh); January 2026 against January "
               "2025. EIA's regions are made of the operators that report to it; the hourly figures are EIA's first figures, not the plants' annual reports.")
    hit = sorted(x for x in held if CG[(x, "2026")] > CG[(x, "2025")])
    set_("q1385", f, "held", len(held)); set_("q1385", f, "count", len(hit)); set_("q1385", f, "list", " ".join(hit))
    set_("q1385", f, "hours_min", min(CH[(x, y)] for x in held for y in ("2025", "2026")))
    for x in held:
        set_("q1385", f, f"{x}_2026_gwh", CG[(x, "2026")] / 1000); set_("q1385", f, f"{x}_2025_gwh", CG[(x, "2025")] / 1000)
    a, b = sum(CG[(x, "2026")] for x in held), sum(CG[(x, "2025")] for x in held)
    set_("q1385", f, "sum_2026_gwh", a / 1000); set_("q1385", f, "sum_2025_gwh", b / 1000); set_("q1385", f, "sum_pct", pc(a, b))
    A["q1385"]["sentence"] = (f"Coal made more electricity in January 2026 than in January 2025 in {f['count']} of EIA's {f['held']} regions of the lower 48 "
                              f"({lst_(RGN[x] for x in hit)}); across the 13 it made {abs(f['sum_pct']):.1f}% less, {f['sum_2026_gwh'] / 1000:.1f} TWh against "
                              f"{f['sum_2025_gwh'] / 1000:.1f}.")

    # ================= BT2. Homes in the cold
    def jan_record(q, d, T, unit, what):
        V = {(s, y): float(v) for s, y, v in zip(d.s, d.y, d.v)}
        held = [s for s in ST51 if (s, "2026") in V and all((s, str(y)) in V for y in range(2001, 2026))]
        best = {s: max(V[(s, str(y))] for y in range(2001, 2026)) for s in held}
        hit = sorted(s for s in held if V[(s, "2026")] > best[s])
        rows = [row(T, f"{s}", what, f"{y}-01-01T00:00:00Z", V[(s, y)], f"{NAMES.get(s, 'the US')}: {what.replace('_', ' ')}, January {y} ({unit})", f"{s} {y}")
                for s in held + ["US"] for y in [str(x) for x in range(2001, 2027)] if (s, y) in V]
        return V, held, hit, rows

    def jan_figs(q, f, V, held, hit):
        set_(q, f, "held", len(held)); set_(q, f, "count", len(hit)); set_(q, f, "list", " ".join(hit))
        if ("US", "2026") in V:
            us = [V[("US", str(y))] for y in range(2001, 2026) if ("US", str(y)) in V]
            set_(q, f, "us_2026", V[("US", "2026")]); set_(q, f, "us_best_before", max(us)); set_(q, f, "us_2025", V[("US", "2025")])
            set_(q, f, "us_rank_2026", 1 + sum(1 for x in us if x > V[("US", "2026")]))
        set_(q, f, "us_sum_states_2026", sum(V[(s, "2026")] for s in held)); set_(q, f, "us_sum_states_2025", sum(V[(s, "2025")] for s in held))
        yr = {y: sum(V[(s, str(y))] for s in held) for y in range(2001, 2027)}
        set_(q, f, "sum_rank_2026", 1 + sum(1 for y in range(2001, 2026) if yr[y] > yr[2026]))
        set_(q, f, "sum_best_year", str(sorted(range(2001, 2027), key=lambda y: (-yr[y], y))[0]))

    T = "eia_gas_consumption_state_monthly"
    d = read(T, usecols=SER + ["geo"]); d = S(d, ["variable", "ts_utc", "geo"]); d["v"] = num(d.value)
    d = d[(d.variable == "consumption_residential") & (d.ts_utc.str[5:7] == "01") & d.v.notna()].copy()
    d["s"] = d.geo.str[3:].where(d.geo.str.startswith("US-"), d.geo.where(d.geo == "US", "")); d = d[d.s != ""]; d["y"] = d.ts_utc.str[:4]
    assert not d.duplicated(["s", "y"]).any()
    V, held, hit, rows = jan_record("q1386", d, T, "MMcf", "gas_delivered_to_homes")
    f = answer("q1386", QT["q1386"], "", [], rows, [T],
               "EIA's natural gas delivered to residential consumers by state (MMcf), January of each year 2001 to 2026; a state counts when January 2026 is "
               "above every January from 2001 to 2025. 2026's figures are EIA's first.")
    jan_figs("q1386", f, V, held, hit)
    A["q1386"]["sentence"] = (f"Homes burned more natural gas in January 2026 than in any January since 2001 in {f['count']} of the {f['held']} states "
                              f"(DC counted): {nms(f['list'])}. Across the country they burned {abs(pc(f['us_2026'], f['us_2025'])):.1f}% less than in January 2025, "
                              f"the {f['us_rank_2026']}th most of the 26 Januaries held.")

    T = "eia_retail_sales_monthly"
    d = read(T, usecols=SER); d = S(d, ["entity", "variable", "ts_utc"]); d["v"] = num(d.value)
    d = d[d.entity.str.match(r"^eia:retail_sales:[A-Z]{2}:RES$") & (d.ts_utc.str[5:7] == "01") & d.v.notna()].copy()
    d["s"] = d.entity.str.split(":").str[2]; d["y"] = d.ts_utc.str[:4]
    assert not d.duplicated(["s", "y"]).any()
    V, held, hit, rows = jan_record("q1387", d, T, "MWh", "electricity_sold_to_homes")
    f = answer("q1387", QT["q1387"], "", [], rows, [T],
               "EIA's retail sales of electricity to the residential sector by state (MWh), January of each year 2001 to 2026; a state counts when January 2026 "
               "is above every January from 2001 to 2025. 2026's figures are EIA's first.")
    jan_figs("q1387", f, V, held, hit)
    assert f["us_best_before"] == f["us_2025"]
    A["q1387"]["sentence"] = (f"Homes bought more electricity in January 2026 than in any January since 2001 in {f['count']} of the {f['held']} states held: "
                              f"{nms(f['list'])}. Across the country they bought {abs(pc(f['us_2026'], f['us_2025'])):.1f}% less than in January 2025, the "
                              f"record January.")

    T = "eia_primary_energy_monthly"
    d = read(T, usecols=SER); d = S(d, ["entity", "ts_utc"]); d["v"] = num(d.value)
    d = d[d.entity.isin(["eia:TETCBUS", "eia:RETCBUS"]) & d.v.notna()].copy(); d["e"] = d.entity.str[4:]; d["ym"] = d.ts_utc.str[:7]
    PE = {(e, m): float(v) for e, m, v in zip(d.e, d.ym, d.v)}
    rows = [row(T, f"eia:{e}", "consumption", f"{y}-{m:02d}-01T00:00:00Z", PE[(e, f"{y}-{m:02d}")], f"the US: {'all primary energy' if e == 'TETCBUS' else 'renewable energy'} consumed, {MONTH[m - 1]} {y} (TBtu)", f"{e} {y}-{m:02d}")
            for e in ("TETCBUS", "RETCBUS") for y in (2025, 2026) for m in range(1, 13) if (e, f"{y}-{m:02d}") in PE and (e, f"{2026}-{m:02d}") in PE]
    f = answer("q1388", QT["q1388"], "", [], rows, [T],
               "EIA's Monthly Energy Review: total primary energy consumption (TETCBUS) and total renewable energy consumption (RETCBUS), trillion Btu, each "
               "month of 2026 held against the same month of 2025. Primary energy counts fuels as burned, so electricity from wind and sun is counted as the "
               "review counts it.")
    for e in ("TETCBUS", "RETCBUS"):
        ms = [m for m in range(1, 13) if (e, f"2026-{m:02d}") in PE and (e, f"2025-{m:02d}") in PE]
        hit = [m for m in ms if PE[(e, f"2026-{m:02d}")] > PE[(e, f"2025-{m:02d}")]]
        set_("q1388", f, f"{e}_held", len(ms)); set_("q1388", f, f"{e}_count", len(hit)); set_("q1388", f, f"{e}_months", " ".join(f"{m:02d}" for m in hit))
        a, b = sum(PE[(e, f"2026-{m:02d}")] for m in ms), sum(PE[(e, f"2025-{m:02d}")] for m in ms)
        set_("q1388", f, f"{e}_2026", a); set_("q1388", f, f"{e}_2025", b); set_("q1388", f, f"{e}_pct", pc(a, b))
        for m in ms:
            set_("q1388", f, f"{e}_pct_{m:02d}", pc(PE[(e, f"2026-{m:02d}")], PE[(e, f"2025-{m:02d}")]))
    set_("q1388", f, "renew_share_2026", 100 * f["RETCBUS_2026"] / f["TETCBUS_2026"]); set_("q1388", f, "renew_share_2025", 100 * f["RETCBUS_2025"] / f["TETCBUS_2025"])
    A["q1388"]["sentence"] = (f"America used more energy than a year before in {f['TETCBUS_count']} of the {f['TETCBUS_held']} months from January to August "
                              f"2026 (March, April and August), and {abs(f['TETCBUS_pct']):.1f}% less over the eight; it used more renewable energy in all "
                              f"{f['RETCBUS_count']}, {f['RETCBUS_pct']:.1f}% more, {f['renew_share_2026']:.1f}% of the whole against {f['renew_share_2025']:.1f}%.")
    assert f["TETCBUS_months"] == "03 04 08"

    # ================= BT3. Power plants' fuel
    T = "eia_power_plant_fuel_costs"
    d = read(T, usecols=SER); d = S(d, ["entity", "variable", "ts_utc"]); d["v"] = num(d.value)
    d = d[(d.variable == "cost_per_mmbtu") & d.entity.str.match(r"^eia:plant_fuel_cost:[A-Z]+:NG$") & d.ts_utc.str[:7].isin(["2025-09", "2026-09"]) & d.v.notna()].copy()
    d["s"] = d.entity.str.split(":").str[2]; d["y"] = d.ts_utc.str[:4]
    FC = {(s, y): float(v) for s, y, v in zip(d.s, d.y, d.v)}
    held = [s for s in ST51 if (s, "2025") in FC and (s, "2026") in FC]
    rows = [row(T, f"eia:plant_fuel_cost:{s}:NG", "cost_per_mmbtu", f"{y}-09-01T00:00:00Z", FC[(s, y)], f"{NAMES.get(s, 'the US')}: natural gas delivered to power plants, September {y} (USD/MMBtu)", f"{s} {y}")
            for s in held + ["US"] for y in ("2025", "2026") if (s, y) in FC]
    f = answer("q1389", QT["q1389"], "", [], rows, [T],
               "EIA's average cost of natural gas delivered to power plants by state (USD a million Btu), September 2026 against September 2025, dollars as paid; "
               "EIA withholds a state's figure where few plants report, so only the states with both months are counted. One month's cost moves with a few "
               "large purchases.")
    hit = sorted(s for s in held if FC[(s, "2026")] > FC[(s, "2025")])
    set_("q1389", f, "held", len(held)); set_("q1389", f, "count", len(hit)); set_("q1389", f, "list", " ".join(hit))
    set_("q1389", f, "list_lower", " ".join(sorted(s for s in held if FC[(s, "2026")] < FC[(s, "2025")])))
    set_("q1389", f, "us_2026", FC[("US", "2026")]); set_("q1389", f, "us_2025", FC[("US", "2025")]); set_("q1389", f, "us_pct", pc(FC[("US", "2026")], FC[("US", "2025")]))
    ch = {s: pc(FC[(s, "2026")], FC[(s, "2025")]) for s in held}
    set_("q1389", f, "most_up", first_max(ch)); set_("q1389", f, "most_up_pct", ch[first_max(ch)]); set_("q1389", f, "most_down", first_min(ch)); set_("q1389", f, "most_down_pct", ch[first_min(ch)])
    A["q1389"]["sentence"] = (f"Power plants paid more for natural gas in September 2026 than in September 2025 in {f['count']} of the {f['held']} states EIA "
                              f"gives for both months, and less in {len(f['list_lower'].split())}; across the country ${f['us_2026']:.2f} a million Btu against "
                              f"${f['us_2025']:.2f}, {f['us_pct']:.1f}% more.")

    T = "eia_power_fuel_stocks_monthly"
    d = read(T, usecols=SER); d = S(d, ["entity", "ts_utc"]); d["v"] = num(d.value)
    d = d[d.entity.str.match(r"^eia_power_stocks:[A-Z]+:98:COL$") & d.ts_utc.str[:7].isin(["2025-07", "2026-07"]) & d.v.notna()].copy()
    d["s"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    FS = {(s, y): float(v) for s, y, v in zip(d.s, d.y, d.v)}
    held = [s for s in ST51 if (s, "2025") in FS and (s, "2026") in FS and FS[(s, "2025")] > 0]
    rows = [row(T, f"eia_power_stocks:{s}:98:COL", "stocks", f"{y}-07-01T00:00:00Z", FS[(s, y)], f"{NAMES.get(s, 'the US')}: coal held by power plants, end of July {y} (short tons)", f"{s} {y}")
            for s in held + ["US"] for y in ("2025", "2026") if (s, y) in FS]
    f = answer("q1390", QT["q1390"], "", [], rows, [T],
               "EIA's coal stocks (excluding waste coal) at power plants of the electric power sector by state at the end of July, short tons; states with a "
               "stock above zero in July 2025 and a figure in both years.")
    hit = sorted(s for s in held if FS[(s, "2026")] < FS[(s, "2025")])
    set_("q1390", f, "held", len(held)); set_("q1390", f, "count", len(hit)); set_("q1390", f, "list", " ".join(hit))
    set_("q1390", f, "list_more", " ".join(sorted(s for s in held if FS[(s, "2026")] > FS[(s, "2025")])))
    set_("q1390", f, "us_2026_mt", FS[("US", "2026")] / 1e6); set_("q1390", f, "us_2025_mt", FS[("US", "2025")] / 1e6); set_("q1390", f, "us_pct", pc(FS[("US", "2026")], FS[("US", "2025")]))
    A["q1390"]["sentence"] = (f"Power plants held less coal at the end of July 2026 than a year before in {f['count']} of the {f['held']} states that held any, "
                              f"and more in {len(f['list_more'].split())}; across the country {f['us_2026_mt']:.1f} million tons against {f['us_2025_mt']:.1f}, "
                              f"all but level.")

    T = "eia_capacity_factors_monthly"
    d = S(read(T, usecols=["ts_utc"]), ["ts_utc"])
    f = answer("q1391", QT["q1391"],
               "Refused: EIA's capacity factors as the ERW holds them (eia_capacity_factors_monthly) run from January 2023 to December 2025; they hold no month of "
               "2026 and none of 2019, so neither year's months can be counted.", [], [], [T], "", status="refused")
    set_("q1391", f, "first_month", min(d.ts_utc.str[:7])); set_("q1391", f, "last_month", max(d.ts_utc.str[:7]))

    T = "eia_lng_exports_monthly"
    d = read(T, usecols=SER); d = S(d, ["entity", "variable", "ts_utc"]); d["v"] = num(d.value)
    d = d[(d.variable == "export_volume") & d.v.notna() & d.ts_utc.str[:4].isin(["2025", "2026"]) & (d.ts_utc.str[5:7].astype(int) <= 9)].copy()
    d["t"] = d.entity.str.split("_").str[3].str.split("-").str[0]; d["y"] = d.ts_utc.str[:4]
    g = d.groupby(["t", "y"]).v.sum()
    LV = {k: float(v) for k, v in g.items()}
    ts = sorted(t for t in set(d.t) if LV.get((t, "2025"), 0) > 0 or LV.get((t, "2026"), 0) > 0)
    rows = [row(T, x, "export_volume", r_ts, float(v), f"{LNG.get(t_, t_)}: LNG shipped, {r_ts[:7]} (MMcf)", f"{t_} {r_ts[:7]}")
            for x, t_, r_ts, v in zip(d.entity, d.t, d.ts_utc, d.v) if t_ in ts]
    f = answer("q1392", QT["q1392"], "", [], rows, [T],
               "EIA's liquefied natural gas exports by terminal (MMcf), summed over January to September; a month with no row ships nothing; terminals that "
               "shipped in either span. Golden Pass shipped first in 2026.")
    hit = sorted(t for t in ts if LV.get((t, "2026"), 0) > LV.get((t, "2025"), 0))
    set_("q1392", f, "held", len(ts)); set_("q1392", f, "count", len(hit)); set_("q1392", f, "list", " ".join(hit))
    set_("q1392", f, "new_2026", " ".join(t for t in ts if LV.get((t, "2025"), 0) == 0))
    for t in ts:
        set_("q1392", f, f"{t}_2026_bcf", LV.get((t, "2026"), 0.0) / 1000); set_("q1392", f, f"{t}_2025_bcf", LV.get((t, "2025"), 0.0) / 1000)
    a, b = sum(LV.get((t, "2026"), 0) for t in ts), sum(LV.get((t, "2025"), 0) for t in ts)
    set_("q1392", f, "all_2026_bcf", a / 1000); set_("q1392", f, "all_2025_bcf", b / 1000); set_("q1392", f, "all_pct", pc(a, b))
    A["q1392"]["sentence"] = (f"{f['count']} of America's {f['held']} LNG export terminals shipped more from January to September 2026 than in the same months "
                              f"of 2025, Golden Pass for the first time; Freeport and Cove Point shipped less. All together {f['all_2026_bcf']:,.0f} billion "
                              f"cubic feet against {f['all_2025_bcf']:,.0f}, {f['all_pct']:.1f}% more; Plaquemines alone nearly doubled.")
    assert sorted(set(ts) - set(hit)) == ["YCPT", "YFPT"] and f["YPLAQ_2026_bcf"] > 1.85 * f["YPLAQ_2025_bcf"]

    # ================= BT4. What made the electricity
    T = "eia_state_generation_monthly"
    d = read(T, usecols=SER); d = S(d, ["entity", "ts_utc"]); d["v"] = num(d.value)
    d = d[d.ts_utc.str[:4].isin(["2019", "2026"]) & (d.ts_utc.str[5:7].astype(int) <= 9) & d.v.notna()].copy()
    p = d.entity.str.split(":"); d = d[p.str.len() == 4].copy(); p = d.entity.str.split(":")
    d["s"] = p.str[2]; d["fu"] = p.str[3]; d["y"] = d.ts_utc.str[:4]
    GH = {(s, y): n for (s, y), n in d[d.fu == "ALL"].groupby(["s", "y"]).size().items()}
    GS = {k: float(v) for k, v in d.groupby(["s", "fu", "y"]).v.sum().items()}

    def gs(s, fu, y):
        return GS.get((s, fu, y), 0.0)
    rows = [row(T, f"eia:generation:{s}:{fu}", "net_generation", f"{y}-01-01T00:00:00Z", gs(s, fu, y), f"{NAMES.get(s, 'the US')}: {fu}, January to September {y} (MWh)", f"{s} {fu} {y}")
            for s in ST51 + ["US"] for fu in ("ALL", "SUN", "COW", "NG") for y in ("2019", "2026")]
    f = answer("q1393", QT["q1393"], "", [], rows, [T],
               "EIA's net generation by state and fuel (Electric Power Monthly): utility-scale solar (SUN; small-scale rooftop solar, DPV, left out) against coal "
               "(COW), summed over January to September; a state with no coal row made none; the 50 states and DC. 2026's months are EIA's first figures.")
    for y in ("2019", "2026"):
        held = [s for s in ST51 if GH.get((s, y), 0) == 9]
        hit = sorted(s for s in held if gs(s, "SUN", y) > gs(s, "COW", y))
        set_("q1393", f, f"held_{y}", len(held)); set_("q1393", f, f"count_{y}", len(hit)); set_("q1393", f, f"list_{y}", " ".join(hit))
        set_("q1393", f, f"no_coal_{y}", sum(1 for s in held if gs(s, "COW", y) == 0))
        set_("q1393", f, f"us_sun_{y}_twh", gs("US", "SUN", y) / 1e6); set_("q1393", f, f"us_cow_{y}_twh", gs("US", "COW", y) / 1e6)
    set_("q1393", f, "both_coal_2026", " ".join(s for s in f["list_2026"].split() if gs(s, "COW", "2026") > 0))
    for y in ("2019", "2026"):
        big = [s for s in ST51 if GH.get((s, y), 0) == 9 and gs(s, "COW", y) >= 1e6]
        set_("q1393", f, f"bigcoal_{y}", len(big)); set_("q1393", f, f"bigcoal_solar_{y}", " ".join(s for s in big if gs(s, "SUN", y) > gs(s, "COW", y)))
    t2 = read(T, usecols=SER); t2 = S(t2, ["entity", "ts_utc"]); t2["v"] = num(t2.value)
    t2 = t2[t2.entity.isin(["eia:generation:TX:SUN", "eia:generation:TX:COW"]) & (t2.ts_utc.str[:4] >= "2019") & (t2.ts_utc.str[:4] <= "2026") & t2.v.notna()].copy()
    t2["fu"] = t2.entity.str.split(":").str[3]; t2["ym"] = t2.ts_utc.str[:7]
    TX = {(a, b): float(v) for (a, b), v in t2.groupby(["fu", "ym"]).v.sum().items()}
    CSVROWS["q1393"] = CSVROWS["q1393"] + [row(T, f"eia:generation:TX:{a}", "net_generation", f"{b}-01T00:00:00Z", v, f"Texas: {a}, {b} (MWh)", f"TX {a} {b}") for (a, b), v in sorted(TX.items())]
    for y in range(2019, 2027):
        for fu in ("SUN", "COW"):
            set_("q1393", f, f"tx_{fu.lower()}_{y}_twh", sum(TX.get((fu, f"{y}-{m:02d}"), 0.0) for m in range(1, 10)) / 1e6)
    set_("q1393", f, "tx_months_solar_2026", " ".join(f"{m:02d}" for m in range(1, 10) if TX.get(("SUN", f"2026-{m:02d}"), 0.0) > TX.get(("COW", f"2026-{m:02d}"), 0.0)))
    set_("q1393", f, "tx_sun_2025_year_twh", sum(TX.get(("SUN", f"2025-{m:02d}"), 0.0) for m in range(1, 13)) / 1e6)
    set_("q1393", f, "tx_cow_2025_year_twh", sum(TX.get(("COW", f"2025-{m:02d}"), 0.0) for m in range(1, 13)) / 1e6)
    A["q1393"]["sentence"] = (f"Solar farms made more electricity than coal from January to September 2026 in {f['count_2026']} states (DC counted), against "
                              f"{f['count_2019']} in the same months of 2019; in {len(f['both_coal_2026'].split())} of the {f['count_2026']} coal still ran "
                              f"({nms(f['both_coal_2026'])}). Across the country solar made {f['us_sun_2026_twh']:.0f} TWh, coal {f['us_cow_2026_twh']:.0f}.")

    f = answer("q1394", QT["q1394"], "", [], rows, [T],
               "The same table: natural gas (NG) over all fuels (ALL), summed over January to September; the 50 states and DC holding every month's total.")
    for y in ("2019", "2026"):
        held = [s for s in ST51 if GH.get((s, y), 0) == 9]
        sh = {s: 100 * gs(s, "NG", y) / gs(s, "ALL", y) for s in held}
        hit = sorted(s for s in held if sh[s] >= 50)
        set_("q1394", f, f"held_{y}", len(held)); set_("q1394", f, f"count_{y}", len(hit)); set_("q1394", f, f"list_{y}", " ".join(hit))
        set_("q1394", f, f"us_share_{y}", 100 * gs("US", "NG", y) / gs("US", "ALL", y))
        if y == "2026":
            set_("q1394", f, "top", first_max(sh)); set_("q1394", f, "top_share", sh[first_max(sh)])
            for s in ("TX", "FL", "PA"):
                set_("q1394", f, f"{s}_share_2026", sh[s])
    A["q1394"]["sentence"] = (f"Natural gas made half or more of the electricity from January to September 2026 in {f['count_2026']} states, against "
                              f"{f['count_2019']} (DC counted) in the same months of 2019; Ohio and Pennsylvania joined, DC, New Jersey, Oklahoma and Texas fell "
                              f"below. Across the country gas made {f['us_share_2026']:.1f}%, against {f['us_share_2019']:.1f}%.")
    assert sorted(set(f["list_2026"].split()) - set(f["list_2019"].split())) == ["OH", "PA"] and sorted(set(f["list_2019"].split()) - set(f["list_2026"].split())) == ["DC", "NJ", "OK", "TX"]

    T = "caiso_curtailment_daily"
    d = read(T, usecols=SER); d = S(d, ["variable", "ts_utc"]); d["v"] = num(d.value)
    d = d[d.variable.isin(["curtailed_solar_mwh", "curtailed_wind_mwh"]) & d.v.notna()].copy(); d["day"] = d.ts_utc.str[:10]
    CU = {k: float(v) for k, v in d.groupby("day").v.sum().items()}
    rows = [row(T, "caiso:ISO", "curtailed_solar_and_wind_mwh", f"{x}T00:00:00Z", v, f"California ISO: solar and wind curtailed on {x} (MWh)", f"day {x}")
            for x, v in CU.items() if x[:4] in ("2025", "2026") and x[5:] <= "12-12"]
    f = answer("q1395", QT["q1395"], "", [], rows, [T],
               "CAISO's daily curtailment of wind and solar (MWh, both summed, local and system), 1 January to 12 December of each year; a day counts at "
               "10,000 MWh or more.")
    for y in ("2025", "2026"):
        ds = [x for x in CU if x[:4] == y and x[5:] <= "12-12"]
        hit = [x for x in ds if CU[x] >= 10000]
        set_("q1395", f, f"held_{y}", len(ds)); set_("q1395", f, f"count_{y}", len(hit)); set_("q1395", f, f"total_{y}_gwh", sum(CU[x] for x in ds) / 1000)
        mx = first_max({x: CU[x] for x in ds}); set_("q1395", f, f"max_{y}", CU[mx]); set_("q1395", f, f"max_day_{y}", mx)
        set_("q1395", f, f"months_{y}", " ".join(sorted({x[5:7] for x in hit})))
        for m in range(1, 13):
            set_("q1395", f, f"count_{y}_{m:02d}", sum(1 for x in hit if int(x[5:7]) == m))
    A["q1395"]["sentence"] = (f"California's grid threw away 10,000 MWh or more of solar and wind power on {f['count_2026']} days from 1 January to 12 December "
                              f"2026, against {f['count_2025']} in the same days of 2025, and {f['total_2026_gwh']:,.0f} GWh in all against "
                              f"{f['total_2025_gwh']:,.0f}; {f['count_2026_11']} of the days fell in November, none of 2025's.")
    assert f["count_2025_11"] == 0

    # ================= BT5. The year's new plants and closures
    T = "eia860m_operating_generators"
    d = read(T, usecols=["state", "capacity_mw", "operating_year", "operating_month"])
    d["y"] = num(d.operating_year); d["c"] = num(d.capacity_mw); d["state"] = d.state.astype(str)
    d = d[d.y.isin([2025, 2026]) & d.c.notna() & d.state.isin(ST51)].copy(); d["y"] = d.y.astype(int).astype(str)
    g = d.groupby(["state", "y"]).c.sum()
    OP = {k: float(v) for k, v in g.items()}
    st = sorted(set(d.state))
    rows = [row(T, f"eia860m:state:{s}", "capacity_mw_began", f"{y}-01-01T00:00:00Z", OP.get((s, y), 0.0), f"{NAMES[s]}: nameplate MW that began operating in {y} (to October for 2026)", f"{s} {y}")
            for s in st for y in ("2025", "2026")]
    f = answer("q1396", QT["q1396"], "", [], rows, [T],
               "EIA-860M's operating generators as the ERW holds them, October 2026's list (the newest; the question's \"December\" list is not held): "
               "nameplate MW by state of the generators whose operating year is 2026 (January to October) against 2025 (the whole year). Two months of 2026 are "
               "still to come, and December is the month most new plants aim for.")
    hit = sorted(s for s in st if OP.get((s, "2026"), 0) > OP.get((s, "2025"), 0))
    set_("q1396", f, "states_any", len(st)); set_("q1396", f, "count", len(hit)); set_("q1396", f, "list", " ".join(hit))
    set_("q1396", f, "last_month_2026", str(int(num(d[d.y == "2026"].operating_month).max())))
    set_("q1396", f, "us_2026_gw", sum(OP.get((s, "2026"), 0) for s in st) / 1000); set_("q1396", f, "us_2025_gw", sum(OP.get((s, "2025"), 0) for s in st) / 1000)
    set_("q1396", f, "gens_2026", int((d.y == "2026").sum())); set_("q1396", f, "gens_2025", int((d.y == "2025").sum()))
    for s in ("TX", "CA", "AZ", "OH", "VA"):
        set_("q1396", f, f"{s}_2026_mw", OP.get((s, "2026"), 0.0)); set_("q1396", f, f"{s}_2025_mw", OP.get((s, "2025"), 0.0))
    A["q1396"]["sentence"] = (f"In EIA's list of October 2026 (the newest held), more generating capacity had begun operating from January to October 2026 than "
                              f"in all of 2025 in {f['count']} of the {f['states_any']} states with any; across the country {f['us_2026_gw']:.1f} GW against "
                              f"{f['us_2025_gw']:.1f}, with November and December still to come.")

    T = "eia860m_planned_generators"
    d = read(T, usecols=["state", "capacity_mw", "planned_operation_date", "technology_group", "energy_source"])
    d = S(d, ["state", "planned_operation_date", "technology_group", "energy_source"]); d["c"] = num(d.capacity_mw)
    d["m"] = d.planned_operation_date.str[:7]; d = d[d.m.isin(["2026-11", "2026-12"]) & d.c.notna()].copy()
    g = d.groupby(["state", "m"]).c.sum()
    PL = {k: float(v) for k, v in g.items()}
    st = sorted({s for s, m in PL if m == "2026-12"})
    rows = [row(T, f"eia860m:state:{s}", "capacity_mw_planned", f"{m}-01T00:00:00Z", v, f"{NAMES.get(s, s)}: nameplate MW planned to begin operating in {m}", f"{s} {m}")
            for (s, m), v in PL.items()]
    f = answer("q1397", QT["q1397"], "", [], rows, [T],
               "EIA-860M's planned generators (planned and under construction) in October 2026's list, the newest held: nameplate MW by state with a planned "
               "operation date in December 2026, against November 2026. A planned date is the owner's and often slips into the next year.")
    hit = sorted(s for s in st if PL[(s, "2026-12")] >= 100)
    set_("q1397", f, "states_any", len(st)); set_("q1397", f, "count", len(hit)); set_("q1397", f, "list", " ".join(hit))
    dec = float(d[d.m == "2026-12"].c.sum()); nov = float(d[d.m == "2026-11"].c.sum())
    set_("q1397", f, "dec_gw", dec / 1000); set_("q1397", f, "nov_gw", nov / 1000); set_("q1397", f, "dec_share", 100 * dec / (dec + nov))
    set_("q1397", f, "gens_dec", int((d.m == "2026-12").sum())); set_("q1397", f, "gens_nov", int((d.m == "2026-11").sum()))
    dd = d[d.m == "2026-12"].copy(); dd["k"] = dd.technology_group.where(dd.technology_group != "", dd.energy_source)
    tg = {k: float(v) for k, v in dd.groupby("k").c.sum().items()}
    for t in order(tg)[:4]:
        set_("q1397", f, f"tech_{t}_gw", tg[t] / 1000)
    pd_ = {s: PL[(s, "2026-12")] for s in st}
    set_("q1397", f, "top", first_max(pd_)); set_("q1397", f, "top_mw", pd_[first_max(pd_)])
    A["q1397"]["sentence"] = (f"In EIA's list of October 2026, generators totalling 100 MW or more are planned to begin operating in December 2026 in "
                              f"{f['count']} states; {f['dec_gw']:.1f} GW in all, {f['dec_share']:.0f}% of the megawatts dated for the last two months of the "
                              f"year, {f['tech_solar_gw']:.1f} GW of it solar and {f['tech_storage_gw']:.1f} GW batteries; Texas alone {f['top_mw']:,.0f} MW.")
    assert f["top"] == "TX"

    T = "eia860m_retired_generators_all"
    d = read(T, usecols=["state", "capacity_mw", "energy_source", "retirement_date"])
    d = S(d, ["state", "energy_source", "retirement_date"]); d["c"] = num(d.capacity_mw).fillna(0)
    d = d[d.energy_source.isin(["BIT", "SUB", "LIG", "RC", "WC", "ANT", "SC"]) & d.state.isin(ST51) & (d.retirement_date != "")].copy(); d["y"] = d.retirement_date.str[:4]
    rows = [row(T, f"eia860m:state:{s}", "coal_mw_retired", f"{y}-01-01T00:00:00Z", float(v), f"{NAMES[s]}: coal generators retired in {y} (MW)", f"{s} {y}")
            for (s, y), v in d.groupby(["state", "y"]).c.sum().items() if "2015" <= y <= "2026"]
    f = answer("q1398", QT["q1398"], "", [], rows, [T],
               "EIA-860M's retired generators (August 2026's list, every retirement EIA keeps): generators burning coal (bituminous, subbituminous, lignite, "
               "refined, waste, anthracite and synthetic coal) by state and the year of the retirement date.")
    for y in [str(x) for x in range(2015, 2027)]:
        set_("q1398", f, f"count_{y}", int(d[d.y == y].state.nunique())); set_("q1398", f, f"gw_{y}", float(d[d.y == y].c.sum()) / 1000)
    set_("q1398", f, "list_2025", " ".join(sorted(set(d[d.y == "2025"].state)))); set_("q1398", f, "list_2015", " ".join(sorted(set(d[d.y == "2015"].state))))
    T2 = "eia860m_operating_generators"
    o = read(T2, usecols=["plant_id", "generator_id", "state", "capacity_mw", "energy_source", "planned_retirement_date"])
    o = S(o, ["plant_id", "generator_id", "state", "energy_source", "planned_retirement_date"]); o["c"] = num(o.capacity_mw).fillna(0); o["y"] = o.planned_retirement_date.str[:4]
    o = o[o.energy_source.isin(["BIT", "SUB", "LIG", "RC", "WC", "ANT", "SC"]) & o.state.isin(ST51) & o.y.isin(["2026", "2027"])].copy()
    CSVROWS["q1398"] = CSVROWS["q1398"] + [row(T2, f"eia860m:{r.plant_id}:{r.generator_id}", "coal_mw_planned_retirement", f"{r.planned_retirement_date[:7]}-01T00:00:00Z", float(r.c),
                                              f"{NAMES[r.state]}: coal generator {r.plant_id} {r.generator_id}, planned to retire {r.planned_retirement_date[:7]} (MW)", f"{r.state} {r.plant_id} {r.generator_id}") for r in o.itertuples()]
    for y in ("2026", "2027"):
        set_("q1398", f, f"planned_gw_{y}", float(o[o.y == y].c.sum()) / 1000); set_("q1398", f, f"planned_units_{y}", int((o.y == y).sum()))
        set_("q1398", f, f"planned_list_{y}", " ".join(sorted(set(o[o.y == y].state))))
    A["q1398"]["tables"] = [T, T2]
    A["q1398"]["careful"] += (" The coal generators dated to retire in 2026 and 2027 are EIA-860M's operating generators (October 2026's list) by the year of their "
                              "planned retirement date; a planned date can move.")
    A["q1398"]["sentence"] = (f"A coal generator retired in {f['count_2025']} states in 2025 ({nms(f['list_2025'])}), {f['gw_2025']:.1f} GW in all, against "
                              f"{f['count_2015']} states and {f['gw_2015']:.1f} GW in 2015, the fewest states of any year from 2015; EIA's list of August 2026 "
                              f"shows none yet in 2026.")
    assert min(range(2015, 2026), key=lambda y: (f[f"count_{y}"], y)) == 2025

    # ================= BT6. The world
    T = "eurostat_electricity_monthly"
    d = read(T, usecols=SER); d = S(d, ["entity", "variable", "ts_utc"]); d["v"] = num(d.value)
    d = d[(d.variable == "flow:AIM") & d.ts_utc.str[:7].isin(["2025-01", "2026-01"]) & d.v.notna()].copy()
    d["c"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    EV = {(c, y): float(v) for c, y, v in zip(d.c, d.y, d.v)}
    held = [c for c in EU if (c, "2025") in EV and (c, "2026") in EV]
    rows = [row(T, f"eurostat_elec:{c}", "flow:AIM", f"{y}-01-01T00:00:00Z", EV[(c, y)], f"{EUN.get(c, 'the EU')}: electricity available for the internal market, January {y} (MWh)", f"{c} {y}")
            for c in held + ["EU27_2020"] for y in ("2025", "2026") if (c, y) in EV]
    f = answer("q1399", QT["q1399"], "", [], rows, [T],
               "Eurostat's monthly electricity available for the internal market (nrg_cb_em, AIM: production plus imports less exports), MWh, January 2026 "
               "against January 2025, the 27 EU countries. Monthly figures are Eurostat's first and are revised.")
    hit = sorted(c for c in held if EV[(c, "2026")] > EV[(c, "2025")])
    set_("q1399", f, "held", len(held)); set_("q1399", f, "count", len(hit)); set_("q1399", f, "list", " ".join(hit))
    set_("q1399", f, "missing", " ".join(c for c in EU if c not in held))
    set_("q1399", f, "eu_pct", pc(EV[("EU27_2020", "2026")], EV[("EU27_2020", "2025")])); set_("q1399", f, "eu_2026_twh", EV[("EU27_2020", "2026")] / 1e6)
    ch = {c: pc(EV[(c, "2026")], EV[(c, "2025")]) for c in held}
    set_("q1399", f, "most_up", first_max(ch)); set_("q1399", f, "most_up_pct", ch[first_max(ch)]); set_("q1399", f, "most_down", first_min(ch)); set_("q1399", f, "most_down_pct", ch[first_min(ch)])
    for c in ("DE", "FR", "IT", "ES", "PL"):
        set_("q1399", f, f"{c}_pct", ch[c])
    A["q1399"]["sentence"] = (f"More electricity was available for use in January 2026 than in January 2025 in {f['count']} of the 27 EU countries (all but "
                              f"{lst_(EUN[c] for c in EU if c in held and c not in hit)}); the EU as a whole {f['eu_pct']:.1f}% more, Germany "
                              f"{f['DE_pct']:.1f}%, France {f['FR_pct']:.1f}%.")

    T = "eia_net_imports_monthly"
    d = read(T, usecols=SER + ["x_partner"], ); d = S(d, ["variable", "ts_utc", "x_partner"]); d["v"] = num(d.value)
    d = d[(d.variable == "net_imports_crude_and_products") & (d.ts_utc.str[5:7] == "07") & d.v.notna()].copy(); d["y"] = d.ts_utc.str[:4]
    w = d[d.x_partner == "NUS-Z00"]; d = d[d.x_partner.str.fullmatch(r"[A-Z]{3}")]
    NI = {(p, y): float(v) for p, y, v in zip(d.x_partner, d.y, d.v)}; WI = {y: float(v) for y, v in zip(w.y, w.v)}
    rows = [row(T, x, "net_imports_crude_and_products", t_, float(v), f"{p}: net imports of crude oil and products, {t_[:7]} (kbbl/d)", f"{p} {t_[:4]}")
            for x, p, t_, v in zip(d.entity, d.x_partner, d.ts_utc, d.v)]
    f = answer("q1400", QT["q1400"], "", [], rows, [T],
               "EIA's US net imports of crude oil and petroleum products by partner country (thousand barrels a day; imports less exports, a negative value a net "
               "export from the US), July of each year; partners with an ISO alpha-3 code (EIA's areas such as OPEC left out). The number of partners EIA lists "
               "moves from year to year.")
    for y in [str(x) for x in range(2010, 2027)]:
        ps = [p for (p, yy) in NI if yy == y]
        set_("q1400", f, f"held_{y}", len(ps)); set_("q1400", f, f"count_{y}", sum(1 for p in ps if NI[(p, y)] < 0))
        set_("q1400", f, f"world_{y}", WI[y])
    set_("q1400", f, "list_2026_top", " ".join(sorted((p for (p, yy) in NI if yy == "2026" and NI[(p, yy)] < 0), key=lambda p: (NI[(p, "2026")], p))[:8]))
    for p in ("CAN", "MEX", "NLD", "CHN", "JPN", "SAU"):
        set_("q1400", f, f"{p}_2026", NI[(p, "2026")]); set_("q1400", f, f"{p}_2010", NI[(p, "2010")])
    A["q1400"]["sentence"] = (f"America sent more crude oil and petroleum products to {f['count_2026']} of the {f['held_2026']} countries EIA lists for July "
                              f"2026 than it bought from them, against {f['count_2010']} of {f['held_2010']} in July 2010; over all it sold "
                              f"{abs(f['world_2026']) / 1000:.1f} million barrels a day more than it bought, where in July 2010 it bought "
                              f"{f['world_2010'] / 1000:.1f} million more than it sold. The largest net buyers: the Netherlands, Japan, China and Mexico.")
    assert f["list_2026_top"].split()[:4] == ["NLD", "JPN", "CHN", "MEX"]
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bt.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBT.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
