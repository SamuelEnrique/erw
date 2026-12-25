#!/usr/bin/env python3
"""Chain 1003, first helper, page /prices (its two tabs) and /prices/compare: an own recount from the warehouse tables.
Nothing of the site's or of the builders' code is imported. Rows of held grids are never read.

  prices.py compare       every figure of the comparison page (both periods, both markets), from the hub and zone tables
  prices.py november      the same figures for the twelve months and the month to November 2026 (what a newer build would say)
  prices.py premium       every figure the ERCOT tab draws: medians, quartiles, tails, counts, by hub, year and month
  prices.py quality       the inputs: hours missing or doubled, repeated days, the two tables that hold a row against each other
"""
import json
import sys

import numpy as np
import pandas as pd
import polars as pl

OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
REPO = "C:/Users/Shared/Documents/erw-c1003/"
TZ = {"caiso": "America/Los_Angeles", "ercot": "America/Chicago", "spp": "America/Chicago"}
DAM, RTM = ["lmp_dam", "spp_dam"], ["lmp_rtm_15m_mean", "spp_rtm"]
# a row held in two tables is read from the first
ORDER = ["iso_hub_prices_history", "ercot_all_hub_prices_history", "ercot_zone_prices_history", "iso_dam_hub_prices", "iso_rtm_hub_prices"]


def rows(table, since, until, variables=None, entity=None):
    q = pl.scan_csv(OUT + table + ".csv", comment_prefix="#", infer_schema_length=0)
    q = q.filter(pl.col("entity").str.contains("^(caiso|ercot|spp):") & (pl.col("ts_utc") >= since) & (pl.col("ts_utc") < until))
    if variables:
        q = q.filter(pl.col("variable").is_in(variables))
    if entity:
        q = q.filter(pl.col("entity") == entity)
    d = q.select("entity", "variable", "ts_utc", "value").collect(engine="streaming").to_pandas()
    d["value"] = pd.to_numeric(d["value"], errors="coerce")
    return d


def all_prices(since="2025-10-31", until="2026-12-03"):
    parts = []
    for t in ORDER:
        d = rows(t, since, until, DAM + RTM)
        d["table"] = t
        parts.append(d)
    x = pd.concat(parts)
    x["side"] = np.where(x["variable"].isin(DAM), "dam", "rtm")
    x["ts"] = pd.to_datetime(x["ts_utc"], utc=True)
    return x


def hour_series(d, side):
    s = pd.Series(d["value"].values, index=pd.DatetimeIndex(d["ts"])).sort_index()
    if side == "dam":
        return s
    q = s.groupby(s.index.floor("h")).agg(["sum", "count"])
    q = q[q["count"] == 4]
    return (q["sum"] / 4).round(9)


