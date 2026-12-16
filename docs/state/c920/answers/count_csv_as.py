"""Chain 920, Part AS, route 2: the headline figures of q841 to q860 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAS.json).

Written from questions_as.md and the tables' shapes and parts (runs/c920/shapes_as1.txt, shapes_as2.txt and parts_as2.txt,
read after the questions were committed) before route 1's code was written, as rounds Y19 to Y42 asked:
- Each figure is defined on its own; every series is matched to the header's own name for it; no total row is summed with its parts.
- A superlative is taken over the whole table; part of a year is set only against the same part of other years.
- Every part column of a table was listed whole before a figure was defined, and the days each year holds before two years compared.
- Since round Y41: "this December" is set against the same calendar days of December 2025, and the last day held is named.
- Since round Y42: a share is taken only over the hours or days that hold both its parts, and they are counted.
Days are local: Central for ERCOT and SPP, Pacific for CAISO; UTC for the EIA-930 tables and the nuclear table (daily, UTC dated).
Answered in part, each by name, where the table does not hold what the question asks:
- q841: eia930_all_generation begins 26 August 2026: 1 to 14 December 2026 (UTC, the last whole day held) against September 2026.
- q842: resource nodes only (x_point_type RN); the hub is ERCOT's hub average (HB_HUBAVG).
- q843: the table's nine places are seven CAISO pricing points and SPP's two hubs; day-ahead congestion component.
- q844: a limit is counted in an hour when it holds a row (a binding hour, any shadow price); CAISO and SPP, day-ahead.
- q845, q846: 1 to 12 December, local, each year (the last whole day held in 2026); SPP's own footprint (spp:SPP), its
  western part (spp:SWPW, held only in 2026) given apart.
- q848: the table begins 27 September 2026: 1 to 15 December 2026 against 1 to 15 November 2026; ERCOT's next-day (24-hour) forecast.
- q849: 1 to 11 December, Pacific, each year (the last whole day held in 2026); the five areas (TACs), the system total apart.
- q850: eia930_subba_demand_hourly begins 16 September 2026: no December 2025. 1 to 13 December 2026 (UTC) against 1 to 13
  November 2026; a piece counts when it holds every hour of both spans.
- q851: eia930_all_emissions ends 17 November 2026: no December. 1 to 17 November (UTC), 2026 against 2025.
- q852: real-time prices are held for four load zones only (Houston, North, South, West); 1 to 12 December, Central, each year.
- q853: ERCOT's queue holds active and completed projects only (no withdrawn): those dated 1 January to 14 December, each year.
- q854: SPP's queue, every request, withdrawn ones included, dated 1 January to 7 December (its retrieval day), each year; the
  kind is the part of fuel_technology before " - ".
- q855: CAISO's queue holds no request dated after 2023: the latest date held and the last year's count are given.
- q856: the latest forecast held for each airport, its hours from its retrieval on.
- q857: every reactor in the table (95 each day), outage over capacity summed, 1 to 15 December (UTC), each year.
- q858: the table holds October and November 2026 only: the median evening less midday price (peak_minus_midday_median).
- q859: the seven ISO grids; a negative total interchange is a net import; 1 to 14 December (UTC), the days held in both years.
- q860: ercot_wind_solar_hsl_hourly begins 28 September 2026: no December 2025. 1 to 15 December 2026 (Central) against
  November 2026; an hour counts when it holds both wind's and solar's limit.

Usage: python count_csv_as.py [--only q841,q845,...]   Writes count_check_as.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_as_cache.json).
"""
import collections, csv, datetime, json, os, statistics, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_as_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
CT = ZoneInfo("America/Chicago")
PT = ZoneInfo("America/Los_Angeles")
ISO7 = ["CISO", "ERCO", "ISNE", "MISO", "NYIS", "PJM", "SWPP"]


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def utc(s):
    return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)


def loc(s, tz):
    return utc(s).astimezone(tz)


def pct(a, b):
    return 100 * (a / b - 1)


