"""Chain 1003, page /demand (as metered): own recount from EIA's six-month files (eia930_ba_demand_hourly, eia930_region_hourly),
another route than the page's (the per-area workbooks). Prints agreement; prints no figure of an operator's own held table.
    python docs/state/c1003/code/demand.py            (after the extract below has been cached in runs/c1003/tmp/demand)
"""
import json, os, sys, time
import numpy as np, pandas as pd, polars as pl
O = "C:/Users/Shared/Documents/erw/warehouse/output/"
T = "runs/c1003/tmp/demand/"
TZ = dict(ERCO="America/Chicago", CISO="America/Los_Angeles", PJM="America/New_York", MISO="America/Chicago", SWPP="America/Chicago", NYIS="America/New_York", ISNE="America/New_York", US48="America/New_York")


def extract():
    f = T + "ba.parquet"
    if not os.path.exists(f):
        s = pl.scan_csv(O + "eia930_ba_demand_hourly.csv", comment_prefix="#", infer_schema_length=0).filter(pl.col("variable") == "demand_mw")
        num = lambda c, n: pl.col(c).cast(pl.Float64, strict=False).alias(n)
        s.select("ba", "ts_utc", num("value", "value"), num("x_value_reported", "rep"), num("x_value_adjusted", "adj"), "x_basis").collect(engine="streaming").write_parquet(f)
    f2 = T + "region.parquet"
    if not os.path.exists(f2):
        s = pl.scan_csv(O + "eia930_region_hourly.csv", comment_prefix="#", infer_schema_length=0)
        print(s.collect_schema().names())
        s.filter(pl.col("variable") == "demand_mw").select("entity", "ts_utc", pl.col("value").cast(pl.Float64, strict=False)).collect(engine="streaming").write_parquet(f2)


def hours(area):
    if area == "US48":
        d = pl.read_parquet(T + "region.parquet").filter(pl.col("entity").str.to_lowercase().str.ends_with("us48")).to_pandas()
    else:
        d = pl.read_parquet(T + "ba.parquet").filter(pl.col("ba") == area.lower()).to_pandas()
    s = pd.Series(d["value"].values, index=pd.to_datetime(d["ts_utc"], utc=True)).sort_index()
    assert s.index.is_unique, area
    s = s.reindex(pd.date_range(s.index.min(), s.index.max(), freq="h"))
    if area == "CISO":   # EIA's late hours, set back one
        a, b = pd.Timestamp("2023-10-31T23:00Z"), pd.Timestamp("2025-12-02T23:00Z")
        # hours stamped after a up to b belong one hour earlier; the hour emptied at b stays blank
        late = s[(s.index > a) & (s.index <= b)]; s = s.copy(); s[late.index] = np.nan
        s[late.index[1:] - pd.Timedelta(hours=1)] = late.values[1:]
    return s


def screen(s):
    v = s.where(s > 0)
    around = pd.concat([v.shift(k) for k in (-2, -1, 1, 2)], axis=1).median(axis=1, skipna=True)
    ok = v.notna() & ((v / around - 1).abs() <= .25)
    return v.where(ok), int((s <= 0).sum()), int((v.notna() & ~ok).sum())


def main():
    extract()
    J = json.load(open("site/data/demand_growth.json", encoding="utf8"))
    print("file: built", J["built"], "through", J["ytd_through"])
    tot = same = 0
    for a, tz in TZ.items():
        s = hours(a); u, neg, jump = screen(s)
        loc = u.index.tz_convert(tz)
        x = pd.DataFrame(dict(v=u.values, y=loc.year, m=loc.month, h=loc.hour), index=u.index)
        x = x[(x.y >= 2019) & (x.y <= 2026)]
        mine, at = {}, {}
        for y, g in x.groupby("y"):
            r = {}; w = g[g.m <= 11]
            if y < 2026:
                r["avg_demand_mw"] = g.v.mean(); r["hours_used"] = g.v.count(); r["hours_in_year"] = len(g)
                if a != "US48": r["peak_demand_mw"] = g.v.max(); at[(y, "peak_demand_mw")] = g.v.idxmax()
                for (m, h), c in g.groupby(["m", "h"]).v: r[f"avg_demand_mw_m{m:02d}_h{h:02d}"] = c.mean()
                for h, c in g.groupby("h").v: r[f"avg_demand_mw_h{h:02d}"] = c.mean()
            for m, c in (g if y < 2026 else w).groupby("m").v: r[f"avg_demand_mw_m{m:02d}"] = c.mean()
            r["ytd_avg_demand_mw"] = w.v.mean(); r["ytd_hours_used"] = w.v.count()
            if a != "US48": r["ytd_peak_demand_mw"] = w.v.max(); at[(y, "ytd_peak_demand_mw")] = w.v.idxmax()
            mine[y] = r
        G = lambda y, k: 100 * (mine[y][k] / mine[2019][k] - 1)
        for y in range(2020, 2027):
            if y < 2026:
                mine[y]["avg_demand_growth_since_2019_pct"] = G(y, "avg_demand_mw"); mine[y]["avg_demand_growth_yoy_pct"] = 100 * (mine[y]["avg_demand_mw"] / mine[y - 1]["avg_demand_mw"] - 1)
                if a != "US48": mine[y]["peak_demand_growth_since_2019_pct"] = G(y, "peak_demand_mw")
            mine[y]["ytd_avg_demand_growth_since_2019_pct"] = G(y, "ytd_avg_demand_mw")
            if a != "US48": mine[y]["ytd_peak_demand_growth_since_2019_pct"] = G(y, "ytd_peak_demand_mw")
        for k in [k for k in mine[2025] if k.startswith("avg_demand_mw_")]:
            mine[2025]["growth_pct_" + k[14:]] = G(2025, k); mine[2025]["growth_mw_" + k[14:]] = mine[2025][k] - mine[2019][k]
        n = ok = 0; bad = []
        for y, r in J["areas"][a]["years"].items():
            for k, v in r.items():
                if k in mine[int(y)]:
                    n += 1; m = mine[int(y)][k]; tol = .02 if "pct" in k else max(.15, 0)
                    if abs(m - v) <= tol: ok += 1
                    else: bad.append((y, k, v, round(float(m), 2)))
        atb = [(k, str(t), J["areas"][a]["at"][str(k[0])].get(k[1])) for k, t in at.items() if J["areas"][a]["at"][str(k[0])].get(k[1]) and pd.Timestamp(J["areas"][a]["at"][str(k[0])][k[1]]) != t]
        tot += n; same += ok
        print(f"\n{a}: {ok} of {n} agree; screened {neg} not positive, {jump} jumps (all years); peak hours differing: {atb}")
        big = [b for b in bad if "_h" not in b[1] or "hours" in b[1]]
        for b in big[:24]: print("   ", b)
        c = [abs(b[3] / b[2] - 1) * 100 for b in bad if "_h" in b[1] and "pct" not in b[1] and "growth" not in b[1] and "hours" not in b[1]]
        if c: print("    cells/hours differing:", len(c), "largest percent", round(max(c), 2))
        for y in (2019, 2025, 2026): print("    ", y, {k: round(float(v), 2) for k, v in mine[y].items() if k[:3] in ("avg", "pea", "ytd") and "_mw_" not in k})
    print("\nTOTAL", same, "of", tot)


if __name__ == "__main__":
    main()
