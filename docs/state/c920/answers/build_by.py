"""Chain 920, Part BY, route 1: answer the twenty questions of questions_by.md (q1481 to q1500) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1481.csv to q1500.csv,
their .py and .do files, and answersBY.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_by.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1481, 1501)]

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
    for l_ in open("C:/Users/Shared/Documents/erw-w3/docs/state/c920/questions_by.md", encoding="utf-8"):
        m_ = _re.match(r"^- \*\*(q\d+)\.\*\* (.+?) \(`[^`]+`(?:, `[^`]+`)*\)$", l_.rstrip("\n"))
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


    import collections
    import zoneinfo

    def lst_(xs):
        xs = list(xs)
        return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

    def fmax(dct):
        return sorted(dct, key=lambda k: (-dct[k], k))[0]

    def fmin(dct):
        return sorted(dct, key=lambda k: (dct[k], k))[0]

    def ser(T, keep, extra=()):
        d = read(T, usecols=SER + list(extra)); d = S(d, ["entity", "variable", "ts_utc"] + list(extra)); d["v"] = num(d.value)
        return d[keep(d) & d.v.notna()].copy()

    def serc(T, keep, extra=()):
        """ser() for a large table, read in chunks."""
        parts = []
        for ch in read(T, usecols=SER + list(extra), chunks=True):
            ch = S(ch, ["entity", "variable", "ts_utc"] + list(extra)); ch["v"] = num(ch.value)
            parts.append(ch[keep(ch) & ch.v.notna()])
        return pd.concat(parts).copy()

    def decm(ts, last):
        return (ts.str[5:7] == "12") & (ts.str[8:10] >= "01") & (ts.str[8:10] <= f"{last:02d}")

    _b = read("ba_boundaries", usecols=["x_eia930_code", "x_eia930_name"]); _b = S(_b, ["x_eia930_code", "x_eia930_name"])
    BA930 = {c: n_ for c, n_ in zip(_b.x_eia930_code, _b.x_eia930_name) if c and n_}

    def ban(code):
        return f"{BA930[code]} ({code})" if code in BA930 else code

    # ================= BY1. December so far
    T = "eia930_ba_demand_hourly"
    d = serc(T, lambda x: (x.variable == "demand_mw") & decm(x.ts_utc, 15)); d["y"] = d.ts_utc.str[:4]; d["b"] = d.entity.str[7:]
    g = d.groupby(["b", "y"]).v.agg(["max", "size"]).reset_index(); g = g[g["size"] >= 300]
    PK = {(b, y): float(m) for b, y, m in zip(g.b, g.y, g["max"])}
    bas = sorted({b for (b, y) in PK}); held = [b for b in bas if all((b, str(y)) in PK for y in range(2018, 2027))]
    rec, sus = [], []
    for b in held:
        pv = max(PK[(b, str(y))] for y in range(2018, 2026))
        if PK[(b, "2026")] > pv:
            (sus if PK[(b, "2026")] > 1.5 * pv else rec).append(b)
    rows = [row(T, f"eia930:{b}", "demand_mw", f"{y}-12-01T00:00:00Z", PK[(b, y)], f"{b}: highest hour of demand, 1 to 15 December {y} (MW)", f"{b} {y}")
            for b in held for y in [str(x) for x in range(2018, 2027)]]
    f = answer("q1481", QT["q1481"], "", [], rows, [T],
               "EIA-930's demand of each balancing authority, MW each hour (EIA's adjusted value where it gives one), 1 to 15 December, UTC days. A year counts "
               "for an authority with 300 or more of its 360 hours; an authority is counted when it holds 2026 and every year from 2018 and its highest hour of "
               "2026 is above every earlier year's. A highest hour of more than 1.5 times the earlier record is counted apart as suspect: one hour can be a "
               "reporting error. The highest hour is one hour; weather is not removed. Names are EIA-930's, from the ERW's table of balancing authority areas.")
    set_("q1481", f, "bas_2026", len([b for b in bas if (b, "2026") in PK])); set_("q1481", f, "bas_all_years", len(held))
    set_("q1481", f, "count_record", len(rec)); set_("q1481", f, "list_record", " ".join(f"eia930:{b}" for b in rec)); set_("q1481", f, "list_suspect", " ".join(f"eia930:{b}" for b in sus))
    for b in rec + sus:
        set_("q1481", f, f"peak_2026_eia930:{b}", PK[(b, "2026")]); set_("q1481", f, f"prev_record_eia930:{b}", max(PK[(b, str(y))] for y in range(2018, 2026)))
    A["q1481"]["tables"].append("ba_boundaries")
    big = sorted(rec, key=lambda b: -PK[(b, "2026")])[:3]
    bigs = lst_(f"{ban(b)}, {PK[(b, '2026')]:,.0f} MW against {max(PK[(b, str(y))] for y in range(2018, 2026)):,.0f}" for b in big)
    A["q1481"]["sentence"] = (f"In {len(rec)} of the {len(held)} balancing authorities that hold every December from 2018, the busiest hour of 1 to 15 December "
                              f"2026 was higher than on the same days of any earlier year; the largest were {bigs}. "
                              f"{lst_(ban(b) for b in sus)} is counted apart: its 2026 hour is more than 1.5 times its earlier record.")

    T = "eia930_region_pair_hourly"
    d = ser(T, lambda x: (x.entity == "eia930:CAN-NE") & decm(x.ts_utc, 14)); d["y"] = d.ts_utc.str[:4]
    g = d.groupby("y").v.agg(["mean", "size", "sum"])
    rows = [row(T, "eia930:CAN-NE", "interchange_mw", f"{y}-12-01T00:00:00Z", float(g.loc[y, "sum"]), f"Canada to New England: MWh, 1 to 14 December {y}", f"CAN-NE {y}") for y in g.index]
    f = answer("q1482", QT["q1482"], "", [], rows, [T],
               "EIA-930's interchange between EIA's Canada and New England regions, MW sent from Canada to New England each hour (below zero, New England sent "
               "power north), 1 to 14 December, UTC days; every year holds all 336 hours. Only ISO New England reports these ties (Canadian authorities do not "
               "file EIA-930), and interchange_pair_daily splits them: Hydro-Quebec's tie and New Brunswick's. No cause is in the tables.")
    for y in g.index:
        set_("q1482", f, f"hours_{y}", int(g.loc[y, "size"])); set_("q1482", f, f"mean_mw_{y}", float(g.loc[y, "mean"]))
    T2 = "interchange_pair_daily"
    e_ = ser(T2, lambda x: x.entity.isin(["eia930:HQT-ISNE", "eia930:ISNE-NBSO"]) & decm(x.ts_utc, 14), extra=["x_basis"])
    e_["k"] = ["hqt" if "HQT" in e else "nbso" for e in e_.entity]; e_["mw"] = [v / 24 if k == "hqt" else -v / 24 for k, v in zip(e_.k, e_.v)]; e_["y"] = e_.ts_utc.str[:4]
    for (k, y), gg in e_.groupby(["k", "y"]):
        set_("q1482", f, f"{k}_days_{y}", len(gg)); set_("q1482", f, f"{k}_mean_mw_{y}", float(gg.mw.mean())); set_("q1482", f, f"{k}_basis_{y}", " ".join(sorted(set(gg.x_basis))))
        rows.append(row(T2, "eia930:HQT-ISNE" if k == "hqt" else "eia930:ISNE-NBSO", "interchange_mwh", f"{y}-12-01T00:00:00Z", float(gg.mw.mean()),
                        f"{'Hydro-Quebec' if k == 'hqt' else 'New Brunswick'} to New England: mean MW, 1 to 14 December {y} (Eastern days)", f"{k} {y}"))
        if k == "hqt":
            set_("q1482", f, f"hqt_days_in_{y}", int((gg.mw > 0).sum()))
            for t_, w_ in zip(gg.ts_utc, gg.mw):
                rows.append(row(T2, "eia930:HQT-ISNE", "interchange_mwh", t_, float(w_), f"Hydro-Quebec to New England: mean MW over the day, {t_[:10]} (Eastern day)", f"hqt day {t_[:10]}"))
    A["q1482"]["tables"].append(T2)
    A["q1482"]["sentence"] = (f"From 1 to 14 December 2026 New England took {f['mean_mw_2026']:,.0f} MW from Canada on average, where in 2025 it sent {-f['mean_mw_2025']:,.0f} MW "
                              f"the other way, and took between {min(f['mean_mw_' + str(y)] for y in range(2018, 2025)):,.0f} and "
                              f"{max(f['mean_mw_' + str(y)] for y in range(2018, 2025)):,.0f} MW in every year from 2018 to 2024; on Hydro-Quebec's "
                              f"tie the mean went from {f['hqt_mean_mw_2024']:,.0f} MW into New England in 2024 to {-f['hqt_mean_mw_2025']:,.0f} MW out of it in 2025 and "
                              f"{f['hqt_mean_mw_2026']:,.0f} MW into it in 2026.")

    T = "ercot_rtm_price_adders"
    d = ser(T, lambda x: x.variable.isin(["rtorpa_mean", "rtordpa_mean", "rtrdpa_mean"]) & (x.ts_utc.str[5:7] == "12") & (x.ts_utc.str[8:13] >= "01T06") & (x.ts_utc.str[8:13] < "13T06"))
    d["h"] = d.ts_utc.str[:13]
    W = d.pivot_table(index="h", columns="variable", values="v", aggfunc="first")
    for c in ("rtorpa_mean", "rtordpa_mean", "rtrdpa_mean"):
        if c not in W:
            W[c] = float("nan")
    W["add"] = [o + (r if r == r else 0.0) if o == o else (n_ if n_ == n_ else float("nan")) for o, r, n_ in zip(W.rtorpa_mean, W.rtordpa_mean, W.rtrdpa_mean)]
    W = W[W["add"].notna()]; W["y"] = W.index.str[:4]
    g = W.groupby("y")["add"].agg(["mean", "max", "size"])
    rows = [row(T, "ercot:system", "reserve_adders_in_energy_price", f"{y}-12-01T06:00:00Z", float(g.loc[y, "mean"]),
                f"ERCOT: reserve price adders in the real-time price, mean of the hours of 1 to 12 December {y}, Central days (USD/MWh)", f"adder {y}") for y in g.index]
    f = answer("q1483", QT["q1483"], "", [], rows, [T],
               "ERCOT's real-time price adders, each hour's time-weighted mean, 1 to 12 December, Central days. To 4 December 2025 the adders in the energy price "
               "were the on-line reserve price adder and the on-line reliability deployment adder (from June 2015), summed; the off-line adder is paid to off-line "
               "reserves, not added to the energy price. On 5 December 2025 ERCOT's real-time co-optimization replaced the ORDC adders, and the reliability "
               "deployment price adder for energy is the one held since: the 2026 figure is a different adder. Nominal dollars; 12 December 2026 lacks its "
               "last hour.")
    for y in g.index:
        set_("q1483", f, f"hours_{y}", int(g.loc[y, "size"])); set_("q1483", f, f"mean_{y}", float(g.loc[y, "mean"])); set_("q1483", f, f"max_{y}", float(g.loc[y, "max"]))
    hi = fmax({y: f[f"mean_{y}"] for y in g.index})
    A["q1483"]["sentence"] = (f"From 1 to 12 December 2026 ERCOT's one remaining price adder added ${f['mean_2026']:.3f} a MWh to its real-time price on average "
                              f"(${f['max_2026']:.2f} in its highest hour), against ${f['mean_2025']:.2f} in 2025 and ${f[f'mean_{hi}']:.2f} in {hi}, the most of the "
                              f"years from 2014; the reserve adders of the years before ended on 4 December 2025.")

    T = "caiso_as_prices"
    d = ser(T, lambda x: (x.variable == "as_price_dam_sr") & (x.ts_utc.str[5:7] == "12")); d["h"] = d.ts_utc.str[:13]
    d = d[(d.h >= d.ts_utc.str[:4] + "-12-01T08") & (d.h < d.ts_utc.str[:4] + "-12-17T08")]
    W = d.pivot_table(index="h", columns="entity", values="v", aggfunc="first").dropna(); W["y"] = W.index.str[:4]
    W["sum"] = W["caiso:AS_CAISO"] + W["caiso:AS_CAISO_EXP"]
    g = W.groupby("y").agg(m=("sum", "mean"), a=("caiso:AS_CAISO", "mean"), x=("caiso:AS_CAISO_EXP", "mean"), n=("sum", "size"))
    rows = [row(T, "caiso:AS_CAISO_EXP", "as_price_dam_sr", f"{y}-12-01T08:00:00Z", float(g.loc[y, "m"]),
                f"CAISO: day-ahead spinning reserve, the two regions' prices summed, mean of 1 to 16 December {y}, Pacific days (USD per MW-hour)", f"sr {y}") for y in g.index]
    f = answer("q1484", QT["q1484"], "", [], rows, [T],
               "CAISO's day-ahead clearing price of spinning reserve, US dollars per MW held for an hour, the mean of the hours of 1 to 16 December, Pacific "
               "days. A resource inside CAISO is in both of the table's regions, the system (AS_CAISO, $0 in nearly every hour) and the system with the "
               "interties (AS_CAISO_EXP), so its price is the two summed. Nominal dollars. The price of holding capacity, not of energy.")
    for y in g.index:
        set_("q1484", f, f"hours_{y}", int(g.loc[y, "n"])); set_("q1484", f, f"mean_{y}", float(g.loc[y, "m"]))
        set_("q1484", f, f"mean_caiso_{y}", float(g.loc[y, "a"])); set_("q1484", f, f"mean_exp_{y}", float(g.loc[y, "x"]))
    A["q1484"]["sentence"] = (f"CAISO's day-ahead spinning reserve cost ${f['mean_2026']:.2f} per MW an hour on average from 1 to 16 December 2026, against "
                              f"${f['mean_2025']:.2f} in 2025, ${f['mean_2024']:.2f} in 2024 and ${f['mean_2023']:.2f} in 2023.")

    T = "eia930_all_emissions"
    d = serc(T, lambda x: (x.entity == "eia930:US48") & x.variable.isin(["co2_emissions_coal", "co2_emissions_natural_gas", "co2_emissions_generated"])
             & (x.ts_utc.str[:4] >= "2019") & (x.ts_utc.str[5:10] < "11-18"))
    d["h"] = d.ts_utc.str[:13]
    W = d.pivot_table(index="h", columns="variable", values="v", aggfunc="first").dropna(); W["y"] = W.index.str[:4]
    g = W.groupby("y").agg(c=("co2_emissions_coal", "sum"), n_=("co2_emissions_natural_gas", "sum"), t=("co2_emissions_generated", "sum"), h=("co2_emissions_generated", "size"))
    rows = []
    for y in g.index:
        rows += [row(T, "eia930:US48", "co2_emissions_coal", f"{y}-01-01T00:00:00Z", float(g.loc[y, "c"]), f"Lower 48: CO2 from coal, 1 January to 17 November {y} (t)", f"coal {y}"),
                 row(T, "eia930:US48", "co2_emissions_generated", f"{y}-01-01T00:00:00Z", float(g.loc[y, "t"]), f"Lower 48: CO2 from generation, 1 January to 17 November {y} (t)", f"all {y}")]
    f = answer("q1485", QT["q1485"], "", [], rows, [T],
               "EIA-930's estimate of the CO2 from power generation in the lower 48, tonnes each hour: generation by fuel times EIA's emission factor for each fuel and "
               "balancing authority. Hours holding coal's, gas's and the total, 1 January to 17 November, UTC days. An estimate, not a measurement at the stacks; "
               "the share is of power generation's CO2 only.")
    for y in g.index:
        set_("q1485", f, f"hours_{y}", int(g.loc[y, "h"])); set_("q1485", f, f"coal_t_{y}", float(g.loc[y, "c"])); set_("q1485", f, f"total_t_{y}", float(g.loc[y, "t"]))
        set_("q1485", f, f"coal_share_{y}", float(100 * g.loc[y, "c"] / g.loc[y, "t"])); set_("q1485", f, f"gas_share_{y}", float(100 * g.loc[y, "n_"] / g.loc[y, "t"]))
    A["q1485"]["sentence"] = (f"From 1 January to 17 November 2026 coal gave {f['coal_share_2026']:.1f}% of the CO2 from the lower 48's power generation and natural gas "
                              f"{f['gas_share_2026']:.1f}%, against {f['coal_share_2025']:.1f}% and {f['gas_share_2025']:.1f}% in 2025, {f['coal_share_2024']:.1f}% and "
                              f"{f['gas_share_2024']:.1f}% in 2024, and {f['coal_share_2019']:.1f}% and {f['gas_share_2019']:.1f}% in 2019.")

    T = "carbon_intensity_monthly"
    d = ser(T, lambda x: x.variable.isin(["intensity_demand_over_held_hours", "intensity_demand_hours_held"]) & (x.ts_utc.str[5:7] == "11") & x.ts_utc.str[:4].isin(["2018", "2026"]))
    d["b"] = d.entity.str[7:]; d["y"] = d.ts_utc.str[:4]
    KG = {(b, y): v for b, y, v, k in zip(d.b, d.y, d.v, d.variable) if k == "intensity_demand_over_held_hours"}
    HH = {(b, y): v for b, y, v, k in zip(d.b, d.y, d.v, d.variable) if k == "intensity_demand_hours_held"}
    I7 = ["CISO", "ERCO", "ISNE", "MISO", "NYIS", "PJM", "SWPP"]
    rows = [row(T, f"eia930:{b}", "intensity_demand_over_held_hours", f"{y}-11-01T00:00:00Z", KG[(b, y)], f"{b}: CO2 per MWh consumed, November {y}, hours held (kg)", f"{b} {y}")
            for b in I7 + ["US48"] for y in ("2018", "2026") if (b, y) in KG]
    f = answer("q1486", QT["q1486"], "", [], rows, [T],
               "CO2 per MWh consumed: EIA-930's estimated CO2 of the power each authority used (generated, plus imported, less exported) over its demand, in the "
               "hours held, written where 90% or more of the month's hours are held (the ERW's derived table). November 2026 has its hours to 29 November. CAISO's "
               "November 2026 and ERCOT's November 2018 hold too few hours to be written. EIA's emissions are estimates.")
    for b in I7 + ["US48"]:
        for y in ("2018", "2026"):
            if (b, y) in KG:
                set_("q1486", f, f"kg_{b}_{y}", float(KG[(b, y)]))
            if (b, y) in HH:
                set_("q1486", f, f"hours_{b}_{y}", float(HH[(b, y)]))
    i26 = {b: KG[(b, "2026")] for b in I7 if (b, "2026") in KG}
    set_("q1486", f, "lowest_2026", fmin(i26)); set_("q1486", f, "held_2026", " ".join(sorted(i26)))
    CH = {b: pc(KG[(b, "2026")], KG[(b, "2018")]) for b in I7 if (b, "2026") in KG and (b, "2018") in KG}
    set_("q1486", f, "both", " ".join(sorted(CH))); set_("q1486", f, "largest_fall", fmin(CH))
    for b in CH:
        set_("q1486", f, f"change_pct_{b}", CH[b])
    IN = {"ISNE": "New England", "MISO": "MISO", "NYIS": "New York", "PJM": "PJM", "SWPP": "SPP", "ERCO": "ERCOT", "CISO": "CAISO"}
    lo = f["lowest_2026"]; fa = f["largest_fall"]
    A["q1486"]["sentence"] = (f"In November 2026 {IN[lo]} had the lowest CO2 per MWh consumed of the {len(i26)} ISO grids held, {f[f'kg_{lo}_2026']:.0f} kg, and "
                              f"{IN[fa]}'s fell the most since November 2018, {-CH[fa]:.0f}% to {f[f'kg_{fa}_2026']:.0f} kg; New York's rose {CH['NYIS']:.0f}%; the lower 48's "
                              f"was {f['kg_US48_2026']:.0f} kg against {f['kg_US48_2018']:.0f}.")

    T = "ercot_wind_solar_hsl_daily"
    d = ser(T, lambda x: x.variable.isin(["wind_below_hsl_mwh", "solar_below_hsl_mwh", "wind_hsl_mwh", "solar_hsl_mwh"]))
    W = d.pivot_table(index=d.ts_utc.str[:10], columns="variable", values="v", aggfunc="first").dropna()
    SP = {"dec": W[(W.index >= "2026-12-01") & (W.index <= "2026-12-14")], "oct": W[W.index.str[:7] == "2026-10"], "nov": W[W.index.str[:7] == "2026-11"]}
    rows = []
    for k, w in SP.items():
        for c in ("wind_below_hsl_mwh", "solar_below_hsl_mwh", "wind_hsl_mwh", "solar_hsl_mwh"):
            rows.append(row(T, "ercot:system", c, f"{w.index.min()}T00:00:00Z", float(w[c].sum()), f"ERCOT: {c}, {k} 2026, days holding all four (MWh)", f"{c} {k}"))
    f = answer("q1487", QT["q1487"], "", [], rows, [T],
               "ERCOT's wind and solar: output each hour against the High Sustained Limit (HSL), what the plants could have made in that hour's wind and sun as "
               "they report it. Output below the limit is the ERW's estimate of what was turned down, not ERCOT's figure: ERCOT publishes no curtailment "
               "total, and an HSL can be set high. Days holding all four sums; October lacks 3 days and November 6. No cause is in the table.")
    for k, w in SP.items():
        set_("q1487", f, f"days_{k}", len(w)); set_("q1487", f, f"share_{k}", float(100 * (w.wind_below_hsl_mwh.sum() + w.solar_below_hsl_mwh.sum()) / (w.wind_hsl_mwh.sum() + w.solar_hsl_mwh.sum())))
        set_("q1487", f, f"wind_share_{k}", float(100 * w.wind_below_hsl_mwh.sum() / w.wind_hsl_mwh.sum())); set_("q1487", f, f"solar_share_{k}", float(100 * w.solar_below_hsl_mwh.sum() / w.solar_hsl_mwh.sum()))
        set_("q1487", f, f"unmade_mwh_{k}", float(w.wind_below_hsl_mwh.sum() + w.solar_below_hsl_mwh.sum()))
    A["q1487"]["sentence"] = (f"From 1 to 14 December 2026 ERCOT's wind and solar plants made {f['share_dec']:.1f}% less than they could have ({f['unmade_mwh_dec'] / 1000:,.0f} GWh), "
                              f"against {f['share_nov']:.1f}% in November and {f['share_oct']:.1f}% in October; for solar it was {f['solar_share_dec']:.1f}% and for wind "
                              f"{f['wind_share_dec']:.1f}%.")

    T = "eia930_ba_supply_hourly"; T2 = "eia930_ba_demand_hourly"
    s_ = serc(T, lambda x: (x.variable == "total_interchange_mw") & decm(x.ts_utc, 14) & x.ts_utc.str[:4].isin(["2025", "2026"]))
    m_ = serc(T2, lambda x: (x.variable == "demand_mw") & decm(x.ts_utc, 14) & x.ts_utc.str[:4].isin(["2025", "2026"]))
    j = s_[["entity", "ts_utc", "v"]].merge(m_[["entity", "ts_utc", "v"]], on=["entity", "ts_utc"], suffixes=("_ti", "_dm")); j["y"] = j.ts_utc.str[:4]
    g = j.groupby(["entity", "y"]).agg(imp=("v_ti", lambda s: float(-s.sum())), dm=("v_dm", "sum"), n=("v_dm", "size")).reset_index()
    G = {(e, y): (i, dm, n) for e, y, i, dm, n in zip(g.entity, g.y, g.imp, g.dm, g.n)}
    SH = {}
    for e in sorted({e for (e, y) in G}):
        if (e, "2025") in G and (e, "2026") in G and G[(e, "2025")][2] >= 300 and G[(e, "2026")][2] >= 300 and G[(e, "2025")][1] > 0 and G[(e, "2026")][1] > 0:
            SH[e] = (100 * G[(e, "2026")][0] / G[(e, "2026")][1], 100 * G[(e, "2025")][0] / G[(e, "2025")][1])
    o = sorted(SH, key=lambda e: (-SH[e][0], e))
    rows = []
    for e in o[:10]:
        for y in ("2025", "2026"):
            rows += [row(T, e, "net_imports_mwh", f"{y}-12-01T00:00:00Z", G[(e, y)][0], f"{e[7:]}: net imports, 1 to 14 December {y} (MWh)", f"{e[7:]} imports {y}"),
                     row(T2, e, "demand_mwh", f"{y}-12-01T00:00:00Z", G[(e, y)][1], f"{e[7:]}: demand, 1 to 14 December {y} (MWh)", f"{e[7:]} demand {y}")]
    f = answer("q1488", QT["q1488"], "", [], rows, [T, T2],
               "EIA-930: each balancing authority's net imports (its total interchange turned round: EIA counts power leaving as positive) over its demand, summed "
               "over the hours holding both, 1 to 14 December, UTC days; authorities with 300 or more of the 336 hours in both years. An authority is the operator "
               "of a grid area, not a market: some small ones own little or no generation and buy nearly all their power, and an authority can take power from "
               "a neighbour that its own utility owns. Names are EIA-930's, from the ERW's table of balancing authority areas.")
    set_("q1488", f, "bas", len(SH)); A["q1488"]["tables"].append("ba_boundaries")
    for i, e in enumerate(o[:5]):
        set_("q1488", f, f"top{i + 1}", e); set_("q1488", f, f"top{i + 1}_share_2026", SH[e][0]); set_("q1488", f, f"top{i + 1}_share_2025", SH[e][1])
    set_("q1488", f, "count_import_half_2026", len([e for e in SH if SH[e][0] >= 50]))
    A["q1488"]["sentence"] = (f"Of the {len(SH)} balancing authorities held, {f['count_import_half_2026']} took half or more of the power they used from their neighbours "
                              f"from 1 to 14 December 2026; after {ban(o[0][7:])}, {SH[o[0]][0]:.0f}%, the largest shares were {lst_(f'{ban(e[7:])} {SH[e][0]:.0f}% (against {SH[e][1]:.0f}% in 2025)' for e in o[1:5])}.")

    # ================= BY2. America and the world over the years
    T = "state_generation_mix_monthly"
    d = ser(T, lambda x: x.variable.isin(["net_generation_coal_mwh", "net_generation_natural_gas_mwh"]) & x.ts_utc.str[:4].isin(["2008", "2016", "2026"]) & (x.ts_utc.str[5:7] <= "09"))
    d["st"] = d.entity.str[4:]; d["y"] = d.ts_utc.str[:4]; d = d[d.st.isin(ST51)]
    g = d.groupby(["st", "y", "variable"]).v.sum()
    rows = [row(T, f"eia:{st}", k, f"{y}-01-01T00:00:00Z", float(g[(st, y, k)]), f"{NAMES[st]}: {k}, January to September {y} (MWh)", f"{st} {y} {k[15:-4]}")
            for (st, y, k) in g.index]
    f = answer("q1489", QT["q1489"], "", [], rows, [T],
               "EIA-923's net generation by state, January to September, as the ERW groups it: coal (EIA's COW) against natural gas (NG); the 50 states and the "
               "District of Columbia; a state with no row for a fuel counts it as zero. 2026's months are EIA's preliminary figures. Net generation is by where "
               "the plant stands, not where its power is used; rooftop solar is not in the table.")
    CC = {}
    for y in ("2008", "2016", "2026"):
        hit = sorted(st for st in ST51 if float(g.get((st, y, "net_generation_coal_mwh"), 0.0)) > float(g.get((st, y, "net_generation_natural_gas_mwh"), 0.0)))
        set_("q1489", f, f"count_{y}", len(hit)); set_("q1489", f, f"list_{y}", " ".join(hit)); CC[y] = hit
    A["q1489"]["sentence"] = (f"From January to September 2026 coal made more electricity than natural gas in {f['count_2026']} states ({lst_(NAMES[s] for s in CC['2026'])}), "
                              f"against {f['count_2016']} in the same months of 2016 and {f['count_2008']} in 2008.")

    T = "eia861_utility_sales"
    d = ser(T, lambda x: x.variable.isin(["residential_sales", "residential_revenue"]) & x.ts_utc.str[:4].isin(["2015", "2025"]), extra=["node", "x_utility_number"])
    W = d.pivot_table(index=["entity", "ts_utc"], columns="variable", values="v", aggfunc="first").dropna().reset_index()
    W["u"] = W.entity.str.split(":").str[1]; W["y"] = W.ts_utc.str[:4]
    g = W.groupby(["u", "y"])[["residential_sales", "residential_revenue"]].sum()
    NM = {(u, t[:4]): n_ for u, t, n_ in zip(d.x_utility_number, d.ts_utc, d.node)}
    u25 = {u: float(v) for (u, y), v in g.residential_sales.items() if y == "2025"}
    tu = fmax(u25)
    rows = [row(T, f"eia861:{tu}", k, f"{y}-01-01T00:00:00Z", float(g.loc[(tu, y), k]), f"{NM[(tu, y)]}: {k}, {y}, every state and part ({'MWh' if 'sales' in k else 'USD'})", f"{tu} {y} {k}")
            for y in ("2015", "2025") for k in ("residential_sales", "residential_revenue")]
    f = answer("q1490", QT["q1490"], "", [], rows, [T],
               "EIA-861: each utility's sales to homes and its revenue from them, summed over its states and parts, rows holding both (observed rows; EIA's "
               "imputed rows are not taken). Revenue over sales is the average a home paid per kWh, all charges in the revenue; nominal cents.")
    set_("q1490", f, "top_2025", tu); set_("q1490", f, "top_name_2025", NM[(tu, "2025")]); set_("q1490", f, "top_mwh_2025", float(g.loc[(tu, "2025"), "residential_sales"]))
    for y in ("2025", "2015"):
        set_("q1490", f, f"top_cents_{y}", float(100 * g.loc[(tu, y), "residential_revenue"] / (1000 * g.loc[(tu, y), "residential_sales"])))
    set_("q1490", f, "top_mwh_2015", float(g.loc[(tu, "2015"), "residential_sales"])); set_("q1490", f, "second_2025", order(u25)[1])
    A["q1490"]["sentence"] = (f"{f['top_name_2025']} sold the most electricity to homes in 2025, {f['top_mwh_2025'] / 1e6:.1f} TWh against {f['top_mwh_2015'] / 1e6:.1f} TWh in "
                              f"2015, and its homes paid {f['top_cents_2025']:.2f} cents a kWh on average against {f['top_cents_2015']:.2f} cents in 2015.")

    T = "eia_seds_state_energy"; T2 = "census_county_population"
    e_ = ser(T, lambda x: x.entity.str.startswith("eia_seds:TETCV:") & (x.ts_utc.str[:4] == "2024")); EX = {e.split(":")[2]: v for e, v in zip(e_.entity, e_.v)}
    p_ = ser(T2, lambda x: (x.variable == "population_estimate") & (x.ts_utc.str[:4] == "2024"), extra=["x_state"])
    NS = {v: k for k, v in NAMES.items()}; NS["District of Columbia"] = "DC"
    p_["st"] = [NS.get(s) for s in p_.x_state]; POP = p_[p_.st.isin(ST51)].groupby("st").v.sum()
    PER = {st: EX[st] / float(POP[st]) for st in ST51 if st in EX and st in POP.index}
    rows = [row(T, f"eia_seds:TETCV:{st}", "value", "2024-01-01T00:00:00Z", EX[st], f"{NAMES[st]}: total energy expenditures, 2024 (USD)", f"{st} spend") for st in ST51] + \
           [row(T2, f"census:state:{st}", "population_estimate", "2024-07-01T00:00:00Z", float(POP[st]), f"{NAMES[st]}: population, 1 July 2024 (counties summed)", f"{st} pop") for st in ST51]
    f = answer("q1491", QT["q1491"], "", [], rows, [T, T2],
               "EIA's State Energy Data System: total energy expenditures, all sectors (homes, businesses, industry and transport, fuel bought for vehicles "
               "included), 2024, nominal dollars, over the Census Bureau's population estimate of 1 July 2024, the counties summed. Spending by industry and by "
               "trucks and planes is in the total, so a state with heavy industry or long hauls spends more per resident than its homes do.")
    set_("q1491", f, "held", len(PER)); set_("q1491", f, "highest", fmax(PER)); set_("q1491", f, "lowest", fmin(PER))
    set_("q1491", f, "highest_usd", PER[fmax(PER)]); set_("q1491", f, "lowest_usd", PER[fmin(PER)]); set_("q1491", f, "us_usd", EX["US"] / float(POP.sum()))
    for i, st in enumerate(order(PER)[:5]):
        set_("q1491", f, f"top{i + 1}", st); set_("q1491", f, f"top{i + 1}_usd", PER[st])
    A["q1491"]["sentence"] = (f"In 2024 {NAMES[f['highest']]} spent the most on energy for each resident, ${f['highest_usd']:,.0f}, and {NAMES[f['lowest']]} the least, "
                              f"${f['lowest_usd']:,.0f}, against ${f['us_usd']:,.0f} across the country; after Alaska came {lst_(f'{NAMES[st]} (${PER[st]:,.0f})' for st in order(PER)[1:4])}.")

    T = "eia_seds_state_energy"
    d = ser(T, lambda x: (x.entity.str.startswith("eia_seds:NGEIB:") | x.entity.str.startswith("eia_seds:NGTCB:")) & x.ts_utc.str[:4].isin(["2004", "2024"]))
    D = {(e.split(":")[1], e.split(":")[2], t[:4]): v for e, t, v in zip(d.entity, d.ts_utc, d.v)}
    rows = [row(T, f"eia_seds:{s_}:{st}", "value", f"{y}-01-01T00:00:00Z", D[(s_, st, y)], f"{NAMES.get(st, st)}: {'gas for power' if s_ == 'NGEIB' else 'gas, all users'}, {y} (TBtu)", f"{st} {y} {s_}")
            for st in ST51 + ["US"] for y in ("2004", "2024") for s_ in ("NGEIB", "NGTCB") if (s_, st, y) in D]
    f = answer("q1492", QT["q1492"], "", [], rows, [T],
               "EIA's State Energy Data System: natural gas consumed by the electric power sector against the state's total gas consumption less it (homes, "
               "businesses, industry, transport, and the gas the gas industry uses in its fields, plants and pipelines). Gas burned in a state's power plants "
               "may make power used in another state.")
    for y in ("2004", "2024"):
        hl = [st for st in ST51 if ("NGEIB", st, y) in D and ("NGTCB", st, y) in D]
        hit = sorted(st for st in hl if D[("NGEIB", st, y)] > D[("NGTCB", st, y)] - D[("NGEIB", st, y)])
        set_("q1492", f, f"held_{y}", len(hl)); set_("q1492", f, f"count_{y}", len(hit)); set_("q1492", f, f"list_{y}", " ".join(hit))
        set_("q1492", f, f"us_power_share_{y}", 100 * D[("NGEIB", "US", y)] / D[("NGTCB", "US", y)])
    A["q1492"]["sentence"] = (f"In 2024 power plants burned more natural gas than all other users together in {f['count_2024']} states ({lst_(NAMES[s] for s in f['list_2024'].split())}), "
                              f"against {f['count_2004']} in 2004; across the country they burned {f['us_power_share_2024']:.1f}% of the gas, against {f['us_power_share_2004']:.1f}%.")

    T = "eia_world_coal_annual"
    d = ser(T, lambda x: x.entity.isin(["eia_intl:CHN:7", "eia_intl:WORL:7", "eia_intl:USA:7", "eia_intl:IND:7"]) & (x.variable == "consumption") & x.ts_utc.str[:4].isin(["2000", "2014", "2024"]))
    D = {(e.split(":")[1], t[:4]): v for e, t, v in zip(d.entity, d.ts_utc, d.v)}
    CN = {"CHN": "China", "WORL": "the world", "USA": "the United States", "IND": "India"}
    rows = [row(T, f"eia_intl:{c}:7", "consumption", f"{y}-01-01T00:00:00Z", D[(c, y)], f"{CN[c]}: coal consumption, {y} (short tons)", f"{c} {y}") for (c, y) in sorted(D)]
    f = answer("q1493", QT["q1493"], "", [], rows, [T],
               "EIA's International Energy Statistics: coal consumption, all kinds of coal, short tons, by weight: a ton of lignite counts as much as a ton of hard "
               "coal though it holds less energy. EIA's world total; 2024 is the newest year.")
    for y in ("2000", "2014", "2024"):
        set_("q1493", f, f"china_share_{y}", 100 * D[("CHN", y)] / D[("WORL", y)]); set_("q1493", f, f"china_t_{y}", D[("CHN", y)]); set_("q1493", f, f"world_t_{y}", D[("WORL", y)])
        set_("q1493", f, f"india_share_{y}", 100 * D[("IND", y)] / D[("WORL", y)]); set_("q1493", f, f"us_share_{y}", 100 * D[("USA", y)] / D[("WORL", y)])
    A["q1493"]["sentence"] = (f"China burned {f['china_share_2024']:.1f}% of the world's coal in 2024 ({f['china_t_2024'] / 1e9:.2f} billion short tons), against "
                              f"{f['china_share_2014']:.1f}% in 2014 and {f['china_share_2000']:.1f}% in 2000; India's share was {f['india_share_2024']:.1f}% and the United "
                              f"States' {f['us_share_2024']:.1f}%, from {f['us_share_2000']:.1f}% in 2000.")

    T = "eia_world_oil_gas_annual"
    d = ser(T, lambda x: x.entity.str.endswith(":26") & (x.variable == "production"), extra=["x_area", "node"])
    d = d[(d.x_area == "country") | (d.entity == "eia_intl:WORL:26")]; d["c"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    yn = d[d.c == "WORL"].y.max()
    cs = {c: v for c, v, y in zip(d.c, d.v, d.y) if y == yn and c != "WORL"}
    CNM = {c: n_.split(",")[0] for c, n_ in zip(d.c, d.node)}
    D = {(c, y): v for c, y, v in zip(d.c, d.y, d.v)}
    top5 = order(cs)[:5]
    rows = [row(T, f"eia_intl:{c}:26", "production", f"{y}-01-01T00:00:00Z", D[(c, y)], f"{CNM[c]}: dry natural gas production, {y} (bcf)", f"{c} {y}")
            for c in top5 + ["WORL"] + (["USA"] if "USA" not in top5 else []) for y in ("2015", yn) if (c, y) in D]
    f = answer("q1494", QT["q1494"], "", [], rows, [T],
               f"EIA's International Energy Statistics: dry natural gas production, billion cubic feet; countries only (EIA's regions and former countries left out "
               f"of the ranking); {yn} is the newest year the world total holds.")
    set_("q1494", f, "newest_year", yn)
    for i, c in enumerate(top5):
        set_("q1494", f, f"top{i + 1}", c); set_("q1494", f, f"top{i + 1}_bcf", cs[c])
    set_("q1494", f, "world_bcf", D[("WORL", yn)]); set_("q1494", f, "us_share_newest", 100 * D[("USA", yn)] / D[("WORL", yn)])
    set_("q1494", f, "us_share_2015", 100 * D[("USA", "2015")] / D[("WORL", "2015")]); set_("q1494", f, "us_bcf_2015", D[("USA", "2015")])
    CNA = {c: ("the " if c == "USA" else "") + n_ for c, n_ in CNM.items()}
    A["q1494"]["sentence"] = (f"In {yn}, the newest year held, the countries that produced the most natural gas were {lst_(f'{CNA[c]} ({cs[c] / 1000:.1f} trillion cubic feet)' for c in top5)}; "
                              f"the United States produced {f['us_share_newest']:.1f}% of the world's, against {f['us_share_2015']:.1f}% in 2015.")

    T = "eia_product_supplied_monthly"
    PR = ["MGFUPUS1", "MDIUPUS1", "MKJUPUS1", "MNGUPUS1", "MREUPUS1", "MCKUPUS1", "MSGUPUS1", "MAPUPUS1", "MLUUPUS1", "MNFUPUS1", "MOTUPUS1", "MNSUPUS1", "MWXUPUS1",
          "MKEUPUS1", "MGAUPUS1", "MMSUPUS1"]
    d = ser(T, lambda x: (x.variable == "product_supplied") & x.ts_utc.str[:4].isin(["2019", "2026"]) & (x.ts_utc.str[5:7] <= "07"), extra=["node"])
    d["p"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]; d = d[d.p.isin(PR + ["MTTUPUS1"])]
    PN = {p: n_.replace("U.S. Product Supplied of ", "").replace(" (Thousand Barrels)", "") for p, n_ in zip(d.p, d.node)}
    g = d.groupby(["p", "y"]).v.agg(["sum", "size"])
    DD = {y: sum(calendar.monthrange(int(y), m)[1] for m in range(1, 8)) for y in ("2019", "2026")}
    rows = [row(T, f"eia_product_supplied:{p}", "product_supplied", f"{y}-01-01T00:00:00Z", float(g.loc[(p, y), "sum"]), f"US: {PN[p]}, January to July {y} (thousand barrels)", f"{p} {y}")
            for (p, y) in g.index]
    d2 = ser(T, lambda x: (x.variable == "product_supplied") & x.entity.isin(["eia_product_supplied:METUPUS1", "eia_product_supplied:MNGUPUS1"]), extra=["node"])
    d2["p"] = d2.entity.str.split(":").str[1]; d2["y"] = d2.ts_utc.str[:4]
    g2 = d2.groupby(["p", "y"]).v.agg(["sum", "size"])
    YL = max(y for (p, y) in g2.index if p == "METUPUS1" and g2.loc[(p, y), "size"] == 12 and ("MNGUPUS1", y) in g2.index and g2.loc[("MNGUPUS1", y), "size"] == 12)
    PN2 = {p: n_.replace("U.S. Product Supplied of ", "").replace(" (Thousand Barrels)", "") for p, n_ in zip(d2.p, d2.node)}
    rows += [row(T, f"eia_product_supplied:{p}", "product_supplied", f"{YL}-01-01T00:00:00Z", float(g2.loc[(p, YL), "sum"]),
                 f"US: {PN2[p]}, January to December {YL}, the newest full year the table splits gas liquids (thousand barrels)", f"{p} {YL} year") for p in ("METUPUS1", "MNGUPUS1")]
    d3 = ser(T, lambda x: (x.variable == "product_supplied") & x.entity.isin(["eia_product_supplied:MNGUPUS1", "eia_product_supplied:MGFUPUS1"])
             & (x.ts_utc.str[:4] >= "2019") & (x.ts_utc.str[:4] <= "2026") & (x.ts_utc.str[5:7] <= "07"), extra=["node"])
    d3["p"] = d3.entity.str.split(":").str[1]; d3["y"] = d3.ts_utc.str[:4]
    g3 = d3.groupby(["p", "y"]).v.agg(["sum", "size"])
    rows += [row(T, f"eia_product_supplied:{p}", "product_supplied", f"{y}-01-01T00:00:00Z", float(g3.loc[(p, y), "sum"]), f"US: {PN[p]}, January to July {y} (thousand barrels)", f"{p} {y}")
             for (p, y) in g3.index if y not in ("2019", "2026")]
    f = answer("q1495", QT["q1495"], "", [], rows, [T],
               "EIA's Petroleum Supply Monthly: product supplied, the US, thousand barrels in January to July over the days of those months, at EIA's first level of "
               "products (hydrocarbon gas liquids hold propane, ethane and the butanes). Product supplied is what leaves primary stocks for use, EIA's measure "
               "of consumption; 2026's months are EIA's, newest to July. The table splits gas liquids into ethane, propane and the rest only to 2021: "
               "the answer gives ethane's share of their total in the newest full year split.")
    CH = {}
    for p in PR + ["MTTUPUS1"]:
        if (p, "2019") in g.index and (p, "2026") in g.index and g.loc[(p, "2019"), "size"] == 7 and g.loc[(p, "2026"), "size"] == 7:
            a = float(g.loc[(p, "2019"), "sum"]) / DD["2019"]; b = float(g.loc[(p, "2026"), "sum"]) / DD["2026"]
            set_("q1495", f, f"kbd_2019_{p}", a); set_("q1495", f, f"kbd_2026_{p}", b)
            if p != "MTTUPUS1":
                CH[p] = b - a
    set_("q1495", f, "products_held", len(CH)); set_("q1495", f, "largest_rise", fmax(CH)); set_("q1495", f, "largest_fall", fmin(CH))
    set_("q1495", f, "count_rose", len([p for p in CH if CH[p] > 0]))
    for (p, y) in g3.index:
        if g3.loc[(p, y), "size"] == 7:
            set_("q1495", f, f"janjul_kbd_{y}_{p}", float(g3.loc[(p, y), "sum"]) / sum(calendar.monthrange(int(y), m)[1] for m in range(1, 8)))
    set_("q1495", f, "ethane_last_year", int(YL))
    set_("q1495", f, "ethane_share_of_hgl_last_year", 100 * float(g2.loc[("METUPUS1", YL), "sum"]) / float(g2.loc[("MNGUPUS1", YL), "sum"]))
    r_, fl = fmax(CH), fmin(CH)
    A["q1495"]["sentence"] = (f"From January to July 2026 America used {f[f'kbd_2026_{r_}'] / 1000:.2f} million barrels a day of {PN[r_].lower()}, "
                              f"{CH[r_]:,.0f} thousand more than in the same months of 2019, the largest rise of the {len(CH)} products; {PN[fl].lower()} fell the most, "
                              f"{-CH[fl]:,.0f} thousand barrels a day to {f[f'kbd_2026_{fl}'] / 1000:.2f} million; all products together were "
                              f"{f['kbd_2026_MTTUPUS1'] / 1000:.2f} million barrels a day against {f['kbd_2019_MTTUPUS1'] / 1000:.2f} million.")

    T = "caiso_fuel_supply_history"
    d = ser(T, lambda x: x.variable.isin(["solar_mw", "natural_gas_mw"]))
    d["pm"] = pd.to_datetime(d.ts_utc, utc=True).dt.tz_convert("America/Los_Angeles").dt.strftime("%Y-%m")
    g = d.pivot_table(index="pm", columns="variable", values="v", aggfunc="sum").dropna()
    hit = [m for m in g.index if g.loc[m, "solar_mw"] > g.loc[m, "natural_gas_mw"]]
    rows = []
    for m in g.index:
        rows += [row(T, "caiso:ISO", k, f"{m}-01T00:00:00Z", float(g.loc[m, k]), f"California: {k[:-3]}, {m} Pacific, hours held (MWh)", f"{k[:-3]} {m}") for k in ("solar_mw", "natural_gas_mw")]
    f = answer("q1496", QT["q1496"], "", [], rows, [T],
               "CAISO's Today's Outlook, supply by fuel source, each hour's mean MW (so an hour's MWh), summed over each Pacific month's hours held, June 2018 to "
               "May 2025 (the ERW's history; caiso_fuel_supply holds June 2025 on). Solar is utility-scale solar on CAISO's grid; rooftop panels are not in it. "
               "48 days are not held, each named in the table's header.")
    set_("q1496", f, "months", len(g)); set_("q1496", f, "count", len(hit)); set_("q1496", f, "list", " ".join(hit))
    for m in hit:
        set_("q1496", f, f"solar_over_gas_{m}", float(g.loc[m, "solar_mw"] / g.loc[m, "natural_gas_mw"]))
    A["q1496"]["sentence"] = (f"Solar supplied more of California's grid than natural gas in {len(hit)} of the {len(g)} months from June 2018 to May 2025: "
                              f"{lst_(f'{MONTH[int(m[5:]) - 1]} {m[:4]}' for m in hit)}; in May 2024 solar gave {f['solar_over_gas_2024-05']:.1f} times what gas did.")

    T = "lbnl_interconnection_queue"
    d = read(T, usecols=["q_year", "q_status", "capacity_mw"]); d = S(d, ["q_year", "q_status"]); d["mw"] = num(d.capacity_mw).fillna(0.0); d["y"] = d.q_year.str[:4]
    rows = []
    f = answer("q1497", QT["q1497"], "", [], [], [T],
               "Berkeley Lab's Queued Up file, interconnection requests through the end of 2025 in the seven ISOs and the non-ISO West and Southeast: each request "
               "by the year it entered a queue, and its status at the end of 2025 (operational, withdrawn, active, suspended). A request is one project's ask "
               "to connect; a project may file more than one, and capacity is the MW asked for.")
    for y in ("2010", "2015", "2018"):
        g = d[d.y == y]; o_ = g[g.q_status == "operational"]
        set_("q1497", f, f"requests_{y}", len(g)); set_("q1497", f, f"operational_{y}", len(o_)); set_("q1497", f, f"share_count_{y}", 100 * len(o_) / len(g))
        set_("q1497", f, f"share_mw_{y}", float(100 * o_.mw.sum() / g.mw.sum())); set_("q1497", f, f"gw_{y}", float(g.mw.sum() / 1000))
        for st, gg in g.groupby("q_status"):
            rows.append(row(T, f"lbnl:entered_{y}", f"requests_{st}", f"{y}-01-01T00:00:00Z", len(gg), f"Requests entered in {y}, {st} at the end of 2025 (count)", f"{y} {st}"))
            rows.append(row(T, f"lbnl:entered_{y}", f"mw_{st}", f"{y}-01-01T00:00:00Z", float(gg.mw.sum()), f"Requests entered in {y}, {st} at the end of 2025 (MW)", f"{y} {st} MW"))
    rows.sort(key=lambda r: r["label"]); A["q1497"]["figures"].update({}); CSVROWS["q1497"] = rows
    A["q1497"]["sentence"] = (f"Of the {f['requests_2015']:,} requests that entered America's interconnection queues in 2015, {f['share_count_2015']:.1f}% had begun "
                              f"operating by the end of 2025 ({f['share_mw_2015']:.1f}% of the MW asked for), against {f['share_count_2010']:.1f}% of those of 2010 and "
                              f"{f['share_count_2018']:.1f}% of those of 2018 ({f['share_mw_2018']:.1f}% of the MW).")

    T = "ercot_storage_rt_monthly"
    d = ser(T, lambda x: x.variable.isin(["revenue_market_hub_usd", "revenue_market_hub_usd_per_mw", "mw", "resources"]))
    d["c"] = d.entity.str.split(":").str[1]; d["m"] = d.ts_utc.str[:7]
    W = d.pivot_table(index=["c", "m"], columns="variable", values="v", aggfunc="first")
    CL = {"esr_class_under_2h": "under 2 hours", "esr_class_2_to_4h": "2 to 4 hours", "esr_class_4h_and_over": "4 hours and over", "esr_fleet": "the fleet"}
    rows = []
    for c in CL:
        for m in W.loc[c].index:
            rows += [row(T, f"ercot:{c}", k, f"{m}-01T00:00:00Z", float(W.loc[(c, m), k]), f"ERCOT storage, {CL[c]}: {k}, {m}", f"{c} {m} {k}") for k in ("revenue_market_hub_usd", "mw")]
    f = answer("q1498", QT["q1498"], "", [], rows, [T],
               "The ERW's derived table of ERCOT's 60-day disclosures: each duration class's energy and ancillary-service revenue in ERCOT's markets, with "
               "real-time energy valued at the hub average's price, not each battery's own node (ERCOT's node prices of those days are not public), February to "
               "27 August 2026. It leaves out contracts outside the market and most charges of the settlement statement: it is not what any battery earned. A "
               "battery's class is a floor on its hours, from what it was seen to hold. Per MW is the revenue over the mean of the months' MW.")
    for c in CL:
        w = W.loc[c]
        set_("q1498", f, f"months_{c}", len(w)); set_("q1498", f, f"usd_per_mw_{c}", float(w.revenue_market_hub_usd.sum() / w.mw.mean()))
        set_("q1498", f, f"sum_monthly_per_mw_{c}", float(w.revenue_market_hub_usd_per_mw.sum())); set_("q1498", f, f"mean_mw_{c}", float(w.mw.mean()))
        set_("q1498", f, f"resources_aug_{c}", float(w.resources.iloc[-1]))
    pm = {c: f[f"usd_per_mw_{c}"] for c in CL if c != "esr_fleet"}
    A["q1498"]["sentence"] = (f"From February to August 2026 ERCOT's batteries of 2 to 4 hours took in ${f['usd_per_mw_esr_class_2_to_4h']:,.0f} per MW in its markets "
                              f"(real time valued at the hub average's price), against ${f['usd_per_mw_esr_class_under_2h']:,.0f} for those under 2 hours and "
                              f"${f['usd_per_mw_esr_class_4h_and_over']:,.0f} for the few of 4 hours and over ({f['resources_aug_esr_class_4h_and_over']:.0f} resources); "
                              f"the fleet took in ${f['usd_per_mw_esr_fleet']:,.0f} per MW.")

    T = "eia860_boilers"
    d = read(T, usecols=["status", "x_primary_fuel_1", "x_state", "x_inservice_year"]); d = S(d, ["status", "x_primary_fuel_1", "x_state"]); d["iy"] = num(d.x_inservice_year)
    c_ = d[(d.status == "operating") & d.x_primary_fuel_1.isin(["ANT", "BIT", "LIG", "SUB", "RC", "WC"])]
    old = c_[c_.iy < 1970]
    rows = [row(T, f"eia860_boilers:{st}", "coal_boilers_operating", "2025-01-01T00:00:00Z", len(g), f"{NAMES.get(st, st)}: operating coal boilers, EIA-860 2025 (count)", f"{st} all")
            for st, g in c_.groupby("x_state")] + \
           [row(T, f"eia860_boilers:{st}", "coal_boilers_before_1970", "2025-01-01T00:00:00Z", len(g), f"{NAMES.get(st, st)}: operating coal boilers in service before 1970 (count)", f"{st} old")
            for st, g in old.groupby("x_state")]
    f = answer("q1499", QT["q1499"], "", [], rows, [T],
               "EIA-860's boiler file of data year 2025: boilers with status operating whose first primary fuel is a coal (anthracite, bituminous, lignite, "
               "subbituminous, refined or waste coal), by the year each went into service. A plant has one or more boilers, of very different sizes; the file "
               "gives no MW for a boiler, so this is a count of boilers, not of capacity.")
    BS = old.groupby("x_state").size(); AS_ = c_.groupby("x_state").size()
    BSd = {k: int(v) for k, v in BS.items()}; ASd = {k: int(v) for k, v in AS_.items()}
    set_("q1499", f, "count", len(c_)); set_("q1499", f, "before_1970", len(old)); set_("q1499", f, "with_year", int(c_.iy.notna().sum()))
    set_("q1499", f, "state_most_before_1970", fmax(BSd)); set_("q1499", f, "state_most_before_1970_n", BSd[fmax(BSd)])
    set_("q1499", f, "state_most", fmax(ASd)); set_("q1499", f, "state_most_n", ASd[fmax(ASd)]); set_("q1499", f, "median_year", float(c_.iy.median()))
    A["q1499"]["sentence"] = (f"Of the {len(c_)} coal-burning boilers operating in EIA-860's list for 2025, {len(old)} went into service before 1970 and half of all {len(c_)} by "
                              f"{f['median_year']:.0f}; {NAMES[f['state_most_before_1970']]} has the most of the old ones ({f['state_most_before_1970_n']}), "
                              f"and {NAMES[f['state_most']]} the most coal boilers of any age ({f['state_most_n']}).")

    T = "eia861_utility_sales"
    d = ser(T, lambda x: (x.variable == "residential_customers") & x.ts_utc.str[:4].isin(["2015", "2025"]), extra=["x_part", "x_state", "x_utility_number", "node"])
    d = d[d.x_part.isin(["A", "C", "D"]) & d.x_state.isin(ST51)]; d["y"] = d.ts_utc.str[:4]
    g = d.groupby(["x_state", "y", "x_utility_number"]).v.sum().reset_index()
    rows = []
    f = answer("q1500", QT["q1500"], "", [], [], [T],
               "EIA-861: residential customers of the utility that delivers to the home (parts A and D, bundled service, and C, delivery only; part B's "
               "energy-only suppliers are left out, as their customers are counted by the delivering utility too), each state; a state counts where one "
               "utility holds half or more of the state's sum. A customer is a meter, not a household; observed rows only.")
    for y in ("2015", "2025"):
        hit = []; held = 0
        for st in ST51:
            gg = g[(g.x_state == st) & (g.y == y)]
            if len(gg) and gg.v.sum() > 0:
                held += 1; sh = float(gg.v.max() / gg.v.sum())
                rows.append(row(T, f"eia861:{st}", "largest_utility_share_of_homes", f"{y}-01-01T00:00:00Z", 100 * sh, f"{NAMES[st]}: the largest utility's share of homes, {y} (%)", f"{st} {y}"))
                if sh >= 0.5:
                    hit.append(st)
        set_("q1500", f, f"held_{y}", held); set_("q1500", f, f"count_{y}", len(hit)); set_("q1500", f, f"list_{y}", " ".join(hit))
    CSVROWS["q1500"] = rows
    A["q1500"]["sentence"] = (f"In {f['count_2025']} of the 50 states and the District of Columbia a single utility served half or more of the homes in 2025, against "
                              f"{f['count_2015']} in 2015.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_by.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBY.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
