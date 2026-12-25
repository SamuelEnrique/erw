"""Chain 1003, page /grid (the Lower 48): own recount, read only. Run from the worktree's root:
  OPENBLAS_NUM_THREADS=1 POLARS_MAX_THREADS=4 python docs/state/c1003/code/grid_us48.py
Reads the warehouse tables, the page as served (runs/c1003/pages/) and the publishers' answers saved under
runs/c1003/tmp/grid_us48/ (EIA's API, CAISO's outlook files). No import of the site's or the builder's code."""
import csv, json, re, sys, datetime as dt
from collections import defaultdict
import polars as pl
sys.stdout.reconfigure(encoding="utf-8")
O = "C:/Users/Shared/Documents/erw/warehouse/output/"; T = "runs/c1003/tmp/grid_us48/"; PG = "runs/c1003/pages/grid_grid_us48_view_mix"
bad = n = 0
def eq(what, page, mine, tol=0.0):
    global bad, n
    n += 1; ok = abs(page - mine) <= tol; bad += not ok
    if not ok: print("DIFFERS", what, page, mine)
def read(t, since=None, ent=None):
    q = pl.scan_csv(O + t + ".csv", comment_prefix="#", infer_schema_length=0).select("entity", "variable", "ts_utc", "value")
    if since: q = q.filter(pl.col("ts_utc") >= since)
    if ent: q = q.filter(pl.col("entity") == ent)
    return q.collect().with_columns(pl.col("value").cast(pl.Float64)).rows()
dem = defaultdict(dict); gen = defaultdict(lambda: defaultdict(dict))
for e, v, t, x in read("eia930_all_demand", "2026-12-10", "eia930:US48"): dem[v][t] = x
for e, v, t, x in read("eia930_all_generation", "2026-12-18"): gen[e][t][v[15:-3].strip("_") or "total"] = x
GROUP = {"natural_gas": "Natural gas", "coal": "Coal", "nuclear": "Nuclear", "wind": "Wind", "wind_with_battery": "Wind", "solar": "Solar", "solar_with_battery": "Solar",
         "hydro": "Hydro", "battery": "Storage", "pumped_storage": "Storage", "other_storage": "Storage", "unknown_storage": "Storage"}
def groups(hours):
    s = defaultdict(float)
    for h in hours:
        for k, x in h.items(): s["total" if k == "total" else GROUP.get(k, "Other")] += x
    return s
txt = open(PG + ".txt", encoding="utf8").read()
# 1. tiles and sentences
D = dem["demand_mw"]; F = dem["demand_forecast_mw"]
eq("demand 24 Dec 23:00", 508740, D["2026-12-24T23:00:00Z"]); eq("week earlier", 535213, D["2026-12-17T23:00:00Z"]); assert max(D) == "2026-12-24T23:00:00Z"
day = {t: x for t, x in D.items() if t[:10] == "2026-12-24"}; assert len(day) == 24
pk = max(day, key=day.get); assert pk[11:13] == "16"
eq("peak", 521616, day[pk]); eq("forecast at the peak", 512764, F[pk]); eq("error", 8852, day[pk] - F[pk]); eq("error, percent", 1.7, 100 * (day[pk] - F[pk]) / day[pk], .05)
eq("mean absolute error", 1.7, 100 * sum(abs(x - F[t]) / x for t, x in day.items()) / 24, .05)
US = gen["eia930:US48"]
last = US["2026-12-24T23:00:00Z"]
for k, x in re.findall(r"\n(natural gas|nuclear|wind|coal|hydro|solar|battery|other|geothermal|pumped storage|solar with battery|oil|other storage|unknown|wind with battery|unknown storage)\n(-?[\d,]+)(?=\n)", txt):
    eq("fuel row " + k, float(x.replace(",", "")), last[k.replace(" ", "_")])
eq("total of the hour", 500336, last["total"]); print("rows' sum less the total, 24 Dec 23:00:", sum(x for k, x in last.items() if k != "total") - last["total"])
g = groups([last]); pos = sum(x for k, x in g.items() if k != "total" and x > 0)
for k, x in {"Natural gas": 40, "Coal": 13, "Nuclear": 19, "Wind": 15, "Solar": 3.2, "Hydro": 6.3, "Storage": 1.5, "Other": .9}.items(): eq("bar now " + k, x, 100 * g[k] / pos, .5 if x > 10 else .06)
g = groups([h for t, h in US.items() if t[:10] == "2026-12-24"]); eq("day's MWh", 11613911, g["total"])
# 2. the table of eight regions, every cell
NAMES = {"US Lower 48": "US48", "ERCOT": "ERCO", "CAISO": "CISO", "PJM": "PJM", "MISO": "MISO", "SPP": "SWPP", "NYISO": "NYIS", "ISO-NE": "ISNE"}
COLS = ["Natural gas", "Coal", "Nuclear", "Wind", "Solar", "Hydro", "Storage", "Other"]
html = open(PG + ".html", encoding="utf8").read(); seen = 0
for row in re.findall(r"<tr[^>]*>((?:<td[^>]*>[^<]*</td>)+)", html):
    c = re.findall(r"<td[^>]*>([^<]*)</td>", row)
    if c[0] in NAMES and len(c) == 10:
        seen += 1; g = groups([h for t, h in gen["eia930:" + NAMES[c[0]]].items() if t[:10] == c[1]])
        for k, x in zip(COLS, c[2:]):
            if x == "": eq(c[0] + " blank " + k, 0, float(k in g))
            else: eq(c[0] + " " + k, float(x[:-1]), 100 * g[k] / g["total"], .0501)
