"""Chain 1003, first helper, page /grid?grid=ercot (Mix, Clean, Gravity): the recount, own code, nothing imported from the site or the builders.
Run from the worktree's root: python docs/state/c1003/code/grid_ercot.py tables | records | clean
  tables   every figure of the Mix tab and the twelve months of the Gravity tab, from the ERW's tables
  records  the Mix tab's records and what five misfiled days do to them, from EIA's own ERCO workbook
  clean    the Clean tab's 2024 block and the year table, from the same workbook
The workbook (EIA, gridmonitor/knownissues/xls/ERCO.xlsx) is read from the copy the emissions connector saved; its needed columns are
kept once in runs/c1003/tmp/grid_ercot/wb.pq. No figure of a held grid is in this file."""
import csv, glob, json, os, sys
import polars as pl
sys.stdout.reconfigure(encoding="utf-8")
O = "C:/Users/Shared/Documents/erw/warehouse/output/"
TMP = "runs/c1003/tmp/grid_ercot/"
E = "eia930:ERCO"
bad = 0


def scan(t): return pl.scan_csv(O + t + ".csv", comment_prefix="#", infer_schema_length=0)


def say(what, mine, page, tol=0.0051):
    global bad
    ok = abs(mine - page) <= tol
    bad += not ok
    print("ok  " if ok else "DIFF", what, "mine", round(mine, 4), "page", page)


def series(t, ent, *vs):
    q = scan(t).filter(pl.col("entity") == ent)
    if vs: q = q.filter(pl.col("variable").is_in(vs))
    return q.select("variable", "ts_utc", "value").collect().with_columns(pl.col("value").cast(pl.Float64), pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ").alias("t")).with_columns(
        pl.col("t").dt.replace_time_zone("UTC").dt.convert_time_zone("America/Chicago").alias("lt"))


