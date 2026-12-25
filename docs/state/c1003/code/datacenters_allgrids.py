#!/usr/bin/env python3
"""Chain 1003, first helper, page datacenters_allgrids: recount of /cost-of-power?view=grids and ?view=allgrids.
Own code; nothing imported from the site or the builders. Steps (argument): cache, grids, december, rows, missing, queue, cache930, regions, nwcarbon, counts, forecast, misc, rest, publisher.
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


def queue():
    """Queues, durations, planned generation, capacity over peak, eGRID, utilities, 4CP: the inputs of the hub rows' other columns."""
    q = scan("lbnl_interconnection_queue").select("region", "lbnl_entity", "state", "q_status", "q_year", "capacity_mw", "mw_1", "mw_2", "mw_3", "ia_phase", "ia_date", "type_clean", "q_id").collect()
    f = lambda c: pl.col(c).cast(pl.Float64, strict=False)
    q = q.with_columns(mw=f("capacity_mw"), y=f("q_year"), parts=pl.sum_horizontal(f("mw_1").fill_null(0), f("mw_2").fill_null(0), f("mw_3").fill_null(0)))
    for g in ("ERCOT", "CAISO", "SPP", "MISO", "PJM", "NYISO", "ISO-NE"):
        r = q.filter(pl.col("region") == g)
        s = r.group_by("q_status").agg(pl.col("mw").sum().round(0), pl.len(), pl.col("mw").null_count().alias("no_mw")).sort("q_status").rows()
        a = r.filter(pl.col("q_status") == "active")
        dup = a.filter(pl.col("q_id").is_duplicated()).height
        e = r.filter((pl.col("y") >= 2000) & (pl.col("y") <= 2020) & pl.col("q_status").is_in(["withdrawn", "operational"]))
        print(g, s, "ids twice", dup, "withdrawn share", round(e.filter(pl.col("q_status") == "withdrawn")["mw"].sum() / e["mw"].sum() * 100, 1))
        print("   signed phases", a.group_by("ia_phase").agg(pl.col("mw").sum().round(0), pl.len()).sort("mw", descending=True).head(6).rows())
    d = scan("interconnection_durations").select("grid", "months_to_operation", "operation_year").collect().with_columns(m=f("months_to_operation"), y=f("operation_year"))
    for g in ("ERCOT", "CAISO", "SPP", "MISO", "PJM", "NYISO"):
        r = d.filter(pl.col("grid") == g); a = r.filter(pl.col("y").is_between(2023, 2025))["m"]; b = r.filter(pl.col("y").is_between(2021, 2025))["m"]
        print(g, "wait 2023-25 n", a.len(), "median", a.median(), "quartiles", a.quantile(.25, "linear"), a.quantile(.75, "linear"), "| 2021-25 n", b.len(), "years", round((b.median() or 0) / 12, 2))
    for g in ("ercot", "caiso", "spp"):
        t = scan(g + "_interconnection_queue").select("queue_id", "status", "capacity_mw", "retrieved_at", "fuel_technology").collect().with_columns(mw=f("capacity_mw"))
        a = t.filter(pl.col("status") == "active"); s = scan("iso_queue_snapshot_summary").filter((pl.col("x_grid") == g) & pl.col("variable").is_in(["active_mw", "active_count"])).select("entity", "variable", "ts_utc", "value").collect()
        print(g, "newest snapshot", t["retrieved_at"].max(), "active", round(a["mw"].sum()), a.height, "ids twice", a.filter(pl.col("queue_id").is_duplicated()).height, "| page's snapshot",
              round(s.filter(pl.col("variable") == "active_mw")["value"].cast(pl.Float64).sum()), s.filter(pl.col("variable") == "active_count")["value"].cast(pl.Float64).sum(), s["entity"].unique().sort().to_list()[:14])
    p = scan("eia860m_planned_generators").select("balancing_authority", "eia_status", "planned_operation_date", "net_summer_mw", "nameplate_mw", "vintage").collect().with_columns(mw=f("nameplate_mw"), ns=f("net_summer_mw"))
    print("planned vintage", p["vintage"].unique().to_list())
    for lo, hi in (("2026-09", "2027-08"), ("2026-12", "2027-11")):
        for ba in ("ERCO", "CISO", "SWPP"):
            r = p.filter((pl.col("balancing_authority") == ba) & pl.col("eia_status").is_in(["U", "V", "TS"]) & (pl.col("planned_operation_date").str.slice(0, 7) >= lo) & (pl.col("planned_operation_date").str.slice(0, 7) <= hi))
            print(ba, lo, hi, "nameplate", round(r["mw"].sum()), "net summer", round(r["ns"].sum()), "generators", r.height)
    e = scan("egrid_power_plants").select("egrid_subregion", "net_generation_mwh", "co2_tons").collect().with_columns(g=f("net_generation_mwh"), c=f("co2_tons"))
    for s in ("CAMX", "ERCT", "SPNO", "SPSO"):
        r = e.filter(pl.col("egrid_subregion") == s); lb = r["c"].sum() * 2000 / r["g"].sum(); print("eGRID", s, r.height, "lb", round(lb, 2), "kg", round(lb * 0.45359237, 2))
    for t, flt in (("ercot_4cp_intervals", None), ("grid_peak_vs_capacity", None), ("ercot_large_load_status", "approved")):
        z = scan(t).collect()
        z = z.filter(pl.col("variable").str.contains(flt)) if flt else z
        print(t, z.select([c for c in ("entity", "variable", "ts_utc", "value", "x_at") if c in z.columns]).tail(10 if t != "grid_peak_vs_capacity" else 0).rows())


