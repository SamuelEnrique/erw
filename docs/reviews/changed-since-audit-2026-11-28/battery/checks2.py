"""Two further checks on the battery page's files. Standard library; writes nothing.
1. The largest gap between a row's revenue column and price x decision (rounding or a fault).
2. What the daily replay of 27 November (15511cb2e) moved in the steps file against 26 November (bc6412977).
3. Every grid named in the dispatch file's comment lines and the steps file's cases (a held grid must be absent).
"""
import csv
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
P = ["regup", "regdn", "rrs", "ecrs", "nspin"]

path = os.path.join(ROOT, "site", "public", "battery", "erw_2026_battery_dispatch.csv")
text = open(path, encoding="utf-8").read().splitlines()
rows = list(csv.DictReader([ln for ln in text if not ln.startswith("#")]))
worst = 0.0
for r in rows:
    e = float(r["price_energy_usd_mwh"]) * (float(r["discharge_mw"]) - float(r["charge_mw"]))
    a = sum(0.0 if float(r["price_%s_usd_mw" % p]) == -999 else float(r["price_%s_usd_mw" % p]) * float(r["award_%s_mw" % p]) for p in P)
    worst = max(worst, abs(e + a - float(r["revenue_total_usd"])))
print("largest gap, revenue column against price x decision, USD per MW in an hour: %.8f" % worst)
sent = [r["local_day"] for r in rows if float(r["price_regup_usd_mw"]) == -999]
print("hours with the -999 sentinel:", len(sent), sorted(set(sent)))

a = json.load(open(os.path.join(HERE, "steps_bc6412977.json"), encoding="utf-8"))
b = json.load(open(os.path.join(HERE, "steps_15511cb2e.json"), encoding="utf-8"))
print("top-level keys that differ:", [k for k in a if a[k] != b[k]])
print("retrieved 26 Nov:", a["retrieved"])
print("retrieved 28 Nov:", b["retrieved"])
print("cases:", sorted(b["cases"]))
for case in sorted(b["cases"]):
    ca, cb = a["cases"].get(case), b["cases"][case]
    if ca is None:
        print(case, "new on 28 Nov")
        continue
    moved = []
    for cell, vb in cb["cells"].items():
        va = ca["cells"].get(cell)
        if va is None or len(va) != len(vb):
            moved.append((cell, "shape"))
            continue
        for i, (x, y) in enumerate(zip(va, vb)):
            if abs(x - y) > 0.005:
                moved.append((cell, cb["months"][i], x, y))
    print(case, ca["first"], ca["last"], "->", cb["first"], cb["last"], "days differ:",
          [(cb["months"][i], x, y) for i, (x, y) in enumerate(zip(ca["days"], cb["days"])) if x != y], "cells moved:", len(moved), moved[:6])
