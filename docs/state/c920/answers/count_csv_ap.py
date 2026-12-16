"""Chain 920, Part AP, route 2: the headline figures of q781 to q800 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAP.json).

Written from questions_ap.md and the tables' shapes and parts (runs/c920/shapes_ap1.txt and shapes_ap2.txt, read after the
questions were committed) before route 1's code was written, as rounds Y19 to Y39 asked:
- Each figure is defined on its own; every series is matched to the header's own name for it; no total row is summed with its parts.
- A superlative is taken over the whole table; part of a year is set only against the same part of other years.
- Every part column of a table was listed whole before a figure was defined, and the months each year holds before a span of years.
- A count that leaves out rows without a year, a place or a figure says how many it leaves out.
Windows: "the shortest days" are 14 to 28 December and "the longest days" 14 to 28 June, local days of the grid.
Refused as asked, by name, where the table does not hold what the question asks:
- q794: battery_sourced_ranges holds the published cases of a battery's costs and assumptions (NLR's 2025 ATB), not what a battery
  earns. The figures are the spread of the 4-hour battery's capital cost, low case to high.
- q797: resource_layer_features carries no state (geo is US for every row). The figures are the rows of each layer and kind.
- q798: attention_story_links links each story to its classification, not one story to another. The figures are the stories
  classified, their weeks and their sectors.
- q799: forecast_tool_parameters holds capital costs, their location factors, JEDI's taxable shares and the gas plant's fuel
  defaults; no term ties demand to temperature. The figures are the highest and lowest location factor and where they stand.
Answered in part:
- q784: the profile table holds the seven ISO grids, not the lower 48: their sum, month by month, in the latest calendar year
  whose twelve months all hold the seven (December 2025 does not).
- q786: the table gives Ireland's net electricity output, not its use.
- q789: node_basis_summary holds the spread of the points' basis by month and class, not the points by name: the 10th percentile
  (the points furthest below the hub) by month and class, day-ahead, every month held.
- q791: the congestion table holds SPP's two hubs and CAISO's seven points only.
- q792: the docket number's first two digits are the year an application was filed; the summary is as of 30 September 2026.
- q793: the queue summary gives the MW of requests entered each year, the newest 2025, not the change in a queue's size.
- q795 and q800: a county is in a balancing authority when EIA-861 lists a utility of that authority in it (x_bas).

Usage: python count_csv_ap.py [--only q781,q785,...]   Writes count_check_ap.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_ap_cache.json).
"""
import collections, csv, datetime, json, os, re, statistics, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_ap_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
CT = ZoneInfo("America/Chicago")
BRU = ZoneInfo("Europe/Brussels")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def utc(s):
    return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)


def in_window(d, month):
    """d a date; True when it falls 14 to 28 of the month."""
    return d.month == month and 14 <= d.day <= 28


# ---------------- PA
def q781():
    m = collections.defaultdict(float); days = collections.Counter()
    for r in rows("caiso_curtailment_intervals"):
        if r["variable"] in ("curtailed_solar_day_mwh", "curtailed_wind_day_mwh") and r["value"] != "":
            y, mo = int(r["ts_utc"][:4]), int(r["ts_utc"][5:7])
            m[(y, mo)] += float(r["value"])
            if r["variable"] == "curtailed_solar_day_mwh":
                days[(y, mo)] += 1
    for y in range(2019, 2026):
        put("q781", f"dec_mwh_{y}", m[(y, 12)]); put("q781", f"apr_mwh_{y}", m[(y, 4)])
        put("q781", f"dec_days_{y}", days[(y, 12)]); put("q781", f"apr_days_{y}", days[(y, 4)])
        put("q781", f"dec_share_of_apr_pct_{y}", 100 * m[(y, 12)] / m[(y, 4)])
    put("q781", "apr_mwh_2026", m[(2026, 4)])


