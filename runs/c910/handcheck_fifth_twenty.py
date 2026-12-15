"""Chain 910 (session 23021): two of the fifth twenty's figures by another route: the csv module over Berkeley Lab's
file, none of the answer's code and no pandas.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_fifth_twenty.py

e12  the battery requests that entered ERCOT's queue in 2021, by what became of them, by count
e13  every request that entered CAISO's queue in 2020, by what became of it, by count and by MW (capacity_mw)
"""
import csv

P = r"C:\Users\lossa\Documents\erw\runs\c910\in\lbnl_interconnection_queue.csv"
a, b, bmw = {}, {}, {}
with open(P, encoding="utf-8", newline="") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        year = (r.get("q_year") or "").strip()
        if not year:
            continue
        y, s = int(float(year)), r["status"].strip()
        if r["region"] == "ERCOT" and y == 2021 and any((r.get(f"type_{k}") or "").strip() == "Battery" for k in (1, 2, 3)):
            a[s] = a.get(s, 0) + 1
        if r["region"] == "CAISO" and y == 2020:
            b[s] = b.get(s, 0) + 1
            bmw[s] = bmw.get(s, 0.0) + float(r["capacity_mw"] or 0)
n = sum(a.values())
print(f"e12: {n} battery requests entered ERCOT's queue in 2021: " + ", ".join(f"{k} {v} ({v / n * 100:.1f}%)" for k, v in sorted(a.items())))
n, mw = sum(b.values()), sum(bmw.values())
print(f"e13: {n} requests, {mw:,.0f} MW, entered CAISO's queue in 2020: "
      + ", ".join(f"{k} {b[k]} ({b[k] / n * 100:.1f}%), {bmw[k]:,.0f} MW ({bmw[k] / mw * 100:.1f}%)" for k in sorted(b)))
