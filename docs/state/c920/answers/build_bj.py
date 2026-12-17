"""Chain 920, Part BJ, route 1: answer the twenty questions of questions_bj.md (q1181 to q1200) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1181.csv to q1200.csv,
their .py and .do files, and answersBJ.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bj.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1181, 1201)]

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
    GRID = {"caiso": "California (CAISO)", "ercot": "Texas (ERCOT)", "isone": "New England (ISO-NE)", "miso": "the Midwest (MISO)", "nyiso": "New York (NYISO)",
            "pjm": "the mid-Atlantic (PJM)", "spp": "the central plains (SPP)"}

    # ================= BJ1. Winter and the plants
    # ---------------- q1181
    T = "noaa_grid_weather_hourly"
    parts = []
    for ch in read(T, usecols=SER, chunks=True):
        parts.append(ch[(ch.variable == "temperature_f") & (ch.ts_utc.str[5:7] == "12")])
    d = pd.concat(parts).sort_values(["entity", "ts_utc"], kind="stable")
    d["g"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]; d["value"] = d.value.astype(float)
    mean = d.groupby(["g", "y"]).value.mean(); hrs = d.groupby(["g", "y"]).size()
    rows = [row(T, f"iso:{g}", "temperature_f", f"{y}-12-01T00:00:00Z", v, "December's mean of the hourly temperatures held (degF)", f"{g} {y} ({hrs[(g, y)]} hours)")
            for (g, y), v in mean.items()]
    f = answer("q1181", "In which grid's area was December 2025 colder than the Decembers of 2019 to 2024, by the month's mean temperature, and by how much?", "", [], rows, [T],
               "NOAA's hourly readings (ISD-Lite) at five airports a grid, weighted as the ERW weights them, degrees F; December's mean over its hours held (UTC hours), 2019 to 2025; "
               "2025 against the mean of the six Decembers before. Five airports stand for each grid's area, not every place in it. December 2026 is not complete and is not compared.")
    diff = {}
    for g in sorted(GRID):
        m = {y: float(mean[(g, y)]) for y in mean[g].index if y <= "2025"}
        for y in sorted(m):
            set_("q1181", f, f"dec_mean_{g}_{y}", m[y]); set_("q1181", f, f"dec_hours_{g}_{y}", int(hrs[(g, y)]))
        diff[g] = m["2025"] - float(pd.Series([m[y] for y in m if y < "2025"]).mean())
        set_("q1181", f, f"dec2025_minus_2019_2024_{g}", diff[g]); rk = rank(m, "2025", False)
        set_("q1181", f, f"rank_cold_2025_{g}", rk[0]); set_("q1181", f, f"coldest_dec_{g}", rk[1])
        d25 = d[(d.g == g) & (d.y == "2025")]; i = d25.value.idxmin()
        set_("q1181", f, f"min_2025_{g}", float(d25.loc[i, "value"])); set_("q1181", f, f"min_2025_at_{g}", d25.loc[i, "ts_utc"])
        rows.append(row(T, f"iso:{g}", "temperature_f", d25.loc[i, "ts_utc"], d25.loc[i, "value"], "December 2025's coldest hour (degF)", g))
        if (g, "2026") in hrs.index:
            set_("q1181", f, f"dec_hours_{g}_2026", int(hrs[(g, "2026")]))
    set_("q1181", f, "grids", len(diff)); set_("q1181", f, "most_below", first_min(diff)); set_("q1181", f, "most_above", first_max(diff))
    set_("q1181", f, "grids_colder_than_usual", sum(1 for v in diff.values() if v < 0))
    cold = [g for g in sorted(GRID) if f[f"rank_cold_2025_{g}"] == 1]
    A["q1181"]["sentence"] = (f"December 2025 was the coldest of the seven Decembers held (2019 to 2025) in four grids' areas, each 5.5F to 7F below its 2019 to 2024 mean: "
                              f"New York's (NYISO, a mean of {f['dec_mean_nyiso_2025']:.1f}F, {-f['dec2025_minus_2019_2024_nyiso']:.1f}F below), the Midwest's (MISO, "
                              f"{-f['dec2025_minus_2019_2024_miso']:.1f}F below), the mid-Atlantic's (PJM, {-f['dec2025_minus_2019_2024_pjm']:.1f}F) and New England's (ISO-NE, "
                              f"{-f['dec2025_minus_2019_2024_isone']:.1f}F). California's was {f['dec2025_minus_2019_2024_caiso']:.1f}F warmer than usual.")
    assert cold == ["isone", "miso", "nyiso", "pjm"], cold
    assert all(-7 < f[f"dec2025_minus_2019_2024_{g}"] < -5.5 for g in cold) and f["dec2025_minus_2019_2024_caiso"] > 0

    # ---------------- q1182
    T, T2 = "eia_heat_rates_annual", "eia_power_costs_annual"
    h = read(T2, usecols=SER); h["y"] = h.ts_utc.str[:4]
    h = h[(h.variable == "tested_heat_rate") & h.entity.str.endswith(":natural_gas")].copy(); h["pm"] = h.entity.str.split(":").str[2]
    op = read(T, usecols=SER); op = op[op.entity == "eia_epa_heat_rate:natural_gas"].copy(); op["y"] = op.ts_utc.str[:4]
    rows = [row(T2, r.entity, "tested_heat_rate", r.ts_utc, r.value, f"tested heat rate, {r.pm}, natural gas (MMBtu a MWh)", r.y) for r in h.itertuples()]
    rows += [row(T, r.entity, "heat_rate", r.ts_utc, r.value, "average operating heat rate, natural gas plants (MMBtu a MWh)", r.y) for r in op.itertuples()]
    f = answer("q1182", "How much more fuel did America's gas turbines (peakers) burn for each kWh in 2025 than its combined-cycle gas plants, against 2015?", "", [], rows, [T, T2],
               "EIA's Electric Power Annual: eia_heat_rates_annual holds the operating heat rate by fuel only (Table 8.1), so the gas turbines' and combined-cycle plants' are the tested heat "
               "rates by prime mover (Table 8.2, in eia_power_costs_annual), natural gas, MMBtu a MWh (Btu a kWh over 1,000): a unit's rate when tested, not as it runs. Utilities and "
               "independent power producers; combined heat and power excluded.")
    t = {pm: dict(zip(g.y, g.value.astype(float))) for pm, g in h.groupby("pm")}
    gt, cc = t["gas_turbine"], t["combined_cycle"]
    for y in sorted(gt):
        set_("q1182", f, f"gt_{y}", gt[y]); set_("q1182", f, f"cc_{y}", cc[y]); set_("q1182", f, f"gt_over_cc_pct_{y}", pc(gt[y], cc[y]))
    for r in op.sort_values("y").itertuples():
        set_("q1182", f, f"gas_operating_{r.y}", float(r.value))
    set_("q1182", f, "gt_change_pct", pc(gt["2025"], gt["2015"])); set_("q1182", f, "cc_change_pct", pc(cc["2025"], cc["2015"]))
    set_("q1182", f, "ic_2025", t["internal_combustion"]["2025"]); set_("q1182", f, "steam_2025", t["steam_generator"]["2025"])
    A["q1182"]["sentence"] = (f"A gas turbine (a peaker) burned {f['gt_over_cc_pct_2025']:.0f}% more fuel for each kWh in 2025 than a combined-cycle gas plant, by their tested heat rates: "
                              f"{f['gt_2025'] * 1000:,.0f} Btu against {f['cc_2025'] * 1000:,.0f}. In 2015 the gap was {f['gt_over_cc_pct_2015']:.0f}% ({f['gt_2015'] * 1000:,.0f} against "
                              f"{f['cc_2015'] * 1000:,.0f}); each fell a little ({f['gt_change_pct']:+.1f}% and {f['cc_change_pct']:+.1f}%).")

    # ---------------- q1183
    T = "eia_capacity_factors_annual"
    d = read(T, usecols=SER); d = d[(d.variable == "capacity_factor") & d.entity.isin(["eia_epa_cf:natural_gas:combined_cycle", "eia_epa_cf:coal:all"])].copy()
    d["y"] = d.ts_utc.str[:4]; d["k"] = d.entity.str.split(":").str[1]
    rows = [row(T, r.entity, "capacity_factor", r.ts_utc, r.value, f"{'combined-cycle gas' if r.k == 'natural_gas' else 'coal'}: capacity factor", r.y) for r in d.itertuples()]
    f = answer("q1183", "How hard did America's combined-cycle gas plants run in 2025 against its coal plants, and in which year since 2015 did the gap open widest?", "", [], rows, [T],
               "EIA's Electric Power Annual, Tables 4.8.A and 4.8.B: capacity factors of utility-scale generators a year (the energy made over what the capacity could make running all year), "
               "natural gas combined cycle against coal, 2015 to 2025.")
    cf = {k: dict(zip(g.y, g.value.astype(float))) for k, g in d.groupby("k")}
    gap = {}
    for y in sorted(cf["coal"]):
        gap[y] = cf["natural_gas"][y] - cf["coal"][y]
        set_("q1183", f, f"cc_{y}", cf["natural_gas"][y]); set_("q1183", f, f"coal_{y}", cf["coal"][y]); set_("q1183", f, f"gap_{y}", gap[y])
    set_("q1183", f, "gap_max_year", first_max(gap)); set_("q1183", f, "gap_max", gap[first_max(gap)]); set_("q1183", f, "years_cc_above", sum(1 for v in gap.values() if v > 0))
    set_("q1183", f, "years", len(gap)); set_("q1183", f, "coal_low_year", first_min(cf["coal"])); set_("q1183", f, "cc_high_year", first_max(cf["natural_gas"]))
    A["q1183"]["sentence"] = (f"America's combined-cycle gas plants ran at {100 * f['cc_2025']:.1f}% of their capacity in 2025, its coal plants at {100 * f['coal_2025']:.1f}%. The gap was widest "
                              f"in {f['gap_max_year']} ({100 * f['cc_2024']:.1f}% against {100 * f['coal_2024']:.1f}%) and narrowed in 2025 as coal ran harder; in 2015 the two were close "
                              f"({100 * f['cc_2015']:.1f}% against {100 * f['coal_2015']:.1f}%).")

    # ---------------- q1184
    T = "eia_power_costs_annual"
    d = read(T, usecols=SER); d = d[d.entity.str.startswith("eia_epa:iou_plant_expense:")].copy(); d["p"] = d.entity.str.split(":").str[2]; d["y"] = d.ts_utc.str[:4]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.p}: {r.variable.replace('_', ' ')} (USD a MWh)", r.y) for r in d.itertuples()]
    f = answer("q1184", "What did it cost to run and maintain a nuclear plant for each MWh in 2025, fuel apart, against 2015 and against a gas plant?", "", [], rows, [T],
               "EIA's Electric Power Annual, Table 8.4: average power plant operating expenses of the major investor-owned utilities, dollars a MWh as paid (not adjusted for inflation): "
               "operation plus maintenance, fuel apart. Gas plants are EIA's 'gas turbine and small scale' group; fossil steam is coal, gas and oil steam plants. Plants of other owners are not here.")
    e = {(p, v): dict(zip(g.y, g.value.astype(float))) for (p, v), g in d.groupby(["p", "variable"])}
    for p in ("nuclear", "fossil_steam", "gas_turbine_and_small_scale", "hydro_electric"):
        om = {y: e[(p, "operation_expense")][y] + e[(p, "maintenance_expense")][y] for y in e[(p, "operation_expense")]}
        for y in sorted(om):
            set_("q1184", f, f"om_{p}_{y}", om[y]); set_("q1184", f, f"total_{p}_{y}", e[(p, "total_expense")][y])
            if (p, "fuel_expense") in e and y in e[(p, "fuel_expense")]:
                set_("q1184", f, f"fuel_{p}_{y}", e[(p, "fuel_expense")][y])
        set_("q1184", f, f"om_change_pct_{p}", pc(om["2025"], om["2015"]))
    set_("q1184", f, "nuclear_om_over_gt_om_2025", f["om_nuclear_2025"] / f["om_gas_turbine_and_small_scale_2025"])
    A["q1184"]["sentence"] = (f"Running and maintaining the big utilities' nuclear plants cost ${f['om_nuclear_2025']:.2f} a MWh in 2025, fuel apart, {-f['om_change_pct_nuclear']:.0f}% less than "
                              f"in 2015 (${f['om_nuclear_2015']:.2f}), in dollars as paid; their gas turbine plants' cost ${f['om_gas_turbine_and_small_scale_2025']:.2f}, "
                              f"{f['nuclear_om_over_gt_om_2025']:.1f} times less. With fuel, nuclear came to ${f['total_nuclear_2025']:.2f} a MWh and gas turbines to "
                              f"${f['total_gas_turbine_and_small_scale_2025']:.2f}.")

    # ---------------- q1185
    T = "desnz_uk_storage_annual"
    d = read(T, usecols=SER); d["k"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    d = d[d.k.isin(["pumped_storage", "battery_grid_scale"])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.k}: {r.variable} ({'MW' if r.variable == 'power_capacity' else 'MWh'})", r.y) for r in d.itertuples()]
    f = answer("q1185", "How much electricity did Britain's pumped storage put back into the grid in 2025, against the electricity it took to pump, and against 1996?", "", [], rows, [T],
               "DESNZ, DUKES 2026, table 5.16: the UK's electricity out of storage and into it, MWh (the sheet's GWh), 1996 to 2025, pumped storage and grid-scale batteries; "
               "batteries behind the meter are not counted.")
    v = {(k, var): dict(zip(g.y, g.value.astype(float))) for (k, var), g in d.groupby(["k", "variable"])}
    o, i = v[("pumped_storage", "output")], v[("pumped_storage", "input")]
    for y in sorted(o):
        set_("q1185", f, f"ps_out_{y}", o[y]); set_("q1185", f, f"ps_in_{y}", i[y]); set_("q1185", f, f"ps_return_pct_{y}", 100 * o[y] / i[y])
    set_("q1185", f, "ps_out_change_pct", pc(o["2025"], o["1996"])); set_("q1185", f, "ps_out_max_year", first_max(o)); set_("q1185", f, "ps_out_min_year", first_min(o))
    set_("q1185", f, "ps_mw_2025", v[("pumped_storage", "power_capacity")]["2025"]); set_("q1185", f, "battery_out_2025", v[("battery_grid_scale", "output")]["2025"])
    set_("q1185", f, "battery_in_2025", v[("battery_grid_scale", "input")]["2025"]); set_("q1185", f, "battery_mw_2025", v[("battery_grid_scale", "power_capacity")]["2025"])
    bo = v[("battery_grid_scale", "output")]
    for y in sorted(bo):
        set_("q1185", f, f"battery_out_{y}", bo[y])
    set_("q1185", f, "first_year_battery_above", min(y for y in bo if bo[y] > o[y])); set_("q1185", f, "battery_return_pct_2025", 100 * bo["2025"] / v[("battery_grid_scale", "input")]["2025"])
    A["q1185"]["sentence"] = (f"Britain's pumped storage put {f['ps_out_2025'] / 1e6:.2f} TWh back into the grid in 2025, {f['ps_return_pct_2025']:.0f}% of the {f['ps_in_2025'] / 1e6:.2f} TWh "
                              f"it took to pump, and the least of the 30 years held ({f['ps_out_change_pct']:+.0f}% on 1996; the most in {f['ps_out_max_year']}). Grid batteries put back "
                              f"{f['battery_out_2025'] / 1e6:.2f} TWh, more than pumped storage for the first time.")

    assert f["first_year_battery_above"] == "2025"

    # ================= BJ2. Homes, bills and supply
    # ---------------- q1186
    T = "eia861_advanced_meters"
    V = {"number_ami_advanced_metering_infrastructure_residential": "ami", "number_amr_automated_meter_reading_residential": "amr",
         "number_non_amr_ami_meters_residential": "std", "number_standard_non_amr_ami_meters_residential": "std", "total_numbers_of_meters_residential": "total"}
    parts = []
    for ch in read(T, usecols=SER + ["x_state"], chunks=True):
        parts.append(ch[ch.variable.isin(list(V))])
    d = S(pd.concat(parts), ["x_state"]); d["k"] = d.variable.map(V); d["y"] = d.ts_utc.str[:4]; d["value"] = d.value.astype(float)
    s = d.groupby(["k", "y"]).value.sum()
    st = d[(d.k == "std") & (d.y == "2025")].groupby("x_state").value.sum()
    rows = [row(T, "eia861_am:US", k, f"{y}-01-01T00:00:00Z", x, f"homes' meters, every utility summed: {k}", f"{k} {y}") for (k, y), x in s.items()]
    rows += [row(T, f"eia861_am:{k}", "std", "2025-01-01T00:00:00Z", x, "homes' standard meters (neither AMI nor AMR), the state's utilities summed", k) for k, x in st.items()]
    f = answer("q1186", "How many American homes still had a meter read by hand in 2025 (neither a smart meter nor an automated one), against 2015?", "", [], rows, [T],
               "EIA-861's advanced metering file: residential meters by kind, summed over the utilities that report: AMI (smart meters, two-way), AMR (read automatically, one way, often "
               "by a passing van) and standard meters (neither; EIA renamed the heading in 2020); EIA's state adjustments left out. A standard meter is read by a person; the count is meters, not homes.")
    for y in sorted({y for _, y in s.index}):
        for k in ("ami", "amr", "std", "total"):
            set_("q1186", f, f"{k}_{y}", float(s[(k, y)]))
        set_("q1186", f, f"std_share_{y}", float(100 * s[("std", y)] / s[("total", y)])); set_("q1186", f, f"ami_share_{y}", float(100 * s[("ami", y)] / s[("total", y)]))
    set_("q1186", f, "std_change_pct", pc(s[("std", "2025")], s[("std", "2015")]))
    o = sorted(st.index, key=lambda k: (-st[k], k))
    for i, k in enumerate(o[:5]):
        set_("q1186", f, f"std_state{i + 1}", k); set_("q1186", f, f"std_state{i + 1}_2025", float(st[k]))
    set_("q1186", f, "std_states_2025", int((st > 0).sum()))
    A["q1186"]["sentence"] = (f"{f['std_2025'] / 1e6:.1f} million American homes' meters were still neither smart nor read automatically in 2025, against {f['std_2015'] / 1e6:.1f} million in "
                              f"2015 ({f['std_change_pct']:.0f}%): {f['std_share_2025']:.1f}% of homes' meters, from {f['std_share_2015']:.1f}%. Smart meters rose to {f['ami_share_2025']:.0f}%. "
                              f"California had the most standard meters left ({f['std_state1_2025'] / 1e6:.2f} million), then Ohio ({f['std_state2_2025'] / 1e6:.2f} million).")
    assert (f["std_state1"], f["std_state2"]) == ("CA", "OH")

    # ---------------- q1187
    T = "eia861_energy_efficiency"
    W = ["annual_energy_savings_total", "life_energy_savings_total", "annual_customer_incentives_total", "annual_other_costs_total"]
    d = S(read(T, usecols=SER + ["x_utility_number"]), ["x_utility_number"]); d = d[d.variable.isin(W)].copy(); d["y"] = d.ts_utc.str[:4]; d["value"] = d.value.astype(float)
    s = d.groupby(["variable", "y"]).value.sum()
    nu = d[(d.variable == "annual_energy_savings_total") & (d.value > 0)].groupby("y").x_utility_number.nunique()
    rows = [row(T, "eia861_ee:US", v, f"{y}-01-01T00:00:00Z", x, f"every utility summed: {v} ({'MWh' if 'savings' in v else 'USD'})", y) for (v, y), x in s.items()]
    f = answer("q1187", "How much electricity did utilities' efficiency programs save in 2025, against 2015, and what did each MWh saved cost?", "", [], rows, [T],
               "EIA-861's energy efficiency file, every sector: the year's incremental savings (the new programs' first-year savings, MWh) and the same programs' savings over their life; "
               "the year's cost is customer incentives plus other costs, dollars as paid; EIA's state adjustments left out. Cost a MWh is given both ways. 2024's costs are far above the "
               "years around it, as reported.")
    for y in sorted({y for _, y in s.index}):
        cost = s[("annual_customer_incentives_total", y)] + s[("annual_other_costs_total", y)]
        set_("q1187", f, f"savings_mwh_{y}", float(s[("annual_energy_savings_total", y)])); set_("q1187", f, f"life_savings_mwh_{y}", float(s[("life_energy_savings_total", y)]))
        set_("q1187", f, f"cost_usd_{y}", float(cost)); set_("q1187", f, f"cost_per_first_year_mwh_{y}", float(cost / s[("annual_energy_savings_total", y)]))
        set_("q1187", f, f"cost_per_life_mwh_{y}", float(cost / s[("life_energy_savings_total", y)])); set_("q1187", f, f"utilities_{y}", int(nu.get(y, 0)))
    sv = s["annual_energy_savings_total"].to_dict()
    set_("q1187", f, "savings_change_pct", pc(sv["2025"], sv["2015"])); set_("q1187", f, "savings_max_year", first_max(sv)); set_("q1187", f, "savings_min_year", first_min(sv))
    A["q1187"]["sentence"] = (f"Utilities' efficiency programs new in 2025 saved {f['savings_mwh_2025'] / 1e6:.1f} TWh in their first year, {-f['savings_change_pct']:.0f}% less than 2015's "
                              f"{f['savings_mwh_2015'] / 1e6:.1f} TWh (the most was in {f['savings_max_year']}). They cost ${f['cost_usd_2025'] / 1e9:.1f} billion: ${f['cost_per_life_mwh_2025']:.0f} "
                              f"for each MWh they save over their life, against ${f['cost_per_life_mwh_2015']:.0f} in 2015 (dollars as paid).")

    # ---------------- q1188
    T = "census_bps_state_annual"
    d = read(T, usecols=SER); d = d[d.variable.str.startswith("units_")].copy(); d["t"] = d.variable.str[6:]; d["y"] = d.ts_utc.str[:4]; d["value"] = d.value.astype(float)
    u = d.groupby(["t", "y"]).value.sum()
    rows = [row(T, "census_bps:us", f"units_{t}", f"{y}-01-01T00:00:00Z", x, "housing units permitted, the states and DC summed", f"{t} {y}") for (t, y), x in u.items()]
    f = answer("q1188", "How many new homes were permitted in America in 2025, against 2015, and what share were in buildings of five homes or more?", "", [], rows, [T],
               "The Census Bureau's Building Permits Survey, new housing units authorized by permits, the Bureau's estimates (with imputation), the 50 states and DC; by structure type: "
               "one unit, two, three or four, and five or more. A permit is not a start or a completion.")
    ys = sorted({y for _, y in u.index})
    tot = {y: float(sum(u[(t, y)] for t in ("1_unit", "2_units", "3_4_units", "5_plus_units"))) for y in ys}
    for y in ys:
        set_("q1188", f, f"units_{y}", tot[y]); set_("q1188", f, f"five_plus_{y}", float(u[("5_plus_units", y)])); set_("q1188", f, f"one_unit_{y}", float(u[("1_unit", y)]))
        set_("q1188", f, f"five_plus_share_{y}", float(100 * u[("5_plus_units", y)] / tot[y]))
    set_("q1188", f, "units_change_pct", pc(tot["2025"], tot["2015"])); set_("q1188", f, "units_max_year", first_max(tot)); set_("q1188", f, "units_2025_vs_2024_pct", pc(tot["2025"], tot["2024"]))
    A["q1188"]["sentence"] = (f"{f['units_2025'] / 1e6:.2f} million new homes were permitted in America in 2025, {f['units_change_pct']:+.0f}% on 2015 ({f['units_2015'] / 1e6:.2f} million) and "
                              f"{f['units_2025_vs_2024_pct']:+.1f}% on 2024; the most was in {f['units_max_year']}. {f['five_plus_share_2025']:.0f}% were in buildings of five homes or more, "
                              f"against {f['five_plus_share_2015']:.0f}% in 2015.")

    # ---------------- q1189
    T = "eia861_delivery_only"
    d = S(read(T, usecols=SER + ["x_utility_number", "node"]), ["x_utility_number", "node"]); d = d[d.variable == "residential_customers"].copy(); d["y"] = d.ts_utc.str[:4]
    d["value"] = d.value.astype(float)
    rows = [row(T, r.entity, "residential_customers", r.ts_utc, r.value, "homes the delivery company serves (they buy from retail providers)", f"{r.node} {r.y}") for r in d.itertuples()]
    f = answer("q1189", "How many American homes bought their electricity from a company other than their utility in 2025, and did that number grow or fall since 2020?", "", [], rows, [T],
               "EIA-861's delivery-only companies: Texas's transmission and distribution companies in ERCOT's competitive area, whose homes buy their electricity from retail providers; "
               "homes counted by the company that delivers. Homes buying from another company in other states are not in this table.")
    c = d.groupby("y").value.sum(); co = d.groupby("y").x_utility_number.nunique()
    for y in c.index:
        set_("q1189", f, f"res_customers_{y}", float(c[y])); set_("q1189", f, f"companies_{y}", int(co[y]))
    set_("q1189", f, "change_pct", pc(c["2025"], c["2020"])); set_("q1189", f, "refused_in_part", "the table holds Texas's delivery companies only; other states' are not held")
    A["q1189"]["sentence"] = (f"Answered in part, for Texas only (the table holds its delivery companies, not other states'): {f['res_customers_2025'] / 1e6:.2f} million Texas homes bought "
                              f"their electricity from a retail provider in 2025 while a wires company delivered it, {f['change_pct']:+.0f}% on 2020 ({f['res_customers_2020'] / 1e6:.2f} million).")

    # ---------------- q1190
    T = "cec_total_system_generation_annual"
    d = read(T, usecols=SER); d = d[d.variable == "total_system_power"].copy(); d["y"] = d.ts_utc.str[:4]; d["fuel"] = d.entity.str.split(":").str[2]; d["value"] = d.value.astype(float)
    rows = [row(T, r.entity, "total_system_power", r.ts_utc, r.value, f"California's total system power: {r.fuel} (MWh)", r.y) for r in d.itertuples()]
    f = answer("q1190", "How much of California's electricity came from coal in 2025, against 2009?", "", [], rows, [T],
               "The California Energy Commission's Total System Electric Generation: in-state generation and imports by fuel, MWh (the Commission's GWh), 2009 to 2025; coal is mostly imported "
               "power from coal plants out of state; unspecified imports are not given a fuel.")
    p = d.pivot_table(index="y", columns="fuel", values="value", aggfunc="sum")
    sh = {}
    for y in p.index:
        tot = float(p.loc[y].sum()); sh[y] = 100 * p.loc[y, "coal"] / tot
        set_("q1190", f, f"coal_mwh_{y}", float(p.loc[y, "coal"])); set_("q1190", f, f"total_mwh_{y}", tot); set_("q1190", f, f"coal_share_{y}", float(sh[y]))
    set_("q1190", f, "coal_change_pct", pc(p.loc["2025", "coal"], p.loc["2009", "coal"])); set_("q1190", f, "coal_share_min_year", first_min(sh))
    set_("q1190", f, "solar_share_2025", float(100 * p.loc["2025", "solar"] / p.loc["2025"].sum()))
    A["q1190"]["sentence"] = (f"Coal made {f['coal_share_2025']:.1f}% of California's electricity in 2025, the least of the 17 years held, against {f['coal_share_2009']:.1f}% in 2009: "
                              f"{f['coal_mwh_2025'] / 1e6:.1f} TWh against {f['coal_mwh_2009'] / 1e6:.1f} ({f['coal_change_pct']:.0f}%). Solar made {f['solar_share_2025']:.0f}%.")

    # ================= BJ3. Fuel, mines and plants
    # ---------------- q1191
    T = "eia_uranium_production_quarterly"
    d = read(T, usecols=SER + ["freq"])
    pr = d[d.entity == "eia_u3o8:total"].copy(); fa = d[d.entity == "eia_uranium_facilities:total"].copy()
    rows = [row(T, r.entity, "production", r.ts_utc, r.value, "US uranium concentrate produced in the quarter (lb U3O8)", r.ts_utc[:7]) for r in pr.itertuples()]
    rows += [row(T, r.entity, "facilities_producing", r.ts_utc, r.value, "facilities producing (end of the year or of the latest quarter)", f"{r.ts_utc[:7]} {r.freq}") for r in fa.itertuples()]
    f = answer("q1191", "How much uranium did America produce in the first half of 2026, against the first halves of 2015 to 2025?", "", [], rows, [T],
               "EIA's Domestic Uranium Production Report: uranium concentrate (U3O8) produced, pounds, each quarter from the second quarter of 2025 to the second of 2026 (all the table "
               "holds), and the facilities producing at each year's end from 2000. The first halves of 2015 to 2025 are not held.")
    p = dict(zip(pr.ts_utc.str[:7], pr.value.astype(float)))
    for q in sorted(p):
        set_("q1191", f, f"lb_{q}", p[q])
    set_("q1191", f, "quarters", len(p)); set_("q1191", f, "h1_2026", p["2026-01"] + p["2026-04"]); set_("q1191", f, "q2_2026_vs_q2_2025_pct", pc(p["2026-04"], p["2025-04"]))
    set_("q1191", f, "last4_quarters", sum(p[q] for q in ("2025-07", "2025-10", "2026-01", "2026-04")))
    for r in fa.sort_values(["ts_utc", "freq"]).itertuples():
        set_("q1191", f, f"facilities_{r.ts_utc[:4] if r.freq == 'P1Y' else r.ts_utc[:7]}", float(r.value))
    set_("q1191", f, "refused_in_part", "the first halves of 2015 to 2025 are not held")
    A["q1191"]["sentence"] = (f"Answered in part (the table holds production from the second quarter of 2025 only): America produced {f['h1_2026'] / 1e6:.2f} million pounds of uranium "
                              f"concentrate in the first half of 2026; the second quarter's {f['lb_2026-04'] / 1e6:.2f} million was {f['q2_2026_vs_q2_2025_pct']:+.0f}% on the second quarter of 2025. "
                              f"The four quarters to June 2026 made {f['last4_quarters'] / 1e6:.2f} million pounds.")

    # ---------------- q1192
    T = "eia_gas_plant_processing_annual"
    d = read(T, usecols=SER); d = d[d.entity.isin(["eia_gas_plant_processing:NA1180_NUS_2", "eia_gas_plant_processing:NA1720_NUS_1"])].copy(); d["y"] = d.ts_utc.str[:4]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"US {r.variable.replace('_', ' ')} ({'MMcf' if r.variable == 'gas_processed' else 'thousand barrels'})", r.y) for r in d.itertuples()]
    f = answer("q1192", "How much natural gas liquid did America's processing plants take out of each unit of gas processed in 2025, against 2015?", "", [], rows, [T],
               "EIA's natural gas plant processing: US gas processed (MMcf) and natural gas liquids extracted (thousand barrels), a year; both are held to 2024 (2025 holds the extraction "
               "loss only), so 2024 stands for the newest year. Barrels of liquids a million cubic feet processed.")
    g = dict(zip(d[d.variable == "gas_processed"].y, d[d.variable == "gas_processed"].value.astype(float)))
    l = dict(zip(d[d.variable == "liquids_extracted"].y, d[d.variable == "liquids_extracted"].value.astype(float)))
    b = {y: 1000 * l[y] / g[y] for y in l if y in g}
    for y in sorted(b):
        set_("q1192", f, f"bbl_per_mmcf_{y}", b[y])
    n = max(b)
    set_("q1192", f, "newest_year", n); set_("q1192", f, "processed_2025_held", "2025" in g)
    for y in ("2015", n):
        set_("q1192", f, f"processed_mmcf_{y}", g[y]); set_("q1192", f, f"liquids_kbbl_{y}", l[y])
    set_("q1192", f, "bbl_change_pct", pc(b[n], b["2015"])); set_("q1192", f, "bbl_max_year", first_max(b)); set_("q1192", f, "liquids_change_pct", pc(l[n], l["2015"]))
    set_("q1192", f, "processed_change_pct", pc(g[n], g["2015"])); set_("q1192", f, "liquids_first_year", min(l))
    set_("q1192", f, "refused_in_part", "2025's gas processed and liquids are not held; 2024 is the newest")
    A["q1192"]["sentence"] = (f"Answered in part, for 2024 (2025 is not held): America's processing plants took {f['bbl_per_mmcf_2024']:.1f} barrels of liquids out of each million cubic "
                              f"feet of gas they processed, {f['bbl_change_pct']:+.0f}% on 2015 ({f['bbl_per_mmcf_2015']:.1f}) and the most of the years held. The liquids came to "
                              f"{f['liquids_kbbl_2024'] / 1e6:.2f} billion barrels, {f['liquids_change_pct']:+.0f}% on 2015, from {f['processed_change_pct']:.0f}% more gas.")

    # ---------------- q1193
    T = "eia_coal_production_annual"
    d = read(T, usecols=SER); d = d[d.entity.str.startswith("eia_coal_production:US:TOT:") & d.variable.isin(["production", "mines"])].copy()
    d["t"] = d.entity.str.split(":").str[3]; d["y"] = d.ts_utc.str[:4]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"US coal, every rank, mine type {r.t}: {r.variable}", r.y) for r in d.itertuples()]
    f = answer("q1193", "How much of America's coal came from surface mines in 2024, against 2001?", "", [], rows, [T],
               "EIA's coal production by mine type, the US, every rank, short tons: surface, underground and refuse recovery (coal recovered from old waste piles), 2001 to 2024.")
    v = {(t, var): dict(zip(g.y, g.value.astype(float))) for (t, var), g in d.groupby(["t", "variable"])}
    sh = {}
    for y in sorted(v[("ALL", "production")]):
        sh[y] = 100 * v[("SUR", "production")][y] / v[("ALL", "production")][y]
        set_("q1193", f, f"surface_share_{y}", sh[y])
        for t in ("SUR", "UND", "ALL"):
            set_("q1193", f, f"{t.lower()}_tons_{y}", v[(t, "production")][y]); set_("q1193", f, f"{t.lower()}_mines_{y}", v[(t, "mines")][y])
    set_("q1193", f, "surface_share_max_year", first_max(sh)); set_("q1193", f, "underground_change_pct", pc(v[("UND", "production")]["2024"], v[("UND", "production")]["2001"]))
    set_("q1193", f, "surface_change_pct", pc(v[("SUR", "production")]["2024"], v[("SUR", "production")]["2001"]))
    A["q1193"]["sentence"] = (f"Surface mines dug {f['surface_share_2024']:.0f}% of America's coal in 2024, against {f['surface_share_2001']:.0f}% in 2001 (the highest share was in {f['surface_share_max_year']}): "
                              f"surface output fell {-f['surface_change_pct']:.0f}% and underground output {-f['underground_change_pct']:.0f}%.")

    # ---------------- q1194
    T = "lbnl_wind_costs"
    d = read(T, usecols=SER)
    f = answer("q1194", "What did it cost a year to run and maintain a wind farm, for each kW, in the newest year held, against 2010?",
               "Refused: the ERW's copy of Berkeley Lab's wind costs holds turbine prices, installed project costs and levelized costs; Berkeley Lab's operation and maintenance cost "
               "points were not taken (they carry no project and no date), so a wind farm's yearly running cost cannot be said from it.",
               [], [], [T], "", status="refused")
    set_("q1194", f, "variables_held", ";".join(sorted(d.variable.unique()))); set_("q1194", f, "om_held", "no")

    # ---------------- q1195
    T = "eia_gas_other_uses_state_annual"
    d = read(T, usecols=SER); d = d[d.entity.isin(["eia_gas_other_uses:VGP:NUS", "eia_gas_other_uses:VGT:NUS"])].copy(); d["y"] = d.ts_utc.str[:4]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"US {r.variable.replace('_', ' ')} (MMcf)", r.y) for r in d.itertuples()]
    f = answer("q1195", "How much natural gas did America's pipelines burn to move gas in 2025, against 2015?", "", [], rows, [T],
               "EIA's natural gas consumption by end use: pipeline and distribution use, the US, MMcf (the gas burned in compressors to move gas, and used in distribution), 2001 to 2025; "
               "beside it the gas delivered to consumers. 2025 is EIA's newest annual figure.")
    p = dict(zip(d[d.variable == "consumption_pipeline_fuel"].y, d[d.variable == "consumption_pipeline_fuel"].value.astype(float)))
    t = dict(zip(d[d.variable == "delivered_to_consumers"].y, d[d.variable == "delivered_to_consumers"].value.astype(float)))
    for y in sorted(p):
        set_("q1195", f, f"pipeline_mmcf_{y}", p[y]); set_("q1195", f, f"pipeline_over_delivered_pct_{y}", 100 * p[y] / t[y])
    set_("q1195", f, "change_pct", pc(p["2025"], p["2015"])); set_("q1195", f, "max_year", first_max(p)); set_("q1195", f, "min_year", first_min(p))
    set_("q1195", f, "years", len(p)); set_("q1195", f, "delivered_2025", t["2025"])
    T2 = "eia_gas_balance_annual"
    g = read(T2, usecols=SER); g = g[g.entity == "eia_gas_balance:FPD:NUS"].copy(); g["y"] = g.ts_utc.str[:4]
    rows += [row(T2, r.entity, "dry_production", r.ts_utc, r.value, "US dry natural gas production (MMcf)", r.y) for r in g.itertuples()]
    A["q1195"]["tables"] = [T, T2]
    A["q1195"]["careful"] += (" Beside it, US dry production (EIA's supply and disposition table), for the share of the gas produced: delivered to consumers leaves out "
                              "exports, and gas moved to export terminals is moved by the same pipelines.")
    dp = dict(zip(g.y, g.value.astype(float)))
    for y in sorted(p):
        if y in dp:
            set_("q1195", f, f"pipeline_over_production_pct_{y}", 100 * p[y] / dp[y])
    set_("q1195", f, "production_2015", dp["2015"]); set_("q1195", f, "production_2025", dp["2025"]); set_("q1195", f, "production_change_pct", pc(dp["2025"], dp["2015"]))
    A["q1195"]["sentence"] = (f"America's pipelines burned {f['pipeline_mmcf_2025'] / 1e6:.2f} trillion cubic feet of gas moving gas in 2025, {f['change_pct']:+.0f}% on 2015 "
                              f"({f['pipeline_mmcf_2015'] / 1e6:.2f}) and the most of the {f['years']} years held: {f['pipeline_over_delivered_pct_2025']:.1f}% of the gas delivered to consumers, "
                              f"against {f['pipeline_over_delivered_pct_2015']:.1f}%.")

    # ================= BJ4. Abroad
    # ---------------- q1196
    T = "wb_electricity_access_annual"
    d = read(T, usecols=SER + ["node"]); d["iso"] = d.entity.str[3:]; d["y"] = d.ts_utc.str[:4]
    rows = [row(T, r.entity, "access_to_electricity", r.ts_utc, r.value, "people with electricity (%)", f"{r.node} {r.y}") for r in d[d.y.isin(["2000", "2024"])].itertuples()]
    f = answer("q1196", "What share of the world's people had electricity in 2024, against 2000, and which country gained the most?", "", [], rows, [T],
               "The World Bank's World Development Indicators, access to electricity (% of the population), each economy, 2000 to 2024; the table holds no aggregates and no population, "
               "so the world's share is not given. Gains are in percentage points, 2000 to 2024, for the 211 economies holding both years.")
    a = {k: dict(zip(g.y, g.value.astype(float))) for k, g in d.groupby("iso")}; nm = d.groupby("iso").node.last().to_dict()
    both = {k: v["2024"] - v["2000"] for k, v in a.items() if "2000" in v and "2024" in v}
    set_("q1196", f, "economies_2024", sum(1 for v in a.values() if "2024" in v)); set_("q1196", f, "economies_both", len(both))
    set_("q1196", f, "full_2024", sum(1 for v in a.values() if v.get("2024") == 100.0)); set_("q1196", f, "full_2000", sum(1 for v in a.values() if v.get("2000") == 100.0))
    set_("q1196", f, "under_half_2024", sum(1 for v in a.values() if "2024" in v and v["2024"] < 50)); set_("q1196", f, "under_half_2000", sum(1 for v in a.values() if "2000" in v and v["2000"] < 50))
    o = sorted(both, key=lambda k: (-both[k], k))
    for i, k in enumerate(o[:5]):
        set_("q1196", f, f"gain{i + 1}", nm[k]); set_("q1196", f, f"gain{i + 1}_pts", both[k]); set_("q1196", f, f"gain{i + 1}_2000", a[k]["2000"]); set_("q1196", f, f"gain{i + 1}_2024", a[k]["2024"])
    lo = first_min({k: v["2024"] for k, v in a.items() if "2024" in v})
    set_("q1196", f, "lowest_2024", nm[lo]); set_("q1196", f, "lowest_2024_pct", a[lo]["2024"])
    set_("q1196", f, "refused_in_part", "the table holds no population and no world aggregate")
    A["q1196"]["sentence"] = (f"Answered in part (the table holds no population, so not the world's share): {f['full_2024']} of {f['economies_2024']} economies had electricity for everyone "
                              f"in 2024, against {f['full_2000']} in 2000, and {f['under_half_2024']} had it for fewer than half their people, against {f['under_half_2000']}. "
                              f"{f['gain1']} gained the most, from {f['gain1_2000']:.1f}% to {f['gain1_2024']:.1f}%; {f['lowest_2024']} had the least, {f['lowest_2024_pct']:.1f}%.")

    # ---------------- q1197
    T = "eurostat_renewable_capacity_annual"
    d = S(read(T, usecols=SER + ["x_geo_code", "x_siec"]), ["x_geo_code", "x_siec"])
    d = d[(d.variable == "net_capacity") & (d.x_siec == "RA420")].copy(); d["y"] = d.ts_utc.str[:4]
    c = {g: dict(zip(x.y, x.value.astype(float))) for g, x in d.groupby("x_geo_code")}
    rows = [row(T, r.entity, "net_capacity", r.ts_utc, r.value, "net solar photovoltaic capacity (MW)", f"{r.x_geo_code} {r.y}") for r in d[d.y.isin(["2022", "2023", "2024"]) & d.x_geo_code.isin(list(EU27) + ["EU27_2020"])].itertuples()]
    f = answer("q1197", "Which EU country added the most solar capacity in 2024, and how much did the EU add, against 2023?", "", [], rows, [T],
               "Eurostat's electricity production capacities for renewables (nrg_inf_epcrw), solar photovoltaic net capacity, MW at each year's end; additions are a year's capacity less "
               "the year before's (net of any retired). The EU is Eurostat's EU27_2020.")
    add = {g: c[g]["2024"] - c[g]["2023"] for g in EU27 if g in c and "2024" in c[g] and "2023" in c[g]}
    o = sorted(add, key=lambda g: (-add[g], g))
    for i, g in enumerate(o[:5]):
        set_("q1197", f, f"rank{i + 1}", g); set_("q1197", f, f"rank{i + 1}_mw", add[g])
    eu = c["EU27_2020"]
    set_("q1197", f, "eu_added_2024", eu["2024"] - eu["2023"]); set_("q1197", f, "eu_added_2023", eu["2023"] - eu["2022"]); set_("q1197", f, "eu_2024", eu["2024"])
    set_("q1197", f, "eu_added_change_pct", pc(eu["2024"] - eu["2023"], eu["2023"] - eu["2022"])); set_("q1197", f, "countries", len(add))
    set_("q1197", f, "top_share_pct", 100 * add[o[0]] / (eu["2024"] - eu["2023"])); set_("q1197", f, "sum_countries_added", sum(add.values()))
    A["q1197"]["sentence"] = (f"Germany added the most solar in 2024, {f['rank1_mw'] / 1e3:.1f} GW, {f['top_share_pct']:.0f}% of the EU's {f['eu_added_2024'] / 1e3:.1f} GW; then Spain "
                              f"({f['rank2_mw'] / 1e3:.1f}) and Italy ({f['rank3_mw'] / 1e3:.1f}). The EU added {f['eu_added_change_pct']:.0f}% more than in 2023 ({f['eu_added_2023'] / 1e3:.1f} GW), "
                              f"to {f['eu_2024'] / 1e3:.0f} GW in all.")
    assert o[:3] == ["DE", "ES", "IT"]

    # ---------------- q1198
    T = "statsmu_mauritius_electricity_annual"
    d = read(T, usecols=SER); d["y"] = d.ts_utc.str[:4]
    d = d[d.variable.isin(["electricity_sold", "generation_total", "renewable_share"])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"Mauritius: {r.variable.replace('_', ' ')}", r.y) for r in d.itertuples()]
    f = answer("q1198", "How much electricity did Mauritius use in 2025, against 2017, and in which year the least?", "", [], rows, [T],
               "Statistics Mauritius, Energy and Water Statistics: electricity sold (MWh) as the electricity used, and generated, the Republic of Mauritius, 2017 to 2025.")
    v = {k: dict(zip(g.y, g.value.astype(float))) for k, g in d.groupby("variable")}
    s_, g_ = v["electricity_sold"], v["generation_total"]
    for y in sorted(s_):
        set_("q1198", f, f"sold_{y}", s_[y]); set_("q1198", f, f"generated_{y}", g_[y]); set_("q1198", f, f"renewable_share_{y}", v["renewable_share"][y])
    set_("q1198", f, "sold_change_pct", pc(s_["2025"], s_["2017"])); set_("q1198", f, "sold_min_year", first_min(s_)); set_("q1198", f, "sold_max_year", first_max(s_))
    set_("q1198", f, "generated_change_pct", pc(g_["2025"], g_["2017"]))
    A["q1198"]["sentence"] = (f"Mauritius bought {f['sold_2025'] / 1e6:.2f} TWh of electricity in 2025, the most of the nine years held and {f['sold_change_pct']:+.0f}% on 2017 "
                              f"({f['sold_2017'] / 1e6:.2f}); the least was in {f['sold_min_year']} ({f['sold_2020'] / 1e6:.2f}). Renewables made {f['renewable_share_2025']:.1f}% of what was generated.")

    # ---------------- q1199
    T = "ncsi_oman_electricity_annual"
    d = read(T, usecols=SER); d["k"] = d.entity.str.split(":").str[2]; d["y"] = d.ts_utc.str[:4]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"Oman: {r.variable.replace('_', ' ')} ({'count' if r.variable == 'connections' else 'MWh'})", f"{r.k} {r.y}") for r in d.itertuples()]
    f = answer("q1199", "How much of Oman's electricity went to homes in 2025, against industry, and against 2023?", "", [], rows, [T],
               "NCSI, Oman's Energy Statistics 2026, tables 11 and 12: electricity distributed and connections by governorate, production by source, 2023 to 2025; the tables hold no split by "
               "customer, so homes against industry is not given.")
    v = {(k, var): dict(zip(g.y, g.value.astype(float))) for (k, var), g in d.groupby(["k", "variable"])}
    for y in ("2023", "2024", "2025"):
        set_("q1199", f, f"distribution_{y}", v[("total", "distribution")][y]); set_("q1199", f, f"connections_{y}", v[("total", "connections")][y])
        set_("q1199", f, f"production_{y}", v[("total", "production")][y])
    set_("q1199", f, "distribution_change_pct", pc(v[("total", "distribution")]["2025"], v[("total", "distribution")]["2023"]))
    set_("q1199", f, "connections_change_pct", pc(v[("total", "connections")]["2025"], v[("total", "connections")]["2023"]))
    gv = {k: x["2025"] for (k, var), x in v.items() if var == "distribution" and k != "total" and "2025" in x}
    set_("q1199", f, "top_governorate", first_max(gv)); set_("q1199", f, "top_governorate_share", 100 * gv[first_max(gv)] / v[("total", "distribution")]["2025"])
    for src in ("gas", "solar", "wind", "diesel", "other"):
        if (src, "production_by_source") in v and "2025" in v[(src, "production_by_source")]:
            set_("q1199", f, f"source_{src}_2025", v[(src, "production_by_source")]["2025"])
    set_("q1199", f, "refused_in_part", "the tables hold no split by customer")
    A["q1199"]["sentence"] = (f"Answered in part (the tables hold no split by customer, so not homes against industry): Oman distributed {f['distribution_2025'] / 1e6:.1f} TWh in 2025, "
                              f"{f['distribution_change_pct']:+.0f}% on 2023, to {f['connections_2025'] / 1e6:.2f} million connections ({f['connections_change_pct']:+.1f}%). Muscat took "
                              f"{f['top_governorate_share']:.0f}%. Gas made {f['source_gas_2025'] / 1e6:.1f} of the {f['production_2025'] / 1e6:.1f} TWh produced, the sun {f['source_solar_2025'] / 1e6:.1f}.")
    assert f["top_governorate"] == "muscat"

    # ---------------- q1200
    T = "desnz_uk_interconnector_flows_annual"
    d = read(T, usecols=SER); d["k"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    d = d[d.variable.isin(["imports", "exports", "net_imports"])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"the UK's {r.variable.replace('_', ' ')} over the {r.k} interconnector (MWh)", r.y) for r in d.itertuples()
            if r.y == "2025" or r.k == "norway"]
    f = answer("q1200", "Which of Britain's neighbours sent it the most electricity in 2025, and how did Norway's flow compare with 2022?", "", [], rows, [T],
               "DESNZ, DUKES 2026, table 5.13: the UK's imports, exports and net imports over each interconnector, MWh (the sheet's GWh), 1998 to 2025; Ireland's two links (to Wales "
               "and to Northern Ireland) are counted apart; the link to Norway opened in 2021.")
    v = {(k, var): dict(zip(g.y, g.value.astype(float))) for (k, var), g in d.groupby(["k", "variable"])}
    nb = ("belgium", "denmark", "france", "ireland_northern_ireland", "ireland_wales", "netherlands", "norway")
    im = {k: v[(k, "imports")]["2025"] for k in nb}
    o = sorted(im, key=lambda k: (-im[k], k))
    for i, k in enumerate(o):
        set_("q1200", f, f"rank{i + 1}", k); set_("q1200", f, f"imports_{k}_2025", im[k]); set_("q1200", f, f"net_{k}_2025", v[(k, "net_imports")]["2025"])
    set_("q1200", f, "uk_imports_2025", v[("uk_total", "imports")]["2025"]); set_("q1200", f, "uk_net_2025", v[("uk_total", "net_imports")]["2025"])
    nw = v[("norway", "imports")]
    for y in sorted(nw):
        set_("q1200", f, f"norway_imports_{y}", nw[y]); set_("q1200", f, f"norway_net_{y}", v[("norway", "net_imports")][y])
    set_("q1200", f, "norway_change_pct", pc(nw["2025"], nw["2022"])); set_("q1200", f, "norway_first_year", min(nw))
    set_("q1200", f, "top_share_pct", 100 * im[o[0]] / v[("uk_total", "imports")]["2025"])
    A["q1200"]["sentence"] = (f"France sent Britain the most electricity in 2025, {f['imports_france_2025'] / 1e6:.1f} TWh, {f['top_share_pct']:.0f}% of all it imported; Norway came next, "
                              f"{f['imports_norway_2025'] / 1e6:.1f} TWh, {f['norway_change_pct']:+.0f}% on 2022 ({f['norway_imports_2022'] / 1e6:.1f} TWh). Britain imported "
                              f"{f['uk_net_2025'] / 1e6:.1f} TWh more than it exported.")
    assert o[:2] == ["france", "norway"]
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bj.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBJ.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
