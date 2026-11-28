"""Session 11415: what a siting lead would weigh that the regions table does not: ERCOT's load zones against the
hub the table reads (ERCOT Hub Average), day-ahead, November 2025 to October 2026, from the datacenter page's own
public files (site/data/datacenter/ercot_2025.json and ercot_2026.json, hours in US Central standard time, a year
file's hour 0 being 1 January 00:00 standard time). The regions files' window is in UTC: six hours apart at each end.
"""
import datetime as dt
import json
import os
import sys

D = os.path.join(sys.argv[1], "site", "data", "datacenter")
vals = {}
for y in (2025, 2026):
    f = json.load(open(os.path.join(D, f"ercot_{y}.json"), encoding="utf-8"))
    start = dt.datetime(y, 1, 1)
    for reg, r in f["regions"].items():
        da = r.get("da") if isinstance(r, dict) else None
        if da is None:
            continue
        series = da if isinstance(da, list) else da.get("v")
        s0 = 0 if isinstance(da, list) else int(da.get("s") or 0)   # the first hour the series holds
        for i, v in enumerate(series or []):
            t = start + dt.timedelta(hours=s0 + i)
            if dt.datetime(2025, 11, 1) <= t < dt.datetime(2026, 11, 1) and v is not None:
                vals.setdefault(reg, []).append(v)
out = {k: (sum(v) / len(v), len(v)) for k, v in vals.items()}
hub = out.get("HB_HUBAVG")
print("ERCOT day-ahead means, Nov 2025 to Oct 2026 (standard time), USD/MWh; hours held:")
for k, (m, n) in sorted(out.items(), key=lambda kv: kv[1][0]):
    print(f"  {k}: {m:.2f} ({n} hours){'' if not hub else f'; against the Hub Average {m - hub[0]:+.2f}'}")