A, B, P0 = "2025-12-01", "2026-12-01", "2024-12-01"
def cache930():
    keep = lambda t, v: (scan(t).filter((pl.col("ts_utc") >= P0) & (pl.col("ts_utc") < B) & pl.col("variable").is_in(v)).select("ba", "variable", "ts_utc", pl.col("value").cast(pl.Float64)).collect(engine="streaming"))
    keep("eia930_ba_demand_hourly", ["demand_mw"]).write_parquet(T + "d.parquet")
    keep("eia930_ba_supply_hourly", ["total_interchange_mw", "net_generation_mw"]).write_parquet(T + "s.parquet")
    keep("eia930_region_hourly", ["demand_mw", "total_interchange_mw", "net_generation_mw"]).write_parquet(T + "r.parquet")
    keep("eia930_more_emissions", ["co2_emissions_consumed", "co2_emissions_generated"]).write_parquet(T + "e.parquet")
    keep("carbon_intensity_hourly", ["intensity_demand", "intensity_generation"]).write_parquet(T + "c.parquet")

def regions():
    """Where the next gigawatts can go: peak, growth, net imports, carbon, price, congestion, curtailment, each from the tables."""
    idx = json.load(open(R + "site/data/siting/regions/index.json", encoding="utf8"))["places"]
    tab = json.load(open(R + "site/data/siting/regions/table.json", encoding="utf8")); keys = [c["key"] for c in tab["columns"]]
    page = {r["id"]: dict(zip(keys, r["v"])) for r in tab["rows"]}
    d = pl.read_parquet(T + "d.parquet"); s = pl.read_parquet(T + "s.parquet"); r = pl.read_parquet(T + "r.parquet"); e = pl.read_parquet(T + "e.parquet"); c = pl.read_parquet(T + "c.parquet")
    D = d.pivot(on="ba", index="ts_utc", values="value").sort("ts_utc"); X = s.filter(pl.col("variable") == "total_interchange_mw").pivot(on="ba", index="ts_utc", values="value").sort("ts_utc")
    now = pl.col("ts_utc") >= A
    for p in idx:
        m = [x.lower() for x in p["members"]]; v = page[p["id"]]; out = []
        dm = [x for x in m if x in D.columns and D[x].is_not_null().mean() > 0.9]; xm = [x for x in m if x in X.columns and X[x].is_not_null().mean() > 0.9]
        ds = D.select("ts_utc", *dm).drop_nulls().select("ts_utc", d=pl.sum_horizontal(dm)); xs = X.select("ts_utc", *xm).drop_nulls().select("ts_utc", x=pl.sum_horizontal(xm))
        top = ds.filter(now).sort("d", descending=True).head(3); pr = ds.filter(~now)["d"].max(); pk = top["d"][0]
        j = ds.filter(now).join(xs, on="ts_utc"); ni = -j["x"].sum() / j["d"].sum() * 100; h = j.sort("d", descending=True).head(100); nh = -h["x"].sum() / h["d"].sum() * 100
        out += [f"peak {v['tightness.peak_mw']} mine {[round(x) for x in top['d']]}", f"growth {v['tightness.peak_growth_pct']} mine {round((pk / pr - 1) * 100, 1)}", f"net imports {v['imports.net_import_share_pct']} mine {round(ni, 1)}", f"top100 {v['imports.net_import_share_peak_pct']} mine {round(nh, 1)}"]
        if p["kind"] == "region":
            q = r.filter(pl.col("ba") == p["code"].lower()).filter(now).pivot(on="variable", index="ts_utc", values="value").drop_nulls(["demand_mw", "total_interchange_mw"])
            if q.height: out.append(f"EIA's own region series: hours {q.height} peak {q['demand_mw'].max():.0f} net imports {round(-q['total_interchange_mw'].sum() / q['demand_mw'].sum() * 100, 1)}")
            out.append(f"members without demand but with interchange {sorted(set(xm) - set(dm))}, left out of both {sorted(set(m) - set(dm) - set(xm))}")
        # carbon on demand: mean of hours, and the demand-weighted one
        k = ("r_" + p["code"].lower()) if p["kind"] == "region" else m[0]
        cc = c.filter(now & (pl.col("ba") == m[0]) & (pl.col("variable") == "intensity_demand")); ee = e.filter(now & (pl.col("ba") == k) & (pl.col("variable") == "co2_emissions_consumed"))
        den = (r.filter((pl.col("ba") == p["code"].lower()) & (pl.col("variable") == "demand_mw")) if p["kind"] == "region" else d.filter(pl.col("ba") == m[0])).select("ts_utc", dd="value")
        z = ee.join(den, on="ts_utc").filter(pl.col("dd") > 0)
        out.append(f"carbon {v['mix_carbon.intensity']} mine: intensity table {round(cc['value'].mean(), 1) if cc.height else None} ({cc.height} h); CO2 consumed over demand, mean of hours {round((z['value'] * 1000 / z['dd']).mean(), 1) if z.height else None}, sum over sum {round(z['value'].sum() * 1000 / z['dd'].sum(), 1) if z.height else None} ({z.height} h)")
        print(p["id"], "\n   ", "\n    ".join(out))


