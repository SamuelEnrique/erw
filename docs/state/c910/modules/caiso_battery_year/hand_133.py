"""Chain 910 (session 23133): CAISO's battery fleet over a year from caiso_fuel_supply_history and caiso_fuel_supply (batteries_mw, each
hour's mean of its twelve 5-minute values, positive discharging), on Pacific standard time (UTC-8), csv alone. Where both tables hold an
hour, the newer table's row is taken.

    <python> runs/c910/hand_133.py <in folder> <year>
"""
import csv
import datetime as dt
import os
import sys

folder, year = sys.argv[1], int(sys.argv[2])
vals = {}
for name in ("caiso_fuel_supply_history.csv", "caiso_fuel_supply.csv"):
    with open(os.path.join(folder, name), encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            if r["variable"] != "batteries_mw":
                continue
            t = dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ") - dt.timedelta(hours=8)
            if t.year == year:
                vals[t] = float(r["value"])
need = (dt.datetime(year + 1, 1, 1) - dt.datetime(year, 1, 1)).days * 24
hi = max(sorted(vals), key=lambda t: vals[t])
lo = min(sorted(vals), key=lambda t: vals[t])
print("year", year, "hours held", len(vals), "of", need, f"({len(vals) / need * 100:.2f}%)")
print("highest discharge hour (PST start)", hi, f"{vals[hi]:.4f}")
print("highest charge hour (PST start)", lo, f"{vals[lo]:.4f}")
print(f"discharged_mwh {sum(v for v in vals.values() if v > 0):.4f}")
print(f"charged_mwh {sum(-v for v in vals.values() if v < 0):.4f}")
days = {}
for t in vals:
    days[t.date()] = days.get(t.date(), 0) + 1
print("days short of 24 hours:", len([d for d in days if days[d] < 24]), "days with no hour:", (dt.date(year, 12, 31) - dt.date(year, 1, 1)).days + 1 - len(days))