# ---------------- AS1
def q841():
    v = collections.defaultdict(dict)
    for r in rows("eia930_all_generation"):
        if r["entity"] == "eia930:US48" and r["value"] != "":
            v[r["variable"]][r["ts_utc"]] = float(r["value"])
    put("q841", "last_hour", max(v["net_generation_mw"]))
    spans = {"dec": ("2026-12-01", "2026-12-14"), "sep": ("2026-09-01", "2026-09-30")}
    fuels = sorted(k for k in v if k != "net_generation_mw")
    for s, (a, b) in spans.items():
        hrs = [t for t in v["net_generation_mw"] if a <= t[:10] <= b]
        put("q841", f"{s}_hours", len(hrs))
        tot = sum(v["net_generation_mw"][t] for t in hrs)
        put("q841", f"{s}_total_mwh", tot)
        sh = {}
        for fu in fuels:
            x = sum(v[fu].get(t, 0.0) for t in hrs)
            sh[fu] = 100 * x / tot
            put("q841", f"{s}_{fu[15:-3]}_share_pct", sh[fu])
        put("q841", f"{s}_top_fuel", max(fuels, key=lambda z: (sh[z], z))[15:-3])
    put("q841", "gas_share_change_pts", R2["q841"]["dec_natural_gas_share_pct"] - R2["q841"]["sep_natural_gas_share_pct"])
    put("q841", "wind_share_change_pts", R2["q841"]["dec_wind_share_pct"] - R2["q841"]["sep_wind_share_pct"])
    put("q841", "solar_share_change_pts", R2["q841"]["dec_solar_share_pct"] - R2["q841"]["sep_solar_share_pct"])


def q842():
    s = collections.defaultdict(float); n = collections.Counter(); typ = {}
    for r in rows("ercot_rtm_node_prices"):
        if r["value"] == "":
            continue
        d = loc(r["ts_utc"], CT).date().isoformat()
        if "2026-12-01" <= d <= "2026-12-15":
            s[r["entity"]] += float(r["value"]); n[r["entity"]] += 1; typ[r["entity"]] = r["x_point_type"]
    m = {e: s[e] / n[e] for e in s}
    rn = [e for e in m if typ[e] == "RN"]
    put("q842", "nodes", len(rn)); put("q842", "intervals_hub", n["ercot:HB_HUBAVG"])
    top = max(rn, key=lambda e: (m[e], e)); low = min(rn, key=lambda e: (m[e], e))
    put("q842", "top_node", top); put("q842", "top_mean", m[top]); put("q842", "top_intervals", n[top])
    put("q842", "hub_mean", m["ercot:HB_HUBAVG"]); put("q842", "top_minus_hub", m[top] - m["ercot:HB_HUBAVG"])
    put("q842", "low_node", low); put("q842", "low_mean", m[low])
    for h in ("HB_HOUSTON", "HB_NORTH", "HB_PAN", "HB_SOUTH", "HB_WEST"):
        put("q842", f"{h}_mean", m[f"ercot:{h}"])
    put("q842", "nodes_above_hub", sum(m[e] > m["ercot:HB_HUBAVG"] for e in rn))


def q843():
    v = collections.defaultdict(list)
    for r in rows("price_congestion_hourly"):
        if r["variable"] != "congestion_dam" or r["value"] == "":
            continue
        tz = PT if r["market"] == "caiso_dam" else CT
        d = loc(r["ts_utc"], tz).date().isoformat()
        if d[5:] <= "12-15" and d[5:] >= "12-01" and d[:4] in ("2025", "2026"):
            v[(r["entity"], d[:4])].append(float(r["value"]))
    es = sorted({e for e, _ in v})
    for e in es:
        k = e.split(":")[1]
        for y in ("2025", "2026"):
            put("q843", f"{k}_mean_{y}", statistics.mean(v[(e, y)])); put("q843", f"{k}_hours_{y}", len(v[(e, y)]))
    top = max(es, key=lambda e: (statistics.mean(v[(e, "2026")]), e))
    put("q843", "top_2026", top.split(":")[1])
    put("q843", "top_2025", max(es, key=lambda e: (statistics.mean(v[(e, "2025")]), e)).split(":")[1])
    put("q843", "lowest_2026", min(es, key=lambda e: (statistics.mean(v[(e, "2026")]), e)).split(":")[1])


