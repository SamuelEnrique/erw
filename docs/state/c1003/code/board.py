"""Chain 1003, page /board: an own recount of every row of the price board (site/data/board.json) from the warehouse's
tables. Nothing is imported from the board's builder. Read only. Each row is recounted twice: up to the row's own last
date (is the figure right?) and up to the newest date the table holds (is the row behind its table?).
Run from the worktree's root:  python docs/state/c1003/code/board.py  (first runs/c1003/tmp/board/ext.py: the power rows
of ERCOT, CAISO and SPP since 15 June 2025, as one parquet). Held grids' rows are not read."""
import collections, datetime as dt, json, os, re, sys
from zoneinfo import ZoneInfo
os.environ.setdefault("POLARS_MAX_THREADS", "4")
import polars as pl

O = "C:/Users/Shared/Documents/erw/warehouse/output/"
B = json.load(open("site/data/board.json", encoding="utf8"))
TMP = "runs/c1003/tmp/board/"
D = dt.timedelta
slug = lambda k: re.sub(r"[^a-z0-9]+", "-", k.lower()).strip("-")
S, UNIT, TABLE = {}, {}, {}          # row id: {date: value}, unit, table
problems = collections.Counter()

# ---- 1. small tables: one value a date, a pair of entity and variable a row
def load(name, start=None):
    d = pl.scan_csv(O + name + ".csv", comment_prefix="#", infer_schema_length=0).select("entity", "variable", "ts_utc", "value", "unit", "node")
    if start: d = d.filter(pl.col("ts_utc") >= start)
    d = d.collect().with_columns(pl.col("value").cast(pl.Float64, strict=False)).filter(pl.col("value").is_not_null())
    out = {}
    for e, v, t, x, u, n in d.iter_rows():
        day = dt.date.fromisoformat(t[:10]); s = out.setdefault((e, v), ({}, u, n))
        if day in s[0] and s[0][day] != x: problems[f"{name}: two values for one date"] += 1
        s[0][day] = x
    return out
def put(rid, s, table):
    if rid in S: problems[f"{rid} found twice ({TABLE[rid]}, {table})"] += 1
    S[rid], UNIT[rid], TABLE[rid] = s[0], s[1], table
fuel = {}
for t in ("eia_fuel_spot_prices", "eia_product_spot_prices"):
    for (e, v), s in load(t).items():
        if v == "spot_price": fuel[e] = s[0]; put(slug(e + "|spot"), s, t)
for t, form in (("eia_crude_stream_prices", "{e}|{v}"), ("eia_regional_retail_fuel_prices", "{e}|retail"), ("eia_power_plant_fuel_costs", "{e}|{v}"),
                ("eia_retail_electricity_prices", "{e}"), ("imf_commodity_prices", "{e}"), ("wb_commodity_prices_monthly", "{e}"), ("eia_gas_prices_state_monthly", "{e}"),
                ("eia_heating_fuel_prices_weekly", "{e}"), ("eia_gas_storage_weekly", "{e}"), ("eia_lng_exports_monthly", "{e}"), ("eia_gas_trade_monthly", "{e}"),
                ("eia_crude_first_purchase_prices", "{e}|{v}"), ("eia_retail_fuel_prices", "{e}|retail")):
    T = load(t)
    ids = {r["id"] for r in B["rows"]}
    for (e, v), s in T.items():
        rid = slug(form.format(e=e, v=v))
        if rid in ids and rid not in S: put(rid, s, t)
    if t == "wb_commodity_prices_monthly": wb = {e.split(":")[1]: s[0] for (e, v), s in T.items() if v == "price"}
    if t == "eia_power_plant_fuel_costs": coal = T[("eia:plant_fuel_cost:US:COW", "cost_per_mmbtu")][0]
T = load("frb_treasury_yields")
for a, b in (("fred:DGS2", "2y"), ("fred:DGS10", "10y"), ("fred:DGS30", "30y")): put(slug(a), T[(f"frb:tcm_{b}", "yield")], "frb_treasury_yields")
T = load("carb_lcfs_credit_prices")
put("carb-lcfs-avg", T[("carb:lcfs_credit", "credit_price_weekly_avg")], "carb_lcfs_credit_prices"); put("carb-lcfs-type1", T[("carb:lcfs_credit", "credit_price_type1_weekly_avg")], "carb_lcfs_credit_prices")
T = load("carb_auction_allowance_prices")
for a, b in (("cca-auction", "current"), ("cca-advance", "advance")): put(a, T[(f"carb:{b}_auction", "settlement_price")], "carb_auction_allowance_prices")
T = load("node_basis_summary")
for c in ("all", "gas", "solar", "wind", "storage"): put(f"ercot-nodes-{c}-basis-p50", T[("ercot:HB_HUBAVG", f"dam_{c}_basis_p50")], "node_basis_summary")
T = load("ercot_4cp_intervals"); s = T[("ercot:system", "cp4_load_mw")]
put("ercot-system-cp4-load-mw", ({d.replace(day=1): v for d, v in s[0].items()}, s[1], ""), "ercot_4cp_intervals")

