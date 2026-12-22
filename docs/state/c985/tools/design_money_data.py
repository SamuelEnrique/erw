"""Energy Research Warehouse (ERW), chain 985 (sessions 33022 to 33024): the figures of the Severance tax, Battery awards and Local impact directions.

    python docs/state/c985/tools/design_money_data.py <env file with SUPABASE_URL and SUPABASE_ANON_KEY>

Everything is read from the public live set (table series), as the pages read it: the copies of these tables on a code machine are older.
  oil     WTI at Cushing, the mean of EIA's daily spot prices of each month since 2016 (eia_fuel_spot_prices); the tax rules themselves are the site's own
          data/severance_rules.json, worked by lib/severance.ts in the page
  awards  Texas batteries' day-ahead awards a month, USD a kW of the fleet (ercot_storage_dam_awards_monthly), whole months only, beside the model's
          two-hour battery at the hub average (battery_stack_monthly, dayahead_2h)
  jobs    written by design_jobs_data.mjs, which runs the live tool's own function; kept here as it stands
Writes site/data/design985/money.json.
"""
import json, os, statistics, sys, urllib.parse, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
env = dict(l.strip().split("=", 1) for l in open(sys.argv[1], encoding="utf-8") if "=" in l and not l.startswith("#"))
base = "https://" + urllib.parse.urlparse(env["SUPABASE_URL"].strip('"')).netloc + "/rest/v1/series?"
key = env["SUPABASE_ANON_KEY"].strip('"')


def live(table, **q):
    got = []
    while True:
        u = base + urllib.parse.urlencode({"select": "entity,variable,ts_utc,value", "table_name": "eq." + table, "order": "ts_utc.asc,entity.asc,variable.asc", "limit": 1000, "offset": len(got), **q})
        page = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"apikey": key, "Authorization": "Bearer " + key}), timeout=40))
        got += page
        if len(page) < 1000:
            return got


months = {}
for r in live("eia_fuel_spot_prices", entity="eq.eia:wti_cushing", ts_utc="gte.2016-01-01"):
    months.setdefault(r["ts_utc"][:7], []).append(float(r["value"]))
newest = max(months)
oil = [[m, round(statistics.fmean(v), 2), len(v)] for m, v in sorted(months.items()) if m < newest]
print("oil", oil[0], oil[-1], "low", min(oil, key=lambda x: x[1]), "high", max(oil, key=lambda x: x[1]), "left out, not whole:", newest, len(months[newest]))
gaps = [m for m, _, n in oil if n < 17]
print("months with under 17 days", gaps)

F, M = {}, {}
for r in live("ercot_storage_dam_awards_monthly", entity="eq.ercot:esr_fleet"):
    F.setdefault(r["ts_utc"][:7], {})[r["variable"]] = float(r["value"])
for r in live("battery_stack_monthly", entity="eq.ercot:HB_HUBAVG", variable="like.dayahead_2h_*", ts_utc="gte.2025-12-01"):
    M.setdefault(r["ts_utc"][:7], {})[r["variable"][12:]] = float(r["value"])
PARTS = ["energy", "regup", "regdn", "rrs", "ecrs", "nspin"]
awards = []
for m in sorted(F):
    f, g = F[m], M.get(m)
    if m < "2026-01" or not g or f["days_held"] < f["days_in_month"]:
        print("left out", m, f["days_held"], f["days_in_month"]); continue
    parts = [round(f[f"revenue_{p}_usd_per_mw"] / 1000, 4) for p in PARTS]
    assert abs(sum(parts) - f["revenue_total_usd_per_mw"] / 1000) < 0.002, m
    awards.append({"m": m, "fleet": round(f["revenue_total_usd_per_mw"] / 1000, 4), "model": round(g["revenue_total_usd_per_mw"] / 1000, 4), "parts": parts, "mw": round(f["mw"]), "usd": round(f["revenue_total_usd"]), "n": round(f["resources"])})
print("awards", awards[0]["m"], awards[-1]["m"], round(sum(a["fleet"] for a in awards), 2), "model", round(sum(a["model"] for a in awards), 2), "energy share", [round(a["parts"][0] / a["fleet"], 2) for a in awards])

p = os.path.join(ROOT, "site", "data", "design985", "money.json")
out = {"_about": "Written by docs/state/c985/tools/design_money_data.py", "oil": oil, "awards": awards, "jobs": json.load(open(p, encoding="utf-8"))["jobs"]}
json.dump(out, open(p, "w", encoding="utf-8", newline="\n"), separators=(",", ":"))
print("bytes", os.path.getsize(p))