def q782():
    v = collections.defaultdict(list)
    for r in rows("storage_daily_cycle"):
        if r["entity"] not in ("caiso:ISO", "eia930:ERCO") or r["variable"] not in ("peak_discharge_hour", "mwh_discharged") or r["value"] == "":
            continue
        d = datetime.date.fromisoformat(r["ts_utc"][:10])
        for mo, w in ((12, "dec"), (6, "jun")):
            if in_window(d, mo):
                v[(r["entity"].split(":")[1], w, d.year, r["variable"])].append(float(r["value"]))
    for g in ("ISO", "ERCO"):
        for w, ys in (("dec", (2024, 2025)), ("jun", (2025, 2026))):
            for y in ys:
                h = v[(g, w, y, "peak_discharge_hour")]; e = v[(g, w, y, "mwh_discharged")]
                put("q782", f"{g}_{w}{y}_days", len(h))
                if h:
                    put("q782", f"{g}_{w}{y}_median_peak_hour", statistics.median(h))
                    cnt = collections.Counter(h)
                    put("q782", f"{g}_{w}{y}_mode_peak_hour", min(cnt, key=lambda x: (-cnt[x], x)))   # ties: the earliest hour
                if e:
                    put("q782", f"{g}_{w}{y}_mean_mwh_discharged", statistics.mean(e))


def q783():
    s = collections.defaultdict(float); n = collections.Counter()
    for r in rows("ercot_wind_solar_output_hourly"):
        if r["value"] == "":
            continue
        d = utc(r["ts_utc"]).astimezone(CT).date()
        for mo, w in ((12, "dec"), (6, "jun")):
            if in_window(d, mo):
                k = "wind" if r["variable"] == "wind_generation_mw" else "solar"
                s[(w, d.year, k)] += float(r["value"]); n[(w, d.year, k)] += 1
    for y in (2023, 2024, 2025):
        for w in ("dec", "jun"):
            put("q783", f"{w}{y}_wind_mwh", s[(w, y, "wind")]); put("q783", f"{w}{y}_solar_mwh", s[(w, y, "solar")])
            put("q783", f"{w}{y}_hours", n[(w, y, "wind")])
            put("q783", f"{w}{y}_wind_over_solar", s[(w, y, "wind")] / s[(w, y, "solar")])


def q784():
    sol = collections.defaultdict(float); net = collections.defaultdict(float); isos = collections.defaultdict(set)
    for r in rows("generation_mix_hourly_profile"):
        if r["variable"] in ("solar_mwh", "net_generation_mwh") and r["value"] != "":
            k = r["ts_utc"][:7]
            (sol if r["variable"] == "solar_mwh" else net)[k] += float(r["value"])
            if r["variable"] == "net_generation_mwh":
                isos[k].add(r["entity"])
    whole = sorted(k for k in isos if len(isos[k]) == 7)
    # the latest calendar year whose twelve months all hold the seven grids (December 2025, February and May 2026 do not)
    yr = max(y for y in range(2019, 2027) if all(f"{y}-{m_:02d}" in whole for m_ in range(1, 13)))
    last12 = [f"{yr}-{m_:02d}" for m_ in range(1, 13)]
    put("q784", "months_all_seven", len(whole)); put("q784", "year", yr)
    put("q784", "missing_since", ";".join(sorted(k for k in isos if k >= f"{yr + 1}-01" and len(isos[k]) < 7)))
    sh = {k: 100 * sol[k] / net[k] for k in last12}
    lo = min(last12, key=lambda k: (sh[k], k)); hi = max(last12, key=lambda k: (sh[k], k))
    put("q784", "lowest_month", lo); put("q784", "lowest_share_pct", sh[lo]); put("q784", "highest_month", hi); put("q784", "highest_share_pct", sh[hi])
    for k in last12:
        put("q784", f"share_pct_{k}", sh[k])
    for y in range(2019, 2026):
        k = f"{y}-12"
        if k in isos and len(isos[k]) == 7:
            put("q784", f"dec_share_pct_{y}", 100 * sol[k] / net[k])


