"""Chain 920, Part BF, route 1: answer the twenty questions of questions_bf.md (q1101 to q1120) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1101.csv to q1120.csv,
their .py and .do files, and answersBF.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_bf.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1101, 1121)]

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

    def num(s):
        return pd.to_numeric(s, errors="coerce")

    import calendar
    import statistics

    def ordn(n):
        return f"{n}" + ("th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))

    def ct(s):
        return pd.to_datetime(s, utc=True).dt.tz_convert("America/Chicago").dt.strftime("%Y-%m-%d %H:%M")

    COAL = ("BIT", "SUB", "LIG", "RC", "WC", "ANT", "SGC")
    FGD = ("SP", "SD", "TR", "VE", "CD", "JB", "PA", "MA")
    EIA860 = ("Answered for EIA-860's data year 2025 (the annual read in October 2026), not a list of October 2026: "
              "EIA-860's lists held are its annual for 2025. ")

    # ================= BF1. The sky, the cold and the oil in store
    # ---------------- q1101
    T = "gfz_kp_index_3h"
    d = read(T, usecols=["ts_utc", "value"])
    d = d[d.value.notna() & (d.ts_utc.str[5:10] >= "01-01") & (d.ts_utc.str[5:10] <= "10-21")].copy(); d["y"] = d.ts_utc.str[:4]
    mx = d.groupby("y").value.max()
    m = {y: float(mx[y]) for y in mx.index}
    rows = []
    f = answer("q1101", "What was the strongest geomagnetic storm from 1 January to 21 October 2026, and in how many years since 1932 was the year's strongest storm in the same days stronger?", "", [], rows, [T],
               "GFZ Potsdam's planetary Kp index, every three hours from 1932 (0 to 9 in thirds: 8.333 is 8+, 8.667 is 9-, 9 is 9o). For each year, the highest Kp from 1 January to 21 October (UTC).")
    z = d[d.y == "2026"].sort_values(["value", "ts_utc"], ascending=[False, True]).iloc[0]
    set_("q1101", f, "max_kp_2026", m["2026"]); set_("q1101", f, "max_kp_2026_first_ts", z.ts_utc[:16])
    set_("q1101", f, "years", len(m)); set_("q1101", f, "first_year", min(m))
    set_("q1101", f, "years_stronger_than_2026", sum(1 for y in m if m[y] > m["2026"]))
    set_("q1101", f, "years_equal_to_2026", sum(1 for y in m if m[y] == m["2026"] and y != "2026"))
    for y in ("2024", "2025"):
        set_("q1101", f, f"max_kp_{y}", m[y])
    set_("q1101", f, "strongest_year", rank(m, "2026")[1]); set_("q1101", f, "max_kp_all", max(m.values()))
    for y in sorted(m):
        rows.append(row(T, "gfz:kp", "kp, highest of 1 January to 21 October", f"{y}-01-01T00:00:00Z", m[y], "the year's highest Kp, 1 January to 21 October", y))
    rows.append(row(T, "gfz:kp", "kp", z.ts_utc, z.value, "the 2026 storm's first three-hour reading at its peak", z.ts_utc[:16]))
    A["q1101"]["sentence"] = (f"The strongest geomagnetic storm from 1 January to 21 October 2026 reached Kp 9- ({f['max_kp_2026']:.3f}), first at {f['max_kp_2026_first_ts'][11:]} UTC on "
                              f"{f['max_kp_2026_first_ts'][:10]}; in {f['years_stronger_than_2026']} of the {f['years'] - 1} earlier years since 1932 the same days held a full Kp 9 storm, "
                              f"2024 among them, and in {f['years_equal_to_2026']} one of 9- as strong.")
    assert f["max_kp_2026"] == 26 / 3 or abs(f["max_kp_2026"] - 8.667) < 0.001, f["max_kp_2026"]

    # ---------------- q1102
    T = "noaa_uscrn_solar_monthly"
    d = S(read(T, usecols=["entity", "ts_utc", "value", "node", "geo"]), ["node", "geo"])
    d = d[d.value.notna() & (d.ts_utc.str[5:7] <= "09")].copy(); d["ym"] = d.ts_utc.str[:7]; d["y"] = d.ts_utc.str[:4]
    d["days"] = [calendar.monthrange(int(k[:4]), int(k[5:7]))[1] for k in d.ym]
    rows = []
    f = answer("q1102", "Which of the climate reference stations held had its sunniest January to September in 2026, against the same months of each year it holds?", "", [], rows, [T],
               "NOAA's US Climate Reference Network, monthly mean daily solar radiation (MJ per square metre a day): for each station and year, the mean of January to September "
               "weighted by the days of each month, years holding all nine months; stations holding 2026 and at least five such years.")
    tops = []; best = None; n26 = 0
    for e, z in d.groupby("entity"):
        g = z.groupby("y").agg(n=("ym", "nunique"), w=("days", "sum"))
        z = z.assign(vw=z.value * z.days)
        s_ = z.groupby("y").vw.sum()
        m = {y: float(s_[y] / g.loc[y, "w"]) for y in g.index if g.loc[y, "n"] == 9}
        if "2026" not in m or len(m) < 5:
            continue
        n26 += 1
        rk, top = rank(m, "2026")
        if rk == 1:
            tops.append(e)
        nm = z.node.iloc[0]
        for y in sorted(m):
            rows.append(row(T, e, "solar_radiation, January to September", f"{y}-01-01T00:00:00Z", m[y], "mean daily radiation, January to September (MJ/m2-day)", f"{nm} {y}"))
        if best is None or m["2026"] > best[1]:
            best = (nm, m["2026"], rk, top, len(m))
    set_("q1102", f, "stations_2026_with_5_years", n26); set_("q1102", f, "stations_sunniest_2026", len(tops))
    set_("q1102", f, "sunniest_2026_names", "; ".join(d[d.entity == e].node.iloc[0] for e in sorted(tops)))
    set_("q1102", f, "highest_2026_station", best[0]); set_("q1102", f, "highest_2026_mj_m2_day", best[1])
    set_("q1102", f, "highest_2026_station_rank", best[2]); set_("q1102", f, "highest_2026_station_sunniest_year", best[3]); set_("q1102", f, "highest_2026_station_years", best[4])
    set_("q1102", f, "stations_in_table", int(d.entity.nunique()))
    A["q1102"]["sentence"] = (f"None: of the {f['stations_2026_with_5_years']} climate reference stations held with 2026 and five or more full January-to-September spans, not one had its sunniest in 2026; "
                              f"the sunniest of them, {f['highest_2026_station']}, averaged {f['highest_2026_mj_m2_day']:.1f} MJ per square metre a day, the {ordn(f['highest_2026_station_rank'])} sunniest of its {f['highest_2026_station_years']} years.") if not tops else ""
    assert not tops

    # ---------------- q1103
    T = "noaa_station_weather_hourly"
    parts = []
    for c_ in read(T, usecols=["entity", "variable", "ts_utc", "value", "node", "ba", "geo"], chunks=True):
        c_ = c_[(c_.variable == "temperature_f") & c_.value.notna() & (c_.ts_utc.str[5:10] >= "01-01") & (c_.ts_utc.str[5:10] <= "11-06")].copy()
        c_["y"] = c_.ts_utc.str[:4]; c_["t16"] = c_.ts_utc.str[:16]
        c_ = c_.sort_values(["value", "t16", "entity"]).groupby("y").head(1)
        parts.append(c_)
    d = pd.concat(parts).sort_values(["value", "t16", "entity"]).groupby("y").head(1).set_index("y").sort_index()
    rows = []
    f = answer("q1103", "What was the coldest hour recorded at the airport stations the grids are measured by from 1 January to 6 November 2026, and where, against the coldest of each year since 2019?", "", [], rows, [T],
               "NOAA's hourly temperature (F, ISD-Lite and LCD) at the airport stations the ERW weights each grid's weather by: the lowest reading of 1 January to 6 November (UTC) of each year from 2019. "
               "2026 ends on 6 November because the table's last day may be partial.")
    for y in d.index:
        r_ = d.loc[y]
        set_("q1103", f, f"min_f_{y}", float(r_.value))
        rows.append(row(T, r_.entity, "temperature_f, lowest", r_.ts_utc, r_.value, "the lowest hour of 1 January to 6 November (F)", f"{y} {r_.node}"))
    r_ = d.loc["2026"]
    set_("q1103", f, "min_2026_ts", r_.t16); set_("q1103", f, "min_2026_station", r_.node); set_("q1103", f, "min_2026_ba", r_.ba); set_("q1103", f, "min_2026_geo", r_.geo)
    m = {y: float(d.loc[y, "value"]) for y in d.index}
    set_("q1103", f, "rank_2026_coldest", rank(m, "2026", high=False)[0]); set_("q1103", f, "coldest_year", rank(m, "2026", high=False)[1]); set_("q1103", f, "years", len(m))
    set_("q1103", f, "min_2019_station", d.loc["2019", "node"]); set_("q1103", f, "min_2021_station", d.loc["2021", "node"])
    A["q1103"]["sentence"] = (f"The coldest hour at the grids' airport stations from 1 January to 6 November 2026 was {f['min_f_2026']:.1f}F at {f['min_2026_station']} (Minneapolis-St Paul, MISO) "
                              f"at {f['min_2026_ts'][11:]} UTC on {f['min_2026_ts'][:10]}; of the {f['years']} years since 2019 only 2019 ({f['min_f_2019']:.1f}F) and 2021 ({f['min_f_2021']:.1f}F) were colder in the same days.")
    assert f["min_2026_station"] == "MSP" and f["rank_2026_coldest"] == 3, (f["min_2026_station"], f["rank_2026_coldest"])

    # ---------------- q1104
    T = "eia_crude_tank_farm_stocks_monthly"
    d = read(T, usecols=["entity", "ts_utc", "value"])
    d = d[d.entity.str.endswith(":MCRSFUS1") & (d.ts_utc.str[5:7] == "07") & d.value.notna()]
    m = {t[:4]: float(v) for t, v in zip(d.ts_utc, d.value)}
    rows = [row(T, "eia_crude_tank_farm_stocks:MCRSFUS1", "tank_farm_pipeline_stocks", f"{y}-07-01T00:00:00Z", m[y], "end of July (thousand barrels)", y) for y in sorted(m)]
    f = answer("q1104", "How much crude oil did America hold in its tank farms and pipelines at the end of July 2026, against the end of July of each year since 1981?", "", [], rows, [T],
               "EIA's monthly US crude oil stocks at tank farms and pipelines (MCRSFUS1, thousand barrels), end of July of each year from 1981. "
               "Refinery stocks, lease stocks and the Strategic Petroleum Reserve are not in this series.")
    years_("q1104", f, m, "us_july_kbbl")
    set_("q1104", f, "rank_2026_high", rank(m, "2026")[0]); set_("q1104", f, "rank_2026_low", rank(m, "2026", high=False)[0])
    set_("q1104", f, "highest_year", rank(m, "2026")[1]); set_("q1104", f, "lowest_year", rank(m, "2026", high=False)[1])
    set_("q1104", f, "change_vs_2025_pct", pc(m["2026"], m["2025"]))
    A["q1104"]["sentence"] = (f"America held {f['us_july_kbbl_2026'] / 1e3:.1f} million barrels of crude in tank farms and pipelines at the end of July 2026, {-f['change_vs_2025_pct']:.1f}% less than a year before, "
                              f"the {ordn(f['rank_2026_high'])} most of the {f['years']} Julys since 1981; July 2020 held the most, {f['us_july_kbbl_2020'] / 1e3:.1f} million.")

    # ---------------- q1105
    T = "spp_as_prices"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[d.value.notna()].copy(); d["c"] = ct(d.ts_utc); d = d[d.c.str[:7].isin(["2025-09", "2026-09"])].copy()
    d["reg"] = d.entity.str.split(":").str[1]
    d["k"] = d.variable.str.replace("as_price_dam_", "", regex=False) + d.reg.map(lambda r: "" if r == "SPP" else "_" + r)
    d["y"] = d.c.str[:4]
    g = d.groupby(["k", "y"]).value.agg(["mean", "count"])
    rows = []
    f = answer("q1105", "What did the central plains' grid (SPP) pay on average for an hour of regulation reserve in September 2026, against September 2025?", "", [], rows, [T],
               "SPP's day-ahead market clearing prices for operating reserve (USD per MW of capacity held for an hour), the mean of the hours of September in Central time; "
               "the region SPP, and apart from it the region SWPW, which is in SPP's files from April 2026 (the file does not say what it stands for).")
    for (k, y), r_ in g.iterrows():
        set_("q1105", f, f"{k}_mean_{y}", float(r_["mean"])); set_("q1105", f, f"{k}_hours_{y}", int(r_["count"]))
        rows.append(row(T, "spp:" + ("SPP" if "_" not in k else k.split("_")[1]), "as_price_dam_" + k.split("_")[0], f"{y}-09-01T05:00:00Z", r_["mean"], "mean of September's hours (USD/MW-hour)", f"{k} {y}"))
    for k in ("regup", "regdn"):
        set_("q1105", f, f"{k}_change_pct", pc(f[f"{k}_mean_2026"], f[f"{k}_mean_2025"]))
    A["q1105"]["sentence"] = (f"SPP's day-ahead price for regulation up averaged USD {f['regup_mean_2026']:.2f} per MW-hour in September 2026, {f['regup_change_pct']:.0f}% above September 2025's "
                              f"USD {f['regup_mean_2025']:.2f}; regulation down fell {-f['regdn_change_pct']:.0f}% to USD {f['regdn_mean_2026']:.2f}. In SPP's new region SWPW, regulation up averaged USD {f['regup_SWPW_mean_2026']:.2f}.")

    # ---------------- q1106
    T = "ercot_as_quantities"
    d = read(T, usecols=["entity", "ts_utc", "value"])
    d = d[d.value.notna()].copy(); d["c"] = ct(d.ts_utc); d = d[(d.c.str[:10] >= "2026-09-03") & (d.c.str[:10] <= "2026-10-12")].copy()
    d["s"] = d.entity.str.split(":").str[1]
    g = d.groupby("s").value.agg(["mean", "count", "max", "min"])
    rows = []
    f = answer("q1106", "How much reserve power did Texas's grid buy on average each hour from 3 September to 12 October 2026, by service?", "", [], rows, [T],
               "ERCOT's day-ahead ancillary service plan (MW each hour, report NP4-33-CD), 3 September to 12 October 2026 in Central time: ECRS (ERCOT contingency reserve), "
               "NSPIN (non-spinning reserve), RRS (responsive reserve), REGUP and REGDN (regulation). The plan is the quantity ERCOT procures, not a price.")
    for s_, r_ in g.iterrows():
        set_("q1106", f, f"{s_}_mean_mw", float(r_["mean"])); set_("q1106", f, f"{s_}_hours", int(r_["count"]))
        set_("q1106", f, f"{s_}_max_mw", float(r_["max"])); set_("q1106", f, f"{s_}_min_mw", float(r_["min"]))
        rows.append(row(T, "ercot:" + s_, "quantity_mw_plan, mean", "2026-09-03T05:00:00Z", r_["mean"], "mean MW each hour, 3 September to 12 October 2026", s_))
    set_("q1106", f, "all_services_mean_mw", float(g["mean"].sum())); set_("q1106", f, "largest_service", ext(g["mean"]))
    A["q1106"]["sentence"] = (f"From 3 September to 12 October 2026 Texas's grid planned {f['all_services_mean_mw']:,.0f} MW of reserves each hour on average: non-spinning reserve {f['NSPIN_mean_mw']:,.0f} MW, "
                              f"responsive reserve {f['RRS_mean_mw']:,.0f} MW, contingency reserve {f['ECRS_mean_mw']:,.0f} MW, regulation up {f['REGUP_mean_mw']:,.0f} MW and down {f['REGDN_mean_mw']:,.0f} MW.")

    # ================= BF2. The plants that keep the lights on
    # ---------------- q1107
    T = "eia860_multifuel_generators"
    d = S(read(T, usecols=["capacity_mw", "x_sheet", "x_energy_source_1", "x_switch_between_oil_and_natural_gas", "x_switch_when_operating", "x_state"]),
          ["x_sheet", "x_energy_source_1", "x_switch_between_oil_and_natural_gas", "x_switch_when_operating", "x_state"])
    d = d[(d.x_sheet == "Operable") & (d.x_energy_source_1 == "NG")].copy(); d["c"] = d.capacity_mw.fillna(0).astype(float)
    sw = d[d.x_switch_between_oil_and_natural_gas == "Y"]; rn = sw[sw.x_switch_when_operating == "Y"]
    rows = []
    f = answer("q1107", "Of the gas generators that can switch to oil, how many can switch while running, in EIA's list of October 2026, and in which state the most?", "", [], rows, [T],
               EIA860 + "Generators on EIA-860's multifuel Operable sheet whose first energy source is natural gas; nameplate MW. "
               "'Can switch' is EIA's 'switch between oil and natural gas' Y; 'while running' its 'switch when operating' Y.")
    set_("q1107", f, "refused_in_part", "EIA-860's lists held are data year 2025, read October 2026")
    for k, z in (("ng", d), ("switch", sw), ("running", rn)):
        set_("q1107", f, f"{k}_generators", int(len(z))); set_("q1107", f, f"{k}_mw", float(z.c.sum()))
        rows.append(row(T, "eia860_multifuel:US", f"capacity_mw, {k}", "2025-12-31T00:00:00Z", z.c.sum(), "nameplate MW, Operable, natural gas first", k))
    set_("q1107", f, "running_share_of_switch_mw_pct", 100 * f["running_mw"] / f["switch_mw"])
    st = rn.groupby("x_state").c.sum(); o = sorted(st.index, key=lambda k: (-st[k], k))
    for i, k in enumerate(o[:3]):
        set_("q1107", f, f"top{i + 1}_state", k); set_("q1107", f, f"top{i + 1}_state_mw", float(st[k]))
        rows.append(row(T, "eia860_multifuel:" + k, "capacity_mw, can switch while running", "2025-12-31T00:00:00Z", st[k], "nameplate MW by state", k))
    A["q1107"]["sentence"] = (f"In EIA-860 for 2025, {f['running_generators']:,} of the {f['switch_generators']:,} gas generators that can switch to oil can do it while running, "
                              f"{f['running_mw'] / 1e3:.1f} GW of {f['switch_mw'] / 1e3:.1f} GW ({f['running_share_of_switch_mw_pct']:.0f}%); Florida holds the most, {f['top1_state_mw'] / 1e3:.1f} GW, more than twice New York's {f['top2_state_mw'] / 1e3:.1f} GW.")
    assert f["top1_state"] == "FL" and f["top1_state_mw"] > 2 * f["top2_state_mw"]

    # ---------------- q1108
    T = "eia860_storage_generators"; T2 = "eia860_solar_generators"
    so = S(read(T2, usecols=["x_plant_code", "x_sheet"]), ["x_plant_code", "x_sheet"])
    solar = set(so[so.x_sheet == "Operable"].x_plant_code)
    d = S(read(T, usecols=["capacity_mw", "x_sheet", "x_technology", "x_state", "x_plant_code", "x_nameplate_energy_capacity_mwh"]), ["x_sheet", "x_technology", "x_state", "x_plant_code"])
    d = d[(d.x_sheet == "Operable") & (d.x_technology == "Batteries")].copy()
    d["e"] = num(d.x_nameplate_energy_capacity_mwh).fillna(0); d["c"] = d.capacity_mw.fillna(0).astype(float)
    rows = []
    f = answer("q1108", "Which state's batteries hold the most energy, in EIA's list of October 2026, and how much of it sits beside solar?", "", [], rows, [T, T2],
               EIA860 + "Batteries on EIA-860's energy storage Operable sheet, nameplate energy (MWh) and power (MW). Beside solar means at a plant that also holds a generator "
               "on EIA-860's solar Operable sheet.")
    set_("q1108", f, "refused_in_part", "EIA-860's lists held are data year 2025, read October 2026")
    us = float(d.e.sum()); co = float(d[d.x_plant_code.isin(solar)].e.sum())
    set_("q1108", f, "batteries", int(len(d))); set_("q1108", f, "us_mwh", us); set_("q1108", f, "us_mw", float(d.c.sum()))
    set_("q1108", f, "at_solar_plants_mwh", co); set_("q1108", f, "at_solar_plants_pct", 100 * co / us)
    T3 = "eia860m_operating_generators"
    G = S(read(T3, usecols=["state", "technology", "nameplate_mw", "energy_capacity_mwh"]), ["state", "technology"])
    G = G[G.technology == "Batteries"].copy(); G["c"] = G.nameplate_mw.fillna(0).astype(float); G["e"] = num(G.energy_capacity_mwh).fillna(0)
    g2 = G.groupby("state")[["c", "e"]].sum()
    for s_ in ("CA", "TX", "AZ"):
        set_("q1108", f, f"m860_{s_}_mw", float(g2.loc[s_, "c"])); set_("q1108", f, f"m860_{s_}_mwh", float(g2.loc[s_, "e"])); set_("q1108", f, f"m860_{s_}_hours", float(g2.loc[s_, "e"] / g2.loc[s_, "c"]))
    for s_ in sorted(g2.index):
        rows.append(row(T3, "eia860m:batteries:" + s_, "nameplate_mw", "2026-10-01T00:00:00Z", g2.loc[s_, "c"], "battery MW running, October 2026", s_))
        rows.append(row(T3, "eia860m:batteries:" + s_, "energy_capacity_mwh", "2026-10-01T00:00:00Z", g2.loc[s_, "e"], "battery MWh running, October 2026", s_))
    set_("q1108", f, "m860_states", int(len(g2)))
    set_("q1108", f, "m860_us_mw", float(G.c.sum())); set_("q1108", f, "m860_us_mwh", float(G.e.sum()))
    A["q1108"]["tables"].append(T3)
    A["q1108"]["careful"] += " Beside it, EIA-860M's batteries running in October 2026 (technology Batteries), nameplate MW and energy MWh, for California, Texas and Arizona."
    st = d.groupby("x_state")[["e", "c"]].sum(); o = sorted(st.index, key=lambda k: (-st.loc[k, "e"], k))
    for i, k in enumerate(o[:3]):
        set_("q1108", f, f"top{i + 1}_state", k); set_("q1108", f, f"top{i + 1}_mwh", float(st.loc[k, "e"])); set_("q1108", f, f"top{i + 1}_mw", float(st.loc[k, "c"]))
        set_("q1108", f, f"top{i + 1}_share_pct", 100 * float(st.loc[k, "e"]) / us)
        rows.append(row(T, "eia860_storage:" + k, "nameplate energy, batteries", "2025-12-31T00:00:00Z", st.loc[k, "e"], "MWh by state", k))
    rows.append(row(T, "eia860_storage:US", "nameplate energy, batteries", "2025-12-31T00:00:00Z", us, "MWh, US", "US"))
    rows.append(row(T, "eia860_storage:US", "nameplate energy, batteries at plants with solar", "2025-12-31T00:00:00Z", co, "MWh at plants also holding solar", "US"))
    A["q1108"]["sentence"] = (f"In EIA-860 for 2025, California's batteries held {f['top1_mwh'] / 1e3:.1f} GWh, {f['top1_share_pct']:.0f}% of America's {f['us_mwh'] / 1e3:.1f} GWh, though Texas had nearly as much power "
                              f"({f['top2_mw'] / 1e3:.1f} GW against {f['top1_mw'] / 1e3:.1f} GW); {f['at_solar_plants_pct']:.0f}% of the nation's battery energy sits at plants that also hold solar.")
    assert f["top1_state"] == "CA" and f["top2_state"] == "TX"

    # ---------------- q1109
    T = "eia860_wind_generators"
    d = S(read(T, usecols=["name", "x_sheet", "x_technology", "x_state", "x_number_of_turbines", "x_turbine_hub_height_feet"]), ["name", "x_sheet", "x_technology", "x_state"])
    d = d[(d.x_sheet == "Operable") & (d.x_technology == "Onshore Wind Turbine")].copy()
    d["h"] = num(d.x_turbine_hub_height_feet); d["n"] = num(d.x_number_of_turbines)
    d = d[(d.h > 0) & (d.n > 0)].copy(); d["hn"] = d.h * d.n
    g = d.groupby("x_state")[["hn", "n"]].sum(); g["m"] = g.hn / g.n
    big = g[g.n >= 100]
    rows = []
    f = answer("q1109", "Which state's wind turbines stand the tallest on average, in EIA's list of October 2026?", "", [], rows, [T],
               EIA860 + "Onshore plants on EIA-860's wind Operable sheet: each plant's hub height (feet) weighted by its number of turbines; states with 100 turbines or more.")
    set_("q1109", f, "refused_in_part", "EIA-860's lists held are data year 2025, read October 2026")
    set_("q1109", f, "us_mean_hub_ft", float(d.hn.sum() / d.n.sum())); set_("q1109", f, "turbines", float(d.n.sum()))
    o = sorted(big.index, key=lambda k: (-big.loc[k, "m"], k))
    for i, k in enumerate(o[:3]):
        set_("q1109", f, f"top{i + 1}_state", k); set_("q1109", f, f"top{i + 1}_mean_hub_ft", float(big.loc[k, "m"])); set_("q1109", f, f"top{i + 1}_turbines", float(big.loc[k, "n"]))
    for k in o:
        rows.append(row(T, "eia860_wind:" + k, "hub height, turbine-weighted mean", "2025-12-31T00:00:00Z", big.loc[k, "m"], "mean hub height (feet), states with 100 turbines or more", k))
    lo = sorted(big.index, key=lambda k: (big.loc[k, "m"], k))[0]
    set_("q1109", f, "lowest_state", lo); set_("q1109", f, "lowest_mean_hub_ft", float(big.loc[lo, "m"]))
    t_ = d.sort_values("h", ascending=False, kind="stable").iloc[0]
    set_("q1109", f, "tallest_plant_hub_ft", float(t_.h)); set_("q1109", f, "tallest_plant", t_["name"]); set_("q1109", f, "tallest_plant_state", t_.x_state)
    set_("q1109", f, "states_100_turbines", int(len(big)))
    A["q1109"]["sentence"] = (f"In EIA-860 for 2025, Arizona's wind turbines stand the tallest on average of the {f['states_100_turbines']} states with 100 or more, hubs at {f['top1_mean_hub_ft']:.0f} feet, "
                              f"level with North Carolina's {f['top2_mean_hub_ft']:.0f}; the US mean is {f['us_mean_hub_ft']:.0f} feet, and California's {f['lowest_mean_hub_ft']:.0f} is the lowest.")
    assert f["top1_state"] == "AZ" and f["top2_state"] == "NC" and f["lowest_state"] == "CA"

    # ---------------- q1110
    T = "eia860_solar_generators"
    d = S(read(T, usecols=["capacity_mw", "x_sheet", "x_technology", "x_state", "x_bifacial", "x_operating_year"]), ["x_sheet", "x_technology", "x_state", "x_bifacial"])
    d = d[(d.x_sheet == "Operable") & (d.x_technology == "Solar Photovoltaic")].copy(); d["c"] = d.capacity_mw.fillna(0).astype(float); d["oy"] = num(d.x_operating_year)
    bi = d[d.x_bifacial == "Y"]; d25 = d[d.oy == 2025]
    rows = []
    f = answer("q1110", "How much of America's large solar uses panels that take light on both faces, in EIA's list of October 2026, and in which state the most?", "", [], rows, [T],
               EIA860 + "Photovoltaic generators on EIA-860's solar Operable sheet (1 MW and over), nameplate MW AC; bifacial means EIA's bifacial column Y. "
               "Few generators answer the column (Y or N), so a blank is not a no: the share is a floor.")
    set_("q1110", f, "refused_in_part", "EIA-860's lists held are data year 2025, read October 2026")
    set_("q1110", f, "pv_mw", float(d.c.sum())); set_("q1110", f, "bifacial_mw", float(bi.c.sum())); set_("q1110", f, "bifacial_pct", 100 * f["bifacial_mw"] / f["pv_mw"])
    set_("q1110", f, "generators_answering_bifacial", int(d.x_bifacial.isin(["Y", "N"]).sum())); set_("q1110", f, "pv_generators", int(len(d)))
    set_("q1110", f, "pv_mw_2025", float(d25.c.sum())); set_("q1110", f, "bifacial_mw_2025", float(d25[d25.x_bifacial == "Y"].c.sum()))
    set_("q1110", f, "bifacial_pct_2025", 100 * f["bifacial_mw_2025"] / f["pv_mw_2025"])
    st = bi.groupby("x_state").c.sum(); o = sorted(st.index, key=lambda k: (-st[k], k))
    for i, k in enumerate(o[:3]):
        set_("q1110", f, f"top{i + 1}_state", k); set_("q1110", f, f"top{i + 1}_bifacial_mw", float(st[k]))
        rows.append(row(T, "eia860_solar:" + k, "capacity_mw, bifacial Y", "2025-12-31T00:00:00Z", st[k], "nameplate MW marked bifacial, by state", k))
    for k, v in (("all PV", f["pv_mw"]), ("bifacial Y", f["bifacial_mw"]), ("all PV, began 2025", f["pv_mw_2025"]), ("bifacial Y, began 2025", f["bifacial_mw_2025"])):
        rows.append(row(T, "eia860_solar:US", "capacity_mw, " + k, "2025-12-31T00:00:00Z", v, "nameplate MW, US", k))
    A["q1110"]["sentence"] = (f"In EIA-860 for 2025, at least {f['bifacial_mw'] / 1e3:.1f} GW of America's {f['pv_mw'] / 1e3:.1f} GW of large solar is marked as two-sided (bifacial) panels, {f['bifacial_pct']:.0f}%, "
                              f"and {f['bifacial_pct_2025']:.0f}% of the {f['pv_mw_2025'] / 1e3:.1f} GW that began running in 2025; Texas holds the most, {f['top1_bifacial_mw'] / 1e3:.1f} GW.")
    assert f["top1_state"] == "TX"

    # ---------------- q1111
    T = "ornl_eha_hydropower_units"
    d = S(read(T, usecols=["name", "capacity_mw", "eha_plant_id", "plant_owner", "first_year", "unit_type", "county_fips"]), ["name", "eha_plant_id", "plant_owner", "unit_type"])
    d["county_fips"] = num(d.county_fips).map(lambda x: "" if pd.isna(x) else str(int(x)).zfill(5))
    n_all = len(d); d["fy"] = num(d.first_year); d = d[d.fy.notna()].copy()
    o_ = int(d.fy.min()); old = d[d.fy == o_].copy()
    rows = []
    f = answer("q1111", "Which is the oldest hydropower unit still in operation in America, in Oak Ridge National Laboratory's list of 2026, and how many units are 100 years old or more?", "", [], rows, [T],
               "Oak Ridge National Laboratory's Existing Hydropower Assets units (its edition for fiscal 2026, the fleet in operation, pumped storage included): each unit's first year in service. "
               "100 years old or more means first year 1926 or before. Units without a first year are left out.")
    set_("q1111", f, "oldest_year", o_); set_("q1111", f, "oldest_units", int(len(old)))
    set_("q1111", f, "oldest_names", "; ".join(old.sort_values("name").name)); set_("q1111", f, "oldest_owner", old.sort_values("name").plant_owner.iloc[0])
    set_("q1111", f, "oldest_mw", float(old.capacity_mw.sum())); set_("q1111", f, "oldest_county_fips", old.sort_values("name").county_fips.iloc[0])
    c = d[d.fy <= 1926]
    set_("q1111", f, "units_1926_or_before", int(len(c))); set_("q1111", f, "mw_1926_or_before", float(c.capacity_mw.sum()))
    set_("q1111", f, "units_with_year", int(len(d))); set_("q1111", f, "units", int(n_all)); set_("q1111", f, "plants_1926_or_before", int(c.eha_plant_id.nunique()))
    set_("q1111", f, "mw_all", float(d.capacity_mw.sum()))
    for _, r_ in old.sort_values("name").iterrows():
        rows.append(row(T, "ornl_eha_unit:" + r_["name"], "first_year", "2026-01-01T00:00:00Z", r_.fy, "first year in service", r_["name"]))
    rows.append(row(T, "ornl_eha_unit:US", "units, first year 1926 or before", "2026-01-01T00:00:00Z", len(c), "units", "1926 or before"))
    A["q1111"]["sentence"] = (f"The oldest hydropower units in Oak Ridge's list of 2026 are the {f['oldest_units']} at Whiting, Wisconsin, owned by Consolidated Water Power Co, in service since {o_}; "
                              f"{f['units_1926_or_before']:,} units at {f['plants_1926_or_before']} plants, {f['mw_1926_or_before']:,.0f} MW, are 100 years old or more.")
    assert f["oldest_county_fips"].startswith("55") and o_ == 1891, (f["oldest_county_fips"], o_)

    # ---------------- q1112
    T = "epa_needs_units"
    d = S(read(T, usecols=["geo", "capacity_mw", "x_needs_sheet", "x_fuels", "x_online_year"]), ["geo", "x_needs_sheet", "x_fuels"])
    d = d[(d.x_needs_sheet == "active") & d.x_fuels.str.contains("Natural Gas", regex=False)].copy()
    d["s"] = d.geo.str[3:]; d["c"] = d.capacity_mw.fillna(0).astype(float); d["oy"] = num(d.x_online_year)
    old = d[d.oy <= 1975]
    rows = []
    f = answer("q1112", "Which state has the most gas power capacity older than 50 years, in EPA's list of units of 2025?", "", [], rows, [T],
               "EPA's National Electric Energy Data System (NEEDS) for its 2025 reference case, the active units whose fuels include natural gas, capacity MW as NEEDS gives it. "
               "Older than 50 years means on line in 1975 or before.")
    set_("q1112", f, "us_gas_mw", float(d.c.sum())); set_("q1112", f, "us_old_gas_mw", float(old.c.sum())); set_("q1112", f, "us_old_pct", 100 * f["us_old_gas_mw"] / f["us_gas_mw"])
    st = old.groupby("s").c.sum(); al = d.groupby("s").c.sum(); o = sorted(st.index, key=lambda k: (-st[k], k))
    for i, k in enumerate(o[:3]):
        set_("q1112", f, f"top{i + 1}_state", k); set_("q1112", f, f"top{i + 1}_old_mw", float(st[k])); set_("q1112", f, f"top{i + 1}_old_pct_of_state", 100 * float(st[k]) / float(al[k])); set_("q1112", f, f"top{i + 1}_all_mw", float(al[k]))
        rows.append(row(T, "epa_needs:" + k, "capacity_mw, gas, on line 1975 or before", "2025-12-15T00:00:00Z", st[k], "MW by state", k))
        rows.append(row(T, "epa_needs:" + k, "capacity_mw, gas, all", "2025-12-15T00:00:00Z", al[k], "MW by state, all gas", k))
    T3 = "eia860m_operating_generators"
    G = S(read(T3, usecols=["state", "technology_group", "energy_source", "nameplate_mw", "operating_year"]), ["state", "technology_group", "energy_source"])
    G = G[G.technology_group == "natural_gas"].copy(); G["c"] = G.nameplate_mw.fillna(0).astype(float); G["oy"] = num(G.operating_year)
    Go = G[G.oy <= 1975]; a2 = G.groupby("state").c.sum(); o2 = Go.groupby("state").c.sum()
    for s_ in ("NY", "TX"):
        set_("q1112", f, f"m860_{s_}_old_mw", float(o2[s_])); set_("q1112", f, f"m860_{s_}_all_mw", float(a2[s_])); set_("q1112", f, f"m860_{s_}_old_pct", 100 * float(o2[s_]) / float(a2[s_]))
    for s_ in sorted(a2.index):
        rows.append(row(T3, "eia860m:natural_gas:" + s_, "nameplate_mw, on line 1975 or before", "2026-10-01T00:00:00Z", float(o2.get(s_, 0.0)), "MW running October 2026, on line 1975 or before", s_))
        rows.append(row(T3, "eia860m:natural_gas:" + s_, "nameplate_mw, all", "2026-10-01T00:00:00Z", a2[s_], "MW running October 2026, all", s_))
    set_("q1112", f, "m860_states", int(len(a2)))
    set_("q1112", f, "m860_us_old_mw", float(Go.c.sum())); set_("q1112", f, "m860_us_all_mw", float(G.c.sum())); set_("q1112", f, "m860_us_old_pct", 100 * float(Go.c.sum()) / float(G.c.sum()))
    set_("q1112", f, "m860_NY_old_ng_primary_mw", float(Go[(Go.state == "NY") & (Go.energy_source == "NG")].c.sum()))
    e2 = S(read(T, usecols=["geo", "capacity_mw", "x_needs_sheet", "x_fuels", "x_online_year", "x_plant_type"]), ["geo", "x_needs_sheet", "x_fuels", "x_plant_type"])
    e2 = e2[(e2.x_needs_sheet == "active") & (e2.geo == "US-NY") & e2.x_fuels.str.contains("Natural Gas", regex=False) & e2.x_fuels.str.contains("Oil", regex=False)
            & (e2.x_plant_type == "O/G Steam") & (num(e2.x_online_year) <= 1975)]
    set_("q1112", f, "NY_old_steam_listing_oil_mw", float(e2.capacity_mw.fillna(0).astype(float).sum()))
    A["q1112"]["tables"].append(T3)
    A["q1112"]["careful"] += (" Beside it, EIA-860M's generators running in October 2026 in its natural gas group (primary energy source gas), nameplate MW, on line 1975 or before; "
                              "and NEEDS' New York steam units of 1975 or before whose fuels list oil beside gas.")
    A["q1112"]["sentence"] = (f"In EPA's list of units for 2025, Texas has the most gas capacity on line since 1975 or before, {f['top1_old_mw'] / 1e3:.1f} GW, {f['top1_old_pct_of_state']:.0f}% of its gas; "
                              f"New York's {f['top2_old_mw'] / 1e3:.1f} GW is {f['top2_old_pct_of_state']:.0f}% of its own; across America {f['us_old_gas_mw'] / 1e3:.1f} GW, {f['us_old_pct']:.0f}%.")
    assert f["top1_state"] == "TX" and f["top2_state"] == "NY"

    # ================= BF3. What could be built, and who serves whom
    # ---------------- q1113
    T = "ornl_hydropower_pipeline"
    d = S(read(T, usecols=["capacity_mw", "status", "project_type", "state"]), ["status", "project_type", "state"])
    d = d[d.project_type == "PSH"].copy()
    rows = []
    f = answer("q1113", "Which state has the most pumped storage hydropower in development, in Oak Ridge National Laboratory's list of 2026?", "", [], rows, [T],
               "Oak Ridge National Laboratory's US hydropower development pipeline (2026), the pumped storage projects, MW as proposed; most hold a preliminary permit, "
               "which reserves a site for study and is not a decision to build.")
    set_("q1113", f, "psh_projects", int(len(d))); set_("q1113", f, "psh_mw", float(d.capacity_mw.sum()))
    for k, v in d.groupby("status").capacity_mw.sum().items():
        set_("q1113", f, f"psh_mw_{k}", float(v))
    st = d.groupby("state").capacity_mw.agg(["sum", "count"]); o = sorted(st.index, key=lambda k: (-st.loc[k, "sum"], k))
    for i, k in enumerate(o[:3]):
        set_("q1113", f, f"top{i + 1}_state", k); set_("q1113", f, f"top{i + 1}_mw", float(st.loc[k, "sum"])); set_("q1113", f, f"top{i + 1}_projects", int(st.loc[k, "count"]))
    for k in o:
        rows.append(row(T, "ornl_hydro_pipeline:" + k, "capacity_mw, pumped storage", "2026-04-20T00:00:00Z", st.loc[k, "sum"], "MW by state", k))
        rows.append(row(T, "ornl_hydro_pipeline:" + k, "projects, pumped storage", "2026-04-20T00:00:00Z", st.loc[k, "count"], "projects by state", k))
    set_("q1113", f, "psh_states", int(len(o)))
    set_("q1113", f, "top1_share_pct", 100 * f["top1_mw"] / f["psh_mw"])
    d2 = S(read(T, usecols=["capacity_mw", "project_type", "permit_status"]), ["project_type", "permit_status"])
    d2 = d2[d2.project_type == "PSH"].copy(); d2["k"] = d2.permit_status.str.lower().str.replace(" ", "_", regex=False)
    for k, z in d2.groupby("k"):
        set_("q1113", f, f"permit_{k}_mw", float(z.capacity_mw.sum())); set_("q1113", f, f"permit_{k}_projects", int(len(z)))
        rows.append(row(T, "ornl_hydro_pipeline:PSH", "capacity_mw, " + k, "2026-04-20T00:00:00Z", z.capacity_mw.sum(), "MW by permit status", k))
    T3 = "eia860m_operating_generators"
    G = S(read(T3, usecols=["technology", "nameplate_mw"]), ["technology"]); G = G[G.technology == "Hydroelectric Pumped Storage"]
    set_("q1113", f, "running_psh_mw", float(G.nameplate_mw.sum())); set_("q1113", f, "running_psh_generators", int(len(G)))
    rows.append(row(T3, "eia860m:pumped_storage:US", "nameplate_mw", "2026-10-01T00:00:00Z", G.nameplate_mw.sum(), "pumped storage running, October 2026 (MW)", "US"))
    A["q1113"]["tables"].append(T3)
    A["q1113"]["careful"] += " Beside it, EIA-860M's pumped storage running in October 2026, nameplate MW."
    A["q1113"]["sentence"] = (f"California has the most pumped storage hydropower in development in Oak Ridge's list of 2026, {f['top1_mw'] / 1e3:.1f} GW in {f['top1_projects']} projects, "
                              f"{f['top1_share_pct']:.0f}% of America's {f['psh_mw'] / 1e3:.1f} GW; of all of it, only {f['psh_mw_under_construction']:.2f} MW is under construction.")
    assert f["top1_state"] == "CA"

    # ---------------- q1114
    T = "ornl_npd_potential"
    d = S(read(T, usecols=["entity_id", "name", "capacity_mw", "operator", "state", "river", "federal_regulator", "potential_mwh_year"]), ["entity_id", "name", "operator", "state", "river", "federal_regulator"])
    b = d.sort_values(["capacity_mw", "entity_id"], ascending=[False, False]).iloc[0]
    rows = [row(T, b.entity_id, "capacity_mw", "2011-01-01T00:00:00Z", b.capacity_mw, "potential MW", b["name"]),
            row(T, "ornl_npd:US", "capacity_mw, all dams", "2011-01-01T00:00:00Z", d.capacity_mw.sum(), "potential MW, all", "all")]
    f = answer("q1114", "Which dam that makes no power could make the most, in Oak Ridge National Laboratory's list?", "", [], rows, [T],
               "Oak Ridge National Laboratory's assessment of US non-powered dams with 1 MW or more of potential (its file of fiscal 2011, NHAAP_NPD_FY11): the potential MW and MWh a year. "
               "A dam's state may have changed since the assessment.")
    set_("q1114", f, "dams", int(len(d))); set_("q1114", f, "total_mw", float(d.capacity_mw.sum()))
    set_("q1114", f, "top_name", b["name"]); set_("q1114", f, "top_state", b.state); set_("q1114", f, "top_river", b.river)
    set_("q1114", f, "top_mw", float(b.capacity_mw)); set_("q1114", f, "top_mwh_year", float(b.potential_mwh_year))
    set_("q1114", f, "top_owner", b.operator); set_("q1114", f, "top_regulator", b.federal_regulator)
    set_("q1114", f, "dams_over_10_mw", int((d.capacity_mw > 10).sum()))
    A["q1114"]["sentence"] = (f"In Oak Ridge's assessment of dams without power (fiscal 2011), Ohio River Locks and Dam 53, between Illinois and Kentucky, could make the most: {f['top_mw']:.0f} MW, "
                              f"about {f['top_mwh_year'] / 1e6:.2f} TWh a year, of the {f['total_mw'] / 1e3:.1f} GW found at {f['dams']} such dams.")
    assert f["top_name"] == "OHIO RIVER LOCKS & DAM 53"

    # ---------------- q1115
    T = "lbnl_solar_projects"
    d = S(read(T, usecols=["capacity_mw", "technology", "cod_year"]), ["technology"])
    d["y"] = num(d.cod_year); d = d[(d.technology == "PV") & d.capacity_mw.notna() & d.y.notna()].copy(); d["y"] = d.y.astype(int).astype(str)
    rows = []
    f = answer("q1115", "How large was the typical large solar project built in 2025, against those built in 2015?", "", [], rows, [T],
               "Answered in part: LBNL's utility-scale solar data (its update of 2025) ends with projects that began commercial operation in 2024. "
               "PV projects only, MW AC; the typical project is the median, its middle one.")
    set_("q1115", f, "refused_in_part", "lbnl_solar_projects ends with 2024; no project of 2025 is held")
    set_("q1115", f, "last_year", max(d.y)); set_("q1115", f, "projects_2025", int((d.y == "2025").sum()))
    for k in ("2014", "2015", "2024"):
        z = d[d.y == k].capacity_mw.astype(float).tolist()
        set_("q1115", f, f"median_mw_{k}", float(statistics.median(z))); set_("q1115", f, f"projects_{k}", len(z)); set_("q1115", f, f"mean_mw_{k}", sum(z) / len(z))
        rows.append(row(T, "lbnl_solar:PV", "capacity_mw, median", f"{k}-01-01T00:00:00Z", f[f"median_mw_{k}"], "median MW AC of PV projects by year of commercial operation", k))
    set_("q1115", f, "min_mw", float(d.capacity_mw.min()))
    for k in ("2020", "2021", "2022", "2023"):
        set_("q1115", f, f"median_mw_{k}", float(statistics.median(d[d.y == k].capacity_mw.astype(float).tolist())))
    A["q1115"]["sentence"] = (f"Answered for 2024, LBNL's last year: the typical large solar project that began running in 2024 was {f['median_mw_2024']:.0f} MW, "
                              f"four times the {f['median_mw_2015']:.1f} MW of 2015 ({f['projects_2024']} projects against {f['projects_2015']}).")
    assert 4 <= f["median_mw_2024"] / f["median_mw_2015"] < 4.1

    # ---------------- q1116
    T = "utility_service_territories"
    d = S(read(T, usecols=["name", "x_utility_number", "x_state", "x_county"]), ["name", "x_utility_number", "x_state", "x_county"])
    c = d.drop_duplicates(["x_utility_number", "x_state", "x_county"]).groupby("x_utility_number").agg(n=("x_county", "size"), s=("x_state", "nunique"))
    nm = d.drop_duplicates("x_utility_number", keep="last").set_index("x_utility_number").name
    o = sorted(c.index, key=lambda u: (-c.loc[u, "n"], u))
    rows = []
    f = answer("q1116", "Which utility's service territory covers the most ground, in EIA's map of October 2026?", "", [], rows, [T],
               "Refused as asked: EIA-861's service territory table (data year 2025, read October 2026) lists the counties each utility serves, not their area. "
               "The utilities serving the most counties are given instead; a utility may serve part of a county.")
    set_("q1116", f, "refused", "utility_service_territories holds counties, not area")
    for i, u in enumerate(o[:3]):
        set_("q1116", f, f"top{i + 1}_utility", nm[u]); set_("q1116", f, f"top{i + 1}_counties", int(c.loc[u, "n"])); set_("q1116", f, f"top{i + 1}_states", int(c.loc[u, "s"]))
        rows.append(row(T, "eia861:" + u, "counties served", "2025-01-01T00:00:00Z", c.loc[u, "n"], "counties", nm[u]))
    set_("q1116", f, "utilities", int(len(c)))
    A["q1116"]["sentence"] = (f"Refused as asked: EIA's table holds counties, not area. The Western Area Power Administration serves the most counties, {f['top1_counties']} in {f['top1_states']} states; "
                              f"Georgia Power is next, {f['top2_counties']}, all in Georgia.")
    A["q1116"]["refused"] = True
    assert f["top2_utility"] == "Georgia Power Co" and f["top2_states"] == 1

    # ---------------- q1117
    T = "eia860_emission_controls"; T2 = "eia860_boilers"; T3 = "eia860m_operating_generators"
    e = S(read(T, usecols=["x_plant_code", "x_so2_control_id", "x_status", "x_equipment_type"]), ["x_plant_code", "x_so2_control_id", "x_status", "x_equipment_type"])
    e = e[(e.x_so2_control_id != "") & (e.x_status == "OP")]
    ctl = e.groupby(["x_plant_code", "x_so2_control_id"]).x_equipment_type.apply(lambda s_: set(s_)).to_dict()
    b = S(read(T2, usecols=["x_plant_code", "x_primary_fuel_1", "x_boiler_status", "x_so2_control_ids", "x_generator_ids"]), ["x_plant_code", "x_primary_fuel_1", "x_boiler_status", "x_so2_control_ids", "x_generator_ids"])
    b = b[b.x_primary_fuel_1.isin(COAL) & (b.x_boiler_status.str.upper() == "OP")].copy()
    order = {"none": 0, "other_so2": 1, "scrubber": 2}

    def kind(r_):
        ty = set()
        for i in [i for i in r_.x_so2_control_ids.split(";") if i]:
            ty |= ctl.get((r_.x_plant_code, i), set())
        return "scrubber" if ty & set(FGD) else ("other_so2" if ty else "none")
    b["k"] = [kind(r_) for r_ in b.itertuples()]
    fit = {}
    for r_ in b.itertuples():
        for g_ in [g_ for g_ in r_.x_generator_ids.split(";") if g_]:
            o_ = fit.get((r_.x_plant_code, g_), "none")
            fit[(r_.x_plant_code, g_)] = r_.k if order[r_.k] > order[o_] else o_
    G = S(read(T3, usecols=["plant_id", "generator_id", "state", "technology_group", "nameplate_mw"]), ["plant_id", "generator_id", "state", "technology_group"])
    G = G[G.technology_group == "coal"].copy(); G["c"] = G.nameplate_mw.fillna(0).astype(float)
    G["k"] = [fit.get((p, g_), "unlinked") for p, g_ in zip(G.plant_id, G.generator_id)]
    rows = []
    f = answer("q1117", "How much of America's coal power is fitted to scrub sulphur from its smoke, in EIA's list of October 2026, and in which state the most?", "", [], rows, [T, T2, T3],
               EIA860 + "Coal generators operating in EIA-860M of October 2026 (nameplate MW), linked by plant and generator to the coal boilers operating in EIA-860 for 2025, "
               "and through each boiler's SO2 control ids to the operating SO2 controls. A scrubber is EIA's flue gas desulfurization: codes SP, SD, TR, VE, CD, JB, PA, MA; "
               "other SO2 controls (dry sorbent injection and the like) are counted apart. A generator with several boilers takes its best-fitted boiler.")
    set_("q1117", f, "refused_in_part", "EIA-860's environmental lists held are data year 2025; capacity from EIA-860M of October 2026")
    for k in ("scrubber", "other_so2", "none"):
        set_("q1117", f, f"boilers_{k}", int((b.k == k).sum()))
    tot = float(G.c.sum()); set_("q1117", f, "coal_mw", tot)
    for k in ("scrubber", "other_so2", "none", "unlinked"):
        v = float(G[G.k == k].c.sum()); set_("q1117", f, f"coal_mw_{k}", v); set_("q1117", f, f"coal_pct_{k}", 100 * v / tot)
        rows.append(row(T3, "eia860m:coal:US", "nameplate_mw, " + k, "2026-10-01T00:00:00Z", v, "coal MW by SO2 control", k))
    st = G[G.k == "scrubber"].groupby("state").c.sum(); al = G.groupby("state").c.sum(); o = sorted(st.index, key=lambda k: (-st[k], k))
    for i, k in enumerate(o[:3]):
        set_("q1117", f, f"top{i + 1}_state", k); set_("q1117", f, f"top{i + 1}_scrubbed_mw", float(st[k])); set_("q1117", f, f"top{i + 1}_pct_of_state", 100 * float(st[k]) / float(al[k]))
        rows.append(row(T3, "eia860m:coal:" + k, "nameplate_mw, scrubber", "2026-10-01T00:00:00Z", st[k], "coal MW with a scrubber, by state", k))
    A["q1117"]["sentence"] = (f"Of the {tot / 1e3:.1f} GW of coal generators running in EIA's list of October 2026, {f['coal_mw_scrubber'] / 1e3:.1f} GW ({f['coal_pct_scrubber']:.0f}%) burn in boilers "
                              f"fitted with an operating sulphur scrubber in EIA-860 for 2025, and {f['coal_pct_none']:.0f}% have no SO2 control; West Virginia has the most scrubbed, "
                              f"{f['top1_scrubbed_mw'] / 1e3:.1f} GW, {f['top1_pct_of_state']:.0f}% of its coal.")
    assert f["top1_state"] == "WV"

    # ================= BF4. Abroad
    # ---------------- q1118
    T = "cer_electricity_trade"
    d = S(read(T, usecols=["entity", "variable", "ts_utc", "value", "freq"]), ["freq"])
    d = d[(d.entity == "cer_trade:CA") & (d.freq == "P1M") & d.value.notna()].copy(); d["ym"] = d.ts_utc.str[:7]
    rows = []
    f = answer("q1118", "Which Canadian province bought the most electricity from the US from January to July 2026, against the same months of 2025?", "", [], rows, [T],
               "Refused as asked: the Canada Energy Regulator's monthly trade held is Canada's with the US as a whole; by province it holds only exports, by year, to 2025. "
               "Canada's imports from (and exports to) the US, January to July of each year from 2010 (MWh), are given instead.")
    set_("q1118", f, "refused", "cer_electricity_trade holds monthly trade for Canada as a whole; by province only exports, yearly")
    for v in ("imports", "exports"):
        m = ym9(d[d.variable == v].set_index("ym").value, 7)
        for y in sorted(m):
            set_("q1118", f, f"{v}_jan_jul_mwh_{y}", m[y])
            rows.append(row(T, "cer_trade:CA", v, f"{y}-01-01T00:00:00Z", m[y], f"{v}, January to July (MWh)", y))
        set_("q1118", f, "first_year", min(m)); set_("q1118", f, "years", len(m))
        set_("q1118", f, f"{v}_change_pct", pc(m["2026"], m["2025"])); set_("q1118", f, f"{v}_rank_2026_high", rank(m, "2026")[0])
        if v == "imports":
            set_("q1118", f, "imports_highest_year", rank(m, "2026")[1])
    A["q1118"]["sentence"] = (f"Refused as asked: the months hold Canada as a whole. Canada bought {f['imports_jan_jul_mwh_2026'] / 1e6:.1f} TWh from the US from January to July 2026, "
                              f"{-f['imports_change_pct']:.0f}% less than a year before, and sold it {f['exports_jan_jul_mwh_2026'] / 1e6:.1f} TWh, {f['exports_change_pct']:.0f}% more.")
    A["q1118"]["refused"] = True

    # ---------------- q1119
    T = "statbank_moldova_electricity_monthly"
    d = read(T, usecols=["variable", "ts_utc", "value"]); d = d[d.value.notna()].copy(); d["ym"] = d.ts_utc.str[:7]
    imp = ym9(d[d.variable == "imports"].set_index("ym").value, 8); gic = ym9(d[d.variable == "gross_inland_consumption"].set_index("ym").value, 8)
    pro = ym9(d[d.variable == "production"].set_index("ym").value, 8)
    rows = []
    f = answer("q1119", "How much electricity did Moldova import from January to August 2026, against the same months of each year since 2015?", "", [], rows, [T],
               "Moldova's National Bureau of Statistics, monthly electricity balance (MWh): imports, production and gross inland consumption, January to August of each year from 2015.")
    years_("q1119", f, imp, "imports_jan_aug_mwh")
    for y in sorted(imp):
        set_("q1119", f, f"imports_share_of_gic_pct_{y}", 100 * imp[y] / gic[y])
        rows.append(row(T, "statbank_md:md", "imports", f"{y}-01-01T00:00:00Z", imp[y], "imports, January to August (MWh)", y))
        rows.append(row(T, "statbank_md:md", "gross_inland_consumption", f"{y}-01-01T00:00:00Z", gic[y], "use, January to August (MWh)", y))
    set_("q1119", f, "rank_2026_high", rank(imp, "2026")[0]); set_("q1119", f, "highest_year", rank(imp, "2026")[1])
    set_("q1119", f, "change_vs_2025_pct", pc(imp["2026"], imp["2025"]))
    set_("q1119", f, "production_2026_mwh", pro["2026"]); set_("q1119", f, "gic_2026_mwh", gic["2026"])
    A["q1119"]["sentence"] = (f"Moldova imported {f['imports_jan_aug_mwh_2026'] / 1e6:.2f} TWh from January to August 2026, {-f['change_vs_2025_pct']:.1f}% less than in 2025, the most of any year since 2015 but 2025; "
                              f"imports were {f['imports_share_of_gic_pct_2026']:.0f}% of the electricity it used, against {f['imports_share_of_gic_pct_2024']:.0f}% in the same months of 2024.")
    assert f["highest_year"] == "2025" and f["rank_2026_high"] == 2

    # ---------------- q1120
    T = "dosm_malaysia_electricity_monthly"
    d = read(T, usecols=["variable", "ts_utc", "value"]); d = d[d.value.notna()].copy(); d["ym"] = d.ts_utc.str[:7]
    loc = ym9(d[d.variable == "consumption_local"].set_index("ym").value, 6)
    rows = []
    f = answer("q1120", "How much electricity did Malaysia's industry use from January to June 2026, against the same months of each year since 2018?", "", [], rows, [T],
               "Refused as asked: the Department of Statistics Malaysia's table held gives the electricity used in Malaysia, by homes and by commerce (MWh); "
               "the two sum to the whole, so industry is not apart. The whole, January to June of each year from 2018, and its two parts, are given instead.")
    set_("q1120", f, "refused", "dosm_malaysia_electricity_monthly holds homes and commerce, not industry")
    years_("q1120", f, loc, "local_jan_jun_mwh")
    for y in sorted(loc):
        rows.append(row(T, "dosm:MY", "consumption_local", f"{y}-01-01T00:00:00Z", loc[y], "use in Malaysia, January to June (MWh)", y))
    set_("q1120", f, "rank_2026_high", rank(loc, "2026")[0]); set_("q1120", f, "change_vs_2025_pct", pc(loc["2026"], loc["2025"])); set_("q1120", f, "change_vs_2018_pct", pc(loc["2026"], loc["2018"]))
    dm = ym9(d[d.variable == "consumption_local_domestic"].set_index("ym").value, 6); cm = ym9(d[d.variable == "consumption_local_commercial"].set_index("ym").value, 6)
    for v, z in (("consumption_local_domestic", dm), ("consumption_local_commercial", cm)):
        set_("q1120", f, f"{v}_2026", z["2026"]); set_("q1120", f, f"{v}_2025", z["2025"]); set_("q1120", f, f"{v}_change_pct", pc(z["2026"], z["2025"]))
    set_("q1120", f, "local_minus_domestic_commercial_2026", loc["2026"] - dm["2026"] - cm["2026"])
    A["q1120"]["sentence"] = (f"Refused as asked: the table holds homes and commerce, not industry. Malaysia used {f['local_jan_jun_mwh_2026'] / 1e6:.1f} TWh from January to June 2026, "
                              f"{f['change_vs_2025_pct']:.1f}% more than in 2025 and the most of the {f['years']} years held, {f['change_vs_2018_pct']:.0f}% more than in 2018.")
    A["q1120"]["refused"] = True
    assert f["rank_2026_high"] == 1
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_bf.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBF.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