def q844():
    h = collections.defaultdict(set); sp = collections.defaultdict(float)
    for r in rows("constraints_binding_hourly"):
        tz = PT if r["market"] == "caiso_dam" else CT
        t = r["ts_utc"]
        if not ("2025-11-30" <= t[:10] <= "2025-12-16" or "2026-11-30" <= t[:10] <= "2026-12-16"):
            continue
        d = loc(t, tz).date().isoformat()
        if "12-01" <= d[5:] <= "12-15":
            h[(r["market"], r["entity"], d[:4])].add(t)
            if r["value"] != "":
                sp[(r["market"], r["entity"], d[:4])] += abs(float(r["value"]))
    for mk in ("caiso_dam", "spp_dam"):
        for y in ("2025", "2026"):
            ks = [k for k in h if k[0] == mk and k[2] == y]
            put("q844", f"{mk}_limits_{y}", len(ks))
            put("q844", f"{mk}_limit_hours_{y}", sum(len(h[k]) for k in ks))
            top = max(ks, key=lambda k: (len(h[k]), k[1]))
            put("q844", f"{mk}_top_{y}", top[1]); put("q844", f"{mk}_top_hours_{y}", len(h[top]))
        t26 = R2["q844"][f"{mk}_top_2026"]
        put("q844", f"{mk}_top2026_hours_2025", len(h.get((mk, t26, "2025"), ())))
    put("q844", "top_overall_2026", max((k for k in h if k[2] == "2026"), key=lambda k: (len(h[k]), k[1]))[1])


def dam(table, ent, tz, q):
    v = collections.defaultdict(float); n = collections.Counter()
    for r in rows(table):
        if r["value"] == "":
            continue
        d = loc(r["ts_utc"], tz).date().isoformat()
        if "12-01" <= d[5:] <= "12-12" and d[:4] in ("2025", "2026"):
            v[(r["entity"], d[:4])] += float(r["value"]); n[(r["entity"], d[:4])] += 1
    for (e, y) in sorted(v):
        k = e.split(":")[1]
        put(q, f"{k}_mwh_{y}", v[(e, y)]); put(q, f"{k}_hours_{y}", n[(e, y)])
    put(q, "change_pct", pct(v[(ent, "2026")], v[(ent, "2025")]))


def q845():
    dam("caiso_dam_cleared_energy", "caiso:system", PT, "q845")


def q846():
    dam("spp_dam_cleared_energy", "spp:SPP", CT, "q846")
    put("q846", "with_swpw_change_pct", pct(R2["q846"]["SPP_mwh_2026"] + R2["q846"]["SWPW_mwh_2026"], R2["q846"]["SPP_mwh_2025"]))


def q847():
    v = collections.defaultdict(lambda: collections.defaultdict(dict))
    for r in rows("caiso_wind_solar_forecast"):
        if r["value"] == "" or r["variable"] not in ("solar_actual_mw", "solar_forecast_dam_mw"):
            continue
        d = loc(r["ts_utc"], PT).date().isoformat()
        if "12-01" <= d[5:] <= "12-15" and d[:4] in ("2025", "2026"):
            v[d[:4]][(r["ts_utc"], r["entity"])][r["variable"]] = float(r["value"])
    for y in ("2025", "2026"):
        hz = collections.defaultdict(lambda: [0.0, 0.0, 0])
        for (t, e), x in v[y].items():
            if "solar_actual_mw" in x and "solar_forecast_dam_mw" in x:
                hz[t][0] += x["solar_actual_mw"]; hz[t][1] += x["solar_forecast_dam_mw"]; hz[t][2] += 1
        hrs = [t for t, z in hz.items() if z[2] == 3 and (z[0] > 0 or z[1] > 0)]
        act = sum(hz[t][0] for t in hrs); err = sum(abs(hz[t][1] - hz[t][0]) for t in hrs); bias = sum(hz[t][1] - hz[t][0] for t in hrs)
        put("q847", f"hours_{y}", len(hrs)); put("q847", f"actual_mwh_{y}", act)
        put("q847", f"miss_pct_{y}", 100 * err / act); put("q847", f"bias_pct_{y}", 100 * bias / act)