def nwcarbon():
    """Region CO2 over which demand: EIA's region total, or the sum of the members the page counts (Northwest: 15 of 24)."""
    r = pl.read_parquet(T + "r.parquet"); e = pl.read_parquet(T + "e.parquet"); d = pl.read_parquet(T + "d.parquet")
    D = d.pivot(on="ba", index="ts_utc", values="value"); idx = json.load(open(R + "site/data/siting/regions/index.json", encoding="utf8"))["places"]
    for p in idx:
        if p["kind"] != "region": continue
        m = [x.lower() for x in p["members"]]; dm = [x for x in m if x in D.columns and D[x].is_not_null().mean() > 0.9]
        q = (e.filter((pl.col("ba") == "r_" + p["code"].lower()) & (pl.col("variable") == "co2_emissions_consumed") & (pl.col("ts_utc") >= A)).select("ts_utc", c="value")
             .join(D.select("ts_utc", *dm).drop_nulls().select("ts_utc", part=pl.sum_horizontal(dm)), on="ts_utc", how="left")
             .join(r.filter((pl.col("ba") == p["code"].lower()) & (pl.col("variable") == "demand_mw")).select("ts_utc", eia="value"), on="ts_utc", how="left")
             .with_columns(a=pl.col("c") * 1000 / pl.col("part"), b=pl.col("c") * 1000 / pl.col("eia")).with_columns(a=pl.when(pl.col("a").is_between(0, 2000)).then("a"), b=pl.when(pl.col("b").is_between(0, 2000)).then("b")))
        both = q.drop_nulls(["a", "b"])
        print(p["code"], "CO2 of the region over the counted members' demand", round(q["a"].mean(), 1), q["a"].count(), "h | over EIA's region demand", round(q["b"].mean(), 1), q["b"].count(), "h | same hours", round(both["a"].mean(), 1), round(both["b"].mean(), 1), both.height, "| counted demand of EIA's", round(both["part"].sum() / both["eia"].sum(), 4))