# ---- 2. power: hours, then complete local days
GRID = {"ercot": "America/Chicago", "spp": "America/Chicago", "caiso": "America/Los_Angeles"}
def nth(y, m, wd, n):
    d = dt.date(y, m, 1); d += D((wd - d.weekday()) % 7 + 7 * (n - 1)); return d
HOL = set()
for y in (2025, 2026):
    last = dt.date(y, 5, 31); HOL |= {last - D(last.weekday()), nth(y, 9, 0, 1), nth(y, 11, 3, 4)}
    for m, d in ((1, 1), (7, 4), (12, 25)):
        x = dt.date(y, m, d); HOL.add(x + D(1) if x.weekday() == 6 else x)
def onpeak(d, h, iso): return 6 <= h <= 21 and d.weekday() < (6 if iso == "caiso" else 5) and d not in HOL
def hours_in(d, tz):
    a, b = (dt.datetime(x.year, x.month, x.day, tzinfo=ZoneInfo(tz)).timestamp() for x in (d, d + D(1))); return round((b - a) / 3600)
def days_of(frame, tz):
    """frame: hour (UTC datetime), v -> {local day: [(local hour, v)]} of the complete days"""
    by = collections.defaultdict(list)
    f = frame.with_columns(pl.col("hour").dt.convert_time_zone(tz).alias("l")).select(pl.col("l").dt.date().alias("d"), pl.col("l").dt.hour().alias("h"), "v")
    for d, h, v in f.iter_rows(): by[d].append((h, v))
    return {d: x for d, x in by.items() if len(x) == hours_in(d, tz)}
p = pl.read_parquet(TMP + "power.parquet").with_columns(pl.col("value").cast(pl.Float64, strict=False), pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ", time_zone="UTC").alias("ts"),
     pl.when(pl.col("market").str.ends_with("_dam")).then(pl.lit("da")).otherwise(pl.lit("rt")).alias("k"), pl.col("freq").replace_strict({"PT1H": 1, "PT15M": 4, "PT5M": 12}).alias("per")).filter(pl.col("value").is_not_null())
clash = p.group_by("entity", "k", "ts").agg((pl.col("value").max() - pl.col("value").min()).alias("gap"), pl.len()).filter(pl.col("gap") > 0.011)
print("intervals that differ between two tables by more than a cent:", clash.height, clash.group_by("entity", "k").agg(pl.len(), pl.col("gap").max(), pl.col("ts").min().alias("from"), pl.col("ts").max().alias("to")).rows())
dup = p.group_by("entity", "k", "ts", "pri").len().filter(pl.col("len") > 1); print("one interval twice in one table:", dup.height)
hourly = p.with_columns(pl.col("ts").dt.truncate("1h").alias("hour")).group_by("entity", "k", "hour", "pri").agg(pl.col("value").mean().alias("v"), pl.len().alias("n"), pl.col("per").first()).filter(pl.col("n") == pl.col("per")).sort("pri").group_by("entity", "k", "hour", maintain_order=True).last()
DAY = {}
for (e, k), g in hourly.group_by("entity", "k"): DAY[(e, k)] = days_of(g.select("hour", "v").sort("hour"), GRID[e.split(":")[0]])
mean = lambda x: sum(x) / len(x)
M = {q: {d: mean([v for _, v in h]) for d, h in s.items()} for q, s in DAY.items()}
for (e, k), s in DAY.items():
    iso = e.split(":")[0]; b = slug(f"{e}|{k}")
    pk = {d: mean([v for h, v in x if onpeak(d, h, iso)]) for d, x in s.items() if any(onpeak(d, h, iso) for h, _ in x)}
    of = {d: mean([v for h, v in x if not onpeak(d, h, iso)]) for d, x in s.items()}
    for rid, q in ((b, M[(e, k)]), (b + "-battery", {d: max(v for _, v in x) - min(v for _, v in x) for d, x in s.items()}), (b + "-peak", pk), (b + "-offpeak", of), (b + "-peak-less-off", {d: pk[d] - of[d] for d in pk})):
        put(rid, (q, "USD/MWh", ""), "power")
