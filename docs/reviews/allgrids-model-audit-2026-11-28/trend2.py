"""Session 11415: the trends' means held to their own figure more tightly, and the hover's first and last month set
beside the same month a year before.

  1. A mean over the period (a price, the carbon intensity) is the hour-weighted mean of its months when every hour is
     held: sum(month mean x hours of the month) / hours. Set against the cell's own figure, and the year 2025 against
     the months of 2025. Hours of a UTC month: its days x 24.
  2. The trend's hover names the first month (24 months back) and the last: two different calendar months. For every
     trend, the change first-to-last against the change of the last month over the same month a year before.
"""
import calendar
import json
import os
import sys

D = os.path.join(sys.argv[1], "site", "data", "siting", "regions")
idx = json.load(open(os.path.join(D, "index.json"), encoding="utf-8"))
F = {p["id"]: json.load(open(os.path.join(D, p["file"]), encoding="utf-8")) for p in idx["places"]}


def hours(m):
    y, mo = int(m[:4]), int(m[5:7])
    return calendar.monthrange(y, mo)[1] * 24


def cells(o, path):
    if isinstance(o, dict):
        if isinstance(o.get("trend"), dict):
            yield path, o
        for k, v in o.items():
            if k not in ("trend", "years"):
                yield from cells(v, path + [k])
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from cells(v, path + [i])


tight = []
seasonal = []
for pid, f in F.items():
    sec = f["sections"]
    for path, c in cells(sec, []):
        name = ".".join(str(p) for p in path)
        t = c["trend"]
        ms, vs = t["months"], t["v"]
        if name.endswith(".mean") or name.endswith("intensity"):
            hours_cell = None
            if name.endswith(".mean"):
                hub = sec[path[0]][path[1]][path[2]]
                hours_cell = (hub.get("hours") or {}).get("v")
            last = list(zip(ms[12:], vs[12:]))
            if all(v is not None for _m, v in last) and c.get("v") is not None:
                full = sum(hours(m) for m, _v in last)
                w = sum(v * hours(m) for m, v in last) / full
                if hours_cell is None or hours_cell == full:
                    tight.append((pid, name, c["v"], round(w, 4), abs(w - c["v"]) <= 0.0051 + 0.006, hours_cell, full))
        good = [(m, v) for m, v in zip(ms, vs) if v is not None]
        if len(good) >= 13 and vs[0] is not None and vs[-1] is not None and vs[11] is not None and vs[0] != 0 and vs[11] != 0:
            ft = (vs[-1] / vs[0] - 1) * 100
            yoy = (vs[-1] / vs[11] - 1) * 100
            seasonal.append((pid, name, ms[0], vs[0], ms[11], vs[11], ms[-1], vs[-1], round(ft, 1), round(yoy, 1)))

print("means held to the hour-weighted mean of their 12 months (every hour held):", len(tight),
      "; agree to the file's rounding:", sum(1 for x in tight if x[4]))
for x in tight:
    if not x[4]:
        print("   DIFFERS", x)
print("examples:", tight[:3])
print()
print("trends whose hover endpoints (first month, last month) are compared:", len(seasonal))
opp = [s for s in seasonal if (s[8] > 0) != (s[9] > 0) and abs(s[8]) >= 1 and abs(s[9]) >= 1]
big = [s for s in seasonal if abs(s[8]) >= 2 * max(abs(s[9]), 1) and abs(s[8]) >= 10]
print("  the first-to-last change and the same-month change run opposite ways (each at least 1 percent):", len(opp))
print("  the first-to-last change at least twice the same-month change and at least 10 percent:", len(big))
for s in sorted(big, key=lambda s: -abs(s[8] - s[9]))[:12]:
    print(f"   {s[0]} {s[1]}: {s[2]} {s[3]} to {s[6]} {s[7]}: {s[8]:+.1f} percent; {s[4]} {s[5]} to {s[6]}: {s[9]:+.1f} percent")
for s in opp[:6]:
    print(f"   opposite: {s[0]} {s[1]}: first-to-last {s[8]:+.1f}, same month {s[9]:+.1f}")
