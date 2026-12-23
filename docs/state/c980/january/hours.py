#!/usr/bin/env python3
"""Adds January's and July's average day to figures.json: hours.py <out of hours.sh> <figures.json>. Eastern time; stops unless every hour of both months is there."""
import csv, datetime as dt, json, sys
from zoneinfo import ZoneInfo
S, N, G = {}, {}, set()
for t, v, n in csv.reader(open(sys.argv[1])):
    l = dt.datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(ZoneInfo("America/New_York"))
    if l.year == 2026 and l.month in (1, 7): k = (l.month, l.hour); S[k] = S.get(k, 0) + float(v); N[k] = N.get(k, 0) + 1; G.add(int(n))
if set(N.values()) != {31} or len(N) != 48: raise SystemExit("stopped: hours missing")
J, U = ([round(S[m, h] / 31e3, 1) for h in range(24)] for m in (1, 7)); peaks = lambda V: [h for h in range(1, 23) if V[h] >= V[h - 1] and V[h] > V[h + 1]]
o = json.load(open(sys.argv[2], encoding="utf-8")); o["figures"]["hours_2026"] = {"january": J, "july": U, "january_peaks": peaks(J), "july_peak": U.index(max(U)), "july_peaks": peaks(U), "grids_added_up": sorted(G)}
json.dump(o, open(sys.argv[2], "w", encoding="utf-8", newline="\n"), indent=1); print(peaks(J), peaks(U), sorted(G), J[peaks(J)[0]], max(U))