# ---------------- PB
def q785():
    m = collections.defaultdict(float)
    for r in rows("epe_brazil_consumption_monthly"):
        e = r["entity"].split(":")
        if r["variable"] == "consumption" and e[4] == "residencial" and r["value"] != "":
            m[r["ts_utc"][:7]] += float(r["value"])
    above = 0
    for y in range(2011, 2026):
        d, j = m[f"{y}-12"], m[f"{y}-06"]
        put("q785", f"dec_mwh_{y}", d); put("q785", f"jun_mwh_{y}", j); put("q785", f"dec_over_jun_pct_{y}", 100 * (d / j - 1))
        above += d > j
    put("q785", "years_dec_above_jun", above); put("q785", "years", 15)
    put("q785", "mean_dec_over_jun_pct", statistics.mean(100 * (m[f"{y}-12"] / m[f"{y}-06"] - 1) for y in range(2011, 2026)))


def q786():
    m = {}
    for r in rows("cso_ireland_electricity_monthly"):
        if r["variable"] == "net_electricity_output" and r["value"] != "":
            m[r["ts_utc"][:7]] = float(r["value"])
    ys = [y for y in range(2000, 2026) if all(f"{y}-{k:02d}" in m for k in range(1, 13))]
    ys = [y for y in ys if y >= 2015]
    put("q786", "years_first", ys[0]); put("q786", "years_last", ys[-1]); put("q786", "years", len(ys))
    mean = {k: statistics.mean(m[f"{y}-{k:02d}"] for y in ys) for k in range(1, 13)}
    hi = max(mean, key=lambda k: (mean[k], -k)); lo = min(mean, key=lambda k: (mean[k], k))
    put("q786", "highest_month", hi); put("q786", "highest_mwh", mean[hi]); put("q786", "lowest_month", lo); put("q786", "lowest_mwh", mean[lo])
    put("q786", "dec_mwh", mean[12]); put("q786", "dec_over_lowest_pct", 100 * (mean[12] / mean[lo] - 1))
    put("q786", "dec_rank", sorted(mean, key=lambda k: -mean[k]).index(12) + 1)
    put("q786", "dec_2025_mwh", m["2025-12"]); put("q786", "jun_2025_mwh", m["2025-06"])
    for k in range(1, 13):
        put("q786", f"mean_mwh_m{k:02d}", mean[k])


def q787():
    s = collections.defaultdict(float); n = collections.Counter()
    for r in rows("energy_charts_belgium_hourly"):
        if r["entity"] != "energy_charts:be:load" or r["variable"] != "load" or r["value"] == "":
            continue
        d = utc(r["ts_utc"]).astimezone(BRU).date()
        if d.month == 12 and (1 <= d.day <= 7 or 25 <= d.day <= 31):
            w = "first" if d.day <= 7 else "xmas"
            s[(d.year, w)] += float(r["value"]); n[(d.year, w)] += 1
    drops = []
    for y in range(2020, 2026):
        a, b = s[(y, "first")] / n[(y, "first")], s[(y, "xmas")] / n[(y, "xmas")]
        put("q787", f"first_week_mw_{y}", a); put("q787", f"xmas_week_mw_{y}", b); put("q787", f"hours_first_{y}", n[(y, "first")]); put("q787", f"hours_xmas_{y}", n[(y, "xmas")])
        put("q787", f"drop_pct_{y}", 100 * (1 - b / a)); drops.append(100 * (1 - b / a))
    put("q787", "mean_drop_pct", statistics.mean(drops))
    put("q787", "largest_drop_year", 2020 + max(range(6), key=lambda i: (drops[i], -i)))


def q788():
    t = list(rows("ercot_4cp_intervals"))
    mo = collections.Counter(int(r["x_month"][5:7]) for r in t)
    put("q788", "intervals", len(t)); put("q788", "years", len({r["x_year"] for r in t}))
    for k in range(1, 13):
        put("q788", f"intervals_month_{k:02d}", mo[k])
    put("q788", "winter_intervals", sum(mo[k] for k in (12, 1, 2)))
    top = max(t, key=lambda r: float(r["value"]))
    put("q788", "highest_mw", float(top["value"])); put("q788", "highest_interval_local", top["x_interval_local"])
    hrs = collections.Counter(r["x_interval_local"][11:13] for r in t)
    put("q788", "intervals_hour_16", hrs["16"]); put("q788", "intervals_hour_17", hrs["17"])
    for r in t:
        if r["x_year"] == "2025":
            put("q788", f"y2025_{r['x_month'][5:7]}_mw", float(r["value"]))


