"""Chain 906, Part D: for each ready chart (docs/state/c906/ready/*/chart_N.csv), the newest value against the value
before it and against the same period a year earlier, from the chart's own values. A newest value under 0.4 or over
2.5 times both is marked, for a reader to look at; nothing is changed. No model call, no request.

Usage: python runs/c906/newest_values.py docs/state/c906/ready
"""
import csv
import glob
import os
import sys


def main(root):
    marked = 0
    for p in sorted(glob.glob(os.path.join(root, "0*", "chart_*.csv"))):
        with open(p, encoding="utf-8") as f:
            v = [(r["period"], float(r["value"])) for r in csv.DictReader(f) if r.get("value")]
        if len(v) < 3:
            continue
        last, prev = v[-1], v[-2]
        ago = next((x for x in v if x[0] == f"{int(last[0][:4]) - 1}{last[0][4:]}"), None)
        r1 = last[1] / prev[1] if prev[1] else float("inf")
        r2 = last[1] / ago[1] if ago and ago[1] else None
        out = (r1 < 0.4 or r1 > 2.5) and (r2 is None or r2 < 0.4 or r2 > 2.5)
        marked += out
        name = os.path.relpath(p, root).replace(os.sep, "/")
        print(f"{name:42s} newest {last[0]} {last[1]:>16,.2f}  over the one before {r1:6.2f}  over a year earlier "
              f"{('%6.2f' % r2) if r2 else '   n/a'}{'  MARKED' if out else ''}")
    print(f"{marked} marked")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
