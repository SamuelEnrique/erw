"""Chain 1003, first check of the home page, /about, /start, /tour, /data/faults and /ask: a recount from the warehouse's
tables, the coverage list and the live catalogue. Reads only. Run from the worktree's top:
    python docs/state/c1003/code/home.py counts|live|values|faults
counts  the tables, rows, publishers and reports of /about and /start, and what a visitor can open
live    which of the counted tables have a row in the live set (public key, one row a table)
values  the figures of the home page, /start, /about's sample and /ask's stored answer
faults  the register's counts, and entries that no longer say what the tables hold"""
import collections, csv, json, os, re, sys
import polars as pl

csv.field_size_limit(10**9)
sys.stdout.reconfigure(encoding="utf-8")
W = "C:/Users/Shared/Documents/erw/warehouse/output/"
GRIDS = {"ISO-NE", "MISO", "NYISO", "PJM", "SPP", "CAISO", "ERCOT"}
HELD = {"ISO-NE", "MISO", "NYISO", "PJM"}
F = pl.col("value").cast(pl.Float64)


def scan(t):
    return pl.scan_csv(W + t + ".csv", comment_prefix="#", infer_schema_length=0)


def rows(path):
    return list(csv.DictReader(open(path, encoding="utf8")))


def env():
    e = dict(l.strip().split("=", 1) for l in open("C:/Users/Shared/Documents/erw/site/.env.local", encoding="utf8") if "=" in l and not l.startswith("#"))
    u = re.sub(r"/rest/v1$", "", e["SUPABASE_URL"].strip("\"'").rstrip("/"))
    k = e["SUPABASE_ANON_KEY"].strip("\"'")
    return u, {"apikey": k, "Authorization": "Bearer " + k}


def catalogue():
    import requests
    u, h = env()
    r = requests.get(u + "/rest/v1/catalogue?select=table_name,iso,n_rows,source_report,last_run,license,in_live_set,tier&order=table_name", headers=h, timeout=60)
    r.raise_for_status()
    return r.json()


def counted(cat):
    """The tables /about and /start count, by the words of the page: public, not held whole, no battery or seller table."""
    status = json.load(open("site/data/license_status.json", encoding="utf8"))["tables"]
    verdict = json.load(open("site/data/table_verdicts.json", encoding="utf8"))
    word, gas = re.compile(r"batter|generator_earns|storage|shoulder|game", re.I), re.compile(r"natural[- ]gas|\bgas\b", re.I)
    out, why = [], collections.Counter()
    for r in cat:
        t = r["table_name"]
        if r["license"] != "public" or r["in_live_set"] == "review":
            why["not public, or its page is in review"] += 1
            continue
        ids = [x.strip() for x in (r["source_report"] or "").split(";") if ":" in x]
        battery = re.search(r"^battery_stack|^merchant_revenue(_monthly)?$", t) or (
            not any(gas.search(i) for i in ids) and (word.search(t) or any(word.search(i) for i in ids)))
        if battery:
            why["battery, storage or seller"] += 1
            continue
        need = status.get(t, {}).get("status") == "license needed"
        if not need and verdict.get(t, ["?"])[0] == "unsettled":
            why["license unsettled"] += 1
            continue
        if need and status[t].get("hold") != "row":
            g = [x.strip() for x in (r["iso"] or "").split(";") if x.strip() in GRIDS]
            if not all(p in GRIDS for p in status[t]["publishers"]) or (g and all(x in HELD for x in g)):
                why["held whole"] += 1
                continue
        out.append(r)
    return out, why


def counts():
    cov = rows("warehouse/metadata/coverage.csv")
    n = lambda rs: sum(int(r["n_rows"] or 0) for r in rs)
    pub = [r for r in cov if r["license"] == "public"]
    print("all", len(cov), n(cov), "| public", len(pub), n(pub))
    verdict = json.load(open("site/data/table_verdicts.json", encoding="utf8"))
    status = json.load(open("site/data/license_status.json", encoding="utf8"))["tables"]
    clear = [r for r in pub if verdict.get(r["table"], ["?"])[0] == "public"]
    print("of the public, the license record's own word is public:", len(clear), n(clear), "| not:", len(pub) - len(clear), n(pub) - n(clear),
          "| license needed:", sum(r["table"] in status for r in pub))
    out, why = counted(catalogue())
    print("counted", len(out), n(out), dict(why), dict(collections.Counter(r["tier"] for r in out)), "newest", max(r["last_run"] or "" for r in out))
    no = [r for r in out if r["in_live_set"] == "no"]
    print("of these the catalogue marks not in the live set:", len(no), n(no), "| held for some grids or rows:", sum(r["table_name"] in status for r in out))
    names = {r["table_name"] for r in out}
    print("tables of figures on /start and / among them:", {t: t in names for t in ("ercot_zone_prices_history", "eia_world_coal_annual", "eia930_all_demand", "eia_fuel_spot_prices",
          "storage_capacity", "battery_stack_monthly", "latest_prices")})
    by = collections.Counter()
    for s in rows("warehouse/metadata/sources.csv"):
        if not s["report"].startswith("news stories") and any(t.strip() in names for t in (s["tables"] or "").split(";")) and ":" in s["source"]:
            p = s["source"].split(":")[0].lower()
            by["eia" if p == "eia930" else p] += 1
    ours = {"erw", "research", "isone", "miso", "nyiso"}
    print("publishers", len([p for p in by if p not in ours]), "reports", sum(v for p, v in by.items() if p not in ours), dict(by))