def q848():
    v = collections.defaultdict(dict)
    for r in rows("ercot_wind_solar_forecast"):
        if r["value"] != "" and r["variable"] in ("wind_actual_mw", "wind_forecast_24h_mw"):
            v[r["ts_utc"]][r["variable"]] = float(r["value"])
    for s, (a, b) in {"dec": ("2026-12-01", "2026-12-15"), "nov": ("2026-11-01", "2026-11-15")}.items():
        hrs = [t for t, x in v.items() if len(x) == 2 and a <= loc(t, CT).date().isoformat() <= b]
        act = sum(v[t]["wind_actual_mw"] for t in hrs)
        put("q848", f"{s}_hours", len(hrs)); put("q848", f"{s}_actual_mean_mw", act / len(hrs))
        put("q848", f"{s}_miss_pct", 100 * sum(abs(v[t]["wind_forecast_24h_mw"] - v[t]["wind_actual_mw"]) for t in hrs) / act)
        put("q848", f"{s}_bias_pct", 100 * sum(v[t]["wind_forecast_24h_mw"] - v[t]["wind_actual_mw"] for t in hrs) / act)
        put("q848", f"{s}_max_miss_mw", max(abs(v[t]["wind_forecast_24h_mw"] - v[t]["wind_actual_mw"]) for t in hrs))


def q849():
    v = collections.defaultdict(float); n = collections.Counter()
    for r in rows("caiso_area_load_hourly"):
        if r["value"] == "":
            continue
        d = loc(r["ts_utc"], PT).date().isoformat()
        if "12-01" <= d[5:] <= "12-11" and d[:4] in ("2025", "2026"):
            v[(r["entity"], d[:4])] += float(r["value"]); n[(r["entity"], d[:4])] += 1
    es = sorted({e for e, _ in v})
    for e in es:
        k = e.split(":")[1]
        for y in ("2025", "2026"):
            put("q849", f"{k}_mwh_{y}", v[(e, y)]); put("q849", f"{k}_hours_{y}", n[(e, y)])
        put("q849", f"{k}_change_mwh", v[(e, "2026")] - v[(e, "2025")]); put("q849", f"{k}_change_pct", pct(v[(e, "2026")], v[(e, "2025")]))
    ar = [e for e in es if e != "caiso:system"]
    put("q849", "top_area_mwh", max(ar, key=lambda e: (v[(e, "2026")] - v[(e, "2025")], e)).split(":")[1])
    put("q849", "top_area_pct", max(ar, key=lambda e: (v[(e, "2026")] / v[(e, "2025")], e)).split(":")[1])
    put("q849", "areas_sum_equals_system_pct_2026", 100 * sum(v[(e, "2026")] for e in ar) / v[("caiso:system", "2026")])


def q850():
    v = collections.defaultdict(dict); name = {}
    for r in rows("eia930_subba_demand_hourly"):
        if r["value"] != "" and r["variable"] == "demand_mw":
            v[r["entity"]][r["ts_utc"]] = float(r["value"]); name[r["entity"]] = r["node"]
    sp = {"dec": ("2026-12-01", "2026-12-13"), "nov": ("2026-11-01", "2026-11-13")}
    full = {s: 13 * 24 for s in sp}
    tot = {}
    for e in v:
        c = {s: [x for t, x in v[e].items() if a <= t[:10] <= b] for s, (a, b) in sp.items()}
        if all(len(c[s]) == full[s] for s in sp):
            tot[e] = (sum(c["nov"]), sum(c["dec"]))
    put("q850", "pieces", len(v)); put("q850", "pieces_whole", len(tot))
    ok = [e for e in tot if tot[e][0] > 0]
    top = max(ok, key=lambda e: (tot[e][1] - tot[e][0], e)); topp = max(ok, key=lambda e: (tot[e][1] / tot[e][0], e))
    put("q850", "top_mwh", top); put("q850", "top_mwh_change", tot[top][1] - tot[top][0]); put("q850", "top_mwh_change_pct", pct(tot[top][1], tot[top][0]))
    put("q850", "top_pct", topp); put("q850", "top_pct_change", pct(tot[topp][1], tot[topp][0])); put("q850", "top_pct_nov_mwh", tot[topp][0])
    big = [e for e in ok if tot[e][0] / (13 * 24) >= 1000]
    topb = max(big, key=lambda e: (tot[e][1] / tot[e][0], e))
    put("q850", "pieces_1gw", len(big)); put("q850", "top_pct_1gw", topb); put("q850", "top_pct_1gw_change", pct(tot[topb][1], tot[topb][0]))
    put("q850", "pieces_fell", sum(tot[e][1] < tot[e][0] for e in ok))