def counts():
    """Regions table: prices, congestion, curtailment, notices, reserve margins, waits, rules; and the rules section's counts."""
    tab = json.load(open(R + "site/data/siting/regions/table.json", encoding="utf8")); keys = [c["key"] for c in tab["columns"]]
    page = {r["id"]: dict(zip(keys, r["v"])) for r in tab["rows"]}
    h = pl.read_parquet(T + "hourly.parquet").filter((pl.col("h") >= dt.datetime(2025, 12, 1)) & (pl.col("h") < dt.datetime(2026, 12, 1)))
    for op, ent in (("op-ercot", "ercot:HB_HUBAVG"), ("op-caiso", "caiso:TH_SP15_GEN-APND"), ("op-spp", "spp:SPPNORTH_HUB")):
        a = h.filter((pl.col("entity") == ent) & pl.col("market").str.ends_with("dam"))["p"]; b = h.filter((pl.col("entity") == ent) & pl.col("market").str.ends_with("rtm"))["p"]
        print(op, {k: v for k, v in page[op].items() if k.startswith("price")}, "mine", round(a.mean(), 2), round(a.quantile(.95, "linear"), 2), (a > 100).sum(), (a < 0).sum(), round(b.mean(), 2), "hours", a.len(), b.len())
    c = scan("price_congestion_monthly").filter((pl.col("ts_utc") >= A) & (pl.col("ts_utc") < B)).select("entity", "variable", "ts_utc", "value").collect()
    print(c["variable"].unique().to_list()); print(c.group_by("entity").len().rows())
    for ent, op in (("caiso:TH_SP15_GEN-APND", "op-caiso"), ("spp:SPPNORTH_HUB", "op-spp")):
        print(op, page[op]["congestion.share_pct"], c.filter(pl.col("entity") == ent).pivot(on="variable", index="ts_utc", values="value").sort("ts_utc").head(12))
    k = scan("iso_curtailment_monthly").filter((pl.col("ts_utc") >= A) & (pl.col("ts_utc") < B) & pl.col("entity").is_in(["caiso:ISO", "spp:SPP"])).select("entity", "variable", "value").collect().with_columns(pl.col("value").cast(pl.Float64)).group_by("entity", "variable").agg(pl.col("value").sum(), pl.len()).sort("entity", "variable")
    print("curtailment page", {o: (page[o]["spare.curtailed_wind_mwh"], page[o]["spare.curtailed_solar_mwh"]) for o in ("op-caiso", "op-spp")}); print(k.filter(pl.col("variable").str.contains("mwh")).rows())
    r = scan("utility_large_load_rules").collect(); print("rules", r.height, r.group_by("status").len().rows(), [x for x in r.columns if "licen" in x or "held" in x or "public" in x or x.startswith("x_")])
    g = scan("utility_large_load_rule_changes").collect(); print("changes", g.height, g.columns); dd = g["event_date"]
    print("changes by date", dd.min(), dd.max(), "90 days to 25 December (since 2026-09-26):", (dd >= "2026-09-26").sum(), "since 2026-08-15:", (dd >= "2026-08-15").sum())


def forecast():
    """The operators' forecast error over the 730 days to 23 December 2026, and the same with the forecast moved by a few hours."""
    tab = json.load(open(R + "site/data/siting/regions/table.json", encoding="utf8")); keys = [c["key"] for c in tab["columns"]]; page = {r["id"]: dict(zip(keys, r["v"])) for r in tab["rows"]}
    w = (scan("eia930_ba_demand_hourly").filter((pl.col("ts_utc") >= "2024-12-24") & (pl.col("ts_utc") < "2026-12-24") & pl.col("variable").is_in(["demand_mw", "demand_forecast_mw"]))
         .select("ba", "variable", "ts_utc", pl.col("value").cast(pl.Float64)).collect(engine="streaming").pivot(on="variable", index=["ba", "ts_utc"], values="value").sort("ba", "ts_utc"))
    for i, ba in (("op-ercot", "erco"), ("op-caiso", "ciso"), ("op-spp", "swpp"), ("op-miso", "miso"), ("op-pjm", "pjm"), ("op-nyiso", "nyis"), ("op-isone", "isne"), ("ba-fpc", "fpc"), ("ba-fpl", "fpl"), ("ba-psco", "psco"), ("ba-azps", "azps"), ("ba-srp", "srp"), ("ba-ldwp", "ldwp"), ("ba-soco", "soco"), ("ba-tva", "tva"), ("ba-bpat", "bpat"), ("ba-nevp", "nevp"), ("ba-lgee", "lgee")):
        z = w.filter((pl.col("ba") == ba) & (pl.col("demand_mw") > 0)); med = z["demand_mw"].median(); z = z.filter(pl.col("demand_mw").is_between(med / 3, med * 3))
        f = lambda s: round((z.with_columns(g=pl.col("demand_forecast_mw").shift(s)).drop_nulls().select(((pl.col("g") - pl.col("demand_mw")).abs() / pl.col("demand_mw") * 100).mean())).item(), 2)
        y = z.drop_nulls()
        print(i, "page", page[i]["forecast.operator_mape_pct"], "mine", f(0), "moved -3..3 h", {s: f(s) for s in (-3, -2, -1, 1, 2, 3)}, "bias", round(((y["demand_forecast_mw"] - y["demand_mw"]) / y["demand_mw"]).mean() * 100, 1), "h", y.height)