def live():
    import requests
    u, h = env()
    out, _ = counted(catalogue())
    none, some = [], []
    for r in out:
        if r["in_live_set"] != "no":
            continue
        got = any(requests.get(f"{u}/rest/v1/{s}?select=table_name&table_name=eq.{r['table_name']}&limit=1", headers=h, timeout=60).json() for s in ("series", "events", "entities"))
        (some if got else none).append(r)
    print("marked no, and no row in the live set:", len(none), sum(int(r["n_rows"]) for r in none), "| with a row:", [r["table_name"] for r in some])


def values():
    d = scan("eia_state_generation_monthly").filter(pl.col("entity") == "eia:generation:RI:WND").select("ts_utc", "value").collect().with_columns(F)
    print("Rhode Island wind", d["ts_utc"].min(), d.sort("value", descending=True).head(3).rows())
    g = scan("eia860m_operating_generators").filter(pl.col("name") == "Revolution Wind").select("name", "capacity_mw", "status_date", "vintage").collect()
    print("its new plant", g.rows())
    s = scan("storage_capacity").filter(pl.col("status") == "operating").select("capacity_mw", "iso").collect().with_columns(pl.col("capacity_mw").cast(pl.Float64))
    print("batteries operating", round(s["capacity_mw"].sum(), 1), "ERCOT as printed", round(s.filter(pl.col("iso") == "ERCOT")["capacity_mw"].sum(), 1))
    e = scan("eia930_all_demand").filter(pl.col("entity").is_in(["eia930:ERCO", "eia930:US48"]) & (pl.col("variable") == "demand_mw") & (pl.col("ts_utc") == "2026-12-24T23:00:00Z")).select("entity", "value").collect()
    print("demand, hour from 23:00 UTC", e.rows())
    f = scan("eia_fuel_spot_prices").filter(pl.col("entity").is_in(["eia:henry_hub", "eia:wti_cushing", "eia:brent"]) & (pl.col("ts_utc") >= "2026-12-22")).select("entity", "ts_utc", "value").collect()
    print("fuels", f.rows())
    c = scan("eia_world_coal_annual").filter(pl.col("ts_utc").str.starts_with("2024") & (pl.col("variable") == "consumption") & (pl.col("x_area") == "country") & pl.col("entity").str.ends_with(":7")).select("node", "value").collect().with_columns(F).sort("value", descending=True)
    print("coal 2024, million short tons", [(a, round(b / 1e6)) for a, b in c.head(8).rows()], round(c["value"].sum() / 1e6))
    print("a flat 100 MW at 33.93:", round(33.93 * 8760 * 100 / 1e6, 2), "million USD;", round(33.93 * 1.275 * 1.56 / 1000, 4), "USD a GPU-hour")
    want = [("ercot:HB_HOUSTON", "2026-12-02T04:00:00Z"), ("caiso:TH_NP15_GEN-APND", "2026-11-15T08:00:00Z"), ("spp:SPPSOUTH_HUB", "2026-11-19T06:00:00Z")]
    r = scan("iso_rtm_hub_prices").filter(pl.any_horizontal([(pl.col("entity") == a) & (pl.col("ts_utc") == b) for a, b in want])).select("entity", "ts_utc", "value").collect()
    print("/about's three rows", r.rows(), "| means of the published fives", round((42.02634 + 42.4187 + 42.52308) / 3, 4), round((-1.6681 + 0.8884 - 1.9823) / 3, 4))
    # /ask's stored answer: July 2025 in Central time, real-time quarter hours averaged to the hour, weighted by EIA's demand
    p = scan("ercot_all_hub_prices_history").filter((pl.col("node") == "HB_HUBAVG") & (pl.col("variable") == "spp_rtm") & (pl.col("ts_utc") >= "2025-07-01T05") & (pl.col("ts_utc") < "2025-08-01T05")).select("ts_utc", "value").collect().with_columns(F, pl.col("ts_utc").str.slice(0, 13).alias("h"))
    m = scan("eia930_ba_demand_hourly").filter((pl.col("entity") == "eia930:ERCO") & (pl.col("variable") == "demand_mw") & (pl.col("ts_utc") >= "2025-07-01T05") & (pl.col("ts_utc") < "2025-08-01T05")).select("ts_utc", "value").collect(engine="streaming").with_columns(F.alias("mw"), pl.col("ts_utc").str.slice(0, 13).alias("h"))
    j = p.group_by("h").agg(pl.col("value").mean()).join(m.select("h", "mw"), on="h")
    print("HB_HUBAVG July 2025, load-weighted", round((j["value"] * j["mw"]).sum() / j["mw"].sum(), 4), "hours", j.height)
    q = scan("ercot_interconnection_queue").filter((pl.col("status") == "active") & pl.col("fuel_technology").str.to_lowercase().str.starts_with("sol")).select("capacity_mw").collect().with_columns(pl.col("capacity_mw").cast(pl.Float64))
    print("solar waiting in ERCOT's queue", q.height, round(q["capacity_mw"].sum()), "| the old summary", scan("iso_queue_snapshot_summary").filter((pl.col("entity") == "iso_queue:ercot:solar") & (pl.col("variable") == "active_mw")).select("ts_utc", "value").collect().rows())


