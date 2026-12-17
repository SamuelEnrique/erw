"""Chain 920, Part BM, route 1: answer the twenty questions of questions_bm.md (q1241 to q1260) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1241.csv to q1260.csv,
their .py and .do files, and answersBM.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bm.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1241, 1261)]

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
    import re
    from zoneinfo import ZoneInfo

    def order(dct, high=True):
        return sorted(dct, key=lambda k: (-dct[k], k) if high else (dct[k], k))

    ST = {"FL": "Florida", "NY": "New York", "PR": "Puerto Rico", "TX": "Texas", "VA": "Virginia", "WY": "Wyoming", "IL": "Illinois"}

    # ================= BM1. Winter, the holidays and the home
    # ---------------- q1241
    T = "eia_power_fuel_stocks_monthly"
    d = read(T, usecols=SER); p_ = d.entity.str.split(":")
    d = d[(p_.str[2] == "98") & (p_.str[3] == "PEL") & d.ts_utc.str[:7].isin(["2019-07", "2026-07"])].copy(); d["loc"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    w = d.pivot_table(index="loc", columns="y", values="value", aggfunc="sum")
    st = w[(w.index.str.len() == 2) & (w.index != "US")]; s26 = dict(st["2026"].dropna()); o = order(s26)
    rows = [row(T, f"eia_power_stocks:{k}:98:PEL", "stocks", f"{y}-07-01T00:00:00Z", w.loc[k, y], f"{k}: petroleum liquids at electric power plants, the end of July (thousand barrels)", f"{k} {y}")
            for k in o[:5] + ["US"] for y in ("2019", "2026") if pd.notna(w.loc[k, y])]
    f = answer("q1241", "Which state's power plants held the most fuel oil at the end of July 2026, against the end of July 2019?", "", [], rows, [T],
               "EIA's fuel stocks at power plants, the electric power sector, petroleum liquids (fuel oil and other liquids), thousand barrels at the month's end; the states, "
               "Puerto Rico among them. Stocks at the end of July are what plants hold going into the second half of the year; the table does not say how long they would last.")
    for i, k in enumerate(o[:5]):
        set_("q1241", f, f"rank{i + 1}", k); set_("q1241", f, f"rank{i + 1}_kbbl_2026", s26[k]); set_("q1241", f, f"rank{i + 1}_kbbl_2019", float(st.loc[k, "2019"]) if pd.notna(st.loc[k, "2019"]) else -1)
    us = w.loc["US"]
    set_("q1241", f, "us_kbbl_2026", float(us["2026"])); set_("q1241", f, "us_kbbl_2019", float(us["2019"])); set_("q1241", f, "us_change_pct", pc(us["2026"], us["2019"]))
    set_("q1241", f, "top_share_us_2026", float(100 * s26[o[0]] / us["2026"])); set_("q1241", f, "states_2026", len(s26)); set_("q1241", f, "top_2019", first_max(dict(st["2019"].dropna())))
    A["q1241"]["sentence"] = (f"Florida's power plants held the most fuel oil at the end of July 2026: {s26['FL'] / 1000:.2f} million barrels, {f['top_share_us_2026']:.0f}% of the country's "
                              f"{us['2026'] / 1000:.1f} million, against {st.loc['FL', '2019'] / 1000:.2f} million at the end of July 2019. New York came next "
                              f"({s26['NY'] / 1000:.2f} million, from {st.loc['NY', '2019'] / 1000:.2f}), then Puerto Rico ({s26['PR'] / 1000:.2f} million). The country's power "
                              f"plants held {-f['us_change_pct']:.1f}% less than in July 2019.")
    assert o[:3] == ["FL", "NY", "PR"] and f["top_2019"] == "FL"

    # ---------------- q1242
    T = "caiso_curtailment_intervals"
    d = read(T, usecols=SER); d = d[d.ts_utc.str[:4].isin(["2021", "2026"])].copy()
    dd = d[d.variable.str.endswith("_day_mwh") & (d.ts_utc.str[5:7] <= "10")].copy(); dd["fuel"] = dd.variable.str.split("_").str[1]; dd["y"] = dd.ts_utc.str[:4]
    day = dd.groupby(["y", "fuel"]).value.sum()
    hh = d[d.variable.str.endswith("_mwh") & ~d.variable.str.endswith("_day_mwh") & (d.ts_utc.str[:4] == "2026")].copy()
    loc_ = pd.to_datetime(hh.ts_utc, utc=True).dt.tz_convert(ZoneInfo("America/Los_Angeles"))
    hh = hh[(loc_.dt.year == 2026) & (loc_.dt.month <= 10)]; hh["hour"] = loc_[hh.index].dt.hour
    h = dict(hh.groupby("hour").value.sum()); hi = first_max(h); tot = sum(h.values())
    rows = [row(T, "caiso:ISO", "curtailed_mwh_by_local_hour", f"2026-01-01T{k:02d}:00:00Z", h[k], f"solar and wind curtailed, every reason, January to October 2026, local hour {k}:00 (MWh)", f"hour {k:02d}") for k in sorted(h)]
    rows += [row(T, "caiso:ISO", f"curtailed_{fu}_day_mwh", f"{y}-01-01T00:00:00Z", day[(y, fu)], f"{fu} curtailed, January to October {y}, the day totals summed (MWh)", f"{fu} {y}") for y in ("2021", "2026") for fu in ("solar", "wind")]
    f = answer("q1242", "In which hour of the day did California turn away the most solar and wind power from January to October 2026, and how much against the same months of 2021?", "", [], rows, [T],
               "CAISO's curtailment reports: from 2026 the hourly MWh by reason (economic, self-schedule cut, operator instruction; local and system), summed over solar and wind, by "
               "the Pacific local hour each hour begins; the day totals for January to October of 2021 and 2026. Curtailed power is power the grid did not take, not power lost "
               "for good: much of it is economic, offered and not bought.")
    set_("q1242", f, "top_hour_local", int(hi)); set_("q1242", f, "top_hour_mwh", float(h[hi])); set_("q1242", f, "hourly_total_2026", float(tot)); set_("q1242", f, "top_hour_share", float(100 * h[hi] / tot))
    set_("q1242", f, "hours_10_to_15_share", float(100 * sum(h.get(k, 0) for k in range(10, 16)) / tot)); set_("q1242", f, "night_mwh_20_to_5", float(sum(h.get(k, 0) for k in list(range(20, 24)) + list(range(0, 6)))))
    for y in ("2021", "2026"):
        set_("q1242", f, f"solar_day_mwh_{y}", float(day[(y, "solar")])); set_("q1242", f, f"wind_day_mwh_{y}", float(day[(y, "wind")])); set_("q1242", f, f"total_day_mwh_{y}", float(day[(y, "solar")] + day[(y, "wind")]))
    set_("q1242", f, "total_change_pct", pc(f["total_day_mwh_2026"], f["total_day_mwh_2021"]))
    hs = sorted(h, key=lambda k: -h[k])
    A["q1242"]["sentence"] = (f"California turned away the most solar and wind power in the hour from 3 to 4 p.m. from January to October 2026: {h[hi] / 1e6:.2f} TWh, {f['top_hour_share']:.0f}% "
                              f"of the {tot / 1e6:.2f} TWh it turned away, with {f['hours_10_to_15_share']:.0f}% between 10 a.m. and 4 p.m. That was {f['total_change_pct']:.0f}% more "
                              f"than in the same months of 2021 ({f['total_day_mwh_2021'] / 1e6:.2f} TWh); solar made {100 * f['solar_day_mwh_2026'] / f['total_day_mwh_2026']:.0f}% of it.")
    assert hi == 15 and abs(tot - f["total_day_mwh_2026"]) < 1

    # ---------------- q1243
    T = "dfe_ni_electricity_monthly"
    d = read(T, usecols=SER); d = d[(d.entity == "dfe_ni:gb-nir:total") & d.ts_utc.str[:4].isin(["2018", "2026"]) & (d.ts_utc.str[5:7] <= "06")].copy(); d["y"] = d.ts_utc.str[:4]
    s = d.groupby(["variable", "y"]).value.sum()
    rows = [row(T, "dfe_ni:gb-nir:total", v_, f"{y}-01-01T00:00:00Z", s[(v_, y)], f"Northern Ireland: {v_}, January to June (MWh)", f"{v_} {y}") for (v_, y) in s.index]
    f = answer("q1243", "How much electricity did Northern Ireland bring in over its links from January to June 2026, against the same months of 2018?", "", [], rows, [T],
               "DfE's Electricity Consumption and Renewable Generation in Northern Ireland: imports and exports over its links (with Great Britain and with Ireland, together), "
               "MWh (DfE's GWh times 1,000), January to June. The table does not split the links.")
    for (v_, y) in sorted(s.index):
        set_("q1243", f, f"{v_}_{y}", float(s[(v_, y)]))
    set_("q1243", f, "imports_change_pct", pc(s[("imports", "2026")], s[("imports", "2018")]))
    set_("q1243", f, "net_imports_share_2026", float(100 * s[("net_imports", "2026")] / (s[("renewable_generation", "2026")] + s[("non_renewable_generation", "2026")] + s[("net_imports", "2026")])))
    A["q1243"]["sentence"] = (f"Northern Ireland brought in {s[('imports', '2026')] / 1e6:.2f} TWh of electricity over its links from January to June 2026, {f['imports_change_pct']:.0f}% more than "
                              f"in the same months of 2018 ({s[('imports', '2018')] / 1e6:.2f} TWh). It sent out {s[('exports', '2026')] / 1e6:.2f} TWh, so it took in "
                              f"{s[('net_imports', '2026')] / 1e6:.2f} TWh net, {f['net_imports_share_2026']:.1f}% of its supply. Its own renewables made "
                              f"{s[('renewable_generation', '2026')] / 1e6:.2f} TWh, against {s[('renewable_generation', '2018')] / 1e6:.2f} TWh in 2018.")

    # ---------------- q1244
    T = "censtatd_hk_electricity"
    d = read(T, usecols=SER); d = d[d.variable.isin(["consumption_domestic", "consumption_commercial", "consumption_industrial", "consumption_total", "consumption_street_lighting"])
                                   & d.ts_utc.str[:4].isin(["2019", "2026"]) & (d.ts_utc.str[5:7] <= "08")].copy(); d["y"] = d.ts_utc.str[:4]
    s = d.groupby(["variable", "y"]).value.sum(); n26 = int((d[(d.y == "2026") & (d.variable == "consumption_total")]).shape[0])
    rows = [row(T, "censtatd:915-91201", v_, f"{y}-01-01T00:00:00Z", s[(v_, y)], f"Hong Kong: {v_}, January to August (MWh)", f"{v_} {y}") for (v_, y) in s.index]
    f = answer("q1244", "Which of Hong Kong's users of electricity, homes, businesses or industry, used the most more from January to August 2026 than in the same months of 2019?", "", [], rows, [T],
               "C&SD's Hong Kong Energy Statistics, electricity consumption by type of user a month (domestic, commercial, industrial), MWh (C&SD's terajoules converted), "
               "January to August. Commercial is C&SD's: offices, shops, hotels and services.")
    g = {k: s[(f"consumption_{k}", "2026")] - s[(f"consumption_{k}", "2019")] for k in ("domestic", "commercial", "industrial")}
    for k in ("domestic", "commercial", "industrial", "total"):
        set_("q1244", f, f"{k}_2019", float(s[(f"consumption_{k}", "2019")])); set_("q1244", f, f"{k}_2026", float(s[(f"consumption_{k}", "2026")]))
        set_("q1244", f, f"{k}_change_pct", pc(s[(f"consumption_{k}", "2026")], s[(f"consumption_{k}", "2019")]))
    set_("q1244", f, "most_more", first_max(g)); set_("q1244", f, "most_more_mwh", float(g[first_max(g)])); set_("q1244", f, "months_2026", n26)
    A["q1244"]["sentence"] = (f"Hong Kong's businesses used the most more electricity from January to August 2026 than in the same months of 2019: {g['commercial'] / 1e6:.2f} TWh more, "
                              f"{f['commercial_change_pct']:.1f}% (to {f['commercial_2026'] / 1e6:.1f} TWh). Homes used {f['domestic_change_pct']:.1f}% more and industry "
                              f"{f['industrial_change_pct']:.1f}% more, each from a smaller base; all users together {f['total_change_pct']:.1f}% more.")
    assert first_max(g) == "commercial"

    # ---------------- q1245
    T = "emi_nz_generation_demand_monthly"
    d = read(T, usecols=SER); d = d[(d.variable == "generation") & d.ts_utc.str[:4].isin(["2015", "2026"]) & (d.ts_utc.str[5:7] <= "09")].copy(); d["y"] = d.ts_utc.str[:4]
    s = d.groupby(["entity", "y"]).value.sum()
    f = answer("q1245", "How much of New Zealand's electricity came from water from January to September 2026, against the same months of 2015?",
               "Refused: the Electricity Authority's monthly table, as the ERW holds it, gives generation and demand by island, not by fuel, so how much came from water cannot be "
               f"said from it. New Zealand's grid generated {s[('emi:nz', '2026')] / 1e6:.1f} TWh from January to September 2026, against {s[('emi:nz', '2015')] / 1e6:.1f} TWh in the "
               "same months of 2015.", [], [], [T], "", status="refused")
    set_("q1245", f, "fuel_held", False)
    for y in ("2015", "2026"):
        set_("q1245", f, f"generation_nz_{y}", float(s[("emi:nz", y)])); set_("q1245", f, f"south_island_share_{y}", float(100 * s[("emi:si", y)] / s[("emi:nz", y)]))

    # ================= BM2. Plants, fuel and building
    # ---------------- q1246
    T = "census_c30_construction_monthly"
    K = ["private:electric", "state_local:power", "federal:power", "public:power", "private:power_inc_gas_and_oil", "private:data_center"]
    d = read(T, usecols=SER); d = d[d.ts_utc.str[:7].isin(["2019-08", "2026-08"]) & d.entity.isin([f"census_c30:{k}" for k in K])].copy()
    d["k"] = d.entity.str.split(":", n=1).str[1]; d["y"] = d.ts_utc.str[:4]
    v = {(r.k, r.variable, r.y): float(r.value) for r in d.itertuples()}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.k}: construction put in place, August ({'seasonally adjusted annual rate' if r.variable.endswith('saar') else 'the month'}, USD)", f"{r.k} {r.y}") for r in d.itertuples()]
    f = answer("q1246", "How much did America spend building power plants and power lines in August 2026, against August 2019, and which part of it grew the most?", "", [], rows, [T],
               "The Census Bureau's construction spending (C30), value put in place in the month, not seasonally adjusted, dollars as spent (not adjusted for inflation): private "
               "electric, and public power (state and local, and federal). August 2026 is preliminary. Building data centres, a separate private line, is given beside.")
    parts = ("private:electric", "state_local:power", "federal:power")
    for k in K:
        for y in ("2019", "2026"):
            set_("q1246", f, f"{k}_{y}", v[(k, "value_put_in_place", y)]); set_("q1246", f, f"{k}_saar_{y}", v[(k, "value_put_in_place_saar", y)])
        set_("q1246", f, f"{k}_change_pct", pc(v[(k, "value_put_in_place", "2026")], v[(k, "value_put_in_place", "2019")]))
    tot = {y: v[("private:electric", "value_put_in_place", y)] + v[("public:power", "value_put_in_place", y)] for y in ("2019", "2026")}
    set_("q1246", f, "electric_total_2019", tot["2019"]); set_("q1246", f, "electric_total_2026", tot["2026"]); set_("q1246", f, "electric_total_change_pct", pc(tot["2026"], tot["2019"]))
    g = {k: v[(k, "value_put_in_place", "2026")] - v[(k, "value_put_in_place", "2019")] for k in parts}; gp = {k: pc(v[(k, "value_put_in_place", "2026")], v[(k, "value_put_in_place", "2019")]) for k in parts}
    set_("q1246", f, "most_grown_usd", first_max(g)); set_("q1246", f, "most_grown_pct", first_max(gp))
    # round Y63 (kept as Y62): January to August of every year the data-centre line holds, power and data centres
    e = read(T, usecols=SER); e = e[(e.variable == "value_put_in_place") & e.entity.isin(["census_c30:private:electric", "census_c30:public:power", "census_c30:private:data_center"])
                                   & (e.ts_utc.str[5:7] <= "08") & (e.ts_utc.str[:4] >= "2014")].copy()
    e["k"] = e.entity.str.split(":", n=1).str[1]; e["y"] = e.ts_utc.str[:4]
    ja = e.groupby(["k", "y"]).value.sum(); jn = e.groupby(["k", "y"]).size()
    assert (jn == 8).all()
    for (k, y), x in ja.items():
        rows.append(row(T, f"census_c30:{k}", "value_put_in_place_jan_aug", f"{y}-01-01T00:00:00Z", x, f"{k}: construction put in place, January to August (USD, as spent)", f"{k} {y}"))
        set_("q1246", f, f"janaug_{k}_{y}", float(x))
    for y in sorted(set(e.y)):
        pw = ja[("private:electric", y)] + ja[("public:power", y)]
        set_("q1246", f, f"janaug_power_{y}", float(pw)); set_("q1246", f, f"janaug_dc_per_power_dollar_{y}", float(ja[("private:data_center", y)] / pw))
    A["q1246"]["sentence"] = (f"America spent ${tot['2026'] / 1e9:.1f} billion building power plants and power lines in August 2026, {f['electric_total_change_pct']:.0f}% more than in "
                              f"August 2019 (${tot['2019'] / 1e9:.1f} billion), in dollars as spent. Private electric work grew the most in dollars, from "
                              f"${v[('private:electric', 'value_put_in_place', '2019')] / 1e9:.2f} billion to ${v[('private:electric', 'value_put_in_place', '2026')] / 1e9:.2f} billion "
                              f"({f['private:electric_change_pct']:.0f}%); state and local power more than doubled, to ${v[('state_local:power', 'value_put_in_place', '2026')] / 1e9:.2f} "
                              f"billion. Building data centres took ${v[('private:data_center', 'value_put_in_place', '2026')] / 1e9:.2f} billion the same month, against "
                              f"${v[('private:data_center', 'value_put_in_place', '2019')] / 1e9:.2f} billion.")
    assert first_max(g) == "private:electric" and v[("state_local:power", "value_put_in_place", "2026")] > 2 * v[("state_local:power", "value_put_in_place", "2019")]

    # ---------------- q1247
    T = "eia860_storage_generators"
    d = read(T); d = d[(d.x_technology == "Batteries")].copy(); d["mw"] = num(d.capacity_mw); d["mwh"] = num(d.x_nameplate_energy_capacity_mwh)
    d = d[d.mw.notna() & (d.mw != 0)]
    op = d[d.status == "operating"].sort_values(["mw", "entity_id"], ascending=[False, True]); o = op.iloc[0]
    al = d.sort_values(["mw", "entity_id"], ascending=[False, True]).iloc[0]
    rows = [row(T, r.entity_id, "capacity_mw", "2025-12-31T00:00:00Z", r.mw, f"{r.name}, {r.x_state}: {r.status}, {r.mwh} MWh, in service {r.x_operating_year}", r.entity_id) for r in op.head(5).itertuples()]
    rows.append(row(T, al.entity_id, "capacity_mw", "2025-12-31T00:00:00Z", al.mw, f"{al['name']}, {al.x_state}: {al.status}, the largest of any status", al.entity_id))
    f = answer("q1247", "Which is the largest battery in EIA's list of October 2026, and how many hours can it run at full power?", "", [], rows, [T],
               "EIA-860 (data year 2025, read in October 2026), energy storage generators whose technology is batteries, operating at the end of 2025; the largest by nameplate "
               "power (MW). Hours are its nameplate energy (MWh) over its nameplate power: a ceiling, since a battery is rarely run from full to empty.")
    set_("q1247", f, "largest_id", o.entity_id); set_("q1247", f, "largest_name", o["name"]); set_("q1247", f, "largest_state", o.x_state); set_("q1247", f, "largest_mw", float(o.mw))
    set_("q1247", f, "largest_mwh", float(o.mwh)); set_("q1247", f, "largest_hours", float(o.mwh / o.mw)); set_("q1247", f, "largest_year", str(int(float(o.x_operating_year))))
    set_("q1247", f, "operating_batteries", len(op)); set_("q1247", f, "second_name", op.iloc[1]["name"]); set_("q1247", f, "second_mw", float(op.iloc[1].mw))
    set_("q1247", f, "median_hours_operating", float((op.mwh / op.mw).dropna().median()))
    set_("q1247", f, "largest_any_status_name", al["name"]); set_("q1247", f, "largest_any_status_mw", float(al.mw)); set_("q1247", f, "largest_any_status", al.status)
    A["q1247"]["sentence"] = (f"The largest battery operating in EIA's list (data year 2025) is at the Bellefield Solar and Energy Storage Farm in California: {o.mw:.0f} MW, holding "
                              f"{o.mwh:,.0f} MWh, so it can run {f['largest_hours']:.0f} hours at full power; it entered service in {f['largest_year']}. The median battery of the "
                              f"{len(op):,} operating can run {f['median_hours_operating']:.0f} hours. The largest in the list of any status is a planned one, Sunstone Solar's "
                              f"{al.mw:,.0f} MW.")
    assert o["name"] == "Bellefield Solar and Energy Storage Farm" and al.status == "planned" and al["name"] == "Sunstone Solar"

    # ---------------- q1248
    T = "eia_gas_storage_capacity_monthly"
    d = read(T, usecols=SER); d = d[(d.variable == "total_capacity") & d.ts_utc.str[:7].isin(["2016-07", "2026-07"])].copy()
    d["st"] = d.entity.str.extract(r"^eia_gas_storage_capacity:N5290([A-Z]{2})2$")[0]; d = d[d.st.notna()]; d["y"] = d.ts_utc.str[:4]
    w = d.pivot_table(index="st", columns="y", values="value", aggfunc="sum").dropna(); ch = dict(w["2026"] - w["2016"]); ch.pop("US"); o = order(ch)
    rows = [row(T, f"eia_gas_storage_capacity:N5290{k}2", "total_capacity", f"{y}-07-01T00:00:00Z", w.loc[k, y], f"{k}: underground storage, total capacity (MMcf)", f"{k} {y}") for k in o[:3] + [o[-1], "US"] for y in ("2016", "2026")]
    f = answer("q1248", "Which state added the most room to store natural gas from July 2016 to July 2026?", "", [], rows, [T],
               "EIA's underground natural gas storage capacity, total capacity (working and base gas), MMcf, by state, July 2016 and July 2026; the states with both.")
    for i, k in enumerate(o[:3]):
        set_("q1248", f, f"rank{i + 1}", k); set_("q1248", f, f"rank{i + 1}_mmcf_added", float(ch[k])); set_("q1248", f, f"rank{i + 1}_2016", float(w.loc[k, "2016"])); set_("q1248", f, f"rank{i + 1}_2026", float(w.loc[k, "2026"]))
    set_("q1248", f, "most_lost", o[-1]); set_("q1248", f, "most_lost_mmcf", float(ch[o[-1]])); set_("q1248", f, "states", len(ch))
    set_("q1248", f, "us_2016", float(w.loc["US", "2016"])); set_("q1248", f, "us_2026", float(w.loc["US", "2026"])); set_("q1248", f, "us_change_mmcf", float(w.loc["US", "2026"] - w.loc["US", "2016"]))
    A["q1248"]["sentence"] = (f"Texas added the most room to store natural gas from July 2016 to July 2026: {ch['TX'] / 1000:.1f} billion cubic feet, to {w.loc['TX', '2026'] / 1e6:.2f} trillion. "
                              f"Wyoming added {ch['WY'] / 1000:.1f} billion and Illinois {ch['IL'] / 1000:.1f} billion; New York lost the most ({-ch['NY'] / 1000:.1f} billion). "
                              f"The country's room grew {f['us_change_mmcf'] / 1000:.0f} billion cubic feet, to {w.loc['US', '2026'] / 1e6:.2f} trillion, "
                              f"{100 * f['us_change_mmcf'] / w.loc['US', '2016']:.1f}% more.")
    assert o[:3] == ["TX", "WY", "IL"] and o[-1] == "NY"

    # ---------------- q1249
    T = "eia_capacity_factors_monthly"
    d = read(T, usecols=SER); d = d[(d.entity == "eia_epa_cf:nuclear:all") & (d.variable == "capacity_factor") & (d.ts_utc.str[:4] == "2025")].copy(); d["m"] = d.ts_utc.str[:7]
    c = dict(zip(d.m, d.value.astype(float))); lo, hi = first_min(c), first_max(c)
    rows = [row(T, "eia_epa_cf:nuclear:all", "capacity_factor", f"{m}-01T00:00:00Z", c[m], "US nuclear plants' capacity factor (ratio)", m) for m in sorted(c)]
    f = answer("q1249", "In which month of 2025 did America's nuclear plants run least hard, and how hard against their best month?", "", [], rows, [T],
               "EIA's Electric Power Annual, table 4.8.A, the capacity factor of US nuclear plants each month of 2025: what they made over what they could have made running "
               "flat out. The table does not say why a month was low; spring and autumn are when plants are usually refuelled.")
    for m in sorted(c):
        set_("q1249", f, f"cf_{m}", c[m])
    set_("q1249", f, "low_month", lo); set_("q1249", f, "high_month", hi); set_("q1249", f, "low_cf", c[lo]); set_("q1249", f, "high_cf", c[hi]); set_("q1249", f, "mean_cf", float(sum(c.values()) / len(c)))
    A["q1249"]["sentence"] = (f"America's nuclear plants ran least hard in October 2025, at {100 * c[lo]:.1f}% of what they could have made running flat out, against "
                              f"{100 * c[hi]:.1f}% in December 2025, their best month. Over the year they averaged {100 * f['mean_cf']:.1f}% (the mean of the twelve months).")
    assert lo == "2025-10" and hi == "2025-12"

    # ---------------- q1250
    T = "eia_refinery_utilization_monthly"
    d = read(T, usecols=SER); d = d[(d.entity == "eia_refinery_utilization:MOPUEUS2") & (d.variable == "utilization") & d.ts_utc.str[:4].isin(["2019", "2026"])].copy(); d["m"] = d.ts_utc.str[:7]
    u = dict(zip(d.m, d.value.astype(float))); m26 = {m: x for m, x in u.items() if m[:4] == "2026" and m[5:7] <= "07"}; hi = first_max(m26); lo = first_min(m26)
    rows = [row(T, "eia_refinery_utilization:MOPUEUS2", "utilization", f"{m}-01T00:00:00Z", u[m], "US refinery utilization of operable capacity (ratio)", m) for m in sorted(u)]
    f = answer("q1250", "In which month from January to July 2026 did America's refineries run hardest, and how hard against the same month of 2019?", "", [], rows, [T],
               "EIA's refinery utilization, the US, gross input over operable capacity, a month. Capacity changes as refineries open and close, so a percent is of each month's capacity.")
    set_("q1250", f, "top_month", hi); set_("q1250", f, "top_util", m26[hi]); set_("q1250", f, "same_month_2019", u["2019" + hi[4:]]); set_("q1250", f, "low_month", lo)
    set_("q1250", f, "low_util", m26[lo]); set_("q1250", f, "months_2026", len(m26)); set_("q1250", f, "mean_2026", float(sum(m26.values()) / len(m26)))
    set_("q1250", f, "mean_2019_same", float(sum(u[f"2019-{m[5:7]}"] for m in m26) / len(m26)))
    A["q1250"]["sentence"] = (f"America's refineries ran hardest in June 2026, at {100 * m26[hi]:.1f}% of their capacity, against {100 * f['same_month_2019']:.1f}% in June 2019. From January "
                              f"to July they averaged {100 * f['mean_2026']:.1f}%, against {100 * f['mean_2019_same']:.1f}% in the same months of 2019; February was the lowest month "
                              f"({100 * m26[lo]:.1f}%).")
    assert hi == "2026-06" and lo == "2026-02"

    # ================= BM3. Money and trade
    # ---------------- q1251
    T = "eia_crude_stream_prices"
    d = read(T, usecols=SER + ["node"]); held_oct = bool(((d.ts_utc.str[:7] == "2026-10") & d.variable.isin(["first_purchase_price", "landed_cost"])).any())
    s9 = d[(d.ts_utc.str[:7] == "2026-09") & d.variable.isin(["first_purchase_price", "landed_cost"])]
    fp = dict(zip(s9[s9.variable == "first_purchase_price"].node, s9[s9.variable == "first_purchase_price"].value.astype(float)))
    lc = dict(zip(s9[s9.variable == "landed_cost"].node, s9[s9.variable == "landed_cost"].value.astype(float)))
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.node}: {r.variable} (USD a barrel)", r.node) for r in s9.itertuples()]
    f = answer("q1251", "Which crude oil sold for the most a barrel in October 2026, which for the least, and how far apart were they?", "", [], rows, [T],
               "EIA's crude oil prices by stream: first purchase prices of US streams (what producers were paid) and landed costs of imported streams; dollars a barrel. "
               "October 2026 holds only refiners' acquisition costs, so September 2026, the newest month with streams, stands in. The two kinds of price are not set against each other.")
    set_("q1251", f, "streams_held_2026_10", held_oct)
    set_("q1251", f, "fp_high", first_max(fp)); set_("q1251", f, "fp_high_usd", fp[first_max(fp)]); set_("q1251", f, "fp_low", first_min(fp)); set_("q1251", f, "fp_low_usd", fp[first_min(fp)])
    set_("q1251", f, "fp_gap_usd", fp[first_max(fp)] - fp[first_min(fp)]); set_("q1251", f, "fp_streams", len(fp))
    set_("q1251", f, "lc_high", first_max(lc)); set_("q1251", f, "lc_high_usd", lc[first_max(lc)]); set_("q1251", f, "lc_low", first_min(lc)); set_("q1251", f, "lc_low_usd", lc[first_min(lc)]); set_("q1251", f, "lc_streams", len(lc))
    set_("q1251", f, "wti_usd", fp["West Texas Intermediate"])
    set_("q1251", f, "refused_in_part", "October 2026 holds no streams; September 2026 is the newest month with them")
    A["q1251"]["sentence"] = (f"Answered in part (October 2026 holds no streams; September is the newest month with them): in September 2026 Light Louisiana Sweet fetched the most of "
                              f"America's {len(fp)} crude streams, ${fp['Light Louisiana Sweet']:.2f} a barrel, and Alaska North Slope the least, ${fp['Alaska North Slope']:.2f}: "
                              f"${f['fp_gap_usd']:.2f} apart; West Texas Intermediate fetched ${fp['West Texas Intermediate']:.2f}. Of the imported streams held, Venezuela's Merey "
                              f"landed dearest (${lc['Venezuelan Merey']:.2f}) and Canada's Bow River Heavy cheapest (${lc['Canadian Bow River Heavy']:.2f}).")
    assert first_max(fp) == "Light Louisiana Sweet" and first_min(fp) == "Alaska North Slope" and first_max(lc) == "Venezuelan Merey" and not held_oct

    # ---------------- q1252
    T = "eia_lng_exports_monthly"
    d = read(T, usecols=SER); d = d[d.ts_utc.str[:7].isin(["2025-09", "2026-09"])].copy()
    d["term"] = d.entity.str.split("_").str[3].str.split("-").str[0].str[1:]; d["y"] = d.ts_utc.str[:4]
    vol = {y: dict(zip(x.term, x.value.astype(float))) for y, x in d[d.variable == "export_volume"].groupby("y")}
    pr = {y: dict(zip(x.term, x.value.astype(float))) for y, x in d[d.variable == "export_price"].groupby("y")}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"terminal {r.term}: {r.variable} ({'MMcf' if r.variable == 'export_volume' else 'USD per thousand cubic feet'})", f"{r.term} {r.y}") for r in d.itertuples()]
    f = answer("q1252", "What did America's liquefied natural gas sell for in September 2026, against September 2025?", "", [], rows, [T],
               "EIA's LNG exports by terminal, price (dollars per thousand cubic feet, at the terminal) and volume (MMcf); the US price here is each terminal's price weighted "
               "by its volume, over the terminals with both. Dollars as paid.")
    for y in ("2025", "2026"):
        both = [t for t in pr[y] if t in vol[y] and vol[y][t] > 0]
        set_("q1252", f, f"price_weighted_{y}", sum(pr[y][t] * vol[y][t] for t in both) / sum(vol[y][t] for t in both))
        set_("q1252", f, f"volume_priced_{y}", sum(vol[y][t] for t in both)); set_("q1252", f, f"volume_all_{y}", sum(vol[y].values())); set_("q1252", f, f"terminals_priced_{y}", len(both))
        set_("q1252", f, f"price_high_{y}", first_max(pr[y])); set_("q1252", f, f"price_low_{y}", first_min(pr[y]))
    set_("q1252", f, "change_pct", pc(f["price_weighted_2026"], f["price_weighted_2025"]))
    A["q1252"]["sentence"] = (f"America's liquefied natural gas sold for ${f['price_weighted_2026']:.2f} per thousand cubic feet in September 2026, {f['change_pct']:.0f}% more than in "
                              f"September 2025 (${f['price_weighted_2025']:.2f}), each terminal's price weighted by what it shipped. The terminals shipped "
                              f"{f['volume_all_2026'] / 1e6:.2f} trillion cubic feet that month, against {f['volume_all_2025'] / 1e6:.2f} a year before.")

    # ---------------- q1253
    T = "eia411_capacity_margins_annual"
    d = read(T, usecols=SER); d = d[d.variable == "winter_capacity_margin"].copy(); d["a"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    w = d.pivot_table(index="a", columns="y", values="value", aggfunc="sum"); nw = max(d.y)
    ch = {a: float(w.loc[a, nw] - w.loc[a, "2025"]) for a in w.index if pd.notna(w.loc[a, "2025"]) and pd.notna(w.loc[a, nw]) and a not in ("contiguous_u_s", "balance_of_eastern_region")}
    o = order(ch, False)
    rows = [row(T, f"eia411:{a}", "winter_capacity_margin", f"{y}-10-01T00:00:00Z", w.loc[a, y], f"{a}: winter capacity margin, projected in 2016 (percent of capacity resources)", f"{a} {y}") for a in list(ch) + ["contiguous_u_s"] for y in ("2025", nw)]
    f = answer("q1253", "Which region of America's grid expects its winter reserve margin to shrink the most from the winter of 2025 to the newest winter forecast?", "", [], rows, [T],
               "EIA-411's last release (November 2016): NERC's projected winter capacity margins by assessment area, percent of capacity resources; the winter of 2025 is the one "
               "beginning in October 2025. These are projections made in 2016, not today's: the program has not been released since.")
    set_("q1253", f, "newest_winter", nw); set_("q1253", f, "areas", len(ch)); set_("q1253", f, "most_shrink", o[0]); set_("q1253", f, "most_shrink_pts", ch[o[0]])
    set_("q1253", f, "most_shrink_2025", float(w.loc[o[0], "2025"])); set_("q1253", f, f"most_shrink_{nw}", float(w.loc[o[0], nw]))
    set_("q1253", f, "us_2025", float(w.loc["contiguous_u_s", "2025"])); set_("q1253", f, f"us_{nw}", float(w.loc["contiguous_u_s", nw]))
    th = {a: float(w.loc[a, nw]) for a in ch}; set_("q1253", f, "thinnest_newest", first_min(th)); set_("q1253", f, "thinnest_newest_pct", th[first_min(th)])
    set_("q1253", f, "refused_in_part", "the forecasts are EIA-411's of November 2016, its last release")
    A["q1253"]["sentence"] = (f"Answered in part (the forecasts are EIA-411's of November 2016, its last release): in them Texas's grid (TRE) was to see its winter margin shrink the "
                              f"most, from {f['most_shrink_2025']:.1f}% in the winter of 2025 to {w.loc[o[0], nw]:.1f}% in the winter of {nw}, {-ch[o[0]]:.1f} points. The West "
                              f"(WECC) was to have the thinnest margin in {nw}, {th[first_min(th)]:.1f}%; the contiguous US {w.loc['contiguous_u_s', nw]:.1f}%.")
    assert o[0] == "tre" and first_min(th) == "wecc" and nw == "2027"

    # ---------------- q1254
    T = "desnz_uk_renewables_quarterly"; T2 = "desnz_uk_electricity_quarterly"
    d = read(T, usecols=SER); d = d[(d.entity == "desnz_et61:solar_photovoltaics") & d.ts_utc.str[:7].isin(["2016-04", "2026-04"])]
    v = {(r.variable, r.ts_utc[:4]): float(r.value) for r in d.itertuples()}
    e = read(T2, usecols=SER); e = e[(e.entity == "desnz_et51:all_generating_companies:total_all_generating_companies") & (e.variable == "generated") & e.ts_utc.str[:7].isin(["2016-04", "2026-04"])]
    t = {r.ts_utc[:4]: float(r.value) for r in e.itertuples()}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"UK solar photovoltaics: {r.variable} (MWh or MW), April to June", f"solar {r.variable} {r.ts_utc[:4]}") for r in d.itertuples()]
    rows += [row(T2, r.entity, r.variable, r.ts_utc, r.value, "UK, all generating companies: electricity generated, April to June (MWh)", f"all {r.ts_utc[:4]}") for r in e.itertuples()]
    f = answer("q1254", "How much of the UK's electricity came from the sun in April to June 2026, against the same quarter of 2016?", "", [], rows, [T, T2],
               "DESNZ Energy Trends table 6.1, solar photovoltaics generated (DESNZ's estimate where no actual figure exists), over table 5.1's electricity generated by all "
               "generating companies, April to June; capacity at the quarter's end beside. Solar on roofs that the grid never sees is counted by DESNZ's estimate.")
    for y in ("2016", "2026"):
        set_("q1254", f, f"solar_mwh_{y}", v[("generated", y)]); set_("q1254", f, f"solar_mw_{y}", v[("capacity", y)]); set_("q1254", f, f"all_generated_{y}", t[y]); set_("q1254", f, f"solar_share_{y}", 100 * v[("generated", y)] / t[y])
    set_("q1254", f, "solar_change_pct", pc(v[("generated", "2026")], v[("generated", "2016")]))
    A["q1254"]["sentence"] = (f"The sun made {f['solar_share_2026']:.1f}% of the UK's electricity from April to June 2026, {v[('generated', '2026')] / 1e6:.2f} TWh of "
                              f"{t['2026'] / 1e6:.1f} TWh, against {f['solar_share_2016']:.1f}% in the same quarter of 2016 ({v[('generated', '2016')] / 1e6:.2f} TWh of "
                              f"{t['2016'] / 1e6:.1f} TWh). Solar capacity nearly doubled, from {v[('capacity', '2016')] / 1000:.1f} GW to {v[('capacity', '2026')] / 1000:.1f} GW, "
                              f"while all generation fell.")
    assert 1.9 < v[("capacity", "2026")] / v[("capacity", "2016")] < 2 and t["2026"] < t["2016"]

    # ---------------- q1255
    T = "desnz_uk_gas_quarterly"
    d = read(T, usecols=SER); d = d[d.ts_utc.str[:7].isin(["2019-04", "2026-04"]) & d.variable.isin(["imports", "imports_of_liquefied_natural_gas", "total_supply", "indigenous_production", "total_demand"])]
    v = {(r.variable, r.ts_utc[:4]): float(r.value) for r in d.itertuples()}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"UK gas: {r.variable}, April to June (MWh)", f"{r.variable} {r.ts_utc[:4]}") for r in d.itertuples()]
    f = answer("q1255", "How much gas did Britain bring in by ship as LNG in April to June 2026, against the same quarter of 2019?", "", [], rows, [T],
               "DESNZ Energy Trends table 4.1, the UK's natural gas balance, imports of liquefied natural gas and all imports, MWh, April to June; April to June 2026 is "
               "provisional. The table gives no origin of the LNG.")
    for y in ("2019", "2026"):
        set_("q1255", f, f"lng_{y}", v[("imports_of_liquefied_natural_gas", y)]); set_("q1255", f, f"imports_{y}", v[("imports", y)])
        set_("q1255", f, f"lng_share_imports_{y}", 100 * v[("imports_of_liquefied_natural_gas", y)] / v[("imports", y)])
        set_("q1255", f, f"production_{y}", v[("indigenous_production", y)]); set_("q1255", f, f"demand_{y}", v[("total_demand", y)])
    set_("q1255", f, "lng_change_pct", pc(v[("imports_of_liquefied_natural_gas", "2026")], v[("imports_of_liquefied_natural_gas", "2019")]))
    A["q1255"]["sentence"] = (f"Britain brought in {v[('imports_of_liquefied_natural_gas', '2026')] / 1e6:.1f} TWh of gas by ship as LNG from April to June 2026, "
                              f"{-f['lng_change_pct']:.0f}% less than in the same quarter of 2019 ({v[('imports_of_liquefied_natural_gas', '2019')] / 1e6:.1f} TWh): "
                              f"{f['lng_share_imports_2026']:.1f}% of its gas imports, against {f['lng_share_imports_2019']:.1f}%. The UK used "
                              f"{v[('total_demand', '2026')] / 1e6:.1f} TWh of gas that quarter, against {v[('total_demand', '2019')] / 1e6:.1f} TWh in 2019.")

    # ================= BM4. Abroad
    # ---------------- q1256
    T = "bfe_switzerland_electricity_monthly"
    d = read(T, usecols=SER); d = d[d.variable.isin(["nuclear_generation", "national_generation"]) & d.ts_utc.str[:4].isin(["2019", "2026"]) & (d.ts_utc.str[5:7] <= "08")].copy(); d["y"] = d.ts_utc.str[:4]
    s = d.groupby(["variable", "y"]).value.sum()
    rows = [row(T, "bfe:ch", v_, f"{y}-01-01T00:00:00Z", s[(v_, y)], f"Switzerland: {v_}, January to August (MWh)", f"{v_} {y}") for (v_, y) in s.index]
    f = answer("q1256", "How much electricity did Switzerland's nuclear plants make from January to August 2026, against the same months of 2019?", "", [], rows, [T],
               "SFOE's electricity balance of Switzerland, nuclear generation and national generation, MWh (GWh times 1,000), January to August; 2026's months are "
               "provisional. The table gives the fleet, not each plant, so it does not say which plant made less.")
    for y in ("2019", "2026"):
        set_("q1256", f, f"nuclear_{y}", float(s[("nuclear_generation", y)])); set_("q1256", f, f"generation_{y}", float(s[("national_generation", y)]))
        set_("q1256", f, f"nuclear_share_{y}", float(100 * s[("nuclear_generation", y)] / s[("national_generation", y)]))
    set_("q1256", f, "nuclear_change_pct", pc(s[("nuclear_generation", "2026")], s[("nuclear_generation", "2019")]))
    A["q1256"]["sentence"] = (f"Switzerland's nuclear plants made {f['nuclear_2026'] / 1e6:.1f} TWh from January to August 2026, {-f['nuclear_change_pct']:.0f}% less than in the same months "
                              f"of 2019 ({f['nuclear_2019'] / 1e6:.1f} TWh): {f['nuclear_share_2026']:.1f}% of the electricity Switzerland made, against {f['nuclear_share_2019']:.1f}%.")

    # ---------------- q1257
    T = "dosm_malaysia_electricity_monthly"
    d = read(T, usecols=SER); d = d[d.variable.isin(["consumption_local", "consumption_local_commercial", "consumption_local_domestic"]) & d.ts_utc.str[:4].isin(["2019", "2026"]) & (d.ts_utc.str[5:7] <= "06")].copy(); d["y"] = d.ts_utc.str[:4]
    s = d.groupby(["variable", "y"]).value.sum()
    rows = [row(T, "dosm:MY", v_, f"{y}-01-01T00:00:00Z", s[(v_, y)], f"Malaysia: {v_}, January to June (MWh)", f"{v_} {y}") for (v_, y) in s.index]
    f = answer("q1257", "Which of Malaysia's sectors used the most more electricity from January to June 2026 than in the same months of 2019, in percent?", "", [], rows, [T],
               "DOSM's electricity consumption a month by sector: local consumption, which the table splits into commercial and domestic only (the two add to it), MWh, "
               "January to June. DOSM's commercial is every user that is not a home; the table does not split out industry or data centres.")
    k2 = {"commercial": "consumption_local_commercial", "domestic": "consumption_local_domestic", "local": "consumption_local"}
    for k, vv in k2.items():
        set_("q1257", f, f"{k}_2019", float(s[(vv, "2019")])); set_("q1257", f, f"{k}_2026", float(s[(vv, "2026")])); set_("q1257", f, f"{k}_change_pct", pc(s[(vv, "2026")], s[(vv, "2019")]))
    g = {k: f[f"{k}_change_pct"] for k in ("commercial", "domestic")}; set_("q1257", f, "fastest", first_max(g))
    set_("q1257", f, "two_sectors_make_local", bool(all(abs(s[(k2["commercial"], y)] + s[(k2["domestic"], y)] - s[(k2["local"], y)]) < 1 for y in ("2019", "2026"))))
    A["q1257"]["sentence"] = (f"Malaysia's homes used {f['domestic_change_pct']:.0f}% more electricity from January to June 2026 than in the same months of 2019 "
                              f"({f['domestic_2026'] / 1e6:.1f} TWh against {f['domestic_2019'] / 1e6:.1f}), against {f['commercial_change_pct']:.0f}% more for everyone else "
                              f"({f['commercial_2026'] / 1e6:.1f} TWh against {f['commercial_2019'] / 1e6:.1f}). DOSM splits local use into those two only; all of it grew "
                              f"{f['local_change_pct']:.0f}%.")
    assert first_max(g) == "domestic" and f["two_sectors_make_local"]

    # ---------------- q1258
    T = "bcrp_peru_electricity_monthly"
    d = read(T, usecols=SER); d = d[(d.entity == "bcrp_pe:total") & d.ts_utc.str[:4].isin(["2016", "2026"]) & (d.ts_utc.str[5:7] <= "06")].copy(); d["y"] = d.ts_utc.str[:4]
    s = d.groupby("y").value.sum()
    f = answer("q1258", "How much of Peru's electricity came from water from January to June 2026, against the same months of 2016?",
               "Refused: BCRP's table of Peru's electricity production, as the ERW holds it, gives production by department, not by source, so how much came from water cannot be "
               f"said from it. Peru made {s['2026'] / 1e6:.1f} TWh from January to June 2026, against {s['2016'] / 1e6:.1f} TWh in the same months of 2016.", [], [], [T], "", status="refused")
    set_("q1258", f, "source_held", False); set_("q1258", f, "production_2016", float(s["2016"])); set_("q1258", f, "production_2026", float(s["2026"])); set_("q1258", f, "change_pct", pc(s["2026"], s["2016"]))

    # ---------------- q1259
    T = "eurostat_gas_balance_monthly"
    NM = {"FR": "France", "IT": "Italy", "NL": "the Netherlands", "FI": "Finland", "DE": "Germany"}
    d = read(T, usecols=SER); d = d[(d.variable == "inland_consumption_observed") & d.ts_utc.str[:4].isin(["2021", "2026"]) & (d.ts_utc.str[5:7] <= "09")].copy()
    d["g"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]; d = d[d.g.isin(list(EU27) + ["EU27_2020"])]
    s = d.groupby(["g", "y"]).value.sum(); n_ = d.groupby(["g", "y"]).size()
    full = [g for g in EU27 if n_.get((g, "2021"), 0) == 9 and n_.get((g, "2026"), 0) == 9 and s[(g, "2021")] > 0]
    dd_ = {g: float(s[(g, "2026")] - s[(g, "2021")]) for g in full}; dp = {g: pc(s[(g, "2026")], s[(g, "2021")]) for g in full}; o = order(dd_, False)
    rows = [row(T, f"eurostat_gas_balance:{g}", "inland_consumption_observed", f"{y}-01-01T00:00:00Z", s[(g, y)], f"{g}: gas consumed, January to September (MWh)", f"{g} {y}") for g in full + ["EU27_2020"] for y in ("2021", "2026")]
    f = answer("q1259", "Which EU country used the most less natural gas from January to September 2026 than in the same months of 2021?", "", [], rows, [T],
               "Eurostat's monthly gas balance (nrg_cb_gasm), inland consumption observed, MWh, January to September; the EU countries with all nine months of both years. "
               "The most less is in MWh; the largest fall in percent is given beside.")
    for i, g in enumerate(o[:3]):
        set_("q1259", f, f"fall{i + 1}", g); set_("q1259", f, f"fall{i + 1}_mwh", dd_[g]); set_("q1259", f, f"fall{i + 1}_pct", dp[g]); set_("q1259", f, f"fall{i + 1}_2021", float(s[(g, "2021")]))
    set_("q1259", f, "most_fall_pct", first_min(dp)); set_("q1259", f, "most_fall_pct_value", dp[first_min(dp)]); set_("q1259", f, "countries", len(full))
    set_("q1259", f, "countries_fell", sum(1 for g in full if dd_[g] < 0)); set_("q1259", f, "eu_2021", float(s[("EU27_2020", "2021")])); set_("q1259", f, "eu_2026", float(s[("EU27_2020", "2026")]))
    set_("q1259", f, "eu_change_pct", pc(s[("EU27_2020", "2026")], s[("EU27_2020", "2021")]))
    A["q1259"]["sentence"] = (f"France used the most less natural gas: {-dd_['FR'] / 1e6:.0f} TWh less from January to September 2026 than in the same months of 2021, {-dp['FR']:.0f}% less. "
                              f"Italy ({-dd_['IT'] / 1e6:.0f} TWh, {-dp['IT']:.0f}%) and the Netherlands ({-dd_['NL'] / 1e6:.0f} TWh, {-dp['NL']:.0f}%) came next; Finland fell the most "
                              f"in percent ({-dp['FI']:.0f}%). {f['countries_fell']} of {len(full)} countries used less, and the EU {-f['eu_change_pct']:.0f}% less.")
    assert o[:3] == ["FR", "IT", "NL"] and first_min(dp) == "FI"

    # ---------------- q1260
    T = "eurostat_solid_fuels_monthly"
    d = read(T, usecols=SER); d = d[(d.entity == "eurostat_sff:DE:C0200") & (d.variable == "flow:IPRD")].copy(); d["m"] = d.ts_utc.str[:7]
    v = dict(zip(d.m, d.value.astype(float))); m26 = sorted(m for m in v if m[:4] == "2026"); mm = [m[5:7] for m in m26]
    tot = {}
    for y in range(2016, 2027):
        ks = [f"{y}-{m}" for m in mm]
        if all(k in v for k in ks):
            tot[str(y)] = sum(v[k] for k in ks)
    rows = [row(T, "eurostat_sff:DE:C0200", "flow:IPRD", f"{y}-01-01T00:00:00Z", tot[y], f"Germany: brown coal (lignite) produced, January to {MONTH[int(mm[-1]) - 1]} (tonnes)", y) for y in sorted(tot)]
    f = answer("q1260", "How much lignite did Germany mine from January to September 2026, against the same months of 2016?", "", [], rows, [T],
               "Eurostat's monthly solid fuels (nrg_cb_sffm), Germany, brown coal (C0200), production, tonnes. 2026 is held to July, so January to July of each year stands in; "
               "May and June 2026 carry the same figure in Eurostat's file, kept as given.")
    set_("q1260", f, "months_2026", len(m26)); set_("q1260", f, "last_month_2026", m26[-1])
    for y in sorted(tot):
        set_("q1260", f, f"lignite_t_{y}", tot[y])
    set_("q1260", f, "change_pct", pc(tot["2026"], tot["2016"])); set_("q1260", f, "change_vs_2025_pct", pc(tot["2026"], tot["2025"])); set_("q1260", f, "least_year", first_min(tot))
    set_("q1260", f, "may_equals_june_2026", bool(v["2026-05"] == v["2026-06"]))
    set_("q1260", f, "refused_in_part", "2026 is held to July; January to July stands in for January to September")
    A["q1260"]["sentence"] = (f"Answered in part (2026 is held to July): Germany mined {tot['2026'] / 1e6:.1f} million tonnes of lignite from January to July 2026, {-f['change_pct']:.0f}% "
                              f"less than in the same months of 2016 ({tot['2016'] / 1e6:.1f} million) and the least of the eleven years held; {-f['change_vs_2025_pct']:.1f}% less "
                              f"than in 2025.")
    assert first_min(tot) == "2026" and len(tot) == 11
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bm.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBM.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
