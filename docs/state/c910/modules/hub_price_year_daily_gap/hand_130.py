"""Chain 910 (session 23130): a CAISO hub's daily gap between its N dearest and N cheapest day-ahead hours, days on UTC-8, csv alone.

    <python> runs/c910/hand_130.py <iso_hub_prices_history.csv> <entity> <year> <N>
"""
import csv
import datetime as dt
import sys

path, ent, year, k = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
seen, by = set(), {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != ent or r["variable"] != "lmp_dam":
            continue
        t = dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ") - dt.timedelta(hours=8)
        if t in seen or str(t.year) != year:
            continue
        seen.add(t)
        by.setdefault(t.date().isoformat(), []).append(float(r["value"]))
gaps = {d: sum(sorted(v)[-k:]) / k - sum(sorted(v)[:k]) / k for d, v in by.items() if len(v) == 24}
wide = max(sorted(gaps), key=lambda d: gaps[d])
narrow = min(sorted(gaps), key=lambda d: gaps[d])
print(ent, year, k, "days", len(gaps), f"mean {sum(gaps.values()) / len(gaps):.6f}", "widest", wide, f"{gaps[wide]:.4f}", "narrowest", narrow,
      f"{gaps[narrow]:.4f}")
