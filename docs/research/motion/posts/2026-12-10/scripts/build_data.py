"""Chain 835 (sessions 15600 on): the figures of the posts of 10 December 2026, computed from ERW tables.

Reads the tables in C:/Users/Shared/Documents/erw/warehouse/output (read only) and writes one CSV a finding to
docs/research/motion/posts/2026-12-10/data/, each with a header naming the table, its source and when it was read.
Usage: python build_data.py <finding> [--out DIR]   finding: ercot_adds | pjm_prices | christmas | coal | gasoline
Nothing is estimated: a figure missing from a table stops the script with an error.
"""
import datetime as dt
import os
import sys

import pandas as pd

TABLES = "C:/Users/Shared/Documents/erw/warehouse/output/"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "data")


def read(table, usecols=None):
    path = TABLES + table + ".csv"
    n, head = 0, []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#"):
                n += 1
                head.append(line.rstrip("\n"))
            else:
                break
    # skip the header lines by count: comment="#" would cut rows whose text holds a "#"
    return pd.read_csv(path, skiprows=n, usecols=usecols, low_memory=False), head


def write(name, df, notes):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name + ".csv")
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        for line in notes:
            fh.write("# " + line + "\n")
        fh.write("# computed " + now + " by docs/research/motion/posts/2026-12-10/scripts/build_data.py\n")
        df.to_csv(fh, index=False)
    print(df.to_string())
    print("written", path)


def ercot_adds():
    """Generating capacity that entered service in ERCOT, by technology, in the same eleven months of each year
    (December to October: the October 2026 EIA-860M is the newest month the table holds)."""
    g, _ = read("eia860m_operating_generators")
    vint = sorted(g.vintage.astype(str).unique())
    e = g[g.balancing_authority == "ERCO"].copy()
    e["ym"] = e.operating_year * 100 + e.operating_month
    rows = []
    for y in range(2019, 2026):
        s = e[(e.ym >= y * 100 + 12) & (e.ym <= (y + 1) * 100 + 10)]
        for tech, mw in s.groupby("technology_group").nameplate_mw.sum().items():
            rows.append({"window": f"Dec {y} to Oct {y + 1}", "start": f"{y}-12", "end": f"{y + 1}-10",
                         "technology_group": tech, "nameplate_mw": round(mw, 1), "generators": int((s.technology_group == tech).sum())})
    df = pd.DataFrame(rows)
    write("ercot_adds", df, [
        "ERCOT: nameplate capacity (MW) of generators in service, by the month they entered service, December to October",
        "ERW table: eia860m_operating_generators (balancing_authority ERCO), EIA-860M vintage " + ",".join(vint),
        "Original source: U.S. Energy Information Administration, Preliminary Monthly Electric Generator Inventory (EIA-860M)",
        "Generators retired since they entered service are not in the operating list, so earlier windows can be slightly low",
    ])