def misc():
    """Demand growth, the 4CP charge, utilities, capacity over peak, reserve margins, forecast revisions; PJM's forecast hour by month."""
    d = scan("eia930_ba_demand_hourly").filter((pl.col("ts_utc") >= "2024-11-30") & (pl.col("ts_utc") < "2026-12-25") & pl.col("ba").is_in(["erco", "ciso", "swpp", "pjm"])).select("ba", "variable", "ts_utc", pl.col("value").cast(pl.Float64)).collect(engine="streaming")
    x = d.filter(pl.col("variable") == "demand_mw").with_columns(m=pl.col("ts_utc").str.slice(0, 7))
    for ba in ("erco", "ciso", "swpp"):
        n = x.filter((pl.col("ba") == ba) & pl.col("m").is_between(pl.lit("2025-12"), pl.lit("2026-11"))); o = x.filter((pl.col("ba") == ba) & pl.col("m").is_between(pl.lit("2024-12"), pl.lit("2025-11")))
        print("growth", ba, round(n["value"].mean()), n.height, round(o["value"].mean()), o.height, round((n["value"].mean() / o["value"].mean() - 1) * 100, 2))
    z = d.filter(pl.col("ba") == "pjm").pivot(on="variable", index="ts_utc", values="value").sort("ts_utc").with_columns(m=pl.col("ts_utc").str.slice(0, 7), a=pl.col("demand_forecast_mw").shift(1), b=pl.col("demand_forecast_mw").shift(-1))
    e = lambda c: ((pl.col(c) - pl.col("demand_mw")).abs() / pl.col("demand_mw") * 100).mean().round(2)
    print("PJM forecast error by month: as filed, moved one hour later, one earlier", z.group_by("m").agg(e("demand_forecast_mw").alias("filed"), e("a").alias("later"), e("b").alias("earlier")).sort("m").rows())
    print("4CP", 75.527270 * 1000 / 8760)
    u = scan("eia861_utility_sales").filter(pl.col("x_utility_number").is_in(["19327", "14328", "17609", "14063", "10005", "8901", "9191"]) | pl.col("x_utility_number").is_null()).filter(pl.col("ts_utc") >= "2024").collect()
    print(u.select("x_utility_number", "variable", "ts_utc", "value", "x_state", "x_part", "x_service_type", "x_ba_code").filter(pl.col("variable").str.contains("industr")).sort("x_utility_number", "variable").rows()[:60])
    v = scan("eia861_utility_sales").filter((pl.col("ts_utc") >= "2025") & pl.col("variable").str.contains("industr") & pl.col("variable").str.contains("sales|mwh") & pl.col("x_state").is_in(["TX", "CA", "OK", "KS"])).collect().with_columns(q=pl.col("value").cast(pl.Float64, strict=False))
    print(v.sort("q", descending=True).select("entity", "variable", "q", "x_state", "x_part", "x_service_type", "x_ba_code").head(14).rows())
    print(scan("grid_peak_vs_capacity").filter(pl.col("entity").is_in(["grid_peak_vs_capacity:ercot", "grid_peak_vs_capacity:caiso", "grid_peak_vs_capacity:spp"])).select("entity", "variable", "value", "x_at").collect().rows())
    print(scan("ercot_cdr_reserve_margins").filter((pl.col("variable") == "reserve_margin")).select("node", "ts_utc", "value", "vintage").collect().sort("ts_utc").head(24).rows())
    for ba in ("erco", "ciso", "swpp"):
        y = d.filter((pl.col("ba") == ba) & (pl.col("variable") == "demand_mw") & (pl.col("ts_utc") >= "2025") & (pl.col("ts_utc") < "2026")).sort("value", descending=True).head(3); print("2025 peak", ba, y.select("ts_utc", "value").rows())


