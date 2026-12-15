"""Chain 905: the Thesis Builder's warehouse catalog as today's tables give it, written to a CSV for reading (no model call).

Usage: python runs/c905/dump_catalog.py TABLE_DIR OUT.csv
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "warehouse", "thesis"))
import series as sr  # noqa: E402

table_dir, out = sys.argv[1], sys.argv[2]
cat = sr.warehouse_catalog(table_dir, log=print)
with open(out, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["id", "table", "entity", "variable", "unit", "freq", "span", "n", "title"], extrasaction="ignore")
    w.writeheader()
    for e in cat:
        w.writerow(e)
print(f"{len(cat)} entries written to {out}")
