"""Chain 910 (session 23120): a spot price's mean over two spans of days, and the days past a level, csv module alone.

    <python> runs/c910/hand_120.py <eia_fuel_spot_prices.csv> <entity> <from> <to> [<from2> <to2>] [above|below <level>]
"""
import csv
import sys

path, ent = sys.argv[1:3]
rest = sys.argv[3:]
level = None
if len(rest) >= 2 and rest[-2] in ("above", "below"):
    level = (rest[-2], float(rest[-1]))
    rest = rest[:-2]
spans = [(rest[i], rest[i + 1]) for i in range(0, len(rest), 2)]
vals = {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == ent and r["variable"] == "spot_price" and r["value"] != "":
            vals[r["ts_utc"][:10]] = float(r["value"])
for a, b in spans:
    v = [x for d, x in vals.items() if a <= d <= b]
    line = f"{ent} {a} to {b}: days={len(v)} mean={sum(v) / len(v):.4f}"
    if level:
        way, x = level
        line += f" days_{way}_{x}={sum(1 for y in v if (y > x if way == 'above' else y < x))}"
    print(line)
