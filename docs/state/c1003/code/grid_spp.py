"""Chain 1003, first read of /grid?grid=spp: a recount from the publishers' own files, sharing no code with the site.

    python docs/state/c1003/code/grid_spp.py face       the Mix tab's figures of 24 and 25 December 2026, from EIA's file
    python docs/state/c1003/code/grid_spp.py months     each month's wind and carbon-free share: page, EIA, SPP's own record
    python docs/state/c1003/code/grid_spp.py frozen     the hours EIA's file repeats unchanged, by year, and three spells
    python docs/state/c1003/code/grid_spp.py records    the wind and solar records: page, and SPP's own record
    python docs/state/c1003/code/grid_spp.py forecast   the filed forecast against demand by month; SPP's own forecast
    python docs/state/c1003/code/grid_spp.py west       SPP's eastern area (SWPP) beside its western one (SWPW)

Inputs: EIA's six-month balance files as the ERW saved them (warehouse/raw/eia930_region_hourly, newest copy of each
half year); SPP's five-minute generation mix (portal.spp.org, generation-mix-historical: GenMix_2025.csv and
SPP/GenMixYTD_SPP.csv), read on 25 December 2026 into the scratch folder; the page files site/data/mix, mixplus, clean.
Times are hour starts in UTC. No figure of a held grid is read or printed.
"""
import datetime as dt
import glob
import json
import os
import re
import sys
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("POLARS_MAX_THREADS", "4")
import polars as pl  # noqa: E402

HERE = Path(__file__).resolve().parents[4]                       # the worktree
DATA = Path("C:/Users/Shared/Documents/erw/warehouse")           # the data machine's tables, read only
OWN = HERE / "runs/c1003/tmp/grid_spp"
FUELS = {"coal": "Coal", "gas": "Natural Gas", "nuclear": "Nuclear", "oil": "All Petroleum Products", "wind": "Wind", "solar": "Solar"}
CLEAN = ["wind", "solar", "nuclear", "hydro"]


def number(col):
    return pl.col(col).str.replace_all(",", "").cast(pl.Float64, strict=False)


def eia(first=2019, areas=("SWPP",)):
    """EIA's hours, the adjusted column where it has a value, else the reported one."""
    newest = {}
    for f in glob.glob(str(DATA / "raw/eia930_region_hourly/*/*EIA930_BALANCE_*.csv")):
        half = re.search(r"BALANCE_(\d{4})_(\w{3}_\w{3})", f)
        if int(half[1]) >= first:
            newest[half[0]] = max(newest.get(half[0], ""), f)
    parts = []
    for f in newest.values():
        d = pl.scan_csv(f, infer_schema_length=0)
        have = d.collect_schema().names()

        def pick(stem):
            named = [c for c in have if c.startswith(stem) and "(Imputed)" not in c]
            named.sort(key=lambda c: "(Adjusted)" not in c)
            return pl.coalesce([number(c) for c in named]) if named else pl.lit(None, dtype=pl.Float64)
        gen = "Net Generation (MW) from "
        parts.append(d.filter(pl.col("Balancing Authority").is_in(list(areas))).select(
            pl.col("Balancing Authority").alias("area"),
            (pl.col("UTC Time at End of Hour").str.to_datetime("%m/%d/%Y %I:%M:%S %p") - pl.duration(hours=1)).alias("t"),
            pick("Demand Forecast (MW)").alias("forecast"), pick("Demand (MW)").alias("demand"),
            pick("Net Generation (MW)").alias("made") if "Net Generation (MW)" in have else pl.lit(None, dtype=pl.Float64).alias("made"),
            pick("Total Interchange (MW)").alias("out"),
            *[pick(gen + v).alias(k) for k, v in FUELS.items()],
            pick(gen + "Hydropower").alias("hydro"), pick(gen + "Battery").alias("battery"),
            pick(gen + "Other").alias("other")).collect())
    d = pl.concat(parts).unique(["area", "t"], keep="last").sort("area", "t")
    same = pl.all_horizontal([pl.col(c) == pl.col(c).shift(1).over("area") for c in ("wind", "gas", "coal")])
    return local(d.with_columns((same & (pl.col("wind") > 0)).fill_null(False).alias("frozen")))


def local(d):
    c = pl.col("t").dt.replace_time_zone("UTC").dt.convert_time_zone("America/Chicago")
    return d.with_columns(c.dt.strftime("%Y-%m").alias("month"), c.dt.date().alias("day"), c.dt.hour().alias("hour"))


