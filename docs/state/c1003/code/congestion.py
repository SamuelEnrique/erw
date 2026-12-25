#!/usr/bin/env python3
"""Chain 1003, first check of /congestion and /curtailment/where-when: a recount of its own from the warehouse tables.

Read only. No import of the site's or the builders' code. Run with OPENBLAS_NUM_THREADS=1 POLARS_MAX_THREADS=2:
    congestion.py constraints | prices | lead | caiso | spp | below | basis   (each under about a minute)
Every figure is of a public grid (SPP, CAISO, ERCOT).
"""
import json
import math
import sys

import polars as pl

OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
ROOT = "C:/Users/Shared/Documents/erw-c1003/"
ZONE = {"spp": "America/Chicago", "caiso": "America/Los_Angeles"}
PF = json.load(open(ROOT + "site/data/conditions/congestion.json", encoding="utf-8"))
WW = json.load(open(ROOT + "site/data/curtailment/where_when.json", encoding="utf-8"))
tally = {}


def say(group, mine, theirs, what, tol=0.0051):
    """Count one comparison; print it when it differs."""
    n = tally.setdefault(group, [0, 0])
    n[0] += 1
    same = (mine is None and theirs is None) or (mine is not None and theirs is not None and abs(mine - theirs) <= tol)
    if not same:
        n[1] += 1
        if n[1] <= 30:
            print("  DIFFERS", group, what, "mine", mine, "file", theirs)


