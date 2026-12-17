"""Chain 920, Part BL, route 1: answer the twenty questions of questions_bl.md (q1221 to q1240) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1221.csv to q1240.csv,
their .py and .do files, and answersBL.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bl.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1221, 1241)]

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
    def order(dct, high=True):
        return sorted(dct, key=lambda k: (-dct[k], k) if high else (dct[k], k))

    # ================= BL1. Winter, the holidays and the home
    # ---------------- q1221
    T = "eia_heating_fuel_prices_weekly"
    d = read(T, usecols=SER); d = d[(d.entity == "eia_heating_price:W_EPLLPA_PRS_NUS_DPG") & (d.variable == "residential_price") & (d.ts_utc.str[5:7] == "10")].copy()
    d["day"] = d.ts_utc.str[:10]; d["y"] = d.day.str[:4]; d["gap"] = (d.day.str[8:10].astype(int) - 19).abs()
    d = d.sort_values(["y", "gap", "day"]).drop_duplicates("y")
    p = dict(zip(d.y, d.value.astype(float))); wk = dict(zip(d.y, d.day))
    rows = [row(T, r.entity, "residential_price", r.ts_utc, r.value, "US propane, residential price (USD a gallon), the October week nearest the 19th", r.day) for r in d.itertuples()]
    f = answer("q1221", "How much did a gallon of propane cost America's homes in the week of 19 October 2026, against the same week of each year since 2012?", "", [], rows, [T],
               "EIA's weekly heating fuel price survey, US residential propane (series W_EPLLPA_PRS_NUS_DPG), USD a gallon, taxes included as EIA collects them; the survey runs "
               "in the heating season only, from October, so each year's week is the October week nearest the 19th. Prices are not adjusted for inflation.")
    for y in sorted(p):
        set_("q1221", f, f"propane_{y}", p[y]); set_("q1221", f, f"week_{y}", wk[y])
    o = order(p, False)
    set_("q1221", f, "years", len(p)); set_("q1221", f, "rank_2026_cheap", o.index("2026") + 1); set_("q1221", f, "cheapest_year", o[0])
    set_("q1221", f, "dearest_year", o[-1]); set_("q1221", f, "change_vs_2025_pct", pc(p["2026"], p["2025"])); set_("q1221", f, "change_vs_2022_pct", pc(p["2026"], p["2022"]))
    A["q1221"]["sentence"] = (f"In the week of 19 October 2026 a gallon of propane cost America's homes ${p['2026']:.2f}, {f['change_vs_2025_pct']:.1f}% more than in the same week of "
                              f"2025 (${p['2025']:.2f}). Of the {len(p)} years from 2012 it was the {len(p) + 1 - f['rank_2026_cheap']}nd dearest, two tenths of a cent below {o[-1]} (${p[o[-1]]:.3f} against ${p['2026']:.3f}); "
                              f"the cheapest was {o[0]} (${p[o[0]]:.2f}). Prices are not adjusted for inflation.")
    assert f["rank_2026_cheap"] == len(p) - 1 and round(1000 * (p[o[-1]] - p["2026"])) == 2

    # ---------------- q1222
    T = "eia930_all_generation"
    d = read(T, usecols=SER); d = d[(d.entity == "eia930:US48") & d.variable.isin(["net_generation_wind_mw", "net_generation_mw"]) & d.ts_utc.str[:10].between("2026-12-01", "2026-12-13")].copy()
    d["value"] = num(d.value); d = d.dropna(subset=["value"])
    w = d.pivot_table(index="ts_utc", columns="variable", values="value", aggfunc="sum").dropna()
    w = w[w.net_generation_mw > 0]; w["share"] = 100 * w.net_generation_wind_mw / w.net_generation_mw
    sh = dict(w.share); hi, lo = first_max(sh), first_min(sh)
    rows = [row(T, "eia930:US48", v, hi, w.loc[hi, v], f"lower 48, {v} in the hour of wind's largest share", hi) for v in ("net_generation_wind_mw", "net_generation_mw")]
    rows += [row(T, "eia930:US48", v, lo, w.loc[lo, v], f"lower 48, {v} in the hour of wind's smallest share", lo) for v in ("net_generation_wind_mw", "net_generation_mw")]
    f = answer("q1222", "In which hour from 1 to 13 December 2026 did wind make its largest share of the lower 48's electricity, and how large was that share?", "", [], rows, [T],
               "EIA-930 hourly net generation, the lower 48 (US48), wind over all net generation, each UTC hour from 1 December 00:00 to 13 December 23:00 UTC; hours are "
               "interval starts. EIA-930's hourly figures are early and are revised.")
    set_("q1222", f, "hours", len(sh)); set_("q1222", f, "max_hour", hi); set_("q1222", f, "max_share", sh[hi]); set_("q1222", f, "max_wind_mw", float(w.loc[hi, "net_generation_wind_mw"]))
    set_("q1222", f, "max_total_mw", float(w.loc[hi, "net_generation_mw"])); set_("q1222", f, "min_hour", lo); set_("q1222", f, "min_share", sh[lo])
    set_("q1222", f, "mean_share", float(100 * w.net_generation_wind_mw.sum() / w.net_generation_mw.sum())); set_("q1222", f, "hours_above_20", int((w.share >= 20).sum()))
    A["q1222"]["sentence"] = (f"Wind made its largest share of the lower 48's electricity in the hour from 07:00 UTC on 12 December 2026 (2 a.m. in New York): {sh[hi]:.1f}%, "
                              f"{f['max_wind_mw'] / 1000:,.1f} GW of {f['max_total_mw'] / 1000:,.1f} GW. Over the 13 days it made {f['mean_share']:.1f}%, and its smallest hourly "
                              f"share was {sh[lo]:.1f}% (22:00 UTC on 8 December); it passed 20% in {f['hours_above_20']} of {len(sh)} hours.")
    assert hi == "2026-12-12T07:00:00Z" and lo == "2026-12-08T22:00:00Z"

    # ---------------- q1223
    T = "desnz_uk_electricity_quarterly"
    d = read(T, usecols=SER); d = d[(d.entity == "desnz_et51:all_generating_companies:total_all_generating_companies") & d.ts_utc.str[:7].isin(["2016-01", "2026-01"])]
    v = {(r.variable, r.ts_utc[:4]): float(r.value) for r in d.itertuples()}
    f = answer("q1223", "How much electricity did Britain's homes use in January to March 2026, against the same quarter of 2016?",
               "Refused: Energy Trends Table 5.1, the ERW's quarterly UK electricity table, holds electricity generated and supplied by fuel, not what homes used, so homes' use "
               f"cannot be said from it. All the UK's electricity supplied in January to March 2026 was {v[('supplied', '2026')] / 1e6:.1f} TWh, against "
               f"{v[('supplied', '2016')] / 1e6:.1f} TWh in the same quarter of 2016.", [], [], [T], "", status="refused")
    set_("q1223", f, "homes_held", False)
    for (var, y), x in sorted(v.items()):
        set_("q1223", f, f"{var}_q1_{y}", x)
    set_("q1223", f, "supplied_change_pct", pc(v[("supplied", "2026")], v[("supplied", "2016")]))

    # ---------------- q1224
    T = "eia861m_utility_sales_monthly"
    parts = []
    for c_ in read(T, usecols=SER + ["node"], chunks=True):
        parts.append(c_[(c_.variable == "commercial_sales") & (c_.ts_utc.str[5:7] <= "07")])
    dall = pd.concat(parts); dall["u"] = dall.entity.str.split(":").str[1]; dall["y"] = dall.ts_utc.str[:4]; dall["value"] = dall.value.astype(float)
    d = dall[dall.y.isin(["2019", "2026"])]
    s = d.groupby(["u", "y"]).value.sum().unstack().dropna(); nm = d.groupby("u").node.last()
    sy = dall.groupby(["u", "y"]).value.sum()
    gain = dict(s["2026"] - s["2019"]); o = order(gain)
    rows = [row(T, f"eia861m:{u}:*", "commercial_sales", f"{y}-01-01T00:00:00Z", s.loc[u, y], f"{nm[u]}: commercial sales, January to July, all its states (MWh)", f"{u} {y}")
            for u in o[:5] for y in ("2019", "2026")]
    yrs = sorted(dall.y.unique())
    rows += [row(T, f"eia861m:{u}:*", "commercial_sales", f"{y}-01-01T00:00:00Z", sy[(u, y)], f"{nm[u]}: commercial sales, January to July, all its states (MWh)", f"{u} {y}")
             for u in o[:5] for y in yrs if y not in ("2019", "2026") and (u, y) in sy.index]
    f = answer("q1224", "Which American utility's sales to businesses grew the most from January to July 2019 to the same months of 2026?", "", [], rows, [T],
               "Form EIA-861M, each sampled utility's commercial sales (EIA's commercial sector: businesses, offices, stores and the like, not factories), MWh, summed over its "
               "states and over January to July; utilities in the sample in both years. EIA's 2026 months are early figures. The table does not say who the new customers are.")
    for i, u in enumerate(o[:5]):
        set_("q1224", f, f"rank{i + 1}", u); set_("q1224", f, f"rank{i + 1}_name", nm[u]); set_("q1224", f, f"rank{i + 1}_mwh_2019", float(s.loc[u, "2019"]))
        set_("q1224", f, f"rank{i + 1}_mwh_2026", float(s.loc[u, "2026"])); set_("q1224", f, f"rank{i + 1}_gain_mwh", gain[u]); set_("q1224", f, f"rank{i + 1}_gain_pct", pc(s.loc[u, "2026"], s.loc[u, "2019"]))
    set_("q1224", f, "utilities_both", len(s)); set_("q1224", f, "top_fall", o[-1]); set_("q1224", f, "top_fall_mwh", gain[o[-1]])
    set_("q1224", f, "all_2019", float(s["2019"].sum())); set_("q1224", f, "all_2026", float(s["2026"].sum()))
    for y in yrs:
        if (o[0], y) in sy.index:
            set_("q1224", f, f"rank1_mwh_{y}", float(sy[(o[0], y)]))
    A["q1224"]["sentence"] = (f"Virginia Electric & Power sold {s.loc[o[0], '2026'] / 1e6:.1f} TWh to businesses from January to July 2026, "
                              f"{gain[o[0]] / 1e6:.1f} TWh ({f['rank1_gain_pct']:.0f}%) more than in the same months of 2019: the largest rise of {len(s)} utilities. Next came Arizona "
                              f"Public Service ({gain[o[1]] / 1e6:.1f} TWh more, {f['rank2_gain_pct']:.0f}%) and Florida Power & Light ({gain[o[2]] / 1e6:.1f} TWh, "
                              f"{f['rank3_gain_pct']:.0f}%).")
    assert o[:3] == ["19876", "803", "6452"]

    # ---------------- q1225
    T = "ercot_storage_dam_awards_monthly"
    d = read(T, usecols=SER); d = d[(d.entity == "ercot:esr_fleet") & d.variable.isin(["energy_sold_mwh", "days_held", "mw"])].copy(); d["m"] = d.ts_utc.str[:7]
    v = {k: dict(zip(x.m, x.value.astype(float))) for k, x in d.groupby("variable")}
    ms = [m for m in sorted(v["energy_sold_mwh"]) if "2025-12" <= m <= "2026-08"]; e = {m: v["energy_sold_mwh"][m] for m in ms}; pd_ = {m: e[m] / v["days_held"][m] for m in ms}
    rows = [row(T, "ercot:esr_fleet", "energy_sold_mwh", f"{m}-01T00:00:00Z", e[m], "ERCOT batteries, energy awarded to sell in the day-ahead market (MWh)", m) for m in ms]
    f = answer("q1225", "In which month from December 2025 to August 2026 did Texas's batteries sell the most energy a day ahead, and how much against December 2025?", "", [], rows, [T],
               "The ERW's monthly sums of ERCOT's 60-day day-ahead market disclosure, energy storage resources' awards to sell, MWh, the whole fleet. December 2025 holds 26 days "
               "(from 6 December), so the daily mean is given beside the totals. An award is energy sold a day ahead, not energy discharged.")
    for m in ms:
        set_("q1225", f, f"sold_mwh_{m}", e[m]); set_("q1225", f, f"days_{m}", v["days_held"][m]); set_("q1225", f, f"sold_per_day_{m}", pd_[m]); set_("q1225", f, f"mw_{m}", v["mw"][m])
    t, td = first_max(e), first_max(pd_)
    set_("q1225", f, "top_month", t); set_("q1225", f, "top_vs_dec_pct", pc(e[t], e["2025-12"])); set_("q1225", f, "top_day_month", td); set_("q1225", f, "top_day_vs_dec_pct", pc(pd_[td], pd_["2025-12"]))
    set_("q1225", f, "low_month", first_min(e))
    A["q1225"]["sentence"] = (f"Texas's batteries sold the most energy a day ahead in August 2026: {e[t] / 1000:,.0f} GWh, {pd_[t]:,.0f} MWh a day, {f['top_day_vs_dec_pct']:.0f}% more a day "
                              f"than in December 2025 ({pd_['2025-12']:,.0f} MWh a day over the 26 days held). The batteries' summed highest output (each one's highest HSL in the month) rose from "
                              f"{v['mw']['2025-12'] / 1000:.1f} GW to {v['mw']['2026-08'] / 1000:.1f} GW over the same months.")
    assert t == "2026-08" and td == "2026-08"

    # ================= BL2. Plants, outages and fuel
    # ---------------- q1226
    T = "eia_nuclear_outages_facility_daily"
    parts = []
    for c_ in read(T, usecols=SER, chunks=True):
        parts.append(c_[c_.variable.isin(["capacity", "outage"]) & c_.ts_utc.str[:4].isin(["2016", "2026"]) & (c_.ts_utc.str[5:10] <= "10-21")])
    d = pd.concat(parts); d["day"] = d.ts_utc.str[:10]; d["value"] = d.value.astype(float)
    w = d.pivot_table(index="day", columns="variable", values="value", aggfunc="sum"); w = w[w.capacity > 0]; w["share"] = 100 * w.outage / w.capacity
    rows = []
    f = answer("q1226", "On how many days of 2026, to 21 October, was a tenth or more of America's nuclear capacity out of service, against the same days of 2016?", "", [], rows, [T],
               "EIA's daily status of US nuclear outages (from the NRC's daily reactor status reports): each day the plants' outages summed over their capacity summed, MW; "
               "1 January to 21 October of each year. An outage is a planned refuelling as well as a fault; the table does not say which.")
    for y in ("2016", "2026"):
        x = w[w.index.str[:4] == y]; m = first_max(dict(x.share))
        set_("q1226", f, f"days_{y}", len(x)); set_("q1226", f, f"days_10pct_{y}", int((x.share >= 10).sum())); set_("q1226", f, f"mean_share_{y}", float(x.share.mean()))
        set_("q1226", f, f"max_day_{y}", m); set_("q1226", f, f"max_share_{y}", float(x.share[m])); set_("q1226", f, f"max_mw_{y}", float(x.outage[m]))
        set_("q1226", f, f"days_20pct_{y}", int((x.share >= 20).sum()))
        rows += [row(T, "eia_nuclear_outages:all", v_, f"{m}T00:00:00Z", x.loc[m, v_], f"US nuclear {v_}, all plants (MW), the day with the largest share out in {y}", m) for v_ in ("capacity", "outage")]
    A["q1226"]["sentence"] = (f"A tenth or more of America's nuclear capacity was out of service on {f['days_10pct_2026']} of the {f['days_2026']} days held in 2026 to 21 October, "
                              f"against {f['days_10pct_2016']} of {f['days_2016']} in the same days of 2016. A fifth or more was out on {f['days_20pct_2026']} days, against "
                              f"{f['days_20pct_2016']}; the most was {f['max_share_2026']:.1f} % on 20 April 2026 ({f['max_mw_2026'] / 1000:.1f} GW).").replace(" %", "%")

    # ---------------- q1227
    T = "eia860m_retired_generators_all"
    d = read(T, usecols=["entity_id", "name", "state", "technology", "capacity_mw", "retirement_date", "operating_year", "operating_month"])
    d = d[d.retirement_date.astype(str).str[:4] == "2025"].copy(); d["oy"] = num(d.operating_year); d = d[d.oy.notna() & (d.oy != 0)]
    d["om"] = num(d.operating_month).fillna(0).astype(int); d["oy"] = d.oy.astype(int); d = d.sort_values(["oy", "om", "entity_id"])
    o = d.iloc[0]
    rows = [row(T, o.entity_id, "capacity_mw", f"{o.retirement_date}T00:00:00Z", o.capacity_mw, f"{o['name']}, {o.technology}, {o.state}: in service {o.oy}, retired {o.retirement_date[:7]} (MW)", o.entity_id)]
    f = answer("q1227", "What was the oldest generator America retired in 2025, and how many years had it run?", "", [], rows, [T],
               "EIA-860M (August 2026 vintage), generators retired, by the month EIA gives as the retirement date; the oldest by the year it entered service (then the month). "
               "Years run are the retirement year less the first year of service; the table does not say whether a unit ran every year.")
    set_("q1227", f, "oldest_id", o.entity_id); set_("q1227", f, "oldest_name", o["name"]); set_("q1227", f, "oldest_operating_year", int(o.oy)); set_("q1227", f, "oldest_state", o.state)
    set_("q1227", f, "oldest_technology", o.technology); set_("q1227", f, "oldest_mw", float(o.capacity_mw)); set_("q1227", f, "oldest_retired", o.retirement_date[:7])
    set_("q1227", f, "oldest_years_run", 2025 - int(o.oy)); set_("q1227", f, "retired_2025", len(d))
    set_("q1227", f, "same_year_as_oldest", int((d.oy == o.oy).sum())); set_("q1227", f, "before_1960", int((d.oy < 1960).sum()))
    set_("q1227", f, "mw_2025", float(d.capacity_mw.astype(float).sum())); set_("q1227", f, "median_operating_year", float(d.oy.median()))
    A["q1227"]["sentence"] = (f"The oldest generator America retired in 2025 was unit 3 of Gaston Shoals, a {o.capacity_mw:.1f} MW hydroelectric unit in South Carolina that entered "
                              f"service in {o.oy} and was retired in July 2025, {2025 - o.oy} years later. It was one of {len(d)} generators retired in 2025 "
                              f"({f['mw_2025'] / 1000:,.1f} GW); {f['before_1960']} of them had entered service before 1960.")
    assert o.entity_id == "eia860:3258:3" and o["name"] == "Gaston Shoals" and o.state == "SC"

    # ---------------- q1228
    T = "doe_oe417_events"
    d = read(T, usecols=["event_id", "event_date", "event_type", "x_customers_affected", "x_area_affected", "x_alert_criteria"]); d["y"] = d.event_date.astype(str).str[:4]; d = d[d.y.isin(["2016", "2025"])].copy()
    d["c"] = num(d.x_customers_affected).fillna(0)
    rows = []
    f = answer("q1228", "Which kind of event cut power to the most American customers in 2025, against 2016?", "", [], rows, [T],
               "DOE's electric emergency incident and disturbance reports (Form OE-417), customers affected as each report gives them, summed by the first event type the report "
               "lists. DOE's names for the types changed between 2016 and 2025; a report counts its customers once, and one event can be reported more than once.")
    for y in ("2016", "2025"):
        x = d[d.y == y]; s = x[x.c != 0].groupby("event_type").c.sum(); o = order(dict(s))
        set_("q1228", f, f"reports_{y}", len(x)); set_("q1228", f, f"customers_all_{y}", float(s.sum()))
        for i, t in enumerate(o[:3]):
            set_("q1228", f, f"rank{i + 1}_{y}", t); set_("q1228", f, f"rank{i + 1}_customers_{y}", float(s[t]))
            rows.append(row(T, f"oe417:{y}:{t}", "customers_affected", f"{y}-01-01T00:00:00Z", s[t], f"customers affected, reports of {y} whose first type is {t}", f"{y} {t}"))
        set_("q1228", f, f"top_share_{y}", float(100 * s[o[0]] / s.sum()))
        for t in o[3:]:
            set_("q1228", f, f"customers_{y}_{t}", float(s[t]))
            rows.append(row(T, f"oe417:{y}:{t}", "customers_affected", f"{y}-01-01T00:00:00Z", s[t], f"customers affected, reports of {y} whose first type is {t}", f"{y} {t}"))
    x = d[(d.y == "2025") & (d.c != 0)].copy(); x["m"] = x.event_date.astype(str).str[:7]
    for t in ("weather_or_natural_disaster", "physical_attack"):
        mm = x[x.event_type == t].groupby("m").c.sum()
        for m in [f"2025-{k:02d}" for k in range(1, 13)]:
            v_ = float(mm.get(m, 0.0))
            set_("q1228", f, f"month_{t}_{m}", v_)
            rows.append(row(T, f"oe417:2025:{t}", "customers_affected_month", f"{m}-01T00:00:00Z", v_, f"customers affected a month, reports of 2025 whose first type is {t} (0: none)", f"{t} {m}"))
    pa = x[x.event_type == "physical_attack"].sort_values(["c", "event_date"], ascending=[False, True])
    for r in pa.itertuples():
        rows.append(row(T, f"oe417:{r.event_id}", "customers_affected_report", f"{str(r.event_date)[:10]}T00:00:00Z", r.c,
                        f"a 2025 report whose first type is physical_attack: {r.x_area_affected}; DOE's criterion: {r.x_alert_criteria}", str(r.event_date)[:10]))
    set_("q1228", f, "attack_reports_with_customers_2025", len(pa)); set_("q1228", f, "attack_top3_2025", float(pa.c.iloc[:3].sum()))
    set_("q1228", f, "attack_reports_2025", int((d[d.y == "2025"].event_type == "physical_attack").sum()))
    A["q1228"]["sentence"] = (f"Weather and natural disasters cut power to the most American customers in 2025 in DOE's emergency reports: {f['rank1_customers_2025'] / 1e6:.2f} million, "
                              f"{f['top_share_2025']:.0f}% of the {f['customers_all_2025'] / 1e6:.2f} million in all {f['reports_2025']} reports. Physical attacks came second "
                              f"({f['rank2_customers_2025'] / 1e3:,.0f} thousand). In 2016 severe weather came first too, with {f['rank1_customers_2016'] / 1e6:.2f} million, "
                              f"{f['top_share_2016']:.0f}% of {f['customers_all_2016'] / 1e6:.2f} million in {f['reports_2016']} reports.")
    assert f["rank1_2025"] == "weather_or_natural_disaster" and f["rank2_2025"] == "physical_attack" and f["rank1_2016"] == "severe_weather"

    # ---------------- q1229
    T = "eia_wood_pellets_monthly"
    d = read(T, usecols=SER); d = d[(d.variable == "export_price") & d.ts_utc.str[:4].isin(["2016", "2026"]) & (d.ts_utc.str[5:7] <= "05")].copy(); d["y"] = d.ts_utc.str[:4]
    g = d.groupby("y").value.agg(["mean", "count"])
    f = answer("q1229", "How much of the wood pellets America made from January to May 2026 was sold abroad, against the same months of 2016?",
               "Refused: the ERW's copy of EIA's densified biomass survey takes prices, plants and employees, not EIA's tonnages, so how much of America's wood pellets was sold "
               f"abroad cannot be said from it. The export price averaged ${g.loc['2026', 'mean']:.2f} a short ton from January to May 2026, against "
               f"${g.loc['2016', 'mean']:.2f} in the same months of 2016.", [], [], [T], "", status="refused")
    set_("q1229", f, "tonnage_held", False)
    for y in ("2016", "2026"):
        set_("q1229", f, f"export_price_mean_{y}", float(g.loc[y, "mean"])); set_("q1229", f, f"export_price_months_{y}", int(g.loc[y, "count"]))

    # ---------------- q1230
    T = "eia_annual_generation_ba"
    d = read(T, usecols=SER); d = d[(d.variable == "net_generation_mwh") & (d.entity != "eia923:none")].copy(); d["b"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    w = d.pivot_table(index="b", columns="y", values="value", aggfunc="sum")[["2023", "2025"]].dropna(); ch = dict(w["2025"] - w["2023"])
    fell = {b: x for b, x in ch.items() if x < 0}; o = order(fell, False)
    rows = [row(T, f"eia923:{b}", "net_generation_mwh", f"{y}-01-01T00:00:00Z", w.loc[b, y], f"{b}: net generation (MWh)", f"{b} {y}") for b in o for y in ("2023", "2025")]
    f = answer("q1230", "Which of America's balancing areas made less electricity in 2025 than in 2023, and by how much?", "", [], rows, [T],
               "The ERW's sums of Form EIA-923's plant rows by their balancing authority code, net generation, MWh (2025 is EIA's final data); plants with no code left out. "
               "Generation in an area is not its use: an area that makes less can buy more from its neighbours.")
    set_("q1230", f, "bas_both", len(w)); set_("q1230", f, "bas_fell", len(fell))
    for i, b in enumerate(o[:5]):
        set_("q1230", f, f"fall{i + 1}", b); set_("q1230", f, f"fall{i + 1}_mwh", fell[b]); set_("q1230", f, f"fall{i + 1}_pct", pc(w.loc[b, "2025"], w.loc[b, "2023"]))
        set_("q1230", f, f"fall{i + 1}_2023", float(w.loc[b, "2023"]))
    gr = order(ch); set_("q1230", f, "rise1", gr[0]); set_("q1230", f, "rise1_mwh", ch[gr[0]]); set_("q1230", f, "sum_fall_mwh", float(sum(fell.values())))
    A["q1230"]["sentence"] = (f"{len(fell)} of {len(w)} American balancing areas made less electricity in 2025 than in 2023. The California ISO fell most, by "
                              f"{-fell[o[0]] / 1e6:.1f} TWh ({-f['fall1_pct']:.1f}%), then WAPA's Lower Colorado area ({-fell[o[1]] / 1e6:.1f} TWh, {-f['fall2_pct']:.1f}%) and "
                              f"Puget Sound Energy ({-fell[o[2]] / 1e6:.1f} TWh, {-f['fall3_pct']:.1f}%). PJM rose most, by {ch[gr[0]] / 1e6:.1f} TWh.")
    assert o[:3] == ["CISO", "WALC", "PSEI"] and gr[0] == "PJM"

    # ================= BL3. Data, money and trade
    # ---------------- q1231
    T = "large_load_public"
    d = read(T, usecols=["row_kind", "mw", "state", "parties", "event_date"]); d = d[(d.row_kind == "mw") & num(d.mw).notna() & (num(d.mw) != 0)].copy()
    d["state"] = d.state.fillna("").astype(str); d["mw"] = num(d.mw)
    cnt = d.groupby("state").size(); mx = d.groupby(["state", "parties"]).mw.max().groupby("state").agg(["sum", "count"])
    single = {s: int(c) for s, c in cnt.items() if s and "," not in s}; o = order(single)
    rows = [row(T, f"llpub:{s}", "mw", "2026-09-30T00:00:00Z", mx.loc[s, "sum"], f"{s}: each entity's largest stated figure, summed (MW)", s) for s in o[:3]]
    f = answer("q1231", "Which state had the most very large new loads, such as data centres, made public from May 2024 to September 2026, and how many megawatts did they ask for?", "", [], rows, [T],
               "The ERW's public large-load statements: one row a megawatt figure a public document states (utilities', grid operators' and regulators' filings, SEC filings), "
               "May 2024 to September 2026, by the state the row names; rows naming several states apart. A statement is often a queue or a forecast, not one load; the same load "
               "can be stated by more than one entity, so each entity's largest figure is summed, and that sum is what was asked of grids, not what will be built.")
    for i, s in enumerate(o[:3]):
        set_("q1231", f, f"rank{i + 1}", s); set_("q1231", f, f"rank{i + 1}_statements", single[s]); set_("q1231", f, f"rank{i + 1}_entities", int(mx.loc[s, "count"]))
        set_("q1231", f, f"rank{i + 1}_mw", float(mx.loc[s, "sum"]))
    set_("q1231", f, "statements_mw", int(cnt.sum())); set_("q1231", f, "states_single", len(single)); set_("q1231", f, "multi_state_statements", int(sum(c for s, c in cnt.items() if "," in s)))
    tx = d[d.state == o[0]].mw
    set_("q1231", f, "rank1_max_statement_mw", float(tx.max())); set_("q1231", f, "rank1_median_statement_mw", float(tx.median()))
    om = order({s: float(mx.loc[s, "sum"]) for s in single}); set_("q1231", f, "top_mw_state", om[0]); set_("q1231", f, "top_mw", float(mx.loc[om[0], "sum"]))
    A["q1231"]["sentence"] = (f"Texas had the most: {single['TX']} of the {f['statements_mw']} public megawatt statements on very large loads from May 2024 to September 2026, from "
                              f"{f['rank1_entities']} entities, against {single[o[1]]} for California and {single[o[2]]} for Georgia. Its largest single figure was "
                              f"{f['rank1_max_statement_mw'] / 1000:,.0f} GW, and the middle one {f['rank1_median_statement_mw'] / 1000:,.0f} GW. These are requests and queues, "
                              f"not loads that will be built.")
    assert o[:3] == ["TX", "CA", "GA"]

    # ---------------- q1232
    T = "eurostat_nonhousehold_bands_annual"
    d = read(T, usecols=SER + ["x_geo_code", "x_nrg_cons"]); d = d[d.x_nrg_cons == "MWH_LT20"]
    f = answer("q1232", "In which EU country did the smallest businesses pay the most for electricity in 2025, against 2021?",
               "Refused: the ERW's copy of Eurostat's non-household consumption bands (nrg_pc_205_v) gives each band's share of non-household consumption, not prices, so what the "
               "smallest businesses paid cannot be said from it.", [], [], [T], "", status="refused")
    set_("q1232", f, "prices_held", False); set_("q1232", f, "eu_aggregate_held", bool((d.x_geo_code == "EU27_2020").any()))
    set_("q1232", f, "countries_smallest_band_2025", int(d[d.ts_utc.str[:4] == "2025"].x_geo_code.nunique()))

    # ---------------- q1233
    T = "eia_coal_trade_price_annual"
    d = read(T, usecols=SER); p_ = d.entity.str.split(":"); d = d[(p_.str[1] == "Exports")].copy(); d["c"] = d.entity.str.split(":").str[3]; d["y"] = d.ts_utc.str[:4]
    f = answer("q1233", "Which country bought the most American coal in 2025, against 2015?",
               "Refused: the ERW's copy of EIA's coal trade data takes the price by country, not the tonnage (EIA's sales in short tons are not taken), so which country bought the "
               "most cannot be said from it.", [], [], [T], "", status="refused")
    set_("q1233", f, "tonnage_held", False)
    for y in ("2015", "2025"):
        set_("q1233", f, f"countries_priced_{y}", int(d[d.y == y].c.nunique()))

    # ---------------- q1234
    T = "statcan_power_disposition_annual"
    d = read(T, usecols=SER); d = d[d.entity == "statcan_pd:ca"]; d = d.assign(y=d.ts_utc.str[:4])
    e = dict(zip(*d[d.variable == "total_exports_of_electricity_to_the_united_states"][["y", "value"]].values.T)); e = {k: float(x) for k, x in e.items()}
    im = dict(zip(*d[d.variable == "total_imports_of_electricity_from_the_united_states"][["y", "value"]].values.T)); im = {k: float(x) for k, x in im.items()}
    rows = [row(T, "statcan_pd:ca", "total_exports_of_electricity_to_the_united_states", f"{y}-01-01T00:00:00Z", e[y], "Canada's exports of electricity to the United States (MWh)", y) for y in sorted(e)]
    rows += [row(T, "statcan_pd:ca", "total_imports_of_electricity_from_the_united_states", f"{y}-01-01T00:00:00Z", im[y], "Canada's imports of electricity from the United States (MWh)", y) for y in sorted(im)]
    f = answer("q1234", "How much electricity did Canada sell abroad in 2025, against the year it sold the most?", "", [], rows, [T],
               "Statistics Canada table 25-10-0021-01, electric utilities and industry, Canada's total exports of electricity to the United States (its only foreign buyer in the "
               "table), MWh, 2005 to 2025; imports beside. The table does not give the reason a year's exports moved.")
    for y in sorted(e):
        set_("q1234", f, f"exports_{y}", e[y])
    for y in sorted(im):
        set_("q1234", f, f"imports_{y}", im[y])
    mxy = first_max(e)
    set_("q1234", f, "max_year", mxy); set_("q1234", f, "min_year", first_min(e)); set_("q1234", f, "vs_max_pct", pc(e["2025"], e[mxy]))
    set_("q1234", f, "net_2025", e["2025"] - im["2025"]); set_("q1234", f, "years_imports_above", sum(1 for y in e if y in im and im[y] > e[y]))
    A["q1234"]["sentence"] = (f"Canada sold {e['2025'] / 1e6:.1f} TWh of electricity to the United States in 2025, {-f['vs_max_pct']:.0f}% less than in {mxy}, its most "
                              f"({e[mxy] / 1e6:.1f} TWh), and the least of any year from 2005. It bought {im['2025'] / 1e6:.1f} TWh back, so its net sales were "
                              f"{f['net_2025'] / 1e6:.1f} TWh. Exports fell in each of the last two years, from {e['2023'] / 1e6:.1f} TWh in 2023.")
    assert mxy == "2016" and first_min(e) == "2025" and e["2024"] < e["2023"]

    # ---------------- q1235
    T = "statcan_generation_class_annual"
    d = read(T, usecols=SER); p_ = d.entity.str.split(":"); d = d[(p_.str[2] == "all") & d.variable.isin(["wind_power_turbine", "total_all_types_of_electricity_generation"])].copy()
    d["a"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]; d["value"] = d.value.astype(float)
    ca = d[d.a == "ca"].pivot_table(index="y", columns="variable", values="value", aggfunc="sum")
    w = dict(ca.wind_power_turbine.dropna()); t = dict(ca.total_all_types_of_electricity_generation)
    rows = [row(T, "statcan_gc:ca:all", v_, f"{y}-01-01T00:00:00Z", ca.loc[y, v_], f"Canada, all producers: {v_} (MWh)", y) for y in ("2005", "2025") for v_ in ("wind_power_turbine", "total_all_types_of_electricity_generation")]
    f = answer("q1235", "How much of Canada's electricity came from the wind in 2025, against 2005?", "", [], rows, [T],
               "Statistics Canada table 25-10-0020-01, generation by all classes of producer, wind turbines over all types of generation, MWh.")
    for y in sorted(w):
        set_("q1235", f, f"wind_share_{y}", 100 * w[y] / t[y]); set_("q1235", f, f"wind_mwh_{y}", w[y])
    pw = d[(d.a != "ca") & (d.variable == "wind_power_turbine") & (d.y == "2025")]; pv = dict(zip(pw.a, pw.value)); tp = first_max(pv)
    set_("q1235", f, "top_province", tp); set_("q1235", f, "top_province_mwh", pv[tp]); set_("q1235", f, "top_province_share_of_ca", 100 * pv[tp] / w["2025"])
    A["q1235"]["sentence"] = (f"Wind made {f['wind_share_2025']:.1f}% of Canada's electricity in 2025, {w['2025'] / 1e6:.1f} TWh, against {f['wind_share_2005']:.2f}% "
                              f"({w['2005'] / 1e6:.2f} TWh) in 2005. Ontario made the most, {pv[tp] / 1e6:.1f} TWh, {f['top_province_share_of_ca']:.0f}% of the country's wind.")
    assert tp == "on"

    # ================= BL4. Abroad
    # ---------------- q1236
    T = "desnz_uk_nations_electricity_annual"
    d = read(T, usecols=SER + ["node"]); d = d[d.entity.str.startswith("desnz:scotland:transfer_to_") | (d.entity == "desnz:scotland:consumption_total")].copy()
    d["k"] = d.entity.str.split(":").str[2]; d["y"] = d.ts_utc.str[:4]
    v = {k: dict(zip(x.y, x.value.astype(float))) for k, x in d.groupby("k")}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, r.node, f"{r.k} {r.y}") for r in d[d.y.isin(["2010", "2020", "2025"])].itertuples()]
    f = answer("q1236", "How much electricity did Scotland send to the rest of the UK in 2025, against 2010?", "", [], rows, [T],
               "DESNZ's electricity generation and supply in Scotland, Wales, Northern Ireland and England: electricity transferred from Scotland to England net of what came "
               "back, and to Northern Ireland, MWh (GWh times 1,000); Scotland's total consumption beside. 2025's figures are DESNZ's first.")
    for k in sorted(v):
        for y in ("2010", "2025"):
            if y in v[k]:
                set_("q1236", f, f"{k}_{y}", v[k][y])
    en = v["transfer_to_england"]
    set_("q1236", f, "england_change_pct", pc(en["2025"], en["2010"])); set_("q1236", f, "england_max_year", first_max(en)); set_("q1236", f, "england_max", en[first_max(en)])
    set_("q1236", f, "england_over_consumption_2025", 100 * en["2025"] / v["consumption_total"]["2025"])
    A["q1236"]["sentence"] = (f"Scotland sent England {en['2025'] / 1e6:.1f} TWh of electricity more than it took back in 2025, {f['england_change_pct']:.0f}% more than in 2010 "
                              f"({en['2010'] / 1e6:.1f} TWh) and as much as {f['england_over_consumption_2025']:.0f}% of what Scotland itself used. It sent Northern Ireland "
                              f"{v['transfer_to_northern_ireland']['2025'] / 1e6:.1f} TWh. The most it sent England was {en['2020'] / 1e6:.1f} TWh, in 2020.")
    assert first_max(en) == "2020"

    # ---------------- q1237
    T = "desnz_regional_renewables_annual"
    d = read(T, usecols=SER); p_ = d.entity.str.split(":"); d = d[p_.str[2] == "solar"].copy(); d["r"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    v = {k: dict(zip(x.y, x.value.astype(float))) for k, x in d.groupby("r")}
    reg = {k: x["2025"] for k, x in v.items() if k not in ("uk", "england", "other_sites") and "2025" in x}; o = order(reg)
    rows = [row(T, f"desnz_re:{k}:solar", "generation", f"{y}-01-01T00:00:00Z", v[k][y], f"{k}: solar generation (MWh)", f"{k} {y}") for k in o[:3] + ["uk"] for y in ("2015", "2025")]
    f = answer("q1237", "Which part of Britain made the most electricity from the sun in 2025, against 2015?", "", [], rows, [T],
               "DESNZ's regional renewable statistics, solar photovoltaic generation by region (England's nine regions, Scotland, Wales and Northern Ireland; the UK includes Northern "
               "Ireland), MWh (GWh times 1,000). 2025 is DESNZ's first figure.")
    for i, k in enumerate(o[:3]):
        set_("q1237", f, f"rank{i + 1}", k); set_("q1237", f, f"rank{i + 1}_2025", reg[k]); set_("q1237", f, f"rank{i + 1}_2015", v[k].get("2015", -1))
    set_("q1237", f, "top_share_uk_2025", 100 * reg[o[0]] / v["uk"]["2025"]); set_("q1237", f, "uk_2025", v["uk"]["2025"]); set_("q1237", f, "uk_2015", v["uk"]["2015"])
    r15 = {k: x["2015"] for k, x in v.items() if k not in ("uk", "england", "other_sites") and "2015" in x}
    set_("q1237", f, "top_2015", first_max(r15)); set_("q1237", f, "regions", len(reg))
    A["q1237"]["sentence"] = (f"South West England made the most electricity from the sun in 2025, {reg[o[0]] / 1e6:.2f} TWh, {f['top_share_uk_2025']:.0f}% of the UK's "
                              f"{v['uk']['2025'] / 1e6:.1f} TWh; it led in 2015 too, with {v[o[0]]['2015'] / 1e6:.2f} TWh. The South East ({reg[o[1]] / 1e6:.2f} TWh) and the East "
                              f"of England ({reg[o[2]] / 1e6:.2f} TWh) came next, each more than twice its 2015 figure.")
    assert o[:3] == ["south_west", "south_east", "east_of_england"] and f["top_2015"] == "south_west" and all(reg[k] > 2 * v[k]["2015"] for k in o[1:3])

    # ---------------- q1238
    T = "epe_brazil_consumption_monthly"
    BR = {"ac": "N", "am": "N", "ap": "N", "pa": "N", "ro": "N", "rr": "N", "to": "N", "al": "NE", "ba": "NE", "ce": "NE", "ma": "NE", "pb": "NE", "pe": "NE", "pi": "NE",
          "rn": "NE", "se": "NE", "df": "CO", "go": "CO", "ms": "CO", "mt": "CO", "es": "SE", "mg": "SE", "rj": "SE", "sp": "SE", "pr": "S", "rs": "S", "sc": "S"}
    RN = {"N": "the North", "NE": "the Northeast", "CO": "the Centre-West", "SE": "the Southeast", "S": "the South"}
    d = read(T, usecols=SER); d = d[(d.variable == "consumption") & d.ts_utc.str[:4].isin(["2015", "2025"])].copy()
    d["st"] = d.entity.str.split(":").str[2]; d["r"] = d.st.map(BR); d["y"] = d.ts_utc.str[:4]; d["value"] = d.value.astype(float)
    assert d.r.notna().all()
    rg = d.pivot_table(index="r", columns="y", values="value", aggfunc="sum"); stt = d.pivot_table(index="st", columns="y", values="value", aggfunc="sum").dropna()
    rows = [row(T, f"epe:br:{k}", "consumption", f"{y}-01-01T00:00:00Z", rg.loc[k, y], f"{RN[k]}: consumption, all states, classes and sectors (MWh)", f"{k} {y}") for k in RN for y in ("2015", "2025")]
    f = answer("q1238", "Which Brazilian region used the most more electricity in 2025 than in 2015?", "", [], rows, [T],
               "EPE's Statistical Yearbook of Electricity, monthly consumption by state, captive and free markets and every sector, summed by Brazil's five regions (IBGE's "
               "grouping of the states), MWh. A rise in MWh and a rise in percent can point to different regions; both are given.")
    for k in ("N", "NE", "CO", "SE", "S"):
        set_("q1238", f, f"region_{k}_2015", float(rg.loc[k, "2015"])); set_("q1238", f, f"region_{k}_2025", float(rg.loc[k, "2025"])); set_("q1238", f, f"region_{k}_pct", pc(rg.loc[k, "2025"], rg.loc[k, "2015"]))
    ab = {k: float(rg.loc[k, "2025"] - rg.loc[k, "2015"]) for k in RN}; pp = {k: pc(rg.loc[k, "2025"], rg.loc[k, "2015"]) for k in RN}
    sg = dict(stt["2025"] - stt["2015"]); ts_ = first_max(sg)
    set_("q1238", f, "top_region_abs", first_max(ab)); set_("q1238", f, "top_region_pct", first_max(pp)); set_("q1238", f, "top_state_abs", ts_); set_("q1238", f, "top_state_abs_mwh", float(sg[ts_]))
    set_("q1238", f, "brazil_2015", float(rg["2015"].sum())); set_("q1238", f, "brazil_2025", float(rg["2025"].sum()))
    A["q1238"]["sentence"] = (f"Brazil's Southeast used {ab['SE'] / 1e6:.1f} TWh more electricity in 2025 than in 2015, the largest rise of the five regions, but only "
                              f"{pp['SE']:.1f}% more. The North rose fastest, {pp['N']:.1f}% ({ab['N'] / 1e6:.1f} TWh), with the Centre-West close behind ({pp['CO']:.1f}%). "
                              f"Brazil as a whole used {pc(f['brazil_2025'], f['brazil_2015']):.1f}% more.")
    assert first_max(ab) == "SE" and first_max(pp) == "N" and order(pp)[1] == "CO"

    # ---------------- q1239
    T = "cbs_netherlands_electricity_monthly"
    d = read(T, usecols=SER); d = d[d.variable.isin(["net_natural_gas", "net_production", "net_coal", "net_wind"]) & d.ts_utc.str[:4].isin(["2016", "2026"]) & (d.ts_utc.str[5:7] <= "07")].copy()
    d["y"] = d.ts_utc.str[:4]; s = d.groupby(["variable", "y"]).value.sum()
    rows = [row(T, "cbs:nl", v_, f"{y}-01-01T00:00:00Z", s[(v_, y)], f"the Netherlands: {v_}, January to July (MWh)", f"{v_} {y}") for v_ in ("net_natural_gas", "net_production") for y in ("2016", "2026")]
    f = answer("q1239", "How much of the Netherlands' electricity came from natural gas from January to July 2026, against the same months of 2016?", "", [], rows, [T],
               "Statistics Netherlands (CBS) table 84575NED, the electricity balance: net production from natural gas over all net production, MWh, January to July. 2026's "
               "months are provisional. Electricity made in the Netherlands, not imported.")
    for y in ("2016", "2026"):
        set_("q1239", f, f"gas_mwh_{y}", float(s[("net_natural_gas", y)])); set_("q1239", f, f"production_mwh_{y}", float(s[("net_production", y)]))
        set_("q1239", f, f"gas_share_{y}", float(100 * s[("net_natural_gas", y)] / s[("net_production", y)])); set_("q1239", f, f"coal_share_{y}", float(100 * s[("net_coal", y)] / s[("net_production", y)]))
        set_("q1239", f, f"wind_share_{y}", float(100 * s[("net_wind", y)] / s[("net_production", y)]))
    set_("q1239", f, "gas_change_pct", pc(s[("net_natural_gas", "2026")], s[("net_natural_gas", "2016")]))
    A["q1239"]["sentence"] = (f"Natural gas made {f['gas_share_2026']:.1f}% of the Netherlands' electricity from January to July 2026, against {f['gas_share_2016']:.1f}% in the same "
                              f"months of 2016, though gas plants made about as much as then ({f['gas_mwh_2026'] / 1e6:.1f} TWh against {f['gas_mwh_2016'] / 1e6:.1f} TWh): all "
                              f"production rose by {pc(f['production_mwh_2026'], f['production_mwh_2016']):.0f}%. Coal's share fell from {f['coal_share_2016']:.1f}% to "
                              f"{f['coal_share_2026']:.1f}%, and wind made {f['wind_share_2026']:.1f}%.")

    # ---------------- q1240
    T = "energy_charts_southeast_europe_daily"
    d = read(T, usecols=SER); d = d[(d.variable == "public_net_energy") & d.ts_utc.str[:4].isin(["2020", "2026"]) & (d.ts_utc.str[5:10] <= "10-22")].copy()
    p_ = d.entity.str.split(":"); d["c"] = p_.str[1]; d["t"] = p_.str[2]; d["y"] = d.ts_utc.str[:4]; d = d[~d.t.str.endswith("_consumption")]
    d["coal"] = d.t.isin(["fossil_brown_coal_lignite", "fossil_hard_coal"])
    a = d.groupby(["c", "y"]).value.sum(); cl = d[d.coal].groupby(["c", "y"]).value.sum()
    NM = {"bg": "Bulgaria", "gr": "Greece", "hu": "Hungary", "ro": "Romania"}
    rows = [row(T, f"energy_charts:{c}:coal", "public_net_energy", f"{y}-01-01T00:00:00Z", cl[(c, y)], f"{NM[c]}: lignite and hard coal, 1 January to 22 October (MWh)", f"{c} {y}") for c in NM for y in ("2020", "2026")]
    f = answer("q1240", "How much of southeast Europe's electricity came from coal from 1 January to 22 October 2026, against the same span of 2020?", "", [], rows, [T],
               "Energy-Charts (Fraunhofer ISE), public net electricity production by type, a UTC day, summed from 1 January to 22 October; coal is lignite and hard coal; storage's "
               "own consumption left out. Southeast Europe is the four countries the table holds: Bulgaria, Greece, Hungary and Romania. Days with a blank are not summed in "
               "Energy-Charts' days, so a few days of each span are missing for some types.")
    for c in NM:
        for y in ("2020", "2026"):
            set_("q1240", f, f"coal_share_{c}_{y}", float(100 * cl[(c, y)] / a[(c, y)])); set_("q1240", f, f"coal_mwh_{c}_{y}", float(cl[(c, y)]))
    for y in ("2020", "2026"):
        set_("q1240", f, f"coal_share_all_{y}", float(100 * cl.xs(y, level="y").sum() / a.xs(y, level="y").sum()))
    fall = {c: f[f"coal_share_{c}_2026"] - f[f"coal_share_{c}_2020"] for c in NM}; mf = first_min(fall)
    set_("q1240", f, "most_fall", mf); set_("q1240", f, "most_fall_pts", fall[mf])
    A["q1240"]["sentence"] = (f"Coal made {f['coal_share_all_2026']:.1f}% of the electricity of Bulgaria, Greece, Hungary and Romania from 1 January to 22 October 2026, about half "
                              f"its {f['coal_share_all_2020']:.1f}% in the same span of 2020. It fell most in Bulgaria, from {f['coal_share_bg_2020']:.1f}% to "
                              f"{f['coal_share_bg_2026']:.1f}%, and least in Romania ({f['coal_share_ro_2020']:.1f}% to {f['coal_share_ro_2026']:.1f}%).")
    assert mf == "bg" and order(fall)[0] == "ro"
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bl.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBL.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