def pjm_prices():
    """Average residential price, January to September, 2026 against 2025: revenue-weighted (price times sales over sales)."""
    p, _ = read("eia_retail_electricity_prices", ["entity", "ts_utc", "value", "unit"])
    s, _ = read("eia_retail_sales_monthly", ["entity", "ts_utc", "value", "unit"])
    p = p[p.entity.str.endswith(":RES")].copy()
    s = s[s.entity.str.startswith("eia:retail_sales:") & s.entity.str.endswith(":RES")].copy()
    p["st"] = p.entity.str.split(":").str[2]
    s["st"] = s.entity.str.split(":").str[2]
    m = p.merge(s, on=["st", "ts_utc"], suffixes=("_p", "_s"))
    m["ts"] = pd.to_datetime(m.ts_utc).dt.tz_localize(None)
    last = m.ts.max()
    assert last.month == 9 and last.year == 2026, last
    rows = []
    for st in sorted(m.st.unique()):
        x = m[m.st == st]
        out = {"state": st}
        short = False
        for y in (2024, 2025, 2026):
            w = x[(x.ts >= f"{y}-01-01") & (x.ts <= f"{y}-09-01")]
            if len(w) != 9:
                print(f"left out: {st} {y} has {len(w)} of 9 months in both tables")
                short = True
                break
            out[f"usd_mwh_{y}"] = round((w.value_p * w.value_s).sum() / w.value_s.sum(), 2)
            out[f"sales_mwh_{y}"] = w.value_s.sum()
        if short:
            continue
        out["pct_2026_vs_2025"] = round(100 * (out["usd_mwh_2026"] / out["usd_mwh_2025"] - 1), 1)
        out["pct_2026_vs_2024"] = round(100 * (out["usd_mwh_2026"] / out["usd_mwh_2024"] - 1), 1)
        rows.append(out)
    df = pd.DataFrame(rows).sort_values("pct_2026_vs_2025", ascending=False)
    # two groups: the eight jurisdictions that lie mostly inside PJM, and every other state the tables hold in full
    pjm8 = ["DC", "DE", "MD", "NJ", "OH", "PA", "VA", "WV"]
    states = df[(df.state.str.len() == 2) & (df.state != "US")]
    groups = []
    for name, sel in (("PJM8", states[states.state.isin(pjm8)]), ("REST", states[~states.state.isin(pjm8)])):
        g = {"state": name}
        for y in (2024, 2025, 2026):
            g[f"usd_mwh_{y}"] = round((sel[f"usd_mwh_{y}"] * sel[f"sales_mwh_{y}"]).sum() / sel[f"sales_mwh_{y}"].sum(), 2)
            g[f"sales_mwh_{y}"] = sel[f"sales_mwh_{y}"].sum()
        g["pct_2026_vs_2025"] = round(100 * (g["usd_mwh_2026"] / g["usd_mwh_2025"] - 1), 1)
        g["pct_2026_vs_2024"] = round(100 * (g["usd_mwh_2026"] / g["usd_mwh_2024"] - 1), 1)
        g["members"] = " ".join(sorted(sel.state))
        groups.append(g)
    df = pd.concat([df, pd.DataFrame(groups)], ignore_index=True)
    write("pjm_prices", df, [
        "PJM8 = DC DE MD NJ OH PA VA WV (mostly inside PJM); REST = every other state held for all 27 months (CO and NM lack months in 2026 and are left out of both)",
        "Average residential electricity price, January to September of each year, weighted by residential sales (USD/MWh; 10 USD/MWh = 1 cent/kWh)",
        "ERW tables: eia_retail_electricity_prices (entity eia:retail_price:<state>:RES) and eia_retail_sales_monthly (eia:retail_sales:<state>:RES)",
        "Original source: U.S. Energy Information Administration, Electric Power Monthly (form EIA-861M), retail sales and average price by state",
        "US is EIA's national total; regional rows (NEW, MAT, ...) are EIA's census divisions",
    ])