# ---------------- PC
def q789():
    v = {}
    for r in rows("node_basis_summary"):
        if r["x_market"] == "dam" and r["value"] != "":
            v[(r["x_class"], r["x_stat"], r["ts_utc"][:7])] = float(r["value"])
    months = sorted({k[2] for k in v if k[1] == "basis_p10"})
    put("q789", "months", len(months)); put("q789", "first_month", months[0]); put("q789", "last_month", months[-1])
    allp = {mo: v[("all", "basis_p10", mo)] for mo in months if ("all", "basis_p10", mo) in v}
    lo = min(allp, key=lambda k: (allp[k], k))
    put("q789", "all_p10_lowest_month", lo); put("q789", "all_p10_lowest", allp[lo])
    put("q789", "all_p10_mean", statistics.mean(allp.values()))
    put("q789", "all_p50_mean", statistics.mean(v[("all", "basis_p50", mo)] for mo in allp))
    cls = ["gas", "solar", "storage", "wind", "zone"]
    m10 = {c: statistics.mean(v[(c, "basis_p10", mo)] for mo in months if (c, "basis_p10", mo) in v) for c in cls}
    for c in cls:
        put("q789", f"{c}_p10_mean", m10[c])
    put("q789", "class_lowest_p10", min(cls, key=lambda c: (m10[c], c)))
    put("q789", "points_last_month", v[("all", "points", months[-1])])


def q790():
    HOL = {"2025-01-01", "2025-01-20", "2025-02-17", "2025-05-26", "2025-06-19", "2025-07-04", "2025-09-01", "2025-10-13", "2025-11-11",
           "2025-11-27", "2025-12-25", "2025-12-24", "2025-12-31"}
    v = collections.defaultdict(dict)
    for r in rows("ercot_as_prices_daily"):
        if r["variable"] == "mcpc_dam_mean" and r["ts_utc"][:4] == "2025" and r["value"] != "":
            v[r["ts_utc"][:10]][r["entity"].split(":")[1]] = float(r["value"])
    P = ["ECRS", "NSPIN", "REGDN", "REGUP", "RRS"]
    full = {d: sum(x[p] for p in P) for d, x in v.items() if all(p in x for p in P)}
    put("q790", "days_all_five", len(full))
    lo = min(full, key=lambda d: (full[d], d))
    put("q790", "cheapest_day", lo); put("q790", "cheapest_sum", full[lo]); put("q790", "cheapest_is_holiday", lo in HOL)
    put("q790", "cheapest_weekday", datetime.date.fromisoformat(lo).strftime("%A"))
    od = sorted(full, key=lambda d: (full[d], d))
    put("q790", "christmas_rank", od.index("2025-12-25") + 1); put("q790", "christmas_sum", full["2025-12-25"])
    put("q790", "median_sum", statistics.median(full.values()))
    put("q790", "holidays_in_cheapest_10", sum(1 for d in od[:10] if d in HOL))
    for p in P:
        dp = min((d for d in v if p in v[d]), key=lambda d: (v[d][p], d))
        put("q790", f"{p}_cheapest_day", dp); put("q790", f"{p}_cheapest", v[dp][p])


def q791():
    v = collections.defaultdict(dict)
    for r in rows("price_congestion_monthly"):
        if r["variable"] == "congestion_mean" and r["ts_utc"][:4] == "2025" and r["value"] != "":
            v[r["entity"]][r["ts_utc"][:7]] = float(r["value"])
    d = {}
    for e, x in v.items():
        if "2025-12" in x and len(x) == 12:
            put("q791", f"dec_{e.split(':')[1]}", x["2025-12"]); put("q791", f"year_mean_{e.split(':')[1]}", statistics.mean(x.values()))
            d[e] = x["2025-12"] - statistics.mean(x.values())
    put("q791", "points", len(d))
    t = max(d, key=lambda e: (d[e], e))
    put("q791", "top", t.split(":")[1]); put("q791", "top_dec_minus_mean", d[t])
    b = min(d, key=lambda e: (d[e], e))
    put("q791", "bottom", b.split(":")[1]); put("q791", "bottom_dec_minus_mean", d[b])