def q851():
    v = collections.defaultdict(float); n = collections.Counter(); last = ""
    for r in rows("eia930_all_emissions"):
        if r["entity"] == "eia930:US48" and r["value"] != "":
            if r["variable"] == "co2_emissions_generated":
                last = max(last, r["ts_utc"])
            if "11-01" <= r["ts_utc"][5:10] <= "11-17" and r["ts_utc"][:4] in ("2025", "2026"):
                v[(r["variable"], r["ts_utc"][:4])] += float(r["value"]); n[(r["variable"], r["ts_utc"][:4])] += 1
    put("q851", "last_hour", last)
    for k in ("co2_emissions_generated", "co2_emissions_coal", "co2_emissions_natural_gas"):
        for y in ("2025", "2026"):
            put("q851", f"{k}_t_{y}", v[(k, y)]); put("q851", f"{k}_hours_{y}", n[(k, y)])
        put("q851", f"{k}_change_pct", pct(v[(k, "2026")], v[(k, "2025")]))


def q852():
    v = collections.defaultdict(list); dy = collections.defaultdict(list)
    for r in rows("ercot_zone_prices_history"):
        if r["variable"] != "spp_rtm" or r["value"] == "":
            continue
        d = loc(r["ts_utc"], CT).date().isoformat()
        if "12-01" <= d[5:] <= "12-12" and d[:4] in ("2025", "2026"):
            v[(r["entity"], d[:4])].append(float(r["value"])); dy[(r["entity"], d)].append(float(r["value"]))
    for (e, d), x in dy.items():   # round Y43's charts: each day's mean, and each year's median and quarter-hours above $100
        put("q852", f"{e.split(':')[1]}_day_{d}", statistics.mean(x))
    for (e, y), x in v.items():
        put("q852", f"{e.split(':')[1]}_median_{y}", statistics.median(x)); put("q852", f"{e.split(':')[1]}_above100_{y}", sum(z > 100 for z in x))
    es = sorted({e for e, _ in v})
    for e in es:
        k = e.split(":")[1]
        for y in ("2025", "2026"):
            put("q852", f"{k}_mean_{y}", statistics.mean(v[(e, y)])); put("q852", f"{k}_intervals_{y}", len(v[(e, y)]))
            put("q852", f"{k}_max_{y}", max(v[(e, y)]))
        put("q852", f"{k}_change_pct", pct(statistics.mean(v[(e, "2026")]), statistics.mean(v[(e, "2025")])))
    put("q852", "top_2026", max(es, key=lambda e: (statistics.mean(v[(e, "2026")]), e)).split(":")[1])
    put("q852", "top_2025", max(es, key=lambda e: (statistics.mean(v[(e, "2025")]), e)).split(":")[1])
    put("q852", "zones", len(es))


# ---------------- AS2
def kind_ercot(f):
    return {"Other - Battery Energy Storage": "battery"}.get(f) or {"Solar": "solar", "Wind": "wind", "Gas": "gas"}.get(f.split(" - ")[0], "other")


def kind_spp(f):
    k = f.split(" - ")[0].strip()
    return "Wind" if k.lower() == "wind" else "(blank)" if k == "" else k


def queue(q, table, kind, last_md):
    v = collections.defaultdict(float); n = collections.Counter(); kinds = set(); mo = collections.defaultdict(float)
    for r in rows(table):
        d = r["queue_date"]
        if d[:4] in ("2025", "2026") and d[5:10] <= last_md:
            k = kind(r["fuel_technology"]); kinds.add(k)
            mo[(k, d[:7])] += float(r["capacity_mw"] or 0)   # round Y43's charts: MW requested each month, by kind
            v[(k, d[:4])] += float(r["capacity_mw"] or 0); n[(k, d[:4])] += 1
            v[("all", d[:4])] += float(r["capacity_mw"] or 0); n[("all", d[:4])] += 1
    for k in sorted(kinds) + ["all"]:
        for y in ("2025", "2026"):
            put(q, f"{k}_mw_{y}", v[(k, y)]); put(q, f"{k}_n_{y}", n[(k, y)])
    put(q, "top_kind_2026", max(kinds, key=lambda k: (v[(k, "2026")], k)))
    put(q, "top_kind_2025", max(kinds, key=lambda k: (v[(k, "2025")], k)))
    put(q, "all_change_pct", pct(v[("all", "2026")], v[("all", "2025")]))
    for k in sorted(kinds):
        for y in ("2025", "2026"):
            for m in range(1, 13):
                put(q, f"{k}_mw_{y}-{m:02d}", mo[(k, f"{y}-{m:02d}")])


