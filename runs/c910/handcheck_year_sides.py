"""Chain 910 (session 23024): two year-against-year cards by another route: the csv module, none of the answers' code, no
pandas and no time zone library.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_year_sides.py

y02  the mean day-ahead price at ERCOT's hub average in 2025 and in 2024 (the year on the Central clock: daylight time
     from 08:00 UTC on the second Sunday of March to 07:00 UTC on the first Sunday of November, UTC-5; otherwise UTC-6)
     the batteries that began operating in Texas in 2025, 2024 and 2023 and still operated in the table's month
"""
import csv
import datetime as dt

IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"


def nth_sunday(year, month, n):
    d = dt.date(year, month, 1)
    d += dt.timedelta(days=(6 - d.weekday()) % 7)
    return d + dt.timedelta(weeks=n - 1)


def central(t):
    a = dt.datetime.combine(nth_sunday(t.year, 3, 2), dt.time(8))
    b = dt.datetime.combine(nth_sunday(t.year, 11, 1), dt.time(7))
    return t - dt.timedelta(hours=5 if a <= t < b else 6)


tot, seen = {}, set()
with open(f"{IN}\\ercot_all_hub_prices_history.csv", encoding="utf-8", newline="") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "ercot:HB_HUBAVG" or r["variable"] != "spp_dam" or r["ts_utc"][:4] not in ("2024", "2025", "2026") or r["ts_utc"] in seen:
            continue
        seen.add(r["ts_utc"])
        y = central(dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ")).year
        s, k = tot.get(y, (0.0, 0))
        tot[y] = (s + float(r["value"]), k + 1)
for y in (2025, 2024):
    s, k = tot[y]
    print(f"ERCOT hub average, day-ahead, {y}: {k} hours, mean USD {s / k:.2f} per MWh")

mw = {}
with open(f"{IN}\\eia860m_operating_generators.csv", encoding="utf-8", newline="") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["technology"] == "Batteries" and r["state"] == "TX":
            y = str(r["operating_year"])[:4]
            a, k = mw.get(y, (0.0, 0))
            mw[y] = (a + float(r["nameplate_mw"]), k + 1)
print("Texas batteries by the year they began operating: " + "; ".join(f"{y} {mw[y][0]:,.1f} MW ({mw[y][1]} generators)" for y in ("2025", "2024", "2023")))