def christmas():
    """Lower 48 daily demand on Christmas Day against the weekdays of 1 to 20 December of the same year."""
    d, _ = read("eia930_daily_demand", ["entity", "ts_utc", "value", "unit"])
    u = d[d.entity == "eia930:US48"].copy()
    u["day"] = pd.to_datetime(u.ts_utc).dt.tz_localize(None)
    u = u.set_index("day").value.sort_index()
    rows = []
    for y in range(2019, 2026):
        dec = u[(u.index >= f"{y}-12-01") & (u.index <= f"{y}-12-31")]
        if len(dec) != 31:
            raise SystemExit(f"{y}: December has {len(dec)} days")
        wk = dec[(dec.index.dayofweek < 5) & (dec.index.day <= 20)]
        x = dec[pd.Timestamp(f"{y}-12-25")]
        rows.append({"year": y, "christmas_mwh": x, "weekday_1_20_mean_mwh": round(wk.mean()), "weekdays": len(wk),
                     "pct_vs_weekdays": round(100 * (x / wk.mean() - 1), 1),
                     "rank_in_december_low_to_high": int(dec.rank(method="min")[pd.Timestamp(f"{y}-12-25")]),
                     "december_min_day": dec.idxmin().date().isoformat(), "december_min_mwh": dec.min()})
    df = pd.DataFrame(rows)
    write("christmas", df, [
        "Lower 48 electricity demand by day (MWh, EIA's day in Eastern time): Christmas Day against the mean of the weekdays of 1 to 20 December",
        "ERW table: eia930_daily_demand (entity eia930:US48)",
        "Original source: U.S. Energy Information Administration, Hourly Electric Grid Monitor (form EIA-930), daily region data",
    ])
    days = u[(u.index >= "2025-12-01") & (u.index <= "2025-12-31")].reset_index()
    days.columns = ["day", "demand_mwh"]
    write("christmas_dec2025_days", days, [
        "Lower 48 electricity demand by day, December 2025 (MWh, EIA's day in Eastern time)",
        "ERW table: eia930_daily_demand (entity eia930:US48)",
        "Original source: U.S. Energy Information Administration, Hourly Electric Grid Monitor (form EIA-930)",
    ])


def coal():
    """Coal generating capacity retired by year (nameplate MW)."""
    a, _ = read("eia860m_retired_generators_all")
    b, _ = read("eia860m_retired_generators")
    va, vb = sorted(a.vintage.astype(str).unique()), sorted(b.vintage.astype(str).unique())
    a = a[a.technology_group == "coal"].copy()
    b = b[b.technology_group == "coal"].copy()
    a["year"] = a.retirement_date.astype(str).str[:4].astype(int)
    b["year"] = b.retirement_date.astype(str).str[:4].astype(int)
    rows = []
    for y in range(2012, 2027):
        src = b if y >= 2025 else a
        s = src[src.year == y]
        rows.append({"year": y, "coal_retired_mw": round(s.nameplate_mw.sum(), 1), "generators": len(s),
                     "table": "eia860m_retired_generators" if y >= 2025 else "eia860m_retired_generators_all",
                     "through": "2026-10" if y == 2026 else f"{y}-12"})
    df = pd.DataFrame(rows)
    write("coal", df, [
        "US coal generating capacity retired, by year of retirement (nameplate MW); 2026 is January to October",
        "ERW tables: eia860m_retired_generators_all (EIA-860M vintage " + ",".join(va) + ") for 2012 to 2024; eia860m_retired_generators (vintage " + ",".join(vb) + ") for 2025 and 2026",
        "Original source: U.S. Energy Information Administration, Preliminary Monthly Electric Generator Inventory (EIA-860M), Retired sheet",
    ])


def dominion():
    """Average hourly demand of PJM's Dominion zone, the same span of each year (1 January to 26 November, UTC hours)."""
    rows = []
    for y in range(2019, 2027):
        d, _ = read(f"eia930_subba_demand_hourly_{y}", ["entity", "ts_utc", "value"])
        x = d[d.entity == "eia930_subba:PJM:DOM"].copy()
        x["ts"] = pd.to_datetime(x.ts_utc).dt.tz_localize(None)
        x = x[(x.ts >= f"{y}-01-01") & (x.ts < f"{y}-11-27")].drop_duplicates("ts")
        expect = int((pd.Timestamp(f"{y}-11-27") - pd.Timestamp(f"{y}-01-01")) / pd.Timedelta(hours=1))
        # EIA-930 carries a few impossible hourly values (2021 holds one of 1.5 billion MW): an hour at or below zero, or
        # above twice the year's median, is left out and counted
        med = x.value.median()
        bad = x[(x.value <= 0) | (x.value > 2 * med)]
        x = x.drop(bad.index)
        rows.append({"year": y, "mean_mw": round(x.value.mean(), 1), "hours": len(x), "hours_expected": expect,
                     "hours_dropped": len(bad), "dropped_values": " ".join(str(v) for v in bad.value.tolist()),
                     "max_mw": x.value.max(), "max_hour_utc": x.loc[x.value.idxmax(), "ts"].isoformat()})
    df = pd.DataFrame(rows)
    df["pct_vs_2019"] = (100 * (df.mean_mw / df.mean_mw.iloc[0] - 1)).round(1)
    write("dominion", df, [
        "PJM's Dominion zone (DOM): average hourly demand (MW), 1 January to 26 November of each year (UTC hours)",
        "ERW tables: eia930_subba_demand_hourly_<year> (entity eia930_subba:PJM:DOM)",
        "Original source: U.S. Energy Information Administration, Hourly Electric Grid Monitor (form EIA-930), demand by subregion",
    ])