less = lambda a, b: {d: a[d] - b[d] for d in a if d in b}
gas = fuel["eia:henry_hub"]
def gas_on(d):
    for n in range(5):
        if d - D(n) in gas: return gas[d - D(n)]
for e in {q[0] for q in M}:
    if (e, "rt") in M and (e, "da") in M: put(slug(e + "|da_minus_rt"), (less(M[(e, "da")], M[(e, "rt")]), "USD/MWh", ""), "power")
    da = M[(e, "da")]; g = {d: gas_on(d) for d in da}
    put(slug(e + "|spark"), ({d: v - 7 * g[d] for d, v in da.items() if g[d]}, "USD/MWh", ""), "power"); put(slug(e + "|heat"), ({d: v / g[d] for d, v in da.items() if g[d]}, "MMBtu/MWh", ""), "power")
    mm = collections.defaultdict(list)
    for d, v in da.items(): mm[d.replace(day=1)].append(v)
    full = {m: mean(v) for m, v in mm.items() if len(v) == ((m + D(32)).replace(day=1) - m).days}
    put(slug(e + "|dark"), ({m: v - 10.5 * coal[m] for m, v in full.items() if m in coal}, "USD/MWh", ""), "power")
for r in B["rows"]:
    if r["group"] == "hubspread" and r["status"] == "ok":
        k = r["tags"]["market"]; a, z = r["code"].split(" less "); f = lambda n: next(e for e, q in M if e.split(":")[1] == n)
        put(r["id"], (less(M[(f(a), k)], M[(f(z), k)]), "USD/MWh", ""), "power")