def spp():
    """SPP's own five-minute record as hourly means (the file's stamp is the interval's end)."""
    group = {"coal": "Coal", "gas": "Natural Gas|Gas", "nuclear": "Nuclear", "wind": "Wind", "solar": "Solar", "hydro": "Hydro", "battery": "Energy Storage"}
    out = []
    for f in ("GenMix_2025.csv", "GenMixYTD_SPP.csv"):
        d = pl.read_csv(OWN / f, infer_schema_length=0)
        d = d.rename({c: c.strip() for c in d.columns})
        given = [c for c in d.columns if c not in ("GMT MKT Interval", "BAA")]
        d = d.with_columns([pl.col(c).cast(pl.Float64, strict=False) for c in given]).filter(pl.col("Load").is_not_null())
        cols = {k: [c for c in given if re.fullmatch(f"({v}) (Market|Self)", c)] for k, v in group.items()}
        out.append(d.select((pl.col("GMT MKT Interval").str.to_datetime("%Y-%m-%dT%H:%M:%SZ") - pl.duration(minutes=5)).dt.truncate("1h").alias("t"),
                            *[(pl.sum_horizontal(c) if c else pl.lit(None, dtype=pl.Float64)).alias(k) for k, c in cols.items()],
                            pl.sum_horizontal([c for c in given if c != "Load"]).alias("made"), pl.col("Load").alias("load")))
    return local(pl.concat(out).group_by("t").agg(pl.exclude("t").mean(), pl.len().alias("n")).filter(pl.col("n") >= 6).sort("t"))


def page(folder):
    return json.loads((HERE / f"site/data/{folder}/spp.json").read_text(encoding="utf8"))


def pct(d, names, of="made"):
    return 100 * sum(d[n].sum() for n in names) / d[of].sum()


def face():
    e = eia(2026)
    D = dt.datetime
    span = lambda a, b: e.filter((pl.col("t") >= a) & (pl.col("t") < b))   # noqa: E731
    for name, d, says in (("24 December, UTC", span(D(2026, 12, 24), D(2026, 12, 25)), 915617),
                          ("30 days to 24 December", span(D(2026, 11, 25), D(2026, 12, 25)), 24431548),
                          ("25 December, five hours", span(D(2026, 12, 25), D(2026, 12, 25, 5)), 187567)):
        print(name, "| net MWh, page", says, "EIA", int(d["made"].sum()), "| wind", int(d["wind"].sum()))
    d = e.filter(pl.col("day") == dt.date(2026, 12, 24))
    print("highest hour of the Central day, page 40239:", d.sort("demand", descending=True).select("t", "demand").row(0))
    d = span(D(2026, 12, 24), D(2026, 12, 25))
    print("forecast's mean absolute error, page 15.2:", round((100 * (d["demand"] - d["forecast"]).abs() / d["demand"]).mean(), 2))


def months():
    e, o, m, c = eia(2025), spp(), page("mix")["months"], page("clean")["months"]
    both = e.join(o.select("t"), on="t", how="semi")
    mine = o.join(both.select("t"), on="t", how="semi")
    print("month    frozen hours | wind share: page, EIA, SPP's own | carbon-free share: page, SPP's own")
    for k in sorted(set(both["month"])):
        a, b = both.filter(pl.col("month") == k), mine.filter(pl.col("month") == k)
        print(k, f"{a['frozen'].sum():5d} |", (m.get(k) or {}).get("wind_share_pct"), round(pct(a, ["wind"]), 2), round(pct(b, ["wind"]), 2), "|",
              (c.get(k) or {}).get("carbon_free_share_pct"), round(pct(b, CLEAN), 2))
    b = mine.filter(pl.col("month").str.starts_with("2025"))
    y = page("mix")["years"]["2025"]
    print("2025, page then SPP's own:", {k: (y[v + "_share_pct"], round(pct(b, [k]), 2)) for k, v in dict(wind="wind", gas="natural_gas", coal="coal", nuclear="nuclear", hydro="hydro", solar="solar").items()})


