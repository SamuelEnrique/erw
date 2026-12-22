"""Energy Research Warehouse (ERW), chain 985 (sessions 33017 to 33019): the figures of the Power prices, Peak premium and Where power is cheap directions.

    python docs/state/c985/tools/design_price_data.py <warehouse/output folder> <env file with SUPABASE_URL and SUPABASE_ANON_KEY>

  days     the newest seven whole local days of nine hubs of ERCOT, CAISO and SPP (no other grid is asked for): real time every 15 minutes and
           day-ahead every hour, read from the public live set (iso_rtm_hub_prices, iso_dam_hub_prices)
  premium  ERCOT's hub average, real time: the page's own yearly figures (ercot_peak_premium_annual), the median of each clock hour of each year and
           the hours of three whole years (ercot_all_hub_prices_history)
  cheap    the page's own file (site/data/price_compare.json), the 13 places that are places (the two ERCOT averages and the four load zones that repeat a hub left out)
Writes site/data/design985/price.json. Nothing is filled in: a day or an hour that is short stops the script or is left out by name.
"""
import csv, datetime as dt, json, os, statistics, sys, urllib.parse, urllib.request
from collections import defaultdict
from zoneinfo import ZoneInfo

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
OUT, ENV = sys.argv[1], sys.argv[2]
CT, PT = ZoneInfo("America/Chicago"), ZoneInfo("America/Los_Angeles")
HUBS = [("ercot:HB_WEST", "West Texas", CT), ("ercot:HB_NORTH", "North Texas", CT), ("ercot:HB_HOUSTON", "Houston", CT), ("ercot:HB_SOUTH", "South Texas", CT),
        ("caiso:TH_NP15_GEN-APND", "Northern California", PT), ("caiso:TH_ZP26_GEN-APND", "Central California", PT), ("caiso:TH_SP15_GEN-APND", "Southern California", PT),
        ("spp:SPPNORTH_HUB", "The northern Plains", CT), ("spp:SPPSOUTH_HUB", "The southern Plains", CT)]
NAME = {**{h[0]: h[1] for h in HUBS}, "ercot:LZ_AEN": "Austin", "ercot:LZ_CPS": "San Antonio", "ercot:LZ_LCRA": "Central Texas, LCRA", "ercot:LZ_RAYBN": "East Texas, Rayburn"}   # the four zones that repeat a hub are left out
env = dict(l.strip().split("=", 1) for l in open(ENV, encoding="utf-8") if "=" in l and not l.startswith("#"))
base = "https://" + urllib.parse.urlparse(env["SUPABASE_URL"].strip('"')).netloc + "/rest/v1/series?"
key = env["SUPABASE_ANON_KEY"].strip('"')
utc = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def live(table, entity, since):
    got = []
    while True:
        q = urllib.parse.urlencode({"select": "ts_utc,value,freq", "table_name": "eq." + table, "entity": "eq." + entity, "ts_utc": "gte." + since, "order": "ts_utc.asc", "limit": 1000, "offset": len(got)})
        page = json.load(urllib.request.urlopen(urllib.request.Request(base + q, headers={"apikey": key, "Authorization": "Bearer " + key}), timeout=40))
        got += page
        if len(page) < 1000:
            return got


