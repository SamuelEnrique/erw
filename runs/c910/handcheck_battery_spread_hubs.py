"""Chain 910: the battery_spread_hubs card's numbers by another route.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_battery_spread_hubs.py <card.json>

The csv module and the standard library only: no pandas, no time zone library, no code shared with the module. The
table's file is streamed line by line; the Central clock is worked out by the rule itself (daylight time from 08:00 UTC
on the second Sunday of March to 07:00 UTC on the first Sunday of November, UTC-5; otherwise UTC-6); an hour's price is
the mean of the intervals held in it; a day's gap is the mean of its N dearest hours less the mean of its N cheapest; a
day counts when every hub holds 23 hours of it. The months and N are read from the card's own rows.
"""
import csv
import datetime as dt
import json
import sys

PATH = r"C:\Users\lossa\Documents\erw\runs\c910\in\ercot_all_hub_prices_history.csv"
HUBS = {"HB_NORTH": "North", "HB_HOUSTON": "Houston", "HB_SOUTH": "South", "HB_WEST": "West"}


def nth_sunday(year, month, n):
    d = dt.date(year, month, 1)
    d += dt.timedelta(days=(6 - d.weekday()) % 7)
    return d + dt.timedelta(weeks=n - 1)


def offset(t):
    """Hours behind UTC on the Central clock at the UTC time t."""
    a = dt.datetime.combine(nth_sunday(t.year, 3, 2), dt.time(8))
    b = dt.datetime.combine(nth_sunday(t.year, 11, 1), dt.time(7))
    return 5 if a <= t < b else 6


with open(sys.argv[1], encoding="utf-8") as f:
    card = json.load(f)
n = card["numbers"]
k = int(n["hours_each_end"])
months = sorted({r["month"] for r in card["rows"]})
lo = (dt.datetime.strptime(months[0] + "-01", "%Y-%m-%d") - dt.timedelta(days=1)).strftime("%Y-%m-%dT00:00:00Z")
y, m = int(months[-1][:4]), int(months[-1][5:7])
hi = (dt.datetime(y + 1, 1, 2) if m == 12 else dt.datetime(y, m + 1, 2)).strftime("%Y-%m-%dT00:00:00Z")
print("card:", card["question"])
print("months", months[0], "to", months[-1], "| hours at each end:", k)

seen = set()
hour = {}        # (node, local day, local hour key) -> [sum, count]
with open(PATH, encoding="utf-8", newline="") as f:
    pos = f.tell()
    line = f.readline()
    while line.startswith("#"):
        pos = f.tell()
        line = f.readline()
    f.seek(pos)
    for r in csv.DictReader(f):
        if r["market"] != "ercot_rtm" or r["node"] not in HUBS or not (lo <= r["ts_utc"] < hi):
            continue
        key = (r["node"], r["ts_utc"])
        if key in seen:
            continue
        seen.add(key)
        t = dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(minute=0, second=0)
        local = t - dt.timedelta(hours=offset(t))
        if local.strftime("%Y-%m") not in months:
            continue
        hk = (r["node"], local.strftime("%Y-%m-%d"), t)      # the UTC hour as the key: the repeated local hour stays two hours
        s = hour.setdefault(hk, [0.0, 0])
        s[0] += float(r["value"])
        s[1] += 1
by_day = {}
for (node, day, _t), (s, c) in hour.items():
    by_day.setdefault((node, day), []).append(s / c)
days = sorted({d for (_n, d) in by_day})
joint = [d for d in days if all(len(by_day.get((node, d), [])) >= 23 for node in HUBS)]
gap = {}
worst = {}
for node, name in HUBS.items():
    tot = 0.0
    for d in joint:
        p = sorted(by_day[(node, d)])
        g = sum(p[-k:]) / k - sum(p[:k]) / k
        tot += g
        if g > worst.get(name, (0, ""))[0]:
            worst[name] = (g, d)
    gap[name] = tot / len(joint)
wide, narrow = max(gap, key=gap.get), min(gap, key=gap.get)
ok = True
checks = [("days", len(joint), n["days"], 0)] + [(f"{h.lower()}_gap_usd_mwh", gap[h], n[f"{h.lower()}_gap_usd_mwh"], 0.0005) for h in sorted(gap)]
checks += [("widest_gap_usd_mwh", gap[wide], n["widest_gap_usd_mwh"], 0.0005), ("narrowest_gap_usd_mwh", gap[narrow], n["narrowest_gap_usd_mwh"], 0.0005),
           ("hubs_apart_usd_mwh", gap[wide] - gap[narrow], n["hubs_apart_usd_mwh"], 0.0005),
           ("widest_hub_widest_day_gap_usd_mwh", worst[wide][0], n["widest_hub_widest_day_gap_usd_mwh"], 0.0005)]
for label, mine, theirs, tol in checks:
    same = abs(float(mine) - float(theirs)) <= tol
    ok = ok and same
    print(f"{label}: by hand {mine:,.4f} | card {theirs:,.4f} | {'MATCH' if same else 'DIFFER'}")
for label, mine, theirs in (("widest_hub", wide, n["widest_hub"]), ("narrowest_hub", narrow, n["narrowest_hub"]), ("widest_hub_widest_day", worst[wide][1], n["widest_hub_widest_day"])):
    same = mine == theirs
    ok = ok and same
    print(f"{label}: by hand {mine} | card {theirs} | {'MATCH' if same else 'DIFFER'}")
print(len(checks) + 3, "figures;", "ALL MATCH" if ok else "NOT ALL MATCH")
sys.exit(0 if ok else 1)
