#!/usr/bin/env python3
"""Chain 1003, first helper, pages /explore/ercot-peak-premium and /prices/ercot:HB_HUBAVG: an own recount.
Nothing of the site's or of the builders' code is imported. ERCOT's rows only.

  prices_ercot.py cache     the 15-minute hub prices and the system load, into a small file of the scratch folder
  prices_ercot.py tables    every row of the two peak premium tables against the 15-minute prices
  prices_ercot.py page      every checked figure and every chart point of the saved explorer page
  prices_ercot.py hub       every figure of the saved hub page, from the two live-window tables
  prices_ercot.py inputs    the prices themselves: gaps, doubles, repeated days, the hub average against its four hubs
  prices_ercot.py words     the figures the page's sentences state, and what stands behind the comparison it opens on
"""
import csv
import re
import sys

import numpy as np
import pandas as pd
import polars as pl

OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
RUN = "C:/Users/Shared/Documents/erw-c1003/runs/c1003/"
CACHE = RUN + "tmp/prices_ercot/rt.parquet"
TZ = "America/Chicago"
HUB = "ercot:HB_HUBAVG"


def scan(table):
    return pl.scan_csv(OUT + table + ".csv", comment_prefix="#", infer_schema_length=0)


def cache():
    parts = []
    for t in ("ercot_all_hub_prices_history", "iso_rtm_hub_prices"):
        d = (scan(t).filter(pl.col("entity").str.starts_with("ercot:") & (pl.col("variable") == "spp_rtm"))
             .select("entity", "ts_utc", pl.col("value").cast(pl.Float64), pl.col("source")).collect(engine="streaming"))
        print(t, d.height, "rows", d["ts_utc"].min(), "to", d["ts_utc"].max(), d["source"].value_counts().rows())
        parts.append(d.with_columns(pl.lit(t).alias("table")))
    x = pl.concat(parts)
    k = x.group_by("entity", "ts_utc").agg(pl.col("value").n_unique().alias("prices"), pl.len().alias("n"))
    print("intervals held at two prices:", k.filter(pl.col("prices") > 1).height, "; held twice at one price:", k.filter(pl.col("n") > 1).height)
    x = x.unique(["entity", "ts_utc"], keep="first", maintain_order=True)
    load = (scan("ercot_zone_load_hourly").filter(pl.col("entity") == "ercot:system")
            .select(pl.col("ts_utc").str.slice(0, 13).alias("hour"), pl.col("value").cast(pl.Float64).alias("load")).collect(engine="streaming"))
    print("load hours", load.height, load["hour"].min(), load["hour"].max(), "doubled", load.height - load["hour"].n_unique())
    x = x.with_columns(pl.col("ts_utc").str.slice(0, 13).alias("hour")).join(load, on="hour", how="left").drop("hour")
    x.write_parquet(CACHE)


def prices():
    d = pd.read_parquet(CACHE)
    d["ts"] = pd.to_datetime(d["ts_utc"], utc=True)
    loc = d["ts"].dt.tz_convert(TZ)
    d["y"], d["m"], d["h"], d["wd"], d["date"] = loc.dt.year, loc.dt.month, loc.dt.hour, loc.dt.weekday, loc.dt.date
    d["naive"] = loc.dt.tz_localize(None)
    return d.sort_values(["entity", "ts"])


def stats(g):
    v, h = g["value"].to_numpy(), g["h"].to_numpy()
    masks = {"overnight": (h >= 21) | (h < 12), "midday": (h >= 12) & (h < 16), "peak": (h >= 16) & (h < 21), "all": h >= 0}
    r = {}
    for b, k in masks.items():
        s = np.sort(v[k])
        if not len(s):
            continue
        for name, p in (("min", 0), ("q1", .25), ("median", .5), ("q3", .75), ("max", 1)):
            i = (len(s) - 1) * p
            lo = int(np.floor(i))
            r[f"{b}_{name}"] = s[lo] + (i - lo) * (s[min(lo + 1, len(s) - 1)] - s[lo])
        r[f"{b}_mean"] = s.mean()
    s = np.sort(v)
    i = (len(s) - 1) * .999
    lo = int(np.floor(i))
    r["all_p999"] = s[lo] + (i - lo) * (s[min(lo + 1, len(s) - 1)] - s[lo])
    r["worst_interval_multiple"] = r["all_p999"] / r["all_median"]
    r["all_iqr"] = r["all_q3"] - r["all_q1"]
    if "peak_q3" in r:
        r["peak_iqr"] = r["peak_q3"] - r["peak_q1"]
    if "peak_median" in r and "midday_median" in r:
        r["peak_minus_midday_median"] = r["peak_median"] - r["midday_median"]
    r["n_scarcity"], r["n_negative"], r["n_intervals"] = (v >= 1000).sum(), (v <= 0).sum(), len(v)
    t = v[(g["wd"].to_numpy() < 5) & (h >= 6) & (h < 22)]
    if len(t):
        r["traded_mean"], r["traded_median"] = t.mean(), np.median(t)
    w = g["load"].to_numpy()
    ok = ~np.isnan(w)
    if ok.any():
        r["all_mean_load_weighted"], r["n_load_weighted"] = (v[ok] * w[ok]).sum() / w[ok].sum(), ok.sum()
    return r


