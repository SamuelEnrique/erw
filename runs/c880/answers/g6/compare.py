"""Chain 880 g6: compare route 1 CSVs with route 2 (awk) output, row by row. Prints every row that differs."""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOL = {"q37_price.csv": 0.001, "q38_bill.csv": 0.001, "q39_windsun.csv": 0.001}
PAIRS = [("q37_price.csv", "r2_q37.txt"), ("q38_bill.csv", "r2_q38.txt"), ("q39_windsun.csv", "r2_q39.txt")]
bad = 0
for r1, r2 in PAIRS:
    one = {row[0]: row for row in csv.reader(open(os.path.join(HERE, r1), encoding="utf-8")) if row[0] != "state"}
    two = {row[0]: row for row in csv.reader(open(os.path.join(HERE, r2), encoding="utf-8"))}
    n = 0
    for s, row in one.items():
        o = two.get(s)
        if o is None:
            print(r1, s, "absent from route 2"); bad += 1; continue
        for i in range(1, 4):
            x, y = row[i], o[i]
            if (x == "") != (y == ""):
                print(r1, s, "col", i, "route1", x, "route2", y); bad += 1
            elif x and abs(float(x) - float(y)) > TOL[r1]:
                print(r1, s, "col", i, "route1", x, "route2", y); bad += 1
        n += 1
    print(r1, "rows compared", n)
print("rows differing:", bad)
sys.exit(1 if bad else 0)