def q853():
    queue("q853", "ercot_interconnection_queue", kind_ercot, "12-14")


def q854():
    queue("q854", "spp_interconnection_queue", kind_spp, "12-07")


def q855():
    ds = [r["queue_date"] for r in rows("caiso_interconnection_queue") if r["queue_date"]]
    put("q855", "latest_queue_date", max(ds)); put("q855", "requests_2025", sum(d[:4] == "2025" for d in ds))
    put("q855", "requests_2026", sum(d[:4] == "2026" for d in ds))
    ly = max(ds)[:4]
    put("q855", "latest_year", ly); put("q855", "requests_latest_year", sum(d[:4] == ly for d in ds))
    put("q855", "requests_2021", sum(d[:4] == "2021" for d in ds))


# ---------------- AS3
def q856():
    last = {}; v = collections.defaultdict(list)
    rs = [r for r in rows("weather_forecast_hourly") if r["variable"] == "temperature_f" and r["value"] != ""]
    for r in rs:
        e = r["entity"]
        if e not in last or r["retrieved_at"] > last[e]:
            last[e] = r["retrieved_at"]
    for r in rs:
        if r["retrieved_at"] == last[r["entity"]] and r["ts_utc"] >= r["retrieved_at"][:13] + ":00:00Z":
            v[(r["entity"].split(":")[1], r["node"])].append((float(r["value"]), r["ts_utc"]))
    for (s, g), x in sorted(v.items()):
        lo = min(x)
        put("q856", f"{s}_grid", g); put("q856", f"{s}_retrieved", last["nws:" + s])
        put("q856", f"{s}_min_f", lo[0]); put("q856", f"{s}_min_hour", min(t for a, t in x if a == lo[0]))
        put("q856", f"{s}_hours", len(x)); put("q856", f"{s}_last_hour", max(t for _, t in x))
    st = [s for s, _ in v]
    put("q856", "coldest", min(st, key=lambda s: (R2["q856"][f"{s}_min_f"], s)))
    put("q856", "mildest", max(st, key=lambda s: (R2["q856"][f"{s}_min_f"], s)))


def q857():
    c = collections.defaultdict(float); o = collections.defaultdict(float); n = collections.Counter()
    dd = collections.defaultdict(lambda: collections.defaultdict(float))
    for r in rows("eia_nuclear_outages_generator_daily"):
        d = r["ts_utc"][:10]
        if "12-01" <= d[5:] <= "12-15" and d[:4] in ("2025", "2026") and r["value"] != "":
            if r["variable"] == "capacity":
                c[d] += float(r["value"]); n[d] += 1
            elif r["variable"] == "outage":
                o[d] += float(r["value"]); dd[d[:4]][r["node"]] += float(r["value"])
    for y in ("2025", "2026"):
        ds = sorted(d for d in c if d[:4] == y)
        put("q857", f"days_{y}", len(ds)); put("q857", f"reactors_{y}", n[ds[0]])
        put("q857", f"outage_share_pct_{y}", 100 * sum(o[d] for d in ds) / sum(c[d] for d in ds))
        put("q857", f"outage_mean_mw_{y}", sum(o[d] for d in ds) / len(ds)); put("q857", f"capacity_mean_mw_{y}", sum(c[d] for d in ds) / len(ds))
        mx = max(ds, key=lambda d: (o[d], d)); put("q857", f"max_day_{y}", mx); put("q857", f"max_day_outage_mw_{y}", o[mx])
        top = max(dd[y], key=lambda k: (dd[y][k], k)); put("q857", f"top_reactor_{y}", top); put("q857", f"top_reactor_mean_mw_{y}", dd[y][top] / len(ds))