def all_figures(d):
    out = {}
    last = d["naive"].max()
    for (e, y), g in d[d["y"] >= 2015].groupby(["entity", "y"]):
        for k, v in stats(g).items():
            out["annual", e, k, f"{y}-01-01"] = v
        cut = last.replace(year=y)
        for k, v in stats(g[g["naive"] <= cut]).items():
            out["annual", e, "ytd_" + k, f"{y}-01-01"] = v
        for m, gm in g.groupby("m"):
            for k, v in stats(gm).items():
                out["monthly", e, k, f"{y}-{m:02d}-01"] = v
    return out


def tables():
    mine = all_figures(prices())
    for t in ("annual", "monthly"):
        d = pd.read_csv(OUT + f"ercot_peak_premium_{t}.csv", comment="#", usecols=["entity", "variable", "ts_utc", "value"])
        held = {(t, r.entity, r.variable, r.ts_utc[:10]): r.value for r in d.itertuples()}
        own = {k: v for k, v in mine.items() if k[0] == t}
        bad = [(k, held[k], own[k]) for k in held if k not in own or abs(held[k] - own[k]) > 2e-6 * max(1, abs(held[k]))]
        print(t, len(held), "rows held,", len(own), "worked,", len(bad), "differ; worked and not held:", len(set(own) - set(held)))
        for b in bad[:20]:
            print("  ", b)


def page():
    mine = all_figures(prices())
    bad = n = 0
    for r in csv.DictReader(open(RUN + "pages/explore_ercot_peak_premium.checks.csv", encoding="utf8")):
        _, table, e, v, ts = r["check"].split("|")
        x = mine[table.rsplit("_", 1)[1], e, v, ts[:10]]
        n += 1
        if abs(float(r["raw"]) - x) > 1e-5 or abs(float(r["shown"].replace(",", "")) - x) > 0.0050001:
            bad += 1
            print("differs", r, x)
    print("checked figures", n, "differ", bad)
    f = open(RUN + "pages/explore_ercot_peak_premium.flight.txt", encoding="utf8").read()
    names = {"Peak-block IQR": ("annual", "peak_iqr"), "Peak minus midday median": ("annual", "peak_minus_midday_median"), "Median, all intervals": ("annual", "all_median"),
             "Peak median": ("monthly", "peak_median"), "Midday median": ("monthly", "midday_median"), "Overnight median": ("monthly", "overnight_median")}
    for label, (t, v) in names.items():
        m = re.search(re.escape(label) + r'","color":[^\[]*?"points":(\[\[.*?\]\])', f)
        pts = [[float(x) for x in p.split(",")] for p in m.group(1)[2:-2].split("],[")]
        off = []
        for ms, y in pts:
            day = str(pd.Timestamp(ms, unit="ms").date())
            if abs(y - mine[t, HUB, v, day]) > 1e-5:
                off.append((day, y, round(mine[t, HUB, v, day], 4)))
        print(f"chart line {label}: {len(pts)} points, differ: {off}")


def hub():
    since = "2026-11-25T21"
    def rows(t, v):
        d = (scan(t).filter((pl.col("entity") == HUB) & (pl.col("variable") == v) & (pl.col("ts_utc") >= since))
             .select("ts_utc", pl.col("value").cast(pl.Float64)).collect(engine="streaming").to_pandas().drop_duplicates("ts_utc").sort_values("ts_utc"))
        d["ts"] = pd.to_datetime(d["ts_utc"], utc=True)
        loc = d["ts"].dt.tz_convert(TZ)
        # Thanksgiving and Christmas Day are off-peak days of the traded block
        off = loc.dt.date.astype(str).isin(["2026-11-26", "2026-12-25"])
        d["on"] = (loc.dt.weekday < 5) & loc.dt.hour.between(6, 21) & ~off
        return d
    rt, da = rows("iso_rtm_hub_prices", "spp_rtm"), rows("iso_dam_hub_prices", "spp_dam")
    if da.empty:
        print(scan("iso_dam_hub_prices").filter(pl.col("entity") == HUB).select("variable").unique().collect())
    for n, d in (("real time", rt), ("day-ahead", da)):
        for part, g in (("all", d), ("on-peak", d[d["on"]]), ("off-peak", d[~d["on"]])):
            print(f"{n:10s} {part:9s} n {len(g)} min {g['value'].min():.2f} mean {g['value'].mean():.2f} median {g['value'].median():.2f} max {g['value'].max():.2f} {g['ts_utc'].min()} {g['ts_utc'].max()}")
    q = rt.groupby(rt["ts"].dt.floor("h"))["value"].agg(["mean", "count"])
    j = q[q["count"] == 4][["mean"]].join(da.set_index("ts")["value"], how="inner")
    x = j["mean"] - j["value"]
    print(f"real time less day-ahead: {len(x)} hours, min {x.min():.2f} mean {x.mean():.2f} max {x.max():.2f}")