def gasoline():
    d, _ = read("eia_retail_fuel_prices", ["entity", "ts_utc", "value", "unit"])
    g = d[d.entity == "eia:EMM_EPMR_PTE_NUS_DPG"].copy()
    g["week"] = pd.to_datetime(g.ts_utc).dt.tz_localize(None)
    g = g.sort_values("week")[["week", "value"]].rename(columns={"value": "usd_gal"})
    g = g[g.week >= "2025-12-01"]
    write("gasoline", g, [
        "U.S. regular gasoline, retail price, weekly (USD per gallon, all formulations), from December 2025",
        "ERW table: eia_retail_fuel_prices (entity eia:EMM_EPMR_PTE_NUS_DPG)",
        "Original source: U.S. Energy Information Administration, Gasoline and Diesel Fuel Update",
    ])


def batteries():
    """ERCOT battery net generation (EIA-930, fuel BAT): the average November 2026 day by hour (Central standard time,
    UTC - 6), and the highest hour of 6 to 30 November in 2024, 2025 and 2026 (the table's 2024 begins on 6 November)."""
    d, _ = read("eia930_all_storage", ["entity", "ts_utc", "value"])
    x = d[d.entity == "eia930:ERCO"].copy()
    x["ts"] = pd.to_datetime(x.ts_utc).dt.tz_localize(None)
    x = x.drop_duplicates("ts")
    x["ct"] = x.ts - pd.Timedelta(hours=6)
    n = x[(x.ct >= "2026-11-01") & (x.ct < "2026-12-01")]
    if len(n) != 720:
        raise SystemExit(f"batteries: November 2026 has {len(n)} hours, not 720")
    prof = n.groupby(n.ct.dt.hour).value.agg(["mean", "size"]).reset_index()
    prof.columns = ["hour_cst", "mean_mw", "days"]
    prof["mean_mw"] = prof.mean_mw.round(1)
    write("battery_profile", prof, [
        "ERCOT battery storage, net generation (MW; positive discharging, negative charging), average by hour of day, November 2026",
        "Hour of day in Central standard time (UTC - 6), the hour of the table's ts_utc",
        "ERW table: eia930_all_storage (entity eia930:ERCO, net_generation_battery_mw)",
        "Original source: U.S. Energy Information Administration, Hourly Electric Grid Monitor (form EIA-930), net generation by energy source (BAT)",
    ])
    rows = []
    for y in (2024, 2025, 2026):
        m = x[(x.ct >= f"{y}-11-06") & (x.ct < f"{y}-12-01")]
        i = m.value.idxmax()
        rows.append({"year": y, "max_mw": m.value.max(), "at_cst": m.loc[i, "ct"].isoformat(), "hours": len(m), "negative_hours": int((m.value < 0).sum())})
    write("battery_max", pd.DataFrame(rows), [
        "ERCOT battery storage, the highest hourly net generation (MW) of 6 to 30 November (Central standard time) in each year",
        "EIA-930 shows ERCOT's batteries charging (negative) only from December 2025; before, the hours are discharge only",
        "ERW table: eia930_all_storage (entity eia930:ERCO, net_generation_battery_mw)",
        "Original source: U.S. Energy Information Administration, Hourly Electric Grid Monitor (form EIA-930)",
    ])