def faults():
    d = json.load(open("site/data/data_faults.json", encoding="utf8"))
    r = d["rows"]
    print(len(r), dict(collections.Counter(x["status"] for x in r)), dict(collections.Counter(x["resolution"] for x in r)), "tables", len({t for x in r for t in x["tables"]}),
          "open notes", sum(bool(x["open"]) for x in r), "of them on a fixed entry", sum(bool(x["open"]) and x["resolution"] == "fixed" for x in r))
    cov = {x["table"]: x for x in rows("warehouse/metadata/coverage.csv")}
    for t in ("ba_supply_monthly", "ai_power_regions", "event_window_daily"):
        print(t, "last built", cov[t]["last_run"], "fixed entries that name it", sum(t in x["tables"] and x["resolution"] == "fixed" for x in r))
    b = scan("ba_supply_monthly").filter((pl.col("entity") == "eia930:PJM") & (pl.col("variable") == "demand_mwh") & pl.col("ts_utc").str.slice(0, 7).is_in(["2020-10", "2021-10", "2022-10"])).select("ts_utc", "value").collect()
    print("ba_supply_monthly, EIA's demand for PJM", sorted(b.rows()))
    h = scan("iso_hub_prices_history").filter(pl.col("entity").str.starts_with("caiso:TH_SP15")).select("variable", "ts_utc").collect()
    for a, z in (("2024-11-03T07", "2024-11-04T08"), ("2025-11-02T07", "2025-11-03T08")):
        print("California's autumn clock day", a[:10], h.filter((pl.col("ts_utc") >= a) & (pl.col("ts_utc") < z)).group_by("variable").len().rows())
    f = scan("caiso_fuel_supply").filter(pl.col("variable") == "solar_mw").select("ts_utc").collect().with_columns(pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ", time_zone="UTC").dt.convert_time_zone("America/Los_Angeles").dt.date().alias("d"))
    have, n = set(f["d"].to_list()), f["d"].max() - f["d"].min()
    import datetime as dt
    print("California's supply, days not held", [str(f["d"].min() + dt.timedelta(i)) for i in range(n.days) if f["d"].min() + dt.timedelta(i) not in have], "8 March 2026 hours", f.filter(pl.col("d") == dt.date(2026, 3, 8)).height)
    c = scan("caiso_curtailment_daily").filter(pl.col("variable") == "curtailed_solar_local_mwh").select("ts_utc").collect()
    print("curtailment by reason, by day, from", c["ts_utc"].min())
    s = scan("eia930_all_storage").filter(pl.col("entity") == "eia930:ERCO").select("ts_utc", "value").collect().with_columns(F)
    print("ERCOT's battery hours below zero before 2025-12-15T06", s.filter((pl.col("ts_utc") < "2025-12-15T06") & (pl.col("value") < 0)).height, "after", s.filter((pl.col("ts_utc") >= "2025-12-15T06") & (pl.col("value") < 0)).height)
    y = scan("storage_daily_cycle").filter((pl.col("entity") == "eia930:ERCO") & (pl.col("variable") == "mwh_charged") & (pl.col("ts_utc") < "2025-12-14")).select("value").collect().with_columns(F)
    print("storage_daily_cycle: days before that with 0 MWh charged", y.filter(pl.col("value") == 0).height, "of", y.height)


if __name__ == "__main__":
    os.chdir(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..")))
    {"counts": counts, "live": live, "values": values, "faults": faults}[sys.argv[1]]()
