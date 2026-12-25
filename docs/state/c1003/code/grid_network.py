"""Chain 1003, first read of /grid?view=network: an own recount, sharing no code with the site or the builders.

    python docs/state/c1003/code/grid_network.py [hour] [week] [total] [carbon] [replay] [stories] [year]      (none: all)

Run from the worktree's root. It reads the saved page (runs/c1003/pages/grid_view_network.flight.txt), the page files under site/public/network,
the warehouse tables, and these answers of EIA's API kept in runs/c1003/tmp/grid_network/ (each fetched with runs/c1003/pub.py eia ...):
  ix05.json   electricity/rto/interchange-data, hourly, period 2026-12-24T05 (the hour's END, so the hour starting 04:00 UTC)
  TI4w.json   electricity/rto/region-data, type TI, the seven grids, 2026-11-25T01 to 2026-12-24T05
  ci_X.csv, ng_X.csv   the live set's carbon_intensity_hourly and eia930_all_generation from 24 November (runs/c1003/live.py)
No figure is written here."""
import datetime as dt, json, math, statistics, sys
from collections import Counter
from zoneinfo import ZoneInfo
import polars as pl

T = "runs/c1003/tmp/grid_network/"
O = "C:/Users/Shared/Documents/erw/warehouse/output/"
REG = {"CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX", "US48", "CAN", "MEX"}   # EIA's sums, not authorities
ABROAD = {"AESO", "BCHA", "CEN", "HQT", "IESO", "MHEB", "NBSO", "SPC"}
SEVEN = ["CISO", "ERCO", "ISNE", "MISO", "NYIS", "PJM", "SWPP"]


def page(key):
    """One prop of the network component as the page sent it to the browser ('$-0' is the payload's minus zero)."""
    s = open("runs/c1003/pages/grid_view_network.flight.txt", encoding="utf8").read()
    o, _ = json.JSONDecoder(strict=False).raw_decode(s[s.find(f'"{key}":') + len(key) + 3:].replace('"$-0"', "0"))
    return o


def rule(own, other):
    """The page's stated rule: the report of the code first in the alphabet, else the other's with the sign turned."""
    return own if own is not None else (None if other is None else -other)


def table(name, cols, keep=None):
    q = pl.scan_csv(O + name + ".csv", comment_prefix="#", infer_schema_length=0)
    return (q if keep is None else q.filter(keep)).select(cols).collect(engine="streaming")


def hour():
    s = page("snap"); i = len(s["hours"]) - 1
    r = {(x["fromba"], x["toba"]): float(x["value"]) for x in json.load(open(T + "ix05.json"))["response"]["data"] if x["value"] is not None}
    bad = [(l["a"], l["b"], l["mw"][i]) for l in s["links"] if l["mw"][i] != rule(r.get((l["a"], l["b"])), r.get((l["b"], l["a"])))]
    print("hour", s["hours"][i], "| ties", len(s["links"]), "| differ from EIA now", bad)
    for g in SEVEN:
        pg = {l["b"] if l["a"] == g else l["a"]: l["mw"][i] * (1 if l["a"] == g else -1) for l in s["links"] if g in (l["a"], l["b"]) and l["mw"][i] is not None}
        own = {b: v for (a, b), v in r.items() if a == g and b not in REG}
        far = {a: -v for (a, b), v in r.items() if b == g and a not in REG}
        print(f"  {g}: page {sum(pg.values()):.0f} over {len(pg)}; its own reports {sum(own.values()):.0f} over {len(own)}; its neighbours' {sum(far.values()):.0f} over {len(far)}")
    files = {a for a, _ in r} - REG; ids = {n["id"] for n in s["nodes"]}
    print("  nodes", len(ids), "| abroad", len(ids & ABROAD), "| file nothing, not abroad", sorted(ids - files - ABROAD))
    print("  net with Canada and Mexico", sum(l["mw"][i] * (1 if l["b"] in ABROAD else -1) for l in s["links"] if (l["a"] in ABROAD) != (l["b"] in ABROAD)),
          "| EIA's US48 rows", {b: v for (a, b), v in r.items() if a == "US48"})
    vol = Counter()
    for l in s["links"]:
        for c in (l["a"], l["b"]): vol[c] += sum(abs(v) for v in l["mw"] if v is not None)
    print("  volumes that differ", [n["id"] for n in s["nodes"] if abs(vol[n["id"]] - n["volume_mwh"]) > 1])


