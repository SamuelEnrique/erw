"""Chain 920, Part BX, route 1: answer the twenty questions of questions_bx.md (q1461 to q1480) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1461.csv to q1480.csv,
their .py and .do files, and answersBX.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bx.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1461, 1481)]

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
    for l_ in open("C:/Users/Shared/Documents/erw-w3/docs/state/c920/questions_bx.md", encoding="utf-8"):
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


    import collections

    def lst_(xs):
        xs = list(xs)
        return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else (xs[0] if xs else "none")

    def fmax(dct):
        return sorted(dct, key=lambda k: (-dct[k], k))[0]

    def fmin(dct):
        return sorted(dct, key=lambda k: (dct[k], k))[0]

    def decd(ts, last):
        """the day of a ts_utc on 1 December to `last` December, else ''."""
        return ts[:10] if ts[5:7] == "12" and "01" <= ts[8:10] <= f"{last:02d}" else ""

    def ser(T, keep, extra=()):
        d = read(T, usecols=SER + list(extra)); d = S(d, ["entity", "variable", "ts_utc"] + list(extra)); d["v"] = num(d.value)
        return d[keep(d) & d.v.notna()].copy()

    def missing_(have, y, last):
        return ";".join(f"{y}-12-{n:02d}" for n in range(1, last + 1) if f"{y}-12-{n:02d}" not in have) or "none"

    def ordn(n):
        return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"

    def pdate(day):
        return f"{int(day[8:10])} {MONTH[int(day[5:7]) - 1]} {day[:4]}"

    # ================= BX1. December so far
    T = "ercot_hub_prices_daily"
    d = ser(T, lambda x: (x.entity == "ercot:HB_HUBAVG") & (x.variable == "da_mean")); d["day"] = [decd(t, 15) for t in d.ts_utc]; d = d[d.day != ""]
    rows = [row(T, "ercot:HB_HUBAVG", "da_mean", t, v, f"ERCOT hub average: day-ahead mean price, {t[:10]} (USD/MWh)", t[:10]) for t, v in zip(d.ts_utc, d.v)]
    f = answer("q1461", QT["q1461"], "", [], rows, [T],
               "ERCOT's hub average (HB_HUBAVG), the day's mean day-ahead price as the ERW's derived table gives it, USD per MWh. Each year's figure is the plain mean of 1 to 15 December, Central days; every year 2015 to 2026 holds all 15 days. Prices are "
               "in the dollars of each year.")
    DA = {}
    for y, g in d.groupby(d.day.str[:4]):
        set_("q1461", f, f"days_{y}", len(g)); set_("q1461", f, f"da_mean_{y}", float(g.v.mean()))
        if len(g) == 15:
            DA[y] = float(g.v.mean())
    od = sorted(DA, key=lambda k: (-DA[k], k))
    set_("q1461", f, "rank_2026_high", od.index("2026") + 1); set_("q1461", f, "highest_year", od[0]); set_("q1461", f, "lowest_year", fmin(DA))
    A["q1461"]["sentence"] = (f"Day-ahead power at ERCOT's hub average cost ${f['da_mean_2026']:.2f} a MWh on average from 1 to 15 December 2026, against "
                              f"${f['da_mean_2025']:.2f} on the same days of 2025, the dearest of the {len(DA)} years from 2015, and ${f['da_mean_2015']:.2f} in "
                              f"2015, the cheapest; 2026 ranked {ordn(f['rank_2026_high'])} of {len(DA)}.")

    T = "caiso_fuel_supply"
    CS = ["batteries_mw", "biogas_mw", "biomass_mw", "coal_mw", "geothermal_mw", "imports_mw", "large_hydro_mw", "natural_gas_mw", "nuclear_mw", "other_mw",
          "small_hydro_mw", "solar_mw", "wind_mw"]
    d = ser(T, lambda x: x.ts_utc != ""); d["t"] = d.ts_utc.str[:16]
    CW = d.pivot_table(index="t", columns="variable", values="v", aggfunc="first")
    CF = CW[CW[CS].notna().all(axis=1)].copy()
    CF["tot"] = CF[CS].sum(axis=1)
    CF["pt"] = pd.to_datetime(CF.index + ":00Z", utc=True).tz_convert("America/Los_Angeles")
    CF["pm"] = CF.pt.dt.strftime("%Y-%m")
    rows = []
    for m_, g in CF[(CF.index >= "2025-06-01T07:00") & (CF.index < "2026-12-16T08:00")].groupby("pm"):
        rows += [row(T, "caiso:ISO", "imports_mw", f"{m_}-01T00:00:00Z", float(g.imports_mw.sum()), f"California: imports, {m_} Pacific (MWh, hours with all 13 sources)",
                     f"imports {m_}"),
                 row(T, "caiso:ISO", "supply_13_sources", f"{m_}-01T00:00:00Z", float(g.tot.sum()), f"California: the 13 sources summed, {m_} Pacific (MWh)",
                     f"supply {m_}")]
    f = answer("q1462", QT["q1462"], "", [], rows, [T],
               "CAISO's Today's Outlook, supply by fuel source: each hour's mean of its 5-minute MW, so an hour's MW is its MWh. Supply is CAISO's 13 sources summed, "
               "imports among them, batteries positive when discharging as the table gives them; an hour counts when all 13 are held. 1 December 00:00 to 16 "
               "December 00:00 Pacific; both years hold all 360 hours. Imports are CAISO's own column.")
    for y in ("2025", "2026"):
        g = CF[(CF.index >= f"{y}-12-01T08:00") & (CF.index < f"{y}-12-16T08:00")]
        set_("q1462", f, f"hours_{y}", len(g)); set_("q1462", f, f"imports_mwh_{y}", float(g.imports_mw.sum())); set_("q1462", f, f"supply_mwh_{y}", float(g.tot.sum()))
        set_("q1462", f, f"imports_share_{y}", float(100 * g.imports_mw.sum() / g.tot.sum()))
        set_("q1462", f, f"gas_share_{y}", float(100 * g.natural_gas_mw.sum() / g.tot.sum())); set_("q1462", f, f"solar_share_{y}", float(100 * g.solar_mw.sum() / g.tot.sum()))
    for m_, g in CF[(CF.index >= "2025-06-01T07:00") & (CF.index < "2026-12-16T08:00")].groupby("pm"):
        set_("q1462", f, f"imports_share_month_{m_}", float(100 * g.imports_mw.sum() / g.tot.sum())); set_("q1462", f, f"caiso_imports_mwh_day_{m_}", float(24 * g.imports_mw.sum() / len(g)))
    T2 = "eia930_daily_total_interchange"
    e_ = ser(T2, lambda x: (x.entity == "eia930:CISO") & (x.variable == "total_interchange_mwh") & (x.ts_utc.str[:7] >= "2025-06") & (x.ts_utc.str[:7] <= "2026-12"))
    for m_, g in e_.groupby(e_.ts_utc.str[:7]):
        set_("q1462", f, f"eia_net_imports_mwh_day_{m_}", float(-g.v.mean())); set_("q1462", f, f"eia_days_{m_}", len(g))
        rows.append(row(T2, "eia930:CISO", "total_interchange_mwh", f"{m_}-01T00:00:00Z", float(-g.v.mean()), f"CAISO (EIA-930): net imports, mean a day, {m_} (MWh)", f"eia {m_}"))
    A["q1462"]["tables"].append(T2)
    rr_ = {m_: 100 * f[f"caiso_imports_mwh_day_{m_}"] / f[f"eia_net_imports_mwh_day_{m_}"] for m_ in ("2025-11", "2025-12", "2026-11", "2026-12")}
    A["q1462"]["careful"] += (f" Set beside EIA-930's net imports for CAISO (eia930_daily_total_interchange, negated, the mean a day of the days held), CAISO's "
                              f"column was {rr_['2025-11']:.0f}% and {rr_['2025-12']:.0f}% of EIA-930's in November and December 2025, and {rr_['2026-11']:.0f}% "
                              f"and {rr_['2026-12']:.0f}% in November and December 2026 (EIA-930's December 2026 to the 14th). Most of the fall in December's "
                              f"share is CAISO's column moving against EIA-930's, not a fall of that size in the net imports EIA-930 counts; the tables do not "
                              f"say why the two moved apart.")
    A["q1462"]["sentence"] = (f"Imports made {f['imports_share_2026']:.1f}% of California's grid supply from 1 to 15 December 2026, against "
                              f"{f['imports_share_2025']:.1f}% on the same days of 2025 ({f['imports_mwh_2026'] / 1e6:.2f} TWh against "
                              f"{f['imports_mwh_2025'] / 1e6:.2f} TWh), while natural gas made {f['gas_share_2026']:.1f}% against {f['gas_share_2025']:.1f}% "
                              f"and solar {f['solar_share_2026']:.1f}% against {f['solar_share_2025']:.1f}%; imports' share was "
                              f"{f['imports_share_month_2025-11']:.1f}% in November 2025 and {f['imports_share_month_2026-11']:.1f}% in November 2026.")

    T = "spp_curtailment_daily"
    d = ser(T, lambda x: x.variable == "curtailed_wind_mwh"); d["day"] = [decd(t, 14) for t in d.ts_utc]; d = d[d.day != ""]
    rows = [row(T, e, "curtailed_wind_mwh", t, v, f"{e}: wind curtailed, {t[:10]} Central (MWh)", t[:10]) for e, t, v in zip(d.entity, d.ts_utc, d.v)]
    f = answer("q1463", QT["q1463"], "", [], rows, [T],
               "SPP's wind and solar curtailment reports, wind curtailed (the table's curtailed_wind_mwh), MWh, by Central day, in SPP's own "
               "balancing area (spp:SPP); its western area (SWPW) is given apart and is small. 1 to 14 December; every year from 2014 holds all 14 days.")
    WC = {}
    for (e, y), g in d.groupby([d.entity, d.day.str[:4]]):
        if e == "spp:SPP":
            set_("q1463", f, f"days_{y}", len(g)); set_("q1463", f, f"wind_mwh_{y}", float(g.v.sum()))
            if len(g) == 14:
                WC[y] = float(g.v.sum())
        else:
            set_("q1463", f, f"swpw_wind_mwh_{y}", float(g.v.sum()))
    od = sorted(WC, key=lambda k: (-WC[k], k))
    set_("q1463", f, "rank_2026_high", od.index("2026") + 1); set_("q1463", f, "highest_year", od[0])
    T2 = "eia930_ba_wind_solar_hourly"
    w_ = ser(T2, lambda x: (x.entity == "eia930:SWPP") & (x.variable == "net_generation_wind_mw") & x.ts_utc.str[5:7].isin(["11", "12"]))
    w_["lt"] = pd.to_datetime(w_.ts_utc, utc=True).dt.tz_convert("America/Chicago")
    w_ = w_[(w_["lt"].dt.month == 12) & (w_["lt"].dt.day <= 14)]
    SH = {}
    for y, g in w_.groupby(w_["lt"].dt.year.astype(str)):
        set_("q1463", f, f"wind_made_mwh_{y}", float(g.v.sum())); set_("q1463", f, f"wind_hours_{y}", len(g))
        rows.append(row(T2, "eia930:SWPP", "net_generation_wind_mw", f"{y}-12-01T06:00:00Z", float(g.v.sum()), f"SPP (EIA-930): wind made, 1 to 14 December {y}, Central (MWh)", f"made {y}"))
        if y in WC:
            SH[y] = 100 * WC[y] / (WC[y] + float(g.v.sum())); set_("q1463", f, f"share_pct_{y}", SH[y])
    os_ = sorted(SH, key=lambda k: (-SH[k], k))
    set_("q1463", f, "share_rank_2026_high", os_.index("2026") + 1); set_("q1463", f, "share_highest_year", os_[0])
    A["q1463"]["tables"].append(T2)
    A["q1463"]["careful"] += (" Set beside the wind SPP made (EIA-930's hourly wind output for SWPP, Central days, from 2018), the share curtailed is the curtailed "
                              "MWh over the curtailed and the made summed: the ERW's sum of two publishers' figures, not a figure either gives.")
    A["q1463"]["sentence"] = (f"SPP's grid curtailed {f['wind_mwh_2026'] / 1000:,.0f} GWh of wind power from 1 to 14 December 2026, the most of any year from 2014 "
                              f"and more than twice the {f['wind_mwh_2025'] / 1000:,.0f} GWh of the same days of 2025; the most before was "
                              f"{f['wind_mwh_2022'] / 1000:,.0f} GWh in 2022, and {f['wind_mwh_2014'] / 1000:,.1f} GWh in 2014.")

    T = "storage_daily_cycle"
    d = ser(T, lambda x: x.entity.isin(["eia930:ERCO", "eia930:US48"]) & x.variable.isin(["mwh_discharged", "peak_discharge_hour"]))
    d["day"] = [decd(t, 15) for t in d.ts_utc]; d = d[d.day != ""]
    e1 = d[(d.entity == "eia930:ERCO") & (d.variable == "mwh_discharged") & (d.day <= d.day.str[:8] + "14")]
    rows = [row(T, "eia930:ERCO", "mwh_discharged", t, v, f"ERCOT's batteries: energy discharged, {t[:10]} Central (MWh)", t[:10]) for t, v in zip(e1.ts_utc, e1.v)]
    f = answer("q1464", QT["q1464"], "", [], rows, [T],
               "The ERW's battery daily cycle from EIA-930's hourly battery output for ERCOT: energy discharged each Central day, MWh. The table keeps only complete "
               "days that ended at least 48 hours before its run, and holds 11 of the 14 days in 2025 and in 2026 (the missing days are named), so the days are "
               "compared by their mean.")
    for y, g in e1.groupby(e1.day.str[:4]):
        set_("q1464", f, f"missing_{y}", missing_(set(g.day), y, 14))
        set_("q1464", f, f"days_{y}", len(g)); set_("q1464", f, f"discharged_mwh_{y}", float(g.v.sum())); set_("q1464", f, f"mean_mwh_day_{y}", float(g.v.mean()))
    e2 = d[(d.entity == "eia930:ERCO") & (d.variable == "peak_discharge_hour") & (d.day <= d.day.str[:8] + "14")]
    for y, g in e2.groupby(e2.day.str[:4]):
        set_("q1464", f, f"modal_peak_hour_{y}", float(collections.Counter(list(g.v)).most_common(1)[0][0]))
    A["q1464"]["sentence"] = (f"ERCOT's batteries discharged {f['mean_mwh_day_2026'] / 1000:.1f} GWh a day on average from 1 to 14 December 2026 (the "
                              f"{f['days_2026']} days held), against {f['mean_mwh_day_2025'] / 1000:.1f} GWh on the same days of 2025 and "
                              f"{f['mean_mwh_day_2024'] / 1000:.1f} GWh in 2024, {f['mean_mwh_day_2026'] / f['mean_mwh_day_2024']:.1f} times as much in two years.")

    T = "generation_outages_hourly"
    d = ser(T, lambda x: x.entity.isin(["spp:Total", "caiso:ISO"]) & (x.variable == "outage_mw_total")); d["day"] = [decd(t, 15) for t in d.ts_utc]; d = d[d.day != ""]
    rows = []
    for (e, dd), g in d.groupby([d.entity, d.day]):
        rows.append(row(T, e, "outage_mw_total", f"{dd}T00:00:00Z", float(g.v.mean()), f"{e}: generation out of service, mean of the hours of {dd} UTC (MW)", f"{e} {dd}"))
    f = answer("q1465", QT["q1465"], "", [], rows, [T],
               "Generation out of service each hour, MW, as SPP (its Total line) and CAISO (curtailed and non-operational generators, planned and forced, the "
               "ERW's hourly weighting of CAISO's report) publish it; the mean over the hours held of 1 to 15 December, UTC days. SPP's hours are held from "
               "2026 only for these days; CAISO's from 2021. The two grids count outages differently, so each is set against its own past, not the other.")
    for (e, y), g in d.groupby([d.entity, d.day.str[:4]]):
        k = "spp" if e == "spp:Total" else "caiso"
        set_("q1465", f, f"{k}_hours_{y}", len(g)); set_("q1465", f, f"{k}_mean_mw_{y}", float(g.v.mean()))
    A["q1465"]["sentence"] = (f"CAISO counted {f['caiso_mean_mw_2026'] / 1000:.1f} GW of generation out of service on average from 1 to 15 December 2026, against "
                              f"{f['caiso_mean_mw_2025'] / 1000:.1f} GW in 2025 and {f['caiso_mean_mw_2022'] / 1000:.1f} GW in 2022, the lowest of the six "
                              f"Decembers held; SPP counted {f['spp_mean_mw_2026'] / 1000:.1f} GW, its first December in the table.")

    T = "weather_obs_hourly"
    STN = {"KBOS": "Boston", "KDFW": "Dallas-Fort Worth", "KIND": "Indianapolis", "KLAX": "Los Angeles", "KLGA": "New York (LaGuardia)", "KOKC": "Oklahoma City",
           "KPHL": "Philadelphia"}
    STZ = {"KBOS": "America/New_York", "KDFW": "America/Chicago", "KIND": "America/Indiana/Indianapolis", "KLAX": "America/Los_Angeles", "KLGA": "America/New_York",
           "KOKC": "America/Chicago", "KPHL": "America/New_York"}
    d = ser(T, lambda x: x.variable == "temperature_f"); d["day"] = [decd(t, 15) for t in d.ts_utc]; d = d[(d.day != "") & (d.day.str[:4] == "2026")]
    d["s"] = d.entity.str.split(":").str[1]
    rows = [row(T, e, "temperature_f", t, v, f"{STN[e.split(':')[1]]}: temperature, hour from {t[:13]} UTC (F)", f"{e.split(':')[1]} {t[:13]}")
            for e, t, v in zip(d.entity, d.ts_utc, d.v) if v < 32]
    f = answer("q1466", QT["q1466"], "", [], rows, [T],
               "The National Weather Service's observations at the seven airports the ERW reads, one per grid: the mean of each hour's observations, degrees "
               "Fahrenheit; 1 to 15 December 2026, UTC days; each airport holds 354 to 359 of the 360 hours. An hour counts as below freezing when its mean is "
               "below 32 F. The rows of this file are the hours below freezing.")
    MN = {}
    for s_, g in d.groupby("s"):
        g = g.sort_values(["v", "ts_utc"])
        set_("q1466", f, f"min_f_{s_}", float(g.v.iloc[0])); set_("q1466", f, f"min_at_{s_}", g.ts_utc.iloc[0])
        set_("q1466", f, f"hours_{s_}", len(g)); set_("q1466", f, f"below32_{s_}", int((g.v < 32).sum()))
        MN[s_] = (float(g.v.iloc[0]), g.ts_utc.iloc[0])
    cs_ = sorted(MN, key=lambda k: (MN[k], k))[0]
    set_("q1466", f, "coldest_station", cs_); set_("q1466", f, "coldest_f", MN[cs_][0])
    lt_ = pd.Timestamp(MN[cs_][1]).tz_convert(STZ[cs_])
    A["q1466"]["sentence"] = (f"Of the seven airports, {STN[cs_]} had the coldest hour from 1 to 15 December 2026, {f['coldest_f']:.1f} F at "
                              f"{lt_.strftime('%H:00')} local time on {lt_.day} December; Indianapolis spent {f['below32_KIND']} hours below freezing, Oklahoma City "
                              f"{f['below32_KOKC']} and Boston {f['below32_KBOS']}, and Dallas-Fort Worth, Los Angeles, New York and Philadelphia none (their "
                              f"coldest hours {f['min_f_KDFW']:.1f} F, {f['min_f_KLAX']:.1f} F, {f['min_f_KLGA']:.1f} F and {f['min_f_KPHL']:.1f} F).")

    T = "storage_capacity"
    d = read(T, usecols=["entity_id", "capacity_mw", "status", "operating_year", "balancing_authority", "state"])
    d = S(d, ["entity_id", "status", "balancing_authority", "state"]); d["mw"] = num(d.capacity_mw); d["oy"] = num(d.operating_year)
    d = d[(d.status == "operating") & d.mw.notna()]
    c_ = d[d.balancing_authority == "CISO"]
    rows = [row(T, e, "capacity_mw", f"{int(o)}-01-01T00:00:00Z" if o == o else "", m, f"CAISO area battery {e}: nameplate MW, operating from {int(o) if o == o else 'year not given'}", e)
            for e, m, o in zip(c_.entity_id, c_.mw, c_.oy)]
    f = answer("q1467", QT["q1467"], "", [], rows, [T],
               "The ERW's battery list from EIA-860M's newest monthly inventory (the list the table was last built from): each battery generator's nameplate MW, status and "
               "operating year. CAISO's area is the balancing authority EIA gives as CISO; California the state. The MW by the end of 2024 and 2025 are the units "
               "operating now that began operating by then, so a unit retired since is not in them.")
    set_("q1467", f, "ciso_mw_all", float(c_.mw.sum())); set_("q1467", f, "ciso_units", len(c_))
    set_("q1467", f, "ciso_mw_2024", float(c_.mw[c_.oy <= 2024].sum())); set_("q1467", f, "ciso_mw_2025", float(c_.mw[c_.oy <= 2025].sum()))
    set_("q1467", f, "ciso_mw_2026", float(c_.mw[c_.oy == 2026].sum())); set_("q1467", f, "ciso_units_2026", int((c_.oy == 2026).sum()))
    set_("q1467", f, "ciso_mw_no_year", float(c_.mw[c_.oy.isna()].sum()))
    set_("q1467", f, "ca_state_mw", float(d.mw[d.state == "CA"].sum())); set_("q1467", f, "us_mw", float(d.mw.sum()))
    set_("q1467", f, "growth_pct_2024_to_now", pc(f["ciso_mw_all"], f["ciso_mw_2024"])); set_("q1467", f, "growth_pct_2025_to_now", pc(f["ciso_mw_all"], f["ciso_mw_2025"]))
    A["q1467"]["sentence"] = (f"EIA's newest list counts {f['ciso_mw_all'] / 1000:.1f} GW of batteries operating in CAISO's area ({f['ciso_units']} units), against "
                              f"{f['ciso_mw_2024'] / 1000:.1f} GW of them operating by the end of 2024 and {f['ciso_mw_2025'] / 1000:.1f} GW by the end of 2025: "
                              f"{f['growth_pct_2024_to_now']:.0f}% more in under two years, of {f['us_mw'] / 1000:.1f} GW operating across the country.")

    T = "node_basis_daily"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_class"]); d = S(d, ["entity", "variable", "ts_utc", "x_class"]); d["v"] = num(d.value)
    d = d[(d.variable == "rtm_basis") & (d.ts_utc.str[:10] >= "2026-09-28") & (d.ts_utc.str[:10] <= "2026-12-15") & d.v.notna()]
    rows = [row(T, f"ercot:class:{c}", "rtm_basis", f"{t}T00:00:00Z", float(g.v.mean()), f"ERCOT {c} settlement points: mean real-time basis, {t} (USD/MWh)", f"{c} {t}")
            for (c, t), g in d.groupby([d.x_class, d.ts_utc.str[:10]])]
    f = answer("q1468", QT["q1468"], "", [], rows, [T],
               "The ERW's settlement point basis: each ERCOT settlement point's mean real-time price of the operating day less the hub average's, USD per MWh, "
               "grouped by the table's resource class (from the resources behind each point in ERCOT's 60-day disclosure). Real time is held from 28 September "
               "2026; each class's figure is the plain mean over its points and days. The basis is a price gap at the point, not what a resource earned.")
    B4 = {}
    for c, g in d.groupby("x_class"):
        set_("q1468", f, f"mean_basis_{c}", float(g.v.mean())); set_("q1468", f, f"points_{c}", int(g.entity.nunique())); set_("q1468", f, f"rows_{c}", len(g))
        if c in ("solar", "wind", "storage", "gas"):
            B4[c] = float(g.v.mean())
    set_("q1468", f, "lowest_of_four", fmin(B4)); set_("q1468", f, "highest_of_four", fmax(B4))
    A["q1468"]["sentence"] = (f"From 28 September to 15 December 2026, ERCOT's wind settlement points priced ${-f['mean_basis_wind']:.2f} a MWh below the hub "
                              f"average in real time on average, the lowest of the four kinds asked, against solar's ${f['mean_basis_solar']:.2f} above, gas's "
                              f"${f['mean_basis_gas']:.2f} above and storage's ${f['mean_basis_storage']:.2f} above ({f['points_wind']}, {f['points_solar']}, "
                              f"{f['points_gas']} and {f['points_storage']} points).")

    # ================= BX2. America's grid over the years
    T = "subregion_demand_growth"
    d = read(T, usecols=SER + ["node"]); d = S(d, ["entity", "variable", "ts_utc", "node"]); d["v"] = num(d.value)
    d = d[(d.variable == "avg_mw") & d.ts_utc.str[:4].isin([str(y) for y in range(2019, 2026)]) & d.v.notna()]
    SG = {(e, t[:4]): float(v) for e, t, v in zip(d.entity, d.ts_utc, d.v)}; NODE = dict(zip(d.entity, d.node))
    both = sorted({e for (e, y) in SG if (e, "2019") in SG and (e, "2025") in SG})
    rows = [row(T, e, "avg_mw", f"{y}-01-01T00:00:00Z", SG[(e, y)], f"{NODE[e]}: average demand, {y} (MW)", f"{e} {y}") for e in both for y in ("2019", "2025")]
    f = answer("q1469", QT["q1469"], "", [], rows, [T],
               "The ERW's sub-region demand growth from EIA-930's hourly sub-region demand: each sub-region's average demand over the hours EIA gives in the year, "
               "MW. A sub-region counts when its 2025 average is 10% or more above its 2019 average; sub-regions without both years are left out. The names are "
               "EIA's, as the table gives them.")
    gr = {e: pc(SG[(e, "2025")], SG[(e, "2019")]) for e in both}
    set_("q1469", f, "held", len(both)); set_("q1469", f, "count_10", len([e for e in both if gr[e] >= 10])); set_("q1469", f, "count_fell", len([e for e in both if gr[e] < 0]))
    for i, e in enumerate(sorted(gr, key=lambda k: (-gr[k], k))[:3]):
        set_("q1469", f, f"top{i + 1}", e); set_("q1469", f, f"top{i + 1}_pct", gr[e]); set_("q1469", f, f"top{i + 1}_mw_2025", SG[(e, "2025")])
        set_("q1469", f, f"top{i + 1}_mw_2019", SG[(e, "2019")])
        for y in ("2020", "2021", "2022", "2023", "2024"):
            set_("q1469", f, f"top{i + 1}_mw_{y}", SG[(e, y)])
            rows.append(row(T, e, "avg_mw", f"{y}-01-01T00:00:00Z", SG[(e, y)], f"{NODE[e]}: average demand, {y} (MW)", f"{e} {y}"))
    for i, e in enumerate(sorted(gr, key=lambda k: (-gr[k], k))[:10]):
        set_("q1469", f, f"rank{i + 1}", e); set_("q1469", f, f"rank{i + 1}_pct", gr[e])
    A["q1469"]["sentence"] = (f"Average demand grew 10% or more from 2019 to 2025 in {f['count_10']} of the {f['held']} EIA sub-regions held, and fell in "
                              f"{f['count_fell']}; the most was {f['top1_pct']:.0f}% in the {NODE[f['top1']].split(' (')[0]}, then {f['top2_pct']:.0f}% in the "
                              f"{NODE[f['top2']].split(' (')[0]} and {f['top3_pct']:.0f}% in the {NODE[f['top3']].split(' (')[0]} "
                              f"({f['top3_mw_2025'] / 1000:.1f} GW on average in 2025).")

    T = "iso_queue_snapshot_summary"
    d = ser(T, lambda x: (x.variable == "withdrawn_mw") & (x.entity.str.count(":") == 1))
    QW = {(e.split(":")[1], t[:4]): float(v) for e, t, v in zip(d.entity, d.ts_utc, d.v)}
    rows = [row(T, f"iso_queue:{g_}", "withdrawn_mw", f"{y}-01-01T00:00:00Z", v, f"{g_.upper()} queue: MW withdrawn, {y}", f"{g_} {y}") for (g_, y), v in sorted(QW.items())]
    f = answer("q1470", QT["q1470"], "", [], rows, [T],
               "The ERW's summary of CAISO's and SPP's interconnection queues from their own snapshots of October 2026: MW of requests withdrawn, by the year of "
               "withdrawal the queues give. ERCOT's queue holds no withdrawals in the summary, so ERCOT is not counted "
               "and the question is answered for CAISO and SPP only. Full years run to 2025; 2026 runs to the snapshots. One snapshot a grid: a request that left "
               "the list before it is counted only by the date the queue gives.")
    set_("q1470", f, "ercot_withdrawn_rows", len([1 for (g_, y) in QW if g_ == "ercot"]))
    set_("q1470", f, "mw_2026_to_oct", sum(QW.get((g_, "2026"), 0.0) for g_ in ("caiso", "spp")))
    ys = sorted({y for (g_, y) in QW if y <= "2025"})
    TW = {y: sum(QW.get((g_, y), 0.0) for g_ in ("caiso", "spp")) for y in ys}
    set_("q1470", f, "top_year", fmax(TW)); set_("q1470", f, "top_year_mw", TW[fmax(TW)])
    set_("q1470", f, "mw_2025", TW.get("2025", 0.0)); set_("q1470", f, "mw_2024", TW.get("2024", 0.0))
    for g_ in ("caiso", "spp"):
        dg = {y: QW[(g_, y)] for y in ys if (g_, y) in QW}
        set_("q1470", f, f"top_year_{g_}", fmax(dg)); set_("q1470", f, f"top_mw_{g_}", dg[fmax(dg)]); set_("q1470", f, f"mw_2025_{g_}", dg.get("2025", 0.0))
    A["q1470"]["sentence"] = (f"More MW left CAISO's and SPP's queues in {f['top_year']} than in any year before, {f['top_year_mw'] / 1000:.1f} GW against "
                              f"{f['mw_2024'] / 1000:.1f} GW in 2024, {f['mw_2025_spp'] / 1000:.1f} GW of it from SPP's queue (CAISO's most was "
                              f"{f['top_mw_caiso'] / 1000:.1f} GW in {f['top_year_caiso']}); ERCOT's queue holds no withdrawals to count.")

    T = "interconnection_durations_summary"
    d = ser(T, lambda x: x.variable.isin(["median_months", "projects"]))
    DU = {(e.split(":")[1], k, t[:4]): float(v) for e, k, t, v in zip(d.entity, d.variable, d.ts_utc, d.v)}
    GN = {"caiso": "CAISO", "ercot": "ERCOT", "miso": "MISO", "nyiso": "NYISO", "pjm": "PJM", "southeast": "the Southeast", "spp": "SPP", "us": "the US",
          "west": "the West outside CAISO"}
    rows = [row(T, f"lbnl_durations:{g_}", k, f"{y}-01-01T00:00:00Z", v, f"{GN[g_]}: {k}, projects operating in {y}", f"{g_} {k} {y}")
            for (g_, k, y), v in sorted(DU.items()) if y in ("2015", "2025")]
    f = answer("q1471", QT["q1471"], "", [], rows, [T],
               "Berkeley Lab's Queued Up, 2026 edition (projects through 2025): the median months from interconnection request to commercial operation of the "
               "projects that began operating in the year, by grid. A grid with few projects in a year has a median that moves a lot; the projects counted are "
               "given beside each median. MISO and NYISO hold no project operating in 2025 here.")
    for (g_, k, y), v in sorted(DU.items()):
        if y in ("2015", "2025"):
            set_("q1471", f, f"{'median' if k == 'median_months' else 'projects'}_{g_}_{y}", v)
    A["q1471"]["sentence"] = (f"Projects that began operating in America in 2025 took a median {f['median_us_2025']:.0f} months from interconnection request to "
                              f"operation, against {f['median_us_2015']:.0f} months for those of 2015 ({f['projects_us_2025']:.0f} and "
                              f"{f['projects_us_2015']:.0f} projects); in CAISO {f['median_caiso_2025']:.0f} months against {f['median_caiso_2015']:.0f}, in "
                              f"PJM {f['median_pjm_2025']:.0f} against {f['median_pjm_2015']:.0f}, and in ERCOT {f['median_ercot_2025']:.0f} against "
                              f"{f['median_ercot_2015']:.0f}.")

    T = "epa_avert_co2_rates_annual"
    d = ser(T, lambda x: x.variable == "co2_rate_avoided_utility_pv")
    AV = {(e.split(":")[1], t[:4]): float(v) for e, t, v in zip(d.entity, d.ts_utc, d.v)}
    RN = {"california": "California", "carolinas": "the Carolinas", "central": "the Central region", "florida": "Florida", "mid_atlantic": "the Mid-Atlantic",
          "midwest": "the Midwest", "new_england": "New England", "new_york": "New York", "northwest": "the Northwest", "rocky_mountains": "the Rocky Mountains",
          "southeast": "the Southeast", "southwest": "the Southwest", "tennessee": "Tennessee", "texas": "Texas", "national": "the nation"}
    rows = [row(T, f"avert:{r_}", "co2_rate_avoided_utility_pv", f"{y}-01-01T00:00:00Z", v, f"{RN[r_]}: CO2 avoided per MWh of utility solar, {y} (kg)", f"{r_} {y}")
            for (r_, y), v in sorted(AV.items()) if y in ("2017", "2023")]
    f = answer("q1472", QT["q1472"], "", [], rows, [T],
               "EPA's AVERT v4.3: the CO2 a region's fossil plants avoid per MWh of utility-scale solar added, kg per MWh, from each year's hourly plant data. It is "
               "the plants solar's hours push down, not the average plant. The national figure is AVERT's own; the 14 regions are AVERT's.")
    for y in ("2017", "2023"):
        dy = {r_: v for (r_, yy), v in AV.items() if yy == y and r_ != "national"}
        set_("q1472", f, f"top_{y}", fmax(dy)); set_("q1472", f, f"top_rate_{y}", dy[fmax(dy)])
        set_("q1472", f, f"low_{y}", fmin(dy)); set_("q1472", f, f"low_rate_{y}", dy[fmin(dy)])
        set_("q1472", f, f"national_{y}", AV[("national", y)]); set_("q1472", f, f"held_{y}", len(dy))
    set_("q1472", f, "count_fell", len([r_ for (r_, y) in AV if y == "2023" and r_ != "national" and (r_, "2017") in AV and AV[(r_, "2023")] < AV[(r_, "2017")]]))
    A["q1472"]["sentence"] = (f"A MWh of utility-scale solar avoided the most CO2 in {RN[f['top_2023']]} in 2023, {f['top_rate_2023']:.0f} kg, and the least in "
                              f"{RN[f['low_2023']]}, {f['low_rate_2023']:.0f} kg, against {RN[f['top_2017']]}'s {f['top_rate_2017']:.0f} kg and "
                              f"{RN[f['low_2017']]}'s {f['low_rate_2017']:.0f} kg in 2017; it fell in {f['count_fell']} of the {f['held_2023']} regions, and "
                              f"nationally from {f['national_2017']:.0f} kg to {f['national_2023']:.0f} kg.")

    T = "epa_avert_marginal_co2_hourly"
    d = ser(T, lambda x: x.ts_utc != "")
    rows = []
    f = None
    MH = {}
    for ent, tz, key in (("avert:texas", "America/Chicago", "tx"), ("avert:california", "America/Los_Angeles", "ca")):
        g = d[d.entity == ent].copy(); g["lt"] = pd.to_datetime(g.ts_utc, utc=True).dt.tz_convert(tz); g = g[g["lt"].dt.year == 2023]
        h = g.groupby(g["lt"].dt.hour).v.mean(); MH[key] = (h, len(g))
        rows += [row(T, ent, "co2_rate_marginal", f"2023-01-01T{int(hr):02d}:00:00Z", float(v), f"{ent}: mean marginal CO2 rate, local hour {int(hr)} of 2023 (kg/MWh)",
                     f"{key} {int(hr)}") for hr, v in h.items()]
    f = answer("q1473", QT["q1473"], "", [], rows, [T],
               "The ERW's marginal CO2 rate by AVERT's displacement on EPA's AVERT v4.3 regional data for 2023: each hour's kg of CO2 per MWh of the fossil "
               "plants that would move first; the mean of each hour of the day over the year, local time (Central for Texas, Pacific for California). The rows' "
               "times carry the local hour, not a UTC time.")
    for key, (h, n_) in MH.items():
        hd = {int(k): float(v) for k, v in h.items()}
        set_("q1473", f, f"{key}_low_hour", fmin(hd)); set_("q1473", f, f"{key}_low_rate", hd[fmin(hd)])
        set_("q1473", f, f"{key}_high_hour", fmax(hd)); set_("q1473", f, f"{key}_high_rate", hd[fmax(hd)]); set_("q1473", f, f"{key}_hours", n_)
    A["q1473"]["sentence"] = (f"In 2023 the marginal CO2 rate was lowest in Texas in the hour from {f['tx_low_hour']}:00, {f['tx_low_rate']:.0f} kg per MWh on "
                              f"average, and highest from {f['tx_high_hour']}:00 ({f['tx_high_rate']:.0f} kg); in California it was lowest from "
                              f"{f['ca_low_hour']}:00 ({f['ca_low_rate']:.0f} kg) and highest from {f['ca_high_hour']}:00 ({f['ca_high_rate']:.0f} kg), local time.")

    T = "eia_coal_distribution_quarterly"
    d = read(T, usecols=["ts_utc", "value", "x_origin", "x_destination", "x_consumer_type", "x_mode"])
    d = S(d, ["ts_utc", "x_origin", "x_destination", "x_consumer_type", "x_mode"]); d["v"] = num(d.value); d = d[(d.x_consumer_type == "Electric Power Sector") & d.v.notna()]
    US_ = "U.S. (All States)"
    agg_ = d[(d.x_origin == US_) & (d.x_destination == US_)]
    dd = d[(d.x_origin != US_) & (d.x_destination != US_)]
    MO = {k: float(v) for k, v in dd.groupby("x_mode").v.sum().items()}; OR_ = {k: float(v) for k, v in dd.groupby("x_origin").v.sum().items()}
    tot = sum(MO.values())
    rows = [row(T, f"eia_coal_flow:mode:{m_}", "shipments", "2024-01-01T00:00:00Z", v, f"Coal to the electric power sector by {m_}, 2024 (short tons)", m_) for m_, v in sorted(MO.items())] \
        + [row(T, f"eia_coal_flow:origin:{o_}", "shipments", "2024-01-01T00:00:00Z", v, f"Coal to the electric power sector from {o_}, 2024 (short tons)", o_) for o_, v in sorted(OR_.items())]
    f = answer("q1474", QT["q1474"], "", [], rows, [T],
               "EIA's Annual Coal Distribution Report: domestic coal shipments to the electric power sector in 2024, short tons, by mode and by origin, the four "
               "quarters summed; the rows with a named origin and destination (EIA's U.S. (All States) rows, which hold the same total, are left out to count "
               "nothing twice).")
    set_("q1474", f, "total_tons", tot)
    for m_, v in MO.items():
        set_("q1474", f, f"share_{m_.split()[0].lower()}", 100 * v / tot)
    oo = sorted(OR_, key=lambda k: (-OR_[k], k))
    set_("q1474", f, "top_origin", oo[0]); set_("q1474", f, "top_origin_share", 100 * OR_[oo[0]] / tot)
    set_("q1474", f, "second_origin", oo[1]); set_("q1474", f, "second_origin_share", 100 * OR_[oo[1]] / tot)
    set_("q1474", f, "agg_rows_tons", float(agg_.v.sum()))
    A["q1474"]["sentence"] = (f"Railroads carried {f['share_railroad']:.0f}% of the {tot / 1e6:.0f} million short tons of coal shipped to America's power plants in "
                              f"2024, rivers {f['share_river']:.0f}%, tramways and conveyors {f['share_tramway']:.0f}% and trucks {f['share_truck']:.0f}%; "
                              f"{oo[0]} shipped {f['top_origin_share']:.0f}% of it, and {oo[1]}, next, {f['second_origin_share']:.0f}%.")

    T = "census_cbp_construction_annual"
    d = ser(T, lambda x: (x.variable == "employment") & x.entity.str.startswith("census_cbp_2362:"))
    CB = {(e.split(":")[1], t[:4]): float(v) for e, t, v in zip(d.entity, d.ts_utc, d.v)}
    both = sorted({s_ for (s_, y) in CB if (s_, "2012") in CB and (s_, "2023") in CB})
    rows = [row(T, f"census_cbp_2362:{s_}", "employment", f"{y}-01-01T00:00:00Z", CB[(s_, y)], f"{NAMES[s_.upper()]}: nonresidential building construction employment, {y}",
                f"{s_} {y}") for s_ in both for y in ("2012", "2023")]
    f = answer("q1475", QT["q1475"], "", [], rows, [T],
               "The Census Bureau's County Business Patterns, nonresidential building construction (NAICS 2362): employment by state "
               "(and the District of Columbia). A state counts when its 2023 employment is 25% or more above its 2012 employment. The table does not say what was built.")
    gr = {s_: pc(CB[(s_, "2023")], CB[(s_, "2012")]) for s_ in both}; ab = {s_: CB[(s_, "2023")] - CB[(s_, "2012")] for s_ in both}
    set_("q1475", f, "held", len(both)); set_("q1475", f, "count_25", len([s_ for s_ in both if gr[s_] >= 25])); set_("q1475", f, "top", fmax(gr)); set_("q1475", f, "top_pct", gr[fmax(gr)])
    set_("q1475", f, "top_jobs", fmax(ab)); set_("q1475", f, "top_jobs_added", ab[fmax(ab)])
    set_("q1475", f, "us_2012", sum(CB[(s_, "2012")] for s_ in both)); set_("q1475", f, "us_2023", sum(CB[(s_, "2023")] for s_ in both))
    set_("q1475", f, "count_fell", len([s_ for s_ in both if gr[s_] < 0]))
    A["q1475"]["sentence"] = (f"Employment in nonresidential building construction grew 25% or more from 2012 to 2023 in {f['count_25']} of the {f['held']} "
                              f"(the 50 states and the District of Columbia) and fell in {f['count_fell']}; {NAMES[f['top'].upper()]}'s grew the most, {f['top_pct']:.0f}%, and "
                              f"{NAMES[f['top_jobs'].upper()]} added the most jobs, {f['top_jobs_added']:,.0f}, as the country's rose from "
                              f"{f['us_2012']:,.0f} to {f['us_2023']:,.0f}.")

    T = "lbnl_hybrid_ppa_prices"
    d = read(T, usecols=["event_id", "event_date", "x_state", "x_bess_adder_usd_mwh_pv", "x_bess_pv_ratio", "x_bess_adder_usd_mwh_stored", "x_bess_adder_usd_mw_month"])
    d = S(d, ["event_id", "event_date", "x_state"]); d["v"] = num(d.x_bess_adder_usd_mwh_pv)
    d = d[d.v.notna() & d.event_date.str[:4].str.isdigit()]
    rows = [row(T, e, "bess_adder_usd_mwh_pv", f"{t[:10]}T00:00:00Z", v, f"{e}: battery adder per MWh of solar, signed {t[:10]} (real 2024 USD/MWh)", e)
            for e, t, v in zip(d.event_id, d.event_date, d.v)]
    f = answer("q1476", QT["q1476"], "", [], rows, [T],
               "Berkeley Lab's Utility-Scale Solar, 2025 Data Update, solar-plus-battery PPAs: the battery's adder to the PPA price, levelized, in real 2024 "
               "dollars per MWh of solar output, by the date the PPA was signed; 75 of the 113 PPAs give an adder. The table gives each battery's size against its "
               "solar plant, which differs from PPA to PPA and grew; the medians of that ratio, of the adder per MWh stored and of the adder per MW of "
               "battery a month are given beside the adder per MWh of solar.")
    for k, g in d.groupby(d.event_date.str[:4] >= "2022"):
        nm_ = "from2022" if k else "before2022"
        set_("q1476", f, f"n_{nm_}", len(g)); set_("q1476", f, f"mean_{nm_}", float(g.v.mean())); set_("q1476", f, f"median_{nm_}", float(statistics.median(list(g.v))))
        for c, k2 in (("x_bess_pv_ratio", "ratio"), ("x_bess_adder_usd_mwh_stored", "stored"), ("x_bess_adder_usd_mw_month", "mw_month")):
            xs = [float(x) for x in num(g[c]) if x == x]
            set_("q1476", f, f"median_{k2}_{nm_}", float(statistics.median(xs))); set_("q1476", f, f"n_{k2}_{nm_}", len(xs))
    for yy, g in d.groupby(d.event_date.str[:4]):
        set_("q1476", f, f"n_y{yy}", len(g)); set_("q1476", f, f"median_y{yy}", float(statistics.median(list(g.v))))
        mm_ = [float(x) for x in num(g.x_bess_adder_usd_mw_month) if x == x]; ra_ = [float(x) for x in num(g.x_bess_pv_ratio) if x == x]
        set_("q1476", f, f"median_mw_month_y{yy}", float(statistics.median(mm_))); set_("q1476", f, f"median_ratio_y{yy}", float(statistics.median(ra_)))
    for e, t, v, r_ in zip(d.event_id, d.event_date, num(d.x_bess_adder_usd_mw_month), num(d.x_bess_pv_ratio)):
        if v == v:
            rows.append(row(T, e, "bess_adder_usd_mw_month", f"{t[:10]}T00:00:00Z", float(v), f"{e}: battery adder per MW of battery a month, signed {t[:10]} (real 2024 USD)", f"mw_month {e}"))
        if r_ == r_:
            rows.append(row(T, e, "bess_pv_ratio", f"{t[:10]}T00:00:00Z", float(r_), f"{e}: battery-to-solar ratio, signed {t[:10]}", f"ratio {e}"))
    A["q1476"]["sentence"] = (f"In solar-plus-battery PPAs signed from 2022 the battery added a median ${f['median_from2022']:.2f} to each MWh of solar (in 2024 "
                              f"dollars), against ${f['median_before2022']:.2f} in those signed before ({f['n_from2022']} and {f['n_before2022']} PPAs; means "
                              f"${f['mean_from2022']:.2f} and ${f['mean_before2022']:.2f}).")

    T = "caiso_fuel_supply"
    rows = []
    BG = {}
    for y in ("2025", "2026"):
        g = CW[(CW.index >= f"{y}-06-01T07:00") & (CW.index < f"{y}-12-01T08:00")]
        g = g[g.batteries_mw.notna() & g.natural_gas_mw.notna()]
        hit = g[g.batteries_mw > g.natural_gas_mw]
        BG[y] = (len(g), len(hit), float(g.batteries_mw.max()), hit)
        for m_, gm in g.groupby(g.index.str[:7]):
            rows.append(row(T, "caiso:ISO", "hours_batteries_above_gas", f"{m_}-01T00:00:00Z", float((gm.batteries_mw > gm.natural_gas_mw).sum()),
                            f"California: hours with batteries above natural gas, UTC month {m_}", f"hours {m_}"))
    f = answer("q1477", QT["q1477"], "", [], rows, [T],
               "CAISO's Today's Outlook, supply by fuel source: an hour counts when the batteries' mean MW (positive when discharging) is above natural gas's. "
               "1 June 00:00 to 1 December 00:00 Pacific, the hours holding both; months are UTC months. Batteries above gas means for that hour, not over the day.")
    for y, (n_, h_, mx, hit) in BG.items():
        set_("q1477", f, f"hours_{y}", n_); set_("q1477", f, f"batt_above_gas_{y}", h_); set_("q1477", f, f"max_batt_mw_{y}", mx)
        mo = collections.Counter(hit.index.str[:7])
        set_("q1477", f, f"top_month_{y}", sorted(mo, key=lambda k: (-mo[k], k))[0] if mo else "none")
    A["q1477"]["sentence"] = (f"From June to November 2026 batteries supplied more of California's grid than natural gas in {f['batt_above_gas_2026']} hours, "
                              f"against {f['batt_above_gas_2025']} in the same months of 2025, and their highest hour reached {f['max_batt_mw_2026'] / 1000:.1f} GW, "
                              f"against {f['max_batt_mw_2025'] / 1000:.1f} GW.")

    T = "doe_grip_selections"
    d = read(T, usecols=["event_id", "x_project", "x_federal_usd", "x_states"]); d = S(d, ["event_id", "x_project", "x_states"]); d["v"] = num(d.x_federal_usd)
    d = d[d.v.notna()]
    rows = [row(T, e, "federal_usd", "", v, f"GRIP project in {s_}: federal share (USD)", e) for e, v, s_ in zip(d.event_id, d.v, d.x_states)]
    f = answer("q1478", QT["q1478"], "", [], rows, [T],
               "DOE's Office of Electricity, Grid Resilience and Innovation Partnerships, the projects selected in the first two rounds (announced in October 2023 "
               "and in August and October 2024): the federal share of each project, USD. A project in one state is counted to it; the projects spanning several "
               "states are given apart, as the table does not split their dollars. Selections are not payments made.")
    ST_ = collections.defaultdict(float); mul, nmul = 0.0, 0
    for v, s_ in zip(d.v, d.x_states):
        ss = [x for x in s_.split(";") if x]
        if len(ss) == 1:
            ST_[ss[0]] += float(v)
        else:
            mul += float(v); nmul += 1
    set_("q1478", f, "total_usd", float(d.v.sum())); set_("q1478", f, "projects", len(d)); set_("q1478", f, "multi_state_usd", mul); set_("q1478", f, "multi_state_projects", nmul)
    for i, s_ in enumerate(sorted(ST_, key=lambda k: (-ST_[k], k))[:3]):
        set_("q1478", f, f"top{i + 1}", s_); set_("q1478", f, f"top{i + 1}_usd", ST_[s_])
    set_("q1478", f, "states_single", len(ST_))
    A["q1478"]["sentence"] = (f"DOE's first two rounds of grid resilience and innovation grants selected {f['projects']} projects for "
                              f"${f['total_usd'] / 1e9:.2f} billion of federal money; among projects in one state, {NAMES[f['top1']]}'s got the most, "
                              f"${f['top1_usd'] / 1e6:,.0f} million, then {NAMES[f['top2']]}'s ${f['top2_usd'] / 1e6:,.0f} million and {NAMES[f['top3']]}'s "
                              f"${f['top3_usd'] / 1e6:,.0f} million, while {f['multi_state_projects']} projects spanning several states got "
                              f"${f['multi_state_usd'] / 1e9:.2f} billion.")

    T = "eia_coal_price_rank_annual"
    d = ser(T, lambda x: x.entity.str.startswith("eia_coal_price_rank:US:"))
    CP = {(e.split(":")[2], t[:4]): float(v) for e, t, v in zip(d.entity, d.ts_utc, d.v)}
    RK = {"LIG": "lignite", "SUB": "subbituminous", "BIT": "bituminous", "ANT": "anthracite", "TOT": "all coal"}
    rows = [row(T, f"eia_coal_price_rank:US:{r_}", "price", f"{y}-01-01T00:00:00Z", v, f"US {RK[r_]}: average sales price, {y} (USD/short ton)", f"{r_} {y}")
            for (r_, y), v in sorted(CP.items())]
    f = answer("q1479", QT["q1479"], "", [], rows, [T],
               "EIA's average sales price of coal by rank, the United States, USD per short ton, in the dollars of each year (not adjusted for "
               "inflation).")
    for r_ in ("LIG", "SUB", "BIT", "ANT", "TOT"):
        for y in ("2014", "2024"):
            if (r_, y) in CP:
                set_("q1479", f, f"{r_.lower()}_{y}", CP[(r_, y)])
        if (r_, "2014") in CP and (r_, "2024") in CP:
            set_("q1479", f, f"{r_.lower()}_pct", pc(CP[(r_, "2024")], CP[(r_, "2014")]))
    A["q1479"]["sentence"] = (f"From 2014 to 2024 America's bituminous coal rose {f['bit_pct']:.0f}% in price, from ${f['bit_2014']:.2f} to ${f['bit_2024']:.2f} a "
                              f"short ton, against {f['sub_pct']:.0f}% for subbituminous (${f['sub_2014']:.2f} to ${f['sub_2024']:.2f}) and {f['lig_pct']:.0f}% for "
                              f"lignite (${f['lig_2014']:.2f} to ${f['lig_2024']:.2f}), in each year's dollars.")

    T = "storage_daily_cycle"
    d = ser(T, lambda x: (x.entity == "eia930:US48") & (x.variable == "mwh_discharged")); d["day"] = [decd(t, 15) for t in d.ts_utc]; d = d[d.day != ""]
    rows = [row(T, "eia930:US48", "mwh_discharged", t, v, f"Lower 48's batteries: energy discharged, {t[:10]} Eastern (MWh)", t[:10]) for t, v in zip(d.ts_utc, d.v)]
    f = answer("q1480", QT["q1480"], "", [], rows, [T],
               "The ERW's battery daily cycle from EIA-930's hourly battery output for the lower 48 (EIA's US48 total): energy discharged each Eastern day, MWh. "
               "The table keeps only complete days that ended at least 48 hours before its run; 2026 holds 1 to 11 December (the missing days are named). EIA-930's "
               "battery output is what balancing authorities report.")
    BD = {}
    for y, g in d.groupby(d.day.str[:4]):
        set_("q1480", f, f"missing_{y}", missing_(set(g.day), y, 15))
        set_("q1480", f, f"days_{y}", len(g)); set_("q1480", f, f"max_mwh_{y}", float(g.v.max())); set_("q1480", f, f"sum_mwh_{y}", float(g.v.sum()))
        BD[y] = g
    set_("q1480", f, "days_2026_above_2025_max", int((BD["2026"].v > BD["2025"].v.max()).sum()))
    A["q1480"]["sentence"] = (f"On {f['days_2026_above_2025_max']} of the {f['days_2026']} days held from 1 to 11 December 2026, America's batteries discharged more "
                              f"than on any day of 1 to 15 December 2025, whose most was {f['max_mwh_2025'] / 1000:.1f} GWh; the most in 2026 was "
                              f"{f['max_mwh_2026'] / 1000:.1f} GWh.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bx.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBX.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
