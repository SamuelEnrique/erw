"""Chain 920, Part BK, route 1: answer the twenty questions of questions_bk.md (q1201 to q1220) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1201.csv to q1220.csv,
their .py and .do files, and answersBK.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bk.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1201, 1221)]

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
    NAME = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "EE": "Estonia", "EL": "Greece", "ES": "Spain",
            "FI": "Finland", "FR": "France", "HR": "Croatia", "HU": "Hungary", "IE": "Ireland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg", "LV": "Latvia", "MT": "Malta",
            "NL": "the Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia"}

    def order(dct, high=True):
        return sorted(dct, key=lambda k: (-dct[k], k) if high else (dct[k], k))

    # ================= BK1. Winter, heat and the home
    # ---------------- q1201
    T = "eurostat_electricity_consumption_annual"
    d = read(T, usecols=SER + ["x_geo_code"]); d = d[d.variable == "households"].copy(); d["y"] = d.ts_utc.str[:4]; d["value"] = d.value.astype(float)
    h = {g: dict(zip(x.y, x.value)) for g, x in d.groupby("x_geo_code")}
    eu = h["EU27_2020"]
    ch = {g: pc(h[g]["2024"], h[g]["2021"]) for g in EU27 if "2024" in h.get(g, {}) and "2021" in h.get(g, {}) and h[g]["2021"] > 0}
    rows = [row(T, r.entity, "households", r.ts_utc, r.value, "households' final consumption of electricity (MWh)", f"{r.x_geo_code} {r.y}")
            for r in d[d.x_geo_code.isin(list(ch) + ["EU27_2020"]) & d.y.isin(["2019", "2020", "2021", "2022", "2023", "2024"])].itertuples()]
    f = answer("q1201", "How much electricity did the EU's homes use in 2025, against 2021, and in which country did it fall the most?", "", [], rows, [T],
               "Eurostat's energy balance (nrg_bal_c), households' final consumption of electricity, MWh (GWh times 1,000); the EU is EU27_2020. The table holds no 2025 for households: "
               "2024, the newest year held, stands in for it. A household's use moves with the weather, prices and the number of homes; the table gives no reason.")
    for y in ("2019", "2020", "2021", "2022", "2023", "2024"):
        set_("q1201", f, f"eu_households_{y}", eu[y])
    set_("q1201", f, "eu_change_pct", pc(eu["2024"], eu["2021"])); set_("q1201", f, "newest_year", max(eu)); set_("q1201", f, "held_2025", "2025" in eu)
    o = order(ch, False)
    for i, g in enumerate(o[:3]):
        set_("q1201", f, f"fall{i + 1}", g); set_("q1201", f, f"fall{i + 1}_pct", ch[g])
    set_("q1201", f, "rise_top", o[-1]); set_("q1201", f, "rise_top_pct", ch[o[-1]]); set_("q1201", f, "countries", len(ch))
    set_("q1201", f, "countries_fell", sum(1 for v in ch.values() if v < 0))
    set_("q1201", f, "refused_in_part", "2025 is not held for households; 2024 is the newest year")
    A["q1201"]["sentence"] = (f"Answered in part (2025 is not held; 2024 is the newest year): the EU's homes used {eu['2024'] / 1e6:.1f} TWh of electricity in 2024, "
                              f"{-f['eu_change_pct']:.1f}% less than in 2021 ({eu['2021'] / 1e6:.1f} TWh). It fell most in {NAME[o[0]]} ({-ch[o[0]]:.1f}% less), then "
                              f"{NAME[o[1]]} ({-ch[o[1]]:.1f}%) and {NAME[o[2]]} ({-ch[o[2]]:.1f}%); it fell in {f['countries_fell']} of the 27 countries and rose most in "
                              f"{NAME[o[-1]]} ({ch[o[-1]]:.1f}% more).")
    assert o[:3] == ["SE", "FR", "CZ"] and o[-1] == "MT" and f["countries"] == 27

    # ---------------- q1202
    T = "eia_cbecs_commercial_buildings"
    d = read(T, usecols=SER); pre = "cbecs:primary_space_heating_energy_source_"
    h = d[d.entity.str.startswith(pre) & d.variable.isin(["buildings", "consumption_sum_major_fuels"])].copy(); h["k"] = h.entity.str[len(pre):]
    allb = float(d[(d.entity == "cbecs:all") & (d.variable == "buildings")].value.iloc[0])
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"main heating source {r.k}: {'buildings' if r.variable == 'buildings' else 'major fuels used (TBtu)'}", r.k) for r in h.itertuples()]
    rows.append(row(T, "cbecs:all", "buildings", "2018-01-01T00:00:00Z", allb, "all commercial buildings", "all"))
    f = answer("q1202", "How much of America's commercial floor space was heated mainly with natural gas in 2018, against electricity?", "", [], rows, [T],
               "EIA's Commercial Buildings Energy Consumption Survey (CBECS) 2018, buildings by their main space-heating energy source. The ERW's copy holds the number of buildings and "
               "their energy, not floor space, so buildings stand in for floor space; a big building counts as one, like a small one. Energy is the major fuels "
               "(electricity, natural gas, fuel oil, district heat), TBtu; buildings with no heating are not among the heated.")
    b = {r.k: float(r.value) for r in h[h.variable == "buildings"].itertuples()}; c = {r.k: float(r.value) for r in h[h.variable != "buildings"].itertuples()}
    set_("q1202", f, "buildings_all", allb)
    for k in sorted(b):
        set_("q1202", f, f"buildings_{k}", b[k]); set_("q1202", f, f"buildings_share_{k}", 100 * b[k] / allb)
    for k in sorted(c):
        set_("q1202", f, f"energy_tbtu_{k}", c[k])
    set_("q1202", f, "heated_buildings", sum(b.values())); set_("q1202", f, "gas_over_elec", b["natural_gas"] / b["electricity"])
    set_("q1202", f, "energy_share_gas_heated", 100 * c["natural_gas"] / sum(c.values()))
    set_("q1202", f, "refused_in_part", "floor space is not held; the number of buildings stands in for it")
    A["q1202"]["sentence"] = (f"Answered in part (the table counts buildings, not floor space): {b['natural_gas'] / 1e6:.2f} million of America's {allb / 1e6:.2f} million commercial "
                              f"buildings ({f['buildings_share_natural_gas']:.1f}%) were heated mainly with natural gas in 2018, against {b['electricity'] / 1e6:.2f} million "
                              f"({f['buildings_share_electricity']:.1f}%) with electricity. The gas-heated buildings used {f['energy_share_gas_heated']:.0f}% of the major fuels "
                              f"used by buildings with a main heating source ({c['natural_gas']:,.0f} of {sum(c.values()):,.0f} TBtu).")

    # ---------------- q1203
    T = "eia923_plant_fuel_monthly"
    parts = []
    for ch_ in read(T, usecols=SER, chunks=True):
        ch_ = ch_[ch_.variable.isin(["fuel_consumed", "fuel_consumed_electric"])]
        parts.append(ch_[ch_.entity.str.split(":").str[3] == "NG"])
    d = pd.concat(parts); d["m"] = d.ts_utc.str[:7]; d["value"] = d.value.astype(float)
    s = d.groupby(["variable", "m"]).value.sum()
    g = dict(s["fuel_consumed"]); e = dict(s["fuel_consumed_electric"])
    rows = [row(T, "eia923m:all:NG", "fuel_consumed", f"{m}-01T00:00:00Z", g[m], "natural gas burned by all plants (TBtu)", m) for m in sorted(g)]
    f = answer("q1203", "In which month of 2025 did America's power plants burn the most natural gas, and how much more than in the month with the least?", "", [], rows, [T],
               "EIA-923 (final 2025), each plant's fuel consumed a month, natural gas (fuel code NG), TBtu, every plant reporting, combined heat and power plants' whole burn included "
               "(fuel_consumed_electric, the part for electricity, given beside). A month's total depends on its days; the daily mean is given beside.")
    pd_ = {m: g[m] / mdays(m) for m in g}
    for m in sorted(g):
        set_("q1203", f, f"tbtu_{m}", g[m]); set_("q1203", f, f"tbtu_electric_{m}", e[m]); set_("q1203", f, f"tbtu_per_day_{m}", pd_[m])
    set_("q1203", f, "top_month", first_max(g)); set_("q1203", f, "low_month", first_min(g)); set_("q1203", f, "top_over_low_pct", pc(g[first_max(g)], g[first_min(g)]))
    set_("q1203", f, "top_day_month", first_max(pd_)); set_("q1203", f, "low_day_month", first_min(pd_)); set_("q1203", f, "top_over_low_day_pct", pc(pd_[first_max(pd_)], pd_[first_min(pd_)]))
    set_("q1203", f, "year_tbtu", sum(g.values())); set_("q1203", f, "december_tbtu", g["2025-12"]); set_("q1203", f, "months", len(g))
    A["q1203"]["sentence"] = (f"America's power plants burned the most natural gas in July 2025, {g['2025-07']:,.0f} TBtu, {f['top_over_low_pct']:.0f}% more than in April "
                              f"({g['2025-04']:,.0f} TBtu), the month with the least. By the day, July's {pd_['2025-07']:.1f} TBtu was {f['top_over_low_day_pct']:.0f}% above March's "
                              f"{pd_['2025-03']:.1f}, the lowest. Summer, not winter, set the peak: January, "
                              f"the most of the cold months, burned {g['2025-01']:,.0f} TBtu, the {sorted(g, key=lambda m: -g[m]).index('2025-01') + 1}th most, and December {g['2025-12']:,.0f}.")
    assert f["top_month"] == "2025-07" and f["low_month"] == "2025-04" and f["low_day_month"] == "2025-03"
    assert sorted(g, key=lambda m: -g[m])[:3] == ["2025-07", "2025-08", "2025-09"] and first_max({m: g[m] for m in ('2025-01', '2025-02', '2025-03', '2025-12')}) == '2025-01'
    set_("q1203", f, "january_rank", sorted(g, key=lambda m: -g[m]).index('2025-01') + 1)

    # ---------------- q1204
    T = "desnz_uk_fuel_used_generation_annual"
    d = read(T, usecols=SER); d = d[d.entity.str.startswith("desnz_fuel:all:") & (d.variable == "fuel_used")].copy(); d["k"] = d.entity.str.split(":").str[2]; d["y"] = d.ts_utc.str[:4]
    v = {k: dict(zip(x.y, x.value.astype(float))) for k, x in d.groupby("k")}
    rows = [row(T, r.entity, "fuel_used", r.ts_utc, r.value, f"all generating companies, fuel used: {r.k} (MWh)", r.y) for r in d[d.k.isin(["other_renewables", "total", "coal"])].itertuples()]
    f = answer("q1204", "How much wood and other plant fuel did Britain's power stations burn in 2025, against 2010?", "", [], rows, [T],
               "DESNZ, DUKES 2026 Table 5.3: fuel used in UK electricity generation, all generating companies, MWh (the sheet's Mtoe times 11,630,000). The table's fuel 'other renewables' "
               "(renewable fuels other than hydro, wind and solar, which have lines of their own) is one line; wood and plant fuel are inside it and are not split from the rest, so the line stands in for them. Fuel burned, not "
               "electricity made.")
    o_, t_ = v["other_renewables"], v["total"]
    for y in sorted(o_):
        set_("q1204", f, f"other_renewables_mwh_{y}", o_[y]); set_("q1204", f, f"other_renewables_share_{y}", 100 * o_[y] / t_[y])
    set_("q1204", f, "change_pct", pc(o_["2025"], o_["2010"])); set_("q1204", f, "max_year", first_max(o_)); set_("q1204", f, "coal_2025", v["coal"]["2025"])
    set_("q1204", f, "gas_2025", v["gas"]["2025"]); set_("q1204", f, "other_renewables_over_coal_2025", o_["2025"] / v["coal"]["2025"] if v["coal"]["2025"] else -1)
    set_("q1204", f, "refused_in_part", "wood and plant fuel are not split from DESNZ's other renewables")
    A["q1204"]["sentence"] = (f"Answered in part (wood and plant fuel are not split from DESNZ's 'other renewables'): Britain's power stations burned {o_['2025'] / 1e6:.1f} TWh of "
                              f"other renewable fuel in 2025, {f['change_pct']:.0f}% more than in 2010 ({o_['2010'] / 1e6:.1f} TWh) and the most of any year held, "
                              f"{f['other_renewables_share_2025']:.1f}% of all fuel burned for power against {f['other_renewables_share_2010']:.1f}%. They burned no coal in 2025.")
    assert f["max_year"] == "2025" and v["coal"]["2025"] == 0

    # ---------------- q1205
    T = "desnz_uk_derated_capacity_annual"
    d = read(T, usecols=SER); d = d[d.entity.str.startswith("desnz_cap:all:") & (d.variable == "derated_capacity")].copy(); d["k"] = d.entity.str.split(":").str[2]; d["y"] = d.ts_utc.str[:4]
    v = {k: dict(zip(x.y, x.value.astype(float))) for k, x in d.groupby("k")}
    f = answer("q1205", "How much of the capacity Britain's grid could count on at the winter peak came from batteries in 2025, against 2020?",
               "Refused: DUKES Table 5.7, the ERW's copy of the UK's de-rated capacity, has no line for batteries (its storage line is pumped hydro), so the batteries' part of the capacity "
               "Britain could count on cannot be said from it. Its total de-rated capacity was 74.5 GW in 2025 against 76.7 GW in 2020.",
               [], [], [T], "", status="refused")
    set_("q1205", f, "battery_item_held", any("batter" in k for k in v))
    for k in ("total", "pumped_hydro", "solar", "offshore_wind", "onshore_wind", "ccgt_stations", "nuclear_stations"):
        if k in v:
            set_("q1205", f, f"{k}_2020", v[k]["2020"]); set_("q1205", f, f"{k}_2025", v[k]["2025"])
    set_("q1205", f, "total_change_pct", pc(v["total"]["2025"], v["total"]["2020"]))
    assert abs(v["total"]["2025"] / 1000 - 74.5) < 0.05 and abs(v["total"]["2020"] / 1000 - 76.7) < 0.05

    # ================= BK2. Plants, fuel and emissions
    # ---------------- q1206
    T = "eia_co2_state_annual"
    d = read(T, usecols=SER); p_ = d.entity.str.split(":")
    d["s"] = p_.str[1]; d["sec"] = p_.str[2]; d["fu"] = p_.str[3]; d["y"] = d.ts_utc.str[:4]
    d = d[d.sec.isin(["TC", "EC"]) & (d.fu == "TO") & d.y.isin(["2005", "2022"])].copy(); d["value"] = d.value.astype(float)
    v = {(r.s, r.sec, r.y): r.value for r in d.itertuples()}
    rows = [row(T, r.entity, "co2", r.ts_utc, r.value, f"{'transport' if r.sec == 'TC' else 'electric power'}, all fuels (tCO2)", f"{r.s} {r.y}") for r in d.itertuples()]
    f = answer("q1206", "In how many states did transport put out more CO2 than electricity did in 2022, against 2005?", "", [], rows, [T],
               "EIA's energy-related CO2 by state: the transportation sector (TC) against the electric power sector (EC), all fuels, tonnes; the 50 states and the District of Columbia. "
               "Electricity's CO2 is counted where the power is made, not where it is used, so a state that buys its power from others counts little of it.")
    states = sorted({s for s, _, _ in v if s != "US"}); n = {}
    for y in ("2005", "2022"):
        n[y] = [s for s in states if (s, "TC", y) in v and (s, "EC", y) in v and v[(s, "TC", y)] > v[(s, "EC", y)]]
        set_("q1206", f, f"states_transport_above_{y}", len(n[y])); set_("q1206", f, f"states_held_{y}", sum(1 for s in states if (s, "TC", y) in v and (s, "EC", y) in v))
        set_("q1206", f, f"us_transport_{y}", v[("US", "TC", y)]); set_("q1206", f, f"us_electric_{y}", v[("US", "EC", y)])
        set_("q1206", f, f"us_transport_above_{y}", bool(v[("US", "TC", y)] > v[("US", "EC", y)]))
    sw = [s for s in states if v.get((s, "TC", "2022"), 0) > v.get((s, "EC", "2022"), 0) and v.get((s, "TC", "2005"), 0) <= v.get((s, "EC", "2005"), 0)]
    set_("q1206", f, "switched", len(sw))
    A["q1206"]["sentence"] = (f"Transport put out more CO2 than electricity in {len(n['2022'])} of the 50 states and DC in 2022, against {len(n['2005'])} in 2005; {len(sw)} states "
                              f"crossed over. For the whole country transport led too: {v[('US', 'TC', '2022')] / 1e9:.2f} billion tonnes against {v[('US', 'EC', '2022')] / 1e9:.2f} "
                              f"billion for electricity, which in 2005 had led ({v[('US', 'EC', '2005')] / 1e9:.2f} billion against {v[('US', 'TC', '2005')] / 1e9:.2f}).")

    # ---------------- q1207
    T = "epa_ghgrp_power_co2"
    d = read(T, usecols=SER + ["node"]); d = d[d.variable == "co2_non_biogenic"].copy(); d["y"] = d.ts_utc.str[:4]; d["value"] = d.value.astype(float)
    c = d.groupby(["y", "entity"]).value.sum(); rows = []
    f = answer("q1207", "How many American power plants put out a million tonnes of CO2 or more in 2023, against 2010?", "", [], rows, [T],
               "EPA's Greenhouse Gas Reporting Program, power plants reporting under subpart D, their fossil (non-biogenic) CO2 a year, metric tons; a plant is a GHGRP facility. "
               "Only plants that report (25,000 tonnes CO2e or more) are held.")
    for y in [str(x) for x in range(2010, 2024)]:
        ys = c[y]; big = ys[ys >= 1e6]
        set_("q1207", f, f"plants_1mt_{y}", int(len(big))); set_("q1207", f, f"reporters_{y}", int(len(ys))); set_("q1207", f, f"co2_1mt_{y}", float(big.sum())); set_("q1207", f, f"co2_all_{y}", float(ys.sum()))
        rows.append(row(T, "ghgrp:plants_1mt", "count", f"{y}-01-01T00:00:00Z", len(big), "plants with 1,000,000 t CO2 or more", y))
    set_("q1207", f, "change_pct", pc(f["plants_1mt_2023"], f["plants_1mt_2010"])); set_("q1207", f, "share_co2_1mt_2023", 100 * f["co2_1mt_2023"] / f["co2_all_2023"])
    bigs = {y: f[f"plants_1mt_{y}"] for y in [str(x) for x in range(2010, 2024)]}
    set_("q1207", f, "min_year", first_min(bigs))
    A["q1207"]["sentence"] = (f"{f['plants_1mt_2023']} American power plants put out a million tonnes of CO2 or more in 2023, against {f['plants_1mt_2010']} in 2010 "
                              f"({-f['change_pct']:.1f}% fewer); they put out {f['share_co2_1mt_2023']:.0f}% of the CO2 of all reporting power plants. Their CO2 fell faster than their "
                              f"number: {f['co2_1mt_2023'] / 1e9:.2f} billion tonnes against {f['co2_1mt_2010'] / 1e9:.2f}, {-pc(f['co2_1mt_2023'], f['co2_1mt_2010']):.0f}% less.")
    assert pc(f['co2_1mt_2023'], f['co2_1mt_2010']) < f['change_pct']

    # ---------------- q1208
    T = "eia923_fuel_receipts"
    d = read(T); d = d[(d.x_fuel_group == "Coal") & (d.x_quantity_unit == "short_ton")].copy(); d["q_"] = d.x_quantity.astype(float)
    d["ms"] = d.x_coalmine_state.fillna("").astype(str).replace("nan", "").replace("", "(none)")
    st = d.groupby("ms").q_.sum().to_dict(); t_ = float(d.q_.sum())
    rows = [row(T, f"eia923r:minestate:{k}", "coal_receipts", "2025-01-01T00:00:00Z", st[k], "coal received by power plants in 2025, by the mine's state (short tons)", k) for k in order(st)[:10]]
    f = answer("q1208", "How much coal did America's power plants receive in 2025, and how much of it came from Wyoming?", "", [], rows, [T],
               "EIA-923 Schedule 2 (final 2025), each plant's coal receipts, short tons, by the state of the mine EIA records (x_coalmine_state); plants that report receipts "
               "(the larger ones). Coal bought and coal shipped from a plant's own stock are as EIA has them.")
    set_("q1208", f, "coal_tons", t_); set_("q1208", f, "wy_tons", st["WY"]); set_("q1208", f, "wy_share", 100 * st["WY"] / t_); set_("q1208", f, "receipts", int(len(d)))
    for i, k in enumerate(order(st)[:5]):
        set_("q1208", f, f"state{i + 1}", k); set_("q1208", f, f"state{i + 1}_tons", st[k])
    A["q1208"]["sentence"] = (f"America's power plants received {t_ / 1e6:.1f} million short tons of coal in 2025, and {st['WY'] / 1e6:.1f} million of it, "
                              f"{f['wy_share']:.1f}%, came from Wyoming's mines: more than the next six states together. West Virginia came second with {st['WV'] / 1e6:.1f} million.")
    assert order(st)[:2] == ["WY", "WV"] and st["WY"] > sum(st[k] for k in order(st)[1:7])

    # ---------------- q1209
    T = "eurostat_electricity_production_annual"
    d = read(T, usecols=SER + ["x_geo_code", "x_siec"]); d = d[d.x_siec.isin(["C0000X0350-0370", "TOTAL"])].copy(); d["y"] = d.ts_utc.str[:4]; d["value"] = d.value.astype(float)
    c = {g: dict(zip(x.y, x.value)) for g, x in d[d.x_siec != "TOTAL"].groupby("x_geo_code")}; tot = {g: dict(zip(x.y, x.value)) for g, x in d[d.x_siec == "TOTAL"].groupby("x_geo_code")}
    v24 = {g: c[g]["2024"] for g in EU27 if "2024" in c.get(g, {})}; o = order(v24)
    rows = [row(T, r.entity, "gross_electricity_production", r.ts_utc, r.value, f"gross production, {'solid fossil fuels' if r.x_siec != 'TOTAL' else 'all products'} (MWh)", f"{r.x_geo_code} {r.y}")
            for r in d[d.x_geo_code.isin(o[:5] + ["EU27_2020"]) & d.y.isin(["2014", "2024"])].itertuples()]
    f = answer("q1209", "Which EU country made the most electricity from coal in 2024, and how much against 2014?", "", [], rows, [T],
               "Eurostat nrg_bal_peh, gross electricity production from solid fossil fuels (SIEC C0000X0350-0370: hard coal, lignite and their products, manufactured gases apart), "
               "MWh, all producers; the share is of all gross production (TOTAL). The EU is EU27_2020.")
    for i, g in enumerate(o[:5]):
        set_("q1209", f, f"rank{i + 1}", g); set_("q1209", f, f"rank{i + 1}_mwh_2024", v24[g]); set_("q1209", f, f"rank{i + 1}_mwh_2014", c[g]["2014"])
        set_("q1209", f, f"rank{i + 1}_share_2024", 100 * v24[g] / tot[g]["2024"]); set_("q1209", f, f"rank{i + 1}_change_pct", pc(v24[g], c[g]["2014"]))
    eu = c["EU27_2020"]
    set_("q1209", f, "eu_2024", eu["2024"]); set_("q1209", f, "eu_2014", eu["2014"]); set_("q1209", f, "eu_change_pct", pc(eu["2024"], eu["2014"]))
    set_("q1209", f, "eu_share_2024", 100 * eu["2024"] / tot["EU27_2020"]["2024"]); set_("q1209", f, "eu_share_2014", 100 * eu["2014"] / tot["EU27_2020"]["2014"])
    set_("q1209", f, "top_share_of_eu_2024", 100 * v24[o[0]] / eu["2024"]); set_("q1209", f, "countries_zero_2024", sum(1 for x in v24.values() if x == 0))
    A["q1209"]["sentence"] = (f"Germany made the most electricity from coal in the EU in 2024, {v24['DE'] / 1e6:.1f} TWh, {-f['rank1_change_pct']:.0f}% less than in 2014 "
                              f"({c['DE']['2014'] / 1e6:.1f} TWh) and {f['rank1_share_2024']:.1f}% of its power. Poland came close behind with {v24['PL'] / 1e6:.1f} TWh, "
                              f"{f['rank2_share_2024']:.1f}% of its power. The whole EU made {eu['2024'] / 1e6:.1f} TWh from coal, {-f['eu_change_pct']:.0f}% less than in 2014, "
                              f"{f['eu_share_2024']:.1f}% of its electricity against {f['eu_share_2014']:.1f}%.")
    assert o[:2] == ["DE", "PL"]

    # ---------------- q1210
    T, T2 = "lbnl_wind_capacity_factors", "eia923_plant_fuel_monthly"
    w = read(T, usecols=SER); w["p"] = w.entity.str.split(":").str[1]; cf = dict(zip(w.p, w.value.astype(float)))
    st = {}
    for ch_ in read(T2, usecols=["entity", "geo"], chunks=True):
        ch_ = ch_.copy(); ch_["p"] = ch_.entity.str.split(":").str[1]; ch_ = ch_[ch_.p.isin(list(cf))].drop_duplicates("p")
        for r in ch_.itertuples():
            if r.p not in st:
                st[r.p] = str(r.geo)[3:]
    by = {}
    for p, x in cf.items():
        if p in st:
            by.setdefault(st[p], []).append(x)
    med = {s: float(pd.Series(x).median()) for s, x in by.items() if len(x) >= 10}; o = order(med)
    rows = [row(T, f"lbnl_wind:state:{s}", "capacity_factor", "2025-01-01T00:00:00Z", med[s], "median capacity factor of the state's wind plants, 2025 (ratio)", f"{s} ({len(by[s])} plants)")
            for s in o]
    f = answer("q1210", "In which state did America's wind farms run hardest in 2025?", "", [], rows, [T, T2],
               "Berkeley Lab's 2025 capacity factors of land-based wind plants (energy made over what the capacity could make all year); a plant is placed in its state by its EIA plant "
               "code in EIA-923 (the second table). Each state's median plant, states with ten plants or more. A year's wind and curtailment move the figures; one year only.")
    for i, s in enumerate(o[:5]):
        set_("q1210", f, f"rank{i + 1}", s); set_("q1210", f, f"rank{i + 1}_median", med[s]); set_("q1210", f, f"rank{i + 1}_plants", len(by[s]))
    set_("q1210", f, "lowest", o[-1]); set_("q1210", f, "lowest_median", med[o[-1]]); set_("q1210", f, "states_10", len(med))
    set_("q1210", f, "plants", len(cf)); set_("q1210", f, "plants_placed", sum(1 for p in cf if p in st)); set_("q1210", f, "us_median", float(pd.Series(list(cf.values())).median()))
    A["q1210"]["sentence"] = (f"South Dakota's wind farms ran hardest in 2025: its median plant made {100 * med['SD']:.1f}% of what it could have running flat out all year, "
                              f"against {100 * f['us_median']:.1f}% for the country's median plant. North Dakota ({100 * med['ND']:.1f}%) and Nebraska ({100 * med['NE']:.1f}%) came "
                              f"next; Massachusetts was lowest ({100 * med['MA']:.1f}%), among the {len(med)} states with ten plants or more.")
    assert o[:3] == ["SD", "ND", "NE"] and o[-1] == "MA"

    # ================= BK3. Data, factories and federal power
    # ---------------- q1211
    T = "census_cbp_hosting_annual"
    d = read(T, usecols=SER); d["y"] = d.ts_utc.str[:4]; s = d.assign(value=d.value.astype(float)).groupby(["variable", "y"]).value.sum()
    rows = [row(T, "census_cbp_518210:us", var, f"{y}-01-01T00:00:00Z", s[(var, y)], f"the states and DC summed: {var}", y) for (var, y) in s.index if var != "annual_payroll"]
    f = answer("q1211", "How many data hosting businesses were there in America in 2023, against 2012, and how many people did each employ on average?", "", [], rows, [T],
               "Census Bureau, County Business Patterns, NAICS 518210 (data processing, hosting and related services; from 2022 also computing infrastructure providers, so 2022 on is not "
               "strictly the same industry), establishments (a site, not a company) and employment in mid-March, the states and DC summed. The Bureau adds noise to employment.")
    for y in [str(x) for x in range(2012, 2024)]:
        set_("q1211", f, f"establishments_{y}", s[("establishments", y)]); set_("q1211", f, f"employment_{y}", s[("employment", y)])
        set_("q1211", f, f"per_establishment_{y}", s[("employment", y)] / s[("establishments", y)]); set_("q1211", f, f"payroll_per_employee_{y}", s[("annual_payroll", y)] / s[("employment", y)])
    set_("q1211", f, "establishments_change_pct", pc(s[("establishments", "2023")], s[("establishments", "2012")]))
    set_("q1211", f, "employment_change_pct", pc(s[("employment", "2023")], s[("employment", "2012")]))
    A["q1211"]["sentence"] = (f"America had {s[('establishments', '2023')]:,.0f} data processing and hosting establishments in 2023, {f['establishments_change_pct']:.0f}% more than in 2012 "
                              f"({s[('establishments', '2012')]:,.0f}); each employed {f['per_establishment_2023']:.1f} people on average, against {f['per_establishment_2012']:.1f}. "
                              f"Payroll a worker was {f['payroll_per_employee_2023']:,.0f} dollars in 2023 against {f['payroll_per_employee_2012']:,.0f} (not adjusted for inflation).")

    # ---------------- q1212
    T = "eia_mecs_manufacturing"
    d = read(T, usecols=SER + ["node"]); d = d[d.entity.str.startswith("mecs:us_")].copy(); d["k"] = d.entity.str[8:]
    v = {(r.k, r.variable): float(r.value) for r in d.itertuples()}; nm = dict(zip(d.k, d.node))
    three = {k: x for (k, var), x in v.items() if var == "elec_net_demand" and len(k) == 3 and k.isdigit()}; o = order(three)
    rows = [row(T, f"mecs:us_{k}", "elec_net_demand", "2022-01-01T00:00:00Z", three[k], "net demand for electricity (MWh)", nm[k]) for k in o]
    rows += [row(T, "mecs:us_total", var, "2022-01-01T00:00:00Z", v[("total", var)], f"all manufacturing: {var}", "total") for var in ("fuel_total", "fuel_net_electricity", "fuel_natural_gas", "elec_net_demand")]
    f = answer("q1212", "How much of the energy American factories used in 2022 was electricity, and which industry used the most of it?", "", [], rows, [T],
               "EIA's Manufacturing Energy Consumption Survey 2022: Table 3.2's fuel consumption, TBtu (net electricity counted at 3,412 Btu a kWh, as EIA counts it; byproduct fuels "
               "partly twice, as EIA notes), and Table 11.1's net demand for electricity by three-digit NAICS industry, MWh.")
    set_("q1212", f, "fuel_total_tbtu", v[("total", "fuel_total")]); set_("q1212", f, "net_electricity_tbtu", v[("total", "fuel_net_electricity")])
    set_("q1212", f, "electricity_share", 100 * v[("total", "fuel_net_electricity")] / v[("total", "fuel_total")])
    set_("q1212", f, "natural_gas_share", 100 * v[("total", "fuel_natural_gas")] / v[("total", "fuel_total")]); set_("q1212", f, "elec_net_demand_total", v[("total", "elec_net_demand")])
    for i, k in enumerate(o[:5]):
        set_("q1212", f, f"rank{i + 1}", nm[k]); set_("q1212", f, f"rank{i + 1}_mwh", three[k]); set_("q1212", f, f"rank{i + 1}_share", 100 * three[k] / v[("total", "elec_net_demand")])
    set_("q1212", f, "industries_3digit", len(three)); set_("q1212", f, "sum_3digit_over_total", sum(three.values()) / v[("total", "elec_net_demand")])
    A["q1212"]["sentence"] = (f"Electricity was {f['electricity_share']:.1f}% of the energy American factories used in 2022 ({v[('total', 'fuel_net_electricity')]:,.0f} of "
                              f"{v[('total', 'fuel_total')]:,.0f} TBtu; natural gas was {f['natural_gas_share']:.0f}%). Chemicals used the most of it, {three[o[0]] / 1e6:.1f} TWh, "
                              f"{f['rank1_share']:.1f}% of factories' electricity, twice the next, primary metals ({three[o[1]] / 1e6:.1f} TWh).")
    assert nm[o[0]] == "Chemicals" and nm[o[1]] == "Primary Metals" and three[o[0]] > 2 * three[o[1]]

    # ---------------- q1213
    T = "eia_gas_interstate_annual"
    d = read(T, usecols=SER); d = d[d.entity.str.startswith("eia_gas_interstate:MIR:S") & d.entity.str.endswith("-Z0S")].copy()
    d["s"] = d.entity.str.split(":").str[2].str[1:3]; d["y"] = d.ts_utc.str[:4]
    rc = {s: dict(zip(x.y, x.value.astype(float))) for s, x in d.groupby("s")}
    v24 = {s: x["2024"] for s, x in rc.items() if "2024" in x}; o = order(v24); v14 = {s: x["2014"] for s, x in rc.items() if "2014" in x}
    rows = [row(T, r.entity, "receipts", r.ts_utc, r.value, "natural gas received from other states (MMcf)", f"{r.s} {r.y}") for r in d[d.s.isin(o[:5]) & d.y.isin(["2014", "2024"])].itertuples()]
    f = answer("q1213", "Which state received the most natural gas from other states in 2024, against 2014?", "", [], rows, [T],
               "EIA's natural gas interstate movements, each state's receipts from all other states (EIA's total, Z0S), MMcf. Gas that only passes through a state on its way elsewhere "
               "counts as received, so a corridor state can receive far more than it uses.")
    for i, s in enumerate(o[:5]):
        set_("q1213", f, f"rank{i + 1}", s); set_("q1213", f, f"rank{i + 1}_mmcf_2024", v24[s]); set_("q1213", f, f"rank{i + 1}_mmcf_2014", rc[s].get("2014", -1))
    set_("q1213", f, "top_2014", first_max(v14)); set_("q1213", f, "top_2014_mmcf", v14[first_max(v14)]); set_("q1213", f, "states_2024", len(v24))
    set_("q1213", f, "top_change_pct", pc(v24[o[0]], rc[o[0]]["2014"]))
    A["q1213"]["sentence"] = (f"Mississippi received the most natural gas from other states in 2024, {v24['MS'] / 1e6:.2f} trillion cubic feet, {f['top_change_pct']:.0f}% more than in 2014 "
                              f"({rc['MS']['2014'] / 1e6:.2f} tcf), when it also led; gas passing through counts as received. Louisiana ({v24['LA'] / 1e6:.2f} tcf) and Alabama "
                              f"({v24['AL'] / 1e6:.2f}) came next.")
    assert o[:3] == ["MS", "LA", "AL"] and f["top_2014"] == "MS"

    # ---------------- q1214
    T = "usgs_mcs_critical_minerals"
    d = read(T, usecols=SER); d = d[d.entity.str.startswith("usgs_mcs:lithium:") & (d.variable == "production")].copy(); d["c"] = d.entity.str.split(":").str[2]; d["y"] = d.ts_utc.str[:4]
    p_ = {c_: dict(zip(x.y, x.value.astype(float))) for c_, x in d.groupby("c")}; w_ = p_["world_total"]
    rows = [row(T, r.entity, "production", r.ts_utc, r.value, "lithium mine production (t of lithium content)", f"{r.c} {r.y}") for r in d.itertuples()]
    f = answer("q1214", "How much lithium did the world mine in 2025, against 2021?", "", [], rows, [T],
               "USGS Mineral Commodity Summaries 2026, lithium, world mine production by country, metric tons of lithium content (USGS rounds the world total; 2025 is its estimate). "
               "The table holds 2024 and 2025 only, so 2021 is not answered; 2024 is given beside.")
    set_("q1214", f, "world_2025", w_["2025"]); set_("q1214", f, "world_2024", w_["2024"]); set_("q1214", f, "world_change_pct", pc(w_["2025"], w_["2024"]))
    set_("q1214", f, "years_held", ";".join(sorted(w_))); set_("q1214", f, "held_2021", "2021" in w_)
    c25 = {k: x["2025"] for k, x in p_.items() if k != "world_total" and "2025" in x}; o = order(c25)
    for i, k in enumerate(o[:4]):
        set_("q1214", f, f"rank{i + 1}", k); set_("q1214", f, f"rank{i + 1}_t_2025", c25[k]); set_("q1214", f, f"rank{i + 1}_t_2024", p_[k].get("2024", -1))
    set_("q1214", f, "top_share_2025", 100 * c25[o[0]] / w_["2025"]); set_("q1214", f, "mali_2024", p_["mali"]["2024"]); set_("q1214", f, "mali_2025", p_["mali"]["2025"])
    set_("q1214", f, "refused_in_part", "2021 is not held; the table holds 2024 and 2025")
    A["q1214"]["sentence"] = (f"Answered in part (2021 is not held; the table starts in 2024): the world mined {w_['2025']:,.0f} tonnes of lithium in 2025 by USGS's estimate, "
                              f"{f['world_change_pct']:.0f}% more than in 2024 ({w_['2024']:,.0f}). Australia mined the most, {c25['australia']:,.0f} tonnes "
                              f"({f['top_share_2025']:.0f}%), then China ({c25['china']:,.0f}) and Chile ({c25['chile']:,.0f}); Mali went from {p_['mali']['2024']:,.0f} to "
                              f"{p_['mali']['2025']:,.0f}.")
    assert o[:3] == ["australia", "china", "chile"]

    # ---------------- q1215
    T = "wapa_energy_sales_annual"
    d = read(T, usecols=SER); d = d[(d.entity == "wapa_proj:wapa_total") & (d.variable == "energy_sold")].copy(); d["fy"] = (d.ts_utc.str[:4].astype(int) + 1).astype(str)
    e = dict(zip(d.fy, d.value.astype(float)))
    rows = [row(T, r.entity, "energy_sold", r.ts_utc, r.value, "WAPA's energy sold, all projects (MWh)", f"FY {r.fy}") for r in d.itertuples()]
    f = answer("q1215", "How much electricity did the federal dams of the West (the Western Area Power Administration) sell in the newest fiscal year held, against the first?", "", [], rows, [T],
               "WAPA's Rates and Sales Data: energy sold by all its projects, MWh, federal fiscal years (October to September), FY 2008 to FY 2025. WAPA markets the power of federal "
               "dams; the table gives no reason for a year's rise or fall.")
    for y in sorted(e):
        set_("q1215", f, f"mwh_fy{y}", e[y])
    set_("q1215", f, "first_fy", min(e)); set_("q1215", f, "last_fy", max(e)); set_("q1215", f, "change_pct", pc(e[max(e)], e[min(e)]))
    set_("q1215", f, "min_fy", first_min(e)); set_("q1215", f, "max_fy", first_max(e))
    A["q1215"]["sentence"] = (f"The Western Area Power Administration sold {e['2025'] / 1e6:.1f} TWh of electricity in fiscal year 2025, {-f['change_pct']:.0f}% less than in FY 2008 "
                              f"({e['2008'] / 1e6:.1f} TWh), the first year held. Its sales peaked in FY 2011 ({e['2011'] / 1e6:.1f} TWh) and were lowest in FY 2022 "
                              f"({e['2022'] / 1e6:.1f} TWh).")
    assert f["max_fy"] == "2011" and f["min_fy"] == "2022" and f["last_fy"] == "2025" and f["first_fy"] == "2008"

    # ================= BK4. Abroad
    # ---------------- q1216
    T = "statat_austria_electricity_annual"
    d = read(T, usecols=SER); d = d[d.variable == "transformation_output"].copy(); d["y"] = d.ts_utc.str[:4]; d["value"] = d.value.astype(float)
    hy = d[d.entity.str.endswith(":hydropower")].groupby("y").value.sum().to_dict(); t_ = dict(zip(d[d.entity == "statat_ele:at"].y, d[d.entity == "statat_ele:at"].value))
    sh = {y: 100 * hy[y] / t_[y] for y in t_ if y in hy}
    rows = [row(T, "statat_ele:hydropower", "transformation_output", f"{y}-01-01T00:00:00Z", hy[y], "hydropower's output, public plants and autoproducers (MWh)", y) for y in sorted(hy)]
    rows += [row(T, "statat_ele:at", "transformation_output", f"{y}-01-01T00:00:00Z", t_[y], "all electricity made (MWh)", y) for y in sorted(t_)]
    f = answer("q1216", "How much of Austria's electricity came from hydropower in 2024, against 1970?", "", [], rows, [T],
               "Statistics Austria's energy balance, sheet Electricity: hydropower's transformation output (public plants and autoproducers, every size) over all electricity made "
               "(transformation output), MWh. A dry or wet year moves the share.")
    for y in sorted(sh):
        set_("q1216", f, f"hydro_share_{y}", sh[y]); set_("q1216", f, f"hydro_mwh_{y}", hy[y])
    set_("q1216", f, "total_2024", t_["2024"]); set_("q1216", f, "total_1970", t_["1970"]); set_("q1216", f, "share_min_year", first_min(sh)); set_("q1216", f, "share_max_year", first_max(sh))
    set_("q1216", f, "hydro_change_pct", pc(hy["2024"], hy["1970"]))
    A["q1216"]["sentence"] = (f"Hydropower made {sh['2024']:.1f}% of Austria's electricity in 2024, against {sh['1970']:.1f}% in 1970. Its output more than doubled "
                              f"({hy['2024'] / 1e6:.1f} TWh against {hy['1970'] / 1e6:.1f}), but all electricity made grew faster ({t_['2024'] / 1e6:.1f} TWh against "
                              f"{t_['1970'] / 1e6:.1f}). The share was highest in 1988 ({sh['1988']:.1f}%) and lowest in 2022 ({sh['2022']:.1f}%).")
    assert f["share_max_year"] == "1988" and f["share_min_year"] == "2022" and hy["2024"] > 2 * hy["1970"]

    # ---------------- q1217
    T = "statec_lu_electricity_generation_annual"
    d = read(T, usecols=SER); d["k"] = d.entity.str.split(":").str[2]; d["y"] = d.ts_utc.str[:4]
    v = {k: dict(zip(x.y, x.value.astype(float))) for k, x in d.groupby("k")}; g = v["l01"]
    KEEP = (("sl03", "hydro"), ("sl04", "wind"), ("sl05", "solar"), ("sl06", "thermal"), ("sl07", "chp"), ("sssl01", "pumping"), ("l02", "net"))
    rows = [row(T, r.entity, "electricity_generation", r.ts_utc, r.value, f"STATEC {r.k} (MWh)", r.y) for r in d[d.k.isin(["l01"] + [k for k, _ in KEEP]) & d.y.isin(["2010", "2024"])].itertuples()]
    f = answer("q1217", "How much electricity did Luxembourg make in 2024, against the year it made the most, and from what?", "", [], rows, [T],
               "STATEC, LUSTAT DF_A4203: gross generation (L01), MWh; by plant type, net (SL03 to SL07). Hydro's gross generation (SSL01) has a part STATEC marks 'of which "
               "pumping' (SSSL01): pumped storage, whose water is first pumped uphill with electricity. Thermal is not held for 2024.")
    set_("q1217", f, "gross_2024", g["2024"]); set_("q1217", f, "gross_max_year", first_max(g)); set_("q1217", f, "gross_max", g[first_max(g)]); set_("q1217", f, "gross_vs_max_pct", pc(g["2024"], g[first_max(g)]))
    for k, nm_ in KEEP:
        if "2024" in v.get(k, {}):
            set_("q1217", f, f"{nm_}_2024", v[k]["2024"])
    set_("q1217", f, "hydro_gross_2024", v["ssl01"]["2024"])
    set_("q1217", f, "net_max_year", first_max(v["l02"])); set_("q1217", f, "net_max", v["l02"][first_max(v["l02"])])
    A["q1217"]["sentence"] = (f"Luxembourg made {g['2024'] / 1e3:,.0f} GWh of electricity in 2024, {-f['gross_vs_max_pct']:.0f}% less than in 2010, its most "
                              f"({g['2010'] / 1e3:,.0f} GWh). Hydro made {v['ssl01']['2024'] / 1e3:,.0f} GWh gross, "
                              f"{v['sssl01']['2024'] / 1e3:,.0f} GWh of it pumped storage; combined heat and power made {v['sl07']['2024'] / 1e3:,.0f}, wind {v['sl04']['2024'] / 1e3:,.0f} "
                              f"and solar {v['sl05']['2024'] / 1e3:,.0f}.")
    assert f["gross_max_year"] == "2010" and "2024" not in v.get("sl06", {})

    # ---------------- q1218
    T = "statbel_be_electricity_production_annual"
    d = read(T, usecols=SER); d["k"] = d.entity.str.split(":", n=2).str[2]; d["y"] = d.ts_utc.str[:4]
    v = {k: dict(zip(x.y, x.value.astype(float))) for k, x in d.groupby("k")}; s, t_ = v["renewables_and_biofuels:solar_photovoltaic"], v["total"]
    rows = [row(T, r.entity, "gross_electricity_production", r.ts_utc, r.value, f"gross production, {r.k.split(':')[-1].replace('_', ' ')} (MWh)", r.y)
            for r in d[d.k.isin(["renewables_and_biofuels:solar_photovoltaic", "total", "nuclear_energy:nuclear_energy"])].itertuples()]
    f = answer("q1218", "How much of Belgium's electricity came from the sun in 2025, against 2018?", "", [], rows, [T],
               "Statbel, gross electricity production by energy product, solar photovoltaic over the total, MWh (GWh times 1,000), 2018 to 2025. Gross production counts what plants "
               "use themselves; rooftop panels are as Statbel counts them.")
    for y in sorted(s):
        set_("q1218", f, f"solar_mwh_{y}", s[y]); set_("q1218", f, f"solar_share_{y}", 100 * s[y] / t_[y]); set_("q1218", f, f"total_mwh_{y}", t_[y])
    set_("q1218", f, "solar_change_pct", pc(s["2025"], s["2018"])); set_("q1218", f, "nuclear_share_2025", 100 * v["nuclear_energy:nuclear_energy"]["2025"] / t_["2025"])
    A["q1218"]["sentence"] = (f"The sun made {f['solar_share_2025']:.1f}% of Belgium's electricity in 2025, against {f['solar_share_2018']:.1f}% in 2018: {s['2025'] / 1e6:.2f} TWh "
                              f"against {s['2018'] / 1e6:.2f}, {f['solar_change_pct']:.0f}% more, while all production fell from {t_['2018'] / 1e6:.1f} TWh to {t_['2025'] / 1e6:.1f}. "
                              f"Nuclear still made {f['nuclear_share_2025']:.1f}%.")

    # ---------------- q1219
    T = "asub_aland_electricity_sales_annual"
    d = read(T, usecols=SER); d = d[d.entity == "asub:ax:aland:total"].copy(); d["y"] = d.ts_utc.str[:4]; s = dict(zip(d.y, d.value.astype(float)))
    rows = [row(T, r.entity, "sales", r.ts_utc, r.value, "electricity sold on Aland, all distributors (MWh)", r.y) for r in d.itertuples()]
    f = answer("q1219", "How much electricity was sold on Åland in 2025, against 1980, and in which year the most?", "", [], rows, [T],
               "Statistics and Research Aland (ASUB), table MI010: electricity sold by Aland's distributors, all sectors, MWh (GWh times 1,000); held for 1980, 1985, 1990 and every "
               "year from 1994. Exports apart.")
    set_("q1219", f, "sales_2025", s["2025"]); set_("q1219", f, "sales_1980", s["1980"]); set_("q1219", f, "change_pct", pc(s["2025"], s["1980"]))
    set_("q1219", f, "max_year", first_max(s)); set_("q1219", f, "max", s[first_max(s)]); set_("q1219", f, "years", len(s)); set_("q1219", f, "vs_max_pct", pc(s["2025"], s[first_max(s)]))
    A["q1219"]["sentence"] = (f"{s['2025'] / 1e3:,.0f} GWh of electricity was sold on Åland in 2025, {s['2025'] / s['1980']:.1f} times the {s['1980'] / 1e3:,.0f} GWh of 1980. "
                              f"The most was sold in {f['max_year']}, {s[f['max_year']] / 1e3:,.0f} GWh; 2025 was {-f['vs_max_pct']:.0f}% below it.")
    assert f["max_year"] == "2021"

    # ---------------- q1220
    T = "edf_sei_islands_electricity_annual"
    d = read(T, usecols=SER); p_ = d.entity.str.split(":"); d["t"] = p_.str[1]; d["k"] = p_.str[2]; d["y"] = d.ts_utc.str[:4]
    v = {(t, k): dict(zip(x.y, x.value.astype(float))) for (t, k), x in d.groupby(["t", "k"])}
    REN = ("bioenergy", "hydro", "solar", "wind", "geothermal"); terr = sorted({t for t, _ in v}); sh = {}
    TN = {"corsica": "Corsica", "french_guiana": "French Guiana", "guadeloupe": "Guadeloupe", "iles_du_ponant": "the Ponant islands", "martinique": "Martinique",
          "reunion": "Réunion", "saint_barthelemy": "Saint-Barthélemy", "saint_martin": "Saint-Martin", "saint_pierre_miquelon": "Saint-Pierre-et-Miquelon"}
    rows = []
    for t in terr:
        for y in ("2018", "2024"):
            if y in v.get((t, "total"), {}):
                ren = sum(v[(t, k)].get(y, 0) for k in REN if (t, k) in v); sh[(t, y)] = 100 * ren / v[(t, "total")][y]
                rows.append(row(T, f"edf_sei:{t}:renewables", "share", f"{y}-01-01T00:00:00Z", sh[(t, y)], "renewables' share of supply (%)", f"{t} {y}"))
    f = answer("q1220", "Which of France's island territories made the largest share of its electricity from renewables in 2024, against 2018?", "", [], rows, [T],
               "EDF SEI, net electricity injected into each island grid by source, MWh: renewables (bioenergy, hydro, solar, wind, geothermal) over the grid's total supply "
               "(Corsica's includes its links). The table does not say where bioenergy's fuel came from.")
    for (t, y), x in sorted(sh.items()):
        set_("q1220", f, f"ren_share_{t}_{y}", x)
    s24 = {t: sh[(t, "2024")] for t in terr if (t, "2024") in sh}; o = order(s24)
    set_("q1220", f, "top", o[0]); set_("q1220", f, "top_2024", s24[o[0]]); set_("q1220", f, "top_2018", sh.get((o[0], "2018"), -1)); set_("q1220", f, "lowest", o[-1])
    set_("q1220", f, "territories", len(s24))
    chg = {t: s24[t] - sh[(t, "2018")] for t in s24 if (t, "2018") in sh}
    set_("q1220", f, "most_gain", first_max(chg)); set_("q1220", f, "most_gain_pts", chg[first_max(chg)])
    A["q1220"]["sentence"] = (f"Réunion made the largest share of its electricity from renewables in 2024 among France's island grids, {s24['reunion']:.1f}%, against "
                              f"{sh[('reunion', '2018')]:.1f}% in 2018, the largest rise of the {len(chg)} held for both years. In 2018 French Guiana had led ({sh[('french_guiana', '2018')]:.1f}%; "
                              f"{s24['french_guiana']:.1f}% in 2024); Saint-Barthélemy and Saint-Pierre-et-Miquelon made none.")
    set_("q1220", f, "territories_both_years", len(chg))
    assert len(chg) == 8 and o[0] == "reunion" and f["most_gain"] == "reunion" and s24["saint_barthelemy"] == 0 and s24["saint_pierre_miquelon"] == 0
    assert first_max({t: sh[(t, "2018")] for t in terr if (t, "2018") in sh}) == "french_guiana"
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bk.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBK.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
