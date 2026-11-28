"""Session 11415: a few cells looked at closely (region-nw's peak and years, the source of the held negative-price
hours, the growth of the peak, ERCOT's peak months and years)."""
import json
import os
import sys

D = os.path.join(sys.argv[1], "site", "data", "siting", "regions")
idx = json.load(open(os.path.join(D, "index.json"), encoding="utf-8"))
F = {p["id"]: json.load(open(os.path.join(D, p["file"]), encoding="utf-8")) for p in idx["places"]}
for pid in ("region-nw", "op-ercot", "region-cal"):
    pk = F[pid]["sections"]["tightness"]["peak_mw"]
    print(pid, "peak", pk["v"], pk["period"], "trend", list(zip(pk["trend"]["months"], pk["trend"]["v"])))
    print("   years", pk.get("years"))
    t = F[pid]["sections"]["tightness"]
    print("   prior", t["peak_prior_mw"], "growth", t["peak_growth_pct"], "hour", t["peak_hour"])
for pid in ("op-isone", "op-pjm", "op-ercot", "region-mida"):
    s = F[pid]["sections"]["spare"]
    print(pid, "negative_price_hours", s.get("negative_price_hours"), "| wind", {k: s["curtailed_wind_mwh"].get(k) for k in ("v", "src", "held")})
    print("   sources.curtailment", F[pid]["sources"].get("curtailment"))
print("growth of the peak, every place:")
for pid, f in F.items():
    g = f["sections"]["tightness"]["peak_growth_pct"]
    print(f"   {pid}: {g['v']} period {g['period']} held {str(g['held'])[:40]}")
print("index ref hubs:", {p["id"]: p["ref_hub"] for p in idx["places"] if p["ref_hub"]})
print("region-cal members:", [p for p in idx["places"] if p["id"] == "region-cal"][0]["members"])
q = F["op-ercot"]["sections"]["queue"]
print("queue keys:", list(q.keys()), "by_fuel:", [(x["fuel"], x["active_mw"]["v"]) for x in q["by_fuel"]][:12])
print("index sections:", [(s["id"], s["title"], [c["label"] for c in s["counts"]]) for s in idx["sections"]])
