"""Chain 920, Part BR, route 1: answer the twenty questions of questions_br.md (q1341 to q1360) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1341.csv to q1360.csv,
their .py and .do files, and answersBR.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_br.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1341, 1361)]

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
    for l_ in open("C:/Users/Shared/Documents/erw-w3/docs/state/c920/questions_br.md", encoding="utf-8"):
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

    def bn(lst):
        xs = [BA.get(b, b) for b in lst]
        return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

    def lst_(xs):
        xs = list(xs)
        return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

    def day_(x):
        return f"{int(x[8:10])} {MONTH[int(x[5:7]) - 1]} {x[:4]}"

    # ================= BR1. Electricity use, state by state and grid by grid
    # ---------------- q1341
    T = "eia930_daily_demand"
    d = read(T, usecols=SER); d = d[d.variable == "demand_mwh"].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    d["b"] = d.entity.str[7:]; d["day"] = d.ts_utc.str[:10]; d["y"] = d.day.str[:4]
    D930 = d
    yrs = d.groupby("b").y.agg(lambda s: set(s))
    ops = sorted(b for b in yrs.index if b not in REG930 and all(str(y) in yrs[b] for y in range(2019, 2027)))
    old = d[(d.y >= "2019") & (d.y <= "2025")]; new = d[(d.y == "2026") & (d.day <= "2026-12-13")]
    rec = {}
    for b in ops + ["US48"]:
        o = dict(zip(old[old.b == b].day, old[old.b == b].v)); n_ = dict(zip(new[new.b == b].day, new[new.b == b].v))
        rec[b] = (first_max(o), o[first_max(o)], first_max(n_), n_[first_max(n_)])
    hit = [b for b in ops if rec[b][3] > rec[b][1]]
    rows = []
    for b in hit + ["US48"]:
        od, ov, nd, nv = rec[b]
        rows += [row(T, f"eia930:{b}", "demand_mwh", f"{od}T00:00:00Z", ov, f"{BA.get(b, 'the lower 48')}: busiest day of 2019 to 2025 (MWh)", f"{b} old"),
                 row(T, f"eia930:{b}", "demand_mwh", f"{nd}T00:00:00Z", nv, f"{BA.get(b, 'the lower 48')}: busiest day of 2026 to 13 December (MWh)", f"{b} 2026")]
    f = answer("q1341", QT["q1341"], "", [], rows, [T],
               "EIA-930's daily demand of each balancing authority (the grid operator that keeps supply and demand matched in its area), MWh over the day, as EIA "
               "sums its hours; EIA's regions and the lower 48 are sums and are left out of the count. Operators held in every year 2019 to 2026. The table lacks "
               "30 October and 5 and 6 November 2026 for every operator. EIA-930's daily figures include hours an operator reported wrongly; a record day is "
               "shown with its date so it can be checked against the operator's own.")
    set_("q1341", f, "held", len(ops)); set_("q1341", f, "days_held_2026", int((new.b == "US48").sum()))
    for b in hit:
        od, ov, nd, nv = rec[b]
        set_("q1341", f, f"{b}_2026_day", nd); set_("q1341", f, f"{b}_2026_mwh", nv); set_("q1341", f, f"{b}_old_day", od); set_("q1341", f, f"{b}_old_mwh", ov)
        set_("q1341", f, f"{b}_rise_pct", pc(nv, ov))
    od, ov, nd, nv = rec["US48"]
    set_("q1341", f, "us48_2026_day", nd); set_("q1341", f, "us48_2026_mwh", nv); set_("q1341", f, "us48_old_day", od); set_("q1341", f, "us48_old_mwh", ov)
    set_("q1341", f, "count", len(hit)); set_("q1341", f, "list", " ".join(hit))
    set_("q1341", f, "count_jul_aug", sum(1 for b in hit if rec[b][2][5:7] in ("07", "08")))
    set_("q1341", f, "count_rise_over_10", sum(1 for b in hit if pc(rec[b][3], rec[b][1]) >= 10))
    h1 = [b for b in hit if pc(rec[b][3], rec[b][1]) >= 1]
    set_("q1341", f, "count_1pct", len(h1)); set_("q1341", f, "list_1pct", " ".join(h1))
    for b in ("CISO", "ERCO", "ISNE", "MISO", "NYIS", "PJM", "SWPP"):
        o = dict(zip(old[old.b == b].day, old[old.b == b].v)); n_ = dict(zip(new[new.b == b].day, new[new.b == b].v))
        set_("q1341", f, f"{b}_vs_old_pct", pc(n_[first_max(n_)], o[first_max(o)])); set_("q1341", f, f"{b}_new_day", first_max(n_)); set_("q1341", f, f"{b}_best_old_day", first_max(o))
        if b not in hit:
            CSVROWS["q1341"] += [row(T, f"eia930:{b}", "demand_mwh", f"{first_max(o)}T00:00:00Z", o[first_max(o)], f"{BA[b]}: busiest day of 2019 to 2025 (MWh)", f"{b} old"),
                                 row(T, f"eia930:{b}", "demand_mwh", f"{first_max(n_)}T00:00:00Z", n_[first_max(n_)], f"{BA[b]}: busiest day of 2026 to 13 December (MWh)", f"{b} 2026")]
    u48 = d[(d.b == "US48") & (d.y >= "2019") & (d.day <= "2026-12-13")]
    for y in range(2019, 2027):
        uu = dict(zip(u48[u48.y == str(y)].day, u48[u48.y == str(y)].v))
        set_("q1341", f, f"us48_max_{y}", uu[first_max(uu)]); set_("q1341", f, f"us48_max_day_{y}", first_max(uu))
        CSVROWS["q1341"].append(row(T, "eia930:US48", "demand_mwh_year_max", f"{first_max(uu)}T00:00:00Z", uu[first_max(uu)], f"the lower 48: busiest day of {y}{' to 13 December' if y == 2026 else ''} (MWh)", f"US48 max {y}"))
    big = [b for b in order({b: rec[b][3] for b in hit})[:6]]
    winter = [b for b in hit if rec[b][2][5:7] in ("01", "02", "12")]
    A["q1341"]["sentence"] = (f"Of the {f['held']} grid operators EIA has reported every year since 2019, {f['count']} had a busier day in 2026 (to 13 December) than any "
                              f"day of 2019 to 2025, among them {bn(big)}. {f['count_jul_aug']} of the {f['count']} records fell in July or August, "
                              f"{len(winter)} in winter ({bn(winter)}). The lower 48 as a whole did not set one: its busiest day "
                              f"of 2026, {day_(f['us48_2026_day'])}, was {abs(pc(f['us48_2026_mwh'], f['us48_old_mwh'])):.1f}% short of {day_(f['us48_old_day'])}.")

    # ---------------- q1342
    days26 = [x.strftime("%Y-%m-%d") for x in pd.date_range("2026-01-01", "2026-12-13")]
    us26 = set(d[(d.b == "US48")].day)
    miss = [x for x in days26 if x not in us26]; days26 = [x for x in days26 if x in us26]; days19 = ["2019" + x[4:] for x in days26]
    sub = d[~d.b.isin(REG930) & (d.day.isin(days26) | d.day.isin(days19))]
    g = sub.groupby(["b", "y"]).v.agg(["sum", "size"])
    per = {}
    for b in sorted(set(sub.b)):
        if (b, "2026") in g.index and (b, "2019") in g.index and g.loc[(b, "2026"), "size"] == len(days26) and g.loc[(b, "2019"), "size"] == len(days19):
            per[b] = pc(g.loc[(b, "2026"), "sum"], g.loc[(b, "2019"), "sum"])
    hit = sorted(b for b in per if per[b] >= 10); fell = sorted(b for b in per if per[b] < 0)
    us = d[d.b == "US48"]; us_pc = pc(us[us.day.isin(days26)].v.sum(), us[us.day.isin(days19)].v.sum())
    rows = [row(T, f"eia930:{b}", "demand_change_pct", "2026-01-01T00:00:00Z", per[b], f"{BA.get(b, b)}: demand, 1 January to 13 December 2026 against the same days of 2019 (%)", b) for b in sorted(per)]
    f = answer("q1342", QT["q1342"], "", [], rows, [T],
               "EIA-930's daily demand by balancing authority, summed over 1 January to 13 December, 2026 against the same days of 2019. The table lacks 30 October "
               "and 5 and 6 November 2026 for every operator, so those three days are left out of both years. Operators with every one of the days in both years. "
               "An operator's area can change (a utility joins or leaves), which moves its demand without a change in use.")
    set_("q1342", f, "days_missing_2026", " ".join(miss)); set_("q1342", f, "held", len(per)); set_("q1342", f, "count", len(hit)); set_("q1342", f, "list", " ".join(hit))
    set_("q1342", f, "count_fell", len(fell)); set_("q1342", f, "list_fell", " ".join(fell))
    for b in hit:
        set_("q1342", f, f"{b}_pct", per[b])
    set_("q1342", f, "us48_pct", us_pc); set_("q1342", f, "days", len(days26))
    A["q1342"]["sentence"] = (f"Of {f['held']} grid operators with every day held, {f['count']} used a tenth or more electricity from 1 January to 13 December 2026 "
                              f"than in the same days of 2019, led by {bn(order({b: per[b] for b in hit})[:3])} ({', '.join(f'+{per[b]:.0f}%' for b in order({b: per[b] for b in hit})[:3])}); "
                              f"{f['count_fell']} used less. The lower 48 used {us_pc:.1f}% more (three days of autumn 2026 missing from the table are left out of both years).")

    # ---------------- q1343 to q1346
    T = "eia_retail_sales_monthly"
    d = read(T, usecols=SER); d = d[d.ts_utc.str[:4] >= "2001"].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    a = d.entity.str.split(":"); d["kind"] = a.str[1]; d["st"] = a.str[2]; d["sec"] = a.str[3]; d["ym"] = d.ts_utc.str[:7]; d["y"] = d.ts_utc.str[:4]
    SL = d
    j9 = d[d.ym.str[5:7] <= "09"].groupby(["kind", "st", "sec", "y"]).v.agg(["sum", "size"])

    def s9(kind, st, sec, y):
        k = (kind, st, sec, y)
        return float(j9.loc[k, "sum"]) if k in j9.index and j9.loc[k, "size"] == 9 else None

    per = {s: pc(s9("retail_sales", s, "ALL", "2026"), s9("retail_sales", s, "ALL", "2019")) for s in ST51 if s9("retail_sales", s, "ALL", "2019") and s9("retail_sales", s, "ALL", "2026")}
    hit = sorted(s for s in per if per[s] >= 10); fell = sorted(s for s in per if per[s] < 0)
    rows = [row(T, f"eia:retail_sales:{s}:ALL", "retail_sales_change_pct", "2026-01-01T00:00:00Z", per[s], f"{NAMES[s]}: electricity sold, January to September 2026 against 2019 (%)", s) for s in sorted(per)]
    f = answer("q1343", QT["q1343"], "", [], rows, [T],
               "EIA's retail sales of electricity by state, all sectors (homes, businesses, industry and transport), MWh, January to September. Retail sales are "
               "what utilities and retailers sell; power a factory or home makes for itself is not in them. EIA's newest months are estimates it revises.")
    set_("q1343", f, "held", len(per)); set_("q1343", f, "count", len(hit)); set_("q1343", f, "list", " ".join(hit)); set_("q1343", f, "count_fell", len(fell)); set_("q1343", f, "list_fell", " ".join(fell))
    for s in hit:
        set_("q1343", f, f"{s}_pct", per[s])
    set_("q1343", f, "us_pct", pc(s9("retail_sales", "US", "ALL", "2026"), s9("retail_sales", "US", "ALL", "2019"))); set_("q1343", f, "top", first_max(per)); set_("q1343", f, "top_pct", per[first_max(per)])
    for y in range(2019, 2027):
        set_("q1343", f, f"us_twh_{y}", s9("retail_sales", "US", "ALL", str(y)) / 1e6)
    t3 = order({s: per[s] for s in hit})[:4]
    A["q1343"]["sentence"] = (f"Utilities sold a tenth or more electricity from January to September 2026 than in the same months of 2019 in {f['count']} of the 50 states and DC "
                              f"({nm(f['list'])}), most in {', '.join(f'{NAMES[s]} (+{per[s]:.0f}%)' for s in t3)}; they sold less in {f['count_fell']} ({nm(f['list_fell'])}). "
                              f"The country bought {f['us_pct']:.1f}% more.")

    f = answer("q1344", QT["q1344"], "", [], [], [T],
               "EIA's retail sales by state, January to September: commercial (shops, offices, schools, hospitals, data centres and other businesses that are not "
               "factories) against residential. States with all nine months of both sectors; Colorado and New Mexico lack residential months of 2026 in the table.")
    rows = []
    for y in ("2019", "2026"):
        st = [s for s in ST51 if s9("retail_sales", s, "COM", y) and s9("retail_sales", s, "RES", y)]
        hit = sorted(s for s in st if s9("retail_sales", s, "COM", y) > s9("retail_sales", s, "RES", y))
        set_("q1344", f, f"missing_{y}", " ".join(s for s in ST51 if s not in st)); set_("q1344", f, f"held_{y}", len(st)); set_("q1344", f, f"count_{y}", len(hit)); set_("q1344", f, f"list_{y}", " ".join(hit))
        rows += [row(T, f"eia:retail_sales:{s}:COM", "com_over_res", f"{y}-01-01T00:00:00Z", s9("retail_sales", s, "COM", y) / s9("retail_sales", s, "RES", y), f"{NAMES[s]}: business over home sales, January to September", f"{s} {y}") for s in st]
    us_ = SL[(SL.kind == "retail_sales") & (SL.st == "US") & SL.sec.isin(["COM", "RES"]) & (SL.y <= "2025")].groupby(["sec", "y"]).v.agg(["sum", "size"])
    for y in [str(x) for x in range(2001, 2026)]:
        assert us_.loc[("COM", y), "size"] == 12 and us_.loc[("RES", y), "size"] == 12, y
        set_("q1344", f, f"us_com_year_twh_{y}", float(us_.loc[("COM", y), "sum"]) / 1e6); set_("q1344", f, f"us_res_year_twh_{y}", float(us_.loc[("RES", y), "sum"]) / 1e6)
        rows += [row(T, f"eia:retail_sales:US:{k}", "retail_sales_year", f"{y}-01-01T00:00:00Z", float(us_.loc[(k, y), "sum"]) / 1e6, f"the US: {w_} electricity bought in the year (TWh)", f"US {k} year {y}") for k, w_ in (("COM", "businesses'"), ("RES", "homes'"))]
    gap = {str(y): f[f"us_res_year_twh_{y}"] - f[f"us_com_year_twh_{y}"] for y in range(2001, 2026)}
    set_("q1344", f, "year_gap_smallest", first_min(gap)); set_("q1344", f, "year_gap_smallest_twh", gap[first_min(gap)])
    for y in [str(x) for x in range(2019, 2027)]:
        set_("q1344", f, f"us_com_twh_{y}", s9("retail_sales", "US", "COM", y) / 1e6); set_("q1344", f, f"us_res_twh_{y}", s9("retail_sales", "US", "RES", y) / 1e6)
        rows += [row(T, f"eia:retail_sales:US:{k}", "retail_sales_jan_sep", f"{y}-01-01T00:00:00Z", s9("retail_sales", "US", k, y) / 1e6, f"the US: {w_} electricity bought, January to September (TWh)", f"US {k} {y}") for k, w_ in (("COM", "businesses'"), ("RES", "homes'"))]
    CSVROWS["q1344"] = rows
    A["q1344"]["sentence"] = (f"Businesses bought more electricity than homes from January to September 2026 in {f['count_2026']} of the {f['held_2026']} states held "
                              f"(Colorado and New Mexico lack months), against {f['count_2019']} of 51 in 2019; the list changed: "
                              f"{nm(' '.join(s for s in f['list_2026'].split() if s not in f['list_2019'].split()))} joined it, "
                              f"{nm(' '.join(s for s in f['list_2019'].split() if s not in f['list_2026'].split() and s not in ('CO', 'NM')))} left it. "
                              f"In the country homes still bought more ({f['us_res_twh_2026']:,.0f} against {f['us_com_twh_2026']:,.0f} TWh), but the gap narrowed from "
                              f"{f['us_res_twh_2019'] - f['us_com_twh_2019']:.0f} TWh to {f['us_res_twh_2026'] - f['us_com_twh_2026']:.0f}.")

    T2 = "eia_retail_electricity_prices"
    p = read(T2, usecols=SER); p = p[(p.ts_utc.str[:4] >= "2019") & p.entity.str.endswith(":IND")].copy(); p["v"] = num(p.value); p = p[p.v.notna()]
    p["st"] = p.entity.str.split(":").str[2]; p["ym"] = p.ts_utc.str[:7]
    q_ = SL[(SL.kind == "retail_sales") & (SL.sec == "IND") & (SL.ym.str[5:7] <= "09")][["st", "ym", "v"]].rename(columns={"v": "mwh"})
    m = p[p.ym.str[5:7] <= "09"].merge(q_, on=["st", "ym"]); m["y"] = m.ym.str[:4]; m["rev"] = m.v * m.mwh
    g = m.groupby(["st", "y"]).agg(rev=("rev", "sum"), mwh=("mwh", "sum"), n=("v", "size"))
    per = {(s, y): float(r.rev / r.mwh) for (s, y), r in g.iterrows() if r.n == 9 and r.mwh > 0 and (s in ST51 or s == "US")}
    rows = [row(T2, f"eia:retail_price:{s}:IND", "industrial_price_jan_sep", f"{y}-01-01T00:00:00Z", v, f"{NAMES.get(s, 'the US')}: industrial price, January to September, weighted by sales (USD/MWh)", f"{s} {y}")
            for (s, y), v in sorted(per.items())]
    f = answer("q1345", QT["q1345"], "", [], rows, [T2, T],
               "EIA's average price of electricity to industrial customers by state (USD a MWh; 100 is 10 cents a kWh), each month's price weighted by the month's "
               "industrial sales, January to September. Prices are in the dollars of each year, not adjusted for inflation. A factory's price depends on its size "
               "and contract; the average is over all of a state's industrial sales.")
    cnt("q1345", f, {k: v for k, v in per.items() if k[0] != "US" and k[1] in ("2019", "2026")}, ["2019", "2026"], 100.0)
    for y in [str(x) for x in range(2019, 2027)]:
        set_("q1345", f, f"run_count_{y}", sum(1 for (s, yy), v in per.items() if yy == y and s != "US" and v >= 100)); set_("q1345", f, f"run_us_{y}", per[("US", y)])
    for s in ST51:
        set_("q1345", f, f"{s}_cents_added", (per[(s, "2026")] - per[(s, "2019")]) / 10)
    for y in ("2019", "2026"):
        set_("q1345", f, f"us_{y}", per[("US", y)])
    l26 = {s: v for (s, y), v in per.items() if y == "2026" and s != "US"}
    set_("q1345", f, "top_2026", first_max(l26)); set_("q1345", f, "top_2026_usd", l26[first_max(l26)]); set_("q1345", f, "low_2026", first_min(l26)); set_("q1345", f, "low_2026_usd", l26[first_min(l26)])
    new_ = [s for s in f["list_2026"].split() if s not in f["list_2019"].split()]
    A["q1345"]["sentence"] = (f"Factories paid 10 cents or more for a kilowatt-hour from January to September 2026 in {f['count_2026']} of the 50 states and DC, against "
                              f"{f['count_2019']} in the same months of 2019; the {len(new_)} new are {nm(' '.join(new_))}. The country's industrial average rose from "
                              f"{f['us_2019'] / 10:.1f} to {f['us_2026'] / 10:.1f} cents ({pc(f['us_2026'], f['us_2019']):.0f}%, in each year's dollars), from "
                              f"{f['low_2026_usd'] / 10:.1f} cents in {NAMES[f['low_2026']]} to {f['top_2026_usd'] / 10:.1f} in {NAMES[f['top_2026']]}.")

    cu = SL[(SL.kind == "customers") & (SL.sec == "RES")]
    c19 = dict(zip(cu[cu.ym == "2019-09"].st, cu[cu.ym == "2019-09"].v)); c26 = dict(zip(cu[cu.ym == "2026-09"].st, cu[cu.ym == "2026-09"].v))
    per = {s: pc(c26[s], c19[s]) for s in ST51 + ["US"] if c19.get(s) and c26.get(s)}
    st = sorted(s for s in per if s != "US"); hit = [s for s in st if per[s] >= 10]; fell = [s for s in st if per[s] < 0]
    rows = [row(T, f"eia:customers:{s}:RES", "customers_change_pct", "2026-09-01T00:00:00Z", per[s], f"{NAMES.get(s, 'the US')}: homes buying electricity, September 2026 against September 2019 (%)", s) for s in sorted(per)]
    f = answer("q1346", QT["q1346"], "", [], rows, [T],
               "EIA's count of residential customers by state (accounts, roughly homes; a home with two meters counts twice and an apartment block on one meter "
               "once), September 2019 and September 2026.")
    set_("q1346", f, "held", len(st)); set_("q1346", f, "count", len(hit)); set_("q1346", f, "list", " ".join(hit))
    for s in hit:
        set_("q1346", f, f"{s}_pct", per[s])
    set_("q1346", f, "us_pct", per["US"]); set_("q1346", f, "us_2019", c19["US"]); set_("q1346", f, "us_2026", c26["US"])
    set_("q1346", f, "count_fell", len(fell)); set_("q1346", f, "list_fell", " ".join(fell))
    t3 = order({s: per[s] for s in hit})[:3]
    A["q1346"]["sentence"] = (f"The number of homes buying electricity grew by a tenth or more from September 2019 to September 2026 in {f['count']} of the 50 states and DC "
                              f"({nm(f['list'])}), fastest in {', '.join(f'{NAMES[s]} (+{per[s]:.0f}%)' for s in t3)}; it fell only in {nm(f['list_fell'])}. "
                              f"The country added {(c26['US'] - c19['US']) / 1e6:.1f} million ({per['US']:.1f}%), to {c26['US'] / 1e6:.1f} million.")

    # ================= BR2. Plants and cars, state by state
    T = "eia_state_capacity_annual"
    d = read(T, usecols=SER); a = d.entity.str.split(":"); d = d[a.str[2] == "TOT"].copy(); a = d.entity.str.split(":")
    d["st"] = a.str[1]; d["fu"] = a.str[3]; d["y"] = d.ts_utc.str[:4]; d["v"] = num(d.value); d = d[d.v.notna()]
    CAPD = {(r.st, r.fu, r.y): r.v for r in d.itertuples()}

    def shares(fuel, years):
        out = {}
        for y in years:
            for s in ST51 + ["US"]:
                if CAPD.get((s, "ALL", y), 0) > 0:
                    out[(s, y)] = 100 * CAPD.get((s, fuel, y), 0.0) / CAPD[(s, "ALL", y)]
        return out

    per = shares("NG", ["2004", "2024"])
    rows = [row(T, f"eia_state_capacity:{s}:TOT:NG", "gas_share_of_capacity", f"{y}-01-01T00:00:00Z", v, f"{NAMES.get(s, 'the US')}: natural gas, share of power plant capacity (%)", f"{s} {y}") for (s, y), v in sorted(per.items())]
    f = answer("q1347", QT["q1347"], "", [], rows, [T],
               "EIA's net summer capacity of power plants by state and energy source, all producers (utilities, independent producers and the plants of businesses "
               "and factories): natural gas over all sources. Capacity is what plants can make on a summer afternoon, not what they make over a year.")
    cnt("q1347", f, {k: v for k, v in per.items() if k[0] != "US"}, ["2004", "2024"], 50.0)
    for y in ("2004", "2024"):
        set_("q1347", f, f"us_{y}", per[("US", y)])
    l24 = {s: v for (s, y), v in per.items() if y == "2024" and s != "US"}
    set_("q1347", f, "top_2024", first_max(l24)); set_("q1347", f, "top_2024_pct", l24[first_max(l24)])
    lft = [s for s in f["list_2004"].split() if s not in f["list_2024"].split()]; jn = [s for s in f["list_2024"].split() if s not in f["list_2004"].split()]
    A["q1347"]["sentence"] = (f"Natural gas was half or more of the power plant capacity in {f['count_2024']} of the 50 states and DC in 2024 ({nm(f['list_2024'])}), "
                              f"against {f['count_2004']} in 2004; only {nm(' '.join(s for s in f['list_2024'].split() if s in f['list_2004'].split()))} were on both lists: "
                              f"{nm(' '.join(lft))} fell below half, and {len(jn)} states rose above it. "
                              f"Nationally gas went from {f['us_2004']:.0f}% to {f['us_2024']:.0f}% of capacity.")

    per = shares("SOL", ["2019", "2024"])
    rows = [row(T, f"eia_state_capacity:{s}:TOT:SOL", "solar_share_of_capacity", f"{y}-01-01T00:00:00Z", v, f"{NAMES.get(s, 'the US')}: solar, share of power plant capacity (%)", f"{s} {y}") for (s, y), v in sorted(per.items())]
    f = answer("q1350", QT["q1350"], "", [], rows, [T],
               "EIA's net summer capacity by state, all producers: solar (photovoltaic and solar thermal, plants of 1 MW or more; rooftop panels are not in it) over "
               "all sources. A solar farm's capacity counts its full output, which it reaches only around midday in sun.")
    cnt("q1350", f, {k: v for k, v in per.items() if k[0] != "US"}, ["2019", "2024"], 10.0)
    for y in ("2019", "2024"):
        set_("q1350", f, f"us_{y}", per[("US", y)])
    for s in f["list_2024"].split():
        set_("q1350", f, f"{s}_2024", per[(s, "2024")])
    s24 = {s: per[(s, "2024")] for s in f["list_2024"].split()}; t3 = order(s24)[:3]
    A["q1350"]["sentence"] = (f"Solar farms were a tenth or more of the power plant capacity in {f['count_2024']} of the 50 states and DC in 2024 ({nm(f['list_2024'])}), "
                              f"against {f['count_2019']} in 2019; the most in {', '.join(f'{NAMES[s]} ({s24[s]:.0f}%)' for s in t3)}. "
                              f"Nationally solar went from {f['us_2019']:.1f}% to {f['us_2024']:.1f}% of capacity, rooftops not counted.")

    T = "eia860m_operating_generators"
    g = S(read(T, usecols=["state", "capacity_mw", "operating_year", "operating_month", "eia_status"]), ["state", "operating_year", "operating_month", "eia_status"])
    g["mw"] = num(g.capacity_mw); g["oy"] = num(g.operating_year); g = g[g.mw.notna()]
    n26 = g[g.operating_year == "2026"]
    by = n26.groupby("state").mw.sum(); nn = n26.groupby("state").size()
    hit = sorted(s for s in by.index if s in ST51 and by[s] >= 100)
    rows = [row(T, f"eia860m:{s}", "nameplate_mw_2026", "2026-01-01T00:00:00Z", float(by[s]), f"{NAMES.get(s, s)}: generators that began operating in 2026, to October (MW)", s) for s in sorted(by.index)]
    f = answer("q1348", QT["q1348"], "", [], rows, [T],
               "EIA-860M, the monthly list of operating generators as of October 2026: nameplate MW of generators whose first month of operation is in 2026 (January "
               "to October), by state. Solar, wind, batteries and gas alike; nameplate is the most a generator can make, not what it makes over a year.")
    set_("q1348", f, "count", len(hit)); set_("q1348", f, "list", " ".join(hit)); set_("q1348", f, "states_any", sum(1 for s in by.index if s in ST51))
    set_("q1348", f, "us_mw", float(by.sum())); set_("q1348", f, "us_generators", int(nn.sum())); set_("q1348", f, "last_month", int(num(n26.operating_month).max()))
    bd = {s: float(by[s]) for s in by.index}
    for s in order(bd)[:5]:
        set_("q1348", f, f"{s}_mw", bd[s])
    set_("q1348", f, "top5_share_pct", 100 * sum(bd[s] for s in order(bd)[:5]) / sum(bd.values()))
    A["q1348"]["sentence"] = (f"In {f['count']} of the 50 states and DC, 100 MW or more of new generators began operating from January to October 2026; "
                              f"{f['us_mw'] / 1000:.0f} GW in all, {f['us_generators']} generators in {f['states_any']} states. Five states had "
                              f"{f['top5_share_pct']:.0f}% of it: {', '.join(f'{NAMES[s]} ({bd[s] / 1000:.1f} GW)' for s in order(bd)[:5])}.")

    o = g[g.oy < 1970]
    by = o.groupby("state").mw.sum(); byop = o[o.eia_status == "OP"].groupby("state").mw.sum()
    hit = sorted(s for s in by.index if s in ST51 and by[s] >= 1000)
    rows = [row(T, f"eia860m:{s}", "nameplate_mw_before_1970", "2026-10-01T00:00:00Z", float(by[s]), f"{NAMES.get(s, s)}: generators in the list that began operating before 1970 (MW)", s) for s in sorted(by.index)]
    f = answer("q1349", QT["q1349"], "", [], rows, [T],
               "EIA-860M's operating generators as of October 2026 (operating, on standby or out of service but not retired), nameplate MW, by the year each "
               "generator began operating, before 1970. Big hydro dams and some coal, gas and oil units; a unit rebuilt keeps its first year.")
    set_("q1349", f, "count", len(hit)); set_("q1349", f, "list", " ".join(hit)); set_("q1349", f, "count_op", sum(1 for s in byop.index if s in ST51 and byop[s] >= 1000))
    set_("q1349", f, "us_gw", float(by.sum()) / 1000); set_("q1349", f, "us_op_gw", float(byop.sum()) / 1000)
    bd = {s: float(by[s]) for s in by.index}
    for s in order(bd)[:5]:
        set_("q1349", f, f"{s}_mw", bd[s])
    A["q1349"]["sentence"] = (f"In {f['count']} of the 50 states and DC, 1 GW or more of generators that began operating before 1970 is still on EIA's list of October "
                              f"2026; {f['us_gw']:.0f} GW in all, {f['us_op_gw']:.0f} GW of it running rather than on standby. The most in "
                              f"{', '.join(f'{NAMES[s]} ({bd[s] / 1000:.1f} GW)' for s in order(bd)[:3])}.")

    T = "eia_net_metering_state_annual"
    d = read(T, usecols=SER); d = d[(d.variable == "customers") & d.entity.str.endswith(":RES") & (d.ts_utc.str[:4] >= "2014")].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    a = d.entity.str.split(":"); d["st"] = a.str[1]; d["tech"] = a.str[2]; d["y"] = d.ts_utc.str[:4]
    al = d[(d.tech == "all_technologies") & d.st.isin(ST51)]; pv = d[(d.tech == "photovoltaic") & d.st.isin(ST51)]
    per = {(r.st, r.y): r.v for r in al.itertuples() if r.y in ("2014", "2024")}
    rows = [row(T, f"eia_net_metering:{s}:all_technologies:RES", "customers", f"{y}-01-01T00:00:00Z", v, f"{NAMES[s]}: homes with net metering", f"{s} {y}") for (s, y), v in sorted(per.items())]
    f = answer("q1351", QT["q1351"], "", [], rows, [T],
               "EIA's net-metering customers by state, residential, all technologies: homes whose own generator (nearly always rooftop solar) sends power back to "
               "the grid for a credit. The split by technology ends in 2019. A home with solar on a tariff that is not net metering is not counted.")
    cnt("q1351", f, per, ["2014", "2024"], 100000.0)
    for y in ("2014", "2024"):
        set_("q1351", f, f"sum_states_{y}", float(al[al.y == y].v.sum()))
    pl = max(pv.y); set_("q1351", f, "pv_last_year", pl); set_("q1351", f, "pv_share_last", 100 * float(pv[pv.y == pl].v.sum()) / float(al[al.y == pl].v.sum()))
    set_("q1351", f, "CA_2024", per[("CA", "2024")]); set_("q1351", f, "CA_share_2024", 100 * per[("CA", "2024")] / f["sum_states_2024"])
    A["q1351"]["sentence"] = (f"100,000 homes or more had net-metered systems in {f['count_2024']} states in 2024 ({nm(f['list_2024'])}), against only "
                              f"{nm(f['list_2014'])} in 2014. Across the country the number grew from {f['sum_states_2014'] / 1e6:.2f} million homes to "
                              f"{f['sum_states_2024'] / 1e6:.1f} million; {f['CA_share_2024']:.0f}% of them are in California ({f['CA_2024'] / 1e6:.1f} million). "
                              f"In {pl}, the last year EIA split them, {f['pv_share_last']:.0f}% were solar.")

    T = "afdc_vehicle_registrations_annual"
    d = read(T, usecols=SER); d = d[d.variable.isin(["registrations_phev", "registrations_ev"]) & d.ts_utc.str[:4].isin(["2020", "2025"])].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    d["st"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    w = d.pivot_table(index=["st", "y"], columns="variable", values="v", aggfunc="first")
    f = answer("q1352", QT["q1352"], "", [], [], [T],
               "DOE's Alternative Fuels Data Center: light-duty vehicles registered by state, from Experian's registration data: plug-in hybrids (a battery charged "
               "from the plug and a petrol engine) against fully electric cars. A count of vehicles on the road, not of sales.")
    rows = []
    for y in ("2020", "2025"):
        st = sorted(s for s in ST51 if (s, y) in w.index and w.loc[(s, y)].notna().all())
        hit = [s for s in st if w.loc[(s, y), "registrations_phev"] > w.loc[(s, y), "registrations_ev"]]
        set_("q1352", f, f"held_{y}", len(st)); set_("q1352", f, f"count_{y}", len(hit)); set_("q1352", f, f"list_{y}", " ".join(hit))
        set_("q1352", f, f"phev_{y}", float(sum(w.loc[(s, y), "registrations_phev"] for s in st))); set_("q1352", f, f"ev_{y}", float(sum(w.loc[(s, y), "registrations_ev"] for s in st)))
        rows += [row(T, f"afdc_reg:{s}", "phev_over_ev", f"{y}-01-01T00:00:00Z", float(w.loc[(s, y), "registrations_phev"] / w.loc[(s, y), "registrations_ev"]), f"{NAMES[s]}: plug-in hybrids per fully electric car", f"{s} {y}") for s in st]
    CSVROWS["q1352"] = rows
    A["q1352"]["sentence"] = (f"Plug-in hybrids outnumbered fully electric cars in {f['count_2025']} state in 2025 ({nm(f['list_2025'])}), against {f['count_2020']} in 2020 "
                              f"({nm(f['list_2020'])}). Across the country fully electric cars went from {f['ev_2020'] / 1e6:.1f} to {f['ev_2025'] / 1e6:.1f} million and "
                              f"plug-in hybrids from {f['phev_2020'] / 1e6:.2f} to {f['phev_2025'] / 1e6:.2f} million.")

    # ================= BR3. Fuel and its price
    T = "eia_crude_imports_by_country"
    hdr = [l_ for l_ in open(f"{B.OUT}/{T}.csv", encoding="utf-8") if l_.startswith("# Series:")][0]
    CN = {}
    for part in hdr[len("# Series:"):].split(";"):
        k, _, v = part.strip().partition(" = ")
        CN[k] = _re.sub(r"^U\.S\. Imports (from )?", "", v.replace(" of Crude Oil (Thousand Barrels per Day)", "")).strip()
    d = read(T, usecols=SER); d["y"] = d.ts_utc.str[:4]; d["mm"] = d.ts_utc.str[5:7]; d["v"] = num(d.value)
    d = d[d.y.isin(["2019", "2026"]) & (d.mm <= "09") & d.v.notna()].copy(); d["c"] = d.entity.str[4:]
    s_ = d.groupby(["c", "y"]).v.sum()
    groups = ["MCRIMUS2", "MCRIMXX2", "MCRIMUSVV2", "MCRIMUSPG2"]; terr = ["MCRIMUSRQ2", "MCRIMUSVQ2", "MCRIMNA2"]
    f = answer("q1353", QT["q1353"], "", [], [], [T],
               "EIA's US crude oil imports by country of origin, thousand barrels a day, a month; a country counts in a year when it sent crude in at least one month "
               "of January to September. EIA's groups (OPEC, non-OPEC, the Persian Gulf) and its total are left out; Puerto Rico, the US Virgin Islands and the "
               "Netherlands Antilles would be named apart (none sent crude in either span). The country of origin is where the oil was produced, as EIA records it.")
    rows = []
    for y in ("2019", "2026"):
        c = sorted(k for (k, yy), v in s_.items() if yy == y and k not in groups and k not in terr and v > 0)
        set_("q1353", f, f"count_{y}", len(c)); set_("q1353", f, f"list_{y}", "; ".join(sorted(CN[k] for k in c)))
        set_("q1353", f, f"territories_{y}", " ".join(k for k in terr if s_.get((k, y), 0) > 0))
        set_("q1353", f, f"total_kbd_{y}", float(s_[("MCRIMUS2", y)]) / 9); set_("q1353", f, f"months_total_{y}", int(((d.c == "MCRIMUS2") & (d.y == y)).sum()))
        set_("q1353", f, f"canada_share_{y}", 100 * float(s_[("MCRIMUSCA2", y)] / s_[("MCRIMUS2", y)]))
        rows += [row(T, f"eia:{k}", "imports_jan_sep_mean_kbd", f"{y}-01-01T00:00:00Z", float(s_[(k, y)]) / 9, f"{CN[k]}: crude oil to the US, January to September (thousand barrels a day, average)", f"{k} {y}") for k in c]
    CSVROWS["q1353"] = rows
    a19 = set(f["list_2019"].split("; ")); a26 = set(f["list_2026"].split("; "))
    set_("q1353", f, "only_2019", "; ".join(sorted(a19 - a26))); set_("q1353", f, "only_2026", "; ".join(sorted(a26 - a19)))
    A["q1353"]["sentence"] = (f"America imported crude oil from {f['count_2026']} countries from January to September 2026, against {f['count_2019']} in the same months of "
                              f"2019: {lst_(f['only_2026'].split('; '))} were new, while {len(a19 - a26)} that sent oil in 2019 sent none, among them Russia, Kazakhstan "
                              f"and Equatorial Guinea. Imports fell from {f['total_kbd_2019'] / 1000:.2f} to {f['total_kbd_2026'] / 1000:.2f} million barrels a day, and "
                              f"Canada's share rose from {f['canada_share_2019']:.0f}% to {f['canada_share_2026']:.0f}%.")

    T = "eia_fuel_spot_prices"
    d = read(T, usecols=SER); d["v"] = num(d.value); d = d[d.ts_utc.str[:4].isin(["2025", "2026"]) & (d.ts_utc.str[5:10] <= "12-08") & d.v.notna()].copy()
    d["day"] = d.ts_utc.str[:10]; d["y"] = d.day.str[:4]
    for q, ent, line, high, unit in (("q1354", "eia:henry_hub", 4.0, True, "USD/MMBtu"), ("q1355", "eia:brent", 65.0, False, "USD/bbl")):
        x = d[d.entity == ent]
        rows = [row(T, ent, "spot_price", f"{r.day}T00:00:00Z", r.v, f"{'Henry Hub natural gas' if q == 'q1354' else 'Brent crude'} spot price ({unit})", r.day) for r in x.itertuples()]
        f = answer(q, QT[q], "", [], rows, [T],
                   ("EIA's daily Henry Hub natural gas spot price (USD per million Btu), the benchmark for American gas, on each trading day of 1 January to 8 "
                    "December. A day at 4 dollars or more is counted." if q == "q1354" else
                    "EIA's daily Brent crude spot price (USD a barrel), the world's benchmark, on each trading day of 1 January to 8 December. A day under 65 dollars "
                    "is counted."))
        for y in ("2025", "2026"):
            xx = x[x.y == y]; dd = dict(zip(xx.day, xx.v))
            set_(q, f, f"days_{y}", len(xx)); set_(q, f, f"count_{y}", int((xx.v >= line).sum() if high else (xx.v < line).sum()))
            set_(q, f, f"mean_{y}", float(xx.v.mean())); set_(q, f, f"last_{y}", max(dd))
            if high:
                set_(q, f, f"max_{y}", float(xx.v.max())); set_(q, f, f"max_day_{y}", first_max(dd))
            else:
                set_(q, f, f"min_{y}", float(xx.v.min())); set_(q, f, f"min_day_{y}", first_min(dd))
    f = A["q1354"]["figures"]
    A["q1354"]["sentence"] = (f"Natural gas at Henry Hub cost 4 dollars or more per million Btu on {f['count_2026']} of {f['days_2026']} trading days from 1 January to 8 "
                              f"December 2026, against {f['count_2025']} of {f['days_2025']} in the same days of 2025. Its average was {f['mean_2026']:.2f} dollars against "
                              f"{f['mean_2025']:.2f}; its dearest day was {day_(f['max_day_2026'])}, at {f['max_2026']:.2f} dollars.")
    f = A["q1355"]["figures"]
    A["q1355"]["sentence"] = (f"Brent crude cost less than 65 dollars a barrel on {f['count_2026']} of {f['days_2026']} trading days from 1 January to 8 December 2026, "
                              f"against {f['count_2025']} of {f['days_2025']} in the same days of 2025; its average was {f['mean_2026']:.2f} dollars against {f['mean_2025']:.2f}, "
                              f"and its cheapest day of 2026 was {day_(f['min_day_2026'])} ({f['min_2026']:.2f} dollars).")

    # ================= BR4. The world, and the weather
    T = "eia_world_electricity_annual"
    d = S(read(T, usecols=SER + ["node", "x_area"]), ["node", "x_area"]); d = d[(d.x_area == "country") & (d.variable == "generation")].copy()
    a = d.entity.str.split(":"); d["c"] = a.str[1]; d["p"] = a.str[2]; d = d[d.p.isin(["2", "27", "37", "116"])]; d["v"] = num(d.value); d = d[d.v.notna()]; d["y"] = d.ts_utc.str[:4]
    WN = {r.c: r.node.split(", ")[0] for r in d[d.p == "2"].itertuples()}
    W = {(r.c, r.p, r.y): r.v for r in d.itertuples()}

    def cn_(lst):
        return lst_([WN[c] for c in lst])

    per = {(c, y): 100 * v / W[(c, "2", y)] for (c, p_, y), v in W.items() if p_ == "27" and y in ("2004", "2024") and W.get((c, "2", y), 0) > 0}
    rows = [row(T, f"eia_intl:{c}:27", "nuclear_share", f"{y}-01-01T00:00:00Z", v, f"{WN[c]}: nuclear, share of electricity generated (%)", f"{c} {y}") for (c, y), v in sorted(per.items()) if v > 0]
    f = answer("q1356", QT["q1356"], "", [], rows, [T],
               "EIA's International Energy Statistics: electricity generated from nuclear plants over all electricity generated, by country (EIA's present-day "
               "countries; former countries apart). EIA's newest year is 2024.")
    cnt("q1356", f, per, ["2004", "2024"], 20.0)
    for y in ("2004", "2024"):
        set_("q1356", f, f"any_nuclear_{y}", sum(1 for (c, yy), v in per.items() if yy == y and v > 0))
    a4 = set(f["list_2004"].split()); a24 = set(f["list_2024"].split())
    set_("q1356", f, "only_2004", " ".join(sorted(a4 - a24))); set_("q1356", f, "only_2024", " ".join(sorted(a24 - a4)))
    for c in sorted(a4 | a24):
        set_("q1356", f, f"{c}_2004", per.get((c, "2004"))); set_("q1356", f, f"{c}_2024", per[(c, "2024")])
    A["q1356"]["sentence"] = (f"Nuclear plants made a fifth or more of the electricity in {f['count_2024']} countries in 2024, against {f['count_2004']} in 2004. "
                              f"{cn_(sorted(a4 - a24))} left the list ({cn_([c for c in sorted(a4 - a24) if per[(c, '2024')] == 0])} closed every reactor); "
                              f"{cn_(sorted(a24 - a4))} joined it, two of them with their first reactors. France stayed first, at {per[('FRA', '2024')]:.0f}%, "
                              f"and the US made {per[('USA', '2024')]:.0f}%.")

    per = {}
    for y in ("2015", "2024"):
        for (c, p_, yy), v in W.items():
            if p_ == "2" and yy == y and v >= 1e7:
                per[(c, y)] = 100 * (W.get((c, "37", y), 0.0) + W.get((c, "116", y), 0.0)) / v
    rows = [row(T, f"eia_intl:{c}:37+116", "wind_solar_share", f"{y}-01-01T00:00:00Z", v, f"{WN[c]}: wind and solar, share of electricity generated (%)", f"{c} {y}") for (c, y), v in sorted(per.items())]
    f = answer("q1357", QT["q1357"], "", [], rows, [T],
               "EIA's International Energy Statistics: wind plus solar over all electricity generated, by country, among countries that generated 10 TWh or more "
               "that year (a floor, so that small islands do not fill the list). Rooftop solar is counted as far as each country's own statistics count it.")
    cnt("q1357", f, per, ["2015", "2024"], 25.0)
    for c in f["list_2024"].split():
        set_("q1357", f, f"{c}_2024", per[(c, "2024")])
    set_("q1357", f, "count_10_2024", sum(1 for (c, y), v in per.items() if y == "2024" and v >= 10))
    set_("q1357", f, "USA_2024", per[("USA", "2024")]); set_("q1357", f, "USA_2015", per[("USA", "2015")])
    A["q1357"]["sentence"] = (f"Of the {f['held_2024']} countries that generated 10 TWh or more in 2024, {f['count_2024']} made a quarter or more of it from wind and solar "
                              f"({cn_(f['list_2024'].split())}), against {f['count_2015']} of {f['held_2015']} in 2015 (Denmark). Twelve of the {f['count_2024']} are in "
                              f"Europe; Denmark led at {per[('DNK', '2024')]:.0f}%. {f['count_10_2024']} countries made a tenth or more; the US made {per[('USA', '2024')]:.0f}%.")

    st = sorted(c for (c, p_, y), v in W.items() if p_ == "2" and y == "2014" and v >= 1e7 and (c, "2", "2024") in W)
    hit = [c for c in st if W[(c, "2", "2024")] >= 1.5 * W[(c, "2", "2014")]]
    rows = [row(T, f"eia_intl:{c}:2", "generation_ratio_2024_2014", "2024-01-01T00:00:00Z", W[(c, "2", "2024")] / W[(c, "2", "2014")], f"{WN[c]}: electricity generated in 2024 over 2014", c) for c in st]
    f = answer("q1358", QT["q1358"], "", [], rows, [T],
               "EIA's International Energy Statistics: electricity generated by country, 2024 over 2014, among countries that generated 10 TWh or more in 2014.")
    set_("q1358", f, "held", len(st)); set_("q1358", f, "count", len(hit)); set_("q1358", f, "list", " ".join(hit))
    set_("q1358", f, "count_double", sum(1 for c in st if W[(c, "2", "2024")] >= 2 * W[(c, "2", "2014")]))
    set_("q1358", f, "count_fell", sum(1 for c in st if W[(c, "2", "2024")] < W[(c, "2", "2014")]))
    for c in hit:
        set_("q1358", f, f"{c}_ratio", W[(c, "2", "2024")] / W[(c, "2", "2014")])
    set_("q1358", f, "USA_pct", pc(W[("USA", "2", "2024")], W[("USA", "2", "2014")])); set_("q1358", f, "USA_twh_2024", W[("USA", "2", "2024")] / 1e6)
    for y in range(2014, 2025):
        set_("q1358", f, f"CHN_run_{y}", W[("CHN", "2", str(y))] / 1e6); set_("q1358", f, f"USA_run_{y}", W[("USA", "2", str(y))] / 1e6)
    add = {c: (W[(c, "2", "2024")] - W[(c, "2", "2014")]) / 1e6 for c in st}
    set_("q1358", f, "added_top6", " ".join(order(add)[:6]))
    for c in order(add)[:6]:
        set_("q1358", f, f"{c}_added_twh", add[c])
    for c in st:
        for y in ("2014", "2024"):
            CSVROWS["q1358"].append(row(T, f"eia_intl:{c}:2", "generation_twh", f"{y}-01-01T00:00:00Z", W[(c, "2", y)] / 1e6, f"{WN[c]}: electricity generated (TWh)", f"{c} {y}"))
    for c in ("CHN", "USA"):
        for y in range(2015, 2024):
            CSVROWS["q1358"].append(row(T, f"eia_intl:{c}:2", "generation_twh", f"{y}-01-01T00:00:00Z", W[(c, "2", str(y))] / 1e6, f"{WN[c]}: electricity generated (TWh)", f"{c} {y}"))
    set_("q1358", f, "CHN_twh_2014", W[("CHN", "2", "2014")] / 1e6); set_("q1358", f, "CHN_twh_2024", W[("CHN", "2", "2024")] / 1e6)
    A["q1358"]["sentence"] = (f"Of the {f['held']} countries that generated 10 TWh or more in 2014, {f['count']} made half as much again or more in 2024 "
                              f"({cn_(hit)}), all in Asia but Colombia, Ghana and Morocco; {f['count_double']} doubled it. China added "
                              f"{f['CHN_twh_2024'] - f['CHN_twh_2014']:,.0f} TWh; the US generated {f['USA_twh_2024']:,.0f} TWh in all in 2024, {f['USA_pct']:.0f}% more than in 2014. "
                              f"{f['count_fell']} countries made less.")

    T = "owid_ember_electricity_annual"
    d = S(read(T, usecols=SER + ["node", "x_iso_code"]), ["node", "x_iso_code"]); d["v"] = num(d.value); d["y"] = d.ts_utc.str[:4]
    d = d[(d.x_iso_code.str.len() == 3) & ~d.x_iso_code.str.startswith("OWID") & d.y.isin(["2015", "2025"]) & d.v.notna()].copy()
    ON = dict(zip(d.x_iso_code, d.node)); V = {(r.x_iso_code, r.variable, r.y): r.v for r in d.itertuples()}
    base = sorted(c for (c, var, y), v in V.items() if var == "electricity_demand" and y == "2015" and v >= 1e7)
    st = [c for c in base if all((c, var, y) in V for var in ("electricity_demand", "electricity_emissions") for y in ("2015", "2025"))]
    ch = {c: (pc(V[(c, "electricity_emissions", "2025")], V[(c, "electricity_emissions", "2015")]), pc(V[(c, "electricity_demand", "2025")], V[(c, "electricity_demand", "2015")])) for c in st}
    hit = [c for c in st if ch[c][0] < 0 and ch[c][1] > 0]
    rows = []
    for c in st:
        rows += [row(T, f"owid_energy:{c}", "electricity_emissions_change_pct", "2025-01-01T00:00:00Z", ch[c][0], f"{ON[c]}: power's CO2, 2025 against 2015 (%)", c),
                 row(T, f"owid_energy:{c}", "electricity_demand_change_pct", "2025-01-01T00:00:00Z", ch[c][1], f"{ON[c]}: electricity used, 2025 against 2015 (%)", c)]
    f = answer("q1359", QT["q1359"], "", [], rows, [T],
               "Our World in Data's energy data, from Ember: electricity demand (TWh) and the greenhouse gases of making it (CO2 equivalent), by country, 2015 and "
               "2025. Countries that used 10 TWh or more in 2015; Ember's 2025 figures are held for fewer countries, so the count is of those with both years.")
    set_("q1359", f, "base", len(base)); set_("q1359", f, "held", len(st)); set_("q1359", f, "count", len(hit)); set_("q1359", f, "list", " ".join(hit))
    set_("q1359", f, "missing_2025", " ".join(c for c in base if c not in st))
    set_("q1359", f, "count_both_fell", sum(1 for c in st if ch[c][0] < 0 and ch[c][1] <= 0)); set_("q1359", f, "count_co2_rose", sum(1 for c in st if ch[c][0] >= 0))
    for c in hit:
        set_("q1359", f, f"{c}_co2_pct", ch[c][0]); set_("q1359", f, f"{c}_demand_pct", ch[c][1])
    A["q1359"]["sentence"] = (f"Of the {f['held']} countries that used 10 TWh of electricity or more in 2015 and are held for 2025, {f['count']} used more electricity in "
                              f"2025 while their power plants put out less CO2, the US among them ({ch['USA'][1]:+.0f}% electricity, {ch['USA'][0]:+.0f}% CO2); "
                              f"{f['count_both_fell']} cut both, and in {f['count_co2_rose']} power's CO2 rose.")

    T = "noaa_cpc_degree_days_daily"
    d = read(T, usecols=SER); d = d[(d.variable == "hdd") & (d.ts_utc.str[5:10] <= "10-21")].copy(); d["v"] = num(d.value); d = d[d.v.notna()]
    d["st"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    g = d.groupby(["st", "y"]).v.agg(["sum", "size"])
    full = {y: len(pd.date_range(f"{y}-01-01", f"{y}-10-21")) for y in ("2024", "2025", "2026")}
    st = sorted(s for s in ST51 if all((s, y) in g.index and g.loc[(s, y), "size"] == full[y] for y in full))
    a5 = [s for s in st if g.loc[(s, "2026"), "sum"] > g.loc[(s, "2025"), "sum"]]; a4 = [s for s in st if g.loc[(s, "2026"), "sum"] > g.loc[(s, "2024"), "sum"]]
    rows = [row(T, f"cpc_dd:{s}", "hdd_jan1_oct21", f"{y}-01-01T00:00:00Z", float(g.loc[(s, y), "sum"]), f"{NAMES.get(s, 'the lower 48')}: heating degree days, 1 January to 21 October", f"{s} {y}")
            for s in st + ["conus"] for y in ("2024", "2025", "2026")]
    f = answer("q1360", QT["q1360"], "", [], rows, [T],
               "NOAA's Climate Prediction Center: heating degree days by state, weighted by where people live, a day; a day's degree days are how far its average "
               "temperature fell below 65 F, the measure of the heating homes need. Summed over 1 January to 21 October (the newest day held), each year.")
    set_("q1360", f, "held", len(st)); set_("q1360", f, "count_vs_2025", len(a5)); set_("q1360", f, "list_vs_2025", " ".join(a5))
    set_("q1360", f, "count_vs_2024", len(a4)); set_("q1360", f, "list_vs_2024", " ".join(a4))
    both = sorted(set(a5) & set(a4)); set_("q1360", f, "count_both", len(both)); set_("q1360", f, "list_both", " ".join(both))
    for y in ("2024", "2025", "2026"):
        set_("q1360", f, f"conus_{y}", float(g.loc[("conus", y), "sum"])); set_("q1360", f, f"days_{y}", int(g.loc[("conus", y), "size"]))
    A["q1360"]["sentence"] = (f"Homes needed more heating from 1 January to 21 October 2026 than in the same days of 2025 in {f['count_vs_2025']} of the 48 contiguous states, "
                              f"all of them in the East, from Maine to Florida, and more than in 2024 in {f['count_vs_2024']}. For the lower 48 as a whole, weighted by where "
                              f"people live, 2026 needed {abs(pc(f['conus_2026'], f['conus_2025'])):.0f}% less heating than 2025 and about as much as 2024 "
                              f"({f['conus_2026']:,.0f} degree days against {f['conus_2025']:,.0f} and {f['conus_2024']:,.0f}).")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_br.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBR.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
