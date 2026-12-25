#!/usr/bin/env python3
"""Chain 1003, the page /curtailment: its figures worked out again from the warehouse tables, by this file's own sums.
Nothing here is imported or copied from the site or from the builders. Read only.

    python curtailment.py months     the monthly table and the page's 13-month tables, from the daily tables; days missing
    python curtailment.py shares     every month's share, CAISO and SPP, from the daily curtailment and the output tables
    python curtailment.py caiso      California by the hour, by reason, by category, against the batteries (five-minute record)
    python curtailment.py ercot      Texas: below the limit by day, hour, month, over the window, by region; the daily table
    python curtailment.py free       hours under USD 5 and below zero, mean prices, gaps (public grids of the page)
    python curtailment.py worth      the curtailed energy at the hubs' prices, the flat load, the battery and the fleet
    python curtailment.py own FILE   CAISO's own monthly percent curtailed, from a saved Daily Renewable Report page, beside the page's share
    python curtailment.py extra      every month's worth, the heat maps' cells, Texas's limit slid against its output, day-ahead counts
    python curtailment.py spphour    SPP's internal hourly table against its daily table

The page's figures are read from its own files (site/data/curtailment*) only to be set beside this file's own.
"""
import json, os, sys
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("POLARS_MAX_THREADS", "4")
import polars as pl

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
T = os.path.join(ROOT, "..", "erw", "warehouse", "output")
D = os.path.join(ROOT, "site", "data")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def scan(name, entity=None, variables=None, market=None, since=None, until=None, cols=("entity", "variable", "ts_utc", "value"), sub=""):
    q = pl.scan_csv(os.path.join(T, sub, name + ".csv"), comment_prefix="#", infer_schema_length=0)
    if entity is not None:
        q = q.filter(pl.col("entity").is_in([entity] if isinstance(entity, str) else list(entity)))
    if variables is not None:
        q = q.filter(pl.col("variable").is_in(list(variables)))
    if market is not None:
        q = q.filter(pl.col("market").is_in([market] if isinstance(market, str) else list(market)))
    if since:
        q = q.filter(pl.col("ts_utc") >= since)
    if until:
        q = q.filter(pl.col("ts_utc") < until)
    d = q.select(cols).collect()
    return d.with_columns(pl.col("value").cast(pl.Float64), pl.col("ts_utc").str.strptime(pl.Datetime("us", "UTC"), "%Y-%m-%dT%H:%M:%SZ").alias("t"))


def dups(d, keys):
    n = d.height - d.select(keys).unique().height
    return f"{n} doubled keys" if n else "no doubled key"


def local(d, tz, name="l"):
    return d.with_columns(pl.col("t").dt.convert_time_zone(tz).alias(name))


def near(a, b, tol):
    return a is not None and b is not None and abs(a - b) <= tol


def cmp(label, mine, page, tol):
    ok = near(mine, page, tol)
    print(f"  {'agree ' if ok else 'DIFFER'} {label}: mine {mine:,.4f}  page {page if page is None else format(page, ',.4f')}")
    return ok


def months():
    import calendar
    for tab, ent, vs in [("caiso_curtailment_daily", "caiso:ISO", None), ("spp_curtailment_daily", None, None), ("ercot_wind_solar_hsl_daily", None, None)]:
        d = scan(tab, ent, vs)
        print("==", tab, d.height, "rows;", dups(d, ["entity", "variable", "ts_utc"]))
        g = d.group_by("entity", "variable").agg(pl.len().alias("n"), pl.col("t").min().alias("a"), pl.col("t").max().alias("b"), pl.col("value").min().alias("lo"), pl.col("value").max().alias("hi"), (pl.col("value") == 0).sum().alias("zeros")).sort("entity", "variable")
        for r in g.iter_rows(named=True):
            span = (r["b"] - r["a"]).days + 1
            print(f"  {r['entity']} {r['variable']}: {r['n']} days of {span} from {r['a']:%Y-%m-%d} to {r['b']:%Y-%m-%d}; lowest {r['lo']}, highest {r['hi']}, zeros {r['zeros']}")
        m = d.with_columns(pl.col("t").dt.strftime("%Y-%m").alias("m")).group_by("entity", "variable", "m").agg(pl.col("value").sum().alias("s"), pl.len().alias("n"))
        mt = scan("iso_curtailment_monthly").with_columns(pl.col("t").dt.strftime("%Y-%m").alias("m"))
        j = m.join(mt.select("entity", "variable", "m", pl.col("value").alias("tab")), on=["entity", "variable", "m"], how="left")
        full = j.filter(pl.struct("m", "n").map_elements(lambda x: x["n"] == calendar.monthrange(int(x["m"][:4]), int(x["m"][5:]))[1], return_dtype=pl.Boolean))
        bad = full.filter(pl.col("tab").is_null() | ((pl.col("s") - pl.col("tab")).abs() > 0.01))
        print(f"  months whole: {full.height}; the monthly table differs or lacks: {bad.height}")
        print(bad.sort("m").head(12))
        part = j.filter(pl.col("tab").is_not_null()).join(full.select("entity", "variable", "m"), on=["entity", "variable", "m"], how="anti")
        print("  months in the monthly table though a day is missing:", part.height)
    # SPP: the total is redispatch and manual, never the economic part again
    d = scan("spp_curtailment_daily").pivot(on="variable", index=["entity", "t"], values="value")
    for f in ("wind", "solar"):
        x = d.filter((pl.col(f"curtailed_{f}_mwh") - pl.col(f"curtailed_{f}_redispatch_mwh") - pl.col(f"curtailed_{f}_manual_mwh")).abs() > 0.002)
        y = d.filter(pl.col(f"curtailed_{f}_economic_mwh") > pl.col(f"curtailed_{f}_redispatch_mwh") + 0.002)
        print(f"  SPP {f}: days whose total is not redispatch and manual: {x.height}; days whose economic part passes redispatch: {y.height}")
    # the days of the "last 90 days" charts
    for tab, ent, vs in [("caiso_curtailment_daily", "caiso:ISO", ["curtailed_solar_mwh", "curtailed_wind_mwh"]), ("spp_curtailment_daily", "spp:SPP", ["curtailed_solar_mwh", "curtailed_wind_mwh"]),
                         ("ercot_wind_solar_hsl_daily", "ercot:system", ["solar_below_hsl_mwh", "wind_below_hsl_mwh", "solar_hsl_mwh", "wind_hsl_mwh"])]:
        d = scan(tab, ent, vs)
        days = sorted(d["t"].unique())[-90:]
        x = d.filter(pl.col("t") >= days[0])
        held = {t.date() for t in days}
        import datetime as dt
        gaps = [str(days[0].date() + dt.timedelta(i)) for i in range((days[-1] - days[0]).days + 1) if days[0].date() + dt.timedelta(i) not in held]
        print(tab, "last", len(days), "days held", days[0].date(), "to", days[-1].date(), "calendar days", (days[-1] - days[0]).days + 1, "missing", gaps)
        print("   ", {v: (round(x.filter(pl.col("variable") == v)["value"].sum(), 2), x.filter(pl.col("variable") == v).height) for v in vs})