def tables():
    g = series("eia930_all_generation", E).with_columns(pl.col("variable").str.replace("net_generation_", "").str.replace("_mw", "").alias("f"))
    assert g.select("f", "t").is_duplicated().sum() == 0
    day = g.filter(pl.col("t").dt.date() == pl.date(2026, 12, 24)); m30 = g.filter((pl.col("t") >= pl.datetime(2026, 11, 25)) & (pl.col("t") < pl.datetime(2026, 12, 25)))
    tot = "net_generation_mw"
    say("day MWh", day.filter(pl.col("variable") == tot)["value"].sum(), 1400031); say("30 days MWh", m30.filter(pl.col("variable") == tot)["value"].sum(), 37723694)
    for f, p, sh in (("natural_gas", 14587213, 46.7), ("wind", 10268284, 16.5), ("solar", 5137387, 15.3), ("coal", 4223436, 12.8), ("nuclear", 3675184, 8.8), ("hydro", 19319, .1), ("other", 1980, 0), ("battery", -188953, -.2)):
        say("30d " + f, m30.filter(pl.col("f") == f)["value"].sum(), p); say("day share " + f, 100 * day.filter(pl.col("f") == f)["value"].sum() / 1400031, sh, .051)
    parts = g.filter((pl.col("variable") != tot)).group_by("t").agg(pl.col("value").sum().alias("s")).join(g.filter(pl.col("variable") == tot).select("t", "value"), on="t")
    print("    fuels less EIA's total, MW, largest gap in the 30 days:", parts.filter(pl.col("t") >= pl.datetime(2026, 11, 25)).select((pl.col("s") - pl.col("value")).abs().max()).item())
    d = series("eia930_all_demand", E); dm = d.filter(pl.col("variable") == "demand_mw"); fc = d.filter(pl.col("variable") == "demand_forecast_mw").select("t", pl.col("value").alias("f"))
    u = dm.filter(pl.col("t").dt.date() == pl.date(2026, 12, 24)).join(fc, on="t"); pk = u.sort("value", descending=True).row(0, named=True)
    say("peak of the UTC day", pk["value"], 63819); say("forecast then", pk["f"], 62351); print("    peak at", pk["t"], pk["lt"])
    say("error at the peak, pct of demand", 100 * (pk["value"] - pk["f"]) / pk["value"], 2.3, .051); say("mean absolute error", u.select((100 * (pl.col("value") - pl.col("f")).abs() / pl.col("value")).mean()).item(), 2.3, .051); print("    hours", u.height)
    lo = dm.filter(pl.col("lt").dt.date() == pl.date(2026, 12, 24)); say("highest hour of the Central day so far", lo["value"].max(), 63819)
    for t, p in (((2026, 12, 18, 19), 51688), ((2026, 12, 24, 23), 56425), ((2026, 12, 17, 23), 52949)): say("demand " + str(t), dm.filter(pl.col("t") == pl.datetime(*t))["value"].item(), p)
    wx = series("weather_obs_hourly", "nws:KDFW", "temperature_f")
    for dd, p in ((19, -18.5), (20, -13.0), (21, -4.2), (22, 1.4), (23, -13.1), (24, -28.1)):
        z = wx.filter(pl.col("t").dt.date() == pl.date(2026, 12, dd)); say(f"degree days 12-{dd} ({z.height} hours)", z["value"].mean() - 65, p, .051)
    # batteries: local days from the hourly battery series
    b = series("eia930_all_storage", E).with_columns(pl.col("lt").dt.date().alias("d"), pl.col("lt").dt.hour().alias("h"))
    c = b.group_by("d").agg(pl.len().alias("n"), pl.col("value").clip(lower_bound=0).sum().alias("out"), (-pl.col("value").clip(upper_bound=0)).sum().alias("in"), pl.col("h").sort_by("value").last().alias("pk")).sort("d")
    print("    newest whole local days:", c.filter(pl.col("n") == 24).tail(4).rows())
    r = c.filter(pl.col("d") == pl.date(2026, 12, 21)).row(0); say("discharged 12-21", r[2], 10699); say("charged 12-21", r[3], 28173); say("hour of most discharge", r[4], 17)
    cy = series("storage_daily_cycle", E, "mwh_discharged").with_columns(pl.col("t").dt.date().alias("d")).join(c, on="d"); print("    daily cycle, all rows:", cy.height, "differ", cy.filter((pl.col("value") - pl.col("out")).abs() > .5).height)
    s = scan("storage_capacity").filter(pl.col("balancing_authority") == "ERCO").select("status", "capacity_mw", "energy_capacity_mwh").collect()
    for st, p in (("operating", 19655.3), ("under_construction", 7717.5), ("planned", 15456.1)): say("battery MW " + st, s.filter(pl.col("status") == st)["capacity_mw"].cast(pl.Float64).sum(), p, .06)
    say("battery MWh operating", s.filter(pl.col("status") == "operating")["energy_capacity_mwh"].cast(pl.Float64).sum(), 33252.6, .06)
    # the queue, by ERCOT's own fuel text
    q = scan("ercot_interconnection_queue").select("fuel_technology", "status", "capacity_mw").collect().with_columns(pl.col("capacity_mw").cast(pl.Float64), pl.col("fuel_technology").str.split(" - ").list.first().alias("fuel"))
    print(q.group_by("fuel", "status").agg(pl.len(), pl.col("capacity_mw").sum().round(1)).sort("status", "capacity_mw", descending=True).rows())
    say("hybrid (page) against nuclear (ERCOT's text)", q.filter((pl.col("fuel") == "Hybrid") & (pl.col("status") == "active")).height, 2); say("hydro MW: 'Water' alone", q.filter((pl.col("fuel") == "Water") & (pl.col("status") == "active"))["capacity_mw"].sum(), 1311.6, .06)
    # prices, from the hourly hub prices
    h = scan("ercot_all_hub_prices_history").filter((pl.col("entity") == "ercot:HB_HUBAVG") & (pl.col("ts_utc") >= "2026-11-25")).select("variable", "ts_utc", "value").collect().with_columns(pl.col("value").cast(pl.Float64), pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ").dt.replace_time_zone("UTC").dt.convert_time_zone("America/Chicago").alias("lt")).with_columns(pl.col("lt").dt.date().alias("d"), pl.col("lt").dt.hour().alias("h"))
    da = h.filter(pl.col("variable") == "spp_dam"); rt = h.filter(pl.col("variable") != "spp_dam"); print("    price rows", da.height, rt.height, da["d"].max(), rt["d"].max(), rt["variable"].unique().to_list())
    a = da.group_by("d").agg(pl.len(), pl.col("value").mean()).sort("d"); print("    day-ahead days", a.tail(3).rows())
    for dd, p in (((2026, 12, 25), 9.3729), ((2026, 12, 24), 27.88), ((2026, 11, 26), 34.21)):
        z = a.filter(pl.col("d") == pl.date(*dd))
        if z.height: say("day-ahead mean " + str(dd), z["value"].item(), p)
    if a.height >= 30: say("30-day mean of the days", a.filter(pl.col("d") >= pl.date(2026, 11, 26))["value"].mean(), 22.1642)
    z = rt.filter(pl.col("d") == pl.date(2026, 12, 24)); print("    real-time rows of 12-24:", z.height); z.height and say("real-time mean 12-24", z["value"].mean(), 23.4165)
    z = da.filter(pl.col("d") == pl.date(2026, 12, 24)); on = z.filter((pl.col("h") >= 6) & (pl.col("h") < 22)); off = z.filter((pl.col("h") < 6) | (pl.col("h") >= 22))
    if z.height: say("day-ahead peak", on["value"].mean(), 22.4413); say("day-ahead off-peak", off["value"].mean(), 38.7638)
    # the twelve months of the exchange, from the daily pairs and the daily demand (Eastern days)
    b = scan("ba_supply_monthly").filter(pl.col("entity").str.starts_with(E)).select("entity", "variable", "ts_utc", "value").collect().with_columns(pl.col("value").cast(pl.Float64), pl.col("ts_utc").str.slice(0, 7).alias("m"))
    print("    ba_supply_monthly newest month", b["m"].max()); w = b.filter((pl.col("m") >= "2025-10") & (pl.col("m") <= "2026-09"))
    v = lambda e, k: w.filter((pl.col("entity") == e) & (pl.col("variable") == k))["value"].sum()
    print("    demand of held days", v(E, "demand_mwh"), "days held", v(E, "days_held"), "left out", v(E, "days_left_out"))
    x = scan("eia930_daily_interchange").filter(pl.col("entity").is_in([E + "-SWPP", E + "-CEN"]) & (pl.col("ts_utc") >= "2025-10-01")).select("entity", "ts_utc", "value").collect().with_columns(pl.col("value").cast(pl.Float64), pl.col("ts_utc").str.slice(0, 10).alias("d"))
    p = x.pivot(on="entity", index="d", values="value").sort("d"); dd = scan("eia930_daily_demand").filter((pl.col("entity") == E) & (pl.col("ts_utc") >= "2025-10-01")).select("ts_utc", "value", "variable").collect().filter(pl.col("variable") == "demand_mwh").with_columns(pl.col("value").cast(pl.Float64).alias("dem"), pl.col("ts_utc").str.slice(0, 10).alias("d")).select("d", "dem")
    p = p.join(dd, on="d", how="full", coalesce=True).sort("d")
    for a0, a1 in (("2025-10-01", "2026-09-30"), ("2025-12-01", "2026-11-30")):
        k = p.filter((pl.col("d") >= a0) & (pl.col("d") <= a1)); s1, s2, de = -k[E + "-SWPP"].sum(), -k[E + "-CEN"].sum(), k["dem"].sum()
        full = k.drop_nulls(); print(f"    {a0} to {a1}: days {k.height}, both ties {full.height}; every day: SPP {s1:,.0f} Mexico {s2:,.0f} net {s1 + s2:,.0f} demand {de:,.0f} share {100 * (s1 + s2) / de:.3f}; days with both ties: net {-(full[E + '-SWPP'].sum() + full[E + '-CEN'].sum()):,.0f} share {-100 * (full[E + '-SWPP'].sum() + full[E + '-CEN'].sum()) / full['dem'].sum():.3f}")
    # US by month
    m = series("state_generation_mix_monthly", "eia:US").with_columns(pl.col("ts_utc").str.slice(0, 7).alias("m"))
    for a0, a1, gas in (("2001-01", "2001-12", 17.1), ("2010-01", "2010-12", 23.9), ("2020-01", "2020-12", 40.6), ("2025-01", "2025-12", 40.9), ("2025-11", "2026-10", 41.0)):
        z = m.filter((pl.col("m") >= a0) & (pl.col("m") <= a1)); say("US gas share " + a1, 100 * z.filter(pl.col("variable").str.contains("natural_gas"))["value"].sum() / z["value"].sum(), gas, .051)
    al = series("eia_state_generation_monthly", "eia:generation:US:ALL").filter(pl.col("ts_utc").str.starts_with("2026-10"))["value"].item(); print("    US October 2026, groups less EIA's all-fuel total, MWh:", round(m.filter(pl.col("m") == "2026-10")["value"].sum() - al))


S = ["COL", "NG", "NUC", "WAT", "SUN", "WND", "BAT", "UES", "OTH"]
A = lambda k: f"Adjusted {k} Gen"
FIVE = ["2019-12-18", "2020-01-08", "2020-01-15", "2020-01-22", "2020-03-18"]   # natural gas filed under "other"


def workbook():
    if not os.path.exists(TMP + "wb.pq"):
        import openpyxl
        f = sorted(glob.glob("C:/Users/Shared/Documents/erw/warehouse/raw/eia930_emissions/*/*_ERCO.xlsx"))[-1]
        it = openpyxl.load_workbook(f, read_only=True)["Published Hourly Data"].iter_rows(values_only=True); h = [str(x) for x in next(it)]
        want = ["UTC time", "Adjusted demand", "Adjusted net generation", "Adjusted total interchange"] + [A(s) for s in S] + ["CO2 Emissions Generated", "Positive Generation"]
        ix = [h.index(c) for c in want]; os.makedirs(TMP, exist_ok=True)
        with open(TMP + "wb.csv", "w", newline="") as o:
            w = csv.writer(o); w.writerow(want); w.writerows([[r[i] if i < len(r) else None for i in ix] for r in it if r[1] is not None])
        d = pl.read_csv(TMP + "wb.csv", infer_schema_length=0).with_columns([pl.col(c).cast(pl.Float64) for c in want[1:]])
        d = d.with_columns((pl.col("UTC time").str.to_datetime("%Y-%m-%d %H:%M:%S") - pl.duration(hours=1)).alias("t")).with_columns(pl.col("t").dt.replace_time_zone("UTC").dt.convert_time_zone("America/Chicago").alias("lt"))
        d.with_columns(pl.col("lt").dt.strftime("%Y-%m-%d").alias("d"), pl.col("lt").dt.strftime("%Y-%m").alias("m"), pl.col("lt").dt.hour().alias("h")).write_parquet(TMP + "wb.pq")
    w = pl.read_parquet(TMP + "wb.pq").filter(pl.col("d") >= "2019-01-01")
    w = w.with_columns(pl.sum_horizontal([pl.col(A(s)).fill_null(0) for s in S]).alias("net"), (pl.col(A("BAT")).fill_null(0) + pl.col(A("UES")).fill_null(0)).alias("sto"), pl.col("d").str.slice(0, 4).alias("y"))
    w = w.with_columns(pl.sum_horizontal([pl.col(A(s)).fill_null(0).clip(lower_bound=0) for s in S if s not in ("BAT", "UES")] + [pl.col("sto").clip(lower_bound=0)]).alias("pos"))
    return w.filter((pl.col("Adjusted net generation") > 0) & ((pl.col("net") / pl.col("Adjusted net generation") - 1).abs() <= .05) & pl.all_horizontal([pl.col(A(s)).is_not_null() for s in ("COL", "NG", "NUC", "SUN", "WND")]))


def records():
    global bad
    h = workbook().with_columns((100 * pl.col(A("NG")) / pl.col("pos")).alias("gas"), (100 * pl.col(A("SUN")) / pl.col("pos")).alias("sun"), (100 * pl.col(A("WND")) / pl.col("pos")).alias("wnd"), (100 * (pl.col(A("SUN")) + pl.col(A("WND"))) / pl.col("pos")).alias("ws"), (1000 * pl.col("CO2 Emissions Generated") / pl.col("Adjusted net generation")).alias("ci"))
    P = {(y, r["key"]): (r["value"], r["at"]) for y, l in json.load(open("site/data/mixplus/ercot.json"))["records"].items() for r in l}
    P |= {(r["period"], r["variable"].replace("year_", "")): (r["value"], r["ts_utc"]) for r in json.load(open("site/data/mix/ercot.json"))["records"]}
    def rec(q):
        o = {}
        for k, c, top in (("gas_share_min", "gas", False), ("wind_hour_max", A("WND"), True), ("solar_hour_max", A("SUN"), True), ("demand_hour_max", "Adjusted demand", True), ("solar_share_max_pct", "sun", True), ("wind_share_max_pct", "wnd", True), ("wind_solar_share_max_pct", "ws", True), ("cleanest_hour_kgco2_per_mwh", "ci", False), ("dirtiest_hour_kgco2_per_mwh", "ci", True)):
            z = q.filter(pl.col(c).is_not_null()).sort(c, descending=top); o[k] = (round(z[c][0], 2), z["t"][0].strftime("%Y-%m-%dT%H:%M:%SZ"))
        dd = q.group_by("d").agg(pl.len().alias("n"), pl.col(A("WND")).sum().alias("w"), pl.col(A("SUN")).sum().alias("s")).filter(pl.col("n") >= 23)
        for k, c in (("wind_day_max", "w"), ("solar_day_max", "s")): z = dd.sort(c, descending=True); o[k] = (z[c][0], z["d"][0])
        return o
    n = 0
    for y in ["all"] + [str(i) for i in range(2019, 2027)]:
        q = h if y == "all" else h.filter(pl.col("y") == y); one, two = rec(q), rec(q.filter(~pl.col("d").is_in(FIVE)))
        for k, v in one.items():
            n += 1; p = P[(y, k)]
            if abs(p[0] - v[0]) > .06 or p[1] != v[1]: bad += 1; print("DIFF", y, k, "page", p, "mine", v)
            if two[k] != v: print("FALSE RECORD", y, k, "page", p, "without the five days", two[k])
    print(n, "records compared")
    for d in FIVE: z = h.filter(pl.col("d") == d); print(d, "gas MWh", z[A("NG")].sum(), "other MWh", z[A("OTH")].sum(), "kg/MWh", round(1000 * z["CO2 Emissions Generated"].sum() / z["Adjusted net generation"].sum(), 1))


def clean():
    f = json.load(open("site/data/clean/ercot.json"))["years"]; C = ["NUC", "WND", "SUN", "WAT"]
    y = workbook().with_columns(pl.sum_horizontal([pl.col(A(s)).clip(lower_bound=0) for s in C]).alias("cf"), pl.sum_horizontal([pl.col(A(s)).clip(lower_bound=0) for s in C + ["NG", "COL", "OTH"]]).alias("g")).with_columns((pl.col("cf") / pl.col("g")).alias("sh"))
    for yr in f:
        q = y.filter((pl.col("y") == yr) & (pl.col("m") != "2025-12") & (pl.col("m") <= "2026-09"))
        say(yr + " carbon-free", 100 * q["cf"].sum() / q["g"].sum(), f[yr]["carbon_free_share_pct"], .051); say(yr + " flat", 100 * q["sh"].mean(), f[yr]["carbon_free_share_flat_pct"], .051)
        for l in (50, 75, 90): say(f"{yr} hours at {l}", 100 * (q["sh"] >= l / 100).mean(), f[yr][f"hours_cf_ge{l}_pct"], .051)
        for nm, c in (("mix", q["cf"]), ("solar", q[A("SUN")].clip(lower_bound=0)), ("wind", q[A("WND")].clip(lower_bound=0))):
            for p in (50, 100, 150): z = c / c.mean() * p / 100; say(f"{yr} {nm} {p} energy", 100 * z.clip(upper_bound=1).mean(), f[yr][f"match_{nm}_{p}_energy_pct"], .06); say(f"{yr} {nm} {p} hours", 100 * (z >= 1).mean(), f[yr][f"match_{nm}_{p}_hours_pct"], .06)
    for a, b in (("2025-01", "2025-09"), ("2026-01", "2026-09"), ("2025-01", "2025-11"), ("2026-01", "2026-11")): q = y.filter((pl.col("m") >= a) & (pl.col("m") <= b)); print(a, b, "carbon-free", round(100 * q["cf"].sum() / q["g"].sum(), 1), "kg/MWh of a flat load", round(1000 * (q["CO2 Emissions Generated"] / q["Adjusted net generation"]).mean(), 1))


if __name__ == "__main__":
    {"tables": tables, "records": records, "clean": clean}[sys.argv[1] if len(sys.argv) > 1 else "tables"](); print("differences:", bad)
