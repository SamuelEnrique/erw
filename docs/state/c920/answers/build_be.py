"""Chain 920, Part BE, route 1: answer the twenty questions of questions_be.md (q1081 to q1100) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1081.csv to q1100.csv,
their .py and .do files, and answersBE.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_be.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1081, 1101)]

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

    def S(d, cols):
        """the columns as strings, missing as ''."""
        for c in cols:
            d[c] = d[c].astype(str).replace("nan", "")
        return d

    EU27C = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL",
             "PL", "PT", "RO", "SE", "SI", "SK")

    # ================= BE1. America this autumn
    # ---------------- q1081
    T = "ercot_rtm_node_prices"
    hubs = ["HB_HOUSTON", "HB_NORTH", "HB_PAN", "HB_SOUTH", "HB_WEST", "HB_HUBAVG", "HB_BUSAVG"]
    parts = []
    for c_ in read(T, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        c_ = c_[c_.entity.isin(["ercot:" + h for h in hubs]) & (c_.variable == "spp_rtm") & (c_.ts_utc >= "2026-10-01") & c_.value.notna()]
        if len(c_):
            parts.append(c_)
    d = pd.concat(parts)
    d["hub"] = d.entity.str.split(":").str[1]
    d["ct"] = pd.to_datetime(d.ts_utc, utc=True).dt.tz_convert("America/Chicago").dt.strftime("%Y-%m-%d %H:%M")
    d = d[(d.ct.str[:10] >= "2026-10-01") & (d.ct.str[:10] <= "2026-12-15")].copy(); d["m"] = d.ct.str[:7]
    rows = []
    f = answer("q1081", "How many quarter-hours from 1 October to 15 December 2026 did real-time power at each of Texas's hubs sell above USD 1,000 a MWh, and which month had the most?", "", [], rows, [T],
               "ERCOT's real-time settlement point prices (USD/MWh) every 15 minutes at its five hubs (Houston, North, Panhandle, South, West) and its two hub averages, "
               "1 October to 15 December 2026 in Central time. A quarter-hour counts when its price is above USD 1,000.")
    for h in hubs:
        z = d[d.hub == h]
        set_("q1081", f, f"{h}_quarter_hours", int(len(z))); set_("q1081", f, f"{h}_unique_quarter_hours", int(z.ts_utc.nunique()))
        hi = z[z.value > 1000]
        set_("q1081", f, f"{h}_above_1000", int(len(hi)))
        for m in ("2026-10", "2026-11", "2026-12"):
            set_("q1081", f, f"{h}_above_1000_{m}", int((hi.m == m).sum()))
        top = z.sort_values(["value", "ct"], ascending=[False, True]).iloc[0]
        set_("q1081", f, f"{h}_max", float(top.value)); set_("q1081", f, f"{h}_max_central", top.ct)
        rows.append(row(T, "ercot:" + h, "spp_rtm, highest quarter-hour", top.ts_utc, top.value, "the highest price, 1 October to 15 December 2026 (USD/MWh)", top.ct))
        for m in ("2026-10", "2026-11", "2026-12"):
            zm = z[z.m == m]
            set_("q1081", f, f"{h}_mean_{m}", float(zm.value.mean()))
    n = {h: f[f"{h}_above_1000"] for h in hubs}
    set_("q1081", f, "most_spikes_hub", max(hubs, key=lambda h: (n[h], h))); set_("q1081", f, "any_above_1000", int(sum(n.values())))
    five = hubs[:5]
    hmax = max(five, key=lambda h: (f[f"{h}_max"], h))
    set_("q1081", f, "dearest_hub", hmax)
    A["q1081"]["sentence"] = (f"Not one quarter-hour: from 1 October to 15 December 2026 real-time power at Texas's five hubs never sold above USD 1,000 a MWh; the dearest was "
                              f"USD {f[hmax + '_max']:,.2f} at the {dict(HB_PAN='Panhandle', HB_WEST='West', HB_NORTH='North', HB_SOUTH='South', HB_HOUSTON='Houston')[hmax]} hub at {f[hmax + '_max_central'][11:]} Central time on {f[hmax + '_max_central'][:10]}.")

    # ---------------- q1082
    T = "noaa_grid_weather_daily"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.variable == "temperature_f") & d.value.notna() & (d.ts_utc.str[5:10] >= "09-01") & (d.ts_utc.str[5:10] <= "11-05")].copy()
    d["g"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    gs_ = d.groupby(["g", "y"]).value.agg(["mean", "count"])
    rows = []
    f = answer("q1082", "Where the grid's weather is measured, which region had its warmest autumn of the years held, 1 September to 5 November 2026, against the same days since 2019?", "", [], rows, [T],
               "NOAA's daily mean temperature (F) for each grid's weather area as the ERW weights it: the mean of 1 September to 5 November of each year from 2019, "
               "years holding at least 60 of the 66 days.")
    res = {}
    gl = sorted(d.g.unique())
    for g in gl:
        z = gs_.loc[g]; z = z[z["count"] >= 60]
        m = {y: float(z.loc[y, "mean"]) for y in z.index}
        for y in sorted(m):
            set_("q1082", f, f"{g}_mean_f_{y}", m[y]); set_("q1082", f, f"{g}_days_{y}", int(z.loc[y, "count"]))
            rows.append(row(T, "iso:" + g, "temperature_f, mean", f"{y}-09-01T00:00:00Z", m[y], "mean of 1 September to 5 November (F)", y))
        set_("q1082", f, f"{g}_rank_2026", rank(m, "2026")[0]); set_("q1082", f, f"{g}_warmest_year", rank(m, "2026")[1]); set_("q1082", f, f"{g}_years", len(m))
        res[g] = m["2026"] - sum(v for y, v in m.items() if y != "2026") / (len(m) - 1)
        set_("q1082", f, f"{g}_vs_mean_f", res[g])
    set_("q1082", f, "first_year", min(d.y))
    set_("q1082", f, "warmest_in_2026", ",".join(g for g in gl if f[f"{g}_rank_2026"] == 1))
    b = max(gl, key=lambda g: (res[g], g)); set_("q1082", f, "most_above_mean", b); set_("q1082", f, "most_above_mean_f", res[b])
    nw = len(f["warmest_in_2026"].split(","))
    A["q1082"]["sentence"] = (f"Five of the seven grids had their warmest autumn of the {f['spp_years']} years held: from 1 September to 5 November 2026 SPP's weather averaged "
                              f"{f['spp_mean_f_2026']:.1f}F, {f['spp_vs_mean_f']:.1f}F above its 2019 to 2025 mean, the most of any grid; New England and New York were the exceptions.") if nw == 5 else ""
    assert nw == 5 and f["most_above_mean"] == "spp", (nw, f["most_above_mean"])

    # ---------------- q1083
    T = "noaa_cpc_oni_monthly"
    d = S(read(T, usecols=["variable", "ts_utc", "value", "x_season"]), ["x_season"])
    d = d[(d.variable == "oni_anomaly") & d.value.notna()].copy(); d["m"] = d.ts_utc.str[:7]
    j = d[d.x_season == "JJA"]; jja = {k[:4]: float(v) for k, v in zip(j.m, j.value)}
    rows = []
    f = answer("q1083", "How warm or cool was the Pacific's El Nino index for June to August 2026, against the same season of each year since 1950?", "", [], rows, [T],
               "NOAA's Climate Prediction Center's Oceanic Nino Index (the three-month mean sea surface temperature anomaly in the Nino 3.4 region, C), the June to August "
               "season of each year from 1950. +0.5 or more is an El Nino threshold.")
    for y in sorted(jja):
        rows.append(row(T, "cpc:oni_nino34", "oni_anomaly, JJA", f"{y}-07-01T00:00:00Z", jja[y], "June to August (C)", y))
    set_("q1083", f, "jja_2026", jja["2026"]); set_("q1083", f, "jja_2025", jja["2025"]); set_("q1083", f, "jja_years", len(jja)); set_("q1083", f, "jja_first", min(jja))
    set_("q1083", f, "jja_rank_warm_2026", rank(jja, "2026")[0]); set_("q1083", f, "jja_warmest_year", rank(jja, "2026")[1]); set_("q1083", f, "jja_warmest", jja[f["jja_warmest_year"]])
    set_("q1083", f, "jja_rank_cool_2026", rank(jja, "2026", high=False)[0])
    last = d.m.max(); z = d[d.m == last].iloc[-1]
    set_("q1083", f, "last_season", z.x_season); set_("q1083", f, "last_month", last); set_("q1083", f, "last_value", float(z.value))
    for _, r in d[d.m >= "2025-01"].iterrows():
        set_("q1083", f, f"oni_{r.m}", float(r.value))
    set_("q1083", f, "jja_years_warmer", sum(1 for y in jja if jja[y] > jja["2026"]))
    second = sorted(jja, key=lambda y: (-jja[y], y))[1]
    set_("q1083", f, "jja_second_year", second); set_("q1083", f, "jja_second", jja[second])
    A["q1083"]["sentence"] = (f"The Pacific's El Nino index read +{f['jja_2026']:.1f}C for June to August 2026, the warmest of the {f['jja_years']} summers since {f['jja_first']} "
                              f"(next {second}, +{jja[second]:.1f}C), up from {f['jja_2025']:+.2f}C a year before; by July to September it read +{f['last_value']:.2f}C.") \
        if f["last_season"] == "JAS" else ""
    assert f["last_season"] == "JAS"

    # ---------------- q1084
    T = "fhwa_motor_fuel_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.variable == "gasoline_volume") & d.value.notna() & (d.ts_utc.str[5:7] <= "05")].copy()
    d["s"] = d.entity.str.split(":").str[1]; d["m"] = d.ts_utc.str[:7]; d["y"] = d.ts_utc.str[:4]
    ys = [str(y) for y in range(2020, 2027)]; need = {f"{y}-{m:02d}" for y in ys for m in range(1, 6)}
    have = d[d.m.isin(need)].groupby("s").m.nunique()
    keep = sorted(s for s in have.index if have[s] == len(need) and s != "GA")
    rows = []
    f = answer("q1084", "How much gasoline did America buy from January to May 2026, against the same months of each year held?", "", [], rows, [T],
               "FHWA's monthly motor fuel gasoline volumes (gallons taxed), January to May of 2020 to 2026, summed over the places that report every one of those months. "
               "Georgia is left out by name: its fuel tax holidays of 2022 and 2026 left its gallons taxed near nil (3,968,272 in April 2026, against 443,375,797 in April 2025). "
               "North Carolina has not reported every month. Minnesota's May 2026 is FHWA's estimate.")
    set_("q1084", f, "places", len(keep)); set_("q1084", f, "places_left_out", ",".join(sorted(set(d.s) - set(keep))))
    ga = d[d.s == "GA"].set_index("m").value
    for k in ("2025-03", "2025-04", "2025-05", "2026-03", "2026-04", "2026-05"):
        set_("q1084", f, f"ga_gal_{k}", float(ga[k]))
    t = d[d.s.isin(keep) & d.m.isin(need)].groupby("y").value.sum()
    t = {y: float(t[y]) for y in ys}
    years_("q1084", f, t, "gal")
    for y in ys:
        rows.append(row(T, "fhwa_mf:(50 places)", "gasoline_volume, sum", f"{y}-01-01T00:00:00Z", t[y], "January to May (gallons)", y))
    set_("q1084", f, "change_pct", pc(t["2026"], t["2025"])); set_("q1084", f, "rank_2026", rank(t, "2026")[0]); set_("q1084", f, "max_year", rank(t, "2026")[1]); set_("q1084", f, "min_year", rank(t, "2026", high=False)[1])
    set_("q1084", f, "vs_max_pct", pc(t["2026"], t[f["max_year"]]))
    A["q1084"]["sentence"] = (f"Taxed gasoline from January to May 2026 came to {t['2026'] / 1e9:.1f} billion gallons in the {f['places']} places that report every month, "
                              f"{-f['change_pct']:.1f}% less than in 2025 and {-f['vs_max_pct']:.1f}% below {f['max_year']}'s high; Georgia, whose fuel tax was suspended, is left out.")

    # ---------------- q1085
    T = "eia_refinery_weekly"
    d = read(T, usecols=["entity", "ts_utc", "value"])
    d = d[d.entity.isin(["eia_refinery:WCRRIUS2", "eia_refinery:WOCLEUS2"]) & d.value.notna() & (d.ts_utc.str[5:10] >= "09-01") & (d.ts_utc.str[5:10] <= "10-16")].copy()
    d["k"] = d.entity.str.split(":").str[1]; d["day"] = d.ts_utc.str[:10]; d["y"] = d.day.str[:4]
    cr = d[d.k == "WCRRIUS2"].drop_duplicates("day", keep="last"); cp = d[d.k == "WOCLEUS2"].drop_duplicates("day", keep="last").set_index("day").value
    rows = []
    f = answer("q1085", "How much crude oil did America's refineries run from 1 September to 16 October 2026, against the same weeks of each year held?", "", [], rows, [T],
               "EIA's weekly US refiner net input of crude oil (thousand barrels a day), the mean of the weeks ending 1 September to 16 October of each year held; "
               "against EIA's weekly operable crude distillation capacity the same weeks.")
    m = {}
    for y, z in cr.groupby("y"):
        m[y] = float(z.value.mean()); set_("q1085", f, f"crude_kbd_{y}", m[y]); set_("q1085", f, f"weeks_{y}", int(len(z)))
        zc = z[z.day.isin(cp.index)]
        if len(zc):
            set_("q1085", f, f"crude_over_capacity_pct_{y}", float(100 * zc.value.sum() / cp[zc.day].sum()))
        rows.append(row(T, "eia_refinery:WCRRIUS2", "refinery_net_input, mean", f"{y}-09-01T00:00:00Z", m[y], "weeks ending 1 September to 16 October (kb/d)", y))
    set_("q1085", f, "first_year", min(m)); set_("q1085", f, "years", len(m))
    set_("q1085", f, "change_pct", pc(m["2026"], m["2025"])); set_("q1085", f, "rank_2026", rank(m, "2026")[0]); set_("q1085", f, "max_year", rank(m, "2026")[1])
    set_("q1085", f, "vs_max_pct", pc(m["2026"], m[f["max_year"]]))
    A["q1085"]["sentence"] = (f"America's refineries ran {m['2026'] / 1e3:.2f} million barrels of crude a day from 1 September to 16 October 2026, {f['change_pct']:.1f}% more than in 2025 "
                              f"and the {f['rank_2026']}nd most of the {f['years']} years held; only {f['max_year']} ran more. They used {f['crude_over_capacity_pct_2026']:.1f}% of their capacity.")
    assert f["rank_2026"] == 2

    # ---------------- q1086
    T = "eia_petroleum_stocks_monthly"
    d = read(T, usecols=["entity", "ts_utc", "value"])
    d = d[(d.entity == "eia_petroleum_stocks:MGTSTUS1") & d.value.notna() & (d.ts_utc.str[5:7] == "07")].copy(); d["y"] = d.ts_utc.str[:4]
    s = {y: float(v) for y, v in zip(d.y, d.value)}
    rows = []
    f = answer("q1086", "How much gasoline did America hold in its tanks at the end of July 2026, against the end of July of each year held?", "", [], rows, [T],
               "EIA's monthly US ending stocks of total gasoline (thousand barrels), the end of July of each year held.")
    years_("q1086", f, s, "kbbl_july")
    for y in sorted(s):
        rows.append(row(T, "eia_petroleum_stocks:MGTSTUS1", "ending_stocks", f"{y}-07-01T00:00:00Z", s[y], "end of July (thousand barrels)", y))
    set_("q1086", f, "change_pct", pc(s["2026"], s["2025"])); set_("q1086", f, "rank_low_2026", rank(s, "2026", high=False)[0]); set_("q1086", f, "min_year", rank(s, "2026", high=False)[1])
    set_("q1086", f, "max_year", rank(s, "2026")[1])
    lowest_since = max(y for y in s if y < "2026" and s[y] <= s["2026"])
    set_("q1086", f, "lowest_since_year", lowest_since)
    A["q1086"]["sentence"] = (f"America held {s['2026'] / 1e3:.1f} million barrels of gasoline at the end of July 2026, {-f['change_pct']:.1f}% less than a year before and the least at the end of any July "
                              f"since {lowest_since}; {f['min_year']} held the least of the {f['years']} years.")

    # ================= BE2. What America has built
    # ---------------- q1087
    T = "storage_owners_monthly"
    d = S(read(T, usecols=["entity", "variable", "ts_utc", "value", "x_owner"]), ["x_owner"])
    d = d[d.entity.str.startswith("eia860:utility:") & d.value.notna()].copy(); d["m"] = d.ts_utc.str[:7]
    u = d[d.variable == "us_operating_mw"]
    w = u.pivot_table(index="entity", columns="m", values="value", aggfunc="last")
    a8 = w["2026-08"].fillna(0.0); a10 = w["2026-10"].fillna(0.0); add = a10 - a8
    nm = u.drop_duplicates("entity", keep="last").set_index("entity").x_owner
    rows = []
    f = answer("q1087", "Which company added the most battery power to America's grids from August to October 2026, and how much?", "", [], rows, [T],
               "The ERW's monthly table of battery storage by reporting company (EIA-860M): operating MW in the US, October 2026 against August 2026. "
               "The company is the one that reports the plant to EIA, often a project company, and names are not merged. IPX Power USA, LLC, first held in September, "
               "holds batteries held in August by Intersect USA, LLC and IP Easley, LLC: the MW carried over and the MW new are given.")
    o = sorted(add.index, key=lambda e: (-add[e], e))
    for i, e in enumerate(o[:3]):
        set_("q1087", f, f"top{i + 1}", nm[e]); set_("q1087", f, f"top{i + 1}_added_mw", float(add[e]))
        set_("q1087", f, f"top{i + 1}_mw_2026_08", float(a8[e])); set_("q1087", f, f"top{i + 1}_mw_2026_10", float(a10[e]))
        rows.append(row(T, e, "us_operating_mw, October less August", "2026-10-01T00:00:00Z", add[e], "MW added", nm[e]))
        ge = d[(d.entity == e) & d.variable.str.endswith("_operating_mw") & ~d.variable.str.startswith("us_") & d.m.isin(["2026-08", "2026-10"])]
        for (v_, mo), z in sorted(ge.groupby(["variable", "m"])):
            set_("q1087", f, f"top{i + 1}_{v_[:-len('_operating_mw')]}_mw_{mo}", float(z.value.iloc[-1]))
    lf = [e for e in w.index if a8[e] > 0 and a10[e] == 0]
    set_("q1087", f, "left_owners", "; ".join(sorted(nm[e] for e in lf))); set_("q1087", f, "left_mw", float(a8[lf].sum()))
    gm = d[d.variable.isin(["caiso_operating_mw", "ercot_operating_mw"]) & d.m.isin(["2026-08", "2026-10"])]
    for o_, k in (("IPX Power USA, LLC", "ipx"), ("Intersect USA, LLC", "intersect"), ("IP Easley, LLC", "easley")):
        for gr in ("caiso", "ercot"):
            for mo in ("2026-08", "2026-10"):
                z = gm[(gm.x_owner == o_) & (gm.variable == gr + "_operating_mw") & (gm.m == mo)]
                set_("q1087", f, f"{k}_{gr}_mw_{mo}", float(z.value.iloc[-1]) if len(z) else 0.0)
    car = 0.0
    for gr in ("caiso", "ercot"):
        car += min(f[f"ipx_{gr}_mw_2026-10"], f[f"intersect_{gr}_mw_2026-08"] + f[f"easley_{gr}_mw_2026-08"])
    set_("q1087", f, "ipx_carried_mw", car); set_("q1087", f, "ipx_new_mw", f["top1_added_mw"] - car if f["top1"] == "IPX Power USA, LLC" else 0.0)
    set_("q1087", f, "owners", int(len(w))); set_("q1087", f, "owners_added", int((add > 0).sum())); set_("q1087", f, "added_total_mw", float(add.sum()))
    set_("q1087", f, "total_mw_2026_10", float(a10.sum())); set_("q1087", f, "total_mw_2026_08", float(a8.sum()))
    assert f["top1"] == "IPX Power USA, LLC" and f["top2"] == "Lydian Energy"
    A["q1087"]["sentence"] = (f"Of the companies that report batteries to EIA, Lydian Energy added the most from August to October 2026, {f['top2_added_mw']:,.0f} MW, "
                              f"{f['top2_ercot_mw_2026-10'] - f['top2_ercot_mw_2026-08']:,.0f} of it on Texas's grid; "
                              f"IPX Power USA's {f['top1_added_mw']:,.0f} MW, new to the list, is {f['ipx_carried_mw']:,.0f} MW carried from Intersect USA and IP Easley and "
                              f"{f['ipx_new_mw']:,.0f} MW new. America's batteries rose by {f['added_total_mw']:,.0f} MW to {f['total_mw_2026_10'] / 1e3:.1f} GW.")

    # ---------------- q1088
    T = "usbr_hydropower_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.entity == "usbr_plant:glen_canyon") & d.value.notna()].copy(); d["m"] = d.ts_utc.str[:7]
    g = d[d.variable == "net_generation"].drop_duplicates("m", keep="last").set_index("m").value
    cap = d[d.variable == "installed_capacity"].drop_duplicates("m", keep="last").set_index("m").value
    wy = {}
    for y in range(2014, 2026):
        ks = [f"{y - 1}-{mm:02d}" for mm in range(10, 13)] + [f"{y}-{mm:02d}" for mm in range(1, 10)]
        if all(k in g.index for k in ks):
            wy[str(y)] = float(g[ks].sum())
    rows = []
    f = answer("q1088", "How much electricity did Glen Canyon Dam make in the water year to September 2025, against each water year held?", "", [], rows, [T],
               "Reclamation's monthly net generation (MWh) at Glen Canyon, summed over water years (October to September) holding all twelve months; "
               "the table runs from October 2013 to September 2025 for this plant.")
    years_("q1088", f, wy, "net_mwh_wy")
    for y in sorted(wy):
        rows.append(row(T, "usbr_plant:glen_canyon", "net_generation, water year", f"{int(y) - 1}-10-01T00:00:00Z", wy[y], "October to September (MWh)", y))
    set_("q1088", f, "change_pct", pc(wy["2025"], wy["2024"])); set_("q1088", f, "rank_low_2025", rank(wy, "2025", high=False)[0]); set_("q1088", f, "max_year", rank(wy, "2025")[1])
    set_("q1088", f, "vs_max_pct", pc(wy["2025"], wy[f["max_year"]])); set_("q1088", f, "capacity_mw_2025_09", float(cap["2025-09"]))
    set_("q1088", f, "min_year", rank(wy, "2025", high=False)[1])
    set_("q1088", f, "capacity_factor_pct_2025", 100 * wy["2025"] / (f["capacity_mw_2025_09"] * 8760))
    A["q1088"]["sentence"] = (f"Glen Canyon Dam made {wy['2025'] / 1e6:.2f} TWh in the water year to September 2025, {f['change_pct']:.1f}% more than the year before but "
                              f"{-f['vs_max_pct']:.0f}% less than in {f['max_year']}, the {f['rank_low_2025']}rd least of the {f['years']} water years held.")
    assert f["rank_low_2025"] == 3

    # ---------------- q1089
    T = "onrr_production_annual"
    d = S(read(T, usecols=["ts_utc", "value", "x_land_class", "x_land_category", "x_product", "x_state", "x_offshore_region"]),
          ["x_land_class", "x_land_category", "x_product", "x_state", "x_offshore_region"])
    d = d[(d.x_land_class == "Federal") & (d.x_product == "Gas (mcf)") & d.value.notna() & d.ts_utc.str[:4].isin(["2024", "2025"])].copy(); d["y"] = d.ts_utc.str[:4]
    d["k"] = d.x_state.where(d.x_land_category == "Onshore", "offshore:" + d.x_offshore_region)
    s = d.groupby(["k", "y"]).value.sum()
    rows = []
    f = answer("q1089", "Which state's federal land and waters gave the most natural gas in 2025, and how much against 2024?", "", [], rows, [T],
               "ONRR's production on federal land (thousand cubic feet, mcf) by calendar year: onshore by state, offshore by region, apart. "
               "Mixed exploratory and Native American land are left out. A state's share is of all federal gas, offshore included.")
    ks = sorted(d.k.unique())
    for k in ks:
        for y in ("2024", "2025"):
            set_("q1089", f, f"{k}_mcf_{y}", float(s.get((k, y), 0.0)))
    for y in ("2024", "2025"):
        set_("q1089", f, f"total_mcf_{y}", float(d[d.y == y].value.sum()))
    on = [k for k in ks if not k.startswith("offshore:")]
    o = sorted(on, key=lambda k: (-f[f"{k}_mcf_2025"], k))
    for i, k in enumerate(o[:3]):
        set_("q1089", f, f"top{i + 1}", k); set_("q1089", f, f"top{i + 1}_change_pct", pc(f[f"{k}_mcf_2025"], f[f"{k}_mcf_2024"]))
        set_("q1089", f, f"top{i + 1}_share_pct", 100 * f[f"{k}_mcf_2025"] / f["total_mcf_2025"])
        for y in ("2024", "2025"):
            rows.append(row(T, "onrr_production:Federal:Onshore:" + k, "Gas (mcf), sum", f"{y}-01-01T00:00:00Z", f[f"{k}_mcf_{y}"], "federal onshore gas (mcf)", f"{k} {y}"))
    set_("q1089", f, "total_change_pct", pc(f["total_mcf_2025"], f["total_mcf_2024"]))
    set_("q1089", f, "top1_vs_top2_x", f[f"{o[0]}_mcf_2025"] / f[f"{o[1]}_mcf_2025"])
    assert f["top1"] == "New Mexico"
    A["q1089"]["sentence"] = (f"New Mexico: federal land there gave {f['New Mexico_mcf_2025'] / 1e9:.2f} trillion cubic feet of gas in 2025, {f['top1_change_pct']:.1f}% more than in 2024 "
                              f"and {f['top1_share_pct']:.0f}% of all federal gas, {f['top1_vs_top2_x']:.1f} times Wyoming's; the Gulf's federal waters gave {f['offshore:Gulf of America_mcf_2025'] / 1e9:.2f}.")

    # ---------------- q1090
    T = "eia_refinery_capacity_annual"
    d = S(read(T, usecols=["variable", "ts_utc", "value", "geo", "node"]), ["geo", "node"])
    d = d[(d.ts_utc.str[:4] == "2026") & (d.variable == "capacity_per_calendar_day") & d.node.str.contains("Operable Atmospheric Crude Oil Distillation Capacity", regex=False) & d.value.notna()]
    d = d[((d.geo == "US") & d.node.str.startswith("U.S.")) | d.geo.str.startswith("US-")]
    c = d.drop_duplicates("geo", keep="last").set_index("geo").value.astype(float)
    rows = []
    f = answer("q1090", "Which is America's largest oil refinery on 1 January 2026, and what share of the country's capacity is it?", "", [], rows, [T],
               "Refused as asked: EIA's annual refinery capacity table held gives the US, its districts and its states, not single refineries. "
               "The states' operable atmospheric crude distillation capacity on 1 January 2026 (thousand barrels per calendar day) is given instead.")
    set_("q1090", f, "refused", "eia_refinery_capacity_annual holds the US, its districts and its states, not single refineries")
    set_("q1090", f, "us_kbd", float(c["US"]))
    st = c.drop("US")
    o = sorted(st.index, key=lambda k: (-st[k], k))
    for i, k in enumerate(o[:3]):
        set_("q1090", f, f"top{i + 1}", k); set_("q1090", f, f"top{i + 1}_kbd", float(st[k])); set_("q1090", f, f"top{i + 1}_share_pct", 100 * float(st[k]) / f["us_kbd"])
        rows.append(row(T, "eia_refinery_capacity:" + k, "operable atmospheric crude distillation, 1 January 2026", "2026-01-01T00:00:00Z", st[k], "thousand barrels per calendar day", k))
    set_("q1090", f, "states_with_capacity", int((st > 0).sum()))
    set_("q1090", f, "top2_combined_share_pct", f["top1_share_pct"] + f["top2_share_pct"])
    A["q1090"]["sentence"] = (f"Refused as asked: the table holds states, not refineries. Texas's refineries could run {f['top1_kbd'] / 1e3:.2f} million barrels of crude a day on 1 January 2026, "
                              f"{f['top1_share_pct']:.1f}% of America's {f['us_kbd'] / 1e3:.2f} million; Texas and Louisiana together held {f['top2_combined_share_pct']:.0f}%.")
    A["q1090"]["refused"] = True

    # ================= BE3. The world's power
    # ---------------- q1091
    T = "owid_ember_electricity_annual"
    d = S(read(T, usecols=["entity", "variable", "ts_utc", "value", "node"]), ["node"])
    d = d[(d.variable == "electricity_demand") & d.value.notna()].copy(); d["c"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    cty = d[(d.c.str.len() == 3) & d.c.str.isupper()]
    p = cty.pivot_table(index="c", columns="y", values="value", aggfunc="last")
    nmc = cty.drop_duplicates("c", keep="last").set_index("c").node
    big = p[(p["2024"] >= 100e6) & p["2025"].notna()]
    gr_ = (100 * (big["2025"] / big["2024"] - 1))
    rows = []
    f = answer("q1091", "Which country made the largest share of its electricity from the wind in 2025, and whose share rose the most from 2024?", "", [], rows, [T],
               "Refused as asked: the OWID and Ember electricity table held gives each country's electricity demand and emissions, not its sources. "
               "Demand's growth from 2024 to 2025 is given instead, for the countries using 100 TWh or more in 2024.")
    set_("q1091", f, "refused", "owid_ember_electricity_annual holds each country's electricity demand and emissions, not its sources")
    o = sorted(gr_.index, key=lambda k: (-gr_[k], k))
    for i, k in enumerate(o[:3]):
        set_("q1091", f, f"grew{i + 1}", nmc[k]); set_("q1091", f, f"grew{i + 1}_pct", float(gr_[k])); set_("q1091", f, f"grew{i + 1}_twh_2025", float(big.loc[k, "2025"]) / 1e6)
        rows.append(row(T, "owid_energy:" + k, "electricity_demand", "2025-01-01T00:00:00Z", big.loc[k, "2025"], "2025 (MWh)", nmc[k]))
    set_("q1091", f, "countries_over_100twh", int(len(big)))
    wd = d[d.entity == "owid_energy:world"].drop_duplicates("y", keep="last").set_index("y").value
    set_("q1091", f, "world_twh_2025", float(wd["2025"]) / 1e6); set_("q1091", f, "world_change_pct", pc(wd["2025"], wd["2024"]))
    A["q1091"]["sentence"] = (f"Refused as asked: the table holds demand and emissions, not the wind. Of the {f['countries_over_100twh']} countries using 100 TWh or more, "
                              f"{f['grew1']}'s electricity demand grew the most in 2025, {f['grew1_pct']:.1f}%, against {f['world_change_pct']:.1f}% for the world.")
    A["q1091"]["refused"] = True

    # ---------------- q1092
    T = "eurostat_ev_recharging_annual"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.variable == "recharging_points") & d.value.notna()].copy(); d["c"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    p = d.pivot_table(index="c", columns="y", values="value", aggfunc="last")
    eu = [k for k in p.index if (k if k != "GR" else "EL") in EU27C and pd.notna(p.loc[k, "2024"]) and pd.notna(p.loc[k, "2025"])]
    add = {k: float(p.loc[k, "2025"] - p.loc[k, "2024"]) for k in eu}
    rows = []
    f = answer("q1092", "Which European Union country added the most public charging points for electric cars in 2025, against 2024?", "", [], rows, [T],
               "Eurostat's count of publicly accessible recharging points at year end, for the EU countries holding both 2024 and 2025.")
    o = sorted(eu, key=lambda k: (-add[k], k))
    for i, k in enumerate(o[:3]):
        set_("q1092", f, f"top{i + 1}", k); set_("q1092", f, f"top{i + 1}_added", add[k]); set_("q1092", f, f"top{i + 1}_points_2025", float(p.loc[k, "2025"]))
        set_("q1092", f, f"top{i + 1}_change_pct", pc(p.loc[k, "2025"], p.loc[k, "2024"]))
        rows.append(row(T, "eurostat_afv:" + k, "recharging_points, 2025 less 2024", "2025-01-01T00:00:00Z", add[k], "points added", k))
    set_("q1092", f, "eu_countries_both_years", len(eu)); set_("q1092", f, "eu_added", sum(add.values())); set_("q1092", f, "eu_points_2025", float(p.loc[eu, "2025"].sum()))
    set_("q1092", f, "eu_change_pct", pc(p.loc[eu, "2025"].sum(), p.loc[eu, "2024"].sum()))
    set_("q1092", f, "top1_share_of_added_pct", 100 * add[o[0]] / f["eu_added"])
    set_("q1092", f, "eu_missing", ",".join(sorted(c for c in EU27C if c not in [("EL" if k == "GR" else k) for k in eu])))
    A["q1092"]["sentence"] = (f"France added the most public charging points in 2025, {f['top1_added']:,.0f}, to {f['top1_points_2025']:,.0f}; the Netherlands, with {f['top2_points_2025']:,.0f}, "
                              f"still held more. The {f['eu_countries_both_years']} EU countries reported added {f['eu_added']:,.0f}, up {f['eu_change_pct']:.0f}%.") if f["top1"] == "FR" and f["top2"] == "NL" else ""
    assert f["top1"] == "FR" and f["top2"] == "NL"

    # ---------------- q1093
    T = "eurostat_renewable_shares_annual"
    d = S(read(T, usecols=["variable", "ts_utc", "value", "x_geo_code"]), ["x_geo_code"])
    d = d[(d.variable == "renewable_share_heating_cooling") & d.value.notna()].copy(); d["y"] = d.ts_utc.str[:4]
    p = d.pivot_table(index="x_geo_code", columns="y", values="value", aggfunc="last")
    eu = [k for k in p.index if k in EU27C and pd.notna(p.loc[k, "2024"])]
    h24 = {k: float(p.loc[k, "2024"]) for k in eu}
    rows = []
    f = answer("q1093", "Which European Union country took the largest share of its heating and cooling from renewables in 2025, and the smallest?", "", [], rows, [T],
               "Answered in part: Eurostat's 2025 figure held is the EU's alone (provisional); the countries' shares of heating and cooling from renewables (%) are given for 2024.")
    set_("q1093", f, "refused_in_part", "eurostat_renewable_shares_annual holds the EU27 alone for 2025; the countries for 2024")
    o = sorted(eu, key=lambda k: (-h24[k], k)); lo_ = sorted(eu, key=lambda k: (h24[k], k))
    for i in range(3):
        set_("q1093", f, f"top{i + 1}", o[i]); set_("q1093", f, f"top{i + 1}_pct_2024", h24[o[i]])
        set_("q1093", f, f"low{i + 1}", lo_[i]); set_("q1093", f, f"low{i + 1}_pct_2024", h24[lo_[i]])
        rows.append(row(T, "eurostat_nrg_ind_ren:" + o[i], "renewable_share_heating_cooling", "2024-01-01T00:00:00Z", h24[o[i]], "2024 (%)", o[i]))
        rows.append(row(T, "eurostat_nrg_ind_ren:" + lo_[i], "renewable_share_heating_cooling", "2024-01-01T00:00:00Z", h24[lo_[i]], "2024 (%)", lo_[i]))
    set_("q1093", f, "eu_members", len(eu))
    for y in ("2014", "2024", "2025"):
        if "EU27_2020" in p.index and y in p.columns and pd.notna(p.loc["EU27_2020", y]):
            set_("q1093", f, f"eu27_pct_{y}", float(p.loc["EU27_2020", y]))
    set_("q1093", f, "top1_vs_low1_x", h24[o[0]] / h24[lo_[0]])
    A["q1093"]["sentence"] = (f"Answered in part (the countries' 2025 figures are not yet held): in 2024 Sweden took {f['top1_pct_2024']:.2f}% of its heating and cooling from renewables, "
                              f"Estonia {f['top2_pct_2024']:.2f}%, and Ireland {f['low1_pct_2024']:.1f}%, the least; the EU as a whole reached {f['eu27_pct_2025']:.1f}% in 2025, provisionally.")
    A["q1093"]["sentence"] = A["q1093"]["sentence"] if (f["top1"], f["top2"], f["low1"]) == ("SE", "EE", "IE") else ""
    assert (f["top1"], f["top2"], f["low1"]) == ("SE", "EE", "IE")

    # ---------------- q1094
    T = "ilr_luxembourg_electricity"
    d = S(read(T, usecols=["entity", "variable", "freq", "ts_utc", "value"]), ["freq"])
    d = d[d.value.notna()].copy(); d["y"] = d.ts_utc.str[:4]; d["m"] = d.ts_utc.str[:7]
    imp = d[(d.freq == "P1Y") & (d.variable == "import")].groupby("y").value.sum()
    exp_ = d[(d.freq == "P1Y") & (d.variable == "export")].groupby("y").value.sum()
    wd_ = d[(d.freq == "P1M") & (d.variable == "withdrawal")]
    ncls = wd_.entity.nunique()
    rows = []
    f = answer("q1094", "How much of the electricity Luxembourg used from January to June 2026 came from abroad, against the same months of each year held?", "", [], rows, [T],
               "Answered in part: ILR's imports are held by year only, to 2025; the months hold the electricity drawn from the grid by residential, professional and industrial "
               "customers (kWh as MWh). Imports as a share of a year's withdrawals are given by year; January to June withdrawals by year.")
    set_("q1094", f, "refused_in_part", "ilr_luxembourg_electricity holds imports by year only; the months hold withdrawals by class of customer")
    for y in sorted(imp.index):
        set_("q1094", f, f"imports_mwh_{y}", float(imp[y])); set_("q1094", f, f"exports_mwh_{y}", float(exp_.get(y, 0.0)))
        z = wd_[wd_.y == y]
        if z.groupby("entity").m.nunique().reindex(wd_.entity.unique()).fillna(0).min() == 12 and z.entity.nunique() == ncls:
            w = float(z.value.sum()); set_("q1094", f, f"withdrawals_mwh_{y}", w); set_("q1094", f, f"imports_share_pct_{y}", 100 * float(imp[y]) / w)
            rows.append(row(T, "ilr:lu:(neighbours)", "import, sum", f"{y}-01-01T00:00:00Z", imp[y], "imports (MWh)", y))
    set_("q1094", f, "last_year", max(imp.index)); set_("q1094", f, "first_year", min(imp.index))
    h1 = {}
    for y, z in wd_[wd_.ts_utc.str[5:7] <= "06"].groupby("y"):
        if z.entity.nunique() == ncls and z.groupby("entity").m.nunique().min() == 6:
            h1[y] = float(z.value.sum())
    for y in sorted(h1):
        set_("q1094", f, f"withdrawals_h1_mwh_{y}", h1[y])
        rows.append(row(T, "ilr:lu:(three classes)", "withdrawal, sum", f"{y}-01-01T00:00:00Z", h1[y], "January to June (MWh)", y))
    set_("q1094", f, "withdrawals_h1_change_pct", pc(h1["2026"], h1["2025"]))
    A["q1094"]["sentence"] = (f"Answered in part (imports are held by year): Luxembourg's imports equalled {f['imports_share_pct_2025']:.0f}% of what its customers drew from the grid in 2025, "
                              f"against {f['imports_share_pct_2019']:.0f}% in 2019; from January to June 2026 its customers drew {-f['withdrawals_h1_change_pct']:.1f}% less than a year before.")

    # ---------------- q1095
    T = "statat_austria_electricity_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"]); d = d[d.value.notna()].copy(); d["m"] = d.ts_utc.str[:7]
    so = d[(d.entity == "statat_mele:at:solar") & (d.variable == "net_production")].drop_duplicates("m", keep="last").set_index("m").value
    co = d[(d.entity == "statat_mele:at") & (d.variable == "consumption")].drop_duplicates("m", keep="last").set_index("m").value
    last = so.index.max(); mm = int(last[5:7]); s = ym9(so, mm); cc = ym9(co, mm)
    rows = []
    f = answer("q1095", "How much electricity did Austria make from the sun from January to July 2026, against the same months of each year held?", "", [], rows, [T],
               "Statistik Austria's monthly net production from solar (MWh), January to July of each year held (the table begins in January 2025), and its share of consumption.")
    set_("q1095", f, "last_month", last)
    years_("q1095", f, s, "solar_mwh")
    for y in sorted(s):
        set_("q1095", f, f"share_of_consumption_pct_{y}", 100 * s[y] / cc[y])
        rows.append(row(T, "statat_mele:at:solar", "net_production, sum", f"{y}-01-01T00:00:00Z", s[y], "January to July (MWh)", y))
    set_("q1095", f, "change_pct", pc(s["2026"], s["2025"])); set_("q1095", f, "vs_first_pct", pc(s["2026"], s[min(s)]))
    A["q1095"]["sentence"] = (f"Austria made {s['2026'] / 1e6:.2f} TWh from the sun from January to July 2026, {f['change_pct']:.0f}% more than a year before and "
                              f"{f['share_of_consumption_pct_2026']:.0f}% of what it used; the table holds only those two years.")

    # ---------------- q1096
    T = "desnz_uk_renewables_quarterly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"]); d = d[d.value.notna() & (d.ts_utc.str[5:7] == "04")].copy(); d["y"] = d.ts_utc.str[:4]
    g = d[(d.entity == "desnz_et61:offshore_wind") & (d.variable == "generated")].drop_duplicates("y", keep="last").set_index("y").value.astype(float).to_dict()
    cap = d[d.entity.isin(["desnz_et61:offshore_wind_seabed", "desnz_et61:offshore_wind_floating"]) & (d.variable == "capacity")].groupby("y").value.sum()
    rows = []
    f = answer("q1096", "How much electricity did Britain's offshore wind make in April to June 2026, against the same quarter of each year held?", "", [], rows, [T],
               "DESNZ Energy Trends 6.1: UK offshore wind generation (MWh) in the second quarter of each year held; capacity (MW) is seabed and floating offshore wind together.")
    years_("q1096", f, g, "q2_mwh")
    for y in sorted(g):
        rows.append(row(T, "desnz_et61:offshore_wind", "generated", f"{y}-04-01T00:00:00Z", g[y], "April to June (MWh)", y))
    set_("q1096", f, "change_pct", pc(g["2026"], g["2025"])); set_("q1096", f, "rank_2026", rank(g, "2026")[0]); set_("q1096", f, "max_year", rank(g, "2026")[1])
    set_("q1096", f, "capacity_mw_q2_2026", float(cap["2026"])); set_("q1096", f, "capacity_mw_q2_2025", float(cap["2025"]))
    set_("q1096", f, "vs_first_x", g["2026"] / g[min(g)])
    A["q1096"]["sentence"] = (f"Britain's offshore wind made {g['2026'] / 1e6:.2f} TWh from April to June 2026, {f['change_pct']:.1f}% more than a year before and the most of the "
                              f"{f['years']} second quarters held, {f['vs_first_x']:.1f} times {f['first_year']}'s.")
    assert f["rank_2026"] == 1

    # ---------------- q1097
    T = "desnz_uk_gas_quarterly"
    d = read(T, usecols=["variable", "ts_utc", "value"]); d = d[d.value.notna() & (d.ts_utc.str[5:7] == "04")].copy(); d["y"] = d.ts_utc.str[:4]
    def q2(v):
        return d[d.variable == v].drop_duplicates("y", keep="last").set_index("y").value.astype(float).to_dict()
    g = q2("indigenous_production"); im = q2("imports"); dm = q2("total_demand")
    rows = []
    f = answer("q1097", "How much gas did Britain produce from its own fields in April to June 2026, against the same quarter of each year since 1998?", "", [], rows, [T],
               "DESNZ Energy Trends 4.1: UK indigenous natural gas production (MWh) in the second quarter of each year from 1998; against total demand the same quarter.")
    years_("q1097", f, g, "q2_mwh")
    for y in sorted(g):
        rows.append(row(T, "desnz_et41:uk", "indigenous_production", f"{y}-04-01T00:00:00Z", g[y], "April to June (MWh)", y))
    set_("q1097", f, "change_pct", pc(g["2026"], g["2025"])); set_("q1097", f, "rank_low_2026", rank(g, "2026", high=False)[0]); set_("q1097", f, "max_year", rank(g, "2026")[1])
    set_("q1097", f, "vs_max_pct", pc(g["2026"], g[f["max_year"]])); set_("q1097", f, "min_year", rank(g, "2026", high=False)[1])
    for y in ("2025", "2026"):
        set_("q1097", f, f"imports_q2_mwh_{y}", im[y]); set_("q1097", f, f"demand_q2_mwh_{y}", dm[y]); set_("q1097", f, f"production_over_demand_pct_{y}", 100 * g[y] / dm[y])
    A["q1097"]["sentence"] = (f"Britain produced {g['2026'] / 1e6:.1f} TWh of gas from its own fields from April to June 2026, {-f['change_pct']:.1f}% less than a year before, "
                              f"{-f['vs_max_pct']:.0f}% below {f['max_year']} and the {f['rank_low_2026']}nd least of {f['years']} second quarters since 1998 ({f['min_year']} the least).")
    assert f["rank_low_2026"] == 2

    # ================= BE4. Carbon, capacity and jobs
    # ---------------- q1098
    T = "eia_world_energy_co2_annual"
    d = S(read(T, usecols=["entity", "variable", "ts_utc", "value", "x_area", "node"]), ["x_area", "node"])
    d = d[d.entity.str.endswith(":4008") & (d.variable == "emissions") & d.value.notna() & d.ts_utc.str[:4].isin(["2023", "2024", "2025"])].copy()
    d["c"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    rows = []
    f = answer("q1098", "Which country's carbon dioxide from energy rose the most from 2024 to 2025, and how much did the world's?", "", [], rows, [T],
               "Answered in part: EIA's international energy CO2 (all fuels, tonnes) held ends in 2024, so 2023 to 2024 is given, for the areas EIA marks as countries.")
    set_("q1098", f, "refused_in_part", "eia_world_energy_co2_annual ends in 2024; 2023 to 2024 is given")
    set_("q1098", f, "last_year", max(d.y))
    p = d.pivot_table(index="c", columns="y", values="value", aggfunc="last")
    ar = d.drop_duplicates("c", keep="last").set_index("c")
    cs = [k for k in p.index if ar.loc[k, "x_area"] == "country" and pd.notna(p.loc[k, "2023"]) and pd.notna(p.loc[k, "2024"])]
    up = {k: float(p.loc[k, "2024"] - p.loc[k, "2023"]) for k in cs}
    o = sorted(cs, key=lambda k: (-up[k], k))
    for i, k in enumerate(o[:3]):
        set_("q1098", f, f"rose{i + 1}", ar.loc[k, "node"].split(",")[0]); set_("q1098", f, f"rose{i + 1}_mt", up[k] / 1e6); set_("q1098", f, f"rose{i + 1}_pct", pc(p.loc[k, "2024"], p.loc[k, "2023"]))
        rows.append(row(T, f"eia_intl:{k}:4008", "emissions, 2024 less 2023", "2024-01-01T00:00:00Z", up[k], "tonnes CO2", ar.loc[k, "node"].split(",")[0]))
    dn = sorted(cs, key=lambda k: (up[k], k))
    set_("q1098", f, "fell1", ar.loc[dn[0], "node"].split(",")[0]); set_("q1098", f, "fell1_mt", up[dn[0]] / 1e6)
    set_("q1098", f, "world_mt_2024", float(p.loc["WORL", "2024"]) / 1e6); set_("q1098", f, "world_mt_2023", float(p.loc["WORL", "2023"]) / 1e6)
    set_("q1098", f, "world_change_pct", pc(p.loc["WORL", "2024"], p.loc["WORL", "2023"]))
    set_("q1098", f, "countries", len(cs))
    set_("q1098", f, "rose1_share_of_world_rise_pct", 100 * f["rose1_mt"] / (f["world_mt_2024"] - f["world_mt_2023"]))
    A["q1098"]["sentence"] = (f"Answered in part (EIA's figures end in 2024): from 2023 to 2024 China's carbon dioxide from energy rose the most, by {f['rose1_mt']:,.0f} million tonnes, "
                              f"{f['rose1_share_of_world_rise_pct']:.0f}% of the world's rise of {f['world_mt_2024'] - f['world_mt_2023']:,.0f} million ({f['world_change_pct']:.1f}%).")
    assert f["rose1"] == "China"

    # ---------------- q1099
    T = "statcan_generating_capacity_annual"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.ts_utc.str[:4] == "2025") & d.entity.str.endswith(":all") & d.value.notna() & d.variable.isin(["capacity_total", "capacity_hydraulic_turbine"])].copy()
    d["a"] = d.entity.str.split(":").str[1]
    p = d.pivot_table(index="a", columns="variable", values="value", aggfunc="last")
    rows = []
    f = answer("q1099", "Which Canadian province held the most of Canada's power station capacity in 2025, and how much of it was hydro?", "", [], rows, [T],
               "Statistics Canada's installed generating capacity (MW) by province and territory, all classes of producer, 2025; hydro is hydraulic turbine capacity.")
    pr = [k for k in p.index if k != "ca"]
    o = sorted(pr, key=lambda k: (-p.loc[k, "capacity_total"], k))
    for i, k in enumerate(o[:3]):
        t_ = float(p.loc[k, "capacity_total"]); h_ = float(p.loc[k, "capacity_hydraulic_turbine"]) if pd.notna(p.loc[k, "capacity_hydraulic_turbine"]) else 0.0
        set_("q1099", f, f"top{i + 1}", k); set_("q1099", f, f"top{i + 1}_mw", t_); set_("q1099", f, f"top{i + 1}_share_pct", 100 * t_ / float(p.loc["ca", "capacity_total"]))
        set_("q1099", f, f"top{i + 1}_hydro_mw", h_); set_("q1099", f, f"top{i + 1}_hydro_pct", 100 * h_ / t_)
        rows.append(row(T, f"statcan_cap:{k}:all", "capacity_total", "2025-01-01T00:00:00Z", t_, "2025 (MW)", k))
    set_("q1099", f, "ca_mw", float(p.loc["ca", "capacity_total"])); set_("q1099", f, "ca_hydro_mw", float(p.loc["ca", "capacity_hydraulic_turbine"]))
    set_("q1099", f, "ca_hydro_pct", 100 * f["ca_hydro_mw"] / f["ca_mw"])
    set_("q1099", f, "top1_share_of_ca_hydro_pct", 100 * f["top1_hydro_mw"] / f["ca_hydro_mw"])
    assert f["top1"] == "qc"
    A["q1099"]["sentence"] = (f"Quebec held {f['top1_share_pct']:.0f}% of Canada's power station capacity in 2025, {f['top1_mw'] / 1e3:.1f} GW, and {f['top1_hydro_pct']:.0f}% of it was hydro: "
                              f"{f['top1_share_of_ca_hydro_pct']:.0f}% of all Canada's hydro capacity.")

    # ---------------- q1100
    T = "doe_useer_employment"
    d = S(read(T, usecols=["entity", "geo", "ts_utc", "value"]), ["geo"])
    d = d[d.value.notna()].copy(); pt = d.entity.str.split(":", expand=True)
    d["n"] = d.entity.str.count(":") + 1; d["sec"] = pt[2]; d["sub"] = pt[3]; d["ind"] = pt[4]; d["y"] = d.ts_utc.str[:4]
    d = d[(d.n == 5) & (d["sub"] == "total") & (d.ind == "total")]
    st = d[d.geo.str.startswith("US-") & (d.y == "2025") & d.sec.isin(["fuels", "epg", "tds", "ee", "mvcp"])].groupby("geo").value.sum()
    us = d[(d.geo == "US") & d.sec.isin(["fuels", "epg", "td", "storage", "ee", "mvcp"])].groupby("y").value.sum()
    rows = []
    f = answer("q1100", "Which state gained the most energy jobs from 2024 to 2025, and which lost the most?", "", [], rows, [T],
               "Answered in part: the US Energy and Employment Report's state figures held are for 2025 only; the US is held for 2024 and 2025. "
               "Energy jobs are the sum of the five sectors (fuels, electric power generation, transmission distribution and storage, energy efficiency, motor vehicles).")
    set_("q1100", f, "refused_in_part", "doe_useer_employment holds the states for 2025 only; the US for 2024 and 2025")
    o = sorted(st.index, key=lambda k: (-st[k], k))
    for i, k in enumerate(o[:3]):
        set_("q1100", f, f"top{i + 1}", k[3:]); set_("q1100", f, f"top{i + 1}_jobs_2025", float(st[k]))
        rows.append(row(T, f"useer2026:{k}", "jobs, five sectors", "2025-01-01T00:00:00Z", st[k], "2025 (jobs)", k[3:]))
    set_("q1100", f, "states", int(len(st))); set_("q1100", f, "states_sum_2025", float(st.sum()))
    for y in ("2024", "2025"):
        set_("q1100", f, f"us_jobs_{y}", float(us[y]))
        rows.append(row(T, "useer2026:US", "jobs, six national sectors", f"{y}-01-01T00:00:00Z", us[y], f"{y} (jobs)", y))
    set_("q1100", f, "us_change_pct", pc(us["2025"], us["2024"])); set_("q1100", f, "us_added", float(us["2025"] - us["2024"]))
    sc = d[d.geo == "US"].groupby(["sec", "y"]).value.sum()
    for s_ in ("fuels", "epg", "td", "storage", "ee", "mvcp"):
        set_("q1100", f, f"us_{s_}_2024", float(sc[(s_, "2024")])); set_("q1100", f, f"us_{s_}_2025", float(sc[(s_, "2025")])); set_("q1100", f, f"us_{s_}_change", float(sc[(s_, "2025")] - sc[(s_, "2024")]))
    set_("q1100", f, "top1_share_pct", 100 * f["top1_jobs_2025"] / f["states_sum_2025"])
    A["q1100"]["sentence"] = (f"Answered in part (states are held for 2025 only): America's energy jobs fell {-f['us_change_pct']:.1f}% to {f['us_jobs_2025'] / 1e6:.2f} million from 2024 to 2025, "
                              f"{-f['us_added']:,.0f} fewer; Texas held the most in 2025, {f['top1_jobs_2025']:,.0f}, then California.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_be.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBE.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