def publisher():
    """The publishers' own files, fetched through pub.py to the scratch folder: CAISO's queue report, SPP's queue, EIA-860M for November 2026."""
    import openpyxl, csv, io
    wb = openpyxl.load_workbook(T + "caiso_queue.xlsx", read_only=True, data_only=True)
    for s in wb.sheetnames:
        rs = [r for r in wb[s].iter_rows(values_only=True)]
        hi = next((i for i, r in enumerate(rs[:12]) if r and any(str(c or "").strip().lower().startswith("net mws") or "queue position" in str(c or "").lower() for c in r)), None)
        if hi is None: print(s, "no head", len(rs)); continue
        head = [" ".join(str(c or "").split()) for c in rs[hi]]; body = [r for r in rs[hi + 1:] if r and isinstance(r[1], (str, int, float)) and str(r[1]).strip() and str(r[1]).strip().split("-")[0].rstrip("ABCDWR").isdigit()]
        k = [i for i, c in enumerate(head) if c.lower().startswith("net mw") and "grid" in c.lower()]
        print("CAISO", s, "rows", len(body), "MW to the grid", round(sum(float(r[k[0]] or 0) for r in body), 1) if k else head[:30])
    t = open(T + "spp_queue.csv", encoding="utf8", errors="replace").read().splitlines(); hi = next(i for i, l in enumerate(t) if "Status" in l and "MAX" in l.upper())
    q = list(csv.DictReader(io.StringIO("\n".join(t[hi:])))); mc = next(c for c in q[0] if c and c.strip().upper() in ("CAPACITY", "MAX SUMMER MW")); by = {}
    for r in q: by.setdefault(r["Status"], [0, 0.0]); by[r["Status"]][0] += 1; by[r["Status"]][1] += float(r[mc] or 0)
    print("SPP", mc, len(q), {k: (v[0], round(v[1])) for k, v in by.items()}, list(q[0])[:20])
    ws = openpyxl.load_workbook(T + "eia860m_nov.xlsx", read_only=True, data_only=True)["Planned"]; rs = ws.iter_rows(values_only=True); head = None; tot = {}
    for r in rs:
        if head is None:
            if r and "Balancing Authority Code" in [str(c).strip() for c in r]: head = [str(c).strip() for c in r]
            continue
        d = dict(zip(head, r)); y, m = d.get("Planned Operation Year"), d.get("Planned Operation Month"); st = str(d.get("Status") or "")
        if y and st[:4].strip("() ").split(")")[0] in ("U", "V", "TS") or st.startswith(("(U)", "(V)", "(TS)")):
            w = f"{int(y)}-{int(m):02d}"
            for lo, hi2 in (("2026-09", "2027-08"), ("2026-12", "2027-11")):
                if lo <= w <= hi2 and d["Balancing Authority Code"] in ("ERCO", "CISO", "SWPP"):
                    k = (d["Balancing Authority Code"], lo); tot.setdefault(k, [0, 0]); tot[k][0] += 1; tot[k][1] += d["Nameplate Capacity (MW)"] or 0
    print("EIA-860M November, under construction", {k: (v[0], round(v[1])) for k, v in sorted(tot.items())})


