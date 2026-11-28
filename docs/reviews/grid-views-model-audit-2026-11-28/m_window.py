"""Session 11410 (finding 6, a figure): the newest window counted from the build's UTC day (the builder) against 35
days ending on the last day of demand. Measures, on each grid's page file, what the glance and the window line print
under each rule. Daily rows only (the hourly rows of the days the other rule adds are not in the file).
    python m_window.py <worktree>
"""
import datetime as dt
import json
import os
import sys

ROOT = sys.argv[1]
D = os.path.join(ROOT, "site", "data", "conditions")
GLANCE = ["demand_peak", "out_max", "cons_hours", "adder_hours"]

for op in ["ercot", "caiso", "spp", "miso", "pjm", "nyiso", "isone"]:
    f = json.load(open(os.path.join(D, op + ".json"), encoding="utf-8"))
    dc = f["daily_columns"]
    rec = [w for w in f["windows"] if w["id"] == "recent"][0]
    i = dc.index("demand_peak")
    last = max(r[0] for r in f["daily"] if r[i] is not None)
    alt = ((dt.date.fromisoformat(last) - dt.timedelta(days=34)).isoformat(), last)

    def glance(w):
        out = []
        for c in GLANCE:
            j = dc.index(c)
            best = None
            for r in f["daily"]:
                if w[0] <= r[0] <= w[1] and r[j] is not None and (best is None or r[j] > best[1]):
                    best = (r[0], r[j])
            if best and not (c == "adder_hours" and best[1] <= 0):
                out.append((c, round(best[1]), best[0]))
        return out

    days_now = (dt.date.fromisoformat(rec["end"]) - dt.date.fromisoformat(rec["start"])).days + 1
    rows_now = sum(1 for r in f["daily"] if rec["start"] <= r[0] <= rec["end"])
    hours_now = len(f["hourly"].get("recent", []))
    print(f"{op}: now {rec['start']} to {rec['end']} ({days_now} days, {rows_now} with a daily row, {hours_now} hours drawn); "
          f"glance {glance((rec['start'], rec['end']))}")
    print(f"{' ' * len(op)}  35 days to the last day of demand: {alt[0]} to {alt[1]}; glance {glance(alt)}")
