"""Chain 910 (session 23111): the Central days of a year with an ERCOT hub price past a level, with the csv module alone.

    <python> runs/c910/hand_111.py <ercot_all_hub_prices_history.csv> <node> <year> <above level, or "neg">
"""
import csv
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

path, node, year, lvl = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
tz = ZoneInfo("America/Chicago")
days = {"spp_dam": set(), "spp_rtm": set()}
held, hours, seen = set(), 0, set()
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "ercot:" + node or r["variable"] not in days or (r["variable"], r["ts_utc"]) in seen:
            continue
        t = datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).astimezone(tz)
        if t.year != year:
            continue
        seen.add((r["variable"], r["ts_utc"]))
        v = float(r["value"])
        past = v < 0 if lvl == "neg" else v > float(lvl)
        if r["variable"] == "spp_dam":
            held.add(t.date())
        if past:
            days[r["variable"]].add(t.date())
            hours += r["variable"] == "spp_dam"
print(node, year, lvl, "days_held", len(held), "dam_days_past", len(days["spp_dam"]), "rtm_days_past", len(days["spp_rtm"]), "dam_hours_past", hours)
