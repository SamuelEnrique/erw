#!/usr/bin/env python3
"""Chain 1003, first reader: the figures of /datacenters (the view by grid), worked out again.

Own arithmetic from the warehouse tables; nothing of the site's or the builder's code is imported. Read only.
  datacenter_tracker.py prices     ERCOT flat load by load zone and year, and the last twelve whole months, each market on its own
  datacenter_tracker.py queue      ERCOT's queue: positions that name a datacenter, active positions and megawatts
  datacenter_tracker.py grids      peak hour, capacity and reserve margin (EIA's figures and ERCOT's)
  datacenter_tracker.py filings    every drawn utility figure against its row; companies with figures that are not drawn; the rule column
Hours are counted in US Central STANDARD time (UTC less 6 hours all year), as the calculator says it does."""
import csv
import json
import os
import re
import sys
os.environ.setdefault("POLARS_MAX_THREADS", "4")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import polars as pl

sys.stdout.reconfigure(encoding="utf-8")
OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
SITE = "C:/Users/Shared/Documents/erw-c1003/site/"
PAGE = "C:/Users/Shared/Documents/erw-c1003/runs/c1003/pages/datacenters.checks.csv"


def shown():
    return {r["check"]: float(r["raw"]) for r in csv.DictReader(open(PAGE, encoding="utf-8"))}


def scan(t):
    return pl.scan_csv(OUT + t + ".csv", comment_prefix="#", infer_schema_length=0)