def q792():
    t = list(rows("doe_lng_export_applications"))
    y = collections.Counter("20" + r["entity_id"].split(":")[1][:2] for r in t)
    put("q792", "applications", len(t))
    for k in ("2024", "2025", "2026"):
        put("q792", f"filed_{k}", y[k])
        put("q792", f"filed_{k}_lower48", sum(1 for r in t if r["entity_id"].split(":")[1][:2] == k[2:] and r["x_section"] == "lower48"))
    top = max(y, key=lambda k: (y[k], k))
    put("q792", "busiest_year", top); put("q792", "busiest_year_count", y[top])
    put("q792", "filed_2026_active", sum(1 for r in t if r["entity_id"].split(":")[1][:2] == "26" and r["status"] == "active"))
    put("q792", "filed_2026_planned", sum(1 for r in t if r["entity_id"].split(":")[1][:2] == "26" and r["status"] == "planned"))


def q793():
    v = {}
    for r in rows("interconnection_queue_summary"):
        e = r["entity"].split(":")
        if e[2] == "all" and e[1] != "us" and r["variable"] in ("mw_entered", "requests_entered") and r["value"] != "":
            v[(e[1], r["variable"], r["ts_utc"][:4])] = float(r["value"])
    gs = sorted({k[0] for k in v})
    put("q793", "grids", len(gs))
    for g in gs:
        put("q793", f"{g}_mw_2025", v.get((g, "mw_entered", "2025"), 0.0)); put("q793", f"{g}_mw_2024", v.get((g, "mw_entered", "2024"), 0.0))
        put("q793", f"{g}_requests_2025", v.get((g, "requests_entered", "2025"), 0.0))
    t = max(gs, key=lambda g: (v.get((g, "mw_entered", "2025"), 0.0), g))
    put("q793", "top", t); put("q793", "top_mw_2025", v[(t, "mw_entered", "2025")])
    ch = {g: v.get((g, "mw_entered", "2025"), 0.0) - v.get((g, "mw_entered", "2024"), 0.0) for g in gs}
    c = max(gs, key=lambda g: (ch[g], g))
    put("q793", "top_rise", c); put("q793", "top_rise_mw", ch[c])
    put("q793", "total_mw_2025", sum(v.get((g, "mw_entered", "2025"), 0.0) for g in gs))
    put("q793", "total_mw_2024", sum(v.get((g, "mw_entered", "2024"), 0.0) for g in gs))


def q794():
    v = {}
    for r in rows("battery_sourced_ranges"):
        if r["entity"].startswith("nlr_atb_2025:utility_battery_4h:") and r["variable"] == "capex" and r["value"] != "":
            v[r["x_case"]] = float(r["value"])
    for k in ("low", "mid", "high"):
        put("q794", f"capex_4h_{k}", v[k])
    put("q794", "high_over_low", v["high"] / v["low"])


# ---------------- PD
BA_RE = re.compile(r"([A-Z0-9]+) \(")


def county_bas():
    out = []
    for r in rows("eia_county_region"):
        out.append((r["x_state"], r["name"], r["entity_id"], BA_RE.findall(r["x_bas"])))
    return out


def q795():
    c = county_bas(); s = collections.defaultdict(set)
    for st, _, _, b in c:
        s[st].update(b)
    put("q795", "states", len(s))
    t = max(s, key=lambda k: (len(s[k]), k))
    put("q795", "top", t); put("q795", "top_bas", len(s[t]))
    od = sorted(s, key=lambda k: (-len(s[k]), k))
    put("q795", "second", od[1]); put("q795", "second_bas", len(s[od[1]]))
    put("q795", "states_one_ba", sum(1 for k in s if len(s[k]) == 1))
    put("q795", "median_bas", statistics.median(len(x) for x in s.values()))
    put("q795", "counties_without_ba", sum(1 for _, _, _, b in c if not b))


