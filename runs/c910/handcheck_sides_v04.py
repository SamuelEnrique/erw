"""Chain 910, builder 4 (session 23014): hand check of the side-by-side card for the thirty's v04, by another route.

    python runs/c910/handcheck_sides_v04.py

"In how many hours of 2025 was the real-time price at ERCOT's West hub below zero, against the North hub?" The card
asks ercot_hub_price once a hub. Here, with the csv module only and no code of the answer or the engine: the hub
history (ercot_all_hub_prices_history) read line by line; the year 2025 in Central prevailing time is taken as the UTC
instants from 2025-01-01T06:00:00Z up to, not including, 2026-01-01T06:00:00Z (both ends are in Central standard time,
UTC-6; no time zone library is used); an instant held twice is counted once. Counted for each hub: the real-time
15-minute intervals below zero, the clock hours holding at least one, the clock hours whose mean of intervals is below
zero (a Central hour is a UTC hour: the offsets are whole hours), and the day-ahead hours below zero. Printed beside
the card's numbers (docs/state/c910/modules/sides/v04_card.json). Exit 1 when a figure does not match.
"""
import csv
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
TABLE = "C:/Users/lossa/Documents/erw/runs/c910/in/ercot_all_hub_prices_history.csv"
FIRST, END = "2025-01-01T06:00:00Z", "2026-01-01T06:00:00Z"
HUBS = {"west": "ercot:HB_WEST", "north": "ercot:HB_NORTH"}

with open(os.path.join(WT, "docs", "state", "c910", "modules", "sides", "v04_card.json"), encoding="utf-8") as f:
    card = json.load(f)
want = {v: k for k, v in HUBS.items()}
rtm = {k: {} for k in HUBS}
dam = {k: {} for k in HUBS}
with open(TABLE, encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    i_e, i_v, i_t, i_x = head.index("entity"), head.index("variable"), head.index("ts_utc"), head.index("value")
    for r in rows:
        side = want.get(r[i_e])
        if side is None or not (FIRST <= r[i_t] < END):
            continue
        box = rtm if r[i_v] == "spp_rtm" else dam if r[i_v] == "spp_dam" else None
        if box is not None and r[i_t] not in box[side]:
            box[side][r[i_t]] = float(r[i_x])
ok = True
got = {}
for side in HUBS:
    below = [t for t, x in rtm[side].items() if x < 0]
    hours = {}
    for t, x in rtm[side].items():
        hours.setdefault(t[:13], []).append(x)
    got[side] = {"rtm_intervals": len(rtm[side]), "rtm_negative_intervals": len(below), "rtm_hours_any_negative": len({t[:13] for t in below}),
                 "rtm_hours_mean_negative": sum(1 for v in hours.values() if sum(v) / len(v) < 0), "dam_hours": len(dam[side]),
                 "dam_hours_negative": sum(1 for x in dam[side].values() if x < 0),
                 "rtm_mean_usd": round(sum(rtm[side].values()) / len(rtm[side]), 3), "dam_mean_usd": round(sum(dam[side].values()) / len(dam[side]), 3)}
    print(f"{side} ({HUBS[side]}), 2025 in Central prevailing time:")
    for k, v in got[side].items():
        c = card["numbers"][f"{side}_{k}"]
        same = abs(v - c) < 0.0006
        ok = ok and same
        print(f"   {k}: by hand {v} | card {round(c, 3) if isinstance(c, float) else c} | {'match' if same else 'DIFFER'}")
key = card["side_number"]["key"]
apart = max(g[key] for g in got.values()) - min(g[key] for g in got.values())
same = apart == card["numbers"]["sides_apart"]
ok = ok and same
print(f"compared on {key} ({card['side_number']['label']}): largest less smallest by hand {apart} | card sides_apart {card['numbers']['sides_apart']} | "
      f"{'match' if same else 'DIFFER'}")
print("the card's sentence:", card["subtitle"])
print("the card's paragraph begins:", card["why"].split("\n\n")[0])
print("RESULT:", "every figure matches" if ok else "A FIGURE DIFFERS")
sys.exit(0 if ok else 1)