def q858():
    v = {}
    for r in rows("ercot_peak_premium_node_monthly"):
        if r["variable"] == "peak_minus_midday_median" and r["value"] != "":
            v[(r["entity"], r["ts_utc"][:7])] = float(r["value"])
    es = sorted({e for e, _ in v if (e, "2026-10") in v and (e, "2026-11") in v})
    put("q858", "nodes", len(es))
    top = max(es, key=lambda e: (v[(e, "2026-11")], e))
    put("q858", "top_nov", top); put("q858", "top_nov_value", v[(top, "2026-11")]); put("q858", "top_nov_oct_value", v[(top, "2026-10")])
    topo = max(es, key=lambda e: (v[(e, "2026-10")], e)); put("q858", "top_oct", topo); put("q858", "top_oct_value", v[(topo, "2026-10")])
    put("q858", "median_nov", statistics.median(v[(e, "2026-11")] for e in es)); put("q858", "median_oct", statistics.median(v[(e, "2026-10")] for e in es))
    put("q858", "nodes_up", sum(v[(e, "2026-11")] > v[(e, "2026-10")] for e in es))
    put("q858", "hub_nov", v[("ercot:HB_HUBAVG", "2026-11")]); put("q858", "hub_oct", v[("ercot:HB_HUBAVG", "2026-10")])


def q859():
    v = {}
    for r in rows("eia930_daily_total_interchange"):
        b = r["entity"].split(":")[1]
        if b in ISO7 and r["value"] != "" and "12-01" <= r["ts_utc"][5:10] <= "12-14" and r["ts_utc"][:4] in ("2025", "2026"):
            v[(b, r["ts_utc"][:10])] = float(r["value"])
    tot = {}
    for b in ISO7:
        both = [md for md in (f"12-{i:02d}" for i in range(1, 15)) if (b, "2025-" + md) in v and (b, "2026-" + md) in v]
        put("q859", f"{b}_days", len(both))
        for y in ("2025", "2026"):
            tot[(b, y)] = sum(v[(b, f"{y}-{md}")] for md in both)
            put("q859", f"{b}_mwh_{y}", tot[(b, y)])
    put("q859", "top_importer_2026", min(ISO7, key=lambda b: (tot[(b, "2026")], b)))
    put("q859", "top_importer_2025", min(ISO7, key=lambda b: (tot[(b, "2025")], b)))
    put("q859", "top_exporter_2026", max(ISO7, key=lambda b: (tot[(b, "2026")], b)))


def q860():
    v = collections.defaultdict(dict)
    for r in rows("ercot_wind_solar_hsl_hourly"):
        if r["entity"] == "ercot:system" and r["variable"] in ("wind_hsl_mw", "solar_hsl_mw") and r["value"] != "":
            v[r["ts_utc"]][r["variable"]] = float(r["value"])
    put("q860", "last_hour", max(v))
    for s, (a, b) in {"dec": ("2026-12-01", "2026-12-15"), "nov": ("2026-11-01", "2026-11-30")}.items():
        hrs = [t for t, x in v.items() if len(x) == 2 and a <= loc(t, CT).date().isoformat() <= b]
        tot = {t: v[t]["wind_hsl_mw"] + v[t]["solar_hsl_mw"] for t in hrs}
        lo = min(hrs, key=lambda t: (tot[t], t)); hi = max(hrs, key=lambda t: (tot[t], t))
        put("q860", f"{s}_hours", len(hrs)); put("q860", f"{s}_min_hour", lo); put("q860", f"{s}_min_mw", tot[lo])
        put("q860", f"{s}_min_wind_mw", v[lo]["wind_hsl_mw"]); put("q860", f"{s}_min_solar_mw", v[lo]["solar_hsl_mw"])
        put("q860", f"{s}_max_mw", tot[hi]); put("q860", f"{s}_mean_mw", statistics.mean(tot.values()))


ALL = {f"q{k}": globals()[f"q{k}"] for k in range(841, 861)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))   # after each question, so a failure keeps the ones before it

    p = os.path.join(HERE, "answersAS.json")
    r1 = {a_["id"]: a_ for a_ in json.load(open(p, encoding="utf-8"))["answers"]} if os.path.exists(p) else {}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            if isinstance(v, (str, bool)):
                ok_ = e_ == v
            else:
                ok_ = e_ is not None and not isinstance(e_, (str, bool)) and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_as.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
