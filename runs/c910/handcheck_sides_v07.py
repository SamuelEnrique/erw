"""Chain 910, builder 4 (session 23014): hand check of the side-by-side card for the thirty's v07, by another route.

    python runs/c910/handcheck_sides_v07.py

"What was the average day-ahead price at SPP's South hub in 2025, against its North hub?" The card asks spp_hub_year
once a hub. Here, with the csv module only and no code of the answer or the engine: the hub history
(iso_hub_prices_history) read line by line, only the rows of spp:SPPSOUTH_HUB and spp:SPPNORTH_HUB whose variable is
lmp_dam (no other publisher's row is kept, counted or printed); the year 2025 in SPP's local standard time, UTC-6, is
taken as the UTC instants from 2025-01-01T06:00:00Z up to, not including, 2026-01-01T06:00:00Z; an instant held twice
is counted once. For each hub: the hours held, their mean, the highest and lowest, the hours below zero. Printed beside
the card's numbers (docs/state/c910/modules/sides/v07_card.json). Exit 1 when a figure does not match.
"""
import csv
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
TABLE = "C:/Users/lossa/Documents/erw/runs/c910/in/iso_hub_prices_history.csv"
FIRST, END = "2025-01-01T06:00:00Z", "2026-01-01T06:00:00Z"
HUBS = {"south": "spp:SPPSOUTH_HUB", "north": "spp:SPPNORTH_HUB"}

with open(os.path.join(WT, "docs", "state", "c910", "modules", "sides", "v07_card.json"), encoding="utf-8") as f:
    card = json.load(f)
want = {v: k for k, v in HUBS.items()}
price = {k: {} for k in HUBS}
with open(TABLE, encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    i_e, i_v, i_t, i_x = head.index("entity"), head.index("variable"), head.index("ts_utc"), head.index("value")
    for r in rows:
        side = want.get(r[i_e])
        if side is not None and r[i_v] == "lmp_dam" and FIRST <= r[i_t] < END and r[i_t] not in price[side]:
            price[side][r[i_t]] = float(r[i_x])
ok = True
mean = {}
for side in HUBS:
    v = list(price[side].values())
    got = {"hours": len(v), "mean_usd": round(sum(v) / len(v), 4), "max_usd": max(v), "min_usd": min(v), "negative_hours": sum(1 for x in v if x < 0)}
    mean[side] = got["mean_usd"]
    print(f"{side} ({HUBS[side]}), day-ahead, 2025 in UTC-6 (8,760 hours in the year):")
    for k, x in got.items():
        c = card["numbers"][f"{side}_{k}"]
        same = abs(x - c) < 0.00006
        ok = ok and same
        print(f"   {k}: by hand {x} | card {c} | {'match' if same else 'DIFFER'}")
apart = round(max(mean.values()) - min(mean.values()), 4)
same = abs(apart - card["numbers"]["sides_apart"]) < 0.00011
ok = ok and same
print(f"largest less smallest of the means: by hand {apart} USD per MWh ({max(mean, key=mean.get)} less {min(mean, key=mean.get)}) | card sides_apart "
      f"{card['numbers']['sides_apart']} | {'match' if same else 'DIFFER'}")
print("the card's sentence:", card["subtitle"])
print("the card's paragraph begins:", card["why"].split("\n\n")[0])
print("RESULT:", "every figure matches" if ok else "A FIGURE DIFFERS")
sys.exit(0 if ok else 1)