assert seen == 8
# 3. California's row of that table against CAISO's own supply (batteries net, imports left out) for the same UTC day
own = defaultdict(float); m = 0
for f, d in (("c23.csv", dt.date(2026, 12, 23)), ("c24.csv", dt.date(2026, 12, 24))):
    for r in csv.DictReader(open(T + f, encoding="utf-8-sig")):
        t = dt.datetime.combine(d, dt.time(*map(int, r["Time"].split(":")))) + dt.timedelta(hours=8)
        if t.date() == dt.date(2026, 12, 24) and (r["Solar"] or "").strip():
            m += 1
            for k, x in r.items():
                if k != "Time" and x not in ("", None): own[k.strip().lower()] += float(x) / 12
imp = own.pop("imports"); tot = sum(own.values()); e = groups([h for t, h in gen["eia930:CISO"].items() if t[:10] == "2026-12-24"])
print(f"California, UTC day 24 Dec, {m} of 288 intervals: CAISO's own MWh {tot:,.0f} (batteries net {own['batteries']:,.0f}, imports {imp:,.0f}); EIA's {e['total']:,.0f}")
print("  own shares:", {k: round(100 * v / tot, 1) for k, v in own.items()}); print("  own MWh:", {k: round(v) for k, v in own.items()}); print("  EIA MWh:", {k: round(v) for k, v in e.items()})
print("  the Lower 48's MWh with California's own in place of EIA's: +%.2f percent" % (100 * (tot - e["total"]) / 11613911))
# 4. every point of the hourly and the demand charts
fl = open(PG + ".flight.txt", encoding="utf8").read(); pts = defaultdict(list)
for nm, p in re.findall(r'"name":"([^"]+)","color":"[^"]*"(?:,"[a-z0-9]+":[^\[\]]*?)?,"points":(\[\[.*?\]\])', fl): pts[nm].append(json.loads(p))
iso = lambda ms: dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
k = 0
for nm, ss in pts.items():
    for s in ss:
        if s[0][0] == 1797552000000:
            for ms, x in s:
                k += 1; eq(f"chart {nm} {iso(ms)}", x, D[iso(ms)] if nm == "Demand" else F[iso(ms)] if nm == "Day-ahead forecast" else groups([US[iso(ms)]])[nm], .5)
print("hourly chart points:", k, "series:", sorted(pts))
# 5. the country by month since 2001
M = defaultdict(dict)
for e_, v, t, x in read("state_generation_mix_monthly", None, "eia:US"): M[t[:7]][v[15:-4]] = x
KEY = {"Natural gas": "natural_gas", "Coal": "coal", "Nuclear": "nuclear", "Wind": "wind", "Solar (utility scale)": "solar", "Hydro": "hydro", "Geothermal and biomass": "other_renewables",
       "Oil, other gases, pumped storage, other": "oil_and_other", "Not itemized by EIA": "not_itemized"}
W = [("2001-01", "2001-12"), ("2010-01", "2010-12"), ("2020-01", "2020-12"), ("2025-01", "2025-12"), ("2025-11", "2026-10")]
assert len(M) == 25 * 12 + 10
tb = txt[txt.index("2026-10 , MWh"):txt.index("Generation mix, as a table")]
for nm, kk in KEY.items():
    c = tb[tb.index("\n" + nm + "\n") + len(nm) + 2:].split("\n")[:6]
    for (a, b), x in zip(W, c):
        s = sum(h.get(kk, 0) for t, h in M.items() if a <= t <= b); al = sum(sum(h.values()) for t, h in M.items() if a <= t <= b); eq(f"{nm} {a}", float(x[:-1]), 100 * s / al, .0501)
    if kk != "not_itemized": eq(nm + " Oct 2026", float(c[5].replace(",", "")), M["2026-10"][kk], .006)
k = 0
for nm, ss in pts.items():
    for s in ss:
        if s[0][0] == 978307200000:
            for ms, x in s: k += 1; eq(f"month {nm} {iso(ms)[:7]}", x if x is not None else 0, M[iso(ms)[:7]].get(KEY[nm], 0), .006)
print("monthly chart points:", k)
api = {r["fueltypeid"]: float(r["generation"]) * 1000 for r in json.load(open(T + "us_oct.json", encoding="utf8"))["response"]["data"]}
o = M["2026-10"]
for kk, ids in {"coal": ["COW"], "natural_gas": ["NG"], "nuclear": ["NUC"], "hydro": ["HYC"], "wind": ["WND"], "solar": ["SUN"], "other_renewables": ["GEO", "BIO"], "oil_and_other": ["PET", "OOG", "HPS", "OTH"]}.items():
    eq("EIA's API Oct 2026 " + kk, o[kk], sum(api[i] for i in ids), .02)