def pairs():
    d = table("eia930_all_interchange", [pl.col("ba").str.to_uppercase().alias("f"), pl.col("x_to_ba").str.to_uppercase().alias("t"), "ts_utc", pl.col("value").cast(pl.Float64)])
    return d.filter(~pl.col("f").is_in(list(REG)) & ~pl.col("t").is_in(list(REG)))


def week():
    s = page("snap"); r = {(a, b, h): v for a, b, h, v in pairs().filter(pl.col("ts_utc") >= s["hours"][0]).iter_rows()}
    n = ok = lacks = 0; other = []
    for l in s["links"]:
        for h, m in zip(s["hours"], l["mw"]):
            own, far = r.get((l["a"], l["b"], h)), r.get((l["b"], l["a"], h))
            if h >= "2026-12-24" or m is None or (own is None and far is None): continue   # the table ends on 23 December
            n += 1; w = rule(own, far); ok += w == m
            if w != m: lacks += own is None; other += [] if own is None else [(l["a"], l["b"], h, m, own)]
    print("week: tie-hours", n, "agree", ok, "| differ because the table lacks the first side's part day", lacks, "| revised", other)


def total():
    d = pairs(); own = {(a, b, h): v for a, b, h, v in d.iter_rows()}
    ti = {(x["respondent"], (dt.datetime.strptime(x["period"], "%Y-%m-%dT%H") - dt.timedelta(hours=1)).strftime("%Y-%m-%dT%H:00:00Z")): float(x["value"])
          for x in json.load(open(T + "TI4w.json"))["response"]["data"] if x["value"] is not None}
    net = Counter()
    for a, b, h in {(min(a, b), max(a, b), h) for a, b, h in own if h >= "2026-11-25"}:
        v = rule(own.get((a, b, h)), own.get((b, a, h))); net[(a, h)] += v; net[(b, h)] -= v
    for g in SEVEN:
        k = [(net[(g, h)], ti[(g, h)]) for (x, h) in ti if x == g and (g, h) in net]
        print(f"  {g}: hours {len(k)}, page's rule {statistics.mean(a for a, _ in k):.0f}, EIA's total interchange {statistics.mean(b for _, b in k):.0f}, median gap "
              f"{statistics.median(abs(a - b) for a, b in k):.0f}, opposite signs {sum(a * b < 0 for a, b in k) / len(k):.1%}")
    hrs = [h for h in {h for _, h in ti} if sum((g, h) in ti and (g, h) in net for g in SEVEN) >= 6]
    pick = lambda src, h, f: f((src[(g, h)], g) for g in SEVEN if (g, h) in src)[1]
    print("  hours", len(hrs), "| 'sent out the most' names EIA's top sender in", f"{sum(pick(net, h, max) == pick(ti, h, max) for h in hrs) / len(hrs):.1%}",
          "| 'took in the most' in", f"{sum(pick(net, h, min) == pick(ti, h, min) for h in hrs) / len(hrs):.1%}")


def carbon():
    print("  drawn:", [(n["id"], n["intensity"], n["intensity_ts"]) for n in page("snap")["nodes"] if n["intensity"] is not None])
    for g in SEVEN:
        rd = lambda k: {r[1][:13]: float(r[2]) for r in pl.read_csv(f"{T}{k}_{g}.csv").iter_rows()}
        ci, ng = rd("ci"), rd("ng")
        for d in ("2026-12-22", "2026-12-23"):
            h = [k for k in ci if k.startswith(d) and k in ng]
            if len(h) == 24: print(f"  {g} {d}: day's average {sum(ci[k] * ng[k] for k in h) / sum(ng[k] for k in h):.1f}, the hour 23:00 UTC {ci[d + ' 23']:.1f}")


def eastern_hours(d):
    z = ZoneInfo("America/New_York"); a = dt.datetime.fromisoformat(d)
    u = lambda x: x.replace(tzinfo=z).astimezone(dt.timezone.utc)
    return round((u(a + dt.timedelta(days=1)) - u(a)).total_seconds() / 3600)