def campbell():
    """J H Campbell (EIA plant 1710, Michigan): monthly net generation of 2025, every prime mover and fuel summed, and the
    annual net generation of 2019 to 2024 (EIA-923's plant total, ALL:ALL)."""
    m, _ = read("eia923_plant_fuel_monthly", ["entity", "variable", "ts_utc", "value"])
    m = m[m.entity.str.startswith("eia923m:1710:") & (m.variable == "net_generation")].copy()
    m["month"] = pd.to_datetime(m.ts_utc).dt.tz_localize(None).dt.strftime("%Y-%m")
    if m.duplicated(["entity", "month"]).any():
        raise SystemExit("campbell: a plant row twice in a month")
    g = m.groupby("month").value.agg(["sum", "size"]).reset_index()
    g.columns = ["month", "net_mwh", "rows"]
    if len(g) != 12:
        raise SystemExit(f"campbell: {len(g)} months, not 12")
    g["net_mwh"] = g.net_mwh.round(3)
    write("campbell_monthly", g, [
        "J H Campbell (EIA plant 1710, Consumers Energy, Michigan): net generation (MWh) by month of 2025, all prime movers and fuels",
        "ERW table: eia923_plant_fuel_monthly (entities eia923m:1710:*, variable net_generation; EIA-923 2025 final workbooks)",
        "Original source: U.S. Energy Information Administration, Form EIA-923, Power Plant Operations Report",
    ])
    a, _ = read("eia923_plant_fuel_annual", ["entity", "variable", "ts_utc", "value"])
    a = a[(a.entity == "eia923:1710:ALL:ALL") & (a.variable == "net_generation")].copy()
    a["year"] = pd.to_datetime(a.ts_utc).dt.tz_localize(None).dt.year
    a = a[a.year >= 2019][["year", "value"]].rename(columns={"value": "net_mwh"}).sort_values("year")
    write("campbell_annual", a, [
        "J H Campbell (EIA plant 1710): annual net generation (MWh), EIA-923 plant total (ALL:ALL), 2019 to 2024",
        "ERW table: eia923_plant_fuel_annual (entity eia923:1710:ALL:ALL)",
        "Original source: U.S. Energy Information Administration, Form EIA-923",
    ])


def pump():
    """Regular gasoline and diesel, US average retail, on three Mondays: a year before the latest, 21 September 2026
    (gasoline's last rise before the run of declines) and the latest week."""
    d, _ = read("eia_retail_fuel_prices", ["entity", "ts_utc", "value", "unit"])
    names = {"eia:EMM_EPMR_PTE_NUS_DPG": "regular_gasoline", "eia:EMD_EPD2D_PTE_NUS_DPG": "diesel"}
    d = d[d.entity.isin(list(names))].copy()
    d["week"] = pd.to_datetime(d.ts_utc).dt.tz_localize(None).dt.strftime("%Y-%m-%d")
    days = ["2025-12-08", "2026-09-21", "2026-12-07"]
    x = d[d.week.isin(days)].drop_duplicates(["entity", "week"])
    if len(x) != 6:
        raise SystemExit(f"pump: expected 6 rows, found {len(x)}")
    x = x.assign(fuel=x.entity.map(names)).pivot(index="fuel", columns="week", values="value").reset_index()
    write("pump", x, [
        "U.S. average retail price (USD per gallon) of regular gasoline and of on-highway diesel, on three EIA weekly dates",
        "ERW table: eia_retail_fuel_prices (entities eia:EMM_EPMR_PTE_NUS_DPG, eia:EMD_EPD2D_PTE_NUS_DPG)",
        "Original source: U.S. Energy Information Administration, Gasoline and Diesel Fuel Update",
    ])


if __name__ == "__main__":
    if "--out" in sys.argv:
        OUT = sys.argv[sys.argv.index("--out") + 1]
    globals()[sys.argv[1]]()