def days_whole(h, tz, need_cols):
    """Local days of an hourly frame (t, cols) with every hour of the day held for every column."""
    import datetime as dt
    from zoneinfo import ZoneInfo
    z = ZoneInfo(tz)
    x = local(h.drop_nulls(need_cols), tz).with_columns(pl.col("l").dt.date().alias("d")).group_by("d").agg(pl.col("t").n_unique().alias("n"), *[pl.col(c).sum() for c in need_cols])
    def due(d):
        a = dt.datetime(d.year, d.month, d.day, tzinfo=z); e = d + dt.timedelta(1); b = dt.datetime(e.year, e.month, e.day, tzinfo=z)
        return int((b.timestamp() - a.timestamp()) // 3600)
    return x.filter(pl.struct("d", "n").map_elements(lambda r: r["n"] == due(r["d"]), return_dtype=pl.Boolean))


def shares():
    f = json.load(open(os.path.join(D, "curtailment", "shares.json"), encoding="utf8"))["grids"]
    # CAISO
    c = scan("caiso_curtailment_daily", "caiso:ISO", ["curtailed_solar_mwh", "curtailed_wind_mwh", "solar_generation_mwh", "wind_generation_mwh"], cols=("entity", "variable", "ts_utc", "value", "source"))
    c0 = c
    cur = c.filter(pl.col("variable").str.starts_with("curtailed")).group_by(pl.col("t").dt.date().alias("d")).agg(pl.col("value").sum().alias("cur"), pl.len().alias("n")).filter(pl.col("n") == 2)
    outs = {}
    for src in c["source"].unique():
        g = c.filter((pl.col("source") == src) & pl.col("variable").str.contains("generation")).group_by(pl.col("t").dt.date().alias("d")).agg(pl.col("value").sum().alias("out"), pl.len().alias("n")).filter(pl.col("n") == 2)
        outs[src] = g.select("d", "out")
    h = pl.concat([scan(t, "caiso:ISO", ["solar_mw", "wind_mw"]) for t in ("caiso_fuel_supply_history", "caiso_fuel_supply")])
    print("Today's Outlook:", dups(h, ["variable", "ts_utc"]))
    hw = h.pivot(on="variable", index="t", values="value", aggregate_function="last")
    w = days_whole(hw, "America/Los_Angeles", ["solar_mw", "wind_mw"])
    outs["outlook"] = w.select("d", (pl.col("solar_mw") + pl.col("wind_mw")).alias("out"))
    agree = diff = 0
    for m, p in sorted(f["caiso"]["months"].items()):
        o = outs["caiso:production_curtailments"] if p["basis"] == "caiso_curtailment_daily" else outs["outlook"]
        j = cur.join(o, on="d").filter(pl.col("d").dt.strftime("%Y-%m") == m)
        s = 100 * j["cur"].sum() / (j["cur"].sum() + j["out"].sum()) if j.height else None
        ok = near(s, p["share_pct"], 0.005) and j.height == p["days_held"] and near(j["cur"].sum(), p["curtailed_mwh"], 1)
        agree += ok; diff += not ok
        if not ok: print("  CAISO", m, "mine", s, j.height, j["cur"].sum(), j["out"].sum(), "page", p)
    print("CAISO shares agree", agree, "differ", diff)
    print("  CAISO 2026, days each source holds, and the share on each:")
    for m in [f"2026-{i:02d}" for i in range(1, 13)]:
        line = [m]
        for k, o in outs.items():
            j = cur.join(o, on="d").filter(pl.col("d").dt.strftime("%Y-%m") == m)
            line.append(f"{k}: {j.height} days {100 * j['cur'].sum() / (j['cur'].sum() + j['out'].sum()):.2f}" if j.height else f"{k}: none")
        a = outs["outlook"].join(outs.get("caiso:daily_renewable_report", outs["outlook"]), on="d").filter(pl.col("d").dt.strftime("%Y-%m") == m)
        if a.height: line.append(f"outlook over report on {a.height} common days {a['out'].sum() / a['out_right'].sum():.3f}")
        print("   ", "; ".join(line))
    y = [p for m, p in f["caiso"]["months"].items() if m.startswith("2026")]
    s1, s2 = sum(p["curtailed_mwh"] for p in y), sum(p["output_mwh"] for p in y)
    print(f"  2026 by the months with a share ({len(y)}): {s1:,.0f} over {s1 + s2:,.0f} = {100 * s1 / (s1 + s2):.3f}")
    # SPP
    c = scan("spp_curtailment_daily", "spp:SPP", ["curtailed_solar_redispatch_mwh", "curtailed_wind_redispatch_mwh", "curtailed_solar_manual_mwh", "curtailed_wind_manual_mwh"])
    cur = c.group_by(pl.col("t").dt.date().alias("d")).agg(pl.col("value").sum().alias("cur"), pl.len().alias("n"))
    print("SPP days without all four parts:", cur.filter(pl.col("n") != 4).height)
    cur = cur.filter(pl.col("n") == 4)
    # EIA's own six-month files (eia930_ba_wind_solar_hourly), not the workbook the builder reads
    g = scan("eia930_ba_wind_solar_hourly", "eia930:SWPP", ["net_generation_wind_mw", "net_generation_solar_mw"])
    print("EIA SWPP:", dups(g, ["variable", "ts_utc"]), g["t"].min(), g["t"].max())
    gw = g.pivot(on="variable", index="t", values="value", aggregate_function="last").filter(pl.col("net_generation_wind_mw") != 0)
    o = days_whole(gw, "America/Chicago", ["net_generation_wind_mw", "net_generation_solar_mw"]).select("d", (pl.col("net_generation_wind_mw") + pl.col("net_generation_solar_mw")).alias("out"))
    agree = diff = 0
    for m, p in sorted(f["spp"]["months"].items()):
        j = cur.join(o, on="d").filter(pl.col("d").dt.strftime("%Y-%m") == m)
        s = 100 * j["cur"].sum() / (j["cur"].sum() + j["out"].sum()) if j.height else None
        ok = near(s, p["share_pct"], 0.005) and j.height == p["days_held"]
        agree += ok; diff += not ok
        if not ok: print("  SPP", m, "mine", None if s is None else round(s, 3), j.height, round(j["cur"].sum()), round(j["out"].sum()), "page", p["share_pct"], p["days_held"], round(p["curtailed_mwh"]), round(p["output_mwh"]), p["basis"])
    print("SPP shares agree", agree, "differ", diff, "basis", f["spp"]["by_basis"])
    west = days_whole(scan("eia930_ba_wind_solar_hourly", "eia930:SWPW", ["net_generation_wind_mw", "net_generation_solar_mw"]).pivot(on="variable", index="t", values="value", aggregate_function="last"), "America/Chicago", ["net_generation_wind_mw", "net_generation_solar_mw"])
    print("SPP's western area in EIA-930 (SWPW), whole days and MWh by month:", west.group_by(pl.col("d").dt.strftime("%Y-%m").alias("m")).agg(pl.len(), pl.col("net_generation_wind_mw").sum(), pl.col("net_generation_solar_mw").sum()).sort("m").rows())
    e = days_whole(scan("eia930_ba_wind_solar_hourly", "eia930:CISO", ["net_generation_wind_mw", "net_generation_solar_mw"], since="2025-06-01").pivot(on="variable", index="t", values="value", aggregate_function="last"), "America/Los_Angeles", ["net_generation_wind_mw", "net_generation_solar_mw"])
    rep = outs["caiso:daily_renewable_report"]
    parts = c0.filter((pl.col("source") == "caiso:daily_renewable_report") & pl.col("variable").str.contains("generation")).with_columns(pl.col("t").dt.date().alias("d")).pivot(on="variable", index="d", values="value")
    j = e.join(w, on="d").join(parts, on="d").with_columns(pl.col("d").dt.strftime("%Y-%m").alias("m")).drop_nulls()
    print("CAISO 2026, the days all three hold, solar then wind, MWh: EIA-930, Today's Outlook, the Daily Renewable Report")
    for r in j.group_by("m").agg(pl.len().alias("n"), *[pl.col(x).sum() for x in ("net_generation_solar_mw", "solar_mw", "solar_generation_mwh", "net_generation_wind_mw", "wind_mw", "wind_generation_mwh")]).sort("m").iter_rows():
        print("   ", r[0], r[1], [round(x) for x in r[2:]], "outlook over EIA", round(r[3] / r[2], 3), round(r[6] / r[5], 3), "report over EIA", round(r[4] / r[2], 3), round(r[7] / r[5], 3))
    for k in ("caiso", "spp"):
        x = sorted(f[k]["months"].items(), key=lambda a: -a[1]["share_pct"])
        print(k, "highest", [(m, p["share_pct"]) for m, p in x[:3]], "months", len(x), "missing", len(f[k]["missing"]))


def caiso():
    p = json.load(open(os.path.join(D, "curtailment_profile.json"), encoding="utf8"))
    d = scan("caiso_curtailment_intervals", "caiso:ISO", cols=("entity", "variable", "ts_utc", "value", "freq"))
    print(dups(d, ["variable", "ts_utc"]))
    day = d.filter(pl.col("variable").str.contains("_day_mwh"))
    days = {t.date() for t in day["t"]}
    x = d.filter(~pl.col("variable").str.contains("_day_mwh")).with_columns(pl.when(pl.col("freq") == "PT5M").then(pl.col("value") / 12).otherwise(pl.col("value")).alias("mwh"))
    x = local(x, "America/Los_Angeles").with_columns(pl.col("l").dt.strftime("%Y-%m").alias("m"), pl.col("l").dt.hour().alias("h"),
        pl.when(pl.col("variable").str.contains("solar")).then(pl.lit("solar")).otherwise(pl.lit("wind")).alias("f"),
        pl.when(pl.col("variable").str.contains("_local")).then(pl.lit("local")).when(pl.col("variable").str.contains("_system")).then(pl.lit("system")).otherwise(pl.lit("unspecified")).alias("r"))
    print("variables", sorted(d["variable"].unique()))
    bad = 0; n = 0
    for m, r in p["months"].items():
        q = x.filter(pl.col("m") == m)
        for f in ("solar", "wind"):
            mine = q.filter(pl.col("f") == f)["mwh"].sum(); n += 1
            if not near(mine, r[f"curtailed_{f}_mwh"], 0.5): bad += 1; print("  DIFFER", m, f, mine, r[f"curtailed_{f}_mwh"])
            for k in ("local", "system", "unspecified"):
                mine = q.filter((pl.col("f") == f) & (pl.col("r") == k))["mwh"].sum(); n += 1
                if not near(mine, r.get(f"curtailed_{f}_{k}_mwh", 0), 0.5): bad += 1; print("  DIFFER", m, f, k, mine, r.get(f"curtailed_{f}_{k}_mwh"))
            byh = dict(q.filter(pl.col("f") == f).group_by("h").agg(pl.col("mwh").sum()).iter_rows())
            for h in range(24):
                n += 1
                if not near(byh.get(h, 0), r.get(f"curtailed_{f}_mwh_h{h:02d}", 0) or 0, 0.5): bad += 1; print("  DIFFER", m, f, "hour", h, byh.get(h), r.get(f"curtailed_{f}_mwh_h{h:02d}"))
    print(f"months of the profile: {n} figures, {bad} differ; days held {len(days)}, last {max(days)}")
    y = x.filter(pl.col("m").is_between(pl.lit("2026-01"), pl.lit("2026-11")))
    print("2026 to November:", y.group_by("f").agg(pl.col("mwh").sum()).rows(), y.group_by("r").agg(pl.col("mwh").sum()).rows(), y.group_by("f", "r").agg(pl.col("mwh").sum()).rows())
    print("  by category:", y.with_columns(pl.col("variable").str.extract("_(econ|ss|oi)_").alias("c")).group_by("f", "c").agg(pl.col("mwh").sum()).rows())
    byh = y.group_by("h").agg(pl.col("mwh").sum(), pl.col("mwh").filter(pl.col("f") == "solar").sum().alias("s"), pl.col("mwh").filter(pl.col("f") == "wind").sum().alias("w")).sort("mwh", descending=True)
    print("  highest hours:", byh.head(4).rows())
    print("  days held in 2026:", len([a for a in days if a.year == 2026 and a.month < 12]))
    # twelve months, by reason
    z = x.filter(pl.col("m").is_between(pl.lit("2025-12"), pl.lit("2026-11")))
    q = z.group_by("m", "r").agg(pl.col("mwh").sum()).sort("m", "r")
    b = json.load(open(os.path.join(D, "curtailment", "below_system.json"), encoding="utf8"))["caiso"]
    bad = [(m, k, v) for m, k, v in q.iter_rows() if not near(v, b["by_month"][m]["none" if k == "unspecified" else k], 0.5)]
    tot = dict(z.group_by("r").agg(pl.col("mwh").sum()).iter_rows())
    print("  below the system, twelve months: differ", bad, "local share", 100 * tot["local"] / sum(tot.values()), "sum", sum(tot.values()))
    nd = len([a for a in days if "2025-12" <= f"{a:%Y-%m}" <= "2026-11"])
    print("  mean a day by hour, local and system:", nd, [(h, round(z.filter((pl.col("h") == h) & (pl.col("r") == "local"))["mwh"].sum() / nd), round(z.filter((pl.col("h") == h) & (pl.col("r") == "system"))["mwh"].sum() / nd)) for h in (0, 8, 12, 14, 15, 17, 23)])
    # against the daily table
    dd = scan("caiso_curtailment_daily", "caiso:ISO", ["curtailed_solar_mwh", "curtailed_wind_mwh"], since="2019-01-01")
    a = dd.group_by(pl.col("t").dt.date().alias("d")).agg(pl.col("value").sum().alias("a"))
    e = x.group_by(pl.col("l").dt.date().alias("d")).agg(pl.col("mwh").sum().alias("b"))
    j = a.join(e, on="d", how="left").with_columns(pl.col("b").fill_null(0)).filter(pl.col("d") <= max(days))
    print("  daily table against the intervals, days off by more than 1 MWh:", j.filter((pl.col("a") - pl.col("b")).abs() > 1).rows()[:10], "of", j.height)
    # batteries, November 2026
    s = local(scan("caiso_battery_storage", "caiso:ISO", ["batteries_mw"], since="2025-08-01"), "America/Los_Angeles").with_columns(pl.col("l").dt.strftime("%Y-%m").alias("m"), pl.col("l").dt.date().alias("d"), pl.col("l").dt.hour().alias("h"), pl.col("t").dt.truncate("1h").alias("u"))
    bd = s.group_by("d").len()
    for m in ("2026-11", "2025-09"):
        q = s.filter(pl.col("m") == m)
        hold = set(q["d"].unique()) & days
        q = q.filter(pl.col("d").is_in(list(hold)))
        charge = -q.filter(pl.col("value") < 0)["value"].sum() / 12
        c = x.with_columns(pl.col("l").dt.date().alias("d"), pl.col("t").dt.truncate("1h").alias("u")).filter(pl.col("d").is_in(list(hold)))
        cu = c.group_by("u").agg(pl.col("mwh").sum())
        net = q.group_by("u").agg(pl.col("value").mean().alias("net"))
        j = cu.join(net, on="u")
        print("  batteries", m, "days", len(hold), "curtailed", c["mwh"].sum(), "charged", charge, "share while charging", 100 * j.filter(pl.col("net") < 0)["mwh"].sum() / j["mwh"].sum())
        print("     page", {k: p["months"][m].get(k) for k in ("curtailed_mwh_battery_days", "battery_charging_mwh", "curtailed_while_charging_share_pct", "battery_days_held")})
    print("  battery days short:", [r for r in bd.iter_rows() if r[1] not in (288, 276, 300)], "missing days:", (max(bd["d"]) - min(bd["d"])).days + 1 - bd.height)


def ercot():
    p = json.load(open(os.path.join(D, "curtailment", "ercot.json"), encoding="utf8"))
    d = scan("ercot_wind_solar_hsl_hourly")
    print(dups(d, ["entity", "variable", "ts_utc"]), d.group_by("entity", "variable").len().sort("entity").rows()[:6])
    s = local(d.filter(pl.col("entity") == "ercot:system").pivot(on="variable", index="t", values="value"), "America/Chicago").with_columns(pl.col("l").dt.date().alias("d"), pl.col("l").dt.hour().alias("h")).sort("t")
    s = s.with_columns(*[(pl.col(f"{f}_hsl_mw") - pl.col(f"{f}_generation_mw")).alias(f) for f in ("wind", "solar")])
    w = s.filter(pl.all_horizontal(pl.col("wind_hsl_mw", "wind_generation_mw", "solar_hsl_mw", "solar_generation_mw").is_not_null()))
    n = w.group_by("d").agg(pl.len().alias("n"), *[pl.col(f).clip(0).sum().alias(f + "_below") for f in ("wind", "solar")], *[(-pl.col(f)).clip(0).sum().alias(f + "_above") for f in ("wind", "solar")], pl.col("wind_hsl_mw").sum(), pl.col("solar_hsl_mw").sum()).sort("d")
    part = n.filter(pl.col("n") != 24); print("days not of 24 hours:", part.select("d", "n").rows())
    z = n.filter(pl.col("n") == 24)
    wb, sb, wl, sl = (z[c].sum() for c in ("wind_below", "solar_below", "wind_hsl_mw", "solar_hsl_mw"))
    print("whole days", z.height, z["d"].min(), z["d"].max(), "wind below", wb, "solar below", sb, "both", wb + sb, "share", 100 * (wb + sb) / (wl + sl), 100 * wb / wl, 100 * sb / sl)
    print("   above the limit: wind", z["wind_above"].sum(), "solar", z["solar_above"].sum(), "net solar", sb - z["solar_above"].sum())
    print("   page window", {k: v for k, v in p["window"].items()})
    z = z.with_columns((100 * (pl.col("wind_below") + pl.col("solar_below")) / (pl.col("wind_hsl_mw") + pl.col("solar_hsl_mw"))).alias("share"))
    print("   highest days", z.sort("share", descending=True).select("d", "share").head(3).rows())
    bad = [str(r["d"]) for r in z.iter_rows(named=True) if not near(r["share"], p["days"][str(r["d"])]["both"]["share_pct"], 0.006)]
    print("   days whose share differs from the page's:", bad)
    for m in ("2026-10", "2026-11"):
        q = s.filter(pl.col("d").dt.strftime("%Y-%m") == m)
        a = {f: (q.filter(pl.col(f).is_not_null())[f].clip(0).sum(), q.filter(pl.col(f).is_not_null())[f"{f}_hsl_mw"].sum(), q.filter(pl.col(f).is_not_null()).height) for f in ("wind", "solar")}
        print("  ", m, a, "both", 100 * (a["wind"][0] + a["solar"][0]) / (a["wind"][1] + a["solar"][1]), "page", p["months"][m].get("both"), p["months"][m].get("hours_held"))
    hod = w.filter(pl.col("d").is_in(z["d"].to_list())).group_by("h").agg(pl.col("wind").clip(0).sum().alias("w"), pl.col("solar").clip(0).sum().alias("s"), (-pl.col("solar")).clip(0).sum().alias("sa")).sort("h")
    print("   by hour, solar below and above:", [(r[0], round(r[2]), round(r[3])) for r in hod.iter_rows() if r[2] + r[3] > 1000])
    g = local(d.filter(pl.col("entity") != "ercot:system"), "America/Chicago").with_columns(pl.col("l").dt.date().alias("d")).filter(pl.col("d").is_in(z["d"].to_list()))
    print("   regions", g.group_by("entity").agg(pl.col("value").sum(), pl.len()).sort("value", descending=True).rows())
    o = local(scan("ercot_wind_solar_output_hourly"), "America/Chicago")
    print("   years, TWh", o.group_by(pl.col("l").dt.year().alias("y"), "variable").agg((pl.col("value").sum() / 1e6).round(3), pl.len()).sort("y").rows())
    # the daily table beside the hourly, day by day
    dd = scan("ercot_wind_solar_hsl_daily", "ercot:system").pivot(on="variable", index="t", values="value").with_columns(pl.col("t").dt.date().alias("d"))
    j = z.join(dd, on="d", how="left")
    print("   whole days of the hourly table that the daily table lacks:", [str(a) for a in j.filter(pl.col("wind_below_hsl_mwh").is_null())["d"]])
    k = j.filter(((pl.col("wind_below") - pl.col("wind_below_hsl_mwh")).abs() > 50) | ((pl.col("solar_below") - pl.col("solar_below_hsl_mwh")).abs() > 50))
    print("   days off by more than 50 MWh:", k.select("d", "wind_below", "wind_below_hsl_mwh", "solar_below", "solar_below_hsl_mwh").rows())
    print("   daily rows with a fuel missing:", dd.filter(pl.any_horizontal(pl.all().is_null())).select("d").rows())


HUBS = {"CAISO": ("Etc/GMT+8", ["caiso:TH_NP15_GEN-APND", "caiso:TH_SP15_GEN-APND", "caiso:TH_ZP26_GEN-APND"]), "SPP": ("Etc/GMT+6", ["spp:SPPNORTH_HUB", "spp:SPPSOUTH_HUB"])}


def quarter_prices(ents, since, until):
    got = []
    for t in ("iso_hub_prices_history", "iso_zone_prices_history"):
        got.append(scan(t, ents, ["lmp_rtm_15m_mean"], since=since, until=until))
    d = pl.concat(got)
    print("   rows held twice across the two tables:", d.height - d.select("entity", "ts_utc").unique().height)
    return d.unique(["entity", "ts_utc"], keep="first")


def ercot_quarters(since, until):
    a = scan("ercot_all_hub_prices_history", None, None, market="ercot_rtm", since=since, until=until, cols=("entity", "variable", "ts_utc", "value", "market"))
    b = scan("ercot_zone_prices_history", None, None, since=since, until=until, cols=("entity", "variable", "ts_utc", "value", "market")).filter(pl.col("market") == "ercot_rtm")
    print("   ERCOT:", dups(a, ["entity", "ts_utc"]), dups(b, ["entity", "ts_utc"]), a["variable"].unique().to_list(), b["variable"].unique().to_list())
    return pl.concat([a, b]).unique(["entity", "ts_utc"], keep="first")


def hourly(d):
    return d.group_by("entity", pl.col("t").dt.truncate("1h").alias("u")).agg(pl.col("value").mean().alias("p"), pl.len().alias("n")).filter(pl.col("n") == 4)


def free():
    f = json.load(open(os.path.join(D, "curtailment", "free_energy.json"), encoding="utf8"))
    for grid, tz in (("CAISO", "Etc/GMT+8"), ("SPP", "Etc/GMT+6"), ("ERCOT", "Etc/GMT+6")):
        a, b = ("2025-12-01T06:00:00Z", "2026-12-01T09:00:00Z")
        h = hourly(ercot_quarters(a, b) if grid == "ERCOT" else quarter_prices(HUBS[grid][1], a, b))
        h = h.with_columns(pl.col("u").dt.convert_time_zone(tz).alias("l")).with_columns(pl.col("l").dt.strftime("%Y-%m").alias("m")).filter(pl.col("m").is_between(pl.lit("2025-12"), pl.lit("2026-11")))
        for win, q in (("year", h), ("month", h.filter(pl.col("m") == "2026-11"))):
            r = q.group_by("entity").agg(pl.len().alias("hours"), (pl.col("p") < 5).sum().alias("u5"), (pl.col("p") < 0).sum().alias("neg"), pl.col("p").mean().round(3).alias("mean")).sort("u5", descending=True)
            print(grid, win); [print("    ", x) for x in r.iter_rows()]
            ne = q["entity"].n_unique()
            com = q.group_by("u").agg(pl.len().alias("k")).filter(pl.col("k") == ne)["u"]
            e = q.filter(pl.col("u").is_in(com.to_list())).group_by("entity").agg(pl.col("p").mean()).sort("p")
            print("     over", com.len(), "common hours:", e.row(0), e.row(-1), "gap", e.row(-1)[1] - e.row(0)[1])
        miss = h.group_by("entity", pl.col("l").dt.date().alias("d")).len().filter(pl.col("len") != 24).sort("d")
        import datetime as dt
        for e in h["entity"].unique().sort():
            got = set(h.filter(pl.col("entity") == e)["l"].dt.date().unique())
            no = [str(dt.date(2025, 12, 1) + dt.timedelta(i)) for i in range(365) if dt.date(2025, 12, 1) + dt.timedelta(i) not in got]
            if no: print("     no hour held:", e, no)
        if miss.height: print("     days short of 24 hours:", miss.rows()[:8])


def worth():
    p = json.load(open(os.path.join(D, "curtailment", "worth.json"), encoding="utf8"))
    d = scan("caiso_curtailment_intervals", "caiso:ISO", since="2025-08-31", cols=("entity", "variable", "ts_utc", "value", "freq")).filter(~pl.col("variable").str.contains("_day_mwh"))
    d = d.with_columns(pl.when(pl.col("freq") == "PT5M").then(pl.col("value") / 12).otherwise(pl.col("value")).alias("mwh"))
    cu = d.group_by(pl.col("t").dt.truncate("1h").alias("u")).agg(pl.col("mwh").sum()).filter(pl.col("mwh") > 0)
    a, b = "2026-01-01T08:00:00Z", "2026-12-01T08:00:00Z"
    cy = local(cu.rename({"u": "t"}), "America/Los_Angeles").filter((pl.col("l").dt.year() == 2026) & (pl.col("l").dt.month() < 12)).rename({"t": "u"})
    for hub in ("caiso:TH_SP15_GEN-APND", "caiso:TH_NP15_GEN-APND"):
        h = hourly(scan("iso_hub_prices_history", hub, ["lmp_rtm_15m_mean"], since=a, until=b)).select("u", "p")
        da = scan("iso_hub_prices_history", hub, ["lmp_dam"], since=a, until=b).select(pl.col("t").alias("u"), pl.col("value").alias("p"))
        for nm, q in (("real time", h), ("day-ahead", da)):
            j = cy.join(q, on="u"); v = (j["mwh"] * j["p"]).sum(); e = j["mwh"].sum()
            print(f"{hub} {nm}: price hours {q.height}, {q['u'].n_unique()} of 8016; curtailed hours {cy.height}, priced {j.height}; MWh {cy['mwh'].sum():,.0f}, priced {e:,.0f}; USD {v / 1e6:.3f}M, {v / e:.3f} a MWh; below zero {100 * j.filter(pl.col('p') < 0)['mwh'].sum() / e:.2f}, under 5 {100 * j.filter(pl.col('p') < 5)['mwh'].sum() / e:.2f}; flat {j['p'].mean():.3f}, all {q['p'].mean():.3f}")
    # the battery rule: in every interval with curtailment, 1 MW or the curtailed MW when less, until D MWh are in that local day
    x = d.group_by("t", "freq").agg(pl.col("mwh").sum()).filter(pl.col("mwh") > 0).sort("t")
    x = local(x, "America/Los_Angeles").with_columns(pl.col("l").dt.date().alias("d")).filter((pl.col("l").dt.year() == 2026) & (pl.col("l").dt.month() < 12))
    s = local(scan("caiso_battery_storage", "caiso:ISO", ["batteries_mw"], since=a, until=b), "America/Los_Angeles").with_columns(pl.col("l").dt.strftime("%Y-%m").alias("m"), pl.col("l").dt.date().alias("d"), pl.col("t").dt.truncate("1h").alias("u"))
    print("battery days in the months:", s.group_by("m").agg(pl.col("d").n_unique()).sort("m").rows())
    peak = dict(s.group_by("m").agg((-pl.col("value").min())).iter_rows())
    for D_ in (2, 4, 8):
        one = 0.0; fleet = 0.0; left = {}; leftf = {}
        bdays = set(s["d"].unique())
        for r in x.iter_rows(named=True):
            hrs = 1 / 12 if r["freq"] == "PT5M" else 1.0
            u = min(1.0 * hrs, r["mwh"], left.get(r["d"], float(D_))); left[r["d"]] = left.get(r["d"], float(D_)) - u; one += u
            if r["d"] in bdays:
                P = peak[f"{r['d']:%Y-%m}"]
                v = min(P * hrs, r["mwh"], leftf.get(r["d"], D_ * P)); leftf[r["d"]] = leftf.get(r["d"], D_ * P) - v; fleet += v
        print(f"battery {D_} hours: {one:.1f} MWh per MW ({100 * one / (D_ * 334):.2f} percent of a full charge a day); a fleet that size {fleet:,.0f} MWh")
    hrs = set(cy["u"])
    q = s.filter(pl.col("u").is_in(list(hrs)))
    print("fleet charged in hours with curtailment (five-minute values below zero):", -q.filter(pl.col("value") < 0)["value"].sum() / 12, "netted by the hour:", -q.group_by("u").agg(pl.col("value").mean()).filter(pl.col("value") < 0)["value"].sum(), "in all hours:", -s.filter(pl.col("value") < 0)["value"].sum() / 12)
    print("hours with any curtailment:", cy.height, "of 8016; hours with under 50 MWh:", cy.filter(pl.col("mwh") < 50).height)
    print("page:", json.dumps({k: v for k, v in p["grids"]["caiso"].get("years", {}).get("2026", {}).items() if k != "months"})[:3000])
    # Texas
    t = scan("ercot_wind_solar_hsl_hourly", "ercot:system").pivot(on="variable", index="t", values="value").drop_nulls()
    t = t.with_columns(((pl.col("wind_hsl_mw") - pl.col("wind_generation_mw")).clip(0) + (pl.col("solar_hsl_mw") - pl.col("solar_generation_mw")).clip(0)).alias("mwh")).rename({"t": "u"})
    hb = ercot_quarters("2026-09-28", "2026-12-27")
    for hub in ("HB_HUBAVG", "HB_WEST"):
        e = [z for z in hb["entity"].unique() if z.endswith(hub)][0]
        h = hourly(hb.filter(pl.col("entity") == e)).select("u", "p")
        for upto in ("2026-12-24T14:00", "2026-12-25T14:00"):
            import datetime as dt
            lim = dt.datetime.fromisoformat(upto + "+00:00")
            tt = t.filter(pl.col("u") < lim); j = tt.join(h, on="u"); v = (j["mwh"] * j["p"]).sum()
            print(f"Texas {hub} to {upto}: hours {tt.height}, priced {j.height}; MWh {j['mwh'].sum():,.0f}; USD {v / 1e6:.2f}M, {v / j['mwh'].sum():.2f}; below zero {100 * j.filter(pl.col('p') < 0)['mwh'].sum() / j['mwh'].sum():.2f}, under 5 {100 * j.filter(pl.col('p') < 5)['mwh'].sum() / j['mwh'].sum():.2f}; flat {j['p'].mean():.2f}; hours with any {j.filter(pl.col('mwh') > 0).height}")


def spphour():
    d = local(scan("spp_curtailment_hourly", sub="analysis_internal"), "America/Chicago")
    print(sorted(d["variable"].unique()), d["entity"].unique().to_list(), dups(d, ["entity", "variable", "ts_utc"]), d["t"].min(), d["t"].max())
    x = d.filter(pl.col("variable").str.contains("redispatch|manual"))
    m = x.group_by("entity", pl.col("l").dt.strftime("%Y-%m").alias("m")).agg(pl.col("value").sum().round(0)).sort("entity", "m")
    print(m.filter(pl.col("m") >= "2025-12").rows())
    y = x.filter((pl.col("l").dt.year() == 2025) & (pl.col("entity") == "spp:SPP"))
    print("2025 average MW:", y["value"].sum() / 8760, "over hours held", y["value"].sum() / y["t"].n_unique(), y["t"].n_unique())
    a = scan("spp_curtailment_daily", None, ["curtailed_solar_mwh", "curtailed_wind_mwh"], since="2025-01-01").group_by("entity", pl.col("t").dt.date().alias("d")).agg(pl.col("value").sum().alias("a"))
    b = x.group_by("entity", pl.col("l").dt.date().alias("d")).agg(pl.col("value").sum().alias("b"))
    j = a.join(b, on=["entity", "d"]).filter((pl.col("a") - pl.col("b")).abs() > 1).sort("d")
    print("days off by more than 1 MWh:", j.rows()[:12])
    yr = scan("spp_curtailment_daily", "spp:SPP", ["curtailed_solar_mwh", "curtailed_wind_mwh"]).group_by(pl.col("t").dt.year().alias("y")).agg((pl.col("value").sum() / 1e6).round(3).alias("TWh"), pl.col("t").n_unique().alias("days")).with_columns((pl.col("TWh") * 1e6 / pl.col("days") / 24).round(1).alias("MW")).sort("y")
    print(yr.rows())


def own():
    """CAISO prints "Monthly curtailed energy / (Actuals + Curtailed MWh) in Percent" in each Daily Renewable Report
    (the array curt_monthly_ytd_perc_mwh: the last twelve months and the month in progress)."""
    import re
    s = open(sys.argv[2], encoding="utf8", errors="replace").read()
    a = {m.group(1): [float(x.strip().strip('"')) for x in m.group(2).split(",")] for m in re.finditer(r"(curt_monthly_ytd_\w+)\s*=\s*\[([^\]]*)", s)}
    pc = a.pop("curt_monthly_ytd_perc_mwh"); tot = [sum(v[i] for v in a.values()) for i in range(12)]
    f = json.load(open(os.path.join(D, "curtailment", "shares.json"), encoding="utf8"))["grids"]["caiso"]["months"]
    print("2025-12: CAISO", pc[0], "page", round(f["2025-12"]["share_pct"], 2))
    for i in range(12):
        m = f"2026-{i + 1:02d}"
        print(m, "MWh", round(tot[i]), "CAISO percent", pc[i + 1], "page", round(f[m]["share_pct"], 2) if m in f else None)
    for k in (10, 11):
        print("January to month", k, "on CAISO's own percents:", round(100 * sum(tot[:k]) / sum(tot[i] * 100 / pc[i + 1] for i in range(k)), 2))


def extra():
    w = json.load(open(os.path.join(D, "curtailment", "worth.json"), encoding="utf8"))["grids"]["caiso"]["hubs"]
    d = scan("caiso_curtailment_intervals", "caiso:ISO", since="2023-07-01", cols=("entity", "variable", "ts_utc", "value", "freq")).filter(~pl.col("variable").str.contains("_day_mwh"))
    d = d.with_columns(pl.when(pl.col("freq") == "PT5M").then(pl.col("value") / 12).otherwise(pl.col("value")).alias("mwh"))
    cu = d.group_by(pl.col("t").dt.truncate("1h").alias("u")).agg(pl.col("mwh").sum()).filter(pl.col("mwh") > 0)
    n = bad = 0
    for hub in w:
        for mk in ("rt", "da"):
            q = scan("iso_hub_prices_history", "caiso:" + hub, ["lmp_rtm_15m_mean" if mk == "rt" else "lmp_dam"], since="2023-07-01")
            h = hourly(q).select("u", "p") if mk == "rt" else q.select(pl.col("t").alias("u"), pl.col("value").alias("p"))
            j = cu.join(h, on="u").group_by(pl.col("u").dt.convert_time_zone("America/Los_Angeles").dt.strftime("%Y-%m").alias("m")).agg((pl.col("mwh") * pl.col("p")).sum())
            mine = dict(j.iter_rows())
            for m, r in w[hub][mk]["months"].items():
                if r.get("value_usd") is not None:
                    n += 1; bad += abs(mine[m] - r["value_usd"]) > max(50, abs(r["value_usd"]) * 1e-4)
    print("California's worth by month:", n, "values,", bad, "differ")
    f = json.load(open(os.path.join(D, "curtailment", "free_energy.json"), encoding="utf8"))
    for g, i, tz in (("caiso", "TH_SP15_GEN-APND", "Etc/GMT+8"), ("spp", "SPPSOUTH_HUB", "Etc/GMT+6"), ("ercot", "HB_WEST", "Etc/GMT+6")):
        q = scan("ercot_all_hub_prices_history", "ercot:" + i, market="ercot_rtm", since="2025-12-01T06", until="2026-12-01T06", cols=("entity", "variable", "ts_utc", "value", "market")) if g == "ercot" else scan("iso_hub_prices_history", f"{g}:{i}", ["lmp_rtm_15m_mean"], since="2025-12-01T06", until="2026-12-01T08")
        mine = {}
        for r in hourly(q).with_columns(pl.col("u").dt.convert_time_zone(tz).alias("l")).filter(pl.col("p").round(9) < 5).iter_rows(named=True):
            k = (f"{r['l']:%Y-%m}", r["l"].hour); mine[k] = mine.get(k, 0) + 1
        cells = [x for x in f["grids"][g]["locations"] if x["id"] == i][0]["heat"]["under5"]
        print(g, i, "heat map: cells add to", sum(map(sum, cells)), "; cells that differ:", sum(cells[a][h] != mine.get((m, h), 0) for a, m in enumerate(f["year_months"]) for h in range(24)))
    s = scan("ercot_wind_solar_hsl_hourly", "ercot:system").pivot(on="variable", index="t", values="value").sort("t").drop_nulls()
    for fuel in ("solar", "wind"):
        g, h = s[fuel + "_generation_mw"].to_list(), s[fuel + "_hsl_mw"].to_list()
        for k in (0, 0.25, 0.5):
            e = [h[i] * (1 - k) + h[i + 1] * k - g[i] for i in range(1, len(g) - 1)]
            print(f"Texas {fuel}, the limit read {k} hour later: below {sum(x for x in e if x > 0):,.0f}, above {-sum(x for x in e if x < 0):,.0f}")
    z = scan("ercot_zone_prices_history", since="2025-12-01T06", until="2026-12-01T06", cols=("entity", "variable", "ts_utc", "value", "market")).filter(pl.col("market") == "ercot_dam")
    print("Texas zones, day-ahead hours under USD 5:", z.group_by("entity").agg((pl.col("value") < 5).sum()).sort("entity").rows())


if __name__ == "__main__":
    {k: globals()[k] for k in ("months", "shares", "caiso", "ercot", "free", "worth", "spphour", "own", "extra")}[sys.argv[1]]()
