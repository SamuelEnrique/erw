"""Chain 825, part D: hand checks of questions 6 to 10 by another route (the csv module on the raw tables, no pandas, no
code shared with the answer modules). Prints MATCH or DIFF per figure against the stored cards in runs/c825/research10."""
import csv
import datetime as dt
import glob
import json

D = "C:/Users/Shared/Documents/erw/warehouse/output/"
R = "C:/Users/Shared/Documents/erw-w2/runs/c825/research10/"


def rows(table):
    with open(D + table + ".csv", encoding="utf-8", newline="") as f:
        lines = [ln for ln in f if not ln.startswith("#")]
    return list(csv.DictReader(lines))


def card(i):
    return json.load(open(glob.glob(f"{R}q{i}/*.json")[0], encoding="utf-8"))["numbers"]


out = []


def check(name, mine, theirs, tol=0.01):
    ok = (str(mine) == str(theirs)) if isinstance(mine, str) else abs(float(mine) - float(theirs)) <= tol
    out.append(ok)
    print(("MATCH" if ok else "DIFF "), name, mine, theirs)


# 6. gas storage (card q1 of the first three wordings is a crude question: the order of questions10.txt)
g = {r["ts_utc"][:10]: float(r["value"]) for r in rows("eia_gas_storage_weekly") if r["entity"] == "eia:NW2_EPG0_SWO_R48_BCF"}
last = max(g)
t = dt.date.fromisoformat(last)
prev = [g[(t - dt.timedelta(weeks=52 * k, days=0) - dt.timedelta(days=0)).isoformat()] if (t - dt.timedelta(days=364 * k)).isoformat() in g else None for k in range(1, 6)]
prev = [g.get((t - dt.timedelta(days=364 * k)).isoformat()) for k in range(1, 6)]
n = card(4)
check("gas latest bcf", g[last], n["latest_bcf"])
check("gas year before bcf", prev[0], n["year_before_bcf"])
check("gas five-year avg bcf", sum(prev) / 5, n["five_year_avg_bcf"], 0.001)
check("gas vs five-year pct", (g[last] - sum(prev) / 5) / (sum(prev) / 5) * 100, n["vs_five_year_pct"])

# 7. crude by state: the US series and New Mexico's, read directly
c = {}
for r in rows("eia_crude_production_state_monthly"):
    if r["variable"] == "field_production_per_day":
        c[(r["entity"].split(":")[1], r["ts_utc"][:7])] = float(r["value"])
n = card(1)
check("crude NM change", c[("SNM", "2026-07")] - c[("SNM", "2025-07")], n["top_change_kbbl_d"], 0.001)
check("crude US change", c[("NUS", "2026-07")] - c[("NUS", "2025-07")], n["us_change_kbbl_d"], 0.001)
tx = c[("STX", "2026-07")] - c[("STX", "2025-07")]
print("      (Texas change for the record:", round(tx, 1), "kbbl/d; New Mexico", round(c[("SNM", "2026-07")] - c[("SNM", "2025-07")], 1), ")")
states = {k[0] for k in c if k[0].startswith("S") and len(k[0]) == 3}
ch = {s: c[(s, "2026-07")] - c[(s, "2025-07")] for s in states if (s, "2026-07") in c and (s, "2025-07") in c}
check("crude top state", max(ch, key=ch.get), "SNM")

# 8. nuclear outages
o = {}
for r in rows("eia_nuclear_outages_daily"):
    if r["variable"] in ("outage", "capacity"):
        o.setdefault(r["ts_utc"][:10], {})[r["variable"]] = float(r["value"])
last = max(k for k, v in o.items() if len(v) == 2)
this = [v for k, v in o.items() if k[:4] == last[:4] and len(v) == 2 and k <= last]
prior = [v for k, v in o.items() if k[:4] == str(int(last[:4]) - 1) and len(v) == 2 and k[5:] <= last[5:]]
n = card(7)
check("nuclear this avg MW", sum(v["outage"] for v in this) / len(this), n["this_avg_outage_mw"])
check("nuclear prior avg MW", sum(v["outage"] for v in prior) / len(prior), n["prior_avg_outage_mw"])
check("nuclear this worst MW", max(v["outage"] for v in this), n["this_worst_mw"])
check("nuclear this days", len(this), n["this_days"])

# 9. CARB auction
a = {}
for r in rows("carb_auction_allowance_prices"):
    if r["entity"] == "carb:current_auction":
        a.setdefault(r["ts_utc"][:7], {})[r["variable"]] = float(r["value"])
ks = sorted(k for k in a if "settlement_price" in a[k])
n = card(10)
check("carb latest auction", ks[-1], n["latest_auction"])
check("carb year-before auction (four quarters back)", ks[-5], n["year_before_auction"])
check("carb latest USD/t", a[ks[-1]]["settlement_price"], n["latest_usd_t"])
check("carb year-before USD/t", a[ks[-5]]["settlement_price"], n["year_before_usd_t"])
check("carb sold pct", a[ks[-1]]["allowances_sold"] / a[ks[-1]]["allowances_offered"] * 100, n["latest_sold_pct"])

# 10. data center construction
m = {r["ts_utc"][:7]: float(r["value"]) for r in rows("census_c30_construction_monthly")
     if r["entity"] == "census_c30:private:data_center" and r["variable"] == "value_put_in_place"}
ms = sorted(m)
n = card(13)
check("dc later 12 months USD", sum(m[k] for k in ms[-12:]), n["later_usd"], 1)
check("dc earlier 12 months USD", sum(m[k] for k in ms[-24:-12]), n["earlier_usd"], 1)
check("dc 2025 USD", sum(v for k, v in m.items() if k[:4] == "2025"), n["last_full_year_usd"], 1)
check("dc 2014 USD", sum(v for k, v in m.items() if k[:4] == "2014"), n["first_year_usd"], 1)

print(f"{sum(out)} of {len(out)} match")
