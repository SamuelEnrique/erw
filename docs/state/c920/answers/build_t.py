"""Chain 920, Part T, route 1: answer the twenty questions of questions_t.md (q341 to q360) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q341.csv to q360.csv,
their .py and .do files, and answersT.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_t.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(341, 361)]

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


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
NAME = {"AK": "Alaska", "AL": "Alabama", "AR": "Arkansas", "AZ": "Arizona", "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DC": "DC", "DE": "Delaware",
        "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "IA": "Iowa", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana",
        "MA": "Massachusetts", "MD": "Maryland", "ME": "Maine", "MI": "Michigan", "MN": "Minnesota", "MO": "Missouri", "MS": "Mississippi", "MT": "Montana",
        "NC": "North Carolina", "ND": "North Dakota", "NE": "Nebraska", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NV": "Nevada", "NY": "New York",
        "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee",
        "TX": "Texas", "UT": "Utah", "VA": "Virginia", "VT": "Vermont", "WA": "Washington", "WI": "Wisconsin", "WV": "West Virginia", "WY": "Wyoming"}


def median(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def main():
    mm12 = lambda y: [f"{y}-{mm:02d}" for mm in range(1, 13)]
    # ================= shared: retail sales and accounts (EIA-861M)
    T1 = "eia_retail_sales_monthly"
    rs = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    p_ = rs.entity.str.split(":", expand=True)
    rs = rs.assign(kind=p_[1], st=p_[2], sec=p_[3], m=rs.ts_utc.str[:7])
    SAL = {(r.st, r.sec, r.m): r for r in rs[rs.kind == "retail_sales"].itertuples()}
    CUS = {(r.st, r.sec, r.m): r for r in rs[rs.kind == "customers"].itertuples()}

    # ================= BW. Water, ground and air
    # ---------------- q341: Hoover Dam and Lake Mead
    T2, T3 = "usbr_hydropower_monthly", "usbr_mead_powell_daily"
    hp = read(T2, usecols=["entity", "variable", "ts_utc", "value"])
    ho = hp[(hp.entity == "usbr_plant:hoover") & (hp.variable == "net_generation")].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates("m").set_index("m")
    yrs = [y for y in range(2014, 2026) if all(m_ in ho.index for m_ in mm12(y))]
    rows = []; spec = []
    for y in yrs:
        for m_ in mm12(y):
            rows.append(row(T2, "usbr_plant:hoover", "net_generation", ho.loc[m_].ts_utc, ho.loc[m_].value, f"h{y}", m_))
        spec += [["sum", f"mwh_{y}", f"h{y}"]]
    lm = ho.index.max(); kk = int(lm[5:])
    for y in [y for y in range(2014, 2026) if all(f"{y}-{i:02d}" in ho.index for i in range(1, kk + 1))]:
        for i in range(1, kk + 1):
            m_ = f"{y}-{i:02d}"
            rows.append(row(T2, "usbr_plant:hoover", "net_generation", ho.loc[m_].ts_utc, ho.loc[m_].value, f"ytd{y}", m_))
        spec += [["sum", f"ytd_{y}", f"ytd{y}"]]
    mead = read(T3, usecols=["entity", "variable", "ts_utc", "value"])
    me = mead[(mead.entity == "usbr_hydrodata:921") & (mead.variable == "pool_elevation")].assign(y=lambda x: x.ts_utc.str[:4]).drop_duplicates("ts_utc")
    for y in ["2000"] + [str(y) for y in yrs] + ["2025"]:
        d_ = me[me.y == y]
        for r in d_.itertuples():
            rows.append(row(T3, r.entity, "pool_elevation", r.ts_utc, r.value, f"lake{y}", r.ts_utc[:10]))
        spec += [["mean", f"lake_{y}", f"lake{y}"]]
    spec = [s_ for i_, s_ in enumerate(spec) if s_ not in spec[:i_]]
    f = answer("q341", "Does Hoover Dam make less electricity than it used to, now that Lake Mead is lower?", "", spec, rows, [T2, T3],
               f"Bureau of Reclamation: Hoover Dam's net generation, MWh, each calendar year {yrs[0]} to {yrs[-1]} (the plant table runs from October 2013 to {lm}), and January to {MON[kk - 1]} "
               "of each year; Lake Mead's pool elevation, feet above sea level, the mean of each year's days held. Hoover's power also follows the water released downstream, which is set by "
               "the river's rules, not by the lake alone.")
    g = A["q341"]["figures"]
    mw = {y: f[f"mwh_{y}"] for y in yrs}
    g.update({"years": f"{yrs[0]} to {yrs[-1]}", "max_year": max(mw, key=mw.get), "min_year": min(mw, key=mw.get), "first_vs_last_pct": (mw[yrs[-1]] / mw[yrs[0]] - 1) * 100,
              "min_vs_max_pct": (min(mw.values()) / max(mw.values()) - 1) * 100, "ytd_months": f"January to {MON[kk - 1]}",
              "lake_drop_ft_2000_2025": f["lake_2025"] - f["lake_2000"]})
    A["q341"]["sentence"] = (f"Yes: Hoover Dam made {mw[yrs[-1]] / 1e6:.2f} million MWh in {yrs[-1]}, {g['first_vs_last_pct']:+.0f}% on {yrs[0]} ({mw[yrs[0]] / 1e6:.2f} million); its least year held was "
                             f"{g['min_year']} ({mw[g['min_year']] / 1e6:.2f} million). Lake Mead stood {f['lake_2025']:,.0f} feet above sea level on average in 2025, {f['lake_2000'] - f['lake_2025']:.0f} feet lower than in 2000.")

    # ---------------- q342: Norway's reservoirs going into winter
    T4 = "nve_norway_reservoirs_weekly"
    nv = read(T4, usecols=["entity", "variable", "ts_utc", "value", "x_iso_week"])
    nn = nv[(nv.entity == "nve:no:no") & (nv.variable == "filling_share")].drop_duplicates("ts_utc").sort_values("ts_utc")
    nn = nn.assign(wkn=nn.x_iso_week.astype(str).str.split("-W").str[-1].astype(int))
    last = nn.iloc[-1]; wk = int(last.wkn); ly = last.ts_utc[:4]
    rows = []
    same_wk = nn[nn.wkn == wk]
    for r in same_wk.itertuples():
        rows.append(row(T4, r.entity, "filling_share", r.ts_utc, r.value, "wk", r.ts_utc[:4]))
    rows.append(row(T4, last.entity, "filling_share", last.ts_utc, last.value, "now", last.ts_utc[:10]))
    spec = [["val", "now", "now"], ["mean", "mean_wk", "wk"], ["min", "min_wk", "wk"], ["argmin", "min_wk_year", "wk"], ["max", "max_wk", "wk"], ["count", "n_years", "wk"],
            ["diff", "now_vs_mean", "now", "mean_wk"]]
    f = answer("q342", "How full are Norway's hydropower lakes going into this winter, against the usual?", "", spec, rows, [T4],
               f"NVE, Norway's reservoir statistics: the whole country's filling share, percent of the reservoirs' capacity, in ISO week {wk} of each year held (1995 to {ly}); "
               f"{last.ts_utc[:10]} is the newest week held. The mean includes {ly} itself.")
    g = A["q342"]["figures"]
    vals = sorted([(x["label"], x["value"]) for x in rows if x["role"] == "wk"], key=lambda t: t[1])
    g.update({"week": wk, "date": last.ts_utc[:10], "rank_from_lowest": 1 + sum(1 for _, v in vals if v < last.value), "n": len(vals),
              "median_wk": median([v for _, v in vals]), "lowest5": vals[:5]})
    A["q342"]["sentence"] = (f"Below the usual: on {last.ts_utc[:10]} (week {wk}) Norway's hydropower lakes were {last.value:.1f}% full, against {g['median_wk']:.1f}% in the middle year of {len(vals)} "
                             f"held for that week; rank {g['rank_from_lowest']} from the lowest. The lowest was {f['min_wk_year']} ({f['min_wk']:.1f}%).")

    # ---------------- q343: earthquakes in the oil fields of Oklahoma and Texas
    T5 = "usgs_comcat_earthquakes_south_central"
    eq = read(T5, usecols=["event_id", "event_date", "x_magnitude", "x_place_state", "x_place", "x_longitude"])
    rows = []; spec = []
    SC = {"Oklahoma": "ok", "Texas": "te", "New Mexico": "nm"}
    for st, c_ in SC.items():
        for r in eq[eq.x_place_state == st].itertuples():
            y = r.event_date[:4]
            lab = f"{r.event_date[:10]}; {st}; {r.x_place}; lon {r.x_longitude}"
            if "2010" <= y <= "2025":
                rows.append(row(T5, r.event_id, "earthquake", r.event_date, r.x_magnitude, f"{c_}{y}", lab))
            if y in ("2025", "2026") and r.event_date[5:10] < "10-23":
                rows.append(row(T5, r.event_id, "earthquake", r.event_date, r.x_magnitude, f"{c_}ytd{y}", lab))
        for y in range(2010, 2026):
            spec += [["count", f"{c_}_{y}", f"{c_}{y}"]]
        spec += [["count", f"{c_}_ytd_2025", f"{c_}ytd2025"], ["count", f"{c_}_ytd_2026", f"{c_}ytd2026"]]
    spec = [s_ for s_ in spec if any(x["role"] == s_[2] for x in rows)]
    f = answer("q343", "How many earthquakes shook the oil fields of Texas and Oklahoma in 2025, against 2010?", "", spec, rows, [T5],
               "USGS ComCat, earthquakes of magnitude 2.5 and above whose place the catalog names in Oklahoma, Texas or New Mexico, each calendar year 2010 to 2025 (the value written is the magnitude), "
               "and 1 January to 22 October of 2025 and of 2026 (the catalog held ends on 23 October 2026). "
               "The catalog does not say which quakes come from the oil fields; the link to wastewater injection is the geologists', not this table's.")
    g = A["q343"]["figures"]
    for c_ in ("ok", "te", "nm"):
        g[f"{c_}_m3_by_year"] = {y: sum(1 for x in rows if x["role"] == f"{c_}{y}" and float(x["value"]) >= 3) for y in range(2010, 2026)}
    g["te_2025_west_of_100w"] = sum(1 for x in rows if x["role"] == "te2025" and float(x["label"].split("lon ")[-1]) < -100)
    pl = {}
    for x in rows:
        if x["role"] == "te2025":
            k_ = x["label"].split("; ")[2].split(" of ")[-1].split(",")[0]; pl[k_] = pl.get(k_, 0) + 1
    g["te_2025_places_top8"] = dict(sorted(pl.items(), key=lambda t: -t[1])[:8])
    for st in ("ok", "te"):
        c_ = {y: f.get(f"{st}_{y}", 0) for y in range(2010, 2026)}
        g[f"{st}_by_year"] = c_; g[f"{st}_peak_year"] = max(c_, key=c_.get)
    A["q343"]["sentence"] = (f"In Texas far more, in Oklahoma far fewer: Texas had {g['te_by_year'][2025]} earthquakes of magnitude 2.5 or more in 2025, against {g['te_by_year'][2010]} in 2010 "
                             f"(its most, {g['te_by_year'][g['te_peak_year']]}, in {g['te_peak_year']}); Oklahoma had {g['ok_by_year'][2025]}, against {g['ok_by_year'][2010]} in 2010 and "
                             f"{g['ok_by_year'][g['ok_peak_year']]:,} at its peak in {g['ok_peak_year']}.")

    # ---------------- q344: winter weather outages of 50,000 customers or more (DOE-417)
    T6 = "doe_oe417_events"
    oe = read(T6, usecols=["event_id", "event_date", "event_type", "x_customers_affected", "x_area_affected"])
    oe = oe[oe.event_type.isin(["severe_weather", "weather_or_natural_disaster"]) & oe.x_customers_affected.notna()]
    rows = []; spec = []; wins = []
    for y in range(2017, 2026):
        d_ = oe[((oe.event_date.str[:7] == f"{y - 1}-12") | (oe.event_date.str[:7] == f"{y}-01") | (oe.event_date.str[:7] == f"{y}-02")) & (oe.x_customers_affected.astype(float) >= 50000)]
        wins.append(y)
        for r in d_.itertuples():
            rows.append(row(T6, r.event_id, "customers_affected", r.event_date, float(r.x_customers_affected), f"w{y}", f"{r.event_date[:10]}; {r.x_area_affected}"))
        if len(d_):
            spec += [["count", f"n_{y}", f"w{y}"], ["sum", f"cust_{y}", f"w{y}"], ["max", f"max_{y}", f"w{y}"]]
    f = answer("q344", "How many times did a winter storm cut the power to 50,000 customers or more last winter, against the winters before?", "", spec, rows, [T6],
               "DOE-417 electric emergency and disturbance reports, the yearly summaries 2016 to 2025: events whose first type is severe weather or weather and natural disaster, beginning from "
               "December to February (a winter named by its January), with 50,000 customers or more affected. The reports do not say 'winter storm'; in those months the weather is mostly winter's. "
               "Customers affected may count a customer in two reports; the summaries hold reports, not storms. Winter 2026 (December 2025 to February 2026) is not complete in the summaries held.")
    g = A["q344"]["figures"]
    g["n_by_winter"] = {y: f.get(f"n_{y}", 0) for y in wins}; g["cust_by_winter"] = {y: f.get(f"cust_{y}", 0) for y in wins}
    lw = wins[-1]; top = max(wins, key=lambda y: g["n_by_winter"][y])
    A["q344"]["sentence"] = (f"Last winter held (December {lw - 1} to February {lw}), {g['n_by_winter'][lw]} weather reports said 50,000 customers or more lost power, against {g['n_by_winter'][top]} "
                             f"in winter {top}, the most of the {len(wins)} winters held; together {g['cust_by_winter'][lw] / 1e6:.1f} million customers reported.")

    # ---------------- q345: CO2 in the air
    T7 = "scripps_co2_mlo_monthly"
    co = read(T7, usecols=["entity", "variable", "ts_utc", "value"])
    co = co[co.variable == "co2"].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates("m").set_index("m")
    lm7 = co.index.max(); mo = lm7[5:]
    rows = []; spec = []
    for y in range(1959, int(lm7[:4]) + 1):
        ms = [m_ for m_ in mm12(y) if m_ in co.index]
        full = len(ms) == 12
        for m_ in ms:
            rows.append(row(T7, "scripps:mlo", "co2", co.loc[m_].ts_utc, co.loc[m_].value, f"y{y}" if full else f"part{y}", m_))
        if full:
            spec += [["mean", f"yr_{y}", f"y{y}"]]
    for y in ("1959", "1990", lm7[:4]):
        m_ = f"{y}-{mo}"
        if m_ in co.index:
            rows.append(row(T7, "scripps:mlo", "co2", co.loc[m_].ts_utc, co.loc[m_].value, f"m{y}", m_)); spec += [["val", f"m_{y}", f"m{y}"]]
    spec += [["diff", "now_vs_1990", f"m_{lm7[:4]}", "m_1990"], ["pct", "now_vs_1990_pct", f"m_{lm7[:4]}", "m_1990"]]
    f = answer("q345", "How much more CO2 is in the air this December than in the year I was born, 1990?", "", spec, rows, [T7],
               f"Scripps CO2 Program, Mauna Loa, Hawaii: the monthly mean of CO2 in dry air, ppm. December 2026 is not yet held: the newest month is {lm7}, set against the same month of 1990 "
               "and 1959. The rise of a decade is the mean of its yearly changes, from full years. One station; the global mean differs by about a part per million.")
    g = A["q345"]["figures"]
    yy = sorted(int(k[3:]) for k in f if k.startswith("yr_"))
    ch = {y: f[f"yr_{y}"] - f[f"yr_{y - 1}"] for y in yy if y - 1 in yy}
    dec = {f"{d}s": sum(ch[y] for y in range(d, d + 10) if y in ch) / sum(1 for y in range(d, d + 10) if y in ch) for d in (1960, 1970, 1980, 1990, 2000, 2010) if any(y in ch for y in range(d, d + 10))}
    dec["2016_2025"] = sum(ch[y] for y in range(2016, 2026)) / 10
    g.update({"rise_a_year_by_decade": dec, "month": lm7, "rise_2024": ch.get(2024), "rise_2025": ch.get(2025), "max_rise_year": max(ch, key=ch.get)})
    A["q345"]["sentence"] = (f"In {MON[int(mo) - 1]} {lm7[:4]} the air at Mauna Loa held {f[f'm_{lm7[:4]}']:.1f} parts per million of CO2, {f['now_vs_1990']:.1f} more than in {MON[int(mo) - 1]} 1990 "
                             f"({f['now_vs_1990_pct']:+.0f}%). The rise has not slowed: {dec['1990s']:.2f} ppm a year in the 1990s, {dec['2010s']:.2f} in the 2010s, {g['rise_2024']:.2f} in 2024 alone.")

    # ================= BX. Homes
    T8 = "eia_recs_households"
    rc = read(T8, usecols=["entity", "variable", "ts_utc", "value", "x_heading"])
    # ---------------- q346: homes heating with wood
    hf = rc[(rc.variable == "housing_units") & (rc.x_heading == "Main heating fuel")].drop_duplicates("entity")
    al = rc[(rc.variable == "housing_units") & (rc.entity == "recs:all")].drop_duplicates("entity")
    rows = []
    for r in hf.itertuples():
        rows.append(row(T8, r.entity, "housing_units", r.ts_utc, r.value, "fuel", r.entity.split("main_heating_fuel_")[1]))
    for r in al.itertuples():
        rows.append(row(T8, r.entity, "housing_units", r.ts_utc, r.value, "all", "all"))
    wd = hf[hf.entity.str.endswith("_wood")].iloc[0]
    rows.append(row(T8, wd.entity, "housing_units", wd.ts_utc, wd.value, "wood", "wood"))
    spec = [["val", "all", "all"], ["val", "wood", "wood"], ["share", "wood_share", "wood", "all"], ["sum", "fuels", "fuel"], ["max", "top", "fuel"], ["argmax", "top_fuel", "fuel"]]
    f = answer("q346", "How many American homes still heat with wood?", "", spec, rows, [T8],
               "EIA, 2020 Residential Energy Consumption Survey (RECS), table CE4.1: housing units by main heating fuel, 2020, a survey estimate. Main fuel only: homes with a stove beside a "
               "furnace are counted under the furnace's fuel. 2020 is the newest survey held.")
    g = A["q346"]["figures"]
    fu = {x["label"]: x["value"] for x in rows if x["role"] == "fuel"}
    g["by_fuel"] = fu
    A["q346"]["sentence"] = (f"About {f['wood'] / 1e6:.2f} million in 2020, {f['wood_share']:.1f}% of the {f['all'] / 1e6:.1f} million homes, heated mainly with wood: fewer than heated with propane "
                             f"({fu['propane'] / 1e6:.1f} million) or fuel oil ({fu['fuel_oil_or_kerosene'] / 1e6:.1f} million), against {fu['natural_gas'] / 1e6:.1f} million with gas and {fu['electricity'] / 1e6:.1f} million with electricity.")

    # ---------------- q347: homes with no air conditioning: refused
    refuse("q347", "How many American homes have no air conditioning at all?",
           "Refused: no table of the warehouse counts homes by their air conditioning. eia_recs_households holds RECS 2020's tables CE4.1 and CE4.11, consumption and spending by eleven "
           "characteristics (main heating fuel, region, income, year built and others), none of them air conditioning equipment; it holds what homes spend on cooling, not whether they can.",
           [T8])

    # ---------------- q348: homes on prices that change with the hour
    T9 = "eia861_dynamic_pricing"
    KD = ["tou", "rtp", "vpp", "cpp", "cpr"]
    dp = read(T9, usecols=["entity", "variable", "ts_utc", "value", "x_state"] + [f"x_{k}_residential" for k in KD])
    dp = dp.assign(x_tou_residential=dp.x_tou_residential.fillna(""), kinds=dp[[f"x_{k}_residential" for k in KD]].fillna("").apply(lambda r_: "+".join(k for k in KD if r_[f"x_{k}_residential"] == "Y"), axis=1))
    dr = dp[dp.variable == "customers_enrolled_residential"].assign(y=lambda x: x.ts_utc.str[:4])
    rows = []; spec = []
    for y in ("2015", "2020", "2025"):
        for r in dr[dr.y == y].itertuples():
            rows.append(row(T9, r.entity, "customers_enrolled_residential", r.ts_utc, r.value, f"e{y}", f"{r.x_state}; TOU {r.x_tou_residential}"))
            rows.append(row(T9, r.entity, "customers_enrolled_residential", r.ts_utc, r.value, f"st{y}_{r.x_state}", r.entity))
        spec += [["sum", f"enrolled_{y}", f"e{y}"]]
    homes = {}
    for y in ("2015", "2025"):
        for m_ in mm12(y):
            r = CUS[("US", "RES", m_)]
            rows.append(row(T1, r.entity, "customers", r.ts_utc, r.value, f"h{y}", m_))
        spec += [["mean", f"homes_{y}", f"h{y}"], ["share", f"share_{y}", f"enrolled_{y}", f"homes_{y}"]]
    stn = sorted(set(dr[dr.y == "2025"].x_state) & set(STATES))
    for s_ in stn:
        for m_ in mm12("2025"):
            if (s_, "RES", m_) in CUS:
                r = CUS[(s_, "RES", m_)]; rows.append(row(T1, r.entity, "customers", r.ts_utc, r.value, f"sh_{s_}", m_))
        spec += [["sum", f"en_{s_}", f"st2025_{s_}"], ["mean", f"hm_{s_}", f"sh_{s_}"], ["share", f"sh_{s_}", f"en_{s_}", f"hm_{s_}"]]
    # after round Y18: a price that changes (time of use, real-time, variable peak, critical peak) apart from rebate-only programs, each year and each state
    PCH = lambda k_: any(x_ in k_ for x_ in ("tou", "rtp", "vpp", "cpp"))
    for y in range(2015, 2026):
        for r in dr[dr.y == str(y)].itertuples():
            if PCH(r.kinds):
                rows.append(row(T9, r.entity, "customers_enrolled_residential", r.ts_utc, r.value, f"pc{y}", f"{r.x_state}; {r.kinds}"))
            elif r.kinds == "cpr":
                rows.append(row(T9, r.entity, "customers_enrolled_residential", r.ts_utc, r.value, f"rb{y}", f"{r.x_state}; {r.kinds}"))
            if y == 2025 and PCH(r.kinds) and r.x_state in STATES:
                rows.append(row(T9, r.entity, "customers_enrolled_residential", r.ts_utc, r.value, f"pcs_{r.x_state}", r.kinds))
        for m_ in mm12(y):
            r = CUS[("US", "RES", m_)]; rows.append(row(T1, r.entity, "customers", r.ts_utc, r.value, f"hy{y}", m_))
        spec += [["sum", f"pc_{y}", f"pc{y}"], ["sum", f"rb_{y}", f"rb{y}"], ["mean", f"hy_{y}", f"hy{y}"], ["share", f"pcshare_{y}", f"pc_{y}", f"hy_{y}"]]
    for s_ in stn:
        if any(x["role"] == f"pcs_{s_}" for x in rows):
            spec += [["sum", f"pcen_{s_}", f"pcs_{s_}"], ["share", f"pcsh_{s_}", f"pcen_{s_}", f"hm_{s_}"]]
    f = answer("q348", "How many American homes pay a different price for electricity at different hours of the day?", "", spec, rows, [T9, T1],
               "EIA-861, dynamic pricing programs: residential customers enrolled, each utility by state, 2015, 2020 and 2025, against the year's average home accounts (EIA-861M). Dynamic pricing "
               "here is any of EIA's kinds: time of use, real-time pricing, variable peak pricing, critical peak pricing and its rebates; a utility reports enrolment, not which kind each home is on, "
               "and a home in two programs may be counted twice.")
    g = A["q348"]["figures"]
    pcs = {s_: f.get(f"pcsh_{s_}", 0.0) for s_ in stn}
    rkp = sorted(pcs, key=lambda s_: -pcs[s_])
    g.update({"pc_rank": ",".join(rkp), "pc_top6": {s_: pcs[s_] for s_ in rkp[:6]}, "pc_state_share_2025": pcs, "pc_n_states_over_25": sum(1 for v in pcs.values() if v > 25),
              "pc_by_year": {y: f[f"pc_{y}"] for y in range(2015, 2026)}, "pc_share_by_year": {y: f[f"pcshare_{y}"] for y in range(2015, 2026)},
              "rebate_only_by_year": {y: f.get(f"rb_{y}", 0.0) for y in range(2015, 2026)}, "md_de_pc_share": {s_: pcs[s_] for s_ in ("MD", "DE")}})
    shs = {s_: f[f"sh_{s_}"] for s_ in stn}
    rk = sorted(shs, key=lambda s_: -shs[s_])
    g.update({"rank": ",".join(rk), "top5": {s_: shs[s_] for s_ in rk[:5]}, "n_states_with": sum(1 for v in shs.values() if v > 0), "n_states_over_25": sum(1 for v in shs.values() if v > 25)})
    A["q348"]["sentence"] = (f"About one in {100 / f['share_2025']:.0f}: utilities reported {f['enrolled_2025'] / 1e6:.1f} million homes on prices that change with the hour or the day in 2025, {f['share_2025']:.0f}% of "
                             f"the country's {f['homes_2025'] / 1e6:.0f} million home accounts, against {f['enrolled_2015'] / 1e6:.1f} million ({f['share_2015']:.0f}%) in 2015. Most in {NAME[rk[0]]} ({shs[rk[0]]:.0f}% of homes), "
                             f"{NAME[rk[1]]} ({shs[rk[1]]:.0f}%) and {NAME[rk[2]]} ({shs[rk[2]]:.0f}%).")

    # ---------------- q349: utilities' spending on helping homes use less
    T10 = "eia861_energy_efficiency"
    ee = read(T10, usecols=["entity", "variable", "ts_utc", "value", "x_state"])
    e25 = ee[ee.ts_utc.str.startswith("2025") & ee.variable.isin(["annual_customer_incentives_residential", "annual_other_costs_residential"])]
    rows = []; spec = []
    for r in e25.itertuples():
        rows.append(row(T10, r.entity, r.variable, r.ts_utc, r.value, "us", r.x_state))
        if r.x_state in STATES:
            rows.append(row(T10, r.entity, r.variable, r.ts_utc, r.value, f"s_{r.x_state}", r.variable))
    for m_ in mm12("2025"):
        r = CUS[("US", "RES", m_)]; rows.append(row(T1, r.entity, "customers", r.ts_utc, r.value, "hus", m_))
    spec = [["sum", "usd", "us"], ["mean", "homes", "hus"], ["ratio", "usd_home", "usd", "homes"]]
    ses = sorted(set(e25.x_state) & set(STATES))
    for s_ in ses:
        for m_ in mm12("2025"):
            if (s_, "RES", m_) in CUS:
                r = CUS[(s_, "RES", m_)]; rows.append(row(T1, r.entity, "customers", r.ts_utc, r.value, f"h_{s_}", m_))
        spec += [["sum", f"usd_{s_}", f"s_{s_}"], ["mean", f"homes_{s_}", f"h_{s_}"], ["ratio", f"usd_home_{s_}", f"usd_{s_}", f"homes_{s_}"]]
    for m_ in mm12("2025"):
        s0 = SAL[("US", "RES", m_)]; rows.append(row(T1, s0.entity, "retail_sales", s0.ts_utc, s0.value, "sales", m_))
    f = answer("q349", "How much do utilities spend helping homes use less electricity, for each home, and in which states most?", "", spec, rows, [T10, T1],
               "EIA-861, energy efficiency programs, 2025: utilities' reported spending on homes' programs, customer incentives (rebates and the like) plus other costs, against the year's average "
               "home accounts (EIA-861M), dollars a home. Only utilities that report programs; state-run programs paid outside the utility are not in it.")
    g = A["q349"]["figures"]
    uh = {s_: f[f"usd_home_{s_}"] for s_ in ses}
    rk = sorted(uh, key=lambda s_: -uh[s_])
    g.update({"rank": ",".join(rk), "top5": {s_: uh[s_] for s_ in rk[:5]}, "n_states": len(ses), "n_states_under_5": sum(1 for v in uh.values() if v < 5)})
    A["q349"]["sentence"] = (f"Little, mostly: in 2025 utilities reported ${f['usd'] / 1e9:.2f} billion on helping homes use less, ${f['usd_home']:.0f} for each home account in the year. "
                             f"Most in {NAME[rk[0]]} (${uh[rk[0]]:.0f} a home), {NAME[rk[1]]} (${uh[rk[1]]:.0f}) and {NAME[rk[2]]} (${uh[rk[2]]:.0f}); under $5 in {g['n_states_under_5']} of the {len(ses)} states that report any.")

    # ---------------- q350: where new homes are built, against homes' electricity growth
    T11 = "census_bps_state_annual"
    bp = read(T11, usecols=["entity", "variable", "ts_utc", "value"])
    bp = bp[bp.variable.str.startswith("units_")].assign(st=lambda x: x.entity.str.split(":").str[1].str.upper(), y=lambda x: x.ts_utc.str[:4])
    rows = []; spec = []
    for r in bp[(bp.y >= "2016") & (bp.y <= "2025")].itertuples():
        rows.append(row(T11, r.entity, r.variable, r.ts_utc, r.value, f"u_{r.st}", r.y))
    for s_ in STATES:
        for y in ("2015", "2025"):
            for m_ in mm12(y):
                s0 = SAL[(s_, "RES", m_)]; rows.append(row(T1, s0.entity, "retail_sales", s0.ts_utc, s0.value, f"s_{s_}_{y}", m_))
        for m_ in mm12("2015"):
            c0 = CUS[(s_, "RES", m_)]; rows.append(row(T1, c0.entity, "customers", c0.ts_utc, c0.value, f"c_{s_}", m_))
        spec += [["sum", f"units_{s_}", f"u_{s_}"], ["mean", f"homes15_{s_}", f"c_{s_}"], ["ratio", f"units_per_home_{s_}", f"units_{s_}", f"homes15_{s_}"],
                 ["sum", f"sales15_{s_}", f"s_{s_}_2015"], ["sum", f"sales25_{s_}", f"s_{s_}_2025"], ["pct", f"sales_pct_{s_}", f"sales25_{s_}", f"sales15_{s_}"]]
    f = answer("q350", "Where are the most new homes being built, and is that where homes' electricity use grows most?", "", spec, rows, [T11, T1],
               "Census Bureau, building permits: new housing units authorized 2016 to 2025, every structure type, by state, set against the state's average home electricity accounts of 2015 "
               "(EIA-861M); and homes' electricity sales, 2025 against 2015. A permit is not a home finished; weather and rooftop panels move the sales too.")
    g = A["q350"]["figures"]
    up = {s_: f[f"units_per_home_{s_}"] * 100 for s_ in STATES}; sp = {s_: f[f"sales_pct_{s_}"] for s_ in STATES}
    ru = sorted(STATES, key=lambda s_: -up[s_]); rsp = sorted(STATES, key=lambda s_: -sp[s_])
    n_ = len(STATES); ra = {s_: ru.index(s_) for s_ in STATES}; rb = {s_: rsp.index(s_) for s_ in STATES}
    rho = 1 - 6 * sum((ra[s_] - rb[s_]) ** 2 for s_ in STATES) / (n_ * (n_ ** 2 - 1))
    g.update({"top10_units_per_100_homes": {s_: up[s_] for s_ in ru[:10]}, "top10_sales_growth": {s_: sp[s_] for s_ in rsp[:10]}, "overlap_top10": sorted(set(ru[:10]) & set(rsp[:10])),
              "spearman_rho": rho, "units_us": sum(f[f"units_{s_}"] for s_ in STATES)})
    A["q350"]["sentence"] = (f"Mostly in the South and West, and there homes' electricity grew most too: from 2016 to 2025 {NAME[ru[0]]} permitted {up[ru[0]]:.0f} new homes for every 100 it had in 2015, "
                             f"{NAME[ru[1]]} {up[ru[1]]:.0f} and {NAME[ru[2]]} {up[ru[2]]:.0f}. {len(g['overlap_top10'])} of those ten states are also among the ten whose homes' electricity grew most from 2015 to 2025 "
                             f"(the rank correlation across the states {rho:.2f}).")

    # ================= BY. From the ground
    # ---------------- q351: uranium from American mines
    T12 = "eia_uranium_marketing_annual"
    ur = read(T12, usecols=["entity", "variable", "ts_utc", "value"])
    ur = ur[ur.variable.isin(["purchased_total", "purchased_us_origin", "purchased_foreign_origin"])].assign(y=lambda x: x.ts_utc.str[:4]).drop_duplicates(["variable", "y"])
    rows = []; spec = []
    for r in ur.itertuples():
        rows.append(row(T12, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable.split('_', 1)[1]}_{r.y}", r.y))
    uy = sorted(set(ur.y))
    for y in uy:
        if ((ur.y == y) & (ur.variable == "purchased_us_origin")).any() and ((ur.y == y) & (ur.variable == "purchased_total")).any():
            spec += [["val", f"us_{y}", f"us_origin_{y}"], ["val", f"total_{y}", f"total_{y}"], ["share", f"us_share_{y}", f"us_{y}", f"total_{y}"]]
    f = answer("q351", "How much of the uranium America's reactors burn comes from American mines?", "", spec, rows, [T12],
               f"EIA, Uranium Marketing Annual Report: uranium (U3O8 equivalent, pounds) bought by the owners and operators of US reactors, by origin, {uy[0]} to {uy[-1]}. Bought, not loaded "
               "into reactors that year; a year EIA withholds has no row.")
    g = A["q351"]["figures"]
    ys_ = sorted(int(k[9:]) for k in f if k.startswith("us_share_"))
    ly = ys_[-1]
    g.update({"years": ys_, "us_share_by_year": {y: f[f"us_share_{y}"] for y in ys_}, "max_share_year": max(ys_, key=lambda y: f[f"us_share_{y}"])})
    A["q351"]["sentence"] = (f"Very little: of the {f[f'total_{ly}'] / 1e6:.1f} million pounds of uranium US reactor owners bought in {ly}, {f[f'us_share_{ly}']:.1f}% was of US origin. "
                             f"The most in the years held was {g['max_share_year']} ({f[f'us_share_{g['max_share_year']}']:.1f}%).")

    # ---------------- q352: drilling rigs against the oil pumped
    T13, T14 = "eia_drilling_monthly", "eia_crude_production_state_monthly"
    dl = read(T13, usecols=["entity", "variable", "ts_utc", "value"])
    rg = dl[(dl.entity == "eia_drilling:E_ERTRR0_XR0_NUS_C")].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates("m").set_index("m")
    cp = read(T14, usecols=["entity", "variable", "ts_utc", "value"])
    cr = cp[cp.entity == "eia_crude_production:NUS:MCRFPUS"].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates("m").set_index("m")
    lr = rg.index.max(); lc = cr.index.max()
    lmn = min(lr, lc); y1 = int(lmn[:4]); mn = lmn[5:]
    rows = []
    for y in range(2014, y1 + 1):
        m_ = f"{y}-{mn}"
        rows.append(row(T13, rg.loc[m_].entity, "rotary_rigs", rg.loc[m_].ts_utc, rg.loc[m_].value, f"rig{y}", m_))
        rows.append(row(T14, cr.loc[m_].entity, "field_production", cr.loc[m_].ts_utc, cr.loc[m_].value, f"oil{y}", m_))
    pk = rg[(rg.index >= "2014-01")].value.idxmax()
    rows.append(row(T13, rg.loc[pk].entity, "rotary_rigs", rg.loc[pk].ts_utc, rg.loc[pk].value, "rig_peak", pk))
    spec = []
    for y in range(2014, y1 + 1):
        spec += [["val", f"rigs_{y}", f"rig{y}"], ["val", f"oil_{y}", f"oil{y}"]]
    spec += [["pct", "rigs_vs_last", f"rigs_{y1}", f"rigs_{y1 - 1}"], ["pct", "oil_vs_last", f"oil_{y1}", f"oil_{y1 - 1}"], ["val", "rig_peak", "rig_peak"],
             ["pct", "rigs_vs_2014", f"rigs_{y1}", "rigs_2014"], ["pct", "oil_vs_2014", f"oil_{y1}", "oil_2014"]]
    f = answer("q352", "Are fewer drilling rigs at work than a year ago, while the oil keeps coming?", "", spec, rows, [T13, T14],
               f"EIA: rotary rigs in operation, the US (oil and gas together), each month; US field production of crude oil, thousand barrels a month. {MON[int(mn) - 1]} of each year "
               f"2014 to {y1}, the newest month both hold ({lmn}; the rig series ends at {lr}, the oil at {lc}). Rigs drill for gas as well as oil; the tables do not split them.")
    g = A["q352"]["figures"]; g["month"] = lmn; g["rig_peak_month"] = pk
    oil_d = lambda y: f[f"oil_{y}"] / pd.Period(f"{y}-{mn}", "M").days_in_month / 1e3
    g["oil_mbd_last"] = oil_d(y1); g["oil_mbd_2014"] = oil_d(2014)
    A["q352"]["sentence"] = (f"Yes: in {MON[int(mn) - 1]} {y1} {f[f'rigs_{y1}']:.0f} rotary rigs were at work, {f['rigs_vs_last']:+.0f}% on a year before and {f['rigs_vs_2014']:+.0f}% on {MON[int(mn) - 1]} 2014; "
                             f"the country pumped {g['oil_mbd_last']:.1f} million barrels of crude a day, {f['oil_vs_last']:+.1f}% on a year before and {f['oil_vs_2014']:+.0f}% on 2014.")

    # ---------------- q353: coal mines working
    T15 = "msha_coal_production_quarterly"
    mq = read(T15, usecols=["entity", "variable", "ts_utc", "value"])
    mq = mq[(mq.variable == "coal_production") & (mq.value > 0)].assign(y=lambda x: x.ts_utc.str[:4])
    lq = mq.ts_utc.max()[:7]
    rows = []; spec = []
    for y in [str(y) for y in range(2010, 2026)]:
        d_ = mq[mq.y == y].groupby("entity").value.sum()
        for e_, v in d_.items():
            rows.append(row(T15, e_, "coal_production_year", f"{y}-01-01T00:00:00Z", v, f"m{y}", e_))
        spec += [["count", f"mines_{y}", f"m{y}"], ["sum", f"tons_{y}", f"m{y}"]]
    spec += [["pct", "mines_vs_2010", "mines_2025", "mines_2010"], ["pct", "tons_vs_2010", "tons_2025", "tons_2010"]]
    f = answer("q353", "How many coal mines are still working in the US, against 2008?", "", spec, rows, [T15],
               "MSHA, quarterly mine employment and production: coal mines that reported any coal produced in a calendar year, 2010 to 2025 (the table begins in 2010, so 2008 is not held: "
               "2010 stands for it), and their tons. The newest quarters grow as operators report.")
    g = A["q353"]["figures"]; g["asked_2008_answered_2010"] = True; g["newest_quarter"] = lq
    A["q353"]["sentence"] = (f"About a third as many as in 2010: {f['mines_2025']:.0f} coal mines produced coal in 2025, against {f['mines_2010']:,.0f} in 2010 ({f['mines_vs_2010']:+.0f}%; 2008 is not held); "
                             f"they produced {f['tons_2025'] / 1e6:.0f} million tons, {f['tons_vs_2010']:+.0f}% on 2010.")

    # ---------------- q354: where the wood pellets go: refused
    refuse("q354", "Where do America's wood pellets go: how many are burned at home and how many shipped abroad?",
           "Refused: eia_wood_pellets_monthly holds EIA's densified biomass prices (domestic and export, dollars a ton), plants, employees and feedstock costs, but not the tons sold at home "
           "or exported; no other table of the warehouse holds the pellets' tonnage.", ["eia_wood_pellets_monthly"])

    # ---------------- q355: the plant that put out the most CO2
    T16 = "epa_ghgrp_power_co2"
    gh = read(T16, usecols=["entity", "variable", "ts_utc", "value", "node", "geo"])
    gy = gh.ts_utc.max()[:4]
    g2 = gh[(gh.variable == "co2_non_biogenic") & gh.ts_utc.str.startswith(gy)].drop_duplicates("entity")
    rows = []
    for r in g2.itertuples():
        rows.append(row(T16, r.entity, "co2_non_biogenic", r.ts_utc, r.value, "p", f"{r.node}; {r.geo}"))
    spec = [["max", "top", "p"], ["argmax", "top_at", "p"], ["sum", "all", "p"], ["count", "n", "p"], ["share", "top_share", "top", "all"]]
    f = answer("q355", "Which single American power plant put out the most CO2, and how much against a city's cars?", "", spec, rows, [T16],
               f"EPA Greenhouse Gas Reporting Program, power plants (subpart D), CO2 not from biomass, metric tons, {gy} (the newest year held), as reported by each facility. "
               "Refused in part: no table of the warehouse holds a city's cars or their CO2, so that comparison is not made.")
    g = A["q355"]["figures"]
    srt = sorted([x for x in rows], key=lambda x: -x["value"])
    g.update({"top5": {x["label"]: x["value"] for x in srt[:5]}, "top10_share": sum(x["value"] for x in srt[:10]) / f["all"] * 100,
              "top50_share": sum(x["value"] for x in srt[:50]) / f["all"] * 100, "year": gy, "refused_part": "a city's cars"})
    A["q355"]["sentence"] = (f"In {gy}, {srt[0]['label'].split('; ')[0]} ({srt[0]['label'].split('; ')[-1]}) put out {f['top'] / 1e6:.1f} million tons of CO2, the most of the {f['n']:,} power plants "
                             f"reporting, then {srt[1]['label'].split('; ')[0]} ({srt[1]['value'] / 1e6:.1f} million). The ten largest put out {g['top10_share']:.0f}% of the plants' CO2, the fifty largest {g['top50_share']:.0f}%. "
                             "A city's cars are not held, so that comparison is refused.")

    # ================= BZ. The world, and the road
    # ---------------- q356: Ireland's data centres
    T17, T18 = "eurostat_data_centre_electricity_annual", "eurostat_electricity_consumption_annual"
    dc = read(T17, usecols=["entity", "variable", "ts_utc", "value"])
    ec = read(T18, usecols=["entity", "variable", "ts_utc", "value"])
    rows = []; spec = []
    di = dc[dc.entity == "eurostat_data_centres:IE"].drop_duplicates("ts_utc")
    for r in di.itertuples():
        y = r.ts_utc[:4]
        rows.append(row(T17, r.entity, "electricity_consumption", r.ts_utc, r.value, f"dc{y}", y))
        for v in ("households", "final_consumption"):
            x_ = ec[(ec.entity == "eurostat_electricity_consumption:IE") & (ec.variable == v) & (ec.ts_utc == r.ts_utc)].iloc[0]
            rows.append(row(T18, x_.entity, v, x_.ts_utc, x_.value, f"{v[:2]}{y}", y))
        spec += [["val", f"dc_{y}", f"dc{y}"], ["val", f"homes_{y}", f"ho{y}"], ["val", f"all_{y}", f"fi{y}"], ["share", f"dc_share_{y}", f"dc_{y}", f"all_{y}"],
                 ["share", f"dc_vs_homes_{y}", f"dc_{y}", f"homes_{y}"]]
    yi = sorted(di.ts_utc.str[:4]); y0, y1i = yi[0], yi[-1]
    spec += [["pct", "dc_growth", f"dc_{y1i}", f"dc_{y0}"]]
    others = dc[dc.ts_utc.str.startswith(y1i) & (dc.entity != "eurostat_data_centres:IE")]
    for r in others.itertuples():
        x_ = ec[(ec.entity == f"eurostat_electricity_consumption:{r.entity.split(':')[1]}") & (ec.variable == "final_consumption") & (ec.ts_utc == r.ts_utc)]
        if len(x_) and x_.iloc[0].value > 0:
            rows.append(row(T17, r.entity, "electricity_consumption", r.ts_utc, r.value, f"odc_{r.entity.split(':')[1]}", y1i))
            rows.append(row(T18, x_.iloc[0].entity, "final_consumption", r.ts_utc, x_.iloc[0].value, f"ofc_{r.entity.split(':')[1]}", y1i))
    f = answer("q356", "How much of Ireland's electricity do data centres use, against its homes?", "", spec, rows, [T17, T18],
               f"Eurostat: data centres' electricity consumption (isoc_env_ict_nrg) and the electricity balance (nrg_cb_e), Ireland, {y0} to {y1i}, MWh. Share of final consumption. "
               "Eurostat counts data centres by their industry code; a centre inside another firm may be counted with that firm.")
    g = A["q356"]["figures"]
    osh = {}
    for x in rows:
        if x["role"].startswith("odc_"):
            c_ = x["role"][4:]; fc_ = [z["value"] for z in rows if z["role"] == f"ofc_{c_}"][0]
            osh[c_] = x["value"] / fc_ * 100
    rk = sorted(osh, key=lambda c_: -osh[c_])
    g.update({"other_countries_share": {c_: osh[c_] for c_ in rk}, "next_country": rk[0] if rk else "", "n_other": len(rk),
              "n_reporting_2024": int((dc.ts_utc.str.startswith(y1i)).sum()), "n_reporting_by_year": {y_: int((dc.ts_utc.str[:4] == y_).sum()) for y_ in yi}})
    A["q356"]["sentence"] = (f"About a fifth of all of it: in {y1i} Ireland's data centres used {f[f'dc_{y1i}'] / 1e6:.2f} million MWh, {f[f'dc_share_{y1i}']:.1f}% of the electricity the country used and "
                             f"{f[f'dc_vs_homes_{y1i}']:.0f}% as much as all its homes ({f[f'homes_{y1i}'] / 1e6:.2f} million). That is {f['dc_growth']:+.0f}% on {y0} ({f[f'dc_share_{y0}']:.1f}% then). "
                             f"The next country of the {len(rk)} others held: {rk[0]} at {osh[rk[0]]:.1f}%.")

    # ---------------- q357: European homes' price: refused
    refuse("q357", "Do European homes pay more for electricity than American homes, and which pay the most?",
           "Refused: no table of the warehouse holds what European homes pay for electricity. eurostat_household_electricity_annual holds households' consumption by end use, not price; "
           "eurostat_nonhousehold_bands_annual holds prices for businesses only; and no table holds an exchange rate to set euros against dollars.",
           ["eurostat_household_electricity_annual", "eurostat_nonhousehold_bands_annual"])

    # ---------------- q358: countries where fewer than half have electricity
    T19 = "wb_electricity_access_annual"
    wb = read(T19, usecols=["entity", "variable", "ts_utc", "value", "node", "x_region"])
    wl = wb.sort_values("ts_utc").groupby("entity").tail(1)
    yw = wb.ts_utc.max()[:4]
    rows = []
    for r in wl.itertuples():
        rows.append(row(T19, r.entity, "access_to_electricity", r.ts_utc, r.value, "all", f"{r.node}; {r.x_region}; {r.ts_utc[:4]}"))
        if r.value < 50:
            rows.append(row(T19, r.entity, "access_to_electricity", r.ts_utc, r.value, "under50", f"{r.node}; {r.x_region}; {r.ts_utc[:4]}"))
    for r in wb[wb.ts_utc.str.startswith("2000") & (wb.value < 50)].itertuples():
        rows.append(row(T19, r.entity, "access_to_electricity", r.ts_utc, r.value, "under50_2000", f"{r.node}; {r.x_region}"))
    spec = [["count", "n", "all"], ["count", "n_under50", "under50"], ["count", "n_under50_2000", "under50_2000"], ["min", "lowest", "under50"], ["argmin", "lowest_at", "under50"]]
    f = answer("q358", "In how many countries does fewer than half the population have electricity?", "", spec, rows, [T19],
               f"World Bank, World Development Indicators, access to electricity (percent of population), each economy's newest year held (mostly {yw}), against 2000. Economies, not their people: "
               "no table of the warehouse holds population by country, so the number of people without electricity is not given.")
    g = A["q358"]["figures"]
    u50 = [x for x in rows if x["role"] == "under50"]
    g["n_under50_subsaharan"] = sum(1 for x in u50 if "Sub-Saharan" in x["label"]); g["under50"] = sorted(x["label"].split("; ")[0] for x in u50)
    A["q358"]["sentence"] = (f"In {f['n_under50']:.0f} of the {f['n']:.0f} economies the World Bank lists, fewer than half the people had electricity in the newest year held, against {f['n_under50_2000']:.0f} in 2000; "
                             f"{g['n_under50_subsaharan']} of them are in Africa south of the Sahara. The lowest: {f['lowest_at'].split('; ')[0]}, {f['lowest']:.0f}%.")

    # ---------------- q359: gasoline for each person, by state
    T20, T21 = "fhwa_motor_fuel_monthly", "census_county_population"
    fm = read(T20, usecols=["entity", "variable", "ts_utc", "value"])
    fm = fm[fm.variable == "gasoline_volume"].assign(st=lambda x: x.entity.str.split(":").str[1], m=lambda x: x.ts_utc.str[:7]).drop_duplicates(["st", "m"])
    cpo = read(T21, usecols=["entity", "variable", "ts_utc", "value", "geo"])
    cpo = cpo[(cpo.variable == "population_estimate") & cpo.ts_utc.str.startswith("2025")]
    rows = []; spec = []
    yg = "2025"
    gst = [s_ for s_ in STATES if all(((fm.st == s_) & (fm.m == m_)).any() for m_ in mm12(yg))]
    for s_ in gst:
        for r in fm[(fm.st == s_) & fm.m.str.startswith(yg)].itertuples():
            rows.append(row(T20, r.entity, "gasoline_volume", r.ts_utc, r.value, f"g_{s_}", r.m)); rows.append(row(T20, r.entity, "gasoline_volume", r.ts_utc, r.value, "g_us", f"{s_} {r.m}"))
        for r in cpo[cpo.geo == f"US-{s_}"].itertuples():
            rows.append(row(T21, r.entity, "population_estimate", r.ts_utc, r.value, f"p_{s_}", r.entity)); rows.append(row(T21, r.entity, "population_estimate", r.ts_utc, r.value, "p_us", r.entity))
        spec += [["sum", f"gal_{s_}", f"g_{s_}"], ["sum", f"pop_{s_}", f"p_{s_}"], ["ratio", f"gal_person_{s_}", f"gal_{s_}", f"pop_{s_}"]]
    spec += [["sum", "gal_us", "g_us"], ["sum", "pop_us", "p_us"], ["ratio", "gal_person_us", "gal_us", "pop_us"]]
    f = answer("q359", "In which state does each person buy the most gasoline in a year, and the least?", "", spec, rows, [T20, T21],
               f"FHWA monthly motor fuel: gallons of gasoline each state reports taxed, {yg}, over the Census Bureau's population estimate of 1 July {yg} (its counties summed). Taxed where "
               "sold: travellers and trucks passing through count in the state where they fill up. States with every month of the year reported only.")
    g = A["q359"]["figures"]
    gp = {s_: f[f"gal_person_{s_}"] for s_ in gst}
    rk = sorted(gp, key=lambda s_: -gp[s_])
    g.update({"rank": ",".join(rk), "n_states": len(gst), "tx_rank": rk.index("TX") + 1 if "TX" in rk else None, "missing": ",".join(s_ for s_ in STATES if s_ not in gst)})
    A["q359"]["sentence"] = (f"Wyoming's: " if rk[0] == "WY" else f"{NAME[rk[0]]}'s: ") + (f"in {yg} {NAME[rk[0]]} sold {gp[rk[0]]:.0f} gallons of gasoline for each person who lives there, then {NAME[rk[1]]} ({gp[rk[1]]:.0f}) "
                             f"and {NAME[rk[2]]} ({gp[rk[2]]:.0f}); the least {NAME[rk[-1]]} ({gp[rk[-1]]:.0f}) and {NAME[rk[-2]]} ({gp[rk[-2]]:.0f}). The US {f['gal_person_us']:.0f}; Texas ranked {g['tx_rank']}.")

    # ---------------- q360: electricity in city buses
    T22 = "ntd_transit_energy_annual"
    nt = read(T22, usecols=["entity", "variable", "ts_utc", "value", "x_mode", "x_agency"])
    yb = nt.ts_utc.max()[:4]
    bus = nt[(nt.x_mode == "MB") & nt.ts_utc.str.startswith(yb)]
    rows = []; spec = []
    for v in ("diesel", "biodiesel", "gasoline", "cng_gal_equivalent", "electric_battery", "hydrogen"):
        for r in bus[bus.variable == v].itertuples():
            rows.append(row(T22, r.entity, v, r.ts_utc, r.value, v, r.x_agency))
        if (bus.variable == v).any():
            spec += [["sum", v, v], ["count", f"n_{v}", v]]
    ag = bus[(bus.variable == "electric_battery") & (bus.value > 0)].x_agency.nunique(); aa = bus.x_agency.nunique()
    f = answer("q360", "How much of the energy America's city buses use is electricity?", "", spec, rows, [T22],
               f"FTA, National Transit Database, report year {yb}: fuel and energy each agency's buses (mode MB) used: diesel, biodiesel and gasoline in gallons, CNG in gallon equivalents, "
               "battery electricity in MWh. Refused in part: no table of the warehouse holds the energy in a gallon of diesel, so the electricity's share of all the energy is not computed here; "
               "the gallons and MWh are given apart. Full reporters only, mostly the larger agencies.")
    g = A["q360"]["figures"]; g.update({"agencies_with_battery": ag, "agencies": aa, "year": yb, "refused_part": "the share of energy"})
    A["q360"]["sentence"] = (f"A small part: in {yb} the buses of {ag} of the {aa} transit agencies reporting used battery electricity, {f.get('electric_battery', 0) / 1e3:,.0f} thousand MWh in all, "
                             f"while the buses burned {f['diesel'] / 1e6:,.0f} million gallons of diesel and {f.get('cng_gal_equivalent', 0) / 1e6:,.0f} million gallon equivalents of natural gas. "
                             "The share of all the energy is refused: no table holds a gallon's energy.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_t.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersT.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