def frozen():
    e = eia(2019).filter(pl.col("month") >= "2019-01")
    print("hours", e.height, "frozen", e["frozen"].sum(), "by year", e.group_by(pl.col("month").str.slice(0, 4).alias("y")).agg(pl.col("frozen").sum()).sort("y").rows())
    j = e.join(spp().select("t", pl.col("wind").alias("w"), "load", pl.col("solar").alias("s")), on="t", how="inner")
    for a, b in ((dt.date(2025, 12, 16), dt.date(2025, 12, 21)), (dt.date(2026, 1, 7), dt.date(2026, 1, 15)), (dt.date(2026, 3, 6), dt.date(2026, 3, 16))):
        d = j.filter((pl.col("day") >= a) & (pl.col("day") <= b) & pl.col("frozen"))
        print(a, b, d.height, "hours | wind, EIA", d["wind"].min(), "to", d["wind"].max(), "SPP", round(d["w"].min()), "to", round(d["w"].max()),
              "| demand, EIA", d["demand"].min(), "to", d["demand"].max(), "SPP", round(d["load"].min()), "to", round(d["load"].max()))
    n = j.filter((pl.col("hour") >= 22) | (pl.col("hour") < 4))
    print("night hours with over 100 MW of solar, 2025 and 2026: EIA", (n["solar"] > 100).sum(), "SPP", (n["s"] > 100).sum())


def records():
    o = spp().filter(pl.col("n") == 12)
    days = spp().group_by("day").agg(pl.len().alias("h"), pl.col("solar").sum(), pl.col("wind").sum()).filter(pl.col("h") >= 23)
    held = {r["key"]: (r["value"], r["at"]) for r in page("mixplus")["records"]["all"]}
    for k in ("wind", "solar"):
        print(k, "| highest hour, page", held[f"{k}_hour_max"], "SPP", o.sort(k, descending=True).select("t", k).row(0),
              "| highest day, page", held[f"{k}_day_max"], "SPP", days.sort(k, descending=True).select("day", k).row(0))
    print("SPP's own solar on 4 June 2026:", days.filter(pl.col("day") == dt.date(2026, 6, 4))["solar"].to_list(), "17 June 2025:", days.filter(pl.col("day") == dt.date(2025, 6, 17))["solar"].to_list())
    e = eia(2019)
    print("EIA to today: highest hour of wind", e.sort("wind", descending=True, nulls_last=True).select("t", "wind").row(0), "of solar", e.sort("solar", descending=True, nulls_last=True).select("t", "solar").row(0))
    b = spp().filter(pl.col("t").dt.date() == dt.date(2026, 12, 21))["battery"]
    print("batteries on 21 December, SPP, MWh out", round(b.clip(lower_bound=0).sum()), "in", round(-b.clip(upper_bound=0).sum()), "| EIA's lowest hour ever", e["battery"].min())


def forecast():
    e = eia(2024).drop_nulls(["forecast", "demand"]).filter(pl.col("demand") > 0)
    g = e.group_by("month").agg((100 * pl.col("forecast").sum() / pl.col("demand").sum()).round(1).alias("filed_pct_of_demand"),
                                (100 * (pl.col("forecast") - pl.col("demand")).abs() / pl.col("demand")).mean().round(1).alias("error")).sort("month")
    print(*[f"{m} {a} {b}" for m, a, b in g.rows()], sep="\n")
    f = pl.scan_csv(DATA / "output/spp_mtlf_hourly.csv", comment_prefix="#", infer_schema_length=0).filter(
        (pl.col("entity") == "spp:SPP") & pl.col("ts_utc").str.starts_with("2026-12-24T01")).select("variable", "ts_utc", "value", "vintage").collect()
    print("SPP's own forecast and load, hour starting 24 December 01:00 UTC:", f.rows()[:6])


def west():
    d = eia(2026, ("SWPP", "SWPW")).filter(pl.col("t") >= dt.datetime(2026, 4, 1, 5))
    print(d.group_by("area").agg(pl.len(), pl.col("demand").mean().round(0), pl.col("made").mean().round(0), pl.col("wind").mean().round(0)).sort("area").rows())
    q = DATA / "output/spp_interconnection_queue.csv"
    print("waiting projects in Colorado, Wyoming and Montana:", pl.scan_csv(q, comment_prefix="#", infer_schema_length=0).filter(
        (pl.col("status") == "active") & pl.col("state").is_in(["CO", "WY", "MT"])).select(pl.len(), number("capacity_mw").sum()).collect().row(0))


if __name__ == "__main__":
    chosen = {f.__name__: f for f in (face, months, frozen, records, forecast, west)}
    for name in sys.argv[1:] or list(chosen):
        print(f"\n== {name}")
        chosen[name]()