def q796():
    pairs = set()
    for r in rows("grid_network_links"):
        a, b = r["ba"].upper(), r["x_to_ba"].upper()
        pairs.add((min(a, b), max(a, b)))
    deg = collections.Counter()
    for a, b in pairs:
        deg[a] += 1; deg[b] += 1
    put("q796", "links", len(pairs)); put("q796", "grids", len(deg))
    t = max(deg, key=lambda k: (deg[k], k))
    put("q796", "top", t); put("q796", "top_links", deg[t])
    od = sorted(deg, key=lambda k: (-deg[k], k))
    put("q796", "second", od[1]); put("q796", "second_links", deg[od[1]])
    put("q796", "grids_one_link", sum(1 for k in deg if deg[k] == 1))
    put("q796", "median_links", statistics.median(deg.values()))


def q797():
    lay = collections.Counter(); kind = collections.Counter(); geo = collections.Counter()
    for r in rows("resource_layer_features"):
        lay[r["x_layer"]] += 1; kind[r["x_kind"]] += 1; geo[r["geo"]] += 1
    put("q797", "rows", sum(lay.values())); put("q797", "geos", len(geo)); put("q797", "layers", len(lay))
    for k, n in lay.items():
        put("q797", f"layer_{k}", n)
    put("q797", "grid_cells", kind["grid cell"]); put("q797", "sites", kind["site"])
    t = max(lay, key=lambda k: (lay[k], k))
    put("q797", "top_layer", t)


def q798():
    t = list(rows("attention_story_links"))
    put("q798", "stories", len(t))
    w = collections.Counter(r["week"][:10] for r in t)
    tw = max(w, key=lambda k: (w[k], k))
    put("q798", "top_week", tw); put("q798", "top_week_stories", w[tw])
    en = [r for r in t if r["sector"] != "not_energy"]
    put("q798", "energy_stories", len(en))
    s = collections.Counter(r["sector"] for r in en)
    ts = max(s, key=lambda k: (s[k], k))
    put("q798", "top_sector", ts); put("q798", "top_sector_stories", s[ts])
    put("q798", "opposition_stories", sum(1 for r in t if r["opposition"] == "true"))
    put("q798", "first", min(r["event_date"] for r in t)[:10]); put("q798", "last", max(r["event_date"] for r in t)[:10])


def q799():
    v = []
    for r in rows("forecast_tool_parameters"):
        if r["variable"] == "location_variation" and r["value"] != "":
            v.append((float(r["value"]), r["x_technology"], r["x_place"]))
    put("q799", "location_factors", len(v))
    hi = max(v, key=lambda x: (x[0], x[1], x[2])); lo = min(v, key=lambda x: (x[0], x[1], x[2]))
    put("q799", "highest", hi[0]); put("q799", "highest_technology", hi[1]); put("q799", "highest_place", hi[2])
    put("q799", "lowest", lo[0]); put("q799", "lowest_technology", lo[1]); put("q799", "lowest_place", lo[2])
    put("q799", "places", len({x[2] for x in v})); put("q799", "technologies", len({x[1] for x in v}))


def q800():
    c = county_bas(); n = collections.Counter()
    for _, _, _, b in c:
        for x in set(b):
            n[x] += 1
    t = max(n, key=lambda k: (n[k], k))
    put("q800", "top_ba", t); put("q800", "top_ba_counties", n[t])
    od = sorted(n, key=lambda k: (-n[k], k))
    put("q800", "second_ba", od[1]); put("q800", "second_ba_counties", n[od[1]])
    mx = max(len(set(b)) for _, _, _, b in c)
    tops = sorted(f"{nm}, {st}" for st, nm, _, b in c if len(set(b)) == mx)
    put("q800", "most_bas_in_a_county", mx); put("q800", "counties_with_most", len(tops)); put("q800", "first_county_with_most", tops[0])
    put("q800", "counties", len(c)); put("q800", "counties_shared", sum(1 for _, _, _, b in c if len(set(b)) > 1))


ALL = {f"q{k}": globals()[f"q{k}"] for k in range(781, 801)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))   # after each question, so a failure keeps the ones before it

    p = os.path.join(HERE, "answersAP.json")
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
    open(os.path.join(HERE, "count_check_ap.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