def figures(x, start, stop):
    out = {}
    first = x.drop_duplicates(["entity", "side", "ts"], keep="first")
    for (ent, side), d in first.groupby(["entity", "side"]):
        tz = TZ[ent.split(":")[0]]
        h = hour_series(d, side)
        a, b = pd.Timestamp(start, tz=tz), pd.Timestamp(stop, tz=tz)
        due = int((b - a).total_seconds() // 3600)
        h = h[(h.index >= a) & (h.index < b)].dropna()
        loc = h.index.tz_convert(tz)
        shape = np.sort(h.groupby(loc.hour).mean().values)
        out[ent, side] = dict(hours_held=len(h), hours_in_window=due)
        if len(h) < 0.95 * due:
            continue
        days = {}
        for t, v in zip(loc, h.values):
            days.setdefault(t.date(), []).append(v)
        full = [sorted(v) for k, v in days.items() if len(v) == (pd.Timestamp(k + pd.Timedelta(days=1), tz=tz) - pd.Timestamp(k, tz=tz)).total_seconds() / 3600]
        out[ent, side].update(avg_price=h.mean(), negative_hours_share_pct=100 * (h < 0).mean(), above_200_hours_share_pct=100 * (h > 200).mean(),
                              day_spread_top4_bottom4=shape[-4:].mean() - shape[:4].mean(),
                              daily_spread_mean_top4_bottom4=float(np.mean([np.mean(v[-4:]) - np.mean(v[:4]) for v in full])), daily_spread_days=len(full))
    return out


def carbon(start, stop):
    q = pl.scan_csv(OUT + "carbon_intensity_daily.csv", comment_prefix="#", infer_schema_length=0)
    q = q.filter(pl.col("entity").is_in(["eia930:CISO", "eia930:ERCO", "eia930:SWPP"]) & (pl.col("variable") == "intensity_generation")
                 & (pl.col("ts_utc") >= start) & (pl.col("ts_utc") < stop)).select("entity", "ts_utc", "value").collect().to_pandas()
    q["value"] = q["value"].astype(float)
    return q


def compare():
    page = json.load(open(REPO + "site/data/price_compare.json", encoding="utf8"))
    x = all_prices()
    n = bad = 0
    for w, (a, b) in {"year": ("2025-11-01", "2026-11-01"), "month": ("2026-10-01", "2026-11-01")}.items():
        mine = figures(x, a, b)
        for r in page[w]:
            for side in ("dam", "rtm"):
                m = mine.get((r["entity"], side))
                if m is None:
                    continue
                for k, v in m.items():
                    got = r.get(f"{side}_{k}")
                    if got is None:
                        if "avg_price" in m:
                            print("page has none:", w, r["entity"], side, k, v)
                        continue
                    n += 1
                    if abs(got - v) > 0.00501:
                        bad += 1
                        print("differs:", w, r["entity"], side, k, "page", got, "mine", round(v, 4))
        c = carbon(a, b)
        for e, g in c.groupby("entity"):
            print(w, e, "carbon, mean of days", round(g["value"].mean(), 2), "days", len(g))
    print(n, "figures compared,", bad, "differ")


def november():
    x = all_prices()
    for name, (a, b) in {"twelve months to November": ("2025-12-01", "2026-12-01"), "November": ("2026-11-01", "2026-12-01")}.items():
        print("==", name)
        for (e, side), m in figures(x, a, b).items():
            print(f"{e:28s} {side}", {k: round(v, 2) for k, v in m.items()})


BLOCK = {"overnight": lambda h: (h >= 21) | (h < 12), "midday": lambda h: (h >= 12) & (h < 16), "peak": lambda h: (h >= 16) & (h < 21)}


def stats(v, h):
    r = {}
    for b, f in list(BLOCK.items()) + [("all", lambda h: h >= 0)]:
        s = v[f(h)]
        if not len(s):
            continue
        q1, q2, q3 = np.percentile(s, [25, 50, 75])
        r.update({f"{b}_min": s.min(), f"{b}_q1": q1, f"{b}_median": q2, f"{b}_q3": q3, f"{b}_max": s.max(), f"{b}_iqr": q3 - q1})
    r["all_p999"] = np.percentile(v, 99.9)
    r["worst_interval_multiple"] = r["all_p999"] / r["all_median"]
    if "peak_median" in r and "midday_median" in r:
        r["peak_minus_midday_median"] = r["peak_median"] - r["midday_median"]
    r["n_scarcity"], r["n_negative"], r["n_intervals"] = (v >= 1000).sum(), (v <= 0).sum(), len(v)
    return r


def table_wide(name):
    d = pl.scan_csv(OUT + name + ".csv", comment_prefix="#", infer_schema_length=0).select("entity", "variable", "ts_utc", "value").collect().to_pandas()
    d["value"] = d["value"].astype(float)
    return d.set_index(["entity", "variable", "ts_utc"])["value"]


def premium():
    ann, mon = table_wide("ercot_peak_premium_annual"), table_wide("ercot_peak_premium_monthly")
    n = bad = 0
    for hub in ["HB_BUSAVG", "HB_HOUSTON", "HB_HUBAVG", "HB_NORTH", "HB_SOUTH", "HB_WEST"]:
        e = "ercot:" + hub
        a = rows("ercot_all_hub_prices_history", "2015-01-01", "2027-01-01", ["spp_rtm"], e)
        b = rows("iso_rtm_hub_prices", "2026-08-01", "2027-01-01", ["spp_rtm"], e)
        d = pd.concat([a, b]).drop_duplicates("ts_utc", keep="first")
        t = pd.DatetimeIndex(pd.to_datetime(d["ts_utc"], utc=True)).tz_convert("America/Chicago")
        v, h, y, m = d["value"].values, t.hour.values, t.year.values, t.month.values
        for per, tab in (("Y", ann), ("M", mon)):
            keys = sorted(set(y)) if per == "Y" else sorted(set(zip(y, m)))
            for k in keys:
                mask = (y == k) if per == "Y" else ((y == k[0]) & (m == k[1]))
                ts = f"{k}-01-01T00:00:00Z" if per == "Y" else f"{k[0]}-{k[1]:02d}-01T00:00:00Z"
                r = stats(v[mask], h[mask])
                if hub == "HB_HUBAVG" and per == "Y":
                    print(ts[:4], {q: round(float(r[q]), 2) for q in ("all_median", "peak_median", "midday_median", "overnight_median", "peak_iqr", "n_negative", "n_scarcity", "n_intervals")},
                          "mean", round(float(v[mask].mean()), 2))
                for q, val in r.items():
                    got = tab.get((e, q, ts))
                    if got is None:
                        continue
                    n += 1
                    if abs(got - val) > max(0.0051, 1e-6 * abs(val)):
                        bad += 1
                        if bad < 25:
                            print("differs:", per, e, ts, q, "table", got, "mine", round(float(val), 4))
    print(n, "figures compared,", bad, "differ")


def quality():
    x = all_prices("2025-10-31", "2026-12-27")
    # the same hour in two tables
    p = x.pivot_table(index=["entity", "side", "ts"], columns="table", values="value", aggfunc="first")
    for i, a in enumerate(ORDER):
        for b in ORDER[i + 1:]:
            if a in p and b in p:
                both = p[[a, b]].dropna()
                if len(both):
                    d = (both[a] - both[b]).abs()
                    far = both[d > 0.01]
                    print(f"{a} against {b}: {len(both):,} rows in both, {len(far)} apart by more than a cent, largest {d.max():.2f}")
                    if len(far):
                        print(far.groupby(level=[0, 1]).size().to_string())
                        print("   days:", sorted({str(t)[:10] for t in far.index.get_level_values(2)})[:20])
    dup = x.duplicated(["entity", "side", "ts", "table"]).sum()
    print("rows held twice in one table:", dup)
    f = x.drop_duplicates(["entity", "side", "ts"], keep="first")
    for (e, side), d in f.groupby(["entity", "side"]):
        tz = TZ[e.split(":")[0]]
        h = hour_series(d, side)
        full = pd.date_range(pd.Timestamp("2025-11-01", tz=tz), pd.Timestamp("2026-12-25", tz=tz), freq="h", inclusive="left").tz_convert("UTC")
        gone = full.difference(h.index)
        g = pd.Series(1, index=gone).groupby(gone.tz_convert(tz).date).sum() if len(gone) else {}
        loc = h.index.tz_convert(tz)
        days = {k: tuple(v.values) for k, v in h.groupby(loc.date)}
        same = [str(k) for k in days if len(days[k]) >= 23 and days.get(k - pd.Timedelta(days=1).to_pytimedelta()) == days[k]]
        run = (h.diff() == 0).astype(int)
        longest = run.groupby((run == 0).cumsum()).sum().max()
        print(f"{e:28s} {side} last {h.index.max()} hours missing: {dict((str(k), int(v)) for k, v in dict(g).items())} days equal to the day before: {same} longest repeat {longest}")


if __name__ == "__main__":
    {"compare": compare, "november": november, "premium": premium, "quality": quality}[sys.argv[1]]()
