"""Chain 910 (session 23144): the plain mean of an ERCOT reserve product's daily day-ahead means (ercot_as_prices_daily, mcpc_dam_mean)
over a span of months, the day as the table's ts_utc date gives it; csv alone.

    <python> runs/c910/hand_144.py <ercot_as_prices_daily.csv> <REGUP|ECRS|...> <first YYYY-MM> <last YYYY-MM>
"""
import csv
import sys

path, code, a, b = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
v, hours, has = {}, 0, 0
extra = {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != f"ercot:{code}" or not a <= r["ts_utc"][:7] <= b:
            continue
        if r["variable"] == "mcpc_dam_mean":
            v[r["ts_utc"][:10]] = float(r["value"])
        elif r["variable"] in ("mcpc_dam_hours", "mcpc_dam_hours_in_day"):
            extra.setdefault(r["variable"], 0)
            extra[r["variable"]] += int(float(r["value"]))
print(code, a, "to", b, "days", len(v), "mean of daily means", round(sum(v.values()) / len(v), 6), "hours", extra)
