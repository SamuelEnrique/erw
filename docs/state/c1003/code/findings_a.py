"""Chain 1003: seven of Research's daily findings counted again from the warehouse tables (first helper, slug findings_a).
Own code; the builder's (docs/reviews/scv-2026-12-04/research-queue/build_queue.py) is not imported.
    python findings_a.py [finding id ...]      prints, for each, the points compared, the largest gap, and side checks
"""
import json, sys
from pathlib import Path
import polars as pl

sys.stdout.reconfigure(encoding="utf-8")
W = Path("C:/Users/Shared/Documents/erw/warehouse/output")
F = {f["id"]: f for f in json.load(open(Path(__file__).resolve().parents[4] / "site/data/findings/daily/findings.json", encoding="utf-8"))}


def scan(t):
    return pl.scan_csv(W / f"{t}.csv", comment_prefix="#", infer_schema_length=0)


def num(d):
    return d.with_columns(pl.col("value").cast(pl.Float64), y=pl.col("ts_utc").str.slice(0, 4))


def compare(name, page, mine, half):
    """page and mine: {key: value}; half: half of the last printed digit."""
    gaps = {k: abs(page[k] - mine[k]) for k in page if k in mine}
    bad = {k: (page[k], round(mine[k], 4)) for k, g in gaps.items() if g > half}
    print(f"{name}: {len(page)} points, {len(gaps)} worked again, {len(gaps) - len(bad)} agree, largest gap {max(gaps.values()):.5f}")
    print("   differ:", dict(list(bad.items())[:12]) if bad else "none", "| not in mine:", [k for k in page if k not in mine])


def pts(i, key="points"):
    return {p["label"]: p["value"] for p in F[i]["chart"][key]}


def datacenter_construction():
    d = num(scan("census_c30_construction_monthly").filter(pl.col("entity").str.contains("data_center|:office")).collect())
    print(d.group_by("entity", "variable", "unit").agg(pl.len(), pl.col("ts_utc").min().alias("from"), pl.col("ts_utc").max().alias("to")).sort("entity", "variable"))
    p = d.filter((pl.col("entity") == "census_c30:private:data_center") & (pl.col("variable") == "value_put_in_place"))
    g = p.group_by("y").agg(pl.col("value").sum() / 1e9, pl.len().alias("n")).sort("y")
    print(g.rows())
    compare("datacenter_construction", pts("datacenter_construction"), {r[0]: r[1] for r in g.rows()}, 0.0006)
    s = d.filter((pl.col("entity") == "census_c30:private:data_center") & (pl.col("variable") == "value_put_in_place_saar")).group_by("y").agg(pl.col("value").mean() / 1e9).sort("y")
    print("mean of the seasonally adjusted annual rates:", s.rows())
    print("statuses of 2024 on:", p.filter(pl.col("y") >= "2024").group_by("y", "x_status").agg(pl.len()).sort("y").rows())


def lng_share_of_gas():
    d = num(scan("gas_balance_weekly").filter((pl.col("entity") == "gas_balance:US") & pl.col("variable").is_in(["lng_exports", "dry_production", "exports"])).collect())
    print(d.group_by("variable", "unit").agg(pl.len(), pl.col("ts_utc").min().alias("from"), pl.col("ts_utc").max().alias("to")).rows())
    g = d.group_by("y", "variable").agg(pl.col("value").sum(), pl.col("ts_utc").n_unique().alias("n")).sort("y")
    v = {(y, k): (x, n) for y, k, x, n in g.rows()}
    mine = {y: 100 * v[(y, "lng_exports")][0] / v[(y, "dry_production")][0] for y in {k[0] for k in v} if (y, "lng_exports") in v}
    compare("lng_share_of_gas", pts("lng_share_of_gas"), mine, 0.0006)
    for y in ("2015", "2024", "2025", "2026"):
        print("  ", y, "MMcf:", {k: v.get((y, k)) for k in ("lng_exports", "dry_production", "exports")}, round(mine[y], 3))


def virginia_commercial_electricity():
    d = num(scan("eia_seds_state_energy").filter(pl.col("entity") == "eia_seds:ESCCB:VA").collect())
    print(d.select("unit", "node").unique().rows(), d.height)
    mine = {y: v / 3.412 for y, v in d.select("y", "value").rows()}
    compare("virginia_commercial_electricity", pts("virginia_commercial_electricity"), mine, 0.0006)