for name, tz in (("caiso_as_prices", "America/Los_Angeles"), ("spp_as_prices", "America/Chicago"), ("ercot_as_prices", "America/Chicago"), ("ercot_rtm_price_adders", "America/Chicago")):
    d = pl.scan_csv(O + name + ".csv", comment_prefix="#", infer_schema_length=0).filter(pl.col("ts_utc") >= "2025-08-01").select("entity", "variable", "ts_utc", "value").collect()
    d = d.with_columns(pl.col("value").cast(pl.Float64, strict=False).alias("v"), pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ", time_zone="UTC").alias("hour")).filter(pl.col("v").is_not_null()).unique(["entity", "variable", "hour"], keep="last").sort("hour")
    for (e, v), g in d.group_by("entity", "variable"):
        if name.endswith("adders") and not v.endswith("_mean"): continue
        x = days_of(g.select("hour", "v"), tz); put(slug(f"{e}|{v.replace('_mean', '')}" if name.endswith("adders") else f"{e}|{v}"), ({a: mean([q for _, q in h]) for a, h in x.items()}, "", ""), name)

# ---- 3. the fuel spreads
w, br = fuel["eia:wti_cushing"], fuel["eia:brent"]
put("erw-brent-minus-wti", (less(br, w), "USD/bbl", ""), "spreads")
P = lambda c: fuel["eia:EER_" + c + "_DPG"]
for rid, g, d, c in (("erw-crack-321-gulf-coast", "EPMRU_PF4_RGC", "EPD2DXL0_PF4_RGC", w), ("erw-crack-321-new-york", "EPMRU_PF4_Y35NY", "EPD2DXL0_PF4_Y35NY", br)):
    g, d = P(g), P(d); put(rid, ({x: 28 * g[x] + 14 * d[x] - c[x] for x in g if x in d and x in c}, "USD/bbl", ""), "spreads")
for r in B["rows"]:
    if r["group"] == "oilspreads" and " less " in r.get("code", ""):
        a, z = r["code"].split(" less "); q = fuel["eia:" + a]; c = fuel["eia:" + z] if "eia:" + z in fuel else (w if "wti" in z else br); put(r["id"], ({x: 42 * q[x] - c[x] for x in q if x in c}, "USD/bbl", ""), "spreads")
    if r["id"].startswith("erw-wb-"):
        a, z = r["id"][7:].split("-less-"); f = lambda n: wb[n.replace("-", "_")]; put(r["id"], (less(f(a), f(z)), "USD/MMBtu", ""), "spreads")

# ---- 4. the figures of a row, from the page's own printed definitions
NEED = dict(D=180, W=26, M=9, Q=4)
def figures(s, f, cut=None):
    s = {d: v for d, v in s.items() if cut is None or d <= cut}; days = sorted(s); d0 = days[-1]; v0 = s[d0]; o = {"last.t": d0.isoformat(), "last.v": v0}
    def base(lo, hi): c = [d for d in days if d0 - D(hi) <= d <= d0 - D(lo)]; return c[-1] if c else None
    m = dict(d=base(1, 7) if f == "D" else None, w=base(7, 13) if f in "DW" else None, m=None if f == "Q" else base(28, 34) if f == "M" else base(30, 36), y=base(361, 367) if f == "W" else base(365, 371))
    if f == "W" and m["y"]: c = [d for d in days if abs((d0 - D(364) - d).days) <= 3]; m["y"] = min(c, key=lambda d: (abs((d0 - D(364) - d).days), d))
    e = dt.date(d0.year - 1, 12, 31); c = [d for d in days if e - D(dict(D=6, W=13, M=30, Q=91)[f]) <= d <= e]; m["ytd"] = c[-1] if c else None
    for k, d in m.items(): o[f"{k}.t"] = d and d.isoformat(); o[f"{k}.ch"] = None if d is None else v0 - s[d]; o[f"{k}.pct"] = None if d is None or s[d] <= 0 or v0 < 0 else 100 * (v0 / s[d] - 1)
    y = [s[d] for d in days if d > d0 - D(365)]; ok = len(y) >= NEED[f]
    o |= dict(lo=min(y) if ok else None, hi=max(y) if ok else None, n=len(y) if ok else None, a365=mean(y) if ok else None)
    if f == "D":
        for n in (7, 30): q = [s[d] for d in days if d > d0 - D(n)]; o[f"a{n}"] = mean(q); o[f"n{n}"] = len(q)
        o |= dict(lo30=min(q), hi30=max(q))
    return o
def of_row(r):
    o = {"last.t": r["last"]["t"], "last.v": r["last"]["v"]}
    for k in ("d", "w", "m", "y", "ytd"):
        m = r["moves"].get(k)
        for f in ("t", "ch", "pct"): o[f"{k}.{f}"] = m and m[f]
    g = r.get("range") or {}; o |= dict(lo=g.get("lo"), hi=g.get("hi"), n=g.get("n"), a365=(r.get("avg365") or {}).get("v"))
    if r["freq"] == "D": o |= dict(a7=r["avg7"]["v"], n7=r["avg7"]["n"], a30=r["avg30"]["v"], n30=r["avg30"]["n"], lo30=r["lo30"], hi30=r["hi30"])
    return o
if __name__ == "__main__":
    rows = agree = cells = bad = 0; missing, behind, wrong, units, hist = [], [], [], [], 0
    for r in B["rows"]:
        if r["status"] != "ok": continue
        if r["id"] not in S: missing.append(r["id"]); continue
        s = S[r["id"]]; cut = dt.date.fromisoformat(r["last"]["t"]); mine, his = figures(s, r["freq"], cut), of_row(r); rows += 1; w = []
        for k, h in his.items():
            x = mine[k]; cells += 1; tol = 0.011 if k.endswith("pct") else 0.00016
            if (x is None) != (h is None) or (h is not None and (x != h if isinstance(h, str) or k[0] == "n" else abs(x - h) > tol + (0.0002 * abs(h) if k.endswith("pct") else 0))): bad += 1; w.append((k, h, x if x is None or isinstance(x, (str, int)) else round(x, 4)))
        t0 = dt.date.fromisoformat(r["spark"]["t0"])
        for n, v in zip(r["spark"]["d"], r["spark"]["v"]):
            if abs(s.get(t0 + D(n), 1e9) - v) > 0.00016: hist += 1; w.append(("trend " + str(t0 + D(n)), v, s.get(t0 + D(n))))
        if w: wrong.append((r["id"], len(w), w[:6]))
        else: agree += 1
        if max(s) > cut: behind.append((r["id"], str(cut), str(max(s))))
        u = UNIT[r["id"]]
        if u and u.replace("_", " ") != r["unit"]: units.append((r["id"], r["unit"], u))
    print(f"rows with a value {rows}, whole rows that agree {agree}, cells compared {cells}, cells that differ {bad}, trend points that differ {hist}")
    print("no series found:", missing); print("problems:", dict(problems)); print("units:", len(units), units[:12])
    print("behind their table:", len(behind)); [print("  ", b) for b in behind]
    print("differ:", len(wrong)); [print("  ", x) for x in wrong[:70]]
