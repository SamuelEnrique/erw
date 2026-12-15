"""Chain 910 (session 23032): the hand check of fb08 by another route: the csv module, no pandas, no module code.

    <python> runs\\c910\\fb08_hand.py <path of lbnl_interconnection_queue.csv>

Counts Berkeley Lab's CAISO requests of entry year 2021 with Battery among their types, by status, and prints the shares of all that
entered.
"""
import csv
import sys
from collections import Counter

n = Counter()
with open(sys.argv[1], encoding="utf-8", newline="") as f:
    rows = csv.DictReader(line for line in f if not line.startswith("#"))
    for r in rows:
        if r["region"] != "CAISO":
            continue
        types = [r[k].strip() for k in ("type_1", "type_2", "type_3") if r[k].strip() and r[k].strip().lower() != "nan"]
        if "Battery" not in types:
            continue
        qy = r["q_year"].strip()
        if not qy or qy.lower() == "nan" or int(float(qy)) != 2021:
            continue
        n[r["status"].strip() or "unknown"] += 1
total = sum(n.values())
print("CAISO, Battery among the types, entered 2021:", dict(n), "total", total)
for s in ("operating", "withdrawn"):
    print(f"{s}: {n[s]} of {total} = {n[s] / total * 100:.4f}%")
still = n["active"] + n["suspended"]
print(f"still active or suspended: {still} of {total} = {still / total * 100:.4f}%")