def december():
    """Cost against carbon, December 2026 so far: each grid over its own hours and over the hours all three hold."""
    q = {}
    for iso, (ent, ba) in HUB.items():
        e = pl.read_csv(RAW + ba + "_hours.csv", comment_prefix="#", infer_schema_length=0).select(h=pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ"), d=pl.col("demand_mwh").cast(pl.Float64))
        q[iso] = hourly(ent, "rtm").filter(pl.col("m") == "2026-12").join(e, on="h").drop_nulls("d").select("h", "p", "d")
    same = set.intersection(*[set(x["h"]) for x in q.values()])
    for iso, x in q.items():
        y = x.filter(pl.col("h").is_in(list(same))); print(iso, x.height, "h", round((x["p"] * x["d"]).sum() / x["d"].sum(), 2), "| same hours", y.height, round((y["p"] * y["d"]).sum() / y["d"].sum(), 2))


def rest():
    """The four day-ahead-only ERCOT zones; Berkeley Lab's queue and waits for the markets and the plain authorities; congestion; the all-in column."""
    import re
    txt = open(R + "runs/c1003/pages/cost_of_power_view_allgrids.txt", encoding="utf8").read()
    for z in ("LZ_AEN", "LZ_CPS", "LZ_LCRA", "LZ_RAYBN"):
        p = hourly("ercot:" + z, "dam"); a = p.filter((pl.col("m") >= "2025-12") & (pl.col("m") <= "2026-11"))["p"].mean(); b = p.filter(pl.col("m").str.starts_with("2025"))["p"].mean()
        print(z, re.search(r"ERCOT " + z + r"[^\n]*\n([\d.]+)\n[^\n]*?whole year, 2025: USD ([\d.]+)\.", txt).groups(), round(a, 2), round(b, 2))
    blocks = re.split(r"\n(?=ERCOT (?:HB|LZ)_)", txt.split("What a datacenter load pays, when it connects")[1]); n = 0
    for b in blocks[1:]:
        m = re.search(r"Energy USD ([\d.]+), transmission USD ([\d.]+)", b); v = re.search(r"\n([\d.]+)\nEnergy USD", b)
        n += bool(m and v and abs(float(m[1]) + 75.527270 * 1000 / 8760 - float(v[1])) < 0.0101)
    print("all-in rows equal", n, "of", len(blocks) - 1)
    tab = json.load(open(R + "site/data/siting/regions/table.json", encoding="utf8")); keys = [c["key"] for c in tab["columns"]]; page = {r["id"]: dict(zip(keys, r["v"])) for r in tab["rows"]}
    f = lambda c: pl.col(c).cast(pl.Float64, strict=False)
    q = scan("lbnl_interconnection_queue").select("region", "lbnl_entity", "state", "q_status", mw=f("capacity_mw"), y=f("q_year")).collect()
    sel = {"op-caiso": pl.col("region") == "CAISO", "op-ercot": pl.col("region") == "ERCOT", "op-spp": pl.col("region") == "SPP", "op-miso": pl.col("region") == "MISO", "op-pjm": pl.col("region") == "PJM", "op-nyiso": pl.col("region") == "NYISO", "op-isone": pl.col("region") == "ISO-NE"}
    ent = {"soco": "SOCO", "tva": "TVA", "bpat": "BPA", "fpl": "FPL", "azps": "APS", "nevp": "NVE", "psco": "PSCo", "srp": "SRP", "lgee": "LGE-KU", "sc": "S-C", "ldwp": "LADWP", "sceg": "Dominion"}
    sel |= {"ba-" + k: (pl.col("lbnl_entity") == v) & pl.col("region").is_in(["West", "Southeast"]) for k, v in ent.items()}
    sel |= {"ba-fpc": (pl.col("lbnl_entity") == "Duke") & (pl.col("state") == "FL"), "ba-duk": (pl.col("lbnl_entity") == "Duke") & pl.col("state").is_in(["NC", "SC"]), "ba-pace": (pl.col("lbnl_entity") == "PacifiCorp") & pl.col("state").is_in(["UT", "WY", "ID"])}
    for i, e in sel.items():
        r = q.filter(e); a = r.filter(pl.col("q_status") == "active")["mw"].sum(); w = r.filter(pl.col("y").is_between(2000, 2020)); o = w.filter(pl.col("q_status").is_in(["withdrawn", "operational"]))["mw"].sum()
        s = w.filter(pl.col("q_status") == "withdrawn")["mw"].sum() / o * 100 if o else None
        print(i, page[i]["queue.active_mw"], round(a), page[i]["queue.withdrawn_share_pct"], s and round(s, 1), "agrees" if abs((page[i]["queue.active_mw"] or 0) - a) < 1 else "DIFFERS")
    c = scan("price_congestion_monthly").filter((pl.col("ts_utc") >= A) & (pl.col("ts_utc") < B)).select("entity", "variable", "ts_utc", pl.col("value").cast(pl.Float64)).collect().pivot(on="variable", index=["entity", "ts_utc"], values="value")
    for e in ("caiso:TH_SP15_GEN-APND", "spp:SPPNORTH_HUB"):
        x = c.filter(pl.col("entity") == e); print("congestion", e, round((x["congestion_mean"] * x["hours_held"]).sum() / (x["lmp_mean"] * x["hours_held"]).sum() * 100, 1))


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