def scan(name):
    return pl.scan_csv(OUT + name + ".csv", comment_prefix="#", infer_schema_length=0).with_columns(
        pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ").alias("ts"), pl.col("value").cast(pl.Float64))


def on_clock(d, op):
    loc = pl.col("ts").dt.replace_time_zone("UTC").dt.convert_time_zone(ZONE[op])
    return d.with_columns(loc.dt.year().cast(pl.String).alias("y"), loc.dt.strftime("%Y-%m").alias("m"), loc.dt.date().alias("d"),
                          loc.dt.month().alias("mo"), loc.dt.hour().alias("h"))


def binding(op):
    d = scan("constraints_binding_hourly").filter(pl.col("market") == op + "_dam").select(
        "entity", "ts", "value", "x_constraint", "x_contingency", "x_monitored", "x_state").collect(engine="streaming")
    d = on_clock(d, op).with_columns(pl.col("value").abs().alias("a"), pl.col("x_contingency").fill_null(""))
    if op == "spp":   # SPP named no contingency before 10 November 2021, BASE after: one element, when the two do not overlap
        s = d.filter(pl.col("x_contingency").is_in(["", "BASE"])).group_by("x_constraint").agg(
            pl.col("ts").filter(pl.col("x_contingency") == "").max().alias("n1"), pl.col("m").filter(pl.col("x_contingency") == "").max().alias("nm"),
            pl.col("ts").filter(pl.col("x_contingency") == "BASE").min().alias("b0"), pl.col("m").filter(pl.col("x_contingency") == "BASE").min().alias("bm"))
        j = s.filter((pl.col("n1") < pl.col("b0")) & (pl.col("nm") <= "2021-11") & (pl.col("bm") >= "2021-11"))["x_constraint"].to_list()
        d = d.with_columns(pl.when(pl.col("x_constraint").is_in(j) & (pl.col("x_contingency") == "")).then("spp:" + pl.col("x_constraint") + "|BASE").otherwise(pl.col("entity")).alias("entity"))
    return d


def constraints():
    for op in ("spp", "caiso"):
        d, F = binding(op), PF["constraints"][op]
        dup = d.group_by("entity", "ts").len().filter(pl.col("len") > 1).height
        print(op, d.height, "rows; a key twice in one hour:", dup)
        assert dup == 0
        yr = d.group_by("y", "entity").agg(pl.len().alias("n"), pl.col("a").sum().alias("c"), pl.col("a").mean().alias("mean"), pl.col("a").max().alias("max"))
        for r in d.group_by("y").agg(pl.len().alias("n"), pl.col("entity").n_unique().alias("e"), pl.col("d").n_unique().alias("d")).iter_rows(named=True):
            say(op + " year counts", r["n"], F["hours_by_year"][r["y"]], r["y"])
            say(op + " year counts", r["e"], F["constraints_by_year"][r["y"]], r["y"])
            say(op + " year counts", r["d"], F["days_held"][r["y"]], r["y"])
        look = {(r["y"], r["entity"]): r for r in yr.iter_rows(named=True)}
        al = {r["entity"]: r for r in d.group_by("entity").agg(pl.len().alias("n"), pl.col("a").sum().alias("c"), pl.col("a").mean().alias("mean"), pl.col("a").max().alias("max")).iter_rows(named=True)}
        mon = {(r["entity"], r["m"]): r for r in d.group_by("entity", "m").agg(pl.len().alias("n"), pl.col("a").mean().alias("mean"), pl.col("a").max().alias("max")).iter_rows(named=True)}
        cell = {(r["entity"], r["mo"], r["h"]): r["n"] for r in d.group_by("entity", "mo", "h").agg(pl.len().alias("n")).iter_rows(named=True)}
        for e, c in F["constraints"].items():
            for k, f in (("n", "hours"), ("c", "cost"), ("mean", "abs_mean"), ("max", "abs_max")):
                say(op + " every year", al[e][k], c[f], (e, f), 0.051 if k == "c" else 0.0051)
                for y, v in c["by_year"].items():
                    say(op + " by year", look[(y, e)][k], v[f], (e, y, f), 0.051 if k == "c" else 0.0051)
            for m, n, mean, mx, _ in c["monthly"]:
                say(op + " by month", mon[(e, m)]["n"], n, (e, m)); say(op + " by month", mon[(e, m)]["mean"], mean, (e, m)); say(op + " by month", mon[(e, m)]["max"], mx, (e, m))
            for i in range(12):
                for h in range(24):
                    say(op + " hour cells", cell.get((e, i + 1, h), 0), c["hod_month"][i][h], (e, i, h))
        for y, t in F["top"].items():
            g = [dict(r) for r in (yr.filter(pl.col("y") == y) if y != "all" else pl.DataFrame(list(al.values()))).iter_rows(named=True)]
            for by, k in (("by_hours", "n"), ("by_cost", "c")):
                vals = sorted((r[k] for r in g), reverse=True)[:25]
                d2 = {r["entity"]: r[k] for r in g}
                for i, e in enumerate(t[by]):
                    say(op + " ranks", vals[i], d2[e], (y, by, i), 0.001)
        z = d.filter(pl.col("a") == 0)
        print("  rows with a zero shadow price", z.height, z.group_by("y").len().sort("y").rows())
        print("  signs", d.group_by("y", pl.col("value").sign().alias("s")).len().pivot(on="s", index="y", values="len").sort("y").rows())
        for y in (("2014", "2026", "all") if op == "spp" else ("2026", "2025", "all")):
            q = d if y == "all" else d.filter(pl.col("y") == y)
            a = q.group_by("entity").agg(pl.len().alias("n"), (pl.col("a") == 0).sum().alias("zero"), (pl.col("x_state") == "MONITORED").sum().alias("mon"))
            old = a.sort("n", descending=True).head(25)
            new = a.with_columns((pl.col("n") - pl.col("zero")).alias("p")).sort("p", descending=True).head(25)
            print("  ", y, "rows of the hours list that leave when zero-priced hours are not counted:", len(set(old["entity"]) - set(new["entity"])))
            print("     ", old.filter(pl.col("zero") > 0.02 * pl.col("n")).rows()[:14]); print("     first by priced hours:", new.head(3).rows())


def prices():
    p = scan("price_congestion_hourly").select("variable", "ts", "value", "market", "node").collect(engine="streaming")
    print("price keys twice:", p.group_by("variable", "ts", "node").len().filter(pl.col("len") > 1).height)
    for op in ("spp", "caiso"):
        w = on_clock(p.filter(pl.col("market") == op + "_dam").pivot(on="variable", index=["node", "ts"], values="value"), op)
        for P in PF["places"][op]:
            x = w.filter(pl.col("node") == P["node"])
            for y, f in P["by_year"].items():
                v = x.filter(pl.col("y") == y); L, C = v["lmp_dam"].mean(), v["congestion_dam"].mean()
                for a, b, t in ((v.height, "hours", 0), (L, "lmp_mean", .0051), (C, "congestion_mean", .0051), (100 * C / L if L > 0 else None, "congestion_share_pct", .051),
                                ((v["congestion_dam"] > 0).sum(), "hours_congestion_up", 0), ((v["congestion_dam"] < 0).sum(), "hours_congestion_down", 0),
                                (v["congestion_dam"].max(), "congestion_max", .0051), (v["congestion_dam"].min(), "congestion_min", .0051)):
                    say(op + " places by year", a, f[b], (P["node"], y, b), t)
                g = {(r[0], r[1]): r[2] for r in v.group_by("mo", "h").agg(pl.col("congestion_dam").mean()).rows()}
                for i in range(12):
                    for h in range(24):
                        say(op + " places cells", g.get((i + 1, h)), P["hod_month_congestion_mean"][y][i][h], (P["node"], y, i, h))
            mm = {r["m"]: r for r in x.group_by("m").agg(pl.len().alias("n"), *[pl.col(c).mean() for c in x.columns if c.endswith("_dam")]).iter_rows(named=True)}
            for row in P["monthly"]:
                r = mm[row[0]]
                for a, b in ((r["n"], row[1]), (r["lmp_dam"], row[2]), (r["energy_dam"], row[3]), (r["congestion_dam"], row[4]), (r["loss_dam"], row[5])):
                    say(op + " places by month", a, b, (P["node"], row[0]))
                say(op + " places by month", 100 * r["congestion_dam"] / r["lmp_dam"] if r["lmp_dam"] > 0 else None, row[7], (P["node"], row[0], "share"), .051)
            y = x.filter(pl.col("y") == "2026")
            parts = {c: round(y[c].mean(), 3) for c in y.columns if c.endswith("_dam")}
            left = y["lmp_dam"].mean() - sum(y[c].mean() for c in y.columns if c.endswith("_dam") and c != "lmp_dam" and y[c].null_count() < y.height)
            print(P["node"], "2026 parts", parts, "left over", round(left, 4), "days", y["d"].n_unique(), y["d"].min(), y["d"].max())
            if op == "caiso":
                for a, b, n in (("2026-01-01", "2026-04-30", "Jan-Apr"), ("2026-05-01", "2026-12-24", "May-24 Dec"), ("2025-05-01", "2025-12-24", "May-24 Dec 2025")):
                    q = x.filter((pl.col("d") >= pl.lit(a).str.to_date()) & (pl.col("d") <= pl.lit(b).str.to_date()))
                    print("    ", n, {c: round(q[c].mean(), 2) for c in ("lmp_dam", "energy_dam", "ghg_dam", "congestion_dam", "loss_dam")})
        if op == "spp":
            a, b = (w.filter(pl.col("node") == n).sort("ts") for n in ("SPPNORTH_HUB", "SPPSOUTH_HUB"))
            print("SPP hubs: spread less (congestion + loss) differences, largest", ((a["lmp_dam"] - b["lmp_dam"]) - (a["congestion_dam"] - b["congestion_dam"]) - (a["loss_dam"] - b["loss_dam"])).abs().max())


def lead():
    """The page's first sentence names an element ("the line from RUSSETT to SBROWN"); its figure is one contingency of it."""
    for op in ("spp",):
        d = binding(op)
        for y in ("2026", "2025", "2024", "2023", "2022"):
            q = d.filter(pl.col("y") == y)
            e = q.group_by("x_monitored").agg(pl.col("a").sum().round(0).alias("cost"), pl.len().alias("rows"), pl.col("ts").n_unique().alias("hours"), pl.col("entity").n_unique().alias("keys")).sort("cost", descending=True)
            k = q.group_by("entity").agg(pl.col("a").sum().round(0).alias("cost"), pl.len().alias("n"), pl.col("x_monitored").first()).sort("cost", descending=True)
            print(y, "one listing first:", k.row(0), "| element first:", e.rows()[:3])
            h = q.group_by("x_monitored").agg(pl.col("ts").n_unique().alias("hours")).sort("hours", descending=True)
            print("     by hours, element:", h.rows()[:3])
        s = d.filter((pl.col("entity").str.contains("SOONER_SONR_SONR_PHSHFT")) & (pl.col("y") == "2026"))
        print("SOONER 2026", s.group_by("x_state", pl.col("value").sign().alias("sign")).len().sort("len").rows(), "size under 1 USD:", (s["a"] < 1).sum(), "of", s.height)
        print("SOONER zero hours by month", s.filter(pl.col("a") == 0).group_by("m").len().sort("m").rows())


def caiso():
    """California's curtailment by hour of the day, from the five-minute (to 2025) and hourly (2026) rows, not the profile the page reads."""
    x = scan("caiso_curtailment_intervals").filter(pl.col("freq") != "P1D").select("variable", "freq", "ts", "value").collect(engine="streaming")
    x = on_clock(x, "caiso").with_columns(pl.col("variable").str.extract("curtailed_(solar|wind)").alias("f"),
                                          pl.when(pl.col("freq") == "PT5M").then(pl.col("value") / 12).otherwise(pl.col("value")).alias("mwh"))
    g = {r[:4]: r[4] for r in x.group_by("y", "f", "mo", "h").agg(pl.col("mwh").sum()).rows()}
    F = next(c for c in WW["curtailment"] if c["id"] == "caiso")
    for y, m in F["matrix"].items():
        for f, rows in m.items():
            for i, row in enumerate(rows):
                for h, v in enumerate(row or []):
                    say("caiso hour cells", g.get((y, f, i + 1, h), 0), v or 0, (y, f, i, h), .06)
            if F["by_year"][y][f] is not None:
                say("caiso years", sum(v for k, v in g.items() if k[0] == y and k[1] == f), F["by_year"][y][f], (y, f), 1)
    print("2026 in the file:", F["days_held"]["2026"], F["by_year"]["2026"])


def spp():
    d = scan("spp_curtailment_daily").select("entity", "variable", "ts_utc", "value").collect()
    print(d.group_by("entity", "variable").agg(pl.len(), pl.col("ts_utc").min().alias("a"), pl.col("ts_utc").max().alias("b"), pl.col("value").sum()).sort("entity", "variable").rows())
    F = next(c for c in WW["curtailment"] if c["id"] == "spp")
    d = d.with_columns(pl.col("ts_utc").str.slice(0, 7).alias("m"), pl.col("ts_utc").str.slice(0, 4).alias("y"))
    for only in (True, False):
        q = d.filter(pl.col("entity") == "spp:SPP") if only else d
        for f in ("wind", "solar"):
            a = q.filter(pl.col("variable").is_in([f"curtailed_{f}_redispatch_mwh", f"curtailed_{f}_manual_mwh"]))
            m = dict(a.group_by("m").agg(pl.col("value").sum()).rows())
            for k, v in F["monthly"][f"curtailed_{f}_mwh"].items():
                say(f"spp {f} months, " + ("entity spp:SPP" if only else "all entities"), m.get(k), v, k, .06)
    y = d.filter(pl.col("variable").is_in(["curtailed_wind_mwh", "curtailed_solar_mwh"])).group_by("entity", "y").agg((pl.col("value").sum() / 1000).round(1).alias("gwh"), pl.col("ts_utc").n_unique().alias("days")).sort("entity", "y")
    for r in y.rows():
        print(r)
    for k in sorted(F["by_year"]):
        r = F["by_year"][k]; print("file", k, r["days_held"], r["days_in_year"], r["whole"], r["curtailed_wind_mwh"], r["curtailed_solar_mwh"])


def below():
    """Hours below zero by place and year in standard time, from the price tables, real time (the hour's mean) and day-ahead."""
    std = {"ercot": 6, "caiso": 8, "spp": 6}
    got = []
    for t in ("ercot_all_hub_prices_history", "ercot_zone_prices_history", "iso_hub_prices_history", "iso_zone_prices_history"):
        q = scan(t).filter(pl.col("entity").str.contains("^(ercot|caiso|spp):") & (pl.col("ts_utc") >= "2017-12-31"))
        q = q.with_columns(pl.col("market").str.contains("(?i)dam|day_ahead").alias("da"), pl.col("ts").dt.truncate("1h").alias("hr"))
        got.append(q.group_by("entity", "da", "freq", "hr").agg(pl.col("value").mean().alias("p"), pl.len().alias("n")).with_columns(pl.lit(t).alias("t")).collect(engine="streaming"))
    d = pl.concat(got)
    print(d.group_by("t", "da", "freq", "n").len().sort("t", "da", "freq", "n").rows())
    need = {"PT15M": 4, "PT5M": 12, "PT1H": 1}
    d = d.filter(pl.col("n") == pl.col("freq").replace_strict(need, default=99, return_dtype=pl.UInt32))
    d = d.with_columns((pl.col("hr") - pl.duration(hours=1) * pl.col("entity").str.split(":").list.first().replace_strict(std, return_dtype=pl.Int64)).alias("l"))
    d = d.with_columns(pl.col("l").dt.year().cast(pl.String).alias("y")).unique(["entity", "da", "freq", "hr"])
    c = {(r[0], r[1], r[2], r[3]): r[4:] for r in d.group_by("entity", "da", "freq", "y").agg(pl.len(), (pl.col("p") < 0).sum(), pl.col("l").max()).rows()}
    for P in WW["prices"]:
        for y, r in P["by_year"].items():
            mine = [v for k, v in c.items() if k[0] == P["id"] and k[1] == (r["basis"] == "da") and k[3] == y]
            mine = max(mine, key=lambda v: v[0]) if mine else (None, None, None)
            say("hours held", mine[0], r["hours_held"], (P["id"], y, r["basis"]), 0); say("hours below zero", mine[1], r["negative"], (P["id"], y, r["basis"]), 0)
            if y == "2026":
                print(P["id"], r["basis"], r["hours_held"], "of", r["hours_in_year"], r["whole"], r["negative"], r["share_negative_pct"], "newest", mine[2])


def basis():
    """2026 to 19 December, every place on one market at a time: does the order hold? And SPP South, both markets, every year."""
    got = []
    for t in ("ercot_all_hub_prices_history", "ercot_zone_prices_history", "iso_hub_prices_history", "iso_zone_prices_history"):
        q = scan(t).filter(pl.col("entity").str.contains("^(ercot|caiso|spp):") & ((pl.col("ts_utc") >= "2026-01-01") | (pl.col("entity") == "spp:SPPSOUTH_HUB")))
        q = q.with_columns(pl.col("market").str.contains("dam").alias("da"), pl.col("ts").dt.truncate("1h").alias("hr"))
        got.append(q.group_by("entity", "da", "hr").agg(pl.col("value").mean().alias("p")).collect(engine="streaming"))
    d = pl.concat(got).unique(["entity", "da", "hr"])
    d = d.with_columns((pl.col("hr") - pl.duration(hours=pl.when(pl.col("entity").str.starts_with("caiso")).then(8).otherwise(6))).alias("l"))
    f = [pl.len().alias("hours"), (pl.col("p") < 0).sum().alias("below"), (100 * (pl.col("p") < 0).mean()).round(2).alias("pct")]
    c = d.filter((pl.col("l") >= pl.datetime(2026, 1, 1)) & (pl.col("l") < pl.datetime(2026, 12, 20)))
    for r in c.group_by("da", "entity").agg(f).sort("da", "pct", descending=True).rows():
        print("day-ahead" if r[0] else "real time", r[1:])
    for r in d.filter(pl.col("entity") == "spp:SPPSOUTH_HUB").group_by("da", pl.col("l").dt.year().alias("y")).agg(f).sort("da", "y").rows():
        print("SPP South,", "day-ahead" if r[0] else "real time", r[1:])


{"constraints": constraints, "prices": prices, "lead": lead, "caiso": caiso, "spp": spp, "below": below, "basis": basis}[sys.argv[1]]()
for g, (n, bad) in tally.items():
    print(f"{g}: {n} compared, {bad} differ")
