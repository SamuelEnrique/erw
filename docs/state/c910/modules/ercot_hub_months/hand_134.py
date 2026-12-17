"""Chain 910 (session 23134): an ERCOT hub's daily mean prices (days on Central prevailing time) and, for each month, the swing between its
highest and lowest daily mean, and each month's mean of its intervals; csv alone (zoneinfo for the clock).

    <python> runs/c910/hand_134.py <ercot_all_hub_prices_history.csv> <entity, e.g. ercot:HB_HOUSTON> <year>
"""
import csv
import datetime as dt
import sys
from zoneinfo import ZoneInfo

path, ent, year = sys.argv[1], sys.argv[2], sys.argv[3]
tz = ZoneInfo("America/Chicago")
seen, days = set(), {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != ent or r["variable"] not in ("spp_dam", "spp_rtm"):
            continue
        if r["ts_utc"][:4] not in (year, str(int(year) + 1), str(int(year) - 1)):
            continue
        key = (r["variable"], r["ts_utc"])
        if key in seen:
            continue
        seen.add(key)
        t = dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).astimezone(tz)
        if str(t.year) != year:
            continue
        s, c = days.get((r["variable"], t.date()), (0.0, 0))
        days[(r["variable"], t.date())] = (s + float(r["value"]), c + 1)
for var in ("spp_rtm", "spp_dam"):
    print(var, "days", sum(1 for k in days if k[0] == var), "intervals", sum(c for k, (s, c) in days.items() if k[0] == var))
    best = None
    for m in range(1, 13):
        ms = {d: s / c for (v, d), (s, c) in days.items() if v == var and d.month == m}
        tot = sum(s for (v, d), (s, c) in days.items() if v == var and d.month == m)
        n = sum(c for (v, d), (s, c) in days.items() if v == var and d.month == m)
        hi = max(sorted(ms), key=lambda d: ms[d])
        lo = min(sorted(ms), key=lambda d: ms[d])
        sw = ms[hi] - ms[lo]
        print(f"  {year}-{m:02d} days {len(ms)} mean {tot / n:.4f} swing {sw:.4f} high {hi} {ms[hi]:.4f} low {lo} {ms[lo]:.4f}")
        if best is None or sw > best[1]:
            best = (m, sw)
    print("  widest swing: month", best[0], f"{best[1]:.4f}")
