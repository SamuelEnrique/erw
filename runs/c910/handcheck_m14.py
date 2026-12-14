"""Chain 910, the second twenty's m14, by another route (the csv module, no pandas, none of the answer's code):
of the MW of the projects that had left the Southwest Power Pool's queue, the share that reached operation.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_m14.py
"""
import csv

P = r"C:\Users\lossa\Documents\erw\runs\c910\in\lbnl_interconnection_queue.csv"
n = {"operating": 0, "withdrawn": 0}
mw = {"operating": 0.0, "withdrawn": 0.0}
with open(P, encoding="utf-8", newline="") as f:
    rows = csv.DictReader(line for line in f if not line.startswith("#"))
    for r in rows:
        if r["region"] != "SPP" or r["status"].strip() not in n:
            continue
        n[r["status"].strip()] += 1
        mw[r["status"].strip()] += float(r["capacity_mw"] or 0)
left, left_mw = n["operating"] + n["withdrawn"], mw["operating"] + mw["withdrawn"]
print(f"projects that left: {left} (operating {n['operating']}, withdrawn {n['withdrawn']}); by count {n['operating'] / left * 100:.1f}% and {n['withdrawn'] / left * 100:.1f}%")
print(f"MW that left: {left_mw:,.0f} (operating {mw['operating']:,.0f}, withdrawn {mw['withdrawn']:,.0f}); by MW {mw['operating'] / left_mw * 100:.1f}% and {mw['withdrawn'] / left_mw * 100:.1f}%")
