"""Session 11415: the number of checks replication/siting_regions/replicate.py makes on a set of files, counted from the
files alone by the replication's own loops (this machine holds no demand table, so it cannot run them)."""
import json
import os
import sys

D = os.path.join(sys.argv[1], "site", "data", "siting", "regions")
idx = json.load(open(os.path.join(D, "index.json"), encoding="utf-8"))
F = {p["id"]: json.load(open(os.path.join(D, p["file"]), encoding="utf-8")) for p in idx["places"]}
OPS = ["op-caiso", "op-ercot", "op-spp", "op-miso", "op-pjm", "op-nyiso", "op-isone"]
n = {"places": 1, "tightness and imports": 5 * len(F)}
pr = 0
for f in F.values():
    for h in f["sections"]["price"]["hubs"]:
        if h.get("hub_id") and h.get("hours") and h["hours"]["v"] is not None:
            pr += 1 if h["mean"]["held"] else 5
n["price"] = pr
n["congestion"] = sum(1 for f in F.values() for h in f["sections"]["congestion"]["hubs"] if not h["congestion_share_pct"]["held"])
n["queue (operators)"] = 3 * len(OPS)
n["mix"] = sum(len(f["sections"]["mix_carbon"]["mix"]) for f in F.values())
n["intensity"] = sum(1 for f in F.values() if not f["sections"]["mix_carbon"]["intensity"]["held"])
n["curtailment"] = sum(2 for pid in ("op-caiso", "op-spp") if not F[pid]["sections"]["spare"]["curtailed_wind_mwh"]["held"])
n["forecast"] = 2 * len(F)
n["datacenters"] = 2 * len(OPS)
n["peak years"] = sum(len(f["sections"]["tightness"]["peak_mw"]["years"]["years"]) for f in F.values() if f["sections"]["tightness"]["peak_mw"].get("years"))
n["peak trend"] = sum(len(f["sections"]["tightness"]["peak_mw"]["trend"]["months"]) for f in F.values() if f["sections"]["tightness"]["peak_mw"].get("trend"))
print(n)
print("total:", sum(n.values()))