def inputs():
    d = prices()
    for e, g in d.groupby("entity"):
        gap = g["ts"].diff().dropna()
        n = g.groupby("date").size()
        odd = n[~n.isin([96])]
        w = g[g["y"] >= 2015].pivot_table(index="date", columns=g["naive"].dt.strftime("%H:%M"), values="value", aggfunc="first")
        same = (w.diff().abs().sum(axis=1, min_count=90) == 0)
        run = (g["value"].diff() == 0).astype(int)
        longest = run.groupby((run == 0).cumsum()).sum().max()
        print(e, len(g), g["ts_utc"].iloc[0], g["ts_utc"].iloc[-1], "steps not 15 minutes:", int((gap != pd.Timedelta("15min")).sum()),
              "days of 92 / 100 / other:", int((odd == 92).sum()), int((odd == 100).sum()), int((~odd.isin([92, 100])).sum()),
              "days equal to the day before:", list(same[same].index), "longest run of one price:", int(longest) + 1)
    w = d.pivot(index="ts", columns="entity", values="value")
    four = w[["ercot:HB_NORTH", "ercot:HB_SOUTH", "ercot:HB_WEST", "ercot:HB_HOUSTON"]].mean(axis=1)
    x = (w[HUB] - four).abs()
    print("hub average less the mean of the four hubs: largest", round(x.max(), 3), "at", x.idxmax(), "; over 0.02:", int((x > 0.02).sum()), "of", len(x))


def words():
    d = prices()
    a = d[d["entity"] == HUB]
    f = {y: stats(g) for y, g in a[a["y"] >= 2015].groupby("y")}
    print("year  all_med all_mean loadw  peak_med mid_med premium | peak_mean mid_mean gap | peak_iqr mid_iqr | n>=1000 n<=0 n   max")
    for y, r in f.items():
        print(y, *(f"{x:9.2f}" for x in (r["all_median"], r["all_mean"], r.get("all_mean_load_weighted", np.nan), r["peak_median"], r["midday_median"], r["peak_minus_midday_median"],
                                          r["peak_mean"], r["midday_mean"], r["peak_mean"] - r["midday_mean"], r["peak_iqr"], r["midday_q3"] - r["midday_q1"], r["n_scarcity"], r["n_negative"], r["n_intervals"], r["all_max"])))
    feb = a[(a["y"] == 2021) & (a["naive"] >= "2021-02-15") & (a["naive"] < "2021-02-20")]
    y21 = a[a["y"] == 2021]
    print("2021: the mean without 15 to 19 February", round(y21[~y21.index.isin(feb.index)]["value"].mean(), 2), "; >=1000 in those days", int((feb["value"] >= 1000).sum()))
    cut = a["naive"].max()
    print("the same days of each year, to", cut)
    for y, g in a[a["y"] >= 2015].groupby("y"):
        r = stats(g[g["naive"] <= cut.replace(year=y)])
        print("  ", y, {k: round(r[k], 2) for k in ("peak_iqr", "peak_minus_midday_median", "all_median")})
    print("around 5 December 2025 (ERCOT's new real-time market):")
    for n, s, e in (("5 Dec 2024 to 4 Dec 2025", "2024-12-05", "2025-12-05"), ("5 Dec 2025 to 4 Dec 2026", "2025-12-05", "2026-12-05")):
        r = stats(a[(a["naive"] >= s) & (a["naive"] < e)])
        print("  ", n, {k: round(float(r[k]), 2) for k in ("all_median", "all_mean", "all_p999", "peak_iqr", "peak_minus_midday_median", "n_scarcity", "n_negative")})
    print("premium with the blocks an hour or two later, medians, midday 12 to 16:")
    for y in (2015, 2025, 2026):
        g = a[a["y"] == y]
        md = g.groupby("h")["value"].median()
        print("  ", y, "median by hour", {int(h): round(v, 1) for h, v in md.items()})
    summer = a[a["m"].isin([6, 7, 8, 9])]
    for y in (2015, 2025):
        g = summer[summer["y"] == y]
        r = stats(g)
        print("   June to September", y, {k: round(r[k], 2) for k in ("peak_iqr", "peak_minus_midday_median")})


if __name__ == "__main__":
    {"cache": cache, "tables": tables, "page": page, "hub": hub, "inputs": inputs, "words": words}[sys.argv[1]]()