def days():
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=11)).strftime("%Y-%m-%dT00:00:00Z")
    rt, da = {}, {}
    for e, _, z in HUBS:
        for table, freq, into in (("iso_rtm_hub_prices", "PT15M", rt), ("iso_dam_hub_prices", "PT1H", da)):
            by = defaultdict(dict)
            for r in live(table, e, since):
                if r["freq"] == freq:
                    t = utc(r["ts_utc"]).astimezone(z)
                    by[t.date().isoformat()][t.hour * 4 + t.minute // 15 if freq == "PT15M" else t.hour] = round(float(r["value"]), 2)
            into[e] = by
    whole = [d for d in sorted(rt[HUBS[0][0]]) if all(len(rt[e][d]) == 96 and len(da[e][d]) == 24 for e, _, _ in HUBS)][-7:]
    print("whole days", whole)
    return [{"day": d, "hubs": [[[rt[e][d][i] for i in range(96)], [da[e][d][i] for i in range(24)]] for e, _, _ in HUBS]} for d in whole]


def rows(name):
    with open(os.path.join(OUT, name + ".csv"), encoding="utf-8", newline="") as h:
        yield from csv.DictReader(l for l in h if not l.startswith("#"))


def premium():
    want, year = {"peak_median", "midday_median", "overnight_median", "peak_minus_midday_median", "n_intervals"}, defaultdict(dict)
    for r in rows("ercot_peak_premium_annual"):
        if r["entity"] == "ercot:HB_HUBAVG" and r["variable"] in want and r["value"]:
            year[r["ts_utc"][:4]][r["variable"]] = float(r["value"])
    hour, carpet, last = defaultdict(list), defaultdict(lambda: defaultdict(list)), ""
    for r in rows("ercot_all_hub_prices_history"):
        if r["entity"] != "ercot:HB_HUBAVG" or r["variable"] != "spp_rtm":
            continue
        t, v = utc(r["ts_utc"]).astimezone(CT), float(r["value"])
        last = max(last, r["ts_utc"])
        hour[(t.year, t.hour)].append(v)
        if t.year in (2015, 2020, 2025):
            carpet[t.year][(t.timetuple().tm_yday, t.hour)].append(v)
    hours = {y: [round(statistics.median(hour[(y, h)]), 2) for h in range(24)] for y in range(2015, 2027)}
    for y in (2015, 2025):  # the page's own block median, recomputed from the same prices
        pool = [v for h in range(16, 21) for v in hour[(y, h)]]
        print(y, "4 to 9 pm median here", round(statistics.median(pool), 2), "on the page", year[str(y)]["peak_median"])
    rugs = {}
    for y, c in carpet.items():
        n = 366 if y % 4 == 0 else 365
        rugs[y] = [[round(sum(c[(d, h)]) / len(c[(d, h)]), 1) if c.get((d, h)) else None for h in range(24)] for d in range(1, n + 1)]
        flags = [int(statistics.median([v for h in range(16, 21) for v in c[(d, h)]]) > statistics.median([v for h in range(12, 16) for v in c[(d, h)]])) for d in range(1, n + 1)]
        dearer = sum(flags)
        print(y, "days with a dearer evening", dearer, "of", n, "short hours", sum(x is None for r in rugs[y] for x in r))
        rugs[y] = {"days": rugs[y], "dearer": "".join(map(str, flags))}
    print({y: v["peak_minus_midday_median"] for y, v in sorted(year.items())}, "hours to", last)
    return {"years": {y: [v["midday_median"], v["peak_median"], v["overnight_median"], v["peak_minus_midday_median"]] for y, v in sorted(year.items())}, "hours": hours, "hours_to": last[:10], "rugs": rugs}


def cheap():
    d = json.load(open(os.path.join(ROOT, "site", "data", "price_compare.json"), encoding="utf-8"))
    pick = lambda r: [r["entity"], NAME[r["entity"]], r["dam_avg_price"], r["dam_negative_hours_share_pct"], r["dam_above_200_hours_share_pct"], r["dam_daily_spread_mean_top4_bottom4"], r["dam_hours_held"], r["dam_hours_in_window"]]
    out = {w: sorted((pick(r) for r in d[w] if r["entity"] in NAME), key=lambda x: x[2]) for w in ("year", "month")}
    print("cheap", [(r[1], r[2]) for r in out["year"]][:3], out["year"][-1][1:3], "month", out["month"][0][1:3], out["month"][-1][1:3], len(out["year"]), len(out["month"]))
    return {"end_month": d["end_month"], "windows": d["windows"], **out}


out = {"_about": "Written by docs/state/c985/tools/design_price_data.py", "read": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "hubs": [[e, n, e.split(":")[0]] for e, n, _ in HUBS], "days": days(), "premium": premium(), "cheap": cheap()}
p = os.path.join(ROOT, "site", "data", "design985", "price.json")
json.dump(out, open(p, "w", encoding="utf-8", newline="\n"), separators=(",", ":"))
print("bytes", os.path.getsize(p))