def ercot_midday_price():
    q = (scan("ercot_zone_prices_history").filter((pl.col("market") == "ercot_rtm") & pl.col("node").is_in(["LZ_WEST", "LZ_NORTH", "LZ_SOUTH", "LZ_HOUSTON"]))
         .select("node", "variable", "unit", "freq", pl.col("value").cast(pl.Float64), t=pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ", time_zone="UTC")))
    d = q.collect(engine="streaming")
    print(d.group_by("variable", "unit", "freq").agg(pl.len()).rows())
    d = d.with_columns(l=pl.col("t").dt.convert_time_zone("America/Chicago"))
    d = d.with_columns(y=pl.col("l").dt.year().cast(pl.Utf8), h=pl.col("l").dt.hour().cast(pl.Int32), std=(pl.col("t").dt.hour().cast(pl.Int32) - 6) % 24, utc=pl.col("t").dt.hour().cast(pl.Int32))
    mid = pl.col("h").is_between(11, 15)
    g = d.group_by("node", "y").agg((100 * pl.col("value").filter(mid).mean() / pl.col("value").mean()).alias("r"), pl.len().alias("n"), pl.col("t").n_unique().alias("u"),
                                    pl.col("value").filter(mid).mean().alias("m"), pl.col("value").mean().alias("a"), pl.col("value").filter(mid).median().alias("mm"), pl.col("value").median().alias("am"),
                                    (100 * pl.col("value").filter(pl.col("std").is_between(11, 15)).mean() / pl.col("value").mean()).alias("std")).sort("node", "y")
    name = {"LZ_WEST": "West", "LZ_NORTH": "North", "LZ_SOUTH": "South", "LZ_HOUSTON": "Houston"}
    mine = {(name[r["node"]], r["y"]): r["r"] for r in g.to_dicts()}
    c = F["ercot_midday_price"]["chart"]
    compare("ercot_midday_price", {(p["name"], y): v for p in c["panels"] for y, v in zip(c["x"], p["values"])}, mine, 0.006)
    for r in g.to_dicts():
        if r["node"] in ("LZ_WEST",) or r["y"] in ("2015", "2025"):
            print("  ", r["node"], r["y"], f"rows {r['n']} times {r['u']}  midday {r['m']:.2f} all {r['a']:.2f} = {r['r']:.2f}; medians {r['mm']:.2f}/{r['am']:.2f}; hours 11 to 15 standard time all year {r['std']:.2f}")
    # West's midday share by hour of the day, first and last year
    for y in ("2015", "2025"):
        w = d.filter((pl.col("node") == "LZ_WEST") & (pl.col("y") == y)).group_by("h").agg(pl.col("value").mean()).sort("h")
        print("  West", y, "mean by local hour:", [round(v, 1) for v in w["value"]])


def reactor_output_by_week():
    d = num(scan("nrc_reactor_status").filter(pl.col("variable") == "power_pct").collect())
    d = d.with_columns(day=pl.col("ts_utc").str.slice(0, 10).str.to_date()).filter(pl.col("y").is_between(pl.lit("2020"), pl.lit("2025")))
    d = d.with_columns(w=((pl.col("day").dt.ordinal_day().cast(pl.Int32) - 1) // 7).clip(0, 51))
    print("values over 100 or under 0:", d.filter((pl.col("value") > 100) | (pl.col("value") < 0)).height, "| doubled reactor-days:", d.height - d.select("entity", "day").unique().height)
    g = d.group_by("y", "w").agg(pl.col("value").mean())
    c = F["reactor_output_by_week"]["chart"]
    compare("reactor_output_by_week", {(y, w): v for y, row in zip(c["rows"], c["values"]) for w, v in enumerate(row)}, {(y, w): v for y, w, v in g.rows()}, 0.006)
    a = d.group_by("w").agg(pl.col("value").mean()).sort("value")
    print("   lowest", [(c["cols"][w], round(v, 2)) for w, v in a.head(3).rows()], "| fullest", [(c["cols"][w], round(v, 2)) for w, v in a.tail(3).rows()])
    n = d.group_by("y", "day").agg(pl.len().alias("n")).group_by("y").agg(pl.col("day").n_unique().alias("days"), pl.col("n").min().alias("min"), pl.col("n").max().alias("max")).sort("y")
    print("   days held and reactors a day:", n.rows())
    e = d.group_by("entity").agg(pl.col("day").min().alias("a"), pl.col("day").max().alias("b"), pl.len().alias("n")).filter((pl.col("n") < 2192)).sort("a")
    print("   units not reported every day:", e.rows())
    z = d.filter(pl.col("value") == 0).group_by("entity", "y").agg(pl.len().alias("n")).filter(pl.col("n") > 180).sort("entity", "y")
    print("   units at 0 more than 180 days of a year:", z.rows())
    zero = z.select("entity", "y")
    k = d.join(zero, on=["entity", "y"], how="anti").group_by("w").agg(pl.col("value").mean()).sort("value")
    print("   without them: lowest", [(c["cols"][w], round(v, 2)) for w, v in k.head(1).rows()], "fullest", [(c["cols"][w], round(v, 2)) for w, v in k.tail(1).rows()])
    print("   days in each year's 52nd column:", d.filter(pl.col("w") == 51).group_by("y").agg(pl.col("day").n_unique()).sort("y").rows())


def us_generation_mix():
    d = num(scan("eia_state_generation_monthly").filter((pl.col("variable") == "net_generation") & pl.col("entity").str.starts_with("eia:generation:US:")).collect())
    d = d.with_columns(f=pl.col("entity").str.split(":").list.get(3))
    print(d.group_by("f").agg(pl.len(), pl.col("ts_utc").min().alias("from"), pl.col("ts_utc").max().alias("to")).sort("f").rows(), d["unit"].unique().to_list())
    print("   doubled rows:", d.height - d.select("f", "ts_utc").unique().height)
    g = {(y, f): v for y, f, v in d.group_by("y", "f").agg(pl.col("value").sum()).rows()}
    c = F["us_generation_mix"]["chart"]
    code = {"Coal": "COW", "Natural gas": "NG", "Nuclear": "NUC", "Hydro": "HYC", "Wind": "WND", "Solar": "SUN"}
    mine = {(n, y): 100 * g[(y, f)] / g[(y, "ALL")] for n, f in code.items() for y in c["x"]}
    named = set(code.values()) | {"ALL", "DPV"}
    parts = sorted({f for _, f in g} - named)
    for y in c["x"]:
        mine[("Other", y)] = 100 * sum(g.get((y, f), 0) for f in parts) / g[(y, "ALL")]
    print("   Other is summed from:", parts)
    compare("us_generation_mix", {(s["name"], y): v for s in c["series"] for y, v in zip(c["x"], s["values"])}, mine, 0.0006)
    print("   parts less the total, percent, largest:", max(abs(100 * (sum(g.get((y, f), 0) for f in parts + list(code.values())) / g[(y, "ALL")] - 1)) for y in c["x"]))
    for y in ("2001", "2024", "2025"):
        print("  ", y, {f: round(g[(y, f)] / 1e6, 1) for f in ["ALL", "DPV", *code.values(), *parts] if (y, f) in g})
    if ("2025", "DPV") in g:
        t = g[("2025", "ALL")] + g[("2025", "DPV")]
        print("   2025 with small-scale solar in the total: coal", round(100 * g[("2025", "COW")] / t, 2), "gas", round(100 * g[("2025", "NG")] / t, 2), "solar", round(100 * (g[("2025", "SUN")] + g[("2025", "DPV")]) / t, 2))


def us_share_world_liquids():
    d = num(scan("eia_world_oil_monthly").filter(pl.col("entity").str.contains(r"^eia_intl:(USA|WORL):") & (pl.col("variable") == "production")).collect())
    print(d.group_by("entity", "unit", "node").agg(pl.len(), pl.col("ts_utc").min().alias("from"), pl.col("ts_utc").max().alias("to")).sort("entity"))
    k = {(e, t): v for e, t, v in d.select("entity", "ts_utc", "value").rows()}
    c = pts("us_share_world_liquids", "steps")
    import calendar
    mine, byday, crude = {}, {}, {}
    for y in c:
        ms = [f"{y}-{m:02d}-01T00:00:00Z" for m in range(1, 13)]
        mine[y] = 100 * sum(k[("eia_intl:USA:53", t)] for t in ms) / sum(k[("eia_intl:WORL:53", t)] for t in ms)
        w = [calendar.monthrange(int(y), m)[1] for m in range(1, 13)]
        byday[y] = 100 * sum(a * k[("eia_intl:USA:53", t)] for a, t in zip(w, ms)) / sum(a * k[("eia_intl:WORL:53", t)] for a, t in zip(w, ms))
        crude[y] = 100 * sum(k[("eia_intl:USA:57", t)] for t in ms) / sum(k[("eia_intl:WORL:57", t)] for t in ms)
    compare("us_share_world_liquids", c, mine, 0.0006)
    print("   weighted by the days of each month, largest change:", max(abs(byday[y] - mine[y]) for y in c), "| 2025", round(byday["2025"], 3))
    print("   crude and condensate alone: 1993", round(crude["1993"], 2), "2025", round(crude["2025"], 2))
    for y in ("1993", "2024", "2025"):
        print("  ", y, {e[9:]: round(sum(v for (a, t), v in k.items() if a == e and t[:4] == y) / 12, 1) for e in sorted({a for a, _ in k})})


if __name__ == "__main__":
    for i in sys.argv[1:] or ["datacenter_construction", "lng_share_of_gas", "virginia_commercial_electricity", "reactor_output_by_week", "us_generation_mix", "us_share_world_liquids", "ercot_midday_price"]:
        print("\n==", i)
        globals()[i]()
