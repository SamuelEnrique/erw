"""Chain 910 (session 23020): the second thirty's n02 by another route: the csv module, the table streamed line by line,
none of the answer's code, no pandas and no time zone library. The highest real-time interval and the highest day-ahead
hour of 2025 at ERCOT's hub average, each with its time on the Central clock (daylight time from 08:00 UTC on the second
Sunday of March to 07:00 UTC on the first Sunday of November, UTC-5; otherwise UTC-6). The year is 2025 on that clock.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_ercot_highest.py
"""
import csv
import datetime as dt

P = r"C:\Users\lossa\Documents\erw\runs\c910\in\ercot_all_hub_prices_history.csv"


def nth_sunday(year, month, n):
    d = dt.date(year, month, 1)
    d += dt.timedelta(days=(6 - d.weekday()) % 7)
    return d + dt.timedelta(weeks=n - 1)


def central(t):
    a = dt.datetime.combine(nth_sunday(t.year, 3, 2), dt.time(8))
    b = dt.datetime.combine(nth_sunday(t.year, 11, 1), dt.time(7))
    return t - dt.timedelta(hours=5 if a <= t < b else 6)


best = {}
seen = set()
with open(P, encoding="utf-8", newline="") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "ercot:HB_HUBAVG" or r["variable"] not in ("spp_rtm", "spp_dam") or r["ts_utc"][:4] not in ("2025", "2026"):
            continue
        key = (r["variable"], r["ts_utc"])
        if key in seen:
            continue
        seen.add(key)
        local = central(dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ"))
        if local.year != 2025:
            continue
        v = float(r["value"])
        if r["variable"] not in best or v > best[r["variable"]][0]:
            best[r["variable"]] = (v, local, r["ts_utc"])
for var, name in (("spp_rtm", "real-time 15-minute interval"), ("spp_dam", "day-ahead hour")):
    v, local, utc = best[var]
    print(f"highest {name} of 2025 at HB_HUBAVG: USD {v:,.2f} per MWh, beginning {local.strftime('%d %B %Y, %H:%M')} Central ({utc})")