def daily():
    return table("eia930_daily_interchange", [pl.col("entity").str.slice(7).alias("e"), pl.col("ts_utc").str.slice(0, 10).alias("d"), pl.col("value").cast(pl.Float64).alias("v")],
                 pl.col("variable") == "interchange_mwh")


def replay():
    t = daily(); q = table("eia930_daily_demand", [pl.col("entity").str.slice(7), pl.col("ts_utc").str.slice(0, 10).alias("d"), pl.col("value").cast(pl.Float64)], pl.col("variable") == "demand_mwh")
    dem = {(e, d): v for e, d, v in q.iter_rows()}
    for y in range(2019, 2027):
        f = json.load(open(f"site/public/network/daily_{y}.json")); s = {(e, d): v for e, d, v in t.filter(pl.col("d").str.starts_with(str(y))).iter_rows()}
        H = [eastern_hours(d) for d in f["days"]]; n = bad = dn = db = blank = 0
        for l in f["links"]:
            for d, h, m in zip(f["days"], H, l["mw"]):
                w = rule(s.get((l["a"] + "-" + l["b"], d)), s.get((l["b"] + "-" + l["a"], d)))
                if m is None: blank += w is not None; continue
                n += 1; bad += w is None or abs(w / h - m) > .06
        for g, a in f["demand"].items():
            for d, h, m in zip(f["days"], H, a):
                if m is not None: dn += 1; db += (g, d) not in dem or abs(dem[(g, d)] / h - m) > .06
        print(f"  {y}: flows {n}, differ {bad}, blank though reported (screened) {blank}; demand {dn}, differ {db}")


def stories():
    t = table("eia930_event_hourly_interchange", ["event", "variable", pl.col("entity").str.slice(7).alias("e"), "ts_utc", pl.col("value").cast(pl.Float64)])
    for ev in ("uri_2021", "east_heat_2025"):
        f = json.load(open(f"site/public/network/story_{ev}.json")); r = {(v, e, h): x for _, v, e, h, x in t.filter(pl.col("event") == ev).iter_rows()}
        n = bad = blank = far = dn = db = 0
        for l in f["links"]:
            for h, m in zip(f["hours"], l["mw"]):
                a, b = r.get(("interchange_mw", l["a"] + "-" + l["b"], h)), r.get(("interchange_mw", l["b"] + "-" + l["a"], h)); far += a is None and b is not None
                if m is None: blank += 1; continue
                n += 1; bad += rule(a, b) is None or abs(rule(a, b) - m) > .06
        for g, a in f["demand"].items():
            for h, m in zip(f["hours"], a):
                if m is not None: dn += 1; db += abs(r.get(("demand_mw", g, h), 1e9) - m) > .06
        print(f"  {ev}: flows {n}, differ {bad}, blank {blank}, from the other side {far}; demand {dn}, differ {db}")


def year():
    """The panel's twelve months: a grid's own reports, on days every regular neighbour is reported and none is far from its own median."""
    sup = page("supply"); t = daily().with_columns(f=pl.col("e").str.split("-").list.get(0), t=pl.col("e").str.split("-").list.get(1))
    for g in SEVEN:
        x = t.filter((pl.col("f") == g) & ~pl.col("t").is_in(list(REG))).with_columns(a=(pl.col("v") - pl.col("v").median().over("t")).abs())
        x = x.with_columns(bad=pl.col("a") > pl.max_horizontal(10 * pl.col("a").median().over("t"), pl.lit(500.0))).filter(pl.col("d").is_between(pl.lit("2025-10-01"), pl.lit("2026-09-30")))
        days = []
        for _, z in x.group_by(pl.col("d").str.slice(0, 7)):
            n = z["d"].n_unique(); regular = {k for k, c in z.group_by("t").len().iter_rows() if c >= n / 2}
            days += [d for (d,), w in z.group_by("d") if regular <= set(w["t"]) and not w["bad"].any()]
        v = -x.filter(pl.col("d").is_in(days))["v"].sum(); p = sup[g]
        print(f"  {g}: days {len(days)} (page {p['daysHeld']}), net import {v:.0f} MWh (page {p['mwh']['pairs']}), months {p['months'][0]} to {p['months'][-1]}")


if __name__ == "__main__":
    for k in sys.argv[1:] or ["hour", "week", "total", "carbon", "replay", "stories", "year"]:
        print("==", k); globals()[k]()