eq("EIA's all fuels Oct 2026", sum(o.values()), api["ALL"], .5)
# 6. the strip "the latest day EIA has published, so far" on both saved copies
lv = defaultdict(dict)
for r in csv.DictReader(open(T + "latest.csv", encoding="utf8")): lv[r["ts_utc"].replace(" ", "T")[:13]][r["variable"][15:-3].strip("_") or "total"] = float(r["value"])
s = groups([h for t, h in lv.items() if t[:10] == "2026-12-25"]); eq("strip, view=mix", 1996199, s["total"])
for nm, x in zip(COLS, (40.0, 13.6, 19.4, 16.6, .2, 5.9, 1.7, 2.7)): eq("strip " + nm, x, 100 * s[nm] / s["total"], .0501)
old = groups([US[f"2026-12-23T0{i}:00:00Z"] for i in range(4)])
print("live table's newest hour", max(lv), "| /grid's strip: 2,012,931 MWh for 23 Dec 00:00 to 04:00; the daily table's now", old["total"])
# 7. thirteen regions and the authorities against EIA's own total for the hour
reg = "CAL CAR CENT FLA MIDA MIDW NE NW NY SE SW TEN TEX".split(); R = defaultdict(dict)
for r in json.load(open(T + "reg_hour.json", encoding="utf8"))["response"]["data"]: R[r["respondent"]][r["type"]] = float(r["value"])
for ty in ("D", "NG", "TI"): eq("13 regions " + ty, R["US48"][ty], sum(R[x].get(ty, 0) for x in reg)); eq("authorities " + ty, R["US48"][ty], sum(v.get(ty, 0) for x, v in R.items() if x not in reg and x != "US48"))
seven = "ERCO CISO PJM MISO SWPP NYIS ISNE".split(); print("the seven grids' share of the hour's demand: %.1f percent" % (100 * sum(R[x]["D"] for x in seven) / R["US48"]["D"]), "| Lower 48's net exchange with Canada and Mexico, MW:", R["US48"]["TI"])
import openpyxl
ws = openpyxl.load_workbook(T + "ref.xlsx", read_only=True)["BAs"]; rf = {r[0]: r for r in ws.iter_rows(min_row=2, values_only=True)}
tot_ba = tot_ret = 0
for nm, code, k_, l in re.findall(r"\n([A-Z][\w\- ]+) \(([A-Z]+)\), a region of EIA's hourly grid monitor: (\d+) balancing authorit\w+ \(([^)]*)\)", txt):
    b = l.split(", "); mine = sorted(x for x, r in rf.items() if r[3] == code); ret = [x for x in b if rf[x][8] == "No"]
    eq("authorities of " + nm, int(k_), len(mine)); tot_ba += len(b); tot_ret += len(ret); assert sorted(b) == mine
    if ret: print(f"  {nm}: page {k_}; retired {[(x, str(rf[x][10])[:10]) for x in ret]}; active {len(b) - len(ret)}")
print("authorities named", tot_ba, "retired", tot_ret)
print(f"compared {n}, differ {bad}")
# 8. California's batteries: EIA's CISO file has no battery row; its "other" against CAISO's own battery figure, hour by hour
bat = defaultdict(list)
for f, d in (("c23.csv", dt.date(2026, 12, 23)), ("c24.csv", dt.date(2026, 12, 24))):
    for r in csv.DictReader(open(T + f, encoding="utf-8-sig")):
        t = dt.datetime.combine(d, dt.time(*map(int, r["Time"].split(":")))) + dt.timedelta(hours=8)
        if (r["Batteries"] or "").strip(): bat[t.strftime("%Y-%m-%dT%H:00:00Z")].append(float(r["Batteries"]))
CI = gen["eia930:CISO"]; hrs = [t for t in sorted(US) if t[:10] == "2026-12-24"]
b = {t: sum(v) / len(v) for t, v in bat.items()}
xs = [b[t] for t in hrs]; ys = [CI[t]["other"] for t in hrs]; mx, my = sum(xs) / 24, sum(ys) / 24
print("correlation of EIA's California other with CAISO's batteries, 24 hours: %.3f" % (sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)) ** .5))
for t in hrs:
    u = groups([US[t]]); print(t[11:13], "Lower 48 storage", round(u["Storage"]), "other", round(u["Other"]), "| California: EIA other", round(CI[t]["other"]), "CAISO batteries", round(b[t]))
late = [f"2026-12-25T0{i}:00:00Z" for i in range(4)]; B = sum(b[t] for t in late)
print("strip, 25 Dec 00:00 to 04:00: storage shown %d MWh (%.1f percent); California's batteries %d; together %.1f percent; other %.1f, without them %.1f" % (s["Storage"], 100 * s["Storage"] / s["total"], B, 100 * (s["Storage"] + B) / s["total"], 100 * s["Other"] / s["total"], 100 * (s["Other"] - B) / s["total"]))
