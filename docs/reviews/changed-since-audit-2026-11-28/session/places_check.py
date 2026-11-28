"""/storage/places's page file (site/data/storage/places.json): does the US line
equal the sum of the authorities (with "not named") and the sum of the states,
and the sum of its own years? Read only. Usage: places_check.py FILE"""
import json
import sys

d = json.load(open(sys.argv[1], encoding="utf-8"))
us = d["us"]
print("vintage", d["vintage"], "built", d["built"])
keys = ["operating_mw", "operating_units", "operating_mwh", "operating_mw_with_mwh", "planned_mw", "planned_units"]
for group in ("authorities", "states"):
    g = d.get(group, {})
    extra = d.get("not_named") if group == "authorities" else None
    for k in keys:
        s = sum((v.get(k) or 0) for v in g.values())
        if extra and isinstance(extra, dict):
            s += extra.get(k) or 0
        print("%-12s %-22s sum %12.1f  us %12.1f  %s" % (group, k, s, us.get(k) or 0,
              "equal" if abs(s - (us.get(k) or 0)) < 0.05 else "DIFFERS by %.1f" % (s - (us.get(k) or 0))))
    print(group, "count", len(g))
yrs = us.get("by_year_of_start", {})
print("years: mw %.1f units %d (us operating %.1f, %d)" % (sum(v["mw"] for v in yrs.values()),
      sum(v["units"] for v in yrs.values()), us["operating_mw"], us["operating_units"]))
print("top-level keys:", sorted(k for k in d if k not in ("authorities", "states")))
