# Session 11411: each spread row's "Made of" hover (its inputs) against the series it names: the hub's day-ahead mean
# on the day the hover gives, Henry Hub on the gas day it gives, and the row's latest made again from them. Public only.
import json
import os

import restate_board as rb

HELD = ("nyiso", "isone", "miso", "pjm")
hh = dict(rb.series("eia-henry-hub-spot") or [])
n = bad = 0
for r in rb.OK:
    i = r.get("inputs")
    if not i or r["id"].startswith(HELD) or "gas" not in i:
        continue
    hub_id = r["id"].rsplit("-", 1)[0] + "-da"
    hs = dict(rb.series(hub_id) or [])
    t, gt = rb.day(i["t"]), rb.day(i["gas_t"])
    ok_hub = t in hs and abs(hs[t] - i["hub"]) < 0.00006
    ok_gas = gt in hh and abs(hh[gt] - i["gas"]) < 0.00006
    ok_day = rb.day(r["last"]["t"]) == t
    if "heat_rate" in i:
        mine = i["hub"] - i["heat_rate"] * i["gas"]
    else:
        mine = i["hub"] / i["gas"]
    ok_v = abs(mine - r["last"]["v"]) < 0.00011
    # the gas day is the newest Henry Hub day at or before the power day, within 4 days
    want = next((t - rb.dt.timedelta(days=k) for k in range(5) if t - rb.dt.timedelta(days=k) in hh), None)
    ok_rule = want == gt
    n += 1
    if not (ok_hub and ok_gas and ok_day and ok_v and ok_rule):
        bad += 1
        print("  differs:", r["id"], i, r["last"], ok_hub, ok_gas, ok_day, ok_v, ok_rule)
print(f"spread rows with a gas input: {n}; differ: {bad}")
ex = next(r for r in rb.OK if r["id"] == "ercot-hb-hubavg-heat")
print("example:", ex["id"], ex["last"], ex["inputs"], "power day", rb.day(ex["inputs"]["t"]).strftime("%A"), "gas day", rb.day(ex["inputs"]["gas_t"]).strftime("%A"))
