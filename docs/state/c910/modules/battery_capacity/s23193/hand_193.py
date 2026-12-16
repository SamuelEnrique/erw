"""Chain 910 (session 23193): from the EIA-860M csv files alone, the battery MW operating at the end of a month a year before the newest list,
by storage_buildout's rule (first operating month at or before it, not retired by then), for a state, a balancing authority or the US; and
storage_buildout_monthly's own value of that month for the US and ERCOT.

    <python> runs/c910/hand_193.py <in folder> <month YYYY-MM>
"""
import os
import sys

import pandas as pd

folder, month = sys.argv[1], sys.argv[2]


def read(name):
    p = os.path.join(folder, name + ".csv")
    skip = sum(1 for line in open(p, encoding="utf-8") if line.startswith("#"))
    return pd.read_csv(p, skiprows=skip, dtype=str, keep_default_na=False)


def ym(y, m):
    return int(str(y)[:4]) * 12 + int(m) - 1


back = ym(month[:4], month[5:7])
op = read("eia860m_operating_generators")
op = op[op["technology"] == "Batteries"]
op["a"] = [ym(y, m) for y, m in zip(op["operating_year"], op["operating_month"])]
op["z"] = 10 ** 9
parts = [op[["entity_id", "state", "balancing_authority", "nameplate_mw", "a", "z"]]]
seen = set(op["entity_id"])
for t in ("eia860m_retired_generators", "eia860m_retired_generators_all"):
    r = read(t)
    r = r[(r["technology"] == "Batteries") & ~r["entity_id"].isin(seen)].copy()
    r["a"] = [ym(y, m) for y, m in zip(r["operating_year"], r["operating_month"])]
    r["z"] = [ym(d[:4], d[5:7]) for d in r["retirement_date"]]
    seen |= set(r["entity_id"])
    parts.append(r[["entity_id", "state", "balancing_authority", "nameplate_mw", "a", "z"]])
u = pd.concat(parts, ignore_index=True)
u["mw"] = u["nameplate_mw"].astype(float)
live = u[(u["a"] <= back) & (u["z"] > back)]
for name, sel in (("TX", live["state"] == "TX"), ("CA", live["state"] == "CA"), ("ERCO", live["balancing_authority"] == "ERCO"), ("US", live["mw"] == live["mw"])):
    print(name, month, "generators", int(sel.sum()), "mw", round(live.loc[sel, "mw"].sum(), 3))
sb = read("storage_buildout_monthly")
sb = sb[(sb["variable"] == "battery_operating_mw") & (sb["ts_utc"] == month + "-01T00:00:00Z")]
print(sb[["entity", "value"]].to_string(index=False))