def prices():
    d = (scan("ercot_zone_prices_history").filter(pl.col("entity").str.starts_with("ercot:LZ_"))
         .select("entity", "variable", "ts_utc", pl.col("value").cast(pl.Float64)).collect(engine="streaming"))
    print("rows", d.height, "double", d.height - d.unique(["entity", "variable", "ts_utc"]).height)
    d = d.with_columns((pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ") - pl.duration(hours=6)).dt.truncate("1h").alias("h"))
    h = d.group_by("entity", "variable", "h").agg(pl.len().alias("n"), pl.col("value").mean().alias("p"))
    need = pl.when(pl.col("variable") == "spp_rtm").then(4).otherwise(1)
    print("hours not whole", h.filter(pl.col("n") != need).height)
    h = h.filter(pl.col("n") == need).with_columns(pl.col("h").dt.year().alias("y"))
    yr = h.group_by("entity", "variable", "y").agg(pl.len().alias("hours"), pl.col("p").mean().alias("mean"))
    l12 = (h.filter((pl.col("h") >= pl.datetime(2025, 12, 1)) & (pl.col("h") < pl.datetime(2026, 12, 1)))
           .group_by("entity", "variable").agg(pl.len().alias("hours"), pl.col("p").mean().alias("mean")))
    got = {(e.split(":")[1], v, str(y)): (m, n) for e, v, y, n, m in yr.iter_rows()}
    got.update({(e.split(":")[1], v, "l12"): (m, n) for e, v, n, m in l12.iter_rows()})
    rt = {z for z, v, _ in got if v == "spp_rtm"}
    print("zones with real time:", sorted(rt), "; all zones:", sorted({z for z, _, _ in got}))
    ok = bad = 0
    for k, v in shown().items():
        p = k.split("|")
        if p[0] != "dcpow":
            continue
        z, y = p[2], p[4] if p[3] == "year" else "l12"
        m = got.get((z, "spp_rtm" if z in rt else "spp_dam", y))
        same = m and abs(m[0] - v) < 0.005
        ok, bad = ok + bool(same), bad + (not same)
        if not same:
            print("  DIFFERS", k, v, m)
    print("price figures", ok, "agree,", bad, "differ")
    for y in [str(a) for a in range(2018, 2026)] + ["l12"]:
        line = []
        for mk in ("spp_rtm", "spp_dam"):
            xs = sorted((m, z, n) for (z, v, k), (m, n) in got.items() if v == mk and k == y)
            line.append(f"{mk}: " + ", ".join(f"{z[3:]} {m:.2f}" for m, z, n in xs) + f" ({min(n for *_, n in xs) if xs else 0} h)")
        print(y, " | ".join(line))


def queue():
    q = scan("ercot_interconnection_queue").select("name", "fuel_technology", "capacity_mw", "status", "iso_status", "zone", "queue_id").collect()
    pat = r"(?i)data ?cent(er|re)s?|datacenter|large load|co-?located load|digital campus|hyperscale|crypto|bitcoin"
    s = q.filter(pl.col("name").str.contains(pat).fill_null(False) | pl.col("fuel_technology").str.contains(pat).fill_null(False))
    print(s)
    a = q.filter(pl.col("status") == "active")
    print("active", a.height, "MW", a["capacity_mw"].cast(pl.Float64).sum(), "blank MW", a["capacity_mw"].null_count(), "double ids", a.height - a["queue_id"].n_unique())
    print(q.group_by("status", "iso_status").agg(pl.len(), pl.col("capacity_mw").cast(pl.Float64).sum()).sort("status"))
    print({k: v for k, v in shown().items() if k.startswith("dcq")})


def grids():
    t = scan("grid_peak_vs_capacity").select("entity", "variable", "value", "x_at").collect()
    s = shown()
    for g in ("ERCOT", "PJM", "MISO", "SPP", "CAISO", "NYISO", "ISO-NE"):
        e = "grid_peak_vs_capacity:" + g.lower().replace("-", "").replace("isone", "isone")
        r = {v: (float(x), a) for _, v, x, a in t.filter(pl.col("entity") == e).iter_rows()}
        print(g, r["peak_demand_mw"], r["capacity_mw"][0], "page", s[f"dcgrid|peak_mw|{g}"], s[f"dcgrid|capacity_mw|{g}"])
    ba = {"ERCO": "ERCOT", "PJM": "PJM", "MISO": "MISO", "SWPP": "SPP", "CISO": "CAISO", "NYIS": "NYISO", "ISNE": "ISO-NE"}
    cols = scan("eia860m_operating_generators").collect_schema().names()
    print([c for c in cols])
    c = scan("ercot_cdr_reserve_margins").filter(pl.col("variable") == "reserve_margin").select("entity", "ts_utc", "value", "node", "vintage").collect().sort("ts_utc")
    print(c.head(12), s["dcgrid|reserve_margin|ERCOT"], ba and "")


def filings():
    rd = lambda p: list(csv.DictReader([x for x in open(p, encoding="utf-8") if not x.startswith("#")]))
    f = json.load(open(SITE + "data/datacenter/utility_filings.json", encoding="utf-8"))
    t = {r["event_id"]: r for r in rd(OUT + "analysis_internal/large_load_utility_filings.csv")}
    pub = {r["id"]: r for r in rd(SITE + "public/datacenter/erw_2026_utility_large_load_filings.csv")}
    s = shown()
    diff = [x["id"] for x in f["lines"] + f["parts"] if not (float(t[x["id"]]["mw"]) == x["mw"] == s[f"llf|{x['id']}|mw"] == float(pub[x["id"]]["mw"])
            and t[x["id"]]["event_date"] == x["filed"] and t[x["id"]]["status"] == x["stage"] and t[x["id"]]["source_url"] == x["url"])]
    print("drawn figures", len(f["lines"]) + len(f["parts"]), "differ from their row:", diff)
    drawn = {t[x["id"]]["x_parent"] for x in f["lines"]}
    own = [r for r in t.values() if r["mw"] and r["x_whose"].startswith("the company's") and not r["x_load_kind"].startswith("not data centers")]
    print("rows", len(own), "not sure", sum(1 for r in pub.values() if r["not_sure"]))
    print("parents with figures, none drawn:", sorted({r["x_parent"] for r in own} - drawn))
    cell = {(x["company"], x["stage"]) for x in f["lines"]}
    for r in own:   # a cell drawn "none stated" though the newest half year's filings hold a figure of that stage
        for who, name in (("Commonwealth Edison", "ComEd"), ("CenterPoint Houston", "CenterPoint Houston"), ("Ohio Power", "AEP Ohio"), ("Virginia Electric", "Dominion Energy Virginia")):
            if r["parties"].startswith(who) and r["status"] in ("asked", "in study", "under agreement", "in service") and (name, r["status"]) not in cell and r["event_date"] >= "2026":
                print("  drawn 'none stated':", name, r["status"], r["mw"], r["event_date"], r["x_measure_words"][:60])
    rules = json.load(open(SITE + "data/siting/large_load_rules.json", encoding="utf-8"))["rules"]
    for words, st in (("DTE Electric", "MI"), ("Kentucky Power", "KY"), ("Consumers Energy", "MI"), ("Northern Indiana Public Service", "IN")):
        print(words, [(r["utility"], re.split(r" \(|, ", r["name"])[0]) for r in rules if words in r["utility"] and st in r["state"]])
    print([(r["utility"][:60], r["state"]) for r in rules if re.search("NIPSCO|Consumers|Indiana Pub", r["utility"] + r["name"])])


if __name__ == "__main__":
    for k in sys.argv[1:] or ("filings", "queue", "grids", "prices"):
        print("==", k)
        globals()[k]()
