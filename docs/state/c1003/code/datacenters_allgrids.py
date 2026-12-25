#!/usr/bin/env python3
"""Chain 1003, first helper, page datacenters_allgrids: recount of /cost-of-power?view=grids and ?view=allgrids.
Own code; nothing imported from the site or the builders. Steps (argument): cache, grids, rows, queue, regions, misc.
Held grids (MISO, NYISO, ISO-NE, PJM prices) are compared and only "agrees" or a percent is printed."""
import os, sys, json, datetime as dt
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("POLARS_MAX_THREADS", "4")
import polars as pl
W = "C:/Users/Shared/Documents/erw/warehouse/output/"
R = "C:/Users/Shared/Documents/erw-c1003/"
T = R + "runs/c1003/tmp/datacenters_allgrids/"
TZ = {"ercot": "America/Chicago", "caiso": "America/Los_Angeles", "spp": "America/Chicago"}
sys.stdout.reconfigure(encoding="utf-8")

def scan(t):
    return pl.scan_csv(W + t + ".csv", comment_prefix="#", infer_schema_length=0)

def cache():
    """15-minute or hourly prices to one hourly mean per hub (only hours with every interval), from September 2025 less a year."""
    parts = []
    for t in ("ercot_all_hub_prices_history", "ercot_zone_prices_history", "iso_hub_prices_history", "iso_zone_prices_history", "iso_rtm_hub_prices", "iso_dam_hub_prices"):
        if not os.path.exists(W + t + ".csv"): print("no table", t); continue
        lo = "2018-06-30" if t == "ercot_all_hub_prices_history" else "2024-12-01"
        d = (scan(t).filter((pl.col("ts_utc") >= lo) & (pl.col("entity").str.split(":").list.first().is_in(["ercot", "caiso", "spp"])))
             .select("entity", "variable", "ts_utc", "value", "freq", "market").collect(engine="streaming"))
        if t == "ercot_all_hub_prices_history": d = d.filter((pl.col("entity") == "ercot:HB_HUBAVG") | (pl.col("ts_utc") >= "2024-12-01"))
        print(t, d.height, d["market"].unique().to_list(), d["variable"].unique().to_list(), d["freq"].unique().to_list())
        parts.append(d.with_columns(src=pl.lit(t)))
    d = pl.concat(parts).with_columns(pl.col("value").cast(pl.Float64), pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ"))
    # the same interval in two tables: the values must agree
    g = d.group_by("entity", "market", "ts_utc").agg(pl.col("value").min().alias("lo"), pl.col("value").max().alias("hi"), pl.col("value").last(), pl.len().alias("n"), pl.col("freq").last())
    print("intervals in two tables that differ by over 0.01:", g.filter(pl.col("hi") - pl.col("lo") > 0.01).group_by("entity", "market").len().sort("len", descending=True).head(12).rows())
    h = (g.with_columns(h=pl.col("ts_utc").dt.truncate("1h")).group_by("entity", "market", "h").agg(pl.col("value").mean().alias("p"), pl.len().alias("k"), pl.col("freq").last()))
    h = h.filter(pl.col("k") == pl.when(pl.col("freq") == "PT15M").then(4).otherwise(1))
    h.write_parquet(T + "hourly.parquet"); print(h.height)
    print(h.group_by("entity", "market").agg(pl.col("h").min().alias("a"), pl.col("h").max().alias("b"), pl.len()).sort("entity", "market"))

RAW = "C:/Users/Shared/Documents/erw/warehouse/raw/eia930_emissions/20261222T200115Z/"
HUB = {"ercot": ("ercot:HB_HUBAVG", "erco"), "caiso": ("caiso:TH_SP15_GEN-APND", "ciso"), "spp": ("spp:SPPNORTH_HUB", "swpp")}
def hourly(ent, market):
    iso = ent.split(":")[0]
    d = pl.read_parquet(T + "hourly.parquet").filter((pl.col("entity") == ent) & (pl.col("market") == f"{iso}_{market}")).sort("h")
    return d.with_columns(l=pl.col("h").dt.replace_time_zone("UTC").dt.convert_time_zone(TZ[iso])).with_columns(m=pl.col("l").dt.strftime("%Y-%m"), hod=pl.col("l").dt.hour())

def grids():
    """view=grids: the ranked month, ERCOT's months, the heat maps, cost against carbon, the calculator."""
    page = scan("cost_of_power_monthly").select("entity", "variable", "ts_utc", "value").collect().with_columns(pl.col("value").cast(pl.Float64), m=pl.col("ts_utc").str.slice(0, 7))
    prof = scan("cost_of_power_hourly_profile").select("entity", "variable", "ts_utc", "value").collect().with_columns(pl.col("value").cast(pl.Float64), m=pl.col("ts_utc").str.slice(0, 7))
    carb = scan("cost_of_power_carbon").select("entity", "variable", "ts_utc", "value").collect().with_columns(pl.col("value").cast(pl.Float64), m=pl.col("ts_utc").str.slice(0, 7))
    for iso, (ent, ba) in HUB.items():
        e = pl.read_csv(RAW + ba + "_hours.csv", comment_prefix="#", infer_schema_length=0).with_columns(h=pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ"), d=pl.col("demand_mwh").cast(pl.Float64), g=pl.col("net_generation_mwh").cast(pl.Float64), c=pl.col("co2_emissions_generated").cast(pl.Float64))
        for mk in ("rtm", "dam"):
            p = hourly(ent, mk); j = p.join(e, on="h", how="left"); k = {"rtm": "rt", "dam": "da"}[mk]
            sm = j.group_by("m").agg(pl.col("p").mean().alias("simple_mean"), pl.len().cast(pl.Float64).alias("hours"))
            lw = j.drop_nulls("d").group_by("m").agg(((pl.col("p") * pl.col("d")).sum() / pl.col("d").sum()).alias("load_weighted"), pl.len().cast(pl.Float64).alias("load_hours"), pl.col("p").mean().alias("sml"))
            mine = sm.join(lw, on="m", how="left").with_columns(shape_premium=pl.col("load_weighted") - pl.col("sml"))
            for v in ("load_weighted", "simple_mean", "shape_premium", "hours", "load_hours"):
                x = page.filter((pl.col("entity") == ent) & (pl.col("variable") == f"{k}_{v}")).join(mine.select("m", pl.col(v).alias("mine")), on="m", how="inner").drop_nulls("mine")
                bad = x.filter((pl.col("value") - pl.col("mine")).abs() > 0.006)
                print(iso, k, v, "months", x.height, "differ", bad.height, bad.select("m", "value", "mine").rows()[:5])
            if mk == "rtm":
                pr = p.group_by("m", "hod").agg(pl.col("p").mean().alias("mine"), pl.len().alias("n")).with_columns(variable=pl.format("rt_mean_h{}", pl.col("hod").cast(pl.String).str.zfill(2)))
                x = prof.filter(pl.col("entity") == ent).join(pr, on=["m", "variable"], how="inner")
                bad = x.filter((pl.col("value") - pl.col("mine")).abs() > 0.006)
                print(iso, "heat cells", x.height, "differ", bad.height, bad.select("m", "variable", "value", "mine", "n").rows()[:8])
                days = prof.filter((pl.col("entity") == ent) & pl.col("variable").str.starts_with("rt_days")).group_by("m").agg(pl.col("value").min().alias("mind"), pl.col("value").max().alias("maxd")).sort("m")
                print(iso, "days in heat map by month", days.rows())
                last = pr.filter(pl.col("m") == "2026-12").sort("mine"); print(iso, "2026-12 cheapest/dearest", last.head(2).rows(), last.tail(2).rows())
                for m in ("2026-09", "2026-10", "2026-11", "2026-12"):
                    print(iso, m, "price hours", p.filter(pl.col("m") == m).height, "with demand", j.filter(pl.col("m") == m).drop_nulls("d").height, "last hour", p.filter(pl.col("m") == m)["l"].max())
                # calculator, September: the cheapest 80 percent by hour of day
                s = pr.filter(pl.col("m") == "2026-09").sort("mine"); tot = s["n"].sum(); need = 0.8 * tot; got = cost = 0
                for r in s.rows(named=True):
                    t = min(r["n"], need - got); got += t; cost += t * r["mine"]
                    if got >= need - 1e-9: break
                f = p.filter(pl.col("m") == "2026-09")["p"].mean()
                print(iso, "calculator: flat", round(f, 4), round(194400 * f), "cheapest 80%", round(cost / got, 4), round(155520 * cost / got))
                # carbon, December, over hours with price and demand
                q = j.filter(pl.col("m") == "2026-12").drop_nulls("d"); q2 = q.drop_nulls("c").drop_nulls("g")
                print(iso, "carbon 2026-12: hours", q.height, q2.height, "intensity EIA over EIA generation", round(q2["c"].sum() * 1000 / q2["g"].sum(), 2), "load-weighted", round((q["p"] * q["d"]).sum() / q["d"].sum(), 2),
                      "page", carb.filter((pl.col("entity") == ent) & (pl.col("m") == "2026-12")).select("variable", "value").rows())
    e = page.filter((pl.col("entity") == "ercot:HB_HUBAVG") & (pl.col("variable") == "rt_load_weighted")).sort("value", descending=True)
    print(e.head(3).select("m", "value").rows(), "months", e.height, e["m"].min(), e["m"].max())


def rows():
    """view=allgrids, hubs and zones: twelve whole local months of flat-load price, day-ahead and real time; against the page's text."""
    import re
    txt = open(R + "runs/c1003/pages/cost_of_power_view_allgrids.txt", encoding="utf8").read()
    cells = re.findall(r"^(CAISO|ERCOT|SPP) (\S+)[^\n]*\((?:hub|load zone)\)\n([\d.,]+)\nDay-ahead, a flat load, (\w+ \d+) to (\w+ \d+), ([\d,]+) hours held: USD ([\d.]+) per MWh\. The last whole month, (\w+ \d+): USD ([\d.]+)\. The last whole year, 2025: USD ([\d.]+)\.[^\n]*\n([\d.,]+)\nReal time, a flat load, (\w+ \d+) to (\w+ \d+), ([\d,]+) hours held: USD ([\d.]+) per MWh\. The last whole month, (\w+ \d+): USD ([\d.]+)\. The last whole year, 2025: USD (\d+\.\d+)", txt, re.M)
    print("rows with both prices on the page", len(cells))
    mon = lambda s: dt.datetime.strptime(s, "%B %Y").strftime("%Y-%m")
    allh = pl.read_parquet(T + "hourly.parquet")
    for c in cells:
        iso, node = c[0].lower(), c[1].rstrip(",")
        out = []
        for mk, a, b, n, v, lm, lmv, y in (("dam", c[3], c[4], c[5], c[6], c[7], c[8], c[9]), ("rtm", c[11], c[12], c[13], c[14], c[15], c[16], c[17])):
            p = hourly(f"{iso}:{node}", mk)
            w = p.filter((pl.col("m") >= mon(a)) & (pl.col("m") <= mon(b)))
            f = p.filter((pl.col("m") >= "2025-12") & (pl.col("m") <= "2026-11"))
            q = p.filter(pl.col("m") == mon(lm))["p"].mean(); yy = p.filter(pl.col("m").str.starts_with("2025"))["p"].mean()
            ok = [abs(w["p"].mean() - float(v)) < 0.0101, abs(q - float(lmv)) < 0.0101, abs(yy - float(y)) < 0.0101, w.height == int(n.replace(",", ""))]
            out.append((mk, a, b, n, v, round(w["p"].mean(), 3), w.height, "last", lmv, round(q, 3), "2025", y, round(yy, 3), "ALL" if all(ok) else ok, "Dec-Nov", round(f["p"].mean(), 3), f.height))
        print(node, *out, sep="\n    ")

def missing():
    """Days with no whole real-time or day-ahead price, December 2025 on; and a day equal to the one before."""
    for ent in ("ercot:HB_HUBAVG", "ercot:LZ_NORTH", "caiso:TH_SP15_GEN-APND", "caiso:TH_NP15_GEN-APND", "spp:SPPNORTH_HUB", "spp:SPPSOUTH_HUB"):
        for mk in ("rtm", "dam"):
            p = hourly(ent, mk).with_columns(d=pl.col("l").dt.date()).filter(pl.col("d") >= dt.date(2025, 12, 1))
            g = p.group_by("d").agg(pl.len().alias("n"), pl.col("p").alias("v")).sort("d")
            have = dict(zip(g["d"], g["n"])); days = [dt.date(2025, 12, 1) + dt.timedelta(i) for i in range(390)]
            miss = [str(d) for d in days if have.get(d, 0) < 23 and d <= g["d"].max()]
            v = dict(zip(g["d"], g["v"].to_list())); rep = [str(d) for d in v if v.get(d - dt.timedelta(1)) == v[d]]
            print(ent, mk, "last", g["d"].max(), "short or missing days", len(miss), miss[:14], "repeated days", rep)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
