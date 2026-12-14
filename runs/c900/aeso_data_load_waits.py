"""Chain 900, part E (session 21027): Alberta (Canada). Each project whose MW Type is "Data Load" in any saved copy of
the operator's connection project list (read as aeso_data_load.py reads them; no request): its applied-on date as the
list prints it, the last copy it stands in and the status there. Printed: how many were ever filed Recently Energized
or Recently Cancelled, and for those still in the stages on the last copy, the days from applied-on to that copy (a
lower bound on the wait, nothing more). Totals and quantiles only: no project named.
    python runs/c900/aeso_data_load_waits.py
"""
import datetime as dt
import importlib.util
import os
import statistics

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
spec = importlib.util.spec_from_file_location("llw", os.path.join(ROOT, "warehouse", "connectors", "large_load_waits.py"))
llw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(llw)
RAW = os.path.join(ROOT, "warehouse", "raw", "large_load_waits")

copies = {}
for c in llw.read_captures(RAW):
    if c["publisher"] != "aeso" or c["status"] != "200" or not c["file"]:
        continue
    path = os.path.join(RAW, c["file"])
    if not os.path.exists(path) or not path.lower().endswith((".xls", ".xlsx")):
        continue
    day, _f, _w = llw.aeso_day(path, c.get("last_modified", ""), c["original"])
    if day and day not in copies:
        copies[day] = llw.read_aeso(path)[0]

last_day = max(copies)
seen = {}
for day in sorted(copies):
    for r in copies[day]:
        if r["mw_type"].lower() != "data load":
            continue
        p = seen.setdefault(r["id"], {"first": day, "applied": r["queue_date"], "ends": set()})
        p["last"], p["status"] = day, r["status_words"]
        if r["status_words"].lower() in llw.AESO_ENDS:
            p["ends"].add(r["status_words"])
        if not p["applied"] and r["queue_date"]:
            p["applied"] = r["queue_date"]

print(f"copies read: {len(copies)}, last {last_day}; Data Load projects ever listed: {len(seen)}")
for end in ("Recently Energized", "Recently Cancelled"):
    print(f"  ever filed {end}: {sum(end in p['ends'] for p in seen.values())}")
gone = [p for p in seen.values() if p["last"] != last_day and not p["ends"]]
print(f"  left the list with no end filed: {len(gone)}")
open_ = [p for p in seen.values() if p["last"] == last_day and p["status"].lower() not in llw.AESO_ENDS]
days = sorted((dt.date.fromisoformat(last_day) - dt.date.fromisoformat(p["applied"])).days for p in open_ if p["applied"])
print(f"in the stages on {last_day}: {len(open_)}, of which with an applied-on date: {len(days)}")
if days:
    q = statistics.quantiles(days, n=4) if len(days) > 1 else [days[0]] * 3
    print(f"  days from applied-on to {last_day} (lower bounds): min {days[0]}, quartiles {q[0]:.0f} / {q[1]:.0f} / {q[2]:.0f}, max {days[-1]}")
    print(f"  in months of 30.4375 days: median {statistics.median(days)/30.4375:.2f}, max {days[-1]/30.4375:.2f}")
stages = {}
for p in open_:
    stages[p["status"]] = stages.get(p["status"], 0) + 1
print("  by stage on the last copy:", dict(sorted(stages.items())))
